# two_frogs: drawings for the Artists (A / B / C)

From the Director, 2026-12-10. Shot list: `video/two_frogs/shotlist.md` (`shotlist_full.json`). Look: the depthlight look of crab_pulls and genius_habits (`video/crab_pulls/build/crab_cast.py`, `video/genius_habits/build/genius_cast.py`): painted planes with soft form shading, a warm ink line, the source BEHIND the subject (glow, haze, rays, rim) with a warm front fill, one fixed grade baked per shot; people are white ball heads with dot eyes and lids and round ball hands. Frogs: the Memer's designs (`meme_plan.md` section 2) drawn in this look. Motion: `motion_notes.md` (Choreographer) and the Memer's acting notes (`meme_plan.md` 4.1).

**House rules for every shot.** Characters REDRAWN for each shot's camera ('Who / view'), never one rig tilted or warped. **Big, close framing**: frog 2 is 35-60 % of the frame width in every close shot he leads (field hero_w; crouched body, toes excluded). **Every shot has a face; never a back-of-head view** (the crowd is always seen from the pit side or along the rim; the three people in 46 are shadows only). **Frogs are real frogs**: crouched on four legs, big folded back legs, webbed toes with round pads, horizontal pupils, a visible round tympanum behind the eye, a vocal sac under the chin; no hands, nothing held or worn; the face acts. **People: round ball hands**, no digits, no ear props. **Big changes are new drawings** (falls, flips, landings, the mud depths, the rise out). **Caption band y 1290-1440** clear of faces, feet, sacs and toes; safe box x 60-960, y 210-1600. **Nothing cut by the frame edge** unless the row names a near shape cut on purpose. Grounded figures, contact shadows. No grain. Hard cuts only. **Bake the grade once per shot** (crab lesson: build/grade.py has every shot set to None; one tone fit per shot, never per state).

Split by world so each artist owns whole places and models: A = shots 4, 5, 6, 7, 8, 9, 10, 11, 22, 23, 24, 39, 40, 41 (38 NEW items); B = shots 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 25, 26, 27, 28, 29 (37 NEW items); C = shots 1, 2, 3, 30, 31, 32, 33, 34, 35, 36, 37, 38, 42, 43, 44, 45, 46, 47, end (39 NEW items).

## Shared models (one owner; the others import read-only and ask the owner for changes)

| Model | Owner | File | Used by |
|---|---|---|---|
| Frog 2 (leaf green, orange toes, mask stripe over the tympanum): turnaround, faces, lids, the foot-flag, hop/land/leap/splat/flip/belly-up/lock-in/silhouette drawings as each shot asks | A | `build/frogs_cast.py` | A 4, 6, 24, 40; B 13, 17-21, 25, 26, 28, 29; C 1-3, 31, 33-38, 47 |
| Frog 1 (dusty olive-grey, heavy lids) | A | `build/frogs_cast.py` | A 4, 6; B 12-16; C 1-3 |
| The crowd C1-C6 (bullfrog, tree frog, glass frog, dart frog, toad, froglet): models, rest/shout, each sac at rest / shout / balloon, C1's empty bag, the gold brow/mouth swap | A | `build/frogs_cast.py` | A 4-11, 22-24, 39, 41; B 12, 13, 19, 27-29; C 30-33, 36, 37 |
| The pit as a 3D layout (round shaft, wall material with roots, moss bands, mud floor, rim of moss, the sun WEST behind the rim) with a `Cam` and a sun-height argument | A | `build/frogs_cast.py` | A 4-11, 22-24; B 12-21, 25-29; C 3, 30-38; C scales its wall material for the people's pit |
| 11's kept layered frame (for 39 and 41) | A | `build/cache_A/` via `frogs_cast.Keeper` | A only |
| Oak leaf (2, 3, 16) | C (2) | `build/cast_C.py` | B 16 imports it read-only |
| The people (climber, big man, woman, grey man) and the people's pit at dawn | C | `build/cast_C.py` | C only |

## Batch A: Artist A - the crowd's world: the crowd shouts down (4-11), the crowd gets louder (22-24) and the payoff frames (39-41); OWNS build/frogs_cast.py (frog 2, frog 1, the six crowd frogs with every sac size, the pit layout, the kept frame of 11)

