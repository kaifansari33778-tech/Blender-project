# REVIEW: genius_habits / rough reel v1 (build/out/genius_v1.mp4) / Review 2 of 2, full gate

Goal of the piece: five "genius" habits, counted down on a string of fairy lights, done by a boy while his cat quietly does all five better. The payoff is that "the friend who does all five" is the cat. Told in the user's voice, in our Historically look, and true to the fact sheet's hedges.

**VERDICT: STOP.** There is one blocker: a black bar across the top of shot 12 (Artist A). It is cheap to fix. Once it is fixed the verdict is **SEND BACK**, for 8 majors: 1 for A, 4 for B, 3 for C. Each fix is a re-render of single shots, not a rebuild. After that the makers check their own fixes against each "Done when" test. There is no third review.

Sound was measured, not listened to.

---

## 1. First view (contact sheet of the middle frame of all 43 shots, before any stepping)

`build/out/review/sheet_first_view.jpg`

What I understood: a boy is asleep on his desk while a cat stares at us. "Number five": he talks to himself, a neighbour across the alley stares and draws the curtain, and he finds his keys in a heap. Two of him appear. "Number four": the messy room, a cat on top of a clothes mountain, the cat pushing papers off the desk, a stack of drawings, and a tidy room inside his head. "Number three": up late with his phone, the block's windows go dark, an owl at the window. "Number two": overthinking a text, clones of him round the bed, then face-down. "Number one": stuck at a party, the hood pulled shut, home on the sofa, the friends leave and he is happy alone. Then the outro, the cat on the clothes chair at night, and the UNLEARN card. The light-bulb counter reads as a running device.

Where I got lost:
- **Shot 11:** I saw a boy lying in clutter. I did not see the "clean patch shaped like him".
- **Shot 18:** the pillow behind his head read as two big white ears. I could not find the cat's face.
- **Shot 21:** the owl landing with its wings spread read as a turkey.
- **Shot 29:** the dew drop sits on his blurred forehead. I read it as a bead on his face.
- **Shot 32:** the closed hood shows one eye, not a nose.
- **Shots 38-41:** the bedroom is purple. In shots 1-13 it was beige-pink, so I took it for another room.
- **Shot 23:** the cat stands in the middle of the floor. I did not read "frozen half in, half out of the doorway".

---

## 3. Blocker

### FILE-01: S0 Blocker. Kind: defect. Owner: Artist A (shot 12 set), with the Choreographer's camera tilt.
- **Where:** shot 12, frames 1171-1234 (19.52-20.57 s). It starts partly at 1161.
- **Seen:** during the tilt up the clothes mountain, a pure-black band about 105 px tall covers the top of the frame. Rows 0-100 are at value 0 on frame 1200.
- **Expected:** picture on every pixel. "Black or missing frames" is S0 in CRITIC.md, and crab_pulls FILE-01 set the precedent: a partly black picture is a blocker.
- **Why:** it reads as a render tear on the cat's "conqueror" picture, the shot that sets up the final payoff.
- **Evidence:** measured. A scan of pure-black rows over every frame: 5% of rows black on frames 1174-1234. Seen on `strip_s12_s16end.jpg` (frames 1173-1233) and in the full-size frame 1200.
- **Done when:** the same scan finds no frame before 4233 with more than 3% pure-black rows, except the planned dark frames 1699-1711 (see EDIT-01).
- **Suggestion:** draw the set taller than the frame by the tilt's travel plus 10%, or stop the tilt about 110 px sooner.
- **Lesson (Artist guide):** any shot with a camera tilt or push needs over-scan. Run the black-rows scan on every part before the join.

Checked and not counted as faults:
- Shot 9's bottom 85 px (values 6-7) is the drawn floor crushed by the grade.
- Shot 23's top (values 8-11) is the drawn ceiling.

---

## Notes per artist (majors first, then minors)

### Artist A: shots 1-13

