# Vorspann (30 s) für „Onkel Mike, der Sternekoch“: Logo, Teaser-Einspieler, Titelsequenz mit Rollennamen,
# Filmtitel. Gleicher Aufbau wie beim ersten Film. Musik: musik/vorspann.mp3
import subprocess, sys
sys.path.insert(0, '/home/user/Suno-Verbindung/film/weihnachten/schnitt')
from grafik import *

HIER = '/home/user/Suno-Verbindung/film/onkel_mike'
ALT_B = BASE + '/titelbilder/'
B = HIER + '/titelbilder/'
C = HIER + '/clips/'
out = Ausgabe('/tmp/claude-0/s/629552473720/scratchpad/om_vorspann_bild.mp4')
schnee = Schnee()
t_glob = 0.0

def frame(im, t):
    out.schreibe(im)

# --- A: Logo 0-4 s -------------------------------------------------------------
logo = lade(ALT_B + 'logo.png')
fk = Funkeln(80, 5, (120, 40, 740, 300))
for i in range(4 * FPS):
    t = i / FPS
    im = kenburns(logo, t / 4, 1.05, 1.15, 0.2, -0.3).convert('RGBA')
    fk.zeichne(im, t * 2, staerke=min(1, t))
    schnee.zeichne(im, t, 0.7)
    k = back_out((t - 0.3) / 0.9)
    text(im, 'Familienkino', font(TITEL, 104), (W / 2, 165), (255, 214, 110), (90, 40, 0), 3,
         alpha=min(1, (t - 0.3) / 0.4), skala=0.4 + 0.6 * k)
    text(im, 'präsentiert', font(RUND, 38, 600), (W / 2, 250), (255, 255, 255), (20, 30, 70), 3,
         alpha=min(1, max(0, (t - 1.4) / 0.5)))
    im = blende(im.convert('RGB'), (255, 255, 255), (t - 3.75) / 0.25)
    frame(im, t)

# --- B: Teaser 4-14 s ------------------------------------------------------------
schnitte = [('szene1_v1.mp4', 18.0), ('szene3_v1.mp4', 13.0), ('szene2_v1.mp4', 33.0),
            ('szene5_v1.mp4', 10.0), ('szene5_v1.mp4', 34.0), ('szene9_v1.mp4', 26.0)]
zeilen = [(0.0, 3.3, 'Heiligabend.'), (3.4, 6.6, 'Onkel Mike kocht!'), (6.7, 10.0, 'Was soll schon schiefgehen?')]
n_ges = 10 * FPS
grenzen = [round(k * n_ges / 6) for k in range(7)]
i_t = 0
for k, (datei, st) in enumerate(schnitte):
    n = grenzen[k + 1] - grenzen[k]
    bilder = clip_frames(C + datei, st, n / FPS + 0.2)[:n]
    for j, im in enumerate(bilder):
        t = i_t / FPS
        im = im.convert('RGBA')
        for (a, e, s) in zeilen:
            if a <= t < e:
                lt = t - a
                text(im, s, font(RUND, 50, 700), (W / 2, 405), (255, 255, 255), (150, 0, 20), 4,
                     alpha=min(1, lt / 0.15, (e - t) / 0.15), skala=0.85 + 0.15 * back_out(lt / 0.35))
        im = im.convert('RGB')
        if j < 3: im = blende(im, (255, 255, 255), 0.8 - j * 0.3)      # Blitz beim Schnitt
        frame(im, t); i_t += 1

# --- C: Titelsequenz 14-25 s -----------------------------------------------------
karten = [('kueche.png', ['Papa', 'Mama'], (0.4, 0.2)), ('markt.png', ['Onkel Mike', 'Jonas'], (-0.4, 0.0)),
          ('flambe.png', ['Jana', 'Jackie'], (0.3, -0.2)), ('truthahn.png', ['und Erik', 'als Nachbar'], (-0.3, 0.2))]
D = 2.75; UEB = 0.4
bilder = [lade(B + k[0]) for k in karten]
for i in range(int(11 * FPS)):
    t = i / FPS
    k = min(int(t // D), 3); lt = t - k * D
    def bild(kk, ll):
        dx, dy = karten[kk][2]
        return kenburns(bilder[kk], (ll + UEB) / (D + 2 * UEB), 1.02, 1.16, dx, dy)
    im = bild(k, lt)
    if k < 3 and lt > D - UEB:
        im = Image.blend(im, bild(k + 1, lt - D), (lt - (D - UEB)) / UEB)
    if k == 0 and t < 0.3:
        im = blende(im, (255, 255, 255), 1 - t / 0.3)
    im = im.convert('RGBA')
    schnee.zeichne(im, 4 + t, 1.0)
    namen = karten[k][1]
    for j, nm in enumerate(namen):
        a = 0.25 + j * 0.35
        p = ease_out((lt - a) / 0.55)
        aus = ease_out((lt - (D - 0.45)) / 0.4)
        seite = -1 if (j + k) % 2 == 0 else 1
        x = W / 2 + seite * (1 - p) * 600 - seite * aus * 600
        y = 175 + j * 110 if len(nm) < 12 else 185 + j * 90
        gr = 84 if len(nm) < 12 else 60
        text(im, nm, font(TITEL, gr), (x, y), (255, 255, 255), (150, 0, 20), 4, alpha=min(1, p * 1.5))
    frame(im.convert('RGB'), t)

# --- D: Filmtitel 25-30 s --------------------------------------------------------
titel = lade(B + 'titel.png')
fk2 = Funkeln(70, 9, (60, 30, 800, 260))
for i in range(5 * FPS):
    t = i / FPS
    im = kenburns(titel, t / 5, 1.18, 1.0, 0.0, -0.4)
    if t < 0.4: im = Image.blend(bild(3, D + t), im, t / 0.4)
    im = im.convert('RGBA')
    schnee.zeichne(im, 15 + t, 1.0)
    fk2.zeichne(im, t * 2.5, staerke=min(1, max(0, (t - 0.6) / 0.5)))
    k = back_out((t - 0.4) / 0.8, 2.4)
    wackel = 3 * math.sin(t * 2.2) * min(1, max(0, t - 1.2))
    text(im, 'Onkel Mike,', font(TITEL, 108), (W / 2, 120), (225, 25, 40), (255, 250, 235), 6,
         alpha=min(1, max(0, (t - 0.3) / 0.25)), skala=max(0.01, k), drehung=wackel)
    k2 = back_out((t - 0.9) / 0.8, 2.4)
    text(im, 'der Sternekoch', font(TITEL, 66), (W / 2, 215), (255, 240, 200), (120, 0, 15), 4,
         alpha=min(1, max(0, (t - 0.9) / 0.3)), skala=max(0.01, k2))
    im = blende(im.convert('RGB'), (0, 0, 0), (t - 4.4) / 0.6)
    frame(im, t)

out.fertig()
print('Bilder:', out.n, '=', out.n / FPS, 's')
# Ton dazu: Musik exakt 30 s
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/claude-0/s/629552473720/scratchpad/om_vorspann_bild.mp4', '-i', HIER + '/musik/vorspann.mp3',
                '-filter_complex', '[1:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:30,afade=t=out:st=29.3:d=0.7,loudnorm=I=-18:TP=-1.5[a]',
                '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
                HIER + '/schnitt/vorspann.mp4'], check=True)
