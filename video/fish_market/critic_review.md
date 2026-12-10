# Critic review: fish_market v1, final file (gate)

REVIEW   final file / fish_market_v1.mp4 (1080x1920, 60 fps, 3348 f, 55.8 s) / gate, review 2 of 2
Goal: a 56 s Unlearn Short where a hoodie-wearing young man carries his "MY 5-YEAR PLAN" through a fish market, a perfume shop, a café of complainers and a workshop of builders, and the notebook picks up every room's smell, so the lesson lands: the people next to you write your plan.

**Sound was measured, not listened to.**

## VERDICT: SEND BACK

No blockers found in what I checked. There are 7 majors (S1). Below them are minors, and the minors repeat often enough that the hands and props in the caption band count as one major pattern. The piece is not mediocre: the notebook as a running device is clearly better than acceptable (see section 8). The makers fix these items and check them by each note's "done when" test. There is no third review.

Already decided and not raised again: the 1.2 s beat after "sticks." (2392); the single Mas & Moretti tag over 1932-2220; B's fixes to shot 7 (625/645 face mostly hair) and shot 13 (hero a sliver at the left edge); B re-baking sleeves.

Batches: A = shots 1-4, 24. B = 5-15, 30. C = 16-23, 25-29, 31.

---

## 1. First view (contact sheet of 40 even frames, read once before stepping)

I understood the story in order: statue hero at the fish market, then still there at night, then the stink at home (dog, mum), then the perfume ambush, the price, and the colleagues sniffing. After that come the two doors and the tug-of-war, then the grey café, where he becomes the 4th slump. The warm workshop follows, where he becomes a builder; the tinkerer smells fish on the plan, then the quiet ending, a newcomer in his old pose, and the card. I paused at 23.0 s (hands under the caption), at 42.5 s (the top-down arms look wrong) and at 41-52 s (the whole end turns brown and hazy). The story reads with the sound off.

## 2. Old notes

This is the first review of the built file. The pre-production review notes were not re-tested one by one.

---

## 3. Blockers

None found in what I checked.

## 4. Majors (S1)

### GRADE-01: lifted brown blacks in shots 24, 25, 28 (and edge in 29, 30)
- Severity: S1 Major (pattern). Kind: defect. Owner: A (24), C (25, 28, 29), B (30).
- Where: shot 24 f2301-2440 (the payoff), shot 25 f2441-2520, shot 28 f2693-2792. Edge: shot 29 f2793-2922 and shot 30 f2923-3046.
- Seen: the darkest pixels are mid brown, not near-black. Measured on full-res mid frames, with the caption band and tag row left out:

  | Shot | 0.5th percentile luma | Mean of darkest 2% (R, G, B) |
  |---|---|---|
  | 23 (neighbour) | 10.4 | 19, 11, 8 |
  | 24 | 36.9 | 52, 35, 33 |
  | 25 | 35.2 | 56, 34, 28 |
  | 26 (neighbour) | 11.0 | 19, 10, 8 |
  | 28 | 33.8 | 53, 34, 25 |

  The 1st percentile per frame (108x192 scan) runs 49-60 in shot 24, 50-53 in 25, 49-52 in 28, against 15-25 in shots 20-23, 26 and 31. On the contact sheet the outlines in 24, 25 and 28 read soft and brown, and the frame looks fogged next to its neighbours. The black level pulses 23 -> 24 -> 25 -> 26 -> 27 -> 28 (p1 about 22, 55, 51, 15, 25, 50).
- Expected: skill grade rule: clamp the black point at .05 (about 13/255) or lower, deep warm blacks, no "orange into brown". Master judge 6: black point about 3.
- Why: the payoff gag (24) and the moral picture (28) are the two frames that most need punch. They are the flattest in the video, and the fog flickers on and off from shot to shot.
- Evidence: measured (numbers above, `grade.py`), and seen (grade_cmp: f1978, 2371, 2481, 2743, 2858).
- Done when: the 0.5th-percentile luma is 13 or lower in every shot 24-31, outside the caption band, and the darkest 2% of each of 24, 25 and 28 measure under 20 on every channel.
- Suggestion: the haze and glow pass is lifting the floor. Clamp after the light pass, or cut the haze opacity in these three places. Do not darken the mid-tones to compensate.
- Lesson: measure p0.5 luma on every shot's cached frames before the join, not only on the bright ones.