**GAG-A1: S1. Shot 11, frames 1034-1160. "The only clean patch is shaped like him" does not read.**
- **Seen:** top-down, he lies starfished on the clutter. Papers and clothes run right up to his outline on every side, with no bare floor around him, so no clean silhouette is visible. The cat's head in the basket (top right, from about frame 1100) is about 25 px at phone size.
- **Expected:** the shot list's gag, readable sound-off in 1.5 s (rubric R).
- **Why:** "your room is a mess" gets a plain picture of a mess, and the joke is lost.
- **Evidence:** seen on `shots_11-15.jpg` and in crop 1100 of `crop_gags_B.jpg`.
- **Done when:** at 240 px wide, frame 1130 shows bare floorboards in a him-shaped outline at least 15 px wider than his body all round, and he lies inside it.
- **Suggestions:**
  - He rolls out on "mess" and shows the clean outline left behind.
  - Or a slow push-out from his face to reveal the outline.

**Minors and preferences (A)**
- **S2, shot 1 (frames 50-94), the pen push:** the pen is about 6 px at phone size, and the cat's paw is not clearly on it. The cat's stare into the lens reads well; the crime does not.
  - Done when: the pen is at least 3% of the frame's height and visibly moves under the paw before frame 108.
- **S2, shot 7 (frames 622-708):** "the arm goes in to the elbow" is not seen. The arm is hidden, and only the eyes narrow (frame 671). The cat's jaw chatter at the pigeon is not visible at phone size.
  - Done when: the forearm is visibly buried in the heap on "focus" (frame 661), and the cat's mouth opens and closes at least twice.
- **S3, shot 4:** the plan says he "paces in profile". He stands still in three-quarter back view, and only his hand moves. It reads fine as "talking to himself".

### Artist B: shots 14-27 and 42

**MOT-B1: S1 pattern. Lifeless holds in B's shots (also C's shots 29, 33 and 38).**
- **Seen:** with the caption band and the tag strip masked out, the fraction of frames where the picture does not change at all is high:

  | Shot | Still frames |
  |---|---|
  | 15 | 84% |
  | 16 | 80% |
  | 18 | 93% |
  | 19 | 84% |
  | 22 | 89% |
  | 29 (C) | 86% |
  | 33 (C) | 84% |
  | 38 (C) | 88% |

  - Shot 16 is fully frozen for 76 frames (1606-1681, 1.27 s), with the "flying mess" hanging motionless in the air.
  - Shot 18 is frozen for 67 frames (1808-1874).
  - Artist A's shots are 0-46% still (drift and idles).
- **Expected:** frames fully still 9-21% (scorecard). "Frozen over 1.2 s with no reason" is S1. Holds stay alive with blinks, breathing and drift.
- **Why:** the night half of the video reads as slides. The whole film measures 76% fully still.
- **Evidence:** measured (frame-difference scan, band masked). Seen on `shots_16-20.jpg` and `shots_21-25.jpg`.
- **Done when:**
  - No shot has a fully still run longer than 40 frames outside the end card.
  - Shot 16's papers and socks move (drift or spin) through frames 1606-1684.
  - Each of the listed shots is under 60% still.

**LOOK-B1: S1. Shots 18-26 are far darker than the reference, and the lower 40% of the frame is empty.**
- **Seen:**
  - Mean brightness is 18-22 in shots 18-26. The reference is 48-65, and A's shots are 44-57.
  - In shots 18, 20, 22, 24 and 27 the hero sits in the top half. Everything below the caption band is a flat dark blanket or dresser front.
  - The B frame beside crab_pulls frame 37.9 s (`pairs.jpg`, top) shows the gap: crab has a back-lit window, a rim and figures down to the bottom edge. Ours is a dark room with a lamp-lit face.
- **Expected:** night is told with a light source and a rim, not by lowering the whole frame (ARTIST.md; the approved grade has deep blacks but readable mid-tones). Historically staging uses big chest-up figures that fill the frame.
- **Why:** on a phone, 9 seconds of near-black frames with small figures is where viewers swipe.
- **Evidence:** measured. Brightness per shot, plus the whole-film brightness of 40.5 against 48.3-65.2 and dark line and black at 35.5% against a reference top of 23.2%. Seen on the pair.
- **Done when:**
  - Shots 18-26 each measure brightness of 30 or more, with a visible warm source (lamp, phone or window) and a rim on the hero.
  - No frame in 18-27 has more than 30% of its height below y 1440 as an empty single-tone area.

