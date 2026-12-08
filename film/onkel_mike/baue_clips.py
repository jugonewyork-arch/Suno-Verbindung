"""Baut film/onkel_mike/clips.json: Happy-Wan-Prompts (480p, 45 s, deutsch) für Szene 1–9
und die Verlängerungen (15 s) von Szene 1, 3, 4 und 6.

Pro Clip gehen nur die Figuren mit, die darin vorkommen. Die @image-Nummern werden pro Clip
vergeben (erst Figuren, dann Schauplatz), die Stimmen (@audio) folgen in derselben Reihenfolge.
Platzhalter: {P} Papa, {M} Mama, {JO} Jonas, {JA} Jana, {JK} Jackie, {MI} Onkel Mike,
{E} Erik im Pulli, {EK} Erik in Kochjacke; {set_…} für Schauplätze.
"""
import json
import re
from pathlib import Path

HIER = Path(__file__).parent
ALT = json.loads((HIER.parent / "weihnachten" / "higgsfield.json").read_text())["medien"]
NEU = {
    "figur_mike": "4f7be318-517c-42a2-811c-4808f4a87cd2",       # Seedream: Opa als Koch (Variante B)
    "figur_erik_koch": "e82283f0-abeb-4c5f-88a8-cafba3a3de3d",  # Seedream: Erik in schwarzer Kochjacke
    "set_erik_esszimmer": "7ec18abc-5beb-49fd-9d97-6ffa2eaf4b2c",
    "set_erik_kueche": "bee6aac2-2a1c-4900-b57d-05777d638a4f",
}
# Neue Looks vom Nutzer (8.12.2026): ab dem nächsten Film verwenden. Dieser Film bleibt bei den
# alten Looks, weil Szene 1–9 schon damit gedreht sind (Entscheidung des Nutzers vom 8.12.2026).
NEUE_LOOKS = False
NEU_REFERENZEN = {
    "figur_mama": "d8514465-66c9-4a05-a682-307b49508b74",       # referenzen/mama_neu.png
    "figur_jackie": "996c4770-1091-47e7-97e4-af8f06257ef1",     # referenzen/jackie_neu.png
}
IDS = {**ALT, **NEU, **(NEU_REFERENZEN if NEUE_LOOKS else {})}
# Ausgangsvideo der Verlängerungen: letzte 15 s jeder Szene als Upload (max. 45,0 s erlaubt,
# die Szenen haben 45,04 s)
JOBS = {"1": "e3215a38-04b3-42c6-9833-059183432fba", "3": "70bf5644-a36a-4977-b470-c5646cc5ae31",
        "4": "49561692-29c4-4a77-844a-306b27b42031", "6": "31df02be-7641-4f2f-88c5-c6a23e579d9a"}
ORDNER = "f5a45e8d-9e5f-48f3-8789-27e2f850ec5f"

FIGUREN = {  # Platzhalter: (Name, Bild, Stimme, Beschreibung)
    "P": ("Papa", "figur_papa", "kurz_papa", "man, 1.76 m tall, in a plain black tracksuit"),
    "M": ("Mama", "figur_mama", "kurz_mama", ("petite woman, only 1.56 m tall, with straight shoulder-length black hair, a cream silk blouse, navy trousers and beige flats"
          if NEUE_LOOKS else "petite woman, only 1.56 m tall, with black hair in a bun and a floral top")),
    "JO": ("Jonas", "figur_jonas", "kurz_jonas",
           "young boy about 8, 1.30 m tall, with dark chin-length hair and straight bangs, in a red tracksuit"
           + (" and white sports sneakers (never barefoot, never in socks or slippers)" if NEUE_LOOKS else "")),
    "JA": ("Jana", "figur_jana", "kurz_jana", "girl about 11, 1.45 m tall, with long brown hair in a grey tracksuit"),
    "JK": ("Jackie", "figur_jackie", "kurz_jackie",
           ("older sister, young woman, 1.60 m tall, with long straight dark brown hair, pink hoop earrings, an oversized pink blazer over a black top, light acid-wash high-waist jeans with a black belt and white sneakers (same face and outfit as the reference, but filmed with clean modern colours, not the reference photo's vintage tint)"
            if NEUE_LOOKS else "older sister, young woman, 1.60 m tall, with long dark hair in a grey tracksuit")),
    "MI": ("Uncle Mike", "figur_mike", "kurz_opa",
           "tall man about 70, 1.89 m, with a grey beard in a white chef's jacket, tall white chef's toque, red neckerchief and white apron"),
    "E": ("Erik", "figur_erik", "kurz_erik",
          "giant man, 2.10 m tall, with a blond braided beard in a red-and-white knitted Christmas sweater with a reindeer pattern"),
    "EK": ("Erik", "figur_erik_koch", "kurz_erik",
           "giant man, 2.10 m tall, with a blond braided beard in an elegant black chef's jacket and black apron"),
}

