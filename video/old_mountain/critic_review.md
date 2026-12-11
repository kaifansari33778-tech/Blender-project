# Critic review: old_mountain_v1.mp4 (final-file gate; this is review 2 of 2)

File: `build/out/old_mountain_v1.mp4`, 6121 frames, 1080x1920 at 60 fps. Reviewed 2026-12-11.
Goal of the piece: an old man falls on a hill whose rule gives him three years to live, gives up, and is freed by a boy's question ("fall twice, get six?"). The video has to make the reframing lesson land, using the jupan as the running device.

**Sound was measured, not listened to.**

## VERDICT: SEND BACK

There are no blockers in what I checked. There are five majors:
- three key beats land 10 to 15 frames late on their words;
- the falling-again montage loses its hero at phone size;
- the jupan, the running device, cannot be read at phone size, so the counts it shows cannot be checked by a viewer.

After the fixes, the makers self-check each note against its own "Done when" test. There is no third review.

---

## 1. First view (contact sheets at 1 frame in 30, story order, written before any stepping)

What I understood with the sound off:
- An old man in a headband walks, trips on a stone, rolls, lands with an abacus on his chest, and goes pale.
- The village and the cairn. He gets the abacus set to 3, goes to bed, and refuses food and his family.
- He counts down on the abacus. A boy comes and holds the abacus up: "TWICE?"
- The old man's eyes go wide. He throws the quilt over the boy, walks back and falls on purpose, then rolls again and again and laughs in the grass.
- The village cheers. He is old on a porch. Then the lesson: the same dark room and a bright doorway, a man and a woman with the same letter, a woman who loses her job and runs a stall, the empty mat, and the stone at sunrise.
- End card.

Where I got lost:
- **The montage (about 67-70 s):** I could not tell what the old man was doing. He is a small white doodle behind the boy, and the three shots look like one shot.
- **Counts on the abacus:** I never read a count. I knew it was "3" only from the caption.
- **Shot 45:** a yellow straw hat by his head made me ask whose hat it was.

## 2. Old notes

None. No review 1 was found for this video (no critic file in `video/old_mountain/`). The meme plan's requests to the Critic, at line 237 (whether G3 mocks him) and line 240 (G6 busy), are answered in notes MAJ-04 and KEEP below.

## 3. Blockers

None found in what I checked.

## 4. Majors (ranked)

```
ID:        MAJ-01
Severity:  S1 Major          Kind: defect
Owner:     Choreographer (keys); Artist A (shot 1)
Where:     shot 1, frames 52-63, the trip
Seen:      The caption "TRIPPED" is up from frame 52. The old man keeps humming in the walk drawing through frame 60.
           The trip drawing (arms up, stick flying) first appears at frame 62.
           beats_full.json shot 1: drawing_b "trip_34FR_low" is keyed at f61 (step), blend 1.05 at f63.
Expected:  The change lands 0-3 frames before the stressed vowel (timing.md: "tripped" vowel 52); never more than 6 late
           (scorecard section 5).
Why:       This is the first gag of the video. The caption says the punch word 10 frames before the picture does it, so
           the trip reads as late in frame 1's hook.
Evidence:  strip of frames 48-72, every 2 frames [measured + seen]
Done when: the first frame of the trip drawing is between 49 and 52.
Suggestion: move the f61/f63 keys to f50/f52. Keep the stick's flight path, which is good.
```

```
ID:        MAJ-02
Severity:  S1 Major          Kind: defect
Owner:     Choreographer (keys); Artist A (shot 10)
Where:     shot 10, frames 964-982, "only THREE years"
Seen:      The red "3" is in the caption at 964. The hand enters at 971 and sweeps the beads at 974-980.
           beats: the jupan "held_y0" goes to "y3" from f970, blend 1 at f982, so the latch is at about f976.
Expected:  The bead change lands on the vowel at 964 or up to 2 frames before it (timing.md, "Frames the lead asked for").
Why:       This plants the running device: "his life, counted". Landing 12 frames late, after the red caption, makes
           the picture follow the words instead of hitting with them.
Evidence:  strip of frames 950-986, every 3 frames [measured + seen]
Done when: the beads visibly reach three (latch) between frames 962 and 964.
```

