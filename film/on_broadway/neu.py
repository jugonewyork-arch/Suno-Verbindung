"""Nachdrehs zu „On Broadway“ (Clips 6, 7, 18). Aufruf: python3 neu.py requests_neu.json"""
import json, sys
import prompts as p
ALT = ('Strictly historical 1977: only old painted billboards, neon tubes and golden light bulbs. NO LED walls, NO video screens, NO glass skyscrapers. ')
N = {
 6: ('s', '0:00-0:08: one slow push-in from a medium shot to a close-up of her face in three-quarter profile, she stands under a glowing theater marquee with rows of golden light bulbs; soft natural warm light on her clean skin, plain natural make-up; she first smiles in wonder up at the lights, then the smile fades into quiet loneliness and she lowers her eyes; happy couples blurred behind her, a yellow Checker cab passes.'),
 7: ('e', '0:00-0:08: one continuous slow shot without a cut: he sits alone at night on a flat rooftop on a wooden crate between an old wooden water tank and the dark rear side of a giant bulb sign, the lit Empire State Building in the distance under a dark blue sky; he holds a wrapped sandwich, looks at the empty crate beside him, then lifts his eyes to the Empire State Building; the camera glides slowly around him, behind him only old brick buildings with dark roofs and a few warm windows.'),
 18: ('b', '0:00-0:08: the couple dances joyfully in the middle of a completely empty wet Broadway street at night in front of three old theater marquees with thousands of golden light bulbs and curved red neon tubes, golden reflections all over the wet asphalt; the camera circles them in one flowing movement, always with the old theater facades of low brick buildings behind them; he turns her under his arm, her skirt swings, she laughs, at the end he holds her close.'),
}
req = [dict(index=n, params=dict(model='muse_video_2_0', duration=8, aspect_ratio='9:16', medias=[dict(value=x, role='image_references') for x in p.R[w]], prompt=p.prompt(w, ALT + b, n))) for n, (w, b) in N.items()]
if __name__ == '__main__':
    open(sys.argv[1], 'w').write(json.dumps(dict(requests=req), ensure_ascii=False)); print(len(req))
