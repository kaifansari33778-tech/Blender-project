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

<!-- CHOREOGRAPHER SECTION (written by work/choreo/make_beats_full.py; everything below is regenerated) -->

# Choreographer: how everything moves (for Artists A, B, C), 2026-12-10

From `work/choreo/make_beats_full.py` (+ `check_full.py`), which writes `beats_full.json` (read by `build/timeline.py`; `DOG_BEATS` or the default next to shotlist_full.json), `work/choreo/selfcheck_full.json` and `work/choreo/swaps_full.txt`. Voice v2, 5699 frames, end card from 5516. Global frames at 60 fps. The Director's notes above stay as the brief; where this section differs, this section is what `beats_full.json` does.

## How to read the beats (every shot)

- **drawing / drawing_b / blend.** Every actor carries `drawing` (A), `drawing_b` (B) and `blend`. **blend >= .5 means drawing B is on screen** (a swap). Where a row below says *eased* (every change in the quiet shots 6-15, 22-36, 44-52, and the slides in 35/37), draw the in-between by blend (lerp lids, ears, eyes, arms, the basin's lift, the tier, the bubble's size) instead of switching at .5. blend runs a little past 1 (1.03-1.06) for 4-6 f after a gag-stretch swap: that is the settle; draw B there. Never past 1 in a quiet shot. Ids are exactly the Director's (shotlist_full.json / artist_requests.md).
- **Each shot's `marks`** in beats_full.json lists its exact landing frames (frame, actor, target drawing or channel, word, stressed-vowel frame S). Code against those numbers.
- **Swaps** are 2 f: blend 0 on L-1, .5 on L (B on screen), 1.0x on L+1. **Drawing cycles** (9 shiver, 16 spin, 17 polite wag, 40 asleep stir) are timeline cycles: `st['actors'][id]['drawing']` already names the drawing of the frame.
- **Ones.** Every actor is on ones (`on` 1); draw at sub-pixel positions. Saw channels 0-1 pick a drawing (drawing = floor(v x n)): `step` (12, 2), `chew` (13: 2, 19: 4, 30: 2), `tail` (15: 2 blur drawings), `stir` (40), `steam` (34). Sine channels -1..1: `tail` (the dog's idle sway, about 8 deg), `tie` (14), `wag` (14), `scroll` (thumb, 2 px), `rise` (34 dots).
- **dx, dy** are screen px added to the placed actor (breath 1.5-3 px on 108-150 f; the stiffen in 2; the wind-up in 38; the nod in 41). There are NO size keys on any actor. `blink` True = shut (3 f). `mouth` = 'o' / 'shut' (5, the blow) and 'open' / 'shut' (40, asleep then awake); nobody speaks a line, so there is no lip sync.
- **Other channels (0-1 unless noted):** `arc` (1 the bone's flight), `puff` (5, 18), `skid` (16), `thump` (18), `pupil` (18, 19, 20, 47), `push` (19), `drop` / `roll` (21), `fall` + `rot_add` deg (27 the bone), `exit` (28), `rise` (33), `down` (35), `slide` (37 her arm, 43 the empty tiffin), `curl` (46), `enter` (49).
- **Light** (`st['light']`): `lamp` (1, 13, 30, 31, 35, 50, 52 flicker), `drain` + `rain` (6), `flame` (20, 21, 23), `grey` (29-31 the memory drains), `steam` (45 the swell), `glow` (46). Every ramp ARRIVES and then HOLDS on its own key (no state eases back). Fit light changes in linear light; nothing flashes. **bg loops** (`st['bg']`): `dust` (1), `rain` (7, 9 rings, 10, 11, 12, 29), `beads` (8), `steam` (18, 38, 48), phase 0-1. **travel** (12): `road_bg` 0-1 = the background pan, 3 px a frame.
- **Camera** through `scenelib.camera(c, st)`: every shot drifts linearly (push or pull, scale never under 1.0) so the mean picture point moves >= 0.5 px a frame (lead rule), the Director's locked shots included. Matched framings open identically: the evenings 16, 17, 18, 24; the mornings 37, 41, 42, 43; 36 opens on 35's last framing (the match cut); 52 opens on frame 1's. `rack` 0-1 in 5 (hand -> face) and 36 (tiffin -> son); `rot` deg in 9. **The one jolt**: shot 3 `st['shake']` (12 px down, 8 f from the snap cut 224); shot 3's camera opens at 1.025 so it never shows an edge.
- **Overlays**: 'A parable' static from frame 0 (1-3); the other three tags slide in from the left over 10 f from the Director's at_frame (`p` 0-1) and are static on the shots they are carried over.

## Batch A - Artist A: shots 1-6, 16-19, 52

### Shot 1   frames 0-108   "A farmer threw a bone into his"   camera push 1.0 -> 1.09137 about [540, 760] (5.08 %/s linear)

| actor | drawing | what |
|---|---|---|
| dog | `lying_34rear_plump` | plump, lying, three-quarter rear-left; `tail` idle sway |
| dog | `lying_34rear_ears_fwd` | the same, ears twitched forward (reaction) |
| farmer | `toss_follow_34F_low` | the underarm toss follow-through, held (the cut drawing) |
| bone | `in_air` | the raw knuckle bone in flight: `arc` 0-1 = position on its parabola (uniform t = gravity) |
| bone | `landed` | on the straw between the dog's front paws (the settle drawing: blend 1.05 -> 1 = a tiny squash) |
| stack | `set_stacked` | crate, cloth, basin, bowl against the kennel wall; never moves |

| frame | who | what |
|---|---|---|
| 0 | bone | OPEN mid-toss: the bone is already falling from just past its apex: `arc` .45 -> 1 linear (uniform t on the parabola = gravity) 0-63; it lands on 63 ('BONE' S 64 - 1; not a joke: the hook is played straight), blend 1.05 -> 1 over 6 f = its one small settle |
| 0 | tag_parable | on from frame 0, static (no slide: frame 1 stays clean); carried static over 2 and 3 |
| 66 | dog | ears forward on 66 (2 f, 1.03 -> 1 over 4 f); breath 2.5 px, tail sway (90 f), blink 82; farmer blink 40 |

**Swap frames (B first on screen):** 63 bone: in_air -> landed; 66 dog: lying_34rear_plump -> lying_34rear_ears_fwd (reaction)

**Reads:** dog lying_34rear_plump -> lying_34rear_ears_fwd (dy, tail, blink); farmer toss_follow_34F_low (dy, blink); bone in_air reads arc 0-1 -> landed; stack set_stacked static; st['light']['lamp'] flicker; bg dust drift; tag_parable static

### Shot 2   frames 109-223   "dog's cage, and the dog"   camera push 1.0 -> 1.09437 about [540, 700] (4.97 %/s linear)

| actor | drawing | what |
|---|---|---|
| dog | `lying_34F_close` | close at the mesh, the bone under his chin; breath and tail until 194 |
| dog | `guard_freeze_34F` | THE FREEZE: ears pinned, head over the bone, whale eye, lip crack; rigid |
| bone | `landed` | under his chin, still |

| frame | who | what |
|---|---|---|
| 109 | dog | breath 2 px and the tail sway, both ending on a zero at 208, as the stiffen starts (lead: the freeze is 8-12 f before the snap, so the Director's 30 f of no breath shrinks to 16); one blink 139 (calm, before the freeze) |
| 210 | dog | FREEZE: dy 0 -> -3 px in_out 210-214 (he stiffens), the swap to guard_freeze_34F on 214 (2 f, no overshoot) = 10 f before the snap cut 224 (lead: 8-12 f). Then nothing moves on him; the camera drift goes on (lead: every shot drifts) |

**Swap frames (B first on screen):** 214 dog: lying_34F_close -> guard_freeze_34F

**Reads:** dog lying_34F_close -> guard_freeze_34F (dy, tail, blink); bone landed static; tag_parable static

### Shot 3   frames 224-292   "bit him."   camera push 1.025 -> 1.0823 about [600, 760] (5.06 %/s linear)

| actor | drawing | what |
|---|---|---|
| dog | `snap_profile_R` | the strike drawing: jaws closed on the ball hand (no blink: he is biting) |
| farmer | `bitten_34FL_high` | bitten, cut by the top edge, eyes round (no blink: shocked) |

| frame | who | what |
|---|---|---|
| 224 | camera | THE SNAP is the cut on 'bit' (S 226). The one jolt of the video: 12 px straight down out in 3 f, back over 5 f (shake f 224, 8 f; REFERENCE_MOTION_RULES 6 allows 10-15 px for 3-8 f on an impact; lead: only here). The camera opens at 1.025 (overscan: the jolt never shows an edge) and drifts in 1.025 -> 1.0823 |
| 244 | dog + farmer | held still 20 f (224-243: only the jolt and the drift), then breath only from 244; no blink on either (he snaps, the farmer is shocked) |

**Swap frames (B first on screen):** none

**Reads:** dog snap_profile_R (dy); farmer bitten_34FL_high (dy); shake through scenelib.camera (overscan 1.025); tag_parable static

### Shot 4   frames 293-420   "Not a warning, a real bite,"   camera pull 1.10442 -> 1.0 about [620, 700] (4.93 %/s linear)

| actor | drawing | what |
|---|---|---|
| farmer | `halfbent_34FL_smile` | half-bent, hand to chest, the toss smile still on |
| farmer | `halfbent_34FL_roundeyes` | only the eyes go round; the smile stays (no blink after) |
| dog | `guard_lying_34FR_mid` | behind the mesh, ears pinned, staring (no blink, no tail) |

| frame | who | what |
|---|---|---|
| 314 | farmer | 'WAR-ning' (S 313 hedge) + 1: round eyes on 314 (2 f, no overshoot), then nothing new for 107 f (Director: 40 f still; only breath and the drift). No blink on him (shocked), none on the guarding dog |

**Swap frames (B first on screen):** 314 farmer: halfbent_34FL_smile -> halfbent_34FL_roundeyes

**Reads:** farmer halfbent_34FL_smile -> halfbent_34FL_roundeyes (dy); dog guard_lying_34FR_mid (dy)

### Shot 5   frames 421-538   "right on his hand."   camera push 1.0 -> 1.09682 about [560, 700] (4.96 %/s linear)

| actor | drawing | what |
|---|---|---|
| farmer | `hand_insert_34FL` | the bitten ball hand turned to the lens, the dent ring; face soft behind |
| farmer | `blow_34FL` | pursed, blowing on the hand, brows up a notch; `puff` 0-1 = one drawn breath puff (6 drawings on twos) |

| frame | who | what |
|---|---|---|
| 421 | farmer | OPEN on the hand insert; one blink 439 (before the blow); breath 2.5 px |
| 436 | camera | rack `rack` 0 -> 1 in_out 436-464 (0 = the hand sharp, 1 = his face sharp), landing with the blow (two things on one frame) |
| 464 | farmer | 'HAND' (S 463) + 1: blow_34FL on 464 (1.04 -> 1 over 4 f); `puff` 0 -> 1 linear 464-476 and 480-492 (6 puff drawings on twos each, then 0); mouth 'o' with each puff, 'shut' between; then held 46 f |

**Swap frames (B first on screen):** 464 farmer: hand_insert_34FL -> blow_34FL

**Reads:** farmer hand_insert_34FL -> blow_34FL reads puff 0-1 (the puff drawing) and mouth ('o'/'shut'), dy, blink; camera reads rack 0-1

### Shot 6   frames 539-666   "But here's the part that hurts."   QUIET   camera pull 1.11062 -> 1.0 about [560, 900] (5.23 %/s linear)

| actor | drawing | what |
|---|---|---|
| farmer | `stand_hand_chest_upturned_wide` | small by the gate, face turned up |
| dog | `run_dark_far` | far, in the dark run |
| yard | `dusk_violet` | the yard's light state (the drain is st['light']['drain'] 0-1 toward rain_dusk) |
| yard | `rain_dusk` | the end of the drain (light, not a drawing swap) |

| frame | who | what |
|---|---|---|
| 598 | light | QUIET (Director). 'HURTS' (S 599) - 1: `drain` and `rain` 0 -> 1 in_out 598-638 (fit in linear light, the end keeps 45 %+ of the start brightness), then HELD at 1 to the cut (a key, never eased back); farmer blink 563 |

**Swap frames (B first on screen):** none

**Reads:** farmer stand_hand_chest_upturned_wide (dy, blink); dog run_dark_far (dy); yard dusk_violet with st['light']['drain'] 0-1 (-> rain_dusk) and st['light']['rain'] 0-1 (rain streak alpha)

### Shot 16   frames 1562-1660   "evening, the farmer brought him"   camera push 1.0 -> 1.08495 about [540, 860] (5.2 %/s linear)

| actor | drawing | what |
|---|---|---|
| dog | `spin_a` | the joy spin: 4 drawings, one every 4 f (the timeline cycles `drawing`) |
| dog | `spin_b` | the joy spin: 4 drawings, one every 4 f (the timeline cycles `drawing`) |
| dog | `spin_c` | the joy spin: 4 drawings, one every 4 f (the timeline cycles `drawing`) |
| dog | `spin_d` | the joy spin: 4 drawings, one every 4 f (the timeline cycles `drawing`) |
| dog | `lick_skid` | licking the bowl, skidding with it; `skid` 0-1 = the 40 px skid (3 drawings on twos) |
| farmer | `kneel_host_34FL` | kneeling host |
| bowl | `plain_strip` | one strip of meat |
| bowl | `skid` | skidding 40 px across the boards: `skid` 0-1 |
| yard | `dusk_amber` | evening 1 light |

| frame | who | what |
|---|---|---|
| 1562 | dog | the joy spin from the cut: spin_a..d, one every 4 f (16 f a turn; the Director's 'on twos' = 8 f a turn, 7.5 turns a second, would read as a flicker) |
| 1562 | camera | EVENING_LOCK: the same drift as 17, 18 and 24 (each opens on 1.0 about [540, 860], same rate), so the three evenings match on their first frames |
| 1622 | dog + bowl | 'FAR-mer' (S 1621) + 1: lick_skid and the bowl's skid drawing on 1622 (dog 1.05 -> 1 over 6 f); `skid` .33 / .67 / 1 on 1622, 1624, 1626 (40 px in 3 drawings on twos), then still; farmer blinks 1582, 1644 |

**Swap frames (B first on screen):** 1622 dog: (cycle) -> lick_skid; 1622 bowl: plain_strip -> skid

**Reads:** dog spin cycle (st gives spin_a..d) -> lick_skid reads skid 0-1 (3 drawings, 40 px); bowl plain_strip -> skid reads skid; farmer kneel_host_34FL (dy, blink); yard dusk_amber

### Shot 17   frames 1661-1763   "fresh meat, and every"   camera push 1.0 -> 1.08842 about [540, 860] (5.2 %/s linear)

| actor | drawing | what |
|---|---|---|
| farmer | `present_both_hands_34FL` | presenting with both hands |
| dog | `sit_wag_a` | sitting politely, the tail wag on a 2-drawing cycle (6 f each) |
| dog | `sit_wag_b` | sitting politely, the tail wag on a 2-drawing cycle (6 f each) |
| bowl | `crate_chop` | on the crate, the chop with a sprig |
| yard | `dusk_rose` | evening 2 light |

| frame | who | what |
|---|---|---|
| 1661 | all | No beat (the cut on 'fresh' is the gag): the polite wag sit_wag_a/b every 6 f (12 f a wag), breath, blinks farmer 1687, dog 1721 |

**Swap frames (B first on screen):** none

**Reads:** farmer present_both_hands_34FL (dy, blink); dog sit_wag cycle (st gives a/b), dy, blink; bowl crate_chop; yard dusk_rose

### Shot 18   frames 1764-1884   "evening, the dog wagged his tail"   camera push 1.0 -> 1.10402 about [540, 860] (5.2 %/s linear)

| actor | drawing | what |
|---|---|---|
| dog | `lying_chin_paws_eyes_up` | lying chin on paws, eyes up; NO tail motion before or after the thump |
| dog | `lying_thump_once` | ONE thump: `thump` 0-1 = 3 drawings (up, hit, rest) on twos; `puff` 0-1 = the dust puff |
| farmer | `waiter_flourish_34FL` | the waiter flourish, eyes shut in pride (no blink) |
| farmer | `waiter_look_tail` | eyes open, looking down: `pupil` 0 = at the dog, 1 = at the tail |
| bowl | `cloth_steak_steam` | cloth, steak, steam |
| yard | `dusk_violet` | evening 3 light |

| frame | who | what |
|---|---|---|
| 1764 | dog | the flourish is the cut drawing; the dog lies still (breath only: no tail motion at all, before or after the thump) |
| 1834 | dog | 'WAG-ged' (S 1833 hedge) + 1: lying_thump_once on 1834 (1.04 -> 1 over 4 f); `thump` .34 / .67 / 1 on 1834, 1836, 1838; `puff` 0 -> 1 out_cubic 1836-1852; then DEAD STILL (breath only) |
| 1837 | farmer | waiter_look_tail on 1837 (3 f after the thump); `pupil` 0 -> 1 1837-1847 (the tail), held, 1 -> 0 1859-1869 (back to the dog); no blink (eyes shut, then the look) |

**Swap frames (B first on screen):** 1834 dog: lying_chin_paws_eyes_up -> lying_thump_once; 1837 farmer: waiter_flourish_34FL -> waiter_look_tail (reaction)

**Reads:** dog lying_chin_paws_eyes_up -> lying_thump_once reads thump 0-1 (3 drawings) and puff 0-1, dy (no tail loop); farmer waiter_flourish_34FL -> waiter_look_tail reads pupil 0-1, dy; bowl cloth_steak_steam; bg steam rise; yard dusk_violet

### Shot 19   frames 1885-2000   "and ate it all."   camera push 1.0 -> 1.09964 about [520, 860] (5.2 %/s linear)

| actor | drawing | what |
|---|---|---|
| dog | `eat_last_34FR_floor` | eating the last: `chew` saw = 4 quick eat drawings |
| dog | `nose_push_eyes_up` | nose to the rim, pushing; `pupil` 0-1 = the eyes lift to the farmer |
| farmer | `knee_face_corner_34L` | knee and napkin arm, face in the corner, smiling |
| farmer | `smile_falter_return` | the smile falters (ONE drawing, 8 f), then the smile drawing returns |
| bowl | `empty_clean` | clean, empty |
| bowl | `pushed` | pushed: `push` 0-1 = 30 px toward his knee (3 drawings on twos) |

| frame | who | what |
|---|---|---|
| 1885 | dog | eating at the cut: `chew` saw 16 f (4 drawings) to 1928; farmer blink 1903 |
| 1934 | dog + bowl | 'ALL' (S 1933 hedge) + 1: nose_push_eyes_up and the bowl's pushed drawing on 1934; `push` .33 / .67 / 1 on 1934, 1936, 1938; eyes lift `pupil` 1940-1946; tail sway from 1948 |
| 1960 | farmer | the falter on 1960 (the Director's 'all' + 27; 26 f after the push: >= 24 f from the main gag), held 8 f, the smile drawing back on 1968 (both 2 f, no overshoot) |

**Swap frames (B first on screen):** 1934 dog: eat_last_34FR_floor -> nose_push_eyes_up; 1934 bowl: empty_clean -> pushed; 1960 farmer: knee_face_corner_34L -> smile_falter_return; 1968 farmer: smile_falter_return -> knee_face_corner_34L (back)

**Reads:** dog eat_last_34FR_floor (chew saw: 4 drawings) -> nose_push_eyes_up reads pupil 0-1, dy, tail; bowl empty_clean -> pushed reads push 0-1 (30 px); farmer knee_face_corner_34L -> smile_falter_return -> knee_face_corner_34L (dy, blink)

### Shot 52   frames 5405-5515   "expectations."   QUIET   camera push 1.0 -> 1.09307 about [540, 760] (5.08 %/s linear)

| actor | drawing | what |
|---|---|---|
| dog | `lying_34FR_toward_bowl_dusk` | lying by the bowl, face toward it |
| bowl | `bone_untouched` | big in the foreground where frame 1's bone landed |
| farmer | `step_sit_far_bandage` | far on the step, the bandaged hand |
| stack | `set_stacked` | as frame 1 |

| frame | who | what |
|---|---|---|
| 5405 | all | QUIET. No beat: KEN_IN_LOW again, opening on frame 1's framing (1.0 about [540, 760], same drift rate); breath, lamp flicker, blinks dog 5445, farmer 5475; hard cut to the card on 5516 |

**Swap frames (B first on screen):** none

**Reads:** dog lying_34FR_toward_bowl_dusk (dy, blink); bowl bone_untouched; farmer step_sit_far_bandage (dy, blink); stack set_stacked; st['light']['lamp']

## Batch B - Artist B: shots 7-15, 20-23, 28-34

### Shot 7   frames 667-793   "One month earlier, that same dog"   QUIET   camera push 1.0 -> 1.10508 about [520, 720] (5.0 %/s linear)

| actor | drawing | what |
|---|---|---|
| dog | `thin_wet_head_34FR_road` | thin, soaked, eye shut at asphalt level |
| dog | `thin_wet_head_eye_open` | the eye opens a crack, one catchlight (eased 12 f: lerp the lid by blend) |

| frame | who | what |
|---|---|---|
| 747 | dog | QUIET. 'SAME' (S 760): the lid lerps open 747-759 (in_out, no overshoot); breath 2 px (weak, 135 f); no blink (the eye opening is the beat) |

**Swap frames (B first on screen):** 753 dog: thin_wet_head_34FR_road -> thin_wet_head_eye_open (eased 747-759: blend .5 on 753, at rest 759)

**Reads:** dog thin_wet_head_34FR_road -> thin_wet_head_eye_open (eased: the lid by blend), dy; bg rain fall (saw)

### Shot 8   frames 794-866   "was dying,"   QUIET   camera push 1.0 -> 1.06089 about [520, 760] (5.07 %/s linear)

| actor | drawing | what |
|---|---|---|
| dog | `thin_wet_eye_ecu_high` | one half-shut amber eye, rain beading |

| frame | who | what |
|---|---|---|
| 794 | dog | QUIET. No beat: one slow blink 828-830 (3 f shut: lead rule; the Director's 6 f half blink is shortened), rain beads slide (bg beads, 60 f), breath 2 px |

**Swap frames (B first on screen):** none

**Reads:** dog thin_wet_eye_ecu_high (dy, blink); bg beads slide (saw)

### Shot 9   frames 867-994   "skin and bones, lying in the rain"   QUIET   camera push 1.0 -> 1.1087 about [540, 800] (5.14 %/s linear)

| actor | drawing | what |
|---|---|---|
| dog | `thin_wet_side_top_a` | curled on his side, top-down |
| dog | `thin_wet_side_top_b` | the shiver's second drawing (a 2-drawing cycle on twos) |

| frame | who | what |
|---|---|---|
| 867 | camera | QUIET. Slow push 1.0 -> 1.1087 with a 2 deg turn: `rot` 0 -> 2 linear |
| 944 | dog | 'LY-ing' (S 945): the shiver cycle from 944 (timeline drawing cycle, cycle_on 2: a, b, a, b...) to the cut; breath 2 px; rain rings (bg, 50 f) |

**Swap frames (B first on screen):** none

**Reads:** dog thin_wet_side_top_a / _b (the drawing cycles itself in st; dy); camera rot (deg); bg rain rings (saw)

### Shot 10   frames 995-1108   "by the side of the road."   QUIET   camera push 1.0 -> 1.09755 about [480, 860] (5.18 %/s linear)

| actor | drawing | what |
|---|---|---|
| farmer | `ots_34rear_walk` | over the shoulder, walking (`dy` step bob) |
| farmer | `ots_profile_worried` | stopped, head further to profile, brows up in the middle (eased 12 f: lerp the head by blend) |
| dog | `thin_wet_curl_mid` | a dark curl on the verge ahead |

| frame | who | what |
|---|---|---|
| 995 | farmer | QUIET. He is walking at the cut: step bob 2.5 px (15 f a step) until 1032, ending on a zero. The Director's 12 f step-in from out of frame is dropped (an entrance inside the first 15 f; the push carries the walk forward) |
| 1032 | farmer | 'ROAD' (S 1045): he stops and the head lerps to profile 1032-1044 (in_out, no overshoot); breath from 1044; no blink (worried, 1.9 s) |

**Swap frames (B first on screen):** 1038 farmer: ots_34rear_walk -> ots_profile_worried (eased 1032-1044: blend .5 on 1038, at rest 1044)

**Reads:** farmer ots_34rear_walk (dy) -> ots_profile_worried (eased: the head by blend); dog thin_wet_curl_mid (dy); bg rain

### Shot 11   frames 1109-1191   "The farmer picked him up,"   QUIET   camera pull 1.06935 -> 1.0 about [560, 760] (5.07 %/s linear)

| actor | drawing | what |
|---|---|---|
| farmer | `kneel_lift_34FR_low` | kneeling, lifting the dog to his chest |
| dog | `wrapped_thin_wet` | wrapped in the red-check scarf |

| frame | who | what |
|---|---|---|
| 1109 | all | QUIET. No beat: one breath cycle on the farmer (2.5 px), the dog's weak breath against it (1.5 px, opposite phase), rain; farmer blink 1153 |

**Swap frames (B first on screen):** none

**Reads:** farmer kneel_lift_34FR_low (dy, blink); dog wrapped_thin_wet (dy); bg rain

### Shot 12   frames 1192-1250   "carried him home,"   QUIET   camera push 1.0 -> 1.04964 about [540, 800] (5.14 %/s linear)

| actor | drawing | what |
|---|---|---|
| farmer | `walk_carry_profile_R` | walking screen-right with the bundle: `step` saw = 2 step drawings (15 f each, floor(step x 2)) + dy bob |
| dog | `wrapped_thin_wet_peek` | the face peeking from the scarf (moves with the farmer) |

| frame | who | what |
|---|---|---|
| 1192 | all | QUIET. The track: the background slides with `travel['road_bg']` 0 -> 1 = 0 -> -174 px (3 px a frame, linear); the farmer walks on the spot: `step` saw 30 f (2 drawings, 15 f each) and a 2.5 px bob on 15 f; the dog rides it |

**Swap frames (B first on screen):** none

**Reads:** farmer walk_carry_profile_R reads step (saw: 2 step drawings) + dy; dog wrapped_thin_wet_peek (dy, follows him); st['travel']['road_bg'] 0-1 = background pan 3 px a frame; bg rain

### Shot 13   frames 1251-1337   "and gave him bread."   QUIET   camera push 1.0 -> 1.07451 about [520, 860] (5.2 %/s linear)

| actor | drawing | what |
|---|---|---|
| dog | `thin_wet_lying_bowl_34FL` | lying at the bowl |
| dog | `thin_wet_eat_lying` | the first bite of bread (eased 12 f); then `chew` saw = 2 chew drawings |
| bowl | `bread` | the chipped bowl of torn bread |
| farmer_hand | `on_rim_R` | the farmer's hand on the rim |

| frame | who | what |
|---|---|---|
| 1271 | dog | QUIET. 'BREAD' (S 1284): eat drawing eased 1271-1283; slow chew `chew` 24 f from 1287; blink 1265 (before the bite); the hand on the rim breathes 1.5 px; lamp flicker |

**Swap frames (B first on screen):** 1277 dog: thin_wet_lying_bowl_34FL -> thin_wet_eat_lying (eased 1271-1283: blend .5 on 1277, at rest 1283)

**Reads:** dog thin_wet_lying_bowl_34FL -> thin_wet_eat_lying (eased), chew saw (2 drawings), dy, blink; bowl bread; farmer_hand on_rim_R (dy); st['light']['lamp']

### Shot 14   frames 1338-1457   "He saved his life."   QUIET   camera push 1.0 -> 1.09847 about [560, 700] (4.96 %/s linear)

| actor | drawing | what |
|---|---|---|
| dog | `thin_wet_head_up_34FR` | eyes lifting to his face |
| dog | `thin_collar_ears_lift` | collared, ears lift a little (eased 14 f); `wag` = one weak wag in the shoulders |
| farmer | `tie_collar_34FL_high` | tying the strip: `tie` -1..1 = the hands working the knot |
| farmer | `kind_smile_hands_away` | the knot done, hands leave, a kind smile (eased 14 f) |

| frame | who | what |
|---|---|---|
| 1370 | dog + farmer | QUIET. 'LIFE' (S 1385): both eased 1370-1384; the knot `tie` loop stops on a zero at 1370; the one weak wag `wag` 1384-1414; blinks farmer 1356, dog 1414 |

**Swap frames (B first on screen):** 1377 dog: thin_wet_head_up_34FR -> thin_collar_ears_lift (eased 1370-1384: blend .5 on 1377, at rest 1384); 1377 farmer: tie_collar_34FL_high -> kind_smile_hands_away (eased 1370-1384: blend .5 on 1377, at rest 1384)

**Reads:** dog thin_wet_head_up_34FR -> thin_collar_ears_lift (eased) reads wag, dy, blink; farmer tie_collar_34FL_high (tie -1..1) -> kind_smile_hands_away (eased), dy, blink

### Shot 15   frames 1458-1561   "From that day on, every single"   QUIET   camera pull 1.08715 -> 1.0 about [540, 760] (5.08 %/s linear)

| actor | drawing | what |
|---|---|---|
| dog | `mesh_face_34F_recovering` | pressed to the mesh |
| dog | `mesh_face_ears_up` | ears shot up (eased 10 f); `tail` saw = the 2-drawing tail blur behind the mesh |
| parcel | `open` | the paper parcel of raw meat opening in his ball hands |

| frame | who | what |
|---|---|---|
| 1513 | dog | QUIET (lead: the rescue runs to 15). 'EV-ery' (S 1524): ears eased 1513-1523 (no overshoot); `tail` saw 4 f (2 blur drawings on twos) from 1523; blink 1480; the parcel in his hands breathes 1.5 px |

**Swap frames (B first on screen):** 1518 dog: mesh_face_34F_recovering -> mesh_face_ears_up (eased 1513-1523: blend .5 on 1518, at rest 1523)

**Reads:** dog mesh_face_34F_recovering -> mesh_face_ears_up (eased: the ears by blend) reads tail (saw, 2 blur drawings), dy, blink; parcel open (dy)

### Shot 20   frames 2001-2111   "Then, one bad month,"   camera push 1.0 -> 1.08916 about [600, 660] (4.86 %/s linear)

| actor | drawing | what |
|---|---|---|
| farmer | `supper_bread_34FR` | alone at supper; `pupil` 0-1 = eyes up to the tin (lead the head 3 f) |
| farmer | `look_up_tin` | head up to the round tin on the shelf |
| dog | `far_door_lying` | far, through the door, lying by his empty bowl |

| frame | who | what |
|---|---|---|
| 2055 | farmer | 'BAD' (S 2057) + 1: pupils up 2055-2058, look_up_tin on 2058 (1.04 -> 1 over 4 f); blinks 2021, 2088; the far dog breathes, tail sways slowly; flame flicker |

**Swap frames (B first on screen):** 2058 farmer: supper_bread_34FR -> look_up_tin

**Reads:** farmer supper_bread_34FR (pupil 0-1) -> look_up_tin (dy, blink); dog far_door_lying (dy, tail); st['light']['flame']

### Shot 21   frames 2112-2217   "the money ran out."   camera pull 1.0888 -> 1.0 about [560, 760] (5.07 %/s linear)

| actor | drawing | what |
|---|---|---|
| farmer | `tin_upside_down_34FL` | the tin upside down over the table |
| farmer | `tin_peer_one_eye` | the tin raised to his face, one eye at the rim, the other shut (no blink) |
| coin | `in_tin` | inside the tin |
| coin | `drop_roll` | falling then rolling: `drop` 0-1 = the fall (t^2, 8 f), `roll` 0-1 = the wide circle, settling flat at 1 |

| frame | who | what |
|---|---|---|
| 2141 | coin | 'OUT' (S 2148 hedge) + 1: drop_roll from 2141, `drop` 0 -> 1 as t^2 2141-2149 (keyed every frame), hits the table on 2149; `roll` 0 -> 1 out_cubic 2149-2179, flat at 1 |
| 2180 | farmer | the one-eye peer on 2180 (1.05 -> 1 over 6 f; 31 f after the coin), held 38 f through the P3 pause; blink 2130 only (before) |

**Swap frames (B first on screen):** 2141 coin: in_tin -> drop_roll; 2180 farmer: tin_upside_down_34FL -> tin_peer_one_eye

**Reads:** farmer tin_upside_down_34FL -> tin_peer_one_eye (dy, blink); coin in_tin -> drop_roll reads drop 0-1 (fall) and roll 0-1 (circle, flat at 1); st['light']['flame']

### Shot 22   frames 2218-2359   "The farmer couldn't afford meat anymore,"   QUIET   camera push 1.0 -> 1.11628 about [600, 700] (4.95 %/s linear)

| actor | drawing | what |
|---|---|---|
| dog | `sit_expectant_34profR` | sitting up, expectant; `tail` hopeful sway |
| dog | `sit_head_tilt` | head tilted (eased 12 f) |
| farmer | `doorway_empty_hands` | far, in the lit doorway, empty hands |
| farmer | `doorway_hands_open` | the empty hands open a little (eased 12 f) |
| set | `waiting` | the plated set waiting on the crate |

| frame | who | what |
|---|---|---|
| 2294 | dog + farmer | QUIET (Director). 'any-MORE' (S 2307, UNCERTAIN: no m dip in the voice; frame check): both eased 2294-2306; the tail sways until 2294; blinks dog 2248, 2332, farmer 2268 |

**Swap frames (B first on screen):** 2300 dog: sit_expectant_34profR -> sit_head_tilt (eased 2294-2306: blend .5 on 2300, at rest 2306); 2300 farmer: doorway_empty_hands -> doorway_hands_open (eased 2294-2306: blend .5 on 2300, at rest 2306)

**Reads:** dog sit_expectant_34profR (tail) -> sit_head_tilt (eased), dy, blink; farmer doorway_empty_hands -> doorway_hands_open (eased), dy, blink; set waiting static

### Shot 23   frames 2360-2474   "but he still found something,"   QUIET   camera push 1.0 -> 1.09495 about [580, 720] (5.0 %/s linear)

| actor | drawing | what |
|---|---|---|
| farmer | `larder_kneel_34FL` | on one knee, lifting the crock's cloth |
| farmer | `larder_hope_smile` | a small hopeful smile (eased 12 f) |

| frame | who | what |
|---|---|---|
| 2384 | farmer | QUIET (Director). 'FOUND' (S 2397): the smile eased 2384-2396; blink 2426 |

**Swap frames (B first on screen):** 2390 farmer: larder_kneel_34FL -> larder_hope_smile (eased 2384-2396: blend .5 on 2390, at rest 2396)

**Reads:** farmer larder_kneel_34FL -> larder_hope_smile (eased), dy, blink; st['light']['flame']

### Shot 28   frames 2897-3012   "In that moment, the dog didn't remember"   QUIET   camera push 1.0 -> 1.09558 about [480, 720] (4.99 %/s linear)

| actor | drawing | what |
|---|---|---|
| dog | `stare_34FL_night` | alone in the dark run, staring out hard (no blink) |
| dog | `stare_eyes_to_bone` | the eyes slide to the bone, not to the farmer (eased 12 f: the pupils by blend) |
| farmer_hand | `bandaged_exit` | the scarf-bandaged hand at the top right edge: `exit` 0-1 = out of frame |

| frame | who | what |
|---|---|---|
| 2912 | farmer_hand | QUIET. The hand leaves 2912-2936 (`exit` in_cubic, out of frame by 2936); one thing at a time: then the eyes |
| 2949 | dog | 'DOG' (S 2962): the eyes eased to the bone 2949-2961; the stare holds to the cut; no blink, no tail |

**Swap frames (B first on screen):** 2955 dog: stare_34FL_night -> stare_eyes_to_bone (eased 2949-2961: blend .5 on 2955, at rest 2961)

**Reads:** dog stare_34FL_night -> stare_eyes_to_bone (eased: pupils by blend), dy; farmer_hand bandaged_exit reads exit 0-1

### Shot 29   frames 3013-3067   "the rain."   QUIET   camera push 1.0 -> 1.04567 about [520, 760] (5.07 %/s linear)

| actor | drawing | what |
|---|---|---|
| farmer | `kneel_lift_34FR_low` | the memory of shot 11 (soft-edged) |
| dog | `wrapped_thin_wet` | the memory of shot 11 |

| frame | who | what |
|---|---|---|
| 3013 | light | QUIET. The drain starts AT the cut (Director: the shot is only 55 f): `grey` 0 -> 1 in_out 3013-3053 (fit in linear light, 45 %+ of the start brightness, never a flash), held at 1 to the cut; breath, rain; no blink |

**Swap frames (B first on screen):** none

**Reads:** farmer kneel_lift_34FR_low (dy); dog wrapped_thin_wet; st['light']['grey'] 0-1 = the memory drain; bg rain

### Shot 30   frames 3068-3206   "He didn't remember the bread. He didn't remember a"   QUIET   camera pull 1.11957 -> 1.0 about [520, 860] (5.2 %/s linear)

| actor | drawing | what |
|---|---|---|
| dog | `thin_wet_eat_lying` | the memory of shot 13: `chew` until the drain |
| bowl | `bread` |  |
| farmer_hand | `on_rim_R` |  |
| memory | `vivid` | the drain state: st['light']['grey'] 0-1 |
| memory | `drain` | (the end of the light ramp, not a swap) |

| frame | who | what |
|---|---|---|
| 3117 | light | QUIET. 'BREAD' (S 3118) - 1: `grey` 0 -> 1 in_out 3117-3157, held; the chew and the lamp flicker run until 3117 (the memory freezes as it drains); breath stays |

**Swap frames (B first on screen):** none

**Reads:** dog thin_wet_eat_lying (chew saw, dy); bowl bread; farmer_hand on_rim_R (dy); memory vivid: st['light']['grey'] 0-1; st['light']['lamp']

### Shot 31   frames 3207-3331   "single night of meat."   QUIET   camera push 1.0 -> 1.0999 about [560, 640] (4.83 %/s linear)

| actor | drawing | what |
|---|---|---|
| farmer | `pov_lean_offer_smile` | the dog's POV: leaning in with the meat strip, smiling |
| memory | `vivid` | the drain state: st['light']['grey'] 0-1 |
| memory | `drain` | (the end of the light ramp) |

| frame | who | what |
|---|---|---|
| 3276 | light | QUIET. 'MEAT' (S 3277) - 1: `grey` 0 -> 1 in_out 3276-3316 (ends 16 f before the cut), held; farmer blink 3231 |

**Swap frames (B first on screen):** none

**Reads:** farmer pov_lean_offer_smile (dy, blink); memory vivid: st['light']['grey'] 0-1; st['light']['lamp']

### Shot 32   frames 3332-3419   "Only one thought was in his"   QUIET   camera push 1.0 -> 1.07443 about [520, 800] (5.13 %/s linear)

| actor | drawing | what |
|---|---|---|
| dog | `lying_chin_paws_night` | chin on paws in the dark run |
| dog | `lying_eyes_up_night` | the eyes slide up, the head still (eased 12 f: pupils by blend) |
| bowl | `bone_untouched` | the untouched bone |

| frame | who | what |
|---|---|---|
| 3367 | dog | QUIET (Director). 'THOUGHT' (S 3380): eyes eased 3367-3379; blink 3348 (before); breath; no tail |

**Swap frames (B first on screen):** 3373 dog: lying_chin_paws_night -> lying_eyes_up_night (eased 3367-3379: blend .5 on 3373, at rest 3379)

**Reads:** dog lying_chin_paws_night -> lying_eyes_up_night (eased), dy, blink; bowl bone_untouched

### Shot 33   frames 3420-3490   "head."   QUIET   camera push 1.0 -> 1.05991 about [540, 800] (5.14 %/s linear)

| actor | drawing | what |
|---|---|---|
| dog | `head_top_eyes_up` | top-down on his crown, eyes rolled up to the lens |
| thought | `none` | nothing yet |
| thought | `dot1` | the first small thought dot grows off his crown (eased 10 f: grow by blend, no overshoot) |

| frame | who | what |
|---|---|---|
| 3436 | thought | QUIET. 'HEAD' is the cut (3420, S 3424): the dot grows eased 3436-3446 (blend = size, no pop), then `rise` 0 -> 1 linear to the cut; the dog breathes; no blink (eyes rolled up) |

**Swap frames (B first on screen):** 3441 thought: none -> dot1 (eased 3436-3446: blend .5 on 3441, at rest 3446)

**Reads:** dog head_top_eyes_up (dy); thought none -> dot1 (eased: grow by blend) reads rise 0-1

### Shot 34   frames 3491-3631   "Why didn't I get meat today?"   QUIET   camera pull 1.11845 -> 1.0 about [540, 760] (5.08 %/s linear)

| actor | drawing | what |
|---|---|---|
| dog | `lying_eyes_up_right_night` | lying in the cold run, eyes up right |
| thought | `dots` | the rising dots (`rise` loop) |
| thought | `bubble_steak` | the warm bubble, full: the evening-3 steak (eased 10 f: bloom by blend, no overshoot); `steam` saw inside |
| bowl | `bone_untouched` |  |

| frame | who | what |
|---|---|---|
| 3522 | thought | QUIET (Director). 'MEAT' (S 3533): the bubble blooms eased 3522-3532 (no overshoot); steam inside `steam` saw 50 f; dog blink 3572 |

**Swap frames (B first on screen):** 3527 thought: dots -> bubble_steak (eased 3522-3532: blend .5 on 3527, at rest 3532)

**Reads:** dog lying_eyes_up_right_night (dy, blink); thought dots (rise) -> bubble_steak (eased: bloom by blend) reads steam saw; bowl bone_untouched

## Batch C - Artist C: shots 24-27, 35-51

### Shot 24   frames 2475-2576   "one bone."   QUIET   camera push 1.0 -> 1.08755 about [540, 860] (5.2 %/s linear)

| actor | drawing | what |
|---|---|---|
| farmer | `kneel_basin_down_34FL` | kneeling, the basin covering the bowl |
| farmer | `plain_lift_hope_smile` | the basin lifted plainly, a small hopeful smile (eased 26 f: lerp the basin up by blend; NO flourish) |
| bowl | `covered` | under the basin |
| bowl | `one_bone` | one raw bone in the chipped bowl (shown as the basin clears it: same blend) |
| dog | `sit_34F_night` | sitting, eyes on the bowl |
| dog | `inspector_ears_flat` | ears flatten slowly (eased 14 f), eyes stay on the bone |
| yard | `night_moon` | cool night light, dimmer than the evenings |

| frame | who | what |
|---|---|---|
| 2475 | camera | EVENING_LOCK (as 16-18): opens on 1.0 about [540, 860] with the same drift rate |
| 2490 | farmer + bowl | QUIET (lead: slow and plain). The lift eased in_out 2490-2516 (26 f, no overshoot, no flourish); blend .5 on 2503 = 'BONE' S 2507 - 1 (the bone is seen on the word); bowl covered -> one_bone on the same blend |
| 2520 | dog | ears flatten eased 2520-2534 (no overshoot), eyes stay on the bone; no tail; then the J6 pause holds bone and smile 2534-2576 (43 f): breath only, farmer blink 2552 |

**Swap frames (B first on screen):** 2503 farmer: kneel_basin_down_34FL -> plain_lift_hope_smile (eased 2490-2516: blend .5 on 2503, at rest 2516); 2503 bowl: covered -> one_bone (eased 2490-2516: blend .5 on 2503, at rest 2516); 2527 dog: sit_34F_night -> inspector_ears_flat (eased 2520-2534: blend .5 on 2527, at rest 2534)

**Reads:** farmer kneel_basin_down_34FL -> plain_lift_hope_smile (eased: the basin rises by blend), dy, blink; bowl covered -> one_bone (same blend); dog sit_34F_night -> inspector_ears_flat (eased: ears by blend), dy; yard night_moon

### Shot 25   frames 2577-2693   "He held it out with a smile,"   QUIET   camera push 1.0 -> 1.09641 about [600, 720] (4.99 %/s linear)

| actor | drawing | what |
|---|---|---|
| dog | `ots_34rear_night` | his cheek and folded ear big at the lower left |
| dog | `ots_ears_flat` | ears flat, the eye hardens (eased 12 f) |
| farmer | `kneel_hold_bone_smile` | kneeling, the raw bone held out, smiling |

| frame | who | what |
|---|---|---|
| 2624 | dog | QUIET. 'SMILE' (S 2637): ears flat eased 2624-2636; no blink and no tail on the dog from here to 2896; farmer blinks 2597, 2664 (smiling, unaware) |

**Swap frames (B first on screen):** 2630 dog: ots_34rear_night -> ots_ears_flat (eased 2624-2636: blend .5 on 2630, at rest 2636)

**Reads:** dog ots_34rear_night -> ots_ears_flat (eased), dy; farmer kneel_hold_bone_smile (dy, blink)

### Shot 26   frames 2694-2747   "and the dog"   QUIET   camera push 1.0 -> 1.04371 about [480, 700] (4.95 %/s linear)

| actor | drawing | what |
|---|---|---|
| dog | `lip_lift_profile_R` | the lip already lifted off a tooth, the white at the eye corner (no blink) |

| frame | who | what |
|---|---|---|
| 2694 | dog | QUIET. No beat: the snarl is the cut drawing, held; breath 2 px (one cycle, the dog's idle loop); no blink; the drift (lead) instead of the Director's lock |

**Swap frames (B first on screen):** none

**Reads:** dog lip_lift_profile_R (dy)

### Shot 27   frames 2748-2896   "bit the hand that saved him."   QUIET   camera push 1.0 -> 1.12823 about [520, 860] (5.2 %/s linear)

| actor | drawing | what |
|---|---|---|
| farmer | `ots_high_reach` | the cheek, moustache and cap at the top edge; his ball hand in the jaws |
| farmer | `ots_high_hand_back` | the hand pulled back to his chest (eased 14 f) |
| dog | `snap_up_34F` | the snap: jaws on the hand (no blink) |
| dog | `backed_in_shadow` | backed into the kennel's shadow (eased 14 f: slide him back and darken by blend) |
| bone | `falling` | tumbling: `fall` 0-1 = the drop to the straw (t^2), `rot_add` the tumble |
| bone | `in_straw` | lying in the straw |

| frame | who | what |
|---|---|---|
| 2748 | bone | QUIET. The cut on 'bit' (S 2750) is the bite (no shake: the one jolt is the opening snap). The bone is already falling: `fall` 0 -> 1 as t^2 2748-2766 (every frame), tumbling `rot_add` 0 -> 150 deg; in_straw from 2766 (1 f contact, no bounce: the one drawing change in the quiet zone that is not eased) |
| 2799 | farmer + dog | 'SAVED' (S 2814): both eased 2799-2813; then the pause holds to the cut (84 f): breath on both all shot; no blink on either (hurt / backed off) |

**Swap frames (B first on screen):** 2766 bone: falling -> in_straw (contact); 2806 farmer: ots_high_reach -> ots_high_hand_back (eased 2799-2813: blend .5 on 2806, at rest 2813); 2806 dog: snap_up_34F -> backed_in_shadow (eased 2799-2813: blend .5 on 2806, at rest 2813)

**Reads:** farmer ots_high_reach -> ots_high_hand_back (eased), dy; dog snap_up_34F -> backed_in_shadow (eased: back and darken by blend), dy; bone falling reads fall 0-1 + rot_add -> in_straw

### Shot 35   frames 3632-3713   "Psychologists call this"   QUIET   camera push 1.0 -> 1.06943 about [420, 900] (5.14 %/s linear)

| actor | drawing | what |
|---|---|---|
| farmer_hand | `bandaged_set_bowl_side` | the bandaged hand holding the bowl: `down` 0-1 = lowered to the cloth (with the bowl) |
| bowl | `bone_untouched` | held above the crate |
| bowl | `down` | set down on the cloth (eased 14 f: lower by blend) |
| dog | `soft_behind_mesh` | soft behind the mesh |

| frame | who | what |
|---|---|---|
| 3647 | tag_fl | QUIET (Director). Slides in 3647-3657; then the set-down: one thing at a time |
| 3674 | farmer_hand + bowl | 'CALL' (S 3689): the hand and bowl lower 3674-3688 (in_out, no overshoot), at rest 26 f; the match cut to 36 on 3714: same spot, same framing (1.06943) |

**Swap frames (B first on screen):** 3681 bowl: bone_untouched -> down (eased 3674-3688: blend .5 on 3681, at rest 3688)

**Reads:** farmer_hand bandaged_set_bowl_side reads down 0-1; bowl bone_untouched -> down (eased); dog soft_behind_mesh (dy, blink); st['light']['lamp']; tag_fl slide

### Shot 36   frames 3714-3831   "hedonic adaptation."   QUIET   camera push 1.06943 -> 1.16973 about [420, 900] (5.14 %/s linear)

| actor | drawing | what |
|---|---|---|
| mother | `set_tiffin_side_34FL` | her hand setting the 1-tier tiffin down at the same spot (already down at the cut: the match) |
| son | `far_phone_34FR` | far end, on his phone |
| son | `look_up_curious` | looks up, curious (eased 12 f) |
| tiffin | `tiers1` | one tier |

| frame | who | what |
|---|---|---|
| 3714 | camera | QUIET (Director). MATCH CUT: opens on 35's last framing (1.069435 about [420, 900]) and keeps drifting in; `rack` 0 -> 1 in_out 3764-3778 ('a-dap-TA-tion' S 3779) |
| 3766 | son | looks up eased 3766-3778; blink 3804; the mother's hand breathes 1.5 px |

**Swap frames (B first on screen):** 3772 son: far_phone_34FR -> look_up_curious (eased 3766-3778: blend .5 on 3772, at rest 3778)

**Reads:** mother set_tiffin_side_34FL (dy); son far_phone_34FR -> look_up_curious (eased), dy, blink; tiffin tiers1; camera reads rack 0-1 (0 = tiffin sharp, 1 = the son); tag_fl static

### Shot 37   frames 3832-3926   "At the start, every bit of"   camera push 1.0 -> 1.08045 about [540, 800] (5.14 %/s linear)

| actor | drawing | what |
|---|---|---|
| son | `table_34FR_morning1` | big at the table, phone in hand |
| son | `phone_down_reach` | the phone face down, reaching for the tiffin |
| mother | `counter_slide_34FL` | behind the counter, sliding the tiffin: `slide` 0-1 = her arm with the tiffin |
| tiffin | `tiers1` | at her side of the counter |
| tiffin | `slid` | slid to him (eased 14 f: slide by blend) |

| frame | who | what |
|---|---|---|
| 3832 | camera | KT_TABLE: the mornings 37, 41, 42, 43 open on 1.0 about [540, 800] with the same drift rate |
| 3871 | tiffin + mother + son | 'EV-ery' (S 3886) - 1: the tiffin and her arm slide 3871-3885 (in_out); the son's swap lands on 3885 (two things on one frame); blinks son 3850, mother 3905 |

**Swap frames (B first on screen):** 3878 tiffin: tiers1 -> slid (eased 3871-3885: blend .5 on 3878, at rest 3885); 3885 son: table_34FR_morning1 -> phone_down_reach

**Reads:** son table_34FR_morning1 (scroll) -> phone_down_reach (dy, blink); mother counter_slide_34FL reads slide 0-1 (dy, blink); tiffin tiers1 -> slid (eased); tag_fl static

### Shot 38   frames 3927-4043   "care feels like a gift."   camera push 1.0 -> 1.09674 about [520, 720] (5.0 %/s linear)

| actor | drawing | what |
|---|---|---|
| son | `open_lid_34FL` | opening the lid |
| son | `cheek_hands_bliss` | both ball hands at the cheeks, eyes shut in bliss, shoulders up (no blink) |
| mother | `soft_proud` | soft behind, a small proud smile |

| frame | who | what |
|---|---|---|
| 3989 | son | 'GIFT' (S 3995) + 1: wind-up 3989-3995 (dy +3, out_cubic), the swap on 3996 (1.06 -> 1 over 6 f), held 48 f with the steam; blink 3947 (before); mother blink 4020 |

**Swap frames (B first on screen):** 3996 son: open_lid_34FL -> cheek_hands_bliss

**Reads:** son open_lid_34FL -> cheek_hands_bliss (dy, blink); mother soft_proud (dy, blink); bg steam rise

### Shot 39   frames 4044-4187   "Extra effort, extra love, extra"   camera push 1.0 -> 1.12051 about [600, 760] (5.06 %/s linear)

| actor | drawing | what |
|---|---|---|
| mother | `counter_34FR_apron` | at the counter |
| mother | `knife_squint` | squinting over the knife (no blink) |
| mother | `heart_soft_smile` | setting the heart paratha in with both hands, soft smile |
| tiffin | `tiers1_open` | one tier, open |
| tiffin | `tiers2_carrot` | tier 2: carrot flowers |
| tiffin | `tiers3_heart` | tier 3: the heart paratha |

| frame | who | what |
|---|---|---|
| 4071 | mother + tiffin | 'EF-fort' (S 4070, UNCERTAIN: Editor flag; the vowel read after the glottal dip) + 1: knife_squint and tier 2 on 4071; 'LOVE' (S 4122 hedge) + 1: heart_soft_smile and tier 3 on 4123 (each 2 f, 1.05 / 1.04 settles); 52 f apart (one accent a second is broken by the words: listed); blinks 4058, 4153 |

**Swap frames (B first on screen):** 4071 mother: counter_34FR_apron -> knife_squint; 4071 tiffin: tiers1_open -> tiers2_carrot; 4123 mother: knife_squint -> heart_soft_smile; 4123 tiffin: tiers2_carrot -> tiers3_heart

**Reads:** mother counter_34FR_apron -> knife_squint -> heart_soft_smile (dy, blink); tiffin tiers1_open -> tiers2_carrot -> tiers3_heart; tag_fl static

### Shot 40   frames 4188-4265   "time."   camera push 1.0 -> 1.06515 about [540, 760] (5.08 %/s linear)

| actor | drawing | what |
|---|---|---|
| mother | `asleep_stir_a` | asleep on her feet, the stir on a 2-drawing cycle (12 f each); mouth open |
| mother | `asleep_stir_b` | asleep on her feet, the stir on a 2-drawing cycle (12 f each); mouth open |
| mother | `jolt_awake_stir` | the head-jolt awake, eyes open; then `stir` saw = she stirs on (no blink) |
| tiffin | `tiers4` | four tiers on the counter |

| frame | who | what |
|---|---|---|
| 4188 | mother | the HARD CUT on 'time' (S of 'time' 4197 is inside the shot; the time-jump is the cut): asleep_stir_a/b every 12 f (24 f a stir; the Director's 'on twos' = 4 f a stir would read as a judder); slow sleep breath 3 px / 150 f; mouth 'open' |
| 4225 | mother | the head-jolt on 4225 (1.06 -> 1 over 6 f; mouth 'shut'), then `stir` saw 24 f from 4233; no blink (asleep, then wide awake); deadpan: the drift is the only camera move |

**Swap frames (B first on screen):** 4225 mother: (cycle) -> jolt_awake_stir

**Reads:** mother asleep_stir cycle (st gives a/b) -> jolt_awake_stir reads stir (saw) and mouth ('open'/'shut'), dy; tiffin tiers4; tag_fl static

### Shot 41   frames 4266-4368   "But slowly, gifts become"   camera push 1.0 -> 1.0873 about [540, 800] (5.14 %/s linear)

| actor | drawing | what |
|---|---|---|
| son | `table_phone_up` | phone up in one hand |
| son | `nod_glance_phone` | glances up, smiles, nods once (`dy` = the nod) |
| mother | `counter_slide_34FL` | behind the counter |
| tiffin | `tiers4` |  |

| frame | who | what |
|---|---|---|
| 4281 | tag_lucas | slides in 4281-4291 |
| 4328 | son | 'GIFTS' (S 4327) + 1: nod_glance_phone on 4328 (1.04 -> 1 over 4 f), the nod dy 0 -> 4 -> 0 px 4330-4344 (in_out); scroll until 4326; breath from 4346; blink 4352; mother blink 4306 |

**Swap frames (B first on screen):** 4328 son: table_phone_up -> nod_glance_phone

**Reads:** son table_phone_up (scroll) -> nod_glance_phone (dy = the nod, blink); mother counter_slide_34FL (dy, blink); tiffin tiers4; tag_lucas slide

### Shot 42   frames 4369-4476   "normal, and normal becomes"   camera push 1.0 -> 1.09158 about [540, 800] (5.14 %/s linear)

| actor | drawing | what |
|---|---|---|
| son | `take_no_look` | takes it without looking up; `scroll` thumb |
| mother | `counter_watch` | watching him |
| mother | `smile_fade` | her smile fades a notch |
| tiffin | `tiers4` |  |

| frame | who | what |
|---|---|---|
| 4435 | mother | 'NOR-mal' (S 4434 hedge) + 1: smile_fade on 4435 (2 f, no overshoot); the son scrolls the whole shot; blinks son 4399, mother 4387 (none after the fade) |

**Swap frames (B first on screen):** 4435 mother: counter_watch -> smile_fade

**Reads:** son take_no_look (scroll, dy, blink); mother counter_watch -> smile_fade (dy, blink); tiffin tiers4; tag_lucas static

### Shot 43   frames 4477-4592   "expected."   camera push 1.0 -> 1.09843 about [540, 800] (5.14 %/s linear)

| actor | drawing | what |
|---|---|---|
| son | `palm_out_scroll` | palm held out sideways, eyes on the phone (`scroll`) |
| son | `palm_out_full` | the full tiffin in his open palm |
| son | `slide_back_no_look` | slides yesterday's empty tiffin back without looking |
| mother | `counter_hold_tiffin` | holding the full tiffin |
| mother | `place_in_palm` | sets it in his palm |
| mother | `flat_look_down` | a flat small look down at the empty one |
| tiffin | `tiers4` | the full tiffin (in her hands, then his) |
| tiffin_empty | `yesterday` | yesterday's empty tiffin by his elbow |
| tiffin_empty | `slid_back` | slid back across the table: `slide` 0-1 = 30 px in 3 drawings on twos (as the bowl push in 19) |

| frame | who | what |
|---|---|---|
| 4501 | mother + son | 'ex-PEC-ted' (S 4500, UNCERTAIN: Editor flag; the PEC vowel read after s 4489-4495 and the p closure) + 1: place_in_palm and palm_out_full on 4501 (1.04 -> 1 over 4 f); the Director had 4493 on 'expected' + 16 |
| 4530 | son + tiffin_empty | the slide back on 4530: slide_back_no_look, `slide` .33 / .67 / 1 on 4530, 4532, 4534 (30 px); 29 f after the palm (>= 24) |
| 4560 | mother | flat_look_down on 4560 (2 f, no overshoot: at rest on 4561, before 4569); then the 1.2 s beat holds: breath only, the son's scroll stops on a zero at 4560; mother blink 4491 only (none on the flat look) |

**Swap frames (B first on screen):** 4501 son: palm_out_scroll -> palm_out_full; 4501 mother: counter_hold_tiffin -> place_in_palm; 4530 son: palm_out_full -> slide_back_no_look; 4530 tiffin_empty: yesterday -> slid_back; 4560 mother: place_in_palm -> flat_look_down

**Reads:** son palm_out_scroll -> palm_out_full -> slide_back_no_look (scroll, dy); mother counter_hold_tiffin -> place_in_palm -> flat_look_down (dy, blink); tiffin tiers4 (drawn in whichever hand the mother's / son's drawing holds); tiffin_empty yesterday -> slid_back reads slide 0-1; tag_lucas static

### Shot 44   frames 4593-4677   "Then one day, you can only give"   QUIET   camera push 1.0 -> 1.06996 about [580, 720] (5.0 %/s linear)

| actor | drawing | what |
|---|---|---|
| mother | `night_hold_empty_tier` | tired, holding the empty fifth tier |
| mother | `set_empty_on_top` | sets it on the stack anyway (eased 14 f) |
| tiffin | `tiers4_full` | four tiers packed |
| tiffin | `tiers5_top_empty` | the empty fifth on top (same blend) |

| frame | who | what |
|---|---|---|
| 4634 | mother + tiffin | QUIET (lead: from 'Then one day'). Tag slides in 4608-4618; 'YOU' (S 4649): the tier set on top eased 4634-4648; tired breath 3 px / 150 f; blink 4623 |

**Swap frames (B first on screen):** 4641 mother: night_hold_empty_tier -> set_empty_on_top (eased 4634-4648: blend .5 on 4641, at rest 4648); 4641 tiffin: tiers4_full -> tiers5_top_empty (eased 4634-4648: blend .5 on 4641, at rest 4648)

**Reads:** mother night_hold_empty_tier -> set_empty_on_top (eased), dy, blink; tiffin tiers4_full -> tiers5_top_empty (eased, with her hands); tag_kt slide

### Shot 45   frames 4678-4799   "80%, and they don't"   QUIET   camera push 1.0 -> 1.10489 about [540, 860] (5.2 %/s linear)

| actor | drawing | what |
|---|---|---|
| son | `far_phone_head_down` | far end, eyes on the phone |
| tiffin | `row5_four_full` | the five tiers in a row, four full and steaming, the fifth bare |
| steam | `loop` | steam over the four full tiers (`rise` saw) |
| steam | `swell` | (the swell is st['light']['steam'] 0 -> 1 -> 0) |

| frame | who | what |
|---|---|---|
| 4700 | light | QUIET. The swell: `steam` 0 -> 1 in_out 4700-4720, back to 0 4720-4760 (one breath of steam, a designed rise and fall); steam `rise` saw all shot; son blink 4702 |

**Swap frames (B first on screen):** none

**Reads:** son far_phone_head_down (scroll, dy, blink); tiffin row5_four_full; steam loop reads rise (saw) and st['light']['steam'] 0-1 (the swell: denser, taller)

### Shot 46   frames 4800-4920   "see the 80% you gave."   QUIET   camera pull 1.0993 -> 1.0 about [560, 700] (4.96 %/s linear)

| actor | drawing | what |
|---|---|---|
| son | `close_phone_34FR` | the phone's glow on his face, eyes stay on the phone |
| steam | `loop` | soft foreground steam (`rise` saw) |
| steam | `curl_past` | (the curl is `curl` 0-1 on the steam actor) |

| frame | who | what |
|---|---|---|
| 4822 | steam | QUIET. 'EIGH-ty' (S 4823 hedge) - 1: `curl` 0 -> 1 linear 4822-4882; blinks 4816, 4892; phone glow flicker |

**Swap frames (B first on screen):** none

**Reads:** son close_phone_34FR (dy, blink); steam loop reads rise (saw) and curl 0-1 (the curl past his face); st['light']['glow']; tag_kt static

### Shot 47   frames 4921-4976   "They only see the"   QUIET   camera push 1.0 -> 1.04553 about [540, 700] (4.97 %/s linear)

| actor | drawing | what |
|---|---|---|
| son | `eyes_ecu_slide_up` | his eyes leave the phone: `pupil` 0-1 = down at the phone -> up to the right |

| frame | who | what |
|---|---|---|
| 4921 | son | QUIET. Drawn moving (Director): `pupil` .3 -> 1 out_cubic 4921-4951, then held; no blink (the first look away from the phone) |

**Swap frames (B first on screen):** none

**Reads:** son eyes_ecu_slide_up reads pupil 0-1 (dy)

### Shot 48   frames 4977-5108   "20% you didn't."   QUIET   camera push 1.0 -> 1.11078 about [520, 760] (5.07 %/s linear)

| actor | drawing | what |
|---|---|---|
| son | `lift_empty_tier_34FL` | lifting only the empty top tier |
| son | `tilt_empty_look` | tilts it toward him and looks in (eased 14 f, no comic face) |
| mother | `doorway_soft` | soft in the doorway |
| tiffin | `four_full_one_lifted` |  |

| frame | who | what |
|---|---|---|
| 5017 | son | QUIET. 'DID-n't' (S 5032): the tilt eased 5017-5031; blinks son 5071, mother 5003 |

**Swap frames (B first on screen):** 5024 son: lift_empty_tier_34FL -> tilt_empty_look (eased 5017-5031: blend .5 on 5024, at rest 5031)

**Reads:** son lift_empty_tier_34FL -> tilt_empty_look (eased), dy, blink; mother doorway_soft (dy, blink); tiffin four_full_one_lifted; bg steam

### Shot 49   frames 5109-5197   "Giving more and more doesn't"   QUIET   camera push 1.0 -> 1.07532 about [540, 800] (5.14 %/s linear)

| actor | drawing | what |
|---|---|---|
| stack | `crate_cloth` | crate and cloth |
| stack | `basin_on_top` | the basin set on top (eased 20 f, with the hand) |
| farmer_hand | `bandaged_basin_in` | the bandaged hand with the basin: `enter` 0-1 = in from the top right edge to the stack |
| dog | `mesh_face_34F_dusk` | beside the stack behind the mesh |

| frame | who | what |
|---|---|---|
| 5138 | farmer_hand + stack | QUIET. 'MORE' (S 5159 hedge): the hand enters and sets the basin 5138-5158 (in_out, one move; 14 f would cross the frame at 2x the ladder's hand speed), the hand rests on it to the cut; dog blinks 5125, 5182 |

**Swap frames (B first on screen):** 5148 stack: crate_cloth -> basin_on_top (eased 5138-5158: blend .5 on 5148, at rest 5158)

**Reads:** stack crate_cloth -> basin_on_top (eased, with the hand); farmer_hand bandaged_basin_in reads enter 0-1; dog mesh_face_34F_dusk (dy, blink)

### Shot 50   frames 5198-5295   "always raise your value."   QUIET   camera pull 1.07999 -> 1.0 about [600, 700] (4.95 %/s linear)

| actor | drawing | what |
|---|---|---|
| farmer | `step_sit_34FR_bandage` | sitting on the step, looking toward the kennel |
| farmer | `step_look_bandage` | eyes down to the bandaged hand (eased 12 f) |

| frame | who | what |
|---|---|---|
| 5234 | farmer | QUIET. 'VAL-ue' (S 5247): eyes eased 5234-5246; blink 5218 (before); lamp flicker |

**Swap frames (B first on screen):** 5240 farmer: step_sit_34FR_bandage -> step_look_bandage (eased 5234-5246: blend .5 on 5240, at rest 5246)

**Reads:** farmer step_sit_34FR_bandage -> step_look_bandage (eased), dy, blink; st['light']['lamp']

### Shot 51   frames 5296-5404   "Sometimes, it only raises their"   QUIET   camera push 1.0 -> 1.09101 about [480, 760] (5.06 %/s linear)

| actor | drawing | what |
|---|---|---|
| dog | `bowl_close_34FL_dusk` | chin on paws, eyes on the bowl |
| dog | `eyes_to_step` | the eyes slide toward the house step, head still (eased 12 f) |
| bowl | `bone_untouched` |  |

| frame | who | what |
|---|---|---|
| 5359 | dog | QUIET. 'RAI-ses' (S 5372 hedge): eyes eased 5359-5371; blink 5320; breath; no tail |

**Swap frames (B first on screen):** 5365 dog: bowl_close_34FL_dusk -> eyes_to_step (eased 5359-5371: blend .5 on 5365, at rest 5371)

**Reads:** dog bowl_close_34FL_dusk -> eyes_to_step (eased), dy, blink; bowl bone_untouched

## End card

Frames 5516-5698: the standard UNLEARN card; no beats.

## Changes from the Director's plan

- Every beat moved from the word start (+0/+1) to the stressed vowel (+1 for jokes, -1 for the rest; eased moves ARRIVE at S-1). s/f/th words moved 6-14 f ('same' +14, 'saved' +12, 'smile' +12, 'thought' +12, 'found' +9, 'farmer' +8, 'hurts' +8, 'call' +7, 'adaptation' +29 to the TA).
- 2: the freeze moves from 183 ('and') to 214, 10 f before the snap cut (lead: 8-12 f), with a 3 px stiffen; the loops stop on a zero at 194. The camera keeps its drift (lead rule) instead of stopping.
- 3: one 12 px / 8 f jolt on the snap cut (lead, if the guide allows: REFERENCE_MOTION_RULES 6 does, for impacts); the Director's 'no shake' gives way. 27 (the second bite) has none.
- 8: the 6 f half blink becomes a 3 f blink (lead). 10: the 12 f step-in from out of frame is dropped (an entrance in the first 15 f); he walks at the cut and stops on 'road'.
- 16 / 40: the spin is 4 f a drawing (16 f a turn) and the asleep stir 12 f a drawing; 'on twos' would flicker at 7.5 and 15 cycles a second.
- 15 is quiet (lead: the rescue 7-15): the ears are eased 10 f, not swapped.
- 24: the plain lift is 26 f (lead: slow and plain), 2490-2516, its middle on 'BONE'; the ears 2520-2534.
- 27: the bone lands in the straw at 2766 (a t^2 fall from the cut), not on 'saved'; the hand and the dog ease back on 'saved' (2813).
- 28: the hand leaves first (2912-2936), then the eyes go to the bone on 'dog' (2961): one thing at a time.
- 43: the palm lands on 'ex-PEC-ted' S + 1 = 4501 (Director 4493 on the word start + 16); the slide back 4530 and the flat look 4560 are the Director's; at rest 4561.
- 49: the hand's entrance and set-down are one 20 f ease (14 f would cross the frame too fast).
- Locked shots drift (lead: >= 0.5 px a frame everywhere): 3, 16-18, 24, 26, 27, 35-37, 40-43, 47.

## Stress table (beat words)

| word | text | word starts | S (stressed vowel) | how read |
|---|---|---|---|---|
| 5 | bone | 61 | 64 | BONE: b closure 61-63, o 64 |
| 13 | bit | 224 | 226 | BIT: b 224, burst 225, i 226 (the snap is the cut on 224) |
| 17 | warning, | 310 | 313 | WAR-ning: hedge: 'a warning' voiced through 303-323; w dip 307-309, ar put at 313 (energy onset 313.5) |
| 24 | hand. | 456 | 463 | HAND: s of 'his' 454-456, h 457-462, a 463 |
| 30 | hurts. | 591 | 599 | HURTS: h 591-598 (low voicing), ur 599 |
| 35 | same | 746 | 760 | SAME: s 747-759, ei 760 |
| 42 | lying | 940 | 945 | LY-ing: l 940-944, ai 945 |
| 51 | road. | 1041 | 1045 | ROAD: r 1041-1044, o 1045 |
| 63 | bread. | 1279 | 1284 | BREAD: m of 'him' to 1280, b closure 1281, burst 1282, r 1283, e 1284 (Editor vowel 1281) |
| 67 | life. | 1381 | 1385 | LIFE: s of 'his' to 1381, l 1383-1384, ai 1385 |
| 72 | every | 1523 | 1524 | EV-ery: e 1524 |
| 76 | farmer | 1613 | 1621 | FAR-mer: f 1612-1619, a 1621 (Editor 1613 is the f) |
| 86 | wagged | 1827 | 1833 | WAG-ged: hedge: 'dog wagged' voiced; g / w dip 1828-1832, a 1833 |
| 92 | all. | 1933 | 1933 | ALL: hedge: 'it all' voiced; t of 'it' 1929, aw 1931-1933 (energy onset 1933) |
| 95 | bad | 2054 | 2057 | BAD: b closure 2054-2055, burst 2056, a 2057 |
| 100 | out. | 2145 | 2148 | OUT: hedge: 'ran out' voiced through; ou put at 2148 (energy onset 2147.8) |
| 106 | anymore, | 2293 | 2307 | any-MORE: hedge: 'meat anymore' voiced flat 2290-2317, no m dip; 'more' put at 2307 (frame check) |
| 110 | found | 2388 | 2397 | FOUND: f 2388-2396, ou 2397 |
| 112 | one | 2475 | 2476 | ONE: w 2475, o 2476 |
| 113 | bone. | 2504 | 2507 | BONE: b closure 2502-2505, burst 2506, o 2507 (Editor vowel 2505) |
| 120 | smile, | 2625 | 2637 | SMILE: s 2626-2634, m 2635-2636, ai 2637 |
| 124 | bit | 2748 | 2750 | BIT: b 2748-2749, i 2750 (the cut is 2748) |
| 128 | saved | 2802 | 2814 | SAVED: s 2802-2812, ei 2814 |
| 134 | dog | 2959 | 2962 | DOG: d 2960-2961, o 2962 |
| 143 | bread. | 3114 | 3118 | BREAD: b 3115, r 3116-3117, e 3118 |
| 151 | meat. | 3275 | 3277 | MEAT: m 3275-3276, ee 3277 |
| 154 | thought | 3368 | 3380 | THOUGHT: th 3370-3379, ou 3380 |
| 158 | head. | 3420 | 3424 | HEAD: h 3420-3423, e 3424 (the word starts on the cut) |
| 163 | meat | 3532 | 3533 | MEAT: m 3532, ee 3533 |
| 166 | call | 3682 | 3689 | CALL: s of 'Psychologists' to 3681, k closure 3682-3683, aspiration 3684-3688, aw 3689 |
| 169 | adaptation. | 3750 | 3779 | a-dap-TA-tion: a 3750, d 3752-3754, a 3755, p 3761, t closure 3767-3772, burst + aspiration 3773-3778, ei 3779 |
| 173 | every | 3885 | 3886 | EV-ery: e 3886 |
| 180 | gift. | 3991 | 3995 | GIFT: g closure 3991-3994, i 3995 |
| 182 | effort, | 4067 | 4070 | EF-fort: UNCERTAIN (Editor flag): 'extra' voiced to 4065, glottal dip 4066-4069, e 4070 (Editor vowel 4068) |
| 184 | love, | 4121 | 4122 | LOVE: hedge: 'extra love' voiced flat from 4119; l 4120-4121, o put at 4122 |
| 189 | gifts | 4324 | 4327 | GIFTS: g closure 4324-4326, i 4327 |
| 193 | normal | 4430 | 4434 | NOR-mal: hedge: 'and normal' voiced; n 4430-4433, o 4434 |
| 195 | expected. | 4477 | 4500 | ex-PEC-ted: UNCERTAIN (Editor flag): 'becomes' to 4473, e 4474-4480, k 4481-4484, closure 4486-4488, s 4489-4495, p closure 4496-4499, e 4500 (the loudest nucleus 4501.5) |
| 199 | you | 4646 | 4649 | YOU: y 4647-4648, oo 4649 |
| 209 | 80% | 4822 | 4823 | EIGH-ty (80%): hedge: th of 'the' to 4821, ei 4823 (Editor moved the word by hand) |
| 218 | didn't. | 5027 | 5032 | DID-n't: d 5027-5031, i 5032 |
| 222 | more | 5152 | 5159 | MORE: hedge: 'and more' voiced; m 5152-5158, o 5159 (energy onset 5159) |
| 227 | value. | 5241 | 5247 | VAL-ue: v 5241-5246, a 5247 |
| 231 | raises | 5364 | 5372 | RAI-ses: hedge: 'only raises' voiced flat; r to 5371, ei 5372 (energy onset 5372) |

## Landing check (through build/timeline.py)

| shot | word | S | rule | planned | shown | window | gag | what |
|---|---|---|---|---|---|---|---|---|
| 1 | bone | 64 | beat | 63 | 63 | 61-65 |  | the raw bone lands on the straw between the dog's front paws (end of its arc) |
| 1 | bone | 64 | react | 66 | 66 | 64-67 |  | his ears twitch forward (3 f after the bone lands) |
| 2 |  | None | free | 214 | 214 | 213-215 |  | THE FREEZE: the dog stiffens and freezes 10 f before the snap cut on 'bit' (lead: 8-12 f) |
| 4 | warning, | 313 | gag | 314 | 314 | 313-316 | G1 | G1: the farmer's eyes go round, the smile stays (2 f swap, no overshoot) |
| 5 | hand. | 463 | gag | 464 | 464 | 463-466 | G1 | G1: he blows on the bitten hand, 2 puffs on twos (brows up a notch) |
| 6 | hurts. | 599 | beat | 598 | 598 | 596-600 |  | the dusk starts to drain to cold blue and the first rain streaks fade in (40 f, in_out, held at 1) |
| 7 | same | 760 | beat | 759 | 759 | 757-761 |  | his eye opens a crack, one catchlight (eased 12 f, arrives on the vowel) |
| 9 | lying | 945 | beat | 944 | 944 | 942-946 |  | the shiver starts: thin_wet_side_top_a / _b on twos (a 4 f cycle, small) |
| 10 | road. | 1045 | beat | 1044 | 1044 | 1042-1046 |  | he stops; his head turns to profile, worried (eased 12 f, arrives on the vowel) |
| 13 | bread. | 1284 | beat | 1283 | 1283 | 1281-1285 |  | the dog's first bite of bread (eased 12 f, arrives on the vowel) |
| 14 | life. | 1385 | beat | 1384 | 1384 | 1382-1386 |  | the knot is done: the farmer's hands leave, the dog's ears lift (both eased 14 f, same arrival) |
| 15 | every | 1524 | beat | 1523 | 1523 | 1521-1525 |  | the dog's ears shoot up (eased 10 f: quiet zone, no overshoot), the tail blur starts |
| 16 | farmer | 1621 | gag | 1622 | 1622 | 1621-1624 | G2 | G2: he licks the bowl and it skids 40 px across the boards with him (3 drawings on twos) |
| 18 | wagged | 1833 | gag | 1834 | 1834 | 1833-1836 | G3 | G3: ONE tail thump (3 drawings on twos, a dust puff), then dead still |
| 18 | wagged | 1833 | react | 1837 | 1837 | 1835-1838 |  | the farmer opens his eyes, looks at the tail (10 f), then back at the dog (10 f) |
| 19 | all. | 1933 | gag | 1934 | 1934 | 1933-1936 | G3 | G3: the NOSE-PUSH: the empty bowl slides 30 px toward the farmer's knee (3 drawings on twos) |
| 19 |  | None | free | 1946 | 1946 | 1945-1947 |  | his eyes lift to the farmer: more? (eased 6 f) |
| 19 |  | None | free | 1960 | 1960 | 1959-1961 | G3b | the farmer's smile falters for one drawing (8 f) |
| 19 |  | None | free | 1968 | 1968 | 1967-1969 |  | and the smile returns |
| 20 | bad | 2057 | gag | 2058 | 2058 | 2057-2060 | G4b | G4b: he looks from his bread up to the round tin on the shelf (eyes lead 3 f) |
| 21 | out. | 2148 | gag | 2149 | 2149 | 2148-2151 | G4b | G4b: ONE coin hits the table (t^2 fall from the tin) and rolls a wide circle (eased 30 f), settles flat |
| 21 |  | None | free | 2180 | 2180 | 2179-2181 | G4b | the one-eye peer into the tin (the Director's 'out' + 35, in the P3 pause) |
| 22 | anymore, | 2307 | beat | 2306 | 2306 | 2304-2308 |  | the farmer's empty hands open a little; the dog's head tilts (both eased 12 f, same arrival) |
| 23 | found | 2397 | beat | 2396 | 2396 | 2394-2398 |  | a small hopeful smile (eased 12 f, arrives on the vowel) |
| 24 | bone. | 2507 | free | 2503 | 2503 | 2502-2504 |  | R6: the basin lifts slowly and plainly (eased 26 f, from cut + 15); blend .5 (the bone shows) on 'BONE' |
| 24 |  | None | free | 2516 | 2516 | 2515-2517 |  | the lift arrives: basin up, the small hopeful smile, one raw bone in the bowl |
| 24 |  | None | free | 2534 | 2534 | 2533-2535 |  | the dog's ears flatten slowly (eased 14 f), eyes on the bone |
| 25 | smile, | 2637 | beat | 2636 | 2636 | 2634-2638 |  | the dog's ears go flat and his eye hardens (eased 12 f); the smile stays |
| 27 |  | None | free | 2766 | 2766 | 2765-2767 |  | the bone lands in the straw (t^2 fall from the cut, no bounce) |
| 27 | saved | 2814 | beat | 2813 | 2813 | 2811-2815 |  | the hand is pulled back to his chest; the dog backs into the shadow (both eased 14 f, same arrival) |
| 28 |  | None | free | 2936 | 2936 | 2935-2937 |  | the bandaged hand is out of frame top right |
| 28 | dog | 2962 | beat | 2961 | 2961 | 2959-2963 |  | the dog's eyes slide to the bone, not to the farmer (eased 12 f) |
| 30 | bread. | 3118 | beat | 3117 | 3117 | 3115-3119 |  | the drain to grey begins on 'BREAD' (40 f, in_out, held) |
| 31 | meat. | 3277 | beat | 3276 | 3276 | 3274-3278 |  | the drain to grey begins on 'MEAT' (40 f, in_out, held) |
| 32 | thought | 3380 | beat | 3379 | 3379 | 3377-3381 |  | his eyes slide up, head still (eased 12 f) |
| 33 |  | None | free | 3446 | 3446 | 3445-3447 |  | the first small thought dot grows off his crown (eased 10 f from cut + 16) |
| 34 | meat | 3533 | beat | 3532 | 3532 | 3530-3534 |  | the bubble blooms full: the steaming steak (eased 10 f, arrives on the vowel) |
| 35 | call | 3689 | beat | 3688 | 3688 | 3686-3690 |  | the bowl touches down on the cloth (eased 14 f; quiet: no settle bounce) |
| 35 |  | None | free | 3657 | 3657 | 3656-3658 |  | source tag 'Frederick & Loewenstein, 1999' slides in from the left (10 f, out_cubic) from the Director's 3647 |
| 36 | adaptation. | 3779 | beat | 3778 | 3778 | 3776-3780 |  | rack focus from the tiffin to the son's face (eased 14 f, arrives on the vowel) |
| 36 | adaptation. | 3779 | beat | 3778 | 3778 | 3776-3780 |  | the son looks up, curious (eased 12 f, same arrival as the rack) |
| 37 | every | 3886 | beat | 3885 | 3885 | 3883-3887 |  | the tiffin slides to him (eased 14 f) |
| 37 | every | 3886 | beat | 3885 | 3885 | 3883-3887 |  | he puts the phone face down and reaches (2 f, 1.04 -> 1) |
| 38 | gift. | 3995 | gag | 3996 | 3996 | 3995-3998 | G5b | G5b: both ball hands fly to his cheeks, eyes shut in bliss (6 f wind-up, 2 f swap, 1.06 settle) |
| 39 | effort, | 4070 | gag | 4071 | 4071 | 4070-4073 | G6 | G6: tier 2, carrot flowers set on; her knife squint |
| 39 | love, | 4122 | gag | 4123 | 4123 | 4122-4125 | G6 | G6: tier 3, the heart paratha set on with both hands; soft smile |
| 40 |  | None | free | 4225 | 4225 | 4224-4226 | G6 | G6: the 2 f head-jolt awake (the Director's 'time' + 37, after the time-jump reads) |
| 41 | gifts | 4327 | gag | 4328 | 4328 | 4327-4330 | G7b | G7b: he glances up, smiles and nods once (2 f swap, 1.04; the nod dy 4 px over 14 f) |
| 41 |  | None | free | 4291 | 4291 | 4290-4292 |  | source tag 'Lucas et al., 2003' slides in from the left (10 f, out_cubic) from the Director's 4281 |
| 42 | normal | 4434 | gag | 4435 | 4435 | 4434-4437 | G7b | G7b: her smile fades a notch (2 f, no overshoot) |
| 43 | expected. | 4500 | gag | 4501 | 4501 | 4500-4503 | G7b | G7b: she sets the full tiffin in his open palm (he is still scrolling) |
| 43 |  | None | free | 4530 | 4530 | 4529-4531 | G7b | he slides yesterday's empty tiffin back without looking (30 px, 3 drawings: the bowl push of 19) |
| 43 |  | None | free | 4560 | 4560 | 4559-4561 |  | she looks down at it: a flat small look; at rest by 4569 |
| 44 | you | 4649 | beat | 4648 | 4648 | 4646-4650 |  | she sets the empty tier on top of the stack (eased 14 f) |
| 44 |  | None | free | 4618 | 4618 | 4617-4619 |  | source tag 'Kahneman & Tversky, 1979' slides in from the left (10 f, out_cubic) from the Director's 4608 |
| 45 |  | None | free | 4720 | 4720 | 4719-4721 |  | the four tiers' steam lifts in one breath (the Director's frame, in the gap before 'and they'); the empty one stays bare |
| 46 | 80% | 4823 | free | 4822 | 4822 | 4821-4823 |  | the steam curl starts rising past his face (smooth, 60 f); his eyes stay on the phone |
| 47 |  | None | free | 4951 | 4951 | 4950-4952 |  | the eyes arrive up right (already moving at the cut, out_cubic) |
| 48 | didn't. | 5032 | beat | 5031 | 5031 | 5029-5033 |  | he tilts the empty tier toward him and looks in (eased 14 f) |
| 49 | more | 5159 | beat | 5158 | 5158 | 5156-5160 |  | the bandaged hand sets the basin on top of the stack (in from the top right, eased 20 f) |
| 50 | value. | 5247 | beat | 5246 | 5246 | 5244-5248 |  | his eyes go down to the bandaged hand (eased 12 f) |
| 51 | raises | 5372 | beat | 5371 | 5371 | 5369-5373 |  | his eyes slide from the bone toward the step (eased 12 f) |
