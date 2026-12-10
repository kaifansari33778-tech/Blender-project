# crow_resentment: drawings for the Artists

From the Director, 2026-12-09. Shot list: `video/crow_resentment/shotlist.md` (`shotlist_full.json`). Look: the depthlight look of genius_habits and crab_pulls (`video/genius_habits/build/genius_cast.py`, `video/genius_habits/sheets/`, the cover): white ball heads with dot eyes and lids, round ball hands, painted planes with soft form shading, a warm ink line, the source BEHIND the subject (glow, haze, rays, rim) with a warm front fill, one fixed grade baked per shot. The crow and the other birds are REAL birds drawn in the same light (gold rim on black). Motion: `motion_notes.md` and the Memer's acting notes (`meme_plan.md` 2 and 4.2).

**House rules for every shot.** Characters REDRAWN for each shot's camera ('Who / view'), never one rig tilted or warped. **Big figures**: the crow is 35-60 % of the frame width in every gag shot it leads; people chest-up and overlapping. **Never a back of head as a blank white egg** (the boy's red bobble cap and the holder's charcoal beanie carry every rear three-quarter). **Round ball hands**, no digits; held props sink into the ball. **Animals are animals**: the crow, the jay, the sparrows, the roost crows, the worm and the snail have real bodies and real behaviour, no hands, nothing held but in the beak, nothing worn. **The crow never touches the boy**: dive-bombing, scolding (open beak) and swooping only; the feet snag the cap's bobble, never his head. **Big changes are new drawings** (the dive, the inside-out umbrella, the recoil, the hop to the post, the thin version, the body lying in the snow, the person on the fence). **The death is a cut on 'fell' to the body already lying in the snow, eyes closed, no blood; never bend the rig.** **Caption band y 1290-1440** clear of faces, eyes, beaks, ball hands and the stone; safe box x 60-960, y 210-1600. Nothing vital cut by the frame edge unless the row names it. Grounded figures, contact shadows; no grain; hard cuts only. **Bake the grade once per shot** (build/grade.py SHOT_CROW = None for 1-49; one tone fit per shot, never per state; clamp the black point at .05 or lower; restore the crow's blue-violet sheen and the boy's red cap inside their outlines). **Night shots readable: mean brightness 30 or more**, warm window practicals and moon bounce, detail in the lower 40 %. **One palette for the shared yard across all artists** (see SHARED and the colour plan).

Split by world so each artist owns whole places and models: A = shots 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12 (40 NEW items); B = shots 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30 (42 NEW items); C = shots 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, end (36 NEW items).

## Shared models (one owner; the others import read-only and ask the owner for changes)

