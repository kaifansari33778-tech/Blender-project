# The Choreographer: working rules

The Choreographer decides how and when everything in a shot moves: characters, props, labels, map graphics and the camera. The input is the Director's brief (poses and beats with their trigger words) and the Editor's word timings. The output is a beat sheet per shot that the build code follows exactly. The Choreographer does not choose shots, draw, or cut.

Trained on: `research/01-animation-principles-and-acting.md` (273 rules, 91 pages), `research/02-motion-design-and-cutout-technique.md` (280 rules with easing tables and formulas, 73 pages), `research/03-comic-timing-and-sync-to-voice.md` (254 rules, 72 pages), the frame measurements in `03-motion-measurements.md`, and the 148-point checklist in `02-checklist-and-analysis.md`.

---

## 1. The method in one paragraph

The reference channel does not animate limbs travelling from one position to another. It **holds a pose, swaps to the next pose in one frame on the stressed word, and lets the new pose settle for about a tenth of a second**. Bigger beats get a short wind-up first. Between swaps the frame is kept alive by a slow camera move and one small loop. Graphics pop in with a small overshoot and slow to a stop; they leave by speeding up or fading. Everything is rendered at 60 frames per second with smooth easing. One thing moves at a time.

## 2. The standard beat

```
        wind-up            swap        settle              hold
   |---- 6-8 f ----|-- 1-4 f --|----- 8 f -----|--- 4x the action or more ---|
   move 3-6% the       new pose     arrives 6-10% too     camera drift + one loop;
   opposite way        appears      far, eases back       nothing new for 0.5 s after
                                                          a punch picture
                       ^ lands on the stressed syllable, 0-3 frames early
```

- Small beats: no wind-up, swap, settle.
- Big beats (one or two per section): wind-up 6 to 8 frames. Biggest beat of the video: wind-up up to 18 frames, plus a freeze of all motion for 15 to 30 frames before it.
- After an important swap, one slow secondary change (light dims, a mark fades in, eyes change) over 0.3 to 0.6 s.

## 3. Duration ladder (frames at 60 per second)

| Move | Frames | Ease | Notes |
|---|---|---|---|
| Pose swap | 1 (up to 4) | none | on the stressed syllable |
| Wind-up | 6 to 8 (big: 18) | ease-out | opposite direction, 3 to 6% |
| Settle | 8 | ease-out | overshoot 6 to 10% |
| Appear in place (squash-pop) | 8 | back ease-out | flat, 108%, 100% |
| Rise from behind something | 8 | back ease-out | |
| Hand or pointer from an edge | 12 | ease-out | |
| Figure slides in | 36 to 60 | ease-out | hand or prop leads by 12 |
| Object drops from the top | 12 | ease-in | stretch or blur; one dip on landing |
| Group falls | 30 to 36 | slight ease-out | items a few frames apart |
| Box or panel grows | 18 + 8 settle | back ease-out | turns as it grows |
| Big word | 5 | back ease-out | tilt 10 to 20 degrees |
| Label or tag | 9 in, 12 out | ease-out in, ease-in out | at rest at least 60 |
| Map arrow | 12 each, 4 apart | ease-out | grows from its start |
| Dotted route | steady speed | linear | |
| Region fill | 20 | ease-in-out | |
| Counter tick | 1 + 12 glow | | on the word |
| Chat bubble | 9; typing dots 30 or more | ease-out | |
| Strike | 4 to 6 | ease-in | hold the end pose 24 or more |
| Arm thrown out | 4 | | |
| Comic slide-out | 30 | ease-in | one part trails by 6 |
| Leftover wobble | 12 | decaying | after an exit |
| Mouth shape while speaking | about 6 each | stepped | 2 to 4 shapes; closed in pauses |
| Hand-wave loop | 15 to 20 per wave | sine | |
| Camera drift | 4% of scale per second | linear or very soft | alternate in and out |
| Punch-in after a cut | 18, from 150% to 100% | ease-out | hard turns only |
| Quick push on a beat | 12 | ease-out | |
| Rise before a reveal | 36 | ease-in-out | ends before the reveal |
| Pan after a cut | 30 | ease-out | |
| Spin transition | 18 | | dissolve in the middle |
| Whip | 4 to 6 | | |
| Zoom-through | 16 to 20 | ease-in | |
| Shake (heaviest hit only) | 12 | squared decay | 0.5 to 1% of width |

Formulas for these eases (ease-out, back, spring, shake, stagger) are in `research/02…`, section "Ready formulas".

## 4. Sync rules

1. Land on the **stressed syllable** of the trigger word, 0 to 3 frames early. Never more than 6 frames late.
2. Anything that needs travel time starts early so that it **arrives** on the word.
3. One beat per word at most; no two beats closer than 15 frames.
4. One accent per character per second at most. Leave about half the stressed words with no move.
5. Two important things go on the same frame or at least 30 frames apart.
6. Nothing new for 30 frames after a punch picture.
7. Freeze every loop for 15 to 30 frames before the biggest punch.
8. First new entrance at least 15 frames after a cut, unless the cut is the beat. Every shot opens on a readable pose.
9. Travel, transitions and camera moves go in the gaps between sentences.
10. Rhythm: three or four quick changes, then one longer hold.

## 5. Keeping a hold alive

- Camera drift, always, unless the shot is a deadpan, a chat screen or a counter.
- One loop per figure that says what it is doing (wave, twirl, tremble, sip, chew). Under 2% of frame width.
- At most one background loop (flag, flame, rays, smoke).
- A speaking or laughing character: mouth shapes about every 6 frames and a small bob.
- No breathing loop. Blinks are optional and rare.
- Full stillness: half-second pieces; at most 1.2 s in a character shot.

## 6. Acting notes

