# lizard_chicken: motion notes for the Choreographer (from the Director)

Director, 2026-12-13, written by `work/director_shotlist_full.py` from `shotlist_full.json`. You write `beats_full.json` (read by `build/timeline.py` through LIZARD_BEATS; format: video/musashi/beats_spec.md section M; model: video/friends/beats_full.json) and your own motion notes for the Artists. Global frames at 60 fps; voice locked v2 (5441 frames, end card from 5255).

## Rules for this video

- Hard cuts only; no whips, spins, shakes or dissolves (crab, old_mountain lessons). One 1 f bump (8 px) on the strike in 29, the only impact in the video.
- LATCH SWAPS ONLY: every pose, face, eye, gate, light and shadow change is a swap to a new drawing that holds from its landing frame (shotutil.latched); NO cross-dissolve between poses, ever (the fading reflection in 49 is two latched water states); run shotutil.pop_scan AND shotutil.ghost_scan on every sheet.
- Key gags land 0-3 frames BEFORE the stressed vowel (old_mountain lesson): 'pulled' f37, 'hundreds' f191, 'safely' f368, 'called' f513, 'said' f962, 'blamed' f1416 (vowel 1418), 'asking' f1556, 'river' f1745, 'trust' f2008 (vowel 2010), 'crawled' f2980, 'next' f3150 (vowel 3152). Gags that land on a cut ('watched' 261, 'hero' 556, 'another' 1776, 'Another' 1871 and 1951) are drawn complete at the cut. Overrides go in the shot file, never in beats_full.json, when artists work in parallel.
- THE KILL (29): wind-up drawing held from the cut 2798, anticipation drawing (jaws widest, head back) at 2810, the strike drawing latched at 2814 (vowel of 'ate' 2816); the feather burst on drawn outward paths from 2814; the blood splashes appear whole in the strike frame (no growing); one 1 f 8 px bump; hold to the cut 2861. No comic overshoot.
- Comic stretches (1-6, 9-10, 15-21, 31-34): latched swaps with a small overshoot and a 4-8 f settle. Cold and sincere stretches (7-8, 11-14, 22-30, 35-55): eased 12-14 f, NO overshoot, no pop.
- Falling feathers travel on paths drawn frame by frame (12, 14, 29, 30, 47); the frog sinks on a 24 f path (15); never a jump to the resting place.
- R_CAM (8, 12, 13, 22, 23) and NR_CAM (47, 50) are LOCKED; 27, 29, 34, 55 are locked for a held beat. Every other camera drifts or pushes about 3-4 % a second, alternating directions. 54 is the payoff push (to 1.10, eased, still 30 f before the cut); 1 is the one faster push (6 % a second).
- THE LOOK (55): eyes to the lens at 5183 (eased 8 f), the head-turn drawings 2 f apart landing at 5199, then total stillness (no blink, no breathing beyond 1 px) to 5255.
- Light changes inside a shot (22, 23 nights; 35, 41, 43 lamps; 54 the glint) are latched states with a 14 f glow in linear light, keeping 45 %+ of the start brightness; nights keep mean >= 30, moon rims always on (lead: never flat black).
- Holds stay alive: breathing 2-3 px over 120-150 f, blinks of 3 f (never on the kill, the silence of 28 or the look of 55), river ripples, reeds, rain, hyacinth; at most 21 % fully still frames per shot.
- Nothing new starts in the last 24 frames before a cut or in the first 15 after it (the generator checks it).

## The beats and frames, shot by shot

Every beat below is already anchored to its word in words.json (index i) and placed at word frame + offset; joke beats land 0-3 f before the stressed vowel (old_mountain lesson). Window per shot: no beat in the first 15 f after the cut or the last 24 f before the next cut (the generator checks it). `set` = the drawing the Artist swaps to on that beat; you own the frames either side (wind-up, overshoot, settle).

### Shot 1  f0-114 (1.92 s)  WATERLINE CLOSE: the lens ON the brown water surface, half above and half below the line; the lizard's head and neck breaking the surface big at the centre with GOLDIE held in his jaws by her back feathers, her wings flapping, beak wide; a ring of splash drawings

- Words: "A lizard pulled a drowning chicken"
- Camera: push 1.00 -> 1.06 about [560, 820] (the one fast-ish push of the hook, eased (about 6 % a second), toward the jaws and the hen)
- Actors at the cut: lizard = `surface_jaws_34FL`; goldie = `hang_flap_wet`; splash = `ring`
- **f37** (i3 'pulled' f36 +1) [swap] the heave: a NEW drawing latched on 'pulled' (2 f), his head and neck 220 px higher, Goldie clear of the water, dripping; her face goes from panic to relief  -> set lizard=`heave_up_34FL`, goldie=`hang_relief_wet`
- Notes: One latched heave swap with a small overshoot (comic double read, not a scare); the wings flap on twos; the water sheets fall on drawn paths.


### Shot 2  f115-260 (2.43 s)  RESCUE_LOW: the low camera at the waterline on the bank; THE RESCUE POSE: the lizard high-walking out of the river toward the lens, chest-high, one front foot raised, water streaming off, chin up, Goldie dangling from his jaws; the bank behind him packed with hens

- Words: "out of the river while hundreds of chickens"
- Camera: pull 1.04 -> 1.00 about [540, 900] (slow pull back, about 2 % a second)
- Actors at the cut: lizard = `rescue_pose`; goldie = `hang_relief_wet`; crowd = `pecking_200`
- **f191** (i12 'hundreds' f191 +0) [swap] every head in the crowd turns up to him in ONE frame (1 f latch, the crowd drawing 'awed'); Pearl's wings half open  -> set crowd=`awed_turned`
- Notes: The walk is on threes (slow-motion feel) with water sheets on drawn paths; the crowd turn is one latched frame; nothing new in the last 24 f.


### Shot 3  f261-328 (1.13 s)  EYE_CLOSE: a tight profile close on the lizard's head while he walks, the hen in his jaws at the right edge, the crowd soft beyond; his eye has already slid sideways toward the crowd

- Words: "watched."
- Camera: push 1.00 -> 1.03 about [520, 760] (slow push to the eye)
- Actors at the cut: lizard = `profile_eye_side`; goldie = `hang_feet_edge`; crowd = `front_row_soft`
- **f294** (i15 'watched.' f261 +33) [swap] the mouth corner around the hen curls up a few pixels more and the eye narrows (latched swap, small overshoot)  -> set lizard=`profile_curl`
- Notes: Eyes lead by 3 f at the cut (already slid), the curl a latched swap; breathing 2 px.


### Shot 4  f329-466 (2.30 s)  SETDOWN: three-quarter high over the bank, the lizard chest-high entering from the left, setting Goldie on her feet on the sand in front of the first row of hens

- Words: "He set it down safely in front of them,"
- Camera: push 1.00 -> 1.04 about [500, 820] (slow push)
- Actors at the cut: lizard = `setdown_hold_34FR_high`; goldie = `hang_relief_wet`; crowd = `front_rows_awed`
- **f368** (i20 'safely' f367 +1) [swap] Goldie plops out onto her feet (latched), fluffs and stares up adoring; drops fly off  -> set goldie=`stand_fluff_adore`, lizard=`setdown_jaws_open`
- **f430** (i24 'them,' f428 +2) [swap] the stuck golden feather on his lip; the tongue flicks it in (3 drawings on twos, then the lip clean)  -> set lizard=`tongue_flick_feather`
- Notes: The set-down is a latched swap; the tongue flick on twos (out, fork spread, in); hold 30 f after.


### Shot 5  f467-555 (1.48 s)  SURF_LOW: a low wide-ish view across the bank: the flock rushes in and lifts the lizard; on 'called' he rides on the backs of dozens of hens like a crowd surf

- Words: "and the chickens called him their"
- Camera: pull 1.04 -> 1.00 about [540, 820] (slow pull back)
- Actors at the cut: lizard = `lifted_start`; crowd = `rush_in`; pearl = `cheer`
- **f513** (i28 'called' f512 +1) [swap] the hoist: the lizard lifted flat onto the backs of dozens of hens (latched swap to the crowd-surf drawing)  -> set lizard=`crowd_surf`, crowd=`hoist`
- Notes: The hoist is one latched swap with a small comic overshoot, then the carpet bobs on twos.


### Shot 6  f556-641 (1.43 s)  HERO_MUD: low over the mud in front of THE ROCK (its front, flock side), the scratched HERO big across the middle, the lizard set down on top of the rock being crowned; the sun BEHIND the rock so the mud in front lies in the rock's cool shadow

- Words: "hero."
- Camera: push 1.00 -> 1.03 about [540, 760] (slow push toward the rock)
- Actors at the cut: lizard = `rock_crowned`; pearl = `scratch_O`; rock = `front_letters_fresh`
- **f600** (i31 'hero.' f556 +44) [swap] he lifts his chin and closes his eyes in bliss (latched swap)  -> set lizard=`rock_crowned_bliss`
- Notes: The garland settles 4 f from the cut (motion inside the landing drawing), the bliss a latched swap at 600; breathing.


### Shot 7  f642-735 (1.57 s)  LOG_SIDE: eye level along the roost log at night, the hens settling in a row toward the lens, Goldie nearest; on 'saw' every head lifts toward the rock off frame left

- Words: "That night, they saw the lizard"
- Camera: pull 1.03 -> 1.00 about [500, 760] (slow pull)
- Actors at the cut: goldie = `roost_34FL`; flock = `log_row_settle`
- **f699** (i35 'saw' f697 +2) [swap] every head lifts and turns left toward the rock (latched, one frame)  -> set flock=`log_row_look_left`
- Notes: One latched look-up for all; breathing and slow blinks before it.


### Shot 8  f736-867 (2.20 s)  R_CAM, the rock's back (river side), LOW and LOCKED in its visits: the lens just above the river's edge behind THE ROCK; the rock big in the lower middle (y 700-1230), the hollow at its foot on OUR side with the feather pile front-left above y 1230; the lizard on top in three-quarter back view with his head turned to PROFILE toward the flock (his eye and mouth line always read); behind him, the roost log with the flock in a row facing the rock and the lens; the chicken house on stilts and the forest edge at the top; first night: the hollow EMPTY and clean

- Words: "sitting on a rock beside them."
- Camera: locked 1.00 -> 1.00 about [540, 960] (LOCKED (R_CAM): life from breathing, reed sway, river ripples)
- Actors at the cut: lizard = `rock_climb_top`; flock = `log_row_facing`; rock = `back_pile0`
- **f778** (i41 'rock' f779 -1) [swap] he settles flat on the rock (latched swap: belly down, chin up)  -> set lizard=`rock_sit_public`
- Notes: Locked camera; one settle swap; breathing; reeds and ripples on loops.


### Shot 9  f868-919 (0.87 s)  LOG_OTS: over the shoulders of Pearl and Dot on the log (their cheeks, eyes and combs in three-quarter), up at the lizard on the rock in moonlight beyond

- Words: "He's watching over"
- Camera: push 1.00 -> 1.03 about [520, 700] (slow push toward the rock)
- Actors at the cut: pearl = `roost_ots_lean`; dot = `roost_ots_lean`; lizard = `rock_sit_public_far`
- no beat: the picture is complete at the cut
- Notes: Breathing; a slow eye-close on twos.


### Shot 10  f920-1032 (1.88 s)  ROCK_CLOSE: a close three-quarter of the lizard's head and chest on the rock in moonlight, garland on; Dot's sleepy head in the lower left corner

- Words: "us, they said."
- Camera: pull 1.03 -> 1.00 about [540, 720] (slow pull)
- Actors at the cut: lizard = `rock_close_public`; dot = `corner_asleep`
- **f962** (i49 'said.' f960 +2) [swap] PRIVATE face latched; the tongue slides out toward the log (3 drawings on twos: out, fork wide, slow flick)  -> set lizard=`private_tongue_out`
- **f1000** (i49 'said.' f960 +40) [swap] Dot opens one eye (6 f slow blink) and in that frame he is PUBLIC again, tongue gone (1 f latch: the joke is the snap)  -> set dot=`one_eye_open`, lizard=`public_snap`
- Notes: Tongue on twos; the snap is a 1 f latch; Dot's blink 6 f; hold 20 f after.


### Shot 11  f1033-1141 (1.82 s)  LOG_HIGH: high over the roost log at grey-blue dawn, the row of waking hens seen from above at an angle; one gap in the row

- Words: "By morning, one chicken was"
- Camera: push 1.00 -> 1.04 about [500, 760] (slow push to the gap)
- Actors at the cut: dot = `wake_34F_high`; flock = `log_row_wake_gap`
- **f1092** (i52 'one' f1090 +2) [swap] Dot turns her head to the empty place beside her (latched; eyes lead 3 f)  -> set dot=`turn_to_gap`
- Notes: Quiet: eased 12 f, no overshoot.


### Shot 12  f1142-1238 (1.62 s)  R_CAM, the rock's back (river side), LOW and LOCKED in its visits: the lens just above the river's edge behind THE ROCK; the rock big in the lower middle (y 700-1230), the hollow at its foot on OUR side with the feather pile front-left above y 1230; the lizard on top in three-quarter back view with his head turned to PROFILE toward the flock (his eye and mouth line always read); behind him, the roost log with the flock in a row facing the rock and the lens; the chicken house on stilts and the forest edge at the top; dawn: ONE white feather in the hollow on our side

- Words: "missing."
- Camera: locked 1.00 -> 1.00 about [540, 960] (LOCKED (R_CAM))
- Actors at the cut: lizard = `rock_bask_eyes_shut`; flock = `log_row_facing_gap`; rock = `back_pile1`
- **f1166** (i55 'missing.' f1142 +24) [move] the feather rocks once in the breeze and settles (a drawn rock, 20 f, no pop)
- Notes: Locked; the feather's rock is the only move besides breathing and ripples. Hold through the 1.1 s beat.


### Shot 13  f1239-1327 (1.48 s)  R_CAM, the rock's back (river side), LOW and LOCKED in its visits: the lens just above the river's edge behind THE ROCK; the rock big in the lower middle (y 700-1230), the hollow at its foot on OUR side with the feather pile front-left above y 1230; the lizard on top in three-quarter back view with his head turned to PROFILE toward the flock (his eye and mouth line always read); behind him, the roost log with the flock in a row facing the rock and the lens; the chicken house on stilts and the forest edge at the top; night, the moon low BEHIND the rock: the lizard a rim-lit silhouette

- Words: "Every night, the lizard"
- Camera: locked 1.00 -> 1.00 about [540, 960] (LOCKED (R_CAM))
- Actors at the cut: lizard = `rock_sit_private`; flock = `log_row_asleep`; rock = `back_pile1`
- **f1303** (i59 'lizard' f1303 +0) [swap] he lowers his head off the far side of the rock toward the log (one latched drawing, slow, level, no overshoot)  -> set lizard=`rock_lower_far`
- Notes: Quiet: one slow latched swap, no overshoot.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 14  f1328-1390 (1.05 s)  LOG_END: low at the end of the roost log at night, a speckled hen asleep big in the foreground; the lizard's long dark snout entering from the dark at the frame's right edge behind her

- Words: "took one,"
- Camera: locked 1.00 -> 1.00 about [540, 900] (LOCKED (a held breath))
- Actors at the cut: hen = `speckled_asleep`; snout = `snout_profile_edge`
- **f1345** (i60 'took' f1328 +17) [swap] the hen and the snout are gone (latched cut-in to the empty drawing); one speckled feather turns down through the air on a drawn path  -> set hen=`gone`, snout=`gone`
- Notes: Quiet: one latched swap; the feather falls on a drawn path (frame by frame).
- Quiet: yes (no bounce, no pop, no gag)

### Shot 15  f1391-1492 (1.70 s)  FROG_EDGE: low at the river's edge at dawn: the flock (visibly fewer) gathered at the water's edge; on 'blamed' every head swings to glare at a small frog on a lily pad; behind them, on the rock, the lizard basks

- Words: "and no one blamed him."
- Camera: push 1.00 -> 1.03 about [540, 900] (slow push)
- Actors at the cut: flock = `edge_search_150`; frog = `pad_sit`; lizard = `rock_bask_eyes_shut_far`
- **f1416** (i65 'blamed' f1418 -2) [swap] every head swings to glare at the frog in ONE frame (latched); the frog's eyes go round  -> set flock=`glare_frog`, frog=`eyes_round`
- **f1445** (i66 'him.' f1439 +6) [swap] the frog sinks straight down, slowly, eyes last (24 f on a drawn path); the lizard behind gives one lazy tail sweep  -> set frog=`sink`, lizard=`bask_tail_sweep`
- Notes: Comic: the glare a 1 f latch; the frog holds 20 f still, then sinks 24 f; nothing after 1469.


### Shot 16  f1493-1578 (1.43 s)  DOT_TURN: eye level, Dot chest-up (for a bird) in the near foreground on the bare earth by the chicken house, the thinned flock behind; on 'asking' she turns her head toward the rock

