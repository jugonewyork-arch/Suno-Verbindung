"""Anweisungen fuer Muse Video 2: Anime-Hook zu „The Rebel“ (Don Marquis). Aufruf: python3 prompts.py [requests.json]"""
import json, sys
REBELL, WAECHTERIN, WELT = 'd272ff6f-6c96-4f32-b6f9-3ef9aad7011a', '6a31d5d8-5116-486f-b263-b2b3c6ceecb0', '1a373953-abcd-4b68-834e-29078bd9ff64'
STIL = ('High-end 2D anime opening sequence, hand-drawn sakuga fight animation, crisp ink lines, cel shading, speed lines, impact frames, strong rim light, dramatic perspective, fluid fast motion, dynamic camera, vertical 9:16. '
        'Reference image 1 is the REBEL: keep his face, ember-red hair, dark coat, rust-red scarf and black sword with the glowing orange crack. '
        'Reference image 2 is the GUARDIAN: keep her face, silver-white ponytail, full white and gold armor, golden ring behind her head and lightning spear. '
        'Reference image 3 is the world: the colossal golden clock above the moonlit clouds, the marble bridge and the faceless porcelain clockwork sentinels. ')
ENDE = (' Fantasy combat without any blood or wounds; the sentinels are machines that burst into gears, sparks and porcelain splinters. '
        'NOBODY speaks or sings, mouths stay closed or clenched. No text, no letters, no numbers, no subtitles, no logo. Never show the character sheets themselves, never duplicate the rebel or the guardian. Full-frame picture without borders.')
# Beginn im Lied (erste Schlaege), Titel, Textzeile, Bild. Schnitte innerhalb der Clips liegen auf ganzen Takten (1,81 s)
S = [
 (160.384, 'Der Sturm auf die Brücke', '(Gitarrensolo) But how the heart', '0:00-0:02: the rebel sprints at full speed along the marble bridge straight toward the camera, his coat and scarf whipping, a wall of sentinels lowers its halberds. 0:02-0:04: side view, he slides under a halberd and cuts through three sentinels in one glowing orange arc, gears fly everywhere. 0:04-0:06: he runs up the falling body of a sentinel, spins in the air and smashes the next row with a shock wave. 0:06-0:08: he lands on one knee in a cloud of sparks and lifts his head, at the end of the bridge the guardian stands alone before the golden clock, lightning crackling around her spear.'),
 (167.655, 'Duell im freien Fall', 'leaps up to greet the headlong, rebel flight, whenas some', '0:00-0:02: the rebel leaps off the bridge high into the night sky, seen from below against the huge clock. 0:02-0:04: the guardian dives toward him with her cape spread, sword and lightning spear collide in a blinding impact. 0:04-0:08: both fall side by side headfirst through the clouds, trading extremely fast blows, orange and blue flashes, the camera spirals around them as they fall.'),
 (174.918, 'Der Meteor', 'meteor blazes across the night! Some comet', '0:00-0:02: the guardian hurls a giant bolt of lightning, the rebel blocks it with his sword and is thrown down into the dark clouds. 0:02-0:04: close-up in the darkness, his eyes snap open, amber light flares up in them, the crack in his sword blazes. 0:04-0:08: he bursts into bright flame like a burning meteor, turns around and shoots upward, a long comet tail of fire tears the whole sea of clouds apart, straight toward the golden clock.'),
 (182.170, 'Der letzte Schlag', 'Byron—Lucifer—has dared to Be, and fight!', '0:00-0:02: the guardian plants herself before the clock and raises a shield of golden light rings, the burning rebel races toward her. 0:02-0:04: his sword strikes the shield, extreme slow motion, cracks of light run through the rings and through the giant clock behind her. 0:04-0:06: the clock shatters in a gigantic explosion of golden gears and light. 0:06-0:08: silence after the storm, hundreds of freed stars stream in all directions across the night sky, the rebel floats among them from behind, sword lowered, scarf waving, the guardian beside him lowers her spear and looks up at the free stars in wonder.'),
]
SCHLUSS = 189.416
def requests():
    return [dict(index=n, params=dict(model='muse_video_2_0', duration=8, aspect_ratio='9:16',
            medias=[dict(value=x, role='image_references') for x in (REBELL, WAECHTERIN, WELT)], prompt=STIL + s[3] + ENDE)) for n, s in enumerate(S, 1)]
if __name__ == '__main__':
    r = requests()
    if len(sys.argv) > 1: open(sys.argv[1], 'w').write(json.dumps(dict(requests=r), ensure_ascii=False))
    print(len(r), 'Clips', sum(x['params']['duration'] for x in r), 's')
