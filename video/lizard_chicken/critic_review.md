# Critic review: lizard_chicken / lizard_v1.mp4 / gate (Review 2, the finished reel)

Reviewed 2026-12-16. File: build/out/lizard_v1.mp4 (1080x1920, 60 fps, 5441 frames, 90.68 s).
Goal: a dark fable that makes betrayal blindness felt. The hero who "rescues" the hens is the one eating them, and the viewer should leave looking at "who is sitting on the rock".

**Sound was measured, not listened to.**

## VERDICT: SEND BACK

There are six majors (S1) and no blockers. The edit, cuts, captions, red words, source tags, the kill, the grade and the swaps all pass. What fails is the drawing and motion layer:
- the lizard is not one character;
- frame 0 does not show the rescue;
- the "Now you will" payoff does not look at us;
- G2 lands late;
- G6b turns the whole body inside a close shot;
- most of the reel is visibly still.

Evidence images are in `work/critic/`.

---

## 1. First view (one frame a second, in order, before any stepping)

- **What I understood:**
  - A grey lizard and a hen at a splash, with a big crowd of hens watching.
  - HERO on a rock and a daisy chain.
  - At night, hens sleep on a log and one goes missing.
  - A black hen starts asking, and the frog gets the blame.
  - Rescue, rescue, rescue as the crowd shrinks, and a feather pile grows on the rock's back.
  - A golden hen asks "where did my friends go?", and he eats her. This is shown, with blood.
  - He crawls through a forest to a new rock and a new flock.
  - The lesson, with ball-head people and a lizard shadow on the wall.
  - Back at the new rock: "Now you will". Then the end card.
- **Where I got lost:**
  - The lizard looks like four different animals: pale grey, black with blue dots, olive-black with small yellow dots, and brown with big yellow rings. At 53 the pale grey lizard at the new rock read to me as a second lizard.
  - Frame 0 read as "lizard beside a startled hen", not as a rescue from water.
  - At "Now you will" I could not tell that he was looking at me.

## 2. Old notes

Review 1 notes were not in the hand-over. None were checked.

## 3. Blockers

None found in what I checked.

## 4. Majors (ranked)

### M1. The lizard is off-model across the artists, and within Artist A's own shots
- **Severity:** S1 Major (pattern). Kind: defect.
- **Owners:**
  - Artist A: `build/lizard_cast.py` and shots 1-3, 8, 10, 12-13, 19-21, 28-30 and 53-55.
  - Artist B: shots 7 and 22-23/31-32 against 4, 6, 9, 15 and 17.
  - Artist C: 33-34 and 44-52.
- **Where:** every lizard shot. The worst joins are at:
  - the cut 329 (shot 3 to 4);
  - the cut 1239 (shot 12 to 13, both Artist A, same locked camera R_CAM);
  - the cut 4935 (shot 52 to 53, the same new rock and flock).
- **Seen:** four different lizards.
  - Pale lavender-grey with faint grey ring outlines and no yellow (A: 188, 976, 1823, 2745, 5107, 5211).
  - A near-black silhouette with blue dotted rings and no garland (A: 1283).
  - Olive-black with rows of small yellow dots (B: 398, 599, 1442).
  - Brown-olive with big yellow rings (B: 2125, 3063; C: 3137, 4198, 4493, 4891).
  - The pale A lizard also sits in B's shot 7 (689), behind the log.
- **Expected:**
  - Lead decision 12: "the lizard dark grey-brown with pale yellow spot rows".
  - Shot list cast: "DARK OLIVE-BLACK with pale yellow rings ... nobody else is dark or wears yellow rings".
  - CRITIC.md: "the same character every time"; any drift is major.
- **Why:**
  - The story is one predator moving from flock to flock. At 53-55 a pale grey lizard sits on the same rock where 44-52 showed an olive one with yellow rings, so the payoff line "who was sitting on the rock" points at what looks like a different animal.
  - The yellow rings are also the mark carried onto the protector's cardigan in 35-40. Without them in A's shots, that rhyme is lost for half the film.
- **Evidence:** `work/critic/lizard_lineup.jpg` (13 frames, 188 to 5211). [seen]
- **Done when:**
  - A line-up of one frame from every lizard shot shows one body colour (dark grey-brown) and the same pale-yellow ring rows, under each scene's light.
  - Shots 12 and 13, and 52 and 53, cut together without a change of look.
- **Suggestions:**
  - (a) Fix the colour once in `lizard_cast.py` (body, ring colour, ring pattern) and remove any per-shot overrides. Night scenes darken it by the grade, not by repainting it.
  - (b) If 13 is meant as "the predator's silhouette", keep his yellow rings and the garland lit by the rim. The lead ruled out any "night hunter" device, so a new look there needs the lead's yes.
