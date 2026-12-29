"""Anime-Film „My Grief on the Sea“, Lied Fassung B von 0:17,8 bis 3:50,3. Aufruf: python3 drehbuch.py [requests.json] [Nummern]"""
import json, sys, pathlib
STIL = 'Emotional high-end 2D anime feature film, hand-drawn sakuga animation, crisp ink lines, soft cel shading, hand-painted backgrounds, dramatic light, expressive faces, fluid motion, cinematic dynamic camera, vertical 9:16. Ireland in the 1840s. '
STURM = 'Colors: slate blue, emerald, black clouds, violet-white lightning, small accents of crimson. '
WARM = 'Colors: warm gold, amber, soft green and crimson. '
MOND = 'Colors: moonlit silver, deep blue, soft green with small golden lights. '
GRAU = 'Colors: rainy grey blue, muted green, with the crimson shawl as the only strong color. '
BILD = json.loads(pathlib.Path(__file__).with_name('bilder.json').read_text()) if pathlib.Path(__file__).with_name('bilder.json').exists() else {}
REF = {
 'n': 'is NIAMH, an adult woman: keep her face, freckles, long copper-red hair, dark-green wool dress with cream blouse and brown boots. ',
 'c': 'is CORMAC, an adult man: keep his face, black curly hair, short stubble, long navy-blue coat, cream shirt and the torn strip of crimson cloth on his left wrist. ',
 's': 'is the ship and the storm sea: three-masted wooden ship with cream sails and one ochre stripe on the dark hull, giant emerald waves, foam like galloping horses. ',
 'C': 'is CORMAC, an adult man: keep his face, black curly hair, short stubble, long navy-blue coat and cream shirt; in this earlier memory his wrists are bare, without any cloth. ',
 'S': 'is only the model for the ship: three-masted wooden ship with cream sails and one ochre stripe on the dark hull; ignore its storm, lightning and foam horses. ',
 'k': 'is the coast: high green cliffs, round stone beacon tower with iron fire basket, small bay with tall rushes, small dark rowing boat, white thatched cottage. ',
}
ENDE = (' Show only what is described, no additional main characters. No blood, no wounds. NOBODY speaks or sings, all mouths stay closed. '
        'No text, no letters, no numbers, no subtitles, no logo. Never show the character sheets themselves, never show the same person twice in one picture. Full-frame picture without borders.')