```
ID:        MAJ-03
Severity:  S1 Major          Kind: defect
Owner:     Artist A (shot 6); Choreographer
Where:     shot 6, frames 553-580, "his face went WHITE"
Seen:      The cheeks are fully pink up to and including frame 568. The face and frame start to cool at 572 and are fully
           drained at 576-580.
Expected:  Lead decision 2: the cheek marks drain on "white". The vowel is at 561, so the drain should end by about 561.
           A 14-frame drain therefore starts about 547 (scorecard: never more than 6 late).
Why:       This is the one straight, sympathetic beat of the hook. Draining 11-19 frames late splits it from the word,
           and the caption "WHITE" is read on a still-pink face.
Evidence:  strip of frames 540-600, every 4 frames [measured + seen]
Done when: the cheeks are fully drained by frame 561, and the drain is visibly under way at 553.
```

```
ID:        MAJ-04
Severity:  S1 Major          Kind: defect
Owner:     Artist C (shots 42-44, 46); Choreographer (second jupan)
Where:     shots 42-44, frames 4009-4222, "fell again, again and again and again"; also shot 46, frames 4308-4414
Seen:      All three shots share one composition: the boy chest-up in the centre with the jupan, and the same pale
           field and hills. The old man is a white figure about 70-110 px long in the upper left. At 270 px wide he is
           about 20 px, with no readable face.
           The planned reactions cannot be told apart at phone size: the farmer agape, the grandmothers dropping the
           laundry, the children copying. They are dark specks about 30 px high at the lower left.
           The detector does not see the jump cuts at 4072 and 4125, because the pictures are too alike.
           On the 4th "again" (4172) there is no cut and no distinct change. The second jupan swaps in at f4188-4190
           (beats "y12_second3"), 16 frames after 4172.
           In shot 46 I could not find the old man "rolling in among them" on the sampled frames.
Expected:  - Every shot has a face; the hero is chest-up (brief).
           - Each "again" gets its own readable picture (meme plan G6; timing.md "a picture per fall").
           - Hits land 0-3 frames early.
           - No three shots running at the same size and angle (scorecard section 3).
Why:       This is the payoff of the whole story: the moment the rule is reread. Sound off on a phone, the viewer
           sees a boy holding an abacus three times and does not see the old man falling joyfully.
Evidence:  strip of frames 4016-4226; phone-size frames 4040 and 4200; first-view note [measured + seen]
Done when: at 270x480, in each of shots 42, 43 and 44:
           - the old man's face and the kind of roll can be named;
           - the three shots differ in size or angle;
           - each of the four "again" frames (4026/4072/4125/4172) has a picture change within 0-3 frames of it.
Suggestion (pick one):
           (a) Swap the depth: the old man mid-roll big in the foreground (chest-up or larger, laughing), and the boy
               small behind him clacking. Change the angle each time: low at the slope, top-down, side-on.
           (b) Keep the boy shot for one "again" only, and give the other two to the rolling man, with one villager
               reaction each, big enough to read.
           Also land the second jupan on 4172.
```

```
ID:        MAJ-05
Severity:  S1 Major          Kind: defect
Owner:     Artist A (jupan design, shots 10 and 60); Artist B (shots 21-23, 31-34)
Where:     the jupan in every count shot: 964-1023, 1963-2348, 3010-3347, 4009-4222, 5817-5935
Seen:      - Since the 12:25 redraw it is a 5-rod abacus with 1 upper and 4 lower beads. Years are on rods 0-1 and months
             on rods 3-4 as tens and units (mountain_cast.py, lines 29-33, "fallback ignored").
           - In the countdown (frames 2000/2210/2340 at 270x480) the frame is about 90 px wide and both ball hands
             cover its lower half. The three states cannot be told apart.
           - At full size, 2060 vs 2210 vs 2340 differ only in one or two beads near the beam.
           - At "TWICE?" (3255-3279) no bead change is visible. The planned "three MORE pushed up (six)", the arm's
             length and the rays do not show.
           - In the last flick (5852-5870) the hand covers the rod. The one bead going UP is not seen.
           - Even when legible, "11 months" in tens and units on a soroban cannot be decoded by a viewer.
           In code, the states y3m0, y2m11 and y2m10 match the narration by name. On screen, no viewer can check the
           count.
Expected:  The jupan is readable at 270x480 (lead decision 9, meme plan note 9), and the count it shows matches the
           narration.
Why:       - The jupan is the running device. Its last flick is the punch picture that answers frame 1.
           - Sound off, the countdown reads only as "hands on a box", and the final reversal does not read at all.
           - The shot list's own one-rod fallback was set True and then dropped.
Evidence:  phone-size frames 2000/2210/2340/3300/5880; crops of 1960/2060/2210/2340/3090/3170/3300; strip 5846-5900 [seen]
Done when: a viewer shown frames 2000, 2210, 2340 and 5900 at 270x480 can say which bead changed, and the counted beads
           are not covered by a hand at the frame each count is spoken.
Suggestion: (a) the one-rod fallback as specified (one rod of big beads, about 45% of frame width, months as part-steps),
           in a close insert for each flick; or (b) keep the 5-rod frame but cut to a top-down close-up of the
           units rod only, hands placed beside the rod, not over it.
```