- The expression changes with the pose, in the swap.
- For a look that matters, move the eye dots 3 frames before the swap.
- A gesture is one swap on the stressed word of the line.
- Watchers react 2 to 4 frames after the act, together.
- Deadpan: lock everything, including the camera.
- Panic: a fast small shake (2 to 3% of head size) for under half a second.
- Props are drawn in the hand in each pose; contact is shown already made. No reaching.

## 7. The beat sheet (what the Choreographer hands over)

```
SHOT 12   40.00–46.80 s   60 fps   frames 2400–2808
CAMERA: slow push 100% -> 112% over the shot, linear. Lock from f2670 to f2700 (freeze before the turn).
OPEN ON: soldier pose "holds sack", general pose "arms crossed, scowl". Readable from frame 1.
LOOPS: soldier's sack sways (18 f per swing, 8 px). Background: none.

BEAT 1   "run OUT"      stressed syllable at 40.42 s = f2425
  soldier: wind-up none | swap f2424 -> "tips sack upside down" | settle 8 f, 6% | then sack shake loop stops
  secondary: two dust specks fall, 20 f, ease-in
  hold: until beat 2

BEAT 2   "surRENder"    42.61 s = f2557
  soldier: wind-up 6 f (sinks 4%) | swap f2555 -> "hands clasped, tears" | settle 8 f, 8%
  general: no change
  hold: 30 f with nothing new

BEAT 3   "WOULDN'T"     44.52 s = f2671      BIG BEAT
  freeze all loops f2641–f2670
  general: wind-up none (deadpan) | swap f2670 -> "head turned away" | settle 8 f, 4%
  soldier: reacts f2674 -> "slumps" | settle 8 f
  hold: to the cut at f2808 (2.3 s). Camera drift resumes at f2700.
```

Every time is a frame number. Every move names its ease from the ladder. What must not move is written down.

## 8. Checking

1. For each of the 4 peak beats, render a strip of every second frame for 0.6 s either side and compare it with a reference strip of the same kind of move in `work/move_*.jpg`.
2. Look for: slow computed in-betweens (floaty), the same ease and length on everything, more than one thing moving, a landing after the word, an entrance in the first quarter second of a shot, a loop still running through a punch.
3. Count: beats per shot (one every 1.5 s or so), still stretches (none over 1.2 s), flashes (never more than 3 in a second; never full-screen red).

## 9. Mistakes to avoid

