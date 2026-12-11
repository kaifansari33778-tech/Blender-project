# old_mountain: drawings for the Artists

From the Director, 2026-12-11. Shot list: `video/old_mountain/shotlist.md` (`shotlist_full.json`). Look: the depthlight look of genius_habits, crab_pulls, crow_resentment, fish_market and dog_farmer (`video/dog_farmer/build/dog_cast.py`; this video's helpers are already copied into `build/mountain_cast.py`): white ball heads with dot eyes and lids, round ball hands, painted planes with soft form shading, a warm ink line, the source BEHIND the subject (glow, haze, rays, rim) with a warm front fill, one fixed grade baked per shot. Motion: `motion_notes.md` and the Memer's acting notes (`meme_plan.md`).

**House rules for every shot.** Characters REDRAWN for each shot's camera ('Who / view'), never one rig tilted or warped. **Big figures**: the hero is 35-60 % of the frame width in every shot he leads (the shot's `hero` field); people CHEST-UP with the body running off the frame bottom; top-down lying shots (TOPDOWN_LOCK: 4, 21-23, 45, 53, 58) and the rolls (3, 40) may show the whole body with the face 210-240 px. **Never a blank back of head**: every rear three-quarter shows cheek, ear, brow and the headband knot (the boy: cheek, ear and the braid's red ribbon). **Every shot has a face** except 58 (the lead's empty mat). **Round ball hands**, no digits; held props sink into the ball (the stick, the jupan, the quilt edge, the letter, the box). **Readable text only in captions and the three source tags** (lead): no letters, numbers, signs, labels or logos anywhere; nothing written on the jupan, the letter, the box, the shelter or a wall. **No numbers or calendars**: time is beads, light and seasons. **The shrine (cairn, cloth-tied tree) and the jangseung are drawn straight and never in a gag.** **White hanbok on a white head:** the hanbok has a warm rim, a cool core shadow and fold lines so it never merges with the head (RULEBOOK). **Lessons from crow, fish and dog_farmer:** (1) a warm grade turns black brown: `mountain_cast.keep_mix` inside the headband, the jupan's dark beads and the boy's ribbon (keep .75-.85); (2) backlit figures become faceless silhouettes: every back light gets a front-side fill, catchlights and a brow rim (the sunrise and crest shots, the bright doorway 51); (3) flat skies, white walls and paper doors fail the 4 % flat gate: cloud bands, haze layers, grass strokes, hanji fibres, ondol paper texture (`shotutil.flat_gate`); (4) light changes inside a shot (6, 19, 24, 31-34, 48) are fitted in linear light and keep 45 %+ of the start brightness; night mean >= 30; (5) blacks: luma p0.5 <= 13 and the darkest 2 % per channel < 20 (`shotutil.blacks`); (6) hands, props and chins out of y 1290-1440 at the LARGEST camera scale of the shot (`shotutil.band_hits`); (7) red caption words over a cool or dark field (10, 34, 39, 50, 51); (8) continuity switches come only from mountain_cast's named arguments (`cheeks=`, `health=`, `age=`, `clothes=`, `stains=`, `quilt=`, `jupan_state(...)`), never improvised per artist; (9) every pose swap is latched (no one-frame pop-backs: `shotutil.latched`, `shotutil.pop_scan`); (10) falling and rolling bodies and props travel on frame-by-frame paths. **Grade:** one fixed grade per shot (`mountain_cast.grade_params` -> `grade_clamp` -> `finish`), black point <= .05, gamma .45-2.6; `grade.SHOT_MOUNTAIN` is None for 1-60. **Bake cache:** keyed on `mountain_cast.cast_hash()` + `shotutil.consts_key(globals())`. Caption band y 1290-1440 holds nothing the story needs; safe box x 60-960, y 210-1600.

Split by world so each artist owns whole places and models: A = shots 1, 2, 3, 4, 5, 6, 9, 10, 11, 39, 40, 41, 59, 60 (40 NEW items); B = shots 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37 (59 NEW items); C = shots 7, 8, 12, 26, 38, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58 (56 NEW items).

## Shared models (one owner; the others import read-only and ask the owner for changes)

| Model | Owner | File | Used by |
|---|---|---|---|
| The old man (every cheeks/health/age/clothes/stains state), the boy (boy, grown), the family, the villagers, the modern figures | A | mountain_cast.py | A, B, C |
| The jupan (two rods, `jupan_state`), the second jupan, the quilt, yo, begae, soban, stick, bundle, sandals, laundry, jige; the letter, wristband, box | A | mountain_cast.py | A, B, C |
| THE PASS (village, slope, stone, cairn, house, porch) as ONE 3D layout, PASS_CAMS x PASS_TOD | A | mountain_cast.Pass | A (1-6, 9-11, 39-41, 59-60), C (7, 8, 12, 26, 38, 42-49) |
| HIS ROOM as ONE 3D layout, ROOM_CAMS x ROOM_TOD | A | mountain_cast.Room | B (13-25, 27-37), C (50, 51, 57, 58) |
| TOPDOWN_LOCK (one placement for every top-down body: 4, 21-23, 45, 53, 58) | A (constant in mountain_cast) | mountain_cast.TOPDOWN_LOCK | A, B, C |
| The modern sets: shelter, top-down modern bedroom, park slope, street step / stall | C | cast_C.py | C |
| PAL (one palette for every shared place) | Director (A may refine values once, then frozen) | mountain_cast.PAL | everyone |

## Batch A: Artist A - the pass: the hook (1-6), the rule and the jupan set to three (9-11), the trust fall, the roll and the climb (39-41) and the close at sunrise (59-60, the LAST FRAME on frame 1's lens); OWNS build/mountain_cast.py: the old man in every cheeks/health/age/clothes/stains state, the boy (and grown), the family, the villagers, the modern figures, THE JUPAN with `jupan_state` and its fallback, the quilt, the props, THE PASS and HIS ROOM as two 3D layouts with named cameras and light states, TOPDOWN_LOCK (B and C import them read-only)

**Sets:** THE PASS and HIS ROOM as two 3D layouts with every named camera and light state for everyone (A first delivers the layouts and the cameras B and C need: BED_TOPDOWN, BOY_TIER, MONTAGE_LOCK, FOOT_CROWD, PORCH_DUSK, SEASONS_LOCK, DOOR_HALF), then renders PATH_WALK, STONE_GROUND, SLOPE_HIGH, FOOT_TOPDOWN, FOOT_SIT, FACE_CLOSE, STONE_REVERSE, SHADOW_CLOSE, FOOT_HIGH, CREST_TRUST, CLIMB_LOW, SUNRISE_PATH.

**Cast and props to build:** the whole shared cast first (cast sheet: the old man in every switch state, the boy and the grown boy, the family, the villagers, the four modern figures; the jupan at 270x480 FIRST with the readings 0, 3+0, 2+11, 2+10, 6, 9, 12, 12+12, 3+10 and the fallback), then the Pass and Room layouts with the cameras listed above, then shots 1-6, 9-11, 39-41, 59-60.

### Shot 1  (1.45 s, frames 0-86)  LOW THREE-QUARTER ON THE PATH, the old man walking up toward the lens chest-up, big front left; the ONE stone in the empty path mid-ground right; the smooth slope behind

- **Idea:** Frame 1: a whole smooth hill with ONE stone on it, and the old man walking straight at it with his eyes shut, humming. On 'tripped' his toe catches: a new drawing, pitching forward, mouth an 'o', the stick flying out of his hand.
- **Who / view:** From low on the path, a step in front of him: the old man chest-up at the left, three-quarter front-right, chin a little up, eyes shut in two content arcs, mouth a small hum 'o'; the bottari bundle over his shoulder, the walking stick swinging in his right ball hand at chest height, the jupan's wooden end tucked in his sash at the frame bottom. Beyond him up the slope the path runs on, empty and smooth, and ONE grey stone sits in it at x 700, y 940, big enough to read. High up, the crest bare in haze with the sun behind it. The trip drawing: his body pitched forward 25 degrees, both ball hands thrown out, brows up, mouth an 'o', the stick leaving his hand upward.
- **Place:** pass (PATH_WALK, afternoon_warm). **Size / angle:** medium: the old man chest-up 470 px wide, left of centre; the stone 70 px in the path beyond; low (lens at his belt, a little below the path).
- **Bands:** top: The long empty slope and the path running up to the crest (y 210-620); the crest bare in haze at y 260 (the cairn kept out of this gag frame: lead); the sun behind the crest as a warm glow. | middle: The old man's face x 330, y 560 (300 px); the stone x 700, y 940. | bottom: His jeogori and sash with the jupan's end run off the bottom-left; the path's earth and grass; the band holds only grass and path in his shadow.
- **Faces:** old man: content hum, eyes shut; at 'tripped': surprised 'o'.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the low sun BEHIND the crest (warm gold), a rim on his headband, brows, shoulder and the bundle; a warm bounce from the path on his face
- **Colour:** WARM GREEN LATE AFTERNOON on the pass: sun low behind the crest, gold rim, haze in the ridges; it COOLS on 'white' (6: a cloud shadow) and the hill's long shadow reaches him (10-11): the cool field under the red '3'. (bake mood `om_pass_afternoon`)
- **Overlays:** source_tag 'A Korean folktale'
- **Big poses (own drawings):** old man walking with stick and bundle, three-quarter front-right, from low; old man tripping, pitched forward, hands out, from low
- **Drawings:** NEW PASS layout (mountain_cast.Pass) with camera PATH_WALK, light afternoon_warm; NEW old man walking, humming, eyes shut, three-quarter front-right from low (outdoor clothes, bundle, stick); NEW old man trip drawing, pitched forward; NEW the ONE grey stone in the path; NEW walking stick (in hand, flying); NEW jupan in the sash
- **Actors at the cut:** old = walk_hum_34FR_low; stone = in_path; stick = in_hand; jupan = in_sash
- **Swap drawings on beats:** old -> trip_34FR_low (f53)
- **Clear of band:** Face y 410-710; stick hand y 640-820; the stone y 900-980; the band y 1290-1440 holds only grass and path in his shadow.

### Shot 2  (1.08 s, frames 87-151)  GROUND LEVEL AT THE STONE: the stone huge in the near foreground, the old man's rigid falling body pitching over it toward the lens, the jupan flying out of his sash

- **Idea:** The only stone, huge, and the old man going over it: one rigid falling drawing that travels on a drawn path down past the stone, the jupan sliding out of his sash and the stick cartwheeling beyond.
- **Who / view:** Lens in the grass just downhill of the stone: the grey stone fills the lower middle, rough and lit on its top edge; over it the old man in one rigid falling drawing, body pitched 70 degrees, his face three-quarter front toward us, brows up, eyes round, mouth an 'o', both ball hands out; his headband still on; the jupan tipping out of his sash, the stick high behind him turning against the sky.
- **Place:** pass (STONE_GROUND, afternoon_warm). **Size / angle:** close: the stone 420 px wide in the foreground; the old man's falling body 540 px; worm's-eye (lens in the grass behind the stone).
- **Bands:** top: Sky and the stick turning in it (y 210-520). | middle: His falling face x 520, y 640 (260 px), the jupan x 700, y 760. | bottom: The stone y 960-1260 (its top lit), grass blades in the near plane; the band holds grass in the stone's shadow.
- **Faces:** old man: round eyes, 'o' mouth (alarm, not pain).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun BEHIND him at the crest (warm), a rim round his whole falling body; the stone's top lit, its face in cool shadow
- **Colour:** WARM GREEN LATE AFTERNOON on the pass: sun low behind the crest, gold rim, haze in the ridges; it COOLS on 'white' (6: a cloud shadow) and the hill's long shadow reaches him (10-11): the cool field under the red '3'. (bake mood `om_pass_afternoon`)
- **Overlays:** source_tag 'A Korean folktale'
- **Big poses (own drawings):** old man rigid falling drawing, pitched 70 degrees, three-quarter front, from ground level
- **Drawings:** NEW camera STONE_GROUND in the Pass; NEW old man rigid falling drawing, from below; NEW jupan tumbling (3 angles)
- **Actors at the cut:** old = fall_rigid_34F; stone = near_ground; jupan = tipping_out; stick = cartwheel
- **Clear of band:** Face y 520-780; hands y 560-900; the stone y 960-1260; grass and the stone's shadow only in y 1290-1440.

### Shot 3  (2.27 s, frames 152-287)  HIGH ON THE FALL LINE, looking down the slope as he log-rolls toward the lens: the long slope above him, the stick cartwheeling beside, the jupan bouncing after and overtaking him

- **Idea:** He log-rolls down the long slope toward us; on 'grassy' the jupan, bouncing faster, overtakes him. The long slope above him says how far he rolls.
- **Who / view:** High and downhill, looking up and down the fall line: the old man rolling toward the lens, his body horizontal across the frame, big; on the front drawing his face three-quarter to us, eyes in swirls, brows flying; on the side drawings his profile and headband; on the back drawing his cheek, ear and brow tips still show. Above him the path and the long smooth slope run up to the top of the frame; the stick cartwheels at the right; the jupan bounces down the left, beads rattling (drawn ticks), and overtakes him.
- **Place:** pass (SLOPE_HIGH, afternoon_warm). **Size / angle:** medium: the rolling body 500 px wide, face 210 px; high (lens above the slope, looking down the fall line).
- **Bands:** top: The slope and the path above him, the crest out of frame (y 210-560). | middle: His face x 520, y 760 (210 px); the jupan x 300, y 900. | bottom: Grass flattened in his track; the band holds grass in the slope's shade.
- **Faces:** old man: swirl eyes (dazed), brows flying.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun BEHIND the crest above (warm), rims on his roll; long cool shade lines down the grass
- **Colour:** WARM GREEN LATE AFTERNOON on the pass: sun low behind the crest, gold rim, haze in the ridges; it COOLS on 'white' (6: a cloud shadow) and the hill's long shadow reaches him (10-11): the cool field under the red '3'. (bake mood `om_pass_afternoon`)
- **Overlays:** source_tag 'A Korean folktale'
- **Big poses (own drawings):** old man log-roll cycle, 4 drawings, high angle
- **Drawings:** NEW camera SLOPE_HIGH in the Pass (grass with strokes and cloud-shadow bands: the 4 % flat gate); NEW old man roll cycle (4 drawings), high angle, outdoor clothes; NEW jupan bouncing (path drawn frame by frame)
- **Actors at the cut:** old = roll_cycle_4_on2; stick = cartwheel; jupan = bouncing
- **Clear of band:** Face y 650-870; hands y 600-1000 while rolling; the band holds only grass in shade.

### Shot 4  (2.35 s, frames 288-428)  TOP-DOWN LOCKED COMPOSITION on the grass at the foot of the slope (TOPDOWN_LOCK): he lies flat on his back, arms out, dazed; a beat later the jupan drops onto his chest

- **Idea:** He lands flat on his back; a full second later the jupan drops out of the sky and lands squarely on his chest, beads clattering to one side. His eyes go from the sky to it.
- **Who / view:** Straight down on the grass at the foot of the slope: the old man flat on his back along the frame's axis, head at the top (x 540, y 430, radius 120), arms flung out, the headband on, the bundle under one shoulder, swirl eyes; the grass around him in strokes and a cloud-shadow band; the stick lies beside him at the right. The jupan falls into the frame from the top edge on a drawn path (it falls away from the lens, so it gets a little smaller as it drops) and lands flat on his chest at (540, 800), beads sliding to one side.
- **Place:** pass (FOOT_TOPDOWN, afternoon_warm). **Size / angle:** full: the whole lying body 860 px tall, head 240 px; top-down (straight down, TOPDOWN_LOCK).
- **Bands:** top: His head and headband (y 310-560) on the grass; his eyes looking up into the lens. | middle: His chest and the jupan's landing place (540, 800). | bottom: His legs run to y 1290; below them only grass in the cloud-shadow band (y 1290-1440 grass only).
- **Faces:** old man: swirl eyes, then eyes rolling down to the jupan (dazed).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun low BEHIND the slope (from the top of frame), warm rim along his body's upper edge, his long shadow down the grass; a warm bounce on his face
- **Colour:** WARM GREEN LATE AFTERNOON on the pass: sun low behind the crest, gold rim, haze in the ridges; it COOLS on 'white' (6: a cloud shadow) and the hill's long shadow reaches him (10-11): the cool field under the red '3'. (bake mood `om_pass_afternoon`)
- **Big poses (own drawings):** old man lying flat on his back, arms out, top-down (TOPDOWN_LOCK)
- **Drawings:** NEW TOPDOWN_LOCK in the Pass (FOOT_TOPDOWN, grass with strokes and a cloud-shadow band); NEW old man lying flat, top-down, swirl eyes + eyes-down variant (outdoor clothes); NEW jupan top-down (landed, beads to one side)
- **Actors at the cut:** old = flat_back_swirl; stick = lying; jupan = falling
- **Swap drawings on beats:** jupan -> landed_chest (f381); old -> flat_back_eyes_down (f381)
- **Clear of band:** Face y 310-560; arms y 520-760; the jupan y 720-880; legs end at y 1280; grass only in y 1290-1440.

