"""Anweisungen fuer Muse Video 2: „On Broadway“, New York im Sommer 1977. Aufruf: python3 prompts.py [requests.json]"""
import hashlib, json, pathlib, sys
L = 'Silent story film scene, NOBODY sings or speaks, all mouths stay closed or simply smile. New York City, Broadway and Times Square, a warm summer night in 1977. '
W = {'b': 'The man is the person in the first reference image, the woman is the person in the second reference image; keep their faces exactly. ',
 'e': 'The man is the person in the reference image; keep his face exactly. ',
 's': 'The woman is the person in the reference image; keep her face exactly. ', 'k': ''}
HE = 'He is an electrician who changes light bulbs on theater signs: light blue work shirt with rolled-up sleeves, dark work trousers, brown leather tool belt.'
SHE = 'She wears a long-sleeved emerald-green 1970s shirt dress with a pointed collar, fitted waist and knee-length skirt, small gold earrings and a small tan shoulder bag; shoulder-length black hair.'
K = {'b': HE + ' ' + SHE, 'e': HE, 's': SHE, 'k': ''}
E = ('Look: authentic late 1970s color film, 35mm grain, saturated golden, red and blue neon light, soft halation around the bulbs, yellow Checker cabs, clothes and hair of 1977. '
 'Signs only show abstract glowing shapes, no readable text, no brand logos, no modern screens, no phones, no modern cars. Cinematic 9:16 vertical, elegant camera, natural acting, photorealistic. '
 'Nobody ever looks into the camera.')
