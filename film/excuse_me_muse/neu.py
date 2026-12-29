"""Nachdrehs: 6 (Leo war schon draussen), 13 (technischer Fehler), 20 (staerkeres Schlussbild). Aufruf: python3 neu.py requests.json"""
import json, sys
from drehbuch import S, anfrage
N = {
 6: ('lu', 'The first six seconds play entirely INSIDE the studio. 0-3 s: inside the studio in a pale beam of moonlight THE MUSE plays her lyre and stretches out one hand to LEO to hold him back; he shakes his head. 3-4 s: close-up, his hand grabs the iron hammer from the workbench. 4-6 s: seen from behind he sprints through the studio, over a table, straight towards the huge window with the night sky behind it. 6-10 s: seen from outside he bursts out of the window from the warm lit studio into the night, the glass explodes into thousands of glittering shards, extreme slow motion, he hangs in mid-air above the snowy street, hammer in his hand, full moon behind him.', ''),
 13: ('lk', None, ''),
 20: ('lurk', '0-2 s: LEO and THE MUSE side by side, both hands on the golden hammer, drive it into the furnace chest of THE IRON COLOSSUS, blinding white impact frame. 2-5 s: the whole machine bursts apart into thousands of colourful silk ribbons and small gears, nothing remains of it, behind it a huge red-gold sunrise breaks through between the houses. 5-7 s: silk ribbons rain softly on the cheering workers, they catch them with raised hands. 7-11 s: final hero shot, low angle against the giant rising sun: LEO in the middle thrusts the glowing golden hammer high up into the sky with a stretched arm, on his left THE MUSE, on his right ROSA with the waving plain red flag, ribbons whirl around them, the camera pushes in fast and stops hard on this pose.', ' THE IRON COLOSSUS does not appear any more after it has burst.'),
}
if __name__ == '__main__':
    a = []
    for i, (bild, akt, extra) in N.items():
        s = list(S[i - 1]); s[2] = bild; s[6] = akt or s[6]; a.append(anfrage(i, s, extra))
    json.dump({'a': a}, open(sys.argv[1], 'w'), ensure_ascii=False); print(len(a), sum(x['params']['duration'] for x in a), 's')
