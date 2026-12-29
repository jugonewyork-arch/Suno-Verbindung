"""Nachgedrehte Szenen des ganzen Lieds: 1 und 4 (ein Waechter zersprang grundlos), 9 (Aehnlichkeit mit einer bekannten Anime-Figur), 20 (Abbruch bei Higgsfield, erstattet)."""
import json, sys
from ganzes_lied import STIL, REF, ENDE, S
RUHE = ' Calm majestic order, nothing breaks, no fight, no explosion, no people, no soldiers. No text, no letters, no numbers, no subtitles, no logo. Full-frame picture without borders.'
N = {
 1: (8, 'w', '0:00-0:04: breathtaking fast flight close above the moonlit sea of clouds, the clouds tear open and the colossal golden clock rises in front of the camera. 0:04-0:08: the camera flies straight into its open clockwork, past giant slowly turning golden gears, between hundreds of glowing stars that glide one behind the other on perfectly ordered golden rails.', RUHE),
 4: (9, 'w', '0:00-0:05: planets with brass rings and slow mechanical wings glide past the camera on golden rails in the night sky, one behind the other, all at exactly the same distance, close and huge. 0:05-0:09: the camera pulls back further and further, the whole night sky is one gigantic precise golden orrery of planets, rings and stars, everything clicks forward one step at the same moment.', RUHE),
 9: (7, 'rw', '0:00-0:04: the rebel looks up, behind him three gigantic constellations light up over the whole night sky, drawn only with thin glowing lines between bright stars, the dark sky shows through them: a poet in a wide cloak with a feather pen, a winged light bearer in a long robe with a torch, an old bearded smith in a long robe who holds up a flame. 0:04-0:07: the rebel on a burning meteor crashes into the marble bridge in front of a line of sentinels, shock wave of fire, porcelain splinters fly, he rises from the fire with his sword raised.', ENDE),
 20: (7, 'ow', '0:00-0:03: a flying wooden ship with patched sails glides beside the marble bridge, the five outcasts swing down on ropes and land on the bridge, cloaks and lanterns waving. 0:03-0:05: they charge forward side by side, a wave of orange light from their lanterns throws back a row of clockwork sentinels. 0:05-0:07: the little star winder flies boldly through the turmoil and pulls a golden winding key out of the back of a sentinel, which stops, freezes and tips over.', ENDE),
}
def requests():
    r = []
    for n, (d, f, t, e) in N.items():
        ref = ''.join(f'Reference image {i} {REF[k][1]}' for i, k in enumerate(f, 1))
        if e is RUHE: ref = 'Reference image 1 shows the world: the colossal golden clock above the moonlit clouds and the golden rails with stars; use only the clock, the rails and the clouds, not the bridge and not the figures. '
        r.append(dict(index=n, params=dict(model='muse_video_2_0', duration=d, aspect_ratio='9:16', medias=[dict(value=REF[k][0], role='image_references') for k in f], prompt=STIL + ref + t + e)))
    return r
if __name__ == '__main__':
    print(json.dumps(requests(), ensure_ascii=False, indent=1))
