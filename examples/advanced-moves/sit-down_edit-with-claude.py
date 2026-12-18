# EXAMPLE ONLY: the real build script behind one of the LNGVTY sample videos, Edit with Claude (sit-down, Dec 14 2026): photo strips, checklist card, event card, comment CTA.
# Read it to see how the advanced moves were done. It will not run as-is (the footage isn't included).
# Start new videos from `lngvty new <style> <name>` instead.

import json, os, sys, shutil, subprocess as sp, numpy as np
from educational import write   # run with: lngvty py <script>
V=sys.argv[1]; SKIP="--fast" in sys.argv; fr=lambda t: round(t*30)/30; os.makedirs("work/"+V,exist_ok=True)
N=sum(round((b-a)*30) for a,b in json.load(open("work/body.json")))-2; BODY=N/30; H={"A":180,"B":120}[V]/30; D=H+BODY
run=lambda *a: sp.run(a,check=True)
if not SKIP:
    run("ffmpeg","-nostdin","-v","error","-y","-i",f"work/{V}.mov","-i","work/body.mov","-filter_complex",f"[0:v]trim=0:{H},setpts=PTS-STARTPTS[v0];[1:v]trim=0:{BODY},setpts=PTS-STARTPTS[v1];[0:a]atrim=0:{H},apad=whole_dur={H}[a0];[1:a]atrim=0:{BODY},afade=t=out:st={BODY-0.2:.3f}:d=0.2[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a];[a]highpass=f=70,acompressor=threshold=-30dB:ratio=2.5:attack=8:release=120:makeup=1,loudnorm=I=-14:TP=-1.5:LRA=7,aresample=48000[o]","-map","[v]","-map","[o]","-r","30","-c:v","libx264","-crf","13","-g","10","-pix_fmt","yuv420p","-c:a","aac","-b:a","320k","assets/take.mp4")
    import cv2
    from PIL import Image
    fs=[f"work/fr_{V}/f{i+1:04d}.jpg" for i in range(round(H*30))]+[f"work/fr_body/f{i+1:04d}.jpg" for i in range(N)]
    p=sp.Popen(["ffmpeg","-nostdin","-v","error","-y","-f","rawvideo","-pix_fmt","rgba","-s","1080x1100","-r","30","-i","-","-c:v","libvpx-vp9","-pix_fmt","yuva420p","-crf","16","-b:v","0","-g","10","-deadline","good","-cpu-used","5","-row-mt","1","assets/me.webm"],stdin=sp.PIPE)
    for f in fs:
        im=np.asarray(Image.open(f).convert("RGB"))[:1100]; m=np.asarray(Image.open(f.replace("/f0","/m0").replace("/f1","/m1").replace(".jpg",".png")).convert("L").resize((1080,1920)))[:1100].astype(np.float32)
        a=cv2.GaussianBlur(np.clip((m-80)*1.7,0,255),(0,0),.8); p.stdin.write(np.dstack([im,a.astype(np.uint8)]).tobytes())
    p.stdin.close(); assert p.wait()==0
hw=json.load(open(f"work/{V}_w.json")); bw=json.load(open("work/body_w.json"))
h=lambda i: fr(hw[i]["s"]); T=lambda i: fr(H+bw[i]["s"])
seg=[0]
for a,b in json.load(open("work/body.json")): seg.append(seg[-1]+b-a)
C=lambda i: fr(H+seg[i])   # the cut points inside the body
hook={"A":[(0,"turn your footage"),(3,"that you have"),(6,"just sitting"),(8,"on your camera"),(11,"into an entire"),(14,"week’s worth"),(16,"of content"),(18,"in just"),(20,"10 minutes")],
      "B":[(0,"what could all of"),(4,"that footage"),(6,"that’s sitting"),(8,"on your phone"),(11,"turn into"),(13,"by friday")]}[V]
body=[(0,"editing one video"),(3,"can take your"),(6,"entire week"),(8,"and most of us"),(12,"are doing it"),(15,"alone"),(16,"at a kitchen table"),(20,"so instead"),(22,"we’re doing it"),(25,"together"),(26,"this friday"),(28,"in mindspace"),(30,"in downtown miami"),
(33,"we’re editing"),(35,"videos together"),(37,"with claude"),(39,"and this is the workflow"),(44,"first"),(45,"claude is going"),(48,"to take all of"),(52,"your footage"),(54,"that’s on your"),(57,"photo library"),(59,"and pull"),(61,"the strongest footage"),(64,"for your video"),
(67,"then it’s going"),(70,"to write"),(72,"the hooks"),(74,"the captions"),(76,"the different"),(78,"text elements"),(80,"that need to go on the video"),(87,"and insert them"),(90,"on the video"),(93,"for you"),
(95,"lastly"),(96,"it’s going to"),(98,"go through a"),(101,"virality check"),(103,"to see where"),(106,"you can improve your video"),(111,"without it having"),(114,"to go out on social media first"),
(121,"once you have all that"),(126,"you can make your edits"),(131,"and then"),(133,"you can set it to post"),(139,"i did not edit anything"),(144,"with this video"),(147,"this video"),(149,"was done entirely"),(152,"inside"),
(154,"and i will"),(157,"show you"),(159,"exactly how to do it"),(164,"this friday")]
pts=[(h(i),t) for i,t in hook]+[(T(i),t) for i,t in body]
for k,i in ((0,0),(20,1),(33,2),(44,4),(67,5),(95,6),(121,7),(139,8)):   # first word of a take lands on its cut
    j=len(hook)+[q for q,_ in body].index(k); pts[j]=(C(i),pts[j][1])
