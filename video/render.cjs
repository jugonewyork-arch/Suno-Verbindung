#!/usr/bin/env node
'use strict';

// Renders an audio-reactive lyric video from an audio file and a JSON config.
// Usage: node video/render.cjs --audio song.mp3 --config video/example.json --out out/hook.mp4
// Without --audio it renders a silent clip that pulses at --bpm for --duration seconds.

const { spawn, spawnSync } = require('node:child_process');
const { once } = require('node:events');
const fs = require('node:fs');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

const SAMPLE_RATE = 44100;
const FFT_SIZE = 2048;
const BANDS = 32;

function parseArgs(argv) {
  const args = {};
  for (let i = 0; i < argv.length; i++) {
    const key = argv[i];
    if (!key.startsWith('--')) throw new Error(`Unerwartetes Argument: ${key}`);
    args[key.slice(2)] = argv[++i];
  }
  return args;
}

function decodeAudio(file, start, duration) {
  const args = ['-v', 'error'];
  if (start) args.push('-ss', String(start));
  if (duration) args.push('-t', String(duration));
  args.push('-i', file, '-ac', '1', '-ar', String(SAMPLE_RATE), '-f', 'f32le', '-');
  const res = spawnSync('ffmpeg', args, { maxBuffer: 1 << 30 });
  if (res.status !== 0) throw new Error(`ffmpeg konnte die Audiodatei nicht lesen:\n${res.stderr}`);
  return new Float32Array(new Uint8Array(res.stdout).buffer);
}

// In-place iterative radix-2 FFT.
function fft(re, im) {
  const n = re.length;
  for (let i = 1, j = 0; i < n; i++) {
    let bit = n >> 1;
    for (; j & bit; bit >>= 1) j ^= bit;
    j ^= bit;
    if (i < j) {
      [re[i], re[j]] = [re[j], re[i]];
      [im[i], im[j]] = [im[j], im[i]];
    }
  }
  for (let len = 2; len <= n; len <<= 1) {
    const ang = (-2 * Math.PI) / len;
    for (let i = 0; i < n; i += len) {
      for (let k = 0; k < len / 2; k++) {
        const wr = Math.cos(ang * k);
        const wi = Math.sin(ang * k);
        const a = i + k;
        const b = a + len / 2;
        const xr = re[b] * wr - im[b] * wi;
        const xi = re[b] * wi + im[b] * wr;
        re[b] = re[a] - xr;
        im[b] = im[a] - xi;
        re[a] += xr;
        im[a] += xi;
      }
    }
  }
}

// Per video frame: BANDS spectrum values, a bass pulse and an overall level, all 0..1.
function analyse(samples, fps) {
  const frames = Math.floor((samples.length / SAMPLE_RATE) * fps);
  const hann = Float64Array.from({ length: FFT_SIZE }, (_, i) => 0.5 - 0.5 * Math.cos((2 * Math.PI * i) / (FFT_SIZE - 1)));
  const edges = Array.from({ length: BANDS + 1 }, (_, i) => 40 * Math.pow(12000 / 40, i / BANDS));
  const binHz = SAMPLE_RATE / FFT_SIZE;
  const re = new Float64Array(FFT_SIZE);
  const im = new Float64Array(FFT_SIZE);
  const db = [];
  const rms = [];

  for (let f = 0; f < frames; f++) {
    const offset = Math.round((f / fps) * SAMPLE_RATE) - FFT_SIZE / 2;
    let sum = 0;
    for (let i = 0; i < FFT_SIZE; i++) {
      const s = samples[offset + i] || 0;
      sum += s * s;
      re[i] = s * hann[i];
      im[i] = 0;
    }
    fft(re, im);
    const row = new Array(BANDS);
    for (let b = 0; b < BANDS; b++) {
      const lo = Math.max(1, Math.floor(edges[b] / binHz));
      const hi = Math.max(lo, Math.ceil(edges[b + 1] / binHz) - 1);
      let peak = 0;
      for (let k = lo; k <= hi; k++) peak = Math.max(peak, Math.hypot(re[k], im[k]));
      // Tilt by 3 dB per octave so the quieter high bands still move.
      row[b] = 20 * Math.log10(peak + 1e-9) + 3 * Math.log2(edges[b] / 40);
    }
    db.push(row);
    rms.push(Math.sqrt(sum / FFT_SIZE));
  }

  const maxDb = Math.max(...db.map((row) => Math.max(...row)));
  const maxRms = Math.max(...rms, 1e-9);
  const range = 50;
  return smooth(
    db.map((row) => row.map((v) => Math.min(1, Math.max(0, (v - (maxDb - range)) / range)))),
    rms.map((v) => v / maxRms),
    fps,
  );
}

