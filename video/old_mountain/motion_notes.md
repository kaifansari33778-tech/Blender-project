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
