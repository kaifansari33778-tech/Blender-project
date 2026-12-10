# REVIEW: crow_resentment v1, rough reel (Review 2 of 2): full critique

File: `build/out/crow_resentment_v1.mp4` (1080x1920, 60 fps, 4979 frames, 82.98 s). Critic, 2026-12-10.
Goal of the piece: a boy misses a crow with a stone; the crow's grudge, not the stone, kills it, and the viewer sees that the grudge-holder freezing on the fence is them.

**Sound was measured, not listened to.**

## VERDICT: SEND BACK

There are no blockers. There are 9 majors (S1) spread across all three artists. Each is cheap to fix: one drawing, one key or one layer, with no change to the story or the shot list. After the fixes the makers check their own work against each note's "Done when" test. There is no third review.

The story is strong, so this is not "mediocre". The lock-on running gag is clear, the death section is quiet and the café payoff works. The faults are in the craft: a drawing that comes apart, a gag that does not show, two hits that land late, a ghostly snow drift, a floating hand and flat backgrounds.

---

## 1. First view (written before any frame-stepping; one mid-frame per shot, in order)

What I understood: a boy in a red bobble hat throws a stone at a big crow. The crow fixes on him and saves his face in its eye. It ignores a worm and watches him like a camera, dive-bombs him and flips his umbrella, stares through the curtain gap, then waits on the post through days, leaves, snow and the other birds getting ready. The boy hangs a seed feeder and the other birds eat. The crow gets thin, shivers at night, and one frozen morning lies dead in the snow. The stone is clean and the post has claw grooves in it. Then a man at a kitchen table with a stone replays the throw in the window glass. The boy is warm with his family. The man sits on the post in the snow ("is you"). In a café he does the crow's lock-on while his friends laugh. End card.

Where I got lost or slowed:
- Shot 2: I did not see a stone go past.
- Shot 10: a dark speck in a grey sky over an odd upside-down house front. I read "bird coming" only from the caption.
- Shot 11: the cap and umbrella fly, but no crow touches anything.
- Shots 22 and 23 look like the same frame twice.
- In shot 39 my eye landed on the radiator.

The rest read well with the sound off.

## 2. Old notes

None from me on this video. The lead's list of known weak spots is answered inside the notes below.

---

## 3. Blockers

None found in what I checked.

## 4. Majors, the fixes that matter most (grouped by artist, most important first)

### Artist A (shots 1-12)

**A-1. S1 defect: the bobble comes off the hat in the throw drawing.**
- Where: shot 1, frames 63-78 (drawing `throw_follow`); crop `work/critic/crop_s01_pompom_s02_stone.jpg`.
- Seen: at frame 62 the red bobble sits on the hat. From frame 64 it floats about 40 px above the hat with sky between them, and stays there until the cut. This is the hook shot.
- Expected: the hat stays on model through a swap (no prop pops with no cause).
- Why: it reads as a broken drawing in the first second, the place where the viewer decides to stay.
- Done when: in frames 63-78 the bobble touches the crown of the hat, checked on a 1:1 crop.
- Suggestion: re-seat the bobble in `throw_follow`. If the bobble should bounce, offset it by 4-6 px at most and keep it touching the hat.

**A-2. S1 defect: the near-miss stone cannot be seen.**
- Where: shot 2, frames 101-108 (`stone smear_past`); same crop file.
- Seen: a grey chip about 25 px across, overlapping the beak at frame 103 and at the right edge by frame 105. At phone size there is nothing.
- Expected: the plan (G1) is "the stone whips past the crow's head" with a smear. The no-flinch gag needs the threat to be seen.
- Why: without the stone, shot 2 is a crow standing still, so the "doesn't flinch" joke has no cause.
- Done when: at 270x480 the stone or its smear is plainly visible for at least 4 frames, passing within one head-width of the crow's head and not covering the beak.
- Suggestion: a 120-180 px smear streak with a light rim against the sky, crossing just above the crown. Or bring the stone in from the camera side so that it is big as it passes.

**A-3. S1 defect: "looks down at the stone" reads as "looks up".**
- Where: shot 3, frames 178-224 (`look_down_stone`); crop `crop_s03_lookdown_s10_dive.jpg`, frame 186.
- Seen: the beak points up and to the right, toward the boy's cap. The stone lies in the grass at the bottom left.
- Expected: shot list shot 3 says "head turns down to look at it, then snaps up" into the lock-on.
- Why: the beat "it saw the stone miss, then chose the boy" is lost. Down then up becomes up then up, and the lock-on snap has no contrast.
- Done when: in the held drawing the beak and eye line point at the stone, below the post top.
- Suggestion: redraw `look_down_stone` with the beak about 40 degrees below horizontal and the eye looking down. The snap up to the lock-on then becomes a big, readable change.