### MOT-01: shot 14, the sunbeam switches off for 8 frames and back on
- Severity: S1 Major. Kind: defect. Owner: B.
- Where: shot 14, f1417-1424 (24.3-24.4 s).
- Seen: the gold sunbeam lands at f1401 (whole-frame mean luma 104 -> 124). It drops to 104 at f1417 and goes back to 124 at f1425. It fades out only at f1431-1438, when the blind bar drops. The hero's small hopeful smile toggles with it: smile at 1416, flat at 1418-1424, smile at 1426, flat at 1440. Nothing in beats_full.json is keyed at 1417: the complainers' squint_up holds at blend 1 from 1407 until the blind_tug pair at 1425-1426.
- Expected: "a limb or prop pops with no cause" (gate 4). One state per beat. The light should go only when the blind comes down.
- Why: a light blinking off and on reads as a render glitch, and it gives away the blind gag 9 frames early.
- Evidence: measured (per-frame mean luma 1390-1455), and seen (sh14 strip: f1400, 1416, 1418, 1424, 1426, 1440).
- Done when: mean luma stays within 2 levels of its value over f1401-1430, and only falls during the bar drop (1431 on). The hero's face does not change between 1407 and 1430.
- Suggestion: probably a cached state at blend 1 missing the beam layer. Re-render the whole shot from the corrected state.

### MOT-02: shot 7, "the clam" lands 8 frames after the stressed vowel of "closed"
- Severity: S1 Major. Kind: defect. Owner: B (same drawing B is already redoing at 625).
- Where: shot 7, f617 -> f625.
- Seen: "closed" starts at f615 and its vowel is at f617 (timing.md). From 616 to 624 the hero still holds the bottle up reading the price. The wallet-clam drawing appears at f625-626 (beats: step to 0 at 624, blend 1.06 at 626, 0.5 crossing 624.9). The video confirms a hard picture change at 625.
- Expected: jokes land S+1 (f618). The skill and the choreographer rule: never more than 6 frames late.
- Why: the punch drawing arrives after the word is half over, and the caption "CLOSED" has already been on screen for 10 frames. The joke reads as late.
- Evidence: measured (beats crossing, cut detector hit at 625), and seen (sh7clam strip: f612-630).
- Done when: the clam drawing is on screen at f618 (or f617-619). Check with a 60 fps strip of 612-630.
- Suggestion: since B is replacing the 625/645 drawing anyway, key the new clam on 617/618 in the same pass.

