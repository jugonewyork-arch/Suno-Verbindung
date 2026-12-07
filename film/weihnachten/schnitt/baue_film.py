# Baut geschenke_jagd_ohne_musik.mp4 aus liste.txt; jede Tonspur wird exakt auf die Bildlaenge des Clips gebracht (lippensynchron).
import re,subprocess
files=[re.search(r"'(.+)'",l).group(1) for l in open('liste.txt') if l.strip()]
def vdur(f): return float(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=duration','-of','csv=p=0',f]))
args=['ffmpeg','-v','error','-y']
for f in files: args+=['-i',f]
fc=''
for i,f in enumerate(files):
    d=vdur(f)
    fc+=f"[{i}:v]setpts=PTS-STARTPTS[v{i}];[{i}:a]aresample=48000,aformat=sample_rates=48000:channel_layouts=stereo,asetpts=PTS-STARTPTS,apad,atrim=0:{d:.6f}[a{i}];"
fc+=''.join(f"[v{i}][a{i}]" for i in range(len(files)))+f"concat=n={len(files)}:v=1:a=1[v][a0];[a0]loudnorm=I=-16:TP=-1.5[a]"
args+=['-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-crf','20','-preset','veryfast','-c:a','aac','-b:a','192k','-ar','48000','geschenke_jagd_ohne_musik.mp4']
subprocess.run(args,check=True)
