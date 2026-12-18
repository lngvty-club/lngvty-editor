"""A personal look. If a project has a look.json, captions, titles, big words, color and transitions follow it. Without one, nothing changes.
  lngvty fonts [search]      list the fonts on this Mac that a look can use
Keys (leave out anything you don't want to change):
  caption   font, weight, px, y, lines (1 or 2), words, case (lower | upper | as-said), color, key_color, highlight (color of the word being said),
            box (color behind the line), box_radius, outline (px), outline_color, shadow (true/false), motion (rise | pop | none), tracking
  title     font, weight, px, y, color, box, box_radius, case, tracking, shadow
  big_word  font, weight, color, case
  cuts      seconds_per_shot, transition (cut | slide)
  grade     brightness (-0.2 to 0.2), contrast (0.8 to 1.3), saturation (0 to 1.6), warmth (-0.1 to 0.1)"""
import glob, html, json, os, re, sys
DIRS = ["~/Library/Fonts", "/Library/Fonts", "/System/Library/Fonts", "/System/Library/Fonts/Supplemental"]
KEYS = {"name": None, "caption": {"font", "weight", "px", "y", "lines", "words", "case", "color", "key_color", "highlight", "box", "box_radius", "outline", "outline_color", "shadow", "motion", "tracking"},
        "title": {"font", "weight", "px", "y", "color", "box", "box_radius", "case", "tracking", "shadow"}, "big_word": {"font", "weight", "color", "case"},
        "cuts": {"seconds_per_shot", "transition"}, "grade": {"brightness", "contrast", "saturation", "warmth"}}
def load(p="look.json"):
    if not os.path.exists(p): return {}
    try: L = json.load(open(p))
    except json.JSONDecodeError as e: raise SystemExit(f"look.json has a typo on line {e.lineno}: {e.msg}")
    for k, v in L.items():
        if k not in KEYS: raise SystemExit(f'look.json: "{k}" isn\'t a setting. Use: {", ".join(KEYS)}')
        if KEYS[k]:
            bad = set(v) - KEYS[k]
            if bad: raise SystemExit(f'look.json: {k} has no setting "{sorted(bad)[0]}". Use: {", ".join(sorted(KEYS[k]))}')
    for part in ("caption", "title", "big_word"):
        for k in ("color", "key_color", "highlight", "box", "outline_color"):
            c = L.get(part, {}).get(k)
            if c and not re.fullmatch(r"#[0-9a-fA-F]{3,8}|rgba?\([0-9., %]+\)", c): raise SystemExit(f'look.json: {part} {k} should be a color like "#5A1A2B", not "{c}"')
    return L
def part(k): return load().get(k, {})
def case(t, c): return t.upper() if c == "upper" else t.lower() if c == "lower" else t
def grade():
    """Extra color steps for ffmpeg, or "" when the look doesn't set any."""
    g = part("grade")
    if not g: return ""
    w = max(-.1, min(.1, float(g.get("warmth", 0))))
    return (f"eq=brightness={max(-.2, min(.2, float(g.get('brightness', 0))))}:contrast={max(.8, min(1.3, float(g.get('contrast', 1))))}:saturation={max(0, min(1.6, float(g.get('saturation', 1))))}"
            f",colorbalance=rm={w}:bm={-w}:rh={w / 2}:bh={-w / 2}")
# ---- fonts ----
def faces():
    from fontTools.ttLib import TTFont, TTCollection
    for d in DIRS:
        for p in sorted(glob.glob(os.path.expanduser(d) + "/*")):
            if not p.lower().endswith((".ttf", ".otf", ".ttc")) or os.path.basename(p).startswith("."): continue
            try: F = TTCollection(p, lazy=True).fonts if p.lower().endswith(".ttc") else [TTFont(p, lazy=True)]
            except Exception: continue
            for i, f in enumerate(F):
                try:
                    n = f["name"]; fam = str(n.getDebugName(16) or n.getDebugName(1)); o = f["OS/2"]
                    if fam.startswith("."): continue
                    yield fam, int(o.usWeightClass), bool(o.fsSelection & 1), int(o.usWidthClass), p, i, "fvar" in f
                except Exception: continue
