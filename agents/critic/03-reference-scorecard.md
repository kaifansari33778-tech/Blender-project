# Reference scorecard: the numbers a video of ours is held to

This collects, in one place, what was measured on the five reference Shorts by every member of the team, and what the Critic's own tool measures. The Critic compares our work against these, stage by stage.

K = Kings and poison, P = Pope, U = USA borders, S = Suiyang, G = Paraguay.

**What these numbers are for.** They catch work that is off in a countable way: too slow, too still, too grey, captions in the wrong place. They cannot say a drawing is good, a joke is funny, or a claim is true. A video can sit inside every range and still be mediocre. The numbers are the floor; looking is the judgement.

**Five videos is a small sample.** Ranges are the lowest and highest of the five. The tool allows a margin of a quarter of the range beyond each end before it calls a miss. A miss is a question to look into, not a verdict.

---

## 1. The Critic's tool

`kit/fingerprint.py`:

| Command | What it gives |
|---|---|
| `python fingerprint.py reference` | re-measures the five Shorts and writes `kit/reference_ranges.json` |
| `python fingerprint.py check <video>` | measures our video and prints each number against the reference range |
| `python fingerprint.py sheet <video> <out.jpg> [n]` | a contact sheet of n evenly spaced frames, time-stamped |
| `python fingerprint.py strip <video> <t0> <dur> <out.jpg> [fps]` | a frame strip of one move, to judge motion |
| `python fingerprint.py pair <ours> <t> <ref> <t> <out.jpg>` | one frame of ours beside one reference frame |

### What it measured on the reference

| Measure | K | P | U | S | G | Range |
|---|---|---|---|---|---|---|
| Cuts a minute (hard cuts only) | 16.1 | 15.0 | 7.6 | 12.7 | 12.9 | 7.6 to 16.1 |
| Typical shot (s) | 3.6 | 3.9 | 8.3 | 4.1 | 4.2 | 3.6 to 8.3 |
| Longest shot (s) | 8.0 | 7.4 | 15.7 | 11.1 | 9.5 | 7.4 to 15.7 |
| First cut at (s) | 2.1 | 1.2 | 9.1 | 3.3 | 1.4 | 1.2 to 9.1 |
| Frames fully still | 10% | 21% | 20% | 9% | 15% | 9 to 21% |
| Longest full stillness (s) | 1.2 | 2.2 | 4.2 | 1.2 | 2.0 | 1.2 to 4.2 |
| Picture changing per moving frame | 5.8% | 5.1% | 3.6% | 5.2% | 5.4% | 3.6 to 5.8% |
| Colour strength (0 to 100) | 37 | 35 | 43 | 23 | 36 | 23 to 43 |
| Brightness (0 to 100) | 49 | 48 | 65 | 52 | 57 | 48 to 65 |
| Dark line and black | 22% | 23% | 4% | 11% | 13% | 4 to 23% |
| Flat colour | 70% | 72% | 80% | 75% | 74% | 70 to 80% |
| Colour changes from second to second | 9% | 11% | 10% | 13% | 12% | 9 to 13% |
| Frames with a caption | 97% | 94% | 99% | 98% | 95% | 94 to 99% |
| Caption capital height | 42 px | 42 | 42 | 42 | 42 | 42 |
| Caption top | y 1321 | 1321 | 1321 | 1321 | 1321 | 1321 |
| Two-line captions | 28% | 27% | 32% | 35% | 32% | 27 to 35% |
| Enlarged caption words | 8% | 3% | 4% | 6% | 13% | 3 to 13% |
| Red caption words | 2.5% | 0.7% | 2.4% | 3.2% | 2.2% | 0.7 to 3.2% |
| Loudness (LUFS) | −15.9 | −16.3 | −15.4 | −14.9 | −16.2 | −16.3 to −14.9 |
| Loudness range (LU) | 2.0 | 1.2 | 0.9 | 1.4 | 1.2 | 0.9 to 2.0 |
| Voice starts at (s) | 0.0 | 0.1 | 0.0 | 0.0 | 0.0 | 0 to 0.1 |
| Quietest moments below the voice | 16 dB | 17 | 13 | 13 | 12 | 12 to 17 dB |

