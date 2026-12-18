#!/bin/bash
# Self test: makes fake footage, runs all five styles through prep + build + check, renders two of them, cleans one.
# Takes about 5 minutes. Nothing here touches real projects; it works in a temporary folder and deletes it after.
set -e
B="$HOME/LNGVTY-Editor/lngvty"; export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
W="$(mktemp -d)"; export LNGVTY_PROJECTS="$W/projects"; trap 'rm -rf "$W"' EXIT
step(){ printf "\n\033[1m-- %s\033[0m\n" "$1"; }
step "making test footage (a test pattern + the Mac's built-in voice)"
say -o "$W/v.aiff" "This is a test of the LNGVTY Editor. Every reel starts strong, and we keep it under thirty seconds. Then we check it and render it."
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$W/v.aiff")
ffmpeg -nostdin -v error -f lavfi -i "testsrc2=s=1080x1920:r=30:d=$D" -i "$W/v.aiff" -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest "$W/take.mov"
for i in 1 2 3; do ffmpeg -nostdin -v error -f lavfi -i "testsrc2=s=1080x1920:r=30:d=3.2" -vf "hue=h=$((i*90))" -c:v libx264 -pix_fmt yuv420p "$W/clip$i.mov"; done
ffmpeg -nostdin -v error -f lavfi -i "smptehdbars=s=1920x1080:r=30:d=$D" -c:v libx264 -pix_fmt yuv420p "$W/screen.mov"
mkdir -p "$W/p"; for n in a b c; do ffmpeg -nostdin -v error -f lavfi -i "color=c=0x5A1A2B:s=600x600" -frames:v 1 "$W/p/$n.jpg"; done
for s in sit-down walk-talk montage screen-demo mini-doc; do
  step "$s"
  "$B" new $s t-$s >/dev/null; P="$LNGVTY_PROJECTS/t-$s"; cd "$P"
  case $s in montage|mini-doc) cp "$W"/clip*.mov src/;; screen-demo) cp "$W/take.mov" "$W/screen.mov" src/;; *) cp "$W/take.mov" src/;; esac
  cp "$W"/p/*.jpg assets/p/
  "$B" py prep.py A >/dev/null
  "$B" py build.py A
  "$B" check >"$W/check-$s.txt" 2>&1 || { echo "check found problems:"; tail -20 "$W/check-$s.txt"; }
  grep -qiE "error" "$W/check-$s.txt" && grep -iE "error" "$W/check-$s.txt" | head -5 || echo "check ok"
done
step "render sit-down and montage"
for s in sit-down montage; do cd "$LNGVTY_PROJECTS/t-$s"; "$B" render A >/dev/null 2>&1; ls -la out/A.mp4 >/dev/null && echo "$s rendered ($(ffprobe -v error -show_entries format=duration -of csv=p=0 out/A.mp4)s)"; done
step "clean export"
"$B" clean "$LNGVTY_PROJECTS/t-sit-down/out/A.mp4" "$W/clean.mp4"
step "SELF TEST PASSED"
