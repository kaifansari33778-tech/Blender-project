# fish_market: motion notes for the Choreographer (from the Director)

Director, 2026-12-10, written by `work/director_shotlist_full.py` from `shotlist_full.json`. You write `beats_full.json` (read by `build/timeline.py`, format: video/musashi/beats_spec.md section M; model: video/crow_resentment/beats_full.json) and your own motion notes for the Artists. Global frames at 60 fps; voice v2 locked (3348 frames, end card from 3189).

## Rules for this video

- Motion grammar (REFERENCE_MOTION_RULES, user 2026-12-05): pose, hand and face changes are 1-2 f swaps to NEW drawings, held on twos, with a small overshoot and a 4-8 f settle; only the camera, sliding layers (mist, smoke, rain, the pan) and light move smoothly. Big changes (the landing in 12, the builder look in 18, the tug in 11) are cuts to new drawings.
- No beat in the first 15 f after a cut or the last 24 f before the next (the generator checks it). Jokes land on the stressed word + 1 f.
- Holds must live: breathing 2-3 px over 120-150 f, blinks of 3 f (never on shocked or statue faces), a camera drift of at least 0.5 px a frame except the locked shots (2, 9, 19).
- Shot 1's hero is a STATUE: no breathing on him in 1-2 (the market breathes around him).
- Shot 15 is ONE continuous eased pan (in_out_cubic) that settles on 'four.' + 1; then 60 f of hold with only sigh puffs.
- Quiet zone 25-31 (from 'So before'): no pop, no snap overshoot, no bounce; every change eased 10-14 f; light and breath carry the holds.
- The 1.2 s beat after 'sticks.' (f2344-2441) is held on 24: the shrug-smile lands by f2385 and then only breath and the lamp move.
- No shake anywhere (no impacts in this story).

## The beats and frames, shot by shot

