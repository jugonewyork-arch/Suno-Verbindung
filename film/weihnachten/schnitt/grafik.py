# Gemeinsame Bausteine fuer Vorspann und Abspann: Bilder, Kamerafahrt, Schnee, Funkeln, Schrift.
import math, random, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 854, 480, 24
BASE = '/home/user/Suno-Verbindung/film/weihnachten'
SCHRIFT = BASE + '/schrift/'
TITEL = SCHRIFT + 'MountainsofChristmas-Bold.ttf'
RUND = SCHRIFT + 'Fredoka.ttf'

_fc = {}
def font(path, size, wght=None):
    k = (path, size, wght)
    if k not in _fc:
        f = ImageFont.truetype(path, size)
        if wght:
            try: f.set_variation_by_axes([wght, 100])
            except Exception: pass
        _fc[k] = f
    return _fc[k]

def ease_out(t): t = min(max(t, 0), 1); return 1 - (1 - t) ** 3
def ease_inout(t): t = min(max(t, 0), 1); return 3 * t * t - 2 * t ** 3
def back_out(t, s=1.9):
    t = min(max(t, 0), 1) - 1
    return t * t * ((s + 1) * t + s) + 1

def lade(path):
    return Image.open(path).convert('RGB')

def kenburns(img, t, z0=1.0, z1=1.12, dx=0.0, dy=0.0):
    """Ausschnitt mit Zoom z (>=1) und Verschiebung (-1..1) als Bruchteil des freien Randes."""
    z = z0 + (z1 - z0) * ease_inout(t)
    iw, ih = img.size
    cw, ch = iw / z, ih / z
    cx = (iw - cw) / 2 * (1 + dx * (2 * t - 1) * 0.9)
    cy = (ih - ch) / 2 * (1 + dy * (2 * t - 1) * 0.9)
    return img.resize((W, H), Image.BICUBIC, box=(cx, cy, cx + cw, cy + ch))

class Schnee:
    def __init__(self, n=170, seed=3):
        r = random.Random(seed)
        self.p = []
        for _ in range(n):
            ebene = r.choice([0, 0, 0, 1, 1, 2])          # 0 fern, 2 nah (Parallax)
            self.p.append(dict(x=r.uniform(0, W), y=r.uniform(-H, H), e=ebene,
                               v=(18, 34, 60)[ebene] * r.uniform(0.8, 1.2),
                               s=(1.2, 2.2, 3.6)[ebene] * r.uniform(0.8, 1.2),
                               a=(120, 180, 235)[ebene], ph=r.uniform(0, 6.3), am=r.uniform(6, 18)))
    def zeichne(self, im, t, staerke=1.0):
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        for q in self.p:
            y = (q['y'] + q['v'] * t) % (H + 20) - 10
            x = (q['x'] + q['am'] * math.sin(t * 0.9 + q['ph'])) % W
            s = q['s']
            d.ellipse((x - s, y - s, x + s, y + s), fill=(255, 255, 255, int(q['a'] * staerke)))
        lay = lay.filter(ImageFilter.GaussianBlur(0.6))
        im.paste(lay, (0, 0), lay)

def stern(d, x, y, r, farbe):
    pts = []
    for i in range(8):
        rr = r if i % 2 == 0 else r * 0.22
        a = i * math.pi / 4
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    d.polygon(pts, fill=farbe)

class Funkeln:
    def __init__(self, n=60, seed=5, bereich=(0, 0, W, H)):
        r = random.Random(seed)
        x0, y0, x1, y1 = bereich
        self.p = [dict(x=r.uniform(x0, x1), y=r.uniform(y0, y1), f=r.uniform(1.5, 4), ph=r.uniform(0, 6.3),
                       r=r.uniform(3, 9)) for _ in range(n)]
    def zeichne(self, im, t, staerke=1.0):
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        for q in self.p:
            k = max(0.0, math.sin(t * q['f'] + q['ph'])) ** 3 * staerke
            if k > 0.03:
                stern(d, q['x'], q['y'], q['r'] * (0.5 + k), (255, 225, 140, int(255 * k)))
        lay = lay.filter(ImageFilter.GaussianBlur(0.4))
        im.paste(lay, (0, 0), lay)

def text(im, s, f, mitte, farbe=(255, 255, 255), rand=(40, 20, 10), randbreite=3, alpha=1.0,
         skala=1.0, schatten=True, drehung=0.0):
    """Text mittig an 'mitte' zeichnen, mit Kontur, Schatten, Skalierung und Transparenz."""
    if alpha <= 0.01 or skala <= 0.01: return
    l, t_, r_, b = f.getbbox(s, stroke_width=randbreite)
    tw, th = r_ - l + 16, b - t_ + 16
    lay = Image.new('RGBA', (tw, th), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    if schatten:
        sh = Image.new('RGBA', (tw, th), (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((8 - l + 3, 8 - t_ + 4), s, font=f, fill=(0, 0, 0, 150),
                                stroke_width=randbreite, stroke_fill=(0, 0, 0, 150))
        lay = Image.alpha_composite(lay, sh.filter(ImageFilter.GaussianBlur(3)))
        d = ImageDraw.Draw(lay)
    d.text((8 - l, 8 - t_), s, font=f, fill=farbe, stroke_width=randbreite, stroke_fill=rand)
    if skala != 1.0:
        lay = lay.resize((max(1, int(tw * skala)), max(1, int(th * skala))), Image.BICUBIC)
    if drehung:
        lay = lay.rotate(drehung, Image.BICUBIC, expand=True)
    if alpha < 1.0:
        a = lay.getchannel('A').point(lambda v: int(v * alpha))
        lay.putalpha(a)
    x = int(mitte[0] - lay.size[0] / 2); y = int(mitte[1] - lay.size[1] / 2)
    im.paste(lay, (x, y), lay)

def blende(im, farbe, k):
    if k <= 0: return im
    return Image.blend(im, Image.new('RGB', (W, H), farbe), min(k, 1.0))

def clip_frames(pfad, start, dauer, w=W, h=H):
    """Liest Bilder eines Clips als Liste von PIL-Bildern (24 fps)."""
    n = int(round(dauer * FPS))
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', f'{start}', '-i', pfad, '-frames:v', str(n),
                                   '-vf', f'fps={FPS},scale={w}:{h}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
    a = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
    return [Image.fromarray(x) for x in a]

class Ausgabe:
    """Schreibt Einzelbilder per Pipe in ffmpeg (Bild ohne Ton)."""
    def __init__(self, pfad):
        self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                                   '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '18',
                                   '-preset', 'medium', '-pix_fmt', 'yuv420p', pfad], stdin=subprocess.PIPE)
        self.n = 0
    def schreibe(self, im):
        self.p.stdin.write(im.convert('RGB').tobytes()); self.n += 1
    def fertig(self):
        self.p.stdin.close(); self.p.wait()
