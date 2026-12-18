"""WALK AND TALK step 2 of 2.   lngvty py build.py A  ->  lngvty check  ->  lngvty render A
Tidy rule: ONE caption line, always centered at y 1150. At most ONE big word behind the speaker at a time. One animation at a time.
The big word finishes the sentence, so it is never repeated in the caption. Key words in *stars* turn italic."""
import sys
from fun import Reel, CREAM, WINE
from words import load, dur, chunks, find, T
V = sys.argv[1] if len(sys.argv) > 1 else "A"
W = load("assets/take.words.json"); D = dur("assets/take.mp4")
# ---- CHANGE THESE ----------------------------------------------------------
TITLE = []         # hook title, if your style has one: (["line one", "line two"], start, end)
LINES = []    # (text, start, end). "*word*" = italic key word. Empty = automatic captions to start from.
BEHIND = []   # ("WORD", baseline y, start, end[, color]). Baseline about 600-850 so the head covers the bottom of it.
              # color CREAM on darker shots, WINE on light walls. Check frames mid-clip so the head doesn't hide it.
MEMES = []    # a funny clip from YOUR OWN footage that pops up on a word: ("meme.mp4", start, end, "caption on the card")
# -----------------------------------------------------------------------------
r = Reel(D)
r.video("take.mp4", 0, D, 1); r.video("me.webm", 0, D, 4, occ=True)
r.h.append(f'<audio id="vo" class="clip" src="assets/take.m4a" data-start="0" data-duration="{D:.3f}" data-track-index="0"></audio>')
for t, a, b in (LINES or chunks(W, end=D)): r.line(t, a, b)
for x in BEHIND: r.behind(x[0], x[1], x[2], x[3], *x[4:5])
for t, a, b in TITLE: r.title(t, a, b)
for f, a, b, cap in MEMES:
    i = r.el(f'<div style="background:#fff;border-radius:20px;overflow:hidden;box-shadow:0 18px 50px rgba(0,0,0,.45);width:760px;height:862px"><div style="font-family:SFx;font-weight:600;font-size:46px;letter-spacing:-.02em;line-height:102px;color:#111;text-align:center">{cap}</div></div>', a, b, 6, "left:160px;top:262px", "", True)
    r.js.append(f'tl.fromTo("#{i}i",{{scale:.5,y:120}},{{scale:1,y:0,duration:.2,ease:"back.out(1.6)"}},{a});')
    v = r.video(f, a, b, 7, occ=True)
    r.h[-1] = r.h[-1].replace('class="vw" style="', 'class="vw" style="left:160px;top:364px;width:760px;height:760px;border-radius:0 0 20px 20px;overflow:hidden;').replace('class="clip vid"', 'class="clip vid" style="width:760px;height:760px"')
    r.js.append(f'tl.fromTo("#{v}w",{{scale:.5,y:120,transformOrigin:"50% 43%"}},{{scale:1,y:0,duration:.2,ease:"back.out(1.6)"}},{a});')
r.page()
print(f"{V}: {D:.2f}s. Now: lngvty check, then lngvty render {V}")
