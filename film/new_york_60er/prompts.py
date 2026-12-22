"""Anweisungen fuer Muse Video 2: „Bells Across the Snow“, New York im Winter 1962. Aufruf: python3 prompts.py"""
import json, math, pathlib
LOOK = ('Silent story film scene, NOBODY sings or speaks, all mouths stay closed or simply smile. New York City, snowy Christmas Eve 1962. '
 'The man is the person in the first reference image, the woman is the person in the second reference image; keep their faces exactly.')
NOW = 'He wears a tailored dark charcoal-navy wool overcoat, burgundy scarf and a grey felt hat. She wears a forest-green wool coat, cream knit scarf and cream wool gloves.'
PAST = 'A happy memory from years before: warm golden faded color, soft glow. He wears a light grey wool coat without a hat, she wears a red wool coat with a white scarf.'
END = ('Look: authentic 1960s color film, 35mm grain, rich Kodachrome-like tones, soft falling snow, period cars, hats and coats of 1962, old street lamps. '
 'Strictly no modern buildings, no modern cars, no phones, no screens. No readable text, no brand logos. Cinematic 9:16 vertical, slow elegant camera, natural acting, photorealistic.')
S = [
 (0.00, 10.94, NOW, 'Ankunft', 'Fähre, Freiheitsstatue, Skyline', '(Musik)',
  '0:00-0:05: wide shot at blue dusk, a 1960s harbor ferry glides past the snow-dusted Statue of Liberty toward the lower Manhattan skyline of 1962. 0:05-0:11: on deck he stands alone at the rail with a small leather suitcase, looks at an old black-and-white photograph of himself and the woman, then up at the city, hopeful and nervous.'),
 (10.94, 20.65, NOW, 'Knapp vorbei', 'Grand Central Terminal', 'Is it really come again, with its memories … with its joy and with its pain',
  '0:00-0:05: main concourse of Grand Central Terminal, shafts of light, crowds in winter coats, he walks through with his suitcase and looks for one face; around him other couples embrace. 0:05-0:10: the camera glides past the round clock on the information booth and finds the woman on the other side, walking away; they pass within a few steps and do not see each other.'),
 (20.65, 30.35, NOW, 'Der Kranz', 'Fifth Avenue', 'There’s a minor in the carol … with the holly wreath to-night',
  '0:00-0:05: snowy Fifth Avenue at dusk, glowing department store Christmas windows, period taxis, she walks slowly among cheerful shoppers. 0:05-0:10: she stops at a green holly wreath with red berries, touches it gently with her glove; her thoughtful, sad face is reflected in the window glass.'),
 (30.35, 41.26, NOW, 'Stille', 'Bow Bridge, Central Park', 'And the hush is never broken … to the bells across the snow',
  '0:00-0:06: Bow Bridge in Central Park in deep untouched snow at twilight, bare trees, she stands alone in the middle of the bridge, complete stillness. 0:06-0:11: the first bright star appears above the old apartment towers beyond the park; she lifts her head as if she heard distant bells and looks at the star.'),
 (41.26, 50.96, PAST, 'Rückblende 1', 'Washington Square Arch, Greenwich Village', '’Tis not so very long since other voices blended with the carol and the song',
  '0:00-0:05: under the Washington Square Arch in Greenwich Village young people with an acoustic guitar and lanterns stand in the snow, the couple arrives arm in arm, laughing. 0:05-0:10: he puts a small sprig of holly in her hair, she laughs, they look at each other in love.'),
 (50.96, 60.67, PAST, 'Rückblende 2', 'Eisbahn am Rockefeller Center', 'If we could but hear them singing … if we could but see the radiance',
  '0:00-0:07: the couple skates hand in hand on the ice rink at Rockefeller Center below the giant lighted Christmas tree and the golden statue, they spin and laugh. 0:07-0:10: close-up of their gloved hands holding each other, then the hands slowly slip apart and the light fades to cold blue.'),
 (60.67, 70.97, NOW, 'Die Träne', 'Brooklyn Bridge', 'There would be no sigh to smother, no hidden tear to flow',
  '0:00-0:06: the wooden walkway of the Brooklyn Bridge in falling snow at night, gothic stone towers and cables, she walks alone toward the camera, the 1962 Manhattan skyline glitters behind her. 0:06-0:11: close-up, a single tear on her cheek, she wipes it away and smiles bravely at the lights.'),
 (70.97, 81.28, NOW, 'Da ist sie!', 'Times Square', '(Musik)',
  '0:00-0:04: Times Square at night in the snow, glowing 1960s neon lights with abstract unreadable shapes, big yellow Checker taxis, he sits in the back of a taxi and looks out of the window. 0:04-0:07: he suddenly sees the green coat and cream scarf in the crowd, his eyes widen. 0:07-0:11: he jumps out into the snow and pushes through the crowd, but she has disappeared; he turns around searching.'),
 (81.28, 90.99, NOW, 'Die Türen schließen', 'Alte U-Bahn-Station', '(Musik)',
  '0:00-0:04: an old tiled New York subway station of the 1960s, he runs down the stairs holding his hat. 0:04-0:10: she stands inside a vintage subway car, the doors close, their eyes meet through the window, both lay a hand on the glass for a moment, then the train pulls away and he is left alone on the platform.'),
 (90.99, 100.69, NOW, 'Ohne Hoffnung', 'Empire State Building', 'This never more can be; we cannot bring again the days of our unshadowed glee',
  '0:00-0:04: aerial view of the snow-covered Empire State Building at night above the lights of 1962 Manhattan. 0:04-0:10: on its open observation deck he stands alone in the wind, looks at the old photograph, closes his eyes and lowers his head; snowflakes land on the picture.'),
 (100.69, 110.39, NOW, 'Die Glocken', 'St. Patrick’s Cathedral und Flatiron Building', 'But Christmas, happy Christmas … brings holy gladness still',
  '0:00-0:04: the bells swing in the snowy spires of St. Patrick’s Cathedral, warm light pours out of the open doors on Fifth Avenue. 0:04-0:07: beside the Flatiron Building she stops in the snow, hears the bells and begins to smile. 0:07-0:10: on another snowy avenue he hears them too, looks up and starts to run.'),
 (110.39, 120.09, NOW, 'Wiedersehen', 'Weihnachtsbaum am Rockefeller Center', 'For peace and hope may brighten, and patient love may glow',
  '0:00-0:04: the plaza at Rockefeller Center at night, the giant lighted Christmas tree, falling snow; the crowd parts and the two see each other from opposite sides. 0:04-0:10: they run toward each other, his hat falls into the snow, they embrace tightly under the tree while the camera circles them, tears of joy.'),
 (120.09, 139.60, NOW, 'Heimweg', 'Pferdekutsche, Bow Bridge, Skyline', 'As we listen in the starlight to the bells across the snow',
  '0:00-0:07: a horse-drawn carriage rolls through snowy Central Park, the couple sits close together under a blanket, her head on his shoulder. 0:07-0:13: hand in hand they stand on Bow Bridge in the starlight and look at each other, forehead to forehead. 0:13-0:20: the camera rises slowly above the bridge and the white park until the whole glittering 1962 Manhattan skyline lies under one bright star.'),
]
if __name__ == '__main__':
    out = []
    for n, (a, b, kleid, titel, ort, text, bild) in enumerate(S, 1):
        d = math.ceil(b - a - .01)
        out.append(dict(clip=n, titel=titel, ort=ort, lied_von=a, lied_bis=b, duration=d, zeile=text, prompt='\n'.join([LOOK, kleid, bild, END])))
    h = pathlib.Path(__file__).parent
    (h/'prompts.json').write_text(json.dumps(out, ensure_ascii=False, indent=1))
    ges = sum(o['duration'] for o in out)
    rows = '\n'.join(f"| {o['clip']} | {o['lied_von']:.2f}–{o['lied_bis']:.2f} | {o['duration']} s | {o['titel']} | {o['ort']} | {o['zeile']} |" for o in out)
    (h/'drehbuch.md').write_text(f"""# „Bells Across the Snow“ – New York, Heiligabend 1962

Stand 22. Dezember 2026. Noch nichts erzeugt, es fehlt die Zusage zum Preis ({ges} Credits).

- **Lied:** Suno 9a05b5b1-37db-49f6-b052-bd69b03f3d74, 139,6 s, 98,95 Schläge pro Minute. Text: Frances Ridley Havergal (1836–1879).
- **Ton für den Schnitt:** vier Ausschnitte aus den Higgsfield-Medien des Nutzers (515f0bac…, 2d0e8b33…, 2212d2c9…, 3eb4d96c…), zusammen genau 139,6 s.
- **Modell:** Muse Video 2, 9:16, 720p, {len(out)} Clips, {ges} s = {ges} Credits. Niemand singt, der Ton der Clips wird verworfen.
- **Referenzen:** Mann a1c319b2-a2c5-4238-8323-250af29e898f, Frau a7e1d19d-9959-4e0c-a465-f5f61b6b7090
- **Geschichte:** Ein Paar hat sich vor Jahren verloren. An Heiligabend suchen beide einander an den Orten, an denen sie glücklich waren, verpassen sich immer wieder, und die Glocken führen sie zusammen.
- **Schnitt:** alle Szenenwechsel liegen auf einem Taktschlag.

| Clip | Zeit im Lied | Länge | Szene | Ort | Liedzeile |
|---|---|---|---|---|---|
{rows}

Die vollständigen Anweisungen stehen in `prompts.py` und `prompts.json`.
""")
    print(len(out), ges, [o['duration'] for o in out], max(len(o['prompt']) for o in out))
