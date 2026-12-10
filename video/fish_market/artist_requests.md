# fish_market: drawings for the Artists

From the Director, 2026-12-10. Shot list: `video/fish_market/shotlist.md` (`shotlist_full.json`). Look: the depthlight look of genius_habits, crab_pulls and crow_resentment (`video/crow_resentment/build/crow_cast.py`, `video/genius_habits/sheets/`): white ball heads with dot eyes and lids, round ball hands, painted planes with soft form shading, a warm ink line, the source BEHIND the subject (glow, haze, rays, rim) with a warm front fill, one fixed grade baked per shot. The dog is a REAL dog on four legs; the fish are real fish on ice. Motion: `motion_notes.md` and the Memer's acting notes (`meme_plan.md` 2 and 4.2).

**House rules for every shot.** Characters REDRAWN for each shot's camera ('Who / view'), never one rig tilted or warped. **Big figures**: the hero is 35-60 % of the frame width in every shot he leads; people chest-up and overlapping, never side by side at equal size. **Never a back of head as a blank white egg**: every rear three-quarter shows cheek, ear and hair (the hero's curls, the tinkerer's goggles strap, the sigher's beanie). **Every shot has a face.** **Round ball hands**, no digits; held props sink into the ball (bottles, pencils, the glue gun, the marker, the notebook). **The only readable prop text is MY 5-YEAR PLAN** on the notebook cover (cap 60 px+ wherever it must read); shop signs are silhouettes, screens are blank glows, pages and whiteboards are lines only, bottles have blank labels, no brands. **The fish market is bright, wet and cheerful**, the fishmonger smiling: the smell is the only joke. **Crow lessons:** (1) a warm grade turns black and warm-dark things brown: use `fish_cast.keep_mix` inside the masks of the assistants' black uniforms, the black elastic, the dog, the mustard hoodie and the kraft notebook (keep .7-.85); (2) backlit figures from behind become faceless silhouettes: every back light gets a front-side fill, eye catchlights and a brow rim; (3) flat white fails the 4 % flat gate: ice, tiles, perfume-shop gloss, office walls, the whiteboard, the cafe window and the cover need gradients, reflections, mottle and contact shadows (gate the rendered part); (4) light changes inside a shot (2 vs 1, 7 'all day', 14 sunbeam, 25-31 dusk) are fitted in linear light and the night/dusk keeps 45 %+ of the day's brightness, so nothing flashes; (5) key moral pictures (24, 28, 31) are staged big from the cut. **Grade:** one fixed grade per shot (`fish_cast.grade_params` -> `grade_clamp` -> `finish`), black point <= .05, gamma .45-2.6; `grade.SHOT_FISH` is None for 1-31. Caption band y 1290-1440 holds nothing the story needs; safe box x 60-960, y 210-1600.

Split by world so each artist owns whole places and models: A = shots 1, 2, 3, 4, 24 (22 NEW items); B = shots 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 30 (42 NEW items); C = shots 16, 17, 18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 31 (43 NEW items).

## Shared models (one owner; the others import read-only and ask the owner for changes)

| Model | Owner | File | Used by |
|---|---|---|---|
| the hero (plain look, builder look, HSPEC face spec, every pose built from the API) | A | build/fish_cast.py `hero(...)` | A 1-4, 24; B 5-12, 14, 15, 30; C 16-23, 25-29, 31 |
| THE NOTEBOOK, 6 states + open spreads (cover title MY 5-YEAR PLAN) | A | `notebook(...)`, `NOTEBOOK_STATES` | everyone |
| the fishmonger | A | `fishmonger(...)` | A 1-3; B 11 |
| the two perfume assistants (black uniforms: keep_mix) | A | `assistant(..., which=1|2)` | B 5-7, 11 |
| the complainer trio | A | `complainer(..., which=...)` | B 12-15, 30 (far) |
| the builder trio | A | `builder(..., which=...)` | A 24; C 16-23, 25-29, 31 |
| the newcomer | A | `newcomer(...)` | C 31 |
| THE WORKSHOP (one 3D layout, cameras WS_BENCH_LOW, WS_BENCH_HIGH, WS_BOARD_LOW, WS_TOP, WS_DOOR; light states afternoon, later, lamp, dusk) | A | `Workshop()` | A 24; B 30 (the door, looking out); C 16-23, 25-29, 31 |
| the palette PAL (one per shared place), keep_mix, grade_clamp, source_tag, restore, Keeper | A (Director stub now) | `PAL`, helpers | everyone |
| the street of rooms (two shop doors; cafe window opposite the workshop door) | B | build/cast_B.py `Street()` | B 10, 11, 30 |
| the cafe corner | B | build/cast_B.py `Cafe()` | B 12-15, 30 (seen through its window) |

## Batch A: Artist A - the fish market and home (1-4); OWNS build/fish_cast.py: the hero (plain and builder looks), THE NOTEBOOK in all its states, the fishmonger, the two perfume assistants, the complainer trio, the builder trio, the newcomer, the source-tag plate, and the WORKSHOP as one 3D layout with named cameras (B and C render it read-only)