- Words: "Whenever the chickens started asking"
- Camera: pull 1.03 -> 1.00 about [520, 760] (slow pull)
- Actors at the cut: dot = `stand_34FR`; flock = `yard_120_gaps`
- **f1555** (i71 'asking' f1557 -2) [swap] Dot turns her head toward the rock (eyes lead 3 f, latched)  -> set dot=`turn_to_rock`
- Notes: Eyes lead the head by 3 f; one latched turn.


### Shot 17  f1579-1672 (1.57 s)  FLOCK_HIGH: high over the yard looking down at the thinned flock, several heads turning to look at the rock at the top edge, where the lizard's head is just in frame

- Words: "where their friends had gone,"
- Camera: push 1.00 -> 1.04 about [540, 600] (slow push toward the rock)
- Actors at the cut: flock = `yard_120_gaps_high`; dot = `high_turned`; lizard = `edge_head_eyes_shut`
- **f1605** (i74 'friends' f1603 +2) [swap] two more hens turn their faces up to the rock; the lizard's eye opens a little (latched)  -> set flock=`yard_turning`, lizard=`eye_open_slit`
- Notes: Quiet eases 10-12 f; one latched swap.


### Shot 18  f1673-1775 (1.72 s)  SPLASH_OTS: low over the shoulders of four hens in the foreground (cheeks, eyes, combs in three-quarter) toward the river, where a splash bursts in the reeds; on 'river' every head whips to the water

- Words: "the lizard came back from the river with"
- Camera: push 1.00 -> 1.04 about [540, 600] (slow push to the splash)
- Actors at the cut: flock = `ots_four_to_rock`; splash = `reeds_burst`
- **f1745** (i83 'river' f1745 +0) [swap] every head whips to the river (1 f latch), Dot's included  -> set flock=`whip_to_river`
- Notes: One 1 f latched whip; the splash rises on drawn frames.


### Shot 19  f1776-1870 (1.58 s)  RESCUE_LOW (the lens of 2): THE RESCUE POSE again, pixel-identical, in WARM DAWN PINK light, with a soaked half-sized Rusty in his jaws; the crowd behind him smaller

- Words: "another wet chicken."
- Camera: pull 1.04 -> 1.00 about [540, 900] (as 2)
- Actors at the cut: lizard = `rescue_pose`; rusty = `hang_wet_furious`; crowd = `cheer_120`
- no beat: the picture is complete at the cut
- Notes: Comic: identical walk cycle on threes; the cut is the joke.


### Shot 20  f1871-1950 (1.33 s)  RESCUE_LOW again: the same drawing in ORANGE DUSK light, a soaked black hen in his jaws; the crowd behind smaller still

- Words: "Another rescue."
- Camera: push 1.00 -> 1.03 about [540, 900] (slow push (alternating with 19))
- Actors at the cut: lizard = `rescue_pose`; blackhen = `hang_wet_dazed`; crowd = `cheer_80`
- no beat: the picture is complete at the cut
- Notes: As 19.


### Shot 21  f1951-2075 (2.08 s)  RESCUE_LOW again: the same drawing in BLUE MOONLIGHT, a soaked speckled hen in his jaws; behind him only a handful of hens; on 'trust' four of them rush under his belly to hoist him and barely lift him

- Words: "Another reason to trust him."
- Camera: pull 1.03 -> 1.00 about [540, 900] (slow pull)
- Actors at the cut: lizard = `rescue_pose`; speckled = `hang_wet`; crowd = `cheer_25`
- **f2008** (i93 'trust' f2005 +3) [swap] four hens rush under his belly and hoist: he barely leaves the ground (latched, then a 2-drawing wobble on twos)  -> set crowd=`hoist_four_wobble`
- Notes: Comic: the hoist a latched swap with a 2-drawing wobble; nothing new after 2052.


### Shot 22  f2076-2174 (1.65 s)  R_CAM, the rock's back (river side), LOW and LOCKED in its visits: the lens just above the river's edge behind THE ROCK; the rock big in the lower middle (y 700-1230), the hollow at its foot on OUR side with the feather pile front-left above y 1230; the lizard on top in three-quarter back view with his head turned to PROFILE toward the flock (his eye and mouth line always read); behind him, the roost log with the flock in a row facing the rock and the lens; the chicken house on stilts and the forest edge at the top; the montage, LOCKED: each 'night' a latched new night (the moon moved, the row thinner, the pile taller in a new colour)

- Words: "He did this, night after"
- Camera: locked 1.00 -> 1.00 about [540, 960] (LOCKED (R_CAM) - the time-lapse)
- Actors at the cut: lizard = `rock_sit_public`; flock = `log_row_handful`; rock = `back_pile6`; night = `n1`
- **f2133** (i98 'night' f2133 +0) [swap] a new night in one frame (latched): moon moved, the row one thinner, the pile + DOT'S BARRED feather  -> set night=`n2`, rock=`back_pile7`, flock=`log_row_12`
- Notes: Locked; each night a latched swap of the whole frame (no dissolve); the moon never darker than 45 % of day (crow lesson).
- Quiet: yes (no bounce, no pop, no gag)

### Shot 23  f2175-2265 (1.52 s)  R_CAM, the rock's back (river side), LOW and LOCKED in its visits: the lens just above the river's edge behind THE ROCK; the rock big in the lower middle (y 700-1230), the hollow at its foot on OUR side with the feather pile front-left above y 1230; the lizard on top in three-quarter back view with his head turned to PROFILE toward the flock (his eye and mouth line always read); behind him, the roost log with the flock in a row facing the rock and the lens; the chicken house on stilts and the forest edge at the top; the montage continues: on 'until' the row is down to four and the pile is a heap

- Words: "night, until only"
- Camera: locked 1.00 -> 1.00 about [540, 960] (LOCKED (R_CAM))
- Actors at the cut: lizard = `rock_sit_public`; flock = `log_row_4`; rock = `back_pile9`; night = `n3`
- **f2232** (i101 'until' f2232 +0) [swap] one more night (latched): two left on the log, Goldie at the end; the pile + RUSTY'S RED-BROWN feather on top  -> set night=`n4`, rock=`back_pile11`, flock=`log_row_2`
- Notes: As 22.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 24  f2266-2398 (2.22 s)  LAST_LOG: low along the empty roost log at night, Goldie alone and big at the near end, the long empty log running away into the dark, the rock and the lizard small in the moonlight at its far end

- Words: "one chicken was left."
- Camera: push 1.00 -> 1.04 about [400, 760] (slow push toward her)
- Actors at the cut: goldie = `roost_alone_34FR`; lizard = `rock_sit_public_far`
- **f2328** (i106 'left.' f2328 +0) [swap] Goldie turns her head to look along the empty log (eyes first, eased 12 f, latched)  -> set goldie=`turn_along_log`
- Notes: Quiet: eased 12 f, no overshoot.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 25  f2399-2530 (2.20 s)  GOLDIE_LOW: a low close of Goldie on the log at night, the moon behind her; on 'looked up' she raises her head toward the rock above the frame

- Words: "The last chicken looked up and asked,"
- Camera: pull 1.03 -> 1.00 about [520, 720] (slow pull)
- Actors at the cut: goldie = `roost_34FL_low`
- **f2440** (i110 'looked' f2439 +1) [swap] she raises her head to the rock (eyes lead 3 f, latched, eased 12 f)  -> set goldie=`look_up_rock`
- Notes: Quiet: eased 12 f, no overshoot.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 26  f2531-2597 (1.12 s)  GOLDIE_OTS: over Goldie's shoulder (her cheek, eye and ruff in three-quarter, lower left) up at the lizard on the rock in moonlight

- Words: "do you know where my friends"
- Camera: push 1.00 -> 1.03 about [540, 700] (slow push)
- Actors at the cut: goldie = `ots_ask`; lizard = `rock_look_down_public`
- no beat: the picture is complete at the cut
- Notes: Quiet: Goldie's beak opens slightly with the words, no gesture.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 27  f2598-2692 (1.58 s)  GOLDIE_CLOSE: a close front three-quarter of Goldie waiting for the answer in the silence; on the beat she tilts her head a little, still looking up

- Words: "went?"
- Camera: locked 1.00 -> 1.00 about [540, 760] (LOCKED (the silence))
- Actors at the cut: goldie = `close_34FR_up`
- **f2640** (i120 'went?' f2598 +42) [swap] she tilts her head a little, still looking up (eased 12 f, latched)  -> set goldie=`tilt_wait`
- Notes: Quiet: one eased tilt; breathing; no blink until the tilt.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 28  f2693-2797 (1.75 s)  ROCK_CLOSE (the lens of 10, a different night): close on the lizard on the rock; on 'didn't' the PUBLIC face is simply gone: the PRIVATE face, lids at half, catchlight out, still