**A-4. S1 defect: the membrane "shutter" lands 13 frames after "forgot".**
- Where: shot 4, swap at frame 306; the vowel of "forgot" is frame 293 (`timing.md`, sentence 2).
- Seen: the membrane sweeps over frames 306-314 (crop `crop_s47_eye_s40_reflection_s04_membrane.jpg`).
- Expected: the joke lands 1 frame after the stressed vowel. More than 6 frames late is a major (CRITIC severity table).
- Why: the shutter is the punch of "never FORGOT". At 13 frames late it plays after the word, as a plain blink.
- Done when: the membrane starts at frames 292-296 (or the push-in is shortened so that it does).

**A-5. S2 (high): the dive crow is a speck for most of the dive.**
- Where: shot 10, frames 901-1000; crop frame 963.
- Seen: the body is about 70 px wide (6.5% of the frame width) on "dove" (vowel at 943). It only reaches about a 580 px wingspan at frame 1001+, 24 frames before the cut. The set below is an upward view of the facade, with windows at the bottom and a dark umbrella arc, and it reads as unclear geometry.
- Expected: the hero at 35-60% of the frame width (SKILL section 1), or a clear reason to stay wide.
- Why: the story's attack beat is carried by the caption, not the picture.
- Done when: on "dove" the crow is at least 25% of the frame width, or the umbrella and boy are in shot so that the speck has an obvious target.
- Suggestion: start the dive bigger and closer to the camera (the crow at about 300 px on "dove", filling the frame by frame 1000). Or frame from behind the boy's umbrella with the crow coming down over it.

**A-6. S2 defect: the attack has no contact.**
- Where: shot 11, frames 1025-1050; crop `crop_s11_attack_s03_end.jpg`.
- Seen: the umbrella flips and the cap flies, but the crow shows only as a dark shape in the top-left corner for a few frames. By frame 1053 it is already sitting on the post beside the boy.
- Expected: the plan says "the crow's feet snag the cap's bobble". The fact sheet says to draw a swoop and scolding, with no wound.
- Why: "attacked" is shown as weather, not as the crow. The crow on the post while the boy is still there reads as nothing having happened.
- Done when: in at least 3 frames on "attacked" (from 1025) the crow's feet or body are visibly at the cap or umbrella, and the crow is not on the post before the door slams at 1069.

**A-7. S2: the cap lies in the caption band.**
- Where: shot 11, frames 1040-1107. The cap is at about y 1330-1420 under "AND ATTACKED".
- Expected: nothing important in y 1290-1440.
- Done when: the cap settles below y 1450 or above y 1280.

### Artist B (shots 13-30)

**B-1. S1 defect: the snow drift is a see-through grey dome.**
- Where: shot 23 (2137-2211) and shot 24 (2212-2289); crop `crop_s24_drift_dome_chest_blob.jpg`.
- Seen: a half-transparent grey ellipse with an outline covers the crow's feet and the rail. The feet, toes and rail show through it, so it looks like a glass dome or a selection bubble.
- Expected: the plan says "a drift up to its belly", which is opaque snow in the same white as the rail snow.
- Why: a viewer sees a render fault on the rule-of-three's payoff shot.
- Done when: no feet or rail lines are visible through the drift at 100%, and the drift's colour matches the rail snow.

**B-2. S1 defect: the flicker in the day/night cycle is right at the limit.**
- Where: shot 15, frames 1468-1510.
- Seen (measured): mean frame grey swings 122 → 30 → 121 → 29 → 121 → 30 → 120, three full dark dips in 36 frames (0.6 s), a whole-frame swing of about 35% of full range. `fingerprint.py flash` counts 2 in the worst second (24.7 s). My count is 3 flash pairs in 1 s. The limit is 3, and the tool does not test red or area.
- Expected: no more than 3 flashes a second; this sits exactly on that line.
- Why: a near-black 5 Hz strobe on a phone is uncomfortable and is a photosensitivity risk. It also reads as a fault, not as passing days.
- Done when: at most 2 dark dips in any 60 frames, or a swing below 20% of full range (for example, keep the night at mean grey 80 or above). Re-run `fingerprint.py flash`.
- Suggestion: 2 slower cycles of 30 frames each, with the window light coming on at night so the change reads as time.

