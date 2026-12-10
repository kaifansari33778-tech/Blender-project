# two_frogs: motion notes for the Choreographer (from the Director)

Director, 2026-12-10, written by `work/director_shotlist_full.py` from `shotlist_full.json`. You write `beats_full.json` (read by `build/timeline.py`, format: video/musashi/beats_spec.md section M; models: video/crab_pulls/beats_full.json and video/genius_habits/beats_full.json) and your own motion notes for the Artists. Global frames at 60 fps; voice v1 locked (5087 frames, end card from 4905).

## Rules for this video

- Jokes land 1 frame after the stressed word (lead rule): every gag beat here is word frame + 1 unless the notes say why not (11, 21, 24, 2). Move to the stressed vowel if it is late (s, st, th, k openings), never earlier than the word.
- agents/REFERENCE_MOTION_RULES.md: pose and face changes are 1-2 frame drawing swaps with a small overshoot and a 4-8 f settle; glances 10-12 f eased with the eyes leading the head by 3 f; edge entrances eased 10-14 f; pops 0 -> 110 -> 100 % over 6 f (heads over the rim in 4 and 5 only).
- Frogs move like frogs: hops are 2-3 drawings (crouch, stretch, land squash); no frog slides, walks upright or gestures with a foot except the foot-flag (16 f: key + 2 in-betweens out and back) and the foot on the eardrum (35).
- Big changes are new drawings on cuts or 1-2 f swaps in held shots (falls are one rigid drawing translated: 3, 14, 19, 20, 28). Never bend one drawing into another.
- The sacs: inflate 4 f eased out, deflate 6 f eased in (30), slow deflate 20 f (23); C1's empty bag hangs with a 2-swing settle.
- Nods (the 'like'): 8 f down, 8 f up, in sync across the crowd.
- Hard cuts only. No whips, spins, shakes (one 1 f 10 px bump on the splat, 18) or freezes. The crane in 6 is the only big camera move.
- Camera: slow push or pull 2-5 % over the shot, direction alternating as listed; locked only in 21 (deadpan wave).
- Nothing starts in the first 15 f after a cut or the last 24 f before the next; hold a joke 20 f+ still after it lands.
- Quiet shots (32-40, 42-47): no bounce, no pop; breathing, blinks, the small moves listed, and the light.
- Holds must live: breathing on every frog (sy 1 % over 60-90 f), blinks 3 f shut, grass and fern sway, dust in the light shafts; at least 0.5 px/f camera drift.

## The beats and frames, shot by shot

