"""WALK AND TALK step 1 of 2: cut the walking take, clean the voice, cut the speaker out so a big word can sit behind them.
Run:  lngvty py prep.py A   (then B, C for the other hooks)"""
import json, os, subprocess as sp, sys
from cutout import masks, frames, cutout
from words import dur
V = sys.argv[1] if len(sys.argv) > 1 else "A"
# ---- CHANGE THESE ----------------------------------------------------------
SRC = "src/take.mov"
HOOKS = {"A": [], "B": [], "C": []}   # opening line per hook, [start, end] in SRC
BODY = []                             # lines you keep, [start, end] in SRC. Empty = whole take
# -----------------------------------------------------------------------------
segs = (HOOKS.get(V) or []) + BODY or [[0, dur(SRC)]]
json.dump(segs, open(f"work/seg_{V}.json", "w"))
if not os.path.exists("work/clean.wav"): sp.run(["lngvty", "isolate", SRC, "work/clean.wav"], check=True)
sp.run([sys.executable, os.path.join(os.environ["LNGVTY_HOME"], "lib/cut.py"), SRC, f"work/seg_{V}.json", "assets/take.mp4",
        "--audio", "work/clean.wav", "--grade", "walk"], check=True)
sp.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", "assets/take.mp4", "-vn", "-c:a", "aac", "-b:a", "256k", "assets/take.m4a"], check=True)
frames("assets/take.mp4", "fr"); masks("fr", person=True); cutout("fr", "assets/me.webm")
sp.run(["lngvty", "transcribe", "assets/take.mp4"], check=True)
print(f"hook {V}: {dur('assets/take.mp4'):.2f}s. Next: fill in build.py from assets/take.words.txt")