**Sets:** the fish market stall (day + night states, from ice level and from the hero's left), the home hallway and living room (from the stairs), and THE WORKSHOP layout for everyone.

**Cast and props to build:** the whole shared cast (see the shared table: hero, notebook, fishmonger, assistants, both trios, newcomer) + mum, the dog (real, four legs), the shoppers, the fish on ice; cast sheet first (sheets/cast_sheet.jpg), then 1-4, then 24.

### Shot 1  (2.08 s, frames 0-124)  LOW ACROSS THE ICE: a real fish's glassy eye huge in the near tray, the hero rigid behind the counter, racked into focus

- **Idea:** Frame 1: a fish on ice stares at us while, right behind the counter, a young man in a mustard hoodie stands stiff as a statue in a busy, cheerful market, clutching a notebook.
- **Who / view:** At ice level: the near fish in profile across the tray, its glassy eye toward the lens with a sharp white catchlight, scales silver with a coral belly, crushed ice glittering in front. Behind and above it, across the counter, the hero from slightly below, three-quarter front-left: chin tucked, shoulders up to his ears, elbows locked to his sides, both ball hands pressing the kraft notebook flat to his chest (MY 5-YEAR PLAN readable, 70 px cap), dark curls with a warm rim from the morning sun behind the stall. Further back and smaller: the smiling fishmonger in a teal apron and white paper cap lifting a fish, two shoppers squeezing past, a striped awning.
- **Place:** market (the stall, morning). **Size / angle:** medium: the hero chest-up behind the counter, 520 px wide at the shoulders; the near fish 600 px long across the lower middle; low (lens at ice level, looking up past the fish).
- **Bands:** top: The striped awning and the bright market front with the sun glow behind the hero's head (x 600, y 300); his curls at y 330. | middle: Hero's face x 600, y 560 (360 px); the notebook on his chest y 820-1040; the fishmonger small behind-right x 860, y 640. | bottom: The counter edge y 1080 and the ice tray with the near fish y 1080-1260; crushed ice and the tray front run through the band and off the bottom.
- **Faces:** hero: rigid, eyes fixed ahead, lips pressed (the statue); fishmonger: cheerful smile.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the morning sun behind the stall through the open market front (cream-gold), rim on his curls and shoulders, cool bounce off the ice from below, haze over the far aisle
- **Colour:** WET COLD-BRIGHT MORNING: aqua tiles, white-blue ice, silver fish with coral bellies, the morning sun behind the stall (warm cream glow, rim on the hero's curls); the hero's mustard the one warm accent. 2: NIGHT, the same frame in deep blue with one warm amber bulb (mean brightness 45 %+ of shot 1, crow lesson). 3: back to morning. 4: HOME, warm evening lamp amber, sage sofa. (bake mood `fm_market_morning`)
- **Big poses (own drawings):** hero statue clutch, low three-quarter front-left (the drawing reused in 2)
- **Drawings:** NEW hero statue clutch, low three-quarter front-left (notebook clean, title readable); NEW fish on ice near profile, glassy eye to lens; NEW fishmonger lift + slap, smiling, small behind-right; NEW two shoppers squeezing past (soft); NEW market stall from ice level, morning (awning, tiles, ice, rows of fish, sun behind)
- **Actors at the cut:** hero = statue_34L_low; fishmonger = lift_smile; crowd = shoppers_pass; fish = near_profile_eye
- **Swap drawings on beats:** fishmonger -> slap (f89); crowd -> squeeze (f89)
- **Clear of band:** Hero face y 380-740; notebook y 820-1040; fish tray y 1080-1260 (the band holds ice and tray only, no fish eye); fishmonger y 520-900.

### Shot 2  (1.00 s, frames 125-184)  SAME LOW ACROSS THE ICE, NIGHT: the market empty and dark, the hero still standing in the exact same pose

- **Idea:** Hard cut to night, same framing: the market is empty, one bulb swings, the fishmonger pulls the shutter down, and the hero is still standing there exactly the same.
- **Who / view:** The identical frame of shot 1 at night: the ice tray nearly empty (two fish left), tiles in deep blue, ONE warm bulb on a flex swinging above the counter (it lights the hero's face and the notebook warm), the market front dark blue beyond. The hero: the exact shot-1 drawing, pixel for pixel. The fishmonger, three-quarter right at the right edge, both ball hands on the shutter's handle, the shutter halfway down from the top right, his head turned to the hero.
- **Place:** market (the stall, night). **Size / angle:** medium: as 1 (hero 520 px wide); low (as 1).
- **Bands:** top: The half-down shutter from the top right (y 210-520) and the swinging bulb x 520, y 300. | middle: Hero exactly as 1; the fishmonger x 880, y 560, head turned to him. | bottom: The near-empty tray and wet ice in blue, y 1080-1920.
- **Faces:** hero: same rigid stare; fishmonger: stops, looks, blinks (puzzled, kind).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the one swinging bulb above and behind him (warm amber) with a blue night fill from the market front behind; keep 45 %+ of shot 1's brightness
- **Colour:** WET COLD-BRIGHT MORNING: aqua tiles, white-blue ice, silver fish with coral bellies, the morning sun behind the stall (warm cream glow, rim on the hero's curls); the hero's mustard the one warm accent. 2: NIGHT, the same frame in deep blue with one warm amber bulb (mean brightness 45 %+ of shot 1, crow lesson). 3: back to morning. 4: HOME, warm evening lamp amber, sage sofa. (bake mood `fm_market_night`)
- **Big poses (own drawings):** fishmonger at the shutter, head turned
- **Drawings:** NEW market stall at night from the same camera (bulb, shutter half down, near-empty tray); NEW fishmonger pulling the shutter + stare and blink
- **Actors at the cut:** hero = statue_34L_low; fishmonger = shutter_pull; bulb = swing
- **Swap drawings on beats:** fishmonger -> shutter_stare_blink (f145)
- **Clear of band:** As 1; the fishmonger y 400-1000 at x 760-1000.

### Shot 3  (1.70 s, frames 185-286)  CLOSE THREE-QUARTER FROM HIS LEFT across the counter: hands up, and the drop lands on the plan

- **Idea:** He holds both hands up like 'I'm not touching anything', and a slapped fish still flicks one fat drop of fish water dead centre onto his notebook.
- **Who / view:** Close at eye level from the hero's left: ball head turned three-quarter right, curls lit from behind, eyes wide-ish and wary, mouth a flat line; both ball hands raised to shoulder height, palms out (the hands-up 'not touching' pose), the notebook pinned flat under his left arm against his ribs, cover facing us. In front-right, the counter edge and the fishmonger's teal apron and ball hand slapping a big silver fish onto the ice; its tail flicks up in an arc.
- **Place:** market (the counter, morning). **Size / angle:** close: the hero head and chest, 620 px wide with the raised hands; eye level.
- **Bands:** top: His raised ball hands x 300 and x 760, y 420-520; the market glow behind. | middle: His face x 520, y 640 (330 px); the notebook under his arm y 900-1120. | bottom: The counter and the slapped fish y 1150-1260; ice and counter front run through the band.
- **Faces:** hero: wary, then a slow flat look down at the drop (deadpan); fishmonger (apron only): cheerful work.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the market's bright front behind him (cream), rim on the raised ball hands and the drop's glint
- **Colour:** WET COLD-BRIGHT MORNING: aqua tiles, white-blue ice, silver fish with coral bellies, the morning sun behind the stall (warm cream glow, rim on the hero's curls); the hero's mustard the one warm accent. 2: NIGHT, the same frame in deep blue with one warm amber bulb (mean brightness 45 %+ of shot 1, crow lesson). 3: back to morning. 4: HOME, warm evening lamp amber, sage sofa. (bake mood `fm_market_morning`)
- **Overlays:** source_tag 'Based on an old proverb'
- **Big poses (own drawings):** hero hands up, palms out, three-quarter right, close; hero hands up looking down
- **Drawings:** NEW hero hands-up close three-quarter right; NEW hero hands-up looking down; NEW slapped fish tail-flick x3; NEW fish-water drop arc + splash on the cover
- **Actors at the cut:** hero = handsup_34R; fish = held_by_monger; notebook = clean_under_arm
- **Swap drawings on beats:** fish -> slap_flick (f204); notebook -> drop (f223); hero -> handsup_lookdown (f240)
- **Clear of band:** Hands y 400-540; face y 470-810; notebook y 900-1120; slapped fish y 1150-1260 (above the band's lower part; its tail arcs up, not down).

### Shot 4  (2.40 s, frames 287-430)  HIGH FROM THE STAIRS: home, the dog glued to his leg, mum pinching her nose without looking up

- **Idea:** Home: mum pinches her nose without looking up from her phone, the dog jumps up and glues its nose to his pocket, and he sniffs his own sleeve and smells nothing.
- **Who / view:** From the stairs above: the hero three-quarter front-right just inside the front door, seen from above (curls on top, face tipped up a little, the notebook under one arm with the drop stain), the backpack strap; the dog in profile up on its hind legs with both front paws on his thigh, nose pressed into his hoodie pocket, tail up, one folded ear; beyond, mum on the sage sofa under the lamp, reading glasses, phone in one ball hand, the other ball hand pinching her nose, eyes still on the phone.
- **Place:** home (the hallway into the living room, evening). **Size / angle:** medium: the hero from the thighs up, 480 px wide; the dog up on its hind legs 330 px wide; mum on the sofa 260 px wide in the mid-ground; high (from the stairs, looking down).
- **Bands:** top: Mum on the sofa x 760, y 440 (her face 150 px) under the lamp glow; the warm living room. | middle: Hero face x 420, y 700 (300 px); the dog's head at his hip x 560, y 1000. | bottom: The hallway rug and floorboards y 1180-1920; the dog's hind legs and tail end above y 1280; the band holds rug only.
- **Faces:** mum: pinched nose, eyes on the phone (casual); dog: blissful nose; hero: eyes shut sniffing, then a blank shrug.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the living-room lamp behind mum (amber), a rim on the hero's curls from it, the cool door glass behind him
- **Colour:** WET COLD-BRIGHT MORNING: aqua tiles, white-blue ice, silver fish with coral bellies, the morning sun behind the stall (warm cream glow, rim on the hero's curls); the hero's mustard the one warm accent. 2: NIGHT, the same frame in deep blue with one warm amber bulb (mean brightness 45 %+ of shot 1, crow lesson). 3: back to morning. 4: HOME, warm evening lamp amber, sage sofa. (bake mood `fm_home_lamp`)
- **Overlays:** source_tag 'Based on an old proverb'
- **Big poses (own drawings):** hero sniffing his sleeve (high three-quarter); hero blank shrug (high three-quarter); dog up on hind legs, nose to pocket; mum pinching her nose, eyes on phone
- **Drawings:** NEW hero entering, high three-quarter front-right; NEW hero sleeve sniff; NEW hero blank shrug; NEW dog (real, four legs) lifting its head, then up on its hind legs sniffing, tail cycle; NEW mum on the sofa: phone, then nose-pinch; NEW home hallway + living room from the stairs, evening lamp
- **Actors at the cut:** hero = enter_34R_high; dog = rug_lift_head; mum = sofa_phone
- **Swap drawings on beats:** mum -> nosepinch_phone (f332); dog -> jumpup_sniff (f332); hero -> sleeve_sniff (f352); hero -> shrug_blank (f380)
- **Clear of band:** Mum y 330-620; hero face y 550-850; dog y 900-1270; band holds rug.

### Shot 24  (2.33 s, frames 2301-2440)  CLOSE, TWO IN DEPTH at the bench: the tinkerer sniffs the notebook and pinches her nose; he sniffs it and smells nothing

- **Idea:** PAYOFF (moved from the CTA): the tinkerer leans over, sniffs his notebook once and pinches her nose; he sniffs it himself, smells nothing, shrugs and smiles. The fish market never left.
- **Who / view:** Close at eye level under the lamp: the hero near-right holding the closed notebook up in both ball hands, cover to us (MY 5-YEAR PLAN with the fish-water stain, the pink spritz, the mug ring, the blotter strip), goggles up; the tinkerer leaning in from behind-left, nose to the cover; then her ball hand pinching her nose (mum's drawing from 4, mirrored), eyes squeezed; then the hero lifts the cover to his own nose, sniffs (eyes shut, chin up): nothing; the shrug from 4 and a small smile.
- **Place:** workshop (the bench, lamp). **Size / angle:** close: the hero near-right 560 px wide holding the notebook; the tinkerer leaning in from behind-left 360 px; eye level.
- **Bands:** top: The lamp glow behind, y 220-420. | middle: Tinkerer face x 330, y 560 (230 px); hero face x 700, y 620 (330 px); the cover x 540, y 900 (420 px wide, title cap 64 px). | bottom: His forearms and the bench y 1100-1250; band holds bench.
- **Faces:** tinkerer: pinched nose, squeezed eyes; hero: blank sniff, then shrug and a warm smile.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind the tinkerer (amber), rim on the cover's edge
- **Colour:** WORKSHOP AFTERNOON GOLD, a little deeper each shot; 22 the whiteboard's cream with a warm rim; 24 the lamp's amber. (bake mood `fm_workshop_lamp`)
- **Overlays:** source_tag 'Chartrand & Bargh, 1999'
- **Big poses (own drawings):** hero holding the notebook up, cover to us; tinkerer leaning in and pinching her nose; hero sniffing the cover; hero shrug-smile (close)
- **Drawings:** NEW hero holding the cover up (close); NEW tinkerer sniff + nose-pinch (mirror of mum's); NEW hero cover sniff; NEW hero shrug smile close; NEW notebook cover all marks (drop, spritz, strip, ring)
- **Actors at the cut:** hero = cover_up_34L; tinkerer = lean_in_sniff
- **Swap drawings on beats:** tinkerer -> nosepinch (f2321); hero -> cover_sniff (f2350); hero -> shrug_smile (f2384)
- **Clear of band:** Faces y 420-800; cover y 690-1110; band holds bench.

## Batch B: Artist B - the perfume shop, the office, the street of rooms (two doors; the tug; the view from the workshop door in 30) and the complainers' cafe (5-15, 30); B owns the street and the cafe sets (cast_B.py)

**Sets:** the perfume shop (door side, aisle, window shelf), the office desk area (over the partition + close), the street of rooms (eye level, first-floor high, from the workshop door), the cafe corner (across the table, low, from the window, the 2.4x panorama for the pan).

**Cast and props to build:** the three office colleagues (B's own, cast_B.py), the fly and the pink shimmer, the mist cones, the sunbeam and blind, tester bottles and blotter strips (generic, blank labels).

### Shot 5  (1.07 s, frames 431-494)  EYE LEVEL INSIDE THE DOOR: he walks in calm; two heads peek from behind the mirrored pillars

- **Idea:** He steps into a glossy perfume shop calmly, while behind the mirrored pillars at both edges two assistants peek out, waiting.
- **Who / view:** Inside the shop at eye level facing the glass door: the hero three-quarter front-left stepping in, notebook clutched at his chest (drop stain), shoulders relaxed, bright street behind him through the door glass. Left and right edges: tall mirrored pillars, and from behind each, from the 'same' beat on, half an assistant's head (bun on the left, side-part on the right) and one eye, plus a tester bottle's tip.
- **Place:** perfume (inside, facing the door). **Size / angle:** medium: the hero from the waist up stepping in, 460 px wide; two assistant heads 170 px at the edges; eye level.
- **Bands:** top: Gold-edged glass shelves of generic bottles and a warm glow from the door behind his head (x 540, y 300). | middle: Hero face x 520, y 620 (300 px); the assistants' peeking heads x 90 and x 990, y 560. | bottom: Glossy floor reflections y 1100-1920; his body cut by the bottom; the band holds floor and hoodie.
- **Faces:** hero: calm, pleased; assistants: wide-eyed, eager.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the bright street behind the door glass, glowing around him; warm shelf glow at the edges
- **Colour:** GLOSSY BLUSH: pink walls, warm white glow, gold edges, pale glass blue; black uniforms and their blush scarves (keep-mix); 7 the window light warms to evening gold on 'day'. 8-9 OFFICE: cool teal-grey daylight, the hero's mustard the warm spot. (bake mood `fm_perfume_gloss`)
- **Big poses (own drawings):** hero walking in, three-quarter front-left
- **Drawings:** NEW perfume shop interior toward the door (pillars, shelves, glow); NEW hero walking in, three-quarter front-left; NEW assistants' peeking heads x2 at the pillar edges
- **Actors at the cut:** hero = walk_in_34L; assistants = hidden
- **Swap drawings on beats:** assistants -> peek (f462)
- **Clear of band:** Hero face y 470-780; peeking heads y 470-660; band holds floor.

### Shot 6  (1.27 s, frames 495-570)  LOW INSIDE THE AMBUSH: two tester bottles aimed like pistols from both sides, he shields the notebook

- **Idea:** The two assistants swing in from both sides with tester bottles raised like pistols, and he turns his shoulder to shield the notebook, not his face; it gets spritzed anyway.
- **Who / view:** Low at his chest: the hero three-quarter left, his near shoulder turned toward the lens-right, both arms wrapped around the notebook held away from the spray, his face squinting the other way; from the left edge, assistant 1 (high bun, black uniform, blush scarf) with a tester bottle held out level in a ball hand like a pistol; from the right edge, assistant 2 (side-part) with a bottle and a fan of white blotter strips; soft cones of mist meeting on the notebook. Mirrored ceiling glow above.
- **Place:** perfume (the aisle). **Size / angle:** close: the hero head and chest 560 px wide; the assistants' arms and heads cut by the left and right edges; low (lens at his chest, looking up).
- **Bands:** top: The two bottles and the mist cones meeting, y 300-520; glossy ceiling lights. | middle: Hero face x 600, y 640 (320 px); the notebook in his arms x 420, y 900. | bottom: His hoodie and arms, the glossy counter edge y 1150; band holds hoodie and counter.
- **Faces:** hero: squint, protective; assistants: big eager smiles.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the glossy ceiling lights behind and above (warm white), mist lit from behind like haze
- **Colour:** GLOSSY BLUSH: pink walls, warm white glow, gold edges, pale glass blue; black uniforms and their blush scarves (keep-mix); 7 the window light warms to evening gold on 'day'. 8-9 OFFICE: cool teal-grey daylight, the hero's mustard the warm spot. (bake mood `fm_perfume_gloss`)
- **Big poses (own drawings):** hero shielding the notebook, low three-quarter left; assistant 1 aiming a tester bottle from the left edge; assistant 2 aiming with a blotter fan from the right edge
- **Drawings:** NEW hero shielding pose, low; NEW assistant 1 aiming (edge); NEW assistant 2 aiming + blotter fan (edge); NEW mist cones + puffs; NEW perfume aisle from low (ceiling lights)
- **Actors at the cut:** hero = shield_notebook_34L_low; assistants = aim_both; notebook = drop_in_arms
- **Swap drawings on beats:** notebook -> spritz_strip (f522)
- **Clear of band:** Bottles y 300-520; face y 480-800; notebook y 780-1040; band holds hoodie.

### Shot 7  (2.48 s, frames 571-719)  PROFILE AT THE SHELF by the window: the price under the bottle, then the clam

- **Idea:** He tips a bottle to read the price underneath, his eyes shrink, he sets it back with great care and clamps his wallet under the notebook like a shut clam, and the light outside turns to evening.
- **Who / view:** Profile facing right at eye level: the hero holding a generic perfume bottle tipped up over his face with one ball hand, reading its underside (no readable price: a small blank tag), the other arm holding the notebook and wallet against his ribs; the glass shelf of bottles beside him, the shop window behind with the street's daylight, assistant 2 small and soft far behind with a blotter fan.
- **Place:** perfume (the shelf by the window). **Size / angle:** medium: the hero waist-up in profile, 480 px wide; eye level.
- **Bands:** top: The shop window and street light behind (x 700, y 360), gold shelf edges. | middle: Hero face x 480, y 640 (300 px); the tipped bottle at x 600, y 520. | bottom: Shelf and counter edge y 1150-1250; hoodie and arms to the bottom; band holds counter.
- **Faces:** hero: pupils shrink (no round eyes: those are saved for 19), then lips pressed, smug-safe.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the shop window behind him (daylight to evening gold on 'day'), rim on his profile
- **Colour:** GLOSSY BLUSH: pink walls, warm white glow, gold edges, pale glass blue; black uniforms and their blush scarves (keep-mix); 7 the window light warms to evening gold on 'day'. 8-9 OFFICE: cool teal-grey daylight, the hero's mustard the warm spot. (bake mood `fm_perfume_evening`)
- **Big poses (own drawings):** hero reading the bottle underside (profile); hero wallet clam: arms crossed over notebook and wallet (profile)
- **Drawings:** NEW hero profile tipping a bottle; NEW hero price-read face; NEW hero wallet clam (profile); NEW perfume shelf by the window, day and evening light states
- **Actors at the cut:** hero = bottle_tip_profile; assistants = far_soft
- **Swap drawings on beats:** hero -> price_read (f591); hero -> wallet_clam (f616)
- **Clear of band:** Face y 490-800; bottle y 440-600; crossed arms y 820-1100; band holds counter.

### Shot 8  (0.98 s, frames 720-778)  HIGH OVER THE PARTITION: a ring of tilted sniffing heads around one upright head

- **Idea:** At his desk, two colleagues lean in from both sides with their eyes shut, sniffing him blissfully, and a third pops up over the partition.
- **Who / view:** From above the partition: the hero at his desk three-quarter front, upright, curls from above, the plain mustard hoodie; colleague 1 (side-parting, pale blue shirt) leaning in from the left 30 degrees off vertical, eyes shut, nose up, blissful; colleague 2 (high ponytail, lilac blouse) the same from the right; from the 'still' beat, colleague 3's bald crown and blissful face rising over the far partition behind him.
- **Place:** office (his desk). **Size / angle:** medium: the hero seated chest-up 440 px wide; two colleagues leaning in from left and right, 360 px each; high (over the partition).
- **Bands:** top: Colleague 3's head rising over the far partition (x 540, y 330); cool office windows. | middle: Hero face x 540, y 680 (290 px); the leaning heads x 230 and x 850, y 600. | bottom: His desk, keyboard, mug and the notebook lying on it y 1050-1250; band holds desk top.
- **Faces:** colleagues: blissful, eyes shut; hero: puzzled, still.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the office windows behind the far partition (cool daylight), rims on the leaning heads
- **Colour:** GLOSSY BLUSH: pink walls, warm white glow, gold edges, pale glass blue; black uniforms and their blush scarves (keep-mix); 7 the window light warms to evening gold on 'day'. 8-9 OFFICE: cool teal-grey daylight, the hero's mustard the warm spot. (bake mood `fm_office_day`)
- **Big poses (own drawings):** colleague 1 leaning 30 degrees, sniffing; colleague 2 leaning 30 degrees, sniffing; colleague 3 rising over the partition
- **Drawings:** NEW office desk area from above the partition; NEW hero seated upright, high three-quarter front; NEW colleagues x3 (lean-in sniffers)
- **Actors at the cut:** hero = desk_upright_34; colleagues = lean_in_two
- **Swap drawings on beats:** colleagues -> third_rises (f744)
- **Clear of band:** Heads y 330-760; hero face y 540-830; band holds the desk top (the notebook on the desk sits at y 1100-1250, above the band).

### Shot 9  (1.48 s, frames 779-867)  CLOSE AT EYE LEVEL: he glances down at his plain hoodie, then turns to the lens with a tiny smug half-smile

- **Idea:** He glances down at his plain hoodie, then turns slowly to the lens with a tiny smug half-smile and one brow up: he bought nothing.
- **Who / view:** Close at eye level: the hero three-quarter right, the plain mustard hoodie collar and earbuds, curls with a cool window rim; soft at the left and right edges, the blissful leaning faces of colleagues 1 and 2 (out of focus). On the beat his eyes drop to the hoodie, then the head turns through three-quarter to face the lens: a tiny half-smile and one raised brow.
- **Place:** office (his desk, reverse of 8). **Size / angle:** close: the hero head and shoulders 640 px wide; eye level.
- **Bands:** top: Cool office window glow behind his curls (x 560, y 300). | middle: Hero face x 540, y 640 (420 px); the soft colleagues at x 80 and x 1000, y 560. | bottom: Hoodie collar and chest to the bottom edge; band holds hoodie.
- **Faces:** hero: glance down, then smug half-smile, one brow up (small, never a wink); colleagues: still blissful, soft.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the window behind him (cool), soft warm fill on his face from the desk lamp
- **Colour:** GLOSSY BLUSH: pink walls, warm white glow, gold edges, pale glass blue; black uniforms and their blush scarves (keep-mix); 7 the window light warms to evening gold on 'day'. 8-9 OFFICE: cool teal-grey daylight, the hero's mustard the warm spot. (bake mood `fm_office_day`)
- **Big poses (own drawings):** hero turning to the lens, close (3 turn drawings)
- **Drawings:** NEW hero close three-quarter right (office); NEW hero glance down; NEW hero head turn x3 to the lens, smug half-smile; NEW office close background with two soft colleagues
- **Actors at the cut:** hero = close_34R; colleagues = soft_edges
- **Swap drawings on beats:** hero -> glance_down (f799); hero -> smug_to_lens (f828)
- **Clear of band:** Face y 420-860; band holds hoodie.

### Shot 10  (2.15 s, frames 868-996)  EYE LEVEL BETWEEN THE TWO DOORS: the fish market's aqua door left, the perfume shop's pink door right, him in the middle

- **Idea:** Between the fish market's door and the perfume shop's door, he sniffs one sleeve (a fly circles it), then the other (a pink shimmer), and frowns.
- **Who / view:** Eye level on the pavement: the fish market's aqua door and striped awning cut by the left edge (ice glow inside), the perfume shop's pink glass door cut by the right edge (warm glow inside); the hero between them, three-quarter front, notebook under one arm (drop stain, blotter strip), lifting his left sleeve to his nose; later the right one. A small fly circles the left sleeve; a faint pink shimmer rises off the right one.
- **Place:** street (between the two shop doors, dusk). **Size / angle:** medium: the hero chest-up 500 px wide, centred low; the two doors at the edges; eye level.
- **Bands:** top: The two shop signs' shapes (no words): a fish silhouette on the left, a bottle silhouette on the right, y 260-400; dusk sky between. | middle: Hero face x 540, y 680 (320 px); his raised sleeve at x 380 or x 700, y 760. | bottom: The pavement and his body cut by the bottom; band holds hoodie and pavement.
- **Faces:** hero: eyes shut sniffing, then a puzzled frown.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the dusk sky behind him down the street (peach), aqua and pink door glows at the edges
- **Colour:** DUSK STREET: peach sky low, blue above; the market door aqua on the left, the perfume door pink on the right: the two rooms in two colours with him between. (bake mood `fm_street_dusk`)
- **Big poses (own drawings):** hero sniffing left sleeve; hero sniffing right sleeve, frowning
- **Drawings:** NEW street between the two shop doors, dusk, eye level; NEW hero sniff left + fly; NEW hero sniff right + frown + pink shimmer
- **Actors at the cut:** hero = between_doors_34
- **Swap drawings on beats:** hero -> sniff_left (f900); hero -> sniff_right_frown (f943)
- **Clear of band:** Face y 520-840; sleeves y 700-820; band holds pavement.

### Shot 11  (2.18 s, frames 997-1127)  HIGH FROM A FIRST-FLOOR WINDOW: the tug-of-war across the pavement

- **Idea:** The fishmonger takes one of his arms and the perfume assistant the other, and they pull; he is stretched between the two doors with a resigned face while they glare at each other.
- **Who / view:** From a first-floor window: the pavement between the aqua door (left) and the pink door (right); the fishmonger leaning back out of the left door holding the hero's left ball hand in both of his; assistant 1 leaning back out of the right door holding his right ball hand; the hero between them, arms stretched wide (one smooth arm shape each), feet sliding, the notebook tucked under his chin, face flat and resigned looking up at us; the two pullers glare at each other across him.
- **Place:** street (from above, dusk). **Size / angle:** wide: the three whole figures across the pavement, the hero 620 px wide stretched; high (from a first-floor window).
- **Bands:** top: The two door awnings from above, y 230-420. | middle: The three figures across the frame y 560-1180: hero face x 540, y 640 (220 px). | bottom: Pavement slabs and the sliding feet y 1100-1250, kerb and road below the band.
- **Faces:** hero: flat, resigned; fishmonger and assistant: glaring at each other (never at him).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the low dusk sun behind the street's far end, long shadows across the pavement
- **Colour:** DUSK STREET: peach sky low, blue above; the market door aqua on the left, the perfume door pink on the right: the two rooms in two colours with him between. (bake mood `fm_street_dusk`)
- **Big poses (own drawings):** hero stretched in the tug (high); fishmonger pulling from the door; assistant 1 pulling from the door
- **Drawings:** NEW street from a first-floor window, dusk; NEW hero stretched tug, notebook under chin; NEW fishmonger pull; NEW assistant 1 pull
- **Actors at the cut:** hero = grabbed_both; fishmonger = reach_from_door; assistants = reach_from_door
- **Swap drawings on beats:** hero -> tug_stretched (f1031); fishmonger -> tug_pull (f1031); assistants -> tug_pull (f1031)
- **Clear of band:** Figures y 560-1250; feet above the band; band holds pavement.

### Shot 12  (2.30 s, frames 1128-1265)  EYE LEVEL ACROSS THE CAFE TABLE: he has just landed in the chair, and three grey heads turn to him at once

- **Idea:** Colour slam to grey: he has just been plonked into a cafe chair, and the three complainers turn their heads to him in one movement.
- **Who / view:** Across the small round table at eye level: the hero near the right in a NEW landing drawing (just dropped into the chair, shoulders bounced up, notebook on his lap, mustard bright), behind and left the three complainers in depth around the table, in grey and olive, slumped, faces toward each other; rain streaks on the window behind; on the beat, all three heads turn to him in one movement.
- **Place:** cafe (the corner table, rain). **Size / angle:** medium: the hero seated chest-up front-right 500 px wide; the three complainers behind-left in depth, 260-320 px each; eye level.
- **Bands:** top: The rain-streaked window and grey sky, y 210-520. | middle: Hero face x 720, y 680 (330 px); the trio's faces x 200, x 360, x 470, y 560-700. | bottom: Table top with empty mugs and crumpled napkins y 1080-1250; band holds table edge.
- **Faces:** hero: startled-upright; complainers: flat, then a unison stare.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the rainy window behind the trio (flat cool), a weak rim; the hero's hoodie the only warm
- **Colour:** COLOUR SLAM to FLAT GREY-BLUE: rain on the window, slate, olive, grey; the hero's mustard the only warm thing in the frame. (bake mood `fm_cafe_grey`)
- **Overlays:** source_tag 'Hatfield et al., 1993'
- **Big poses (own drawings):** hero landing slump in the chair (three-quarter front-right); complainers x3 unison head turn
- **Drawings:** NEW cafe corner across the table, eye level, rain; NEW hero landing slump; NEW complainers x3 slumped + turned (A designs, B poses)
- **Actors at the cut:** hero = landing_slump_34R; complainers = slumped_inward
- **Swap drawings on beats:** complainers -> unison_turn (f1196)
- **Clear of band:** Faces y 470-850; tag at y 236; band holds table top.

### Shot 13  (1.27 s, frames 1266-1341)  LOW ACROSS THE TABLE: the three complainers in rows up the frame, the hero's warm shoulder and cheek at the near edge

- **Idea:** The three complainers, big and overlapping in rows up the frame: one rolls her eyes, one sighs on his hand, one turns his phone to show the others.
- **Who / view:** From table level: the eye-roller near-right, grey cardigan and grey scarf wound to her chin, arms folded, dots rolled up under half lids; behind-left the sigher in his slate beanie, cheek squashed on a ball hand, a breath puff; at the back the doom-scroller in his olive jacket holding up a phone (blank cool glow); at the near left edge the hero's mustard shoulder, cheek, ear and curls (three-quarter rear, his face edge visible).
- **Place:** cafe (the table). **Size / angle:** medium: the trio stacked in depth 380-460 px each; the hero's shoulder and cheek cut by the near left edge; low (table level).
- **Bands:** top: The doom-scroller's raised phone glow x 640, y 330; rain on the window. | middle: Eye-roller face x 700, y 760 (300 px); sigher x 380, y 560; scroller x 640, y 420. | bottom: Mugs and the table edge y 1100-1250; hero's shoulder edge x 0-180, y 900-1920; band holds table.
- **Faces:** eye-roller: eyes rolled; sigher: deep sigh; scroller: moaning, brows pinched.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the rainy window behind the trio (cool), phone glow on the scroller
- **Colour:** 13-15 the cafe GREY (14: one gold sunbeam for 40 f, then grey again); 16-19 the WORKSHOP WARM LAMP GOLD: rust, orange, denim, wood, sawdust in the shafts; the hero's mustard blends in here. (bake mood `fm_cafe_grey`)
- **Overlays:** source_tag 'Schwartz-Mette & Rose, 2012'
- **Big poses (own drawings):** eye-roller arms folded, eyes rolled (low); sigher cheek on hand (low); doom-scroller showing phone (low)
- **Drawings:** NEW cafe table from low (window, rain); NEW complainer trio low poses x3; NEW hero shoulder/cheek edge three-quarter rear
- **Actors at the cut:** complainers = moan_trio; hero = edge_shoulder
- **Swap drawings on beats:** complainers -> phone_show (f1288)
- **Clear of band:** Faces y 330-920; band holds table; tag y 236.

### Shot 14  (1.88 s, frames 1342-1454)  HIGH FROM THE WINDOW: a gold sunbeam lands on the grey table; the eye-roller pulls the blind down without unfolding her arms

- **Idea:** The rain stops and a warm sunbeam lands on the table; all three turn to it, and the eye-roller tugs the blind down. Grey again.
- **Who / view:** From up by the window: the round table below with the three complainers around it, faces turned up toward us and the light; the hero at the near-bottom edge upright, the notebook open on his lap, mustard bright; on the beat a warm gold sunbeam falls through the window across the table and their faces; then the eye-roller's ball hand reaches up (arms otherwise still folded) and the blind's lower bar comes down through the top of the frame: grey again.
- **Place:** cafe (from the window, high). **Size / angle:** medium: the table from above with the trio around it, 300-380 px each; the hero at the near edge upright, 420 px; high (from the window blind).
- **Bands:** top: The blind's bar descending from y 210 on the second beat; window light. | middle: Trio faces y 520-760; the beam pool on the table x 540, y 820. | bottom: The hero upright at the near edge y 900-1250 (face 300 px at y 1000) with the open notebook on his lap; band holds his knees and the table.
- **Faces:** trio: squint at the light, annoyed; eye-roller: flat tug; hero: hopeful in the light, then grey.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the window behind the lens side: cool, then the gold sunbeam behind the trio's heads for 40 f
- **Colour:** 13-15 the cafe GREY (14: one gold sunbeam for 40 f, then grey again); 16-19 the WORKSHOP WARM LAMP GOLD: rust, orange, denim, wood, sawdust in the shafts; the hero's mustard blends in here. (bake mood `fm_cafe_grey`)
- **Overlays:** source_tag 'Schwartz-Mette & Rose, 2012'
- **Big poses (own drawings):** complainers turned up to the light (high); eye-roller tugging the blind
- **Drawings:** NEW cafe from the window, high (table, trio, hero); NEW sunbeam light state; NEW blind + tug drawings
- **Actors at the cut:** complainers = table_from_high; hero = upright_lap_notebook
- **Swap drawings on beats:** complainers -> squint_up (f1395); complainers -> blind_tug (f1422)
- **Clear of band:** Faces y 520-1180 (the hero's face at y 900-1100, above the band); blind y 210-420; band holds his knees and table edge.

### Shot 15  (2.17 s, frames 1455-1584)  ONE CONTINUOUS EASED PAN along the table at eye level: slump, slump, slump, and the fourth slump is him

- **Idea:** A slow pan along the cafe table passes three slumped complainers and settles on the fourth: the hero, in the exact same slump, cheek on hand, with the sigher's mug sitting on his notebook.
- **Who / view:** Eye level along the table: the eye-roller slumped (scarf to chin), the sigher slumped (cheek on ball hand), the doom-scroller slumped (phone face down), and at the end the hero in the identical slump, cheek squashed on his ball hand, lids at half, mouth down, someone's grey scarf now round his neck, his mustard hoodie the only warm thing; in front of him on the table, the notebook with the sigher's mug sitting on it (R3), the title visible under the mug's edge.
- **Place:** cafe (along the table). **Size / angle:** medium: each slump chest-up 460 px wide as the pan passes; the hero 500 px at the settle; eye level.
- **Bands:** top: Grey window and rain behind each head, y 210-480. | middle: Each face y 560-720 as the pan passes; the hero's face x 560, y 640 at the settle (330 px). | bottom: The table and mugs y 1060-1250; the notebook with the mug on it x 540, y 1150; band holds table edge.
- **Faces:** all four: the same slump (lids half, mouth down); the hero's a line-for-line copy of the sigher's.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the rainy window behind each head along the table (cool, even)
- **Colour:** 13-15 the cafe GREY (14: one gold sunbeam for 40 f, then grey again); 16-19 the WORKSHOP WARM LAMP GOLD: rust, orange, denim, wood, sawdust in the shafts; the hero's mustard blends in here. (bake mood `fm_cafe_grey`)
- **Big poses (own drawings):** hero slump copy of the sigher, cheek on hand, borrowed scarf
- **Drawings:** NEW cafe table panorama (2.4x wide) at eye level; NEW slump drawings x3 (eye-roller, sigher, scroller); NEW hero slump copy with borrowed scarf; NEW notebook under the mug (ring)
- **Actors at the cut:** complainers = slump_row; hero = slump_copy
- **Swap drawings on beats:** hero -> slump_copy_sigh (f1516)
- **Clear of band:** Faces y 480-800; mug and notebook y 1080-1260 above the band's lower half (the mug top at y 1090); band holds table edge.

### Shot 30  (2.07 s, frames 2923-3046)  FROM THE WORKSHOP DOOR (WS_DOOR) looking out: he holds the warm door, across the blue street the grey cafe window

- **Idea:** At the workshop's open door, warm light behind him, he looks across the blue dusk street at the grey cafe window, where three figures sit small and still; he turns back in.
- **Who / view:** From just inside the workshop door at eye level: the hero near-right three-quarter front-left holding the door frame, the workshop's gold spilling past him onto the pavement; across the blue-dusk street the cafe's rain-dark window with three small grey figures at their table (neutral, still; no faces needed at that size), a street lamp, the fish market's aqua awning far up the street on the left.
- **Place:** street (from the workshop door, blue dusk; the same street as 10-11 from its other end). **Size / angle:** medium: the hero chest-up near-right 500 px wide in the doorway; the cafe window small across the street; eye level.
- **Bands:** top: The street lamp and blue dusk sky, y 210-520. | middle: Hero face x 720, y 640 (330 px); the cafe window x 300, y 640 (260 px wide). | bottom: The gold spill on the pavement y 1000-1920; band holds pavement.
- **Faces:** hero: calm, decided; he turns back toward the warm room.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the workshop's gold behind him spilling out, the blue dusk street beyond
- **Colour:** QUIET: WORKSHOP EVENING, the window dusk orange behind, the lamp warmer, deeper shadows; 30 the street at blue dusk with the cafe window grey across the way and the workshop's gold spilling out; 31 the warmest frame of the video. (bake mood `fm_street_blue_dusk`)
- **Big poses (own drawings):** hero in the doorway looking out, then turning back
- **Drawings:** NEW street from the workshop door at blue dusk (cafe window across, awning far left); NEW hero in the doorway (look out, turn back); NEW three far cafe figures (tiny, neutral)
- **Actors at the cut:** hero = door_look_out
- **Swap drawings on beats:** hero -> turn_back_in (f2983)
- **Clear of band:** Face y 470-820; band holds the gold-lit pavement.

## Batch C: Artist C - the builders' workshop (16-23, 25-29, 31): arrival, the planner's sketch, the double-take, the list, the quiet advice, the newcomer (the payoff 24 is A's: it reuses A's nose-pinch and shrug drawings); C draws in A's Workshop layout (cast_C.py for C's own props)

**Sets:** inside A's Workshop: render its cameras and light states; C adds its own props in cast_C.py (the robot, the glue gun, the soldering iron and its glow, the whiteboard circle write-on, the open spreads' page art with A's notebook API).

**Cast and props to build:** builder poses per camera (from A's API), the glue gun, the soldering iron + glow + smoke, pencils, the marker write-on, the robot and cardboard prototype if A's layout leaves them to C.

### Shot 16  (1.22 s, frames 1585-1657)  BENCH LEVEL AT THE NEAR END (WS_BENCH_LOW): the hero stiff at the end of the bench, the three builders leaning in to the work behind him

- **Idea:** The warm workshop: the hero sits stiffly at the end of the bench clutching his notebook while three builders lean in over their work; nobody looks at him.
- **Who / view:** From bench level at the near end: the hero near-right three-quarter front-left, upright and stiff, both ball hands clutching the notebook (mug ring, drop, blotter strip) to his chest; along the bench behind him, leaning IN: the tinkerer (goggles up, rust boiler shirt) soldering a small wheeled robot with a wisp of smoke, the planner (denim, marker behind the ear) half turned to the whiteboard, the maker (orange beanie, canvas apron) measuring a cardboard prototype; the warm hanging lamp above, sawdust in the shafts, pegboard behind.
- **Place:** workshop (WS_BENCH_LOW, afternoon). **Size / angle:** medium: the hero near-right chest-up 520 px wide; the three builders in depth along the bench 260-340 px; low (bench level).
- **Bands:** top: The hanging lamp and its shafts x 600, y 260; pegboard of tools. | middle: Hero face x 720, y 620 (330 px); builders' faces x 160-480, y 520-700. | bottom: The bench top, tools, the robot and the prototype y 1050-1250; band holds bench front.
- **Faces:** hero: unsure, stiff; builders: absorbed, busy.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the hanging lamp behind and above the builders (gold), shafts through the sawdust
- **Colour:** 13-15 the cafe GREY (14: one gold sunbeam for 40 f, then grey again); 16-19 the WORKSHOP WARM LAMP GOLD: rust, orange, denim, wood, sawdust in the shafts; the hero's mustard blends in here. (bake mood `fm_workshop_gold`)
- **Big poses (own drawings):** hero stiff clutch at the bench (low three-quarter front-left)
- **Drawings:** NEW workshop from WS_BENCH_LOW (A's layout render); NEW hero stiff clutch at the bench; NEW builders x3 leaning in (tinkerer soldering, planner at the board, maker measuring)
- **Actors at the cut:** hero = stiff_clutch_34L_bench; builders = lean_in_bench
- **Swap drawings on beats:** builders -> work_beat (f1607)
- **Clear of band:** Faces y 470-800; notebook y 760-980; band holds bench front.

### Shot 17  (1.27 s, frames 1658-1733)  HIGH OVER THE BENCH (WS_BENCH_HIGH): the planner's ball hands sketching a diagram in the hero's open notebook

- **Idea:** The planner has taken the notebook without asking, sketches a quick diagram inside it, and slides it back to the hero, whose brows go up.
- **Who / view:** From above the bench: the notebook open in the middle (left page: the fish-water blot and the pink spritz; right page: a fresh diagram of boxes and arrows growing under the planner's marker, no words), the planner's ball hand with the marker sunk in it; above-left the planner's face looking down, marker-behind-the-ear; above-right the hero's face looking down, brows up.
- **Place:** workshop (WS_BENCH_HIGH). **Size / angle:** close: the open notebook 520 px wide on the bench; the planner's face top-left 300 px; the hero's face top-right 300 px; high (over the bench).
- **Bands:** top: The two faces looking down, y 260-620. | middle: The open notebook x 540, y 860; the marker drawing lines. | bottom: Bench wood, tools, sawdust y 1100-1250; band holds bench.
- **Faces:** planner: absorbed, kind; hero: brows up, surprised.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind the two faces (gold), its pool on the page
- **Colour:** 13-15 the cafe GREY (14: one gold sunbeam for 40 f, then grey again); 16-19 the WORKSHOP WARM LAMP GOLD: rust, orange, denim, wood, sawdust in the shafts; the hero's mustard blends in here. (bake mood `fm_workshop_gold`)
- **Big poses (own drawings):** planner sketching, seen from above; hero looking down, brows up (from above)
- **Drawings:** NEW workshop bench from WS_BENCH_HIGH; NEW planner sketching from above; NEW hero looking down from above; NEW notebook open spread with diagram write-on
- **Actors at the cut:** planner = sketching_high; hero = watching_down; notebook = open_sketching
- **Swap drawings on beats:** hero -> brows_up (f1678)
- **Clear of band:** Faces y 260-620; notebook y 640-1080; band holds bench.

### Shot 18  (0.98 s, frames 1734-1792)  WS_BENCH_LOW AGAIN, LATER: the same frame as 16, but he is now hunched over the bench in goggles, gluing

- **Idea:** Hard cut to the same camera, later: he is now one of them, sleeves rolled, goggles pushed up, a pencil behind his ear, hunched over the bench gluing a cardboard part.
- **Who / view:** The frame of 16 later in the day (the light a little lower and warmer): the hero in a NEW drawing, hunched over the bench, sleeves rolled, safety goggles pushed up on his forehead over the curls, a pencil behind his ear, a glue gun in one ball hand on a cardboard part, tongue at the corner of his mouth; the notebook open beside him; the builders behind, busy as before.
- **Place:** workshop (WS_BENCH_LOW, later). **Size / angle:** medium: as 16, the hero 540 px wide hunched; low (as 16).
- **Bands:** top: The lamp lower and warmer, y 260. | middle: Hero face x 700, y 680 (320 px), hunched forward. | bottom: The bench, the cardboard part, the glue gun y 1000-1250; band holds bench front.
- **Faces:** hero: absorbed, tongue at the mouth corner; builders: busy.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind, lower and warmer (later in the day)
- **Colour:** 13-15 the cafe GREY (14: one gold sunbeam for 40 f, then grey again); 16-19 the WORKSHOP WARM LAMP GOLD: rust, orange, denim, wood, sawdust in the shafts; the hero's mustard blends in here. (bake mood `fm_workshop_gold`)
- **Big poses (own drawings):** hero hunched builder at the bench, goggles up (low three-quarter front-left)
- **Drawings:** NEW hero builder look: hunched gluing, goggles, pencil, rolled sleeves; NEW workshop WS_BENCH_LOW later-light state
- **Actors at the cut:** hero = builder_gluing_34L; builders = lean_in_bench
- **Clear of band:** Face y 520-840; glue gun y 1000-1180; band holds bench.

### Shot 19  (2.32 s, frames 1793-1931)  CLOSE AT HIS EYE LEVEL from the tinkerer's side: the double-take at his own glue gun and goggles, to the lens

- **Idea:** He stops, looks down at the glue gun in his own hand, up at the goggles on his own brow, then does a double-take to us; then shrugs and goes back to gluing, smiling.
- **Who / view:** Close at eye level from the tinkerer's side of the bench: the hero three-quarter right, goggles pushed up over his curls, pencil behind the ear, rolled sleeve, the glue gun in his ball hand raised a little into frame; the warm lamp rim on his curls; the tinkerer's shoulder soft at the near left edge.
- **Place:** workshop (the bench, the tinkerer's side). **Size / angle:** close: the hero head and shoulders 620 px wide; eye level.
- **Bands:** top: The warm lamp glow behind his head, y 260-400. | middle: Hero face x 540, y 640 (420 px); the glue gun x 760, y 940. | bottom: His rolled sleeve and the bench edge y 1050-1250; band holds bench.
- **Faces:** hero: eyes down, eyes up, ROUND EYES to the lens (the only round-eyed shock in the video), then a small smile.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind his head (gold rim on the curls and goggles)
- **Colour:** 13-15 the cafe GREY (14: one gold sunbeam for 40 f, then grey again); 16-19 the WORKSHOP WARM LAMP GOLD: rust, orange, denim, wood, sawdust in the shafts; the hero's mustard blends in here. (bake mood `fm_workshop_gold`)
- **Overlays:** source_tag 'Nanda & Sørensen, 2010'
- **Big poses (own drawings):** hero close three-quarter right (builder look); hero double-take to the lens, round eyes; hero shrug-smile back to gluing
- **Drawings:** NEW hero close three-quarter right builder; NEW hero eyes down/up; NEW hero double-take to the lens; NEW hero shrug smile; NEW workshop close background (tinkerer's side)
- **Actors at the cut:** hero = close_34R_builder
- **Swap drawings on beats:** hero -> eyes_down_up (f1808); hero -> doubletake_lens (f1840); hero -> shrug_smile_glue (f1860)
- **Clear of band:** Face y 420-860; glue gun y 860-1020; band holds bench; tag y 236.

### Shot 20  (1.55 s, frames 1932-2024)  EYE LEVEL, TWO IN DEPTH: he explains to the maker with the planner's exact hand gesture; the planner behind does the same

- **Idea:** He explains something to the maker using the planner's exact mid-explanation hand gesture, while behind him the planner makes the very same gesture.
- **Who / view:** Eye level: the hero near-left three-quarter front-right, one ball hand raised in the planner's open explaining gesture, mouth mid-word (talk shape), goggles up; behind-right and smaller the planner at the whiteboard in the IDENTICAL gesture, mirrored; the maker's orange beanie and cheek at the right edge listening.
- **Place:** workshop (the planner's side, the whiteboard behind). **Size / angle:** medium: the hero near-left chest-up 500 px wide; the planner behind-right 300 px; the maker's shoulder at the right edge; eye level.
- **Bands:** top: The whiteboard's boxes and arrows (lines only) behind, y 240-560. | middle: Hero face x 420, y 640 (330 px); planner face x 760, y 520 (190 px). | bottom: The bench and his hoodie to the bottom; band holds bench.
- **Faces:** hero: earnest, mid-word; planner: the same; maker: listening.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind the planner and the whiteboard's warm glow
- **Colour:** WORKSHOP AFTERNOON GOLD, a little deeper each shot; 22 the whiteboard's cream with a warm rim; 24 the lamp's amber. (bake mood `fm_workshop_gold`)
- **Overlays:** source_tag 'Mas & Moretti, 2009'
- **Big poses (own drawings):** hero explaining with the planner's gesture; planner explaining at the board
- **Drawings:** NEW hero explaining three-quarter front-right; NEW planner gesture at the board (mirror pair); NEW workshop planner side with whiteboard
- **Actors at the cut:** hero = explaining_34R; planner = at_board
- **Swap drawings on beats:** hero -> gesture_copy (f1981); planner -> gesture (f1981)
- **Clear of band:** Faces y 420-800; raised hands y 560-700; band holds bench; tag y 236.

### Shot 21  (1.07 s, frames 2025-2088)  HIGH OVER THE BENCH (WS_BENCH_HIGH): he rolls his second sleeve exactly the way the tinkerer rolls hers

- **Idea:** Beside the tinkerer at the bench, he rolls his second sleeve in exactly her way, two neat folds, at the same moment.
- **Who / view:** From above the bench: the hero near-right three-quarter front-left, looking down at his forearm while rolling the second sleeve in two neat folds; behind-left the tinkerer (goggles up, rust boiler shirt) doing the same roll on her sleeve; both ball hands mid-fold; the robot and solder on the bench between them.
- **Place:** workshop (WS_BENCH_HIGH, the tinkerer's place). **Size / angle:** close: the hero chest-up 540 px wide near-right; the tinkerer behind-left 320 px; high (over the bench).
- **Bands:** top: The tinkerer's face x 360, y 380 (200 px), the lamp glow. | middle: Hero face x 700, y 600 (300 px); the two sleeve rolls x 400 and x 720, y 860. | bottom: Bench with the robot y 1050-1250; band holds bench.
- **Faces:** both: absorbed, matter-of-fact.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind the tinkerer (gold)
- **Colour:** WORKSHOP AFTERNOON GOLD, a little deeper each shot; 22 the whiteboard's cream with a warm rim; 24 the lamp's amber. (bake mood `fm_workshop_gold`)
- **Overlays:** source_tag 'Mas & Moretti, 2009'
- **Big poses (own drawings):** hero rolling his sleeve (high); tinkerer rolling her sleeve (high)
- **Drawings:** NEW hero sleeve roll x2 (high); NEW tinkerer sleeve roll x2 (high); NEW bench from WS_BENCH_HIGH, tinkerer's place
- **Actors at the cut:** hero = sleeve_fold1; tinkerer = sleeve_fold1
- **Swap drawings on beats:** hero -> sleeve_fold2 (f2041); tinkerer -> sleeve_fold2 (f2041)
- **Clear of band:** Faces y 300-760; sleeves y 800-940; band holds bench.

### Shot 22  (2.18 s, frames 2089-2219)  LOW AT THE WHITEBOARD (WS_BOARD_LOW): he looks up at the board, then draws a big circle round his own box

- **Idea:** He looks up at the planner's whiteboard full of boxes and arrows, then reaches up and draws a big circle round a box of his own; his eyes widen softly.
- **Who / view:** From low beside the board: the hero three-quarter front-right with his face tipped up to the whiteboard, goggles up, marker in his raised ball hand; the board above full of boxes and arrows (lines only), and on the beat a big new circle drawn round one box in his marker colour; the planner's shoulder soft at the left edge.
- **Place:** workshop (WS_BOARD_LOW). **Size / angle:** medium: the hero chest-up 520 px wide, the whiteboard above him; low (looking up past him to the board).
- **Bands:** top: The whiteboard and its boxes y 210-640; the big circle at x 640, y 420. | middle: Hero face x 480, y 760 (320 px) tipped up. | bottom: His hoodie and shoulders y 1000-1920; band holds hoodie.
- **Faces:** hero: looking up, then eyes widen softly (not round), a small open mouth.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind the whiteboard top edge (warm rim on the board and on his tipped-up face)
- **Colour:** WORKSHOP AFTERNOON GOLD, a little deeper each shot; 22 the whiteboard's cream with a warm rim; 24 the lamp's amber. (bake mood `fm_workshop_gold`)
- **Overlays:** source_tag 'Mas & Moretti, 2009'
- **Big poses (own drawings):** hero reaching up to the board with a marker (low)
- **Drawings:** NEW workshop whiteboard from WS_BOARD_LOW; NEW hero reaching up with a marker (low); NEW circle write-on
- **Actors at the cut:** hero = look_up_board
- **Swap drawings on beats:** hero -> marker_up (f2107); hero -> eyes_widen (f2149)
- **Clear of band:** Board y 210-640; face y 600-920; band holds hoodie.

### Shot 23  (1.35 s, frames 2220-2300)  TOP-DOWN OVER THE BENCH (WS_TOP): four heads at work, nobody looking at him; the planner rubs his chin, and so does he

- **Idea:** From straight above: four people working at the bench, nobody looking at the hero; the planner rubs his chin, and a beat later, without looking, so does the hero.
- **Who / view:** Straight down on the bench: the planner (marker behind the ear) and the hero side of the bench at the bottom, the tinkerer and the maker across at the top; each face tipped down over its work (faces seen from above: brows, noses, mouths, foreshortened), ball hands busy; tools, the robot, the open notebook between them; the lamp's pool of light on the wood.
- **Place:** workshop (WS_TOP). **Size / angle:** medium: the bench top from above with four heads and shoulders, the hero's 300 px; top-down.
- **Bands:** top: The tinkerer and maker heads y 260-520. | middle: The bench, the lamp pool, the notebook y 600-960. | bottom: The planner's and the hero's heads y 1000-1240 (faces tipped up toward us slightly); band holds bench edge and floor.
- **Faces:** all absorbed; the hero copies the chin rub without noticing.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp above and behind the bench centre (a pool on the wood)
- **Colour:** WORKSHOP AFTERNOON GOLD, a little deeper each shot; 22 the whiteboard's cream with a warm rim; 24 the lamp's amber. (bake mood `fm_workshop_gold`)
- **Overlays:** source_tag 'Chartrand & Bargh, 1999'
- **Big poses (own drawings):** four figures from above at the bench; planner chin rub (top); hero chin rub copy (top)
- **Drawings:** NEW bench from WS_TOP; NEW hero, planner, tinkerer, maker from above working; NEW chin rub x2 (top)
- **Actors at the cut:** hero = top_working; planner = top_working; builders = top_working
- **Swap drawings on beats:** planner -> chin_rub (f2236); hero -> chin_rub_copy (f2261)
- **Clear of band:** Heads y 260-520 and y 1000-1240 (the hero's face at y 1050-1230); band holds the near bench edge.

### Shot 25  (1.33 s, frames 2441-2520)  PROFILE AT THE BENCH, the dusk window behind: he holds the closed notebook and looks at it, then lays it down

- **Idea:** Evening in the workshop: he sits at the bench in profile against the dusk window, holding the closed notebook in both ball hands, looking at it quietly, then lays it down on the bench.
- **Who / view:** Profile facing right at eye level: the hero at the bench, goggles up, pencil from behind his ear now in his ball hand, the closed notebook held in both ball hands at chest height, cover toward him; the window behind him dusk orange, the lamp warm above; the builders soft and small at the far end, still working.
- **Place:** workshop (the bench by the window, dusk). **Size / angle:** medium: the hero chest-up in profile 480 px wide; eye level.
- **Bands:** top: The dusk window and the lamp, y 210-560. | middle: Hero face x 520, y 640 (300 px); the notebook in his hands x 740, y 860. | bottom: The bench y 1000-1250; band holds bench.
- **Faces:** hero: thoughtful, quiet.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the dusk window behind him (orange), the lamp above
- **Colour:** QUIET: WORKSHOP EVENING, the window dusk orange behind, the lamp warmer, deeper shadows; 30 the street at blue dusk with the cafe window grey across the way and the workshop's gold spilling out; 31 the warmest frame of the video. (bake mood `fm_workshop_dusk`)
- **Big poses (own drawings):** hero profile at the bench holding the notebook; hero laying it down
- **Drawings:** NEW workshop window bench at dusk (profile set-up); NEW hero profile holding the notebook; NEW hero laying it down
- **Actors at the cut:** hero = profile_bench_dusk
- **Swap drawings on beats:** hero -> lay_down (f2479)
- **Clear of band:** Face y 490-800; notebook y 760-960; band holds bench.

### Shot 26  (1.07 s, frames 2521-2584)  TOP-DOWN ON THE COVER (WS_TOP): MY 5-YEAR PLAN under his ball hands, his face above looking down at it

- **Idea:** Straight down on the closed notebook: MY 5-YEAR PLAN with every stain on it, under his ball hands, and his face above it looking down.
- **Who / view:** Straight down: the kraft cover big in the middle, MY 5-YEAR PLAN in marker (cap 80 px), the fish-water stain, the pink spritz bloom, the brown mug ring, the blotter strip in the black elastic; his two ball hands resting on its corners; at the top of the frame his face from above looking down at it (curls, goggles, brows, the bridge of the nose, mouth), warm dusk light raking across the cover.
- **Place:** workshop (WS_TOP, dusk). **Size / angle:** insert: the cover 640 px wide; his face at the top 300 px; top-down.
- **Bands:** top: His face from above, x 540, y 380 (300 px). | middle: The cover x 540, y 860 (640 x 860 px), title at y 720. | bottom: The bench wood y 1180-1920; band holds wood.
- **Faces:** hero: quiet, looking down.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the dusk window behind the lens side raking across the cover
- **Colour:** QUIET: WORKSHOP EVENING, the window dusk orange behind, the lamp warmer, deeper shadows; 30 the street at blue dusk with the cafe window grey across the way and the workshop's gold spilling out; 31 the warmest frame of the video. (bake mood `fm_workshop_dusk`)
- **Drawings:** NEW notebook cover top-down, all marks; NEW hero face from above looking down (dusk)
- **Actors at the cut:** hero = top_face_down; notebook = cover_all_marks_top
- **Clear of band:** Face y 230-530; cover y 430-1290 (the title y 680-780; the cover's bottom edge at y 1290: nothing on it in the band)

### Shot 27  (1.80 s, frames 2585-2692)  EYE LEVEL, SLOW PULL ALONG THE BENCH: he looks up, and the people sitting next to him come into frame

- **Idea:** He looks up from the notebook and turns his head to the people sitting next to him on the bench: the planner and the tinkerer, working quietly in the dusk light.
- **Who / view:** Eye level along the bench: the hero near-left, looking up from the notebook and turning his head to his right; beside him in depth the planner (marker behind his ear) sketching and the tinkerer (goggles) soldering, both warm in the lamp, both absorbed; the dusk window behind.
- **Place:** workshop (the bench, dusk). **Size / angle:** medium: the hero near-left chest-up 480 px; the planner and tinkerer in depth to the right 300-340 px; eye level.
- **Bands:** top: The lamp and the dusk window, y 210-520. | middle: Hero face x 340, y 640 (300 px); planner x 680, y 600; tinkerer x 880, y 640. | bottom: The bench y 1000-1250; band holds bench.
- **Faces:** hero: quiet attention; builders: absorbed, kind.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the dusk window behind the builders, the lamp above
- **Colour:** QUIET: WORKSHOP EVENING, the window dusk orange behind, the lamp warmer, deeper shadows; 30 the street at blue dusk with the cafe window grey across the way and the workshop's gold spilling out; 31 the warmest frame of the video. (bake mood `fm_workshop_dusk`)
- **Big poses (own drawings):** hero turning to the people beside him
- **Drawings:** NEW bench along its length at dusk (eye level); NEW hero head turn to them; NEW planner + tinkerer working at dusk
- **Actors at the cut:** hero = look_up_34R; builders = dusk_working
- **Swap drawings on beats:** hero -> turn_to_them (f2600)
- **Clear of band:** Faces y 470-800; band holds bench.

### Shot 28  (1.67 s, frames 2693-2792)  HIGH OVER THE OPEN NOTEBOOK (WS_BENCH_HIGH): every room in its pages, and three hands adding to the newest page

- **Idea:** Over the open notebook: the pages show every room he has sat in (the fish blot, the perfume blot, the coffee ring, the sketches in other hands), and three ball hands, his among them, are adding to the newest page.
- **Who / view:** From above the bench, big from the first frame: the notebook open wide, the visible pages showing in order the fish-water blot, the pink perfume bloom with the blotter strip, the brown mug ring, the planner's diagram, more sketches in three different hands, and the newest page being filled by three ball hands with pencils (the planner's, the tinkerer's and the hero's); at the top edge the hero's and the planner's faces looking down into it.
- **Place:** workshop (WS_BENCH_HIGH, dusk). **Size / angle:** close: the open spread 900 px wide, filling the middle; faces at the top 240 px each; high (over the bench).
- **Bands:** top: The two faces looking down, y 240-520. | middle: The open spread x 540, y 860 (900 x 620 px). | bottom: The bench y 1180-1920; band holds wood.
- **Faces:** hero: quiet, moved; planner: absorbed.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind the two faces, the dusk window warm on the page edges
- **Colour:** QUIET: WORKSHOP EVENING, the window dusk orange behind, the lamp warmer, deeper shadows; 30 the street at blue dusk with the cafe window grey across the way and the workshop's gold spilling out; 31 the warmest frame of the video. (bake mood `fm_workshop_dusk`)
- **Drawings:** NEW notebook spread with every room's mark + sketches in three hands; NEW three ball hands writing; NEW hero + planner faces from above at dusk
- **Actors at the cut:** hero = high_face_down; planner = high_face_down; notebook = spread_all_rooms
- **Swap drawings on beats:** notebook -> spread_writing (f2732)
- **Clear of band:** Faces y 240-520; spread y 550-1170; band holds wood.

### Shot 29  (2.17 s, frames 2793-2922)  OVER THE TINKERER'S SHOULDER, CLOSE: she guides his ball hand on the soldering iron; the glow lights his face

- **Idea:** Over the tinkerer's shoulder: she guides his ball hand on the soldering iron, and the small glow of the solder lights his face as he gets it.
- **Who / view:** Over the tinkerer's right shoulder: her goggles strap, short hair, ear and cheek at the near left edge, her ball hand over his on the soldering iron; the hero three-quarter front-left beyond, head bowed to the work, the tip's small orange glow and a curl of smoke lighting his face from below; the lamp rim on his curls; dusk window soft behind.
- **Place:** workshop (the bench, the tinkerer's place, dusk). **Size / angle:** close: the hero's face and hands 560 px wide; the tinkerer's shoulder, cheek and goggles at the near left edge 380 px; eye level.
- **Bands:** top: The lamp and dusk window, y 210-480. | middle: Hero face x 640, y 640 (330 px); her cheek x 150, y 620. | bottom: Their hands on the iron x 560, y 1000; bench to y 1250; band holds bench.
- **Faces:** tinkerer: patient (profile edge); hero: concentrating, then a small smile as he gets it.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp and dusk window behind him; the solder glow from below as the key accent
- **Colour:** QUIET: WORKSHOP EVENING, the window dusk orange behind, the lamp warmer, deeper shadows; 30 the street at blue dusk with the cafe window grey across the way and the workshop's gold spilling out; 31 the warmest frame of the video. (bake mood `fm_workshop_dusk`)
- **Big poses (own drawings):** tinkerer guiding from over the shoulder; hero learning at the iron
- **Drawings:** NEW tinkerer OTS three-quarter rear-left guiding; NEW hero at the iron, lit from below, small smile; NEW solder glow + smoke
- **Actors at the cut:** tinkerer = ots_guide; hero = solder_learn
- **Swap drawings on beats:** hero -> gets_it_smile (f2845)
- **Clear of band:** Faces y 470-820; hands y 900-1100; band holds bench.

### Shot 31  (2.37 s, frames 3047-3188)  BENCH LEVEL AT THE NEAR END (WS_BENCH_LOW), answering frame 1: a newcomer clutches her notebook exactly as he once did; he slides her a pencil

- **Idea:** At the end of the bench a young woman sits stiffly, clutching her own notebook to her chest exactly as he did in the fish market; he, now one of the builders, slides a pencil across to her and smiles, and on 'turn' one of her hands leaves the notebook toward it.
- **Who / view:** From bench level at the near end, big from the cut: the newcomer near-left (round glasses, short dark bob, teal cardigan) sitting stiff, elbows locked, both ball hands pressing a plain kraft notebook to her chest, chin tucked (the hero's frame-1 statue pose, mirrored); behind-right the hero in his builder look (goggles up, sleeves rolled, pencil behind the ear) leaning on the bench, sliding a pencil across the wood toward her with a ball hand, smiling; the lamp warm above, the dusk window behind, the builders soft in the background.
- **Place:** workshop (WS_BENCH_LOW, dusk, warmest frame). **Size / angle:** medium: the newcomer near-left chest-up 500 px wide; the hero behind-right leaning on the bench 440 px; low (bench level, as 16 and as frame 1).
- **Bands:** top: The lamp and the dusk window, y 210-500. | middle: Newcomer face x 340, y 640 (320 px); hero face x 760, y 560 (260 px). | bottom: The bench and the pencil sliding x 600, y 1150; her notebook y 820-1040; band holds bench front.
- **Faces:** newcomer: stiff, unsure, then a small brave look; hero: warm, open smile.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind the hero and the dusk window behind both (the warmest frame)
- **Colour:** QUIET: WORKSHOP EVENING, the window dusk orange behind, the lamp warmer, deeper shadows; 30 the street at blue dusk with the cafe window grey across the way and the workshop's gold spilling out; 31 the warmest frame of the video. (bake mood `fm_workshop_dusk`)
- **Big poses (own drawings):** newcomer statue clutch (low three-quarter front-right); newcomer reaching for the pencil; hero leaning on the bench offering a pencil
- **Drawings:** NEW newcomer statue clutch + reach (A's design); NEW hero leaning offering a pencil (builder look); NEW WS_BENCH_LOW dusk light state
- **Actors at the cut:** newcomer = statue_clutch_34R_low; hero = offer_pencil_lean
- **Swap drawings on beats:** newcomer -> reach_pencil (f3113)
- **Clear of band:** Faces y 400-800; notebook y 820-1040; pencil y 1130-1180; band holds bench front.

## Questions and checks

1. A: deliver the cast sheet (hero plain + builder, notebook states, both trios, assistants, fishmonger, newcomer) and the Workshop's five cameras FIRST; B and C start their own sets meanwhile and draw placeholders for A's people until CAST_READY = True.
2. Everyone: the cover title must read at 270 px wherever the shot says it reads (1, 24, 26); elsewhere it can be soft.
3. B 15: the pan is one 2.4x wide drawing slid by the camera (pan_x); render the panorama once and keep it.
4. B 14 / A 2 / B 7 / C 25-31: light changes are fitted in linear light; dusk and night keep 45 %+ of the day's mean brightness (no flash).
5. C 28 and 31, A 24: key pictures staged big from the cut (crow lesson).
6. Grade: SHOT_FISH is None for 1-31; bake one fixed grade per shot (grade_params -> grade_clamp -> finish) and keep_mix the black uniforms, the dog, the hoodie and the notebook.
