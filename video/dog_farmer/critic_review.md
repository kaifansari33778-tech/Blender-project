# Critic review: dog_farmer v1, final file (gate)

REVIEW   final file / build/out/dog_farmer_v1.mp4 (1080x1920, 60 fps, 5699 f, 94.98 s) / gate, review 2 of 2
Goal: a 95 s Unlearn parable. A farmer saves a dying dog and feeds him meat every evening. When the money runs out he brings one bone and gets bitten. A mother and her son with a tiffin then carry the lesson, hedonic adaptation: gifts become normal, and normal becomes expected.

**Sound was measured, not listened to.**

## VERDICT: SEND BACK

I found no blockers in what I checked. There are **8 majors (S1)**: A owns 2 (CHAR-02, CAP-01), B owns 3 (CHAR-01, CONT-01, GRADE-01 part) and C owns 4 (MOT-01, MOT-02, STAGE-01, GRADE-01 part). The piece is not mediocre, because the one-bone reveal and the tiffin-as-80% device are clearly better than acceptable (see section 8). The makers fix the notes and check each one by its own "done when" test. There is no third review.

Batches: A = 1-6, 16-19, 52 and the cast. B = 7-15, 20-23, 28-34. C = 24-27, 35-51 and the end card.

---

## 1. First view (48-frame contact sheet, read once before any stepping)

I understood the story in order: the bite at the kennel, the bitten hand, then "one month earlier" in the rain. The farmer carries the dog home in his scarf, gives him bread and ties a scarf-strip collar. Then come the evenings of meat, the "restaurant" crate and cover, and the dog getting fat. Next: the bad month, the empty tin, the one bone in cool light and the second bite. The dog lies in the dark and the memories go grey, then the thought bubble of steak. The bandaged hand sets the bowl down, and a match cut takes us to the mother's tiffin. The tiffin gains tiers, the son stops looking up, and there are four full tiers and one empty. Back at the kennel, the stacked set, the farmer on the step and the dog with the untouched bone, then the card. The story reads with the sound off.

I was lost or stopped at three points. At 32.7 s (shot 19) I read **two dogs**. At 12.9-14.8 s (shots 7-9) the "dying, skin and bones" dog looks plump and plush. At 62.5 s (shot 36) the mother is half off the right edge, under the source tag.

## 2. Old notes

No pre-production review is filed in this folder, so I have no old notes to re-test. This is the first review of the built file.

---

## 3. Blockers

None found in what I checked.

## 4. Majors (S1)

### MOT-01: shots 38 and 39, the gag pose flickers back to the old pose for one frame
- Severity: S1 Major. Kind: defect. Owner: **C**.
- Where: shot 38, f3992-3996 (G5b "gift"), and shot 39, f4068-4071 (G6 "effort").
- Seen: shot 38: the son's hands-to-cheeks bliss pose lands at f3992 and holds to 3994. At **f3995** the old "oh" pose (hands on the tiffin, mouth open) comes back for one frame. Bliss returns at 3996. Shot 39: the carrot-tier pose (squint, tier 2 on) lands at f4068 and holds at 4069. At **f4070** the previous pose (eyes shut, one tier, no knife) is back for one frame. The new pose returns at 4071.
- Expected: one state per beat, held between swaps (house rule: on/off states held, check flicker; gate 4: "a limb or prop pops with no cause").
- Why: the two gags that open the lesson each land with a stutter. On a phone this reads as a render glitch on the punch frame.
- Evidence: measured (pop detector over all 5699 frames at 135x240: a frame unlike both neighbours while the neighbours match each other. Only these two cases are outside the bite shots), and seen (strips f3990-3997 and f4064-4072).
- Done when: a 60 fps strip of f3988-4000 and f4062-4076 shows the new pose on every frame from its landing frame onward, and the pop detector finds no out-and-back frame in shots 35-51.
- Suggestion: probably an overshoot key (blend 1.06 then 1.0) that falls back below 0.5 into the cached drawing A. Clamp the drawing choice to B after the landing, or key the settle on the B drawing only.
- Keep: both landings are S+1 on the vowel (gift 3991 -> 3992, effort 4067 -> 4068). Do not move them.

