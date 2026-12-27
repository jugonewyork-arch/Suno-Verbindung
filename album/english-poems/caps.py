import json, sys, pathlib
for s in json.loads((pathlib.Path(__file__).resolve().parent.parent/f'english-poems-{sys.argv[1]}'/'lieder.json').read_text())['lieder']: print(s['nr'], s['caption'].replace('\n\n', ' ¶ '))
