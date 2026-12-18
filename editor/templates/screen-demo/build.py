"""SCREEN DEMO step 2 of 2.   lngvty py build.py A  ->  lngvty check  ->  lngvty render A
Part 1: the speaker full screen with one big word behind them. Part 2 (from SPLIT): the screen recording on a cream panel at the top,
wine captions under it, the speaker below with their head overlapping the panel edge."""
import sys
from fun import Reel, CREAM, WINE
from words import load, dur, chunks
V = sys.argv[1] if len(sys.argv) > 1 else "A"
W = load("assets/take.words.json"); D = dur("assets/take.mp4")
# ---- CHANGE THESE ----------------------------------------------------------
SPLIT = min(3.4, D / 2)   # when it cuts to the screen
BIG = None                # ("WORD", baseline y, start, end) during part 1, e.g. ("CLAUDE", 418, .5, 1.9)
TITLE = []         # hook title, if your style has one: (["line one", "line two"], start, end)
LINES1 = []               # captions for part 1 (white, y 1150). Empty = automatic
LINES2 = []               # captions for part 2 (wine, y 700).   Empty = automatic
# -----------------------------------------------------------------------------
EDGE, DY = 860, 410
r = Reel(D)
r.h.append(f'<audio id="vo" class="clip" src="assets/take.m4a" data-start="0" data-duration="{D:.3f}" data-track-index="0"></audio>')
r.video("take.mp4", 0, SPLIT, 1); r.video("me.webm", 0, SPLIT, 4, occ=True)
if BIG: r.behind(BIG[0], BIG[1], BIG[2], BIG[3], z=3, w=790)
for t, a, b in (LINES1 or chunks(W, end=SPLIT)): r.line(t, a, b)
for t, a, b in TITLE: r.title(t, a, b)
def low(): r.h[-1] = r.h[-1].replace('class="vw" style="', f'class="vw" style="transform:translateY({DY}px);')
r.video("take.mp4", SPLIT, D, 1, at=SPLIT); low()
r.el("", SPLIT, D, 2, f"left:0;top:0;width:1080px;height:{EDGE}px;background:{CREAM}", "", True)
r.video("me.webm", SPLIT, D, 5, at=SPLIT, occ=True); low()
v = r.video("screen.mp4", SPLIT, D, 6, occ=True)
r.h[-1] = r.h[-1].replace('class="vw" style="', 'class="vw" style="left:67px;top:262px;width:946px;height:410px;border-radius:26px;overflow:hidden;box-shadow:0 14px 44px rgba(90,26,43,.16);').replace('class="clip vid"', 'class="clip vid" style="width:946px;height:410px"')
r.js.append(f'tl.fromTo("#{v}w",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.26,ease:"power3.out"}},{SPLIT});')
for t, a, b in (LINES2 or chunks(W, start=SPLIT, end=D)):
    r.line(t, a, b, color=WINE, y=700, px=70); r.h[-1] = r.h[-1].replace("z-index:9", "z-index:8")
r.page()
print(f"{V}: {D:.2f}s, split at {SPLIT}s. Now: lngvty check, then lngvty render {V}")
