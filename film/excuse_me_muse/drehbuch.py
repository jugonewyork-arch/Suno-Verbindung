"""Anime-Film „Excuse Me, Muse“, Lied Fassung A, ganzes Lied 0:00-3:22. Aufruf: python3 drehbuch.py [requests.json]"""
import json, sys, pathlib
HIER = pathlib.Path(__file__).parent
STIL = 'Bold high-energy 2D anime action film, sakuga animation, thick dynamic ink lines, hard cel shading, subtle halftone, impact frames, extreme camera angles, fast hard cuts, vertical 9:16. New York in the winter of 1913. '
NACHT = 'Colors: midnight blue and black, furnace orange, splashes of red and cyan. '
TRAUM = 'Colors: soft pink, azure blue, white marble and gold. '
GRAU = 'Colors: cold blue grey, almost monochrome, with single accents of red. '
GOLD = 'Colors: midnight blue against blazing gold light, red accents, purple silk. '
b = HIER / 'bilder.json'
BILD = json.loads(b.read_text()) if b.exists() else {}
REF = {
 'l': 'is LEO, an adult man: keep his face, wild dark-brown hair with marble dust, small goatee, off-white shirt with rolled sleeves, black braces, charcoal trousers, red neckerchief, iron hammer. ',
 'u': 'is THE MUSE, a living marble statue of an adult woman: keep her white marble skin with golden veins, golden eyes, marble hair with golden laurel, long fully covering marble gown, small white marble lyre. ',
 'r': 'is ROSA, an adult weaver: keep her face, black braid, mustard-yellow headscarf, patched dark-blue coat, plain blank red flag. ',
 'k': 'is THE IRON COLOSSUS: a machine giant as tall as a house, black iron, gears and looms, three chimneys on the back, furnace in the chest, red furnace eyes, iron top hat, cape of purple silk shreds. ',
 't': 'shows the CLAY GIANTS: huge figures of reddish-brown clay with glowing golden cracks and golden eyes, a man with cap, a woman with headscarf, a bearded man. ',
 'o': 'is the place: snowy brick street at night, the gigantic black silk mill with high iron gates and a golden glass ballroom on its roof, tenements with fire escapes, the studio with the big slanted skylight. ',
}
ENDE = (' Show only what is described. No blood, no wounds, no guns. NOBODY speaks, sings or raps, all mouths stay closed. '
        'No text, no letters, no numbers, no subtitles, no logo, all flags are plain and blank. Never show the character sheets themselves, never show the same person twice in one picture. Full-frame picture without borders.')