| Model | Owner | File | Used by |
|---|---|---|---|
| CROW (real carrion/American-type crow): perched calm, stake-out hunch, LOCK-ON (per camera: three-quarter, profile, rear three-quarter, front-low, from below), head turns 0/30/60, membrane sweep, dive x3 + flare-and-scold, landing, eye ECU; condition stages sleek / hunched / puffed (snow cap) / thin / frost-thin / dead (lying: top-down, snow level, head-and-wing) | A | `build/crow_cast.py` (`Crow(pose, view, cond, crest, lockon, eyes, membrane).paint(...)`) | A 1-12; B 13-30 (B draws 29 from A's shot-4 eye); C 31-34 (C draws the dead crow, cond='dead') |
| BOY (ball head, RED bobble cap, mustard raincoat / mustard jumper): throw, dribble, umbrella, shock, sprint, peek, recoil, hang feeder, asleep, table laugh | A | `build/crow_cast.py` | A 1, 3, 7-12; B 14 (sleeve and ball hand), 25; C 43, 45 |
| YARD as ONE 3D layout with named cameras: STAKEOUT_CAM, OAK_HIGH, LAWN_LOW, POST_TOP, DOORSTEP; states autumn / late_autumn / first_snow / winter / winter_night / frozen_morning; the stone at the post foot (visible / under snow / revealed); the feeder hook | A | `build/crow_cast.py` (`Yard().render(cam, season, tod, stone=..., feeder=...)`) | A 1-12; B 13-30; C 31-35, 44, 46-47 |
| One shared YARD PALETTE (all artists): sky teal #9fc4c2 (day) / steel #5d7c8f (winter) / night #1d2b45; lawn gold #c9a24a -> snow #e8eef2 (shadow #a9bccb); fence wood #8a6a4e; door GREEN #2f6b4f with brass #c79a3a; window warm #ffb85c; house wall cream #e6d6b8; the stone warm grey #8f8578 with a pale band #cfc6b6; crow black #15161c with sheen #3b3f7a and gold rim #f2c46a (silver rim #cfd8e6 from 26) | A | `crow_cast.py` (`PAL`) | everyone: import PAL, never pick yard colours by eye |
| Other birds: jay (land, 3 head turns, stare, flight, pecking), sparrows (perch, feather, pop-out, pecking), roost flock, worm, snail | A | `build/crow_cast.py` | A 6 (worm); B 15 (snail), 18-20, 25 |
| The stone (flat warm-grey pebble with a pale band): in hand, smear, in grass, under snow, revealed, dusty, on the table, pebble | A | `build/crow_cast.py` | A 1-3; B 17; C 34, 36, 39, 42, 48 |
| Source tag plate (cream on a dark rounded plate, cap 38 px, x 80 y 236) | A | `build/crow_cast.py` (`source_tag(c, text, p)`) | A 3-4; C 36-41 |
| The HOLDER (ball head, charcoal beanie, navy coat collar up, grey scarf) + mum and dad + cafe friends + kitchen + cafe | C | `build/cast_C.py` | C only |

## Batch A: Artist A - the incident and the attack in the autumn yard (the hook to the curtain peek, 1-12); OWNS build/crow_cast.py (the crow, the boy, the house/fence/yard set as one 3D layout with STAKEOUT_CAM, the stone, the other birds, the source-tag plate)

**Sets:** the YARD built ONCE as a 3D layout in crow_cast.py (fence with the crow's post nearest the camera, lawn, path, house front with the GREEN DOOR and the WINDOW, oak, nest box under the eaves; named cameras incl. STAKEOUT_CAM) in all six season states (autumn, late autumn, first snow, winter, winter night, frozen morning: B and C render their own views from it); A's own views in AUTUMN: the lawn low (1), the post top (2-4, 6), high behind the post (3), STAKEOUT_CAM (5), over the shoulder into the yard (7-8), the doorstep (9-11); the front room inside beside the window (12).

**Cast and props to build:** OWNER of the crow, the boy, the yard layout + palette + named cameras, the stone, the jay/sparrows/flock/worm/snail and the source-tag plate (crow_cast.py: the CAST SHEET FIRST - crow in every view incl. the lock-on and the condition stages, the boy turnaround, the yard from STAKEOUT_CAM in all 6 season states - so B and C can start); plus the umbrella (open, inside out), the red cap flight, the ball, the curtain.

### Shot 1  (1.32 s, frames 0-78)  LOW THREE-QUARTER from the lawn: the boy mid-throw, big; the crow small and calm on its post behind

- **Idea:** Frame 1: a boy in a red bobble cap winds up and throws a stone straight past us at a crow that sits on a fence post looking completely unbothered.
- **Who / view:** The boy from hip height, three-quarter front-left: ball head tipped back, the red bobble cap, mouth set in a grin of effort, brows down; the throwing arm cocked high behind his head with the stone sunk into the round ball hand (only its pale band shows), the other ball hand forward for aim; the mustard raincoat bunched at the shoulder by the wind-up. Behind him and small at the back left, the fence and the crow on the nearest post, three-quarter front, perfectly still, feathers smooth, looking at him with one calm eye. Lawn rising toward the lens, the green door and window of the house soft at the far right.
- **Place:** yard (from the lawn, autumn afternoon). **Size / angle:** medium: the boy chest-up front right, 560 px wide; the crow on its post back left, 230 px wide; low (lens at the boy's hip height, looking up).
- **Bands:** top: Pale teal sky with the low gold sun behind the house roof (x 820, y 300); his raised ball hand and the stone (x 700, y 380). | middle: His face x 640, y 700 (420 px); the crow on its post x 260, y 640 (230 px wide), the fence running back left. | bottom: Gold lawn rising to the lens, his coat front cut by the bottom edge (y 1050-1920); band holds coat and grass only.
- **Faces:** boy: gleeful effort; crow: calm, flat.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the low gold sun behind the house roof (x 820, y 300): rim on the boy's cap and arm, glow, haze over the lawn; the crow rimmed gold
- **Colour:** LATE AUTUMN AFTERNOON: a low gold sun behind the crow and the house (the source behind), pale teal sky, gold lawn; the boy's mustard and red the warm accents; the crow black with a gold rim; 4 the eye: near-black with the tiny warm reflection of the boy and his red cap. (bake mood `cr_autumn_gold`)
- **Big poses (own drawings):** boy throw wind-up (low three-quarter front-left); boy throw follow-through (same camera)
- **Drawings:** NEW boy throw wind-up, low three-quarter front-left (red cap, mustard raincoat); NEW boy throw follow-through, same camera; NEW crow perched calm, three-quarter front, small (230 px); NEW yard from the lawn, low, autumn afternoon (fence, post, house door far right); NEW the stone: flat warm-grey pebble with a pale band (in hand, smear)
- **Actors at the cut:** boy = throw_windup_34L; crow = post_calm_34; stone = in_hand
- **Swap drawings on beats:** boy -> throw_follow (f49); stone -> flying_smear (f49)
- **Clear of band:** Raised hand y 330-440; boy face y 490-910; crow y 520-760; band holds coat and lawn.

### Shot 2  (1.33 s, frames 79-158)  CLOSE THREE-QUARTER at the post top: the stone whips past its head and it does not blink

- **Idea:** The stone whips past the crow's head close enough to ruffle nothing, and the crow does not move one feather.
- **Who / view:** The crow close on its post top at its own eye level, three-quarter left: heavy beak shut, nasal bristles, the eye dark with one white catchlight, crown smooth, feathers sleek with a blue-violet sheen and a gold rim from the sun behind; both scaly feet gripping the post cap. The stone crosses from the left edge as a short grey smear 40 px above its crown.
- **Place:** yard (the crow's post, autumn). **Size / angle:** close: the crow 560 px wide, head and body on the post top; eye level (lens at the crow's eye).
- **Bands:** top: The stone's path across the top (y 330-380), the sun's glow behind the crow's head (x 600, y 350). | middle: The crow's head x 560, y 560 (300 px), body down to the post at y 1080. | bottom: The post and the blurred lawn below (y 1080-1920); band holds post wood.
- **Faces:** crow: utterly calm, one slow lid-blink after the stone has gone (deadpan).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun behind the crow's head: gold rim on crown, nape and beak ridge; warm front fill
- **Colour:** LATE AUTUMN AFTERNOON: a low gold sun behind the crow and the house (the source behind), pale teal sky, gold lawn; the boy's mustard and red the warm accents; the crow black with a gold rim; 4 the eye: near-black with the tiny warm reflection of the boy and his red cap. (bake mood `cr_autumn_gold`)
- **Big poses (own drawings):** crow perched, close three-quarter left
- **Drawings:** NEW crow close three-quarter left on the post top (sleek, calm, blink drawing); REUSE the stone smear from 1
- **Actors at the cut:** crow = post_close_34L; stone = off_left
- **Swap drawings on beats:** stone -> smear_past (f95)
- **Clear of band:** Stone y 330-380; crow head y 410-710; body to 1080; band holds post.

### Shot 3  (2.23 s, frames 159-292)  HIGH OVER THE CROW'S SHOULDER: down to the stone in the grass, then across the yard to the boy: the first LOCK-ON

- **Idea:** The stone lands in the grass at the foot of the post; the crow's head turns down to look at it, then snaps up into its one-eyed lock-on on the boy.
- **Who / view:** From above and behind the crow's left shoulder: its back and folded wing big at the near left, the head turned down over its shoulder so we see the cheek, the eye and the beak in profile looking down; below, the post running down into the gold grass where the stone lands and rolls to rest at the post foot. Across the yard, small and middle-far, the boy with his arm still up after the throw. On the lock-on the head turns up and tilts about 80 degrees so ONE eye faces the boy, the crown feathers rise in a crest, the body sleeks thinner.
- **Place:** yard (behind the crow on its post, looking down and across, autumn). **Size / angle:** medium: the crow's head and shoulders big at the near left (520 px), the boy far in the yard (180 px); high (lens above and behind the crow's head).
- **Bands:** top: The boy far across the yard (x 700, y 420, 180 px), arm up; the house wall behind him. | middle: The crow's head x 300, y 640 (300 px) and its shoulder; the post running down. | bottom: The stone in the grass at the post foot (x 380, y 1150); band holds grass only.
- **Faces:** crow: curious, then the LOCK-ON glare; boy: grin draining to unease.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun behind the boy far across the yard: long shadows toward us; gold rim on the crow's crest
- **Colour:** LATE AUTUMN AFTERNOON: a low gold sun behind the crow and the house (the source behind), pale teal sky, gold lawn; the boy's mustard and red the warm accents; the crow black with a gold rim; 4 the eye: near-black with the tiny warm reflection of the boy and his red cap. (bake mood `cr_autumn_gold`)
- **Overlays:** source_tag 'Marzluff et al., 2010'
- **Big poses (own drawings):** crow from high behind, head turned down to the grass; crow LOCK-ON from high behind (one eye to the boy, crest up)
- **Drawings:** NEW crow from high rear three-quarter: neutral, looking down, LOCK-ON (3 drawings + crest layer); NEW boy far, arm up, smile drains (2 drawings); NEW yard from high behind the post (grass, post foot, the stone landing); NEW source-tag plate (cream on dark rounded plate, cap 38 px) in crow_cast.py
- **Actors at the cut:** crow = ots_high_neutral; boy = far_arm_up; stone = landing
- **Swap drawings on beats:** crow -> look_down_stone (f174); crow -> lockon_ots_high (f224); boy -> far_smile_drain (f224)
- **Clear of band:** Boy y 330-520; crow head y 480-800; stone y 1120-1180; band holds grass; tag at y 236.

### Shot 4  (1.45 s, frames 293-379)  EXTREME CLOSE PROFILE on the eye: the boy's face reflected in it; the third eyelid shutters

- **Idea:** 'Never forgot' made literal: the boy's tiny face is reflected in the crow's black eye, the third eyelid sweeps across like a camera shutter, and the face stays there.
- **Who / view:** The crow's head in right profile filling the frame: the eye big and near-black with one crisp catchlight, the lit lid line above it like a brow made of feathers, lowered at the front in a glare; the crest raised; the beak's heavy ridge leaving the frame right. Inside the curve of the eye, a tiny fisheye reflection: the yard, the boy with his red cap (the only red), arm still raised. The nictitating membrane is a pale grey-blue film that sweeps front to back across the eye.
- **Place:** yard (the crow's eye, extreme close, autumn). **Size / angle:** extreme close: the crow's head in profile 980 px wide, cut by the frame at the beak tip and the nape; eye level.
- **Bands:** top: The crest and crown with the gold rim (y 210-480). | middle: The eye x 520, y 760 (300 px) with the reflection; the beak running off right. | bottom: Throat feathers, soft, dark blue-violet (y 1000-1920); band holds feathers only.
- **Faces:** crow: cold glare (lowered feather brow).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun behind the crow's head (upper left): hot rim on the crest and the eye lid; the reflection warm
- **Colour:** LATE AUTUMN AFTERNOON: a low gold sun behind the crow and the house (the source behind), pale teal sky, gold lawn; the boy's mustard and red the warm accents; the crow black with a gold rim; 4 the eye: near-black with the tiny warm reflection of the boy and his red cap. (bake mood `cr_autumn_gold`)
- **Overlays:** source_tag 'Marzluff et al., 2010'
- **Big poses (own drawings):** crow extreme close right profile (eye with reflection)
- **Drawings:** NEW crow extreme close right profile with the glare brow and crest; NEW the boy reflected in the eye (fisheye, red cap); NEW nictitating membrane sweep (3 drawings)
- **Actors at the cut:** crow = eye_ecu_profile_glare
- **Swap drawings on beats:** crow -> membrane_sweep (f309)
- **Clear of band:** Eye y 610-910; reflection inside it; band holds throat feathers.

### Shot 5  (1.23 s, frames 380-453)  THE STAKE-OUT CAMERA (first use): behind-left of the crow on its post, slightly high, the green door and window beyond

- **Idea:** 'From that day on': the crow takes up its post, hunches into the stake-out, and turns its head to face the green door.
- **Who / view:** From just behind and left of the crow on the nearest post, lens a little above its head: the crow's folded wing and back big at the near left, its head turned in profile toward the house so the eye and beak show; below, the stone in the grass at the post foot. Across the lawn, the house front at three-quarter: the green door with the brass handle on its step, the window to its right with a cream curtain and warm light, leaves on the path.
- **Place:** yard (STAKEOUT_CAM, autumn afternoon). **Size / angle:** medium: the crow big at the near left, 520 px wide; the door and window beyond, mid-frame right; high (slight: lens just above the crow's head).
- **Bands:** top: The house roof and the low sun behind it (x 760, y 300), a few falling leaves. | middle: The crow's head x 300, y 620 (300 px); the door x 700, y 760 (200 px tall), window x 880, y 720. | bottom: The post and the stone in the grass (x 340, y 1140); band holds grass.
- **Faces:** crow: settling, then intent (feather brow lowers).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the low sun behind the house: rim on the crow's back and head, glow round the roof, haze over the lawn
- **Colour:** AUTUMN: gold and rust leaves, the green door, cream curtain; 9-11 the attack under a grey-blue overcast (the only cool daylight of act 1); 12 the warm amber room inside (the cosy side); 13-14 back to gold afternoon at the door. (bake mood `cr_autumn_gold`)
- **Big poses (own drawings):** crow from the stake-out camera: upright, then the stake-out hunch
- **Drawings:** NEW the YARD as one 3D layout with STAKEOUT_CAM (fence, post, lawn, path, house front, green door, window with curtain, oak, nest box); NEW crow from the stake-out camera: upright and STAKE-OUT HUNCH; NEW autumn leaves (falling, on the path)
- **Actors at the cut:** crow = stakeout_perched; door = shut
- **Swap drawings on beats:** crow -> stakeout_hunch (f421)
- **Clear of band:** Crow head y 470-780; door y 660-860; stone y 1110-1170; band holds lawn.

### Shot 6  (2.08 s, frames 454-578)  LOW AT THE RAIL: the feet huge, a fat worm crossing the toes, the head far up glaring off-frame

- **Idea:** Dinner crawls over its own toes and the crow does not look down one degree.
- **Who / view:** From the post cap looking up: the crow's two scaly feet gripping the wood big in the foreground, the belly feathers and breast rising up the frame, the head small at the top in three-quarter, beak pointed off-frame right at the house, eye in glare. A fat pink worm (25 % of the frame width) wriggles out of a crack in the post cap and crawls over the near toes.
- **Place:** yard (the post top from below, autumn). **Size / angle:** close: the crow's feet and belly 700 px wide, the head at the top; low (lens at the post cap, looking up).
- **Bands:** top: The crow's head at the top (x 560, y 330, 220 px), eye glaring right; the sky behind. | middle: Breast and belly (y 500-900). | bottom: The feet and the worm on the post cap (x 520, y 1060, the worm 270 px long); band holds post wood below the toes.
- **Faces:** crow: glare off-frame (never down); worm: looks up at it on 'food'.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sky behind the crow's head (top): rim on the head and breast; the worm lit from the front fill
- **Colour:** AUTUMN: gold and rust leaves, the green door, cream curtain; 9-11 the attack under a grey-blue overcast (the only cool daylight of act 1); 12 the warm amber room inside (the cosy side); 13-14 back to gold afternoon at the door. (bake mood `cr_autumn_gold`)
- **Big poses (own drawings):** crow from below at the feet (worm's-eye on the post cap)
- **Drawings:** NEW crow from below at the feet, head glaring off-frame; NEW worm (crawl cycle 3, look-up, leave); NEW the post cap close (wood grain, a crack)
- **Actors at the cut:** crow = feet_low_glare; worm = worm_crawl
- **Swap drawings on beats:** worm -> worm_lookup (f514); worm -> worm_leave (f549)
- **Clear of band:** Head y 220-440; worm y 1010-1110; feet y 980-1150; band holds wood.

### Shot 7  (2.07 s, frames 579-702)  OVER THE CROW'S SHOULDER into the yard: the head tracks the boy in hard camera steps

- **Idea:** 'Only one thing': the crow's head follows the boy across the yard in hard 2-frame steps like a security camera.
- **Who / view:** Over the crow's left shoulder at its own height: its folded wing and the side of its head big at the near left, head tilted in the lock-on so one eye faces the yard; mid-yard, the boy (red cap, mustard coat) dribbles a ball left to right, three-quarter right, ball hands out for balance.
- **Place:** yard (over the crow on its post into the lawn, autumn). **Size / angle:** medium: the crow's head and shoulder near left (480 px), the boy mid-yard (260 px); eye level (crow height).
- **Bands:** top: The house wall and the window beyond the boy (y 300-560). | middle: The crow's head x 280, y 620 (280 px); the boy x 640, y 760 (260 px). | bottom: Lawn and the fence rail (y 1000-1920); band holds lawn.
- **Faces:** crow: lock-on; boy: carefree, then wary.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun behind the boy (far side of the yard): rim on him and the ball; gold rim on the crow's near head
- **Colour:** AUTUMN: gold and rust leaves, the green door, cream curtain; 9-11 the attack under a grey-blue overcast (the only cool daylight of act 1); 12 the warm amber room inside (the cosy side); 13-14 back to gold afternoon at the door. (bake mood `cr_autumn_gold`)
- **Big poses (own drawings):** crow lock-on from over its left shoulder (stepped head angles: 5); boy dribbling a ball, three-quarter right
- **Drawings:** NEW crow over-the-shoulder lock-on, 5 stepped head angles; NEW boy dribbling and stopping (3 + 1 drawings); NEW ball
- **Actors at the cut:** crow = ots_lockon_left; boy = dribble_34R
- **Swap drawings on beats:** crow -> lockon_step_track (f619); boy -> stop_ball (f645); crow -> lockon_hold (f645)
- **Clear of band:** Crow head y 480-760; boy y 640-1020 (ball y 980); band holds lawn.

### Shot 8  (1.82 s, frames 703-811)  THE CROW'S VIEW, HIGH: the boy with the ball slowly turns to look up at it

- **Idea:** 'It watched the boy': from the crow's height the boy feels it, turns slowly, and looks straight up at the fence; the crow does not blink.
- **Who / view:** From the crow's post, looking down at the boy standing on the lawn with the ball at his feet: at the cut he is three-quarter rear-right (cheek, ear and the red cap's brim and bobble show, never a blank egg), then turns his head and shoulders to three-quarter front looking up toward the lens with wide uneasy eyes. The crow's beak tip and the edge of its head show dark in the top-left corner.
- **Place:** yard (the lawn from the crow's post, autumn). **Size / angle:** medium: the boy chest-up, 560 px wide; high (from the post top, looking down).
- **Bands:** top: The crow's beak tip and head edge from the top-left corner (y 210-360), dark with a gold rim. | middle: The boy's face x 560, y 720 (400 px), looking up. | bottom: The ball at his feet and the lawn (y 1050-1920); band holds lawn.
- **Faces:** boy: uneasy, eyes up; crow: (beak only).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun behind the boy (low, beyond him): rim on his cap and shoulders; the beak edge rimmed
- **Colour:** AUTUMN: gold and rust leaves, the green door, cream curtain; 9-11 the attack under a grey-blue overcast (the only cool daylight of act 1); 12 the warm amber room inside (the cosy side); 13-14 back to gold afternoon at the door. (bake mood `cr_autumn_gold`)
- **Big poses (own drawings):** boy from high: three-quarter rear-right turning to three-quarter front looking up
- **Drawings:** NEW boy from high: rear three-quarter, turn, looking up (3 drawings); NEW crow beak and head edge (corner foreground)
- **Actors at the cut:** boy = lawn_rear34R_ball; crow_edge = beak_corner
- **Swap drawings on beats:** boy -> look_up_uneasy (f749)
- **Clear of band:** Beak y 210-360; boy face y 520-920; band holds lawn.

### Shot 9  (1.48 s, frames 812-900)  FULL FIGURE FROM THE PATH: the boy creeps out of the door under an umbrella held low like a shield

- **Idea:** Every time he steps outside, he does it under an open umbrella held low and forward, on tiptoe, peering left and right.
- **Who / view:** From the path at a child's height: the green door open, the boy whole on the step, three-quarter front-right, on tiptoe, knees bent, an open umbrella (navy dome) held low and forward like a shield in both ball hands, only his eyes and the red cap above its rim; a contact shadow on the step. The window beside the door, curtain closed. Grey-blue overcast.
- **Place:** yard (the doorstep seen from the path, autumn overcast). **Size / angle:** full: the boy whole, 420 px wide, in the doorway; eye level (a child's height).
- **Bands:** top: The house wall, the gutter and grey sky (y 210-520). | middle: The boy under the umbrella x 560, y 820 (head 260 px); door frame around him. | bottom: The step and the path (y 1100-1920); band holds paving.
- **Faces:** boy: wide, wary eyes.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the overcast sky behind the house (top): cool rim on the umbrella dome; warm hall light behind him from the open door
- **Colour:** AUTUMN: gold and rust leaves, the green door, cream curtain; 9-11 the attack under a grey-blue overcast (the only cool daylight of act 1); 12 the warm amber room inside (the cosy side); 13-14 back to gold afternoon at the door. (bake mood `cr_autumn_overcast`)
- **Big poses (own drawings):** boy full figure on tiptoe under a low umbrella (three-quarter front-right)
- **Drawings:** NEW boy full figure tiptoe under an umbrella, peering (2 drawings); NEW umbrella open (navy dome); NEW the doorstep from the path (overcast)
- **Actors at the cut:** boy = umbrella_tiptoe_34R; door = open
- **Swap drawings on beats:** boy -> umbrella_peer_R (f869)
- **Clear of band:** Boy eyes y 700-760; umbrella y 680-1000; feet y 1180 (on the step, above the band); band holds path.

### Shot 10  (2.07 s, frames 901-1024)  WORM'S-EYE FROM THE STEP up past the umbrella dome: the crow drops out of the sky

- **Idea:** The crow dives from the grey sky straight down behind him, wings swept back, beak open in a scolding call.
- **Who / view:** From the step looking straight up past the rim of the navy umbrella (a dark curve across the bottom of the frame): grey-blue sky, the gutter edge; the crow drops from the top of frame in a stoop, three-quarter front, wings swept back, feet tucked, beak OPEN in a scolding call (no sound), crest up. It grows from small to big over the shot.
- **Place:** yard (from the doorstep up into the sky, autumn overcast). **Size / angle:** medium: the diving crow grows to 640 px wide; worm's-eye (lens at the umbrella's rim, looking up).
- **Bands:** top: The crow entering from the top (x 520, y 220 at the cut, growing to y 640). | middle: Sky and the gutter line. | bottom: The umbrella's dark rim curve and his red cap bobble peeking over it (y 1050-1250); band holds umbrella fabric.
- **Faces:** crow: open-beaked scold, glare.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the bright overcast sky behind the diving crow: silver rim on its wings
- **Colour:** AUTUMN: gold and rust leaves, the green door, cream curtain; 9-11 the attack under a grey-blue overcast (the only cool daylight of act 1); 12 the warm amber room inside (the cosy side); 13-14 back to gold afternoon at the door. (bake mood `cr_autumn_overcast`)
- **Big poses (own drawings):** crow diving (3 drawings) from below; crow flare-and-scold from below
- **Drawings:** NEW crow dive from below: tucked, wings back, flare-and-scold (open beak); NEW umbrella rim from below with the cap bobble; NEW overcast sky and gutter from below
- **Actors at the cut:** crow = dive_tucked_small; umbrella = rim_from_below
- **Swap drawings on beats:** crow -> dive_cycle (f944); crow -> dive_flare_scold (f991)
- **Clear of band:** Crow y 220-900; umbrella rim y 1050-1250; band holds fabric.

### Shot 11  (1.38 s, frames 1025-1107)  HIGH ON THE STEP: the umbrella turned inside out, the red cap flying, the boy bolting back in

- **Idea:** 'Attacked': the umbrella blows inside out, the crow's feet snag the cap's bobble and it flies, the boy bolts inside and slams the door, and the cap spins on the step.
- **Who / view:** From above the step: the boy three-quarter front-left, mouth a big O, both ball hands up by his ears, the navy umbrella blown inside out above him; the red cap flying up off his head toward the lens, tugged by its bobble; the crow's tail and feet exit the top-left corner. Then the boy is a blur into the doorway and the door shuts; the cap spins down onto the step.
- **Place:** yard (the doorstep from above, autumn overcast). **Size / angle:** close: the boy chest-up 600 px wide with the inside-out umbrella; high (from the crow's height above the step).
- **Bands:** top: The crow's tail and feet leaving top-left with the bobble (y 210-400); the cap flying (x 600, y 420). | middle: The boy's face x 560, y 760 (400 px), umbrella inside out above (y 520-640). | bottom: The step and the door sill (y 1050-1920); band holds stone step.
- **Faces:** boy: shocked O (comic, not hurt); crow: (tail only).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the open door's warm hall light behind him: rim on the inside-out umbrella and the flying cap
- **Colour:** AUTUMN: gold and rust leaves, the green door, cream curtain; 9-11 the attack under a grey-blue overcast (the only cool daylight of act 1); 12 the warm amber room inside (the cosy side); 13-14 back to gold afternoon at the door. (bake mood `cr_autumn_overcast`)
- **Big poses (own drawings):** boy shocked, inside-out umbrella, from high (new drawing); boy sprinting into the door (2 drawings)
- **Drawings:** NEW boy shocked O with hands up and the inside-out umbrella, from high; NEW boy sprint into the doorway (2); NEW umbrella inside out; NEW the red cap flying and spinning (4); NEW crow tail and feet exiting (with the bobble snag)
- **Actors at the cut:** boy = shock_O_inside_out; cap = flying; crow = tail_exit; door = open
- **Swap drawings on beats:** boy -> gone_in (f1070); door -> slammed (f1070); cap -> spin_on_step (f1070)
- **Clear of band:** Cap y 380-460; face y 560-960; hands y 640-820; band holds step.

### Shot 12  (1.90 s, frames 1108-1221)  INSIDE, OVER THE BOY'S SHOULDER to the curtain gap: the crow's lock-on eye is RIGHT THERE

- **Idea:** Inside, back to the wall, he hooks the curtain a hand's width aside to peek, and the crow's huge one eye fills the gap against the glass; he recoils and the curtain snaps shut.
- **Who / view:** Inside the warm room, over the boy's right shoulder: he stands with his back to the wall beside the window, three-quarter rear-left, the red cap back on (cheek, ear and bobble show), breathing hard; his ball hand hooks the cream curtain aside a hand's width; in the gap, behind the glass with a pale reflection streak, the crow's lock-on eye and crest fill the gap (it stands on the sill). Then a new drawing: he is flat against the wall, eyes wide, and the curtain has snapped shut.
- **Place:** house_in (the front room beside the window, amber). **Size / angle:** medium: the boy's head and shoulder near left (520 px), the curtain gap mid-right; eye level.
- **Bands:** top: The curtain rail and the warm lamp glow (y 210-420). | middle: The boy's head x 300, y 700 (420 px); the gap with the eye x 720, y 700 (eye 200 px). | bottom: The window sill and a plant pot, his shoulder (y 1000-1920); band holds wall and sill.
- **Faces:** boy: catching breath, then terror (eyes huge); crow: lock-on glare.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the window light behind the curtain gap (cool) and the lamp behind him (warm): two rims
- **Colour:** AUTUMN: gold and rust leaves, the green door, cream curtain; 9-11 the attack under a grey-blue overcast (the only cool daylight of act 1); 12 the warm amber room inside (the cosy side); 13-14 back to gold afternoon at the door. (bake mood `cr_interior_amber`)
- **Big poses (own drawings):** boy back to the wall, rear three-quarter, hooking the curtain; boy recoiled flat against the wall; crow eye and crest at the glass (front-on, behind glass)
- **Drawings:** NEW house_in front room beside the window (amber lamp, curtain, sill, cap hook); NEW boy back to wall + peek (rear three-quarter); NEW boy recoiled flat; NEW crow lock-on eye filling the curtain gap behind glass; NEW curtain open/shut
- **Actors at the cut:** boy = wall_breath_rear34; eye = curtain_closed
- **Swap drawings on beats:** boy -> peek_gap (f1146); eye -> eye_in_gap (f1146); boy -> recoil_flat (f1185); eye -> curtain_shut (f1185)
- **Clear of band:** Boy head y 490-910; gap and eye y 560-840; band holds sill.

## Batch B: Artist B - the waiting (13-30): back on the post and the milk bottle, the time-lapse into winter, the busy birds, the rule of three and the feeder, the wasting nights

**Sets:** from A's yard layout: the stake-out frame with the crow landing (13), the doorstep long-lens with the milk bottle (14), the time-lapse stake-out frame with day/night light states (15), the post in profile with leaves (16), high from the oak with first snow (17, 21), the snowy rail (18, 22-24), the eaves and nest box from below (19), the sky from below the post (20), over the crow to the window with the feeder (25), the post at grey dawn (26), the night: across the lane (27), below the post (28), the eye ECU (29, matched to A's 4), the stake-out frame at night (30).

**Cast and props to build:** the crow landing and the stake-out lock-on drawings (13), the door ajar + sleeve + milk bottle (14), the time-lapse light keys of the stake-out frame; leaves (falling, piled), snow (3 layers, caps 10/15/40/70 px, drift); the seed feeder; the rule-of-three crow drawing; the mock-epic backlight; the crow THIN and FROST-THIN drawings for its own cameras (on A's Crow model, cond='thin'/'frost_thin'); the night yard from across the lane.

### Shot 13  (2.05 s, frames 1222-1344)  THE STAKE-OUT CAMERA (second use): back on the post; the handle turns

- **Idea:** The crow hops back to its post and settles; then the door handle turns, and it snaps into the lock-on.
- **Who / view:** STAKEOUT_CAM exactly as in 5: at the cut the crow lands back on the post (a new landing drawing: wings half open, feet reaching), then settles into the hunch; the stone in the grass below; across the lawn the green door, whose brass handle turns down.
- **Place:** yard (STAKEOUT_CAM, autumn afternoon). **Size / angle:** medium: the crow near left 520 px; the door beyond; high (slight: STAKEOUT_CAM).
- **Bands:** top: The roof and the gold sky (y 210-480). | middle: The crow's head x 300, y 620; the door x 700, y 760 with the handle at x 740, y 780. | bottom: Post and the stone (y 1080-1180); band holds lawn.
- **Faces:** crow: settling, then lock-on.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the low sun behind the house: as 5
- **Colour:** AUTUMN: gold and rust leaves, the green door, cream curtain; 9-11 the attack under a grey-blue overcast (the only cool daylight of act 1); 12 the warm amber room inside (the cosy side); 13-14 back to gold afternoon at the door. (bake mood `cr_autumn_gold`)
- **Big poses (own drawings):** crow landing on the post (stake-out camera); crow LOCK-ON from the stake-out camera
- **Drawings:** NEW crow landing on the post (stake-out camera); NEW crow lock-on from the stake-out camera; NEW door handle turned (2)
- **Actors at the cut:** crow = stakeout_landing; door = shut
- **Swap drawings on beats:** crow -> stakeout_hunch (f1250); door -> handle_down (f1283); crow -> stakeout_lockon (f1283)
- **Clear of band:** Crow y 430-800; door y 660-860; band holds lawn.

### Shot 14  (1.35 s, frames 1345-1425)  CLOSE ON THE DOORSTEP past the crow's locked-on head: an empty milk bottle

- **Idea:** The door opens a crack, a ball hand sets down an empty milk bottle, and the door shuts; the crow stays locked on at full alert.
- **Who / view:** Long-lens over the crow's head from the post: its tilted lock-on head and raised crest big and dark at the near left edge (the eye and catchlight show); beyond, compressed, the green door open a crack with warm light inside, a mustard sleeve and round ball hand setting an empty glass milk bottle on the step, then withdrawing; the door shuts.
- **Place:** yard (the doorstep from the post, autumn). **Size / angle:** close: the crow's head cut at the near left (440 px), the doorstep beyond (the bottle 160 px tall); eye level (crow height, long lens).
- **Bands:** top: The door's upper panel and the warm crack of light (y 300-600). | middle: The crow's lock-on head x 200, y 700 (440 px); the bottle on the step x 680, y 920 (160 px). | bottom: Step and path (y 1000-1920); band holds paving.
- **Faces:** crow: full alert glare, crest up (it stays up).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the warm crack of the door behind the bottle: rim on the bottle and the crow's crest
- **Colour:** AUTUMN: gold and rust leaves, the green door, cream curtain; 9-11 the attack under a grey-blue overcast (the only cool daylight of act 1); 12 the warm amber room inside (the cosy side); 13-14 back to gold afternoon at the door. (bake mood `cr_autumn_gold`)
- **Big poses (own drawings):** crow lock-on head from behind/side at the frame edge (long lens)
- **Drawings:** NEW crow lock-on head at the frame edge (profile-left, long lens); NEW door ajar + sleeve and ball hand + empty milk bottle
- **Actors at the cut:** crow = lockon_head_edge; door = shut; hand = none
- **Swap drawings on beats:** door -> crack_bottle (f1360); hand -> bottle_set (f1360)
- **Clear of band:** Crow head y 480-920 (cut at the left edge on purpose); bottle y 840-1000; band holds paving.

### Shot 15  (1.87 s, frames 1426-1537)  THE STAKE-OUT CAMERA (third use), the TIME-LAPSE: days and nights swing over a crow that does not move

- **Idea:** Days pass: the light swings day, night, day across the yard, the window lights and goes dark, a snail crosses the crow's tail; the crow never moves a feather.
- **Who / view:** STAKEOUT_CAM exactly as in 5 and 13, the crow frozen in the stake-out hunch (pixel-identical through the shot); the light sweeps: gold day, blue night with the window warm, gold day again; shadows of the post and fence swing across the lawn; the stone in the grass; a small amber-shelled snail climbs the post, crosses the crow's tail feathers and goes down the other side.
- **Place:** yard (STAKEOUT_CAM, autumn, day/night cycling). **Size / angle:** medium: the crow near left 520 px; the door and window beyond; high (slight: STAKEOUT_CAM).
- **Bands:** top: Sky cycling gold/blue (y 210-480); the window lighting and going out (x 880, y 720). | middle: The frozen crow x 300, y 620; the door x 700. | bottom: Post, the snail, the stone (y 1000-1180); band holds lawn.
- **Faces:** crow: frozen glare; snail: oblivious.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the cycling sun and moon behind the house (keyed): the rim and shadows swing; the window warm at night
- **Colour:** 15 the time-lapse: light swings gold day / blue night across the yard; 16 rust leaves falling, last autumn colour; 17 the first snow: white and pale blue; 18-20 pale winter sun, the jay's blue patch and the sparrows' browns; 21 COLD SLAM on 'But': steel blue, empty yard; 22-24 the rule of three in steel blue with soft snow, 24 a hard white mock-epic backlight; 25 the window's warm gold and the feeder's birds. (bake mood `cr_timelapse`)
- **Drawings:** REUSE STAKEOUT_CAM yard and crow hunch (from A); NEW day/night light states of the stake-out frame (day gold, night blue with the warm window); NEW snail (climb cycle, on the tail)
- **Actors at the cut:** crow = stakeout_hunch_frozen; snail = snail_on_post
- **Swap drawings on beats:** snail -> snail_on_tail (f1491)
- **Clear of band:** Crow y 430-800; snail y 900-1100; band holds lawn.

### Shot 16  (1.20 s, frames 1538-1609)  PROFILE ON THE POST, leaves raining: a leaf taps the door and the crow locks on, shedding a leaf from its head

- **Idea:** Weeks: leaves fall and pile on the crow's back and head; one dry leaf taps the distant door and the crow snaps into the lock-on, sending the leaf on its head sliding off.
- **Who / view:** The crow in right profile on its post at its own height, facing screen right where the green door sits small at the far right edge; rust and gold leaves falling; a little pile of leaves on its back and one leaf on its crown. On the lock-on the head tilts 80 degrees toward the door and the crown leaf slides off.
- **Place:** yard (the post in profile, the door far right, late autumn). **Size / angle:** medium: the crow 600 px wide in profile; eye level.
- **Bands:** top: Falling leaves and the oak's last branches (y 210-480). | middle: The crow's head x 420, y 640 (320 px), the door x 900, y 760 (150 px tall). | bottom: Post and the leaf-covered lawn (y 1000-1920); band holds leaves on lawn.
- **Faces:** crow: frozen glare, then lock-on.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the low sun behind the falling leaves (frame right, beyond the door): rim on the leaves and the crow's profile
- **Colour:** 15 the time-lapse: light swings gold day / blue night across the yard; 16 rust leaves falling, last autumn colour; 17 the first snow: white and pale blue; 18-20 pale winter sun, the jay's blue patch and the sparrows' browns; 21 COLD SLAM on 'But': steel blue, empty yard; 22-24 the rule of three in steel blue with soft snow, 24 a hard white mock-epic backlight; 25 the window's warm gold and the feeder's birds. (bake mood `cr_late_autumn`)
- **Big poses (own drawings):** crow right profile with leaves piled on it; crow right profile LOCK-ON (leaf sliding)
- **Drawings:** NEW crow right profile, frozen, leaves on back and crown; NEW crow right profile LOCK-ON; NEW falling leaves (2 layers) and leaf piles; NEW yard from the post's side (door far right), late autumn
- **Actors at the cut:** crow = profile_leaves_frozen; leaf = on_crown
- **Swap drawings on beats:** crow -> profile_lockon_leaves (f1553); leaf -> slide_off (f1553)
- **Clear of band:** Crow y 460-1000; door y 680-830; band holds lawn.

### Shot 17  (1.58 s, frames 1610-1704)  HIGH OVER THE YARD: the first snow falls and the stone at the post foot disappears

- **Idea:** Winter comes: snow falls in one dissolve, the yard goes white, a little snow cap grows on the crow's head, and the stone under its post is covered.
- **Who / view:** From high in the oak: the fence running diagonally, the crow on the near post three-quarter front from above (crest down, hunched, head toward the door), the stone a small grey pebble in the grass at the post foot, leaves on the lawn; the house front at the top with the green door and the warm window. Snow begins and thickens; the lawn goes white; the stone's outline softens and vanishes under the snow; a small snow cap on the crow's head.
- **Place:** yard (high over the post and the lawn, first snow). **Size / angle:** wide: the crow 300 px wide on its post, the lawn and the house front; high (from the oak, looking down).
- **Bands:** top: The house roof and front (y 210-560), the warm window (x 820, y 460). | middle: The crow on its post x 400, y 760 (300 px). | bottom: The post foot and the stone (x 440, y 1060) going under the snow; the lawn (y 1100-1920); band holds snowy lawn.
- **Faces:** crow: frozen glare (snow cap).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the pale sky behind the house: soft glow, haze in the snowfall
- **Colour:** 15 the time-lapse: light swings gold day / blue night across the yard; 16 rust leaves falling, last autumn colour; 17 the first snow: white and pale blue; 18-20 pale winter sun, the jay's blue patch and the sparrows' browns; 21 COLD SLAM on 'But': steel blue, empty yard; 22-24 the rule of three in steel blue with soft snow, 24 a hard white mock-epic backlight; 25 the window's warm gold and the feeder's birds. (bake mood `cr_first_snow`)
- **Big poses (own drawings):** crow from high three-quarter front, hunched (snow cap)
- **Drawings:** NEW yard from high in the oak (autumn to snow, 3 states); NEW crow from high three-quarter front (with and without snow cap); NEW snowfall layers (3)
- **Actors at the cut:** crow = high_34_hunch; stone = in_grass
- **Swap drawings on beats:** stone -> under_snow (f1645); crow -> snowcap_small (f1645)
- **Clear of band:** Crow y 610-910; stone y 1040-1080; band holds snow.

### Shot 18  (2.02 s, frames 1705-1825)  TWO BIRDS ON THE RAIL: a jay with an acorn lands, looks at the door, looks at the crow, looks at the crow again

- **Idea:** A jay with an acorn lands beside the crow, follows its stare to the door, looks back at the crow, and holds a long double-take with the acorn still in its beak.
- **Who / view:** On the snowy rail at bird height: the crow at the left, three-quarter right, puffed, snow cap, glaring off-frame right at the door; a Eurasian jay lands just behind it on the rail (pinkish-brown, blue wing patch, black moustache stripe) with a fat acorn in its beak, three-quarter left. Its head turns to the door, back to the crow, and then holds square on the crow.
- **Place:** yard (the fence rail, two birds, winter sun). **Size / angle:** medium: the crow 480 px, the jay 300 px, side by side on the rail in depth; eye level.
- **Bands:** top: Pale winter sky, the oak's bare branches (y 210-480). | middle: Crow head x 300, y 640 (280 px); jay head x 700, y 600 (170 px), acorn in beak. | bottom: The snowy rail and the white lawn (y 960-1920); band holds snow.
- **Faces:** jay: puzzled, then a long incredulous stare; crow: glare, unmoved.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the pale winter sun behind the two birds (upper right): rims on the jay and the crow
- **Colour:** 15 the time-lapse: light swings gold day / blue night across the yard; 16 rust leaves falling, last autumn colour; 17 the first snow: white and pale blue; 18-20 pale winter sun, the jay's blue patch and the sparrows' browns; 21 COLD SLAM on 'But': steel blue, empty yard; 22-24 the rule of three in steel blue with soft snow, 24 a hard white mock-epic backlight; 25 the window's warm gold and the feeder's birds. (bake mood `cr_winter_sun`)
- **Big poses (own drawings):** crow on the rail three-quarter right, puffed, snow cap; jay landing; jay head turns (3); jay stare
- **Drawings:** NEW jay (landing, 3 head turns, stare, flight) with an acorn; NEW crow on the rail three-quarter right, puffed with snow cap; NEW the snowy rail at bird height
- **Actors at the cut:** crow = rail_34R_puffed_cap; jay = jay_incoming
- **Swap drawings on beats:** jay -> jay_land_acorn (f1753); jay -> jay_doubletake_hold (f1794)
- **Clear of band:** Crow y 500-920; jay y 480-760; band holds snow.

### Shot 19  (1.30 s, frames 1826-1903)  LOW UP AT THE EAVES: sparrows stuffing a nest box with feathers; the crow tiny on the fence below

- **Idea:** Finding shelter: two sparrows stuff the nest box under the eaves with feathers and a third pops its head out, busy; far below, the crow still on its post.
- **Who / view:** Looking up under the snowy eaves: the wooden nest box with a round hole, two house sparrows (brown, grey crowns) on its roof and perch, one with a white feather in its beak, three-quarter; a third sparrow's head pops out of the hole. Far below at the bottom-left (above the caption band), the tiny black crow on its post in the white yard.
- **Place:** yard (under the eaves, the nest box, winter sun). **Size / angle:** close: the nest box and the sparrows (each 200 px); low (looking up at the eaves).
- **Bands:** top: Eaves with icicles and snow (y 210-420). | middle: The nest box x 560, y 700 (280 px) with the sparrows. | bottom: The far yard: the tiny crow on its post (x 260, y 1120, 70 px); band holds snow-covered lawn.
- **Faces:** sparrows: busy, bright; crow: (tiny).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sky behind the eaves: rims on the sparrows; icicles glinting
- **Colour:** 15 the time-lapse: light swings gold day / blue night across the yard; 16 rust leaves falling, last autumn colour; 17 the first snow: white and pale blue; 18-20 pale winter sun, the jay's blue patch and the sparrows' browns; 21 COLD SLAM on 'But': steel blue, empty yard; 22-24 the rule of three in steel blue with soft snow, 24 a hard white mock-epic backlight; 25 the window's warm gold and the feeder's birds. (bake mood `cr_winter_sun`)
- **Big poses (own drawings):** sparrows at the nest box (3)
- **Drawings:** NEW sparrows (3: perch, feather, pop-out); NEW the nest box under snowy eaves (low angle); NEW tiny crow on post (far)
- **Actors at the cut:** sparrows = box_busy; crow = tiny_far_post
- **Swap drawings on beats:** sparrows -> stuff_pop (f1855)
- **Clear of band:** Box y 560-840; sparrows y 520-800; tiny crow y 1080-1150; band holds lawn.

### Shot 20  (1.45 s, frames 1904-1990)  WORM'S-EYE UP PAST THE CROW: a long line of crows streams over to the winter roost; ours does not look up

- **Idea:** Getting ready: a long ragged line of crows streams overhead toward the winter roost, one calls down to ours, and our crow does not tilt its head one degree.
- **Who / view:** From below the post: our crow big at the bottom-left of the frame, seen from under the chin, puffed, snow on the shoulders, head level and glaring off-frame right; above it a dusk sky with 14-20 crows in a long ragged diagonal line flying to the upper right; one lower bird with its beak open toward ours.
- **Place:** yard (under the post, the sky, winter dusk). **Size / angle:** wide: the sky with the flock; our crow's head and shoulders big at the bottom-left (460 px); worm's-eye (from below the post).
- **Bands:** top: The flock line across the top (y 210-600), one calling bird lower (x 620, y 640). | middle: Dusk sky. | bottom: Our crow's head x 300, y 980 (300 px) and shoulders to y 1220; band holds the post wood.
- **Faces:** the calling crow: beak open (inviting); our crow: glare, unmoved.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the dusk sky behind the flock: silhouettes with warm-edged rims; our crow rimmed
- **Colour:** 15 the time-lapse: light swings gold day / blue night across the yard; 16 rust leaves falling, last autumn colour; 17 the first snow: white and pale blue; 18-20 pale winter sun, the jay's blue patch and the sparrows' browns; 21 COLD SLAM on 'But': steel blue, empty yard; 22-24 the rule of three in steel blue with soft snow, 24 a hard white mock-epic backlight; 25 the window's warm gold and the feeder's birds. (bake mood `cr_winter_dusk`)
- **Big poses (own drawings):** crow from below the chin (worm's-eye), level glare
- **Drawings:** NEW crow from below the chin, puffed, snow on shoulders; NEW roost flock (14-20 flying crows, 3 wing drawings, one calling); NEW winter dusk sky
- **Actors at the cut:** crow = from_below_level; flock = line_streaming
- **Swap drawings on beats:** flock -> caller_beak_open (f1919)
- **Clear of band:** Flock y 210-660; our crow y 830-1230; band holds post wood.

### Shot 21  (0.95 s, frames 1991-2047)  HIGH WIDE FROM THE OAK: an empty white yard, one black crow on one post

- **Idea:** 'But': every bird has gone; the yard is white and empty and the crow is one small black shape on one post.
- **Who / view:** From high in the oak looking across the yard: snow on everything, the fence, the empty nest box, the house front with the warm window, the bare oak branches in the near top corner as a foreground frame; the crow a small black puffed shape on the near post, head toward the door.
- **Place:** yard (high wide from the oak, winter, steel blue). **Size / angle:** wide: the crow tiny, 120 px; high (from the oak).
- **Bands:** top: Bare oak branches cut by the top edge (y 210-460). | middle: The house and the fence; the crow x 420, y 820 (120 px). | bottom: Untouched snow (y 1000-1920); band holds snow.
- **Faces:** crow: (tiny, head to the door).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the cold sky behind the house: steel-blue glow, haze; the window warm
- **Colour:** 15 the time-lapse: light swings gold day / blue night across the yard; 16 rust leaves falling, last autumn colour; 17 the first snow: white and pale blue; 18-20 pale winter sun, the jay's blue patch and the sparrows' browns; 21 COLD SLAM on 'But': steel blue, empty yard; 22-24 the rule of three in steel blue with soft snow, 24 a hard white mock-epic backlight; 25 the window's warm gold and the feeder's birds. (bake mood `cr_cold_slam`)
- **Drawings:** REUSE yard from high in the oak (B's 17 layout, wider); NEW steel-blue snowy yard state; REUSE tiny crow
- **Actors at the cut:** crow = tiny_high_hunch
- **Clear of band:** Crow y 760-880; band holds snow.

### Shot 22  (1.48 s, frames 2048-2136)  RULE OF THREE (1/3): the crow centred on the rail, slightly low, glaring past the lens; a small snow cap

- **Idea:** Still on the fence: the same crow, the same pose, a small snow cap.
- **Who / view:** The crow centred on the snowy rail, slightly from below, three-quarter front-left (never square-on), puffed, its eye glaring just past the lens toward the door off-frame left; a 15 px snow cap on the crown; snow falling; the house soft and dark behind with the warm window off-centre right.
- **Place:** yard (the fence rail, slightly low, steel blue). **Size / angle:** medium: the crow 600 px wide, centred; low (slight).
- **Bands:** top: Falling snow, the warm window glow behind (x 780, y 420). | middle: The crow's head x 540, y 640 (330 px); snow cap 15 px. | bottom: The rail and the snow below (y 1000-1920); band holds snow.
- **Faces:** crow: glare, unbothered.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the warm window glow behind the crow (soft) + cold sky: a steel rim on the crow
- **Colour:** 15 the time-lapse: light swings gold day / blue night across the yard; 16 rust leaves falling, last autumn colour; 17 the first snow: white and pale blue; 18-20 pale winter sun, the jay's blue patch and the sparrows' browns; 21 COLD SLAM on 'But': steel blue, empty yard; 22-24 the rule of three in steel blue with soft snow, 24 a hard white mock-epic backlight; 25 the window's warm gold and the feeder's birds. (bake mood `cr_rule3_steel`)
- **Big poses (own drawings):** crow three-quarter front-left, slightly low, puffed (rule-of-three drawing)
- **Drawings:** NEW crow rule-of-three drawing (three-quarter front-left, slightly low) with snow caps 15/40/70 px and a drift; NEW steel-blue rail and house behind (slightly low)
- **Actors at the cut:** crow = rule3_cap15
- **Clear of band:** Crow y 480-1000; band holds snow.

### Shot 23  (1.25 s, frames 2137-2211)  RULE OF THREE (2/3): identical frame; a taller snow cap

- **Idea:** Still watching: identical frame, the snow cap now tall.
- **Who / view:** Exactly 22's framing and pose; the snow cap 40 px tall, a little snow on the shoulders.
- **Place:** yard (the fence rail, slightly low, steel blue). **Size / angle:** medium: the crow 600 px wide, centred; low (slight).
- **Bands:** top: As 22. | middle: As 22; cap 40 px. | bottom: As 22; band holds snow.
- **Faces:** crow: glare, unbothered.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; as 22
- **Colour:** 15 the time-lapse: light swings gold day / blue night across the yard; 16 rust leaves falling, last autumn colour; 17 the first snow: white and pale blue; 18-20 pale winter sun, the jay's blue patch and the sparrows' browns; 21 COLD SLAM on 'But': steel blue, empty yard; 22-24 the rule of three in steel blue with soft snow, 24 a hard white mock-epic backlight; 25 the window's warm gold and the feeder's birds. (bake mood `cr_rule3_steel`)
- **Drawings:** REUSE the rule-of-three drawing (cap 40)
- **Actors at the cut:** crow = rule3_cap40
- **Clear of band:** Crow y 460-1000; band holds snow.

### Shot 24  (1.30 s, frames 2212-2289)  RULE OF THREE (3/3) turning MOCK-EPIC: a tottering cap, then the window opens and the full lock-on under a hard backlight

- **Idea:** Still waiting: the cap is tall enough to tilt; then the window opens, the crow snaps into its biggest lock-on, the cap slides off, and a hard white backlight blazes behind it like a hero's.
- **Who / view:** 22's framing: the snow cap 70 px and tilting, a drift up to its belly. On 'waiting': the head snaps to an 85-degree lock-on toward the window (off-frame right), crest fully up, wings lifting a little from the body, the cap sliding off; a hard white backlight bursts from behind it (rays through the falling snow, the rim on every feather).
- **Place:** yard (the fence rail, slightly low, steel blue to hard white backlight). **Size / angle:** medium: the crow 600 px wide, centred (grows to 660 on the push); low (slight, then the push makes it lower).
- **Bands:** top: Snow and the burst of backlight rays (y 210-560). | middle: The crow's head x 540, y 640; the cap 70 px tilting. | bottom: The drift and the rail (y 980-1920); band holds snow.
- **Faces:** crow: unbothered, then HEROIC lock-on glare.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; a hard white backlight bursting behind the crow on the lock-on (mock-epic): rays through the snow
- **Colour:** 15 the time-lapse: light swings gold day / blue night across the yard; 16 rust leaves falling, last autumn colour; 17 the first snow: white and pale blue; 18-20 pale winter sun, the jay's blue patch and the sparrows' browns; 21 COLD SLAM on 'But': steel blue, empty yard; 22-24 the rule of three in steel blue with soft snow, 24 a hard white mock-epic backlight; 25 the window's warm gold and the feeder's birds. (bake mood `cr_rule3_epic`)
- **Big poses (own drawings):** crow rule-of-three LOCK-ON, mock-epic (wings lifting, crest full)
- **Drawings:** NEW crow rule-of-three mock-epic LOCK-ON with backlight rim; NEW sliding snow cap (3); NEW hard backlight burst with rays through snow
- **Actors at the cut:** crow = rule3_cap70_tilt
- **Swap drawings on beats:** crow -> rule3_lockon_epic (f2236)
- **Clear of band:** Crow y 440-1000; band holds snow.

### Shot 25  (1.87 s, frames 2290-2401)  OVER THE CROW TO THE WINDOW: the boy, smiling, hangs a seed feeder; every bird but ours eats

- **Idea:** 'Revenge': in the window the boy, smiling in his jumper, hangs a seed feeder outside and shuts the window; the jay and the sparrows land and eat a metre from the crow, whose eye stays on the door.
- **Who / view:** Over the crow's shoulder on its post, its locked-on head big at the near left, eye and catchlight on the green door (beyond, left of the window); in the warm window the boy, chest-up, three-quarter front, smiling, mustard jumper, cap off, reaching out with both ball hands to hang a small wooden seed feeder on the hook under the sill; then he shuts the window. The jay and three sparrows drop onto the feeder and peck happily.
- **Place:** yard (over the crow on its post to the house window, winter, warm window). **Size / angle:** medium: the crow's lock-on head near left (460 px); the window with the boy mid-right (boy 300 px); eye level.
- **Bands:** top: The window frame and the warm lamp inside (y 300-640). | middle: The crow's head x 260, y 700 (300 px); the boy x 740, y 560 (300 px); the feeder x 760, y 820. | bottom: The snowy lawn and the post (y 1000-1920); band holds snow.
- **Faces:** boy: warm oblivious smile; jay and sparrows: happy pecking; crow: glare on the door.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the warm window behind the boy (the room lamp): rim on him and the feeder; the crow's head rimmed warm
- **Colour:** 15 the time-lapse: light swings gold day / blue night across the yard; 16 rust leaves falling, last autumn colour; 17 the first snow: white and pale blue; 18-20 pale winter sun, the jay's blue patch and the sparrows' browns; 21 COLD SLAM on 'But': steel blue, empty yard; 22-24 the rule of three in steel blue with soft snow, 24 a hard white mock-epic backlight; 25 the window's warm gold and the feeder's birds. (bake mood `cr_window_warm`)
- **Big poses (own drawings):** boy at the open window hanging a feeder (three-quarter front, smiling); crow lock-on head from behind (over the shoulder, at the window side)
- **Drawings:** NEW boy at the window hanging the feeder, smiling (2 drawings) + window shut; NEW seed feeder (wooden, on the hook); NEW jay and sparrows on the feeder pecking (2 drawings); NEW crow lock-on head over-the-shoulder toward the door (snow)
- **Actors at the cut:** crow = ots_lockon_head_door; boy = hang_feeder_smile; birds = none
- **Swap drawings on beats:** boy -> window_shut_gone (f2320); birds -> feeder_eating (f2345)
- **Clear of band:** Crow head y 540-860; boy y 400-760; feeder y 780-880; band holds snow.

### Shot 26  (2.15 s, frames 2402-2530)  CLOSE PROFILE ON THE POST at grey dawn: thinner, the neck showing under the puff

- **Idea:** Every day it got thinner: the same profile, now drained and thin at the neck; a gust parts the puffed feathers and shows how little is under them.
- **Who / view:** The crow in left profile close on its post at grey dawn: puffed round but thin at the neck, the beak looks too big for the head now, the eye's catchlight smaller, a dull silver rim instead of the gold one, frost on the tips of the back feathers. On the gust its breast feathers part and the thin body shows as a narrower dark shape underneath.
- **Place:** yard (the post in close profile, grey dawn). **Size / angle:** close: the crow 620 px wide in profile; eye level.
- **Bands:** top: Grey dawn sky, very pale (y 210-480). | middle: The crow's head x 420, y 660 (300 px). | bottom: Post and snow (y 1000-1920); band holds snow.
- **Faces:** crow: tired, the glare softened, still fixed.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the pale dawn sky behind the crow: dull silver rim
- **Colour:** QUIET: drained grey dawn (26); NIGHT (27-30): moonlit blue with ONE warm amber window, frost glitter; mean brightness 30+ with moon bounce off the snow; no gold rim on the crow any more, a cold silver rim. (bake mood `cr_grey_dawn`)
- **Big poses (own drawings):** crow THIN version, left profile (new drawing)
- **Drawings:** NEW crow THIN version, left profile close (frost tips, silver rim, gust drawing); NEW grey-dawn post close
- **Actors at the cut:** crow = profile_thin
- **Swap drawings on beats:** crow -> profile_thin_gust (f2483)
- **Clear of band:** Crow y 500-1000; band holds snow.

### Shot 27  (0.92 s, frames 2531-2585)  NIGHT WIDE FROM ACROSS THE LANE: a dark house, one warm window, a small black shape on the fence

- **Idea:** Every night: the house is dark but for one warm window; the crow is a small black shape on the white fence under the moon.
- **Who / view:** From across the lane at night: the house front three-quarter with snow on the roof and one warm amber window (the front room), the green door dark, the fence and the crow's post in the foreground third, the crow a small puffed black shape with a cold silver rim from the moon behind the house. Moonlit snow bounces blue light everywhere; the lower 40 % has readable snow texture and the fence pickets.
- **Place:** yard (night wide from across the lane, winter night). **Size / angle:** wide: the house front and the fence; the crow 110 px; eye level (from across the lane).
- **Bands:** top: The moon's glow behind the roof (x 760, y 300), stars faint. | middle: The house and the warm window (x 700, y 700); the crow x 320, y 900 (110 px). | bottom: The snowy lane and the fence pickets (y 1000-1920), moonlit; band holds snow.
- **Faces:** crow: (tiny).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon behind the roof: silver rim on the house and the crow; one warm window
- **Colour:** QUIET: drained grey dawn (26); NIGHT (27-30): moonlit blue with ONE warm amber window, frost glitter; mean brightness 30+ with moon bounce off the snow; no gold rim on the crow any more, a cold silver rim. (bake mood `cr_night_moon`)
- **Drawings:** NEW yard at night from across the lane (house, one warm window, moon behind the roof, snow); REUSE tiny crow (night rim)
- **Actors at the cut:** crow = tiny_night_rear
- **Clear of band:** Crow y 860-960; band holds snow.

### Shot 28  (1.90 s, frames 2586-2699)  LOW CLOSE IN THE SNOWFALL: the crow shivering on the post against the moon

- **Idea:** It shook harder in the cold: low under it, the crow trembles in the falling snow, frost on its back, and pulls itself tighter.
- **Who / view:** From just below the post cap: the thin crow three-quarter front-right, puffed into a ball with the head pulled in, frost on the back and crown, a cold silver rim from the moon behind it, snow falling past; the feet gripping the frosted post cap; its eye (small catchlight) still turned to the door off-frame right.
- **Place:** yard (the post from below, winter night). **Size / angle:** close: the crow 620 px wide; low.
- **Bands:** top: The moon's glow behind its head (x 600, y 360), snow. | middle: The crow's head x 560, y 640 (280 px). | bottom: The frosted post cap and feet (y 1000-1200); band holds post wood.
- **Faces:** crow: cold, eyes still on the door.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon behind the crow's head: silver rim on the frosted feathers
- **Colour:** QUIET: drained grey dawn (26); NIGHT (27-30): moonlit blue with ONE warm amber window, frost glitter; mean brightness 30+ with moon bounce off the snow; no gold rim on the crow any more, a cold silver rim. (bake mood `cr_night_moon`)
- **Big poses (own drawings):** crow FROST-THIN shivering from below (2 drawings)
- **Drawings:** NEW crow frost-thin shivering from below (2 + tight); NEW frosted post cap at night from below
- **Actors at the cut:** crow = shiver_low_34R
- **Swap drawings on beats:** crow -> shiver_tight (f2646)
- **Clear of band:** Crow y 480-1000; feet y 1000-1150; band holds wood.

### Shot 29  (1.20 s, frames 2700-2771)  EXTREME CLOSE PROFILE ON THE EYE (the rhyme of 4): dull, frosted, and still turning to the lock-on

- **Idea:** The same eye as in shot 4, now dull, frost on the feather brow, no reflection; on 'never' the head eases slowly into the lock-on, trembling.
- **Who / view:** 4's framing exactly: the crow's head in right profile filling the frame, but the eye dull with a tiny catchlight, frost crystals on the feather brow and the crown, the crest flat, the beak dull; no reflection in the eye. On 'never' the head tilts slowly (20 f) into the lock-on angle and trembles.
- **Place:** yard (the crow's eye, extreme close, winter night). **Size / angle:** extreme close: the head in profile 980 px wide; eye level.
- **Bands:** top: Frosted crown (y 210-480). | middle: The eye x 520, y 760 (260 px), dull. | bottom: Throat feathers with frost (y 1000-1920); band holds feathers.
- **Faces:** crow: exhausted, fixed.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon behind the crow's head: silver rim on the frost
- **Colour:** QUIET: drained grey dawn (26); NIGHT (27-30): moonlit blue with ONE warm amber window, frost glitter; mean brightness 30+ with moon bounce off the snow; no gold rim on the crow any more, a cold silver rim. (bake mood `cr_night_moon`)
- **Big poses (own drawings):** crow extreme close right profile, frosted, dull eye (+ slow lock-on tilt)
- **Drawings:** NEW crow extreme close right profile, frosted (matches A's shot 4 drawing); NEW same, lock-on tilt (sincere)
- **Actors at the cut:** crow = eye_ecu_frost
- **Swap drawings on beats:** crow -> eye_ecu_lockon_frost (f2745)
- **Clear of band:** Eye y 630-890; band holds feathers.

### Shot 30  (1.47 s, frames 2772-2859)  THE STAKE-OUT CAMERA (fourth use) at night: the frosted crow in its lock-on, the door dark

- **Idea:** Its eyes never left that door: the stake-out frame at night, the crow thin and frosted in the lock-on, the green door dark and shut, the window beside it warm.
- **Who / view:** STAKEOUT_CAM exactly as in 5, 13, 15: night, moonlit snow; the crow frost-thin, puffed, frost on its back, head tilted in the lock-on toward the dark green door; the window beside the door warm amber; the stone buried under smooth snow at the post foot.
- **Place:** yard (STAKEOUT_CAM, winter night). **Size / angle:** medium: the crow near left 480 px (thinner); the door and window beyond; high (slight: STAKEOUT_CAM).
- **Bands:** top: Snow on the roof, the moon glow (y 210-480). | middle: The crow's head x 300, y 640; the dark door x 700; the warm window x 880. | bottom: Smooth snow over the stone (y 1080-1920); band holds snow.
- **Faces:** crow: fixed lock-on, exhausted.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon behind the house: silver rim; the warm window
- **Colour:** QUIET: drained grey dawn (26); NIGHT (27-30): moonlit blue with ONE warm amber window, frost glitter; mean brightness 30+ with moon bounce off the snow; no gold rim on the crow any more, a cold silver rim. (bake mood `cr_night_moon`)
- **Big poses (own drawings):** crow FROST-THIN lock-on from the stake-out camera
- **Drawings:** NEW crow frost-thin lock-on from the stake-out camera; NEW stake-out frame at night (snow, moon, warm window)
- **Actors at the cut:** crow = stakeout_lockon_frost
- **Clear of band:** Crow y 450-820; door y 660-860; band holds snow.

## Batch C: Artist C - the end and the lesson (31-49): the frozen morning, the body in the snow, the stone, the holder's kitchen at night, the boy's warm house, the holder on the fence, the cafe payoff, the end card

**Sets:** from A's yard layout: the frozen morning from the oak (31), the frozen foot of the post top-down and at snow level (32-34), the empty post cap with grooves (35), the stake-out frame at night empty and with the holder (44, 46), the holder on the fence close (47); from A's house: the boy's bedroom (43) and the front-room table (45); its own: the holder's kitchen at night as one layout (36-42) and the cafe (48-49); the end card (scenelib default).

**Cast and props to build:** the holder (cast_C.py: turnaround, table hunch, rear three-quarter, close, eyes ECU flinch, ball hand over the stone, perched on the fence in the crow's hunch, HUMAN LOCK-ON matched to A's crow lock-on angle), mum and dad, the three cafe friends, the kitchen, the cafe with the bell, the grey replay figure, the dead crow drawings on A's Crow model (cond='dead', 3 views).

### Shot 31  (2.17 s, frames 2860-2989)  HIGH WIDE, FROZEN MORNING: everything white with frost, the crow motionless on its post

- **Idea:** One frozen morning: the whole yard is white with hoarfrost, icicles on the gutter, and the crow is a still black shape on its post as the pale sun comes up.
- **Who / view:** From high in the oak, the frozen yard at dawn: hoarfrost on every picket and branch, icicles on the gutter, pale pink-and-blue sky; the crow on the near post, still, frosted, a black shape with no rim yet; the window warm. On 'frozen' the first weak sunlight reaches the top of the fence and the crow (a thin pale-gold line).
- **Place:** yard (high wide from the oak, frozen morning). **Size / angle:** wide: the yard and the house; the crow 140 px; high (from the oak).
- **Bands:** top: The house roof with icicles, the pale sky and the sun's glow behind the house (x 820, y 320). | middle: The fence and the crow x 420, y 800 (140 px). | bottom: Frosted lawn (y 1000-1920); band holds frost.
- **Faces:** crow: (tiny, still).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the weak dawn sun behind the house: pale gold creeping onto the fence on 'frozen'
- **Colour:** FROZEN MORNING: pale pink-and-blue dawn, hoarfrost white, the sun low and weak behind the house; 32-33 the body black on white, the coldest frames; the house window still warm. (bake mood `cr_frozen_dawn`)
- **Drawings:** NEW yard frozen-morning state from the oak (hoarfrost, icicles, dawn); REUSE tiny crow from high (frost)
- **Actors at the cut:** crow = tiny_high_frozen
- **Clear of band:** Crow y 740-880; band holds frost.

### Shot 32  (1.65 s, frames 2990-3088)  TOP-DOWN AT THE FOOT OF THE POST: the crow lying in the snow, eyes closed

- **Idea:** Cut on 'fell': the crow already lies on its side in the snow at the foot of the post, eyes closed, wings loose, still.
- **Who / view:** Straight down at the foot of the post: the crow lying on its side in the snow, diagonal across the frame, head toward the upper left, eye CLOSED (a soft lid line), beak slightly open, one wing loose and a little spread, feet curled up; a shallow dent in the snow around it; the post's base and the bottom of the pickets cut by the top edge; frost glitter. No blood, no injury.
- **Place:** yard (top-down at the foot of the fence post, frozen morning). **Size / angle:** close: the body 560 px long, diagonal; top-down.
- **Bands:** top: The base of the post and the pickets from above (y 210-520). | middle: The body diagonal, head x 380, y 640, tail x 700, y 1020. | bottom: Untouched snow (y 1080-1920); band holds snow.
- **Faces:** crow: eyes closed, still.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the low sun behind the post (top of frame): a thin pale rim along the body
- **Colour:** FROZEN MORNING: pale pink-and-blue dawn, hoarfrost white, the sun low and weak behind the house; 32-33 the body black on white, the coldest frames; the house window still warm. (bake mood `cr_frozen_dawn`)
- **Big poses (own drawings):** crow DEAD lying on its side in the snow, eyes closed, top-down (NEW drawing, never the rig bent)
- **Drawings:** NEW crow lying dead on its side in the snow, eyes closed, top-down; NEW snow at the post foot from above (dent, frost glitter)
- **Actors at the cut:** crow = dead_topdown
- **Clear of band:** Body y 560-1060; band holds snow.

### Shot 33  (1.83 s, frames 3089-3198)  GROUND LEVEL IN THE SNOW: the body in the foreground, the warm window far behind

- **Idea:** And it didn't get up: at snow level, the still body lies in the foreground; far behind, the house window glows warm, and nobody comes out.
- **Who / view:** Lens lying on the snow: the crow's body across the lower foreground, three-quarter from its head end, eye closed, frost on the feathers, a thin pale-gold sun rim on its back; behind it, soft and far, the fence posts and the house front with the warm window and the shut green door. A snowflake lands on its folded wing.
- **Place:** yard (snow level at the foot of the post, toward the house, frozen morning). **Size / angle:** close: the body 640 px wide across the foreground; low (lens on the snow).
- **Bands:** top: The house front far and soft, the warm window (x 720, y 520). | middle: The fence posts receding. | bottom: The body across y 860-1240 with its head at x 300, y 980; band holds snow in front of it.
- **Faces:** crow: eyes closed.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the low sun behind the house far away: pale gold rim on the body's back
- **Colour:** FROZEN MORNING: pale pink-and-blue dawn, hoarfrost white, the sun low and weak behind the house; 32-33 the body black on white, the coldest frames; the house window still warm. (bake mood `cr_frozen_dawn`)
- **Big poses (own drawings):** crow DEAD lying, seen from snow level at the head end (NEW drawing)
- **Drawings:** NEW crow lying dead from snow level (three-quarter, head end); NEW yard from snow level toward the house (frozen morning)
- **Actors at the cut:** crow = dead_ground_34
- **Clear of band:** Body y 860-1240; band holds snow.

### Shot 34  (2.02 s, frames 3199-3319)  TOP-DOWN INSERT: the stone and the crow's wing tip a hand's width apart; the wind clears the snow off the stone

- **Idea:** The stone never touched it: the snow blows off the stone, clean and whole, a hand's width from the crow's wing tip.
- **Who / view:** Straight down, closer than 32: the crow's head (eye closed) and the tip of its wing at the upper left; a hand's width away at the lower right, a low mound of snow; on 'never' a breath of wind brushes the snow away and the stone shows, the flat warm-grey pebble with its pale band, clean and whole.
- **Place:** yard (top-down at the post foot, frozen morning sun). **Size / angle:** insert: the stone 220 px, the wing tip and head 500 px; top-down.
- **Bands:** top: The crow's head (eye closed) and wing tip (y 300-640). | middle: The mound, then the stone x 640, y 900 (220 px). | bottom: Snow (y 1060-1920); band holds snow.
- **Faces:** crow: eyes closed.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the low sun behind the post (top): glitter on the snow, a warm rim on the stone
- **Colour:** White snow under a pale low sun; the stone's warm grey the only warm thing near the body (34); 35 the empty post, cold, the warm window far behind. (bake mood `cr_frozen_sun`)
- **Big poses (own drawings):** crow dead head and wing tip, top-down closer
- **Drawings:** NEW crow dead head and wing tip, top-down close; REUSE the stone (clean) + NEW snow mound blowing off (3 drawings)
- **Actors at the cut:** crow = dead_head_wing_top; stone = under_mound
- **Swap drawings on beats:** stone -> revealed_clean (f3230)
- **Clear of band:** Crow head y 300-640; stone y 790-1010; band holds snow.

### Shot 35  (1.78 s, frames 3320-3426)  CLOSE ON THE EMPTY POST CAP: two grooves worn where the feet gripped all winter; the door far behind

- **Idea:** The grudge did: the empty post cap, two dark grooves worn into the wood where the crow's feet gripped it all winter, and beyond, soft, the shut green door.
- **Who / view:** At the height of the post cap: the frosted cap close and empty, two curved dark grooves worn into the wood where the toes held on, frost around them but not in them; beyond, soft, across the white lawn, the green door shut and the warm window. No crow.
- **Place:** yard (the post cap close, the door beyond, frozen morning). **Size / angle:** close: the post cap 700 px wide; eye level (post-cap height).
- **Bands:** top: The house front far and soft (y 300-640). | middle: The post cap with the grooves x 540, y 900 (700 px wide). | bottom: The post running down (y 1060-1920); band holds wood.
- **Faces:** none in the near frame; the house window (warm) stands for the boy's family. (Exception to 'every shot a face': an absence shot on the moral line.)
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the low sun behind the house: rim on the frosted post cap; the grooves dark
- **Colour:** White snow under a pale low sun; the stone's warm grey the only warm thing near the body (34); 35 the empty post, cold, the warm window far behind. (bake mood `cr_frozen_sun`)
- **Drawings:** NEW empty post cap with worn grooves, door beyond (frozen morning)
- **Actors at the cut:** post = grooves_empty
- **Clear of band:** Post cap y 760-1060; band holds wood.

### Shot 36  (2.67 s, frames 3427-3586)  HIGH THREE-QUARTER AT A KITCHEN TABLE: a man alone at night with a stone like the crow's

- **Idea:** Psychologists call this rumination: a man alone at his kitchen table at night stares at a stone under the lamp, then turns it over with his ball hand.
- **Who / view:** From high by the hanging lamp: the holder at a small table, chest-up, three-quarter front-right, charcoal beanie, navy coat still on with the collar up, shoulders hunched like the crow's, eyes down on the stone in front of him; both round ball hands on the table either side of it; a mug of cold tea; the dark window at the left edge. On 'rumination' his ball hand rolls the stone over (it sinks into the ball as he turns it) and sets it down.
- **Place:** kitchen (the holder at his table, night). **Size / angle:** medium: the holder chest-up 560 px wide, the stone on the table; high (from the lamp, looking down).
- **Bands:** top: The lamp's warm glow and shade at the top (x 600, y 260), the dark window top-left. | middle: His face x 600, y 660 (400 px); the stone x 520, y 960. | bottom: Table top, his ball hands and the mug (y 900-1240); band holds table front.
- **Faces:** holder: fixed, tired stare (the crow's glare in a person).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the hanging lamp behind and above his head: warm rim on the beanie and shoulders; the window cold
- **Colour:** THE HOLDER'S KITCHEN AT NIGHT (36-42): one warm hanging lamp, deep blue window, the replay in the glass drawn in cold grey (37-38) that flares warm on 'brand new' (40); 41 the time-lapse across his window; 43-45 the boy's house WARM AMBER (the warmest frames of the video); 46-47 the yard at night again, blue, the holder on the fence with frost, the window warm behind him: the coldest person in the warmest picture. (bake mood `cr_kitchen_night`)
- **Overlays:** source_tag 'Nolen-Hoeksema et al., 2008'
- **Big poses (own drawings):** holder seated at the table, high three-quarter front-right, hunched
- **Drawings:** NEW the HOLDER (ball head, charcoal beanie, navy coat collar up, grey scarf) turnaround in crow_cast.py style (C owns cast_C.py); NEW holder seated at the table, high three-quarter (2 drawings: still, turning the stone); NEW kitchen at night as one layout (table, hanging lamp, mug, window, sill)
- **Actors at the cut:** holder = table_hunch_34R; stone = on_table
- **Swap drawings on beats:** holder -> turn_stone (f3511)
- **Clear of band:** Face y 460-860; stone y 920-1000; hands y 900-1060; band holds table front; tag y 236.

### Shot 37  (1.48 s, frames 3587-3675)  OVER HIS SHOULDER TO THE DARK WINDOW: in the glass, a grey replay of a stone being thrown

- **Idea:** Replaying the same hurt: in the black window glass, over his own faint reflection, a cold grey figure throws a stone at him, then snaps back and throws it again.
- **Who / view:** Over the holder's right shoulder: his cheek and beanie at the near right; beyond, the black window pane with his own faint reflection, and inside the reflection a cold grey drawing of a person in the follow-through of an overarm throw (the composition of shot 1, but faceless and grey), a stone streak toward the viewer. It snaps back to the wind-up and throws again.
- **Place:** kitchen (over his shoulder to the window, night). **Size / angle:** medium: his head and shoulder near right (480 px), the window glass mid-left; eye level.
- **Bands:** top: The window frame and the lamp's reflection in the glass (y 210-460). | middle: The replay figure in the glass x 400, y 680 (300 px); his reflection behind it. | bottom: His shoulder and the sill (y 1000-1920); band holds coat.
- **Faces:** holder: (three-quarter rear) tense jaw; replay figure: faceless grey.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind him reflected in the glass; the cold replay as a glow in the pane
- **Colour:** THE HOLDER'S KITCHEN AT NIGHT (36-42): one warm hanging lamp, deep blue window, the replay in the glass drawn in cold grey (37-38) that flares warm on 'brand new' (40); 41 the time-lapse across his window; 43-45 the boy's house WARM AMBER (the warmest frames of the video); 46-47 the yard at night again, blue, the holder on the fence with frost, the window warm behind him: the coldest person in the warmest picture. (bake mood `cr_kitchen_night`)
- **Overlays:** source_tag 'Nolen-Hoeksema et al., 2008'
- **Big poses (own drawings):** holder rear three-quarter right at the window (over the shoulder); grey replay figure: wind-up and follow-through (faceless)
- **Drawings:** NEW holder over-the-shoulder rear three-quarter right at the window; NEW grey replay figure (2 drawings) + reflection layer; NEW kitchen window at night (glass, reflections)
- **Actors at the cut:** holder = ots_rear34R_window; replay = throw_follow_grey
- **Swap drawings on beats:** replay -> throw_cycle (f3631)
- **Clear of band:** Replay y 520-860; his head y 560-980; band holds coat.

### Shot 38  (1.80 s, frames 3676-3783)  LOW CLOSE ON HIS FACE by the glass: the replay's grey flicker crossing his eyes, again and again

- **Idea:** Again and again: close on his face lit by the cold flicker of the replay, his eyes following the throw's arc each time it repeats.
- **Who / view:** Close and slightly low: the holder three-quarter front-left, beanie, coat collar up to the jaw, eyes tracking off-frame left; a cold grey light passes across his face each time the replay throws (a moving band of light), the warm lamp rim behind him on the beanie.
- **Place:** kitchen (his face by the window, night). **Size / angle:** close: his head 520 px wide; low (slight).
- **Bands:** top: The lamp's warm rim behind his beanie (x 640, y 320). | middle: His face x 560, y 700 (520 px). | bottom: Coat collar and scarf (y 1000-1920); band holds scarf.
- **Faces:** holder: hurt, stuck.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind his head (warm rim) and the cold replay light crossing his face from the glass
- **Colour:** THE HOLDER'S KITCHEN AT NIGHT (36-42): one warm hanging lamp, deep blue window, the replay in the glass drawn in cold grey (37-38) that flares warm on 'brand new' (40); 41 the time-lapse across his window; 43-45 the boy's house WARM AMBER (the warmest frames of the video); 46-47 the yard at night again, blue, the holder on the fence with frost, the window warm behind him: the coldest person in the warmest picture. (bake mood `cr_kitchen_night`)
- **Overlays:** source_tag 'Nolen-Hoeksema et al., 2008'
- **Big poses (own drawings):** holder close three-quarter front-left from slightly low
- **Drawings:** NEW holder close three-quarter front-left (eye-track drawings: 3); NEW moving grey light band (keyed light)
- **Actors at the cut:** holder = close_34L_tracking
- **Clear of band:** Face y 440-960; band holds scarf.

### Shot 39  (1.43 s, frames 3784-3869)  CLOSE ON THE SILL: the stone gathering dust, a cobweb from the stone to the mug; his face soft behind

- **Idea:** The wound is old: the stone on the sill is grey with dust and a cobweb runs from it to the cold mug; behind them, soft, he still stares.
- **Who / view:** At sill height: the stone on the sill, dusty, a cobweb from it to the handle of an old mug with a dried tea ring, a dead leaf; behind, out of focus, the holder three-quarter front, still staring, the lamp behind his head.
- **Place:** kitchen (the windowsill insert, night). **Size / angle:** close: the stone 260 px on the sill, the mug, the cobweb; eye level (sill height).
- **Bands:** top: The lamp glow and his soft head behind (x 620, y 440, 300 px). | middle: The stone x 440, y 860 (260 px), the mug x 760, y 820, the cobweb between. | bottom: The sill edge and the wall (y 1000-1920); band holds wall.
- **Faces:** holder: (soft) the same stare.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind his soft head: warm rim, glow; the stone rimmed
- **Colour:** THE HOLDER'S KITCHEN AT NIGHT (36-42): one warm hanging lamp, deep blue window, the replay in the glass drawn in cold grey (37-38) that flares warm on 'brand new' (40); 41 the time-lapse across his window; 43-45 the boy's house WARM AMBER (the warmest frames of the video); 46-47 the yard at night again, blue, the holder on the fence with frost, the window warm behind him: the coldest person in the warmest picture. (bake mood `cr_kitchen_night`)
- **Overlays:** source_tag 'Witvliet et al., 2001'
- **Drawings:** NEW sill insert: dusty stone, cobweb, old mug, dead leaf; NEW holder soft behind (three-quarter front)
- **Actors at the cut:** holder = soft_behind_34; stone = dusty_sill
- **Clear of band:** Stone y 760-960; mug y 720-920; face y 300-580; band holds wall.

### Shot 40  (1.68 s, frames 3870-3970)  EXTREME CLOSE ON HIS EYES: the replay flares bright again in them, brand new

- **Idea:** But the pain feels brand new: in his eyes the replay flares back full and bright, as if it were happening now; he flinches.
- **Who / view:** His face filling the frame from just below, three-quarter front-left: brows, eyes and the top of the nose, the beanie edge at the top; in both eyes a small reflection of the grey throw; on 'brand' the reflection flares warm and bright and his brows knit, eyes squeezing a little (a flinch drawing).
- **Place:** kitchen (his eyes, extreme close, night). **Size / angle:** extreme close: his face 960 px wide (eyes and brows); low (slight).
- **Bands:** top: Beanie edge and brows (y 210-520). | middle: The eyes x 380 and x 720, y 700, with the reflections. | bottom: Cheeks and the nose (y 900-1920); band holds cheek.
- **Faces:** holder: pain, a flinch.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind him (rim on the beanie edge); the replay's flare in his eyes
- **Colour:** THE HOLDER'S KITCHEN AT NIGHT (36-42): one warm hanging lamp, deep blue window, the replay in the glass drawn in cold grey (37-38) that flares warm on 'brand new' (40); 41 the time-lapse across his window; 43-45 the boy's house WARM AMBER (the warmest frames of the video); 46-47 the yard at night again, blue, the holder on the fence with frost, the window warm behind him: the coldest person in the warmest picture. (bake mood `cr_kitchen_flare`)
- **Overlays:** source_tag 'Witvliet et al., 2001'
- **Big poses (own drawings):** holder extreme close eyes, three-quarter front-left (still, flinch)
- **Drawings:** NEW holder extreme close eyes (still and flinch) with replay reflections
- **Actors at the cut:** holder = eyes_ecu_34L
- **Swap drawings on beats:** holder -> eyes_flinch_flare (f3925)
- **Clear of band:** Eyes y 600-800; band holds cheek.

### Shot 41  (1.35 s, frames 3971-4051)  FROM OUTSIDE HIS WINDOW, THE TIME-LAPSE: days and nights swing past; he does not move (the rhyme of 15)

- **Idea:** Every day: from outside his kitchen window, day and night swing across the wall while he sits in the same hunch at the table with the stone (as the crow did).
- **Who / view:** From outside his window: the brick wall around the frame, the glass with his figure inside at the table, three-quarter front-left, hunched, the stone in front of him, the lamp above; the light outside swings: grey day, blue night (the lamp warm inside), grey day; he does not move.
- **Place:** kitchen (from outside the window, day/night cycling). **Size / angle:** medium: the window and the holder at the table (head 300 px); eye level.
- **Bands:** top: Brick wall and the gutter (y 210-420), the light changing. | middle: The window x 540, y 760; his head x 560, y 700 (300 px). | bottom: The wall below the sill and a snowy ledge (y 1100-1920); band holds brick.
- **Faces:** holder: frozen stare.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind him inside the room (warm) against the cycling outside light
- **Colour:** THE HOLDER'S KITCHEN AT NIGHT (36-42): one warm hanging lamp, deep blue window, the replay in the glass drawn in cold grey (37-38) that flares warm on 'brand new' (40); 41 the time-lapse across his window; 43-45 the boy's house WARM AMBER (the warmest frames of the video); 46-47 the yard at night again, blue, the holder on the fence with frost, the window warm behind him: the coldest person in the warmest picture. (bake mood `cr_kitchen_timelapse`)
- **Overlays:** source_tag 'Witvliet et al., 2001'
- **Big poses (own drawings):** holder at the table through the window, three-quarter front-left
- **Drawings:** NEW kitchen window from outside (brick, glass, day/night states); NEW holder hunched at the table seen through the glass
- **Actors at the cut:** holder = table_hunch_through_glass
- **Clear of band:** Head y 550-850; band holds brick.

### Shot 42  (1.32 s, frames 4052-4130)  TABLE-LEVEL INSERT: his ball hand pressed over the stone, his face beyond

- **Idea:** Holding a grudge: at table level, his ball hand is pressed down over the stone as if it might be taken; beyond it, his face, staring.
- **Who / view:** Lens on the table top: his round ball hand big in the foreground, pressed down over the stone so only its pale band shows under the edge (held props sink into the ball), the coat cuff; beyond, a little soft, his face three-quarter front, eyes on his hand; the lamp behind him.
- **Place:** kitchen (the table top at table level, night). **Size / angle:** insert: the ball hand and stone 520 px, his face soft beyond; eye level (table top).
- **Bands:** top: Lamp glow behind his head (x 600, y 320). | middle: His face x 600, y 600 (300 px), soft. | bottom: The ball hand over the stone x 480, y 980 (520 px), the cuff (y 900-1200); band holds the table top.
- **Faces:** holder: possessive stare.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind his head: rim on the ball hand and the stone's band
- **Colour:** THE HOLDER'S KITCHEN AT NIGHT (36-42): one warm hanging lamp, deep blue window, the replay in the glass drawn in cold grey (37-38) that flares warm on 'brand new' (40); 41 the time-lapse across his window; 43-45 the boy's house WARM AMBER (the warmest frames of the video); 46-47 the yard at night again, blue, the holder on the fence with frost, the window warm behind him: the coldest person in the warmest picture. (bake mood `cr_kitchen_night`)
- **Big poses (own drawings):** holder's ball hand pressed over the stone (table level) with face beyond
- **Drawings:** NEW ball hand pressed over the stone at table level, face beyond
- **Actors at the cut:** holder = hand_over_stone
- **Clear of band:** Hand y 820-1180; face y 450-750; band holds table.

### Shot 43  (1.73 s, frames 4131-4234)  HIGH OVER THE BOY'S BED: asleep, warm, smiling, the frosted window behind

- **Idea:** Doesn't punish the one who hurt you: the boy sleeps warm under a quilt, smiling; outside his frosted window, the fence.
- **Who / view:** From above the bed: the boy asleep on his pillow, three-quarter front, eyes closed in a contented smile, the red bobble cap on the bedpost, a warm quilt, a small night light; behind the bed the frosted window with the yard and the fence faint below.
- **Place:** house_in (the boy's bedroom, night, warm). **Size / angle:** close: the boy's head and the quilt, 600 px wide; high (from above the bed).
- **Bands:** top: The frosted window and the fence beyond (y 210-480). | middle: His face x 560, y 700 (380 px). | bottom: The quilt (y 900-1920); band holds quilt.
- **Faces:** boy: peaceful sleep, smiling.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the night light behind the bed and the frosted window behind him: warm rim on his hair and the quilt
- **Colour:** THE HOLDER'S KITCHEN AT NIGHT (36-42): one warm hanging lamp, deep blue window, the replay in the glass drawn in cold grey (37-38) that flares warm on 'brand new' (40); 41 the time-lapse across his window; 43-45 the boy's house WARM AMBER (the warmest frames of the video); 46-47 the yard at night again, blue, the holder on the fence with frost, the window warm behind him: the coldest person in the warmest picture. (bake mood `cr_house_warm`)
- **Big poses (own drawings):** boy asleep in bed from above (2 drawings)
- **Drawings:** NEW boy's bedroom at night (bed, quilt, night light, frosted window, cap on bedpost); NEW boy asleep from above (still and turned)
- **Actors at the cut:** boy = asleep_34_pillow
- **Swap drawings on beats:** boy -> sleep_turn (f4180)
- **Clear of band:** Face y 520-880; band holds quilt.

### Shot 44  (1.60 s, frames 4235-4330)  THE STAKE-OUT CAMERA (fifth use), the post EMPTY: the family laughing at the table in the warm window

- **Idea:** They're inside, warm: the stake-out frame with no crow on the post; in the window, the boy and his family laugh at their table in amber light.
- **Who / view:** STAKEOUT_CAM exactly: the near-left post empty with its two grooves and a little snow; across the snowy lawn, the window lit amber, the boy, mum and dad at the table, chest-up, three-quarter, laughing; the feeder outside the window.
- **Place:** yard (STAKEOUT_CAM, winter night, the window lit). **Size / angle:** medium: the empty post near left; the window with the family mid-right; high (slight: STAKEOUT_CAM).
- **Bands:** top: The roof and the night sky (y 210-480). | middle: The window x 820, y 700 with the family (heads 90-110 px); the empty post x 300, y 760. | bottom: Snow (y 1000-1920); band holds snow.
- **Faces:** family: laughing.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the warm window behind the empty post (the room lamp behind the family): rims on them; moon fill
- **Colour:** THE HOLDER'S KITCHEN AT NIGHT (36-42): one warm hanging lamp, deep blue window, the replay in the glass drawn in cold grey (37-38) that flares warm on 'brand new' (40); 41 the time-lapse across his window; 43-45 the boy's house WARM AMBER (the warmest frames of the video); 46-47 the yard at night again, blue, the holder on the fence with frost, the window warm behind him: the coldest person in the warmest picture. (bake mood `cr_yard_night_warm`)
- **Big poses (own drawings):** the family at the table through the window (stake-out camera)
- **Drawings:** NEW mum and dad (cast) + family at the table through the window from STAKEOUT_CAM (2 drawings); NEW empty post with grooves (stake-out camera, night)
- **Actors at the cut:** family = table_window
- **Swap drawings on beats:** family -> laugh_lean (f4295)
- **Clear of band:** Family y 640-780; post y 600-1100; band holds snow.

### Shot 45  (1.43 s, frames 4331-4416)  INSIDE AT THE TABLE, EYE LEVEL: the family's evening, the feeder busy outside the window

- **Idea:** Living their life: inside at the table, the boy laughs with a mug of cocoa between his mum and dad; outside the window the feeder is busy with birds.
- **Who / view:** At the table at eye level: the boy chest-up front right, three-quarter front-left, laughing, a mug of cocoa in both ball hands; mum (sage cardigan, bun) and dad (plum jumper, glasses) overlapping behind at the left, laughing; behind them the window, dark blue outside, the feeder with two sparrows on it.
- **Place:** house_in (the front room table, night, warm). **Size / angle:** medium: the boy chest-up front right (480 px), mum and dad behind and to the left; eye level.
- **Bands:** top: The window with the feeder and sparrows (y 260-560), the lamp. | middle: Boy's face x 700, y 760 (380 px); mum x 300, y 620; dad x 480, y 560. | bottom: Table, cocoa, plates (y 1000-1920); band holds table.
- **Faces:** boy, mum, dad: warm laughter.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind the family: warm rims; the window cool behind
- **Colour:** THE HOLDER'S KITCHEN AT NIGHT (36-42): one warm hanging lamp, deep blue window, the replay in the glass drawn in cold grey (37-38) that flares warm on 'brand new' (40); 41 the time-lapse across his window; 43-45 the boy's house WARM AMBER (the warmest frames of the video); 46-47 the yard at night again, blue, the holder on the fence with frost, the window warm behind him: the coldest person in the warmest picture. (bake mood `cr_house_warm`)
- **Big poses (own drawings):** boy at the table with cocoa (three-quarter front-left); mum and dad at the table (three-quarter)
- **Drawings:** NEW boy at the table laughing with cocoa; NEW mum and dad at the table laughing; NEW house_in table and window at night (feeder outside)
- **Actors at the cut:** boy = table_cocoa_laugh; family = laugh_behind
- **Clear of band:** Faces y 440-960; band holds table.

### Shot 46  (2.15 s, frames 4417-4545)  THE STAKE-OUT CAMERA (sixth use): a PERSON on the fence in the crow's hunch, frosted, staring at the warm window

- **Idea:** The one freezing on the fence: the stake-out frame again, but on the crow's post sits the holder in the crow's exact hunch, frost on his shoulders, staring at the warm window.
- **Who / view:** STAKEOUT_CAM exactly: on the near-left post, the holder perched in the crow's stake-out hunch (shoulders up to the ears, head pulled low, leaning forward over the rail, coat collar up like folded wings), three-quarter rear-left with the head in profile toward the house (cheek, eye and nose show), frost on his beanie and shoulders, breath fog; across the lawn, the warm window with the family.
- **Place:** yard (STAKEOUT_CAM, winter night). **Size / angle:** medium: the holder near left 540 px, the warm window beyond; high (slight: STAKEOUT_CAM).
- **Bands:** top: Roof and night sky (y 210-480). | middle: His head x 300, y 620 (300 px); the window x 820, y 700. | bottom: The fence and the snow (y 980-1920); band holds snow.
- **Faces:** holder: frozen, fixed stare (the crow's).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the warm window behind him across the lawn + the moon: a warm-and-cold rim on his beanie and shoulders
- **Colour:** THE HOLDER'S KITCHEN AT NIGHT (36-42): one warm hanging lamp, deep blue window, the replay in the glass drawn in cold grey (37-38) that flares warm on 'brand new' (40); 41 the time-lapse across his window; 43-45 the boy's house WARM AMBER (the warmest frames of the video); 46-47 the yard at night again, blue, the holder on the fence with frost, the window warm behind him: the coldest person in the warmest picture. (bake mood `cr_yard_night_cold`)
- **Big poses (own drawings):** holder perched on the fence in the crow's hunch (stake-out camera)
- **Drawings:** NEW holder perched on the fence post in the crow's hunch, frost (stake-out camera)
- **Actors at the cut:** holder = fence_crow_hunch
- **Clear of band:** Holder y 450-1000; band holds snow.

### Shot 47  (1.08 s, frames 4546-4610)  LOW CLOSE ON HIS FROSTED FACE on the fence: 'is you'

- **Idea:** Is you: close and slightly low on his frosted face, the warm window reflected small in his eye, like the boy was in the crow's.
- **Who / view:** Close, slightly from below: the holder three-quarter front-right on the fence, frost on his brows, beanie and collar, breath fog, eyes fixed off-frame right on the house; a tiny warm window reflected in his eye (the rhyme of the boy in the crow's eye in 4).
- **Place:** yard (the holder on the fence, close, winter night). **Size / angle:** close: his head 560 px wide; low (slight).
- **Bands:** top: The night sky and snowfall (y 210-440). | middle: His face x 520, y 700 (560 px). | bottom: Coat collar and the rail (y 1000-1920); band holds coat.
- **Faces:** holder: frozen stare.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the warm window behind and to the right: warm rim on his cheek; moonlight frost glitter
- **Colour:** THE HOLDER'S KITCHEN AT NIGHT (36-42): one warm hanging lamp, deep blue window, the replay in the glass drawn in cold grey (37-38) that flares warm on 'brand new' (40); 41 the time-lapse across his window; 43-45 the boy's house WARM AMBER (the warmest frames of the video); 46-47 the yard at night again, blue, the holder on the fence with frost, the window warm behind him: the coldest person in the warmest picture. (bake mood `cr_yard_night_cold`)
- **Big poses (own drawings):** holder close three-quarter front-right on the fence, frosted
- **Drawings:** NEW holder close on the fence, frosted, window reflected in the eye
- **Actors at the cut:** holder = fence_close_frost
- **Clear of band:** Face y 420-980; band holds coat.

### Shot 48  (1.22 s, frames 4611-4683)  WARM CAFE, EYE LEVEL: three friends laughing; the door bell jingles; one friend snaps into the crow's lock-on

- **Idea:** Send this to the friend: in a warm cafe three friends laugh; the bell over the door jingles as someone comes in, and their friend in the navy coat snaps into the crow's one-eyed lock-on.
- **Who / view:** At the cafe table at eye level: the holder front right, chest-up, three-quarter front-left, navy coat, charcoal beanie, mug in a ball hand; behind and overlapping at the left the three friends (coral, lilac, teal) laughing; the door with a brass bell on a curl above it at the upper left; snow outside the window; string lights. On 'friend' his ball head snaps to the crow's 70-degree tilt: one eye wide, the other narrowed, shoulders hunched up like folded wings, collar up, staring at the door.
- **Place:** cafe (the table by the window, snowy evening). **Size / angle:** medium: the holder chest-up front right (520 px), three friends overlapping behind left; eye level.
- **Bands:** top: The door and the bell swinging (x 260, y 300); string lights. | middle: Holder's face x 700, y 720 (400 px); friends' heads x 220-480, y 560-640. | bottom: Table, mugs and the small grey pebble by his mug (pause-reward) (y 1000-1240); band holds table front.
- **Faces:** friends: laughing; holder: LOCK-ON glare.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the string lights and the snowy window behind the friends: warm rims, glow, haze
- **Colour:** THE CAFE: warm amber and coral, string lights behind every head, blue snow outside the window; the holder's navy coat the one dark shape. (bake mood `cr_cafe_warm`)
- **Big poses (own drawings):** holder at the cafe table, relaxed (three-quarter front-left); holder HUMAN LOCK-ON (70-degree tilt, one eye, shoulders up)
- **Drawings:** NEW cafe (table by the window, door with a brass bell, string lights, snow outside); NEW three cafe friends (coral, lilac, teal) laughing, overlapping; NEW holder at the cafe: relaxed and HUMAN LOCK-ON; NEW door bell (3 swing drawings); REUSE the stone as the small pebble by his mug
- **Actors at the cut:** holder = cafe_34L_relaxed; friends = laugh_overlap; bell = still
- **Swap drawings on beats:** bell -> swing (f4636); holder -> human_lockon (f4657)
- **Clear of band:** Bell y 260-360; holder face y 520-920; friends y 460-760; pebble y 1060-1100; band holds table front.

### Shot 49  (2.00 s, frames 4684-4803)  CLOSE ON THE LOCKED-ON FRIEND: one eye on the door, the laughter going on without him

- **Idea:** Who still can't let it go: close on him in the lock-on, one eye fixed on the door; a friend nudges him laughing and he doesn't move; snow keeps falling outside.
- **Who / view:** Close: the holder in the lock-on, head tilted about 70 degrees, one eye wide with a crisp catchlight, the other narrowed, shoulders up to the ears, coat collar up like folded wings, staring at the door off-frame left; behind him soft, the friends laughing, one leans in and nudges his arm with a ball hand; snow outside the window behind.
- **Place:** cafe (close on the holder, the friends soft behind). **Size / angle:** close: his head and hunched shoulders 600 px wide; eye level.
- **Bands:** top: The window with falling snow and string lights (y 210-460). | middle: His face x 560, y 700 (440 px), the tilted head. | bottom: His hunched shoulders and the table edge (y 980-1240); band holds coat and table.
- **Faces:** holder: lock-on glare; friends: laughing.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the string lights behind his head: warm rim on the tilted beanie; snow-blue window glow
- **Colour:** THE CAFE: warm amber and coral, string lights behind every head, blue snow outside the window; the holder's navy coat the one dark shape. (bake mood `cr_cafe_warm`)
- **Big poses (own drawings):** holder HUMAN LOCK-ON close (three-quarter front-left, tilted)
- **Drawings:** NEW holder human lock-on close (2: hold, narrowed); NEW friend nudging (soft, behind)
- **Actors at the cut:** holder = human_lockon_close; friends = soft_laugh
- **Swap drawings on beats:** friends -> nudge (f4732); holder -> lockon_narrow (f4732)
- **Clear of band:** Face y 480-920; shoulders y 900-1240; band holds coat.

## Questions and checks

1. Order of work: A first delivers crow_cast.py with the cast sheet (crow views + lock-on + condition stages, boy turnaround, the yard from STAKEOUT_CAM in the six season states, PAL) - B and C start their own sets meanwhile and wait for the sheet before drawing the crow. The lead gates every sheet (no sample frames to the user).
2. The G12 payoff needs the human lock-on to read as the crow's pose (Memer's worry 3): C draws a two-frame sheet (A's crow lock-on from shot 13 beside the holder's lock-on from 48) for the lead before rendering 48-49.
3. The dead crow (32-34) is a NEW drawing in three views on A's Crow model (cond='dead'); C asks A for any model change, never bends the perched rig.
4. Shot 29 must match shot 4's framing exactly (cam_key ecu_eye_profile): B imports A's shot-4 eye drawing parameters.
5. Shot 35 has no face (an absence shot); if the lead wants a face in every shot, C adds the crow's closed eye at the lower left (from 34's drawing).
6. Night shots (27-30, 36-42, 44, 46-47): mean brightness 30 or more; moon bounce off the snow and the warm window carry it.
