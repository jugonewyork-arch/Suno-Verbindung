"""Baut film/weihnachten/clips_en.json: englische Seedance-Prompts für Clip 2–14.

Pro Clip werden nur die Figuren übergeben, die darin vorkommen. Die @image-Nummern
werden pro Clip neu vergeben (erst Figuren, dann Schauplatz und Gegenstände), die
Stimmen (@audio) folgen in derselben Reihenfolge wie die Figuren.

Platzhalter in den Texten: {P} Papa, {M} Mama, {JO} Jonas, {JA} Jana, {JK} Jackie,
{O} Opa, {E} Erik; {set_…}/{prop_…} für Referenzbilder.
"""
import json
import re
from pathlib import Path

HIER = Path(__file__).parent
IDS = json.loads((HIER / "higgsfield.json").read_text())

FIGUREN = [  # Platzhalter, Name, Bild, Stimme (kurz, mp3), Beschreibung
    ("P", "Papa", "figur_papa", "8edf2746-9096-4fb3-9abd-71b5b0c9e153",
     "man in a plain black tracksuit"),
    ("M", "Mama", "figur_mama", "e077de2e-a67f-401a-9801-5d11ad4a6048",
     "woman with black hair in a bun and a floral top"),
    ("JO", "Jonas", "figur_jonas", "55e553a6-372d-493c-82e7-4c32536dd75b",
     "young boy about 8 with dark chin-length hair and straight bangs, hair exactly as in his reference image, in a red tracksuit"),
    ("JA", "Jana", "figur_jana", "953eb113-eb1b-467c-968d-dd20dab47dbe",
     "girl about 11 with long brown hair in a grey tracksuit"),
    ("JK", "Jackie", "figur_jackie", "1a1e9cd2-63b2-43f6-8c0f-95b80e4468b0",
     "older sister, young woman with long dark hair in a grey tracksuit"),
    ("O", "Grandpa", "figur_opa", "bcc95ffd-973f-4672-82e1-4a64957afed7",
     "grandfather about 70 with a grey beard in a blue suit"),
    ("E", "Erik", "figur_erik_kostuem", "0f29e7e0-8f37-499e-9d73-e8bf3b8e0cbd",
     "giant man with a blond braided beard in a red Santa suit"),
]

STIL = (
    "Live-action cinematic Christmas family comedy, 16:9, warm cozy lighting, 35mm film look, "
    "physical slapstick timing like classic silent-film comedy, multi-shot with clean cuts."
)
SCHLUSS = (
    "Keep every face, hairstyle, body and outfit exactly as in the reference images; all tracksuits "
    "are plain with three side stripes and no logos. All dialogue is spoken in natural English with "
    "accurate lip sync, only by the named speaker. Audio: dialogue and sound effects only, no "
    "background music. No subtitles, no on-screen text, no logos."
)

