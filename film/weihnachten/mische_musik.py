"""Legt die drei Suno-Stücke leise unter den Rohschnitt.

Erwartet musik/A.mp3, musik/B.mp3, musik/C.mp3 (die vom Nutzer gewählten Versionen)
und schnitt/geschenke_jagd_ohne_musik.mp4. Schreibt schnitt/geschenke_jagd_final.mp4.

Pro Clip (30 s) läuft das zugeordnete Stück weiter, wo es zuletzt aufgehört hat
(bei Bedarf in Schleife). Wechselt das Stück, wird kurz aus- und eingeblendet.
Unter Dialogen wird die Musik per Sidechain-Kompressor zusätzlich abgesenkt.
"""
import subprocess
import sys
from pathlib import Path

HIER = Path(__file__).parent
CLIP = 30.041667
ZUORDNUNG = {1: "A", 2: "B", 3: "B", 4: "C", 5: "B", 6: "C", 7: "C", 8: "C",
             9: "A", 10: "B", 11: "A", 12: "B", 13: "A", 14: "A"}
LAUTSTAERKE = 0.22


def dauer(pfad):
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(pfad)]))


def main(musik_dir=HIER / "musik", film=HIER / "schnitt" / "geschenke_jagd_ohne_musik.mp4",
         ziel=HIER / "schnitt" / "geschenke_jagd_final.mp4"):
    musik_dir, film, ziel = Path(musik_dir), Path(film), Path(ziel)
    stuecke = {k: musik_dir / f"{k}.mp3" for k in "ABC"}
    for p in stuecke.values():
        if not p.exists():
            sys.exit(f"fehlt: {p}")
    laengen = {k: dauer(p) for k, p in stuecke.items()}
    pos = {k: 0.0 for k in "ABC"}

    eingaben = ["-i", str(film)]
    for k in "ABC":
        eingaben += ["-stream_loop", "-1", "-i", str(stuecke[k])]
    idx = {"A": 1, "B": 2, "C": 3}

    teile, filter_ = [], []
    nummern = sorted(ZUORDNUNG)
    for n in nummern:
        k = ZUORDNUNG[n]
        start = pos[k] % laengen[k]
        pos[k] += CLIP
        vor = ZUORDNUNG.get(n - 1)
        nach = ZUORDNUNG.get(n + 1)
        fades = []
        if vor != k:
            fades.append("afade=t=in:d=1.5")
        if nach != k:
            fades.append(f"afade=t=out:st={CLIP - 1.5:.3f}:d=1.5")
        f = f"[{idx[k]}:a]atrim=start={start:.3f}:duration={CLIP:.6f},asetpts=PTS-STARTPTS," \
            f"aformat=sample_rates=48000:channel_layouts=stereo"
        if fades:
            f += "," + ",".join(fades)
        filter_.append(f + f"[m{n}]")
        teile.append(f"[m{n}]")
    filter_.append("".join(teile) + f"concat=n={len(teile)}:v=0:a=1,volume={LAUTSTAERKE}[bett]")
    filter_.append("[0:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[dlg][sc]")
    filter_.append("[bett][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[geduckt]")
    filter_.append("[dlg][geduckt]amix=inputs=2:duration=first:normalize=0,"
                   "loudnorm=I=-16:TP=-1.5[a]")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", *eingaben, "-filter_complex", ";".join(filter_),
           "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
           "-shortest", str(ziel)]
    subprocess.run(cmd, check=True)
    print(ziel, f"{dauer(ziel):.1f} s")


if __name__ == "__main__":
    main(*sys.argv[1:])
