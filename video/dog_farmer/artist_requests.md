# dog_farmer: drawings for the Artists

From the Director, 2026-12-10. Shot list: `video/dog_farmer/shotlist.md` (`shotlist_full.json`). Look: the depthlight look of genius_habits, crab_pulls, crow_resentment and fish_market (`video/fish_market/build/fish_cast.py`, `video/crow_resentment/build/crow_cast.py`): white ball heads with dot eyes and lids, round ball hands, painted planes with soft form shading, a warm ink line, the source BEHIND the subject (glow, haze, rays, rim) with a warm front fill, one fixed grade baked per shot. The dog is a REAL black-and-tan dog on four legs, never with hands, never holding anything like a person. Motion: `motion_notes.md` and the Memer's acting notes (`meme_plan.md` 2 and 4.2).

**House rules for every shot.** Characters REDRAWN for each shot's camera ('Who / view'), never one rig tilted or warped. **Big figures**: the dog or the farmer is 35-60 % of the frame width in every shot he leads (the shot's `hero` field; exceptions named in `hero_ok`); people CHEST-UP with the body running off the frame bottom (no long 'tube' torsos: fish lesson), overlapping, never side by side at equal size. **Never a blank back of head**: every rear three-quarter shows cheek, ear, brow and moustache tip (the farmer's cap; the dog's tan pip, eye and folded ear). **Every shot has a face** (the dog's counts). **Round ball hands**, no digits; held props sink into the ball (the bone, the basin, the tin, the tiffin, the phone). **Readable text only in captions and the four source tags** (lead): no letters, numbers, labels, brands, clock numerals, 'z' or '?' anywhere in the picture; the phone is a blank glow. **No dates or calendars.** **The bone is a RAW large knuckle bone**, never cooked, never small. **Crow and fish lessons:** (1) a warm grade turns black brown: `dog_cast.keep_mix` inside the dog's mask (keep .75-.85), and inside the scarf red, the indigo shirt and the teal top; (2) backlit figures become faceless silhouettes: every back light gets a front-side fill, eye catchlights and a brow rim (the farmer in the doorway in 22, the night kennel shots); (3) flat skies and flat white fail the 4 % flat gate: the rain sky layered with mottle and a pale break, wet asphalt with reflections and rings, the enamel bowl and the steel tiffin with gradients and reflections, kitchen walls with texture (gate the rendered part); (4) light changes inside a shot (6, the memory drains 29-31) are fitted in linear light and keep 45 %+ of the start brightness, so nothing flashes; night mean >= 30; (5) blacks: luma p0.5 <= 13 and the darkest 2 % per channel < 20 on rendered parts; (6) hands, props and chins out of y 1290-1440 at the LARGEST camera scale of the shot; (7) red caption words over a dark or cool field (3, 8, 24, 34, 42-43, 51-52); (8) continuity switches come only from dog_cast's named arguments (`body=`, `collar=`, `scarf=`, `tiers=`, `full=`), never improvised per artist. **Grade:** one fixed grade per shot (`dog_cast.grade_params` -> `grade_clamp` -> `finish`), black point <= .05, gamma .45-2.6; `grade.SHOT_DOG` is None for 1-52. Caption band y 1290-1440 holds nothing the story needs; safe box x 60-960, y 210-1600.

Split by world so each artist owns whole places and models: A = shots 1, 2, 3, 4, 5, 6, 16, 17, 18, 19, 52 (39 NEW items); B = shots 7, 8, 9, 10, 11, 12, 13, 14, 15, 20, 21, 22, 23, 28, 29, 30, 31, 32, 33, 34 (46 NEW items); C = shots 24, 25, 26, 27, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51 (49 NEW items).

## Shared models (one owner; the others import read-only and ask the owner for changes)

| Model | Owner | File | Used by |
|---|---|---|---|
| the farmer (scarf switch: whole, wrap_dog, torn, napkin, bandage; HSPEC faces) | A | build/dog_cast.py `farmer(...)` | A 1-6, 16-19, 52; B 10-15, 20-23, 28-31; C 24, 25, 27, 35 (hand), 49 (hand), 50 |
| the dog in every state (body: thin_wet, recovering, fed0, fed8, fed15; collar: none, strip; poses per the requests) | A | `dog(...)` | A 1-6, 16-19, 52; B 7-15, 20, 22, 28-34; C 24-27, 35, 49, 51 |
| the mother and the son (A builds the figures; C poses them) | A | `mother(...)`, `son(...)` | C 36-48 |
| THE DINNER, PLATED UP: chipped bowl, crate, blue-check cloth, tin basin, meat states, the raw bone, the stacked set | A | `bowl(...)`, `crate(...)`, `cloth(...)`, `basin(...)`, `bone(...)`, `stack(...)` | everyone |
| the tiffin (tiers 1-5, `full=` per tier, contents) | A | `tiffin(...)` | C 36-48 |
| THE FARMYARD + KENNEL + house step (one 3D layout, named cameras, light states) | A | `Farmyard()`, `YARD_CAMS`, `YARD_TOD` | A 1-6, 16-19, 52; B 13-15 (step), 22, 28, 31-34; C 24-27, 35, 49-51 |
| THE RAIN ROAD (one layout, cameras ROAD_LOW, ROAD_HIGH_ECU, VERGE_TOP, ROAD_OTS, VERGE_LOW, ROAD_PROFILE) | A | `RainRoad()` | B 7-12 |
| the palette PAL, keep_mix, grade_clamp, source_tag, restore, Keeper (keyed on dog_cast's hash) | A (Director stub now) | `PAL`, helpers | everyone |
| the farmer's kitchen and larder | B | build/cast_B.py `Kitchen()` | B 20, 21, 23 |
| THE LESSON KITCHEN (one layout, cameras KT_*) | C | build/cast_C.py `LessonKitchen()` | C 36-48 |

## Batch A: Artist A - the farmyard and kennel: the hook (1-6), the three evenings and the bowl push (16-19) and the last frame (52, frame 1's camera); OWNS build/dog_cast.py: the farmer in every scarf state, the dog in every body state, the mother, the son, THE DINNER, PLATED UP (bowl, crate, cloth, basin, meat, the raw bone, the stack), the tiffin with a tier count, the source-tag plate, THE FARMYARD + KENNEL as one 3D layout with named cameras, and THE RAIN ROAD (B and C render them read-only)

**Sets:** THE FARMYARD + KENNEL + house step as one 3D layout with every named camera and light state (dusk_amber, dusk_rose, dusk_violet, dusk_cool, night_moon, rain_dusk, rain_night, day_end_gold) for everyone, and THE RAIN ROAD layout for B; A renders KEN_IN_LOW, DOG_MESH, SNAP_PROFILE, GATE_TWO, YARD_HIGH, EVENING_LOCK (16-18), FLOOR_BOWL.

**Cast and props to build:** the whole shared cast first (cast sheet: farmer in every scarf state, the dog in every body state and the listed poses, mother, son, the dinner props, the bone, the tiffin 1-5 tiers), then the Farmyard and RainRoad cameras for everyone, then 1-6, 16-19, 52.

### Shot 1  (1.82 s, frames 0-108)  LOW INSIDE THE KENNEL RUN, out through the open mesh gate: the raw bone arcing in toward the lens, the plump dog big in the foreground, the farmer's smile beyond

- **Idea:** Frame 1: from the dog's side of the mesh, the farmer tosses a big raw bone into the run; the plump dog watches it come, and against the kennel wall stands an odd little stack (crate, cloth, tin basin, chipped bowl) nobody explains.
- **Who / view:** Low from the straw of the run: the plump dog in the lower-left foreground from behind his left shoulder, turned enough that his left cheek, the tan pip over his left eye, the amber eye with its catchlight, the folded right ear and the upright left ear all show; the red-check scarf-strip collar round his neck; a gold rim from the lamp along his ear and neck. Beyond the open mesh gate, seen from below: the farmer chest-up, kind small smile, right ball hand high at the end of an underarm toss, the torn red-check scarf on his left shoulder. The raw knuckle bone in the air between them, big (200 px), ivory with a pink marrow end. Against the kennel's side wall at the right edge, stacked: the upturned crate, the folded blue-check cloth, the tin basin, the chipped enamel bowl.
- **Place:** yard (KEN_IN_LOW, dusk_violet). **Size / angle:** medium: the dog's head and shoulders 520 px wide in the lower left; the farmer chest-up beyond the gate (head 270 px); low (lens on the run floor at the dog's shoulder, looking up past him at the farmer).
- **Bands:** top: The kennel's tin roof edge across y 210-300; the house wall and the warm lamp behind the farmer's head (lamp x 760, y 330); a violet sky strip. | middle: Farmer's face x 690, y 560 (270 px); the bone in the air x 520, y 600; the dog's head x 300, y 880 (520 px wide). | bottom: The dog's shoulders and back running off the bottom-left; straw; the mesh gate post at x 940; the band holds only straw and the dog's back.
- **Faces:** farmer: kind small smile; dog: ears forward, eyes on the bone (calm).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the warm house lamp BEHIND the farmer (amber), rim on his cap and shoulders and a gold rim on the dog's ear and neck; violet sky fill; a warm bounce off the straw on the dog's cheek so his face reads
- **Colour:** WARM VIOLET DUSK in the farmyard: the house lamp amber behind, a violet sky strip, straw gold, the dog's black kept black with a gold rim; the red-check scarf the one red accent. 3: the kennel floor in deep shadow behind the red BIT. (bake mood `df_yard_dusk`)
- **Overlays:** source_tag 'A parable'
- **Big poses (own drawings):** farmer underarm toss follow-through, low three-quarter front; dog lying plump, three-quarter rear-left with cheek and eye
- **Drawings:** NEW FARMYARD + KENNEL layout (dog_cast.Farmyard) with camera KEN_IN_LOW, light dusk_violet; NEW farmer toss follow-through, three-quarter front, from below (scarf 'torn' on the shoulder); NEW dog lying plump (fed15), three-quarter rear-left, cheek and eye showing; ears-forward variant; NEW raw knuckle bone (in air + landed); NEW the stacked set: crate, blue-check cloth folded, tin basin upside down, chipped bowl
- **Actors at the cut:** dog = lying_34rear_plump; farmer = toss_follow_34F_low; bone = in_air; stack = set_stacked
- **Swap drawings on beats:** bone -> landed (f62); dog -> lying_34rear_ears_fwd (f62)
- **Clear of band:** Dog head y 640-1150; his back runs y 1180-1920 (only fur and straw in y 1290-1440); farmer's face y 420-700; bone y 500-700; the farmer's toss hand y 330-460.

### Shot 2  (1.92 s, frames 109-223)  CLOSE ON THE DOG'S FACE AT THE MESH, low just outside it: the bone under his nose, then the freeze

- **Idea:** The dog's face, close through the mesh: the bone lies under his nose and he goes stiff: ears back, head low over the bone, the whites of his eyes showing. The freeze before the snap (real dogs warn).
- **Who / view:** Close, from just outside the run at the dog's chin height: the plump dog lying, head three-quarter front-right filling the middle, the mesh's diamond wires soft across the near plane, the raw bone on the straw between his front paws right under his chin. Tan pips, white chest blaze, the scarf-strip collar. The lamp's gold rim on the top of his head and his up ear. At the cut: ears forward, mouth closed. The freeze drawing: ears pinned flat back, head lowered over the bone, chin almost on it, the whites of the eyes showing at the corners (whale eye), the lip lifted a crack at the front, body stiff.
- **Place:** yard (DOG_MESH, dusk_violet). **Size / angle:** close: the dog's head 600 px wide; eye level (the dog's: lens at his chin, just outside the mesh).
- **Bands:** top: The kennel's dark interior and the run's back wall with the lamp's warm glow spilling over the roof edge (y 210-420). | middle: The dog's eyes at y 660, x 540; his head y 420-1020. | bottom: Front paws and the bone y 1060-1240; the straw runs off the bottom; the band holds only straw in shadow.
- **Faces:** dog: calm, then frozen hard stare (whale eye, ears pinned).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind and above the kennel (amber) as a rim on his head and ears; a soft violet fill from the sky on the face; catchlights kept
- **Colour:** WARM VIOLET DUSK in the farmyard: the house lamp amber behind, a violet sky strip, straw gold, the dog's black kept black with a gold rim; the red-check scarf the one red accent. 3: the kennel floor in deep shadow behind the red BIT. (bake mood `df_yard_dusk`)
- **Overlays:** source_tag 'A parable'
- **Big poses (own drawings):** dog guard freeze (ears pinned, head over the bone, whale eye), three-quarter front
- **Drawings:** NEW dog lying close three-quarter front (fed15), calm; NEW dog guard freeze, three-quarter front close; NEW camera DOG_MESH in the Farmyard (mesh foreground layer)
- **Actors at the cut:** dog = lying_34F_close; bone = landed
- **Swap drawings on beats:** dog -> guard_freeze_34F (f183)
- **Clear of band:** Head y 420-1020; paws and bone y 1060-1240 (above the band); straw in dark shadow in y 1290-1440.

### Shot 3  (1.15 s, frames 224-292)  THE SNAP, low profile at the gate: the dog's jaws closing on the farmer's ball hand still inside the gate

- **Idea:** Hard cut on 'bit': the dog snaps at the farmer's hand that is still in the gate after the throw; the farmer's face at the top edge, eyes wide.
- **Who / view:** Low profile along the gate line: the dog's head in profile facing right, lunged forward and up, ears pinned, jaws closed round the farmer's round white ball hand (the hand sinks into the mouth, no fingers, no blood); the farmer's indigo sleeve and forearm entering from the right edge through the gate opening; his face top right, three-quarter front-left, cut by the top edge at the cap, eyes going wide, the smile not yet gone. The mesh gate frame a dark vertical at x 860.
- **Place:** yard (SNAP_PROFILE, dusk_violet). **Size / angle:** close: the dog's head in profile 560 px; the farmer's forearm from the right edge, his face cut by the top edge; low (the run floor).
- **Bands:** top: The farmer's face and cap cut by the top edge, x 780, y 210-460; the lamp's glow behind him. | middle: The dog's head x 470, y 760; the bite point x 640, y 760. | bottom: The dog's neck and chest blaze run off the bottom-left; the kennel floor in deep shadow under the band.
- **Faces:** dog: hard (ears pinned, eye narrow); farmer: eyes wide, leftover smile.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind the farmer (amber), a hard rim along the dog's muzzle and pinned ears; the kennel floor falls into deep shadow
- **Colour:** WARM VIOLET DUSK in the farmyard: the house lamp amber behind, a violet sky strip, straw gold, the dog's black kept black with a gold rim; the red-check scarf the one red accent. 3: the kennel floor in deep shadow behind the red BIT. (bake mood `df_yard_dusk`)
- **Overlays:** source_tag 'A parable'
- **Big poses (own drawings):** dog snap in profile, lunging up; farmer bitten, three-quarter front-left from below (cut by the top edge)
- **Drawings:** NEW dog snap, profile right (jaws on a ball hand); NEW farmer bitten face + forearm through the gate; NEW camera SNAP_PROFILE in the Farmyard
- **Actors at the cut:** dog = snap_profile_R; farmer = bitten_34FL_high
- **Clear of band:** Bite point y 700-820; the dog's head y 500-1000; the farmer's face y 210-460; the band y 1290-1440 is the DARK kennel floor in shadow behind the red BIT (dark field for the red word).

