"""Study example videos (usually phone screen recordings) so Claude can learn their STYLE. Everything stays on this Mac.
  lngvty study <style name> <video> [more videos] [--from sec] [--to sec]
For each video it writes to ~/LNGVTY-Editor/my-styles/<style name>/inspo/<n>/ :
  hook.jpg      the first 3 seconds, 5 frames a second
  sheet-*.jpg   the whole video, 2 frames a second, with the time on every frame
  shot-*.jpg    one large frame from the middle of up to 8 shots (to read fonts, colors and placement)
  report.json   length, visual changes (cuts, plus photos or cards popping in), time between them, talking speed, brightness, color
and one SUMMARY.md for all of them. --from / --to skip the fiddling at the start and end of a screen recording."""
import json, os, re, shutil, statistics as st, subprocess as sp, sys, tempfile
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
a = sys.argv[1:]
def opt(k):
    if k not in a: return None
    i = a.index(k); v = float(a[i + 1]); del a[i:i + 2]; return v
T0, T1 = opt("--from") or 0.0, opt("--to")
if len(a) < 2: raise SystemExit("usage: lngvty study <style name> <video> [more videos] [--from sec] [--to sec]")
name, vids = a[0], a[1:]
if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", name): raise SystemExit("Use a simple style name: letters, numbers and dashes, like soft-luxury")
for v in vids:
    if not os.path.isfile(v): raise SystemExit(f"Can't find {v}")
H = os.environ["LNGVTY_HOME"]; ROOT = os.path.join(H, "my-styles", name, "inspo"); os.makedirs(ROOT, exist_ok=True)
font = ImageFont.truetype(os.path.join(H, "fonts", "SFNS.ttf"), 26)

