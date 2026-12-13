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