More commands, added after the first table was made:

| Command | What it gives |
|---|---|
| `python fingerprint.py calibrate` | judges each reference Short by the other four, to show the normal number of false alarms |
| `python fingerprint.py flash <video>` | flashes in the worst second (whole frame and 12 blocks), black frames, longest run of identical frames |
| `python fingerprint.py cuts <video> <out.jpg>` | the frame before and after every hard cut, side by side |
| `python fingerprint.py views <video> <t> <out.jpg>` | one frame as is, at phone size, in grey, blurred and flipped |

### False alarms on the reference itself

Each reference Short judged against the other four (25 measures):

| | K | P | U | S | G |
|---|---|---|---|---|---|
| Out of range | 2 | 2 | 10 | 3 | 2 |
| At the edge | 5 | 12 | 4 | 4 | 0 |

So two or three misses on a video of ours is ordinary. U fails ten because it is mostly maps: fewer hard cuts, longer stillness, brighter, less black. A map-heavy video of ours will do the same and that alone is not a fault.

### Flashes, black frames and frozen runs on the reference

| | K | P | U | S | G |
|---|---|---|---|---|---|
| Whole-frame flashes in the worst second (limit 3) | 1 | 1 | 1 | 0 | 1 |
| Worst single block of the picture | 2 | 4 | 3 | 3 | 2 |
| Black frames | 0 | 0 | 0 | 0 | 8 (inside transitions) |
| Longest run of identical frames | 0 | 6 | 11 | 2 | 1 |

The flash count tests brightness only; red flashes, the area rule and patterns are not tested.

### What the tool gets wrong

