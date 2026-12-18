"""Cut a take down to the lines you keep, with tiny audio fades so cuts never click.
  lngvty cut <source video> <segments.json> <out.mp4> [--audio clean.wav] [--grade sitdown|walk|doc|none] [--crf 14]
segments.json: [[start, end], ...] in seconds of the SOURCE. Times snap to whole frames at 30 fps.
--audio: use a cleaned voice track (from `lngvty isolate`) instead of the camera audio. Same timing as the source.
Output: 1080x1920, 30 fps, H.264 + AAC, loudness -14 LUFS (Instagram level), no metadata."""
import json, subprocess as sp, sys
import look
a = sys.argv[1:]; src, segf, out = a[:3]
opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
S = [(round(x * 30) / 30, round(y * 30) / 30) for x, y in json.load(open(segf))]
GR = {"sitdown": "eq=contrast=1.05:brightness=0.006:saturation=0.97,colorbalance=gm=-0.03:bm=0.016:gh=-0.012,unsharp=5:5:0.35,vignette=PI/11",
      "walk": "eq=contrast=1.04:saturation=1.05",
      "doc": "eq=saturation=.9:contrast=1.04:gamma=1.04,colorbalance=rs=.02:bs=-.025:rh=.02:bh=-.03,unsharp=5:5:.3",
      "none": "null"}[opt("--grade", "none")]
GR = look.grade() or GR   # a look.json with a grade wins
ai = "1" if opt("--audio") else "0"
fc = ""
for i, (x, y) in enumerate(S):
    d = y - x
    fc += (f"[0:v]trim={x:.4f}:{y:.4f},setpts=PTS-STARTPTS,fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920[v{i}];"
           f"[{ai}:a]atrim={x:.4f}:{y:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={max(d-.03,0):.4f}:d=0.03[a{i}];")
n = len(S); fc += "".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a];[v]{GR},setsar=1[vo];[a]highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[ao]"
cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", src] + (["-i", opt("--audio")] if opt("--audio") else []) + [
       "-filter_complex", fc, "-map", "[vo]", "-map", "[ao]", "-c:v", "libx264", "-crf", opt("--crf", "14"), "-g", "10", "-pix_fmt", "yuv420p",
       "-c:a", "aac", "-b:a", "256k", "-map_metadata", "-1", out]
sp.run(cmd, check=True)
print(f"{n} pieces, {sum(y - x for x, y in S):.2f}s -> {out}")
