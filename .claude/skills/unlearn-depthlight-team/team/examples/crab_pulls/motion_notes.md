# crab_pulls: motion notes for the Artists (Choreographer, 2026-12-09)

From `work/choreo/make_beats_full.py`, which also writes `beats_full.json` (read by `build/timeline.py`) and `work/choreo/selfcheck_full.json`. Shot list `shotlist_full.json` (full-v1 (built on the Memer's meme_plan.md, lead decisions 1-4)), voice v2 (4039 frames, end card from 3846). 60 fps, global frame numbers.

## How to read the beats (every shot)

- **Named states.** Every pose an actor or part takes is a named state (ids below, per shot). `st['actors'][id]` carries `drawing`, `drawing_b` and `blend`; parts carry the same three with a prefix (`eyes.drawing`, `eyes.drawing_b`, `eyes.blend`). **Draw the state's parameters interpolated:** `params = lerp(state[drawing], state[drawing_b], blend)` - Crab claws, legs, eye look, lid and stalk; head yaw/pitch; arm shoulder/hand points - so every in-between travels on the rig's own arcs. `blend` runs from about -0.08 (the wind-up: lerp past A, away from B) to 1.06 (the settle: past B), so extrapolate linearly; do not clamp. When `drawing == drawing_b`, just draw it.
- **Small changes** (arms, claws, stalks, eyes, faces, heads under 30 deg, props in the hand) are these eased in-betweens, 8-14 f (two slow ones 20 f). **Big changes** (support changes, the fall, a hand becoming a claw, a stack level, a whole-pose flip) are a 1-frame swap of `drawing` to a NEW drawing; the motion is in the frames either side as whole-drawing `dy` (an eased wind-up before, a settle after). Never bend one drawing into another.
- **Ones and twos.** Bodies, claws, heads and props are on ONES: `blend` and every channel change every frame (smooth in-betweens; draw at sub-pixel positions). Eye, stalk and pupil parts are keyed in 2-frame steps (they are redrawn every 2 frames) and mouths change on a 2-frame grid. Crowds and tiny far figures are on threes. If a full parametric redraw is slow, cache each state pair at blend quantised to 1/48 (the in-betweens repeat across a move).
- **dy, dx** are screen px added to the actor's placed position; `scale` (only 2, 13: the falls) is about the actor's middle; `rot_add` (21) degrees.
- **Loops** are already added into the channels: `twitch` (-1..1: crab leg tips +-0.04 crab units, alternate legs opposite), breath on `dy`, `claws.blend` / `legs.blend` / `blend` swings, `steam.phase`, `chew`, `eyes.roll`. `blink` True = eyes shut (3 f).
- **Mouths** (shots 6, 7, 19, 24, 26, 28): `mouth` is 'talk', 'open', 'o' or None (None = the state's own closed mouth). Use crab_cast mouth types of the same names.
- **Overlays** (`st['overlays']`): draw when `on`; `p` = entrance progress (draw-on: stroke drawn 0-1; slide: from its edge 0 -> 1.04 -> 1; popin 0 -> 1.04 -> 1), times `alpha`. Keyed values (`dy`, `fall`, `len`, `rise`, `mix`, `drawing`) are in the dict. Speech lines (`line`): the shot list's `speech.text` at `at`, ARLRDBD, static from the cut except 7 (pops on 'JUST').
- **Camera**: through `scenelib.camera(c, st)`; extra channels `pan_y` + `blur` (whip 7 -> 8, crane 10, tilt 14, steps 27), `crane` (22: 0 top-down -> 1 high 3/4, render through the 3D Cam), `rot` (4: 2 deg). Light: `flare` (10, 36), `shadow` (33). Shake only 13 (10 px, 6 f) and a 4 f bump on 12.

## Batch A - Artist 1 (pier, people on it, the held crab, first and last frames): shots 1-7, 17, 19, 20, 38

### Shot 1   frames 0-85   "A fisherman catches crabs"   (LOW THREE-QUARTER under the held crab: he climbs the air)

**Named states**

| actor / part | state id | what |
|---|---|---|
| hero_crab | `s01_hero_held_below` | hero crab from below 3/4, held by the back of the shell by the fisherman's ball hand; body only (legs, claws, eyes are parts) |
| hero_crab.legs | `s01_legs_a` | air-run legs drawing a (A, pass, B, pass: an 8 f run cycle on twos) |
| hero_crab.legs | `s01_legs_pass1` | air-run legs drawing pass1 (A, pass, B, pass: an 8 f run cycle on twos) |
| hero_crab.legs | `s01_legs_b` | air-run legs drawing b (A, pass, B, pass: an 8 f run cycle on twos) |
| hero_crab.legs | `s01_legs_pass2` | air-run legs drawing pass2 (A, pass, B, pass: an 8 f run cycle on twos) |
| hero_crab.claws | `s01_claws_reach_a` | claws reach drawing a (right up, left forward) |
| hero_crab.claws | `s01_claws_reach_b` | claws reach drawing b (left up, right forward) |
| hero_crab.eyes | `s01_stalks_up` | eye stalks up to the sky, determined (lid .45, tilt +18), look up |
| hero_crab.eyes | `s01_stalks_down` | eye stalks swung down to the bucket below (stalk dy -0.8), look down, same lids |
| fisherman | `s01_fish_hold_34L` | fisherman from hip height, 3/4 left, right ball hand on the crab's shell, bored half lids (soft, behind) |

**Timing**

| frame | who | what |
|---|---|---|
| 0 | all | OPEN low 3/4 under the held crab: legs run the air (4-drawing cycle on twos, 8 f), claws swing on a 16 f sine (opposite phase); soft push 1.00 -> 1.04 |
| 28 | fisherman | one blink (3 f shut) - before the glance so only one thing moves |
| 55 | hero_crab.eyes | 'CRABS' (S 64): stalks swing down 55-65 in_out 10 f, settle 4 % 6 f; held to 71; swing back up 71-81 (starts 15 f before the cut); 5 f still before the cut |

**Reads:** hero_crab: body s01_hero_held_below + parts legs (cycle), claws (blend a<->b), eyes (blend up<->down; stalk dy interpolated on the curve); fisherman s01_fish_hold_34L + blink + breath dy; bg sea glitter phase 0-1

### Shot 2   frames 86-152   "and throws them in a"   (HIGH over the bucket rim: the hand lets go from the top edge)

**Named states**

| actor / part | state id | what |
|---|---|---|
| hero_crab | `s02_hero_back_held` | hero crab from the back, high camera, held under the ball hand at the top |
| hero_crab | `s02_hero_back_fall` | hero crab from the back, free of the hand, legs splayed up (falling drawing) |
| hero_crab.legs | `s02_legs_flail_a` | legs flail a |
| hero_crab.legs | `s02_legs_flail_b` | legs flail b (opposite legs up) |
| fisherman_hand | `s02_hand_hold` | sleeve + ball hand from the top edge, on the crab's shell |
| fisherman_hand | `s02_hand_release` | the ball hand rolled up and back off the shell (released) |
| crowd | `s02_crowd_top` | 4 crabs at the bottom seen from the top, stalks up |

**Timing**

| frame | who | what |
|---|---|---|
| 86 | all | OPEN high over the bucket: the hand at the top edge holds the crab, legs flailing (blend loop 12 f); soft push 1.00 -> 1.03 |
| 126 | hand | 'THEM' (S 134): the hand rolls off the shell 126-134 (8 f, out_cubic) |
| 134 | hero_crab | on 134 the crab is free (swap to s02_hero_back_fall) and falls 134-152: dy 0 -> 560 px, scale 1 -> 0.72 (away from the high camera), keyed every frame t squared; it hits the water on the cut |

**Reads:** fisherman_hand s02_hand_hold/_release (blend); hero_crab s02_hero_back_held, s02_hero_back_fall + part legs (blend loop), reads dy, scale (about its middle); crowd s02_crowd_top + twitch

### Shot 3   frames 153-231   "bucket, no lid,"   (WAIST-HEIGHT THREE-QUARTER REAR from the sea side: the arm a silhouette against the sun)

**Named states**

| actor / part | state id | what |
|---|---|---|
| fisherman | `s03_fish_lid_hip` | fisherman 3/4 rear from the sea side, lid in the right ball hand at the hip, looking down into the bucket |
| fisherman | `s03_fish_windup` | same, forearm across the body, lid at the left hip (wind-up) |
| fisherman | `s03_fish_flick` | same, backhand flick: arm fully out behind him (no lid); head and eyes unchanged |
| lid | `s03_lid_spin_a` | lid spin drawing a (galvanised disc + ring handle) |
| lid | `s03_lid_spin_b` | lid spin drawing b (galvanised disc + ring handle) |
| lid | `s03_lid_spin_c` | lid spin drawing c (galvanised disc + ring handle) |
| lid | `s03_lid_spin_d` | lid spin drawing d (galvanised disc + ring handle) |

**Timing**

| frame | who | what |
|---|---|---|
| 153 | all | OPEN rear-side silhouette, lid at the hip; drift 1.00 -> 1.01 only |
| 185 | fisherman | wind-up a -> b 185-195 (10 f in_out, no settle), held 2 f |
| 197 | fisherman | 'LID' (S 204): flick b -> c 197-205 (8 f, out_cubic: fast off, slowing), settle 6 % 8 f. His head and eyes never move (the joke). |
| 201 | lid | released on 201 (attached 0): 4 spin drawings on ones, smear 1 -> 0 over 2 f, `fly` 0 -> 1 linear 201-217: the Artist's arc from the hand point to off-frame left, apex about 180 px above the chord (quadratic Bezier at t = fly) |

**Reads:** fisherman s03_fish_lid_hip/_windup/_flick (blend; lid drawn in the hand while lid.attached = 1, never in c); lid: attached, fly (arc 0-1), smear, spin cycle s03_lid_spin_a-d

### Shot 4   frames 232-301   "nothing on top."   (TOP-DOWN straight into the open bucket)

**Named states**

| actor / part | state id | what |
|---|---|---|
| hero_crab | `s04_hero_top_stalks_up` | hero crab top-down at the bottom, eye stalks pointing up at the lens |
| crowd | `s04_crowd_top` | olive, brown, green crabs + the rust puller half hidden at the wall, top-down |

**Timing**

| frame | who | what |
|---|---|---|
| 232 | all | OPEN top-down into the open bucket, empty rim; soft push 1.00 -> 1.03 with 2 deg of rotation (camera rot, soft) |
| 262 | hero_crab | one blink (3 f shut); crowd legs twitch on threes, the hero's on ones |

**Reads:** hero_crab s04_hero_top_stalks_up + blink + twitch; crowd s04_crowd_top + twitch (on threes); bg water caustics phase; camera rot (2 deg: bake per layer)

### Shot 5   frames 302-414   "A man walking past asks,"   (OVER THE FISHERMAN'S SHOULDER toward the land end: the passer-by walks in)

**Named states**

| actor / part | state id | what |
|---|---|---|
| fisherman | `s05_fish_near_back` | fisherman's beanie and shoulder, near, back of the head (OTS shape) |
| passerby | `s05_pb_walk_a` | passer-by 3/4 front walk drawing a (contact a, pass, contact b, pass; feet on the boards) |
| passerby | `s05_pb_walk_pass1` | passer-by 3/4 front walk drawing pass1 (contact a, pass, contact b, pass; feet on the boards) |
| passerby | `s05_pb_walk_b` | passer-by 3/4 front walk drawing b (contact a, pass, contact b, pass; feet on the boards) |
| passerby | `s05_pb_walk_pass2` | passer-by 3/4 front walk drawing pass2 (contact a, pass, contact b, pass; feet on the boards) |
| passerby | `s05_pb_stop` | passer-by standing, feet together (end of the walk), looking down at the lid |
| passerby | `s05_pb_bend_1` | bending in-between 1 (torso 20 deg) |
| passerby | `s05_pb_bend_2` | bending in-between 2 (torso 45 deg, hands low) |
| passerby | `s05_pb_bend_pick` | bent over, both ball hands on the lid (picking it up), eyes on it |
| lid | `s05_lid_roll_a` | lid rolling on its rim, wobble left |
| lid | `s05_lid_roll_b` | lid rolling on its rim, wobble right |

**Timing**

| frame | who | what |
|---|---|---|
| 302 | all | OPEN over the fisherman's shoulder: the passer-by already walking (on ones: 4 drawings, 5 f each = 10 f a step, dx -240 -> -30 linear, last half step eased to 0 on 342, 1.5 px step bob); the lid rolling in on its rim (dx -300 -> 0 out_cubic by 344, wobble blend loop dying); soft push 1.00 -> 1.03 |
| 342 | passerby | the walk ends on a whole stride: s05_pb_stop (feet together) |
| 346 | passerby | 'PAST' (S 350): big change = new drawings: bend_1 on 346, bend_2 on 348 (drawn in-betweens 2 f apart), s05_pb_bend_pick on 351 (contact already made, the lid hidden on 351); dy 3 px down into it, settle 4 px 10 f. Held to the cut (64 f) with the camera drift. |

**Reads:** passerby on ONES: walk a/pass1/b/pass2, stop, bend_1, bend_2, bend_pick; reads dx, dy; lid s05_lid_roll_a/_b (blend), dx, visible; fisherman s05_fish_near_back + breath

### Shot 6   frames 415-521   "aren't you scared they'll climb out?"   (HIGH THREE-QUARTER on the worried man: he leans back and offers the lid)

**Named states**

| actor / part | state id | what |
|---|---|---|
| passerby | `s06_pb_lid_chest` | passer-by high 3/4, the lid at his chest in both ball hands, eyes wide, brows up |
| passerby | `s06_pb_lean_offer` | same, leaning back 8 deg, lid held out at arm's length toward the fisherman ('you dropped this?') |
| passerby.eyes | `s06_pb_eyes_fwd` | eye dots forward (to the fisherman) |
| passerby.eyes | `s06_pb_eyes_down` | eye dots darted down to the bucket |

**Timing**

| frame | who | what |
|---|---|---|
| 415 | all | OPEN high 3/4: lid at the chest, eyes wide; the line text AREN'T YOU SCARED? on from the cut (static: the line starts on the cut); mouth on the words 415-504; soft pull 1.04 -> 1.00 |
| 428 | passerby | 'SCARED' (S 445): wind-up (blend -0.08, leans in a touch) 428-434, lean back + offer 434-446 (12 f in_out), settle 5 % 8 f |
| 462 | passerby.eyes + sweat | 'CLIMB' (S 473): eye dots dart down 462-472; one sweat drop fades in 470-476 on his far side and slides 34 px 476-488 |

**Reads:** passerby s06_pb_lid_chest/_lean_offer (blend) + part eyes (fwd/down) + mouth track + breath dy; overlays line (speech_line at the shot list's 'at'), sweat (p/alpha, dy px)

### Shot 7   frames 522-697   "The fisherman smiles, just watch."   (LOW THREE-QUARTER on the crate: arms folded, he turns to the lens (look to camera #1))

**Named states**

| actor / part | state id | what |
|---|---|---|
| fisherman | `s07_fish_fold_lean` | fisherman low 3/4 right, leaning back on the crate, arms folded over the bib, head tipped back 6 deg (head is a part) |
| fisherman.head | `s07_head_y30` | his head redrawn at yaw 30 (30 = toward the crate, 0 = to the lens), beanie, beard |
| fisherman.head | `s07_head_y24` | his head redrawn at yaw 24 (30 = toward the crate, 0 = to the lens), beanie, beard |
| fisherman.head | `s07_head_y16` | his head redrawn at yaw 16 (30 = toward the crate, 0 = to the lens), beanie, beard |
| fisherman.head | `s07_head_y10` | his head redrawn at yaw 10 (30 = toward the crate, 0 = to the lens), beanie, beard |
| fisherman.head | `s07_head_y6` | his head redrawn at yaw 6 (30 = toward the crate, 0 = to the lens), beanie, beard |
| fisherman.head | `s07_head_y3` | his head redrawn at yaw 3 (30 = toward the crate, 0 = to the lens), beanie, beard |
| fisherman.head | `s07_head_y0` | his head redrawn at yaw 0 (30 = toward the crate, 0 = to the lens), beanie, beard |
| fisherman.face | `s07_face_flat` | face: flat mouth, lids .55 (on the head part, at every yaw) |
| fisherman.face | `s07_face_smirk` | face: one-sided smirk on the near cheek, beard corner lifted |
| fisherman.face | `s07_face_knowing` | face: lids .5, near brow up, smirk wider (the knowing look) |
| fisherman.eyes | `s07_eyes_crate` | eye dots toward the passer-by/crate side |
| fisherman.eyes | `s07_eyes_lens` | eye dots to the lens |
| passerby | `s07_pb_offer_soft` | passer-by soft in the background, still in the offer pose |

**Timing**

| frame | who | what |
|---|---|---|
| 522 | all | OPEN low 3/4: arms folded on the crate, face flat; push 1.00 -> 1.04 out_cubic, stopping on 'WATCH' (then LOCKED: deadpan, everything still) |
| 557 | fisherman.face | 'SMILES' (S 566, check word set by hand): smirk 557-565, settle 4 % |
| 613 | fisherman.eyes | eye dots slide to the lens 613-623 (lead the head by 3 f) |
| 616 | fisherman.head | 'JUST' (S 614) -> 'WATCH' (S 627): head yaw 30 -> 0 in 7 head drawings 2 f apart, the last (yaw 0) on 628; face smirk -> knowing 620-628. The line text JUST WATCH. pops 104 % on 614; mouth on the two words |
| 628 | all | HOLD 628-686 with nothing moving (breath ended on a zero crossing, camera stopped): 58 f of deadpan |
| 687 | camera | TRANSITION whip down 687-697: pan_y 0 -> -900 px in_cubic, blur 0 -> 40; shot 8 continues it |

**Reads:** fisherman s07_fish_fold_lean + parts head (7 yaw drawings), face (flat/smirk/knowing), eyes (crate/lens) + mouth track + breath dy; passerby s07_pb_offer_soft; overlay line; camera pan_y + blur

### Shot 17   frames 1536-1631   "None of them can get out"   (HIGH WIDE over the pier: a small grey circle in a gold sea)

**Named states**

| actor / part | state id | what |
|---|---|---|
| fisherman | `s17_fish_top_tea_tiny` | fisherman tiny from high, sitting on the crate with a mug |
| passerby | `s17_pb_top_offer_tiny` | passer-by tiny, the lid still held out |
| bucket | `s17_bucket_top_tiny` | the bucket tiny from high, a grey circle |

**Timing**

| frame | who | what |
|---|---|---|
| 1536 | all | OPEN high wide over the pier: tiny fisherman with tea, the passer-by still holding the lid out (G9a); soft pull 1.03 -> 1.00; sea glitter |
| 1587 | claw_tip | 'OUT' (S 1594): one tiny claw tip rises over the rim 1587-1593 (out_cubic), holds 4 f, drops back 1597-1605 (in_cubic) |

**Reads:** fisherman/passerby/bucket tiny drawings; overlay claw_tip (`rise` 0-1); bg sea glitter, steam phase

### Shot 19   frames 1768-1864   "That's why I don't need a lid,"   (LOW TWO-SHOT from the sea side: the lid becomes a tea tray)

**Named states**

| actor / part | state id | what |
|---|---|---|
| fisherman | `s19_fish_mug` | fisherman low two-shot 3/4 left, mug in the left ball hand |
| fisherman | `s19_fish_take_lid` | same, right arm out, ball hand on the lid (he has it) |
| fisherman | `s19_fish_lid_tray` | same, the lid flipped over as a tray at his chest, the steaming mug set on it |
| passerby | `s19_pb_offer` | passer-by in the EXACT offer pose of shot 6 (lid out) |
| passerby | `s19_pb_offer_empty` | the same pose, hands up and empty (the lid now in the fisherman's hand) |

**Timing**

| frame | who | what |
|---|---|---|
| 1768 | all | OPEN low two-shot: the passer-by still in the exact offer pose; line THAT'S WHY I DON'T NEED A LID. on from the cut; mouth on 1768-1857; soft push |
| 1778 | fisherman + passerby | 'WHY' (S 1787): his arm out 1778-1786 (8 f: starts 10 f after the cut); on 1786 the lid changes hands (passer-by -> s19_pb_offer_empty, same pose) |
| 1818 | fisherman | 'LID' (S 1835): wind-up 6 f, flip into the tray 1824-1836 (12 f, the lid turning 180 deg, mug set on it), settle 5 %; steam (`steam.phase` saw 36 f) |

**Reads:** fisherman s19_fish_mug/_take_lid/_lid_tray (blend: lid angle 0 -> 180 deg along the arm's arc) + steam.phase + mouth + breath; passerby s19_pb_offer, s19_pb_offer_empty + breath; overlay line

### Shot 20   frames 1865-1935   "the fisherman says."   (PROFILE at the crate: the sip; behind, empty hands slowly lower)

**Named states**

| actor / part | state id | what |
|---|---|---|
| fisherman | `s20_fish_profile_sip` | fisherman in profile at the crate, mug at his lips, eyes closed happy, the lid tray under it |
| passerby | `s20_pb_hands_up` | passer-by soft behind, empty hands still up |
| passerby | `s20_pb_hands_down` | same, hands lowered to his sides |

**Timing**

| frame | who | what |
|---|---|---|
| 1865 | all | OPEN profile on the sip; steam; soft pull 1.03 -> 1.00 |
| 1889 | passerby | 'SAYS' (S 1902, check word set by hand): the empty hands lower 1889-1903 (14 f in_out, no settle); 33 f hold |

**Reads:** fisherman s20_fish_profile_sip + steam.phase + breath; passerby s20_pb_hands_up/_down (blend)

### Shot 38   frames 3759-3845   "just keep going."   (LOW THREE-QUARTER under the crab, frame 1's camera at dawn: he stands on the rim and steps over)

**Named states**

| actor / part | state id | what |
|---|---|---|
| hero_crab | `s38_hero_rim_stand_below34` | hero on the rim from below 3/4 (frame 1's camera at dawn) |
| hero_crab | `s38_hero_rim_step_over` | hero stepping over the rim, a silhouette against the sun |

**Timing**

| frame | who | what |
|---|---|---|
| 3759 | all | OPEN frame 1's camera at dawn: the hero on the rim; soft push 1.00 -> 1.04 into the end card |
| 3789 | hero_crab | 'GO-ing' (S 3798): a 2 px sink over 8 f, NEW DRAWING step over on 3797, settle 2 px over 12 f; then still to the end card (49 f) |

**Reads:** hero_crab s38_hero_rim_stand_below34, s38_hero_rim_step_over reads dy + blink

## Batch B - Artist 2 (inside the bucket): shots 8-16, 18, 34-37

### Shot 8   frames 698-800   "One crab starts climbing,"   (WORM'S-EYE from the water up the wall: one crab against the sky ring)

**Named states**

| actor / part | state id | what |
|---|---|---|
| hero_crab | `s08_hero_climb_L` | hero crab small from below/behind on the wall, left claw up, right down (climb drawing L) |
| hero_crab | `s08_hero_climb_R` | same, right claw up and reaching, left down (climb drawing R) |
| puller | `s08_puller_soft_corner` | the rust puller out of focus in the bottom corner (body) |
| puller.eyes | `s08_puller_stalks_wall` | puller's stalks to the wall, flat lids .55 |
| puller.eyes | `s08_puller_stalks_climber` | puller's stalks turned up to follow the climber, flat lids |

**Timing**

| frame | who | what |
|---|---|---|
| 698 | all | OPEN worm's-eye up the wall: whip lands 698-704 (pan_y 900 -> 0 out_cubic, blur 40 -> 0); soft push 1.00 -> 1.05 |
| 745 | hero_crab | 'CLIMB-ing' (S 764): wind-up 6 f (blend -0.06), reach L -> R 751-763 (12 f), body up 20 px on dy with it, settle 5 % |
| 755 | puller.eyes | the puller's flat stalks turn to follow 755-767 (react 4 f after: G4b, S+3) |

**Reads:** hero_crab s08_hero_climb_L/_R (blend) reads dy + twitch; puller s08_puller_soft_corner + part eyes (wall/climber); camera pan_y + blur (whip in); bg caustics

### Shot 9   frames 801-893   "claw over claw,"   (SIDE CLOSE along the wall: claw over claw)

**Named states**

| actor / part | state id | what |
|---|---|---|
| hero_crab | `s09_hero_reachR` | hero crab side close on the wall, right claw high (left low) |
| hero_crab | `s09_hero_reachL` | same, left claw high beside the right (both high) |
| hero_crab.clawR | `s09_clawR_open` | right claw tip open (reaching) |
| hero_crab.clawR | `s09_clawR_grip` | right claw tip closed on the metal (grip) |
| hero_crab.clawL | `s09_clawL_open` | left claw tip open |
| hero_crab.clawL | `s09_clawL_grip` | left claw tip closed on the metal |

**Timing**

| frame | who | what |
|---|---|---|
| 801 | all | OPEN side close: the cut on 'claw' (k burst 802) IS the right reach; soft tilt up (scale 1.00 -> 1.04, cy 620 -> 560) |
| 803 | hero_crab.clawR | 'CLAW' (word 36 checked on the energy: k burst 802, vowel 810; the word start is not late): right claw tip closes 803-811; three water drops flick off, 3 f apart from 811, falling 20 f in_cubic |
| 843 | hero_crab | 'over CLAW' (S 863): wind-up 6 f, left reach 843-855 (arrives on the k burst), grip 856-864: the same burst-to-grip timing as the right claw |

**Reads:** hero_crab s09_hero_reachR/_reachL (blend) + parts clawR, clawL (open/grip) + twitch; overlays drop1-3 (`fall` 0-1 = from the shell to below frame)

### Shot 10   frames 894-980   "almost at the top."   (LOW UNDER THE RIM: the claw hooks over into the sun)

**Named states**

| actor / part | state id | what |
|---|---|---|
| hero_crab | `s10_hero_reach_below` | hero crab low under the rim, claw reaching up toward the rim edge, eyes determined |
| hero_crab | `s10_hero_rim_hook` | same, claw tip hooked over the rim, eyes wide with glints (pupil 1.2) |

**Timing**

| frame | who | what |
|---|---|---|
| 894 | all | OPEN low under the rim: crane up (pan_y -240 -> 0, out_cubic 894-914) on 'AL-most' (S 895), then the soft push 1.00 -> 1.05 |
| 919 | hero_crab | 'TOP' (S 938): wind-up 6 f, claw hooks over the rim 925-937, eyes wide in the same in-between; flare 0 -> 1 937-949; the claw tip scratches tally I 939-947 (draw-on 8 f). Hold 32 f |

**Reads:** hero_crab s10_hero_reach_below/_rim_hook (blend) + twitch; light flare (0-1); overlay tally1 (p = stroke drawn 0-1, from the claw tip down)

### Shot 11   frames 981-1048   "Then another crab"   (LOW THREE-QUARTER at the bottom on the puller: the petty side-eye)

**Named states**

| actor / part | state id | what |
|---|---|---|
| puller | `s11_puller_hunched` | puller low 3/4 front left, hunched, claws tucked, lids .55, bored |
| puller | `s11_puller_lean_claw_half` | puller leaning back on the rear legs, big right claw half up and opened (the wind-up) |
| puller.stalks | `s11_puller_stalks_fwd` | stalks forward |
| puller.stalks | `s11_puller_stalks_hero` | stalks swung up-right to the hero (lids stay .55) |
| puller.pupils | `s11_puller_pupils_fwd` | eye dots forward |
| puller.pupils | `s11_puller_pupils_hero` | eye dots up-right to the hero |
| hero_crab | `s11_hero_rim_tiny` | hero crab tiny at the rim, top right |

**Timing**

| frame | who | what |
|---|---|---|
| 981 | all | OPEN low 3/4 on the hunched puller, the hero tiny at the rim; soft push 1.00 -> 1.04 |
| 1004 | puller | 'a-NOTH-er' (S 1016): eye dots 1004-1014, stalks swing 1005-1017 (12 f in_out, redrawn every 2 f), lids stay .55 |
| 1017 | puller | wind-up 4 f then lean back + claw half up 1021-1031 (14 f after the stalks: one staged beat), settle 5 %; 18 f hold |

**Reads:** puller s11_puller_hunched/_lean_claw_half (blend) + parts stalks, pupils + twitch; hero_crab s11_hero_rim_tiny (on threes) + twitch

### Shot 12   frames 1049-1120   "grabs his leg"   (THE WHOLE WALL, LEVEL: the claw shoots up and clamps)

**Named states**

| actor / part | state id | what |
|---|---|---|
| puller | `s12_puller_claw_up_smear` | puller from the side, the claw shooting up: smear drawing (2 f, the cut lands mid-move) |
| puller | `s12_puller_claw_up` | puller, claw fully up the wall |
| puller.pincer | `s12_pincer_open` | pincer open 20 deg round the hero's rear leg |
| puller.pincer | `s12_pincer_shut` | pincer shut on the leg |
| hero_crab | `s12_hero_rim_back34` | hero crab on the rim, back 3/4 |
| hero_crab.eyes | `s12_hero_eyes_calm` | hero's eyes determined |
| hero_crab.eyes | `s12_hero_eyes_wide` | hero's eyes jolted wide |

**Timing**

| frame | who | what |
|---|---|---|
| 1049 | all | LOCKED whole wall: the cut is 'GRABS' (S 1059): the claw is already shooting up (smear drawing 1049-1050), arrives on 1051 settling 6 px over 10 f |
| 1080 | puller.pincer + hero | 'LEG' (S 1089): pincer closes 1080-1088 (out_cubic); a 4 f 10 px bump down on 1088 (the shot list's bump, decaying); hero's eyes jolt wide 1083-1091. Hold 30 f |
| 1100 | hero_crab | after the clamp the hero's free legs struggle: twitch loop 14 f period 1100-1121 (keeps the locked hold alive) |

**Reads:** puller s12_puller_claw_up_smear, s12_puller_claw_up + part pincer (open/shut) reads dy; hero_crab s12_hero_rim_back34 + part eyes (calm/wide) + twitch

### Shot 13   frames 1121-1215   "and pulls him back down."   (HIGH FROM THE RIM straight down the wall: he falls past us, the puller stares up at the lens (look to camera #2))

**Named states**

| actor / part | state id | what |
|---|---|---|
| hero_crab | `s13_hero_peeling` | hero crab torn off the wall at the rim, high camera looking down |
| hero_crab | `s13_hero_fall_bellyup` | hero belly-up falling, eye stalks stretched upward (drag drawing), legs splayed |
| hero_crab | `s13_hero_splashed` | hero at the bottom in the splash, half sunk, tiny |
| puller | `s13_puller_lookcam_up` | puller at the bottom, face up to the lens, flat lids, claw up holding the leg |
| puller | `s13_puller_yank` | puller, claw yanked down (2-drawing yank, end drawing) |
| puller | `s13_puller_claw_rest` | puller, claw set down on the floor, still staring at us |
| splash | `s13_splash_a` | splash drawing a |
| splash | `s13_splash_b` | splash drawing b |
| splash | `s13_splash_c` | splash drawing c |

**Timing**

| frame | who | what |
|---|---|---|
| 1121 | all | LOCKED high from the rim: the hero peeling off at the top, the puller at the bottom staring up at the lens (look to camera #2) |
| 1137 | hero + puller | 'PULLS' (S 1142): the hero is tugged UP 5 px 1137-1142 (anticipation), then the new drawing on 1143: belly-up, falling 1143-1181 keyed every frame t squared (dy 0 -> 980, scale 1 -> 0.34, on ones); the puller yanks 1135-1143 (out_cubic); two scratch lines draw down behind the fall (`len` = the fall's own t squared) |
| 1181 | hero + splash | 'DOWN' (S 1181): swap to s13_hero_splashed; splash drawings a/b/c 2 f each 1181-1186, fading out 6 f; shake 10 px down, up in 2 f, back by 1187 |
| 1183 | puller | sets the claw down 1183-1195 (12 f in_out, no settle), staring at us; then still to the cut |

**Reads:** hero_crab ON ONES: s13_hero_peeling, s13_hero_fall_bellyup, s13_hero_splashed reads dy, scale (about its middle); puller s13_puller_lookcam_up/_yank/_claw_rest (blend); overlays scratches (`len` 0-1 along the two lines), splash (drawing a/b/c, alpha)

### Shot 14   frames 1216-1343   "He tries again, higher this time."   (BELOW AND BEHIND, tilting up: past tally I to tally II)

**Named states**

| actor / part | state id | what |
|---|---|---|
| hero_crab | `s14_hero_climb_back_R` | hero from below and behind, right claw up (climb R) |
| hero_crab | `s14_hero_climb_back_L` | same, left claw up (climb L) |
| hero_crab | `s14_hero_scratch` | hero holding on the wall, near claw scratching tally II |
| puller | `s14_puller_bored_small` | puller small at the bottom of frame, flat lids .6, stalks up (eye-roll uses part eyes.roll) |
| puller | `s14_puller_deflated` | puller deflated: body down 6 px, claws drooped |

**Timing**

| frame | who | what |
|---|---|---|
| 1216 | all | OPEN below and behind, tally I on the wall; the hero climbs at a faster step: blend loop R <-> L (12 f period = 6 f a step) and dy 0 -> -240 linear, to a whole stride on 1272 |
| 1261 | camera + hero + tally2 | 'HIGH-er' (S 1280): tilt up pan_y 0 -> 260 1261-1281 in_out; the near claw goes to the wall 1272-1280; tally II draws on 1273-1281 (G7) |
| 1282 | puller | slow full eye-roll 1282-1304 (`eyes.roll` 0 -> 1 = one turn of the look, lids .6), then deflates 1304-1314 on 'TIME' (S 1313); 30 f hold |

**Reads:** hero_crab s14_hero_climb_back_R/_L/_scratch (blend; dy) ; puller s14_puller_bored_small/_deflated (blend) + eyes.roll (0-1 full circle of the eye dots) + twitch; overlays tally1 (static), tally2 (draw-on p); camera pan_y

### Shot 15   frames 1344-1436   "Three crabs grab him,"   (BEHIND AND BELOW the climber: three claws clamp in a ripple (recorded for 28))

**Named states**

| actor / part | state id | what |
|---|---|---|
| hero_crab | `s15_hero_back_spread` | hero from behind and below, legs spread on the wall |
| hero_crab | `s15_hero_grip_lost` | hero, grip lost: claws open and splayed off the wall |
| pullers3.claw_olive | `s15_claw_olive_reach` | olive claw from below, reaching up at a rear leg |
| pullers3.claw_brown | `s15_claw_brown_reach` | brown claw from below, reaching up at a rear leg |
| pullers3.claw_rust | `s15_claw_rust_reach` | rust claw from below, reaching up at a rear leg |
| pullers3.claw_olive | `s15_claw_olive_clamp` | olive claw clamped on the leg |
| pullers3.claw_brown | `s15_claw_brown_clamp` | brown claw clamped on the leg |
| pullers3.claw_rust | `s15_claw_rust_clamp` | rust claw clamped on the leg |
| pullers3 | `s15_pullers3_below` | the three owners below (olive, brown, rust), lids .55, all looking screen left (body drawing; the claws are parts) |

**Timing**

| frame | who | what |
|---|---|---|
| 1344 | all | OPEN behind and below the climber (the composition 28 copies); soft push 1.00 -> 1.03 |
| 1366 | pullers3 | 'CRABS' (S 1373): three claws clamp three legs, each 8 f out_cubic, arriving 1374, 1378, 1382 (olive, brown, rust), settle 5 % |
| 1402 | hero_crab | 'HIM' (S 1409): tugged down 6 px 1402-1407, new drawing grip_lost on 1408, settle 4 px 10 f; 29 f hold |

**Reads:** hero_crab s15_hero_back_spread, s15_hero_grip_lost reads dy + twitch; pullers3 body s15_pullers3_below + parts claw_olive/_brown/_rust (reach/clamp)

### Shot 16   frames 1437-1535   "down he goes."   (TOP-DOWN on the pile: only his eye stalks poke out)

**Named states**

| actor / part | state id | what |
|---|---|---|
| pile | `s16_pile_top` | the pile of four crabs top-down (the hero inside, only his stalks out) |
| hero_crab | `s16_stalks_up` | hero's two eye stalks poking up out of the pile |
| hero_crab | `s16_stalks_droop` | the stalks drooped sideways |

**Timing**

| frame | who | what |
|---|---|---|
| 1437 | all | OPEN top-down: the cut is 'DOWN' (S 1440): the pile lands in 6 f (dy -80 -> 0, t squared) and settles 5 px in 10 f (position only, no squash); soft pull 1.04 -> 1.00 |
| 1453 | hero_crab | the stalks blink (3 f shut) |
| 1459 | hero_crab | 'GOES' (S 1470): the stalks droop sideways 1459-1471 (12 f in_out, no overshoot); then 65 f of hold (pile legs twitch, camera pull) |

**Reads:** pile s16_pile_top reads dy + twitch; hero_crab s16_stalks_up/_droop (blend) + blink, reads dy

### Shot 18   frames 1632-1767   "and none of them will let one leave."   (WATERLINE, LOW: one small crab tries; four claws snap on at once)

**Named states**

| actor / part | state id | what |
|---|---|---|
| small_crab | `s18_small_profile_hope` | small olive crab in profile at the waterline, hopeful |
| small_crab | `s18_small_claw_on_wall` | same, one claw set on the wall |
| small_crab.eyes | `s18_small_eyes_hope` | eyes open, hopeful |
| small_crab.eyes | `s18_small_eyes_flat` | eyes gone flat (lids .55) |

**Timing**

| frame | who | what |
|---|---|---|
| 1632 | all | OPEN waterline low on the small crab; blink 1655; soft push 1.00 -> 1.03 |
| 1677 | small_crab | 'LET' (S 1690): one claw onto the wall 1677-1689 |
| 1718 | claws | 'LEAVE' (S 1725): four claws strike in from the four edges 1718-1726 (8 f in_cubic: accelerating into the contact, no overshoot), ALL touching on 1726; its eyes go flat 1721-1729; hold 39 f |

**Reads:** small_crab s18_small_profile_hope/_claw_on_wall (blend) + part eyes (hope/flat) + blink + twitch; overlays claw_n/_e/_s/_w (slide p 0-1 from their edge to the clamp, in_cubic; p 1 = contact; rust/olive/brown/green)

### Shot 34   frames 3288-3367   "So keep climbing,"   (LOW, FULL WALL AT DAWN: past the old marks)

**Named states**

| actor / part | state id | what |
|---|---|---|
| hero_crab | `s34_hero_climb_back_dawn_R` | hero climbing at dawn, right claw up (gold light) |
| hero_crab | `s34_hero_climb_back_dawn_L` | same, left claw up |

**Timing**

| frame | who | what |
|---|---|---|
| 3288 | all | OPEN low full wall at dawn, tallies I and II on the wall; the hero climbs steadily (blend loop 24 f = 12 f a step, dy 0 -> -300 linear); soft tilt 1.00 -> 1.03 |
| 3325 | hero_crab | 'CLIMB-ing' (S 3325): he passes tally II: place tally II at his claw height when dy = -140.5 px (frame 3325) |

**Reads:** hero_crab s34_hero_climb_back_dawn_R/_L (blend loop) reads dy; overlays tally1, tally2 static (tally II at the hero's claw when dy = -140.5)

### Shot 35   frames 3368-3451   "not to leave them behind,"   (WORM'S-EYE FROM THE BOTTOM: he looks down kindly)

**Named states**

| actor / part | state id | what |
|---|---|---|
| hero_crab | `s35_hero_wall_front34_below` | hero worm's-eye from the bottom, on the wall, front 3/4 |
| hero_crab.pupils | `s35_hero_pupils_fwd` | eye dots forward/up |
| hero_crab.pupils | `s35_hero_pupils_down` | eye dots down to the crabs below |
| hero_crab.stalks | `s35_hero_stalks_up` | stalks up, lid .45 |
| hero_crab.stalks | `s35_hero_stalks_kind_down` | stalks bent down to them, kind eyes (lid .2, tilt 0) |
| crowd | `s35_crowd_fg_stalks` | foreground stalks of the crabs below, from behind (soft) |

**Timing**

| frame | who | what |
|---|---|---|
| 3368 | all | OPEN worm's-eye from the bottom, the crowd's stalks soft in front; soft push |
| 3379 | hero_crab | 'LEAVE' (S 3389): eye dots 3379-3387, stalks bend down kind 3378-3390 (12 f in_out, no overshoot); hold |

**Reads:** hero_crab s35_hero_wall_front34_below + parts pupils, stalks + twitch; crowd s35_crowd_fg_stalks + twitch (on threes)

### Shot 36   frames 3452-3598   "but to show them the top is real."   (OVER HIS SHOULDER AT THE RIM, looking down: the puller looks up and scratches his own mark)

**Named states**

| actor / part | state id | what |
|---|---|---|
| hero_crab | `s36_hero_rim_reach` | hero near, over his shoulder at the rim, claw below the edge |
| hero_crab | `s36_hero_rim_over` | same, claw over the rim |
| puller | `s36_puller_small_flat` | the puller small at the bottom, flat, stalks level |
| puller | `s36_puller_lookup` | puller's stalks risen, looking up at the hero |
| puller | `s36_puller_claw_wall` | puller, big claw set on the wall, about to scratch |

**Timing**

| frame | who | what |
|---|---|---|
| 3452 | all | OPEN over his shoulder at the rim, looking down: the puller small at the bottom; soft push; slow and sincere |
| 3502 | hero_crab | 'TOP' (S 3517): the claw over the rim 3502-3516 (14 f in_out, no overshoot) |
| 3542 | light + puller | 'REAL' (S 3555): flare 0 -> 1 3542-3556; the puller's stalks rise 3554-3568; claw to the wall 3568-3580; his own tally I draws on 3580-3590 (10 f), 9 f before the cut |

**Reads:** hero_crab s36_hero_rim_reach/_rim_over (blend) + twitch; puller s36_puller_small_flat/_lookup/_claw_wall (blend) + twitch; light flare; overlay tally_puller (draw-on p)

### Shot 37   frames 3599-3758   "And if someone pulls your leg, don't pull back,"   (PROFILE AT THE RIM: a claw takes his leg; he doesn't pull back; it slips off)

**Named states**

| actor / part | state id | what |
|---|---|---|
| hero_crab | `s37_hero_profile_rim_calm` | hero in profile at the rim, claws on the rim, eyes forward and calm |
| olive_claw | `s37_claw_rising` | olive claw rising from the bottom edge, open |
| olive_claw | `s37_claw_clamped` | olive claw clamped on the hero's rear leg |
| olive_claw | `s37_claw_slipping` | olive claw opened, slipping off the leg |

**Timing**

| frame | who | what |
|---|---|---|
| 3599 | all | OPEN profile at the rim at dawn; the olive claw already rising at the cut (dy 120 -> 0 out_cubic, slow); calm drift 1.00 -> 1.02 |
| 3648 | olive_claw | 'LEG' (S 3659): clamps 3648-3658 (10 f in_out, no overshoot); the hero does not move (one slow blink at 3626, before) |
| 3713 | olive_claw | 'BACK' (S 3723): opens 3713-3723, falls away 3723-3735 (dy +260 in_cubic, alpha out over the last 6 f); 24 f still |

**Reads:** hero_crab s37_hero_profile_rim_calm + blink; olive_claw s37_claw_rising/_clamped/_slipping (blend) reads dy, alpha

## Batch C - Artist 3 (the people section): shots 21-33

### Shot 21   frames 1936-2029   "They keep each other in."   (TOP-DOWN on the ring: every claw on the next crab's leg)

**Named states**

| actor / part | state id | what |
|---|---|---|
| ring4 | `s21_ring_top` | the ring of crabs top-down, each claw on the next crab's rear leg, stalks to the centre, hero at 6 o'clock (one layer that can turn) |

**Timing**

| frame | who | what |
|---|---|---|
| 1936 | all | OPEN top-down on the closed ring (camera still: no zoom, the match needs the size; caustics move) |
| 1960 | ring4 | 'EACH' (S 1959): the ring layer starts to turn (rot_add eases in over 24 f, then 2 deg a second, clockwise) |
| 2024 | xfade | TRANSITION match dissolve 2024-2035 (12 f): mix 0 -> 0.5 here, 0.5 -> 0 in 22 (same ring diameter and centre) |

**Reads:** ring4 s21_ring_top reads rot_add (deg about the bucket centre) + twitch; overlay xfade_next (`mix` 0-0.5 of shot 22's frame-2030 picture); bg caustics

### Shot 22   frames 2030-2132   "People do the same thing."   (TOP-DOWN on a round dinner table (matched to the ring), then craning down)

**Named states**

| actor / part | state id | what |
|---|---|---|
| hero | `s22_hero_table` | human hero (teal) at the table, at 6 o'clock (drawn for every `crane` value) |
| friend | `s22_friend_table` | friend at the table (drawn for every `crane` value) |
| friend.head | `s22_friend_head_plate` | friend's head toward the plate |
| friend.head | `s22_friend_head_hero` | friend's head turned to the hero (yaw redrawn each in-between) |
| uncle | `s22_uncle_table` | uncle at the table (drawn for every `crane` value) |
| uncle.head | `s22_uncle_head_plate` | uncle's head toward the plate |
| uncle.head | `s22_uncle_head_hero` | uncle's head turned to the hero (yaw redrawn each in-between) |
| aunt | `s22_aunt_table` | aunt at the table (drawn for every `crane` value) |
| aunt.head | `s22_aunt_head_plate` | aunt's head toward the plate |
| aunt.head | `s22_aunt_head_hero` | aunt's head turned to the hero (yaw redrawn each in-between) |

**Timing**

| frame | who | what |
|---|---|---|
| 2030 | all | OPEN top-down on the round table: same diameter and centre as the ring (the match, G11 'PEOPLE' on the cut); dissolve ends 2035 |
| 2068 | camera | 'SAME' (S 2079): crane down and tilt (camera `crane` 0 -> 1, in_out_cubic 2068-2128) to a high 3/4 view; zoom soft 1.00 -> 1.08 |
| 2072 | friend, uncle, aunt | heads turn to the hero on the crane, 12 f each, arriving 2084, 2088, 2092; one blink each early (2050, 2059, 2068) |

**Reads:** camera `crane` 0-1 (0 = straight down, 1 = high 3/4; render the table set and figures through the 3D Cam at each value); hero, friend, uncle, aunt table drawings + parts head (plate/hero) + blinks; overlay xfade_prev (`mix`)

### Shot 23   frames 2133-2218   "You start going to the gym."   (WORM'S-EYE from the gym floor: the hero lifts (rhymes 8))

**Named states**

| actor / part | state id | what |
|---|---|---|
| hero | `s23_hero_curl_down` | hero worm's-eye from the gym floor, teal tee, dumbbell down |
| hero | `s23_hero_curl_up` | same, dumbbell curled up |

**Timing**

| frame | who | what |
|---|---|---|
| 2133 | all | OPEN worm's-eye in the gym (rhymes 8); blink 2155; soft push 1.00 -> 1.04 |
| 2165 | hero | 'GYM' (S 2186): wind-up 6 f (the weight dips), curl up 2171-2185 (14 f in_out), settle 4 %; hold 34 f |

**Reads:** hero s23_hero_curl_down/_up (blend) + blink + breath dy

### Shot 24   frames 2219-2323   "Who are you trying to impress?"   (LOW THREE-QUARTER TWO-SHOT (lookdev frame 4): the friend's hand becomes the rust claw)

**Named states**

| actor / part | state id | what |
|---|---|---|
| friend | `s24_friend_sideeye_34R` | friend (maroon hoodie) low 3/4 right, ball hands down, innocent face |
| friend | `s24_friend_claw_pinch` | friend, the same body: his hand is now the rust crab claw pinching the hero's teal sleeve; face still innocent |
| friend.eyes | `s24_friend_eyes_fwd` | eyes forward, lids .55 |
| friend.eyes | `s24_friend_eyes_hero` | eye dots slid to the hero (puller side-eye spec) |
| friend.hand | `s24_friend_hand_down` | ball hand down |
| friend.hand | `s24_friend_hand_lift` | ball hand lifted toward the hero's sleeve |
| hero | `s24_hero_curl_far_down` | hero far, curl down (teal) |
| hero | `s24_hero_curl_far_up` | hero far, curl up |

**Timing**

| frame | who | what |
|---|---|---|
| 2219 | all | OPEN low 3/4 two-shot (lookdev frame 4): the friend near, the hero curling far (blend loop 60 f); line WHO ARE YOU TRYING TO IMPRESS? from the cut; mouth 2219-2307 |
| 2236 | friend.eyes | 'TRY-ing' (S 2247): eye dots slide to the hero 2236-2246 |
| 2265 | friend.hand | the ball hand lifts 2265-2279 (14 f in_out) |
| 2281 | friend + hero | 'im-PRESS' (S 2280): NEW DRAWING s24_friend_claw_pinch on 2281 (settle 3 px 8 f); the hero's arm dips 10 px 2283-2287 out_cubic, back by 2297; 43 f hold |

**Reads:** friend s24_friend_sideeye_34R, s24_friend_claw_pinch + parts eyes, hand (ball hand only on the first drawing) + mouth + breath; hero s24_hero_curl_far_down/_up (blend loop) reads dy; overlay line

### Shot 25   frames 2324-2399   "You start a business."   (LOW THREE-QUARTER at the stall: OPEN, hands on hips)

**Named states**

| actor / part | state id | what |
|---|---|---|
| hero | `s25_hero_reach_sign` | hero low 3/4 at the stall (white shirt, blue tie), hand flipping the hanging sign |
| hero | `s25_hero_hands_hips` | same, hands on hips, proud smile |
| sign | `s25_sign_closed` | hanging sign, CLOSED side out (drawn at any turn angle: blend 0..1 = 0..180 deg) |
| sign | `s25_sign_open` | the sign, OPEN side out |

**Timing**

| frame | who | what |
|---|---|---|
| 2324 | all | OPEN low 3/4 at the stall, his hand at the sign; blink 2340; soft push |
| 2347 | sign + hero | 'BUS-iness' (S 2356): sign spins CLOSED -> OPEN 2347-2355 (8 f), swing 0 -> 6 -> -2 -> 0 deg 2355-2368; hands to hips 2355-2367, settle 4 %; 33 f hold |

**Reads:** hero s25_hero_reach_sign/_hands_hips (blend) + blink + breath; sign s25_sign_closed/_open (blend = spin angle), `swing` deg (pendulum about the hook)

### Shot 26   frames 2400-2483   "That never works."   (OVER THE UNCLE'S SHOULDER: eye stalks rise out of his head; his claw flips the sign)

**Named states**

| actor / part | state id | what |
|---|---|---|
| uncle | `s26_uncle_back34_near` | uncle back 3/4 near (olive coat, flat cap), arms crossed |
| uncle | `s26_uncle_claw_flip` | uncle, right arm out: a rust claw from the sleeve at the sign |
| uncle.stalks | `s26_uncle_stalks_none` | no stalks: eyes in the ball head (stalk length 0) |
| uncle.stalks | `s26_uncle_stalks_up` | eyes risen out of the head on two stalks, full length, lids .55 |
| sign | `s26_sign_open` | the sign far, OPEN |
| sign | `s26_sign_closed` | the sign, CLOSED (blend = spin angle) |
| hero | `s26_hero_hands_hips_far` | hero far, hands on hips (body) |
| hero.face | `s26_hero_face_smile` | hero's face smiling |
| hero.face | `s26_hero_face_flat` | hero's face, mouth a flat line |

**Timing**

| frame | who | what |
|---|---|---|
| 2400 | all | OPEN over the uncle's shoulder on the stall, sign OPEN; line THAT NEVER WORKS. from the cut; his moustache moves 2400-2466 |
| 2410 | uncle.stalks | 'NEV-er' (S 2419): the eyes rise out of the ball head on two stalks 2410-2418 (length 0 -> full, in_out 8 f, redrawn every 2 f) |
| 2433 | uncle | wind-up 4 px up 2433-2438; NEW DRAWING claw at the sign on 2439, settle 3 px |
| 2439 | sign + hero | 'WORKS' (S 2446): the sign spins OPEN -> CLOSED 2439-2447 (8 f), swing -6 -> 2 -> 0 deg; the hero's smile drops 2442-2450; 34 f hold |

**Reads:** uncle s26_uncle_back34_near, s26_uncle_claw_flip + part stalks (none/up, length eased) + mouth (moustache) + breath; sign s26_sign_open/_closed (blend = spin) + swing; hero s26_hero_hands_hips_far + part face (smile/flat); overlay line

### Shot 27   frames 2484-2643   "You start reading, saving, changing."   (LOW PROFILE in the living room: he climbs a stack, one level per word)

**Named states**

| actor / part | state id | what |
|---|---|---|
| hero | `s27_hero_stack_floor` | hero in profile (green jumper) at the foot of a book stack, a book in hand |
| hero | `s27_hero_stack_read` | level 1: sitting on the stack of books, reading |
| hero | `s27_hero_stack_save` | level 2: standing on the books + a big coin jar, dropping a coin in |
| hero | `s27_hero_stack_tall` | level 3: standing tall on top in new running shoes, chin up |

**Timing**

| frame | who | what |
|---|---|---|
| 2484 | all | OPEN low profile in the living room (faint rivet rows: G14a), the hero at the foot of the stack; soft drift 1.00 -> 1.02 |
| 2501 | camera + hero | three levels, each: camera pan_y +180 px in 14 f (in_out) ending on the word, the hero dips 5 px over the last 6 f, NEW DRAWING on the word, settle 4 px 10 f: 'READ-ing' 2515 (S 2516), 'SAV-ing' 2556 (S 2557), 'CHANG-ing' 2592 (S 2593); the coin drops 2558-2568 |
| 2592 | hero | hold 52 f on the tall pose; blink 2620; breath |

**Reads:** hero ON ONES: s27_hero_stack_floor/_read/_save/_tall reads dy + `coin.fall` (0-1 from the hand into the jar) + blink + breath; camera pan_y (picture px; the set is one tall layer)

### Shot 28   frames 2644-2768   "You think you're better than us now?"   (BEHIND AND BELOW (15's camera): three rust claws clamp his ankle)

**Named states**

| actor / part | state id | what |
|---|---|---|
| hero | `s28_hero_stack_top_back` | hero from behind and below on the stack top (the composition of 15) |
| hero | `s28_hero_windmill_back` | hero tugged: knee bent, arms windmilling (arms are part arms a/b) |
| hero.arms | `s28_arms_a` | windmill arms a |
| hero.arms | `s28_arms_b` | windmill arms b |
| doubters3 | `s28_doubters3_below` | friend (claw), uncle (claw + stalks), aunt (two claws + stalks) below, reaching up; faces deadpan up |
| doubters3.claw_friend | `s28_claw_friend_reach` | friend's rust claw reaching up at the ankle |
| doubters3.claw_uncle | `s28_claw_uncle_reach` | uncle's rust claw reaching up at the ankle |
| doubters3.claw_aunt | `s28_claw_aunt_reach` | aunt's rust claw reaching up at the ankle |
| doubters3.claw_friend | `s28_claw_friend_clamp` | friend's claw clamped on the ankle |
| doubters3.claw_uncle | `s28_claw_uncle_clamp` | uncle's claw clamped on the ankle |
| doubters3.claw_aunt | `s28_claw_aunt_clamp` | aunt's claw clamped on the ankle |

**Timing**

| frame | who | what |
|---|---|---|
| 2644 | all | OPEN behind and below (15's camera and composition, side by side on the sheet); line BETTER THAN US NOW? (the aunt) from the cut; her mouth 2644-2731 |
| 2671 | doubters3 | 'BET-ter' (S 2678): three rust claws clamp the ankle 2679, 2683, 2687 (8 f out_cubic each: 15's ripple) |
| 2706 | hero | 'NOW' (S 2713): tugged down 6 px 2706-2711, NEW DRAWING windmill on 2712, settle 4 px; stack.rot 0 -> 2 -> -0.8 -> 0 deg 2712-2728; arms windmill (blend loop 16 f, decaying) to 2749 |

**Reads:** hero s28_hero_stack_top_back, s28_hero_windmill_back + part arms (a/b blend) + `stack.rot` deg (the stack about its base) reads dy; doubters3 s28_doubters3_below + parts claw_friend/_uncle/_aunt (reach/clamp) + mouth (the aunt's); overlay line

### Shot 29   frames 2769-2836   "That's not hate."   (LOW THREE-QUARTER on the three in depth: claws whipped behind backs)

**Named states**

| actor / part | state id | what |
|---|---|---|
| doubters3 | `s29_doubters_claws_up` | the three doubters waist-up in depth, claws up (aunt near) |
| doubters3 | `s29_doubters_claws_hidden` | all three: claws whipped behind their backs, chests out, eyes up-left lids .3; the aunt's mouth a small 'o' |
| doubters3.uncle_stalks | `s29_uncle_stalks_full` | uncle's stalks full |
| doubters3.uncle_stalks | `s29_uncle_stalks_half` | uncle's stalks half retracted |

**Timing**

| frame | who | what |
|---|---|---|
| 2769 | all | OPEN low 3/4 on the three, claws up; soft push |
| 2780 | doubters3 | 'NOT' (S 2785): a 4 px flinch down 2780-2785, ONE shared NEW DRAWING on 2786 (claws hidden, innocent), settle 3 px; the uncle's stalks half-retract 2790-2798; three whistle notes fade in 2786, 2794, 2802 and drift up 40 px over 50 f (fading out at the cut) |

**Reads:** doubters3 s29_doubters_claws_up/_hidden reads dy + part uncle_stalks (full/half); overlays note1-3 (alpha, dy px)

### Shot 30   frames 2837-2941   "That's the bucket."   (CRANE UP AND BACK: the living room is inside a giant bucket)

**Named states**

| actor / part | state id | what |
|---|---|---|
| hero | `s30_hero_stack_tall_tiny` | hero tiny on the stack top, near the rim |
| doubters3 | `s30_doubters_rug_tiny` | the doubters tiny on the rug, looking up |

**Timing**

| frame | who | what |
|---|---|---|
| 2837 | all | REVEAL crane up and back: scale 1.40 -> 1.00 out_cubic over 2837-2905 (fast off the cut, slowing to a stop), then a creep to 0.995 by the cut |
| 2867 | camera | 'BUCK-et' (S 2866): on 2867 the camera is at scale 1.070 about (540, 860): lay the set out so the rim and the sky ring are FULLY in frame at that scale (G16); after it nothing new; 37 f rest after the crane stops |

**Reads:** set: the living room inside the riveted bucket wall with tallies I and II, the rim and sky ring fully in frame at camera scale 1.070; hero, doubters tiny; bg sky drift

### Shot 31   frames 2942-3047   "When you climb, you remind them"   (HIGH FROM THE RIM straight down: his hand reaches us)

**Named states**

| actor / part | state id | what |
|---|---|---|
| hero | `s31_hero_climb_reach` | hero from the rim straight down: climbing up toward us, hand reaching |
| hero | `s31_hero_hand_rim` | same, his hand on the rim (near the lens) |
| doubters3 | `s31_doubters_heads_mid` | doubters small below, heads tipped up a little |
| doubters3 | `s31_doubters_heads_up` | doubters, heads tipped right up following him |

**Timing**

| frame | who | what |
|---|---|---|
| 2942 | all | OPEN high from the rim straight down; soft push |
| 2953 | hero + doubters3 | 'CLIMB' (S 2966): hand to the rim 2953-2965 (12 f in_out, settle 3 %); the doubters' heads tip up 2957-2969; blinks 3010 (hero), 3025 (one doubter) |

**Reads:** hero s31_hero_climb_reach/_hand_rim (blend) + blink + breath; doubters3 s31_doubters_heads_mid/_up (blend) + blink

### Shot 32   frames 3048-3138   "they could climb too."   (PROFILE CLOSE on the uncle: he looks at his own claw)

**Named states**

| actor / part | state id | what |
|---|---|---|
| uncle | `s32_uncle_profile_lookup` | uncle profile close, stalks up toward the hero |
| uncle | `s32_uncle_claw_look` | same, the rust claw raised before his face, stalks bent down to look at it |

**Timing**

| frame | who | what |
|---|---|---|
| 3048 | all | OPEN profile close, quiet; soft push |
| 3070 | uncle | 'CLIMB' (S 3085, hedged between the k-l and the ai): claw up before his face, stalks bend to it 3070-3084 (14 f in_out, no overshoot); blink 3118 (34 f after); hold |

**Reads:** uncle s32_uncle_profile_lookup/_claw_look (blend) + blink (the stalk eyes) + breath

### Shot 33   frames 3139-3287   "And that hurts more than watching you fall."   (LOW, ON THE FLOOR: the doubters as a cinema row with a popcorn bucket)

**Named states**

| actor / part | state id | what |
|---|---|---|
| doubters3 | `s33_row_watching` | the three seated on the floor like a cinema row, watching up; aunt with a striped popcorn bucket at her chest; uncle chewing |
| doubters3 | `s33_row_sour` | the same row: mouths pained flat, brows down; the uncle frozen mid-bite (kernel at his mouth) |
| doubters3.tub | `s33_tub_chest` | the aunt's tub at her chest |
| doubters3.tub | `s33_tub_lap` | the tub lowered to her lap |

**Timing**

| frame | who | what |
|---|---|---|
| 3139 | all | OPEN low on the floor: the cinema row in the hero's shadow (light `shadow` 1), the uncle chewing (`chew` sine 14 f); soft push |
| 3150 | light + doubters3 | 'HURTS' (S 3165): the shadow slides up and off 3150-3170 (20 f in_out); faces sour 3156-3166 (10 f, no overshoot), the chew ends on a zero just before; blink 3200 |
| 3226 | doubters3.tub | 'FALL' (S 3247): the aunt lowers the tub 3226-3246 (20 f in_out); 42 f hold (the last joke) |

**Reads:** doubters3 s33_row_watching/_sour (blend) + part tub (chest/lap) + `chew` (uncle jaw) + blink; light `shadow` 0-1 (the hero's shadow across their faces, sliding up)

## End card

Frames 3846-4038: render.py's standard UNLEARN card; no beats.

## Stress table (beat words)

| word | text | word starts | S (stressed vowel) | how read |
|---|---|---|---|---|
| 4 | crabs | 52 | 64 | CRABS: vowel after the k burst 57 and the r (auto took the loudest 70) |
| 7 | them | 127 | 134 | THEM: vowel after the th |
| 12 | lid, | 201 | 204 | LID: l voiced from 201, vowel 204 |
| 19 | past | 339 | 350 | PAST: p closure 343-344, burst 345, vowel 350 |
| 23 | scared | 434 | 445 | SCARED: s hiss 434-441, k burst 443, vowel 445 |
| 25 | climb | 469 | 473 | CLIMB: the ai after the k-l |
| 29 | smiles, | 555 | 566 | SMILES (check word, set by hand): sm 555-564, the ai 565-566 (auto took 570) |
| 30 | just | 610 | 614 | JUST: vowel 614 |
| 31 | watch. | 622 | 627 | WATCH: w 624-625, vowel 627 |
| 35 | climbing, | 761 | 764 | CLIMB-ing: k burst 762, ai 764 |
| 36 | claw | 801 | 810 | CLAW (check word): k burst 802 (the word start 801 is right, not 8 f late), closure 806-809, vowel 810 |
| 38 | claw, | 853 | 863 | CLAW: k burst 854.5, closure 857-862, vowel 863 (auto took the burst 855): same burst-to-vowel 8.5 f as word 36 |
| 42 | top. | 931 | 938 | TOP: t burst 932, aspiration, vowel 938 |
| 44 | another | 995 | 1016 | a-NOTH-er: second syllable 1016 (auto took 'er' 1025) |
| 48 | leg | 1083 | 1089 | LEG: l voiced, vowel 1089 |
| 50 | pulls | 1135 | 1142 | PULLS: p burst 1136, vowel 1142 |
| 53 | down. | 1178 | 1181 | DOWN: d burst 1179, vowel 1181 |
| 57 | higher | 1276 | 1280 | HIGH-er: h, ai 1280 |
| 59 | time. | 1309 | 1313 | TIME: t 1310, vowel 1313 |
| 61 | crabs | 1368 | 1373 | CRABS: k 1369, r, vowel 1373 |
| 63 | him, | 1406 | 1409 | HIM: after the b of 'grab' (dip 1408), vowel 1409 |
| 66 | goes. | 1465 | 1470 | GOES: g 1469, vowel 1470 |
| 72 | out | 1593 | 1594 | OUT: vowel 1594 |
| 78 | let | 1687 | 1690 | LET: vowel 1690 |
| 80 | leave. | 1717 | 1725 | LEAVE: l voiced from 1717, ee 1725 |
| 82 | why | 1786 | 1787 | WHY: w glide 1786, ai 1787 |
| 87 | lid, | 1830 | 1835 | LID: vowel 1835 |
| 90 | says. | 1896 | 1902 | SAYS (check word): s hiss 1896-1901, vowel 1902 |
| 93 | each | 1957 | 1959 | EACH: vowel 1959 |
| 99 | same | 2072 | 2079 | SAME: s hiss 2070-2078, vowel 2079 |
| 106 | gym. | 2181 | 2186 | GYM: dzh 2184, vowel 2186 |
| 110 | trying | 2242 | 2247 | TRY-ing: t 2243, r, ai 2247 |
| 112 | impress? | 2267 | 2280 | im-PRESS: p closure 2272-2273, r, e 2280 |
| 116 | business. | 2354 | 2356 | BUS-iness: b 2354, vowel 2356 |
| 118 | never | 2409 | 2419 | NEV-er: n 2418, e 2419 |
| 119 | works. | 2432 | 2446 | WORKS: w glide from 2432, vowel 2446 |
| 122 | reading, | 2505 | 2516 | READ-ing: ee 2516 |
| 123 | saving, | 2531 | 2557 | SAV-ing: s hiss 2531-2556, a 2557 |
| 124 | changing. | 2590 | 2593 | CHANG-ing: ch 2592, ai 2593 |
| 128 | better | 2676 | 2678 | BET-ter: b 2677, e 2678 (auto took 'ter' 2685) |
| 131 | now? | 2709 | 2713 | NOW: n 2711, au 2713 |
| 133 | not | 2783 | 2785 | NOT: n 2784, o 2785 |
| 137 | bucket. | 2865 | 2866 | BUCK-et: b 2865, u 2866 |
| 140 | climb, | 2964 | 2966 | CLIMB: k 2965, ai 2966 |
| 146 | climb | 3078 | 3085 | CLIMB: hedge: k-l 3079-3083, dip 3084, the ai 3085 |
| 150 | hurts | 3160 | 3165 | HURTS: h, vowel 3165 |
| 155 | fall. | 3241 | 3247 | FALL: f hiss 3239-3246, vowel 3247 |
| 158 | climbing, | 3324 | 3325 | CLIMB-ing: k 3324, ai 3325 |
| 161 | leave | 3387 | 3389 | LEAVE: l voiced, ee 3389 |
| 169 | top | 3508 | 3517 | TOP: t burst 3509, aspiration 3510-3516, o 3517 (auto 3517) |
| 171 | real. | 3546 | 3555 | REAL: r voiced, ee 3555 |
| 177 | leg, | 3655 | 3659 | LEG: l dip 3657, e 3659 |
| 180 | back, | 3717 | 3723 | BACK: b 3722, a 3723 |
| 183 | going. | 3792 | 3798 | GO-ing: g 3797, o 3798 |

## Landing check (through build/timeline.py)

| shot | word | S | planned | shown | window | gag | what |
|---|---|---|---|---|---|---|---|
| 1 | crabs | 64 | 65 | 65 | 64-67 | yes | stalks swing down to the bucket (glance) |
| 2 | them | 134 | 134 | 134 | 131-135 |  | the ball hand lets go; the crab drops (t squared, to the cut) |
| 3 | lid, | 204 | 205 | 205 | 204-207 | yes | backhand flick; the lid flies off left |
| 5 | past | 350 | 351 | 351 | 350-353 | yes | bends and picks up the lid |
| 6 | scared | 445 | 446 | 446 | 445-448 | yes | leans back, holds the lid out |
| 6 | climb | 473 | 472 | 472 | 470-474 |  | eye dots dart down |
| 7 | smiles, | 566 | 565 | 565 | 563-567 |  | smirk |
| 7 | watch. | 627 | 628 | 628 | 627-630 | yes | head lands on the lens + knowing look (look to camera #1) |
| 8 | climbing, | 764 | 763 | 763 | 761-765 |  | first reach, body up 20 px |
| 8 | climbing, | 764 | 767 | 767 | 764-767 | yes | the puller's stalks turn to follow (G4b) |
| 9 | claw | 810 | 811 | 811 | 807-811 |  | right claw grips (the reach is the cut) |
| 9 | claw, | 863 | 864 | 864 | 860-864 |  | left claw grips (reach arrived on the k burst 855) |
| 10 | top. | 938 | 937 | 937 | 935-939 |  | claw hooks the rim, eyes wide; flare; tally I |
| 11 | another | 1016 | 1017 | 1017 | 1016-1019 | yes | stalks swing to the hero (G5) |
| 12 | leg | 1089 | 1088 | 1088 | 1086-1090 |  | pincer clamps the leg |
| 13 | pulls | 1142 | 1143 | 1143 | 1142-1145 | yes | belly-up fall begins (G6) |
| 13 | down. | 1181 | 1181 | 1181 | 1178-1182 |  | splash on 'DOWN' |
| 14 | higher | 1280 | 1281 | 1281 | 1280-1283 | yes | tally II scratched (G7) |
| 14 | time. | 1313 | 1314 | 1314 | 1310-1314 |  | the puller deflates (after a 24 f eye-roll) |
| 15 | crabs | 1373 | 1374 | 1374 | 1373-1376 | yes | first of three clamps (G8a ripple) |
| 15 | him, | 1409 | 1408 | 1408 | 1406-1410 |  | grip lost |
| 16 | goes. | 1470 | 1471 | 1471 | 1470-1473 | yes | the stalks droop (G8) |
| 18 | leave. | 1725 | 1726 | 1726 | 1725-1728 | yes | four claws snap on on ONE frame (G9) |
| 19 | why | 1787 | 1786 | 1786 | 1784-1788 |  | takes the lid |
| 19 | lid, | 1835 | 1836 | 1836 | 1835-1838 | yes | lid becomes a tea tray (G10) |
| 20 | says. | 1902 | 1903 | 1903 | 1902-1905 | yes | empty hands lower (G10b) |
| 21 | each | 1959 | 1960 | 1960 | 1959-1962 | yes | the ring starts turning (G11a) |
| 22 | same | 2079 | 2084 | 2084 | 2076-2093 |  | friend's head turns to the hero (staggered group, 4 f apart) |
| 22 | same | 2079 | 2088 | 2088 | 2076-2093 |  | uncle's head turns to the hero (staggered group, 4 f apart) |
| 22 | same | 2079 | 2092 | 2092 | 2076-2093 |  | aunt's head turns to the hero (staggered group, 4 f apart) |
| 23 | gym. | 2186 | 2185 | 2185 | 2183-2187 |  | curl up |
| 24 | trying | 2247 | 2246 | 2246 | 2244-2248 |  | eyes slide to the hero |
| 24 | impress? | 2280 | 2281 | 2281 | 2280-2283 | yes | the hand is the rust claw (G12) |
| 25 | business. | 2356 | 2355 | 2355 | 2353-2357 |  | sign spins to OPEN |
| 26 | never | 2419 | 2418 | 2418 | 2416-2420 |  | eyes rise out on stalks |
| 26 | works. | 2446 | 2447 | 2447 | 2446-2449 | yes | the sign reads CLOSED (G13) |
| 27 | reading, | 2516 | 2515 | 2515 | 2513-2517 |  | new stack level |
| 27 | saving, | 2557 | 2556 | 2556 | 2554-2558 |  | new stack level |
| 27 | changing. | 2593 | 2592 | 2592 | 2590-2594 |  | new stack level |
| 28 | better | 2678 | 2679 | 2679 | 2678-2681 | yes | first of three clamps (G14, 15's ripple) |
| 28 | now? | 2713 | 2712 | 2712 | 2710-2714 |  | the tug: windmill |
| 29 | not | 2785 | 2786 | 2786 | 2785-2788 | yes | claws behind their backs (G15) |
| 30 | bucket. | 2866 | 2867 | 2867 | 2866-2869 | yes | the rim and the sky ring fully in frame (scale 1.070) |
| 31 | climb, | 2966 | 2965 | 2965 | 2963-2967 |  | hand to the rim |
| 32 | climb | 3085 | 3084 | 3084 | 3082-3086 |  | claw raised before his face |
| 33 | hurts | 3165 | 3166 | 3166 | 3165-3168 | yes | faces sour, uncle frozen mid-bite (G17) |
| 33 | fall. | 3247 | 3246 | 3245 | 3244-3248 |  | the tub lowered to the lap |
| 34 | climbing, | 3325 | 3325 | 3325 | 3322-3326 |  | passes tally II (dy -140.5) |
| 35 | leave | 3389 | 3390 | 3390 | 3386-3390 |  | kind glance down |
| 36 | top | 3517 | 3516 | 3516 | 3514-3518 |  | claw over the rim |
| 36 | real. | 3555 | 3556 | 3556 | 3552-3556 |  | the sun flares |
| 37 | leg, | 3659 | 3658 | 3658 | 3656-3660 |  | clamps the rear leg |
| 37 | back, | 3723 | 3723 | 3723 | 3720-3724 |  | slips off by itself |
| 38 | going. | 3798 | 3797 | 3797 | 3795-3799 |  | steps over the rim |