- Words: "The lizard didn't answer."
- Camera: push 1.00 -> 1.03 about [520, 660] (very slow push)
- Actors at the cut: lizard = `rock_close_public`
- **f2722** (i123 'didn't' f2716 +6) [swap] PRIVATE face latched: lids to half-slits, catchlight out (no overshoot)  -> set lizard=`private_still`
- Notes: Quiet: one latched swap; then nothing moves except breathing (2 px); the darkness is the stillness.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 29  f2798-2860 (1.05 s)  KILL_LOW: low on the moonlit rock top, side-on three-quarter: the lizard looming over Goldie, jaws open; on 'ate' the strike drawing: his jaws clamped on her, a burst of golden feathers, flat cartoon blood spattered on the grey rock

- Words: "He ate the last"
- Camera: locked 1.00 -> 1.00 about [540, 860] (LOCKED: the strike is the movement)
- Actors at the cut: lizard = `loom_jaws_open`; goldie = `rock_look_up`; burst = `none`
- **f2814** (i126 'ate' f2815 -1) [swap] THE STRIKE: wind-up already in place at the cut, 4 f anticipation drawing (jaws widest, head back) at 2810, the strike drawing latched at 2814 (2 f before the vowel): jaws clamped on her, golden feather burst, flat red blood spatter on the rock; one 1 f bump (8 px) on impact, no shake  -> set lizard=`strike_clamp`, goldie=`in_jaws`, burst=`feathers_blood`
- Notes: The biggest beat of the video: wind-up held at the cut, anticipation 4 f, strike latched 2 f before the vowel (2816), feathers on drawn paths outward, blood splashes appear in the strike frame; hold to the cut.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 30  f2861-2942 (1.37 s)  PILE_CLOSE: a close top-down insert of the feather pile in the hollow on the river side of the rock; her golden feather drifts down and lands on top; the lizard's chin and brown garland at the top edge

- Words: "chicken."
- Camera: pull 1.03 -> 1.00 about [540, 1000] (very slow pull)
- Actors at the cut: rock = `back_pile12_close`; feather = `golden_fall`; lizard = `chin_edge`
- **f2891** (i129 'chicken.' f2861 +30) [move] the golden feather lands on top of the pile and settles (a drawn path, 30 f, no pop)  -> set rock=`back_pile13`
- Notes: Quiet: the feather falls on a frame-by-frame path; hold through the lead's 0.95 s beat.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 31  f2943-3025 (1.38 s)  FERN_LOW: ground level in the ferns at the forest edge, the lizard crawling toward the lens in his PRIVATE gait, belly low, the dead daisy chain round his neck brushing the fronds

- Words: "Then he crawled off through"
- Camera: pull 1.04 -> 1.00 about [540, 800] (slow pull back as he comes)
- Actors at the cut: lizard = `crawl_stride_a`
- **f2980** (i132 'crawled' f2978 +2) [swap] the next stride (latched gait drawing); a fern bends over the dead garland  -> set lizard=`crawl_stride_b`
- Notes: Cold: gait drawings on threes, no overshoot.


### Shot 32  f3026-3099 (1.23 s)  ROOTS_HIGH: high over a fig tree's roots, the lizard's whole body crossing the frame in a diagonal through a shaft of cold light, tail last

- Words: "the forest and"
- Camera: push 1.00 -> 1.03 about [600, 700] (slow push)
- Actors at the cut: lizard = `crawl_top`
- no beat: the picture is complete at the cut
- Notes: Tail swing on threes; no beat.


### Shot 33  f3100-3174 (1.25 s)  NEW_ARRIVE: a new river bend in cool morning light, eye level from the bank: the NEW ROCK with the lizard settled on it in his PUBLIC pose (the rock-sit drawing of 8), a new flock pecking on the bank; on 'next' one new hen looks up at him and fluffs, admiring

- Words: "waited for the next"
- Camera: pull 1.03 -> 1.00 about [540, 800] (slow pull)
- Actors at the cut: lizard = `rock_sit_public_front`; newhen = `peck`; newflock = `peck_bank`
- **f3150** (i141 'next' f3152 -2) [swap] the new speckled grey hen looks up at him and fluffs her feathers, admiring (latched)  -> set newhen=`admire_fluff`
- Notes: Cold: one latched swap, no overshoot.


### Shot 34  f3175-3290 (1.93 s)  SCAN: a three-quarter close of the lizard on the new rock looking out over the river like a lifeguard; on 'drowning' his head turns slowly left across the water, holds, then slowly right; the admiring hen at the lower left looking up at him

- Words: "drowning chicken."
- Camera: locked 1.00 -> 1.00 about [540, 800] (LOCKED: the scan is the move)
- Actors at the cut: lizard = `scan_centre`; newhen = `ots_look_up`
- **f3191** (i142 'drowning' f3175 +16) [swap] the scan left (the first frame the 15 f window allows after the cut; the stressed vowel sits at the cut): head turns slowly across the water (4 drawings on threes), eyes first  -> set lizard=`scan_left`
- **f3225** (i143 'chicken.' f3199 +26) [swap] after a 20 f hold, the scan right (4 drawings on threes); hold into the breath before 'Psychologists'  -> set lizard=`scan_right`
- Notes: Cold: 4 drawings each way on threes, 20 f holds at each end, no overshoot.


### Shot 35  f3291-3421 (2.18 s)  WALL_TWO (MATCH CUT from 34): a dusk street seen from across the pavement: THE PROTECTOR sits on a low garden wall upper right (where the lizard sat on the rock), YOU stands lower left looking up at him (where the admiring hen was), the same eyeline as 34

- Words: "Psychologists have a name for this."
- Camera: push 1.00 -> 1.03 about [540, 760] (slow push)
- Actors at the cut: protector = `wall_sit_34FL`; you = `stand_look_up_34BR`
- **f3350** (i147 'name' f3352 -2) [light] the street lamp behind the wall comes on (light state latched, a warm pool eased 14 f)
- Notes: Sincere: eased 14 f, no overshoot; the lamp comes on as a light state (no flicker).
- Quiet: yes (no bounce, no pop, no gag)

### Shot 36  f3422-3541 (2.00 s)  WALL_SHADOW: the reverse, from the lamp's side: the lit house wall fills the top two-thirds; THE PROTECTOR and YOU in the middle band, waist-up; on the wall behind them his shadow is the lizard's silhouette, huge

- Words: "Betrayal blindness."
- Camera: pull 1.04 -> 1.00 about [540, 800] (slow pull back to show more of the shadow)
- Actors at the cut: protector = `wall_sit_34FR`; you = `stand_look_up_34FL`; shadow = `lizard_shadow_wall`
- **f3463** (i151 'blindness.' f3464 -1) [swap] YOU closes her eyes contentedly and leans her head on his arm (latched, eased 14 f, no overshoot)  -> set you=`lean_eyes_closed`
- Overlay `tag_freyd96` (source_tag 'Freyd, 1996'): in at f3422, slide from the left edge 10 f, eased
- Notes: Sincere: one eased lean (14 f), no overshoot; the shadow stays perfectly still.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 37  f3542-3609 (1.13 s)  STREET_WALK: across a wet night street, the pair walking along the far pavement under street lamps, YOU holding his sleeve with one ball hand

- Words: "When we depend on someone"
- Camera: push 1.00 -> 1.03 about [540, 760] (slow push)
- Actors at the cut: protector = `walk_34FL`; you = `walk_hold_sleeve_34FL`
- no beat: the picture is complete at the cut
- Overlay `tag_freyd13` (source_tag 'Freyd & Birrell, 2013'): in at f3542, slide from the left edge 10 f, eased
- Notes: A walk cycle on threes, small; no beat.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 38  f3610-3688 (1.32 s)  UMBRELLA: a medium two-shot from slightly above, rain falling; he holds an umbrella over her; on 'safe' she tucks closer under it, smiling up

- Words: "to keep us safe,"
- Camera: pull 1.03 -> 1.00 about [540, 760] (slow pull)
- Actors at the cut: protector = `umbrella_hold`; you = `under_umbrella`
- **f3638** (i160 'safe,' f3640 -2) [swap] she tucks closer under the umbrella, smiling up (latched, eased 14 f)  -> set you=`tuck_smile`
- Overlay `tag_freyd13` (source_tag 'Freyd & Birrell, 2013'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Sincere: one eased swap; rain on loops.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 39  f3689-3784 (1.60 s)  FACE_UMBRELLA: a medium-close of YOU under the umbrella, looking up and off frame at his face; behind her, on the lit wet wall, the lizard shadow's tail slides past on 'see'; she does not turn

- Words: "we often can't see that they're"
- Camera: push 1.00 -> 1.03 about [520, 680] (slow push)
- Actors at the cut: you = `umbrella_close_34FR`; shadow = `none`
- **f3734** (i164 'see' f3734 +0) [swap] the lizard shadow's tail slides across the wall behind her (latched shadow drawing, eased 14 f path)  -> set shadow=`tail_on_wall`
- Overlay `tag_freyd13` (source_tag 'Freyd & Birrell, 2013'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Sincere: the tail slides on an eased path, no pop.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 40  f3785-3876 (1.53 s)  STREET_SHADOW: high across the wet street: the pair under the umbrella in a lamp's pool; on the wet pavement their long shadows, and his is the lizard; on 'hurting' its head lowers over her shadow

- Words: "the one hurting us."
- Camera: push 1.00 -> 1.03 about [540, 900] (slow push)
- Actors at the cut: protector = `umbrella_high_view`; you = `umbrella_high_view`; shadow = `lizard_shadow_ground`
- **f3803** (i169 'hurting' f3805 -2) [swap] the lizard shadow's head lowers over her shadow (latched shadow drawing, eased 14 f, no jaws)  -> set shadow=`lizard_shadow_lower`
- Overlay `tag_freyd13` (source_tag 'Freyd & Birrell, 2013'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Sincere: one eased shadow swap; rain loops.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 41  f3877-3959 (1.38 s)  HOME: a front door and one lit curtained window at night, from across the street; YOU at the window, face at the glass looking up at someone beside her; on 'homes' a lamp inside comes on and the lizard's shadow lands on the curtain beside her

- Words: "It happens in homes,"
- Camera: push 1.00 -> 1.04 about [540, 760] (slow push)
- Actors at the cut: you = `window_34FL`; shadow = `none`
- **f3907** (i174 'homes,' f3909 -2) [light] the lamp inside comes on; the lizard's shadow lands on the curtain (latched light state + shadow drawing)  -> set shadow=`lizard_shadow_curtain`
- Overlay `tag_smith14` (source_tag 'Smith & Freyd, 2014'): in at f3909, slide from the left edge 10 f, eased
- Notes: Sincere: the lamp a latched light state, eased glow 14 f.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 42  f3960-4028 (1.15 s)  OFFICE: a frosted-glass office door from the corridor, a blank lanyard hanging on its handle; through the door's clear strip, YOU at a desk looking up; on the frosted glass the lizard's shadow

- Words: "in offices,"
- Camera: pull 1.03 -> 1.00 about [540, 760] (slow pull)
- Actors at the cut: you = `desk_look_up_34FR`; shadow = `lizard_shadow_frosted`
- no beat: the picture is complete at the cut
- Overlay `tag_smith14` (source_tag 'Smith & Freyd, 2014'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: No beat (1.05 s); a slow pull.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 43  f4029-4145 (1.95 s)  BUILDING: a plain columned building at dusk, no flag, no emblem, no words, from low across a square; small ball-head people on the steps looking up; on 'countries' the lights below come on and the lizard's shadow stretches up the columns

- Words: "even in whole countries."
- Camera: push 1.00 -> 1.03 about [540, 760] (slow push)
- Actors at the cut: crowd = `steps_look_up`; shadow = `none`
- **f4067** (i180 'countries.' f4068 -1) [light] floodlights below come on; the lizard's shadow stretches up the columns (latched light state + shadow drawing)  -> set shadow=`lizard_shadow_building`
- Notes: Sincere: the floodlights a latched light state with a 14 f glow.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 44  f4146-4249 (1.73 s)  STILL_LOW: low at the foot of the new rock at dusk, the lizard lying still on top, PUBLIC, a new fresh daisy chain round his neck; the new flock pecking close around the rock, unafraid; on 'fight' one slow blink

- Words: "They don't need to fight you."
- Camera: push 1.00 -> 1.03 about [560, 760] (very slow push)
- Actors at the cut: lizard = `rock_lie_public_34FR`; newflock = `peck_round_rock`
- **f4198** (i185 'fight' f4190 +8) [swap] one slow blink (lids closed 3 f, then open); nothing else moves  -> set lizard=`still_blink`
- Notes: Sincere: stillness; one blink; breathing.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 45  f4250-4355 (1.77 s)  ROOST_FOOT: high over the new rock at late dusk: the new flock settles to roost around its foot; on 'believe' one hen tucks in against his tail to sleep

- Words: "They only need you to believe they're"
- Camera: pull 1.03 -> 1.00 about [540, 800] (slow pull)
- Actors at the cut: lizard = `rock_lie_top_view`; newflock = `ring_roost`
- **f4312** (i192 'believe' f4314 -2) [swap] one hen tucks in against his tail to sleep (latched)  -> set newflock=`ring_roost_tuck`
- Notes: Sincere: eased 14 f, no overshoot.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 46  f4356-4440 (1.42 s)  MOON_GUARD: low under the new rock at night, the lizard sitting up chin high against the moon like a guardian, the flock asleep round his feet

- Words: "protecting you."
- Camera: push 1.00 -> 1.03 about [540, 700] (slow push)
- Actors at the cut: lizard = `rock_sit_public_low`; newflock = `asleep_heap`
- no beat: the picture is complete at the cut
- Notes: Sincere: stillness and breathing; a slow push.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 47  f4441-4545 (1.75 s)  NR_CAM, the NEW rock's back (river side), the same height and composition as R_CAM at the new bend: the new rock big in the lower middle, its hollow on our side, the lizard on top three-quarter back with his head in profile, the new flock and the new bamboo hen house behind; night: on 'safety' a feather drifts down into the NEW hollow, the first of a new pile

- Words: "Then they take your safety,"
- Camera: locked 1.00 -> 1.00 about [540, 960] (LOCKED (NR_CAM))
- Actors at the cut: lizard = `rock_sit_public`; newflock = `behind_asleep`; newrock = `back_newpile0`
- **f4506** (i200 'safety,' f4497 +9) [move] a red-brown feather drifts down into the new hollow and settles (drawn path, 20 f)  -> set newrock=`back_newpile1`
- Overlay `tag_stark07` (source_tag 'Stark, 2007'): in at f4441, slide from the left edge 10 f, eased
- Notes: Sincere: the feather on a drawn path; locked.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 48  f4546-4603 (0.97 s)  GATE: eye level at the new bamboo hen house: its woven gate ajar, a hen's face looking out through a gap; on 'freedom' the gate swings shut on its own and the latch drops

- Words: "your freedom,"
- Camera: push 1.00 -> 1.03 about [540, 760] (slow push)
- Actors at the cut: gate = `ajar`; newhen = `gate_peek`
- **f4564** (i202 'freedom,' f4553 +11) [swap] the gate swings shut on its own and the latch drops (2 latched drawings: swinging, shut)  -> set gate=`shut`
- Overlay `tag_stark07` (source_tag 'Stark, 2007'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Sincere: two latched gate drawings, no bounce.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 49  f4604-4698 (1.58 s)  REFLECT: low at the river's edge at night: a hen drinking, her reflection in the still water below her; on 'self-worth' ripples break the reflection and it is gone while she still drinks

- Words: "your self-worth, and"
- Camera: pull 1.03 -> 1.00 about [540, 900] (slow pull)
- Actors at the cut: newhen2 = `drink_profile`; reflection = `clear`
- **f4633** (i204 'self-worth,' f4610 +23) [swap] ripples break the reflection, then the water holds no hen (2 latched drawings 6 f apart)  -> set reflection=`gone`
- Overlay `tag_stark07` (source_tag 'Stark, 2007'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Sincere: two latched water states; the drinking on loops.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 50  f4699-4793 (1.58 s)  NR_CAM, the NEW rock's back (river side), the same height and composition as R_CAM at the new bend: the new rock big in the lower middle, its hollow on our side, the lizard on top three-quarter back with his head in profile, the new flock and the new bamboo hen house behind; blue hour: the new flock on its log all facing the river (and the lens), nobody looking at the rock

- Words: "nobody looks at them."
- Camera: locked 1.00 -> 1.00 about [540, 960] (LOCKED (NR_CAM))
- Actors at the cut: lizard = `rock_sit_public_eyes_half`; newflock = `log_facing_river`; newrock = `back_newpile2`
- **f4730** (i207 'looks' f4728 +2) [swap] his eye opens and slides across the flock (eyes only, latched, eased 10 f)  -> set lizard=`eye_slide_flock`
- Notes: Sincere: one eye move.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 51  f4794-4846 (0.88 s)  REEDS_RUN: low at the reeds: a splash (a fish jumping) startles the speckled grey hen; on 'run' she runs toward the rock off frame right

- Words: "We even run to"
- Camera: push 1.00 -> 1.03 about [540, 800] (slow push)
- Actors at the cut: newhen = `startle`; splash = `fish_jump`
- **f4812** (i212 'run' f4814 -2) [swap] she runs toward the rock (latched run drawing)  -> set newhen=`run_right`
- Notes: Sincere: one latched run drawing; the fish on a drawn path.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 52  f4847-4934 (1.47 s)  CHIN_TUCK: close at the foot of the new rock: the hen tucked in under the lizard's chin; on 'help' he lifts his head over her kindly, the rescue pose's chin-up on land

- Words: "them for help."
- Camera: pull 1.03 -> 1.00 about [540, 760] (slow pull)
- Actors at the cut: lizard = `rock_foot_close_public`; newhen = `tucked_under_chin`
- **f4865** (i216 'help.' f4867 -2) [swap] he lifts his head over her, chin up (latched, eased 14 f, no overshoot)  -> set lizard=`chin_up_over_hen`
- Notes: Sincere: one eased swap.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 53  f4935-5046 (1.87 s)  NR_CAM_WIDE: the payoff composition, low from the river side: the new flock in the foreground on the sand facing the river and the lens, their backs to the rock; behind them the new rock with the lizard on top and the new pile in its hollow

- Words: "The chickens never looked at who was"
- Camera: push 1.00 -> 1.03 about [540, 760] (slow push toward the rock)
- Actors at the cut: lizard = `rock_sit_public_front`; newflock = `front_facing_river`
- **f4994** (i220 'looked' f4994 +0) [swap] he raises his head on the rock, chin high (latched, eased 12 f)  -> set lizard=`rock_sit_public_chin_high`
- Notes: Sincere: one eased swap; a slow push.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 54  f5047-5166 (2.00 s)  NR_CAM_PUSH: the same payoff lens pushing in over the hens' heads toward the rock and the lizard; the pile in the hollow catches the first cold light on 'rock'

- Words: "sitting on the rock."
- Camera: push 1.00 -> 1.10 about [540, 700] (the payoff push, eased, about 5 % a second, then settled 30 f before the cut)
- Actors at the cut: lizard = `rock_sit_public_look_down`; newflock = `heads_bottom_edge`; newrock = `front_newpile3`
- **f5079** (i227 'rock.' f5081 -2) [light] the first cold light catches the pile's feather edges (light state, eased 14 f)
- Notes: Sincere: the push eased in and out, still 30 f before the cut; the glint eased 14 f.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 55  f5167-5254 (1.47 s)  LENS_TURN: a close three-quarter of the lizard on the new rock looking at the flock off frame left; on 'you' his eyes slide to the lens, on 'will' his head has turned and he looks straight at us, the public smile not quite forming; held to the card

- Words: "Now you will."
- Camera: locked 1.00 -> 1.00 about [540, 760] (LOCKED for the look (deadpan stare rule))
- Actors at the cut: lizard = `close_34FL_look_flock`
- **f5183** (i229 'you' f5183 +0) [swap] his eyes slide to the lens (latched, eased 8 f), the head still  -> set lizard=`eyes_to_lens`
- **f5199** (i230 'will.' f5201 -2) [swap] the head turn to the lens lands (new drawings at each yaw, 2 f apart, ease out); hold perfectly still to the card  -> set lizard=`look_at_lens`
- Notes: The eyes lead by 3+ f; turn drawings 2 f apart; then 14-24 f of total stillness and hold to 5255.
- Quiet: yes (no bounce, no pop, no gag)

### End card  f5255-5440

Card whole on its first frame (5255); nothing but the ring glint loop. No caption from 5255 (the CTA phrases hidden).

## Counts

- Cuts 55, beats 52, timed changes 107 (1.18 a second, at most 3 in one second).

<!-- CHOREOGRAPHER SECTION (written by work/choreo/make_beats_full.py; everything below is regenerated) -->

# Choreographer: how everything moves (for Artists A, B, C), 2026-12-13

From `work/choreo/make_beats_full.py` (+ `check_full.py`), which writes `beats_full.json` (read by `build/timeline.py` through `LIZARD_BEATS` or the default next to shotlist_full.json), `work/choreo/selfcheck_full.json` and `work/choreo/swaps_full.txt`. 5441 frames, end card from 5255. Global frames at 60 fps. The Director's notes above stay as the brief; where this section differs, this section is what `beats_full.json` does.

## How to read the beats (every shot)

- **drawing / drawing_b / blend: HARD LATCHES.** blend is 0 on the frame before a change and 1 (or 1.04-1.06) on the landing frame: drawing B is on screen from that frame and on every frame after it. blend is NEVER between 0 and 1 (checked on every frame: no dissolve, no ghost). blend above 1 is the settle: draw B with its pose a few % past rest (or 1-3 px further along the move), easing back to 1 over 6-8 f. Never above 1 in the quiet zones (2076-2265, 2399-2860, 3291-5254) or the cold shots (7-8, 11-14, 24, 30-34). Use `shotutil.latched`.
- **Layer channels** (`eye.slide`, `garland.drop`, `garland.swing`, `feather.rock`, `feather.fall`, `tail.x`, `pupil`, `lids`, `membrane`, `tongue`, `sink`, `burst`, `burst.t`, `fall`, `sway`, `drops`, `run`, `jump`, `walk`, `adv`, `cross`, `fern`, `enter`) are 0-1 (eased or keyed every frame): move that LAYER of the drawing along its drawn path or about its joint. Never an in-between limb, never a cross-fade. `tongue` is stepped: 0 in, 1 out, 2 fork spread. `membrane` 0-1 is the lizard's slow nictitating-membrane blink (the only blink he has).
- **`marks`** in each shot of beats_full.json lists its exact landing frames (frame, actor, target or channel, word, S = the hand-read stressed vowel, editor_vowel). Code against those numbers; overrides go in your shot file, never in beats_full.json.
- **Gags land 1 f before the earlier of the two vowel readings** (0-3 f before both): see the gag table at the end.
- **dx, dy** are screen px (breath 2-3 px on 120-150 f). `lift` (21) and `wobble` (21) are px too. No size keys on any actor. `blink` True = shut (3 f), hens and people only, never on shocked, eyes-shut or asleep faces. `mouth` (open / mid / shut, from the voice) only for Goldie in 26-27.
- **Light** (`st['light']`): `lamp` (35, 41), `flood` (43), `glint` (54) are stepped 0/1 states latched on the beat frame; `<name>_glow` eases 0 -> 1 over 14 f after it and holds.
- **Camera** through `scenelib.camera(c, st)`: every shot drifts so the picture moves >= 0.5 px a frame (scale never under 1.0). R_CAM (8, 12, 13, 22, 23) and NR_CAM (47, 50) open at 1.0 every visit and creep in; the Director's 'locked' shots creep too. 54 is the payoff push (+0.08 in_out, settled 30 f before the cut, over a linear creep). **No shake anywhere, no bump on the strike.**

## Batch A - Artist A: shots 1, 2, 3, 8, 10, 12, 13, 19, 20, 21, 28, 29, 30, 53, 54, 55

### Shot 1   frames 0-114   "A lizard pulled a drowning chicken"   camera push the hook's faster push 1.0 -> 1.09989 about [560, 820] (5.26 %/s)

| actor | drawing | what |
|---|---|---|
| lizard | `surface_jaws_34FL` | head and neck breaking the surface, Goldie in his jaws |
| lizard | `heave_up_34FL` | the heave: head and neck 220 px higher, Goldie clear of the water |
| goldie | `hang_flap_wet` | hanging, panic, wings flapping; `wing` > 0 = wings up, < 0 = down (on twos) |
| goldie | `hang_relief_wet` | hanging clear of the water, relieved, dripping |
| splash | `ring` | the ring of splash drawings; `ring` saw 0-1 = one spread |

| frame | who | what |
|---|---|---|
| 41 | lizard + goldie | 'PULLED' (S 42): wind-up 34-40 (dy +4 out_cubic), heave_up_34FL + hang_relief_wet latched 41 (1.06 -> 1 by 49); wings flap on twos until 40; no blinks (panic, then a hook) |

**Swap frames (B first on screen):** 41 goldie: hang_flap_wet -> hang_relief_wet [blend 1.06 -> 1 by 49]; 41 lizard: surface_jaws_34FL -> heave_up_34FL [blend 1.06 -> 1 by 49]

**Reads:** lizard surface_jaws_34FL -> heave_up_34FL (latched), dy, sheets saw; goldie hang_flap_wet reads wing (sign = up/down) -> hang_relief_wet reads swing; splash ring saw; bg water, hyacinth

### Shot 2   frames 115-260   "out of the river while hundreds of chickens"   camera pull 1.12878 -> 1.0 about [540, 900] (5.33 %/s)

| actor | drawing | what |
|---|---|---|
| crowd | `pecking_200` | the bank of 200 pecking; `peck` saw = heads bob down and up |
| crowd | `awed_turned` | every head up and turned to him, beaks open, Pearl's wings half open (no blink) |
| lizard | `rescue_pose` | THE RESCUE POSE (frozen drawing; the copy in 19-21) |
| goldie | `hang_relief_wet` | hanging relieved |

| frame | who | what |
|---|---|---|
| 202 | crowd | G1 'HUN-dreds' (S 203; the h runs 190-202, the word starts 191): awed_turned latched 202 (1.04 -> 1 by 208); the crowd pecks until 201; the rescue pose's step bob, sheets and the hen's swing run from the cut (identical in 19-21); Goldie blink 145 |

**Swap frames (B first on screen):** 202 crowd: pecking_200 -> awed_turned [blend 1.04 -> 1 by 208]

**Reads:** lizard rescue_pose reads dy (step bob), sheets saw; goldie hang_relief_wet reads swing, blink; crowd pecking_200 reads peck saw -> awed_turned (latched), dy; bg water

### Shot 3   frames 261-328   "watched."   camera push 1.0 -> 1.05775 about [520, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| lizard | `profile_eye_side` | profile close; `eye.slide` 0 = the eye forward along the walk, 1 = slid sideways to the crowd (the drawn position) |
| lizard | `profile_curl` | the mouth corner round the hen curled up a few px, the eye narrowed |
| goldie | `hang_feet_edge` | her dangling feet and tail at the right edge |
| crowd | `front_row_soft` | the front row, soft, adoring |

| frame | who | what |
|---|---|---|
| 261 | lizard | G1 the eye slide: `eye.slide` 0 -> 1 out_cubic 261-266 (from the cut, the lead's 261; 'WATCHED' S 267); profile_curl latched 294 (1.04 -> 1 by 300); breath 2 px; no blinks |

**Swap frames (B first on screen):** 294 lizard: profile_eye_side -> profile_curl [blend 1.04 -> 1 by 300]

**Reads:** lizard profile_eye_side reads eye.slide 0-1 (the pupil slides from forward to sideways), drips saw -> profile_curl (latched), dy; goldie hang_feet_edge swing; crowd dy

### Shot 8   frames 736-867   "sitting on a rock beside them."   camera push R_CAM opens at 1.0 every visit and creeps in 1.0 -> 1.11669 about [540, 960] (5.34 %/s)

| actor | drawing | what |
|---|---|---|
| lizard | `rock_climb_top` | climbing onto the top |
| lizard | `rock_sit_public` | settled flat on the rock, belly down, chin up, PUBLIC |
| flock | `log_row_facing` | the row on the log facing the rock |
| rock | `back_pile0` | the hollow empty and clean |

| frame | who | what |
|---|---|---|
| 779 | lizard | COLD. 'ROCK' (S 782, Editor 779): rock_sit_public latched 779; tongue flick 809-815; the first membrane sweep (menace) 835-852 |

**Swap frames (B first on screen):** 779 lizard: rock_climb_top -> rock_sit_public

**Reads:** lizard rock_climb_top -> rock_sit_public (latched), dy, tongue (0 in, 1 out, 2 fork), membrane 0-1; flock dy; rock back_pile0; bg water, reeds

### Shot 10   frames 920-1032   "us, they said."   camera pull 1.09524 -> 1.0 about [540, 720] (5.1 %/s)

| actor | drawing | what |
|---|---|---|
| lizard | `rock_close_public` | PUBLIC face, garland on |
| lizard | `private_tongue_out` | PRIVATE face: head level, lids to slits, the long tongue out toward the log |
| lizard | `private_tongue_fork` **ADD** | ADD: the same, the fork spread wide |
| lizard | `private_tongue_flick` **ADD** | ADD: the same, the tongue tip flicked up (slow flick) |
| lizard | `public_snap` | PUBLIC again: eyes round and kind, the tongue gone |
| dot | `corner_asleep` | asleep in the lower left corner (no blink) |
| dot | `one_eye_open` | one eye half open |

| frame | who | what |
|---|---|---|
| 968 | lizard + dot | G3 'SAID' (S 969; the lead's 'about 962' is the s): private_tongue_out 968, fork 970, flick 972, fork 980, flick 986, fork 992; 1000: public_snap + Dot one_eye_open on ONE frame (no settle); Dot shuts it 1008. No lizard blinks; Dot asleep: no blink |

**Swap frames (B first on screen):** 968 lizard: rock_close_public -> private_tongue_out (stage); 970 lizard: private_tongue_out -> private_tongue_fork (stage); 972 lizard: private_tongue_fork -> private_tongue_flick (stage); 980 lizard: private_tongue_flick -> private_tongue_fork (stage); 986 lizard: private_tongue_fork -> private_tongue_flick (stage); 992 lizard: private_tongue_flick -> private_tongue_fork; 1000 dot: corner_asleep -> one_eye_open; 1000 lizard: private_tongue_fork -> public_snap; 1008 dot: one_eye_open -> corner_asleep (reaction)

**Reads:** lizard rock_close_public -> private_tongue_out -> ADD private_tongue_fork -> ADD private_tongue_flick (latched, alternating) -> public_snap, dy; dot corner_asleep -> one_eye_open -> corner_asleep, dy; bg stars

### Shot 12   frames 1142-1238   "missing."   camera push R_CAM creeps in from 1.0 1.0 -> 1.08552 about [540, 960] (5.34 %/s)

| actor | drawing | what |
|---|---|---|
| rock | `back_pile1` | ONE white feather in the hollow; `feather.rock` -1..1 = the feather's rock in the breeze |
| lizard | `rock_bask_eyes_shut` | basking, eyes shut, belly 1 |
| flock | `log_row_facing_gap` | the row with a gap |

| frame | who | what |
|---|---|---|
| 1166 | rock + lizard | COLD. 'MISS-ing' S 1145 is on the cut: the picture is complete there. `feather.rock` 0 -> 1 1158-1166, -0.4 1173, 0 1180; tongue flick 1200 (eyes shut); hold through the beat |

**Swap frames (B first on screen):** none

**Reads:** rock back_pile1 reads feather.rock (-1..1, the one feather's rock about its quill); lizard rock_bask_eyes_shut dy, tongue; flock dy; bg water, reeds

### Shot 13   frames 1239-1327   "Every night, the lizard"   camera push R_CAM creeps in from 1.0 1.0 -> 1.07839 about [540, 960] (5.34 %/s)

| actor | drawing | what |
|---|---|---|
| lizard | `rock_sit_private` | rim-lit silhouette, PRIVATE |
| lizard | `rock_lower_far` | head lowered off the far side toward the log |
| flock | `log_row_asleep` | the row asleep, heads tucked (no blink) |
| rock | `back_pile1` | one feather |

| frame | who | what |
|---|---|---|
| 1303 | lizard | COLD. 'LI-zard' (S 1304 hedge): rock_lower_far latched 1303; tongue flick 1262; the lowered head holds still (no breath) to the cut |

**Swap frames (B first on screen):** 1303 lizard: rock_sit_private -> rock_lower_far

**Reads:** lizard rock_sit_private reads tongue -> rock_lower_far (latched), dy; flock dy; rock back_pile1; bg water, reeds

### Shot 19   frames 1776-1870   "another wet chicken."   camera pull 1.08349 -> 1.0 about [540, 900] (5.33 %/s)

| actor | drawing | what |
|---|---|---|
| crowd | `watch_120` **ADD** | ADD: the crowd of 120 on the bank, every head up and turned to him, beaks shut, wings folded (the opening picture) |
| crowd | `cheer_120` | the crowd of 120 cheering: wings up, beaks open |
| rusty | `hang_wet_furious` | soaked, half-sized, furious; `drip` saw |
| lizard | `rescue_pose` | THE RESCUE POSE, pixel-identical to 2 |

| frame | who | what |
|---|---|---|
| 1780 | crowd | G5 copy 1 (dawn). 'a-NOTH-er' (S 1781, Editor 1781): the cut 1776 is the copy; watch_120 -> cheer_120 latched 1780 (1.04 -> 1 by 1786); the rescue life identical to 2 from the cut |

**Swap frames (B first on screen):** 1780 crowd: watch_120 -> cheer_120 [blend 1.04 -> 1 by 1786]

**Reads:** lizard rescue_pose (identical to 2: dy step bob, sheets saw); rusty hang_wet_furious reads swing, drip saw; crowd ADD watch_120 -> cheer_120 (latched), dy; bg water

### Shot 20   frames 1871-1950   "Another rescue."   camera push 1.0 -> 1.07016 about [540, 900] (5.33 %/s)

| actor | drawing | what |
|---|---|---|
| crowd | `watch_80` **ADD** | ADD: the crowd of 80 on the bank, every head up and turned to him, beaks shut, wings folded (the opening picture) |
| crowd | `cheer_80` | the crowd of 80 cheering: wings up, beaks open |
| blackhen | `hang_wet_dazed` | soaked black hen, dazed (no blink) |
| lizard | `rescue_pose` | THE RESCUE POSE, pixel-identical to 2 |

| frame | who | what |
|---|---|---|
| 1874 | crowd | G5 copy 2 (dusk). 'a-NOTH-er' (S 1875, Editor 1877): watch_80 -> cheer_80 latched 1874 (1.04 -> 1 by 1880) |

**Swap frames (B first on screen):** 1874 crowd: watch_80 -> cheer_80 [blend 1.04 -> 1 by 1880]

**Reads:** lizard rescue_pose (identical); blackhen hang_wet_dazed reads swing; crowd ADD watch_80 -> cheer_80 (latched), dy; bg water

### Shot 21   frames 1951-2075   "Another reason to trust him."   camera pull 1.11013 -> 1.0 about [540, 900] (5.33 %/s)

| actor | drawing | what |
|---|---|---|
| crowd | `watch_25` **ADD** | ADD: the crowd of 25 on the bank, every head up and turned to him, beaks shut, wings folded (the opening picture) |
| crowd | `cheer_25` | the crowd of 25 cheering: wings up, beaks open |
| speckled | `hang_wet` | soaked speckled hen |
| lizard | `rescue_pose` | THE RESCUE POSE, pixel-identical to 2 |
| crowd | `hoist_four_wobble` | four hens squeezed under his belly, legs trembling; `wobble` sign = the two leg drawings (on twos) |

| frame | who | what |
|---|---|---|
| 1955 | crowd + lizard | G5 copy 3 (moon). 'a-NOTH-er' (S 1956, Editor 1957): watch_25 -> cheer_25 latched 1955; 'TRUST' (S 2011, Editor 2010): wind-up 2002-2008 (dy +3), hoist_four_wobble latched 2009 (1.06 -> 1 by 2017); lizard `lift` -6 px from 2009; `wobble` on twos from 2010 |

**Swap frames (B first on screen):** 1955 crowd: watch_25 -> cheer_25 [blend 1.04 -> 1 by 1961]; 2009 crowd: cheer_25 -> hoist_four_wobble [blend 1.06 -> 1 by 2017]

**Reads:** lizard rescue_pose (identical) reads lift px (-6 = 6 px up on the hoist) and wobble px; speckled hang_wet swing; crowd ADD watch_25 -> cheer_25 -> hoist_four_wobble (latched), dy, wobble sign; bg water

### Shot 28   frames 2693-2797   "The lizard didn't answer."   QUIET   camera push 1.0 -> 1.08621 about [520, 660] (4.97 %/s)

| actor | drawing | what |
|---|---|---|
| lizard | `rock_close_public` | PUBLIC, a different night |
| lizard | `private_still` | PRIVATE: lids at half, catchlight out, still (garland brown, belly 2) |

| frame | who | what |
|---|---|---|
| 2723 | lizard | QUIET. 'DID-n't' (S 2726, Editor 2724): private_still latched 2723; breath 2 px only; no blink, no tongue |

**Swap frames (B first on screen):** 2723 lizard: rock_close_public -> private_still

**Reads:** lizard rock_close_public -> private_still (latched), dy; bg stars

### Shot 29   frames 2798-2860   "He ate the last"   QUIET   camera push 'locked' for the kill: the slowest creep 1.0 -> 1.05478 about [540, 860] (5.3 %/s)

| actor | drawing | what |
|---|---|---|
| lizard | `loom_jaws_open` | looming over her, jaws open (the wind-up drawing, held from the cut) |
| lizard | `anticip_jaws_wide` **ADD** | ADD: the anticipation: jaws widest, head drawn back |
| lizard | `strike_clamp` | THE STRIKE: jaws clamped on her |
| goldie | `rock_look_up` | on the rock top looking up at him (no blink) |
| goldie | `in_jaws` | in his jaws |
| burst | `none` | nothing |
| burst | `feathers_blood` | the golden feather burst + flat red blood spatter on the rock, whole on the strike frame; `burst.t` 0-1 = the feathers' outward drawn paths |

| frame | who | what |
|---|---|---|
| 2814 | lizard + goldie + burst | QUIET (the kill). loom_jaws_open from the cut; every loop frozen before the strike (only the camera creeps); anticip_jaws_wide latched 2810; strike_clamp + in_jaws + feathers_blood latched 2814 ('ATE' S 2816); `burst.t` 0 -> 1 2814-2860; NO bump (lead: no shake); hold to the hard cut 2861 |

**Swap frames (B first on screen):** 2810 lizard: loom_jaws_open -> anticip_jaws_wide (stage); 2814 burst: none -> feathers_blood; 2814 goldie: rock_look_up -> in_jaws; 2814 lizard: anticip_jaws_wide -> strike_clamp

**Reads:** lizard loom_jaws_open -> ADD anticip_jaws_wide -> strike_clamp (latched, no settle); goldie rock_look_up -> in_jaws; burst none -> feathers_blood (blood whole on the strike frame) reads burst.t 0-1 for the feathers' drawn outward paths; bg stars

### Shot 30   frames 2861-2942   "chicken."   camera pull 1.07206 -> 1.0 about [540, 1000] (5.34 %/s)

| actor | drawing | what |
|---|---|---|
| feather | `golden_fall` | her golden feather; `fall` 0-1 = its drawn path from high in the frame to the top of the pile, `sway` -1..1 = its side swing |
| feather | `none` **ADD** | ADD: nothing (the feather is now part of back_pile13) |
| rock | `back_pile12_close` | the pile close, stage 12 |
| rock | `back_pile13` | stage 13: her golden feather on top |
| lizard | `chin_edge` | his chin and the brown garland at the top edge |

| frame | who | what |
|---|---|---|
| 2861 | feather + rock | COLD. `fall` 0 -> 1 (1-(1-t)^1.6) and `sway` on every frame 2861-2890; feather none + back_pile13 latched 2891; then the hold through the lead's beat |

**Swap frames (B first on screen):** 2891 feather: golden_fall -> none (contact); 2891 rock: back_pile12_close -> back_pile13 (contact)

**Reads:** feather golden_fall reads fall 0-1 + sway -1..1 (its drawn path, keyed every frame) -> ADD none; rock back_pile12_close -> back_pile13 (latched); lizard chin_edge dy; bg water

### Shot 53   frames 4935-5046   "The chickens never looked at who was"   QUIET   camera push 1.0 -> 1.09572 about [540, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| lizard | `rock_sit_public_front` | on the new rock behind the flock |
| lizard | `rock_sit_public_chin_high` | chin high |
| newflock | `front_facing_river` | in front on the sand, facing the river and the lens, backs to the rock |

| frame | who | what |
|---|---|---|
| 5000 | lizard | QUIET. 'LOOKED' (S 5001: l 4995-5000; the Director's 4994 = the word start): rock_sit_public_chin_high latched 5000 |

**Swap frames (B first on screen):** 5000 lizard: rock_sit_public_front -> rock_sit_public_chin_high

**Reads:** lizard rock_sit_public_front -> rock_sit_public_chin_high (latched), dy; newflock front_facing_river dy; bg water, reeds

### Shot 54   frames 5047-5166   "sitting on the rock."   QUIET   camera special the payoff push: +0.08 in_out 5047-5136 (still 30 f before the cut) on top of a linear creep 1.0 -> 1.180408 about [540, 700] (None %/s)

| actor | drawing | what |
|---|---|---|
| lizard | `rock_sit_public_look_down` | on the rock, looking down |
| newflock | `heads_bottom_edge` | the hens' heads at the bottom edge |
| newrock | `front_newpile3` | the new pile in the hollow, stage 3 |

| frame | who | what |
|---|---|---|
| 5081 | camera + light | QUIET. The payoff push 1.00 -> about 1.18 (an in_out +0.08 that settles at 5136, 30 f before the cut, on a linear creep that never stops); 'ROCK' (S 5084, Editor 5081): `glint` latched 5081, `glint_glow` 5081-5095 |

**Swap frames (B first on screen):** none

**Reads:** lizard rock_sit_public_look_down dy; newflock heads_bottom_edge dy; newrock front_newpile3; st['light']['glint'], ['glint_glow']; camera keyed every frame; bg water, reeds

### Shot 55   frames 5167-5254   "Now you will."   QUIET   camera push 'locked' for the look: the slowest creep toward his eyes 1.0 -> 1.07502 about [540, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| lizard | `close_34FL_look_flock` | close three-quarter, looking at the flock off left; `pupil` 0-1 = the eyes slide to the lens |
| lizard | `eyes_to_lens` | the head still, the eyes on the lens |
| lizard | `turn_1` **ADD** | ADD: the head turning to the lens, drawing 1 of 4 (the eyes stay on the lens) |
| lizard | `turn_2` **ADD** | ADD: the head turning to the lens, drawing 2 of 4 (the eyes stay on the lens) |
| lizard | `turn_3` **ADD** | ADD: the head turning to the lens, drawing 3 of 4 (the eyes stay on the lens) |
| lizard | `turn_4` **ADD** | ADD: the head turning to the lens, drawing 4 of 4 (the eyes stay on the lens) |
| lizard | `look_at_lens` | looking straight at us, the public smile not quite forming |

| frame | who | what |
|---|---|---|
| 5192 | lizard | QUIET. 'YOU' (S 5193: y 5189-5192; Editor 5183 = the word start): `pupil` 5182-5192, eyes_to_lens latched 5192; 'WILL' (S 5207): turn_1 5194, turn_2 5196, turn_3 5199, turn_4 5202, look_at_lens 5206; held 49 f to the card: breath 2 px and the camera creep only |

**Swap frames (B first on screen):** 5192 lizard: close_34FL_look_flock -> eyes_to_lens; 5194 lizard: eyes_to_lens -> turn_1 (stage); 5196 lizard: turn_1 -> turn_2 (stage); 5199 lizard: turn_2 -> turn_3 (stage); 5202 lizard: turn_3 -> turn_4 (stage); 5206 lizard: turn_4 -> look_at_lens

**Reads:** lizard close_34FL_look_flock reads pupil 0-1 -> eyes_to_lens -> ADD turn_1..turn_4 -> look_at_lens (latched), dy

## Batch B - Artist B: shots 4, 5, 6, 7, 9, 11, 14, 15, 16, 17, 18, 22, 23, 24, 25, 26, 27, 31, 32

### Shot 4   frames 329-466   "He set it down safely in front of them,"   camera push 1.0 -> 1.11988 about [500, 820] (5.25 %/s)

| actor | drawing | what |
|---|---|---|
| lizard | `setdown_hold_34FR_high` | chest-high, Goldie in his jaws |
| lizard | `setdown_jaws_open` | jaws open, the golden feather stuck on his lip |
| lizard | `tongue_flick_feather` | the tongue out, the feather on its tip |
| lizard | `tongue_fork_in` **ADD** | ADD: the fork closing, the tongue half in with the feather |
| lizard | `setdown_lip_clean` **ADD** | ADD: jaws shut, the lip clean |
| goldie | `hang_relief_wet` | hanging |
| goldie | `stand_fluff_adore` | plopped on her feet, fluffed, staring up adoring; `drops` 0-1 = the drops flying off on their paths |
| crowd | `front_rows_awed` | the front rows, awed |

| frame | who | what |
|---|---|---|
| 380 | goldie + lizard | 'SAFE-ly' (S 381): stand_fluff_adore latched 380 (1.06 -> 1 by 388), drops 0 -> 1 380-400; setdown_jaws_open 380 (1.04); 'THEM' (S 432, hedge): tongue_flick_feather 431, tongue_fork_in 433, setdown_lip_clean 435; Goldie blink 445 |

**Swap frames (B first on screen):** 380 goldie: hang_relief_wet -> stand_fluff_adore [blend 1.06 -> 1 by 388]; 380 lizard: setdown_hold_34FR_high -> setdown_jaws_open [blend 1.04 -> 1 by 386]; 431 lizard: setdown_jaws_open -> tongue_flick_feather (stage); 433 lizard: tongue_flick_feather -> tongue_fork_in (stage); 435 lizard: tongue_fork_in -> setdown_lip_clean

**Reads:** lizard setdown_hold_34FR_high -> setdown_jaws_open -> tongue_flick_feather -> ADD tongue_fork_in -> ADD setdown_lip_clean (latched, on twos), dy; goldie hang_relief_wet swing -> stand_fluff_adore reads drops 0-1, dy, blink; crowd dy; bg water, reeds

### Shot 5   frames 467-555   "and the chickens called him their"   camera pull 1.07714 -> 1.0 about [540, 820] (5.26 %/s)

| actor | drawing | what |
|---|---|---|
| lizard | `lifted_start` | the flock under him, about to lift |
| lizard | `crowd_surf` | flat on the backs of dozens of hens, legs splayed, PUBLIC, chin up, eyes half shut |
| crowd | `rush_in` | the flock rushing in; `rush` saw = the running bob |
| crowd | `hoist` | the carpet of hens under him |
| pearl | `cheer` | cheering in front |

| frame | who | what |
|---|---|---|
| 518 | lizard + crowd | 'CALLED' (S 519): wind-up 511-517 (dy +4), crowd_surf + hoist latched 518 (1.06 -> 1 by 526); the carpet bobs 3 px / 12 f from 527; Pearl blink 489 |

**Swap frames (B first on screen):** 518 crowd: rush_in -> hoist [blend 1.06 -> 1 by 526]; 518 lizard: lifted_start -> crowd_surf [blend 1.06 -> 1 by 526]

**Reads:** lizard lifted_start -> crowd_surf (latched), dy; crowd rush_in reads rush saw -> hoist (latched), dy; pearl cheer dy, blink; bg water, reeds

### Shot 6   frames 556-641   "hero."   camera push 1.0 -> 1.0733 about [540, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| lizard | `rock_crowned` | on top of the rock; `garland.drop` 0 = the daisy chain in Pearl's beak above his head, 1 = round his neck; `garland.swing` = its settle |
| lizard | `rock_crowned_bliss` | chin lifted, eyes shut in bliss, the chain on |
| pearl | `scratch_O` | scratching the final O, the chain in her beak while `garland.drop` is 0 (then empty-beaked); `scratch` saw = her foot |
| rock | `front_letters_fresh` | the rock's front: HERO fresh in the mud, daisies on top |

| frame | who | what |
|---|---|---|
| 556 | lizard + pearl | G2 'HE-ro' (S 570: the h hisses 557-569; Editor and the lead 556 = the word start): `garland.drop` t^2 0 -> 1 556-569 (from the cut), lands 569; `garland.swing` 0 -> 1 -> -0.4 -> 0 569-578; rock_crowned_bliss latched 600 (1.04); Pearl scratches from 571, blink 583 |

**Swap frames (B first on screen):** 600 lizard: rock_crowned -> rock_crowned_bliss [blend 1.04 -> 1 by 606]

**Reads:** lizard rock_crowned reads garland.drop 0-1 (the chain's drawn fall from Pearl's beak to his neck) and garland.swing (-1..1, the settle) -> rock_crowned_bliss (latched), dy; pearl scratch_O holds the chain in her beak while garland.drop == 0, reads scratch saw, blink; rock static; bg dust

### Shot 7   frames 642-735   "That night, they saw the lizard"   camera pull 1.08006 -> 1.0 about [500, 760] (5.16 %/s)

| actor | drawing | what |
|---|---|---|
| flock | `log_row_settle` | the row settling on the log |
| flock | `log_row_look_left` | every head lifted, turned left toward the rock |
| goldie | `roost_34FL` | roosting, nearest the lens |

| frame | who | what |
|---|---|---|
| 704 | flock | COLD. 'SAW' (S 705): log_row_look_left latched 704; Goldie blink 662 |

**Swap frames (B first on screen):** 704 flock: log_row_settle -> log_row_look_left

**Reads:** flock log_row_settle -> log_row_look_left (latched), dy; goldie roost_34FL dy, blink; bg stars

### Shot 9   frames 868-919   "He's watching over"   camera push 1.0 -> 1.04301 about [520, 700] (5.06 %/s)

| actor | drawing | what |
|---|---|---|
| pearl | `roost_ots_lean` | over the shoulder, leaning on Dot; `lids` 0-1 = the slow contented eye close |
| dot | `roost_ots_lean` | leaning on Pearl |
| lizard | `rock_sit_public_far` | far on the rock in moonlight |

| frame | who | what |
|---|---|---|
| 868 | pearl | No beat (0.87 s). Pearl's slow eye close `lids` 0 -> 0.7 885-897; breaths |

**Swap frames (B first on screen):** none

**Reads:** pearl roost_ots_lean reads lids 0-1, dy; dot dy; lizard rock_sit_public_far dy; bg stars

### Shot 11   frames 1033-1141   "By morning, one chicken was"   camera push 1.0 -> 1.09297 about [500, 760] (5.16 %/s)

| actor | drawing | what |
|---|---|---|
| dot | `wake_34F_high` | waking, from high; `pupil` 0-1 = her eyes slide to the gap |
| dot | `turn_to_gap` | her head turned to the empty place beside her |
| flock | `log_row_wake_gap` | the row waking, one gap |

| frame | who | what |
|---|---|---|
| 1094 | dot | COLD. 'ONE' (S 1095): pupil 1090-1093, turn_to_gap latched 1094; blink 1053 |

**Swap frames (B first on screen):** 1094 dot: wake_34F_high -> turn_to_gap

**Reads:** dot wake_34F_high reads pupil 0-1 -> turn_to_gap (latched), dy, blink; flock stretch; bg mist

### Shot 14   frames 1328-1390   "took one,"   camera push 1.0 -> 1.05507 about [540, 900] (5.33 %/s)

| actor | drawing | what |
|---|---|---|
| hen | `speckled_asleep` | asleep big in the foreground (no blink); after the take `feather.fall` 0-1 = one speckled feather turning down on its path |
| hen | `gone` | the empty log end |
| snout | `snout_profile_edge` | the long dark snout at the right edge; `enter` 0-1 = its slow creep in from the dark |
| snout | `gone` | gone |

| frame | who | what |
|---|---|---|
| 1345 | hen + snout | COLD. The snout creeps in `enter` 0 -> 1 1328-1343; 'took ONE' (S 1346): hen + snout gone latched 1345; `feather.fall` 0 -> 1 linear 1345-1375 with `feather.turn` (a 1.5-swing, damped) |

**Swap frames (B first on screen):** 1345 hen: speckled_asleep -> gone; 1345 snout: snout_profile_edge -> gone

**Reads:** hen speckled_asleep (dy) -> gone, which reads feather.fall 0-1 + feather.turn -1..1 (the feather's drawn path); snout snout_profile_edge reads enter 0-1 -> gone; bg stars

### Shot 15   frames 1391-1492   "and no one blamed him."   camera push 1.0 -> 1.0897 about [540, 900] (5.33 %/s)

| actor | drawing | what |
|---|---|---|
| flock | `edge_search_150` | searching at the water's edge, beaks low; `peck` saw |
| flock | `glare_frog` | every head swung to glare at the frog, feathers puffed |
| frog | `pad_sit` | on the lily pad; `throat` saw = its throat pulse |
| frog | `eyes_round` | eyes gone round (holds dead still) |
| frog | `sink` | sinking straight down, eyes last; `sink` 0-1 = the drawn path |
| lizard | `rock_bask_eyes_shut_far` | basking far behind, eyes shut, belly 1 |
| lizard | `bask_tail_sweep` | one lazy tail sweep |

| frame | who | what |
|---|---|---|
| 1425 | flock + frog + lizard | G4b 'BLAMED' (S 1426: b burst 1423, a 1426; Editor and the lead 1418 = the word start): glare_frog + eyes_round latched 1425 (flock 1.06 -> 1 by 1433); frog still 1425-1444; sink latched 1445, `sink` 0 -> 1 1445-1469; bask_tail_sweep 1445; no blinks (glare, round eyes) |

**Swap frames (B first on screen):** 1425 flock: edge_search_150 -> glare_frog [blend 1.06 -> 1 by 1433]; 1425 frog: pad_sit -> eyes_round; 1445 frog: eyes_round -> sink (reaction); 1445 lizard: rock_bask_eyes_shut_far -> bask_tail_sweep

**Reads:** flock edge_search_150 reads peck saw -> glare_frog (latched), dy; frog pad_sit reads throat saw -> eyes_round -> sink (latched) reads sink 0-1; lizard rock_bask_eyes_shut_far -> bask_tail_sweep, dy; bg water, reeds

### Shot 16   frames 1493-1578   "Whenever the chickens started asking"   camera pull 1.07327 -> 1.0 about [520, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| dot | `stand_34FR` | standing near; `pupil` 0-1 = her eyes slide toward the rock |
| dot | `turn_to_rock` | her head turned toward the rock |
| flock | `yard_120_gaps` | the thinned flock |

| frame | who | what |
|---|---|---|
| 1556 | dot | 'ASK-ing' (S 1557 hedge): pupil 1552-1555, turn_to_rock latched 1556 (1.04); blink 1518 |

**Swap frames (B first on screen):** 1556 dot: stand_34FR -> turn_to_rock [blend 1.04 -> 1 by 1562]

**Reads:** dot stand_34FR reads pupil 0-1 -> turn_to_rock (latched), dy, blink; flock peck saw; bg clouds

### Shot 17   frames 1579-1672   "where their friends had gone,"   camera push 1.0 -> 1.07486 about [540, 600] (4.83 %/s)

| actor | drawing | what |
|---|---|---|
| flock | `yard_120_gaps_high` | the thinned flock from high |
| flock | `yard_turning` | two more hens' faces turned up to the rock |
| lizard | `edge_head_eyes_shut` | his head at the top edge, eyes shut |
| lizard | `eye_open_slit` | one eye opened to a slit |
| dot | `high_turned` | Dot from high, turned to the rock |

| frame | who | what |
|---|---|---|
| 1613 | flock + lizard | 'FRIENDS' (S 1614): yard_turning + eye_open_slit latched 1613 (no overshoot: the eye is menace); Dot blink 1597 |

**Swap frames (B first on screen):** 1613 flock: yard_120_gaps_high -> yard_turning; 1613 lizard: edge_head_eyes_shut -> eye_open_slit

**Reads:** flock yard_120_gaps_high reads peck -> yard_turning (latched), dy; dot high_turned dy, blink; lizard edge_head_eyes_shut -> eye_open_slit (latched), dy; bg clouds

### Shot 18   frames 1673-1775   "the lizard came back from the river with"   camera push 1.0 -> 1.0821 about [540, 600] (4.83 %/s)

| actor | drawing | what |
|---|---|---|
| flock | `ots_four_to_rock` | four hens over the shoulder, looking at the rock |
| flock | `whip_to_river` | every head whipped to the river |
| splash | `reeds_burst` | the splash in the reeds; `burst` 0 = calm reeds, 0-1 = the splash rising on its drawn frames |

| frame | who | what |
|---|---|---|
| 1747 | splash + flock | 'RIV-er' (S 1748 hedge): splash `burst` 0 -> 1 1743-1767; whip_to_river latched 1747 (1.06 -> 1 by 1755); no blinks (startled) |

**Swap frames (B first on screen):** 1747 flock: ots_four_to_rock -> whip_to_river [blend 1.06 -> 1 by 1755]

**Reads:** flock ots_four_to_rock -> whip_to_river (latched), dy; splash reeds_burst reads burst 0-1; bg water, reeds

### Shot 22   frames 2076-2174   "He did this, night after"   QUIET   camera push R_CAM creeps in from 1.0 1.0 -> 1.0873 about [540, 960] (5.34 %/s)

| actor | drawing | what |
|---|---|---|
| night | `n1` | night 1 of the montage (moon, light state) |
| night | `n2` | the next night: the moon moved |
| rock | `back_pile6` | pile 6 |
| rock | `back_pile7` | pile 7, DOT'S BARRED feather on top |
| flock | `log_row_handful` | a handful on the log |
| flock | `log_row_12` | one thinner: 12 |
| lizard | `rock_sit_public` | on the rock, belly 2, garland brown |

| frame | who | what |
|---|---|---|
| 2135 | night + rock + flock | QUIET. 'NIGHT' (S 2136): n2 + back_pile7 + log_row_12 latched on ONE frame 2135; no tongue flicks in the montage (played cold) |

**Swap frames (B first on screen):** 2135 flock: log_row_handful -> log_row_12; 2135 night: n1 -> n2; 2135 rock: back_pile6 -> back_pile7

**Reads:** night n1 -> n2 (latched light state); rock back_pile6 -> back_pile7; flock log_row_handful -> log_row_12 (dy); lizard rock_sit_public dy; bg water, reeds

### Shot 23   frames 2175-2265   "night, until only"   QUIET   camera push R_CAM creeps in from 1.0 1.0 -> 1.08017 about [540, 960] (5.34 %/s)

| actor | drawing | what |
|---|---|---|
| night | `n3` | night 3 |
| night | `n4` | night 4 |
| rock | `back_pile9` | pile 9 |
| rock | `back_pile11` | pile 11, RUSTY'S RED-BROWN feather on top |
| flock | `log_row_4` | four on the log |
| flock | `log_row_2` | two left, Goldie at the end |
| lizard | `rock_sit_public` | on the rock |

| frame | who | what |
|---|---|---|
| 2241 | night + rock + flock | QUIET. 'un-TIL' (S 2242: the stressed TIL; the Director's 2232 = the word start): n4 + back_pile11 + log_row_2 latched 2241 |

**Swap frames (B first on screen):** 2241 flock: log_row_4 -> log_row_2; 2241 night: n3 -> n4; 2241 rock: back_pile9 -> back_pile11

**Reads:** night n3 -> n4; rock back_pile9 -> back_pile11; flock log_row_4 -> log_row_2 (dy); lizard rock_sit_public dy; bg water, reeds

### Shot 24   frames 2266-2398   "one chicken was left."   camera push 1.0 -> 1.11142 about [400, 760] (5.06 %/s)

| actor | drawing | what |
|---|---|---|
| goldie | `roost_alone_34FR` | alone at the near end; `pupil` 0-1 = her eyes slide along the log |
| goldie | `turn_along_log` | her head turned along the empty log |
| lizard | `rock_sit_public_far` | small on the rock at the log's far end |

| frame | who | what |
|---|---|---|
| 2330 | goldie | COLD. 'LEFT' (S 2331): pupil 2320-2328, turn_along_log latched 2330; blinks 2296, 2366 |

**Swap frames (B first on screen):** 2330 goldie: roost_alone_34FR -> turn_along_log

**Reads:** goldie roost_alone_34FR reads pupil 0-1 -> turn_along_log (latched), dy, blink; lizard rock_sit_public_far dy; bg stars, water

### Shot 25   frames 2399-2530   "The last chicken looked up and asked,"   QUIET   camera pull 1.11135 -> 1.0 about [520, 720] (5.1 %/s)

| actor | drawing | what |
|---|---|---|
| goldie | `roost_34FL_low` | close from low; `pupil` 0-1 = her eyes lift to the rock |
| goldie | `look_up_rock` | her head raised to the rock |

| frame | who | what |
|---|---|---|
| 2440 | goldie | QUIET. 'LOOKED' (S 2441 hedge): pupil 2430-2438, look_up_rock latched 2440; blinks 2417, 2480 |

**Swap frames (B first on screen):** 2440 goldie: roost_34FL_low -> look_up_rock

**Reads:** goldie roost_34FL_low reads pupil 0-1 -> look_up_rock (latched), dy, blink; bg stars, moon haze

### Shot 26   frames 2531-2597   "do you know where my friends"   QUIET   camera push 1.0 -> 1.05569 about [540, 700] (5.06 %/s)

| actor | drawing | what |
|---|---|---|
| goldie | `ots_ask` | over her shoulder, asking (beak opens slightly with the words: `mouth`) |
| lizard | `rock_look_down_public` | on the rock, looking down at her, PUBLIC |

| frame | who | what |
|---|---|---|
| 2531 | goldie | QUIET. No beat. Goldie's beak moves with her question (`mouth` from the voice: mid / open every 6 f, shut in the gaps); blink 2547 |

**Swap frames (B first on screen):** none

**Reads:** goldie ots_ask reads mouth (mid / open / shut: a small beak opening), dy, blink; lizard rock_look_down_public dy; bg stars

### Shot 27   frames 2598-2692   "went?"   QUIET   camera push 'locked' for the silence: the slowest creep 1.0 -> 1.08106 about [540, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| goldie | `close_34FR_up` | close, waiting for the answer |
| goldie | `tilt_wait` | her head tilted a little, still looking up |

| frame | who | what |
|---|---|---|
| 2640 | goldie | QUIET. 'WENT?' (S 2603) beak with the voice to 2626; tilt_wait latched 2640; no blink until after the tilt (2662) |

**Swap frames (B first on screen):** 2640 goldie: close_34FR_up -> tilt_wait

**Reads:** goldie close_34FR_up reads mouth -> tilt_wait (latched), dy, blink; bg stars

### Shot 31   frames 2943-3025   "Then he crawled off through"   camera pull 1.07153 -> 1.0 about [540, 800] (5.23 %/s)

| actor | drawing | what |
|---|---|---|
| lizard | `crawl_stride_a` | the PRIVATE gait, belly low; `adv` 0-1 = he slides toward the lens (one drawing, no cycle); `fern` 0-1 = the fern bending over the garland |
| lizard | `crawl_stride_b` | the next stride |

| frame | who | what |
|---|---|---|
| 2987 | lizard | COLD. `adv` 0 -> 1 linear over the shot; 'CRAWLED' (S 2988): crawl_stride_b latched 2987; `fern` 0 -> 1 2987-2999 |

**Swap frames (B first on screen):** 2987 lizard: crawl_stride_a -> crawl_stride_b

**Reads:** lizard crawl_stride_a reads adv 0-1 (slide toward the lens), dy, fern 0-1 -> crawl_stride_b (latched); bg ferns

### Shot 32   frames 3026-3099   "the forest and"   camera push 1.0 -> 1.06136 about [600, 700] (5.04 %/s)

| actor | drawing | what |
|---|---|---|
| lizard | `crawl_top` | from high, crossing the roots; `cross` 0-1 = his slide along the diagonal; `tail.swing` -1..1 |

| frame | who | what |
|---|---|---|
| 3026 | lizard | COLD. No beat: `cross` 0 -> 1 linear over the shot, tail swing 36 f, step bob 2 px |

**Swap frames (B first on screen):** none

**Reads:** lizard crawl_top reads cross 0-1 (the diagonal slide), tail.swing, dy; bg shaft dust

## Batch C - Artist C: shots 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52

### Shot 33   frames 3100-3174   "waited for the next"   camera pull 1.06455 -> 1.0 about [540, 800] (5.23 %/s)

| actor | drawing | what |
|---|---|---|
| newhen | `peck` | the speckled grey hen pecking |
| newhen | `admire_fluff` | looking up at him, feathers fluffed, admiring |
| lizard | `rock_sit_public_front` | settled on the new rock, PUBLIC (the rock-sit of 8, from the front) |
| newflock | `peck_bank` | the new flock pecking on the bank |

| frame | who | what |
|---|---|---|
| 3150 | newhen + lizard | COLD. 'NEXT' (S 3153 hedge, Editor 3152): admire_fluff latched 3150 (2 f before the Editor's vowel, 3 before the hand reading); tongue flick 3122; newhen blink 3116 |

**Swap frames (B first on screen):** 3150 newhen: peck -> admire_fluff

**Reads:** lizard rock_sit_public_front dy, tongue; newhen peck (peck saw) -> admire_fluff (latched), dy, blink; newflock peck saw; bg water, reeds

### Shot 34   frames 3175-3290   "drowning chicken."   camera push 'locked': the slowest creep, the scan is the move 1.0 -> 1.10032 about [540, 800] (5.23 %/s)

| actor | drawing | what |
|---|---|---|
| lizard | `scan_centre` | looking out over the river like a lifeguard |
| lizard | `scan_l1` **ADD** | ADD: the scan left, drawing 1 of 4 |
| lizard | `scan_l2` **ADD** | ADD: the scan left, drawing 2 of 4 |
| lizard | `scan_l3` **ADD** | ADD: the scan left, drawing 3 of 4 |
| lizard | `scan_left` | the head turned left across the water (4 of 4) |
| lizard | `scan_r1` **ADD** | ADD: the scan right, drawing 1 of 4 (r1 passes the centre) |
| lizard | `scan_r2` **ADD** | ADD: the scan right, drawing 2 of 4 (r1 passes the centre) |
| lizard | `scan_r3` **ADD** | ADD: the scan right, drawing 3 of 4 (r1 passes the centre) |
| lizard | `scan_right` | the head turned right (4 of 4) |
| newhen | `ots_look_up` | lower left, looking up at him |

| frame | who | what |
|---|---|---|
| 3193 | lizard | COLD. G6b: scan_l1 3193, scan_l2 3197, scan_l3 3201, scan_left 3205 ('CHICK-en' S 3206; 'DROWN-ing' S 3180 is 5 f after the cut); hold 20 f; scan_r1 3229, r2 3233, r3 3237, scan_right 3241; hold 50 f to the cut |

**Swap frames (B first on screen):** 3193 lizard: scan_centre -> scan_l1 (stage); 3197 lizard: scan_l1 -> scan_l2 (stage); 3201 lizard: scan_l2 -> scan_l3 (stage); 3205 lizard: scan_l3 -> scan_left; 3229 lizard: scan_left -> scan_r1 (stage); 3233 lizard: scan_r1 -> scan_r2 (stage); 3237 lizard: scan_r2 -> scan_r3 (stage); 3241 lizard: scan_r3 -> scan_right

**Reads:** lizard scan_centre -> ADD scan_l1..l3 -> scan_left -> ADD scan_r1..r3 -> scan_right (latched, on fours), dy; newhen ots_look_up dy, blink; bg water, reeds

### Shot 35   frames 3291-3421   "Psychologists have a name for this."   QUIET   camera push 1.0 -> 1.1121 about [540, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| protector | `wall_sit_34FL` | on the low wall, upper right |
| you | `stand_look_up_34BR` | lower left, looking up at him |

| frame | who | what |
|---|---|---|
| 3351 | light | QUIET. 'NAME' (S 3352 hedge, Editor 3352): `lamp` 0 -> 1 latched 3351, `lamp_glow` 0 -> 1 in_out 3351-3365; blinks protector 3331, you 3361 |

**Swap frames (B first on screen):** none

**Reads:** protector wall_sit_34FL dy, blink; you stand_look_up_34BR dy, blink; st['light']['lamp'] (0/1 state), ['lamp_glow'] 0-1; bg leaves

### Shot 36   frames 3422-3541   "Betrayal blindness."   QUIET   camera pull 1.10381 -> 1.0 about [540, 800] (5.23 %/s)

| actor | drawing | what |
|---|---|---|
| you | `stand_look_up_34FL` | looking up at him |
| you | `lean_eyes_closed` | eyes closed, head leaned on his arm (no blink) |
| protector | `wall_sit_34FR` | on the wall, from the lamp's side |
| shadow | `lizard_shadow_wall` | his shadow on the wall: the lizard's silhouette, perfectly still |

| frame | who | what |
|---|---|---|
| 3465 | you | QUIET. Tag 'Freyd, 1996' slides in 3422-3432; 'BLIND-ness' (S 3468, Editor 3465): lean_eyes_closed latched 3465; the shadow never moves; blinks you 3440, protector 3442, 3495 |

**Swap frames (B first on screen):** 3465 you: stand_look_up_34FL -> lean_eyes_closed

**Reads:** protector wall_sit_34FR dy, blink; you stand_look_up_34FL -> lean_eyes_closed (latched), dy, blink; shadow lizard_shadow_wall STILL; tag via shotutil.tag; bg leaves

### Shot 37   frames 3542-3609   "When we depend on someone"   QUIET   camera push 1.0 -> 1.05778 about [540, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| protector | `walk_34FL` | walking (one drawing sliding; `walk` 0-1 = along the pavement, no cycle) |
| you | `walk_hold_sleeve_34FL` | walking, holding his sleeve |

| frame | who | what |
|---|---|---|
| 3542 | pair | QUIET. No beat. Tag 'Freyd & Birrell, 2013' slides in 3542-3552; the pair slides along (`walk` 0 -> 1 linear, one drawing each, step bobs; no walk cycle); you blink 3572 |

**Swap frames (B first on screen):** none

**Reads:** protector walk_34FL and you walk_hold_sleeve_34FL read walk 0-1 (slide along the pavement) + dy bob, blink; tag; bg rain, puddles

### Shot 38   frames 3610-3688   "to keep us safe,"   QUIET   camera pull 1.06726 -> 1.0 about [540, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| you | `under_umbrella` | under his umbrella |
| you | `tuck_smile` | tucked closer under it, smiling up |
| protector | `umbrella_hold` | holding the umbrella over her |

| frame | who | what |
|---|---|---|
| 3650 | you | QUIET. 'SAFE' (S 3651): tuck_smile latched 3650; blinks protector 3632, you 3670 |

**Swap frames (B first on screen):** 3650 you: under_umbrella -> tuck_smile

**Reads:** protector umbrella_hold dy, blink; you under_umbrella -> tuck_smile (latched), dy, blink; tag carried; bg rain, drops

### Shot 39   frames 3689-3784   "we often can't see that they're"   QUIET   camera push 1.0 -> 1.07945 about [520, 680] (5.02 %/s)

| actor | drawing | what |
|---|---|---|
| shadow | `none` | nothing on the wall |
| shadow | `tail_on_wall` | the lizard shadow's tail; `tail.x` 0 = its tip just in at the left edge, 1 = gone off the right |
| you | `umbrella_close_34FR` | under the umbrella, looking up at his face |

| frame | who | what |
|---|---|---|
| 3744 | shadow | QUIET. 'SEE' (S 3745): tail_on_wall latched 3744 with `tail.x` 0 (tip at the edge), 0 -> 1 in_out 3744-3774; you blink 3709 (not during the tail) |

**Swap frames (B first on screen):** 3744 shadow: none -> tail_on_wall

**Reads:** you umbrella_close_34FR dy, blink; shadow none -> tail_on_wall (latched) reads tail.x 0-1; tag carried; bg rain, wall

### Shot 40   frames 3785-3876   "the one hurting us."   QUIET   camera push 1.0 -> 1.08082 about [540, 900] (5.33 %/s)

| actor | drawing | what |
|---|---|---|
| shadow | `lizard_shadow_ground` | his long shadow on the wet pavement is the lizard |
| shadow | `lizard_shadow_lower` | its head lowered over her shadow (no jaws) |
| protector | `umbrella_high_view` | the pair from high |
| you | `umbrella_high_view` | the pair from high |

| frame | who | what |
|---|---|---|
| 3814 | shadow | QUIET. 'HURT-ing' (S 3815: h 3806-3814; Editor 3805 = the word start): lizard_shadow_lower latched 3814; the tag fades out 3849-3859 (shotutil.tag) |

**Swap frames (B first on screen):** 3814 shadow: lizard_shadow_ground -> lizard_shadow_lower

**Reads:** protector, you umbrella_high_view dy; shadow lizard_shadow_ground -> lizard_shadow_lower (latched); tag fades from 3849; bg rain, puddles

### Shot 41   frames 3877-3959   "It happens in homes,"   QUIET   camera push 1.0 -> 1.07071 about [540, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| shadow | `none` | no shadow |
| shadow | `lizard_shadow_curtain` | the lizard's shadow on the curtain beside her |
| you | `window_34FL` | at the window, face at the glass, looking up |

| frame | who | what |
|---|---|---|
| 3918 | light + shadow | QUIET. Tag 'Smith & Freyd, 2014' slides in 3909-3919; 'HOMES' (S 3919: h 3909-3918): `lamp` latched 3918, `lamp_glow` 3918-3932, lizard_shadow_curtain latched 3918; you blink 3893 |

**Swap frames (B first on screen):** 3918 shadow: none -> lizard_shadow_curtain

**Reads:** you window_34FL dy, blink; shadow none -> lizard_shadow_curtain (latched); st['light']['lamp'], ['lamp_glow']; tag; bg curtain, street

### Shot 42   frames 3960-4028   "in offices,"   QUIET   camera pull 1.05864 -> 1.0 about [540, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| you | `desk_look_up_34FR` | at the desk, looking up (through the clear strip) |
| shadow | `lizard_shadow_frosted` | the lizard's shadow on the frosted glass |

| frame | who | what |
|---|---|---|
| 3960 | you | QUIET. No beat (1.15 s): a slow pull; the lanyard sways; you blink 3984 |

**Swap frames (B first on screen):** none

**Reads:** you desk_look_up_34FR dy, blink; shadow lizard_shadow_frosted static; tag carried; bg lanyard, light

### Shot 43   frames 4029-4145   "even in whole countries."   QUIET   camera push 1.0 -> 1.10003 about [540, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| shadow | `none` | no shadow |
| shadow | `lizard_shadow_building` | the lizard's shadow stretched up the columns |
| crowd | `steps_look_up` | small ball-head people on the steps looking up |

| frame | who | what |
|---|---|---|
| 4076 | light + shadow | QUIET. 'COUN-tries' (S 4077: k burst 4070; Editor 4069 = the word start): `flood` latched 4076, `flood_glow` 4076-4090, lizard_shadow_building latched 4076 |

**Swap frames (B first on screen):** 4076 shadow: none -> lizard_shadow_building

**Reads:** crowd steps_look_up dy; shadow none -> lizard_shadow_building (latched); st['light']['flood'], ['flood_glow']; bg sky, birds

### Shot 44   frames 4146-4249   "They don't need to fight you."   QUIET   camera push 1.0 -> 1.08878 about [560, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| lizard | `rock_lie_public_34FR` | lying still on the new rock, PUBLIC, a fresh daisy chain; `membrane` 0-1 = the slow nictitating-membrane sweep (1 = what 'still_blink' shows) |
| newflock | `peck_round_rock` | the new flock pecking close round the rock, unafraid |

| frame | who | what |
|---|---|---|
| 4199 | lizard | QUIET. 'FIGHT' (S 4201, Editor 4200): `membrane` 0 -> 1 4193-4199, held to 4202, 0 by 4210 (the Director's still_blink drawing = membrane 1: use either, but sweep it) |

**Swap frames (B first on screen):** none

**Reads:** lizard rock_lie_public_34FR reads membrane 0-1 (the pale lid sliding across the eye from the front corner), dy; newflock peck saw; bg water, reeds

### Shot 45   frames 4250-4355   "They only need you to believe they're"   QUIET   camera pull 1.0916 -> 1.0 about [540, 800] (5.23 %/s)

| actor | drawing | what |
|---|---|---|
| newflock | `ring_roost` | the new flock settling to roost round the rock's foot |
| newflock | `ring_roost_tuck` | one hen tucked in against his tail, asleep |
| lizard | `rock_lie_top_view` | on the rock from high |

| frame | who | what |
|---|---|---|
| 4322 | newflock | QUIET. 'be-LIEVE' (S 4323 hedge): ring_roost_tuck latched 4322 |

**Swap frames (B first on screen):** 4322 newflock: ring_roost -> ring_roost_tuck

**Reads:** lizard rock_lie_top_view dy; newflock ring_roost -> ring_roost_tuck (latched), dy; bg water, reeds

### Shot 46   frames 4356-4440   "protecting you."   QUIET   camera push 1.0 -> 1.07088 about [540, 700] (5.06 %/s)

| actor | drawing | what |
|---|---|---|
| lizard | `rock_sit_public_low` | sitting up chin high against the moon, a guardian |
| newflock | `asleep_heap` | asleep round his feet (no blink) |

| frame | who | what |
|---|---|---|
| 4356 | lizard | QUIET. No beat: stillness, breathing, a slow push; no tongue, no membrane |

**Swap frames (B first on screen):** none

**Reads:** lizard rock_sit_public_low dy; newflock asleep_heap dy; bg moon, stars

### Shot 47   frames 4441-4545   "Then they take your safety,"   QUIET   camera push NR_CAM creeps in from 1.0 1.0 -> 1.09264 about [540, 960] (5.34 %/s)

| actor | drawing | what |
|---|---|---|
| newrock | `back_newpile0` | the new hollow empty; `feather.fall` 0-1 = a red-brown feather drifting down into it, `feather.sway` |
| newrock | `back_newpile1` | the first feather in the new hollow |
| lizard | `rock_sit_public` | on the new rock, three-quarter back, head in profile |
| newflock | `behind_asleep` | asleep behind (no blink) |

| frame | who | what |
|---|---|---|
| 4507 | newrock | QUIET. Tag 'Stark, 2007' slides in 4441-4451; 'SAFE-ty' (S 4509, Editor 4508): `feather.fall` 4487-4506, back_newpile1 latched 4507 |

**Swap frames (B first on screen):** 4507 newrock: back_newpile0 -> back_newpile1 (contact)

**Reads:** lizard rock_sit_public dy; newflock behind_asleep dy; newrock back_newpile0 reads feather.fall 0-1 + feather.sway -> back_newpile1 (latched); tag; bg water, reeds

### Shot 48   frames 4546-4603   "your freedom,"   QUIET   camera push 1.0 -> 1.04915 about [540, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| gate | `ajar` | the woven gate ajar |
| gate | `swinging` **ADD** | ADD: the gate half shut, swinging |
| gate | `shut` | shut, the latch dropped |
| newhen | `gate_peek` | her face through a gap in the weave |

| frame | who | what |
|---|---|---|
| 4565 | gate | QUIET. 'FREE-dom' (S 4567, Editor 4566): swinging 4561, shut 4565 (latched); newhen blink 4562 |

**Swap frames (B first on screen):** 4561 gate: ajar -> swinging (stage); 4565 gate: swinging -> shut

**Reads:** gate ajar -> ADD swinging -> shut (latched); newhen gate_peek dy, blink; tag carried; bg bamboo

### Shot 49   frames 4604-4698   "your self-worth, and"   QUIET   camera pull 1.08349 -> 1.0 about [540, 900] (5.33 %/s)

| actor | drawing | what |
|---|---|---|
| reflection | `clear` | her reflection clear in the still water |
| reflection | `broken` **ADD** | ADD: ripples break the reflection |
| reflection | `gone` | the water holds no hen |
| newhen2 | `drink_profile` | drinking in profile; `drink` -1..1 = the beak dip |

| frame | who | what |
|---|---|---|
| 4620 | reflection | QUIET. 'SELF' (e 4621): broken latched 4620; 'WORTH' (S 4635, Editor 4635): gone latched 4634; the hen drinks on; blink 4622 |

**Swap frames (B first on screen):** 4620 reflection: clear -> broken (stage); 4634 reflection: broken -> gone

**Reads:** newhen2 drink_profile reads drink, blink; reflection clear -> ADD broken -> gone (latched, never faded); tag carried; bg water

### Shot 50   frames 4699-4793   "nobody looks at them."   QUIET   camera push NR_CAM creeps in from 1.0 1.0 -> 1.08373 about [540, 960] (5.34 %/s)

| actor | drawing | what |
|---|---|---|
| lizard | `rock_sit_public_eyes_half` | on the new rock, eyes half |
| lizard | `eye_slide_flock` | the eye open; `pupil` 0-1 = it slides across the flock |
| newflock | `log_facing_river` | on the log, all facing the river and the lens |
| newrock | `back_newpile2` | new pile 2 |

| frame | who | what |
|---|---|---|
| 4730 | lizard | QUIET. 'LOOKS' (S 4731 hedge): eye_slide_flock latched 4730, `pupil` 0 -> 1 4730-4740 |

**Swap frames (B first on screen):** 4730 lizard: rock_sit_public_eyes_half -> eye_slide_flock

**Reads:** lizard rock_sit_public_eyes_half -> eye_slide_flock (latched) reads pupil 0-1, dy; newflock log_facing_river dy; newrock back_newpile2; bg water, reeds

### Shot 51   frames 4794-4846   "We even run to"   QUIET   camera push 1.0 -> 1.04536 about [540, 800] (5.23 %/s)

| actor | drawing | what |
|---|---|---|
| newhen | `startle` | startled by the splash (no blink) |
| newhen | `run_right` | running toward the rock; `run` 0-1 = her slide off frame right |
| splash | `fish_jump` | the fish's jump; `jump` 0-1 = its arc out and back into the water |

| frame | who | what |
|---|---|---|
| 4813 | newhen | QUIET. Fish `jump` 0 -> 1 4794-4810; 'RUN' (S 4815 hedge): run_right latched 4813, `run` 0 -> 1 in_cubic 4813-4843 |

**Swap frames (B first on screen):** 4813 newhen: startle -> run_right

**Reads:** newhen startle -> run_right (latched) reads run 0-1, dy; splash fish_jump reads jump 0-1 (the arc), rings saw; bg water, reeds

### Shot 52   frames 4847-4934   "them for help."   QUIET   camera pull 1.07502 -> 1.0 about [540, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| lizard | `rock_foot_close_public` | close at the rock's foot |
| lizard | `chin_up_over_hen` | his head lifted over her, chin up, kindly |
| newhen | `tucked_under_chin` | tucked in under his chin |

| frame | who | what |
|---|---|---|
| 4872 | lizard | QUIET. 'HELP' (S 4873): chin_up_over_hen latched 4872; newhen blink 4867 |

**Swap frames (B first on screen):** 4872 lizard: rock_foot_close_public -> chin_up_over_hen

**Reads:** lizard rock_foot_close_public -> chin_up_over_hen (latched), dy; newhen tucked_under_chin dy, blink; bg water, reeds

## End card

Frames 5255-5440: the standard UNLEARN card; no beats.

## New drawings (ADD) the beats ask for

- shot 4: lizard `tongue_fork_in`
- shot 4: lizard `setdown_lip_clean`
- shot 10: lizard `private_tongue_fork`
- shot 10: lizard `private_tongue_flick`
- shot 19: crowd `watch_120`
- shot 20: crowd `watch_80`
- shot 21: crowd `watch_25`
- shot 29: lizard `anticip_jaws_wide`
- shot 30: feather `none`
- shot 34: lizard `scan_r1`
- shot 34: lizard `scan_l1`
- shot 34: lizard `scan_r2`
- shot 34: lizard `scan_l3`
- shot 34: lizard `scan_l2`
- shot 34: lizard `scan_r3`
- shot 48: gate `swinging`
- shot 49: reflection `broken`
- shot 55: lizard `turn_2`
- shot 55: lizard `turn_3`
- shot 55: lizard `turn_1`
- shot 55: lizard `turn_4`

## Changes from the Director's plan

- Every beat moved from the Director's word-start frames to 1 f before the stressed vowel read on the voice. Vowels later than the frames the plan or the lead gave: 'pulled' 42 (37), 'HUN-dreds' 203 (191), 'safely' 381 (368), 'called' 519 (513), 'HE-ro' 570 (556), 'saw' 705 (699), 'said' 969 (962), 'BLAMED' 1426 (1418), 'friends' 1614 (1605), 'un-TIL' 2242 (2232), 'crawled' 2988 (2980), 'HURT-ing' 3815 (3803), 'HOMES' 3919 (3907), 'COUN-tries' 4077 (4067), 'LOOKED' 5001 (4994), 'YOU' 5193 (5183), 'WILL' 5207 (5199).
- G1: the eye slide in 3 starts ON the cut 261 (the lead's frame) as a pupil slide (`eye.slide` 0 -> 1, 5 f) and lands 266, 1 f before 'WATCHED' (267).
- G2: the daisy chain falls from the cut 556 (t^2) and lands 569, 1 f before the vowel of 'HE-ro' (570; 556-569 is the h).
- G5: the rescue pose is complete at each cut (1776, 1871, 1951: the copy); the beat the lead asked for 0-3 f before the three vowels of 'a-NOTH-er' is the crowd's cheer erupting (ADD watch_120/80/25 -> cheer_120/80/25) at 1780, 1874, 1955.
- G6b: the scan left on fours from 3193 (the lead's 'about 3191') landing 3205, 1 f before 'CHICK-en' (3206); the scan right 3229-3241.
- 29: NO 1 f bump on the strike (the lead: no shake); the feather burst and the blood are latched on 2814 with the strike.
- 44: the slow blink is the nictitating-membrane sweep (`membrane` channel), not a 3 f blink; the lizard has no 3 f blinks anywhere. A second sweep in 8 (the first night).
- R_CAM (8, 12, 13, 22, 23), NR_CAM (47, 50) and the Director's locked shots (14, 27, 29, 34, 55) creep in from 1.0 at >= 0.5 px a frame (the lead's drift rule).
- 37: the pair slides along with step bobs (one drawing each), not a 2-drawing walk cycle.

## Gags: key vs vowel

| shot | gag | actor | word | key (B on screen) | vowel (hand) | vowel (Editor) | early by |
|---|---|---|---|---|---|---|---|
| 2 | G1 | crowd | hundreds | 202 | 203 | - | 1 |
| 3 | G1 | lizard | watched. | 266 | 267 | - | 1 |
| 6 | G2 | lizard | hero. | 569 | 570 | 556 | 1 / -13 |
| 10 | G3 | lizard | said. | 968 | 969 | - | 1 |
| 10 | G3 | lizard |  | 1000 | - | - | (no word: free) |
| 15 | G4b | flock | blamed | 1425 | 1426 | 1418 | 1 / -7 |
| 15 | G4b | frog | blamed | 1425 | 1426 | 1418 | 1 / -7 |
| 19 | G5 | crowd | another | 1780 | 1781 | 1781 | 1 / 1 |
| 20 | G5 | crowd | Another | 1874 | 1875 | 1877 | 1 / 3 |
| 21 | G5 | crowd | Another | 1955 | 1956 | 1957 | 1 / 2 |
| 21 | G5 | crowd | trust | 2009 | 2011 | 2010 | 2 / 1 |
| 34 | G6b | lizard | chicken. | 3205 | 3206 | - | 1 |

## Stress table (beat words)

| word | text | word starts | S (stressed vowel) | Editor vowel | how read |
|---|---|---|---|---|---|
| 3 | pulled | 36 | 42 | 779 | PULLED: p closure to 37, burst 38, aspiration 39-41, u 42 (the Director's 37 = word start + 1) |
| 12 | hundreds | 191 | 203 | - | HUN-dreds: 'while' to 189, h 190-202 (hiss fading, near silence 197-202), u 203 (the word start 191 = the h) |
| 15 | watched. | 261 | 267 | - | WATCHED: 'chickens' s to 261, w 262-266, a 267 |
| 20 | safely | 367 | 381 | - | SAFE-ly: s 369-380, ei 381 (the Director's 368 = word start + 1) |
| 24 | them, | 428 | 432 | - | THEM: hedge: th 428-431, e 432 (weak, unstressed line end) |
| 28 | called | 512 | 519 | - | CALLED: k closure 512-515, burst 516-517, a 519 |
| 31 | hero. | 556 | 570 | 556 | HE-ro: 'their' to 556, h 557-569 (13 f of breathy hiss), e 570 (Editor 556 = the word start) |
| 35 | saw | 697 | 705 | - | SAW: s 696-704, aw 705 |
| 41 | rock | 779 | 782 | 779 | ROCK: 'a' 777-779, r 780-781, o 782 (Editor 779) |
| 49 | said. | 960 | 969 | - | SAID: s 961-968, e 969 (the lead's 'about 962' = the word start) |
| 52 | one | 1090 | 1095 | - | ONE: w 1090-1094, o 1095 |
| 55 | missing. | 1142 | 1145 | 1144 | MISS-ing: m 1142-1144, i 1145 (Editor 1144) |
| 59 | lizard | 1303 | 1304 | - | LI-zard: hedge: voiced from 'the'; l to 1303, i 1304 |
| 61 | one, | 1341 | 1346 | - | ONE: w to 1345, o 1346 (nucleus 1347.5) |
| 65 | blamed | 1418 | 1426 | 1418 | BLAMED: 'one' to 1419, b closure 1420-1422, burst 1423, l 1424-1425, a 1426 (Editor 1418 = the word start) |
| 71 | asking | 1557 | 1557 | - | ASK-ing: hedge: 'started' d to 1556, a 1557 |
| 74 | friends | 1603 | 1614 | - | FRIENDS: f 1605-1613, r-e 1614 |
| 83 | river | 1745 | 1748 | - | RIV-er: hedge: voiced from 'the'; r 1745-1747, i 1748 |
| 85 | another | 1776 | 1781 | 1781 | a-NOTH-er: a 1777-1778, n 1779-1780, o 1781 (Editor 1781) |
| 88 | Another | 1871 | 1875 | 1877 | a-NOTH-er: a 1872-1873, n 1874, o 1875 (Editor 1877) |
| 90 | Another | 1951 | 1956 | 1957 | a-NOTH-er: a 1953-1954, n 1955, o 1956 (Editor 1957) |
| 93 | trust | 2005 | 2011 | 2010 | TRUST: t-r hiss 2006-2010, u 2011 (Editor 2010) |
| 98 | night | 2133 | 2136 | - | NIGHT: n 2133-2135, ai 2136 |
| 101 | until | 2232 | 2242 | - | un-TIL: u 2233-2237, t burst 2238-2240, i 2242 (the stressed syllable; the Director's 2232 = the word start) |
| 106 | left. | 2328 | 2331 | - | LEFT: 'was' z 2326-2329, l 2330, e 2331 |
| 110 | looked | 2439 | 2441 | - | LOOKED: hedge: voiced from 'chicken'; l to 2440, oo 2441 |
| 120 | went? | 2598 | 2603 | - | WENT: w 2598-2602, e 2603 |
| 123 | didn't | 2716 | 2726 | 2724 | DID-n't: d closure 2716-2723, burst 2724-2725, i 2726 (Editor 2724) |
| 126 | ate | 2815 | 2816 | 2816 | ATE: glottal 2815, ei 2816 (Editor 2816) |
| 132 | crawled | 2978 | 2988 | - | CRAWLED: k-r 2979-2987, aw 2988 |
| 141 | next | 3152 | 3153 | 3152 | NEXT: hedge: voiced from 'the'; n to 3152, e 3153 (Editor 3152) |
| 142 | drowning | 3175 | 3180 | - | DROWN-ing: d burst 3177-3178, r 3179, ow 3180 (5 f after the cut 3175) |
| 143 | chicken. | 3199 | 3206 | - | CHICK-en: ch 3200-3205, i 3206 |
| 147 | name | 3352 | 3352 | 3352 | NAME: hedge: voiced from 'a'; n to 3351, ei 3352 (Editor 3352) |
| 151 | blindness. | 3464 | 3468 | 3465 | BLIND-ness: b closure 3464-3465, burst 3466, l 3466-3467, ai 3468 (Editor 3465) |
| 160 | safe, | 3640 | 3651 | - | SAFE: s 3639-3650, ei 3651 |
| 164 | see | 3734 | 3745 | - | SEE: s 3733-3744, ee 3745 |
| 169 | hurting | 3805 | 3815 | 3805 | HURT-ing: 'one' to 3805, h 3806-3814, ur 3815 (Editor 3805 = the word start) |
| 174 | homes, | 3909 | 3919 | 3909 | HOMES: h 3909-3918, o 3919 (Editor 3909 = the word start) |
| 180 | countries. | 4068 | 4077 | 4069 | COUN-tries: k closure 4066-4069, burst + aspiration 4070-4075, ow 4077 (Editor 4069 = the word start) |
| 185 | fight | 4190 | 4201 | 4200 | FIGHT: f 4189-4200, ai 4201 (Editor 4200) |
| 192 | believe | 4314 | 4323 | - | be-LIEVE: hedge: b burst 4315, be 4316-4322, lieve nucleus 4323.8 |
| 200 | safety, | 4497 | 4509 | 4508 | SAFE-ty: s 4498-4507, ei 4509 (Editor 4508) |
| 202 | freedom, | 4553 | 4567 | 4566 | FREE-dom: f 4554-4566, ee 4567 (Editor 4566) |
| 204 | self-worth, | 4610 | 4635 | 4635 | self-WORTH: SELF e 4621, w 4630-4634, WORTH 4635 (Editor 4635) |
| 207 | looks | 4728 | 4731 | - | LOOKS: hedge: l 4728-4730, oo 4731 |
| 212 | run | 4814 | 4815 | 4814 | RUN: hedge: voiced from 'even'; r to 4814, u 4815 (Editor 4814) |
| 216 | help. | 4867 | 4873 | - | HELP: h 4867-4872, e 4873 |
| 220 | looked | 4994 | 5001 | - | LOOKED: 'never' r to 4994, l 4995-5000, oo 5001 |
| 227 | rock. | 5081 | 5084 | 5081 | ROCK: r 5081-5083, o 5084 (Editor 5081) |
| 229 | you | 5183 | 5193 | 5183 | YOU: 'now' ow to 5188, y 5189-5192, oo 5193 (Editor 5183 = the word start) |
| 230 | will. | 5201 | 5207 | - | WILL: w 5202-5206, i 5207 (Editor 5201 = the word start) |

## Landing check (through build/timeline.py)

| shot | word | S | Editor | rule | planned | shown | window | gag | what |
|---|---|---|---|---|---|---|---|---|---|
| 1 | pulled | 42 | 779 | beat | 41 | 41 | 39-42 |  | the heave on 'PULLED' (wind-up 6 f sinking 4 px, latch, blend 1.06 -> 1 over 8 f); Goldie panic -> relief on the same frame |
| 2 | hundreds | 203 |  | gag | 202 | 202 | 200-203 | G1 | G1: every head in the crowd turns up to him in ONE frame on 'HUN-dreds' (latch, 1.04 -> 1 over 6 f) |
| 3 | watched. | 267 |  | gag | 266 | 266 | 264-267 | G1 | G1: his eye slides sideways to the crowd, from the cut 261 to 266 (out_cubic 5 f), 1 f before 'WATCHED' (267) |
| 3 |  | None |  | free | 294 | 294 | 293-295 |  | the mouth corner curls round the hen and the eye narrows (latch, 1.04 -> 1 over 6 f; the Director's 294, after the word) |
| 4 | safely | 381 |  | beat | 380 | 380 | 378-381 |  | Goldie plops out onto her feet and fluffs, staring up adoring (latch, 1.06 -> 1 over 8 f); his jaws open on the same frame (1.04) |
| 4 | them, | 432 |  | beat | 431 | 431 | 429-432 |  | the stuck golden feather: the tongue flicks it in, 3 drawings on twos, then the lip clean (the first feather, a plant) |
| 5 | called | 519 |  | beat | 518 | 518 | 516-519 |  | the hoist: the lizard rides the carpet of hens on 'CALLED' (wind-up 6 f, latch, 1.06 -> 1 over 8 f) |
| 5 | called | 519 |  | beat | 518 | 518 | 516-519 |  | the carpet of hens, the same frame |
| 6 | hero. | 570 | 556 | gag | 569 | 569 | 567-570 | G2 | G2: the daisy chain drops from Pearl's beak (t^2 from the cut 556) and lands round his neck 1 f before 'HE-ro' (570); a 1-0.4-0 swing settles it in 9 f |
| 6 |  | None |  | free | 600 | 600 | 599-601 |  | he lifts his chin and shuts his eyes in bliss (latch, 1.04 -> 1 over 6 f; the Director's 600, after the word) |
| 7 | saw | 705 |  | beat | 704 | 704 | 702-705 |  | every head lifts and turns left toward the rock on 'SAW' (one latched frame, no overshoot) |
| 8 | rock | 782 | 779 | beat | 779 | 779 | 779-779 |  | he settles flat on the rock on 'ROCK' (latched, no overshoot) |
| 10 | said. | 969 |  | gag | 968 | 968 | 966-969 | G3 | G3: the PRIVATE face latched and the tongue slides out toward the log on 'SAID' (out, fork, flick on twos; then a slow fork/flick on sixes) |
| 10 |  | None |  | free | 1000 | 1000 | 999-1001 | G3 | G3 snap: Dot opens one eye and in that same frame he is PUBLIC again, tongue gone (1 f latch, no settle) |
| 10 |  | None |  | free | 1000 | 1000 | 999-1001 |  | Dot opens one eye (the same frame); shuts it 8 f later |
| 11 | one | 1095 |  | beat | 1094 | 1094 | 1092-1095 |  | Dot turns her head to the empty place on 'ONE' (eyes lead 3 f, latched, no overshoot) |
| 12 |  | None |  | free | 1166 | 1166 | 1165-1167 |  | the single white feather rocks once in the breeze and settles (1 -> -0.4 -> 0, 22 f; the Director's 1166) |
| 13 | lizard | 1304 |  | beat | 1303 | 1303 | 1301-1304 |  | he lowers his head off the far side of the rock toward the log (one latched drawing, no overshoot) |
| 14 | one, | 1346 |  | beat | 1345 | 1345 | 1343-1346 |  | the hen and the snout are gone in one frame on 'took ONE' (latched); a speckled feather turns down on a drawn path (30 f) |
| 15 | blamed | 1426 | 1418 | gag | 1425 | 1425 | 1423-1426 | G4b | G4b: every head swings to glare at the frog in ONE frame on 'BLAMED' (latch, 1.06 -> 1 over 8 f); the frog's eyes go round the same frame |
| 15 | blamed | 1426 | 1418 | gag | 1425 | 1425 | 1423-1426 | G4b | the frog's eyes go round (latched; holds dead still 20 f) |
| 15 |  | None |  | free | 1445 | 1445 | 1444-1446 |  | the frog sinks, eyes last (latched sink drawing + `sink` 0 -> 1 in_out 24 f); the lizard's lazy tail sweep the same frame |
| 16 | asking | 1557 |  | beat | 1556 | 1556 | 1554-1557 |  | Dot turns her head toward the rock on 'ASK-ing' (eyes lead 3 f, latch, 1.04 -> 1 over 6 f) |
| 17 | friends | 1614 |  | beat | 1613 | 1613 | 1611-1614 |  | two more hens turn their faces up to the rock on 'FRIENDS'; the lizard's eye opens to a slit the same frame (latched, no overshoot) |
| 17 | friends | 1614 |  | beat | 1613 | 1613 | 1611-1614 |  | the eye slit opens |
| 18 | river | 1748 |  | beat | 1747 | 1747 | 1745-1748 |  | every head whips to the river on 'RIV-er' (1 f latch, 1.06 -> 1 over 8 f), 4 f after the splash starts |
| 19 | another | 1781 | 1781 | gag | 1780 | 1780 | 1778-1781 | G5 | G5: THE RESCUE POSE again (pixel-identical, from the cut 1776) and the crowd of 120 erupts into its cheer 1 f before the vowel of 'a-NOTH-er' (latch, 1.04 -> 1 over 6 f) |
| 20 | Another | 1875 | 1877 | gag | 1874 | 1874 | 1874-1875 | G5 | G5: THE RESCUE POSE again (pixel-identical, from the cut 1871) and the crowd of 80 erupts into its cheer 1 f before the vowel of 'a-NOTH-er' (latch, 1.04 -> 1 over 6 f) |
| 21 | Another | 1956 | 1957 | gag | 1955 | 1955 | 1954-1956 | G5 | G5: THE RESCUE POSE again (pixel-identical, from the cut 1951) and the crowd of 25 erupts into its cheer 1 f before the vowel of 'a-NOTH-er' (latch, 1.04 -> 1 over 6 f) |
| 21 | trust | 2011 | 2010 | gag | 2009 | 2009 | 2008-2010 | G5 | four hens rush under his belly and hoist on 'TRUST': he barely leaves the ground (wind-up 6 f, latch, 1.06 -> 1 over 8 f; legs wobble on twos) |
| 22 | night | 2136 |  | beat | 2135 | 2135 | 2133-2136 |  | a new night in one frame on 'NIGHT' (latched, no overshoot): n2 |
| 22 | night | 2136 |  | beat | 2135 | 2135 | 2133-2136 |  | a new night in one frame on 'NIGHT' (latched, no overshoot): back_pile7 |
| 22 | night | 2136 |  | beat | 2135 | 2135 | 2133-2136 |  | a new night in one frame on 'NIGHT' (latched, no overshoot): log_row_12 |
| 23 | until | 2242 |  | beat | 2241 | 2241 | 2239-2242 |  | one more night on 'un-TIL' (latched): n4 |
| 23 | until | 2242 |  | beat | 2241 | 2241 | 2239-2242 |  | one more night on 'un-TIL' (latched): back_pile11 |
| 23 | until | 2242 |  | beat | 2241 | 2241 | 2239-2242 |  | one more night on 'un-TIL' (latched): log_row_2 |
| 24 | left. | 2331 |  | beat | 2330 | 2330 | 2328-2331 |  | Goldie turns her head to look along the empty log on 'LEFT' (eyes first 8 f, latched, no overshoot) |
| 25 | looked | 2441 |  | beat | 2440 | 2440 | 2438-2441 |  | she raises her head to the rock on 'LOOKED' (eyes first 8 f, latched, no overshoot) |
| 27 |  | None |  | free | 2640 | 2640 | 2639-2641 |  | she tilts her head a little in the silence, still looking up (latched, no overshoot; the Director's 2640) |
| 28 | didn't | 2726 | 2724 | beat | 2723 | 2723 | 2723-2724 |  | PRIVATE face latched on 'DID-n't' (no overshoot); then nothing but breathing |
| 29 |  | None |  | free | 2810 | 2810 | 2809-2811 |  | the anticipation: jaws widest, head back (latched, 4 f before the strike) |
| 29 | ate | 2816 | 2816 | beat | 2814 | 2814 | 2813-2816 |  | THE STRIKE latched on 'ATE' (2 f before the vowel 2816): jaws clamped on her; no overshoot, no bump, no shake |
| 29 | ate | 2816 | 2816 | beat | 2814 | 2814 | 2813-2816 |  | Goldie in his jaws, the same frame |
| 29 | ate | 2816 | 2816 | beat | 2814 | 2814 | 2813-2816 |  | the feather burst + the blood spatter, new drawings latched on the strike frame (no blend, no growing) |
| 30 |  | None |  | free | 2891 | 2891 | 2890-2892 |  | her golden feather lands on top of the pile (drawn path keyed every frame, no pop); back_pile13 latched on the landing frame |
| 31 | crawled | 2988 |  | beat | 2987 | 2987 | 2985-2988 |  | the next stride latched on 'CRAWLED' (no overshoot); a fern bends over the dead garland (12 f) |
| 33 | next | 3153 | 3152 | beat | 3150 | 3150 | 3150-3152 |  | the new speckled grey hen looks up and fluffs, admiring, on 'NEXT' (latched, no overshoot) |
| 34 | chicken. | 3206 |  | gag | 3205 | 3205 | 3203-3206 | G6b | G6b: the lifeguard scan left in 4 drawings on fours from 3193 (the lead's 'about 3191'), the head fully left 1 f before 'CHICK-en' (3206); no overshoot |
| 34 |  | None |  | free | 3241 | 3241 | 3240-3242 |  | after 20 f at the left, the scan right (4 drawings on fours 3229-3241); hold into the breath before 'Psychologists' |
| 35 | name | 3352 | 3352 | beat | 3351 | 3351 | 3349-3352 |  | the street lamp behind the wall comes on (latched state, warm pool eased 14 f) |
| 36 | blindness. | 3468 | 3465 | beat | 3465 | 3465 | 3465-3465 |  | YOU closes her eyes and leans her head on his arm on 'BLIND-ness' (latched, no overshoot) |
| 36 |  | None |  | free | 3432 | 3432 | 3431-3433 |  | source tag 'Freyd, 1996' slides in from the left edge (10 f, out_cubic) from the lead's frame 3422 |
| 37 |  | None |  | free | 3552 | 3552 | 3551-3553 |  | source tag 'Freyd & Birrell, 2013' slides in from the left edge (10 f, out_cubic) from the lead's frame 3542 |
| 38 | safe, | 3651 |  | beat | 3650 | 3650 | 3648-3651 |  | she tucks closer under the umbrella, smiling up, on 'SAFE' (latched, no overshoot) |
| 39 | see | 3745 |  | beat | 3744 | 3744 | 3742-3745 |  | the lizard shadow's tail enters the lit wall behind her on 'SEE' and slides past (30 f in_out); she does not turn |
| 40 | hurting | 3815 | 3805 | beat | 3814 | 3814 | 3812-3815 |  | the lizard shadow's head lowers over her shadow on 'HURT-ing' (latched, no overshoot) |
| 41 | homes, | 3919 | 3909 | beat | 3918 | 3918 | 3916-3919 |  | the lamp inside comes on and the lizard's shadow lands on the curtain on 'HOMES' (latched light state + shadow drawing, glow 14 f) |
| 41 |  | None |  | free | 3919 | 3919 | 3918-3920 |  | source tag 'Smith & Freyd, 2014' slides in from the left edge (10 f, out_cubic) from the lead's frame 3909 |
| 43 | countries. | 4077 | 4069 | beat | 4076 | 4076 | 4074-4077 |  | the floodlights below come on and the lizard's shadow stretches up the columns on 'COUN-tries' (latched light state + shadow, glow 14 f) |
| 44 | fight | 4201 | 4200 | beat | 4199 | 4199 | 4198-4200 |  | one slow blink on 'FIGHT': the nictitating membrane sweeps across the eye (6 f in, 3 held, 8 f out); nothing else moves |
| 45 | believe | 4323 |  | beat | 4322 | 4322 | 4320-4323 |  | one hen tucks in against his tail to sleep on 'be-LIEVE' (latched, no overshoot) |
| 47 | safety, | 4509 | 4508 | beat | 4507 | 4507 | 4506-4508 |  | a red-brown feather drifts down (20 f path) and settles in the new hollow on 'SAFE-ty' (latched pile 1) |
| 47 |  | None |  | free | 4451 | 4451 | 4450-4452 |  | source tag 'Stark, 2007' slides in from the left edge (10 f, out_cubic) from the lead's frame 4441 |
| 48 | freedom, | 4567 | 4566 | beat | 4565 | 4565 | 4564-4566 |  | the gate swings shut on its own and the latch drops on 'FREE-dom' (swinging 4 f before, shut on the beat; latched, no bounce) |
| 49 | self-worth, | 4635 | 4635 | beat | 4634 | 4634 | 4632-4635 |  | ripples break the reflection on 'SELF' (4620) and on 'WORTH' it is gone while she still drinks (two latched water states, no fade) |
| 50 | looks | 4731 |  | beat | 4730 | 4730 | 4728-4731 |  | his eye opens on 'LOOKS' (latched) and slides across the flock (10 f in_out); nobody looks back |
| 51 | run | 4815 | 4814 | beat | 4813 | 4813 | 4812-4814 |  | she runs toward the rock on 'RUN' (latched run drawing, then an ease-in slide off frame right) |
| 52 | help. | 4873 |  | beat | 4872 | 4872 | 4870-4873 |  | he lifts his head over her, chin up, on 'HELP' (latched, no overshoot) |
| 53 | looked | 5001 |  | beat | 5000 | 5000 | 4998-5001 |  | he raises his head on the rock, chin high, on 'LOOKED' (latched, no overshoot) |
| 54 | rock. | 5084 | 5081 | beat | 5081 | 5081 | 5081-5081 |  | the first cold light catches the pile's feather edges on 'ROCK' (latched state, glint eased 14 f) |
| 55 | you | 5193 | 5183 | beat | 5192 | 5192 | 5190-5193 |  | his eyes slide slowly to the lens (10 f in_out) and rest there 1 f before 'YOU' (5193); the head still |
| 55 | will. | 5207 |  | beat | 5206 | 5206 | 5204-5207 |  | the head turn lands 1 f before 'WILL' (5207): 4 turn drawings spaced 2-2-3-3-4 f (slowing into the look), then held: no blink, no tongue, breath only |