### CONT-01: the builder look's rolled sleeves flip between shots 18 and 31
- Severity: S1 Major (pattern, continuity). Kind: defect. Owner: C (18, 19, 24*, 25, 29), A (24), B (30, may be covered by B's sleeve re-bake).
- Where: shots 18-31.
- Seen (sleeves sheet, f1763-3118):

  | State | Shots |
  |---|---|
  | Mustard sleeve down to the ball hand | 18, 19, 24, 25, 29, 30 |
  | White forearm with a mustard cuff (rolled) | 20, 21, 22, 26, 27, 28, 31 |

- Expected: shotlist "MATCH: look 'builder' from here (18) to the end (goggles, rolled sleeves, pencil)". Shot 21 is the gag where he rolls his second sleeve like the tinkerer. After 21 both sleeves stay rolled.
- Why: the costume changes back and forth six times in 26 s, which makes shot 21's sleeve-copy gag meaningless. The user's standing complaint is "the character is still not the same".
- Evidence: seen (crops at f1763, 1862, 1978, 2057, 2154, 2260, 2371, 2481, 2553, 2639, 2743, 2858, 2985, 3118).
- Done when: on one mid frame per shot, shots 18-20 show rolled sleeves (both, or one if 21 keeps "the second sleeve") and shots 21-31 show both forearms white with a cuff.

### CAP-01: shot 23, the chin-rub gag happens on the caption band
- Severity: S1 Major. Kind: defect. Owner: C.
- Where: shot 23, f2244-2300, gag G13b landing at f2261 ("you.").
- Seen: both chins sit at about y 1265-1290. The planner's chin-rub hand and the hero's copied chin-rub hand both sit on the top edge of the band, and "NOBODY FORCES YOU" overlaps the hero's hand at f2268. A second set of ball hands fills y 1440-1520 just under the band. The gag's whole action is cut in half by the caption.
- Expected: caption band y 1290-1440 clear of faces, hands and props (skill, DIRECTOR 9b). Rubric R: the joke reads in under 1.5 s.
- Why: the copy only works if the viewer sees both hands reach both chins. Here it is the least readable gag in the video.
- Evidence: seen (sh23 crop with the band box, f2240, 2250, 2268, 2290).
- Done when: on f2240-2300 no hand or chin pixel lies inside y 1290-1440, and both chins and hands are at y 1200 or above.
- Suggestion: raise the camera target (cy) about 150 px, or push in so the two faces sit at y 700-1000 with the hands under the chins at about y 1050-1150.

### PAT-01: hands and props in the caption band in 8 more shots
- Severity: S1 Major (pattern of S2s). Kind: pattern. Owners: A (3, 4, 24), B (14, 30), C (16, 20, 27).
- Seen (band crops, band = y 1290-1440):

  | Shot | Frame | What is in the band |
  |---|---|---|
  | 3 | 219-253 | the slapped fish dips into the band top beside "DON'T / A THING" |
  | 4 | 331-350 | the dog's head at y 1240-1330 against "TAKE THE STINK" |
  | 14 | 1342-1454 | the hero's two ball hands at y 1270-1310, with "WHO COMPLAIN / ALL DAY" between them |
  | 16 | 1585-1657 | ball hands at 1240-1300, notebook bottom at about 1310, under "SIT / 3 PEOPLE" |
  | 20 | 1932-2024 | the hero's ball hand at y 1360-1440, touching "YOU / HOW" |
  | 24 | 2301-2394 | the robot toy at y 1320-1600; "STICKS" runs into it |
  | 27 | 2640-2692 | ball hand at about 1420-1450 under "TO YOU" |
  | 30 | 2990-3046 | ball hand at x 1000+, y 1330-1440, cut by the right edge, under "COMPANY" |

- Expected: skill: "The caption band is y 1290-1440: nothing important (faces, hands, props) goes in it". CRITIC: the same minor in many shots is one major.
- Why: each case is small. Together they make the captions sit on top of the picture in a third of the shots, which the reference never does.
- Evidence: seen (band_crops.jpg, sheets shots_1..8).
- Done when: a band crop at the listed frames shows only background, clothing or table in y 1290-1440.
- Lesson (Director/Artist): run the hanging-hand arithmetic (head y + 296 s) on every shot with hands, and check props placed on tables against the band.

### DRAW-01: shot 26, the arms grow from above the head
- Severity: S1 Major. Kind: defect (anatomy). Owner: C.
- Where: shot 26, f2521-2584 ("five years", top-down on the cover).
- Seen: both mustard sleeves enter from the top frame edge, about 250 px outside and above the head. They run down about 640 px to the cuffs, with white forearms to the ball hands on the cover corners. The head (about 220 px wide) sits between them with a small hood shape. Nothing joins the arms to the shoulders. Each arm is about three heads long.
- Expected: seen from straight above, the shoulders are level with the sides of the head and the upper arms are foreshortened. The arms come forward from the shoulder line to the cover (master judge 4: "draw the pose ... foreshortened").
- Why: on a phone it reads as a pair of arms reaching in from behind him, which is the one odd drawing in the quiet section.
- Evidence: seen (sh26 crop f2530, f2560).
- Done when: on f2530 the sleeves start at the head's left and right sides (shoulder line within about 60 px of the head's widest row), and each arm from shoulder to hand is under about 1.6 head-widths on screen.
- Suggestion: draw it as a new top-down drawing with the hood and shoulders as one shape around the head, and the arms short and foreshortened toward the lens. Or frame tighter on the cover, so that only the hands and the top of the head are in.