### MOT-02: shot 27 (the main turn), the bone hangs on the farmer's vest for 57 frames, then jumps to the straw
- Severity: S1 Major. Kind: defect. Owner: **C**.
- Where: shot 27, f2748-2806.
- Seen: from the cut on "bit" (f2748) the bone sits fixed in front of the farmer's vest, beside the scarf, at about x 860-940, y 950-1080. It does not move from 2748 to 2805. At f2806 it is suddenly lying in the straw at the bottom left, in the same frame as the figure swap. beats_full.json keys the bone to fall (t^2) from 2748 and land at 2766 ("the bone falls from the jaws to the straw", mark f2766). The jaws hold the farmer's ball hand, not the bone.
- Expected: the fall as keyed, with the bone leaving the bite and landing at f2766. Gate 4: a prop never pops with no cause.
- Why: on the peak shot the bone looks pinned to his chest, and then it teleports. The plan's beat, the gift dropped into the dirt, is lost.
- Evidence: seen (crops f2748-2768 every 1-2 frames, and f2804-2807), and measured against the beats keys.
- Done when: a 30 fps strip of 2748-2770 shows the bone lower on every frame and at rest in the straw by f2766, with nothing left at the vest after f2750.
- Suggestion: the `fall` channel is probably not applied to the cached bone sprite. Render the fall from the channel, and start it at the jaw or hand, not at the vest.

### CHAR-01: shots 7, 8, 9 and 13 (and the memory 30), the "dying, skin and bones" dog is plump and plush, and a different-looking dog from shot 14 on
- Severity: S1 Major. Kind: defect. Owner: **B** (A owns `dog_cast.py` if the fix belongs in the cast).
- Where: shot 7 f667-794, 8 f794-867, 9 f867-995, 13 f1251-1338, 30 f3068-3207. The cut 1338 (13 -> 14) is where it shows most.
- Seen: in 7, 8 and 13 the head is a big round plush ball with a broad orange muzzle and rounded, plastered ears. In 9 ("SKIN AND BONES", seen from above) the body is a smooth puffy sausage with rain beads and no rib or hip ridge anywhere. At the cut into 14, which is the same night and the same thin_wet state, the dog becomes the sleek, pointed-ear, white-chested cast dog. Compare the cast sheet's thin_wet panel: thin legs, visible rib bands, spiky wet edge.
- Expected: shot list 9: "ribs and hips showing as ridges". requests_to_A B2: "rib + hip ridges". House rule: the same character in every shot.
- Why: the line "was dying, skin and bones" gets a well-fed, cuddly dog, so the rescue has no weight and the later fattening (fed0 -> fed15) has nothing to grow from. The user's standing complaint is "the character is still not the same".
- Evidence: seen (sheet of f166, 730, 830, 931, 1294, 1398, 2289, 3137 beside sheets/cast_sheet.jpg).
- Done when: on one mid frame each of 7, 8, 9 and 13, the dog has the cast head shape (pointed muzzle; one upright ear and one folded ear, or both plastered flat but still long) and a body narrower than the fed dogs (about 0.8 of the fed0 width). In 9, at least three rib ridges and a hip point show. Shot 30 is re-baked from the fixed 13.
- Suggestion: the big-scale "chin" pose at a high camera pitch seems to inflate the head. Try a lower pitch, or draw 7 and 8 as a side-on head so the thin neck shows.

### CHAR-02: shot 19, the dog's head sits on its chest with the collar on its back; it reads as two dogs
- Severity: S1 Major. Kind: defect. Owner: **A**.
- Where: shot 19, f1885-2001 (G3 pay-off "and ate it all").
- Seen: one black body runs across the upper left. A second black-and-tan head comes out of the front of that body's chest with no neck, nose in the bowl. The red-check collar lies across the middle of the back, well away from the head. In my first view I counted two dogs. The lower half of the frame (y 1000-1920) is empty dirt, and the caption sits on it.
- Expected: one readable dog: the head on a neck, the collar at the neck (cast `strip`). The hero is big, chest-up, with the body running off the bottom (house rule).
- Why: this is the G3 pay-off, so the gag (the nose-push, then the "more?" look) needs the dog to read at once. A two-headed reading kills it.
- Evidence: seen (strip f1888, 1923, 1943, 1998; contact sheet at 32.7 s).
- Done when: on f1934-1960 there is one head-neck-body silhouette (grey and blurred `views` test), the collar sits within one head-width of the jaw, and the dog and bowl fill at least the middle third of the frame height.
- Suggestion: a lower, closer camera on the dog's head and bowl with the farmer's knee at the edge, or turn the dog so the neck is seen from the side.