**MODEL-B1: S1. The cat is off-model in B's shots.**
- **Seen:**
  - A's cat (shots 1-13) is orange with a white chest and muzzle, round eyes and soft white paws.
  - In B's shots 23, 24 and 42 it is a long-bodied tabby with block-shaped stick legs, like a wooden toy.
  - In shot 18 it is a red-striped lump seen from behind, with no face.
  - C's cat (30, 33) is round and orange again.
- **Expected:** the same character every time. The cat is the hero of the payoff.
- **Why:** the twist "the friend who does all five is the cat" needs one recognisable cat. Shot 42, the payoff picture, uses the off-model version.
- **Evidence:** seen in `crop_hero_cat_models.jpg` (frames 60 and 640 are A; 2500 and 4170 are B; 3014 is C) and in `pairs.jpg`.
- **Done when:** the cat in 18, 23, 24 and 42 matches A's model sheet (white chest and muzzle, round paws, head-to-body ratio within 10%), checked side by side with frame 60.

**GAG-B1: S1. Shot 18, frames 1783-1935. "He and the cat are both wide awake" does not read.**
- **Seen:**
  - The cat is seen from behind, bottom right, with no eyes, so the "huge pupils" are not shown.
  - A white pillow behind his head, the same tone as his face, reads as two big ears.
  - The time card "1:07 AM" (from about frame 1892) is good.
- **Expected:** both faces readable at 240 px, eyes wide (rubric R).
- **Evidence:** crop 1859 in `crop_gags_B.jpg`.
- **Done when:**
  - At 240 px, frame 1900 shows the cat's face with large round pupils, turned to the lens or to the phone.
  - The pillow is a different value from his face and does not touch the head's outline on both sides.

**Minors (B)**
- **S2, shot 23 (frames 2389-2443):** the cat stands in front of the door, not half in and half out. No lifted paw reads. The bulb flicker itself works (lit at 2420, off at 2428, lit at 2436).
  - Done when: the door frame visibly cuts the cat's body in two on frame 2420.
- **S2, shot 24 (frame 2500):** the cat sits behind his shoulder with its legs hanging in the air and no floor under it, against the "grounded" rule. The question: is it on something?
  - Done when: its paws touch a drawn surface with a contact shadow.
- **S2, shot 21 (frames 2183-2184):** the owl swaps from wings spread to folded on one frame, and the folded body reads as feathered trousers. Spread out, it reads as a turkey (tail-fan shapes).
  - Done when: the spread wings are a broad owl wing, not a fan, and the folded owl has the round tawny-owl body with the wings closed at its sides.
- **S2, shot 26 (frames 2686-2759):** the clones pop in one by one (good), but they are cut by the left and right frame edges (frame 2695 at the right edge) and overlap into a grid. The skeleton, the best ending, is about 12 px at phone size.
  - Done when: all 10 are inside the frame, and the skeleton is at least 6% of the frame's height and not overlapped.
- **S2, shot 42 (frames 4157-4177):** the cat "chatters at the owl", but its head faces screen left while the owl is on the right sill.
  - Done when: the cat's head and eyeline point at the owl until it turns to the lens.
- **S2, shot 19 (frames 1936-2081):** a street-lamp head sits in the caption band, touching "YOUR" (crop 2000).
  - Done when: nothing bright is inside y 1290-1440 within 40 px of a caption word.
- **S3, shot 16 push (frames 1684-1711):** see EDIT-01. Twelve frames of near-flat white ear, then 13 frames of dark. A shorter dark (6-8 frames), or going into the ear canal's shadow, would carry "inside" better.

### Artist C: shots 28-41

**LOOK-C1: S1. The bedroom changes colour across artists, and C's darks are cold violet.**
- **Seen:**
  - The desk and bulb room in shots 38-41 has purple walls.
  - The same bedroom is beige-pink stripes in A's shots (4, 9) and C's own shots 28-30, and brown wood in B's shots (18-26).
  - Dark-tone b is -5.5 to -9.0 in shots 31, 37 and 39-41 (cold violet shadows). Dark-tone a is up to +30 in shot 37 (magenta).
  - Colour strength for the film is 50.6, against a reference top of 42.6.
