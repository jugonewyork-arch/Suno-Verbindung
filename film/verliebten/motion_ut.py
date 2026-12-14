# Motion-Graphics-Liedtext für das Paris-Video mit dem neuen Song „Möchte rollend das Blut aller Verliebten sein“
# (Max Dauthendey, Suno-Version A). Quellvideo wie bei Psalm 16 (270x480), hochskaliert auf 720x1280; das letzte Bild
# wird auf die Songlänge verlängert. Ausgabe ohne Ton: Suno legt den Song beim Zusammenschnitt (video-assemble) darunter.
# Effekte wie bei „Tu l'as fait“: Wörter steigen einzeln aus der Unschärfe auf, färben sich im Takt der Zeile
# golden (Karaoke-Lauf), Goldfunken steigen auf, Ausblendung nach oben. Klein darüber die Versangabe.
# Titelkarte im Akkordeon-Intro und im Outro.
# Aufruf: python motion_ut.py [start end]  (Teilstück zum Testen)
import json, random, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HIER = Path(__file__).resolve().parent
QUELLE = HIER.parent / 'psalm16' / 'quelle' / 'original.mp4'
ZIEL = HIER / 'Verliebten_Motion_Graphics_ohne_Ton.mp4'
S = 1.5                                   # Maßstab gegenüber dem 480er-Layout von „Tu l'as fait“
W, H, FPS = 720, 1280, 24
SF = HIER.parent / 'tu_las_fait' / 'schrift'
T = json.loads((HIER / 'text.json').read_text())
ZEILEN = T['zeilen']
GOLD = (255, 205, 120)
WEISS = (255, 255, 255)
INTRO = tuple(T['intro'])                 # Klavier-Intro
OUTRO_START = T['outro_start']            # nach dem letzten Refrain
DAUER = T['dauer']                        # Länge des Songs


def s(x):
    return int(round(x * S))


def font(datei, gr, wght=None):
    f = ImageFont.truetype(str(SF / datei), s(gr))
    if wght:
        f.set_variation_by_axes([wght])
    return f


F_VERS = font('PlayfairDisplay-Italic.ttf', 19, 500)
F_TITEL = font('GreatVibes-Regular.ttf', 52)
F_UNTER = font('PlayfairDisplay-Italic.ttf', 25, 500)


def ease_out(x):
    x = min(1, max(0, x)); return 1 - (1 - x) ** 3


def ease_inout(x):
    x = min(1, max(0, x)); return x * x * (3 - 2 * x)


def wort_bild(wort, f, farbe):
    """Wort mit weichem Schatten, auf eigener transparenter Fläche (mit Rand für Unschärfe)."""
    l, t, r, b = f.getbbox(wort)
    pad = s(14)
    im = Image.new('RGBA', (r - l + 2 * pad, b - t + 2 * pad), (0, 0, 0, 0))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((pad - l + 1, pad - t + s(2)), wort, font=f, fill=(0, 0, 0, 230))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(s(3))))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(s(1))))
    ImageDraw.Draw(im).text((pad - l, pad - t), wort, font=f, fill=farbe + (255,))
    return im, pad - l, pad - t


def umbruch(woerter, f, breite):
    reihen, akt = [], []
    for w in woerter:
        probe = ' '.join(akt + [w])
        if akt and f.getlength(probe) > breite:
            reihen.append(akt); akt = [w]
        else:
            akt.append(w)
    reihen.append(akt)
    if len(reihen) == 2 and len(reihen[1]) == 1 and len(reihen[0]) > 2:   # keine Waise in Reihe 2
        reihen[1].insert(0, reihen[0].pop())
    return reihen


