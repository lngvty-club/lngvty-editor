# EXAMPLE ONLY: the real build script behind one of the LNGVTY sample videos, walk and talk sample v2 (Dec 14 2026): meme from the speaker's own clip, passport sticker.
# Read it to see how the advanced moves were done. It will not run as-is (the footage isn't included).
# Start new videos from `lngvty new <style> <name>` instead.

import os, sys; from fun import *   # run with: lngvty py <script>
D=6.5; r=Reel(D)
r.video("take.mp4",0,D,1); r.video("me.webm",0,1.04,4,occ=True)
r.h.append(f'<audio id="vo" class="clip" src="assets/take.m4a" data-start="0" data-duration="{D:.3f}" data-track-index="0"></audio>')
r.line("i feel like",.0,.48); r.line("any major",.48,1.04)
# the meme: one card pops over the speaker on the word, the caption keeps its spot underneath
i=r.el('<div style="background:#fff;border-radius:20px;overflow:hidden;box-shadow:0 18px 50px rgba(0,0,0,.45);width:760px;height:862px"><div style="font-family:SFx;font-weight:600;font-size:46px;letter-spacing:-.02em;line-height:102px;color:#111;text-align:center">me, with a deadline tomorrow:</div></div>',1.04,2.95,6,"left:160px;top:262px","",True)
r.js.append(f'tl.fromTo("#{i}i",{{scale:.5,y:120}},{{scale:1,y:0,duration:.2,ease:"back.out(1.6)"}},1.04);')
v=r.video("meme.mp4",1.04,2.95,7,occ=True)
r.h[-1]=r.h[-1].replace('class="vw" style="','class="vw" style="left:160px;top:364px;width:760px;height:760px;border-radius:0 0 20px 20px;overflow:hidden;').replace('class="clip vid"','class="clip vid" style="width:760px;height:760px"')
r.js.append(f'tl.fromTo("#{v}w",{{scale:.5,y:120,transformOrigin:"50% 43%"}},{{scale:1,y:0,duration:.2,ease:"back.out(1.6)"}},1.04);')
r.line("procrastinators",1.04,1.7); r.line("can *relate* to this",1.7,2.95)
pp='''<svg viewBox="0 0 300 410" style="width:232px;height:317px;filter:drop-shadow(0 10px 22px rgba(0,0,0,.4))"><rect width="300" height="410" rx="20" fill="#5A1A2B"/><g fill="none" stroke="#E6CFA0" stroke-width="5"><circle cx="150" cy="205" r="62"/><ellipse cx="150" cy="205" rx="26" ry="62"/><path d="M88 205H212M98 172H202M98 238H202"/></g><text x="150" y="90" font-family="TX" font-size="46" fill="#E6CFA0" text-anchor="middle">passport</text><path d="M95 330H205" stroke="#E6CFA0" stroke-width="5"/></svg>'''
i=r.el(pp,3.14,4.9,8,"left:76px;top:795px;width:232px;height:317px","",True); r.js.append(f'tl.fromTo("#{i}i",{{y:400,rotation:-18}},{{y:0,rotation:-7,duration:.3,ease:"back.out(1.2)"}},3.14);')
i=r.el('<div style="background:#F6EFE2;color:#5A1A2B;border-radius:6px;padding:9px 16px 7px;font-family:PF;font-weight:800;font-size:42px;letter-spacing:.02em;line-height:1">EXPIRES</div>',3.44,4.9,9,"left:82px;top:925px","",True); r.js.append(f'tl.fromTo("#{i}i",{{scale:2.2,rotation:2}},{{scale:1,rotation:-12,duration:.13,ease:"power4.in"}},3.44);')
r.line("my passport expires",3.02,3.8); r.line("in less than",3.8,4.32); r.line("*six months*",4.32,4.9)
r.line("let’s go get",4.9,5.36); r.line("a new *passport photo*",5.36,6.07)  # ends before the face drops into the caption
r.page()