Every beat below is already anchored to its word in words.json (index i) and placed at word frame + offset; joke beats are +1 (the lead's rule) unless the shot's notes say why not. Window per shot: no beat in the first 15 f after the cut or the last 24 f before the next cut (the generator checks it). `set` = the drawing the Artist swaps to on that beat; you own the frames either side (wind-up, overshoot, settle).

### Shot 1  f0-154 (2.58 s)  LOW TRACKING SHOT AT FERN HEIGHT: two frogs mid-hop in sync, the pit's black lip already in the moss at the right

- Words: "Two frogs were hopping through the forest"
- Camera: track + push 1.00 -> 1.05 about [600, 800] (the ground and the fern stems slide left under them (background travel 6 px/f, foreground ferns 10 px/f); push 5 %)
- Actors at the cut: frog2 = `hop_34R` (mid-hop, extended); frog1 = `hop_34R` (same drawing, in phase)
- **f58** (i4 'hopping' f57 +1) [swap] both land on the same frame (mirrored landing drawings), squash 3 f  -> set frog2=`land_34R`, frog1=`land_34R`
- **f104** (i7 'forest' f103 +1) [swap] both launch again in sync; frog 2 a hair higher  -> set frog2=`hop_34R`, frog1=`hop_34R`
- Notes: Hop cycle in sync (2 drawings on twos); landing squash 3 f; ground travel constant; nothing in the last 24 f.


### Shot 2  f155-251 (1.62 s)  PROFILE AT THE LIP: both hang in mid-air over the black, legs still extended (cartoon hang-time)

- Words: "and fell into a deep"
- Camera: slow pull 1.04 -> 1.00 about [540, 760] (pull out 4 %: the drop gets wider)
- Actors at the cut: frog2 = `hang_profileR` (legs extended in mid-air); frog1 = `hang_34R` (behind, higher); leaf = `hang`
- **f188** (i10 'into' f187 +1) [glance] both look down (eyes lead the head by 3 f, 10 f)  -> set frog2=`hang_lookdown`, frog1=`hang_lookdown`
- **f228** (i12 'deep' f228 +0) [swap] they look at each other: frog 2 a small shrug-smile, frog 1 wide-eyed  -> set frog2=`hang_shrug`, frog1=`hang_wide`
- Notes: The hang is dead still apart from the glances; 'deep' is on its word (the window ends there); hold 20 f after it.


### Shot 3  f252-321 (1.17 s)  TOP-DOWN INTO THE PIT: two small frogs fall away into a dark ring, looking up at us

- Words: "pit."
- Camera: slow push 1.00 -> 1.06 about [540, 860] (push down the shaft 6 %: the fall)
- Actors at the cut: frog2 = `fall_topdown` (shrinking 1.0 -> .6 over the shot); frog1 = `fall_topdown`; leaf = `spiral`
- no beat: the picture is complete at the cut
- Notes: Scale the frogs down on an ease-in (falling faster); leaf spiral 2 drawings on threes.


### Shot 4  f322-411 (1.50 s)  WORM'S-EYE FROM THE PIT FLOOR past frog 2: a ring of gold sky, heads pop over the rim one by one

- Words: "The other frogs ran to the edge"
- Camera: slow pull 1.03 -> 1.00 about [540, 600] (pull 3 %: the ring grows)
- Actors at the cut: frog2 = `sit_lookup_34L`; frog1 = `flat_dazed`; crowd = `rim_empty` (heads below the rim)
- **f358** (i17 'ran' f357 +1) [pop] heads pop over the rim one by one on twos (C1, C3, C4, C5, 6 f apart), each a 2 f squash  -> set crowd=`rim_pop_seq`
- Notes: Pops on twos, 2 f squash each, no size pop on the frame; the heads then settle (4 f).


### Shot 5  f412-484 (1.22 s)  LOW TELEPHOTO ON THE RIM ROW: six faces, every pupil drops at once

- Words: "and looked down."
- Camera: slow push 1.00 -> 1.03 about [540, 700] (push 3 %)
- Actors at the cut: crowd = `row_lean_over` (C2 on C1's head); c6 = `offscreen_right` (pops in on the beat)
- **f442** (i23 'down.' f441 +1) [swap] every pupil drops to the bottom of every eye on the same frame; 10 f later C6 the froglet pops in at the right end, gasping  -> set crowd=`pupils_down`
- Notes: Pupils: 1 f swap; C6 pop 2 f squash, panting loop on twos.


### Shot 6  f485-628 (2.40 s)  CRANE UP THE WALL from the two frogs at the bottom to the row of staring faces

- Words: "It was deep, way too deep,"
- Camera: crane 1.00 -> 1.00 about [540, 960] (pan_y keyed on 'way': 0 -> -2600 px over 40 f eased in-out over a tall wall drawing (over-scan 120 px each side, no black bands); then a 2 % push on the faces)
- Actors at the cut: frog2 = `sit_lookup_34L`; frog1 = `sit_lookup_34R`; worm = `out` (pulls in as the camera passes); crowd = `row_lean_over`
- **f549** (i27 'way' f548 +1) [camera] the crane starts: 40 f eased up the wall past the root knot and the worm (b) to the rim row
- **f503** (i26 'deep,' f502 +1) [swap] the camera settles on the faces; C4's eyes go wider  -> set crowd=`eyes_wide`
- Notes: Crane 40 f in-out; nothing else moves during it; settle 2 % push.


### Shot 7  f629-712 (1.40 s)  EYE LEVEL ACROSS THE PIT from the far rim: the whole comment section on one ledge, the sun behind them

- Words: "and they started shouting,"
- Camera: slow pull 1.03 -> 1.00 about [540, 680] (pull 3 %)
- Actors at the cut: crowd = `row_far_rest`; c6 = `row_far_rest`
- **f660** (i33 'shouting,' f659 +1) [swap] every mouth opens and every sac inflates to shout size on the same frame (4 f): sacs round 1  -> set crowd=`shout_round1`
- Notes: Sacs inflate 4 f eased out; shout loop 2 drawings on threes.


### Shot 8  f713-854 (2.37 s)  LOW CLOSE ON THE TOP COMMENT: chin on the rim, the Reply Guy on his head, the Latecomer lands behind

- Words: "you'll never get out. Stop trying."
- Camera: slow push 1.00 -> 1.04 about [520, 720] (push 4 %)
- Actors at the cut: c1 = `chin_on_rim_34L`; c2 = `on_c1_34`; c6 = `offscreen_right`
- **f748** (i36 'get' f747 +1) [swap] C1's sac swells slowly as he speaks; C2 mouths the same words 4 f late  -> set c1=`speak_sac_swell`, c2=`echo_mouth`
- **f760** (i37 'out.' f759 +1) [nod] C2 nods hard twice (8 f down, 8 up: the 'like')  -> set c2=`nod`
- **f801** (i38 'Stop' f800 +1) [enter] C6 the froglet lands on the rim behind at the right, mid-hop, eyes shut, mouth already open; 24 f later his eyes open and he finally looks down  -> set c6=`land_eyes_shut`
- Notes: Mouth loop on threes; C2 echo lags 4 f; nods 8+8 f; C6 landing squash 3 f.


### Shot 9  f855-975 (2.02 s)  EYE-LEVEL THREE-QUARTER CLOSE ON THE CONCERN TROLL: the pity tilt and the slow blink

- Words: "You're wasting your strength."
- Camera: slow pull 1.04 -> 1.00 about [440, 720] (pull 4 %)
- Actors at the cut: c3 = `look_down_34R`; crowd_bg = `soft_row` (C5, C1 behind)
- **f886** (i41 'wasting' f885 +1) [swap] C3's head tilts 20 degrees, pity brows pinch  -> set c3=`tilt_pity`
- **f917** (i43 'strength.' f916 +1) [blink] the slow sympathetic blink (6 down, 2 held, 6 up); behind, C5 and C1 nod three times (likes)  -> set c3=`tilt_blink`, crowd_bg=`nod_x3`
- Notes: Tilt 2 f swap + 6 f settle; blink 6/2/6; nods 8+8 x3.


### Shot 10  f976-1050 (1.25 s)  HIGH THREE-QUARTER over the pit onto the old toad: eyes shut, the slow head shake

- Words: "It's over. Just"
- Camera: slow push 1.00 -> 1.04 about [540, 760] (push 4 %)
- Actors at the cut: c5 = `bowed_eyes_shut`
- **f995** (i45 'over.' f994 +1) [loop] slow head shake (2 swings, 12 f each), long exhale, his sac deflates with the breath  -> set c5=`shake_exhale`
- Notes: Shake 2 swings x 12 f, eased; exhale = sac down over 20 f.


### Shot 11  f1051-1139 (1.48 s)  LOW ON THE RIM ROW, the tiniest frog centred: the biggest sac (the frame reused in 39 and 41)

- Words: "give up."
- Camera: slow push 1.00 -> 1.03 about [540, 660] (push 3 % (the same move in 39 and 41))
- Actors at the cut: c4 = `shout_34`; crowd = `row_shout_low`
- **f1069** (i48 'up.' f1064 +5) [swap] on the vowel of 'up' C4's sac balloons to the size of his head in 4 f and he rocks back on his heels; the others nod once  -> set c4=`balloon_round1`, crowd=`nod_once`
- Notes: Balloon 4 f eased out + 4 f settle; rock back 1 f swap; nod 8+8.


### Shot 12  f1140-1246 (1.78 s)  LOW THREE-QUARTER ON FROG 1 in the mud: the crowd small and back-lit above

- Words: "The first frog looked up at them"
- Camera: slow push 1.00 -> 1.04 about [520, 760] (push 4 %)
- Actors at the cut: frog1 = `crouch_34R`; crowd = `row_far_small`
- **f1182** (i52 'looked' f1181 +1) [glance] frog 1's eyes lift to the rim, the head follows 3 f later  -> set frog1=`look_up`
- Notes: Eyes lead 3 f, glance 10 f; breathing.


### Shot 13  f1247-1363 (1.95 s)  HIGH FROM THE FAR RIM: frog 1 nods in time with the row of nodding heads at the top

- Words: "and believed every word."
- Camera: slow pull 1.03 -> 1.00 about [560, 760] (pull 3 %)
- Actors at the cut: frog1 = `face_up_34`; frog2 = `sit_34L`; crowd = `row_far_nod` (nodding from the cut)
- **f1294** (i58 'every' f1293 +1) [nod] frog 1 starts nodding in the crowd's exact rhythm (8 f down, 8 up); frog 2 looks from the crowd to frog 1  -> set frog1=`nod_agree`, frog2=`look_at_f1`
- Notes: Nods 8+8 f locked to the crowd's; frog 2's glance 12 f.


### Shot 14  f1364-1432 (1.15 s)  SIDE MEDIUM ALONG THE WALL: frog 1 at the top of a weak jump folds and drops

- Words: "He stopped jumping."
- Camera: slow push 1.00 -> 1.03 about [600, 760] (push 3 %)
- Actors at the cut: frog1 = `jump_top_profileL`
- **f1390** (i62 'jumping.' f1389 +1) [swap] at the top of the arc his legs fold (1 f swap) and he drops straight down out of the frame bottom (one rigid falling drawing, 10 f)  -> set frog1=`abort_fold`
- Notes: 1 f fold swap; the drop is one rigid drawing translated down 10 f ease-in.


### Shot 15  f1433-1519 (1.45 s)  MUD-LEVEL THREE-QUARTER: the hot-bath sink

- Words: "He sat down in the mud"
- Camera: slow pull 1.04 -> 1.00 about [540, 820] (pull 4 %)
- Actors at the cut: frog1 = `sink_belly`
- **f1485** (i68 'mud' f1484 +1) [swap] he lowers to the chin like into a hot bath (drawing 2 of 3), eyes half shut; a contented sigh bubble rises  -> set frog1=`sink_chin`
- Notes: Sink swaps 2 f; sigh bubble rises 20 f and pops.


### Shot 16  f1520-1643 (2.07 s)  TOP-DOWN MACRO on his head in the mud: the eyes sink in, a leaf for a blanket

- Words: "and he closed his eyes."
- Camera: slow push 1.00 -> 1.04 about [540, 820] (push 4 %)
- Actors at the cut: frog1 = `head_topdown_open`; leaf = `offscreen_top`
- **f1559** (i72 'his' f1558 +1) [swap] the two eye bumps sink flush with the mud (8 f), the lids close  -> set frog1=`eyes_retract`
- **f1579** (i73 'eyes.' f1569 +10) [enter] the oak leaf drifts in from the top edge and lands on his head like a blanket; one mud bubble pops  -> set leaf=`land_on_f1`
- Notes: Eye sink 8 f eased; leaf 2 tumbling drawings on threes, lands with a 3 f settle; hold still into the 0.85 s pause.


### Shot 17  f1644-1768 (2.08 s)  LOW THREE-QUARTER ON FROG 2 IN A SHAFT OF SUN: the thank-you wave

- Words: "But the second frog kept going."
- Camera: slow push 1.00 -> 1.04 about [560, 780] (push 4 %)
- Actors at the cut: frog2 = `crouch_34R`; crowd = `row_far_small`
- **f1700** (i78 'kept' f1699 +1) [swap] he looks up at the rim and smiles  -> set frog2=`look_up_smile`
- **f1721** (i79 'going.' f1720 +1) [swap] the foot-flag: hind leg straight out sideways, orange toes spread, one small circle (16 f); above, every open mouth stalls for 1 f  -> set frog2=`footflag`
- Notes: Wave: 1 key + 2 in-betweens out and back, 16 f; the stall is 1 f on all mouths.


### Shot 18  f1769-1871 (1.72 s)  PROFILE CLOSE ALONG THE WALL: the leap and the starfish splat

- Words: "He jumped, hit the wall,"
- Camera: slow pull 1.03 -> 1.00 about [420, 760] (pull 3 %)
- Actors at the cut: frog2 = `leap_profileL`
- **f1824** (i82 'hit' f1823 +1) [swap] splat: face-first flat starfish on the wall (2 f swap), held 8 f; a 1 f 10 px bump  -> set frog2=`splat_starfish`
- Notes: 2 f swap, 1 f bump 10 px, hold 8 f, then he starts to peel (2 f).


### Shot 19  f1872-1947 (1.27 s)  LOW FROM THE FLOOR UP THE WALL: he drops back toward us; the wet print above; the bullfrog peers over and nods

- Words: "fell back down."
- Camera: slow push 1.00 -> 1.03 about [540, 760] (push 3 %)
- Actors at the cut: frog2 = `fall_back_belly` (one rigid falling drawing travelling down 140 px); c1 = `peer_over_small`
- **f1910** (i87 'down.' f1909 +1) [nod] at the rim C1 nods once, slowly ('told you')  -> set c1=`nod_told_you`
- Notes: The fall is one rigid drawing eased in; C1 nod 14 f down, 14 up.


### Shot 20  f1948-2099 (2.53 s)  SIDE MEDIUM AT THE WALL FOOT: the launch, the skid in the drip, the flip

- Words: "He jumped again, slipped, landed on his"
- Camera: slow pull 1.03 -> 1.00 about [560, 860] (pull 3 %)
- Actors at the cut: frog2 = `crouch_puddle_34`
- **f1968** (i90 'again,' f1967 +1) [swap] the launch from the puddle  -> set frog2=`launch_side`
- **f2011** (i91 'slipped,' f2010 +1) [swap] his launch foot skids in the drip (2 f), body tips backward in the air  -> set frog2=`skid_tip`
- **f2057** (i92 'landed' f2056 +1) [swap] mid-flip, belly up, legs flailing (rigid drawing), dropping out of the frame bottom  -> set frog2=`flip_midair`
- Notes: Swaps 2 f each with 4 f settles; the flip leaves the frame in 6 f.


### Shot 21  f2100-2154 (0.92 s)  TOP-DOWN ON FROG 2 BELLY-UP IN THE MUD: the upside-down wave

- Words: "back."
- Camera: locked 1.00 -> 1.00 about [540, 900] (locked: the deadpan of the wave)
- Actors at the cut: frog2 = `bellyup_topdown`
- **f2116** (i95 'back.' f2100 +16) [swap] from his back he foot-flags at the crowd, upside down (16 f)  -> set frog2=`bellyup_footflag`
- Notes: Land swap at the cut; the wave key + 2 in-betweens, 16 f; hold.


### Shot 22  f2155-2255 (1.68 s)  LOW WIDE OF THE WHOLE RIM, the sun lower and redder: every sac balloons

- Words: "The crowd got louder."
- Camera: slow push 1.00 -> 1.03 about [540, 620] (push 3 %)
- Actors at the cut: crowd = `row_shout_low_red`; c4 = `shout_34`
- **f2204** (i99 'louder.' f2203 +1) [swap] every sac balloons on the same frame (4 f): C1's like a beach ball, C4's bigger than his whole body, lifting him off the rim, feet paddling  -> set crowd=`balloon_round2`, c4=`lifted`
- Notes: Balloon 4 f eased out; C4 rises 60 px over 20 f with paddling feet on twos.


### Shot 23  f2256-2374 (1.98 s)  CLOSE TWO IN DEPTH: the Reply Guy on top shouts, then looks down for his like; the bullfrog does not move

- Words: "Stop! Are you stupid?"
- Camera: slow pull 1.04 -> 1.00 about [540, 700] (pull 4 %)
- Actors at the cut: c2 = `shout_on_c1`; c1 = `still_lids_half`
- **f2322** (i103 'stupid?' f2321 +1) [glance] C2 looks down at C1, waiting for the nod (12 f)  -> set c2=`look_down_c1`
- **f2341** (i103 'stupid?' f2321 +20) [swap] C1 does not move; C2's sac slowly deflates (20 f)  -> set c2=`sac_deflate_slow`
- Notes: Glance 12 f; hold 8 f; sac deflate 20 f eased.


### Shot 24  f2375-2463 (1.48 s)  HIGH OVER THE CENTRE OF THE PIT: the whole rim leans in like a wall of balloons; at the bottom one small calm frog

- Words: "It's impossible!"
- Camera: slow push 1.00 -> 1.04 about [540, 1000] (push 4 % toward him)
- Actors at the cut: crowd = `ring_balloon`; frog2 = `crouch_small_34`
- **f2403** (i105 'impossible!' f2387 +16) [swap] on the vowel the whole rim leans in at once, sacs pressing out over the lip; frog 2 looks up at them, calm  -> set crowd=`lean_in`, frog2=`look_up_calm`
- Notes: Lean 2 f swap + 6 f settle; frog 2's look 10 f.


### Shot 25  f2464-2535 (1.20 s)  EXTREME CLOSE, LOW: the lock-in crouch, pupils to slits

- Words: "He didn't stop."
- Camera: slow push 1.00 -> 1.02 about [520, 640] (push 2 %)
- Actors at the cut: frog2 = `lockin_crouch_34L`
- **f2499** (i108 'stop.' f2498 +1) [swap] pupils narrow to slits, brows flatten, one eye glint  -> set frog2=`lockin_slits`
- Notes: Pupils 2 f swap + 4 f settle; glint 6 f in.


### Shot 26  f2536-2671 (2.27 s)  WORM'S-EYE UP THE WALL: three jumps, each higher than the last

- Words: "He jumped harder, higher, again"
- Camera: slow push 1.00 -> 1.03 about [540, 760] (push 3 %)
- Actors at the cut: frog2 = `coil_below` (at the bottom edge, coiled, face up)
- **f2557** (i111 'harder,' f2556 +1) [swap] jump 1: a third of the way up  -> set frog2=`jump_h1`
- **f2605** (i112 'higher,' f2604 +1) [swap] jump 2: half way, stretched further  -> set frog2=`jump_h2`
- **f2628** (i113 'again' f2627 +1) [swap] jump 3: two-thirds; the crowd's faces at the top edge  -> set frog2=`jump_h3`
- Notes: Each jump is a 2 f swap to the new height with a 4 f stretch settle; between them a small hang.


### Shot 27  f2672-2750 (1.32 s)  LOW TELEPHOTO ON THE RIM ROW: every head tracks his arc up and down

- Words: "and again"
- Camera: slow pull 1.03 -> 1.00 about [540, 680] (pull 3 %)
- Actors at the cut: crowd = `row_balloon_tele`
- **f2700** (i115 'again' f2699 +1) [loop] every head tilts up then down in sync, twice (12 f each way); C2 a beat late  -> set crowd=`head_track`
- Notes: Head track: 2 drawings (up, down) swapped on the beat cycle, 12 f each.


### Shot 28  f2751-2856 (1.77 s)  LOW ANGLE INTO THE SUN: his silhouette crosses the sun disc on the rim line in one slow arc

- Words: "until one last jump"
- Camera: slow push 1.00 -> 1.05 about [560, 540] (push 5 % into the sun)
- Actors at the cut: frog2 = `head_up_lit_34L` (at the bottom edge); crowd = `rim_silhouettes`
- **f2812** (i119 'jump' f2811 +1) [swap] the arc: his stretched silhouette (one rigid drawing) travels across the sun disc 40 f eased; every crowd head at the rim tilts back in sync  -> set frog2=`silhouette_stretch`, crowd=`heads_back`
- Notes: The arc 40 f in-out, one drawing; heads back 2 f swap in sync.


### Shot 29  f2857-2969 (1.88 s)  EYE LEVEL ALONG THE RIM: he lands between the bullfrog and the dart frog and goes dead still

- Words: "and he was out."
- Camera: slow pull 1.03 -> 1.00 about [540, 760] (pull 3 %)
- Actors at the cut: frog2 = `offscreen_above` (lands on the beat); c1 = `heads_back_openmouth`; c4 = `heads_back_openmouth`
- **f2885** (i123 'out.' f2884 +1) [swap] he lands (one landing drawing, 3 f squash) and settles dead still: chin up, lids half; the grass sways, a drop slides off his toe; the crowd's mouths hang open  -> set frog2=`land_still_aura`
- Notes: Landing 3 f squash + 6 f settle, then nothing moves on him for 60 f except a breath; grass loop on threes; the drop 20 f.


### Shot 30  f2970-3082 (1.88 s)  PROFILE ALONG THE ROW: every sac deflates at once

- Words: "The frogs went silent."
- Camera: slow push 1.00 -> 1.03 about [520, 720] (push 3 %)
- Actors at the cut: c1 = `profileR_balloon`; crowd = `row_profile_balloon`
- **f3020** (i127 'silent.' f3019 +1) [swap] every sac deflates on the same frame (6 f); C4 drops back onto his feet; C1's sac hangs like an empty bag  -> set crowd=`deflate`, c1=`empty_bag`
- Notes: Deflate 6 f eased in; C4 drop 4 f; hold.


### Shot 31  f3083-3181 (1.65 s)  LOW THREE-QUARTER, TWO IN DEPTH: frog 2 near, the bullfrog behind; the wave at point-blank; the latecomer's double take

- Words: "Nobody could believe it."
- Camera: slow pull 1.03 -> 1.00 about [560, 760] (pull 3 %)
- Actors at the cut: frog2 = `crouch_34L_rim`; c1 = `frozen_empty_sac`; c6 = `offscreen_left`
- **f3123** (i130 'believe' f3122 +1) [swap] frog 2 foot-flags at C1, point-blank, smiling; C1 does not wave back  -> set frog2=`footflag_34L`
- **f3151** (i131 'it.' f3150 +1) [enter] C6 hops in late behind them, looks into the empty pit, at frog 2, at the pit again (8 f a look)  -> set c6=`double_take`
- Notes: Wave 16 f; C6 looks 8 f each, eyes lead.


### Shot 32  f3182-3271 (1.50 s)  CLOSE ON THE BULLFROG, SLIGHTLY HIGH: the question asked straight

- Words: "How did you do that?"
- Camera: slow push 1.00 -> 1.03 about [480, 760] (push 3 %)
- Actors at the cut: c1 = `open_eyes_34R`
- **f3233** (i136 'that?' f3232 +1) [swap] he leans in, brows up (curious, not angry)  -> set c1=`lean_curious`
- Notes: Lean 2 f swap + 6 f settle; breathing only.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 33  f3272-3357 (1.43 s)  LOW CLOSE ON FROG 2: the crowd's faces lean in from the top edge

- Words: "Didn't you hear us?"
- Camera: slow pull 1.03 -> 1.00 about [500, 760] (pull 3 %)
- Actors at the cut: frog2 = `calm_up_34L`; crowd = `offscreen_top`
- **f3294** (i139 'hear' f3293 +1) [enter] the crowd's heads lean in from the top edge and the right edge, curious (12 f eased)  -> set crowd=`lean_in_curious`
- Notes: Lean-in 12 f eased; frog 2 still apart from a blink.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 34  f3358-3458 (1.68 s)  EYE-LEVEL THREE-QUARTER CLOSE: the warm smile

- Words: "The frog just smiled and"
- Camera: slow push 1.00 -> 1.03 about [540, 740] (push 3 %)
- Actors at the cut: frog2 = `calm_34R`
- **f3400** (i144 'smiled' f3399 +1) [swap] a slow warm smile, lids soften  -> set frog2=`smile_warm`
- Notes: Smile 2 f swap + 6 f settle; breathing.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 35  f3459-3568 (1.83 s)  LOW PROFILE CLOSE: his front foot rests on his eardrum

- Words: "pointed to his ears."
- Camera: slow pull 1.03 -> 1.00 about [560, 720] (pull 3 %)
- Actors at the cut: frog2 = `profileL_foot_lifting`
- **f3497** (i149 'ears.' f3496 +1) [swap] his front foot rests on the round eardrum (tympanum), gently  -> set frog2=`foot_to_tympanum`
- Notes: Foot rises 10 f eased, rests; hold still into the 0.75 s pause.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 36  f3569-3660 (1.53 s)  SLIGHTLY HIGH THREE-QUARTER: a small warm head shake; behind him the glass frog's pity turns to wonder

- Words: "He was deaf."
- Camera: slow push 1.00 -> 1.03 about [480, 760] (push 3 %)
- Actors at the cut: frog2 = `face_up_34L`; c3 = `soft_behind`
- **f3597** (i152 'deaf.' f3596 +1) [swap] a small warm shake of the head (2 swings, 10 f each), still smiling; behind, C3's brows lift to wonder  -> set frog2=`head_shake_warm`, c3=`wonder`
- Notes: Head shake 2 x 10 f eased; C3 brows 2 f swap.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 37  f3661-3754 (1.57 s)  WORM'S-EYE FROM THE PIT FLOOR (memory): the row as he saw it, mid-shout; the light sweeps across

- Words: "All that time, he thought"
- Camera: slow pull 1.03 -> 1.00 about [540, 640] (pull 3 %)
- Actors at the cut: frog2 = `sit_lookup_smile_34L`; crowd = `row_shout_memory`
- **f3689** (i155 'time,' f3688 +1) [light] the gold shaft slides slowly across the wall behind him (40 f)
- Notes: The light is a slow 40 f sweep; nothing else moves but a blink.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 38  f3755-3843 (1.48 s)  HIGH FROM THE RIM, DOWN AT HIM (memory): his face shining up

- Words: "they were cheering for him."
- Camera: slow push 1.00 -> 1.03 about [540, 760] (push 3 %)
- Actors at the cut: frog2 = `face_up_34`
- **f3772** (i160 'cheering' f3771 +1) [swap] his smile widens, catch-lights grow in his eyes  -> set frog2=`smile_shine`
- Notes: Smile 2 f swap; catch-light 8 f.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 39  f3844-3925 (1.37 s)  THE FRAME OF 11, RE-LIT COLD: the same heckle, as it was

- Words: "Every give up,"
- Camera: slow push 1.00 -> 1.03 about [540, 660] (the same move as 11)
- Actors at the cut: c4 = `balloon_round1`; crowd = `row_shout_low`
- no beat: the picture is complete at the cut
- Notes: No beat: complete at the cut.


### Shot 40  f3926-3984 (0.98 s)  LOW CLOSE ON FROG 2 IN THE SAME COLD: watching their mouths

- Words: "he heard as"
- Camera: slow pull 1.02 -> 1.00 about [540, 760] (pull 2 %)
- Actors at the cut: frog2 = `watch_up_34R`
- no beat: the picture is complete at the cut
- Notes: Complete at the cut; one blink.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 41  f3985-4098 (1.90 s)  THE FRAME OF 11, RE-LIT STADIUM GOLD: the same heckle, the way he saw it

- Words: "keep going."
- Camera: slow push 1.00 -> 1.03 about [540, 660] (the same move as 11)
- Actors at the cut: c4 = `balloon_round1_cheer`; crowd = `row_cheer_low`
- **f4009** (i170 'going.' f4008 +1) [light] the gold rises a step more and the sun bloom swells behind the row (12 f); hold to the cut
- Notes: Hard cut on 'keep' (the cut IS the flip); the bloom 12 f; hold into the 1.15 s pause.


### Shot 42  f4099-4258 (2.67 s)  WORM'S-EYE FROM BESIDE THE CLIMBER: three people lean over the rim of her pit

- Words: "There will always be people at the edge of your pit,"
- Camera: slow pull 1.03 -> 1.00 about [540, 620] (pull 3 %)
- Actors at the cut: climber = `lookup_34L`; man = `offscreen_top`; woman = `offscreen_top`; grey = `offscreen_top`
- **f4157** (i175 'people' f4156 +1) [enter] the big man leans over the rim first (12 f eased)  -> set man=`lean_over`
- **f4195** (i178 'edge' f4194 +1) [enter] the woman and the grey-haired man lean over on either side  -> set woman=`lean_over`, grey=`lean_over`
- Notes: Leans 12 f eased; breathing; one blink on the climber.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 43  f4259-4355 (1.62 s)  LOW CLOSE ON THE BIG MAN at the rim, chin on his crossed forearms

- Words: "telling you it's too deep,"
- Camera: slow push 1.00 -> 1.03 about [520, 740] (push 3 %)
- Actors at the cut: man = `chin_on_arms_34R`
- **f4314** (i186 'deep,' f4313 +1) [swap] he says it slowly, head heavy, eyes half shut  -> set man=`slow_say`
- Notes: Mouth on threes; one slow blink.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 44  f4356-4471 (1.93 s)  EYE LEVEL ALONG THE RIM IN DEPTH: the woman near with her head tilted; the grey man behind shakes his head

- Words: "too hard, too late."
- Camera: slow pull 1.03 -> 1.00 about [540, 720] (pull 3 %)
- Actors at the cut: woman = `tilt_pity_34R`; grey = `eyes_shut_34L`
- **f4422** (i190 'late.' f4421 +1) [loop] the grey man's slow head shake (2 swings, 12 f each), eyes shut  -> set grey=`shake_head`
- Notes: Shake 2 x 12 f eased.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 45  f4472-4631 (2.67 s)  LOW PROFILE CLOSE ON THE CLIMBER AT THE WALL: she turns from the voices to the wall

- Words: "Not every voice deserves your ears."
- Camera: slow push 1.00 -> 1.03 about [560, 760] (push 3 %)
- Actors at the cut: climber = `profileL_face_up`
- **f4512** (i193 'voice' f4511 +1) [glance] she looks away from the rim to the wall (eyes lead, 10 f)  -> set climber=`eyes_to_wall`
- **f4579** (i196 'ears.' f4578 +1) [swap] both ball hands go flat on the wall: the first hold  -> set climber=`hands_on_wall`
- Notes: Glance 10 f eased; hands 2 f swap + 4 f settle.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 46  f4632-4777 (2.43 s)  HIGH FROM THE RIM, DOWN THE WALL: she climbs toward us; the sunrise line slides down to her face

- Words: "The day you stop listening to the wrong ones"
- Camera: slow pull 1.03 -> 1.00 about [540, 700] (pull 3 %)
- Actors at the cut: climber = `climb_1_34`
- **f4665** (i200 'stop' f4664 +1) [swap] she pulls up one hold higher (new drawing, 2 f swap)  -> set climber=`climb_2`
- **f4723** (i204 'wrong' f4722 +1) [light] the sunrise line slides down the wall onto her face (16 f)
- Notes: Climb swap 2 f + 6 f settle; light slide 16 f.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 47  f4778-4904 (2.12 s)  LOW AT FERN HEIGHT ON THE RIM (frame 1's camera): she rises over the edge into the sunrise; frog 2 small and still on the rim, watching

- Words: "is the day you climb out."
- Camera: slow push 1.00 -> 1.04 about [560, 780] (push 4 %, held to the card)
- Actors at the cut: climber = `elbows_on_rim`; frog2 = `still_34L_small`
- **f4833** (i210 'climb' f4832 +1) [swap] she rises chest-up out of the pit into the sun (new drawing, 2 f swap), smiling; frog 2 stays still, one slow blink 20 f later  -> set climber=`rise_out`, frog2=`still_blink`
- Notes: Rise swap 2 f + 8 f settle; frog 2 blink 6/2/6 at +20; then still to the card at 4905.
- Quiet: yes (no bounce, no pop, no gag)

### End card  f4905-5086

Card whole on its first frame (4905); nothing but the ring glint loop. No caption from 4905.

## Counts

- Cuts 47, beats 61, timed changes 108 (1.27 a second, at most 3 in one second).
