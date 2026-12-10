# dog_farmer: motion notes for the Choreographer (from the Director)

Director, 2026-12-10, written by `work/director_shotlist_full.py` from `shotlist_full.json`. You write `beats_full.json` (read by `build/timeline.py`, format: video/musashi/beats_spec.md section M; model: video/fish_market/beats_full.json) and your own motion notes for the Artists. Global frames at 60 fps; voice v2 locked (5699 frames, end card from 5516).

## Rules for this video

- Motion grammar (REFERENCE_MOTION_RULES, user 2026-12-05): pose, hand and face changes are 1-2 f swaps to NEW drawings, held on twos, with a small overshoot and a 4-8 f settle in the gag stretches; only the camera, rain, steam, the bubble and light move smoothly. Big changes (the snap, the lift, sitting on the step, asleep at the stove) are cuts to new drawings.
- SINCERE stretches (7-14, 22-34, 44-52): no overshoot, no pop, eases of 12-14 f; light, breath, rain and steam carry the holds.
- No beat in the first 15 f after a cut or the last 24 f before the next (the generator checks it). Jokes land on the stressed word + 1 f.
- Holds must live: breathing 2-3 px over 120-150 f, blinks of 3 f (never on the frozen dog in 2, the stare in 28 or the shocked farmer in 3), a camera drift of at least 0.5 px a frame except the locked shots (3, 16-18, 24, 26, 27, 35-37, 40-43, 47).
- The freeze (2) is held still: no breath, no blink for its last 30 f. The thump (18) is ONE thump and then no tail motion at all.
- No shake anywhere (hard cuts only; the bites are cuts on 'bit').
- The memory drain (29-31) is a smooth light ramp to grey over 40 f, never a flash.
- The 1.2 s beat after 'expected.' (f4525-4593) is held on 43: her flat look lands by f4569, then breath only.

## The beats and frames, shot by shot

