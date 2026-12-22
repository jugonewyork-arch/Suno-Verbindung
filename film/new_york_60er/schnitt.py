"""Schneidet die 17 Muse-Clips auf die Zeitmarken des Lieds (ohne Ton).
Aufruf: python3 schnitt.py <Ordner mit 01.mp4 bis 17.mp4> <Ausgabe.mp4>   (braucht numpy, Pillow, ffmpeg)
"""
import subprocess, sys, pathlib
import numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
from prompts import S
W, H, FPS = 720, 1280, 24
D, OUT = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2]).resolve()
# Stuecke je Clip: (Quelle, von, bis, Anteil an der Ziellaenge). None = einfach vorn beginnen und passend abschneiden
STUECKE = {
 5: [(5, 0, 7.12, .60), (5, 9.25, 13, .40)],      # ohne den Brief, den es vor einem Jahr noch nicht gab
 8: [(8, 0, 6.42, .54), (8, 6.5, 10.0, .46)],     # endet, bevor er in die Kamera blickt
 13: [(13, 0, 4.0, .48), (13, 4.0, 7.75, .52)],   # endet vor der Umarmung, die in Clip 14 kommt
 17: [(17, 0, 11.15, .77), (1, 0, 3.1, .23)],     # statt moderner Skyline: Freiheitsstatue unter dem Stern
}
RAND = {4: .925}                                   # Clip 4 hat einen schwarzen Filmrand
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
def zoom(bild, x0, y0, b):
    return np.asarray(Image.fromarray(bild).resize((W, H), Image.LANCZOS, box=(x0*W, y0*H, (x0+b)*W, (y0+b)*H)))
glatt = lambda t, a, b: (lambda u: u*u*(3-2*u))(min(1, max(0, (t-a)/(b-a))))
def schwenk(a):
    """Waagerechte Kamerabewegung je Bild in Pixeln (Phasenkorrelation im Band der Skyline)."""
    g = a[:, int(.15*H):int(.42*H)].mean(3).astype(np.float32); g = np.diff(g, axis=2)*np.hanning(W-1)
    f = np.fft.rfft(g, axis=2); x = [0.0]
    for i in range(1, len(a)):
        c = np.fft.irfft((f[i]*np.conj(f[i-1])).sum(0), n=W-1); c = np.roll(c, 20)[:41]
        k = int(np.clip(c.argmax(), 1, 39)); l, m, r = c[k-1:k+2]
        x.append(x[-1] + k - 20 + .5*(l-r)/(l-2*m+r))
    return np.convolve(np.pad(x, 4, mode='edge'), np.ones(9)/9, 'valid')
def stern(a):
    """Stern am Himmel zwischen Freiheitsstatue und Empire State Building; er wandert mit dem Schwenk."""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); sx = schwenk(a); print('Schwenk', round(sx[-1]), 'px', flush=True)
    for i in range(len(a)):
        dx, dy = x - (1.09*W + sx[i]), y - .10*H
        r2 = dx*dx + dy*dy
        g = 1.1*np.exp(-r2/40) + .35*np.exp(-r2/900) + .10*np.exp(-r2/9000) + .55*np.exp(-np.abs(dx)/26 - np.abs(dy)/1.6) + .8*np.exp(-np.abs(dy)/34 - np.abs(dx)/1.6)
        g = g[..., None]*np.array([1, .98, .91], np.float32)*(1 + .08*np.sin(i*.9))
        a[i] = 255 - (255 - a[i].astype(np.float32))*(1 - np.clip(g, 0, 1))
    return a
def szene(n):
    a0, b0 = S[n-1][:2]; ziel = round(b0*FPS) - round(a0*FPS)
    if n in STUECKE:
        teile, rest = [], ziel
        for k, (q, v, b, p) in enumerate(STUECKE[n]):
            m = rest if k == len(STUECKE[n]) - 1 else round(ziel*p); rest -= m
            weich = 12 if n in (5, 17) and k else 0    # 0,5 s Ueberblendung
            t = lies(q, v, b, m + weich)
            if n == 17 and k: t = stern(t)
            if weich:
                for i in range(weich):
                    u = (i+1)/(weich+1); teile[-1][-weich+i] = (teile[-1][-weich+i]*(1-u) + t[i]*u).astype(np.uint8)
                t = t[weich:]
            teile.append(t)
        f = np.concatenate(teile)
    else:
        f = lies(n, 0, ziel/FPS, ziel)
    if n == 9:    # Ausschnitt anfangs ohne die heutigen Hochhaeuser rechts am Horizont
        for i in range(min(len(f), 80)):
            u = glatt(i/FPS, 1.6, 3.2); b = .74 + .26*u; f[i] = zoom(f[i], 0, .05*(1-u), b)
    if n == 2:    # moderne Bildschirme warm einfaerben
        for i in range(36):
            r = f[i, int(.42*H):int(.60*H), :int(.45*W)].astype(np.float32); hell = r.mean(2)
            m = np.clip((r[..., 2] - r[..., 0])/25, 0, 1)*np.clip((hell - 60)/30, 0, 1)
            warm = hell[..., None]*np.array([.75, .58, .36]); m = m[..., None]
            f[i, int(.42*H):int(.60*H), :int(.45*W)] = np.clip(r*(1-m) + warm*m, 0, 255)
    # Clip 1 ohne Aufblende: Das erste Bild ist in Suno das Vorschaubild des Hooks
    if n == len(S):
        for i in range(36): f[-1-i] = (f[-1-i]*(i/36)).astype(np.uint8)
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
