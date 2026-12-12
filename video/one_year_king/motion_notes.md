# one_year_king: motion notes for the Choreographer (from the Director)

Director, 2026-12-11, written by `work/director_shotlist_full.py` from `shotlist_full.json`. You write `beats_full.json` (read by `build/timeline.py`; models: video/two_frogs/beats_full.json) and your own motion notes for the Artists. Global frames at 60 fps; voice v1 locked (6488 frames, end card from 6286).

## Rules for this video

- Jokes land 1 frame after the stressed word (lead rule): every gag beat is word frame + 1 unless noted (2: 'become' +16 = its vowel; 7: 'one' +15 = its vowel; 33: 'understood' +27 = its vowel; 39: 'walked' +7 = its vowel; 40: 'smiling' +26 = its vowel).
- agents/REFERENCE_MOTION_RULES.md: pose and face changes are 1-2 frame drawing swaps with a small overshoot and a 4-8 f settle; glances 10-12 f eased with the eyes leading the head by 3 f; edge entrances eased 10-14 f.
- The locked camera never moves (zoom 1.0 -> 1.0). In 16 the king changes by 1-frame swaps (figure under 25 % of frame height: allowed).
- The Year Glass: a flip is 2 drawings over 8 f (tilted, upright/inverted); the sand thread loops on twos; the last grain falls in 8 f; the level changes only on beats or by the time-lapse ramp (34).
- Big changes are new drawings on cuts (kneel, sit, lie, horizontal cling, asleep in a pie, standing in the bow).
- Hankies: up in a 30 f ripple left to right (36), down in a 40 f ripple (40).
- Hard cuts only; no whips, spins, shakes or freezes. Camera: slow push or pull 3-6 % over a shot, directions alternating as listed; locked in every runner shot.
- Sincere zone (44-59): no bounce, no pop, no overshoot; swaps settle softly (8 f).

## The beats and frames, shot by shot

Every beat below is already anchored to its word in words.json (index i) and placed at word frame + offset. Window per shot: no beat in the first 15 f after the cut or the last 24 f before the next cut (the generator checks it). `set` = the drawing the Artist swaps to on that beat; you own the frames either side (wind-up, overshoot, settle).

### Shot 1  f0-73 (1.23 s)  LOW OVER THE DOUGH: a baker mid-knead, close, and a gold glint entering at the top edge

- Words: "In one kingdom,"
- Camera: slow push 1.00 -> 1.05 about [520, 640] (push 5 % toward his face)
- Actors at the cut: k1 = `baker_knead_34L` (cap, apron, ball hands in dough); crown = `offscreen_top`
- **f22** (i3 'kingdom,' f22 +0) [edge] the crown's glint slides down from the top edge into the light shaft (eased 12 f)  -> set crown=`descending_top`
- Notes: Knead loop on twos (press, roll); the glint eases down 12 f; nothing in the last 24 f.

### Shot 2  f74-184 (1.85 s)  LOW FROM THE TABLE EDGE, the other side: the crown lands on his head, a puff of flour

- Words: "anyone could become king."
- Camera: slow pull 1.04 -> 1.00 about [560, 700] (pull 4 %)
- Actors at the cut: k1 = `baker_knead_34R`; crown = `falling`
- **f132** (i6 'become' f116 +16) [swap] the crown lands (6 f fall, 2 f squash), flour puff bursts; K1 freezes, eyes roll up (on the vowel of 'become')  -> set k1=`baker_frozen_eyesup`, crown=`on_head`
- Notes: Fall 6 f, squash 2 f, flour puff 10 f out then hangs; freeze 20 f; eyes roll 10 f.

### Shot 3  f185-313 (2.15 s)  TRACKING ALONG THE PORTRAIT GALLERY: huge gilded portraits of kings, every one painted mid-sob

- Words: "But no king ever smiled on his"
- Camera: track 1.00 -> 1.00 about [540, 760] (track left to right along the wall 9 px/f, constant)
- Actors at the cut: portraits = `k2_k3_k4_sobbing` (three painted canvases)
- **f244** (i11 'ever' f243 +1) [camera] the second portrait (K3) centres
- Notes: Constant track; the frames are rigid; nothing else moves.

### Shot 4  f314-411 (1.63 s)  THE END OF THE ROW, head-on to the last frame: an empty gilded frame and the deadpan painter beside it