Every beat below is already anchored to its word in words.json (index i) and placed at word frame + offset; joke beats are +1 (the lead's rule). Window per shot: no beat in the first 15 f after the cut or the last 24 f before the next cut (the generator checks it). `set` = the drawing the Artist swaps to on that beat; you own the frames either side (wind-up, overshoot, settle).

### Shot 1  f0-108 (1.82 s)  LOW INSIDE THE KENNEL RUN, out through the open mesh gate: the raw bone arcing in toward the lens, the plump dog big in the foreground, the farmer's smile beyond

- Words: "A farmer threw a bone into his"
- Camera: push 1.00 -> 1.06 about [540, 760] (slow push in, about 3.3 % a second (no fast zoom: the hook is played straight))
- Actors at the cut: dog = `lying_34rear_plump` (foreground left); farmer = `toss_follow_34F_low` (beyond the gate); bone = `in_air` (the raw knuckle bone); stack = `set_stacked` (crate, cloth, basin, bowl)
- **f62** (i5 'bone' f61 +1) [move] the bone lands on the straw between the dog's front paws (eased arc 12 f, one small settle drawing); his ears twitch forward  -> set bone=`landed`, dog=`lying_34rear_ears_fwd`
- Overlay `tag_parable` (source_tag 'A parable'): in at f0, on from frame 0, no slide (frame 1 stays clean of motion)
- Notes: The toss follow-through is the cut drawing (held); the bone flies on one smooth eased arc and settles on 'bone' + 1; nothing else moves but breath, the lamp flicker and straw dust in the light.


### Shot 2  f109-223 (1.92 s)  CLOSE ON THE DOG'S FACE AT THE MESH, low just outside it: the bone under his nose, then the freeze

- Words: "dog's cage, and the dog"
- Camera: push 1.00 -> 1.05 about [540, 700] (slow push in, then dead still for the last 20 f (the freeze))
- Actors at the cut: dog = `lying_34F_close` (the bone under his chin); bone = `landed`
- **f183** (i10 'and' f182 +1) [swap] THE FREEZE: 2 f swap to the guard drawing (ears pinned, head over the bone, whale eye, lip crack); no overshoot, held still: the stillness is the warning  -> set dog=`guard_freeze_34F`
- Overlay `tag_parable` (source_tag 'A parable'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: The freeze is a held drawing: no breathing for the last 30 f, no blink; the camera stops with it.


### Shot 3  f224-292 (1.15 s)  THE SNAP, low profile at the gate: the dog's jaws closing on the farmer's ball hand still inside the gate

- Words: "bit him."
- Camera: locked 1.00 -> 1.00 about [600, 760] (locked: the cut is the hit (no shake: hard cuts only, no shake))
- Actors at the cut: dog = `snap_profile_R`; farmer = `bitten_34FL_high` (cut by the top edge)
- no beat: the picture is complete at the cut
- Overlay `tag_parable` (source_tag 'A parable'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: The cut lands on the strike drawing (the wind-up is shot 2's freeze). Hold it still 20 f, then breath only; the farmer's eyes are the swap at the cut.


### Shot 4  f293-420 (2.13 s)  TWO IN DEPTH OUTSIDE THE MESH, slightly low: the farmer big front right, half-bent, his bitten hand pulled to his chest; the dog mid-ground behind the mesh, ears pinned

- Words: "Not a warning, a real bite,"
- Camera: pull 1.05 -> 1.00 about [620, 700] (slow pull back (alternates with 2's push))
- Actors at the cut: farmer = `halfbent_34FL_smile`; dog = `guard_lying_34FR_mid` (behind the mesh)
- **f311** (i17 'warning,' f310 +1) [swap] the farmer's eyes go round (2 f swap, no overshoot), the smile stays  -> set farmer=`halfbent_34FL_roundeyes`
- Notes: Tiny (lead decision 5): only the eyes swap; hold 40 f still after it.


### Shot 5  f421-538 (1.97 s)  INSERT AT HIS EYE LINE: the bitten ball hand turned to the lens, a neat ring of tooth dents; his face soft behind, pursing to blow

- Words: "right on his hand."
- Camera: push 1.00 -> 1.04 about [560, 700] (slow push with a rack from the hand to his face by f470)
- Actors at the cut: farmer = `hand_insert_34FL` (hand to lens)
- **f457** (i24 'hand.' f456 +1) [swap] he blows on the hand: 2 breath puffs (drawn puffs, on twos); his brows lift a notch  -> set farmer=`blow_34FL`
- Notes: Puffs on twos, then hold 30 f; lead: keep it tiny, no mugging.


### Shot 6  f539-666 (2.13 s)  HIGH WIDE OVER THE YARD: the farmer small by the kennel gate, his face turned up as the dusk drains cold and the first rain streaks in

- Words: "But here's the part that hurts."
- Camera: pull 1.06 -> 1.00 about [560, 900] (slow pull back (lonelier))
- Actors at the cut: farmer = `stand_hand_chest_upturned_wide`; dog = `run_dark_far`; yard = `dusk_violet`
- **f591** (i30 'hurts.' f591 +0) [light] the dusk drains to cold blue over 40 f (linear-light fit, the end state keeps 45 %+ of the start brightness) and rain streaks fade in  -> set yard=`rain_dusk`
- Notes: The drain is a smooth light ramp (no flash); breath only on the farmer.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 7  f667-793 (2.12 s)  THE SAME CLOSE AS 2, NOW ON THE ROAD: the dog's thin soaked face at asphalt level, the empty road running away behind him to a pale break in a storm sky

- Words: "One month earlier, that same dog"
- Camera: push 1.00 -> 1.04 about [520, 720] (slow push)
- Actors at the cut: dog = `thin_wet_head_34FR_road`
- **f746** (i35 'same' f746 +0) [swap] his eye opens a crack, one catchlight (eased 12 f): alive  -> set dog=`thin_wet_head_eye_open`
- Notes: Rain is a sliding layer (smooth); the eye swap eased (sincere, no overshoot).
- Quiet: yes (no bounce, no pop, no gag)

### Shot 8  f794-866 (1.22 s)  EXTREME CLOSE FROM ABOVE: one half-shut amber eye and the tilted tan pip, rain beading on the black fur

- Words: "was dying,"
- Camera: push 1.00 -> 1.03 about [520, 760] (very slow push)
- Actors at the cut: dog = `thin_wet_eye_ecu_high`
- no beat: the picture is complete at the cut
- Notes: Only rain beads slide and one slow blink (6 f, half): nothing else.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 9  f867-994 (2.13 s)  TOP-DOWN OVER THE VERGE: the thin dog curled on his side in the wet grass at the asphalt edge, ribs as shadow ridges, rain rings in a puddle

- Words: "skin and bones, lying in the rain"
- Camera: rotate-push 1.00 -> 1.04 about [540, 800] (slow push with a 2-degree turn)
- Actors at the cut: dog = `thin_wet_side_top_a`
- **f940** (i42 'lying' f940 +0) [cycle] the shiver starts: a 2-drawing shiver cycle on twos (sincere, small)  -> set dog=`['thin_wet_side_top_a', 'thin_wet_side_top_b']`
- Notes: Rain rings loop; the shiver cycle on twos; no camera shake.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 10  f995-1108 (1.90 s)  OVER THE FARMER'S SHOULDER, low: his cheek, cap and the red-check scarf big at the right edge; the dog a dark curl on the verge ahead

- Words: "by the side of the road."
- Camera: push 1.00 -> 1.05 about [480, 860] (slow push toward the dog)
- Actors at the cut: farmer = `ots_34rear_walk`; dog = `thin_wet_curl_mid`
- **f1041** (i51 'road.' f1041 +0) [swap] the farmer stops; his head turns further to profile, brows lift in the middle (worried)  -> set farmer=`ots_profile_worried`
- Notes: He walks in from 1 step out of frame (slide 12 f), stops on 'road'.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 11  f1109-1191 (1.38 s)  LOW AT THE VERGE: the farmer kneeling, lifting the dog to his chest, wrapping him in the red-check scarf

- Words: "The farmer picked him up,"
- Camera: pull 1.04 -> 1.00 about [560, 760] (slow pull back)
- Actors at the cut: farmer = `kneel_lift_34FR_low`; dog = `wrapped_thin_wet`
- no beat: the picture is complete at the cut
- Notes: One breath cycle; rain layer. No beat (1.4 s).
- Quiet: yes (no bounce, no pop, no gag)

### Shot 12  f1192-1250 (0.98 s)  PROFILE TRACK along the road: the farmer walking screen-right in the rain with the bundle, the dog's face peeking from the scarf, the farmhouse window glowing far ahead

- Words: "carried him home,"
- Camera: track 1.00 -> 1.00 about [540, 800] (camera tracks with him (pan_x on the background, 3 px a frame))
- Actors at the cut: farmer = `walk_carry_profile_R`; dog = `wrapped_thin_wet_peek`
- no beat: the picture is complete at the cut
- Notes: A 2-drawing walk cycle on threes (a walk is a small move); the background pans.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 13  f1251-1337 (1.45 s)  HIGH AT THE DOORSTEP under the eave: the chipped enamel bowl of torn bread set down by lamplight, the thin wet dog eating lying down, the farmer's hand still on the rim

- Words: "and gave him bread."
- Camera: push 1.00 -> 1.04 about [520, 860] (slow push)
- Actors at the cut: dog = `thin_wet_lying_bowl_34FL`; bowl = `bread`; farmer_hand = `on_rim_R`
- **f1279** (i63 'bread.' f1279 +0) [swap] the dog's first bite of bread (an eating drawing, eased)  -> set dog=`thin_wet_eat_lying`
- Notes: Sincere: eased 12 f, no overshoot.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 14  f1338-1457 (2.00 s)  CLOSE TWO-SHOT UNDER THE EAVE, high and low: the farmer tying a torn strip of his red-check scarf round the dog's neck; the dog's eyes lift to his face

- Words: "He saved his life."
- Camera: push 1.00 -> 1.04 about [560, 700] (slow push)
- Actors at the cut: dog = `thin_wet_head_up_34FR`; farmer = `tie_collar_34FL_high`
- **f1381** (i67 'life.' f1381 +0) [swap] the knot is done, his hands leave; the dog gives one weak wag that shows in his shoulders and his ears lift a little  -> set dog=`thin_collar_ears_lift`, farmer=`kind_smile_hands_away`
- Notes: Sincere: eased 12-14 f.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 15  f1458-1561 (1.73 s)  INSERT ON THE STEP, high: a paper parcel of raw meat opening in the farmer's ball hands; the dog's face pressed to the mesh behind, ears shooting up

- Words: "From that day on, every single"
- Camera: pull 1.04 -> 1.00 about [540, 760] (slow pull back)
- Actors at the cut: dog = `mesh_face_34F_recovering`; parcel = `open`
- **f1523** (i72 'every' f1523 +0) [swap] the dog's ears shoot up and his tail blur shows behind the mesh  -> set dog=`mesh_face_ears_up`
- Notes: The ears are one swap on 'every'; the tail a 2-drawing blur loop.


### Shot 16  f1562-1660 (1.65 s)  EVENING_LOCK, evening 1 (amber): the plain chipped bowl with one strip of meat, the dog spinning with joy

- Words: "evening, the farmer brought him"
- Camera: locked 1.00 -> 1.00 about [540, 860] (LOCKED (the three evenings must match pixel for pixel))
- Actors at the cut: farmer = `kneel_host_34FL`; dog = `['spin_a', 'spin_b', 'spin_c', 'spin_d']` (4-drawing spin on twos); bowl = `plain_strip`; yard = `dusk_amber`
- **f1614** (i76 'farmer' f1613 +1) [move] he licks the bowl and it skids 40 px across the boards with him (3 drawings)  -> set dog=`lick_skid`, bowl=`skid`
- Notes: The spin is a 4-drawing cycle on twos from the cut; the skid on 'farmer' + 1.


### Shot 17  f1661-1763 (1.72 s)  EVENING_LOCK, evening 2 (rose): the bowl on an upturned crate, a chop with a green sprig, presented with both hands; the dog sitting politely

- Words: "fresh meat, and every"
- Camera: locked 1.00 -> 1.00 about [540, 860] (LOCKED (as 16))
- Actors at the cut: farmer = `present_both_hands_34FL`; dog = `['sit_wag_a', 'sit_wag_b']` (polite tail on twos); bowl = `crate_chop`; yard = `dusk_rose`
- no beat: the picture is complete at the cut
- Notes: Locked; the tail wag loop on twos; breath on the farmer.


### Shot 18  f1764-1884 (2.02 s)  EVENING_LOCK, evening 3 (violet): cloth, steam, the tin basin lifted high with the scarf over his forearm like a waiter's napkin; the plump dog lying chin on paws

- Words: "evening, the dog wagged his tail"
- Camera: locked 1.00 -> 1.00 about [540, 860] (LOCKED (as 16))
- Actors at the cut: farmer = `waiter_flourish_34FL`; dog = `lying_chin_paws_eyes_up`; bowl = `cloth_steak_steam`; yard = `dusk_violet`
- **f1828** (i86 'wagged' f1827 +1) [swap] ONE tail thump (3 drawings, a dust puff from the boards), then dead still; the farmer opens his eyes and looks at the tail, then back at the dog (10 f each)  -> set dog=`lying_thump_once`, farmer=`waiter_look_tail`
- Notes: The thump is ONE thump, then no tail motion at all (meme plan). The flourish is the cut drawing.


### Shot 19  f1885-2000 (1.93 s)  FLOOR LEVEL AT THE BOWL: the dog's muzzle big at the left, the clean chipped bowl, the farmer's knee and napkin arm at the right

- Words: "and ate it all."
- Camera: push 1.00 -> 1.04 about [520, 860] (slow push)
- Actors at the cut: dog = `eat_last_34FR_floor`; farmer = `knee_face_corner_34L`; bowl = `empty_clean`
- **f1934** (i92 'all.' f1933 +1) [move] the NOSE-PUSH: the empty bowl slides 30 px toward the farmer's knee (3 drawings), then his eyes lift to him: more?  -> set dog=`nose_push_eyes_up`, bowl=`pushed`
- **f1960** (i92 'all.' f1933 +27) [swap] the farmer's smile falters for one drawing, then returns  -> set farmer=`smile_falter_return`
- Notes: Push 3 drawings on twos on 'all' + 1; eyes lift 8 f later; the farmer's falter 1 drawing.


### Shot 20  f2001-2111 (1.85 s)  ACROSS THE KITCHEN TABLE, slightly high: the farmer alone at supper by the oil lamp, his plate only bread; through the open door behind, the plump dog lying by his empty bowl, waiting

- Words: "Then, one bad month,"
- Camera: push 1.00 -> 1.04 about [600, 660] (slow push)
- Actors at the cut: farmer = `supper_bread_34FR`; dog = `far_door_lying`
- **f2054** (i95 'bad' f2054 +0) [swap] he looks from his bread up to the round tin on the shelf (eyes lead the head 3 f)  -> set farmer=`look_up_tin`
- Notes: One look on 'bad'; breath; the lamp flame flickers (loop).


### Shot 21  f2112-2217 (1.77 s)  LOW ACROSS THE TABLE TOP: the farmer holding the round money tin upside down over the table; one coin falls and rolls

- Words: "the money ran out."
- Camera: pull 1.04 -> 1.00 about [560, 760] (slow pull back)
- Actors at the cut: farmer = `tin_upside_down_34FL`; coin = `in_tin`
- **f2146** (i100 'out.' f2145 +1) [move] ONE coin drops and rolls a wide circle (eased 30 f), settles flat  -> set coin=`drop_roll`
- **f2180** (i100 'out.' f2145 +35) [swap] the one-eye peer: the tin raised to his face, one eye at the rim, the other shut  -> set farmer=`tin_peer_one_eye`
- Notes: Coin roll eased 30 f; the peer is a 2 f swap with a small settle; P3 holds it (f2145-2218).


### Shot 22  f2218-2359 (2.37 s)  THE YARD FROM THE KENNEL SIDE at late dusk: the plated set waiting on the crate, the dog sitting up expectant beside it; far behind, the farmer in the lit doorway with empty hands

- Words: "The farmer couldn't afford meat anymore,"
- Camera: push 1.00 -> 1.04 about [600, 700] (slow push)
- Actors at the cut: dog = `sit_expectant_34profR`; farmer = `doorway_empty_hands`; set = `waiting`
- **f2293** (i106 'anymore,' f2293 +0) [swap] the farmer's empty ball hands open a little; the dog's head tilts  -> set farmer=`doorway_hands_open`, dog=`sit_head_tilt`
- Notes: Sincere: eased 12 f.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 23  f2360-2474 (1.92 s)  HIGH IN THE LARDER CORNER: the farmer on one knee by an old clay crock, lifting its cloth cover; his face lifts with a small hope

- Words: "but he still found something,"
- Camera: push 1.00 -> 1.04 about [580, 720] (slow push)
- Actors at the cut: farmer = `larder_kneel_34FL`
- **f2388** (i110 'found' f2388 +0) [swap] a small hopeful smile (eased, sincere)  -> set farmer=`larder_hope_smile`
- Notes: Sincere: eased 12 f.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 24  f2475-2576 (1.70 s)  EVENING_LOCK AGAIN, IN COOL NIGHT LIGHT: the farmer lifts the basin slowly and plainly; under it, in the chipped bowl, one raw bone

- Words: "one bone."
- Camera: locked 1.00 -> 1.00 about [540, 860] (LOCKED (as 16))
- Actors at the cut: farmer = `kneel_basin_down_34FL`; dog = `sit_34F_night`; bowl = `covered`; yard = `night_moon`
- **f2490** (i112 'one' f2475 +15) [move] the plain lift begins: the basin rises 14 f eased (no flourish) and the bone is seen by 'bone' (f2504)  -> set farmer=`plain_lift_hope_smile`, bowl=`one_bone`
- **f2530** (i113 'bone.' f2504 +26) [swap] the dog's ears flatten slowly (eased 14 f), his eyes stay on the bone  -> set dog=`inspector_ears_flat`
- Notes: Sincere: 14 f eases, no overshoot; the J6 pause (f2533-2577) holds the bone and the smile.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 25  f2577-2693 (1.95 s)  OVER THE DOG'S HEAD, low at the gate: the dog's cheek and folded ear big at the lower left, the farmer kneeling, holding the raw bone out in his ball hand, smiling

- Words: "He held it out with a smile,"
- Camera: push 1.00 -> 1.04 about [600, 720] (slow push)
- Actors at the cut: dog = `ots_34rear_night`; farmer = `kneel_hold_bone_smile`
- **f2625** (i120 'smile,' f2625 +0) [swap] the dog's ears go flat and his eye hardens (eased 12 f); the farmer's smile stays  -> set dog=`ots_ears_flat`
- Notes: Sincere: eased; no overshoot.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 26  f2694-2747 (0.90 s)  EXTREME CLOSE, profile low: the dog's muzzle, one lip lifting off a tooth, the white at the corner of his eye

- Words: "and the dog"
- Camera: locked 1.00 -> 1.00 about [480, 700] (locked (0.9 s))
- Actors at the cut: dog = `lip_lift_profile_R`
- no beat: the picture is complete at the cut
- Notes: Locked, still; the lip is already lifted at the cut.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 27  f2748-2896 (2.48 s)  HIGH OVER THE FARMER'S SHOULDER: the snap at the gate below, jaws on his ball hand, the raw bone tumbling; the farmer's cheek, moustache and cap at the top edge

- Words: "bit the hand that saved him."
- Camera: locked 1.00 -> 1.00 about [520, 860] (locked: no shake (hard cut only))
- Actors at the cut: farmer = `ots_high_reach`; dog = `snap_up_34F`; bone = `falling`
- **f2802** (i128 'saved' f2802 +0) [swap] the hand is pulled back to his chest; the dog backs into the kennel's shadow; the bone lies in the straw  -> set farmer=`ots_high_hand_back`, dog=`backed_in_shadow`, bone=`in_straw`
- Notes: Cut on 'bit'; the aftermath swap on 'saved'; hold still through the pause (f2827-2897).
- Quiet: yes (no bounce, no pop, no gag)

### Shot 28  f2897-3012 (1.93 s)  CLOSE THROUGH THE MESH, eye level: the dog alone in the dark run, the raw bone untouched at his paws, staring out hard; the farmer's scarf-bandaged hand passing out of frame at the top right

- Words: "In that moment, the dog didn't remember"
- Camera: push 1.00 -> 1.04 about [480, 720] (slow push)
- Actors at the cut: dog = `stare_34FL_night`; farmer_hand = `bandaged_exit`
- **f2959** (i134 'dog' f2959 +0) [move] the bandaged hand slides out of frame top right; the dog's eyes slide to the bone, not to the farmer  -> set dog=`stare_eyes_to_bone`
- Notes: Sincere; eased.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 29  f3013-3067 (0.92 s)  MEMORY OF THE RAIN: the shot-11 scoop at the verge, soft-edged, draining to grey

- Words: "the rain."
- Camera: push 1.00 -> 1.03 about [520, 760] (slow push)
- Actors at the cut: farmer = `kneel_lift_34FR_low`; dog = `wrapped_thin_wet`
- no beat: the picture is complete at the cut
- Notes: The drain starts at the cut and runs 40 f (a smooth light ramp, not a beat).
- Quiet: yes (no bounce, no pop, no gag)

### Shot 30  f3068-3206 (2.32 s)  MEMORY OF THE BREAD: the shot-13 bowl by lamplight, soft-edged, draining to grey on 'bread'

- Words: "He didn't remember the bread. He didn't remember a"
- Camera: pull 1.03 -> 1.00 about [520, 860] (slow pull)
- Actors at the cut: dog = `thin_wet_eat_lying`; bowl = `bread`; farmer_hand = `on_rim_R`; memory = `vivid` (the drain state)
- **f3114** (i143 'bread.' f3114 +0) [light] the drain to grey begins (40 f)  -> set memory=`drain`
- Notes: Warm hold, then the drain on 'bread'.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 31  f3207-3331 (2.08 s)  MEMORY OF A NIGHT OF MEAT, the dog's POV: the farmer's smiling face leaning in with the meat strip, the warm evening lamp behind him, draining to grey on 'meat'

- Words: "single night of meat."
- Camera: push 1.00 -> 1.03 about [560, 640] (slow push)
- Actors at the cut: farmer = `pov_lean_offer_smile`; memory = `vivid` (the drain state)
- **f3275** (i151 'meat.' f3275 +0) [light] the drain to grey begins (40 f)  -> set memory=`drain`
- Notes: Warm hold, then the drain on 'meat'.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 32  f3332-3419 (1.47 s)  LOW AT THE MESH, NIGHT: the dog lying in the dark run, chin on paws, the untouched bone in the chipped bowl before him

- Words: "Only one thought was in his"
- Camera: push 1.00 -> 1.03 about [520, 800] (slow push)
- Actors at the cut: dog = `lying_chin_paws_night`; bowl = `bone_untouched`
- **f3368** (i154 'thought' f3368 +0) [swap] his eyes slide up (head still)  -> set dog=`lying_eyes_up_night`
- Notes: Sincere.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 33  f3420-3490 (1.18 s)  TOP-DOWN ON HIS HEAD: the black crown, the up ear and the folded ear, his eyes rolled up to the lens, and the first small thought dot rising

- Words: "head."
- Camera: push 1.00 -> 1.03 about [540, 800] (slow push)
- Actors at the cut: dog = `head_top_eyes_up`; thought = `none` (the dot grows on the beat)
- **f3436** (i158 'head.' f3420 +16) [pop] the first small thought dot grows off his crown (10 f, gentle)  -> set thought=`dot1`
- Notes: Sincere; the dot grows gently.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 34  f3491-3631 (2.35 s)  MEDIUM, the dog lying in the cold dark run, a big warm cartoon thought bubble blooming in the top band: the evening-3 steak under the lifted basin

- Words: "Why didn't I get meat today?"
- Camera: pull 1.03 -> 1.00 about [540, 760] (slow pull)
- Actors at the cut: dog = `lying_eyes_up_right_night`; thought = `dots`; bowl = `bone_untouched`
- **f3532** (i163 'meat' f3532 +0) [pop] the bubble blooms full (10 f): the steaming steak inside  -> set thought=`bubble_steak`
- Notes: The bubble grows 10 f on 'meat'; the steam inside loops.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 35  f3632-3713 (1.37 s)  SIDE-ON AT CRATE HEIGHT: the farmer's scarf-bandaged ball hand setting the chipped bowl down on the crate, the lamp at the left; the dog's face soft behind the mesh

- Words: "Psychologists call this"
- Camera: locked 1.00 -> 1.00 about [420, 900] (LOCKED (the match must line up))
- Actors at the cut: farmer_hand = `bandaged_set_bowl_side`; dog = `soft_behind_mesh`; bowl = `bone_untouched`
- **f3682** (i166 'call' f3682 +0) [move] the bowl touches down on the cloth (eased 14 f from the cut, settle 4 f)  -> set bowl=`down`
- Overlay `tag_fl` (source_tag 'Frederick & Loewenstein, 1999'): in at f3647, slide from the left edge 10 f, eased
- Notes: One smooth set-down; hold.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 36  f3714-3831 (1.97 s)  MATCH CUT, SIDE-ON AT TABLE HEIGHT: the mother's ball hand setting a 1-tier steel tiffin down at the same spot, the window at the left; rack to the son's face at the far end

- Words: "hedonic adaptation."
- Camera: locked 1.00 -> 1.00 about [420, 900] (LOCKED, then a rack focus to the son on 'adaptation')
- Actors at the cut: mother = `set_tiffin_side_34FL`; son = `far_phone_34FR`; tiffin = `tiers1`
- **f3750** (i169 'adaptation.' f3750 +0) [light] rack focus from the tiffin to the son's face (eased 14 f): he looks up, curious  -> set son=`look_up_curious`
- Overlay `tag_fl` (source_tag 'Frederick & Loewenstein, 1999'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Locked; rack on 'adaptation'.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 37  f3832-3926 (1.58 s)  KT_TABLE, morning 1: the son big at the table front-left, the mother behind the counter right sliding the one-tier tiffin to him

- Words: "At the start, every bit of"
- Camera: locked 1.00 -> 1.00 about [540, 800] (LOCKED (the mornings must match))
- Actors at the cut: son = `table_34FR_morning1`; mother = `counter_slide_34FL`; tiffin = `tiers1`
- **f3885** (i173 'every' f3885 +0) [move] the tiffin slides to him (eased 14 f); he puts the phone face down  -> set son=`phone_down_reach`, tiffin=`slid`
- Overlay `tag_fl` (source_tag 'Frederick & Loewenstein, 1999'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Locked; one slide.


### Shot 38  f3927-4043 (1.95 s)  CLOSE ON THE SON, slightly low: he opens the lid; both ball hands fly to his cheeks, eyes shut in bliss, steam curling; the mother's small proud smile soft behind

- Words: "care feels like a gift."
- Camera: push 1.00 -> 1.04 about [520, 720] (slow push)
- Actors at the cut: son = `open_lid_34FL`; mother = `soft_proud`
- **f3992** (i180 'gift.' f3991 +1) [swap] both ball hands fly to his cheeks, eyes shut in bliss, shoulders up (2 f swap, small overshoot)  -> set son=`cheek_hands_bliss`
- Overlay `tag_fl` (source_tag 'Frederick & Loewenstein, 1999'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Swap on 'gift' + 1; hold 30 f with steam.


### Shot 39  f4044-4187 (2.40 s)  KT_COUNTER, three-quarter from the son's side: the mother at the counter, the tiffin stack in front; a tier added on each 'extra'

- Words: "Extra effort, extra love, extra"
- Camera: push 1.00 -> 1.04 about [600, 760] (slow push)
- Actors at the cut: mother = `counter_34FR_apron`; tiffin = `tiers1_open`
- **f4068** (i182 'effort,' f4067 +1) [swap] tier 2: carrot flowers set on; her knife squint (new drawing)  -> set mother=`knife_squint`, tiffin=`tiers2_carrot`
- **f4122** (i184 'love,' f4121 +1) [swap] tier 3: the heart paratha set on with both hands; soft smile (new drawing)  -> set mother=`heart_soft_smile`, tiffin=`tiers3_heart`
- Overlay `tag_fl` (source_tag 'Frederick & Loewenstein, 1999'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Each tier is a 2 f swap on its word + 1 with a small settle.


### Shot 40  f4188-4265 (1.30 s)  HARD CUT, THE STOVE SIDE, PRE-DAWN: the window dark blue, a wall clock with no numerals at about five; she stands at the stove stirring, asleep on her feet

- Words: "time."
- Camera: locked 1.00 -> 1.00 about [540, 760] (locked (deadpan))
- Actors at the cut: mother = `['asleep_stir_a', 'asleep_stir_b']` (the stir on a 2-drawing cycle); tiffin = `tiers4`
- **f4225** (i186 'time.' f4188 +37) [swap] a 2 f head-jolt awake, eyes open, and she stirs on  -> set mother=`jolt_awake_stir`
- Overlay `tag_fl` (source_tag 'Frederick & Loewenstein, 1999'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: The stir cycle on twos; the jolt is one 2 f swap.


### Shot 41  f4266-4368 (1.72 s)  KT_TABLE, morning 2: the son with his phone up in one hand; he smiles and nods, glancing up

- Words: "But slowly, gifts become"
- Camera: locked 1.00 -> 1.00 about [540, 800] (LOCKED (as 37))
- Actors at the cut: son = `table_phone_up`; mother = `counter_slide_34FL`; tiffin = `tiers4`
- **f4324** (i189 'gifts' f4324 +0) [swap] he glances up, smiles and nods once  -> set son=`nod_glance_phone`
- Overlay `tag_lucas` (source_tag 'Lucas et al., 2003'): in at f4281, slide from the left edge 10 f, eased
- Notes: Locked; the nod a 2 f swap.


### Shot 42  f4369-4476 (1.80 s)  KT_TABLE, morning 3: he takes the tiffin without looking up

- Words: "normal, and normal becomes"
- Camera: locked 1.00 -> 1.00 about [540, 800] (LOCKED)
- Actors at the cut: son = `take_no_look`; mother = `counter_watch`; tiffin = `tiers4`
- **f4430** (i193 'normal' f4430 +0) [swap] her smile fades a notch  -> set mother=`smile_fade`
- Overlay `tag_lucas` (source_tag 'Lucas et al., 2003'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Locked.


### Shot 43  f4477-4592 (1.93 s)  KT_TABLE, morning 4: his palm held out sideways while he scrolls; she puts the tiffin in it; he slides yesterday's empty one back without looking

- Words: "expected."
- Camera: locked 1.00 -> 1.00 about [540, 800] (LOCKED)
- Actors at the cut: son = `palm_out_scroll`; mother = `counter_hold_tiffin`; tiffin = `tiers4`; tiffin_empty = `yesterday`
- **f4493** (i195 'expected.' f4477 +16) [move] she sets the full tiffin in his open palm  -> set mother=`place_in_palm`, son=`palm_out_full`
- **f4530** (i195 'expected.' f4477 +53) [move] he slides yesterday's empty tiffin back across the table without looking (30 px, 3 drawings)  -> set son=`slide_back_no_look`, tiffin_empty=`slid_back`
- **f4560** (i195 'expected.' f4477 +83) [swap] she looks down at it, a flat small look  -> set mother=`flat_look_down`
- Overlay `tag_lucas` (source_tag 'Lucas et al., 2003'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: End the action by f4569 (the 1.2 s beat after 'expected.' holds her look).


### Shot 44  f4593-4677 (1.42 s)  LOW ACROSS THE NIGHT COUNTER: the mother tired, four tiers packed; she lifts the empty fifth tier and sets it on the stack anyway

- Words: "Then one day, you can only give"
- Camera: push 1.00 -> 1.03 about [580, 720] (slow push)
- Actors at the cut: mother = `night_hold_empty_tier`; tiffin = `tiers4_full`
- **f4646** (i199 'you' f4646 +0) [move] she sets the empty tier on top of the stack (eased 14 f)  -> set mother=`set_empty_on_top`, tiffin=`tiers5_top_empty`
- Overlay `tag_kt` (source_tag 'Kahneman & Tversky, 1979'): in at f4608, slide from the left edge 10 f, eased
- Notes: Sincere: 14 f eases.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 45  f4678-4799 (2.03 s)  HIGH OVER THE TABLE FROM THE MOTHER'S SIDE: the five tiers opened in a row, four full and steaming, the fifth bare steel; the son at the far end, eyes on his phone

- Words: "80%, and they don't"
- Camera: push 1.00 -> 1.03 about [540, 860] (slow push)
- Actors at the cut: son = `far_phone_head_down`; tiffin = `row5_four_full`; steam = `loop`
- **f4720** (i203 '80%,' f4678 +42) [light] the four tiers' steam lifts in one breath (a light/steam swell); the empty one stays bare  -> set steam=`swell`
- Overlay `tag_kt` (source_tag 'Kahneman & Tversky, 1979'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Steam loops; one swell.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 46  f4800-4920 (2.02 s)  CLOSE ON THE SON, eye level: the phone's glow on his face, the four steaming tiers soft in the foreground, ignored

- Words: "see the 80% you gave."
- Camera: pull 1.03 -> 1.00 about [560, 700] (slow pull)
- Actors at the cut: son = `close_phone_34FR`; steam = `loop`
- **f4822** (i209 '80%' f4822 +0) [move] the steam curls up past his face (smooth); his eyes stay on the phone  -> set steam=`curl_past`
- Overlay `tag_kt` (source_tag 'Kahneman & Tversky, 1979'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Steam smooth.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 47  f4921-4976 (0.93 s)  EXTREME CLOSE ON HIS EYES: for the first time they leave the phone and slide up to the right

- Words: "They only see the"
- Camera: locked 1.00 -> 1.00 about [540, 700] (locked)
- Actors at the cut: son = `eyes_ecu_slide_up`
- no beat: the picture is complete at the cut
- Notes: Locked; the eyes are drawn already moving.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 48  f4977-5108 (2.20 s)  MEDIUM ON THE SON FROM ACROSS THE TABLE: he lifts only the empty top tier and looks into it; the four full tiers stand before him ignored; the mother soft in the doorway behind

- Words: "20% you didn't."
- Camera: push 1.00 -> 1.04 about [520, 760] (slow push)
- Actors at the cut: son = `lift_empty_tier_34FL`; mother = `doorway_soft`; tiffin = `four_full_one_lifted`
- **f5027** (i218 'didn't.' f5027 +0) [move] he tilts the empty tier toward him and looks in (eased 14 f; no comic face)  -> set son=`tilt_empty_look`
- Notes: Sincere: eased 14 f.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 49  f5109-5197 (1.48 s)  HIGH OVER THE YARD AT DUSK: the crate, the blue-check cloth and the tin basin stacked by the kennel; the bandaged hand sets the basin on top; the dog's face beside it behind the mesh

- Words: "Giving more and more doesn't"
- Camera: push 1.00 -> 1.03 about [540, 800] (slow push)
- Actors at the cut: stack = `crate_cloth`; dog = `mesh_face_34F_dusk`; farmer_hand = `bandaged_basin_in`
- **f5152** (i222 'more' f5152 +0) [move] the bandaged hand sets the basin on top of the stack (edge entrance from the top right, eased 14 f)  -> set stack=`basin_on_top`
- Notes: Sincere.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 50  f5198-5295 (1.63 s)  LOW FROM THE YARD: the farmer sitting on the house step, the scarf bandage on his hand, looking toward the kennel; the lamp warm behind him

- Words: "always raise your value."
- Camera: pull 1.03 -> 1.00 about [600, 700] (slow pull)
- Actors at the cut: farmer = `step_sit_34FR_bandage`
- **f5241** (i227 'value.' f5241 +0) [swap] his eyes go down to the bandaged hand (eased 12 f)  -> set farmer=`step_look_bandage`
- Notes: Sincere.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 51  f5296-5404 (1.82 s)  CLOSE ON THE DOG IN THE KENNEL at dusk: chin on paws, eyes on the chipped bowl with the untouched raw bone; then his eyes slide toward the house step

- Words: "Sometimes, it only raises their"
- Camera: push 1.00 -> 1.03 about [480, 760] (slow push)
- Actors at the cut: dog = `bowl_close_34FL_dusk`; bowl = `bone_untouched`
- **f5364** (i231 'raises' f5364 +0) [swap] his eyes slide from the bone toward the step (head still)  -> set dog=`eyes_to_step`
- Notes: Sincere.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 52  f5405-5515 (1.85 s)  KEN_IN_LOW AGAIN (frame 1's camera): the chipped bowl with the untouched raw bone big in the foreground where frame 1's bone landed, the dog's face beside it, and beyond the open gate the farmer on the step with his bandaged hand

- Words: "expectations."
- Camera: push 1.00 -> 1.04 about [540, 760] (slow push held to the card)
- Actors at the cut: dog = `lying_34FR_toward_bowl_dusk`; bowl = `bone_untouched`; farmer = `step_sit_far_bandage`; stack = `set_stacked`
- no beat: the picture is complete at the cut
- Notes: Sincere; breath and the lamp flicker only; hold to the card.
- Quiet: yes (no bounce, no pop, no gag)

### End card  f5516-5698

Card whole on its first frame (5516); nothing but the ring glint loop. No caption from 5516 (the CTA phrases hidden).

## Counts

- Cuts 52, beats 49, timed changes 101 (1.06 a second, at most 2 in one second).
