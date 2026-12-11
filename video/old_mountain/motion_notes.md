# old_mountain: motion notes for the Choreographer (from the Director)

Director, 2026-12-11, written by `work/director_shotlist_full.py` from `shotlist_full.json`. You write `beats_full.json` (read by `build/timeline.py` through MOUNTAIN_BEATS; format: video/musashi/beats_spec.md section M; model: video/dog_farmer/beats_full.json) and your own motion notes for the Artists. Global frames at 60 fps; voice v3 locked (6121 frames, end card from 5935).

## Rules for this video

- Hard cuts only; no whips, spins or shakes (lead, crab lesson).
- Pose, hand and face changes are drawing swaps (2 f) with a small overshoot and a 4-8 f settle in the comic stretch (1-4, 21-23, 31-46); sincere and quiet shots ease 12-14 f with NO overshoot.
- Latch every swap: once the new drawing lands it holds on every frame (dog_farmer: no one-frame pop-backs); run shotutil.pop_scan before the join.
- Falling or rolling bodies and props travel on paths drawn frame by frame (the fall over the stone 2, the roll 3 and 40, the jupan falling onto his chest 4, the flying quilt 37, the montage rolls 42-44); never a jump to the resting place.
- G3 (21-23) is deadpan: only the one hand moves (2 f swap, 10 f back), blinks every 3 s, breathing; light and dust drift; the camera is locked.
- Jokes land 1 frame after the stressed word (off=+1, lead); light changes ease 14-30 f in linear light, keeping 45 %+ of the start brightness (no flash).
- Holds stay alive: breathing 2-3 px over 120-150 f, blinks of 3 f (never on shocked faces), drifting dust, grass and cloth strips; at most 21 % fully still frames per shot.
- Nothing new starts in the last 24 frames before a cut, or in the first 15 after it.

## The beats and frames, shot by shot

