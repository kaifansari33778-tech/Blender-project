# two_frogs: beats (Choreographer, 2026-12-10)

Written by `work/choreo/make_beats_full.py` -> `beats_full.json` (read by `build/timeline.py`: default for `shotlist_full.json`, or `TWOFROGS_BEATS`). Shot list full-v1 (built on the Memer's meme_plan.md + the lead decisions of 2026-12-10); voice v1; 5087 frames; end card from 4905 (no beats: the standard card). Frames are global, 60 fps. Self-check: `work/choreo/selfcheck_full.json`.

## How to read st['actors'][id] (all three Artists)

- **Drawings.** `drawing` = the drawing to show; `drawing_b` + `blend` = an eased in-between: draw `lerp(params(drawing), params(drawing_b), blend)` (eyes, lids, pupils, brows, mouth corners, head yaw/pitch, a leg out, the sac). `blend` runs about -0.08 (wind-up, away from B) to 1.06 (settle, past B): extrapolate, do not clamp. `drawing == drawing_b` or `blend == 0`: draw `drawing` as it is. Ids are per shot and actor (the same id in two shots = the same pose redrawn for that camera).
- **Big changes** (hops, landings, launch, splat, skid, flip, falls, the climb, the rise out) are a 1-frame change of `drawing` (no blend). Each swap may come with a wind-up and a settle on `dy` (px, position only: no size keys anywhere).
- **dx, dy** = screen px added to the actor's placed position (whole rigid drawing). Arcs (1, 5, 8, 18, 31) are keyed every frame.
- **Eyes lead the head**: in a glance (`kind` eyes, or the look-ups in 2, 12, 17), draw the pupils at `min(1, 1.4 x blend)` and the head at `blend`.
- **Channels**: `sac` (crowd vocal sac: 0 rest, 1 shout, 2 balloon, C4 2.6-2.7 = bigger than his body, -0.5 = C1's empty bag; a row actor may carry `cK.sac` for one frog); `jaw` 0..1 (shouting mouth opening, crowd rows, looped); `mouth` 'talk' / 'open' / 'o' / None (None = the drawing's own mouth; speakers only); `lids` 0 open .. 1 shut (slow blinks); `blink` True = shut (3 f, `eyes` = 'closed'); `head.yaw` -1..1 (+-10 deg head turn: shakes in 10, 36, 44); `cK.up` 0..1.06 (shot 4: head K raised over the rim); `cK.dy` px (shot 30: C4 dropping); `lean` 0..1 (33, 42: hidden -> leaning in); `depth` 0..1 (3: fall into the pit, draw scale 1.0 -> 0.6 toward the ring centre); `near` 0..1 (19: toward the lens, scale 1.0 -> 1.25); `arc` 0..1 (28: progress along the silhouette's arc, bottom edge -> across the sun disc -> the rim); `toe` 0..1 (the foot-flag's one small circle of the toes, while the leg is out); `rot_add` deg (20 flip, leaves); `bag.rot` deg (30 C1's bag swing); `glint` (25), `shine` (38), `bubble` (15: rises, pops at 1), `mudpop` (16), `splash` (14), `drop` (29) all 0..1.
- **Light** (`st['light']`): `shaft` (37), `bloom` (41), `sunline` (46), 0..1. **bg** loops: `ferns.sway` (1), `drip.fall` (20, saw), `grass.sway` (29).
- **Camera** through `scenelib.camera(c, st)`: soft drift on every shot (keys outside the shot, so it moves on the cut); `pan_x` tracking in 1 (ground x = -pan_x, foreground ferns -1.6 pan_x); `pan_y` crane in 6 (0 -> -2600 over the tall wall drawing); locked in 21; one 1-frame 10 px bump in 18 (`st['shake']`).
- **Breath** is a dy loop (1.5-3 px, 80-130 f) already added into `dy`; blinks are 3 frames shut, never on shocked or shut faces.

## Artist A: shots 4-11, 22-24, 39-41  (53 drawings; 2 one-frame swaps + 17 eased in-betweens)

### Shot 4  f322-411  "The other frogs ran to the edge"

| actor | drawing id | what |
|---|---|---|
| frog2 | `sit_lookup_34L` | sitting on the mud, chin lifted, 3/4 front-left from below |
| frog1 | `flat_dazed` | flat on his belly, dazed |
| crowd | `rim_pop_seq` | the rim ring with C1, C3, C4, C5 heads (and C2 on C1's head), each raised over the rim by its `cK.up` (0 = hidden below the rim, 1 = up, 1.06 = settle) |

- f322 all: OPEN on the empty gold ring; frog 2 looking up, frog 1 dazed, both breathing; soft pull 1.03 -> 1.00
- f356 crowd: 'RAN' (S 363): heads rise over the rim like comments loading: C1 364, C3 370, C4 376, C5 382 (8 f out_cubic each, 6 % settle over 6 f; position only, no size pop); C2 on C1's head on 'EDGE' 400 (6 f)
- f358 frog2: blink (3 f shut)
- f377 frog1: blink (3 f shut)

### Shot 5  f412-484  "and looked down."

| actor | drawing id | what |
|---|---|---|
| crowd | `row_lean_over` | the row leaning over the lip from below, pupils centred (C3, C5, C1+C2, C4, an empty spot right) |
| crowd | `pupils_down` | same, every pupil at the bottom of every eye |
| c6 | `hop_in` (NEW) | C6 the froglet airborne, legs trailing, from the right edge (rigid) |
| c6 | `gasping` (NEW) | C6 landed at the right end of the row, gasping, mouth open |

- f412 all: OPEN on the row looking over, pupils centred; breath 2 px; soft push 1.00 -> 1.03
- f439 crowd: 'DOWN' (S 444): every pupil slides to the bottom 439-445 (one blend, all together)
- f447 c6: C6 hops in from the right edge 447-455 (dx 300 -> 0 on an arc), lands 455 (dip 6 px), pants (sac 0-0.6 every 12 f) to the cut

### Shot 6  f485-628  "It was deep, way too deep,"

| actor | drawing id | what |
|---|---|---|
| frog2 | `sit_lookup_34L` | at the bottom, sitting, looking up |
| frog1 | `sit_lookup_34R` | at the bottom, sitting, looking up |
| frog1 | `sit_lookup_gulp` (NEW) | same, eyes wider, throat tucked (a gulp) |
| worm | `out` | the worm half out of its hole in the wall |
| worm | `in` (NEW) | the worm pulled back into the hole (only the tip shows) |
| crowd | `row_lean_over` | the rim row at the top of the tall wall drawing, staring down |
| crowd | `eyes_wide` | same, every eye wider (C4's widest) |

- f485 frogs: OPEN at the bottom, both looking up, breathing; 'DEEP' (S 514): frog 1 gulps 505-513
- f542 frog2: blink (3 f shut)
- f554 camera: 'WAY' (S 556): crane pan_y 0 -> -2600 px 554-594 (in_out, 40 f) up the tall wall drawing; the worm pulls into its hole 568-574 as it passes
- f574 frog1: blink (3 f shut)
- f595 crowd: 'DEEP' (S 600): on the faces, every eye goes wider 595-601; soft push 1.00 -> 1.02 under it all

### Shot 7  f629-712  "and they started shouting,"

| actor | drawing id | what |
|---|---|---|
| crowd | `row_far_rest` | the whole row on the far ledge, sun behind, mouths shut, sacs at rest |
| crowd | `shout_round1` | same, every mouth open (shout), brows down |
| c6 | `row_far_rest` | C6 at the right end of the row (rest) |
| c6 | `shout_round1` (NEW) | C6 shouting with them |

- f629 all: OPEN on the quiet row across the pit, breathing; soft pull 1.03 -> 1.00
- f669 all: 'SHOUT-ing' (S 672): mouths open + sacs 0 -> 1.08 669-673 (out_cubic), settle to 1 by 679; then the shout loop (jaw 0.25-1 every 12 f, sac +-0.08) to the cut
- f685 c6: blink (3 f shut)

### Shot 8  f713-854  "you'll never get out. Stop trying."

| actor | drawing id | what |
|---|---|---|
| c1 | `chin_on_rim_34L` | C1 bullfrog close, chin on the rim, lids half |
| c1 | `speak_sac_swell` | same, lids lower (smug), sac swelling (size = `sac`) |
| c2 | `on_c1_34` | C2 sitting on C1's head |
| c2 | `nod` | C2 head down (the 'like' nod) |
| c6 | `hop_in` (NEW) | C6 airborne from the right, mouth already open (rigid) |
| c6 | `land_eyes_shut` | C6 landed on the rim behind, eyes shut, mouth open (shouting) |
| c6 | `look_down_open` (NEW) | C6 same, eyes open, looking down into the pit |

- f713 c1/c2: OPEN close on C1, chin on the rim, C2 on his head; C1's mouth from the voice ('you'll never get out'), C2 mouths it 4 f late; soft push 1.00 -> 1.04
- f725 c1: sac 0 -> 1.4 725-770 (in_out, the slow bubble); 'GET' (S 755): lids lower to smug 744-756
- f753 c2: 'OUT' (S 760): two hard nods 753-785, down on 761 and 777
- f801 c2: blink (3 f shut)
- f804 c6: 'STOP' (S 811): C6 hops in 804-812, lands eyes shut, mouth open (dip 6 px); 'TRY-ing' (S 834): eyes open and look down 829-835; hold 20 f

### Shot 9  f855-975  "You're wasting your strength."

| actor | drawing id | what |
|---|---|---|
| c3 | `look_down_34R` | C3 glass frog close, looking down into the pit |
| c3 | `tilt_pity` | head tilted 20 deg, pity brows pinched (`lids` closes the eyes for the slow blink) |
| crowd_bg | `soft_row` | C5 and C1 soft behind |
| crowd_bg | `nod` (NEW) | C5 and C1 heads down (nod) |

- f855 c3: OPEN close on C3 looking down, mouth from the voice ('You're wasting your strength'); soft pull 1.04 -> 1.00
- f870 c3: 'WAST-ing' (S 887): wind-up (head back a touch) 870-876, tilt 876-888, settle 5 % 8 f
- f925 c3/bg: 'STRENGTH' (S 930): slow blink 925-939; behind, C5 and C1 nod twice 939-971 (the likes; 3 nods do not fit before the cut)

### Shot 10  f976-1050  "It's over. Just"

| actor | drawing id | what |
|---|---|---|
| c5 | `bowed_eyes_shut` | C5 old toad from above, eyes shut, head bowed |
| c5 | `shake_exhale` | same, cheeks emptied by the long exhale (head turn = `head.yaw` -1..1, +-10 deg) |

- f976 c5: OPEN high on C5, eyes shut; mouth from the voice ('It's over. Just'); soft push 1.00 -> 1.04
- f995 c5: 'O-ver' (S 996): head.yaw 0 -> -1 -> 1 -> 0 995-1029 (12, 12, 10 f in_out); sac 0.5 -> 0 995-1015; the face empties (blend) 995-1007

### Shot 11  f1051-1139  "give up."

| actor | drawing id | what |
|---|---|---|
| c4 | `shout_34` | C4 tiny dart frog centred on the rim, shouting, sac at shout size |
| c4 | `balloon_round1` | same, rocked back on his heels, sac ballooned to the size of his head (`sac` 2) |
| crowd | `row_shout_low` | the others on the rim either side, shouting |
| crowd | `nod_once` | the others, heads down (one nod) |

- f1051 all: OPEN on the cut ('give'): C4 shouting (mouth from the voice), the row shouting (jaw loop); soft push 1.00 -> 1.03 (the SAME move in 39 and 41)
- f1066 c4: 'UP' (S 1068): sac 1 -> 2.1 1066-1070 out_cubic, settles to 2 by 1076; rocks back (blend 4 f, 6 % settle) - the first frame of the move is 1066, 15 f after the cut
- f1073 crowd: the others nod once 1073-1089 (down on 1081); their shout loop stops on a zero at 1073; C4 shouts on (jaw 0.5-1, 10 f) to the cut. KEEP THE LAST FRAME'S POSES for 39 and 41

### Shot 22  f2155-2255  "The crowd got louder."

| actor | drawing id | what |
|---|---|---|
| crowd | `row_shout_low_red` | the whole rim from low, the sun lower and redder, shouting |
| crowd | `balloon_round2` | same, every sac ballooned (C1's like a beach ball); bodies lean back a touch |
| c4 | `shout_34` | C4 shouting on the rim |
| c4 | `lifted` | C4's sac bigger than his whole body, lifting him off the rim, feet down (paddle A) |
| c4 | `lifted_b` (NEW) | same, feet paddling (paddle B) |

- f2155 all: OPEN on the whole rim shouting (jaw loop, sac +-0.08); soft push 1.00 -> 1.03
- f2199 all: 'LOUD-er' (S 2208): loops stop on a zero at 2201; inhale (sac 1 -> 0.85, blend -0.06) 2199-2205; balloon 2205-2209 (sac 2.15 / C4 2.7, out_cubic), settle by 2215; C4 paddles (lifted / lifted_b, 4 f each) and rises 60 px 2211-2231; the shout resumes on the balloons

### Shot 23  f2256-2374  "Stop! Are you stupid?"

| actor | drawing id | what |
|---|---|---|
| c2 | `shout_on_c1` | C2 on C1's head, shouting down into the pit |
| c2 | `look_down_c1` | same, eyes and head turned down to C1 (waiting for the nod) |
| c2 | `sac_deflate_slow` | same, face falling (no like) |
| c1 | `still_lids_half` | C1 under him, lids half, dead still |

- f2256 all: OPEN close: C2 shouting (mouth from the voice), C1 under him DEAD STILL the whole shot (no breath, no blink); soft pull 1.04 -> 1.00
- f2271 c2: 'STOP!' (S 2274): sac pumps 0.6 -> 1.2 2271-2275, pulses to 2331
- f2331 c2: 'STU-pid' (S 2340): eyes and head turn down to C1 2331-2341; nothing; sac deflates 1.2 -> 0.1 2350-2370 (in_out, 20 f) as the face falls 2350-2364

### Shot 24  f2375-2463  "It's impossible!"

| actor | drawing id | what |
|---|---|---|
| crowd | `ring_balloon` | the whole rim from high over the pit, a ring of ballooned sacs, shouting |
| crowd | `lean_in` | the whole rim leaning in, sacs pressing out over the lip |
| frog2 | `crouch_small_34` | frog 2 small and calm at the bottom |
| frog2 | `look_up_calm` | same, looking up at them, calm |

- f2375 all: OPEN high over the pit: the ring of balloons shouting, frog 2 small and breathing; soft push 1.00 -> 1.04 toward him
- f2395 crowd: 'im-POSS-ible' (S 2402): the rim leans in 2395-2403 (blend, settle 3 %); frog 2 looks up 2423-2433; hold 31 f
- f2410 frog2: blink (3 f shut)

### Shot 39  f3844-3925  "Every give up,"

| actor | drawing id | what |
|---|---|---|
| c4 | `balloon_round1` | 11's last frame, re-lit cold: C4 ballooned, shouting |
| crowd | `row_shout_low` | 11's row, re-lit cold, shouting |

- f3844 all: NO BEAT: 11's frame, cold, complete at the cut; the same shout loops as 11 (row jaw 12 f, C4 jaw 10 f, sacs pulse); the same soft push 1.00 -> 1.03 about (540, 660)
- f3876 c4: blink (3 f shut)

### Shot 40  f3926-3984  "he heard as"

| actor | drawing id | what |
|---|---|---|
| frog2 | `watch_up_34R` | low close in the cold light, watching their mouths |

- f3926 frog2: QUIET. NO BEAT: complete at the cut; one blink 3952; breath; soft pull 1.02 -> 1.00

### Shot 41  f3985-4098  "keep going."

| actor | drawing id | what |
|---|---|---|
| c4 | `balloon_round1_cheer` | 11's frame re-lit stadium gold: C4 brows and mouth corners UP (cheering) |
| crowd | `row_cheer_low` | 11's row re-lit gold, brows and mouth corners up (no waving legs: lead decision 2) |

- f3985 all: The cut on 'KEEP' is the flip (same poses as 39, brows/mouths up, gold); the same loops and the same soft push as 11 and 39
- f4000 light: 'GO-ing' (S 4011): light `bloom` 0 -> 1 4000-4012 (in_out); hold into the 1.15 s pause
- f4030 c4: blink (3 f shut)

## Artist B: shots 12-21, 25-29  (54 drawings; 11 one-frame swaps + 25 eased in-betweens)

### Shot 12  f1140-1246  "The first frog looked up at them"

| actor | drawing id | what |
|---|---|---|
| frog1 | `crouch_34R` | frog 1 in the mud, low 3/4 right |
| frog1 | `look_up` | same, eyes and head lifted to the rim (eyes lead: draw eyes at min(1, 1.4 x blend)) |
| crowd | `row_far_small` | the crowd small and back-lit at the rim, shouting |

- f1140 all: OPEN on frog 1 in the mud, breathing; the crowd small above, shouting (jaw loop); soft push 1.00 -> 1.04
- f1177 frog1: 'LOOKED' (S 1188): look up 1177-1187, settle 4 %; hold 60 f
- f1206 frog1: blink (3 f shut)

### Shot 13  f1247-1363  "and believed every word."

| actor | drawing id | what |
|---|---|---|
| frog1 | `face_up_34` | frog 1 small in the mud from the far rim, face up |
| frog1 | `nod_agree` | same, head down (nodding along, earnest) |
| frog2 | `sit_34L` | frog 2 beside him, looking up at the crowd |
| frog2 | `look_at_f1` | frog 2's head and eyes turned to frog 1 |
| crowd | `row_far_nod` | the row at the top of frame, heads up |
| crowd | `row_far_nod_down` (NEW) | the row, heads down (nod) |

- f1247 crowd: OPEN with the row nodding from the cut (blend 0..1, 16 f a nod, down on 1251, 1267, 1283, 1299 ...); soft pull 1.03 -> 1.00
- f1291 frog1: 'EV-ery' (S 1298): frog 1 starts nodding 1291: his first down lands on 1299, the same frame as the crowd's; on to the cut
- f1293 frog2: blink (3 f shut)
- f1317 frog2: frog 2 turns his head to frog 1 1317-1329 (30 f after the nod lands); hold 35 f

### Shot 14  f1364-1432  "He stopped jumping."

| actor | drawing id | what |
|---|---|---|
| frog1 | `jump_top_profileL` | frog 1 at the top of a weak jump along the wall, profile left (rigid, rising by dy) |
| frog1 | `abort_fold` | same height, legs folded up under him (he quits mid-air); falls by dy |

- f1364 frog1: OPEN rising the last 40 px to the apex (out_cubic to 1391); 'JUMP-ing' (S 1394): fold swap 1395; 2 f hang; drop 1397-1409 (dy 0 -> 1100, t-squared, out the bottom); mud splash 1409-1425; soft push 1.00 -> 1.03

### Shot 15  f1433-1519  "He sat down in the mud"

| actor | drawing id | what |
|---|---|---|
| frog1 | `sink_belly` | frog 1 sunk in the mud to the belly, 3/4 at mud level |
| frog1 | `sink_chin` | sunk to the chin, eyes half shut, content (the hot bath) |

- f1433 frog1: OPEN sunk to the belly, breathing; soft pull 1.04 -> 1.00
- f1469 frog1: 'MUD' (S 1490): inhale (blend -0.06) 1469-1477, sinks to the chin 1477-1491, settle 3 %; the sigh bubble rises 1493-1513 and pops (bubble >= 1)

### Shot 16  f1520-1643  "and he closed his eyes."

| actor | drawing id | what |
|---|---|---|
| frog1 | `head_topdown_open` | top-down macro: his head in the mud, two eye bumps up, eyes open |
| frog1 | `eyes_retract` | the eye bumps sunk flush with the mud, lids closed |
| leaf | `tumble_a` (NEW) | the oak leaf (cast_C) tumbling, face up |
| leaf | `tumble_b` (NEW) | the leaf tumbling, edge on |
| leaf | `land_on_f1` | the leaf lying on his head like a blanket |

- f1520 all: OPEN top-down on the two eye bumps; soft push 1.00 -> 1.04
- f1535 frog1: 'CLOSED' (S 1541): eyes sink 1535-1542 (blend)
- f1544 leaf: the leaf drifts in from the top edge 1544-1574 (out_cubic, 2 tumble drawings 6 f each, rocking), lands 1574 on 'EYES' (S 1570); dip 4 px; a mud bubble pops 1596-1606; still into the pause

### Shot 17  f1644-1768  "But the second frog kept going."

| actor | drawing id | what |
|---|---|---|
| frog2 | `crouch_34R` | frog 2 low 3/4 right in a shaft of sun |
| frog2 | `look_up_smile` | same, looking up at the rim, smiling |
| frog2 | `footflag` | one hind leg straight out sideways, orange toes spread (the foot-flag key; `toe` 0-1 = the one small circle of the foot) |
| crowd | `row_far_small` | the crowd small and back-lit above, shouting (jaw) |

- f1644 all: OPEN on frog 2 crouched in the sun shaft, breathing; the crowd small above shouting; soft push 1.00 -> 1.04
- f1659 frog2: 'SEC-ond' (S 1666): looks up and smiles 1659-1667
- f1694 frog2: blink (3 f shut)
- f1723 frog2: 'GO-ing' (S 1727): THE WAVE (16 f): leg out 1723-1728, toe circle 1728-1734, back 1734-1739; above, every mouth stalls half open 1728-1736 (8 f, so it reads; the 1 f stall of the brief would not show)

### Shot 18  f1769-1871  "He jumped, hit the wall,"

| actor | drawing id | what |
|---|---|---|
| frog2 | `crouch_profileL` (NEW) | crouched at the wall foot, profile left (placed at dx 380, dy 180 from the splat spot) |
| frog2 | `leap_profileL` | the leap: stretched long, legs trailing, profile left (rigid, moved on the arc) |
| frog2 | `splat_starfish` | face-first flat starfish on the wall |
| frog2 | `splat_peel` (NEW) | same, the belly and legs starting to peel off the wall |

- f1769 frog2: OPEN crouched at the foot of the wall (dx 380, dy 180 from the splat spot), breathing; soft pull 1.03 -> 1.00
- f1780 frog2: 'JUMPED' (S 1787): wind-up dy +8 1782-1785 (starts 13 f after the cut: the word is 18 f in); launch swap 1786; the rigid leap drawing flies a high arc to the wall 1787-1826 (per-frame dx/dy, uniform t = gravity)
- f1827 frog2: 'HIT' (S 1826): splat swap 1827 + a 1-frame 10 px bump of the camera; dead still 8 f+; peel 1837-1847; slides down 36 px 1840-cut (in_cubic)

### Shot 19  f1872-1947  "fell back down."

| actor | drawing id | what |
|---|---|---|
| frog2 | `fall_back_belly` | falling back off the wall toward us, belly to the lens, legs up (rigid; dy down + `near` 0-1 = 1.0 -> 1.25 toward the lens) |
| c1 | `peer_over_small` | C1 small at the rim, peering over |
| c1 | `nod_told_you` | C1 head down (the slow 'told you' nod) |

- f1872 frog2: OPEN on the cut ('fell', S 1883): the rigid fall drawing drops toward the lens and out the bottom 1872-1904 (dy 0 -> 900, near 0 -> 1, t-squared); the wet print stays on the wall; soft push 1.00 -> 1.03
- f1899 c1: 'DOWN' (S 1912): C1's slow nod 1899-1913 down, 1913-1927 up; hold 21 f

### Shot 20  f1948-2099  "He jumped again, slipped, landed on his"

| actor | drawing id | what |
|---|---|---|
| frog2 | `crouch_puddle_34` | crouched in the drip puddle under the wet print, side medium |
| frog2 | `launch_side` | coiled deep to jump: haunches up, eyes on the top of the wall, toes in the drip |
| frog2 | `skid_tip` | the launch foot skidding out in the drip, body tipping backward into the air (rigid) |
| frog2 | `flip_midair` | mid-flip, belly up, legs flailing (rigid; turned by rot_add) |

- f1948 frog2: OPEN crouched in the puddle, breathing; the print drips (saw 40 f); soft pull 1.03 -> 1.00
- f1966 frog2: 'a-GAIN' (S 1979): coils 1966-1978 (blend, settle 3 %); held ready
- f2027 frog2: 'SLIPPED' (S 2026): skid swap 2027; the rigid drawing pops up and back 2027-2058 (dy -260, dx +110, out_cubic)
- f2059 frog2: 'LAND-ed' (S 2058): flip swap 2059; turns -200 deg and drops out the bottom 2059-2083 (t-squared); 17 f of empty wall and drip before the cut

### Shot 21  f2100-2154  "back."

| actor | drawing id | what |
|---|---|---|
| frog2 | `bellyup_topdown` | top-down: belly-up in the mud, all four legs in the air |
| frog2 | `bellyup_footflag` | same, one hind leg out sideways, toes spread (`toe` = the circle) |

- f2100 frog2: OPEN belly-up (the cut on 'BACK', S 2102, is the landing); LOCKED camera, nothing moves (deadpan) except the wave: leg out 2116-2121, circle 2121-2127, back 2127-2132; hold 23 f

### Shot 25  f2464-2535  "He didn't stop."

| actor | drawing id | what |
|---|---|---|
| frog2 | `lockin_crouch_34L` | extreme close, low: tight low crouch, back legs coiled, chin down |
| frog2 | `lockin_slits` | same, pupils narrowed to slits, brows flat (`glint` 0-1 = one eye glint) |

- f2464 frog2: OPEN on the lock-in crouch, breath 1.5 px; soft push 1.00 -> 1.02
- f2480 frog2: 'DID-n't' (S 2480): coils 5 px lower 2480-2494; 'STOP' (S 2502): slits 2497-2503, glint 2505-2511; still 25 f

### Shot 26  f2536-2671  "He jumped harder, higher, again"

| actor | drawing id | what |
|---|---|---|
| frog2 | `coil_below` | at the bottom edge, coiled, face up (worm's-eye up the wall) |
| frog2 | `jump_h1` | in flight a third of the way up the wall, stretched |
| frog2 | `jump_h2` | in flight half way up, stretched further |
| frog2 | `jump_h3` | in flight two-thirds up; the crowd's faces at the top edge |

- f2536 frog2: OPEN coiled at the bottom edge; soft push 1.00 -> 1.03
- f2569 frog2: three swaps up the wall: 2569 ('HARD-er' S 2568), 2614 ('HIGH-er' S 2613), 2650 ('a-gain' 2649); each lands 30 px low and rises into place over 10 f (out_cubic), then drifts 12 px higher (the hang) until the next

### Shot 27  f2672-2750  "and again"

| actor | drawing id | what |
|---|---|---|
| crowd | `row_balloon_tele` | the row on a long lens, sacs ballooned, heads level |
| crowd | `heads_up` (NEW) | every head tilted up (following his rise) |
| crowd | `heads_down` (NEW) | every head tilted down (following his fall) |

- f2672 crowd: OPEN on the row (long lens), heads level, sacs ballooned and silent; soft pull 1.03 -> 1.00
- f2687 crowd: heads up 2687-2696, down 2696-2705, up 2705-2714 ('a-GAIN' S 2713), down 2714-2724; the part `c2` follows the same chain 4 f late; hold 23 f

### Shot 28  f2751-2856  "until one last jump"

| actor | drawing id | what |
|---|---|---|
| frog2 | `head_up_lit_34L` | at the bottom edge, head up into the sun, rim-lit |
| frog2 | `silhouette_stretch` | his stretched silhouette, rigid; placed on the arc by `arc` 0-1 (from the bottom edge, across the sun disc, to the rim) |
| crowd | `rim_silhouettes` | the crowd as silhouettes on the rim line |
| crowd | `heads_back` | the silhouettes, every head tilted back |

- f2751 all: OPEN low into the sun: frog 2 at the bottom edge, head up; the silhouettes shouting; soft push 1.00 -> 1.05 into the sun
- f2787 all: FREEZE before the main turn: the crowd's loops end on a zero at 2787; frog 2's breath ends 2797; 'LAST' (S 2790) .. the wind-up coils him 14 px 2798-2816
- f2817 frog2: 'JUMP' (S 2816): swap to the silhouette 2817; arc 0 -> 1 2817-2857 (keyed every frame: off the edge with a push, slow across the disc, easing onto the rim on the cut); heads tilt back 2828-2836, 2 f after he crosses the middle of the disc

### Shot 29  f2857-2969  "and he was out."

| actor | drawing id | what |
|---|---|---|
| frog2 | `drop_in` (NEW) | falling in from above the frame, legs reaching down (rigid) |
| frog2 | `land_still_aura` | landed on the rim between C1 and C4, chin up, lids half: dead still (the aura); `drop` 0-1 = the drop sliding off his toe |
| c1 | `heads_back_openmouth` | C1 head back, mouth hanging open (watching the sky) |
| c1 | `stare_down` (NEW) | C1 mouth open, eyes dropped to frog 2 beside him |
| c4 | `heads_back_openmouth` | C4 the same |
| c4 | `stare_down` (NEW) | C4 eyes dropped to frog 2 |

- f2857 all: OPEN on the rim: C1 and C4 heads back, mouths open (no blinks: shocked); the grass sways; soft pull 1.03 -> 1.00
- f2883 frog2: 'OUT' (S 2894): drops in from above 2883-2895 (t-squared), lands 2895 (dip 10 px, back over 9 f); then nothing but a 1.5 px breath from 2915; the drop slides off his toe 2921-2941
- f2898 c1/c4: their eyes drop to him 2898-2906 (together)

## Artist C: shots 1-3, 30-38, 42-47  (57 drawings; 11 one-frame swaps + 20 eased in-betweens)

### Shot 1  f0-154  "Two frogs were hopping through the forest"

| actor | drawing id | what |
|---|---|---|
| frog2 | `hop_34R` | mid-hop, legs extended behind, 3/4 right, low side tracking (rigid; moved by dy) |
| frog2 | `land_34R` | landed crouch, legs folded, toes spread on the moss |
| frog1 | `hop_34R` | same hop drawing for frog 1 (in phase) |
| frog1 | `land_34R` | frog 1 landed crouch |

- f0 both: OPEN mid-hop, falling from the apex (dy -90 -> 0 t-squared); land together on 'FROGS' 23 (6 px dip, 6 f), launch 39, a 140-150 px hop, land on 'HOP-ping' 62 (G1)
- f0 camera: tracks the hops: pan_x moves only while they are in the air (0 -> 120 -> 300 -> 620 px through the cut); grounded = camera stops. Ground x = -pan_x, fern foreground x = -1.6 pan_x; soft push 1.00 -> 1.05
- f78 frog2: blink (3 f shut)
- f96 frog1: blink (3 f shut)
- f104 both: 'FOR-est' (S 111): wind-up 7 px down 104-109, launch swap on 110, rising out_cubic to -160/-175 px through the cut (they are airborne at the lip)

### Shot 2  f155-251  "and fell into a deep"

| actor | drawing id | what |
|---|---|---|
| frog2 | `hang_profileR` | hanging in mid-air over the black, legs still extended, profile right |
| frog2 | `hang_lookdown` | same hang, eyes and head tipped down at the drop |
| frog2 | `hang_shrug` | same hang, looking at frog 1: small shrug-smile |
| frog1 | `hang_34R` | frog 1 hanging behind and higher, 3/4 right |
| frog1 | `hang_lookdown` | frog 1 same hang, eyes and head down |
| frog1 | `hang_wide` | frog 1 same hang, looking at frog 2, eyes wide |
| leaf | `hang` | the oak leaf (cast_C), turning slowly as it sinks |

- f155 all: OPEN on the hang: dead still (cartoon hang-time), no breath; only the leaf sinks and rocks; soft pull 1.04 -> 1.00
- f177 both: 'IN-to' (S 188): both look down 177-187 (eyes lead: draw the eyes at min(1, 1.4 x blend))
- f224 both: 'DEEP' (S 231): look at each other 224-232, settle 4 % 8 f; hold 20 f to the cut

### Shot 3  f252-321  "pit."

| actor | drawing id | what |
|---|---|---|
| frog2 | `fall_topdown` | seen from above, falling away into the dark ring, looking up at us (rigid; `depth` 0-1 shrinks it 1.0 -> 0.6 toward the ring centre) |
| frog1 | `fall_topdown` | frog 1 the same, a little behind (depth lags 6 f) |
| leaf | `spiral` | the leaf spiralling down after them |

- f252 all: NO BEAT: the cut on 'pit' is the drop. depth 0 -> 1 t-squared over the shot (Artist: scale 1.0 -> 0.6 toward the ring centre, rigid drawings); frog 1 starts 6 f later; the leaf spins (saw, 60 f a turn) and sinks slower; push 1.00 -> 1.06

### Shot 30  f2970-3082  "The frogs went silent."

| actor | drawing id | what |
|---|---|---|
| c1 | `profileR_balloon` | C1 in profile, sac ballooned |
| c1 | `empty_bag` | C1 face fallen, sac hanging like an empty bag (`sac` -0.5; `bag.rot` swings it) |
| crowd | `row_profile_balloon` | the row in profile, every sac ballooned (C4 lifted 60 px) |
| crowd | `deflate` | the row, sacs empty, mouths still open (C2's too) |

- f2970 all: OPEN on the row in profile, balloons still up and silent (sac breathing +-0.04 on 40 f); soft push 1.00 -> 1.03
- f3027 all: 'SI-lent' (S 3032): every sac 2 -> 0 (C1 -> -0.5) 3027-3033 in_cubic; C4 falls 60 px 3035-3041; C1's bag swings (9 deg, 22 f, dying) from 3033; hold 50 f

### Shot 31  f3083-3181  "Nobody could believe it."

| actor | drawing id | what |
|---|---|---|
| frog2 | `crouch_34L_rim` | frog 2 near on the rim, low 3/4 left, nose to nose with C1 |
| frog2 | `footflag_34L` | the foot-flag at C1, point-blank, smiling (`toe` = the circle) |
| c1 | `frozen_empty_sac` | C1 behind, frozen, empty sac |
| c6 | `hop_in` (NEW) | C6 airborne from the left edge (rigid) |
| c6 | `double_take` | C6 landed behind them, looking into the empty pit |
| c6 | `double_take_f2` (NEW) | C6 same, eyes on frog 2 |

- f3083 all: OPEN near on frog 2, C1 frozen behind (dead still, no blink); soft pull 1.03 -> 1.00
- f3099 c6: C6 hops in late from the left 3099-3107, lands looking into the pit (dip 5 px)
- f3122 frog2: blink (3 f shut)
- f3134 frog2: 'be-LIEVE' (S 3139): THE WAVE: leg out 3134-3140, circle 3140-3145, back 3145-3150
- f3147 c6: 'IT' (S 3150): C6's eyes to frog 2 3147-3153, back to the pit 3158-3164; hold 18 f

### Shot 32  f3182-3271  "How did you do that?"

| actor | drawing id | what |
|---|---|---|
| c1 | `open_eyes_34R` | C1 close, slightly high, eyes open now, asking straight |
| c1 | `lean_curious` | same, leaning in, brows up (curious, not angry) |

- f3182 c1: QUIET. OPEN close on C1, mouth from the voice ('How did you do that?'); soft push 1.00 -> 1.03
- f3223 c1: 'THAT' (S 3236): leans in 3223-3235
- f3247 c1: blink (3 f shut)

### Shot 33  f3272-3357  "Didn't you hear us?"

| actor | drawing id | what |
|---|---|---|
| frog2 | `calm_up_34L` | frog 2 low close, calm, looking up |
| crowd | `lean_in_curious` | the crowd's faces leaning in from the top and right edges, curious (`lean` 0 = out of frame, 1 = in) |

- f3272 frog2: QUIET. OPEN low close on frog 2, calm, breathing; soft pull 1.03 -> 1.00
- f3290 crowd: 'HEAR' (S 3303): the faces lean in 3290-3302; their mouths move with 'hear us?'
- f3306 frog2: blink (3 f shut)

### Shot 34  f3358-3458  "The frog just smiled and"

| actor | drawing id | what |
|---|---|---|
| frog2 | `calm_34R` | eye level 3/4 close, calm |
| frog2 | `smile_warm` | a slow warm smile, lids soften |

- f3399 frog2: QUIET. 'SMILED' (S 3412): smile 3399-3411; breath; soft push 1.00 -> 1.03
- f3423 frog2: blink (3 f shut)

### Shot 35  f3459-3568  "pointed to his ears."

| actor | drawing id | what |
|---|---|---|
| frog2 | `profileL_foot_lifting` | low profile close, front foot just lifting |
| frog2 | `foot_to_tympanum` | the front foot resting gently on his round eardrum |

- f3486 frog2: QUIET. 'EARS' (S 3499): the foot rises to the eardrum 3486-3498; then still into the pause; soft pull 1.03 -> 1.00
- f3510 frog2: blink (3 f shut)

### Shot 36  f3569-3660  "He was deaf."

| actor | drawing id | what |
|---|---|---|
| frog2 | `face_up_34L` | slightly high 3/4, face up, smiling |
| frog2 | `head_shake_warm` | same, warm eyes (head turn = `head.yaw` -1..1, +-10 deg) |
| c3 | `soft_behind` | C3 soft behind him, pity face |
| c3 | `wonder` | C3 brows lifted: wonder |

- f3587 frog2: QUIET. 'DEAF' (S 3598): warm eyes 3587-3597; head.yaw 0 -> -1 -> 0.8 -> 0 3597-3627; C3 brows lift 3617-3627; soft push 1.00 -> 1.03
- f3634 frog2: blink (3 f shut)
- f3639 c3: blink (3 f shut)

### Shot 37  f3661-3754  "All that time, he thought"

| actor | drawing id | what |
|---|---|---|
| frog2 | `sit_lookup_smile_34L` | worm's-eye: frog 2 sitting, looking up, smiling (memory) |
| crowd | `row_shout_memory` | the row as he saw it, mid-shout (silent: jaws move) |

- f3661 all: QUIET (memory). OPEN worm's-eye: frog 2 smiling up, the row mid-shout (slower jaw loop, 16 f); soft pull 1.03 -> 1.00
- f3695 light: 'TIME' (S 3696): light `shaft` 0 -> 1 3695-3735 (in_out): the gold shaft slides across the wall behind him
- f3698 frog2: blink (3 f shut)

### Shot 38  f3755-3843  "they were cheering for him."

| actor | drawing id | what |
|---|---|---|
| frog2 | `face_up_34` | high from the rim: his face shining up |
| frog2 | `smile_shine` | the smile widens (`shine` 0-1 = the catch-lights growing) |

- f3769 frog2: QUIET (memory). 'CHEER-ing' (S 3782): smile widens 3769-3781, catch-lights 3777-3787; soft push 1.00 -> 1.03
- f3794 frog2: blink (3 f shut)

### Shot 42  f4099-4258  "There will always be people at the edge of your pit,"

| actor | drawing id | what |
|---|---|---|
| climber | `lookup_34L` | the climber at the bottom of her pit, looking up, 3/4 left |
| man | `lean_over` | the man leaning over the rim, from below (`lean` 0 = hidden behind the rim, 1 = leaning over) |
| woman | `lean_over` | the woman leaning over the rim, from below (`lean` 0 = hidden behind the rim, 1 = leaning over) |
| grey | `lean_over` | the grey leaning over the rim, from below (`lean` 0 = hidden behind the rim, 1 = leaning over) |

- f4099 climber: QUIET. OPEN worm's-eye beside the climber, the rim empty; breath; soft pull 1.03 -> 1.00
- f4149 people: 'PEO-ple' (S 4162): the man leans over 4149-4161; 'EDGE' (S 4197): the woman 4184-4196, the grey man 4188-4200
- f4163 climber: blink (3 f shut)
- f4168 man: blink (3 f shut)
- f4203 woman: blink (3 f shut)

### Shot 43  f4259-4355  "telling you it's too deep,"

| actor | drawing id | what |
|---|---|---|
| man | `chin_on_arms_34R` | the big man at the rim, chin on his crossed forearms |
| man | `slow_say` | same, head heavier, eyes half shut |

- f4259 man: QUIET. mouth from the voice ('telling you it's too deep'); 'DEEP' (S 4322): head heavier 4309-4321; slow blink 4331-4345; soft push 1.00 -> 1.03

### Shot 44  f4356-4471  "too hard, too late."

| actor | drawing id | what |
|---|---|---|
| woman | `tilt_pity_34R` | the woman near, head tilted, pity |
| grey | `eyes_shut_34L` | the grey man behind, eyes shut |
| grey | `shake_head` | same, mouth set (head turn = `head.yaw`) |

- f4356 both: QUIET. the woman's mouth on 'too hard', the grey man's on 'too late'; soft pull 1.03 -> 1.00
- f4415 grey: 'LATE' (S 4426): mouth sets 4415-4425; head.yaw 0 -> -1 -> 1 -> 0 4425-4459
- f4427 woman: blink (3 f shut)

### Shot 45  f4472-4631  "Not every voice deserves your ears."

| actor | drawing id | what |
|---|---|---|
| climber | `profileL_face_up` | low profile close at the wall, face up to the voices |
| climber | `eyes_to_wall` | same, eyes (then head) turned to the wall |
| climber | `hands_on_wall` | both ball hands flat on the wall: the first hold |

- f4507 climber: QUIET. 'VOICE' (S 4518): eyes to the wall 4507-4517; 'EARS' (S 4582): hands flat on the wall 4569-4581; soft push 1.00 -> 1.03
- f4536 climber: blink (3 f shut)

### Shot 46  f4632-4777  "The day you stop listening to the wrong ones"

| actor | drawing id | what |
|---|---|---|
| climber | `climb_1_34` | high from the rim: climbing toward us, one hold |
| climber | `climb_2` | one hold higher (new drawing) |

- f4673 climber: QUIET. 'STOP' (S 4674): swap to climb_2 4673, dy +18 -> 0 over 10 f; 'WRONG' (S 4725): light `sunline` 0 -> 1 4708-4724; soft pull 1.03 -> 1.00

### Shot 47  f4778-4904  "is the day you climb out."

| actor | drawing id | what |
|---|---|---|
| climber | `elbows_on_rim` | low at fern height: her elbows on the rim, face in the dawn |
| climber | `rise_out` | rising chest-up out of the pit into the sun, smiling (new drawing) |
| frog2 | `still_34L_small` | frog 2 small and still on the rim, watching (`lids` = his one slow blink) |

- f4841 all: QUIET. 'CLIMB' (S 4842): swap to rise_out 4841, dy +30 -> 0 over 12 f; frog 2's one slow blink 4861-4875; then still to the card (push 1.00 -> 1.04 runs to the cut)

## Where the shot list's timing was not honoured

- Every beat moved from the Director's word start + 1 to the stressed vowel (S + 1 for gags, S - 1 for the rest): table below.
- 1: an extra land/launch on 'FROGS' (24) so they are not in the air for 62 f; the camera tracks only while they fly.
- 4, 5: heads rise over the rim (8 f out_cubic + 6 % settle on position), not 0 -> 110 % size pops (no size pops on figures).
- 6: the crowd's eyes widen on the second 'DEEP' (600), after the crane, not on the first 'deep' (503) when the crowd is not in frame; frog 1 gulps on the first.
- 9: two background nods, not three (three do not fit between the blink and the cut).
- 12-13: frog 1 nods from 'EV-ery' (1299; 'believed' is 2 f after the cut); frog 2's look is 30 f after the nod lands, not on the same frame.
- 16: the eye sink is on 'CLOSED' (1542), not 'his'; the leaf lands 32 f later (1574).
- 17: look-up and smile on 'SEC-ond' (1667), the wave on 'GO-ing' (1728); the crowd's mouths stall 8 f (a 1 f stall does not read).
- 18: a crouch drawing opens the shot (`crouch_profileL`, NEW) so the leap launches on 'JUMPED' and flies 39 f to the wall.
- 20: on 'a-GAIN' he coils (`launch_side` = the ready pose); the skid and pop-up on 'SLIPPED'; the flip on 'LAND-ed', out of frame by 2083.
- 23: C2's look lands on 'STU-pid' (2341), the deflate starts 9 f later and ends 5 f before the cut.
- 26: jump 3 lands on the 'a' of 'again' (2650): the stressed 'GAIN' (2661) is 11 f before the cut.
- 27: four head moves of 9-10 f (up, down, UP on 'a-GAIN' 2714, down), not 12 f, to clear the cut.
- 29: C1 and C4 look down at him (NEW `stare_down`) 3-11 f after the landing; frog 2 falls in on a NEW `drop_in` drawing.
- 31: C6 hops in 24 f after the cut (`hop_in`), the double take is 6 f a look ('IT' 3153 and back), the last look starts 24 f before the cut.
- 41: the bloom lands on 'GO-ing' S+1 (4012).

## Stress table (beat words)

| word | text | word starts | S (stressed vowel) | how read |
|---|---|---|---|---|
| 2 | frogs | 11 | 23 | FROGS: f 11-22, o 23 |
| 4 | hopping | 57 | 61 | HOP-ping: h 57-60, o 61 |
| 7 | forest | 103 | 111 | FOR-est: f 103-110, o 111 |
| 10 | into | 187 | 188 | IN-to: i 188 (word opens on the vowel) |
| 12 | deep | 228 | 231 | DEEP: d 228-230, ee 231 |
| 17 | ran | 357 | 363 | RAN: r 359-362, a 363 |
| 20 | edge | 399 | 399 | EDGE: e 399 (opens on the vowel) |
| 23 | down. | 441 | 444 | DOWN: d 441-443, ou 444 |
| 26 | deep, | 502 | 514 | DEEP: d 502-513 (weak start), ee 514 |
| 27 | way | 548 | 556 | WAY: w glide 551-555, ei 556 |
| 29 | deep, | 596 | 600 | DEEP: d 596-599, ee 600 |
| 33 | shouting, | 659 | 672 | SHOUT-ing: sh 662-671, ou 672 |
| 36 | get | 747 | 755 | GET: g 751-754, e 755 |
| 37 | out. | 759 | 760 | OUT: ou 760 |
| 38 | Stop | 800 | 811 | STOP: s 801-808, t 810, o 811 |
| 39 | trying. | 824 | 834 | TRY-ing: tr 825-833, ai 834 |
| 41 | wasting | 885 | 887 | WAST-ing: w 885-886, ei 887 |
| 43 | strength. | 916 | 930 | STRENGTH: s 916-925, tr 926-929, e 930 |
| 45 | over. | 994 | 996 | O-ver: o 996 |
| 48 | up. | 1064 | 1068 | UP: u 1068 |
| 52 | looked | 1181 | 1188 | LOOKED: l 1181-1187 (tail of 'frog' before it), oo 1188 |
| 58 | every | 1293 | 1298 | EV-ery: e 1298 |
| 62 | jumping. | 1389 | 1394 | JUMP-ing: j 1391-1393, u 1394 |
| 68 | mud | 1484 | 1490 | MUD: m 1484-1489 (nasal), u 1490 |
| 71 | closed | 1532 | 1541 | CLOSED: k 1532-1535, l, o 1541 |
| 73 | eyes. | 1569 | 1570 | EYES: ai 1570 (opens on the vowel; z 1585-1590) |
| 76 | second | 1659 | 1666 | SEC-ond: s 1657-1665, e 1666 |
| 79 | going. | 1720 | 1727 | GO-ing: g 1726, o 1727 |
| 81 | jumped, | 1777 | 1787 | JUMPED: j 1782-1786, u 1787 |
| 82 | hit | 1823 | 1826 | HIT: h 1823-1825, i 1826 |
| 87 | down. | 1909 | 1912 | DOWN: ou 1912 |
| 90 | again, | 1967 | 1979 | a-GAIN: a 1971, g 1974-1978, ai 1979 |
| 91 | slipped, | 2010 | 2026 | SLIPPED: s 2011-2022, l 2023-2025, i 2026 |
| 92 | landed | 2056 | 2058 | LAND-ed: l 2057, a 2058 |
| 95 | back. | 2100 | 2102 | BACK: b 2100-2101, a 2102 (the cut 2100 is the landing) |
| 99 | louder. | 2203 | 2208 | LOUD-er: l 2203-2207, ou 2208 |
| 103 | stupid? | 2321 | 2340 | STU-pid: s 2322-2338, t 2339, u 2340 |
| 105 | impossible! | 2387 | 2402 | im-POSS-ible: i 2386-2389, m, p 2397-2401, o 2402 |
| 108 | stop. | 2498 | 2502 | STOP: s 2495-2499, t 2501, o 2502 |
| 111 | harder, | 2556 | 2568 | HARD-er: h 2557-2567, a 2568 |
| 112 | higher, | 2604 | 2613 | HIGH-er: h 2605-2612, ai 2613 |
| 113 | again | 2627 | 2649 | a-GAIN: hedge: 'a' 2649, g 2652-2659, 'GAIN' 2661 (11 f before the cut): landed on the 'a' (rule 19: a beat inside the next cut's 30 f moves earlier) |
| 115 | again | 2699 | 2713 | a-GAIN: a 2699-2701, g 2703-2711, ai 2713 |
| 119 | jump | 2811 | 2816 | JUMP: j 2813-2815, u 2816 |
| 123 | out. | 2884 | 2894 | OUT: z of 'was' 2881-2885, ou 2894 |
| 127 | silent. | 3019 | 3032 | SI-lent: s 3020-3030, ai 3032 |
| 130 | believe | 3122 | 3139 | be-LIEVE: hedge: b 3126, i 3128, l, ee 3139-3140 (flat level). Frame check |
| 131 | it. | 3150 | 3150 | IT: i 3150 |
| 136 | that? | 3232 | 3236 | THAT: th 3233-3235, a 3236 |
| 139 | hear | 3293 | 3303 | HEAR: h 3294-3302, ee 3303 |
| 144 | smiled | 3399 | 3412 | SMILED: s 3399-3409, m 3410-3411, ai 3412 |
| 149 | ears. | 3496 | 3499 | EARS: ee 3499 |
| 152 | deaf. | 3596 | 3598 | DEAF: d 3597, e 3598 |
| 155 | time, | 3688 | 3696 | TIME: t 3690-3691, ai 3696 |
| 160 | cheering | 3771 | 3782 | CHEER-ing: ch 3773-3781, ee 3782 |
| 170 | going. | 4008 | 4011 | GO-ing: g 4010, o 4011 |
| 175 | people | 4156 | 4162 | PEO-ple: p 4157-4161, ee 4162 |
| 178 | edge | 4194 | 4197 | EDGE: e 4197 |
| 186 | deep, | 4313 | 4322 | DEEP: d 4320-4321, ee 4322 |
| 190 | late. | 4421 | 4426 | LATE: l 4421-4425, ei 4426 |
| 193 | voice | 4511 | 4518 | VOICE: v 4511-4517, oi 4518 |
| 196 | ears. | 4578 | 4582 | EARS: ee 4581-4584 (strongest 4582) |
| 200 | stop | 4664 | 4674 | STOP: s 4664-4670, t 4672, o 4674 |
| 204 | wrong | 4722 | 4725 | WRONG: r 4722-4724, o 4725 |
| 210 | climb | 4832 | 4842 | CLIMB: k 4834-4836, l, ai 4842 |

## Landing check (through build/timeline.py)

| shot | word | S | planned | shown | window | gag | what |
|---|---|---|---|---|---|---|---|
| 1 | hopping | 61 | 62 | 62 | 61-64 | G1 minor | both land on the same frame (mirrored), dip 7 px |
| 1 | forest | 111 | 110 | 110 | 108-112 |  | both launch again in sync (wind-up 7 px down over 6 f) |
| 2 | into | 188 | 187 | 187 | 185-189 |  | both look down (10 f) |
| 2 | deep | 231 | 232 | 232 | 231-234 | G2 | they look at each other: frog 2 shrug-smile, frog 1 wide-eyed |
| 4 | ran | 363 | 364 | 364 | 363-366 | G3 | C1's head rises over the rim (8 f out_cubic, settles 6 %); C3, C4, C5 follow 6 f apart |
| 4 | edge | 399 | 400 | 400 | 399-402 | G3 | C2 pops up on C1's head on 'edge' (6 f) |
| 5 | down. | 444 | 445 | 445 | 444-447 | G3 | every pupil drops on the same frame (6 f slide) |
| 5 | down. | 444 | 455 | 455 | 454-456 | G3x minor | C6 lands at the right end 10 f later, gasping |
| 6 | deep, | 514 | 513 | 513 | 511-515 |  | frog 1 gulps at the depth (minor) |
| 6 | way | 556 | 554 | 554 | 553-557 | G4 | the crane starts on 'WAY' (40 f in_out up the wall) |
| 6 | deep, | 600 | 601 | 601 | 600-603 | G4 | on the faces: every eye wider |
| 7 | shouting, | 672 | 673 | 673 | 672-675 | G5p minor | every mouth opens and every sac inflates to shout size (4 f out_cubic, 8 % settle) |
| 8 | get | 755 | 756 | 756 | 755-758 | G5a | C1 smug lids; his sac swells slowly (bubblegum) from 'never' |
| 8 | out. | 760 | 761 | 761 | 760-763 | G5a | C2 nods hard twice (8 f down, 8 f up): the 'like' |
| 8 | Stop | 811 | 812 | 812 | 811-814 | G5b minor | C6 lands on the rim behind, eyes shut, mouth open |
| 8 | trying. | 834 | 835 | 835 | 834-837 | G5b minor | C6's eyes open: he finally looks down |
| 9 | wasting | 887 | 888 | 888 | 887-890 | G5c | C3's head tilts 20 deg, pity brows (wind-up 6 f) |
| 9 | strength. | 930 | 931 | 931 | 930-933 | G5c | the slow blink: lids shut on 'STRENGTH' (6 down, 2 held, 6 up) |
| 10 | over. | 996 | 995 | 995 | 993-997 | G5d minor | the slow head shake starts (2 swings, 12 f each), the long exhale empties his sac over 20 f |
| 11 | up. | 1068 | 1070 | 1070 | 1068-1071 | G5e | C4's sac balloons to the size of his head in 4 f, he rocks back |
| 11 | up. | 1068 | 1081 | 1081 | 1080-1082 |  | the others nod once (start 3 f after, down 8 f later) |
| 12 | looked | 1188 | 1187 | 1187 | 1185-1189 |  | frog 1 looks up at the rim (eyes lead the head by 3 f) |
| 13 | every | 1298 | 1299 | 1299 | 1298-1301 | G6 | frog 1's first nod lands with the crowd's (EV-ery): he nods along in their exact rhythm |
| 13 | every | 1298 | 1329 | 1329 | 1328-1330 |  | frog 2 looks from the crowd to frog 1 (30 f after) |
| 14 | jumping. | 1394 | 1395 | 1395 | 1394-1397 | G7 minor | at the top of the arc his legs fold (1 f swap); he drops straight down (12 f t-squared) |
| 15 | mud | 1490 | 1491 | 1490 | 1490-1493 | G8 | he lowers to the chin like into a hot bath (inhale wind-up 8 f, sink 14 f) |
| 16 | closed | 1541 | 1542 | 1542 | 1541-1544 | G9 minor | the two eye bumps sink flush with the mud, lids close (7 f) |
| 16 | eyes. | 1570 | 1574 | 1574 | 1573-1575 | G9 minor | the leaf lands on his head like a blanket (32 f after the eyes; 'EYES') |
| 17 | second | 1666 | 1667 | 1667 | 1663-1667 |  | he looks up at the rim and smiles |
| 17 | going. | 1727 | 1728 | 1728 | 1727-1730 | G10 | the foot-flag: leg out (5 f), one circle (6 f), back (5 f) |
| 18 | jumped, | 1787 | 1786 | 1786 | 1784-1788 |  | launch from the crouch (wind-up 8 px down, 6 f) |
| 18 | hit | 1826 | 1827 | 1827 | 1826-1829 | G11 | splat: face-first starfish on the wall; 1 f 10 px bump; held 8 f still |
| 19 | down. | 1912 | 1913 | 1913 | 1912-1915 | G11b minor | C1 nods once, slowly ('told you'): 14 f down, 14 up |
| 20 | again, | 1979 | 1978 | 1978 | 1976-1980 |  | he coils deep to jump again |
| 20 | slipped, | 2026 | 2027 | 2027 | 2026-2029 | G12 | the launch foot skids in the drip, he pops up tipping backward |
| 20 | landed | 2058 | 2059 | 2059 | 2058-2061 | G12 | mid-flip, belly up, legs flailing; drops out of the frame bottom (24 f) |
| 21 | back. | 2102 | 2121 | 2121 | 2120-2122 | G12b minor | from his back he foot-flags at the crowd (16 f), 21 f after the cut ('BACK' is the cut) |
| 22 | louder. | 2208 | 2209 | 2209 | 2208-2211 | G13 | every sac balloons on the same frame (inhale wind-up 6 f, 4 f out_cubic, settle) |
| 22 | louder. | 2208 | 2209 | 2209 | 2208-2211 | G13 | C4's sac outgrows his body; he lifts 60 px over 20 f, feet paddling (4 f a drawing) |
| 23 | stupid? | 2340 | 2341 | 2341 | 2340-2343 | G13b minor | C2 looks down at C1, waiting for the nod; C1 does not move |
| 24 | impossible! | 2402 | 2403 | 2403 | 2402-2405 | G13c minor | the whole rim leans in at once (8 f, settle 3 %) |
| 24 | impossible! | 2402 | 2433 | 2433 | 2432-2434 |  | frog 2 looks up at them, calm (30 f later) |
| 25 | stop. | 2502 | 2503 | 2503 | 2502-2505 | G14 | pupils narrow to slits, brows flatten; a glint 2 f later |
| 26 | harder, | 2568 | 2569 | 2569 | 2568-2571 | G15 minor | jump 1: a third of the way up (swap; arrives 30 px low and rises into place, 10 f) |
| 26 | higher, | 2613 | 2614 | 2614 | 2613-2616 | G15 minor | jump 2: half way |
| 26 | again | 2649 | 2650 | 2650 | 2649-2652 | G15 minor | jump 3: two-thirds (on the 'a' of 'again': 'GAIN' is 11 f before the cut) |
| 27 | again | 2713 | 2714 | 2714 | 2713-2716 | G15b minor | every head tracks his arc: up, down, UP on 'a-GAIN', down (9-10 f each); C2 4 f late |
| 28 | jump | 2816 | 2817 | 2817 | 2816-2819 | G16a | MAIN TURN: the silhouette leaves the bottom edge and crosses the sun in one slow arc (40 f in_out); 18 f wind-up; crowd loops frozen 30 f before |
| 28 | jump | 2816 | 2836 | 2836 | 2835-2837 |  | every head tilts back in sync as he crosses the disc |
| 29 | out. | 2894 | 2895 | 2895 | 2894-2897 | G16a2 minor | he lands between them and goes dead still |
| 29 | out. | 2894 | 2906 | 2906 | 2905-2907 |  | C1 and C4's eyes drop to him, mouths hanging open (react 3 f after) |
| 30 | silent. | 3032 | 3033 | 3033 | 3032-3035 | G16b | every sac deflates on the same frame (6 f in_cubic); C4 drops back onto his feet; C1's sac hangs like an empty bag |
| 31 | believe | 3139 | 3140 | 3140 | 3139-3142 | G16c | frog 2 foot-flags at C1, point-blank; C1 does not wave back |
| 31 | it. | 3150 | 3153 | 3153 | 3150-3153 | G16c minor | C6 (who hopped in late) looks at frog 2, then at the pit again (double take, 6 f a look) |
| 32 | that? | 3236 | 3235 | 3235 | 3233-3237 |  | he leans in, brows up (12 f, no overshoot) |
| 33 | hear | 3303 | 3302 | 3302 | 3300-3304 |  | the crowd's heads lean in from the top and right edges (12 f) |
| 34 | smiled | 3412 | 3411 | 3411 | 3409-3413 |  | a slow warm smile (12 f) |
| 35 | ears. | 3499 | 3498 | 3498 | 3496-3500 |  | his front foot rises and rests on the eardrum (12 f) |
| 36 | deaf. | 3598 | 3597 | 3597 | 3595-3599 |  | a small warm head shake (2 swings, 10 f each), still smiling |
| 36 | deaf. | 3598 | 3627 | 3627 | 3626-3628 |  | behind, C3's pity turns to wonder (30 f later) |
| 37 | time, | 3696 | 3695 | 3695 | 3693-3697 |  | the gold shaft starts its slow sweep across the wall (40 f) |
| 38 | cheering | 3782 | 3781 | 3781 | 3779-3783 |  | his smile widens, catch-lights grow |
| 41 | going. | 4011 | 4012 | 4012 | 4008-4012 | PAY | the gold rises a step more and the sun bloom swells behind the row (12 f) |
| 42 | people | 4162 | 4161 | 4161 | 4159-4163 |  | the big man leans over the rim first (12 f) |
| 42 | edge | 4197 | 4196 | 4196 | 4194-4198 |  | the woman and (4 f later) the grey man lean over on either side |
| 43 | deep, | 4322 | 4321 | 4321 | 4319-4323 |  | he says it slowly: head heavy, eyes half shut |
| 44 | late. | 4426 | 4425 | 4425 | 4423-4427 |  | the grey man's slow head shake (2 swings, 12 f), eyes shut |
| 45 | voice | 4518 | 4517 | 4517 | 4515-4519 |  | she looks away from the rim to the wall (10 f) |
| 45 | ears. | 4582 | 4581 | 4581 | 4579-4583 |  | both ball hands go flat on the wall (12 f) |
| 46 | stop | 4674 | 4673 | 4673 | 4671-4675 |  | she pulls up one hold higher (swap; the body arrives 18 px low and rises into place over 10 f) |
| 46 | wrong | 4725 | 4724 | 4723 | 4722-4726 |  | the sunrise line slides down the wall onto her face (16 f) |
| 47 | climb | 4842 | 4841 | 4841 | 4839-4843 |  | she rises chest-up out of the pit (swap; arrives 30 px low, rises into place over 12 f) |
