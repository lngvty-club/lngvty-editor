"""Fun styles (walk and talk, clip montage, screen demo, mini documentary): white SF captions with New York italic key words, one big Playfair word behind the person (cream, or wine on light walls), cutouts, one animation at a time. No pink.
Build a list of parts, then page(). Times in seconds. Text stays inside x 65-1011, y 269-1248."""
import html, json, os
import look
CREAM, WINE = "#F6EFE2", "#5A1A2B"  # the LNGVTY palette: white, cream and deep wine (classy, no pink)
PINK, HOT, PLUM, BUTTER = CREAM, WINE, WINE, CREAM
E = html.escape
class Reel:
    def __init__(s, dur): s.dur, s.h, s.js, s.n, s.tr = dur, [], [], 0, 1
    def id(s): s.n += 1; return f"k{s.n}"
    def el(s, inner, a, b, z, css="", cls="", occ=False, rootless=False):
        i = s.id(); s.tr += 1
        s.h.append(f'<div id="{i}" class="clip {cls}" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="{s.tr}" style="z-index:{z};{css}" {"data-layout-allow-occlusion" if occ else ""}><div id="{i}i" class="in">{inner}</div></div>')
        return i
    def video(s, src, a, b, z, at=0, audio=False, slide=None, occ=False):
        i = s.id(); s.tr += 1
        s.h.append(f'<div id="{i}w" class="vw" style="z-index:{z}"><video id="{i}" class="clip vid" src="assets/{src}" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-media-start="{at:.3f}" data-track-index="{s.tr}" {"data-has-audio=true" if audio else "muted"} playsinline {"data-layout-allow-occlusion" if occ else ""}></video></div>')
        if slide: s.js.append(f'tl.fromTo("#{i}w",{{x:{slide}}},{{x:0,duration:.24,ease:"power3.out"}},{a:.3f});')
        return i
    def pop(s, i, a, rot=0, frm=.6): s.js.append(f'tl.fromTo("#{i}i",{{scale:{frm},rotation:{rot*2.2}}},{{scale:1,rotation:{rot},duration:.2,ease:"back.out(2.2)"}},{a:.3f});')
    def word(s, t, x, y, px, a, b, look="pink", rot=0, z=9, occ=False):
        i = s.el(E(t), a, b, z, f"left:{x}px;top:{y}px;font-size:{px}px", "w " + look, occ); s.pop(i, a, rot); return i
    def giant(s, t, y, px, a, b, color=PINK, z=3, dx=0):
        i = s.el(E(t), a, b, z, f"left:0;top:{y}px;width:1080px;text-align:center;font-size:{px}px;color:{color}", "giant", True)
        s.js.append(f'tl.fromTo("#{i}i",{{y:{int(px*.9)},scaleY:.7}},{{y:0,scaleY:1,duration:.3,ease:"back.out(1.5)"}},{a:.3f});'); return i
    def doodle(s, d, box, a, b, z=8, color="#fff", w=8, dur=.35):
        x, y, W, H = box; i = s.el(f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(f'<path d="{p}" pathLength="1"/>' for p in d) + "</svg>", a, b, z, f"left:{x}px;top:{y}px;width:{W}px;height:{H}px;color:{color}", "dd", True)
        s.js.append(f'tl.fromTo("#{i} path",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:{dur},stagger:.06,ease:"power2.out"}},{a:.3f});'); s.h[-1] = s.h[-1].replace("<svg ", f'<svg stroke-width="{w}" '); return i
    def bg(s, color, a, b, z): return s.el("", a, b, z, f"inset:0;background:{color}")
    def marquee(s, t, a, b, z, rows=7, px=190, colors=("#fff", HOT)):
        for r in range(rows):
            ital = r % 2; i = s.el(E((t + " ") * 4), a, b, z, f"left:-500px;top:{60 + r*int(px*1.35)}px;font-size:{px}px;color:{colors[r%len(colors)]}", "w plain " + ("serif" if ital else ""), True)
            s.js.append(f'tl.fromTo("#{i}i",{{x:{-400 if r%2 else 0}}},{{x:{0 if r%2 else -400},duration:{b-a:.3f},ease:"none"}},{a:.3f});')
    def img(s, src, x, y, w, a, b, z=6, rot=0, cls="", occ=True):
        i = s.el(f'<img src="assets/{src}" style="width:{w}px;display:block"/>', a, b, z, f"left:{x}px;top:{y}px;width:{w}px", cls, occ); s.pop(i, a, rot, .4); return i
    def page(s, path="index.html"):
        open(path, "w").write(f'''<!doctype html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/><script src="assets/gsap.min.js"></script><style>
@font-face{{font-family:"SFx";src:url("assets/SFNS.ttf");font-weight:1 1000}} @font-face{{font-family:"NYi";src:url("assets/NewYorkItalic.ttf");font-weight:400 1000;font-style:italic}} @font-face{{font-family:"PF";src:url("assets/PlayfairDisplay.ttf");font-weight:400 900}} @font-face{{font-family:"TX";src:url("assets/serif.ttf")}} @font-face{{font-family:"TX";src:url("assets/serif-i.ttf");font-style:italic}}
*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:1080px;height:1920px;overflow:hidden;background:#000}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden}} .clip{{position:absolute}} .vw{{position:absolute;inset:0;width:1080px;height:1920px}} .vid{{inset:0;width:1080px;height:1920px;object-fit:cover}}
.w,.giant{{white-space:nowrap;line-height:1;font-family:SFx;font-weight:600;letter-spacing:-.03em}} .w .in{{text-shadow:0 2px 4px rgba(0,0,0,.35),0 3px 22px rgba(0,0,0,.4)}} .plain .in{{text-shadow:none}}
.pink{{color:{PINK}}} .white,.heavy{{color:#fff}} .heavy{{font-weight:800}} .serif{{font-family:NYi;font-style:italic;font-weight:500;letter-spacing:-.02em}} .sw{{color:#fff}} .plum{{color:{PLUM}}} .plum .in{{text-shadow:none}}
.giant{{font-family:PF;font-weight:800;font-variant-numeric:lining-nums;letter-spacing:0}} .ln{{font-family:TX;font-weight:400;letter-spacing:-.01em}} .dd svg{{fill:none;stroke:currentColor;stroke-linecap:round;stroke-linejoin:round;overflow:visible;filter:drop-shadow(0 2px 6px rgba(0,0,0,.25))}} .dd path{{stroke-dasharray:1}}
.print{{background:#fff;padding:14px 14px 46px;box-shadow:0 10px 30px rgba(75,21,40,.28)}}
</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{s.dur:.3f}" data-width="1080" data-height="1920" data-fps="30">
{chr(10).join(s.h)}
</div><script>window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});window.__timelines["main"]=tl;
{chr(10).join(s.js)}
tl.set({{}},{{}},{s.dur:.3f});tl.seek(0);</script></body></html>''')