- **It counts only hard cuts** (nearly half the picture changing in one frame). Cuts between two similar pictures, and map shots like U's, are missed, so U reads 7.6 cuts a minute where the Director counted 18 shots by eye. Our own shot list is the true count; use the tool's number only against the tool's range.
- **Caption detection** looks for white or red letters with a dark edge in the band y 1150 to 1560. White objects with dark outlines in that band are sometimes counted (the "three-line" and "enlarged" figures include some of this).
- **"Quietest moments below the voice"** is 12 to 17 dB in the reference because of its music bed. Our voice-only videos will read 30 dB or more and be flagged. That flag is expected and is the user's choice.
- **Loudness**: our target is −14 LUFS (the Editor's rule), which is at the top edge of the reference as served. An "edge" verdict there is correct.
- It cannot hear, and it cannot see drawing quality.

## 2. Script (from the Writer's study)

| Measure | Reference | Pass for ours |
|---|---|---|
| Words | 221 to 307 | 220 to 300 |
| Sentences | 19 to 24 | 18 to 24 |
| Typical sentence | 9 to 15 words | 6 to 15 |
| Sentences of 5 words or fewer | 10 to 32% | at least 4 |
| First sentence | 6 to 17 words | 17 or fewer; hook inside the first 10 |
| Names | 0 to 4 | 3 or fewer |
| Numbers | 0 to 9 | 4 to 8 |
| Character lines | 0 to 3 | 3 or fewer, under 10 words |
| Opening | no greeting | no greeting |
| Ending | a fact, then stop | a fact, then stop |
| Title | 4 to 7 words, 38 to 48 characters | under 90 characters with hashtags |

Plus, which the reference does not do: a fact sheet with two sources per claim, and disputed claims flagged in the words.

## 3. Shot list (from the Director's study)

| Measure | Reference | Pass for ours |
|---|---|---|
| Shots | 18 to 23 | 18 to 23 for 70 to 95 s |
| Distinct pictures | 45 to 60, one every 1.4 to 1.9 s | 45 to 60 |
| Average shot | 4.1 s | 3.5 to 4.8 s |
| Truly locked shots | 13% | under 20%; the rest push or pull about 4% a second |
| Views | mixed sizes and angles; over-shoulder, low, high, top-down | no three shots running at the same size and angle |
| Caption band | y 1290 to 1440 kept clear of faces and props | same |
| Safe box | x 60 to 960, y 210 to 1600 | same |
| Devices | limbo backgrounds, edge entrances, accumulation, numbers as tags, game labels, chat screen, literal idioms | 6 or more kinds per video, none used twice running |
| Flash limit | — | under 3 a second |

## 4. Still frames (from the Artist's study; the Artist is on hold and weakest)

No numbers stand in for looking. The Critic compares a frame of ours beside a reference frame (`pair`) and checks, in this order: silhouette reads at phone size; head and body proportion; line weight and its evenness; hands (no outline between fingers, right length for the body); face (eye shape and spacing, mouth); cloth detail; hair; colour (muted, strength 23 to 43); light and shadow shape; background depth and how far it sits back; text and lettering.

Known weak points recorded by the user: hands (outlines showing, too long for the body), cloth detail, hair, sleeves, and "the character is still not the same".

## 5. Motion (from the Choreographer's study)

| Measure | Reference | Pass for ours |
|---|---|---|
| Frame rate of motion | 60, new drawing on 98 to 99.7% of moving frames | 60, on ones |
| Pose change | swap in 1 to 4 frames | 1 to 4 frames; no limb travel between poses |
| Settle after a swap | 6 to 9 frames, 6 to 10% overshoot | present on nearly every swap |
| Wind-up | 6 to 8 frames (up to 18) on about half, the big beats | on big beats only |
| Entrances | small 0.1 s, body-sized 0.13 to 0.2 s, long travel 0.5 to 1.0 s; overshoot and slow to a stop | by the ladder |
| Exits | start slow, speed up | same |
| Hold after a fast action | at least four times the action | same |
| Idle | slow camera move plus one small loop per figure | never a frozen frame over about 1.2 s unless a deadpan or a map |
| Things moving at once | one; about 5% of the picture | one |
| Landing against the word | middle +0.02 s, range −0.30 to +0.23 s | 0 to 3 frames early; never more than 6 late |

Checked on frame strips at 30 a second (`strip`), beside a reference strip of the same kind of move in `agents/choreographer/work/move_*.jpg`.

## 6. Edit, captions and file (from the Editor's study)

| Measure | Reference | Pass for ours |
|---|---|---|
| File | 1080×1920, 60 fps, bt709 | exactly that, constant rate, H.264 High, yuv420p, tags set |
| Voice starts | 0.00 s | within 3 frames |
| Words a minute | 159 to 230 | 170 to 200 |
| Longest gap between words | 0.84 to 1.36 s | 0.9 s unless a gag fills it |
| Cut against its word | 86% within 0.1 s; middle +0.02 s | every cut 0 to 2 frames after its word starts |
| Caption word against its sound | middle 0 to +13 ms | on the frame, 0 to 2 early, never over 2 late |
| Caption style | 42 px capitals, white, black outline, y 1321, 2 lines at most | exactly that |
| Emphasis | red 1 to 3% of frames, enlarged 3 to 13% | 3 to 6 red words, 2 to 5 enlarged lines |
| Loudness | −15 to −16 LUFS as served | −14 ±0.5, true peak −1.5 or lower |
| Music and effects | continuous bed and effects | none unless the user asks |
| Ending | no end card | the Unlearn History card, no dead tail |

## 7. Where we differ from the reference on purpose

These are not faults and the Critic does not mark them down:

1. Voice only (no music or effects) unless the user asks.
2. The Unlearn History end card.
3. Disputed facts flagged; sources listed.
4. No jokes at victims' expense.
5. Our own characters, stories, jokes and covers. We match the level of craft and the kind of look, not the channel's actual drawings, lines or layouts.
