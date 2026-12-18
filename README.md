# LNGVTY Editor

Edit your reels with Claude, on your own Mac.

You show Claude a few videos you love, and it builds an editing style of your own from them. Then you drop in your footage and say what it's about. Claude finds your best lines, cuts out the stumbles, adds captions and text in your style (or one of our five), checks that nothing covers your face or falls outside Instagram's safe zone, and hands you three versions (A, B and C) with different hooks to test. The editing tools are free and run on your Mac, and the only subscription you need is your Claude plan.

Your video files stay on your Mac. To make its choices, Claude reads the transcript of what you said and looks at still frames from your footage and your example videos, so those do go to Claude, the same as anything you share in a chat.

Built by LNGVTY for our Edit Your Videos with Claude workshop.

## What you need

- A Mac with Apple Silicon (M1 or newer) and about 6 GB free. Older Intel Macs can't run the caption and voice tools.
- The Claude desktop app with a paid Claude plan, using the **Code** tab
- Homebrew (the installer tells you the one line to paste if you don't have it)

## Install (about 10 minutes, once)

### The easy way: ask Claude

Open the Claude desktop app, go to the **Code** tab, start a session in any folder and paste this:

> Install the LNGVTY Editor from https://github.com/lngvty-club/lngvty-editor. Clone it to ~/lngvty-editor-setup, run install.sh and then selftest.sh, and tell me when you see SELF TEST PASSED.

### By hand

1. Click the green **Code** button on this page, then **Download ZIP**, and unzip it.
2. Double-click **INSTALL.command**. If your Mac says it can't be opened, right-click it, choose **Open**, then **Open** again.
3. Let it run. It installs ffmpeg, Node, the Python tools, the captioning model and the renderer, then makes two tiny test videos. When you see **SELF TEST PASSED**, you're done.

## Build your editor from videos you love

1. **Find your inspo.** Pick 3 to 5 reels that share a feel, filmed in a way you could film too.
2. **Screen record each one** on your phone, start to finish, with the sound on. One recording per video.
3. **AirDrop them to your Mac.** They land in Downloads.
4. **Tell Claude**, in the Code tab:
   > Build my editor with the LNGVTY Editor. My example videos are the screen recordings in my Downloads folder. Study them, tell me what you see, and ask me what I love about each one.
5. Claude tells you what it saw and waits for your yes. Then it builds your style and shows you how it looks on your own video.

Your style is saved in `~/LNGVTY-Editor/my-styles/`. Borrow the pacing, the layout and the look. The footage, words and music in your videos are always your own.

## Edit your first video

1. Open the Claude desktop app, go to the **Code** tab and start a session.
2. Tell Claude what you have, for example:
   > Edit my video with the LNGVTY Editor, in my style. The file is in Downloads/IMG_1234.MOV. It's about why I started my business.
3. Claude uses your style if you have one, or picks from our five, finds your best lines and shows you the list before it builds anything. Say yes or change it.
4. Claude builds hooks A, B and C, checks them, and puts three `_clean-metadata.mp4` files on your Desktop.
5. Give Claude your notes in the same session. It changes the cut and writes down what changed.

Your projects live in `~/LNGVTY-Editor/projects/`, and each one keeps its own `EDIT-LOG.md`.

## The five styles

Every style you build starts from one of these, and you can use them as they are. Pick by how the video was filmed.

| Filmed as | Style |
|---|---|
| Sitting, talking to camera | sit-down (the classy, most polished one) |
| Walking and talking | walk-talk |
| Several clips for a song | montage |
| Talking plus a screen recording | screen-demo |
| Real moments of an event or a day, in order, for your voiceover | mini-doc |

## Make it yours

Open `~/LNGVTY-Editor/my-rules.md` and fill in where you post and your brand colors. Claude reads that file before every edit, and your rules win over ours. When you give Claude the same note twice, it will offer to save it there as a rule, and it only saves it if you say yes.

## The house rules

Claude follows these unless your own rules say otherwise:

- Every video comes in three versions, A, B and C, each with a different hook.
- Every video opens on its best moment, at least 3 seconds with no text, so your song can carry it. The sit-down style is the one exception, because its title shows from the first frame.
- On-screen text tells your story in your words and never makes up facts.
- Text stays off your face and inside the safe zone, one line at a time.
- No zooms on someone talking, and every video ends on real footage.
- Posting copies get their editing-app metadata wiped (`lngvty clean`).

## If something breaks

Ask Claude in the Code tab: "run `~/LNGVTY-Editor/lngvty doctor` and fix what's missing." Running the installer again is safe and keeps your projects and your rules.

To get the newest version later, ask Claude to run `~/LNGVTY-Editor/lngvty update`.

## What's in here

- `INSTALL.command`, `install.sh`, `selftest.sh`: setup
- `skills/lngvty-editor`: the instructions and house rules Claude follows (installed to `~/.claude/skills`)
- `editor/`: the editing tools and the five style templates (installed to `~/LNGVTY-Editor`)
- `examples/advanced-moves/`: build scripts from our sample videos, which Claude reads for advanced moves like photo strips, study cards and split screens

## Credits

The LNGVTY Editor stands on free, open source tools: a local HTML-to-video renderer, ffmpeg, OpenAI's Whisper, DeepFilterNet, GSAP and the Playfair Display font. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for each one and its license.

LNGVTY Editor version: December 18, 2026.
