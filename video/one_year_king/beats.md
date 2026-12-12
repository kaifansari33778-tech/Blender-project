# one_year_king: beats (Choreographer, 2026-12-11)

Written by `work/choreo/make_beats_full.py` (+ `shots_beats.py`, `checks_beats.py`) -> `beats_full.json` (read by `build/timeline.py`: the default for `shotlist_full.json`, or `ONEYEAR_BEATS`). Shot list full-v1 (built on the Memer's meme_plan.md + the lead decisions of 2026-12-11); voice v1 locked; 6488 frames; end card from 6286 (no beats: the standard card). Frames are global, 60 fps. Self-check: `work/choreo/selfcheck_full.json`; swap counts: `work/choreo/swapcount.json`; peak dumps: `work/choreo/peak_dumps.json`.

## How to read st['actors'][id] (all three Artists)

- **Drawings.** `drawing` = the drawing to show; `drawing_b` + `blend` = an eased in-between: draw `lerp(params(drawing), params(drawing_b), blend)`. The params are the cast_king.draw() arguments in the table of each shot (and in `beats_full.json` shots[id].drawings): lerp `yaw`, `pitch`, `look`, the two POSES' hand points (arms travel round the shoulder), `lids`, any px offset; the `expression` (and mouth shape) changes on the frame blend crosses 0.5. `blend` runs about -0.08 (wind-up) to 1.06 (settle): extrapolate, do not clamp. `drawing == drawing_b` or `blend == 0`: draw `drawing` as it is. A pose or expression marked `NEW:` is not in cast_king yet (Artist A adds it; list below).
- **Big changes** (the crown planted, the circlet + cushion in 25, K1's wail in 11, the king swaps in 16, the stride in 54, the glass turned over) are a 1-frame change of `drawing`, sometimes with a `dy` settle (position only: no size keys anywhere).
- **The locked camera** (shots 7, 10, 16, 20, 22, 26, 29, 34, 38, 56) has one key (scale 1, cx 540, cy 960) and never moves: no drift, no shake. Every other shot has a soft drift (keys outside the shot).
- **The Year Glass**: actor `glass`, `sand` = sand left in the top bulb (0..1), `flow` 1 = the thread runs, `grain` 0..1 = the last grain falling, `rot_add` = the flip about its centre (180 deg from upright in 20; 90 deg from the `tilted` drawing, which is already on its side, in 7 and 26), then the next drawing at 0. The sand never rises except on a flip and is 0 on every last day (10, 22, 38). The whole curve is in meta.year_glass and in the table below.
- **Breath** is a dy loop (2-3 px, 100-120 f) added into `dy`; sobs and bobs are separate dy loops. **Blinks** are 3 frames shut (`blink` True), placed only on open eyes (never on frozen/surprised, crying, happy-shut or asleep faces).
- **Mouths** (`mouth`): the boatman in 42-43 ('Every king cried on this day. Why are you smiling?'), the young king in 45, 46, 47, 51, 52 ('because ... the rest of my life'). 'talk' / 'open' / 'o' = cast_king mouth 0.45 / 0.85 / 'o'; None = the expression's own mouth (closed).

## Artist A: shots 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 16, 20, 21, 22, 26, 29, 34, 38, 39, 56  (96 drawings; 13 one-frame swaps + 23 eased in-betweens)

### Shot 1  f0-73  "In one kingdom,"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| k1 | `baker_knead_34L` | K1 the baker kneading, 3/4 front-left, from low; content, lids half down | `baker`, pose `knead`, expr `calm`, yaw -30, pitch -8, lids 0.35 |
| k1 | `baker_knead_34L_press` (NEW) | same, both ball hands pressed 18 px deeper into the dough, shoulders 6 px lower (the press of the knead) | `baker`, pose `knead`, expr `calm`, yaw -30, pitch -8, hands_dy 18, lids 0.35 |
| crown | `offscreen_top` | the crown's gold glint above the top edge (not in frame) | (prop / set) |
| crown | `descending_top` | the crown's glint + its warm light shaft, coming down from the top edge (`dy` px, 0 = its rest at y ~180) | (prop / set) |

- f0 k1: OPEN mid-knead (blend loop 36 f, press <-> roll), breathing 2 px; soft push 1.00 -> 1.05
- f20 crown: 'KING-dom' (S 31): the glint slides down from the top edge 20-32 (out_cubic), hovers 3 px after

### Shot 2  f74-184  "anyone could become king."

| actor | drawing id | what | cast_king |
|---|---|---|---|
| k1 | `baker_knead_34R` | K1 kneading from the other side, 3/4 front-right, low from the table edge | `baker`, pose `knead`, expr `jolly`, yaw 30, pitch -8 |
| k1 | `baker_knead_34R_press` (NEW) | same, hands pressed into the dough (knead press) | `baker`, pose `knead`, expr `jolly`, yaw 30, pitch -8, hands_dy 18 |
| k1 | `baker_frozen_eyesup` | frozen mid-knead, eyes rolled up to the crown on his head, mouth a small o | `baker`, pose `knead`, expr `frozen`, yaw 30, pitch -8, look (0, -1) |
| crown | `falling` | the big five-point crown falling (rigid; `dy` px, 0 = on his head) | (prop / set) |
| crown | `on_head` | the crown sitting on his baker's cap, a little crooked | (prop / set) |
| flour | `puff` (NEW) | a flour puff from the impact (`puff` 0 -> 1 = burst size, then hangs and drifts up) | (prop / set) |

- f74 k1: OPEN kneading (blend loop, 2 cycles ending on the landing frame 132); soft pull 1.04 -> 1.00
- f126 crown: 'be-COME' (S 131): falls 120-131 (t squared, -560 -> -50 px; a smear on the last 4 frames if the Artist has one), lands 132 with a 6 px dip (6 f); flour puff 0 -> 1 132-142, then hangs and drifts
- f134 k1: freezes: eyes roll up 134-144 (3 % settle); still to the cut (41 f), no blink (shocked)

### Shot 3  f185-313  "But no king ever smiled on his"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| portraits | `k2_k3_k4_sobbing` | three painted canvases of K2, K3, K4 mid-sob in gilded frames (rigid; the wall moves under `pan_x`) | (prop / set) |

- f185 camera: constant track 9 px/f to the right (pan_x -531 -> 621), linear through both cuts; K3's portrait is centred on 'EV-er' (S 245) at f244 (pan_x 0); the frames are rigid, nothing else moves

### Shot 4  f314-411  "last day."

| actor | drawing id | what | cast_king |
|---|---|---|---|
| painter | `deadpan_palette` | the court painter beside the empty frame, palette in one ball hand, brush loaded blue in the other, deadpan | `NEW:painter`, pose `NEW:palette_low`, expr `deadpan`, yaw -25 |
| painter | `brush_up_glance` | same, brush lifted 40 px toward the canvas, eyes slid to the empty frame (look -1, 0) | `NEW:painter`, pose `NEW:palette_brush_up`, expr `deadpan`, yaw -25, look (-1, 0) |
| frame | `empty` | the empty gilded frame (static) | (prop / set) |

- f314 painter: OPEN deadpan beside the empty frame, breathing 2.5 px; soft push 1.00 -> 1.04 (the track settles into it)
- f326 painter: 'DAY' (S 341): wind-up (brush dips) 330-334, brush up + glance 334-342 (shortened to clear the 15 f after the cut), settle 5 % 8 f; hold 70 f
- f374 painter: blink (3 f shut)

### Shot 5  f412-500  "The rule was simple."

| actor | drawing id | what | cast_king |
|---|---|---|---|
| timekeeper | `hand_on_glass_34R` | the timekeeper close beside the glass, one ball hand on its frame, 3/4 right, deadpan (`lids` = his slow blink) | `timekeeper`, pose `steady`, expr `deadpan`, yaw 30 |
| glass | `full_upper_close` | the Year Glass close: top bulb full, thread not running (`sand` 1, `flow` 0) | (prop / set) |

- f412 all: NO BEAT. OPEN on the deadpan timekeeper by the full glass (sand 1, not running); breathing 2.5 px; one slow blink 458-475; soft pull 1.04 -> 1.00

### Shot 6  f501-653  "Every year, a new king was chosen."

| actor | drawing id | what | cast_king |
|---|---|---|---|
| k3 | `sob_beard_34R` | K3 the big beard, old, sobbing, 3/4 right, from low at the dais foot | `king_beard`, pose `fret`, expr `crying`, yaw 30, pitch -10 |
| k3 | `sob_beard_harder` (NEW) | same, sobbing harder: head down 6 deg, shoulders up, mouth wider | `king_beard`, pose `fret`, expr `crying`, yaw 30, pitch -4 |
| k1 | `robe_waiting_34L` | K1 in the crimson robe (no crown yet), beaming, waiting, 3/4 left | `king_fat`, pose `idle`, expr `jolly`, yaw -30, pitch -10, crown None |
| k1 | `whoop` | K1 whooping, both ball hands up past his ears, crown on (the crown actor draws it) | `king_fat`, pose `cheer`, expr `cheer`, yaw -30, pitch -10, crown None |
| guard | `arm_from_top` | a guard's sleeve and ball hands from the top right edge, his apologetic face just in frame; the hands follow the crown (`lift`, `carry`) | `guard`, pose `NEW:hands_up_hold`, expr `sad`, yaw -20, pitch 20 |
| crown | `on_k3` | the crown on K3's head | (prop / set) |
| crown | `lifted` | the crown in the guard's ball hands: placed at lerp(K3 head top, K1 head top, `carry`) raised `lift` x 140 px | (prop / set) |
| crown | `on_k1` | the crown on K1's head, rocking (`rot_add`) | (prop / set) |

- f501 all: OPEN low at the dais: K3 sobbing (2 px sob bob, 16 f), K1 beaming and breathing, the guard's hands at the top edge; soft push 1.00 -> 1.04
- f543 crown+guard: 'NEW' (S 556, hedged): the hands lift the crown 543-555; K3 sobs harder 551-559; carried across 563-599 (in_out, `carry` 0 -> 1, the hands follow the same channels)
- f602 crown: 'CHO-sen' (S 608): drops onto K1 602-608 (t squared), planted 609, rocks 5 deg decaying to 633; K1 whoops 603-611; the guard's hands rise out 621-641

### Shot 7  f654-818  "For one year, he could have anything he wanted."  LOCKED CAMERA

| actor | drawing id | what | cast_king |
|---|---|---|---|
| k1 | `throne_34R` | K1 seated on the throne, crown, crimson robe, goblet held at the chest, 3/4 right (full figure, small: head 90 px) | `king_fat`, pose `NEW:throne_goblet`, expr `feast`, yaw 30, pitch 10, full True |
| k1 | `throne_goblet_out` | same, the goblet held out sideways toward the servant's jug, eyes on the jug | `king_fat`, pose `NEW:throne_goblet_out`, expr `feast`, yaw 40, pitch 10, look (1, 0), full True |
| timekeeper | `flip_tilt` | the timekeeper's hands on the glass lying on its side | `timekeeper`, pose `flip_a`, expr `deadpan`, yaw 20, pitch 10, full True |
| timekeeper | `flip_upright` | his hands on the glass upright | `timekeeper`, pose `flip_b`, expr `deadpan`, yaw 20, pitch 10, full True |
| glass | `tilted` | the Year Glass on its side, the sand in the bulb that will be on top (rotated by `rot_add` about its centre) | (prop / set) |
| glass | `full_running` | the glass upright, top bulb full (`sand`), the thread running (`flow` 1) | (prop / set) |
| servant | `pour_jug` | a servant beside the throne with a wine jug, waiting | `servant`, pose `NEW:jug_hold`, expr `neutral`, yaw -30, pitch 10, full True |
| servant | `pour_jug_tilt` (NEW) | same, the jug tipped, wine pouring into K1's goblet (`wine` 0..1 = the stream) | `servant`, pose `NEW:jug_pour`, expr `neutral`, yaw -30, pitch 10, full True |

- f654 all: LOCKED CAMERA (one key, never moves). OPEN on the glass on its side in the timekeeper's hands; K1 seated, goblet at his chest; the servant waiting with the jug
- f662 glass+timekeeper: 'ONE' (S 668, hedged, landed S+2): the shot OPENS mid-flip: the glass on its side turns rot_add 0 -> 90 654-669 (out_cubic, moving on the cut), upright drawing on 670, sand 1.0, thread running; his hands blend flip_a -> flip_b in sync
- f720 timekeeper: blink (3 f shut)
- f725 k1: 'AN-ything' (S 740): wind-up 725-731, goblet out 731-741, settle 5 % 8 f; the servant tips the jug 743-753 (react), stream 753-759, ripples to the cut

### Shot 8  f819-891  "Gold, feasts,"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| k1 | `chains_bowed_34L` | K1 close from low, head bowed a little under the gold chains piling on him, 3/4 left (`chain` 0 -> 1 = the last chain lowering onto his shoulders) | `king_fat`, pose `feast`, expr `jolly`, yaw -30, pitch -12, prop False |
| k1 | `chains_drumstick` | same, a drumstick as big as his arm in his right ball hand, beaming, head up | `king_fat`, pose `feast`, expr `feast`, yaw -30, pitch -16 |
| servant | `arm_from_top` | a servant's sleeve and ball hand from the top edge holding the giant drumstick (`dy` px, -300 = off the top) | `servant`, pose `NEW:arm_down_hold`, expr `neutral` |
| servant | `arm_empty` (NEW) | the same sleeve, ball hand empty (the drumstick is now in K1's hand) | `servant`, pose `NEW:arm_down_empty`, expr `neutral` |

- f819 k1: OPEN on the chain lowering onto him (`chain` 0 -> 1 819-839, continuing from the cut); soft push 1.00 -> 1.04
- f855 k1+servant: 'FEASTS' (S 868): the servant's hand + drumstick slides down 855-867; K1 wind-up 855-861, takes it and beams 861-869; the drumstick changes hands on 869; hold 23 f

### Shot 9  f892-1024  "palaces, servants."

| actor | drawing id | what | cast_king |
|---|---|---|---|
| k1 | `throne_point_up` | K1 on the throne from high 3/4, pointing up at the palace model the servant holds out | `king_fat`, pose `point`, expr `jolly`, yaw 20, pitch 25 |
| k1 | `throne_beam` (NEW) | same, both ball hands up, beaming at the crowd of servants | `king_fat`, pose `cheer`, expr `feast`, yaw 10, pitch 25 |
| servants | `one_with_palace` | one servant holding out a palace model (s0, in frame from the cut) | `servant`, pose `tray`, expr `neutral`, yaw -30, pitch 25 |
| servants | `crowd_in` | the same + six servants s1..s6 crowding in from every edge with fan, grapes, goblet, cushion, tray, harp; each placed at lerp(off its edge, its spot, `sK.in`) | `servant`, pose `tray`, expr `smile`, pitch 25 |

- f892 all: OPEN on K1 pointing up at the palace model (servant s0 in frame, s1-s6 off their edges); soft pull 1.04 -> 1.00; this is a crowd, so the drawing `crowd_in` is on from the cut with every sK.in = 0
- f960 servants: 'SER-vants' (S 969): s1..s6 slide in, arriving 970, 973, ... 985 (out_cubic 10 f, 4 % settle 6 f); K1 beams 972-982; the fan waves to the cut

### Shot 10  f1025-1109  "But on his last day,"  LOCKED CAMERA

| actor | drawing id | what | cast_king |
|---|---|---|---|
| k1 | `throne_sip` | K1 seated on the throne sipping, goblet at his lips, eyes shut in bliss (full figure, small) | `king_fat`, pose `drink`, expr `drunk`, yaw 30, pitch 10, eyes half, full True |
| k1 | `throne_frozen_sip` | same, goblet frozen at his lips, eyes slid hard right to the glass, wide | `king_fat`, pose `drink`, expr `frozen`, yaw 30, pitch 10, look (1, 0), full True |
| timekeeper | `stand` | the timekeeper standing by the glass, deadpan | `timekeeper`, pose `keep`, expr `deadpan`, yaw 20, pitch 10, full True |
| glass | `one_grain` | the glass with one grain left at the neck (`grain` 0 -> 1 = that grain falling to the heap) | (prop / set) |
| glass | `empty` | the glass empty on top, thread stopped | (prop / set) |

- f1025 all: LOCKED CAMERA. OPEN on K1 sipping (bob 2 px), one grain left in the glass (sand 0.003)
- f1059 k1: blink (3 f shut)
- f1059 timekeeper: blink (3 f shut)
- f1069 glass: 'DAY' (S 1076): the grain falls 1069-1077 (t squared), empty drawing on 1077 (sand 0); K1's sip bob ends on 1077; his eyes slide to the glass 1079-1089 (no overshoot: frozen); hold 21 f

### Shot 16  f1638-1786  "So, every king did the same thing."  LOCKED CAMERA

| actor | drawing id | what | cast_king |
|---|---|---|---|
| king | `k2_party_up` | K2 seated on the throne, goblet raised high, party face (full figure, small) | `king_skinny`, pose `toast`, expr `drunk`, yaw 30, pitch 10, full True |
| king | `k3_party_up` | K3 in the identical pose | `king_beard`, pose `toast`, expr `feast`, yaw 30, pitch 10, full True |
| king | `k4_party_up` | K4 in the identical pose | `king_young`, pose `toast`, expr `smug`, yaw 30, pitch 10, full True |
| timekeeper | `stand` | the timekeeper by the glass | `timekeeper`, pose `keep`, expr `deadpan`, yaw 20, pitch 10, full True |
| glass | `level_80` | the glass running (`sand` ~0.8) | (prop / set) |
| glass | `level_60` | the glass running (`sand` ~0.6) | (prop / set) |
| glass | `level_30` | the glass running (`sand` ~0.3) | (prop / set) |

- f1638 all: LOCKED CAMERA. OPEN on K2 toasting (bob 2.5 px, 30 f: one loop shared by the three kings, so the swaps do not jump), sand 0.8 running
- f1694 king+glass: 'KING' (S 1693): hard 1-frame swap to K3, sand 0.6 on 1694; 'SAME' (S 1727): K4, sand 0.3 on 1728; nothing eases (the Director's rule); hold 59 f
- f1697 timekeeper: blink (3 f shut)

### Shot 20  f2002-2143  "trying not to think about the end."  LOCKED CAMERA

| actor | drawing id | what | cast_king |
|---|---|---|---|
| k4 | `at_glass_sly` | K4 by the glass, one ball hand on its frame, goblet in the other, sly side-eye (full figure, small) | `king_young`, pose `NEW:hand_on_glass`, expr `smug`, yaw 30, pitch 10, full True |
| k4 | `toast_self` | same, the goblet raised to himself, chin up, smug grin | `king_young`, pose `toast`, expr `smug`, yaw 20, pitch 5, full True |
| k4 | `toast_frozen` | same toast, the grin frozen, eyes slid to the glass | `king_young`, pose `toast`, expr `worried`, yaw 20, pitch 5, look (1, 0), full True |
| timekeeper | `stand_eyes_down` | the timekeeper by the glass, eyes down, deadpan | `timekeeper`, pose `keep`, expr `deadpan`, yaw 20, pitch 15, look (0, 1), full True |
| timekeeper | `flip_back_nolook` | his hands on the glass, turning it back, eyes still down | `timekeeper`, pose `flip_b`, expr `deadpan`, yaw 20, pitch 15, look (0, 1), full True |
| glass | `low_upright` | the glass running, little left on top (`sand` ~0.2) | (prop / set) |
| glass | `flipped` | the glass turned over by K4: most of the sand on top again (`sand` ~0.8) | (prop / set) |

- f2002 all: LOCKED CAMERA. OPEN on K4 sly at the glass (sand 0.2), the timekeeper eyes down; both breathing
- f2034 k4+glass: 'THINK' (S 2049): K4 wind-up 2034-2040, the glass turns 2042-2049 while he lifts the toast 2040-2050; sand 0.8 on 2050
- f2058 timekeeper: blink (3 f shut)
- f2078 timekeeper+glass: 'END' (S 2085): the timekeeper turns it back 2078-2086 without looking up (sand 0.2 again on 2086); K4's toast freezes 2088-2098; hold 46 f (P1 pause)

### Shot 21  f2144-2218  "And when the day came,"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| k4 | `throne_smug_34L` | K4 close on the throne, smug, 3/4 left; `shadow` 0..1 = the two guards' shadows falling over him from the left | `king_young`, pose `throne`, expr `smug`, yaw -30 |
| k4 | `smile_drop` | same, the smile dropped, eyes slid left to the guards | `king_young`, pose `throne`, expr `worried`, yaw -30, look (-1, 0) |
| guards | `shadows_only` | the guards off the left edge (only their shadows: see k4 `shadow`) | (prop / set) |
| guards | `enter_left` | two guards' faces at the left edge, sorry brows (`dx` px, -300 = off the edge) | `guard`, pose `lead`, expr `sad`, yaw 30 |

- f2144 k4: OPEN on K4 smug, breathing; the shadows slide over him 2159-2173; soft push 1.00 -> 1.05
- f2173 guards+k4: 'CAME' (S 2184): the guards slide in 2173-2185 (out_cubic); the smile drops 2180-2188; hold 31 f
- f2192 guards: blink (3 f shut)
- f2200 k4: blink (3 f shut)

### Shot 22  f2219-2338  "he was dragged to the boat, crying,"  LOCKED CAMERA

| actor | drawing id | what | cast_king |
|---|---|---|---|
| k4 | `cling_horizontal` | K4 lifted level like a plank, arms and legs hugging the glass, crying quietly (full figure) | `king_young`, pose `NEW:cling_level`, expr `crying`, pitch 10, full True |
| k4 | `cling_wail` | same, mouth a big square wail, tears flying (`tears` 0..1) | `king_young`, pose `NEW:cling_level`, expr `crying`, full True, mouth wail |
| guards | `plank_lift_lean` | two sorry guards holding him level, one at the shoulders, one at the knees, leaning back | `guard`, pose `NEW:carry_level`, expr `sad`, pitch 10, full True |
| guards | `plank_lift_tug` (NEW) | same, leaning back 4 deg more (the gentle tug) | `guard`, pose `NEW:carry_level_tug`, expr `sad`, pitch 10, full True |
| timekeeper | `steady_glass` | the timekeeper steadying the glass with both hands, deadpan | `timekeeper`, pose `steady`, expr `deadpan`, yaw 20, pitch 10, full True |
| glass | `empty` | the glass empty (K4's last day) | (prop / set) |

- f2219 all: LOCKED CAMERA. OPEN on the plank lift: the guards' tug loop (36 f blend) pulls K4 3 px and wobbles the glass 0.8 deg in phase; the timekeeper steadies it; sand 0 (empty)
- f2267 timekeeper: blink (3 f shut)
- f2305 k4: 'CRY-ing' (S 2318): wind-up 2305-2311, the wail 2311-2319, tears 2315-2323; hold 20 f to the cut

### Shot 26  f2672-2768  "And from his very first day,"  LOCKED CAMERA

| actor | drawing id | what | cast_king |
|---|---|---|---|
| young_king | `throne_34R` | the young king seated on the throne, circlet, slate cloak, 3/4 right (full figure, small) | `young_king`, pose `throne`, expr `calm`, yaw 10, pitch 10, full True |
| young_king | `throne_turn_to_glass` | same, head and shoulders turned 25 deg to the glass, watching the first grain | `young_king`, pose `throne`, expr `thoughtful`, yaw 40, pitch 10, look (1, 0.3), full True |
| timekeeper | `flip_tilt` | hands on the glass on its side | `timekeeper`, pose `flip_a`, expr `deadpan`, yaw 20, pitch 10, full True |
| timekeeper | `flip_upright` | hands on the glass upright | `timekeeper`, pose `flip_b`, expr `deadpan`, yaw 20, pitch 10, full True |
| glass | `tilted` | the glass on its side | (prop / set) |
| glass | `full_running` | upright, full, running | (prop / set) |

- f2672 all: LOCKED CAMERA. OPEN on the glass on its side, the young king seated, breathing
- f2710 young_king: blink (3 f shut)
- f2710 timekeeper: blink (3 f shut)
- f2719 glass: 'FIRST' (S 2726): flip 2719-2727 (rot 0 -> 90 from its side, the hands blend flip_a -> flip_b), running 1.0 on 2727; he turns to it 2721-2731 (eyes lead, 3 % settle); hold 38 f

### Shot 29  f3034-3139  "Instead, every morning,"  LOCKED CAMERA

| actor | drawing id | what | cast_king |
|---|---|---|---|
| young_king | `walk_in_34R` | the young king walking in, 3/4 right, left foot forward (full figure, small; `dx` = travel) | `young_king`, pose `calm`, expr `calm`, yaw 30, pitch 10, full True, legs walk_a |
| young_king | `walk_in_34R_b` (NEW) | same, right foot forward | `young_king`, pose `calm`, expr `calm`, yaw 30, pitch 10, full True, legs walk_b |
| young_king | `walk_glance_plan` | standing by the glass, the rolled plan already in his ball hand, glancing up at the glass | `young_king`, pose `NEW:hold_plan`, expr `thoughtful`, yaw 40, pitch 10, look (1, -0.6), full True |
| timekeeper | `doze_stand` | the timekeeper dozing on his feet by the glass, eyes shut | `timekeeper`, pose `keep`, expr `NEW:asleep`, yaw 20, pitch 10, full True |
| timekeeper | `doze_nod` (NEW) | same, head dropped 10 deg | `timekeeper`, pose `keep`, expr `NEW:asleep`, yaw 20, pitch 20, full True |
| glass | `level_95` | the glass running, nearly full (`sand` ~0.95) | (prop / set) |

- f3034 young_king: LOCKED CAMERA. OPEN mid-walk (continuing from the cut): dx -260 -> 0 3034-3097, two-drawing step every 15.8 f (blend), 3 px step bob; stops on a whole stride at 3097
- f3097 young_king: 'MOR-ning' (S 3106, hedged): glance + plan 3097-3107; the timekeeper dozes (nod 90 f); sand 0.95 running; hold 33 f (he does not walk on: it would start inside the last 24 f)

### Shot 34  f3570-3691  "And the year went by."  LOCKED CAMERA

| actor | drawing id | what | cast_king |
|---|---|---|---|
| timekeeper | `stand` | the timekeeper by the glass | `timekeeper`, pose `keep`, expr `deadpan`, yaw 20, pitch 10, full True |
| timekeeper | `glance_window` | same, eyes slid up to the window | `timekeeper`, pose `keep`, expr `deadpan`, yaw 30, pitch 5, look (1, -1), full True |
| window | `island_wild` | the island in the arched window, wild | (prop / set) |
| window | `island_smoke` | the island with threads of smoke | (prop / set) |
| window | `island_lights` | the island with warm lamp dots | (prop / set) |
| glass | `level_80` | the glass running (`sand` 0.8 -> 0.05 over the time-lapse) | (prop / set) |

- f3570 all: LOCKED CAMERA. TIME-LAPSE: light `cycle` 0 -> 1 linear over the shot (dawn, noon, dusk, night: a grade ramp), the sand runs 0.80 -> 0.42 -> 0.05 (linear segments, never rises)
- f3577 window: 'YEAR' (S 3590): smoke fades in from the cut 3570-3589 (part of the time-lapse: a 12 f fill would start 7 f after the cut) (moved from 'went': 'went' 3616 and 'by' 3628 are 12 f apart); 'BY' (S 3628): lamps 3617-3629; the timekeeper glances 3623-3633
- f3645 timekeeper: blink (3 f shut)

### Shot 38  f3986-4103  "like every king before him."  LOCKED CAMERA

| actor | drawing id | what | cast_king |
|---|---|---|---|
| timekeeper | `stand` | the timekeeper alone in the empty hall in one shaft of light | `timekeeper`, pose `keep`, expr `deadpan`, yaw 20, pitch 10, full True |
| glass | `one_grain` | one grain left (10's drawing) | (prop / set) |
| glass | `empty` | empty | (prop / set) |

- f3986 all: LOCKED CAMERA. OPEN on the empty hall, one shaft, dust drifting; the timekeeper breathes, one slow blink 4010-4024
- f4044 glass: 'be-FORE' (S 4053): the grain falls 4044-4052, empty on 4052; hold 52 f

### Shot 39  f4104-4196  "But he walked to the boat,"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| timekeeper | `close_deadpan_34L` | cut-in: the timekeeper's face in the shaft, deadpan, heavy lids, 3/4 left | `timekeeper`, pose `keep`, expr `deadpan`, yaw -30 |
| timekeeper | `eyes_up_door` | same, lids up, eyes lifted toward the door (look 0.4, -1) | `timekeeper`, pose `keep`, expr `deadpan`, yaw -30, look (0.4, -1), lids -0.2 |
| timekeeper | `smile_small` | same, the corners of his mouth lifted: the tiny smile | `timekeeper`, pose `keep`, expr `tiny_smile`, yaw -30, look (0.4, -1) |

- f4104 timekeeper: OPEN on the deadpan face in the shaft, breathing (the breath ends on a zero 12 f before the cut: the loops freeze before the main turn); soft push 1.00 -> 1.03
- f4119 timekeeper: 'WALKED' (S 4122, hedged): eyes up 4119-4125 (S+3: a 10 f look would start 11 f after the cut); 'BOAT' (S 4154): mouth corners lift 4147-4155; hold 42 f

### Shot 56  f5872-6000  "that's your one year on the throne."  LOCKED CAMERA

| actor | drawing id | what | cast_king |
|---|---|---|---|
| modern | `throne_34R` | the modern young man seated on the throne in his hoodie (C's model, A composes; full figure, small) | `NEW:modern`, pose `throne`, expr `calm`, yaw 20, pitch 10, full True |
| timekeeper | `stand_kind` | the timekeeper beside the glass, kind | `timekeeper`, pose `keep`, expr `kind`, yaw 20, pitch 10, full True |
| glass | `full_running` | the glass full and running (his year) | (prop / set) |

- f5872 all: LOCKED CAMERA, SINCERE. The glass full and running (sand 1.0 -> 0.985); both breathe
- f5923 modern: blink (3 f shut)
- f5923 timekeeper: blink (3 f shut)
- f5934 light: 'THRONE' (S 5959): `shaft` 0 -> 1 5934-5958 (in_out)

## Artist B: shots 17, 18, 19, 23, 24, 25, 27, 28, 30, 31, 32, 33, 35, 36, 37, 40, 41, 42, 43  (66 drawings; 1 one-frame swaps + 18 eased in-betweens)

### Shot 17  f1787-1885  "He spent the whole year drinking,"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| k2 | `goblet_raise_34R` | K2 at the table in profile-3/4 right, goblet raised to his lips, swaying, low | `king_skinny`, pose `drink`, expr `drunk`, yaw 50, pitch -10 |
| k2 | `gulp_tilt` | same, head back 25 deg, goblet vertical, neck stretched (`gulp` = the throat bulge) | `king_skinny`, pose `drink`, expr `drunk`, yaw 50, pitch -20, neck 1.3 |

- f1787 k2: OPEN on K2 swaying (dx 3 px, 80 f), breathing; soft push 1.00 -> 1.04
- f1848 k2: 'DRINK-ing' (S 1865): wind-up 1848-1854, tilt 1854-1866, settle 8 f; gulps (16 f) from 1874 to the cut

### Shot 18  f1886-1950  "feasting, and"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| k3 | `pie_asleep_top` | K3 from above asleep face-down in a giant pie, crown tipped into it (`snore` = the beard rising) | `king_beard`, pose `NEW:face_down`, expr `NEW:asleep`, pitch 70 |

- f1886 k3: NO BEAT (G9b on the cut). Snore loop 40 f; soft pull 1.04 -> 1.00

### Shot 19  f1951-2001  "partying,"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| k4 | `table_dance_34L` | K4 dancing on the feast table, crown over one eye, full figure from low, left foot up | `king_young`, pose `cheer`, expr `smug`, yaw -30, pitch -15, full True |
| k4 | `table_dance_34L_b` (NEW) | same, right foot up, arms swapped | `king_young`, pose `toast`, expr `smug`, yaw -30, pitch -15, full True, mirror True |

- f1951 k4: NO BEAT (G9c on the cut). Dance loop 24 f (blend), bounce 4 px every 12 f; soft push 1.00 -> 1.03

### Shot 23  f2339-2481  "and begging to stay."

| actor | drawing id | what | cast_king |
|---|---|---|---|
| k4 | `kneel_beg_34R` | K4 kneeling on the quay steps, goblet held out for one more, begging, 3/4 right (`goblet.rot` = the tremble) | `king_young`, pose `beg`, expr `beg`, yaw 30, pitch -10 |
| boatman | `stand_hanky` | the boatman standing in the boat, a folded hanky already on his palm, kind | `boatman`, pose `offer`, expr `kind`, yaw -30, pitch -10 |
| boatman | `hanky_offer_nod` | same, the hanky 30 px closer, head down 8 deg (the kind nod) | `boatman`, pose `offer`, expr `kind`, yaw -30, hands_dx -30 |
| hankies | `stack` | the hanky stack on his bench | (prop / set) |

- f2339 all: OPEN on K4 begging (goblet tremble 2 deg/10 f, sob bob), the boatman with the hanky; soft push 1.00 -> 1.04
- f2397 boatman: 'STAY' (S 2406): hanky closer + nod 2397-2407, 3 % settle; hold 75 f
- f2419 boatman: blink (3 f shut)

### Shot 24  f2482-2540  "Then one year,"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| young_king | `doorway_small_34` | the young king small in the great doorway in dawn light, 3/4 (`cloak` = the sway) | `young_king`, pose `calm`, expr `calm`, yaw 20, full True |
| servants | `bow_rows` (NEW) | two rows of servants either side of the hall, upright (far, small) | `servant`, pose `tray`, expr `neutral`, full True |
| servants | `bow_rows_down` (NEW) | same, bowed | `servant`, pose `NEW:bow`, expr `neutral`, pitch 30, full True |

- f2482 all: NO BEAT. Cloak sway, breathing; the servants bow 2503-2515 (12 f, no overshoot); soft push 1.00 -> 1.05

### Shot 25  f2541-2671  "a quiet young man was crowned."

| actor | drawing id | what | cast_king |
|---|---|---|---|
| young_king | `crowned_big_34L` | the young king at the dais side, the big party crown just set on him (`crown.slide` 0 -> 1 = down to his nose), calm, 3/4 left | `young_king`, pose `calm`, expr `calm`, yaw -30, crown party |
| young_king | `crown_on_nose` | same, the crown down on his nose, eyes rolled up at it | `young_king`, pose `calm`, expr `curious`, yaw -30, look (0, -1), crown party |
| young_king | `circlet_cushion` | NEW FULL DRAWING: the big crown on a red cushion in his ball hands, the plain bronze circlet on his head, a small smile | `young_king`, pose `NEW:cushion`, expr `smile`, yaw -30 |
| timekeeper | `arm_from_top` | the timekeeper's grey sleeve and ball hand at the top edge (he just set the crown) | `timekeeper`, pose `NEW:arm_down`, expr `deadpan` |

- f2541 young_king: OPEN on the young king calm under the too-big crown, breathing; soft pull 1.04 -> 1.00
- f2571 young_king: 'YOUNG' (S 2576): the crown slides to his nose 2571-2577; eyes roll up 2581-2589; the timekeeper's hand rises out 2601-2621
- f2593 timekeeper: blink (3 f shut)
- f2601 young_king: blink (3 f shut)
- f2628 young_king: 'CROWNED' (S 2627): 1-frame swap to the cushion + circlet drawing on 2628, 4 px settle 8 f; hold 44 f

### Shot 27  f2769-2901  "he did something strange."

| actor | drawing id | what | cast_king |
|---|---|---|---|
| young_king | `throne_watch_34R` | close through the glass's frame: his face lit by the falling sand, goblet in hand, 3/4 right | `young_king`, pose `NEW:throne_goblet`, expr `thoughtful`, yaw 30, look (1, 0) |
| young_king | `goblet_down` | same, the goblet set down untouched on the throne arm, hand resting by it | `young_king`, pose `NEW:throne_goblet_down`, expr `calm`, yaw 30, look (1, 0) |
| timekeeper | `edge_brow` | the timekeeper's face at the frame edge, deadpan | `timekeeper`, pose `keep`, expr `deadpan`, yaw -30 |
| timekeeper | `edge_brow_up` (NEW) | same, one brow raised 12 px | `timekeeper`, pose `keep`, expr `deadpan`, yaw -30, brow_l 12 |

- f2769 all: OPEN close through the glass frame, sand light flickering (light `sandlight` +-0.08); soft push 1.00 -> 1.04
- f2812 young_king: 'STRANGE' (S 2823): goblet down 2812-2824 (3 % settle); the timekeeper's brow 2826-2834; hold 68 f
- f2836 young_king: blink (3 f shut)
- f2846 timekeeper: blink (3 f shut)

### Shot 28  f2902-3033  "He barely touched the feasts."

| actor | drawing id | what | cast_king |
|---|---|---|---|
| young_king | `reach_grape_34L` | the young king across the table, reaching to the pile, 3/4 left | `young_king`, pose `NEW:reach_low`, expr `calm`, yaw -30 |
| young_king | `one_grape_nod` | same, one grape held up in his ball hand, head dipped 6 deg (a small nod) | `young_king`, pose `NEW:hold_up_small`, expr `smile`, yaw -30, pitch 6 |
| servants | `present_pile` | three servants presenting a pile of food taller than they are, facing him | `servant`, pose `tray`, expr `neutral`, yaw 30 |
| servants | `exchange_look` | same, the outer two looking at each other (heads 20 deg in, pupils across) | `servant`, pose `tray`, expr `curious`, yaw 10 |

- f2902 all: OPEN across the table, everyone breathing; soft pull 1.04 -> 1.00
- f2936 young_king: 'TOUCHED' (S 2951): wind-up 2936-2942, grape up + nod 2942-2952; 'FEASTS' (S 2982): the servants look at each other 2971-2981; their second look (back at the pile) is cut (one accent a second)
- f2964 young_king: blink (3 f shut)

### Shot 30  f3140-3279  "he quietly sent builders, farmers, and"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| young_king | `plan_send_34L` | the young king at the gangplank foot, the plan open in his ball hands, 3/4 left | `young_king`, pose `NEW:hold_plan_open`, expr `calm`, yaw -30, pitch -10 |
| young_king | `plan_send_nod` (NEW) | same, head dipped 8 deg (the nod) | `young_king`, pose `NEW:hold_plan_open`, expr `smile`, yaw -30, pitch -2 |
| worker | `builder_step` | the builder stepping onto the gangplank, hammer on his shoulder, slate-blue armband, 3/4 right | `builder`, pose `hammer`, expr `work`, yaw 30, pitch -10 |
| worker | `builder_nod` | same, a nod, hammer tipped 15 deg like a salute | `builder`, pose `hammer`, expr `smile`, yaw 30, pitch -2 |
| farmer | `farmer_step` (NEW) | the farmer with hoe and seed sack, armband, stepping on from the left (`dx` px, -480 = off the left edge) | `farmer`, pose `hoe`, expr `smile`, yaw 30, pitch -10 |
| farmer | `farmer_tip` (NEW) | same, one ball hand tipping his straw hat | `farmer`, pose `NEW:hat_tip`, expr `smile`, yaw 30, pitch -6 |

- f3140 all: OPEN on the young king with the plan and the builder at the gangplank; soft push 1.00 -> 1.04; the farmer waits off the left edge
- f3192 worker: 'BUILD-ers' (S 3203): nod + hammer tip 3192-3202; steps out right 3212-3236 (in_cubic, step bob)
- f3196 young_king: blink (3 f shut)
- f3218 farmer: the farmer steps on 3218-3236 (out_cubic); 'FARM-ers' (S 3245): hat tip 3236-3244; the young king nods back 3250-3258 and holds it
- f3256 farmer: blink (3 f shut)

### Shot 31  f3280-3368  "workers across the sea"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| boat | `loaded_workers` | high over the boat full of workers, baskets and ladders, oars reaching | (prop / set) |
| boat | `loaded_workers_pull` (NEW) | same, oars pulled | (prop / set) |
| young_king | `edge_wave` | the young king at the quay edge, small, one ball hand up waving (hand left) | `young_king`, pose `wave`, expr `smile`, pitch 40, full True |
| young_king | `edge_wave_b` (NEW) | same, the hand right | `young_king`, pose `wave`, expr `smile`, pitch 40, full True, hands_dx 40 |

- f3280 all: NO BEAT. The boat pushes off (dy 0 -> -40 linear), oars 40 f; the young king waves (36 f); waves; soft pull 1.03 -> 1.00
- f3315 young_king: blink (3 f shut)

### Shot 32  f3369-3441  "to that island."

| actor | drawing id | what | cast_king |
|---|---|---|---|
| courtiers | `asleep_near` | courtiers asleep where they fell, near, in the hall doorway (`snore`) | `NEW:courtier`, pose `NEW:asleep_slumped`, expr `NEW:asleep` |
| boats | `line_crossing` | a line of small boats heading for the island beyond (`dx` = drift) | (prop / set) |

- f3369 all: NO BEAT (G16 is the composition on the cut). Snore 50 f, boats drift 24 px; soft push 1.00 -> 1.04

### Shot 33  f3442-3569  "No one understood."

| actor | drawing id | what | cast_king |
|---|---|---|---|
| adviser | `watch_34L` | the adviser under the arch watching the boats, tall hat, thin moustache, 3/4 left | `NEW:adviser`, pose `think`, expr `neutral`, yaw -30, pitch -10 |
| adviser | `squint_lean` | same, leaning in 10 deg, one eye squinted | `NEW:adviser`, pose `think`, expr `squint`, yaw -30, pitch -4 |
| courtiers | `watch` | two courtiers beside him watching | `NEW:courtier`, pose `idle`, expr `neutral`, yaw -30, pitch -10 |
| courtiers | `tilt_sync` | same, both heads tilted 15 deg the same way | `NEW:courtier`, pose `idle`, expr `curious`, yaw -30, pitch -10, tilt 15 |

- f3442 all: OPEN under the arch, all breathing; soft push 1.00 -> 1.05
- f3474 adviser: 'under-STOOD' (S 3489): wind-up 3474-3480, lean + squint 3480-3490; heads tilt 3483-3493; hold through the P2 pause (80 f)
- f3521 courtiers: blink (3 f shut)

### Shot 35  f3692-3764  "On his last day,"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| boatman | `tie_rope_34R` | the boatman at the waterline tying up, 3/4 right | `boatman`, pose `NEW:tie_rope`, expr `kind`, yaw 30, pitch -10 |
| boatman | `tie_rope_pull` (NEW) | same, the rope pulled tight, elbows out | `boatman`, pose `NEW:tie_rope_pull`, expr `kind`, yaw 30, pitch -10 |
| hankies | `stack` | the hanky stack ready on the bench | (prop / set) |

- f3692 boatman: NO BEAT. Rope tie loop 30 f (blend); soft push 1.00 -> 1.04
- f3721 boatman: blink (3 f shut)

### Shot 36  f3765-3898  "the whole kingdom gathered at the shore,"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| crowd | `rows_hankies_down` | high wide: the whole kingdom on the quay, white hankies held low; each hanky k at screen fraction u_k lifts over 8 f when `up` passes u_k | `crowd_a`, pose `idle`, expr `neutral`, pitch 50, full True |
| boat | `at_steps` | the boat at the quay steps | (prop / set) |

- f3765 all: OPEN high and wide on the crowd, hankies low, a slow sway; soft pull 1.03 -> 1.00
- f3860 crowd: 'SHORE' (S 3867): ripple `up` 0 -> 1 3860-3890 linear; the first hanky (u 0) is fully up on 3868; the last on 3898

### Shot 37  f3899-3985  "waiting for him to break down"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| old_woman | `sob_hanky_34R` | an old woman in the front row already sobbing into her hanky, 3/4 right | `crowd_b`, pose `NEW:hanky_dab`, expr `crying`, yaw 30 |
| guards | `stretch` | the two guards stretching their arms, warming up | `guard`, pose `cheer`, expr `neutral`, yaw -30 |
| guards | `stretch_b` (NEW) | same, arms crossed the other way | `guard`, pose `open`, expr `neutral`, yaw -30 |
| guards | `test_pull` | same two, both ball hands closed on the empty air, leaning back: the test pull | `guard`, pose `dragged`, expr `determined`, yaw -30 |

- f3899 all: OPEN on the sobbing old woman (sob bob 2.5 px, 14 f) and the guards stretching (blend loop, whole cycles); soft push 1.00 -> 1.04
- f3942 guards: 'BREAK' (S 3955): wind-up 3942-3948, test pull 3948-3956, 6 % settle; hold 30 f

### Shot 40  f4197-4300  "smiling."

| actor | drawing id | what | cast_king |
|---|---|---|---|
| young_king | `walk_smile_bundle` | low on the quay: the young king walking toward us smiling, bundle on his shoulder, left foot forward (`near` 0..1 = his depth travel toward the lens, about 4 % bigger at 1: redraw by depth, no scale key) | `young_king`, pose `NEW:bundle_shoulder`, expr `warm`, yaw 10, pitch -10, legs walk_a |
| young_king | `walk_smile_bundle_b` (NEW) | same, right foot forward | `young_king`, pose `NEW:bundle_shoulder`, expr `warm`, yaw 10, pitch -10, legs walk_b |
| crowd | `hankies_up` | the crowd behind, every hanky up; each hanky k at screen fraction u_k lowers over 8 f when `down` passes u_k | `crowd_a`, pose `NEW:hanky_up`, expr `neutral` |
| guards | `reaching` | the guards reaching forward to grab | `guard`, pose `reach`, expr `determined`, yaw 20 |
| guards | `hands_drop` | same, hands dropped to their sides, puzzled | `guard`, pose `idle`, expr `curious`, yaw 20 |

- f4197 all: OPEN on him already walking toward us (continuing from the cut: `near` 0 -> 1 linear, step every 15 f, bob 3 px); the crowd frozen with hankies up (no loop: the freeze before the main turn); soft pull 1.04 -> 1.00
- f4206 crowd+guards: 'SMIL-ing' (S 4213): ripple `down` 0 -> 1 4214-4253 (starts ON the word: the arrival version would start 9 f after the cut); the guards' hands drop 4212-4222; light `sun` 0 -> 1 4214-4244; hold through P3
- f4238 young_king: blink (3 f shut)

### Shot 41  f4301-4369  "The boatman asked,"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| boat | `leaving` | high wide: the small boat leaving the quay on the sunrise sea (`dy` = travel) | (prop / set) |
| boatman | `row_turn_head` | the boatman at the oars, head turned to his passenger | `boatman`, pose `oar`, expr `curious`, yaw 40, pitch 50, full True |
| boatman | `row_turn_head_pull` (NEW) | same, oars pulled | `boatman`, pose `oar`, expr `curious`, yaw 40, pitch 50, full True, hands_dx -40 |
| young_king | `bow_seated` | the young king seated in the bow, small | `young_king`, pose `calm`, expr `warm`, pitch 50, full True |

- f4301 all: NO BEAT. The boat leaves (dy 0 -> -30 linear), rowing 44 f; clouds drift; soft push 1.00 -> 1.04

### Shot 42  f4370-4513  "every king cried on this day."

| actor | drawing id | what | cast_king |
|---|---|---|---|
| boatman | `turned_puzzled` | the boatman near, turned to the young king, puzzled, oar resting, 3/4 left | `boatman`, pose `NEW:oar_rest`, expr `curious`, yaw -30 |
| boatman | `hanky_offer` | same, the folded hanky held out on his palm toward him | `boatman`, pose `offer`, expr `curious`, yaw -30 |
| young_king | `bow_smile_34L` | the young king behind in the bow, calm smile, 3/4 left | `young_king`, pose `calm`, expr `warm`, yaw -25 |

- f4370 all: OPEN two in depth; the boatman's mouth moves on 'every king cried on this day.' (from the voice); both breathe; soft push 1.00 -> 1.04
- f4412 boatman: 'CRIED' (S 4421): the hanky out 4412-4422; hold 92 f
- f4427 young_king: blink (3 f shut)
- f4434 boatman: blink (3 f shut)

### Shot 43  f4514-4628  "Why are you smiling?"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| boatman | `ask_34R` | low close on the boatman asking, the hanky on his palm, 3/4 right | `boatman`, pose `offer`, expr `curious`, yaw 30, pitch -12 |
| boatman | `hanky_pushed_back` | same, his hand folded back over the hanky by the young king's hands, eyes down at it | `boatman`, pose `NEW:offer_folded`, expr `kind`, yaw 30, pitch -4, look (0, 1) |
| yk_hands | `offscreen_right` | the young king's sleeves and ball hands off the right edge (`dx` px, 320 = off) | `young_king`, pose `NEW:hands_only` |
| yk_hands | `reach_in` (NEW) | his two ball hands reaching in, open | `young_king`, pose `NEW:hands_only_open` |
| yk_hands | `fold_back` | his two ball hands cupped over the boatman's hand, folding it closed over the hanky | `young_king`, pose `NEW:hands_only_fold` |

- f4514 boatman: OPEN low close; his mouth moves on 'Why are you smiling?' (from the voice); soft push 1.00 -> 1.03
- f4531 yk_hands: the hands slide in 4531-4543 (out_cubic); 'SMIL-ing' (S 4552): fold 4543-4553, the boatman's hand and eyes on the same frames; hold 76 f
- f4565 boatman: blink (3 f shut)

## Artist C: shots 11, 12, 13, 14, 15, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 57, 58, 59  (52 drawings; 4 one-frame swaps + 10 eased in-betweens)

### Shot 11  f1110-1209  "a boat took him across the sea"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| boat | `rowing_away` | bird's-eye: the small boat on the huge dusk sea, wake back to the kingdom (`dy` px = travel) | (prop / set) |
| boatman | `row_wide` | the boatman from straight above, oars reaching forward | `boatman`, pose `oar`, expr `kind`, pitch 60, full True |
| boatman | `row_wide_pull` (NEW) | same, oars pulled back | `boatman`, pose `oar`, expr `kind`, pitch 60, full True, hands_dx -40 |
| k1 | `boat_hunched_cry` | K1 hunched in the stern from above, crying (silhouette) | `king_fat`, pose `fret`, expr `crying`, pitch 60, full True |
| k1 | `boat_wail` | K1 from above, head thrown back, wailing, tears spraying sideways (a new silhouette) | `king_fat`, pose `open`, expr `crying`, pitch 40, full True |

- f1110 all: OPEN from straight above: the boat travels up-frame (dy 0 -> -45 px, linear), rowing stroke 44 f, K1 sobbing (1.5 px); swells drift; soft push 1.00 -> 1.05
- f1174 k1: 'a-CROSS' (S 1173): 1-frame swap to the wail silhouette on 1174, 3 px settle 6 f; hold 36 f

### Shot 12  f1210-1325  "to a wild jungle island"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| k1 | `bow_lookback_34` | K1 in the bow facing us, head turned 3/4 toward the black jungle behind him, wet eyes | `king_fat`, pose `beg`, expr `beg`, yaw 35, pitch -10 |
| island | `wild` | the wild jungle island looming over the bow (vines sway: bg loop) | (prop / set) |

- f1210 all: NO BEAT (the picture is complete at the cut). Boat bob 2.5 px + rock 0.6 deg (110 f), vines sway; soft push 1.00 -> 1.04; no blink (wet eyes)

### Shot 13  f1326-1441  "and left him there alone."

| actor | drawing id | what | cast_king |
|---|---|---|---|
| k1 | `beach_goblet_34L` | K1 alone on the beach at night, goblet in his ball hand, 3/4 left | `king_fat`, pose `toast`, expr `sad`, yaw -30 |
| k1 | `goblet_tip` | same, the goblet tipped upside down over his open other hand, looking into it | `king_fat`, pose `NEW:goblet_tip`, expr `sad`, yaw -30, pitch 12, look (0, 1) |
| eyes | `blink_loop` | two pairs of animal eyes in the leaves (`p1.lids`, `p2.lids` 0 open .. 1 shut) | (prop / set) |
| drop | `in_goblet` | the last drop, hidden in the goblet | (prop / set) |
| drop | `fall` | one red drop falling from the rim (`dy` px from the rim) | (prop / set) |

- f1326 all: OPEN on K1 alone, breathing; the two pairs of eyes blink slowly (1346, 1358) then stay open through the gag; soft push 1.00 -> 1.04
- f1372 k1: blink (3 f shut)
- f1388 k1+drop: 'a-LONE' (S 1397, hedged): tips the goblet 1388-1398; the drop falls 1398-1408, fades 1408-1411; the eyes blink again 1432, 1438

### Shot 14  f1442-1518  "No one who went there"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| boat | `toward_lens` | the boat rowing toward us at night, the bow empty | (prop / set) |
| boatman | `row_toward` | the boatman small at the oars, reaching | `boatman`, pose `oar`, expr `kind`, full True |
| boatman | `row_toward_pull` (NEW) | same, pulled | `boatman`, pose `oar`, expr `kind`, full True, hands_dx -40 |

- f1442 all: QUIET. NO BEAT. Slow rowing 56 f, swell 2 px, water drift; soft pull 1.03 -> 1.00

### Shot 15  f1519-1637  "ever came back."

| actor | drawing id | what | cast_king |
|---|---|---|---|
| boatman | `row_34R_close` | the boatman close, rowing home alone, lantern light on his kind tired face | `boatman`, pose `oar`, expr `kind`, yaw 30 |
| boatman | `row_34R_close_pull` (NEW) | same, oar pulled back, shoulders 8 px back | `boatman`, pose `oar`, expr `kind`, yaw 30, hands_dx -50 |
| hankies | `stack` | the stack of folded white handkerchiefs on the bench (static) | (prop / set) |

- f1519 boatman: QUIET. NO BEAT. Slow rowing 60 f (eased blend), lantern sway 1 deg, one tired slow blink 1577-1595; soft push 1.00 -> 1.03

### Shot 44  f4629-4704  "The young king said,"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| young_king | `bow_close_warm` | close on the young king in the bow, sunrise behind, warm closed smile | `young_king`, pose `calm`, expr `warm`, yaw -20 |

- f4629 young_king: QUIET. NO BEAT. Breathing 3 px; mouth closed ('The young king said' is narration; his mouth starts on 'because' in 45); soft push 1.00 -> 1.03
- f4659 young_king: blink (3 f shut)

### Shot 45  f4705-4832  "because while they enjoyed the palace,"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| young_king | `profile_look_back` | profile at the stern looking back at the palace across the water | `young_king`, pose `calm`, expr `calm`, yaw 60 |
| young_king | `profile_soft` | same, the eyes softened and lowered a little | `young_king`, pose `calm`, expr `warm`, yaw 60, pitch 6, look (0, 0.4) |

- f4705 young_king: QUIET. OPEN in profile; his mouth moves from 'because' (the cut) through 'palace,'; breathing; soft pull 1.03 -> 1.00
- f4756 young_king: blink (3 f shut)
- f4772 young_king: 'PAL-ace' (S 4785): eyes soften 4772-4784; hold 49 f

### Shot 46  f4833-4952  "I built a new one."

| actor | drawing id | what | cast_king |
|---|---|---|---|
| island | `built_backlit` | the built island ahead, back-lit by the sunrise (light `sun` 0..1 = the sun clearing the hill: slopes and the new palace lit) | (prop / set) |
| young_king | `bow_standing_34R` | the young king standing in the bow, 3/4 right, seen low from the water ahead | `young_king`, pose `calm`, expr `warm`, yaw 30, pitch -12 |

- f4833 all: QUIET, THE REVEAL. OPEN with everything still but his mouth ('I built a new one.') until the light: no loops before 4887 (the freeze before the biggest beat); push 1.00 -> 1.06
- f4857 light: 'BUILT' (S 4858): `sun` 0 -> 1 4857-4887 (out_cubic: 10 % on the first frame); breath and the boat's rock start after it
- f4881 young_king: blink (3 f shut)

### Shot 47  f4953-5078  "That island isn't a jungle anymore."

| actor | drawing id | what | cast_king |
|---|---|---|---|
| young_king | `bow_lookback_34` | 12's camera: the young king in the bow facing us, head turned 3/4 to the island, smiling | `young_king`, pose `calm`, expr `warm`, yaw 35, pitch -10 |
| island | `built` | the built island: farms and homes in the sun | (prop / set) |
| island | `birds_smoke` | same, birds lifted off the orchard and a chimney puff (`birds` 0..1 = the flight, `puff` 0..1) | (prop / set) |

- f4953 all: QUIET. 12's camera and 12's bob (2.5 px + 0.6 deg, 110 f); his mouth on 'That island isn't a jungle anymore.'; push 1.00 -> 1.04
- f5003 young_king: blink (3 f shut)
- f5042 island: 'any-MORE' (S 5043, hedged): birds lift 5042-cut (linear), chimney puff 5042-5058

### Shot 48  f5079-5159  "It has farms, homes,"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| farmer | `field_wave_up` | a farmer on the terraces waving up, hand left | `farmer`, pose `wave`, expr `cheer`, pitch 40, full True |
| farmer | `field_wave_up_b` (NEW) | same, hand right | `farmer`, pose `wave`, expr `cheer`, pitch 40, full True, hands_dx 40 |
| homes | `row` | a row of new homes, doors shut | (prop / set) |
| homes | `door_open_wave` | same, one door open, a woman stepping out waving | `crowd_b`, pose `wave`, expr `cheer`, pitch 40, full True |

- f5079 all: QUIET. OPEN on the farmer waving (36 f), chimney smoke; soft pull 1.03 -> 1.00
- f5135 homes: 'HOMES' (S 5146): the door 5135-5145; hold 15 f

### Shot 49  f5160-5283  "and people waiting for me."

| actor | drawing id | what | cast_king |
|---|---|---|---|
| people | `waiting_row` | low on the beach: the people he sent (builder, farmer, worker, mason, a child), waiting, faces in the sunrise; parts p1..p5 = each person | `builder`, pose `idle`, expr `smile`, pitch -10 |
| people | `wave_up` | same, every arm up waving | `builder`, pose `cheer`, expr `cheer`, pitch -10 |

- f5160 people: QUIET. OPEN on the row waiting, breathing; soft push 1.00 -> 1.04
- f5205 people: 'WAIT-ing' (S 5218): arms up p1..p5 5205-5225 (12 f each, 2 f apart), the wave loop from 5237

### Shot 50  f5284-5402  "They were kings for one year."

| actor | drawing id | what | cast_king |
|---|---|---|---|
| portraits | `row_far_end` | the gallery from the far end: the row of sobbing portraits in quiet morning light | (prop / set) |

- f5284 all: QUIET. NO BEAT. Dust drift; soft push 1.00 -> 1.03

### Shot 51  f5403-5464  "I'll live well for"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| young_king | `step_greet_34R` | at the jetty: the young king stepping off, both ball hands held by the builder | `young_king`, pose `NEW:hands_held`, expr `warm`, yaw 30 |
| builder | `take_hands_34L` | the builder taking both his hands, beaming | `builder`, pose `NEW:hands_held`, expr `cheer`, yaw -30 |

- f5403 all: QUIET. NO BEAT. The joined hands shake 3 px every 20 f (both actors, one phase); his mouth on 'I'll live well for'; soft pull 1.03 -> 1.00

### Shot 52  f5465-5585  "the rest of my life."

| actor | drawing id | what | cast_king |
|---|---|---|---|
| walkers | `path_group` | wide true scale: the young king and his people walking up the path to the new palace (`walk` 0..1 = progress up the path; the young king's mouth = `mouth`, head 40 px: draw it if it reads) | (prop / set) |
| island | `built` | the built island hill | (prop / set) |

- f5465 all: QUIET. The group walks up the path (`walk` linear, bob 1.5 px every 15 f); push 1.00 -> 1.04
- f5510 light: 'LIFE' (S 5511): `bright` 0 -> 1 5510-5534

### Shot 53  f5586-5689  "That's life."

| actor | drawing id | what | cast_king |
|---|---|---|---|
| modern | `window_34R` | a young man today at a window, slate-blue hoodie, city sunrise, 3/4 right | `NEW:modern`, pose `calm`, expr `calm`, yaw 30 |

- f5586 modern: QUIET. NO BEAT. Breathing, one blink; soft push 1.00 -> 1.03
- f5627 modern: blink (3 f shut)

### Shot 54  f5690-5791  "Your youth, your energy,"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| modern | `stand_full_34L` | full figure from low, standing at the window, 3/4 left | `NEW:modern`, pose `idle`, expr `calm`, yaw -30, pitch -12, full True |
| modern | `spring_stride` | NEW FULL DRAWING: springing off toward the door in a long stride, bag on his shoulder | `NEW:modern`, pose `NEW:stride_bag`, expr `determined`, yaw -40, pitch -12, full True |

- f5690 modern: QUIET. OPEN standing, breathing; soft pull 1.03 -> 1.00
- f5730 modern: blink (3 f shut)
- f5750 modern: 'EN-ergy' (S 5751): 1-frame swap to the stride on 5750, rises 6 px into place over 8 f, then carries 70 px toward the door 5758-5788

### Shot 55  f5792-5871  "your free time,"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| modern | `desk_lean_back_up` | high over his desk at dusk, leaning back, looking up, work done | `NEW:modern`, pose `NEW:lean_back`, expr `calm`, pitch 40, look (0, -1) |

- f5792 modern: QUIET. NO BEAT. A slow deep breath 3 px; soft push 1.00 -> 1.03
- f5824 modern: blink (3 f shut)

### Shot 57  f6001-6128  "You can spend it enjoying the palace"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| modern | `balcony_34L` | on the balcony at golden hour, 3/4 left, the lit palace doors behind | `NEW:modern`, pose `calm`, expr `calm`, yaw -30 |
| modern | `turn_to_doors` | same, head and shoulders half turned (25 deg) toward the doors | `NEW:modern`, pose `calm`, expr `thoughtful`, yaw -55, look (-1, 0) |
| party | `inside_small` | the party small inside the doors (`bob` loop) | (prop / set) |

- f6001 all: QUIET. OPEN at the threshold, breathing; the party bobs inside; soft push 1.00 -> 1.03
- f6052 modern: blink (3 f shut)
- f6065 modern: 'PAL-ace' (S 6078, hedged): half turn 6065-6077; hold 52 f

### Shot 58  f6129-6194  "or building the island"

| actor | drawing id | what | cast_king |
|---|---|---|---|
| modern | `carry_plank_34R` | wide on the island beach: he carries a plank on his shoulder among the builders, left foot forward (`dx` = travel) | `NEW:modern`, pose `plank`, expr `smile`, yaw 30, full True, legs walk_a |
| modern | `carry_plank_34R_b` (NEW) | same, right foot forward | `NEW:modern`, pose `plank`, expr `smile`, yaw 30, full True, legs walk_b |
| builder | `work` | a builder hammering, hammer up | `builder`, pose `hammer`, expr `work`, full True |
| builder | `work_down` (NEW) | same, hammer down | `builder`, pose `hammer`, expr `work`, full True, hammer down |
| mason | `work` | the mason with a plank | `mason`, pose `plank`, expr `work`, full True |
| mason | `work_b` (NEW) | same, plank set down a little | `mason`, pose `plank`, expr `work`, full True, hands_dy 12 |

- f6129 all: QUIET. NO BEAT. He walks with the plank (dx 0 -> 80 linear, step every 15 f), the builders work (hammer 24 f, plank 48 f); soft push 1.00 -> 1.03

### Shot 59  f6195-6285  "you'll have to live on."

| actor | drawing id | what | cast_king |
|---|---|---|---|
| modern | `work_plank_34L` | frame 1's camera: low over his ball hands setting a plank, 3/4 left, eyes down (`hands.dy` = the press) | `NEW:modern`, pose `NEW:press_plank`, expr `work`, yaw -30, pitch 12, look (0, 1) |
| modern | `look_up_smile` | same hands, head up, looking up into the sunrise, smiling | `NEW:modern`, pose `NEW:press_plank`, expr `warm`, yaw -25, pitch -10, look (0.3, -1) |

- f6195 modern: QUIET, LAST FRAME. OPEN low over his hands pressing the plank (3 px, 24 f), breathing; push 1.00 -> 1.04 (as 1)
- f6220 modern: 'LIVE' (S 6233): looks up and smiles 6220-6232; hold 54 f to the card
- f6244 modern: blink (3 f shut)

## Swap count per shot range

| range | 1-frame swaps | eased in-betweens | drawings |
|---|---|---|---|
| 1-4 hook | 1 | 2 | 14 |
| 5-10 the rule | 4 | 8 | 31 |
| 11-15 the island | 2 | 1 | 18 |
| 16-23 the party kings | 6 | 7 | 33 |
| 24-34 the young king's year | 2 | 17 | 49 |
| 35-40 the last day | 1 | 4 | 20 |
| 41-43 the boatman | 0 | 3 | 12 |
| 44-52 answer and reveal | 1 | 7 | 19 |
| 53-59 the moral | 1 | 2 | 18 |

## The Year Glass over the film

| shot | frame | sand | why |
|---|---|---|---|
| 5 | 412 | 1.0 | full, waiting for the next king |
| 7 | 670 | 1.0 | K1's year starts |
| 10 | 1025 | 0.003 | one grain left: K1's last day |
| 10 | 1077 | 0.0 | EMPTY: K1's last day |
| 16 | 1638 | 0.8 | K2's year |
| 16 | 1694 | 0.6 | K3's year (step down on the swap) |
| 16 | 1728 | 0.3 | K4's year |
| 20 | 2002 | 0.2 | K4's year, late |
| 20 | 2050 | 0.801 | flipped: the bottom's sand is on top (rise on a flip) (flip) |
| 20 | 2086 | 0.203 | flipped back (flip) |
| 22 | 2219 | 0.0 | K4's last day: empty |
| 26 | 2727 | 1.0 | the young king's year starts |
| 34 | 3570 | 0.8 | the young king's year: time-lapse |
| 38 | 3986 | 0.003 | one grain left: the young king's last day |
| 38 | 4052 | 0.0 | EMPTY: the young king's last day |

## For Artist A's cast file (cast_king.py)

- Cast names not in CAST yet: `NEW:adviser`, `NEW:courtier`, `NEW:modern`, `NEW:painter`
- Poses not in POSES yet: `NEW:arm_down`, `NEW:arm_down_empty`, `NEW:arm_down_hold`, `NEW:asleep_slumped`, `NEW:bow`, `NEW:bundle_shoulder`, `NEW:carry_level`, `NEW:carry_level_tug`, `NEW:cling_level`, `NEW:cushion`, `NEW:face_down`, `NEW:goblet_tip`, `NEW:hand_on_glass`, `NEW:hands_held`, `NEW:hands_only`, `NEW:hands_only_fold`, `NEW:hands_only_open`, `NEW:hands_up_hold`, `NEW:hanky_dab`, `NEW:hanky_up`, `NEW:hat_tip`, `NEW:hold_plan`, `NEW:hold_plan_open`, `NEW:hold_up_small`, `NEW:jug_hold`, `NEW:jug_pour`, `NEW:lean_back`, `NEW:oar_rest`, `NEW:offer_folded`, `NEW:palette_brush_up`, `NEW:palette_low`, `NEW:press_plank`, `NEW:reach_low`, `NEW:stride_bag`, `NEW:throne_goblet`, `NEW:throne_goblet_down`, `NEW:throne_goblet_out`, `NEW:tie_rope`, `NEW:tie_rope_pull`
- Expressions not in EXPRESSIONS yet: `NEW:asleep`
- Extra keys in the mapping (`hands_dx`, `hands_dy`, `lids`, `neck`, `tilt`, `brow_l`, `legs`, `prop`, `crown`, `eyes`, `hammer`, `mouth`) are offsets the Artist applies on top of the pose; they lerp with `blend`.

## Where the shot list's timing was not honoured

- Every beat moved from the Director's word start + 1 to the stressed vowel (S + 1 for gags, S - 1 for the rest): table below.
- 2: the crown lands on 'be-COME' S+1 (132, as the Director); K1's freeze is an eased 10 f eye roll 2 f later; the crown dips 6 px on position (no size squash).
- 4: the painter's move is 8 f with a 4 f wind-up (a 10 + 6 would start 12 f after the cut).
- 6: the crown travels on progress channels (`lift`, `carry`) in the guard's hands between 'new' and 'chosen', so it is never in two places.
- 7: the flip lands on S+2 of 'ONE' (670): S-1 would start the flip 6 f after the cut.
- 8: the drumstick changes hands on the landing frame (the servant's hand comes in from the top 12 f before).
- 9: the six servants slide in (position 4 % settle), not pop.
- 16: no settles on the king swaps (the Director: nothing eases); the toast bob is one loop shared by K2-K4.
- 20: K4 shoves the glass over with one hand while he toasts (one beat, not two).
- 24: the servants' bow (Director's note) is keyed on a new `servants` actor (`bow_rows` -> `bow_rows_down`).
- 28: the servants' second look (back at the pile) is cut: one accent a second.
- 29: he walks in and stops at the glass; he does not walk out again (it would start inside the last 24 f).
- 30: the farmer is his own actor (`farmer`), stepping in from the left while the builder steps out right.
- 34: the smoke is on 'YEAR' (3589) as a fill from the cut, not on 'went' ('went' 3616 and 'by' 3628 are 12 f apart).
- 39: the eye lift is a 6 f slide landing S+3 of 'walked' (a 10 f look would start 11 f after the cut).
- 40: the hanky ripple STARTS on 'SMIL-ing' (4214) and runs 40 f; the guards' hands drop 8 f later (both would otherwise start inside the first 15 f).
- 44: no mouth: 'The young king said' is narration; his mouth starts on 'because' (45), as the lead asked (the Director's note said mouth in 44).
- 47: 'anymore' is hedged on the lexical stress MORE (5043); the loudest syllable is AN (5022).
- 18, 19, 32: no beat (the gag is the picture on the cut).
- 8: the drumstick hand-over swap (servant `arm_empty`) is on the landing frame, 23 f before the cut: it is part of the beat, not a new move.
- 2: the crown's last two falling frames step 80-89 px (a 12 f drop from the top edge): a smear on the last 4 frames is welcome.

## Stress table (beat words)

| word | text | word starts | S (stressed vowel) | how read |
|---|---|---|---|---|
| 3 | kingdom, | 22 | 31 | KING-dom: k 27-30, i 31 |
| 6 | become | 116 | 131 | be-COME: b 116, e 121, k 127-130, o 131 |
| 11 | ever | 243 | 245 | EV-er: e 245 (opens on the vowel) |
| 16 | day. | 336 | 341 | DAY: d 338-340, ay 341 |
| 24 | new | 552 | 556 | NEW: hedge: n and the vowel at one level 552-567; n taken as 552-555. Frame check |
| 27 | chosen. | 602 | 608 | CHO-sen: ch 603-607, o 608 |
| 29 | one | 663 | 668 | ONE: hedge: w glide 663-667, uh 668 (flat level to 678). Landed S+2 = 16 f after the cut |
| 34 | anything | 739 | 740 | AN-ything: a 740 |
| 38 | feasts, | 844 | 868 | FEASTS: f 856-867, ea 868 |
| 40 | servants. | 940 | 969 | SER-vants: s 941-953 and 958-968, er 969 |
| 45 | day, | 1073 | 1076 | DAY: d 1073-1075, ay 1076 |
| 50 | across | 1161 | 1173 | a-CROSS: a 1161-1164, k 1166-1171, r, o 1173 |
| 62 | alone. | 1386 | 1397 | a-LONE: a 1388-1393, l, o 1397 (flat level). Frame check |
| 73 | king | 1686 | 1693 | KING: k 1688-1692, i 1693 |
| 76 | same | 1723 | 1727 | SAME: s 1721-1726, ay 1727 |
| 83 | drinking, | 1854 | 1865 | DRINK-ing: d/r 1862-1864, i 1865 |
| 90 | think | 2042 | 2049 | THINK: th 2041-2048, i 2049 |
| 93 | end. | 2083 | 2085 | END: e 2085 (opens on the vowel) |
| 98 | came, | 2178 | 2184 | CAME: k 2179-2183, ay 2184 |
| 105 | crying, | 2307 | 2318 | CRY-ing: k 2308-2312, r 2313-2317, ai 2318 |
| 109 | stay. | 2397 | 2406 | STAY: s 2396-2402, t 2404, ay 2406 |
| 115 | young | 2571 | 2576 | YOUNG: y 2571-2575, u 2576 |
| 118 | crowned. | 2621 | 2627 | CROWNED: k 2622-2625, r, ow 2627 |
| 123 | first | 2720 | 2726 | FIRST: f 2718-2724, i 2726 |
| 128 | strange. | 2807 | 2823 | STRANGE: s 2810-2817, t, r 2821-2822, ay 2823 |
| 131 | touched | 2931 | 2951 | TOUCHED: t 2944-2946 (the word list starts 2931, inside 'barely'), u 2951 |
| 133 | feasts. | 2975 | 2982 | FEASTS: f 2974-2980, ea 2982 |
| 136 | morning, | 3101 | 3106 | MOR-ning: m 3101-3105, o 3106 (hedge: flat level). Frame check |
| 140 | builders, | 3194 | 3203 | BUILD-ers: b 3201-3202, i 3203 |
| 141 | farmers, | 3225 | 3245 | FARM-ers: f 3227-3244, a 3245 |
| 152 | understood. | 3464 | 3489 | under-STOOD: s 3478-3485, t 3486-3488, oo 3489 |
| 155 | year | 3584 | 3590 | YEAR: y 3584-3589, ea 3590 |
| 157 | by. | 3627 | 3628 | BY: b 3627, ai 3628 |
| 168 | shore, | 3860 | 3867 | SHORE: sh 3857-3866, o 3867 |
| 173 | break | 3952 | 3955 | BREAK: b 3953, r 3954, ay 3955 |
| 178 | before | 4037 | 4053 | be-FORE: b 4037, i, f 4046-4052, o 4053 |
| 182 | walked | 4116 | 4122 | WALKED: hedge: w glide 4116-4121, a 4122 (flat level). Frame check |
| 185 | boat, | 4148 | 4154 | BOAT: b 4153, oa 4154 |
| 186 | smiling. | 4197 | 4213 | SMIL-ing: s 4198-4209, m 4210-4212, ai 4213 |
| 192 | cried | 4408 | 4421 | CRIED: k 4410-4419, r, ai 4421 |
| 199 | smiling? | 4541 | 4552 | SMIL-ing: s 4540-4549, m 4550-4551, i 4552 |
| 209 | palace, | 4781 | 4785 | PAL-ace: p 4782-4784, a 4785 |
| 211 | built | 4851 | 4858 | BUILT: b 4857, i 4858 |
| 220 | anymore. | 5021 | 5043 | any-MORE: hedge: the loudest syllable is AN (5022); the lexical stress MORE: m 5039-5042, o 5043. Frame check |
| 224 | homes, | 5124 | 5146 | HOMES: h 5142-5145, o 5146 |
| 227 | waiting | 5210 | 5218 | WAIT-ing: w 5210-5217, ay 5218 |
| 244 | life. | 5511 | 5511 | LIFE: l 5508-5510, ai 5511 |
| 250 | energy, | 5744 | 5751 | EN-ergy: e 5751 |
| 260 | throne. | 5952 | 5959 | THRONE: th 5950-5957, r, o 5959 |
| 267 | palace | 6073 | 6078 | PAL-ace: p 6074-6077, a 6078 (hedge to 6080) |
| 275 | live | 6228 | 6233 | LIVE: l 6228-6232, i 6233 |

## Landing check (through build/timeline.py)

| shot | word | S | planned | shown | window | gag | what |
|---|---|---|---|---|---|---|---|
| 1 | kingdom, | 31 | 32 | 32 | 31-34 | G1a minor | the crown's glint arrives in the light shaft above him (12 f out_cubic from the top edge) |
| 2 | become | 131 | 132 | 132 | 131-134 | G1 | the crown lands on his head (12 f t-squared fall from the top edge, 6 px dip), the flour puff bursts |
| 2 | become | 131 | 144 | 144 | 143-145 |  | K1 freezes, eyes roll up to it (10 f, 2 f after the landing) |
| 3 | ever | 245 | 244 | 244 | 242-246 |  | the track centres the K3 portrait (pan_x = 0 means K3 centred) |
| 4 | day. | 341 | 342 | 342 | 341-344 | G2b | the painter lifts the loaded brush and glances at the empty canvas (eyes first, 8 f, wind-up 4 f) |
| 6 | new | 556 | 555 | 555 | 553-557 |  | the guard's hands lift the crown off K3 (12 f in_out) |
| 6 | chosen. | 608 | 609 | 609 | 608-611 | G3 minor | the crown is planted on K1 and rocks; K1 whoops 2 f later |
| 7 | one | 668 | 670 | 670 | 669-671 |  | the glass, mid-flip on the cut, lands upright and running on 'ONE' (S+2; turning from the cut, out_cubic) |
| 7 | anything | 740 | 741 | 741 | 740-743 | G4 | K1 holds the goblet out sideways for wine, eyes on the jug (wind-up 6 f, 10 f) |
| 8 | feasts, | 868 | 869 | 869 | 868-871 | G5a | the drumstick is put into his ball hand; he beams, head up (wind-up 6 f, 8 f) |
| 9 | servants. | 969 | 970 | 970 | 969-972 | G5 | six servants crowd in from every edge (10 f out_cubic each, 3 f apart, 4 % settle on position) |
| 10 | day, | 1076 | 1077 | 1077 | 1076-1079 | G6 | the last grain drops (8 f) and the glass is empty |
| 11 | across | 1173 | 1174 | 1174 | 1173-1176 | G6b minor | K1 wails, head back, tears spray (small figure, 1-frame swap, 3 px settle) |
| 13 | alone. | 1397 | 1398 | 1398 | 1397-1400 | G7 minor | he tips the goblet upside down; one drop falls (10 f) |
| 16 | king | 1693 | 1694 | 1694 | 1693-1696 | G8 | 1-frame swap K2 -> K3 in the identical pose; the sand steps down to 0.6 |
| 16 | same | 1727 | 1728 | 1728 | 1727-1730 | G8 | 1-frame swap K3 -> K4; the sand steps down to 0.3 |
| 17 | drinking, | 1865 | 1866 | 1866 | 1865-1868 | G9a | the long tilt: goblet vertical, neck stretched (wind-up 6 f, 12 f, 5 % settle); then the gulps |
| 20 | think | 2049 | 2050 | 2050 | 2049-2052 | G10 | K4 shoves the glass over (rot 0 -> 180, 8 f) and toasts himself (wind-up 6 f) |
| 20 | end. | 2085 | 2086 | 2086 | 2085-2088 | G10 | the timekeeper, eyes down, turns it straight back (8 f); K4's toast freezes 2-12 f later |
| 21 | came, | 2184 | 2185 | 2185 | 2184-2187 | G10b minor | the guards' sorry faces arrive at the left edge (12 f); K4's smile drops 3 f later |
| 22 | crying, | 2318 | 2319 | 2319 | 2318-2321 | G11 | K4's mouth opens to a big square wail, tears fly (wind-up 6 f, 8 f) |
| 23 | stay. | 2406 | 2407 | 2407 | 2406-2409 | G12 minor | the boatman holds the hanky closer with a small kind nod (10 f) |
| 25 | young | 2576 | 2577 | 2577 | 2576-2579 | G13 minor | the big crown slides down to his nose (6 f, in_cubic) |
| 25 | crowned. | 2627 | 2628 | 2628 | 2627-2630 | G13 | new drawing: the big crown on a cushion, the plain circlet on his head, small smile (4 px settle) |
| 26 | first | 2726 | 2727 | 2727 | 2726-2729 | G14 | the timekeeper flips the glass (8 f); upright and running on 'FIRST' |
| 26 | first | 2726 | 2731 | 2731 | 2730-2732 |  | the young king turns to watch the first grain (10 f, 4 f after) |
| 27 | strange. | 2823 | 2824 | 2824 | 2823-2826 | G14b minor | he sets the goblet down untouched (12 f); the timekeeper's brow rises 2-10 f later |
| 28 | touched | 2951 | 2952 | 2952 | 2951-2954 | G15 | he holds up one grape with a small nod (wind-up 6 f, 10 f) |
| 28 | feasts. | 2982 | 2981 | 2981 | 2979-2983 |  | the servants look at each other (10 f, eyes lead) |
| 29 | morning, | 3106 | 3107 | 3107 | 3106-3109 | G16a minor | he glances up at the glass, the plan already in his hand (10 f, eyes lead) |
| 30 | builders, | 3203 | 3202 | 3202 | 3200-3204 |  | the builder nods and tips his hammer (10 f) |
| 30 | farmers, | 3245 | 3244 | 3244 | 3242-3246 |  | the farmer (in from the left 18 f before) tips his hat (8 f) |
| 33 | understood. | 3489 | 3490 | 3490 | 3489-3492 | G17 | the adviser leans in and squints (wind-up 6 f, 10 f); the two heads tilt in sync 3 f later |
| 34 | year | 3590 | 3589 | 3589 | 3587-3591 |  | smoke threads rise on the island in the window (a fill from the cut, landing on 'YEAR') as the sand runs down |
| 34 | by. | 3628 | 3629 | 3629 | 3628-3631 | G18 | lamp dots come on (12 f); the timekeeper glances at the window 4 f later |
| 36 | shore, | 3867 | 3868 | 3868 | 3867-3870 | G19a | hankies up in a ripple left to right: the first is up on 'SHORE', the last 30 f later |
| 37 | break | 3955 | 3956 | 3956 | 3955-3958 | G19 | the guards test-pull the empty air (wind-up 6 f, 8 f, 6 % settle) |
| 38 | before | 4053 | 4052 | 4052 | 4050-4054 |  | the last grain drops (8 f); empty (no gag: the payoff is 39-40) |
| 39 | walked | 4122 | 4125 | 4125 | 4122-4125 | PAY-a | his eyes lift toward the door (a 6 f slide: it starts 15 f after the cut) |
| 39 | boat, | 4154 | 4155 | 4155 | 4154-4157 | PAY-a | the corners of his mouth lift (8 f, 3 % settle) |
| 40 | smiling. | 4213 | 4214 | 4214 | 4213-4216 | PAY | the hankies start to lower in a ripple on 'SMIL-ing' (40 f, left to right); the guards' hands drop 8 f later; the sun breaks through from this frame (30 f) |
| 42 | cried | 4421 | 4422 | 4422 | 4421-4424 | G20a minor | the boatman holds out the folded hanky (10 f, 3 % settle) |
| 43 | smiling? | 4552 | 4553 | 4553 | 4552-4555 | G20b | the young king's hands fold the boatman's hand back over the hanky; the boatman looks down (10 f, both on the same frames) |
| 45 | palace, | 4785 | 4784 | 4784 | 4782-4786 |  | his eyes soften and lower (12 f, no overshoot) |
| 46 | built | 4858 | 4857 | 4858 | 4855-4859 |  | the sun clears the hill: light floods the slopes and the palace (30 f out_cubic from 'BUILT') |
| 47 | anymore. | 5043 | 5042 | 5042 | 5040-5044 |  | birds lift off the orchard; a chimney puffs (no overshoot) |
| 48 | homes, | 5146 | 5145 | 5145 | 5143-5147 |  | a door opens and a woman steps out waving (10 f) |
| 49 | waiting | 5218 | 5217 | 5217 | 5215-5219 |  | every arm goes up waving (12 f each, staggered 2 f; the first lands on 'WAIT-ing') |
| 52 | life. | 5511 | 5510 | 5511 | 5508-5512 |  | the sun clears a cloud: the hill brightens (24 f out_cubic) |
| 54 | energy, | 5751 | 5750 | 5750 | 5748-5752 |  | new drawing: he springs toward the door (6 px settle, out_cubic, no overshoot) |
| 56 | throne. | 5959 | 5958 | 5957 | 5956-5960 |  | the light shaft settles on the throne (24 f in_out, arriving on 'THRONE') |
| 57 | palace | 6078 | 6077 | 6077 | 6075-6079 |  | he half turns toward the doors (12 f, eyes lead, no overshoot) |
| 59 | live | 6233 | 6232 | 6232 | 6230-6234 |  | he looks up into the sunrise and smiles (12 f, eyes lead, no overshoot) |
