# friends: drawings for the Artists

From the Director, 2026-12-11. Shot list: `video/friends/shotlist.md` (`shotlist_full.json`). Look: the depthlight look of crab_pulls, fish_market, dog_farmer and old_mountain (this video's helpers are already copied into `build/friends_cast.py`): white ball heads with dot eyes and lids, round ball hands, painted planes with soft form shading, a warm ink line, the source BEHIND the subject (glow, haze, rays, rim) with a warm front fill, one fixed grade baked per shot. Motion: `motion_notes.md` and the Memer's acting notes (`meme_plan.md`).

**House rules for every shot.** Characters REDRAWN for each shot's camera ('Who / view'), never one rig tilted or warped. **Big figures**: the hero is 35-60 % of the frame width (the shot's `hero` field; flagged exceptions: 2 toe cam, 17 and 26 over-the-shoulder, 23 split, 37 phone near, 46 group from high, 49 the one wide, 51 the knot push-in at 60 %+); people CHEST-UP with the body running off the frame bottom. **Every shot has a face; never a blank back of head**: every rear three-quarter shows cheek, ear and brow (Max: a cheek mark; Theo: the beanie's edge; SELFIE: the hat brim). **Round ball hands**, no digits; held props sink into the ball (the rope, the phone, the mug, the cake, the box, the key). **Readable text only in captions, the two source tags, THE ONE BUBBLE 'I'm not okay' (18) and the dashboard clock '4:00' (8)** (lead): no letters, numbers, signs, labels, brands or logos anywhere else; NO phone-app chat screens: phones show a blank glow; replies are a glance icon (19), a heart (21) and blank bubbles (23). **The rope world** (A's RopeWorld) is a LOW bank (about 1 m) over a SHALLOW pond with the duck standing ankle-deep and reeds: never height, drops, clouds below, bridges, rooftops, windows, tracks or deep water; Max is calm and never shown falling in, wet or hitting anything; R_CAM is LOCKED. **THE ROPE** reads at 270x480: a thick warm-ink outline, >= 27 px where it passes Max, ONE forest-green tracer strand >= 6 px, fat fray tufts (40 px+) with an ink tick; test frames 4, 24 and 51 at 270x480 FIRST. **Costume continuity** (`friends_cast` switches only: `look=`, `season=`, `key=`, `rope_state(...)`): Max coral always (warm: charcoal hoodie; pyjamas 7-8; worn 12-34; feet 35-41: dark navy shirt) - white captions never sit on white cloth; Theo forest green with the beanie (grey canvas jacket in winter), the carabiner key; each of the six one mark and one prop, the same in every shot, and no prop a character never owns; party hats cyan, yellow, blue, pink, violet, orange (never green or red). **Lessons from crab, fish, dog_farmer and old_mountain:** (1) LATCH SWAPS ONLY: no dissolve between poses, ever; entrances are latches (the figure whole in one drawing); run `shotutil.pop_scan` AND `shotutil.ghost_scan` on every sheet; (2) key gags land 0-3 f BEFORE the stressed vowel (beats already set so); (3) backlit figures get a front-side fill, catchlights and a brow rim (golden hour, the club, the summer window); (4) flat skies, walls and water fail the 4 % flat gate: cloud bands, haze, grass strokes, ripples, plaster and wood texture planned from the start (`shotutil.flat_gate`); (5) light changes inside a shot (12, 13, 14, 24, 31) are fitted in linear light and keep 45 %+ of the start brightness; night mean >= 30; (6) blacks: luma p0.5 <= 13, the darkest 2 % < 20 per channel and neutral (`shotutil.blacks`, `shotutil.neutral_darks`); edge black rows lifted in the shot's own shade colour (`shotutil.lift_rows`); (7) hands, props and chins out of y 1290-1440 at the LARGEST camera scale of the shot, checked through the shot camera (`shotutil.band_hits`); (8) red caption words over a cool or dark field for their WHOLE span (`shotutil.red_field`): LET GO 229-312 (3), OKAY 1609-1674 (18), SOON 2133-2236 (24), REAL 4192-4250 (44), WON'T 4788-4897 (51); (9) lying figures (30) need clear cues (pillow, couch arm, blanket fold); (10) falling bodies and props travel on frame-by-frame paths (2, 4, 39, 48); (11) the running prop's payoff gets its own push-in (51) and the hands sit BESIDE it, never over it. **Grade:** one fixed grade per shot (`friends_cast.grade_params` -> `grade_clamp` -> `finish`), black point <= .05, gamma .45-2.6; `grade.SHOT_FRIENDS` is None for every shot. **Bake cache:** keyed on `friends_cast.cast_hash()` + `shotutil.consts_key(globals())`. Caption band y 1290-1440 holds nothing the story needs; safe box x 60-960, y 210-1600.

Split by world so each artist owns whole places and models: A = shots 1, 2, 3, 4, 24, 25, 26, 45, 46, 47, 48, 49, 50, 51, 52 (55 NEW items); B = shots 5, 6, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 42 (66 NEW items); C = shots 7, 8, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 43, 44 (65 NEW items).

## Shared models (one owner; the others import read-only and ask the owner for changes)

| Model | Owner | File | Used by |
|---|---|---|---|
| Max (every look: warm, pyjamas, worn, feet), Theo (winter jacket, snow, knot), the six (marks, props, hats), the duck and ducklings | A | friends_cast.py | A, B, C |
| THE ROPE (rope_state: frays, cobwebs, slack, snow, knot), the knot, the key on its rope-cord loop, the phone, the bubble and icons, the props | A | friends_cast.py | A, B, C |
| THE ROPE WORLD as ONE 3D layout, ROPE_CAMS x ROPE_TOD | A | friends_cast.RopeWorld | A (1-4, 24-26, 45-52) |
| THE BISTRO | A | friends_cast.Bistro | B (5, 6, 9, 42) |
| THE CAR | A | friends_cast.Car | C (7, 8, 32-34) |
| MAX'S STUDIO + steps | A | friends_cast.MaxFlat | B (14, 15) |
| THEO'S FLAT (couch, lamp, calendar) | A | friends_cast.TheoFlat | C (30, 31) |
| MAX'S NEW FLAT (steps, door, kitchen, THE PARTY WINDOW) | A | friends_cast.NewFlat | C (35-41) |
| THE BUS SHELTER | B | cast_B.py (Shelter) | B (16-18), C (27-29, 43-44) |
| office, stairwell, GAMER's flat, SELFIE's mirror, gym, dance floor, café | B | cast_B.py | B |
| PAL (one palette for every shared place) | Director (A may refine values once, then frozen) | friends_cast.PAL | everyone |

## Batch A: Artist A - the rope world: the hook (1-4, FIRST FRAME), Soon never came (24), the reveal of Theo (25-26, MAIN TURN) and the lesson (45-52: the knot REVEAL and the LAST FRAME on frame 1's lens); OWNS build/friends_cast.py: Max in every look, Theo, the six with marks, props and party hats, the duck and ducklings, THE ROPE with `rope_state`, the knot, the key loop, the phone, the bubble and icons, the props, THE ROPE WORLD as one 3D layout with named cameras, and the Bistro, Car, MaxFlat, TheoFlat and NewFlat as layouts with named cameras (B and C import them read-only)

**Sets:** THE ROPE WORLD (one 3D layout with ROPE_CAMS and ROPE_TOD) and the five sets for others as layouts with named cameras: Bistro (BOOTH_EYE, TABLE_HIGH, CAKE_SIDE, CAKE_REVERSE), Car (CURB_LOW, PASSENGER_SIDE, DRIVER_SWAP, THEO_PROFILE, WALLET_CLOSE), MaxFlat (BOX_SIT, STEPS_OUT), TheoFlat (COUCH_LAMP, COUCH_HIGH), NewFlat (STEPS_LOW, DOOR_KEY, COUNTER_LOW, KITCHEN_WIDE, SMILE_CLOSE, TURN_WALK). Order: cast sheet + rope test at 270x480 first, then Bistro (B needs it first) and Car (C needs it first), then the RopeWorld, then MaxFlat, TheoFlat, NewFlat.

**Cast and props to build:** the whole shared cast first (cast sheet: Max in warm, pyjamas, worn and feet; Theo plain and winter; the six with marks and props and party hats; the duck and ducklings), THE ROPE at 270x480 FIRST (frames 4, 24, 51: tufts, cobwebs, knot, the 6 px green strand), the key loop, the phone, the bubble, then the layouts, then shots 1-4, 24-26, 45-52.

### Shot 1  (2.20 s, frames 0-131)  R_CAM, LOCKED (the one rope-world lens): low over the shallow water a step off the bank, looking up-left at the bank; MAX chest-up big in the lower left foreground; the rope runs up from his hands to the bank edge and away in a diagonal through the line, the willow top left; the bank's cool shadow fills the water across the bottom; frame 0: the heroic tug line, every distraction already planted

- **Idea:** Frame 0 is a heroic team pose that is only as strong as its most distracted member: seven lean back on one rope in golden light, Max hangs grinning below them, and every friend's hobby prop is already in the picture (the shaker swinging, the ring light lit, the watch glowing, the boba on the grass, the console dangling, the headphones round a neck). The last holder is half hidden behind the willow.
- **Who / view:** From low over the shallow water: MAX chest-up at the lower left, three-quarter front-right, both ball hands on the rope above his head, his trainers braced against the 1 m muddy bank face below frame, grinning up, cheek marks bright, curls lit gold. The rope runs up from his hands over the grassy bank lip and away along the bank in a diagonal to the top left through the line: GYM (front, biggest, cyan sweatband, shaker swinging on its strap), SELFIE (ring light lit on her wrist), SUIT (watch glowing), BOBA (his cup on the grass by his foot), GAMER (console dangling), BEATS (headphones round her neck), all leaning back heroically, jaws set, jackets lifting in the breeze; last, far top left, a figure half behind the willow trunk with a hanging branch over the face (Theo, unreadable). Below Max, the duck stands ankle-deep in the reeds.
- **Place:** rope (R_CAM, golden). **Size / angle:** medium: Max chest-up 500 px wide lower left; the line of seven receding from 300 px heads to 90 px; low (lens 30 cm over the water, looking up at the bank).
- **Bands:** top: The line of seven receding along the bank to the willow (y 210-640), the low sun behind the willow as a gold glow. | middle: Max's face x 330, y 760 (300 px); the rope from his hands (y 520) up to the bank lip at x 560, y 600. | bottom: Max's jacket and charcoal hoodie to y 1240; below, his dark jeans and the water in the bank's cool shadow; the duck at x 820, y 1180.
- **Faces:** Max: trusting grin; the line: heroic set jaws (comic), GYM the most heroic.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the low gold sun BEHIND the willow and the line (rim on every head and the rope), warm bounce from the water on Max's face
- **Colour:** GOLDEN HOUR in the rope world: low sun behind the willow, gold rim on every head, the bank's COOL TEAL SHADOW on the water under it (the caption field under LET GO); the friends' line warm, Max's coral the hottest point. (bake mood `fr_rope_golden`)
- **Big poses (own drawings):** Max hanging, feet braced on the bank face, both hands on the rope overhead, three-quarter front-right, from low; the six in the heroic tug line (each with its prop), from low; the six heave drawing
- **Drawings:** NEW ROPE WORLD layout (friends_cast.RopeWorld) with camera R_CAM, light golden; NEW Max hanging/braced, warm look, from low; NEW the six in the tug line with props planted; NEW the line heave drawing; NEW Theo hidden behind the willow branch; NEW the rope (frays 0) with the green tracer; NEW the mallard standing ankle-deep
- **Actors at the cut:** max = hang_brace_34FR_low; line = tug_heroic; theo = hidden_willow; rope = taut_f0; duck = stand_ankle_down
- **Swap drawings on beats:** line -> tug_peak (f82)
- **Clear of band:** Max's face y 610-910; hands and rope y 470-600; jacket ends y 1240; the band y 1290-1440 holds his dark jeans and the cool-shadowed water only.

### Shot 2  (1.52 s, frames 132-222)  TOE CAM: lens just above the water at the foot of the bank; Max's white trainers braced on the muddy bank face fill the upper middle, the duck ankle-deep in the reeds below them; on 'slipped' the trainers skid off and dangle

- **Idea:** The slip is told by feet: on 'slipped' Max's trainers skid off the wet bank face and dangle in the air over ankle-deep water; a clump of mud plops beside the duck, which looks up. Nothing is high; the water is shallow.
- **Who / view:** Lens 10 cm over the water at the foot of the 1 m bank: the muddy bank face with grass roots fills the top half; Max's two white trainers and dark jeans to the knee braced flat against it (upper middle), a dark rope shadow across the mud; below, the shallow water in the bank's cool shadow, reeds left and right, the mallard standing ANKLE-DEEP in profile at the lower right (water at its ankles, bottom pebbles visible through the water). The slip drawing: both trainers off the bank face, dangling 20 cm over the water, toes down, laces flying, a mud clump falling; the duck's head turned up, one eye on the trainers.
- **Place:** rope (TOE_CAM, golden). **Size / angle:** close: the trainers 420 px wide, the duck 320 px; low (lens 10 cm above the water).
- **Bands:** top: The grassy bank lip and the rope's shadow (y 210-420). | middle: The trainers on the bank face x 540, y 640; the duck's head x 760, y 1020. | bottom: The shallow water in cool shade, reeds; the band holds water and reed stems only.
- **Faces:** the duck: flat stare, then looking up (animal reaction).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the gold sun BEHIND the bank top, rim on the trainers' edges and the grass lip; the water cool in the bank's shadow
- **Colour:** GOLDEN HOUR in the rope world: low sun behind the willow, gold rim on every head, the bank's COOL TEAL SHADOW on the water under it (the caption field under LET GO); the friends' line warm, Max's coral the hottest point. (bake mood `fr_rope_golden`)
- **Big poses (own drawings):** Max's trainers braced on the bank face (insert); Max's trainers dangling (insert); the duck looking up
- **Drawings:** NEW camera TOE_CAM in the RopeWorld; NEW trainers braced + dangling (two drawings); NEW the duck profile + look-up; NEW mud clump falling (path)
- **Actors at the cut:** feet = braced_on_bank; duck = stand_ankle_profile; rope = shadow_only
- **Swap drawings on beats:** feet -> dangle (f175); duck -> look_up (f175)
- **Clear of band:** Trainers y 520-760; the duck y 900-1240; the band y 1290-1440 holds cool-shadowed water and reed stems only.

### Shot 3  (1.48 s, frames 223-311)  LINE FRONT: on the bank top at eye level, a step in front of the line, GYM chest-up big at the front of the rope with SELFIE behind him; the willow's shade over both

- **Idea:** The first exit: on 'go' GYM, the strongest, lets go to shake his shaker with both hands; a fat fray tuft bursts on the rope where his hands were, and the rope slides past SELFIE's hands.
- **Who / view:** On the bank top, eye level, in the willow's moving shade: GYM chest-up big at the right, three-quarter front-left, cyan sweatband, grey sleeveless hoodie, big arms, both ball hands on the rope at chest height, jaw set, the shaker swinging on its strap at his hip; SELFIE behind him at the left, lime bucket hat, lilac puffer, ring light lit on her wrist, holding the rope. The rope runs across the middle from the lower left to the right edge. The release drawing: GYM's hands off the rope, both ball hands round the shaker, shaking it at his ear, eyes shut, blissful; a fat tan fray tuft bursting at the spot on the rope where his hands were; the rope 8 px further toward the edge.
- **Place:** rope (LINE_FRONT, golden, willow shade). **Size / angle:** close: GYM chest-up 480 px wide, SELFIE behind 300 px; eye (lens at their chest height on the bank).
- **Bands:** top: Leaves of the willow and the warm sky beyond (y 210-430). | middle: GYM's face x 640, y 600 (290 px); SELFIE's face x 300, y 560; the rope y 820. | bottom: GYM's grey hoodie in the willow's cool shade down to the bottom; the band holds the shaded hoodie only.
- **Faces:** GYM: heroic set jaw, then blissful eyes-shut shaking; SELFIE: holding on, a sideways glance.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the gold sun BEHIND them through the willow (rim on GYM's arms and sweatband), the willow's cool shade across their chests
- **Colour:** GOLDEN HOUR in the rope world: low sun behind the willow, gold rim on every head, the bank's COOL TEAL SHADOW on the water under it (the caption field under LET GO); the friends' line warm, Max's coral the hottest point. (bake mood `fr_rope_golden`)
- **Big poses (own drawings):** GYM tugging, three-quarter front-left, eye level; GYM shaking his shaker, eyes shut; SELFIE tugging behind
- **Drawings:** NEW camera LINE_FRONT in the RopeWorld with the willow shade; NEW GYM tug + shake drawings; NEW SELFIE tug (back of the line); NEW fray tuft burst
- **Actors at the cut:** gym = tug_34FL_eye; selfie = tug_back; rope = taut_f0
- **Swap drawings on beats:** gym -> shake_shaker (f244); rope -> frays1 (f244)
- **Clear of band:** GYM's face y 455-745; hands and rope y 760-880; the band y 1290-1440 holds GYM's grey hoodie in the willow's COOL DARK shade (luma under 90) behind the red LET GO.

### Shot 4  (2.12 s, frames 312-438)  R_CAM, LOCKED (the one rope-world lens): low over the shallow water a step off the bank, looking up-left at the bank; MAX chest-up big in the lower left foreground; the rope runs up from his hands to the bank edge and away in a diagonal through the line, the willow top left; the bank's cool shadow fills the water across the bottom; the ripple of exits behind him, then the rope stops dead

- **Idea:** Back on the locked lens: front to back, the rest let go for their hobbies (SELFIE a selfie, SUIT a call, BOBA his cup, GAMER her console, BEATS a dance), each leaving a fray tuft; the rope runs toward the edge, Max drops a hand's width... and it STOPS DEAD. Something at the far end, behind the willow, is still holding.
- **Who / view:** R_CAM as in 1: Max chest-up lower left; behind him along the bank the line now has a gap at the front (GYM shaking his shaker off to the side, his tuft on the rope). The releases are NEW DRAWINGS, each a different silhouette: SELFIE turns away with the phone up at arm's length, the other ball hand up in a small wave; SUIT one ball hand to his earbud, walking off; BOBA crouched to his cup on the grass; GAMER both ball hands on the console; BEATS headphones on, eyes shut, dancing. A fat fray tuft appears on the rope at each spot. Max's drop drawing: 20 px lower on the rope, eyebrows up, a small 'oh'; then the stop: the rope taut again, the far end behind the willow unchanged.
- **Place:** rope (R_CAM, golden). **Size / angle:** medium: Max chest-up 500 px lower left; the line behind; low (R_CAM).
- **Bands:** top: The line, now breaking up, to the willow (y 210-640). | middle: Max's face x 330, y 760 (300 px); the rope to the bank lip. | bottom: As 1: jacket to y 1240, dark jeans and cool-shadowed water below.
- **Faces:** the five: absorbed in their hobbies (never looking at Max); Max: calm surprise, then a small relieved breath.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the gold sun BEHIND the willow (rim on the line and the rope), warm bounce on Max
- **Colour:** GOLDEN HOUR in the rope world: low sun behind the willow, gold rim on every head, the bank's COOL TEAL SHADOW on the water under it (the caption field under LET GO); the friends' line warm, Max's coral the hottest point. (bake mood `fr_rope_golden`)
- **Big poses (own drawings):** SELFIE selfie turn; SUIT call walk-off; BOBA crouch to the cup; GAMER on the console; BEATS dancing; Max dropped 20 px, 'oh'
- **Drawings:** NEW the five release drawings (selfie, call, crouch, console, dance) from R_CAM; NEW Max drop drawing; NEW rope states frays 3, 5, 6
- **Actors at the cut:** max = hang_brace_34FR_low; gym = shake_shaker_far; selfie = tug; suit = tug; boba = tug; gamer = tug; beats = tug; theo = hidden_willow; rope = frays1; duck = look_up
- **Swap drawings on beats:** selfie -> selfie_turn (f327); suit -> call_walk (f327); rope -> frays3 (f327); boba -> crouch_cup (f348); gamer -> console (f348); rope -> frays5 (f348); beats -> dance (f384); rope -> frays6 (f384); max -> drop_oh (f384)
- **Clear of band:** As 1: face y 610-910, hands y 470-600, the band y 1290-1440 holds dark jeans and the cool-shadowed water.

### Shot 24  (2.43 s, frames 2133-2278)  R_CAM, LOCKED (the one rope-world lens): low over the shallow water a step off the bank, looking up-left at the bank; MAX chest-up big in the lower left foreground; the rope runs up from his hands to the bank edge and away in a diagonal through the line, the willow top left; the bank's cool shadow fills the water across the bottom; a time-lapse in the locked frame: cobwebs, snow, ducklings

- **Idea:** Soon never came: back on the locked rope lens, Max still hangs calmly on the taut rope; in a time-lapse the light swings once, cobwebs spin between the six fray tufts, snow falls on the rope, and three ducklings paddle in behind the duck and look up at him too.
- **Who / view:** R_CAM as in 1 and 4: MAX chest-up lower left, hanging calm and patient on the taut rope, face up; the line along the bank is EMPTY now (six fray tufts on the rope, no people); the far end still hidden behind the willow. The time-lapse: the sun swings once low and back (never under 45 %), COBWEBS spin between the six tufts in three latched stages with one small spider settling on GYM's tuft, snow falls and settles on the rope and melts, and three ducklings paddle in from the reeds behind the duck and look up at Max in a row.
- **Place:** rope (R_CAM, timelapse). **Size / angle:** medium: Max chest-up 500 px lower left; low (R_CAM).
- **Bands:** top: The empty bank, the rope with six tufts and cobwebs, to the willow (y 210-640). | middle: Max's face x 330, y 760 (300 px). | bottom: As 1; the ducklings at x 760-940, y 1150-1230; the band holds the cool-shadowed water.
- **Faces:** Max: calm, patient; the ducklings: looking up (animal reaction).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the gold sun BEHIND the willow swinging once (rim on the rope's cobwebs), the water under the bank in cool shade
- **Colour:** NIGHT, each friend in a little cosy pocket of their own light (cool office, violet RGB room, white ring light, gym blue, dance magenta, café amber): the light irony is in the light, never on Max; then the rope world's golden hour through the cobweb time-lapse (24), the water under the bank in cool shade under the red SOON. (bake mood `fr_rope_timelapse`)
- **Big poses (own drawings):** Max hanging calm, face up, from low; three ducklings looking up
- **Drawings:** NEW RopeWorld light timelapse; NEW rope state frays 6 + cobwebs + spider + snow; NEW three ducklings; NEW Max hanging calm
- **Actors at the cut:** max = hang_calm_34FR_low; rope = frays6; theo = hidden_willow; duck = look_up; ducklings = offscreen_reeds
- **Swap drawings on beats:** rope -> cobwebs (f2171); ducklings -> look_up (f2191)
- **Clear of band:** Face y 610-910; the band y 1290-1440 holds the water in the bank's COOL DARK shadow (luma under 90, teal) behind the red SOON for its whole span 2133-2236; Max's jacket ends y 1240.

### Shot 25  (2.52 s, frames 2279-2429)  FAR END LOW: at the far end of the rope under the willow, low from the bank's lip; Theo braced, feet dug in, the rope over his shoulder, a willow branch across his face; on 'Theo' the branch swings aside; on 'quiet' he turns his face into the light

- **Idea:** The answer to 'who is holding?': at the far end of the rope, behind the willow, Theo has held it the whole time, braced, snow on his beanie. The branch swings aside on his name and his plain, steady face turns into the gold light.
- **Who / view:** Low at the far end under the willow: THEO chest-up, three-quarter front-left, leaning back braced, the rope over his right shoulder and in both ball hands at chest height, the green tracer strand on top; snow on his dark forest-green beanie and the shoulders of his grey canvas jacket; his waist and the end of the rope below the frame (hidden by the bank's lip: the knot is not shown until 51). At the cut a hanging willow branch lies across his face; on 'Theo' it swings aside (latched branch drawings); on 'quiet' he turns his face a little into the gold light: small calm eyes, straight level brows, jaw set, steady.
- **Place:** rope (FAR_END, golden_snow). **Size / angle:** close: Theo head and shoulders 540 px; low (from just below the bank's lip).
- **Bands:** top: Willow fronds and gold sky through them (y 210-480). | middle: Theo's face x 500, y 660 (310 px); the rope from his shoulder down-right to the frame edge. | bottom: His jacket and the rope in his hands; the band holds the grey canvas jacket in the willow's cool shade.
- **Faces:** Theo: steady, braced (sincere, not heroic-comic).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the gold sun BEHIND the willow (rim on his beanie, the snow and the rope), a soft warm fill on his face from the lit grass
- **Colour:** THE ROPE WORLD golden with snow on Theo's beanie (25-26); the cold shelter (27-29); THEO'S LAMP, the first warm light of the real story (30), warming across three months (31); pale winter daylight warming in the car (32-34). (bake mood `fr_rope_snow`)
- **Big poses (own drawings):** Theo braced holding the rope over his shoulder, three-quarter front-left, from low, snow on the beanie
- **Drawings:** NEW camera FAR_END in the RopeWorld, light golden_snow; NEW Theo braced with the rope (winter jacket, snow); NEW willow branch drawings (over face, half, aside)
- **Actors at the cut:** theo = brace_rope_34FL_low; branch = over_face; rope = frays6
- **Swap drawings on beats:** branch -> aside (f2315)
- **Clear of band:** Face y 505-815; hands and rope y 840-980; the band y 1290-1440 holds the grey jacket in cool willow shade.

### Shot 26  (2.38 s, frames 2430-2572)  FAR OTS HIGH: over Theo's shoulder (cheek, ear, beanie), high, looking down the whole length of the rope along the empty bank: six fray tufts with cobwebs, six empty pairs of footprints, Max small at the far edge

- **Idea:** The one they always forgot to invite: from behind Theo's shoulder the whole rope runs away down the empty bank past six frayed, cobwebbed spots and six empty pairs of footprints to Max at the edge. Theo is the only one left on it.
- **Who / view:** High over Theo's right shoulder: his beanie, ear, cheek and the edge of his straight brow at the near left, his ball hands on the rope at the bottom left; the rope runs away from him diagonally up the frame along the snowy bank, past six fat fray tufts strung with cobwebs and six empty pairs of footprints in the snow, to the bank edge far up right where Max's head and hands show small over the lip, looking back up the rope.
- **Place:** rope (FAR_OTS, golden_snow). **Size / angle:** medium: Theo's shoulder, cheek and beanie 430 px in the near left; Max far, 90 px; high (over his shoulder).
- **Bands:** top: The far bank edge and Max small (y 210-520). | middle: The rope with the six tufts running down the frame (y 400-1100). | bottom: Theo's shoulder, cheek and hands (y 900-1250); the band holds his grey jacket in shade.
- **Faces:** Theo: steady (half seen); Max far: calm, looking up the rope.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the gold sun BEHIND Max's end of the bank (rim on the rope and the tufts), Theo's near side in soft shade
- **Colour:** THE ROPE WORLD golden with snow on Theo's beanie (25-26); the cold shelter (27-29); THEO'S LAMP, the first warm light of the real story (30), warming across three months (31); pale winter daylight warming in the car (32-34). (bake mood `fr_rope_snow`)
- **Big poses (own drawings):** Theo three-quarter rear (cheek, ear, beanie) over the rope, from high; Max far at the bank edge, head and hands
- **Drawings:** NEW camera FAR_OTS in the RopeWorld; NEW Theo rear three-quarter with cheek and ear; NEW six empty footprint pairs in snow; NEW Max far at the edge
- **Actors at the cut:** theo = ots_rear_left_high; max = far_head_hands; rope = frays6
- **Clear of band:** Theo's cheek y 900-1180; his hands y 1150-1250; Max y 300-420; the band y 1290-1440 holds Theo's grey jacket in cool shade.

### Shot 45  (1.60 s, frames 4251-4346)  R_CAM, LOCKED (the one rope-world lens): low over the shallow water a step off the bank, looking up-left at the bank; MAX chest-up big in the lower left foreground; the rope runs up from his hands to the bank edge and away in a diagonal through the line, the willow top left; the bank's cool shadow fills the water across the bottom; but Max is STANDING on the grass on top of the bank, dry and safe, and the six hold the rope lying slack beside him, smiling as if for a photo

- **Idea:** Some people only hold the rope when you're already safe: the same locked lens, but Max stands dry on the grass at the top of the bank, and the six, back in a row, hold the slack rope (lying on the grass) and smile for a photo. They are holding nothing.
- **Who / view:** R_CAM, locked as in 1: MAX now STANDING on the grass at the top of the bank (chest-up, three-quarter front-right, dry trainers on the grass below frame, hands loose), where his hanging hands were in 1; the rope no longer goes over the edge: it lies SLACK in loose S-curves along the grass; the six stand in a row along it, each lifting it a little in both ball hands next to their own old fray tuft, smiling as if for a photo, in their usual marks and props (no party hats); the willow end is empty of anyone holding.
- **Place:** rope (R_CAM, golden). **Size / angle:** medium: Max chest-up 480 px left; the six 120-260 px behind; low (R_CAM).
- **Bands:** top: The six in a row along the bank with the slack rope (y 230-640). | middle: Max's face x 330, y 700 (290 px). | bottom: Max's jacket; the bank edge and the water in cool shade; the band holds the shaded water.
- **Faces:** the six: photo smiles (sincere, not mocking); Max: calm, a little rueful.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the gold sun BEHIND the willow (rims on the six and the rope), warm bounce on Max
- **Colour:** SPLIT, then gold: the birthday warm (42), the night shelter cold under the red REAL (43-44); then the rope world's golden hour to the end (45-52); Theo's dark jeans in shadow under the red WON'T (51); the last frame (52) the warmest of the video. (bake mood `fr_rope_golden`)
- **Big poses (own drawings):** Max standing safe on the bank, three-quarter front-right, from low; the six in a row holding the slack rope, photo smiles
- **Drawings:** NEW Max standing on the bank from R_CAM; NEW the six slack-rope photo row; NEW rope state slack
- **Actors at the cut:** max = stand_bank_34FR_low; six = slack_photo_row; rope = slack
- **Clear of band:** Max's face y 555-845; the six y 230-640; the band y 1290-1440 holds the cool-shadowed water.

### Shot 46  (1.70 s, frames 4347-4448)  BANK HIGH: high over the bank looking down the slack rope in its S-curves across the grass, the six holding it with photo smiles near, Max standing dry at the far end by the edge

- **Idea:** When you're already safe: from above, the rope is plainly slack on the grass, held by six smiling people, and the man it is for stands dry at the other end, shading his eyes.
- **Who / view:** High over the bank: the slack rope in loose S-curves across the gold grass from the bottom left to the top right; the six along it in the lower half, each lifting it loosely in both ball hands beside their own fray tuft, faces three-quarter front, photo smiles (GYM nearest at the lower left, then SELFIE, SUIT, BOBA, GAMER, BEATS); at the far end at the top right MAX standing dry on the grass by the bank edge, shading his eyes with one ball hand, looking at them; the pond and the duck beyond, shallow and calm.
- **Place:** rope (BANK_HIGH, golden). **Size / angle:** group: the six 200-320 px heads near, Max 180 px far; high.
- **Bands:** top: Max at the far end by the bank edge, the shallow pond beyond (y 210-560). | middle: The six along the S of the rope (y 560-1180). | bottom: Grass and the rope's start; the band holds the grass in the willow's long cool shadow.
- **Faces:** the six: photo smiles; Max: calm, shading his eyes.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the gold sun BEHIND Max's end (long shadows of the six toward the lens), rims on the rope
- **Colour:** SPLIT, then gold: the birthday warm (42), the night shelter cold under the red REAL (43-44); then the rope world's golden hour to the end (45-52); Theo's dark jeans in shadow under the red WON'T (51); the last frame (52) the warmest of the video. (bake mood `fr_rope_golden`)
- **Big poses (own drawings):** the six holding the slack rope from high; Max far, standing, shading his eyes
- **Drawings:** NEW camera BANK_HIGH in the RopeWorld; NEW the six slack row from high; NEW Max far standing shading eyes; NEW slack rope in S-curves from high
- **Actors at the cut:** six = slack_high_row; max = far_stand_shade; rope = slack
- **Clear of band:** Max y 300-520; the six's faces y 600-1150; the band y 1290-1440 holds grass in the willow's COOL shadow.

### Shot 47  (1.33 s, frames 4449-4528)  FAR END LOW again (the lens of 25, no snow): Theo braced at the far end, the rope over his shoulder; on 'holds' he sets his heels and leans back as the rope comes taut

- **Idea:** Find the one who holds it: Theo at the far end again; on 'holds' the rope comes taut over his shoulder and he sets his heels and leans back. Steady, not heroic.
- **Who / view:** The lens of 25 in plain golden light (no snow): THEO chest-up, three-quarter front-left, the rope over his right shoulder and in both ball hands, the green strand on top; his waist below the frame (the knot still hidden); on 'holds' the rope snaps taut and he sets his heels and leans back further (latched brace drawing), jaw set, eyes down the rope.
- **Place:** rope (FAR_END, golden). **Size / angle:** medium: Theo chest-up 520 px; low.
- **Bands:** top: Willow fronds and gold sky (y 210-480). | middle: Theo's face x 500, y 660 (310 px). | bottom: His sweater and the rope; the band holds the green sweater in the willow's cool shade.
- **Faces:** Theo: steady, braced.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the gold sun BEHIND the willow (rim on the beanie and rope)
- **Colour:** SPLIT, then gold: the birthday warm (42), the night shelter cold under the red REAL (43-44); then the rope world's golden hour to the end (45-52); Theo's dark jeans in shadow under the red WON'T (51); the last frame (52) the warmest of the video. (bake mood `fr_rope_golden`)
- **Big poses (own drawings):** Theo braced (sweater, no snow); Theo deep brace
- **Drawings:** NEW Theo braced in golden light, no snow (FAR_END); NEW Theo deep brace drawing
- **Actors at the cut:** theo = brace_rope_34FL_low; rope = taut
- **Swap drawings on beats:** theo -> brace_deep (f4502)
- **Clear of band:** Face y 505-815; hands y 840-980; the band y 1290-1440 holds the sweater in cool shade.

### Shot 48  (1.45 s, frames 4529-4615)  LOW WATER: the reverse of the toe cam: low from the shallow water looking up at Max at the bank face; his feet slip, he drops a hand's width and the rope catches him, trainers 3 cm above the water; the duck looks up

- **Idea:** While you're falling: Max's feet slip off the bank face, he drops a hand's width and the rope catches him: trainers 3 cm above the ankle-deep water, his face calm. Held.
- **Who / view:** Low from the shallow water near the duck: MAX chest-up at the middle, three-quarter front-left, both ball hands on the rope above his head, looking up the rope with a calm face; the bank face and the grass lip behind him; the duck in the near lower right, ankle-deep. On 'falling' one rigid drop drawing: he travels 40 px down on a drawn path and the rope snaps taut; his trainers stop 3 cm over the water (seen at the bottom edge above the band); a small calm exhale; the duck looks up.
- **Place:** rope (LOW_WATER, golden). **Size / angle:** close: Max chest-up 500 px; low (from the water, looking up).
- **Bands:** top: The bank lip, the rope going up and away (y 210-480). | middle: Max's face x 520, y 640 (300 px); hands y 380. | bottom: His jacket, jeans and trainers just above the water; the duck at x 860, y 1140; the band holds the water in cool shade.
- **Faces:** Max: calm, a small exhale.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the gold sun BEHIND the bank top (rim on his curls and the rope), cool water bounce from below
- **Colour:** SPLIT, then gold: the birthday warm (42), the night shelter cold under the red REAL (43-44); then the rope world's golden hour to the end (45-52); Theo's dark jeans in shadow under the red WON'T (51); the last frame (52) the warmest of the video. (bake mood `fr_rope_golden`)
- **Big poses (own drawings):** Max hanging seen from the water, three-quarter front-left; Max caught drawing (40 px lower)
- **Drawings:** NEW camera LOW_WATER in the RopeWorld; NEW Max hanging from the water view + caught drawing; NEW the duck near, look-up
- **Actors at the cut:** max = hang_34FL_from_water; duck = stand_ankle_profile; rope = taut
- **Swap drawings on beats:** max -> caught (f4558); duck -> look_up (f4558)
- **Clear of band:** Face y 490-790; hands y 330-430; trainers y 1180-1260 (above the band); the band y 1290-1440 holds the water in COOL shade.

### Shot 49  (1.85 s, frames 4616-4726)  ROPE HIGH: a high wide down the whole bank: the long rope running from Theo at the near bottom past the six fat fray tufts and six pairs of empty footprints in the grass to Max at the bank edge far up

- **Idea:** You don't need 10 friends: no crowd of ten; just the long rope seen whole, with its six fray tufts where six people let go, and one man at the end still holding it.
- **Who / view:** High over the bank: the rope runs diagonally from THEO at the lower left (chest-up, three-quarter front-left, beanie, looking up the rope, braced) up across the gold grass past six fat fray tufts spaced along it, each beside a pair of empty footprints, to MAX at the bank edge far up right, holding on; the willow's shadow across part of the grass; the shallow pond beyond, the duck ankle-deep in it.
- **Place:** rope (ROPE_HIGH, golden). **Size / angle:** wide: the rope 1500 px long; Theo's face 180 px near; Max 90 px far; high (a crane over the bank).
- **Bands:** top: Max at the far bank edge and the shallow pond (y 210-520). | middle: The rope and the six tufts (y 500-1100). | bottom: Theo at the near end (face y 1060-1240? no: y 900-1080); the band holds the grass in the willow's long cool shadow.
- **Faces:** Theo: steady; Max far: calm.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the gold sun BEHIND Max's end of the bank (long shadows toward the lens, rims on the tufts)
- **Colour:** SPLIT, then gold: the birthday warm (42), the night shelter cold under the red REAL (43-44); then the rope world's golden hour to the end (45-52); Theo's dark jeans in shadow under the red WON'T (51); the last frame (52) the warmest of the video. (bake mood `fr_rope_golden`)
- **Overlays:** source_tag 'Dunbar, 2018'
- **Big poses (own drawings):** Theo braced from high, near; Max far at the edge
- **Drawings:** NEW camera ROPE_HIGH in the RopeWorld; NEW Theo from high; NEW the whole rope with six tufts and footprints from high; NEW the source tag plate 'Dunbar, 2018'
- **Actors at the cut:** theo = brace_high_near; max = far_hang; rope = frays6
- **Clear of band:** Theo's face y 900-1080; Max y 300-420; the tag y 210-262; the band y 1290-1440 holds grass in the willow's cool shadow.

### Shot 50  (1.02 s, frames 4727-4787)  THEO LOW: low and close under Theo, chest-up, the rope over his shoulder against the gold sky; on 'one' he plants his boots and leans back

- **Idea:** You need one: Theo alone in the frame, the rope over his shoulder against the sky; on 'one' he plants his boots and leans back.
- **Who / view:** Low from the grass: THEO chest-up, three-quarter front-right, against the gold sky and willow fronds, the rope over his shoulder in both ball hands, the green strand on top, his straight brows level, jaw set; his waist cut by the bottom of the frame (the knot just out of frame); on 'one' he plants and leans back (latched brace drawing).
- **Place:** rope (THEO_LOW, golden). **Size / angle:** medium: Theo chest-up 540 px; low (worm-ish, from the grass).
- **Bands:** top: Gold sky and fronds (y 210-460). | middle: Theo's face x 540, y 620 (320 px). | bottom: His green sweater; the band holds the sweater in the willow's cool shade (dark green).
- **Faces:** Theo: steady, set.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the gold sun BEHIND him (gold rim on the beanie, shoulder and rope)
- **Colour:** SPLIT, then gold: the birthday warm (42), the night shelter cold under the red REAL (43-44); then the rope world's golden hour to the end (45-52); Theo's dark jeans in shadow under the red WON'T (51); the last frame (52) the warmest of the video. (bake mood `fr_rope_golden`)
- **Big poses (own drawings):** Theo with the rope over his shoulder, three-quarter front-right, from low; plant-and-lean drawing
- **Drawings:** NEW camera THEO_LOW in the RopeWorld; NEW Theo from low with the rope; NEW plant-and-lean drawing
- **Actors at the cut:** theo = low_rope_34FR; rope = taut
- **Swap drawings on beats:** theo -> plant_lean (f4747)
- **Clear of band:** Face y 460-780; hands y 820-940; the band y 1290-1440 holds the dark green sweater in cool shade.

### Shot 51  (1.83 s, frames 4788-4897)  KNOT CLOSE: the payoff push-in onto Theo's waist: the end of the rope tied round him in a big knot, the carabiner with his own key on the same rope-cord loop beside it; his face above in the top band; on 'let' he hauls once and the knot cinches

- **Idea:** Won't let go: the reason he never let go. The end of the rope is tied round Theo's waist in a big knot. He could not let go if he wanted to. Beside it, on his carabiner, his own key on the same rope cord.
- **Who / view:** Close at waist height: THE KNOT, big, front and centre, the rope's end wrapped twice round Theo's waist over the green sweater and tied in a fat knot (tan, the green strand twisting through it, thick ink outline); the rope running taut off to the right; at his belt loop the steel carabiner with his own key on a short loop of the same tan-and-green cord, swinging; above, in the top band, THEO's face three-quarter front-left looking down the rope, steady; below the knot his dark jeans in the willow's shade. On 'let' his ball hands haul once on the rope and the knot cinches tight (latched); on 'go' the key swings into the light beside the knot and settles.
- **Place:** rope (KNOT_CLOSE, golden). **Size / angle:** close: the knot 660 px wide (61 %); Theo's face 260 px at the top; eye (at his waist).
- **Bands:** top: Theo's face (y 220-480). | middle: The knot x 540, y 860 (660 px wide); the carabiner and key x 820, y 1020. | bottom: His dark jeans in the willow's cool shade; the band holds the dark jeans only.
- **Faces:** Theo: steady, a small closed smile at the end.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the gold sun BEHIND him (rim on the knot's top and the rope), a soft warm fill
- **Colour:** SPLIT, then gold: the birthday warm (42), the night shelter cold under the red REAL (43-44); then the rope world's golden hour to the end (45-52); Theo's dark jeans in shadow under the red WON'T (51); the last frame (52) the warmest of the video. (bake mood `fr_rope_knot`)
- **Big poses (own drawings):** Theo's waist with the knot, three-quarter front-left, face above; the haul / cinched drawing
- **Drawings:** NEW camera KNOT_CLOSE in the RopeWorld; NEW the big knot round Theo's waist (tied, cinched); NEW carabiner with Theo's key on the rope cord; NEW Theo face above (looking down the rope)
- **Actors at the cut:** theo = knot_waist_34FL; knot = tied; key = carabiner_swing
- **Swap drawings on beats:** knot -> cinched (f4808)
- **Clear of band:** Face y 220-480; the knot y 560-1160; the carabiner and key y 960-1120; the band y 1290-1440 holds his DARK jeans in cool shade (luma under 70) behind the red WON'T for 4788-4897.

### Shot 52  (2.85 s, frames 4898-5068)  R_CAM, LOCKED (the one rope-world lens): low over the shallow water a step off the bank, looking up-left at the bank; MAX chest-up big in the lower left foreground; the rope runs up from his hands to the bank edge and away in a diagonal through the line, the willow top left; the bank's cool shadow fills the water across the bottom; the last frame answers frame 0: Max standing dry on the bank in the same screen spot, holding the rope's end out to the lens; Theo beside him with the knot

- **Idea:** Who held the rope for you?: the last frame answers the first. On the same lens, Max now stands dry on the bank where he hung, and holds the rope's end out toward us; Theo stands beside him, the knot round his waist. The question is handed to the viewer.
- **Who / view:** R_CAM, locked as in 1: MAX standing dry on the grass at the top of the bank, chest-up big in the same screen spot as frame 0, three-quarter front, looking into the lens with a small warm smile; on 'rope' he holds the frayed END of the rope out toward the lens in one ball hand (big, near, above the band); THEO beside him a little behind at the right, the knot round his waist, the carabiner key glinting, a small closed smile; the line of six is gone; the six fray tufts still on the rope in the grass behind them; the duck ankle-deep below.
- **Place:** rope (R_CAM, golden). **Size / angle:** medium: Max chest-up 540 px; Theo 360 px beside and behind; low (R_CAM).
- **Bands:** top: The bank and the willow in gold, the rope with its tufts lying behind them (y 210-560). | middle: Max's face x 400, y 640 (320 px); the rope's end held out x 640, y 980; Theo's face x 780, y 560. | bottom: Max's jacket and the bank edge; the band holds the bank's shadowed face and the cool water.
- **Faces:** Max: small warm smile into the lens; Theo: small closed smile.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the gold sun BEHIND the willow (rims on both and on the rope's end), warm bounce from the grass: the warmest frame of the video
- **Colour:** SPLIT, then gold: the birthday warm (42), the night shelter cold under the red REAL (43-44); then the rope world's golden hour to the end (45-52); Theo's dark jeans in shadow under the red WON'T (51); the last frame (52) the warmest of the video. (bake mood `fr_rope_golden`)
- **Big poses (own drawings):** Max standing on the bank holding the rope's end out to the lens, three-quarter front, from low; Theo standing with the knot, three-quarter front-right
- **Drawings:** NEW Max offering the rope's end (R_CAM); NEW Theo standing with the knot (R_CAM); NEW the rope's frayed end in hand
- **Actors at the cut:** max = offer_rope_34F_low; theo = stand_knot_34FR; rope = end_in_hand
- **Clear of band:** Max's face y 480-800; the rope's end and hand y 900-1060; Theo y 420-700; the band y 1290-1440 holds the bank's shadowed face and the cool water.

## Batch B: Artist B - the good days, the winter and the silence: the bill (5-6), the birthday, the move and the heartbreak with Theo planted (9-11), the winter: job, flat, shelter and the message (12-18), the replies and the split (19-23), and the birthday reverse (42); OWNS cast_B.py with the BUS SHELTER (C renders it read-only), the office, the stairwell, GAMER's flat, SELFIE's mirror and the gym / dance floor / café panels

**Sets:** Builds cast_B.py: THE BUS SHELTER (one layout: SHELTER_HIGH, PHONE_OTS, FACE_GLOW, SHELTER_SIDE, BENCH_TWO, KEY_LOW, BENCH_OTS; C renders it read-only from 27 on: deliver it first after the office), the office (WINDOW_SNOW, DOOR_OUT, SUIT_DESK), the stairwell, GAMER's flat (KITCHEN_1AM, GAMER_ROOM), SELFIE's mirror, the gym, dance floor and café panels and the SPLIT3 frame. Renders A's Bistro and MaxFlat.

**Cast and props to build:** draws its own poses from A's cast (the six in their reply places, Max in the good days and winter), builds the shelter and its own sets; starts with 5-6 (Bistro) and 12-13 (office) while A finishes MaxFlat.

### Shot 5  (1.17 s, frames 439-508)  BOOTH EYE: across the candle at seated eye height, Max big in the middle of the booth mid-story, arms wide, three friends overlapping each side, laughing

- **Idea:** A warm loud table: Max in the middle telling a story with his arms wide, the whole table laughing with him. Everyone is happy until the bill comes.
- **Who / view:** Table height, the candle and empty plates in the near foreground: MAX chest-up in the middle of the booth, three-quarter front-left, both ball hands out wide mid-story, laughing, curls bouncing, cheek marks warm in the candlelight; GYM, SELFIE, SUIT to the left and BOBA, GAMER, BEATS to the right, overlapping in two rows, all laughing (each with their prop on the table or in hand: the shaker, the ring-light phone face down, the watch, the boba, the console, the headphones round a neck). Theo is not at this table.
- **Place:** bistro (BOOTH_EYE, candle). **Size / angle:** medium: Max chest-up 470 px centre; the friends overlapping 250-320 px; eye (lens just over the candle, at the seated eye line).
- **Bands:** top: The booth's warm wall and hanging lamps (y 210-440). | middle: Max's face x 520, y 620 (300 px); friends' faces y 560-760. | bottom: Plates and the candle (y 1000-1240); the band holds the table edge in shadow.
- **Faces:** Max: big laugh; the six: laughing with him.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; warm pendant lamps BEHIND the booth (rim on every head), the candle as a warm front fill from below
- **Colour:** WARM: amber candlelight in the bistro (5-6, 9), the pink-purple club glow with the warm car interior (7-8), a warm stairwell (10), the fridge's cream light in a dim 1 a.m. kitchen (11). (bake mood `fr_bistro_candle`)
- **Big poses (own drawings):** Max telling a story, arms wide, three-quarter front-left, low; the six laughing in the booth (two rows)
- **Drawings:** NEW camera BOOTH_EYE in A's Bistro; NEW Max story pose; NEW the six laughing in the booth
- **Actors at the cut:** max = story_arms_wide_34FL; six = booth_laugh
- **Clear of band:** Faces y 470-780; Max's hands y 640-760 at the sides; the band y 1290-1440 holds the table edge and plates in shadow.

### Shot 6  (2.05 s, frames 509-631)  TABLE HIGH from the waiter's side: the bill folder coming down into the centre of the frame, Max behind it chest-up beaming with his card already up, the six around the table

- **Idea:** The bill lands and in the same frame six adults find something urgent to do; Max's card is already up, before it even touched the table.
- **Who / view:** High over the table from the waiter's side: MAX chest-up at the centre behind the table, three-quarter front, looking up, beaming, his blank card held up in one ball hand at shoulder height; the six round the table in their dodge drawings (all NEW, six different silhouettes): GYM drinking from his shaker with his eyes on the ceiling, SELFIE turned away for a food selfie, SUIT standing with a ball hand to his earbud, BOBA slurping with his eyes shut, GAMER bent under the table edge over her console, BEATS pulling her headphones on, nodding. The waiter's ball hand and black sleeve bring the bill folder down from the top edge to land in the dead centre of the table.
- **Place:** bistro (TABLE_HIGH, candle). **Size / angle:** medium-wide: Max chest-up 430 px centre; the six 220-300 px round the table; high (lens over the waiter's shoulder, looking down).
- **Bands:** top: The waiter's sleeve and the folder entering from the top edge (y 210-460). | middle: Max's face x 540, y 640 (280 px); the folder landing x 540, y 900; the six's faces round the table y 520-1080. | bottom: The near table edge and plates; the band holds the tablecloth's shadowed near edge.
- **Faces:** Max: happy 'I've got it' beam; the six: busy, each looking anywhere but the bill.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the warm pendant lamp BEHIND Max (rim on his curls and the card), the candle as warm fill
- **Colour:** WARM: amber candlelight in the bistro (5-6, 9), the pink-purple club glow with the warm car interior (7-8), a warm stairwell (10), the fridge's cream light in a dim 1 a.m. kitchen (11). (bake mood `fr_bistro_candle`)
- **Big poses (own drawings):** Max beaming with the card up, from high; the six dodge drawings (shaker, food selfie, earbud stand, slurp, console under the table, headphones on); the six laughing, from high
- **Drawings:** NEW camera TABLE_HIGH in A's Bistro; NEW Max card-up beam, from high; NEW the six dodge drawings (6); NEW the six laughing from high; NEW the bill folder + waiter's sleeve
- **Actors at the cut:** max = card_up_beam_34F_high; six = booth_laugh_high; folder = in_hand_top
- **Swap drawings on beats:** six -> dodge_all (f562); folder -> landed (f562)
- **Clear of band:** Faces y 480-1080; Max's card y 560-700; the folder y 820-980; the band y 1290-1440 holds the near tablecloth in shadow.

### Shot 9  (2.13 s, frames 786-913)  CAKE SIDE: in the bistro's birthday corner at eye level; on 'birthday' Max carries a lit cake in from the right to SELFIE; Theo small at the back with the plates and the cake knife

- **Idea:** Every birthday: Max arrives carrying the lit cake to SELFIE while the group cheers. At the back, at the edge, unnoticed, Theo holds the paper plates and the cake knife.
- **Who / view:** Eye level in the dimmed bistro corner: SELFIE at the left in her lime bucket hat, both ball hands at her cheeks; GYM, BOBA and BEATS behind her cheering; at the back right, small and half cut by a pillar, THEO (beanie, green sweater) holding a stack of paper plates and the cake knife, not looking at the camera. On 'birthday' MAX enters from the right edge chest-up carrying a big cake with lit candles at chest height, the candlelight on his face and grin.
- **Place:** bistro (CAKE_SIDE, cake_dim). **Size / angle:** medium: Max chest-up 450 px right; SELFIE 320 px; Theo 150 px at the back; eye.
- **Bands:** top: The warm dark bistro wall and string lights (y 210-460). | middle: SELFIE x 300, y 640; Max's face x 760, y 620 (270 px); the cake x 700, y 900; Theo x 920, y 520 (small). | bottom: The table edge; the band holds the dark table front.
- **Faces:** Max: big grin; SELFIE: delighted gasp; Theo: steady, unnoticed.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; string lights BEHIND the group (rim), the candles as a warm front light rising on 'birthday'
- **Colour:** WARM: amber candlelight in the bistro (5-6, 9), the pink-purple club glow with the warm car interior (7-8), a warm stairwell (10), the fridge's cream light in a dim 1 a.m. kitchen (11). (bake mood `fr_bistro_cake`)
- **Big poses (own drawings):** Max carrying the cake, three-quarter front-left; SELFIE cheek-hands gasp; Theo with plates and knife at the back (small)
- **Drawings:** NEW camera CAKE_SIDE in A's Bistro, light cake_dim; NEW Max carrying the cake; NEW SELFIE gasp; NEW Theo with plates (small); NEW the cake with candles
- **Actors at the cut:** selfie = cheeks_gasp; theo = plates_back_small; max = offscreen_right
- **Clear of band:** Faces y 450-760; the cake and Max's hands y 820-980; the band y 1290-1440 holds the table front in shadow.

### Shot 10  (1.13 s, frames 914-981)  STAIRS LOW: at the bottom of a narrow stairwell looking up; Max under the heavy end of a sofa, BOBA ahead carrying one pot plant; at the top edge Theo's green sleeve and ball hand on the other end of the sofa

- **Idea:** Every move: Max under the heavy end of a sofa on a narrow stair, straining and still smiling; the friend whose move it is walks ahead carrying one pot plant; the other end of the sofa is held by a green sleeve at the frame edge.
- **Who / view:** From the bottom of the stairwell looking up: MAX chest-up big at the lower middle, three-quarter front, the sofa's end on his shoulders, cheeks puffed, still smiling; above him the sofa angles up the stairs to the top-left edge, where a FOREST-GREEN SLEEVE and one ball hand hold its far end (Theo, only the sleeve); BOBA in front on the stairs at the right, three-quarter rear showing his cheek and tinted glasses, carrying one small pot plant in both hands, sipping his boba.
- **Place:** stairs (STAIRS_LOW, warm). **Size / angle:** medium: Max chest-up 500 px; low (looking up the stairwell).
- **Bands:** top: The sofa's far end and the green sleeve at the top-left edge (y 210-420). | middle: Max's face x 520, y 760 (290 px); BOBA x 820, y 520. | bottom: Max's jacket to the bottom; the band holds the shadowed stair wall behind his shoulder.
- **Faces:** Max: straining smile; BOBA: unbothered sip.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; a warm landing light BEHIND and above at the top of the stairs (rim on the sofa and his curls), warm bounce from the walls
- **Colour:** WARM: amber candlelight in the bistro (5-6, 9), the pink-purple club glow with the warm car interior (7-8), a warm stairwell (10), the fridge's cream light in a dim 1 a.m. kitchen (11). (bake mood `fr_stairs_warm`)
- **Big poses (own drawings):** Max under the sofa end, three-quarter front, from low; Max heave drawing; BOBA carrying the pot plant, three-quarter rear
- **Drawings:** NEW STAIRWELL set (B) with camera STAIRS_LOW; NEW Max under the sofa + heave; NEW BOBA with the pot plant; NEW Theo's sleeve and hand; NEW the sofa
- **Actors at the cut:** max = sofa_strain_34F_low; boba = plant_carry_rear; theo = sleeve_only
- **Swap drawings on beats:** max -> heave_step (f932)
- **Clear of band:** Max's face y 615-905; his hands on the sofa y 480-640; the band y 1290-1440 holds his coral shoulder in the stair's shadow and the dark stair wall.

### Shot 11  (1.63 s, frames 982-1079)  KITCHEN 1 A.M. HIGH: looking down at Max and GAMER sitting on the kitchen floor against the open fridge's light, ice cream and two spoons; a green-sleeved ball hand slides a tissue box in from the left edge

- **Idea:** Every heartbreak: 1 a.m., Max on the kitchen floor beside a crying GAMER with a tub of ice cream and two spoons; a green-sleeved hand quietly passes a tissue box into the frame.
- **Who / view:** High, looking down at the floor of a dim kitchen lit by the open fridge: MAX sitting with his back to the cupboards, chest-up, three-quarter front-right, offering GAMER a spoon, a soft sympathetic face; GAMER (purple hoodie, headset round her neck) beside him, three-quarter front, head down, tear drops, holding the ice-cream tub. From the left edge, a FOREST-GREEN SLEEVE and a ball hand slide a tissue box in on the floor between them (Theo, only the sleeve).
- **Place:** gamer (KITCHEN_1AM, fridge light). **Size / angle:** close: Max chest-up 430 px, GAMER 400 px; high (looking down at the floor).
- **Bands:** top: The open fridge's cream light and the cupboards (y 210-480). | middle: Max's face x 380, y 680 (270 px); GAMER x 700, y 700. | bottom: The floor tiles and the tub; the band holds the dark floor in shadow.
- **Faces:** Max: soft sympathy; GAMER: crying.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the open fridge's cream light BEHIND them (rim on both heads), a dim cool kitchen fill
- **Colour:** WARM: amber candlelight in the bistro (5-6, 9), the pink-purple club glow with the warm car interior (7-8), a warm stairwell (10), the fridge's cream light in a dim 1 a.m. kitchen (11). (bake mood `fr_kitchen_1am`)
- **Big poses (own drawings):** Max sitting on the floor offering a spoon, from high; GAMER sitting crying with the tub, from high; Theo's sleeve and hand with tissues
- **Drawings:** NEW GAMER'S FLAT kitchen (B) with camera KITCHEN_1AM; NEW Max sitting on the floor; NEW GAMER crying; NEW the hand with the tissue box; NEW tub + spoons
- **Actors at the cut:** max = floor_spoon_34FR_high; gamer = floor_cry; theo = hand_edge_tissues
- **Clear of band:** Faces y 540-840; hands, spoon and tub y 820-1080; the tissue box y 1080-1200; the band y 1290-1440 holds the dark floor.

### Shot 12  (1.60 s, frames 1080-1175)  WINDOW SNOW: Max in profile at a tall office window at dusk, snow starting outside; the warm room cools as the snow thickens

- **Idea:** The turn into winter: the first cold picture of the video. Max at an office window, watching the first snow; on 'winter' the light outside goes blue-grey and the snow thickens.
- **Who / view:** Eye level inside an office at dusk: MAX chest-up in profile at the right half, facing a tall window at the right, the coral jacket over the charcoal hoodie (worn look starts: shoulders a little lower), a coffee in one ball hand at chest height; beyond the glass, city roofs (far, no signs) and the first snow falling; his reflection faint in the glass.
- **Place:** office (WINDOW_SNOW, dusk). **Size / angle:** medium: Max chest-up 470 px in profile; eye.
- **Bands:** top: The window's upper panes and falling snow (y 210-520). | middle: Max's face x 420, y 660 (290 px); the window at the right. | bottom: The desk edge and his coffee; the band holds the dark desk front.
- **Faces:** Max: quiet, thoughtful.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the cold dusk window BEHIND and beside him (a cool rim on his profile), a faint warm desk lamp fill fading
- **Colour:** THE COLOUR SLAM: the first cold frame; COLD BLUE-GREY: the colour slam on 'Then, one winter' (12); snow, grey office, the bare studio, the night shelter with one cold lamp; the phone's cold blue glow on his face; the darkest frame of the story is 18 (the bubble on dark under the red OKAY). (bake mood `fr_office_winter`)
- **Big poses (own drawings):** Max in profile at the window with a coffee
- **Drawings:** NEW OFFICE set (B) with camera WINDOW_SNOW, light dusk to blue; NEW Max worn look in profile; NEW snow layer
- **Actors at the cut:** max = window_profile
- **Clear of band:** Face y 515-805; the coffee y 820-900; the band y 1290-1440 holds the dark desk front.

### Shot 13  (1.78 s, frames 1176-1282)  DOOR OUT LOW: outside the office's glass door at street level in snow, Max walking out toward the lens carrying a box of desk things; the door swings shut behind him

- **Idea:** He lost his job: Max walks out of the glass door into the snow carrying a cardboard box (a mug, a small plant); on 'job' the door swings shut behind him and the warm office light is cut off.
- **Who / view:** Low on the snowy pavement outside: MAX chest-up, three-quarter front-left, walking toward the lens with a cardboard box in both ball hands at chest height (a mug, a small plant, a desk lamp; no lettering), snow on his curls, a quiet face; behind him the office's glass door and its warm-lit lobby; on 'job' the door swings shut (latched door drawings) and the warm light behind him goes out to a cold grey.
- **Place:** office (DOOR_OUT, snow dusk). **Size / angle:** medium: Max chest-up 490 px; low (lens at hip height on the pavement).
- **Bands:** top: The office facade and the door's frame (y 210-560). | middle: Max's face x 520, y 620 (300 px); the box x 520, y 960. | bottom: His jacket and the box's bottom; the band holds the box's shadowed side and the snowy pavement in the dusk.
- **Faces:** Max: quiet, a small swallow.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the warm lobby BEHIND him (rim on his hood and the box), then cold dusk; snow catching the rim
- **Colour:** COLD BLUE-GREY: the colour slam on 'Then, one winter' (12); snow, grey office, the bare studio, the night shelter with one cold lamp; the phone's cold blue glow on his face; the darkest frame of the story is 18 (the bubble on dark under the red OKAY). (bake mood `fr_office_winter`)
- **Big poses (own drawings):** Max carrying the box, walking, three-quarter front-left, from low
- **Drawings:** NEW camera DOOR_OUT in the office set; NEW Max carrying the box; NEW the box of desk things; NEW glass door drawings (open, half, shut)
- **Actors at the cut:** max = box_walk_34FL_low; door = open
- **Swap drawings on beats:** door -> shut (f1227)
- **Clear of band:** Face y 470-770; the box y 860-1100; the band y 1290-1440 holds the box's dark side and the dusky snow.

### Shot 14  (1.47 s, frames 1283-1370)  BOX SIT HIGH: in Max's studio, looking down at him sitting on a taped box among others; the window light goes from day to night across the room in a fixed frame

- **Idea:** A month later: Max sits on a taped-up box in his emptying studio; the light crosses the floor from day to night in the fixed frame, and on 'lost' he puts the last framed photo into a box.
- **Who / view:** High in the corner of a small studio: MAX sitting on a taped cardboard box among others (single bed stripped, kettle, radiator, bare walls with pale squares where photos hung), chest-up, three-quarter front-right, worn look, holding a framed photo (the photo shows a blurred warm group: no faces readable) in both ball hands; the window's light patch slides across the floor and dims to night blue.
- **Place:** maxflat (BOX_SIT, winter_day_to_night). **Size / angle:** medium: Max chest-up 450 px; high.
- **Bands:** top: The bare wall with pale squares and the window (y 210-520). | middle: Max's face x 520, y 700 (280 px); the photo frame x 520, y 940. | bottom: The boxes; the band holds the shadowed side of the boxes.
- **Faces:** Max: tired, still.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the window BEHIND him (cool daylight sliding to night blue, rim on his hood), a faint street-lamp fill
- **Colour:** COLD BLUE-GREY: the colour slam on 'Then, one winter' (12); snow, grey office, the bare studio, the night shelter with one cold lamp; the phone's cold blue glow on his face; the darkest frame of the story is 18 (the bubble on dark under the red OKAY). (bake mood `fr_maxflat_grey`)
- **Big poses (own drawings):** Max sitting on a box holding a framed photo, from high
- **Drawings:** NEW camera BOX_SIT in A's MaxFlat, light day to night; NEW Max sitting on a box with the photo; NEW boxes and the framed photo
- **Actors at the cut:** max = box_sit_photo_high
- **Clear of band:** Face y 560-840; hands and the frame y 880-1000; the band y 1290-1440 holds the boxes' shadowed sides.

### Shot 15  (1.13 s, frames 1371-1438)  STEPS OUT LOW: on the front steps of his building in snow, Max with the duffel over his shoulder, hood up; the front door behind him clicks shut

- **Idea:** He lost his apartment: Max on the snowy front steps with a duffel, hood up; the door shuts behind him.
- **Who / view:** Low on the snowy steps: MAX chest-up, three-quarter front-left, hood up over his curls, the duffel strap across his chest and the bag on his shoulder, breath visible, looking off down the street; behind him the building's front door, warm hall light in its glass, which goes dark as the door clicks shut (latched drawings).
- **Place:** maxflat (STEPS_OUT, snow dusk). **Size / angle:** medium: Max chest-up 480 px; low.
- **Bands:** top: The door and the building's brick in snow (y 210-560). | middle: Max's face x 500, y 660 (290 px); the duffel x 760, y 900. | bottom: His jacket and the steps; the band holds the shadowed steps and snow in dusk blue.
- **Faces:** Max: tired, a long breath.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the warm hall light BEHIND him through the door's glass (rim on the hood), then cold dusk blue
- **Colour:** COLD BLUE-GREY: the colour slam on 'Then, one winter' (12); snow, grey office, the bare studio, the night shelter with one cold lamp; the phone's cold blue glow on his face; the darkest frame of the story is 18 (the bubble on dark under the red OKAY). (bake mood `fr_maxflat_snow`)
- **Big poses (own drawings):** Max on the steps with the duffel, hood up, three-quarter front-left, from low
- **Drawings:** NEW camera STEPS_OUT in A's MaxFlat, light snow_dusk; NEW Max with the duffel, hood up; NEW front door drawings
- **Actors at the cut:** max = steps_duffel_34FL_low; door = ajar
- **Swap drawings on beats:** door -> shut (f1388)
- **Clear of band:** Face y 515-805; the duffel y 820-1000; the band y 1290-1440 holds the steps in dusk shadow.

### Shot 16  (1.05 s, frames 1439-1501)  SHELTER HIGH: looking down through falling snow at Max alone on the bus-shelter bench at night, the duffel beside him, the phone's glow on his face

- **Idea:** Alone at night in the snow at a bus shelter, Max takes out his phone; its cold glow is the only light on his face.
- **Who / view:** High through falling snow, past the corner of the shelter's glass roof: MAX alone on the bench, chest-up, three-quarter front-left, hood up, the duffel on the bench beside him, the phone in both ball hands at chest height, its cold blue glow on his face from below; one cold lamp above; the street empty and dark.
- **Place:** shelter (SHELTER_HIGH, night). **Size / angle:** medium: Max chest-up 430 px; high (lens above the shelter's corner, snow between).
- **Bands:** top: The shelter's glass roof edge and the snow against the night (y 210-500). | middle: Max's face x 520, y 700 (270 px); the phone glow x 520, y 900. | bottom: The bench and the duffel; the band holds the dark bench and snowy ground in night shadow.
- **Faces:** Max: tired, alone.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the shelter's one cold lamp BEHIND and above him (a cool rim on the hood), the phone's cold blue glow as the face light
- **Colour:** COLD BLUE-GREY: the colour slam on 'Then, one winter' (12); snow, grey office, the bare studio, the night shelter with one cold lamp; the phone's cold blue glow on his face; the darkest frame of the story is 18 (the bubble on dark under the red OKAY). (bake mood `fr_shelter_night`)
- **Big poses (own drawings):** Max on the bench with the phone, from high
- **Drawings:** NEW BUS SHELTER set (B, shared with C) with camera SHELTER_HIGH, night; NEW Max on the bench with the phone, from high; NEW the phone (blank glow)
- **Actors at the cut:** max = bench_phone_34FL_high
- **Clear of band:** Face y 565-835; the phone and hands y 860-960; the band y 1290-1440 holds the dark bench and snow.

### Shot 17  (1.50 s, frames 1502-1591)  PHONE OTS: over Max's right shoulder (cheek, ear and hood edge in the near left), the phone in his ball hand big at the right, its blank glow; he taps once

- **Idea:** To the group chat: over his shoulder we see only a blank glowing phone, and his ball hand tapping once. No screen, no names: the chat is the six people we already know.
- **Who / view:** Over Max's right shoulder: his hood edge, ear and cheek (one cheek mark) at the near left, his brow and lashes lit by the glow; his ball hand holds the phone at the right middle, its screen a BLANK cold glow (no app, no bubbles, no names); snow beyond, out of focus; on 'group' his other ball hand taps the screen once and the glow pulses.
- **Place:** shelter (PHONE_OTS, night). **Size / angle:** close: the phone 380 px; his cheek and hood 400 px; high (over his shoulder, looking down at the phone).
- **Bands:** top: Dark night and snow, soft (y 210-520). | middle: His cheek x 280, y 720; the phone x 700, y 820 (380 px). | bottom: His shoulder and jacket; the band holds his dark jacket shoulder in night shadow.
- **Faces:** Max: half seen, lips pressed.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the night lamp BEHIND him (a cool rim on the hood edge), the phone's glow on his cheek and brow
- **Colour:** COLD BLUE-GREY: the colour slam on 'Then, one winter' (12); snow, grey office, the bare studio, the night shelter with one cold lamp; the phone's cold blue glow on his face; the darkest frame of the story is 18 (the bubble on dark under the red OKAY). (bake mood `fr_shelter_night`)
- **Big poses (own drawings):** Max over-the-shoulder with the phone (three-quarter rear-right, cheek and ear)
- **Drawings:** NEW camera PHONE_OTS in the shelter; NEW Max three-quarter rear with cheek and ear, the phone; NEW the tap drawing
- **Actors at the cut:** max = ots_phone_rear_right; phone = glow
- **Clear of band:** Cheek y 560-880; the phone and hand y 640-1000; the band y 1290-1440 holds his dark jacket shoulder.

### Shot 18  (2.08 s, frames 1592-1716)  FACE GLOW: Max's face close, three-quarter, lit only by the phone from below, eyes down; ONE plain bubble 'I'm not okay' eases up beside the phone on the dark; the camera does not move

- **Idea:** The message, exactly as spoken: one plain bubble, 'I'm not okay', beside his phone in the dark, his face lit by it. Nothing else happens. It hangs there unanswered through the beat.
- **Who / view:** Close at eye level: MAX's face and shoulders, three-quarter front-left, hood up, eyes down, lids heavy, stubble dots, the cheek marks small, lit only by the phone's cold glow from below; the background black-blue night with a few soft snowflakes; the phone's top edge at the lower right (above y 1100). The bubble: ONE plain rounded speech bubble, off-white, with the words I'm not okay in plain dark letters, easing up from the phone to rest at x 680, y 560 on the dark field; no emoji, no app chrome, no tail flourish.
- **Place:** shelter (FACE_GLOW, dark). **Size / angle:** close: Max's head and shoulders 500 px; eye.
- **Bands:** top: Dark night (y 210-420) with soft snow; the bubble rests at y 500-620. | middle: Max's face x 420, y 720 (330 px); the bubble x 680, y 560. | bottom: His jacket shoulders in near-black night shadow; the band holds black-blue night and the dark jacket only.
- **Faces:** Max: tired, quiet, eyes down (no tears, no drama).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; a faint cold street light BEHIND him (a thin cool rim on the hood), the phone's cold glow from below as the only face light
- **Colour:** the darkest frame of the story; COLD BLUE-GREY: the colour slam on 'Then, one winter' (12); snow, grey office, the bare studio, the night shelter with one cold lamp; the phone's cold blue glow on his face; the darkest frame of the story is 18 (the bubble on dark under the red OKAY). (bake mood `fr_shelter_dark`)
- **Big poses (own drawings):** Max's face close, eyes down, lit by the phone
- **Drawings:** NEW camera FACE_GLOW in the shelter, light dark; NEW Max close face, phone-lit; NEW the ONE bubble "I'm not okay"
- **Actors at the cut:** max = face_glow_34FL; bubble = hidden
- **Clear of band:** Face y 555-885; the bubble y 500-620; the phone edge y 1000-1100; the band y 1290-1440 holds the DARK night and his dark jacket (luma under 40) behind the red OKAY.

### Shot 19  (1.07 s, frames 1717-1780)  SUIT DESK: SUIT at his desk late, mid-call on his earbud; his watch lights with a small blank glance icon, his eyes flick down to it and back to the call

- **Idea:** Two people read it: the first, SUIT, mid-call at his desk, glances at his glowing watch for half a second and goes back to his call.
- **Who / view:** Eye level in a cool office at night: SUIT chest-up, three-quarter front-right, navy suit, a ball hand at his white earbud, mouth mid-sentence; his other wrist raised on the desk with the smartwatch; on 'read' the watch lights and a small blank glance icon (an open eye shape, no text) floats off it; his eyes flick down to it and back up to the call. Monitors behind him with blank glows.
- **Place:** office (SUIT_DESK, another floor, night). **Size / angle:** medium: SUIT chest-up 470 px; eye.
- **Bands:** top: The office window at night, city lights soft (y 210-480). | middle: SUIT's face x 520, y 640 (280 px); the watch x 760, y 900. | bottom: The desk edge; the band holds the dark desk front.
- **Faces:** SUIT: busy, a neutral glance (not smug).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the cold office window BEHIND him (cool rim), the watch's cyan and a monitor fill
- **Colour:** NIGHT, each friend in a little cosy pocket of their own light (cool office, violet RGB room, white ring light, gym blue, dance magenta, café amber): the light irony is in the light, never on Max; then the rope world's golden hour through the cobweb time-lapse (24), the water under the bank in cool shade under the red SOON. (bake mood `fr_suit_office`)
- **Big poses (own drawings):** SUIT at the desk on a call, three-quarter front-right
- **Drawings:** NEW camera SUIT_DESK in the office set (other floor); NEW SUIT desk call drawing + eye flick; NEW glance icon
- **Actors at the cut:** suit = desk_call_34FR
- **Clear of band:** Face y 500-780; the watch and hand y 860-960; the band y 1290-1440 holds the dark desk front.

### Shot 20  (1.23 s, frames 1781-1854)  GAMER ROOM HIGH: GAMER cross-legged in her violet-lit room with the console; her phone lights on the floor beside her, she glances and turns it face down

- **Idea:** And said nothing: GAMER, mid-match, glances at her lit phone and turns it face down without a word.
- **Who / view:** High in a dark room lit violet by an RGB desk strip: GAMER cross-legged on the floor, chest-up, three-quarter front-left, headset on, the console in both ball hands; beside her knee on the rug her phone lights up (blank glow); on 'nothing' she glances at it, one ball hand turns it face down, and her eyes go back to the console.
- **Place:** gamer (GAMER_ROOM, RGB night). **Size / angle:** medium: GAMER chest-up 470 px; high.
- **Bands:** top: The violet desk glow and a dark wall (y 210-480). | middle: GAMER's face x 500, y 660 (280 px); the console x 520, y 920; the phone x 820, y 1080. | bottom: The rug; the band holds the dark rug.
- **Faces:** GAMER: absorbed, a neutral glance.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the violet RGB strip BEHIND her (rim on the headset), the console's glow on her face
- **Colour:** NIGHT, each friend in a little cosy pocket of their own light (cool office, violet RGB room, white ring light, gym blue, dance magenta, café amber): the light irony is in the light, never on Max; then the rope world's golden hour through the cobweb time-lapse (24), the water under the bank in cool shade under the red SOON. (bake mood `fr_gamer_room`)
- **Big poses (own drawings):** GAMER cross-legged with the console, from high; the face-down hand drawing
- **Drawings:** NEW camera GAMER_ROOM in GAMER's flat; NEW GAMER cross-legged with console; NEW phone face-down drawing
- **Actors at the cut:** gamer = floor_console_34FL_high; phone = glow_floor
- **Swap drawings on beats:** phone -> face_down (f1801)
- **Clear of band:** Face y 520-800; console and hands y 860-980; the phone y 1040-1110; the band y 1290-1440 holds the dark rug.

### Shot 21  (1.52 s, frames 1855-1945)  MIRROR OTS: over SELFIE's shoulder (cheek, ear, the bucket hat's brim) into her big mirror, her face in the mirror; one tap, a small heart floats up, she turns back to her reflection

- **Idea:** One sent a heart: SELFIE, posing at her mirror, taps once without stopping; a small heart floats up out of her phone and she is back to her reflection.
- **Who / view:** Over SELFIE's left shoulder: the lime bucket hat's brim, her ear and cheek in the near right; in the big mirror her face three-quarter front, pouting for a pose, the ring light's white circle behind her reflection; her phone in one ball hand at chest height; on 'heart' she taps once and a small heart icon floats up out of the phone (a plain cartoon heart, no app look), and she turns her face back to the mirror.
- **Place:** selfie (MIRROR_OTS, ring light). **Size / angle:** close: her face in the mirror 400 px; her shoulder near; eye.
- **Bands:** top: The mirror's frame and fairy lights (y 210-460). | middle: Her face in the mirror x 500, y 640 (260 px); the phone x 760, y 900. | bottom: Her lilac puffer's shoulder in the near foreground in shadow; the band holds the dark puffer shoulder and the dark dresser.
- **Faces:** SELFIE: posing, a neutral glance at the phone.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the ring light BEHIND her reflection (a white rim on her hat in the mirror), warm fairy lights
- **Colour:** NIGHT, each friend in a little cosy pocket of their own light (cool office, violet RGB room, white ring light, gym blue, dance magenta, café amber): the light irony is in the light, never on Max; then the rope world's golden hour through the cobweb time-lapse (24), the water under the bank in cool shade under the red SOON. (bake mood `fr_selfie_mirror`)
- **Big poses (own drawings):** SELFIE over-the-shoulder at the mirror (three-quarter rear: cheek, ear, hat brim) + her reflection
- **Drawings:** NEW SELFIE'S MIRROR corner (B) with camera MIRROR_OTS; NEW SELFIE rear three-quarter + reflection; NEW heart icon
- **Actors at the cut:** selfie = mirror_pose_rear; phone = in_hand
- **Clear of band:** Mirror face y 510-770; the phone y 860-960; the heart y 600-860; the band y 1290-1440 holds the dark puffer shoulder and dresser.

### Shot 22  (1.05 s, frames 1946-2008)  GYM CURL LOW: GYM mid-bicep-curl on a bench, eyes on his own arm in the gym mirror, typing one-handed on the phone in his other ball hand without looking

- **Idea:** The rest wrote: GYM keeps curling, eyes on his own bicep, and jabs out a reply one-handed without looking at it.
- **Who / view:** Low in a cool blue-white gym: GYM chest-up, three-quarter front-right, cyan sweatband, grey sleeveless hoodie, one arm curling a dumbbell up by his face, eyes locked on his own bicep, mouth puffing; in his other ball hand at chest height the phone, its blank glow; on 'wrote' his ball hand jabs the screen once without him looking.
- **Place:** panels (GYM_CURL, gym blue). **Size / angle:** medium: GYM chest-up 500 px; low.
- **Bands:** top: Gym racks and the cool ceiling lights (y 210-460). | middle: GYM's face x 500, y 640 (280 px); the dumbbell x 300, y 560; the phone x 720, y 880. | bottom: His hoodie; the band holds the hoodie in the gym's cool shadow.
- **Faces:** GYM: focused on his arm.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; cool gym strip lights BEHIND him (rim on the arm and sweatband), the phone glow on his chest
- **Colour:** NIGHT, each friend in a little cosy pocket of their own light (cool office, violet RGB room, white ring light, gym blue, dance magenta, café amber): the light irony is in the light, never on Max; then the rope world's golden hour through the cobweb time-lapse (24), the water under the bank in cool shade under the red SOON. (bake mood `fr_gym_blue`)
- **Big poses (own drawings):** GYM curling with the phone, three-quarter front-right, from low
- **Drawings:** NEW GYM set (B) with camera GYM_CURL; NEW GYM curl + phone drawing
- **Actors at the cut:** gym = curl_phone_34FR_low
- **Clear of band:** Face y 500-780; the phone y 840-940; the band y 1290-1440 holds the grey hoodie in cool shadow.

### Shot 23  (2.07 s, frames 2009-2132)  SPLIT3: the video's one edit device: three stacked panels with 14 px ink gutters: top GYM at the gym, middle BEATS on a dance floor, bottom BOBA in a café; each holds the phone low in one ball hand, eyes on their own thing; on 'bro' all three jab send in the SAME frame with the SAME mirrored drawing

- **Idea:** Three people in three places send the same lazy line the same lazy way at the same instant without looking: one identical jab, three identical blank bubbles, three phones pocketed.
- **Who / view:** Three stacked panels at the same eye-level lens: TOP (y 0-620) GYM chest-up at the gym, mid-curl, phone low in one ball hand; MIDDLE (y 650-1270) BEATS on a magenta dance floor, headphones on, eyes shut, dancing, phone low in one ball hand; BOTTOM (y 1300-1920, picture only under the caption band) BOBA in an amber café, straw in his mouth, eyes on his cup, phone low in one ball hand. On 'bro': the three ball hands jab the phones in the same frame with ONE drawing mirrored across the three bodies, three identical small blank grey bubbles (no words) rise from the three phones, then all three pocket the phones without a glance.
- **Place:** panels (SPLIT3: gym, dance floor, café). **Size / angle:** split: three chest-up panels, each 1080 x 620; eye (all three panels at eye level, the same lens height).
- **Bands:** top: GYM's panel (y 0-620): his face x 520, y 330. | middle: BEATS's panel (y 650-1270): her face x 540, y 930. | bottom: BOBA's panel (y 1300-1920): picture only under the caption band, his face x 520, y 1560 (below the band, nothing vital).
- **Faces:** all three: absorbed in their own thing, never looking.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; each panel its own source BEHIND its figure: cool gym lights, magenta dance lights, amber café window
- **Colour:** NIGHT, each friend in a little cosy pocket of their own light (cool office, violet RGB room, white ring light, gym blue, dance magenta, café amber): the light irony is in the light, never on Max; then the rope world's golden hour through the cobweb time-lapse (24), the water under the bank in cool shade under the red SOON. (bake mood `fr_split3`)
- **Big poses (own drawings):** GYM curl in panel; BEATS dancing in panel; BOBA with straw in panel; the one jab drawing (mirrored x3); the pocket drawing (x3)
- **Drawings:** NEW DANCE FLOOR and CAFÉ panel sets (B); NEW SPLIT3 frame with gutters; NEW BEATS dancing with phone; NEW BOBA in the café with phone; NEW the jab drawing (one, mirrored); NEW the pocket drawing; NEW blank reply bubble
- **Actors at the cut:** gym = panel_curl; beats = panel_dance; boba = panel_cafe
- **Swap drawings on beats:** gym -> jab (f2061); beats -> jab (f2061); boba -> jab (f2061)
- **Clear of band:** GYM y 180-520, BEATS y 780-1100; the band y 1290-1440 is the 30 px gutter plus BOBA's panel top (his café wall in shadow) only; BOBA's face sits at y 1500-1640, picture only.

### Shot 42  (2.27 s, frames 3962-4097)  CAKE REVERSE LOW: the birthday corner from the other side of the table, low across the cake; Max and the six round it laughing; on 'fun' the candles go out and everyone cheers

- **Idea:** Your good days show you who's fun: the birthday again from the other side, warm and plain: everyone round the cake, laughing; on 'fun' the candles go out and the table cheers. It was real fun. That is all it was.
- **Who / view:** Low across the lit cake in the near foreground: MAX chest-up behind it, three-quarter front, cheeks puffed, blowing out the candles; the six round the table laughing, SELFIE in her lime hat at the left, GYM, BOBA, BEATS, SUIT, GAMER overlapping; Theo is NOT at this table now; on 'fun' the candles go out in a puff of smoke and everyone cheers (latched drawings).
- **Place:** bistro (CAKE_REVERSE, cake_dim). **Size / angle:** close: Max chest-up 440 px behind the cake; the six round it 220-300 px; low (across the cake).
- **Bands:** top: The warm bistro wall and string lights (y 210-440). | middle: Max's face x 520, y 640 (280 px); the cake x 540, y 960. | bottom: The cake and table; the band holds the dark table front.
- **Faces:** Max: puffed cheeks; the six: laughing, then cheering.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; string lights BEHIND the group (rims), candlelight warm on faces, then soft after the puff
- **Colour:** SPLIT, then gold: the birthday warm (42), the night shelter cold under the red REAL (43-44); then the rope world's golden hour to the end (45-52); Theo's dark jeans in shadow under the red WON'T (51); the last frame (52) the warmest of the video. (bake mood `fr_bistro_cake`)
- **Big poses (own drawings):** Max blowing out candles, three-quarter front, low; the six laughing / cheering round the cake
- **Drawings:** NEW camera CAKE_REVERSE in A's Bistro; NEW Max blowing candles; NEW the six round the cake laughing + cheering
- **Actors at the cut:** max = blow_candles_34F_low; six = cake_laugh
- **Swap drawings on beats:** six -> cheer (f4054)
- **Clear of band:** Faces y 480-800; the cake y 860-1100; the band y 1290-1440 holds the dark table front.

## Batch C: Artist C - the car, Theo and back on his feet: the 4 a.m. pickup (7-8), the shelter, the groceries and the key (27-29), the lamp and three months (30-31), the car (32-34), a year later, the door key and the group chat waking up with the six popping in (35-41), and the lesson's bad-days pair at the shelter (43-44); renders A's Car (all five views), TheoFlat and NewFlat and B's shelter

**Sets:** No layouts of its own: renders B's shelter (27-29, 43-44) and A's Car (7-8 and 32-34: the same interior with the seats swapped), TheoFlat and NewFlat; C's own drawings are poses (cast_C.py for pose helpers only if needed). Starts with 7-8 and 32-34 (the Car) and 35-41 (NewFlat) while B delivers the shelter.

**Cast and props to build:** poses A's cast in the 4 a.m. pickup (Max in pyjamas at the wheel, BEATS flopping in), the Theo stretch and the recovery (Theo arriving, sitting, the key, the couch, driving; Max in 'feet'; the six in the window with hats, blowers and the popper), renders 7-8, 27-41 and 43-44.

### Shot 7  (1.12 s, frames 632-698)  CURB LOW: at the wet curb outside a club door's pink-purple glow; Max's small car glides in and stops with the driver's window down: Max in cloud pyjamas, smiling

- **Idea:** The 4 a.m. rescuer is dressed for bed: the car pulls up at the club door and through the open window Max sits in cloud pyjamas with his sleep mask pushed up, smiling kindly, holding out a travel mug.
- **Who / view:** From the wet curb, low: the club door's pink-purple glow and its queue rope behind (no sign, no lettering); the small hatchback glides in from the right and stops with its driver's window down at the middle of the frame; inside, MAX chest-up through the window in pale blue cloud pyjamas, sleep mask pushed up on his forehead, bedhead curls, the coral jacket thrown over his shoulders, a soft kind smile, one ball hand holding a travel mug out of the window. Reflections of the pink light on the wet road.
- **Place:** car (CURB_LOW, club_night). **Size / angle:** medium: Max chest-up through the window 430 px; low (lens at the wet curb).
- **Bands:** top: The club door's pink-purple glow (y 210-520). | middle: Max's face x 480, y 720 (270 px) in the window; the mug x 700, y 860. | bottom: The car door below the window (dark) and the wet road reflections; the band holds the dark car door.
- **Faces:** Max: sleepy kind smile.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the club's pink-purple glow BEHIND the car (rim on the roof and his curls), the car's warm dome light on his face
- **Colour:** WARM: amber candlelight in the bistro (5-6, 9), the pink-purple club glow with the warm car interior (7-8), a warm stairwell (10), the fridge's cream light in a dim 1 a.m. kitchen (11). (bake mood `fr_club_night`)
- **Big poses (own drawings):** Max in pyjamas in the driver's window, three-quarter front-left, from low
- **Drawings:** NEW camera CURB_LOW of A's Car at club_night; NEW Max pyjamas in the window; NEW the car exterior arriving
- **Actors at the cut:** max = pyjamas_window_34FL; car = arrive
- **Clear of band:** Face y 585-855; the mug y 820-900; the band y 1290-1440 holds the dark car door and wet road.

### Shot 8  (1.45 s, frames 699-785)  PASSENGER SIDE: inside the car from the open passenger door, Max at the wheel in pyjamas, the dashboard clock glowing 4:00 at the left; on 'a.m.' BEATS flops into the passenger seat in the near foreground, still dancing

- **Idea:** The rescued one is still partying: the dashboard reads 4:00, and on 'a.m.' BEATS flops into the seat with her headphones on and her eyes shut, takes the mug from Max without looking.
- **Who / view:** From the open passenger door at seat height: MAX at the wheel chest-up, three-quarter front-right, cloud pyjamas, sleep mask up, kind smile, holding the travel mug out toward the empty seat; the dashboard at the left with a plain clock glowing '4:00' (the only readable digits, big, at x 200, y 640). The BEATS drawing (latched entrance, whole in one drawing from the door edge): in the near foreground at the right, silver sequin bomber, big white headphones ON, eyes shut, still dancing, one ball hand closing on the mug without looking.
- **Place:** car (PASSENGER_SIDE, club_night). **Size / angle:** close: Max chest-up 450 px; BEATS near, 380 px; eye (from the passenger door).
- **Bands:** top: The car roof lining and the club glow through the windshield (y 210-480). | middle: Max's face x 620, y 680 (280 px); the clock x 200, y 640; BEATS's head x 820, y 900 after the flop. | bottom: The seat and the car's dark interior; the band holds the dark seat.
- **Faces:** Max: sleepy kind smile; BEATS: eyes shut, blissful, oblivious.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the club glow BEHIND through the windshield (rim on both heads), the dome light warm on Max, the clock's cyan on the dash
- **Colour:** WARM: amber candlelight in the bistro (5-6, 9), the pink-purple club glow with the warm car interior (7-8), a warm stairwell (10), the fridge's cream light in a dim 1 a.m. kitchen (11). (bake mood `fr_car_night`)
- **Big poses (own drawings):** Max at the wheel in pyjamas, three-quarter front-right; BEATS flopped into the seat, eyes shut, headphones on
- **Drawings:** NEW camera PASSENGER_SIDE in A's Car; NEW Max at the wheel in pyjamas; NEW BEATS flop drawing; NEW the dashboard clock 4:00
- **Actors at the cut:** max = pyjamas_wheel_34FR; beats = offscreen; clock = 4:00
- **Swap drawings on beats:** beats -> flop_seat (f722)
- **Clear of band:** Max's face y 540-820; the clock y 600-680; BEATS's head y 760-1040, her hand and the mug y 980-1100; the band y 1290-1440 holds the dark seat.

### Shot 27  (1.62 s, frames 2573-2669)  SHELTER SIDE: at bench height from the side of the shelter, Max alone on the bench at the left; on 'night' Theo is there at the right edge in the snow with two grocery bags

- **Idea:** That same night: Max alone on the shelter bench, and on 'night' Theo is suddenly standing at the edge of the shelter in the snow, a grocery bag in each hand.
- **Who / view:** Eye level from the shelter's open side: MAX on the bench at the left, chest-up, three-quarter front-right, hood up, the phone dark in his lap, the duffel beside him. The THEO drawing (latched entrance, whole in one drawing at the right edge, no slide): chest-up, three-quarter front-left, snow on his beanie and canvas jacket, a brown paper grocery bag in each ball hand (a baguette, oranges, a milk carton showing), breath in the cold. Max's head lifts toward him in the same beat.
- **Place:** shelter (SHELTER_SIDE, night). **Size / angle:** medium: Max chest-up 430 px left; Theo chest-up 460 px right after the latch; eye (bench height).
- **Bands:** top: The shelter's glass and the snowy night (y 210-480). | middle: Max's face x 300, y 680 (250 px); Theo's face x 780, y 620 (280 px) after the latch. | bottom: The bench, the duffel, the grocery bags; the band holds the dark bench front and snow.
- **Faces:** Max: surprised, tired; Theo: steady, a small nod.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the shelter's cold lamp BEHIND them (cool rims on both), Theo's bags catching a warm street-light bounce
- **Colour:** THE ROPE WORLD golden with snow on Theo's beanie (25-26); the cold shelter (27-29); THEO'S LAMP, the first warm light of the real story (30), warming across three months (31); pale winter daylight warming in the car (32-34). (bake mood `fr_shelter_night`)
- **Big poses (own drawings):** Max alone on the bench, three-quarter front-right; Theo standing with two grocery bags, three-quarter front-left; Max looking up
- **Drawings:** NEW camera SHELTER_SIDE in B's shelter; NEW Theo arrive drawing with the bags (winter); NEW Max look-up drawing; NEW grocery bags (bread, oranges, milk)
- **Actors at the cut:** max = bench_alone_34FR; theo = offscreen
- **Swap drawings on beats:** theo -> arrive_bags (f2640); max -> look_up (f2640)
- **Clear of band:** Faces y 500-820; the bags y 860-1150; the band y 1290-1440 holds the dark bench and snow.

### Shot 28  (1.05 s, frames 2670-2732)  BENCH TWO LOW: low in front of the bench, Theo sitting down beside Max (near, right), the grocery bags between them, Max (far, left) looking at him

- **Idea:** With groceries: Theo sits down on the cold bench beside Max and sets the bags between them, as if it were nothing.
- **Who / view:** Low in front of the bench: THEO near at the right, seated, chest-up, three-quarter front-left, setting the two grocery bags on the bench between them (bread, oranges, a milk carton visible), snow on his beanie; MAX further back at the left, seated, three-quarter front-right, hood down a little, looking at him.
- **Place:** shelter (BENCH_TWO, night). **Size / angle:** two-shot: Theo near 480 px, Max far 380 px; low.
- **Bands:** top: The shelter roof and the night snow (y 210-460). | middle: Theo's face x 700, y 640 (280 px); Max's face x 320, y 600 (220 px). | bottom: The bags on the bench; the band holds the dark bench front.
- **Faces:** Theo: steady, small closed smile; Max: quiet disbelief.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the cold lamp BEHIND them (cool rims), a warm bounce from the bags' paper on Theo's hands
- **Colour:** THE ROPE WORLD golden with snow on Theo's beanie (25-26); the cold shelter (27-29); THEO'S LAMP, the first warm light of the real story (30), warming across three months (31); pale winter daylight warming in the car (32-34). (bake mood `fr_shelter_night`)
- **Big poses (own drawings):** Theo seated setting down the bags, three-quarter front-left, low; Max seated looking at him, three-quarter front-right
- **Drawings:** NEW camera BENCH_TWO in the shelter; NEW Theo seated with the bags; NEW Max seated looking
- **Actors at the cut:** theo = sit_bags_34FL_low; max = sit_look_34FR
- **Clear of band:** Faces y 500-780; the bags y 860-1160; the band y 1290-1440 holds the dark bench front.

### Shot 29  (1.38 s, frames 2733-2815)  KEY LOW CLOSE: low and close on their ball hands between them, Theo's hand setting the spare key on its tan-and-green rope-cord loop into Max's open hand; Max's face above, looking at it

- **Idea:** A spare key: Theo puts a key into Max's hand, and the loop it hangs on is a short piece of the same tan rope with the green strand. The rope has crossed from the picture into the story.
- **Who / view:** Low and close: in the lower middle (above the band) Max's open ball hand, palm up; Theo's ball hand and green-and-grey sleeve from the right set a plain key on a short loop of tan rope cord with ONE green strand, tied in a small knot, into it; above, MAX's face three-quarter front looking down at it, hood back, the cold lamp behind; snow soft beyond.
- **Place:** shelter (KEY_LOW, night). **Size / angle:** close: the hands and key 420 px; Max's face 300 px above; low.
- **Bands:** top: Night snow and the lamp's glow (y 210-420). | middle: Max's face x 480, y 560 (300 px); the hands and key x 540, y 980. | bottom: Their sleeves; the band holds the dark sleeves and bench.
- **Faces:** Max: moved, still.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the cold lamp BEHIND Max (rim on his hair), a warm glint on the key and the cord
- **Colour:** THE ROPE WORLD golden with snow on Theo's beanie (25-26); the cold shelter (27-29); THEO'S LAMP, the first warm light of the real story (30), warming across three months (31); pale winter daylight warming in the car (32-34). (bake mood `fr_shelter_night`)
- **Big poses (own drawings):** Max looking down at his open hand, three-quarter front, low; Theo's hand giving the key
- **Drawings:** NEW camera KEY_LOW in the shelter; NEW Max looking down at the key; NEW the key on its rope-cord loop; NEW the hand-over drawings
- **Actors at the cut:** max = look_down_key_34F; theo = hand_key; key = loop
- **Clear of band:** Face y 410-710; hands and key y 880-1100; the band y 1290-1440 holds the dark sleeves.

### Shot 30  (1.10 s, frames 2816-2881)  COUCH LAMP: in Theo's flat at night, Max asleep under a blanket on the worn green couch in the near foreground, Theo behind him at the lamp, the lamp the only warm light

- **Idea:** Max sleeps on Theo's couch under a blanket; Theo stands by the lamp. The first warm light since winter began.
- **Who / view:** Couch height in Theo's plain flat at night: MAX near at the lower middle lying on his side on the worn green couch, chest-up, head on a pillow, eyes closed, mouth soft, a blanket to his shoulder (clear lying cues: the cushion under his cheek, the couch arm behind his head, the blanket's fold); behind him at the right THEO standing by THE LAMP, three-quarter front-left, looking at Max, one ball hand at the lamp's switch, the warm lamp glow round him; the coral jacket hung on the coat hook.
- **Place:** theoflat (COUCH_LAMP, lamp_night). **Size / angle:** medium: Max lying chest-up 480 px near; Theo 320 px behind; eye (couch height).
- **Bands:** top: The lamp's warm glow and the plain wall (y 210-520). | middle: Theo's face x 760, y 560 (220 px); Max's face x 420, y 880 (280 px). | bottom: The blanket and couch front; the band holds the couch's shadowed front.
- **Faces:** Max: asleep, peaceful; Theo: steady, a small closed smile.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; THE LAMP BEHIND Theo (warm rim on him and on the blanket's top), a cool window fill from the left
- **Colour:** THEO'S LAMP: the first warm light of the real story since 'Then, one winter'; THE ROPE WORLD golden with snow on Theo's beanie (25-26); the cold shelter (27-29); THEO'S LAMP, the first warm light of the real story (30), warming across three months (31); pale winter daylight warming in the car (32-34). (bake mood `fr_theo_lamp`)
- **Big poses (own drawings):** Max asleep on his side on the couch; Theo standing at the lamp
- **Drawings:** NEW camera COUCH_LAMP in A's TheoFlat, light lamp_night; NEW Max asleep on the couch; NEW Theo at the lamp; NEW blanket
- **Actors at the cut:** max = asleep_couch_side; theo = lamp_stand_34FL
- **Clear of band:** Theo y 450-680; Max's face y 740-1020; the band y 1290-1440 holds the couch front in shadow.

### Shot 31  (1.63 s, frames 2882-2979)  COUCH HIGH: high over the couch and the coffee table, the wall calendar at the top; on 'three' its pages flip three times as the window goes day-night three times; the job printouts stack up; Max at the table writing

- **Idea:** Three months: in one fixed high frame the calendar flips three pages, the window cycles day and night three times, the stack of job printouts grows and the plant on the sill grows, while Max sits at the coffee table applying.
- **Who / view:** High over the couch corner: the wall calendar at the top left (plain pages, a picture on each, NO numerals or month names); MAX sitting forward on the couch at the coffee table, chest-up, three-quarter front, hood down, writing on job printouts with a pen in his ball hand; a small plant on the windowsill at the right; the folded blanket on the couch arm. On 'three': three latched page flips 6 f apart, the window light cycling day-night x3 in linear light (never under 45 %), the printout stack growing in three steps, the plant growing in three steps.
- **Place:** theoflat (COUCH_HIGH, cycle3). **Size / angle:** medium: Max chest-up 430 px; high.
- **Bands:** top: The calendar (y 230-520). | middle: Max's face x 520, y 700 (270 px); the printouts x 540, y 960. | bottom: The coffee table edge; the band holds the table's shadowed edge.
- **Faces:** Max: focused, a little more upright with each step.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the window BEHIND the couch cycling (rim on his hair), the lamp warm at night phases
- **Colour:** THE ROPE WORLD golden with snow on Theo's beanie (25-26); the cold shelter (27-29); THEO'S LAMP, the first warm light of the real story (30), warming across three months (31); pale winter daylight warming in the car (32-34). (bake mood `fr_theo_cycle`)
- **Big poses (own drawings):** Max at the coffee table writing, from high
- **Drawings:** NEW camera COUCH_HIGH in A's TheoFlat, light cycle3; NEW Max writing at the table; NEW calendar page flips (3); NEW printout stack (3 heights); NEW plant (3 sizes)
- **Actors at the cut:** max = table_write_34F_high; calendar = page1; stack = short
- **Swap drawings on beats:** calendar -> flip3 (f2907); stack -> tall (f2907)
- **Clear of band:** Calendar y 230-520; face y 565-835; the printouts y 900-1040; the band y 1290-1440 holds the table edge in shadow.

### Shot 32  (2.02 s, frames 2980-3100)  DRIVER SWAP: the car interior framing of 8 with the seats swapped, in pale winter daylight: Theo at the wheel, Max in the passenger seat in a borrowed tie with a folder

- **Idea:** The car that once picked up others now carries Max: Theo drives him to an interview; Max sits with a folder in a borrowed tie and straightens it as an office building slides past.
- **Who / view:** The interior framing of 8, in pale winter daylight: THEO at the wheel (beanie, green sweater), chest-up, three-quarter front-right, both ball hands on the wheel, eyes on the road; MAX in the passenger seat in the near foreground, chest-up, three-quarter front-left, a borrowed dark tie over a pale shirt under his coral jacket, a folder on his lap; office buildings slide past the windows (no signs); the dashboard clock dark.
- **Place:** car (DRIVER_SWAP, winter_day). **Size / angle:** medium: Theo chest-up 430 px; Max 400 px near; eye.
- **Bands:** top: The windshield and buildings passing (y 210-480). | middle: Theo's face x 380, y 620 (250 px); Max's face x 760, y 760 (270 px). | bottom: The folder and the seat; the band holds the dark seat and dash.
- **Faces:** Max: nervous, hopeful; Theo: calm, eyes on the road.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; pale winter daylight BEHIND them through the windshield (cool rims), warmer than the shelter
- **Colour:** THE ROPE WORLD golden with snow on Theo's beanie (25-26); the cold shelter (27-29); THEO'S LAMP, the first warm light of the real story (30), warming across three months (31); pale winter daylight warming in the car (32-34). (bake mood `fr_car_day`)
- **Big poses (own drawings):** Theo driving, three-quarter front-right; Max in the passenger seat with folder and tie, three-quarter front-left
- **Drawings:** NEW camera DRIVER_SWAP in A's Car, light winter_day; NEW Theo driving; NEW Max in the passenger seat with tie and folder
- **Actors at the cut:** theo = drive_34FR; max = passenger_tie_34FL
- **Clear of band:** Faces y 480-900; the folder y 980-1120; the band y 1290-1440 holds the dark seat and dash.

### Shot 33  (1.72 s, frames 3101-3203)  THEO PROFILE: close on Theo at the wheel in profile, eyes on the road; Max's ball hand and wallet enter from the near right, held out toward him

- **Idea:** And not once: Max holds his open wallet out toward Theo; Theo keeps his eyes on the road.
- **Who / view:** Close in profile from the passenger side: THEO's head and shoulders, beanie, straight level brow, calm eye on the road, both ball hands on the wheel at the lower left; on 'once' Max's ball hand and coral sleeve come in from the near right holding an open wallet toward him (latched hand drawing).
- **Place:** car (THEO_PROFILE, winter_day). **Size / angle:** close: Theo's head and shoulders 520 px; eye.
- **Bands:** top: The window and the passing street (y 210-460). | middle: Theo's face x 540, y 660 (320 px); the wallet x 860, y 900. | bottom: His sweater and the wheel; the band holds the dark dash.
- **Faces:** Theo: calm, unbothered.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; winter daylight BEHIND him through the driver's window (a cool rim on his profile)
- **Colour:** THE ROPE WORLD golden with snow on Theo's beanie (25-26); the cold shelter (27-29); THEO'S LAMP, the first warm light of the real story (30), warming across three months (31); pale winter daylight warming in the car (32-34). (bake mood `fr_car_day`)
- **Big poses (own drawings):** Theo driving in profile
- **Drawings:** NEW camera THEO_PROFILE in A's Car; NEW Theo driving profile; NEW Max's hand with the wallet
- **Actors at the cut:** theo = drive_profile_L; max = hand_wallet_offscreen
- **Clear of band:** Face y 500-820; the wallet y 840-960; the band y 1290-1440 holds the dark dash.

### Shot 34  (1.37 s, frames 3204-3285)  WALLET CLOSE HIGH: high in the car between the seats, Theo's ball hand pushing the wallet gently back into Max's hands and passing him a paper coffee cup; Max's face above, Theo's small smile at the edge

- **Idea:** You owe me: never said. Theo gently pushes the wallet back and hands Max a coffee instead, with a small closed smile.
- **Who / view:** High between the seats: MAX chest-up at the right, three-quarter front-left, the wallet in his lap in both ball hands; THEO's face at the left edge, three-quarter front-right, a small closed smile; on 'owe' Theo's ball hand pushes the wallet gently back and sets a plain paper coffee cup into Max's hands (latched hand drawings).
- **Place:** car (WALLET_CLOSE, winter_day). **Size / angle:** close: Max's face and hands 420 px; Theo's face at the left edge 260 px; high.
- **Bands:** top: The car's dash and windshield light (y 210-460). | middle: Max's face x 700, y 640 (280 px); Theo's face x 200, y 560; the hands x 540, y 940. | bottom: Max's jacket and lap; the band holds the dark seat.
- **Faces:** Max: moved, a small breath; Theo: small closed smile.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; winter daylight BEHIND through the windshield (rims), a warm bounce from the coffee cup
- **Colour:** THE ROPE WORLD golden with snow on Theo's beanie (25-26); the cold shelter (27-29); THEO'S LAMP, the first warm light of the real story (30), warming across three months (31); pale winter daylight warming in the car (32-34). (bake mood `fr_car_day`)
- **Big poses (own drawings):** Max with the wallet in his lap, from high; Theo's hand giving the coffee; Max holding the coffee
- **Drawings:** NEW camera WALLET_CLOSE in A's Car; NEW Max with wallet + coffee drawings; NEW Theo edge smile; NEW paper coffee cup, wallet
- **Actors at the cut:** max = wallet_lap_34FL_high; theo = edge_smile
- **Swap drawings on beats:** theo -> coffee_give (f3222); max -> coffee_hold (f3222)
- **Clear of band:** Faces y 470-790; hands y 860-1060; the band y 1290-1440 holds the dark seat.

### Shot 35  (1.48 s, frames 3286-3374)  STEPS LOW: low on the sunny front steps of Max's new building; Max climbs toward the lens in summer gold, upright, the clean coral jacket, lanyard

- **Idea:** A year later: summer gold, and Max walks up the steps of his own new building, upright, in the clean coral jacket with a work lanyard.
- **Who / view:** Low on sunny front steps: MAX chest-up, three-quarter front-right, upright, chin up, the clean coral jacket over a dark navy shirt, a plain lanyard with a blank card, sleeves pushed up, a small easy smile; his key ring in one ball hand at his hip; the building door and a potted plant behind; summer sky, gold light.
- **Place:** newflat (STEPS_LOW, summer_gold). **Size / angle:** medium: Max chest-up 490 px; low.
- **Bands:** top: Summer sky and the building's warm facade (y 210-520). | middle: Max's face x 500, y 640 (300 px); the key ring x 760, y 1000. | bottom: His jacket; the band holds his coral jacket's shaded lower half and the navy shirt.
- **Faces:** Max: easy small smile, upright.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the summer sun BEHIND him (gold rim on curls and shoulders), warm bounce from the steps
- **Colour:** THE COLOUR SLAM to summer gold; SUMMER GOLD: bright sun, warm walls, the kitchen in gold; the party hats the only saturated spots behind Max's coral. (bake mood `fr_summer_gold`)
- **Big poses (own drawings):** Max (feet look) climbing the steps, three-quarter front-right, from low
- **Drawings:** NEW A's NewFlat with camera STEPS_LOW, light summer_gold; NEW Max 'feet' look climbing; NEW lanyard + key ring
- **Actors at the cut:** max = steps_up_34FR_low
- **Clear of band:** Face y 490-790; the key ring y 960-1040; the band y 1290-1440 holds the coral jacket in shade and the dark navy shirt.

### Shot 36  (1.27 s, frames 3375-3450)  DOOR KEY: at the door, close and level, Max's ball hand turning his key in his own lock; the rope-loop key swinging on the ring beside it; his face above, smiling

- **Idea:** Back on his feet: Max turns his own key in his own door, and on his key ring, swinging, is the spare key on its tan-and-green rope loop. The door swings open onto warm light.
- **Who / view:** Close and level at the door: the key ring in the lower middle, his ball hand turning a key in the lock, and beside it, swinging, THE SPARE KEY ON ITS ROPE-CORD LOOP (tan with the green strand, the small knot); above, MAX's face three-quarter front-left, smiling at it; on 'feet' the key turns and the door swings open (latched door drawings), warm light on his face.
- **Place:** newflat (DOOR_KEY, summer_gold). **Size / angle:** close: the key ring 380 px; Max's face 300 px above; eye.
- **Bands:** top: The door's upper panel in sun (y 210-460). | middle: Max's face x 460, y 560 (300 px); the key ring x 560, y 940. | bottom: The door's lower panel in shade; the band holds the shaded door panel (dark warm grey, luma under 110).
- **Faces:** Max: warm small smile.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the summer sun BEHIND the door frame edge (rim on his curls), then the warm interior light as the door opens
- **Colour:** SUMMER GOLD: bright sun, warm walls, the kitchen in gold; the party hats the only saturated spots behind Max's coral. (bake mood `fr_summer_gold`)
- **Big poses (own drawings):** Max at his door turning the key, three-quarter front-left
- **Drawings:** NEW camera DOOR_KEY in A's NewFlat; NEW Max at the door with the key ring; NEW door drawings (shut, open)
- **Actors at the cut:** max = door_key_34FL; key = ring_swing; door = shut
- **Swap drawings on beats:** door -> open (f3407)
- **Clear of band:** Face y 410-710; the key ring y 860-1040; the band y 1290-1440 holds the shaded lower door panel.

### Shot 37  (1.33 s, frames 3451-3530)  COUNTER LOW: at counter level, the phone lying face down in the near foreground with a cobweb strung from it to the fruit bowl and a film of dust; Max behind at the window making coffee

- **Idea:** Suddenly, the group chat: a phone that has not buzzed in a year lies face down on the counter, dusty, with a cobweb from it to the fruit bowl, while Max hums at the coffee machine behind it.
- **Who / view:** At counter level in the bright kitchen: the phone in the near foreground at the lower middle, lying face down, a thin film of dust on its back, a cobweb strung from its corner to the fruit bowl at the right with a small spider on it; behind, MAX chest-up, three-quarter front-right at the window, making coffee, humming, summer light; the big window behind him, empty.
- **Place:** newflat (COUNTER_LOW, summer_gold). **Size / angle:** close: the phone 420 px; Max 400 px behind; low (counter level).
- **Bands:** top: The big window and summer sky (y 210-500). | middle: Max's face x 640, y 600 (260 px); the phone x 460, y 960 (420 px). | bottom: The counter edge; the band holds the counter's shadowed front.
- **Faces:** Max: content, humming.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the summer window BEHIND Max (gold rim), the counter in soft shade
- **Colour:** SUMMER GOLD: bright sun, warm walls, the kitchen in gold; the party hats the only saturated spots behind Max's coral. (bake mood `fr_summer_kitchen`)
- **Big poses (own drawings):** Max at the coffee machine humming, three-quarter front-right
- **Drawings:** NEW camera COUNTER_LOW in A's NewFlat; NEW phone face down with dust and cobweb + spider; NEW Max at the coffee machine
- **Actors at the cut:** phone = face_down_dust_cobweb; max = coffee_hum_34FR
- **Clear of band:** Max's face y 470-730; the phone y 900-1060; the band y 1290-1440 holds the counter front in shadow.

### Shot 38  (1.53 s, frames 3531-3622)  KITCHEN WIDE: the bright kitchen, Max chest-up big in the foreground right with his mug, the phone on the counter at the left hopping as it buzzes, the big window behind him EMPTY

- **Idea:** The group chat woke up: the phone buzzes so hard it hops across the counter and tears through its cobweb; the spider bails out on its thread; Max turns to look. The big window behind him is empty.
- **Who / view:** Eye level in the bright kitchen: MAX chest-up big at the right, three-quarter front-left, mug in one ball hand, turning his head toward the counter at the left where the phone hops (3 hop drawings on twos, drawn buzz ticks around it, no sound), the blank screen glow pulsing; the cobweb tears and the spider drops out on its thread. Behind him THE BIG WINDOW, summer sky and a tree, EMPTY (the sill at y 900).
- **Place:** newflat (KITCHEN_WIDE, summer_gold). **Size / angle:** medium: Max chest-up 500 px right; eye.
- **Bands:** top: The big window, empty, summer sky (y 210-900). | middle: Max's face x 720, y 620 (300 px); the phone x 260, y 1000. | bottom: The counter; the band holds the counter front and Max's navy shirt in shade.
- **Faces:** Max: mild surprise, eyebrows up.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the summer window BEHIND him (gold rim), warm bounce from the counter
- **Colour:** SUMMER GOLD: bright sun, warm walls, the kitchen in gold; the party hats the only saturated spots behind Max's coral. (bake mood `fr_summer_kitchen`)
- **Big poses (own drawings):** Max with a mug turning, three-quarter front-left; the phone hop drawings (3)
- **Drawings:** NEW camera KITCHEN_WIDE in A's NewFlat (window empty); NEW Max with mug + turn drawing; NEW phone hop drawings (3) + torn web + spider on thread
- **Actors at the cut:** max = mug_34FL; phone = hop_cycle_on2
- **Swap drawings on beats:** phone -> web_torn (f3550); max -> turn_look (f3550)
- **Clear of band:** Max's face y 470-770; the mug y 860-960; the phone y 960-1060; the band y 1290-1440 holds the counter front and his dark navy shirt in shade.

### Shot 39  (2.35 s, frames 3623-3763)  KITCHEN WIDE again: the same locked lens; on the cut, all SIX friends have popped up from below the window sill in one frame, crammed shoulder to shoulder in party hats, grinning; the blowers unroll on 'party'

- **Idea:** Bro, party Saturday?: on the word 'Bro' all six are suddenly in the window at once, in party hats, grinning as if nothing happened, each still with their prop. They arrive faster than they ever left: six at once, the mirror of 'one by one'.
- **Who / view:** The same lens as 38: MAX chest-up big at the right, mug in hand, turned toward the window, brows up; in THE BIG WINDOW behind, crammed shoulder to shoulder from the sill up, the SIX in party hats (GYM cyan, SELFIE yellow, SUIT blue, BOBA pink, GAMER violet, BEATS orange), each face 100-120 px, all grinning, each with their prop (shaker, ring light, watch, boba, console, headphones). On 'party' six party blowers unroll toward Max in sync; on 'Saturday' SELFIE fires a confetti popper.
- **Place:** newflat (KITCHEN_WIDE, summer_gold). **Size / angle:** medium: Max chest-up 480 px right; the six faces together 600 px across the window; eye.
- **Bands:** top: The window crammed with six party-hatted faces (y 300-880): together 600 px across, 55 % of the width. | middle: Max's face x 760, y 640 (290 px). | bottom: The counter; the band holds the counter front and his navy shirt in shade.
- **Faces:** the six: delighted, genuine grins (not villains); Max: brows up, polite surprise.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the summer sun BEHIND the six in the window (gold rims on six hats), warm fill on Max
- **Colour:** SUMMER GOLD: bright sun, warm walls, the kitchen in gold; the party hats the only saturated spots behind Max's coral. (bake mood `fr_summer_kitchen`)
- **Big poses (own drawings):** the six crammed in the window in party hats (one drawing); the six with blowers out; SELFIE popper drawing; Max turned to the window, brows up
- **Drawings:** NEW the six in the window with party hats + props; NEW blowers out drawing; NEW confetti popper + confetti; NEW Max brows-up turned drawing; NEW six party hats
- **Actors at the cut:** max = mug_turned_34FL; six = window_hats_grin; selfie = window_popper_ready
- **Swap drawings on beats:** six -> blowers_out (f3656); selfie -> popper (f3674)
- **Clear of band:** The six faces y 300-880; Max's face y 495-785; blowers y 600-880 (toward Max, never below y 1200); the band y 1290-1440 holds the counter front and navy shirt in shade.

### Shot 40  (1.48 s, frames 3764-3852)  SMILE CLOSE LOW: close on Max's face from a little below, the window party soft behind; on 'smiled' a small closed warm smile and a little friendly lift of the mug

- **Idea:** Max just smiled: not smug, not bitter, at peace. A small closed warm smile, and a little friendly lift of his mug to the window.
- **Who / view:** Close from a little below: MAX's head and shoulders, three-quarter front-right toward the window at the left; behind him, soft but readable, the six party hats in the window; on 'smiled' his mouth closes into a small warm smile, the cheek marks lift, the lids soften (latched face drawings), and he lifts the mug a little toward them.
- **Place:** newflat (SMILE_CLOSE, summer_gold). **Size / angle:** close: Max's head and shoulders 560 px; low (a little below his chin).
- **Bands:** top: The window and the soft party hats (y 210-560). | middle: Max's face x 560, y 700 (360 px); the mug x 820, y 980. | bottom: His jacket and navy shirt; the band holds the coral jacket in shade.
- **Faces:** Max: small closed warm smile (sincere).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the summer window BEHIND him (gold rim on curls), warm fill
- **Colour:** SUMMER GOLD: bright sun, warm walls, the kitchen in gold; the party hats the only saturated spots behind Max's coral. (bake mood `fr_summer_kitchen`)
- **Big poses (own drawings):** Max close, warm smile, three-quarter front-right, from low
- **Drawings:** NEW camera SMILE_CLOSE in A's NewFlat; NEW Max close polite face + warm smile drawings; NEW the six soft in the window
- **Actors at the cut:** max = close_polite_34FR_low; six = window_soft
- **Swap drawings on beats:** max -> warm_smile (f3796)
- **Clear of band:** Face y 520-880; the mug y 940-1040; the band y 1290-1440 holds the coral jacket in shade.

### Shot 41  (1.82 s, frames 3853-3961)  TURN WALK: Max walking toward the lens into the warm room with the phone to his ear, his back to the window; behind him, soft, the six blowers droop one by one

- **Idea:** And called Theo: Max turns from the window and walks toward us with his phone to his ear; behind him the six party blowers droop one after another and one hat slides down over BOBA's glasses.
- **Who / view:** Eye level: MAX chest-up big at the middle, three-quarter front-left, walking toward the lens, the phone at his ear in one ball hand, a small warm smile, the rope-loop key on his lanyard clip; behind him, soft, the window with the six; on 'Theo' the six blowers droop one by one in a 4 f ripple left to right, and one party hat slides down over BOBA's glasses (latched drawings).
- **Place:** newflat (TURN_WALK, summer_gold). **Size / angle:** medium: Max chest-up 520 px; eye.
- **Bands:** top: The window with the six, soft (y 210-620). | middle: Max's face x 520, y 660 (300 px); the phone x 680, y 660. | bottom: His jacket and navy shirt; the band holds the jacket in shade.
- **Faces:** Max: small warm smile; the six: deflating.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the summer window BEHIND him (gold rim), the room's warm fill ahead
- **Colour:** SUMMER GOLD: bright sun, warm walls, the kitchen in gold; the party hats the only saturated spots behind Max's coral. (bake mood `fr_summer_kitchen`)
- **Big poses (own drawings):** Max walking with the phone at his ear, three-quarter front-left; the six blowers drooped, a hat over BOBA's glasses
- **Drawings:** NEW camera TURN_WALK in A's NewFlat; NEW Max phone walk; NEW the six droop drawing (soft)
- **Actors at the cut:** max = phone_walk_34FL; six = window_blowers_out_soft
- **Swap drawings on beats:** six -> blowers_droop (f3881)
- **Clear of band:** Face y 510-810; the phone y 580-740; the band y 1290-1440 holds his coral jacket and navy shirt in shade.

### Shot 43  (0.90 s, frames 4098-4151)  SHELTER HIGH again (the lens of 16): Max alone on the bench in the snow at night, the phone glow on his face

- **Idea:** Your bad days: the exact lonely frame of 16 again, Max alone on the bench in the snow.
- **Who / view:** The lens of 16 exactly: high through falling snow past the shelter's roof corner: MAX alone on the bench, chest-up, three-quarter front-left, hood up, the duffel beside him, the phone's cold glow on his face, one cold lamp above.
- **Place:** shelter (SHELTER_HIGH, night). **Size / angle:** medium: Max chest-up 430 px; high.
- **Bands:** top: The shelter roof edge and snow (y 210-500). | middle: Max's face x 520, y 700 (270 px). | bottom: The bench and duffel; the band holds the dark bench and snow.
- **Faces:** Max: alone, tired.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the cold lamp BEHIND him (cool rim), the phone glow on the face
- **Colour:** SPLIT, then gold: the birthday warm (42), the night shelter cold under the red REAL (43-44); then the rope world's golden hour to the end (45-52); Theo's dark jeans in shadow under the red WON'T (51); the last frame (52) the warmest of the video. (bake mood `fr_shelter_night`)
- **Overlays:** source_tag 'Rözer et al., 2020'
- **Drawings:** (reuse) 16's camera, drawing and light; NEW the source tag plate 'Rözer et al., 2020' (screen-fixed)
- **Actors at the cut:** max = bench_phone_34FL_high
- **Clear of band:** Face y 565-835; the tag y 210-262 at x 80 (top band); the band y 1290-1440 holds the dark bench and snow.

### Shot 44  (1.65 s, frames 4152-4250)  BENCH OTS: the bench from Theo's side, the reverse of 28: over Theo's shoulder (cheek, ear, beanie) to Max beside him, the grocery bags between; on 'real' Theo hands him an orange

- **Idea:** show you who's real: the same bench from the other side, and this time Theo is on it beside Max; on 'real' he hands Max an orange from the bag.
- **Who / view:** Over Theo's left shoulder at bench height: his beanie, ear, cheek and the edge of his straight brow at the near right, snow on the beanie; MAX beside him at the left middle, three-quarter front-left, hood back, looking at him; the grocery bags between them; on 'real' Theo's ball hand passes Max an orange from the bag (latched hand drawings) and Max takes it.
- **Place:** shelter (BENCH_OTS, night). **Size / angle:** two-shot: Theo's shoulder, cheek and beanie near 440 px; Max 380 px; eye.
- **Bands:** top: The shelter glass and night snow (y 210-480). | middle: Max's face x 380, y 660 (260 px); Theo's cheek x 820, y 700; the orange x 560, y 900. | bottom: The bench and bags in night shadow; the band holds the dark bench front and Theo's dark jacket.
- **Faces:** Max: a small grateful breath; Theo: half seen, steady.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the cold lamp BEHIND them (cool rims), a warm glint on the orange
- **Colour:** SPLIT, then gold: the birthday warm (42), the night shelter cold under the red REAL (43-44); then the rope world's golden hour to the end (45-52); Theo's dark jeans in shadow under the red WON'T (51); the last frame (52) the warmest of the video. (bake mood `fr_shelter_night`)
- **Overlays:** source_tag 'Rözer et al., 2020'
- **Big poses (own drawings):** Theo over-the-shoulder on the bench (three-quarter rear-right: cheek, ear, beanie); Max seated looking at him, taking the orange
- **Drawings:** NEW camera BENCH_OTS in the shelter; NEW Theo rear three-quarter seated; NEW Max seated taking an orange; NEW orange hand-pass drawings
- **Actors at the cut:** theo = ots_rear_right_bench; max = sit_look_34FL
- **Clear of band:** Faces y 520-820; the orange y 860-940; the tag y 210-262; the band y 1290-1440 holds the DARK night bench and Theo's dark jacket (luma under 60) behind the red REAL for 4192-4250.

## Questions and checks

1. Rope readability (lead decision 8): A tests the exit frame (4), the cobweb frame (24) and the knot frame (51) at 270x480 before anything renders; if the green strand blurs, thicken it to a full strand; if the tufts blur, make them bigger with an ink tick each.
2. Face rule exceptions, each with a face: 2 is the toe cam (the duck is the face), 17 and 26 and 44 are over-the-shoulder (cheek, ear and brow show), 23 is the split (three faces), 46 and 49 are group/wide shots with readable faces, 51 is the knot push-in with Theo's face in the top band.
3. Short shots forced by the voice: 43 (0.90 s), 50 (1.02 s), 16 (1.05 s), 22 (1.05 s), 28 (1.05 s), 19 (1.07 s): all over 0.8 s.
4. Red words: every red span is over a named cool or dark field in 'clear' (3 LET GO: willow shade on GYM's grey hoodie; 18 OKAY: night; 24 SOON: shaded water; 44 REAL: night bench; 51 WON'T: Theo's dark jeans). Measure with shotutil.red_field on rendered frames across the whole span (luma < 90, r - b <= 10).
5. The bus shelter is B's set rendered by C (27-29, 43-44): B delivers it first; C renders read-only and asks B for changes.
