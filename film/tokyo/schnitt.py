"""Schneidet die 21 Muse-Clips auf die Zeitmarken des Lieds (ohne Ton).
Aufruf: python3 schnitt.py <Ordner mit 01.mp4 bis 21.mp4> <Ausgabe.mp4>   (braucht numpy, Pillow, ffmpeg)
"""
import subprocess, sys, pathlib
import numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
from prompts import S, ENDE
W, H, FPS = 720, 1280, 24
D, OUT = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2]).resolve()
# Stuecke je Clip: (Quelle, von, bis, Anteil an der Ziellaenge). Ohne Eintrag: ganzer Clip auf die Ziellaenge
STUECKE = {
 1: [(1, 5.4, 9, .47), (1, 0.6, 4.6, .53)],    # beginnt mit dem Tokyo Tower: erstes Bild = Vorschaubild
 18: [(22, 1.0, 3.0, .25), (18, 0.6, 2.6, .25), (18, 4, 8, .5)],   # 22.mp4 = erster Versuch von Clip 18 (Kreuzung)
 4: [(4, 0, 4, .55), (4, 4, 6.9, .45)],        # endet, bevor sie in die Kamera blickt
}
RAND = {}
WEICH = set()   # Clips mit weicher Ueberblendung zwischen den Stuecken
enc = ['-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-pix_fmt', 'yuv420p']
def lies(quelle, von, bis, n):
    faktor = n / ((bis - von) * FPS)
    vf = f'setpts=(PTS-STARTPTS)*{faktor:.5f}'
    vf += f',minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1' if faktor > 1.03 else f',fps={FPS}'
    if quelle in RAND: r = RAND[quelle]; vf += f',crop=iw*{r}:ih*{r},scale={W}:{H}:flags=lanczos'
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{von}', '-t', f'{bis-von}', '-i', str(D/f'{quelle:02d}.mp4'), '-vf', vf, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).copy()
    if len(a) < n: a = np.concatenate([a, np.repeat(a[-1:], n - len(a), 0)])
    return a[:n]
def szene(n):
    a0 = S[n-1][0]; b0 = S[n][0] if n < len(S) else ENDE; ziel = round(b0*FPS) - round(a0*FPS)
    if n in STUECKE:
        teile, rest = [], ziel
        for k, (q, v, b, p) in enumerate(STUECKE[n]):
            m = rest if k == len(STUECKE[n]) - 1 else round(ziel*p); rest -= m
            weich = 12 if n in WEICH and k else 0    # 0,5 s Ueberblendung
            t = lies(q, v, b, m + weich)
            if weich:
                for i in range(weich):
                    u = (i+1)/(weich+1); teile[-1][-weich+i] = (teile[-1][-weich+i]*(1-u) + t[i]*u).astype(np.uint8)
                t = t[weich:]
            teile.append(t)
        f = np.concatenate(teile)
    else:
        f = lies(n, 0, min(S[n-1][1], max(ziel/FPS, S[n-1][1]/1.03)), ziel)
    if n == len(S):
        for i in range(24): f[-1-i] = (f[-1-i]*(i/24)).astype(np.uint8)
    p = D/f'fertig_{n:02d}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', *enc, str(p)], input=f.tobytes(), check=True)
    print(n, ziel, 'Bilder', flush=True); return p
if __name__ == '__main__':
    nur = [int(x) for x in sys.argv[3:]] or range(1, len(S)+1)
    with ThreadPoolExecutor(3) as ex: list(ex.map(szene, nur))
    l = D/'liste.txt'; l.write_text(''.join(f"file '{D}/fertig_{n:02d}.mp4'\n" for n in range(1, len(S)+1)))
    if all((D/f'fertig_{n:02d}.mp4').exists() for n in range(1, len(S)+1)):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(l), '-c:v', 'libx264', '-crf', '19', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(OUT)], check=True)
        print('fertig', OUT)
