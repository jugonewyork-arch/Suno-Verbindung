"""Schneidet die vier Clips auf die Takte des Lieds (ohne Ton).
Aufruf: python3 schnitt.py <Ordner mit 01.mp4 bis 04.mp4> <Ausgabe.mp4>
"""
import pathlib, subprocess, sys
from prompts import S, SCHLUSS
D, OUT, FPS = pathlib.Path(sys.argv[1]).resolve(), sys.argv[2], 24
# Stuecke je Clip: (Quelle, von, bis, Bilder); ohne Eintrag ganzer Clip, leicht beschleunigt
STUECKE = {}
RAND = {}   # Quelle: Beschnitt
A = S[0][0]
marken = [round((s[0]-A)*FPS) for s in S] + [round((SCHLUSS-A)*FPS)]
ein, filt = [], []
for n in range(1, len(S)+1):
    ziel = marken[n] - marken[n-1]
    for q, v, b, m in STUECKE.get(n, [(n, 0, 8, ziel)]):
        k = len(filt); ein += ['-i', str(D/f'{q:02d}.mp4')]; r = RAND.get(q, 1)
        filt.append(f'[{k}:v]trim={v}:{b},setpts=(PTS-STARTPTS)*{m/((b-v)*FPS):.6f},fps={FPS},crop=iw*{r}:ih*{r},scale=720:1280:flags=lanczos,setsar=1,tpad=stop_mode=clone:stop=12,trim=end_frame={m},setpts=PTS-STARTPTS[v{k}]')
f = ';'.join(filt) + ';' + ''.join(f'[v{k}]' for k in range(len(filt))) + f'concat=n={len(filt)}:v=1[o]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ein, '-filter_complex', f, '-map', '[o]', '-an', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT], check=True)
print(marken[-1], 'Bilder', marken[-1]/FPS, 's')
