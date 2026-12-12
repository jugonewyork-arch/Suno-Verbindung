# Motion-Graphics-Untertitel für „Tu l'as fait“ (Hochformat 480x854): deutsche Übersetzung zum Gesang,
# klein darüber der französische Originaltext. Effekte: Wörter steigen einzeln aus der Unschärfe auf,
# färben sich im Takt der Zeile golden (Karaoke-Lauf), Goldfunken und kleine Herzen steigen auf,
# Ausblendung nach oben. Titelkarte am Anfang und im Instrumental-Outro.
# Aufruf: python motion_ut.py [start end]  (Teilstück zum Testen)
import json, math, random, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HIER = Path(__file__).resolve().parent
QUELLE = HIER / 'quelle' / 'original.mp4'
ZIEL = HIER / 'Tu_las_fait_mit_Uebersetzung.mp4'
W, H, FPS = 480, 854, 24
SF = HIER / 'schrift'
T = json.loads((HIER / 'text.json').read_text())
ZEILEN = T['zeilen']
GOLD = (255, 205, 120)
WEISS = (255, 255, 255)


def font(datei, gr, wght=None):
    f = ImageFont.truetype(str(SF / datei), gr)
    if wght:
        f.set_variation_by_axes([wght])
    return f


F_DE = font('PlayfairDisplay.ttf', 31, 600)
F_FR = font('PlayfairDisplay-Italic.ttf', 21, 500)
F_TITEL = font('GreatVibes-Regular.ttf', 74)
F_UNTER = font('PlayfairDisplay-Italic.ttf', 26, 500)


def ease_out(x):
    x = min(1, max(0, x)); return 1 - (1 - x) ** 3


def ease_inout(x):
    x = min(1, max(0, x)); return x * x * (3 - 2 * x)


def wort_bild(wort, f, farbe):
    """Wort mit weichem Schatten, auf eigener transparenter Fläche (mit Rand für Unschärfe)."""
    l, t, r, b = f.getbbox(wort)
    pad = 14
    im = Image.new('RGBA', (r - l + 2 * pad, b - t + 2 * pad), (0, 0, 0, 0))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((pad - l + 1, pad - t + 2), wort, font=f, fill=(0, 0, 0, 230))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(3)))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(1)))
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
        woerter = z['de'].split()
        for gr in (31, 28, 26, 24):                    # lange Zeilen kleiner, damit sie auf 2 Reihen passen
            f_de = F_DE if gr == 31 else font('PlayfairDisplay.ttf', gr, 600)
            reihen = umbruch(woerter, f_de, 430)
            if len(reihen) <= 2:
                break
        zh = int(gr * 1.35)
        y0 = 708 - (len(reihen) - 1) * zh / 2
        self.woerter = []
        leer = f_de.getlength(' ')
        for ri, reihe in enumerate(reihen):
            gesamt = sum(f_de.getlength(w) for w in reihe) + leer * (len(reihe) - 1)
            x = W / 2 - gesamt / 2
            for w in reihe:
                weiss, ox, oy = wort_bild(w, f_de, WEISS)
                gold, _, _ = wort_bild(w, f_de, GOLD)
                unscharf = [weiss.filter(ImageFilter.GaussianBlur(r)) for r in (6, 3, 1.5)]
                self.woerter.append(dict(x=x - ox, y=y0 + ri * zh - oy - 16, weiss=weiss, gold=gold, unscharf=unscharf,
                                         mx=x + f_de.getlength(w) / 2, my=y0 + ri * zh))
                x += f_de.getlength(w) + leer
        self.fr, ox, oy = wort_bild(z['fr'], F_FR, (235, 225, 210))
        self.fr_pos = (int(W / 2 - self.fr.width / 2), int(y0 - 52 - oy + 14 - 14))
        n = len(self.woerter)
        dauer = self.e - self.s
        self.abstand = min(0.16, dauer * 0.35 / max(1, n))           # Wörter erscheinen nacheinander
        self.lauf = (0.15, max(0.6, dauer - 0.6))                     # Zeitraum des Goldlaufs
        self.funken_gesetzt = False

    def zeichne(self, im, t, funken):
        lt = t - self.s
        # Ausblendung endet genau, wenn die nächste Zeile beginnt (keine Überlagerung)
        AUS = 0.35
        if lt < -0.05 or t > self.e:
            return 0.0
        aus = ease_inout((t - (self.e - AUS)) / AUS) if t > self.e - AUS else 0.0
        # französische Zeile
        a_fr = ease_out(lt / 0.5) * (1 - aus)
        if a_fr > 0:
            fr = self.fr.copy(); fr.putalpha(fr.getchannel('A').point(lambda v: int(v * a_fr)))
            im.alpha_composite(fr, (self.fr_pos[0], int(self.fr_pos[1] - 8 * aus)))
        n = len(self.woerter)
        p_lauf = (lt - self.lauf[0]) / (self.lauf[1] - self.lauf[0])
        for k, w in enumerate(self.woerter):
            wt = lt - k * self.abstand
            p = ease_out(wt / 0.45)
            if p <= 0:
                continue
            if wt > 0 and wt < 1 / FPS * 1.5 and not w.get('funke'):
                w['funke'] = True
                funken.neu(w['mx'], w['my'], 6)
            # Goldlauf: Wort k wird golden, wenn der Lauf es erreicht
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
            dy = (1 - p) * 22 - aus * 14
            im.alpha_composite(bild, (int(w['x']), int(w['y'] + dy)))
        return max(0.0, min(1.0, lt / 0.4)) * (1 - aus)


