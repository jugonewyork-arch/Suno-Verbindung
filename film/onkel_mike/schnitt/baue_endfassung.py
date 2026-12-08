# Endfassung „Onkel Mike, der Sternekoch“: Vorspann + 9 Szenen mit 4 Verlängerungen + Abspann.
# Jede Tonspur wird exakt auf die Bildlänge ihres Clips gebracht (lippensynchron); der Filmteil wird
# auf -16 LUFS normalisiert, Vor- und Abspann sind schon auf -18 LUFS.
# Vorher: vorspann.py, abspann.py. Keine Untertitel nötig (Dialoge auf Deutsch).
import subprocess
from pathlib import Path

HIER = Path(__file__).resolve().parent
C = HIER.parent / 'clips'
reihe = ['szene1_v1', 'szene1V', 'szene2_v1', 'szene3_v1', 'szene3V', 'szene4_v1', 'szene4V',
         'szene5_v1', 'szene6_v1', 'szene6V', 'szene7_v1', 'szene8_v1', 'szene9_v1']
clips = [C / f'{n}.mp4' for n in reihe]
teile = [HIER / 'vorspann.mp4'] + clips + [HIER / 'abspann.mp4']
ZIEL = HIER / 'Onkel_Mike_der_Sternekoch_Endfassung.mp4'


def vdur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                                          'stream=duration', '-of', 'csv=p=0', str(f)]))


args = ['ffmpeg', '-v', 'error', '-y']
for f in teile:
    args += ['-i', str(f)]
fc = ''
for i, f in enumerate(teile):
    fc += (f'[{i}:v]setpts=PTS-STARTPTS,fps=24,format=yuv420p[v{i}];[{i}:a]aresample=48000,aformat=sample_rates=48000:'
           f'channel_layouts=stereo,asetpts=PTS-STARTPTS,apad,atrim=0:{vdur(f):.6f}[a{i}];')
n = len(clips)
fc += ''.join(f'[v{i}][a{i}]' for i in range(1, n + 1)) + f'concat=n={n}:v=1:a=1[vf][af0];[af0]loudnorm=I=-16:TP=-1.5,aresample=48000[af];'
fc += f'[v0][a0][vf][af][v{n + 1}][a{n + 1}]concat=n=3:v=1:a=1[v][a]'
args += ['-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium',
         '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', str(ZIEL)]
subprocess.run(args, check=True)
print('fertig', round(vdur(ZIEL), 2), 's =', round(30 + sum(vdur(c) for c in clips) + 45, 2), 's erwartet')