## 5. Patterns

```
ID:        PAT-01
Severity:  S2 Minor (pattern)    Kind: defect
Owner:     Artist A (shot 6), Artist C (shot 55), Artist C (shot 38)
Where:     shot 6, 514-648 ("HIS FACE / WENT WHITE"); shot 55, 5360-5489 ("A / LAYOFF ... ONE CAREER"); shot 38,
           about 3684 ("AND")
Seen:      The caption band y 1290-1440 sits on the old man's pale hanbok (shot 6) and on the layoff woman's white coat
           (shot 55).
           Measured band median luminance:
           - shot 6: 175, 39% pale low-saturation pixels;
           - shot 55: 186, 27% pale;
           - shot 38: 228.
           The other 57 shots are at 73-145 and under 10% pale.
           The words stay readable at full size only because of the black outline.
Expected:  Brief: white text does not sit on white cloth.
Why:       White on white loses contrast on a phone in daylight. The outline is carrying the whole read.
Evidence:  band crops at 534, 580, 3620, 3684, 5364, 5440; per-shot band statistics [measured + seen]
Done when: in shots 6, 38 and 55 the band y 1290-1440 has median luminance under 150 with no white cloth behind the
           words. Move the figure up or out of the band, or put a dark shadowed field there.
```

## 6. Minors

```
ID: MIN-01   S2   Owner: Artist C (shot 45)
Where:     shot 45, frames 4222-4308
Seen:      A yellow straw hat (the farmer's design from shot 8) lies beside the old man's head at the top left, edge
           touching the frame. The old man wears his manggeon. No shot shows him with a hat.
Expected:  Cast: manggeon over the topknot, never off, no hat.
Why:       The viewer reads "his hat fell off". This is a prop he never had, and the brightest disc in the frame sits
           next to the laughing face at the payoff.
Evidence:  frames 4250 and 4260, full and phone size [seen]
Done when: no hat in shot 45, or the hat is shown on someone in an earlier shot and its reason reads in the frame.
```

```
ID: MIN-02   S2   Owner: Artist B (shot 37)
Where:     shot 37, frames 3489-3542 (quilt in flight) and 3543 (landed)
Seen:      In flight the quilt is a tan-brown sheet with a ruled grid pattern. It lands at 3543 as the persimmon-orange
           pile seen in every bed shot. The landing swap is a clean one-frame latch, +2 on "blanket", which is good.
Expected:  Quilt: warm persimmon orange, pattern-free (mountain_cast.py, quilt spec), the same in every shot.
Why:       The prop changes colour and pattern mid-shot.
Evidence:  strip of frames 3534-3549, every frame [seen]
Done when: the flying quilt matches the bed quilt's orange and has no grid.
```

```
ID: MIN-03   S2   Owner: Artist B (shot 27)
Where:     shot 27, frames 2639-2647
Seen:      The room light jumps from grey to warm in 2 frames (2639 to 2641) with no door movement seen. Then the boy
           fades in: he is half-transparent at 2645 and solid at 2647.
Expected:  Latch swaps only, with no cross-dissolves (brief). An entrance either has travel or is a cut.
Why:       He reads as a ghost for 4 frames.
Evidence:  strip of frames 2627-2649; fingerprint `cuts` lists a second hard change at 43.98 s, 10 frames after the
           2629 cut [measured + seen]
Done when: no frame shows the boy at partial opacity, and the door is seen opening, or the light change sits on a cut.
```