Every beat below is already anchored to its word in words.json (index i) and placed at word frame + offset; joke beats are +1 (the lead's rule). Window per shot: no beat in the first 15 f after the cut or the last 24 f before the next cut (the generator checks it). `set` = the drawing the Artist swaps to on that beat; you own the frames either side (wind-up, overshoot, settle).

### Shot 1  f0-86 (1.45 s)  LOW THREE-QUARTER ON THE PATH, the old man walking up toward the lens chest-up, big front left; the ONE stone in the empty path mid-ground right; the smooth slope behind

- Words: "An old man tripped on a"
- Camera: push 1.00 -> 1.05 about [560, 820] (slow push in toward the stone, about 3.4 % a second)
- Actors at the cut: old = `walk_hum_34FR_low` (chest-up front left); stone = `in_path`; stick = `in_hand`; jupan = `in_sash`
- **f53** (i4 'tripped' f52 +1) [swap] his toe catches: 2 f swap to the trip drawing (pitched forward, hands out, mouth 'o'), the stick leaves his hand on an arc drawn frame by frame; held  -> set old=`trip_34FR_low`
- Overlay `tag_folk` (source_tag 'A Korean folktale'): in at f0, on from frame 0, no slide
- Notes: The walk is a gentle bob on twos (body 4 px), the stick swings; the trip is one held drawing with the stick on its arc; nothing starts in the last 15 f.


### Shot 2  f87-151 (1.08 s)  GROUND LEVEL AT THE STONE: the stone huge in the near foreground, the old man's rigid falling body pitching over it toward the lens, the jupan flying out of his sash

- Words: "stone and"
- Camera: pull 1.05 -> 1.00 about [540, 900] (slow pull back while the body travels)
- Actors at the cut: old = `fall_rigid_34F` (travels on a drawn path, frame by frame); stone = `near_ground`; jupan = `tipping_out`; stick = `cartwheel`
- no beat: the picture is complete at the cut
- Overlay `tag_folk` (source_tag 'A Korean folktale'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: The falling drawing travels down-right on an eased arc (drawn frame by frame, no tween of the pose), the jupan slides out and tumbles separately, the stick turns; no beat.


### Shot 3  f152-287 (2.27 s)  HIGH ON THE FALL LINE, looking down the slope as he log-rolls toward the lens: the long slope above him, the stick cartwheeling beside, the jupan bouncing after and overtaking him

- Words: "rolled down a grassy hill."
- Camera: push 1.00 -> 1.06 about [540, 820] (push in with the roll)
- Actors at the cut: old = `roll_cycle_4_on2` (the roll cycle); stick = `cartwheel`; jupan = `bouncing`
- **f205** (i12 'grassy' f204 +1) [move] the jupan, bouncing on its own drawn path, overtakes him on the left
- Overlay `tag_folk` (source_tag 'A Korean folktale'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Roll cycle 4 drawings on twos; the body travels down the frame on a drawn path; the jupan and the stick have their own drawn paths; the tag fades out at f261 (10 f).


### Shot 4  f288-428 (2.35 s)  TOP-DOWN LOCKED COMPOSITION on the grass at the foot of the slope (TOPDOWN_LOCK): he lies flat on his back, arms out, dazed; a beat later the jupan drops onto his chest

- Words: "He landed flat on his back,"
- Camera: locked 1.00 -> 1.00 about [540, 800] (locked (the composition is the joke; it must match 21-23 and 45 exactly))
- Actors at the cut: old = `flat_back_swirl` (TOPDOWN_LOCK); stick = `lying`; jupan = `falling`
- **f381** (i19 'back,' f367 +14) [move] the jupan lands flat on his chest (falls on a drawn path from above the frame, lands with 2 drawn ink ticks, beads slide to one side); 8 f later his eye dots roll down to it  -> set jupan=`landed_chest`, old=`flat_back_eyes_down`
- Notes: He lands at the cut (already flat); swirl eyes 2-drawing cycle; the jupan falls frame by frame on its path and lands on 'back' + 14 with a 4 f settle; his eyes follow 8 f later; then hold.


### Shot 5  f429-513 (1.42 s)  LOW THREE-QUARTER AT THE FOOT OF THE SLOPE: he sits up in the grass, dazed, the jupan in his lap; the slope rising behind him to the stone

- Words: "and when he sat up, his"
- Camera: pull 1.05 -> 1.00 about [560, 760] (slow pull back)
- Actors at the cut: old = `sit_dazed_34FL` (chest-up); jupan = `lap`
- **f464** (i24 'up,' f463 +1) [swap] he turns and looks back up the slope at the stone (2 f swap, held)  -> set old=`sit_lookback_34R`
- Notes: Quiet: one swap, no overshoot; breathing only.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 6  f514-647 (2.23 s)  CLOSE ON HIS FACE, slightly high: the pink cheek ovals drain on 'white' while a cloud's shadow crosses him and the warm light cools

- Words: "face went white."
- Camera: push 1.00 -> 1.04 about [540, 660] (slow push in, about 2 % a second)
- Actors at the cut: old = `close_pink_34FR` (close)
- **f561** (i28 'white.' f553 +8) [light] on the vowel of 'white': the cheek ovals drain over 14 f, the brows lift, the mouth goes small; the cloud shadow cools the light over 20 f (linear light, kept above 45 % of the start)  -> set old=`close_white_34FR`
- Notes: One slow change: the drain eases 14 f, no overshoot; hold still through the 1.1 s beat after 'white' (breathing only).
- Quiet: yes (no bounce, no pop, no gag)

### Shot 7  f648-749 (1.70 s)  AT THE STREAM, two grandmothers big in the foreground at the washing stones; up the slope behind them the old man walks down small and dazed; straight

- Words: "Everyone in his village knew the"
- Camera: pull 1.04 -> 1.00 about [540, 700] (slow pull back)
- Actors at the cut: grandma_a = `kneel_bat_34FL`; grandma_b = `wring_profile`; old = `walk_down_small` (up the slope)
- no beat: the picture is complete at the cut
- Notes: Quiet: grandmother B's wringing loops slowly; the old man walks on twos.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 8  f750-841 (1.53 s)  LOW AT THE CREST: the seonangdang cairn and the cloth-tied tree, drawn straight; the jige farmer adds one stone to the cairn and bows his head

- Words: "rule of this hill."
- Camera: push 1.00 -> 1.04 about [520, 700] (slow push in)
- Actors at the cut: jige_farmer = `place_stone_34FR`; cairn = `straight`
- **f791** (i38 'hill.' f790 +1) [swap] the stone set, he bows his head a little, eyes closed (eased 12 f, no overshoot)  -> set jige_farmer=`bow_34FR`
- Notes: Quiet: the cloth strips stir on a slow loop; one eased bow.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 9  f842-923 (1.37 s)  REVERSE OF 2, FROM UP THE SLOPE: the stone big in the near foreground, the old man beyond it sitting in the grass, staring at it

- Words: "Fall on it once,"
- Camera: pull 1.04 -> 1.00 about [600, 760] (slow pull back)
- Actors at the cut: stone = `near_left`; old = `sit_stare_34FL` (mid-ground)
- no beat: the picture is complete at the cut
- Notes: Quiet: breathing only; a grass sway loop.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 10  f924-1022 (1.65 s)  CLOSE IN THE HILL'S COOL SHADOW: his face above the jupan held in both ball hands; on 'three' he pushes three year beads up

- Words: "and you have only three years"
- Camera: push 1.00 -> 1.04 about [540, 900] (slow push in)
- Actors at the cut: old = `close_hold_jupan_34FL`; jupan = `held_y0`
- **f965** (i47 'three' f964 +1) [move] one ball hand pushes THREE year beads up the rod (one eased 12 f sweep, no clack overshoot)  -> set jupan=`y3`
- Notes: One eased sweep on 'three'; hold.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 11  f1023-1114 (1.53 s)  HIGH AT THE FOOT: the old man sitting alone in the grass, chest-up, as the hill's long shadow slides over him

- Words: "left to live."
- Camera: pull 1.03 -> 1.00 about [560, 800] (slow pull back)
- Actors at the cut: old = `sit_bowed_34FR_high`
- **f1045** (i51 'live.' f1044 +1) [light] the hill's shadow reaches and covers him (eased 20 f; linear light, 45 %+ of the start brightness)
- Notes: Quiet: one light move; breathing.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 12  f1115-1231 (1.95 s)  TRACKING BACKWARD DOWN THE VILLAGE LANE AT BLUE DUSK, slightly low: the old man walks toward the lens shaking, the stick trembling; the jangseung pair behind him at the village entrance, straight

- Words: "He walked home shaking."
- Camera: push 1.00 -> 1.04 about [500, 760] (track back with him, a slight push in)
- Actors at the cut: old = `walk_shaking_34FL`; jangseung = `pair_far` (straight)
- **f1175** (i55 'shaking.' f1161 +14) [swap] he glances back over his shoulder at the hill (2 f swap, held)  -> set old=`walk_lookback_34R`
- Notes: Quiet walk on twos; the stick shiver is a slow 2-drawing cycle on threes; one swap.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 13  f1232-1322 (1.52 s)  FLOOR LEVEL IN HIS ROOM, side-on three-quarter: he lies down on the yo and pulls the persimmon quilt up to his chin

- Words: "He climbed into bed,"
- Camera: pull 1.04 -> 1.00 about [560, 800] (slow pull back)
- Actors at the cut: old = `lie_down_34FR`; quilt = `on`
- **f1273** (i59 'bed,' f1272 +1) [move] he pulls the quilt up to his chin (eased 12 f)  -> set old=`lie_quilt_chin_34FR`
- Notes: Quiet: one eased pull; breathing.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 14  f1323-1419 (1.62 s)  LOW AT THE DOORSILL: his straw sandals paired on the step stone in the near foreground, the room beyond, him lying under the quilt with his eyes open; the light goes from day to dusk

- Words: "and he didn't get up."
- Camera: push 1.00 -> 1.04 about [600, 780] (slow push in)
- Actors at the cut: old = `lie_eyes_open_34FL`; sandals = `paired_step`
- **f1341** (i62 'didn't' f1340 +1) [light] the light through the door falls from grey day to blue dusk (eased 20 f)
- Notes: Quiet: one light change; breathing.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 15  f1420-1500 (1.35 s)  LOW AT THE SOBAN: a bowl of rice porridge steaming in the near foreground; beyond it his face on the pillow, turned away to the wall

- Words: "He stopped eating."
- Camera: pull 1.03 -> 1.00 about [540, 860] (slow pull back)
- Actors at the cut: old = `lie_turned_away_34RL`; soban = `porridge_steam`
- no beat: the picture is complete at the cut
- Notes: Quiet: only the steam rises (slow loop).
- Quiet: yes (no bounce, no pop, no gag)

### Shot 16  f1501-1590 (1.50 s)  OVER THE SON'S SHOULDER, his cheek low in the near left corner, talking; the old man's face on the pillow beyond, lips shut

- Words: "He stopped talking."
- Camera: push 1.00 -> 1.03 about [620, 700] (slow push in)
- Actors at the cut: old = `lie_closed_mouth_34FL`; son = `ots_talk` (near corner)
- **f1528** (i70 'talking.' f1527 +1) [swap] the son's mouth stops and he waits (2 f swap, no overshoot)  -> set son=`ots_wait`
- Notes: Quiet: the son's mouth flaps on threes, then the swap; the old man does not blink.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 17  f1591-1702 (1.87 s)  HIGH OVER THE MAT: the son, the daughter-in-law and the little granddaughter kneel around the old man on the warm side of the room; on 'begged' they lean in

- Words: "His family begged him."
- Camera: pull 1.04 -> 1.00 about [540, 800] (slow pull back)
- Actors at the cut: old = `lie_faceup_high`; son = `kneel_34FL`; dil = `kneel_spoon_34FR`; girl = `quilt_edge`
- **f1643** (i73 'begged' f1642 +1) [swap] the three lean in (one swap each, eased, no overshoot)  -> set son=`kneel_lean`, dil=`kneel_spoon_lean`, girl=`quilt_tug`
- Notes: Quiet: one lean; breathing; the lamp flickers slowly.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 18  f1703-1793 (1.52 s)  LOW AT THE MAT, his face big in the foreground; behind him the family rises and leaves, and on 'worked' the paper door slides shut and the light narrows to a strip

- Words: "Nothing worked."
- Camera: locked 1.00 -> 1.00 about [600, 760] (locked: the door does the move)
- Actors at the cut: old = `lie_close_34FR_low`; family = `leaving_soft`; door = `open`
- **f1729** (i76 'worked.' f1728 +1) [light] the door slides shut (eased 14 f); the light narrows to a strip across his eyes  -> set door=`shut`
- Notes: Quiet: the family walk on twos, soft; one door move.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 19  f1794-1898 (1.75 s)  FLOOR_SIDE AGAIN (13's lens): he lies still while the days cycle across the floor: the door's light sweeps day, night (the oil lamp), day

- Words: "Every day he lay there,"
- Camera: push 1.00 -> 1.03 about [560, 800] (slow push in)
- Actors at the cut: old = `lie_quilt_chin_34FR`
- **f1863** (i81 'there,' f1862 +1) [light] one day-night-day sweep across the floor in 20 f (linear light, the night kept above 45 % of the day)
- Notes: Quiet: only light moves; a breath loop on the quilt.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 20  f1899-1962 (1.07 s)  HIGH THREE-QUARTER CLOSE: his ball hands lift the jupan off the floor and lay it on his chest; both hands fold on it

- Words: "counting."
- Camera: pull 1.04 -> 1.00 about [540, 820] (slow pull back)
- Actors at the cut: old = `hands_lift_jupan_high`; jupan = `in_hands`
- **f1915** (i82 'counting.' f1899 +16) [move] the jupan settles on his chest and both ball hands fold on it (eased 12 f)  -> set jupan=`on_chest`
- Notes: Quiet: one eased lay-down and fold.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 21  f1963-2071 (1.82 s)  THE TOP-DOWN LOCK IN BED (BED_TOPDOWN = TOPDOWN_LOCK, 4's composition): he lies dead straight on the yo, quilt to the chin, the jupan on his chest, both ball hands folded on it, eyes on the ceiling = straight into the lens, mouth flat; cool grey light through the paper door

- Words: "Three years."
- Camera: locked 1.00 -> 1.00 about [540, 800] (LOCKED (lead decision 3: no push-ins))
- Actors at the cut: old = `bed_topdown_flat`; jupan = `chest`; soban = `bowl`
- **f1984** (i84 'years.' f1983 +1) [swap] On 'years' one ball hand unfolds and gives the third year bead a small push home (two drawn ink ticks: the drawn clack), then refolds.  -> set old=`bed_topdown_flick`, jupan=`y3m0`
- Notes: DEADPAN: the only motion is the one hand (2 f swap to the flick, 10 f back to folded), a blink every 3 s and breathing; light drifts slowly; nothing else moves.


### Shot 22  f2072-2219 (2.47 s)  THE TOP-DOWN LOCK IN BED (BED_TOPDOWN = TOPDOWN_LOCK, 4's composition): he lies dead straight on the yo, quilt to the chin, the jupan on his chest, both ball hands folded on it, eyes on the ceiling = straight into the lens, mouth flat; cool grey light through the paper door

- Words: "Two years and eleven months."
- Camera: locked 1.00 -> 1.00 about [540, 800] (LOCKED (lead decision 3: no push-ins))
- Actors at the cut: old = `bed_topdown_flat`; jupan = `chest`; soban = `bowl`
- **f2114** (i88 'eleven' f2113 +1) [swap] On 'eleven' the hand sweeps across his chest: one year bead down and eleven month beads up in one move (the only big move of the three, a NEW drawing), then refolds.  -> set old=`bed_topdown_sweep`, jupan=`y2m11`
- Notes: DEADPAN: the only motion is the one hand (2 f swap to the flick, 10 f back to folded), a blink every 3 s and breathing; light drifts slowly; nothing else moves.


### Shot 23  f2220-2347 (2.13 s)  THE TOP-DOWN LOCK IN BED (BED_TOPDOWN = TOPDOWN_LOCK, 4's composition): he lies dead straight on the yo, quilt to the chin, the jupan on his chest, both ball hands folded on it, eyes on the ceiling = straight into the lens, mouth flat; cool grey light through the paper door

- Words: "Two years and ten."
- Camera: locked 1.00 -> 1.00 about [540, 800] (LOCKED (lead decision 3: no push-ins))
- Actors at the cut: old = `bed_topdown_flat`; jupan = `chest`; soban = `bowl`
- **f2266** (i93 'ten.' f2265 +1) [swap] On 'ten' ONE month bead flicked down, the smallest move of the three; his eyes do not leave the lens.  -> set old=`bed_topdown_flick`, jupan=`y2m10`
- Notes: DEADPAN: the only motion is the one hand (2 f swap to the flick, 10 f back to folded), a blink every 3 s and breathing; light drifts slowly; nothing else moves.


### Shot 24  f2348-2444 (1.62 s)  LOW AT THE SOBAN FROM THE OTHER SIDE (15's tray, reversed): a fresh bowl untouched in the foreground, beyond it his thinner face on the pillow, the quilt flatter; the light dims a step

- Words: "And every day he got"
- Camera: pull 1.03 -> 1.00 about [600, 800] (slow pull back)
- Actors at the cut: old = `lie_thin_34FL`; soban = `bowl_cold`
- **f2382** (i96 'day' f2381 +1) [light] the room dims a step (eased 20 f)
- Notes: Quiet: one light step; breathing slower.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 25  f2445-2523 (1.32 s)  HIGH CLOSE ON HIS FRAIL FACE: hollow cheeks, sunken eyes, the brows limp; the darkest frame of the story

- Words: "weaker."
- Camera: push 1.00 -> 1.03 about [540, 720] (slow push in, 1.5 % a second)
- Actors at the cut: old = `face_frail_high`
- no beat: the picture is complete at the cut
- Notes: Quiet: one 3 f blink at mid-shot; slow breathing.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 26  f2524-2628 (1.75 s)  LOW AT THE YARD GATE: the boy, chest-up, stops at the old man's gate in warm daylight; behind him the thatched house with its closed paper door

- Words: "Then a young boy from the village"
- Camera: push 1.00 -> 1.04 about [480, 720] (slow push in)
- Actors at the cut: boy = `gate_34FR_low`
- **f2574** (i103 'boy' f2573 +1) [swap] he turns toward the house, the braid swings (2 f swap, braid follows 4 f late)  -> set boy=`turn_house_34R`
- Notes: Quiet set-up: one head turn with the braid trailing.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 27  f2629-2703 (1.25 s)  INSIDE, FROM BEHIND THE MAT: the old man's face low in the foreground; the paper door slides open and the boy's face appears in a block of warm daylight

- Words: "came to visit."
- Camera: pull 1.03 -> 1.00 about [560, 760] (slow pull back)
- Actors at the cut: old = `lie_frail_34FR`; door = `shut`; boy = `offscreen` (enters on the word visit)
- **f2647** (i109 'visit.' f2647 +0) [move] the door slides open (eased 12 f), warm daylight floods the floor  -> set door=`open`, boy=`peek_34FL`
- Notes: Quiet: one door move; the light follows it.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 28  f2704-2799 (1.60 s)  CLOSE ON THE BOY in the doorway light: his eyes go from the old man to the jupan on his chest; behind him through the door, the hill on the horizon

- Words: "He knew the rule too."
- Camera: push 1.00 -> 1.04 about [560, 640] (slow push in)
- Actors at the cut: boy = `close_34FL`
- **f2731** (i113 'rule' f2730 +1) [swap] his eyes slide from the old man to the jupan (eyes lead, 6 f), one brow lifts  -> set boy=`close_eyes_jupan`
- Notes: Quiet: one eye move, braid still.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 29  f2800-2871 (1.20 s)  HIGH: the boy sitting cross-legged by the mat, the old man lying beside him under the quilt

- Words: "He sat by the bed and"
- Camera: pull 1.03 -> 1.00 about [540, 760] (slow pull back)
- Actors at the cut: boy = `sit_cross_34FR_high`; old = `lie_faceup_high`
- no beat: the picture is complete at the cut
- Notes: Quiet: the braid settles; breathing.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 30  f2872-3009 (2.30 s)  NEAR AND FAR: the old man's head low on the pillow in the near left (cheek, brows, goatee), the boy big at the right, head tilted, one ball hand raised on 'question'

- Words: "asked one simple question."
- Camera: push 1.00 -> 1.04 about [560, 740] (slow push in)
- Actors at the cut: boy = `sit_tilt_34FL`; old = `pillow_near_34FR`
- **f2945** (i124 'question.' f2944 +1) [swap] the boy raises one ball hand by his face, the tilt deepens; the old man's eyes turn to him  -> set boy=`ask_hand_34FL`, old=`pillow_eyes_boy`
- Notes: Quiet set-up: one swap, braid trailing 4 f.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 31  f3010-3096 (1.45 s)  THE BOY_TIER LOCK (Galaxy Brain redrawn as light tiers, never a brain picture): the boy chest-up front right, three-quarter front-left, the jupan in his hands; the old man lying in the background left, head on the pillow; the paper door behind the boy

- Words: "If falling once gives you"
- Camera: locked 1.00 -> 1.00 about [600, 760] (locked per tier; each tier one step closer (step-in by cut, no zoom inside))
- Actors at the cut: boy = `tier_34FL`; old = `pillow_bg_34FR`; jupan = `in_boy_hands`
- **f3040** (i127 'once' f3039 +1) [swap] On 'once' he pushes the year beads up to THREE and sweeps the months down (NEW drawing); grey light.  -> set boy=`tier1_beads_up`, jupan=`y3m0`
- Notes: Each tier is a drawing swap plus a light step (glow eases 10 f); the boy's braid trails 4 f; the old man reacts only with his eyes.


### Shot 32  f3097-3175 (1.32 s)  THE BOY_TIER LOCK (Galaxy Brain redrawn as light tiers, never a brain picture): the boy chest-up front right, three-quarter front-left, the jupan in his hands; the old man lying in the background left, head on the pillow; the paper door behind the boy

- Words: "three years,"
- Camera: locked 1.05 -> 1.05 about [600, 760] (locked per tier; each tier one step closer (step-in by cut, no zoom inside))
- Actors at the cut: boy = `tier_34FL`; old = `pillow_bg_34FR`; jupan = `in_boy_hands`
- **f3117** (i131 'years,' f3116 +1) [swap] On 'years' he raises the jupan to show it (NEW drawing); a soft warm glow round his head; the door starts to brighten.  -> set boy=`tier2_show`
- Notes: Each tier is a drawing swap plus a light step (glow eases 10 f); the boy's braid trails 4 f; the old man reacts only with his eyes.


### Shot 33  f3176-3254 (1.32 s)  THE BOY_TIER LOCK (Galaxy Brain redrawn as light tiers, never a brain picture): the boy chest-up front right, three-quarter front-left, the jupan in his hands; the old man lying in the background left, head on the pillow; the paper door behind the boy

- Words: "how many do you get if you fall"
- Camera: locked 1.10 -> 1.10 about [600, 760] (locked per tier; each tier one step closer (step-in by cut, no zoom inside))
- Actors at the cut: boy = `tier_34FL`; old = `pillow_bg_34FR`; jupan = `in_boy_hands`
- **f3214** (i136 'get' f3213 +1) [swap] On 'get' his tilt straightens: chin level, half-lidded clever eyes, a small closed smile (NEW drawing); the glow brightens and reaches the old man's face.  -> set boy=`tier3_clever`, old=`pillow_bg_lit`
- Notes: Each tier is a drawing swap plus a light step (glow eases 10 f); the boy's braid trails 4 f; the old man reacts only with his eyes.


### Shot 34  f3255-3346 (1.53 s)  TIER 4, LOW FROM THE MAT: the boy holds the jupan out at arm's length toward the old man (and the lens), six beads up; the door behind him glows white-gold and soft rays fan from his head

- Words: "twice?"
- Camera: push 1.00 -> 1.04 about [560, 760] (slow push in toward the jupan)
- Actors at the cut: boy = `tier4_arm_out_low`; jupan = `held_out_y6`; quilt = `near_edge`; door = `tier3_glow`
- **f3271** (i140 'twice?' f3255 +16) [light] the rays grow behind his head and the door goes white-gold (eased 12 f); hold through the pause  -> set door=`tier4_blaze`
- Notes: The cut lands on the arm-out drawing; the light step is the beat; hold still through the 0.9 s pause (breathing, rays turning 6 degrees a second).


### Shot 35  f3347-3429 (1.38 s)  CLOSE ON THE OLD MAN ON THE PILLOW, the white-gold light on him now: his eye dots slide from the ceiling to the jupan

- Words: "The old man's eyes went"
- Camera: pull 1.03 -> 1.00 about [560, 700] (slow pull back)
- Actors at the cut: old = `pillow_close_34FR`; jupan = `corner_end`
- **f3390** (i144 'eyes' f3389 +1) [swap] his eye dots slide to the jupan (eyes lead, 10 f)  -> set old=`pillow_eyes_jupan`
- Notes: Eyes slide 10 f; nothing else; hold.


### Shot 36  f3430-3488 (0.98 s)  LOW, ON 'WIDE': he is bolt upright in one new drawing, eyes wide and round, the long white brows shot up, the pink cheek marks back

- Words: "wide."
- Camera: push 1.00 -> 1.03 about [520, 640] (slow push in)
- Actors at the cut: old = `bolt_upright_low_34FL`; quilt = `at_waist`
- no beat: the picture is complete at the cut
- Notes: Complete at the cut: one 2 f brow settle, then still; no beat.


### Shot 37  f3489-3578 (1.50 s)  MEDIUM WIDE IN THE ROOM, slightly high: he flings the persimmon quilt up and off; on 'blanket' it lands over the boy, leaving one ball hand sticking out, still holding the jupan up

- Words: "He threw off his blanket,"
- Camera: pull 1.04 -> 1.00 about [540, 760] (slow pull back)
- Actors at the cut: old = `fling_quilt_34FR`; quilt = `flying`; boy = `seated_surprised_34FL`
- **f3542** (i151 'blanket,' f3541 +1) [swap] the quilt lands over the boy: the lump with one ball hand holding the jupan up (NEW drawing); the old man swaps to up on one knee  -> set quilt=`on_boy`, boy=`under_quilt_hand_up`, old=`rise_one_knee_34FR`
- Notes: Fling at the cut (held drawing with the quilt on its arc, drawn frame by frame), land on 'blanket' + 1 with a 4 f settle; the ribbon wiggles twice.


### Shot 38  f3579-3686 (1.80 s)  LANE_LOW, the lane of 12 from the other end in bright morning: he strides toward the lens in his white bed clothes, barefoot, chin up; behind him the son stops mid-sentence

- Words: "walked straight back to the hill, and"
- Camera: push 1.00 -> 1.05 about [540, 700] (track back with him, a push in)
- Actors at the cut: old = `stride_34FR_low`; son = `midword_bg`
- **f3649** (i157 'hill,' f3648 +1) [swap] the son turns his whole body to watch him go (2 f swap)  -> set son=`turn_watch_34L`
- Notes: Stride on twos with a bob; one son swap.


### Shot 39  f3687-3817 (2.18 s)  LOW ON THE PATH BELOW HIM, backlit by the morning sun: the TRUST FALL: arms crossed on his chest, eyes shut, a serene smile, he tips backward stiff as a plank

- Words: "let himself fall."
- Camera: pull 1.04 -> 1.00 about [540, 760] (slow pull back)
- Actors at the cut: old = `trust_stand_34FL_low`; stone = `at_heel`
- **f3728** (i161 'fall.' f3727 +1) [swap] the stiff tip backward: 3 drawings over 12 f (0, 30, 70 degrees), held at 70 through the pause  -> set old=`trust_fall_70`
- Notes: Three stiff drawings, no in-betweens, then a still hold at 70 degrees; eyes stay shut.


### Shot 40  f3818-3939 (2.03 s)  SLOPE_HIGH AGAIN (3's lens) in morning gold: he log-rolls toward the lens again, this time laughing; the first grass stain

- Words: "He rolled all the way to the bottom,"
- Camera: push 1.00 -> 1.06 about [540, 820] (push in with the roll)
- Actors at the cut: old = `roll_laugh_cycle` (4 drawings on twos)
- **f3902** (i169 'bottom,' f3901 +1) [swap] he lands flat at the bottom of the frame and bounces once (landing drawing), the stain clear  -> set old=`roll_land_bounce`
- Notes: Roll cycle on twos down a drawn path; landing drawing + 1 bounce (4 f) on 'bottom'.


### Shot 41  f3940-4008 (1.15 s)  LOW UP THE PATH: he scrambles back up on all fours, fast, grinning, overtaking the jige farmer, who turns his whole body to watch

- Words: "climbed back up,"
- Camera: pull 1.04 -> 1.00 about [560, 760] (slow pull back)
- Actors at the cut: old = `climb_all_fours_cycle`; jige_farmer = `walk_up_34FL`
- **f3978** (i172 'up,' f3977 +1) [swap] the farmer turns his whole body to watch (2 f swap)  -> set jige_farmer=`turn_watch_34FR`
- Notes: Climb cycle on twos travelling up-left; one farmer swap.


### Shot 42  f4009-4071 (1.05 s)  THE MONTAGE LOCK (MONTAGE_LOCK in the Pass): a high three-quarter from just above the stone, the crest BEHIND THE LENS (out of frame); the boy chest-up big in the foreground right by the stone with the jupan in both ball hands; the slope runs down behind him to the village at the foot where the villagers gather

- Words: "fell again,"
- Camera: locked 1.00 -> 1.00 about [540, 760] (LOCKED: jump cuts on the same frame; the sun higher in each)
- Actors at the cut: boy = `mont_jupan_34FL`; old = `roll_far`; jupan = `boy_hands`
- **f4027** (i174 'again,' f4026 +1) [swap] the boy clacks three year beads up (2 f swap, 2 drawn ink ticks)  -> set boy=`mont_clack`, jupan=`y9`
- Notes: Jump cuts; each roll is a cycle on twos on a drawn path; the boy's clack is a 2 f swap with 2 drawn ink ticks.


### Shot 43  f4072-4124 (0.88 s)  THE MONTAGE LOCK (MONTAGE_LOCK in the Pass): a high three-quarter from just above the stone, the crest BEHIND THE LENS (out of frame); the boy chest-up big in the foreground right by the stone with the jupan in both ball hands; the slope runs down behind him to the village at the foot where the villagers gather

- Words: "again and"
- Camera: locked 1.00 -> 1.00 about [540, 760] (LOCKED: jump cuts on the same frame; the sun higher in each)
- Actors at the cut: boy = `mont_jupan_34FL`; old = `roll_far`; jupan = `boy_hands`
- **f4088** (i175 'again' f4072 +16) [swap] the boy clacks three more up: the years rod is full  -> set boy=`mont_clack`, jupan=`y12`
- Notes: Jump cuts; each roll is a cycle on twos on a drawn path; the boy's clack is a 2 f swap with 2 drawn ink ticks.


### Shot 44  f4125-4221 (1.62 s)  THE MONTAGE LOCK (MONTAGE_LOCK in the Pass): a high three-quarter from just above the stone, the crest BEHIND THE LENS (out of frame); the boy chest-up big in the foreground right by the stone with the jupan in both ball hands; the slope runs down behind him to the village at the foot where the villagers gather

- Words: "again and again,"
- Camera: locked 1.00 -> 1.00 about [540, 760] (LOCKED: jump cuts on the same frame; the sun higher in each)
- Actors at the cut: boy = `mont_jupan_34FL`; old = `roll_far`; jupan = `boy_hands`
- **f4141** (i177 'again' f4125 +16) [swap] the boy goes to clack and finds the rod full; he looks at it  -> set boy=`mont_full_look`
- **f4173** (i179 'again,' f4172 +1) [swap] the peddler's ball hand (sleeve and pack strap from the right edge) hands him a second jupan; he clacks three up on it  -> set boy=`mont_second_jupan`, jupan=`y12_second3`
- Notes: Jump cuts; each roll is a cycle on twos on a drawn path; the boy's clack is a 2 f swap with 2 drawn ink ticks.


### Shot 45  f4222-4307 (1.43 s)  THE TOP-DOWN LOCK ON THE GRASS (4's lens, 21-23's composition): he lies flat on his back in the same pose as the countdown, but laughing, sweeping arms and legs through the grass like a snow angel

- Words: "laughing louder every"
- Camera: locked 1.00 -> 1.00 about [540, 800] (LOCKED (must match 4 and 21-23))
- Actors at the cut: old = `angel_cycle_2` (TOPDOWN_LOCK)
- **f4247** (i181 'louder' f4246 +1) [swap] the laugh opens wider, head back a little (the louder drawing)  -> set old=`angel_laugh_louder`
- Notes: Angel cycle 2 drawings on threes; one swap to the louder laugh; grass blades flick.


### Shot 46  f4308-4413 (1.77 s)  FOOT_CROWD: from a little up the slope, looking down at the foot: the whole village lined up cheering in rows, the boy at the front holding up TWO jupans, the old man rolling in to the bottom; the light turns sunset-gold through the pause

- Words: "time."
- Camera: pull 1.04 -> 1.00 about [540, 760] (slow pull back into the turn)
- Actors at the cut: boy = `cheer_two_jupans_34FL`; villagers = `rows_cheering`; old = `roll_in_far`
- **f4338** (i183 'time.' f4308 +30) [light] the light warms to sunset amber (eased 30 f; linear light): the day ends, the comedy ends
- Notes: Cheer loops on threes (small arm bobs); one light change from 'time' + 30; nothing new starts in the last 24 f.


### Shot 47  f4414-4578 (2.75 s)  CLOSE ON THE JUPAN ON HIS KNEE, every bead up, PULLING BACK to the porch at dusk years later: the old man, whiter, smiling, and the grown boy beside him on the maru

- Words: "He lived a long, happy life."
- Camera: pull 1.35 -> 1.00 about [560, 1060] (slow sincere pull back from the jupan to the two-shot (14 % over 2.75 s, eased))
- Actors at the cut: old = `porch_sit_later_34FR`; boy = `grown_sit_34FL`; jupan = `knee_full`
- **f4480** (i188 'happy' f4479 +1) [swap] the grown boy turns to him and smiles (eased 14 f, no overshoot)  -> set boy=`grown_turn_smile`
- Notes: Sincere: 14 f eases, no overshoot; the pull is the motion; one turn.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 48  f4579-4674 (1.60 s)  SEASONS_LOCK: the old man (later) chest-up in the near foreground at the stream, the pass behind him; the slope goes summer, autumn, winter, spring while he stays

- Words: "The hill never changed."
- Camera: push 1.00 -> 1.03 about [560, 700] (slow push in)
- Actors at the cut: old = `stand_look_hill_34RR_later`
- **f4599** (i192 'never' f4598 +1) [light] autumn: the slope turns red-gold (eased 14 f)
- **f4615** (i193 'changed.' f4614 +1) [light] winter: snow on the slope (eased 14 f)
- **f4644** (i193 'changed.' f4614 +30) [light] spring: green again (eased 14 f)
- Overlay `tag_gross` (source_tag 'Gross, 1998'): in at f4579, slide from the left edge 10 f, eased
- Notes: Sincere: three eased season changes (linear light, no flash: each season 45 %+ of the summer brightness).
- Quiet: yes (no bounce, no pop, no gag)

### Shot 49  f4675-4831 (2.62 s)  HIGH THREE-QUARTER AT THE STONE: the old man stands by the stone on the path, looking down the slope; on 'read' a small calm smile

- Words: "Only the way he read the rule did."
- Camera: pull 1.03 -> 1.00 about [600, 760] (slow pull back)
- Actors at the cut: old = `stone_stand_later_34FL`; stone = `at_feet`
- **f4726** (i198 'read' f4725 +1) [swap] a small calm smile (eased 14 f)  -> set old=`stone_smile_later`
- Overlay `tag_gross` (source_tag 'Gross, 1998'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Sincere: one eased smile; the tag fades out at f4797 (10 f).
- Quiet: yes (no bounce, no pop, no gag)

### Shot 50  f4832-4979 (2.47 s)  DOOR_HALF in the Room: the same room seen from the screen's corner, the mat across the lower frame, the hanji door at the upper right: his PAST SELF lies under the quilt in the cool dark, the door shut; on 'crush' the last light goes out of the paper

- Words: "The same news can crush one person"
- Camera: push 1.00 -> 1.03 about [480, 820] (slow push in)
- Actors at the cut: old = `past_lie_frail_34FL`; door = `shut`
- **f4896** (i206 'crush' f4895 +1) [light] the door's light fades to cool dark (eased 20 f; kept above mean 30)
- Overlay `tag_crum` (source_tag 'Crum et al., 2013'): in at f4832, slide from the left edge 10 f, eased
- Notes: Sincere: one light fade; breathing only.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 51  f4980-5062 (1.38 s)  DOOR_HALF in the Room: the same room seen from the screen's corner, the mat across the lower frame, the hanji door at the upper right: the door slides fully open onto the bright sunlit hill; he stands in the doorway, strong, looking out at it; the floor in cool shadow

- Words: "and free another."
- Camera: pull 1.03 -> 1.00 about [620, 700] (slow pull back)
- Actors at the cut: old = `doorway_stand_34RR`; door = `half`
- **f5008** (i211 'another.' f5007 +1) [move] the door slides fully open (eased 14 f); daylight runs up the wall, the floor stays cool  -> set door=`open_full`
- Overlay `tag_crum` (source_tag 'Crum et al., 2013'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Sincere: one door move; the tag fades out at f5038 (10 f).
- Quiet: yes (no bounce, no pop, no gag)

### Shot 52  f5063-5152 (1.50 s)  BUS SHELTER AT DAWN, two people in depth: the man in the grey cardigan near, the woman in the teal rain jacket far; each holds the SAME blank folded letter, each wears the SAME plain wristband

- Words: "A diagnosis that makes one"
- Camera: push 1.00 -> 1.04 about [560, 760] (slow push in)
- Actors at the cut: diag_man = `hold_letter_34FR`; diag_woman = `hold_letter_34FL`
- **f5121** (i215 'makes' f5120 +1) [swap] he lowers the letter, shoulders drop; she folds hers into her pocket (eased 12 f)  -> set diag_man=`letter_down`, diag_woman=`letter_pocket`
- Notes: Sincere: one eased swap each.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 53  f5153-5230 (1.30 s)  THE TOP-DOWN LOCK IN A MODERN BED (TOPDOWN_LOCK, 21-23's composition): the man under a grey duvet, the letter on his chest where the jupan lay, the wristband on his folded hands

- Words: "give up and another"
- Camera: locked 1.00 -> 1.00 about [540, 800] (LOCKED (TOPDOWN_LOCK))
- Actors at the cut: diag_man = `topdown_bed_letter`
- **f5203** (i219 'and' f5202 +1) [swap] he turns his face to the wall (eased 12 f)  -> set diag_man=`topdown_turn_away`
- Notes: Sincere: one eased turn; breathing.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 54  f5231-5359 (2.15 s)  LOW ON A PARK PATH AT DAWN: the woman in the teal rain jacket walks up a grassy slope toward the lens, the wristband on her wrist, the letter folded in her pocket; on 'morning' the sun's edge clears the slope behind her

- Words: "start walking every morning."
- Camera: push 1.00 -> 1.04 about [540, 720] (track back with her, slight push)
- Actors at the cut: diag_woman = `walk_up_34FL_low`
- **f5308** (i224 'morning.' f5307 +1) [light] the sun's edge clears the crest behind her (eased 20 f)
- Notes: Sincere: a steady walk on twos; one light change.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 55  f5360-5488 (2.15 s)  EYE LEVEL AT AN OFFICE BACK-STEP AT GREY NOON: the woman in her office blouse sits on the step with a cardboard box of desk things, staring; on 'career' she lifts the desk lamp out and looks at it

- Words: "A layoff that ends one career"
- Camera: pull 1.03 -> 1.00 about [560, 800] (slow pull back)
- Actors at the cut: layoff_woman = `sit_step_blouse_34FR`; box = `desk_things`
- **f5441** (i230 'career' f5440 +1) [swap] she lifts the desk lamp out of the box and looks at it (eased 12 f)  -> set layoff_woman=`lamp_lift`
- Notes: Sincere: one eased lift.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 56  f5489-5588 (1.67 s)  THE SAME STEP AT WARM EVENING (55's lens): the same woman in a rust apron behind the same box, now the counter of a small street-food stall with a cloth awning; on 'business' she hands her first order to a customer

- Words: "and starts a business."
- Camera: push 1.00 -> 1.03 about [560, 780] (slow push in)
- Actors at the cut: layoff_woman = `stand_apron_34FR`; box = `counter`; customer = `edge_34RL`
- **f5528** (i234 'business.' f5527 +1) [swap] she hands the paper tray across to the customer and smiles (eased 12 f)  -> set layoff_woman=`apron_hand_tray`, customer=`take_tray`
- Notes: Sincere: one eased hand-over; the pan's steam loops.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 57  f5589-5658 (1.17 s)  DOORWAY_OTS (the reverse of 27): the old man (later) in the doorway, his cheek and shoulder big in the near right, looking down into the grey room at the empty mat

- Words: "So before you lie down"
- Camera: push 1.00 -> 1.03 about [520, 820] (slow push in)
- Actors at the cut: old = `doorway_ots_later`; mat = `empty_jupan`
- **f5628** (i238 'lie' f5627 +1) [swap] his eyes drop to the mat (eased 10 f)  -> set old=`doorway_eyes_down`
- Notes: Sincere: one eye move; breathing.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 58  f5659-5739 (1.35 s)  THE TOP-DOWN LOCK, EMPTY (BED_TOPDOWN = TOPDOWN_LOCK): the yo and the folded-back quilt, the jupan alone on it where his chest was, grey light

- Words: "and start counting,"
- Camera: locked 1.00 -> 1.00 about [540, 800] (LOCKED (TOPDOWN_LOCK))
- Actors at the cut: mat = `empty_topdown`; jupan = `on_quilt_y2m10`
- **f5690** (i242 'counting,' f5689 +1) [light] the grey light dims a step (eased 20 f)
- Notes: Sincere: one light step; dust in the beam.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 59  f5740-5816 (1.28 s)  SUNRISE_PATH, low on the path of 41 at sunrise: the old man (later), sandals on, stick in hand, climbs back up toward the stone; on 'up' he reaches it as the sun clears the ridge

- Words: "climb back up and"
- Camera: pull 1.03 -> 1.00 about [540, 760] (slow pull back)
- Actors at the cut: old = `climb_later_34FL`; jupan = `in_hand`; stone = `ahead`
- **f5778** (i245 'up' f5777 +1) [light] the sun's edge breaks over the ridge behind him (eased 20 f; gold rim grows)
- Notes: Sincere: a slow climb on twos; one light change.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 60  f5817-5934 (1.97 s)  PATH_WALK'S LENS HEIGHT AT SUNRISE (frame 1 answered): the old man chest-up at the stone, the jupan held up in the light; on 'again' he flicks ONE bead UP: the countdown's flick, reversed

- Words: "read the rule again."
- Camera: push 1.00 -> 1.04 about [500, 800] (slow push in, held under the card)
- Actors at the cut: old = `stone_hold_jupan_later_34FR`; jupan = `held_y2m10`; stone = `in_path`
- **f5845** (i249 'rule' f5844 +1) [move] he lifts the jupan into the light (eased 12 f)
- **f5862** (i250 'again.' f5861 +1) [swap] ONE year bead flicked UP (the G3 flick drawing reversed, 2 f), the light warms a step, a small smile  -> set old=`flick_up_later`, jupan=`y3m10`
- Notes: Sincere: two eased moves; the flick is the only snap and it has no overshoot; hold to the card (the card covers from 5935).
- Quiet: yes (no bounce, no pop, no gag)

### End card  f5935-6120

Card whole on its first frame (5935); nothing but the ring glint loop. No caption from 5935 (the CTA phrases hidden).

## Counts

- Cuts 60, beats 57, timed changes 117 (1.15 a second, at most 3 in one second).

<!-- CHOREOGRAPHER SECTION (written by work/choreo/make_beats_full.py; everything below is regenerated) -->

# Choreographer: how everything moves (for Artists A, B, C), 2026-12-11

From `work/choreo/make_beats_full.py` (+ `check_full.py`), which writes `beats_full.json` (read by `build/timeline.py` through `MOUNTAIN_BEATS` or the default next to shotlist_full.json), `work/choreo/selfcheck_full.json` and `work/choreo/swaps_full.txt`. 6121 frames, end card from 5935. Global frames at 60 fps. The Director's notes above stay as the brief; where this section differs, this section is what `beats_full.json` does.

## How to read the beats (every shot)

- **drawing / drawing_b / blend.** blend >= .5 means drawing B is on screen. Rows marked *eased* (every change in the quiet zones: shots 5-20, 24-30, 47-60) are drawn as in-betweens by blend (lerp lids, arms, the quilt, the bead) instead of switching at .5. blend runs a little past 1 (1.06-1.10) for a few frames after a gag swap: that is the settle; draw B there. Never past 1 in a quiet shot or in G3 (21-23).
- **`marks`** in each shot of beats_full.json lists its exact landing frames (frame, actor, target, word, stressed-vowel frame S). Code against those numbers.
- **Swaps** are 2 f: blend 0 on L-1, .5 on L, 1.0x on L+1. Every swap latches: the landed drawing stays on screen until that actor's next change (pop scan clean).
- **Rolls and falls** (`path` 0-1 along the slope or the fall line, `roll` deg of body rotation, `arc` 0-1 + `rot_add` deg for flights) are keyed on every frame: place the body at `path` along the shot's slope and rotate the drawing by `roll`. Grass stains (`stains` 0-1) step up once per roll and hold.
- **dx, dy** are screen px (breath 2-3 px on 120-150 f; frail in bed slower). No size keys on any actor. `blink` True = shut (3 f), never on shocked, staring or deadpan faces. `mouth` tracks: the boy lip-syncs his question in 31-34; other talkers flap on their line.
- **Light** (`st['light']`): every ramp ARRIVES and then HOLDS (no ramp falls back). G3's `grey` steps .10/.30/.50 on the three numbers; the tiers' `tier` .25/.5/.75/1.0.
- **Camera** through `scenelib.camera(c, st)`: every shot drifts (scale never under 1.0) so the picture moves >= 0.5 px a frame. Matched framings open identically: the top-down lock 4/21/22/23/45/53/58 (1.02), the montage 42/43/44, 55's last = 56's first, the tiers 31/32/33 at 1.0/1.05/1.10. **The one jolt**: shot 4 `st['shake']` on 'flat' (12 px, 8 f, down).

## Batch A - Artist A: shots 1-6, 9-11, 39-41, 59-60

### Shot 1   frames 0-86   "An old man tripped on a"   camera push 1.0 -> 1.07393 about [560, 820] (5.16 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `walk_hum_34FR_low` | walking up the path, eyes shut, humming; `dy` step bob |
| old | `trip_34FR_low` | the toe catches: pitched forward, hands out, mouth 'o' |
| stick | `in_hand` | swinging in his right ball hand (part of the walk) |
| stick | `cartwheel` | the stick flying: `arc` 0-1 on its parabola (uniform t), `rot_add` deg |
| stone | `in_path` | the ONE stone; never moves |
| jupan | `in_sash` | its wooden end in his sash |

| frame | who | what |
|---|---|---|
| 0 | old | OPEN mid-walk: step bob 2 px (15 f a step, the stick swings with it) to 61, ending on a zero; eyes shut, humming: no blink |
| 62 | old + stick | 'TRIP-ped' (S 61) + 1: trip_34FR_low on 62 (2 f, blend 1.05 -> 1 by 69); the stick swaps to cartwheel on 62 and flies `arc` 0 -> 1 (62-86, uniform t on a parabola up and out of the top right) turning `rot_add` 0 -> 540 deg; then held to the cut |

**Swap frames (B first on screen):** 62 old: walk_hum_34FR_low -> trip_34FR_low; 62 stick: in_hand -> cartwheel

**Reads:** old walk_hum_34FR_low -> trip_34FR_low (dy); stick in_hand -> cartwheel reads arc 0-1 (its parabola), rot_add; stone, jupan static; tag_folk static from frame 0

### Shot 2   frames 87-151   "stone and"   camera pull 1.05577 -> 1.0 about [540, 900] (5.23 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `fall_rigid_34F` | ONE rigid falling drawing: `path` 0-1 on the drawn arc down past the stone toward the lens, `rot_add` = extra pitch (deg) |
| jupan | `tipping_out` | tumbling out of his sash: `path` 0-1 on its own arc, `rot_add` tumble |
| stick | `cartwheel` | high behind him, turning: `arc` 0-1, `rot_add` |
| stone | `near_ground` | huge in the near foreground |

| frame | who | what |
|---|---|---|
| 87 | old | No beat. The fall, keyed every frame 87-151: `path` = 0.25 t + 0.75 t^2 (already moving at the cut, gravity on top) on the Artist's drawn arc over the stone toward the lens; `rot_add` 0 -> 28 deg (t^2, the plank pitching on). One drawing, never bent |
| 87 | jupan + stick | jupan `path` t^2 (slides out, falls behind him), `rot_add` 0 -> -200 deg; stick `arc` 0 -> 1 uniform t (a high parabola against the sky), `rot_add` 0 -> 780 deg (12 deg a frame). Round eyes: no blink |

**Swap frames (B first on screen):** none

**Reads:** old fall_rigid_34F reads path 0-1 (place on the drawn arc), rot_add; jupan tipping_out reads path, rot_add; stick cartwheel reads arc, rot_add; stone near_ground static; tag_folk static

### Shot 3   frames 152-287   "rolled down a grassy hill."   camera push 1.0 -> 1.11611 about [540, 820] (5.16 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `roll_cycle_4_on2` | the log roll toward the lens: drawing = floor(`roll` / 90) % 4 of the 4 roll drawings; `path` 0-1 down the fall line |
| jupan | `bouncing` | bouncing after him: `path` 0-1 on the same fall line (same scale as his), `hop` px above the slope, `rot_add` tumble |
| stick | `cartwheel` | cartwheeling beside him: `arc` 0-1 down its own line, `rot_add` |

| frame | who | what |
|---|---|---|
| 152 | old | The roll, keyed every frame 152-287: `path` = 0.3 t + 0.7 t^2 (rolling at the cut, speeding up), `roll` 0 -> 3584 deg in step with the distance (45 deg a frame at the end = a quarter turn every 2 f: the Director's 4 drawings on twos at full speed). Pick the roll drawing by floor(roll / 90) % 4. Swirl eyes: no blink |
| 210 | jupan | 'GRAS-sy' (S 209) + 1: the jupan's `path` passes his on 210 (behind him by 0.10 at the cut, ahead by 0.12 at the end); `hop` = gravity bounces of 22 f, 70 px high, each 0.8 of the last; `rot_add` -9 deg a frame. The stick: `arc` on the same profile, 1600 deg |
| 251 | tag_folk | fades out 251-261 (10 f, in_cubic): gone on 261 = the end of 'hill.' |

**Swap frames (B first on screen):** none

**Reads:** old roll_cycle_4_on2 reads path (place on the fall line, scale by depth) and roll (drawing = floor(roll/90) % 4), stains 0; jupan bouncing reads path, hop (px above the slope), rot_add; stick cartwheel reads arc, rot_add; tag_folk fades by its out_p

### Shot 4   frames 288-428   "He landed flat on his back,"   camera push 1.02 -> 1.13983 about [540, 800] (5.14 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `roll_in_topdown` **ADD** | ADD: the last stretch of the roll seen top-down (4 drawings, picked by floor(`roll` / 90) % 4), rolling in from the top edge to the lock position: `path` 0-1 |
| old | `flat_back_swirl` | flat on his back in TOPDOWN_LOCK, arms out; swirl eyes = `swirl` saw (2 drawings, 8 f each) |
| old | `flat_back_eyes_down` | the eye dots rolled down to the jupan on his chest |
| jupan | `falling` | above the frame, falling: `fall` 0-1 = t^2 from out of the top edge to his chest |
| jupan | `landed_chest` | flat on his chest; `ticks` 1-2 = two drawn ink ticks; `slide` 0-1 = the beads slide to one side |
| stick | `lying` | lying beside him |

| frame | who | what |
|---|---|---|
| 288 | old | He is still rolling at the cut: `path` 0 -> 1 (288-331, slowing: 1 - (1 - t)^1.6) from the top edge to the lock, `roll` 0 -> 720 deg (a whole number of turns, so the last roll frame is face up like flat_back_swirl; about 27 deg a frame at the cut, slowing) on the ADD drawing roll_in_topdown |
| 332 | old + camera | 'FLAT' (S 331) + 1: flat_back_swirl from 332 (contact, 1 f) with THE ONE JOLT: `shake` 12 px down, 8 f, peak 1 f after the slap then decays (REFERENCE_MOTION_RULES 6 for impacts; the lead's one exception to 'no shake'); the camera opens at 1.02 so the jolt never shows an edge; dy +4 -> 0 out_cubic 332-338; swirl eyes `swirl` saw 16 f 333-388 |
| 369 | jupan | 'BACK' (S 369): the jupan drops from above the frame, `fall` = t^2 369-380; lands flat on his chest 381 (1 f contact, no bounce: the Director's 'back' + 14), `ticks` 1 on 381, 2 on 383, gone 389; `slide` 0 -> 1 out_cubic 382-390 |
| 389 | old | his eye dots roll down to it on 389 (2 f swap, no overshoot), then held 40 f; breath 2.5 px from 340. Dazed: no blink |

**Swap frames (B first on screen):** 332 old: roll_in_topdown -> flat_back_swirl (contact); 381 jupan: falling -> landed_chest (contact); 389 old: flat_back_swirl -> flat_back_eyes_down

**Reads:** ADD old roll_in_topdown (4 roll drawings top-down) reads path, roll; old flat_back_swirl reads swirl (saw: 2 eye drawings), dy -> flat_back_eyes_down; jupan falling reads fall (t^2 from above the frame to his chest) -> landed_chest reads ticks (0/1/2) and slide 0-1; stick lying static; shake through scenelib.camera

### Shot 5   frames 429-513   "and when he sat up, his"   QUIET   camera pull 1.07104 -> 1.0 about [560, 760] (5.07 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `sit_dazed_34FL` | sitting up in the grass, dazed, chest-up |
| old | `sit_lookback_34R` | the head turned to look back up the slope at the stone (eased 14 f: lerp the head yaw and the eyes by blend) |
| jupan | `lap` | in his lap |

| frame | who | what |
|---|---|---|
| 451 | old | QUIET (lead: from 'and when he sat up'). 'UP' (S 466 hedge): the head lerps to look back 451-465 (in_out, no overshoot; the Director's 2 f swap becomes eased); blink 445 (before the turn); breath 2.5 px |

**Swap frames (B first on screen):** 458 old: sit_dazed_34FL -> sit_lookback_34R (eased 451-465: blend .5 on 458, at rest 465)

**Reads:** old sit_dazed_34FL -> sit_lookback_34R (eased: head yaw by blend), dy, blink; jupan lap static

### Shot 6   frames 514-647   "face went white."   QUIET   camera push 1.0 -> 1.10821 about [540, 660] (4.88 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `close_pink_34FR` | close, the pink cheek ovals |
| old | `close_white_34FR` | cheeks drained, brows lifted, mouth small (eased 24 f: lerp the cheek colour, brows, mouth by blend) |

| frame | who | what |
|---|---|---|
| 561 | old + light | QUIET. 'WHITE' (S 562; lead 561): the drain STARTS on 561 and eases to 585 (in_out 24 f, slow and plain, no overshoot); light `cloud` 0 -> 1 in_out 561-591, then held (fit in linear light, 45 %+ of the start). Shocked: no blink. Hold 63 f through the 1.1 s beat: breath 2.5 px and the drift only |

**Swap frames (B first on screen):** 573 old: close_pink_34FR -> close_white_34FR (eased 561-585: blend .5 on 573, at rest 585)

**Reads:** old close_pink_34FR -> close_white_34FR (eased: cheek colour, brows, mouth by blend), dy; st['light']['cloud'] 0-1

### Shot 9   frames 842-923   "Fall on it once,"   QUIET   camera pull 1.06826 -> 1.0 about [600, 760] (5.06 %/s linear)

| actor | drawing | what |
|---|---|---|
| stone | `near_left` | big in the near foreground |
| old | `sit_stare_34FL` | sitting in the grass, staring at the stone (no blink: the stare) |

| frame | who | what |
|---|---|---|
| 842 | old | QUIET. No beat: breath 2.5 px, grass sway (100 f); the stare: no blink |

**Swap frames (B first on screen):** none

**Reads:** old sit_stare_34FL (dy); stone near_left static; bg grass sway

### Shot 10   frames 924-1022   "and you have only three years"   QUIET   camera push 1.0 -> 1.0854 about [540, 900] (5.23 %/s linear)

| actor | drawing | what |
|---|---|---|
| jupan | `held_y0` | in both ball hands, nothing counted |
| jupan | `y3` | three year beads pushed up (eased 12 f: the hand and the three beads slide up together by blend, no clack) |
| old | `close_hold_jupan_34FL` | close in the cool shadow, the jupan in both hands; his pushing hand moves with the jupan's blend |

| frame | who | what |
|---|---|---|
| 970 | jupan | QUIET. 'THREE' (S 983: th-r 966-982; the Director's 965 was the end of 'only'): the sweep eases 970-982, no clack, no overshoot; then held 41 f under the red '3'; blink 944 |

**Swap frames (B first on screen):** 976 jupan: held_y0 -> y3 (eased 970-982: blend .5 on 976, at rest 982)

**Reads:** old close_hold_jupan_34FL (dy, blink; the pushing hand follows the jupan's blend); jupan held_y0 -> y3 (eased: hand + 3 beads by blend)

### Shot 11   frames 1023-1114   "left to live."   QUIET   camera pull 1.07785 -> 1.0 about [560, 800] (5.13 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `sit_bowed_34FR_high` | sitting alone in the grass, bowed |

| frame | who | what |
|---|---|---|
| 1044 | light | QUIET. 'LIVE' (S 1045): `shadow` 0 -> 1 in_out 1044-1064, then held; blink 1087; breath |

**Swap frames (B first on screen):** none

**Reads:** old sit_bowed_34FR_high (dy, blink); st['light']['shadow'] 0-1

### Shot 39   frames 3687-3817   "let himself fall."   camera pull 1.10999 -> 1.0 about [540, 760] (5.08 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `trust_stand_34FL_low` | arms crossed on his chest, eyes shut, a serene smile, backlit |
| old | `trust_fall_30` **ADD** | ADD: the same plank tipped back 30 degrees (the middle of the Director's three drawings) |
| old | `trust_fall_70` | the plank at 70 degrees, held through the pause |
| stone | `at_heel` | at his heel |

| frame | who | what |
|---|---|---|
| 3729 | old | Serene stand, breath ending on a zero at 3728; wind-up dy 0 -> -3 px out_cubic 3729-3735 (onto the heels); trust_fall_30 (ADD) on 3736; trust_fall_70 on 3742 ('FALL' S 3741 + 1; 1.04 -> 1 over 4 f); the three drawings stepped, no in-betweens |
| 3748 | old | held at 70 degrees 3742-3817 (76 f, through the pause): only `flutter` (the clothes, 40 f) and the drift; eyes shut: no blink |

**Swap frames (B first on screen):** 3736 old: trust_stand_34FL_low -> trust_fall_30; 3742 old: trust_fall_30 -> trust_fall_70

**Reads:** old trust_stand_34FL_low -> ADD trust_fall_30 -> trust_fall_70 reads dy, flutter; stone at_heel static

### Shot 40   frames 3818-3939   "He rolled all the way to the bottom,"   camera push 1.0 -> 1.10407 about [540, 820] (5.16 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `roll_laugh_cycle` | log-rolling toward the lens, laughing: drawing = floor(`roll` / 90) % 4; `path` 0-1; `stains` 1 |
| old | `roll_land_bounce` | landed flat at the bottom of the frame, laughing; one bounce on `dy` |

| frame | who | what |
|---|---|---|
| 3818 | old | Rolling at the cut: `path` 0.3 t + 0.7 t^2 3818-3904, `roll` 0 -> 2160 deg (45 deg a frame at the end), stains 1 |
| 3905 | old | 'BOT-tom' (S 3904) + 1: roll_land_bounce on 3905 (contact), dy 0 -> -10 (3908, out_cubic) -> 0 (3913, in_cubic): one bounce; laughing: mouth open / mid every 6 f from 3913, `bob` from 3915; held 35 f |

**Swap frames (B first on screen):** 3905 old: roll_laugh_cycle -> roll_land_bounce (contact)

**Reads:** old roll_laugh_cycle reads path, roll, stains -> roll_land_bounce reads dy, mouth (open/mid/shut), bob

### Shot 41   frames 3940-4008   "climbed back up,"   camera pull 1.05751 -> 1.0 about [560, 760] (5.07 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `climb_all_fours_cycle` | scrambling up on all fours, grinning: `step` saw = 4 drawings on twos; `path` 0-1 up-left |
| jige_farmer | `walk_up_34FL` | walking up the path with the jige: `step` saw, dy bob |
| jige_farmer | `turn_watch_34FR` | his whole body turned to watch |

| frame | who | what |
|---|---|---|
| 3940 | old | Climbing at the cut: `step` saw 8 f (4 drawings on twos), `path` 0 -> 1 linear 3940-4008 (up-left, overtaking the farmer), stains 1 |
| 3980 | jige_farmer | walks (`step` 30 f, bob 2 px ending on a zero) until 3979; 'UP' (S 3979) + 1: turn_watch_34FR on 3980 |

**Swap frames (B first on screen):** 3980 jige_farmer: walk_up_34FL -> turn_watch_34FR

**Reads:** old climb_all_fours_cycle reads step (saw: 4 drawings), path 0-1, stains; jige_farmer walk_up_34FL reads step, dy -> turn_watch_34FR

### Shot 59   frames 5740-5816   "climb back up and"   QUIET   camera pull 1.0643 -> 1.0 about [540, 760] (5.08 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `climb_later_34FL` | climbing back up toward the stone, stick in hand: `step` saw (2 drawings), dy bob, `path` 0-1 |
| jupan | `in_hand` | in his hand |
| stone | `ahead` | ahead on the path |

| frame | who | what |
|---|---|---|
| 5740 | old | QUIET. Climbing at the cut: `step` saw 30 f and bob 2 px to 5779 (ending on a zero), `path` 0 -> 1 out_cubic 5740-5779 (slowing as he reaches the stone); 'UP' (S 5780): `sun` 0 -> 1 in_out 5779-5799, held; breath from 5779; blink 5799 |

**Swap frames (B first on screen):** none

**Reads:** old climb_later_34FL reads step, dy, path, blink; jupan in_hand, stone ahead static; st['light']['sun']

### Shot 60   frames 5817-5934   "read the rule again."   QUIET   camera push 1.0 -> 1.09996 about [500, 800] (5.13 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `stone_hold_jupan_later_34FR` | chest-up at the stone, the jupan in his hands; `lift` 0-1 = the hands raise it into the light |
| old | `flick_up_later` | ONE year bead flicked UP, a small smile (eased 16 f: slow and sincere) |
| jupan | `held_y2m10` | 2+10 |
| jupan | `y3m10` | 3+10: one year bead up (eased with the hand) |
| stone | `in_path` | the stone in the path (frame 1's) |

| frame | who | what |
|---|---|---|
| 5837 | old | QUIET. 'RULE' (S 5850 hedge): `lift` 0 -> 1 in_out 5837-5849; 'a-GAIN' (S 5870; lead 5861 = the word start): the bead goes up eased 5853-5869 (16 f, slow, no snap, no overshoot) with the small smile; `warm` 0 -> 1 5869-5889; blink 5833; held to the card (66 f) |

**Swap frames (B first on screen):** 5861 old: stone_hold_jupan_later_34FR -> flick_up_later (eased 5853-5869: blend .5 on 5861, at rest 5869); 5861 jupan: held_y2m10 -> y3m10 (eased 5853-5869: blend .5 on 5861, at rest 5869)

**Reads:** old stone_hold_jupan_later_34FR reads lift 0-1 -> flick_up_later (eased), dy, blink; jupan held_y2m10 -> y3m10 (eased, follows old's lift); stone in_path static; st['light']['warm']

## Batch B - Artist B: shots 13-25, 27-37

### Shot 13   frames 1232-1322   "He climbed into bed,"   QUIET   camera pull 1.077 -> 1.0 about [560, 800] (5.13 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `lie_down_34FR` | lying down on the yo |
| old | `lie_quilt_chin_34FR` | the quilt pulled up to his chin (eased 12 f: lerp the arms and the quilt edge by blend) |
| quilt | `on` | on the yo; its top edge follows the old man's blend (drawn with him) |

| frame | who | what |
|---|---|---|
| 1265 | old | QUIET. 'BED' (S 1278): the quilt pull eases 1265-1277; weak breath 2 px / 150 f; blink 1301 |

**Swap frames (B first on screen):** 1271 old: lie_down_34FR -> lie_quilt_chin_34FR (eased 1265-1277: blend .5 on 1271, at rest 1277)

**Reads:** old lie_down_34FR -> lie_quilt_chin_34FR (eased), dy, blink; quilt on (its edge follows old's blend)

### Shot 14   frames 1323-1419   "and he didn't get up."   QUIET   camera push 1.0 -> 1.08139 about [600, 780] (5.09 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `lie_eyes_open_34FL` | under the quilt, eyes open |
| sandals | `paired_step` | paired on the step stone |

| frame | who | what |
|---|---|---|
| 1341 | light | QUIET. 'DID-n't' (S 1342): `dusk` 0 -> 1 in_out 1341-1361, held; one slow blink 1385; weak breath 2 px / 150 |

**Swap frames (B first on screen):** none

**Reads:** old lie_eyes_open_34FL (dy, blink); sandals paired_step static; st['light']['dusk'] 0-1

### Shot 15   frames 1420-1500   "He stopped eating."   QUIET   camera pull 1.06935 -> 1.0 about [540, 860] (5.2 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `lie_turned_away_34RL` | on the pillow, turned to the wall (no face to blink) |
| soban | `porridge_steam` | the bowl of porridge; `steam` saw |

| frame | who | what |
|---|---|---|
| 1420 | all | QUIET. No beat: only the steam rises (60 f) and his weak breath (2 px / 150) |

**Swap frames (B first on screen):** none

**Reads:** old lie_turned_away_34RL (dy); soban porridge_steam reads steam (saw)

### Shot 16   frames 1501-1590   "He stopped talking."   QUIET   camera push 1.0 -> 1.07317 about [620, 700] (4.93 %/s linear)

| actor | drawing | what |
|---|---|---|
| son | `ots_talk` | his cheek in the near corner, talking (mouth track: pantomime flap) |
| son | `ots_wait` | the mouth stops, he waits (eased 10 f: lerp the jaw and brows by blend) |
| old | `lie_closed_mouth_34FL` | on the pillow, lips shut (no blink: the Director) |

| frame | who | what |
|---|---|---|
| 1501 | son | QUIET. The son talks from the cut: a pantomime flap (open / mid every 6 f, a 4 f 'shut' after every 4 shapes; not the narrator's words) to 1525, then 'shut'; 'TALK-ing' (S 1536): the wait eases 1525-1535. The old man never blinks |

**Swap frames (B first on screen):** 1530 son: ots_talk -> ots_wait (eased 1525-1535: blend .5 on 1530, at rest 1535)

**Reads:** son ots_talk reads mouth (open/mid/shut) -> ots_wait (eased), dy; old lie_closed_mouth_34FL (dy)

### Shot 17   frames 1591-1702   "His family begged him."   QUIET   camera pull 1.09501 -> 1.0 about [540, 800] (5.14 %/s linear)

| actor | drawing | what |
|---|---|---|
| son | `kneel_34FL` | kneeling, hands on knees |
| son | `kneel_lean` | leaning in (eased 12 f) |
| dil | `kneel_spoon_34FR` | kneeling with a spoon of porridge |
| dil | `kneel_spoon_lean` | leaning in with the spoon (eased 12 f) |
| girl | `quilt_edge` | holding the quilt edge |
| girl | `quilt_tug` | a small tug on the quilt (eased 12 f) |
| old | `lie_faceup_high` | face up, blank |

| frame | who | what |
|---|---|---|
| 1630 | family | QUIET. 'BEG-ged' (S 1643): son eased 1630-1642, daughter-in-law 1633-1645, girl 1636-1648 (staggered so nothing starts or stops on one frame); lamp flicker; blinks son 1609, girl 1617, dil 1666, old 1677 |

**Swap frames (B first on screen):** 1636 son: kneel_34FL -> kneel_lean (eased 1630-1642: blend .5 on 1636, at rest 1642); 1639 dil: kneel_spoon_34FR -> kneel_spoon_lean (eased 1633-1645: blend .5 on 1639, at rest 1645); 1642 girl: quilt_edge -> quilt_tug (eased 1636-1648: blend .5 on 1642, at rest 1648)

**Reads:** son kneel_34FL -> kneel_lean, dil kneel_spoon_34FR -> kneel_spoon_lean, girl quilt_edge -> quilt_tug (all eased), dy, blink; old lie_faceup_high (dy, blink); st['light']['lamp']

### Shot 18   frames 1703-1793   "Nothing worked."   QUIET   camera push 1.0 -> 1.07584 about [600, 760] (5.06 %/s linear)

| actor | drawing | what |
|---|---|---|
| family | `leaving_soft` | rising and leaving, soft behind him: `exit` 0-1 = their walk out through the door, `step` saw (2 drawings) |
| door | `open` | the paper door open |
| door | `shut` | slid shut (eased 14 f: the door slides by blend) |
| old | `lie_close_34FR_low` | his face big in the foreground |

| frame | who | what |
|---|---|---|
| 1703 | family | QUIET. The family is already walking out at the cut: `exit` 0 -> 1 in_out 1703-1723, `step` saw; gone before the door moves |
| 1724 | door + light | 'WORKED' (S 1739 hedge): the door eases shut 1724-1738, `strip` 0 -> 1 with it (the light narrows to a strip across his eyes), held; blink 1770 |

**Swap frames (B first on screen):** 1731 door: open -> shut (eased 1724-1738: blend .5 on 1731, at rest 1738)

**Reads:** old lie_close_34FR_low (dy, blink); family leaving_soft reads exit 0-1 and step; door open -> shut (eased: slide by blend); st['light']['strip'] 0-1

### Shot 19   frames 1794-1898   "Every day he lay there,"   QUIET   camera push 1.0 -> 1.08897 about [560, 800] (5.13 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `lie_quilt_chin_34FR` | lying still, quilt to the chin |

| frame | who | what |
|---|---|---|
| 1868 | light | QUIET. 'THERE' (S 1869): `sweep` 0 -> 1 linear 1868-1888 (0 = day, .5 = night with the oil lamp, 1 = day again), held at 1; breath on the quilt 2 px / 150; blink 1824 |

**Swap frames (B first on screen):** none

**Reads:** old lie_quilt_chin_34FR (dy, blink); st['light']['sweep'] 0-1 (day -> night -> day)

### Shot 20   frames 1899-1962   "counting."   QUIET   camera pull 1.05418 -> 1.0 about [540, 820] (5.16 %/s linear)

| actor | drawing | what |
|---|---|---|
| jupan | `in_hands` | lifted in his ball hands |
| jupan | `on_chest` | laid on his chest (eased: lerp its height and tilt by blend) |
| old | `hands_lift_jupan_high` | the hands lifting the jupan |
| old | `hands_fold_chest_high` **ADD** | ADD: both ball hands folded on the jupan on his chest (the end of the lay-down, eased with the jupan) |

| frame | who | what |
|---|---|---|
| 1899 | old + jupan | QUIET. 'COUNT-ing' starts on the cut (S 1906): the lay-down is already moving on 1899 and slows to rest on 1915 (out_cubic 16 f; the jupan and the hands on one blend); blink 1935; breath |

**Swap frames (B first on screen):** 1907 jupan: in_hands -> on_chest (eased 1899-1915: blend .5 on 1907, at rest 1915); 1907 old: hands_lift_jupan_high -> hands_fold_chest_high (eased 1899-1915: blend .5 on 1907, at rest 1915)

**Reads:** jupan in_hands -> on_chest (eased); old hands_lift_jupan_high -> ADD hands_fold_chest_high (eased with it), dy, blink

### Shot 21   frames 1963-2071   "Three years."   camera push 1.02 -> 1.11244 about [540, 800] (5.14 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `bed_topdown_flat` | TOPDOWN_LOCK in bed: dead straight, quilt to the chin, both hands folded on the jupan, eyes on the ceiling (= the lens), mouth flat. DEADPAN: no blink |
| old | `bed_topdown_flick` | one hand unfolds and gives the third year bead a small push home |
| jupan | `chest` | on his chest, folded hands on it; at the cut it reads the line before (3+0) |
| jupan | `y3m0` | the reading after the move (latched to the cut) |
| soban | `bowl` | a fresh porridge bowl each line (straight) |

| frame | who | what |
|---|---|---|
| 1963 | all | DEADPAN (G3, lead): the camera opens on the top-down lock (1.02, identical in 4, 21, 22, 23, 45, 53, 58) and only drifts; slow shallow breath 2 px / 150 f; NO blink, eyes never leave the ceiling; light `grey` 0.0 -> 0.1 linear across the shot (a step on each cut: each line is another day) |
| 1976 | old + jupan | 'Three' (S 1975) + 1: bed_topdown_flick on 1976 (2 f, no overshoot), the jupan reads y3m0 from 1976 (latched), `ticks` 1 on 1976, 2 on 1978, gone 1984; held 12 f; the hand refolds eased 1988-1998 (back to bed_topdown_flat); then nothing but breath to the cut |

**Swap frames (B first on screen):** 1976 old: bed_topdown_flat -> bed_topdown_flick; 1976 jupan: chest -> y3m0; 1998 old: bed_topdown_flick -> bed_topdown_flat (refold)

**Reads:** old bed_topdown_flat -> bed_topdown_flick -> bed_topdown_flat (refold eased by blend), dy; jupan chest (reads 3+0) -> y3m0 reads ticks (0/1/2); soban bowl static; st['light']['grey'] 0-1

### Shot 22   frames 2072-2219   "Two years and eleven months."   camera push 1.02 -> 1.14582 about [540, 800] (5.14 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `bed_topdown_flat` | TOPDOWN_LOCK in bed: dead straight, quilt to the chin, both hands folded on the jupan, eyes on the ceiling (= the lens), mouth flat. DEADPAN: no blink |
| old | `bed_topdown_sweep` | the one arm sweep: one year bead down and eleven month beads up in one move |
| jupan | `chest` | on his chest, folded hands on it; at the cut it reads the line before (3+0) |
| jupan | `y2m11` | the reading after the move (latched to the cut) |
| soban | `bowl` | a fresh porridge bowl each line (straight) |

| frame | who | what |
|---|---|---|
| 2072 | all | DEADPAN (G3, lead): the camera opens on the top-down lock (1.02, identical in 4, 21, 22, 23, 45, 53, 58) and only drifts; slow shallow breath 2 px / 150 f; NO blink, eyes never leave the ceiling; light `grey` 0.2 -> 0.3 linear across the shot (a step on each cut: each line is another day) |
| 2121 | old + jupan | 'eleven' (S 2120) + 1: bed_topdown_sweep on 2121 (2 f, no overshoot), the jupan reads y2m11 from 2121 (latched), `ticks` 1 on 2121, 2 on 2123, gone 2129; held 14 f; the hand refolds eased 2135-2145 (back to bed_topdown_flat); then nothing but breath to the cut |

**Swap frames (B first on screen):** 2121 old: bed_topdown_flat -> bed_topdown_sweep; 2121 jupan: chest -> y2m11; 2145 old: bed_topdown_sweep -> bed_topdown_flat (refold)

**Reads:** old bed_topdown_flat -> bed_topdown_sweep -> bed_topdown_flat (refold eased by blend), dy; jupan chest (reads 3+0) -> y2m11 reads ticks (0/1/2); soban bowl static; st['light']['grey'] 0-1

### Shot 23   frames 2220-2347   "Two years and ten."   camera push 1.02 -> 1.1287 about [540, 800] (5.14 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `bed_topdown_flat` | TOPDOWN_LOCK in bed: dead straight, quilt to the chin, both hands folded on the jupan, eyes on the ceiling (= the lens), mouth flat. DEADPAN: no blink |
| old | `bed_topdown_flick` | ONE month bead flicked down, the smallest move of the three |
| jupan | `chest` | on his chest, folded hands on it; at the cut it reads the line before (2+11) |
| jupan | `y2m10` | the reading after the move (latched to the cut) |
| soban | `bowl` | a fresh porridge bowl each line (straight) |

| frame | who | what |
|---|---|---|
| 2220 | all | DEADPAN (G3, lead): the camera opens on the top-down lock (1.02, identical in 4, 21, 22, 23, 45, 53, 58) and only drifts; slow shallow breath 2 px / 150 f; NO blink, eyes never leave the ceiling; light `grey` 0.4 -> 0.5 linear across the shot (a step on each cut: each line is another day) |
| 2271 | old + jupan | 'ten.' (S 2270) + 1: bed_topdown_flick on 2271 (2 f, no overshoot), the jupan reads y2m10 from 2271 (latched), `ticks` 1 on 2271, 2 on 2273, gone 2279; held 12 f; the hand refolds eased 2283-2293 (back to bed_topdown_flat); then nothing but breath to the cut |

**Swap frames (B first on screen):** 2271 old: bed_topdown_flat -> bed_topdown_flick; 2271 jupan: chest -> y2m10; 2293 old: bed_topdown_flick -> bed_topdown_flat (refold)

**Reads:** old bed_topdown_flat -> bed_topdown_flick -> bed_topdown_flat (refold eased by blend), dy; jupan chest (reads 2+11) -> y2m10 reads ticks (0/1/2); soban bowl static; st['light']['grey'] 0-1

### Shot 24   frames 2348-2444   "And every day he got"   QUIET   camera pull 1.08184 -> 1.0 about [600, 800] (5.11 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `lie_thin_34FL` | thinner face on the pillow |
| soban | `bowl_cold` | a fresh bowl, untouched |

| frame | who | what |
|---|---|---|
| 2387 | light | QUIET (lead: from 'And every day he got weaker'). 'DAY' (S 2388): `dim` 0 -> 1 in_out 2387-2407, held; slow shallow breath 2 px / 150; blink 2368 |

**Swap frames (B first on screen):** none

**Reads:** old lie_thin_34FL (dy, blink); soban bowl_cold static; st['light']['dim'] 0-1

### Shot 25   frames 2445-2523   "weaker."   QUIET   camera push 1.0 -> 1.06508 about [540, 720] (5.01 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `face_frail_high` | hollow cheeks, sunken eyes, limp brows |

| frame | who | what |
|---|---|---|
| 2445 | old | QUIET. No beat: one 3 f blink at mid-shot 2484; slow shallow breath 2 px / 150 f |

**Swap frames (B first on screen):** none

**Reads:** old face_frail_high (dy, blink)

### Shot 27   frames 2629-2703   "came to visit."   QUIET   camera pull 1.06258 -> 1.0 about [560, 760] (5.07 %/s linear)

| actor | drawing | what |
|---|---|---|
| door | `shut` | the paper door shut |
| door | `open` | slid open (eased: the door slides by blend) |
| boy | `offscreen` | behind the door (not drawn) |
| boy | `peek_34FL` | his face in the doorway light, uncovered by the door (eased with it) |
| old | `lie_frail_34FR` | his face low in the foreground |

| frame | who | what |
|---|---|---|
| 2638 | door + boy + light | QUIET. 'VIS-it' (S 2649): door and boy eased 2638-2648 (10 f, the shortest quiet move: the word is 20 f after the cut), `flood` 0 -> 1 2638-2658, held; old blink 2674 |

**Swap frames (B first on screen):** 2643 door: shut -> open (eased 2638-2648: blend .5 on 2643, at rest 2648); 2643 boy: offscreen -> peek_34FL (eased 2638-2648: blend .5 on 2643, at rest 2648)

**Reads:** door shut -> open (eased); boy offscreen -> peek_34FL (eased with the door: uncovered), dy; old lie_frail_34FR (dy, blink); st['light']['flood'] 0-1

### Shot 28   frames 2704-2799   "He knew the rule too."   QUIET   camera push 1.0 -> 1.07654 about [560, 640] (4.83 %/s linear)

| actor | drawing | what |
|---|---|---|
| boy | `close_34FL` | close in the doorway light; `pupil` 0-1 = the eye dots slide from the old man to the jupan |
| boy | `close_eyes_jupan` | eyes on the jupan, one brow lifted (eased 10 f: the brow by blend) |

| frame | who | what |
|---|---|---|
| 2719 | boy | QUIET. 'RULE' (S 2733 hedge): `pupil` 0 -> 1 in_out 2719-2726 (a pupil slide, never a dissolve), the brow eases 2722-2732; braid still; blink 2774 |

**Swap frames (B first on screen):** 2727 boy: close_34FL -> close_eyes_jupan (eased 2722-2732: blend .5 on 2727, at rest 2732)

**Reads:** boy close_34FL reads pupil 0-1 -> close_eyes_jupan (eased: brow), dy, blink

### Shot 29   frames 2800-2871   "He sat by the bed and"   QUIET   camera pull 1.06007 -> 1.0 about [540, 760] (5.08 %/s linear)

| actor | drawing | what |
|---|---|---|
| boy | `sit_cross_34FR_high` | cross-legged by the mat; `braid` sine = a slow sway |
| old | `lie_faceup_high` | lying beside him under the quilt |

| frame | who | what |
|---|---|---|
| 2800 | all | QUIET. No beat: breath (boy 2.5 / 120, old 2 / 150), the braid's slow sway; blinks boy 2826, old 2848 |

**Swap frames (B first on screen):** none

**Reads:** boy sit_cross_34FR_high reads braid, dy, blink; old lie_faceup_high (dy, blink)

### Shot 30   frames 2872-3009   "asked one simple question."   QUIET   camera push 1.0 -> 1.11509 about [560, 740] (5.04 %/s linear)

| actor | drawing | what |
|---|---|---|
| boy | `sit_tilt_34FL` | big at the right, head tilted |
| boy | `ask_hand_34FL` | one ball hand raised by his face, the tilt deeper (eased 12 f) |
| old | `pillow_near_34FR` | his head low on the pillow, near left |
| old | `pillow_eyes_boy` | his eyes turned to the boy (eased 10 f: pupils by blend) |

| frame | who | what |
|---|---|---|
| 2937 | boy + old | QUIET. 'QUES-tion' (S 2950): the boy eases 2937-2949, `braid` trails 2941-2953; the old man's eyes ease 2952-2962 (react 3 f after); blinks boy 2892, old 2912 |

**Swap frames (B first on screen):** 2943 boy: sit_tilt_34FL -> ask_hand_34FL (eased 2937-2949: blend .5 on 2943, at rest 2949); 2957 old: pillow_near_34FR -> pillow_eyes_boy (eased 2952-2962: blend .5 on 2957, at rest 2962)

**Reads:** boy sit_tilt_34FL -> ask_hand_34FL (eased), reads braid, dy, blink; old pillow_near_34FR -> pillow_eyes_boy (eased: pupils), dy, blink

### Shot 31   frames 3010-3096   "If falling once gives you"   camera push 1.0 -> 1.07247 about [600, 760] (5.06 %/s linear)

| actor | drawing | what |
|---|---|---|
| boy | `tier_34FL` | THE BOY_TIER LOCK: chest-up front right, the jupan in his hands; mouth from the voice (his question); `braid` decaying swing |
| boy | `tier1_beads_up` | on 'ONCE' he pushes the year beads up to THREE and sweeps the months down |
| jupan | `in_boy_hands` | in the boy's hands (reads the jupan state) |
| jupan | `y3m0` | the boy's sum: three year beads up, the months swept down |
| old | `pillow_bg_34FR` | lying in the background left; reacts only with his eyes: `pupil` 0-1 toward the boy |

| frame | who | what |
|---|---|---|
| 3010 | camera | G4 tier lock: opens at 1.0 (31 1.0, 32 1.05, 33 1.10: each tier one step closer by the cut) and drifts in at 5.06 %/s; light `tier` 0.0 at the cut |
| 3010 | boy mouth | the boy speaks his question: mouth open / mid / shut from the voice (150-900 Hz under -30 dB = shut), on a 2 f grid |
| 3040 | boy | 'once' (S 3039) + 1: tier1_beads_up on 3040 (2 f, 1.05 -> 1 by 3047); `braid` 2 decaying wiggles 3044-3068; light `tier` 0.0 -> 0.25 in_out 3040-3050; the jupan reads y3m0 from 3040 |
| 3043 | old | his eyes edge toward the boy: `pupil` +.33 eased 3043-3049 (react) |

**Swap frames (B first on screen):** 3040 boy: tier_34FL -> tier1_beads_up; 3040 jupan: in_boy_hands -> y3m0

**Reads:** boy tier_34FL -> tier1_beads_up reads mouth, braid, dy, blink; old pillow_bg_34FR reads pupil; jupan in_boy_hands -> y3m0 reads ticks; st['light']['tier'] 0-1 (grey -> warm glow -> white-gold)

### Shot 32   frames 3097-3175   "three years,"   camera push 1.05 -> 1.11573 about [600, 760] (5.06 %/s linear)

| actor | drawing | what |
|---|---|---|
| boy | `tier_34FL` | THE BOY_TIER LOCK: chest-up front right, the jupan in his hands; mouth from the voice (his question); `braid` decaying swing |
| boy | `tier2_show` | on 'YEARS' he raises the jupan to show it; a soft warm glow round his head |
| jupan | `in_boy_hands` | in the boy's hands (reads the jupan state) |
| old | `pillow_bg_34FR` | lying in the background left; reacts only with his eyes: `pupil` 0-1 toward the boy |

| frame | who | what |
|---|---|---|
| 3097 | camera | G4 tier lock: opens at 1.05 (31 1.0, 32 1.05, 33 1.10: each tier one step closer by the cut) and drifts in at 5.06 %/s; light `tier` 0.5 at the cut |
| 3097 | boy mouth | the boy speaks his question: mouth open / mid / shut from the voice (150-900 Hz under -30 dB = shut), on a 2 f grid |
| 3119 | boy | 'years,' (S 3118) + 1: tier2_show on 3119 (2 f, 1.05 -> 1 by 3126); `braid` 2 decaying wiggles 3123-3147; light `tier` 0.5 -> 0.6 in_out 3119-3129 |
| 3122 | old | his eyes edge toward the boy: `pupil` +.33 eased 3122-3128 (react) |

**Swap frames (B first on screen):** 3119 boy: tier_34FL -> tier2_show

**Reads:** boy tier_34FL -> tier2_show reads mouth, braid, dy, blink; old pillow_bg_34FR reads pupil; jupan in_boy_hands; st['light']['tier'] 0-1 (grey -> warm glow -> white-gold)

### Shot 33   frames 3176-3254   "how many do you get if you fall"   camera push 1.1 -> 1.16573 about [600, 760] (5.06 %/s linear)

| actor | drawing | what |
|---|---|---|
| boy | `tier_34FL` | THE BOY_TIER LOCK: chest-up front right, the jupan in his hands; mouth from the voice (his question); `braid` decaying swing |
| boy | `tier3_clever` | on 'GET' his tilt straightens: chin level, half-lidded clever eyes, a small closed smile |
| jupan | `in_boy_hands` | in the boy's hands (reads the jupan state) |
| old | `pillow_bg_34FR` | lying in the background left; reacts only with his eyes: `pupil` 0-1 toward the boy |
| old | `pillow_bg_lit` | the glow reaches his face, his eyes on the boy |

| frame | who | what |
|---|---|---|
| 3176 | camera | G4 tier lock: opens at 1.1 (31 1.0, 32 1.05, 33 1.10: each tier one step closer by the cut) and drifts in at 5.06 %/s; light `tier` 0.75 at the cut |
| 3176 | boy mouth | the boy speaks his question: mouth open / mid / shut from the voice (150-900 Hz under -30 dB = shut), on a 2 f grid, until 3219; then None (the drawing's closed clever smile while the voice finishes) |
| 3219 | boy | 'get' (S 3218) + 1: tier3_clever on 3219 (2 f, 1.05 -> 1 by 3226); `braid` 2 decaying wiggles 3223-3247; light `tier` 0.75 -> 0.85 in_out 3219-3229 |
| 3222 | old | the glow reaches him: pillow_bg_lit on 3222 (2 f, react) |

**Swap frames (B first on screen):** 3219 boy: tier_34FL -> tier3_clever; 3222 old: pillow_bg_34FR -> pillow_bg_lit (reaction)

**Reads:** boy tier_34FL -> tier3_clever reads mouth, braid, dy, blink; old pillow_bg_34FR reads pupil -> pillow_bg_lit; jupan in_boy_hands; st['light']['tier'] 0-1 (grey -> warm glow -> white-gold)

### Shot 34   frames 3255-3346   "twice?"   camera push 1.0 -> 1.07696 about [560, 760] (5.07 %/s linear)

| actor | drawing | what |
|---|---|---|
| door | `tier3_glow` | the door glowing behind him |
| door | `tier4_blaze` | white-gold, rays fanning from his head (eased 12 f: cross-fade the light by blend) |
| boy | `tier4_arm_out_low` | the jupan held out at arm's length, six beads up; mouth from the voice ('twice?') |
| jupan | `held_out_y6` | six year beads up, held out to the lens |
| quilt | `near_edge` | the quilt's edge in the near foreground |

| frame | who | what |
|---|---|---|
| 3265 | door + light | 'TWICE' (S 3264; lead 3263) + 1: the blaze STARTS on 3265: door tier3_glow -> tier4_blaze eased 3265-3277, `tier` .85 -> 1 with it, then held through the 0.9 s pause (breath, the rays turning, the drift). The boy speaks 'twice?' (mouth from the voice). No blink: the reveal hold |

**Swap frames (B first on screen):** 3271 door: tier3_glow -> tier4_blaze (eased 3265-3277: blend .5 on 3271, at rest 3277)

**Reads:** boy tier4_arm_out_low reads mouth, dy; jupan held_out_y6, quilt near_edge static; door tier3_glow -> tier4_blaze (eased: cross-fade); st['light']['tier']; bg rays turn (saw 0-1 = 360 deg)

### Shot 35   frames 3347-3429   "The old man's eyes went"   camera pull 1.06785 -> 1.0 about [560, 700] (4.96 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `pillow_close_34FR` | close on the pillow, white-gold light on him |
| old | `pillow_eyes_jupan` | the eye dots slid from the ceiling to the jupan (eased 10 f: pupils by blend) |
| jupan | `corner_end` | its end in the corner |

| frame | who | what |
|---|---|---|
| 3383 | old | 'EYES' (S 3394): the pupils slide 3383-3393; blink 3365. FREEZE before the main turn: his breath ends on a zero at 3405; from 3405 to the cut 3430 (25 f) nothing moves but the drift |

**Swap frames (B first on screen):** 3388 old: pillow_close_34FR -> pillow_eyes_jupan (eased 3383-3393: blend .5 on 3388, at rest 3393)

**Reads:** old pillow_close_34FR -> pillow_eyes_jupan (eased: pupils), dy, blink; jupan corner_end static

### Shot 36   frames 3430-3488   "wide."   camera push 1.0 -> 1.04673 about [520, 640] (4.83 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `bolt_upright_low_34FL` | bolt upright, eyes wide and round, pink cheeks back; `brows` 0-1 = the long white brows shooting up (lerp) |
| quilt | `at_waist` | fallen to his waist |

| frame | who | what |
|---|---|---|
| 3430 | old | THE MAIN TURN is the hard cut on 3430 (the Director's, the start of 'wide'). The lead asked for the cut on the vowel (3436-3437): the cut stays where the shot list puts it and the brows `brows` 0 -> .6 -> 1.08 land on 3438 (S 3437 + 1), settling to 1 by 3445. Then still: breath 2.5 px from 3446; no blink (shocked) |

**Swap frames (B first on screen):** 3438 old: bolt_upright_low_34FL -> brows

**Reads:** old bolt_upright_low_34FL reads brows 0-1 (brow height), dy; quilt at_waist static

### Shot 37   frames 3489-3578   "He threw off his blanket,"   camera pull 1.0753 -> 1.0 about [540, 760] (5.08 %/s linear)

| actor | drawing | what |
|---|---|---|
| quilt | `flying` | flung up and off: `arc` 0-1 on its parabola (uniform t), `rot_add`, `flutter` -1..1 |
| quilt | `on_boy` | landed over the boy: the lump |
| boy | `seated_surprised_34FL` | seated, surprised (no blink) |
| boy | `under_quilt_hand_up` | under the quilt: one ball hand up holding the jupan; `ribbon` wiggle |
| old | `fling_quilt_34FR` | the fling follow-through (held) |
| old | `rise_one_knee_34FR` | up on one knee, eager |

| frame | who | what |
|---|---|---|
| 3489 | quilt | Flung at the cut: `arc` 0 -> 1 every frame 3489-3542 (uniform t on the Artist's parabola from his hands up and over onto the boy), `rot_add` 0 -> -25 deg, `flutter` sine 18 f |
| 3543 | quilt + boy + old | 'BLAN-ket' (S 3542) + 1: on 3543 the quilt lands on the boy (1.04 -> 1 over 4 f), the boy becomes the lump with one hand up holding the jupan (1.05 -> 1), the old man is up on one knee (1.05 -> 1): one frame, one hit; the ribbon wiggles twice 3545-3565; then held 36 f |

**Swap frames (B first on screen):** 3543 quilt: flying -> on_boy; 3543 boy: seated_surprised_34FL -> under_quilt_hand_up; 3543 old: fling_quilt_34FR -> rise_one_knee_34FR

**Reads:** quilt flying reads arc (parabola), rot_add, flutter -> on_boy; boy seated_surprised_34FL -> under_quilt_hand_up reads ribbon; old fling_quilt_34FR -> rise_one_knee_34FR (dy)

## Batch C - Artist C: shots 7, 8, 12, 26, 38, 42-58

### Shot 7   frames 648-749   "Everyone in his village knew the"   QUIET   camera pull 1.08361 -> 1.0 about [540, 700] (4.97 %/s linear)

| actor | drawing | what |
|---|---|---|
| grandma_a | `kneel_bat_34FL` | kneeling at the washing stone, the bat: `bat` -1..1 = the bat's slow beat (about 6 deg) |
| grandma_b | `wring_profile` | wringing a cloth: `wring` -1..1 (about 4 px of twist) |
| old | `walk_down_small` | small up the slope, walking down dazed: `step` saw = 2 step drawings + `dy` bob |

| frame | who | what |
|---|---|---|
| 648 | all | QUIET. No beat: the bat (50 f) and the wring (70 f) loop slowly, the old man walks on the spot small (`step` 30 f, bob 1.5 px), the stream flows; blinks A 678, B 714 |

**Swap frames (B first on screen):** none

**Reads:** grandma_a kneel_bat_34FL reads bat -1..1, dy, blink; grandma_b wring_profile reads wring -1..1, dy, blink; old walk_down_small reads step (saw), dy; bg stream flow

### Shot 8   frames 750-841   "rule of this hill."   QUIET   camera push 1.0 -> 1.0753 about [520, 700] (4.96 %/s linear)

| actor | drawing | what |
|---|---|---|
| jige_farmer | `place_stone_34FR` | setting the stone on the cairn |
| jige_farmer | `bow_34FR` | the stone set, head bowed a little, eyes closed (eased 12 f: lerp head and lids by blend) |
| cairn | `straight` | the seonangdang cairn and the cloth-tied tree, straight |

| frame | who | what |
|---|---|---|
| 781 | jige_farmer | QUIET. 'HILL' (S 794): the bow eases 781-793; blink 766; breath; cloth strips stir (80 f). The shrine is straight: nothing on it moves but the cloth |

**Swap frames (B first on screen):** 787 jige_farmer: place_stone_34FR -> bow_34FR (eased 781-793: blend .5 on 787, at rest 793)

**Reads:** jige_farmer place_stone_34FR -> bow_34FR (eased), dy, blink; cairn straight static; bg cloth stir

### Shot 12   frames 1115-1231   "He walked home shaking."   QUIET   camera push 1.0 -> 1.09797 about [500, 760] (5.07 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `walk_shaking_34FL` | walking toward the lens, shaking: `step` saw (2 step drawings), `shiver` saw (2 stick-shiver drawings, 4 f each), `dy` bob |
| old | `walk_lookback_34R` | still walking, the head turned back over his shoulder at the hill (eased 12 f: lerp the head yaw by blend) |
| jangseung | `pair_far` | the pair at the village entrance, straight |

| frame | who | what |
|---|---|---|
| 1115 | old | QUIET. Walking at the cut: `step` saw 30 f, bob 2 px on 15 f, the stick shiver `shiver` 8 f (2 drawings); the lane slides with `travel['lane_bg']` 0 -> 1 (the track back). 'SHA-king' (S 1178): the head lerps back 1165-1177; no blink (afraid) |

**Swap frames (B first on screen):** 1171 old: walk_shaking_34FL -> walk_lookback_34R (eased 1165-1177: blend .5 on 1171, at rest 1177)

**Reads:** old walk_shaking_34FL -> walk_lookback_34R (eased: head yaw), reads step, shiver (saws), dy; jangseung pair_far static; st['travel']['lane_bg'] 0-1 = the lane sliding toward the lens

### Shot 26   frames 2524-2628   "Then a young boy from the village"   QUIET   camera push 1.0 -> 1.08644 about [480, 720] (4.99 %/s linear)

| actor | drawing | what |
|---|---|---|
| boy | `gate_34FR_low` | chest-up at the gate; `braid` 0-1 = the braid's swing toward the turn |
| boy | `turn_house_34R` | turned toward the house (eased 12 f: lerp the head and shoulders by blend) |

| frame | who | what |
|---|---|---|
| 2568 | boy | QUIET. 'BOY' (S 2581): the turn eases 2568-2580, `braid` 0 -> 1 2572-2584 (trails 4 f, no swing past); blink 2542; breath 2.5 px |

**Swap frames (B first on screen):** 2574 boy: gate_34FR_low -> turn_house_34R (eased 2568-2580: blend .5 on 2574, at rest 2580)

**Reads:** boy gate_34FR_low -> turn_house_34R (eased), reads braid 0-1, dy, blink

### Shot 38   frames 3579-3686   "walked straight back to the hill, and"   camera push 1.0 -> 1.08858 about [540, 700] (4.97 %/s linear)

| actor | drawing | what |
|---|---|---|
| son | `midword_bg` | behind him, mid-sentence (mouth flap) |
| son | `turn_watch_34L` | his whole body turned to watch him go, mouth open |
| old | `stride_34FR_low` | striding toward the lens in white bed clothes, barefoot, chin up: `step` saw (2 stride drawings), `dy` bob |

| frame | who | what |
|---|---|---|
| 3579 | old | Striding at the cut: `step` saw 24 f (12 f a stride), bob 3 px on 12 f, the lane slides with `travel['lane_bg']`; eager: no blink |
| 3655 | son | 'HILL' (S 3654) + 1: turn_watch_34L on 3655 (2 f, 1.05 -> 1); his mouth flaps (pantomime) to 3655, then held 'open' |

**Swap frames (B first on screen):** 3655 son: midword_bg -> turn_watch_34L

**Reads:** old stride_34FR_low reads step (saw), dy, stains 0; son midword_bg reads mouth -> turn_watch_34L (dy); st['travel']['lane_bg']

### Shot 42   frames 4009-4071   "fell again,"   camera push 1.0 -> 1.05246 about [540, 760] (5.08 %/s linear)

| actor | drawing | what |
|---|---|---|
| boy | `mont_jupan_34FL` | THE MONTAGE LOCK: chest-up big in the foreground right by the stone, the jupan in both hands |
| boy | `mont_clack` | clacks three beads up (2 drawn ink ticks on the jupan) |
| jupan | `boy_hands` | in the boy's hands (reads the jupan state of the cut) |
| jupan | `y9` | three more year beads up |
| old | `roll_far` | small, rolling down the slope behind the boy: `path` 0-1 from the lower-left frame edge (0 = still below the edge) to the foot among the villagers (1 = behind their front row); `roll` deg = the body's turn (drawing by floor(roll / 90) % 4); `stains` |

| frame | who | what |
|---|---|---|
| 4009 | all | THE MONTAGE LOCK: every jump cut opens on the same framing (1.0 about [540, 760]) and drifts the same; roll 2: a straight log roll: `path` smoothstep 0 -> 1, `roll` 0 -> 1861 deg, keyed every frame; stains 2; villagers' cheer saw 12 f |
| 4039 | boy | 'a-GAIN' (S 4038; lead 4026 = the word start) + 1: mont_clack on 4039 (1.05 -> 1 by 4046); the jupan reads y9, `ticks` 1 / 2 / gone 4039/4041/4047 |

**Swap frames (B first on screen):** 4039 boy: mont_jupan_34FL -> mont_clack; 4039 jupan: boy_hands -> y9

**Reads:** boy mont_jupan_34FL -> mont_clack (dy); jupan boy_hands -> y9 reads ticks; old roll_far reads path, roll, stains 2; bg villagers cheer

### Shot 43   frames 4072-4124   "again and"   camera push 1.0 -> 1.044 about [540, 760] (5.08 %/s linear)

| actor | drawing | what |
|---|---|---|
| boy | `mont_jupan_34FL` | THE MONTAGE LOCK: chest-up big in the foreground right by the stone, the jupan in both hands |
| boy | `mont_clack` | clacks three beads up (2 drawn ink ticks on the jupan) |
| jupan | `boy_hands` | in the boy's hands (reads the jupan state of the cut) |
| jupan | `y12` | three more year beads up |
| old | `roll_far` | small, rolling down the slope behind the boy: `path` 0-1 from the lower-left frame edge (0 = still below the edge) to the foot among the villagers (1 = behind their front row); `roll` deg = the body's turn (drawing by floor(roll / 90) % 4); `stains` |

| frame | who | what |
|---|---|---|
| 4072 | all | THE MONTAGE LOCK: every jump cut opens on the same framing (1.0 about [540, 760]) and drifts the same; roll 3: a forward somersault (roll = the tumble angle): `path` smoothstep 0 -> 1, `roll` 0 -> 1561 deg, keyed every frame; stains 2; villagers' cheer saw 12 f |
| 4087 | boy | 'a-GAIN' (S 4086; lead 4072 = the word start) + 1: mont_clack on 4087 (1.05 -> 1 by 4094); the jupan reads y12, `ticks` 1 / 2 / gone 4087/4089/4095 |

**Swap frames (B first on screen):** 4087 boy: mont_jupan_34FL -> mont_clack; 4087 jupan: boy_hands -> y12

**Reads:** boy mont_jupan_34FL -> mont_clack (dy); jupan boy_hands -> y12 reads ticks; old roll_far reads path, roll, stains 2; bg villagers cheer

### Shot 44   frames 4125-4221   "again and again,"   camera push 1.0 -> 1.08122 about [540, 760] (5.08 %/s linear)

| actor | drawing | what |
|---|---|---|
| boy | `mont_second_jupan` | the second jupan in his hands, clacking three up on it; the peddler's hand still at the edge |
| boy | `mont_jupan_34FL` | THE MONTAGE LOCK: chest-up big in the foreground right by the stone, the jupan in both hands |
| boy | `mont_full_look` | goes to clack and finds the rod full; looks at it |
| jupan | `boy_hands` | in the boy's hands (reads the jupan state of the cut) |
| old | `roll_far` | small, rolling down the slope behind the boy: `path` 0-1 from the lower-left frame edge (0 = still below the edge) to the foot among the villagers (1 = behind their front row); `roll` deg = the body's turn (drawing by floor(roll / 90) % 4); `stains` |
| jupan | `y12_second3` | the full jupan + the second one with three beads up |

| frame | who | what |
|---|---|---|
| 4125 | all | THE MONTAGE LOCK: every jump cut opens on the same framing (1.0 about [540, 760]) and drifts the same; roll 4: a cartwheel, arms and legs out like a star: `path` smoothstep 0 -> 1, `roll` 0 -> 1650 deg, keyed every frame; stains 3; villagers' cheer saw 12 f |
| 4140 | boy | 'a-GAIN' (S 4139; lead 4125 = the word start) + 1: mont_full_look on 4140 (1.05 -> 1 by 4147) |
| 4171 | boy | `peddler` 0 -> 1 out_cubic 4171-4183 (the hand enters from the right edge, sleeve and pack strap); 'a-GAIN' (S 4188) + 1: mont_second_jupan on 4189; `peddler` 1 -> 0 in_cubic 4195-4209 (it leaves). Roll 4 (cartwheel) ends behind the crowd at 4180; roll 5 (a log roll) enters from the lower-left edge on 4189 (`path` 0 on 4189 = still below the edge) |

**Swap frames (B first on screen):** 4140 boy: mont_jupan_34FL -> mont_full_look; 4189 boy: mont_full_look -> mont_second_jupan; 4189 jupan: boy_hands -> y12_second3

**Reads:** boy mont_jupan_34FL -> mont_full_look (dy); jupan boy_hands; old roll_far reads path, roll, stains 3; bg villagers cheer; boy reads peddler 0-1 (the peddler's hand from the right edge), mont_full_look -> mont_second_jupan; jupan -> y12_second3

### Shot 45   frames 4222-4307   "laughing louder every"   camera push 1.02 -> 1.09275 about [540, 800] (5.14 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `angel_cycle_2` | TOPDOWN_LOCK on the grass, laughing, the snow angel: `sweep` saw = 2 drawings (8 f each); mouth open / mid |
| old | `angel_laugh_louder` | the laugh wider, head back a little (2 sweep drawings too) |

| frame | who | what |
|---|---|---|
| 4222 | old | The cut on 'LAUGH-ing' is the beat: flat in the countdown's top-down lock (1.02, the same framing as 4 and 21-23), laughing: `sweep` saw 16 f (2 drawings), mouth open / mid every 6 f, `bob` 12 f; eyes crescents: no blink |
| 4250 | old | 'LOU-der' (S 4249) + 1: angel_laugh_louder on 4250 (1.05 -> 1 by 4257); mouth wide / open from 4250 |

**Swap frames (B first on screen):** 4250 old: angel_cycle_2 -> angel_laugh_louder

**Reads:** old angel_cycle_2 -> angel_laugh_louder reads sweep (saw), mouth (open/mid/wide/shut), bob, stains 3; bg grass flick

### Shot 46   frames 4308-4413   "time."   camera pull 1.08884 -> 1.0 about [540, 760] (5.08 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `roll_in_far` | small, rolling in to the bottom: `path` 0-1, `roll` deg; at rest from 4356, laughing (`bob`) |
| boy | `cheer_two_jupans_34FL` | at the front holding up TWO jupans, cheering: `cheer` saw (2 arm drawings) |
| villagers | `rows_cheering` | the village in rows, cheering: `cheer` saw |

| frame | who | what |
|---|---|---|
| 4308 | old | Rolling in at the cut: `path` 1 - (1 - t)^2 4308-4356 (slowing to rest at the foot), `roll` 0 -> 1080 deg; then laughing (`bob`) |
| 4338 | light | `sunset` 0 -> 1 in_out 4338-4368 (the Director's frame, 'TIME' S 4317 + 21; fit in linear light), held; the cheering loops on 12 / 18 f; boy blink 4330 |

**Swap frames (B first on screen):** none

**Reads:** boy cheer_two_jupans_34FL reads cheer (saw), dy, blink; villagers rows_cheering reads cheer; old roll_in_far reads path, roll, bob, stains 3; st['light']['sunset']

### Shot 47   frames 4414-4578   "He lived a long, happy life."   QUIET   camera pull 1.55791 -> 1.0 about [560, 1060] (12.8 %/s linear)

| actor | drawing | what |
|---|---|---|
| boy | `grown_sit_34FL` | the grown boy on the maru |
| boy | `grown_turn_smile` | turned to him, smiling (eased 14 f) |
| old | `porch_sit_later_34FR` | whiter, smiling on the porch |
| jupan | `knee_full` | on his knee, every bead up |

| frame | who | what |
|---|---|---|
| 4414 | camera | QUIET (lead: from 'He lived a long, happy life'). The sincere pull: 1.55791 -> 1.0, an out_cubic pull of 0.208 over 110 f (fast off the cut, slowing) on top of a linear drift; it never stops (>= 0.5 px a frame), and the last 55 f are drift only |
| 4477 | boy | 'HAP-py' (S 4492): the turn eases 4477-4491; blinks old 4444, 4549, boy 4458; breath both |

**Swap frames (B first on screen):** 4484 boy: grown_sit_34FL -> grown_turn_smile (eased 4477-4491: blend .5 on 4484, at rest 4491)

**Reads:** old porch_sit_later_34FR (dy, blink); boy grown_sit_34FL -> grown_turn_smile (eased), dy, blink; jupan knee_full static

### Shot 48   frames 4579-4674   "The hill never changed."   QUIET   camera push 1.0 -> 1.07861 about [560, 700] (4.96 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `stand_look_hill_34RR_later` | chest-up at the stream, looking at the hill (stays) |

| frame | who | what |
|---|---|---|
| 4579 | tag_gross | slides in from the left 4579-4589 (10 f, out_cubic) |
| 4602 | light | QUIET. `season` 0 summer -> 1 autumn in_out 4602-4616 ('NEV-er' S 4603 hedge), -> 2 winter 4624-4638 ('CHANGED' S 4625), -> 3 spring 4645-4659 (21 f later; the Director's +30 would start 20 f before the cut); each season keeps 45 %+ of summer's brightness; he stays (breath, blinks 4609) |

**Swap frames (B first on screen):** none

**Reads:** old stand_look_hill_34RR_later (dy, blink); st['light']['season'] 0-3 (summer, autumn, winter, spring; lerp between); tag_gross p 0-1 slide; bg stream

### Shot 49   frames 4675-4831   "Only the way he read the rule did."   QUIET   camera pull 1.13146 -> 1.0 about [600, 760] (5.06 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `stone_stand_later_34FL` | standing by the stone, looking down the slope |
| old | `stone_smile_later` | a small calm smile (eased 14 f) |
| stone | `at_feet` | at his feet |

| frame | who | what |
|---|---|---|
| 4715 | old | QUIET. 'READ' (S 4730 hedge): the smile eases 4715-4729; blink 4779; tag_gross fades out 4787-4797 |

**Swap frames (B first on screen):** 4722 old: stone_stand_later_34FL -> stone_smile_later (eased 4715-4729: blend .5 on 4722, at rest 4729)

**Reads:** old stone_stand_later_34FL -> stone_smile_later (eased), dy, blink; stone at_feet static; tag_gross static, out_p fade

### Shot 50   frames 4832-4979   "The same news can crush one person"   QUIET   camera push 1.0 -> 1.12592 about [480, 820] (5.14 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `past_lie_frail_34FL` | his past self under the quilt |
| door | `shut` | shut |

| frame | who | what |
|---|---|---|
| 4907 | light | QUIET. 'CRUSH' (S 4908): `dark` 0 -> 1 in_out 4907-4927, held; frail breath 2 px / 150; blink 4862; tag_crum slides in 4832-4842 |

**Swap frames (B first on screen):** none

**Reads:** old past_lie_frail_34FL (dy, blink); door shut static; st['light']['dark'] 0-1; tag_crum slide

### Shot 51   frames 4980-5062   "and free another."   QUIET   camera pull 1.06742 -> 1.0 about [620, 700] (4.93 %/s linear)

| actor | drawing | what |
|---|---|---|
| door | `half` | half open |
| door | `open_full` | slid fully open onto the sunlit hill (eased 14 f) |
| old | `doorway_stand_34RR` | standing in the doorway, strong, looking out |

| frame | who | what |
|---|---|---|
| 5002 | door + light | QUIET. 'a-NOTH-er' (S 5017 hedge): the door eases 5002-5016, `day` 0 -> 1 5002-5022, held; blink 4998; tag_crum fades out 5028-5038 |

**Swap frames (B first on screen):** 5009 door: half -> open_full (eased 5002-5016: blend .5 on 5009, at rest 5016)

**Reads:** old doorway_stand_34RR (dy, blink); door half -> open_full (eased); st['light']['day'] 0-1; tag_crum out_p fade

### Shot 52   frames 5063-5152   "A diagnosis that makes one"   QUIET   camera push 1.0 -> 1.07527 about [560, 760] (5.07 %/s linear)

| actor | drawing | what |
|---|---|---|
| diag_man | `hold_letter_34FR` | near, holding the blank letter |
| diag_man | `letter_down` | the letter lowered, shoulders dropped (eased 12 f) |
| diag_woman | `hold_letter_34FL` | far, holding the same letter |
| diag_woman | `letter_pocket` | folding it into her pocket (eased 14 f) |

| frame | who | what |
|---|---|---|
| 5108 | both | QUIET. 'MAKES' (S 5123): the woman eases 5108-5122, the man 5110-5122 (different starts, one landing); blinks man 5085, woman 5080 |

**Swap frames (B first on screen):** 5115 diag_woman: hold_letter_34FL -> letter_pocket (eased 5108-5122: blend .5 on 5115, at rest 5122); 5116 diag_man: hold_letter_34FR -> letter_down (eased 5110-5122: blend .5 on 5116, at rest 5122)

**Reads:** diag_man hold_letter_34FR -> letter_down, diag_woman hold_letter_34FL -> letter_pocket (both eased), dy, blink

### Shot 53   frames 5153-5230   "give up and another"   QUIET   camera push 1.02 -> 1.0859 about [540, 800] (5.14 %/s linear)

| actor | drawing | what |
|---|---|---|
| diag_man | `topdown_bed_letter` | TOPDOWN_LOCK in a modern bed, the letter on his chest |
| diag_man | `topdown_turn_away` | his face turned to the wall (eased 12 f: head yaw by blend) |

| frame | who | what |
|---|---|---|
| 5191 | diag_man | QUIET. Opens on the top-down lock (1.02). 'AND' (S 5204): the turn eases 5191-5203; blink 5171; breath 2 px / 150 |

**Swap frames (B first on screen):** 5197 diag_man: topdown_bed_letter -> topdown_turn_away (eased 5191-5203: blend .5 on 5197, at rest 5203)

**Reads:** diag_man topdown_bed_letter -> topdown_turn_away (eased), dy, blink

### Shot 54   frames 5231-5359   "start walking every morning."   QUIET   camera push 1.0 -> 1.1068 about [540, 720] (5.01 %/s linear)

| actor | drawing | what |
|---|---|---|
| diag_woman | `walk_up_34FL_low` | walking up the slope toward the lens: `step` saw, dy bob |

| frame | who | what |
|---|---|---|
| 5310 | light | QUIET. A steady walk (`step` 30 f, bob 2 px, `travel['park_bg']`); 'MOR-ning' (S 5311 hedge): `sun` 0 -> 1 in_out 5310-5330, held; blink 5262 |

**Swap frames (B first on screen):** none

**Reads:** diag_woman walk_up_34FL_low reads step, dy, blink; st['light']['sun']; st['travel']['park_bg']

### Shot 55   frames 5360-5488   "A layoff that ends one career"   QUIET   camera pull 1.10951 -> 1.0 about [560, 800] (5.13 %/s linear)

| actor | drawing | what |
|---|---|---|
| layoff_woman | `sit_step_blouse_34FR` | on the step with the box, staring |
| layoff_woman | `lamp_lift` | the desk lamp lifted out, looking at it (eased 12 f) |
| box | `desk_things` | the box of desk things |

| frame | who | what |
|---|---|---|
| 5440 | layoff_woman | QUIET. 'ca-REER' (S 5453 hedge): the lift eases 5440-5452; blink 5390. Ends on 1.0 about [560, 800] = 56's first framing (the match on the box) |

**Swap frames (B first on screen):** 5446 layoff_woman: sit_step_blouse_34FR -> lamp_lift (eased 5440-5452: blend .5 on 5446, at rest 5452)

**Reads:** layoff_woman sit_step_blouse_34FR -> lamp_lift (eased), dy, blink; box desk_things static

### Shot 56   frames 5489-5588   "and starts a business."   QUIET   camera push 1.0 -> 1.0847 about [560, 800] (5.13 %/s linear)

| actor | drawing | what |
|---|---|---|
| layoff_woman | `stand_apron_34FR` | behind the box-counter in a rust apron |
| layoff_woman | `apron_hand_tray` | handing the paper tray across, smiling (eased 12 f) |
| customer | `edge_34RL` | at the edge |
| customer | `take_tray` | taking the tray (eased 12 f, 3 f after) |
| box | `counter` | the box as the stall counter |

| frame | who | what |
|---|---|---|
| 5518 | layoff_woman + customer | QUIET. Opens on 55's framing (1.0 about [560, 800]). 'BUS-iness' (S 5531): she eases 5518-5530; the customer 5533-5545 (react 3 f after); steam 50 f; blinks 5505, 5567 |

**Swap frames (B first on screen):** 5524 layoff_woman: stand_apron_34FR -> apron_hand_tray (eased 5518-5530: blend .5 on 5524, at rest 5530); 5539 customer: edge_34RL -> take_tray (eased 5533-5545: blend .5 on 5539, at rest 5545)

**Reads:** layoff_woman stand_apron_34FR -> apron_hand_tray, customer edge_34RL -> take_tray (eased), dy, blink; box counter static; bg steam

### Shot 57   frames 5589-5658   "So before you lie down"   QUIET   camera push 1.0 -> 1.05932 about [520, 820] (5.16 %/s linear)

| actor | drawing | what |
|---|---|---|
| old | `doorway_ots_later` | his cheek and shoulder big in the near right, looking into the room |
| old | `doorway_eyes_down` | his eyes dropped to the mat (eased 10 f) |
| mat | `empty_jupan` | the empty mat with the jupan |

| frame | who | what |
|---|---|---|
| 5618 | old | QUIET. 'LIE' (S 5629): the eyes ease down 5618-5628; blink 5603; breath |

**Swap frames (B first on screen):** 5623 old: doorway_ots_later -> doorway_eyes_down (eased 5618-5628: blend .5 on 5623, at rest 5628)

**Reads:** old doorway_ots_later -> doorway_eyes_down (eased), dy, blink; mat empty_jupan static

### Shot 58   frames 5659-5739   "and start counting,"   QUIET   camera push 1.02 -> 1.08847 about [540, 800] (5.14 %/s linear)

| actor | drawing | what |
|---|---|---|
| mat | `empty_topdown` | TOPDOWN_LOCK: the yo and the folded-back quilt, empty |
| jupan | `on_quilt_y2m10` | alone where his chest was, 2+10 |

| frame | who | what |
|---|---|---|
| 5695 | light | QUIET. The empty top-down lock (1.02). 'COUNT-ing' (S 5696): `dim` 0 -> 1 in_out 5695-5715, held; dust drifts (120 f) |

**Swap frames (B first on screen):** none

**Reads:** mat empty_topdown, jupan on_quilt_y2m10 static; st['light']['dim']; bg dust drift

## End card

Frames 5935-6120: the standard UNLEARN card; no beats.

## Changes from the Director's plan

- Every beat moved from the word start to the stressed vowel S (jokes land S+1, other beats arrive S-1, reactions 2-4 f after). Vowels late against the Director's frames: 'three' 983 (965), 'shaking' 1178, 'eleven' 2120, 'ten' 2270, the four 'again's 4038/4086/4139/4188 (+12-16).
- 4: he rolls in (ADD `roll_in_topdown`) and lands `flat_back_swirl` on 'flat' 332 with the one jolt (12 px, 8 f, down), instead of lying flat at the cut.
- 20: the hands rise to the chest on an out_cubic 1899-1915 (ADD `hands_fold_chest_high`).
- 21: the lead's 'Three' at 1963 is the cut; the vowel is 1975, so the flick lands 1976, 13 f after the cut (edge exempt). 22/23 likewise on 'eleven' 2121 and 'ten' 2271.
- 27: the door must start 9 f after the cut (2638) to arrive on 'visit' 2648 (edge exempt).
- 31-33: 'once', 'three' and 'how many' are cuts; the tier steps are the cuts plus the light, the drawings land on the next stressed words.
- 34: the blaze starts 10 f after the cut on 'twice' (3265) (edge exempt).
- 36: the Director's cut is 3430 (word start of 'wide'); the lead wants the bolt-upright on the vowel 3436. Kept the cut, added a brow hit at 3438. Recommend moving the cut to 3436-3437.
- 39: ADD `trust_fall_30` between the stand and `trust_fall_70` (a 2-drawing fall: 30 deg at 3736, 70 deg at 3742).
- 43/44: the boy's beats are 14 f after the jump cuts (edge exempt); accents in 44 are 49 f apart (the lead's words).
- 48: spring starts at 4645 (Director's +30 would have started 20 f before the cut).
- Every locked shot drifts (lead: >= 0.5 px a frame everywhere).

## Stress table (beat words)

| word | text | word starts | S (stressed vowel) | how read |
|---|---|---|---|---|
| 4 | tripped | 52 | 61 | TRIPPED: t burst 53-54, r 55-60, i 61 |
| 12 | grassy | 204 | 209 | GRAS-sy: g 205-208, a 209 |
| 16 | flat | 315 | 331 | FLAT: f 316-330, a 331 (lead: vowel 330) |
| 19 | back, | 367 | 369 | BACK: b 368, a 369 |
| 24 | up, | 463 | 466 | UP: hedge: 'sat up' voiced; t dip 465, u 466 (loudest onset 466.5) |
| 28 | white. | 553 | 562 | WHITE: w 553-561, ai 562 (lead/Editor 561) |
| 38 | hill. | 790 | 794 | HILL: h 788-793, i 794 |
| 47 | three | 964 | 983 | THREE: th 966-977, r 978-982, ee 983 (Editor 964 is the end of 'only') |
| 51 | live. | 1044 | 1045 | LIVE: l 1044, i 1045 |
| 55 | shaking. | 1161 | 1178 | SHA-king: sh 1164-1176, ei 1178 |
| 59 | bed, | 1272 | 1278 | BED: b closure 1275-1276, burst 1277, e 1278 |
| 62 | didn't | 1340 | 1342 | DID-n't: d 1340-1341, i 1342 |
| 70 | talking. | 1527 | 1536 | TALK-ing: t burst 1529, aspiration 1530-1535, aw 1536 |
| 73 | begged | 1642 | 1643 | BEG-ged: b 1642, e 1643 |
| 76 | worked. | 1728 | 1739 | WORKED: hedge: 'nothing worked' voiced; w 1729-1738, or 1739 (loudest onset) |
| 81 | there, | 1862 | 1869 | THERE: th 1864-1868, ea 1869 |
| 82 | counting. | 1899 | 1906 | COUNT-ing: k 1900-1903 (burst 1902), ou 1906 (the word starts on the cut 1899) |
| 83 | Three | 1963 | 1975 | THREE: th 1964-1968, r 1969-1974, ee 1975 (lead/Editor 1963 = the word start = the cut) |
| 88 | eleven | 2113 | 2120 | e-LEV-en: hedge: voiced from 'and'; l dip 2117, e 2120 (nucleus 2122.5) (lead 2113 = the word start) |
| 93 | ten. | 2265 | 2270 | TEN: t burst 2266, aspiration 2267-2269, e 2270 (lead 2265 = the word start) |
| 96 | day | 2381 | 2388 | DAY: d closure 2383-2386, burst 2387, ei 2388 |
| 103 | boy | 2573 | 2581 | BOY: b closure 2578-2580, oi 2581 |
| 109 | visit. | 2647 | 2649 | VIS-it: v 2647-2648, i 2649 |
| 113 | rule | 2730 | 2733 | RULE: hedge: 'the rule' voiced flat; u put at 2733 (onset 2732.5) |
| 124 | question. | 2944 | 2950 | QUES-tion: k 2945, w 2946-2949, e 2950 |
| 127 | once | 3039 | 3039 | ONCE: w 3037-3038, o 3039 (lead 3039) |
| 131 | years, | 3116 | 3118 | YEARS: y 3116-3117, ea 3118 |
| 136 | get | 3213 | 3218 | GET: g closure 3213-3215, burst 3216, e 3218 |
| 140 | twice? | 3255 | 3264 | TWICE: t burst 3257, w 3258-3263, ai 3264 (lead/Editor 3263) |
| 144 | eyes | 3389 | 3394 | EYES: z of 'man's' to 3388, glottal dip 3391-3392, ai 3394 |
| 146 | wide. | 3430 | 3437 | WIDE: w 3430-3436, ai 3437 (lead/Editor 3436; the Director's cut 3430 is the word start) |
| 151 | blanket, | 3541 | 3542 | BLAN-ket: b 3541, a 3542 |
| 157 | hill, | 3648 | 3654 | HILL: h 3649-3653, i 3654 |
| 161 | fall. | 3727 | 3741 | FALL: f 3729-3740, aw 3741 |
| 169 | bottom, | 3901 | 3904 | BOT-tom: b closure 3901-3902, burst 3903, o 3904 |
| 172 | up, | 3977 | 3979 | UP: k of 'back' 3978, u 3979 |
| 174 | again, | 4026 | 4038 | a-GAIN: a 4026-4031, g closure 4032-4036, burst 4037, ai 4038 (lead 4026 = the word start) |
| 175 | again | 4072 | 4086 | a-GAIN: a 4074-4077, g closure 4078-4083, burst 4084-4085, ai 4086 (lead 4072 = the word start = the cut) |
| 177 | again | 4125 | 4139 | a-GAIN: a 4126-4129, g closure 4130-4136, burst 4137-4138, ai 4139 (lead 4125 = the word start = the cut) |
| 179 | again, | 4172 | 4188 | a-GAIN: a 4173-4176, g closure 4177-4185, burst 4186-4187, ai 4188 (lead 4172 = the word start) |
| 180 | laughing | 4222 | 4224 | LAUGH-ing: l 4223, au 4224 (the cut 4222 is on the word) |
| 181 | louder | 4246 | 4249 | LOU-der: l 4247-4248, ou 4249 |
| 183 | time. | 4308 | 4317 | TIME: t closure 4311-4313, burst 4314, ai 4317 |
| 188 | happy | 4479 | 4492 | HAP-py: h 4480-4491 (long breathy h), a 4492 |
| 192 | never | 4598 | 4603 | NEV-er: hedge: 'hill never' voiced; n to 4602, e 4603 |
| 193 | changed. | 4614 | 4625 | CHANGED: ch 4618-4624, ei 4625 |
| 198 | read | 4725 | 4730 | READ: hedge: 'he read' voiced; r to 4729, ee 4730 (loudest nucleus 4731.5) |
| 206 | crush | 4895 | 4908 | CRUSH: k 4896-4900, r 4901-4907, u 4908 |
| 211 | another. | 5007 | 5017 | a-NOTH-er: hedge: voiced from 'free'; n 5013-5016, o 5017 (nucleus 5019.5) |
| 215 | makes | 5120 | 5123 | MAKES: m 5120-5122, ei 5123 |
| 219 | and | 5202 | 5204 | AND: a 5203-5204 (the Director's word) |
| 224 | morning. | 5307 | 5311 | MOR-ning: hedge: 'every morning' voiced flat; m to 5310, or 5311 |
| 230 | career | 5440 | 5453 | ca-REER: k 5445-5446, aspiration 5447-5450, a 5451, r, ee put at 5453 (nucleus 5452) |
| 234 | business. | 5527 | 5531 | BUS-iness: b 5529-5530, i 5531 |
| 238 | lie | 5627 | 5629 | LIE: l 5627-5628, ai 5629 |
| 242 | counting, | 5689 | 5696 | COUNT-ing: k 5691-5693, ou 5696 |
| 245 | up | 5777 | 5780 | UP: k of 'back' 5778, u 5780 |
| 249 | rule | 5844 | 5850 | RULE: hedge: 'the rule' voiced flat; u put at 5850 (onset 5854 of the loudest nucleus) |
| 250 | again. | 5861 | 5870 | a-GAIN: a 5861-5866, g 5867-5869, ai 5870 (lead 5861 = the word start) |

## Landing check (through build/timeline.py)

| shot | word | S | rule | planned | shown | window | gag | what |
|---|---|---|---|---|---|---|---|---|
| 1 | tripped | 61 | gag | 62 | 62 | 61-64 | G1 | G1: the trip drawing on 'TRIP-ped' (2 f, 1.05 -> 1 over 6 f) |
| 1 | tripped | 61 | gag | 62 | 62 | 61-64 |  | the stick leaves his hand (same frame), then flies on its arc every frame |
| 3 | grassy | 209 | gag | 210 | 210 | 209-212 | G1 | G1: the bouncing jupan overtakes him on 'GRAS-sy' (its path passes his) |
| 4 | flat | 331 | gag | 332 | 332 | 331-334 | G1 | G1: he slaps down flat on 'FLAT' (contact, 1 f) + the one camera jolt |
| 4 |  | None | free | 381 | 381 | 380-382 | G1 | G1: the jupan lands flat on his chest a beat late (the Director's 'back' + 14; it starts falling on 'BACK' S 369) |
| 4 |  | None | free | 389 | 389 | 388-390 |  | his eye dots roll down to it (8 f after the landing: the Director's) |
| 5 | up, | 466 | beat | 465 | 465 | 463-467 |  | he turns his head and looks back up the slope at the stone (eased 14 f, arrives on the vowel) |
| 6 | white. | 562 | beat | 561 | 561 | 559-563 |  | the cheeks start to drain on the vowel of 'WHITE' (24 f, slow and plain, no overshoot) |
| 6 | white. | 562 | beat | 561 | 561 | 559-563 |  | the cloud shadow starts to cool the light (30 f, linear light, held at 1) |
| 8 | hill. | 794 | beat | 793 | 793 | 791-795 |  | the stone set, he bows his head a little, eyes closed (eased 12 f, no overshoot) |
| 10 | three | 983 | beat | 982 | 982 | 980-984 |  | one ball hand pushes THREE year beads up the rod (one eased 12 f sweep, no clack overshoot) |
| 11 | live. | 1045 | beat | 1044 | 1044 | 1042-1046 |  | the hill's long shadow starts to slide over him (eased 20 f; linear light, 45 %+ of the start) |
| 12 | shaking. | 1178 | beat | 1177 | 1177 | 1175-1179 |  | he glances back over his shoulder at the hill (eased 12 f, still walking) |
| 13 | bed, | 1278 | beat | 1277 | 1277 | 1275-1279 |  | he pulls the quilt up to his chin (eased 12 f) |
| 14 | didn't | 1342 | beat | 1341 | 1341 | 1339-1343 |  | the light through the door starts to fall from grey day to blue dusk (eased 20 f) |
| 16 | talking. | 1536 | beat | 1535 | 1535 | 1533-1537 |  | the son's mouth stops and he waits (eased 10 f, no overshoot) |
| 17 | begged | 1643 | beat | 1642 | 1642 | 1640-1644 |  | the three lean in: the son arrives on the vowel, the daughter-in-law 3 f and the girl 6 f later (eased 12 f each, no overshoot) |
| 18 | worked. | 1739 | beat | 1738 | 1738 | 1736-1740 |  | the paper door slides shut (eased 14 f, arrives on the vowel); the light narrows to a strip across his eyes |
| 19 | there, | 1869 | beat | 1868 | 1868 | 1866-1870 |  | one day-night-day sweep across the floor starts (20 f, linear; the night kept above 45 % of the day) |
| 20 |  | None | free | 1915 | 1915 | 1914-1916 |  | the jupan settles on his chest and both hands fold on it (moving at the cut, out_cubic, at rest on the Director's 1915) |
| 21 | Three | 1975 | gag | 1976 | 1976 | 1975-1978 | G3 | G3: one hand unfolds and gives the third year bead a small push home (2 f, no overshoot: deadpan) |
| 21 | Three | 1975 | gag | 1976 | 1976 | 1975-1978 |  | the jupan reads y3m0 from here (latched), two drawn ink ticks |
| 22 | eleven | 2120 | gag | 2121 | 2121 | 2120-2123 | G3 | G3: the one arm sweep: one year bead down and eleven month beads up in one move (2 f, no overshoot: deadpan) |
| 22 | eleven | 2120 | gag | 2121 | 2121 | 2120-2123 |  | the jupan reads y2m11 from here (latched), two drawn ink ticks |
| 23 | ten. | 2270 | gag | 2271 | 2271 | 2270-2273 | G3 | G3: ONE month bead flicked down, the smallest move of the three (2 f, no overshoot: deadpan) |
| 23 | ten. | 2270 | gag | 2271 | 2271 | 2270-2273 |  | the jupan reads y2m10 from here (latched), two drawn ink ticks |
| 24 | day | 2388 | beat | 2387 | 2387 | 2385-2389 |  | the room starts to dim a step (eased 20 f) |
| 26 | boy | 2581 | beat | 2580 | 2580 | 2578-2582 |  | he turns toward the house (eased 12 f), the braid trailing 4 f |
| 27 | visit. | 2649 | beat | 2648 | 2648 | 2646-2650 |  | the door slides open and the boy's face appears (eased 10 f, arrives on the vowel); daylight floods the floor |
| 28 | rule | 2733 | beat | 2732 | 2732 | 2730-2734 |  | his eyes slide to the jupan (pupils lead, 7 f) and one brow lifts (eased 10 f, arrives on the vowel) |
| 30 | question. | 2950 | beat | 2949 | 2949 | 2947-2951 |  | the boy raises one hand by his face, the tilt deepens (eased 12 f) |
| 30 | question. | 2950 | react | 2952 | 2952 | 2950-2953 |  | the old man's eyes start to turn to him 3 f after the boy arrives (eased 10 f) |
| 31 | once | 3039 | gag | 3040 | 3040 | 3039-3042 | G4 | G4: on 'ONCE' he pushes the year beads up to THREE and sweeps the months down (2 f, 1.05 -> 1 over 6 f) |
| 31 | once | 3039 | gag | 3040 | 3040 | 3039-3042 |  | the beads go to 3+0 with the swap (two ink ticks) |
| 32 | years, | 3118 | gag | 3119 | 3119 | 3118-3121 | G4 | G4: on 'YEARS' he raises the jupan to show it; a soft warm glow round his head (2 f, 1.05 -> 1 over 6 f) |
| 32 |  | None | free | 3097 | 3097 | 3096-3098 |  | G4: the tier steps up on the cut on 'three' (closer framing + the light at 0.5) |
| 33 | get | 3218 | gag | 3219 | 3219 | 3218-3221 | G4 | G4: on 'GET' his tilt straightens: chin level, half-lidded clever eyes, a small closed smile (2 f, 1.05 -> 1 over 6 f) |
| 33 | get | 3218 | react | 3222 | 3222 | 3220-3223 |  | the glow reaches the old man's face (3 f after the boy) |
| 33 |  | None | free | 3176 | 3176 | 3175-3177 |  | G4: the tier steps up on the cut on 'how many' (closer framing + the light at 0.75) |
| 34 | twice? | 3264 | gag | 3265 | 3265 | 3264-3267 | G4 | G4 REVEAL: the rays grow and the door goes white-gold, starting on the vowel of 'TWICE' (eased 12 f, held through the pause) |
| 35 | eyes | 3394 | beat | 3393 | 3393 | 3391-3395 |  | his eye dots slide from the ceiling to the jupan (eased 10 f, arrives on the vowel) |
| 36 | wide. | 3437 | gag | 3438 | 3438 | 3437-3440 | G5b | G5b MAIN TURN: the brows shoot up on the vowel of 'WIDE' (2 f, 1.08 -> 1 over 6 f), the cut 7 f before it is the hit |
| 37 | blanket, | 3542 | gag | 3543 | 3543 | 3542-3545 | G5b | G5b: on_boy on 'BLAN-ket' (all three on one frame) |
| 37 | blanket, | 3542 | gag | 3543 | 3543 | 3542-3545 |  | G5b: under_quilt_hand_up on 'BLAN-ket' (all three on one frame) |
| 37 | blanket, | 3542 | gag | 3543 | 3543 | 3542-3545 |  | G5b: rise_one_knee_34FR on 'BLAN-ket' (all three on one frame) |
| 38 | hill, | 3654 | gag | 3655 | 3655 | 3654-3657 | G6 | G6: the son turns his whole body to watch him go (2 f, 1.05 -> 1) |
| 39 |  | None | free | 3736 | 3736 | 3735-3737 |  | the stiff tip starts: 30 degrees (6 f before the vowel; the Director's 3 drawings over 12 f) |
| 39 | fall. | 3741 | gag | 3742 | 3742 | 3741-3744 | G6 | G6 TRUST FALL: the plank at 70 degrees on 'FALL' (1.04 -> 1 over 4 f), held through the pause |
| 40 | bottom, | 3904 | gag | 3905 | 3905 | 3904-3907 | G6 | G6: he lands flat at the bottom of the frame on 'BOT-tom' and bounces once (8 f), the stain clear |
| 41 | up, | 3979 | gag | 3980 | 3980 | 3979-3982 | G6 | G6: the jige farmer turns his whole body to watch (2 f, 1.05 -> 1) |
| 42 | again, | 4038 | gag | 4039 | 4039 | 4038-4041 | G6 | G6: mont_clack on 'a-GAIN' (2 f, 1.05 -> 1 over 6 f) |
| 42 | again, | 4038 | gag | 4039 | 4039 | 4038-4041 |  | the jupan reads y9 (two ink ticks) |
| 43 | again | 4086 | gag | 4087 | 4087 | 4086-4089 | G6 | G6: mont_clack on 'a-GAIN' (2 f, 1.05 -> 1 over 6 f) |
| 43 | again | 4086 | gag | 4087 | 4087 | 4086-4089 |  | the jupan reads y12 (two ink ticks) |
| 44 | again | 4139 | gag | 4140 | 4140 | 4139-4142 | G6 | G6: mont_full_look on 'a-GAIN' (2 f, 1.05 -> 1 over 6 f) |
| 44 | again, | 4188 | gag | 4189 | 4189 | 4188-4191 | G6 | G6: the peddler's hand hands him a second jupan; he clacks three up on it |
| 44 | again, | 4188 | gag | 4189 | 4189 | 4188-4191 |  | the jupan reads 12 + 3 (two ink ticks) |
| 45 |  | None | free | 4222 | 4222 | 4221-4223 | G6 | G6: the cut on 'LAUGH-ing' (S 4224) lands him flat in the countdown pose, laughing (the lead's 4222) |
| 45 | louder | 4249 | gag | 4250 | 4250 | 4249-4252 | G6 | G6: the louder laugh on 'LOU-der' (2 f, 1.05 -> 1) |
| 46 |  | None | free | 4338 | 4338 | 4337-4339 |  | the light starts to warm to sunset amber ('TIME' + 21 = the Director's 4338; eased 30 f; held through the pause) |
| 47 | happy | 4492 | beat | 4491 | 4491 | 4489-4493 |  | the grown boy turns to him and smiles (eased 14 f, no overshoot) |
| 48 | never | 4603 | beat | 4602 | 4602 | 4600-4604 |  | autumn: the slope starts to turn red-gold (eased 14 f) |
| 48 | changed. | 4625 | beat | 4624 | 4624 | 4622-4626 |  | winter: snow on the slope starts (eased 14 f; season 1 -> 2) |
| 48 |  | None | free | 4589 | 4589 | 4588-4590 |  | source tag 'Gross, 1998' slides in from the left (10 f, out_cubic) from the Director's 4579 |
| 49 | read | 4730 | beat | 4729 | 4729 | 4727-4731 |  | a small calm smile (eased 14 f) |
| 50 | crush | 4908 | beat | 4907 | 4907 | 4905-4909 |  | the door's light starts to fade to cool dark (eased 20 f) |
| 50 |  | None | free | 4842 | 4842 | 4841-4843 |  | source tag 'Crum et al., 2013' slides in from the left (10 f, out_cubic) from the Director's 4832 |
| 51 | another. | 5017 | beat | 5016 | 5016 | 5014-5018 |  | the door slides fully open (eased 14 f); daylight runs up the wall |
| 52 | makes | 5123 | beat | 5122 | 5122 | 5120-5124 |  | he lowers the letter, shoulders drop; she folds hers into her pocket (both eased, landing together: the same news, two readings) |
| 53 | and | 5204 | beat | 5203 | 5203 | 5201-5205 |  | he turns his face to the wall (eased 12 f) |
| 54 | morning. | 5311 | beat | 5310 | 5310 | 5308-5312 |  | the sun's edge starts to clear the crest behind her (eased 20 f) |
| 55 | career | 5453 | beat | 5452 | 5452 | 5450-5454 |  | she lifts the desk lamp out of the box and looks at it (eased 12 f) |
| 56 | business. | 5531 | beat | 5530 | 5530 | 5528-5532 |  | she hands her first order across and smiles (eased 12 f) |
| 56 | business. | 5531 | react | 5533 | 5533 | 5531-5534 |  | the customer starts to take the tray 3 f after (eased 12 f) |
| 57 | lie | 5629 | beat | 5628 | 5628 | 5626-5630 |  | his eyes drop to the empty mat (eased 10 f) |
| 58 | counting, | 5696 | beat | 5695 | 5695 | 5693-5697 |  | the grey light starts to dim a step (eased 20 f) |
| 59 | up | 5780 | beat | 5779 | 5779 | 5777-5781 |  | the sun's edge starts to break over the ridge as he reaches the stone (eased 20 f) |
| 60 | rule | 5850 | beat | 5849 | 5849 | 5847-5851 |  | he lifts the jupan into the light (eased 12 f) |
| 60 | again. | 5870 | beat | 5869 | 5869 | 5867-5871 |  | ONE year bead flicked UP, slow and sincere (eased 16 f, no overshoot), a small smile |
| 60 | again. | 5870 | beat | 5869 | 5869 | 5867-5871 |  | the jupan reads 3+10 |