STIL = ("Live-action cinematic Christmas family comedy, 16:9, warm cozy lighting, 35mm film look, "
        "physical slapstick timing like classic silent-film comedy, multi-shot with clean cuts.")
SCHLUSS = ("Body heights must stay consistent: Uncle Mike 1.89 m is the tallest of the family, Papa 1.76 m, Jackie 1.60 m, Mama 1.56 m, Jana 1.45 m, Jonas 1.30 m; Erik is a giant, 2.10 m tall, clearly taller than everyone. "
           "Keep every face, hairstyle, body and outfit exactly as in the reference images; tracksuits are plain "
           "with three side stripes and no logos. All dialogue is spoken in natural, clear German with accurate "
           "lip sync, only by the named speaker. Audio: dialogue and sound effects only, no background music. "
           "No subtitles, no on-screen text, no logos.")

SZENEN = [
    ("1", "Der Chef ist da", ["set_haus_garten"], """
Location: the snowy front garden and front door of the family house {set_haus_garten}, Christmas Eve morning. Only {MI}, {P}, {M}, {JO}, {JA} and {JK} appear.
0-6s: The front door opens. {MI} stands in the snow in his white chef's uniform and tall toque, next to two huge suitcases and a knife case. {JO} runs out: "Onkel Mike!"
6-14s: {MI} spreads his arms and booms: "Frohe Weihnachten! Dieses Jahr koche ICH!" {M}, his sister, crosses her arms: "Mike, du kannst doch gar nicht kochen." {MI}, proudly: "Ich hab drei Kochvideos geschaut. Drei!"
14-26s: {P} drags the heavy suitcases up the icy front steps, slips, a suitcase bursts open and pots, pans and ladles fly through the air; a large pot lands on {P}'s head like a helmet with a loud clang.
26-36s: {MI} pulls a menu card from his jacket and reads with great drama: "Heute Abend: Hummer, Truthahn und Flambé!" {JK}, deadpan: "Ich bestell schon mal Pizza."
36-45s: {MI} claps his hands: "Brigade! Auf zum Markt!" {JO} and {JA} salute: "Ja, Chef!" {P}, still with the pot on his head, salutes too: "Ja ... Chef."
"""),
    ("2", "Auf dem Markt", ["set_weihnachtsmarkt"], """
Location: the Christmas market {set_weihnachtsmarkt} in daylight, here used as a food market with a poultry stall and a fish stall with a tank of live lobsters. Only {MI}, {P}, {JO} and {JA} appear; market vendors are background extras.
0-8s: At the poultry stall {MI} points at an enormous turkey: "Den da. Den Größten." {JA}: "Der passt nie in unseren Ofen." {MI}: "Alles passt, wenn man dran glaubt."
8-18s: At the fish stall {JO} presses his nose against the lobster tank: "Der guckt mich an." {MI}: "Und einen Hummer! Ganz frisch!"
18-30s: The vendor hands over a live lobster; {MI} passes it to {P} without looking: "Halt mal." The lobster snaps onto {P}'s nose. {P} hops in circles: "Aua! Aua! Aua!" and bumps into the stalls.
30-45s: {P} spins with the lobster dangling from his nose. {JO}, delighted: "Er mag dich!" {MI}, calmly paying: "Siehst du? Ganz frisch." The lobster lets go and {P} falls backwards into a pile of snow.
"""),
    ("3", "Die Küchen-Brigade", ["set_kueche"], """
Location: the family kitchen {set_kueche}. Only {MI}, {M}, {JO}, {JA} and {JK} appear. {JO}, {JA} and {JK} wear white aprons and small paper chef's hats over their tracksuits.
0-8s: {MI} stands in front of his brigade like a general: "Wenn ich 'Ja, Chef' höre, wird gearbeitet!" {JO}, {JA} and {JK} together: "Ja, Chef!"
8-18s: {MI} grabs a ball of pizza dough: "So macht man das in Italien!" He spins it on his fingers, faster and faster, the dough flies up and sticks flat to the ceiling.
18-28s: Everyone stares up at the ceiling. {JA}: "Und wie holt man den in Italien wieder runter?" {MI}, after a pause: "Das kam im vierten Video."
28-38s: {M} enters, sees the flour and dough mess and stops: "Mike! Meine Küche!" {MI}, unbothered: "Alles nach Plan, Schwesterherz!"
38-45s: The dough slowly peels off the ceiling and drops with a wet flop right onto {MI}'s head, covering his toque. The children, giggling: "Ja, Chef!"
"""),
    ("4", "Die Hummer-Jagd", ["set_wohnzimmer"], """
Location: the living room {set_wohnzimmer} with the decorated Christmas tree. All six appear: {MI}, {P}, {M}, {JO}, {JA} and {JK}. A live lobster scuttles across the floor.
0-10s: The lobster scuttles across the living room; everyone chases it in a row, {MI} holding a big cooking pot, {P} holding a kitchen sieve. {MI}: "Umzingeln! Wie im Film!"
10-20s: {P} dives for the lobster, misses and slides on his belly under the sofa; {JK} jumps onto the sofa screaming; the lobster runs under the Christmas tree.
20-32s: {MI} tries to cover it with the pot, the tree wobbles and baubles fall. {M}: "Nicht der Baum!" The tree tilts and {M} catches it at the last second.
32-45s: {JO} sits calmly on the floor; the lobster climbs onto his lap and stays still. {JO}: "Der heißt jetzt Klaus." {JA}: "Klaus bleibt!" {MI} sighs deeply: "Gut. Kein Hummer. Dann eben Plan B."
"""),
    ("5", "Flambé", ["set_kueche"], """
Location: the family kitchen {set_kueche}. Only {MI}, {P}, {M} and {JK} appear.
0-10s: {MI} stands at the stove with a pan of crêpes and a small bottle of liqueur: "Und jetzt, meine Damen und Herren: Flambé!" {JK}: "Ich hol schon mal den Feuerlöscher."
10-18s: {MI} pours; a huge whoosh of flame shoots up to the ceiling; the tip of his tall toque starts smoking.
18-28s: The smoke alarm beeps loudly. {M}: "Mike, deine Mütze!" {MI} pats the smoking toque calmly: "Das ist Absicht. Das gibt Aroma."
28-38s: {P} bursts in with a fire extinguisher, slips on the tiles and sprays white foam everywhere; {MI}, {M} and {JK} are covered head to toe in foam.
38-45s: Silence. {MI}, completely white with foam, licks a bit of foam from his finger: "Hm. Etwas zu wenig Zucker."
"""),
    ("6", "Der Truthahn fliegt", ["set_kueche", "set_haus_garten"], """
Location: the family kitchen {set_kueche} with an open window to the snowy garden {set_haus_garten}. Inside only {MI}, {P} and {JA}; outside only {E}.
0-10s: {MI} and {P} try to push the giant turkey into the oven, it does not fit. {MI}: "Drücken! Auf drei!" {JA}, arms crossed: "Ich hab's euch gesagt."
10-20s: {P} pushes with his whole body, the oven door slams shut, the oven rumbles and bulges. {MI}, satisfied: "Siehst du? Passt."
20-30s: The oven door bursts open like a cannon; the turkey shoots out across the kitchen and through the open window into the snowy garden with a whistling sound.
30-45s: Outside, neighbour {E} in his reindeer Christmas sweater is shovelling snow; he drops the shovel and catches the flying turkey with both hands like an American football. {E} looks at it, then at the window: "Frohe Weihnachten ...?"
"""),
    ("7", "Der Nachbar", ["set_haus_garten"], """
Location: the snowy front garden {set_haus_garten} at the garden fence, afternoon. {E} in his reindeer Christmas sweater, {MI}, {M}, {P}, {JO}, {JA} and {JK} appear.
0-10s: At the fence {E} hands the turkey back to {MI}: "Ich war dreißig Jahre Küchenchef im Grandhotel." {MI}'s jaw drops.
10-20s: {M}: "Im Grandhotel?" The children slowly turn their heads and look at {MI}. {MI} crosses his arms: "Ich hab drei Videos geschaut."
20-32s: {E} smiles warmly: "Kommt doch heute Abend alle zu mir. Ich koche." {JO}, {JA} and {JK} cheer: "Jaaa!" {MI} grumbles: "Pff. Grandhotel."
32-45s: {E} puts a big hand on {MI}'s shoulder: "Und du, Kollege, hilfst mir in der Küche." {MI} hesitates, then smiles proudly and straightens his toque: "Ja ... Chef."
"""),
    ("8", "Zwei Köche", ["set_erik_kueche"], """
Location: Erik's large kitchen {set_erik_kueche} in the evening. Only {EK} and {MI} appear.
0-10s: Both tie their aprons. {EK}: "Du machst die Soße, ich den Braten." {MI}: "Ich mache die Soße. MEINE Soße."
10-20s: Fast comedic montage: both chop vegetables faster and faster with side glances; {MI} juggles three tomatoes, drops one and it splats onto {EK}'s black jacket.
20-30s: {EK} looks down at the stain, then calmly flicks a dab of whipped cream onto {MI}'s nose. They stare at each other ... and both burst out laughing.
30-45s: {EK} tastes {MI}'s sauce and pauses dramatically: "Mike ... das ist gut." {MI}, stunned: "Wirklich?" {EK}: "Fehlt nur ein bisschen Salz." They cross their wooden spoons like swords and grin.
"""),
    ("9", "Das Festessen", ["set_erik_esszimmer"], """
Location: Erik's elegant dining room {set_erik_esszimmer}, Christmas Eve night. All appear: {EK}, {MI}, {P}, {M}, {JO}, {JA} and {JK}. On the table stands a glass bowl with a live lobster wearing a tiny Santa hat.
0-10s: Everyone sits at the long festive table. {EK} carries in a golden roast turkey, {MI} carries a huge Christmas pudding with a sparkler on top. Everyone applauds.
10-20s: {M} raises her glass: "Auf die zwei Köche!" All: "Auf die Köche!" {JO} points at the lobster bowl: "Und auf Klaus!"
20-30s: {MI}: "Und jetzt: mein Meisterwerk!" He sets the pudding down, it rumbles ... and bursts with a soft pop, splattering cream onto everyone's faces.
30-45s: Silence; all faces are covered in cream. {MI}: "Nächstes Jahr koche ich wieder!" Everyone at once: "NEIN!" {EK} laughs heartily, {JO} licks cream off his finger: "Lecker." The camera pulls back to the window with snow falling.
"""),
]

