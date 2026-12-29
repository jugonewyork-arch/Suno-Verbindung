"""Nachdrehs: 2 (dritte Hand), 5 (Band doppelt), 20 (Leuchtfeuer brennt zu frueh). Aufruf: python3 neu.py requests.json"""
import json, sys
from drehbuch import S, anfrage
N = {
 2: ('0-4 s: a colossal green wave rises in slow motion in front of NIAMH on the rocks, seen from behind her, taller than the cliffs. 4-7 s: inside the glassy, light-filled water appears CORMAC on the deck of the ship, looking at her; seen from the side she lays ONE hand flat against the wall of water and he lays ONE hand against it from the other side, palm to palm, the water between them glows. 7-10 s: the wave breaks, the vision bursts into white foam, NIAMH stands alone in the falling spray.', ' Exactly two hands are visible in the touching shot, one of hers and one of his, correct anatomy.', None),
 5: ('Night on the deck of the sailing ship. 0-2 s: close-up of the open palm of CORMAC on the wooden rail, in it lies the torn strip of crimson cloth, moonlight; both wrists are bare. 2-5 s: he closes the fist around the strip, presses it to his forehead with closed eyes, slow push-in on his face; stars and dark water glide by behind him.', ' There is only one single strip of crimson cloth in the picture, held in his fist, nothing is tied around his wrists.', 'C'),
 20: ('Night, the storm is back. 0-3 s: extreme close-up, NIAMH opens her eyes full of determination, firelight in them. 3-7 s: with a burning torch in her hand she runs up the steep cliff path, shawl and hair flying, giant waves explode against the rocks beside her. 7-10 s: tracking shot close behind her as she climbs the steep outer stone steps of the round tower against the wind, torch raised, still on her way up when the shot ends.', ' The iron basket on the tower stays dark, empty and unlit the whole time; the only fire is the torch in her hand.', None),
}
if __name__ == '__main__':
    a = []
    for i, (akt, extra, bild) in N.items():
        s = list(S[i - 1]); s[6] = akt
        if bild: s[2] = bild
        a.append(anfrage(i, s, extra))
    json.dump({'a': a}, open(sys.argv[1], 'w'), ensure_ascii=False); print(len(a), sum(x['params']['duration'] for x in a), 's')