---

## 5. Patterns: see GRADE-01, CONT-01 and PAT-01 above.

## 6. Minors (S2)

**MOT-03: three gag landings 4-8 frames after S+1** (B: 10, 11; C: 20)
- Shot 10, "choose": vowel f899, sniff_left lands f904 (S+5).
- Shot 11, "chose": word f1030, vowel about f1032 (my estimate), tug lands f1039 (about S+7).
- Shot 20, "talk": word f1980, vowel about f1981-1984 (estimate), copied gesture lands f1989 (about S+5 to S+8).
- Evidence: beats 0.5 crossings plus the cut detector (904, 1039 both hit).
- Done when: each lands within S+0 to S+2 of the Editor's vowel frame, which the Editor should add to timing.md for "chose" and "talk".

**MOT-04: shot 15 (G8), the 4th slump is readable before "four"** (B)
- The pan's blur is 23 at f1503 and 11 at f1509. The hero's slumped face reads from about f1505, while "four" starts at 1515 with its vowel at 1522. The pan settles at 1523 as planned, but the slow ease-out shows the punch 15-17 frames early.
- Evidence: camera keys, sh15 strip.
- Done when: the hero's face is not readable (cut off, or blur over about 20) until f1518, and is sharp by 1523.
- Suggestion: a shorter, faster ease-out (the last 8 frames, not the last 25), or start the pan later.

**MOT-05: planned 3-frame blinks do not render in several shots** (A, B, C)
- The eyes stay open through the planned blinks at f225 (shot 3), 736 (8), 1176 (12) and 3075 (31).
- The blink does render at f2459 (shot 25: closed 2459-2461).
- Evidence: 60 fps eye crops.
- Done when: a 6-frame eye crop at each planned blink in beats_full.json shows exactly 3 closed frames. Shot 12's two blinks (1176, 1227) are on a startled "o" face, which the skill bans anyway: remove them rather than render them.

**MOT-06: shot 12, the hero slides right over the first 3 frames after the cut** (B)
- f1128-1131: the whole figure shifts about 100 px. The cut detector fires at 1128, 1129 and 1130.
- Rule: nothing new in the first 10-15 f after a cut. It reads as a jump on the cut.
- Done when: the figure is still or moves under 3 px a frame over 1128-1140, or the cut lands on the settled pose.

**CAP-02: red "STINK" over the red-orange rug** (A)
- Shot 4, f331-350.
- Red letters sit on a red-orange carpet with only the dark outline to separate them. It is the weakest red word of the six.
- Done when: the band area behind "STINK" is a darker or cooler surface (master judge 6: fix in the place, not with a new caption colour).

**CAP-03: "BUILDING SOMETHING" over a white ruler** (C)
- Shot 17, f1658-1733.
- The white ruler runs straight through the caption line, and the "B" merges with it.
- Done when: no white object crosses y 1290-1440 behind the text.

**COMP-01: hero over 60% of frame width in close shots** (B: 5, 7, 9, 10, 12, 15; C: 19) (question)
- Estimated on the sheets:

  | Shot | Hero width |
  |---|---|
  | 7 | about 93% |
  | 9 | about 85% |
  | 19 | about 72% |
  | 5, 10, 12, 15 | 61-65% |

- Every other shot is 35-60%. The colour-mask measure was too contaminated by wood to use, so these are estimates from the sheets.
- The skill says 35-60%. These are planned close-ups (look to camera, double-take).
- Question for the lead: does the ceiling apply to close-ups? If yes, it is a 7-shot pattern.

**COMP-02: secondary figures cut by the frame edge** (B: 6, 8, 9, 11; C: 20) (question)
- Assistants at both edges in 6, colleagues in 8 and 9, the fishmonger and assistant in 11, the maker at the right in 20.
- Planned "from the edges" in the shot list. The skill says no figure cut by the edge, except an over-the-shoulder head.
- I ask, rather than call a defect, because the plan chose it.