```
ID: MIN-04   S2   Owner: Artist A (shot 2); Choreographer
Where:     shot 2, frames 87-151
Seen:      The rigid falling drawing moves about 60 px down in 65 frames and hangs over the stone. The stick cartwheels
           on a frame-by-frame path, which is good.
Expected:  A seen fall is one rigid drawing leaving the frame, starting slow and speeding up (scorecard, exits).
Why:       The fall floats for a second.
Evidence:  strip of frames 87-147, every 5 frames [seen]
Done when: the body accelerates and leaves or reaches the bottom of the frame before 152.
```

```
ID: MIN-05   S2   Owner: Artist C (shot 58)
Where:     shot 58, frames 5680-5710, "start COUNTING" (5689)
Seen:      Mean luminance above the band rises from 109.7 to 112.0. There is no dim step.
Expected:  Shot list: "On 'counting' the grey light dims a step."
Evidence:  luminance per 3 frames, and a strip [measured]
Done when: a visible dim step of 8 or more luminance points lands at 5687-5689.
```

```
ID: MIN-06   S2   Owner: Editor
Where:     whole file
Seen:      0 of 105 caption phrases are two-line (tool: 1.8%, against reference 27-35%). Red words are on screen for
           6.2% of frames (reference 0.7-3.2%): TWICE? is held 92 frames, FALL 91 frames, FREE 77 frames.
Expected:  Scorecard section 1: two-line share 27-35%; red 0.7-3.2% of frames (tight style measures).
Done when: the two-line share is at least 20%, and red covers at most 3.5% of frames. For example, red only on the
           word's own spoken span, not the whole phrase hold.
```

```
ID: MIN-07   S2   Owner: Artist C (shot 50)
Where:     shot 50, 4832-4980
Seen:      The past self is drawn as the standing figure tipped back about 30 degrees against the bed, not lying flat
           under the quilt as listed.
Expected:  Shot list: flat under the quilt. Master judge: no standing figure turned into a lying pose.
Done when: a drawn lying or propped pose with the quilt over the body.
```

FYI, no action now:
- **Shot 10 and shot 51:** the red words "3" and "FREE" sit on a dark navy gradient over the old man's lower body. At phone size it reads as a navy coat; the model is a white or grey hanbok. A darker background would back the red without recolouring him. (S3)
- **Shot 12:** the guardian posts named in the shot list are not in frame. Respect is not affected.
- **Shot 48:** he stands behind the stream's washing stones, so "the same stone in the same place" is not identifiable.
- **Period:** the 1-and-4 bead layout is the modern Japanese soroban form. Older Korean jupan were usually 2-and-5 or 1-and-5. Worth a factsheet line.

## 7. Preferences (S3)

1. Shot 39: he falls "backward", but the lying drawing has him on his side, facing the lens.
2. Shot 4: the "flat" swap at 333 is 3 frames after the vowel at 330. It is inside the limit, but one frame earlier would hit harder.

## 8. What works and must be kept

- **Every cut lands on the first frame of its word:** 60 of 60 shot starts are 0-2 frames after the word start in words.json (checked by code). 3430 is kept by decision.
- **Countdown flicks:** they land at 1976, 2122 and 2272, within 0-1 frames of target. The shot is locked and deadpan, and the faces stay straight. **It does not mock him** (answer to meme plan line 237).
- **"blanket":** the quilt lands at 3543 (+2) as a clean latch, with the boy buried and one hand holding the jupan up. This is the strongest sound-off gag in the file. Keep it exactly.
- **"wide":** the cut at 3430 to the upright drawing, then the eye swap at 3438 (+2), with the pink cheeks back. Clear and well staged.
- **"laughing":** the cut at 4222 to the top-down snow angel with grass stains rhymes with the countdown's top-down frame. Keep the rhyme. Remove only the hat.
- **"FALL":** the rigid plank tilt from 3736 lands lying by 3744. The red word sits on a dark green hillside.
- **Grade:** no shot has a raised black point, a flat range or tinted shadows (per-shot test on the mid frame, above the band). Colour strength is 36, in range.
- **Red words on cool or dark fields:** 3 (navy), TWICE? (dark grey-brown floor, readable at phone size), FALL (dark green), CRUSH (dark navy), FREE (navy).
- **Source tags:** "A Korean folktale" 0-260, "Gross, 1998" slides in at 4579-4580 and out after 4798, "Crum et al., 2013" in at 4832-4836 and out by about 5040-5050. All are within a few frames of the sheet.
- **Respect:** the cairn in shot 8 is shown straight. The farmer holds a stone with a grave face, and the sacred tree's cloth strips are intact. No villager mocks anyone.
- **Overclaims:**
  - The diagnosis letter is blank, and both figures share it and the wristband.
  - The walking woman (shot 54) still wears the wristband and is not shown cured.
  - The layoff stall shows starting, not success figures.
  - No on-screen words claim anything beyond the narration.
