# cap.py N: Beschreibungen als JSON-Zeilen (Nummer, Text) für audio-edit
import json,sys
for i,l in enumerate(json.load(open(f'../english-poems-{sys.argv[1]}/lieder.json'))['lieder'],1): print(i, json.dumps(l['caption'],ensure_ascii=False))