- **Lesson:** a cast file shared by three artists needs one colour line in it and a line-up check before render.

### M2. Hook: frame 0 does not read as a lizard lifting a drowning hen out of the water
- **Severity:** S1 Major. Kind: defect.
- **Owner:** Artist A, shot 1.
- **Where:** frame 0 (and the shot through 114).
- **Seen:**
  - The lizard stands on the bank behind and to the right: his foreleg and claws are on land, and no water surrounds him.
  - The hen stands upright in front of his jaw over a white splash ring on a flat sand-gold surface. His jaw is hidden behind her, so no grip shows.
  - From the heave (41) her face turns into profile with a closed eye and the head becomes a small blob (crop 34-60).
  - The bottom 45% of the frame is a dark gradient with nothing in it.
  - The golden ruff is drawn as a row of yellow zigzags that read as teeth at 270x480.
- **Expected:** the shot list asks for a "WATERLINE CLOSE: lens ON the brown water surface ... the lizard's head and neck breaking the surface ... GOLDIE held in his jaws by her back feathers". Hook rule: the hero mid-action, readable at phone size in 1 s.
- **Why:** the hook carries the whole irony (a predator holding a hen, called a rescue). As drawn, at phone size, it reads as a lizard and a startled chicken near a splash, with no water rescue and no grip.
- **Evidence:** `work/critic/hook_f0_270x480.png` and `work/critic/hook_heave_34-60.jpg`. [seen]
- **Done when:** at 270x480, frame 0 shows water around his neck, the jaws visibly closed on the hen's back feathers, and her face toward the lens. Two people who have not seen the script, shown frame 0 for 1 s, say "a lizard pulling a chicken out of water".
- **Suggestions:**
  - (a) Draw the planned waterline: the lens half under the surface, his head and neck rising out of the brown water, her body dangling from his jaw tip, and the water line crossing his neck. The splash sheets come off his jaw, not under her feet.
  - (b) Keep her eyes open and toward the lens after the heave (relief, not a closed-eye profile).
  - (c) Redraw the ruff as rounded black-laced scallops (B's 2465 version), not pointed zigzags.

### M3. Payoff "Now you will": the lizard does not visibly look into the lens
- **Severity:** S1 Major. Kind: defect.
- **Owner:** Artist A (shot 55) and the Choreographer.
- **Where:** shot 55, frames 5167-5254. Planned look at 5192/5206.
- **Seen:**
  - From 5195 to 5206 the head swaps in four drawings, but it ends still in profile facing left: one eye, snout pointing left.
  - The pupil sits in the lower middle of the eye under a heavy lid.
  - The lower half of the frame (y 1100-1920) is plain blue rock.
- **Expected:** the shot list asks for "three-quarter front-left -> front, eyes to the lens". The brief asks for the lizard looking into the lens on the payoff.
- **Why:** this is the payoff of the running device and the last story frame. A profile with a centred pupil reads as looking past us, not at us, so "Now you will" loses its turn on the viewer.
- **Evidence:** `work/critic/payoff_eye_5170_5254.jpg`. [seen]
- **Done when:** at 5254, at 270x480, both eyes are visible, pupils centred toward the camera, and the snout is foreshortened toward the lens. The face sits above y 1290.
- **Suggestions:**
  - (a) A new front view drawing: head toward the lens, both eyes, nostrils showing, the garland in front.
  - (b) Or cut on "you" (5183) to a close front-on drawing, filling the frame and held to 5254, with no motion after it lands.

### M4. G2: the daisy chain lands 13 frames after the stressed vowel of "hero", and it falls from nowhere
- **Severity:** S1 Major. Kind: defect.
- **Owner:** Artist B (shot 6) and the Choreographer.
- **Where:** shot 6. The cut is 556 ("hero", vowel 556); the chain is still in the air at 556-568 and lands at 569-570.
- **Seen:**
  - The chain drops from the empty sky above the rock.
  - Pearl, who should drop it, stands on the ground at the right edge (y about 1250), not above him.
- **Expected:**
  - Gags land 0-3 frames before the stressed vowel. Over 6 frames late is S1.
  - The Director's own note says the drop "lands ON the cut at 'hero' (556) ... a 4 f settle".
- **Why:** HERO is the stressed word and is already red on the caption. The crowning arrives after the word has gone, and with no giver it reads as a falling object rather than the flock crowning him.
- **Evidence:** `work/critic/G2_chain_556-602.jpg`. [measured on frames]
- **Done when:** the chain is round his neck by frame 553-556, and the giver is in frame.
- **Suggestions:**
  - (a) Open shot 6 with the chain already 1-2 drawings from landing, so it latches at 554-556 with a 4-frame settle.
  - (b) Put Pearl on the rock's shoulder, beak open, with the chain leaving her beak in the first frame.

### M5. G6b: the whole lizard turns view inside a close shot, and his body jumps sideways
- **Severity:** S1 Major. Kind: defect.
- **Owner:** Artist C (shot 34) and the Choreographer.
- **Where:** shot 34, 3193-3245.
- **Seen:**
  - The body drawing changes from front-on (legs splayed, 3190) to three-quarter left (3198-3225), back to front (3236), then to three-quarter right (3242).
  - The body mass shifts about 250 px sideways between drawings, at a 590 px close size.
  - It is a black lizard on a near-black rock.
- **Expected:**
  - User rule (2026-12-04): a view turn of a figure inside a shot is a major fault. It needs a cut to a new drawing, or a 1-frame swap only in a wide (figure under 25% of height).
  - The shot list asked only for "head turning left then right".
- **Why:** at phone size, the whole figure flipping and sliding reads as pops, not as a calm "lifeguard scan". The joke needs the body still and only the head sweeping.
- **Evidence:** strip 3176-3290 (my scratch strip; frames named here). [seen]
- **Done when:** in a 10 fps strip of 3176-3290, the body, legs and rock contact stay fixed and only the head and neck change.
- **Suggestions:**
  - (a) Keep the 3190 front body and swap only the head: left, centre, right.
  - (b) Lift the lizard off the rock with a rim or a lighter rock top so the figure separates from the ground.

### M6. The picture is still most of the time
- **Severity:** S1 Major (pattern). Kind: defect.
- **Owner:** the Choreographer (loops and camera), and the artists' idle layers.
- **Where:** the whole reel. These shots are 90-99% still frames: 3, 6-12, 15, 24-28, 31, 33-36, 41-48, 50-52 and 55.
- **Seen:**
  - 64.6% of frames change on under 0.15% of the picture.
  - Picture changing per moving frame: 1.6%.
  - Still runs of 1.2-1.6 s:
    - 780-867 (shot 8);
    - 1143-1238 (shot 12, a planned cold hold);
    - 2441-2530 (shot 25);
    - 3466-3541 (shot 36);
    - 4357-4440 (shot 46);
    - 4700-4793 (shot 50).
- **Expected:**
  - Reference: still frames 9-21%, picture changing 3.6-5.8%. This is a tight style measure.
  - Checklist 97: "over 25% is dead".
  - Holds stay alive with a visible camera drift and one small loop. The breath loops (2.5 px) and slow pushes are below what a phone shows.
- **Why:** on a phone it plays as a slideshow of stills between cuts. The reference looks expensive because something small is always moving.
- **Evidence:** `work/critic/fingerprint_check.txt`, plus my per-shot stillness count. [measured]
- **Done when:** `fingerprint.py check` gives still frames 25% or less and picture changing 3% or more, with no still run over 1.2 s outside the planned deadpans (12, 28 and 50, named in the beats).
- **Suggestions:**
  - (a) Camera drift of about 4% a second on every non-deadpan shot.
  - (b) One readable loop per figure: blink, head bob, feather ruffle, water shimmer, flickering stars.
  - Quiet does not have to mean frozen.

## 5. Patterns and minors (S2)

### m1. Goldie's body colour changes between artists
- **Owners:** Artist A (1-3, 29) against Artist B (4, 7, 24-27).
- **Seen:**
  - A draws her mud-khaki with a zigzag ruff (57, 2808).
  - B draws her bright golden-yellow with a scalloped black-laced ruff (2465, 2645).
  - She jumps from yellow (2645) to khaki (2808) across the kill.
- **Why:** the ruff keeps her identifiable, but the change weakens "the hen from frame 0 is the last chicken".
- **Evidence:** `work/critic/goldie_lineup.jpg`.
- **Done when:** one body colour and one ruff design in all of 1-29.

### m2. The garland states do not read
- **Owners:** Artist A and Artist B.
- **Seen:**
  - Shot 13 (1239-1328, "wilting") has no garland on the silhouette.
  - Shot 17 (1626) and 19-21 (1823, 2013) show cream-white daisies that look fresh.
  - The first readable change is brown at 22.
  - Fresh (6-12), brown (22-30), dead (31-34) and fresh2 (44-55) are correct.
- **Evidence:** `work/critic/garland_states.jpg`.
- **Done when:** "wilting" is visibly drooped or browning at phone size in 13-21, and present in 13.

### m3. Two shots with no face
- **Owners:** Artist B (shot 14) and Artist A (shot 30).
- **Seen:**
  - Shot 14, 1345-1391: after the "gone" swap only the log end and a feather remain, for 46 frames.
  - Shot 30, 2861-2943: only the lizard's snout tip at the top, no eye.
- **Expected:** every shot has a face.
- **Done when:** an eye is in frame on every frame. Suggestions:
  - shot 14: a hen on the far end of the log opens one eye at the gap;
  - shot 30: lower the snout to show the eye looking down at the pile.

### m4. Gag reads too small at phone size
- **Owners:** Artist A (G1) and Artist B (G3).
- **G1 crowd turn (202):** it latches on time (1 frame before the vowel), but the crowd is a blurred band of 20 px hens, so it reads as texture. The 294 "mouth curl" changes 0.26% of the picture and is invisible.
- **G3 tongue (968):** on time, but the tongue points up-left into the sky, away from Dot, who sleeps at the lower left. The shot list says "toward the sleeping hens", so the target of the joke is missing.
- **Evidence:** `work/critic/G1_crowd_198_206.jpg` and `work/critic/G3_tongue_960_990.jpg`.
- **Done when:**
  - G1: at 270x480 the before and after differ visibly (fewer, larger front-row faces turning).
  - G3: the tongue tip ends within a head's width of Dot.

### m5. Caption contrast
- **Owners:** Artist B (25-27) and Artist C (43).
- **Seen:**
  - White captions sit on Goldie's yellow body and ruff in 25-27 (2399-2693: "LOOKED UP", "DO YOU KNOW WHERE", "MY FRIENDS WENT?").
  - "EVEN IN / WHOLE COUNTRIES" (4029-4146) sits on pale cream steps.
  - The outline holds them readable, but they are the weakest in the reel.
  - No face is under the band in any shot.
- **Evidence:** `work/critic/band_shots1-28.jpg` and `band_shots29-55.jpg`.
- **Done when:** the band y 1290-1440 is a mid-to-dark field in those shots (lower Goldie's body or raise her, darken the step treads).

### m6. Caption chunking
- **Owner:** the Editor.
- **Seen:** 53 of 94 phrases are 2 words, and two-line captions are 6.5% against the reference's 27-35%. The Editor's own rule is 3-7 words a phrase.
- **Note:** the red-word frame share is 10.9% (against 0.7-3.2%). Only 5 red items are used, but each holds about 1.5-2 s. This is FYI, and it follows from the long phrases.
- **Done when:** the two-line share is 20% or more, and phrases are 3+ words where the voice allows.

### m7. Shot 30 ground, a question
- **Owner:** Artist A.
- **Seen:** 2861-2943 covers about 60% of the frame with scattered grey discs (pebbles) on near-black. At phone size this is close to the speckle that read as dirt last time.
- **Question:** is this meant as gravel? If so, fewer and larger stones would read as stones.

### m8. Shot 34 figure and ground
- **Owner:** Artist C.
- **Seen:** a black lizard on a black rock; mean luminance 91, 40% of the frame dark. Covered under M5, suggestion (b).

## 6. Preferences (S3)

- Shot 5 (467-556): the crowd-surf lizard is hard to find among the hens at phone size. A lighter rim on him would help.
- G5's crowd "eruption" (1780/1874/1955) is small. The identical rescue pose and the shrinking crowd already carry the joke.

## 7. FYI (no action)

- **Overall brightness:** 38.4 against 48-65 (OUT). Expected for a night-heavy story. No night scene is flat black (5th to 95th percentile spread is at least 85 levels in every shot).
- **The Smith & Freyd 2014 tag** slides in on "homes" (3909). The paper is about institutions, but the placement is lead decision 10, so it is not re-opened.
- **Cuts a minute (39) and typical shot (1.6 s)** are out against the reference. This follows the user's 2-seconds-a-shot rule, not a fault.
- **Quietest moments below the voice, and the 1.3 s gap:** voice only, and the lead's beats. Both expected.

## 8. What works and must stay

- **The kill (shot 29):**
  - Anticipation 2798-2812 with the jaws open.
  - Strike latched at 2814, 2 frames before the measured vowel onset (about 2816).
  - Golden and white feather burst, flat red spatter on the rock, no gag.
  - Hard cut to the golden feather landing on the pile at 2861.
  - It reads at phone size. Keep it exactly.
- **The lizard-shadow device** in the lesson (36, 40, 41, 42, 43): it carries "you can't see it" with no words, and the people are generic with no flags, emblems or leaders. Keep.
- **G5:** the identical rescue drawing three times, with the light going from day to sunset to night and the crowd shrinking, then the hoist on "trust". Keep.
- **G4b frog:** the glare at 1425 on the "blamed" vowel (I measured the voiced onset at about 1425-1426, not the timing sheet's 1418). The frog's eyes go round, then it sinks. Clear at phone size.
- **Red words:** HERO (mud), MISSING (night water), BETRAYAL BLINDNESS (dark hedge), PROTECTING (dark hens) and ROCK (night water). All are on dark or cool fields.
- **THE ROCK pile:**
  - one white feather at 1150-1283;
  - a full dark pile at 2125-2220;
  - the golden feather on top at 2861;
  - an empty hollow at the new rock at 4493.
  - It reads as growing.
- **Edit:** all 55 cuts are hard cuts 0-2 frames after their word's first frame. Frame 0 has a picture and voice.

## 9. Measurements

| Item | Reference | Ours | Verdict |
|---|---|---|---|
| File | 1080x1920, 60, H.264 High, bt709 | same, 5441 frames | pass |
| Loudness / peak / LRA | -14 ±0.5 / ≤ -1.5 / <3 | -14.0 / -2.4 / 2.9 | pass |
| Black frames / flashes / longest identical run | 0 / ≤3 / small | 0 / 0 / 2 | pass |
| Frames fully still | 9-21% | 64.6% | **OUT (M6)** |
| Picture changing per moving frame | 3.6-5.8% | 1.6% | **OUT (M6)** |
| Longest full stillness | 1.2-4.2 s | 1.6 s | in |
| Colour strength / flat colour | 23-43 / 70-80% | 33 / 78.3% | in |
| Brightness | 48-65 | 38.4 | out (FYI, night) |
| Dark line and black | 4-23% | 29.8% | out (night; looked: blacks neutral) |
| Blacks (darkest 1%, blue minus red) | neutral | -5 to +7 in every shot | pass |
| Caption top / cap height | 1321 / 42 | 1321 / 41 | pass |
| Two-line captions | 27-35% | 6.5% | out (m6) |
| Red words | 3-6 words | 5 items (6 words) | pass |
| Cuts on word start (0-2 f) | all | 55/55 | pass |
| Swap scan (72 listed swaps): dissolves / pop-backs | 0 / 0 | 0 / 0 | pass |
| Gag landings against the vowel | 0-3 f early | G1 -1, G3 -1, G4b -1, G5 within 2, kill -2, **G2 +13** | G2 fails |

## 10. What I checked and how

- `fingerprint.py check` and `flash` on the file.
- First view at 1 frame a second (91 frames).
- One middle frame per shot at 270x480 (56 tiles).
- Caption band crops for every shot.
- Frame strips for the hook, G1, G2, G3, G4b, G5, the kill, G6b and the payoff.
- Pop scan: every frame, A to B and back within 1-4 frames.
- Ghost scan: every frame tested as a mix of its neighbours, and each of the 72 listed swap frames tested for a 1-frame latch.
- Cut detection against the shot list and words.json.
- Voice onset envelopes (narration.wav, per frame) for hundreds, hero, said, blamed, another x3, trust, ate, drowning, you and will.
- Per-shot black-point colour and luminance spread.
- Source-tag in and out frames.
- Line-ups of the lizard, Goldie and the garland.

## 11. What I did not check

- **Sound was not listened to:** voice, delivery, the five room-tone inserts.
- **Not every frame was looked at.** Sampled as above; motion was judged from strips, not at speed.
- The factsheet claims were not re-verified (decided at Review 1 and by the lead).
- The cover and Instagram caption were not reviewed. The YouTube title is 59 characters, under 90.
- The end card content was not reviewed (the user's own card).
- No side-by-side `pair` frames with the reference were made. The scorecard numbers stood in, which is a gap for drawing finish.

## 12. Questions for the user

- None that block. The colour for M1 is already decided by the lead: dark grey-brown with pale yellow spot rows.

## 13. Lines for the owners' guides (majors that should not recur)

- **ARTIST (shared cast):** before render, line up one frame of the shared character from every artist's shots in one image. Any difference in body colour, marking or accessory state fails.
- **ARTIST (hook):** test frame 0 at 270x480 against the shot list's "seen" sentence. If the action word ("lifting out of the water") cannot be pointed to, redraw.
- **CHOREOGRAPHER:** a "look into the lens" payoff ends on a front drawing with both eyes, never a profile with a centred pupil. A scan moves the head only.
- **CHOREOGRAPHER:** a falling prop gag must land by the stressed vowel. Start it in the air close to the target, not from the top of frame on the cut.
