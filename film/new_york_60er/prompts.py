"""Anweisungen fuer Muse Video 2: „A Lover to His Rhyme“, New York im Winter 1962. Aufruf: python3 prompts.py"""
import json, math, pathlib
LOOK = ('Silent story film scene, NOBODY sings or speaks, all mouths stay closed or simply smile. New York City, snowy Christmas Eve 1962. '
 '{WER}'
 '{BRIEF}')
NOW = 'He wears a tailored dark charcoal-navy wool overcoat and a burgundy scarf. She wears a forest-green wool coat, cream knit scarf and cream wool gloves.'
PAST = 'A memory from one year before: warm golden faded color, soft glow. He wears a light grey wool coat, she wears a red wool coat with a white scarf.'
HOME = 'Indoors: he wears a white shirt and dark sweater, she wears an elegant dark green 1960s dress with long sleeves.'
END = ('Look: authentic 1960s color film, 35mm grain, rich Kodachrome-like tones, soft falling snow, period cars, hats and coats of 1962, old street lamps. '
 'Strictly no modern buildings, no modern cars, no phones, no screens. No readable text, no brand logos. Cinematic 9:16 vertical, slow elegant camera, natural acting, photorealistic.')
WER = {'beide': 'The man is the person in the first reference image, the woman is the person in the second reference image; keep their faces exactly. ',
 'er': 'The man is the person in the reference image; keep his face exactly. ',
 'sie': 'The woman is the person in the reference image; keep her face exactly. ',
 'keiner': ''}
BRIEF = 'Important prop: a folded cream letter tied with a thin red ribbon and a small sprig of holly.'
OHNE_BRIEF = {8, 10, 12, 13, 14, 15, 16}  # Clip 5 zeigt ihn versehentlich, die Regel kam erst nach der Probe
BLICK = ' Wide establishing views show the landmark clearly. Nobody ever looks into the camera.'  # ab der zweiten Runde
PROBE = {3, 5, 8, 14}
SOLO = {1: 'er', 2: 'er', 4: 'keiner', 6: 'sie', 7: 'sie', 8: 'er', 9: 'sie', 10: 'er', 11: 'sie', 12: 'er'}
KLEID = {'er': 'He wears a tailored dark charcoal-navy wool overcoat and a burgundy scarf.',
 'sie': 'She wears a forest-green wool coat, cream knit scarf and cream wool gloves.',
 'keiner': 'The messenger is an adult man in a brown wool jacket and flat cap.'}