- **Expected:** one room design; the approved grade's warm shadows (memory: colour grade like the reference); colour strength 23-43.
- **Why:** the sincere close happens in what reads as a different room, which weakens "you think better in silence" at home.
- **Evidence:** measured (Lab means of the darkest 25% of each shot). Seen in `pairs.jpg` (bottom: shot 38 against shot 4).
- **Done when:**
  - Shots 38-41 use the A/C-28 bedroom wall colour.
  - Dark b is 0 to +6 in every C shot.
  - The film's colour strength is 43 or less.

**GAG-C1: S1. Shot 34, frames 3465-3508. The first friend leaves 34 frames late.**
- **Seen:** "smarter" is at frame 3465. The bald friend first moves toward the door at 3499, 0.57 s later, and he is small and behind the hero.
- **Expected:** a change within 6 frames of its word (table, S1 when more than 6 late). The plan has the swap 1 frame after the stressed word.
- **Evidence:** seen on `strip_gag_timing.jpg`, row 1.
- **Done when:** the friend's first wave frame is between 3466 and 3471, and the wave hand is at least 4% of the frame's height.

**Minors (C)**
- **S2, shot 32 (frames 3232-3275):** the closed hood opening is drawn as an almond with a dark centre and "< >" marks, so it reads as one eye (crop 3240), not "only his nose out".
  - Done when: the opening shows a nose shape (and no eye) at 240 px.
  - Whether to keep the eye is a question. If you keep it, it needs a joke reason; otherwise it is a misread.
- **S2, shots 38 and 41 (frames 3752-3869 and 4068-4156):** the pencil "behind the ear" is drawn across the cheek and points into the face (crop 3760). It reads as a pencil stuck in his face.
  - Done when: the pencil sits behind the ear outline and does not cross the face.
- **S2, shot 29 (frames 2890-3004):** the dew drop sits on his blurred forehead. On a sincere line it reads as a bead or a third eye.
  - Done when: the drop and thread sit clear of his face, against the dark window glass, with at least 60 px of glass around the drop.
- **S2, shot 33 (frames 3276-3382):** "they share a slow blink" cannot be seen, because the cat is curled with its face hidden. The bulb charging (frames 3330-3352) reads well.
  - Done when: the cat's eyes are visible and close over at least 8 frames.
- **S2, shot 35, source tag (frames 3509-3569):** "Li & Kanazawa, 2016" is on in shots 34 and 36 but off in 35, so it blinks off for 1 s mid-claim. The fact sheet window is 57.72-62.64 s. This note is for the Editor and Artist C.
  - Done when: the tag is on continuously from frame 3463 to frame 3673 or later.
- **S2, shots 34 and 36:** the friends' faces come within 20 px of the caption band ("FOUND" at frame 3437, "WITH" at frame 3570, the redhead's chin).
  - Done when: no face is inside y 1270-1440.

### Editor and file

**EDIT-01: FYI / judged, not a fault. Shot 16 into 17, frames 1699-1711. Blackdetect flags 28.37-28.53 s.**
- **Seen:** a planned push into the ear, then 13 frames of very dark purple (not pure black, so it does not count as black rows), then a cut to the tidy room on "inside".
- **Judgement:** this is the planned "into his head" transition. It lasts 0.22 s, with one whole-frame flash in that second (limit 3). It is not a defect.
- **To do:** add it to the check's list of planned holds, so the file gate reads PASS. The shortening is the S3 preference above.
- Freeze 4233-4334 is the planned end card. Accepted.

---

## Gags at phone size (acted, reading, timing): summary

