# genius_habits: motion notes for the Choreographer (from the Director)

Director, 2026-12-09, written by `work/director_shotlist_full.py` from `shotlist_full.json`. You write `beats_full.json` (read by `build/timeline.py`, format: video/musashi/beats_spec.md section M; model: video/crab_pulls/beats_full.json + `work/choreo/make_beats_full.py`) and your own motion notes for the Artists. Global frames at 60 fps; voice v2 locked (4383 frames, end card from 4233).

## Rules for this video

- Jokes land 1 frame after the stressed word (lead rule): every gag beat here is word frame + 1. Move to the stressed vowel if it is late (s, th, st, k, w openings), never earlier than the word.
- agents/REFERENCE_MOTION_RULES.md: pose, hand and face changes are 1-2 frame drawing swaps with a small overshoot and a 4-8 f settle; glances 10-12 f eased with the eyes leading the head by 3 f; edge entrances eased 10-14 f; pop-ins 0 -> 110 -> 100 % over 6 f (only the clones in 26).
- Big changes are new drawings on cuts (3, 11, 20, 27, 39); never bend a drawing into another.
- Hard cuts only. No whips, spins, shakes or freezes in this video. The only big camera move is the push into the ear (16: zoom 1 -> 6 over 20 f eased in) and the tilt-up in 12 (160 px over 22 f).
- Camera: slow push or pull about 3-4 % over the shot, direction alternating as listed; locked in 9 (symmetry) and 22 (deadpan exchange).
- Nothing starts in the first 15 f after a cut or the last 24 f before the next; hold the joke 20 f+ still after it lands.
- Bulb snaps: 2 f swap, 8 f glow settle, the wall pool rising with it. Bulb 4 (23): on 6 f, off 6 f, on. Bulb 5 (33): from dark to full over 40 f on an ease-in curve.
- Source tags: slide in from the left edge 10 f eased on the listed word; screen-fixed and carried across the cuts without a new entrance; off on the cut that ends the claim (no exit move). Time card (18): in 10 f, out 8 f, ending before the cut.
- Loops: walk on twos (4), chatter on twos (7, 42), writing on twos/threes, breathing everywhere (dy 3 px over 90 f), blinks 3 f shut, one per 3-4 s at most; the cat never blinks in 1 (stare) until its slow blink in 33 and 42.
- Quiet shots (28, 29, 37, 38): no bounce, no pop; only breathing, a blink, the small glint (29) and the small smile (38).
- The cat's slow blink (33, 42): 6 f down, 2 f held, 6 f up; in 33 the hero's blink trails the cat's by 4 f. Hold 42 dead still after the blink to the card at 4233.

## The beats and frames, shot by shot