**B-3. S2: the rule of three does not escalate in shot 22.**
- Where: shots 22 (frame 2048) and 23 (frame 2137); crop `crop_s18_jay_s20_flock_s25_s22_s23.jpg` (right pair).
- Seen: shot 22 has no visible snow cap. Shot 23 has a faint white smudge. Shot 24 has a tall cap. At phone size, shots 22 and 23 are the same frame twice.
- Expected (G10b): small cap, then tall cap, then a cap tall enough to tilt.
- Why: an unchanged repeat looks like a freeze or a mistake. The joke needs a visible step each time.
- Done when: at 270x480 the cap is plainly visible in 22, clearly taller in 23 and tilting in 24.

**B-4. S2: a white blob on the crow's chest after the snap.**
- Where: shot 24, frames about 2240-2262; crop frames 2245 and 2250.
- Seen: two white puffs, which look like fallen snow, sit on the chest for about 20 frames, then are gone with no motion.
- Done when: the snow either falls on a visible path off the body, or is not drawn on the chest.

**B-5. S2 pattern (lead's list): the crow is small in shots 10, 21 and 27.**
- Shots 21 and 27 are planned wides with a reason ("one small black shape", loneliness), and I accept them as choices (S3) if the crow stays inside the caption-free area.
- Shot 21: the crow sits at about y 1150-1310, touching the top of the caption band, beside "BUT THE CROW". Done when the crow is clear of y 1290-1440.
- Shot 10 is the real problem (A-5).

**B-6. S3: the jay's arrival pose.**
- Where: shot 18, frames 1705-1756 (crop frame 1756).
- Seen: the jay lies flat along the rail.
- Why: in a story where a bird dies, this can read as a fallen bird.
- Suggestion: a landing flare, wings up and feet forward.

**B-7. S3: the flying crows are drawn as combs.**
- Where: shot 20, frame 1926.
- Seen: the flock birds' wings are rows of spikes.
- Note: they read as birds at phone size, so this is not a defect.

### Artist C (shots 31-49 and the end card)

**C-1. S1 defect: a floating ball hand.**
- Where: shot 42, frames 4052-4130; crop `crop_s32_float_s42_hand_s43_s49.jpg` (frame 4052).
- Seen: the holder's left hand is a white ball on the table with no sleeve or arm connecting it to his body. Only the right arm is drawn.
- Expected: every hand belongs to a visible arm (user rule: no cut or floating hands).
- Done when: a sleeve runs from the shoulder to that ball in every frame of shot 42, or the hand is removed.

**C-2. S1 defect: the payoff lock-on is 7 frames late.**
- Where: shot 48, `human_lockon` swap at 4663; "friend" starts at frame 4656 (`words.json`).
- Expected: S+1 on the stressed vowel, about 4657. More than 6 frames late is a major.
- Why: this is the payoff of the running gag. It should snap on the word, like the crow did.
- Done when: the swap is at frames 4656-4658.

**C-3. S1 pattern: flat gate in the human section.**
- Seen (measured): my rough count (270x480, largest connected region with a 3x3 range of 2 levels or less; not the kit's gate, so use it for ranking only):

  | shot | 45 | 47 | 37 | 38 | 36 |
  |---|---|---|---|---|---|
  | largest flat region | 30% (bare table plus plate) | 13.7% (coat and background) | 12.6% | 8.1% | 6.2% |

  The lead's gate already marks 37, 38, 41, 45 (9%) and 47 as over 4%. The same minor in five shots is one major.
- Why: the "depthlight" look (core shadow, haze, rim) drops out exactly where the moral is spoken. These shots look cheaper than the crow half.
- Done when: every shot from 36 to 49 is under 4% on the kit's flat gate.
- Suggestion: shot 45, put the family's hands, mugs and cocoa steam on the table, or crop the table to the bottom 15%. Shot 47, a core shadow and rim on the coat, and snow-haze planes behind.

**C-4. S2: the radiator wins the frame.**
- Where: shot 39, frames 3784-3869.
- Seen: a grey radiator fills the middle third of the frame, under the caption. The holder is about 20% of the width at the top, and the dusty stone reads as a plate.
- Why: the line is "the wound is old" and the eye lands on a radiator.
- Done when: at phone size the first thing seen is the dusty stone or the man.
- Suggestion: drop the camera to sill height so the dusty stone and cobweb are big in front and he is behind.

**C-5. S2: the replay in the eye is not clipped to the eye.**
- Where: shot 40, frame 3920; crop `crop_s47_eye_s40_reflection_s04_membrane.jpg`.
- Seen: the tiny thrower's head and hand stick out above and to the right of the iris. It reads as a little man standing on the eye, not a reflection. Shot 4 clips its reflection inside the eye correctly.
- Done when: the replay figure is masked to the iris and cornea, as in shot 4.

**C-6. S2: the boy's head loses its outline after the turn.**
- Where: shot 43, frames 4183-4234; crop `crop_s43_outline_s30_s15_flicker.jpg`.
- Seen: after `sleep_turn` the face side of the ball head has no ink line and merges into the white pillow. Frame 4183 still shows a ghost of both faces mid-blend.
- Done when: a full outline is visible around the head from frame 4177 on, with no double face after the 2-frame swap.

**C-7. S2: the family in shot 44 is tiny.**
- Where: shot 44, frame 4283.
- Seen: three heads about 60 px each in a small window. The bottom third is a bright wavy snow edge and a teal blob.
- Done when: the window with the family is at least 40% of the frame width, or the shot goes nearer.

**C-8. S2: the dead body hovers.**
- Where: shots 32 (2990-3088) and 34 (3199-3319); crop frame 3088.
- Seen: the body's shadow sits about 60 px away from it, so the body floats above the snow.
- Why: the plan says "already lies on its side in the snow"; a floating body reads as mid-fall or as a sticker.
- Done when: the shadow touches the body along its underside, with snow lip contact.

**C-9. S3: the holder faces front in shots 46 and 47 (lead's list).**
- Front-on is allowed occasionally, and here it is earned.
- Stronger option: shot 46 in the exact stake-out composition of shots 13, 15 and 30 (the figure big at near left, the door beyond), so "the one freezing on the fence is you" is a visual rhyme and not only a pose.

**C-10. S3: the friend's nudge.**
- Where: shot 49, frame 4732.
- Seen: the salmon sleeve and his arm cross the caption band under "LET".
- Note: arms, not faces, so this is allowed. Watch it.

### Editor

**E-1. FYI (from the lead): loudness range 3.2 LU (want under 3).**
- Cause: the planned 1.16 s beat after "revenge" (the longest silent gap, 1.2 s).
- Severity: low (S3), because it is the user's planned beat.
- Done when: either left as a documented choice, or the gap is shortened to 0.9 s and range is under 3.

**E-2. S3: "DIDN'T GET UP" is enlarged 1.5x on the death line.**
- It is not a joke and it is sincere, but enlargement is the device used for headline beats.
- The death would sit quieter at normal size. This is the user's call.

---

## 5. Gags: does each one show in the render?

| Gag | Status in v1 |
|---|---|
| G1 | No flinch shows. The stone (A-2) and the look-down (A-3) do not. |
| G2 | The reflection is strong. The membrane is late (A-4). |
| G3 | The worm reads, small. The look-up at 522 is 9 frames after the start of "food" (S2, cheap). |
| G4 | The camera-step track shows (shot 7). The boy's turn is on "boy" (751 vs 748). |
| G5 | Weak: no contact (A-5, A-6). |
| G6 | The eye in the gap shows (1164, 19 frames after the start of "inside"; not a stressed word; S3). |
| G7 | The bottle shows. |
| G8 | The leaf lock-on is on "weeks" (+6). The snow arrives about 12-34 frames after "winter" (S3). The flicker is B-2. |
| G9 | The double-take shows on "busy" (+1). |
| G10 | Not visible in shot 22 (B-3). |
| G11 | Lands clean: the cut on "revenge", the boy kind and the birds eating. Best gag in the piece. |
| G12 | Reads; 7 frames late (C-2). |

Rubric, quick (0-2 on each of the ten criteria):

| Gag | Score | Call |
|---|---|---|
| G11 | 18 | keep |
| G12 | 17 | keep |
| G2 | 17 | keep once on the word |
| G9 | 16 | sharpen: the hold is fine, the jay's landing pose is weak |
| G1 | 14 | sharpen: needs A-2 and A-3 |
| G10 | 13 | sharpen: B-3 |
| G5 | 12 | replace the staging, not the idea: A-5 and A-6 |

No trace was found to one reference gag (the catalogue row check was done from the meme plan's trace section, not with the reference videos, which are not on disk). No kit default was pasted in.

## 6. Captions and source tags

- Band: line 1 top at y 1321, capital height 41 px (measured), single lines.
- Red words: STONE, FORGOT, GRUDGE, RUMINATION, YOU, so 5, which is in range 4-6. The tool's reference range of 0.7-3.2% is the reference channel's; ours follows the house rule.
- Enlarged: DIDN'T GET UP, RUMINATION, IS YOU.
- Every caption I saw sits inside x 60-960. Captions were not checked word by word against the narration for every phrase; they were spot-checked on about 60 frames.
- Tags:
  - Marzluff et al., 2010 on shot 4 only ("never forgot").
  - Nolen-Hoeksema et al., 2008 on shots 36-38 ("rumination ... again and again").
  - Witvliet et al., 2001 on shots 39-41 ("the wound is old ... every day").
  - No tag in the fable or on "doesn't punish / is you".
  - This matches `factsheet.md`. The tags sit on the right words.
- Taste: there is no joke anywhere from shot 26 to shot 35 (thinning, death, "the grudge did"), and none on the moral. The quiet zone 2402-4611 is kept.

## 7. What works and must be kept

- Shot 4: the eye with the boy's reflection, the only red in the frame. Shot 29 calls back to it with a dull, frosted eye, and shot 40 with the replay in the man's eye (once clipped). This is the spine of the film.
- Shot 25 (G11): the cut on "revenge" to the boy smiling as he hangs a feeder, and the birds eating 60 cm from the starving crow. True, sad and funny at once.
- Shot 35: the empty post with two worn claw grooves. Shot 34: the clean stone beside the body. These are the most honest pictures in the video.
- The lock-on design (crest up, one eye, dead still) is consistent from shots 3, 7, 13, 16 and 24 to the human version in 48 and 49.
- The colour arc runs from autumn gold, to blue snow, to warm kitchen amber, to the café.
- The crow is huge and well lit in shots 2, 5, 6, 7 and 14, at reference scale.
- Shot 46: the man standing on the crow's post in the snow, arms wrapped, as the payoff image.

## 8. Measurements (ours only: the reference videos are not on disk; ranges come from `kit/reference_ranges.json`)

| Measure | Reference | Ours | Verdict |
|---|---|---|---|
| Size, fps, codec, audio, lengths, black frames | per spec | all PASS (`.check.txt`) | ok |
| Freeze | planned only | 4804-4905, end card only | ok |
| Loudness / true peak | -14 / ≤ -1.5 dBTP | -14.0 / -2.0 | ok |
| Loudness range | under 3 LU | 3.2 | E-1 |
| Whole-frame flashes in the worst second | ≤ 3 | tool 2; my count 3 (shot 15) | B-2 |
| Cuts a minute / typical shot | 7.6-16.1 / 3.6-8.3 s | 37.6 / 1.5 s | house style (about 40 shots), not a fault |
| Frames fully still | 9.2-21.1% | 37.0% | Out. Shots over 50% still: 33 (the dead body, 96 f still, justified), 37 (82%), 39 (69%), end card. Sub-pixel drift is not seen by the tool. |
| Two-line captions | 27-35% | 3.8% | house style (2-3 words), not a fault |
| Flat colour | 70.1-80.3 | 81.4 | edge (C-3) |

## 9. What I checked and how

- One first view of 50 mid-shot frames in order, before any stepping.
- Frames at every beats-file swap (frame -1, +1, +8) and the first and last frame of every shot: 316 frames, viewed as 270x480 contact sheets.
- 1:1 crops for every note above.
- The fixed join check (`.check.txt`), `fingerprint.py check` and `flash` once each.
- A per-frame luminance curve for shots 15 and 41, and a per-shot stillness count.
- Swap frames compared with `words.json` and the vowel frames in `timing.md`.
- The fact sheet, the tags on screen and the captions' emphasis list.

Evidence: `video/crow_resentment/work/critic/` (firstview_*, swaps_*, crop_*).

## 10. What I did not check, and why

- **Sound: not listened to (I cannot hear).** Stress and vowel frames are taken from `timing.md`, and the lead's pause joins still need an ear.
- **Side-by-side comparison with the reference channel**, and any likeness or trace check against reference frames: `reference/shorts/` is empty.
- The flash test is luminance only: red flashes, the area rule and patterns were not tested.
- Motion at speed: motion was judged from swap frames, not a 10 fps strip of every shot. Settles and in-betweens were sampled, not checked frame by frame in all 49 shots.
- Not every caption word was checked against the script; the check was a sample.
- Not checked in this review: the cover, the packaging copy (only read) and the safe zone against a real phone screenshot.

## 11. Questions for the user

None needed for this pass. The flicker in shot 15 (B-2) is fixed for safety, not taste.

## 12. Lines for the owners' guides

- Artist: put every changed prop (bobble, cap, snow) on a 1:1 crop at the swap frame. A drawing B is a new drawing and must be checked on its own.
- Artist: a reflection inside an eye is clipped to the iris, every time.
- Choreographer: take the gag's frame from `timing.md`'s vowel column, not from the shot start, and check every swap against it within 6 frames.
- Artist and Choreographer: any whole-frame light cycle gets no more than 2 dark dips a second. Run `flash` on the part before joining.
