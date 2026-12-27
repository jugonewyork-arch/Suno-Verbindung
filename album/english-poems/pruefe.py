"""Vergleicht, was an Suno gesendet wurde (Sitzungsprotokoll .jsonl), mit lieder.json und schreibt fassungen.md.
python3 pruefe.py <Album-Nr> <protokoll.jsonl> [playlist-id]"""
import json, re, sys, pathlib
N, P = int(sys.argv[1]), sys.argv[2]; H = pathlib.Path(__file__).resolve().parent.parent/f'english-poems-{N}'; D = json.loads((H/'lieder.json').read_text()); rufe, erg = {}, {}
for l in open(P):
    if 'mcp__Suno__audio' not in l and 'clip_ids' not in l and 'caption' not in l and 'tool_result' not in l: continue
    try: c = json.loads(l).get('message', {}).get('content')
    except Exception: continue
    for x in c if isinstance(c, list) else []:
        if x.get('type') == 'tool_use' and x['name'] in ('mcp__Suno__audio-create', 'mcp__Suno__audio-edit'): rufe[x['id']] = x
        if x.get('type') == 'tool_result' and x['tool_use_id'] in rufe: erg[x['tool_use_id']] = json.dumps(x['content'], ensure_ascii=False)
clips, cap = {}, {}
for i, x in rufe.items():
    e, a = erg.get(i, ''), x['input']
    if x['name'].endswith('edit'):
        if a.get('caption') and 'caption' in e and a['id'] in e: cap[a['id']] = a['caption']
        continue
    m = re.match(rf'engl-poems-{N}-lied-(\d+)', a.get('idempotency_key', '')); ids = re.search(r'clip_ids\W+([0-9a-f-]{36})\W+([0-9a-f-]{36})', e)
    if m and ids: clips[int(m[1])] = (ids[1], ids[2], a)
    elif m: print('kein Ergebnis', a['idempotency_key'], e[:160])
ok = True; norm = lambda s: '\n'.join(q.rstrip() for q in s.replace('[Instrumental Outro]', '').strip().split('\n'))
for s in D['lieder']:
    if s['nr'] not in clips: print('fehlt', s['nr'], s['title']); ok = False; continue
    a, b, i = clips[s['nr']]
    for f in ('title', 'style', 'negative_style', 'vocal_gender', 'lyrics'):
        if norm(i.get(f, '')) != norm(s[f]): print('ABWEICHUNG', s['nr'], f); ok = False
    if i.get('model') != 'v6.1' or i.get('max_mode'): print('MODELL', s['nr']); ok = False
    for q in (a, b):
        if norm(cap.get(q, '')) != norm(s['caption']): print('Caption fehlt/weicht ab', s['nr'], q); ok = False
W = json.loads((H/'wahl.json').read_text()) if (H/'wahl.json').exists() else {}    # {Nr: Clip} abweichend von Fassung A
print('ALLES GLEICH' if ok else 'siehe oben'); print(json.dumps([W.get(str(k), clips[k][0]) for k in sorted(clips)]))
fett = lambda n, i: f'**{clips[n][i]}**' if W.get(str(n), clips[n][0]) == clips[n][i] else clips[n][i]
if len(sys.argv) > 3:
    t = [f"# {D['album']}", '', f'Playlist (privat): https://suno.com/playlist/{sys.argv[3]}', 'Modell v6.1 ohne Max Mode, 10 Credits je Lied (zwei Fassungen). Fett = vorläufig in der Playlist; die endgültige Wahl trifft der Nutzer.', '', '| Nr | Lied | Fassung A | Fassung B |', '|---|---|---|---|']
    t += [f"| {s['nr']} | {s['title']} | {fett(s['nr'], 0)} | {fett(s['nr'], 1)} |" for s in D['lieder'] if s['nr'] in clips]
    (H/'fassungen.md').write_text('\n'.join(t)+'\n')
