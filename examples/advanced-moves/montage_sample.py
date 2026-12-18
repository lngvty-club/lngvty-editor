# EXAMPLE ONLY: the real build script behind one of the LNGVTY sample videos, clip montage sample v2 (Dec 14 2026): slide-in clips, a big word behind people per clip.
# Read it to see how the advanced moves were done. It will not run as-is (the footage isn't included).
# Start new videos from `lngvty new <style> <name>` instead.

import os, sys; from fun import *   # run with: lngvty py <script>
D=12.3; r=Reel(D); T=[0,3.5,4.9,6.3,8.1]
for k in range(5):
    e=min(T[k]+[3.6,1.5,1.5,1.9,4.25][k],D); sl=1080 if k else None
    r.video(f"c{k}.mp4",T[k],e,1+k*10,slide=sl); r.video(f"m{k}.webm",T[k],e,4+k*10,slide=sl,occ=True)
def ln(*a): r.line(*a); r.h[-1]=r.h[-1].replace("z-index:9","z-index:60")
ln("traveling is the *best way*",1.2,2.3); ln("to learn about",2.3,3.5); r.behind("THE WORLD",770,2.75,3.5)
ln("you make new",3.5,4.9); r.behind("FRIENDS",850,3.7,4.9,z=13)
ln("you try new",4.9,6.3); r.behind("THINGS",690,5.1,6.3,z=23)
ln("and you see how",6.3,6.95); ln("other people",6.95,8.1); r.behind("LIVE",690,7.2,8.1,WINE,33)
ln("i run my business",8.1,9.0); ln("from my laptop",9.0,9.8); ln("so i can go",9.8,D); r.behind("ANYWHERE",600,10.35,D,z=43,w=780,dx=-82)
r.page()
