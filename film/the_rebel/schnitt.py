"""Schneidet die vier Clips auf die Schlaege des Lieds (ohne Ton), im Lied ab 2:40,384.
Aufruf: python3 schnitt.py <Ordner mit 01.mp4 bis 04.mp4> <Ausgabe.mp4>
"""
import pathlib, subprocess, sys
FPS = 24
# Erste Schlaege der 17 Takte aus Sunos Taktanalyse; dazwischen je 4 Schlaege
TAKTE = [160.38377, 162.20881, 164.03406, 165.84979, 167.65483, 169.46592, 171.28529, 173.10369, 174.91825, 176.73073, 178.544, 180.35721, 182.17004, 183.98248, 185.79346, 187.60377, 189.41565, 191.22831]
SCHLAG = [a + (b-a)*k/4 for a, b in zip(TAKTE, TAKTE[1:]) for k in range(4)] + [TAKTE[-1]]
# (Clip, von s, bis s, Schlaege)
STUECKE = [
 (1, .35, 2.5, 4),     # Lauf auf die Waechter zu
 (1, 2.5, 4.42, 4),    # Hieb auf den ersten Schlag
 (1, 4.42, 6.1, 4),    # Einschlag im Marmor
 (1, 6.1, 8, 4),       # die Waechterin
 (2, 0, 1.42, 3),      # Absprung
 (2, 1.6, 2.25, 1),    # Sturzflug
 (2, 2.25, 2.875, 2),  # Schwert trifft Speer
 (2, 2.875, 5.75, 5),  # Duell im Fall
 (2, 5.75, 7.21, 3), (2, 7.21, 8, 2),
 (3, 0, 2.667, 6),     # Blitz und Sturz, „meteor blazes“
 (3, 2.667, 4.6, 5),   # Augen und Schwert
 (3, 4.6, 5.833, 3),   # Entflammen
 (3, 5.833, 8, 6),     # Flug als Meteor, „Some comet“
 (4, 0, 2.17, 4),      # Anlauf
 (4, 2.17, 4.08, 4),   # Schwert auf Schild, „to Be“
 (4, 4.08, 5.917, 4),  # die Uhr zerspringt, „fight!“
 (4, 5.917, 8, 4),     # freie Sterne
]
RAND = {}   # Clip: Beschnitt
if __name__ == '__main__':
    D, OUT = pathlib.Path(sys.argv[1]).resolve(), sys.argv[2]
    assert sum(s[3] for s in STUECKE) == len(SCHLAG)-1
    pos, k, ein, filt = 0, 0, [], []
    bild = lambda t: round((t-SCHLAG[0])*FPS)
    for i, (q, v, b, n) in enumerate(STUECKE):
        m = bild(SCHLAG[pos+n]) - bild(SCHLAG[pos]); pos += n; r = RAND.get(q, 1); a, e = round(v*FPS), round(b*FPS)
        ein += ['-i', str(D/f'{q:02d}.mp4')]
        filt.append(f'[{i}:v]trim=start_frame={a}:end_frame={e},setpts=(PTS-STARTPTS)*{m/(e-a):.6f},fps={FPS},crop=iw*{r}:ih*{r},scale=720:1280:flags=lanczos,setsar=1,tpad=stop_mode=clone:stop=12,trim=end_frame={m},setpts=PTS-STARTPTS[v{i}]')
        print(q, v, b, f'{SCHLAG[pos-n]-SCHLAG[0]:.2f} s', m, 'Bilder', f'x{(e-a)/m:.2f}')
    f = ';'.join(filt) + ';' + ''.join(f'[v{i}]' for i in range(len(filt))) + f'concat=n={len(filt)}:v=1[o]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ein, '-filter_complex', f, '-map', '[o]', '-an', '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT], check=True)
