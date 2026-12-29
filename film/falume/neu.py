"""Nachdrehs: 1, 3, 4, 26 (grundlose Schattenwesen), 8 (Delfin), 17 (zwei Schwerter), 20, 21 (Pferd mitten im Fusskampf). Aufruf: python3 neu.py [requests.json]"""
import json, sys
from drehbuch import STIL, HOELLE, MOND, REF, S
REF = dict(REF, z=('bfab742d-58bc-44ba-842b-1c0e09358b11', 'is FALUME, one old knight on foot: keep his weathered face with the scar, long white hair, full white beard, dark steel armor with worn gold ornaments, tattered crimson cape and his one glowing sunset-colored sword. '))
ENDE = (' No blood, no wounds. NOBODY speaks or sings, mouths stay closed. No text, no letters, no numbers, no subtitles, no logo. '
        'Never show the character sheets themselves, never show the same character twice in one picture. Full-frame picture without borders.')
ALLEIN = ' This is a peaceful ride without any fight: the sky and the land are empty, only the one rider and his one horse are there, the sword stays lowered at his side.'
FUSS = ' Falume is on foot in every shot, there is no horse anywhere in this scene. Only two people are in the scene.'
N = {
 1: ('f', S[0][5], S[0][6] + ALLEIN),
 3: ('f', S[2][5], S[2][6] + ALLEIN),
 4: ('f', S[3][5], S[3][6].replace('0:00-0:03: the last', '0:00-0:03: side view in full gallop, the last') + ALLEIN),
 8: ('f', S[7][5], '0:00-0:03: a northern sea at night, enormous glowing green waves roll like moving hills, black standing stones rise out of the water, green northern lights above, the sea is empty. 0:03-0:07: Falume gallops on the surface of the water between the wave mountains, each hoofbeat a flash of green light, a wave breaks behind him, the crimson cape the only warm color.' + ALLEIN),
 17: ('zh', HOELLE, '0:00-0:03: seen from behind, Falume walks alone and slowly up the wide black stairs toward the throne of fire, holding his one sword in his right hand, silent ghost knights stand motionless far away on both sides. 0:03-0:07: he stops, sets the point of this same sword into the stone in front of him and rests both hands on its hilt, bowing his head, his cape sinks slowly, the wind dies down, one ember lands on his glove. He owns exactly one sword, nothing hangs at his belt. There is no horse in this scene.'),
 20: ('zbh', HOELLE, S[19][6].replace('both rush at each other', 'the two men sprint at each other on foot') + FUSS),
 21: ('zbh', HOELLE, S[20][6].replace('both fall and land', 'the two men fall and land on their feet') + FUSS),
 26: ('fa', MOND, S[25][6] + ALLEIN),
}
def requests():
    return [dict(index=n, params=dict(model='muse_video_2_0', duration=7, aspect_ratio='9:16', medias=[dict(value=REF[k][0], role='image_references') for k in b],
            prompt=STIL + farbe + ''.join(f'Reference image {i} {REF[k][1]}' for i, k in enumerate(b, 1)) + t + ENDE)) for n, (b, farbe, t) in N.items()]
if __name__ == '__main__':
    r = requests()
    if len(sys.argv) > 1: json.dump(dict(a=r), open(sys.argv[1], 'w'), ensure_ascii=False)
    print(len(r), 'Clips', sum(x['params']['duration'] for x in r), 's'); print(r[5]['params']['prompt'])