CLIPS = [
    (1, "The most beautiful tree", ["set_wohnzimmer", "prop_geschenke"], """
Location: the living room {set_wohnzimmer} on Christmas Eve morning; the gift pile {prop_geschenke} lies under the tree. Only {P} and {M} appear. {M} wears a fluffy pink bathrobe with a belt over her clothes, the floral top is not visible.
0-4s: Wide establishing shot of the cozy living room, snow outside the window, crackling fireplace, gift pile under the tree.
4-10s: {P} stands on a wobbly wooden stepladder, a string of lights around his neck, placing the star on top of the tree. {P} says proudly: "This year we've got the most beautiful tree on the whole street!"
10-16s: {M} in her fluffy pink bathrobe enters holding a coffee mug and stops. {M}: "Honey, the ladder's wobbling." {P}, without looking: "The ladder never wobbles."
16-24s: The ladder wobbles; {P} windmills his arms like Charlie Chaplin and topples in slow motion head-first into the tree; the tree sways but stays upright, ornaments jingle.
24-30s: Close-up: {P} hangs upside down tangled in the string of lights, the lights switch on and he blinks in colors. {P}: "See? It lights up." {M} in her pink bathrobe sighs and calmly sips her coffee.
""", {"M": "woman with black hair in a bun wearing a fluffy pink bathrobe"}),
    (2, "Let the expert handle this", ["set_kueche"], """
Location: the kitchen {set_kueche}, flour everywhere. Only {M}, {JK} and {O} appear.
0-6s: {M} and {JK} knead cookie dough at the table. {JK}: "How much sugar?" {M}: "One cup. Not Grandpa's cup."
6-12s: {O} sneaks behind them and stuffs cookies from the baking tray into his mouth; {JK} turns around, {O} freezes with hamster cheeks and whistles innocently, crumbs flying.
12-20s: {O} grabs the hand mixer: "Let the expert handle this." He switches it to full speed, the mixer jumps out of the bowl and a huge flour cloud explodes.
20-30s: Silence. All three stand completely white with flour like snowmen. {JK}, deadpan: "Expert." {O} coughs out a puff of flour: "Snow for Christmas. You're welcome."
"""),
    (3, "The presents are gone!", ["set_wohnzimmer"], """
Location: the living room {set_wohnzimmer} in the afternoon; the space under the tree is empty. Exactly six people appear in this clip: {JA}, {JO}, {JK}, {O}, {P} and {M}. Each of them appears exactly once in every shot: no duplicates, no look-alikes, no twins. {JA} is the small girl, {JK} is the much taller young woman. Everyone wears their normal clothes, clean, no flour, no string of lights. People only join and then stay in the room; nobody leaves, nobody is replaced.
0-7s: {JA} walks alone into the quiet living room to the tree and kneels down: nothing under the tree. Fast push-in on the empty spot. {JA}, shocked: "The presents... are gone!"
7-10s: {JA} jumps up but stays standing next to the tree, cups her hands around her mouth and shouts toward the open door: "Everybody! Come quick!" She never leaves the room; she stays in the picture for the whole clip.
10-15s: One after another they rush in through the door and stay: first {JO}, then {JK}, then {O}, then {P}, and last {M}, all before 15 seconds. Now all six, including {JA}, stand in a loose half circle in front of the tree.
15-22s: Comic chaos, everyone stays in place, {JA} watches wide-eyed in the middle: {P} points at {O}: "Grandpa!" {O} points at {JO}: "Jonas!" {JO} points at {P}: "Dad!" Fingers jab back and forth.
22-27s: {M} whistles loudly with two fingers, everyone freezes mid-gesture. {M}: "Enough! Nobody leaves this house until we sort this out."
27-30s: {JA} has walked to the large window; the window is closed, she stands behind the glass without touching it and stares outside: "Um... Mom?"
"""),
    (4, "The suspect", ["set_wohnzimmer", "set_haus_garten", "prop_sack"], """
Locations: the living room {set_wohnzimmer} and the snowy garden {set_haus_garten} outside its large window. The window is CLOSED the whole time: one solid pane of glass, it never opens. Nobody touches the glass, hands stay away from the window, the glass never fogs up. Every window shot is filmed from outside in the garden, looking through the closed glass at the faces inside. Family members only ever join and then stay at the window; nobody leaves the row for good, nobody is replaced, nobody appears twice. {E} is outside in the garden carrying the red sack {prop_sack}.
0-5s: From outside through the closed window: {JA} stands alone behind the glass, arms at her sides, staring out suspiciously.
5-11s: Reverse shot into the garden: {E}, a giant Santa with a blond braided beard, trudges through the snow carrying the bulging red sack {prop_sack} over his shoulder, glances around cautiously and walks on.
11-17s: From outside through the closed window: {JO} steps in on the left of {JA}, {P} steps in on her right; now three people stand side by side behind the glass. {JO}: "He's got our presents!" {P}, wide-eyed: "He's huge."
17-23s: Same shot: {O} steps in on the right of {P}, then {M} on the right of {O}; now exactly five people in one row, left to right: {JO}, {JA}, {P}, {O}, {M}. {JA} pulls a red beanie onto her head with a detective look: "Then we need a plan."
23-30s: Same shot, all five stay in the row. {O}: "I've got a plan: nap time." He turns and tiptoes away into the room; {M} reaches over, grabs him by the ear and pulls him straight back into his place between {P} and {M}. All five stand in the row at the closed window again.
"""),
    (5, "The trap", ["set_haus_garten"], """
Location: the snowy front garden {set_haus_garten}. Only {P}, {JO}, {JA} and {JK} appear, each exactly once; nobody else, no duplicates, no adults besides {P}.
0-8s: Fast montage: {JO} ties a rope between two trees, {JA} balances a metal bucket above the front door, {JK} loads a wooden snowball catapult. {JA}: "When he comes back, we'll catch him!"
8-14s: The three kids duck behind a snowman. The front door creaks. {JK} whispers: "Someone's coming!"
14-24s: {P} walks out whistling with a trash bag. Clang: the bucket drops over his head; blind, he trips over the rope, the catapult fires and a snowball hits him; he falls flat on his back into the snow.
24-30s: {P} lies with the bucket on his head, arms spread like a snow angel. The kids peek out. {JO}: "Wrong Santa." {P}, muffled under the bucket: "I was just taking out the trash."
"""),
    (6, "The chase begins", ["set_strasse", "prop_sack"], """
Location: snowy residential street with lanterns, parked snowy cars, hedges and garden fences {set_strasse}, the glow of a Christmas market at the end of the street. {E} carries the red sack {prop_sack}. Only {JO}, {JA}, {JK}, {P} and {O} follow him, each exactly once; there are exactly three kids ({JO}, {JA}, {JK}), no duplicates, no extra people. {O} wears a scarf over his blue suit. Direction rule: {E} always walks toward the market, and the family is always BEHIND him, moving in the same direction he walks, never ahead of him and never facing him.
0-6s: Behind a garden hedge, {JO}, {JA}, {JK}, {P} with a red bucket mark on his forehead, and {O} peek over the hedge side by side. On the sidewalk just in front of the hedge, {E} walks past from left to right with the sack on his shoulder without noticing them; all five heads turn and follow him. {JA} whispers: "He's going to the Christmas market!"
6-17s: The camera is now in front of {E}, tracking backwards: {E} walks toward the camera, his face visible, sack on his shoulder. Behind him in the background all five tiptoe after him in a crouched line, in the same direction. {O} whispers: "Back in my day I caught rabbits!" {P} whispers: "Grandpa, you never had rabbits." {O}: "Exactly. They were too fast."
17-21s: {E} suddenly stops. Behind him, in a flash, everyone dives for cover: {JO} jumps behind a parked car, {JA} and {JK} vault over a garden fence and duck behind it, {P} dives head-first into a snowy hedge with only his legs sticking out, {O} squeezes behind a lamppost far too thin to hide him.
21-27s: {E} slowly looks to the left, then to the right, then turns around and looks behind him: the street seems empty. Only {P}'s legs twitch in the hedge and {O}'s belly sticks out on both sides of the lamppost; {E} does not notice.
27-30s: {E} shrugs, turns forward again and walks on toward the camera and the market. A crow caws.
"""),
    (7, "Chaos at the Christmas market", ["set_weihnachtsmarkt", "prop_sack"], """
Location: busy Christmas market with wooden stalls and string lights {set_weihnachtsmarkt}, a snowy sledding hill visible behind the market. {E} with the red sack {prop_sack} is only seen briefly at the start. Family: only {P}, {O}, {JO}, {JK} and later {JA}, each exactly once; there are exactly three kids ({JO}, {JA}, {JK}), no duplicates, no extra children. {JA} is NOT in the scene until 21s. {O} wears a scarf over his blue suit. {P} has a clean face with no mark, no paint and nothing on his forehead.
0-5s: Wide shot of the crowded market. Far ahead, {E} with the sack on his shoulder vanishes into the crowd between the stalls.
5-13s: {P}, {O}, {JO} and {JK} stand in the middle of the market and search: they turn in every direction, stand on tiptoe, peer between the stalls and behind a mulled-wine stand. {JK}: "Where did he go?" {O}: "A Santa at a Christmas market. Great hiding spot."
13-21s: {P} steps onto a patch of ice, slides across the square like on skates and spins into the gingerbread stall, coming out with a small gingerbread heart, only about the size of a hand, hanging on a thin ribbon around his neck. {O} looks him over: "Suits you."
21-30s: {JA} comes running through the crowd, out of breath, and points at the sledding hill behind the market: "I found him! He's going up the sledding hill!" {JO}, {JA} and {JK} immediately run off toward the hill. {P} with the small hand-sized gingerbread heart and {O} stay behind, panting. {P}: "Kids... wait..."
"""),
    (8, "Sled chase", ["set_rodelhuegel", "prop_schlitten", "prop_sack"], """
Location: snowy sledding hill with fir trees {set_rodelhuegel}. Wooden sled {prop_schlitten}. Exactly three people on the hill, never more: one boy in a red tracksuit ({JO}), the smaller girl in grey ({JA}) and the taller young woman in grey ({JK}). Each appears exactly once, no duplicates, no fourth child, no lookalikes. The only other person is {E} with the red sack {prop_sack}, far away below. {JO} has dark chin-length hair with straight bangs exactly as in his reference image, never short hair.
0-6s: On the hilltop the three stand side by side and look down: far below, {E} disappears between the fir trees with the sack. {JK}: "Everyone on the sled!"
6-13s: {JK} sits down in front on the wooden sled {prop_schlitten}, {JA} sits behind her; the sled is full with two. They push off without {JO}, who grabs the tow rope and is dragged behind on his belly like a penguin: "Wait for meee!"
13-24s: Clean cut. The rope is gone: now {JO} sits on the sled at the back, behind {JA}, holding on to her. Exactly three riders on the sled, three heads: {JK} in front steering, {JA} in the middle, {JO} at the back. Nobody is dragged, nobody runs beside the sled. Wild action ride down the hill, camera tracking alongside, snow spraying, the sled jumps over a bump and swerves between the trees. {JA}: "Left! Left!" {JK}: "Which left?!"
24-30s: Hard stop in a snowdrift: all three fly head-first into it, only their three pairs of legs stick out. {JO} pops out first, his face covered in snow, grinning: "Again!"
"""),
    (9, "Caught!", ["set_hinterhof_scheune", "prop_sack"], """
Location: backyard with an old wooden barn and string lights {set_hinterhof_scheune}, late afternoon. {P}, {M}, {JO}, {JA}, {JK}, {O} and {E} appear. Red sack {prop_sack}.
0-6s: {E} sets the sack down in front of the barn. The whole family jumps out from behind wooden barrels. {P} shouts: "Stop! Don't move!" His voice cracks.
6-12s: {E} turns around very calmly and raises one eyebrow. {JA}: "Give us back our presents right now!"
12-20s: {E} opens the sack: teddy bears, wooden toy cars and knitted hats, with a hand-written cardboard tag. {E}, deep and calm: "These are donations. For the children's home."
20-30s: The family looks at the ground, embarrassed; {P} takes off his gingerbread heart. {M}: "Oh no... we're so sorry." {JO}: "Then where are ours?" {O} suddenly looks up, eyes wide with realization: "...Oh."
"""),
    (10, "Grandpa's hiding place", ["set_keller", "prop_geschenke"], """
Location: basement with wooden shelves and a steep wooden staircase {set_keller}, lit by a flashlight. The gift pile {prop_geschenke}. {P}, {M}, {JO}, {JA}, {JK} and {O} appear.
0-6s: {O} opens the creaking basement door, the family right behind him. {M}: "Grandpa. What do you know?"
6-14s: {O} pulls a tarp off a shelf: underneath lies the complete gift pile {prop_geschenke}. {O}: "I hid them yesterday. So nobody would peek. Jonas."
14-20s: {JO}, outraged: "I never peek!" One gift has a torn corner; {JO} quickly hides a hand behind his back.
20-30s: Everyone stares at {O}: "And then... I forgot." {P} slips on the top step and bumps down the whole staircase on his bottom, landing sitting right in front of the gifts: "Found them."
"""),
    (11, "The new neighbor", ["set_haus_garten"], """
Location: the front door of the neighbor's house across the snowy street from {set_haus_garten}, dusk, warm light from the doorway. {P}, {M}, {JO}, {JA}, {JK}, {O} and {E} appear.
0-8s: The family stands at the door holding a plate of cookies and rings the bell. {E} opens, his Santa jacket unbuttoned.
8-18s: {M} steps forward: "We'd like to apologize." {E} laughs deeply: "I'm Erik, your new neighbor. And I saw you. Behind the lamppost." {JO} waves sheepishly.
18-30s: {P} hands over the plate; {O} has secretly eaten almost all the cookies, only crumbs left. {JA}: "Would you like to come for dinner tonight?" {E}: "Gladly. I'll bring dessert." {O}: "A big one!"
"""),
    (12, "The brightest house on the street", ["set_haus_garten"], """
Location: the family house and snowy garden {set_haus_garten} in the evening. Only {P}, {M} and {E} appear.
0-8s: {P} stands on the snowy roof holding a string of lights; {M} in the garden below. {P}: "For our guest: the brightest house on the street!" {M}: "Get down here right now!"
8-18s: {P} balances on the roof ridge like Charlie Chaplin, slips and catches the rain gutter; he hangs there, the lights switch on, and the gutter slowly bends down.
18-24s: {P} drops head-first into a big snow pile, only his legs stick out and kick.
24-30s: {E} walks over and pulls {P} out by the boots like a turnip. {P}, face full of snow: "Thanks. I had everything under control." {E}: "I can tell."
"""),
    (13, "The flying goose", ["set_esszimmer", "prop_geschenke"], """
Location: festive dining room {set_esszimmer} with candles; gift pile {prop_geschenke} under the tree in the background. {P}, {M}, {JO}, {JA}, {JK}, {O} and {E} sit at the table.
0-8s: {M} carries in a roast goose. Everyone: "Ohhh!"
8-16s: {P} tries to carve, the knife slips, the goose shoots off the plate and flies over the table in slow motion; {O} ducks.
16-22s: {E} catches the goose with one hand without looking up and sets it back on the plate. {JK}: "Okay. He can stay."
22-30s: Gift giving: {JO} tears open a detective kit, {JA} gets a magnifying glass, {O} unwraps a big alarm clock. {O}: "An alarm clock?" {M}: "So you won't forget." Everyone laughs.
"""),
    (14, "The best Christmas", ["set_haus_garten"], """
Location: the family house and garden {set_haus_garten} at night, gently falling snow, the string of lights hangs crookedly on the house. {P}, {M}, {JO}, {JA}, {JK}, {O} and {E} appear holding sparklers.
0-10s: Everyone stands together in the snowy garden with sparklers. {JA}: "This was the best Christmas ever."
10-20s: {P} raises a finger: "And next year I'll do the tree all by myself..." Everyone at once: "NO!" {M} kisses {P} on the cheek.
20-30s: {O} pats his pockets searching, his reading glasses sitting on his forehead: "Where did I put my glasses?" Everyone laughs. Final shot: the camera rises high above the house and garden into the falling snow.
"""),
]