M, F = 'a1c319b2-a2c5-4238-8323-250af29e898f', 'a7e1d19d-9959-4e0c-a465-f5f61b6b7090'
R = {'b': [M, F], 'e': [M], 's': [F], 'k': []}
V = 'the old theater marquee, its edge lined with one long row of big round golden light bulbs'
D = V + '; all bulbs glow except exactly ONE dark bulb in the middle of the row'
# Beginn im Lied (erste Schlaege), Dauer, Personen, Titel, Ort, Textzeile, Bild
S = [
 (0, 9, 's', 'Allein im Trubel', 'Times Square', '(Vorspiel)', f'0:00-0:05: she stands completely still in the middle of the crowded Times Square sidewalk while the crowd and yellow cabs rush past her as blurred streaks of light, she looks lonely. 0:05-0:09: she looks up, above her is {D}.'),
 (8.854, 8, 'e', 'Der Mann am Schild', 'Theaterdach am Broadway', '(Vorspiel)', '0:00-0:04: high above Broadway at night he stands securely on a metal maintenance platform behind a giant glowing theater sign, thousands of colored lights and the busy avenue far below him. 0:04-0:08: close-up, he screws a round golden light bulb into its socket, it lights up and warms his thoughtful face.'),
 (17.012, 8, 's', 'Gegen den Strom', 'Broadway', 'About me young and careless feet linger along the garish street', '0:00-0:04: low camera close to the ground, many pairs of 1970s platform shoes and bell-bottom trousers stroll over the shining sidewalk in neon light. 0:04-0:08: laughing young couples come toward the camera, she walks alone in the opposite direction, seen from the side.'),
 (25.207, 12, 'e', 'Hundert Schilder', 'Broadway von oben', 'Above, a hundred shouting signs shed down their bright fantastic glow', '0:00-0:06: spectacular slow camera flight along the whole canyon of Broadway at dusk while hundreds of colorful neon signs flare up one after the other from front to back. 0:06-0:12: on his metal platform he pulls a big switch, a huge wall of golden bulbs behind him lights up in a running wave.'),
 (37.487, 12, 'b', 'Von oben entdeckt', 'Times Square von oben', 'Upon the merry crowd and lines of moving carriages below', '0:00-0:05: view straight down from a high roof, long lines of yellow Checker cabs and a dense merry crowd flow like rivers of light. 0:05-0:09: he leans on the railing of his platform and looks down, suddenly attentive. 0:09-0:12: his view from above, everybody moves, only the woman in the emerald-green dress stands still.'),
 (49.753, 8, 's', 'Lichter im Gesicht', 'Unter dem Theatervordach', 'Oh wonderful is Broadway—only my heart, my heart is lonely', '0:00-0:08: slow push-in to a close-up of her face under a glowing theater marquee, red, gold and blue lights wander over her cheeks and sparkle in her eyes, she first smiles in wonder, then the smile fades into quiet loneliness, happy couples blurred behind her.'),
 (57.912, 8, 'e', 'Abendbrot auf dem Dach', 'Dach über dem Broadway', 'My heart, my heart is lonely', '0:00-0:04: wide view, he sits alone on a flat rooftop between water tanks and the backs of giant glowing signs, the lit Empire State Building in the distance. 0:04-0:08: he unwraps a sandwich, a second place beside him is empty, he looks at it and then out over the glittering city.'),
 (66.075, 8, 'b', 'So nah, so fern', 'Theaterfassade', 'Oh wonderful is Broadway—only my heart, my heart is lonely', f'0:00-0:08: one wide vertical shot of a theater facade: at the top he works on his platform on {D}, far below on the sidewalk she stands alone in the crowd; the camera glides slowly down from him over the sea of golden bulbs to her, neither of them sees the other.'),
 (74.234, 8, 'b', 'Zu spät', 'Vor dem Theater', 'My heart, my heart is lonely', '0:00-0:04: he hurries down a steel fire escape on the side of the theater, hopeful. 0:04-0:08: he reaches the sidewalk and pushes through the crowd, far away the emerald-green dress disappears around a corner, he stops, breathing hard, and lowers his head.'),
 (82.396, 8, 'k', 'Die Glitzertruppe', 'Broadway', 'Desire naked, linked with Passion, goes strutting by in brazen fashion', '0:00-0:08: a proud adult theater dance troupe, men and women in high-necked long-sleeved floor-length costumes covered with gold and red sequins, tall feather headdresses, struts arm in arm along the neon-lit sidewalk, passers-by applaud, reflections of light everywhere, playful and glamorous.'),
 (90.555, 8, 's', 'Die Garderobe', 'Theatergarderobe', 'From playhouse, cabaret and inn', '0:00-0:04: red velvet theater foyer with golden wall lamps, she works behind the counter of the coat check and hands a light summer coat to a happy elegant couple. 0:04-0:08: the couple leaves arm in arm, she stays behind alone between long rows of empty hangers and looks after them.'),
 (98.703, 8, 's', 'Regenbogenlichter', 'Broadway im Regen', 'The rainbow lights of Broadway blaze', '0:00-0:04: sudden warm summer rain, close to the ground, all the neon colors of Broadway shimmer like a rainbow in the puddles, cab wheels splash through. 0:04-0:08: she steps out of the theater door, holds her palm into the glittering rain, a small smile.'),
 (106.869, 8, 'b', 'Wie im Traum', 'Disco', 'All gay without, all glad within; as in a dream I stand and gaze', '0:00-0:08: a dream, soft glow and golden haze, a huge mirror ball throws thousands of points of light, the couple dances an elegant disco dance alone on a glowing colored dance floor, he turns her under his arm, her skirt swings, both laugh; he wears a cream-colored 1970s suit with a buttoned dark shirt, she wears her emerald-green dress.'),
 (115.023, 8, 's', 'Aufgewacht', 'Unter dem Theatervordach', 'At Broadway, shining Broadway—only my heart is lonely', f'0:00-0:08: after the rain, wet shining street, she stands alone under {D}, the crowd has become thin, she looks up at the one dark bulb and gently touches her heart.'),
 (123.158, 8, 'e', 'Die eine Lampe', 'Theatervordach', 'My heart, my heart is lonely', '0:00-0:04: he climbs quickly up a steel ladder at the theater facade at night, one single golden light bulb safely in his shirt pocket. 0:04-0:08: he lies on top of the marquee, reaches over the edge to the one dark bulb in the row of glowing bulbs and unscrews it, concentrated, hopeful.'),
 (131.312, 8, 'b', 'Sie leuchtet', 'Theatervordach', 'Oh wonderful is Broadway—only my heart is lonely', '0:00-0:04: seen from below, his hand turns the new bulb in the middle of the row under the theater marquee, it flares up brighter and warmer than all the others. 0:04-0:08: her upturned face is flooded with golden light, she is astonished, above the edge of the marquee he appears and smiles down at her, she smiles back.'),
 (139.455, 8, 'b', 'Gegenüber', 'Vor dem Theater', 'My heart, my heart is lonely', '0:00-0:04: he steps off the ladder onto the wet empty sidewalk, the two stand a few steps apart, shy. 0:04-0:08: close-up in profile, golden light between them, he offers her his open hand, she lays her hand in his.'),
 (147.593, 8, 'b', 'Broadway gehört uns', 'Leerer Times Square', 'Oh wonderful is Broadway—only my heart is lonely', '0:00-0:08: the couple dances joyfully in the middle of the completely empty wet Times Square, all neon signs reflecting around them, the camera circles them in one flowing movement, he turns her, she laughs, wide view with the whole glowing canyon of light.'),
 (155.735, 9, 'b', 'Eine Lampe bleibt', 'Theater im Morgengrauen', 'My heart, my heart is lonely', '0:00-0:05: blue early dawn, the couple sits close together on the curb in front of the theater, her head on his shoulder, behind them the neon signs of Broadway go out one after the other. 0:05-0:09: the camera rises to the row of bulbs on the edge of the marquee, all bulbs are dark now, only ONE single bulb in the middle still glows warm and golden.'),
]
ENDE = 165.0
def prompt(wer, bild, n):
    kleid = K[wer]
    if n == 13: kleid = ''
    return '\n'.join(x for x in [(L + W[wer]).strip(), kleid, bild, E] if x)
