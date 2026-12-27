"""Gemeinsamer Bau der Alben English Poems 2-21. Aufruf je Album: python3 lieder.py <Ordner der Gutenberg-Dateien>
Bis Album 5 duration 228 s; ab Album 6 ohne Zeitvorgabe (Wunsch des Nutzers vom 27.12.2026: Laenge egal), damit das Liedende nicht abgeschnitten wird.
Alles Gesungene stammt Zeile fuer Zeile aus der Quelle; jeder Vers des Gedichts muss vorkommen.
Bauplan: V1-4 Verse, C5-8 Refrain, C = Refrain wiederholt, F = letzter Refrain (mit oder ohne eigene Zeilen), B Bridge, O Outro, I Instrumental."""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from autoren import A
def sing(v):
    v = re.sub(r'\b([A-Z][A-Z]+)-([A-Z][A-Z]+)\b', lambda m: m[1].capitalize()+'-'+m[2].lower(), re.sub(r' {2,}(?=\S*[A-Za-z])', ' ', v.replace('_', '').replace('=', '').replace('~', ''))); v = re.sub(r'(\s?\.){3,}', '…', re.sub(r'-$', '—', re.sub(r'-{2,}', '—', v))); v = re.sub(r'\s*\[\w{1,2}\]', '', v); v = re.sub(r'\s{2,}\d+$', '', v)
    m = re.match(r'(["“‘\']?(?:[AIO] |[AIO]’)?)([A-Z’\']{2,})\b(?! ?[A-Z]{2})', v)
    return v[:m.start(2)]+(m[2].capitalize() if not m[1].strip('"“‘\'') else m[2].lower())+v[m.end(2):] if m else v
def run(nr, album, text, L, hier, minus=()):
    Q = pathlib.Path(sys.argv[1]); hier = pathlib.Path(hier).resolve().parent; js, md = [], [f'# {album}', '', text, '']; assert len(L) == 15 or '--teil' in sys.argv, len(L)
    for i, l in enumerate(L, 1):
        titel, autor, werk, ort, n, g, stil, style, neg, plan, satz, ged, mus = l[:13]; opt = l[13] if len(l) > 13 else {}
        leben, w, vita = A[autor]; gest = int((re.findall(r'\d{4}', leben) or re.findall(r'\d+', leben))[-1]); pg, z0 = ort.split(':'); assert gest <= 1955, autor
        z = (Q/f'{pg}.txt').read_text(encoding='utf-8-sig', errors='replace').replace('\r', '').split('\n'); v, k = [], int(z0)
        while len(v) < n:
            x = z[k].strip(); k += 1
            if x and not (opt.get('ohne') and re.fullmatch(opt['ohne'], x)): v.append(x)
        for a in opt.get('verbinde', []): v[a-1:a+1] = [v[a-1]+' '+v[a]]    # im Druck umbrochener Vers
        teile, ref, vz, benutzt = [], None, 0, set()
        for t in plan.split():
            a, b = t[0], t[1:]; zz = []
            for s in filter(None, b.split(',')):
                p, _, e = s.partition('-'); zz += range(int(p), int(e or p)+1)
            if a == 'I': teile.append(('Instrumental Break', [])); continue
            if a == 'C' and zz: ref = zz
            if a in 'CF' and not zz: zz = ref
            if a == 'V': vz += 1
            benutzt |= set(zz); teile.append(({'V': f'Verse {vz}', 'C': 'Chorus', 'F': 'Final Chorus', 'B': 'Bridge', 'O': 'Outro', 'P': 'Pre-Chorus'}[a], [v[q-1] for q in zz]))
        fehlt = set(range(1, len(v)+1))-benutzt; assert not fehlt, (titel, fehlt, v)
        lyr = '\n\n'.join('\n'.join([f'[{a}]']+[sing(x) for x in zz]) for a, zz in teile)+('\n\n[Instrumental Outro]' if nr < 7 else '\n\n[Instrumental Outro]\n\n[Fade Out]\n\n[End]')
        rolle = opt.get('rolle') or ('Autorin' if w else 'Autor'); gest = opt.get('gest', gest); r1 = sing(v[ref[0]-1]).rstrip(',;:—-. '); kopf = f'Lied: „{titel}“ · Text: „{titel}“, {autor} ({leben}), aus {werk} (Projekt Gutenberg Nr. {pg}, Public Domain). {rolle} seit über 70 Jahren verstorben (gest. {gest}), daher gemeinfrei (§ 64 UrhG'
        kurz = kopf+f'). Wortlaut unverändert, ein Abschnitt als Refrain wiederholt; kein neues urheberrechtlich relevantes Werk.\n\n{satz}'
        lang = kopf+f'; auch in den USA frei, da vor 1931 veröffentlicht). Wortlaut unverändert; Refrain ab „{r1}“; kein neues urheberrechtlich relevantes Werk. Musik neu mit Suno erzeugt.\n\n{satz}\n\n{"Die Dichterin" if w else "Der Dichter"}: {vita}\n\nDas Gedicht: {ged}\n\nMusikstil: {mus}'
        if len(kurz) > 500: print('ZU LANG', titel, len(kurz))
        js.append(dict(nr=i, title=f'{titel} – {autor}', stil=stil, style=style, negative_style=neg, vocal_gender={'m': 'male', 'f': 'female'}[g], **({'duration': 228} if nr < 6 else {}), lyrics=lyr, caption=kurz, beschreibung=lang, gedicht=v))
        md += ['---', '', f'## {i} · {titel} – {stil}', '', '**Caption in Suno (höchstens 500 Zeichen):**', '', kurz, '', '**Ausführliche Beschreibung:**', '', lang, '', '<details><summary>Liedtext für Suno</summary>', '', '```', lyr, '```', '', f'Stil: {style}', '', '</details>', '']
    assert len(album) <= 100 and len(text) <= 2000
    (hier/'lieder.json').write_text(json.dumps(dict(album=album, albumtext=text, lieder=js), ensure_ascii=False, indent=1)+'\n'); (hier/'beschreibungen.md').write_text('\n'.join(md))
    for s in js: print(f"### {s['nr']} {s['title']} | {s['vocal_gender']} | {len(s['caption'])} Z.\n{s['lyrics']}\n")
