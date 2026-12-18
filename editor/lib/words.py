"""Helpers for timing text to what the speaker says. Load the transcript made by `lngvty transcribe`.
  W = load("assets/take.words.json");  T(W, i) = start of word i (snapped to a frame);  find(W, "plan") = index of first "plan"
  chunks(W) = automatic captions: lowercase, no punctuation, 2-4 words, breaks at pauses. Use as a first draft, then fix by hand."""
import json, re, subprocess as sp
import look
fr = lambda t: round(t * 30) / 30
def load(p): return json.load(open(p))["words"]
def dur(p): return float(sp.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p], capture_output=True, text=True, check=True).stdout)
def clean(t): return re.sub(r"[^\w\s'’%$-]", "", t).lower().strip()
def T(W, i, off=0): return fr(max(0, W[i]["s"] + off))
def find(W, word, nth=1, after=0):
    k = 0
    for i, w in enumerate(W):
        if i >= after and clean(w["w"]) == clean(word):
            k += 1
            if k == nth: return i
    raise SystemExit(f'"{word}" (#{nth}) is not in the transcript')
def chunks(W, n=None, start=0, end=None, gap=.35, hold=None):
    """Group words into caption lines: a new line after `n` words, after a pause, or once a line of 2+ words has been up `hold` seconds.
    The last line stays up to `end` (the end of the video)."""
    C = look.part("caption"); n = C.get("words") or n or 4; hold = hold or (.9 if n <= 4 else n * .3)
    say = (lambda t: t.strip()) if C.get("case") == "as-said" else clean
    out, cur = [], []
    for w in W:
        if w["s"] < start or (end is not None and w["s"] >= end - .05): continue   # a word at the very last instant was cut off
        if cur and (len(cur) >= n or w["s"] - cur[-1]["e"] > gap or (len(cur) >= 2 and w["s"] - cur[0]["s"] >= hold)): out.append(cur); cur = []
        cur.append(w)
    if cur: out.append(cur)
    while end is not None and len(out) > 1 and end - out[-1][0]["s"] < .3: t = out.pop(); out[-1] += t   # a word cut off at the very end joins the line before it
    caps = []
    for k, c in enumerate(out):
        a = fr(c[0]["s"]); b = fr(out[k + 1][0]["s"]) if k + 1 < len(out) else (end if end is not None else fr(c[-1]["e"] + .3))
        if end is not None: b = min(b, end)
        if b - a > 2.2 and k + 1 < len(out): b = fr(c[-1]["e"] + .25)   # don't leave a caption up through a long pause
        caps.append((say(" ".join(x["w"] for x in c)), a, b))
    return caps
