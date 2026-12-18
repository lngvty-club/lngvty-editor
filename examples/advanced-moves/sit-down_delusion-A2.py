# EXAMPLE ONLY: the real build script behind one of the LNGVTY sample videos, Delusion A2 (sit-down, Dec 14 2026): study card with underline, gap drawing, b-roll.
# Read it to see how the advanced moves were done. It will not run as-is (the footage isn't included).
# Start new videos from `lngvty new <style> <name>` instead.

import json, os, sys
from educational import write   # run with: lngvty py <script>
SEG=json.load(open("seg.json")); W=json.load(open("take.words.json"))["words"]
st=[0]
for a,b in SEG: st.append(st[-1]+b-a)
D=st[-1]; fr=lambda t: round(t*30)/30
def T(i):
    s=W[i]["start"]
    for k,(a,b) in enumerate(SEG):
        if a-.45<=s<b: return fr(st[k]+max(0,s-a))
    raise SystemExit((i,W[i]))
G=[(0,"your biggest"),(2,"delusion"),(3,"might be your"),(6,"best business plan"),(13,"economists at duke"),(16,"measured optimism"),(18,"in a brilliant way"),(22,"they asked people"),(25,"how long"),(27,"they expected"),(29,"to live"),(31,"then they checked it"),(35,"against the actual"),(38,"tables"),
(52,"and guess what"),(55,"the optimists won"),(58,"they worked harder"),(61,"they were more likely"),(65,"to be self-employed"),(69,"and they planned"),(72,"to retire later"),(75,"in life"),
(173,"optimism"),(174,"without a plan"),(177,"is just a feeling"),(181,"optimism"),(185,"is a strategy"),(188,"so believe the thing"),(192,"that nobody else"),(195,"can see yet"),(198,"then do"),(200,"the unsexy part"),(203,"write the plan"),(206,"track the numbers"),(209,"keep the receipts")]
caps=[(t,max(T(i),0),T(G[k+1][0]) if k+1<len(G) else D) for k,(i,t) in enumerate(G)]
big=("WITH A PLAN",140,376,T(182),T(185))
caps=[(t,a,(big[3] if i==181 else b)) for (i,t),(_,a,b) in zip(G,caps)]
TAIL=.6; END=D+TAIL
caps[-1]=(caps[-1][0],caps[-1][1],END)
write(".",D,(["Being delusional is","a business strategy"],0,st[1]),
 [(["heli","stage","mirror"],0,T(3)),(["dinner","coffee","receipts"],T(3),T(6)),(["cowork","plum","poster"],T(6),st[1])],
 [("asking",T(22),T(25)),("smile",T(55),T(58)),("glasses",T(59),T(61)),("suit",T(67),T(69)),("plan",T(203),T(206)),("numbers",T(206),T(209))],
 [("Journal of Financial Economics 86 (2007), 71\u201399","Optimism and economic choice","Manju Puri and David T. Robinson, Duke University",T(13),T(18),"Optimism",T(17))],
 [big],[("sunset.mp4",T(72),T(173)),("room.mp4",T(188),T(198)),("setup.mp4",T(198),T(203)),("full.jpg",T(209),END)],caps,
 gap=("Their guess","The tables","optimism",T(25),T(35),T(38),T(52)),tail=TAIL)
print(round(D,2),[(t,round(a,2)) for t,a,_ in caps])
