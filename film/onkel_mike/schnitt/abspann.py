# Abspann (45 s) für „Onkel Mike, der Sternekoch“: links Pannen-Fenster mit Filmszenen, rechts Rolltitel;
# danach Schlussbild "Frohe Weihnachten!". Musik: musik/abspann.mp3, darunter leise der Originalton der Szenen.
import subprocess, sys
sys.path.insert(0, '/home/user/Suno-Verbindung/film/weihnachten/schnitt')
from grafik import *

HIER = '/home/user/Suno-Verbindung/film/onkel_mike'
ALT_B = BASE + '/titelbilder/'
B = HIER + '/titelbilder/'
C = HIER + '/clips/'
TMP = '/tmp/claude-0/s/629552473720/scratchpad/'
out = Ausgabe(TMP + 'om_abspann_bild.mp4')
schnee = Schnee(120, 7)

szenen = [('szene1_v1.mp4', 14.0), ('szene2_v1.mp4', 22.0), ('szene3_v1.mp4', 13.0),
          ('szene5_v1.mp4', 28.0), ('szene8_v1.mp4', 17.0), ('szene9_v1.mp4', 23.0)]
SZ = 6.0                       # Sekunden je Szene
FW, FH = 416, 234              # Fenstergroesse
FX, FY = 28, 118

zeilen = [('h1', 'Onkel Mike,'), ('k', 'der Sternekoch'), ('', ''), ('h2', 'Mitwirkende'), ('r', 'Onkel Mike'),
          ('r', 'Papa'), ('r', 'Mama'), ('r', 'Jonas'), ('r', 'Jana'), ('r', 'Jackie'), ('r', 'Erik'),
          ('k', 'als Nachbar'), ('k', 'und Koch aus dem Grandhotel'), ('r', 'Klaus'), ('k', 'als Hummer'),
          ('', ''), ('h2', 'Videoclips'), ('k', 'Happy Wan über Higgsfield'),
          ('h2', 'Kostümbilder'), ('k', 'Seedream über Higgsfield'),
          ('h2', 'Bilder Vor- und Abspann'), ('k', 'SDXL-Turbo, lokal berechnet'),
          ('h2', 'Musik'), ('k', 'ElevenLabs Music über Higgsfield'),
          ('h2', 'Schriften'), ('k', 'Mountains of Christmas, Fredoka'),
          ('h2', 'Schnitt und Motion Graphics'), ('k', 'ffmpeg und Python'),
          ('', ''), ('k', 'Bei den Dreharbeiten'), ('k', 'wurde kein Hummer verletzt.'), ('k', 'Klaus geht es gut.'), ('', ''), ('', '')]
stil = {'h1': (TITEL, 50, None, (225, 25, 40), (255, 250, 235), 3, 70),
        'h2': (RUND, 22, 500, (255, 214, 110), (40, 20, 0), 2, 40),
        'r': (TITEL, 40, None, (255, 255, 255), (150, 0, 20), 3, 48),
        'k': (RUND, 22, 400, (235, 240, 255), (20, 30, 60), 2, 30),
        '': (RUND, 20, 400, (0, 0, 0), (0, 0, 0), 0, 30)}
# Rolltitel einmal als hohes Bild zeichnen
RW = 340
hoehe = sum(stil[k][6] for k, _ in zeilen) + H
rolle = Image.new('RGBA', (RW, hoehe + H), (0, 0, 0, 0))
y = H
for k, s in zeilen:
    p, gr, wg, farbe, rand, rb, zh = stil[k]
    if s:
        tmp = Image.new('RGBA', (RW, zh + 20), (0, 0, 0, 0))
        f = font(p, gr, wg)
        l, t_, r_, b = f.getbbox(s, stroke_width=rb)
        d = ImageDraw.Draw(tmp)
        d.text(((RW - (r_ - l)) / 2 - l, (zh + 20 - (b - t_)) / 2 - t_), s, font=f, fill=farbe, stroke_width=rb, stroke_fill=rand)
        rolle.alpha_composite(tmp, (0, int(y - 10)))
    y += zh
ROLL_T = 34.0
geschw = (y - H / 2 + 40) / ROLL_T      # Pixel je Sekunde, bis die letzte Zeile in der Mitte steht

hinter = lade(B + 'titel.png')
schluss = lade(ALT_B + 'schluss.png')
fk = Funkeln(70, 12, (80, 40, 780, 260))
szenenbilder = []
for datei, st in szenen:
    szenenbilder += clip_frames(C + datei, st, SZ + 0.1, FW, FH)[:int(SZ * FPS)]

