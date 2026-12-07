# Endfassung: Vorspann + Film mit eingebrannten deutschen Untertiteln + Abspann.
# Vorher: baue_film.py, vorspann.py, abspann.py, ../untertitel/baue_srt.py 0 (-> film_ohne_vorspann.ass)
import subprocess
U = '../untertitel/film_ohne_vorspann.ass'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'geschenke_jagd_ohne_musik.mp4',
                '-vf', f'ass={U}:fontsdir=../schrift', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast',
                '-c:a', 'copy', 'film_mit_ut.mp4'], check=True)
teile = ['vorspann.mp4', 'film_mit_ut.mp4', 'abspann.mp4']
def vdur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                                                   'stream=duration', '-of', 'csv=p=0', f]))
args = ['ffmpeg', '-v', 'error', '-y']
for f in teile: args += ['-i', f]
fc = ''
for i, f in enumerate(teile):
    fc += (f'[{i}:v]setpts=PTS-STARTPTS,fps=24,format=yuv420p[v{i}];[{i}:a]aresample=48000,aformat=sample_rates=48000:'
           f'channel_layouts=stereo,asetpts=PTS-STARTPTS,apad,atrim=0:{vdur(f):.6f}[a{i}];')
fc += ''.join(f'[v{i}][a{i}]' for i in range(len(teile))) + f'concat=n={len(teile)}:v=1:a=1[v][a]'
args += ['-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium',
         '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', 'Die_Geschenke-Jagd_Endfassung.mp4']
subprocess.run(args, check=True)
print('fertig', vdur('Die_Geschenke-Jagd_Endfassung.mp4'))