if __name__ == '__main__':
    h = pathlib.Path(__file__).parent
    out = [dict(clip=n, titel=t, ort=o, lied_von=a, lied_bis=(S[n][0] if n < len(S) else ENDE), duration=d, zeile=z, referenzen=R[w], prompt=prompt(w, b, n)) for n, (a, d, w, t, o, z, b) in enumerate(S, 1)]
    ges = sum(o['duration'] for o in out)
    req = [dict(index=o['clip'], params=dict(model='muse_video_2_0', duration=o['duration'], aspect_ratio='9:16', medias=[dict(value=x, role='image_references') for x in o['referenzen']], prompt=o['prompt'])) for o in out]
    P = (1, 8, 16)
    probe = [r for r in req if r['index'] in P]; rest = [r for r in req if r['index'] not in P]
    b = json.dumps(dict(probe=probe, a=rest[:8], b=rest[8:]), ensure_ascii=False).encode()
    print(len(out), 'Clips', ges, 's', hashlib.sha256(b).hexdigest()[:16])
    if len(sys.argv) > 1: pathlib.Path(sys.argv[1]).write_bytes(b); sys.exit()
    (h/'prompts.json').write_text(json.dumps(out, ensure_ascii=False, indent=1))
    mm = lambda t: f'{int(t//60)}:{t%60:05.2f}'
    rows = '\n'.join(f"| {o['clip']} | {mm(o['lied_von'])}–{mm(o['lied_bis'])} | {o['duration']} s | {o['titel']} | {o['ort']} | {o['zeile']} |" for o in out)
    (h/'drehbuch.md').write_text((h/'kopf.md').read_text().replace('{GES}', str(ges)) + '\n| Clip | Lied | Länge | Szene | Ort | Text |\n|---|---|---|---|---|---|\n' + rows + '\n')