def probe(v):
    j = json.loads(sp.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type", "-of", "json", v], capture_output=True, text=True, check=True).stdout)
    return float(j["format"]["duration"]), any(s.get("codec_type") == "audio" for s in j["streams"])
def grab(v, a0, a1, fps, w, d, tag):
    sp.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{a0:.3f}", "-t", f"{a1 - a0:.3f}", "-i", v, "-an", "-vf", f"fps={fps},scale={w}:-2", "-q:v", "3", f"{d}/{tag}%04d.jpg"], check=True)
    return [(a0 + i / fps, f"{d}/{f}") for i, f in enumerate(sorted(x for x in os.listdir(d) if x.startswith(tag)))]
def sheet(fr, out, cols):
    ims = [(t, Image.open(p).convert("RGB")) for t, p in fr]; w, h = ims[0][1].size; rows = -(-len(ims) // cols)
    S = Image.new("RGB", (cols * (w + 8), rows * (h + 40)), "white"); dr = ImageDraw.Draw(S)
    for i, (t, im) in enumerate(ims):
        x, y = (i % cols) * (w + 8), (i // cols) * (h + 40); dr.text((x + 6, y + 4), f"{t:.1f}s", fill="black", font=font); S.paste(im, (x, y + 36))
    S.save(out, quality=85)
def cuts(fr):
    """Hard cuts, from 10 small frames a second. Looks at the middle of the frame, so the app's buttons around a screen recording don't count."""
    G = []
    for t, p in fr:
        im = cv2.imread(p); h, w = im.shape[:2]; G.append((t, cv2.cvtColor(im[int(h * .12):int(h * .78), int(w * .06):int(w * .84)], cv2.COLOR_BGR2HSV)))
    D = []
    for (_, p), (t, q) in zip(G, G[1:]):
        hp, hq = (cv2.normalize(cv2.calcHist([x], [0, 1, 2], None, [12, 6, 6], [0, 180, 0, 256, 0, 256]), None, 1, 0, cv2.NORM_L1) for x in (p, q))
        D.append((t, .5 * float(np.abs(hp - hq).sum()), float(np.abs(p[..., 2].astype(int) - q[..., 2]).mean()) / 255))
    out = []
    for i, (t, hd, px) in enumerate(D):
        near = [x[1] + 2 * x[2] for j, x in enumerate(D) if j != i and abs(j - i) <= 4]; s = hd + 2 * px
        if s > .42 and s > 2.2 * (st.median(near) if near else 0) and (not out or t - out[-1] > .25): out.append(round(t, 2))
    return out

done = []
first = max([int(d) for d in os.listdir(ROOT) if d.isdigit()] or [0])
for n, v in enumerate(vids, first + 1):
    L, aud = probe(v); e = min(T1 or L, L)
    if e - T0 < 1: raise SystemExit(f"{os.path.basename(v)} is only {L:.1f}s long. Check --from and --to.")
    if e - T0 > 120: print(f"{os.path.basename(v)} is long, studying the first two minutes"); e = T0 + 120
    out = os.path.join(ROOT, str(n)); os.makedirs(out); tmp = tempfile.mkdtemp()
    try:
        C = cuts(grab(v, T0, e, 10, 200, tmp, "c"))
        grab2 = grab(v, T0, e, 2, 250, tmp, "s")
        for k in range(0, len(grab2), 24): sheet(grab2[k:k + 24], f"{out}/sheet-{k // 24 + 1}.jpg", 8)
        sheet(grab(v, T0, min(T0 + 3, e), 5, 250, tmp, "h"), f"{out}/hook.jpg", 8)
        B = [T0] + C + [e]; shots = [(x, y) for x, y in zip(B, B[1:]) if y - x > .2]
        if len(shots) < 4: step = (e - T0) / 6; mids = [T0 + step * (i + .5) for i in range(6)]
        else: pick = shots if len(shots) <= 8 else [shots[round(i * (len(shots) - 1) / 7)] for i in range(8)]; mids = [(x + y) / 2 for x, y in pick]
        for i, t in enumerate(mids, 1): sp.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", v, "-frames:v", "1", "-vf", "scale=720:-2", "-q:v", "3", f"{out}/shot-{i}_{t:.1f}s.jpg"], check=True)
        px = np.concatenate([cv2.imread(p)[40:-100, 12:-40].reshape(-1, 3)[::37] for _, p in grab2]).astype(float); hsv = cv2.cvtColor(px.astype("uint8")[None], cv2.COLOR_BGR2HSV)[0]
        words, rate = [], 0
        if aud:
            wav = f"{tmp}/a.wav"; sp.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{T0:.3f}", "-t", f"{e - T0:.3f}", "-i", v, "-vn", "-ac", "1", "-ar", "16000", wav], check=True)
            r = sp.run([sys.executable, os.path.join(H, "lib/transcribe.py"), wav], capture_output=True, text=True)
            if r.returncode == 0: words = [{**w, "s": round(w["s"] + T0, 2), "e": round(w["e"] + T0, 2)} for w in json.load(open(f"{tmp}/a.words.json"))["words"]]
            rate = len(words) / (e - T0)
            if words: json.dump(words, open(f"{out}/words.json", "w"))
        ln = [y - x for x, y in shots]
        R = {"file": os.path.basename(v), "studied_from": T0, "studied_to": round(e, 2), "seconds": round(e - T0, 1), "visual_changes_at": C, "typical_seconds_between_changes": round(st.median(ln), 2),
             "shortest": round(min(ln), 2), "longest": round(max(ln), 2), "changes_in_first_3s": sum(c <= T0 + 3 for c in C), "words_per_second": round(rate, 2), "audio": aud,
             "brightness_0_100": round(float(hsv[:, 2].mean()) / 2.55), "color_strength_0_100": round(float(hsv[:, 1].mean()) / 2.55), "warmth": round(float((px[:, 2] - px[:, 0]).mean()))}
        json.dump(R, open(f"{out}/report.json", "w"), indent=1); done.append(R)
        print(f"{n}. {R['file']}: {R['seconds']}s, something changes about every {R['typical_seconds_between_changes']}s ({R['changes_in_first_3s']} in the first 3s), {R['words_per_second']} words a second -> {out}")
    finally: shutil.rmtree(tmp, ignore_errors=True)
A = [(int(d), json.load(open(f"{ROOT}/{d}/report.json"))) for d in sorted((x for x in os.listdir(ROOT) if x.isdigit()), key=int)]
with open(os.path.join(ROOT, "SUMMARY.md"), "w") as f:
    f.write(f"# Example videos for {name}\n\n| # | Length | Visual changes | Typical gap | In first 3s | Words a second | Brightness | Color strength | Warmth |\n|---|---|---|---|---|---|---|---|---|\n")
    for i, r in A: f.write(f"| {i} | {r['seconds']}s | {len(r['visual_changes_at'])} | {r['typical_seconds_between_changes']}s | {r['changes_in_first_3s']} | {r['words_per_second']} | {r['brightness_0_100']} | {r['color_strength_0_100']} | {r['warmth']:+d} |\n")
    f.write("\nBrightness and color strength run 0 to 100. Warmth above 0 leans golden, below 0 leans blue. A visual change is a cut, or a photo or card popping in. Counts are a close guess and can miss small ones: check them against the sheets.\nWords a second counts song lyrics too, so look and listen before calling it talking.\n")
print(f"\nNow LOOK at the pictures (hook.jpg, sheet-*.jpg, shot-*.jpg) in {ROOT}")
