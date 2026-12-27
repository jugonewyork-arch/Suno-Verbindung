"""Zerlegt Gutenberg-Gedichtbaende in Gedichte und sucht darin.
python3 -I suche.py <Ordner> index                      -> <Ordner>/gedichte.json
python3 -I suche.py <Ordner> <Regex> [min] [max] [pg,pg|-] [Anzahl] [voll]  -> Treffer: pg:Zeile, Verszahl, Titel (voll = ganzer Text)
python3 -I suche.py <Ordner> zeig pg:Zeile ...          -> ganzer Text mit Versnummern"""
import json, re, sys, pathlib, gzip, csv, io
Q = pathlib.Path(sys.argv[1])
def zeilen(pg): return (Q/f'{pg}.txt').read_text(encoding='utf-8-sig', errors='replace').replace('\r', '').split('\n')
def zerlege(pg):
    z = zeilen(pg); a = next((i for i, x in enumerate(z) if x.startswith('*** START')), 0); e = next((i for i, x in enumerate(z) if x.startswith('*** END')), len(z))
    bl, i = [], a+1
    while i < e:
        if not z[i].strip(): i += 1; continue
        j = i
        while j < e and z[j].strip(): j += 1
        bl.append((i, z[i:j])); i = j
    def kopf(b):
        t = [x.strip().strip('_') for x in b]
        if len(t) > 3: return False
        s = ' '.join(t); L = re.findall(r'[A-Za-zÀ-ÿ]+', s)
        if re.fullmatch(r'[\[(]?[IVXLC\d]+[\])]?\.?', s) : return False
        if re.search(r'\d+$', s) and len(t) > 1: return False
        return bool(L) and len(s) < 90 and (s.upper() == s or (len(t) == 1 and not re.search(r'[,;:—-]$', s) and sum(w[0].isupper() for w in L) >= .6*len(L) and len(L) <= 9 and len(s) < 60))
    aus, titel, akt = [], [], None
    def zu():
        if akt and len(akt['v']) >= 6: aus.append(akt)
    for i, b in bl:
        if kopf(b):
            zu(); akt = None; titel = (titel+[' '.join(x.strip().strip('_') for x in b)])[-3:]
        else:
            laengen = [len(x.strip()) for x in b]
            vers = max(laengen) < 80 and sum(laengen)/len(laengen) < 58
            if not vers: zu(); akt = None; titel = []; continue
            if akt is None: akt = dict(pg=pg, z=i, titel=' / '.join(titel), v=[], s=[]); titel = []
            akt['s'].append(len(b)); akt['v'] += [x.strip() for x in b]
    zu(); return aus
if __name__ == '__main__':
    m = sys.argv[2]
    if m == 'index':
        alles = []
        for f in sorted(Q.glob('[0-9]*.txt')): alles += zerlege(f.stem)
        (Q/'gedichte.json').write_text(json.dumps(alles, ensure_ascii=False)); print(len(alles), 'Gedichte'); sys.exit()
    if m == 'zeig':
        for k in sys.argv[3:]:
            pg, n, *mehr = k.split(':'); z = zeilen(pg); i = int(n); c = 0; print('==', k, '|', ' / '.join(x.strip() for x in z[max(0, i-6):i] if x.strip()))
            while c < int(mehr[0] if mehr else 40):
                if z[i].strip(): c += 1; print(c, z[i].strip())
                i += 1
        sys.exit()
    kat = {k['Text#']: k for k in csv.DictReader(io.TextIOWrapper(gzip.open(Q/'kat.csv.gz'), encoding='utf8'))}
    a = sys.argv[3:]+['8', '26', '-', '40', ''][len(sys.argv[3:]):]
    G = json.loads((Q/'gedichte.json').read_text()); r = re.compile(m, re.I); T = []
    for g in G:
        n = len(g['v'])
        if not int(a[0]) <= n <= int(a[1]) or (a[2] != '-' and g['pg'] not in a[2].split(',')): continue
        t = ' '.join(g['v']); k = len(r.findall(t))+2*len(r.findall(g['titel']))
        if k: T.append((k/(n+6), g))
    T.sort(key=lambda x: -x[0])
    for _, g in T[:int(a[3])]:
        au = kat.get(g['pg'], {}).get('Authors', '').split(',')[0]
        print(f"{g['pg']}:{g['z']} n{len(g['v'])} {g['s']} {au} | {g['titel'][-70:]} | "+(' / '.join(g['v']) if a[4] else ' / '.join(g['v'][:2])))