REF = {'er': ['a1c319b2-a2c5-4238-8323-250af29e898f'], 'sie': ['a7e1d19d-9959-4e0c-a465-f5f61b6b7090'], 'keiner': []}
REF['beide'] = REF['er'] + REF['sie']
S = [
 (0, 8.53, NOW, 'Ankunft', 'Fähre, Freiheitsstatue, Skyline', '(Vorspiel)',
  '0:00-0:04: blue winter dusk, a 1960s harbor ferry glides past the snow-dusted Statue of Liberty toward the lower Manhattan skyline of 1962. 0:04-0:09: he stands at the rail holding the cream letter with the red ribbon, looks at the city, hopeful and nervous.'),
 (8.53, 16.97, NOW, 'Die letzten Zeilen', 'Grand Central Terminal', '(Vorspiel)',
  '0:00-0:04: main concourse of Grand Central Terminal, tall windows, shafts of light, round clock, crowd in winter coats. 0:04-0:09: he sits on a wooden bench, writes the last line of the letter with a fountain pen, looks at a small black-and-white photo of a smiling woman with dark hair, then ties the red ribbon.'),
 (16.97, 25.40, NOW, 'Der Bote', 'Fifth Avenue und Brownstone-Haus', 'Go seek her out, my rhyme, her of the cruel heart',
  '0:00-0:05: snowy Fifth Avenue with period cars, he hands the letter to a friendly adult bicycle messenger in a flat cap, who nods and rides off. 0:05-0:09: in a tall window of a snowy Brooklyn Heights brownstone she stands with crossed arms, frowning, sad and proud, looking into the snow.'),
 (25.40, 33.87, NOW, 'Der Brief reist', 'Washington Square Arch, Greenwich Village', 'And with your softest chime, and with your blandest art',
  '0:00-0:05: the bicycle messenger rides under the lit Washington Square Arch in Greenwich Village, past a small brass band and people with lanterns, ringing his bicycle bell. 0:05-0:09: close-up of the letter with holly in his shoulder bag, snowflakes landing on the red ribbon, townhouses of Greenwich Village gliding by.'),
 (33.87, 46.63, PAST, 'Rückblende', 'Eisbahn am Rockefeller Center', 'Plead that this merry time may see her frowns depart',
  '0:00-0:07: the couple skates hand in hand on the ice rink at Rockefeller Center below the giant lighted Christmas tree and the golden statue, spinning and laughing. 0:07-0:13: at the edge of the rink a silent quarrel, he looks at his watch and turns to leave, she lets go of his hand, turns away hurt and walks off alone through the snow while the light fades to cold blue.'),
 (46.63, 55.12, NOW, 'Der Brief kommt an', 'Brooklyn Heights mit Brooklyn Bridge', 'And whisper, ah, so low! (And mark ye if she sigh!)',
  '0:00-0:04: she opens the door of the brownstone, the Brooklyn Bridge glows at the end of the snowy street, the letter lies on the snowy doorstep. 0:04-0:09: close-up, she unties the ribbon, reads silently, sighs softly, her breath visible in the cold air.'),
 (55.12, 63.63, NOW, 'Mistelzweige', 'Schaufenster an der Fifth Avenue', 'That sprays of mistletoe are plucked to hang on high',
  '0:00-0:05: she walks along glowing department store Christmas windows on Fifth Avenue, the letter in her hand. 0:05-0:09: she stops under a big hanging bunch of mistletoe at a shop entrance, looks up, remembers, her frown begins to soften.'),
 (63.63, 76.44, NOW, 'Er wartet', 'Times Square und Flatiron Building', 'That holly berries glow, that Christmas-tide is nigh',
  '0:00-0:06: Times Square at night in the snow, glowing 1960s neon with abstract unreadable shapes, big yellow Checker taxis, he walks alone through the crowd and buys a sprig of red holly from a street stall. 0:06-0:13: beside the snowy Flatiron Building he stands under a street lamp with the holly in his hand, waiting, looking at every passer-by.'),
 (76.44, 87.18, NOW, 'Die Stadt leuchtet', 'Empire State Building, Checker-Taxi', '(Zwischenspiel)',
  '0:00-0:05: majestic aerial flight around the snow-covered Empire State Building above the lights of 1962 Manhattan. 0:05-0:11: she sits in the back of a Checker taxi with the letter on her lap, city lights sliding over her face, undecided.'),
 (87.18, 97.97, NOW, 'Ohne Hoffnung', 'Aussichtsplattform des Empire State Building', '(Zwischenspiel)',
  '0:00-0:06: he stands alone on the open observation deck of the Empire State Building in wind and snow, the glittering city below. 0:06-0:11: close-up, he looks at the holly in his hand, lowers his head and slowly walks away.'),
 (97.97, 106.66, NOW, 'Das Lächeln', 'Brooklyn Bridge', 'And if ye win one smile, O speed ye hither swift!',
  '0:00-0:05: on the wooden walkway of the Brooklyn Bridge between the gothic towers, snow falling, she reads the last line of the letter and for the first time smiles, radiant. 0:05-0:09: she presses the letter to her heart and starts to run toward Manhattan, coat and scarf flying.'),
 (106.66, 115.37, NOW, 'Gesenkter Blick', 'Bow Bridge, Central Park', 'From eyes cast down the while the aching gloom will lift',
  '0:00-0:05: he stands alone on Bow Bridge in snowy Central Park, eyes cast down, the old apartment towers behind bare trees. 0:05-0:09: he hears footsteps in the snow, slowly raises his eyes, his face lights up in disbelief.'),
 (115.37, 126.29, NOW, 'Der Schnee blüht', 'Ulmenallee „The Mall“, Central Park', 'And in the orchard aisle will flower the frozen drift',
  '0:00-0:05: the long elm avenue of The Mall in Central Park at night, frost on the branches begins to sparkle and looks like white blossoms, street lamps glow. 0:05-0:11: he stands at one end, she at the other end of the avenue, they see each other and run toward each other through a swirl of glittering snow.'),
 (126.29, 135.03, NOW, 'Wiedersehen', 'Ulmenallee, Nahaufnahme', 'More I that ray will prize than pearls of orient birth',
  '0:00-0:04: they stop one step apart, she smiles at him, he tucks the sprig of holly on her coat. 0:04-0:09: they embrace tightly, camera circles them slowly, tears of joy, snow sparkling like pearls in her black hair.'),
 (135.03, 143.81, NOW, 'Der Himmel strahlt', 'St. Patrick’s Cathedral, Baum am Rockefeller Center', '’Twill set the wintry skies a-dazzle over earth',
  '0:00-0:04: swinging bells and snowy twin spires of St. Patrick’s Cathedral on Fifth Avenue, warm light from the open doors. 0:04-0:09: the couple stands arm in arm before the giant Christmas tree at Rockefeller Center as all its lights blaze up, the snowy night sky above them glitters.'),
 (143.81, 152.63, NOW, 'Heimfahrt', 'Pferdekutsche am Central Park', 'And love, in lilied guise, will light the Christmas hearth',
  '0:00-0:09: a horse-drawn carriage with lanterns rolls along snowy Central Park past the old Plaza Hotel, the couple sits close together under a blanket, her head on his shoulder, both smiling peacefully.'),
 (152.63, 168.80, HOME, 'Das Weihnachtsfeuer', 'Brownstone-Wohnung, Brooklyn Bridge, Skyline', 'And love, in lilied guise, will light the Christmas hearth',
  '0:00-0:07: a cozy 1960s brownstone living room, he lights the fire in the fireplace, she places the cream letter with the red ribbon on the mantelpiece between white lilies and candles. 0:07-0:11: they stand arm in arm before the fire, forehead to forehead, smiling. 0:11-0:17: the camera glides back through the frosty window into the snow and rises until the Brooklyn Bridge and the glittering 1962 Manhattan skyline lie under one bright star.'),
]
if __name__ == '__main__':
    out = []
    for n, (a, b, kleid, titel, ort, text, bild) in enumerate(S, 1):
        assert n == 1 or a == S[n-2][1]
        wer = SOLO.get(n, 'beide'); kleid = KLEID.get(wer, kleid)
        out.append(dict(clip=n, titel=titel, ort=ort, lied_von=a, lied_bis=b, duration=math.ceil(b - a), zeile=text, referenzen=REF[wer], prompt='\n'.join([LOOK.replace('{WER}', WER[wer]).replace('{BRIEF}', '' if n in OHNE_BRIEF else BRIEF).strip(), kleid, bild, END + ('' if n in PROBE else BLICK)])))
    h = pathlib.Path(__file__).parent
    (h/'prompts.json').write_text(json.dumps(out, ensure_ascii=False, indent=1))
    ges = sum(o['duration'] for o in out)
    mmss = lambda t: f'{int(t//60)}:{t%60:05.2f}'
    rows = '\n'.join(f"| {o['clip']} | {mmss(o['lied_von'])}–{mmss(o['lied_bis'])} | {o['duration']} s | {o['titel']} | {o['ort']} | {o['zeile']} |" for o in out)
    (h/'drehbuch.md').write_text(f"""# „A Lover to His Rhyme“ – New York, Heiligabend 1962

Stand 22. Dezember 2026. Das Lied ist fertig, der Nutzer hat {ges} Credits für das Video zugesagt. Alle 17 Clips sind erzeugt (Kennungen in `jobs.json`) und mit `schnitt.py` auf die Zeitmarken geschnitten: 168,79 s, 720x1280, 24 fps, noch ohne Ton. Die stumme Fassung hat der Nutzer bekommen.

Im Schnitt behoben: Clip 5 ohne den Brief in der Rückblende, Clip 8 endet vor dem Blick in die Kamera, Clip 13 vor der Umarmung, Clip 9 anfangs ohne heutige Hochhäuser, Clip 2 ohne bunte Bildschirme. Clip 17 zeigte am Ende die heutige Skyline; dort steht jetzt der Anfang von Clip 1 mit einem Stern.

Fassung mit Ton: in Suno mit `video-assemble` kostenlos aus dem stummen Video und Version A zusammengesetzt (Rendering ast_01a29ffb-07f1-76de-94db-a0e77cb085f9, Bearbeitung cmp_01a29ffb-0622-73d8-9a19-55ccec1582aa). Die erste Fassung ast_01a29ff7-760e-783f-b1e0-2296f580bf76 hat ein schwarzes Vorschaubild und kann weg. Beides ist nicht veröffentlicht.

Offen: Hook in der Suno-App veröffentlichen (kann nur der Nutzer). Datei mit Ton herunterladen, sobald Suno den Download wieder erlaubt.

- **Lied:** Text von Clinton Scollard (1860–1932), Beschreibung in `liedbeschreibung.md`. Zwei Fassungen, beide privat:
  - A: b8a2b8e1-8666-44cc-9983-815c187ce1ca, 168,8 s, 111,5 Schläge pro Minute, E-Dur (Grundlage dieses Drehbuchs)
  - B: 13d769b4-7dc4-41ca-93f0-4ed00af52caa, 168,2 s
- **Verworfen:** „Christmas Fancies“ (Ella Wheeler Wilcox), e2349500-99ec-45a7-8624-e47443a4e067 und 818b0bc6-4a62-4c0d-baa0-064eabfc15d0, weil beide länger als 3 Minuten sind.
- **Offen:** Der Suno-Download von Fassung A braucht ein Download-Guthaben, das Konto hat gerade 0.
- **Modell:** Muse Video 2, 9:16, 720p, {len(out)} Clips, {ges} s = {ges} Credits. Niemand singt, der Ton der Clips wird verworfen.
- **Referenzen:** Mann a1c319b2-a2c5-4238-8323-250af29e898f, Frau a7e1d19d-9959-4e0c-a465-f5f61b6b7090
- **Geschichte:** Ein Jahr nach einem Streit schickt er ihr sein Gedicht als Brief. Der Brief reist durch New York, gewinnt ihr ein Lächeln ab und führt die beiden wieder zusammen.
- **Schnitt:** Jeder Szenenwechsel liegt auf dem ersten Schlag eines Taktes.

| Clip | Zeit im Lied | Länge | Szene | Ort | Liedzeile |
|---|---|---|---|---|---|
{rows}

Die vollständigen Anweisungen stehen in `prompts.py` und `prompts.json`.
""")
    print(len(out), ges, max(len(o['prompt']) for o in out))