class Zeile:
    def __init__(self, z):
        self.s, self.e = z['s'], z['e']
        woerter = z['text'].split()
        for gr in (31, 28, 26, 24):                    # lange Zeilen kleiner, damit sie auf 2 Reihen passen
            f_de = font('PlayfairDisplay.ttf', gr, 600)
            reihen = umbruch(woerter, f_de, s(430))
            if len(reihen) <= 2:
                break
        zh = int(f_de.size * 1.35)
        y0 = s(708) - (len(reihen) - 1) * zh / 2
        self.woerter = []
        leer = f_de.getlength(' ')
        for ri, reihe in enumerate(reihen):
            gesamt = sum(f_de.getlength(w) for w in reihe) + leer * (len(reihe) - 1)
            x = W / 2 - gesamt / 2
            for w in reihe:
                weiss, ox, oy = wort_bild(w, f_de, WEISS)
                gold, _, _ = wort_bild(w, f_de, GOLD)
                unscharf = [weiss.filter(ImageFilter.GaussianBlur(s(r))) for r in (6, 3, 1.5)]
                self.woerter.append(dict(x=x - ox, y=y0 + ri * zh - oy - s(16), weiss=weiss, gold=gold, unscharf=unscharf,
                                         mx=x + f_de.getlength(w) / 2, my=y0 + ri * zh))
                x += f_de.getlength(w) + leer
        # Versangabe klein darüber, mit gesperrter Schrift und feinen Goldstrichen links und rechts
        vers = ' '.join(z.get('vers', '')) or ' '
        self.vers, ox, oy = wort_bild(vers, F_VERS, (240, 215, 165))
        self.vers_pos = (int(W / 2 - self.vers.width / 2), int(y0 - s(52) - oy))
        self.strich_y = int(y0 - s(52) + F_VERS.getbbox(vers)[3] * 0.55)
        self.vers_breite = self.vers.width
        self.mit_vers = bool(z.get('vers'))
        n = len(self.woerter)
        dauer = self.e - self.s
        self.abstand = min(0.16, dauer * 0.35 / max(1, n))           # Wörter erscheinen nacheinander
        self.lauf = (0.15, max(0.6, dauer - 0.9))                     # Zeitraum des Goldlaufs

    def zeichne(self, im, t, funken):
        lt = t - self.s
        AUS = 0.35                                    # Ausblendung endet genau bei e (keine Überlagerung)
        if lt < -0.05 or t > self.e:
            return
        aus = ease_inout((t - (self.e - AUS)) / AUS) if t > self.e - AUS else 0.0
        a_v = ease_out(lt / 0.5) * (1 - aus)
        if a_v > 0 and self.mit_vers:
            v = self.vers.copy(); v.putalpha(v.getchannel('A').point(lambda x: int(x * a_v)))
            im.alpha_composite(v, (self.vers_pos[0], int(self.vers_pos[1] - s(8) * aus)))
            lang = int(s(46) * ease_out(lt / 0.8))
            if lang > 1:
                d = ImageDraw.Draw(im)
                y = int(self.strich_y - s(8) * aus); farbe = GOLD + (int(200 * a_v),)
                xl = self.vers_pos[0] + s(6); xr = self.vers_pos[0] + self.vers_breite - s(6)
                d.line((xl - lang, y, xl - s(4), y), fill=farbe, width=max(1, s(1)))
                d.line((xr + s(4), y, xr + lang, y), fill=farbe, width=max(1, s(1)))
        n = len(self.woerter)
        p_lauf = (lt - self.lauf[0]) / (self.lauf[1] - self.lauf[0])
        for k, w in enumerate(self.woerter):
            wt = lt - k * self.abstand
            p = ease_out(wt / 0.45)
            if p <= 0:
                continue
            if 0 < wt < 1 / FPS * 1.5 and not w.get('funke'):
                w['funke'] = True
                funken.neu(w['mx'], w['my'], 6)
            g = min(1, max(0, (p_lauf * n - k) / 1.2)) if n else 0
            if p < 0.999:
                stufe = min(2, int(p * 3))
                basis = w['unscharf'][stufe] if p < 0.75 else w['weiss']
            else:
                basis = w['weiss']
            bild = Image.blend(basis, w['gold'], g) if g > 0 and p >= 0.75 else basis
            alpha = p * (1 - aus)
            if alpha < 1:
                bild = bild.copy(); bild.putalpha(bild.getchannel('A').point(lambda v: int(v * alpha)))
            dy = (1 - p) * s(22) - aus * s(14)
            im.alpha_composite(bild, (int(w['x']), int(w['y'] + dy)))


