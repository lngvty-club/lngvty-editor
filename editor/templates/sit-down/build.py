"""SIT-DOWN (classy) step 2 of 2: words, photos and timing.   lngvty py build.py A   ->  lngvty check  ->  lngvty render A
Times come from the transcript of the CUT take (assets/take.words.txt). T(W, i) is when word i starts.
Example: a photo of the plan on the word "plan":  ("plan", T(W, find(W, "plan")), T(W, find(W, "plan")) + 1.0)"""
import sys
from educational import write
from words import load, dur, chunks, find, T, fr
V = sys.argv[1] if len(sys.argv) > 1 else "A"
W = load("assets/take.words.json"); D = dur("assets/take.mp4")

# ---- CHANGE THESE ----------------------------------------------------------
# Two-line title on the chest during the hook (about 3.5s). Sentence case. It states the takeaway, it is not a transcript of what is said.
TITLE = {"A": ["Write the takeaway", "in two lines"], "B": ["A second hook", "in two lines"], "C": ["A third hook", "in two lines"]}[V]
HOOK_END = min(3.5, D)
STRIPS = []   # three square photos behind the head on the hook: (["p1", "p2", "p3"], start, end)  files: assets/p/p1.jpg ...
PHOTOS = []   # one 600px square photo behind the head on the exact word, about 1s: ("name", start, end)
CARDS = []    # study card, real paper details only: ("Journal (year)", "Paper title", "Authors, University", start, end)
BIG = []      # ONE giant word behind the speaker near the end, about 1s: ("WORD", 140, 376, start, end). Its caption is hidden while it's up.
BROLL = []    # one or two full-screen real clips with captions still running: ("clip.mp4", start, end)  file in assets/
CAPS = []     # your captions: (text, start, end). Leave empty for automatic captions, then fix them by hand.
# -----------------------------------------------------------------------------

caps = CAPS or chunks(W, 4, end=D)
for _, _, _, a, b in BIG:   # caption off while the big word is up
    caps = [(t, s, (a if s < a < e else e)) for t, s, e in caps if not (a <= s < b)]
write(".", D, (TITLE, 0, HOOK_END), STRIPS, PHOTOS, CARDS, BIG, BROLL, caps, me_h=960)
print(f"{V}: {D:.2f}s, {len(caps)} captions. Now: lngvty check, then lngvty render {V}")
