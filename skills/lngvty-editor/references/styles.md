# The five styles

All videos are 1080x1920 at 30 fps. Fonts are installed with the editor: Times New Roman (captions, titles), Playfair Display 800 (the big word behind the speaker), SF and New York italic (fun-style captions). Colors: white text, cream `#F6EFE2`, deep wine `#5A1A2B` (or the person's own colors from `my-rules.md`).

Coordinates are pixels from the top-left of the 1080x1920 frame. Safe area for text: x 65 to 1011, y 269 to 1248.

---

## 1. Sit-down (classy and authentic)

Use when the speaker is sitting, talking to the camera (a mic helps). Any topic.

Template: `templates/sit-down`. Code: `lib/educational.py`. Real examples: `advanced-moves/sit-down_edit-with-claude.py`, `advanced-moves/sit-down_delusion-A2.py`.

Layers, back to front: the take, then photos / study card / giant word, then a cutout of the speaker (so those sit BEHIND their head), then full-screen b-roll, then title and captions on top.

- **Everything is a hard cut.** No fades, pops, slides or zooms.
- **Captions:** Times New Roman regular, 58 to 63px, white, lowercase, no punctuation, 2 to 4 words, one line, centered at y 1240, soft shadow. They follow the spoken words exactly.
- **Title:** two lines, 82px, sentence case, at y 1064 and 1140, only during the hook (about 3.5s). It states the takeaway; it is not a transcript of what's being said.
- **Hook photos:** a strip of three square photos (360px, y 236) behind the head, swapped on a key word.
- **Single photos:** 600px square, centered, y 140, behind the head, landing on the exact noun they say, about 1 second each. Real photos of the person or their life only.
- **Study card:** near-white card 880px wide at y 236. Journal and year, paper title, authors and university. Real details only, never invent. Optional hand-drawn underline on one key word.
- **One giant word** in caps serif behind the head near the end, about 1 second. Hide the caption while it's up. Wine on light walls.
- **B-roll:** one or two full-screen real clips, captions keep running.
- **Grade:** calm, slightly cool, light vignette (the kit's `--grade sitdown`).
- Leave some clean stretches of just them talking. A visual every 1 to 2 seconds is plenty.

## 2. Walk and talk (fun)

Use when the speaker is walking and talking, usually travel or day-in-the-life.

Template: `templates/walk-talk`. Code: `lib/fun.py`. Example: `advanced-moves/walk-talk_sample.py`.

- **One caption line**, always centered at y 1150, about 74px. White SF; key words in `*stars*` become New York italic.
- **One big Playfair word behind the head** (`r.behind`), fitted to about 930px wide, sitting on a baseline around y 600 to 850 so the head covers its bottom. It finishes the sentence, so it's never also in the caption.
- **Memes:** a white card pops over the speaker on the word, holding a clip of THEIR OWN funny moment. Caption on the card. Never downloaded memes.
- Small props can drop in (the sample has a passport and an EXPIRES stamp). One animation at a time.
- No end cards. End on real footage.

## 3. Clip montage (fun)

Use for several clips cut together for a song, with or without a voiceover.

Template: `templates/montage`. Example: `advanced-moves/montage_sample.py`.

- First clip is the 3-second+ cold open with no text.
- Each following clip slides in from the right (0.24s).
- One caption line at y 1150; one big word behind the people in each clip (people are cut out so the word sits behind them).
- Silent by default. The person adds the song when posting.
- Ends on real footage (the sample ends on a whip-pan to a palm road with ANYWHERE behind the palms).

## 4. Screen demo

Use when the speaker talks about a tool and has a screen recording.

Template: `templates/screen-demo`. Example: `advanced-moves/screen-demo_sample.py`.

- Part 1: the speaker full screen with one big word behind them (e.g. CLAUDE).
- Hard cut to part 2: a cream panel fills the top 860px; the screen recording sits in a rounded 946x410 window at x 67, y 262; wine captions (70px) at y 700; the speaker's video shifts down 410px with their head overlapping the panel edge.
- The screen must be a REAL recording. The sample's typing window is a stand-in.

## 5. Mini documentary

Use for real moments of an event or a day, in the order they happened, for a voiceover.

Template: `templates/mini-doc`.

- Hard cuts, chronological, about 2 seconds a clip, softer film grade, under 30 seconds.
- First clip is the 3-second+ cold open.
- **No text by default.** The person voices over it instead. No clock-time overlay. Only add text if they ask.
- A, B and C differ by opening shot.
- Mind who's on camera: guests' name cards and faces should be flattering; ask if a guest might not want to be shown.