# TIDY RULE (scattered layouts look messy): one caption line, always centred at CAP_Y,
# at most one giant word behind the speaker, one animation at a time. No scattered words.
# If the project has a look.json (a style built from example videos), captions, titles and big words follow it.
CAP_Y = 1150
FONTS = os.path.join(os.environ.get("LNGVTY_HOME", os.path.expanduser("~/LNGVTY-Editor")), "fonts")
CSS = []
def line(s, parts, a, b, color=None, y=None, px=None):
    """parts: 'plain words *key words*'. Key words are italic (or the look's key color). Never repeat the giant word in the line: it finishes the sentence.
    y and px given here win over the look (the screen demo needs its captions under the panel)."""
    C = look.part("caption"); fam, face, file, wt = look.font("caption", f"{FONTS}/serif.ttf", 400)
    if face and face not in CSS: CSS.append(face)
    px = px or C.get("px", 74); y = y or C.get("y", CAP_Y); two = C.get("lines", 1) == 2
    parts = look.case(parts, C.get("case")); color = color or None
    if C and not two: px = look.fit(parts.replace("*", ""), file, px, wt, 946 - (int(px * .68) if C.get("box") else 0), C.get("tracking", "0em"))
    P = {**C, **({"color": color} if color else {})}; hl = C.get("highlight") if not color else None
    ks = f"color:{C['key_color']};" + ("font-style:normal" if C.get("font") else "") if C.get("key_color") else ""
    plain = parts.replace("*", "").split(); W = look.said(a, b) if hl else []; k = 0; out = ""
    for q, p in enumerate(parts.split("*")):
        if hl:
            bits = []
            for tok in p.split(): bits.append(f'<span class="hw" data-k="{k}">{E(tok)}</span>'); k += 1
            txt = (" " if p[:1] == " " else "") + " ".join(bits) + (" " if p[-1:] == " " and bits else "")
        else: txt = E(p)
        out += f'<span class="key" style="{ks}">{txt}</span>' if q % 2 else txt
    wrap = "white-space:normal;text-wrap:balance;line-height:1.14;" if two else ""
    inner = f'<span style="{look.box_css(C, px)}">{out}</span>' if C.get("box") else out
    i = s.el(inner, a, b, 9, f"left:65px;width:946px;text-align:center;top:{y}px;font-size:{px}px;{'color:'+color if color else ''}", "w white ln" + (" flat" if color else ""))
    if C: s.h[-1] = s.h[-1].replace('class="in"', f'class="in" style="{fam}{look.text_css(P, px)}{wrap}"', 1)
    m = C.get("motion", "rise")
    if m == "rise": s.js.append(f'tl.fromTo("#{i}i",{{y:16,scale:.96}},{{y:0,scale:1,duration:.14,ease:"power2.out"}},{a:.3f});')
    elif m == "pop": s.js.append(f'tl.fromTo("#{i}i",{{scale:.7}},{{scale:1,duration:.16,ease:"back.out(2)"}},{a:.3f});')
    if hl and k:
        at = [max(a, w["s"]) for w in W] if len(W) == k else [a + (b - a) * j / k for j in range(k)]
        base = C.get("color", "#fff")
        for j, t0 in enumerate(at):
            s.js.append(f'tl.set(\'#{i} [data-k="{j}"]\',{{color:"{hl}"}},{t0:.3f});')
            if j + 1 < k: s.js.append(f'tl.set(\'#{i} [data-k="{j}"]\',{{color:"{base}"}},{at[j + 1]:.3f});')
    return i