VERLAENGERUNG = {  # Szene: (Figuren-Platzhalter, Text), 15 s, setzt den Clip ohne Schnitt fort
    "1": ("""
Continue this exact scene seamlessly for 15 more seconds, same place, same people, same clothes, same lighting.
0-8s: Everyone marches off along the snowy path in a line like soldiers, {MI} in front waving a ladle like a baton: "Tempo, Tempo!" {P}, still with the pot on his head, walks straight into the lamppost with a loud bong.
8-15s: {P} wobbles, lifts the pot a little and says weakly: "Ich hab nichts gesehen." {JK} takes him by the arm and leads him on.
"""),
    "3": ("""
Continue this exact scene seamlessly for 15 more seconds, same kitchen, same people, same clothes.
0-8s: While everyone laughs at {MI}, close-up of the counter: the live lobster quietly climbs out of the shopping bag, slides down to the floor and scuttles towards the door.
8-15s: {JO} notices it, points and says: "Ähm ... Onkel Mike? Der Hummer haut ab!" {MI} turns around with dough still on his head: "Hinterher!"
"""),
    "4": ("""
Continue this exact scene seamlessly for 15 more seconds, same living room, same people, same clothes.
0-8s: The lobster Klaus now sits in a washing tub with water next to the Christmas tree; {JO} carefully puts a tiny Santa hat on it; everyone kneels around the tub.
8-15s: {MI} stands up and rubs his hands: "Plan B: Flambé!" {P}, nervously: "Plan B klingt gefährlich."
"""),
    "6": ("""
Continue this exact scene seamlessly for 15 more seconds, same place, same people, same clothes.
0-8s: {MI} and {P} lean out of the kitchen window. {MI}: "Guter Fang!" {E} inspects the turkey like an expert: "Zu wenig Butter. Zu viel Kraft."
8-15s: {MI}, offended: "Und wer sind Sie?" {E} smiles and lifts the turkey like a trophy: "Erik. Ich wohne nebenan."
"""),
}
FIG_VERL = {"1": ["MI", "P", "JK"], "3": ["MI", "JO"], "4": ["MI", "P", "JO"], "6": ["MI", "P", "E"]}


