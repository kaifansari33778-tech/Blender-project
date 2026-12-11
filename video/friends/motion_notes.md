# friends: motion notes for the Choreographer (from the Director)

Director, 2026-12-11, written by `work/director_shotlist_full.py` from `shotlist_full.json`. You write `beats_full.json` (read by `build/timeline.py` through FRIENDS_BEATS; format: video/musashi/beats_spec.md section M; model: video/old_mountain/beats_full.json) and your own motion notes for the Artists. Global frames at 60 fps; voice locked (5247 frames, end card from 5069).

## Rules for this video

- Hard cuts only; no whips, spins, shakes or dissolves (lead, crab and old_mountain lessons). The only edit device is the split in 23.
- LATCH SWAPS ONLY: every pose, hand, face, door and branch change is a swap to a new drawing that holds from its landing frame (shotutil.latched); NO cross-dissolve between poses, ever; entrances (Theo at the shelter 27, BEATS into the car 8, the ducklings 24) are latches: the figure whole in one drawing. Run shotutil.pop_scan AND shotutil.ghost_scan on every sheet.
- Key gags land 0-3 frames BEFORE the stressed vowel (old_mountain lesson); the beats below are set from timing.md's vowel frames: 'go' f244 (vowel 246), 'slipped' f175, 'bill' f562, 'a.m.' f722, 'bro' f2061, 'woke' = the cut at 3531 (vowel 3534), 'Bro' = the cut at 3623, 'party' f3656, 'smiled' f3796, 'Theo' f3881 (vowel 3883). Overrides go in the shot file, never in beats_full.json, when artists work in parallel.
- Comic stretches (1-8, 22-24, 37-41): latched swaps with a small overshoot and a 4-8 f settle. Quiet and sincere stretches (9-21, 25-36, 42-52): eased 12-14 f, NO overshoot, no pop.
- Falling bodies and props travel on paths drawn frame by frame (the mud clump 2, Max's drop 4 and 48, the confetti 39); never a jump to the resting place.
- R_CAM is locked (1, 4, 24, 45; 52 has the one slow push). Every other camera drifts or pushes about 4 % a second, alternating directions. The payoff (51) gets its own push-in to the knot (60 %+ of the width).
- Light changes inside a shot (12, 13, 14, 24, 31) ease 14-30 f in linear light, keeping 45 %+ of the start brightness; nights keep mean >= 30.
- Holds stay alive: breathing 2-3 px over 120-150 f, blinks of 3 f (never on shocked faces), snow, water ripples, leaves; at most 21 % fully still frames per shot.
- Nothing new starts in the last 24 frames before a cut or in the first 15 after it (the generator checks it).

## The beats and frames, shot by shot

Every beat below is already anchored to its word in words.json (index i) and placed at word frame + offset; joke beats land 0-3 f before the stressed vowel (old_mountain lesson). Window per shot: no beat in the first 15 f after the cut or the last 24 f before the next cut (the generator checks it). `set` = the drawing the Artist swaps to on that beat; you own the frames either side (wind-up, overshoot, settle).

### Shot 1  f0-131 (2.20 s)  R_CAM, LOCKED (the one rope-world lens): low over the shallow water a step off the bank, looking up-left at the bank; MAX chest-up big in the lower left foreground; the rope runs up from his hands to the bank edge and away in a diagonal through the line, the willow top left; the bank's cool shadow fills the water across the bottom; frame 0: the heroic tug line, every distraction already planted

- Words: "Seven friends held the rope."
- Camera: locked 1.00 -> 1.00 about [540, 960] (LOCKED (lead: one locked camera for the rope world); life from breath, water ripples, leaves)
- Actors at the cut: max = `hang_brace_34FR_low` (chest-up lower left); line = `tug_heroic`; theo = `hidden_willow`; rope = `taut_f0`; duck = `stand_ankle_down`
- **f82** (i5 'rope.' f81 +1) [swap] the whole line heaves back together on 'rope' (one tug drawing, latched): the heroic pose peaks; Max's grin widens  -> set line=`tug_peak`
- Notes: Locked camera; the heave is one latched swap with a small overshoot (comic stretch); breathing 2-3 px; the shaker swings on its own path.


### Shot 2  f132-222 (1.52 s)  TOE CAM: lens just above the water at the foot of the bank; Max's white trainers braced on the muddy bank face fill the upper middle, the duck ankle-deep in the reeds below them; on 'slipped' the trainers skid off and dangle

- Words: "The moment Max slipped,"
- Camera: push 1.00 -> 1.04 about [560, 760] (slow push toward the trainers)
- Actors at the cut: feet = `braced_on_bank`; duck = `stand_ankle_profile`; rope = `shadow_only`
- **f175** (i9 'slipped,' f173 +2) [swap] the trainers skid off the bank face (2 f latch to the dangling drawing), a mud clump falls on a drawn path and plops beside the duck; the duck's head turns up (10 f eye move)  -> set feet=`dangle`, duck=`look_up`
- Notes: The slip is a latched swap (no in-between legs); the mud clump falls frame by frame; the duck's look-up eased 10 f.


### Shot 3  f223-311 (1.48 s)  LINE FRONT: on the bank top at eye level, a step in front of the line, GYM chest-up big at the front of the rope with SELFIE behind him; the willow's shade over both

- Words: "they let go,"
- Camera: pull 1.04 -> 1.00 about [560, 760] (slow pull back)
- Actors at the cut: gym = `tug_34FL_eye`; selfie = `tug_back`; rope = `taut_f0`
- **f244** (i12 'go,' f245 -1) [swap] GYM lets go (2 f latch to the shake drawing, eyes shut); the fray tuft bursts where his hands were; the rope slides 8 px past SELFIE's hands (eased 8 f)  -> set gym=`shake_shaker`, rope=`frays1`
- Notes: One latched swap with a small overshoot; the tuft appears in the same frame the hands leave; the rope slide eased 8 f.


### Shot 4  f312-438 (2.12 s)  R_CAM, LOCKED (the one rope-world lens): low over the shallow water a step off the bank, looking up-left at the bank; MAX chest-up big in the lower left foreground; the rope runs up from his hands to the bank edge and away in a diagonal through the line, the willow top left; the bank's cool shadow fills the water across the bottom; the ripple of exits behind him, then the rope stops dead

- Words: "one by one."
- Camera: locked 1.00 -> 1.00 about [540, 960] (LOCKED (R_CAM))
- Actors at the cut: max = `hang_brace_34FR_low`; gym = `shake_shaker_far`; selfie = `tug`; suit = `tug`; boba = `tug`; gamer = `tug`; beats = `tug`; theo = `hidden_willow`; rope = `frays1`; duck = `look_up`
- **f327** (i13 'one' f312 +15) [swap] SELFIE (phone up) and SUIT (earbud, walks off) release 2 f apart, a tuft each  -> set selfie=`selfie_turn`, suit=`call_walk`, rope=`frays3`
- **f348** (i14 'by' f339 +9) [swap] BOBA (crouch to his cup) and GAMER (console) release 2 f apart, a tuft each; the rope slides 8 px  -> set boba=`crouch_cup`, gamer=`console`, rope=`frays5`
- **f384** (i14 'by' f339 +45) [swap] BEATS (headphones on, dancing) releases, the sixth tuft; the rope runs, Max drops 20 px (latched drop drawing, 'oh'), and the rope STOPS DEAD in one frame: held at the far end behind the willow  -> set beats=`dance`, rope=`frays6`, max=`drop_oh`
- Notes: Comic stretch: latched swaps with small overshoot, each exit 2 f apart inside its beat; the stop is a 1 f snap (the joke is the snap); hold to the cut.


### Shot 5  f439-508 (1.17 s)  BOOTH EYE: across the candle at seated eye height, Max big in the middle of the booth mid-story, arms wide, three friends overlapping each side, laughing

- Words: "Max was the one who"
- Camera: push 1.00 -> 1.04 about [540, 700] (slow push in)
- Actors at the cut: max = `story_arms_wide_34FL`; six = `booth_laugh`
- no beat: the picture is complete at the cut
- Notes: Max's arms on a small loop (2 drawings on threes), the table's laugh bobs on twos.


### Shot 6  f509-631 (2.05 s)  TABLE HIGH from the waiter's side: the bill folder coming down into the centre of the frame, Max behind it chest-up beaming with his card already up, the six around the table

- Words: "always paid the bill."
- Camera: pull 1.04 -> 1.00 about [540, 820] (slow pull back as the folder comes down)
- Actors at the cut: max = `card_up_beam_34F_high`; six = `booth_laugh_high`; folder = `in_hand_top`
- **f525** (i21 'always' f509 +16) [move] the waiter's ball hand brings the folder down from the top edge (eased 12 f); Max's card is already up from the cut
- **f562** (i24 'bill.' f560 +2) [swap] the folder lands (2 f) and in the same frame all six snap to their dodge drawings, a 1 f stagger left to right (latched)  -> set six=`dodge_all`, folder=`landed`
- Notes: The folder is the only eased move; the six land in one frame with a 1 f stagger and hold still; Max's beam holds.


### Shot 7  f632-698 (1.12 s)  CURB LOW: at the wet curb outside a club door's pink-purple glow; Max's small car glides in and stops with the driver's window down: Max in cloud pyjamas, smiling

- Words: "The one who picked you up at"
- Camera: push 1.00 -> 1.04 about [520, 760] (slow push in on the window)
- Actors at the cut: max = `pyjamas_window_34FL`; car = `arrive`
- **f660** (i28 'picked' f657 +3) [move] the car glides in from the right and stops (eased 12 f, a small settle bounce) with Max framed in the window
- Notes: The car's arrival is the only move; Max holds still in the window, a slow blink.


### Shot 8  f699-785 (1.45 s)  PASSENGER SIDE: inside the car from the open passenger door, Max at the wheel in pyjamas, the dashboard clock glowing 4:00 at the left; on 'a.m.' BEATS flops into the passenger seat in the near foreground, still dancing

- Words: "4 a.m."
- Camera: pull 1.04 -> 1.00 about [560, 760] (slow pull back)
- Actors at the cut: max = `pyjamas_wheel_34FR`; beats = `offscreen`; clock = `4:00`
- **f722** (i33 'a.m.' f720 +2) [swap] BEATS flops into the passenger seat (latched entrance: whole in one drawing, a 4 f settle), takes the mug without opening her eyes  -> set beats=`flop_seat`
- Notes: Comic: BEATS's entrance is a latch (no slide), small settle; Max holds out, then lets go of the mug.


### Shot 9  f786-913 (2.13 s)  CAKE SIDE: in the bistro's birthday corner at eye level; on 'birthday' Max carries a lit cake in from the right to SELFIE; Theo small at the back with the plates and the cake knife

- Words: "The one who came to every birthday,"
- Camera: push 1.00 -> 1.04 about [620, 760] (slow push in)
- Actors at the cut: selfie = `cheeks_gasp`; theo = `plates_back_small`; max = `offscreen_right`
- **f860** (i40 'birthday,' f857 +3) [move] Max enters from the right edge with the lit cake (eased 12 f, latched walk drawing), the candle glow rises on the faces
- Notes: Warm, eased (12 f), no overshoot; the candles flicker.


### Shot 10  f914-981 (1.13 s)  STAIRS LOW: at the bottom of a narrow stairwell looking up; Max under the heavy end of a sofa, BOBA ahead carrying one pot plant; at the top edge Theo's green sleeve and ball hand on the other end of the sofa

- Words: "every move,"
- Camera: pull 1.04 -> 1.00 about [540, 760] (slow pull back)
- Actors at the cut: max = `sofa_strain_34F_low`; boba = `plant_carry_rear`; theo = `sleeve_only`
- **f932** (i42 'move,' f929 +3) [swap] Max heaves the sofa up one step (latched strain drawing, a 4 f settle); the green sleeve's hand shifts its grip at the top edge  -> set max=`heave_step`
- Notes: Warm, eased; the heave is one latched swap.


### Shot 11  f982-1079 (1.63 s)  KITCHEN 1 A.M. HIGH: looking down at Max and GAMER sitting on the kitchen floor against the open fridge's light, ice cream and two spoons; a green-sleeved ball hand slides a tissue box in from the left edge

- Words: "every heartbreak."
- Camera: push 1.00 -> 1.04 about [540, 780] (slow push in)
- Actors at the cut: max = `floor_spoon_34FR_high`; gamer = `floor_cry`; theo = `hand_edge_tissues`
- **f1010** (i44 'heartbreak.' f994 +16) [move] the green-sleeved ball hand slides the tissue box in from the left edge on the floor (eased 12 f, a latched hand drawing)
- Notes: Quiet and warm; one eased hand move; GAMER's shoulders on a slow sob loop.


### Shot 12  f1080-1175 (1.60 s)  WINDOW SNOW: Max in profile at a tall office window at dusk, snow starting outside; the warm room cools as the snow thickens

- Words: "Then, one winter,"
- Camera: push 1.00 -> 1.04 about [520, 700] (slow push in)
- Actors at the cut: max = `window_profile`
- **f1126** (i47 'winter,' f1124 +2) [light] the light outside goes from late warm to blue-grey (eased 20 f in linear light, never under 45 %), the snow thickens
- Notes: Quiet: only the light and the snow change; breath and blink.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 13  f1176-1282 (1.78 s)  DOOR OUT LOW: outside the office's glass door at street level in snow, Max walking out toward the lens carrying a box of desk things; the door swings shut behind him

- Words: "Max lost his job."
- Camera: pull 1.04 -> 1.00 about [540, 760] (slow pull back as he walks)
- Actors at the cut: max = `box_walk_34FL_low`; door = `open`
- **f1227** (i51 'job.' f1225 +2) [swap] the glass door swings shut behind him (3 latched door drawings) and the lobby's warm light goes out (eased 12 f)  -> set door=`shut`
- Notes: Quiet: a slow walk bob on threes; the door drawings latched.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 14  f1283-1370 (1.47 s)  BOX SIT HIGH: in Max's studio, looking down at him sitting on a taped box among others; the window light goes from day to night across the room in a fixed frame

- Words: "A month later, he lost his"
- Camera: push 1.00 -> 1.04 about [540, 800] (slow push in)
- Actors at the cut: max = `box_sit_photo_high`
- **f1347** (i56 'lost' f1345 +2) [move] he lays the framed photo face down into the open box (eased 12 f); the light patch reaches night blue
- Notes: Quiet: the light change is eased in linear light, never under 45 % of the start; one slow arm move.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 15  f1371-1438 (1.13 s)  STEPS OUT LOW: on the front steps of his building in snow, Max with the duffel over his shoulder, hood up; the front door behind him clicks shut

- Words: "apartment."
- Camera: pull 1.04 -> 1.00 about [540, 720] (slow pull back)
- Actors at the cut: max = `steps_duffel_34FL_low`; door = `ajar`
- **f1388** (i58 'apartment.' f1371 +17) [swap] the door clicks shut behind him (latched door drawings), the warm hall light gone  -> set door=`shut`
- Notes: Quiet: breath clouds on a loop, the door latched.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 16  f1439-1501 (1.05 s)  SHELTER HIGH: looking down through falling snow at Max alone on the bus-shelter bench at night, the duffel beside him, the phone's glow on his face

- Words: "He sent one message"
- Camera: push 1.00 -> 1.04 about [530, 800] (slow push down toward him)
- Actors at the cut: max = `bench_phone_34FL_high`
- no beat: the picture is complete at the cut
- Notes: Quiet: snow drift, breath, a blink.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 17  f1502-1591 (1.50 s)  PHONE OTS: over Max's right shoulder (cheek, ear and hood edge in the near left), the phone in his ball hand big at the right, its blank glow; he taps once

- Words: "to the group chat:"
- Camera: pull 1.04 -> 1.00 about [620, 800] (slow pull back)
- Actors at the cut: max = `ots_phone_rear_right`; phone = `glow`
- **f1526** (i65 'group' f1524 +2) [move] his ball hand taps the screen once (small move, 6 f), the glow pulses
- Notes: Quiet: one tap; snow drift.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 18  f1592-1716 (2.08 s)  FACE GLOW: Max's face close, three-quarter, lit only by the phone from below, eyes down; ONE plain bubble 'I'm not okay' eases up beside the phone on the dark; the camera does not move

- Words: "I'm not okay."
- Camera: locked 1.00 -> 1.00 about [540, 960] (LOCKED: no zoom (lead))
- Actors at the cut: max = `face_glow_34FL`; bubble = `hidden`
- **f1607** (i67 'I'm' f1592 +15) [move] ONE plain bubble eases up from the phone and rests (12 f, no pop, no bounce)
- Notes: Quiet: one eased bubble; a slow blink at 1650; everything else still. Hold through the 1.1 s beat.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 19  f1717-1780 (1.07 s)  SUIT DESK: SUIT at his desk late, mid-call on his earbud; his watch lights with a small blank glance icon, his eyes flick down to it and back to the call

- Words: "Two people read it"
- Camera: push 1.00 -> 1.04 about [560, 720] (slow push in)
- Actors at the cut: suit = `desk_call_34FR`
- **f1752** (i72 'read' f1752 +0) [move] the watch lights, the small blank glance icon floats up (eased 10 f); his eyes flick down and back (latched eye drawings)
- Notes: Quiet: one eye flick; the call mouth on a talk loop.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 20  f1781-1854 (1.23 s)  GAMER ROOM HIGH: GAMER cross-legged in her violet-lit room with the console; her phone lights on the floor beside her, she glances and turns it face down

- Words: "and said nothing."
- Camera: pull 1.04 -> 1.00 about [560, 760] (slow pull back)
- Actors at the cut: gamer = `floor_console_34FL_high`; phone = `glow_floor`
- **f1801** (i76 'nothing.' f1799 +2) [swap] she turns the phone face down with one ball hand (latched hand drawing) and looks back at the console  -> set phone=`face_down`
- Notes: Quiet: one latched hand swap.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 21  f1855-1945 (1.52 s)  MIRROR OTS: over SELFIE's shoulder (cheek, ear, the bucket hat's brim) into her big mirror, her face in the mirror; one tap, a small heart floats up, she turns back to her reflection

- Words: "One sent a heart."
- Camera: push 1.00 -> 1.04 about [560, 720] (slow push in)
- Actors at the cut: selfie = `mirror_pose_rear`; phone = `in_hand`
- **f1899** (i80 'heart.' f1895 +4) [move] one tap; the small heart icon floats up from the phone (eased 10 f) and fades; she turns back to the mirror (latched head drawing)
- Notes: Quiet: one tap, one eased icon, one latched head turn.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 22  f1946-2008 (1.05 s)  GYM CURL LOW: GYM mid-bicep-curl on a bench, eyes on his own arm in the gym mirror, typing one-handed on the phone in his other ball hand without looking

- Words: "The rest wrote,"
- Camera: pull 1.04 -> 1.00 about [540, 720] (slow pull back)
- Actors at the cut: gym = `curl_phone_34FR_low`
- **f1970** (i83 'wrote,' f1967 +3) [move] the curl reaches the top; the phone ball hand jabs once without a look (small move)
- Notes: A curl loop on threes; one small jab.


### Shot 23  f2009-2132 (2.07 s)  SPLIT3: the video's one edit device: three stacked panels with 14 px ink gutters: top GYM at the gym, middle BEATS on a dance floor, bottom BOBA in a café; each holds the phone low in one ball hand, eyes on their own thing; on 'bro' all three jab send in the SAME frame with the SAME mirrored drawing

- Words: "let's catch up soon, bro."
- Camera: locked 1.00 -> 1.00 about [540, 960] (LOCKED panels (a split is a deadpan device))
- Actors at the cut: gym = `panel_curl`; beats = `panel_dance`; boba = `panel_cafe`
- **f2061** (i88 'bro.' f2060 +1) [swap] all three jab send in the SAME frame with one mirrored drawing; three identical blank bubbles rise (eased 8 f); then all three pocket the phones in the next 8 f, no glance  -> set gym=`jab`, beats=`jab`, boba=`jab`
- Notes: Comic: the jab is ONE drawing, the same frame in all three panels; the pocketing 8 f later, also synced; nothing starts in the last 24 f.


### Shot 24  f2133-2278 (2.43 s)  R_CAM, LOCKED (the one rope-world lens): low over the shallow water a step off the bank, looking up-left at the bank; MAX chest-up big in the lower left foreground; the rope runs up from his hands to the bank edge and away in a diagonal through the line, the willow top left; the bank's cool shadow fills the water across the bottom; a time-lapse in the locked frame: cobwebs, snow, ducklings

- Words: "Soon never came."
- Camera: locked 1.00 -> 1.00 about [540, 960] (LOCKED (R_CAM))
- Actors at the cut: max = `hang_calm_34FR_low`; rope = `frays6`; theo = `hidden_willow`; duck = `look_up`; ducklings = `offscreen_reeds`
- **f2171** (i90 'never' f2170 +1) [swap] the time-lapse starts: light swings once (eased 30 f in linear light), cobwebs spin between the tufts in 3 latched stages over 18 f, a spider settles on GYM's tuft, snow begins  -> set rope=`cobwebs`
- **f2191** (i91 'came.' f2190 +1) [swap] three ducklings paddle in from the reeds behind the duck (latched entrance) and all look up at Max  -> set ducklings=`look_up`
- Notes: Time-lapse in a locked frame: light eased in linear light; cobweb stages latched; Max only breathes and blinks.


### Shot 25  f2279-2429 (2.52 s)  FAR END LOW: at the far end of the rope under the willow, low from the bank's lip; Theo braced, feet dug in, the rope over his shoulder, a willow branch across his face; on 'Theo' the branch swings aside; on 'quiet' he turns his face into the light

- Words: "Except for Theo, the quiet one,"
- Camera: push 1.00 -> 1.05 about [520, 700] (slow push in toward his face)
- Actors at the cut: theo = `brace_rope_34FL_low` (snow on the beanie); branch = `over_face`; rope = `frays6`
- **f2315** (i94 'Theo,' f2309 +6) [swap] the willow branch swings aside (3 latched drawings over 12 f) and the gold light finds his face  -> set branch=`aside`
- **f2371** (i96 'quiet' f2367 +4) [move] he turns his face a little into the light (eased 12 f, no overshoot)
- Notes: Sincere: branch drawings latched (never a dissolve), the head turn eased 12 f, no overshoot.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 26  f2430-2572 (2.38 s)  FAR OTS HIGH: over Theo's shoulder (cheek, ear, beanie), high, looking down the whole length of the rope along the empty bank: six fray tufts with cobwebs, six empty pairs of footprints, Max small at the far edge

- Words: "the one they always forgot to invite."
- Camera: pull 1.04 -> 1.00 about [600, 640] (slow pull back along the rope)
- Actors at the cut: theo = `ots_rear_left_high`; max = `far_head_hands`; rope = `frays6`
- **f2480** (i102 'forgot' f2477 +3) [move] snow slides off the rope near his hands; he resets his grip once (small latched hand move), steady
- Notes: Sincere: one small grip reset, eased.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 27  f2573-2669 (1.62 s)  SHELTER SIDE: at bench height from the side of the shelter, Max alone on the bench at the left; on 'night' Theo is there at the right edge in the snow with two grocery bags

- Words: "He showed up that same night"
- Camera: push 1.00 -> 1.04 about [560, 720] (slow push in)
- Actors at the cut: max = `bench_alone_34FR`; theo = `offscreen`
- **f2640** (i110 'night' f2640 +0) [swap] THEO is there at the right edge (latched entrance: whole in one drawing); Max's head lifts toward him (latched head drawing)  -> set theo=`arrive_bags`, max=`look_up`
- Notes: Quiet: the entrance and the head lift are latches; snow drift.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 28  f2670-2732 (1.05 s)  BENCH TWO LOW: low in front of the bench, Theo sitting down beside Max (near, right), the grocery bags between them, Max (far, left) looking at him

- Words: "with groceries and a"
- Camera: pull 1.04 -> 1.00 about [520, 720] (slow pull back)
- Actors at the cut: theo = `sit_bags_34FL_low`; max = `sit_look_34FR`
- no beat: the picture is complete at the cut
- Notes: Quiet: the sit is a new drawing at the cut; small breath.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 29  f2733-2815 (1.38 s)  KEY LOW CLOSE: low and close on their ball hands between them, Theo's hand setting the spare key on its tan-and-green rope-cord loop into Max's open hand; Max's face above, looking at it

- Words: "spare key."
- Camera: push 1.00 -> 1.05 about [540, 900] (slow push in on the key)
- Actors at the cut: max = `look_down_key_34F`; theo = `hand_key`; key = `loop`
- **f2760** (i116 'key.' f2756 +4) [move] Theo's hand sets the key into Max's palm and withdraws (eased 12 f); Max's fingers-less ball hand closes round it (latched)
- Notes: Quiet: one eased hand move and a latched close.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 30  f2816-2881 (1.10 s)  COUCH LAMP: in Theo's flat at night, Max asleep under a blanket on the worn green couch in the near foreground, Theo behind him at the lamp, the lamp the only warm light

- Words: "Max slept on his couch"
- Camera: push 1.00 -> 1.04 about [560, 760] (slow push in)
- Actors at the cut: max = `asleep_couch_side`; theo = `lamp_stand_34FL`
- no beat: the picture is complete at the cut
- Notes: Quiet: Max's slow sleep breath; Theo still.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 31  f2882-2979 (1.63 s)  COUCH HIGH: high over the couch and the coffee table, the wall calendar at the top; on 'three' its pages flip three times as the window goes day-night three times; the job printouts stack up; Max at the table writing

- Words: "for three months."
- Camera: pull 1.04 -> 1.00 about [540, 760] (slow pull back)
- Actors at the cut: max = `table_write_34F_high`; calendar = `page1`; stack = `short`
- **f2907** (i123 'three' f2899 +8) [swap] three latched calendar flips 6 f apart with the day-night cycle, the printout stack and the plant growing in three steps  -> set calendar=`flip3`, stack=`tall`
- Notes: Quiet: flips latched; light eased in linear light; Max writes on a small loop.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 32  f2980-3100 (2.02 s)  DRIVER SWAP: the car interior framing of 8 with the seats swapped, in pale winter daylight: Theo at the wheel, Max in the passenger seat in a borrowed tie with a folder

- Words: "Theo drove him to every interview,"
- Camera: push 1.00 -> 1.04 about [560, 700] (slow push in)
- Actors at the cut: theo = `drive_34FR`; max = `passenger_tie_34FL`
- **f3063** (i130 'interview,' f3060 +3) [move] Max straightens his borrowed tie (small move, eased 10 f) as an office building slides past
- Notes: Quiet: a small tie straighten; buildings slide past the windows.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 33  f3101-3203 (1.72 s)  THEO PROFILE: close on Theo at the wheel in profile, eyes on the road; Max's ball hand and wallet enter from the near right, held out toward him

- Words: "and not once did he say,"
- Camera: pull 1.04 -> 1.00 about [540, 700] (slow pull back)
- Actors at the cut: theo = `drive_profile_L`; max = `hand_wallet_offscreen`
- **f3125** (i133 'once' f3122 +3) [move] Max's ball hand with the open wallet comes in from the near right (latched hand drawing, eased 10 f)
- Notes: Quiet: one hand entrance; Theo only blinks.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 34  f3204-3285 (1.37 s)  WALLET CLOSE HIGH: high in the car between the seats, Theo's ball hand pushing the wallet gently back into Max's hands and passing him a paper coffee cup; Max's face above, Theo's small smile at the edge

- Words: "you owe me."
- Camera: push 1.00 -> 1.04 about [540, 800] (slow push in)
- Actors at the cut: max = `wallet_lap_34FL_high`; theo = `edge_smile`
- **f3222** (i138 'owe' f3216 +6) [swap] Theo's ball hand pushes the wallet back and sets the coffee into Max's hands (latched hand drawings, eased)  -> set theo=`coffee_give`, max=`coffee_hold`
- Notes: Quiet: latched hand swaps, eased; hold the small smile.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 35  f3286-3374 (1.48 s)  STEPS LOW: low on the sunny front steps of Max's new building; Max climbs toward the lens in summer gold, upright, the clean coral jacket, lanyard

- Words: "A year later, Max was"
- Camera: pull 1.04 -> 1.00 about [540, 720] (slow pull back as he climbs)
- Actors at the cut: max = `steps_up_34FR_low`
- no beat: the picture is complete at the cut
- Notes: Plain: a slow climb bob on threes.


### Shot 36  f3375-3450 (1.27 s)  DOOR KEY: at the door, close and level, Max's ball hand turning his key in his own lock; the rope-loop key swinging on the ring beside it; his face above, smiling

- Words: "back on his feet, and"
- Camera: push 1.00 -> 1.05 about [540, 860] (slow push in on the key ring)
- Actors at the cut: max = `door_key_34FL`; key = `ring_swing`; door = `shut`
- **f3407** (i148 'feet,' f3404 +3) [swap] the key turns and the door swings open (latched door drawings), warm light across his face  -> set door=`open`
- Notes: Plain: the key's swing on a small pendulum loop; the door drawings latched.


### Shot 37  f3451-3530 (1.33 s)  COUNTER LOW: at counter level, the phone lying face down in the near foreground with a cobweb strung from it to the fruit bowl and a film of dust; Max behind at the window making coffee

- Words: "suddenly, the group chat"
- Camera: push 1.00 -> 1.04 about [500, 900] (slow push toward the phone)
- Actors at the cut: phone = `face_down_dust_cobweb`; max = `coffee_hum_34FR`
- no beat: the picture is complete at the cut
- Notes: Comic stretch: still phone, the spider on a tiny loop; Max's hum bob.


### Shot 38  f3531-3622 (1.53 s)  KITCHEN WIDE: the bright kitchen, Max chest-up big in the foreground right with his mug, the phone on the counter at the left hopping as it buzzes, the big window behind him EMPTY

- Words: "woke up."
- Camera: locked 1.00 -> 1.00 about [540, 960] (LOCKED for the flip with 39)
- Actors at the cut: max = `mug_34FL`; phone = `hop_cycle_on2`
- **f3550** (i155 'up.' f3548 +2) [swap] the phone tears through the cobweb, the spider drops out on its thread; Max's head turns to it (latched)  -> set phone=`web_torn`, max=`turn_look`
- Notes: Comic: the hop cycle on twos from the cut (it lands 3 f before 'woke''s vowel); the tear and the head turn latched.


### Shot 39  f3623-3763 (2.35 s)  KITCHEN WIDE again: the same locked lens; on the cut, all SIX friends have popped up from below the window sill in one frame, crammed shoulder to shoulder in party hats, grinning; the blowers unroll on 'party'

- Words: "Bro, party Saturday?"
- Camera: push 1.00 -> 1.03 about [540, 640] (a slow push in toward the window)
- Actors at the cut: max = `mug_turned_34FL`; six = `window_hats_grin`; selfie = `window_popper_ready`
- **f3656** (i157 'party' f3655 +1) [swap] six blowers unroll toward Max in sync (8 f, latched drawings)  -> set six=`blowers_out`
- **f3674** (i158 'Saturday?' f3672 +2) [swap] SELFIE fires a confetti popper; confetti falls on drawn paths  -> set selfie=`popper`
- Notes: Comic: the six are whole from the cut (no in-between); blowers and popper are latched swaps with a small overshoot; confetti on paths.


### Shot 40  f3764-3852 (1.48 s)  SMILE CLOSE LOW: close on Max's face from a little below, the window party soft behind; on 'smiled' a small closed warm smile and a little friendly lift of the mug

- Words: "Max just smiled,"
- Camera: pull 1.04 -> 1.00 about [560, 760] (slow pull back)
- Actors at the cut: max = `close_polite_34FR_low`; six = `window_soft`
- **f3796** (i161 'smiled,' f3794 +2) [swap] the small closed warm smile lands (latched face drawing, cheek marks lift, lids soften); the mug lifts a little toward the window (eased 10 f)  -> set max=`warm_smile`
- Notes: The smile over 10-14 f of latched drawings (no blend), then hold.


### Shot 41  f3853-3961 (1.82 s)  TURN WALK: Max walking toward the lens into the warm room with the phone to his ear, his back to the window; behind him, soft, the six blowers droop one by one

- Words: "and called Theo."
- Camera: push 1.00 -> 1.05 about [540, 700] (slow push in as he walks toward us)
- Actors at the cut: max = `phone_walk_34FL`; six = `window_blowers_out_soft`
- **f3881** (i164 'Theo.' f3877 +4) [swap] six blowers droop in a 4 f ripple left to right; one hat slides over BOBA's glasses (latched drawings)  -> set six=`blowers_droop`
- Notes: Max's walk bob on threes; the droop ripple latched; the gag ends before the lesson's breath.


### Shot 42  f3962-4097 (2.27 s)  CAKE REVERSE LOW: the birthday corner from the other side of the table, low across the cake; Max and the six round it laughing; on 'fun' the candles go out and everyone cheers

- Words: "Your good days show you who's fun."
- Camera: push 1.00 -> 1.04 about [540, 760] (slow push in)
- Actors at the cut: max = `blow_candles_34F_low`; six = `cake_laugh`
- **f4054** (i171 'fun.' f4050 +4) [swap] the candles go out in a puff, the table cheers (latched drawings, eased, no overshoot)  -> set six=`cheer`
- Notes: Sincere: eased, no overshoot.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 43  f4098-4151 (0.90 s)  SHELTER HIGH again (the lens of 16): Max alone on the bench in the snow at night, the phone glow on his face

- Words: "Your bad days"
- Camera: push 1.00 -> 1.03 about [530, 800] (slow push down)
- Actors at the cut: max = `bench_phone_34FL_high`
- no beat: the picture is complete at the cut
- Overlay `tag_rozer` (source_tag 'Rözer et al., 2020'): in at f4098, slide from the left edge 10 f, eased
- Notes: Sincere: snow drift; the tag slides in 10 f from the left edge, screen-fixed.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 44  f4152-4250 (1.65 s)  BENCH OTS: the bench from Theo's side, the reverse of 28: over Theo's shoulder (cheek, ear, beanie) to Max beside him, the grocery bags between; on 'real' Theo hands him an orange

- Words: "show you who's real."
- Camera: pull 1.04 -> 1.00 about [540, 760] (slow pull back)
- Actors at the cut: theo = `ots_rear_right_bench`; max = `sit_look_34FL`
- **f4195** (i178 'real.' f4192 +3) [move] Theo's ball hand passes Max an orange (latched hand drawings, eased 10 f); Max takes it
- Overlay `tag_rozer` (source_tag 'Rözer et al., 2020'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Sincere: one hand pass, eased, no overshoot.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 45  f4251-4346 (1.60 s)  R_CAM, LOCKED (the one rope-world lens): low over the shallow water a step off the bank, looking up-left at the bank; MAX chest-up big in the lower left foreground; the rope runs up from his hands to the bank edge and away in a diagonal through the line, the willow top left; the bank's cool shadow fills the water across the bottom; but Max is STANDING on the grass on top of the bank, dry and safe, and the six hold the rope lying slack beside him, smiling as if for a photo

- Words: "Some people only hold the rope"
- Camera: locked 1.00 -> 1.00 about [540, 960] (LOCKED (R_CAM))
- Actors at the cut: max = `stand_bank_34FR_low`; six = `slack_photo_row`; rope = `slack`
- **f4303** (i182 'hold' f4301 +2) [move] the six lift the slack rope a little together (eased 12 f), smiling for a photo
- Notes: Sincere: one eased lift; breath only.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 46  f4347-4448 (1.70 s)  BANK HIGH: high over the bank looking down the slack rope in its S-curves across the grass, the six holding it with photo smiles near, Max standing dry at the far end by the edge

- Words: "when you're already safe."
- Camera: pull 1.04 -> 1.00 about [540, 860] (slow pull up)
- Actors at the cut: six = `slack_high_row`; max = `far_stand_shade`; rope = `slack`
- **f4392** (i188 'safe.' f4390 +2) [move] Max lifts his ball hand to shade his eyes (eased 10 f); the six hold their smiles
- Notes: Sincere: one eased hand; breath.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 47  f4449-4528 (1.33 s)  FAR END LOW again (the lens of 25, no snow): Theo braced at the far end, the rope over his shoulder; on 'holds' he sets his heels and leans back as the rope comes taut

- Words: "Find the one who holds it"
- Camera: push 1.00 -> 1.04 about [520, 700] (slow push in)
- Actors at the cut: theo = `brace_rope_34FL_low` (no snow; sweater, no jacket); rope = `taut`
- **f4502** (i193 'holds' f4499 +3) [swap] the rope comes taut over his shoulder; he sets his heels and leans back (latched brace drawing, eased, no snap)  -> set theo=`brace_deep`
- Notes: Sincere: one latched brace drawing, no overshoot.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 48  f4529-4615 (1.45 s)  LOW WATER: the reverse of the toe cam: low from the shallow water looking up at Max at the bank face; his feet slip, he drops a hand's width and the rope catches him, trainers 3 cm above the water; the duck looks up

- Words: "while you're falling."
- Camera: pull 1.04 -> 1.00 about [540, 760] (slow pull back)
- Actors at the cut: max = `hang_34FL_from_water`; duck = `stand_ankle_profile`; rope = `taut`
- **f4558** (i197 'falling.' f4551 +7) [swap] the drop: one rigid drawing travels 40 px down a drawn path in 6 f, the rope snaps taut, he stops; the duck looks up (latched)  -> set max=`caught`, duck=`look_up`
- Notes: Sincere: the drop is one rigid drawing on a path (no tweened limbs), a 4 f settle; the duck's look eased 10 f.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 49  f4616-4726 (1.85 s)  ROPE HIGH: a high wide down the whole bank: the long rope running from Theo at the near bottom past the six fat fray tufts and six pairs of empty footprints in the grass to Max at the bank edge far up

- Words: "You don't need 10 friends."
- Camera: pull 1.04 -> 1.00 about [540, 900] (slow crane up)
- Actors at the cut: theo = `brace_high_near`; max = `far_hang`; rope = `frays6`
- no beat: the picture is complete at the cut
- Overlay `tag_dunbar` (source_tag 'Dunbar, 2018'): in at f4616, slide from the left edge 10 f, eased
- Notes: Sincere: a slow crane; the tag slides in 10 f, screen-fixed.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 50  f4727-4787 (1.02 s)  THEO LOW: low and close under Theo, chest-up, the rope over his shoulder against the gold sky; on 'one' he plants his boots and leans back

- Words: "You need one who"
- Camera: push 1.00 -> 1.04 about [540, 700] (slow push in)
- Actors at the cut: theo = `low_rope_34FR`; rope = `taut`
- **f4747** (i205 'one' f4744 +3) [swap] he plants his boots and leans back (latched brace drawing)  -> set theo=`plant_lean`
- Notes: Sincere: one latched brace.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 51  f4788-4897 (1.83 s)  KNOT CLOSE: the payoff push-in onto Theo's waist: the end of the rope tied round him in a big knot, the carabiner with his own key on the same rope-cord loop beside it; his face above in the top band; on 'let' he hauls once and the knot cinches

- Words: "won't let go."
- Camera: push 1.00 -> 1.10 about [540, 880] (the payoff push-in onto the knot (about 6 % a second))
- Actors at the cut: theo = `knot_waist_34FL`; knot = `tied`; key = `carabiner_swing`
- **f4808** (i208 'let' f4808 +0) [swap] his ball hands haul once on the rope; the knot cinches tight (latched drawings, no overshoot)  -> set knot=`cinched`
- **f4840** (i209 'go.' f4822 +18) [move] the key on its cord swings into the light beside the knot and settles (eased 14 f); a small closed smile above
- Notes: Sincere: the push-in is continuous; the haul is one latched swap; the key's swing eased 14 f.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 52  f4898-5068 (2.85 s)  R_CAM, LOCKED (the one rope-world lens): low over the shallow water a step off the bank, looking up-left at the bank; MAX chest-up big in the lower left foreground; the rope runs up from his hands to the bank edge and away in a diagonal through the line, the willow top left; the bank's cool shadow fills the water across the bottom; the last frame answers frame 0: Max standing dry on the bank in the same screen spot, holding the rope's end out to the lens; Theo beside him with the knot

- Words: "Who held the rope for you? Tell me in the comments."
- Camera: push 1.00 -> 1.03 about [520, 760] (the one move in R_CAM: a slow push toward the offered rope, held under the card)
- Actors at the cut: max = `offer_rope_34F_low`; theo = `stand_knot_34FR`; rope = `end_in_hand`
- **f4927** (i213 'rope' f4925 +2) [move] Max lifts the rope's end toward the lens (eased 12 f, no overshoot)
- **f5020** (i220 'comments.' f5016 +4) [move] Theo's ball hand rests on Max's shoulder (eased 12 f); both hold
- Notes: Sincere: two eased moves; hold to the card (5069).
- Quiet: yes (no bounce, no pop, no gag)

### End card  f5069-5246

Card whole on its first frame (5069); nothing but the ring glint loop. No caption from 5069 (the CTA phrases hidden).

## Counts

- Cuts 52, beats 52, timed changes 104 (1.19 a second, at most 3 in one second).

<!-- CHOREOGRAPHER SECTION (written by work/choreo/make_beats_full.py; everything below is regenerated) -->

# Choreographer: how everything moves (for Artists A, B, C), 2026-12-11

From `work/choreo/make_beats_full.py` (+ `check_full.py`), which writes `beats_full.json` (read by `build/timeline.py` through `FRIENDS_BEATS` or the default next to shotlist_full.json), `work/choreo/selfcheck_full.json` and `work/choreo/swaps_full.txt`. 5247 frames, end card from 5069. Global frames at 60 fps. The Director's notes above stay as the brief; where this section differs, this section is what `beats_full.json` does.

## How to read the beats (every shot)

- **drawing / drawing_b / blend: HARD LATCHES.** blend is 0 on the frame before a change and 1 (or 1.04-1.06) on the landing frame: drawing B is on screen from that frame and on every frame after it. blend is NEVER between 0 and 1 (checked on every frame: no dissolve, no ghost). blend above 1 is the settle: draw B, with its parameters a few % past rest (or 1-3 px further along the move), easing back to 1 over 4-8 f. Never above 1 in a quiet shot (12-21, 25-34, 42-52) or in 9-11, 35-36. Use `shotutil.latched`.
- **Layer channels** (`arm.lift`, `hand.in`, `hand.reach`, `icon.rise`, `heart.rise`, `mud.fall`, `thumb.tap`, `tie.fix`, ...) are 0-1 (eased in the beats): move or turn that LAYER of the drawing (forearm + hand + prop as one piece) along its drawn path or about its joint. Never an in-between limb, never a cross-fade.
- **`marks`** in each shot of beats_full.json lists its exact landing frames (frame, actor, target or channel, word, S = the hand-read stressed vowel, editor_vowel). Code against those numbers; overrides go in your shot file, never in beats_full.json.
- **Gags land 1 f before the earlier of the two vowel readings** (0-3 f before both): see the gag table at the end.
- **Per-frame paths** (`mud.fall`, `spider.drop`, `confetti`, the rope `dx` run in 4, Max's `dy` in 4 and 48, the phone `hop` in 38, the key `swing` in 51) are keyed on every frame; the value already holds the gravity or the pendulum.
- **dx, dy** are screen px (breath 2-3 px on 120-150 f). No size keys on any actor. `blink` True = shut (3 f), never on shocked, eyes-shut, asleep or crying faces. `mouth` (open / mid / shut) only for 5 (Max telling the story), 19 (SUIT on his call), 37 (Max humming), 41 (Max on the phone from 3906).
- **Light** (`st['light']`): every ramp ARRIVES and then HOLDS (no ramp falls back); fit in linear light, 45 %+ of the start.
- **Camera** through `scenelib.camera(c, st)`: every shot drifts so the picture moves >= 0.5 px a frame (scale never under 1.0). R_CAM (1, 4, 24, 45, 52) opens at 1.0 every visit (frame 0's lens) and drifts in. 18 has NO zoom and NO push: a constant 1.05 with a slow `pan_y` tilt. 39 opens exactly where 38 ends (the same lens; the six are there on the cut). 51 is the payoff push 1.0 -> 1.12. **No shake anywhere.**

## Batch A - Artist A: shots 1-4, 24-26, 45-52

### Shot 1   frames 0-131   "Seven friends held the rope."   camera push 1.0 -> 1.11669 about [540, 960] (5.34 %/s)

| actor | drawing | what |
|---|---|---|
| line | `tug_heroic` | the six + the willow figure leaning back on the rope, jaws set; `shaker.swing` -1..1 = GYM's shaker on its strap |
| line | `tug_peak` | the heave: the whole line further back, chins up (comic peak) |
| max | `hang_brace_34FR_low` | chest-up lower left, hands on the rope, trusting grin |
| max | `hang_grin_34FR_low` **ADD** | ADD: the same, the grin wider, cheek marks lifted |
| theo | `hidden_willow` | half behind the willow, branch over the face |
| rope | `taut_f0` | taut, no tufts |
| duck | `stand_ankle_down` | ankle-deep, head down; `dabble` -1..1 = a slow head dip |

| frame | who | what |
|---|---|---|
| 81 | line + max | 'ROPE' (S 84, Editor 82): wind-up 74-80 (dy +4 px out_cubic), tug_peak latched on 81 (blend 1.06 -> 1 by 89); Max's grin 84. Hold 43 f |

**Swap frames (B first on screen):** 81 line: tug_heroic -> tug_peak [blend 1.06 -> 1 by 89]; 84 max: hang_brace_34FR_low -> hang_grin_34FR_low (reaction)

**Reads:** line tug_heroic -> tug_peak (latched, blend >1 = settle), dy, shaker.swing; max hang_brace_34FR_low -> ADD hang_grin_34FR_low, dy, blink; duck dabble; theo, rope static; bg water ripple, willow sway

### Shot 2   frames 132-222   "The moment Max slipped,"   camera push 1.0 -> 1.07758 about [560, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| feet | `braced_on_bank` | the trainers braced on the muddy bank face; `mud.fall` 0-1 = the clump's drawn path (t^2), `mud.on` 0/1 |
| feet | `dangle` | skidded off, dangling; the clump has left the bank face |
| duck | `stand_ankle_profile` | ankle-deep in the reeds, profile |
| duck | `look_up` | head turned up at the trainers (latched; pupils already up) |
| rope | `shadow_only` | only the rope's shadow on the bank face |

| frame | who | what |
|---|---|---|
| 185 | feet + mud + duck | 'SLIPPED' (S 186): dangle latched on 185 (1.06 -> 1 by 193); `mud.on` 1 and `mud.fall` = t^2 185-199 (place the clump on its drawn path from the bank face to the water); `mud.plop` 1 on 199 (the splash ring), 1 -> 2 out_cubic 199-211 (ring spreads); duck pupils up 184-187, look_up latched 188. No blink (startled) |

**Swap frames (B first on screen):** 185 feet: braced_on_bank -> dangle [blend 1.06 -> 1 by 193]; 188 duck: stand_ankle_profile -> look_up (reaction) [blend 1.04 -> 1 by 194]

**Reads:** feet braced_on_bank -> dangle (latched), reads mud.on, mud.fall (0-1 along the drawn path, t^2 already in the value), mud.plop (0 none, 1 splash, 2 ring gone); duck stand_ankle_profile -> look_up, reads pupil 0-1, dabble; rope shadow_only static

### Shot 3   frames 223-311   "they let go,"   camera pull 1.07585 -> 1.0 about [560, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| gym | `tug_34FL_eye` | tugging, jaw set |
| gym | `shake_shaker` | hands off the rope round the shaker at his ear, eyes shut, blissful; `shake` -1..1 = the shaker's shake |
| rope | `taut_f0` | taut, no tuft |
| rope | `frays1` | the first fat tuft bursts where GYM's hands were |
| selfie | `tug_back` | tugging behind him; `pupil` 0-1 = a sideways glance |

| frame | who | what |
|---|---|---|
| 245 | gym + rope | 'GO' (S 248, Editor 246; the lead's 229 is 'let', 6 f after the cut): wind-up 238-244, shake_shaker + frays1 latched on 245; rope dx 0 -> 8 out_cubic 245-253; SELFIE glances 248-254; GYM shakes (10 f loop) from 254; eyes shut: no blink |

**Swap frames (B first on screen):** 245 gym: tug_34FL_eye -> shake_shaker [blend 1.06 -> 1 by 253]; 245 rope: taut_f0 -> frays1 (tuft)

**Reads:** gym tug_34FL_eye -> shake_shaker (latched), dy, shake -1..1; rope taut_f0 -> frays1 (latched), dx px; selfie tug_back reads pupil 0-1, dy, blink; bg willow shade

### Shot 4   frames 312-438   "one by one."   camera push 1.0 -> 1.11224 about [540, 960] (5.34 %/s)

| actor | drawing | what |
|---|---|---|
| selfie | `tug` | holding the rope in the line |
| selfie | `selfie_turn` | SELFIE turns away, phone up at arm's length, the other hand waving |
| suit | `tug` | holding the rope in the line |
| suit | `call_walk` | SUIT one hand to the earbud, walking off |
| boba | `tug` | holding the rope in the line |
| boba | `crouch_cup` | BOBA crouched to his cup on the grass |
| gamer | `tug` | holding the rope in the line |
| gamer | `console` | GAMER both hands on the console |
| beats | `tug` | holding the rope in the line |
| beats | `dance` | BEATS headphones on, eyes shut, dancing |
| rope | `frays1` | fray tufts: 1 |
| rope | `frays2` **ADD** | fray tufts: 2 (ADD: one more tuft) |
| rope | `frays3` | fray tufts: 3 |
| rope | `frays4` **ADD** | fray tufts: 4 (ADD: one more tuft) |
| rope | `frays5` | fray tufts: 5 |
| rope | `frays6` | fray tufts: 6 |
| max | `hang_brace_34FR_low` | as 1 |
| max | `drop_oh` | 20 px lower on the rope, brows up, a small 'oh' (the stop) |
| gym | `shake_shaker_far` | off to the side shaking the shaker, eyes shut |
| theo | `hidden_willow` | behind the willow: the far end that holds |
| duck | `look_up` | looking up at Max (from 2) |

| frame | who | what |
|---|---|---|
| 312 | the five | Exits front to back, each its own frame: SELFIE 328 (16 f after the cut; 'one' S 317 is 5 f after it), SUIT 340 ('by' S 341), BOBA 354 ('one' S 355), GAMER 370, BEATS 386 (the silence after 'one.'). Each a latch with blend 1.06 -> 1 over 6 f and a tuft on the rope the same frame (frays2..frays6) |
| 387 | rope + max | the rope runs: dx 6 -> 60 px (t^2) 387-402, Max dy 0 -> 18 px (t^2) 387-401; on 402 the STOP: rope dx frozen, Max drop_oh latched (blend 1, no settle). Hold 37 f. No blink on drop_oh; breath resumes 403 |

**Swap frames (B first on screen):** 328 rope: frays1 -> frays2 (stage); 328 selfie: tug -> selfie_turn [blend 1.06 -> 1 by 334]; 340 rope: frays2 -> frays3 (stage); 340 suit: tug -> call_walk [blend 1.06 -> 1 by 346]; 354 boba: tug -> crouch_cup [blend 1.06 -> 1 by 360]; 354 rope: frays3 -> frays4 (stage); 370 gamer: tug -> console [blend 1.06 -> 1 by 376]; 370 rope: frays4 -> frays5 (stage); 386 beats: tug -> dance [blend 1.06 -> 1 by 392]; 386 rope: frays5 -> frays6; 402 max: hang_brace_34FR_low -> drop_oh

**Reads:** five exits tug -> selfie_turn / call_walk / crouch_cup / console / dance (latched); rope frays1..frays6 (ADD frays2, frays4) reads dx px (the run); max hang_brace_34FR_low -> drop_oh reads dy; gym shake; beats/suit dy bob; theo, duck static

### Shot 24   frames 2133-2278   "Soon never came."   camera push 1.0 -> 1.12916 about [540, 960] (5.34 %/s)

| actor | drawing | what |
|---|---|---|
| rope | `frays6` | six tufts |
| rope | `cobweb1` **ADD** | ADD: the first threads between two tufts |
| rope | `cobweb2` **ADD** | ADD: webs on four tufts |
| rope | `cobwebs` | cobwebs between all the tufts, a spider settled on GYM's tuft |
| ducklings | `offscreen_reeds` | hidden in the reeds |
| ducklings | `look_up` | three ducklings paddled in behind the duck, all looking up at Max |
| max | `hang_calm_34FR_low` | hanging calm, face up |
| theo | `hidden_willow` | behind the willow |
| duck | `look_up` | looking up |

| frame | who | what |
|---|---|---|
| 2160 | rope + light | 'Soon' is the cut (2133). 'NEV-er' (S 2175, Editor 2172): cobweb1 2160, cobweb2 2166, cobwebs 2172 (latched); `lapse` 0 -> 1 in_out 2154-2184; `snow` 0 -> .4 to 2202 |
| 2196 | ducklings | 'CAME' (S 2197): look_up latched 2196 (1.04 -> 1 by 2202); paddle bob from 2203; Max blinks 2155, 2236 |

**Swap frames (B first on screen):** 2160 rope: frays6 -> cobweb1 (stage); 2166 rope: cobweb1 -> cobweb2 (stage); 2172 rope: cobweb2 -> cobwebs; 2196 ducklings: offscreen_reeds -> look_up [blend 1.04 -> 1 by 2202]

**Reads:** rope frays6 -> ADD cobweb1 -> ADD cobweb2 -> cobwebs (latched); ducklings offscreen_reeds -> look_up, dy; max hang_calm_34FR_low dy, blink; st['light']['lapse'] 0-1 (one day-dusk-day swing, linear light), ['snow']; theo, duck static

### Shot 25   frames 2279-2429   "Except for Theo, the quiet one,"   QUIET   camera push 1.0 -> 1.12651 about [520, 700] (5.06 %/s)

| actor | drawing | what |
|---|---|---|
| branch | `over_face` | the willow branch across his face |
| branch | `swing1` **ADD** | ADD: lifting |
| branch | `swing2` **ADD** | ADD: half aside |
| branch | `aside` | swung aside |
| theo | `brace_rope_34FL_low` | braced, the rope over his shoulder, snow on the beanie |
| theo | `brace_face_light` **ADD** | ADD: the face turned a little into the light (latched) |
| rope | `frays6` | six tufts, cobwebs, snow |

| frame | who | what |
|---|---|---|
| 2309 | branch + light | QUIET. 'THE-o' (S 2319, Editor 2318): swing1 2309, swing2 2313, aside 2317 (latched); `face_gold` 0 -> 1 2317-2331 |
| 2356 | theo | 'QUI-et' (S 2369): dy 0 -> -3 in_out 2356-2368, brace_face_light latched 2368; blink 2398 |

**Swap frames (B first on screen):** 2309 branch: over_face -> swing1 (stage); 2313 branch: swing1 -> swing2 (stage); 2317 branch: swing2 -> aside; 2368 theo: brace_rope_34FL_low -> brace_face_light

**Reads:** branch over_face -> ADD swing1 -> ADD swing2 -> aside (latched); theo brace_rope_34FL_low -> ADD brace_face_light, dy, blink; rope frays6 (cobwebs, snow per state); st['light']['face_gold']

### Shot 26   frames 2430-2572   "the one they always forgot to invite."   QUIET   camera pull 1.11622 -> 1.0 about [600, 640] (4.91 %/s)

| actor | drawing | what |
|---|---|---|
| theo | `ots_rear_left_high` | over his shoulder (cheek, ear, beanie), hands on the rope |
| theo | `ots_regrip` **ADD** | ADD: his hands reset their grip, steady |
| rope | `frays6` | six tufts with cobwebs; `snow.slide` 0-1 = the snow near his hands slides off |
| max | `far_head_hands` | small at the far edge, head and hands |

| frame | who | what |
|---|---|---|
| 2492 | theo + rope | QUIET. 'for-GOT' (S 2493): ots_regrip latched 2492; `snow.slide` 0 -> 1 in_cubic 2492-2508. Rear view: no blink |

**Swap frames (B first on screen):** 2492 theo: ots_rear_left_high -> ots_regrip

**Reads:** theo ots_rear_left_high -> ADD ots_regrip, dy; rope frays6 reads snow.slide 0-1; max far_head_hands dy

### Shot 45   frames 4251-4346   "Some people only hold the rope"   QUIET   camera push 1.0 -> 1.08462 about [540, 960] (5.34 %/s)

| actor | drawing | what |
|---|---|---|
| six | `slack_photo_row` | the six holding the slack rope, photo smiles; `lift` 0-1 = the rope lifted a little |
| rope | `slack` | lying slack on the grass; follows six's `lift` |
| max | `stand_bank_34FR_low` | standing dry on the bank top |

| frame | who | what |
|---|---|---|
| 4290 | six + rope | QUIET. R_CAM (opens at 1.0). 'HOLD' (S 4303 hedge): `lift` 0 -> 1 4290-4302 on six and rope; blinks Max 4271, 4326 |

**Swap frames (B first on screen):** none

**Reads:** six slack_photo_row reads lift 0-1, dy; rope slack reads lift; max stand_bank_34FR_low dy, blink; bg water

### Shot 46   frames 4347-4448   "when you're already safe."   QUIET   camera pull 1.08923 -> 1.0 about [540, 860] (5.3 %/s)

| actor | drawing | what |
|---|---|---|
| max | `far_stand_shade` | far, standing dry; `hand.lift` 0-1 = his arm layer rises to shade his eyes |
| six | `slack_high_row` | holding the slack rope, photo smiles |
| rope | `slack` | S-curves on the grass |

| frame | who | what |
|---|---|---|
| 4392 | max | QUIET. 'SAFE' (S 4403; Editor 4390 = the word start): `hand.lift` 0 -> 1 4392-4402; the six hold their smiles (blink 4373) |

**Swap frames (B first on screen):** none

**Reads:** max far_stand_shade reads hand.lift 0-1, dy; six slack_high_row dy, blink; rope slack static; bg grass

### Shot 47   frames 4449-4528   "Find the one who holds it"   QUIET   camera push 1.0 -> 1.06663 about [520, 700] (5.06 %/s)

| actor | drawing | what |
|---|---|---|
| theo | `brace_rope_34FL_low` | braced (the lens of 25, no snow) |
| theo | `brace_deep` | heels set, leaning back (latched, no snap) |
| rope | `taut` | over his shoulder; `pull` 0-1 = it straightens taut |

| frame | who | what |
|---|---|---|
| 4498 | theo + rope | QUIET. 'HOLDS' (S 4509): dx 0 -> -4 4498-4508, `pull` 0 -> 1 4500-4508, brace_deep latched 4508; blink 4467; opens on 25's framing |

**Swap frames (B first on screen):** 4508 theo: brace_rope_34FL_low -> brace_deep

**Reads:** theo brace_rope_34FL_low -> brace_deep (latched), dx, dy, blink; rope taut reads pull 0-1; bg willow

### Shot 48   frames 4529-4615   "while you're falling."   QUIET   camera pull 1.07416 -> 1.0 about [540, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| max | `hang_34FL_from_water` | hanging, seen from the water |
| max | `slip_drop` **ADD** | ADD: ONE rigid drawing, feet slipped off the bank face (moves down `dy` as a whole) |
| max | `caught` | 40 px lower, the rope taut, trainers 3 cm above the water |
| duck | `stand_ankle_profile` | in the reeds |
| duck | `look_up` | looks up (latched) |
| rope | `taut` | taut from his hands |

| frame | who | what |
|---|---|---|
| 4553 | max + duck | QUIET. 'FALL-ing' (S 4561, Editor 4560): slip_drop latched 4553, dy t^2 0 -> 40 px 4553-4558, caught latched 4559 (dy back to 0: the drawing is drawn 40 px lower), no settle; duck look_up 4563; blink 4543 |

**Swap frames (B first on screen):** 4553 max: hang_34FL_from_water -> slip_drop; 4559 max: slip_drop -> caught (contact); 4563 duck: stand_ankle_profile -> look_up (reaction)

**Reads:** max hang_34FL_from_water -> ADD slip_drop (reads dy, rigid) -> caught (latched); duck stand_ankle_profile -> look_up; rope taut static; bg water

### Shot 49   frames 4616-4726   "You don't need 10 friends."   QUIET   camera pull 1.0977 -> 1.0 about [540, 900] (5.33 %/s)

| actor | drawing | what |
|---|---|---|
| theo | `brace_high_near` | braced, near the bottom |
| max | `far_hang` | far at the bank edge |
| rope | `frays6` | the long rope, six fat tufts |

| frame | who | what |
|---|---|---|
| 4616 | tag + all | QUIET. The slow crane = the pull; tag_dunbar slides in 10 f from the cut (4616); blink Theo 4656 |

**Swap frames (B first on screen):** none

**Reads:** theo brace_high_near dy, blink; max far_hang dy; rope frays6 static; tag_dunbar (slide p); bg grass

### Shot 50   frames 4727-4787   "You need one who"   QUIET   camera push 1.0 -> 1.05063 about [540, 700] (5.06 %/s)

| actor | drawing | what |
|---|---|---|
| theo | `low_rope_34FR` | the rope over his shoulder against the gold sky |
| theo | `plant_lean` | boots planted, leaning back (latched) |
| rope | `taut` | taut over his shoulder |

| frame | who | what |
|---|---|---|
| 4746 | theo | QUIET. 'ONE' (S 4747): plant_lean latched 4746; blink 4766; bg clouds drift (200 f saw) |

**Swap frames (B first on screen):** 4746 theo: low_rope_34FR -> plant_lean

**Reads:** theo low_rope_34FR -> plant_lean (latched), dy, blink; rope taut static

### Shot 51   frames 4788-4897   "won't let go."   QUIET   camera push 1.0 -> 1.12 about [540, 880] (6.61 %/s)

| actor | drawing | what |
|---|---|---|
| theo | `knot_waist_34FL` | his waist, the knot, hands beside it; face above |
| theo | `pat_knot` **ADD** | ADD: one ball hand patting the knot (beside it, never over it) |
| theo | `haul` **ADD** | ADD: both hands haul once on the rope; a small closed smile above |
| knot | `tied` | the big knot round his waist |
| knot | `cinched` | cinched tight (latched, no overshoot) |
| key | `carabiner_swing` | his own key on the same rope-cord loop at the carabiner; `swing` deg = the pendulum angle about the carabiner |

| frame | who | what |
|---|---|---|
| 4788 | camera | the payoff push-in to the knot, continuous: 1.0 -> 1.12 linear (the knot 60 %+ of the width by the end) |
| 4809 | theo + knot + key | 'LET' (S 4810): pat_knot latched 4809; 'GO' (S 4826): haul + cinched latched 4825; the key `swing` keyed every frame 4825-4872 (damped pendulum, 0 at rest by 4873); blink 4800 (before the pat) |

**Swap frames (B first on screen):** 4809 theo: knot_waist_34FL -> pat_knot; 4825 knot: tied -> cinched; 4825 theo: pat_knot -> haul

**Reads:** theo knot_waist_34FL -> ADD pat_knot -> ADD haul (latched), dy, blink; knot tied -> cinched; key carabiner_swing reads swing deg (rotate the key + loop about the carabiner)

### Shot 52   frames 4898-5068   "Who held the rope for you? Tell me in the comments."   QUIET   camera push 1.0 -> 1.15143 about [540, 960] (5.34 %/s)

| actor | drawing | what |
|---|---|---|
| max | `offer_rope_34F_low` | standing on the bank, the rope's end in his hand; `arm.lift` 0-1 = the forearm + rope-end layer lifts toward the lens |
| theo | `stand_knot_34FR` | beside him with the knot; `hand.rest` 0-1 = his arm layer to Max's shoulder |
| rope | `end_in_hand` | its end in Max's hand, the knot at Theo |

| frame | who | what |
|---|---|---|
| 4914 | max + theo | QUIET. R_CAM opens at 1.0 (frame 0's lens) and drifts in. 'ROPE' (S 4927): `arm.lift` 4914-4926; 'COM-ments' (S 5023, Editor 5022): `hand.rest` 5009-5021; held to the card; blinks Max 4958, Theo 4980 |

**Swap frames (B first on screen):** none

**Reads:** max offer_rope_34F_low reads arm.lift 0-1, dy, blink; theo stand_knot_34FR reads hand.rest 0-1, dy, blink; rope end_in_hand follows Max's arm.lift; bg water, willow

## Batch B - Artist B: shots 5-6, 9-23, 42

### Shot 5   frames 439-508   "Max was the one who"   camera push 1.0 -> 1.05822 about [540, 700] (5.06 %/s)

| actor | drawing | what |
|---|---|---|
| max | `story_arms_wide_34FL` | mid-story, arms wide; `rot_add` rocks 1 deg as he tells it |
| six | `booth_laugh` | three each side, laughing |

| frame | who | what |
|---|---|---|
| 439 | all | G2 set-up, no beat. Max talks (pantomime flap every 6 f), rocks 1 deg (36 f), breath; the six laugh-bob 2 px (16 f); candle flicker; blink 479 |

**Swap frames (B first on screen):** none

**Reads:** max story_arms_wide_34FL reads rot_add, dy, mouth (open/mid/shut), blink; six booth_laugh dy; bg candle flicker

### Shot 6   frames 509-631   "always paid the bill."   camera pull 1.10695 -> 1.0 about [540, 820] (5.26 %/s)

| actor | drawing | what |
|---|---|---|
| six | `booth_laugh_high` | round the table, laughing, from high |
| six | `dodge_all` | the six dodge drawings: shaker, food selfie, earbud stand, slurp, console under the table, headphones on |
| folder | `in_hand_top` | the bill folder in the waiter's hand at the top edge; `lower` 0-1 = hand + folder slide down; `drop` 0-1 = the last drop |
| folder | `landed` | the folder flat on the table, the hand gone |
| max | `card_up_beam_34F_high` | beaming, card up (holds through the gag) |

| frame | who | what |
|---|---|---|
| 525 | folder | 'always' (S 511, 2 f after the cut): `lower` 0 -> 1 out_cubic 525-537 (the Director's frame), held; `drop` t^2 557-561; landed latched 562 |
| 562 | six | 'BILL' (S 563): the laugh bob stops on a zero 546; wind-up 555-561 (dy +4); dodge_all latched on 562, 1.06 -> 1 by 570 (all six on ONE frame, lead); Max's beam holds; blinks Max 531, 596 |

**Swap frames (B first on screen):** 562 folder: in_hand_top -> landed (contact); 562 six: booth_laugh_high -> dodge_all [blend 1.06 -> 1 by 570]

**Reads:** six booth_laugh_high -> dodge_all (latched), dy; folder in_hand_top reads lower 0-1 (hand + folder slide down from the top edge) and drop 0-1 (t^2) -> landed; max card_up_beam_34F_high dy, blink; bg candle

### Shot 9   frames 786-913   "The one who came to every birthday,"   camera push 1.0 -> 1.10875 about [620, 760] (5.14 %/s)

| actor | drawing | what |
|---|---|---|
| max | `offscreen_right` | not in the frame |
| max | `cake_carry_34FL` **ADD** | ADD: carrying the lit cake, three-quarter front-left; `enter` 0-1 slides him in from the right edge (one drawing, a 2 px step bob) |
| selfie | `cheeks_gasp` | cheek-hands gasp at the cake (no blink: the gasp) |
| theo | `plates_back_small` | small at the back with the plates and the knife |

| frame | who | what |
|---|---|---|
| 841 | max | warm (Director: eased, no overshoot). cake_carry latched on 841 off the right edge; `enter` 0 -> 1 out_cubic 841-865 ('BIRTH-day' S 866); step bob to 865; light `candle` 0 -> 1 845-865; blinks Theo 816, Max 887 |

**Swap frames (B first on screen):** 841 max: offscreen_right -> cake_carry_34FL (entrance)

**Reads:** max offscreen_right -> ADD cake_carry_34FL reads enter 0-1 (x from off the right edge), dy, blink; selfie cheeks_gasp dy; theo plates_back_small dy, blink; st['light']['candle']; bg candles

### Shot 10   frames 914-981   "every move,"   camera pull 1.05778 -> 1.0 about [540, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| max | `sofa_strain_34F_low` | under the heavy sofa end, straining |
| max | `heave_step` | the sofa heaved up one step |
| theo | `sleeve_only` | the green sleeve and ball hand on the sofa's top end |
| theo | `sleeve_regrip` **ADD** | ADD: the hand shifted its grip |
| boba | `plant_carry_rear` | ahead, carrying one pot plant |

| frame | who | what |
|---|---|---|
| 936 | max + theo | 'MOVE' (S 937 hedge): heave_step latched 936, dy -4 -> 0 out_cubic 936-942; Theo's sleeve re-grips 939; blink 924 (before the heave: none on the strain face) |

**Swap frames (B first on screen):** 936 max: sofa_strain_34F_low -> heave_step; 939 theo: sleeve_only -> sleeve_regrip (reaction)

**Reads:** max sofa_strain_34F_low -> heave_step (latched), dy, blink; theo sleeve_only -> ADD sleeve_regrip; boba plant_carry_rear dy

### Shot 11   frames 982-1079   "every heartbreak."   camera push 1.0 -> 1.08416 about [540, 780] (5.21 %/s)

| actor | drawing | what |
|---|---|---|
| theo | `hand_edge_tissues` | the green sleeve's ball hand at the left edge on the tissue box; `push` 0-1 slides hand + box in along the floor |
| max | `floor_spoon_34FR_high` | on the floor offering a spoon |
| gamer | `floor_cry` | crying with the tub (eyes shut: no blink) |

| frame | who | what |
|---|---|---|
| 992 | theo | warm: `push` 0 -> 1 out_cubic 992-1004 (on 'break' 1005; 'HEART' S 999 is too close to the cut); GAMER's sob 30 f; Max blink 1032 |

**Swap frames (B first on screen):** none

**Reads:** theo hand_edge_tissues reads push 0-1 (hand + box slide along the floor from the left edge); max floor_spoon_34FR_high dy, blink; gamer floor_cry dy; bg fridge

### Shot 12   frames 1080-1175   "Then, one winter,"   QUIET   camera push 1.0 -> 1.08012 about [520, 700] (5.06 %/s)

| actor | drawing | what |
|---|---|---|
| max | `window_profile` | profile at the window with a coffee |

| frame | who | what |
|---|---|---|
| 1128 | light | QUIET. 'WIN-ter' (S 1129): `winter` 0 -> 1 in_out 1128-1148, `snow` .2 -> 1 1128-1168, held; blink 1100 |

**Swap frames (B first on screen):** none

**Reads:** max window_profile dy, blink; st['light']['winter'] 0-1, ['snow'] 0-1; bg snow

### Shot 13   frames 1176-1282   "Max lost his job."   QUIET   camera pull 1.09141 -> 1.0 about [540, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| door | `open` | the glass door open behind him |
| door | `swing_half` **ADD** | ADD: the door half way round (latched stage) |
| door | `shut` | shut |
| max | `box_walk_34FL_low` | walking toward the lens with the box; `step` saw = 2 step drawings |

| frame | who | what |
|---|---|---|
| 1226 | door + light | QUIET. 'JOB' (S 1229, Editor 1226): door swing_half 1220, shut 1226 (latched); `lobby_off` 0 -> 1 1226-1238; blink 1194 |

**Swap frames (B first on screen):** 1220 door: open -> swing_half (stage); 1226 door: swing_half -> shut

**Reads:** door open -> ADD swing_half -> shut (latched); max box_walk_34FL_low reads step (saw), dy, blink; st['light']['lobby_off']; bg snow

### Shot 14   frames 1283-1370   "A month later, he lost his"   QUIET   camera push 1.0 -> 1.0759 about [540, 800] (5.23 %/s)

| actor | drawing | what |
|---|---|---|
| max | `box_sit_photo_high` | on a taped box holding the framed photo; `photo.lay` 0-1 = the forearm + photo layer turns down into the open box |
| max | `box_sit_photo_down` **ADD** | ADD: the photo lying face down in the box, his hands in his lap |

| frame | who | what |
|---|---|---|
| 1335 | max + light | QUIET. 'LOST' (S 1348 hedge): `photo.lay` 0 -> 1 in_out 1335-1347, box_sit_photo_down latched 1347; `night` 0 -> 1 1298-1347 (linear light, >= 45 %); blink 1303 |

**Swap frames (B first on screen):** 1347 max: box_sit_photo_high -> box_sit_photo_down

**Reads:** max box_sit_photo_high reads photo.lay 0-1 (forearm + photo layer turned about the elbow) -> ADD box_sit_photo_down, dy, blink; st['light']['night']

### Shot 15   frames 1371-1438   "apartment."   QUIET   camera pull 1.05698 -> 1.0 about [540, 720] (5.1 %/s)

| actor | drawing | what |
|---|---|---|
| door | `ajar` | ajar behind him |
| door | `shut` | clicked shut |
| max | `steps_duffel_34FL_low` | on the steps with the duffel, hood up |

| frame | who | what |
|---|---|---|
| 1387 | door + light | QUIET. Door shut latched 1387 (the 't' after the stressed 'PAR' S 1383; the Director's 1388); `hall_off` 0 -> 1 1387-1399; blink 1407 |

**Swap frames (B first on screen):** 1387 door: ajar -> shut

**Reads:** door ajar -> shut (latched); max steps_duffel_34FL_low dy, blink; st['light']['hall_off']; bg breath clouds, snow

### Shot 16   frames 1439-1501   "He sent one message"   QUIET   camera push 1.0 -> 1.05408 about [530, 800] (5.23 %/s)

| actor | drawing | what |
|---|---|---|
| max | `bench_phone_34FL_high` | alone on the bench, the phone's glow on his face |

| frame | who | what |
|---|---|---|
| 1439 | max | QUIET. No beat: snow drift, breath, blink 1469 |

**Swap frames (B first on screen):** none

**Reads:** max bench_phone_34FL_high dy, blink; bg snow, glow

### Shot 17   frames 1502-1591   "to the group chat:"   QUIET   camera pull 1.07709 -> 1.0 about [620, 800] (5.2 %/s)

| actor | drawing | what |
|---|---|---|
| max | `ots_phone_rear_right` | over the shoulder, the phone in his ball hand; `thumb.tap` 0-1 = the thumb layer dips to the screen |
| phone | `glow` | blank glow; `pulse` 0-1 = the glow pulse on the tap |

| frame | who | what |
|---|---|---|
| 1522 | max + phone | QUIET. 'GROUP' (S 1528): `thumb.tap` 0 -> 1 1522-1527, back 1527-1533; `pulse` up 1527-1531, down to 1543. Rear view: no blink |

**Swap frames (B first on screen):** none

**Reads:** max ots_phone_rear_right reads thumb.tap 0-1 (thumb layer), dy; phone glow reads pulse 0-1; bg snow

### Shot 18   frames 1592-1716   "I'm not okay."   QUIET   camera special 1.05 -> 1.05 about [540, 960] (None %/s)

| actor | drawing | what |
|---|---|---|
| bubble | `hidden` | not drawn |
| bubble | `shown` **ADD** | THE ONE plain bubble 'I'm not okay' (readable), tucked behind the phone at rise 0 |
| max | `face_glow_34FL` | face close, eyes down, lit from below by the phone |

| frame | who | what |
|---|---|---|
| 1592 | camera | NO zoom, NO push (lead): a constant 1.05 frame with a linear tilt `pan_y` +40 -> -40 px over the shot (0.65 px a frame, the drift rule); the 1.05 margin (48 px each side) covers it |
| 1608 | bubble | QUIET. 'I'm' (S 1595) is 3 f after the cut: the bubble latches on behind the phone 1608 (15 f after the cut) and `rise` 0 -> 1 in_out 1608-1620 (rests before o-KAY's 'kay' 1631); one slow blink 1650 (the Director's); hold through the 1.1 s beat |

**Swap frames (B first on screen):** 1608 bubble: hidden -> shown (entrance)

**Reads:** max face_glow_34FL dy, blink; bubble hidden -> shown reads rise 0-1 (slides up from behind the phone); camera pan_y through scenelib.camera

### Shot 19   frames 1717-1780   "Two people read it"   QUIET   camera push 1.0 -> 1.05355 about [560, 720] (5.1 %/s)

| actor | drawing | what |
|---|---|---|
| suit | `desk_call_34FR` | at the desk on a call; `icon.rise` 0-1 = the small blank glance icon floats up from the watch; `pupil` 0-1 = eyes down to the watch |

| frame | who | what |
|---|---|---|
| 1742 | suit | QUIET. 'READ' (S 1753): watch light 1742-1746; `icon.on` 1 and `icon.rise` 0 -> 1 in_out 1742-1752; pupil down 1753-1756, back 1762-1766; he talks on the call throughout (flap 6 f); blink 1729 |

**Swap frames (B first on screen):** none

**Reads:** suit desk_call_34FR reads icon.on, icon.rise 0-1, pupil 0-1, mouth, dy, blink; st['light']['watch']; bg screen

### Shot 20   frames 1781-1854   "and said nothing."   QUIET   camera pull 1.06292 -> 1.0 about [560, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| gamer | `floor_console_34FL_high` | cross-legged with the console; `pupil` 0-1 = eyes to the phone |
| phone | `glow_floor` | lit on the floor beside her |
| phone | `face_down` | turned face down under her ball hand (the hand drawn with the phone) |

| frame | who | what |
|---|---|---|
| 1799 | phone + gamer | QUIET. 'NOTH-ing' (S 1802, Editor 1799): pupil 1795-1798, face_down latched 1799, pupil back 1805-1809; blink 1827 |

**Swap frames (B first on screen):** 1799 phone: glow_floor -> face_down

**Reads:** gamer floor_console_34FL_high reads pupil 0-1, dy, blink; phone glow_floor -> face_down (latched); bg tv

### Shot 21   frames 1855-1945   "One sent a heart."   QUIET   camera push 1.0 -> 1.0765 about [560, 720] (5.1 %/s)

| actor | drawing | what |
|---|---|---|
| selfie | `mirror_pose_rear` | over the shoulder at the mirror, eyes on the phone |
| selfie | `mirror_turn_back` **ADD** | ADD: her head turned back to her reflection (latched head drawing) |
| phone | `in_hand` | in her hand; `tap` 0-1 thumb dip; `heart.rise` 0-1 the small heart icon floats up; `heart.alpha` its fade |

| frame | who | what |
|---|---|---|
| 1890 | phone + selfie | QUIET. 'HEART' (S 1902, Editor 1901): tap 1890-1898; heart on 1890, rise 0 -> 1 1890-1900, fade 1914-1926; mirror_turn_back latched 1911; blink 1869 |

**Swap frames (B first on screen):** 1911 selfie: mirror_pose_rear -> mirror_turn_back (reaction)

**Reads:** selfie mirror_pose_rear -> ADD mirror_turn_back (latched), dy, blink; phone in_hand reads tap 0-1, heart.rise 0-1, heart.alpha; bg ring light

### Shot 22   frames 1946-2008   "The rest wrote,"   camera pull 1.05272 -> 1.0 about [540, 720] (5.1 %/s)

| actor | drawing | what |
|---|---|---|
| gym | `curl_phone_34FR_low` | mid-curl, eyes on his own arm; `curl` -1..1 = the curling arm layer about the elbow; `jab` 0-1 = the phone thumb layer |

| frame | who | what |
|---|---|---|
| 1971 | gym | 'WROTE' (S 1972): `curl` sine 36 f peaking on 1971; `jab` 0 -> 1 out_cubic 1968-1971, back 1971-1977; blink 1988 |

**Swap frames (B first on screen):** none

**Reads:** gym curl_phone_34FR_low reads curl -1..1 (arm layer), jab 0-1 (thumb layer), dy, blink

### Shot 23   frames 2009-2132   "let's catch up soon, bro."   camera push 1.0 -> 1.10957 about [540, 960] (5.34 %/s)

| actor | drawing | what |
|---|---|---|
| gym | `panel_curl` | top panel: curling at the gym, phone low |
| gym | `jab` | THE ONE jab drawing (mirrored the same in all three panels); `bubble.rise` 0-1 = its blank bubble rises |
| gym | `pocket` **ADD** | ADD: phone pocketed, eyes on their own thing (the same drawing x3) |
| beats | `panel_dance` | middle panel: dancing, phone low |
| beats | `jab` | THE ONE jab drawing (mirrored the same in all three panels); `bubble.rise` 0-1 = its blank bubble rises |
| beats | `pocket` **ADD** | ADD: phone pocketed, eyes on their own thing (the same drawing x3) |
| boba | `panel_cafe` | bottom panel: straw in mouth at the café, phone low |
| boba | `jab` | THE ONE jab drawing (mirrored the same in all three panels); `bubble.rise` 0-1 = its blank bubble rises |
| boba | `pocket` **ADD** | ADD: phone pocketed, eyes on their own thing (the same drawing x3) |

| frame | who | what |
|---|---|---|
| 2062 | all three | 'BRO' (S 2063): loops stop on a zero 2050; wind-up 2055-2061 (dy +3); jab latched on 2062 in ALL THREE panels (1.06 -> 1 by 2070); `bubble.on` 1 and `bubble.rise` 0 -> 1 out_cubic 2062-2070; pocket latched 2108 (46 f later: one accent a second; the Director's +8 f would be a second accent 16 f after the first); loops again from 2114. No blinks (eyes on their own things) |

**Swap frames (B first on screen):** 2062 beats: panel_dance -> jab [blend 1.06 -> 1 by 2070]; 2062 boba: panel_cafe -> jab [blend 1.06 -> 1 by 2070]; 2062 gym: panel_curl -> jab [blend 1.06 -> 1 by 2070]; 2108 beats: jab -> pocket; 2108 boba: jab -> pocket; 2108 gym: jab -> pocket

**Reads:** gym/beats/boba panel_* -> jab -> ADD pocket (latched, same frames), read loop -1..1 (the panel's curl/dance/sip layer), bubble.on, bubble.rise 0-1, dy; the split's gutters fixed (the camera drift applies inside each panel)

### Shot 42   frames 3962-4097   "Your good days show you who's fun."   QUIET   camera push 1.0 -> 1.11642 about [540, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| six | `cake_laugh` | round the cake laughing |
| six | `cheer` | cheering (latched, no overshoot) |
| max | `blow_candles_34F_low` | blowing out the candles |

| frame | who | what |
|---|---|---|
| 4055 | six + light | QUIET (sincere). 'FUN' (S 4057, Editor 4056): `candles_out` 0 -> 1 4051-4055, cheer latched 4055 (no overshoot); smoke from 4055; blink 3992 |

**Swap frames (B first on screen):** 4055 six: cake_laugh -> cheer

**Reads:** six cake_laugh -> cheer (latched), dy; max blow_candles_34F_low dy, blink; st['light']['candles_out']; bg smoke

## Batch C - Artist C: shots 7-8, 27-41, 43-44

### Shot 7   frames 632-698   "The one who picked you up at"   camera push 1.0 -> 1.05689 about [520, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| car | `arrive` | the small car; `enter` 0-1 = off the right edge -> stopped at the curb (Max framed in the window) |
| max | `pyjamas_window_34FL` | in cloud pyjamas in the driver's window, smiling; rides with the car's `enter` and `dy` |

| frame | who | what |
|---|---|---|
| 649 | car | 'PICKED' (S 662): `enter` 0 -> 1 out_cubic 649-661; dy 0 -> 3 -> 0 661-671 (position only); Max rides in the window, slow blink 677 |

**Swap frames (B first on screen):** none

**Reads:** car arrive reads enter 0-1 (x from off the right edge to the curb), dy; max pyjamas_window_34FL follows the car's enter/dy, dy breath, blink; bg glow pulse, rain

### Shot 8   frames 699-785   "4 a.m."   camera pull 1.07413 -> 1.0 about [560, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| beats | `offscreen` | not in the frame |
| beats | `flop_seat` | flopped into the passenger seat, eyes shut, headphones on, her ball hand already round the mug (contact made) |
| max | `pyjamas_wheel_34FR` | at the wheel in pyjamas, holding the mug out to the seat |
| max | `pyjamas_wheel_free` **ADD** | ADD: his hand back on the wheel, the mug now hers |
| clock | `4:00` | the dashboard clock reads 4:00 for the whole shot (the in-world time) |

| frame | who | what |
|---|---|---|
| 720 | beats + max | 'a.m.' (S 721 hedge, Director 721): flop_seat latched 720 (1.04 -> 1 by 724); Max's hand back on the wheel 724; BEATS bobs from 725 (eyes shut: no blink); Max blinks 713, 754; the clock reads 4:00 throughout |

**Swap frames (B first on screen):** 720 beats: offscreen -> flop_seat [blend 1.04 -> 1 by 724]; 724 max: pyjamas_wheel_34FR -> pyjamas_wheel_free (reaction)

**Reads:** beats offscreen -> flop_seat (latched entrance), dy; max pyjamas_wheel_34FR -> ADD pyjamas_wheel_free, dy, blink; clock 4:00 static (readable); bg streetlight

### Shot 27   frames 2573-2669   "He showed up that same night"   QUIET   camera push 1.0 -> 1.0816 about [560, 720] (5.1 %/s)

| actor | drawing | what |
|---|---|---|
| theo | `offscreen` | not there |
| theo | `arrive_bags` | there at the right edge in the snow with two grocery bags (whole, one drawing) |
| max | `bench_alone_34FR` | alone on the bench |
| max | `look_up` | his head lifted toward Theo |

| frame | who | what |
|---|---|---|
| 2639 | theo + max | QUIET. 'NIGHT' (S 2641 hedge, Editor 2640): arrive_bags latched 2639; Max look_up 2642; blinks Max 2593, Theo 2647 |

**Swap frames (B first on screen):** 2639 theo: offscreen -> arrive_bags (entrance); 2642 max: bench_alone_34FR -> look_up (reaction)

**Reads:** theo offscreen -> arrive_bags (latched entrance), dy, blink; max bench_alone_34FR -> look_up, dy, blink; bg snow

### Shot 28   frames 2670-2732   "with groceries and a"   QUIET   camera pull 1.0527 -> 1.0 about [520, 720] (5.1 %/s)

| actor | drawing | what |
|---|---|---|
| theo | `sit_bags_34FL_low` | sitting down beside Max, setting the bags down |
| max | `sit_look_34FR` | looking at him |

| frame | who | what |
|---|---|---|
| 2670 | both | QUIET. No beat (the sit is the cut). Breath; blinks Max 2688, Theo 2706 |

**Swap frames (B first on screen):** none

**Reads:** theo sit_bags_34FL_low, max sit_look_34FR: dy, blink; bg snow

### Shot 29   frames 2733-2815   "spare key."   QUIET   camera push 1.0 -> 1.07283 about [540, 900] (5.33 %/s)

| actor | drawing | what |
|---|---|---|
| theo | `hand_key` | his ball hand holding the key on its loop; `hand.reach` 0-1 slides the hand layer to Max's palm and back |
| key | `loop` | the spare key on its tan-and-green rope-cord loop, carried by Theo's hand layer |
| key | `in_palm` **ADD** | ADD: the key lying in Max's palm |
| max | `look_down_key_34F` | looking down at his open hand |
| max | `hand_closed` **ADD** | ADD: his ball hand closed round the key |

| frame | who | what |
|---|---|---|
| 2749 | theo + key + max | QUIET. 'KEY' (S 2762): `hand.reach` 0 -> 1 2749-2761, key in_palm latched 2761, Max hand_closed 2765, the hand withdraws 2773-2785; blink 2743 |

**Swap frames (B first on screen):** 2761 key: loop -> in_palm (contact); 2765 max: look_down_key_34F -> hand_closed (reaction)

**Reads:** theo hand_key reads hand.reach 0-1 (the hand + key layer slides to the palm); key loop -> ADD in_palm (latched); max look_down_key_34F -> ADD hand_closed, dy, blink

### Shot 30   frames 2816-2881   "Max slept on his couch"   QUIET   camera push 1.0 -> 1.05603 about [560, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| max | `asleep_couch_side` | asleep on his side under the blanket (eyes shut: no blink) |
| theo | `lamp_stand_34FL` | behind, at the lamp |

| frame | who | what |
|---|---|---|
| 2816 | both | QUIET. No beat: Max's slow sleep breath 3 px / 150 f; Theo still with breath and one blink 2840 |

**Swap frames (B first on screen):** none

**Reads:** max asleep_couch_side dy; theo lamp_stand_34FL dy, blink; bg lamp glow

### Shot 31   frames 2882-2979   "for three months."   QUIET   camera pull 1.08365 -> 1.0 about [540, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| calendar | `flip1` **ADD** | ADD: one month on |
| calendar | `flip2` **ADD** | ADD: two months on |
| calendar | `flip3` | three months on |
| calendar | `page1` | the wall calendar, first page |
| stack | `short` | a short pile of job printouts |
| stack | `step1` **ADD** | ADD: taller |
| stack | `step2` **ADD** | ADD: taller still |
| stack | `tall` | tall pile |
| max | `table_write_34F_high` | writing at the coffee table; `write` -1..1 = the pen hand layer |

| frame | who | what |
|---|---|---|
| 2908 | calendar + stack + light | QUIET. 'THREE' (S 2909, Editor 2909): flips latched 2908, 2914, 2920 (calendar flip1/flip2/flip3, stack step1/step2/tall); `cycle` 0 -> 3 linear 2902-2926; writing loop; blink 2942 |

**Swap frames (B first on screen):** 2908 calendar: page1 -> flip1 (stage); 2908 stack: short -> step1 (stage); 2914 calendar: flip1 -> flip2 (stage); 2914 stack: step1 -> step2 (stage); 2920 calendar: flip2 -> flip3; 2920 stack: step2 -> tall

**Reads:** calendar page1 -> ADD flip1 -> ADD flip2 -> flip3; stack short -> ADD step1 -> ADD step2 -> tall (latched); max table_write_34F_high reads write -1..1, dy, blink; st['light']['cycle'] 0-3 (day-night by the fraction, the plant grows by floor)

### Shot 32   frames 2980-3100   "Theo drove him to every interview,"   QUIET   camera push 1.0 -> 1.10121 about [560, 700] (5.06 %/s)

| actor | drawing | what |
|---|---|---|
| max | `passenger_tie_34FL` | in the passenger seat in a borrowed tie; `tie.fix` 0-1 = his hand layer straightens the knot |
| theo | `drive_34FR` | driving |

| frame | who | what |
|---|---|---|
| 3050 | max | QUIET. 'IN-ter-view' (S 3061 hedge): `tie.fix` 0 -> 1 3050-3060; buildings slide past (`travel['street']` 0 -> 1 over the shot); blinks Max 3010, Theo 3080 |

**Swap frames (B first on screen):** none

**Reads:** max passenger_tie_34FL reads tie.fix 0-1, dy, blink; theo drive_34FR dy, rot_add, blink; st['travel']['street']

### Shot 33   frames 3101-3203   "and not once did he say,"   QUIET   camera pull 1.08606 -> 1.0 about [540, 700] (5.06 %/s)

| actor | drawing | what |
|---|---|---|
| max | `hand_wallet_offscreen` | his ball hand with the open wallet; `hand.in` 0-1 slides it in from the near right |
| theo | `drive_profile_L` | profile, eyes on the road |

| frame | who | what |
|---|---|---|
| 3121 | max | QUIET. 'ONCE' (S 3132): `hand.in` 0 -> 1 3121-3131; Theo only blinks (3161) and breathes |

**Swap frames (B first on screen):** none

**Reads:** max hand_wallet_offscreen reads hand.in 0-1; theo drive_profile_L dy, blink; bg road

### Shot 34   frames 3204-3285   "you owe me."   QUIET   camera push 1.0 -> 1.07066 about [540, 800] (5.23 %/s)

| actor | drawing | what |
|---|---|---|
| theo | `edge_smile` | his hand and small smile at the edge; `hand.push` 0-1 = the hand layer pushes on after the latch |
| theo | `coffee_give` | his hand pushing the wallet back, the coffee given |
| max | `wallet_lap_34FL_high` | the wallet in his lap |
| max | `coffee_hold` | holding the coffee |

| frame | who | what |
|---|---|---|
| 3222 | theo + max | QUIET. 'OWE' (S 3223; Editor 3216 = the word start, 'you' runs to 3218): coffee_give latched 3222, `hand.push` 0 -> 1 3222-3232; coffee_hold 3225; hold the small smile; blink 3252 |

**Swap frames (B first on screen):** 3222 theo: edge_smile -> coffee_give; 3225 max: wallet_lap_34FL_high -> coffee_hold (reaction)

**Reads:** theo edge_smile -> coffee_give (latched) reads hand.push 0-1; max wallet_lap_34FL_high -> coffee_hold (latched), dy, blink

### Shot 35   frames 3286-3374   "A year later, Max was"   camera pull 1.07483 -> 1.0 about [540, 720] (5.1 %/s)

| actor | drawing | what |
|---|---|---|
| max | `steps_up_34FR_low` | climbing toward the lens in summer gold; `step` saw = 2 climb drawings |

| frame | who | what |
|---|---|---|
| 3286 | max | Plain: climb bob (30 f), `travel['steps']` 0 -> 1; blink 3330 |

**Swap frames (B first on screen):** none

**Reads:** max steps_up_34FR_low reads step (saw), dy, blink; st['travel']['steps']; bg leaves

### Shot 36   frames 3375-3450   "back on his feet, and"   camera push 1.0 -> 1.06626 about [540, 860] (5.3 %/s)

| actor | drawing | what |
|---|---|---|
| max | `door_key_34FL` | turning his key in his own lock |
| max | `door_key_turned` **ADD** | ADD: the key turned, smiling |
| door | `ajar` | ADD (NewFlat): opening |
| door | `open` | swung open |
| door | `shut` | his own door, shut |
| key | `ring_swing` | the rope-loop key on his ring; `swing` deg = its pendulum angle |

| frame | who | what |
|---|---|---|
| 3404 | max + door + light | plain. 'FEET' (S 3411): key turned 3404, door ajar 3407, open 3410 (latched); `warm` 0 -> 1 3410-3424; key pendulum loop; blink 3434 |

**Swap frames (B first on screen):** 3404 max: door_key_34FL -> door_key_turned; 3407 door: shut -> ajar (stage); 3410 door: ajar -> open

**Reads:** max door_key_34FL -> ADD door_key_turned, dy, blink; door shut -> ADD ajar -> open (latched); key ring_swing reads swing deg; st['light']['warm']

### Shot 37   frames 3451-3530   "suddenly, the group chat"   camera push 1.0 -> 1.07003 about [500, 900] (5.32 %/s)

| actor | drawing | what |
|---|---|---|
| phone | `face_down_dust_cobweb` | face down, dust, a cobweb to the fruit bowl; `spider.bob` = the spider's tiny loop |
| max | `coffee_hum_34FR` | behind at the window making coffee, humming |

| frame | who | what |
|---|---|---|
| 3451 | all | G5 set-up, no beat: the phone still, the spider bobs (50 f); Max hums (mid/shut every 8 f), bob 2 px / 40 f; blink 3481 |

**Swap frames (B first on screen):** none

**Reads:** phone face_down_dust_cobweb reads spider.bob; max coffee_hum_34FR reads mouth, dy, blink; bg steam

### Shot 38   frames 3531-3622   "woke up."   camera push 1.0 -> 1.07678 about [540, 700] (5.06 %/s)

| actor | drawing | what |
|---|---|---|
| phone | `hop_cycle_on2` | buzzing in the cobweb: `hop` px = the hop height (keyed every frame: gravity arcs), `buzz` -1..1 a fast 1.5 deg rattle; the hop drawings on twos by `hop` |
| phone | `web_torn` | the web torn through, the spider out on its thread: `spider.drop` 0-1 (t^2), then `spider.swing` |
| max | `mug_34FL` | with his mug, humming |
| max | `turn_look` | head turned to the phone, brows up (latched) |

| frame | who | what |
|---|---|---|
| 3531 | phone | 'WOKE' is the cut (lead 3531/3534; S 3536): the phone is mid-hop at the cut (`hop` keyed every frame: 10 f gravity arcs, 16 px decaying, until 3591) and tears through the web on 3533 (web_torn latched, 1.06 -> 1 by 3539); `spider.drop` t^2 3533-3545, then swings; `buzz` 4 f rattle to 3591 |
| 3547 | max | 'UP' (S 3548): turn_look latched 3547 (1.04 -> 1 by 3553), 15 f after the tear; brows up: no blink |

**Swap frames (B first on screen):** 3533 phone: hop_cycle_on2 -> web_torn [blend 1.06 -> 1 by 3539]; 3547 max: mug_34FL -> turn_look [blend 1.04 -> 1 by 3553]

**Reads:** phone hop_cycle_on2 (reads hop px: pick the hop drawing on twos, squash at hop 0; buzz) -> web_torn reads hop, spider.drop 0-1, spider.swing; max mug_34FL -> turn_look, dy

### Shot 39   frames 3623-3763   "Bro, party Saturday?"   camera push 1.07763 -> 1.19575 about [540, 700] (5.06 %/s)

| actor | drawing | what |
|---|---|---|
| six | `window_hats_grin` | all six crammed in the window in party hats, grinning (from the first frame: the hard cut on 'Bro') |
| six | `blowers_half` **ADD** | ADD: the six blowers half unrolled (latched stage) |
| six | `blowers_out` | six blowers unrolled toward Max |
| selfie | `window_popper_ready` | SELFIE's popper ready; `confetti` 0-1 = the confetti on its drawn paths (gravity) |
| selfie | `popper` | the popper fired |
| max | `mug_turned_34FL` | turned to the window, brows up (no blink: shocked) |

| frame | who | what |
|---|---|---|
| 3623 | six | HARD CUT on 'Bro' (3623, S 3625): all six in the window from the first frame, the same lens as 38 (opens at 38's last scale + one frame of its drift) |
| 3657 | six + selfie | 'PAR-ty' (S 3658): wind-up 3647-3653, blowers_half 3654, blowers_out 3657 (1.06 -> 1 by 3665); 'SAT-ur-day' (S 3677, Editor 3676): popper 3675, `confetti` 0 -> 1 3675-3729 (0.35 t + 0.65 t^2: drawn paths with gravity) |

**Swap frames (B first on screen):** 3654 six: window_hats_grin -> blowers_half (stage); 3657 six: blowers_half -> blowers_out [blend 1.06 -> 1 by 3665]; 3675 selfie: window_popper_ready -> popper [blend 1.04 -> 1 by 3681]

**Reads:** six window_hats_grin -> ADD blowers_half -> blowers_out (latched), dy; selfie window_popper_ready -> popper reads confetti 0-1; max mug_turned_34FL dy

### Shot 40   frames 3764-3852   "Max just smiled,"   camera pull 1.07585 -> 1.0 about [560, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| max | `close_polite_34FR_low` | close, polite |
| max | `smile_half` **ADD** | ADD: the smile starting (lids soften) |
| max | `warm_smile` | the small closed warm smile, cheek marks lifted; `mug.lift` 0-1 = the mug layer lifts toward the window |
| six | `window_soft` | the window party soft behind |

| frame | who | what |
|---|---|---|
| 3798 | max | 'SMILED' (S 3805): smile_half 3798, warm_smile 3804 (latched, no blend, no overshoot); `mug.lift` 0 -> 1 3804-3814; blink 3780 (before the smile) |

**Swap frames (B first on screen):** 3798 max: close_polite_34FR_low -> smile_half (stage); 3804 max: smile_half -> warm_smile

**Reads:** max close_polite_34FR_low -> ADD smile_half -> warm_smile reads mug.lift 0-1, dy, blink; six window_soft dy

### Shot 41   frames 3853-3961   "and called Theo."   camera push 1.0 -> 1.09113 about [540, 700] (5.06 %/s)

| actor | drawing | what |
|---|---|---|
| six | `window_blowers_out_soft` | the six blowers out, soft behind |
| six | `blowers_droop` | the blowers drooped (`droop` 1-6 = how many, left to right); `hat.slide` 0-1 = one hat over BOBA's glasses |
| max | `phone_walk_34FL` | walking toward the lens, the phone at his ear; `step` saw = 2 step drawings |

| frame | who | what |
|---|---|---|
| 3867 | six | 'THE-o' (S 3884, Editor 3883; the lead's 3877 = the word start): blowers_droop latched 3867 with `droop` 1, then 2..6 stepped [3870, 3873, 3876, 3879, 3882] (the last on 3882); `hat.slide` 0 -> 1 in_cubic 3886-3892. The gag is over by 3892, 52 f before the lesson |
| 3906 | max | walk bob 30 f; he talks on the phone from 3906 (flap); blink 3903 |

**Swap frames (B first on screen):** 3867 six: window_blowers_out_soft -> blowers_droop (stage)

**Reads:** six window_blowers_out_soft -> blowers_droop reads droop 1-6 (blowers drooped left to right), hat.slide 0-1; max phone_walk_34FL reads step, dy, mouth, blink

### Shot 43   frames 4098-4151   "Your bad days"   QUIET   camera push 1.0 -> 1.04623 about [530, 800] (5.23 %/s)

| actor | drawing | what |
|---|---|---|
| max | `bench_phone_34FL_high` | alone on the bench (the lens of 16) |

| frame | who | what |
|---|---|---|
| 4098 | tag + max | QUIET. tag_rozer slides in 10 f from the cut (the lead's frame 4098), screen-fixed; opens on 16's framing; blink 4122 |

**Swap frames (B first on screen):** none

**Reads:** max bench_phone_34FL_high dy, blink; tag_rozer through shotutil.tag (slide p); bg snow

### Shot 44   frames 4152-4250   "show you who's real."   QUIET   camera pull 1.08451 -> 1.0 about [540, 760] (5.17 %/s)

| actor | drawing | what |
|---|---|---|
| theo | `ots_rear_right_bench` | over his shoulder (cheek, ear, beanie); `hand.pass` 0-1 = his hand + orange layer passes it over |
| theo | `ots_orange_given` **ADD** | ADD: his hand open, the orange given |
| max | `sit_look_34FL` | beside him, looking at him |
| max | `orange_hold` **ADD** | ADD: holding the orange |

| frame | who | what |
|---|---|---|
| 4186 | theo + max | QUIET. 'REAL' (S 4199, Editor 4197): `hand.pass` 0 -> 1 4186-4196, ots_orange_given latched 4196, orange_hold 4199; blink 4168; tag carried |

**Swap frames (B first on screen):** 4196 theo: ots_rear_right_bench -> ots_orange_given; 4199 max: sit_look_34FL -> orange_hold (reaction)

**Reads:** theo ots_rear_right_bench reads hand.pass 0-1 -> ADD ots_orange_given; max sit_look_34FL -> ADD orange_hold, dy, blink; tag_rozer static

## End card

Frames 5069-5246: the standard UNLEARN card; no beats.

## New drawings (ADD) the beats ask for

- shot 1: max `hang_grin_34FR_low`
- shot 4: rope `frays2`
- shot 4: rope `frays4`
- shot 8: max `pyjamas_wheel_free`
- shot 9: max `cake_carry_34FL`
- shot 10: theo `sleeve_regrip`
- shot 13: door `swing_half`
- shot 14: max `box_sit_photo_down`
- shot 18: bubble `shown`
- shot 21: selfie `mirror_turn_back`
- shot 23: boba `pocket`
- shot 23: gym `pocket`
- shot 23: beats `pocket`
- shot 24: rope `cobweb2`
- shot 24: rope `cobweb1`
- shot 25: branch `swing2`
- shot 25: theo `brace_face_light`
- shot 25: branch `swing1`
- shot 26: theo `ots_regrip`
- shot 29: key `in_palm`
- shot 29: max `hand_closed`
- shot 31: stack `step2`
- shot 31: calendar `flip2`
- shot 31: calendar `flip1`
- shot 31: stack `step1`
- shot 36: max `door_key_turned`
- shot 39: six `blowers_half`
- shot 40: max `smile_half`
- shot 44: theo `ots_orange_given`
- shot 44: max `orange_hold`
- shot 48: max `slip_drop`
- shot 51: theo `haul`
- shot 51: theo `pat_knot`

## Changes from the Director's plan

- Every beat moved from the Director's word-start frames to 1 f before the stressed vowel (the earlier of the hand reading and the Editor's). Vowels later than the Director's frames: 'go' 248 (lead 229 = 'let'), 'heartbreak' HEART 999, 'move' 937, 'winter' 1129, 'job' 1229, 'nothing' 1802, 'wrote' 1972, 'never' 2175, 'came' 2197, 'Theo' 2319, 'owe' 3223, 'woke' 3536, 'smiled' 3805, 'Theo' 3884.
- 3: GYM's exit on 'GO' (245), not 229: 229 is 'let', 6 f after the cut.
- 4: the five exits each on their own frame (327, 340, 354, 370, 386) with their own tuft (ADD frays2, frays4); the rope runs 387-401 and STOPS DEAD on 402 (one frame), Max drop_oh the same frame.
- 6: all six snap on ONE frame (lead), not the Director's 1 f stagger.
- 8: BEATS flops in already holding the mug; Max's hand back on the wheel 4 f later (ADD pyjamas_wheel_free).
- 11: the tissue push arrives on 'break' (1004) because HEART (999) is 17 f after the cut.
- 15: the door click on the t of 'apartment' (1387); the stressed vowel 1383 is 12 f after the cut.
- 18: no zoom and no push (lead): a constant 1.05 frame with a slow tilt for the drift rule.
- 23: the pocket 46 f after the jab (2108), not 8 f (one accent a second, nothing new 30 f after the punch).
- 24: the cobweb stages land 12 f / 6 f before 'never' and complete on it.
- 38: the web tears on 'WOKE' (3533, lead), Max turns on 'UP' (3547).
- 41: the droop ripple is 3 f a blower (not 4) so it starts 14 f after the cut and ends on 'Theo' (3882).
- 51: the lead's pat on 'let' (4809) and haul on 'go' (4825); the key's swing is a damped pendulum keyed every frame.
- 52: Theo's hand on the shoulder is an arm layer (no limb in-between).
- No camera shake anywhere (the 30 px / 30 f warning came from test_timeline.py's own fixture, not from this video).

## Gags: key vs vowel

| shot | gag | actor | word | key (B on screen) | vowel (hand) | vowel (Editor) | early by |
|---|---|---|---|---|---|---|---|
| 1 | G1 | line | rope. | 81 | 84 | 82 | 3 / 1 |
| 2 | G1 | feet | slipped, | 185 | 186 | - | 1 |
| 3 | G1 | gym | go, | 245 | 248 | 246 | 3 / 1 |
| 3 | G1 | rope | go, | 245 | 248 | 246 | 3 / 1 |
| 4 | G1 | selfie |  | 328 | - | - | (no word: free) |
| 4 | G1 | suit | by | 340 | 341 | - | 1 |
| 4 | G1 | boba | one. | 354 | 355 | - | 1 |
| 4 | G1 | gamer |  | 370 | - | - | (no word: free) |
| 4 | G1 | beats |  | 386 | - | - | (no word: free) |
| 4 | G1 | max |  | 402 | - | - | (no word: free) |
| 6 | G2 | six | bill. | 562 | 563 | - | 1 |
| 6 | G2 | folder | bill. | 562 | 563 | - | 1 |
| 7 | G3b | car | picked | 661 | 662 | - | 1 |
| 8 | G3b | beats | a.m. | 720 | 721 | - | 1 |
| 22 | G4 | gym | wrote, | 1971 | 1972 | - | 1 |
| 23 | G4 | gym | bro. | 2062 | 2063 | - | 1 |
| 23 | G4 | beats | bro. | 2062 | 2063 | - | 1 |
| 23 | G4 | boba | bro. | 2062 | 2063 | - | 1 |
| 24 | G4 | rope | never | 2172 | 2175 | 2172 | 3 / 0 |
| 24 | G4 | ducklings | came. | 2196 | 2197 | - | 1 |
| 38 | G5 | phone | woke | 3533 | 3536 | 3534 | 3 / 1 |
| 38 | G5 | max | up. | 3547 | 3548 | - | 1 |
| 39 | G5 | six | party | 3657 | 3658 | - | 1 |
| 39 | G5 | selfie | Saturday? | 3675 | 3677 | 3676 | 2 / 1 |
| 40 | G6b | max | smiled, | 3804 | 3805 | - | 1 |
| 41 | G6b | six | Theo. | 3882 | 3884 | 3883 | 2 / 1 |

## Stress table (beat words)

| word | text | word starts | S (stressed vowel) | Editor vowel | how read |
|---|---|---|---|---|---|
| 5 | rope. | 81 | 84 | 82 | ROPE: 'the' to 80, r 81-83, o 84 (Editor 82) |
| 9 | slipped, | 173 | 186 | - | SLIPPED: s 173-184, l 185, i 186 |
| 12 | go, | 245 | 248 | 246 | GO: g closure 241-246, burst 247, o 248 (Editor 246) |
| 14 | by | 339 | 341 | - | BY: b closure 337-339, burst 340, ai 341 |
| 15 | one. | 348 | 355 | - | ONE: voiced from 'by'; w dip 352-354, o 355 (nucleus 356.5) |
| 24 | bill. | 560 | 563 | - | BILL: b closure 559-561, burst 562, i 563 |
| 28 | picked | 657 | 662 | - | PICKED: p burst 659, aspiration 660-661, i 662 |
| 33 | a.m. | 720 | 721 | - | a.m.: hedge: voiced flat from 'four' 716-733, no edge; 'ay' put at 721 (the Director's vowel), the loudest nucleus 'EM' 729.5 |
| 40 | birthday, | 857 | 866 | - | BIRTH-day: 'every' to 859, b closure 860-864, burst 865, ir 866 |
| 42 | move, | 929 | 937 | - | MOVE: hedge: voiced flat from 'every' 925-947; m to 936, oo 937 (onset of the loudest nucleus) |
| 47 | winter, | 1124 | 1129 | - | WIN-ter: hedge: voiced from 'one'; w 1125-1128, i 1129 |
| 51 | job. | 1225 | 1229 | 1226 | JOB: j 1226-1228, o 1229 (Editor 1226) |
| 56 | lost | 1345 | 1348 | - | LOST: hedge: voiced from 'he'; l 1346-1347, o 1348 |
| 58 | apartment. | 1371 | 1383 | 1371 | a-PART-ment: a 1372, p 1373-1377, burst 1378, aspiration 1379-1382, ar 1383, t closure 1388-1390 (the Director's click 1388) |
| 65 | group | 1524 | 1528 | - | GROUP: g closure 1524-1527, r-u 1528 |
| 67 | I'm | 1592 | 1595 | - | I'M: ai 1595 (3 f after the cut 1592) |
| 72 | read | 1752 | 1753 | - | READ: r 1752, ee 1753 |
| 76 | nothing. | 1799 | 1802 | 1799 | NOTH-ing: n 1799-1801, o 1802 (Editor 1799 = the word start) |
| 80 | heart. | 1895 | 1902 | 1901 | HEART: h 1896-1901, a 1902 (Editor 1901) |
| 83 | wrote, | 1967 | 1972 | - | WROTE: r 1969-1971, o 1972 |
| 88 | bro. | 2060 | 2063 | - | BRO: b closure 2060, burst 2061, r 2062, o 2063 |
| 90 | never | 2170 | 2175 | 2172 | NEV-er: n 2172-2174, e 2175 (Editor 2172) |
| 91 | came. | 2190 | 2197 | - | CAME: k 2191-2195, a 2197 |
| 94 | Theo, | 2309 | 2319 | 2318 | THE-o: th 2309-2318, ee 2319 (Editor 2318) |
| 96 | quiet | 2367 | 2369 | - | QUI-et: k burst 2367, w 2368, ai 2369 |
| 102 | forgot | 2477 | 2493 | - | for-GOT: f 2478-2486, fer 2487-2491, g closure 2492, o 2493 |
| 110 | night | 2640 | 2641 | 2640 | NIGHT: hedge: voiced from 'same'; n to 2640, ai 2641 (Editor 2640) |
| 116 | key. | 2756 | 2762 | - | KEY: k 2756-2761, ee 2762 |
| 123 | three | 2899 | 2909 | 2909 | THREE: th 2899-2908, ee 2909 (Editor 2909) |
| 130 | interview, | 3060 | 3061 | - | IN-ter-view: hedge: voiced from 'every'; i 3061 |
| 133 | once | 3122 | 3132 | - | ONCE: w 3122-3131, o 3132 |
| 138 | owe | 3216 | 3223 | 3216 | OWE: 'you' to 3218, glottal stop 3219-3222, o 3223 (Editor 3216 = the word start) |
| 148 | feet, | 3404 | 3411 | - | FEET: f 3402-3410, ee 3411 |
| 154 | woke | 3531 | 3536 | 3534 | WOKE: w 3531-3535, o 3536 (Editor 3534; the cut 3531 is the word start) |
| 155 | up. | 3548 | 3548 | - | UP: u 3548 |
| 157 | party | 3655 | 3658 | - | PAR-ty: p closure to 3656, burst 3657, a 3658 |
| 158 | Saturday? | 3672 | 3677 | 3676 | SAT-ur-day: s 3671-3676, a 3677 (Editor 3676) |
| 161 | smiled, | 3794 | 3805 | - | SMILED: s 3793-3802, m 3803-3804, ai 3805 |
| 164 | Theo. | 3877 | 3884 | 3883 | THE-o: th 3877-3883, ee 3884 (Editor 3883) |
| 171 | fun. | 4050 | 4057 | 4056 | FUN: f 4048-4056, u 4057 (Editor 4056) |
| 178 | real. | 4192 | 4199 | 4197 | REAL: r 4194-4198, ee 4199 (Editor 4197) |
| 182 | hold | 4301 | 4303 | - | HOLD: hedge: voiced from 'only'; o 4303 |
| 188 | safe. | 4390 | 4403 | 4390 | SAFE: s 4392-4402, ei 4403 (Editor 4390 = the word start) |
| 193 | holds | 4499 | 4509 | - | HOLDS: h 4499-4508, o 4509 |
| 197 | falling. | 4551 | 4561 | 4560 | FALL-ing: f 4550-4560, aw 4561 (Editor 4560) |
| 205 | one | 4744 | 4747 | - | ONE: voiced from 'need'; w dip 4745-4746, o 4747 |
| 208 | let | 4808 | 4810 | - | LET: l 4808-4809, e 4810 |
| 209 | go. | 4822 | 4826 | - | GO: g closure 4817-4823, burst 4824, o 4826 |
| 213 | rope | 4925 | 4927 | - | ROPE: r 4925-4926, o 4927 |
| 220 | comments. | 5016 | 5023 | 5022 | COM-ments: k closure 5018-5019, burst 5020, aspiration 5021-5022, o 5023 (Editor 5022) |

## Landing check (through build/timeline.py)

| shot | word | S | Editor | rule | planned | shown | window | gag | what |
|---|---|---|---|---|---|---|---|---|---|
| 1 | rope. | 84 | 82 | gag | 81 | 81 | 81-82 | G1 | G1 set-up: the whole line heaves back on 'ROPE' (wind-up 6 f sinking 4 px, latch, blend 1.06 -> 1 over 8 f) |
| 1 | rope. | 84 | 82 | react | 84 | 84 | 82-85 |  | Max's grin widens (3 f after the heave) |
| 2 | slipped, | 186 |  | gag | 185 | 185 | 183-186 | G1 | G1: the trainers skid off the bank face on 'SLIPPED' (latch, 1.06 -> 1 over 8 f); the mud clump starts falling the same frame |
| 2 | slipped, | 186 |  | react | 188 | 188 | 186-189 |  | the duck looks up (3 f after the skid, small settle) |
| 3 | go, | 248 | 246 | gag | 245 | 245 | 245-246 | G1 | G1: GYM lets go on 'GO' (wind-up 6 f, latch, 1.06 -> 1 over 8 f) to shake his shaker |
| 3 | go, | 248 | 246 | gag | 245 | 245 | 245-246 | G1 | the first fray tuft bursts on the same frame (latched); the rope slides 8 px (out_cubic 8 f) |
| 4 |  | None |  | free | 328 | 328 | 327-329 | G1 | G1 ripple: SELFIE lets go (latch, 1.06 -> 1 over 6 f) with the excuse prop up; a tuft on the rope the same frame |
| 4 | by | 341 |  | gag | 340 | 340 | 338-341 | G1 | G1 ripple: SUIT lets go (latch, 1.06 -> 1 over 6 f) with the excuse prop up; a tuft on the rope the same frame |
| 4 | one. | 355 |  | gag | 354 | 354 | 352-355 | G1 | G1 ripple: BOBA lets go (latch, 1.06 -> 1 over 6 f) with the excuse prop up; a tuft on the rope the same frame |
| 4 |  | None |  | free | 370 | 370 | 369-371 | G1 | G1 ripple: GAMER lets go (latch, 1.06 -> 1 over 6 f) with the excuse prop up; a tuft on the rope the same frame |
| 4 |  | None |  | free | 386 | 386 | 385-387 | G1 | G1 ripple: BEATS lets go (latch, 1.06 -> 1 over 6 f) with the excuse prop up; a tuft on the rope the same frame |
| 4 |  | None |  | free | 402 | 402 | 401-403 | G1 | G1: the rope STOPS DEAD in one frame (no overshoot, no settle: the joke is the snap); Max on drop_oh, 20 px lower, 'oh' |
| 6 | bill. | 563 |  | gag | 562 | 562 | 560-563 | G2 | G2: the folder lands and all six snap into their excuse poses on the SAME frame (wind-up 6 f, latch, 1.06 -> 1 over 8 f) |
| 6 | bill. | 563 |  | gag | 562 | 562 | 560-563 | G2 | the folder lands (contact, no bounce) |
| 7 | picked | 662 |  | gag | 661 | 661 | 659-662 | G3b | G3b set-up: the car glides in from the right and stops on 'PICKED' (out_cubic 12 f), a 3 px suspension dip |
| 8 | a.m. | 721 |  | gag | 720 | 720 | 718-721 | G3b | G3b: BEATS flops into the passenger seat on 'a.m.' (latched entrance, 1.04 -> 1 over 4 f), already holding the mug |
| 8 | a.m. | 721 |  | react | 724 | 724 | 721-724 |  | Max lets go of the mug (4 f after) |
| 9 | birthday, | 866 |  | beat | 865 | 865 | 863-866 |  | Max arrives with the lit cake on 'BIRTH-day' (slide 24 f out_cubic, no overshoot); the candle glow arrives with him |
| 10 | move, | 937 |  | beat | 936 | 936 | 934-937 |  | Max heaves the sofa up one step (latched, a 4 px lift settling in 6 f) |
| 10 | move, | 937 |  | react | 939 | 939 | 937-940 |  | the green sleeve's hand shifts its grip (3 f after) |
| 11 |  | None |  | free | 1004 | 1004 | 1003-1005 |  | the green-sleeved hand slides the tissue box in from the left edge (12 f out_cubic) arriving on 'break' (1005) |
| 12 | winter, | 1129 |  | beat | 1128 | 1128 | 1126-1129 |  | the light starts to go from late warm to blue-grey (20 f) and the snow thickens (40 f) |
| 13 | job. | 1229 | 1226 | beat | 1226 | 1226 | 1226-1226 |  | the glass door swings shut (open -> swing_half 6 f before -> shut on the vowel, latched); the lobby light goes out (12 f) |
| 14 | lost | 1348 |  | beat | 1347 | 1347 | 1345-1348 |  | he lays the photo face down into the box (forearm layer eased 12 f, at rest latched on the vowel); the light patch reaches night blue |
| 15 |  | None |  | free | 1387 | 1387 | 1386-1388 |  | the door clicks shut (latched) on the t of a-PAR-tment (S 1383 is 12 f after the cut); the hall light goes (12 f) |
| 17 | group | 1528 |  | beat | 1527 | 1527 | 1525-1528 |  | his thumb taps the screen once (5 f down, 6 f up); the glow pulses (4 f up, 12 f down) |
| 18 |  | None |  | free | 1620 | 1620 | 1619-1621 |  | ONE plain bubble eases up from behind the phone and rests (12 f in_out, no pop, no bounce); then nothing new |
| 19 | read | 1753 |  | beat | 1752 | 1752 | 1750-1753 |  | the watch lights and the glance icon arrives on 'READ' (10 f in_out); his eyes flick down 2 f after and back 10 f later (pupil slides) |
| 20 | nothing. | 1802 | 1799 | beat | 1799 | 1799 | 1799-1799 |  | she turns the phone face down with one ball hand (latched); eyes to the phone 3 f before, back to the console after |
| 21 | heart. | 1902 | 1901 | beat | 1900 | 1900 | 1899-1901 |  | one tap; the small heart floats up and arrives on 'HEART' (10 f in_out), fades 12 f later |
| 21 | heart. | 1902 | 1901 | free | 1911 | 1911 | 1910-1912 |  | she turns back to her reflection (latched head drawing, 11 f after) |
| 22 | wrote, | 1972 |  | gag | 1971 | 1971 | 1969-1972 | G4 | G4 set-up: the curl reaches its top and the phone thumb jabs once without a look (3 f out_cubic) |
| 23 | bro. | 2063 |  | gag | 2062 | 2062 | 2060-2063 | G4 | G4: GYM jabs send on 'BRO' (the same frame in all three panels; wind-up 6 f, latch, 1.06 -> 1 over 8 f) |
| 23 |  | None |  | free | 2108 | 2108 | 2107-2109 |  | GYM pockets the phone (synced, 46 f after the jab) |
| 23 | bro. | 2063 |  | gag | 2062 | 2062 | 2060-2063 | G4 | G4: BEATS jabs send on 'BRO' (the same frame in all three panels; wind-up 6 f, latch, 1.06 -> 1 over 8 f) |
| 23 |  | None |  | free | 2108 | 2108 | 2107-2109 |  | BEATS pockets the phone (synced, 46 f after the jab) |
| 23 | bro. | 2063 |  | gag | 2062 | 2062 | 2060-2063 | G4 | G4: BOBA jabs send on 'BRO' (the same frame in all three panels; wind-up 6 f, latch, 1.06 -> 1 over 8 f) |
| 23 |  | None |  | free | 2108 | 2108 | 2107-2109 |  | BOBA pockets the phone (synced, 46 f after the jab) |
| 24 | never | 2175 | 2172 | gag | 2172 | 2172 | 2172-2172 | G4 | G4 payoff: the cobwebs complete on 'NEV-er' (stages latched 12 f and 6 f before); the light swings once (30 f); snow begins |
| 24 | came. | 2197 |  | gag | 2196 | 2196 | 2194-2197 | G4 | three ducklings paddle in (latched entrance, 1.04 -> 1 over 6 f) and look up at Max on 'CAME' |
| 25 | Theo, | 2319 | 2318 | beat | 2317 | 2317 | 2316-2318 |  | the willow branch swings aside (3 latched drawings, 4 f apart) and the gold light finds his face (14 f) |
| 25 | quiet | 2369 |  | beat | 2368 | 2368 | 2366-2369 |  | he turns his face a little into the light (a 3 px eased lift 12 f, then the latched drawing; no overshoot) |
| 26 | forgot | 2493 |  | beat | 2492 | 2492 | 2490-2493 |  | he resets his grip once (latched hand drawing); the snow slides off the rope (in_cubic 16 f) |
| 27 | night | 2641 | 2640 | beat | 2639 | 2639 | 2638-2640 |  | THEO is there at the right edge (latched entrance, whole, no slide) |
| 27 | night | 2641 | 2640 | react | 2642 | 2642 | 2640-2643 |  | Max's head lifts toward him (latched, 3 f after) |
| 29 | key. | 2762 |  | beat | 2761 | 2761 | 2759-2762 |  | Theo's hand sets the key into Max's palm (12 f in_out) and withdraws 12 f later |
| 29 | key. | 2762 |  | react | 2765 | 2765 | 2762-2765 |  | Max's hand closes round the key (latched, 4 f after) |
| 31 | three | 2909 | 2909 | beat | 2908 | 2908 | 2906-2909 |  | the first of three calendar flips lands on 'THREE' (latched, 6 f apart), the stack grows in step, the window goes day-night three times |
| 32 | interview, | 3061 |  | beat | 3060 | 3060 | 3058-3061 |  | Max straightens his borrowed tie (hand layer, 10 f in_out) as an office building slides past |
| 33 | once | 3132 |  | beat | 3131 | 3131 | 3129-3132 |  | Max's hand with the open wallet comes in from the near right (10 f in_out) |
| 34 | owe | 3223 | 3216 | beat | 3222 | 3222 | 3220-3223 |  | Theo's hand pushes the wallet back and gives the coffee (latched hand drawing, a 10 f eased follow-through) |
| 34 | owe | 3223 | 3216 | react | 3225 | 3225 | 3223-3226 |  | Max holds the coffee (latched, 3 f after) |
| 36 |  | None |  | free | 3404 | 3404 | 3403-3405 |  | the key turns (latched, 6 f before the door: the lead-in, the door is the beat) |
| 36 | feet, | 3411 |  | beat | 3410 | 3410 | 3408-3411 |  | the door swings open (ajar 3 f before, open on the vowel, latched); warm light across his face (14 f) |
| 38 | woke | 3536 | 3534 | gag | 3533 | 3533 | 3533-3534 | G5 | G5: the phone hops THROUGH its cobweb on 'WOKE' (latched, 1.06 -> 1 over 6 f; hopping across the cut), the spider drops |
| 38 | up. | 3548 |  | gag | 3547 | 3547 | 3545-3548 | G5 | Max's head turns to it on 'UP' (latched, 1.04 -> 1 over 6 f) |
| 39 | party | 3658 |  | gag | 3657 | 3657 | 3655-3658 | G5 | G5: six blowers unroll in sync, landed on 'PAR-ty' (half 3 f before, out on L; 1.06 -> 1 over 8 f) |
| 39 | Saturday? | 3677 | 3676 | gag | 3675 | 3675 | 3674-3676 | G5 | G5: SELFIE fires the confetti popper on 'SAT-ur-day' (1.04 -> 1 over 6 f); confetti falls 54 f |
| 40 | smiled, | 3805 |  | gag | 3804 | 3804 | 3802-3805 | G6b | G6b set-up: the small warm smile lands on 'SMILED' (smile_half 6 f before, warm_smile on L, latched, no overshoot); the mug lifts 10 f |
| 41 | Theo. | 3884 | 3883 | gag | 3882 | 3882 | 3881-3883 | G6b | G6b: the six blowers droop in a ripple left to right, 3 f apart, the last one landing on 'THE-o'; one hat slides over BOBA's glasses |
| 42 | fun. | 4057 | 4056 | beat | 4055 | 4055 | 4054-4056 |  | the candles go out in a puff (4 f) and the table cheers on 'FUN' (latched, no overshoot) |
| 43 |  | None |  | free | 4108 | 4108 | 4107-4109 |  | source tag 'Rözer et al., 2020' slides in from the left edge (10 f, out_cubic) from the lead's frame 4098 |
| 44 | real. | 4199 | 4197 | beat | 4196 | 4196 | 4196-4197 |  | Theo's hand passes Max an orange (hand layer 10 f in_out, then the latched open hand); Max takes it 3 f after |
| 44 | real. | 4199 | 4197 | react | 4199 | 4199 | 4197-4200 |  | Max holds the orange (latched) |
| 45 | hold | 4303 |  | beat | 4302 | 4302 | 4300-4303 |  | the six lift the slack rope a little together (12 f in_out), smiling for a photo |
| 46 | safe. | 4403 | 4390 | beat | 4402 | 4402 | 4400-4403 |  | Max lifts his hand to shade his eyes (arm layer 10 f in_out) |
| 47 | holds | 4509 |  | beat | 4508 | 4508 | 4506-4509 |  | the rope comes taut (8 f) and he sets his heels and leans back (eased 4 px, then the latched brace, no snap) |
| 48 | falling. | 4561 | 4560 | beat | 4559 | 4559 | 4558-4560 |  | the drop: one rigid drawing 40 px down in 6 f (t^2), the rope catches him on 'FALL-ing' (caught, no settle); the duck looks up 4 f after |
| 48 | falling. | 4561 | 4560 | react | 4563 | 4563 | 4560-4563 |  | the duck looks up (latched) |
| 49 |  | None |  | free | 4626 | 4626 | 4625-4627 |  | source tag 'Dunbar, 2018' slides in from the left edge (10 f, out_cubic) from the lead's frame 4616 |
| 50 | one | 4747 |  | beat | 4746 | 4746 | 4744-4747 |  | he plants his boots and leans back (latched, no overshoot) |
| 51 | let | 4810 |  | beat | 4809 | 4809 | 4807-4810 |  | on 'LET' Theo pats the knot (latched, no overshoot) |
| 51 | go. | 4826 |  | beat | 4825 | 4825 | 4823-4826 |  | on 'GO' he hauls once and the knot cinches (latched, no overshoot); the key starts its pendulum |
| 51 | go. | 4826 |  | beat | 4825 | 4825 | 4823-4826 |  | the knot cinches |
| 52 | rope | 4927 |  | beat | 4926 | 4926 | 4924-4927 |  | Max lifts the rope's end toward the lens (arm layer 12 f in_out, no overshoot) |
| 52 | comments. | 5023 | 5022 | beat | 5021 | 5021 | 5020-5022 |  | Theo's hand rests on Max's shoulder (arm layer 12 f in_out); both hold to the card |
