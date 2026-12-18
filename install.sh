#!/bin/bash
# LNGVTY Editor installer. Double-click INSTALL.command, or run:  bash install.sh
# Everything it installs is free. It asks for your Mac password once if Homebrew needs it.
set -e
cd "$(dirname "$0")"; SRC="$(pwd)"
DEST="$HOME/LNGVTY-Editor"
# Macs ignore upper/lower case in folder names, so the download must live in a different folder from the install
mkdir -p "$DEST"; d="$SRC"; while [ "$d" != "/" ]; do [ "$d" -ef "$DEST" ] && { echo "Move this download out of ~/LNGVTY-Editor first (for example to ~/lngvty-editor-setup), then run the installer again."; exit 1; }; d="$(dirname "$d")"; done
say_step(){ printf "\n\033[1m==> %s\033[0m\n" "$1"; }

[ "$(uname)" = "Darwin" ] || { echo "The LNGVTY Editor only runs on a Mac."; exit 1; }
[ "$(uname -m)" = "arm64" ] || { echo "The LNGVTY Editor needs an Apple Silicon Mac (M1 or newer)."; exit 1; }
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"

say_step "1/7 Apple developer tools (needed for the cutout tool)"
if ! xcode-select -p >/dev/null 2>&1; then
  xcode-select --install || true
  echo "A window popped up asking to install the developer tools. Click Install, wait for it to finish, then run this installer again."; exit 1
fi; echo "ok"

say_step "2/7 Homebrew"
if ! command -v brew >/dev/null; then
  echo "Homebrew isn't installed. Open Terminal and paste this line from brew.sh, then run this installer again:"
  echo '  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"'; exit 1
fi; echo "ok"

say_step "3/7 ffmpeg, Node and uv (video, the renderer, Python)"
for p in ffmpeg node uv; do command -v $p >/dev/null || brew install $p; done
ffmpeg -hide_banner -encoders 2>/dev/null | grep -q libvpx-vp9 || { echo "Your ffmpeg can't make cutouts (no VP9). Run: brew reinstall ffmpeg"; exit 1; }
echo "ok"

say_step "4/7 Editor files -> $DEST"
mkdir -p "$DEST/projects" "$DEST/fonts" "$DEST/js" "$DEST/bin"
rsync -a --delete "$SRC/editor/lib/" "$DEST/lib/"
rsync -a --delete "$SRC/editor/templates/" "$DEST/templates/"
rsync -a --delete "$SRC/examples/advanced-moves/" "$DEST/advanced-moves/"
cp "$SRC/editor/lngvty" "$DEST/lngvty"; chmod +x "$DEST/lngvty"
cp "$SRC/editor/engine.json" "$DEST/engine.json"
cp "$SRC/editor/fonts/PlayfairDisplay.ttf" "$DEST/fonts/"
F=/System/Library/Fonts; FS=$F/Supplemental   # Apple's own fonts, already on every Mac
cp "$FS/Times New Roman.ttf" "$DEST/fonts/serif.ttf"; cp "$FS/Times New Roman Bold.ttf" "$DEST/fonts/serif-b.ttf"; cp "$FS/Times New Roman Italic.ttf" "$DEST/fonts/serif-i.ttf"
cp "$F/SFNS.ttf" "$DEST/fonts/SFNS.ttf"; cp "$F/NewYorkItalic.ttf" "$DEST/fonts/NewYorkItalic.ttf"
cp "$SRC/editor/bin/mask_frames.swift" "$DEST/bin/"
if swiftc -O -o "$DEST/bin/mask_frames" "$DEST/bin/mask_frames.swift" 2>/dev/null; then echo "cutout tool built"
else cp "$SRC/editor/bin/mask_frames" "$DEST/bin/mask_frames"; chmod +x "$DEST/bin/mask_frames"; echo "cutout tool copied (prebuilt)"; fi
[ -f "$DEST/my-rules.md" ] || cp "$SRC/editor/my-rules.md" "$DEST/my-rules.md"   # yours: never overwritten
echo "$SRC" > "$DEST/.source"
echo "ok"

say_step "5/7 Python tools (Whisper captions, voice cleaner). First time takes a few minutes."
[ -x "$DEST/.venv/bin/python" ] || uv venv --quiet --python 3.11 "$DEST/.venv"
uv pip install --quiet --python "$DEST/.venv/bin/python" --build-constraints "$SRC/editor/build-constraints.txt" -r "$SRC/editor/requirements.txt"
"$DEST/.venv/bin/python" -c "import whisper; whisper.load_model('small.en')" && echo "caption model ready"
echo "ok"

say_step "6/7 The renderer and animation library"
cp "$SRC/editor/package.json" "$DEST/package.json"
( cd "$DEST" && HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1 npm install --silent --no-audit --no-fund >/dev/null )
cp "$DEST/node_modules/gsap/dist/gsap.min.js" "$DEST/js/gsap.min.js"
echo "ok"

say_step "7/7 Claude skill"
mkdir -p "$HOME/.claude/skills"
rsync -a --delete "$SRC/skills/lngvty-editor/" "$HOME/.claude/skills/lngvty-editor/"
echo "installed to ~/.claude/skills/lngvty-editor"

"$DEST/lngvty" doctor
printf "\nNext: run the self test (bash selftest.sh). It makes two tiny test videos to prove everything works.\n"
