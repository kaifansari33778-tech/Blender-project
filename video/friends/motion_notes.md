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
