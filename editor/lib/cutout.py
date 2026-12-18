"""Frames -> cutout layers, all local and free. cutout(frames_dir, out_webm, outline=0, h=1920): outline>0 adds a white sticker edge; h<1920 keeps only the top h pixels (head and shoulders)."""
import glob, os, shutil, subprocess as sp
import numpy as np
from PIL import Image
import cv2
MASK = os.path.join(os.environ.get("LNGVTY_HOME", os.path.expanduser("~/LNGVTY-Editor")), "bin", "mask_frames")
def masks(d, person=False):
    """person=True: people only (best for a person on camera). False: any foreground object too."""
    sp.run([MASK, d] + (["person"] if person else []), check=True, stdout=sp.DEVNULL, stderr=sp.DEVNULL)
def frames(video, d):
    os.makedirs(d, exist_ok=True)
    for f in glob.glob(d + "/*"): os.remove(f)
    sp.run(["ffmpeg","-nostdin","-v","error","-i",video,"-vf","fps=30","-q:v","2",d + "/f%04d.jpg"], check=True)
def cutout(d, out, outline=0, frames=None, fps=30, h=1920):
    fs = sorted(glob.glob(d + "/f*.jpg")); fs = fs[slice(*frames)] if frames else fs
    p = sp.Popen(["ffmpeg","-nostdin","-v","error","-y","-f","rawvideo","-pix_fmt","rgba","-s",f"1080x{h}","-r",str(fps),"-i","-","-c:v","libvpx-vp9","-pix_fmt","yuva420p","-crf","18","-b:v","0","-g","10","-deadline","good","-cpu-used","5","-row-mt","1",out], stdin=sp.PIPE)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*outline+1,)*2) if outline else None
    for f in fs:
        im = np.asarray(Image.open(f).convert("RGB")).astype(np.float32)
        m = np.asarray(Image.open(f.replace("/f","/m").replace(".jpg",".png")).convert("L").resize((1080,1920))).astype(np.float32)
        a = cv2.GaussianBlur(np.clip((m-80)*1.7,0,255), (0,0), .8)/255
        if outline:
            o = cv2.GaussianBlur(cv2.dilate((a*255).astype(np.uint8), k), (0,0), 2).astype(np.float32)/255
            o = np.clip((o-.3)*2.2,0,1); im = im*a[...,None] + 255*(1-a[...,None]); a = np.maximum(o,a)
        p.stdin.write(np.dstack([np.clip(im,0,255), a*255])[:h].astype(np.uint8).tobytes())
    p.stdin.close(); assert p.wait() == 0
