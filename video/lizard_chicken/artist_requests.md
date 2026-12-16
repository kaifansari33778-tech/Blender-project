# lizard_chicken: drawings for the Artists

From the Director, 2026-12-13. Shot list: `video/lizard_chicken/shotlist.md` (`shotlist_full.json`). Look: the depthlight look of crab_pulls, fish_market, dog_farmer, old_mountain and friends (the pipeline helpers are copied into `build/lizard_cast.py`): animals drawn as animals with expressive eyes, brows and lids; white ball-head people with round ball hands for the lesson; painted planes with soft form shading, a warm ink line, the source BEHIND the subject (glow, haze, rim) with a warm front fill, one fixed grade baked per shot. Motion: `motion_notes.md` and the Memer's acting notes (`meme_plan.md` section 6).

**House rules for every shot.** Characters REDRAWN for each shot's camera ('Who / view'), never one rig tilted or warped. **Animals are animals**: the lizard on four sprawled legs, carrying hens only in his jaws; hens on two feet with folded wings, carrying nothing; no hands, arms or upright poses (the generator fails a lizard or hen shot that mentions them). **Big heroes**: the lizard's head and chest 35-60 % of the frame width (the shot's `hero` field; flagged exceptions in 'Questions'); hens readable at 270x480 and GOLDIE always identifiable by her black-laced golden ruff. **Every shot has a face; never a blank back of head**: every rear three-quarter shows cheek, eye and comb (hens) or the eye and mouth line (lizard). **Readable text only in captions, the four source tags and HERO scratched in the mud** (lead): no letters, digits, signs, flags, labels or logos anywhere else (the lanyard card is blank; the building has no flag). **Continuity only through lizard_cast's named switches** (`shot['state']`): the old flock size, the pile stage, the garland, the belly, the HERO letters, the new pile, wet hens; the generator fails if any goes back. **Lessons from crab, fish, dog_farmer, old_mountain and friends:** (1) LATCH SWAPS ONLY, no dissolves; run `shotutil.pop_scan` AND `shotutil.ghost_scan` on every sheet; (2) key gags land 0-3 f BEFORE the stressed vowel (beats already set so); (3) PUSH IN: no long full-length figures over empty ground; the lower 40 % is never empty floor; (4) PEAK BEATS SHOW THE ACTION ITSELF (29: the jaws visibly clamped on the hen near frame centre, her whole face in frame until the strike); (5) NEVER pass the flat gate with noise or mottle paint: scales, feathers and cloth stay clean; break flat areas with DRAWN detail (river ripples, reeds, water hyacinth, bamboo, stars, moon haze, rain, plaster); (6) NIGHT: moonlight rims and a blue night palette, never flat black, mean >= 30; (7) blacks measured on the camera area: luma p0.5 <= 13, darkest 2 % < 20 per channel, neutral (`shotutil.blacks`, `neutral_darks`, `lift_rows`); (8) the caption band y 1290-1440 checked THROUGH THE SHOT CAMERA at its largest scale, push-ins included (`shotutil.band_hits`); safe box x 60-960, y 210-1600; (9) red caption words over a cool or dark field for their whole span (`shotutil.red_field`): HERO 556-642 (6), MISSING 1142-1198 (12), BETRAYAL / BLINDNESS 3422-3542 (36), PROTECTING 4356-4441 (46), ROCK 5081-5167 (54); (10) COUNT LIMBS on every pose (four legs, two wings, two hen feet; people two arms, two ball hands); (11) small gags (the tongue, the lip feather, the daisy chain, the feathers, the frog) BIG, BRIGHT, THICK-STROKED and tested at 270x480 before rendering; (12) big state changes (the kill, the crawl, the gate, a face going out) are NEW DRAWINGS, cut or latched on the word. **Grade:** one fixed grade per shot (`lizard_cast.grade_params` -> `grade_clamp` -> `finish`), black point <= .05, gamma .45-2.6; `keep_mix` inside the lizard's dark body so the warm grade never turns him brown; `grade.SHOT_LIZARD` is None for every shot. **Bake cache:** keyed on `lizard_cast.cast_hash()` + `shotutil.consts_key(globals())`. **Gore (29):** flat cartoon-red blood on the rock and feathers at the strike (user rule: the kill the narrator names is shown happening).

Split by world so each artist owns whole places and models: A = shots 1, 2, 3, 8, 10, 12, 13, 19, 20, 21, 28, 29, 30, 53, 54, 55 (50 NEW items); B = shots 4, 5, 6, 7, 9, 11, 14, 15, 16, 17, 18, 22, 23, 24, 25, 26, 27, 31, 32 (60 NEW items); C = shots 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52 (63 NEW items).

## Shared models (one owner; the others import read-only and ask the owner for changes)

| Model | Owner | File | Used by |
|---|---|---|---|
| THE LIZARD in every pose and state (faces PUBLIC / PRIVATE; poses incl. THE RESCUE POSE, rock_sit, crawl, scan, strike; garland, belly, tongue, wet) | A | lizard_cast.py | A, B, C |
| THE HENS: Goldie (wet/dry, golden ruff), Pearl, Dot, Rusty, the black and speckled hens, the speckled grey new hen, the old and new flocks (crowd sizes), the frog | A | lizard_cast.py | A, B, C |
| THE ROCK (front: HERO letters + daisies; back: the hollow and THE FEATHER PILE 0-13), THE NEW ROCK (new_pile 0-3), the daisy chain, the feather burst + blood spatter, falling feathers | A | lizard_cast.py | A, B, C |
| THE PEOPLE: YOU, THE PROTECTOR, small step people, LIZARD_SHADOW (wall, curtain, frosted glass, ground, building) | A | lizard_cast.py | C (35-43) |
| THE RIVER WORLD as ONE 3D layout: site 'old' (river, THE ROCK, the roost log, the bamboo-and-thatch chicken house on stilts, the forest edge), the forest, site 'new' (the new bend, THE NEW ROCK, the new hen house with its gate); RIVER_CAMS x RIVER_TOD | A | lizard_cast.RiverWorld | A, B, C |
| THE STREET, THE HOME WINDOW, THE OFFICE DOOR, THE COLUMNED BUILDING | C | cast_C.py | C |
| PAL (one palette for every shared place) | Director (A may refine values once, then frozen) | lizard_cast.PAL | everyone |

## Batch A: Artist A - the hook and the rescue pose (1-3, FIRST FRAME; 19-21 the three copies), R_CAM (8, 12, 13), the tongue and the silence on ROCK_CLOSE (10, 28), the kill and the pile (29 MAIN TURN, 30) and the payoff (53, 54, 55 LAST FRAME); OWNS build/lizard_cast.py: the lizard, the hens and flocks, the frog, THE ROCK and THE NEW ROCK with the piles, the daisy chain, the burst, the people and LIZARD_SHADOW, and the RiverWorld layout with every named camera (B and C import it read-only)

**Sets:** Builds lizard_cast.RiverWorld: ONE 3D layout with site 'old' (cameras WATERLINE, RESCUE_LOW, EYE_CLOSE, SETDOWN, SURF_LOW, HERO_MUD, LOG_SIDE, R_CAM, LOG_OTS, ROCK_CLOSE, LOG_HIGH, LOG_END, FROG_EDGE, DOT_TURN, FLOCK_HIGH, SPLASH_OTS, LAST_LOG, GOLDIE_LOW, GOLDIE_OTS, GOLDIE_CLOSE, KILL_LOW, PILE_CLOSE), the forest (FERN_LOW, ROOTS_HIGH) and site 'new' (NEW_ARRIVE, SCAN, STILL_LOW, ROOST_FOOT, MOON_GUARD, NR_CAM, GATE, REFLECT, REEDS_RUN, CHIN_TUCK, NR_CAM_WIDE, NR_CAM_PUSH, LENS_TURN) with the light states in RIVER_TOD. Order: cast sheet and the 270x480 tests first (the rescue pose, the pile at stages 1, 7, 13, Goldie's ruff, the tongue), then site 'old' (B needs it first), then the forest and site 'new' (C needs them by its second week).

**Cast and props to build:** the whole shared cast first (cast sheet: the lizard PUBLIC and PRIVATE in three-quarter, profile and front; THE RESCUE POSE; the rock-sit; Goldie wet and dry; Pearl, Dot, Rusty, the black, speckled and speckled-grey hens; the crowds at 200 / 150 / 120 / 80 / 25 / 12 / 4; the frog; THE ROCK front and back with the pile stages; THE NEW ROCK; the daisy chain in five states; YOU, THE PROTECTOR, LIZARD_SHADOW), the 270x480 tests, then the RiverWorld, then shots 1-3, 8, 10, 12-13, 19-21, 28-30, 47, 50, 52-55.

### Shot 1  (1.92 s, frames 0-114)  WATERLINE CLOSE: the lens ON the brown water surface, half above and half below the line; the lizard's head and neck breaking the surface big at the centre with GOLDIE held in his jaws by her back feathers, her wings flapping, beak wide; a ring of splash drawings

- **Idea:** Frame 0 is the whole story in one picture: a predator surfacing with a chicken in his jaws, and the hen's face says 'saved'. On 'pulled' he heaves up out of the water and lifts her clear; the double read (rescuer or eater?) is planted before the narrator says a word about it.
- **Who / view:** Lens on the water surface: the lizard's long head and thick neck rise out of the brown river at the centre, three-quarter front-left, water sheeting off his jaw in three drawn sheets, his amber eye with a catchlight; GOLDIE hangs from the side of his closed jaws by a pinch of back feathers, wings out and flapping (two wing drawings), feet paddling, beak open, golden ruff soaked dark at its tips; the lower third is the brown-green water seen at its surface with ripples and hyacinth leaves; the far bank with the crowd of hens is a warm haze at the top. The heave drawing: his head and neck a full 220 px higher, her body clear of the water, dripping, her wings folding, her eyes opening in relief.
- **Place:** P1 old bank (WATERLINE, golden). **Size / angle:** close: his head and neck 560 px wide; Goldie 300 px; low (the lens on the waterline).
- **Bands:** top: The far bank in warm haze: the crowd of hens as a warm speckled band (y 210-520), bamboo and the forest edge above. | middle: His head x 520, y 760 (eye y 700); Goldie's face x 700, y 900. | bottom: The river surface and the water just under it (y 1150-1920): brown-green, ripples, hyacinth; the band holds water only.
- **Faces:** lizard: calm hero, eye bright; Goldie: panic, then relief.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the low gold sun BEHIND him over the far bank (rim on his neck crest, the water sheets and Goldie's ruff), warm bounce from the water under his jaw
- **Colour:** GOLDEN AFTERNOON over the brown river (warm amber key from behind, cool brown-green water); shot 6 under the rock's cool shade for the red HERO (bake mood `lc_golden`)
- **Big poses (own drawings):** lizard surfacing with the hen in his jaws, three-quarter front-left, from the waterline; lizard heaved up, the hen clear of the water; Goldie hanging and flapping, wet; Goldie hanging, relieved, wet
- **Drawings:** NEW RiverWorld layout (lizard_cast.RiverWorld, site 'old') with camera WATERLINE, light golden; NEW lizard surfacing + heave (two drawings, wet); NEW Goldie hanging wet (flap + relief); NEW splash ring and water sheets
- **Actors at the cut:** lizard = surface_jaws_34FL; goldie = hang_flap_wet; splash = ring
- **Swap drawings on beats:** lizard -> heave_up_34FL (f37); goldie -> hang_relief_wet (f37)
- **Clear of band:** His head y 560-980; Goldie y 760-1120; the band y 1290-1440 holds river water and hyacinth only.

### Shot 2  (2.43 s, frames 115-260)  RESCUE_LOW: the low camera at the waterline on the bank; THE RESCUE POSE: the lizard high-walking out of the river toward the lens, chest-high, one front foot raised, water streaming off, chin up, Goldie dangling from his jaws; the bank behind him packed with hens

- **Idea:** THE RESCUE POSE, the film's most important drawing (used four times, pixel-identical): the slow heroic exit with the prey in his jaws. Behind him the whole bank of hundreds of hens, at first pecking and milling; on 'hundreds' every head turns to him in the same frame.
- **Who / view:** From low on the wet sand at the waterline: the lizard comes out of the brown river toward us, three-quarter front right, chest lifted high off the ground in the 'high walk', the near front foot raised mid-stride with five curved claws, water streaming off his jaw, neck and chest, chin up, his eye bright; GOLDIE hangs from the side of his jaws by her back feathers, wings folded, feet dangling, golden ruff dripping, a relieved face. Behind him on the bank, rows of hens rising up the frame (8-12 big detailed hens in front, a dense speckled bank behind), at first heads down pecking; the turn drawing: every head up and turned to him, beaks open, Pearl in front with her wings half open.
- **Place:** P1 old bank (RESCUE_LOW, golden). **Size / angle:** medium: his head and chest 600 px wide, the body behind him foreshortened into the water; low (lens 20 cm over the wet sand).
- **Bands:** top: The bank of hens in rows (y 210-640), bamboo and the chicken house roof at the very top. | middle: His head x 470, y 720 (eye y 680); Goldie's face x 650, y 860; the raised foot x 330, y 1080. | bottom: His chest and the wet sand with his foot-prints and drips to y 1240; the river edge and its ripples under; the band holds wet sand and water.
- **Faces:** lizard: chin-up hero, eyes half-proud; Goldie: relieved; crowd: pecking, then awed.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the gold sun BEHIND the bank and the crowd (rim on every hen and his back), his front in warm bounce from the sand
- **Colour:** GOLDEN AFTERNOON over the brown river (warm amber key from behind, cool brown-green water); shot 6 under the rock's cool shade for the red HERO (bake mood `lc_golden`)
- **Big poses (own drawings):** THE RESCUE POSE: the lizard high-walking out of the river toward the lens, one foot raised, hen in jaws (from RESCUE_LOW); the crowd pecking; the crowd turned, awed
- **Drawings:** NEW camera RESCUE_LOW; NEW THE RESCUE POSE drawing (lizard_cast drawing 'rescue_pose', frozen after this shot); NEW crowd of 200 pecking + awed-turned (two drawings); NEW Pearl in the front row, wings half open
- **Actors at the cut:** lizard = rescue_pose; goldie = hang_relief_wet; crowd = pecking_200
- **Swap drawings on beats:** crowd -> awed_turned (f191)
- **Clear of band:** Head y 520-900; Goldie y 720-1060; raised foot y 1000-1180; the band y 1290-1440 holds wet sand and water.

### Shot 3  (1.13 s, frames 261-328)  EYE_CLOSE: a tight profile close on the lizard's head while he walks, the hen in his jaws at the right edge, the crowd soft beyond; his eye has already slid sideways toward the crowd

- **Idea:** The second read, in close: while the crowd adores him, the hero's eye slides to them, and the corner of his mouth around the hen curls up a little more.
- **Who / view:** Profile close of the lizard's head and the top of his neck, walking right, water still dripping off the jaw; the amber eye under the heavy brow is turned sideways toward the lens and the crowd (eyes first); Goldie's dangling feet and tail feathers at the right edge in his jaws; beyond him, soft and warm, the front row of the crowd looking up. The curl drawing: the jaw line around the hen lifted at its corner by a few pixels, the eye narrowing slightly.
- **Place:** P1 old bank (EYE_CLOSE, golden). **Size / angle:** close: head 620 px wide; eye (his eye height).
- **Bands:** top: The front row of hens soft and warm (y 210-560). | middle: His eye x 420, y 720; the mouth corner x 640, y 860. | bottom: His throat and neck in warm shade to y 1240; the band holds his dark neck scales.
- **Faces:** lizard: sly; crowd: adoring.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the gold sun BEHIND him (a bright rim along the head crest and the brow), cool reflected water light from below on the jaw
- **Colour:** GOLDEN AFTERNOON over the brown river (warm amber key from behind, cool brown-green water); shot 6 under the rock's cool shade for the red HERO (bake mood `lc_golden`)
- **Big poses (own drawings):** lizard head in profile, eye slid sideways; the mouth-curl drawing
- **Drawings:** NEW camera EYE_CLOSE; NEW lizard profile head close (eye side + curl)
- **Actors at the cut:** lizard = profile_eye_side; goldie = hang_feet_edge; crowd = front_row_soft
- **Swap drawings on beats:** lizard -> profile_curl (f294)
- **Clear of band:** Eye y 640-800; mouth y 800-920; the band holds his dark neck only (luma under 90).

### Shot 8  (2.20 s, frames 736-867)  R_CAM, the rock's back (river side), LOW and LOCKED in its visits: the lens just above the river's edge behind THE ROCK; the rock big in the lower middle (y 700-1230), the hollow at its foot on OUR side with the feather pile front-left above y 1230; the lizard on top in three-quarter back view with his head turned to PROFILE toward the flock (his eye and mouth line always read); behind him, the roost log with the flock in a row facing the rock and the lens; the chicken house on stilts and the forest edge at the top; first night: the hollow EMPTY and clean

- **Idea:** R_CAM established: the lizard settles on the rock beside them, PUBLIC pose, the flock on the log facing him with adoring eyes; on our side, at the rock's foot, the hollow is empty and clean.
- **Who / view:** R_CAM, the rock's back (river side), LOW and LOCKED in its visits: the lens just above the river's edge behind THE ROCK; the rock big in the lower middle (y 700-1230), the hollow at its foot on OUR side with the feather pile front-left above y 1230; the lizard on top in three-quarter back view with his head turned to PROFILE toward the flock (his eye and mouth line always read); behind him, the roost log with the flock in a row facing the rock and the lens; the chicken house on stilts and the forest edge at the top. First night: on 'rock' his settle drawing: belly down flat on the warm stone, chin up, PUBLIC face in profile, the fresh daisy chain round his neck; the hollow on our side is bare sand and one pale pebble.
- **Place:** P1 old bank (R_CAM, night). **Size / angle:** medium: the lizard's head and chest 500 px on the rock; the log row behind; low (lens just above the river's edge).
- **Bands:** top: The roost log with the row of hens facing us, the chicken house on stilts and the moon behind (y 210-640). | middle: His head in profile x 560, y 700; the rock y 740-1230. | bottom: The empty hollow at the rock's foot (front-left, above y 1230); the river edge and reeds below; the band holds dark wet stones.
- **Faces:** lizard: kind (PUBLIC); hens: adoring, sleepy.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the full moon BEHIND the roost log (silver rim on the lizard's spine and the rock's top edge), blue fill from the sky
- **Colour:** BLUE MOONLIGHT (moon behind the rock: silver rims, deep blue-violet shade, never flat black; night mean >= 30) (bake mood `lc_night`)
- **Big poses (own drawings):** lizard climbing onto the rock, three-quarter back; lizard settled on the rock, PUBLIC, head in profile (rock_sit_public); the log row facing the lens
- **Drawings:** NEW camera R_CAM (the rock's BACK) + light state night; NEW THE ROCK back with the hollow (pile 0); NEW lizard rock climb + rock_sit_public (2); NEW log row facing the lens (night)
- **Actors at the cut:** lizard = rock_climb_top; flock = log_row_facing; rock = back_pile0
- **Swap drawings on beats:** lizard -> rock_sit_public (f778)
- **Clear of band:** Head y 600-800; rock y 740-1230; the hollow y 1080-1230; the band y 1290-1440 holds dark wet stones and the river edge.

### Shot 10  (1.88 s, frames 920-1032)  ROCK_CLOSE: a close three-quarter of the lizard's head and chest on the rock in moonlight, garland on; Dot's sleepy head in the lower left corner

- **Idea:** 'they said': as they praise him, his PRIVATE face slides on and the long forked tongue tastes the air toward the log; Dot opens one eye, and in one frame he is the kind hero again.
- **Who / view:** Close on the lizard on the rock top, three-quarter front-left, the fresh garland round his neck, PUBLIC face at the cut; the PRIVATE drawing: head dropped level, lids to slits, the long pink-violet forked tongue sliding out toward the log (out to 40 %+ of the frame width, thick ink edge, rim lit); DOT's head in the lower left corner (crooked comb, eyes shut), her one-eye-open drawing; his snap-back drawing: PUBLIC again, tongue gone.
- **Place:** P1 old bank (ROCK_CLOSE, night). **Size / angle:** close: head and chest 590 px; slightly low.
- **Bands:** top: The moon-lit sky and bamboo (y 210-460). | middle: His eye x 520, y 640; the tongue across x 300-760 at y 760. | bottom: His chest and the garland, the rock top, Dot's head (x 200, y 1080); the band holds dark rock.
- **Faces:** lizard: PUBLIC -> PRIVATE -> PUBLIC; Dot: asleep -> one eye open.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon BEHIND him (a silver rim on the brow and throat), cool blue fill, the tongue's own pink rim
- **Colour:** BLUE MOONLIGHT (moon behind the rock: silver rims, deep blue-violet shade, never flat black; night mean >= 30) (bake mood `lc_night`)
- **Big poses (own drawings):** lizard close, PUBLIC; lizard close, PRIVATE, tongue out (3); Dot one eye open
- **Drawings:** NEW camera ROCK_CLOSE; NEW lizard close PUBLIC + PRIVATE + tongue (3) + snap; NEW Dot corner asleep + one eye (2)
- **Actors at the cut:** lizard = rock_close_public; dot = corner_asleep
- **Swap drawings on beats:** lizard -> private_tongue_out (f962); dot -> one_eye_open (f1000); lizard -> public_snap (f1000)
- **Clear of band:** Head y 520-820; tongue y 720-820; Dot y 1000-1200; the band holds dark rock and his shaded chest.

### Shot 12  (1.62 s, frames 1142-1238)  R_CAM, the rock's back (river side), LOW and LOCKED in its visits: the lens just above the river's edge behind THE ROCK; the rock big in the lower middle (y 700-1230), the hollow at its foot on OUR side with the feather pile front-left above y 1230; the lizard on top in three-quarter back view with his head turned to PROFILE toward the flock (his eye and mouth line always read); behind him, the roost log with the flock in a row facing the rock and the lens; the chicken house on stilts and the forest edge at the top; dawn: ONE white feather in the hollow on our side

- **Idea:** R_CAM at dawn: the lizard basks with his eyes shut, his belly a little rounder; in the hollow on our side, ONE white feather. It rocks once in the breeze and settles. Nobody on the log looks at it.
- **Who / view:** R_CAM, the rock's back (river side), LOW and LOCKED in its visits: the lens just above the river's edge behind THE ROCK; the rock big in the lower middle (y 700-1230), the hollow at its foot on OUR side with the feather pile front-left above y 1230; the lizard on top in three-quarter back view with his head turned to PROFILE toward the flock (his eye and mouth line always read); behind him, the roost log with the flock in a row facing the rock and the lens; the chicken house on stilts and the forest edge at the top. Dawn: the lizard flat on the rock, eyes shut, belly slightly rounder (belly 1), the garland fresh; on the log behind, the row of hens with ONE gap, all looking at him; in the hollow on our side ONE WHITE FEATHER (Pearl's), 90 px long, thick ink edge, bright cold rim, lying on the bare sand.
- **Place:** P1 old bank (R_CAM, dawn). **Size / angle:** medium: as 8; low (R_CAM).
- **Bands:** top: The log row with its gap, the chicken house, the pale sky (y 210-640). | middle: His head x 560, y 700; the rock y 740-1230. | bottom: THE WHITE FEATHER in the hollow (x 330, y 1150); the river edge in cool blue shade below; the band y 1290-1440 holds COOL blue-grey wet stones and water.
- **Faces:** lizard: content, eyes shut; hens: looking at him, not at us.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the pale dawn BEHIND the log (cold rims), no sun yet, blue bounce from the river
- **Colour:** GREY-BLUE DAWN (11, 12, 15: pale cold sky, no warmth) and COLD NIGHT (13, 14) (bake mood `lc_dawn`)
- **Big poses (own drawings):** lizard basking eyes shut on the rock, belly 1
- **Drawings:** NEW lizard rock_bask_eyes_shut (belly 1); NEW pile stage 1 (one white feather); NEW R_CAM light state dawn
- **Actors at the cut:** lizard = rock_bask_eyes_shut; flock = log_row_facing_gap; rock = back_pile1
- **Clear of band:** Feather y 1110-1200; rock y 740-1230; the band y 1290-1440 holds COOL DARK blue-grey stones and river water behind the red MISSING (luma under 90, r - b <= 10).

### Shot 13  (1.48 s, frames 1239-1327)  R_CAM, the rock's back (river side), LOW and LOCKED in its visits: the lens just above the river's edge behind THE ROCK; the rock big in the lower middle (y 700-1230), the hollow at its foot on OUR side with the feather pile front-left above y 1230; the lizard on top in three-quarter back view with his head turned to PROFILE toward the flock (his eye and mouth line always read); behind him, the roost log with the flock in a row facing the rock and the lens; the chicken house on stilts and the forest edge at the top; night, the moon low BEHIND the rock: the lizard a rim-lit silhouette

- **Idea:** 'Every night': the same lens, the moon behind the rock; the lizard, rim-lit, lowers his head off the far side of the rock toward the sleeping log, slow and level.
- **Who / view:** R_CAM, the rock's back (river side), LOW and LOCKED in its visits: the lens just above the river's edge behind THE ROCK; the rock big in the lower middle (y 700-1230), the hollow at its foot on OUR side with the feather pile front-left above y 1230; the lizard on top in three-quarter back view with his head turned to PROFILE toward the flock (his eye and mouth line always read); behind him, the roost log with the flock in a row facing the rock and the lens; the chicken house on stilts and the forest edge at the top. Night, the moon low behind: the lizard a dark shape with a silver rim along his spine, his head turned in profile; the lower drawing: neck stretched down off the far side of the rock toward the log, head level (PRIVATE), the row of sleeping hens beyond with heads tucked; in the hollow on our side the white feather.
- **Place:** P1 old bank (R_CAM, night). **Size / angle:** medium: as 8; low (R_CAM).
- **Bands:** top: The sleeping row and the moon (y 210-640). | middle: His profile x 600, y 720 -> lowered x 640, y 820. | bottom: The hollow with one white feather; the band holds dark wet stones in blue night.
- **Faces:** lizard: PRIVATE, level; hens: asleep.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the low moon BEHIND the rock (a silver rim on his spine), deep blue shade, night mean >= 30
- **Colour:** GREY-BLUE DAWN (11, 12, 15: pale cold sky, no warmth) and COLD NIGHT (13, 14) (bake mood `lc_night_cold`)
- **Big poses (own drawings):** lizard on the rock, PRIVATE, head lowered off the far side
- **Drawings:** NEW lizard rock_sit_private + lower_far (2); NEW R_CAM light state night_cold (moon low behind the rock); NEW the log row asleep (heads tucked)
- **Actors at the cut:** lizard = rock_sit_private; flock = log_row_asleep; rock = back_pile1
- **Swap drawings on beats:** lizard -> rock_lower_far (f1303)
- **Clear of band:** As 8: head y 640-880, rock y 740-1230; the band holds dark wet stones (night).

### Shot 19  (1.58 s, frames 1776-1870)  RESCUE_LOW (the lens of 2): THE RESCUE POSE again, pixel-identical, in WARM DAWN PINK light, with a soaked half-sized Rusty in his jaws; the crowd behind him smaller

- **Idea:** 'another wet chicken': the exact same hero drawing as the first rescue, only the light, the hen in his jaws and the crowd behind are different. The copy is the joke.
- **Who / view:** As 2, the lizard drawing IDENTICAL (lizard_cast 'rescue_pose'), the garland wilting on his neck as its own layer; RUSTY hangs from his jaws soaked and half her size (flat dark feathers, comb drooping, drips), a furious little face; behind him a smaller crowd on the bank (about 120, clear gaps), cheering, Dot at the front looking now at him.
- **Place:** P1 old bank (RESCUE_LOW, dawn). **Size / angle:** as 2; low (as 2).
- **Bands:** top: The smaller crowd on the bank (y 210-640). | middle: As 2: head x 470, y 720; Rusty x 650, y 860. | bottom: As 2: wet sand and water; the band holds wet sand.
- **Faces:** lizard: chin-up hero; Rusty: furious; crowd: cheering.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; a warm pink dawn sun BEHIND the bank (pink rims), cool water bounce
- **Colour:** PALE OVERCAST AFTERNOON for the asking (16-18), then the three lights of the same drawing: WARM DAWN PINK (19), ORANGE DUSK (20), BLUE MOON (21) (bake mood `lc_dawn_warm`)
- **Big poses (own drawings):** REUSE THE RESCUE POSE; Rusty soaked and furious, hanging
- **Drawings:** REUSE camera RESCUE_LOW + THE RESCUE POSE; NEW light state dawn_warm; NEW Rusty hanging wet (half size); NEW crowd cheering (about 120)
- **Actors at the cut:** lizard = rescue_pose; rusty = hang_wet_furious; crowd = cheer_120
- **Clear of band:** As 2: head y 520-900, the hen y 720-1060; the band y 1290-1440 holds wet sand and water.

### Shot 20  (1.33 s, frames 1871-1950)  RESCUE_LOW again: the same drawing in ORANGE DUSK light, a soaked black hen in his jaws; the crowd behind smaller still

- **Idea:** 'Another rescue': copy two, in orange dusk, a soaked black hen; the crowd behind him is visibly smaller and quieter.
- **Who / view:** As 19 with the identical lizard drawing; a soaked BLACK HEN half-sized in his jaws, dripping; behind, about 80 hens in thinning rows, cheering a little less.
- **Place:** P1 old bank (RESCUE_LOW, dusk). **Size / angle:** as 2; low (as 2).
- **Bands:** top: Fewer hens on the bank (y 210-640). | middle: As 2. | bottom: As 2; the band holds wet sand.
- **Faces:** lizard: hero; black hen: dazed; crowd: cheering, fewer.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; an orange dusk sun BEHIND the bank (orange rims), violet shade
- **Colour:** PALE OVERCAST AFTERNOON for the asking (16-18), then the three lights of the same drawing: WARM DAWN PINK (19), ORANGE DUSK (20), BLUE MOON (21) (bake mood `lc_dusk`)
- **Big poses (own drawings):** REUSE THE RESCUE POSE; the black hen hanging wet
- **Drawings:** NEW light state dusk on RESCUE_LOW; NEW black hen hanging wet; NEW crowd cheering (about 80)
- **Actors at the cut:** lizard = rescue_pose; blackhen = hang_wet_dazed; crowd = cheer_80
- **Clear of band:** As 2: head y 520-900, the hen y 720-1060; the band y 1290-1440 holds wet sand and water.

### Shot 21  (2.08 s, frames 1951-2075)  RESCUE_LOW again: the same drawing in BLUE MOONLIGHT, a soaked speckled hen in his jaws; behind him only a handful of hens; on 'trust' four of them rush under his belly to hoist him and barely lift him

- **Idea:** 'Another reason to trust him': copy three, in moonlight; only a handful cheer now, and on 'trust' four of them try to hoist him as the hundreds once did. He barely leaves the ground.
- **Who / view:** As 19 in blue moonlight: the identical lizard drawing, a soaked SPECKLED HEN half-sized in his jaws; behind him only a handful of hens; the hoist drawing: four hens squeezed under his belly, legs trembling (2-drawing wobble), his body lifted a few pixels.
- **Place:** P1 old bank (RESCUE_LOW, moon). **Size / angle:** as 2; low (as 2).
- **Bands:** top: The handful of hens and the moon (y 210-640). | middle: As 2. | bottom: The four hens under his belly and the sand; the band holds wet sand in blue night.
- **Faces:** lizard: hero (unchanged, the copy); the four: straining, devoted.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon BEHIND the bank (silver rims), blue night fill
- **Colour:** PALE OVERCAST AFTERNOON for the asking (16-18), then the three lights of the same drawing: WARM DAWN PINK (19), ORANGE DUSK (20), BLUE MOON (21) (bake mood `lc_moon`)
- **Big poses (own drawings):** REUSE THE RESCUE POSE; the speckled hen hanging wet; four hens hoisting under his belly (wobble 2)
- **Drawings:** NEW light state moon on RESCUE_LOW; NEW speckled hen hanging wet; NEW handful crowd + four-hen hoist wobble (3)
- **Actors at the cut:** lizard = rescue_pose; speckled = hang_wet; crowd = cheer_25
- **Swap drawings on beats:** crowd -> hoist_four_wobble (f2008)
- **Clear of band:** As 2; the four hens y 1080-1230; the band holds wet sand (night).

### Shot 28  (1.75 s, frames 2693-2797)  ROCK_CLOSE (the lens of 10, a different night): close on the lizard on the rock; on 'didn't' the PUBLIC face is simply gone: the PRIVATE face, lids at half, catchlight out, still

- **Idea:** 'The lizard didn't answer.': he does not move. On 'didn't' the kind face goes out like a light: lids drop, the catchlight is gone. He stays still.
- **Who / view:** As 10, the brown garland, belly 2: PUBLIC face at the cut; the PRIVATE drawing on 'didn't': head level, lids dropped to half-slits, the catchlight gone, the mouth line flat. Nothing else moves.
- **Place:** P1 old bank (ROCK_CLOSE, night). **Size / angle:** close: as 10; slightly low (as 10).
- **Bands:** top: Dark sky (y 210-460). | middle: His eye x 520, y 640. | bottom: His chest and the brown garland; the band holds dark rock.
- **Faces:** lizard: PUBLIC -> PRIVATE (still).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon BEHIND him, a thin silver rim only
- **Colour:** COLDER AND DEEPER MOONLIGHT each shot (22-30), the darkest frame the kill (29) with one hard silver moon rim; blood flat cartoon red, feathers gold (bake mood `lc_night_cold`)
- **Big poses (own drawings):** REUSE lizard close PUBLIC (10); lizard close PRIVATE still (no tongue)
- **Drawings:** NEW lizard close PRIVATE still (garland brown, belly 2)
- **Actors at the cut:** lizard = rock_close_public
- **Swap drawings on beats:** lizard -> private_still (f2722)
- **Clear of band:** As 10: head y 520-820; the band y 1290-1440 holds dark rock.

### Shot 29  (1.05 s, frames 2798-2860)  KILL_LOW: low on the moonlit rock top, side-on three-quarter: the lizard looming over Goldie, jaws open; on 'ate' the strike drawing: his jaws clamped on her, a burst of golden feathers, flat cartoon blood spattered on the grey rock

- **Idea:** 'He ate the last chicken.': shown happening (user rule, lead). He looms, jaws open, over the hen who is still looking up at him; on the stressed vowel of 'ate' his jaws clamp on her: a burst of golden feathers in the moonlight and flat cartoon blood across the rock.
- **Who / view:** Low on THE ROCK's top in moonlight: the lizard's head and neck big at the upper left, three-quarter front-right, jaws open wide over GOLDIE (pink mouth, no teeth detail), PRIVATE eye; Goldie at the lower right on the rock, still looking up at him, ruff crisp. The strike drawing (latched on the vowel): his head down, jaws clamped round her body, only her tail and one wing visible at the jaws; a BURST of golden feathers flying out on drawn paths; flat cartoon-red blood spattered in three splashes across the grey rock and a few drops on the feathers.
- **Place:** P1 old bank (KILL_LOW, night: the rock top). **Size / angle:** close: his head and neck 620 px, Goldie 300 px; low (the rock-top height).
- **Bands:** top: The moon and his head (y 210-700). | middle: The jaws over her (x 560, y 760-980). | bottom: The rock top with the blood spatter (y 980-1230); the rock face below in shadow; the band holds dark rock.
- **Faces:** Goldie: trusting, looking up (her face, one beat); lizard: PRIVATE, cold.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon BEHIND him (one hard silver rim on the head, the jaws and the burst), deep blue night, never flat black
- **Colour:** COLDER AND DEEPER MOONLIGHT each shot (22-30), the darkest frame the kill (29) with one hard silver moon rim; blood flat cartoon red, feathers gold (bake mood `lc_kill`)
- **Big poses (own drawings):** lizard looming, jaws open, three-quarter front-right from low; anticipation (jaws widest, head back); THE STRIKE: jaws clamped on the hen; Goldie on the rock looking up; feather burst + blood spatter
- **Drawings:** NEW camera KILL_LOW (the rock top); NEW lizard loom + anticipation + strike (3); NEW Goldie on the rock looking up; NEW golden feather burst (paths) + flat blood spatter
- **Actors at the cut:** lizard = loom_jaws_open; goldie = rock_look_up; burst = none
- **Swap drawings on beats:** lizard -> strike_clamp (f2814); goldie -> in_jaws (f2814); burst -> feathers_blood (f2814)
- **Gore:** flat cartoon-red blood: three splashes on the grey rock and drops on the flying golden feathers at the strike; no bone or tissue detail (user rule: the kill named by the narrator is shown happening)
- **Clear of band:** Jaws y 700-1000; blood y 980-1230 on the rock; the band y 1290-1440 holds the dark rock face.

### Shot 30  (1.37 s, frames 2861-2942)  PILE_CLOSE: a close top-down insert of the feather pile in the hollow on the river side of the rock; her golden feather drifts down and lands on top; the lizard's chin and brown garland at the top edge

- **Idea:** Hard cut: her golden feather drifts down on a slow path and lands on top of the pile. Hold.
- **Who / view:** From above the hollow: THE PILE, a heap of feathers in many colours (white, speckled, barred, red-brown, black...) in the hollow at the rock's foot, rim-lit; the lizard's chin and the brown garland just in frame at the top edge, three-quarter, his eye's lower lid; ONE GOLDEN-BUFF FEATHER drifting down through the frame on a drawn path and settling on top.
- **Place:** P1 old bank (PILE_CLOSE, night: the rock's back). **Size / angle:** close: the pile 560 px wide; high (top-down over the hollow, 70 degrees).
- **Bands:** top: The lizard's chin and garland (y 210-420). | middle: The falling golden feather (path x 520 -> 560, y 460 -> 900). | bottom: The pile y 860-1230; the sand and stones below; the band holds dark wet sand.
- **Faces:** lizard: the chin only, still (no expression on a death beat).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon BEHIND the rock (rims on the feather edges), blue fill
- **Colour:** COLDER AND DEEPER MOONLIGHT each shot (22-30), the darkest frame the kill (29) with one hard silver moon rim; blood flat cartoon red, feathers gold (bake mood `lc_night_cold`)
- **Big poses (own drawings):** the pile close, low
- **Drawings:** NEW camera PILE_CLOSE; NEW the pile close (stages 12-13); NEW golden feather fall path; NEW lizard chin at the edge (brown garland)
- **Actors at the cut:** rock = back_pile12_close; feather = golden_fall; lizard = chin_edge
- **Swap drawings on beats:** rock -> back_pile13 (f2891)
- **Clear of band:** Pile y 860-1230; the band holds dark wet sand.

### Shot 53  (1.87 s, frames 4935-5046)  NR_CAM_WIDE: the payoff composition, low from the river side: the new flock in the foreground on the sand facing the river and the lens, their backs to the rock; behind them the new rock with the lizard on top and the new pile in its hollow

- **Idea:** 'The chickens never looked at who was': every hen faces the river, toward us, waiting for the next rescue; behind them, the one they never look at. On 'looked' he raises his head.
- **Who / view:** Low from the river edge: six to eight new hens on the sand in the lower foreground, front three-quarter, looking past the lens at the river, calm; behind them THE NEW ROCK with the lizard on top, three-quarter front, PUBLIC face, and the new pile (two feathers) in its hollow between the hens' legs; the raise drawing: his head up, chin high.
- **Place:** P3 new bend (NR_CAM_WIDE, blue hour). **Size / angle:** medium-wide: hens 200-280 px in front; the lizard's head and chest 420 px behind; low (the river edge).
- **Bands:** top: The pale horizon band and his head (y 210-620). | middle: The rock and the lizard (y 620-1000); hens' heads y 900-1150. | bottom: Hens' bodies and the wet sand to y 1240; the band holds the hens' shaded chests (no faces) and dark sand.
- **Faces:** hens: waiting, calm; lizard: kind.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the blue pre-dawn sky BEHIND the rock (a cool rim on him), no warm light
- **Colour:** NEW BEND DUSK (44-45: violet-orange sky behind, cool shade in front) -> NIGHT (46-49: blue moon) -> BLUE HOUR before dawn (50-55: cold blue, one pale band on the horizon), never a warm sunset under ROCK (bake mood `lc_bluehour`)
- **Big poses (own drawings):** the new flock facing the lens; lizard on the new rock, PUBLIC, chin high (front)
- **Drawings:** NEW camera NR_CAM_WIDE (river side, flock in front); NEW new flock front row facing the lens; NEW new pile stage 3; NEW lizard chin-high drawing
- **Actors at the cut:** lizard = rock_sit_public_front; newflock = front_facing_river
- **Swap drawings on beats:** lizard -> rock_sit_public_chin_high (f4994)
- **Clear of band:** Hens' faces y 900-1150; the band y 1290-1440 holds shaded chests and dark sand (cool).

### Shot 54  (2.00 s, frames 5047-5166)  NR_CAM_PUSH: the same payoff lens pushing in over the hens' heads toward the rock and the lizard; the pile in the hollow catches the first cold light on 'rock'

- **Idea:** 'sitting on the rock.': the lens does what the hens never did: it goes to him. On 'rock' the pile at his feet catches the first cold light.
- **Who / view:** The 53 lens pushed in: the hens' heads at the bottom edge (y 1050-1230), the rock and the lizard filling the middle, three-quarter front-left, looking down at the flock, PUBLIC; the pile in the hollow at the rock's foot; the glint drawing: a cold pale glint along the pile's feather edges.
- **Place:** P3 new bend (NR_CAM_PUSH, blue hour). **Size / angle:** medium: his head and chest 520 px at the end of the push; low.
- **Bands:** top: The pale horizon band (y 210-460). | middle: His face x 560, y 620; the rock y 700-1150. | bottom: The pile and the hens' heads (y 1000-1230); the band y 1290-1440 holds COOL DARK rock base and wet sand.
- **Faces:** lizard: kind (PUBLIC), looking down at them.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the blue pre-dawn sky BEHIND the rock (cool rim), the first pale light on the pile
- **Colour:** NEW BEND DUSK (44-45: violet-orange sky behind, cool shade in front) -> NIGHT (46-49: blue moon) -> BLUE HOUR before dawn (50-55: cold blue, one pale band on the horizon), never a warm sunset under ROCK (bake mood `lc_bluehour`)
- **Big poses (own drawings):** lizard on the rock looking down at the flock, three-quarter front-left
- **Drawings:** NEW camera NR_CAM_PUSH (push from 53); NEW lizard rock-sit look-down; NEW pile glint light state
- **Actors at the cut:** lizard = rock_sit_public_look_down; newflock = heads_bottom_edge; newrock = front_newpile3
- **Clear of band:** Face y 520-760; hens' heads y 1050-1230; the band y 1290-1440 holds the COOL DARK rock base and wet sand behind the red ROCK (luma under 90, r - b <= 10).

### Shot 55  (1.47 s, frames 5167-5254)  LENS_TURN: a close three-quarter of the lizard on the new rock looking at the flock off frame left; on 'you' his eyes slide to the lens, on 'will' his head has turned and he looks straight at us, the public smile not quite forming; held to the card

- **Idea:** 'Now you will.': the viewer is the first one who looks at him, and he looks back. The kind smile does not quite form.
- **Who / view:** Close at his eye height: the lizard's head and chest on the new rock, three-quarter front-left, looking left at the flock, the fresh2 garland, blue hour behind; the eye drawing: amber eyes slid to the lens; the turn drawings (head yaw 64, 50, 38, 30, 26 degrees, 2 f apart, ease out): his head turned to us, eyes on the lens, catchlight on, the mouth line's kind curve only half there. Held still.
- **Place:** P3 new bend (LENS_TURN, blue hour). **Size / angle:** close: head and chest 600 px; eye (the lens at his eye).
- **Bands:** top: The blue sky (y 210-460). | middle: His eyes x 540, y 640. | bottom: His chest, garland and the rock top to y 1240; the band holds the dark rock and his shaded chest.
- **Faces:** lizard: the public smile not quite forming; a look straight at us.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the blue pre-dawn sky BEHIND him (a cool rim), a soft fill on the face so the eye reads
- **Colour:** NEW BEND DUSK (44-45: violet-orange sky behind, cool shade in front) -> NIGHT (46-49: blue moon) -> BLUE HOUR before dawn (50-55: cold blue, one pale band on the horizon), never a warm sunset under ROCK (bake mood `lc_bluehour`)
- **Big poses (own drawings):** lizard close looking at the flock; eyes to the lens; head turn drawings (5) + look at lens
- **Drawings:** NEW camera LENS_TURN; NEW lizard close three-quarter + eyes to lens + 5 turn drawings + the look
- **Actors at the cut:** lizard = close_34FL_look_flock
- **Swap drawings on beats:** lizard -> eyes_to_lens (f5183); lizard -> look_at_lens (f5199)
- **Clear of band:** Eyes y 560-720; the band holds his dark chest and the rock.

## Batch B: Artist B - the old bank by day and night: the set-down and the crowning (4-6), the first night (7, 9), missing and the take (11, 14), the frog (15), the asking (16-18), the montage on A's R_CAM (22-23), the last chicken and her question (24-27), the crawl through the forest (31-32)

**Sets:** No layouts of its own: renders A's RiverWorld site 'old' read-only (all B shots are there). Starts with 4-7 (golden and the first night) while A finishes R_CAM.

**Cast and props to build:** poses A's hens and lizard in the daytime hero scenes, the first night, the dawn and the asking: shots 4-7, 9, 11, 14-18, 22-27 (B also renders A's R_CAM in 22-23 with A's montage states).

### Shot 4  (2.30 s, frames 329-466)  SETDOWN: three-quarter high over the bank, the lizard chest-high entering from the left, setting Goldie on her feet on the sand in front of the first row of hens

- **Idea:** He sets her down 'safely' and she fluffs up adoring him; one small golden feather is stuck on his lip, and his tongue flicks it in (the first feather he takes is hers).
- **Who / view:** From a little above: the lizard's head and chest at the left, three-quarter front-right, neck lowered, jaws opening; GOLDIE drops out onto her feet on the pale sand (new drawing: standing, feathers puffed wide, drops flying off, the ruff springing up), staring up at him; behind her the first row of hens, big and detailed, crowding in. The feather drawing: one small golden feather stuck to his lower lip; then the long forked tongue flicks out and back with it (3 drawings on twos).
- **Place:** P1 old bank (SETDOWN, golden). **Size / angle:** medium: his head and chest 540 px wide; Goldie 280 px; high (lens 1.6 m, looking down 30 degrees).
- **Bands:** top: The first rows of hens crowding in (y 210-560). | middle: His head x 330, y 700; Goldie x 620, y 960; the lip feather x 420, y 790. | bottom: Wet sand with drips and his front feet to y 1240; the band holds the sand in his shadow.
- **Faces:** Goldie: adoring; lizard: kind (PUBLIC); hens: awed.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the gold sun BEHIND the crowd (rims on the hens and on his neck crest), warm sand bounce on Goldie
- **Colour:** GOLDEN AFTERNOON over the brown river (warm amber key from behind, cool brown-green water); shot 6 under the rock's cool shade for the red HERO (bake mood `lc_golden`)
- **Big poses (own drawings):** lizard lowering his head to set the hen down, from high; Goldie standing, puffed up, adoring (wet, from high); tongue flick with the feather
- **Drawings:** NEW camera SETDOWN; NEW lizard set-down pose + jaws open + tongue flick (3); NEW Goldie standing fluffed (wet -> drops flying); NEW the golden lip feather
- **Actors at the cut:** lizard = setdown_hold_34FR_high; goldie = hang_relief_wet; crowd = front_rows_awed
- **Swap drawings on beats:** goldie -> stand_fluff_adore (f368); lizard -> setdown_jaws_open (f368); lizard -> tongue_flick_feather (f430)
- **Clear of band:** Head y 560-860; Goldie y 820-1110; the band y 1290-1440 holds sand in his shadow.

### Shot 5  (1.48 s, frames 467-555)  SURF_LOW: a low wide-ish view across the bank: the flock rushes in and lifts the lizard; on 'called' he rides on the backs of dozens of hens like a crowd surf

- **Idea:** The flock hoists its own predator: he rides spread-eagled on a carpet of his future meals, PUBLIC face, chin up, eyes half shut in bliss.
- **Who / view:** Low at hen height: the flock rushes from the right and left (first drawing: hens converging, wings up); the surf drawing: the lizard lifted flat on the backs of dozens of hens, legs splayed out to the sides, tail trailing, belly on their backs, chin up, eyes half shut, PUBLIC smile; under him a moving carpet of hens' backs, combs and beaks up, Rusty pecking even here; Pearl in front cheering with her wings open.
- **Place:** P1 old bank (SURF_LOW, golden). **Size / angle:** medium-wide: the lizard 600 px long across the middle, the hens under him 120-200 px each; low (lens at hen height).
- **Bands:** top: The sky gold behind and the tip of the chicken-house roof (y 210-500). | middle: The lizard on the flock across y 640-900; his face x 640, y 700. | bottom: The carpet of hens' backs and heads to y 1220; their feet and the ground in shade below; the band holds hens' shaded backs.
- **Faces:** lizard: bliss (PUBLIC, eyes half shut); hens: cheering; Pearl: loudest.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the gold sun BEHIND the crowd (rims), warm bounce on his throat
- **Colour:** GOLDEN AFTERNOON over the brown river (warm amber key from behind, cool brown-green water); shot 6 under the rock's cool shade for the red HERO (bake mood `lc_golden`)
- **Big poses (own drawings):** the flock rushing in; THE CROWD SURF: lizard flat on dozens of hens, from low
- **Drawings:** NEW camera SURF_LOW; NEW lizard crowd-surf drawing; NEW crowd rushing + hoist carpet (2); NEW Pearl cheering
- **Actors at the cut:** lizard = lifted_start; crowd = rush_in; pearl = cheer
- **Swap drawings on beats:** lizard -> crowd_surf (f513); crowd -> hoist (f513)
- **Clear of band:** The lizard y 600-920; hens' heads y 760-1180; the band holds shaded hen backs (no faces).

### Shot 6  (1.43 s, frames 556-641)  HERO_MUD: low over the mud in front of THE ROCK (its front, flock side), the scratched HERO big across the middle, the lizard set down on top of the rock being crowned; the sun BEHIND the rock so the mud in front lies in the rock's cool shadow

- **Idea:** The honour in chicken scratch: HERO scratched in the mud at the foot of the rock, Pearl finishing the last O with one foot; the daisy chain she dropped lands round his neck on 'hero', and he lifts his chin in bliss.
- **Who / view:** Low over the trampled mud: HERO scratched in thick wobbly chicken-scratch strokes (60 px+ wide, wet dark grooves with lit edges) across the middle; behind it THE ROCK's flat grey front, daisies laid along its top edge; on the rock top the lizard, chest-up, front three-quarter left, the fresh DAISY CHAIN landing round his neck (4 f settle) as the shot opens; PEARL at the right, white and plump, one scaly foot raised scratching the final O, her flopped comb, looking up at him; a few hens at the left edge watching. The bliss drawing: chin higher, eyes closed, a slow smug smile.
- **Place:** P1 old bank (HERO_MUD: THE ROCK's FRONT, golden but in the rock's shade). **Size / angle:** medium: the lizard's head and chest 480 px on the rock top; HERO 800 px wide; low (lens 30 cm over the mud).
- **Bands:** top: The lizard on the rock, the warm sky and bamboo behind him (y 210-700). | middle: HERO across y 900-1120 (x 140-940); Pearl x 860, y 980. | bottom: The mud in the rock's COOL DARK shadow, hen footprints, to the bottom; the band y 1290-1440 holds dark shaded mud.
- **Faces:** lizard: smug bliss; Pearl: devoted; hens: proud.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the gold sun BEHIND the rock (a hot rim on the lizard and the daisies), the front of the rock and the mud in its cool shadow with sky-blue bounce
- **Colour:** GOLDEN AFTERNOON over the brown river (warm amber key from behind, cool brown-green water); shot 6 under the rock's cool shade for the red HERO (bake mood `lc_rock_shade`)
- **Big poses (own drawings):** lizard on the rock top, chest-up, garland landing, front three-quarter left from low; lizard chin up, eyes closed (bliss); Pearl scratching the O
- **Drawings:** NEW camera HERO_MUD (the rock's FRONT); NEW THE ROCK front with HERO (fresh) and daisies; NEW the daisy chain (fresh) on his neck; NEW lizard rock-top crowned + bliss (2); NEW Pearl scratching
- **Actors at the cut:** lizard = rock_crowned; pearl = scratch_O; rock = front_letters_fresh
- **Swap drawings on beats:** lizard -> rock_crowned_bliss (f600)
- **Clear of band:** Lizard y 260-700; HERO y 900-1120; Pearl y 880-1100; the band y 1290-1440 holds COOL DARK shaded mud behind the red HERO (luma under 90, r - b <= 10).

### Shot 7  (1.57 s, frames 642-735)  LOG_SIDE: eye level along the roost log at night, the hens settling in a row toward the lens, Goldie nearest; on 'saw' every head lifts toward the rock off frame left

- **Idea:** Night: the flock settles on the roost log, and on 'saw' they all look up toward the rock with sleepy, adoring eyes.
- **Who / view:** Eye level along the fallen log: a row of hens perched shoulder to shoulder receding into depth, Goldie nearest at the lower left, then Pearl and Dot leaning together, Rusty; soft night eyes (heavy lids, no catchlight), feathers fluffed; the look-up drawing: every head lifted and turned left toward the rock off frame, eyes softly adoring.
- **Place:** P1 old bank (LOG_SIDE, night). **Size / angle:** close: Goldie chest-up (for a bird) 430 px; the row receding; eye (hen height).
- **Bands:** top: Moonlit sky and bamboo tips (y 210-520). | middle: Goldie's head x 330, y 720; the row of heads y 640-760 into depth. | bottom: The log and the hens' fluffed bodies to y 1240, the dark ground below; the band holds dark log bark.
- **Faces:** hens: sleepy, then adoring.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon BEHIND the row (silver rims on combs and backs), cool blue fill
- **Colour:** BLUE MOONLIGHT (moon behind the rock: silver rims, deep blue-violet shade, never flat black; night mean >= 30) (bake mood `lc_night`)
- **Big poses (own drawings):** the hens roosting in a row, eye level; the row looking up-left
- **Drawings:** NEW camera LOG_SIDE (night); NEW Goldie roosting (dry); NEW roost row settle + look-left (2)
- **Actors at the cut:** goldie = roost_34FL; flock = log_row_settle
- **Swap drawings on beats:** flock -> log_row_look_left (f699)
- **Clear of band:** Heads y 620-800; bodies y 760-1220; the band holds dark log bark and ground.

### Shot 9  (0.87 s, frames 868-919)  LOG_OTS: over the shoulders of Pearl and Dot on the log (their cheeks, eyes and combs in three-quarter), up at the lizard on the rock in moonlight beyond

- **Idea:** 'He's watching over us': the two hens lean on each other, adoring, eyes closing; the guardian on the rock beyond is backlit by the moon.
- **Who / view:** From just behind the log: PEARL (white, flopped comb) and DOT (barred, crooked comb over one eye) in the lower foreground, three-quarter from behind with their cheeks, an eye each and their combs clearly in view, leaning their heads together, eyes heavy and adoring; beyond them, up the frame, THE ROCK's front with the daisies and on top the lizard in his PUBLIC pose, moon behind him.
- **Place:** P1 old bank (LOG_OTS, night). **Size / angle:** close: two hens' heads 260 px each in the lower half; the lizard 220 px beyond; low (from the log up to the rock).
- **Bands:** top: The lizard on the rock against the moon (y 260-640). | middle: Pearl's eye x 380, y 900; Dot's eye x 600, y 940. | bottom: Their fluffed backs and the log to y 1240; the band holds dark log and feathers in shade.
- **Faces:** Pearl, Dot: adoring, eyes closing; lizard: kind.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon BEHIND the lizard (his rim), silver rims on the hens' combs
- **Colour:** BLUE MOONLIGHT (moon behind the rock: silver rims, deep blue-violet shade, never flat black; night mean >= 30) (bake mood `lc_night`)
- **Big poses (own drawings):** Pearl and Dot leaning together, three-quarter back with cheeks; the lizard on the rock seen from the log
- **Drawings:** NEW camera LOG_OTS; NEW Pearl + Dot roosting, leaning (three-quarter back with cheek and eye); REUSE lizard rock_sit_public (seen far, front side)
- **Actors at the cut:** pearl = roost_ots_lean; dot = roost_ots_lean; lizard = rock_sit_public_far
- **Clear of band:** Hens' heads y 780-1060; the band holds their shaded backs and the log (no faces).

### Shot 11  (1.82 s, frames 1033-1141)  LOG_HIGH: high over the roost log at grey-blue dawn, the row of waking hens seen from above at an angle; one gap in the row

- **Idea:** By morning: the row wakes, and where Pearl slept there is a gap; on 'one' Dot turns her head to the empty place beside her.
- **Who / view:** From above at an angle: the roost log runs diagonally up the frame, the hens waking in a row, stretching wings and shaking; one clear GAP where Pearl slept (a pressed hollow in the moss on the log, one tiny white down tuft); DOT beside the gap, the turn drawing: her head turned to the empty place, crooked comb, eyes round.
- **Place:** P1 old bank (LOG_HIGH, dawn). **Size / angle:** medium: Dot 410 px; the row diagonal through the frame; high (lens 2 m, looking down 40 degrees).
- **Bands:** top: The log running up toward the chicken house (y 210-600). | middle: Dot x 560, y 820; the gap x 420, y 720. | bottom: The log and the bare ground to y 1240; the band holds cold grey ground.
- **Faces:** Dot: worried; the others: sleepy, unaware.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the pale dawn sky BEHIND the chicken house (cold rims), no warm light
- **Colour:** GREY-BLUE DAWN (11, 12, 15: pale cold sky, no warmth) and COLD NIGHT (13, 14) (bake mood `lc_dawn`)
- **Big poses (own drawings):** the row waking from high, with a gap; Dot turning to the gap
- **Drawings:** NEW camera LOG_HIGH (dawn); NEW roost row waking with one gap (from high); NEW Dot wake + turn (2)
- **Actors at the cut:** dot = wake_34F_high; flock = log_row_wake_gap
- **Swap drawings on beats:** dot -> turn_to_gap (f1092)
- **Clear of band:** Dot y 700-960; the log y 500-1200; the band holds cold grey ground.

### Shot 14  (1.05 s, frames 1328-1390)  LOG_END: low at the end of the roost log at night, a speckled hen asleep big in the foreground; the lizard's long dark snout entering from the dark at the frame's right edge behind her

- **Idea:** 'took one': cold and plain. A speckled hen asleep at the end of the row; the long snout has slid in from the dark beside her. On the beat the place is empty, and one speckled feather turns in the air where she was.
- **Who / view:** Low at the end of the log: a SPECKLED HEN asleep, head tucked half under a wing (one closed eye showing), big at the left; from the dark at the right edge the lizard's long narrow snout and nostrils, in profile, rim-lit silver, an inch from her; the empty drawing: the log end bare, a dent in the moss, ONE speckled feather turning in the air (on a drawn path down).
- **Place:** P1 old bank (LOG_END, night). **Size / angle:** close: the hen 430 px; the snout 380 px; eye (the sleeping hen's height on the log).
- **Bands:** top: Dark bamboo and a few stars (y 210-520). | middle: The hen x 380, y 860; the snout tip x 700, y 830. | bottom: The log bark to y 1240; the band holds dark log and ground.
- **Faces:** hen: peaceful sleep (one face, one beat).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon BEHIND the log (silver rims on the hen and the snout), blue fill
- **Colour:** GREY-BLUE DAWN (11, 12, 15: pale cold sky, no warmth) and COLD NIGHT (13, 14) (bake mood `lc_night_cold`)
- **Big poses (own drawings):** speckled hen asleep, low, close; the snout entering in profile; the empty log end with a falling feather
- **Drawings:** NEW camera LOG_END; NEW speckled hen asleep; NEW lizard snout in profile (edge entrance); NEW empty log end + falling feather path
- **Actors at the cut:** hen = speckled_asleep; snout = snout_profile_edge
- **Swap drawings on beats:** hen -> gone (f1345); snout -> gone (f1345)
- **Clear of band:** Hen y 720-1020; snout y 780-880; the band holds dark log.

### Shot 15  (1.70 s, frames 1391-1492)  FROG_EDGE: low at the river's edge at dawn: the flock (visibly fewer) gathered at the water's edge; on 'blamed' every head swings to glare at a small frog on a lily pad; behind them, on the rock, the lizard basks

- **Idea:** Misplaced blame: the flock does look for a culprit, the smallest and most innocent one in sight. A frog on a lily pad holds still under two hundred glares, then sinks slowly, eyes last. Behind them the lizard basks, belly rounder, and sweeps his tail once.
- **Who / view:** Low from the water by the lily pad: the FROG (bright pond green, big round eyes) on a lily pad in the near foreground; the flock (fewer, gaps between them) at the edge above, heads low, searching; the glare drawing: every head swung to the frog in one frame, eyes narrowed, feathers puffed, two hens leaning out; Dot and Rusty at the front; behind them, on THE ROCK, the lizard flat with his eyes shut, garland wilting, belly rounder; the frog's sink drawings: eyes round, then lower, eyes last above the water.
- **Place:** P1 old bank (FROG_EDGE, dawn). **Size / angle:** medium-wide: hens 160-260 px, the frog 110 px, the lizard 300 px behind; low (frog height, from the water).
- **Bands:** top: The lizard on the rock behind, soft (y 260-560). | middle: The flock's heads y 640-900; Dot x 420, y 720. | bottom: The frog x 560, y 1120 on its pad; the water to the bottom; the band holds the cool river.
- **Faces:** hens: accusing; frog: round-eyed; lizard: content.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the pale dawn BEHIND the rock (rims on the lizard and the hens), cool water bounce on the frog
- **Colour:** GREY-BLUE DAWN (11, 12, 15: pale cold sky, no warmth) and COLD NIGHT (13, 14) (bake mood `lc_dawn`)
- **Big poses (own drawings):** the flock searching at the edge; the flock glaring at the frog (one drawing); the frog sitting, eyes round, sinking (3)
- **Drawings:** NEW camera FROG_EDGE; NEW the frog on a lily pad + sink (3); NEW flock search + glare (2, about 150); REUSE lizard rock_bask_eyes_shut (far, front side) + tail sweep
- **Actors at the cut:** flock = edge_search_150; frog = pad_sit; lizard = rock_bask_eyes_shut_far
- **Swap drawings on beats:** flock -> glare_frog (f1416); frog -> eyes_round (f1416); frog -> sink (f1445); lizard -> bask_tail_sweep (f1445)
- **Clear of band:** Hens y 600-960; frog y 1060-1200; the band holds cool river water.

### Shot 16  (1.43 s, frames 1493-1578)  DOT_TURN: eye level, Dot chest-up (for a bird) in the near foreground on the bare earth by the chicken house, the thinned flock behind; on 'asking' she turns her head toward the rock

- **Idea:** The question begins: Dot looks around at the gaps in the flock, then turns her head toward the rock, eyes first.
- **Who / view:** Eye level on the scratched earth: DOT big in the near foreground, three-quarter front-right, crooked comb over one eye; behind her a thinner flock with clear gaps, a clay water dish, the chicken house on stilts with its plank ramp; the turn drawing: her head turned to profile left toward the rock off frame, eyes narrowed, beak open a little.
- **Place:** P1 old bank (DOT_TURN, overcast). **Size / angle:** close: Dot 450 px; eye (hen height).
- **Bands:** top: The chicken house on stilts and its thatch (y 210-560). | middle: Dot's head x 520, y 760. | bottom: Her body and the earth to y 1240; the band holds shaded earth.
- **Faces:** Dot: doubt.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the overcast sky BEHIND the chicken house (soft rims), flat cool fill
- **Colour:** PALE OVERCAST AFTERNOON for the asking (16-18), then the three lights of the same drawing: WARM DAWN PINK (19), ORANGE DUSK (20), BLUE MOON (21) (bake mood `lc_overcast`)
- **Big poses (own drawings):** Dot standing close; Dot turned to profile toward the rock
- **Drawings:** NEW camera DOT_TURN; NEW the chicken house on stilts (RiverWorld) seen close; NEW Dot stand + turn (2); NEW yard flock with gaps (about 120)
- **Actors at the cut:** dot = stand_34FR; flock = yard_120_gaps
- **Swap drawings on beats:** dot -> turn_to_rock (f1555)
- **Clear of band:** Dot y 600-1100; the band holds shaded earth.

### Shot 17  (1.57 s, frames 1579-1672)  FLOCK_HIGH: high over the yard looking down at the thinned flock, several heads turning to look at the rock at the top edge, where the lizard's head is just in frame

- **Idea:** The question spreads: from above, the gaps in the flock are plain, and one by one hens turn toward the rock at the top of the frame, where the lizard opens one eye.
- **Who / view:** From high above the yard: the thinned flock on scratched earth, wide gaps between hens, a few dropped feathers; Dot leading, two more hens turning their faces up toward the top of the frame where THE ROCK's front edge and the lizard's head lie (his eye a slit); the eye drawing: his one eye opens a little, the catchlight on.
- **Place:** P1 old bank (FLOCK_HIGH, overcast). **Size / angle:** medium-wide from high: hens 180-240 px; high (lens 3 m, looking down 50 degrees).
- **Bands:** top: The rock's edge and the lizard's head (y 210-440). | middle: The flock y 560-1100, Dot x 520, y 700. | bottom: Earth and a few feathers to y 1240; the band holds bare earth.
- **Faces:** hens: questioning; lizard: watchful.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the overcast sky BEHIND the rock (soft rims), flat cool fill
- **Colour:** PALE OVERCAST AFTERNOON for the asking (16-18), then the three lights of the same drawing: WARM DAWN PINK (19), ORANGE DUSK (20), BLUE MOON (21) (bake mood `lc_overcast`)
- **Big poses (own drawings):** the flock from high, faces turning up; lizard head at the frame edge, eye opening
- **Drawings:** NEW camera FLOCK_HIGH; NEW yard flock from high + turning (2); NEW lizard head at the edge, eye slit + open (2)
- **Actors at the cut:** flock = yard_120_gaps_high; dot = high_turned; lizard = edge_head_eyes_shut
- **Swap drawings on beats:** flock -> yard_turning (f1605); lizard -> eye_open_slit (f1605)
- **Clear of band:** Hens y 560-1180; the band holds bare earth.

### Shot 18  (1.72 s, frames 1673-1775)  SPLASH_OTS: low over the shoulders of four hens in the foreground (cheeks, eyes, combs in three-quarter) toward the river, where a splash bursts in the reeds; on 'river' every head whips to the water

- **Idea:** The answer to every question: a splash in the river. The hens' heads whip from the rock to the water in one frame; the question is dropped the instant the show starts.
- **Who / view:** Low behind four hens (Dot among them) in the lower foreground, three-quarter from behind with cheeks, eyes and combs in view, still half-turned toward the rock at the left; beyond them the river, reeds and hyacinth, a white splash bursting up in the reeds; the whip drawing: every head turned to the river, necks stretched, eyes wide.
- **Place:** P1 old bank (SPLASH_OTS, overcast). **Size / angle:** close-medium: four hens 220-300 px; the splash 400 px; eye (hen height).
- **Bands:** top: The river and the splash (y 300-700), the far bank. | middle: The hens' heads y 840-1060. | bottom: Their backs and the bank edge to y 1240; the band holds shaded backs and mud.
- **Faces:** hens: questioning -> riveted.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the overcast sky BEHIND the river (bright rims on the splash and the reeds), cool fill
- **Colour:** PALE OVERCAST AFTERNOON for the asking (16-18), then the three lights of the same drawing: WARM DAWN PINK (19), ORANGE DUSK (20), BLUE MOON (21) (bake mood `lc_overcast`)
- **Big poses (own drawings):** four hens three-quarter back with cheeks, toward the rock; the same four whipped to the river
- **Drawings:** NEW camera SPLASH_OTS; NEW four hens OTS + whip (2); NEW splash in the reeds (drawn frames)
- **Actors at the cut:** flock = ots_four_to_rock; splash = reeds_burst
- **Swap drawings on beats:** flock -> whip_to_river (f1745)
- **Clear of band:** Hens' heads y 820-1080; the band holds their shaded backs and the mud.

### Shot 22  (1.65 s, frames 2076-2174)  R_CAM, the rock's back (river side), LOW and LOCKED in its visits: the lens just above the river's edge behind THE ROCK; the rock big in the lower middle (y 700-1230), the hollow at its foot on OUR side with the feather pile front-left above y 1230; the lizard on top in three-quarter back view with his head turned to PROFILE toward the flock (his eye and mouth line always read); behind him, the roost log with the flock in a row facing the rock and the lens; the chicken house on stilts and the forest edge at the top; the montage, LOCKED: each 'night' a latched new night (the moon moved, the row thinner, the pile taller in a new colour)

- **Idea:** 'He did this, night after...': the locked lens as a time-lapse. On 'night' a new night lands in one frame: the moon has moved, the row on the log is thinner, and the pile in the hollow has grown by a new colour (barred: Dot).
- **Who / view:** R_CAM, the rock's back (river side), LOW and LOCKED in its visits: the lens just above the river's edge behind THE ROCK; the rock big in the lower middle (y 700-1230), the hollow at its foot on OUR side with the feather pile front-left above y 1230; the lizard on top in three-quarter back view with his head turned to PROFILE toward the flock (his eye and mouth line always read); behind him, the roost log with the flock in a row facing the rock and the lens; the chicken house on stilts and the forest edge at the top. Night: the row on the log down to a handful; the pile in the hollow a small heap of colours (white, speckled, red-brown, black, speckled); the night-2 drawing: the moon further right, the row one hen thinner, the pile one feather taller with DOT'S BARRED feather on top; the lizard's belly rounder (belly 2), the garland brown.
- **Place:** P1 old bank (R_CAM, night). **Size / angle:** as 8; low (R_CAM).
- **Bands:** top: The thinning row and the moon (y 210-640). | middle: The lizard on the rock as 8. | bottom: THE PILE in the hollow (x 330, y 1120-1230, growing); the band holds dark wet stones (night).
- **Faces:** lizard: content, PUBLIC (to the flock); the handful: sleepy.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon BEHIND the log (it moves each night), silver rims, blue fill
- **Colour:** COLDER AND DEEPER MOONLIGHT each shot (22-30), the darkest frame the kill (29) with one hard silver moon rim; blood flat cartoon red, feathers gold (bake mood `lc_night_cold`)
- **Big poses (own drawings):** R_CAM night states n1, n2 (moon positions)
- **Drawings:** NEW R_CAM montage nights n1-n2 (moon positions, row states); NEW pile stages 6-7 (barred on top); NEW lizard belly 2 + garland brown on rock_sit_public
- **Actors at the cut:** lizard = rock_sit_public; flock = log_row_handful; rock = back_pile6; night = n1
- **Swap drawings on beats:** night -> n2 (f2133); rock -> back_pile7 (f2133); flock -> log_row_12 (f2133)
- **Clear of band:** As 8; the pile y 1080-1230; the band y 1290-1440 holds dark wet stones (night).

### Shot 23  (1.52 s, frames 2175-2265)  R_CAM, the rock's back (river side), LOW and LOCKED in its visits: the lens just above the river's edge behind THE ROCK; the rock big in the lower middle (y 700-1230), the hollow at its foot on OUR side with the feather pile front-left above y 1230; the lizard on top in three-quarter back view with his head turned to PROFILE toward the flock (his eye and mouth line always read); behind him, the roost log with the flock in a row facing the rock and the lens; the chicken house on stilts and the forest edge at the top; the montage continues: on 'until' the row is down to four and the pile is a heap

- **Idea:** '...night, until only...': one more latched night: the row down to four hens (Goldie among them), the pile a heap with Rusty's red-brown on top, the moon low. The hollow now holds more than the log.
- **Who / view:** R_CAM, the rock's back (river side), LOW and LOCKED in its visits: the lens just above the river's edge behind THE ROCK; the rock big in the lower middle (y 700-1230), the hollow at its foot on OUR side with the feather pile front-left above y 1230; the lizard on top in three-quarter back view with his head turned to PROFILE toward the flock (his eye and mouth line always read); behind him, the roost log with the flock in a row facing the rock and the lens; the chicken house on stilts and the forest edge at the top. Night 3: four hens on the log, Goldie at the end; the pile a heap of mixed colours; the night-4 drawing on 'until': two hens left (Goldie and one more), the pile a full heap with RUSTY'S RED-BROWN feather on top, the moon low over the forest.
- **Place:** P1 old bank (R_CAM, night). **Size / angle:** as 8; low (R_CAM).
- **Bands:** top: The row of four, then two (y 210-640). | middle: As 8. | bottom: The pile heap (y 1040-1230); the band holds dark wet stones (night).
- **Faces:** lizard: content; Goldie: looking up at him (the only one).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the low moon BEHIND the forest edge (silver rims), blue fill
- **Colour:** COLDER AND DEEPER MOONLIGHT each shot (22-30), the darkest frame the kill (29) with one hard silver moon rim; blood flat cartoon red, feathers gold (bake mood `lc_night_cold`)
- **Big poses (own drawings):** R_CAM night states n3, n4
- **Drawings:** NEW R_CAM montage nights n3-n4; NEW pile stages 9-11 (red-brown on top); NEW the log row of 4 and of 2 (Goldie at the end)
- **Actors at the cut:** lizard = rock_sit_public; flock = log_row_4; rock = back_pile9; night = n3
- **Swap drawings on beats:** night -> n4 (f2232); rock -> back_pile11 (f2232); flock -> log_row_2 (f2232)
- **Clear of band:** As 22: the pile y 1040-1230; the band y 1290-1440 holds dark wet stones (night).

### Shot 24  (2.22 s, frames 2266-2398)  LAST_LOG: low along the empty roost log at night, Goldie alone and big at the near end, the long empty log running away into the dark, the rock and the lizard small in the moonlight at its far end

- **Idea:** 'only one chicken was left': Goldie alone on a log built for hundreds. On 'left' she turns her head and looks along the empty log.
- **Who / view:** Low along the log: GOLDIE big at the near end (golden ruff crisp, soft night eyes), the long empty log running away into depth with the dents of the missing hens in its moss; at its far end THE ROCK in moonlight with the lizard on it, small and still; the turn drawing: Goldie's head turned to look down the empty log, ruff lifting.
- **Place:** P1 old bank (LAST_LOG, night). **Size / angle:** close foreground, deep background: Goldie 470 px; the log receding; the lizard 160 px on the rock; eye (Goldie's height on the log).
- **Bands:** top: The moon over the rock at the log's far end (y 210-560). | middle: Goldie's head x 360, y 760; the rock x 760, y 640. | bottom: The log bark and her body to y 1240; the band holds dark log.
- **Faces:** Goldie: alone, puzzled.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon BEHIND the rock at the far end (silver rims on Goldie's ruff), blue fill
- **Colour:** COLDER AND DEEPER MOONLIGHT each shot (22-30), the darkest frame the kill (29) with one hard silver moon rim; blood flat cartoon red, feathers gold (bake mood `lc_night_cold`)
- **Big poses (own drawings):** Goldie alone on the log, three-quarter front-right, low; Goldie looking along the log
- **Drawings:** NEW camera LAST_LOG; NEW the empty log with dents; NEW Goldie roost alone + turn (2)
- **Actors at the cut:** goldie = roost_alone_34FR; lizard = rock_sit_public_far
- **Swap drawings on beats:** goldie -> turn_along_log (f2328)
- **Clear of band:** Goldie y 600-1120; the band holds dark log bark.

### Shot 25  (2.20 s, frames 2399-2530)  GOLDIE_LOW: a low close of Goldie on the log at night, the moon behind her; on 'looked up' she raises her head toward the rock above the frame

- **Idea:** The only hen who ever looks UP at the rock: Goldie raises her head to him, eyes first.
- **Who / view:** From below the log: GOLDIE big, three-quarter front-left, the moon behind her making a silver-gold rim on her ruff and comb; the look-up drawing: her head tilted up toward the top-left (the rock), eyes wide and catching the moon, beak slightly open as if to speak.
- **Place:** P1 old bank (GOLDIE_LOW, night). **Size / angle:** close: Goldie 540 px; low (below her, looking up).
- **Bands:** top: The dark sky and the moon behind her (y 210-520). | middle: Her eye x 520, y 700. | bottom: Her body and the log to y 1240; the band holds dark log.
- **Faces:** Goldie: brave question.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon BEHIND her (a silver-gold rim on the ruff), blue fill
- **Colour:** COLDER AND DEEPER MOONLIGHT each shot (22-30), the darkest frame the kill (29) with one hard silver moon rim; blood flat cartoon red, feathers gold (bake mood `lc_night_cold`)
- **Big poses (own drawings):** Goldie close from low, three-quarter front-left; Goldie looking up
- **Drawings:** NEW camera GOLDIE_LOW; NEW Goldie close from low + look-up (2)
- **Actors at the cut:** goldie = roost_34FL_low
- **Swap drawings on beats:** goldie -> look_up_rock (f2440)
- **Clear of band:** Goldie y 520-1180; the band holds dark log.

### Shot 26  (1.12 s, frames 2531-2597)  GOLDIE_OTS: over Goldie's shoulder (her cheek, eye and ruff in three-quarter, lower left) up at the lizard on the rock in moonlight

- **Idea:** 'do you know where my friends': the question asked to his face, from her height; he looks down at her, PUBLIC face, kind.
- **Who / view:** From just behind Goldie: her golden ruff, cheek, one eye and comb in the lower left, looking up; above, on THE ROCK's front (the HERO letters washed away, brown daisies), the lizard's head and chest three-quarter front, looking down at her, PUBLIC face, the brown garland, the moon behind him.
- **Place:** P1 old bank (GOLDIE_OTS, night). **Size / angle:** over the shoulder: Goldie 330 px lower left, the lizard's head and chest 430 px above; low (her eye line).
- **Bands:** top: The lizard and the moon (y 260-760). | middle: His eye x 600, y 560; her eye x 300, y 1000. | bottom: Her ruff and back to y 1230; the band holds her shaded back feathers and dark rock.
- **Faces:** Goldie: asking; lizard: kind (PUBLIC).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon BEHIND him (silver rim), a gold rim on her ruff
- **Colour:** COLDER AND DEEPER MOONLIGHT each shot (22-30), the darkest frame the kill (29) with one hard silver moon rim; blood flat cartoon red, feathers gold (bake mood `lc_night_cold`)
- **Big poses (own drawings):** Goldie three-quarter back with cheek and eye, looking up; lizard on the rock looking down, PUBLIC
- **Drawings:** NEW camera GOLDIE_OTS; NEW Goldie OTS ask; NEW lizard rock look-down PUBLIC; NEW the rock front with letters washed + daisies brown
- **Actors at the cut:** goldie = ots_ask; lizard = rock_look_down_public
- **Clear of band:** Her eye y 960-1040; her back y 1040-1230; the band holds dark shaded feathers.

### Shot 27  (1.58 s, frames 2598-2692)  GOLDIE_CLOSE: a close front three-quarter of Goldie waiting for the answer in the silence; on the beat she tilts her head a little, still looking up

- **Idea:** The question hangs (the lead's 1.2 s beat): Goldie waits, then tilts her head a little. Nothing answers.
- **Who / view:** Close at her eye level: GOLDIE's head and chest, three-quarter front-right, eyes up to the left (the rock), the ruff crisp, moon catchlights; the tilt drawing: head tilted 12 degrees, eyes still up.
- **Place:** P1 old bank (GOLDIE_CLOSE, night). **Size / angle:** close: Goldie's head and chest 560 px; eye (her eye).
- **Bands:** top: Dark sky (y 210-460). | middle: Her eye x 500, y 700. | bottom: Her chest to y 1240; the band holds her shaded breast feathers (dark, cool).
- **Faces:** Goldie: waiting.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon BEHIND her (silver-gold rim)
- **Colour:** COLDER AND DEEPER MOONLIGHT each shot (22-30), the darkest frame the kill (29) with one hard silver moon rim; blood flat cartoon red, feathers gold (bake mood `lc_night_cold`)
- **Big poses (own drawings):** Goldie close, waiting; Goldie tilt
- **Drawings:** NEW camera GOLDIE_CLOSE; NEW Goldie close + tilt (2)
- **Actors at the cut:** goldie = close_34FR_up
- **Swap drawings on beats:** goldie -> tilt_wait (f2640)
- **Clear of band:** Head y 520-860; the band holds her shaded chest.

### Shot 31  (1.38 s, frames 2943-3025)  FERN_LOW: ground level in the ferns at the forest edge, the lizard crawling toward the lens in his PRIVATE gait, belly low, the dead daisy chain round his neck brushing the fronds

- **Idea:** 'Then he crawled off': the hero is gone; the low PRIVATE gait, tail swinging, the dead daisy chain still round his neck, a fern brushing it.
- **Who / view:** Ground level among ferns: the lizard crawls toward us, three-quarter front-left, belly on the ground, legs sprawled (the near front foot planted, five claws), head low and level, lids half, the DEAD daisy chain (brown, limp, petals gone) round his neck; fern fronds in the foreground at both edges; the step drawing on 'crawled': the next stride, the fern bending over the garland.
- **Place:** P2 forest (FERN_LOW, green shade). **Size / angle:** close: head and chest 600 px; low (ground level).
- **Bands:** top: Green forest shade, fig roots, a shaft of cold dawn light (y 210-560). | middle: His head x 520, y 760. | bottom: Ferns and leaf litter to the bottom; the band holds dark ferns.
- **Faces:** lizard: PRIVATE, cold.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; a cold dawn shaft BEHIND him through the canopy (green-gold rim on the spine), deep green shade
- **Colour:** GREEN FOREST SHADE with one shaft of cold dawn (31-32), then a COOL CLEAR MORNING at the new bend (33-34) (bake mood `lc_forest`)
- **Big poses (own drawings):** lizard crawling toward the lens, PRIVATE gait (2 strides)
- **Drawings:** NEW RiverWorld forest cameras (FERN_LOW); NEW lizard crawl stride a + b (front three-quarter, low); NEW the dead garland
- **Actors at the cut:** lizard = crawl_stride_a
- **Swap drawings on beats:** lizard -> crawl_stride_b (f2980)
- **Clear of band:** Head y 600-920; the band holds dark ferns.

### Shot 32  (1.23 s, frames 3026-3099)  ROOTS_HIGH: high over a fig tree's roots, the lizard's whole body crossing the frame in a diagonal through a shaft of cold light, tail last

- **Idea:** 'the forest': seen from above, the long body winds between fig roots and out of the light, tail last.
- **Who / view:** From high above: fig roots like ribs, ferns, a shaft of cold light across the floor; the lizard's long body crossing on the diagonal from lower left to upper right, head turned a little toward the lens so the eye and mouth line read, the dead garland; the tail swinging (2 drawings).
- **Place:** P2 forest (ROOTS_HIGH). **Size / angle:** medium: his body 900 px long on the diagonal, head 260 px; high (top-down 60 degrees).
- **Bands:** top: His head entering the shadow (x 760, y 420). | middle: His body through the shaft of light. | bottom: The tail and roots to y 1240; the band holds dark roots.
- **Faces:** lizard: cold.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the cold shaft of light BEHIND the canopy (a rim along the spine where it crosses), green shade
- **Colour:** GREEN FOREST SHADE with one shaft of cold dawn (31-32), then a COOL CLEAR MORNING at the new bend (33-34) (bake mood `lc_forest`)
- **Big poses (own drawings):** lizard from high, crawling between roots
- **Drawings:** NEW camera ROOTS_HIGH (fig roots); NEW lizard crawl from top (tail swing 2)
- **Actors at the cut:** lizard = crawl_top
- **Clear of band:** Head y 360-520; body y 400-1200; the band holds dark roots.

## Batch C: Artist C - the new bend (33-34, 44-52: the new flock, the new pile on A's NR_CAM 47 and 50, the run and the chin tuck) and the people (35-43: the street, the home, the office, the building in cast_C.py)

**Sets:** Builds cast_C.py: THE STREET (WALL_TWO, WALL_SHADOW, STREET_WALK, UMBRELLA, FACE_UMBRELLA, STREET_SHADOW), THE HOME (HOME), THE OFFICE (OFFICE), THE BUILDING (BUILDING); renders A's forest and site 'new' read-only. Starts with the people places (35-43) while A builds the forest and the new bend.

**Cast and props to build:** poses A's lizard and new flock in the forest and the new bend, and A's people in C's own street, home, office and building: shots 31-46, 48, 49, 51.

### Shot 33  (1.25 s, frames 3100-3174)  NEW_ARRIVE: a new river bend in cool morning light, eye level from the bank: the NEW ROCK with the lizard settled on it in his PUBLIC pose (the rock-sit drawing of 8), a new flock pecking on the bank; on 'next' one new hen looks up at him and fluffs, admiring

- **Idea:** 'waited for the next': a new bend, a new flock, a new rock, and the same pose: the hero is back on duty. One new hen looks up and fluffs her feathers, admiring.
- **Who / view:** Eye level on a new bank: a second bend of a slow brown river, a new bamboo hen house beyond, THE NEW ROCK (rounder, a little smaller), the lizard on it in the PUBLIC rock-sit pose (the same drawing as 8, seen from the front), chin up, the dead garland; a new flock pecking on the bank around it; the admire drawing on 'next': the SPECKLED GREY HEN with a white crest near the lens looks up at him and fluffs her feathers.
- **Place:** P3 new bend (NEW_ARRIVE, cool morning). **Size / angle:** medium: his head and chest 500 px; the new hen 300 px; eye (bank level).
- **Bands:** top: The new hen house and bamboo (y 210-560). | middle: His head x 600, y 700; the new hen x 300, y 980. | bottom: The bank and pecking hens to y 1240; the band holds shaded bank.
- **Faces:** lizard: PUBLIC; new hen: admiring.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the cool morning sun BEHIND the new rock (pale gold rim), blue river bounce
- **Colour:** GREEN FOREST SHADE with one shaft of cold dawn (31-32), then a COOL CLEAR MORNING at the new bend (33-34) (bake mood `lc_newmorning`)
- **Big poses (own drawings):** lizard on the new rock, PUBLIC, front three-quarter (rock-sit); new speckled grey hen pecking + admiring (2)
- **Drawings:** NEW RiverWorld site 'new' (the new bend, the new rock, the new hen house) + camera NEW_ARRIVE; NEW lizard rock_sit_public seen from the front; NEW speckled grey hen (peck + admire); NEW the new flock pecking
- **Actors at the cut:** lizard = rock_sit_public_front; newhen = peck; newflock = peck_bank
- **Swap drawings on beats:** newhen -> admire_fluff (f3150)
- **Clear of band:** Head y 560-860; hen y 860-1150; the band holds shaded bank.

### Shot 34  (1.93 s, frames 3175-3290)  SCAN: a three-quarter close of the lizard on the new rock looking out over the river like a lifeguard; on 'drowning' his head turns slowly left across the water, holds, then slowly right; the admiring hen at the lower left looking up at him

- **Idea:** The predator punches in: he scans the water like a lifeguard for the next one to 'save'. The admiring hen at his feet looks up at him. Hold into the tonal turn.
- **Who / view:** Slightly low: the lizard's head and chest on the new rock, three-quarter front-right, chin up, PUBLIC, eyes on the water; the scan drawings: head turned left across the water (4 drawings on threes), hold, then right (4 drawings); the SPECKLED GREY HEN in the lower left, three-quarter from behind with her cheek and eye showing, looking up at him (this composition is the match cut into 35).
- **Place:** P3 new bend (SCAN, cool morning). **Size / angle:** close: head and chest 590 px; the hen 280 px; slightly low.
- **Bands:** top: The river and the far bank (y 210-560). | middle: His eye x 600, y 700. | bottom: The hen (x 300, y 1080) and the rock to y 1240; the band holds the rock in shade.
- **Faces:** lizard: dutiful (PUBLIC); hen: admiring.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the morning sun BEHIND him over the river (pale gold rim), cool fill
- **Colour:** GREEN FOREST SHADE with one shaft of cold dawn (31-32), then a COOL CLEAR MORNING at the new bend (33-34) (bake mood `lc_newmorning`)
- **Big poses (own drawings):** lizard close on the new rock, scan centre / left / right (9); speckled grey hen three-quarter back with cheek, looking up
- **Drawings:** NEW camera SCAN; NEW lizard scan drawings (centre + 4 left + 4 right); NEW speckled grey hen OTS look-up
- **Actors at the cut:** lizard = scan_centre; newhen = ots_look_up
- **Swap drawings on beats:** lizard -> scan_left (f3191); lizard -> scan_right (f3225)
- **Clear of band:** Head y 540-860; the hen y 980-1200; the band holds the rock in shade.

### Shot 35  (2.18 s, frames 3291-3421)  WALL_TWO (MATCH CUT from 34): a dusk street seen from across the pavement: THE PROTECTOR sits on a low garden wall upper right (where the lizard sat on the rock), YOU stands lower left looking up at him (where the admiring hen was), the same eyeline as 34

- **Idea:** The match cut says 'this is you' without a word: the admiring hen becomes a person looking up at a kind person on a wall. On 'name' the street lamp behind him comes on.
- **Who / view:** From across a quiet pavement at dusk: a low brick garden wall with a hedge behind, a terraced house wall beyond; THE PROTECTOR sits on the wall at the upper right, three-quarter front-left, ball hands on his knees, kind face looking down; YOU stands at the lower left, three-quarter from behind with her cheek, eye and a small smile in view, looking up at him (the eyeline of 34). The lamp drawing: the street lamp behind the wall lit, a warm pool on the pavement.
- **Place:** P4 street (WALL_TWO, dusk). **Size / angle:** medium-wide two: the protector waist-up 300 px wide upper right, YOU waist-up 260 px lower left; eye (across the pavement).
- **Bands:** top: The house wall and the dusk sky (y 210-560). | middle: Protector's face x 700, y 640; YOU's face x 320, y 880. | bottom: The pavement and the wall's base to y 1240; the band holds the dark pavement.
- **Faces:** protector: kind; YOU: trusting.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the dusk sky BEHIND the house and the lamp BEHIND the wall (rims), cool blue fill
- **Colour:** NIGHT STREET: deep blue with ONE warm lamp behind each pair (35-40), a lit window (41), a cool office (42), a building lit from below at dusk (43) (bake mood `lc_people_night`)
- **Big poses (own drawings):** protector sitting on a low wall, three-quarter front-left; YOU standing, three-quarter back with cheek, looking up
- **Drawings:** NEW THE STREET set (C: wall, hedge, house wall, lamp, pavement) + camera WALL_TWO; NEW protector wall-sit; NEW YOU stand look-up (three-quarter back with cheek)
- **Actors at the cut:** protector = wall_sit_34FL; you = stand_look_up_34BR
- **Clear of band:** Protector y 520-900; YOU y 760-1150; the band holds the dark pavement.

### Shot 36  (2.00 s, frames 3422-3541)  WALL_SHADOW: the reverse, from the lamp's side: the lit house wall fills the top two-thirds; THE PROTECTOR and YOU in the middle band, waist-up; on the wall behind them his shadow is the lizard's silhouette, huge

- **Idea:** 'Betrayal blindness': what she sees is his kind face; what is behind him, on the wall, is the lizard. On 'blindness' she closes her eyes contentedly and leans her head on his arm, her back to the wall.
- **Who / view:** From the lamp's side: the house wall lit warm, and across it, cast by the protector, the LIZARD_SHADOW: the monitor's head, long neck, sprawled front leg and a curve of tail in flat dark blue-black, sharp-edged, rising from his shoulders to the top of the frame; in the middle band THE PROTECTOR sits on the wall, three-quarter front-right, kind face, and YOU stands beside him three-quarter front-left looking up at his face; the lean drawing: her eyes closed, head resting on his arm, content.
- **Place:** P4 street (WALL_SHADOW, night). **Size / angle:** medium-wide: the pair waist-up 340 px; the shadow 760 px; slightly low.
- **Bands:** top: The lizard shadow's head and neck on the wall (y 210-760). | middle: The pair: protector's face x 640, y 900; YOU's face x 380, y 960. | bottom: The shadow's body and the dark hedge base to the bottom; the band y 1290-1440 holds the DARK shadow and hedge.
- **Faces:** protector: kind; YOU: content, then eyes closed (trust).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon BEHIND the house (cool rims on the roof), the street lamp low at the left casting the shadow on the wall
- **Colour:** NIGHT STREET: deep blue with ONE warm lamp behind each pair (35-40), a lit window (41), a cool office (42), a building lit from below at dusk (43) (bake mood `lc_people_night`)
- **Overlays:** source_tag 'Freyd, 1996'
- **Big poses (own drawings):** protector seated, three-quarter front-right; YOU looking up at him, three-quarter front-left; YOU leaning, eyes closed; LIZARD_SHADOW on a wall
- **Drawings:** NEW camera WALL_SHADOW (the street's lamp side); NEW LIZARD_SHADOW silhouette (lizard_cast, A); NEW protector + YOU from this side + the lean (3)
- **Actors at the cut:** protector = wall_sit_34FR; you = stand_look_up_34FL; shadow = lizard_shadow_wall
- **Swap drawings on beats:** you -> lean_eyes_closed (f3463)
- **Clear of band:** Faces y 820-1040; the band y 1290-1440 holds the DARK lizard shadow and the hedge (luma under 90, r - b <= 10) behind the red BETRAYAL / BLINDNESS.

### Shot 37  (1.13 s, frames 3542-3609)  STREET_WALK: across a wet night street, the pair walking along the far pavement under street lamps, YOU holding his sleeve with one ball hand

- **Idea:** 'When we depend on someone': she walks holding his sleeve; he walks a half step ahead, sure and calm.
- **Who / view:** Across a wet street at night: the pair on the far pavement, three-quarter front-left, walking; THE PROTECTOR a half step ahead, kind face forward; YOU beside him, one ball hand on his cardigan sleeve, looking up at him; lamps in a row receding; wet reflections on the road in front of them (lamp streaks, puddle rings).
- **Place:** P4 street (STREET_WALK, night, first rain). **Size / angle:** medium-wide: the pair waist-up 380 px; eye (across the street).
- **Bands:** top: House fronts and lit windows (y 210-560). | middle: Faces y 700-800. | bottom: The wet road with lamp reflections to the bottom; the band holds dark wet road.
- **Faces:** YOU: reliant; protector: calm.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the street lamps BEHIND them (rims), cool rain light
- **Colour:** NIGHT STREET: deep blue with ONE warm lamp behind each pair (35-40), a lit window (41), a cool office (42), a building lit from below at dusk (43) (bake mood `lc_people_rain`)
- **Overlays:** source_tag 'Freyd & Birrell, 2013'
- **Big poses (own drawings):** the pair walking, she holds his sleeve
- **Drawings:** NEW camera STREET_WALK (wet road, lamps); NEW the pair walking (cycle 2)
- **Actors at the cut:** protector = walk_34FL; you = walk_hold_sleeve_34FL
- **Clear of band:** Faces y 680-820; hands y 860-960; the band holds dark wet road.

### Shot 38  (1.32 s, frames 3610-3688)  UMBRELLA: a medium two-shot from slightly above, rain falling; he holds an umbrella over her; on 'safe' she tucks closer under it, smiling up

- **Idea:** 'to keep us safe': the umbrella over her, the rain on it; she tucks in closer and smiles up at him.
- **Who / view:** From slightly above: a dark umbrella held by THE PROTECTOR over both, rain streaks and drops bouncing off its rim (drawn), his kind face looking down at her; YOU three-quarter front looking up; the tuck drawing: she steps closer under the umbrella, shoulders up, smiling.
- **Place:** P4 street (UMBRELLA, rain). **Size / angle:** medium: the umbrella 520 px, the pair chest-up; high (slightly above).
- **Bands:** top: The umbrella dome and the rain (y 210-620). | middle: Faces: protector x 620, y 720; YOU x 400, y 800. | bottom: Their coats and the wet pavement to y 1240; the band holds the dark wet pavement.
- **Faces:** YOU: safe, smiling; protector: kind.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; a street lamp BEHIND the umbrella (a warm rim on its edge), cool rain fill
- **Colour:** NIGHT STREET: deep blue with ONE warm lamp behind each pair (35-40), a lit window (41), a cool office (42), a building lit from below at dusk (43) (bake mood `lc_people_rain`)
- **Overlays:** source_tag 'Freyd & Birrell, 2013'
- **Big poses (own drawings):** protector holding an umbrella over YOU, from slightly above; YOU tucked closer
- **Drawings:** NEW camera UMBRELLA; NEW the umbrella (prop); NEW the pair under the umbrella + tuck (2); NEW rain streaks and drop bounces
- **Actors at the cut:** protector = umbrella_hold; you = under_umbrella
- **Swap drawings on beats:** you -> tuck_smile (f3638)
- **Clear of band:** Faces y 640-880; the band holds dark wet pavement.

### Shot 39  (1.60 s, frames 3689-3784)  FACE_UMBRELLA: a medium-close of YOU under the umbrella, looking up and off frame at his face; behind her, on the lit wet wall, the lizard shadow's tail slides past on 'see'; she does not turn

- **Idea:** 'we often can't see': her eyes are on his kind face; behind her, on the wall, the lizard's tail slides past. She never turns.
- **Who / view:** YOU chest-up under the dark umbrella's rim, three-quarter front-right, golden sweater, black collar, eyes up to the right (his face, off frame), a soft smile; behind her a lit wall with rain streaks; the tail drawing: the LIZARD_SHADOW's tail curving across the wall behind her head.
- **Place:** P4 street (FACE_UMBRELLA, rain). **Size / angle:** medium-close: YOU chest-up 450 px; eye.
- **Bands:** top: The umbrella rim and rain (y 210-420). | middle: Her eyes x 520, y 640; the wall behind. | bottom: Her sweater to y 1240; the band holds her dark collar and the shaded umbrella handle side (dark).
- **Faces:** YOU: trusting.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp BEHIND her (a warm rim on her head and the umbrella), cool fill
- **Colour:** NIGHT STREET: deep blue with ONE warm lamp behind each pair (35-40), a lit window (41), a cool office (42), a building lit from below at dusk (43) (bake mood `lc_people_rain`)
- **Overlays:** source_tag 'Freyd & Birrell, 2013'
- **Big poses (own drawings):** YOU close under the umbrella, three-quarter front-right
- **Drawings:** NEW camera FACE_UMBRELLA; NEW YOU close under the umbrella; NEW LIZARD_SHADOW tail drawing
- **Actors at the cut:** you = umbrella_close_34FR; shadow = none
- **Swap drawings on beats:** shadow -> tail_on_wall (f3734)
- **Clear of band:** Face y 480-820; the band holds her dark collar and shade.

### Shot 40  (1.53 s, frames 3785-3876)  STREET_SHADOW: high across the wet street: the pair under the umbrella in a lamp's pool; on the wet pavement their long shadows, and his is the lizard; on 'hurting' its head lowers over her shadow

- **Idea:** 'the one hurting us': on the wet pavement, the lizard-shaped shadow lowers its head over her shadow, while above, under the umbrella, she smiles at him.
- **Who / view:** From high across the street: the pair under the umbrella in the lamp's pool, faces visible (her smile up at him, his kind look down); on the wet pavement in front of them their two long shadows stretch toward us: hers a small person, his the LIZARD_SHADOW; the lower drawing: the lizard shadow's head lowered over her shadow's head (no jaws closing).
- **Place:** P4 street (STREET_SHADOW, rain). **Size / angle:** medium-wide from high: the pair 320 px; the shadows 700 px across the pavement; high (from a first-floor window across the street).
- **Bands:** top: The pair under the umbrella in the lamp pool (y 260-720). | middle: The shadows on the wet pavement (y 760-1200). | bottom: Wet road and reflections; the band holds dark wet road.
- **Faces:** YOU: happy; protector: kind.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the street lamp BEHIND the pair (their shadows cast toward us), cool rain fill
- **Colour:** NIGHT STREET: deep blue with ONE warm lamp behind each pair (35-40), a lit window (41), a cool office (42), a building lit from below at dusk (43) (bake mood `lc_people_rain`)
- **Overlays:** source_tag 'Freyd & Birrell, 2013'
- **Big poses (own drawings):** the pair under the umbrella from high; LIZARD_SHADOW on the ground + lowered (2)
- **Drawings:** NEW camera STREET_SHADOW; NEW the pair from high; NEW LIZARD_SHADOW on the ground + head lowered (2)
- **Actors at the cut:** protector = umbrella_high_view; you = umbrella_high_view; shadow = lizard_shadow_ground
- **Swap drawings on beats:** shadow -> lizard_shadow_lower (f3803)
- **Clear of band:** The pair y 300-700; shadows y 760-1220; the band holds dark wet road.

### Shot 41  (1.38 s, frames 3877-3959)  HOME: a front door and one lit curtained window at night, from across the street; YOU at the window, face at the glass looking up at someone beside her; on 'homes' a lamp inside comes on and the lizard's shadow lands on the curtain beside her

- **Idea:** 'in homes': an ordinary lit window; YOU's face at the glass; on 'homes' the lamp inside comes on and the shadow on the curtain is the lizard.
- **Who / view:** Across a dark street: a plain front door with a step and a lit window beside it, a pale curtain half drawn; YOU chest-up behind the glass, three-quarter front-left, looking up and to the right at someone off the curtain; the lamp drawing: the room's lamp on, and on the curtain beside her the LIZARD_SHADOW's head and neck.
- **Place:** P5 a home (night). **Size / angle:** medium-wide: the window 620 px; YOU chest-up 320 px; eye (across the street).
- **Bands:** top: The roof edge and a dark sky (y 210-460). | middle: The window, YOU's face x 420, y 760; the shadow x 700, y 700. | bottom: The door step and dark garden to y 1240; the band holds the dark garden.
- **Faces:** YOU: ordinary, trusting.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp inside BEHIND the curtain (the warm window), cool night outside
- **Colour:** NIGHT STREET: deep blue with ONE warm lamp behind each pair (35-40), a lit window (41), a cool office (42), a building lit from below at dusk (43) (bake mood `lc_window`)
- **Overlays:** source_tag 'Smith & Freyd, 2014'
- **Big poses (own drawings):** YOU at a window, three-quarter front-left
- **Drawings:** NEW HOME set (door, lit curtained window) + camera; NEW YOU at the window; NEW LIZARD_SHADOW on a curtain
- **Actors at the cut:** you = window_34FL; shadow = none
- **Swap drawings on beats:** shadow -> lizard_shadow_curtain (f3907)
- **Clear of band:** Face y 680-860; the band holds the dark garden.

### Shot 42  (1.15 s, frames 3960-4028)  OFFICE: a frosted-glass office door from the corridor, a blank lanyard hanging on its handle; through the door's clear strip, YOU at a desk looking up; on the frosted glass the lizard's shadow

- **Idea:** 'in offices': the same shape behind a different door: a frosted office door, YOU at the desk behind it looking up, the lizard's shadow on the glass.
- **Who / view:** From the corridor: a frosted-glass door with a vertical clear strip; a blank lanyard card on its handle (no words); through the clear strip YOU at a desk, chest-up, three-quarter front-right, looking up; on the frosted glass the LIZARD_SHADOW's head and shoulders, cast from inside, soft-edged.
- **Place:** P6 an office (cool). **Size / angle:** medium: the door 700 px; YOU chest-up 340 px through the strip; eye (corridor).
- **Bands:** top: The corridor ceiling lights (y 210-420). | middle: YOU's face x 460, y 720; the shadow x 640, y 620. | bottom: The door's lower panel and the corridor floor to y 1240; the band holds the dark lower door panel.
- **Faces:** YOU: attentive, trusting.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the office light BEHIND the frosted glass (the glow and the shadow), cool corridor
- **Colour:** NIGHT STREET: deep blue with ONE warm lamp behind each pair (35-40), a lit window (41), a cool office (42), a building lit from below at dusk (43) (bake mood `lc_office`)
- **Overlays:** source_tag 'Smith & Freyd, 2014'
- **Big poses (own drawings):** YOU at a desk seen through a clear strip
- **Drawings:** NEW OFFICE door set + camera; NEW YOU at the desk (through glass); NEW LIZARD_SHADOW on frosted glass
- **Actors at the cut:** you = desk_look_up_34FR; shadow = lizard_shadow_frosted
- **Clear of band:** Face y 640-820; the band holds the dark lower door panel.

### Shot 43  (1.95 s, frames 4029-4145)  BUILDING: a plain columned building at dusk, no flag, no emblem, no words, from low across a square; small ball-head people on the steps looking up; on 'countries' the lights below come on and the lizard's shadow stretches up the columns

- **Idea:** 'even in whole countries': a generic seat of power, faceless; on 'countries' floodlights come on from below and the lizard's shadow climbs its front, over the small people looking up.
- **Who / view:** From low across an empty square at dusk: a plain stone building with six columns and wide steps, NO FLAG, no emblem, no words, no statue; small ball-head people standing on the steps, faces turned up to the building; the lights drawing: floodlights in the steps come on and the LIZARD_SHADOW stretches up across the columns and the pediment.
- **Place:** P7 a plain columned building (dusk). **Size / angle:** wide: the building 1000 px; people 60-90 px; low (across the square).
- **Bands:** top: The pediment and the dusk sky (y 210-560). | middle: The columns and the climbing shadow (y 560-1050). | bottom: The steps with the small people (y 1050-1240); the square below; the band holds the dark square.
- **Faces:** the people: looking up, trusting.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the dusk sky BEHIND the building (a cool rim on the pediment), then floodlights from below
- **Colour:** NIGHT STREET: deep blue with ONE warm lamp behind each pair (35-40), a lit window (41), a cool office (42), a building lit from below at dusk (43) (bake mood `lc_building`)
- **Big poses (own drawings):** the columned building from low; small people on the steps looking up
- **Drawings:** NEW BUILDING set + camera; NEW small people on the steps (8-12); NEW LIZARD_SHADOW climbing a building
- **Actors at the cut:** crowd = steps_look_up; shadow = none
- **Swap drawings on beats:** shadow -> lizard_shadow_building (f4067)
- **Clear of band:** Building y 210-1050; people y 1050-1200; the band holds the dark square.

### Shot 44  (1.73 s, frames 4146-4249)  STILL_LOW: low at the foot of the new rock at dusk, the lizard lying still on top, PUBLIC, a new fresh daisy chain round his neck; the new flock pecking close around the rock, unafraid; on 'fight' one slow blink

- **Idea:** 'They don't need to fight you': he never moves. The new flock pecks right up to his claws; the menace is the stillness. One slow blink.
- **Who / view:** Low at the foot of the new rock at dusk: the lizard lying flat along its top, three-quarter front-right, PUBLIC face, a NEW FRESH daisy chain round his neck (the new flock's gift); new hens pecking around the rock's foot, one right by his front claws; the blink drawing: lids closed (3 f), then open.
- **Place:** P3 new bend (STILL_LOW, dusk). **Size / angle:** medium: head and chest 560 px; hens 200-260 px around the rock; low.
- **Bands:** top: The violet-orange dusk sky and bamboo (y 210-520). | middle: His eye x 600, y 700. | bottom: Hens pecking at the rock's foot (y 960-1230); the band holds the shaded bank.
- **Faces:** lizard: kind (PUBLIC), still; hens: unafraid.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the dusk sky BEHIND the new rock (a violet-orange rim on his spine), cool shade in front
- **Colour:** NEW BEND DUSK (44-45: violet-orange sky behind, cool shade in front) -> NIGHT (46-49: blue moon) -> BLUE HOUR before dawn (50-55: cold blue, one pale band on the horizon), never a warm sunset under ROCK (bake mood `lc_new_dusk`)
- **Big poses (own drawings):** lizard lying still on the new rock, PUBLIC, from low; new flock pecking round the rock
- **Drawings:** NEW camera STILL_LOW + light state dusk (new site); NEW lizard rock lie PUBLIC + blink (2); NEW the fresh2 daisy chain; NEW new flock pecking round the rock
- **Actors at the cut:** lizard = rock_lie_public_34FR; newflock = peck_round_rock
- **Swap drawings on beats:** lizard -> still_blink (f4198)
- **Clear of band:** Head y 560-860; hens y 960-1220; the band holds the shaded bank.

### Shot 45  (1.77 s, frames 4250-4355)  ROOST_FOOT: high over the new rock at late dusk: the new flock settles to roost around its foot; on 'believe' one hen tucks in against his tail to sleep

- **Idea:** 'They only need you to believe': the flock beds down around the rock as if it were the safest place on the bank; one hen tucks in against his tail.
- **Who / view:** From high: the new rock with the lizard along it, head turned toward the lens so the eye reads, the fresh2 garland; the new flock settling in a ring round the rock's foot, fluffing; the tuck drawing: one red-brown hen pressed against his tail, eyes closed.
- **Place:** P3 new bend (ROOST_FOOT, late dusk). **Size / angle:** medium from high: his body 700 px on the rock; hens 160-220 px; high (looking down 45 degrees).
- **Bands:** top: The far bank and the hen house (y 210-460). | middle: His head x 620, y 620; the ring of hens y 760-1150. | bottom: Hens at the rock's foot to y 1230; the band holds the dark bank.
- **Faces:** lizard: kind; the tucked hen: trusting.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the last dusk light BEHIND the far bank (rims), blue shade
- **Colour:** NEW BEND DUSK (44-45: violet-orange sky behind, cool shade in front) -> NIGHT (46-49: blue moon) -> BLUE HOUR before dawn (50-55: cold blue, one pale band on the horizon), never a warm sunset under ROCK (bake mood `lc_new_dusk`)
- **Big poses (own drawings):** lizard on the rock from high; the ring of hens roosting + the tuck
- **Drawings:** NEW camera ROOST_FOOT; NEW lizard on the rock seen from high; NEW new flock ring roost + tuck (2)
- **Actors at the cut:** lizard = rock_lie_top_view; newflock = ring_roost
- **Swap drawings on beats:** newflock -> ring_roost_tuck (f4312)
- **Clear of band:** Head y 540-720; hens y 760-1230; the band holds the dark bank.

### Shot 46  (1.42 s, frames 4356-4440)  MOON_GUARD: low under the new rock at night, the lizard sitting up chin high against the moon like a guardian, the flock asleep round his feet

- **Idea:** 'protecting you': the image they believe: a dark guardian against the moon, chin up, the flock asleep at his feet.
- **Who / view:** Low under the rock: the lizard in the rock-sit PUBLIC pose (the drawing of 8 and 33 from this camera), chin up, dark against a big moon with a silver rim, the fresh2 garland; the sleeping new flock in a dark heap round the rock's base, heads tucked.
- **Place:** P3 new bend (MOON_GUARD, night). **Size / angle:** medium: head and chest 540 px; low.
- **Bands:** top: The moon and his head (y 210-700). | middle: His chest and the rock (y 700-1100). | bottom: The sleeping flock and the rock's base in DARK blue shadow to the bottom; the band y 1290-1440 holds the dark rock base and sleeping shapes.
- **Faces:** lizard: kind, watchful; hens: asleep.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon BEHIND him (a silver rim), deep blue night (mean >= 30)
- **Colour:** NEW BEND DUSK (44-45: violet-orange sky behind, cool shade in front) -> NIGHT (46-49: blue moon) -> BLUE HOUR before dawn (50-55: cold blue, one pale band on the horizon), never a warm sunset under ROCK (bake mood `lc_new_night`)
- **Big poses (own drawings):** lizard rock-sit PUBLIC from low against the moon; the new flock asleep heap
- **Drawings:** NEW camera MOON_GUARD + light state night (new site); NEW lizard rock-sit from low; NEW new flock asleep heap
- **Actors at the cut:** lizard = rock_sit_public_low; newflock = asleep_heap
- **Clear of band:** Head y 300-640; the band y 1290-1440 holds the DARK cool rock base and sleeping shapes behind the red PROTECTING (luma under 90, r - b <= 10).

### Shot 47  (1.75 s, frames 4441-4545)  NR_CAM, the NEW rock's back (river side), the same height and composition as R_CAM at the new bend: the new rock big in the lower middle, its hollow on our side, the lizard on top three-quarter back with his head in profile, the new flock and the new bamboo hen house behind; night: on 'safety' a feather drifts down into the NEW hollow, the first of a new pile

- **Idea:** 'your safety': the back of the new rock, the honest side again; on 'safety' a feather drifts down into the new hollow. The pile starts over.
- **Who / view:** NR_CAM, the NEW rock's back (river side), the same height and composition as R_CAM at the new bend: the new rock big in the lower middle, its hollow on our side, the lizard on top three-quarter back with his head in profile, the new flock and the new bamboo hen house behind. Night: the new hollow empty at the cut; on the beat ONE red-brown feather drifts down on a drawn path and lands in it.
- **Place:** P3 new bend (NR_CAM, night). **Size / angle:** as 8 (at the new rock); low (NR_CAM).
- **Bands:** top: The new flock behind, asleep, and the moon (y 210-640). | middle: The lizard on the new rock (y 560-1230). | bottom: The new hollow (front-left above y 1230); the band holds dark wet stones.
- **Faces:** lizard: content, PUBLIC (to the flock).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon BEHIND the new flock (rims), blue night
- **Colour:** NEW BEND DUSK (44-45: violet-orange sky behind, cool shade in front) -> NIGHT (46-49: blue moon) -> BLUE HOUR before dawn (50-55: cold blue, one pale band on the horizon), never a warm sunset under ROCK (bake mood `lc_new_night`)
- **Overlays:** source_tag 'Stark, 2007'
- **Big poses (own drawings):** REUSE rock_sit_public from NR_CAM
- **Drawings:** NEW camera NR_CAM (the new rock's back) + night; NEW the new rock back + new hollow (new_pile 0-1); NEW falling feather path
- **Actors at the cut:** lizard = rock_sit_public; newflock = behind_asleep; newrock = back_newpile0
- **Swap drawings on beats:** newrock -> back_newpile1 (f4506)
- **Clear of band:** As 8: rock y 740-1230, the new hollow y 1080-1230; the band y 1290-1440 holds dark wet stones.

### Shot 48  (0.97 s, frames 4546-4603)  GATE: eye level at the new bamboo hen house: its woven gate ajar, a hen's face looking out through a gap; on 'freedom' the gate swings shut on its own and the latch drops

- **Idea:** 'your freedom': the gate swings shut by itself with the hens inside; one hen's face behind the woven gaps.
- **Who / view:** Eye level: the new bamboo-and-thatch hen house on short stilts, its plank ramp, the woven gate ajar; a hen's face (white crest, speckled grey) looking out through the gap; the shut drawing: the gate closed, the wooden latch dropped, her face now behind the woven gaps.
- **Place:** P3 new bend (GATE, night). **Size / angle:** medium: the gate 700 px; the hen's head 300 px; eye (hen height).
- **Bands:** top: The thatch eave (y 210-460). | middle: The gate and her face x 540, y 760. | bottom: The ramp and the ground to y 1240; the band holds the dark ground under the stilts.
- **Faces:** hen: unaware.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon BEHIND the hen house (a rim on the thatch), cool fill
- **Colour:** NEW BEND DUSK (44-45: violet-orange sky behind, cool shade in front) -> NIGHT (46-49: blue moon) -> BLUE HOUR before dawn (50-55: cold blue, one pale band on the horizon), never a warm sunset under ROCK (bake mood `lc_new_night`)
- **Overlays:** source_tag 'Stark, 2007'
- **Big poses (own drawings):** the gate ajar with a hen's face; the gate shut
- **Drawings:** NEW camera GATE; NEW the new hen house gate (ajar, swinging, shut: 3); NEW speckled grey hen behind the gate
- **Actors at the cut:** gate = ajar; newhen = gate_peek
- **Swap drawings on beats:** gate -> shut (f4564)
- **Clear of band:** Face y 660-880; the band holds the dark ground under the stilts.

### Shot 49  (1.58 s, frames 4604-4698)  REFLECT: low at the river's edge at night: a hen drinking, her reflection in the still water below her; on 'self-worth' ripples break the reflection and it is gone while she still drinks

- **Idea:** 'your self-worth': a hen drinks; her reflection in the water breaks up and is gone, and she does not notice.
- **Who / view:** Low at the waterline: a red-brown hen in profile drinking at the river edge, the moonlit water below her holding her clear reflection; the break drawings: ripples spread through the reflection (latched drawing 1), then the water shows only the moon's streak and no hen (latched drawing 2) while she still drinks.
- **Place:** P3 new bend (REFLECT, night). **Size / angle:** close: the hen 420 px; the reflection 420 px; low (the waterline).
- **Bands:** top: Reeds and the moonlit far bank (y 210-560). | middle: The hen x 520, y 760. | bottom: The water and the reflection (y 900-1240); the band holds dark river water.
- **Faces:** hen: unaware.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon BEHIND the hen (a rim), its streak on the water
- **Colour:** NEW BEND DUSK (44-45: violet-orange sky behind, cool shade in front) -> NIGHT (46-49: blue moon) -> BLUE HOUR before dawn (50-55: cold blue, one pale band on the horizon), never a warm sunset under ROCK (bake mood `lc_new_night`)
- **Overlays:** source_tag 'Stark, 2007'
- **Big poses (own drawings):** a hen drinking in profile with her reflection
- **Drawings:** NEW camera REFLECT; NEW red-brown hen drinking (profile); NEW reflection clear / broken / gone (3)
- **Actors at the cut:** newhen2 = drink_profile; reflection = clear
- **Swap drawings on beats:** reflection -> gone (f4633)
- **Clear of band:** Hen y 640-900; the band holds dark river water.

### Shot 50  (1.58 s, frames 4699-4793)  NR_CAM, the NEW rock's back (river side), the same height and composition as R_CAM at the new bend: the new rock big in the lower middle, its hollow on our side, the lizard on top three-quarter back with his head in profile, the new flock and the new bamboo hen house behind; blue hour: the new flock on its log all facing the river (and the lens), nobody looking at the rock

- **Idea:** 'and nobody looks at them': the new flock faces the river, waiting for the next rescue; nobody looks at the rock. On 'looks' the lizard's eye opens and slides over them.
- **Who / view:** NR_CAM, the NEW rock's back (river side), the same height and composition as R_CAM at the new bend: the new rock big in the lower middle, its hollow on our side, the lizard on top three-quarter back with his head in profile, the new flock and the new bamboo hen house behind. Blue hour: the new flock on its log facing the river and the lens, eyes on the water, none on the rock; the new pile in the hollow (two feathers); the eye drawing: the lizard's eye opens and slides across the flock.
- **Place:** P3 new bend (NR_CAM, blue hour). **Size / angle:** as 47; low (NR_CAM).
- **Bands:** top: The new flock facing us, the pale band of the horizon (y 210-640). | middle: The lizard on the new rock. | bottom: The new pile (two feathers); the band holds dark wet stones.
- **Faces:** hens: waiting for the river; lizard: watchful.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the blue pre-dawn sky BEHIND the flock (cool rims), no sun
- **Colour:** NEW BEND DUSK (44-45: violet-orange sky behind, cool shade in front) -> NIGHT (46-49: blue moon) -> BLUE HOUR before dawn (50-55: cold blue, one pale band on the horizon), never a warm sunset under ROCK (bake mood `lc_bluehour`)
- **Big poses (own drawings):** new flock on the log facing the river; lizard eye slide
- **Drawings:** NEW NR_CAM light state bluehour; NEW new flock on the log facing the river; NEW new pile stage 2; NEW lizard eye slide (rock-sit)
- **Actors at the cut:** lizard = rock_sit_public_eyes_half; newflock = log_facing_river; newrock = back_newpile2
- **Swap drawings on beats:** lizard -> eye_slide_flock (f4730)
- **Clear of band:** As 47: rock y 740-1230; the band y 1290-1440 holds dark wet stones.

### Shot 51  (0.88 s, frames 4794-4846)  REEDS_RUN: low at the reeds: a splash (a fish jumping) startles the speckled grey hen; on 'run' she runs toward the rock off frame right

- **Idea:** 'We even run to them': a splash startles a hen, and the safe place she runs to is the lizard.
- **Who / view:** Low by the reeds: a small fish leaps with a splash behind (drawn); the SPECKLED GREY HEN with the white crest startles (feathers up, eyes wide); the run drawing: wings half out, legs mid-stride, running right toward the rock off frame.
- **Place:** P3 new bend (REEDS_RUN, blue hour). **Size / angle:** close: the hen 420 px; eye (hen height).
- **Bands:** top: Reeds and the splash (y 210-600). | middle: The hen x 480, y 800. | bottom: Mud and reed stems to y 1240; the band holds dark mud.
- **Faces:** hen: startled.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the blue pre-dawn sky BEHIND the reeds (cool rims)
- **Colour:** NEW BEND DUSK (44-45: violet-orange sky behind, cool shade in front) -> NIGHT (46-49: blue moon) -> BLUE HOUR before dawn (50-55: cold blue, one pale band on the horizon), never a warm sunset under ROCK (bake mood `lc_bluehour`)
- **Big poses (own drawings):** speckled grey hen startled; speckled grey hen running
- **Drawings:** NEW camera REEDS_RUN; NEW the hen startle + run (2); NEW fish jump splash
- **Actors at the cut:** newhen = startle; splash = fish_jump
- **Swap drawings on beats:** newhen -> run_right (f4812)
- **Clear of band:** Hen y 640-1000; the band holds dark mud.

### Shot 52  (1.47 s, frames 4847-4934)  CHIN_TUCK: close at the foot of the new rock: the hen tucked in under the lizard's chin; on 'help' he lifts his head over her kindly, the rescue pose's chin-up on land

- **Idea:** 'for help': she tucks herself under his chin; he lifts his head over her, the hero's chin-up from the river, now on land.
- **Who / view:** Close at the rock: the lizard's head and chest, three-quarter front-right, PUBLIC face, fresh2 garland; the speckled grey hen pressed in under his chin, eyes closed, relieved; the lift drawing: his chin raised high over her, eyes half closed, kind (the chin-up of THE RESCUE POSE).
- **Place:** P3 new bend (CHIN_TUCK, blue hour). **Size / angle:** close: head and chest 580 px; the hen 260 px; low (the hen's height, looking up at his raised chin).
- **Bands:** top: The blue sky (y 210-460). | middle: His eye x 560, y 640; the hen x 480, y 920. | bottom: His chest and the rock to y 1240; the band holds dark rock.
- **Faces:** hen: relieved; lizard: kind.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the blue pre-dawn sky BEHIND him (a cool rim on the crest)
- **Colour:** NEW BEND DUSK (44-45: violet-orange sky behind, cool shade in front) -> NIGHT (46-49: blue moon) -> BLUE HOUR before dawn (50-55: cold blue, one pale band on the horizon), never a warm sunset under ROCK (bake mood `lc_bluehour`)
- **Big poses (own drawings):** lizard close at the rock's foot, hen tucked under his chin; chin lifted over her
- **Drawings:** NEW camera CHIN_TUCK; NEW lizard close + chin-up over the hen (2); NEW hen tucked under the chin
- **Actors at the cut:** lizard = rock_foot_close_public; newhen = tucked_under_chin
- **Swap drawings on beats:** lizard -> chin_up_over_hen (f4865)
- **Clear of band:** Head y 500-800; hen y 820-1060; the band holds dark rock.

## Questions and checks

1. Readability (lead): A tests at 270x480 before anything renders: THE RESCUE POSE (2), the pile at stages 1 (12), 7 (22) and 13 (30), Goldie's ruff in a crowd (7) and alone (24), the tongue (10), HERO in the mud (6), the frog (15), the LIZARD_SHADOW on the wall (36). Each feather 60 px+ at 1080 with a thick ink edge and a rim.
2. Face rule exceptions, each with a face: 9, 18, 26 over-the-shoulder (cheeks, eyes, combs in view); 14 the hen at the log end (the snout entering); 15, 17, 45 group shots from low or high; 24 Goldie big with the lizard small far behind; 30 the pile insert with his chin at the top edge; 35-43 people at a distance (lead); 43 the one wide; 48 a hen's face behind the gate.
3. Short shots forced by the voice: 51 (0.88 s), 9 (0.87 s), 48 (0.97 s), 14 (1.05 s), 29 (1.05 s), 42 (1.05 s), 26 (1.12 s), 37 (1.13 s), 3 (1.13 s): all over 0.8 s.
4. Red words: every red span over a named cool or dark field in 'clear' (6 HERO: the rock's cool shade on the mud; 12 MISSING: dawn-blue stones; 36 BETRAYAL / BLINDNESS: the dark lizard shadow and hedge; 46 PROTECTING: the night rock base; 54 ROCK: blue-hour rock base). Measure with shotutil.red_field on rendered frames across the whole span (luma < 90, r - b <= 10).
5. The rescue pose is used by A only (2, 19, 20, 21): one drawing, frozen after 2. If A changes it after 19-21 have rendered, A re-renders all four (friends lesson).
6. B renders A's R_CAM in 22-23 (the montage): A delivers R_CAM's light states and the pile stages 6-11 before B starts them; if A changes R_CAM after B has rendered, B re-renders 22-23 with --force.
7. C renders A's NR_CAM in 47 and 50 (the new pile on the new rock): A delivers NR_CAM, its night and blue-hour states and new_pile 1-3 before C starts them; A's own 53-54 use the same lens, so any later change to NR_CAM means C re-renders 47 and 50 with --force.

## Requests to A

### 2026-12-13 C - what shots 33-52 need from lizard_cast (C renders 33-52; places P4-P7 are done in build/cast_C.py)
C's sets are 2D painted planes at C's own cameras (cast_C.street_wall / wall_lit / rain_street / umbrella_ground / rain_wall / street_high /
home / office / building). C draws A's people and shadow onto its own Plane, so please let every figure function draw onto a given Plane at
a screen position and size, and return anchors (head x, y, r; hands; feet; full alpha mask).
1. **person(p, x, y, s, yaw, L, rd, pose, role, umbrella, **hooks)** (35-43). Poses C needs, each a separate drawing (latched, never bent):
   wall_sit (three-quarter front-left 35 and front-right 36, ball hands on knees, legs and shoes visible: he SITS on a wall top I give as y);
   stand_look_up (YOU three-quarter BACK with cheek, eye and smile showing, 35; three-quarter front-left 36); lean (YOU, eyes closed, head on
   his arm, 36 swap at 3463); walk (protector, 37) and walk_hold_sleeve (YOU's ball hand on his sleeve, 37); umbrella_hold (he holds a dark
   umbrella over both, 38, 40) and under_umbrella / tuck (YOU closer, smiling up, 38 swap at 3638); a chest-up YOU under an umbrella rim
   (39); a high view (pitch about -35) of the pair under the umbrella (40); YOU chest-up at a window looking up-right (41) and at a desk
   looking up (42); plain small figures standing on steps looking up (43, about 8, heads ~18-24 px radius, faces must read at 270x480).
   Hooks: eyes (open | closed | happy), look (x, y), mouth (smile | soft), pitch. Legs: chest-up or a visible hem with legs (friends rule).
2. **lizard_shadow(p, shape, ...)** as a FLAT silhouette I can place, scale and clip to a wall: 'wall' (head, long neck, sprawled front
   leg, a curve of tail: 36), 'tail' (tail only, sliding: 39), 'ground' + 'ground_lower' (a long shadow on pavement, head lowered over her
   shadow's head, no jaws: 40), 'head_neck' (41 curtain), 'head_shoulders' soft (42 frosted glass), 'climb' (stretched up six columns: 43).
   Returning an alpha mask (or a path) at a given anchor and height is enough; I colour, blur and clip it.
3. **RiverWorld site 'new'** cams and light states for my shots: NEW_ARRIVE + SCAN (morning), STILL_LOW (dusk), ROOST_FOOT (late_dusk),
   MOON_GUARD + GATE + REFLECT (night), NR_CAM (night with new_pile 1; bluehour with new_pile 2), REEDS_RUN + CHIN_TUCK (bluehour).
   If any of these is simpler as a C-painted plate, tell me and I will paint it in cast_C.py from your palette and your new rock.
4. **Lizard drawings:** rock_sit public front (33) and low against the moon (46); scan: head yaw steps (4 to the left, 4 back to the right,
   34); rock_lie public three-quarter front-right with a blink lid (44) and seen from high (45); eyes half / eyes slide (50, NR_CAM);
   close head-and-chest at the rock foot + chin_up over the hen (52). Garland fresh2 from 44, dead in 33-34. belly 2 in 33-34, 1 from 44.
5. **Hens:** the speckled grey new hen (white crest): peck, admire_fluff (33), ots_look_up three-quarter back with cheek and eye (34),
   startle and run_right (51), tucked_under_chin eyes closed (52), gate_peek (48); a red-brown hen drinking in profile (49) and one tucked
   against his tail asleep (45); the new flock pecking, ring roosting, asleep heap, behind asleep, on its log facing the river.
6. **gate(p, x, y, s, t)** latched drawings ajar / swinging / shut with the latch dropped (48).
Until CAST_READY, C plans and paints only its own places; nothing of C's renders with the cast.

## Choreographer requests

From the Choreographer (2026-12-13), `work/choreo/make_beats_full.py` -> `beats_full.json`. Each is a latched drawing (blend 0 the frame before, 1 on the frame given; never a partial blend). Frames are global at 60 fps and are the first frame the drawing is on screen. Some of these the batch notes already plan (scan steps, anticipation, gate swinging, reflection broken): the names below are the ones beats_full.json uses.

| shot | actor | new drawing | on screen from | why |
|---|---|---|---|---|
| 4 | lizard | `tongue_fork_in` | 433 | the fork closing, tongue half in with the feather (between tongue_flick_feather 431 and the lip clean) |
| 4 | lizard | `setdown_lip_clean` | 435 | jaws shut, lip clean: the feather gone (held to the cut) |
| 10 | lizard | `private_tongue_fork` | 970 (again 980, 992) | PRIVATE face, the tongue fork spread wide |
| 10 | lizard | `private_tongue_flick` | 972 (again 986) | PRIVATE face, the tongue tip flicked up |
| 19 | crowd | `watch_120` | 1776 (cut) -> cheer_120 at 1780 | the 120 on the bank, heads up and turned to him, beaks shut, wings folded: the G5 cheer erupts from it 1 f before 'a-NOTH-er' |
| 20 | crowd | `watch_80` | 1871 (cut) -> cheer_80 at 1874 | the same for 80 |
| 21 | crowd | `watch_25` | 1951 (cut) -> cheer_25 at 1955 | the same for 25 |
| 29 | lizard | `anticip_jaws_wide` | 2810 | the anticipation: jaws widest, head drawn back, 4 f before the strike (2814) |
| 30 | feather | `none` | 2891 | the falling golden feather's layer goes empty the frame back_pile13 (with it on top) latches |
| 48 | gate | `swinging` | 4561 | half shut, between ajar and shut (4565) |
| 49 | reflection | `broken` | 4620 | ripples break the reflection on 'SELF'; `gone` latches 4634 on 'WORTH' |
| 55 | lizard | `turn_1`, `turn_2`, `turn_3`, `turn_4` | 5194, 5196, 5199, 5202 | the head turning to the lens (the eyes already on it), slowing into look_at_lens 5206 |
| 55 | lizard | `look_at_lens` (revised) | 5206 | a FRONT drawing: both eyes, pupils centred on the lens (critic M3), not a profile with a centred pupil |

Layer channels the beats key (0-1 unless noted; move that layer along its drawn path or about its joint, never an in-between limb, never a fade):
- 1 goldie `wing` (sign = wings up / down, on twos until 40); splash `ring` saw; lizard `sheets` saw.
- 2, 19-21 rescue_pose: `dy` step bob (identical from each cut), `sheets` saw; hen `swing` -1..1; 21 lizard `lift` px (-6 from 2009) and `wobble` px; crowd `wobble` sign.
- 3 lizard `eye.slide` (261 -> 266). 4 goldie `drops` (380 -> 400). 6 lizard `garland.drop` (t^2, 556 -> 569) and `garland.swing` (-1..1, 569 -> 578); pearl holds the chain in her beak while garland.drop == 0.
- 8, 12, 13, 33 lizard `tongue` stepped (0 in, 1 out, 2 fork). 8 and 44 lizard `membrane` (the nictitating-membrane sweep; 44's is the 'still_blink').
- 9 pearl `lids`. 11, 16, 24, 25 `pupil` (eyes lead the head). 12 rock `feather.rock` -1..1. 14 snout `enter`; hen `feather.fall` + `feather.turn`. 15 frog `sink`, `throat` saw.
- 18 splash `burst`. 29 burst `burst.t` (2814 -> 2860). 30 feather `fall` + `sway` (every frame 2861 -> 2890). 31 lizard `adv`, `fern`. 32 `cross`, `tail.swing`. 37 `walk`.
- 39 shadow `tail.x` (3744 -> 3774). 47 newrock `feather.fall` + `feather.sway` (4487 -> 4506). 49 newhen2 `drink`. 50 lizard `pupil` (4730 -> 4740). 51 newhen `run` (in_cubic 4813 -> 4843), splash `jump` (4794 -> 4810), `rings` saw. 55 lizard `pupil` (5182 -> 5192).
- Light: `lamp` + `lamp_glow` (35 at 3351, 41 at 3918), `flood` + `flood_glow` (43 at 4076), `glint` + `glint_glow` (54 at 5081): the state latches, the glow eases in 14 f and holds.

### 2026-12-13 C - person(): a dark blot on the bean (shots 35-43)
person(role='you') at r 100-200 shows a dark brownish smudge near the bean's lower corner (opposite the light: seen in 39 at r 200 and in a
bare test on a grey plane, so it is in the cast, not C's set). It reads as a stain on her sweater. Could the core/AO spot on the bean be
removed or softened? C will re-render 35-43 with --force after the change.

**Revision 2026-12-16 (critic v1 fixes):**
- G2 (6): the daisy chain is round his neck ON the cut 556 (`garland.drop` 1 from 556) and settles `garland.swing` 1 -> -0.5 (558) -> 0.15 (560) -> 0 (564). Pearl's beak is just empty above him. No drop in shot 5.
- G6b (34): the head ALONE scans. The body drawing `scan_centre` never changes. The head layer reads `head_yaw` (0 -> -1 in_out 3193-3205, held, -1 -> 1 in_out 3217-3241); draw the scan_left / scan_right heads as its extremes. The scan_l1..l3 / scan_r1..r3 requests are withdrawn.
- 55: `eye.look` 0 -> 1 (5182-5192, then held: pupils on the lens) and `head_yaw` stepped 0.2 / 0.4 / 0.6 / 0.8 / 1.0 on 5194 / 5196 / 5199 / 5202 / 5206 (1 = full front).
- Life: every dy loop (breath, bobs) is now 5-8 px at 1080 wide. Every lizard drawing reads `tail.swing` (-1..1, 150 f) and `tongue` (0 / 1 / 2) for idle flicks. crowd / flock / newflock read `shuffle` (saw 0-1, 90 f: heads bob, a wing fluffs) and, where keyed, `pulse` (0-1-0 over 18 f: one visible head bob / fluff). New idle blinks and flicks: see `life_added` in work/choreo/selfcheck_full.json.
- Camera: every shot drifts >= 1.05 px a frame, so a 2 s shot pushes to about 1.22-1.26. Frame the plates for the end scale (see the motion_notes camera line per shot).