### Shot 4  (2.13 s, frames 293-420)  TWO IN DEPTH OUTSIDE THE MESH, slightly low: the farmer big front right, half-bent, his bitten hand pulled to his chest; the dog mid-ground behind the mesh, ears pinned

- **Idea:** The farmer freezes half-bent, his face still caught in the smile from the throw, and on 'warning' his eyes go round: he looks at the dog as if waiting for the growl that should have come first. The dog only stares.
- **Who / view:** Outside the run, the lens at the farmer's chest: the farmer big at the right, chest-up, half-bent toward the gate, his bitten right ball hand pulled in against his vest, the torn scarf on his left shoulder; his face three-quarter front-left still in the kind smile of the throw. Mid-ground left, behind the soft mesh: the dog lying over the bone, ears pinned, eyes hard on the farmer. The house lamp out of frame left throws a warm rim on the farmer's cap and moustache. The swap: the same face with the eyes gone round (2 f), the smile left on.
- **Place:** yard (GATE_TWO, dusk_violet). **Size / angle:** medium: the farmer chest-up 560 px wide at the right; the dog full-bodied mid-ground left, 380 px; low (slight: lens at the farmer's chest).
- **Bands:** top: The kennel's tin roof line and the violet sky (y 210-380). | middle: Farmer's face x 720, y 560 (300 px); the dog's head x 300, y 760 behind the mesh. | bottom: The farmer's vest and arm run off the bottom-right; the dog's body and the bone on the straw y 860-1100; the band holds the run's straw and the gate's lower rail.
- **Faces:** farmer: leftover smile, eyes round on 'warning' (stunned); dog: hard stare.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind-left of the farmer (amber), rim on cap, moustache and shoulder; the dog lit by the same lamp from behind with a gold rim and a violet fill on the face
- **Colour:** WARM VIOLET DUSK in the farmyard: the house lamp amber behind, a violet sky strip, straw gold, the dog's black kept black with a gold rim; the red-check scarf the one red accent. 3: the kennel floor in deep shadow behind the red BIT. (bake mood `df_yard_dusk`)
- **Big poses (own drawings):** farmer half-bent, bitten hand at his chest, three-quarter front-left
- **Drawings:** NEW farmer half-bent, hand to chest, leftover smile + round-eyes variant; NEW dog guard lying mid-ground three-quarter front-right; NEW camera GATE_TWO in the Farmyard
- **Actors at the cut:** farmer = halfbent_34FL_smile; dog = guard_lying_34FR_mid
- **Swap drawings on beats:** farmer -> halfbent_34FL_roundeyes (f311)
- **Clear of band:** Farmer's face y 410-710; his bitten hand at his chest y 900-1060; the dog y 640-1100; nothing but straw and the rail in y 1290-1440.

### Shot 5  (1.97 s, frames 421-538)  INSERT AT HIS EYE LINE: the bitten ball hand turned to the lens, a neat ring of tooth dents; his face soft behind, pursing to blow

- **Idea:** He lifts the bitten ball hand into frame and turns it to us: a neat oval ring of small tooth dents, two tiny red marks at most; he purses his mouth and blows on it.
- **Who / view:** From just above his eye line: his right ball hand big in the middle, turned to the lens, a tidy oval ring of small dents (like a pastry-cutter print) with two tiny red marks; his indigo cuff rolled at the wrist. Behind, three-quarter front-left and a little soft: his face looking down at it, brows raised in the middle, lips pursing. The kennel mesh and the lamp's glow soft far behind.
- **Place:** yard (dusk_violet, the gate soft behind). **Size / angle:** insert: the ball hand 380 px; his face 300 px behind, soft then sharp; high (slight: his own eye line looking down at the hand).
- **Bands:** top: The lamp glow and the soft kennel roof (y 210-380). | middle: The ball hand x 540, y 640 (380 px); his face x 640, y 900 behind it (rack). | bottom: His chest and vest run off the bottom; the band holds the vest only.
- **Faces:** farmer: pursed, blowing (stunned-mild).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind the hand (amber) rims the ball and the cuff; a soft violet fill on his face
- **Colour:** WARM VIOLET DUSK in the farmyard: the house lamp amber behind, a violet sky strip, straw gold, the dog's black kept black with a gold rim; the red-check scarf the one red accent. 3: the kennel floor in deep shadow behind the red BIT. (bake mood `df_yard_dusk`)
- **Big poses (own drawings):** farmer hand insert (hand to lens, face behind)
- **Drawings:** NEW farmer hand-to-lens insert with the bite ring + the blow variant + 2 breath puffs
- **Actors at the cut:** farmer = hand_insert_34FL
- **Swap drawings on beats:** farmer -> blow_34FL (f457)
- **Clear of band:** Hand y 450-830; face y 750-1060; nothing in y 1290-1440 but the vest.

### Shot 6  (2.13 s, frames 539-666)  HIGH WIDE OVER THE YARD: the farmer small by the kennel gate, his face turned up as the dusk drains cold and the first rain streaks in

- **Idea:** 'But' is the turn: from above, the farmer stands small at the kennel holding his hand, and on 'hurts' the warm dusk drains to cold blue and the first rain falls: the rain that carries us back.
- **Who / view:** High over the yard: the kennel with its tin roof at the lower left, the house step and the lit door at the right, the farmer standing small between them by the gate, his hurt hand held at his chest, his face turned up to the sky (three-quarter front, readable: brows up, mouth flat). The dog a dark shape inside the run, his face turned toward the farmer. On 'hurts' the sky colour drains from violet to cold blue and thin rain streaks fall through the lamp's light; the yard boards darken with wet.
- **Place:** yard (YARD_HIGH, dusk_violet -> rain_dusk). **Size / angle:** wide: the farmer 200 px wide, the kennel and the house step in frame; high (first-floor height over the yard).
- **Bands:** top: The house roof edge and the sky (y 210-520), where the rain begins. | middle: The farmer's upturned face x 560, y 900 (170 px); the lamp-lit door x 860, y 760. | bottom: The kennel roof and run at the lower left (y 1100-1500), the yard boards running off the bottom; the band holds boards and the run roof.
- **Faces:** farmer: hurt, looking up (brows up, mouth flat); dog: still, watching him.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the house lamp behind the farmer over the door (amber) as the source; the violet sky fill drains to blue rain light; the wet boards pick up the lamp
- **Colour:** The dusk DRAINS TO COLD BLUE as the first rain streaks in (fitted in linear light, 45 %+ of shot 5's brightness): the bridge into the flashback. (bake mood `df_yard_rain_turn`)
- **Big poses (own drawings):** farmer standing, hand at chest, face up (wide, from above)
- **Drawings:** NEW camera YARD_HIGH in the Farmyard + light state rain_dusk (rain streak layer); NEW farmer standing small, face upturned
- **Actors at the cut:** farmer = stand_hand_chest_upturned_wide; dog = run_dark_far; yard = dusk_violet
- **Swap drawings on beats:** yard -> rain_dusk (f591)
- **Clear of band:** Farmer y 820-1140 (face y 820-990); the kennel roof y 1100-1500 (no face, no hand there); the door y 620-960.

### Shot 16  (1.65 s, frames 1562-1660)  EVENING_LOCK, evening 1 (amber): the plain chipped bowl with one strip of meat, the dog spinning with joy

- **Idea:** Evening 1: the plain bowl, one strip of meat, and a dog so happy he spins and licks the bowl across the floor.
- **Who / view:** THE LOCKED EVENING COMPOSITION (EVENING_LOCK in the Farmyard): the farmer kneeling front right chest-up, the kennel gate open, the dog mid-ground left, the bowl between them at y 950-1160; the house lamp behind the dog; the sky above the run's roof. Evening 1: an amber sky; the farmer smiling, torn scarf on his shoulder, one ball hand just leaving the plain chipped bowl with one raw meat strip; the dog (fed0, glossy now) mid-spin, mouth open, tongue out, ears forward, the whole body wagging. On the house step behind, the farmer's own supper plate (a bowl of stew), small and soft.
- **Place:** yard (EVENING_LOCK, dusk_amber). **Size / angle:** medium: the farmer chest-up 480 px front right; the dog's whole body 480 px mid-ground left; eye level (the kneeling farmer's).
- **Bands:** top: The run's tin roof and the amber sky; the lamp on the house wall behind the dog (x 300, y 360). | middle: The farmer's face x 780, y 600 (280 px); the dog's face x 330, y 800. | bottom: The bowl y 960-1120; the yard boards run off the bottom; the farmer's knee at the lower right; the band holds boards and the knee.
- **Faces:** dog: frantic joy; farmer: delighted smile.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the house lamp behind the dog (amber), gold rims on the dog's ears and back; the amber sky fill; warm bounce off the boards on both faces
- **Colour:** WARM DUSKS, one per evening: 15 gold day-end, 16 AMBER, 17 ROSE, 18 VIOLET, 19 the lamp's gold at floor level. (bake mood `df_yard_amber`)
- **Big poses (own drawings):** farmer kneeling host, three-quarter front-left; dog spin (4 drawings); dog licking, bowl skids
- **Drawings:** NEW Farmyard camera EVENING_LOCK + light dusk_amber; NEW farmer kneeling host three-quarter front-left (torn scarf on shoulder); NEW dog spin wag cycle, 4 drawings (fed0); NEW dog lick-skid; NEW bowl with a meat strip; NEW farmer's own supper plate (stew / bread and onion / bread states)
- **Actors at the cut:** farmer = kneel_host_34FL; dog = ['spin_a', 'spin_b', 'spin_c', 'spin_d']; bowl = plain_strip; yard = dusk_amber
- **Swap drawings on beats:** dog -> lick_skid (f1614); bowl -> skid (f1614)
- **Clear of band:** Farmer's face y 460-740; the dog y 640-1060; the bowl y 960-1120; the band holds boards and the farmer's knee only.

### Shot 17  (1.72 s, frames 1661-1763)  EVENING_LOCK, evening 2 (rose): the bowl on an upturned crate, a chop with a green sprig, presented with both hands; the dog sitting politely

- **Idea:** Evening 2: the bowl now stands on an upturned crate and holds a chop with a sprig of green; the farmer presents it with both hands like a dish; the dog, rounder, sits and wags politely.
- **Who / view:** THE LOCKED EVENING COMPOSITION (EVENING_LOCK in the Farmyard): the farmer kneeling front right chest-up, the kennel gate open, the dog mid-ground left, the bowl between them at y 950-1160; the house lamp behind the dog; the sky above the run's roof. Evening 2: a rose sky; the bowl on an upturned wooden crate; a chop with a green sprig in it; the farmer presenting it with both ball hands, proud; the dog (fed8, +8 % width) sitting upright, polite, tail going on a 2-drawing wag. On the step behind, the farmer's own plate: bread and an onion.
- **Place:** yard (EVENING_LOCK, dusk_rose). **Size / angle:** medium (as 16); eye level (as 16).
- **Bands:** top: As 16, the sky rose. | middle: As 16; the crate raises the bowl to y 880-1080. | bottom: As 16.
- **Faces:** dog: polite content squint; farmer: proud host.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; as 16, the sky rose; the lamp behind the dog
- **Colour:** WARM DUSKS, one per evening: 15 gold day-end, 16 AMBER, 17 ROSE, 18 VIOLET, 19 the lamp's gold at floor level. (bake mood `df_yard_rose`)
- **Big poses (own drawings):** farmer presenting with both hands; dog sitting upright (fed8)
- **Drawings:** NEW farmer presenting with both hands; NEW dog sitting polite, 2-drawing tail (fed8); NEW upturned crate + chop with sprig; NEW light state dusk_rose
- **Actors at the cut:** farmer = present_both_hands_34FL; dog = ['sit_wag_a', 'sit_wag_b']; bowl = crate_chop; yard = dusk_rose
- **Clear of band:** As 16: the crate y 1000-1180 (out of the band), the band holds boards.

### Shot 18  (2.02 s, frames 1764-1884)  EVENING_LOCK, evening 3 (violet): cloth, steam, the tin basin lifted high with the scarf over his forearm like a waiter's napkin; the plump dog lying chin on paws

- **Idea:** Evening 3: a checked cloth on the crate, the steak steaming, the tin basin as a dish cover lifted with a waiter's flourish, the scarf over his forearm like a napkin; the plump dog lies with his chin on his paws, and when the narrator says he wagged, he thumps his tail exactly once.
- **Who / view:** THE LOCKED EVENING COMPOSITION (EVENING_LOCK in the Farmyard): the farmer kneeling front right chest-up, the kennel gate open, the dog mid-ground left, the bowl between them at y 950-1160; the house lamp behind the dog; the sky above the run's roof. Evening 3: a violet sky; the blue-check cloth on the crate, the steak steaming in the chipped bowl; the farmer's right ball hand holding the tin basin up high at the end of a flourish, the torn scarf draped over his left forearm like a waiter's napkin, chin up, eyes shut, proud; the dog (fed15, glossy, round) lying flat with his chin on his front paws, lids at half, pips flat, only his eyes slid up to the steak. On the step behind: the farmer's plate with only bread.
- **Place:** yard (EVENING_LOCK, dusk_violet). **Size / angle:** medium (as 16); eye level (as 16).
- **Bands:** top: As 16 with the basin high at y 300-430 against the violet sky. | middle: As 16; the dog lying lower, face y 940. | bottom: As 16; the cloth's hem hangs to y 1180.
- **Faces:** farmer: proud host, eyes shut; dog: bored-entitled, eyes up.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; as 16, the sky violet; steam lit gold from the lamp behind
- **Colour:** WARM DUSKS, one per evening: 15 gold day-end, 16 AMBER, 17 ROSE, 18 VIOLET, 19 the lamp's gold at floor level. (bake mood `df_yard_violet`)
- **Big poses (own drawings):** farmer waiter flourish (basin up, scarf napkin over the forearm, chin up); dog lying chin on paws, eyes up (fed15); dog single thump (3 drawings)
- **Drawings:** NEW farmer waiter flourish + look-at-tail variant; NEW dog lying chin on paws eyes-up (fed15); NEW dog single tail thump (3 drawings + dust puff); NEW blue-check cloth, tin basin cover, steaming steak; NEW light state dusk_violet; NEW scarf state 'napkin'
- **Actors at the cut:** farmer = waiter_flourish_34FL; dog = lying_chin_paws_eyes_up; bowl = cloth_steak_steam; yard = dusk_violet
- **Swap drawings on beats:** dog -> lying_thump_once (f1828); farmer -> waiter_look_tail (f1828)
- **Clear of band:** As 16; the basin y 300-430; the dog's face y 860-1020; the band holds boards.

### Shot 19  (1.93 s, frames 1885-2000)  FLOOR LEVEL AT THE BOWL: the dog's muzzle big at the left, the clean chipped bowl, the farmer's knee and napkin arm at the right

- **Idea:** He eats it all, then nose-pushes the empty bowl back toward the farmer's knee and lifts his eyes: more?
- **Who / view:** On the boards at the bowl: the dog's plump head three-quarter front-right big at the left, muzzle at the rim of the empty chipped bowl (licked clean, the chip at 2 o'clock showing), the strip collar; at the right the farmer's knee and the scarf napkin hanging off his forearm, his face high at the right edge three-quarter left, looking down, the basin still in his other hand.
- **Place:** yard (FLOOR_BOWL, dusk_violet). **Size / angle:** close: the dog's head 540 px, the bowl 300 px; eye level (the dog's, on the boards).
- **Bands:** top: The farmer's face top right (x 840, y 330); the lamp glow behind the dog. | middle: The dog's eye x 330, y 760; the bowl x 600, y 980. | bottom: Boards and the farmer's knee; the band holds boards.
- **Faces:** dog: asking (eyes up); farmer: smile falters, then returns.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind the dog (gold) at floor level, rim on his muzzle and the bowl's rim; violet sky fill
- **Colour:** WARM DUSKS, one per evening: 15 gold day-end, 16 AMBER, 17 ROSE, 18 VIOLET, 19 the lamp's gold at floor level. (bake mood `df_yard_gold_floor`)
- **Big poses (own drawings):** dog head at the bowl, floor level; farmer face in the corner looking down
- **Drawings:** NEW Farmyard camera FLOOR_BOWL; NEW dog at the bowl floor-level three-quarter front-right + nose-push (3 drawings) + eyes-up; NEW farmer corner face + falter drawing
- **Actors at the cut:** dog = eat_last_34FR_floor; farmer = knee_face_corner_34L; bowl = empty_clean
- **Swap drawings on beats:** dog -> nose_push_eyes_up (f1934); bowl -> pushed (f1934); farmer -> smile_falter_return (f1960)
- **Clear of band:** Dog's head y 560-1000; bowl y 900-1060; the farmer's face y 230-460; the band holds boards.