### Shot 5  (1.42 s, frames 429-513)  LOW THREE-QUARTER AT THE FOOT OF THE SLOPE: he sits up in the grass, dazed, the jupan in his lap; the slope rising behind him to the stone

- **Idea:** He sits up, grass in his beard, the jupan in his lap; on 'up' he turns and looks back up the slope at the stone.
- **Who / view:** Low in the grass beside him: the old man sitting, chest-up, three-quarter front-left, legs out of frame, grass in his goatee, the headband askew; the jupan in his lap in both ball hands; his pink cheek ovals clear. Behind him the slope rises with the path and, small up it, the stone. The look-back drawing: head turned up and over his right shoulder, three-quarter rear with his cheek, brow tips and moustache showing.
- **Place:** pass (FOOT_SIT, afternoon_warm). **Size / angle:** medium: the old man chest-up seated, 540 px wide; low (lens in the grass at his hip).
- **Bands:** top: The slope and the path up to the stone (y 210-600). | middle: His face x 560, y 620 (280 px). | bottom: His jacket and the jupan in his lap y 900-1180; grass; the band holds grass in his shadow.
- **Faces:** old man: dazed, then a still look up the slope.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun BEHIND the slope (warm), rim on his headband and shoulder; a warm fill from the grass
- **Colour:** WARM GREEN LATE AFTERNOON on the pass: sun low behind the crest, gold rim, haze in the ridges; it COOLS on 'white' (6: a cloud shadow) and the hill's long shadow reaches him (10-11): the cool field under the red '3'. (bake mood `om_pass_afternoon`)
- **Big poses (own drawings):** old man sitting up in the grass, three-quarter front-left, low; old man sitting, looking back over his shoulder, three-quarter rear with cheek
- **Drawings:** NEW camera FOOT_SIT in the Pass; NEW old man sitting dazed, jupan in lap, low; NEW old man sitting, look-back drawing (cheek and brow showing)
- **Actors at the cut:** old = sit_dazed_34FL; jupan = lap
- **Swap drawings on beats:** old -> sit_lookback_34R (f464)
- **Clear of band:** Face y 480-760; hands and jupan y 900-1180; grass only in y 1290-1440.

### Shot 6  (2.23 s, frames 514-647)  CLOSE ON HIS FACE, slightly high: the pink cheek ovals drain on 'white' while a cloud's shadow crosses him and the warm light cools

- **Idea:** Close on his face: on 'white' his two pink cheek marks drain away (14 f), the long white brows lift, and a cloud's shadow cools the light. Held through the beat after 'white'. Straight, sympathetic.
- **Who / view:** Close, a little above his eye line: his face three-quarter front-right, the long brows, the goatee, the headband, grass in the beard; the pink cheek ovals bright at the cut. At 'white': the ovals fade to nothing over 14 f, the brows lift and part, the mouth goes flat and small, the eye dots shrink a little. The cloud shadow slides across from the right and the gold rim dims to a cool one.
- **Place:** pass (FACE_CLOSE, afternoon_warm -> afternoon_shadow). **Size / angle:** close: his head 600 px; high (slight: lens just above his eyes).
- **Bands:** top: Sky and the slope's edge behind his head (y 210-380). | middle: His eyes y 640, x 540; the cheek ovals at y 760. | bottom: His jacket collar; the band holds his collar and the grass in the cloud's cool shadow.
- **Faces:** old man: dazed, then frightened (straight).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun BEHIND him over the slope (warm rim), cooled by the cloud shadow; a soft cool fill after the drain
- **Colour:** WARM GREEN LATE AFTERNOON on the pass: sun low behind the crest, gold rim, haze in the ridges; it COOLS on 'white' (6: a cloud shadow) and the hill's long shadow reaches him (10-11): the cool field under the red '3'. (bake mood `om_pass_shadow`)
- **Big poses (own drawings):** old man close, three-quarter front-right, pink and drained variants
- **Drawings:** NEW camera FACE_CLOSE in the Pass; NEW old man close face, pink cheeks + drained variant (brows lifted)
- **Actors at the cut:** old = close_pink_34FR
- **Swap drawings on beats:** old -> close_white_34FR (f561)
- **Clear of band:** Face y 330-930; the collar below; nothing but collar and grass in y 1290-1440.

### Shot 9  (1.37 s, frames 842-923)  REVERSE OF 2, FROM UP THE SLOPE: the stone big in the near foreground, the old man beyond it sitting in the grass, staring at it

- **Idea:** The stone and the man, from the other side: he sits below it, staring at it as the rule is told. Still.
- **Who / view:** From up the slope, behind the stone: the grey stone big at the lower left, its lit top edge; down the slope beyond it the old man sitting in the grass, chest-up, three-quarter front-left, the jupan in his lap, eyes fixed on the stone, his cheeks without colour. The village roofs far below in haze.
- **Place:** pass (STONE_REVERSE, afternoon_warm). **Size / angle:** medium: the stone 380 px in the foreground left; the old man chest-up 410 px mid-ground right; high (slight: lens above the stone, looking down-slope).
- **Bands:** top: The far village and haze (y 210-460). | middle: His face x 700, y 640 (250 px). | bottom: The stone y 860-1240 at the left; grass; the band holds grass in the stone's shadow.
- **Faces:** old man: fixed, frightened stare (straight).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun BEHIND the slope over the lens's shoulder (warm), rim on the stone's top and his headband
- **Colour:** WARM GREEN LATE AFTERNOON on the pass: sun low behind the crest, gold rim, haze in the ridges; it COOLS on 'white' (6: a cloud shadow) and the hill's long shadow reaches him (10-11): the cool field under the red '3'. (bake mood `om_pass_afternoon`)
- **Big poses (own drawings):** old man sitting, staring up the slope, three-quarter front-left
- **Drawings:** NEW camera STONE_REVERSE in the Pass; NEW old man sitting, staring, three-quarter front-left (drained cheeks)
- **Actors at the cut:** stone = near_left; old = sit_stare_34FL
- **Clear of band:** Face y 520-760; hands y 860-1000; the stone and grass in shadow in y 1290-1440.

### Shot 10  (1.65 s, frames 924-1022)  CLOSE IN THE HILL'S COOL SHADOW: his face above the jupan held in both ball hands; on 'three' he pushes three year beads up

- **Idea:** The plant: in the hill's cool shadow he lifts his market abacus and, on 'three', pushes three year beads up: his life, counted.
- **Who / view:** Close: his face three-quarter front-left in the cool blue shadow of the hill, eyes down; the jupan held up in both ball hands at chest height, its years rod across the frame. At 'three' one ball hand pushes three big year beads up the rod in one slow sweep (the beads stay readable at 270 px). A thin warm rim from the last sun on his headband and brow tips.
- **Place:** pass (SHADOW_CLOSE, afternoon_shadow). **Size / angle:** close: his head 520 px; the jupan 440 px wide; eye level (his, looking down at the jupan).
- **Bands:** top: The slope behind in shadow, a warm sky strip at the very top (y 210-340). | middle: His eyes y 560, x 540; the jupan across y 880-1080. | bottom: His sleeves and jacket in cool shadow; the band holds his jacket in DARK COOL shadow.
- **Faces:** old man: quiet dread (straight).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the low sun BEHIND the ridge (a thin warm rim only); the face in cool blue shadow with a soft cool fill
- **Colour:** WARM GREEN LATE AFTERNOON on the pass: sun low behind the crest, gold rim, haze in the ridges; it COOLS on 'white' (6: a cloud shadow) and the hill's long shadow reaches him (10-11): the cool field under the red '3'. (bake mood `om_pass_shadow`)
- **Big poses (own drawings):** old man close holding the jupan up, eyes down, three-quarter front-left
- **Drawings:** NEW camera SHADOW_CLOSE in the Pass; NEW old man close with the jupan in both hands (drained); NEW jupan close: years rod 0 and 3 (readability test at 270x480 here first)
- **Actors at the cut:** old = close_hold_jupan_34FL; jupan = held_y0
- **Swap drawings on beats:** jupan -> y3 (f965)
- **Clear of band:** Face y 330-800; the jupan y 860-1100; his jacket in dark cool shadow in y 1290-1440 (the red '3', f964-1023).

### Shot 11  (1.53 s, frames 1023-1114)  HIGH AT THE FOOT: the old man sitting alone in the grass, chest-up, as the hill's long shadow slides over him

- **Idea:** He sits alone at the foot of the hill and the hill's shadow slides over him: the time left begins to run.
- **Who / view:** From above and in front: the old man sitting in the grass, chest-up and three-quarter front-right, head bowed, the jupan held in his lap; the edge of the hill's shadow crossing the grass toward him and over him on 'live'; behind him the foot of the slope and the first thatched roof.
- **Place:** pass (FOOT_HIGH, afternoon_shadow). **Size / angle:** medium: the old man seated 410 px wide; high (lens above, looking down).
- **Bands:** top: The grass and the shadow's edge (y 210-560). | middle: His bowed head x 560, y 700 (240 px). | bottom: His lap and the jupan y 980-1180; the band holds grass in shadow.
- **Faces:** old man: bowed, quiet (straight).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun BEHIND the hill sinking (warm rim fading), the shadow cool blue; a soft cool fill
- **Colour:** WARM GREEN LATE AFTERNOON on the pass: sun low behind the crest, gold rim, haze in the ridges; it COOLS on 'white' (6: a cloud shadow) and the hill's long shadow reaches him (10-11): the cool field under the red '3'. (bake mood `om_pass_shadow`)
- **Big poses (own drawings):** old man sitting, bowed over the jupan, high three-quarter front-right
- **Drawings:** NEW camera FOOT_HIGH in the Pass (shadow edge); NEW old man sitting bowed, high angle
- **Actors at the cut:** old = sit_bowed_34FR_high
- **Clear of band:** Face y 600-820; the jupan y 980-1180; grass in shadow in y 1290-1440.

### Shot 39  (2.18 s, frames 3687-3817)  LOW ON THE PATH BELOW HIM, backlit by the morning sun: the TRUST FALL: arms crossed on his chest, eyes shut, a serene smile, he tips backward stiff as a plank

- **Idea:** He stands on the path by the stone with his back to the slope, arms crossed on his chest, eyes shut, smiling, and lets himself fall backward stiff as a plank.
- **Who / view:** Low on the path downhill of him, the sun behind him: the old man standing on the path, three-quarter front-left, arms crossed on his chest, eyes shut in two content arcs, a serene smile, pink cheeks; the stone at his heel at the left edge; behind him the bright sky and the slope's shoulder. On 'fall' he tips backward in three stiff drawings (0, 30, 70 degrees, the body straight, no bend at the hips) and holds at 70 through the pause. His front is in cool backlit shadow.
- **Place:** pass (CREST_TRUST, morning_gold). **Size / angle:** medium: the old man chest-up 500 px; low (the path below him).
- **Bands:** top: The bright morning sky and the sun's glow behind him (y 210-560). | middle: His face x 520, y 640 (290 px). | bottom: His crossed arms and jacket in backlit cool shadow; the band holds his shadowed jacket and the shaded slope (DARK COOL).
- **Faces:** old man: serene, eyes shut.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the morning sun BEHIND him (strong gold rim, glow), his front in cool shadow with a soft cool fill so the face reads
- **Colour:** BRIGHT GOLD MORNING on the pass: sun behind the crest, long cool shadows down the slope (the cool field under FALL), the grass lit gold-green; warming to amber at the end (46). (bake mood `om_pass_morning`)
- **Big poses (own drawings):** old man trust-fall stand, arms crossed, eyes shut, low three-quarter front-left; trust fall at 30 degrees; trust fall at 70 degrees
- **Drawings:** NEW camera CREST_TRUST in the Pass (morning_gold, backlit); NEW old man trust-fall: stand, 30, 70 degrees (bed clothes, stains 0)
- **Actors at the cut:** old = trust_stand_34FL_low; stone = at_heel
- **Swap drawings on beats:** old -> trust_fall_70 (f3728)
- **Clear of band:** Face y 500-790; crossed arms y 840-1000; his shadowed jacket and the shaded slope (dark cool) in y 1290-1440 (red FALL, f3727-3818).

### Shot 40  (2.03 s, frames 3818-3939)  SLOPE_HIGH AGAIN (3's lens) in morning gold: he log-rolls toward the lens again, this time laughing; the first grass stain

- **Idea:** The same roll as the hook from the same lens, but now he is laughing; on 'bottom' he lands flat and bounces, the first green stain on his white clothes.
- **Who / view:** 3's high lens on the fall line in morning gold: the old man rolling toward us, his face on the front drawing laughing, eyes in crescents, the headband on; one green grass stain on his white jacket; the slope and path above him in gold with long cool shadow lines.
- **Place:** pass (SLOPE_HIGH, morning_gold). **Size / angle:** medium: the rolling body 500 px, face 210 px; high (the fall line).
- **Bands:** top: The slope above him (y 210-560). | middle: His laughing face x 520, y 760 (210 px). | bottom: Flattened grass; the band holds grass in the slope's cool shade.
- **Faces:** old man: laughing.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the morning sun BEHIND the crest above (gold rims), cool shade lines on the grass
- **Colour:** BRIGHT GOLD MORNING on the pass: sun behind the crest, long cool shadows down the slope (the cool field under FALL), the grass lit gold-green; warming to amber at the end (46). (bake mood `om_pass_morning`)
- **Big poses (own drawings):** old man laughing roll cycle (4 drawings), stains 1; old man landing bounce
- **Drawings:** NEW light state morning_gold on SLOPE_HIGH; NEW old man laughing roll cycle (bed clothes, stains 1); NEW old man landing bounce
- **Actors at the cut:** old = roll_laugh_cycle
- **Swap drawings on beats:** old -> roll_land_bounce (f3902)
- **Clear of band:** Face y 650-870; hands y 600-1000; grass in cool shade in y 1290-1440.

### Shot 41  (1.15 s, frames 3940-4008)  LOW UP THE PATH: he scrambles back up on all fours, fast, grinning, overtaking the jige farmer, who turns his whole body to watch

- **Idea:** He scrambles back up the slope on all fours, grinning, and overtakes the farmer with the jige, who turns his whole body to watch him go.
- **Who / view:** Low on the path looking up the slope: the old man on all fours scrambling up toward and past the lens (4 drawings on twos), knees and ball hands, grinning, pink cheeks, a grass stain; just above him on the path the jige farmer with his load, who on 'up' turns his whole body to watch, mouth open, eyebrows up.
- **Place:** pass (CLIMB_LOW, morning_gold). **Size / angle:** medium: the old man 480 px on all fours, the farmer chest-up 380 px behind; low (the path).
- **Bands:** top: The farmer and the slope above (y 210-640). | middle: The old man's face x 460, y 820 (240 px); the farmer's face x 720, y 480. | bottom: His hands and knees on the path y 1000-1260; the band holds the path's shaded earth.
- **Faces:** old man: grinning; farmer: astonished (straight, not mocking).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the morning sun BEHIND the slope above (gold rims on both), cool fill
- **Colour:** BRIGHT GOLD MORNING on the pass: sun behind the crest, long cool shadows down the slope (the cool field under FALL), the grass lit gold-green; warming to amber at the end (46). (bake mood `om_pass_morning`)
- **Big poses (own drawings):** old man climbing on all fours (4 drawings), low; jige farmer turning to watch, low
- **Drawings:** NEW camera CLIMB_LOW in the Pass; NEW old man climb cycle on all fours (stains 1); NEW jige farmer walking up + turning
- **Actors at the cut:** old = climb_all_fours_cycle; jige_farmer = walk_up_34FL
- **Swap drawings on beats:** jige_farmer -> turn_watch_34FR (f3978)
- **Clear of band:** Faces y 380-900; hands y 900-1260 (above the band); the path's shaded earth in y 1290-1440.

### Shot 59  (1.28 s, frames 5740-5816)  SUNRISE_PATH, low on the path of 41 at sunrise: the old man (later), sandals on, stick in hand, climbs back up toward the stone; on 'up' he reaches it as the sun clears the ridge

- **Idea:** He climbs back up the path at sunrise, sandals on, stick in hand, the jupan in his other hand; on 'up' he reaches the stone as the sun breaks over the ridge.
- **Who / view:** From the stone, a little above: 41's path at sunrise, the old man (later) climbing toward us, chest-up, three-quarter front-left, stick in one ball hand, the jupan in the other, steady, pink cheeks, the straw sandals back on his feet below frame; the stone just ahead of him at the lower right; the ridge behind him with the sun's edge breaking over it on 'up'.
- **Place:** pass (SUNRISE_PATH, sunrise). **Size / angle:** medium: the old man chest-up 480 px; high (slight: from the stone, looking down the path at him).
- **Bands:** top: The ridge and the sunrise (y 210-520). | middle: His face x 480, y 640 (280 px). | bottom: His hands with the stick and the jupan y 900-1150; the stone at the right; the band holds the path in cool dawn shade.
- **Faces:** old man: calm, resolved (sincere).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sunrise BEHIND him over the ridge (gold rim, glow), cool fill
- **Colour:** GREY ROOM, the empty mat (57-58), then SUNRISE on the path and the stone (59-60): the warmest frame of the video is the last. (bake mood `om_pass_sunrise`)
- **Big poses (own drawings):** old man (later) climbing the path with stick and jupan, low three-quarter front-left
- **Drawings:** NEW camera SUNRISE_PATH in the Pass with light state sunrise; NEW old man (later) climbing with stick and jupan
- **Actors at the cut:** old = climb_later_34FL; jupan = in_hand; stone = ahead
- **Clear of band:** Face y 500-790; hands y 900-1150; the path in cool dawn shade in y 1290-1440.