// Without audio: a kick on every beat, a hi-hat on the off-beat and slow movement in between.
function synthesise(duration, fps, bpm) {
  const frames = Math.round(duration * fps);
  const raw = [];
  const level = [];
  for (let f = 0; f < frames; f++) {
    const t = f / fps;
    const beat = (t * bpm) / 60;
    const kick = Math.exp(-6 * (beat % 1));
    const hat = Math.exp(-10 * ((beat + 0.5) % 1));
    const accent = Math.floor(beat) % 4 === 0 ? 1 : 0.8;
    raw.push(Array.from({ length: BANDS }, (_, b) => {
      const x = b / (BANDS - 1);
      const low = kick * accent * Math.pow(1 - x, 1.6);
      const mid = (0.3 + 0.22 * Math.sin(t * 1.7 + b * 0.55) + 0.12 * Math.sin(t * 3.1 - b * 1.3)) * Math.sin(Math.PI * x);
      const high = hat * 0.7 * Math.pow(x, 2.2);
      return Math.min(1, Math.max(0, low + mid + high));
    }));
    level.push(0.45 + 0.55 * kick * accent);
  }
  return smooth(raw, level, fps);
}

// Fast attack, slow release, so bars fall back instead of flickering.
function smooth(raw, rawLevel, fps) {
  const decay = (perFrameAt30) => Math.pow(perFrameAt30, 30 / fps);
  const round = (v) => Math.round(v * 1000) / 1000;
  const bands = [];
  const bass = [];
  const level = [];
  let prev = new Array(BANDS).fill(0);
  let prevBass = 0;
  let prevLevel = 0;
  for (let f = 0; f < raw.length; f++) {
    prev = raw[f].map((v, b) => Math.max(v, prev[b] * decay(0.84)));
    prevBass = Math.max((raw[f][0] + raw[f][1] + raw[f][2] + raw[f][3]) / 4, prevBass * decay(0.78));
    prevLevel = Math.max(rawLevel[f], prevLevel * decay(0.9));
    bands.push(prev.map(round));
    bass.push(round(prevBass));
    level.push(round(prevLevel));
  }
  return { frames: raw.length, bands, bass, level };
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  if (!args.config || !args.out) {
    console.error('Aufruf: node video/render.cjs --config <json> --out <mp4> [--audio <datei>] [--start s] [--duration s] [--bpm n]');
    process.exit(1);
  }
  const cfg = {
    width: 1080,
    height: 1920,
    fps: 30,
    colors: ['#ff3d81', '#7c5cff'],
    background: '#07060d',
    lyrics: [],
    ...JSON.parse(fs.readFileSync(args.config, 'utf8')),
  };
  const start = Number(args.start ?? cfg.start ?? 0);
  const wanted = Number(args.duration ?? cfg.duration ?? 0);

  if (!args.audio && !(wanted > 0)) throw new Error('Ohne --audio muss --duration angegeben werden.');
  const { frames, bands, bass, level } = args.audio
    ? analyse(decodeAudio(args.audio, start, wanted), cfg.fps)
    : synthesise(wanted, cfg.fps, Number(args.bpm ?? cfg.bpm ?? 120));
  if (frames < 1) throw new Error('Der gewählte Ausschnitt enthält kein Audio.');
  const duration = frames / cfg.fps;

  fs.mkdirSync(path.dirname(path.resolve(args.out)), { recursive: true });
  const fadeOut = Math.min(0.4, duration / 4);
  const ffArgs = ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(cfg.fps), '-c:v', 'mjpeg', '-i', '-'];
  if (args.audio) {
    if (start) ffArgs.push('-ss', String(start));
    ffArgs.push(
      '-t', String(duration), '-i', args.audio,
      '-af', `afade=t=in:d=0.1,afade=t=out:st=${(duration - fadeOut).toFixed(3)}:d=${fadeOut.toFixed(3)}`,
    );
  } else {
    // A silent track keeps the file acceptable to apps that expect audio.
    ffArgs.push('-f', 'lavfi', '-t', String(duration), '-i', 'anullsrc=r=44100:cl=stereo');
  }
  ffArgs.push(
    '-map', '0:v', '-map', '1:a',
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium',
    '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart',
    args.out,
  );
  const ff = spawn('ffmpeg', ffArgs, { stdio: ['pipe', 'inherit', 'inherit'] });
  const ffDone = once(ff, 'exit');

  const browser = await chromium.launch();
  try {
    const page = await browser.newPage({
      viewport: { width: cfg.width, height: cfg.height },
      deviceScaleFactor: 1,
    });
    await page.goto(pathToFileURL(path.join(__dirname, 'scene.html')).href);
    await page.evaluate((d) => window.initScene(d), { cfg, bands, bass, level, duration });

    for (let f = 0; f < frames; f++) {
      await page.evaluate((i) => window.renderFrame(i), f);
      const jpeg = await page.screenshot({ type: 'jpeg', quality: 95 });
      if (!ff.stdin.write(jpeg)) await once(ff.stdin, 'drain');
      if (f % cfg.fps === 0 || f === frames - 1) {
        process.stdout.write(`\rBild ${f + 1}/${frames}`);
      }
    }
  } finally {
    await browser.close();
    ff.stdin.end();
  }
  const [code] = await ffDone;
  process.stdout.write('\n');
  if (code !== 0) throw new Error(`ffmpeg wurde mit Code ${code} beendet.`);
  console.log(`Fertig: ${args.out} (${duration.toFixed(1)} s, ${cfg.width}x${cfg.height})`);
}

main().catch((err) => {
  console.error(err.message);
  process.exit(1);
});