def embed(name, weight, tag):
    """Copy one font into the project's assets so the video always renders the same. Returns (css family, @font-face css, file)."""
    if not name: return None
    out = f"assets/look-{tag}"
    if os.path.exists(os.path.expanduser(name)):   # a font file the person gave you
        import shutil; ext = os.path.splitext(name)[1].lower(); shutil.copy(os.path.expanduser(name), out + ext); f, var = out + ext, False
    else:
        A = [x for x in faces() if x[0].lower() == name.lower()]
        if not A: raise SystemExit(f'The font "{name}" isn\'t on this Mac. Run: lngvty fonts {name.split()[0]}   (or give the path to a font file)')
        _, w, it, _, p, i, var = min(A, key=lambda x: (x[2], abs(x[3] - 5), not x[6] and abs(x[1] - weight)))
        from fontTools.ttLib import TTFont, TTCollection
        f = out + (".otf" if p.lower().endswith(".otf") else ".ttf"); (TTCollection(p).fonts[i] if p.lower().endswith(".ttc") else TTFont(p)).save(f)
    fam = f"look-{tag}"
    return fam, f'@font-face{{font-family:"{fam}";src:url("{f}");font-weight:{"1 1000" if var else weight}}}', f
def fit(text, file, px, weight, width, tracking="0em"):
    """Biggest size up to px that keeps one line inside `width`."""
    from PIL import ImageFont
    try:
        F = ImageFont.truetype(file, 200)
        try: F.set_variation_by_axes([weight])
        except Exception: pass
        try: tr = float(str(tracking).replace("em", ""))
        except ValueError: tr = 0
        w = F.getlength(text) + max(0, len(text)) * 200 * max(tr, 0); return px if w * px / 200 <= width else int(200 * width / w)
    except OSError: return px
def said(a, b):
    """Words spoken between a and b, for highlighting the word being said."""
    p = "assets/take.words.json"
    return [w for w in json.load(open(p))["words"] if a - .04 <= w["s"] < b - .02] if os.path.exists(p) else []
FONT_CACHE = {}
def font(part_name, default_file, default_weight):
    """(css font-family or "", @font-face css, file, weight) for caption / title / big_word."""
    P = part(part_name); w = int(P.get("weight", default_weight))
    if part_name not in FONT_CACHE: FONT_CACHE[part_name] = embed(P.get("font"), w, part_name.replace("_", "-"))
    e = FONT_CACHE[part_name]
    return (f"font-family:'{e[0]}';font-weight:{w};", e[1], e[2], w) if e else ("", "", default_file, w)
def text_css(P, px, shadow_default=True):
    """Color, outline, shadow and spacing shared by captions and titles."""
    c = f"color:{P['color']};" if P.get("color") else ""
    if P.get("tracking") is not None: c += f"letter-spacing:{P['tracking']};"
    if P.get("outline"): c += f"-webkit-text-stroke:{P['outline'] * 2}px {P.get('outline_color', '#000')};paint-order:stroke fill;"
    if not P.get("shadow", shadow_default) or P.get("box"): c += "text-shadow:none;"
    return c
def box_css(P, px): return f"display:inline-block;background:{P['box']};border-radius:{P.get('box_radius', 14)}px;padding:{int(px * .16)}px {int(px * .34)}px;" if P.get("box") else ""
if __name__ == "__main__":
    q = " ".join(sys.argv[1:]).lower(); A = {}
    for fam, w, it, *_ , var in faces(): A.setdefault(fam, set()).add("any weight" if var else w)
    hit = [f for f in sorted(A) if q in f.lower()]
    for f in hit: print(f"{f}   ({', '.join(str(x) for x in sorted(A[f], key=str))})")
    print(f"\n{len(hit)} fonts" + (f' matching "{q}"' if q else ""))
