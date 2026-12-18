"""CLIP MONTAGE step 1 of 2: trim each clip, grade it, cut out the people so big words can sit behind them.
Run:  lngvty py prep.py      Silent on purpose: you add the song (and maybe a voiceover) when you post."""
import glob, os, subprocess as sp
from cutout import masks, frames, cutout
from words import dur
import look
# ---- CHANGE THESE ----------------------------------------------------------
# (file, start second, length, cut out the person?)  in the order they play. The FIRST clip is the cold open:
# the most captivating moment, at least 3 seconds, no text on it. Start right at the action.
CLIPS = []    # empty = every file in src/, 2.5s from the start of each, all cut out (a quick first look)
GRADE = "fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,eq=contrast=1.03:saturation=1.04"
# -----------------------------------------------------------------------------
if look.grade(): GRADE = "fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920," + look.grade()   # your look's color
SHOT = look.part("cuts").get("seconds_per_shot", 2.5)
if not CLIPS:
    fs = sorted(f for f in glob.glob("src/*") if f.lower().endswith((".mov", ".mp4", ".m4v")))
    CLIPS = [(f, 0, min(3.0 if k == 0 else SHOT, dur(f)), True) for k, f in enumerate(fs)]
open("work/clips.txt", "w").write("\n".join(f"{f}\t{a}\t{l}\t{int(m)}" for f, a, l, m in CLIPS))
for i, (f, a, l, m) in enumerate(CLIPS):
    sp.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(a), "-i", f, "-t", str(l), "-an", "-vf", GRADE,
            "-c:v", "libx264", "-crf", "15", "-g", "10", "-pix_fmt", "yuv420p", f"assets/c{i}.mp4"], check=True)
    if m: frames(f"assets/c{i}.mp4", f"fr/{i}"); masks(f"fr/{i}", person=True); cutout(f"fr/{i}", f"assets/m{i}.webm")
print(f"{len(CLIPS)} clips ready. Next: build.py")