### CAP-01: shot 16, the G2 lick-and-skid gag happens under the caption, with the dog's face hidden
- Severity: S1 Major. Kind: defect. Owner: **A**.
- Where: shot 16, f1618-1661 (G2 mark f1622).
- Seen: after the spin, the dog drops into the bowl at the lower left. From f1622 to the cut, his head is buried behind the farmer's ball hand. All that shows of the dog is black fur and the collar knot at y about 1240-1470, under "THE FARMER" / "BROUGHT HIM". The face is never seen during the gag, and the 40 px bowl skid happens under the caption.
- Expected: caption band y 1290-1440 clear of faces and important props (house rule). The gag reads in 1.5 s (rubric).
- Why: evening 1 is the bottom rung of the escalation (16-18). If its pay-off is unreadable, the ladder starts on rung two.
- Evidence: seen (crops f1624, 1640, 1655; strip f1576-1640).
- Done when: on f1620-1661 the dog's eyes and muzzle are visible and above y 1250, and the bowl's skid happens above y 1290 or below 1440.
- Suggestion: raise the bowl and dog about 250 px (camera cy down), or let the farmer's hand leave before the lick.
- Keep: the 4-drawing spin cycle at 1576-1618 reads well.

### STAGE-01: shot 36, the lesson's first frame has the mother's face half off the frame, under the tag
- Severity: S1 Major. Kind: defect. Owner: **C**.
- Where: shot 36, f3714-3832 ("HEDONIC ADAPTATION").
- Seen: the mother's head is cut by the right frame edge: her face spans about x 870-1080+, so half of it is outside the safe box (x 960). The source tag "Frederick & Loewenstein, 1999" ends at about x 998, y 205-260, on top of her hair. She is soft-focused. The son, the other face, is small, grey and blurred in the background. The lower third is the table underside and a blue bag.
- Expected: every shot shows a clear face. The hero is chest-up at 35-60% of the frame width inside the safe box x 60-960. Tags never cover a face.
- Why: this is the match cut that turns the story into the lesson. Whose story this is now must read at once, and here neither face does.
- Evidence: seen (crops f3720 and 3800 with the safe box drawn), measured (tag box and head coordinates).
- Done when: on the mid frame of 36, one face (the mother's, or the son's after the rack) is whole, inside x 60-960, at least 300 px wide, and no tag pixel lies within 30 px of any head.
- Suggestion: keep the match-cut hand and tiffin where they are (same side as 35) and pull the camera back or left, so her head sits at about x 700-900 under the tag row. Or drop the tag row to under her head for this shot only.
- Keep: the bowl-to-tiffin match idea from 35 to 36 (same hand side, same set-down move) is strong.

### GRADE-01: lifted or coloured blacks in shots 36, 12, 22 and 46 (edge in 31)
- Severity: S1 Major (pattern). Kind: defect. Owners: **C** (36, 46), **B** (12, 22, edge 31).
- Seen: measured on full-res frames at f0+3, the middle and f1-3 of every shot, with the caption band and tag row left out:

  | Shot | p0.5 luma (3 frames) | Darkest 2% mean (R, G, B), mid frame | Fail |
  |---|---|---|---|
  | 36 (C) | 11.9 / 14.4 / 15.5 | 35, 9, 13 | p0.5 > 13; red-brown blacks |
  | 12 (B) | 9.3 / 9.0 / 9.0 | 25, 6, 14 | R over 20 (magenta-brown) |
  | 22 (B) | 10.7 / 11.1 / 12.2 | 14, 11, 24 | B over 20 (lifted blue) |
  | 46 (C) | 1.6 / 2.7 / 2.1 | 10, 8, 28 | B over 20 (lifted blue) |
  | 31 (B) | 10.0 / 10.2 / 9.0 | 20, 8, 22 | edge |
  | every other shot | 0.5-12.2 | all channels under 20 | pass |