Every beat below is already anchored to its word in words.json (index i) and placed at word frame + offset; joke beats are +1 (the lead's rule). Window per shot: no beat in the first 15 f after the cut or the last 24 f before the next cut (the generator checks it). `set` = the drawing the Artist swaps to on that beat; you own the frames either side (wind-up, overshoot, settle).

### Shot 1  f0-124 (2.08 s)  LOW ACROSS THE ICE: a real fish's glassy eye huge in the near tray, the hero rigid behind the counter, racked into focus

- Words: "Stand in a fish market from morning to"
- Camera: pull back + rack 1.10 -> 1.00 about [560, 900] (eased pull back over the first 40 f while the focus racks from the fish to the hero (the fish softens, the hero sharpens by 'fish' f39))
- Actors at the cut: hero = `statue_34L_low` (the rigid clutch; this exact drawing returns in 2); fishmonger = `lift_smile` (far right); crowd = `shoppers_pass` (two soft shoppers); fish = `near_profile_eye` (the near fish)
- **f89** (i7 'morning' f88 +1) [swap] behind him the day bustles: the fishmonger slaps a fish down and a shopper squeezes past (background swap); the hero does not move one pixel  -> set fishmonger=`slap`, crowd=`squeeze`
- Notes: Pull and rack done by f40; the hero is a held drawing all shot (no breathing on him: he is a statue; the market breathes around him). The background swap on 'morning' is on twos.


### Shot 2  f125-184 (1.00 s)  SAME LOW ACROSS THE ICE, NIGHT: the market empty and dark, the hero still standing in the exact same pose

- Words: "night."
- Camera: locked 1.00 -> 1.00 about [560, 900] (locked: the deadpan rhyme (no drift))
- Actors at the cut: hero = `statue_34L_low` (the same drawing as 1); fishmonger = `shutter_pull` (at the right edge); bulb = `swing` (a slow 90 f pendulum)
- **f145** (i9 'night.' f125 +20) [swap] the fishmonger stops pulling, turns his head to the hero and blinks once (3 f shut), mouth a small 'o'  -> set fishmonger=`shutter_stare_blink`
- Notes: Camera locked. The bulb swings on a sine (smooth). The fishmonger's turn is a 2 f swap with a 4 f settle; blink 3 f.


### Shot 3  f185-286 (1.70 s)  CLOSE THREE-QUARTER FROM HIS LEFT across the counter: hands up, and the drop lands on the plan

- Words: "Don't touch a thing."
- Camera: slow push 1.00 -> 1.04 about [540, 900] (push toward the notebook)
- Actors at the cut: hero = `handsup_34R` (the not-touching pose); fish = `held_by_monger`; notebook = `clean_under_arm`
- **f204** (i11 'touch' f203 +1) [swap] the fishmonger's slap: the fish lands on the ice, tail flicks (3 drawings on twos)  -> set fish=`slap_flick`
- **f223** (i13 'thing.' f222 +1) [hit] ONE fat glinting drop arcs up and lands dead centre on MY 5-YEAR PLAN (R1); a tiny splash ring  -> set notebook=`drop`
- **f240** (i13 'thing.' f222 +18) [swap] he looks slowly down at the drop (eyes lead by 3 f, head tips 12 f), hands still up  -> set hero=`handsup_lookdown`
- Overlay `tag_proverb` (source_tag 'Based on an old proverb'): in at f200, slide from the left edge 10 f, eased
- Notes: Hands-up drawing at the cut (no beat in the first 15 f). Drop: an arc of 18 f eased, lands on the stressed vowel of 'thing' + 1. The look-down is the 12 f head tip after the eyes.


### Shot 4  f287-430 (2.40 s)  HIGH FROM THE STAIRS: home, the dog glued to his leg, mum pinching her nose without looking up

- Words: "You'll still take the stink home with you."
- Camera: slow pull 1.05 -> 1.00 about [540, 860] (pull back as the room reacts)
- Actors at the cut: hero = `enter_34R_high` (notebook under the arm); dog = `rug_lift_head` (on the rug, head lifting); mum = `sofa_phone`
- **f332** (i18 'stink' f331 +1) [swap] mum's ball hand pinches her nose without looking up (NEW drawing); the dog jumps up, front paws on his thigh, nose glued to his pocket, tail wagging (4-drawing cycle on twos)  -> set mum=`nosepinch_phone`, dog=`jumpup_sniff`
- **f352** (i19 'home' f351 +1) [swap] the hero lifts his sleeve to his nose and sniffs (eyes shut, chin up)  -> set hero=`sleeve_sniff`
- **f380** (i21 'you.' f373 +7) [swap] a blank shrug: shoulders up, ball hands out, nothing (the shrug drawing returns in 24)  -> set hero=`shrug_blank`
- Overlay `tag_proverb` (source_tag 'Based on an old proverb'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Dog cycle on twos from 'stink'; the sniff and the shrug are swaps with 4-6 f settles; hold the shrug still 24 f.


### Shot 5  f431-494 (1.07 s)  EYE LEVEL INSIDE THE DOOR: he walks in calm; two heads peek from behind the mirrored pillars

- Words: "Now do the same in a"
- Camera: slow push 1.00 -> 1.04 about [540, 760] (push toward him)
- Actors at the cut: hero = `walk_in_34L` (notebook at chest); assistants = `hidden` (behind the pillars)
- **f462** (i25 'same' f461 +1) [slide] the two assistants' heads slide out from behind the pillars, one eye each, tester tips raised (edge entrances, 10 f)  -> set assistants=`peek`
- Notes: Peek slides eased 10 f from the edge; hold still. The hero walks in place with a small bob (cycle on twos).


### Shot 6  f495-570 (1.27 s)  LOW INSIDE THE AMBUSH: two tester bottles aimed like pistols from both sides, he shields the notebook

- Words: "perfume shop."
- Camera: slow push 1.02 -> 1.06 about [520, 820] (push into the notebook)
- Actors at the cut: hero = `shield_notebook_34L_low` (turned shoulder); assistants = `aim_both` (bottles level like pistols); notebook = `drop_in_arms`
- **f522** (i29 'shop.' f521 +1) [swap] a blotter strip slides into the notebook's elastic band like a bookmark (R2); a last puff of mist  -> set notebook=`spritz_strip`
- Notes: The ambush drawing is ON the cut. Mist puffs drift smoothly. The strip slide is a 10 f ease on 'shop' + 1.


### Shot 7  f571-719 (2.48 s)  PROFILE AT THE SHELF by the window: the price under the bottle, then the clam

- Words: "Keep your wallet closed all day."
- Camera: slow drift right 1.03 -> 1.00 about [540, 760] (slow pull)
- Actors at the cut: hero = `bottle_tip_profile`; assistants = `far_soft` (assistant 2 far behind)
- **f591** (i32 'wallet' f590 +1) [swap] pupils shrink to dots, brows up (2 f swap) as he reads the tag  -> set hero=`price_read`
- **f616** (i33 'closed' f615 +1) [swap] the CLAM: he sets the bottle back with both hands, then crosses both arms over notebook and wallet on his chest, chin down (new drawing)  -> set hero=`wallet_clam`
- **f663** (i35 'day.' f662 +1) [light] the window light warms from daylight to evening gold over 30 f (a light change in a fixed frame, linear-light fit, no flash)
- Notes: Swaps with 4-6 f settles; the light warm-up 30 f eased in linear light; hold the clam still 30 f.


### Shot 8  f720-778 (0.98 s)  HIGH OVER THE PARTITION: a ring of tilted sniffing heads around one upright head

- Words: "People will still ask"
- Camera: slow push 1.00 -> 1.04 about [540, 700] (push into the ring)
- Actors at the cut: hero = `desk_upright_34`; colleagues = `lean_in_two` (1 left, 2 right)
- **f744** (i38 'still' f743 +1) [slide] colleague 3's head rises over the far partition, eyes shut, nose up (edge entrance 10 f)  -> set colleagues=`third_rises`
- Notes: Leaning colleagues breathe in on a slow cycle (shoulders rise); the rise is an eased slide.


### Shot 9  f779-867 (1.48 s)  CLOSE AT EYE LEVEL: he glances down at his plain hoodie, then turns to the lens with a tiny smug half-smile

- Words: "what you're wearing."
- Camera: locked 1.00 -> 1.00 about [540, 640] (locked for the deadpan look to camera)
- Actors at the cut: hero = `close_34R`; colleagues = `soft_edges` (two blissful faces, soft)
- **f799** (i42 'wearing.' f798 +1) [swap] eyes drop to his plain hoodie (dots lead the head by 3 f)  -> set hero=`glance_down`
- **f828** (i42 'wearing.' f798 +30) [swap] the turn to the lens: three-quarter, quarter, front (drawings on twos), landing on the tiny smug half-smile and one brow up; hold dead still  -> set hero=`smug_to_lens`
- Notes: Camera LOCKED. Eyes first, then the 3-drawing head turn on twos; then 30 f of total stillness to the cut (the P5 pause).


### Shot 10  f868-996 (2.15 s)  EYE LEVEL BETWEEN THE TWO DOORS: the fish market's aqua door left, the perfume shop's pink door right, him in the middle

- Words: "You didn't choose either smell."
- Camera: slow push 1.00 -> 1.04 about [540, 720] (push in)
- Actors at the cut: hero = `between_doors_34`
- **f900** (i45 'choose' f899 +1) [swap] left sleeve to the nose; a small fly circles it (a 6-drawing loop)  -> set hero=`sniff_left`
- **f943** (i47 'smell.' f942 +1) [swap] right sleeve to the nose; a faint pink shimmer rises; he frowns  -> set hero=`sniff_right_frown`
- Notes: Two sniff swaps with 4 f settles; the fly loops; the shimmer rises over 20 f.


### Shot 11  f997-1127 (2.18 s)  HIGH FROM A FIRST-FLOOR WINDOW: the tug-of-war across the pavement

- Words: "The room chose it for you."
- Camera: slow push 1.00 -> 1.03 about [540, 800] (slow push)
- Actors at the cut: hero = `grabbed_both` (just taken by both arms); fishmonger = `reach_from_door`; assistants = `reach_from_door` (assistant 1)
- **f1031** (i50 'chose' f1030 +1) [swap] the tug: both pull, he stretches, feet slide 30 px (NEW drawing)  -> set hero=`tug_stretched`, fishmonger=`tug_pull`, assistants=`tug_pull`
- **f1070** (i53 'you.' f1069 +1) [slide] a second small slide of his feet toward the left door, then back (eased 12 f each)
- Notes: The tug is a new drawing; the feet slide eased; the pullers lean on a slow 2-drawing cycle.


### Shot 12  f1128-1265 (2.30 s)  EYE LEVEL ACROSS THE CAFE TABLE: he has just landed in the chair, and three grey heads turn to him at once

- Words: "And your friends are a room too."
- Camera: slow push 1.00 -> 1.04 about [520, 700] (push)
- Actors at the cut: hero = `landing_slump_34R` (just landed); complainers = `slumped_inward`
- **f1196** (i59 'room' f1195 +1) [swap] the three complainers turn their heads to him in one movement (one drawing each, swapped together)  -> set complainers=`unison_turn`
- Overlay `tag_hatfield` (source_tag 'Hatfield et al., 1993'): in at f1143, slide from the left edge 10 f, eased
- Notes: The landing drawing is ON the cut with a 6 f settle (a small bounce of the shoulders); the unison turn is a 2 f swap.


### Shot 13  f1266-1341 (1.27 s)  LOW ACROSS THE TABLE: the three complainers in rows up the frame, the hero's warm shoulder and cheek at the near edge

- Words: "Sit with three people who"
- Camera: slow drift up 1.02 -> 1.00 about [540, 700] (slow pull)
- Actors at the cut: complainers = `moan_trio`; hero = `edge_shoulder` (near-left edge)
- **f1288** (i63 'three' f1287 +1) [swap] the doom-scroller turns his phone round to show the others (blank glow); the sigher's breath puff  -> set complainers=`phone_show`
- Overlay `tag_smr` (source_tag 'Schwartz-Mette & Rose, 2012'): in at f1281, slide from the left edge 10 f, eased
- Notes: Phone turn eased 10 f; breath puff 20 f.


### Shot 14  f1342-1454 (1.88 s)  HIGH FROM THE WINDOW: a gold sunbeam lands on the grey table; the eye-roller pulls the blind down without unfolding her arms

- Words: "complain all day."
- Camera: slow push 1.00 -> 1.03 about [540, 800] (push)
- Actors at the cut: complainers = `table_from_high`; hero = `upright_lap_notebook`
- **f1395** (i68 'day.' f1394 +1) [light] the SUNBEAM: a warm gold shaft and bounce on the faces (eased 12 f); all three turn to it (one 12 f turn)  -> set complainers=`squint_up`
- **f1422** (i68 'day.' f1394 +28) [swap] the eye-roller tugs the blind down (3 drawings): the bar drops through the top band, the light goes back to grey (10 f)  -> set complainers=`blind_tug`
- Overlay `tag_smr` (source_tag 'Schwartz-Mette & Rose, 2012'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Light in 12 f, hold 28 f, the blind tug 3 drawings on twos, light out 10 f; no flash (fit in linear light).


### Shot 15  f1455-1584 (2.17 s)  ONE CONTINUOUS EASED PAN along the table at eye level: slump, slump, slump, and the fourth slump is him

- Words: "And soon there are four."
- Camera: pan 1.00 -> 1.00 about [540, 760] (ONE continuous eased pan left to right across a 2.4x wide drawing (pan_x 0 -> 1, in_out_cubic, settle on 'four' +1); keyed by the Choreographer as camera pan_x)
- Actors at the cut: complainers = `slump_row`; hero = `slump_copy` (copy of the sigher's drawing, recoloured)
- **f1516** (i73 'four.' f1515 +1) [camera] the pan SETTLES on the hero; a tiny sigh-puff from him in sync with the sigher's  -> set hero=`slump_copy_sigh`
- Notes: Pan eased over the shot to the settle on 'four' +1, then hold 60 f (the P8 pause) with only the sigh-puffs moving.


### Shot 16  f1585-1657 (1.22 s)  BENCH LEVEL AT THE NEAR END (WS_BENCH_LOW): the hero stiff at the end of the bench, the three builders leaning in to the work behind him

- Words: "Sit with three people who are"
- Camera: slow push 1.00 -> 1.04 about [560, 700] (push)
- Actors at the cut: hero = `stiff_clutch_34L_bench`; builders = `lean_in_bench`
- **f1607** (i76 'three' f1606 +1) [swap] a small spark at the tinkerer's iron and a curl of solder smoke; the planner turns to the board  -> set builders=`work_beat`
- Notes: Builders breathe and work on slow cycles; the spark is a 4 f flash on the iron.


### Shot 17  f1658-1733 (1.27 s)  HIGH OVER THE BENCH (WS_BENCH_HIGH): the planner's ball hands sketching a diagram in the hero's open notebook

- Words: "building something."
- Camera: slow push 1.00 -> 1.05 about [540, 860] (push into the page)
- Actors at the cut: planner = `sketching_high`; hero = `watching_down`; notebook = `open_sketching`
- **f1678** (i81 'something.' f1677 +1) [slide] the planner slides the notebook back across to the hero (eased 12 f); the hero's brows go up  -> set hero=`brows_up`
- Notes: Marker lines draw on with a write-on ease; the slide is an eased 12 f.


### Shot 18  f1734-1792 (0.98 s)  WS_BENCH_LOW AGAIN, LATER: the same frame as 16, but he is now hunched over the bench in goggles, gluing

- Words: "And one day you"
- Camera: slow push 1.00 -> 1.03 about [560, 720] (push)
- Actors at the cut: hero = `builder_gluing_34L` (the new look); builders = `lean_in_bench`
- no beat: the picture is complete at the cut
- Notes: No beat (59 f): a small glue-gun dab cycle and breathing only.


### Shot 19  f1793-1931 (2.32 s)  CLOSE AT HIS EYE LEVEL from the tinkerer's side: the double-take at his own glue gun and goggles, to the lens

- Words: "catch yourself building too."
- Camera: locked 1.00 -> 1.00 about [540, 640] (locked for the double-take)
- Actors at the cut: hero = `close_34R_builder`
- **f1808** (i87 'yourself' f1804 +4) [swap] eyes slide down to the glue gun in his own hand (dots lead), then up to the goggles on his brow  -> set hero=`eyes_down_up`
- **f1840** (i88 'building' f1839 +1) [swap] DOUBLE-TAKE to the lens: round eyes, 2 f swap, hold 18 f  -> set hero=`doubletake_lens`
- **f1860** (i89 'too.' f1859 +1) [swap] a shrug and a small smile, back to gluing (eyes off the lens)  -> set hero=`shrug_smile_glue`
- Overlay `tag_nanda` (source_tag 'Nanda & Sørensen, 2010'): in at f1808, slide from the left edge 10 f, eased
- Notes: Camera locked. The eyes lead each head move by 3 f; the double-take is a 2 f swap with a small overshoot (no shake); hold.


### Shot 20  f1932-2024 (1.55 s)  EYE LEVEL, TWO IN DEPTH: he explains to the maker with the planner's exact hand gesture; the planner behind does the same

- Words: "You pick up how they talk,"
- Camera: slow push 1.00 -> 1.04 about [560, 620] (push)
- Actors at the cut: hero = `explaining_34R`; planner = `at_board`
- **f1981** (i95 'talk,' f1980 +1) [swap] the hero's hand lands in the planner's exact gesture at the same moment as the planner's (both swaps together)  -> set hero=`gesture_copy`, planner=`gesture`
- Overlay `tag_mas` (source_tag 'Mas & Moretti, 2009'): in at f1947, slide from the left edge 10 f, eased
- Notes: The two gesture swaps land together on 'talk' +1; the mouth on twos while 'talk' is spoken.


### Shot 21  f2025-2088 (1.07 s)  HIGH OVER THE BENCH (WS_BENCH_HIGH): he rolls his second sleeve exactly the way the tinkerer rolls hers

- Words: "how they work,"
- Camera: slow push 1.00 -> 1.04 about [560, 760] (push)
- Actors at the cut: hero = `sleeve_fold1`; tinkerer = `sleeve_fold1`
- **f2041** (i98 'work,' f2040 +1) [swap] both second folds land together (two swaps)  -> set hero=`sleeve_fold2`, tinkerer=`sleeve_fold2`
- Overlay `tag_mas` (source_tag 'Mas & Moretti, 2009'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: One beat; hold.


### Shot 22  f2089-2219 (2.18 s)  LOW AT THE WHITEBOARD (WS_BOARD_LOW): he looks up at the board, then draws a big circle round his own box

- Words: "what they believe is possible."
- Camera: slow tilt up 1.00 -> 1.04 about [540, 600] (slow push and tilt toward the board)
- Actors at the cut: hero = `look_up_board`
- **f2107** (i101 'believe' f2106 +1) [swap] he raises the marker to the board  -> set hero=`marker_up`
- **f2149** (i103 'possible.' f2148 +1) [draw] the big circle draws on round his own box (write-on 14 f); his eyes widen softly  -> set hero=`eyes_widen`
- Overlay `tag_mas` (source_tag 'Mas & Moretti, 2009'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Marker raise a swap; the circle is a write-on along a path; eyes widen eased 8 f.


### Shot 23  f2220-2300 (1.35 s)  TOP-DOWN OVER THE BENCH (WS_TOP): four heads at work, nobody looking at him; the planner rubs his chin, and so does he

- Words: "Nobody forces you."
- Camera: slow rotate 1.00 -> 1.03 about [540, 800] (slow push with a 2 degree turn)
- Actors at the cut: hero = `top_working`; planner = `top_working`; builders = `top_working` (tinkerer and maker)
- **f2236** (i105 'forces' f2235 +1) [swap] the planner rubs his chin with a ball hand  -> set planner=`chin_rub`
- **f2261** (i106 'you.' f2260 +1) [swap] the hero, not looking, rubs his chin the same way  -> set hero=`chin_rub_copy`
- Overlay `tag_chartrand` (source_tag 'Chartrand & Bargh, 1999'): in at f2235, slide from the left edge 10 f, eased
- Notes: Two swaps 25 f apart; hold.


### Shot 24  f2301-2440 (2.33 s)  CLOSE, TWO IN DEPTH at the bench: the tinkerer sniffs the notebook and pinches her nose; he sniffs it and smells nothing

- Words: "It just sticks."
- Camera: slow push 1.00 -> 1.03 about [540, 760] (slow push; settles calm for the 1.2 s beat)
- Actors at the cut: hero = `cover_up_34L` (notebook closed, cover to us); tinkerer = `lean_in_sniff`
- **f2321** (i109 'sticks.' f2320 +1) [swap] the tinkerer sniffs the cover once and pinches her nose (mum's drawing, mirrored)  -> set tinkerer=`nosepinch`
- **f2350** (i109 'sticks.' f2320 +30) [swap] the hero sniffs the cover himself (eyes shut, chin up): nothing  -> set hero=`cover_sniff`
- **f2384** (i109 'sticks.' f2320 +64) [swap] the shrug from 4 and a small warm smile; hold through the voice's 1.2 s beat  -> set hero=`shrug_smile`
- Overlay `tag_chartrand` (source_tag 'Chartrand & Bargh, 1999'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Three swaps; after the last, 60 f of calm hold (breath, the lamp flicker only): the voice's 1.2 s beat before the sincere turn.


### Shot 25  f2441-2520 (1.33 s)  PROFILE AT THE BENCH, the dusk window behind: he holds the closed notebook and looks at it, then lays it down

- Words: "So before you plan your next"
- Camera: slow push 1.00 -> 1.03 about [600, 760] (slow push)
- Actors at the cut: hero = `profile_bench_dusk`
- **f2479** (i113 'plan' f2478 +1) [swap] he lays the notebook down flat on the bench, both ball hands on it (quiet, eased 12 f)  -> set hero=`lay_down`
- Notes: One soft swap; breathing; the window light deepens 2 % over the shot.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 26  f2521-2584 (1.07 s)  TOP-DOWN ON THE COVER (WS_TOP): MY 5-YEAR PLAN under his ball hands, his face above looking down at it

- Words: "five years,"
- Camera: slow push 1.00 -> 1.04 about [540, 800] (slow push into the title)
- Actors at the cut: hero = `top_face_down`; notebook = `cover_all_marks_top`
- no beat: the picture is complete at the cut
- Notes: No beat (64 f): push only; the light rakes 1 % warmer.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 27  f2585-2692 (1.80 s)  EYE LEVEL, SLOW PULL ALONG THE BENCH: he looks up, and the people sitting next to him come into frame

- Words: "look at who's sitting next to you."
- Camera: slow pull right 1.06 -> 1.00 about [700, 700] (slow eased pull back and right to reveal the two beside him)
- Actors at the cut: hero = `look_up_34R`; builders = `dusk_working` (planner and tinkerer)
- **f2600** (i120 'who's' f2599 +1) [swap] he turns his head to them (eyes first)  -> set hero=`turn_to_them`
- Notes: One head turn swap with a 6 f settle; slow camera.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 28  f2693-2792 (1.67 s)  HIGH OVER THE OPEN NOTEBOOK (WS_BENCH_HIGH): every room in its pages, and three hands adding to the newest page

- Words: "They're already writing it."
- Camera: slow push 1.00 -> 1.05 about [540, 860] (slow push into the newest page)
- Actors at the cut: hero = `high_face_down`; planner = `high_face_down`; notebook = `spread_all_rooms`
- **f2732** (i127 'writing' f2731 +1) [draw] the three pencils add lines to the newest page together (write-on, quiet)  -> set notebook=`spread_writing`
- Notes: Write-on lines only; no pop; the lamp warms the page edges.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 29  f2793-2922 (2.17 s)  OVER THE TINKERER'S SHOULDER, CLOSE: she guides his ball hand on the soldering iron; the glow lights his face

- Words: "Pick the ones who teach you something."
- Camera: slow push 1.00 -> 1.04 about [600, 760] (slow push)
- Actors at the cut: tinkerer = `ots_guide`; hero = `solder_learn`
- **f2845** (i133 'teach' f2844 +1) [light] the solder glow brightens and lights his face; his small smile (quiet, eased 12 f)  -> set hero=`gets_it_smile`
- Notes: Light eased; one face swap; no pop.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 30  f2923-3046 (2.07 s)  FROM THE WORKSHOP DOOR (WS_DOOR) looking out: he holds the warm door, across the blue street the grey cafe window

- Words: "Because you're not only picking company,"
- Camera: slow push 1.00 -> 1.03 about [600, 700] (slow push)
- Actors at the cut: hero = `door_look_out`
- **f2983** (i141 'company,' f2982 +1) [swap] he turns his head back toward the warm workshop (eyes first), calm  -> set hero=`turn_back_in`
- Notes: One turn swap with a 6 f settle; slow camera.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 31  f3047-3188 (2.37 s)  BENCH LEVEL AT THE NEAR END (WS_BENCH_LOW), answering frame 1: a newcomer clutches her notebook exactly as he once did; he slides her a pencil

- Words: "you're picking who you turn into."
- Camera: slow push 1.00 -> 1.04 about [520, 760] (slow push to the end card)
- Actors at the cut: newcomer = `statue_clutch_34R_low` (the frame-1 pose mirrored); hero = `offer_pencil_lean`
- **f3113** (i146 'turn' f3112 +1) [swap] one of her ball hands leaves the notebook and reaches toward the pencil (eased 12 f, sincere, no snap)  -> set newcomer=`reach_pencil`
- Notes: The reach is the only beat; the shot runs to the card at 3189 (hard cut, no fade).
- Quiet: yes (no bounce, no pop, no gag)

### End card  f3189-3347

Card whole on its first frame (3189); nothing but the ring glint loop. No caption from 3189 (CTA phrases 58-59 hidden).

## Counts

- Cuts 31, beats 45, timed changes 76 (1.36 a second, at most 3 in one second).

<!-- CHOREOGRAPHER SECTION (written by work/choreo/make_beats_full.py; everything below is regenerated) -->

# Choreographer: how everything moves (for Artists A, B, C), 2026-12-10

From `work/choreo/make_beats_full.py` (+ `check_full.py`), which writes `beats_full.json` (read by `build/timeline.py`; `FISH_BEATS` or the default next to shotlist_full.json), `work/choreo/selfcheck_full.json` and `work/choreo/swaps_full.txt`. Voice v2, 3348 frames, end card from 3189. Global frames at 60 fps. The Director's notes above stay as the brief; where this section differs, this section is what `beats_full.json` does.

## How to read the beats (every shot)

- **drawing / drawing_b / blend.** Every actor carries `drawing` (A), `drawing_b` (B) and `blend`. **blend >= .5 means drawing B is on screen** (a swap). Where a row below says *eased* (head turns, the look down in 3, the phone turn, the quiet-zone changes 25-31), draw the in-between by blend (lerp the head, arms, pupils, lids; slide the strip in 6) instead of switching at .5. blend runs a little past 1 (1.04-1.06) for 4-6 f after a swap: that is the settle; draw B there. Never past 1 in the quiet zone (2441-3188). Ids are exactly the Director's (shotlist_full.json / artist_requests.md).
- **Swaps** are 2 f: blend 0 on L-1, .5 on L (B on screen), 1.0x on L+1. **Turns on twos** (9 the look to the lens, 14 the blind tug): blend 0 / .5 / 1, each held 2 f; blend .5 is the MIDDLE drawing of the three (the quarter view in 9, the middle tug in 14).
- **Ones.** Every actor is on ones (`on` 1); draw at sub-pixel positions. Cycles are `cyc` saw channels 0-1 (drawing = floor(cyc x n)): the fish tail flick (3), the dog's tail (4), the walk in place (5), the fly (10), the pullers' lean (11), the builders' work (16, 23, 27), the glue dab (18).
- **dx, dy** are screen px added to the placed actor (breath 1.5-2.5 px on 120-150 f; the wind-ups in 7, 19, 24). There are NO size keys on any actor and no shake. `blink` True = shut (3 f). `mouth` = 'open' / 'mid' / 'shut' (13 the complainers, 20 the hero and the planner), from the voice on a 2 f grid.
- **Other channels:** `pupil` (eyes lead: 0 rest, 1 the target; 19: -1 down to the glue gun, +1 up to the goggles), `pass` (1), `drop` / `splash` (3), `slide` (5, 17), `puff` (6, 13, 15), `rise` (8), `sniff` (8, 9: -1..1 shoulders), `shimmer` (10), `feet` (11, px), `bar` (14), `smoke` (16), `write` (17, 28), `circle` (22), all 0-1 unless noted.
- **Light** (`st['light']`): `glitter` (1), `warm` (7, 26), `sun` (14), `spark` (16), `lamp` (24 flicker, 28), `dusk` (25), `glow` (29). Fit every light change in linear light; nothing flashes. **bg loops** (`st['bg']`): `mist` drift (6), `rain` fall (12, 13), `smoke` rise (29), phase 0-1.
- **Camera** through `scenelib.camera(c, st)`: every shot drifts linearly (push or pull, scale never under 1.0), fast enough that the mean picture point moves >= 0.5 px a frame (lead rule), the Director's locked shots (2, 9, 19) included. 1 adds the eased pull (+0.04 out_cubic) and `rack` 0-1 to 'fish'; 15 the pan `pan_x` 0 -> -1512 px (2.4x panorama) to 'four'; 22 the tilt `pan_y` 0 -> +40 px; 23 `rot` 0 -> 2 deg; 27 the reveal pull (+0.05 in_out) and `cx` +40.
- **Overlays**: the source tags slide in from the left over 10 f from the Director's at_frame (`p` 0-1) and are static (p = 1) on the shots they are carried over.

## Batch A - Artist A: shots 1-4, 24

### Shot 1   frames 0-124   "Stand in a fish market from morning to"   camera pull 1.148 -> 1.0 about [560, 900] (5.23 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `statue_34L_low` | the rigid clutch; NOTHING moves on him (no breath, no blink): the statue |
| fishmonger | `lift_smile` | far right, lifting a fish, smiling |
| fishmonger | `slap` | slaps the fish down |
| crowd | `shoppers_pass` | two soft shoppers |
| crowd | `squeeze` | a shopper squeezing past: `pass` 0-1 = across the aisle |
| fish | `near_profile_eye` | the near fish, glassy eye to the lens (softens as `rack` goes 0 -> 1) |

| frame | who | what |
|---|---|---|
| 0 | camera | OPEN on the fish eye: the eased pull-back 1.148 -> 1.0 (out_cubic, +0.04 on top of the linear drift) and the focus rack `rack` 0 -> 1 (in_out) both land on 45 ('FISH' S 44 + 1, G1); then the linear drift alone |
| 0 | hero | the STATUE: statue_34L_low all shot, no breath, no blink, no key (pixel-still inside the camera) |
| 90 | fishmonger + crowd | 'MOR-ning' (S 91 hedge): slap on 90 (2 f, blend 1.05 -> 1 over 6 f); the shopper swaps to `squeeze` on 90 and crosses `pass` 0 -> 1 linear 90-120 |

**Swap frames (B first on screen):** 90 fishmonger->slap, 90 crowd->squeeze

**Reads:** camera reads `rack` 0-1 (0 = fish sharp, 1 = hero sharp); hero statue_34L_low static; fishmonger lift_smile -> slap (dy breath); crowd shoppers_pass -> squeeze reads pass 0-1; fish near_profile_eye static; light glitter

### Shot 2   frames 125-184   "night."   camera push 1.0 -> 1.0514 about [560, 900] (5.23 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `statue_34L_low` | the same drawing as 1, pixel for pixel; no breath, no blink |
| fishmonger | `shutter_pull` | at the right edge pulling the shutter: `dy` bob |
| fishmonger | `shutter_stare_blink` | stops, head turned to the hero, small 'o' mouth (blink via st['actors']['fishmonger']['blink']) |
| bulb | `swing` | a slow pendulum: `rot_add` degrees |

| frame | who | what |
|---|---|---|
| 125 | all | GILLIGAN CUT on 'night' (S 126): the same framing as the end of 1 (scale 1.0, about [560, 900]); the Director's lock gives way to the lead's drift rule: a slow linear push 1.0 -> 1.0514. The hero: the shot-1 drawing, nothing moves on him |
| 145 | fishmonger | stops and turns on 145 (2 f, 1.04 -> 1 over 4 f); one blink 157-159 (3 f shut); the shutter bob 2 px stops on a zero at 143; the bulb swings 6 deg on a 90 f sine all shot |

**Swap frames (B first on screen):** 145 fishmonger->shutter_stare_blink

**Reads:** hero statue_34L_low static; fishmonger shutter_pull (dy) -> shutter_stare_blink, blink; bulb swing reads rot_add (deg, pivot at the flex top)

### Shot 3   frames 185-286   "Don't touch a thing."   camera push 1.0 -> 1.088 about [540, 900] (5.23 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `handsup_34R` | hands up, palms out; `pupil` 0-1 = eyes straight -> down (lead the head) |
| hero | `handsup_lookdown` | hands still up, head tipped down to the drop (eased 12 f: lerp the head by blend) |
| fish | `held_by_monger` | the fish held up by the fishmonger's ball hands |
| fish | `slap_flick` | slapped on the ice; `cyc` saw = 3 tail-flick drawings on twos; `drop` 0-1 = the fat drop's flight (uniform t on a parabola = gravity) to the cover |
| notebook | `clean_under_arm` | clean, pinned under one arm |
| notebook | `drop` | the drop dead centre on MY 5-YEAR PLAN; `splash` 0-1 = the tiny splash ring |

| frame | who | what |
|---|---|---|
| 185 | hero | OPEN on the readable hands-up pose; breath 2.5 px; one blink 225 (wary, not shocked) |
| 200 | tag_proverb | slides in 200-210 (the Director's 200) |
| 209 | fish | 'TOUCH' (S 208): slap_flick on 209; `cyc` saw 6 f (3 drawings on twos) 209-221 |
| 219 | fish (drop) | the drop leaves the flicking tail on 219: `drop` 0 -> 1 linear (uniform t on a parabola = gravity), lands 237 |
| 237 | notebook | 'THING' (S 236): notebook -> drop on 237 (2 f, no overshoot: it is a splash, not a pose); `splash` 0 -> 1 out_cubic 237-249 |
| 256 | hero | the slow look down: pupils 256-262, the head eases 259-271 (in_out; mid 265); held 16 f to the cut |

**Swap frames (B first on screen):** 209 fish->slap_flick, 237 notebook->drop, 265 hero->handsup_lookdown (eased 259-271, mid)

**Reads:** hero handsup_34R (pupil 0-1, dy, blink) -> handsup_lookdown (eased); fish held_by_monger -> slap_flick reads cyc (saw, 3 drawings) and drop 0-1 (the drop's flight); notebook clean_under_arm -> drop reads splash 0-1; tag_proverb slide

### Shot 4   frames 287-430   "You'll still take the stink home with you."   camera pull 1.124 -> 1.0 about [540, 860] (5.2 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `enter_34R_high` | entering, notebook under the arm |
| hero | `sleeve_sniff` | sleeve to the nose, eyes shut, chin up |
| hero | `shrug_blank` | the blank shrug (returns in 24) |
| dog | `rug_lift_head` | on the rug, head lifting |
| dog | `jumpup_sniff` | up on its hind legs, front paws on his thigh, nose to the pocket; `cyc` saw = 4 tail drawings on twos |
| mum | `sofa_phone` | on the sofa, eyes on the phone |
| mum | `nosepinch_phone` | pinches her nose, eyes still on the phone |

| frame | who | what |
|---|---|---|
| 287 | all | OPEN: the hero entering under the evening lamp, the dog's head lifting on the rug, mum on her phone. Blinks: mum 309, hero 317 |
| 342 | mum + dog | 'STINK' (S 341): mum's pinch and the dog's jump on the same frame 342 (2 f, 1.05 -> 1 over 6 f); the tail wags on twos (`cyc` 8 f) to the cut |
| 357 | hero | 'HOME' (S 354): the sleeve sniff on 357 = S + 3 (15 f after 'stink': the vowels are only 13 f apart) |
| 389 | hero | the blank SHRUG on 389, the first silent frame after 'you.' (S 378; the Director had 380 = 23 f after the sniff, under one accent a second); 1.06 -> 1 over 6 f, then held still 35 f to the cut (breath stops 387) |

**Swap frames (B first on screen):** 342 mum->nosepinch_phone, 342 dog->jumpup_sniff, 357 hero->sleeve_sniff, 389 hero->shrug_blank

**Reads:** hero enter_34R_high -> sleeve_sniff -> shrug_blank (dy, blink); dog rug_lift_head -> jumpup_sniff (cyc saw = 4 tail drawings, dy); mum sofa_phone -> nosepinch_phone (dy, blink); tag_proverb static

### Shot 24   frames 2301-2440   "It just sticks."   camera push 1.0 -> 1.1176 about [540, 760] (5.08 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `cover_up_34L` | the notebook closed, cover to us (all the marks) |
| hero | `cover_sniff` | sniffs the cover himself, eyes shut, chin up: nothing |
| hero | `shrug_smile` | the shrug from 4 and a small warm smile |
| tinkerer | `lean_in_sniff` | leaning in to the cover |
| tinkerer | `nosepinch` | pinches her nose (mum's drawing, mirrored), lids shut |

| frame | who | what |
|---|---|---|
| 2301 | all | OPEN on the cover held up to us; both breathe until 2326, then the FREEZE (20 f, only the camera drift) before the payoff |
| 2339 | tinkerer | 'STICKS' (S 2345): the sniff in 2339-2345 (dy -3, out_cubic), the PINCH on 2346 (1.06 -> 1 over 6 f), then held (lids shut: no blink) |
| 2361 | hero | cover_sniff on 2361 (1.04 -> 1 over 4 f), held 15 f; shrug_smile on 2376 (1.05 -> 1 over 4 f), at rest from 2381 |
| 2381 | hero + light | CALM 2381-2440 (60 f, the voice's 1.2 s beat): breath 2.5 px, one blink 2409, the lamp flicker +-0.03; the cut to the quiet zone on 2441 |

**Swap frames (B first on screen):** 2346 tinkerer->nosepinch, 2361 hero->cover_sniff, 2376 hero->shrug_smile

**Reads:** hero cover_up_34L -> cover_sniff -> shrug_smile (dy, blink); tinkerer lean_in_sniff -> nosepinch (dy); st['light']['lamp'] flicker; tag_chartrand static

## Batch B - Artist B: shots 5-15, 30

### Shot 5   frames 431-494   "Now do the same in a"   camera push 1.0 -> 1.0533 about [540, 760] (5.08 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `walk_in_34L` | walking in place: `cyc` saw = 2 step drawings (15 f a step), bob dy |
| assistants | `hidden` | behind the pillars |
| assistants | `peek` | one eye each round the pillar edge, tester tips raised; `slide` 0-1 = out from behind the pillars |

| frame | who | what |
|---|---|---|
| 431 | hero | walks in place: `cyc` saw 30 f (2 step drawings), bob 2.5 px on 15 f; no blink (1 s shot) |
| 459 | assistants | 'SAME' (S 468): `peek` from 459 (hidden behind the pillar edge), `slide` 0 -> 1 out_cubic 459-469; then still |

**Swap frames (B first on screen):** 459 assistants->peek

**Reads:** hero walk_in_34L (cyc saw: 2 step drawings, dy bob); assistants hidden -> peek reads slide 0-1 (0 = behind the pillar)

### Shot 6   frames 495-570   "perfume shop."   camera push 1.0 -> 1.0645 about [520, 820] (5.16 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `shield_notebook_34L_low` | turned shoulder, shielding the notebook, squinting |
| assistants | `aim_both` | bottles level like pistols; `puff` 0-1 = the last puff of mist |
| notebook | `drop_in_arms` | the drop-stained notebook in his arms |
| notebook | `spritz_strip` | the blotter strip tucked in the elastic (eased: slide the strip in by blend) |

| frame | who | what |
|---|---|---|
| 495 | all | the AMBUSH drawing is the cut (the cut on 'perfume' is the gag); mist drifts (bg mist saw 60 f); the hero breathes 2.5 px |
| 524 | notebook + assistants | 'SHOP' (S 533): the strip slides in 524-534 (eased; lerp the strip by blend); the last puff 528-548 |

**Swap frames (B first on screen):** 529 notebook->spritz_strip (eased 524-534, mid)

**Reads:** hero shield_notebook_34L_low (dy); assistants aim_both reads puff 0-1; notebook drop_in_arms -> spritz_strip (eased: the strip slides by blend); bg mist drift (saw)

### Shot 7   frames 571-719   "Keep your wallet closed all day."   camera pull 1.1252 -> 1.0 about [540, 760] (5.08 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `bottle_tip_profile` | profile tipping a bottle to read the underside |
| hero | `price_read` | pupils shrunk to dots, brows up |
| hero | `wallet_clam` | the CLAM: arms crossed over notebook and wallet, chin down |
| assistants | `far_soft` | assistant 2 far behind, soft |

| frame | who | what |
|---|---|---|
| 596 | hero | 'WAL-let' (S 597 hedge): price_read on 596 (2 f, 1.04 -> 1 over 4 f); no blink on the shocked dots |
| 618 | hero | 'CLOSED' (S 624): wind-up 618-624 (dy +3, out_cubic), CLAM on 625 (1.06 -> 1 over 6 f); one blink 649; the clam holds 44 f before the light moves |
| 669 | light | 'DAY' (S 670): `warm` 0 -> 1 in_out 669-699 (fit in linear light, no flash) |

**Swap frames (B first on screen):** 596 hero->price_read, 625 hero->wallet_clam

**Reads:** hero bottle_tip_profile -> price_read -> wallet_clam (dy, blink); assistants far_soft (dy); st['light']['warm'] 0-1 = daylight -> evening gold

### Shot 8   frames 720-778   "People will still ask"   camera push 1.0 -> 1.048 about [540, 700] (4.97 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `desk_upright_34` | seated upright, puzzled, still |
| colleagues | `lean_in_two` | 1 left, 2 right, leaning 30 deg, eyes shut, sniffing (`sniff` = shoulders rise) |
| colleagues | `third_rises` | colleague 3's head over the far partition; `rise` 0-1 = up from behind it |

| frame | who | what |
|---|---|---|
| 720 | all | the leaning colleagues sniff on a 40 f sine (`sniff`, shoulders 3 px); the hero breathes, one blink 736 |
| 746 | colleagues | 'STILL' (S 755): third_rises from 746, `rise` 0 -> 1 out_cubic 746-756 |

**Swap frames (B first on screen):** 746 colleagues->third_rises

**Reads:** hero desk_upright_34 (dy, blink); colleagues lean_in_two -> third_rises reads rise 0-1 and sniff (-1..1 shoulders)

### Shot 9   frames 779-867   "what you're wearing."   camera push 1.0 -> 1.0709 about [540, 640] (4.84 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `close_34R` | close three-quarter right; `pupil` 0-1 = eyes down to the hoodie |
| hero | `glance_down` | eyes and head down at his plain hoodie |
| hero | `smug_to_lens` | front, to the lens: tiny smug half-smile, one brow up (blend .5 = the quarter-view turn drawing) |
| colleagues | `soft_edges` | two blissful faces, soft, still sniffing |

| frame | who | what |
|---|---|---|
| 779 | camera | the Director's lock gives way to the lead's drift: a slow linear push 1.0 -> 1.0709 |
| 799 | hero | 'WEAR-ing' (S 801 hedge): pupils down 799-802, glance_down on 802 (1.04 -> 1 over 4 f) |
| 826 | hero | pupils back up 826-828; the turn on twos: the quarter drawing (blend .5) 828-829, smug_to_lens from 830; then DEAD STILL on him 38 f to the cut (no breath, no blink); only the drift and the soft colleagues' sniff move |

**Swap frames (B first on screen):** 802 hero->glance_down, 828 hero->smug_to_lens (blend .5: the middle drawing), 830 hero->smug_to_lens (twos)

**Reads:** hero close_34R (pupil 0-1) -> glance_down -> smug_to_lens: blend .5 = the quarter-view turn drawing (on twos); colleagues soft_edges (sniff)

### Shot 10   frames 868-996   "You didn't choose either smell."   camera push 1.0 -> 1.1068 about [540, 720] (5.01 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `between_doors_34` | between the two doors, notebook at the chest |
| hero | `sniff_left` | left sleeve to the nose; the fly (`cyc` saw = 6 drawings) circles it |
| hero | `sniff_right_frown` | right sleeve to the nose, frowning; `shimmer` 0-1 = the faint pink shimmer rising |

| frame | who | what |
|---|---|---|
| 904 | hero | 'CHOOSE' (S 903): sniff_left on 904 (1.04 -> 1 over 4 f); the fly `cyc` saw 12 f from 904 to the cut; blink 886 |
| 954 | hero | 'SMELL' (S 953): sniff_right_frown on 954; `shimmer` 0 -> 1 out_cubic 954-974 |

**Swap frames (B first on screen):** 904 hero->sniff_left, 954 hero->sniff_right_frown

**Reads:** hero between_doors_34 -> sniff_left -> sniff_right_frown (dy, blink); cyc saw = the fly's 6 drawings (keep circling the left sleeve); shimmer 0-1

### Shot 11   frames 997-1127   "The room chose it for you."   camera push 1.0 -> 1.1113 about [540, 800] (5.14 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `grabbed_both` | just taken by both arms; `feet` = px the feet slide (negative = toward the left door) |
| hero | `tug_stretched` | stretched in the tug, notebook under the chin |
| fishmonger | `reach_from_door` |  |
| fishmonger | `tug_pull` | pulling: `cyc` saw = 2 lean drawings |
| assistants | `reach_from_door` | assistant 1 |
| assistants | `tug_pull` | assistant 1 pulling: `cyc` saw = 2 lean drawings |

| frame | who | what |
|---|---|---|
| 1039 | hero + pullers | 'CHOSE' (S 1038): all three swap on 1039 (hero 1.05 -> 1 over 6 f); feet 0 -> -30 px out_cubic 1039-1051; the pullers' lean cycles start 1047 and 1067 (40 f each, out of step) |
| 1056 | hero | 'YOU' (S 1069 hedge): feet -30 -> -48 1056-1068, back to -30 1068-1080 (in_out) |

**Swap frames (B first on screen):** 1039 hero->tug_stretched, 1039 fishmonger->tug_pull, 1039 assistants->tug_pull

**Reads:** hero grabbed_both -> tug_stretched reads feet (px, the feet only); fishmonger and assistants reach_from_door -> tug_pull read cyc (saw, 2 lean drawings)

### Shot 12   frames 1128-1265   "And your friends are a room too."   camera push 1.0 -> 1.1134 about [520, 700] (4.96 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `landing_slump_34R` | just landed in the chair (drawn landed: no bounce on the cut) |
| complainers | `slumped_inward` | three grey heads slumped inward |
| complainers | `unison_turn` | all three heads turned to him in one movement, flat stare |

| frame | who | what |
|---|---|---|
| 1128 | hero | lands ON the cut as a drawing; the Director's 6 f shoulder bounce is dropped (user rule: nothing moves in the first 10 f after a cut); breath 2.5 px; blinks 1176, 1227 |
| 1143 | tag_hatfield | slides in 1143-1153 |
| 1197 | complainers | 'ROOM' (S 1196 hedge): unison_turn on 1197 (1.04 -> 1 over 4 f); then they stare, no breath; blink 1158 before |

**Swap frames (B first on screen):** 1197 complainers->unison_turn

**Reads:** hero landing_slump_34R (dy, blink); complainers slumped_inward -> unison_turn (dy, blink); bg rain fall (saw); tag_hatfield slide

### Shot 13   frames 1266-1341   "Sit with three people who"   camera pull 1.0621 -> 1.0 about [540, 700] (4.97 %/s linear)

| actor | drawing | what |
|---|---|---|
| complainers | `moan_trio` | eye-roller, sigher, doom-scroller, mouths moving; `puff` 0-1 = the sigher's breath puff |
| complainers | `phone_show` | the doom-scroller turns his phone round (eased 10 f: rotate the phone/arm by blend) |
| hero | `edge_shoulder` | near-left edge, shoulder and cheek |

| frame | who | what |
|---|---|---|
| 1266 | complainers | mouths moving on the voice (`mouth` 'open'/'mid'/'shut' on a 2 f grid: the moaning) |
| 1281 | tag_smr | slides in 1281-1291 |
| 1290 | complainers | 'THREE' (S 1301): the phone turn 1290-1300 (eased), the puff 1300-1320 |

**Swap frames (B first on screen):** 1295 complainers->phone_show (eased 1290-1300, mid)

**Reads:** complainers moan_trio -> phone_show (eased: the phone arm by blend), mouth, puff 0-1; hero edge_shoulder (dy); bg rain; tag_smr slide

### Shot 14   frames 1342-1454   "complain all day."   camera push 1.0 -> 1.0959 about [540, 800] (5.14 %/s linear)

| actor | drawing | what |
|---|---|---|
| complainers | `table_from_high` |  |
| complainers | `squint_up` | all three turned up to the sunbeam, squinting (one 12 f turn: lerp by blend) |
| complainers | `blind_tug` | the eye-roller tugs the blind down, arms still folded (blend .5 = the middle tug drawing, on twos); `bar` 0-1 = the blind bar dropping through the top band |
| hero | `upright_lap_notebook` | upright, notebook open on his lap, mustard and bright |

| frame | who | what |
|---|---|---|
| 1392 | light | 'DAY' (S 1403): `sun` 0 -> 1 in_out 1392-1404 |
| 1395 | complainers | the 12 f turn to the light 1395-1407 (reaction, eased; starts 3 f after the beam starts, lands 3 f after it is full) |
| 1426 | complainers + light | the blind tug on twos: middle drawing 1426-1427, blind_tug from 1428 (24 f after the beam: 29 f before the cut is the latest it may start); bar drops 1426-1432 (in_cubic); `sun` 1 -> 0 1430-1440 |

**Swap frames (B first on screen):** 1401 complainers->squint_up (eased 1395-1407, mid), 1426 complainers->blind_tug (blend .5: the middle drawing), 1428 complainers->blind_tug (twos)

**Reads:** complainers table_from_high -> squint_up (eased) -> blind_tug (blend .5 = middle tug drawing) reads bar 0-1; hero upright_lap_notebook (dy, blink); st['light']['sun'] 0-1 (fit in linear light); tag_smr static

### Shot 15   frames 1455-1584   "And soon there are four."   camera push 1.0 -> 1.1091 about [540, 760] (5.08 %/s linear)

| actor | drawing | what |
|---|---|---|
| complainers | `slump_row` | slump 1, 2, 3 along the panorama; the sigher's `puff` 0-1 |
| hero | `slump_copy` | the 4th slump: the sigher's drawing line for line, recoloured, borrowed scarf |
| hero | `slump_copy_sigh` | the same with a tiny sigh-puff (`puff` 0-1) |

| frame | who | what |
|---|---|---|
| 1455 | camera | ONE continuous pan: `pan_x` 0 -> -1512.0 px (in_out_cubic, keyed every frame) from the cut to 1524 ('FOUR' S 1523 + 1), on top of a slow linear push 1.0 -> 1.1091; then only the push. Peak speed 33 px a frame at the middle: `blur` = the pan's px a frame (apply a horizontal motion blur of that length, or none under 8) |
| 1554 | hero + complainers | the sigh swap on 1554 (no overshoot); both puffs 0 -> 1 out_cubic 1554-1574; the rest is still (P8 pause) |

**Swap frames (B first on screen):** 1554 hero->slump_copy_sigh

**Reads:** panorama 2.4x wide (2592 px): st['camera']['pan_x'] 0 .. -1512 px; complainers slump_row (dy, puff); hero slump_copy -> slump_copy_sigh reads puff 0-1; notebook under the mug (ring) drawn with the hero

### Shot 30   frames 2923-3046   "Because you're not only picking company,"   camera push 1.0 -> 1.1014 about [600, 700] (4.95 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `door_look_out` | holding the warm door, looking out; `pupil` 0-1 = eyes back toward the workshop |
| hero | `turn_back_in` | head turned back toward the warm workshop, calm (eased 12 f) |

| frame | who | what |
|---|---|---|
| 2971 | hero | QUIET. 'COM-pany' (S 2986): eyes 2971-2975, the head eases 2974-2986; blinks 2945, 3016; the far cafe figures never move |

**Swap frames (B first on screen):** 2980 hero->turn_back_in (eased 2974-2986, mid)

**Reads:** hero door_look_out (pupil) -> turn_back_in (eased), dy, blink

## Batch C - Artist C: shots 16-23, 25-29, 31

### Shot 16   frames 1585-1657   "Sit with three people who are"   camera push 1.0 -> 1.0596 about [560, 700] (4.96 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `stiff_clutch_34L_bench` | stiff clutch at the bench end, unsure |
| builders | `lean_in_bench` | three builders leaning in (`cyc` saw = slow work cycle) |
| builders | `work_beat` | the tinkerer's iron sparks, the planner turned to the board; `smoke` 0-1 = the solder curl |

| frame | who | what |
|---|---|---|
| 1616 | builders + light | 'THREE' (S 1617): work_beat on 1616 (1.04 -> 1 over 4 f); `spark` light 0 -> 1 on 1616, out by 1620; smoke 1616-1646; hero blink 1640 |

**Swap frames (B first on screen):** 1616 builders->work_beat

**Reads:** hero stiff_clutch_34L_bench (dy, blink); builders lean_in_bench (cyc saw, dy) -> work_beat reads smoke 0-1; st['light']['spark'] 0-1 (4 f, on the iron only, never full-frame)

### Shot 17   frames 1658-1733   "building something."   camera push 1.0 -> 1.065 about [540, 860] (5.2 %/s linear)

| actor | drawing | what |
|---|---|---|
| planner | `sketching_high` | sketching, seen from above; `slide` 0-1 = hands sliding the notebook back to the hero (same values as the notebook) |
| hero | `watching_down` | looking down from above |
| hero | `brows_up` | brows up (reaction) |
| notebook | `open_sketching` | open; `write` 0-1 = the diagram drawing on; `slide` 0-1 = slid back across to the hero |

| frame | who | what |
|---|---|---|
| 1658 | notebook | the diagram is already drawing on at the cut: `write` .3 -> 1 linear 1658-1683 (slow travel, like a loop) |
| 1683 | planner + notebook | 'SOME-thing' (S 1694): the slide back 1683-1695 (in_out; hands and notebook keyed with the same values) |
| 1698 | hero | brows_up on 1698 (reaction, 1.04 -> 1 over 4 f); blink 1674 |

**Swap frames (B first on screen):** 1698 hero->brows_up

**Reads:** planner sketching_high reads slide 0-1 (with the notebook); hero watching_down -> brows_up (dy, blink); notebook open_sketching reads write 0-1 and slide 0-1

### Shot 18   frames 1734-1792   "And one day you"   camera push 1.0 -> 1.0484 about [560, 720] (5.0 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `builder_gluing_34L` | the builder look: hunched gluing, goggles, pencil; `cyc` saw = 2 glue-dab drawings |
| builders | `lean_in_bench` | as 16, later light |

| frame | who | what |
|---|---|---|
| 1734 | all | no beat (the cut on 'And one day' is the time jump): glue dab `cyc` 30 f, breathing, one blink 1762 |

**Swap frames (B first on screen):** none

**Reads:** hero builder_gluing_34L (cyc saw: 2 dab drawings, dy, blink); builders lean_in_bench (dy)

### Shot 19   frames 1793-1931   "catch yourself building too."   camera push 1.0 -> 1.1112 about [540, 640] (4.84 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `close_34R_builder` | close three-quarter right, builder look; `pupil`: 0 ahead, -1 down to the glue gun, +1 up to the goggles |
| hero | `eyes_down_up` | eyes on his own glue gun, then up to the goggles (eased: the eyes by `pupil`) |
| hero | `doubletake_lens` | DOUBLE-TAKE to the lens: round eyes (the only round eyes; no blink) |
| hero | `shrug_smile_glue` | a shrug and a small smile, back to gluing, eyes off the lens |

| frame | who | what |
|---|---|---|
| 1793 | camera | the Director's lock gives way to the lead's drift: a slow linear push 1.0 -> 1.1112 |
| 1808 | hero | the eyes: pupils down 1808-1811 (cut + 15 .. 18: 'yourself' starts in the first 15 f), eyes_down_up from 1811; up to the goggles 1821-1827 ('your-SELF' S 1828) |
| 1808 | tag_nanda | slides in 1808-1818 |
| 1841 | hero | 'BUILD-ing' (S 1847): wind-up 1841-1847 (dy +4), DOUBLE-TAKE on 1848 (1.06 -> 1 over 6 f), held 27 f; no blink, no breath through it |
| 1875 | hero | 'TOO' (S 1874): shrug_smile_glue on 1875; breath from 1883; one blink 1905 |

**Swap frames (B first on screen):** 1811 hero->eyes_down_up, 1848 hero->doubletake_lens, 1875 hero->shrug_smile_glue

**Reads:** hero close_34R_builder (pupil -1..1) -> eyes_down_up -> doubletake_lens -> shrug_smile_glue (dy, blink); tag_nanda slide

### Shot 20   frames 1932-2024   "You pick up how they talk,"   camera push 1.0 -> 1.0734 about [560, 620] (4.79 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `explaining_34R` | explaining to the maker, mouth on the voice |
| hero | `gesture_copy` | his hand in the planner's exact gesture |
| planner | `at_board` | at the board, explaining |
| planner | `gesture` | the gesture (the mirror pair) |

| frame | who | what |
|---|---|---|
| 1932 | hero + planner | mouths on the voice ('open'/'mid'/'shut', 2 f grid; the planner 4 f behind and starting on 'mid') |
| 1947 | tag_mas | slides in 1947-1957; static over 21 and 22 (the one tag over 30.0-34.3 s) |
| 1989 | hero + planner | 'TALK' (S 1988): both gestures on 1989 (1.04 -> 1 over 6 f) |

**Swap frames (B first on screen):** 1989 hero->gesture_copy, 1989 planner->gesture

**Reads:** hero explaining_34R -> gesture_copy (mouth, dy, blink); planner at_board -> gesture (mouth, dy); tag_mas slide

### Shot 21   frames 2025-2088   "how they work,"   camera push 1.0 -> 1.0533 about [560, 760] (5.07 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `sleeve_fold1` | first fold (high) |
| hero | `sleeve_fold2` | second fold |
| tinkerer | `sleeve_fold1` | first fold (high) |
| tinkerer | `sleeve_fold2` | second fold |

| frame | who | what |
|---|---|---|
| 2046 | hero + tinkerer | 'WORK' (S 2047 hedge): both folds on 2046 (1.04 -> 1 over 4 f); tinkerer blink 2068 |

**Swap frames (B first on screen):** 2046 hero->sleeve_fold2, 2046 tinkerer->sleeve_fold2

**Reads:** hero and tinkerer sleeve_fold1 -> sleeve_fold2 (dy, blink); tag_mas static

### Shot 22   frames 2089-2219   "what they believe is possible."   camera push 1.0 -> 1.1027 about [540, 600] (4.74 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `look_up_board` | looking up at the board (low) |
| hero | `marker_up` | the marker raised to the board; `circle` 0-1 = the big circle drawing on round his box |
| hero | `eyes_widen` | eyes widen softly (eased 8 f) |

| frame | who | what |
|---|---|---|
| 2089 | camera | slow push 1.0 -> 1.1027 with a tilt up: `pan_y` 0 -> +40 px linear (the picture slides down) |
| 2109 | hero | 'be-LIEVE' (S 2110): marker_up on 2109 (1.04 -> 1 over 6 f); blink 2149 |
| 2152 | hero | 'POS-sible' (S 2153): `circle` 0 -> 1 in_out 2152-2166; eyes_widen eased 2166-2174; held 46 f |

**Swap frames (B first on screen):** 2109 hero->marker_up, 2170 hero->eyes_widen (eased 2166-2174, mid)

**Reads:** hero look_up_board -> marker_up (reads circle 0-1 = the write-on along its path) -> eyes_widen (eased: lids by blend), dy, blink; camera pan_y; tag_mas static

### Shot 23   frames 2220-2300   "Nobody forces you."   camera push 1.0 -> 1.0685 about [540, 800] (5.14 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `top_working` | from above, working |
| hero | `chin_rub_copy` | rubs his chin the same way, not looking |
| planner | `top_working` | from above, working |
| planner | `chin_rub` | rubs his chin with a ball hand |
| builders | `top_working` | tinkerer and maker from above, working (`cyc` saw) |

| frame | who | what |
|---|---|---|
| 2220 | camera | slow push 1.0 -> 1.0685 with a 2 deg turn (`rot` 0 -> 2 linear: bake the turn, scenelib.rk) |
| 2235 | tag_chartrand | slides in 2235-2245 |
| 2244 | planner | 'FOR-ces' (S 2245): chin_rub on 2244; hero's copy on 2261 ('YOU' S 2260 + 1): only 17 f apart on the measured vowels (the Director had 25 on word starts) |

**Swap frames (B first on screen):** 2244 planner->chin_rub, 2261 hero->chin_rub_copy

**Reads:** hero top_working -> chin_rub_copy; planner top_working -> chin_rub; builders top_working (cyc); camera rot (deg); tag_chartrand slide

### Shot 25   frames 2441-2520   "So before you plan your next"   camera push 1.0 -> 1.0666 about [600, 760] (5.06 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `profile_bench_dusk` | profile at the bench holding the closed notebook |
| hero | `lay_down` | lays it flat on the bench, both ball hands on it (eased 12 f: lerp the arms by blend) |

| frame | who | what |
|---|---|---|
| 2441 | hero | QUIET. Breath 2.5 px / 150 f; one blink 2459; light `dusk` 0 -> .02 linear |
| 2473 | hero | 'PLAN' (S 2486): lay_down eased 2473-2485 (no overshoot) |

**Swap frames (B first on screen):** 2479 hero->lay_down (eased 2473-2485, mid)

**Reads:** hero profile_bench_dusk -> lay_down (eased), dy, blink; st['light']['dusk'] 0-.02

### Shot 26   frames 2521-2584   "five years,"   camera push 1.0 -> 1.0539 about [540, 800] (5.14 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `top_face_down` | his face above, looking down at the cover |
| notebook | `cover_all_marks_top` | the cover top-down with every mark, under his ball hands |

| frame | who | what |
|---|---|---|
| 2521 | all | QUIET. No beat: the push, breath 2 px, one blink 2551; `warm` 0 -> .01 |

**Swap frames (B first on screen):** none

**Reads:** hero top_face_down (dy, blink); notebook cover_all_marks_top static; st['light']['warm'] 0-.01

### Shot 27   frames 2585-2692   "look at who's sitting next to you."   camera pull 1.1362 -> 1.0 about [700, 700] (4.83 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `look_up_34R` | looking up; `pupil` 0-1 = eyes toward them |
| hero | `turn_to_them` | head turned to the people beside him (eased 10 f) |
| builders | `dusk_working` | planner and tinkerer working at dusk |

| frame | who | what |
|---|---|---|
| 2585 | camera | QUIET. The reveal pull: linear drift plus +0.05 in_out that ends 2662 (30 f of drift alone before the cut); `cx` slides +40 px (pull back and right); 1.1362 -> 1.0 |
| 2600 | hero | 'WHO'S' (S 2605) is 20 f after the cut: eyes first 2600-2604, the head eases 2601-2611 (mid 2606 = S); blink 2641 |

**Swap frames (B first on screen):** 2606 hero->turn_to_them (eased 2601-2611, mid)

**Reads:** hero look_up_34R (pupil) -> turn_to_them (eased: lerp the head by blend), dy, blink; builders dusk_working (cyc, dy, blink)

### Shot 28   frames 2693-2792   "They're already writing it."   camera push 1.0 -> 1.0858 about [540, 860] (5.2 %/s linear)

| actor | drawing | what |
|---|---|---|
| hero | `high_face_down` | face from above, dusk |
| planner | `high_face_down` | face from above, dusk |
| notebook | `spread_all_rooms` | every room in its pages |
| notebook | `spread_writing` | three ball hands adding lines to the newest page; `write` 0-1 = the lines growing |

| frame | who | what |
|---|---|---|
| 2724 | notebook | QUIET. 'WRI-ting' (S 2737): spread_writing eased 2724-2736; `write` 0 -> 1 linear 2736-2772; lamp 0 -> .05; blinks hero 2713, planner 2773 |

**Swap frames (B first on screen):** 2730 notebook->spread_writing (eased 2724-2736, mid)

**Reads:** hero and planner high_face_down (dy, blink); notebook spread_all_rooms -> spread_writing (eased) reads write 0-1; st['light']['lamp'] 0-.05

### Shot 29   frames 2793-2922   "Pick the ones who teach you something."   camera push 1.0 -> 1.1087 about [600, 760] (5.06 %/s linear)

| actor | drawing | what |
|---|---|---|
| tinkerer | `ots_guide` | over the shoulder, guiding his ball hand on the iron |
| hero | `solder_learn` | at the iron, lit from below |
| hero | `gets_it_smile` | his small smile (eased 12 f) |

| frame | who | what |
|---|---|---|
| 2841 | light + hero | QUIET. 'TEACH' (S 2854): `glow` 0 -> 1 in_out 2841-2853; the smile eases 2847-2859; blinks 2815, 2893 |

**Swap frames (B first on screen):** 2853 hero->gets_it_smile (eased 2847-2859, mid)

**Reads:** tinkerer ots_guide (dy); hero solder_learn -> gets_it_smile (eased), dy, blink; st['light']['glow'] 0-1; bg smoke rise (saw)

### Shot 31   frames 3047-3188   "you're picking who you turn into."   camera push 1.0 -> 1.1192 about [520, 760] (5.07 %/s linear)

| actor | drawing | what |
|---|---|---|
| newcomer | `statue_clutch_34R_low` | frame 1's clutch, mirrored |
| newcomer | `reach_pencil` | one ball hand leaves the notebook toward the pencil (eased 12 f, sincere) |
| hero | `offer_pencil_lean` | leaning on the bench, offering the pencil |

| frame | who | what |
|---|---|---|
| 3047 | all | QUIET. Both breathe; hero blinks 3075, 3159; the newcomer is stiff, but alive (breath 2 px) |
| 3106 | newcomer | 'TURN' (S 3119): reach_pencil eased 3106-3118; her blink 3142; the shot runs to the card at 3189 (hard cut) |

**Swap frames (B first on screen):** 3112 newcomer->reach_pencil (eased 3106-3118, mid)

**Reads:** newcomer statue_clutch_34R_low -> reach_pencil (eased), dy, blink; hero offer_pencil_lean (dy, blink)

## End card

Frames 3189-3347: the standard UNLEARN card; no beats.

## Changes from the Director's plan

- Every beat moved from word start + 1 to the stressed vowel (+1 for jokes, -1 for the rest; table below). s/st/th/sh words moved 8-25 f ('sticks' +25, 'thing' +14, 'still' +12, 'shop' +12, 'smell' +11, 'three' +14/+11, 'something' +17, 'yourself' +24).
- Locked shots (2, 9, 19) drift (lead: >= 0.5 px a frame on every shot); 2 opens on 1's end framing, so the statue stays pixel-identical across the Gilligan cut.
- 4: 'stink' and 'home' vowels are 13 f apart: the sniff lands S + 3 (357, 15 f after the pinch); the shrug moves from 380 to 389, the first silent frame after 'you.' (one accent a second).
- 9: the look to the lens lands 830 (in the silence after 'wearing.'), then the hero is dead still to the cut (camera drift and the soft colleagues only).
- 12: the 6 f shoulder bounce on the cut is dropped (nothing moves in the first 10 f after a cut); the landing reads from the drawing.
- 14: the blind tug lands 1428 (the Director's 1422 + the late 'day' vowel would start inside the last 24 f).
- 15: `pan_x` is keyed in px (scenelib: px of the whole picture): 0 -> -1512 for a 2592 px panorama, not 0 -> 1.
- 19: the eyes go down at 1810 (cut + 17: 'yourself' starts inside the first 15 f) and up to the goggles on 'your-SELF' (1827).
- 23: the chin rubs are 17 f apart on the measured vowels (2244, 2261; the Director had 25 on word starts).
- 24 (payoff): the pinch on 'sticks' S + 1 = 2346; the hero's sniff 2361; the shrug-smile 2376, at rest from 2381: 60 f of calm to the cut.
- 27: 'who's' is 20 f after the cut: the eased turn runs 2601-2611 with its middle on the vowel. Quiet zone (25-31): every change eased 10-12 f, no overshoot, no wind-up.

## Stress table (beat words)

| word | text | word starts | S (stressed vowel) | how read |
|---|---|---|---|---|
| 4 | fish | 39 | 44 | FISH: f 36-43, i 44 (Editor 43) |
| 7 | morning | 88 | 91 | MOR-ning: hedge: 'from morning' is one voiced run 84-111 (m of 'from' into m of 'morning'); o put at 91 |
| 9 | night. | 125 | 126 | NIGHT: n 124-125, ai 126 (the cut is 125, the Gilligan cut) |
| 11 | touch | 203 | 208 | TOUCH: t burst 202, aspiration 203-206, u 207-208 (lo peak 208) |
| 13 | thing. | 222 | 236 | THING: th 222-235, i 236 |
| 18 | stink | 331 | 341 | STINK: s 330-337, t 339-340, i 341 (Editor 339) |
| 19 | home | 351 | 354 | HOME: h 351-353, o 354 |
| 21 | you. | 373 | 378 | YOU (with you): th 372-374, y 376-377, oo 378 |
| 25 | same | 461 | 468 | SAME: s 460-467, ei 468 |
| 29 | shop. | 521 | 533 | SHOP: sh 525-532, o 533 (word start 521 is the tail of 'perfume') |
| 32 | wallet | 590 | 597 | WAL-let: hedge: 'your wallet' voiced through; w dip 593-595, a 597 |
| 33 | closed | 615 | 624 | CLOSED: k 617-618, l 619-623, o 624 |
| 35 | day. | 662 | 670 | DAY: d closure 664-668, burst 669, ei 670 |
| 38 | still | 743 | 755 | STILL: s 743-751, t 752-753, burst 754, i 755 (Editor 754) |
| 42 | wearing. | 798 | 801 | WEAR-ing: hedge: 'you're wearing' voiced through; w 798-800, e 801 |
| 45 | choose | 899 | 903 | CHOOSE: ch 896-902, oo 903 |
| 47 | smell. | 942 | 953 | SMELL: s 942-950, m 951-952, e 953 |
| 50 | chose | 1030 | 1038 | CHOSE: ch 1032-1037, o 1038 |
| 53 | you. | 1069 | 1069 | YOU (for you): hedge: y glide, voiced from 1066; oo 1069 |
| 59 | room | 1195 | 1196 | ROOM: hedge: r + oo one level 1195-1206; oo 1196 |
| 63 | three | 1287 | 1301 | THREE: th 1288-1295, r 1296-1300, ee 1301 |
| 68 | day. | 1394 | 1403 | DAY: d closure 1398-1400, burst 1401-1402, ei 1403 |
| 73 | four. | 1515 | 1523 | FOUR: f 1513-1521, o 1522-1523 (lo peak 1523; Editor 1522) |
| 76 | three | 1606 | 1617 | THREE: th 1607-1612, r 1613-1616, ee 1617 |
| 81 | something. | 1677 | 1694 | SOME-thing: s 1688-1693, o 1694 (word start 1677 is the tail of 'building') |
| 87 | yourself | 1804 | 1828 | your-SELF: your 1804-1813, s 1815-1826, e 1828 |
| 88 | building | 1839 | 1847 | BUILD-ing: b closure 1840-1845, burst 1846, i 1847 (Editor 1845) |
| 89 | too. | 1859 | 1874 | TOO: t 1868-1872, oo 1874 |
| 95 | talk, | 1980 | 1988 | TALK: t burst 1982, aspiration 1983-1987, aw 1988 |
| 98 | work, | 2040 | 2047 | WORK: hedge: 'they work' voiced through 2037-2053; o put at 2047 |
| 101 | believe | 2106 | 2110 | be-LIEVE: b 2104, l 2105-2109, ee 2110 |
| 103 | possible. | 2148 | 2153 | POS-sible: p burst 2150, aspiration 2151-2152, o 2153 |
| 105 | forces | 2235 | 2245 | FOR-ces: f 2237-2243, o 2245 |
| 106 | you. | 2260 | 2260 | YOU: s of 'forces' 2253-2258, y 2259, oo 2260 |
| 109 | sticks. | 2320 | 2345 | STICKS: st of 'just' 2317-2329, s 2331-2340, t 2341-2343, burst 2344, i 2345 (Editor 2344) |
| 113 | plan | 2478 | 2486 | PLAN: p 2479-2480, burst 2481-2483, l 2484-2485, a 2486 |
| 120 | who's | 2599 | 2605 | WHO'S: h 2599-2604, oo 2605 (Editor 2604) |
| 127 | writing | 2731 | 2737 | WRI-ting: r 2731-2736, ai 2737 |
| 133 | teach | 2844 | 2854 | TEACH: t burst 2846, aspiration 2847-2852, ee 2853-2854 (Editor 2853) |
| 141 | company, | 2982 | 2986 | COM-pany: k 2981-2985, o 2986 |
| 146 | turn | 3112 | 3119 | TURN: t burst 3114, aspiration 3115-3118, ur 3119 |

## Landing check (through build/timeline.py)

| shot | word | S | rule | planned | shown | window | gag | what |
|---|---|---|---|---|---|---|---|---|
| 1 | fish | 44 | gag | 45 | 45 | 44-47 | G1 | the rack lands: the fish eye softens, the statue is sharp (end of the eased pull) |
| 1 | morning | 91 | beat | 90 | 90 | 88-92 |  | the market bustles behind him: the fishmonger slaps a fish down, a shopper squeezes past |
| 2 |  | None | free | 145 | 145 | 144-146 |  | the fishmonger stops pulling, turns his head to the hero (cut + 20, the Director's frame; 'night' is the cut) |
| 3 | touch | 208 | gag | 209 | 209 | 208-211 | G2 | the fishmonger's slap: the fish lands on the ice, tail flicks (3 drawings on twos) |
| 3 | thing. | 236 | gag | 237 | 237 | 236-239 | G2 | R1: one fat drop lands dead centre on MY 5-YEAR PLAN |
| 3 |  | None | free | 210 | 210 | 209-211 |  | source tag 'Based on an old proverb' slides in from the left (10 f, out_cubic) from the Director's 200 |
| 4 | stink | 341 | gag | 342 | 342 | 341-344 | G3 | mum pinches her nose without looking up; the dog jumps up nose-to-pocket (same frame) |
| 4 | home | 354 | gag | 357 | 357 | 354-357 | G3 | the hero sniffs his own sleeve (S+3: 15 f after 'stink', the closest the two beats may be) |
| 4 |  | None | free | 389 | 389 | 388-390 |  | the blank shrug, on the first frame of silence after 'you.' (388) |
| 5 | same | 468 | gag | 469 | 469 | 468-471 | G4 | the two assistants' heads slide out from behind the pillars (10 f, out_cubic) |
| 6 | shop. | 533 | gag | 534 | 534 | 533-536 | G4 | R2: a blotter strip slides into the notebook's elastic like a bookmark (10 f ease) |
| 7 | wallet | 597 | beat | 596 | 596 | 594-598 |  | pupils shrink to dots, brows up as he reads the price |
| 7 | closed | 624 | gag | 625 | 625 | 624-627 | G4 | the CLAM: arms crossed over notebook and wallet, chin down (6 f wind-up) |
| 7 | day. | 670 | beat | 669 | 669 | 667-671 |  | the window light starts to warm toward evening gold (30 f) |
| 8 | still | 755 | gag | 756 | 756 | 755-758 | G5 | colleague 3's head rises over the far partition, eyes shut, nose up |
| 9 | wearing. | 801 | gag | 802 | 802 | 801-804 | G5 | eyes drop to his plain hoodie (dots lead 3 f) |
| 9 |  | None | free | 830 | 830 | 829-831 |  | THE LOOK TO CAMERA: three-quarter, quarter, front on twos, landing on the smug half-smile (in the silence after 'wearing.' ends 828) |
| 10 | choose | 903 | gag | 904 | 904 | 903-906 | G6b | left sleeve to the nose; a fly circles it |
| 10 | smell. | 953 | gag | 954 | 954 | 953-956 | G6b | right sleeve to the nose; a faint pink shimmer rises; he frowns |
| 11 | chose | 1038 | gag | 1039 | 1039 | 1038-1041 | G6b | THE TUG: both pull, he stretches (three swaps on one frame), feet slide 30 px |
| 11 | you. | 1069 | beat | 1068 | 1068 | 1066-1070 |  | a second small slide of his feet toward the left door, then back |
| 12 | room | 1196 | gag | 1197 | 1197 | 1196-1199 | G12b | the three complainers turn their heads to him in one movement (one swap) |
| 12 |  | None | free | 1153 | 1153 | 1152-1154 |  | source tag 'Hatfield et al., 1993' slides in from the left (10 f, out_cubic) from the Director's 1143 |
| 13 | three | 1301 | beat | 1300 | 1300 | 1298-1302 |  | the doom-scroller turns his phone round to show the others; the sigher's breath puff |
| 13 |  | None | free | 1291 | 1291 | 1290-1292 |  | source tag 'Schwartz-Mette & Rose, 2012' slides in from the left (10 f, out_cubic) from the Director's 1281 |
| 14 | day. | 1403 | gag | 1404 | 1404 | 1403-1406 | G7b | the SUNBEAM: a warm gold shaft and bounce on the faces (eased 12 f) |
| 14 | day. | 1403 | react | 1395 | 1395 | 1393-1396 |  | all three start to turn up to it, 3 f after the beam starts |
| 14 |  | None | free | 1428 | 1428 | 1427-1429 |  | the eye-roller tugs the blind down (in the pause after 'day.'), the light goes grey (10 f) |
| 15 | four. | 1523 | gag | 1524 | 1524 | 1523-1526 | G8 | THE PAN SETTLES on the 4th slump: him (in_out_cubic from the cut) |
| 15 |  | None | free | 1554 | 1554 | 1553-1555 |  | a tiny sigh-puff from him in sync with the sigher's (30 f after the reveal) |
| 16 | three | 1617 | beat | 1616 | 1616 | 1614-1618 |  | a small spark at the tinkerer's iron, a curl of solder smoke; the planner turns to the board |
| 17 | something. | 1694 | gag | 1695 | 1695 | 1694-1697 | G9 | R4: the planner slides the notebook back across to the hero (12 f) |
| 17 | something. | 1694 | react | 1698 | 1698 | 1696-1699 |  | the hero's brows go up (3 f after the notebook arrives) |
| 19 | yourself | 1828 | beat | 1827 | 1827 | 1825-1829 |  | the eyes slide up to the goggles on his brow |
| 19 | building | 1847 | gag | 1848 | 1848 | 1847-1850 | G9 | THE DOUBLE-TAKE to the lens: round eyes (2 f, 6 f wind-up, 1.06 settle) |
| 19 | too. | 1874 | gag | 1875 | 1875 | 1874-1877 | G9 | a shrug and a small smile, back to gluing |
| 19 |  | None | free | 1818 | 1818 | 1817-1819 |  | source tag 'Nanda & Sørensen, 2010' slides in from the left (10 f, out_cubic) from the Director's 1808 |
| 20 | talk, | 1988 | gag | 1989 | 1989 | 1988-1991 | G11b | the hero's hand lands in the planner's exact gesture on the same frame as the planner's |
| 20 |  | None | free | 1957 | 1957 | 1956-1958 |  | source tag 'Mas & Moretti, 2009' slides in from the left (10 f, out_cubic) from the Director's 1947 |
| 21 | work, | 2047 | beat | 2046 | 2046 | 2044-2048 |  | both second folds land together (two swaps) |
| 22 | believe | 2110 | beat | 2109 | 2109 | 2107-2111 |  | he raises the marker to the board |
| 22 | possible. | 2153 | free | 2166 | 2166 | 2165-2167 |  | the big circle draws on round his own box (write-on 14 f from 'POS-sible') |
| 23 | forces | 2245 | beat | 2244 | 2244 | 2242-2246 |  | the planner rubs his chin with a ball hand |
| 23 | you. | 2260 | gag | 2261 | 2261 | 2260-2263 | G13b | the hero, not looking, rubs his chin the same way (17 f later) |
| 23 |  | None | free | 2245 | 2245 | 2244-2246 |  | source tag 'Chartrand & Bargh, 1999' slides in from the left (10 f, out_cubic) from the Director's 2235 |
| 24 | sticks. | 2345 | gag | 2346 | 2346 | 2345-2348 | G10 | THE PAYOFF: the tinkerer sniffs the cover once and pinches her nose (6 f wind-up; loops frozen 20 f before) |
| 24 |  | None | free | 2361 | 2361 | 2360-2362 |  | the hero sniffs the cover himself: nothing (15 f after the pinch) |
| 24 |  | None | free | 2376 | 2376 | 2375-2377 |  | the shrug-smile, settled by 2381: 60 f of calm to the cut (the voice's 1.2 s beat) |
| 25 | plan | 2486 | beat | 2485 | 2485 | 2483-2487 |  | he lays the notebook down flat on the bench (quiet, eased 12 f) |
| 27 | who's | 2605 | free | 2606 | 2606 | 2605-2607 |  | he turns his head to them (eased 10 f from cut + 16; mid of the turn on the vowel) |
| 28 | writing | 2737 | beat | 2736 | 2736 | 2734-2738 |  | R5 (sincere): the three pencils add lines to the newest page together |
| 29 | teach | 2854 | beat | 2853 | 2853 | 2851-2855 |  | the solder glow brightens and lights his face (eased 12 f) |
| 30 | company, | 2986 | free | 2986 | 2986 | 2985-2987 |  | he turns his head back toward the warm workshop (eyes first), calm (eased 12 f, lands on the vowel) |
| 31 | turn | 3119 | beat | 3118 | 3118 | 3116-3120 |  | one of her ball hands leaves the notebook and reaches toward the pencil (eased 12 f, no snap) |