def baue(text, sets, figuren):
    medias, ersatz, beschr, stimmen = [], {}, [], []
    for i, k in enumerate(figuren, 1):
        name, bild, stimme, b = FIGUREN[k]
        medias.append({"value": IDS[bild], "role": "image_references"})
        ersatz[k] = f"@image{i}"
        beschr.append(f"@image{i} {name} ({b})")
    for j, k in enumerate(figuren, 1):
        medias.append({"value": IDS[FIGUREN[k][2]], "role": "audio_references"})
        stimmen.append(f"@image{j} speaks with the voice of @audio{j}")
    for s in sets:
        n = sum(1 for m in medias if m["role"] == "image_references") + 1
        medias.insert(n - 1, {"value": IDS[s], "role": "image_references"})
        ersatz[s] = f"@image{n}"
    t = re.sub(r"\{(\w+)\}", lambda m: ersatz[m.group(1)], text.strip())
    kopf = f"{STIL} Cast: {', '.join(beschr)}. Voices: {', '.join(stimmen)}. {SCHLUSS}"
    return kopf + "\n\n" + t, medias


def baue_verlaengerung(text, figuren):
    """Happy-Wan-Verlängerung nimmt nur das Ausgangsvideo an (keine Bild-/Stimmreferenzen):
    Figuren werden mit Namen und Aussehen beschrieben, Stimmen kommen aus dem Video."""
    beschr = [f"{FIGUREN[k][0]} ({FIGUREN[k][3]})" for k in figuren]
    t = re.sub(r"\{(\w+)\}", lambda m: FIGUREN[m.group(1)][0], text.strip())
    kopf = (f"{STIL} People in this scene: {', '.join(beschr)}. Every person keeps exactly the face, voice, "
            f"body and outfit they have in the input video. {SCHLUSS}")
    return kopf + "\n\n" + t


def figuren_in(text):
    return [k for k in FIGUREN if "{" + k + "}" in text]


out = []
for nr, titel, sets, text in SZENEN:
    prompt, medias = baue(text, sets, figuren_in(text))
    out.append({"szene": nr, "titel": titel, "params": {
        "model": "happy_wan", "mode": "generate", "duration": 45, "resolution": "480p", "aspect_ratio": "16:9",
        "generate_audio": True, "folder_id": ORDNER, "prompt": prompt, "medias": medias}})
    if nr in VERLAENGERUNG:
        vtext = VERLAENGERUNG[nr]
        vprompt = baue_verlaengerung(vtext, FIG_VERL[nr])
        out.append({"szene": nr + "V", "titel": titel + " (Verlängerung)", "params": {
            "model": "happy_wan", "mode": "video_extend", "duration": 15, "resolution": "480p",
            "aspect_ratio": "16:9", "generate_audio": True, "folder_id": ORDNER, "prompt": vprompt,
            "medias": [{"value": JOBS.get(nr, "<JOB_ID_SZENE_" + nr + ">"), "role": "video_references"}]}})
(HIER / "clips.json").write_text(json.dumps({"requests": out}, ensure_ascii=False, indent=1))
print(len(out), "Clips")
