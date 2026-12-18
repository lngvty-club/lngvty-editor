"""MINI DOCUMENTARY step 1 of 2: real moments in the order they happened, soft film grade, silent for your voiceover + song.
Run:  lngvty py prep.py"""
import glob, subprocess as sp
from cutout import masks, frames, cutout
from words import dur
import look
# ---- CHANGE THESE ----------------------------------------------------------
# (file, start second, length, cut out the people?) in the order they happened. The first is the 3s+ cold open.
# Cutouts are only needed if you put a word behind people in build.py. The default doc has NO text at all.
CLIPS = []    # empty = every file in src/, 2.2s each, no cutouts (a quick first look)
GRADE = "fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,eq=saturation=.9:contrast=1.04:gamma=1.04,colorbalance=rs=.02:bs=-.025:rh=.02:bh=-.03,unsharp=5:5:.3"
# -----------------------------------------------------------------------------
if look.grade(): GRADE = "fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920," + look.grade()   # your look's color
SHOT = look.part("cuts").get("seconds_per_shot", 2.2)
if not CLIPS:
    fs = sorted(f for f in glob.glob("src/*") if f.lower().endswith((".mov", ".mp4", ".m4v")))
    CLIPS = [(f, 0, min(3.0 if k == 0 else SHOT, dur(f)), False) for k, f in enumerate(fs)]
open("work/clips.txt", "w").write("\n".join(f"{f}\t{a}\t{l}\t{int(m)}" for f, a, l, m in CLIPS))
for i, (f, a, l, m) in enumerate(CLIPS):
    sp.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(a), "-i", f, "-t", str(l), "-an", "-vf", GRADE,
            "-c:v", "libx264", "-crf", "15", "-g", "10", "-pix_fmt", "yuv420p", f"assets/c{i}.mp4"], check=True)
    if m: frames(f"assets/c{i}.mp4", f"fr/{i}"); masks(f"fr/{i}", person=True); cutout(f"fr/{i}", f"assets/m{i}.webm")
print(f"{len(CLIPS)} clips ready. Next: build.py")