# Beginn im Lied, Dauer des Clips, Bilder, Titel, Textzeile, Farbe, Handlung
S = [
(17.79288, 10, 'nkS', 'Am Rand der Welt', 'My grief on the sea, how the waves of it roll!', GRAU,
 '0-3 s: the camera races low over huge rolling Atlantic waves towards the high cliffs and shoots up the rock face. 3-7 s: on the very edge stands NIAMH alone, hair, dress and the crimson shawl whipping in the wind, half circle around her. 7-10 s: close-up of her wet grey-green eyes; tiny in her pupils a sailing ship disappears on the horizon.'),
(27.8694, 10, 'ncS', 'Die Wand aus Wasser', 'For they heave between me and the love of my soul!', STURM,
 '0-3 s: a colossal green wave rises in slow motion in front of NIAMH on the rocks, taller than the cliffs. 3-7 s: inside the glassy, light-filled water appears CORMAC on the deck of the ship, looking at her; both stretch out a hand, their fingertips almost touch through the wall of water. 7-10 s: the wave breaks, the vision bursts into white foam, NIAMH stands alone in the falling spray.'),
(37.93485, 10, 'nC', 'Der Abschied', 'Abandoned, forsaken, to grief and to care', GRAU,
 'Flashback, heavy rain in a crowded old harbour. 0-3 s: NIAMH runs through the crowd of travellers with bundles, water splashing under her boots, tracking shot. 3-6 s: CORMAC on the wooden gangway of the ship turns around, they throw themselves into each other\'s arms. 6-10 s: close-up of their clasped hands; the crowd pushes him on board, their hands slide apart, the crimson shawl between them tears and he keeps a strip of it in his fist.'),
(48.0065, 10, 'ncS', 'Das Ende des Stegs', 'Will the sea ever waken relief from despair?', GRAU,
 '0-4 s: the ship sails out of the harbour in the rain, NIAMH runs along the long wooden pier beside it, faster and faster, camera at her side. 4-6 s: she stops hard at the very last plank and sinks to her knees. 6-10 s: CORMAC at the stern rail raises his hand with the crimson strip; the camera pulls back and up very far until pier and ship are two tiny dots separated by the endless sea.'),
(58.06562, 5, 'c', 'Der rote Streifen', '(Zwischenspiel)', MOND,
 'Night on the deck of the sailing ship. 0-5 s: slow push-in on CORMAC, who leans at the rail, ties the torn strip of crimson cloth around his left wrist and presses it to his forehead with closed eyes; stars and dark water glide by behind him.'),
(63.09873, 10, 'nC', 'Tanz am Feuer', 'My grief and my trouble would he and I wear', WARM,
 'Happy memory, summer night, a huge bonfire on the beach. 0-4 s: NIAMH with the crimson shawl and CORMAC dance hand in hand, the camera spins with them, sparks whirl around them, village people as dark silhouettes behind. 4-7 s: he lifts her by the waist against the fire, her hair flies. 7-10 s: forehead to forehead, glowing eyes, sparks rise into the stars.'),
(73.12835, 10, 'nCk', 'Über die Klippen', 'In the province of Leinster, or County of Clare', WARM,
 'Happy memory, golden evening sun. 0-4 s: NIAMH on a white horse and CORMAC on a brown horse gallop side by side along the edge of the high green cliffs, the crimson shawl flying like a banner, sweeping aerial shot. 4-7 s: they look at each other, smile with closed mouths and touch hands in full gallop. 7-10 s: the two horses stand on the headland, both riders dark against the giant sun over the sea.'),
(83.15898, 10, 'ncS', 'Der Traum zerbricht', 'Were I and my darling – O, heart-bitter wound!', WARM,
 'Dream. 0-5 s: NIAMH and CORMAC stand arm in arm at the bow of the ship in full golden light, sails glowing, white birds around them, the camera circles them. 5-7 s: suddenly fine cracks run over the whole picture as over a pane of glass, the gold turns cold blue. 7-10 s: the dream shatters into thousands of flying glass shards, each shard still shows a tiny piece of the golden light, behind them only NIAMH alone in darkness.'),
(93.18767, 10, 'cS', 'Die schwarze Wolkenwand', 'On board of the ship for America bound', STURM,
 '0-3 s: the ship sails alone on a strangely still black sea, wide shot. 3-6 s: CORMAC on deck raises his head, wind grips his coat and curls. 6-10 s: in front of the ship a gigantic wall of black clouds with violet lightning rises to the top of the sky, the sails tear at their ropes, the ship heads straight into it.'),
(103.18533, 5, 's', 'Der Berg aus Wasser', '(Instrumental)', STURM,
 '0-3 s: raging night storm, the ship climbs almost vertically up a monstrous wave, seen from below. 3-5 s: it tips over the crest and crashes down into the valley of water, a white explosion of foam.'),
(108.14485, 10, 'cs', 'Der Blitz', '(Instrumental, schwere Gitarren)', STURM,
 '0-3 s: on the flooded deck CORMAC pulls a sailor back from the rail at the last moment with a rope. 3-5 s: extreme close-up of his eyes, violet light flares in them. 5-7 s: a huge lightning bolt hits the main mast, white flash. 7-10 s: the burning mast breaks and falls towards the camera in slow motion, CORMAC pushes the sailor out of the way.'),
(118.04269, 5, 'cs', 'Der Sturz', '(Instrumental)', STURM,
 '0-2 s: a wave sweeps CORMAC over the rail. 2-5 s: he falls in slow motion past the ship\'s side towards the black sea, coat and crimson strip fluttering, one hand stretched up to the camera.'),
(122.98346, 10, 'nk', 'Sie spürt es', '(Instrumental)', STURM,
 '0-3 s: NIAMH with the crimson shawl on the cliff in the storm, far out on the sea a flash of lightning and a tiny burning ship; her eyes open wide. 3-6 s: she runs down the steep stone steps in the cliff, tracking shot, rain and wind. 6-10 s: in the bay she pushes the small dark rowing boat into the raging surf and jumps in.'),
(132.8449, 10, 'ns', 'Gegen die Wellenpferde', '(Instrumental)', STURM,
 '0-4 s: NIAMH rows with all her strength in the small boat against giant waves, soaked hair, determined face. 4-8 s: the crests of the waves turn into a herd of colossal galloping horses of white foam that storm towards her; the tiny boat climbs between them up a vertical wall of water. 8-10 s: lightning, the boat flies over the crest and hangs in the air for one moment.'),
(142.63325, 5, 'nc', 'Unter Wasser', '(Instrumental, es wird still)', MOND,
 'Silent deep blue underwater world with shafts of moonlight. CORMAC sinks slowly with closed eyes, the crimson strip floats upwards from his wrist like a ribbon; from above the hand of NIAMH reaches down through the surface, her fingertips miss the ribbon by a hair.'),
(147.48573, 10, 'nk', 'Das Bett aus Schilf', 'On a green bed of rushes all last night I lay', MOND,
 'After the storm, perfectly calm moonlit night. 0-4 s: slow flight over still water and tall green rushes in the bay, fireflies everywhere. 4-10 s: seen from above NIAMH lies alone and exhausted on a bed of green rushes, her copper hair spread out, the crimson shawl over her; she opens her eyes and looks into the stars, one tear runs down.'),
(157.22373, 10, 'nk', 'Die Hitze des Tages', 'And I flung it abroad with the heat of the day', WARM,
 '0-3 s: the sun rises over the bay, NIAMH stands in the golden rushes. 3-6 s: with both arms she flings a big bundle of green rushes high into the air, slow motion. 6-10 s: the flying blades turn into a swarm of golden light birds that circle around her and fly out over the sea; she looks after them.'),
(166.98642, 10, 'nc', 'Er kam von Süden', 'And my love came behind me – he came from the south', WARM,
 'Dreamlike glowing morning. 0-4 s: NIAMH from the front in the golden rushes, sad; out of focus far behind her a male figure walks out of the sunlight. 4-7 s: it is CORMAC, dry and unharmed, his hand glides over the tips of the rushes, close-up of the crimson strip on his wrist. 7-10 s: she feels him, turns around very slowly, her eyes grow wide.'),
(176.73938, 10, 'nc', 'Der Kuss', 'His breast to my bosom, his mouth to my mouth', WARM,
 '0-3 s: NIAMH and CORMAC fall into each other\'s arms, the camera circles them, golden seeds and light whirl. 3-6 s: a tender kiss in close-up, eyes closed, sun flare between their faces. 6-10 s: he smiles sadly with closed mouth, turns into clear glittering water from the shoulders down and runs through her arms; she is left alone with empty wet hands, the light turns cold blue.'),
(186.46835, 10, 'nk', 'Mit der Fackel', 'My grief on the sea, how the waves of it roll!', STURM,
 'Night, the storm is back. 0-3 s: extreme close-up, NIAMH opens her eyes full of determination, firelight in them. 3-7 s: with a burning torch in her hand she runs up the steep cliff path, shawl and hair flying, giant waves explode against the rocks beside her. 7-10 s: she climbs the last steps of the round stone beacon tower against the wind.'),
(196.13546, 10, 'nck', 'Das Leuchtfeuer', 'For they heave between me and the love of my soul!', STURM,
 '0-3 s: NIAMH thrusts the torch into the iron basket on top of the tower. 3-6 s: a gigantic pillar of golden-red fire shoots into the black sky, camera races upwards with it, its light runs across the whole sea. 6-10 s: far out in the waves CORMAC clings to a broken mast, he lifts his head, the golden light falls on his face and he sees the fire.'),
(205.81238, 10, 'ncs', 'Aufeinander zu', 'Abandoned, forsaken, to grief and to care', STURM,
 '0-3 s: CORMAC swims with powerful strokes through the storm towards the golden light. 3-6 s: NIAMH runs down through the bay and throws herself into the surf, wading and fighting against the waves. 6-10 s: view from high above: two small figures struggle towards each other on the golden path of light in the water, from both sides colossal horses of white foam rush at them.'),
(215.48942, 6, 'nc', 'Das Meer erwacht', 'Will the sea ever waken', WARM,
 '0-2 s: the foam horses stop and bow down, all waves sink, the sea becomes smooth like a mirror in one single moment. 2-6 s: in the shining still water the outstretched hands of CORMAC and NIAMH approach and grasp each other firmly, close-up, crimson strip and crimson shawl touch, first sunlight breaks through.'),
(221.61541, 9, 'nck', 'Erlösung', 'Relief from despair?', WARM,
 '0-4 s: sunrise, NIAMH and CORMAC kneel in the shallow water of the bay and hold each other tightly, wet hair, she laughs and cries silently with closed mouth, he puts the crimson shawl around both. 4-9 s: the camera rises slowly and very far up: the two small figures with the crimson dot on the golden beach, the cliffs with the smoking beacon tower, the endless peaceful golden sea.'),
]
SCHLUSS = 230.27219
def anfrage(i, s, extra=''):
    _, d, b, _, _, farbe, akt = s
    kopf = ''.join(f'Image {k} {REF[x]}' for k, x in enumerate(b, 1))
    return {'index': i, 'params': {'model': 'muse_video_2_0', 'duration': d, 'aspect_ratio': '9:16', 'prompt': STIL + farbe + kopf + akt + extra + ENDE,
            'medias': [{'role': 'image_references', 'value': BILD[x.lower()]} for x in b]}}
if __name__ == '__main__':
    print(len(S), 'Szenen', sum(s[1] for s in S), 's')
    beat = json.loads(pathlib.Path(__file__).with_name('schlaege.json').read_text())
    for s, e in zip(S, [t[0] for t in S[1:]] + [SCHLUSS]):
        assert s[0] in beat, s[0]; print(f'{s[0]:.2f} {e - s[0]:.2f} aus {s[1]} s  {s[3]}')
    if len(sys.argv) > 1:
        a = [anfrage(i, s) for i, s in enumerate(S, 1)]
        json.dump({'a': a[:12], 'b': a[12:]}, open(sys.argv[1], 'w'), ensure_ascii=False)
