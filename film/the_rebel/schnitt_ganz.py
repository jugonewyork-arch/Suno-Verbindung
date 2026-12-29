"""Schneidet den Film zum ganzen Lied (ohne Ton). Schnitte in den Clips werden auf den naechsten Schlag gezogen.
Aufruf: python3 schnitt_ganz.py <Ordner neue Clips> <Ordner Hook-Clips> <Ausgabe.mp4> [nur Plan: -p]
"""
import json, pathlib, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from ganzes_lied import S, HOOK, SCHLUSS
from schnitt import STUECKE as HOOKTEILE, SCHLAG
FPS = 24
BEAT = json.load(open(pathlib.Path(__file__).with_name('schlaege.json')))
# Harte Schnitte in den Clips (s), gemessen; an ihnen darf das Tempo wechseln
CUTS = {2: [2.333, 4.417], 3: [3.0, 5.5], 5: [3.417], 6: [3.0], 7: [5.5], 8: [3.083], 9: [3.208], 10: [3.167], 13: [2.958, 5.5],
        14: [2.958], 15: [4.167], 16: [2.833], 17: [2.25, 4.75], 18: [2.25], 19: [2.5, 4.75], 20: [2.458, 4.542], 21: [3.417], 26: [3.208], 27: [2.417, 4.667],
        28: [5.25], 29: [1.542], 30: [2.583, 5.333], 31: [4.042, 7.167]}
ENDE_CLIP = {4: 8.3}   # die letzten Sekunden stehen fast still
bild = lambda t: round(t * FPS)
def plan():
    p, neu = [], [(n, s) for n, s in enumerate(S, 1) if s]
    for (n, s), nach in zip(neu, [t[1][0] for t in neu[1:]] + [SCHLUSS]):
        a, e, d = s[0], HOOK if n == 21 else nach, ENDE_CLIP.get(n, s[1])
        punkte = [(0, a)]
        for c in CUTS.get(n, []):
            roh = a + c * (e - a) / d
            b = min(BEAT, key=lambda x: abs(x - roh))
            if b - punkte[-1][1] > .6 and e - b > .6: punkte.append((c, b))
        punkte.append((d, e))
        p += [('n', n, v[0], w[0], v[1], w[1]) for v, w in zip(punkte, punkte[1:])]
        if n == 21:
            i = 0
            for q, v, b, k in HOOKTEILE:
                p.append(('h', q, v, b, SCHLAG[i], SCHLAG[i + k])); i += k
    return p
if __name__ == '__main__':
    p = plan()
    for x, y in zip(p, p[1:]): assert abs(x[5] - y[4]) < .001, (x, y)
    for q, n, v, b, a, e in p: print(q, n, f'{v:.2f}-{b:.2f} -> {a:.2f}-{e:.2f} x{(b - v) / (e - a):.2f}')
    if '-p' in sys.argv: sys.exit()
    quelle = {'n': pathlib.Path(sys.argv[1]).resolve(), 'h': pathlib.Path(sys.argv[2]).resolve()}
    with tempfile.TemporaryDirectory(dir=pathlib.Path(sys.argv[3]).resolve().parent) as T:
        def teil(i):
            q, n, v, b, a, e = p[i]; m = bild(e) - bild(a); x, y = bild(v), bild(b)
            f = f'trim=start_frame={x}:end_frame={y},setpts=(PTS-STARTPTS)*{m / (y - x):.6f},fps={FPS},setsar=1,tpad=stop_mode=clone:stop=12,trim=end_frame={m},setpts=PTS-STARTPTS'
            if i == len(p) - 1: f += f',fade=t=out:st={m / FPS - 1.6:.3f}:d=1.6'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-threads', '2', '-i', str(quelle[q] / f'{n:02d}.mp4'), '-vf', f, '-an', '-c:v', 'libx264', '-crf', '19', '-preset', 'fast', '-threads', '2', '-pix_fmt', 'yuv420p', '-r', str(FPS), f'{T}/{i:03d}.mp4'], check=True)
        with ThreadPoolExecutor(3) as pool: list(pool.map(teil, range(len(p))))
        pathlib.Path(T, 'l').write_text(''.join(f"file '{i:03d}.mp4'\n" for i in range(len(p))))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-i', f'{T}/l', '-c', 'copy', '-movflags', '+faststart', sys.argv[3]], check=True)
    print('Soll', bild(SCHLUSS), 'Bilder')