## 7. Preferences (S3)

1. The Nanda & Sørensen tag slides in at f1808. The factsheet puts it on the whole sentence from "And one day" (f1734). Starting it at the 1793 cut would cover "catch".
2. Shot 23 is drawn as a high three-quarter view, not the planned top-down. It reads fine. A true top-down would also move the hands out of the band (CAP-01).
3. Shot 26 shows eyes and brows but no mouth, though the plan asked for the mouth. The face still reads.
4. The end-card text says "FOLLOW FOR MORE STORIES LIKE THIS" over a lesson video. This is the standard card, and the user's choice. FYI only.

---

## 8. What works and must be kept

- **The notebook as the running device.** Its cover keeps every room in order:
  - clean in 1;
  - the fish stain from the drop in 3, still there in 5 and 16;
  - the perfume blotter strip in the elastic from 6;
  - the café mug ring from 15, carried into 16, 24 and 26;
  - all of it open in 28.

  This is the strongest thing in the video. Keep every stain in the same place through any re-render.
- **Every one of the 31 cuts lands on the exact first frame of its word** (offset 0 on all). The Gilligan cut to night lands on "night." at f125. Keep it.
- **Six red words on their exact word frames:** STINK 331, PERFUME 495, ROOM 1003, COMPLAIN 1342, BUILDING (word 88) 1839, TURN 3112. "BUILDING" at 1658 (word 80) is correctly white. Four 1.5x lines.
- **Landings that hit:**

  | Gag | Lands | Against |
  |---|---|---|
  | G3 dog and mum | f342 | "stink" vowel 339 |
  | G12b unison turn | 1197 | 1195 |
  | Double-take | 1848 | 1845 |
  | G13b copy | 2261 | 2260, exact |
  | Payoff pinch | 2346 | "sticks" 2344 |

- **Source tags are where the factsheet puts them:**
  - proverb 200-431;
  - Hatfield 1143-1266;
  - Schwartz-Mette OFF at 1455, before "And soon there are four";
  - Nanda 1808-1932;
  - Mas & Moretti 1947-2220;
  - Chartrand 2235-2441.

  There are no tags on the overclaims (17-20). All tags sit at x 80, y 236, inside the safe box, and none covers a face.
- **No gag in the sincere zone** 2441-3188. The quiet acting there is right: he lays the plan down, turns to his neighbours, learns at the iron.
- **Frame 31 rhymes with frame 1** (the newcomer in his statue clutch), and the frame-1 fish eye is an odd, specific hook.
- **Flat colour under 4% in every shot** (max 3.14%, shot 7; end card 9.3% is the standard card). No flashes, no black frames, longest identical run 2 frames, only the planned end-card freeze.

## 9. Measurements (fingerprint.py `check` and `flash`, plus my own scans)

| Item | Reference / rule | Ours | Verdict |
|---|---|---|---|
| File | 1080x1920, 60, H.264 High, yuv420p, bt709 | same, 3348 f, streams 55.800/55.800 | pass |
| Loudness / peak / LRA | -14 ±0.5 / ≤ -1.5 / < 3 | -14.0 / -2.1 / 2.5 | pass (edge vs reference, expected) |
| Voice start | 0.0 | 0.0 | pass |
| Longest gap | 0.9 s, the 1.2 s beat decided | 1.164 s | decided |
| Flashes (whole / block) | ≤ 3 | 0 / 2 | pass |
| Black frames / longest identical run | 0 | 0 / 2 f | pass |
| Cuts against word starts | 0 to +2 f | all 31 at 0 | pass |
| Hard cuts only | yes | no dissolves or fades found | pass |
| Flat colour, largest region | < 4% | 0.69-3.14% | pass |
| Black point p0.5 luma | ≤ about 13 | 24: 36.9, 25: 35.2, 28: 33.8, 2: 29.6, 29: 27.1, 30: 24.8 | fail (GRADE-01) |
| One grade per shot | no step inside a shot | shot 14 light pop 1417-1424 | fail (MOT-01) |
| Caption top / height | 1321 / 42 | 1321 / 41 | pass / edge |
| Red words | 4-6 on STINK, PERFUME, ROOM, COMPLAIN, BUILDING, TURN | exactly those 6 | pass. Tool's 11.2% red frames is inflated by the shot 4 rug (band red 287-430); red words alone are on screen about 9.7% of frames because their phrases hold 20-93 f |
| Cuts a minute / typical shot | 7.6-16.1 / 3.6-8.3 s | 36.6 / 1.6 s | out, house style (1.5-2.2 s a shot): FYI |
| Two-line captions | 27-35% | 4.9% | out, house style (2-3 words): FYI |
| Picture changing per moving frame | 3.6-5.8% | 1.7% | out: holds are quiet (see MOT-05 missing blinks): FYI |
| Colour change between seconds | 8.5-12.7% | 2.7% | out: 26 s in one warm workshop palette: FYI |
| Frames fully still | 9-21% | 22.5% | edge |
| Quietest below voice | 12-17 dB | 74 dB | expected (no music, user rule) |