**Sets:** THE PIT built ONCE as a 3D layout in frogs_cast.py (A owns it): the shaft, the wall drawing tall enough for the crane in 6 (about 6000 px at shot scale, over-scanned), the mud floor, the rim of moss and grass with the forest edge behind, the sun low in the WEST behind the rim (sun height argument = the story clock in each shot's state). A's own shots: the floor looking up (4), the rim row from below (5, 11, 22, 39, 41), the crane (6), across the shaft (7), the hecklers close on the rim (8-10, 23), the ring from high over the centre (24), frog 2 in the cold (40). A owns the crowd's world: every shot where the crowd is the subject before the escape.

**Cast and props to build:** OWNER of build/frogs_cast.py: frog 2, frog 1, C1-C6 (models + turnaround sheets FIRST so B and C can start), every sac size, the pit layout, the Keeper; plus the worm (6), the red-sun balloon round (22-24, C4 lifted by his sac) and the kept layered frame of 11 with its cold and gold re-bakes and the six brow/mouth-up swaps (39, 41).

**Model work counted in this batch's load:** NEW frog 2 model + turnaround (faces, lids, mouths, tympanum, foot-flag key); NEW frog 1 model + turnaround; NEW C1 bullfrog model + sacs (rest, shout, balloon, empty bag); NEW C2 tree frog model + sacs; NEW C3 glass frog model + sacs; NEW C4 dart frog model + sacs (balloon 1.3x body); NEW C5 toad model + sacs; NEW C6 froglet model + sac; NEW pit 3D layout with Cam and sun-height argument; NEW Keeper and the layered kept frame of 11

### Shot 4  (1.50 s, frames 322-411)  WORM'S-EYE FROM THE PIT FLOOR past frog 2: a ring of gold sky, heads pop over the rim one by one

- **Idea:** From the bottom, the sky is a gold ring; the crowd's heads pop over its edge one by one like comments loading.
- **Who / view:** From the mud: the walls converge upward to an oval ring of bright gold sky; frog 2 sits in the lower right, three-quarter front-left, chin lifted, the underside of his cream throat and both gold eyes visible, mud on his orange toes; frog 1 smaller in the lower left, flat on his belly, dazed; at the rim heads pop over one by one, seen from below, faces looking down: C1's jowls, C3's pale face, C4 tiny and blue, C5's warty brow.
- **Place:** pit (floor, looking straight up). **Size / angle:** wide ring with a near frog: frog 2 lower right 430 px (40 %); the rim ring 900 px; heads 110-160 px; worm's-eye (lens on the mud, looking up).
- **Bands:** top: The gold ring of sky with the rim (y 210-700); heads pop on it at 10, 11, 12, 1 o'clock. | middle: The walls converging, roots and wet rock (y 600-1000). | bottom: frog 2 x 760, y 1060 (head), body to y 1250; frog 1 x 260, y 1180; band mud and toes only.
- **Faces:** crowd: curious-blank; frog 2: looking up, hopeful; frog 1: dazed.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the gold sky ring behind the crowd: every head rim-lit; frog 2 lit by the sky bounce from above, a rim on his crown
- **Colour:** THE PIT FROM BELOW: cool teal-green walls and blue-grey depth, the rim ring hot gold; the crowd muted, rim-lit shapes (olive, lime, blue, grey) against the gold; on the rim (8-10) warm amber, the faces lit by bounce off the moss. (bake mood `tf_pit_up_gold`)
- **Big poses (own drawings):** frog 2 sitting, chin up, from below; frog 1 flat and dazed
- **Drawings:** NEW frog 2 sit look-up 3/4 front-left from below; NEW frog 1 flat dazed; NEW C1, C3, C4, C5 heads over the rim from below (rest); NEW the pit from the floor looking up (A's layout)
- **Actors at the cut:** frog2 = sit_lookup_34L; frog1 = flat_dazed; crowd = rim_empty
- **Swap drawings on beats:** crowd -> rim_pop_seq (f358)
- **Clear of band:** Ring y 210-700; frog 2's face y 900-1120; band mud only.

### Shot 5  (1.22 s, frames 412-484)  LOW TELEPHOTO ON THE RIM ROW: six faces, every pupil drops at once

- **Idea:** The whole row looks down into the pit on the same frame, and the latecomer arrives 10 frames too late.
- **Who / view:** A long lens from the floor flattens the rim into a band of moss across the frame with the gold sky behind: left to right C3 (pale lime, big soft face), C5 (warty grey, eyes shut), C1 (olive-brown jowls, chin on the rim) with C2 (small bright green, red eyes) already on his head, C4 (tiny blue), and an empty spot at the right; every face leans over the lip looking down, pupils centred.
- **Place:** pit (the rim row from below, long lens). **Size / angle:** medium: the row across the frame, C1 360 px wide in the middle, the others 180-280 px; low (from the pit floor, long lens).
- **Bands:** top: The gold sky with sun haze behind the row (y 210-520). | middle: The row x 90-990, eyes at y 640-760. | bottom: The pit wall falling away below the lip (y 900-1290), out of focus; band wall only.
- **Faces:** all: blank curiosity -> pupils down; C6: gasping.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the gold sky and sun haze behind the row: rims on every outline; soft bounce on the faces
- **Colour:** THE PIT FROM BELOW: cool teal-green walls and blue-grey depth, the rim ring hot gold; the crowd muted, rim-lit shapes (olive, lime, blue, grey) against the gold; on the rim (8-10) warm amber, the faces lit by bounce off the moss. (bake mood `tf_pit_up_gold`)
- **Big poses (own drawings):** the crowd row leaning over the rim, from below
- **Drawings:** NEW C1 with C2 on his head, rim lean from below; NEW C3, C5, C4 rim lean from below (pupils centre/down); NEW C6 froglet pop-in, gasping
- **Actors at the cut:** crowd = row_lean_over; c6 = offscreen_right
- **Swap drawings on beats:** crowd -> pupils_down (f442)
- **Clear of band:** Faces y 560-860; band out-of-focus wall.

### Shot 6  (2.40 s, frames 485-628)  CRANE UP THE WALL from the two frogs at the bottom to the row of staring faces

- **Idea:** 'Deep' gets topped by 'way too deep': the camera keeps climbing the wall, past roots and a startled worm, until it finally reaches the faces at the top.
- **Who / view:** Face-on to the wall: at the start the two frogs sit at its foot looking up (frog 2 three-quarter front-left, frog 1 three-quarter front-right, both chins up), the wall above them a tall drawing of wet ochre earth, roots, pebbles and moss bands; the camera rises past it: a root knot, a pink worm that pulls back into its hole, more wall, and finally the row of crowd faces leaning over the rim against the gold sky, eyes wide.
- **Place:** pit (the wall, face-on, travelling up). **Size / angle:** medium at the start: frog 2 400 px and frog 1 330 px at the wall foot; wall travel to the rim; eye level with the wall, travelling up.
- **Bands:** top: At the start: wall to the top edge; at the end: the rim row and the gold sky (y 210-700). | middle: At the start: the two frogs x 380/700, y 980; during the travel: wall detail; the worm x 620. | bottom: At the start: mud (y 1100-1290); band mud/wall only.
- **Faces:** frogs: looking up, small; crowd: eyes wide; worm: startled.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun behind the rim at the top of the travel: the wall in cool shade below, warming as the camera climbs; rims on the faces at the end
- **Colour:** THE PIT FROM BELOW: cool teal-green walls and blue-grey depth, the rim ring hot gold; the crowd muted, rim-lit shapes (olive, lime, blue, grey) against the gold; on the rim (8-10) warm amber, the faces lit by bounce off the moss. (bake mood `tf_wall_climb`)
- **Big poses (own drawings):** frog 2 and frog 1 sitting at the wall foot, looking up
- **Drawings:** NEW the pit wall as one tall drawing (6000 px) for the crane, with root knot and worm hole; NEW worm (out, pulling in); NEW frog 1 sit look-up 3/4 front-right; REUSE the rim row (5)
- **Actors at the cut:** frog2 = sit_lookup_34L; frog1 = sit_lookup_34R; worm = out; crowd = row_lean_over
- **Swap drawings on beats:** crowd -> eyes_wide (f503)
- **Clear of band:** Frogs' faces y 840-1000 at the start; faces at the end y 400-700; band wall only.

### Shot 7  (1.40 s, frames 629-712)  EYE LEVEL ACROSS THE PIT from the far rim: the whole comment section on one ledge, the sun behind them

- **Idea:** The row starts shouting: every mouth opens and every throat sac inflates on the same frame.
- **Who / view:** Across the open shaft at rim height: the far rim is a ledge of moss with the six crowd frogs in their fixed order, crouched, heads over the lip, the low sun behind them making a gold rim on every outline; their faces lit softly by the moss bounce; between us and them the dark shaft drops away at the bottom of the frame.
- **Place:** pit (across the shaft at rim height, the sun behind the row). **Size / angle:** wide: the six on the far rim, C1 260 px, the others 120-220 px; the shaft between us and them; eye level (lens at the near rim).
- **Bands:** top: The sun and gold sky behind the row (y 210-560). | middle: The row on the far rim, eyes at y 640-720, x 100-980. | bottom: The dark shaft and the near rim's moss (y 900-1290); band dark shaft.
- **Faces:** all: shouting; C5 eyes shut; C6 already shouting with his eyes shut.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the low sun behind the far row: hot gold rims, glow, haze across the shaft
- **Colour:** THE PIT FROM BELOW: cool teal-green walls and blue-grey depth, the rim ring hot gold; the crowd muted, rim-lit shapes (olive, lime, blue, grey) against the gold; on the rim (8-10) warm amber, the faces lit by bounce off the moss. (bake mood `tf_rim_across`)
- **Big poses (own drawings):** the row on the far rim, three-quarter, rest and shout
- **Drawings:** NEW crowd row seen across the shaft (rest, shout + sacs at shout size, all six); NEW the far rim ledge at rim height, sun behind
- **Actors at the cut:** crowd = row_far_rest; c6 = row_far_rest
- **Swap drawings on beats:** crowd -> shout_round1 (f660)
- **Clear of band:** Row y 520-820; band dark shaft.

### Shot 8  (2.37 s, frames 713-854)  LOW CLOSE ON THE TOP COMMENT: chin on the rim, the Reply Guy on his head, the Latecomer lands behind

- **Idea:** The top comment, delivered lying down; the reply guy echoes it and 'likes' it; the latecomer shouts before he has even looked.
- **Who / view:** From just under the lip: C1's huge olive-brown head lies flat with his chin on the moss edge, jowls spread, half-lidded eyes, the big round tympanum behind the eye, his throat sac under the chin starting to swell; C2 the small bright green tree frog crouches on top of his head, red eyes, suction-cup toes gripping; behind at the right C6 lands later.
- **Place:** rim (just below the lip). **Size / angle:** close: C1's head 560 px wide (52 %), C2 on top 170 px; C6 behind 160 px; low (lens just below the lip).
- **Bands:** top: The gold sky with haze, C2 on C1's head (y 230-480). | middle: C1's face x 520, y 700 (560 px); the sac under it y 860-980. | bottom: The moss lip and the wall under it (y 1000-1290); band wall only.
- **Faces:** C1: bored, lids half; C2: eager; C6: eyes shut, shouting.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun behind C1's head: rim on the jowls and on C2; moss bounce on the face
- **Colour:** THE PIT FROM BELOW: cool teal-green walls and blue-grey depth, the rim ring hot gold; the crowd muted, rim-lit shapes (olive, lime, blue, grey) against the gold; on the rim (8-10) warm amber, the faces lit by bounce off the moss. (bake mood `tf_rim_close`)
- **Big poses (own drawings):** C1 chin on the rim, close, low; C2 on C1's head; C6 landing with eyes shut
- **Drawings:** NEW C1 close from below: speak + sac swell (3 sizes); NEW C2 on head: echo mouth, nod (2); NEW C6 landing mid-hop eyes shut, eyes open
- **Actors at the cut:** c1 = chin_on_rim_34L; c2 = on_c1_34; c6 = offscreen_right
- **Swap drawings on beats:** c1 -> speak_sac_swell (f748); c2 -> echo_mouth (f748); c2 -> nod (f760); c6 -> land_eyes_shut (f801)
- **Clear of band:** C1 y 520-1000; C2 y 250-470; C6 y 480-720; band wall.

### Shot 9  (2.02 s, frames 855-975)  EYE-LEVEL THREE-QUARTER CLOSE ON THE CONCERN TROLL: the pity tilt and the slow blink

- **Idea:** Fake pity: the glass frog tilts his head and gives a slow sympathetic blink, and the others 'like' it with three nods.
- **Who / view:** Along the rim at the crowd's own height: C3 the pale translucent-lime glass frog fills the left half, big soft face three-quarter front-right, looking down into the pit; through his pale skin the moss glows; behind him along the ledge C5 and C1 out of focus.
- **Place:** rim (along the ledge). **Size / angle:** close: C3's head 500 px; C5 and C1 soft behind 200-260 px; eye level (lens on the ledge).
- **Bands:** top: The gold sky and haze (y 210-480). | middle: C3's face x 420, y 720 (500 px); C5 x 760, y 620; C1 x 900, y 660. | bottom: The moss ledge (y 980-1290); band moss.
- **Faces:** C3: fake pity; C5, C1: nodding along.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun behind C3: his translucent skin glows; rim on the brow
- **Colour:** THE PIT FROM BELOW: cool teal-green walls and blue-grey depth, the rim ring hot gold; the crowd muted, rim-lit shapes (olive, lime, blue, grey) against the gold; on the rim (8-10) warm amber, the faces lit by bounce off the moss. (bake mood `tf_rim_close`)
- **Big poses (own drawings):** C3 close three-quarter front-right
- **Drawings:** NEW C3 close: look down, tilt pity, slow blink; NEW soft background row (C5, C1) for the ledge at eye level
- **Actors at the cut:** c3 = look_down_34R; crowd_bg = soft_row
- **Swap drawings on beats:** c3 -> tilt_pity (f886); c3 -> tilt_blink (f917); crowd_bg -> nod_x3 (f917)
- **Clear of band:** C3 y 470-980; band moss.

### Shot 10  (1.25 s, frames 976-1050)  HIGH THREE-QUARTER over the pit onto the old toad: eyes shut, the slow head shake

- **Idea:** The doomer has seen it all: eyes shut, a slow head shake and a long exhale that empties his sac.
- **Who / view:** From a little above and in front of him, over the shaft: C5 the old grey toad crouched on the lip, warty skin, heavy brow ridges, eyes shut, his head bowed toward the pit; behind him the moss and fern stems with the sun low behind, gold rim on his warts.
- **Place:** rim (from over the shaft, looking back at the ledge). **Size / angle:** close: C5's head 480 px; high (lens hanging over the pit, looking down at him).
- **Bands:** top: Fern stems and the low sun behind him (y 210-520). | middle: C5's face x 540, y 760 (480 px). | bottom: The lip and the start of the wall (y 1000-1290); band wall.
- **Faces:** C5: weary, eyes shut.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun behind C5 through fern stems: gold rim on the warts
- **Colour:** THE PIT FROM BELOW: cool teal-green walls and blue-grey depth, the rim ring hot gold; the crowd muted, rim-lit shapes (olive, lime, blue, grey) against the gold; on the rim (8-10) warm amber, the faces lit by bounce off the moss. (bake mood `tf_rim_close`)
- **Big poses (own drawings):** C5 close from high, bowed, eyes shut
- **Drawings:** NEW C5 close from high: bowed, shake (2), exhale with sac down
- **Actors at the cut:** c5 = bowed_eyes_shut
- **Swap drawings on beats:** c5 -> shake_exhale (f995)
- **Clear of band:** C5 y 520-1000; band wall.

### Shot 11  (1.48 s, frames 1051-1139)  LOW ON THE RIM ROW, the tiniest frog centred: the biggest sac (the frame reused in 39 and 41)

- **Idea:** The smallest frog is the loudest: on 'up' his sac balloons to the size of his head and he rocks back on his heels; the others nod.
- **Who / view:** From the pit floor, 30 degrees up: the rim across the upper middle with the gold sky behind; C4 the tiny blue dart frog centred, crouched on the lip, mouth wide open, throat sac at shout size; C1 to his left with C2 on his head, C3 and C5 at the left, C6 at the right, all mid-shout with their sacs at shout size, every face looking down at us.
- **Place:** pit (the rim row from below, C4 centred). **Size / angle:** medium: C4 in the middle 200 px (sac 260 px after the beat), C1 330 px left, C3 and C5 at the left edge, C2 on C1, C6 at the right; low (from the pit floor, 30 degrees up).
- **Bands:** top: Gold sky with the sun haze behind C4 (y 210-480). | middle: The row on the rim, C4 x 540, y 640; C1 x 300, y 660; faces y 560-760. | bottom: The wall falling to us (y 900-1290); band wall.
- **Faces:** C4: screaming; all: shouting.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun haze behind C4: rims on the row; glow through the sac
- **Colour:** THE PIT FROM BELOW: cool teal-green walls and blue-grey depth, the rim ring hot gold; the crowd muted, rim-lit shapes (olive, lime, blue, grey) against the gold; on the rim (8-10) warm amber, the faces lit by bounce off the moss. (bake mood `tf_rim_row_low`)
- **Big poses (own drawings):** the rim row mid-shout from below, C4 centred
- **Drawings:** NEW C4 shout + balloon round 1 (sac = head size); NEW the row mid-shout from below with C4 centred (kept as one layered image: background, each frog, each sac, for the re-light)
- **Actors at the cut:** c4 = shout_34; crowd = row_shout_low
- **Swap drawings on beats:** c4 -> balloon_round1 (f1069); crowd -> nod_once (f1069)
- **Clear of band:** Row y 520-820; band wall.

### Shot 22  (1.68 s, frames 2155-2255)  LOW WIDE OF THE WHOLE RIM, the sun lower and redder: every sac balloons

- **Idea:** His wave made them angrier: every sac balloons on the same frame, and the dart frog's lifts him off the rim.
- **Who / view:** From the floor: the whole rim across the top half, the sun lower and red-orange behind the row, every outline rimmed hot; all six crowd frogs lean over shouting; on the beat every throat sac balloons glowing and translucent against the sun, C1's like a beach ball, C4's bigger than his whole body so that it lifts him off the rim, feet paddling the air.
- **Place:** pit (the whole rim from the floor). **Size / angle:** wide: the full row 1000 px across; C4 180 px; sacs after the beat 1.3x each head; low (from the pit floor).
- **Bands:** top: The red-orange sky and sun haze (y 210-480). | middle: The row x 60-1020, faces y 520-720; C4 lifting to y 440. | bottom: The wall falling to us (y 860-1290); band wall.
- **Faces:** all: furious; C4: straining.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the red low sun behind the row: hot rims, translucent glowing sacs, haze
- **Colour:** RIM ON FIRE: the sun lower and redder, rim light orange-red, the ballooned sacs glowing translucent; the pit below darker teal. (bake mood `tf_rim_fire`)
- **Big poses (own drawings):** the rim row from below, red sun, balloon sacs
- **Drawings:** NEW crowd row from below with balloon sacs (all six), red-sun light; NEW C4 lifted by his sac, feet paddling (2)
- **Actors at the cut:** crowd = row_shout_low_red; c4 = shout_34
- **Swap drawings on beats:** crowd -> balloon_round2 (f2204); c4 -> lifted (f2204)
- **Clear of band:** Row y 420-780; band wall.

### Shot 23  (1.98 s, frames 2256-2374)  CLOSE TWO IN DEPTH: the Reply Guy on top shouts, then looks down for his like; the bullfrog does not move

- **Idea:** The reply guy finally shouts his own comment and waits for the bullfrog's nod - which never comes.
- **Who / view:** At the crowd's height along the ledge: C1's huge head fills the lower half, three-quarter front-left, chin on the rim, lids half down; C2 crouched on top of his head, three-quarter front, mouth wide on 'Stop!', red eyes bulging, his sac blown; on the beat C2 tips his head to look down at C1's crown, waiting; C1 does not move; C2's sac sinks.
- **Place:** rim (along the ledge, at C2's height). **Size / angle:** close: C2 260 px on top, C1's head 520 px below him; eye level (with C2).
- **Bands:** top: Red-gold sky (y 210-420); C2 x 540, y 520. | middle: C1's face x 520, y 860 (520 px). | bottom: The lip (y 1100-1290); band wall.
- **Faces:** C2: shouting -> hopeful -> deflated; C1: unmoved.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the red sun behind C2 on top: hot rim on both outlines, the sac glowing
- **Colour:** RIM ON FIRE: the sun lower and redder, rim light orange-red, the ballooned sacs glowing translucent; the pit below darker teal. (bake mood `tf_rim_fire`)
- **Big poses (own drawings):** C2 shouting on C1's head, close; C1 still, close
- **Drawings:** NEW C2 close: shout with blown sac, look down, deflating; NEW C1 close still, lids half (red light)
- **Actors at the cut:** c2 = shout_on_c1; c1 = still_lids_half
- **Swap drawings on beats:** c2 -> look_down_c1 (f2322); c2 -> sac_deflate_slow (f2341)
- **Clear of band:** C2 y 400-640; C1 y 640-1080; band wall.

### Shot 24  (1.48 s, frames 2375-2463)  HIGH OVER THE CENTRE OF THE PIT: the whole rim leans in like a wall of balloons; at the bottom one small calm frog

- **Idea:** The whole rim leans in on 'impossible' while one small frog at the bottom looks up, calm.
- **Who / view:** From high over the middle of the shaft: the rim curves round the top of the frame with the crowd's faces leaning in over it, sacs ballooned and glowing red; the walls fall away to the mud far below where frog 2 crouches three-quarter front, face up at them, calm, a small green shape with orange toes.
- **Place:** pit (from high over the centre, looking down and across). **Size / angle:** wide: frog 2 220 px at the bottom; the rim faces 140-200 px around the top; high (lens over the centre of the shaft).
- **Bands:** top: The ring of crowd faces and balloons (y 210-520). | middle: The shaft falling away (y 520-1000). | bottom: frog 2 x 540, y 1100 (face y 1060), the mud around him; band mud.
- **Faces:** crowd: furious; frog 2: calm.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the red sun behind the far side of the rim: rims on the ring; frog 2 lit by bounce from the wall
- **Colour:** RIM ON FIRE: the sun lower and redder, rim light orange-red, the ballooned sacs glowing translucent; the pit below darker teal. (bake mood `tf_rim_fire`)
- **Big poses (own drawings):** crowd ring leaning over from high; frog 2 small, face up, from high
- **Drawings:** NEW crowd ring from high over the pit (balloon sacs); NEW frog 2 small from high, face up
- **Actors at the cut:** crowd = ring_balloon; frog2 = crouch_small_34
- **Swap drawings on beats:** crowd -> lean_in (f2403); frog2 -> look_up_calm (f2403)
- **Clear of band:** Crowd y 210-560; frog 2 y 1000-1180; band mud.

### Shot 39  (1.37 s, frames 3844-3925)  THE FRAME OF 11, RE-LIT COLD: the same heckle, as it was

- **Idea:** Every 'give up': the exact frame of the heckle from 11, in cold light.
- **Who / view:** The kept frame of 11 after its beat - C4's sac ballooned, the whole row mid-shout - re-graded cold: blue-grey sky, desaturated frogs, the gold gone.
- **Place:** pit (the rim row from below, C4 centred: 11's kept frame). **Size / angle:** medium (as 11); low (as 11).
- **Bands:** top: As 11, cold sky. | middle: As 11. | bottom: As 11; band wall.
- **Faces:** all: shouting (as 11).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; 11's sun haze behind the row, re-graded cold blue-grey
- **Colour:** ROSE-GOLD CLOSE: a soft warm glow behind frog 2's head (34-36); 37-38 MEMORY: hazy soft gold; 39 the frame of 11 re-lit COLD blue-grey; 40 his face in the same cold; 41 the frame of 11 re-lit STADIUM GOLD. (bake mood `tf_cold_reuse`)
- **Drawings:** REUSE 11's kept layered image, re-lit cold (one bake)
- **Actors at the cut:** c4 = balloon_round1; crowd = row_shout_low
- **Clear of band:** Row y 520-820 (as 11); band wall.

### Shot 40  (0.98 s, frames 3926-3984)  LOW CLOSE ON FROG 2 IN THE SAME COLD: watching their mouths

- **Idea:** What he took in was their faces: he watches the open mouths, eyes bright.
- **Who / view:** Close and low on the floor in the same cold blue-grey light as 39: frog 2 three-quarter front-right, eyes up on the rim off-screen, bright and open, the start of a smile at the corners - the face of someone watching energy, not words.
- **Place:** pit (the floor, cold light). **Size / angle:** close: frog 2 580 px (54 %); low.
- **Bands:** top: The cold wall rising (y 210-480). | middle: frog 2's face x 540, y 760 (580 px). | bottom: Mud (y 1060-1290); band mud.
- **Faces:** frog 2: bright, a smile starting.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the cold sky behind him far up: a pale rim, cool front fill
- **Colour:** ROSE-GOLD CLOSE: a soft warm glow behind frog 2's head (34-36); 37-38 MEMORY: hazy soft gold; 39 the frame of 11 re-lit COLD blue-grey; 40 his face in the same cold; 41 the frame of 11 re-lit STADIUM GOLD. (bake mood `tf_cold_reuse`)
- **Big poses (own drawings):** frog 2 close low 3/4 front-right, watching
- **Drawings:** NEW frog 2 close low 3/4 front-right: watching, smile starting (cold light)
- **Actors at the cut:** frog2 = watch_up_34R
- **Clear of band:** frog 2 y 480-1060; band mud.

### Shot 41  (1.90 s, frames 3985-4098)  THE FRAME OF 11, RE-LIT STADIUM GOLD: the same heckle, the way he saw it

- **Idea:** He heard it as 'keep going': the same frame re-lit gold like a stadium, every brow and mouth corner turned up, so the shouts read as cheers and the sacs as balloons.
- **Who / view:** The kept frame of 11 again, hard cut on 'keep': the same composition and poses, re-lit warm stadium gold with a sun bloom behind the row; one drawing swap per frog turns the brows up and the mouth corners up, so every open mouth now reads as a cheer and every swollen sac as a balloon. No legs move (lead decision 2).
- **Place:** pit (the rim row from below: 11's kept frame). **Size / angle:** medium (as 11); low (as 11).
- **Bands:** top: As 11, gold sky with a bloom. | middle: As 11, brows and corners up. | bottom: As 11; band wall.
- **Faces:** all: cheering (the same mouths, brows up).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; 11's sun haze behind the row re-lit stadium gold, with a bloom
- **Colour:** ROSE-GOLD CLOSE: a soft warm glow behind frog 2's head (34-36); 37-38 MEMORY: hazy soft gold; 39 the frame of 11 re-lit COLD blue-grey; 40 his face in the same cold; 41 the frame of 11 re-lit STADIUM GOLD. (bake mood `tf_gold_reuse`)
- **Big poses (own drawings):** the row of 11 with brows and mouth corners up (one swap per frog)
- **Drawings:** NEW brow/mouth-up swap for each of the six crowd frogs on 11's kept frame; REUSE 11's kept layered image, re-lit gold (one bake)
- **Actors at the cut:** c4 = balloon_round1_cheer; crowd = row_cheer_low
- **Clear of band:** Row y 520-820 (as 11); band wall.

## Batch B: Artist B - the pit floor and wall: frog 1 gives up (12-16), frog 2 keeps going (17-21), the escape (25-29); build/cast_B.py

**Sets:** from A's layout: the mud floor (12, 15, 16, 21, 25), the wall in profile (14, 18, 20), the wall from its foot (19, 26, 28), the high view across (13), the rim row long-lens (27), the rim at eye level at amber (29); its own: the sun disc on the rim line with rays and silhouettes (28), the sun shaft (17), the wet print and drip (19-20).

**Cast and props to build:** build/cast_B.py: the sun disc on the rim line with rays and crowd silhouettes (28); the sun shaft (17); the wet print and drip line (19-20); frog 2's action drawings for 17-21 and 25-29 (drawn on A's model); frog 1's give-up drawings 12-16 (on A's model).

### Shot 12  (1.78 s, frames 1140-1246)  LOW THREE-QUARTER ON FROG 1 in the mud: the crowd small and back-lit above

- **Idea:** Frog 1 looks up at the shouting row and takes it in.
- **Who / view:** From the mud: frog 1 crouched three-quarter front-right, dusty olive-grey, blue-grey belly, grey toes in the mud, heavy lids; behind him the wall rises to the rim where the crowd is small and back-lit, mouths open; his face is lit softly by the pale sky.
- **Place:** pit (the floor, the wall behind him). **Size / angle:** close: frog 1 470 px (44 %); the row 90-140 px at the rim; low (lens in the mud).
- **Bands:** top: The rim and the small back-lit row (y 210-420). | middle: frog 1's face x 520, y 760 (470 px). | bottom: Mud and a puddle (y 1000-1290); band mud.
- **Faces:** frog 1: listening, worried.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the pale sky slit far behind frog 1 at the top: cool rim on his crown, soft
- **Colour:** THE MUD: blue-grey and umber, the sky a pale gold slit far above, soft and still; 16 the coolest frame of the story. (bake mood `tf_mud_cool`)
- **Big poses (own drawings):** frog 1 crouched in the mud, three-quarter front-right
- **Drawings:** NEW frog 1 close crouch 3/4 front-right: rest, look up; NEW pit floor with mud and puddles, looking toward the wall (from A's layout)
- **Actors at the cut:** frog1 = crouch_34R; crowd = row_far_small
- **Swap drawings on beats:** frog1 -> look_up (f1182)
- **Clear of band:** frog 1 y 520-1000; band mud.

### Shot 13  (1.95 s, frames 1247-1363)  HIGH FROM THE FAR RIM: frog 1 nods in time with the row of nodding heads at the top

- **Idea:** He 'likes' the comments about himself: frog 1 nods along in the crowd's exact rhythm while frog 2 looks at him in disbelief.
- **Who / view:** From high on one side: the far rim runs across the top of the frame with the crowd's faces leaning over it toward us, nodding; the shaft falls away to the mud floor where frog 1 sits three-quarter front, face up, nodding; frog 2 beside him, a little lower in the frame, head turned to frog 1.
- **Place:** pit (from high on one side, looking down across the shaft). **Size / angle:** medium: frog 1 380 px, frog 2 330 px beside him; crowd faces 120-160 px along the top; high (lens at the rim, 45 degrees down).
- **Bands:** top: The crowd's faces along the far rim (y 210-420), nodding. | middle: frog 1 x 460, y 820 (380 px); frog 2 x 760, y 900. | bottom: Mud (y 1050-1290); band mud.
- **Faces:** frog 1: earnest, agreeing; frog 2: disbelief; crowd: smug.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the gold behind the far row at the top: rim on the nodding heads; cool soft light on the floor
- **Colour:** THE MUD: blue-grey and umber, the sky a pale gold slit far above, soft and still; 16 the coolest frame of the story. (bake mood `tf_mud_cool`)
- **Big poses (own drawings):** frog 1 from high, face up; frog 2 from high, three-quarter front-left
- **Drawings:** NEW frog 1 from high: face up, nod (2); NEW frog 2 from high: sit, look at frog 1; NEW crowd faces on the far rim from high (nod 2)
- **Actors at the cut:** frog1 = face_up_34; frog2 = sit_34L; crowd = row_far_nod
- **Swap drawings on beats:** frog1 -> nod_agree (f1294); frog2 -> look_at_f1 (f1294)
- **Clear of band:** Crowd y 210-420; frogs y 640-1060; band mud.

### Shot 14  (1.15 s, frames 1364-1432)  SIDE MEDIUM ALONG THE WALL: frog 1 at the top of a weak jump folds and drops

- **Idea:** He quits during the jump itself: at the top of the arc his legs fold and he drops straight down.
- **Who / view:** Side-on to the wall: frog 1 hangs at the top of a low jump a body-length up, legs half extended, profile left with his face turned three-quarter to the lens; the wall at the left, the mud below at the bottom edge; on the beat his legs fold under him like a closing umbrella and he drops.
- **Place:** pit (the wall in profile, low on it). **Size / angle:** medium: frog 1 360 px; eye level (with frog 1 at the top of his arc).
- **Bands:** top: The wall rising to a band of gold far above (y 210-500). | middle: frog 1 x 600, y 760 (360 px). | bottom: Mud (y 1150-1290); band mud.
- **Faces:** frog 1: resigned.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sky behind and above frog 1: cool rim on his back
- **Colour:** THE MUD: blue-grey and umber, the sky a pale gold slit far above, soft and still; 16 the coolest frame of the story. (bake mood `tf_mud_cool`)
- **Big poses (own drawings):** frog 1 at the top of a jump, profile left; frog 1 folded, dropping
- **Drawings:** NEW frog 1 jump top profile left; NEW frog 1 folded drop; NEW the wall in profile, low (from A's layout)
- **Actors at the cut:** frog1 = jump_top_profileL
- **Swap drawings on beats:** frog1 -> abort_fold (f1390)
- **Clear of band:** frog 1 y 580-940; band mud.

### Shot 15  (1.45 s, frames 1433-1519)  MUD-LEVEL THREE-QUARTER: the hot-bath sink

- **Idea:** The dramatic give-up played as a spa day: he lowers into the mud like a hot bath and sighs.
- **Who / view:** The lens sits on the mud surface: frog 1 three-quarter front-left, sunk to the belly at the cut, the mud a smooth umber plane with a soft ring around him; on the beat he is in to the chin, eyes half shut, a contented sigh bubble rising from the mud at his mouth.
- **Place:** pit (the mud, lens touching it). **Size / angle:** close: frog 1 520 px; low (lens at mud level).
- **Bands:** top: The wall and a slit of pale gold far up (y 210-560). | middle: frog 1's face x 540, y 820 (520 px). | bottom: The mud surface (y 960-1290); band mud.
- **Faces:** frog 1: bliss, eyes half shut.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the pale slit of sky behind him far up: a cool rim; the mud reflects it
- **Colour:** THE MUD: blue-grey and umber, the sky a pale gold slit far above, soft and still; 16 the coolest frame of the story. (bake mood `tf_mud_cool`)
- **Big poses (own drawings):** frog 1 belly-deep; frog 1 chin-deep
- **Drawings:** NEW frog 1 mud sink: belly, chin (2 depths); NEW the mud plane at lens level
- **Actors at the cut:** frog1 = sink_belly
- **Swap drawings on beats:** frog1 -> sink_chin (f1485)
- **Clear of band:** frog 1 y 580-1060 (mud line y 960); band mud.

### Shot 16  (2.07 s, frames 1520-1643)  TOP-DOWN MACRO on his head in the mud: the eyes sink in, a leaf for a blanket

- **Idea:** Goodnight, the frog way: his eyes sink down into his head and a falling leaf lands on him like a blanket.
- **Who / view:** Straight down at the mud: only frog 1's head shows, a smooth olive-grey dome with two eye bumps on top (frogs' eyes sit there), heavy lids, looking up at us; on the beat the bumps sink flush with the mud and the lids close (frogs really pull their eyes down into the head); then the oak leaf from 3 drifts in from the top edge and settles across his head.
- **Place:** pit (the mud, straight down). **Size / angle:** close: his head 560 px; top-down.
- **Bands:** top: Mud ripples and a pale reflection of the sky slit (y 210-500). | middle: frog 1's head x 540, y 820 (560 px). | bottom: Mud (y 1100-1290); band mud.
- **Faces:** frog 1: peaceful, eyes closing.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sky's reflection behind the leaf on the mud (top of frame): cool rim on the eye bumps
- **Colour:** THE MUD: blue-grey and umber, the sky a pale gold slit far above, soft and still; 16 the coolest frame of the story. (bake mood `tf_mud_coolest`)
- **Big poses (own drawings):** frog 1's head top-down
- **Drawings:** NEW frog 1 head top-down: eyes up, eyes sunk; REUSE oak leaf (2-3)
- **Actors at the cut:** frog1 = head_topdown_open; leaf = offscreen_top
- **Swap drawings on beats:** frog1 -> eyes_retract (f1559); leaf -> land_on_f1 (f1579)
- **Clear of band:** Head y 540-1100; band mud.

### Shot 17  (2.08 s, frames 1644-1768)  LOW THREE-QUARTER ON FROG 2 IN A SHAFT OF SUN: the thank-you wave

- **Idea:** 'But' is a colour slam: a warm shaft of sun falls on frog 2, who looks up at the hecklers, smiles, and thanks them with a cheerful foot-flag.
- **Who / view:** Low on the floor: frog 2 crouched three-quarter front-right, leaf green glowing in a warm shaft of sun that slants down the cool teal wall onto him; above, the rim with the crowd small and back-lit, mouths open; on the wave his near hind leg stretches straight out sideways, the orange webbed toes spread wide like a fan, and makes one small circle.
- **Place:** pit (the floor, the sun shaft across the wall). **Size / angle:** close: frog 2 560 px (52 %); the crowd small and back-lit above 90-130 px; low.
- **Bands:** top: The rim and the small back-lit row (y 210-430); the shaft entering top left. | middle: frog 2's face x 560, y 760 (560 px wide body). | bottom: Mud lit warm in the shaft (y 1050-1290); the stretched leg at x 860-1000, y 980-1150; band mud.
- **Faces:** frog 2: cheerful, lids .25; crowd: mid-shout, then a 1 f stall.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the warm sun shaft behind him, slanting from the top left down the wall: hot rim on frog 2, glow, dust in the shaft
- **Colour:** THE SHAFT ('But' = the colour slam): one warm sun shaft falls across the cool wall onto frog 2 (17); wet ochre rock; the orange toes the hottest accent. (bake mood `tf_shaft_warm`)
- **Big poses (own drawings):** frog 2 close crouch 3/4 front-right, low; frog 2 foot-flag (hind leg straight out sideways)
- **Drawings:** NEW frog 2 close crouch 3/4 front-right from low: rest, look-up smile; NEW frog 2 foot-flag (key + 2 in-betweens); NEW the sun shaft on the wall (light pass)
- **Actors at the cut:** frog2 = crouch_34R; crowd = row_far_small
- **Swap drawings on beats:** frog2 -> look_up_smile (f1700); frog2 -> footflag (f1721)
- **Clear of band:** frog 2 y 520-1150; band mud.

### Shot 18  (1.72 s, frames 1769-1871)  PROFILE CLOSE ALONG THE WALL: the leap and the starfish splat

- **Idea:** Full commitment, zero altitude: he leaps and hits the wall face-first, flat as a starfish.
- **Who / view:** Side-on to the wall: at the cut frog 2 flies at the wall from the right, fully stretched, profile left; on the beat he is flat against it in a starfish pose, all four legs spread on the wet ochre earth, his face squashed sideways against it, one gold eye visible and wide.
- **Place:** pit (the wall in profile, a quarter of the way up). **Size / angle:** close: frog 2 480 px; eye level.
- **Bands:** top: The wall rising to the gold rim far above (y 210-500). | middle: frog 2 x 420, y 760 (480 px). | bottom: The wall foot and mud (y 1100-1290); band mud.
- **Faces:** frog 2: determined -> squashed, eye wide.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun behind the rim above the wall (top of frame): warm rim on his back; ochre bounce
- **Colour:** THE SHAFT ('But' = the colour slam): one warm sun shaft falls across the cool wall onto frog 2 (17); wet ochre rock; the orange toes the hottest accent. (bake mood `tf_wall_ochre`)
- **Big poses (own drawings):** frog 2 leap stretched, profile left; frog 2 starfish splat on the wall
- **Drawings:** NEW frog 2 leap stretched profile left; NEW frog 2 starfish splat (face squashed, profile); NEW the wall in profile, a quarter up (from A's layout)
- **Actors at the cut:** frog2 = leap_profileL
- **Swap drawings on beats:** frog2 -> splat_starfish (f1824)
- **Clear of band:** frog 2 y 540-980; band mud.

### Shot 19  (1.27 s, frames 1872-1947)  LOW FROM THE FLOOR UP THE WALL: he drops back toward us; the wet print above; the bullfrog peers over and nods

- **Idea:** He peels off and falls back, leaving a wet frog-shaped print on the wall; at the rim the bullfrog nods once: told you.
- **Who / view:** From the floor at the wall foot, looking up the wall: frog 2 falls toward us, his cream belly and dazed face toward the lens, legs loose; above him on the wall the wet frog-shaped print he left, dark and shiny; far up at the rim C1's big face peers over the edge looking down.
- **Place:** pit (the floor at the wall foot, looking up the wall). **Size / angle:** medium: frog 2 420 px falling; C1 at the rim 150 px; low (lens on the floor at the wall foot).
- **Bands:** top: The rim with C1's face peering over (y 210-400); the wet print on the wall (y 420-620). | middle: frog 2 x 540, y 820 (420 px), falling. | bottom: The wall foot and mud (y 1100-1290); band mud.
- **Faces:** frog 2: dazed; C1: smug.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sky behind C1 and the rim: rim on the falling frog's legs; the print shines
- **Colour:** THE SHAFT ('But' = the colour slam): one warm sun shaft falls across the cool wall onto frog 2 (17); wet ochre rock; the orange toes the hottest accent. (bake mood `tf_wall_ochre`)
- **Big poses (own drawings):** frog 2 falling back, belly to the lens, from below
- **Drawings:** NEW frog 2 falling back, belly and face toward the lens (from below); NEW wet frog-shaped print on the wall; NEW C1 peering over the rim, small, from below
- **Actors at the cut:** frog2 = fall_back_belly; c1 = peer_over_small
- **Swap drawings on beats:** c1 -> nod_told_you (f1910)
- **Clear of band:** frog 2 y 600-1040; band mud.

### Shot 20  (2.53 s, frames 1948-2099)  SIDE MEDIUM AT THE WALL FOOT: the launch, the skid in the drip, the flip

- **Idea:** He jumps again, slips on the drip from his own print and flips over backwards.
- **Who / view:** Side view at the foot of the wall: frog 2 crouched in a little puddle under the print's drip, three-quarter toward the wall with his face turned to the lens; on 'again' he pushes off (launch drawing); on 'slipped' his launch foot skids in the drip and his body tips back; on 'landed' he is mid-flip, belly up, legs flailing, dropping out of the frame bottom.
- **Place:** pit (the wall foot, side view). **Size / angle:** medium: frog 2 380 px; eye level (lens at the wall foot).
- **Bands:** top: The wall with the wet print and a drip line running down it (y 210-640). | middle: frog 2 x 560, y 900 (380 px). | bottom: Puddle and mud (y 1100-1290); band mud.
- **Faces:** frog 2: determined -> surprised.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the shaft behind the wall foot (top left): rim on the drip and his outline
- **Colour:** THE SHAFT ('But' = the colour slam): one warm sun shaft falls across the cool wall onto frog 2 (17); wet ochre rock; the orange toes the hottest accent. (bake mood `tf_wall_ochre`)
- **Big poses (own drawings):** frog 2 crouched in a puddle; frog 2 launch side; frog 2 skid and tip; frog 2 mid-flip belly up
- **Drawings:** NEW frog 2 crouch in puddle 3/4 face to lens; NEW frog 2 launch side; NEW frog 2 skid tip; NEW frog 2 mid-flip belly up; NEW drip line and puddle
- **Actors at the cut:** frog2 = crouch_puddle_34
- **Swap drawings on beats:** frog2 -> launch_side (f1968); frog2 -> skid_tip (f2011); frog2 -> flip_midair (f2057)
- **Clear of band:** frog 2 y 640-1100 (the flip leaves through y 1290 in 6 f; no face in the band while it passes: face turned up); band mud.

### Shot 21  (0.92 s, frames 2100-2154)  TOP-DOWN ON FROG 2 BELLY-UP IN THE MUD: the upside-down wave

- **Idea:** Landed on his back, he still waves at the crowd - upside down.
- **Who / view:** Straight down at the mud: frog 2 lies on his back, cream belly up, all four legs in the air, his head at the bottom of the frame so his face is upside down to us, smiling and looking up past us at the rim; on the beat one hind leg stretches sideways and the orange toes fan and circle.
- **Place:** pit (the floor, straight down). **Size / angle:** close: frog 2 540 px (50 %); top-down.
- **Bands:** top: Mud and his splash ring (y 210-520). | middle: frog 2's belly and legs x 540, y 820; his face x 540, y 1080. | bottom: Mud (y 1180-1290); band mud.
- **Faces:** frog 2: cheerful, upside down.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sky behind the camera's top edge reflected in the mud behind his head: rim on the belly and toes
- **Colour:** THE SHAFT ('But' = the colour slam): one warm sun shaft falls across the cool wall onto frog 2 (17); wet ochre rock; the orange toes the hottest accent. (bake mood `tf_wall_ochre`)
- **Big poses (own drawings):** frog 2 belly-up top-down; frog 2 belly-up foot-flag
- **Drawings:** NEW frog 2 belly-up top-down: rest, foot-flag
- **Actors at the cut:** frog2 = bellyup_topdown
- **Swap drawings on beats:** frog2 -> bellyup_footflag (f2116)
- **Clear of band:** frog 2 y 520-1180; band mud.

### Shot 25  (1.20 s, frames 2464-2535)  EXTREME CLOSE, LOW: the lock-in crouch, pupils to slits

- **Idea:** The noise peaks and he goes quiet and focused: a tight coiled crouch, chin down, pupils narrowing to slits.
- **Who / view:** Very close and low: frog 2's head and shoulders fill the frame three-quarter front-left, chin down, back legs coiled tight under him; the wall behind a dark cool blur with the crowd a pulsing red-gold blur far above; his gold eyes look up through flattened brows; on the beat the horizontal pupils narrow to slits and one glint lights in the near eye.
- **Place:** pit (the floor, the wall a dark blur behind). **Size / angle:** close: frog 2's head and shoulders 640 px (59 %); low (lens at his chin).
- **Bands:** top: The blurred crowd and sky far above (y 210-420). | middle: frog 2's eyes y 640, face x 520 (640 px wide). | bottom: His coiled shoulders and the mud (y 1000-1290); band mud.
- **Faces:** frog 2: locked in.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the blurred gold behind his head far up: one rim line on his crown; the eye glint
- **Colour:** 25 the DARKEST frame (cool shadow, one gold glint in his eye); 28 the BRIGHTEST and hottest (the sun disc white-gold on the rim line, haze, rays) = the main turn; 29 settling amber on the rim. (bake mood `tf_lockin_dark`)
- **Big poses (own drawings):** frog 2 lock-in crouch, extreme close, low
- **Drawings:** NEW frog 2 lock-in crouch close: eyes normal, slits + glint
- **Actors at the cut:** frog2 = lockin_crouch_34L
- **Swap drawings on beats:** frog2 -> lockin_slits (f2499)
- **Clear of band:** Face y 380-1000; band mud and shoulders.

### Shot 26  (2.27 s, frames 2536-2671)  WORM'S-EYE UP THE WALL: three jumps, each higher than the last

- **Idea:** He jumps harder, higher, again: each word puts him higher up the wall, the third high enough to see the faces at the top.
- **Who / view:** From the foot of the wall looking straight up it: the wall rises to the rim and the gold-red sky; frog 2 is seen from below as he springs, belly and face toward us, back legs trailing, front feet reaching; each beat is a new drawing of him at a new height on the wall (a third, a half, two-thirds), each one stretched further; at the third the crowd's faces show at the top edge, looking down.
- **Place:** pit (the wall from its foot, looking up). **Size / angle:** medium: frog 2 360 px at each height; worm's-eye (lens at the wall foot, looking up the wall).
- **Bands:** top: The rim and sky (y 210-420); the crowd's faces appear there on the third jump. | middle: frog 2 at y 1000 / 760 / 520 on the three beats. | bottom: The wall foot (y 1100-1290); band wall.
- **Faces:** frog 2: straining, determined.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sky behind the rim at the top of the wall: rim on his trailing legs
- **Colour:** 25 the DARKEST frame (cool shadow, one gold glint in his eye); 28 the BRIGHTEST and hottest (the sun disc white-gold on the rim line, haze, rays) = the main turn; 29 settling amber on the rim. (bake mood `tf_wall_climb`)
- **Big poses (own drawings):** frog 2 springing up the wall from below at three heights
- **Drawings:** NEW frog 2 jump up the wall seen from below (3 stretches); NEW frog 2 coiled seen from below
- **Actors at the cut:** frog2 = coil_below
- **Swap drawings on beats:** frog2 -> jump_h1 (f2557); frog2 -> jump_h2 (f2605); frog2 -> jump_h3 (f2628)
- **Clear of band:** frog 2 y 380-1180 across the beats; face never below y 1180; band wall.

### Shot 27  (1.32 s, frames 2672-2750)  LOW TELEPHOTO ON THE RIM ROW: every head tracks his arc up and down

- **Idea:** Again: every head in the crowd tips up and down in sync, following an arc we do not see, like a tennis crowd.
- **Who / view:** The long lens on the rim row as in 5, now in red-gold light with the sacs ballooned: every head tips up together (eyes up), then down together, following frog 2's arc off-screen below them; C2 on C1's head does it a beat late.
- **Place:** pit (the rim row from below, long lens). **Size / angle:** close: a tighter long lens than 5, C1's face 420 px, C4 and C3 cut by the frame edges; low (long lens).
- **Bands:** top: Red-gold sky (y 210-480). | middle: The row, faces y 560-780. | bottom: The wall below the lip (y 900-1290); band wall.
- **Faces:** all: annoyed, eyes tracking.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the red-gold sky behind the row: rims
- **Colour:** 25 the DARKEST frame (cool shadow, one gold glint in his eye); 28 the BRIGHTEST and hottest (the sun disc white-gold on the rim line, haze, rays) = the main turn; 29 settling amber on the rim. (bake mood `tf_rim_fire`)
- **Big poses (own drawings):** the row from below, heads up / down
- **Drawings:** NEW crowd row long-lens, red light: heads up, heads down (balloon sacs)
- **Actors at the cut:** crowd = row_balloon_tele
- **Swap drawings on beats:** crowd -> head_track (f2700)
- **Clear of band:** Faces y 520-820; band wall.

### Shot 28  (1.77 s, frames 2751-2856)  LOW ANGLE INTO THE SUN: his silhouette crosses the sun disc on the rim line in one slow arc

- **Idea:** A tiny frog's last jump, shot like an epic: his stretched silhouette crosses the sun just as it sits on the rim, and every head at the rim tilts back.
- **Who / view:** From the bottom looking up the wall into the low sun: the sun disc sits exactly on the rim line, white-gold, with rays and haze; the crowd's silhouettes line the rim either side, rimmed in gold. At the cut frog 2's head and shoulders rise at the bottom edge, three-quarter front-left, face up and lit gold; on the beat he leaves and his stretched silhouette crosses the disc in a slow arc, his profile face and the eye readable in the rim light.
- **Place:** sky (the sun on the rim line, from the wall foot). **Size / angle:** medium: frog 2 420 px against a sun disc 520 px; low (lens at the wall foot, looking up into the sun).
- **Bands:** top: The sun disc on the rim line x 560, y 520 (520 px), rays. | middle: The silhouette's arc x 300 -> 760, y 700 -> 460. | bottom: frog 2's head at the cut x 480, y 1120; the wall foot; band wall.
- **Faces:** frog 2: calm focus; crowd: heads tilting back (silhouettes with rim-lit faces).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun disc itself behind him on the rim line: full silhouette with a gold rim, rays, haze; at the cut his face lit gold from the front-top
- **Colour:** 25 the DARKEST frame (cool shadow, one gold glint in his eye); 28 the BRIGHTEST and hottest (the sun disc white-gold on the rim line, haze, rays) = the main turn; 29 settling amber on the rim. (bake mood `tf_sun_disc`)
- **Big poses (own drawings):** frog 2 head up, lit gold, at the bottom edge; frog 2 stretched silhouette in flight
- **Drawings:** NEW frog 2 head-up lit from the sun (bottom edge); NEW frog 2 stretched flight silhouette with rim light and readable profile; NEW sun disc on the rim line with rays, crowd silhouettes along the rim
- **Actors at the cut:** frog2 = head_up_lit_34L; crowd = rim_silhouettes
- **Swap drawings on beats:** frog2 -> silhouette_stretch (f2812); crowd -> heads_back (f2812)
- **Clear of band:** Sun y 260-780; frog 2's face y 1040-1200 at the cut (above the band); band wall.

### Shot 29  (1.88 s, frames 2857-2969)  EYE LEVEL ALONG THE RIM: he lands between the bullfrog and the dart frog and goes dead still

- **Idea:** He lands on the rim between his loudest hecklers and settles dead still: chin up, lids half, a breeze in the grass - unbothered.
- **Who / view:** On the rim at the crowd's height, the low sun behind them all: at the cut a gap between C1 and C4 with their heads tilted up and back, still following the arc; on 'out' frog 2 lands in the gap (one landing drawing, squash) and settles three-quarter front-right, chin up, lids half, perfectly still; the grass bends in a breeze, a drop slides off his orange toe; the crowd's mouths hang open, sacs still ballooned.
- **Place:** rim (on the ledge, at the crowd's height). **Size / angle:** medium: frog 2 430 px between C1 (380 px, left) and C4 (150 px, right); eye level (on the rim).
- **Bands:** top: The amber sky and the forest edge behind (y 210-520). | middle: frog 2 x 540, y 760; C1 x 220, y 760; C4 x 860, y 820. | bottom: The moss of the rim (y 1000-1290); band moss.
- **Faces:** frog 2: unbothered calm; C1, C4: mouths open.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the low amber sun behind the forest edge behind them: rims on all three; warm bounce on frog 2's face
- **Colour:** 25 the DARKEST frame (cool shadow, one gold glint in his eye); 28 the BRIGHTEST and hottest (the sun disc white-gold on the rim line, haze, rays) = the main turn; 29 settling amber on the rim. (bake mood `tf_rim_amber`)
- **Big poses (own drawings):** frog 2 landing on the rim; frog 2 still on the rim, chin up
- **Drawings:** NEW frog 2 landing squash on the rim; NEW frog 2 still, chin up, lids half (3/4 front-right); NEW C1 and C4 heads back, mouths open (eye level); NEW the rim at eye level, amber
- **Actors at the cut:** frog2 = offscreen_above; c1 = heads_back_openmouth; c4 = heads_back_openmouth
- **Swap drawings on beats:** frog2 -> land_still_aura (f2885)
- **Clear of band:** Frogs y 560-1000; band moss.

## Batch C: Artist C - the fall in the forest (1-3), the rim after the escape and the reveal (30-38), the moral with people at dawn (42-47) and the end card; build/cast_C.py

**Sets:** the forest floor at golden hour from fern height (1, 2) and the pit mouth top-down (3) from A's rim spec; the rim at afterglow (30-36) and the memory views of the pit (37-38) from A's layout; the people's pit at dawn (42-46) with A's wall material at person scale; the fern-height rim at sunrise (47 = 1's camera); the end card (scenelib default).

**Cast and props to build:** build/cast_C.py: the oak leaf (2, 3; B imports it for 16); the four people (climber: ball head, ball hands, green jacket, orange band and shoes; big man; woman; grey man) - models, faces, lean-over, climb, rise-out; the people's pit at dawn; the forest floor at fern height; frog 2's sincere drawings 31-38 and 47, frog 1 in 1-3 (on A's model).

**Model work counted in this batch's load:** NEW people's pit wall material at person scale (from A's earth)

### Shot 1  (2.58 s, frames 0-154)  LOW TRACKING SHOT AT FERN HEIGHT: two frogs mid-hop in sync, the pit's black lip already in the moss at the right

- **Idea:** Two frogs hop through a golden forest in perfect sync, toward a black edge in the moss that the narrator has not mentioned yet.
- **Who / view:** From fern height: frog 2 nearer, three-quarter front-right, mid-hop: back legs fully extended behind, front feet reaching forward and down, orange webbed toes spread, cream belly lit by the moss bounce, the brown mask stripe running from the gold eye over the round tympanum; frog 1 a step behind on the left in the SAME hop drawing in phase, grey toes, heavy lids. Fern fronds cross the near foreground at the left and right edges, soft. The moss runs to a clean black lip at the right edge.
- **Place:** forest (fern height, golden hour). **Size / angle:** close two-shot in depth: frog 2 near right 520 px wide (48 %), frog 1 behind left 340 px; low (lens 10 cm off the moss).
- **Bands:** top: The sun disc low behind the fern stems top left (x 260, y 330); shafts slant down through the stems (y 210-600). | middle: frog 2 x 640, y 820 (520 px wide); frog 1 x 330, y 760 (340 px). | bottom: Moss and leaf litter (y 1000-1290); at the right edge the moss stops at the black lip (x 900-1080, y 980-1200); the band holds moss only.
- **Faces:** frog 2: bright, lids .25, corners up; frog 1: content, heavy lids.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the low gold sun behind the fern stems top left: rim on both frogs' backs and toes, rays through the stems, haze; warm bounce off the moss on the bellies
- **Colour:** FOREST GOLDEN HOUR: the low amber sun behind the fern stems top left, warm gold-green moss, long violet shadows; the pit's mouth a black-umber hole (3). (bake mood `tf_forest_gold`)
- **Big poses (own drawings):** frog 2 hop extended, 3/4 front-right; frog 2 landing squash; frog 1 hop extended; frog 1 landing squash
- **Drawings:** NEW frog 2 hop extended 3/4 front-right (from A's model); NEW frog 2 landing squash; NEW frog 1 hop extended 3/4 front-right; NEW frog 1 landing squash; NEW forest floor at fern height, golden hour (moss, litter, fern stems, the pit lip at the right)
- **Actors at the cut:** frog2 = hop_34R; frog1 = hop_34R
- **Swap drawings on beats:** frog2 -> land_34R (f58); frog1 -> land_34R (f58); frog2 -> hop_34R (f104); frog1 -> hop_34R (f104)
- **Clear of band:** Frogs y 560-1060; fern tips y 1100-1290 at the edges only; band moss.

### Shot 2  (1.62 s, frames 155-251)  PROFILE AT THE LIP: both hang in mid-air over the black, legs still extended (cartoon hang-time)

- **Idea:** The ground ends mid-hop and physics waits for them to notice: they hang over the black, look down, then look at each other.
- **Who / view:** Side view along the moss to a clean black edge at mid-frame: both frogs hang in the air past the edge in their hop drawings, legs still extended as if the ground were there; below them the dark mouth of the pit; frog 2 nearer, his profile turned three-quarter to the lens so both gold eyes read; frog 1 behind him, a little higher; one oak leaf hangs in the air with them.
- **Place:** forest (the pit's lip, side view). **Size / angle:** medium two in depth: frog 2 near 440 px (41 %), frog 1 behind 360 px; eye level (lens at the lip).
- **Bands:** top: Warm haze between the fern stems; the sun's glow upper left (y 210-500). | middle: frog 2 x 600, y 760; frog 1 x 420, y 680; the leaf x 760, y 600. | bottom: The black pit mouth under them (y 950-1290) and the moss edge at the left; band dark earth only.
- **Faces:** frog 2: small shrug-smile; frog 1: wide eyes (beat 2).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun behind them across the lip (upper left): gold rim on both outlines and the leaf, haze over the black
- **Colour:** FOREST GOLDEN HOUR: the low amber sun behind the fern stems top left, warm gold-green moss, long violet shadows; the pit's mouth a black-umber hole (3). (bake mood `tf_forest_gold`)
- **Big poses (own drawings):** frog 2 hanging in mid-air, legs extended, profile right; frog 1 hanging, three-quarter
- **Drawings:** NEW frog 2 hang-time profile right: look down, shrug-smile; NEW frog 1 hang-time: look down, wide eyes; NEW the pit lip from the side at golden hour; NEW oak leaf (3 tumbles)
- **Actors at the cut:** frog2 = hang_profileR; frog1 = hang_34R; leaf = hang
- **Swap drawings on beats:** frog2 -> hang_lookdown (f188); frog1 -> hang_lookdown (f188); frog2 -> hang_shrug (f228); frog1 -> hang_wide (f228)
- **Clear of band:** Frogs y 560-960; band black pit only.

### Shot 3  (1.17 s, frames 252-321)  TOP-DOWN INTO THE PIT: two small frogs fall away into a dark ring, looking up at us

- **Idea:** From straight above, the pit is a dark well in the golden moss and the two frogs drop away into it, faces up, a leaf spiralling after them.
- **Who / view:** Straight down: the round mouth of the pit fills the frame, its rim of gold moss and fern tips at the edges, the walls falling away into blue-black; the two frogs are flat star shapes seen from above, legs splayed, their eyes (which sit on top of a frog's head) wide and looking up at us, getting smaller as they fall; the oak leaf spirals after them.
- **Place:** forest (straight down into the pit mouth). **Size / angle:** wide: the pit mouth 900 px across, frog 2 160 px, frog 1 140 px; top-down.
- **Bands:** top: Golden moss and fern tips around the rim (y 210-420). | middle: The shaft narrowing into dark; frog 2 x 560, y 760 shrinking to y 900; frog 1 x 470, y 820. | bottom: The far rim's moss (y 1300-1700) - the band falls on dark wall and moss only.
- **Faces:** frog 2: surprised, still half-smiling; frog 1: alarmed.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun behind the camera's top edge, low: gold on the rim moss; the shaft lit only at its top, the frogs rim-lit on their backs
- **Colour:** FOREST GOLDEN HOUR: the low amber sun behind the fern stems top left, warm gold-green moss, long violet shadows; the pit's mouth a black-umber hole (3). (bake mood `tf_pit_mouth`)
- **Big poses (own drawings):** frog 2 falling, seen from above; frog 1 falling, seen from above
- **Drawings:** NEW frog 2 falling top-down (eyes up); NEW frog 1 falling top-down; NEW pit mouth top-down at golden hour (from A's pit layout)
- **Actors at the cut:** frog2 = fall_topdown; frog1 = fall_topdown; leaf = spiral
- **Clear of band:** Frogs y 620-980 (scaling down); band on wall and far moss.

### Shot 30  (1.88 s, frames 2970-3082)  PROFILE ALONG THE ROW: every sac deflates at once

- **Idea:** Their volume knobs were their throats: every sac deflates on the same frame and the bullfrog's hangs like an empty bag.
- **Who / view:** Along the rim in the afterglow: C1 nearest, in profile facing right with his face turned a little to us, his ballooned sac under his chin; behind him the row recedes along the ledge (C2 on his head, C4, C3, C5), every sac still ballooned; on the beat they all deflate together, C4 drops back onto his feet, C1's sac hangs like an empty bag, C2's mouth stays open.
- **Place:** rim (along the ledge, the row in profile receding). **Size / angle:** close: C1 nearest in profile 520 px, the row receding behind him; eye level.
- **Bands:** top: Peach-lilac sky (y 210-460). | middle: C1's profile x 520, y 720 (520 px); the row behind y 600-700. | bottom: The moss (y 980-1290); band moss.
- **Faces:** C1: stunned; C2: mouth open.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the afterglow behind the row (peach): soft rims on the profiles
- **Colour:** AFTERGLOW: the sun just under the trees, peach and lilac, low contrast, quiet. (bake mood `tf_afterglow`)
- **Big poses (own drawings):** C1 profile right with ballooned and empty sac; the row in profile
- **Drawings:** NEW C1 profile right: balloon, empty bag; NEW the row in profile receding (balloon, deflated)
- **Actors at the cut:** c1 = profileR_balloon; crowd = row_profile_balloon
- **Swap drawings on beats:** crowd -> deflate (f3020); c1 -> empty_bag (f3020)
- **Clear of band:** C1 y 460-1000; band moss.

### Shot 31  (1.65 s, frames 3083-3181)  LOW THREE-QUARTER, TWO IN DEPTH: frog 2 near, the bullfrog behind; the wave at point-blank; the latecomer's double take

- **Idea:** He thanks them again, at point-blank: nobody waves back, and the latecomer finally looks into the pit - which is empty.
- **Who / view:** Low on the rim: frog 2 near and big on the right, three-quarter front-left, turned toward C1 who crouches behind on the left, smaller, mouth still open, empty sac hanging; on the beat frog 2 stretches a hind leg sideways and foot-flags at him, smiling; C1 does not move; then C6 hops in behind between them, looks down into the pit, at frog 2, back at the pit.
- **Place:** rim (on the ledge). **Size / angle:** close: frog 2 near right 520 px (48 %); C1 behind left 340 px; C6 enters behind 160 px; low.
- **Bands:** top: Afterglow sky and the forest edge (y 210-480). | middle: frog 2 x 680, y 800; C1 x 300, y 720; C6 x 480, y 640. | bottom: Moss (y 1050-1290); frog 2's flagged leg x 900-1020, y 980-1120; band moss.
- **Faces:** frog 2: friendly; C1: frozen; C6: double take.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the afterglow behind C1 and C6: rims; frog 2 lit by warm bounce
- **Colour:** AFTERGLOW: the sun just under the trees, peach and lilac, low contrast, quiet. (bake mood `tf_afterglow`)
- **Big poses (own drawings):** frog 2 close on the rim 3/4 front-left: rest, foot-flag; C1 frozen with an empty sac; C6 double take (3)
- **Drawings:** NEW frog 2 close on the rim 3/4 front-left: rest, foot-flag; NEW C1 behind, frozen, empty sac; NEW C6 hop-in and double take (3 looks)
- **Actors at the cut:** frog2 = crouch_34L_rim; c1 = frozen_empty_sac; c6 = offscreen_left
- **Swap drawings on beats:** frog2 -> footflag_34L (f3123); c6 -> double_take (f3151)
- **Clear of band:** Frogs y 520-1120; band moss.

### Shot 32  (1.50 s, frames 3182-3271)  CLOSE ON THE BULLFROG, SLIGHTLY HIGH: the question asked straight

- **Idea:** The top comment, for once, just asks: 'How did you do that?' - curious, not angry.
- **Who / view:** Slightly above him on the rim: C1's big olive-brown head three-quarter front-right, the empty sac soft under his chin, eyes fully open for the first time (no half lids), brows up; on the beat he leans in a little toward frog 2 off-screen right.
- **Place:** rim (on the ledge). **Size / angle:** close: C1 560 px; high (slight, lens above his eye line).
- **Bands:** top: Lilac sky and fern tips (y 210-460). | middle: C1's face x 480, y 760 (560 px). | bottom: Moss (y 1060-1290); band moss.
- **Faces:** C1: curious.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lilac afterglow behind C1: soft rim on the jowls
- **Colour:** AFTERGLOW: the sun just under the trees, peach and lilac, low contrast, quiet. (bake mood `tf_afterglow`)
- **Big poses (own drawings):** C1 close, eyes open, three-quarter front-right
- **Drawings:** NEW C1 close eyes open: rest, lean in curious
- **Actors at the cut:** c1 = open_eyes_34R
- **Swap drawings on beats:** c1 -> lean_curious (f3233)
- **Clear of band:** C1 y 480-1040; band moss.

### Shot 33  (1.43 s, frames 3272-3357)  LOW CLOSE ON FROG 2: the crowd's faces lean in from the top edge

- **Idea:** 'Didn't you hear us?' - the crowd's faces lean in round him from the top edge, curious, and he looks up at them, calm.
- **Who / view:** Low and close: frog 2 three-quarter front-left fills the middle, calm, eyes up on the faces above him; on the beat the crowd's faces lean in from the top edge and the right edge (C3, C1 with C2, C4), curious, close.
- **Place:** rim (on the ledge). **Size / angle:** close: frog 2 540 px (50 %); heads 200-260 px at the top edge; low.
- **Bands:** top: The crowd's faces leaning in (y 210-480) against the lilac sky. | middle: frog 2's face x 500, y 780 (540 px). | bottom: Moss (y 1060-1290); band moss.
- **Faces:** frog 2: calm, attentive, eyes on their faces; crowd: curious.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lilac sky behind the heads above: rims; frog 2 lit softly from the front
- **Colour:** AFTERGLOW: the sun just under the trees, peach and lilac, low contrast, quiet. (bake mood `tf_afterglow`)
- **Big poses (own drawings):** frog 2 close calm look up 3/4 front-left; crowd faces leaning in from the top
- **Drawings:** NEW frog 2 close calm look up 3/4 front-left (low); NEW crowd faces leaning in from above, curious (C3, C1+C2, C4)
- **Actors at the cut:** frog2 = calm_up_34L; crowd = offscreen_top
- **Swap drawings on beats:** crowd -> lean_in_curious (f3294)
- **Clear of band:** Heads y 210-480; frog 2 y 520-1060; band moss.

### Shot 34  (1.68 s, frames 3358-3458)  EYE-LEVEL THREE-QUARTER CLOSE: the warm smile

- **Idea:** He just smiles: slow and warm.
- **Who / view:** At his own height on the rim, close: frog 2 three-quarter front-right, the rose-gold afterglow behind his head as a soft halo and a rim on his outline, the brown mask stripe and the round tympanum behind his eye clear in the soft light; on the beat a slow warm smile, lids softening.
- **Place:** rim (on the ledge, the glow behind him). **Size / angle:** close: frog 2 600 px (56 %); eye level.
- **Bands:** top: The rose-gold glow and soft forest (y 210-520). | middle: frog 2's face x 540, y 760 (600 px). | bottom: Moss (y 1060-1290); band moss.
- **Faces:** frog 2: warm smile.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the rose-gold glow behind his head: a soft halo rim, warm front fill
- **Colour:** ROSE-GOLD CLOSE: a soft warm glow behind frog 2's head (34-36); 37-38 MEMORY: hazy soft gold; 39 the frame of 11 re-lit COLD blue-grey; 40 his face in the same cold; 41 the frame of 11 re-lit STADIUM GOLD. (bake mood `tf_reveal_rose`)
- **Big poses (own drawings):** frog 2 close 3/4 front-right, eye level
- **Drawings:** NEW frog 2 close 3/4 front-right: calm, warm smile
- **Actors at the cut:** frog2 = calm_34R
- **Swap drawings on beats:** frog2 -> smile_warm (f3400)
- **Clear of band:** frog 2 y 440-1060; band moss.

### Shot 35  (1.83 s, frames 3459-3568)  LOW PROFILE CLOSE: his front foot rests on his eardrum

- **Idea:** He lifts a front foot and rests it gently on his round eardrum, behind his eye.
- **Who / view:** Close, a little low: frog 2's head in near profile facing left, turned a little to us so both eyes show; the round tympanum behind his eye is large and clear, the brown mask stripe running over it; at the cut his near front foot is lifting; on the beat the round toe pads rest gently on the tympanum - a touch, not a tap.
- **Place:** rim (on the ledge). **Size / angle:** close: frog 2's head 620 px (57 %); low (slight).
- **Bands:** top: Rose-gold glow (y 210-480). | middle: frog 2's head x 520, y 760 (620 px); the tympanum x 600, y 700. | bottom: His shoulder and the moss (y 1060-1290); band moss.
- **Faces:** frog 2: gentle smile.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the rose-gold glow behind his head: rim on the profile and the toe pads
- **Colour:** ROSE-GOLD CLOSE: a soft warm glow behind frog 2's head (34-36); 37-38 MEMORY: hazy soft gold; 39 the frame of 11 re-lit COLD blue-grey; 40 his face in the same cold; 41 the frame of 11 re-lit STADIUM GOLD. (bake mood `tf_reveal_rose`)
- **Big poses (own drawings):** frog 2 close profile left: foot lifting, foot on tympanum
- **Drawings:** NEW frog 2 close profile left: foot lifting, foot on the tympanum
- **Actors at the cut:** frog2 = profileL_foot_lifting
- **Swap drawings on beats:** frog2 -> foot_to_tympanum (f3497)
- **Clear of band:** Head y 420-1080; foot y 620-780; band moss.

### Shot 36  (1.53 s, frames 3569-3660)  SLIGHTLY HIGH THREE-QUARTER: a small warm head shake; behind him the glass frog's pity turns to wonder

- **Idea:** He was deaf: a small, warm shake of the head, still smiling; behind him the glass frog's fake pity turns into wonder.
- **Who / view:** A little above him, close: frog 2 three-quarter front-left, face up toward us, smiling, the glow behind and around him; behind him C3 the glass frog sits softer and smaller, his head no longer tilted; on the beat frog 2 makes a small warm shake of the head (a real deaf person's 'I can't hear'), and C3's brows lift from pity to wonder.
- **Place:** rim (on the ledge, C3 behind). **Size / angle:** close: frog 2 560 px (52 %); C3 behind 260 px, soft; high (slight).
- **Bands:** top: Glow and soft forest (y 210-480); C3 x 820, y 520. | middle: frog 2's face x 460, y 780 (560 px). | bottom: Moss (y 1060-1290); band moss.
- **Faces:** frog 2: warm, open; C3: wonder.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the rose-gold glow behind him: rim; C3 glowing behind
- **Colour:** ROSE-GOLD CLOSE: a soft warm glow behind frog 2's head (34-36); 37-38 MEMORY: hazy soft gold; 39 the frame of 11 re-lit COLD blue-grey; 40 his face in the same cold; 41 the frame of 11 re-lit STADIUM GOLD. (bake mood `tf_reveal_rose`)
- **Big poses (own drawings):** frog 2 close from slightly high, face up 3/4 front-left
- **Drawings:** NEW frog 2 close from slightly high: face up, warm head shake (2); NEW C3 soft behind: wonder
- **Actors at the cut:** frog2 = face_up_34L; c3 = soft_behind
- **Swap drawings on beats:** frog2 -> head_shake_warm (f3597); c3 -> wonder (f3597)
- **Clear of band:** frog 2 y 500-1060; C3 y 420-620; band moss.

### Shot 37  (1.57 s, frames 3661-3754)  WORM'S-EYE FROM THE PIT FLOOR (memory): the row as he saw it, mid-shout; the light sweeps across

- **Idea:** All that time: back at the bottom, he looks up smiling at a row of open mouths and swollen throats, while the sun slides across the wall.
- **Who / view:** As in 4, from the mud looking up, but soft and hazy like a memory: frog 2 lower right, three-quarter front-left, chin up, smiling; up at the rim the whole row mid-shout, mouths wide, sacs swollen, frozen in a silent picture; a soft shaft of gold light slides slowly across the wall behind him.
- **Place:** pit (the floor, memory). **Size / angle:** wide ring with a near frog: frog 2 lower right 430 px (40 %); the row 140-220 px at the rim; worm's-eye.
- **Bands:** top: The rim row mid-shout (y 210-560). | middle: The walls, the moving light (y 560-1000). | bottom: frog 2 x 760, y 1040; band mud.
- **Faces:** frog 2: smiling up; crowd: shouting (silent picture).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the memory gold behind the row at the top: soft rims; the moving shaft
- **Colour:** ROSE-GOLD CLOSE: a soft warm glow behind frog 2's head (34-36); 37-38 MEMORY: hazy soft gold; 39 the frame of 11 re-lit COLD blue-grey; 40 his face in the same cold; 41 the frame of 11 re-lit STADIUM GOLD. (bake mood `tf_memory_gold`)
- **Big poses (own drawings):** frog 2 sitting, chin up, smiling, from below
- **Drawings:** NEW frog 2 sit look-up smiling 3/4 front-left from below (memory); REUSE the pit from the floor (4); NEW the row mid-shout from below, soft (memory)
- **Actors at the cut:** frog2 = sit_lookup_smile_34L; crowd = row_shout_memory
- **Clear of band:** Row y 210-560; frog 2 y 860-1180; band mud.

### Shot 38  (1.48 s, frames 3755-3843)  HIGH FROM THE RIM, DOWN AT HIM (memory): his face shining up

- **Idea:** He thought they were cheering for him: his face, looking up at them, shines.
- **Who / view:** From where the crowd was, looking down: frog 2 close, three-quarter front, face up to us, framed by the soft wall and mud, gold memory haze; his eyes shine and his smile widens on the beat; nobody else in frame - we are the crowd he is smiling at.
- **Place:** pit (from the rim, looking down at him, memory). **Size / angle:** close: frog 2 500 px (46 %); high (the crowd's view down at him).
- **Bands:** top: The wall falling to him, soft (y 210-480). | middle: frog 2's face x 540, y 760 (500 px). | bottom: Mud (y 1060-1290); band mud.
- **Faces:** frog 2: delighted.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the gold haze behind the camera reflected in the wall behind him: soft rim on his face
- **Colour:** ROSE-GOLD CLOSE: a soft warm glow behind frog 2's head (34-36); 37-38 MEMORY: hazy soft gold; 39 the frame of 11 re-lit COLD blue-grey; 40 his face in the same cold; 41 the frame of 11 re-lit STADIUM GOLD. (bake mood `tf_memory_gold`)
- **Big poses (own drawings):** frog 2 close from high, face up
- **Drawings:** NEW frog 2 close from high: face up, smile shine
- **Actors at the cut:** frog2 = face_up_34
- **Swap drawings on beats:** frog2 -> smile_shine (f3772)
- **Clear of band:** frog 2 y 500-1040; band mud.

### Shot 42  (2.67 s, frames 4099-4258)  WORM'S-EYE FROM BESIDE THE CLIMBER: three people lean over the rim of her pit

- **Idea:** There will always be people at the edge of your pit: from the bottom of a person's pit at dawn, three faces lean over the rim.
- **Who / view:** From the bottom of a deep earthen pit at dawn (the same wet ochre-teal earth, at a person's scale): the climber in the lower right, ball head three-quarter front-left, chin up, leaf-green jacket collar, the orange band in her hair; the walls converge to a pale dawn sky; on the beats the three lean over the rim one by one: the big bald man in olive-brown, the woman in the pale lime cardigan, the grey-haired man in grey.
- **Place:** people's pit (the floor, looking up). **Size / angle:** medium: the climber's head and shoulders 520 px lower right; the three heads 200-260 px at the rim; worm's-eye.
- **Bands:** top: The pale dawn ring and the three faces arriving (y 210-620). | middle: The walls converging (y 620-1000). | bottom: The climber's head x 760, y 1040; shoulders to y 1250; band earth.
- **Faces:** climber: tired, looking up; the three: certain.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the pale dawn sky behind the three at the rim: cool rims; the climber lit by sky bounce
- **Colour:** DAWN AT THE PEOPLE'S PIT: blue-violet cold below, the three at the rim cool shapes against a pale sky (42-44); the first sunrise line on the wall (45-46); 47 SUNRISE GOLD over the rim, the warmest frame since 28 (rhymes frame 1's gold). (bake mood `tf_dawn_blue`)
- **Big poses (own drawings):** climber at the bottom, chin up, from below; three people leaning over a rim, from below
- **Drawings:** NEW the climber (ball head, ball hands, green jacket, orange band and shoes): model + look up from below; NEW the big man, the woman, the grey man: models + lean over from below; NEW the people's pit at dawn from the floor (A's earth at person scale)
- **Actors at the cut:** climber = lookup_34L; man = offscreen_top; woman = offscreen_top; grey = offscreen_top
- **Swap drawings on beats:** man -> lean_over (f4157); woman -> lean_over (f4195); grey -> lean_over (f4195)
- **Clear of band:** Faces y 260-620; climber's face y 860-1160, shoulders to y 1250; band earth.

### Shot 43  (1.62 s, frames 4259-4355)  LOW CLOSE ON THE BIG MAN at the rim, chin on his crossed forearms

- **Idea:** 'Too deep': the big man says it slowly, chin on his arms at the rim.
- **Who / view:** From just below the rim: the big bald man lies forward on the grass at the edge, chin resting on his crossed forearms, olive-brown jumper, heavy jowls, eyes half shut, looking down into the pit; the pale dawn sky behind him.
- **Place:** people's pit (the rim from just below). **Size / angle:** close: his head 500 px; low.
- **Bands:** top: Dawn sky (y 210-440). | middle: His face x 520, y 740 (500 px); forearms y 900. | bottom: The rim's grass and the earth wall (y 1000-1290); band earth.
- **Faces:** big man: certain, bored.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the dawn sky behind him: cool rim on the head and the jumper
- **Colour:** DAWN AT THE PEOPLE'S PIT: blue-violet cold below, the three at the rim cool shapes against a pale sky (42-44); the first sunrise line on the wall (45-46); 47 SUNRISE GOLD over the rim, the warmest frame since 28 (rhymes frame 1's gold). (bake mood `tf_dawn_blue`)
- **Big poses (own drawings):** big man lying forward at the rim, chin on forearms
- **Drawings:** NEW big man close at the rim: chin on forearms, slow say
- **Actors at the cut:** man = chin_on_arms_34R
- **Swap drawings on beats:** man -> slow_say (f4314)
- **Clear of band:** Head y 500-980; arms y 880-1000; band earth.

### Shot 44  (1.93 s, frames 4356-4471)  EYE LEVEL ALONG THE RIM IN DEPTH: the woman near with her head tilted; the grey man behind shakes his head

- **Idea:** 'Too hard' - the woman's pitying tilt; 'too late' - the grey man's slow head shake behind her.
- **Who / view:** Along the rim at their height: the woman near on the left, kneeling at the edge in her pale lime cardigan, hair in a low knot, head tilted, pity brows, looking down; further along the rim on the right the grey-haired man with a grey moustache in a grey coat, smaller, eyes shut, shaking his head on the beat.
- **Place:** people's pit (along the rim). **Size / angle:** close: the woman near left 480 px; the grey man behind right 300 px; eye level.
- **Bands:** top: Dawn sky (y 210-460). | middle: The woman x 340, y 760 (480 px); the grey man x 780, y 640 (300 px). | bottom: The rim's grass (y 1000-1290); band grass.
- **Faces:** woman: pity; grey man: weary, eyes shut.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the dawn sky behind the two: cool rims
- **Colour:** DAWN AT THE PEOPLE'S PIT: blue-violet cold below, the three at the rim cool shapes against a pale sky (42-44); the first sunrise line on the wall (45-46); 47 SUNRISE GOLD over the rim, the warmest frame since 28 (rhymes frame 1's gold). (bake mood `tf_dawn_blue`)
- **Big poses (own drawings):** woman kneeling at the rim, head tilted; grey man at the rim, head shake
- **Drawings:** NEW woman at the rim: tilt pity; NEW grey man at the rim: eyes shut, shake (2)
- **Actors at the cut:** woman = tilt_pity_34R; grey = eyes_shut_34L
- **Swap drawings on beats:** grey -> shake_head (f4422)
- **Clear of band:** Faces y 480-1000; band grass.

### Shot 45  (2.67 s, frames 4472-4631)  LOW PROFILE CLOSE ON THE CLIMBER AT THE WALL: she turns from the voices to the wall

- **Idea:** Not every voice deserves your ears: she looks away from the rim, down to the wall in front of her, and puts both hands on it.
- **Who / view:** Close at the wall: the climber in near profile facing the wall on the left, at the cut her face turned up three-quarter toward the rim where the voices are (soft shapes at the top edge, mouths still moving); on the first beat her eyes come down from the rim to the wall; on the second both ball hands go flat on the earth: the first hold. The first line of sunrise touches the top of the wall.
- **Place:** people's pit (the wall, side view). **Size / angle:** close: her head and shoulders 560 px; low (slight).
- **Bands:** top: The rim with the three soft shapes and the first sunrise line (y 210-460). | middle: Her face x 600, y 760 (560 px). | bottom: Her shoulders and the wall (y 1000-1290); her ball hands at y 860-980; band wall.
- **Faces:** climber: resolve.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the first sunrise line on the wall behind her at the top: a warm rim starting on her hair
- **Colour:** DAWN AT THE PEOPLE'S PIT: blue-violet cold below, the three at the rim cool shapes against a pale sky (42-44); the first sunrise line on the wall (45-46); 47 SUNRISE GOLD over the rim, the warmest frame since 28 (rhymes frame 1's gold). (bake mood `tf_dawn_line`)
- **Big poses (own drawings):** climber close at the wall in profile: face up, eyes to wall, hands on wall
- **Drawings:** NEW climber close profile left at the wall: face up, eyes down, both ball hands on the wall
- **Actors at the cut:** climber = profileL_face_up
- **Swap drawings on beats:** climber -> eyes_to_wall (f4512); climber -> hands_on_wall (f4579)
- **Clear of band:** Face y 480-1000; hands y 860-980; band wall.

### Shot 46  (2.43 s, frames 4632-4777)  HIGH FROM THE RIM, DOWN THE WALL: she climbs toward us; the sunrise line slides down to her face

- **Idea:** The day you stop listening to the wrong ones: she climbs toward us, and the first sun slides down the wall onto her face.
- **Who / view:** From the top of the wall looking down it: the climber halfway up, three-quarter front, face up toward us, ball hands on holds above her head, a green-jacketed shoulder and an orange shoe on a root below; the pit floor dark far below; the three people are beside the camera, out of frame, only their long dawn shadows falling across the top of the wall; on 'wrong' the sunrise line slides down onto her face.
- **Place:** people's pit (from the rim, down the wall). **Size / angle:** medium: the climber 460 px, climbing toward the lens; high (top of the wall, looking down).
- **Bands:** top: The long shadows of the three across the top of the wall, the sunrise line (y 210-460). | middle: Her face x 540, y 720 (460 px figure). | bottom: The wall falling to the dark floor (y 1000-1290); her shoe y 1180; band wall.
- **Faces:** climber: determined.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sunrise behind the rim (top): the warm line sliding down to her; cool below
- **Colour:** DAWN AT THE PEOPLE'S PIT: blue-violet cold below, the three at the rim cool shapes against a pale sky (42-44); the first sunrise line on the wall (45-46); 47 SUNRISE GOLD over the rim, the warmest frame since 28 (rhymes frame 1's gold). (bake mood `tf_dawn_line`)
- **Big poses (own drawings):** climber climbing toward the lens from high (2 holds)
- **Drawings:** NEW climber climbing from high: hold 1, hold 2; NEW long dawn shadows of three people across the wall top
- **Actors at the cut:** climber = climb_1_34
- **Swap drawings on beats:** climber -> climb_2 (f4665)
- **Clear of band:** Face y 520-860; band wall.

### Shot 47  (2.12 s, frames 4778-4904)  LOW AT FERN HEIGHT ON THE RIM (frame 1's camera): she rises over the edge into the sunrise; frog 2 small and still on the rim, watching

- **Idea:** The day you climb out: she rises over the rim into the sunrise, and on the moss beside her, small and still, frog 2 watches.
- **Who / view:** From fern height on the rim, as in frame 1: fern stems and moss, the sun low behind the stems top left (sunrise, the same place in frame as 1's sunset); at the cut the climber's face and ball hands are just over the edge; on 'climb' she rises chest-up out of the pit into the gold light, smiling, three-quarter front-right; on the moss at the right, small, still and silent, frog 2 sits three-quarter front-left, watching her, orange toes on the moss; he blinks once, slowly.
- **Place:** forest (fern height at the people's pit rim, sunrise). **Size / angle:** close: her head and shoulders 600 px (55 %) rising over the rim; frog 2 140 px on the rim at the right; low (lens 10 cm off the moss, as 1).
- **Bands:** top: The sun low behind fern stems top left (x 260, y 330), rays (y 210-600). | middle: The climber's face x 520, y 760 (600 px); frog 2 x 870, y 900 (140 px). | bottom: Moss and the rim edge (y 1000-1290); band moss.
- **Faces:** climber: quiet joy; frog 2: content.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the low sunrise behind the fern stems top left: gold rim on her and on frog 2, rays, haze (frame 1's light)
- **Colour:** DAWN AT THE PEOPLE'S PIT: blue-violet cold below, the three at the rim cool shapes against a pale sky (42-44); the first sunrise line on the wall (45-46); 47 SUNRISE GOLD over the rim, the warmest frame since 28 (rhymes frame 1's gold). (bake mood `tf_sunrise`)
- **Big poses (own drawings):** climber elbows on the rim, face just over; climber risen chest-up out of the pit; frog 2 small, still, on the rim
- **Drawings:** NEW climber at the rim: elbows on, risen chest-up (sunrise light); NEW frog 2 small still on the rim 3/4 front-left (blink); REUSE forest floor at fern height (1), re-lit sunrise, with the people's pit rim
- **Actors at the cut:** climber = elbows_on_rim; frog2 = still_34L_small
- **Swap drawings on beats:** climber -> rise_out (f4833); frog2 -> still_blink (f4833)
- **Clear of band:** Face y 480-1000; frog 2 y 840-960; band moss.

## Questions and checks

1. Order of work: A first delivers the frog 2, frog 1 and crowd turnaround sheets and the pit layout (frogs_cast.py) - B and C wait for them, then all three draw in parallel. The lead gates the sheets (no sample frames to the user).
2. Hero size: frog 2 is 35-60 % of the frame width in every close shot he leads (the hero_w field per shot). Frogs are wider than tall: measure the crouched body, toes excluded.
3. 11 -> 39 -> 41: one owner (A). Render 11's f1100 as a layered kept image; 39 is the same layers graded cold, 41 the same layers with one brow/mouth swap per frog and a gold bake. Critic: put the three side by side on one sheet.
4. The crane in 6: the wall drawing must over-scan the travel (pan_y 0 -> -2600) by 120 px on each side; scan every frame for black rows (genius lesson).
5. Critic: check 17, 21, 31, 33 for any frame that reads as 'he can't hear' (tilt, squint, 'huh?'). If one does, cut the wave in 31 first (Memer).
6. Night/dark readability: 16 and 25 are the coolest/darkest frames; keep mean brightness >= 30 and detail in the lower 40 % (genius lesson).
7. End card: the brief names assets/unlearn_host_cta.jpg; this checkout has only assets/unlearn_host_suit.jpg, so scenelib uses the suit photo until the CTA photo is added (lead to confirm).