### Shot 52  (1.85 s, frames 5405-5515)  KEN_IN_LOW AGAIN (frame 1's camera): the chipped bowl with the untouched raw bone big in the foreground where frame 1's bone landed, the dog's face beside it, and beyond the open gate the farmer on the step with his bandaged hand

- **Idea:** The last frame answers the first from the same low place inside the cage: the bone that was thrown in now lies untouched in the bowl, the dog looks at it, and beyond the gate the man who saved him sits with his hand wrapped in his scarf.
- **Who / view:** Frame 1's camera at frame 1's height inside the run: in the lower middle the chipped white enamel bowl (blue rim, chip at 2 o'clock) with the raw knuckle bone in it, big; the dog lying at the left, head three-quarter front-right toward the bowl, face readable (pips, amber eye, folded ear), the strip collar; beyond the open mesh gate, on the house step under the warm lamp, the farmer sitting three-quarter front, the red-check bandage on his hand. The stacked set against the kennel wall at the right edge as in frame 1. Violet-blue dusk.
- **Place:** yard (KEN_IN_LOW, dusk_cool). **Size / angle:** medium: the dog's head 500 px left; the bowl and bone 380 px centre-low; the farmer seated 260 px beyond the gate; low (as 1).
- **Bands:** top: The tin roof edge and the violet sky; the lamp over the door (x 760, y 340). | middle: The farmer x 760, y 600; the dog's face x 300, y 800. | bottom: The bowl and bone y 960-1240; straw runs off the bottom; the band y 1290-1440 is DARK cool straw in shadow (behind the red EXPECTATIONS).
- **Faces:** dog: quiet, looking at the bone; farmer: still, looking at the kennel.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the house lamp BEHIND the farmer (amber) as in frame 1, rims on the dog's ears and the bowl's rim; violet-blue dusk fill; faces readable
- **Colour:** QUIET: back to the farmyard at VIOLET-BLUE DUSK (the hook's hour, cooler), the house lamp warm behind; the last frame rhymes frame 1. (bake mood `df_yard_dusk_cool`)
- **Big poses (own drawings):** dog lying toward the bowl, three-quarter front-right (low); farmer seated far on the step
- **Drawings:** NEW light state dusk_cool on KEN_IN_LOW; NEW dog lying toward the bowl, three-quarter front-right; NEW farmer seated far on the step with the bandage
- **Actors at the cut:** dog = lying_34FR_toward_bowl_dusk; bowl = bone_untouched; farmer = step_sit_far_bandage; stack = set_stacked
- **Clear of band:** Dog's face y 640-960; bowl and bone y 960-1240; farmer y 480-760; the band is dark cool straw.

## Batch B: Artist B - the rescue in the rain (7-14) on A's RainRoad and the step side of A's Farmyard, the parcel (15), the farmer's kitchen and larder (20-23; B owns cast_B.Kitchen; 22 is in A's yard), and the night of the stare: 28, the memory pictures 29-31 (the vignette-and-drain pass on B's own 11 and 13, and the POV of 31) and the thought (32-34)

**Sets:** renders A's RainRoad (7-12) and A's Farmyard from STEP_HIGH, STEP_PARCEL, COLLAR_CLOSE, YARD_SET, DOG_MESH (28), POV_EVENING, RUN_LOW_NIGHT, HEAD_TOP, BUBBLE_MED; builds the farmer's kitchen and larder (cast_B.Kitchen: 20, 21, 23); the memory vignette-and-drain pass (29-31).

**Cast and props to build:** the money tin and coin, the clay crock, the paper parcel is A's (15) - B's own props: tin, coin, crock, bread, the kitchen's oil lamp; the rain layers on A's road (streaks, drops, puddle rings, the eave's rain curtain); the memory pass.

### Shot 7  (2.12 s, frames 667-793)  THE SAME CLOSE AS 2, NOW ON THE ROAD: the dog's thin soaked face at asphalt level, the empty road running away behind him to a pale break in a storm sky

- **Idea:** Time cut by colour and place: the same dog's face, same size and height as in 2, but thin, soaked and lying on a wet road in the rain.
- **Who / view:** At asphalt level: the thin soaked dog's head lying on the wet road, three-quarter front-right, coat slicked flat with spiky wet clumps, both ears plastered down, the tan pips tilted up in the middle (pleading), lids half shut, no collar; rain drops on his muzzle. Behind him the empty road runs away to a low horizon, puddles reflecting the storm sky; a layered sky of dark slate clouds with a pale cream break low on the horizon. The swap: his eye opens a crack, one catchlight.
- **Place:** road (asphalt level, rain). **Size / angle:** close: the dog's head 600 px; eye level (the dog's: lens on the asphalt at his chin).
- **Bands:** top: The storm sky with the pale break behind his head (y 210-520), layered and mottled (flat gate). | middle: His eye x 520, y 700; head y 480-980. | bottom: The wet asphalt with puddle reflections and rain rings runs off the bottom; the band holds asphalt only.
- **Faces:** dog: exhausted, pleading (pips up, lids half).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the pale break in the sky BEHIND him (cream-white low on the horizon) as the source: a thin cool rim on his wet head and ears; a soft cold fill; puddle sheen
- **Colour:** COLD BLUE-GREY RAIN: slate asphalt with silver puddle sheen, a layered storm sky with a pale cream break low on the horizon, wet olive verge; the scarf the only warm thing. 13-14 the first warmth: the lamp over the door, amber through the rain. (bake mood `df_road_rain`)
- **Big poses (own drawings):** dog thin and wet, head on the road, three-quarter front-right
- **Drawings:** NEW RAIN ROAD layout (dog_cast.RainRoad, A builds; B renders) camera ROAD_LOW; NEW dog thin_wet head on the road + eye-open variant; NEW rain layers (streaks, drops, puddle rings)
- **Actors at the cut:** dog = thin_wet_head_34FR_road
- **Swap drawings on beats:** dog -> thin_wet_head_eye_open (f746)
- **Clear of band:** Head y 480-980; the band y 1290-1440 is wet asphalt.

### Shot 8  (1.22 s, frames 794-866)  EXTREME CLOSE FROM ABOVE: one half-shut amber eye and the tilted tan pip, rain beading on the black fur

- **Idea:** Dying, shown quietly: one half-shut eye, rain beading on the fur, a drop running off the folded ear.
- **Who / view:** Straight down at a slant onto his head lying on the asphalt: one amber eye half shut with a weak catchlight, the tan pip above it tilted up in the middle, black wet fur in spiky clumps with rain beads, the folded tip of his right ear with a drop running off it; the asphalt dark around his head.
- **Place:** road (rain). **Size / angle:** extreme close: eye, pip and folded ear across 650 px; high (looking down on his head on the asphalt).
- **Bands:** top: Dark wet asphalt with a puddle catching the pale sky (y 210-460). | middle: The eye x 520, y 760; pip y 640; ear y 520-700. | bottom: Wet fur and asphalt running off the bottom; DARK wet asphalt in the band behind the red DYING.
- **Faces:** dog: half-shut eye, pips up (pleading, weak).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the pale sky behind and above (cool white) as a rim on the wet fur and a weak catchlight; deep cool shadow elsewhere
- **Colour:** COLD BLUE-GREY RAIN: slate asphalt with silver puddle sheen, a layered storm sky with a pale cream break low on the horizon, wet olive verge; the scarf the only warm thing. 13-14 the first warmth: the lamp over the door, amber through the rain. (bake mood `df_road_rain`)
- **Drawings:** NEW dog thin_wet eye ECU from above
- **Actors at the cut:** dog = thin_wet_eye_ecu_high
- **Clear of band:** Eye y 680-840; ear y 520-700; the band y 1290-1440 is DARK wet asphalt (a dark, cool field for the red DYING).

### Shot 9  (2.13 s, frames 867-994)  TOP-DOWN OVER THE VERGE: the thin dog curled on his side in the wet grass at the asphalt edge, ribs as shadow ridges, rain rings in a puddle

- **Idea:** Skin and bones: from straight above, the whole thin body curled on its side at the edge of the road, ribs and hips showing as ridges, rain rings spreading in the puddle beside him.
- **Who / view:** From straight above: the thin dog lying curled on his left side on the wet verge where grass meets asphalt, his head in profile (eye half shut, ear plastered, pip tilted) at the upper left, ribs and hip bones as shadow ridges along the slicked black coat, tan legs folded, tail tucked; rain rings spreading in a puddle by his belly, the asphalt's white edge line (no text, no markings) running diagonally.
- **Place:** road (the verge, rain). **Size / angle:** full: the dog's whole body 620 px across; top-down.
- **Bands:** top: Grass verge and the ditch edge, mottled (y 210-480). | middle: His body y 560-1060, head x 300, y 620. | bottom: Asphalt and puddles run off the bottom; the band holds asphalt and a puddle only.
- **Faces:** dog: half-shut eye, pleading.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the pale sky as the source above-behind (cool), a thin rim along the spine and ribs; the puddle holds a sky reflection; the grass gets mottle and wet highlights
- **Colour:** COLD BLUE-GREY RAIN: slate asphalt with silver puddle sheen, a layered storm sky with a pale cream break low on the horizon, wet olive verge; the scarf the only warm thing. 13-14 the first warmth: the lamp over the door, amber through the rain. (bake mood `df_road_rain`)
- **Big poses (own drawings):** dog thin, lying curled on his side, top-down
- **Drawings:** NEW dog thin_wet lying on his side, top-down (2 shiver drawings); NEW verge + asphalt edge from above (RainRoad camera VERGE_TOP)
- **Actors at the cut:** dog = thin_wet_side_top_a
- **Swap drawings on beats:** dog -> ['thin_wet_side_top_a', 'thin_wet_side_top_b'] (f940)
- **Clear of band:** Body y 560-1060; the band y 1290-1440 is asphalt and a puddle.

### Shot 10  (1.90 s, frames 995-1108)  OVER THE FARMER'S SHOULDER, low: his cheek, cap and the red-check scarf big at the right edge; the dog a dark curl on the verge ahead

- **Idea:** The farmer comes along the road in the rain and sees him: he stops, brows lifting in the middle.
- **Who / view:** From just behind his left shoulder, low: the farmer at the right edge, three-quarter rear turning toward profile so his cheek, ear, the tip of his grey moustache and his worried brow show; flat cap dark with rain, the whole red-check scarf on his shoulder, water dripping off the cap's peak. Ahead on the verge, mid-ground left, the thin dog curled, his face toward us. The road runs past to the pale break on the horizon.
- **Place:** road (rain, the long view). **Size / angle:** medium: the farmer's head and shoulder 430 px at the right; the dog 220 px on the verge mid-ground; low (his hip height).
- **Bands:** top: The storm sky with the pale break (y 210-560). | middle: The farmer's face edge x 820, y 640 (cheek and brow); the dog x 380, y 900. | bottom: The farmer's shoulder and scarf run off the bottom-right; the road surface; the band holds asphalt and his shoulder.
- **Faces:** farmer: worried (brows up in the middle); dog: weak glance.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the pale horizon break BEHIND the dog and ahead of the farmer: a cool rim on his cheek and cap and on the dog's back; wet sheen
- **Colour:** COLD BLUE-GREY RAIN: slate asphalt with silver puddle sheen, a layered storm sky with a pale cream break low on the horizon, wet olive verge; the scarf the only warm thing. 13-14 the first warmth: the lamp over the door, amber through the rain. (bake mood `df_road_rain`)
- **Big poses (own drawings):** farmer three-quarter rear turning to profile, walking in rain
- **Drawings:** NEW farmer OTS three-quarter rear (whole scarf, wet cap) + profile-worried variant; NEW dog thin_wet curled mid-ground
- **Actors at the cut:** farmer = ots_34rear_walk; dog = thin_wet_curl_mid
- **Swap drawings on beats:** farmer -> ots_profile_worried (f1041)
- **Clear of band:** Farmer's face edge y 520-780; the dog y 820-1000; only his shoulder and asphalt in y 1290-1440.

### Shot 11  (1.38 s, frames 1109-1191)  LOW AT THE VERGE: the farmer kneeling, lifting the dog to his chest, wrapping him in the red-check scarf

- **Idea:** He picks the dog up and wraps him in his own scarf; the dog's face rests against his chest.
- **Who / view:** Low at the verge: the farmer kneeling, chest-up, three-quarter front-right, both ball hands under the dog, lifting him to his chest; the whole red-check scarf wrapped round the thin wet dog like a blanket, the dog's head out of it against his chest, three-quarter front, lids half, pips tilted up. Rain falling past; the pale break behind his cap.
- **Place:** road (the verge, rain). **Size / angle:** close: the farmer's face and the bundled dog's face together, 620 px (farmer 560 px wide); low.
- **Bands:** top: The pale horizon break and rain (y 210-420). | middle: Farmer's face x 640, y 560 (300 px); the dog's face x 470, y 880. | bottom: The wrapped dog and the farmer's arms y 800-1220; his knees out of frame; wet grass at the bottom; the band holds the scarf's lower folds and wet grass.
- **Faces:** farmer: worried, tender; dog: weak, pleading.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the pale break behind the farmer (cool cream rim on the cap and shoulders); the scarf's red the only warm colour
- **Colour:** COLD BLUE-GREY RAIN: slate asphalt with silver puddle sheen, a layered storm sky with a pale cream break low on the horizon, wet olive verge; the scarf the only warm thing. 13-14 the first warmth: the lamp over the door, amber through the rain. (bake mood `df_road_rain`)
- **Big poses (own drawings):** farmer kneeling, lifting the dog to his chest; dog wrapped in the scarf, face out
- **Drawings:** NEW farmer kneel-and-lift, three-quarter front-right, low; NEW dog wrapped in the whole scarf (thin, wet)
- **Actors at the cut:** farmer = kneel_lift_34FR_low; dog = wrapped_thin_wet
- **Clear of band:** Farmer's face y 420-700; the dog's face y 780-980; ball hands under him y 1060-1220; only scarf folds and grass in y 1290-1440.

### Shot 12  (0.98 s, frames 1192-1250)  PROFILE TRACK along the road: the farmer walking screen-right in the rain with the bundle, the dog's face peeking from the scarf, the farmhouse window glowing far ahead

- **Idea:** He carries him home: walking into the rain toward one lit window.
- **Who / view:** Side-on at eye level, tracking: the farmer chest-up in profile walking to screen right, leaning into the rain, the scarf bundle held to his chest with both ball hands, the dog's head out of the wrap three-quarter front, looking forward. Far ahead at the right on the low horizon: the farmhouse with one warm lit window and the lamp over the door. Rain slants across.
- **Place:** road (toward the farm, rain). **Size / angle:** medium: the farmer chest-up in profile 480 px; the dog's face 200 px at his chest; eye level.
- **Bands:** top: The sky with the pale break and the far farmhouse at the right (y 210-560). | middle: Farmer's face x 520, y 600; the dog's face x 640, y 860. | bottom: His arms and the bundle y 760-1150; the road edge; the band holds the road.
- **Faces:** farmer: set, kind; dog: eyes forward, a little brighter.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the farmhouse window and door lamp far AHEAD of him (behind the subject from the lens): a warm rim on his face front and the dog's muzzle; cool rain fill
- **Colour:** COLD BLUE-GREY RAIN: slate asphalt with silver puddle sheen, a layered storm sky with a pale cream break low on the horizon, wet olive verge; the scarf the only warm thing. 13-14 the first warmth: the lamp over the door, amber through the rain. (bake mood `df_road_rain`)
- **Big poses (own drawings):** farmer walking in profile carrying the bundle (2-drawing cycle)
- **Drawings:** NEW farmer walk-carry profile right (2 drawings); NEW dog peeking from the wrap, three-quarter front; NEW RainRoad camera ROAD_PROFILE with the far farmhouse (panorama 1.6x for the track)
- **Actors at the cut:** farmer = walk_carry_profile_R; dog = wrapped_thin_wet_peek
- **Clear of band:** Farmer's face y 480-720; bundle y 760-1150; the band holds wet road only.

### Shot 13  (1.45 s, frames 1251-1337)  HIGH AT THE DOORSTEP under the eave: the chipped enamel bowl of torn bread set down by lamplight, the thin wet dog eating lying down, the farmer's hand still on the rim

- **Idea:** The first gift: the farmer's own chipped bowl with torn bread, set down under the eave by lamplight; too weak to stand, the dog eats lying down.
- **Who / view:** From above under the eave: the thin wet dog lying on the boards of the step, head three-quarter front-left reaching into the chipped white enamel bowl (blue rim, chip at 2 o'clock) of torn bread; the farmer's right ball hand from the right edge still resting on the rim; rain falling in a curtain off the eave behind; the lamp over the door casts a warm pool. The farmer's knee and the wet scarf soft at the right edge.
- **Place:** step (night, rain beyond the eave). **Size / angle:** close: the dog's head and shoulders 500 px, the bowl 280 px; high.
- **Bands:** top: The rain curtain off the eave lit by the lamp (y 210-480). | middle: The dog's face x 460, y 760; the bowl x 560, y 940. | bottom: The step boards and the dog's thin body running off the bottom-left; the band holds boards.
- **Faces:** dog: weak, eyes on the bread; farmer: unseen face (his hand only) - the dog's face carries it.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp over the door BEHIND the dog (amber): a warm rim on his wet head and the bowl's rim; the rain curtain lit gold; cool night fill
- **Colour:** COLD BLUE-GREY RAIN: slate asphalt with silver puddle sheen, a layered storm sky with a pale cream break low on the horizon, wet olive verge; the scarf the only warm thing. 13-14 the first warmth: the lamp over the door, amber through the rain. (bake mood `df_step_rain_lamp`)
- **Big poses (own drawings):** dog thin, lying at the bowl, eating
- **Drawings:** NEW the step under the eave at night in rain (Farmyard camera STEP_HIGH, light rain_night); NEW dog thin_wet lying at the bowl + eating variant; NEW chipped enamel bowl with torn bread; NEW farmer ball hand on the rim (edge entrance)
- **Actors at the cut:** dog = thin_wet_lying_bowl_34FL; bowl = bread; farmer_hand = on_rim_R
- **Swap drawings on beats:** dog -> thin_wet_eat_lying (f1279)
- **Clear of band:** Face y 640-880; bowl y 860-1040; the band holds step boards only.

### Shot 14  (2.00 s, frames 1338-1457)  CLOSE TWO-SHOT UNDER THE EAVE, high and low: the farmer tying a torn strip of his red-check scarf round the dog's neck; the dog's eyes lift to his face

- **Idea:** He tears a strip from his scarf and ties it round the dog's neck as a collar; the dog lifts his eyes to the man who saved him.
- **Who / view:** At the dog's eye level on the step: the dog's head big at the lower left, three-quarter front-right, chin lifted, eyes up to the farmer, the tan pips raised; round his neck the farmer's ball hands knotting a torn red-check strip. Above right, three-quarter front-left, the farmer's face looking down, a small kind smile; the scarf on his shoulder now has a ragged torn edge. The lamp behind them both.
- **Place:** step (night, rain). **Size / angle:** close two-shot: the farmer's face 300 px high right; the dog's head 500 px low left; eye level (the dog's).
- **Bands:** top: The lamp and the rain curtain off the eave (y 210-430). | middle: Farmer's face x 720, y 520; the dog's eyes x 400, y 820. | bottom: The dog's neck and the knot y 960-1150; the band holds his chest blaze (no hands: the knot is above y 1150).
- **Faces:** dog: eyes up, trusting; farmer: small kind smile.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp over the door behind and between them (amber), rim on both heads; rain curtain gold; cool fill
- **Colour:** COLD BLUE-GREY RAIN: slate asphalt with silver puddle sheen, a layered storm sky with a pale cream break low on the horizon, wet olive verge; the scarf the only warm thing. 13-14 the first warmth: the lamp over the door, amber through the rain. (bake mood `df_step_rain_lamp`)
- **Big poses (own drawings):** farmer leaning down, tying the collar; dog head lifted, eyes up
- **Drawings:** NEW farmer tying the collar, three-quarter front-left, high (scarf torn); NEW dog thin head-up three-quarter front-right + collar-on/ears-lift variant; NEW scarf-strip collar
- **Actors at the cut:** dog = thin_wet_head_up_34FR; farmer = tie_collar_34FL_high
- **Swap drawings on beats:** dog -> thin_collar_ears_lift (f1381); farmer -> kind_smile_hands_away (f1381)
- **Clear of band:** Farmer's face y 380-660; the dog's eyes y 760-880; the knot y 960-1150; nothing in y 1290-1440 but the white chest blaze.

### Shot 15  (1.73 s, frames 1458-1561)  INSERT ON THE STEP, high: a paper parcel of raw meat opening in the farmer's ball hands; the dog's face pressed to the mesh behind, ears shooting up

- **Idea:** From that day on: every day-end the farmer comes out with a parcel of meat, and the recovering dog's face is already at the mesh.
- **Who / view:** From above the farmer's lap on the step: his ball hands opening a plain brown paper parcel (no print) on his knee, a red strip of raw meat inside; beyond, a few steps away, the kennel mesh with the dog's face pressed to it, three-quarter front, dry now and still slim, the strip collar on. On 'day' his ears shoot up.
- **Place:** yard (the step side, day-end gold). **Size / angle:** insert: the parcel 360 px; the dog's face 400 px behind; high.
- **Bands:** top: The kennel mesh and the dog's face at the top (y 240-640). | middle: The parcel x 540, y 900. | bottom: The farmer's knees and the step boards run off the bottom; the band holds boards.
- **Faces:** dog: eager (ears up); farmer: hands only (the dog's face carries it).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the day-end gold sky behind the kennel, the house lamp just lit; rim on the dog's ears
- **Colour:** WARM DUSKS, one per evening: 15 gold day-end, 16 AMBER, 17 ROSE, 18 VIOLET, 19 the lamp's gold at floor level. (bake mood `df_yard_gold`)
- **Big poses (own drawings):** dog's face pressed to the mesh, ears up
- **Drawings:** NEW dog recovering, face at the mesh three-quarter front (+ ears-up variant); NEW paper parcel with a raw meat strip in ball hands; NEW Farmyard camera STEP_PARCEL + light state day_end_gold
- **Actors at the cut:** dog = mesh_face_34F_recovering; parcel = open
- **Swap drawings on beats:** dog -> mesh_face_ears_up (f1523)
- **Clear of band:** Dog's face y 240-640; parcel y 780-1020; the band holds step boards only.

### Shot 20  (1.85 s, frames 2001-2111)  ACROSS THE KITCHEN TABLE, slightly high: the farmer alone at supper by the oil lamp, his plate only bread; through the open door behind, the plump dog lying by his empty bowl, waiting

- **Idea:** One bad month: the farmer eats plain bread by the oil lamp while, through the door behind him, the plump dog waits by his bowl.
- **Who / view:** Slightly above the table: the farmer chest-up at the bare table, three-quarter front-right, a heel of bread in one ball hand, his tin plate with crumbs; the oil lamp on the shelf behind his left shoulder beside a round tin box; through the open door behind him, small in the blue yard, the plump dog lying by his empty bowl with his face toward the door.
- **Place:** kitchen (night, oil lamp). **Size / angle:** medium: the farmer chest-up 540 px; high (slight).
- **Bands:** top: The shelf, the lamp and the tin (y 210-480); the door's blue rectangle at the left with the dog. | middle: Farmer's face x 640, y 600 (300 px). | bottom: The table edge and his plate y 1040-1260; the band holds the table's front edge.
- **Faces:** farmer: tired, worried; dog: waiting (far).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the oil lamp BEHIND his left shoulder (orange) as the source: rim on his cap and moustache; deep warm browns; the door a cool blue panel
- **Colour:** 20-21 the kitchen at night: OIL-LAMP ORANGE, deep warm browns, the tin's dull silver. 22-24 COOL DIM BLUE: the yard at late dusk, the house lamp lower; 24 cool moonlight on the set, the lamp a small warm point behind. (bake mood `df_kitchen_lamp`)
- **Big poses (own drawings):** farmer seated at the table with bread, three-quarter front-right
- **Drawings:** NEW farmer's kitchen (cast_B.Kitchen) camera TABLE_HIGH; NEW farmer seated at supper + look-up variant; NEW dog far through the door (from A's figure)
- **Actors at the cut:** farmer = supper_bread_34FR; dog = far_door_lying
- **Swap drawings on beats:** farmer -> look_up_tin (f2054)
- **Clear of band:** Face y 450-750; plate y 1040-1240 (above the band); the band holds the table's dark front.

### Shot 21  (1.77 s, frames 2112-2217)  LOW ACROSS THE TABLE TOP: the farmer holding the round money tin upside down over the table; one coin falls and rolls

- **Idea:** He tips the money tin fully upside down: one small coin drops, rolls a wide circle and lies flat; he lifts the tin to his eye and peers in like a telescope.
- **Who / view:** Low over the table top: the farmer three-quarter front-left holding the round tin upside down in both ball hands above the table (a big dark circle shape), the lamp behind; one bright coin falling, then rolling a wide circle on the boards of the table and settling flat. The peer drawing: the tin raised to his face, one eye at its rim, the other shut, deadpan.
- **Place:** kitchen (night, oil lamp). **Size / angle:** medium close: the farmer chest-up 560 px, the tin 300 px; low (table-top level).
- **Bands:** top: The lamp behind him and the shelf (y 210-420). | middle: The upturned tin x 520, y 620; his face x 660, y 700. | bottom: The table top with the coin's circle y 1060-1240; the band holds the table's front.
- **Faces:** farmer: worried, then deadpan one-eye peer.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the oil lamp behind him (orange), a rim on the tin's edge and the coin's glint
- **Colour:** 20-21 the kitchen at night: OIL-LAMP ORANGE, deep warm browns, the tin's dull silver. 22-24 COOL DIM BLUE: the yard at late dusk, the house lamp lower; 24 cool moonlight on the set, the lamp a small warm point behind. (bake mood `df_kitchen_lamp`)
- **Big poses (own drawings):** farmer holding the tin upside down; farmer one-eye peer into the tin
- **Drawings:** NEW Kitchen camera TABLE_LOW; NEW farmer tin-upside-down + one-eye-peer; NEW round money tin + one coin
- **Actors at the cut:** farmer = tin_upside_down_34FL; coin = in_tin
- **Swap drawings on beats:** coin -> drop_roll (f2146); farmer -> tin_peer_one_eye (f2180)
- **Clear of band:** Tin y 480-760; his face y 560-860; coin y 1060-1240; the band holds the table edge.

### Shot 22  (2.37 s, frames 2218-2359)  THE YARD FROM THE KENNEL SIDE at late dusk: the plated set waiting on the crate, the dog sitting up expectant beside it; far behind, the farmer in the lit doorway with empty hands

- **Idea:** He can't afford meat: the dog sits by his waiting 'table' looking at the door, and the farmer stands in it with nothing in his hands.
- **Who / view:** At the dog's eye level from beside the kennel: the plump dog sitting upright in the left foreground, three-quarter profile to the right, face toward the house, ears up; beside him the crate with the blue-check cloth, the chipped bowl and the basin cover, waiting. Far right in the doorway, chest-up, the farmer three-quarter front, empty ball hands by his sides, his face lit by the lamp beside the door (a front-side fill, so he is never a silhouette).
- **Place:** yard (YARD_SET, night_moon early). **Size / angle:** medium: the dog sitting 500 px in the left foreground; the farmer chest-up 220 px in the doorway far right; eye level (the dog's).
- **Bands:** top: The house wall, the lamp beside the door and a blue sky (y 210-500). | middle: The dog's face x 330, y 660; the farmer x 840, y 640. | bottom: The crate set y 900-1200; the dog's body runs off the bottom-left; the band holds boards.
- **Faces:** dog: expectant; farmer: lost.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the house lamp beside the door BEHIND the dog and lighting the farmer's face from the side; cool blue sky fill; the set rimmed gold
- **Colour:** 20-21 the kitchen at night: OIL-LAMP ORANGE, deep warm browns, the tin's dull silver. 22-24 COOL DIM BLUE: the yard at late dusk, the house lamp lower; 24 cool moonlight on the set, the lamp a small warm point behind. (bake mood `df_yard_cool`)
- **Big poses (own drawings):** dog sitting expectant, three-quarter profile right; farmer in the doorway, empty hands
- **Drawings:** NEW Farmyard camera YARD_SET + light night_moon (early); NEW dog sitting expectant three-quarter profile + head tilt; NEW farmer in the doorway, empty hands + open variant
- **Actors at the cut:** dog = sit_expectant_34profR; farmer = doorway_empty_hands; set = waiting
- **Swap drawings on beats:** farmer -> doorway_hands_open (f2293); dog -> sit_head_tilt (f2293)
- **Clear of band:** Dog's face y 540-800; set y 900-1200; farmer y 520-800; the band holds boards only.

### Shot 23  (1.92 s, frames 2360-2474)  HIGH IN THE LARDER CORNER: the farmer on one knee by an old clay crock, lifting its cloth cover; his face lifts with a small hope

- **Idea:** But he still finds something: on one knee in the larder, he lifts the cover of an old crock, and his face softens with a small hope; we do not see what yet.
- **Who / view:** From high in the corner: the farmer kneeling on one knee by an old clay crock, his ball hand lifting its cloth cover, three-quarter front-left looking in; a moon shaft through the larder's slit window behind him; the inside of the crock hidden from us by its rim. The swap: his face softens into a small hopeful smile.
- **Place:** kitchen (the larder corner, night). **Size / angle:** medium: the farmer 540 px; high.
- **Bands:** top: The slit window and the moon shaft behind him (y 210-460). | middle: His face x 600, y 640. | bottom: The crock and his knee y 900-1240; the band holds the floor.
- **Faces:** farmer: searching, then a small hopeful smile.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon shaft through the slit window BEHIND him (cool), rim on the cap and shoulder; a faint warm spill from the kitchen lamp on his face
- **Colour:** 20-21 the kitchen at night: OIL-LAMP ORANGE, deep warm browns, the tin's dull silver. 22-24 COOL DIM BLUE: the yard at late dusk, the house lamp lower; 24 cool moonlight on the set, the lamp a small warm point behind. (bake mood `df_larder_cool`)
- **Big poses (own drawings):** farmer kneeling on one knee at the crock
- **Drawings:** NEW larder corner (cast_B.Kitchen camera LARDER_HIGH); NEW farmer kneeling at the crock + hopeful-smile variant; NEW clay crock
- **Actors at the cut:** farmer = larder_kneel_34FL
- **Swap drawings on beats:** farmer -> larder_hope_smile (f2388)
- **Clear of band:** Face y 500-780; crock y 900-1240; the band holds the floor.

### Shot 28  (1.93 s, frames 2897-3012)  CLOSE THROUGH THE MESH, eye level: the dog alone in the dark run, the raw bone untouched at his paws, staring out hard; the farmer's scarf-bandaged hand passing out of frame at the top right

- **Idea:** In that moment: the dog stares out of the dark, the bone untouched, while at the edge the farmer's hand, now wrapped in his scarf, leaves the frame.
- **Who / view:** At his eye level through the soft mesh: the dog lying in the dark run, head three-quarter front-left, ears pinned, eyes hard and level; the raw bone in the straw at his paws; at the top right edge, the farmer's right hand wrapped in the red-check scarf (the bandage) passing out of frame.
- **Place:** yard (DOG_MESH, night_moon). **Size / angle:** close: the dog's head 560 px; eye level (the dog's).
- **Bands:** top: The kennel roof and the lamp glow (y 210-420); the bandaged hand at the top right (x 880, y 300). | middle: The dog's eyes x 480, y 700. | bottom: Paws and the bone y 1040-1220; the band holds straw.
- **Faces:** dog: hard stare, ears pinned.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind the kennel (warm rim on his ears), cool moon fill; catchlights kept
- **Colour:** PRESENT: moonlit blue-grey, the lamp a warm rim. MEMORIES: each in its own original colour (rain blue, lamp amber, evening amber) draining to GREY over 40 f. 34: a warm glowing thought bubble above a cold dog. (bake mood `df_yard_moon`)
- **Big poses (own drawings):** dog lying, hard stare at the mesh, three-quarter front-left
- **Drawings:** NEW dog stare night three-quarter front-left + eyes-to-bone; NEW farmer bandaged hand (scarf 'bandage' state) edge exit
- **Actors at the cut:** dog = stare_34FL_night; farmer_hand = bandaged_exit
- **Swap drawings on beats:** dog -> stare_eyes_to_bone (f2959)
- **Clear of band:** Eyes y 640-760; paws and bone y 1040-1220; the hand y 210-400; the band holds straw.

### Shot 29  (0.92 s, frames 3013-3067)  MEMORY OF THE RAIN: the shot-11 scoop at the verge, soft-edged, draining to grey

- **Idea:** He didn't remember the rain: the rescue in the rain flashes up and drains to grey.
- **Who / view:** Shot 11's drawing (the farmer kneeling, lifting the scarf-wrapped thin dog to his chest in the rain), re-rendered with MEMORY treatment: the drawing softened at the edges (vignette), a faint bloom, and the colour DRAINS to grey over 40 f (fact sheet row 5: greyed out, not erased).
- **Place:** memory (road, rain). **Size / angle:** medium (as 11); low (as 11).
- **Bands:** top: As 11. | middle: As 11. | bottom: As 11.
- **Faces:** farmer: tender; dog: pleading (memory).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; as 11 (the pale break behind), then grey
- **Colour:** PRESENT: moonlit blue-grey, the lamp a warm rim. MEMORIES: each in its own original colour (rain blue, lamp amber, evening amber) draining to GREY over 40 f. 34: a warm glowing thought bubble above a cold dog. (bake mood `df_memory`)
- **Drawings:** REUSE 11 (B) with the memory treatment (NEW: the memory vignette + drain pass, shared by 29-31)
- **Actors at the cut:** farmer = kneel_lift_34FR_low; dog = wrapped_thin_wet
- **Clear of band:** As 11: faces y 420-980; the band holds scarf folds and grass.

### Shot 30  (2.32 s, frames 3068-3206)  MEMORY OF THE BREAD: the shot-13 bowl by lamplight, soft-edged, draining to grey on 'bread'

- **Idea:** He didn't remember the bread: the first bowl by lamplight, warm, then grey.
- **Who / view:** Shot 13's drawing (the thin dog eating torn bread from the chipped bowl by lamplight, the farmer's hand on the rim), re-rendered with MEMORY treatment: the drawing softened at the edges (vignette), a faint bloom, and the colour DRAINS to grey over 40 f (fact sheet row 5: greyed out, not erased).
- **Place:** memory (the step, rain). **Size / angle:** close (as 13); high (as 13).
- **Bands:** top: As 13. | middle: As 13. | bottom: As 13.
- **Faces:** dog: weak, eating (memory).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; as 13 (the lamp behind), then grey
- **Colour:** PRESENT: moonlit blue-grey, the lamp a warm rim. MEMORIES: each in its own original colour (rain blue, lamp amber, evening amber) draining to GREY over 40 f. 34: a warm glowing thought bubble above a cold dog. (bake mood `df_memory`)
- **Drawings:** REUSE 13 (B) with the memory treatment
- **Actors at the cut:** dog = thin_wet_eat_lying; bowl = bread; farmer_hand = on_rim_R; memory = vivid
- **Swap drawings on beats:** memory -> drain (f3114)
- **Clear of band:** As 13: face y 640-880; bowl y 860-1040; the band holds boards.

### Shot 31  (2.08 s, frames 3207-3331)  MEMORY OF A NIGHT OF MEAT, the dog's POV: the farmer's smiling face leaning in with the meat strip, the warm evening lamp behind him, draining to grey on 'meat'

- **Idea:** He didn't remember a single night of meat: the farmer's smile from the dog's eye line, the warm lamp, the meat held out, then grey.
- **Who / view:** From the dog's eye line on the boards: the farmer leaning in, three-quarter front, kind wide smile, the torn scarf on his shoulder, his ball hand offering the meat strip toward the lens; the amber sky and the house lamp behind his cap. Then MEMORY treatment: the drawing softened at the edges (vignette), a faint bloom, and the colour DRAINS to grey over 40 f (fact sheet row 5: greyed out, not erased).
- **Place:** memory (yard, dusk_amber, POV_EVENING). **Size / angle:** medium close: the farmer's face 380 px; low (the dog's eye line).
- **Bands:** top: The amber sky and the lamp behind his cap (y 210-460). | middle: His face x 560, y 600. | bottom: His arm and the strip y 860-1160; the band holds boards.
- **Faces:** farmer: kind wide smile (memory).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the house lamp behind his cap (amber), the amber sky; then grey
- **Colour:** PRESENT: moonlit blue-grey, the lamp a warm rim. MEMORIES: each in its own original colour (rain blue, lamp amber, evening amber) draining to GREY over 40 f. 34: a warm glowing thought bubble above a cold dog. (bake mood `df_memory`)
- **Big poses (own drawings):** farmer leaning in, offering the meat, from the dog's POV
- **Drawings:** NEW farmer POV lean-in with the meat strip (Farmyard camera POV_EVENING, dusk_amber)
- **Actors at the cut:** farmer = pov_lean_offer_smile; memory = vivid
- **Swap drawings on beats:** memory -> drain (f3275)
- **Clear of band:** Face y 420-780; the strip y 860-1160; the band holds boards.

### Shot 32  (1.47 s, frames 3332-3419)  LOW AT THE MESH, NIGHT: the dog lying in the dark run, chin on paws, the untouched bone in the chipped bowl before him

- **Idea:** Only one thought: chin on paws, he lies in the dark before the untouched bone, and his eyes slide up.
- **Who / view:** On the straw at his level through the open gate: the dog lying chin on his front paws, three-quarter front-right, lids half, pips flat; the chipped bowl in front of him with the raw bone in it, untouched. On 'thought' only his eyes slide up (the evening-3 eye slide, now in the dark).
- **Place:** yard (RUN_LOW_NIGHT). **Size / angle:** medium: the dog's head and shoulders 580 px; eye level (the dog's, on the straw).
- **Bands:** top: The kennel roof and the lamp's warm glow over it (y 210-440). | middle: His eyes x 520, y 760. | bottom: Paws and the bowl y 960-1200; the band holds straw.
- **Faces:** dog: sullen, eyes up.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind the kennel (warm rim on his ears and back); cool moon fill; catchlights
- **Colour:** PRESENT: moonlit blue-grey, the lamp a warm rim. MEMORIES: each in its own original colour (rain blue, lamp amber, evening amber) draining to GREY over 40 f. 34: a warm glowing thought bubble above a cold dog. (bake mood `df_yard_moon`)
- **Drawings:** NEW Farmyard camera RUN_LOW_NIGHT; NEW dog lying chin on paws, night + eyes-up variant; NEW bowl with the untouched bone (shared with 51-52)
- **Actors at the cut:** dog = lying_chin_paws_night; bowl = bone_untouched
- **Swap drawings on beats:** dog -> lying_eyes_up_night (f3368)
- **Clear of band:** Eyes y 700-820; paws and bowl y 960-1200; the band holds straw.

### Shot 33  (1.18 s, frames 3420-3490)  TOP-DOWN ON HIS HEAD: the black crown, the up ear and the folded ear, his eyes rolled up to the lens, and the first small thought dot rising

- **Idea:** In his head: from straight above, his eyes rolled up toward us, and the first small cartoon thought dot rises off his crown.
- **Who / view:** Straight down on the dog's head lying on his paws: the black crown with a gold lamp rim, the left ear up and the right ear folded, the tan pips, and both amber eyes rolled up toward the lens so the face reads (never a blank crown); the strip collar; straw around. A small white cartoon thought dot rises off his crown (top band).
- **Place:** yard (HEAD_TOP, night_moon). **Size / angle:** close: the head 600 px; top-down.
- **Bands:** top: The first thought dot (x 560, y 360). | middle: The head x 540, y 860. | bottom: Paws and straw; the band holds straw.
- **Faces:** dog: sullen, eyes up.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp's rim on his crown and ears; cool moon fill
- **Colour:** PRESENT: moonlit blue-grey, the lamp a warm rim. MEMORIES: each in its own original colour (rain blue, lamp amber, evening amber) draining to GREY over 40 f. 34: a warm glowing thought bubble above a cold dog. (bake mood `df_yard_moon`)
- **Drawings:** NEW dog head top-down, eyes up; NEW thought dots
- **Actors at the cut:** dog = head_top_eyes_up; thought = none
- **Swap drawings on beats:** thought -> dot1 (f3436)
- **Clear of band:** Head y 600-1120; dot y 300-420; the band holds straw.

### Shot 34  (2.35 s, frames 3491-3631)  MEDIUM, the dog lying in the cold dark run, a big warm cartoon thought bubble blooming in the top band: the evening-3 steak under the lifted basin

- **Idea:** Why didn't I get meat today? Above the cold dog, a warm thought bubble blooms with the steaming steak of evening 3; the raw bone lies right under his nose.
- **Who / view:** At his level: the dog lying in the dark run, three-quarter front-left, chin on paws, eyes up and to the right toward the bubble, the raw bone in the chipped bowl under his nose. In the top band a white cartoon thought bubble (soft edge, three trailing dots down to his head) holding a small warm picture: the steak steaming on the blue-check cloth under the lifted basin, lit gold.
- **Place:** yard (BUBBLE_MED, night_moon). **Size / angle:** medium: the dog lying 540 px; the bubble 640 px in the top band; eye level (the dog's).
- **Bands:** top: The thought bubble x 560, y 240-640. | middle: The dog's eyes x 420, y 880. | bottom: Paws and the bowl y 1040-1240; the band is the DARK, COOL straw floor in shadow (behind the red MEAT).
- **Faces:** dog: longing.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind the kennel (warm rim), cool moon fill; the bubble self-lit warm
- **Colour:** PRESENT: moonlit blue-grey, the lamp a warm rim. MEMORIES: each in its own original colour (rain blue, lamp amber, evening amber) draining to GREY over 40 f. 34: a warm glowing thought bubble above a cold dog. (bake mood `df_yard_moon`)
- **Drawings:** NEW Farmyard camera BUBBLE_MED; NEW dog lying eyes up-right, night; NEW thought bubble with the evening-3 steak picture
- **Actors at the cut:** dog = lying_eyes_up_right_night; thought = dots; bowl = bone_untouched
- **Swap drawings on beats:** thought -> bubble_steak (f3532)
- **Clear of band:** Bubble y 240-640; the dog's face y 760-1000; bowl y 1040-1240; the band y 1290-1440 is DARK cool straw (field for the red MEAT).

## Batch C: Artist C - the one bone and the bite (24-27, in A's yard: the REVEAL and the MAIN TURN), the lesson: the match cut (35 in A's yard from CRATE_SIDE, 36 in C's kitchen, one owner) and the lesson kitchen (36-48: the gasp, the tiers, asleep at the stove, the three mornings, the 80/20 tiffin), and the moral's return to the yard (49-51; A keeps the last frame 52); C owns cast_C.LessonKitchen and poses A's mother and son

**Sets:** renders A's Farmyard from EVENING_LOCK (24, night_moon), OTS_DOG_GATE, LIP_ECU, OTS_FARMER_HIGH, CRATE_SIDE, YARD_HIGH side, STEP_LOW, BOWL_CLOSE; builds the LESSON KITCHEN as one 3D layout (cast_C.LessonKitchen) with cameras KT_SIDE, KT_TABLE, KT_SON_CLOSE, KT_COUNTER, KT_STOVE, KT_NIGHT_COUNTER, KT_TIERS_HIGH, KT_SON_PHONE, KT_EYES, KT_SON_FRONT and light states morning, bright, predawn, night, overcast.

**Cast and props to build:** the tiffin's contents (rice, dal, carrot flowers, heart paratha, steam), the phone (blank glow), the stove and pot, the wall clock (ticks only), the apron; every mother and son pose per camera from A's API.

### Shot 24  (1.70 s, frames 2475-2576)  EVENING_LOCK AGAIN, IN COOL NIGHT LIGHT: the farmer lifts the basin slowly and plainly; under it, in the chipped bowl, one raw bone

- **Idea:** The same set, the same camera as the three evenings, but in cool dim light and with no flourish: he lifts the basin slowly, with a small hopeful smile, and under it lies one raw bone.
- **Who / view:** THE LOCKED EVENING COMPOSITION (EVENING_LOCK in the Farmyard): the farmer kneeling front right chest-up, the kennel gate open, the dog mid-ground left, the bowl between them at y 950-1160; the house lamp behind the dog; the sky above the run's roof. Night: cool moonlight, the house lamp a small warm point behind the dog; the farmer kneeling, the torn scarf on his SHOULDER (no napkin), his ball hand on the basin; the dog (fed15) sitting, looking at the basin. The lift: the basin rises slowly to his chest (not high), and in the chipped bowl on the cloth lies ONE big raw knuckle bone. The dog's ears flatten (the inspector look).
- **Place:** yard (EVENING_LOCK, night_moon). **Size / angle:** medium (as 16); eye level (as 16).
- **Bands:** top: As 16, the sky deep blue with the moon. | middle: As 16. | bottom: As 16; the bowl y 960-1120.
- **Faces:** farmer: small hopeful smile (real); dog: inspector, ears flattening.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; cool moonlight from above-behind; the house lamp small and warm BEHIND the dog (rim on his ears); faces lit by a soft cool fill, catchlights kept
- **Colour:** 20-21 the kitchen at night: OIL-LAMP ORANGE, deep warm browns, the tin's dull silver. 22-24 COOL DIM BLUE: the yard at late dusk, the house lamp lower; 24 cool moonlight on the set, the lamp a small warm point behind. (bake mood `df_yard_moon`)
- **Big poses (own drawings):** farmer kneeling, plain basin lift to the chest, small hopeful smile; dog sitting, inspector look with ears flattening
- **Drawings:** NEW light state night_moon on EVENING_LOCK; NEW farmer plain basin lift with a small hopeful smile (scarf on shoulder); NEW dog sitting night + inspector ears-flat variant; NEW bowl with one raw bone on the cloth
- **Actors at the cut:** farmer = kneel_basin_down_34FL; dog = sit_34F_night; bowl = covered; yard = night_moon
- **Swap drawings on beats:** farmer -> plain_lift_hope_smile (f2490); bowl -> one_bone (f2490); dog -> inspector_ears_flat (f2530)
- **Clear of band:** As 16; the bone y 990-1090; the band y 1290-1440 is the COOL DARK yard boards in shadow behind the red BONE.

### Shot 25  (1.95 s, frames 2577-2693)  OVER THE DOG'S HEAD, low at the gate: the dog's cheek and folded ear big at the lower left, the farmer kneeling, holding the raw bone out in his ball hand, smiling

- **Idea:** He holds the bone out with a smile, and the dog's ears go flat.
- **Who / view:** From just behind the dog's left shoulder at his head height: the dog's head in the lower-left foreground, three-quarter rear so his cheek, the tan pip and his left eye show, the folded right ear and the collar; the farmer kneeling at the open gate, three-quarter front-right, holding the raw bone out toward the dog in his right ball hand at chest height, a small real smile, the torn scarf on his shoulder. On 'smile' the dog's ears go flat and his eye hardens.
- **Place:** yard (OTS_DOG_GATE, night_moon). **Size / angle:** medium close: the farmer's face 320 px; the dog's head 480 px in the lower-left foreground; low (the dog's head height).
- **Bands:** top: The lamp on the house wall behind the farmer (x 760, y 300); the night sky. | middle: Farmer's face x 700, y 560; the bone x 520, y 820. | bottom: The dog's head and neck y 860-1300 in the lower left, running off the bottom; the band holds the dog's neck fur only.
- **Faces:** farmer: small real smile; dog: freeze (ears flat, eye hard).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the house lamp BEHIND the farmer (warm rim on the cap and the bone); cool moon fill on his face; a cool rim on the dog's ear
- **Colour:** COLD MOON BLUE with the lamp behind as a thin warm rim; 27 THE DARKEST FRAME of the video (luma p0.5 <= 13, mean >= 30). (bake mood `df_yard_moon`)
- **Big poses (own drawings):** farmer kneeling, holding the bone out, smiling; dog three-quarter rear at the gate + ears-flat
- **Drawings:** NEW Farmyard camera OTS_DOG_GATE; NEW farmer kneeling, bone held out, small smile; NEW dog OTS three-quarter rear night + ears-flat variant
- **Actors at the cut:** dog = ots_34rear_night; farmer = kneel_hold_bone_smile
- **Swap drawings on beats:** dog -> ots_ears_flat (f2625)
- **Clear of band:** Farmer's face y 400-720; bone y 760-880; the dog's head y 860-1300 (fur only in y 1290-1300); the band holds fur.

### Shot 26  (0.90 s, frames 2694-2747)  EXTREME CLOSE, profile low: the dog's muzzle, one lip lifting off a tooth, the white at the corner of his eye

- **Idea:** The warning nobody sees: the lip lifts off one tooth and the white shows at the corner of his eye.
- **Who / view:** Profile, very close: the dog's black-and-tan muzzle, the upper lip lifted off one canine (cartoon tooth, clean), the nose wrinkled, the tan pip pulled down, the eye with white showing at the corner; the farmer's ball hand with the bone soft at the right edge.
- **Place:** yard (night_moon). **Size / angle:** extreme close: muzzle and eye 640 px; eye level (the dog's).
- **Bands:** top: Night sky and the lamp's blur (y 210-500). | middle: The muzzle x 480, y 760; the eye x 330, y 600. | bottom: His jaw and neck; the band holds neck fur.
- **Faces:** dog: warning (lip lift, whale eye).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind (warm rim on the muzzle line), cool moon fill
- **Colour:** COLD MOON BLUE with the lamp behind as a thin warm rim; 27 THE DARKEST FRAME of the video (luma p0.5 <= 13, mean >= 30). (bake mood `df_yard_moon`)
- **Big poses (own drawings):** dog lip-lift profile ECU
- **Drawings:** NEW dog lip-lift ECU profile
- **Actors at the cut:** dog = lip_lift_profile_R
- **Clear of band:** Muzzle y 600-920; eye y 540-660; the band holds neck fur.

### Shot 27  (2.48 s, frames 2748-2896)  HIGH OVER THE FARMER'S SHOULDER: the snap at the gate below, jaws on his ball hand, the raw bone tumbling; the farmer's cheek, moustache and cap at the top edge

- **Idea:** The dog bites the hand that saved him. The bone falls into the straw; the hand comes back to the chest; the dog backs into the kennel's shadow.
- **Who / view:** From high over the farmer's right shoulder: his cap, ear, cheek, the tip of his grey moustache and a raised brow at the top edge (three-quarter rear-left, never a blank back), his right arm reaching down through the gate; below, the dog three-quarter front, up-facing, jaws closed on the ball hand, ears pinned; the raw bone tumbling to the straw. The aftermath drawing: the hand pulled back to his chest (out of the bite), the dog backed into the kennel's dark mouth, eyes hard, the bone lying in the straw.
- **Place:** yard (OTS_FARMER_HIGH, night_moon, darkest). **Size / angle:** medium: the dog 440 px below; the farmer's head and shoulder 420 px at the top; high.
- **Bands:** top: The farmer's cap, cheek and shoulder (y 210-560). | middle: The bite x 520, y 860; the dog's face x 460, y 960. | bottom: The straw, the bone, the kennel's dark mouth y 1080-1920; the band holds straw in shadow.
- **Faces:** farmer: shock, then hurt; dog: hard, ears pinned.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; THE DARKEST FRAME: cool moon from above-behind the kennel, the house lamp behind the farmer as a thin warm rim on his cap and cheek; luma p0.5 <= 13, mean >= 30; catchlight on the dog's eye
- **Colour:** COLD MOON BLUE with the lamp behind as a thin warm rim; 27 THE DARKEST FRAME of the video (luma p0.5 <= 13, mean >= 30). (bake mood `df_yard_moon_dark`)
- **Big poses (own drawings):** farmer three-quarter rear high, reaching through the gate + hand-back; dog snap up-facing + backed into shadow
- **Drawings:** NEW Farmyard camera OTS_FARMER_HIGH; NEW farmer high three-quarter rear reaching + hand-back variant; NEW dog snap up-facing + backed-in-shadow variant
- **Actors at the cut:** farmer = ots_high_reach; dog = snap_up_34F; bone = falling
- **Swap drawings on beats:** farmer -> ots_high_hand_back (f2802); dog -> backed_in_shadow (f2802); bone -> in_straw (f2802)
- **Clear of band:** The bite y 780-940; the dog's face y 880-1060; the band holds straw in deep shadow.

### Shot 35  (1.37 s, frames 3632-3713)  SIDE-ON AT CRATE HEIGHT: the farmer's scarf-bandaged ball hand setting the chipped bowl down on the crate, the lamp at the left; the dog's face soft behind the mesh

- **Idea:** The next evening he still sets the bowl down, with a bandaged hand. (The outgoing half of the match cut.)
- **Who / view:** Side-on at the height of the crate top: the farmer's right ball hand, wrapped in the red-check scarf bandage, coming from the right and lowering the chipped bowl onto the blue-check cloth (bowl centre x 420, y 900, 320 px wide), the house lamp at the LEFT edge; behind, soft, the dog's face three-quarter front behind the mesh, watching.
- **Place:** yard (CRATE_SIDE, night_moon). **Size / angle:** insert: the hand and bowl 360 px at x 420, y 900; the dog's face 380 px soft behind; eye level (crate height).
- **Bands:** top: The lamp glow at the left (x 120, y 400); the mesh and the dark run. | middle: The bowl x 420, y 900; the dog's face x 700, y 640 (soft). | bottom: The crate and cloth y 960-1300; the band holds the crate's slats.
- **Faces:** dog: watching (soft).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the house lamp at the LEFT behind the bowl (warm rim on the bowl and the bandage); cool fill
- **Colour:** 35 the yard at night, lamp from the LEFT; 36 the match: the lesson kitchen in WARM CREAM MORNING SUN from the LEFT window; teal (mother), grey (son), steel; 39 brighter; 40 PRE-DAWN BLUE window with the stove's orange. (bake mood `df_yard_moon`)
- **Overlays:** source_tag 'Frederick & Loewenstein, 1999'
- **Drawings:** NEW Farmyard camera CRATE_SIDE (C renders A's layout); NEW farmer bandaged hand setting the bowl down, side-on; NEW dog soft behind the mesh (from A's figure)
- **Actors at the cut:** farmer_hand = bandaged_set_bowl_side; dog = soft_behind_mesh; bowl = bone_untouched
- **Swap drawings on beats:** bowl -> down (f3682)
- **Clear of band:** Hand and bowl y 760-1040; the band holds crate slats.

### Shot 36  (1.97 s, frames 3714-3831)  MATCH CUT, SIDE-ON AT TABLE HEIGHT: the mother's ball hand setting a 1-tier steel tiffin down at the same spot, the window at the left; rack to the son's face at the far end

- **Idea:** Match cut: the bandaged hand and the bowl become a mother's hand setting a one-tier tiffin on a kitchen table, same angle, same light side; across the table her son looks up from his phone.
- **Who / view:** Side-on at table height: the mother's ball hand (teal sleeve pushed up) from the right setting a one-tier steel tiffin down on the table (centre x 420, y 900, 330 px), morning sun through the window at the LEFT; her face high at the right edge, three-quarter front-left, a small warm smile, low bun with a loose strand; at the far end of the table, soft, her son three-quarter front-right lifting his eyes from his phone.
- **Place:** lesson (KT_SIDE, morning). **Size / angle:** insert: the hand and tiffin 340 px at x 420, y 900; the mother's face top right 300 px; the son 260 px far left soft; eye level (table height).
- **Bands:** top: The window's morning glow at the left (x 140, y 360); her face at the right (x 860, y 420). | middle: The tiffin x 420, y 900; the son x 260, y 640 (soft). | bottom: The table top y 960-1300; the band holds the table edge.
- **Faces:** mother: small warm smile; son: curious.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the morning sun through the LEFT window behind the tiffin (cream-gold rim on the steel); warm fill
- **Colour:** 35 the yard at night, lamp from the LEFT; 36 the match: the lesson kitchen in WARM CREAM MORNING SUN from the LEFT window; teal (mother), grey (son), steel; 39 brighter; 40 PRE-DAWN BLUE window with the stove's orange. (bake mood `df_kitchen_morning`)
- **Overlays:** source_tag 'Frederick & Loewenstein, 1999'
- **Big poses (own drawings):** mother setting the tiffin down (side-on hand + face high right)
- **Drawings:** NEW LESSON KITCHEN layout (cast_C.LessonKitchen) camera KT_SIDE, light morning; NEW mother hand + face, setting the tiffin; NEW son far, phone, three-quarter front-right + looking-up variant; REUSE the tiffin (dog_cast.tiffin, tiers=1)
- **Actors at the cut:** mother = set_tiffin_side_34FL; son = far_phone_34FR; tiffin = tiers1
- **Swap drawings on beats:** son -> look_up_curious (f3750)
- **Clear of band:** Tiffin y 760-1040; her face y 280-560; the band holds the table edge.

### Shot 37  (1.58 s, frames 3832-3926)  KT_TABLE, morning 1: the son big at the table front-left, the mother behind the counter right sliding the one-tier tiffin to him

- **Idea:** Day one: she slides the tiffin over; he puts his phone face down and reaches for it with both hands.
- **Who / view:** THE LOCKED TABLE COMPOSITION (KT_TABLE in the lesson kitchen): the son seated at the table front-left, big, chest-up three-quarter front-right; the mother behind the counter at the right, smaller, three-quarter front-left; the window behind the counter (morning sun); the tiffin crosses between them on the table at y 1000-1180. Morning 1: the son puts his phone face down, eyes on the tiffin, both ball hands reaching; the mother smiling, sliding the one-tier tiffin with one ball hand.
- **Place:** lesson (KT_TABLE, morning). **Size / angle:** medium: the son chest-up 500 px front-left; the mother 300 px behind right; eye level.
- **Bands:** top: The window and the counter shelf (y 210-480); the mother's face x 820, y 470. | middle: The son's face x 340, y 600 (300 px). | bottom: The tiffin y 1000-1180 and his hands y 980-1150; the band holds the table's near edge.
- **Faces:** son: eager; mother: warm smile.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the morning sun through the window behind the mother (cream-gold), rim on both heads; warm fill
- **Colour:** 35 the yard at night, lamp from the LEFT; 36 the match: the lesson kitchen in WARM CREAM MORNING SUN from the LEFT window; teal (mother), grey (son), steel; 39 brighter; 40 PRE-DAWN BLUE window with the stove's orange. (bake mood `df_kitchen_morning`)
- **Overlays:** source_tag 'Frederick & Loewenstein, 1999'
- **Big poses (own drawings):** son seated, reaching with both hands (phone face down); mother behind the counter, sliding
- **Drawings:** NEW KT_TABLE camera; NEW son seated three-quarter front-right, morning 1 + reach; NEW mother behind the counter sliding
- **Actors at the cut:** son = table_34FR_morning1; mother = counter_slide_34FL; tiffin = tiers1
- **Swap drawings on beats:** son -> phone_down_reach (f3885); tiffin -> slid (f3885)
- **Clear of band:** Son's face y 450-750; hands y 980-1150; tiffin y 1000-1180; the band holds the table edge.

### Shot 38  (1.95 s, frames 3927-4043)  CLOSE ON THE SON, slightly low: he opens the lid; both ball hands fly to his cheeks, eyes shut in bliss, steam curling; the mother's small proud smile soft behind

- **Idea:** Every bit of care feels like a gift: he opens it and both hands fly to his cheeks, eyes shut in bliss.
- **Who / view:** Close, slightly low: the son three-quarter front-left, the open tiffin under his chin steaming; on 'gift' both ball hands at his cheeks (y 700-850), eyes shut, shoulders up, the steam curling round his face; the mother soft behind at the counter, a small proud smile.
- **Place:** lesson (KT_SON_CLOSE, morning). **Size / angle:** close: the son's head and shoulders 560 px; low (slight).
- **Bands:** top: The window glow and the mother soft (y 210-520). | middle: His face x 520, y 700. | bottom: The open tiffin y 960-1150; the band holds his hoodie.
- **Faces:** son: bliss; mother: proud smile.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the window behind him (cream-gold rim on his hair); warm fill; steam backlit
- **Colour:** 35 the yard at night, lamp from the LEFT; 36 the match: the lesson kitchen in WARM CREAM MORNING SUN from the LEFT window; teal (mother), grey (son), steel; 39 brighter; 40 PRE-DAWN BLUE window with the stove's orange. (bake mood `df_kitchen_morning`)
- **Overlays:** source_tag 'Frederick & Loewenstein, 1999'
- **Big poses (own drawings):** son cheek-hands bliss, three-quarter front-left close
- **Drawings:** NEW son close opening the lid + cheek-hands bliss; NEW mother soft proud (background)
- **Actors at the cut:** son = open_lid_34FL; mother = soft_proud
- **Swap drawings on beats:** son -> cheek_hands_bliss (f3992)
- **Clear of band:** Hands at his cheeks y 700-850; face y 520-880; tiffin y 960-1150; the band holds the hoodie.

### Shot 39  (2.40 s, frames 4044-4187)  KT_COUNTER, three-quarter from the son's side: the mother at the counter, the tiffin stack in front; a tier added on each 'extra'

- **Idea:** Extra effort, extra love: a tier of carrots cut into tiny flowers (she squints over the knife), then a heart-shaped paratha (she sets it in with both hands and a soft smile).
- **Who / view:** At the counter, three-quarter from the table side: the mother chest-up in her teal top and a plain oatmeal apron, low bun and loose strand; the steel tiffin in front of her on the counter. 'effort': a carrot-flower tier set on, her face a knife squint with the tongue at the corner of her mouth. 'love': a heart-shaped paratha tier set on with both ball hands, a soft smile. The stack reads 1 -> 2 -> 3 tiers.
- **Place:** lesson (KT_COUNTER, morning, brighter). **Size / angle:** medium: the mother chest-up 520 px; the tiffin 260 px front; eye level.
- **Bands:** top: The window and the shelf (y 210-460). | middle: Her face x 640, y 560. | bottom: The tiffin stack y 880-1200 and her hands y 900-1150; the band holds the counter front.
- **Faces:** mother: knife squint, then soft smile.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the morning window behind her (brighter cream), rim on the bun and the steel
- **Colour:** 35 the yard at night, lamp from the LEFT; 36 the match: the lesson kitchen in WARM CREAM MORNING SUN from the LEFT window; teal (mother), grey (son), steel; 39 brighter; 40 PRE-DAWN BLUE window with the stove's orange. (bake mood `df_kitchen_bright`)
- **Overlays:** source_tag 'Frederick & Loewenstein, 1999'
- **Big poses (own drawings):** mother at the counter (apron): knife squint; mother setting the heart tier with both hands
- **Drawings:** NEW KT_COUNTER camera; NEW mother counter knife-squint + heart-setting; REUSE tiffin tiers 1-3 (dog_cast) + NEW contents: carrot flowers, heart paratha
- **Actors at the cut:** mother = counter_34FR_apron; tiffin = tiers1_open
- **Swap drawings on beats:** mother -> knife_squint (f4068); tiffin -> tiers2_carrot (f4068); mother -> heart_soft_smile (f4122); tiffin -> tiers3_heart (f4122)
- **Clear of band:** Face y 420-720; tiers y 880-1200; hands y 900-1150; the band holds the counter front.

### Shot 40  (1.30 s, frames 4188-4265)  HARD CUT, THE STOVE SIDE, PRE-DAWN: the window dark blue, a wall clock with no numerals at about five; she stands at the stove stirring, asleep on her feet

- **Idea:** Extra time: hard cut to before dawn: she stands at the stove fast asleep on her feet, head drooping, mouth open, the spoon still stirring; then a jolt awake, and she stirs on. Four tiers wait on the counter.
- **Who / view:** From the stove side: the mother chest-up three-quarter front-left at the stove, head drooped 30 degrees, eyes shut, mouth open, one ball hand stirring a pot (a 2-drawing stir); behind her the window dark pre-dawn blue and a round wall clock with tick marks only, hands at about five; on the counter the four-tier tiffin.
- **Place:** lesson (KT_STOVE, pre-dawn). **Size / angle:** medium: the mother chest-up 540 px; low (slight: from the counter top, so the drooped face reads from below).
- **Bands:** top: The dark window and the clock (y 210-520). | middle: Her face x 560, y 640. | bottom: The pot and her stirring hand y 900-1180; the band holds the stove front.
- **Faces:** mother: asleep on her feet, then jolted awake.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the stove's orange glow from below-front and the dark blue window BEHIND her (cool rim); the steam lit orange
- **Colour:** 35 the yard at night, lamp from the LEFT; 36 the match: the lesson kitchen in WARM CREAM MORNING SUN from the LEFT window; teal (mother), grey (son), steel; 39 brighter; 40 PRE-DAWN BLUE window with the stove's orange. (bake mood `df_kitchen_predawn`)
- **Overlays:** source_tag 'Frederick & Loewenstein, 1999'
- **Big poses (own drawings):** mother asleep on her feet stirring (2 drawings); mother jolted awake
- **Drawings:** NEW KT_STOVE camera + light predawn; NEW mother asleep stirring (2) + jolt; NEW wall clock (ticks only); REUSE tiffin tiers=4
- **Actors at the cut:** mother = ['asleep_stir_a', 'asleep_stir_b']; tiffin = tiers4
- **Swap drawings on beats:** mother -> jolt_awake_stir (f4225)
- **Clear of band:** Face y 500-780; pot and hand y 900-1180; the band holds the stove front.

### Shot 41  (1.72 s, frames 4266-4368)  KT_TABLE, morning 2: the son with his phone up in one hand; he smiles and nods, glancing up

- **Idea:** But slowly: the same table, another morning; now the phone is in his hand, and he smiles and nods with a glance.
- **Who / view:** THE LOCKED TABLE COMPOSITION (KT_TABLE in the lesson kitchen): the son seated at the table front-left, big, chest-up three-quarter front-right; the mother behind the counter at the right, smaller, three-quarter front-left; the window behind the counter (morning sun); the tiffin crosses between them on the table at y 1000-1180. Morning 2: the son holds his phone up in one ball hand (blank cool glow), earbuds in; the four-tier tiffin slides over; on 'gifts' he glances up, smiles and nods once.
- **Place:** lesson (KT_TABLE, morning). **Size / angle:** medium (as 37); eye level (as 37).
- **Bands:** top: As 37. | middle: As 37. | bottom: As 37.
- **Faces:** son: polite nod; mother: warm.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; as 37, a touch cooler
- **Colour:** The SAME MORNING LIGHT three times (the sameness is the point), a touch cooler each morning; the table's near edge in cool shadow for the red EXPECTED. (bake mood `df_kitchen_morning`)
- **Overlays:** source_tag 'Lucas et al., 2003'
- **Big poses (own drawings):** son seated with the phone up (morning 2) + nod
- **Drawings:** NEW son seated with phone up + nod-glance
- **Actors at the cut:** son = table_phone_up; mother = counter_slide_34FL; tiffin = tiers4
- **Swap drawings on beats:** son -> nod_glance_phone (f4324)
- **Clear of band:** As 37: son's face y 450-750, the phone hand y 700-900, the tiffin y 1000-1180; the band holds the table's near edge.

### Shot 42  (1.80 s, frames 4369-4476)  KT_TABLE, morning 3: he takes the tiffin without looking up

- **Idea:** Gifts become normal: he takes it without looking up from the phone; her smile fades a notch.
- **Who / view:** THE LOCKED TABLE COMPOSITION (KT_TABLE in the lesson kitchen): the son seated at the table front-left, big, chest-up three-quarter front-right; the mother behind the counter at the right, smaller, three-quarter front-left; the window behind the counter (morning sun); the tiffin crosses between them on the table at y 1000-1180. Morning 3: the son's eyes on the phone, his free ball hand closing on the tiffin's handle without looking; the mother's smile fades a notch on the second 'normal'.
- **Place:** lesson (KT_TABLE, morning). **Size / angle:** medium (as 37); eye level (as 37).
- **Bands:** top: As 37. | middle: As 37. | bottom: As 37; the near table edge in cool shadow (field for the red EXPECTED at f4447).
- **Faces:** son: absorbed; mother: smile fading.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; as 37, a little cooler again
- **Colour:** The SAME MORNING LIGHT three times (the sameness is the point), a touch cooler each morning; the table's near edge in cool shadow for the red EXPECTED. (bake mood `df_kitchen_morning`)
- **Overlays:** source_tag 'Lucas et al., 2003'
- **Drawings:** NEW son take-without-looking; NEW mother watching + smile-fade
- **Actors at the cut:** son = take_no_look; mother = counter_watch; tiffin = tiers4
- **Swap drawings on beats:** mother -> smile_fade (f4430)
- **Clear of band:** As 37; the band y 1290-1440 is the near table edge in COOL shadow (dark field for the red EXPECTED).

### Shot 43  (1.93 s, frames 4477-4592)  KT_TABLE, morning 4: his palm held out sideways while he scrolls; she puts the tiffin in it; he slides yesterday's empty one back without looking

- **Idea:** Normal becomes expected: still scrolling, he holds one open palm out sideways; she puts the tiffin in it; without looking he slides yesterday's empty tiffin back across the table to her, the exact push the dog gave the bowl. She looks at it.
- **Who / view:** THE LOCKED TABLE COMPOSITION (KT_TABLE in the lesson kitchen): the son seated at the table front-left, big, chest-up three-quarter front-right; the mother behind the counter at the right, smaller, three-quarter front-left; the window behind the counter (morning sun); the tiffin crosses between them on the table at y 1000-1180. Morning 4, a touch cooler: the son's eyes on the phone, his free arm fully extended to the side, ball hand open palm-up; the mother places the full tiffin in it; then he slides yesterday's EMPTY tiffin across the table toward her without looking (30 px, 3 drawings, the direction of the dog's push); she looks down at it.
- **Place:** lesson (KT_TABLE, morning, cooler). **Size / angle:** medium (as 37); eye level (as 37).
- **Bands:** top: As 37. | middle: As 37; his extended arm x 120-420, y 760. | bottom: The tiffins y 1000-1180; the band is the near table edge in COOL shadow (behind the red EXPECTED).
- **Faces:** son: absorbed; mother: flat look at the empty tiffin.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; as 37, cooler
- **Colour:** The SAME MORNING LIGHT three times (the sameness is the point), a touch cooler each morning; the table's near edge in cool shadow for the red EXPECTED. (bake mood `df_kitchen_morning_cool`)
- **Overlays:** source_tag 'Lucas et al., 2003'
- **Big poses (own drawings):** son arm out sideways, palm up, scrolling; son slide-back (3 drawings); mother placing + flat look
- **Drawings:** NEW son palm-out scrolling + slide-back (3); NEW mother placing in the palm + flat look; REUSE empty tiffin
- **Actors at the cut:** son = palm_out_scroll; mother = counter_hold_tiffin; tiffin = tiers4; tiffin_empty = yesterday
- **Swap drawings on beats:** mother -> place_in_palm (f4493); son -> palm_out_full (f4493); son -> slide_back_no_look (f4530); tiffin_empty -> slid_back (f4530); mother -> flat_look_down (f4560)
- **Clear of band:** Arm y 700-820; tiffins y 1000-1180; the band is the near table edge in COOL shadow.

### Shot 44  (1.42 s, frames 4593-4677)  LOW ACROSS THE NIGHT COUNTER: the mother tired, four tiers packed; she lifts the empty fifth tier and sets it on the stack anyway

- **Idea:** Then one day you can only give 80%: late at night, tired, she packs four tiers, lifts the fifth, finds nothing to put in it, and sets it on top anyway.
- **Who / view:** Low across the counter at night: the mother chest-up three-quarter front-left, apron on, a loose strand across her tired face, holding the empty fifth steel tier at her chest and looking into it; four full tiers stacked on the counter in front; a dark window behind with one warm under-cabinet light strip. On 'you' she sets the empty tier on top of the stack.
- **Place:** lesson (KT_NIGHT_COUNTER, night). **Size / angle:** medium: the mother chest-up 540 px; low (counter height).
- **Bands:** top: The dark window and the light strip (y 210-460). | middle: Her face x 600, y 600. | bottom: The stack y 900-1220; the band holds the counter front.
- **Faces:** mother: tired, quiet.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the warm under-cabinet strip BEHIND the stack and the dark blue window behind her (cool rim); a soft warm fill on her face
- **Colour:** QUIET: 44 the kitchen at NIGHT, cool blue with one under-cabinet warm strip; 45-48 FLAT OVERCAST TEAL-GREY daylight, no comic warmth; the steam the only warm glow. (bake mood `df_kitchen_night`)
- **Overlays:** source_tag 'Kahneman & Tversky, 1979'
- **Big poses (own drawings):** mother at night holding the empty fifth tier
- **Drawings:** NEW KT_NIGHT_COUNTER camera + light night; NEW mother at night holding the empty tier + set-on-top; REUSE tiffin tiers=5 (top empty)
- **Actors at the cut:** mother = night_hold_empty_tier; tiffin = tiers4_full
- **Swap drawings on beats:** mother -> set_empty_on_top (f4646); tiffin -> tiers5_top_empty (f4646)
- **Clear of band:** Face y 460-760; stack y 900-1220; the band holds the counter front.

### Shot 45  (2.03 s, frames 4678-4799)  HIGH OVER THE TABLE FROM THE MOTHER'S SIDE: the five tiers opened in a row, four full and steaming, the fifth bare steel; the son at the far end, eyes on his phone

- **Idea:** 80%: the five tiers open in a row, four full and steaming, one bare: the number drawn as the tiffin. Beyond them, the son looks at his phone.
- **Who / view:** High from the mother's side of the table: the five opened steel tiers in a row across the middle (rice, dal, carrot flowers, the heart paratha, and the fifth empty, bare steel catching the light), the four full ones steaming; beyond them at the far end the son chest-up three-quarter front, head bowed to his phone, his face readable from above.
- **Place:** lesson (KT_TIERS_HIGH, overcast day). **Size / angle:** medium: the row of tiers 900 px across; the son chest-up 330 px far; high.
- **Bands:** top: The son at the far end (y 260-620). | middle: The row of tiers y 760-1000. | bottom: The table's near edge y 1060-1920; the band holds the bare table.
- **Faces:** son: absorbed in the phone.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; flat overcast daylight from the window BEHIND the son (cool rim); the steam glows
- **Colour:** QUIET: 44 the kitchen at NIGHT, cool blue with one under-cabinet warm strip; 45-48 FLAT OVERCAST TEAL-GREY daylight, no comic warmth; the steam the only warm glow. (bake mood `df_kitchen_overcast`)
- **Overlays:** source_tag 'Kahneman & Tversky, 1979'
- **Drawings:** NEW KT_TIERS_HIGH camera + light overcast; NEW five tiers opened in a row (4 full + 1 bare); NEW son far, head down to the phone
- **Actors at the cut:** son = far_phone_head_down; tiffin = row5_four_full; steam = loop
- **Swap drawings on beats:** steam -> swell (f4720)
- **Clear of band:** Tiers y 760-1000; son y 260-620; the band holds the bare table.

### Shot 46  (2.02 s, frames 4800-4920)  CLOSE ON THE SON, eye level: the phone's glow on his face, the four steaming tiers soft in the foreground, ignored

- **Idea:** They don't see the 80% you gave: steam curls up past his face, and his eyes stay on the phone.
- **Who / view:** At his eye level: the son three-quarter front-right, earbuds in, eyes down on the phone (its blank cool glow on his face); in the foreground, soft, the rims of four full steaming tiers. On '80%' the steam curls up past his face; his eyes do not move.
- **Place:** lesson (KT_SON_PHONE, overcast). **Size / angle:** close: the son's head 560 px; eye level.
- **Bands:** top: The window (y 210-460). | middle: His face x 560, y 680. | bottom: The soft tiers y 1000-1250; the band holds the soft table.
- **Faces:** son: absorbed (eyes down).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the overcast window behind him (cool rim on the hair); the phone's cool glow from below
- **Colour:** QUIET: 44 the kitchen at NIGHT, cool blue with one under-cabinet warm strip; 45-48 FLAT OVERCAST TEAL-GREY daylight, no comic warmth; the steam the only warm glow. (bake mood `df_kitchen_overcast`)
- **Overlays:** source_tag 'Kahneman & Tversky, 1979'
- **Drawings:** NEW son close on the phone, three-quarter front-right
- **Actors at the cut:** son = close_phone_34FR; steam = loop
- **Swap drawings on beats:** steam -> curl_past (f4822)
- **Clear of band:** Face y 500-860; tiers y 1000-1250; the band holds the soft table.

### Shot 47  (0.93 s, frames 4921-4976)  EXTREME CLOSE ON HIS EYES: for the first time they leave the phone and slide up to the right

- **Idea:** They only see: for the first time, his eyes leave the phone, toward the one empty tier.
- **Who / view:** Very close on the son's eyes and brows, three-quarter front-right; the eyes already sliding up and to the right off the phone's glow (drawn at the cut), a little frown starting.
- **Place:** lesson (overcast). **Size / angle:** extreme close: eyes and brows across 700 px; eye level.
- **Bands:** top: His hair and brow (y 210-520). | middle: His eyes y 640-780. | bottom: His cheeks; the band holds his hoodie collar.
- **Faces:** son: noticing, a small frown.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the window behind (cool), a warm bounce from the steam
- **Colour:** QUIET: 44 the kitchen at NIGHT, cool blue with one under-cabinet warm strip; 45-48 FLAT OVERCAST TEAL-GREY daylight, no comic warmth; the steam the only warm glow. (bake mood `df_kitchen_overcast`)
- **Drawings:** NEW son eyes ECU sliding up
- **Actors at the cut:** son = eyes_ecu_slide_up
- **Clear of band:** Eyes y 600-820; the band holds the hoodie collar.

### Shot 48  (2.20 s, frames 4977-5108)  MEDIUM ON THE SON FROM ACROSS THE TABLE: he lifts only the empty top tier and looks into it; the four full tiers stand before him ignored; the mother soft in the doorway behind

- **Idea:** They only see the 20% you didn't: he lifts only the empty tier and looks into it; behind him, the mother in the doorway.
- **Who / view:** Across the table at eye level: the son chest-up three-quarter front-left, holding the empty top steel tier up at his chest in both ball hands and looking down into it; the four full tiers on the table before him, steaming, ignored; behind him, soft, the mother in the doorway, three-quarter front, still, quiet.
- **Place:** lesson (KT_SON_FRONT, overcast). **Size / angle:** medium: the son chest-up 520 px; the mother 260 px soft far; eye level.
- **Bands:** top: The doorway and the mother soft (y 240-640). | middle: His face x 520, y 620; the empty tier x 520, y 860. | bottom: The four full tiers y 1000-1250; the band holds the table.
- **Faces:** son: looking into the empty tier (plain); mother: quiet.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the overcast window behind the mother (cool rim on both), flat fill
- **Colour:** QUIET: 44 the kitchen at NIGHT, cool blue with one under-cabinet warm strip; 45-48 FLAT OVERCAST TEAL-GREY daylight, no comic warmth; the steam the only warm glow. (bake mood `df_kitchen_overcast`)
- **Big poses (own drawings):** son holding the empty tier, looking in; mother in the doorway (soft)
- **Drawings:** NEW KT_SON_FRONT camera; NEW son lifting the empty tier + tilt-and-look; NEW mother in the doorway (soft)
- **Actors at the cut:** son = lift_empty_tier_34FL; mother = doorway_soft; tiffin = four_full_one_lifted
- **Swap drawings on beats:** son -> tilt_empty_look (f5027)
- **Clear of band:** Face y 460-760; the tier y 780-940; full tiers y 1000-1250; the band holds the table.

### Shot 49  (1.48 s, frames 5109-5197)  HIGH OVER THE YARD AT DUSK: the crate, the blue-check cloth and the tin basin stacked by the kennel; the bandaged hand sets the basin on top; the dog's face beside it behind the mesh

- **Idea:** Giving more and more: the whole 'restaurant' is stacked away by the kennel; the bandaged hand sets the basin on top. The dog watches from the run.
- **Who / view:** From above beside the kennel at violet-blue dusk: the upturned crate, the folded blue-check cloth and (on 'more') the dented tin basin set on top by the farmer's scarf-bandaged ball hand entering from the top right; beside the stack, behind the mesh, the dog's face three-quarter front looking at it.
- **Place:** yard (YARD_HIGH side, dusk_violet cool). **Size / angle:** medium: the stack 420 px tall; the dog's face 330 px behind the mesh; high.
- **Bands:** top: The bandaged hand entering top right (x 820, y 300). | middle: The stack x 460, y 760-1180; the dog's face x 780, y 760. | bottom: The yard boards; the band holds boards.
- **Faces:** dog: watching, quiet.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the house lamp behind the kennel (warm rim on the stack and the dog's ears); cool violet-blue dusk fill
- **Colour:** QUIET: back to the farmyard at VIOLET-BLUE DUSK (the hook's hour, cooler), the house lamp warm behind; the last frame rhymes frame 1. (bake mood `df_yard_dusk_cool`)
- **Drawings:** NEW light state dusk_cool on YARD_HIGH (side); NEW bandaged hand setting the basin (edge entrance); NEW dog face at the mesh, dusk
- **Actors at the cut:** stack = crate_cloth; dog = mesh_face_34F_dusk; farmer_hand = bandaged_basin_in
- **Swap drawings on beats:** stack -> basin_on_top (f5152)
- **Clear of band:** Stack y 760-1180; the dog's face y 640-900; the hand y 260-420; the band holds boards.

### Shot 50  (1.63 s, frames 5198-5295)  LOW FROM THE YARD: the farmer sitting on the house step, the scarf bandage on his hand, looking toward the kennel; the lamp warm behind him

- **Idea:** Doesn't always raise your value: the farmer sits on his step with his bandaged hand in his lap, looking at the kennel.
- **Who / view:** Low from the yard: the farmer sitting on the house step, chest-up, three-quarter front-right, the red-check scarf wound round his right ball hand resting in his lap, lids down, mouth flat, looking toward the kennel off left; the lamp over the door warm behind his cap. On 'value' his eyes go down to the bandage.
- **Place:** yard (STEP_LOW, dusk_cool). **Size / angle:** medium: the farmer seated chest-up 540 px; low (slight).
- **Bands:** top: The lamp and the door behind him (y 210-480). | middle: His face x 600, y 620. | bottom: The bandaged hand in his lap y 960-1160; the step; the band holds the step boards.
- **Faces:** farmer: sincere hurt (lids down, mouth flat).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp over the door BEHIND him (amber rim on the cap and shoulders), cool dusk fill on his face, catchlights kept
- **Colour:** QUIET: back to the farmyard at VIOLET-BLUE DUSK (the hook's hour, cooler), the house lamp warm behind; the last frame rhymes frame 1. (bake mood `df_yard_dusk_cool`)
- **Big poses (own drawings):** farmer seated on the step, bandaged hand in his lap
- **Drawings:** NEW Farmyard camera STEP_LOW; NEW farmer seated on the step (bandage) + look-down variant
- **Actors at the cut:** farmer = step_sit_34FR_bandage
- **Swap drawings on beats:** farmer -> step_look_bandage (f5241)
- **Clear of band:** Face y 460-780; the hand y 960-1160; the band holds the step boards.

### Shot 51  (1.82 s, frames 5296-5404)  CLOSE ON THE DOG IN THE KENNEL at dusk: chin on paws, eyes on the chipped bowl with the untouched raw bone; then his eyes slide toward the house step

- **Idea:** Sometimes it only raises their expectations: the dog lies before the untouched bone; his eyes slide from it toward the step where the farmer sits.
- **Who / view:** At his level in the run: the dog lying chin on paws, three-quarter front-left, the chipped bowl with the untouched raw bone just before his nose; on 'raises' his eyes slide off the bone toward the right (the step).
- **Place:** yard (BOWL_CLOSE, dusk_cool). **Size / angle:** close: the dog's head 580 px; eye level (the dog's).
- **Bands:** top: The kennel roof and the lamp glow (y 210-440). | middle: His eyes x 460, y 720. | bottom: The bowl y 960-1180; the band holds the DARK, COOL straw floor (the red EXPECTATIONS begins at f5394).
- **Faces:** dog: quiet, eyes sliding to the farmer.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind the kennel (warm rim on his ears), cool dusk fill; catchlights
- **Colour:** QUIET: back to the farmyard at VIOLET-BLUE DUSK (the hook's hour, cooler), the house lamp warm behind; the last frame rhymes frame 1. (bake mood `df_yard_dusk_cool`)
- **Drawings:** NEW Farmyard camera BOWL_CLOSE + light dusk_cool; NEW dog chin on paws by the bowl (dusk) + eyes-to-step
- **Actors at the cut:** dog = bowl_close_34FL_dusk; bowl = bone_untouched
- **Swap drawings on beats:** dog -> eyes_to_step (f5364)
- **Clear of band:** Eyes y 660-780; the bowl y 960-1180; the band y 1290-1440 is the dark cool straw floor.

## Questions and checks

1. A: deliver the cast sheet (the dog in thin_wet / recovering / fed0 / fed8 / fed15 and the key poses; the farmer in every scarf state; mother; son; bowl, crate, cloth, basin, bone, tiffin 1-5) and the Farmyard and RainRoad cameras FIRST; B and C build their own sets meanwhile and draw placeholders for A's people until CAST_READY = True.
2. Everyone: the dog is black-and-tan; keep_mix inside his mask after the warm grade (keep .75-.85) or his black turns brown (crow lesson). Measure luma p0.5 <= 13 and the darkest 2 % per channel < 20 on every rendered part (fish lesson).
3. Everyone: chest-up framing with the body running off the frame bottom (no long 'tube' torsos); hands, props and chins out of the caption band y 1290-1440 at the LARGEST camera scale of the shot (fish lesson).
4. B 7-12: rain scenes must pass the 4 % flat gate: a layered storm sky with mottle and a pale break, textured wet asphalt with reflections and puddle rings, wet grass mottle. Gate the rendered part.
5. A 1-6, 16-19, 52, B 13-15, 22, 28, 31-34 and C 24-27, 35, 49-51: evening and night kennel shots have the warm house lamp BEHIND, a rim on every head, a front-side fill, eye catchlights and readable faces; night mean >= 30; light changes inside a shot (6) are fitted in linear light and keep 45 %+ of the start brightness (no flash).
6. Red caption words need a dark or cool field under the band: BIT (3), DYING (8), BONE (24), MEAT (34), EXPECTED (42-43), EXPECTATIONS (51-52): the `clear` line of each names it.
7. Grade: SHOT_DOG is None for 1-52; bake one fixed grade per shot (grade_params -> grade_clamp -> finish) and keep_mix the dog, the scarf red, the indigo shirt and the teal top.
8. Caches: every Keeper is built from dog_cast.Keeper, whose key includes dog_cast.py's hash; B and C pass their own cast file in `files=` so either change re-bakes (fish lesson).