- **Continuity:** the old man has the manggeon and topknot in every shot I sampled, with no hat on his head. The boy's red accent is kept, and the grown boy wears a topknot. The bed quilt is orange in every bed shot.

## 9. Measurements (fingerprint `check` and `flash`, and my own scripts)

| Item | Reference | Ours | Verdict |
|---|---|---|---|
| Format | 1080x1920, 60, H.264 High, yuv420p, bt709 | same, 6121 frames | pass |
| Cuts a minute / typical shot | 7.6-16.1 / 3.6-8.3 s | 33.5 / 1.6 s | out; user rule (about 2 s shots). Not a fault |
| First cut | 1.2-9.1 s | 1.4 s | in |
| Frames fully still | 9-21% | 60.9% | out. My own test above the band finds only shots 21-23 (planned deadpan) and the end card still; the longest still run in story shots is 29 frames. Read as slow drift below the tool's threshold. FYI |
| Picture changing per moving frame | 3.6-5.8% | 2.9% | out: little moves at once. FYI |
| Colour strength / brightness | 23-43 / 48-65 | 36 / 47.6 | in / edge |
| Flat colour, dark line | 70-80%, 4-23% | 73.1%, 22.5% | in |
| Captions: frames, cap height, top | 94-99%, 42, 1321 | 94.4%, 41, 1321 | in / edge / in |
| Two-line captions | 27-35% | 1.8% | out, MIN-06 |
| Red caption frames | 0.7-3.2% | 6.2% | out, MIN-06 |
| Loudness / true peak / range | -14 target / <= -1.5 / | -14.0 / -1.7 / 2.9 LU | pass / pass / out, expected (voice only) |
| Longest silent gap | | 1.3 s | P7 is 1.2 s by lead decision 4. Not a fault |
| Flashes (worst second) | limit 3 | 1 | pass (luminance only) |
| Black frames, identical runs | 0 | 0; longest identical run 2 frames | pass |
| Cut vs word start | 0-2 f after | 60 of 60 | pass |
| Caption words and frames vs words.json | exact | 257 of 257 | pass |

## 10. What I checked and how

- **First view:** contact sheets at 1 frame in 30, through the whole file.
- **Tool runs:** fingerprint `check`, `flash` and `cuts`.
- **Code checks:**
  - all shot starts against words.json;
  - captions.json against words.json;
  - caption-band paleness for every shot (1 frame in 6);
  - grade on every shot's mid frame;
  - per-shot stillness;
  - tag edges.
- **Frame strips:** trip, rolled, flat, white, 3, countdown flicks, twice, wide, quilt (every frame), fall, the four agains, laughing, counting, last again, shot 2, and the shot 27 entrance.
- **Crops:** caption band, jupan, coat colour, continuity frames, the shrine, the modern figures, CRUSH.
- **Phone size:** 270x480 for 8 frames.

## 11. What I did not check, and why

- **Sound was not listened to:** voice, delivery, the stress choices and joke timing by ear.
- **Not every frame was seen:** the file was sampled at 1 in 30, plus the strips above.
- **No reference comparisons:** no side-by-side `pair` against reference frames, and no reference catalogue trace check on the gags (the shot list's `trace_check` was taken as is).
- **Packaging, title and cover** were not reviewed.
- **Not read:** RULEBOOK.md (including its dog_farmer lessons), by the user's standing rule that the old rule book is not used. The task asked for it, so this is a conflict for the lead to settle.
- **Script:** the captions were checked against words.json, not against the Writer's script text.
- **Not tested:** red flashes, area flash and patterns.
- **Not verified by eye:** the old man's shaking in shot 12.

## 12. Questions for the lead or user

1. **RULEBOOK.md:** the task asked me to read it. The Critic's standing user rule says the old rule book is not used. Which holds?
2. **The jupan:** was the 12:25 redraw ("fallback ignored") meant to override lead decision 9's readability test? MAJ-05 stands either way, because the viewer effect is the same.