pts[0]=(0,pts[0][1]); END=T(165)+.10
caps=[[t,a,(pts[k+1][0] if k+1<len(pts) else D)] for k,(a,t) in enumerate(pts)]
claude=(T(153),T(154)); end=0
for c in caps:
    if c[0]=="inside": c[2]=claude[0]
caps=[c for c in caps if c[0]!="10 minutes"]; caps[-1][2]=D
ex=[]
def vid(f,a,b,x,y,w,hh,tr=3): ex.append(("pv","",(a,b),2,tr,f"left:{x}px;top:{y}px;width:{w}px;height:{hh}px","video",f'src="assets/{f}" muted playsinline'))
def img(f,a,b): ex.append(("roll",f"assets/{f}",(a,b),2,2,"left:0;top:98px;width:1080px;height:863px","img"))
def strip(p,times,end_): 
    for k,t in enumerate(times): vid(f"{p}{k}.mp4",t,end_,k*362,236,356,632,12+k)
if V=="A": img("roll1.jpg",h(1),h(11)); vid("week.mp4",h(13),h(18),40,204,1000,372)
else: img("roll1.jpg",h(3),h(11)); strip("b",[h(11)]*3,C(0))
if V=="A": ex.append(("ten","10 minutes",(h(20),H),6,14,"top:1096px"))
ex.append(("card when",'<p class="d">Friday, December 18</p><p class="m">Mindspace, Downtown Miami</p>',(T(154),D),2,2))
ex.append(("title",'Comment <b>“Claude”</b>',(T(157),D),5,7,"top:1064px")); ex.append(("title","for the link",(T(157),D),5,8,"top:1140px"))
photo=[]
for n,x,y in (("alone.jpg",T(8),C(1)),("group.jpg",C(1),T(26))): ex.append(("pv","assets/"+n,(x,y),2,2,"left:40px;top:150px;width:1000px;height:520px","img"))
strip("s",[T(33)]*3,T(39))
img("roll2.jpg",T(50),T(60)); img("roll2_pick.jpg",T(60),C(5))
strip("e",[T(72),T(74),T(77)],T(87))
tick='<svg viewBox="0 0 40 40"><path d="M6 22 L16 32 L35 8"/></svg>'
rows=['<p class="r">Strong first line'+tick+'</p>','<p class="r">Text easy to read'+tick+'</p>','<p class="r"><span class="ul">Same line said twice<svg viewBox="0 0 240 16" preserveAspectRatio="none"><path d="M3 10 C60 3 120 13 237 5" fill="none" stroke="#5A1A2B" stroke-width="5" stroke-linecap="round"/></svg></span><i>cut it</i></p>']
for k,(a,b) in enumerate([(T(101),T(102)),(T(102),T(105)),(T(105),T(111))]): ex.append(("card chk","".join(rows[:k+1]),(a,b),2,2))
vid("week.mp4",T(133),C(8),40,204,1000,372)
title=(["Edit your videos","with Claude"],0,h(20)) if V=="A" else (["Edit your videos","with Claude"],0,H)
write(".",D,title,[],photo,[],[("CLAUDE",250,352,*claude)],
 [("room1.mp4",T(26),T(28)),("room2.mp4",T(28),T(30)),("full.mp4",T(87),C(6))],[tuple(c) for c in caps],extra=ex,me_h=1100,
 css="""@font-face{font-family:"Ed";src:url("assets/serif-b.ttf");font-weight:700}.ten{left:65px;width:946px;text-align:center;color:#fff;font-weight:700;font-size:150px;line-height:1;letter-spacing:-.02em;white-space:nowrap;text-shadow:0 2px 5px rgba(0,0,0,.7),0 4px 26px rgba(0,0,0,.6)}.title b{font-weight:700}.when{top:236px!important;height:300px!important;padding:58px 30px!important}.when .d{font-size:88px;font-weight:700;color:#5A1A2B;line-height:1;white-space:nowrap}.when .m{font-size:56px;margin-top:30px;line-height:1;white-space:nowrap}.cap{font-size:63px!important}.cap,.title{text-shadow:0 1px 3px rgba(0,0,0,.75),0 2px 14px rgba(0,0,0,.6),0 0 34px rgba(0,0,0,.35)!important}.t2{font-size:64px!important;padding-top:8px}.big{color:#5A1A2B!important;text-shadow:none!important}.pv,.roll{object-fit:cover}
.chk{top:204px!important;height:390px!important;padding:38px 70px!important;text-align:left!important}.chk .r{font-size:60px;line-height:104px;display:flex;justify-content:space-between;align-items:center;white-space:nowrap}.chk .r>svg{width:46px;height:46px;fill:none;stroke:#5A1A2B;stroke-width:4;stroke-linecap:round;stroke-linejoin:round}.chk i{color:#5A1A2B;font-size:52px;font-style:normal}""")
s=open("index.html").read()
open("index.html","w").write(s)
print(V,round(D,2),"full clip",round(C(6)-T(87),2),"room",round(T(26)-T(22),2),round(T(30)-T(26),2))
