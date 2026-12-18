# EXAMPLE ONLY: the real build script behind one of the LNGVTY sample videos, screen demo sample (Dec 14 2026): the screen in it is a stand-in, use a real recording.
# Read it to see how the advanced moves were done. It will not run as-is (the footage isn't included).
# Start new videos from `lngvty new <style> <name>` instead.

import os, sys; from fun import *   # run with: lngvty py <script>
D=11.95; S=3.36; EDGE=860; DY=410; r=Reel(D)          # S = cut to the split screen
r.h.append(f'<audio id="vo" class="clip" src="assets/take.m4a" data-start="0" data-duration="{D:.3f}" data-track-index="0"></audio>')
# 1. full screen: the speaker, big word behind
r.video("take.mp4",0,S,1); r.video("me.webm",0,S,4,occ=True); r.behind("CLAUDE",418,.5,1.86,z=3,w=790)
r.line("next up is",0,.5); r.line("my *personal favorite*",.94,1.86); r.line("that’s where my",1.86,2.4); r.line("entire *business* lives",2.4,S)
# 2. split: the screen on a cream panel, the head overlaps the edge
def low(i): r.h[-1]=r.h[-1].replace('class="vw" style="',f'class="vw" style="transform:translateY({DY}px);')
v=r.video("take.mp4",S,D,1,at=S); low(v)
r.el("",S,D,2,f"left:0;top:0;width:1080px;height:{EDGE}px;background:{CREAM}","",True)
v=r.video("me.webm",S,D,5,at=S,occ=True); low(v)
r.h[-1]=r.h[-1].replace('class="vw" style="','class="vw" style="clip-path:inset(0 0 0 0);')
def ln(*a): r.line(*a,color=WINE,y=700,px=70); r.h[-1]=r.h[-1].replace("z-index:9","z-index:8")
ln("this is where i have",S,4.5); ln("*complicated* long-term tasks",4.5,6.42); ln("that need to be *automated*",6.42,7.62)
ln("think of your agents",7.62,9.0); ln("like your *CMO*",9.0,9.9); ln("your *CFO*",9.9,10.45); ln("that know your business",10.45,11.2); ln("*inside and out*",11.2,D)
# 3. the screen. SWAP POINT: replace `win` with r.video("screen.mp4",...) cropped to 946x410 once there is a real recording
PROMPT="Plan next week’s content and check it against my budget."
win='<div style="width:946px;height:410px;border-radius:26px;background:#fff;box-shadow:0 14px 44px rgba(90,26,43,.16);overflow:hidden;font-family:SFx;color:#2a2022">'
i=r.el(win+f'<div style="padding:34px 40px"><div style="font-size:30px;font-weight:600;color:#8b7f7c">New task</div><div id="pt" style="font-size:52px;font-weight:500;line-height:1.28;letter-spacing:-.02em;margin-top:20px;height:210px"></div></div><div id="go" style="position:absolute;right:32px;bottom:30px;width:78px;height:78px;border-radius:39px;background:{WINE}"><svg viewBox="0 0 24 24" width="78" height="78" style="fill:none;stroke:#fff;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;padding:20px"><path d="M12 19V5M5 12l7-7 7 7"/></svg></div></div>',S,8.1,6,"left:67px;top:262px;width:946px;height:410px","",True)
r.js.append(f'tl.fromTo("#{i}i",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.26,ease:"power3.out"}},{S});')
r.js.append('const P='+json.dumps(PROMPT)+',pt=document.getElementById("pt"),ty={n:0};const show=()=>{pt.textContent=P.slice(0,Math.round(ty.n))+(ty.n<P.length?"|":"")};show();'+f'tl.to(ty,{{n:P.length,duration:3.1,ease:"none",onUpdate:show}},{S+.35});tl.fromTo("#go",{{scale:1}},{{scale:.82,duration:.1,yoyo:true,repeat:1}},7.1);')
def row(k,name,task,at,y):
    j=r.el(f'<div style="display:flex;align-items:center;gap:28px;width:946px;height:192px;border-radius:26px;background:#fff;box-shadow:0 14px 44px rgba(90,26,43,.16);padding:0 36px;font-family:SFx;color:#2a2022"><div style="width:124px;height:124px;border-radius:62px;background:{WINE};color:{CREAM};font-family:PF;font-weight:700;font-size:38px;display:grid;place-items:center;flex:none">{name}</div><div style="flex:1;font-size:46px;font-weight:600;letter-spacing:-.02em;line-height:1.15">{task}</div><div id="ck{k}" style="width:74px;height:74px;border-radius:37px;background:#2E7D55;flex:none"><svg viewBox="0 0 24 24" width="74" height="74" style="fill:none;stroke:#fff;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;padding:17px"><path d="M4 12.5l5.5 5.5L20 7"/></svg></div></div>',at,D,6,f"left:67px;top:{y}px;width:946px;height:192px","",True)
    r.js.append(f'tl.fromTo("#{j}i",{{y:50,opacity:0}},{{y:0,opacity:1,duration:.24,ease:"back.out(1.3)"}},{at});tl.fromTo("#ck{k}",{{scale:0}},{{scale:1,duration:.22,ease:"back.out(1.8)"}},{11.2+k*.2});')
row(0,"CMO","Content for next week",9.0,262); row(1,"CFO","Checks it against budget",9.9,478)
r.page()
