# Build the person's editor from example videos

Use this when someone shares videos they love ("build my editor from these", "I want my videos to look like this", a screen recording of someone else's reel). The result is a style of their own, saved on their Mac, that every later edit can use with one line: "edit this in my style".

`lngvty` means `~/LNGVTY-Editor/lngvty`. Go one step at a time and wait for the person where it says to. They may have never done this before, so keep each message short and plain.

## 0. If they don't have examples yet

Help them find 3 to 5 videos that share a feel:
- Search Instagram or TikTok for their topic, or open the creators they always stop for.
- Pick videos filmed in a way they could film too. A talking video teaches a talking style; a montage teaches a montage.
- Screen record each one on the phone: swipe down from the top right corner, tap the record button, play the video start to finish with the sound on, then stop. Recordings land in Photos.
- Keep each recording to one video. Tap the screen away from the buttons so nothing pops up over it.
- AirDrop them to the Mac. They land in Downloads.

## 1. Find the files and ask two questions

Screen recordings are usually named `ScreenRecording_...` or `RPReplay_...` in Downloads. List what you found and confirm which ones are the examples. Then ask:
1. "What do you love about each one?" One line each is plenty. Their words decide what you copy.
2. "What should we call your style?" Use a simple name with dashes, like `soft-luxury`. Never name it after the creator or brand in the example.

Quote file names in commands, because screen recordings have spaces in them.

## 2. Study them

```
lngvty study soft-luxury "~/Downloads/ScreenRecording_1.mov" "~/Downloads/ScreenRecording_2.mov"
```
Expand `~` yourself if the path is in quotes. If a recording starts or ends with the person opening the app, study just the video: `--from 2.5 --to 31`. With different start times, run `study` once per video.

Then LOOK at the pictures for every video: `hook.jpg`, each `sheet-*.jpg` and the `shot-*.jpg` files. Read `SUMMARY.md` and the reports. The numbers are a close guess; the pictures decide.

Ignore the phone and the app: the clock, battery, like and comment buttons, username, caption and music label at the bottom, the progress bar. None of that is the style.

Note for each video:
- **Opening:** what's on screen in the first 3 seconds, when the first text lands
- **Pacing:** typical shot length, where it holds, straight cuts or movement
- **Shots:** framing, angles, b-roll, what repeats
- **Text:** font family feel (clean sans, classic serif, condensed, handwritten), weight, size, upper or lower case, color, box or no box, outline, where it sits, how many words at a time, whether the word being said lights up
- **Color and light:** bright or moody, golden or cool, soft or punchy
- **Sound:** talking, voiceover or music led
- **Ending**

## 3. Tell them what you saw, before building

Send a short list: what the examples have in common, what you'll copy, and anything that differs between them (ask which one wins). Say plainly what the editor can't do, so nobody is surprised later. It can't: copy 3D or hand-animated effects, track text onto moving objects, add songs, or fix how something was filmed. Offer the closest thing it can do.

**Wait for their yes.**

## 4. Make the style

Pick the base by how THEY will film, checked against the examples: sit-down, walk-talk, montage, screen-demo or mini-doc.

```
lngvty style soft-luxury --from montage
lngvty fonts avenir            # find a font on this Mac that's close to the example
```

Fill in `~/LNGVTY-Editor/my-styles/soft-luxury/look.json`. Leave out anything that should stay as it is. All settings:

```json
{
  "caption":  {"font": "Avenir Next", "weight": 700, "px": 64, "y": 1130, "lines": 1, "words": 3, "case": "lower",
               "color": "#FFFFFF", "key_color": "#F6EFE2", "highlight": "#F6EFE2", "box": "#FFFFFF", "box_radius": 14,
               "outline": 4, "outline_color": "#000000", "shadow": true, "motion": "pop", "tracking": "-0.01em"},
  "title":    {"font": "Didot", "weight": 700, "px": 92, "y": 420, "color": "#FFFFFF", "box": "#5A1A2B", "case": "as-said"},
  "big_word": {"font": "Didot", "weight": 700, "color": "#F6EFE2", "case": "upper"},
  "cuts":     {"seconds_per_shot": 1.6, "transition": "cut"},
  "grade":    {"brightness": 0.03, "contrast": 0.97, "saturation": 0.92, "warmth": 0.03}
}
```

- `case`: lower, upper, or as-said (keeps the capitals and punctuation from the transcript).
- `highlight` lights up each word as it's said. Leave it out if the examples don't do that.
- `box` puts a color behind the text. Leave it out for plain text. Make sure the text color reads on it.
- `motion`: rise, pop or none. `transition` (montage only): cut or slide.
- `px` is the biggest size. A long line shrinks by itself to fit, unless `lines` is 2, which wraps.
- Text stays between y 269 and 1248, with its bottom edge inside too. If the example puts text lower, the app's buttons would cover it, so use the lowest spot that's safe.
- `grade` replaces the built-in color. Start small. Skin should still look like skin.
- If the person has brand colors in `my-rules.md`, use those colors in the example's layout, and say so.
- If they have their own font file, put its path in `font`.

Then fill in `STYLE.md` from your notes, including a list of shots to film next time. If the examples need code changes in the style's own `prep.py` or `build.py` (say, no big word, or a title for the first 3 seconds), make them there, never in `templates/`.

## 5. Show them the look on their own video

```
lngvty new soft-luxury first-one
```
Copy in their footage and follow `workflow.md` up to the build step. Then, before rendering:
```
lngvty snap 1,4,8
```
Open the stills, check that no text sits on a face (people frame themselves differently, so move `y` for this person instead of copying the example's exact height), compare them with the example's `shot-*.jpg`, and fix what's off. Show the person the stills next to the example and ask what to change. When you change the look, edit `look.json` in `my-styles/` AND copy it into the project, so both match. After they like it, render A, B and C as usual.

## 6. Save it as theirs

Once they're happy, ask: "Should I make this your main style?" If yes, write the name on the `My style` line in `~/LNGVTY-Editor/my-rules.md`. From then on, "edit this video" means this style.

They can keep adding. More examples: run `study` again with the same name, then update the look. A second style: start over with a new name.

## Borrow the style, keep the work your own

Copy how it's made: pacing, structure, layout, kind of font, text treatment, color. Never copy what's in it: no footage, stills, script, captions, catchphrases, music, logo, name or face from the example, and nothing that could pass as that creator or brand. Example recordings stay in the `inspo` folder for study and never go into a finished video.