- Expected: luma p0.5 at most 13, darkest 2% under 20 on every channel, no brown or lifted blacks (house rule; CONTRACT 5 `grade_clamp`).
- Why: shot 36 opens the lesson in a fogged, brown frame. In 12, 22 and 46 the blacks shift hue from their neighbours, so the black point jumps at the cuts.
- Evidence: measured (script over 159 frames; numbers above).
- Done when: the same measure on the three frames of each listed shot gives p0.5 of 13 or lower and darkest-2% channels all under 20.
- Suggestion: clamp after the haze and lamp pass, not before. In 22 and 46 the cool "mood" shadow tint is pushed into the blacks: tint the mids, not the floor.
- Keep: all of A's shots sit at p0.5 4.6-8.2 with neutral blacks. That is the target.

### CONT-01: shot 15, the scarf-strip collar tied in shot 14 is missing in the very next shot
- Severity: S1 Major. Kind: defect. Owner: **B**.
- Where: shot 15, f1458-1562 (cut from 14 at f1458).
- Seen: shot 14 ends on the knot just tied ("He saved his life"). In 15 the dog faces us through the mesh with a bare black neck. At most a faint dark-red line shows at the throat on f1510, which is unreadable at phone size. The planned state for 15 is `collar: strip`.
- Expected: the running device (the scarf becoming the dog's collar) holds in every shot after 14 (shotlist state; house continuity rule).
- Why: the collar is the visible proof of the gift. Losing it one cut after the emotional beat breaks the thread that the last shots (49-52) pay off.
- Evidence: seen (crops f1461, 1510, 1559).
- Done when: on f1461, 1510 and 1559 the red-and-white check band is visible at the dog's neck, at least 20 px tall, matching shot 14's colour.
- Suggestion: draw the collar in front of the mesh layer, or lift the camera so the neck is not hidden by the chin.

## 5. Patterns

Hands drawn as long tubes, in three shots and three batches (minor each, listed as MIN-03). It is the user's known weak point. I did not raise it to a major because each case is a close insert.

## 6. Minors (S2)

| ID | Shot, frames | Seen | Owner | Done when |
|---|---|---|---|---|
| MIN-01 | 35, 41, 44 (tags) | The three lesson tags slide in about 30 f after their first word: F&L is readable from about 3662 (word 3632), Lucas from about 4296 (4266), K&T from about 4623 (4593). The off frames are right: F&L off at cut 4266, Lucas at 4593, K&T at 4921, and none is on "They only see". "A parable" is on f0-292. | C | Each tag fully readable by its first word's frame (the slide may start a few frames before the cut) |
| MIN-02 | 43, f4477-4549 | The red "EXPECTED" sits on warm brown table wood (field above the word mean RGB 108, 91, 72; below 73, 60, 48). The other five red words (BIT, DYING, BONE, MEAT, EXPECTATIONS) are on dark or cool fields. | C | Mean of the 40 px above and below the red word: luma under 60 and B >= R, or a cool dark band in the place |
| MIN-03 | 5 f421-539 (A), 15 f1458-1562 (B), 35 f3632-3714 (C) | Arms drawn as long uniform tubes: in 5 the arm runs from the bottom-left corner to y 100 (about 3x the head height), in 15 the right arm has no sleeve, and in 35 a single sleeve tube comes in from the right edge | A, B, C | Upper arm plus forearm at most about 1.6x the head height in the close insert, with a sleeve to the wrist |
| MIN-04 | 20, f2019-2025 | The farmer's blink planned at 2021 (3 f) shows no change in a crop of the eyes. A's blink in shot 1 (f40-42) is exactly 3 frames. | B | Crop of 2020-2025 shows 3 closed frames |
| MIN-05 | 1, f0-109 | The hook dog at the lower left is seen from the back of its head (no eye, no cheek). The plan asked for three-quarter rear with the left eye and catchlight. The farmer's face carries the frame, so the rule passes. | A | Dog's eye visible on f3-106 |
| MIN-06 | 27, f2806 | Both figures swap in one frame inside a medium shot (dog standing-biting -> crouched in shadow, farmer reach -> hand at chest). User rule: a big change is a new shot, or a 1-frame swap only in a wide shot. Question: does the Director count this framing as wide? | C | Either a cut at 2806 to a new framing, or the Director's written OK |
| MIN-07 | 19, f1885-2001 | Planned scarf state is `napkin`. The farmer shows no scarf or napkin at all (18 has the napkin on the forearm). | A | Check cloth visible on the forearm in 19 |
| MIN-08 | 3 f224-293, 5 f421-539 | The farmer's chin touches the caption band top (lowest face pixel about y 1300 and 1310) | A | Lowest face pixel above y 1280 |
| MIN-09 | 8, f794-867 | A white star-shaped spike sits on top of the dog's head (about x 650, y 290). It is not in the plan or the cast. | B | Removed, or explained as a rain splash that moves |
| MIN-10 | 16, f1562-1618 | The farmer's brows are angled down (stern) through "every single evening", with a single happy squint at 1582. The plan wants kindness. | A | Neutral or soft brows on the held face |

## 7. Preferences (S3)

1. Shots 41, 42 and 43 are the same camera and size three times running. It is planned as "another morning", and it works as repetition, but a small push-in step per morning would sharpen the slide.
2. Shot 25 "with a smile": the smile is very small at phone size (f2635).

## 8. What works and must be kept

- **Shot 24, the one-bone reveal** (f2475-2577): cool, dim, plain, with a slow 26-frame basin lift and a small hopeful smile. This is exactly lead decision 6. Do not add any flourish when re-baking.
- **The tiffin as the number** (44-48): four full steaming tiers and one empty, with the son lifting only the empty tier while the mother stands in the doorway (48, peak). A true, drawable 80/20 that never looks like a chart.
- **The 35 -> 36 match cut idea** (bandaged hand and bowl become the mother's hand and tiffin, same side). Fix the framing only (STAGE-01).
- **The rhyme in 43**: the empty tiffin slid back like the dog's bowl push in 19.
- **Shot 2**: the freeze through the mesh, the bone under the nose, the eye white. Shot 5: the tidy ring of tooth dents.
- **The bookend 1 / 52**: the same yard and camera, with the bone thrown in and then lying untouched.
- **Timing**: every one of the 53 cuts sits exactly on its word's frame (all 0 frames off). G3 pay-off (all. 1933 -> 1934), G5b and G6 land S+1.
- **A's grade**: neutral deep blacks in every A shot.

## 9. Measurements

| Item | Reference / rule | Ours | Verdict |
|---|---|---|---|
| File | 1080x1920, 60 fps, H.264 High, yuv420p, bt709 | exactly that; 5699 f; streams 0.0003 s apart | pass |
| Loudness / peak / LRA | -14 ±0.5 / ≤ -1.5 / < 3 | -14.0 / -1.7 / 2.7 | pass (LRA out of reference 0.9-2.0: expected, voice only) |
| Voice start / longest gap | 0.0 / 0.9 s (1.2 s beat decided) | 0.0 / 1.14 s after "expected." | pass / decided |
| Flashes (whole / block), black frames, identical run | ≤ 3 / –, 0, – | 0 / 1, 0, 2 f | pass |
| Freeze | planned holds only | 5516-5617 only (end card) | pass |
| Cuts on word frames | 0 to +2 f | 53 of 53 at 0 | pass |
| Hard cuts only | yes | 52 hard changes inside the film, all at shot starts; no dissolves | pass |
| Black point p0.5 / darkest 2% | ≤ 13 / < 20 each channel | fails in 36, 12, 22, 46; edge 31 | fail (GRADE-01) |
| Flat gate (largest flat region) | < 4% | 0.16-2.48% in shots; end card 2.95% | pass |
| Night shots mean | ≥ 30 | lowest 34.5 (shot 26) | pass |
| Caption top / height | 1321 / 42 | 1321 / 41 | pass / edge |
| Red words | 3-6 words | 6 (BIT, DYING, BONE, MEAT, EXPECTED, EXPECTATIONS); the tool's 9.4% of frames comes from phrase holds of 69-122 f | pass on count; MIN-02 on field |
| Cuts a minute / typical shot | 7.6-16.1 / 3.6-8.3 s | 32.8 / 1.9 s | out, house style: FYI |
| Frames fully still / picture changing | 9-21% / 3.6-5.8% | 51% / 2.0% | out. At a finer threshold every shot moves (camera creep, rain, breath loops): FYI, a quiet film |
| Brightness / dark line | 48-65 / 4-23% | 42.7 / 29.5% | out: night and dusk story, heavy outline: FYI |
| Two-line captions | 27-35% | 1.9% | out, house style: FYI |
| Quietest below voice | 12-17 dB | 69 dB | expected (no music, user rule) |
| Source tags on the right lines | lead decision 7 | right lines, right off frames; on about 30 f late | MIN-01 |
| Blinks 3 f | 3 f | A f40-42: 3 f; B f2021: not seen | MIN-04 |

## 10. What I checked and how

- `fingerprint.py check`, `flash` and `cuts` on the file; ffprobe stream facts; the join check file.
- First view: a 48-frame contact sheet, read once.
- Every shot at three full-res frames (f0+3, middle, f1-3): six mid-frame sheets with the caption band and safe box drawn; the cuts sheet (before/after every cut).
- Per-frame scan of all 5699 frames (270x480): mean luma, p1, change share. A pop detector (135x240) for out-and-back frames of 1-3 frames.
- Blacks and flat regions per shot on the 159 full-res frames.
- Cut frames against captions.json word frames; gag landings against words.txt and the beats marks.
- Tag on and off frames by crop and pixel count.
- Crops: caption band (6 frames), red words (3), dogs (8 frames vs the cast sheet), shot 19, shot 16 gag, shot 15 collar, shot 36 mother, shot 27 bone (20 frames) and swap, blinks (shots 1, 17, 20, 25, 41), stray text (4 frames).
- Continuity: farmer scarf state (whole / wrap_dog / torn / napkin / bandage) and the bandaged hand after the bite, on the mid frames of every shot. The dog's collar, on the mid frames. The bowl/crate/cloth/basin device in 1, 16-19, 22, 24, 35, 49, 52.
- Facts: the on-screen words are only captions and the four tags, which match factsheet.md and lead decision 7. No other readable text found in the art.

## 11. What I did not check, and why

- **Sound: measured, not listened to.** The listening list in timing.md (the ten room-tone joins, "afford", "UNLEARN") is for the user's ear.
- Not every frame was viewed. Motion was judged from strips, diffs and the beats, not at speed.
- No side-by-side with the reference: `reference/shorts/` is empty here, so `pair` could not run. The ranges come from the stored reference_ranges.json.
- Gag rubric scoring and the humour-catalogue trace check were not redone. They belong to the pre-production review, and none is on file in this folder.
- Captions were checked by eye on sampled frames, not word by word against words.txt.
- The cover, title, description and Instagram caption were not reviewed. I only checked that the title line is 63 characters.
- Blinks were checked on 5 of the 55 planned (and one of those crops missed the eyes).
- RULEBOOK.md was not read: my standing instructions say not to use it. I used the house rules as given in the brief.

## 12. Questions for the user / lead

1. MIN-06: is shot 27's framing "wide" enough for an in-shot 1-frame swap, or should the back-off be a new shot?
2. The lead's tag cut puts "Lucas et al., 2003" over "and normal becomes expected", where the fact sheet had Sheldon & Lyubomirsky (2012). It is a lead decision and I have not marked it. Please confirm it is meant.

## 13. Lines for the owners' guides

- Choreographer / Artist C: after an overshoot key, the drawing choice must stay on drawing B. Run the out-and-back pop scan on every shot before the join.
- Artist C: a keyed channel (fall, slide) must move the cached sprite. Strip-check every prop that leaves a hand.
- Artist B: a state named `thin_wet` must still read thin at the planned camera. Check the silhouette against the cast sheet panel before baking.
- Artist A: on any eating or lick gag, check that the face is above y 1250 for the whole gag.
- All artists: measure p0.5 and the darkest 2% per channel on every shot's cache before the join. A coloured mood tint belongs in the mids, not the black floor.
