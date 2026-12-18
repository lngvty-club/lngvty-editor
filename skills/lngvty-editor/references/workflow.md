# Workflow, step by step

`lngvty` below means `~/LNGVTY-Editor/lngvty`. Run project commands from inside the project folder (`cd ~/LNGVTY-Editor/projects/<name>`).

## 1. Start the project

```
lngvty new sit-down my-first-reel      # or your own style: lngvty new soft-luxury my-first-reel
```
The project gets its own copy of the style's `look.json`. Captions, titles, big words and color follow it.

Copy the footage into `projects/my-first-reel/src/`. For sit-down, walk-talk and screen-demo, name the talking take `src/take.mov` (or change `SRC` in prep.py). For screen-demo, the recording is `src/screen.mov`. For montage and mini-doc, put every clip in `src/` and list them in `CLIPS`.

Photos for the sit-down style go in `assets/p/` as JPGs, cropped square (any size; they're shown at 360 or 600px). Name them simply: `dinner.jpg`, `stage.jpg`.

Always copy. Never edit, rename or delete the person's originals.

## 2. Find the lines

```
lngvty transcribe src/take.mov            # writes src/take.words.txt (index, start, end, word)
lngvty pauses src/take.mov                # natural cut points
lngvty sheet src/take.mov                 # one frame a second, to see what's on camera
```
Use `medium.en` (`lngvty transcribe src/take.mov medium.en`) when the speaker restarts a lot; it catches restarts the default misses.

Pick the strongest lines, in an order that makes sense, under 30 seconds. Cut each line from just before its first word to just after its last word (use the word times, give about 0.1s of air). Drop restarts and anything said twice. Write them as `[start, end]` pairs.

**Show the person the list before building**: each line's words and times, plus the total length. Let them confirm.

## 3. Prep (cut, clean voice, cutout)

Fill in the `CHANGE THESE` block in `prep.py`, then:
```
lngvty py prep.py A
```
This cleans the voice, cuts the take, grades it, cuts the speaker out frame by frame (Apple's person detection, on this Mac) and transcribes the cut. It takes about a minute per 10 seconds of video. Re-run it whenever the lines change. For hooks B and C, set `HOOKS["B"]` / `HOOKS["C"]` and run `lngvty py prep.py B` (this replaces the take in assets, so build and render each hook before prepping the next).

## 4. Build

Open `assets/take.words.txt` (times are now in the CUT video), fill in `build.py`, then:
```
lngvty py build.py A
lngvty check
```
`check` must have no errors. Fix every warning about text over a face, outside the safe area, overlapping, or low contrast, unless the overlap is intended (big words behind the speaker are marked as allowed). If a word behind the speaker gets hidden by their head mid-clip, move its baseline up or make it smaller, and check frames from the middle AND the edges of the clip.

Two kinds of warning are expected and can be left alone:
- `line_unread` on word-by-word captions. Captions follow the speech, so some are short. Only fix one that flashes for under about 0.3s (merge it with its neighbor).
- In the sit-down style, the bottom-edge safe-zone warning on captions at y 1240 and the TikTok right-edge warning on the title. That placement matches the reference reel the style is built from.

To look while you work: `lngvty snap 1,4,8` saves still frames at those seconds (fast), and `lngvty preview` opens a live preview in the browser.

## 5. Render and look

```
lngvty render A                 # -> out/A.mp4
lngvty sheet out/A.mp4          # -> out/A_sheet.jpg, then open and look at it
lngvty transcribe out/A.mp4     # read out/A.words.txt: no clipped words, no line said twice
```
Look at the sheet yourself (read the image). Check: the first 3 seconds have no text (the sit-down style is the exception: its title and captions start at once), text is off faces, nothing is cut off, it ends on real footage, it's under 30 seconds.

## 6. Hooks B and C

Change one thing per hook (opening shot, or opening text). Re-run prep/build/render with B and C.

## 7. Deliver

```
lngvty clean out/A.mp4 ~/Desktop/My-Reel_A_clean-metadata.mp4
lngvty clean out/B.mp4 ~/Desktop/My-Reel_B_clean-metadata.mp4
lngvty clean out/C.mp4 ~/Desktop/My-Reel_C_clean-metadata.mp4
```
`clean` refuses to finish if any editing-app tags remain. Hand the three files to the person with one line on what differs between them. Then write the entry in `EDIT-LOG.md`.

## EDIT-LOG.md format

```
| Date | Version | What changed | Who decided |
|---|---|---|---|
| Dec 18 | A/B/C v1 | First cut, 27s. A opens on..., B on..., C uses the hook "..." | First cut, waiting for notes |
```
When the person gives notes, add a row with their words in quotes.

## Fixes for common problems

- **`lngvty: command not found`**: use the full path, `~/LNGVTY-Editor/lngvty`.
- **Cutout has holes or misses the person**: masks use `person=True`. For a shot with no person, set cutout to False for that clip.
- **Caption shows two lines for a frame**: the next caption starts before the last one ends; make end times equal the next start.
- **Audio clicks at a cut**: move the cut 0.05s into the pause.
- **Text hidden behind a head**: big words sit on a baseline; raise the baseline (smaller y) or reduce the width `w`.
- **Render is slow**: normal is 1 to 3 minutes for a 30-second reel. Close other apps.
- **Something in the kit is broken**: run `lngvty doctor`, then the installer again. Don't edit files in `~/LNGVTY-Editor/lib`; run `lngvty update` instead.