| Shot | Beat | Reads at 240 px | Change against its word |
|---|---|---|---|
| 1 | cat's stare and pen push | stare yes, pen no | n/a |
| 2 | paw on his head | yes | n/a |
| 5 | neighbour draws the curtain | yes | frames 494-506, after "strange"; a clean beat |
| 6 | picture-only key bubble | yes | 574 on "talking" (564), +10 |
| 8 | keys burst up | yes | 746 on "faster" (745), +1 |
| 9 | second him slides in | yes; the point at each other on "stereo" is not seen | lands 878 on "thinking" (868), +10 |
| 10 | sock glows orange | yes | about 992-999 on "four" (988) |
| 11 | clean patch | **no** (GAG-A1) | |
| 13 | cat sweeps the papers, eye contact held | yes | |
| 16-17 | push into the head, tidy room | yes | push starts 1684 on "ideas" (1681) |
| 18 | both awake | **no** (GAG-B1) | |
| 19 | windows go dark | yes | |
| 20 | cat zoomie | yes, 15 frames | on the cut, "wakes" |
| 22 | puzzle page, owl's head turn | partly; the mutual nod is not seen | |
| 25 | send, then regret | yes | about 2600, "text" (2595) |
| 26 | ten clones and a skeleton | the many-of-him reads; the skeleton does not (S2) | one by one from 2686 |
| 30 | bulb 5 stays dark | yes (4 lit, 1 dark) | |
| 32 | hood pulled shut | the action yes, the face reads as an eye | 3221-3232 on "drain" (3224) |
| 33 | bulb charges | yes | about 3330 on "charges" (3316) |
| 34-36 | friends leave, alone and beaming | 36 yes; 34 late (GAG-C1) | |
| 39 | five lit bulbs | yes | hand up 3913 on "many" (3909) |
| 42 | the cat is the friend | yes, but off-model (MODEL-B1) | turns to the lens at about 4187 on "five" (4177), +10 |

The sincere lines are clean: shots 28, 37 and 38 carry no gag. Shot 29's dew drop is the only picture that muddies one (S2 above).

---

## 8. What works and must stay

- **The light-bulb countdown.** One bulb lit at "Number five" (frame 333). At "Number one" 4 are lit and 1 stays dark (3014). It charges like a battery on "charges" (3330-3352), and all 5 are lit for "how many did you get?" (3920). It reads in every use and pays off. Keep the bulb design and the counts.
- **Shot 5's curtain draw** (frames 494-506): clean, quick and funny.
- **Shot 13:** the cat pushes the papers off one, three, then a stack, holding eye contact. The best acted cat beat.
- **Shot 8's key burst** lands 1 frame after "faster", with a smug settle.
- **Shot 19's windows going dark one by one**, and shot 17's tidy room inside his head (labelled shelves, the WORRIES bin).
- **The hero is on-model across all three artists:** round eyes, black tuft, teal hoodie with mustard strings, ball hands (`crop_hero_cat_models.jpg`, frames 333, 2512 and 3446). Keep him exactly as he is.
- **Shot 32's drawstring pull** on "drain", and **shot 36's** beaming, eyes shut, cup raised to no one.
- **Captions:**
  - All 187 caption words match words.json, with 0 frames' difference.
  - The top is at y 1321.
  - 5 words are red, within the 3-6 rule.
  - Caption text is hidden from frame 4233.
- **Source tags:** names and years match factsheet.md, and the overthinking line correctly has no tag.
- **Cover** (`cover.png`): the hero is front right and the cat behind and bigger; the title is plain and low. It follows the cover rule.
- **The file** (table below).

---

## 9. Measurements: item | reference | ours | verdict

