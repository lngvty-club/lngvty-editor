"""SCREEN DEMO step 1 of 2: the speaker talking + their screen recording.   lngvty py prep.py A"""
import json, os, subprocess as sp, sys
from cutout import masks, frames, cutout
from words import dur
V = sys.argv[1] if len(sys.argv) > 1 else "A"
# ---- CHANGE THESE ----------------------------------------------------------
SRC = "src/take.mov"           # the talking take
SCREEN = "src/screen.mov"      # the real screen recording (never a mock-up)
SCREEN_AT = 0                  # second in the screen recording to start from
HOOKS = {"A": [], "B": [], "C": []}
BODY = []
# -----------------------------------------------------------------------------
segs = (HOOKS.get(V) or []) + BODY or [[0, dur(SRC)]]
json.dump(segs, open(f"work/seg_{V}.json", "w"))
if not os.path.exists("work/clean.wav"): sp.run(["lngvty", "isolate", SRC, "work/clean.wav"], check=True)
sp.run([sys.executable, os.path.join(os.environ["LNGVTY_HOME"], "lib/cut.py"), SRC, f"work/seg_{V}.json", "assets/take.mp4", "--audio", "work/clean.wav"], check=True)
sp.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", "assets/take.mp4", "-vn", "-c:a", "aac", "-b:a", "256k", "assets/take.m4a"], check=True)
# the screen fills a 946x410 panel near the top (Instagram's safe area for screens)
sp.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(SCREEN_AT), "-i", SCREEN, "-an", "-vf",
        "fps=30,scale=1892:820:force_original_aspect_ratio=increase:flags=lanczos,crop=1892:820", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "assets/screen.mp4"], check=True)
frames("assets/take.mp4", "fr"); masks("fr", person=True); cutout("fr", "assets/me.webm")
sp.run(["lngvty", "transcribe", "assets/take.mp4"], check=True)
print(f"hook {V}: {dur('assets/take.mp4'):.2f}s. Next: build.py")
