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
