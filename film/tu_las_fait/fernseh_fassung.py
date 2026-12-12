# 16:9-Fassung (1920x1080) für Fernseher/YouTube: das Hochformat-Video scharf in der Mitte,
# links und rechts dasselbe Bild vergrößert, unscharf und abgedunkelt als Hintergrund.
import subprocess
from pathlib import Path
HIER = Path(__file__).resolve().parent
Q, Z = HIER / 'Tu_las_fait_mit_Uebersetzung.mp4', HIER / 'Tu_las_fait_16zu9_Fernseher.mp4'
fc = ('[0:v]split[a][b];'
      '[a]scale=1920:-2:flags=bicubic,crop=1920:1080,boxblur=28:2,eq=brightness=-0.13:saturation=0.85[hg];'
      '[b]scale=-2:1080:flags=lanczos,unsharp=5:5:0.6[vg];'
      '[hg][vg]overlay=(W-w)/2:0,vignette=PI/5,format=yuv420p[v]')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(Q), '-filter_complex', fc, '-map', '[v]', '-map', '0:a',
                '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-r', '24', '-c:a', 'aac', '-b:a', '192k',
                '-movflags', '+faststart', str(Z)], check=True)
print('fertig', Z.name)
