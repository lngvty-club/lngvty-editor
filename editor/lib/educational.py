"""Sit-down (educational) style: classy and authentic.
Measured from a classy reference reel:
everything is a HARD CUT. Times-style serif, white, regular weight. Layers back to front:
take.mp4 > behind (photos, citation card, one giant word) > me.webm (cutout of the speaker) > b-roll > title + captions.
Captions: lowercase, no punctuation, 2-4 words, one line. Title: two lines on the chest, only during the hook.
Photos: real ones of the speaker, square, behind the head, swapped on the exact word. Three-up strip on the hook."""
import html, os
import look
E = html.escape
def write(project, dur, title, strips, photos, cards, big, broll, captions, gap=None, tail=0, extra=(), end_title=None, me_h=960, css="", title_y=(1064, 1140), cap_y=1240, W=1080, H=1920):
    b = []; n = [0]; js = []
    # a look.json (a style built from example videos) restyles the captions, title and giant word. Without one, this is the classic look.
    home = os.path.join(os.environ.get("LNGVTY_HOME", os.path.expanduser("~/LNGVTY-Editor")), "fonts"); CP, TP, BP = look.part("caption"), look.part("title"), look.part("big_word")
    cf, cface, cfile, cw = look.font("caption", f"{home}/serif.ttf", 400); tf, tface, tfile, tw = look.font("title", f"{home}/serif.ttf", 400); bf, bface, _, _ = look.font("big_word", f"{home}/serif.ttf", 400)
    css += "\n".join(x for x in (cface, tface, bface) if x)
    if CP: cap_y = CP.get("y", cap_y)
    tpx = TP.get("px", 82)
    if TP and title[0]:
        tpx = min(look.fit(look.case(l, TP.get("case")), tfile, tpx, tw, 810 - (int(tpx * .68) if TP.get("box") else 0), TP.get("tracking", "0em")) for l in title[0])
        y0 = TP.get("y", title_y[0]); title_y = tuple(int(y0 + i * tpx * (1.5 if TP.get("box") else 1.16)) for i in range(max(len(title[0]), 2)))
    tstyle = lambda l: (f'<span style="{look.box_css(TP, tpx)}">{E(look.case(l, TP.get("case")))}</span>' if TP.get("box") else E(look.case(l, TP.get("case"))))
    tcss = f"{tf}font-size:{tpx}px;{look.text_css(TP, tpx)}" if TP else ""
    def caption(t, a0, a1):
        if not CP: return E(t), ""
        t = look.case(t, CP.get("case")); px = CP.get("px", 58); two = CP.get("lines", 1) == 2
        if not two: px = look.fit(t, cfile, px, cw, 810 - (int(px * .68) if CP.get("box") else 0), CP.get("tracking", "0em"))
        x = E(t)
        if CP.get("highlight"):
            toks = t.split(); k = f"c{len(js)}"; W_ = look.said(a0, a1); at_ = [max(a0, w["s"]) for w in W_] if len(W_) == len(toks) else [a0 + (a1 - a0) * j / len(toks) for j in range(len(toks))]
            x = " ".join(f'<span id="{k}_{j}">{E(w)}</span>' for j, w in enumerate(toks)); js.append("".join(f'tl.set("#{k}_{j}",{{color:"{CP["highlight"]}"}},{q:.3f});' + (f'tl.set("#{k}_{j}",{{color:"{CP.get("color", "#fff")}"}},{at_[j+1]:.3f});' if j + 1 < len(toks) else "") for j, q in enumerate(at_)))
        if CP.get("box"): x = f'<span style="{look.box_css(CP, px)}">{x}</span>'
        return x, f"{cf}font-size:{px}px;{look.text_css(CP, px)}" + ("white-space:normal;text-wrap:balance;line-height:1.14;" if two else "")
    def at(cls, inner, a, z, track, style="", tag="div", extra=""):
        a = (a[0], a[1] - .005)  # end just before the next frame, or ms rounding shows two captions at once for a frame
        n[0] += 1
        b.append((z, f'<{tag} id="e{n[0]}" class="clip {cls}" data-start="{a[0]:.3f}" data-duration="{a[1]-a[0]:.3f}" data-track-index="{track}" style="z-index:{z};{style}" {extra}>{inner}</{tag}>' if tag != "img"
                  else f'<img id="e{n[0]}" class="clip {cls}" src="{inner}" data-start="{a[0]:.3f}" data-duration="{a[1]-a[0]:.3f}" data-track-index="{track}" style="z-index:{z};{style}"/>'))
    for (names, a0, a1) in strips:
        for k, p in enumerate(names): at("ph", f"assets/p/{p}.jpg", (a0, a1), 2, 2 + k, f"left:{-12 + k*372}px;top:236px;width:360px;height:360px", "img")
    for p, a0, a1 in photos: at("ph", f"assets/p/{p}.jpg", (a0, a1), 2, 2, "left:240px;top:140px;width:600px;height:600px", "img")
    UL = '<svg viewBox="0 0 240 16" preserveAspectRatio="none"><path d="M3 10 C60 3 120 13 237 5" fill="none" stroke="#6d2438" stroke-width="5" stroke-linecap="round"/></svg>'
    for c in cards:  # (journal, title, authors, start, end[, word to underline, when])
        j, t, who, a0, a1 = c[:5]
        card = lambda T: f'<p class="j">{E(j)}</p><p class="t">{T}</p><p class="a">{E(who)}</p>'
        if len(c) > 5:
            at("card", card(E(t)), (a0, c[6]), 2, 2)
            at("card", card(E(t).replace(c[5], f'<span class="ul">{c[5]}{UL}</span>', 1)), (c[6], a1), 2, 2)
        else: at("card", card(E(t)), (a0, a1), 2, 2)
    if gap:  # two lines and the gap between them: (label 1, label 2, gap word, t1, t2, t3, end). No numbers, so it never invents data.
        l1, l2, g, t1, t2, t3, te = gap
        r1 = f'<text x="60" y="62">{E(l1)}</text><path d="M60 92H820"/>'
        r2 = f'<text x="60" y="172">{E(l2)}</text><path d="M60 202H540"/>'
        r3 = f'<path class="d" d="M540 92V250M820 92V250"/><path class="g" d="M540 226H820"/><text class="gw" x="680" y="292" text-anchor="middle">{E(g)}</text>'
        for body, a, z in ((r1, t1, t2), (r1 + r2, t2, t3), (r1 + r2 + r3, t3, te)): at("card gap", f'<svg viewBox="0 0 880 500">{body}</svg>', (a, z), 2, 2)
    for w, px, y, a0, a1 in big: at("big", E(look.case(w, BP.get("case"))), (a0, a1), 2, 2, f"font-size:{px}px;top:{y}px;{bf}" + (f"color:{BP['color']}" if BP.get("color") else ""), extra="data-layout-allow-occlusion")
    for f, a0, a1 in broll:
        if f.endswith(".jpg"): at("full", f"assets/{f}", (a0, a1), 4, 6, "", "img"); continue
        at("full", "", (a0, a1), 4, 6, tag="video", extra=f'src="assets/{f}" muted playsinline')
    for x in extra: at(*x)
    if end_title:
        for i, l in enumerate(end_title[0]): at("title t2" if i else "title", E(l), (end_title[1], end_title[2]), 5, 7 + i, f"top:{title_y[i]}px")
    for i, l in enumerate(title[0]): at("title", tstyle(l), (title[1], title[2]), 5, 7 + i, f"top:{title_y[i]}px;{tcss}")
    for t, a0, a1 in captions:
        x, cs = caption(t, a0, a1); at("cap", x, (a0, a1), 5, 9, f"top:{cap_y}px;{cs}")
    open(os.path.join(project, "index.html"), "w").write(f'''<!doctype html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width={W}, height={H}"/>
<script src="assets/gsap.min.js"></script><style>
@font-face{{font-family:"Ed";src:url("assets/serif.ttf")}}
*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#000}}
#root{{position:relative;width:{W}px;height:{H}px;overflow:hidden;font-family:"Ed"}} .clip{{position:absolute}}
#take,.full{{inset:0;width:{W}px;height:{H}px;object-fit:cover}} #me{{left:0;top:0;width:{W}px;height:{me_h}px;z-index:3}}
.ph{{object-fit:cover}} .cap,.title,.big{{left:0;width:{W}px;text-align:center;color:#fff;white-space:nowrap;line-height:1}}
.cap,.title{{left:130px;width:820px;text-shadow:0 1px 3px rgba(0,0,0,.6),0 2px 16px rgba(0,0,0,.55)}}
.cap{{font-size:58px}} .title{{font-size:82px;letter-spacing:-.015em}} .big{{letter-spacing:-.01em;text-shadow:0 2px 22px rgba(0,0,0,.28)}}
.card{{left:100px;top:236px;width:880px;height:500px;background:#fdfcfa;color:#111;text-align:center;padding:46px 40px}}
.card .j{{font-size:32px;color:#444}} .card .t{{font-size:66px;line-height:1.05;margin:26px 0 20px;letter-spacing:-.01em;white-space:nowrap}} .card .a{{font-size:36px}}
.ul{{position:relative;display:inline-block}} .ul svg{{position:absolute;left:0;bottom:-12px;width:100%;height:16px}}
.gap{{padding:0;top:200px}} .gap svg{{width:880px;height:500px;display:block}} .gap text{{font-size:44px;fill:#111}} .gap path{{stroke:#111;stroke-width:5;fill:none}}
.gap .d{{stroke:#999;stroke-width:2;stroke-dasharray:7 8}} .gap .g{{stroke:#6d2438;stroke-width:8}} .gap .gw{{fill:#6d2438;font-size:56px;font-style:italic}}
{css}</style></head><body><div id="root" data-composition-id="main" data-start="0" data-duration="{dur+tail:.3f}" data-width="{W}" data-height="{H}" data-fps="30">
<video id="take" class="clip" src="assets/take.mp4" data-start="0" data-duration="{dur:.3f}" data-track-index="0" data-has-audio="true" playsinline></video>
<video id="me" class="clip" src="assets/me.webm" data-start="0" data-duration="{dur:.3f}" data-track-index="1" data-layout-allow-occlusion muted playsinline></video>
{chr(10).join(x for _, x in sorted(b, key=lambda q: q[0]))}
</div><script>window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});window.__timelines["main"]=tl;{"".join(js)}tl.seek(0);</script></body></html>''')
