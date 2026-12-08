# Endfassung „Onkel Mike, der Sternekoch“: Vorspann + 9 Szenen mit 4 Verlängerungen + Abspann.
# Jede Tonspur wird exakt auf die Bildlänge ihres Clips gebracht (lippensynchron); der Filmteil wird
# auf -16 LUFS normalisiert, Vor- und Abspann sind schon auf -18 LUFS.
# Vorher: vorspann.py, abspann.py. Keine Untertitel nötig (Dialoge auf Deutsch).
import subprocess
from pathlib import Path

HIER = Path(__file__).resolve().parent
C = HIER.parent / 'clips'
# (Clip, [(von, bis), ...]) – None = ganzer Clip. Schnitte an Einstellungsgrenzen (Nutzerwunsch 8.12.2026):
# In 4V ab 8,21 s und in 6V in den Fenster-Einstellungen 0–2,0 s und 7,96–10,21 s erscheint statt Papa
# ein fremder Mann; diese Stellen fallen weg.
reihe = [('szene1_v1', None), ('szene1V', None), ('szene2_v1', None), ('szene3_v1', None), ('szene3V', None),
         ('szene4_v1', None), ('szene4V', [(0, 8.208)]), ('szene5_v1', None), ('szene6_v1', None),
         ('szene6V', [(2.0, 7.958), (10.208, None)]), ('szene7_v1', None), ('szene8_v1', None), ('szene9_v1', None)]
clips = [C / f'{n}.mp4' for n, _ in reihe]
teile = [HIER / 'vorspann.mp4'] + clips + [HIER / 'abspann.mp4']
bereiche = [None] + [b for _, b in reihe] + [None]
ZIEL = HIER / 'Onkel_Mike_der_Sternekoch_Endfassung.mp4'


def vdur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                                          'stream=duration', '-of', 'csv=p=0', str(f)]))


args = ['ffmpeg', '-v', 'error', '-y']
for f in teile:
    args += ['-i', str(f)]
fc = ''
laenge = 0.0
for i, f in enumerate(teile):
    d = vdur(f)
    stuecke = bereiche[i] or [(0, None)]
    for j, (a, e) in enumerate(stuecke):
        e = d if e is None else e
        laenge += e - a if 0 < i < len(teile) - 1 else 0
        fc += (f'[{i}:v]trim={a}:{e},setpts=PTS-STARTPTS,fps=24,format=yuv420p[v{i}_{j}];[{i}:a]aresample=48000,'
               f'aformat=sample_rates=48000:channel_layouts=stereo,apad,atrim={a}:{e},asetpts=PTS-STARTPTS'
               + (f',afade=t=in:d=0.03,afade=t=out:st={e - a - 0.03:.3f}:d=0.03' if bereiche[i] else '') + f'[a{i}_{j}];')
    if len(stuecke) > 1:
        fc += ''.join(f'[v{i}_{j}][a{i}_{j}]' for j in range(len(stuecke))) + f'concat=n={len(stuecke)}:v=1:a=1[v{i}][a{i}];'
    else:
        fc += f'[v{i}_0]null[v{i}];[a{i}_0]anull[a{i}];'
n = len(clips)
fc += ''.join(f'[v{i}][a{i}]' for i in range(1, n + 1)) + f'concat=n={n}:v=1:a=1[vf][af0];[af0]loudnorm=I=-16:TP=-1.5,aresample=48000[af];'
fc += f'[v0][a0][vf][af][v{n + 1}][a{n + 1}]concat=n=3:v=1:a=1[v][a]'
args += ['-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium',
         '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', str(ZIEL)]
subprocess.run(args, check=True)
print('fertig', round(vdur(ZIEL), 2), 's =', round(30 + laenge + 45, 2), 's erwartet')