Every beat below is already anchored to its word in words.json (index i) and placed at word frame + offset; joke beats are +1 (the lead's rule). Window per shot: no beat in the first 15 f after the cut or the last 24 f before the next cut (the generator checks it). `set` = the drawing the Artist swaps to on that beat; you own the frames either side (wind-up, overshoot, settle).

### Shot 1  f0-108 (1.82 s)  LOW THREE-QUARTER across the desk top: the genius asleep in his notes, the cat behind him at work

- Words: "Five weird habits that might"
- Camera: slow push 1.00 -> 1.04 about [520, 720] (push between the cat and his head)
- Actors at the cut: hero = `facedown_desk_34L` (asleep on the maths sheet); cat = `pen_push_1` (paw on the pen, staring at the lens); pen = `on_edge`
- **f48** (i3 'habits' f47 +1) [swap] the cat's paw nudges the pen 1 (pen rolls 30 px to the edge; the eyes never leave the lens)  -> set cat=`pen_push_2`
- **f78** (i4 'that' f77 +1) [swap] nudge 2: the pen tips over the edge and falls out of frame bottom-left (6 f tip, then a falling pen 2 drawings, gone by +16 f)  -> set cat=`pen_push_3`
- Notes: Cat paw nudges are swaps with a 4 f settle; cat blinks NEVER; the hero breathes (dy 3 px, 90 f). Nothing new after f85.


### Shot 2  f109-187 (1.32 s)  DESK-LEVEL PROFILE extreme close: his squashed cheek, and a paw coming down from the top

- Words: "mean you're secretly a"
- Camera: slow push 1.00 -> 1.03 about [560, 700] (creep in on the face)
- Actors at the cut: hero = `profile_squash_desk` (asleep, drool); cat_paw = `above_frame` (foreleg at the top edge)
- **f149** (i8 'secretly' f148 +1) [move] the paw lands on his head (slide from the top edge 12 f, eased; the head dents 6 px and springs back 6 f)  -> set cat_paw=`on_head`
- Notes: Paw slide eased 12 f; no other motion but breathing (the drool line stretches 4 px).


### Shot 3  f188-248 (1.02 s)  LOW THREE-QUARTER FRONT, tight: the 'genius' lifts his head

- Words: "genius."
- Camera: slow pull 1.04 -> 1.00 about [600, 720] (pull back a touch: the reveal)
- Actors at the cut: hero = `lift_paper_cheek` (paper stuck to the cheek); cat = `sit_desk_halflids`
- no beat: the picture is complete at the cut
- Notes: The paper corner peels and swings (follow-through, 4 f lag after the head settles); one slow blink at +30 f.


### Shot 4  f249-416 (2.80 s)  PROFILE, MEDIUM, the bulb string above: the professor of one

- Words: "Number five, you talk to yourself."
- Camera: slow drift left 1.00 -> 1.03 about [560, 700] (drift with his walk)
- Actors at the cut: hero = `pace_lecture_profile` (walk cycle on twos, mouth talking); cat = `loaf_bed_34`; bulbs = `lit_0` (the string)
- **f264** (i12 'five,' f263 +1) [swap] BULB 1 snaps on (2 f swap, warm glow settles 8 f, lights the wall round it)  -> set bulbs=`lit_1`
- **f350** (i16 'yourself.' f349 +1) [glance] the cat's eyes slide to him (10 f) and hold: a long side-eye; the head does not move  -> set cat=`loaf_sideeye`
- Notes: Walk on twos, small (he crosses 120 px in the shot); mouth talk 2-frame grid; the cat's eye slide eased 10 f then dead still.


### Shot 5  f417-509 (1.55 s)  OVER HIS SHOULDER, out of the window, across the alley to the neighbour's window

- Words: "People think it's strange,"
- Camera: slow push 1.00 -> 1.04 about [650, 600] (push toward the neighbour)
- Actors at the cut: hero = `ots_rear34_talking` (mouth moving, the pencil visible); neighbour = `brushing` (toothbrush 2-drawing scrub on twos)
- **f459** (i20 'strange,' f458 +1) [glance] the brushing stops (2 f) and the neighbour's eyes slide to the hero (10 f), hold  -> set neighbour=`frozen_stare`
- **f485** (i20 'strange,' f458 +27) [move] he slowly draws the curtain across (20 f eased slide), gone before the cut  -> set neighbour=`curtain_draw`
- Notes: Scrub on twos until the stop; eye slide 10 f; curtain 20 f eased; nothing after.


### Shot 6  f510-621 (1.87 s)  HIGH THREE-QUARTER over the heaped drawer

- Words: "but studies show talking out loud"
- Camera: slow push 1.00 -> 1.04 about [540, 760] (push into the heap)
- Actors at the cut: hero = `kneel_drawer_high34` (mouth talk)
- **f538** (i23 'show' f537 +1) [overlay] the source tag slides in from the left edge (10 f, eased) and stays screen-fixed to the end of shot 8
- **f565** (i24 'talking' f564 +1) [overlay] a speech bubble grows from his mouth (10 f) holding only a KEY icon (no words)
- Overlay `tag_lupyan` (source_tag 'Lupyan & Swingley, 2012'): in at f538, slide from the left edge 10 f, eased
- Overlay `bubble_key` (speech_bubble_icon 'key'): in at f565, eased 10 f
- Notes: Tag slide 10 f eased; bubble grow 10 f eased (no bounce); mouth talk 2-frame grid.


### Shot 7  f622-708 (1.45 s)  EYE LEVEL from behind the heap: his arm goes in to the elbow; the cat at the window beyond

- Words: "helps your brain focus and"
- Camera: slow push 1.00 -> 1.03 about [460, 760] (push toward his face)
- Actors at the cut: hero = `arm_in_heap`; cat = `sill_chatter` (jaw chatter 2 drawings on twos); pigeon = `ledge_profile` (head bob on threes)
- **f662** (i30 'focus' f661 +1) [swap] his eyes narrow to a focus squint (2 f swap, 4 f settle) and the arm sinks 30 px deeper  -> set hero=`arm_in_heap_squint`
- Overlay `tag_lupyan` (source_tag 'Lupyan & Swingley, 2012'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Chatter on twos continuous; squint swap; pigeon bob on threes, small.


### Shot 8  f709-796 (1.47 s)  LOW INSERT from inside the heap: the ball hand bursts up with the keys

- Words: "find things faster."
- Camera: slow push 1.00 -> 1.04 about [540, 680] (push up to the keys)
- Actors at the cut: hero = `reach_heap_low` (arm in, face searching)
- **f746** (i34 'faster.' f745 +1) [swap] the hand bursts up holding the keys (2 f swap with 4 f overshoot; keys swing 3 drawings), the face swaps to smug  -> set hero=`keys_up_smug`
- Overlay `tag_lupyan` (source_tag 'Lupyan & Swingley, 2012'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Burst-up swap with overshoot, key swing 3 drawings settling over 12 f.


### Shot 9  f797-973 (2.95 s)  MIRRORED TWO-SHOT, waist-up, each in three-quarter toward the centre line

- Words: "You're not crazy, you're thinking in stereo."
- Camera: locked 1.00 -> 1.00 about [540, 760] (locked: symmetry is the joke)
- Actors at the cut: hero = `easy_pocket_34`; hero_b = `offscreen_left` (the mirror); cat = `sit_bed_front34`
- **f869** (i39 'thinking' f868 +1) [move] hero B slides in from the left edge (12 f eased) into place, mirroring A  -> set hero_b=`mirror_idle`
- **f906** (i41 'stereo.' f905 +1) [swap] both point at each other (3 f swap, 8 f settle); then the cat's head turns left (10 f), right (10 f): folded into this beat  -> set hero=`point_mirror`, hero_b=`point_mirror`, cat=`tennis_heads`
- Notes: Slide eased 12 f; point swap 3 f + 8 f settle; cat head turns are 3 drawings (left 3/4, front, right 3/4) on eased 10 f holds.


### Shot 10  f974-1033 (1.00 s)  LOW ALONG THE WIRE: bulb 2 with a sock hanging over it

- Words: "Number four,"
- Camera: slow push 1.00 -> 1.03 about [560, 700] (push to the sock)
- Actors at the cut: bulbs = `lit_1_sock_on_2`
- **f989** (i43 'four,' f988 +1) [swap] BULB 2 snaps on behind the sock: the sock glows orange from inside (2 f swap, 8 f glow settle)  -> set bulbs=`lit_2_sock`
- Notes: Glow swap 2 f, settle 8 f; the sock sways 2 px on a 60 f sine.


### Shot 11  f1034-1160 (2.12 s)  TOP-DOWN over the floor: the only clean patch is shaped like him

- Words: "your room is a mess."
- Camera: slow rotate push 1.00 -> 1.03 about [540, 820] (push with 2 degrees of rotation)
- Actors at the cut: hero = `starfish_top`; cat = `basket_hidden`
- **f1095** (i48 'mess.' f1094 +1) [move] the cat's head and paws pop up from the laundry pile (slide 10 f eased, ears last 4 f)  -> set cat=`basket_peek`
- Notes: Pop-up eased slide 10 f; nothing else moves (his blink once at +40 f).


### Shot 12  f1161-1234 (1.23 s)  WORM'S-EYE up the clothes mountain, tilting up to the summit

- Words: "Clothes on the chair,"
- Camera: tilt up 1.00 -> 1.00 about [540, 760] (tilt up 160 px eased over the first 22 f, then hold; the reveal of the summit)
- Actors at the cut: cat = `summit_loaf_proud`; hero = `small_lookup_rear34`
- **f1195** (i52 'chair,' f1194 +1) [light] the window flares behind the cat (rays up 12 f eased): mock-epic glory
- Notes: Tilt 22 f eased in-out; rays 12 f; the cat holds dead still (one ear twitch at +40).


### Shot 13  f1235-1337 (1.72 s)  OVER HIS SHOULDER at the desk: the cat sweeps the papers off, looking at him

- Words: "papers everywhere."
- Camera: slow push 1.00 -> 1.03 about [500, 700] (push to the cat)
- Actors at the cut: cat = `desk_paw_ready`; hero = `ots_rear34_desk`
- **f1250** (i53 'papers' f1235 +15) [swap] sweep 1: ONE sheet off (paw swipe 2 f, sheet falls 3 drawings)  -> set cat=`swipe_1`
- **f1262** (i54 'everywhere.' f1261 +1) [swap] sweep 2: THREE sheets  -> set cat=`swipe_2`
- **f1281** (i54 'everywhere.' f1261 +20) [swap] sweep 3: the WHOLE stack slides off in one sheet-avalanche; the cat keeps looking at him  -> set cat=`swipe_3`
- Notes: Three swipes 20 f apart, each a 2 f swap and a sheet fall on threes.


### Shot 14  f1338-1472 (2.25 s)  EYE-LEVEL PROFILE in the heap: sketching fast

- Words: "One study found people in messy rooms"
- Camera: slow push 1.00 -> 1.03 about [500, 800] (push to the pad)
- Actors at the cut: hero = `sketch_profile` (scribble loop on twos); sock = `on_pile`
- **f1370** (i57 'found' f1369 +1) [overlay] source tag slides in (10 f eased), screen-fixed to the end of 15
- **f1425** (i60 'messy' f1424 +1) [move] a sock slides off the pile onto the pad (10 f); his elbow flicks it away (3 f swap), eyes stay down  -> set hero=`sketch_flick`
- Overlay `tag_vohs` (source_tag 'Vohs et al., 2013'): in at f1370, slide from the left edge 10 f, eased
- Notes: Scribble on twos; sock slide 10 f eased; flick 3 f swap with 4 f settle.


### Shot 15  f1473-1605 (2.22 s)  HIGH THREE-QUARTER REAR over his shoulder: the finished pages stack up beside him

- Words: "came up with more creative ideas."
- Camera: slow pull 1.03 -> 1.00 about [560, 800] (pull up to show the stack)
- Actors at the cut: hero = `sketch_high_rear34`; stack = `mid`
- **f1524** (i66 'creative' f1523 +1) [swap] the stack swaps to a taller stack (two more inches of pages, 2 f swap + 4 f settle)  -> set stack=`tall`
- Overlay `tag_vohs` (source_tag 'Vohs et al., 2013'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Pencil loop on twos; stack swap.


### Shot 16  f1606-1711 (1.77 s)  CLOSE THREE-QUARTER on his face in the chaos, then the push into the ear

- Words: "Chaos outside, ideas"
- Camera: push into the ear 1.00 -> 1.00 about [700, 740] (hold 1.00 until 'ideas' +1, then the beat's push: zoom 1.0 -> 6.0 about the ear over 20 f, eased in (the ear fills the frame and goes dark), held dark to the cut)
- Actors at the cut: hero = `calm_34_ear` (sock on the tuft)
- **f1682** (i70 'ideas' f1681 +1) [camera] push into the ear: zoom 1 -> 6 about (700, 740) over 20 f, eased in; the ear's inside goes dark by the end
- Notes: Nothing moves before the push except a sliding paper behind; push eased in 20 f; hold dark 10 f.


### Shot 17  f1712-1782 (1.18 s)  WIDE, SLIGHTLY HIGH, the dollhouse view of the tidy room inside his head

- Words: "inside."
- Camera: slow pull 1.06 -> 1.00 about [700, 400] (pull out from the round window: continues the push's direction as a reveal)
- Actors at the cut: hero_tiny = `write_calm_34`; cat_tiny = `loaf_side`
- no beat: the picture is complete at the cut
- Notes: Writing loop on twos; nothing else.


### Shot 18  f1783-1935 (2.55 s)  HIGH from over the bed's foot: wide-eyed in bed, phone glow, the cat's huge pupils

- Words: "Number three, you stay up late."
- Camera: slow push 1.00 -> 1.03 about [520, 720] (push down to his face)
- Actors at the cut: hero = `bed_awake_high` (phone up); cat = `bedfoot_rear34_pupils`; bulbs = `lit_2`
- **f1798** (i73 'three,' f1797 +1) [swap] BULB 3 snaps on (2 f swap, 8 f glow settle), warming the wall  -> set bulbs=`lit_3`
- **f1875** (i77 'late.' f1874 +1) [overlay] time card '1:07 AM' eases in (10 f) upper right; out 8 f before the cut
- Overlay `time_card` (time_card '1:07 AM'): in at f1875, eased 10 f
- Notes: Bulb swap; card in 10 f / out 8 f; his eyes blink once (3 f) at +50.


### Shot 19  f1936-2081 (2.43 s)  LOW WIDE from the alley up the apartment block: one window still lit

- Words: "While everyone's asleep, your brain finally"
- Camera: slow push 1.00 -> 1.05 about [540, 760] (push toward his window)
- Actors at the cut: block = `four_lit`
- **f1971** (i80 'asleep,' f1970 +1) [light] the last three other lit windows go dark (one each 4 f, eased 6 f fades)  -> set block=`one_lit`
- **f2050** (i83 'finally' f2049 +1) [swap] in his window the silhouette's two eyes glint open (2 f swap)  -> set block=`one_lit_eyes`
- Notes: Window fades 6 f each; eye glint swap.


### Shot 20  f2082-2134 (0.88 s)  LOW from the bed's foot: he bolts upright; the cat mid-leap across the bed

- Words: "wakes up."
- Camera: slow push 1.00 -> 1.03 about [560, 700] (push to his face)
- Actors at the cut: hero = `bolt_upright_notebook` (tuft wobble 10 f); cat = `zoomie_leap_a` (3 drawings on twos crossing the frame)
- no beat: the picture is complete at the cut
- Notes: Cat leap: 3 drawings on twos crossing left to right then out of frame; tuft wobble 10 f; nothing new in the last 15 f.


### Shot 21  f2135-2225 (1.52 s)  OVER THE OWL from the sill outside, low, into his lit window

- Words: "Research has linked night owls"
- Camera: slow push 1.00 -> 1.03 about [520, 760] (push between them)
- Actors at the cut: owl = `landing_wings`; hero = `desk_lookup_34_glass`
- **f2162** (i87 'has' f2161 +1) [overlay] source tag slides in (10 f eased), screen-fixed to the end of 22
- **f2186** (i89 'night' f2185 +1) [swap] the owl lands: wings-open drawing -> folding -> perched (3 drawings on twos)  -> set owl=`perched_rear34`
- Overlay `tag_kanazawa` (source_tag 'Kanazawa & Perina, 2009'): in at f2162, slide from the left edge 10 f, eased
- Notes: Landing 3 drawings on twos; feathers settle 6 f.


### Shot 22  f2226-2388 (2.72 s)  PROFILE TWO-SHOT across the glass: hero inside right, owl outside left

- Words: "with higher scores on intelligence tests."
- Camera: locked 1.00 -> 1.00 about [540, 700] (locked: deadpan exchange)
- Actors at the cut: hero = `profile_L_glass`; owl = `profile_R_sill`
- **f2261** (i93 'scores' f2260 +1) [move] the slow mutual nod: 14 f down, 14 f up; the owl 2 f behind  -> set hero=`nod`, owl=`nod`
- **f2298** (i95 'intelligence' f2297 +1) [swap] he raises the finished puzzle page to the glass (2 f swap, 6 f settle)  -> set hero=`page_up`
- **f2328** (i96 'tests.' f2327 +1) [swap] the owl's head turns round to the page: 45, 90, 135, 170 degrees, 2 f apart, eased out; the body never moves  -> set owl=`head_170`
- Overlay `tag_kanazawa` (source_tag 'Kanazawa & Perina, 2009'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Nod 14 f + 14 f; page swap; head-turn drawings 2 f apart eased out; hold to the cut.


### Shot 23  f2389-2443 (0.92 s)  HIGH from the bulb string down to the doorway: bulb 4 can't decide, nor can the cat

- Words: "Number two,"
- Camera: slow push 1.00 -> 1.03 about [600, 700] (push)
- Actors at the cut: bulbs = `lit_3`; cat = `doorway_paw_up`
- **f2404** (i98 'two,' f2403 +1) [swap] BULB 4: on (6 f), off (6 f), on: two swaps, the last settles 8 f  -> set bulbs=`lit_4_flicker`
- Notes: Flicker 6 f each; the cat dead still (whisker twitch at +30).


### Shot 24  f2444-2580 (2.28 s)  EYE-LEVEL THREE-QUARTER: cross-legged on the bed, the phone's back to us

- Words: "you overthink everything."
- Camera: slow push 1.00 -> 1.04 about [600, 760] (push in on him)
- Actors at the cut: hero = `phone_hover_34`; cat = `doorway_paw_up_small`
- **f2510** (i101 'everything.' f2509 +1) [swap] eyes dart left, right (two 2 f swaps 8 f apart); the hovering ball hand pulls back  -> set hero=`phone_hover_dart`
- Notes: Dart swaps; breathing.


### Shot 25  f2581-2648 (1.13 s)  CLOSE, phone-glow from below: he sends it, and regrets it at once

- Words: "One text and you've"
- Camera: slow push 1.00 -> 1.04 about [540, 700] (push)
- Actors at the cut: hero = `send_determined`
- **f2596** (i103 'text' f2595 +1) [swap] press: the ball hand dips (2 f) and the face swaps to regret (2 f swap, 4 f settle), sweat drop eases on  -> set hero=`regret`
- Notes: Press dip and regret swap; hold.


### Shot 26  f2649-2759 (1.85 s)  HIGH, almost top-down over the bed: ten of him pop up round the bed

- Words: "played out 10 different endings."
- Camera: slow pull 1.03 -> 1.00 about [540, 800] (pull out as the ring fills)
- Actors at the cut: hero = `phone_center_high`; clones = `none`
- **f2676** (i108 '10' f2675 +1) [pop] clones 1-9 pop in clockwise, one every 4 f (each 0 -> 110 % -> 100 % over 6 f)  -> set clones=`ring_1_9`
- **f2713** (i110 'endings.' f2712 +1) [pop] clone 10, the SKELETON, pops in last at the bottom right  -> set clones=`ring_10`
- Notes: Pops 4 f apart, 6 f each; the real hero's head turns follow the pops (3 drawings).


### Shot 27  f2760-2828 (1.15 s)  MATTRESS-LEVEL PROFILE: face-down in the pillow, the phone buzzing beside him

- Words: "It's exhausting,"
- Camera: slow pull 1.03 -> 1.00 about [560, 820] (pull back slightly)
- Actors at the cut: hero = `facedown_pillow_profile`; phone = `facedown`
- **f2789** (i112 'exhausting,' f2769 +20) [move] the phone buzzes (3 px jitter, 3 buzz lines on, 12 f); he does not move
- Notes: Buzz 12 f; breathing only.


### Shot 28  f2829-2889 (1.02 s)  QUIET PROFILE at the night window

- Words: "but it means your mind"
- Camera: slow push 1.00 -> 1.02 about [640, 700] (very slow push)
- Actors at the cut: hero = `window_profile_calm`
- no beat: the picture is complete at the cut
- Notes: Breathing; one slow blink.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 29  f2890-3004 (1.92 s)  INSERT at the window corner: a dew drop on a spider thread, his face soft beyond the glass

- Words: "sees what others miss."
- Camera: slow push 1.00 -> 1.03 about [560, 700] (push to the drop)
- Actors at the cut: hero = `soft_behind_glass`
- **f2947** (i121 'miss.' f2946 +1) [light] the drop catches the light: a small glint grows on it (12 f eased)
- Notes: Glint 12 f; nothing else.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 30  f3005-3069 (1.08 s)  LOW BEHIND THE CAT on the bed: bulb 5 stays dark

- Words: "And number one,"
- Camera: slow push 1.00 -> 1.03 about [700, 400] (push up toward bulb 5)
- Actors at the cut: cat = `rear34_lookup`; bulbs = `lit_4`
- **f3029** (i124 'one,' f3028 +1) [swap] the cat's head tilts the other way (2 f swap, 4 f settle): bulb 5 stayed dark  -> set cat=`tilt_confused`
- Notes: Tilt swap; tail flick on threes.


### Shot 31  f3070-3198 (2.15 s)  EYE-LEVEL MEDIUM in the crowd of friends: squeezed in the middle

- Words: "you enjoy being alone."
- Camera: slow push 1.00 -> 1.04 about [540, 700] (push in: the walls closing)
- Actors at the cut: hero = `party_cup_34`; friend1 = `laugh_34`; friend2 = `chat_profile`; friend3 = `chat_34`; friend4 = `shoulder_cut`
- **f3127** (i128 'alone.' f3126 +1) [move] friend 1 leans in laughing right next to his face (12 f eased lean); his smile strains wider (swap)  -> set friend1=`lean_laugh`, hero=`smile_strain`
- Notes: Lean eased 12 f; background friends' chat mouths on twos.


### Shot 32  f3199-3275 (1.28 s)  CLOSE, LOW FRONT THREE-QUARTER: he pulls the hood shut

- Words: "Parties drain you,"
- Camera: slow push 1.00 -> 1.04 about [560, 700] (push)
- Actors at the cut: hero = `hood_open_close`
- **f3225** (i130 'drain' f3224 +1) [swap] hood stage 1 -> 2 -> 3, 8 f apart (2 f swaps)  -> set hero=`hood_shut`
- Notes: Three stages 8 f apart; hold the nose-only for 30 f+.


### Shot 33  f3276-3382 (1.78 s)  HIGH THREE-QUARTER over the sofa: home, and bulb 5 charges

- Words: "quiet time charges you."
- Camera: slow pull 1.03 -> 1.00 about [540, 700] (pull out gently)
- Actors at the cut: hero = `sofa_blanket_high34`; cat = `cushion_curl`; bulbs = `lit_4`
- **f3317** (i134 'charges' f3316 +1) [light] BULB 5 charges from dark to full over 40 f (ease-in), the wall glow rising with it  -> set bulbs=`charge_5`
- **f3349** (i135 'you.' f3349 +0) [blink] shared slow blink: the cat first (6 down, 2 held, 6 up), the hero 4 f behind
- Notes: Charge 40 f ease-in; slow blink pair.


### Shot 34  f3383-3508 (2.10 s)  HIGH WIDE from the bookshelf corner: the party, and the first friend leaving

- Words: "One big study found that smarter people"
- Camera: slow push 1.00 -> 1.03 about [540, 760] (push)
- Actors at the cut: hero = `party_high_cup`; friend1 = `high_chat`; friend2 = `high_chat`; friend3 = `high_chat`; friend4 = `high_chat`
- **f3413** (i138 'study' f3412 +1) [overlay] source tag slides in (10 f eased), screen-fixed to the end of 36
- **f3466** (i141 'smarter' f3465 +1) [move] friend 4 waves and starts walking to the door (walk on twos)  -> set friend4=`wave_leave`
- Overlay `tag_li` (source_tag 'Li & Kanazawa, 2016'): in at f3413, slide from the left edge 10 f, eased
- Notes: Friend 4's walk on twos; others chat on threes.


### Shot 35  f3509-3569 (1.02 s)  EYE-LEVEL MEDIUM: a friend leaves past the lens, his smile steps up

- Words: "were often happier"
- Camera: slow push 1.00 -> 1.03 about [640, 700] (push)
- Actors at the cut: hero = `smile_2_34L`; friend2 = `exit_past_lens` (walks out left over 30 f)
- **f3542** (i145 'happier' f3541 +1) [swap] as friend 2 clears the frame, his smile steps up a size (2 f swap)  -> set hero=`smile_3`
- Overlay `tag_li` (source_tag 'Li & Kanazawa, 2016'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Friend 2 walks out over 30 f from the cut; smile swap on the beat.


### Shot 36  f3570-3673 (1.73 s)  HIGH WIDE (34's camera): the room empties; alone and beaming

- Words: "with fewer people around."
- Camera: slow pull 1.03 -> 1.00 about [540, 760] (pull out: the empty room)
- Actors at the cut: hero = `high_smile_3`; friend1 = `high_chat`; friend3 = `high_chat`
- **f3586** (i147 'fewer' f3585 +1) [move] friends 1 and 3 walk out of the door at the left, waving (walk on twos)  -> set friend1=`exit_door`, friend3=`exit_door`
- **f3627** (i149 'around.' f3626 +1) [swap] alone: smile 4 (beaming) and the cup raised (2 f swap, 6 f settle)  -> set hero=`beam_cup_up`
- Overlay `tag_li` (source_tag 'Li & Kanazawa, 2016'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Exits on twos; beam swap.


### Shot 37  f3674-3751 (1.30 s)  FROM THE NEIGHBOUR'S SIDE at blue hour: his lit window

- Words: "You're not antisocial,"
- Camera: slow push 1.00 -> 1.03 about [540, 760] (slow push)
- Actors at the cut: hero = `desk_write_34R_window`; cat = `sill_asleep`
- no beat: the picture is complete at the cut
- Notes: Writing loop on threes; breathing.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 38  f3752-3869 (1.97 s)  CLOSE PROFILE writing, the five bulbs soft behind

- Words: "you just think better in silence."
- Camera: slow push 1.00 -> 1.02 about [560, 760] (slow push)
- Actors at the cut: hero = `write_profile_R`
- **f3813** (i158 'silence.' f3812 +1) [swap] the pencil stops and a small smile comes (2 f swap, 6 f settle)  -> set hero=`smile_small`
- Notes: Writing on twos until the beat; hold.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 39  f3870-3970 (1.68 s)  SLIGHTLY LOW THREE-QUARTER: he turns to us and shows the five bulbs

- Words: "So, how many did you get?"
- Camera: slow push 1.00 -> 1.03 about [600, 600] (push)
- Actors at the cut: hero = `address_turn_34R`
- **f3910** (i161 'many' f3909 +1) [swap] the ball hand lifts up at the bulbs (2 f swap, 6 f settle)  -> set hero=`address_bulbs`
- Notes: Turn is at the cut (new drawing); hand swap; one blink.


### Shot 40  f3971-4067 (1.62 s)  HIGH, looking down at him looking up: 'down there, in the comments'

- Words: "Tell me your number in the comments"
- Camera: slow push 1.00 -> 1.03 about [540, 700] (push)
- Actors at the cut: hero = `lookup_high_34L`
- **f4025** (i171 'comments' f4024 +1) [swap] the ball hand gestures down to the comments and stops at y 1200 (2 f swap, 4 f settle)  -> set hero=`gesture_down`
- Notes: Gesture swap; eyes stay on the lens.


### Shot 41  f4068-4156 (1.48 s)  EYE-LEVEL CLOSE THREE-QUARTER: his eyes slide to screen left

- Words: "and send this to the friend who does"
- Camera: slow push 1.00 -> 1.02 about [600, 700] (push)
- Actors at the cut: hero = `close_34R_lens`
- **f4121** (i177 'friend' f4120 +1) [glance] eyes slide left (3 f lead), head turns to screen left (10 f eased)  -> set hero=`turn_left`
- Notes: Eyes lead 3 f; turn 10 f eased; hold.


### Shot 42  f4157-4232 (1.27 s)  LOW THREE-QUARTER up at the clothes-chair throne by the night window: the friend who does all five

- Words: "all five."
- Camera: slow push 1.00 -> 1.03 about [480, 700] (push to the cat)
- Actors at the cut: cat = `throne_chatter_34L` (jaw chatter 2 drawings on twos); owl = `sill_front34`
- **f4178** (i181 'five.' f4177 +1) [glance] the cat's eyes slide to the lens (10 f), then the slow blink (6 down, 2 held, 6 up); hold to the card  -> set cat=`eyes_lens_blink`
- Notes: Chatter on twos until the beat; eye slide 10 f; slow blink; dead still to the card.


### End card  f4233-4382

Card whole on its first frame (4233); nothing but the ring glint loop. No caption from 4233.

## Counts

- Cuts 42, beats 54, timed changes 96 (1.31 a second, at most 3 in one second).

<!-- CHOREOGRAPHER SECTION (written by work/choreo/make_beats_full.py; everything below is regenerated) -->

# Choreographer: how everything moves (for Artists A, B, C), 2026-12-09

From `work/choreo/make_beats_full.py`, which writes `beats_full.json` (read by `build/timeline.py`; set `GENIUS_BEATS` to it or leave the default) and `work/choreo/selfcheck_full.json`. Shot list `shotlist_full.json` (full-v1 (built on the Memer's meme_plan.md + lead decisions: both clone gags, cat side-eye ~5.5 s, crab_pulls UNLEARN card)), voice v2, 4383 frames, end card from 4233. Global frames at 60 fps. The Director's notes above stay as the brief; where this section differs, this section is what `beats_full.json` does.

## How to read the beats (every shot)

- **Named states.** Every pose is a named state (ids per shot below; ids the Director gave are kept, new ones are marked ADD). `st['actors'][id]` carries `drawing`, `drawing_b`, `blend`; parts carry the same with a prefix (`eyes.drawing`, `head.blend`, `hand.drawing`). **Draw the state's PARAMETERS interpolated:** `params = lerp(state[drawing], state[drawing_b], blend)` (arm shoulder/elbow/hand points, head yaw/pitch, lids, pupils, mouth corners, paw, hood edge, glow), so every in-between travels on the rig's own arcs. `blend` runs about -0.08 (wind-up: past A, away from B) to 1.08 (settle: past B); extrapolate, do not clamp. When `drawing == drawing_b`, draw it as is. A list in `drawing` is a cycle the timeline already resolves to one id per frame.
- **Small changes** are these eased in-betweens: poses 8-14 f, eye slides and saccades 4-12 f, paw strikes 6 f (in_cubic), lights 3-6 f (bulb 5's charge 36 f). **Big changes** are the Director's cuts to new drawings; nothing here bends a figure across one.
- **Ones.** Every actor is on ones (`on` 1): blend and every channel change every frame; draw at sub-pixel positions. Cycles (walks, scrub, chatter, scribble, writing) hold each drawing 3-8 f; mouths change on a 2-frame grid; background friends are on threes. If a parametric redraw is slow, cache each state pair at blend quantised to 1/48.
- **dx, dy** are screen px added to the placed actor; there are NO size keys on any actor (no pops). `lids` 0 open .. 1 shut (slow blinks). `blink` True = shut (3 f). Loops are already added into their channels (`dy` breath 2-3 px on 120-150 f, `drool`, `paper.rot`, `keys.rot`, `tuft.rot`, `tail.rot`, `hand.rot`, `sock.dx`, `feathers`).
- **Mouths** (4, 5, 6, 39, 40, 41): `mouth` is 'talk', 'open', 'o' or None (None = the drawing's own closed mouth), from the voice.
- **Overlays**: draw when `on`; `p` = entrance progress 0-1 (slide from the left edge for tags, grow from the mouth for the bubble, fade for the time card), times `alpha`. Carried tags are static from the cut (no new entrance); every tag is off on the cut that ends its claim.
- **Camera** through `scenelib.camera(c, st)`: soft drift on every shot; `pan_y` in 12 (tilt), the push to scale 6 in 16, the pull + rest in 17, the stop in 42; locked in 9 and 22. Light channels: `rays` (12), `dark` (16), `glint` (29). No shake anywhere.

## Batch A - Artist A: shots 1-13

### Shot 1   frames 0-108   "Five weird habits that might"   (LOW THREE-QUARTER across the desk top: the genius asleep in his notes, the cat behind him at work)

| actor / part | state id | what |
|---|---|---|
| hero | `facedown_desk_34L` | hero face-down asleep on the maths sheet (desk-height 3/4 front-left) |
| cat | `pen_push_1` | cat on the desk, square to the lens, paw resting on the pen at the desk edge |
| cat | `pen_push_2` | same, paw pushed 30 px further (the pen rolled to the lip); eyes unchanged on the lens |
| cat | `pen_push_3` | same, paw out past the edge (the pen gone over); eyes unchanged |
| pen | `on_edge` | pen lying on the desk edge (reads roll 0-1, tip 0-1, fall 0-1) |

| frame | who | what |
|---|---|---|
| 0 | all | OPEN on the readable pose: asleep hero front right, cat staring down the lens with its paw on the pen; soft push 1.00 -> 1.04 about (520, 720) |
| 52 | cat | 'HAB-its' (S 61): paw nudge 1 52-62 (10 f in_out, settle 4 % 8 f); the pen rolls 30 px 60-70 out_cubic. The eyes never move, no blink in this shot |
| 81 | cat + pen | 'THAT' (S 88): nudge 2 81-89; the pen tips 88-95 (rot -35, in_cubic) and falls 95-105 (fall1 0 -> 1, t squared) out of frame bottom-left. Nothing new after; 4 f still before the cut |

**Reads:** hero facedown_desk_34L + breath dy + drool (0-1); cat pen_push_1/_2/_3 (blend: only the paw and shoulder move); pen on_edge reads slide (0-1 = 30 px to the lip), rot_add (deg, about its tip on the edge), fall1 (0-1 down out of frame, t squared already)

### Shot 2   frames 109-187   "mean you're secretly a"   (DESK-LEVEL PROFILE extreme close: his squashed cheek, and a paw coming down from the top)

| actor / part | state id | what |
|---|---|---|
| hero | `profile_squash_desk` | hero left profile, cheek squashed on the desk, drool (extreme close) |
| cat_paw | `above_frame` | cat foreleg + round paw, drawn at the landing position (on_head); slid up out of frame by dy (not drawn as its own picture: the paw is placed out of frame by dy) |
| cat_paw | `on_head` | the paw resting on his head (contact made, pads flat) |

| frame | who | what |
|---|---|---|
| 109 | all | OPEN extreme close on the squashed cheek; soft push 1.00 -> 1.03 about (560, 700). No breath on the hero here (the dent must read): the drool stretches on a 2 s loop |
| 142 | cat_paw | 'SE-cretly' (S 153): the paw slides down from above the frame 142-154 (dy -420 -> 0, out_cubic: fast in, soft landing) |
| 154 | hero | contact on 154: the head dents 6 px 154-157 (out_cubic) and springs back 157-163; then still to the cut (25 f) |

**Reads:** hero profile_squash_desk reads dy (whole head, about the desk contact) + drool; cat_paw on_head reads dy (px, the paw and foreleg only, from the top edge)

### Shot 3   frames 188-248   "genius."   (LOW THREE-QUARTER FRONT, tight: the 'genius' lifts his head)

| actor / part | state id | what |
|---|---|---|
| hero | `lift_paper_cheek` | hero raised on one elbow, paper stuck to the cheek, eyes half open (low 3/4 right) |
| cat | `sit_desk_halflids` | cat sitting on the desk, half-lids |

| frame | who | what |
|---|---|---|
| 188 | all | NO BEAT: the cut on 'genius' (S 189, cut 188) is the gag (G3). Readable from frame 1: hero up on the elbow, the sheet stuck to his cheek; soft pull 1.04 -> 1.00 |
| 188 | hero.paper | the hanging sheet swings from the cut: paper.rot 7 deg on a 22 f sine dying out (decay 1.6): follow-through of the head lift that happened on the cut |
| 218 | hero | one slow blink 218-231 (lids 0 -> 1 in 5 f, held 2, open 6) |

**Reads:** hero lift_paper_cheek reads lids (0 open .. 1 shut, over the half-open lids) and paper.rot (deg, the hanging part of the sheet about its stuck corner); cat sit_desk_halflids + breath

### Shot 4   frames 249-416   "Number five, you talk to yourself."   (PROFILE, MEDIUM, the bulb string above: the professor of one)

| actor / part | state id | what |
|---|---|---|
| hero | `pace_walk_a` ADD | hero right-profile pacing, hand raised lecturing: walk drawing walk_a (feet on the floor line) (= pace_lecture_profile, the Director's id) |
| hero | `pace_pass_1` ADD | hero right-profile pacing, hand raised lecturing: walk drawing pass_1 (feet on the floor line) |
| hero | `pace_walk_b` ADD | hero right-profile pacing, hand raised lecturing: walk drawing walk_b (feet on the floor line) |
| hero | `pace_pass_2` ADD | hero right-profile pacing, hand raised lecturing: walk drawing pass_2 (feet on the floor line) |
| cat | `loaf_bed_34` | cat loaf on the bed, 3/4 front, eyes ahead |
| cat | `loaf_sideeye` | same loaf, only the pupils slid to the hero (head still) |
| bulbs | `lit_0` | the 5-bulb string, all dark |
| bulbs | `lit_1` | bulb 1 lit, warm pool on the wall round it |

| frame | who | what |
|---|---|---|
| 249 | all | OPEN mid-stride: walk cycle a/pass/b/pass, 8 f each (a step every 16 f), dx 0 -> -120 linear, 1.5 px step bob; mouth from the voice; soft drift 1.00 -> 1.03 with cx 560 -> 530 (the camera follows the walk) |
| 270 | bulbs | 'FIVE' (S 273): bulb 1 lights 270-274 (blend lit_0 -> lit_1 out_cubic), glow overshoots 8 % and settles over 8 f; the wall pool rises with it |
| 354 | cat | 'your-SELF' (S 363): pupils slide to him 354-364 (10 f in_out), then DEAD STILL to the cut (53 f): no blink, no breath on the cat |

**Reads:** hero walk cycle pace_walk_a/pace_pass_1/pace_walk_b/pace_pass_2 (cycle, 8 f each) reads dx, dy + mouth; cat loaf_bed_34 -> loaf_sideeye (blend = pupil slide only); bulbs lit_0 -> lit_1 (blend = bulb 1 glow 0 -> 1, may exceed 1 by 0.08: brighter)

### Shot 5   frames 417-509   "People think it's strange,"   (OVER HIS SHOULDER, out of the window, across the alley to the neighbour's window)

| actor / part | state id | what |
|---|---|---|
| hero | `ots_rear34_talking` | hero 3/4 rear over the right shoulder: cheek, ear with pencil, mouth corner talking |
| neighbour | `brushing_a` ADD | neighbour chest-up in his window brushing, brush to the left |
| neighbour | `brushing_b` ADD | same, brush to the right |
| neighbour | `frozen_stare` | neighbour frozen mid-brush (= brushing_a), only the pupils slid to the hero |
| neighbour | `curtain_draw` | neighbour, one hand up holding the curtain edge (reads curtain 0-1: the curtain drawn across him, his hand at its edge) |

| frame | who | what |
|---|---|---|
| 417 | all | OPEN over his shoulder (mouth corner moving with the voice) onto the neighbour scrubbing: 2 drawings, 3 f each; soft push 1.00 -> 1.04 about (650, 600) |
| 466 | neighbour | 'STRANGE' (S 465): the scrub stops dead on 466 (held on brushing_a: no jump), the pupils slide to the hero 466-476 and hold 10 f |
| 486 | neighbour | 486-494 the hand comes up to the curtain edge (8 f), the curtain slides across 486-504 (curtain 0 -> 1, 18 f in_out, the hand rising with it); closed 6 f before the cut |

**Reads:** hero ots_rear34_talking + mouth + breath; neighbour brushing_a/brushing_b (cycle) -> frozen_stare (blend = pupils) -> curtain_draw (blend = arm up) + channel curtain (0-1, the curtain's leading edge in his hand)

### Shot 6   frames 510-621   "but studies show talking out loud"   (HIGH THREE-QUARTER over the heaped drawer)

| actor / part | state id | what |
|---|---|---|
| hero | `kneel_drawer_high34` | hero kneeling at the heaped drawer, high 3/4 front-left, one ball hand conducting |

| frame | who | what |
|---|---|---|
| 510 | all | OPEN high over the heap, mouth with the voice; the conducting hand rocks 3 deg (40 f) from 526 to the tag; soft push 1.00 -> 1.04 |
| 537 | tag_lupyan | 'SHOW' (S 548): the tag slides in from the left edge 537-547 (out_cubic, no overshoot); screen-fixed, carried through 7-8 with no new entrance |
| 558 | bubble_key | 'TALK-ing' (S 569): the key bubble grows from his mouth 558-568 (p 0 -> 1 out_cubic, no bounce); held to the cut (54 f). Tag and bubble are 21 f apart (the Director's two words) |
| 600 | hero | one blink (3 f) |

**Reads:** hero kneel_drawer_high34 + mouth + breath + hand.rot (deg, the raised ball hand about the wrist); overlays tag_lupyan (slide from the left, p 0-1), bubble_key (grow from the mouth, p 0-1, scale about the tail)

### Shot 7   frames 622-708   "helps your brain focus and"   (EYE LEVEL from behind the heap: his arm goes in to the elbow; the cat at the window beyond)

| actor / part | state id | what |
|---|---|---|
| hero | `arm_in_heap` | hero arm in the heap to the elbow, 3/4 front-right |
| hero | `arm_in_heap_squint` | same, eyes narrowed to a focus squint, the arm 30 px deeper |
| cat | `sill_chatter_a` ADD | cat on the sill, right profile, jaw shut (= sill_chatter) |
| cat | `sill_chatter_b` ADD | same, jaw open (chatter) |
| pigeon | `ledge_profile` | pigeon on the outside ledge, profile (bob via dy) |

| frame | who | what |
|---|---|---|
| 622 | all | OPEN behind the heap: arm in, cat chattering on the sill (2 drawings, 3 f each, the whole shot), pigeon bob 2 px on threes; tag carried (static); soft push 1.00 -> 1.03 |
| 667 | hero | 'FO-cus' (S 674): squint + arm 30 px deeper 667-675 (8 f in_out, settle 3 %); minor gag, small |

**Reads:** hero arm_in_heap -> arm_in_heap_squint (blend: lids and the arm depth); cat sill_chatter_a/_b cycle; pigeon ledge_profile reads dy (on threes); tag_lupyan static

### Shot 8   frames 709-796   "find things faster."   (LOW INSERT from inside the heap: the ball hand bursts up with the keys)

| actor / part | state id | what |
|---|---|---|
| hero | `reach_heap_low` | hero from below in the heap, arm in, face searching |
| hero | `keys_up_smug` | same camera, the ball hand up holding the key ring, smug face |

| frame | who | what |
|---|---|---|
| 709 | all | OPEN from inside the heap: reaching, face searching; tag carried; soft push 1.00 -> 1.04 about (540, 680) |
| 739 | hero | 'FAST-er' (S 752): wind-up (arm sinks, blend -0.08) 739-745, burst up 745-753 (8 f in_out), settle 6 % 8 f; the keys swing from 753 (14 deg, 18 f period, dying out by the cut) |
| 775 | hero | one blink (smug) |

**Reads:** hero reach_heap_low -> keys_up_smug (blend: the arm on its arc from the heap to up, face lerp) + keys.rot (deg, about the ring in the hand); tag_lupyan static

### Shot 9   frames 797-973   "You're not crazy, you're thinking in stereo."   (MIRRORED TWO-SHOT, waist-up, each in three-quarter toward the centre line)

| actor / part | state id | what |
|---|---|---|
| hero | `easy_pocket_34` | hero A waist-up 3/4 toward the centre, hand in pocket, easy smile |
| hero | `point_mirror` | hero pointing straight-armed at the other (ball hand), brows up, mouth open |
| hero_b | `offscreen_left` | hero B, not drawn (placed off the left edge) (not used: B is drawn as mirror_idle placed off the left edge by dx from the cut) |
| hero_b | `mirror_idle` | hero B = A's mirror image, idle (pencil on the other ear) |
| cat.head | `cat_head_front` ADD | cat head front (body sit_bed_front34 fixed) |
| cat.head | `cat_head_left` ADD | cat head 3/4 left (to hero B) |
| cat.head | `cat_head_right` ADD | cat head 3/4 right (to hero A) |
| cat | `sit_bed_front34` | cat sitting on the bed end, 3/4 front (body); 'tennis_heads' = the head part below |

| frame | who | what |
|---|---|---|
| 797 | all | OPEN locked (symmetry is the joke): A on the right, easy; B off the left edge; the cat between them. No camera move in this shot |
| 854 | hero_b | 'THINK-ing' (S 873): B slides in 850-872 (dx -760 -> 0, out_cubic: the Director's 12 f moved 190 px on its first frame; 22 f moves 99 px, still off screen, then slows into place) |
| 904 | hero + hero_b | 'STE-reo' (S 919): both wind up (blend -0.06) 904-910 and point 910-920 on the SAME frames, settle 6 % 8 f |
| 924 | cat.head | the cat reacts: head to B 924-934, holds 8 f, to A 942-954 (12 f through front); then held 20 f to the cut |

**Reads:** hero easy_pocket_34 -> point_mirror (blend: arm out on its arc, brows); hero_b offscreen_left/mirror_idle -> point_mirror (mirror of A) reads dx; cat sit_bed_front34 + head part cat_head_front/left/right (head.blend = yaw lerp)

### Shot 10   frames 974-1033   "Number four,"   (LOW ALONG THE WIRE: bulb 2 with a sock hanging over it)

| actor / part | state id | what |
|---|---|---|
| bulbs | `lit_1_sock_on_2` | string from below along the wire: bulb 1 lit, the sock over dark bulb 2 |
| bulbs | `lit_2_sock` | bulb 2 lit inside the sock: the sock glows orange from within |

| frame | who | what |
|---|---|---|
| 974 | all | OPEN low along the wire; the sock sways 2 px (60 f); soft push 1.00 -> 1.03 |
| 995 | bulbs | 'FOUR' (S 998): bulb 2 lights 995-999 out_cubic, glow settles 4 % over 8 f (minor gag: soft); held 35 f |

**Reads:** bulbs lit_1_sock_on_2 -> lit_2_sock (blend = the sock's inner glow 0-1) + sock.dx (px)

### Shot 11   frames 1034-1160   "your room is a mess."   (TOP-DOWN over the floor: the only clean patch is shaped like him)

| actor / part | state id | what |
|---|---|---|
| hero | `starfish_top` | hero starfished on his back, top-down, flat eyes at the ceiling |
| cat | `basket_hidden` | laundry basket from above, the cat hidden (only the ear tips in the clothes) |
| cat | `basket_peek` | the cat's head and front paws up over the rim |

| frame | who | what |
|---|---|---|
| 1034 | all | OPEN top-down: the clean patch shaped like him is the joke, readable at once; soft push 1.00 -> 1.03 with 2 deg of rotation |
| 1074 | hero | one blink (flat face) |
| 1090 | cat | 'MESS' (S 1099): the head and paws rise 1090-1100 (out_cubic, settle 3 %); the ears trail by 4 f (follow: ears.lift = blend 4 f late) |

**Reads:** hero starfish_top + blink + breath; cat basket_hidden -> basket_peek (blend: rise out of the clothes) + ears.lift (0-1, ears up, trails the blend by 4 f); camera rot

### Shot 12   frames 1161-1234   "Clothes on the chair,"   (WORM'S-EYE up the clothes mountain, tilting up to the summit)

| actor / part | state id | what |
|---|---|---|
| cat | `summit_loaf_proud` | cat summit loaf, chin up, rim-lit, from far below |
| hero | `small_lookup_rear34` | hero head small from below-behind, looking up |

| frame | who | what |
|---|---|---|
| 1161 | all | OPEN at the chair legs; the camera TILTS UP 1161-1183 (pan_y 0 -> +160 px, in_out_cubic: the picture slides down, the summit comes in), then the soft drift 1.00 -> 1.00 only |
| 1193 | light | 'CHAIR' (S 1204): rays 0 -> 1.08 1193-1205 (out_cubic), back to 1.0 by 1213: the mock-epic glory |
| 1205 | cat | the cat holds DEAD STILL (no breath, no ear twitch: the Director's ear twitch at +40 falls after the cut, and the gag needs 30 f of stillness) |

**Reads:** camera pan_y (px: the whole picture moves down by pan_y; draw the mountain 160 px taller than the frame); light rays (0-1, may reach 1.08); cat summit_loaf_proud static; hero small_lookup_rear34 + breath

### Shot 13   frames 1235-1337   "papers everywhere."   (OVER HIS SHOULDER at the desk: the cat sweeps the papers off, looking at him)

| actor / part | state id | what |
|---|---|---|
| cat | `desk_paw_ready` | cat on the desk 3/4 front, paw raised over the stack, eyes on him |
| cat | `swipe_1` | paw swept out: ONE sheet off (eyes still on him) |
| cat | `swipe_2` | paw swept further: THREE sheets off |
| cat | `swipe_3` | full sweep: the whole stack sliding off (eyes on him) |
| hero | `ots_rear34_desk` | hero 3/4 rear-right at the desk (cheek, ear with pencil) |

| frame | who | what |
|---|---|---|
| 1235 | all | OPEN over his shoulder at the cat, paw raised, staring at him; soft push 1.00 -> 1.03 about (500, 700). The eyes never leave him |
| 1250 | cat | swipe 1 1250-1256 (6 f strike, in_cubic; no earlier: 'PA-pers' S 1243 is 8 f after the cut); 1 sheet falls 1256-1274 (fall1, t squared) |
| 1262 | cat | paw back up 1262-1268, swipe 2 1268-1274 on 'EV-erywhere' (S 1273); 3 sheets fall 1274-1292 |
| 1282 | cat | paw back up 1280-1288 (8 f), hold 2, swipe 3 1290-1296 on '-WHERE' (loudest nucleus 1295); the stack slides off 1296-1318; held 42 f to the cut |

**Reads:** cat desk_paw_ready <-> swipe_1/_2/_3 (blend: the paw on its arc; strikes are in_cubic: fast at contact) + fall1/fall2/fall3 (0-1 sheet groups falling below the desk edge, t squared already); hero ots_rear34_desk + breath

## Batch B - Artist B: shots 14-27 and 42

### Shot 14   frames 1338-1472   "One study found people in messy rooms"   (EYE-LEVEL PROFILE in the heap: sketching fast)

| actor / part | state id | what |
|---|---|---|
| hero | `sketch_profile` | hero sunk in the heap, left profile, sketching on the pad (pencil in hand, ear empty) |
| hero | `sketch_flick` | same, elbow flicked out sideways, eyes still down on the pad |
| hero.hand | `scribble_a` ADD | pencil hand scribble drawing a |
| hero.hand | `scribble_b` ADD | pencil hand scribble drawing b |
| sock | `on_pile` | a sock on the pile top above the pad (reads slide 0-1 onto the pad, fly 0-1 flicked away) |

| frame | who | what |
|---|---|---|
| 1338 | all | OPEN in the heap: scribble 2 drawings 4 f each (hand part); soft push 1.00 -> 1.03 about (500, 800) |
| 1366 | tag_vohs | 'FOUND' (S 1377): the tag slides in 1366-1376; screen-fixed, carried through 15 |
| 1419 | sock | 'MES-sy' (S 1428, hedge: frame check): the sock slides onto the pad 1419-1429 (in_out) |
| 1435 | hero | the scribble stops 1435; the elbow flicks 1435-1443 (out_cubic), the sock flies off 1441-1455 (t squared); back to sketching 1447-1455, scribble restarts 1455. Eyes never leave the pad |

**Reads:** hero sketch_profile <-> sketch_flick (blend: the elbow on its arc) + hand part scribble_a/_b (cycle) + blink + breath; sock on_pile reads slide (0-1 pile -> pad), fly (0-1 off the pad to the right, out of frame)

### Shot 15   frames 1473-1605   "came up with more creative ideas."   (HIGH THREE-QUARTER REAR over his shoulder: the finished pages stack up beside him)

| actor / part | state id | what |
|---|---|---|
| hero | `sketch_high_rear34` | hero high 3/4 rear-right, sketching |
| hero.hand | `pencil_a` ADD | pencil hand drawing a |
| hero.hand | `pencil_b` ADD | pencil hand drawing b |
| stack | `mid` | page stack, mid height |
| stack | `tall` | page stack two inches taller (more pages, same base) |

| frame | who | what |
|---|---|---|
| 1473 | all | OPEN high over his shoulder; pencil hand on a 2-drawing cycle (4 f); tag carried; soft pull 1.03 -> 1.00 |
| 1524 | stack | 'cre-A-tive' (S 1535, hedge: frame check): the stack grows 1524-1534 (the top sheaf rises onto it, out_cubic, settle 3 %), no size pop |

**Reads:** hero sketch_high_rear34 + hand part pencil_a/_b cycle + breath; stack mid -> tall (blend = stack height, the top pages move, the base never)

### Shot 16   frames 1606-1711   "Chaos outside, ideas"   (CLOSE THREE-QUARTER on his face in the chaos, then the push into the ear)

| actor / part | state id | what |
|---|---|---|
| hero | `calm_34_ear` | hero close 3/4 front-left, ear to the lens, sock on the tuft, eyes half-down |

| frame | who | what |
|---|---|---|
| 1606 | all | OPEN close on the calm face in the mess; a paper slides off a heap behind (bg paper slide 0-1, 160 f); camera creeps 1.00 -> 1.012 linear to 1682 (never dead) |
| 1640 | hero | one blink |
| 1682 | camera | 'i-DE-as' (S 1688): the push into the ear 1682-1702: scale 1.012 -> 6.0 about (700, 740), in_cubic (the Director's frames kept: it lands as the vowel ends); light dark 0 -> 1 1696-1702; held dark 10 f to the cut |

**Reads:** hero calm_34_ear + breath; bg paper slide (0-1); light dark (0-1: the inside of the ear goes black, the whole frame at 1)

### Shot 17   frames 1712-1782   "inside."   (WIDE, SLIGHTLY HIGH, the dollhouse view of the tidy room inside his head)

| actor / part | state id | what |
|---|---|---|
| hero_tiny | `write_calm_34` | tiny hero writing at the desk in the head-room |
| hero_tiny | `write_tiny_a` ADD | tiny hero writing drawing a (= write_calm_34) |
| hero_tiny | `write_tiny_b` ADD | tiny hero writing drawing b |
| cat_tiny | `loaf_side` | tiny cat loaf, side |

| frame | who | what |
|---|---|---|
| 1712 | all | NO BEAT: the cut is the reveal (G13; 'in-SIDE' S about 1725, the cut 1712 is the Director's). Camera pulls 1.06 -> 1.003 1712-1745 out_cubic (fast off the cut), then rests on a slow creep to 1.00 (38 f): the reveal stops and is read |
| 1712 | hero_tiny | writing 2 drawings, 6 f each, the whole shot; the tiny cat breathes 1 px |

**Reads:** hero_tiny write_tiny_a/_b cycle; cat_tiny loaf_side + breath dy

### Shot 18   frames 1783-1935   "Number three, you stay up late."   (HIGH from over the bed's foot: wide-eyed in bed, phone glow, the cat's huge pupils)

| actor / part | state id | what |
|---|---|---|
| hero | `bed_awake_high` | hero in bed from above the foot, eyes wide, phone up, blanket to the chin |
| cat | `bedfoot_rear34_pupils` | cat at the bed's foot, rear 3/4, huge pupils |
| bulbs | `lit_2` | bulbs 1-2 lit |
| bulbs | `lit_3` | bulb 3 lit, warming the wall |

| frame | who | what |
|---|---|---|
| 1783 | all | OPEN high over the bed's foot: wide eyes, phone glow, the cat's huge pupils; soft push 1.00 -> 1.03 |
| 1806 | bulbs | 'THREE' (S 1809): bulb 3 lights 1806-1810, glow settle 8 % over 8 f |
| 1833 | hero | one blink (3 f) |
| 1868 | time_card | 'LATE' (S 1877): the card fades in and drops 24 px into place 1868-1878 (out_cubic); at rest 48 f; fades out 1926-1934 (in_cubic), gone 2 f before the cut |

**Reads:** hero bed_awake_high + blink + breath; cat bedfoot_rear34_pupils + tail.rot (deg); bulbs lit_2 -> lit_3 (blend = bulb 3 glow); overlay time_card (alpha, dy px)

### Shot 19   frames 1936-2081   "While everyone's asleep, your brain finally"   (LOW WIDE from the alley up the apartment block: one window still lit)

| actor / part | state id | what |
|---|---|---|
| block | `four_lit` | apartment block from the alley, 12 windows; 3 other windows lit (win_a/b/c) + his (always lit, eyes_on 0-1); one_lit / one_lit_eyes = the same drawing with win_* 0 and eyes_on 1 |

| frame | who | what |
|---|---|---|
| 1936 | all | OPEN low up the facade, four windows lit; soft push 1.00 -> 1.05 toward his window; clouds drift (bg sky 0-1 per 600 f) |
| 1973 | block | 'a-SLEEP' (S 1986, check word): windows off 1973-1979, 1977-1983, 1981-1987 (6 f in_out each, 4 f apart); only his stays lit |
| 2028 | block | 'BRAIN' (S 2031): two eye dots glint open in his window 2028-2032 (out_cubic). Moved from 'finally' (S 2063): there it was 18 f before the G16 cut at 2082; minor gags keep 24 f+ from a main gag. Held 50 f |

**Reads:** block four_lit reads win_a, win_b, win_c (lit 1 -> 0, three of the other windows), eyes_on (0-1, two eye glints in his window); bg sky drift

### Shot 20   frames 2082-2134   "wakes up."   (LOW from the bed's foot: he bolts upright; the cat mid-leap across the bed)

| actor / part | state id | what |
|---|---|---|
| hero | `bolt_upright_notebook` | hero bolt upright holding a notebook, eyes wide, tuft standing (low from the bed's foot) |
| cat | `zoomie_leap_a` | cat mid-leap side view: take-off stretch |
| cat | `zoomie_leap_b` ADD | mid-leap: tucked |
| cat | `zoomie_leap_c` ADD | mid-leap: reaching forward |

| frame | who | what |
|---|---|---|
| 2082 | all | NO BEAT: the cut on 'wakes' is the gag (G16; S about 2086, the cut 2082). Readable at once: he is already upright, the cat already mid-air; soft push 1.00 -> 1.03 |
| 2082 | cat | leap drawings a/b/c 4 f each; fly 0.3 -> 1.0 linear 2082-2116 (uniform t on the Artist's arc = gravity), off frame right by 2116; 19 f still at the end |
| 2082 | hero | tuft wobble 8 deg, 10 f period, decaying over 40 f (follow-through); no blink (shocked) |

**Reads:** hero bolt_upright_notebook + tuft.rot (deg, about the tuft root); cat zoomie_leap_a/_b/_c cycle + fly (0-1 along a flat parabola from the left edge to past the right edge; at 0.3 the cat is left of centre)

### Shot 21   frames 2135-2225   "Research has linked night owls"   (OVER THE OWL from the sill outside, low, into his lit window)

| actor / part | state id | what |
|---|---|---|
| owl | `landing_wings` | tawny owl on the sill, wings open (just touching down), rear 3/4 |
| owl | `perched_rear34` | owl perched, wings folded, rear 3/4 |
| hero | `desk_lookup_34_glass` | hero at the desk through the glass, looking up at the owl |

| frame | who | what |
|---|---|---|
| 2135 | all | OPEN over the owl just touching down, wings open; soft push 1.00 -> 1.03 about (520, 760) |
| 2151 | owl | the owl sinks 30 px onto the sill 2151-2184 (out_cubic) |
| 2153 | tag_kanazawa | 'HAS' (S 2164, check word): tag slides in 2153-2163; carried through 22 |
| 2178 | owl | 'NIGHT' (S 2191): wings fold 2178-2190 (12 f in_out on the wing arcs, settle 4 %), feathers ruffle (decaying) after |
| 2208 | hero | one blink |

**Reads:** owl landing_wings -> perched_rear34 (blend: wings fold on their arcs) reads dy + feathers (-1..1 small ruffle); hero desk_lookup_34_glass + blink + breath; tag_kanazawa slide

### Shot 22   frames 2226-2388   "with higher scores on intelligence tests."   (PROFILE TWO-SHOT across the glass: hero inside right, owl outside left)

| actor / part | state id | what |
|---|---|---|
| hero | `profile_L_glass` | hero left profile at the glass |
| hero | `nod` | hero nod-down (head pitched 15 deg) |
| hero | `page_up` | hero raising the finished puzzle page to the glass |
| owl | `profile_R_sill` | owl right profile on the sill |
| owl | `owl_nod` ADD | owl nod-down (head bobbed) (the Director's 'nod') |
| owl.head | `owl_head_0` ADD | owl head yaw 0 (profile, body fixed) |
| owl.head | `head_170` | owl head turned 170 deg to the page (drawn at 45/90/135/170; pick the nearest to blend x 170) |

| frame | who | what |
|---|---|---|
| 2226 | all | OPEN locked (deadpan exchange): hero inside right, owl outside left, profiles; tag carried |
| 2259 | hero + owl | 'SCORES' (S 2274): nod down 2259-2273, up 2273-2287 (14 f in_out each, no overshoot: solemn); the owl the same 2 f behind |
| 2293 | hero | 'in-TEL-ligence' (S 2310): wind-up 2293-2299, page up to the glass 2299-2309, settle 5 % |
| 2330 | owl.head | 'TESTS' (S 2339): the head swivels 0 -> 170 deg 2330-2340 (out_cubic: fast then slowing, so the drawn yaws 45/90/135/170 step about 2 f apart like the Director's plan); body never moves; held 49 f to the cut |

**Reads:** hero profile_L_glass <-> nod, -> page_up (blend: head pitch / arm on its arc); owl profile_R_sill <-> owl_nod (blend) + head part owl_head_0 -> head_170 (head.blend x 170 = yaw deg; draw the nearest drawn yaw); tag_kanazawa static

### Shot 23   frames 2389-2443   "Number two,"   (HIGH from the bulb string down to the doorway: bulb 4 can't decide, nor can the cat)

| actor / part | state id | what |
|---|---|---|
| bulbs | `lit_4_flicker` | bulb 4 lit (the flicker's 'on' state) |
| cat | `doorway_paw_up` | cat frozen half through the door, side view, one paw up |

| frame | who | what |
|---|---|---|
| 2389 | all | OPEN high from the string down to the doorway; the cat DEAD STILL the whole shot (no breath, no whisker twitch: frozen is the joke); soft push 1.00 -> 1.03 |
| 2412 | bulbs | 'TWO' (S 2414): bulb 4 on 2411-2415 (4 f in_out), held 6, off 2421-2425, held off 2, on 2427-2431 and settles 8 % over 8 f; held 13 f |

**Reads:** bulbs lit_3 <-> lit_4_flicker (blend = bulb 4 glow, fast 3 f ramps); cat doorway_paw_up static

### Shot 24   frames 2444-2580   "you overthink everything."   (EYE-LEVEL THREE-QUARTER: cross-legged on the bed, the phone's back to us)

| actor / part | state id | what |
|---|---|---|
| hero | `phone_hover_34` | hero cross-legged on the bed, ball hand hovering over the phone, eyes on it |
| hero | `phone_hover_dart` | same, the hovering hand pulled back toward the chest |
| hero.eyes | `eyes_phone` ADD | eye dots on the phone |
| hero.eyes | `eyes_left` ADD | eye dots darted left |
| hero.eyes | `eyes_right` ADD | eye dots darted right |
| cat | `doorway_paw_up_small` | cat in the doorway behind, small, paw still up |

| frame | who | what |
|---|---|---|
| 2444 | all | OPEN eye-level 3/4: hand hovering over the phone; breath; one blink at 2475; the cat behind frozen; soft push 1.00 -> 1.04 |
| 2506 | hero.eyes | 'EV-erything' (S 2511): eyes dart left 2505-2510 (5 f in_out: a quick pupil slide), right 2514-2520; the hand pulls back 2522-2532 (10 f in_out); eyes back to the phone 2544-2550; blink 2570 |

**Reads:** hero phone_hover_34 -> phone_hover_dart (blend: the hand back on its arc) + eyes part eyes_phone/left/right (eyes.blend = pupil slide) + blinks + breath; cat doorway_paw_up_small static

### Shot 25   frames 2581-2648   "One text and you've"   (CLOSE, phone-glow from below: he sends it, and regrets it at once)

| actor / part | state id | what |
|---|---|---|
| hero | `send_determined` | hero close, phone-glow from below, thumb over the phone, determined |
| hero | `regret` | same, the hand dipped (pressed), face to regret |

| frame | who | what |
|---|---|---|
| 2581 | all | OPEN close, lit from below, determined; soft push 1.00 -> 1.04; no blink (shock) |
| 2596 | hero | 'TEXT' (S 2603): press + regret 2596-2604 (8 f out_cubic, settle 3 %); a sweat drop eases on and slides 20 px 2610-2622; held 27 f |

**Reads:** hero send_determined -> regret (blend: hand dip, face) + sweat (0-1: drop alpha and 20 px slide down the temple)

### Shot 26   frames 2649-2759   "played out 10 different endings."   (HIGH, almost top-down over the bed: ten of him pop up round the bed)

| actor / part | state id | what |
|---|---|---|
| hero | `phone_center_high` | hero cross-legged with the phone, from high above |
| hero.head | `head_center` ADD | his head looking at the phone |
| hero.head | `head_left` ADD | his head turned to the ring's left side |
| hero.head | `head_right` ADD | his head turned to the bottom right (the skeleton) |
| clones | `ring` ADD | the ten clone endings around the bed, each drawn at its place (c1..c9 clockwise, c10 the skeleton bottom right) (shot list 'none' at the cut = all c* 0) |

| frame | who | what |
|---|---|---|
| 2649 | all | OPEN almost top-down: the hero alone with the phone; soft pull 1.03 -> 1.00 as the ring fills; no blink (dread) |
| 2681 | clones | 'TEN' (S 2686): clones 1-9 appear clockwise, landing 2687, 2690 ... 2711 (each c_k 0 -> 1 over 6 f in_out = alpha 0 -> 1 and a 14 px rise; NO size pop, lead rule; the Director's 4 f spacing became 3 f so the ring is full before 'endings') |
| 2691 | hero.head | his head turns to the ring 2691-2701, and to the skeleton 2708-2718 |
| 2707 | clones | 'EN-dings' (S 2714): the skeleton appears 2707-2715 (8 f, the slowest, alone after a 4 f gap); held 45 f |

**Reads:** hero phone_center_high + head part head_center/left/right (head.blend = yaw) + breath; clones ring reads c1..c10 (0-1 each: alpha = c, dy = (1 - c) x 14 px upward rise, no scale)

### Shot 27   frames 2760-2828   "It's exhausting,"   (MATTRESS-LEVEL PROFILE: face-down in the pillow, the phone buzzing beside him)

| actor / part | state id | what |
|---|---|---|
| hero | `facedown_pillow_profile` | hero face-down in the pillow, mattress-level right profile |
| phone | `facedown` | phone face-down on the mattress (reads buzz 0-1: lines and a 2 px jitter) |

| frame | who | what |
|---|---|---|
| 2760 | all | OPEN mattress-level: face in the pillow; breath only; soft pull 1.03 -> 1.00 |
| 2785 | phone | 'ex-HAUST-ing' (S 2786): buzz lines on 2785-2787, the phone jitters 2 px on a 4 f sine 2785-2801, lines off 2797-2801; he never moves; held 28 f |

**Reads:** hero facedown_pillow_profile + breath; phone facedown reads buzz (0-1 buzz lines) and dx (px jitter)

### Shot 42   frames 4157-4232   "all five."   (LOW THREE-QUARTER up at the clothes-chair throne by the night window: the friend who does all five)

| actor / part | state id | what |
|---|---|---|
| cat | `throne_chatter_34L` | cat on the clothes summit at night, 3/4 front-left, jaw shut, eyes on the owl |
| cat | `throne_chatter_open` ADD | same, jaw open (chatter) |
| cat | `eyes_lens_blink` | same cat, jaw shut, pupils slid to the lens (blinks via lids) |
| owl | `sill_front34` | owl on the outside sill, front 3/4, small through the glass |

| frame | who | what |
|---|---|---|
| 4157 | all | OPEN low up at the throne: the cat chattering at the owl (2 drawings 3 f); camera push 1.00 -> 1.025 out_cubic 4157-4208, then LOCKED (deadpan): nothing moves from 4208 to the card (25 f) |
| 4170 | owl | one blink (before the beat) |
| 4180 | cat | 'FIVE' (S 4189): the chatter stops (jaw shut) 4180; eyes slide to the lens 4180-4190; slow blink 4194-4208 (6 down, 2 shut, 6 up); then dead still |

**Reads:** cat throne_chatter_34L / throne_chatter_open cycle -> eyes_lens_blink (blend = pupils to the lens) + lids (0-1); owl sill_front34 + blink

## Batch C - Artist C: shots 28-41

### Shot 28   frames 2829-2889   "but it means your mind"   (QUIET PROFILE at the night window)

| actor / part | state id | what |
|---|---|---|
| hero | `window_profile_calm` | hero calm left profile at the night window |

| frame | who | what |
|---|---|---|
| 2829 | all | QUIET. OPEN calm profile at the window; breath 3 px (150 f); soft push 1.00 -> 1.02 |
| 2855 | hero | one slow blink 2855-2869 (6 down, 2 shut, 6 up) |

**Reads:** hero window_profile_calm reads lids (0-1) + breath

### Shot 29   frames 2890-3004   "sees what others miss."   (INSERT at the window corner: a dew drop on a spider thread, his face soft beyond the glass)

| actor / part | state id | what |
|---|---|---|
| hero | `soft_behind_glass` | window corner insert: spider thread with a dew drop, his soft face beyond the glass |

| frame | who | what |
|---|---|---|
| 2890 | all | QUIET. OPEN on the drop; the thread sways (180 f); his face breathes softly; soft push 1.00 -> 1.03 |
| 2937 | light | 'MISS' (S 2950, hedge): glint 0 -> 1 2937-2949 (in_out, no overshoot); held 56 f |

**Reads:** hero soft_behind_glass + breath; light glint (0-1); bg thread sway (-1..1)

### Shot 30   frames 3005-3069   "And number one,"   (LOW BEHIND THE CAT on the bed: bulb 5 stays dark)

| actor / part | state id | what |
|---|---|---|
| cat | `rear34_lookup` | cat on the bed from behind 3/4, head up at the bulbs, tilted right |
| cat | `tilt_confused` | same, head tilted the other way (confused) |
| bulbs | `lit_4` | bulbs 1-4 lit, bulb 5 dark |

| frame | who | what |
|---|---|---|
| 3005 | all | OPEN low behind the cat, head up at the string (bulb 5 dark); tail flick 6 deg (48 f); soft push 1.00 -> 1.03 up toward bulb 5 |
| 3025 | cat | 'ONE' (S 3034): head tilts the other way 3025-3035 (10 f in_out, settle 3 %: minor gag, small); held 35 f |

**Reads:** cat rear34_lookup -> tilt_confused (blend = head roll) + tail.rot + breath; bulbs lit_4 static

### Shot 31   frames 3070-3198   "you enjoy being alone."   (EYE-LEVEL MEDIUM in the crowd of friends: squeezed in the middle)

| actor / part | state id | what |
|---|---|---|
| hero | `party_cup_34` | hero squeezed in the middle with a cup, polite smile |
| hero | `smile_strain` | same, the smile strained wider |
| friend1 | `laugh_34` | friend 1 (curly red, coral) laughing, 3/4 |
| friend1 | `lean_laugh` | friend 1 leaning in right next to his face, laughing |
| friend2 | `chat_profile` | friend 2 (green beanie) chatting, profile |
| friend3 | `chat_34` | friend 3 (high bun) chatting, 3/4 |
| friend4 | `shoulder_cut` | friend 4 shoulder, cut by the frame edge... as a soft near shape only |
| friend*.mouth | `chat_mouth_a` ADD | friend mouth shut |
| friend*.mouth | `chat_mouth_b` ADD | friend mouth open |

| frame | who | what |
|---|---|---|
| 3070 | all | OPEN squeezed in the middle; friends 2 and 3 chat (mouth 2 drawings, 6 f each, on threes), friend 1 laughs (3 px bob, 16 f); soft push 1.00 -> 1.04 (the walls closing) |
| 3120 | friend1 | 'a-LONE' (S 3137): wind-up 3120-3126, leans in 3126-3138 (12 f in_out), settle 4 %; laugh bob resumes 3146 |
| 3132 | hero | his smile strains 3132-3140 (react, 8 f); one blink at 3100; held 59 f |

**Reads:** hero party_cup_34 -> smile_strain (blend: mouth corners, brows) + blink + breath; friend1 laugh_34 -> lean_laugh (blend: lean on the hip arc) + dy; friend2/3 mouth part chat_mouth_a/_b cycle (on threes); friend4 static

### Shot 32   frames 3199-3275   "Parties drain you,"   (CLOSE, LOW FRONT THREE-QUARTER: he pulls the hood shut)

| actor / part | state id | what |
|---|---|---|
| hero | `hood_open_close` | hood stage 1: hood up, open, ball hands on the mustard drawstrings |
| hero | `hood_half` ADD | hood stage 2: drawstrings half pulled, hood closing round the face |
| hero | `hood_shut` | hood stage 3: pulled shut, only the nose shows |

| frame | who | what |
|---|---|---|
| 3199 | all | OPEN close low 3/4, hands on the drawstrings; soft push 1.00 -> 1.04 |
| 3217 | hero | 'DRAIN' (S 3232): stage 1 -> 2 3217-3225, 2 -> 3 3225-3233 (8 f each, one continuous pull; the Director's three stages 8 f apart, landing the SHUT on the stress), settle 4 %; nose-only held 43 f |

**Reads:** hero hood_open_close -> hood_half -> hood_shut (blend: drawstrings and hood edge; hands on the strings at every blend) + breath

### Shot 33   frames 3276-3382   "quiet time charges you."   (HIGH THREE-QUARTER over the sofa: home, and bulb 5 charges)

| actor / part | state id | what |
|---|---|---|
| hero | `sofa_blanket_high34` | hero reclined under a blanket on the sofa, high 3/4 |
| cat | `cushion_curl` | cat curled on its own cushion |
| bulbs | `lit_4_home` ADD | bulbs 1-4 lit, bulb 5 dark (sofa corner view) (shot list id lit_4) |
| bulbs | `charge_5` | bulb 5 at full charge (blend = charge level) |

| frame | who | what |
|---|---|---|
| 3276 | all | OPEN high over the sofa: home, blanket, the cat on its cushion, bulb 5 dark; soft pull 1.03 -> 1.00 |
| 3318 | bulbs | 'CHAR-ges' (S 3331, hedge): bulb 5 fills 3318-3354 (blend 0 -> 1 LINEAR over 36 f, steady like a battery: already visible on the vowel; the Director's ease-in would sit dark for 15 f), glow settles 6 % 8 f |
| 3356 | cat + hero | 'YOU' (S 3356, check word): the cat's slow blink 3356-3370 (6 down, 2 shut, 6 up), his 3360-3374; nothing after, 9 f to the cut |

**Reads:** hero sofa_blanket_high34 reads lids + breath; cat cushion_curl reads lids + breath; bulbs lit_4_home -> charge_5 (blend = bulb 5 charge 0-1, may reach 1.06)

### Shot 34   frames 3383-3508   "One big study found that smarter people"   (HIGH WIDE from the bookshelf corner: the party, and the first friend leaving)

| actor / part | state id | what |
|---|---|---|
| hero | `party_high_cup` | hero with a cup, the party from high |
| friend* | `high_chat` | a friend chatting, from high (each friend in their own colours) |
| friend4 | `wave_leave` | friend 4 turned toward the door, waving back |
| friend4 | `f4_walk_a` ADD | friend 4 walking to the door from high: contact a |
| friend4 | `f4_walk_b` ADD | friend 4 walking: contact b |

| frame | who | what |
|---|---|---|
| 3383 | all | OPEN high wide: the party, five figures; friends 1-3 chat (1.5 px bob on threes); soft push 1.00 -> 1.03 |
| 3414 | tag_li | 'STUD-y' (S 3425): tag slides in 3414-3424; carried through 36 |
| 3467 | friend4 | 'SMART-er' (S 3476): waves and turns 3467-3477 (minor gag), walks from 3485: 2 drawings 8 f each, dx 0 -> -110 linear to the cut |

**Reads:** hero party_high_cup + breath; friends 1-3 high_chat + dy (on threes); friend4 high_chat -> wave_leave (blend), then f4_walk_a/_b cycle + dx; tag_li slide

### Shot 35   frames 3509-3569   "were often happier"   (EYE-LEVEL MEDIUM: a friend leaves past the lens, his smile steps up)

| actor / part | state id | what |
|---|---|---|
| hero | `smile_2_34L` | hero 3/4 front-left at the party, smile size 2 |
| hero | `smile_3` | same, smile size 3 |
| friend2 | `f2_exit_a` ADD | friend 2 walking past the lens, profile, waving: contact a (= exit_past_lens) |
| friend2 | `f2_exit_b` ADD | contact b |

| frame | who | what |
|---|---|---|
| 3509 | all | OPEN medium: friend 2 already walking past the lens (2 drawings 8 f, dx 0 -> -900 in_cubic: speeding up as he passes close); tag carried; soft push 1.00 -> 1.03 |
| 3546 | hero | 'HAP-pier' (S 3553): smile 2 -> 3 3546-3554 (8 f, settle 3 %), the friend out of frame from 3545; held 16 f |

**Reads:** hero smile_2_34L -> smile_3 (blend: mouth size) + blink + breath; friend2 f2_exit_a/_b cycle + dx, dy (a soft dark near shape)

### Shot 36   frames 3570-3673   "with fewer people around."   (HIGH WIDE (34's camera): the room empties; alone and beaming)

| actor / part | state id | what |
|---|---|---|
| hero | `high_smile_3` | hero alone-ish from high, smile 3 |
| hero | `beam_cup_up` | beaming (smile 4), cup raised to no one |
| friend* | `exit_door` | friend turned to the door at the left, waving back |
| friend* | `door_walk_a` ADD | friend walking to the door from high: contact a |
| friend* | `door_walk_b` ADD | contact b |

| frame | who | what |
|---|---|---|
| 3570 | all | OPEN 34's camera: two friends left chatting, the hero smiling; tag carried; soft pull 1.03 -> 1.00 (the empty room) |
| 3586 | friend1 + friend3 | 'FEW-er' (S 3597): friend 1 turns 3586-3596, friend 3 4 f later; each walks 160 px to the door (2 drawings 8 f) and is gone by 3626 / 3630 |
| 3624 | hero | 'a-ROUND' (S 3637): wind-up 3624-3630, beam + cup up 3630-3638, settle 5 %; held 36 f |

**Reads:** hero high_smile_3 -> beam_cup_up (blend: cup arm on its arc, mouth) + breath; friend1/friend3 high_chat -> exit_door (blend), door_walk_a/_b cycle, dx, alpha (0 = through the door)

### Shot 37   frames 3674-3751   "You're not antisocial,"   (FROM THE NEIGHBOUR'S SIDE at blue hour: his lit window)

| actor / part | state id | what |
|---|---|---|
| hero | `desk_write_34R_window` | hero at the desk through the window, writing: drawing a |
| hero | `desk_write_b` ADD | writing drawing b |
| cat | `sill_asleep` | cat asleep on the inside sill, side |

| frame | who | what |
|---|---|---|
| 3674 | all | QUIET. OPEN from the neighbour's side at blue hour; writing 2 drawings 6 f each (on threes); breaths; soft push 1.00 -> 1.03. No beat |

**Reads:** hero desk_write_34R_window / desk_write_b cycle + breath; cat sill_asleep + breath

### Shot 38   frames 3752-3869   "you just think better in silence."   (CLOSE PROFILE writing, the five bulbs soft behind)

| actor / part | state id | what |
|---|---|---|
| hero | `write_profile_R` | hero close right profile writing: drawing a |
| hero | `write_profile_R_b` ADD | writing drawing b |
| hero | `smile_small` | pencil stopped, a small smile |

| frame | who | what |
|---|---|---|
| 3752 | all | QUIET. OPEN close profile writing (2 drawings 4 f), the five bulbs soft behind; soft push 1.00 -> 1.02 |
| 3804 | hero | 'SI-lence' (S 3817): writing stops on drawing a 3804; smile 3804-3816 (12 f in_out, no overshoot); held 54 f |

**Reads:** hero write_profile_R / write_profile_R_b cycle -> smile_small (blend: pencil lifts, mouth) + blink + breath

### Shot 39   frames 3870-3970   "So, how many did you get?"   (SLIGHTLY LOW THREE-QUARTER: he turns to us and shows the five bulbs)

| actor / part | state id | what |
|---|---|---|
| hero | `address_turn_34R` | hero on the chair turned to the lens, 3/4 front-right |
| hero | `address_bulbs` | same, ball hand lifted up at the bulbs |

| frame | who | what |
|---|---|---|
| 3870 | all | OPEN turned to the lens (the turn is the cut); mouth with the voice (the address); soft push 1.00 -> 1.03 about (600, 600) |
| 3895 | hero | 'MAN-y' (S 3912, check word): wind-up 3895-3901, hand up 3901-3911, settle 4 %; one blink 3944 |

**Reads:** hero address_turn_34R -> address_bulbs (blend: arm on its arc) + mouth + blink + breath

### Shot 40   frames 3971-4067   "Tell me your number in the comments"   (HIGH, looking down at him looking up: 'down there, in the comments')

| actor / part | state id | what |
|---|---|---|
| hero | `lookup_high_34L` | hero from above looking up at the lens |
| hero | `gesture_down` | same, ball hand gesturing down (stops at y 1200), eyes on the lens |

| frame | who | what |
|---|---|---|
| 3971 | all | OPEN from above, looking up; mouth with the voice; soft push 1.00 -> 1.03 |
| 4016 | hero | 'COM-ments' (S 4027): hand down 4016-4026 (10 f in_out, settle 4 %); eyes stay on the lens; blink 3996 |

**Reads:** hero lookup_high_34L -> gesture_down (blend: arm on its arc; the hand must stop at y 1200, above the caption band's lower half) + mouth + blink + breath

### Shot 41   frames 4068-4156   "and send this to the friend who does"   (EYE-LEVEL CLOSE THREE-QUARTER: his eyes slide to screen left)

| actor / part | state id | what |
|---|---|---|
| hero | `close_34R_lens` | hero close 3/4 front-right, eyes to the lens |
| hero | `turn_left` | same, head turned to screen left (about 40 deg yaw) |
| hero.eyes | `eyes_lens` ADD | eye dots to the lens |
| hero.eyes | `eyes_screen_left` ADD | eye dots slid to screen left |

| frame | who | what |
|---|---|---|
| 4068 | all | OPEN close, eyes to the lens; mouth with the voice; soft push 1.00 -> 1.02; blink 4086 |
| 4110 | hero | 'FRIEND' (S 4124): eyes slide left 4110-4116 (start 3 f before the head), head turns 4113-4123 (10 f in_out, settle 3 %); held 34 f |

**Reads:** hero close_34R_lens -> turn_left (blend = head yaw) + eyes part eyes_lens -> eyes_screen_left + mouth + blink + breath

## End card

Frames 4233-4382: the standard UNLEARN card; no beats.

## Changes from the Director's plan

- Every beat moved from word start + 1 to the stressed vowel (+1 for gags, -1 for the rest); the table below gives both.
- Swaps became eased in-betweens (lead rule: 8-14 f, no one-frame jumps); bulb snaps are 3-4 f glow ramps with an 8 f settle.
- 9: hero B's slide 12 -> 18 f (63 px a frame at 12). 13: swipes at 1256 / 1274 / 1296 (vowel of 'EV-erywhere' and the loud 'where'), not 1250 / 1262 / 1281.
- 12: the cat's ear twitch dropped (it fell after the cut and broke the hold). 23: the whisker twitch dropped (frozen is the joke).
- 19: the eye glint moved from 'finally' to 'brain' (on 'finally' it was 18 f before the G16 cut; minor gags keep 24 f from main ones).
- 26: clones appear by alpha + a 14 px rise, 3 f apart from 'TEN', not a 110 % pop 4 f apart (lead: no size pops; the ring must be full before 'endings').
- 33: bulb 5 charges linearly over 36 f from 14 f before the vowel (the ease-in sat dark through the word). 42: the camera stops 18 f after the beat (dead still to the card).
- Mouths added on the address to the lens (39-41).

## Stress table (beat words)

| word | text | word starts | S (stressed vowel) | Director's frame - 1 | how read |
|---|---|---|---|---|---|
| 3 | habits | 47 | 61 | 47 | HAB-its: h breath 52-60, a 61 (word start 47 is the end of 'weird') |
| 4 | that | 77 | 88 | 77 | THAT: th 79-86, a 88 |
| 8 | secretly | 148 | 153 | 148 | SE-cretly: s hiss 146-152, e 153 |
| 12 | five, | 263 | 273 | 263 | FIVE: f hiss 265-272, ai 273 |
| 16 | yourself. | 349 | 363 | 349 | your-SELF: s hiss 356-362, e 363 |
| 20 | strange, | 458 | 465 | 458 | STRANGE: s 456-460, t 463-464, ei 465 |
| 23 | show | 537 | 548 | 537 | SHOW: sh 540-547, o 548 |
| 24 | talking | 564 | 569 | 564 | TALK-ing: t burst 566, a 569 |
| 30 | focus | 661 | 674 | 661 | FO-cus: f 664-673, o 674 |
| 34 | faster. | 745 | 752 | 745 | FAST-er: f 744-751, a 752 |
| 39 | thinking | 868 | 873 | 868 | THINK-ing: th 867-872, i 873 |
| 41 | stereo. | 905 | 919 | 905 | STE-reo: s 906-914, t 918, e 919-920 |
| 43 | four, | 988 | 998 | 988 | FOUR: f 989-997, o 998 |
| 48 | mess. | 1094 | 1099 | 1094 | MESS: m 1093-1098 (nasal), e 1099 |
| 52 | chair, | 1194 | 1204 | 1194 | CHAIR: ch 1196-1203, ai 1204 |
| 53 | papers | 1235 | 1243 | 1235 | PA-pers: p 1237, a 1243 |
| 54 | everywhere. | 1261 | 1273 | 1261 | EV-erywhere: 's' of papers 1262-1264, gap, e 1273 (the loudest nucleus is 'where' 1295) |
| 57 | found | 1369 | 1377 | 1369 | FOUND: f 1371-1376, ou 1377 |
| 60 | messy | 1424 | 1428 | 1424 | MES-sy: hedge: m and e run together 1423-1431 at one level; s hiss from 1432. Frame check |
| 66 | creative | 1523 | 1535 | 1523 | cre-A-tive: hedge: k 1525, r, ee 1532, the 'ay' glides 1532-1542, t 1543. Frame check |
| 70 | ideas | 1681 | 1688 | 1681 | i-DE-as: ai 1683, d 1687, ee 1688 |
| 73 | three, | 1797 | 1809 | 1797 | THREE: th 1800-1808, ee 1809 |
| 77 | late. | 1874 | 1877 | 1874 | LATE: l 1875-1876, ei 1877 |
| 80 | asleep, | 1970 | 1986 | 1970 | a-SLEEP (check word): a 1970, s 1974-1984, l 1985, ee 1986 |
| 82 | brain | 2023 | 2031 | 2023 | BRAIN: b 2029, r, ei 2031 |
| 87 | has | 2161 | 2164 | 2161 | HAS (check word): h 2160-2163, a 2164 |
| 89 | night | 2185 | 2191 | 2185 | NIGHT: t of 'linked' 2185-2187, n 2188-2190, ai 2191 |
| 93 | scores | 2260 | 2274 | 2260 | SCORES: s 2262-2268, k 2272, o 2274 |
| 95 | intelligence | 2297 | 2310 | 2297 | in-TEL-ligence: t burst 2306, e 2310 |
| 96 | tests. | 2327 | 2339 | 2327 | TESTS: 's' of -gence 2330-2334, t 2337, e 2339 |
| 98 | two, | 2403 | 2414 | 2403 | TWO: t burst + aspiration 2408-2413, oo 2414 |
| 101 | everything. | 2509 | 2511 | 2509 | EV-erything: e 2511 |
| 103 | text | 2595 | 2603 | 2595 | TEXT: t 2599-2602, e 2603 |
| 108 | 10 | 2675 | 2686 | 2675 | TEN ('10'): t burst 2677, long aspiration, e 2686 |
| 110 | endings. | 2712 | 2714 | 2712 | EN-dings: e 2714 |
| 112 | exhausting, | 2769 | 2786 | 2769 | ex-HAUST-ing: e 2769, gz 2775-2784, aw 2786 |
| 121 | miss. | 2946 | 2950 | 2946 | MISS: hedge: m 2946-2949 (weak), i 2950 |
| 124 | one, | 3028 | 3034 | 3028 | ONE: w glide, o 3034 |
| 128 | alone. | 3126 | 3137 | 3126 | a-LONE: a 3126, l, o 3137 |
| 130 | drain | 3224 | 3232 | 3224 | DRAIN: 's' of parties 3223, d 3229, r, ei 3232 |
| 134 | charges | 3316 | 3331 | 3316 | CHAR-ges: hedge: ch 3323-3329, a 3330-3332. Frame check |
| 135 | you. | 3349 | 3356 | 3349 | YOU (check word): z of 'charges' 3350-3354, y 3355, u 3356 |
| 138 | study | 3412 | 3425 | 3412 | STUD-y: s 3415-3421, t 3424, u 3425 |
| 141 | smarter | 3465 | 3476 | 3465 | SMART-er: s 3465-3473, m 3474, a 3476 |
| 145 | happier | 3541 | 3553 | 3541 | HAP-pier: h 3542-3552, a 3553 |
| 147 | fewer | 3585 | 3597 | 3585 | FEW-er: f 3585-3596, ew 3597 |
| 149 | around. | 3626 | 3637 | 3626 | a-ROUND: a 3626, r, ou 3637 |
| 158 | silence. | 3812 | 3817 | 3812 | SI-lence: s 3811-3816, ai 3817 |
| 161 | many | 3909 | 3912 | 3909 | MAN-y (check word): m 3909-3911, e 3912 |
| 171 | comments | 4024 | 4027 | 4024 | COM-ments: k 4024-4026, o 4027 |
| 177 | friend | 4120 | 4124 | 4120 | FRIEND: f 4119-4123, r, e 4124 |
| 181 | five. | 4177 | 4189 | 4177 | FIVE: f 4180-4188, ai 4189 |

## Landing check (through build/timeline.py)

| shot | word | S | planned | shown | window | gag | what |
|---|---|---|---|---|---|---|---|
| 1 | habits | 61 | 62 | 62 | 61-64 | G1 | paw nudges the pen 1 (eyes never leave the lens) |
| 1 | that | 88 | 89 | 89 | 88-91 | G1 | nudge 2: the pen tips over and falls out of frame |
| 2 | secretly | 153 | 154 | 154 | 153-156 | G2 | the paw lands on his head |
| 4 | five, | 273 | 274 | 274 | 273-276 | bulb | BULB 1 on (4 f out_cubic, glow settles 8 %) |
| 4 | yourself. | 363 | 364 | 364 | 363-366 | G4 | the cat's eyes slide to him and hold (side-eye) |
| 5 | strange, | 465 | 466 | 466 | 465-468 | G5 | the brushing stops dead (the scrub cycle ends on brushing_a) |
| 5 | strange, | 465 | 476 | 476 | 475-477 |  | eyes slide to the hero, hold |
| 6 | show | 548 | 547 | 546 | 545-549 |  | source tag slides in from the left edge (10 f) |
| 6 | talking | 569 | 568 | 567 | 566-570 |  | the key bubble grows from his mouth (10 f, no bounce) |
| 7 | focus | 674 | 675 | 675 | 674-677 | G6a minor | eyes narrow to a focus squint, the arm sinks 30 px (minor gag: subtle) |
| 8 | faster. | 752 | 753 | 753 | 752-755 | G6 | the hand bursts up holding the keys, face to smug |
| 9 | thinking | 873 | 872 | 872 | 870-874 |  | hero B slides in from the left edge into the mirror place |
| 9 | stereo. | 919 | 920 | 920 | 919-922 | G7 | both point at each other (same frame) |
| 9 | stereo. | 919 | 934 | 934 | 933-935 |  | the cat's head to B, then to A (tennis spectator) |
| 10 | four, | 998 | 999 | 999 | 998-1001 | G8b minor | bulb 2 lights behind the sock (minor gag: soft glow) |
| 11 | mess. | 1099 | 1100 | 1099 | 1099-1102 | G9 | the cat's head and paws rise out of the laundry pile |
| 12 | chair, | 1204 | 1205 | 1204 | 1204-1207 | G10 | the window flares behind the cat: rays 0 -> 1 (12 f) |
| 13 | papers | 1243 | 1256 | 1256 | 1255-1257 | G11 | swipe 1: ONE sheet (after 'papers', 21 f after the cut) |
| 13 | everywhere. | 1273 | 1274 | 1274 | 1273-1276 | G11 | swipe 2: THREE sheets |
| 13 | everywhere. | 1273 | 1296 | 1296 | 1295-1297 | G11 | swipe 3: the WHOLE stack (on 'where', the loudest nucleus 1295) |
| 14 | found | 1377 | 1376 | 1375 | 1374-1378 |  | source tag slides in (10 f) |
| 14 | messy | 1428 | 1429 | 1429 | 1428-1431 | G12b minor | a sock lands on his pad (minor gag: he does not look) |
| 15 | creative | 1535 | 1534 | 1533 | 1532-1536 |  | the stack grows taller (pages added, no size pop) |
| 16 | ideas | 1688 | 1702 | 1702 | 1701-1703 |  | the push into the ear ends dark (20 f in_cubic from 1682) |
| 18 | three, | 1809 | 1810 | 1810 | 1809-1812 | bulb | BULB 3 on |
| 18 | late. | 1877 | 1878 | 1877 | 1877-1880 | G14 | time card 1:07 AM fades/eases in (10 f) |
| 19 | asleep, | 1986 | 1987 | 1987 | 1983-1987 |  | the other windows go dark one by one (4 f apart, 6 f fades), the last on the stress |
| 19 | brain | 2031 | 2032 | 2032 | 2031-2034 | G15b minor | two eyes glint open in his window (minor gag; moved from 'finally' to 'brain') |
| 21 | has | 2164 | 2163 | 2162 | 2161-2165 |  | source tag slides in (10 f) |
| 21 | night | 2191 | 2190 | 2190 | 2188-2192 |  | the owl's wings fold: perched |
| 22 | scores | 2274 | 2273 | 2273 | 2271-2275 |  | the slow mutual nod (owl 2 f behind) |
| 22 | intelligence | 2310 | 2309 | 2309 | 2307-2311 |  | he raises the finished page to the glass |
| 22 | tests. | 2339 | 2340 | 2339 | 2339-2342 | G17 | the owl's head turns 170 deg to the page, body still |
| 23 | two, | 2414 | 2415 | 2415 | 2414-2417 | G18 | BULB 4: on (6 f), off (6 f), on |
| 24 | everything. | 2511 | 2510 | 2510 | 2508-2512 |  | eyes dart left, then right; the hand pulls back |
| 25 | text | 2603 | 2604 | 2604 | 2603-2606 | G19b minor | press: the hand dips, the face swaps to regret (minor gag) |
| 26 | 10 | 2686 | 2687 | 2687 | 2686-2689 | G20 | clones 1-9 appear clockwise, 3 f apart, first on 'TEN' |
| 26 | endings. | 2714 | 2715 | 2715 | 2714-2717 | G20 | clone 10, the skeleton, appears last |
| 27 | exhausting, | 2786 | 2787 | 2787 | 2786-2789 | G20b minor | the phone buzzes 12 f beside him; he does not move (minor gag) |
| 29 | miss. | 2950 | 2949 | 2949 | 2947-2951 |  | the drop catches the light: a small glint grows (12 f) |
| 30 | one, | 3034 | 3035 | 3035 | 3034-3037 | G21b minor | the cat's head tilts the other way: bulb 5 stayed dark (minor gag) |
| 31 | alone. | 3137 | 3138 | 3138 | 3137-3140 | G22 | friend 1 leans in laughing right next to his face |
| 31 | alone. | 3137 | 3140 | 3140 | 3139-3141 |  | his smile strains wider (react) |
| 32 | drain | 3232 | 3233 | 3233 | 3232-3235 | G23 | the hood pulled shut: only the nose shows |
| 33 | charges | 3331 | 3332 | 3331 | 3331-3334 | G24 | bulb 5 starts to charge (linear 36 f: visible from the vowel, full on the hold) |
| 33 | you. | 3356 | 3362 | 3362 | 3361-3363 |  | shared slow blink: the cat shut 6 f after the vowel, the hero 4 f behind |
| 34 | study | 3425 | 3424 | 3423 | 3422-3426 |  | source tag slides in (10 f) |
| 34 | smarter | 3476 | 3477 | 3477 | 3476-3479 | G25a minor | friend 4 waves and starts for the door (minor gag) |
| 35 | happier | 3553 | 3554 | 3554 | 3553-3556 | G25b minor | as friend 2 clears the frame, his smile steps up (minor gag) |
| 36 | fewer | 3597 | 3596 | 3596 | 3594-3598 |  | friends 1 and 3 turn and walk out of the door, waving |
| 36 | around. | 3637 | 3638 | 3638 | 3637-3640 | G25 | alone: smile 4, the cup raised |
| 38 | silence. | 3817 | 3816 | 3816 | 3814-3818 |  | the pencil stops and a small smile comes (quiet) |
| 39 | many | 3912 | 3911 | 3911 | 3909-3913 |  | the ball hand lifts up at the bulbs |
| 40 | comments | 4027 | 4026 | 4026 | 4024-4028 |  | the ball hand gestures down to the comments |
| 41 | friend | 4124 | 4123 | 4123 | 4121-4125 |  | eyes slide left (3 f lead), the head turns to screen left |
| 42 | five. | 4189 | 4190 | 4190 | 4189-4192 | G26 | the cat's eyes slide to the lens, then the slow blink; dead still to the card |
