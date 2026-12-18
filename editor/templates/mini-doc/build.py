"""MINI DOCUMENTARY step 2 of 2.   lngvty py build.py A  ->  lngvty check  ->  lngvty render A
Hard cuts, chronological, silent. Default is NO text: you voice over it and add a song.
Hooks: A/B/C = three different opening shots (change the first clip in prep.py), since there is no text to change.
No clock-time overlays."""
import os
from fun import Reel, CREAM, WINE
from words import dur
clips = [l.split("\t") for l in open("work/clips.txt").read().splitlines()]
L = [dur(f"assets/c{i}.mp4") for i in range(len(clips))]; S = [0]
for l in L: S.append(round(S[-1] + l, 3))
D = S[-1]
# ---- CHANGE THESE (only if the person asks for text) -----------------------------
TITLE = []         # hook title, if your style has one: (["line one", "line two"], start, end)
LINES = []     # (text, start, end), never inside the first 3s
BEHIND = []    # (clip number, "WORD", baseline y, start, end)
# -----------------------------------------------------------------------------
r = Reel(D)
for k in range(len(L)):
    r.video(f"c{k}.mp4", S[k], S[k + 1], 1 + k * 10)
    if os.path.exists(f"assets/m{k}.webm"): r.video(f"m{k}.webm", S[k], S[k + 1], 4 + k * 10, occ=True)
for t, a, b in LINES:
    assert a >= 3, "no text in the first 3 seconds"
    r.line(t, a, b); r.h[-1] = r.h[-1].replace("z-index:9", "z-index:900")
for k, w, base, a, b in BEHIND: r.behind(w, base, a, b, z=3 + k * 10)
for t, a, b in TITLE: r.title(t, a, b)
r.page()
print(f"mini doc {D:.2f}s, {len(L)} clips. Now: lngvty check, then lngvty render A")