## 10. What I checked and how

- `check` and `flash` on the file; ffprobe stream facts; the join check file.
- First view: a 40-frame contact sheet, read once.
- Every shot sampled at 4 frames (f0+2, 1/3, 2/3, last), with the caption band, safe box and 35/60% width ticks drawn on. That is 32 shots in 8 sheets.
- Cut detection over all 3348 frames (108x192 diff), compared with shotlist f0 and words.json word starts.
- Gag landings: 0.5-blend crossings for every keyed change in beats_full.json, compared with the vowel frames in timing.md (my own 8 dB-from-peak estimate for words not listed there).
- Grade: per-shot full-res largest flat region, p0.5 luma and darkest-2% colour; per-frame p1 and mean luma steps inside every shot.
- Crops: the caption band at 12 frames; red words on their frames; blinks at 6 planned frames; sleeves in 14 frames; the notebook cover in 7 frames; strips of the shot 7 clam, shot 14 light, shot 15 pan, shot 12 cut and shot 23 gag.
- Source tag in and out frames from beats against factsheet.md, and on frames.
- End card start at f3189, captions hidden, content.

## 11. What I did not check, and why

- **Sound: measured, not listened to.** The timing sheet's listening list (the ten pause joins, sibilance, "UNLEARN") is for the user's ear.
- Not every frame was viewed. Motion was judged from beats, strips and diffs, not at speed.
- No side-by-side with the reference: `reference/shorts/` is empty on this machine, so `pair` could not run. The tool's ranges come from the stored reference_ranges.json.
- The humour-catalogue trace check and full rubric scoring were not repeated. Those belong to the pre-production review.
- Caption text was checked by eye on sampled frames only, not OCR'd word by word against the script.
- Cover, title line, description and Instagram caption (packaging.md) were not reviewed.
- RULEBOOK.md was not read. My standing instructions say not to use `RULEBOOK.md`, so I used the skill's rules section instead (see question 1).
- Hero width is estimated by eye from the sheets. The colour-mask measure was contaminated by the warm wood.

## 12. Questions for the user / lead

1. The brief points to RULEBOOK.md as house rules, but my standing instructions say not to use `RULEBOOK.md`. Is the skill's `team/project-docs/RULEBOOK.md` the new, allowed one? If so, I will read it on the next video.
2. Does the hero 35-60% width rule apply to planned close-ups (7, 9, 19)?
3. Are planned edge-cut secondary figures (6, 8, 11) an allowed exception to "no figure cut by the frame edge"?

## 13. Lines for the owners' guides (from the majors)

- Artist / grade: after the light, haze and glow pass, measure p0.5 luma on every shot's cache. Over 13 means the black point is lifted: clamp it before the join.
- Choreographer: a held state (blend 1) must render the same layers as its landing frame. Scan mean luma per frame inside each shot for unexplained steps.
- Director / Artist: run the hand arithmetic for the caption band on every shot with hands, including gag hands (chin rubs, holds) and props on tables.
- Artist: a costume change planned at shot N (rolled sleeves) is checked on every later shot's drawing before render.