class Funken:
    """Goldfunken und kleine Herzen, die von neu erscheinenden Wörtern aufsteigen."""
    def __init__(self):
        self.p = []; self.rnd = random.Random(7)

    def neu(self, x, y, n):
        for _ in range(n):
            r = self.rnd
            self.p.append(dict(x=x + r.uniform(-18, 18), y=y + r.uniform(-6, 10), vx=r.uniform(-14, 14), vy=r.uniform(-55, -25),
                               leben=r.uniform(0.9, 1.8), alter=0.0, gr=r.uniform(1.5, 3.2), herz=r.random() < 0.22))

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
            if q['herz']:
                s = g * 2.2
                farbe = (255, 120, 150, a)
                d.ellipse((x - s, y - s * 0.6, x, y + s * 0.3), fill=farbe)
                d.ellipse((x, y - s * 0.6, x + s, y + s * 0.3), fill=farbe)
                d.polygon([(x - s, y), (x + s, y), (x, y + s * 1.3)], fill=farbe)
            else:
                d.ellipse((x - g, y - g, x + g, y + g), fill=GOLD + (a,))
                d.line((x - g * 2.2, y, x + g * 2.2, y), fill=(255, 240, 200, a // 2))
                d.line((x, y - g * 2.2, x, y + g * 2.2), fill=(255, 240, 200, a // 2))
            rest.append(q)
        self.p = rest


def band(staerke):
    """Weicher dunkler Verlauf unten, damit der Text auf hellem Pflaster lesbar bleibt."""
    m = Image.new('L', (1, H))
    for y in range(H):
        v = min(1, max(0, (y - 560) / 150)) * 0.62
        m.putpixel((0, y), int(255 * v * staerke))
    m = m.resize((W, H))
    b = Image.new('RGBA', (W, H), (10, 6, 20, 0)); b.putalpha(m)
    return b


BAENDER = [band(i / 10) for i in range(11)]


def titelkarte(im, t, a, e, y, gross=True):
    """Titel „Tu l'as fait“ in Schreibschrift, darunter die Übersetzung."""
    lt = t - a
    if lt < 0 or t > e:
        return
    ein = ease_out(lt / 1.2); aus = ease_inout((t - (e - 0.8)) / 0.8)
    alpha = ein * (1 - aus)
    f_t = F_TITEL if gross else font('GreatVibes-Regular.ttf', 46)
    f_u = F_UNTER if gross else font('PlayfairDisplay-Italic.ttf', 18, 500)
    for i, (txt, f, farbe, dy) in enumerate([(T['titel_fr'], f_t, GOLD, 0), (T['titel_de'], f_u, WEISS, (62 if gross else 40))]):
        bild, ox, oy = wort_bild(txt, f, farbe)
        if i == 0:
            glanz = bild.filter(ImageFilter.GaussianBlur(8))
            bild = Image.alpha_composite(glanz, bild)
        sk = 0.9 + 0.1 * ease_out((lt - i * 0.4) / 1.4)
        bild = bild.resize((max(1, int(bild.width * sk)), max(1, int(bild.height * sk))))
        ai = alpha * ease_out((lt - i * 0.5) / 0.9)
        bild.putalpha(bild.getchannel('A').point(lambda v: int(v * ai)))
        im.alpha_composite(bild, (int(W / 2 - bild.width / 2), int(y + dy - bild.height / 2)))


def main():
    von, bis = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) > 2 else (0.0, None)
    dauer = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(QUELLE)]))
    bis = bis or dauer
    ziel = ZIEL if (von, bis) == (0.0, dauer) else HIER / f'test_{int(von)}_{int(bis)}.mp4'
    zeilen = [Zeile(z) for z in ZEILEN]
    funken = Funken()
    lesen = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(von), '-t', str(bis - von), '-i', str(QUELLE),
                              '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    schreiben = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                                  '-r', str(FPS), '-i', '-', '-ss', str(von), '-t', str(bis - von), '-i', str(QUELLE),
                                  '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium',
                                  '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', '-shortest', str(ziel)],
                                 stdin=subprocess.PIPE)
    n = 0
    band_staerke = 0.0
    while True:
        roh = lesen.stdout.read(W * H * 3)
        if len(roh) < W * H * 3:
            break
        t = von + n / FPS
        im = Image.frombytes('RGB', (W, H), roh).convert('RGBA')
        aktiv = max([0.0] + [max(0.0, min(1.0, (t - z.s + 0.3) / 0.4, (z.e + 0.8 - t) / 0.8)) for z in zeilen])
        outro = max(0.0, min(1.0, (t - 98.5) / 1.5, (dauer - 0.3 - t) / 1.0))
        band_staerke = max(aktiv, outro)
        if band_staerke > 0.01:
            im.alpha_composite(BAENDER[int(round(band_staerke * 10))])
        titelkarte(im, t, 0.2, 6.6, 78, gross=False)          # kleiner Titel oben zum Liedanfang
        titelkarte(im, t, 99.5, dauer - 0.3, 690)              # großer Titel im Instrumental-Outro
        for z in zeilen:
            z.zeichne(im, t, funken)
        if 99.5 < t < dauer - 1.5 and n % 6 == 0:              # sanfte Funken im Outro
            funken.neu(random.Random(n).uniform(80, 400), 720, 2)
        funken.zeichne(im, 1 / FPS)
        schreiben.stdin.write(im.convert('RGB').tobytes())
        n += 1
    schreiben.stdin.close(); schreiben.wait(); lesen.wait()
    print('fertig', ziel.name, n, 'Bilder =', round(n / FPS, 2), 's')


if __name__ == '__main__':
    main()
