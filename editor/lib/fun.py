"""Fun styles (walk and talk, clip montage, screen demo, mini documentary): white SF captions with New York italic key words, one big Playfair word behind the person (cream, or wine on light walls), cutouts, one animation at a time. No pink.
Build a list of parts, then page(). Times in seconds. Text stays inside x 65-1011, y 269-1248."""
import html, json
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
CAP_Y = 1150
def line(s, parts, a, b, color=None, y=CAP_Y, px=74):
    """parts: 'plain words *key words*'. Key words are white New York italic, the rest white SF. Pink is only for the giant word. Never repeat the giant word in the line: it finishes the sentence."""
    out = "".join(f'<span class="key">{E(p)}</span>' if k % 2 else E(p) for k, p in enumerate(parts.split("*")))
    i = s.el(out, a, b, 9, f"left:65px;width:946px;text-align:center;top:{y}px;font-size:{px}px;{'color:'+color if color else ''}", "w white ln" + (" flat" if color else ""))
    s.js.append(f'tl.fromTo("#{i}i",{{y:16,scale:.96}},{{y:0,scale:1,duration:.14,ease:"power2.out"}},{a:.3f});'); return i
Reel.line = line
_page = Reel.page
def page(s, path="index.html"):
    _page(s, path); t = open(path).read()
    t = t.replace("</style>", f".key{{font-style:italic}} .flat .in{{text-shadow:none}} .flat .key{{color:{HOT}}}\n</style>", 1); open(path, "w").write(t)
Reel.page = page

def behind(s, t, base, a, b, color=CREAM, z=3, w=930, dx=0):
    """Big serif word behind the speaker, fitted to w px wide, sitting on baseline `base`. It finishes the sentence in the caption."""
    from PIL import ImageFont; import os
    f=ImageFont.truetype(os.path.join(os.environ.get("LNGVTY_HOME", os.path.expanduser("~/LNGVTY-Editor")), "fonts", "PlayfairDisplay.ttf"),200); f.set_variation_by_axes([800])
    px=min(400,int(200*w/f.getlength(t,features=["lnum"] if any(c.isdigit() for c in t) and __import__('PIL.features').features.check('raqm') else None))); i=s.el(E(t),a,b,z,f"left:{dx}px;top:{int(base-.9155*px)}px;width:1080px;text-align:center;font-size:{px}px;color:{color}","giant",True)
    s.js.append(f'tl.fromTo("#{i}i",{{y:{int(px*.55)},opacity:0}},{{y:0,opacity:1,duration:.26,ease:"back.out(1.3)"}},{a:.3f});'); return i
Reel.behind = behind