Reel.line = line
def title(s, lines, a, b, z=901):
    """The hook title: one or more lines that stay up together. Looks set its font, size, color, box and height on screen."""
    P = {"px": 82, "y": 420, "color": "#fff", **look.part("title")}; fam, face, file, wt = look.font("title", f"{FONTS}/PlayfairDisplay.ttf", 700)
    if face and face not in CSS: CSS.append(face)
    fam = fam or f"font-family:PF;font-weight:{wt};"; L = [look.case(x, P.get("case")) for x in ([lines] if isinstance(lines, str) else lines)]
    px = min(look.fit(x, file, P["px"], wt, 900 - (int(P["px"] * .68) if P.get("box") else 0), P.get("tracking", "0em")) for x in L)
    gap = int(px * .12) if P.get("box") else 0
    body = "".join(f'<div style="line-height:1.16;margin-bottom:{gap}px"><span style="{look.box_css(P, px)}">{E(x)}</span></div>' for x in L)
    i = s.el(body, a, b, z, f"left:65px;width:946px;text-align:center;top:{P['y']}px;font-size:{px}px", "w white")
    s.h[-1] = s.h[-1].replace('class="in"', f'class="in" style="{fam}{look.text_css(P, px)}"', 1); return i
Reel.title = title
_page = Reel.page
def page(s, path="index.html"):
    _page(s, path); t = open(path).read()
    t = t.replace("</style>", f".key{{font-style:italic}} .flat .in{{text-shadow:none}} .flat .key{{color:{HOT}}}\n{chr(10).join(CSS)}\n</style>", 1); open(path, "w").write(t)
Reel.page = page

def behind(s, t, base, a, b, color=None, z=3, w=930, dx=0):
    """Big serif word behind the speaker, fitted to w px wide, sitting on baseline `base`. It finishes the sentence in the caption."""
    from PIL import ImageFont
    P = look.part("big_word"); fam, face, file, wt = look.font("big_word", f"{FONTS}/PlayfairDisplay.ttf", 800)
    if face and face not in CSS: CSS.append(face)
    t = look.case(t, P.get("case")); color = color or P.get("color") or CREAM; f = ImageFont.truetype(file, 200)
    try: f.set_variation_by_axes([wt])
    except Exception: pass
    px = min(400, int(200 * w / f.getlength(t, features=["lnum"] if any(c.isdigit() for c in t) and __import__('PIL.features').features.check('raqm') else None)))
    # where the baseline falls in a line box of height 1: the font's own ascent and descent
    asc, desc = f.getmetrics(); up = .9155 if not fam else .5 + (asc - desc) / 400
    i = s.el(E(t), a, b, z, f"left:{dx}px;top:{int(base - up * px)}px;width:1080px;text-align:center;font-size:{px}px;color:{color};{fam}", "giant", True)
    s.js.append(f'tl.fromTo("#{i}i",{{y:{int(px*.55)},opacity:0}},{{y:0,opacity:1,duration:.26,ease:"back.out(1.3)"}},{a:.3f});'); return i
Reel.behind = behind
