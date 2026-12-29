"""Schneidet den Film (ohne Ton). Schnitte in den Clips werden auf den naechsten Schlag gezogen.
Aufruf: python3 schnitt.py <Ordner Clips> <Ausgabe.mp4> [nur Plan: -p]"""
import json, pathlib, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from drehbuch import S, SCHLUSS
FPS, START = 24, S[0][0]
BEAT = json.load(open(pathlib.Path(__file__).with_name('schlaege.json')))
CUTS = json.loads(pathlib.Path(__file__).with_name('clipschnitte.json').read_text())   # harte Schnitte in den Clips (s), gemessen
FENSTER = {11: (0, 9.667), 21: (.875, 10)}   # nur dieser Teil des Clips: 11 Percy wird am Ende zum Polizisten, 21 Doktor laeuft erst an
bild = lambda t: round((t - START) * FPS)
def plan():
    p = []
    for (n, s), e in zip(enumerate(S, 1), [t[0] for t in S[1:]] + [SCHLUSS]):
        a = s[0]; o, d = FENSTER.get(n, (0, s[1])); punkte = [(o, a)]
        for c in CUTS.get(str(n), []):
            roh = a + (c - o) * (e - a) / (d - o)
            b = min(BEAT, key=lambda x: abs(x - roh))
            if b - punkte[-1][1] > .6 and e - b > .6: punkte.append((c, b))
        punkte.append((d, e))
        p += [(n, v[0], w[0], v[1], w[1]) for v, w in zip(punkte, punkte[1:])]
    return p
if __name__ == '__main__':
    p = plan()
    for x, y in zip(p, p[1:]): assert abs(x[4] - y[3]) < .001, (x, y)
    for n, v, b, a, e in p: print(n, f'{v:.2f}-{b:.2f} -> {a - START:.2f}-{e - START:.2f} x{(b - v) / (e - a):.2f}')
    print('Soll', bild(SCHLUSS), 'Bilder')
    if '-p' in sys.argv: sys.exit()
    q = pathlib.Path(sys.argv[1]).resolve()
    with tempfile.TemporaryDirectory(dir=pathlib.Path(sys.argv[2]).resolve().parent) as T:
        def teil(i):
            n, v, b, a, e = p[i]; m = bild(e) - bild(a); x, y = round(v * FPS), round(b * FPS)
            f = f'trim=start_frame={x}:end_frame={y},setpts=(PTS-STARTPTS)*{m / (y - x):.6f},fps={FPS},setsar=1,tpad=stop_mode=clone:stop=12,trim=end_frame={m},setpts=PTS-STARTPTS'
            if i == len(p) - 1: f += f',fade=t=out:st={m / FPS - .5:.3f}:d=0.5'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-threads', '2', '-i', str(q / f'{n:02d}.mp4'), '-vf', f, '-an', '-c:v', 'libx264', '-crf', '19', '-preset', 'fast', '-threads', '2', '-pix_fmt', 'yuv420p', '-r', str(FPS), f'{T}/{i:03d}.mp4'], check=True)
        with ThreadPoolExecutor(3) as pool: list(pool.map(teil, range(len(p))))
        pathlib.Path(T, 'l').write_text(''.join(f"file '{i:03d}.mp4'\n" for i in range(len(p))))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-i', f'{T}/l', '-c', 'copy', '-movflags', '+faststart', sys.argv[2]], check=True)