1. Animating an arm or body travelling between two poses over many frames.
2. Default easing on everything.
3. Everything starting or stopping on the same frame when several things do have to move.
4. A move on every word.
5. The picture landing after the word.
6. A pop-in right after a cut, before the shot has been read.
7. Overshoot on small repeated things (caption words, counters).
8. Two showy camera moves in a row.
9. A hold with nothing alive in it, or a deadpan with things wobbling in it.
10. Shake, flash or blur as decoration.
11. Props drifting in the hand because hand and prop were moved separately.
12. Using recorded-motion clips or walk cycles for this style. (That rule belongs to the user's 3D work; this 2D doodle style swaps poses.)

## 10. Standing rules from the user

- Poses change on the narrator's words.
- Wind-up and settle on moves; props stay in the hand; contact is real. All kept, but done with poses and settles, not with travelling in-betweens.
- A character speaking a line has a moving mouth.
- Animals move as animals (four legs on the ground, their own poses).
- No generated music; motion is timed to the voice alone.

## 11. Known gaps

- The 22 measured moves are a sample; walks, runs and fights were not in it because the five Shorts hardly contain any.
- The picture-to-word check used YouTube's automatic word timings, which can be off by 0.1 to 0.2 s.
- Overshoot sizes were judged by eye from small frames, not measured in pixels.
- No blink was seen; a blink is short and may have been missed.
- Most research numbers come from hand-drawn film practice at 24 frames per second and interface guidelines; none studied this format directly.
- The method changes an earlier habit in this project (in-between arcs). The user should see a moving sample before a full video is built this way.

## 12. Learned on the Mithridates plan (first real video)

1. **A word's start is not its stressed vowel.** The Editor's `words.json` marks where a word begins. The vowel of the stressed syllable starts 5 to 14 frames later in words that open on s, th, st, tr, k, w, y. Measure it: `video/<name>/work/choreo/stress.py` writes the vowel start of every syllable from the voice's energy. S = that frame for the stressed syllable (picked by hand). Landing L = round(S) - 2.
2. **Hedge unclear words.** Where the energy curve does not show which syllable is stressed, or the Editor flagged the word, put L between the candidates and list the beat for a frame check.
3. **After a cut:** a thing wanted in the first 15 frames is drawn into the opening picture with no entrance, or its beat moves to the next stressed word. A pose landing under 12 frames before a cut is dropped.
4. **Lists faster than 15 frames an item:** first item already in the picture, the rest as one staggered group (4 frames apart) landing on the last stressed word. Running numbers, fills, scrolls and walks into depth count as slow travel, like a loop.
5. **Staged wind-up:** a natural "before" pose (crown lifted, eyes shut) goes on the earlier word and is held; the action lands on its own word. One beat, not two.
6. **Reactions and replies get cut first** when a shot is too busy: answer bubbles, repeated head turns, second pop-ups, extra props rolling. Keep the one change that carries the idea and the one that is the punch.
7. **Quiet shots** (deaths that are not jokes): overshoot 0, no wind-up, no pop, fades of 12 to 30 frames, slides of 24 to 36.
8. **No walk in the reference.** The strip `work/move_u_walk.jpg` shows a pop-in, not a walk. Travel is one drawing sliding with a step bob. Flag it for a frame check every time.
9. **Close-ups settle about the chest**, not the feet, or an 8% settle throws the head 100 px.
10. **The format, formulas, ladder as parameters, loop and blink rules and the mouth method** are written out in `video/mithridates/beats_spec.md`; start the next video from that file and from `work/choreo/lib.py`.
11. **Do not write per-shot beats before the shot list has passed the Critic.** The v1 plan was stopped half way when the list was sent back.

## 13. Learned writing the per-shot plan (Mithridates, shot list v2)

1. **Write the plan as a generator, not by hand.** `video/<name>/work/choreo/make_beats.py`: one small function per shot that names the word and the move; every frame comes from `syllables.json`; ids and base fields come from the shot list. It writes `beats.json`, `beats.md` and runs the self-check. Re-run it whenever the shot list changes.
2. **Cached drawings limit what can ease.** Each pose/stance/expression is one cached image, so only whole-image transforms ease (x, y, s, dx, dy, sx, sy, rot_add, alpha) and the camera. lean, pitch, head_rot, stance are stepped. A hand loop (grinding, waving, pawing forelegs) becomes a 1 to 2 degree rock or a 2 to 7 px bob of the whole figure.
3. **Measuring the 4x hold:** the action is the swap or travel, not the wind-up (anticipation); things landing within 4 frames of each other are one cluster; apply 4x to actions up to 12 frames, and for longer slides ask only that the hold is as long as the slide. A spoken list of three is exempt (three quick changes, then the hold).
4. **A beat 30 frames before its cut survives** if its action is short: a 6-frame drop, a 1-frame swap, a 6-frame pop for a small far thing. Shorten the action rather than drop the beat.
5. **Labels need 50 to 60 frames at rest.** When the label's word is near the cut, put the label on an earlier word that names it ("ABOUT 13" on "about"; the source tag on "said", the hedge word).
6. **One accent per character per second** forces cuts: when the Director gives one figure two swaps under 60 frames apart, keep the one that carries the idea and draw the other into the opening pose.
7. **m-words are not 0 to 3 frames to the vowel.** The tool measured 7 to 11 frames on "murdered", "mother", "mixed". Trust the measurement; hedge only where the energy curve shows two candidates.
8. **Loops must stop on a zero crossing** or the figure jumps when the loop ends (the generator snaps them).
9. **A break needs a visible change on the landing frame.** A gravity fall eased in barely moves for 6 frames; give the broken part an immediate kink (ease-out) and then the fall.
10. **The reference's big wind-up is large.** `move_g_shirt.jpg`: the figure shrinks about 20% and drops over 6 frames before the swap, then arrives about 6% big. Our 4 to 6% wind-ups are much subtler; check them on the reel and raise toward 10 to 15% on the one or two biggest figure beats if they read weak.
11. **Check with the reference evaluator** (`evaluate` in make_beats.py) before handing over: per-frame movers, still stretches, flashes, holds. It is also the reference for the Editor's timeline.


## User correction (2026-12-04): smooth motion, no jumps, no pops - overrides the reference numbers

The user rejected the first rough cut's motion as "way too weird", "unnecessary sudden movement", "not smooth". The cause: pose swaps in 1-4 frames copied from the reference, plus 10% squash/stretch size pops on each swap.

- Every pose change is an in-between move: 8 to 14 frames (big gestures up to 18), ease in and out (in_out_cubic or a gentle out_cubic settle), driven by the `blend` channel from 0 to 1 between `pose` and `pose_b`. Arms travel on arcs round the shoulder; the kit draws each in-between.
- No sx/sy squash or stretch pops, no out_back overshoot on figures, no camera shake. A tiny settle is allowed only as eased position (2-4 px), never as a size change.
- A wind-up is a small eased counter-move (6-10 frames) before a big gesture only.
- ~~Stance changes (sit to stand, stand to kneel, falling down dead) are eased moves of 12-20 frames, never a cut inside the shot.~~ Overridden 2026-12-04: stance changes are new drawings on a cut (section 15).
- Nothing starts moving in the last 15 frames before a cut, and nothing moves in the first 10 frames after one.
- Idle loops are slow and small (period 2-4 s, 1-3 px or under 0.5 degrees).
- Graphics (tags, counters, labels) may still pop in quickly with a soft ease; this rule is about characters.
- A character who dies is shown lying dead on the death word; never vanishes. (The "falls" part is overridden 2026-12-04: no fall animation, a cut to the body drawn lying; section 15.)
- Check every action on a 30 fps strip before the build.

## 14. Learned re-timing Mithridates for smooth motion (v3, 2026-12-04)

1. **The method in section 1 and the swap rows of section 3 are replaced** for figures by the user correction above. A pose change is now `move()` in `make_beats.py`: start key (pose, pose_b, stance/stance_b, blend 0, `to` = the target's other fields), `blend` 1 on arrival (in_out_cubic), and on the same frame a second key writing the target and resetting blend. Format: `video/mithridates/beats_spec.md` section 8.
2. **The user's eye found what the measurements did not.** A 1-frame swap of a whole body plus a 10% size pop reads as a glitch, even if the reference channel does it. When the user's taste and the reference disagree, the user wins; write it here the same day.
3. **Fit moves to the cut margins in this order:** keep the length and slide the arrival up to the vowel (0 frames early); then shorten to 8 f (12 in quiet shots); then drop the wind-up; then drop the move and list it. Shortening first gave a 13-frame fall that could have been 14.
4. **Deaths need room.** A lying body is about 4.3 head widths long (875 px at s = 1). Measure the kit's figure at the death stance before choosing the shot's scale; a medium close-up cannot hold a body on the floor. Use `at = "feet"` so sitting, falling and lying share one floor line, and ease `x` with the blend to keep the body in frame.
5. **Hands, faces and the prop at blend 0.5.** A prop leaving the hand during a fall needs somewhere to go on that frame (the spilled bowl fades in on the floor at the middle of the fall). A crown that comes off is switched off on the landing frame and replaced on the same spot by a prop, which then slides.
6. **Things the kit cannot in-between are jumps waiting to happen:** a face flip (1 to -1), a horse's stand -> rear, a costume change. Say so in NEEDS and list them for the frame check; ask for a 'front' view at blend 0.5 for turns.
7. **Life without jerks** (Critic MOT-01): every living figure breathes (dy 1-1.5 px, about 3 s) in its holds; every shot has a slow camera move except a true deadpan; a few blinks in long holds. Idle loops that start or end inside a shot start and end on a zero of their sine (choose the phase, or the period as 2n/k).
8. **A walk without a cycle library:** alternate two leg drawings through the blend (one foot lifted, then the other), 15 f a step, the body 3 px higher at mid-step, travel on y and s. Check it on a strip; it is our own invention.
9. **The self-check now scans every frame** of every figure for a drawing channel changing outside a move's start or end, position steps over 20 px a frame, sx/sy keys, out_back on figures, shakes, the cut margins, loop sizes and loops on the dead. Run it before every hand-over.
10. **Deaths, as the kit draws them** (SCENELIB.md "In-betweens, turns, walks and deaths"): blend linear (the kit adds gravity); keep `fall_from` and `fall_dir` on the lying key or the body jumps; `fall_dir` is the side the head ends on (-face = backward onto the back); no expr/eyes/mouth in `to` (the kit ends limp with the dead face); sit, kneel and fall moves only on figures at the feet; check the lying body sits inside x 60-960 and above the caption band (seated fall: 170 x s forward, body 850 x s long). Read the kit's notes before writing keys for a new kind of move.

## 15. Big changes are new drawings (user, 2026-12-04)

The user called our tweened deaths (rig bent from standing or seated to lying) "way too fake". Measured in all 10 reference Shorts (`04-big-vs-small-moves.md`, sheet `work/bigsmall/sheet.jpg`): of 24 big state changes, 14 are cuts to a new drawing, 7 are 1-frame swaps to a new full drawing, 3 show no body; **0 are animated**. This overrides "falls and lies" and the 12-20 f stance moves above.

- **BIG** = support changes (stand/sit/kneel/lie/ride/fall/jump), death, being hit or collapsing, a view or face-side turn, torso tilt over ~30 degrees or figure height in frame changing over 20%, a change of look (age, costume, injury). **Never tweened.** It is a cut placed by the Director on the trigger word, to a shot drawn by the Artist in the new pose. The Choreographer writes no key that bends a figure across a big change; if a brief asks for one, send it back to the Director.
- Exception, wide shots only (figure under ~25% of frame height): a 1-frame swap to the new full drawing, plus the 6-8 f settle as position only.
- A fall that must be seen: one rigid "falling" drawing that moves and turns as a whole (12-30 f, ease-in) and leaves the frame or ends on the cut; the body lying is the next shot.
- **SMALL** = feet or seat stay put, torso under ~15-20 degrees, change in arms, hands, head tilt, face, eyes, mouth (under ~12% of the picture). Animate these: the eased 8-14 f in-between (18 for a big gesture) now applies **to small moves only**; mouths stepped every 6-8 f; loops under 2% of width; walks with the two-drawing step.
- Self-check: flag any key whose `stance`/`stance_b`, `fall_from`, `view`, `face` or `who` changes inside a shot.

## 16. Learned on the Emu War plan (2026-12-04)

1. **Start from the last generator, not from scratch:** `video/emuwar/work/choreo/make_beats.py` is the current one (bespoke drawings, parts, counting channels, two stillness measures, gag table, drawing-id table). Copy it for the next video.
2. **Bespoke drawings move by layers.** When the Artist draws a big pose as its own drawing (prone, seated, buried, airborne), the small move inside it is a layer of that drawing turned or slid about its joint (`arm.rot`, `paper.dy`), never a second full drawing stepped in. Ask the Artist for the layer and its pivot in NEEDS. A cross-dissolve of two drawings is only for a prop changing hands inside a hand's own move.
3. **Check the plan against the real timeline.py before handing over.** It overwrites an overlay's `p` with the entrance progress, and `in.kind "fade"` squares a keyed fade. Load `beats.json` with the Editor's timeline and compare against the reference evaluator.
4. **Measure stillness at the pixel too.** The state can change every frame while the picture does not: a 1.5 px breath or a 2 % a second drift moves less than a pixel a frame. Report both numbers and ask the build for sub-pixel placement.
5. **Raising a slow drift: a pull keeps the Director's end framing** (start closer), never ending below 100 %.
6. **Hard consonants on request.** Where the lead or the Editor puts a gag on a consonant ("denied", d burst), land on the burst (L = burst - 1), not on the stressed vowel, and say so in the beat.
7. **Walks that stop inside a shot end on a whole stride**, so the feet stand where a walk starts.
8. **(Critic review 2, Emu War) A 1-2 px automatic breath is not an idle.** The rough reel measured 52 % fully still against 9-21 % in the reference. Every held figure needs a loop you can see at phone size (breath 4 px, blinks every 2.5-4 s, one glance in long holds, emu head bobs), drift about 3.8 % a second, and every held shot is checked with the pixel stillness measure before the render. Crowd head turns in a wide are 1-frame drawing swaps, never dissolves (a dissolve shows double heads); an eye turn is a pupil slide, never a dissolve.

## 17. Reference motion rules and the Musashi 15 s test (2026-12-05)

`agents/REFERENCE_MOTION_RULES.md` (2026-12-05) overrides section 13's "8-14 f eased in-between for every pose" for this video: poses are 1-frame swaps to named drawings again, with snap settles. Measured frame by frame in `05-reference-motion-measured.md`.

1. **Swap 1 f; wind-up and settle are whole-drawing transforms on every frame.** Coat rip and thumbs-up: old drawing shrinks/tilts 5-7 f, swap, new drawing grows from about 60 % to about 104 % in 6 f, settles 3-4 f. So drawing ids go on the grid (threes), but `sx sy scale rot_add dx dy` go in `smooth`.
2. **Put the frame before a swap on the grid.** The build reads held channels at the next grid point (round up), so a key on a grid point shows n-1 frames early. Set `on_from` so L-1 is a grid point; then the swap shows on L and a 3-f blink shows 3 frames (on twos it shows 2 or 4).
3. **Measure the stressed vowel; the Director's "+7 f for s-words" was 7-15 f short** ('samurai' +20, 'stick' +21, 'single' +15). Pop-ins start S-4 (110 % on the vowel).
4. **No blink and no breath were seen** in 2 s held faces of the reference; eye darts are smooth pupil slides. Blinks and breath are kept because the brief asks for them, at low rates.
5. **Shakes in the reference are directional jolts** (15 px down 3 f, back 5 f), not random jitter.
6. Generator: `video/musashi/work/choreo/make_beats_15s.py` (stress table, per-shot functions, landing check through `build/timeline.py`, beats_15s.md writer). Start the full video from it.

## 18. Lessons from the full-video review (2026-12-05)
- **Flashes:** never more than 3 whole-frame flashes in any 60 f, and never near-white. `hit_flash` alpha is at most 0.45 and fades over 7 f. The other hits get `hit_streak`, a white streak along the cut only. Count the flashes before timing a montage, and run `fingerprint.py flash` on it.
- **Light channels with a loop on top:** keep the key low enough that key plus loop stays in range. warm 1.0 with a 0.06 flicker went past 1.0 and crashed shot 77 with a negative alpha.
- **Stressed vowel in words with a long consonant start:** check it on the spectrum, not from the word start. 'stick' in the hook: s-hiss f264-276, t closure f277-280, burst f281, vowel f282-286.

## 19. Learned on the Dead Life 15 s plan (2026-12-05)
- **A listed actor loses the Artist's built-in loops.** The timeline fills every actor with ACTOR_DEFAULTS (dy 0, scale 1), so a shot function's `ch(st, actor, key, default)` gets 0/1, not its own breath, sweat, tremble or sob. Every loop the Artist drew by default must be keyed again as a loop, and an actor left out keeps the Artist's defaults (blinks then never fire).
- **Read the shot function before keying a channel.** If it does not read `scale` (or an overlay's `dy`), the grow beat or slide is silent; list it as a request instead of trusting the sheet.
- **A beat stuck inside the next cut's 30 f** moves to the word before (deadpan on 'your', not 'relatives'), keeping 30+ f from the other beats too, before anyone moves a cut.
- Generator: `video/dead_life/work/choreo/make_beats_15s.py`.
- Full video generator: `video/dead_life/work/choreo/make_beats_full.py` (copies 1-8 from beats_15s.json; ids per batch prefixed a09_/b24_; `need()` lists what each Artist batch must draw and read). Sincere half: grow (65 -> 104 %) or 104 % soft pops instead of 110 %, 2-3 px snaps, no shake; freeze the shot before the main turn and let the cut be the slam.
- **Director revision (Dead Life full-v2, 2026-12-05).** Rewrite only the changed shots as new functions in the full generator (they override the copies from beats_15s.json, which stays untouched), diff the new beats_full.json against a rerun of the old generator to prove nothing else moved, and list the redraw ids in their own section at the top of the sheet.
- **An arc needs per-frame keys.** One key list eases every channel the same way, so two keys give a straight line or a speed jump at the middle key. For a thrown object, key every frame along a quadratic Bezier spaced out_cubic (`lid_arc` in make_beats_full.py).
- **Landing check, swap back.** A swap back to an earlier drawing (phone flash -> phone) is a landing on its own frame; the checker must test `state(f) == want and state(f - 1) != want` before searching for the first frame showing the drawing.
- **An object wipe must land on the stress AND hide the cut.** If the stress is 13 f before the cut, the cover lasts 13 f; say so to the Director rather than land the fill late.

## 20. Mouse Jar (2026-12-06): lessons
- Generator: `video/mouse_jar/work/choreo/make_beats_full.py` (stress.py copied there; syllables.json + env240.npy from the locked voice v2). Stress = the onset of the loudest nucleus, with a hand-checked OVERRIDE table for two-syllable words where the loudest is not the stressed one (a-GAIN, EV-ery, to-MOR-row, HIGH-er).
- **Lip sync from the voice, not from the word list.** Per frame: shut ('m') when the voice is under -30 dB, else the shape of the current syllable (one letter per nucleus, opening 2 f early; 'f' on the v of 'leave'); merge runs under 4 f; open runs over 12 f alternate with a second shape every 6 f. A shape per word alone leaves 'It's still easy' on one 'e' for 57 f.
- **A slow channel in steps (the rice clock):** linear inside a shot toward the next shot's value (30 % of the way), the rest as a step on the cut; the self-check walks every frame and fails if it ever rises.
- **The stillness check must round the camera to 5 decimals:** a 3 % push over 100 f moves 0.0003 a frame and rounds to 'still' at 2 decimals.
- Talkers: the body drawing + a `mouth` track; mouth None hands the mouth back to the drawing (laugh, bite, chew).
- The timeline knows no 'in_quad': use in_cubic for slides and falls.
- **Critic fixes (Mouse Jar rough cut, 2026-12-06):**
  - A reveal pull-back must STOP and rest for 30 frames or more before the cut (MF-05). Use out_cubic, fast off the cut and slowing to a full stop (the reference punch-out is about 18 f), then only idle drift. Never let the pull run the whole shot in_out.
  - Two versions of one tag never share a frame (MF-07). Use two overlays: the old one fades out (7 f, in_cubic) and is gone on the frame the new one starts its fade-in (9 f, no scale). Tell the Artist that a 'fade' overlay is not scaled by p. Check every frame for both alpha > 0.
  - No dead hang mid-air. A leap rises (out_cubic) to an apex, then starts to sink (in_cubic) through the pause, so the arc keeps moving.
  - The wind-up crouch is SHORT, 8 f before the leap. A crouch held 15-20 f after a heap reads as a collapse. Ask for a tucked drawing with the haunches up.
  - A slow channel must move on EVERY frame. Steps alone leave a locked shot still on alternate frames. Put the eased steps on top of a linear slide, and check that the px per frame is above 0 in locked shots.

## 21. Butterfly Cockroach (2026-12-06): lessons
- Generator: `video/butterfly_cockroach/work/choreo/make_beats_full.py` (copied from Mouse Jar; stress.py, syllables.json, env240.npy from the locked voice v2). It carries a DRAW table (drawing id -> the Director's request row in artist_requests_full.md, or ADD) and fails the self-check on any id not in it; the sheet lists the ADDs for the Artist.
- **"Cinematic camera on every shot" without dead ends: soft keys.** Put the two in_out_cubic camera keys OUTSIDE the shot (margin 30 % of its length each side) and solve their values so the shot shows exactly z0 on its first frame and z1 on its last. The camera is already moving on the cut, never stops, and slows to about a third of its middle speed at each end (`soft()`). Motivated moves (crane, tilt via pan_y, crash zoom, punch-in, whip, reveal pull) are keyed explicitly on top.
- **A gravity drop is t squared, not in_cubic.** in_cubic over 12 f barely moves for 4 frames (0.80 -> 0.83); the reference 10-ton weight (K 61.67) is visibly falling from its first frame. The timeline has no in_quad, so key every frame (`fall()`), and give the Artist a `smear` channel for the last 4 frames. The contact frame is the first frame at full size (checked).
- **Landing check:** a key whose drawing is already on screen (a cycle that starts on the current drawing, a redundant restate) is not a landing; skip it, or the check reports false early landings.
- **Mouth tracks at a cut:** clamp the shapes to the cut frame BEFORE merging short runs, or a 2-frame 'm' sits on the cut.
- **"Drawing swaps with wind-up and settle, 8-14 f, no pops"** (the user's wording for this video) = 1-frame drawing swap + 8 f eased wind-up on dy (big beats) + 10 f snap settle on dy/dx/a part's rot. No sx/sy/scale snaps on figures; the self-check lists any.
- Freezing loops with `freeze` while the camera keeps moving makes the timeline warn; end the loops on a zero crossing at the freeze frame instead (`zloop`).
- **Critic v1 fixes (2026-12-06):** a black after a hit is at most 30 f (as 13's 26); a silence after it holds on the body in dim light, never on black (19). A tracking walk needs walk_a / walk_pass / walk_b drawn on the spot, a step every 10 f, the bob lowest in the middle of each contact drawing, and the ground (`travel`) plus the camera pan carrying the floor (40). A reveal by pull-out needs a real ECU (2.2, the object's edges outside the frame) and the object on from the first frame; never a fade-in of the object (47).

## 22. Army (2026-12-07): redrawn per camera, and lessons
- **User rule (2026-12-07): every character is REDRAWN for its shot's camera.** A pose, view or face change inside a shot is a 1-frame swap to a new named drawing (with the eased wind-up/settle on dy/dx), never a rig turned, scaled or warped. Every drawing id the plan uses is listed per shot against its row in the Director's `artist_requests_full.md` ("S<n> ...") or marked ADD; the self-check fails on any id not in the table.
- Generator: `video/army/work/choreo/make_beats_full.py` (copied from butterfly_cockroach; stress.py, syllables.json, env240.npy from voice v2). New helpers: `fastpush` / `punch` (a fast push = k x out_cubic + (1 - k) x linear keyed per frame: fast off the cut and never a dead stop; a plain out_cubic followed by a linear key stops for 1-3 frames at the join), `arc` (thrown objects keyed every frame on a quadratic curve at uniform t = gravity), `stopwatch` (one running overlay, `secs` from the press frame), `num_title` (grow 65 -> 104 -> 100 % peaking on the number word; name wipe ending on the name's stress).
- **A burst must START on the hit, not peak on it.** `ov(..., BURST)` takes the arrival (peak) frame and starts 4 f earlier; for blood bursts, dust and glints that answer a hit, pass hit + 4, or the burst shows before the blow lands (caught on the frame dump of 4, 9, 14, 20, 31, 47).
- **Shake = the reference jolt**: 15 px down in 3 f, back in 5 f = `frames 8, up 3` (Paraguay 45.3 s); `frames 6` returns in 3 f, too fast.
- **Freeze before the main turn** while the Director wants motion in the pause: let the motion run down (spin on twos -> fours -> stop) and end 15-20 f before the punch; only the camera creeps.
- The reference strips in `work/` (move_*.jpg, measure05, bigsmall) are not on disk any more; peak beats were checked against the measured numbers in 05-reference-motion-measured.md from a per-frame dump of the timeline, not against pictures. Rebuild the strips before the next frame check.

## 23. Crab Pulls (2026-12-09): eased in-betweens of named states, and lessons
- Generator: `video/crab_pulls/work/choreo/make_beats_full.py` (copied from army; stress.py, syllables.json, env240.npy from voice v2). Writes beats_full.json, motion_notes.md (named states per shot, per Artist batch) and selfcheck_full.json.
- **The lead's rule for this video: small changes are eased in-betweens, big changes are cuts to new drawings.** Small = keys `drawing` A, `drawing_b` B, `blend` 0 -> 1 (in_out_cubic 8-14 f), wind-up = blend dips to -0.06/-0.08, settle = snap on blend. The Artist draws lerp of the states' PARAMETERS (crab_cast Crab claws/legs/eyes, head yaw), so the in-between follows the rig's arcs. Parts use prefixed channels (`eyes.blend`). The start key of every in-between must carry `ease: step`, or the timeline slides blend from 1 back to 0 across the hold before it.
- **Do not put eased in-betweens on twos.** An 8 f in_out sampled every 2 f jumps 58 % of the move in one drawing (checked). Bodies on ones; only eyes/stalks (the brief asked "redrawn every 2 frames") are keyed in explicit 2-frame steps, and mouths are quantised to a 2-frame grid.
- **A blend loop needs both states set from the cut.** `hold()` sets drawing_b = drawing; a loop on that blend moves nothing (caught in 1, 2, 5 by a dead-loop check). A second state keyed on f0 + 1 is a jump one frame after the cut. A loop that hands over to an in-between must end on the pose the in-between starts from (phase -pi/2, whole periods).
- **Overshoot eases fool a landing check.** A slide with out_back reaches its contact 5 f before the end of the entrance; measure the first frame p >= 1, not f_in + frames. For a strike into contact use in_cubic with no overshoot.
- **'claw' (crab_pulls word 36) was not late:** the band-passed energy shows the k burst on 802 (word start 801), closure 806-809, vowel 810. Read the burst-to-vowel gap and use the same gap for a repeated word (word 38: 854.5 -> 863).
- The reference strips in `work/` are still not on disk; the peak beats were checked from a per-frame dump of the timeline against the numbers in 05-reference-motion-measured.md.

## 24. Genius Habits (2026-12-09): lessons
- Generator: `video/genius_habits/work/choreo/make_beats_full.py` (copied from crab_pulls; stress.py, syllables.json, env240.npy, plus lo60.npy / hi60.npy = 150-900 Hz voicing and 4-9 kHz hiss per frame, the quickest way to read a consonant-to-vowel boundary). It APPENDS its section to the Director's motion_notes.md after a marker and regenerates only below it.
- **The Director's beat frames were word start + 1.** On s/f/th/st words the stressed vowel was 7-14 f later ('habits' +14, 'five' +10, 'stereo' +14, 'focus' +13, 'finally' +14); every beat moved. Read the two bands, not the word list.
- **Settle without a kick:** crab's `snap` on an eased blend adds the whole overshoot in ONE frame after an in_out arrival (0.996 -> 1.04). Key the arrival to 1 + o (in_out) and a second key back to 1 over 8 f (in_out). The landing check must then read the overshoot peak, not the first frame at 1 (that is 2 f early).
- **Minor gags vs main gags:** list every gag landing (including cuts that are gags) and check minor-to-main distance >= 24 f; a minor gag that falls too close moves to an earlier stressed word in the same line (19: 'finally' -> 'brain').
- Light ramps (bulbs) at 3-4 f out_cubic jump 58 % in one frame; in_out over 4 f keeps every step under 0.5. Clone/figure appearances: alpha + a small rise, in_out, never a size pop.
- The reference strips in `work/` are still not on disk; the peak beats were checked from per-frame timeline dumps against 05-reference-motion-measured.md.

## 25. Crow Resentment (2026-12-10): lessons
- Generator: `video/crow_resentment/work/choreo/make_beats_full.py` + `check_full.py` (exec'd at its end; writes selfcheck_full.json, swaps_full.txt and the motion_notes.md section). `bands.py` writes lo60.npy / hi60.npy and prints a word's frames; `auto.py <word ids>` prints a first guess of the vowel onset and the band strip to read by hand.
- **Lead's format: drawing -> drawing_b with a blend ramp, blend >= .5 = B on screen.** A swap is keyed so blend crosses .5 ON the landing frame (0 on L-1, .5 on L, 1.06 on L+1, back to 1 by L+7). Eased moves land on blend 1 and show B at the middle for an artist who only thresholds: write "eased: lerp by blend" on every such row, and list both frames in the swap list. A 3-drawing turn on twos (0 / .5 / 1) shows B two frames early for a thresholding artist: say so.
- **">= 0.5 px a frame of drift on every shot"** measured as the mean displacement of a 55 x 97 grid over the whole frame needs about 5 % a second of linear zoom (mean distance to the zoom centre is about 600-630 px). That is more than the Director's 3 % a shot, and it applies to the Director's locked shots too. Add eased push-ins ON TOP of it and lower their size (0.05, not 0.08), or the motivated push doubles.
- **Breath that must end on a zero:** stretch the period to fit whole half-cycles of the stretch (a 43 f gap = one slow half breath); the old zloop dropped any stretch shorter than half a period, which left a boy dead still for 80 % of a shot.
- **Landing checks on eased channels:** in_out_cubic is 0.9996 one frame before its key; test arrival with 1 - 1e-6, never 0.999 (that read every eased landing 1 f early).
- **Reactions are checked on their START** (2-4 f after the act), not on their arrival.
- One lock-on recipe for every return (2 f swap, crest 0 -> 1.08 in 4 f -> 1 by +10, dead still), so the human payoff copies the crow exactly. Reference strips are still not on disk (reference/shorts is empty); peak beats were checked from per-frame timeline dumps against 05-reference-motion-measured.md.

## 26. Fish Market (2026-12-10): lessons
- Generator: `video/fish_market/work/choreo/make_beats_full.py` + `check_full.py` (copied from crow_resentment; stress.py, bands.py, auto.py, syllables.json, lo60/hi60 from voice v2). New in the checker: camera-channel landings (`cam`: the rack in 1, the pan in 15), a payoff-calm check (the drawing and blend fixed for the lead's last 60 f), blinks tested against the drawing on screen (no blink on the statue, price-read or double-take), swaps and blend > 1 banned in the quiet zone, and a list of one actor's accents under 60 f apart.
- **Word starts in words.json can be the tail of the previous word** ('shop' 521 is the end of 'perfume', 'something' 1677 the end of 'building'). Read the hiss band, not the word start: 'sticks' +25, 'yourself' +24 (your-SELF), 'something' +17, 'thing' +14.
- **Two beats on vowels 13 f apart** ('stink' / 'home'): put the second on S + 3, the edge of the joke window, to keep 15 f between them. When a same-actor follow-up (the shrug) would fall under a second after the first, move it to the first silent frame after the line.
- **pan_x is px of the whole picture** (scenelib), not 0-1: a 2.4x panorama is 0 -> -1512. A 1512 px track in 69 f peaks at 33 px a frame, 50x the reference's drift pans: key a `blur` hint with the pan speed.
- **Mouth flap from the voice:** treat a 2 f dip under -30 dB as voiced (consonants), or every syllable resets the open/mid alternation and 'open' holds 16-24 f.
- Reference strips are still not on disk (agents/choreographer/work and reference/shorts missing); peak beats were checked from per-frame timeline dumps against 05-reference-motion-measured.md.

## 27. Friends (2026-12-11): lessons

- **Every swap on a figure is a hard latch:** the frame before at blend 0, the landing frame at 1 + overshoot (1.06 for gags, 1.04 small, none in quiet zones), settling to 1 in 6-8 f. Never 0 < blend < 1 for even one frame. The ghost scan fails it, and the friends CONTRACT bans pose_b/blend dissolves on figures.
- **Two vowel readings:** the gag lands at min(hand vowel, Editor vowel) - 1 and must be 0-3 f before BOTH. When the two readings are 3 f apart (for example 'job' 1229/1226), land 3 f before the later one, which puts it ON the earlier one. When they are more than 3 f apart (for example 'owe' 3223/3216, 'safe' 4403/4390), the Editor's frame is the word start, not the vowel, so the hand reading decides. Write the reason into the checker, not only the generator.
- **A lead-in is not a word beat** (the key turns 6 f before the door opens on 'feet'): mark it free, so the checker does not demand that it sits on the vowel.
- **Blinks:** none on strain or effort drawings (heave_step was added to NOBLINK); none within 15 f of a cut. Move the blink before the effort.
- **A held drawing with only the camera moving** for more than 21% of a shot is a dead hold, even when the drift passes. Give it one loop. A half breath (a 70 f gap) is not a breath because the period check fails, so use a labelled bob on zeros.
- **A px step at a latch is placement, not a jump:** a drawing drawn 40 px lower carries its own dy reset on the swap frame. The checker skips steps on frames where the on-screen drawing changes. Gravity drops (t^2) are listed in PX_OK by name.
- **A "warning" the lead quotes may come from the test fixture.** The 30 px / 30 f shake in test_timeline is the test's own deliberate case. Label fixture warnings EXPECTED. Add a real-beats test that loads shotlist_full + beats_full and asserts tl.warn == [].
- **Accent spacing under 60 f** is allowed only with a written reason in the checker (CLOSE_OK): a slip-fall-catch counts as one accent; the lead's two actions on adjacent words can be closer.
- Reference strips are still not on disk (agents/choreographer/work missing). Peak beats were checked from per-frame timeline evaluation against the measured numbers (land 0-3 f early, 8 f settle, 6% overshoot).

## 28. Lizard Chicken (2026-12-13): lessons

- **The lead's frames can be word starts too.** 'hundreds' 191 (vowel 203: the h hisses 190-202), 'hero' 556 (570), 'blamed' 1418 (1426), 'said' 'about 962' (969). Measure every gag word on both bands before using any frame from a brief. When the lead's action has to start on a cut (the eye slide at 261, the daisy chain at 556), start the move there and land it on the vowel.
- **A gag the cut already shows** (G5: the rescue pose is complete on the cut, 4-6 f before 'a-NOTH-er') needs a second element to land on the vowel. Open on a held 'watch' drawing and latch the cheer 1 f before the vowel, 3-4 f after the cut. Mark it exempt from the 15 f edge rule and give the lead's reason.
- **Quiet zones by frame range, not by shot list:** QUIET_RANGES from the lead's frames, plus a SOFT set for the Director's cold shots. swap() asserts that there is no overshoot in either. Quiet zones get no wind-ups and no gags.
- **The lizard has no 3 f blink.** His slow blink is a `membrane` channel (6 f across, 3 f held, 8 f back), used twice in the film. The checker lists any lizard blinks (must be empty).
- **Light states latch too:** the lamp, floodlights and glint are stepped 0/1 states on the beat frame, with a `_glow` channel easing in over 14 f and holding. The checker landing kind is 'lightstep'.
- **No bump on a kill when the lead says no shake,** even if the CONTRACT lists one. Freeze every loop before the strike so only the camera creeps.
- **Blinks during a travel slide are fine:** the blink-in-a-move check skips kind 'travel'.
- Reference strips are still not on disk (agents/choreographer/work missing).
- **Critic v1 (2026-12-16): too still.** The render measured 64.6% still frames against the reference 9-21%. A breath of 2-3 px is invisible on a phone. Now: dy loops 5-8 px at 1080 wide, camera drift >= 1 px a frame, and no stretch over 60 f without an event (a tongue flick, a blink or a group pulse). A life pass in the generator fills the gaps, and the checker lists `holds_over_60f_without_event`. Quiet means eased, not still.
- **When the Editor and the critic put the vowel on the word frame, use their frame.** Here they put 'hero' at 556, which is the cut, so the chain lands ON the cut and its settle starts there.
- **A scan moves the head only.** Use a `head_yaw` channel on one body drawing, not swapped whole-body drawings. A look into the lens ends on a FRONT drawing with both eyes, and the beats key `eye.look`, not only the yaw.