- Words: "last day."
- Camera: slow push 1.00 -> 1.04 about [620, 700] (push 4 % (the track's motion settles into it))
- Actors at the cut: painter = `deadpan_palette`; frame = `empty`
- **f337** (i16 'day.' f336 +1) [swap] the painter lifts the loaded brush a little and glances at the empty canvas (eyes first)  -> set painter=`brush_up_glance`
- Notes: Brush lift 10 f, glance eyes-first 10 f; hold.

### Shot 5  f412-500 (1.48 s)  LOW CLOSE BESIDE THE YEAR GLASS: the timekeeper's deadpan face next to the giant hourglass

- Words: "The rule was simple."
- Camera: slow pull 1.04 -> 1.00 about [600, 640] (pull 4 %)
- Actors at the cut: timekeeper = `hand_on_glass_34R`; glass = `full_upper_close`
- no beat: the picture is complete at the cut
- Notes: Breathing, one slow blink.

### Shot 6  f501-653 (2.55 s)  LOW FROM THE FOOT OF THE DAIS: a guard's ball hands lift the crown off a sobbing old king and plant it on the beaming baker

- Words: "Every year, a new king was chosen."
- Camera: slow push 1.00 -> 1.04 about [540, 640] (push 4 %)
- Actors at the cut: k3 = `sob_beard_34R`; k1 = `robe_waiting_34L`; guard = `arm_from_top` (head visible top right); crown = `on_k3`
- **f553** (i24 'new' f552 +1) [move] the guard's ball hand lifts the crown off K3 (eased 12 f); K3 sobs harder  -> set crown=`lifted`
- **f603** (i27 'chosen.' f602 +1) [swap] the crown is on K1, rocking; K1 whoops, arms up  -> set crown=`on_k1`, k1=`whoop`
- Notes: Lift eased 12 f; the plant 2 f swap with a 6 f rock settle; whoop 2 f swap.

### Shot 7  f654-818 (2.75 s)  LOCKED THRONE-ROOM CAMERA (R0): the timekeeper flips the glass; the new king is already holding his cup out for wine

- Words: "For one year, he could have anything he wanted."
- Camera: locked 1.00 -> 1.00 about [540, 960] (LOCKED: never moves (deadpan/counter rule))
- Actors at the cut: k1 = `throne_34R` (seated); timekeeper = `flip_tilt`; glass = `tilted`; servant = `pour_jug`
- **f678** (i29 'one' f663 +15) [swap] the timekeeper flips the glass: tilted drawing, upright drawing (2 drawings over 8 f); sand starts  -> set timekeeper=`flip_upright`, glass=`full_running`
- **f740** (i34 'anything' f739 +1) [swap] K1 holds the goblet out sideways, eyes on the servant's jug; wine pours  -> set k1=`throne_goblet_out`
- Notes: Flip 2 drawings 8 f; sand thread loops; K1's arm 2 f swap; wine pour loop.

### Shot 8  f819-891 (1.22 s)  LOW CLOSE ON THE THRONE: gold chains pile on him, then a drumstick the size of his arm

- Words: "Gold, feasts,"
- Camera: slow push 1.00 -> 1.04 about [520, 660] (push 4 %)
- Actors at the cut: k1 = `chains_bowed_34L`; servant = `arm_from_top`
- **f845** (i38 'feasts,' f844 +1) [swap] a drumstick as big as his arm is put into his ball hand; he beams  -> set k1=`chains_drumstick`
- Notes: Chain lowers on the cut's held drawing; drumstick 2 f swap; head bob 6 f.

### Shot 9  f892-1024 (2.22 s)  HIGH THREE-QUARTER OVER THE THRONE: a servant offers a palace model, then six servants crowd in around him

- Words: "palaces, servants."
- Camera: slow pull 1.04 -> 1.00 about [540, 720] (pull 4 %)
- Actors at the cut: k1 = `throne_point_up`; servants = `one_with_palace`
- **f941** (i40 'servants.' f940 +1) [swap] six servants crowd in from every edge (eased 10 f): fan, grape, goblet; K1 beams  -> set servants=`crowd_in`
- Notes: Servants slide in 10 f eased, staggered 3 f; fan loop on twos.

### Shot 10  f1025-1109 (1.42 s)  LOCKED THRONE-ROOM CAMERA (R1): the last grain falls; K1's goblet stops at his lips

- Words: "But on his last day,"
- Camera: locked 1.00 -> 1.00 about [540, 960] (LOCKED)
- Actors at the cut: k1 = `throne_sip`; timekeeper = `stand`; glass = `one_grain`
- **f1074** (i45 'day,' f1073 +1) [swap] the last grain drops (8 f); K1's eyes slide to the glass and the goblet freezes at his lips  -> set glass=`empty`, k1=`throne_frozen_sip`
- Notes: Grain fall 8 f; eyes 10 f; freeze; hold to the cut.

### Shot 11  f1110-1209 (1.67 s)  BIRD'S-EYE STRAIGHT DOWN ON THE SEA AT DUSK: a tiny boat on a huge sea, its wake pointing back to the kingdom

- Words: "a boat took him across the sea"
- Camera: slow push 1.00 -> 1.05 about [540, 900] (push 5 % toward the boat)
- Actors at the cut: boat = `rowing_away`; boatman = `row_wide`; k1 = `boat_hunched_cry`
- **f1162** (i50 'across' f1161 +1) [swap] K1 wails, head back, tears spray sideways (still small, a silhouette change)  -> set k1=`boat_wail`
- Notes: Rowing loop (3 drawings on threes); swells drift; wail 2 f swap.

### Shot 12  f1210-1325 (1.93 s)  LOW FROM THE WATERLINE: the black jungle island looms over the bow, K1 facing us, his head turned toward it

- Words: "to a wild jungle island"
- Camera: slow push 1.00 -> 1.04 about [540, 700] (push 4 % toward the jungle)
- Actors at the cut: k1 = `bow_lookback_34`; island = `wild`
- no beat: the picture is complete at the cut
- Notes: Boat bob 2 px on a slow sine; vines sway.

### Shot 13  f1326-1441 (1.93 s)  CLOSE AT THE JUNGLE'S EDGE AT NIGHT: K1 alone tips his goblet, one last drop falls; two pairs of eyes blink in the leaves

- Words: "and left him there alone."
- Camera: slow push 1.00 -> 1.04 about [480, 760] (push 4 %)
- Actors at the cut: k1 = `beach_goblet_34L`; eyes = `blink_loop` (two pairs, slow blinks); drop = `in_goblet`
- **f1387** (i62 'alone.' f1386 +1) [swap] he tips the goblet upside down: one drop falls out  -> set k1=`goblet_tip`, drop=`fall`
- Notes: Tip 2 f swap, drop falls 10 f; eye blinks on a 50 f loop.

### Shot 14  f1442-1518 (1.28 s)  WIDE FROM THE SEA AT NIGHT: the island a black shape, the empty boat rowing away from it

- Words: "No one who went there"
- Camera: slow pull 1.03 -> 1.00 about [540, 900] (pull 3 %)
- Actors at the cut: boat = `toward_lens` (bow empty); boatman = `row_toward`
- no beat: the picture is complete at the cut
- Notes: Oars loop slowly; water drift.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 15  f1519-1637 (1.98 s)  CLOSE IN THE BOAT: the boatman rows home alone, the lantern on his kind tired face, the bow seat empty

- Words: "ever came back."
- Camera: slow push 1.00 -> 1.03 about [600, 680] (push 3 %)
- Actors at the cut: boatman = `row_34R_close`; hankies = `stack`
- no beat: the picture is complete at the cut
- Notes: Row loop slow; lantern sway 1 px.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 16  f1638-1786 (2.48 s)  LOCKED THRONE-ROOM CAMERA (R2): the same frame, three different kings in the identical party pose

- Words: "So, every king did the same thing."
- Camera: locked 1.00 -> 1.00 about [540, 960] (LOCKED)
- Actors at the cut: king = `k2_party_up` (seated, goblet up); timekeeper = `stand`; glass = `level_80`
- **f1687** (i73 'king' f1686 +1) [swap] 1-frame swap: K2 -> K3 in the same pose; glass level changes  -> set king=`k3_party_up`, glass=`level_60`
- **f1724** (i76 'same' f1723 +1) [swap] 1-frame swap: K3 -> K4 in the same pose  -> set king=`k4_party_up`, glass=`level_30`
- Notes: Hard 1-frame swaps on the beats; nothing eases.

### Shot 17  f1787-1885 (1.65 s)  LOW PROFILE-THREE-QUARTER AT THE TABLE: K2 drains the goblet in one long tilt, neck stretched

- Words: "He spent the whole year drinking,"
- Camera: slow push 1.00 -> 1.04 about [560, 600] (push 4 %)
- Actors at the cut: k2 = `goblet_raise_34R`
- **f1855** (i83 'drinking,' f1854 +1) [swap] the long tilt: goblet vertical, neck stretched, gulp  -> set k2=`gulp_tilt`
- Notes: 2 f swap to the tilt; gulp bulge loop on fours.

### Shot 18  f1886-1950 (1.08 s)  TOP-DOWN ON THE TABLE: K3 asleep face-down in a giant pie, crown tipped into it

- Words: "feasting, and"
- Camera: slow pull 1.04 -> 1.00 about [540, 760] (pull 4 %)
- Actors at the cut: k3 = `pie_asleep_top`
- no beat: the picture is complete at the cut
- Notes: Snore: beard rises and falls on a 40 f loop.

### Shot 19  f1951-2001 (0.85 s)  LOW FULL FIGURE ON THE TABLE: K4 dances on the feast table, crown over one eye

- Words: "partying,"
- Camera: slow push 1.00 -> 1.03 about [520, 700] (push 3 %)
- Actors at the cut: k4 = `table_dance_34L` (full figure)
- no beat: the picture is complete at the cut
- Notes: Dance loop of 2 drawings on fours.

### Shot 20  f2002-2143 (2.37 s)  LOCKED THRONE-ROOM CAMERA (R3): K4 flips the glass upside down; the timekeeper flips it straight back without looking

- Words: "trying not to think about the end."
- Camera: locked 1.00 -> 1.00 about [540, 960] (LOCKED)
- Actors at the cut: k4 = `at_glass_sly`; timekeeper = `stand_eyes_down`; glass = `low_upright`
- **f2043** (i90 'think' f2042 +1) [swap] K4 flips the glass upside down (2 drawings) and raises a toast to himself  -> set glass=`flipped`, k4=`toast_self`
- **f2084** (i93 'end.' f2083 +1) [swap] the timekeeper, not looking up, flips it straight back (2 drawings); K4's toast freezes  -> set glass=`low_upright`, timekeeper=`flip_back_nolook`, k4=`toast_frozen`
- Notes: Each flip 2 drawings over 8 f; hold the frozen toast to the cut (P1 pause).

### Shot 21  f2144-2218 (1.25 s)  CLOSE ON K4 AT THE THRONE: the shadows of two guards fall over him from the left; his smile drops

- Words: "And when the day came,"
- Camera: slow push 1.00 -> 1.05 about [640, 660] (push 5 %)
- Actors at the cut: k4 = `throne_smug_34L`; guards = `shadows_only`
- **f2179** (i98 'came,' f2178 +1) [swap] his smile drops; the guards' faces arrive at the left edge, sorry brows  -> set k4=`smile_drop`, guards=`enter_left`
- Notes: Shadows slide 14 f eased; face swap 2 f.

### Shot 22  f2219-2338 (2.00 s)  LOCKED THRONE-ROOM CAMERA (R4): two sorry guards lift K4 level like a plank; he hugs the glass with arms and legs

- Words: "he was dragged to the boat, crying,"
- Camera: locked 1.00 -> 1.00 about [540, 960] (LOCKED)
- Actors at the cut: k4 = `cling_horizontal`; guards = `plank_lift_lean`; timekeeper = `steady_glass`; glass = `empty`
- **f2308** (i105 'crying,' f2307 +1) [swap] K4's mouth opens to a big square wail, tears fly  -> set k4=`cling_wail`
- Notes: Guards' lean loop (small tug, 2 drawings on sixes); wail 2 f swap; tears.

### Shot 23  f2339-2481 (2.38 s)  LOW FROM THE WATER AT THE QUAY STEPS: K4 on his knees holds out his goblet for one more; the boatman already holds out a hanky

- Words: "and begging to stay."
- Camera: slow push 1.00 -> 1.04 about [540, 680] (push 4 %)
- Actors at the cut: k4 = `kneel_beg_34R`; boatman = `stand_hanky`; hankies = `stack`
- **f2398** (i109 'stay.' f2397 +1) [swap] the boatman holds the hanky a little closer, a small kind nod  -> set boatman=`hanky_offer_nod`
- Notes: Nod 8 f; K4's goblet tremble loop.

### Shot 24  f2482-2540 (0.98 s)  WIDE FROM THE THRONE END (the reverse view): the great doors open on dawn and one slim young man stands in the light

- Words: "Then one year,"
- Camera: slow push 1.00 -> 1.05 about [540, 760] (push 5 % toward him)
- Actors at the cut: young_king = `doorway_small_34`
- no beat: the picture is complete at the cut
- Notes: Cloak sways; the servants' bow 12 f.

### Shot 25  f2541-2671 (2.18 s)  EYE LEVEL, SIDE OF THE DAIS: the big crown slides down to his nose; he sets it on a cushion and wears a plain circlet

- Words: "a quiet young man was crowned."
- Camera: slow pull 1.04 -> 1.00 about [560, 660] (pull 4 %)
- Actors at the cut: young_king = `crowned_big_34L`; timekeeper = `arm_from_top`
- **f2572** (i115 'young' f2571 +1) [swap] the big crown slides down to his nose  -> set young_king=`crown_on_nose`
- **f2622** (i118 'crowned.' f2621 +1) [swap] he holds the big crown on a cushion and wears the plain circlet; small smile  -> set young_king=`circlet_cushion`
- Notes: Slide 6 f; swap 2 f; smile settles 6 f.

### Shot 26  f2672-2768 (1.62 s)  LOCKED THRONE-ROOM CAMERA (R5): the timekeeper flips the glass; the young king turns on the throne to watch the first grain

- Words: "And from his very first day,"
- Camera: locked 1.00 -> 1.00 about [540, 960] (LOCKED)
- Actors at the cut: young_king = `throne_34R`; timekeeper = `flip_tilt`; glass = `tilted`
- **f2721** (i123 'first' f2720 +1) [swap] flip (2 drawings) and the young king turns to watch the first grain  -> set glass=`full_running`, timekeeper=`flip_upright`, young_king=`throne_turn_to_glass`
- Notes: Flip 2 drawings 8 f; the turn is a 2 f swap with a 6 f settle.

### Shot 27  f2769-2901 (2.22 s)  CLOSE THROUGH THE GLASS'S FRAME: his face lit by the falling sand; he sets the goblet down untouched

- Words: "he did something strange."
- Camera: slow push 1.00 -> 1.04 about [620, 660] (push 4 %)
- Actors at the cut: young_king = `throne_watch_34R`; timekeeper = `edge_brow`
- **f2808** (i128 'strange.' f2807 +1) [swap] he sets the goblet down untouched on the throne arm  -> set young_king=`goblet_down`
- Notes: Goblet down 12 f; brow 8 f.

### Shot 28  f2902-3033 (2.20 s)  ACROSS THE FEAST TABLE: three servants present a pile of food taller than they are; he takes one grape

- Words: "He barely touched the feasts."
- Camera: slow pull 1.04 -> 1.00 about [540, 620] (pull 4 %)
- Actors at the cut: young_king = `reach_grape_34L`; servants = `present_pile`
- **f2932** (i131 'touched' f2931 +1) [swap] he holds up one grape, a small nod  -> set young_king=`one_grape_nod`
- **f2976** (i133 'feasts.' f2975 +1) [swap] the servants look at each other, then at the pile  -> set servants=`exchange_look`
- Notes: Grape pick 2 f; servants' heads turn 10 f.

### Shot 29  f3034-3139 (1.77 s)  LOCKED THRONE-ROOM CAMERA (R6), first light: he walks past the glass, glances at it, picks up his plan and goes

- Words: "Instead, every morning,"
- Camera: locked 1.00 -> 1.00 about [540, 960] (LOCKED)
- Actors at the cut: young_king = `walk_in_34R`; timekeeper = `doze_stand`; glass = `level_95`
- **f3102** (i136 'morning,' f3101 +1) [swap] he glances up at the glass and takes the plan  -> set young_king=`walk_glance_plan`
- Notes: Walk cycle 2 drawings on sixes; glance 10 f.

### Shot 30  f3140-3279 (2.33 s)  LOW AT THE GANGPLANK AT DAWN: builders, then farmers, step past him into the boats

- Words: "he quietly sent builders, farmers, and"
- Camera: slow push 1.00 -> 1.04 about [540, 640] (push 4 %)
- Actors at the cut: young_king = `plan_send_34L`; worker = `builder_step`
- **f3195** (i140 'builders,' f3194 +1) [swap] the builder nods and tips his hammer  -> set worker=`builder_nod`
- **f3226** (i141 'farmers,' f3225 +1) [swap] the farmer with hoe and seed sack steps on, tipping his hat  -> set worker=`farmer_tip`
- Notes: Each worker swap 2 f with a 6 f settle; his nod 8 f.

### Shot 31  f3280-3368 (1.48 s)  HIGH OVER THE LOADED BOAT: a boat full of workers, baskets and ladders, pushing off

- Words: "workers across the sea"
- Camera: slow pull 1.03 -> 1.00 about [540, 860] (pull 3 %)
- Actors at the cut: boat = `loaded_workers`; young_king = `edge_wave`
- no beat: the picture is complete at the cut
- Notes: Oars loop; waves 2 drawings on sixes.

### Shot 32  f3369-3441 (1.22 s)  FROM INSIDE THE HALL DOORS: courtiers asleep where they fell in the near foreground; beyond, a line of boats heads for the island

- Words: "to that island."
- Camera: slow push 1.00 -> 1.04 about [540, 640] (push 4 % toward the boats)
- Actors at the cut: courtiers = `asleep_near`; boats = `line_crossing`
- no beat: the picture is complete at the cut
- Notes: Snore loop; boats drift.

### Shot 33  f3442-3569 (2.13 s)  LOW UNDER THE BALCONY ARCH: three courtiers watch the boats go; the adviser leans in with one eye squinted

- Words: "No one understood."
- Camera: slow push 1.00 -> 1.05 about [540, 640] (push 5 %)
- Actors at the cut: adviser = `watch_34L`; courtiers = `watch`
- **f3491** (i152 'understood.' f3464 +27) [swap] the adviser leans in and squints; the other two tilt their heads in sync  -> set adviser=`squint_lean`, courtiers=`tilt_sync`
- Notes: Lean 2 f swap + 6 f settle; tilts 10 f in sync; hold through the P2 pause.

### Shot 34  f3570-3691 (2.03 s)  LOCKED THRONE-ROOM CAMERA (R7), time-lapse: the empty throne, the sand pouring, the island in the window gets smoke, then lights

- Words: "And the year went by."
- Camera: locked 1.00 -> 1.00 about [540, 960] (LOCKED)
- Actors at the cut: timekeeper = `stand`; glass = `level_80`; window = `island_wild`
- **f3601** (i156 'went' f3600 +1) [swap] the island in the window gets smoke threads; the sand drops a step  -> set window=`island_smoke`, glass=`level_40`
- **f3628** (i157 'by.' f3627 +1) [swap] warm lamp dots on the island; the timekeeper glances at the window  -> set window=`island_lights`, glass=`level_05`, timekeeper=`glance_window`
- Notes: Light cycle over the whole shot (a grade ramp); swaps on the beats.

### Shot 35  f3692-3764 (1.22 s)  AT THE WATERLINE BY THE STEPS: the boatman ties up, his hanky stack ready on the bench

- Words: "On his last day,"
- Camera: slow push 1.00 -> 1.04 about [600, 680] (push 4 %)
- Actors at the cut: boatman = `tie_rope_34R`; hankies = `stack`
- no beat: the picture is complete at the cut
- Notes: Rope tie loop.

### Shot 36  f3765-3898 (2.23 s)  HIGH WIDE OVER THE SHORE: the whole kingdom crowds the quay; every hand raises a white handkerchief

- Words: "the whole kingdom gathered at the shore,"
- Camera: slow pull 1.03 -> 1.00 about [540, 760] (pull 3 %)
- Actors at the cut: crowd = `rows_hankies_down`; boat = `at_steps`
- **f3861** (i168 'shore,' f3860 +1) [swap] hankies up in a ripple across the crowd (left to right over 30 f)  -> set crowd=`hankies_up`
- Notes: Ripple 30 f left to right.

### Shot 37  f3899-3985 (1.45 s)  EYE LEVEL IN THE FRONT ROW: an old woman already sobbing; the two guards stretch and test-pull the empty air

- Words: "waiting for him to break down"
- Camera: slow push 1.00 -> 1.04 about [540, 640] (push 4 %)
- Actors at the cut: old_woman = `sob_hanky_34R`; guards = `stretch`
- **f3953** (i173 'break' f3952 +1) [swap] the guards test-pull the empty air  -> set guards=`test_pull`
- Notes: Stretch loop; test-pull 2 drawings 8 f.

### Shot 38  f3986-4103 (1.97 s)  LOCKED THRONE-ROOM CAMERA (payoff): the empty hall, one shaft of light, the last grain falls - R1's drawing

- Words: "like every king before him."
- Camera: locked 1.00 -> 1.00 about [540, 960] (LOCKED)
- Actors at the cut: timekeeper = `stand`; glass = `one_grain`
- **f4038** (i178 'before' f4037 +1) [swap] the last grain drops (10's drawing)  -> set glass=`empty`
- Notes: Grain 8 f; hold.

### Shot 39  f4104-4196 (1.55 s)  CUT-IN, EYE LEVEL: the timekeeper's face in the shaft; for the first time he looks up toward the door, and the corners of his mouth lift

- Words: "But he walked to the boat,"
- Camera: slow push 1.00 -> 1.03 about [560, 680] (push 3 %)
- Actors at the cut: timekeeper = `close_deadpan_34L`
- **f4123** (i182 'walked' f4116 +7) [swap] his eyes open and look up toward the door (eyes lead 3 f)  -> set timekeeper=`eyes_up_door`
- **f4149** (i185 'boat,' f4148 +1) [swap] the corners of his mouth lift  -> set timekeeper=`smile_small`
- Notes: Eyes 10 f; mouth 2 f swap + 6 f settle; hold.

### Shot 40  f4197-4300 (1.73 s)  LOW ON THE QUAY: he walks toward us smiling, a bundle on his shoulder; behind him every raised hanky lowers in a ripple

- Words: "smiling."
- Camera: slow pull 1.04 -> 1.00 about [540, 640] (pull 4 % as he walks in)
- Actors at the cut: young_king = `walk_smile_bundle`; crowd = `hankies_up`; guards = `reaching`
- **f4223** (i186 'smiling.' f4197 +26) [swap] the hankies lower in a ripple (40 f) and the guards' hands drop  -> set crowd=`hankies_down_ripple`, guards=`hands_drop`
- Notes: Walk cycle toward lens (scale 1.0->1.04); ripple 40 f; hold through P3.

### Shot 41  f4301-4369 (1.15 s)  HIGH WIDE OVER THE BOAT LEAVING THE QUAY: the boat small on a sunrise sea, the crowd tiny on the shore

- Words: "The boatman asked,"
- Camera: slow push 1.00 -> 1.04 about [540, 860] (push 4 %)
- Actors at the cut: boat = `leaving`; boatman = `row_turn_head`; young_king = `bow_seated`
- no beat: the picture is complete at the cut
- Notes: Rowing loop.

### Shot 42  f4370-4513 (2.40 s)  IN THE BOAT, TWO IN DEPTH: the boatman near, puzzled, holds out the folded hanky; the young king behind, smiling

- Words: "every king cried on this day."
- Camera: slow push 1.00 -> 1.04 about [540, 620] (push 4 %)
- Actors at the cut: boatman = `turned_puzzled`; young_king = `bow_smile_34L`
- **f4409** (i192 'cried' f4408 +1) [swap] the boatman holds out the folded hanky  -> set boatman=`hanky_offer`
- Notes: Hanky offer 2 f swap + settle; oar rests.

### Shot 43  f4514-4628 (1.92 s)  LOW CLOSE ON THE BOATMAN as he asks; the young king's ball hands come in and gently push the hanky back to him

- Words: "Why are you smiling?"
- Camera: slow push 1.00 -> 1.03 about [540, 640] (push 3 %)
- Actors at the cut: boatman = `ask_34R`; yk_hands = `offscreen_right` (sleeves)
- **f4542** (i199 'smiling?' f4541 +1) [swap] the young king's ball hands fold the boatman's hand back over the hanky; the boatman looks down at it  -> set boatman=`hanky_pushed_back`, yk_hands=`fold_back`
- Notes: Hands enter eased 12 f; boatman's look down 10 f.

### Shot 44  f4629-4704 (1.27 s)  CLOSE ON THE YOUNG KING IN THE BOW, the sunrise behind him

- Words: "The young king said,"
- Camera: slow push 1.00 -> 1.03 about [520, 660] (push 3 %)
- Actors at the cut: young_king = `bow_close_warm`
- no beat: the picture is complete at the cut
- Notes: Mouth moves on his words; breathing.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 45  f4705-4832 (2.13 s)  PROFILE AT THE STERN: he looks back at the palace, small and gold on its hill across the water

- Words: "because while they enjoyed the palace,"
- Camera: slow pull 1.03 -> 1.00 about [540, 660] (pull 3 %)
- Actors at the cut: young_king = `profile_look_back`
- **f4782** (i209 'palace,' f4781 +1) [swap] his eyes soften and lower a little  -> set young_king=`profile_soft`
- Notes: Eyes 10 f.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 46  f4833-4952 (2.00 s)  LOW FROM THE WATER AHEAD OF THE BOW: the island rises ahead in the sunrise, and the sun clears the hill to light a new small palace

- Words: "I built a new one."
- Camera: slow push 1.00 -> 1.06 about [540, 600] (push 6 % toward the palace (the one fast-ish move, still under 10 %/s))
- Actors at the cut: island = `built_backlit`; young_king = `bow_standing_34R`
- **f4852** (i211 'built' f4851 +1) [light] the sun clears the hill: light floods the slopes and the palace  -> set island=`sunlit`
- Notes: Light ramp 30 f on the beat.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 47  f4953-5078 (2.10 s)  12's CAMERA AGAIN, LOW FROM THE WATERLINE: where the black jungle loomed, farms and homes in the sun; he faces us, smiling

- Words: "That island isn't a jungle anymore."
- Camera: slow push 1.00 -> 1.04 about [540, 700] (push 4 % (as 12))
- Actors at the cut: young_king = `bow_lookback_34`; island = `built`
- **f5022** (i220 'anymore.' f5021 +1) [move] birds lift off the orchard; a chimney puffs  -> set island=`birds_smoke`
- Notes: Boat bob as 12; birds 2 drawings.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 48  f5079-5159 (1.35 s)  HIGH OVER THE SLOPES: farm terraces with a farmer waving, then homes, a door opening

- Words: "It has farms, homes,"
- Camera: slow pull 1.03 -> 1.00 about [540, 700] (pull 3 %)
- Actors at the cut: farmer = `field_wave_up`; homes = `row`
- **f5125** (i224 'homes,' f5124 +1) [swap] a door opens and a woman steps out waving; smoke  -> set homes=`door_open_wave`
- Notes: Wave loop; door 10 f.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 49  f5160-5283 (2.07 s)  LOW ON THE BEACH: the people he sent wait for him, faces lit by the sunrise; on 'waiting' every arm goes up

- Words: "and people waiting for me."
- Camera: slow push 1.00 -> 1.04 about [540, 640] (push 4 %)
- Actors at the cut: people = `waiting_row`
- **f5211** (i227 'waiting' f5210 +1) [swap] every arm goes up waving  -> set people=`wave_up`
- Notes: Arms up 2 f swap staggered 2 f; wave loop.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 50  f5284-5402 (1.98 s)  THE PORTRAIT GALLERY FROM THE FAR END, QUIET: the row of sobbing kings in still morning light

- Words: "They were kings for one year."
- Camera: slow push 1.00 -> 1.03 about [540, 640] (push 3 %)
- Actors at the cut: portraits = `row_far_end`
- no beat: the picture is complete at the cut
- Notes: Light dust in the window light (no haze over faces).
- Quiet: yes (no bounce, no pop, no gag)

### Shot 51  f5403-5464 (1.03 s)  AT THE JETTY, EYE LEVEL: he steps off the boat and the builder takes both his ball hands

- Words: "I'll live well for"
- Camera: slow pull 1.03 -> 1.00 about [540, 640] (pull 3 %)
- Actors at the cut: young_king = `step_greet_34R`; builder = `take_hands_34L`
- no beat: the picture is complete at the cut
- Notes: Hands meet on the cut's drawing; a small shake loop.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 52  f5465-5585 (2.02 s)  WIDE TRUE SCALE FROM THE BEACH: the path winds up the green hill; he walks up it among his people toward the new palace

- Words: "the rest of my life."
- Camera: slow push 1.00 -> 1.04 about [540, 800] (push 4 %)
- Actors at the cut: walkers = `path_group`; island = `built`
- **f5512** (i244 'life.' f5511 +1) [light] the sun clears a cloud: the hill brightens  -> set island=`brighten`
- Notes: Walk cycle small; light ramp 24 f.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 53  f5586-5689 (1.73 s)  CLOSE AT A MODERN WINDOW: a young man today, in a slate-blue hoodie, looking out at a city sunrise

- Words: "That's life."
- Camera: slow push 1.00 -> 1.03 about [560, 700] (push 3 %)
- Actors at the cut: modern = `window_34R`
- no beat: the picture is complete at the cut
- Notes: Breathing, one blink.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 54  f5690-5791 (1.70 s)  LOW FULL FIGURE: he stands at the window, then springs off toward the door (youth, then energy)

- Words: "Your youth, your energy,"
- Camera: slow pull 1.03 -> 1.00 about [540, 700] (pull 3 %)
- Actors at the cut: modern = `stand_full_34L`
- **f5745** (i250 'energy,' f5744 +1) [swap] a new drawing: springing toward the door, bag on shoulder  -> set modern=`spring_stride`
- Notes: 2 f swap + 6 f settle.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 55  f5792-5871 (1.33 s)  HIGH OVER HIS DESK AT DUSK: the work is done, the evening open, he leans back and looks up

- Words: "your free time,"
- Camera: slow push 1.00 -> 1.03 about [540, 700] (push 3 %)
- Actors at the cut: modern = `desk_lean_back_up`
- no beat: the picture is complete at the cut
- Notes: Breathing.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 56  f5872-6000 (2.15 s)  LOCKED THRONE-ROOM CAMERA (sincere): the modern young man sits on the throne in his hoodie; beside him the Year Glass runs

- Words: "that's your one year on the throne."
- Camera: locked 1.00 -> 1.00 about [540, 960] (LOCKED)
- Actors at the cut: modern = `throne_34R` (seated (C's model, A composes)); timekeeper = `stand_kind`; glass = `full_running`; light = `shaft_off_throne`
- **f5953** (i260 'throne.' f5952 +1) [light] the light shaft settles on the throne  -> set light=`shaft_on_throne`
- Notes: Sand loop; light ramp 24 f.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 57  f6001-6128 (2.13 s)  FROM THE BALCONY AT GOLDEN HOUR: the lit palace doors; inside, a party; he stands at the threshold in the warm light

- Words: "You can spend it enjoying the palace"
- Camera: slow push 1.00 -> 1.03 about [540, 640] (push 3 %)
- Actors at the cut: modern = `balcony_34L`; party = `inside_small`
- **f6074** (i267 'palace' f6073 +1) [swap] he half turns toward the doors  -> set modern=`turn_to_doors`
- Notes: Half turn 2 f swap + settle.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 58  f6129-6194 (1.10 s)  WIDE TRUE SCALE ON THE ISLAND BEACH AT SUNRISE: the young man carries a plank among the island's builders

- Words: "or building the island"
- Camera: slow push 1.00 -> 1.03 about [540, 760] (push 3 %)
- Actors at the cut: modern = `carry_plank_34R`; builder = `work`; mason = `work`
- no beat: the picture is complete at the cut
- Notes: Walk cycle; builders' hammer loop.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 59  f6195-6285 (1.52 s)  FRAME 1's CAMERA: low over working ball hands (setting a plank), light from above; he looks up into the sunrise and smiles

- Words: "you'll have to live on."
- Camera: slow push 1.00 -> 1.04 about [520, 640] (push 4 % (as 1))
- Actors at the cut: modern = `work_plank_34L`
- **f6229** (i275 'live' f6228 +1) [swap] he looks up into the sunrise and smiles  -> set modern=`look_up_smile`
- Notes: Plank press loop; look-up 10 f; smile 2 f swap; hold to the card.
- Quiet: yes (no bounce, no pop, no gag)

### End card  f6286-6487

Card whole on its first frame (6286); nothing but the ring glint loop. No caption from 6286.

## Counts

- Cuts 59, beats 51, timed changes 110 (1.02 a second, at most 2 in one second).
