"""CLIP MONTAGE step 2 of 2.   lngvty py build.py A  ->  lngvty check  ->  lngvty render A
Clips slide in one after another. One caption line at y 1150, one big word behind the people per clip.
Hooks: A = as cut, B = a different first clip (change CLIPS in prep.py), C = different opening text. You add the song in the app when you post."""
import os
from fun import Reel, CREAM, WINE
from words import dur
import look
clips = [l.split("\t") for l in open("work/clips.txt").read().splitlines()]
L = [dur(f"assets/c{i}.mp4") for i in range(len(clips))]; S = [0]
for l in L: S.append(round(S[-1] + l, 3))
D = S[-1]
# ---- CHANGE THESE ----------------------------------------------------------
COLD = L[0]        # no text before this (the cold open, at least 3s)
TITLE = []         # hook title, if your style has one: (["line one", "line two"], start, end)
LINES = []         # (text, start, end) in seconds of the finished reel. "*word*" = italic. Dense enough to voice over (~3 words/s)
BEHIND = []        # (clip number, "WORD", baseline y, start, end[, color]). The word finishes the sentence on screen.
# -----------------------------------------------------------------------------
r = Reel(D)
for k in range(len(L)):
    sl = 1080 if k and look.part("cuts").get("transition", "slide") == "slide" else None   # every clip after the first slides in, unless your look uses straight cuts
    r.video(f"c{k}.mp4", S[k], S[k + 1], 1 + k * 10, slide=sl)
    if os.path.exists(f"assets/m{k}.webm"): r.video(f"m{k}.webm", S[k], S[k + 1], 4 + k * 10, slide=sl, occ=True)
for t, a, b in LINES:
    assert a >= COLD - 1e-3, f'"{t}" starts at {a}s, inside the {COLD:.1f}s no-text opening'
    r.line(t, a, b); r.h[-1] = r.h[-1].replace("z-index:9", "z-index:900")
for x in BEHIND:
    k, word, base, a, b = x[:5]; r.behind(word, base, a, b, *x[5:6], z=3 + k * 10)
for t, a, b in TITLE: r.title(t, a, b)
r.page()
print(f"montage {D:.2f}s, cold open {COLD:.1f}s. Now: lngvty check, then lngvty render A")