def baue(nr, titel, refs, text, kleidung=None):
    kleidung = kleidung or {}
    text = text.strip()
    besetzung = [f for f in FIGUREN if "{" + f[0] + "}" in text]
    tags = {}
    for i, f in enumerate(besetzung, 1):
        tags[f[0]] = f"@image{i}"
    for j, r in enumerate(refs, len(besetzung) + 1):
        tags[r] = f"@image{j}"
    rest = set(re.findall(r"\{([A-Za-z_]+)\}", text)) - set(tags)
    assert not rest, (nr, rest)
    koerper = re.sub(r"\{([A-Za-z_]+)\}", lambda m: tags[m.group(1)], text)
    cast = ", ".join(f"@image{i} {f[1]} ({kleidung.get(f[0], f[4])})" for i, f in enumerate(besetzung, 1))
    stimmen = ", ".join(f"@image{i} speaks with the voice of @audio{i}"
                        for i, f in enumerate(besetzung, 1))
    schluss = SCHLUSS
    if kleidung:
        schluss = schluss.replace("Keep every face, hairstyle, body and outfit exactly as in the reference images;",
                                  "Keep every face, hairstyle and body exactly as in the reference images and dress everyone as described in the cast list;")
    prompt = f"{STIL} Cast: {cast}. Voices: {stimmen}. {schluss}\n\n{koerper}"
    medias = [{"value": IDS["medien"][f[2]], "role": "image_references"} for f in besetzung]
    medias += [{"value": IDS["medien"][r], "role": "image_references"} for r in refs]
    medias += [{"value": f[3], "role": "audio_references"} for f in besetzung]
    return {
        "index": nr,
        "titel": titel,
        "params": {
            "model": "seedance_2_5", "mode": "omni_reference", "duration": 30,
            "resolution": "480p", "aspect_ratio": "16:9", "generate_audio": True,
            "use_unlim": False, "folder_id": IDS["projekt"]["folder_id"],
            "medias": medias, "prompt": prompt,
        },
    }


if __name__ == "__main__":
    clips = [baue(*c) for c in CLIPS]
    for c in clips:
        assert len(c["params"]["prompt"]) < 5000, c["index"]
    (HIER / "clips_en.json").write_text(json.dumps({"requests": clips}, ensure_ascii=False, indent=1))
    for c in clips:
        n_img = sum(m["role"] == "image_references" for m in c["params"]["medias"])
        n_aud = sum(m["role"] == "audio_references" for m in c["params"]["medias"])
        print(c["index"], c["titel"], f"{n_img} Bilder, {n_aud} Stimmen, {len(c['params']['prompt'])} Zeichen")