# Beginn im Lied, Dauer des Clips, Bilder, Titel, Textzeile, Farbe, Handlung
S = [
(0.0, 11, 'lo', 'Hammer im Takt', '(Vorspiel, Schlagzeug)', NACHT,
 '0-4 s: the camera races through falling snow over the rooftops of the night city, dives steeply down to the slanted glowing skylight and straight through the glass into the studio. 4-7 s: LEO swings his iron hammer in a hard steady rhythm on a chisel, every blow a burst of sparks and white marble dust, low angle. 7-11 s: fast series of close-ups: the hammer head, his burning eyes, marble chips flying at the camera in slow motion.'),
(11.43092, 10, 'lu', 'Ein Gesicht im Stein', '(Vorspiel, helles Riff)', NACHT,
 '0-3 s: LEO circles a tall marble block on a wooden pedestal, moonlight from above, the camera circles against him. 3-6 s: two mighty blows, a big slab of marble breaks away and behind it appears the still, unmoving white stone face of THE MUSE with closed eyes. 6-10 s: he carefully wipes the dust from her stone cheek with his thumb, very close; a thin golden light begins to glow in the crack below his finger.'),
(21.42982, 10, 'lu', 'Die Muse erwacht', '(Vorspiel, Steigerung)', TRAUM,
 '0-3 s: golden veins race like lightning over the whole marble statue. 3-5 s: extreme close-up, THE MUSE opens her glowing golden eyes, shock wave of white dust. 5-10 s: she straightens up on her pedestal, the last pieces of raw stone fall from her marble gown, she raises her lyre; LEO is thrown back against his workbench and stares up at her, tools float weightless in golden light around him.'),
(31.42942, 10, 'lu', 'Rosa Wolken', "'Tis not the hour to sing of pink-hued vapors / So softly sailing under azure skies", TRAUM,
 '0-4 s: THE MUSE strokes her lyre, the studio roof dissolves into a bright azure sky, pink clouds pour in, LEO and THE MUSE float weightless among them. 4-7 s: he reaches out dreamily for a pink cloud. 7-10 s: the cloud turns into black factory smoke in his hand, three black chimneys shoot up through the pink clouds, he looks at his sooty fingers, his face hardens.'),
(41.42915, 10, 'luo', 'Im Schatten der Wimpern', "Nor of the shadow warm and so mysterious / Cast by the lashes of a woman's eyes", TRAUM,
 '0-4 s: extreme close-up of the golden eye of THE MUSE, the long stone lashes cast shadows on her marble cheek, slow and mysterious. 4-7 s: the camera flies into her iris: in the golden mirror a long column of freezing workers with torches marches through the snow. 7-10 s: LEO spins around to the studio window, red torchlight flickers over his determined face.'),
(51.42908, 10, 'luo', 'Durch die Scheibe', "'Tis not the time for soft euphonious sighing / And holding converse with pale lunar light", NACHT,
 '0-3 s: in a pale beam of moonlight THE MUSE plays her lyre and stretches out one hand to LEO to hold him back. 3-5 s: he shakes his head, grabs the iron hammer from the table, whip pan. 5-10 s: he runs and leaps through the giant slanted skylight, the glass explodes into thousands of glittering shards, extreme slow motion with him in mid-air above the snowy street, full moon behind him.'),
(61.43038, 10, 'luo', 'Über die Dächer', "'Tis not the hour for musing and for dreaming, / Excuse me, Muse, I must go out and fight", NACHT,
 '0-3 s: LEO lands on a snowy roof, rolls and sprints on, tracking camera close beside him. 3-6 s: he jumps over a deep street canyon from roof to roof, seen from far below. 6-8 s: he stops for a moment and looks back, far behind him THE MUSE stands small and white in the broken skylight. 8-10 s: he turns away, slides down an iron fire escape, sparks under his boots.'),
(71.42742, 10, 'lro', 'Der Marsch', '(Zwischenspiel, schwere Gitarren)', NACHT,
 '0-3 s: hundreds of workers, women and men in shabby coats, march in step through the snow towards the camera, the ground shakes with every step, at the front ROSA with the big plain red flag. 3-6 s: LEO drops from the fire escape into the snow beside her, they look at each other and nod. 6-10 s: huge aerial shot: the column with torches flows like a river of fire through the street towards the closed iron gates of the gigantic mill.'),
(81.42754, 10, 'lro', 'Die Stille vor dem Tor', '(Zwischenspiel, es wird leise)', GRAU,
 'Sudden silence and slow motion. 0-3 s: snowflakes hang almost still in the air, breath clouds in front of the serious faces of the crowd. 3-6 s: close-up, ROSA grips the pole of the red flag tighter, LEO beside her clenches his hammer. 6-8 s: a puddle in the snow, rings spread in it from a heavy tremor, once, twice. 8-10 s: behind the dark bars of the high iron gate two huge round red eyes light up.'),
(91.42562, 10, 'lko', 'Der Koloss', '(Zwischenspiel, volle Wucht)', NACHT,
 '0-3 s: the iron gates of the mill are blown off in an explosion of steam, bricks and sparks. 3-7 s: THE IRON COLOSSUS steps out, extreme low angle, street lamps bend under its foot, smoke shoots from its chimneys, the crowd runs back. 7-10 s: only LEO stays standing, tiny in the middle of the street with his hammer, wind tears at his hair, the giant shadow falls over him.'),
(101.42565, 10, 'lrk', 'Der leere Krug', 'And I will fight as long as infants suckle / In vain at parched breasts devoid of milk', GRAU,
 '0-4 s: inside a poor dark tenement room with frost on the window: a tired mother in a thick shawl holds her wrapped baby at a cold stove, on the table an empty milk bottle tipped over; ROSA puts her own coat around both. 4-6 s: hard cut to the street, extreme close-up of the furious eyes of LEO with sparks. 6-10 s: he charges at THE IRON COLOSSUS, slides on his knees through the snow under its stamping foot and smashes his hammer against its iron ankle, shower of sparks.'),
(111.42615, 10, 'r', 'Fäden aus Seide', 'As long as my poor sisters sell their bodies / For bread and rags, while parasites wear silk', NACHT,
 '0-4 s: inside the dark silk mill, endless rows of exhausted women at giant looms, ROSA among them, glowing purple silk threads are pulled out of their hands and run upwards. 4-7 s: the camera shoots upwards along the glowing threads through a glass floor. 7-10 s: above it in a golden glass ballroom arrogant rich men and women with white bird masks waltz in sumptuous flowing purple silk, coins rain down, below their feet through the glass the tired faces of the weavers.'),
(121.42533, 10, 'lk', 'Der Schlag zurück', 'As long as slave and master, thief and pauper / Remain such terms as may to man apply', NACHT,
 '0-4 s: LEO runs up along the giant iron arm of THE IRON COLOSSUS over spinning gears, jumps over bursts of steam, breathtaking tracking shot. 4-6 s: he strikes at the head with the hammer, the iron hammer shatters into pieces. 6-8 s: a gigantic iron hand swats him away. 8-10 s: he flies through the night and crashes through a brick wall into the dark studio among large unfinished clay sculptures, a cloud of dust.'),
(131.42362, 10, 'lut', 'Die Leier wird zur Waffe', "So long, I say, my lyre shall be a weapon, / My song shall be the rebel's battle cry", GOLD,
 '0-3 s: LEO kneels exhausted in the dust of the studio, THE MUSE bends down to him and holds out her white lyre with both hands. 3-6 s: he grips it, blinding light, the lyre melts and grows into a mighty war hammer of glowing gold with golden strings on the handle. 6-10 s: he rises and strikes the floor with the golden hammer, a ring of golden light races through the studio and the eyes of all the clay sculptures around him light up gold.'),
(141.42492, 10, 'lto', 'Die Tonriesen', "'Tis not the time for soft euphonious sighing / And holding converse with pale lunar light", GOLD,
 '0-3 s: the clay sculptures grow at furious speed into CLAY GIANTS and burst through the roof of the studio, beams and snow fly. 3-7 s: the giants storm down the street, the ground quakes, in front of them runs LEO with the glowing golden hammer, camera races backwards ahead of him. 7-10 s: the workers cheer with raised fists and run along with torches at the feet of the giants.'),
(151.42402, 10, 'ltk', 'Zum Sprung', "'Tis not the hour for musing and for dreaming, / Excuse me, Muse, I must go out and fight", GOLD,
 '0-3 s: the CLAY GIANTS crash into THE IRON COLOSSUS like a wave, clay fists against iron, shock waves blow the snow from the roofs. 3-6 s: LEO sprints up over the arm and shoulder of a clay giant. 6-10 s: he leaps high into the night sky, extreme slow motion, in front of the giant full moon he swings the glowing golden hammer over his head with both hands, below him the red eyes of the machine look up; the shot ends before the blow.'),
(161.42458, 10, 'ltk', 'Der goldene Hieb', '(Nachspiel, Schlagzeug)', GOLD,
 '0-3 s: the golden hammer of LEO hits THE IRON COLOSSUS on the shoulder, white and black impact frames, one of its three chimneys breaks off and crashes into the street. 3-7 s: raging the machine shoots hundreds of purple silk ropes from its cape, they wrap around the CLAY GIANTS and pull them to their knees. 7-10 s: LEO dodges the whipping silk ropes with flips and slides, very fast.'),
(171.4239, 10, 'luko', 'Gefesselt', '(Nachspiel, es wird still)', GRAU,
 '0-3 s: purple silk ropes catch LEO by arms and legs, the golden hammer slips from his hand and falls in slow motion into the snow, its light goes out. 3-6 s: silence, he hangs bound in the air in front of the glowing red eyes of THE IRON COLOSSUS. 6-10 s: up at the broken skylight of the studio stands THE MUSE, very slowly she sets one marble foot from her pedestal onto the edge of the roof, golden cracks blaze through her marble, her eyes flame up.'),
(181.42206, 10, 'lurk', 'Die Muse kämpft', '(Nachspiel, Steigerung)', GOLD,
 '0-3 s: THE MUSE leaps from the roof and races down along a tightly stretched silk rope like a white comet. 3-5 s: with a blade of golden light she cuts all the silk ropes around LEO in one single spin. 5-8 s: ROSA and dozens of workers pull together on thick ropes around the leg of THE IRON COLOSSUS, it staggers. 8-10 s: LEO and THE MUSE stand back to back in the snow, the golden hammer flares up again in his hands.'),
(191.42256, 11, 'luko', 'Seide für alle', '(Nachspiel, letzter Schlag)', GOLD,
 '0-3 s: LEO and THE MUSE fly side by side at the furnace chest of THE IRON COLOSSUS and drive the golden hammer into it together, blinding white impact frame. 3-7 s: the machine bursts into thousands of colourful silk ribbons and small gears that rain softly over the street, behind it the first red-gold sunrise shines through the open gates. 7-11 s: the workers catch the silk ribbons with raised hands, in the middle LEO, exhausted, looks at THE MUSE beside him and smiles with closed mouth; then he raises the golden hammer high to the sky, low angle, sun flare.'),
]
SCHLUSS = 202.48
def anfrage(i, s, extra=''):
    _, d, b, _, _, farbe, akt = s
    kopf = ''.join(f'Image {k} {REF[x]}' for k, x in enumerate(b, 1))
    return {'index': i, 'params': {'model': 'muse_video_2_0', 'duration': d, 'aspect_ratio': '9:16', 'prompt': STIL + farbe + kopf + akt + extra + ENDE,
            'medias': [{'role': 'image_references', 'value': BILD[x]} for x in b]}}
if __name__ == '__main__':
    print(len(S), 'Szenen', sum(s[1] for s in S), 's')
    beat = json.loads((HIER / 'schlaege.json').read_text())
    for s, e in zip(S, [t[0] for t in S[1:]] + [SCHLUSS]):
        assert s[0] in beat, s[0]; print(f'{s[0]:.2f} {e - s[0]:.2f} aus {s[1]} s  {s[3]}')
    if len(sys.argv) > 1:
        a = [anfrage(i, s) for i, s in enumerate(S, 1)]
        json.dump({'a': a[:10], 'b': a[10:]}, open(sys.argv[1], 'w'), ensure_ascii=False)
