# Legt die deutschen Zeilen (zeilen.json) auf die Whisper-Wortzeiten (whisper_film.json) und schreibt SRT/ASS.
# Aufruf: python3 baue_srt.py <versatz_s>   (Versatz = Laenge des Vorspanns vor dem Film)
import json, re, sys, difflib
VERSATZ = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0
segs = json.load(open('whisper_film.json'))
zeilen = json.load(open('zeilen.json'))
norm = lambda s: re.sub(r"[^a-z0-9']", '', s.lower())
worte = {}
for s in segs:
    for a, e, w in s['words']:
        if norm(w): worte.setdefault(s['clip'], []).append((a, e, norm(w)))
zeiger = {}
treffer = []
for clip, en, de in zeilen:
    ws = worte.get(clip, []); p = zeiger.get(clip, 0)
    tok = [norm(x) for x in en.split() if norm(x)]
    best = (0, None, None)
    for i in range(p, len(ws)):
        for L in range(max(1, len(tok) - 2), len(tok) + 3):
            if i + L > len(ws): break
            r = difflib.SequenceMatcher(None, tok, [w[2] for w in ws[i:i + L]]).ratio()
            if r > best[0] + 1e-9: best = (r, i, i + L)
    r, i, j = best
    if i is None or r < 0.5:
        print('NICHT GEFUNDEN', clip, en, r); continue
    zeiger[clip] = j
    a0, e0 = ws[i][0], ws[i][1]
    if e0 - a0 > 1.0: a0 = e0 - 0.7          # Whisper haengt Stille vorne an das Wort
    treffer.append([a0, ws[j - 1][1], de, clip, round(r, 2)])
# Anzeigezeiten: kurz vorher an, etwas laenger stehen lassen, keine Ueberlappung
for k, t in enumerate(treffer):
    a, e = t[0] - 0.1, max(t[1] + 0.6, t[0] + 1.2)
    e = min(e, a + 6.0)
    if k + 1 < len(treffer): e = min(e, treffer[k + 1][0] - 0.15)
    t[0], t[1] = max(0, a), e
def ts(x, sep=','):
    x += VERSATZ; h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f'{h:02d}:{m:02d}:{int(s):02d}{sep}{int(round((s - int(s)) * 1000)) % 1000:03d}'
with open('geschenke_jagd_de.srt', 'w') as f:
    for n, (a, e, de, c, r) in enumerate(treffer, 1):
        f.write(f'{n}\n{ts(a)} --> {ts(e)}\n{de}\n\n')
def ts_ass(x):
    x += VERSATZ; h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f'{h}:{m:02d}:{s:05.2f}'
kopf = """[Script Info]
ScriptType: v4.00+
PlayResX: 854
PlayResY: 480
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Fredoka SemiBold,25,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,0,0,0,0,100,100,0,0,1,2.2,1,2,40,40,22,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
with open('geschenke_jagd_de.ass', 'w') as f:
    f.write(kopf)
    for a, e, de, c, r in treffer:
        f.write(f'Dialogue: 0,{ts_ass(a)},{ts_ass(e)},Default,,0,0,0,,{de}\n')
for a, e, de, c, r in treffer:
    print(f'{c:2d} {a:7.2f}-{e:7.2f} r={r} {de}')
print(len(treffer), 'von', len(zeilen))