| Item | Reference | Ours | Verdict |
|---|---|---|---|
| File | 1080x1920, 60 fps CFR, H.264 High, yuv420p, bt709 | the same; 4383 frames, 73.05 s; full decode clean | pass |
| Black / partly black frames | none | blackdetect: frames 1699-1711, the planned transition (EDIT-01); 5% black rows on frames 1171-1234 (FILE-01) | **fail (FILE-01)** |
| Whole-frame flashes, worst second | 3 or fewer | 1 (at 28.3 s) | pass |
| Loudness / true peak / loudness range | -14 ±0.5 / -1.5 or lower / under 3 | -14.0 / -2.5 / 2.1 | pass |
| Longest silent gap | 0.9 s (our rule) | 0.7 s | pass |
| Cuts a minute / typical shot | 7.6-16.1 / 3.6-8.3 s | 37.8 / 1.5 s | out, by design (user rule: about 2 s a shot); FYI |
| Frames fully still | 9-21% | 76% (band masked: B and C shots 80-93%) | **out (MOT-B1)** |
| Brightness | 48-65 | 40.5 (B shots 18-26: 18-22) | **out (LOOK-B1)** |
| Colour strength | 23-43 | 50.6 | **out (LOOK-C1)** |
| Dark line and black | 3.5-23 | 35.5% | out; the B night shots |
| Flat colour | 70-80% | 75.7% | in range |
| Caption capital height / top | 42 / 1321 | 41 / 1321 | pass |
| Two-line captions | 27-35% | 13.9% | out; a loose measure, FYI |
| Red caption words | 3-6 words (our rule) | 5 words (8.9% of frames) | pass by our rule |
| Source tags against the fact sheet | 4 tags, no tag on #2 | 4 correct, none on #2; Li & Kanazawa gap in shot 35 | minor |

---

## 10. What I checked and how

- **First view:** a 44-frame sheet (the middle frame of every shot plus the end card).
- **Every shot:** 8 frames each on 9 sheets (`shots_*.jpg`), with the caption band drawn on.
- **Whole film, by code:**
  - frame-to-frame change (pops inside shots);
  - pure-black rows (any frame with more than 3% black rows);
  - per-shot brightness, saturation and dark-tone Lab;
  - stillness with the caption band and tag strip masked.
- **Motion strips:** at 2-6 frame steps for shots 1, 4, 5, 8, 9, 12, 16-17, 21, 26, 34 and 36 (`strip_*.jpg`).
- **Captions:** all 187 words compared by code with words.json; band collisions checked on the sheets.
- **Full-size crops:**
  - hero and cat across the artists;
  - the bulb counts (333, 3014, 3330, 3920, 4110, 4170);
  - gag frames 1100, 1859, 2000, 2160, 2190, 2720, 2950, 3150, 3240 and 3760.
- **Side by side:** a B frame against crab_pulls_final at 37.9 s, and C shot 38 against A shot 4 (`pairs.jpg`).
- **Tools:** fingerprint `check` and `flash`, plus genius_v1.check.txt.
- **Text and cover:** factsheet.md and the tag windows, the packaging.md title line (71 characters, under 90), and the cover thumbnail.

## 11. What I did not check, and why

- **Sound:** measured, not listened to. Voice, pronunciation and pause timing need the user's ear.
- **Not every frame was stepped through.** Shots 2, 3, 6, 10, 14, 15, 20, 22, 25, 27, 28, 30, 31, 37 and 39-41 were seen only on the 8-frame sheets and in the change scan.
- **Gags were not re-scored** on the full 10-point rubric. That is Review 1's job. This pass judged acting, reading at phone size and landing only.
- **The safe zone under the app's buttons** was not checked against a real phone screenshot (a known gap).
- **Traces:** the catalogue was not re-searched. Nothing on screen looked like a reference layout, but this was not verified row by row.
- **The Instagram caption and description** were skimmed for hedges only.

## 12. Questions for the user

1. The end card reads "FOLLOW FOR MORE STORIES LIKE THIS" (the crab_pulls card), while the narration says "Follow Unlearn for more like this". Keep the card as it is?
2. Shot 32's closed hood shows a single eye. Is that a joke you want, or should it be the nose as planned?

## 13. Line for the stage owner's guide (blocker)

- **Artist / Choreographer:** every tilt, pan or push needs the set drawn beyond the frame by its travel. Before the join, scan each part for pure-black rows (more than 3% of rows in any frame fails).

Sheets: `video/genius_habits/build/out/review/` (sheet_first_view.jpg, shots_01-05 ... shots_41-end.jpg, strip_s12_s16end.jpg, strip_motion_checks.jpg, strip_gag_timing.jpg, crop_hero_cat_models.jpg, crop_gags_B.jpg, crop_gags_C.jpg, crop_bulbs.jpg, pairs.jpg, check.txt, flash.txt).