maske = Image.new('L', (1, H))
for yy in range(H):
    maske.putpixel((0, yy), int(255 * min(1, yy / 60, (H - yy) / 60)))
maske = maske.resize((RW, H))
N1 = int(36 * FPS)
for i in range(N1):
    t = i / FPS
    bg = kenburns(hinter, t / 36, 1.1, 1.25, 0.3, 0.2).filter(ImageFilter.GaussianBlur(4))
    bg = Image.blend(bg, Image.new('RGB', (W, H), (10, 15, 40)), 0.55).convert('RGBA')
    schnee.zeichne(bg, t, 0.8)
    # Fenster mit Rahmen und Schatten
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((FX - 2, FY + 4, FX + FW + 14, FY + FH + 18), fill=(0, 0, 0, 140))
    bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    ImageDraw.Draw(bg).rectangle((FX - 6, FY - 6, FX + FW + 6, FY + FH + 6), fill=(255, 250, 240))
    k = min(i, len(szenenbilder) - 1)
    fr = szenenbilder[k]
    sk = int(i % int(SZ * FPS))
    if sk < 6: fr = Image.blend(fr, Image.new('RGB', (FW, FH), (255, 255, 255)), 0.8 - sk * 0.13)
    bg.paste(fr, (FX, FY))
    text(bg, 'Pannen & Höhepunkte', font(RUND, 22, 600), (FX + FW / 2, FY + FH + 34), (255, 214, 110), (40, 20, 0), 2)
    # Rolltitel rechts, oben und unten weich ausgeblendet
    oy = int(geschw * t)
    aus = rolle.crop((0, oy, RW, oy + H))
    a = Image.composite(aus.getchannel('A'), Image.new('L', (RW, H), 0), maske)
    aus.putalpha(a)
    bg.alpha_composite(aus, (W - RW - 12, 0))
    im = bg.convert('RGB')
    if t < 0.5: im = blende(im, (0, 0, 0), 1 - t / 0.5)
    if t > 35.5: im = blende(im, (255, 255, 255), (t - 35.5) / 0.5)
    out.schreibe(im)

for i in range(int(9 * FPS)):
    t = i / FPS
    im = kenburns(schluss, t / 9, 1.0, 1.14, 0.0, -0.3)
    if t < 0.4: im = blende(im, (255, 255, 255), 1 - t / 0.4)
    im = im.convert('RGBA')
    schnee.zeichne(im, 36 + t, 1.0)
    fk.zeichne(im, t * 2.5, min(1, t / 1.5))
    k = back_out((t - 0.8) / 0.9, 2.2)
    text(im, 'Frohe Weihnachten!', font(TITEL, 92), (W / 2, 120), (225, 25, 40), (255, 250, 235), 5,
         alpha=min(1, max(0, (t - 0.8) / 0.25)), skala=max(0.01, k), drehung=2.5 * math.sin(t * 2) * min(1, max(0, t - 2)))
    im = blende(im.convert('RGB'), (0, 0, 0), (t - 7.3) / 1.7)
    out.schreibe(im)
out.fertig()
print('Bilder:', out.n, '=', out.n / FPS, 's')

# Ton: Musik + Originalton der Szenen (leise, nur im Fenster-Teil)
args = ['ffmpeg', '-v', 'error', '-y', '-i', TMP + 'om_abspann_bild.mp4', '-i', HIER + '/musik/abspann.mp3']
for datei, st in szenen: args += ['-ss', str(st), '-t', str(SZ), '-i', C + datei]
fc = '[1:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:45,afade=t=out:st=43:d=2[m];'
for j in range(len(szenen)):
    fc += (f'[{j + 2}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{SZ},asetpts=PTS-STARTPTS,'
           f'afade=t=in:d=0.2,afade=t=out:st={SZ - 0.4}:d=0.4,volume=0.35,adelay={int(j * SZ * 1000)}|{int(j * SZ * 1000)}[s{j}];')
fc += '[m]' + ''.join(f'[s{j}]' for j in range(len(szenen))) + f'amix=inputs={len(szenen) + 1}:normalize=0:duration=first,alimiter=limit=0.95,loudnorm=I=-18:TP=-1.5[a]'
args += ['-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
         HIER + '/schnitt/abspann.mp4']
subprocess.run(args, check=True)