class Funken:
    """Goldfunken mit feinem Glanzkreuz, die von neu erscheinenden Wörtern aufsteigen."""
    def __init__(self):
        self.p = []; self.rnd = random.Random(16)

    def neu(self, x, y, n):
        for _ in range(n):
            r = self.rnd
            self.p.append(dict(x=x + r.uniform(-18, 18) * S, y=y + r.uniform(-6, 10) * S, vx=r.uniform(-14, 14) * S,
                               vy=r.uniform(-55, -25) * S, leben=r.uniform(0.9, 1.8), alter=0.0, gr=r.uniform(1.5, 3.2) * S,
                               weiss=r.random() < 0.25))

    def zeichne(self, im, dt):
        d = ImageDraw.Draw(im)
        rest = []
        for q in self.p:
            q['alter'] += dt
            if q['alter'] > q['leben']:
                continue
            q['x'] += q['vx'] * dt; q['y'] += q['vy'] * dt; q['vx'] *= 0.98
            a = int(255 * min(1, (q['leben'] - q['alter']) / 0.5) * min(1, q['alter'] / 0.1))
            x, y, g = q['x'], q['y'], q['gr']
            kern = (255, 250, 235) if q['weiss'] else GOLD
            d.ellipse((x - g, y - g, x + g, y + g), fill=kern + (a,))
            lang = g * (3.2 if q['weiss'] else 2.2)
            d.line((x - lang, y, x + lang, y), fill=(255, 240, 200, a // 2))
            d.line((x, y - lang, x, y + lang), fill=(255, 240, 200, a // 2))
            rest.append(q)
        self.p = rest


def band(staerke):
    """Weicher dunkler Verlauf (unten für den Liedtext, Mitte für die Titelkarte)."""
    m = Image.new('L', (1, H))
    for y in range(H):
        v = min(1, max(0, (y - s(560)) / s(150))) * 0.62
        m.putpixel((0, y), int(255 * v * staerke))
    m = m.resize((W, H))
    b = Image.new('RGBA', (W, H), (10, 6, 20, 0)); b.putalpha(m)
    return b


BAENDER = [band(i / 10) for i in range(11)]


def titelkarte(im, t, a, e, y):
    """„Psalm 16“ in Schreibschrift mit Glanz, darunter der Liedtitel."""
    lt = t - a
    if lt < 0 or t > e:
        return
    aus = ease_inout((t - (e - 0.9)) / 0.9)
    zeilen = [(z, F_TITEL, GOLD, s(-50) + k * s(92)) for k, z in enumerate(T['titel'])]
    zeilen.append((T['untertitel'], F_UNTER, WEISS, s(-50) + len(T['titel']) * s(92) - s(14)))
    for i, (txt, f, farbe, dy) in enumerate(zeilen):
        bild, ox, oy = wort_bild(txt, f, farbe)
        if i == 0:
            glanz = bild.filter(ImageFilter.GaussianBlur(s(9)))
            bild = Image.alpha_composite(glanz, bild)
        sk = 0.9 + 0.1 * ease_out((lt - i * 0.4) / 1.4)
        sk *= min(1.0, W * 0.9 / bild.width)                 # nie breiter als 90 % des Bildes
        bild = bild.resize((max(1, int(bild.width * sk)), max(1, int(bild.height * sk))))
        ai = (1 - aus) * ease_out((lt - i * 0.6) / 1.0)
        bild.putalpha(bild.getchannel('A').point(lambda v: int(v * ai)))
        im.alpha_composite(bild, (int(W / 2 - bild.width / 2), int(y + dy - bild.height / 2)))


def main():
    von, bis = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (0.0, None)
    dauer = DAUER
    bis = bis or dauer
    ziel = ZIEL if (von, bis) == (0.0, dauer) else HIER / f'test_{int(von)}_{int(bis)}.mp4'
    zeilen = [Zeile(z) for z in ZEILEN]
    funken = Funken()
    lesen = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(von), '-t', str(bis - von), '-i', str(QUELLE),
                              '-vf', f'scale={W}:{H}:flags=lanczos,unsharp=5:5:0.6,tpad=stop_mode=clone:stop_duration=10', '-r', str(FPS),
                              '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    schreiben = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                                  '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '19', '-preset', 'medium',
                                  '-pix_fmt', 'yuv420p', '-an', '-movflags', '+faststart', str(ziel)], stdin=subprocess.PIPE)
    n = 0
    while True:
        roh = lesen.stdout.read(W * H * 3)
        if len(roh) < W * H * 3 or n >= round((bis - von) * FPS):
            break
        t = von + n / FPS
        im = Image.frombytes('RGB', (W, H), roh).convert('RGBA')
        aktiv = max([0.0] + [max(0.0, min(1.0, (t - z['s'] + 0.3) / 0.4, (z['e'] + 0.8 - t) / 0.8)) for z in ZEILEN])
        titel = max(0.0, min(1.0, (t - INTRO[0] + 0.5) / 1.5, (INTRO[1] + 0.6 - t) / 1.0),
                    min(1.0, (t - OUTRO_START + 0.5) / 1.5, (dauer - 0.3 - t) / 1.0))
        staerke = max(aktiv, titel)
        if staerke > 0.01:
            im.alpha_composite(BAENDER[int(round(staerke * 10))])
        titelkarte(im, t, INTRO[0], INTRO[1], s(690))
        titelkarte(im, t, OUTRO_START, dauer - 0.3, s(690))
        for z in zeilen:
            z.zeichne(im, t, funken)
        if (INTRO[0] + 1 < t < INTRO[1] - 1.5 or OUTRO_START + 1 < t < dauer - 1.5) and n % 6 == 0:
            funken.neu(random.Random(n).uniform(s(80), s(400)), s(720), 2)        # sanfte Funken unter dem Titel
        funken.zeichne(im, 1 / FPS)
        schreiben.stdin.write(im.convert('RGB').tobytes())
        n += 1
    schreiben.stdin.close(); schreiben.wait(); lesen.kill(); lesen.wait()
    print('fertig', ziel.name, n, 'Bilder =', round(n / FPS, 2), 's')


if __name__ == '__main__':
    main()