### Shot 60  (1.97 s, frames 5817-5934)  PATH_WALK'S LENS HEIGHT AT SUNRISE (frame 1 answered): the old man chest-up at the stone, the jupan held up in the light; on 'again' he flicks ONE bead UP: the countdown's flick, reversed

- **Idea:** The last frame answers the first: at the same stone, from frame 1's lens height, he lifts the jupan into the sunrise and on 'again' flicks one bead UP, the exact countdown flick played the other way. The light warms.
- **Who / view:** Frame 1's lens height on the path, now at sunrise: the old man (later) chest-up at the left, three-quarter front-right, the stone beside him at the right in the path; the jupan held up at chest height in his left ball hand, his right ball hand at its years rod; on 'rule' he lifts it into the light, on 'again' one ball hand flicks ONE year bead UP (the countdown flick drawing, reversed) and a small calm smile; the sunrise behind the crest; the cairn small and straight far up.
- **Place:** pass (PATH_WALK, sunrise). **Size / angle:** medium: the old man chest-up 520 px; the jupan 400 px; low (frame 1's lens height).
- **Bands:** top: The slope and the crest in sunrise glow, the cairn small and straight (y 210-600). | middle: His face x 340, y 600 (300 px); the jupan x 560, y 900. | bottom: His jacket; the path; the band holds the path in his long dawn shadow.
- **Faces:** old man: calm small smile (sincere).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sunrise BEHIND the crest (gold rim and glow), warm front fill
- **Colour:** GREY ROOM, the empty mat (57-58), then SUNRISE on the path and the stone (59-60): the warmest frame of the video is the last. (bake mood `om_pass_sunrise`)
- **Big poses (own drawings):** old man (later) at the stone holding the jupan up, three-quarter front-right, low; flick-up drawing
- **Drawings:** NEW PATH_WALK in light state sunrise; NEW old man (later) holding the jupan up at the stone + flick-up drawing; NEW jupan reading 3+10 (flick up from 2+10)
- **Actors at the cut:** old = stone_hold_jupan_later_34FR; jupan = held_y2m10; stone = in_path
- **Swap drawings on beats:** old -> flick_up_later (f5862); jupan -> y3m10 (f5862)
- **Clear of band:** Face y 450-760; the jupan and hands y 780-1040; the path in long dawn shadow in y 1290-1440.

## Batch B: Artist B - the room: into bed and the quiet stretch (13-20), the countdown lock G3 (21-23), weaker (24-25), the boy at the door, the question and the Galaxy Brain tiers G4 (27-34: the REVEAL) and the eyes, the bolt upright and the quilt throw G5b (35-37: the MAIN TURN), all in A's Room

**Sets:** No layouts of its own: renders HIS ROOM (A's Room) from FLOOR_SIDE, DOORSILL_LOW, SOBAN_LOW, OTS_SON, FAMILY_HIGH, MAT_LOW_FACE, HANDS_HIGH, BED_TOPDOWN, FACE_HIGH, DOOR_IN, BOY_CLOSE, BOY_SIT_HIGH, TWO_SHOT, BOY_TIER, TIER4_LOW, PILLOW_CLOSE, UPRIGHT_LOW, QUILT_THROW; B owns the room's light states cycle, tier1-tier4 inside its shot code (cast_B.py) if A's Room exposes the door glow as a parameter.

**Cast and props to build:** draws its own poses from A's cast (lying, top-down flick and sweep hands, the tier drawings, bolt upright, the quilt throw and the lump); waits for A's Room and BED_TOPDOWN; starts with 21 (the lock) and 31 (the tier lock) since five shots each reuse them.

### Shot 13  (1.52 s, frames 1232-1322)  FLOOR LEVEL IN HIS ROOM, side-on three-quarter: he lies down on the yo and pulls the persimmon quilt up to his chin

- **Idea:** In his room he lies down on the floor mat and, on 'bed', pulls the quilt up to his chin.
- **Who / view:** Lens on the yellow ondol floor: the old man lying on the yo, head on the begae with its embroidered end-cap toward us, face three-quarter front-right, the headband still on; the persimmon ibul over his body; one ball hand on its edge. The paper door glows grey behind; the plum screen at the side. On 'bed' he pulls the quilt up to his chin (eased 12 f).
- **Place:** room (FLOOR_SIDE, day_grey). **Size / angle:** medium: his head and shoulders on the begae 520 px; eye level (the floor's: lens on the ondol paper).
- **Bands:** top: The hanji door's grey glow and its lattice (y 210-640). | middle: His face x 560, y 760 (280 px). | bottom: The quilt and the floor paper y 900-1250; the band holds the quilt's folds in cool shadow.
- **Faces:** old man: hollow stare (straight).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the grey day BEHIND the paper door (cool), a soft cool rim on his brow and the quilt's top fold; a low warm bounce from the floor paper
- **Colour:** BLUE DUSK in the lane (12), then the ROOM in cool grey: the paper door the only light, a dim oil lamp at night; the family's side a little warmer (17), never cheerful. (bake mood `om_room_grey`)
- **Big poses (own drawings):** old man lying on the yo, quilt to the chin, floor-level three-quarter
- **Drawings:** NEW ROOM layout (mountain_cast.Room) with camera FLOOR_SIDE, light day_grey; NEW yo, ibul (persimmon), begae with end-caps; NEW old man lying down + quilt-to-chin variant (bed clothes, drained, weak)
- **Actors at the cut:** old = lie_down_34FR; quilt = on
- **Swap drawings on beats:** old -> lie_quilt_chin_34FR (f1273)
- **Clear of band:** Face y 620-900; the hand on the quilt y 940-1040; the quilt in shadow in y 1290-1440.

### Shot 14  (1.62 s, frames 1323-1419)  LOW AT THE DOORSILL: his straw sandals paired on the step stone in the near foreground, the room beyond, him lying under the quilt with his eyes open; the light goes from day to dusk

- **Idea:** His sandals wait on the step stone outside the open door while he lies inside, eyes open; on 'didn't' the light through the door falls from day to dusk.
- **Who / view:** Lens low on the daetdol step outside the open door: the paired straw sandals big at the bottom left (below y 1440), the wooden sill, and inside the old man lying on the yo, head on the begae, three-quarter front-left, eyes open on the ceiling, the quilt to his chin.
- **Place:** room (DOORSILL_LOW, day_grey -> dusk). **Size / angle:** medium: the sandals 300 px in the foreground; his head on the pillow 260 px; low (the step stone's height).
- **Bands:** top: The room's back wall and the screen in dim light (y 210-560). | middle: His face x 600, y 720 (240 px). | bottom: The sill y 1000-1100; the sandals y 1460-1780 (below the band); the band holds the dark sill and the step stone's edge.
- **Faces:** old man: open, still eyes (straight).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the day light BEHIND the lens from the yard, then the dusk; inside, the far paper window cool behind him
- **Colour:** BLUE DUSK in the lane (12), then the ROOM in cool grey: the paper door the only light, a dim oil lamp at night; the family's side a little warmer (17), never cheerful. (bake mood `om_room_grey`)
- **Big poses (own drawings):** old man lying, eyes open, from the doorsill (three-quarter front-left)
- **Drawings:** NEW camera DOORSILL_LOW in the Room (sill, daetdol step); NEW straw sandals paired; NEW old man lying eyes open, three-quarter front-left
- **Actors at the cut:** old = lie_eyes_open_34FL; sandals = paired_step
- **Clear of band:** Face y 620-830; sandals y 1460-1780 (below the band); the dark sill and step in y 1290-1440.

### Shot 15  (1.35 s, frames 1420-1500)  LOW AT THE SOBAN: a bowl of rice porridge steaming in the near foreground; beyond it his face on the pillow, turned away to the wall

- **Idea:** The porridge on its little tray steams, untouched; beyond it his face is turned away.
- **Who / view:** At tray height: the low wooden soban with a bowl of white rice porridge and a spoon, steam rising, sharp in the foreground right; beyond, his head on the begae, turned away toward the wall, three-quarter rear-left with the cheek, the long brow tips, the moustache end and the ear showing, the headband's knot.
- **Place:** room (SOBAN_LOW, day_grey). **Size / angle:** close: the soban and bowl 520 px in the foreground; his face 380 px beyond; eye level (the tray's).
- **Bands:** top: The wall and the screen in grey light (y 210-520). | middle: His cheek and brow x 400, y 640 (380 px). | bottom: The soban and bowl y 880-1240; the band holds the tray's dark legs and the floor in shadow.
- **Faces:** old man: turned away (straight).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the grey day BEHIND the paper door, a soft rim on the steam and the bowl's lip; cool fill
- **Colour:** BLUE DUSK in the lane (12), then the ROOM in cool grey: the paper door the only light, a dim oil lamp at night; the family's side a little warmer (17), never cheerful. (bake mood `om_room_grey`)
- **Big poses (own drawings):** old man lying turned away to the wall, three-quarter rear with cheek
- **Drawings:** NEW camera SOBAN_LOW in the Room; NEW soban with porridge bowl and spoon, steam; NEW old man lying turned away (cheek, brow tips, moustache and ear showing)
- **Actors at the cut:** old = lie_turned_away_34RL; soban = porridge_steam
- **Clear of band:** Face y 480-800; the bowl y 880-1060; tray legs and floor in shadow in y 1290-1440.

### Shot 16  (1.50 s, frames 1501-1590)  OVER THE SON'S SHOULDER, his cheek low in the near left corner, talking; the old man's face on the pillow beyond, lips shut

- **Idea:** His son talks to him, close; the old man's lips stay shut and his eyes stay on the ceiling. On 'talking' the son's mouth stops and waits.
- **Who / view:** Over the kneeling son's right shoulder: the son's cheek, ear, brow end, topknot and headband big in the lower left corner, his mouth (seen at the cheek's edge) moving; beyond, the old man's face on the begae, three-quarter front-left, eyes on the ceiling, lips a flat closed line, the quilt to the chin.
- **Place:** room (OTS_SON, day_grey). **Size / angle:** medium: the old man's head on the pillow 500 px; the son's cheek and shoulder in the corner; eye level (the kneeling son's, at the pillow).
- **Bands:** top: The paper door's grey light behind the old man (y 210-460). | middle: The old man's face x 640, y 640 (300 px). | bottom: The son's shoulder y 1100-1500 at the left (his cheek above y 1260); the band holds the son's brown jacket in shadow.
- **Faces:** old man: shut, blank (straight); son: worried, talking.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the grey day BEHIND the old man through the paper door (cool rim on his brows), a warm low light on the son's cheek from the oil lamp
- **Colour:** BLUE DUSK in the lane (12), then the ROOM in cool grey: the paper door the only light, a dim oil lamp at night; the family's side a little warmer (17), never cheerful. (bake mood `om_room_grey`)
- **Big poses (own drawings):** son kneeling, over-the-shoulder rear three-quarter with cheek; old man lying, mouth shut, three-quarter front-left
- **Drawings:** NEW camera OTS_SON in the Room; NEW son over-the-shoulder (talking, waiting); NEW old man lying, closed mouth, eyes up
- **Actors at the cut:** old = lie_closed_mouth_34FL; son = ots_talk
- **Swap drawings on beats:** son -> ots_wait (f1528)
- **Clear of band:** Old man's face y 480-800; the son's cheek y 1000-1260; the son's dark shoulder in y 1290-1440.

### Shot 17  (1.87 s, frames 1591-1702)  HIGH OVER THE MAT: the son, the daughter-in-law and the little granddaughter kneel around the old man on the warm side of the room; on 'begged' they lean in

- **Idea:** All three kneel round the mat and beg: the daughter-in-law holds out a spoon of porridge, the granddaughter holds the quilt's edge. He looks at the ceiling. Straight and warm.
- **Who / view:** From high above the screen: the mat diagonal across the frame, the old man's face up on the begae, the persimmon quilt; the son kneeling at the right, three-quarter front-left; the daughter-in-law at the left, three-quarter front-right, a spoon of porridge in her ball hand; the granddaughter small at the mat's foot holding the quilt edge, pigtails. On 'begged' all three lean in a little (one swap).
- **Place:** room (FAMILY_HIGH, day_grey with the lamp). **Size / angle:** medium: the old man's head and quilt 400 px; the family kneeling around; high (from above the screen).
- **Bands:** top: The son's and daughter-in-law's heads (y 260-560). | middle: The old man's face x 540, y 760 (220 px); the spoon x 380, y 820. | bottom: The quilt and the granddaughter's head y 1000-1250; the band holds the dark floor at the mat's foot.
- **Faces:** family: pleading (straight); old man: blank (straight).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the oil lamp BEHIND the family at the left (warm) as a rim on their heads; the grey door light on the old man's side
- **Colour:** BLUE DUSK in the lane (12), then the ROOM in cool grey: the paper door the only light, a dim oil lamp at night; the family's side a little warmer (17), never cheerful. (bake mood `om_room_family`)
- **Big poses (own drawings):** son kneeling, high; daughter-in-law kneeling with a spoon, high; granddaughter kneeling at the quilt, high; old man lying face-up, high
- **Drawings:** NEW camera FAMILY_HIGH in the Room; NEW son kneeling (high) + lean; NEW daughter-in-law kneeling with spoon (high) + lean; NEW granddaughter at the quilt (high) + tug; NEW old man lying face-up, high
- **Actors at the cut:** old = lie_faceup_high; son = kneel_34FL; dil = kneel_spoon_34FR; girl = quilt_edge
- **Swap drawings on beats:** son -> kneel_lean (f1643); dil -> kneel_spoon_lean (f1643); girl -> quilt_tug (f1643)
- **Clear of band:** Faces y 260-820; hands y 780-900; the dark floor at the mat's foot in y 1290-1440.

### Shot 18  (1.52 s, frames 1703-1793)  LOW AT THE MAT, his face big in the foreground; behind him the family rises and leaves, and on 'worked' the paper door slides shut and the light narrows to a strip

- **Idea:** His face fills the foreground, eyes open; behind him the family stands and goes; the door slides shut and the light narrows to a strip across his face.
- **Who / view:** Lens at the pillow: his face big at the right, three-quarter front-right, eyes open; beyond him, soft, the family rising from their knees and walking to the door (son, daughter-in-law, the girl looking back); on 'worked' the hanji door slides shut and the room's light narrows to one strip across his eyes.
- **Place:** room (MAT_LOW_FACE, day_grey -> dim_grey). **Size / angle:** close: his head 560 px; low (the pillow's height).
- **Bands:** top: The door and the leaving family, soft (y 210-600). | middle: His face x 680, y 760 (320 px). | bottom: The begae and quilt edge y 1000-1260; the band holds the quilt in deep shadow.
- **Faces:** old man: empty (straight); the girl: sad look back.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the day BEHIND the family through the door, cut to a strip as it shuts; cool fill on his face
- **Colour:** BLUE DUSK in the lane (12), then the ROOM in cool grey: the paper door the only light, a dim oil lamp at night; the family's side a little warmer (17), never cheerful. (bake mood `om_room_grey`)
- **Big poses (own drawings):** old man lying close, low, three-quarter front-right; family rising and leaving (soft background)
- **Drawings:** NEW camera MAT_LOW_FACE in the Room; NEW old man close lying, low; NEW family leaving (three figures, soft)
- **Actors at the cut:** old = lie_close_34FR_low; family = leaving_soft; door = open
- **Swap drawings on beats:** door -> shut (f1729)
- **Clear of band:** Face y 600-920; the quilt in deep shadow in y 1290-1440.

### Shot 19  (1.75 s, frames 1794-1898)  FLOOR_SIDE AGAIN (13's lens): he lies still while the days cycle across the floor: the door's light sweeps day, night (the oil lamp), day

- **Idea:** He lies there day after day: the light sweeps across the room from day to night to day, and he does not move.
- **Who / view:** 13's floor-level lens, a little wider: the old man lying on the yo, quilt to the chin, eyes open; the door's light pours across the floor paper and sweeps: grey day, blue night with the small oil lamp glowing on the soban, grey day again.
- **Place:** room (FLOOR_SIDE, cycle). **Size / angle:** medium: his head and shoulders 500 px; eye level (the floor's).
- **Bands:** top: The paper door (y 210-620) changing light. | middle: His face x 560, y 760 (270 px). | bottom: The quilt and the floor paper; the band holds the quilt in shadow.
- **Faces:** old man: still, open eyes (straight).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the door BEHIND him carrying the day; the oil lamp on the soban at night as a warm low key
- **Colour:** GREY-BLUE ROOM, days cycling across the floor (19), the locked top-down in flat grey daylight (21-23), dimmer each line; the darkest frame of the story at 'weaker' (25). (bake mood `om_room_cycle`)
- **Drawings:** NEW light state 'cycle' for the Room (day, night with the oil lamp, day)
- **Actors at the cut:** old = lie_quilt_chin_34FR
- **Clear of band:** Face y 620-900; the quilt in shadow in y 1290-1440.

### Shot 20  (1.07 s, frames 1899-1962)  HIGH THREE-QUARTER CLOSE: his ball hands lift the jupan off the floor and lay it on his chest; both hands fold on it

- **Idea:** He lifts the jupan from the floor and lays it on his chest, both ball hands folded on it, as if laying down a tool.
- **Who / view:** High over his chest: his face at the top, three-quarter, eyes looking down along his body; his two ball hands bring the jupan in from the right edge and lay it flat on the quilt over his chest, then fold on top of it. The years rod reads 3.
- **Place:** room (HANDS_HIGH, day_grey). **Size / angle:** insert: the jupan 460 px across his chest; his face at the top 300 px; high (above his chest).
- **Bands:** top: His face and the begae (y 210-560). | middle: The jupan on his chest x 540, y 860. | bottom: The quilt; the band holds the quilt's folds in shadow.
- **Faces:** old man: solemn (straight).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the grey door light BEHIND his head (cool rim on brows); soft fill
- **Colour:** GREY-BLUE ROOM, days cycling across the floor (19), the locked top-down in flat grey daylight (21-23), dimmer each line; the darkest frame of the story at 'weaker' (25). (bake mood `om_room_grey`)
- **Big poses (own drawings):** old man's ball hands laying the jupan on his chest, high
- **Drawings:** NEW camera HANDS_HIGH in the Room; NEW old man hands laying the jupan on his chest (high, face at top)
- **Actors at the cut:** old = hands_lift_jupan_high; jupan = in_hands
- **Swap drawings on beats:** jupan -> on_chest (f1915)
- **Clear of band:** Face y 230-560; hands and jupan y 700-1040; the quilt in shadow in y 1290-1440.

### Shot 21  (1.82 s, frames 1963-2071)  THE TOP-DOWN LOCK IN BED (BED_TOPDOWN = TOPDOWN_LOCK, 4's composition): he lies dead straight on the yo, quilt to the chin, the jupan on his chest, both ball hands folded on it, eyes on the ceiling = straight into the lens, mouth flat; cool grey light through the paper door

- **Idea:** The deadpan countdown: he lies dead straight and moves one bead per line with a bookkeeper's care. First line: the bead set at three.
- **Who / view:** Straight down, 4's lens and placement exactly: his head on the begae at the top (x 540, y 430), the headband, the long brows lying flat, eyes open into the lens, mouth a flat line; the persimmon quilt to his chin and down his body; the jupan on his chest at (540, 800), both ball hands folded on it; the soban beside the mat at the right with a porridge bowl; the yellow floor paper. On 'years' one ball hand unfolds and gives the third year bead a small push home (two drawn ink ticks: the drawn clack), then refolds.
- **Place:** room (BED_TOPDOWN, day_grey). **Size / angle:** full: the whole lying body 860 px tall, head 240 px; top-down (TOPDOWN_LOCK).
- **Bands:** top: His face and the begae (y 300-560). | middle: The jupan and his folded hands (540, 800). | bottom: The quilt to y 1280, the soban at the right edge; the band holds the floor paper and the quilt's foot in cool shadow.
- **Faces:** old man: flat, eyes up into the lens (deadpan).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the grey day BEHIND the paper door at the right of frame (cool), a soft rim on the quilt's ridge and his brows; dust in the light beam
- **Colour:** GREY-BLUE ROOM, days cycling across the floor (19), the locked top-down in flat grey daylight (21-23), dimmer each line; the darkest frame of the story at 'weaker' (25). (bake mood `om_room_grey`)
- **Big poses (own drawings):** old man lying top-down in bed (TOPDOWN_LOCK), hands folded on the jupan; flick and sweep hand drawings
- **Drawings:** NEW camera BED_TOPDOWN in the Room (= TOPDOWN_LOCK); NEW old man top-down in bed, hands folded on the jupan (drained, weak); NEW flick hand drawing (one bead); NEW sweep hand drawing (arm across the chest); NEW jupan top-down readings 3+0, 2+11, 2+10
- **Actors at the cut:** old = bed_topdown_flat; jupan = chest; soban = bowl
- **Swap drawings on beats:** old -> bed_topdown_flick (f1984); jupan -> y3m0 (f1984)
- **Clear of band:** Face y 310-560; hands and jupan y 720-900; the quilt's foot and floor paper in cool shadow in y 1290-1440.

### Shot 22  (2.47 s, frames 2072-2219)  THE TOP-DOWN LOCK IN BED (BED_TOPDOWN = TOPDOWN_LOCK, 4's composition): he lies dead straight on the yo, quilt to the chin, the jupan on his chest, both ball hands folded on it, eyes on the ceiling = straight into the lens, mouth flat; cool grey light through the paper door

- **Idea:** The deadpan countdown: he lies dead straight and moves one bead per line with a bookkeeper's care. Second line: the sweep; a fresh porridge bowl on the soban.
- **Who / view:** Straight down, 4's lens and placement exactly: his head on the begae at the top (x 540, y 430), the headband, the long brows lying flat, eyes open into the lens, mouth a flat line; the persimmon quilt to his chin and down his body; the jupan on his chest at (540, 800), both ball hands folded on it; the soban beside the mat at the right with a porridge bowl; the yellow floor paper. On 'eleven' the hand sweeps across his chest: one year bead down and eleven month beads up in one move (the only big move of the three, a NEW drawing), then refolds.
- **Place:** room (BED_TOPDOWN, day_grey). **Size / angle:** full: the whole lying body 860 px tall, head 240 px; top-down (TOPDOWN_LOCK).
- **Bands:** top: His face and the begae (y 300-560). | middle: The jupan and his folded hands (540, 800). | bottom: The quilt to y 1280, the soban at the right edge; the band holds the floor paper and the quilt's foot in cool shadow.
- **Faces:** old man: flat, eyes up into the lens (deadpan).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the grey day BEHIND the paper door at the right of frame (cool), a soft rim on the quilt's ridge and his brows; dust in the light beam
- **Colour:** GREY-BLUE ROOM, days cycling across the floor (19), the locked top-down in flat grey daylight (21-23), dimmer each line; the darkest frame of the story at 'weaker' (25). (bake mood `om_room_grey`)
- **Big poses (own drawings):** old man lying top-down in bed (TOPDOWN_LOCK), hands folded on the jupan; flick and sweep hand drawings
- **Drawings:** 
- **Actors at the cut:** old = bed_topdown_flat; jupan = chest; soban = bowl
- **Swap drawings on beats:** old -> bed_topdown_sweep (f2114); jupan -> y2m11 (f2114)
- **Clear of band:** Face y 310-560; hands and jupan y 720-900; the quilt's foot and floor paper in cool shadow in y 1290-1440.

### Shot 23  (2.13 s, frames 2220-2347)  THE TOP-DOWN LOCK IN BED (BED_TOPDOWN = TOPDOWN_LOCK, 4's composition): he lies dead straight on the yo, quilt to the chin, the jupan on his chest, both ball hands folded on it, eyes on the ceiling = straight into the lens, mouth flat; cool grey light through the paper door

- **Idea:** The deadpan countdown: he lies dead straight and moves one bead per line with a bookkeeper's care. Third line: the smallest flick; another fresh bowl.
- **Who / view:** Straight down, 4's lens and placement exactly: his head on the begae at the top (x 540, y 430), the headband, the long brows lying flat, eyes open into the lens, mouth a flat line; the persimmon quilt to his chin and down his body; the jupan on his chest at (540, 800), both ball hands folded on it; the soban beside the mat at the right with a porridge bowl; the yellow floor paper. On 'ten' ONE month bead flicked down, the smallest move of the three; his eyes do not leave the lens.
- **Place:** room (BED_TOPDOWN, day_grey). **Size / angle:** full: the whole lying body 860 px tall, head 240 px; top-down (TOPDOWN_LOCK).
- **Bands:** top: His face and the begae (y 300-560). | middle: The jupan and his folded hands (540, 800). | bottom: The quilt to y 1280, the soban at the right edge; the band holds the floor paper and the quilt's foot in cool shadow.
- **Faces:** old man: flat, eyes up into the lens (deadpan).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the grey day BEHIND the paper door at the right of frame (cool), a soft rim on the quilt's ridge and his brows; dust in the light beam
- **Colour:** GREY-BLUE ROOM, days cycling across the floor (19), the locked top-down in flat grey daylight (21-23), dimmer each line; the darkest frame of the story at 'weaker' (25). (bake mood `om_room_grey`)
- **Big poses (own drawings):** old man lying top-down in bed (TOPDOWN_LOCK), hands folded on the jupan; flick and sweep hand drawings
- **Drawings:** 
- **Actors at the cut:** old = bed_topdown_flat; jupan = chest; soban = bowl
- **Swap drawings on beats:** old -> bed_topdown_flick (f2266); jupan -> y2m10 (f2266)
- **Clear of band:** Face y 310-560; hands and jupan y 720-900; the quilt's foot and floor paper in cool shadow in y 1290-1440.

### Shot 24  (1.62 s, frames 2348-2444)  LOW AT THE SOBAN FROM THE OTHER SIDE (15's tray, reversed): a fresh bowl untouched in the foreground, beyond it his thinner face on the pillow, the quilt flatter; the light dims a step

- **Idea:** Days pass: another untouched bowl, the quilt flatter over a thinner body, the light a step dimmer on 'day'.
- **Who / view:** Tray height from the door side: a fresh porridge bowl and spoon on the soban at the lower left, no steam now; beyond it the old man's face on the begae, three-quarter front-left, half-shut eyes, thinner neck; the quilt lies flatter; the jupan's edge on his chest.
- **Place:** room (SOBAN_LOW, dim_grey). **Size / angle:** medium: the bowl 380 px in the foreground left; his face 330 px beyond; eye level (the tray's, from the door side).
- **Bands:** top: The screen and the wall in dim light (y 210-520). | middle: His face x 640, y 680 (300 px). | bottom: The soban y 900-1220; the band holds the tray's legs and the floor in dark shadow.
- **Faces:** old man: fading (straight).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the dim day BEHIND him through the paper door (cool rim), no warm fill
- **Colour:** GREY-BLUE ROOM, days cycling across the floor (19), the locked top-down in flat grey daylight (21-23), dimmer each line; the darkest frame of the story at 'weaker' (25). (bake mood `om_room_dim`)
- **Big poses (own drawings):** old man lying thinner, half-shut eyes, three-quarter front-left
- **Drawings:** NEW old man lying thin, three-quarter front-left (weak); NEW bowl cold (no steam)
- **Actors at the cut:** old = lie_thin_34FL; soban = bowl_cold
- **Clear of band:** Face y 540-820; the bowl y 900-1060; dark floor in y 1290-1440.

### Shot 25  (1.32 s, frames 2445-2523)  HIGH CLOSE ON HIS FRAIL FACE: hollow cheeks, sunken eyes, the brows limp; the darkest frame of the story

- **Idea:** His face on the pillow, frail: hollow cheeks, sunken eyes, one slow blink. The darkest frame before the turn.
- **Who / view:** High and close over the begae: his face three-quarter left, the cheeks hollowed with a soft cool shadow, the eyes sunk under heavy lids, the long brows lying limp on the pillow, the goatee thin; the jupan's top edge at the bottom of frame; one slow blink.
- **Place:** room (FACE_HIGH, dim_grey). **Size / angle:** close: his head 600 px; high (above the pillow).
- **Bands:** top: The begae's embroidered end-cap and the dim floor (y 210-420). | middle: His face x 540, y 720 (340 px). | bottom: His neck, the quilt's edge and the jupan's top edge y 1000-1250; the band holds the quilt in deep shadow.
- **Faces:** old man: frail, nearly gone (straight).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the dim grey day BEHIND his head (a thin cool rim), no fill: the darkest frame (mean brightness >= 30)
- **Colour:** GREY-BLUE ROOM, days cycling across the floor (19), the locked top-down in flat grey daylight (21-23), dimmer each line; the darkest frame of the story at 'weaker' (25). (bake mood `om_room_dark`)
- **Big poses (own drawings):** old man frail face, high close
- **Drawings:** NEW camera FACE_HIGH in the Room; NEW old man frail face, high close (hollow cheeks)
- **Actors at the cut:** old = face_frail_high
- **Clear of band:** Face y 430-1010; the quilt in deep shadow in y 1290-1440.

### Shot 27  (1.25 s, frames 2629-2703)  INSIDE, FROM BEHIND THE MAT: the old man's face low in the foreground; the paper door slides open and the boy's face appears in a block of warm daylight

- **Idea:** Inside, the door slides open and daylight pours into the grey room; the boy's face peeks in, the first warm colour in the room.
- **Who / view:** From the mat's far end: the old man's head on the begae low at the right, three-quarter front-right, frail; across the room the hanji door slides open on 'visit' and the boy's face and shoulders appear in a block of warm daylight, his braid and red ribbon over his shoulder.
- **Place:** room (DOOR_IN, dim_grey -> boy_day). **Size / angle:** medium: the old man's head 360 px low right; the boy chest-up in the door 300 px; eye level (the mat's).
- **Bands:** top: The door frame and the daylight (y 210-700). | middle: The boy's face x 420, y 560 (200 px); the old man's face x 760, y 940 (230 px). | bottom: The quilt; the band holds the quilt in shadow.
- **Faces:** boy: curious; old man: dull, turning his eyes.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the warm day BEHIND the boy through the door (gold rim), the room still cool grey around the old man
- **Colour:** THE FIRST WARM LIGHT: the boy brings daylight (26-27); in the room the light grows on him in four tiers (31-34): grey, a soft glow, brighter on the old man, white-gold door with rays; the caption band kept in the floor's cool shadow under TWICE?. (bake mood `om_room_door`)
- **Big poses (own drawings):** boy in the doorway, three-quarter front-left; old man lying low foreground, three-quarter front-right
- **Drawings:** NEW camera DOOR_IN in the Room (light state boy_day); NEW boy peeking in the doorway; NEW old man lying frail, low foreground
- **Actors at the cut:** old = lie_frail_34FR; door = shut; boy = offscreen
- **Swap drawings on beats:** door -> open (f2647); boy -> peek_34FL (f2647)
- **Clear of band:** Faces y 450-1060; the quilt in shadow in y 1290-1440.

### Shot 28  (1.60 s, frames 2704-2799)  CLOSE ON THE BOY in the doorway light: his eyes go from the old man to the jupan on his chest; behind him through the door, the hill on the horizon

- **Idea:** He knew the rule too: close on the boy, the hill behind him through the open door; his eyes go from the old man to the jupan.
- **Who / view:** Close on the boy in the open doorway: three-quarter front-left, big round eyes, the braid over his shoulder; behind him through the door the yard and, far away, the green pass with the path. His eye dots slide from the old man (frame left) down to the jupan on the old man's chest (out of frame, low left) on 'rule'.
- **Place:** room (BOY_CLOSE, boy_day). **Size / angle:** close: the boy's head 540 px; eye level (his, kneeling at the door).
- **Bands:** top: The pass on the horizon through the door (y 210-460). | middle: His eyes y 620, x 560. | bottom: His vest; the band holds his brown vest in shadow.
- **Faces:** boy: curious, thinking (one brow higher).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the warm day BEHIND him (gold rim on his hair and ear), a cool fill from the room on his face
- **Colour:** THE FIRST WARM LIGHT: the boy brings daylight (26-27); in the room the light grows on him in four tiers (31-34): grey, a soft glow, brighter on the old man, white-gold door with rays; the caption band kept in the floor's cool shadow under TWICE?. (bake mood `om_room_door`)
- **Big poses (own drawings):** boy close, three-quarter front-left; eyes-to-jupan variant
- **Drawings:** NEW camera BOY_CLOSE in the Room (the pass far through the door); NEW boy close + eye variant
- **Actors at the cut:** boy = close_34FL
- **Swap drawings on beats:** boy -> close_eyes_jupan (f2731)
- **Clear of band:** Face y 350-890; the vest in shadow in y 1290-1440.

### Shot 29  (1.20 s, frames 2800-2871)  HIGH: the boy sitting cross-legged by the mat, the old man lying beside him under the quilt

- **Idea:** The boy sits cross-legged by the mat, close to the old man, and looks at the jupan.
- **Who / view:** From above the screen: the boy sitting cross-legged at the right of the mat, three-quarter front-right, head tilted 15 degrees, hands in his lap, braid down his back with the ribbon on the floor; the old man on the mat at the left, face up, the jupan on his chest; the door's warm light across the floor between them.
- **Place:** room (BOY_SIT_HIGH, boy_day). **Size / angle:** medium: the boy seated 440 px; the old man's head 260 px; high (above the screen).
- **Bands:** top: The door's light on the floor (y 210-520). | middle: The boy's face x 700, y 640 (240 px); the old man's face x 330, y 760. | bottom: The quilt and the boy's crossed legs y 1000-1250; the band holds the floor in shadow.
- **Faces:** boy: curious; old man: dull.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the warm day BEHIND the boy from the door (gold rim), the old man's side cool
- **Colour:** THE FIRST WARM LIGHT: the boy brings daylight (26-27); in the room the light grows on him in four tiers (31-34): grey, a soft glow, brighter on the old man, white-gold door with rays; the caption band kept in the floor's cool shadow under TWICE?. (bake mood `om_room_door`)
- **Big poses (own drawings):** boy sitting cross-legged, high three-quarter front-right
- **Drawings:** NEW camera BOY_SIT_HIGH in the Room; NEW boy sitting cross-legged, head tilted, high
- **Actors at the cut:** boy = sit_cross_34FR_high; old = lie_faceup_high
- **Clear of band:** Faces y 520-880; hands y 880-1000; the floor in shadow in y 1290-1440.

### Shot 30  (2.30 s, frames 2872-3009)  NEAR AND FAR: the old man's head low on the pillow in the near left (cheek, brows, goatee), the boy big at the right, head tilted, one ball hand raised on 'question'

- **Idea:** He asks one simple question: the boy tilts his head, one brow up, and raises one ball hand; the old man's eyes turn to him for the first time.
- **Who / view:** Low from beside the pillow: the old man's head on the begae in the near left, three-quarter front-right with the cheek, the long brows and the goatee clear, eyes turning to the boy; the boy at the right, chest-up, three-quarter front-left, head tilted, one brow up; on 'question' one ball hand lifts beside his face (the asking gesture).
- **Place:** room (TWO_SHOT, boy_day). **Size / angle:** medium: the boy chest-up 540 px; the old man's head in the near left 380 px; low (the pillow's: the near head at the lens, the boy above).
- **Bands:** top: The door's light behind the boy (y 210-500). | middle: The boy's face x 700, y 600 (300 px); the old man's face x 280, y 980. | bottom: The quilt and the boy's lap; the band holds the quilt in shadow.
- **Faces:** boy: curious; old man: dull, then a flicker.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the warm day BEHIND the boy (gold rim on hair and ribbon), cool fill on the old man
- **Colour:** THE FIRST WARM LIGHT: the boy brings daylight (26-27); in the room the light grows on him in four tiers (31-34): grey, a soft glow, brighter on the old man, white-gold door with rays; the caption band kept in the floor's cool shadow under TWICE?. (bake mood `om_room_door`)
- **Big poses (own drawings):** boy seated chest-up, head tilt, hand raised; three-quarter front-left; old man on the pillow near left, three-quarter front-right
- **Drawings:** NEW camera TWO_SHOT in the Room; NEW boy seated tilt + asking hand; NEW old man near on the pillow (eyes ahead, eyes to boy)
- **Actors at the cut:** boy = sit_tilt_34FL; old = pillow_near_34FR
- **Swap drawings on beats:** boy -> ask_hand_34FL (f2945); old -> pillow_eyes_boy (f2945)
- **Clear of band:** Faces y 450-1160; the boy's raised hand y 560-700; the quilt in shadow in y 1290-1440.

### Shot 31  (1.45 s, frames 3010-3096)  THE BOY_TIER LOCK (Galaxy Brain redrawn as light tiers, never a brain picture): the boy chest-up front right, three-quarter front-left, the jupan in his hands; the old man lying in the background left, head on the pillow; the paper door behind the boy

- **Idea:** Tier 1: the boy lifts the jupan and on 'once' pushes the year beads back up to three (the months cleared): grey room light.
- **Who / view:** The boy big at the right, chest-up, three-quarter front-left, the jupan held at his chest in both ball hands, its years rod readable; the braid and red ribbon over his shoulder; behind him the hanji door; the old man in the background left, head on the begae, eyes on the boy. On 'once' he pushes the year beads up to THREE and sweeps the months down (NEW drawing); grey light.
- **Place:** room (BOY_TIER, tier1). **Size / angle:** medium: the boy chest-up 560 px; the old man's head 240 px behind; eye level (the seated boy's).
- **Bands:** top: The paper door behind the boy, its glow growing tier by tier (y 210-620). | middle: The boy's face x 680, y 600 (300 px); the old man's face x 260, y 760. | bottom: The jupan in his hands y 880-1100; his lap; the band holds the floor in cool shadow.
- **Faces:** boy: curious -> clever; old man: dull -> lit.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the paper door BEHIND the boy is the source: tier 1 (tier1)
- **Colour:** THE FIRST WARM LIGHT: the boy brings daylight (26-27); in the room the light grows on him in four tiers (31-34): grey, a soft glow, brighter on the old man, white-gold door with rays; the caption band kept in the floor's cool shadow under TWICE?. (bake mood `om_room_tier1`)
- **Big poses (own drawings):** boy seated chest-up with the jupan, tier 1 drawing
- **Drawings:** NEW camera BOY_TIER in the Room with light states tier1, tier2, tier3; NEW boy chest-up with the jupan: tier 1 (beads up) drawing; NEW boy tier 2 (jupan raised to show); NEW boy tier 3 (clever: chin level, half-lidded, small closed smile); NEW old man background on the pillow (dull, lit variants); NEW jupan in the boy's hands: readings 2+10, 3+0
- **Actors at the cut:** boy = tier_34FL; old = pillow_bg_34FR; jupan = in_boy_hands
- **Swap drawings on beats:** boy -> tier1_beads_up (f3040); jupan -> y3m0 (f3040)
- **Clear of band:** Faces y 450-900; the jupan y 880-1100; the floor in cool shadow in y 1290-1440.

### Shot 32  (1.32 s, frames 3097-3175)  THE BOY_TIER LOCK (Galaxy Brain redrawn as light tiers, never a brain picture): the boy chest-up front right, three-quarter front-left, the jupan in his hands; the old man lying in the background left, head on the pillow; the paper door behind the boy

- **Idea:** Tier 2: he raises the jupan to show it; a soft warm glow grows round his head and the door behind him starts to brighten.
- **Who / view:** The boy big at the right, chest-up, three-quarter front-left, the jupan held at his chest in both ball hands, its years rod readable; the braid and red ribbon over his shoulder; behind him the hanji door; the old man in the background left, head on the begae, eyes on the boy. On 'years' he raises the jupan to show it (NEW drawing); a soft warm glow round his head; the door starts to brighten.
- **Place:** room (BOY_TIER, tier2). **Size / angle:** medium: the boy chest-up 560 px; the old man's head 240 px behind; eye level (the seated boy's).
- **Bands:** top: The paper door behind the boy, its glow growing tier by tier (y 210-620). | middle: The boy's face x 680, y 600 (300 px); the old man's face x 260, y 760. | bottom: The jupan in his hands y 880-1100; his lap; the band holds the floor in cool shadow.
- **Faces:** boy: curious -> clever; old man: dull -> lit.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the paper door BEHIND the boy is the source: tier 2 (tier2)
- **Colour:** THE FIRST WARM LIGHT: the boy brings daylight (26-27); in the room the light grows on him in four tiers (31-34): grey, a soft glow, brighter on the old man, white-gold door with rays; the caption band kept in the floor's cool shadow under TWICE?. (bake mood `om_room_tier2`)
- **Big poses (own drawings):** boy seated chest-up with the jupan, tier 2 drawing
- **Drawings:** 
- **Actors at the cut:** boy = tier_34FL; old = pillow_bg_34FR; jupan = in_boy_hands
- **Swap drawings on beats:** boy -> tier2_show (f3117)
- **Clear of band:** Faces y 450-900; the jupan y 880-1100; the floor in cool shadow in y 1290-1440.

### Shot 33  (1.32 s, frames 3176-3254)  THE BOY_TIER LOCK (Galaxy Brain redrawn as light tiers, never a brain picture): the boy chest-up front right, three-quarter front-left, the jupan in his hands; the old man lying in the background left, head on the pillow; the paper door behind the boy

- **Idea:** Tier 3: his head tilt straightens, chin level, half-lidded clever eyes, a small closed smile; the glow brightens and lights the old man's face.
- **Who / view:** The boy big at the right, chest-up, three-quarter front-left, the jupan held at his chest in both ball hands, its years rod readable; the braid and red ribbon over his shoulder; behind him the hanji door; the old man in the background left, head on the begae, eyes on the boy. On 'get' his tilt straightens: chin level, half-lidded clever eyes, a small closed smile (NEW drawing); the glow brightens and reaches the old man's face.
- **Place:** room (BOY_TIER, tier3). **Size / angle:** medium: the boy chest-up 560 px; the old man's head 240 px behind; eye level (the seated boy's).
- **Bands:** top: The paper door behind the boy, its glow growing tier by tier (y 210-620). | middle: The boy's face x 680, y 600 (300 px); the old man's face x 260, y 760. | bottom: The jupan in his hands y 880-1100; his lap; the band holds the floor in cool shadow.
- **Faces:** boy: curious -> clever; old man: dull -> lit.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the paper door BEHIND the boy is the source: tier 3 (tier3)
- **Colour:** THE FIRST WARM LIGHT: the boy brings daylight (26-27); in the room the light grows on him in four tiers (31-34): grey, a soft glow, brighter on the old man, white-gold door with rays; the caption band kept in the floor's cool shadow under TWICE?. (bake mood `om_room_tier3`)
- **Big poses (own drawings):** boy seated chest-up with the jupan, tier 3 drawing
- **Drawings:** 
- **Actors at the cut:** boy = tier_34FL; old = pillow_bg_34FR; jupan = in_boy_hands
- **Swap drawings on beats:** boy -> tier3_clever (f3214); old -> pillow_bg_lit (f3214)
- **Clear of band:** Faces y 450-900; the jupan y 880-1100; the floor in cool shadow in y 1290-1440.

### Shot 34  (1.53 s, frames 3255-3346)  TIER 4, LOW FROM THE MAT: the boy holds the jupan out at arm's length toward the old man (and the lens), six beads up; the door behind him glows white-gold and soft rays fan from his head

- **Idea:** Tier 4 on 'twice?': the boy holds the jupan out at arm's length, three MORE beads pushed up (six); the door behind him blazes white-gold and soft rays fan from his head. The question as a picture.
- **Who / view:** From the old man's pillow, low: the boy big, three-quarter front-left, one ball hand holding the jupan out toward the lens at arm's length (the jupan large and foreshortened, six year beads up on the rod), the other hand on his knee, the clever small smile; behind him the paper door blazes white-gold and soft rays fan from behind his head (depthlight glow + rays, all above y 1230); the old man's quilt edge in the near bottom-left corner.
- **Place:** room (TIER4_LOW, tier4). **Size / angle:** close: the boy chest-up 620 px, the jupan 500 px toward the lens; low (the old man's eye line from the pillow).
- **Bands:** top: The white-gold door and the rays (y 210-700). | middle: The boy's face x 640, y 560 (300 px); the jupan x 460, y 900. | bottom: The quilt's dark edge in the near corner and the floor in cool shadow; the band holds DARK COOL floor shadow under the red TWICE?.
- **Faces:** boy: clever, sure; (the old man is the lens).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the door BEHIND the boy at full white-gold with rays; a warm bounce on his face from the floor; the near quilt in shadow
- **Colour:** THE FIRST WARM LIGHT: the boy brings daylight (26-27); in the room the light grows on him in four tiers (31-34): grey, a soft glow, brighter on the old man, white-gold door with rays; the caption band kept in the floor's cool shadow under TWICE?. (bake mood `om_room_tier4`)
- **Big poses (own drawings):** boy chest-up holding the jupan out at arm's length, low, three-quarter front-left
- **Drawings:** NEW camera TIER4_LOW in the Room with light state tier4 (white-gold door, rays); NEW boy arm-out with the jupan, low (foreshortened); NEW jupan held out, foreshortened, reading 6
- **Actors at the cut:** boy = tier4_arm_out_low; jupan = held_out_y6; quilt = near_edge; door = tier3_glow
- **Swap drawings on beats:** door -> tier4_blaze (f3271)
- **Clear of band:** Face y 410-720; the held-out jupan y 760-1060; rays end above y 1230; the quilt edge and floor in DARK COOL shadow in y 1290-1440 (red TWICE?, f3255-3347).

### Shot 35  (1.38 s, frames 3347-3429)  CLOSE ON THE OLD MAN ON THE PILLOW, the white-gold light on him now: his eye dots slide from the ceiling to the jupan

- **Idea:** Close on his frail face: the gold light reaches him, and his eye dots slide from the ceiling to the jupan held out above him.
- **Who / view:** At pillow height: his face three-quarter front-right, frail, the long brows flat, lit gold from the door now; on 'eyes' his eye dots slide from the ceiling to the jupan whose foreshortened end hangs in the top-left corner.
- **Place:** room (PILLOW_CLOSE, tier4). **Size / angle:** close: his head 600 px; eye level (the pillow's).
- **Bands:** top: The jupan's end in the corner and the gold glow (y 210-460). | middle: His eyes y 680, x 560. | bottom: The quilt to his chin; the band holds the quilt in shadow.
- **Faces:** old man: frail, then a spark.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the white-gold door BEHIND the boy (out of frame) now lights his face from the left; cool rim on the right
- **Colour:** BRIGHT GOLD MORNING on the pass: sun behind the crest, long cool shadows down the slope (the cool field under FALL), the grass lit gold-green; warming to amber at the end (46). (bake mood `om_room_tier4`)
- **Big poses (own drawings):** old man close on the pillow, eyes-to-jupan variant
- **Drawings:** NEW camera PILLOW_CLOSE in the Room; NEW old man close on the pillow lit gold, eye variants
- **Actors at the cut:** old = pillow_close_34FR; jupan = corner_end
- **Swap drawings on beats:** old -> pillow_eyes_jupan (f3390)
- **Clear of band:** Face y 420-940; the quilt in shadow in y 1290-1440.

### Shot 36  (0.98 s, frames 3430-3488)  LOW, ON 'WIDE': he is bolt upright in one new drawing, eyes wide and round, the long white brows shot up, the pink cheek marks back

- **Idea:** The turn: cut on 'wide' to him sitting bolt upright, eyes round with catchlights, brows shot up, and his pink cheeks are back.
- **Who / view:** Low from the floor beside the mat: the old man sitting straight up out of the quilt, chest-up, three-quarter front-left, eyes round and wide with catchlights, the long white brows shot up like antennae, mouth open a little, the PINK CHEEK OVALS back; the quilt fallen to his waist; the bright door behind him.
- **Place:** room (UPRIGHT_LOW, door_bright). **Size / angle:** close: him sitting chest-up 600 px; low (the floor's, looking up).
- **Bands:** top: The bright door and its lattice behind his head (y 210-520). | middle: His eyes y 600, x 520. | bottom: The quilt at his waist y 1100-1300; the band holds the quilt's folds in shadow.
- **Faces:** old man: wide-eyed, alive.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the bright door BEHIND him (white-warm rim on his headband, brows and shoulders), warm fill
- **Colour:** BRIGHT GOLD MORNING on the pass: sun behind the crest, long cool shadows down the slope (the cool field under FALL), the grass lit gold-green; warming to amber at the end (46). (bake mood `om_room_bright`)
- **Big poses (own drawings):** old man bolt upright, eyes wide, low three-quarter front-left
- **Drawings:** NEW camera UPRIGHT_LOW in the Room; NEW old man bolt upright, eyes wide, cheeks pink (strong)
- **Actors at the cut:** old = bolt_upright_low_34FL; quilt = at_waist
- **Clear of band:** Face y 380-860; hands y 900-1200; the quilt in shadow in y 1290-1440.

### Shot 37  (1.50 s, frames 3489-3578)  MEDIUM WIDE IN THE ROOM, slightly high: he flings the persimmon quilt up and off; on 'blanket' it lands over the boy, leaving one ball hand sticking out, still holding the jupan up

- **Idea:** He flings the quilt off; on 'blanket' it lands on the boy and covers him completely, except one ball hand sticking out, still holding the jupan straight up. The old man is already rising.
- **Who / view:** Slightly high across the mat: at the cut the old man sits on the yo, three-quarter front-right, both ball hands flinging the persimmon quilt up and away (the quilt a big flying shape); at 'blanket' it lands over the boy at the right, a big orange lump with ONE ball hand sticking out of the top, holding the jupan straight up and steady, the braid's red ribbon poking out at the bottom; the old man is up on one knee, heading for the door.
- **Place:** room (QUILT_THROW, door_bright). **Size / angle:** medium: the old man chest-up 500 px; the quilt-covered boy 420 px; high (slight: from above the screen's edge).
- **Bands:** top: The bright door (y 210-500). | middle: The old man's face x 360, y 600 (270 px); the jupan held up x 760, y 560. | bottom: The quilt lump y 800-1260; the band holds the floor in shadow at the lump's foot.
- **Faces:** old man: wide-eyed, eager; boy: hidden (the steady hand is his face here).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the bright door BEHIND the old man (warm rim), warm fill; the quilt glows orange
- **Colour:** BRIGHT GOLD MORNING on the pass: sun behind the crest, long cool shadows down the slope (the cool field under FALL), the grass lit gold-green; warming to amber at the end (46). (bake mood `om_room_bright`)
- **Big poses (own drawings):** old man flinging the quilt, sitting, three-quarter front-right; old man rising on one knee; boy under the quilt: lump with one arm holding the jupan up
- **Drawings:** NEW camera QUILT_THROW in the Room; NEW old man fling + rise drawings; NEW quilt flying (arc frames) and the lump over the boy; NEW boy seated surprised (before the quilt)
- **Actors at the cut:** old = fling_quilt_34FR; quilt = flying; boy = seated_surprised_34FL
- **Swap drawings on beats:** quilt -> on_boy (f3542); boy -> under_quilt_hand_up (f3542); old -> rise_one_knee_34FR (f3542)
- **Clear of band:** Faces y 460-760; the jupan hand y 480-640; the lump's foot in shadow in y 1290-1440.

## Batch C: Artist C - the village and the close: the villagers and the rule (7-8), the walk home (12), the boy arrives (26), the stride out (38), the montage G6 (42-46), the porch years later (47), the lesson on the hill (48-49), the past self in the room (50-51), the modern rhymes (52-56: C owns cast_C.py with the shelter, the modern bedroom, the park slope and the street step/stall) and the empty mat (57-58)

**Sets:** The modern sets in cast_C.py (shelter, top-down modern bedroom to TOPDOWN_LOCK, park slope, street step / stall); renders A's Pass from VILLAGE_STREAM, CAIRN_LOW, LANE_TRACK, YARD_GATE, LANE_LOW, MONTAGE_LOCK, FOOT_TOPDOWN (45), FOOT_CROWD, PORCH_DUSK, SEASONS_LOCK, STONE_STAND, and A's Room from DOOR_HALF, DOORWAY_OTS, BED_TOPDOWN (58).

**Cast and props to build:** builds cast_C.py (four modern sets) while A builds the layouts; poses A's villagers and modern figures; renders the Pass montage (42-46) and the sincere close (47-58).

### Shot 7  (1.70 s, frames 648-749)  AT THE STREAM, two grandmothers big in the foreground at the washing stones; up the slope behind them the old man walks down small and dazed; straight

- **Idea:** The village at the foot of the pass going about its day: two grandmothers washing at the stream; one looks up at the old man walking down the path. The rule is part of everyone's life here; nobody mocks it.
- **Who / view:** At the stream's flat washing stones: grandmother A big at the right, chest-up, three-quarter front-left, kneeling, a laundry bat resting in her ball hand, white chima, bun; grandmother B behind her at the left in profile, wringing a cloth. Behind them the thatched roofs, a low stone wall and onggi jars, and above, the slope with the path where the old man walks down, small (120 px), his stick in hand. The cairn small and straight at the crest.
- **Place:** pass (VILLAGE_STREAM, afternoon_warm). **Size / angle:** medium: the near grandmother chest-up 430 px wide, the second behind her; eye level (theirs, kneeling at the stones).
- **Bands:** top: The slope, the path and the small walking old man (y 210-560); the crest and cairn small. | middle: Grandmother A's face x 700, y 640 (260 px); grandmother B's face x 300, y 700. | bottom: The washing stones, the white cloth and the stream y 1000-1250; the band holds the stream's cool water.
- **Faces:** grandmother A: mild concern (straight); grandmother B: busy.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun BEHIND the slope (warm), rim on the grandmothers' buns and shoulders; a cool bounce off the water on their faces
- **Colour:** WARM GREEN LATE AFTERNOON on the pass: sun low behind the crest, gold rim, haze in the ridges; it COOLS on 'white' (6: a cloud shadow) and the hill's long shadow reaches him (10-11): the cool field under the red '3'. (bake mood `om_village_afternoon`)
- **Big poses (own drawings):** grandmother A kneeling with a laundry bat, three-quarter front-left; grandmother B wringing, profile; old man walking down, small, outdoor clothes
- **Drawings:** NEW camera VILLAGE_STREAM in the Pass (stream, washing stones, choga roofs, onggi); NEW grandmother A kneeling at the stones; NEW grandmother B wringing, profile; NEW old man walking down the path, small
- **Actors at the cut:** grandma_a = kneel_bat_34FL; grandma_b = wring_profile; old = walk_down_small
- **Clear of band:** Faces y 480-800; hands y 820-1100; the stream (cool water) in y 1290-1440.

### Shot 8  (1.53 s, frames 750-841)  LOW AT THE CREST: the seonangdang cairn and the cloth-tied tree, drawn straight; the jige farmer adds one stone to the cairn and bows his head

- **Idea:** The hill's rule, shown with respect: a farmer with a jige on his back sets one stone on the cairn at the crest and bows his head, as travellers did. The cloth strips stir.
- **Who / view:** Low at the crest: the cairn of piled grey stones at the left, the old tree behind it with white and coloured cloth strips; the jige farmer at the right, chest-up, three-quarter front-right, the A-frame with firewood on his back, straw hat; his ball hand setting one small stone on top of the cairn. At 'hill' his head bows a little, eyes closed. Beyond, the ridges in haze.
- **Place:** pass (CAIRN_LOW, afternoon_warm). **Size / angle:** medium: the farmer chest-up 450 px wide, the cairn 380 px; low (lens at the cairn's foot).
- **Bands:** top: The tree's branches and cloth strips against the sky (y 210-520). | middle: The farmer's face x 720, y 620 (270 px); the cairn top x 330, y 720. | bottom: The cairn's lower stones and the path y 950-1260; the band holds the cairn's shadowed stones and grass (dark).
- **Faces:** farmer: calm, respectful (straight).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun low BEHIND the tree (warm), the cloth strips glow; rim on the farmer's hat and the jige
- **Colour:** WARM GREEN LATE AFTERNOON on the pass: sun low behind the crest, gold rim, haze in the ridges; it COOLS on 'white' (6: a cloud shadow) and the hill's long shadow reaches him (10-11): the cool field under the red '3'. (bake mood `om_pass_afternoon`)
- **Big poses (own drawings):** jige farmer setting a stone on the cairn, three-quarter front-right, low; bowed variant
- **Drawings:** NEW camera CAIRN_LOW in the Pass (cairn, tree with cloth strips); NEW jige farmer placing a stone, low three-quarter; bowed variant
- **Actors at the cut:** jige_farmer = place_stone_34FR; cairn = straight
- **Swap drawings on beats:** jige_farmer -> bow_34FR (f791)
- **Clear of band:** Face y 480-780; hand on the cairn y 700-800; stones and grass in shadow in y 1290-1440.

### Shot 12  (1.95 s, frames 1115-1231)  TRACKING BACKWARD DOWN THE VILLAGE LANE AT BLUE DUSK, slightly low: the old man walks toward the lens shaking, the stick trembling; the jangseung pair behind him at the village entrance, straight

- **Idea:** He walks home through the village at dusk, shaking, leaning on his stick; on 'shaking' he glances back toward the hill. The guardian posts stand behind him, drawn straight.
- **Who / view:** In the lane between low stone walls and thatched roofs at blue dusk, the lens backing away in front of him: the old man chest-up, three-quarter front-left, both ball hands on the stick, the bundle on his back, his shoulders drawn in, a small tremble in the stick (2-drawing shiver on threes). Behind him at the lane's end the two carved jangseung posts stand straight and still, the hill dark beyond. At 'shaking' his head turns back over his right shoulder (cheek, brow tips and goatee showing).
- **Place:** pass (LANE_TRACK, dusk_blue). **Size / angle:** medium: the old man chest-up 500 px wide; low (slight: lens at his chest).
- **Bands:** top: The lane's end with the jangseung pair and the dark hill (y 210-560). | middle: His face x 470, y 620 (290 px). | bottom: His hands on the stick y 940-1150; the lane's earth; the band holds the lane in dusk shadow.
- **Faces:** old man: frightened, shaking (straight).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the last light BEHIND him over the hill (pale gold strip), a cool blue fill; a warm window glow from one house at the side on his cheek
- **Colour:** BLUE DUSK in the lane (12), then the ROOM in cool grey: the paper door the only light, a dim oil lamp at night; the family's side a little warmer (17), never cheerful. (bake mood `om_lane_dusk`)
- **Big poses (own drawings):** old man walking with the stick, shaking, three-quarter front-left; old man walking, looking back over his shoulder (cheek showing)
- **Drawings:** NEW camera LANE_TRACK in the Pass (lane, stone walls, jangseung pair, dusk_blue); NEW old man walking shaking with stick (2-drawing shiver); NEW old man walking look-back; NEW jangseung pair (straight, carved faces)
- **Actors at the cut:** old = walk_shaking_34FL; jangseung = pair_far
- **Swap drawings on beats:** old -> walk_lookback_34R (f1175)
- **Clear of band:** Face y 480-780; hands y 940-1150; the lane in dusk shadow in y 1290-1440.

### Shot 26  (1.75 s, frames 2524-2628)  LOW AT THE YARD GATE: the boy, chest-up, stops at the old man's gate in warm daylight; behind him the thatched house with its closed paper door

- **Idea:** The first warm light in a long time: a village boy stops at the gate, braid and red ribbon, and turns toward the house; on 'boy' his braid flicks.
- **Who / view:** Low at the yard's stone-wall gate in soft warm daylight: the boy chest-up at the left, three-quarter front-right, big round eyes, one brow higher, the braid over his shoulder with its red ribbon; behind him the thatched house, the maru porch and the shut paper door, onggi jars on their platform, the persimmon tree. On 'boy' he turns his head toward the house and the braid swings.
- **Place:** pass (YARD_GATE, day_soft). **Size / angle:** medium: the boy chest-up 470 px; low (lens at his waist).
- **Bands:** top: The thatched roof and the persimmon tree against a soft sky (y 210-560). | middle: The boy's face x 420, y 640 (290 px). | bottom: His vest and the gate's stones; the band holds the stone wall in shade.
- **Faces:** boy: curious.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the warm sun BEHIND the house roof (gold rim on the thatch and the boy's hair), warm front fill
- **Colour:** THE FIRST WARM LIGHT: the boy brings daylight (26-27); in the room the light grows on him in four tiers (31-34): grey, a soft glow, brighter on the old man, white-gold door with rays; the caption band kept in the floor's cool shadow under TWICE?. (bake mood `om_yard_day`)
- **Big poses (own drawings):** boy at the gate, low three-quarter front-right; head-turn variant
- **Drawings:** NEW camera YARD_GATE in the Pass (house, maru, onggi, persimmon tree); NEW boy chest-up low three-quarter front-right + turn (braid, red ribbon)
- **Actors at the cut:** boy = gate_34FR_low
- **Swap drawings on beats:** boy -> turn_house_34R (f2574)
- **Clear of band:** Face y 500-790; hands y 900-1100; the stone wall in shade in y 1290-1440.

### Shot 38  (1.80 s, frames 3579-3686)  LANE_LOW, the lane of 12 from the other end in bright morning: he strides toward the lens in his white bed clothes, barefoot, chin up; behind him the son stops mid-sentence

- **Idea:** He strides back through the village toward the hill, barefoot, chin up, in his bed clothes; behind him his son stops mid-sentence with his mouth open.
- **Who / view:** At eye level in the lane, the lens backing away: the old man striding toward us, chest-up, three-quarter front-right, chin up, eyes bright, pink cheeks, arms swinging, his white bed clothes rumpled; behind him in the lane the son at a gate, a bowl in his hands, mouth open in mid-word; on 'hill' the son turns to watch him go. Behind him, the lane's far end and his own thatched house; the pass he is heading for is behind the lens.
- **Place:** pass (LANE_LOW, morning_gold). **Size / angle:** medium: the old man chest-up 520 px; eye level (the son's, at the gate).
- **Bands:** top: The thatched roofs and the morning sky (y 210-500). | middle: His face x 520, y 600 (300 px). | bottom: His swinging arms and jacket; the band holds the lane's earth in the walls' cool morning shade.
- **Faces:** old man: determined, bright; son: mouth open (straight, puzzled).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the morning sun BEHIND him low over the roofs (gold rim), warm fill
- **Colour:** BRIGHT GOLD MORNING on the pass: sun behind the crest, long cool shadows down the slope (the cool field under FALL), the grass lit gold-green; warming to amber at the end (46). (bake mood `om_lane_morning`)
- **Big poses (own drawings):** old man striding barefoot in bed clothes, low three-quarter front-right; son in the background mid-word, turning
- **Drawings:** NEW camera LANE_LOW in the Pass (morning_gold); NEW old man striding (bed clothes, barefoot, cheeks pink); NEW son with a bowl mid-word + turning variant
- **Actors at the cut:** old = stride_34FR_low; son = midword_bg
- **Swap drawings on beats:** son -> turn_watch_34L (f3649)
- **Clear of band:** Face y 450-760; hands y 800-1100; the lane's earth in cool shade in y 1290-1440.

### Shot 42  (1.05 s, frames 4009-4071)  THE MONTAGE LOCK (MONTAGE_LOCK in the Pass): a high three-quarter from just above the stone, the crest BEHIND THE LENS (out of frame); the boy chest-up big in the foreground right by the stone with the jupan in both ball hands; the slope runs down behind him to the village at the foot where the villagers gather

- **Idea:** Roll 2: a log roll down the slope; the boy clacks three beads up; at the foot the farmer stands alone, mouth open.
- **Who / view:** High three-quarter from just above the stone: the boy big at the right, chest-up, three-quarter front-left, the jupan in both ball hands at his chest, braid and red ribbon; the stone at his side; below him the green-gold slope runs down to the village; mid-ground on the slope the old man log-rolling (laughing, stains 2); at the foot of the slope: the jige farmer alone, mouth open. On 'again' the boy clacks three more year beads up (9).
- **Place:** pass (MONTAGE_LOCK, morning). **Size / angle:** medium: the boy chest-up 480 px in the foreground right; the rolling old man 260 px mid-ground; high (slight: from above the stone).
- **Bands:** top: The slope running down to the village and the gathering crowd (y 210-700). | middle: The boy's face x 720, y 760 (260 px); the roll mid-ground x 380, y 560. | bottom: The jupan in his hands y 980-1180; the stone; the band holds the stone's shadow and grass in cool shade.
- **Faces:** boy: delighted, counting; villagers: astonished
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the morning sun BEHIND the crest (behind the lens's shoulder: gold rim on the boy's hair and ribbon), long cool shadows down the slope
- **Colour:** BRIGHT GOLD MORNING on the pass: sun behind the crest, long cool shadows down the slope (the cool field under FALL), the grass lit gold-green; warming to amber at the end (46). (bake mood `om_pass_morning`)
- **Big poses (own drawings):** boy chest-up at the stone with the jupan, high three-quarter front-left (clack drawing)
- **Drawings:** NEW camera MONTAGE_LOCK in the Pass (morning_gold, morning_high); NEW boy at the stone with the jupan + clack drawing; NEW old man far roll shapes: log, somersault, star; NEW jupan in the boy's hands: readings 6, 9, 12; NEW villagers at the foot, small: farmer alone; grandmothers peeking kindly; children rolling; the peddler's arm with the second jupan
- **Actors at the cut:** boy = mont_jupan_34FL; old = roll_far; jupan = boy_hands
- **Swap drawings on beats:** boy -> mont_clack (f4027); jupan -> y9 (f4027)
- **Clear of band:** Boy's face y 620-900; the jupan y 980-1180; grass in cool shade in y 1290-1440.

### Shot 43  (0.88 s, frames 4072-4124)  THE MONTAGE LOCK (MONTAGE_LOCK in the Pass): a high three-quarter from just above the stone, the crest BEHIND THE LENS (out of frame); the boy chest-up big in the foreground right by the stone with the jupan in both ball hands; the slope runs down behind him to the village at the foot where the villagers gather

- **Idea:** Roll 3 (jump cut, the sun higher): a forward somersault with the stick held high; the two grandmothers at the foot have dropped their laundry, one covering her eyes and peeking kindly through her ball hand; three more beads up.
- **Who / view:** High three-quarter from just above the stone: the boy big at the right, chest-up, three-quarter front-left, the jupan in both ball hands at his chest, braid and red ribbon; the stone at his side; below him the green-gold slope runs down to the village; mid-ground on the slope the old man somersaulting forward, the stick held high (stains 2); at the foot of the slope: the farmer and the two grandmothers, laundry dropped, one peeking kindly through her ball hand. The boy clacks three more up (12: the rod is full).
- **Place:** pass (MONTAGE_LOCK, morning). **Size / angle:** medium: the boy chest-up 480 px in the foreground right; the rolling old man 260 px mid-ground; high (slight: from above the stone).
- **Bands:** top: The slope running down to the village and the gathering crowd (y 210-700). | middle: The boy's face x 720, y 760 (260 px); the roll mid-ground x 380, y 560. | bottom: The jupan in his hands y 980-1180; the stone; the band holds the stone's shadow and grass in cool shade.
- **Faces:** boy: delighted, counting; villagers: warming
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the morning sun BEHIND the crest (behind the lens's shoulder: gold rim on the boy's hair and ribbon), long cool shadows down the slope
- **Colour:** BRIGHT GOLD MORNING on the pass: sun behind the crest, long cool shadows down the slope (the cool field under FALL), the grass lit gold-green; warming to amber at the end (46). (bake mood `om_pass_morning`)
- **Big poses (own drawings):** boy chest-up at the stone with the jupan, high three-quarter front-left (clack drawing)
- **Drawings:** 
- **Actors at the cut:** boy = mont_jupan_34FL; old = roll_far; jupan = boy_hands
- **Swap drawings on beats:** boy -> mont_clack (f4088); jupan -> y12 (f4088)
- **Clear of band:** Boy's face y 620-900; the jupan y 980-1180; grass in cool shade in y 1290-1440.

### Shot 44  (1.62 s, frames 4125-4221)  THE MONTAGE LOCK (MONTAGE_LOCK in the Pass): a high three-quarter from just above the stone, the crest BEHIND THE LENS (out of frame); the boy chest-up big in the foreground right by the stone with the jupan in both ball hands; the slope runs down behind him to the village at the foot where the villagers gather

- **Idea:** Roll 4 (jump cut): a cartwheel roll, arms and legs out like a star, his white clothes green-striped; at the foot the two children copy him, rolling sideways, small; the boy goes to clack, finds the jupan full, and on the last 'again' the peddler's ball hand enters from the right edge and hands him a second jupan without a word.
- **Who / view:** High three-quarter from just above the stone: the boy big at the right, chest-up, three-quarter front-left, the jupan in both ball hands at his chest, braid and red ribbon; the stone at his side; below him the green-gold slope runs down to the village; mid-ground on the slope the old man cartwheeling like a star (stains 3); at the foot of the slope: the farmer, the grandmothers clapping, two children rolling sideways small, the peddler arriving at the right edge. The boy looks at the full jupan; the peddler's hand (sleeve and pack strap from the right edge) hands him a second one.
- **Place:** pass (MONTAGE_LOCK, high). **Size / angle:** medium: the boy chest-up 480 px in the foreground right; the rolling old man 260 px mid-ground; high (slight: from above the stone).
- **Bands:** top: The slope running down to the village and the gathering crowd (y 210-700). | middle: The boy's face x 720, y 760 (260 px); the roll mid-ground x 380, y 560. | bottom: The jupan in his hands y 980-1180; the stone; the band holds the stone's shadow and grass in cool shade.
- **Faces:** boy: delighted, counting; villagers: warming
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the morning sun BEHIND the crest (behind the lens's shoulder: gold rim on the boy's hair and ribbon), long cool shadows down the slope
- **Colour:** BRIGHT GOLD MORNING on the pass: sun behind the crest, long cool shadows down the slope (the cool field under FALL), the grass lit gold-green; warming to amber at the end (46). (bake mood `om_pass_high`)
- **Big poses (own drawings):** boy chest-up at the stone with the jupan, high three-quarter front-left (clack drawing)
- **Drawings:** 
- **Actors at the cut:** boy = mont_jupan_34FL; old = roll_far; jupan = boy_hands
- **Swap drawings on beats:** boy -> mont_full_look (f4141); boy -> mont_second_jupan (f4173); jupan -> y12_second3 (f4173)
- **Clear of band:** Boy's face y 620-900; the jupan y 980-1180; grass in cool shade in y 1290-1440.

### Shot 45  (1.43 s, frames 4222-4307)  THE TOP-DOWN LOCK ON THE GRASS (4's lens, 21-23's composition): he lies flat on his back in the same pose as the countdown, but laughing, sweeping arms and legs through the grass like a snow angel

- **Idea:** The rhyme: the same top-down body as the landing and the countdown, but now he laughs with his mouth wide and sweeps his arms and legs through the grass like a snow angel, grass in his beard.
- **Who / view:** Straight down at the foot of the slope, 4's exact lens and placement: the old man flat on his back, head at (540, 430), laughing with his mouth wide and his eyes in crescents, pink cheeks, grass in his beard and on his headband, his white clothes green-striped; arms and legs sweeping through the long grass (2-drawing cycle), leaving fan shapes in it. No jupan on his chest now: his hands are free.
- **Place:** pass (FOOT_TOPDOWN, morning_gold). **Size / angle:** full: the whole lying body 860 px tall, head 240 px; top-down (TOPDOWN_LOCK).
- **Bands:** top: His laughing face (y 300-560). | middle: His chest and sweeping arms. | bottom: His legs to y 1280; the grass fans; the band holds grass in cool shade.
- **Faces:** old man: belly laugh, eyes crescents.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the morning sun from the top of frame (BEHIND his head on the slope), warm rim on his body's upper edge; cool cloud-shadow band across the grass at the bottom
- **Colour:** BRIGHT GOLD MORNING on the pass: sun behind the crest, long cool shadows down the slope (the cool field under FALL), the grass lit gold-green; warming to amber at the end (46). (bake mood `om_pass_morning`)
- **Big poses (own drawings):** old man top-down grass angel cycle, laughing (stains 3)
- **Drawings:** NEW light state morning_gold on FOOT_TOPDOWN; NEW old man top-down grass angel (2-drawing cycle) + louder laugh
- **Actors at the cut:** old = angel_cycle_2
- **Swap drawings on beats:** old -> angel_laugh_louder (f4247)
- **Clear of band:** Face y 310-560; arms y 480-900; legs end y 1280; grass in cool shade in y 1290-1440.

### Shot 46  (1.77 s, frames 4308-4413)  FOOT_CROWD: from a little up the slope, looking down at the foot: the whole village lined up cheering in rows, the boy at the front holding up TWO jupans, the old man rolling in to the bottom; the light turns sunset-gold through the pause

- **Idea:** The whole village lined up at the foot of the hill cheering, the boy at the front holding up two jupans, the old man rolling in among them; through the long pause the light turns to sunset gold, and the day ends.
- **Who / view:** From a little up the slope looking down at the foot: the boy big at the front right, chest-up, both jupans held up high (the first full, the second with three up), mouth open cheering; behind and below him the villagers in rows up the frame (rows recede toward the houses): the farmer, the grandmothers clapping, the peddler, the two children, the son and daughter-in-law and the granddaughter, all cheering kindly; the old man rolling in to the bottom of the slope at the left, laughing. On 'time' + 30 the light warms to sunset amber over 30 f.
- **Place:** pass (FOOT_CROWD, morning_high -> sunset_amber). **Size / angle:** medium: the boy chest-up 430 px front right; the crowd in rows behind; high (slight: from up the slope).
- **Bands:** top: The rows of villagers and the thatched roofs (y 210-700). | middle: The boy's face x 720, y 760 (250 px); the two jupans x 620-840, y 520. | bottom: The boy's vest; the slope's foot; the band holds grass in the long evening shadow.
- **Faces:** boy: cheering; villagers: delighted (kind); old man: laughing.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun BEHIND the village roofs, lowering (gold, then amber rims on every head); warm fill
- **Colour:** BRIGHT GOLD MORNING on the pass: sun behind the crest, long cool shadows down the slope (the cool field under FALL), the grass lit gold-green; warming to amber at the end (46). (bake mood `om_pass_sunset`)
- **Big poses (own drawings):** boy holding up two jupans, cheering, three-quarter front-left; villagers in rows cheering (farmer, grandmothers, peddler, children, family)
- **Drawings:** NEW camera FOOT_CROWD in the Pass (morning_high -> sunset_amber); NEW boy cheering with two jupans; NEW villager rows cheering (8 figures, two rows); NEW old man rolling in, far
- **Actors at the cut:** boy = cheer_two_jupans_34FL; villagers = rows_cheering; old = roll_in_far
- **Clear of band:** Faces y 300-900; the jupans y 440-640; grass in long shadow in y 1290-1440.

### Shot 47  (2.75 s, frames 4414-4578)  CLOSE ON THE JUPAN ON HIS KNEE, every bead up, PULLING BACK to the porch at dusk years later: the old man, whiter, smiling, and the grown boy beside him on the maru

- **Idea:** Years later on the porch at dusk: the jupan on his knee with every bead up; the camera pulls back to the old man, whiter and smiling, and the boy, now a young man, sitting beside him. On 'happy' the young man turns to him and smiles.
- **Who / view:** At the start: the jupan on his knee, every year and month bead up, his old ball hand resting on it, his smiling face at the top of frame (so a face is always in). Pulling back: the old man on the wooden maru, chest-up, three-quarter front-right, whiter beard and longer brows (age later), clean white jeogori and a grey vest, pink cheeks, a calm small smile; behind him at the left the grown boy (about 25, topknot and headband now, the same round eyes, a small red cord on his wrist as the ribbon's echo), seated; the thatched eaves and a string of dried persimmons above; the pass far behind in warm dusk.
- **Place:** pass (PORCH_DUSK, dusk_years). **Size / angle:** medium: the old man chest-up seated 480 px at the end of the pull; the jupan 420 px at the start; eye level (theirs, seated on the maru).
- **Bands:** top: The eaves, the dried persimmons and the dusk sky (y 210-520). | middle: The old man's face x 600, y 640 (290 px); the grown boy's face x 300, y 560. | bottom: The jupan on his knee y 980-1200 at the end; the maru boards; the band holds the porch's shadowed boards.
- **Faces:** old man: calm smile (sincere); grown boy: warm smile.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the setting sun BEHIND the pass far away (amber), warm rim on both heads and the persimmons; warm porch fill
- **Colour:** SOFT AMBER DUSK on the porch, years later; the pass through four seasons in one frame (48); warm dusk at the stone (49). (bake mood `om_porch_dusk`)
- **Big poses (own drawings):** old man (later) sitting on the maru, three-quarter front-right; grown boy sitting, three-quarter front-left + turn
- **Drawings:** NEW camera PORCH_DUSK in the Pass (maru, eaves, dried persimmons; dusk_years); NEW old man later: whiter beard, clean jeogori + grey vest, seated; NEW grown boy (topknot, headband) seated + turn; NEW jupan full (12 + 12) on the knee
- **Actors at the cut:** old = porch_sit_later_34FR; boy = grown_sit_34FL; jupan = knee_full
- **Swap drawings on beats:** boy -> grown_turn_smile (f4480)
- **Clear of band:** Faces y 450-820; the jupan y 980-1200; the porch's shadowed boards in y 1290-1440.

### Shot 48  (1.60 s, frames 4579-4674)  SEASONS_LOCK: the old man (later) chest-up in the near foreground at the stream, the pass behind him; the slope goes summer, autumn, winter, spring while he stays

- **Idea:** The hill never changed: the old man stands at the foot looking up at it while the seasons turn on the slope behind him (autumn on 'never', winter on 'changed', spring after), the same stone in the same place.
- **Who / view:** At the stream by the washing stones, lens at chest height: the old man (later) chest-up at the left, three-quarter rear-right, looking up at the pass, his cheek, long brow tips, goatee and ear clear, his stick in hand; behind him the long slope with the path and, small, the stone; the slope's colour turns from summer green to autumn red-gold ('never'), to snow ('changed'), to spring green; the pines stay.
- **Place:** pass (SEASONS_LOCK, summer -> autumn -> winter -> spring). **Size / angle:** medium: the old man chest-up 470 px; low (slight: lens at his chest).
- **Bands:** top: The slope and the path up to the crest, its season changing (y 210-760). | middle: His face x 380, y 700 (260 px). | bottom: His shoulders and the stream; the band holds the stream's cool water.
- **Faces:** old man: calm, fond (sincere).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the low sun BEHIND the crest in every season (warm rim on his headband and brows), cool fill from the stream
- **Colour:** SOFT AMBER DUSK on the porch, years later; the pass through four seasons in one frame (48); warm dusk at the stone (49). (bake mood `om_pass_seasons`)
- **Overlays:** source_tag 'Gross, 1998'
- **Big poses (own drawings):** old man (later) standing, looking up at the hill, rear three-quarter with cheek and ear
- **Drawings:** NEW camera SEASONS_LOCK in the Pass with light states summer, autumn, winter, spring; NEW old man (later) standing looking up, rear three-quarter with cheek
- **Actors at the cut:** old = stand_look_hill_34RR_later
- **Clear of band:** Face y 560-840; hands y 900-1100; the stream's cool water in y 1290-1440.

### Shot 49  (2.62 s, frames 4675-4831)  HIGH THREE-QUARTER AT THE STONE: the old man stands by the stone on the path, looking down the slope; on 'read' a small calm smile

- **Idea:** He stands by the stone, a hand on his stick, and looks down the slope he rolled down; on 'read' a small calm smile. The same stone, read differently.
- **Who / view:** Level with him on the path: the old man (later) chest-up at the right, three-quarter front-left, both ball hands on his stick, the stone at his feet at the left edge, lit; below him the slope runs down to the village in warm dusk haze. On 'read' his face eases into a small calm smile.
- **Place:** pass (STONE_STAND, dusk_years). **Size / angle:** medium: the old man chest-up 490 px; eye level (his, standing at the stone).
- **Bands:** top: The slope and the village in dusk haze (y 210-560). | middle: His face x 640, y 640 (280 px). | bottom: His hands on the stick y 900-1100; the stone; the band holds the path in long shadow.
- **Faces:** old man: calm, then a small smile (sincere).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the dusk sun BEHIND him at the crest (amber rim), warm fill
- **Colour:** SOFT AMBER DUSK on the porch, years later; the pass through four seasons in one frame (48); warm dusk at the stone (49). (bake mood `om_pass_dusk`)
- **Overlays:** source_tag 'Gross, 1998'
- **Big poses (own drawings):** old man (later) standing by the stone with the stick, high three-quarter front-left + smile
- **Drawings:** NEW camera STONE_STAND in the Pass; NEW old man (later) standing at the stone with stick + smile
- **Actors at the cut:** old = stone_stand_later_34FL; stone = at_feet
- **Swap drawings on beats:** old -> stone_smile_later (f4726)
- **Clear of band:** Face y 500-790; hands y 900-1100; the path in long shadow in y 1290-1440.

### Shot 50  (2.47 s, frames 4832-4979)  DOOR_HALF in the Room: the same room seen from the screen's corner, the mat across the lower frame, the hanji door at the upper right: his PAST SELF lies under the quilt in the cool dark, the door shut; on 'crush' the last light goes out of the paper

- **Idea:** The same news, read one way: his past self in the dark room, flat under the quilt, frail; on 'crush' the light in the paper door fades to cool dark.
- **Who / view:** From the screen's corner, slightly high: the mat across the lower frame, the old man as he was (frail, drained cheeks, bed clothes) lying under the persimmon quilt, three-quarter front-left, eyes open on the ceiling, the jupan on his chest reading the countdown; the hanji door at the upper right shut, faintly lit; on 'crush' its light fades to a cool dark blue.
- **Place:** room (DOOR_HALF, dark_cool). **Size / angle:** medium: his head and quilt 460 px; high (slight: from the screen's corner).
- **Bands:** top: The shut paper door, its light fading (y 210-620). | middle: His face x 420, y 800 (250 px). | bottom: The quilt; the band holds the quilt and floor in DARK COOL shadow.
- **Faces:** old man (past): empty (sincere).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the faint day BEHIND the shut paper door, fading; a cool blue fill; mean brightness >= 30
- **Colour:** SPLIT: the room DARK-COOL (CRUSH) then the same room with the door open onto bright day, the floor still in cool shadow (FREE); modern: cool dawn blue at the shelter and the bed, pink-teal dawn on the park slope, flat grey noon on the step, warm evening at the stall. (bake mood `om_room_dark`)
- **Overlays:** source_tag 'Crum et al., 2013'
- **Big poses (own drawings):** old man (past, frail) lying under the quilt, three-quarter front-left, slightly high
- **Drawings:** NEW camera DOOR_HALF in the Room with light states dark_cool and door_bright; NEW old man (past, frail) lying, three-quarter front-left from the screen corner
- **Actors at the cut:** old = past_lie_frail_34FL; door = shut
- **Clear of band:** Face y 680-920; the quilt and floor in DARK COOL shadow in y 1290-1440 (red CRUSH, f4895-4915).

### Shot 51  (1.38 s, frames 4980-5062)  DOOR_HALF in the Room: the same room seen from the screen's corner, the mat across the lower frame, the hanji door at the upper right: the door slides fully open onto the bright sunlit hill; he stands in the doorway, strong, looking out at it; the floor in cool shadow

- **Idea:** The same room, read the other way: the door slides open onto the sunlit hill and he stands up in the doorway, strong, pink-cheeked, looking out at it.
- **Who / view:** The same corner lens: the mat empty, the quilt thrown back; the hanji door slides fully open on 'another' and the green, sunlit pass fills the doorway; the old man (bed clothes, strong, pink cheeks) stands in it chest-up, three-quarter rear-right, looking out at the hill, his cheek, brow tips, goatee and ear catching the light. The floor inside stays in cool shadow.
- **Place:** room (DOOR_HALF, door_bright). **Size / angle:** medium: the old man chest-up 480 px in the doorway; high (slight: from the screen's corner).
- **Bands:** top: The open door and the bright hill (y 210-820). | middle: His face x 700, y 560 (270 px). | bottom: The empty mat and the floor in shadow; the band holds the floor in COOL DARK shadow.
- **Faces:** old man: calm, open (sincere).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the bright day BEHIND him through the open door (warm rim on his whole silhouette), a cool fill inside so his cheek reads
- **Colour:** SPLIT: the room DARK-COOL (CRUSH) then the same room with the door open onto bright day, the floor still in cool shadow (FREE); modern: cool dawn blue at the shelter and the bed, pink-teal dawn on the park slope, flat grey noon on the step, warm evening at the stall. (bake mood `om_room_open`)
- **Overlays:** source_tag 'Crum et al., 2013'
- **Big poses (own drawings):** old man standing in the doorway, rear three-quarter with cheek and ear
- **Drawings:** NEW old man standing in the doorway looking out (bed clothes, strong); NEW the pass seen through the open door (bright)
- **Actors at the cut:** old = doorway_stand_34RR; door = half
- **Swap drawings on beats:** door -> open_full (f5008)
- **Clear of band:** Face y 420-700; hands y 760-1000; the floor in COOL DARK shadow in y 1290-1440 (red FREE, f4986-5063).

### Shot 52  (1.50 s, frames 5063-5152)  BUS SHELTER AT DAWN, two people in depth: the man in the grey cardigan near, the woman in the teal rain jacket far; each holds the SAME blank folded letter, each wears the SAME plain wristband

- **Idea:** One diagnosis, two people: the same blank folded letter and the same hospital wristband in two hands at a dawn bus shelter. On 'makes' the man lowers his letter and his shoulders drop; the woman folds hers into her pocket.
- **Who / view:** Under a glass bus shelter at cool dawn, no signs: the man near at the left, chest-up, three-quarter front-right, grey cardigan, holding a blank folded letter in one ball hand, a plain white wristband on that wrist; the woman far at the right on the bench end, chest-up, three-quarter front-left, teal rain jacket, the same blank letter, the same wristband. On 'makes' he lowers the letter and his shoulders drop; she folds hers and slips it into her pocket.
- **Place:** shelter (C, cool dawn). **Size / angle:** medium: the man chest-up 500 px near left; the woman chest-up 320 px far right; eye level (slight low: lens at the man's chest).
- **Bands:** top: The shelter roof edge and the dawn sky (y 210-460). | middle: The man's face x 360, y 640 (280 px); the woman's face x 760, y 600 (180 px). | bottom: The letters and wristbands y 880-1100; the bench; the band holds the pavement in cool shade.
- **Faces:** man: stunned, then sinking; woman: stunned, then set.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the dawn sky BEHIND them (pale pink-teal rim), a cool street fill
- **Colour:** SPLIT: the room DARK-COOL (CRUSH) then the same room with the door open onto bright day, the floor still in cool shadow (FREE); modern: cool dawn blue at the shelter and the bed, pink-teal dawn on the park slope, flat grey noon on the step, warm evening at the stall. (bake mood `om_modern_dawn`)
- **Big poses (own drawings):** diagnosis man chest-up with the letter + lowered; diagnosis woman chest-up with the letter + pocketing
- **Drawings:** NEW shelter set (cast_C, no signs); NEW diagnosis man (grey cardigan, wristband) + letter-down variant; NEW diagnosis woman (teal rain jacket, wristband) + pocket variant; NEW blank folded letter, plain wristband
- **Actors at the cut:** diag_man = hold_letter_34FR; diag_woman = hold_letter_34FL
- **Swap drawings on beats:** diag_man -> letter_down (f5121); diag_woman -> letter_pocket (f5121)
- **Clear of band:** Faces y 480-760; letters y 880-1100; the pavement in cool shade in y 1290-1440.

### Shot 53  (1.30 s, frames 5153-5230)  THE TOP-DOWN LOCK IN A MODERN BED (TOPDOWN_LOCK, 21-23's composition): the man under a grey duvet, the letter on his chest where the jupan lay, the wristband on his folded hands

- **Idea:** One gives up: the same top-down composition as the old man's countdown: the man lies under a duvet in grey morning light, the folded letter on his chest, hands on it; on 'and' he turns his face to the wall.
- **Who / view:** Straight down, 21-23's placement: the man's head on a pillow at (540, 430), grey cardigan collar, the duvet to his chest, the blank letter on his chest at (540, 800) under his two ball hands, the wristband showing; a bedside table at the right with a glass of water; grey light from a window at the right. On 'and' he turns his face to the wall (cheek, ear).
- **Place:** mbed (C, built to TOPDOWN_LOCK, grey morning). **Size / angle:** full: the lying body 860 px, head 240 px; top-down (TOPDOWN_LOCK).
- **Bands:** top: His face on the pillow (y 300-560). | middle: The letter under his hands (540, 800). | bottom: The duvet to y 1280; the floor; the band holds the duvet's foot in cool shadow.
- **Faces:** man: flat, then turned away (sincere).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; grey morning from the window BEHIND the bed at the right (cool rim on the duvet's ridge), soft fill
- **Colour:** SPLIT: the room DARK-COOL (CRUSH) then the same room with the door open onto bright day, the floor still in cool shadow (FREE); modern: cool dawn blue at the shelter and the bed, pink-teal dawn on the park slope, flat grey noon on the step, warm evening at the stall. (bake mood `om_modern_dawn`)
- **Big poses (own drawings):** diagnosis man top-down in bed with the letter + turned away
- **Drawings:** NEW modern bedroom top-down to TOPDOWN_LOCK (cast_C); NEW diagnosis man top-down in bed + turned-away variant
- **Actors at the cut:** diag_man = topdown_bed_letter
- **Swap drawings on beats:** diag_man -> topdown_turn_away (f5203)
- **Clear of band:** Face y 310-560; hands y 720-900; the duvet's foot in cool shadow in y 1290-1440.

### Shot 54  (2.15 s, frames 5231-5359)  LOW ON A PARK PATH AT DAWN: the woman in the teal rain jacket walks up a grassy slope toward the lens, the wristband on her wrist, the letter folded in her pocket; on 'morning' the sun's edge clears the slope behind her

- **Idea:** Another starts walking every morning: the woman walks up a grassy park slope at dawn, the wristband still on, the letter in her pocket. Not cured, only walking. On 'morning' the sun's edge rises behind her.
- **Who / view:** Low on a park path climbing a grassy slope: the woman chest-up, three-quarter front-left, teal rain jacket, trainers out of frame, the plain wristband at her wrist, the folded letter's corner showing from her pocket, her breath a faint puff, a steady face; behind her the slope's crest, a lamp post and a pink-teal dawn sky; on 'morning' the sun's edge clears the crest behind her.
- **Place:** park (C, dawn). **Size / angle:** medium: the woman chest-up 500 px; low (the path).
- **Bands:** top: The dawn sky and the slope's crest (y 210-560). | middle: Her face x 520, y 640 (280 px). | bottom: Her jacket and the wristband y 900-1120; the path; the band holds the path in cool dawn shade.
- **Faces:** woman: steady (sincere).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the dawn sun BEHIND her over the crest (pink-gold rim), cool fill
- **Colour:** SPLIT: the room DARK-COOL (CRUSH) then the same room with the door open onto bright day, the floor still in cool shadow (FREE); modern: cool dawn blue at the shelter and the bed, pink-teal dawn on the park slope, flat grey noon on the step, warm evening at the stall. (bake mood `om_park_dawn`)
- **Big poses (own drawings):** diagnosis woman walking up a slope, low three-quarter front-left
- **Drawings:** NEW park slope at dawn set (cast_C); NEW diagnosis woman walking up, low
- **Actors at the cut:** diag_woman = walk_up_34FL_low
- **Clear of band:** Face y 500-790; the wristband hand y 900-1100; the path in cool shade in y 1290-1440.

### Shot 55  (2.15 s, frames 5360-5488)  EYE LEVEL AT AN OFFICE BACK-STEP AT GREY NOON: the woman in her office blouse sits on the step with a cardboard box of desk things, staring; on 'career' she lifts the desk lamp out and looks at it

- **Idea:** A layoff: she sits on a back-step with her box of desk things, staring; on 'career' she lifts the little desk lamp out and looks at it.
- **Who / view:** At her seated eye level: the woman (about 35) chest-up, three-quarter front-right, pale blue office blouse, sitting on a concrete back-step; beside her at the right a plain cardboard box of desk things (a mug, a small plant, a desk lamp), no logos; behind her a plain grey wall and a shut door, flat grey noon light. On 'career' she lifts the desk lamp out of the box and looks at it.
- **Place:** street (C, grey noon). **Size / angle:** medium: the woman chest-up seated 500 px; the box 420 px beside her; eye level (hers, seated).
- **Bands:** top: The grey wall and the shut door (y 210-560). | middle: Her face x 440, y 640 (280 px); the box x 760, y 940. | bottom: The box and the step y 860-1260; the band holds the step's shadow (cool grey).
- **Faces:** woman: staring, numb (sincere).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; flat grey noon from the sky BEHIND the wall's top edge (soft cool rim), soft fill
- **Colour:** SPLIT: the room DARK-COOL (CRUSH) then the same room with the door open onto bright day, the floor still in cool shadow (FREE); modern: cool dawn blue at the shelter and the bed, pink-teal dawn on the park slope, flat grey noon on the step, warm evening at the stall. (bake mood `om_street_grey`)
- **Big poses (own drawings):** layoff woman sitting on the step in a blouse, three-quarter front-right + lamp lift
- **Drawings:** NEW street step set, grey noon (cast_C); NEW layoff woman in blouse seated + lamp variant; NEW cardboard box of desk things (no logos)
- **Actors at the cut:** layoff_woman = sit_step_blouse_34FR; box = desk_things
- **Swap drawings on beats:** layoff_woman -> lamp_lift (f5441)
- **Clear of band:** Face y 500-790; hands y 820-1000; the step's cool grey shadow in y 1290-1440.

### Shot 56  (1.67 s, frames 5489-5588)  THE SAME STEP AT WARM EVENING (55's lens): the same woman in a rust apron behind the same box, now the counter of a small street-food stall with a cloth awning; on 'business' she hands her first order to a customer

- **Idea:** The same woman, the same box, now a stall counter: in a rust apron under a cloth awning at warm evening she hands her first order across it to a customer, and smiles.
- **Who / view:** 55's lens at warm evening: the same grey wall now strung with a warm bulb and a cloth awning; the woman standing behind the same cardboard box, now a counter with a cloth over it and a small steaming pan beside it, rust apron over a plain top; on 'business' she hands a paper food tray across to a customer at the right edge (three-quarter rear-left, cheek and ear showing) and smiles.
- **Place:** street (C, warm evening). **Size / angle:** medium: the woman chest-up standing 500 px; the box-counter 420 px; eye level (hers, standing).
- **Bands:** top: The awning and the warm bulb (y 210-520). | middle: Her face x 440, y 620 (280 px); the box-counter x 760, y 940. | bottom: The box-counter and the step y 860-1260; the band holds the step in cool evening shadow.
- **Faces:** woman: a small proud smile (sincere); customer: pleased.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the warm evening sky BEHIND the awning (amber rim), the bulb as a warm practical
- **Colour:** SPLIT: the room DARK-COOL (CRUSH) then the same room with the door open onto bright day, the floor still in cool shadow (FREE); modern: cool dawn blue at the shelter and the bed, pink-teal dawn on the park slope, flat grey noon on the step, warm evening at the stall. (bake mood `om_street_evening`)
- **Big poses (own drawings):** layoff woman in a rust apron standing behind the box-counter + handing a tray; customer at the edge, rear three-quarter with cheek
- **Drawings:** NEW street step as a stall, warm evening (cast_C); NEW layoff woman in rust apron + hand-over variant; NEW box as a stall counter, awning, pan, paper tray; NEW customer at the edge
- **Actors at the cut:** layoff_woman = stand_apron_34FR; box = counter; customer = edge_34RL
- **Swap drawings on beats:** layoff_woman -> apron_hand_tray (f5528); customer -> take_tray (f5528)
- **Clear of band:** Faces y 480-760; hands and tray y 820-1000; the step in cool evening shadow in y 1290-1440.

### Shot 57  (1.17 s, frames 5589-5658)  DOORWAY_OTS (the reverse of 27): the old man (later) in the doorway, his cheek and shoulder big in the near right, looking down into the grey room at the empty mat

- **Idea:** Years later he stands in the doorway of the room and looks at the empty mat where he once lay counting; on 'lie' his eyes drop to it.
- **Who / view:** Over his right shoulder in the doorway: the old man (later) big in the near right, three-quarter rear-left, his cheek, long brow tip, goatee end and ear clear, the headband's knot; beyond him the grey room, the empty yo with the persimmon quilt folded back and the jupan lying on it.
- **Place:** room (DOORWAY_OTS, day_grey). **Size / angle:** medium: his head and shoulder 460 px in the near right; high (slight: his eye line down into the room).
- **Bands:** top: The room's back wall and screen (y 210-520). | middle: His cheek and eye x 800, y 620 (300 px); the mat beyond x 420, y 900. | bottom: His shoulder y 1000-1400 at the right (cheek above y 1260); the band holds his grey vest in shadow.
- **Faces:** old man: quiet, remembering (sincere).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the day BEHIND him from the yard (warm rim on his ear and brow); the room grey and cool
- **Colour:** GREY ROOM, the empty mat (57-58), then SUNRISE on the path and the stone (59-60): the warmest frame of the video is the last. (bake mood `om_room_grey`)
- **Big poses (own drawings):** old man (later) in the doorway, over-the-shoulder rear three-quarter with cheek
- **Drawings:** NEW camera DOORWAY_OTS in the Room; NEW old man (later) over-the-shoulder in the doorway + eyes-down
- **Actors at the cut:** old = doorway_ots_later; mat = empty_jupan
- **Swap drawings on beats:** old -> doorway_eyes_down (f5628)
- **Clear of band:** Face y 460-800; the vest in shadow in y 1290-1440.

### Shot 58  (1.35 s, frames 5659-5739)  THE TOP-DOWN LOCK, EMPTY (BED_TOPDOWN = TOPDOWN_LOCK): the yo and the folded-back quilt, the jupan alone on it where his chest was, grey light

- **Idea:** The countdown's frame with nobody in it: the empty mat, the jupan lying where his chest was. On 'counting' the grey light dims a step.
- **Who / view:** Straight down, 21-23's exact lens and placement: the yo, the begae at the top with its embroidered end-cap, the persimmon quilt folded back, and the jupan alone at (540, 800) reading the countdown (2 years 10 months: the reading he left); the soban empty at the right; grey light from the paper door.
- **Place:** room (BED_TOPDOWN, day_grey). **Size / angle:** full: the mat 860 px; top-down (TOPDOWN_LOCK).
- **Bands:** top: The begae and the empty pillow dent (y 300-560). | middle: The jupan alone (540, 800). | bottom: The quilt folded back, the floor; the band holds the floor paper in cool shadow.
- **Faces:** none (lead: the empty mat).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the grey day BEHIND the paper door at the right (cool), dust in the beam
- **Colour:** GREY ROOM, the empty mat (57-58), then SUNRISE on the path and the stone (59-60): the warmest frame of the video is the last. (bake mood `om_room_grey`)
- **Drawings:** NEW empty mat top-down (TOPDOWN_LOCK) with the quilt folded back
- **Actors at the cut:** mat = empty_topdown; jupan = on_quilt_y2m10
- **Clear of band:** The jupan y 720-880; the floor paper in cool shadow in y 1290-1440.

## Questions and checks

1. Jupan readability (lead decision 9): A tests the bed frame (21) and the boy frame (34) at 270x480 before anything else; if the beads do not read, set MC.JUPAN_FALLBACK = True (one rod of 12 big beads at ~45 % width) and tell B and C: the readings in state.jupan stay the same numbers.
2. Shot 58 has no face: the lead named this picture (the empty mat with the abacus on the quilt). It is 1.35 s and follows 57, where the old man looks at the mat; flagged with noface_ok.
3. The roll shots (3, 40) and the top-down shots (4, 21-23, 45, 53) show the whole lying body (lead allows it) with the face 210-240 px: check the face reads at 270 px.
4. Short shots forced by the voice: 2 (1.08 s), 20 (1.07 s), 36 (0.98 s), 42 (1.05 s), 43 (0.88 s): all over 0.8 s; 43 is the one the lead said may go (the somersault).
5. Red words: every red span is over a named cool or dark field in 'clear' (10, 34, 39, 50, 51); the Artists confirm on the rendered frame.
