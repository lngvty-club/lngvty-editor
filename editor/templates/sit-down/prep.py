"""SIT-DOWN (classy) step 1 of 2: cut the take, clean the voice, cut the speaker out so photos can sit behind their head.
Run from the project folder:   lngvty py prep.py A      (then B, then C: one per hook)
Re-run whenever you change HOOKS or BODY."""
import json, os, subprocess as sp, sys
from cutout import masks, frames, cutout
from words import dur
V = sys.argv[1] if len(sys.argv) > 1 else "A"

# ---- CHANGE THESE ----------------------------------------------------------
SRC = "src/take.mov"          # the sit-down take (any phone video)
# Opening line(s) for each hook, as [start, end] seconds in SRC. Each hook must be something really said on camera.
HOOKS = {"A": [], "B": [], "C": []}
# The lines you keep, in order, as [start, end] seconds in SRC. Empty = the whole take.
# Find them with:  lngvty transcribe src/take.mov   and   lngvty pauses src/take.mov
BODY = []
ME_H = 960                    # height of the cutout from the top: head and shoulders
# -----------------------------------------------------------------------------

segs = (HOOKS.get(V) or []) + BODY or [[0, dur(SRC)]]
json.dump(segs, open(f"work/seg_{V}.json", "w"))
if not os.path.exists("work/clean.wav"):
    sp.run(["lngvty", "isolate", SRC, "work/clean.wav"], check=True)
sp.run([sys.executable, os.path.join(os.environ["LNGVTY_HOME"], "lib/cut.py"), SRC, f"work/seg_{V}.json", "assets/take.mp4",
        "--audio", "work/clean.wav", "--grade", "sitdown"], check=True)
frames("assets/take.mp4", "fr"); masks("fr", person=True); cutout("fr", "assets/me.webm", h=ME_H)
sp.run(["lngvty", "transcribe", "assets/take.mp4"], check=True)
print(f"hook {V}: {dur('assets/take.mp4'):.2f}s. Next: open assets/take.words.txt and fill in build.py")
