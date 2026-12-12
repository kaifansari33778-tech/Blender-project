# one_year_king: drawings for the Artists (A / B / C)

From the Director, 2026-12-11. Shot list: `video/one_year_king/shotlist.md` (`shotlist_full.json`). LOOK: the house look approved on two_frogs v3 (`video/two_frogs/LOOK_FIX.md`, `video/one_year_king/LEAD_BRIEF.md`; A's lookdev in `video/one_year_king/lookdev/`): thick even warm-dark ink (#2a1d1f) on EVERY shape, figures hard cel with one hard shadow shape, a small sharp gloss and inner ink at overlaps, SHARP (no blur, haze or glow over a figure); sets painterly 3D with smooth form shading from one source in believable perspective; golden-hour or sunrise skies with outlined clouds. People: white ball heads, flat acting faces, ROUND BALL HANDS, big and chest-up in closes. Motion: `motion_notes.md` and the Memer's acting notes (`meme_plan.md` 4.1).

**House rules for every shot.** Characters REDRAWN for each shot's camera ('Who / view'), never one rig tilted or warped. **SIZE BY SPACE**: wides at true scale against the set (field `space`), closes with the face as big as the field `face_px` says (300-380 px across). **Every shot has a face; never the back of a head.** **No figure cut by the frame edge** unless the row names a near shape cut on purpose (big things are cut: the glass in 5, the portraits in 3, the food pile in 28, his legs at mid-thigh in 40). **Big changes are new drawings.** **Caption band y 1290-1440** clear of faces, hands, crowns and the glass; safe box x 60-960, y 210-1600. **The boatman is never Death**: round kind face, hood pushed back, plain oar never raised like a scythe. **The Year Glass and its locked camera belong to A**: one plate, never moved. No grain. Hard cuts only. **Bake the grade once per shot** (grade.SHOT_ONEYEAR is None for every story shot).

Split by world so each artist owns whole places and models: A = shots 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 16, 20, 21, 22, 26, 29, 34, 38, 39, 56 (2261 frames; 55 NEW items); B = shots 17, 18, 19, 23, 24, 25, 27, 28, 30, 31, 32, 33, 35, 36, 37, 40, 41, 42, 43 (1969 frames; 45 NEW items); C = shots 11, 12, 13, 14, 15, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 57, 58, 59, end (2258 frames; 42 NEW items).

## Shared models (one owner; the others import read-only and ask the owner for changes)

| Model | Owner | File | Used by |
|---|---|---|---|
| The party kings K1-K4, the young king, the boatman, guards, servants, workers, crowd (cast_king.py) | A | `build/cast_king.py` | A, B, C |
| The timekeeper, the painter, the adviser and courtiers (NEW, to add to cast_king.py) | A | `build/cast_king.py` | A 5, 7, 10, 16, 20, 22, 26, 29, 34, 38, 39, 56; B 25, 27, 32, 33 |
| The Year Glass (bronze frame, sand levels, flipped state, falling thread) | A | `build/cast_king.py` or `sets_king.py` | A only (B 27 foreground close) |
| The locked throne-room plate (gallery camera; gold, night, dawn, time-lapse, empty-shaft) and the hall from other sides | A | `build/sets_king.py` (hall) | A; B 17-19, 24, 25, 27, 28 |
| The gallery set | A | `build/sets_king.py` | A 3-4; C 50 |
| The harbour plate (quay, boat, lighthouse, sea) | A | `build/sets_king.py` (harbour, boat) | B 23, 30, 31, 35-37, 40-43; C 11, 14, 15 |
| The island, wild and built (sets_king.Island) | A builds the function, C owns every island shot | `build/sets_king.py` | C 12-14, 46-52, 58-59; A 34 (window insert) |
| The modern young man | C | `build/cast_C.py` | C 53-59; A 56 imports it read-only |

## Batch A: Artist A - the palace: the hook (1-10), the party kings in the hall (16, 20-22), every LOCKED-camera return (7, 10, 16, 20, 22, 26, 29, 34, 38, 56) and the timekeeper's cut-in (39); OWNS build/cast_king.py and build/sets_king.py (the cast, the hall, the gallery, the bakery, the harbour plate, the Island function, the Year Glass)

**Sets:** the bakery (1-2); the gallery (3-4; C reuses for 50); the THRONE ROOM as one 3D set (sets_king.hall) with the LOCKED camera plate rendered once in five light states (7, 10, 16, 20, 22, 26, 29, 34, 38, 56) and the other views A uses (5, 6, 8, 9, 21, 39).

**Cast and props to build:** OWNER of build/cast_king.py and build/sets_king.py: add the timekeeper (long white beard, half-lidded deadpan, grey tabard; flip tilted/upright, flip-back without looking, steady, window glance, eyes up, small smile, kind), the painter, the adviser and two courtiers, K1 as a baker (cap, apron, flour smudge), the Year Glass (sand 0-1, flipped, one grain, falling thread 6-8 px), the crown as a separate prop (descending, on head, on a cushion); THEN the locked plate. Seated, horizontal (K4 cling) and wide figures for the locked frame.

**Model work counted in this batch's load:** NEW cast_king.py models already begun (kings K1-K4, young king, boatman, guards, servants, workers, crowd); NEW timekeeper model; NEW court painter model; NEW adviser + courtier models; NEW the Year Glass model with sand levels and the flip drawings; NEW the locked throne-room plate (5 light states); NEW gallery set; NEW bakery set

**Frame ranges:** 0-1109, 1638-1786, 2002-2338, 2672-2768, 3034-3139, 3570-3691, 3986-4196, 5872-6000

### Shot 1  (1.23 s, frames 0-73)  LOW OVER THE DOUGH: a baker mid-knead, close, and a gold glint entering at the top edge

- **Idea:** A round floury baker kneads dough at dawn, and something gold is coming down at him from the top edge that the narrator has not mentioned.
- **Who / view:** From table height: K1 the baker, three-quarter front-left, chest-up behind the table, a baker's cap, white hair tufts, cheeks flushed, a flour smudge on his left cheek, both round ball hands sunk in a big pale dough ball in the foreground; flour dust hangs in the window light; the brick oven glows behind his right shoulder; at the top edge a gold point and its light shaft slide down toward his head.
- **Place:** bakery (low, over the kneading table). **Size / angle:** close: K1 chest-up, head 330 px; low (lens at the table top, looking up a little).
- **Size by space:** CLOSE: K1's face 330 px across, his ball hands in the dough 120 px each
- **Bands:** top: The gold glint and its warm shaft entering at the top edge (x 520, y 0-260); the small bakery window top left. | middle: K1's face x 520, y 640 (330 px); the oven glow behind right. | bottom: The dough ball and his ball hands (y 980-1250); the table edge; band = table wood only.
- **Faces:** K1: content, humming, lids half down (not yet aware).
- **Light:** one source: the low dawn sun through the small bakery window, upper left; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** BAKERY GOLD: warm amber dawn through the small window, flour-white haze-free air, brick orange (1-2); then the GALLERY: cool cream marble, crimson portraits, a cold blue-grey light down the corridor (3-4). (bake mood `ok_bakery_gold`)
- **Big poses (own drawings):** K1 as a baker kneading, 3/4 front-left, chest-up
- **Drawings:** NEW K1 the baker (cap, apron, flour smudge) kneading, 3/4 front-left, from low (on A's 'king_fat' head); NEW bakery interior at dawn from table height (oven, window, flour in light); NEW dough ball
- **Actors at the cut:** k1 = baker_knead_34L; crown = offscreen_top
- **Swap drawings on beats:** crown -> descending_top (f22)
- **Leave out:** Any king, any text, any castle.
- **Clear of band:** Face y 480-800; hands y 980-1250 stop above the band; band table wood.

### Shot 2  (1.85 s, frames 74-184)  LOW FROM THE TABLE EDGE, the other side: the crown lands on his head, a puff of flour

- **Idea:** 'Anyone' means anyone: the heavy crown lands on the baker's head mid-knead, a puff of flour bursts, and he freezes, eyes rolling up to it.
- **Who / view:** The reverse of 1: K1 three-quarter front-right, chest-up, ball hands still in the dough; the big five-point crown with red jewels drops onto his cap and squashes it; a round cloud of flour puffs out around his head; his eyes roll up to look at the crown, mouth a small 'o'; the window light falls on the gold.
- **Place:** bakery (low, from the other end of the table). **Size / angle:** medium-close: K1 chest-up, head 300 px; low.
- **Size by space:** MEDIUM-CLOSE: K1's face 300 px; the crown 280 px wide
- **Bands:** top: The window's gold shaft and the crown (y 220-520). | middle: K1's face x 560, y 700 (300 px); the flour puff around it. | bottom: The dough and ball hands (y 1000-1260); band = table front.
- **Faces:** K1: frozen, eyes up, mouth 'o' (beat); then the first grin starting.
- **Light:** one source: the low dawn sun through the small bakery window, upper left; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** BAKERY GOLD: warm amber dawn through the small window, flour-white haze-free air, brick orange (1-2); then the GALLERY: cool cream marble, crimson portraits, a cold blue-grey light down the corridor (3-4). (bake mood `ok_bakery_gold`)
- **Big poses (own drawings):** K1 baker frozen, eyes up, crown on cap, 3/4 front-right
- **Drawings:** NEW K1 baker 3/4 front-right kneading and frozen-eyes-up; NEW flour puff (3 drawings); NEW bakery reverse view (oven side)
- **Actors at the cut:** k1 = baker_knead_34R; crown = falling
- **Swap drawings on beats:** k1 -> baker_frozen_eyesup (f132); crown -> on_head (f132)
- **Leave out:** Text, sparkles, trumpets.
- **Clear of band:** Face y 560-860; hands y 1000-1260; band table only.

### Shot 3  (2.15 s, frames 185-313)  TRACKING ALONG THE PORTRAIT GALLERY: huge gilded portraits of kings, every one painted mid-sob

- **Idea:** The palace keeps a farewell portrait of every king, and every single one was painted sobbing.
- **Who / view:** Three-quarter along a marble wall: huge gilded frames slide past right to left; in each a painted king in the crimson robe and crown (K2 the skinny one, K3 the big beard, K4 the smug one) painted mid-sob, mouths wide open, painted blue tear streams; the gold frames carved, a small brass plate under each (blank); a velvet rope on brass posts runs along the bottom.
- **Place:** gallery (tracking along the right wall). **Size / angle:** medium: one huge portrait fills the frame, the next sliding in; eye level with the portraits (3/4 to the wall).
- **Size by space:** MEDIUM: each painted face 320 px; the frames cut by the frame edge on purpose (big things are cut)
- **Bands:** top: The frame tops and the gallery ceiling coffers (y 0-300). | middle: The current portrait's painted face x 540, y 720 (320 px). | bottom: The frame bottoms, brass plates, the velvet rope (y 1050-1280); band = marble floor.
- **Faces:** painted kings: sobbing (painted, so they never move).
- **Light:** one source: cool daylight from the gallery windows, left; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** BAKERY GOLD: warm amber dawn through the small window, flour-white haze-free air, brick orange (1-2); then the GALLERY: cool cream marble, crimson portraits, a cold blue-grey light down the corridor (3-4). (bake mood `ok_gallery_marble`)
- **Drawings:** NEW gallery corridor (marble, coffers, velvet rope) as one wide strip for the track; NEW three crying portraits (K2, K3, K4 painted as paintings: flatter, brush texture inside the frame); NEW gilded frame
- **Actors at the cut:** portraits = k2_k3_k4_sobbing
- **Leave out:** Names on the plates, dates, numbers.
- **Clear of band:** Painted faces y 560-900; band marble floor.

### Shot 4  (1.63 s, frames 314-411)  THE END OF THE ROW, head-on to the last frame: an empty gilded frame and the deadpan painter beside it

- **Idea:** The next frame on the wall is still empty, and the court painter already has his brush loaded with tear blue.
- **Who / view:** The track stops: an empty gilded frame (bare canvas) on the left half of the wall; the court painter stands right of it, three-quarter front-left, chest-up, black beret, ochre smock, a palette on his left ball hand with one big blob of pale blue, a brush in his right ball hand; deadpan half-lidded eyes; the gallery recedes behind him to a cool window.
- **Place:** gallery (the end of the row). **Size / angle:** medium two: the empty frame left, the painter right; slightly low.
- **Size by space:** MEDIUM: the painter chest-up, head 280 px; the empty frame 700 px tall
- **Bands:** top: The tall empty frame (x 80-560, y 200-900); the far window behind right. | middle: The painter's face x 760, y 640 (280 px). | bottom: His palette with the blue blob (y 980-1180); band marble.
- **Faces:** painter: deadpan, lids half down.
- **Light:** one source: cool daylight from the gallery windows, left; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** BAKERY GOLD: warm amber dawn through the small window, flour-white haze-free air, brick orange (1-2); then the GALLERY: cool cream marble, crimson portraits, a cold blue-grey light down the corridor (3-4). (bake mood `ok_gallery_marble`)
- **Big poses (own drawings):** painter 3/4 front-left with palette
- **Drawings:** NEW court painter (beret, ochre smock, palette, brush; ball hands); NEW empty gilded frame on the wall
- **Actors at the cut:** painter = deadpan_palette; frame = empty
- **Swap drawings on beats:** painter -> brush_up_glance (f337)
- **Leave out:** Any painted face on the canvas.
- **Clear of band:** Painter's face y 520-780; palette y 980-1180; band floor.

### Shot 5  (1.48 s, frames 412-500)  LOW CLOSE BESIDE THE YEAR GLASS: the timekeeper's deadpan face next to the giant hourglass

- **Idea:** The rule has a keeper: an ancient deadpan servant with one hand on a man-high hourglass full of gold sand.
- **Who / view:** From the step below: the upper bulb of the Year Glass fills the left half, pale gold sand full to the top, a bronze turned post; the timekeeper chest-up at the right, three-quarter front-right, a very long white beard over a grey tabard, half-lidded eyes, one ball hand resting on the bronze frame; the hall's gold windows behind.
- **Place:** hall (at the throne step, close on the glass). **Size / angle:** close: timekeeper chest-up, the glass's bronze post and upper bulb; low.
- **Size by space:** CLOSE: the timekeeper's head 320 px; the glass cut by the frame (big things are cut)
- **Bands:** top: The upper bulb, full (x 60-500, y 200-760); window light behind. | middle: Timekeeper's face x 760, y 620 (320 px); the beard to y 1000. | bottom: The bronze frame and his tabard (y 1000-1280); band = the step.
- **Faces:** timekeeper: deadpan, lids .5.
- **Light:** one source: the golden-hour sun through the hall's arched windows, from the left; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** THE HALL AT GOLDEN HOUR: hot gold sun through the arched windows, crimson carpet, gold everywhere; the most saturated warm world of the film. (bake mood `ok_hall_gold`)
- **Drawings:** NEW timekeeper model (A's cast file): 3/4 front-right, hand on the glass; NEW the Year Glass model (bronze frame, four turned posts, two bulbs, sand levels 0-1, falling thread 6-8 px)
- **Actors at the cut:** timekeeper = hand_on_glass_34R; glass = full_upper_close
- **Leave out:** Numbers, a clock face, text.
- **Clear of band:** Face y 480-780; band step stone.

### Shot 6  (2.55 s, frames 501-653)  LOW FROM THE FOOT OF THE DAIS: a guard's ball hands lift the crown off a sobbing old king and plant it on the beaming baker

- **Idea:** The crown changes heads like a hat at a party: off the sobbing old king, onto the whooping new one.
- **Who / view:** From the bottom step: K3 the big beard near left, three-quarter front-right, crimson robe, crying into his beard; behind and higher on the right, K1 (now in the crimson robe, flour still on his cheek), three-quarter front-left, beaming; a guard's sleeved arm and ball hand reaches in from the top edge (the guard's head in the top right, apologetic brows) and lifts the crown off K3; on the beat it is on K1's head.
- **Place:** hall (the dais steps, from below). **Size / angle:** medium two in depth: K3 near left, K1 behind right, higher; low.
- **Size by space:** MEDIUM two in depth: K3 near left head 300 px, K1 behind right head 230 px
- **Bands:** top: The guard's face and arm (x 700-1000, y 200-420); the crown in the air. | middle: K1 x 720, y 640 (230 px); K3 x 330, y 820 (300 px). | bottom: K3's beard and robe, the dais steps (y 1050-1280); band = steps.
- **Faces:** K3: sobbing; K1: whooping (beat 2).
- **Light:** one source: the golden-hour sun through the hall's arched windows, from the left; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** THE HALL AT GOLDEN HOUR: hot gold sun through the arched windows, crimson carpet, gold everywhere; the most saturated warm world of the film. (bake mood `ok_hall_gold`)
- **Big poses (own drawings):** K3 sobbing into beard 3/4 front-right; K1 in robe whooping 3/4 front-left
- **Drawings:** NEW K3 sobbing 3/4 front-right (low); NEW K1 robe + whoop 3/4 front-left; NEW guard arm + head from the top edge; NEW dais steps from below
- **Actors at the cut:** k3 = sob_beard_34R; k1 = robe_waiting_34L; guard = arm_from_top; crown = on_k3
- **Swap drawings on beats:** crown -> lifted (f553); crown -> on_k1 (f603); k1 -> whoop (f603)
- **Leave out:** Crowd, trumpets.
- **Clear of band:** Faces y 520-980; K3's beard to y 1200; band steps.

### Shot 7  (2.75 s, frames 654-818)  LOCKED THRONE-ROOM CAMERA (R0): the timekeeper flips the glass; the new king is already holding his cup out for wine

- **Idea:** The clock starts and he does not even look: the year's sand begins to fall while K1 holds his goblet out sideways for a refill.
- **Who / view:** THE LOCKED THRONE-ROOM CAMERA (fixed for every Year Glass return; never moves, never re-framed): high three-quarter view from the musicians' gallery on the LEFT wall, about 25 degrees down, 50 mm equivalent, the dais and throne at x 430 (seat y 900, a seated king's head at y about 760, head 90 px across, the whole seated figure about 300 px tall = 16 % of the frame: TRUE SCALE in a 15 m hall); the YEAR GLASS on its low step right of the throne at x 690, y 640-1130 (490 px tall, a little taller than a man; sand level readable at phone size); the TIMEKEEPER standing beside it at x 840, head y 700; the tall arched window behind the glass, upper right (x 720-1010, y 250-620), shows the sea and the far island; columns and the chandelier fill the top band (y 0-250); the end of the feast table runs in from the lower left (y 1000-1290); the caption band is carpet and floor tiles only. Today: gold afternoon; K1 on the throne three-quarter front-right, goblet arm out sideways toward a servant pouring from a jug at his left; the timekeeper takes the glass in two drawings (tilted, upright) and the sand begins to fall.
- **Place:** hall (LOCKED camera). **Size / angle:** wide: the hall at true scale; high three-quarter from the left gallery.
- **Size by space:** WIDE TRUE SCALE: the whole hall; K1 seated 300 px tall (head 90 px); the glass 490 px
- **Bands:** top: Columns, chandelier, the window with the sea and the island (y 0-620). | middle: Throne + K1 x 430, y 760-1060; glass x 690, y 640-1130; timekeeper x 840. | bottom: The feast table's end lower left, carpet (y 1000-1290); band carpet.
- **Faces:** K1: blissful, looking at the wine; timekeeper: deadpan.
- **Light:** one source: the golden-hour sun through the hall's arched windows, from the left; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** THE HALL AT GOLDEN HOUR: hot gold sun through the arched windows, crimson carpet, gold everywhere; the most saturated warm world of the film. (bake mood `ok_hall_gold`)
- **Big poses (own drawings):** K1 seated on the throne (wide, full figure); timekeeper flip: tilted, upright
- **Drawings:** NEW THE LOCKED THRONE-ROOM PLATE (sets_king.hall, the gallery camera, times: gold, night, dawn, time-lapse, empty shaft); NEW K1 seated wide, goblet out; NEW timekeeper wide: flip tilted / upright, stand, steady, window glance, look-up; NEW servant pouring (wide)
- **Actors at the cut:** k1 = throne_34R; timekeeper = flip_tilt; glass = tilted; servant = pour_jug
- **Swap drawings on beats:** timekeeper -> flip_upright (f678); glass -> full_running (f678); k1 -> throne_goblet_out (f740)
- **Leave out:** Numbers, text, a moving camera.
- **Clear of band:** Figures y 620-1130; band carpet.

### Shot 8  (1.22 s, frames 819-891)  LOW CLOSE ON THE THRONE: gold chains pile on him, then a drumstick the size of his arm

- **Idea:** 'Anything he wanted' all at once: three gold chains bow his head, then a roast leg as big as his arm lands in his ball hand.
- **Who / view:** From below the throne arm: K1 chest-up, three-quarter front-left, the crown a little too big, three heavy gold chains over the ermine (a servant's sleeved arm and ball hand lowering the third from the top edge), his head bowing under the weight, grinning; on the beat a roast drumstick the length of his forearm is put into his free ball hand.
- **Place:** hall (at the throne, from the table side). **Size / angle:** close: K1 chest-up; low.
- **Size by space:** CLOSE: K1's head 330 px
- **Bands:** top: The servant's arm with the chain (y 200-420); the throne's gold back. | middle: K1's face x 520, y 660 (330 px). | bottom: The chains, his belly, the drumstick (y 950-1260); band = robe.
- **Faces:** K1: delighted, blush.
- **Light:** one source: the golden-hour sun through the hall's arched windows, from the left; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** THE HALL AT GOLDEN HOUR: hot gold sun through the arched windows, crimson carpet, gold everywhere; the most saturated warm world of the film. (bake mood `ok_hall_gold`)
- **Big poses (own drawings):** K1 chest-up with three chains, head bowed, 3/4 front-left
- **Drawings:** NEW K1 close: chains bowed / chains + drumstick; NEW three gold chains; NEW the throne close from the table side
- **Actors at the cut:** k1 = chains_bowed_34L; servant = arm_from_top
- **Swap drawings on beats:** k1 -> chains_drumstick (f845)
- **Leave out:** Money signs, text.
- **Clear of band:** Face y 500-820; band robe.

### Shot 9  (2.22 s, frames 892-1024)  HIGH THREE-QUARTER OVER THE THRONE: a servant offers a palace model, then six servants crowd in around him

- **Idea:** He points past the palace model ('that one too'), and then six servants crowd in to fan him, feed him a grape and hold his goblet for him.
- **Who / view:** From above and to the right: K1 on the throne, chest and lap visible, three chains, drumstick, looking up at us; a servant at the left holds up a small model palace on a cushion and K1's ball hand points past it; on the beat six servants crowd in from all edges: one fanning with a big feather fan, one holding a grape at his lips, one holding the goblet to his mouth, others bowing; he beams.
- **Place:** hall (above the throne, the other side). **Size / angle:** medium: K1 seated centre, servants around; high.
- **Size by space:** MEDIUM: K1 head 240 px; six servants' heads 150-200 px around him
- **Bands:** top: Servants' heads at the top edge (y 200-420). | middle: K1's face x 540, y 720 (240 px); the palace model left x 260. | bottom: His lap, the throne seat, servants' trays (y 1000-1270); band = carpet seen from above.
- **Faces:** K1: beaming; servants: polite smiles.
- **Light:** one source: the golden-hour sun through the hall's arched windows, from the left; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** THE HALL AT GOLDEN HOUR: hot gold sun through the arched windows, crimson carpet, gold everywhere; the most saturated warm world of the film. (bake mood `ok_hall_gold`)
- **Big poses (own drawings):** K1 seated seen from high, pointing; six servants crowding (high view)
- **Drawings:** NEW K1 seated from high, pointing past; NEW palace model on a cushion; NEW servants x6 from high (fan, grape, goblet, bow) on A's 'servant'; NEW feather fan
- **Actors at the cut:** k1 = throne_point_up; servants = one_with_palace
- **Swap drawings on beats:** servants -> crowd_in (f941)
- **Leave out:** Text, coins.
- **Clear of band:** Face y 600-840; band carpet.

### Shot 10  (1.42 s, frames 1025-1109)  LOCKED THRONE-ROOM CAMERA (R1): the last grain falls; K1's goblet stops at his lips

- **Idea:** The year is over in one grain: the top bulb is empty, the last grain drops, and K1's goblet stops at his lips.
- **Who / view:** THE LOCKED THRONE-ROOM CAMERA (fixed for every Year Glass return; never moves, never re-framed): high three-quarter view from the musicians' gallery on the LEFT wall, about 25 degrees down, 50 mm equivalent, the dais and throne at x 430 (seat y 900, a seated king's head at y about 760, head 90 px across, the whole seated figure about 300 px tall = 16 % of the frame: TRUE SCALE in a 15 m hall); the YEAR GLASS on its low step right of the throne at x 690, y 640-1130 (490 px tall, a little taller than a man; sand level readable at phone size); the TIMEKEEPER standing beside it at x 840, head y 700; the tall arched window behind the glass, upper right (x 720-1010, y 250-620), shows the sea and the far island; columns and the chandelier fill the top band (y 0-250); the end of the feast table runs in from the lower left (y 1000-1290); the caption band is carpet and floor tiles only. Today: copper dusk, the feast table a mess; K1 on the throne, chains and stains, goblet at his lips; the top bulb empty but one grain; on the beat the grain drops, his eyes slide to the glass and the goblet stops.
- **Place:** hall (LOCKED camera). **Size / angle:** wide: the hall at true scale; high three-quarter from the left gallery.
- **Size by space:** WIDE TRUE SCALE: K1 300 px tall, alone on the throne; the glass 490 px
- **Bands:** top: The window: the sea at dusk, the island dark (y 250-620). | middle: K1 x 430; the glass x 690 (top bulb empty). | bottom: The messy table end, carpet (y 1000-1290).
- **Faces:** K1: mid-sip, then frozen, eyes on the glass; timekeeper: deadpan.
- **Light:** one source: candles and the chandelier, warm from above-left; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** DUSK INTO NIGHT: 10 the hall's gold going copper; 11 the sea at dusk, violet-orange; 12-13 the jungle in GLOOM teal-violet and deep green; 14-15 the coldest, darkest frames of the film (blue-violet night sea), kept readable (mean brightness >= 30). (bake mood `ok_hall_night`)
- **Big poses (own drawings):** K1 seated wide, goblet at lips, frozen
- **Drawings:** REUSE the locked plate (dusk grade); NEW K1 wide: sip / frozen; NEW glass state: one grain, empty
- **Actors at the cut:** k1 = throne_sip; timekeeper = stand; glass = one_grain
- **Swap drawings on beats:** glass -> empty (f1074); k1 -> throne_frozen_sip (f1074)
- **Leave out:** Text.
- **Clear of band:** Figures y 620-1130; band carpet.

### Shot 16  (2.48 s, frames 1638-1786)  LOCKED THRONE-ROOM CAMERA (R2): the same frame, three different kings in the identical party pose

- **Idea:** Different men, the same year: K2, K3, K4 each throw the goblet arm up in the identical party pose, in the identical frame.
- **Who / view:** THE LOCKED THRONE-ROOM CAMERA (fixed for every Year Glass return; never moves, never re-framed): high three-quarter view from the musicians' gallery on the LEFT wall, about 25 degrees down, 50 mm equivalent, the dais and throne at x 430 (seat y 900, a seated king's head at y about 760, head 90 px across, the whole seated figure about 300 px tall = 16 % of the frame: TRUE SCALE in a 15 m hall); the YEAR GLASS on its low step right of the throne at x 690, y 640-1130 (490 px tall, a little taller than a man; sand level readable at phone size); the TIMEKEEPER standing beside it at x 840, head y 700; the tall arched window behind the glass, upper right (x 720-1010, y 250-620), shows the sea and the far island; columns and the chandelier fill the top band (y 0-250); the end of the feast table runs in from the lower left (y 1000-1290); the caption band is carpet and floor tiles only. Tonight: candle gold and magenta party light; on the throne K2 the skinny one in the party pose (goblet arm up, mouth open); one-frame swaps to K3, then K4, in the SAME pose; the glass at a different sand level for each; the timekeeper identical.
- **Place:** hall (LOCKED camera). **Size / angle:** wide: the hall at true scale; high three-quarter from the left gallery.
- **Size by space:** WIDE TRUE SCALE: each king 300 px tall (1-frame swaps are allowed at this size)
- **Bands:** top: Chandelier, window (y 0-620). | middle: Throne x 430 with the king; glass x 690. | bottom: Party mess, carpet (y 1000-1290).
- **Faces:** each king: party grin, same drawing; timekeeper: deadpan.
- **Light:** one source: candles and the chandelier, warm from above-left; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** THE HALL AT NIGHT: candle gold and hot magenta-crimson party light (16-20); 21-22 cooler, the gold drained; 23 the quay at dusk in lilac. (bake mood `ok_hall_night`)
- **Big poses (own drawings):** K2, K3, K4 seated wide in ONE party pose
- **Drawings:** REUSE locked plate (night grade); NEW K2, K3, K4 seated wide in the same party pose; NEW glass levels .8/.6/.3
- **Actors at the cut:** king = k2_party_up; timekeeper = stand; glass = level_80
- **Swap drawings on beats:** king -> k3_party_up (f1687); glass -> level_60 (f1687); king -> k4_party_up (f1724); glass -> level_30 (f1724)
- **Leave out:** Labels, numbers.
- **Clear of band:** Figures y 620-1130; band carpet.

### Shot 20  (2.37 s, frames 2002-2143)  LOCKED THRONE-ROOM CAMERA (R3): K4 flips the glass upside down; the timekeeper flips it straight back without looking

- **Idea:** He tries to reset time with a sly grin, and the old man undoes it without even looking up.
- **Who / view:** THE LOCKED THRONE-ROOM CAMERA (fixed for every Year Glass return; never moves, never re-framed): high three-quarter view from the musicians' gallery on the LEFT wall, about 25 degrees down, 50 mm equivalent, the dais and throne at x 430 (seat y 900, a seated king's head at y about 760, head 90 px across, the whole seated figure about 300 px tall = 16 % of the frame: TRUE SCALE in a 15 m hall); the YEAR GLASS on its low step right of the throne at x 690, y 640-1130 (490 px tall, a little taller than a man; sand level readable at phone size); the TIMEKEEPER standing beside it at x 840, head y 700; the tall arched window behind the glass, upper right (x 720-1010, y 250-620), shows the sea and the far island; columns and the chandelier fill the top band (y 0-250); the end of the feast table runs in from the lower left (y 1000-1290); the caption band is carpet and floor tiles only. Late night: K4 off the throne at the glass, the top bulb nearly empty; on beat 1 he flips the whole glass upside down (sand on the top bulb's floor) and toasts himself; on beat 2 the timekeeper, still looking at the floor, flips it straight back.
- **Place:** hall (LOCKED camera). **Size / angle:** wide: the hall at true scale; high three-quarter from the left gallery.
- **Size by space:** WIDE TRUE SCALE: K4 300 px tall; the glass 490 px (the flip is a big shape change)
- **Bands:** top: Window: the island dark (y 250-620). | middle: K4 x 560 at the glass x 690; timekeeper x 840. | bottom: Carpet (y 1000-1290).
- **Faces:** K4: sly grin -> frozen toast; timekeeper: deadpan, eyes down.
- **Light:** one source: candles and the chandelier, warm from above-left; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** THE HALL AT NIGHT: candle gold and hot magenta-crimson party light (16-20); 21-22 cooler, the gold drained; 23 the quay at dusk in lilac. (bake mood `ok_hall_night`)
- **Big poses (own drawings):** K4 standing wide at the glass: sly flip, self-toast, frozen; timekeeper flip-back without looking (2)
- **Drawings:** REUSE locked plate (late night grade); NEW glass flipped (sand on the top floor); NEW K4 wide at the glass (3); NEW timekeeper flip-back (2)
- **Actors at the cut:** k4 = at_glass_sly; timekeeper = stand_eyes_down; glass = low_upright
- **Swap drawings on beats:** glass -> flipped (f2043); k4 -> toast_self (f2043); glass -> low_upright (f2084); timekeeper -> flip_back_nolook (f2084); k4 -> toast_frozen (f2084)
- **Leave out:** Words, a clock.
- **Clear of band:** Figures y 620-1130; band carpet.

### Shot 21  (1.25 s, frames 2144-2218)  CLOSE ON K4 AT THE THRONE: the shadows of two guards fall over him from the left; his smile drops

- **Idea:** The day comes: two big guard shadows slide over his face and his smug smile falls off.
- **Who / view:** K4 chest-up on the throne, three-quarter front-left, goblet in hand, smug; two big soft shadows of helmeted guards slide across him and the throne from the left edge; on the beat his smile drops into a wobbling mouth, eyes wide; the two guards' faces enter at the left edge, apologetic brows.
- **Place:** hall (at the throne, from the right). **Size / angle:** close: K4 chest-up; eye level, three-quarter from the right.
- **Size by space:** CLOSE: K4's head 340 px
- **Bands:** top: The guards' heads entering at the left (x 60-360, y 220-460). | middle: K4's face x 640, y 660 (340 px). | bottom: Robe, goblet (y 1000-1280); band robe.
- **Faces:** K4: smug -> dismayed; guards: apologetic.
- **Light:** one source: candles and the chandelier, warm from above-left; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** THE HALL AT NIGHT: candle gold and hot magenta-crimson party light (16-20); 21-22 cooler, the gold drained; 23 the quay at dusk in lilac. (bake mood `ok_hall_night`)
- **Big poses (own drawings):** K4 close smug / dismayed
- **Drawings:** NEW K4 close on the throne: smug, dismayed; NEW guard heads at the edge + soft shadows
- **Actors at the cut:** k4 = throne_smug_34L; guards = shadows_only
- **Swap drawings on beats:** k4 -> smile_drop (f2179); guards -> enter_left (f2179)
- **Leave out:** Weapons.
- **Clear of band:** Face y 490-830; band robe.

### Shot 22  (2.00 s, frames 2219-2338)  LOCKED THRONE-ROOM CAMERA (R4): two sorry guards lift K4 level like a plank; he hugs the glass with arms and legs

- **Idea:** He ignored the glass all year; now it is the one thing he will not let go of, while two apologetic guards carry him level.
- **Who / view:** THE LOCKED THRONE-ROOM CAMERA (fixed for every Year Glass return; never moves, never re-framed): high three-quarter view from the musicians' gallery on the LEFT wall, about 25 degrees down, 50 mm equivalent, the dais and throne at x 430 (seat y 900, a seated king's head at y about 760, head 90 px across, the whole seated figure about 300 px tall = 16 % of the frame: TRUE SCALE in a 15 m hall); the YEAR GLASS on its low step right of the throne at x 690, y 640-1130 (490 px tall, a little taller than a man; sand level readable at phone size); the TIMEKEEPER standing beside it at x 840, head y 700; the tall arched window behind the glass, upper right (x 720-1010, y 250-620), shows the sea and the far island; columns and the chandelier fill the top band (y 0-250); the end of the feast table runs in from the lower left (y 1000-1290); the caption band is carpet and floor tiles only. Dawn grey: two guards hold K4 level at shoulder height like a plank, one at his shoulders, one at his knees, both leaning, sorry brows; K4 horizontal, face toward us, arms and legs wrapped round the glass's bronze post, tears flying sideways; the timekeeper steadies the glass with one ball hand; the top bulb empty.
- **Place:** hall (LOCKED camera). **Size / angle:** wide: the hall at true scale; high three-quarter from the left gallery.
- **Size by space:** WIDE TRUE SCALE: K4 horizontal 330 px long; the guards 300 px tall
- **Bands:** top: Window at grey dawn (y 250-620). | middle: The horizontal K4 at the glass, y 820; guards x 470 and 600. | bottom: Carpet (y 1000-1290).
- **Faces:** K4: wailing (beat); guards: sorry; timekeeper: deadpan, steadying.
- **Light:** one source: candles and the chandelier, warm from above-left; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** THE HALL AT NIGHT: candle gold and hot magenta-crimson party light (16-20); 21-22 cooler, the gold drained; 23 the quay at dusk in lilac. (bake mood `ok_hall_night`)
- **Big poses (own drawings):** K4 horizontal clinging (wide); two guards plank lift (wide); timekeeper steadying
- **Drawings:** REUSE locked plate (grey dawn); NEW K4 cling horizontal (2); NEW guards plank lift; NEW timekeeper steadying
- **Actors at the cut:** k4 = cling_horizontal; guards = plank_lift_lean; timekeeper = steady_glass; glass = empty
- **Swap drawings on beats:** k4 -> cling_wail (f2308)
- **Leave out:** Ankles grabbed, rope, any rough handling.
- **Clear of band:** Figures y 620-1130; band carpet.

### Shot 26  (1.62 s, frames 2672-2768)  LOCKED THRONE-ROOM CAMERA (R5): the timekeeper flips the glass; the young king turns on the throne to watch the first grain

- **Idea:** The first king who ever looks: when the glass is turned, he turns with it.
- **Who / view:** THE LOCKED THRONE-ROOM CAMERA (fixed for every Year Glass return; never moves, never re-framed): high three-quarter view from the musicians' gallery on the LEFT wall, about 25 degrees down, 50 mm equivalent, the dais and throne at x 430 (seat y 900, a seated king's head at y about 760, head 90 px across, the whole seated figure about 300 px tall = 16 % of the frame: TRUE SCALE in a 15 m hall); the YEAR GLASS on its low step right of the throne at x 690, y 640-1130 (490 px tall, a little taller than a man; sand level readable at phone size); the TIMEKEEPER standing beside it at x 840, head y 700; the tall arched window behind the glass, upper right (x 720-1010, y 250-620), shows the sea and the far island; columns and the chandelier fill the top band (y 0-250); the end of the feast table runs in from the lower left (y 1000-1290); the caption band is carpet and floor tiles only. Pale dawn: the young king on the throne, a goblet offered by a servant; the timekeeper flips the glass; on the beat the young king turns on the throne, three-quarter right toward the glass, goblet lowered, watching the first grain fall.
- **Place:** hall (LOCKED camera). **Size / angle:** wide: the hall at true scale; high three-quarter from the left gallery.
- **Size by space:** WIDE TRUE SCALE: the young king 300 px tall
- **Bands:** top: Window: the island at dawn (y 250-620). | middle: Young king x 430 turning; the glass x 690. | bottom: A clean table end, carpet.
- **Faces:** young king: attentive; timekeeper: deadpan.
- **Light:** one source: pale dawn through the arched windows and the great doors; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** DAWN ('Then one year' = the colour change): pale gold and blue-grey morning in the hall (24-29); the harbour at dawn, pink sky and blue sea, slate-blue workers (30-32). (bake mood `ok_hall_dawn`)
- **Big poses (own drawings):** young king seated wide, turned to the glass
- **Drawings:** REUSE locked plate (dawn); NEW young king seated wide: front / turned to the glass
- **Actors at the cut:** young_king = throne_34R; timekeeper = flip_tilt; glass = tilted
- **Swap drawings on beats:** glass -> full_running (f2721); timekeeper -> flip_upright (f2721); young_king -> throne_turn_to_glass (f2721)
- **Leave out:** Text.
- **Clear of band:** Figures y 620-1130.

### Shot 29  (1.77 s, frames 3034-3139)  LOCKED THRONE-ROOM CAMERA (R6), first light: he walks past the glass, glances at it, picks up his plan and goes

- **Idea:** Every morning, he checks the glass the way you check your phone on waking, then picks up his plans and goes to work.
- **Who / view:** THE LOCKED THRONE-ROOM CAMERA (fixed for every Year Glass return; never moves, never re-framed): high three-quarter view from the musicians' gallery on the LEFT wall, about 25 degrees down, 50 mm equivalent, the dais and throne at x 430 (seat y 900, a seated king's head at y about 760, head 90 px across, the whole seated figure about 300 px tall = 16 % of the frame: TRUE SCALE in a 15 m hall); the YEAR GLASS on its low step right of the throne at x 690, y 640-1130 (490 px tall, a little taller than a man; sand level readable at phone size); the TIMEKEEPER standing beside it at x 840, head y 700; the tall arched window behind the glass, upper right (x 720-1010, y 250-620), shows the sea and the far island; columns and the chandelier fill the top band (y 0-250); the end of the feast table runs in from the lower left (y 1000-1290); the caption band is carpet and floor tiles only. Blue first light, candles out: the throne empty; the young king walks in from the left in rolled sleeves, glances up at the glass (the top bulb a little lower), takes a rolled plan from a table by the throne and heads for the window side door; the timekeeper asleep standing, then opens one eye.
- **Place:** hall (LOCKED camera). **Size / angle:** wide: the hall at true scale; high three-quarter from the left gallery.
- **Size by space:** WIDE TRUE SCALE: the young king standing 380 px tall
- **Bands:** top: Window: the island grey at dawn (y 250-620). | middle: Young king walking x 560; glass x 690. | bottom: Carpet.
- **Faces:** young king: purposeful; timekeeper: one eye opening.
- **Light:** one source: pale dawn through the arched windows and the great doors; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** DAWN ('Then one year' = the colour change): pale gold and blue-grey morning in the hall (24-29); the harbour at dawn, pink sky and blue sea, slate-blue workers (30-32). (bake mood `ok_hall_dawn`)
- **Big poses (own drawings):** young king standing wide, walking with plan
- **Drawings:** REUSE locked plate (blue first light); NEW young king wide standing: walk, glance + plan; NEW timekeeper doze
- **Actors at the cut:** young_king = walk_in_34R; timekeeper = doze_stand; glass = level_95
- **Swap drawings on beats:** young_king -> walk_glance_plan (f3102)
- **Leave out:** Phone.
- **Clear of band:** Figures y 560-1130.

### Shot 34  (2.03 s, frames 3570-3691)  LOCKED THRONE-ROOM CAMERA (R7), time-lapse: the empty throne, the sand pouring, the island in the window gets smoke, then lights

- **Idea:** The palace stands still while the island grows: the light cycles, the sand pours, and the far island lights up.
- **Who / view:** THE LOCKED THRONE-ROOM CAMERA (fixed for every Year Glass return; never moves, never re-framed): high three-quarter view from the musicians' gallery on the LEFT wall, about 25 degrees down, 50 mm equivalent, the dais and throne at x 430 (seat y 900, a seated king's head at y about 760, head 90 px across, the whole seated figure about 300 px tall = 16 % of the frame: TRUE SCALE in a 15 m hall); the YEAR GLASS on its low step right of the throne at x 690, y 640-1130 (490 px tall, a little taller than a man; sand level readable at phone size); the TIMEKEEPER standing beside it at x 840, head y 700; the tall arched window behind the glass, upper right (x 720-1010, y 250-620), shows the sea and the far island; columns and the chandelier fill the top band (y 0-250); the end of the feast table runs in from the lower left (y 1000-1290); the caption band is carpet and floor tiles only. The throne empty, the young king's spare slate cloak over its arm, the feast table untouched, dust on the fruit; the light cycles across the frame dawn-noon-dusk-night; the sand pours fast; in the window the island gets thin smoke threads (beat 1), then warm lamp dots (beat 2); the timekeeper alone glances at the window once.
- **Place:** hall (LOCKED camera). **Size / angle:** wide: the hall at true scale; high three-quarter from the left gallery.
- **Size by space:** WIDE TRUE SCALE: the throne empty, the timekeeper 330 px tall
- **Bands:** top: The window and the island changing (x 720-1010, y 250-620). | middle: The empty throne, the glass draining. | bottom: Carpet.
- **Faces:** timekeeper: deadpan, one glance at the window.
- **Light:** one source: the window light cycling dawn-noon-dusk-night; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** NOON on the balcony, cool shade under the arch (33); 34 the TIME-LAPSE: the hall's light cycling dawn-noon-dusk-night across the locked frame, the island's lights coming on. (bake mood `ok_hall_timelapse`)
- **Big poses (own drawings):** timekeeper glancing at the window (wide)
- **Drawings:** REUSE locked plate (4 light states for the ramp); NEW window inserts: island smoke, island lights
- **Actors at the cut:** timekeeper = stand; glass = level_80; window = island_wild
- **Swap drawings on beats:** window -> island_smoke (f3601); glass -> level_40 (f3601); window -> island_lights (f3628); glass -> level_05 (f3628); timekeeper -> glance_window (f3628)
- **Leave out:** Calendar, numbers.
- **Clear of band:** Figures y 620-1130.

### Shot 38  (1.97 s, frames 3986-4103)  LOCKED THRONE-ROOM CAMERA (payoff): the empty hall, one shaft of light, the last grain falls - R1's drawing

- **Idea:** Exactly as for every king before him: the last grain falls in the empty hall.
- **Who / view:** THE LOCKED THRONE-ROOM CAMERA (fixed for every Year Glass return; never moves, never re-framed): high three-quarter view from the musicians' gallery on the LEFT wall, about 25 degrees down, 50 mm equivalent, the dais and throne at x 430 (seat y 900, a seated king's head at y about 760, head 90 px across, the whole seated figure about 300 px tall = 16 % of the frame: TRUE SCALE in a 15 m hall); the YEAR GLASS on its low step right of the throne at x 690, y 640-1130 (490 px tall, a little taller than a man; sand level readable at phone size); the TIMEKEEPER standing beside it at x 840, head y 700; the tall arched window behind the glass, upper right (x 720-1010, y 250-620), shows the sea and the far island; columns and the chandelier fill the top band (y 0-250); the end of the feast table runs in from the lower left (y 1000-1290); the caption band is carpet and floor tiles only. The throne empty (no cloak), one warm shaft from the window across it; the glass with one grain left; on the beat the same last-grain drawing as 10; the timekeeper alone beside it.
- **Place:** hall (LOCKED camera). **Size / angle:** wide: the hall at true scale; high three-quarter from the left gallery.
- **Size by space:** WIDE TRUE SCALE: the timekeeper alone, 330 px tall
- **Bands:** top: Window: the built island bright in the distance (y 250-620). | middle: The empty throne in the shaft; the glass. | bottom: Carpet.
- **Faces:** timekeeper: deadpan.
- **Light:** one source: one warm shaft through the window behind the glass; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** OVERCAST PEARL MORNING at the shore: grey-silver sea, the crowd's colours muted, white hankies the brightest things (35-37); 38 the empty hall in one warm shaft; 39 the timekeeper's face in that shaft; 40 'smiling' = the sun breaks through, the first sunrise gold on the shore. (bake mood `ok_hall_empty_shaft`)
- **Drawings:** REUSE locked plate (empty, one shaft); REUSE 10's grain drawings
- **Actors at the cut:** timekeeper = stand; glass = one_grain
- **Swap drawings on beats:** glass -> empty (f4038)
- **Leave out:** The young king (he is at the shore).
- **Clear of band:** Figures y 620-1130.

### Shot 39  (1.55 s, frames 4104-4196)  CUT-IN, EYE LEVEL: the timekeeper's face in the shaft; for the first time he looks up toward the door, and the corners of his mouth lift

- **Idea:** The old man who never reacts looks up toward the door, and smiles.
- **Who / view:** Close in the warm shaft: the timekeeper chest-up, three-quarter front-left, long white beard, the glass's empty upper bulb soft-lit behind his shoulder; beat 1 his half-lidded eyes open and look up toward the hall door (off left); beat 2 the corners of his mouth lift under the beard.
- **Place:** hall (close on the timekeeper, from the right). **Size / angle:** close: timekeeper chest-up; eye level.
- **Size by space:** CLOSE: the timekeeper's head 360 px (lead: the smile must read at 270 px)
- **Bands:** top: The empty upper bulb behind (y 200-560). | middle: His face x 560, y 680 (360 px). | bottom: The beard and tabard (y 1000-1280).
- **Faces:** timekeeper: deadpan -> eyes up -> a small smile.
- **Light:** one source: one warm shaft through the window behind the glass; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** OVERCAST PEARL MORNING at the shore: grey-silver sea, the crowd's colours muted, white hankies the brightest things (35-37); 38 the empty hall in one warm shaft; 39 the timekeeper's face in that shaft; 40 'smiling' = the sun breaks through, the first sunrise gold on the shore. (bake mood `ok_hall_empty_shaft`)
- **Big poses (own drawings):** timekeeper close: deadpan, eyes up, small smile
- **Drawings:** NEW timekeeper close 3/4 front-left: eyes up, smile
- **Actors at the cut:** timekeeper = close_deadpan_34L
- **Swap drawings on beats:** timekeeper -> eyes_up_door (f4123); timekeeper -> smile_small (f4149)
- **Leave out:** A wink, a look to camera.
- **Clear of band:** Face y 500-860.

### Shot 56  (2.15 s, frames 5872-6000)  LOCKED THRONE-ROOM CAMERA (sincere): the modern young man sits on the throne in his hoodie; beside him the Year Glass runs

- **Idea:** That is your one year on the throne: the viewer's stand-in on the throne, the sand already falling.
- **Who / view:** THE LOCKED THRONE-ROOM CAMERA (fixed for every Year Glass return; never moves, never re-framed): high three-quarter view from the musicians' gallery on the LEFT wall, about 25 degrees down, 50 mm equivalent, the dais and throne at x 430 (seat y 900, a seated king's head at y about 760, head 90 px across, the whole seated figure about 300 px tall = 16 % of the frame: TRUE SCALE in a 15 m hall); the YEAR GLASS on its low step right of the throne at x 690, y 640-1130 (490 px tall, a little taller than a man; sand level readable at phone size); the TIMEKEEPER standing beside it at x 840, head y 700; the tall arched window behind the glass, upper right (x 720-1010, y 250-620), shows the sea and the far island; columns and the chandelier fill the top band (y 0-250); the end of the feast table runs in from the lower left (y 1000-1290); the caption band is carpet and floor tiles only. One warm shaft of light; the modern young man (slate hoodie, no crown) sits on the throne, small in the hall, three-quarter front-right; the glass beside him freshly turned, sand pouring; the timekeeper stands beside it, kind, not deadpan; on the beat the shaft settles fully on the throne.
- **Place:** hall (LOCKED camera). **Size / angle:** wide: the hall at true scale; high three-quarter from the left gallery.
- **Size by space:** WIDE TRUE SCALE: he is 300 px tall on the throne; the glass 490 px
- **Bands:** top: The window: the island far, built (y 250-620). | middle: He on the throne x 430; the glass x 690. | bottom: Carpet.
- **Faces:** modern young man: quiet, aware; timekeeper: kind.
- **Light:** one source: one warm shaft through the window behind the glass; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** MODERN MORNING (53-54) soft cream and blue; 55 dusk orange-violet; 56 the throne room in one warm shaft (the locked frame, sincere); 57 the palace gold at golden hour; 58-59 the island sunrise, the warmest frame (rhymes frame 1's gold). (bake mood `ok_hall_empty_shaft`)
- **Big poses (own drawings):** modern young man seated on the throne (wide); timekeeper kind (wide)
- **Drawings:** REUSE locked plate (one shaft); NEW modern young man seated wide (C draws, A composites); NEW timekeeper wide kind face
- **Actors at the cut:** modern = throne_34R; timekeeper = stand_kind; glass = full_running; light = shaft_off_throne
- **Swap drawings on beats:** light -> shaft_on_throne (f5953)
- **Leave out:** Party mess, a crown on him, any joke.
- **Clear of band:** Figures y 620-1130.

## Batch B: Artist B - the young king's year and the shore: the feast verbs (17-19), the quay at dusk (23), the young king's first days (24-25, 27-28), the sending (30-33), the last day at the shore (35-37, 40), the boatman's question (41-43); build/cast_B.py

**Sets:** from A's hall: the feast table (17-19, 28), the reverse view to the doors (24), the dais (25), behind the glass (27); from A's harbour plate: the quay steps at dusk (23), the gangplank at dawn (30), the loaded boat from high (31), the shore at pearl morning (35-37), the low walk (40), the boat at sunrise (41-43); its own: the balcony and arch (32-33).

**Cast and props to build:** build/cast_B.py: poses on A's models for 17-19, 23-25, 27-28, 30-33, 35-37, 40-43: K2 gulp, K3 asleep in a pie (top-down, face turned up), K4 table dance and kneeling beg, the young king (crown on nose, circlet + cushion, goblet down, one grape, rolled sleeves with plan, walk toward lens with bundle, seated in bow), the boatman (standing with hanky, tying rope, turned puzzled, close asking), the crowd with hankies up/down (sprites in rows), the old woman sobbing, guards stretch/test-pull/hands drop, the courtiers asleep and the adviser's squint; the young king's forearms + ball hands folding the boatman's hand (43).

**Model work counted in this batch's load:** NEW harbour quay views (from A's harbour plate): steps from the water, gangplank, high crowd, low walk; NEW balcony (arch, doors)

**Frame ranges:** 1787-2001, 2339-2671, 2769-3033, 3140-3569, 3692-3985, 4197-4628

### Shot 17  (1.65 s, frames 1787-1885)  LOW PROFILE-THREE-QUARTER AT THE TABLE: K2 drains the goblet in one long tilt, neck stretched

- **Idea:** Drinking: the skinny king tips the goblet until his long neck is stretched straight up.
- **Who / view:** From table level: K2 the skinny one chest-up at the table, three-quarter right, white wisps, droopy grey moustache-beard, eye bags, blush; he raises the goblet; on the beat he tilts it all the way up, his long neck stretched, eyes shut, a gulp bulge in the throat; candlelight and other diners' plates behind.
- **Place:** hall (at the feast table, low). **Size / angle:** close: K2 chest-up; low.
- **Size by space:** CLOSE: K2's head 320 px
- **Bands:** top: The upturned goblet and the chandelier (y 200-500). | middle: K2's face x 560, y 640 (320 px). | bottom: Table, plates (y 1000-1270); band tablecloth.
- **Faces:** K2: drunk bliss, eyes shut.
- **Light:** one source: candles and the chandelier, warm from above-left; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** THE HALL AT NIGHT: candle gold and hot magenta-crimson party light (16-20); 21-22 cooler, the gold drained; 23 the quay at dusk in lilac. (bake mood `ok_hall_night`)
- **Big poses (own drawings):** K2 gulp tilt, low profile-3/4
- **Drawings:** NEW K2 close: raise / long tilt; NEW feast table close (night)
- **Actors at the cut:** k2 = goblet_raise_34R
- **Swap drawings on beats:** k2 -> gulp_tilt (f1855)
- **Leave out:** Vomit, mess beyond spills.
- **Clear of band:** Face y 480-800; band cloth.

### Shot 18  (1.08 s, frames 1886-1950)  TOP-DOWN ON THE TABLE: K3 asleep face-down in a giant pie, crown tipped into it

- **Idea:** Feasting: the big-bearded king asleep with his face in a pie, the crown tipped into the crust.
- **Who / view:** Straight down: the tablecloth, plates, grapes; a big round pie; K3's head lies on its cheek in the pie, face turned up to the lens (one eye shut, mouth open snoring, crust on his cheek), the rust beard spread over the plates, the crown tipped forward into the filling; his ball hand still holds a fork.
- **Place:** hall (straight down on the table). **Size / angle:** close: K3's head and shoulders on the table; top-down.
- **Size by space:** CLOSE: K3's head 260 px (seen from above, face turned on its cheek so it reads)
- **Bands:** top: Plates and grapes (y 200-500). | middle: The pie and K3's face x 540, y 760 (260 px). | bottom: Beard and plates (y 1000-1280).
- **Faces:** K3: asleep, snoring.
- **Light:** one source: candles and the chandelier, warm from above-left; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** THE HALL AT NIGHT: candle gold and hot magenta-crimson party light (16-20); 21-22 cooler, the gold drained; 23 the quay at dusk in lilac. (bake mood `ok_hall_night`)
- **Big poses (own drawings):** K3 asleep in the pie, top-down
- **Drawings:** NEW K3 top-down asleep in pie; NEW pie, plates, grapes top-down
- **Actors at the cut:** k3 = pie_asleep_top
- **Leave out:** Back of his head (the face is turned to the lens).
- **Clear of band:** Face y 640-900; band plates.

### Shot 19  (0.85 s, frames 1951-2001)  LOW FULL FIGURE ON THE TABLE: K4 dances on the feast table, crown over one eye

- **Idea:** Partying: the smug young king dances on the table among the plates, the crown slipped over one eye.
- **Who / view:** From the bench: K4 stands on the feast table, full figure, three-quarter front-left, one leg kicked up, goblet raised, robe swinging, crown slipped over one eye, a smug grin; plates and candles around his feet; the hall's columns and party lights behind.
- **Place:** hall (low along the table). **Size / angle:** full: K4 standing on the table; low.
- **Size by space:** FULL FIGURE: K4 820 px tall from feet to crown; head 170 px
- **Bands:** top: K4's raised goblet and crown (y 200-420). | middle: K4's face x 520, y 480; body to y 1100. | bottom: The table top, plates, candles (y 1100-1280); band tablecloth.
- **Faces:** K4: smug grin.
- **Light:** one source: candles and the chandelier, warm from above-left; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** THE HALL AT NIGHT: candle gold and hot magenta-crimson party light (16-20); 21-22 cooler, the gold drained; 23 the quay at dusk in lilac. (bake mood `ok_hall_night`)
- **Big poses (own drawings):** K4 full figure dancing on the table
- **Drawings:** NEW K4 full figure dance (2 drawings); NEW table top from bench level
- **Actors at the cut:** k4 = table_dance_34L
- **Leave out:** Cut feet (the whole figure is in frame).
- **Clear of band:** Feet on the table at y 1100-1150; band cloth.

### Shot 23  (2.38 s, frames 2339-2481)  LOW FROM THE WATER AT THE QUAY STEPS: K4 on his knees holds out his goblet for one more; the boatman already holds out a hanky

- **Idea:** On his knees he begs for one more refill; the patient boatman has a folded handkerchief ready, from a stack of them.
- **Who / view:** From the water by the steps: K4 kneels on the bottom quay step at the left, three-quarter front-right, goblet held out in both ball hands, wet eyes; behind him at the right, standing in the moored boat, the boatman, three-quarter front-left, patient, holds out a folded white handkerchief; on his bench a neat stack of them; the lighthouse and lilac dusk sky behind.
- **Place:** quay (dusk, from the water). **Size / angle:** medium two in depth: K4 near left kneeling, the boatman behind right in the boat; low.
- **Size by space:** MEDIUM two in depth: K4 near head 300 px kneeling; the boatman behind in the boat head 220 px
- **Bands:** top: Lilac sky, lighthouse (y 0-480). | middle: Boatman's face x 760, y 560 (220 px); K4's face x 330, y 760 (300 px). | bottom: The steps, the boat's gunwale, the hanky stack (y 1000-1280); band water and stone.
- **Faces:** K4: begging, wet eyes; boatman: patient, kind.
- **Light:** one source: the lilac dusk sky behind the lighthouse; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** THE HALL AT NIGHT: candle gold and hot magenta-crimson party light (16-20); 21-22 cooler, the gold drained; 23 the quay at dusk in lilac. (bake mood `ok_quay_dusk`)
- **Big poses (own drawings):** K4 kneeling on the steps, 3/4 front-right; boatman standing in the boat holding out a hanky
- **Drawings:** NEW quay steps from the water at dusk (A's harbour plate, lilac grade); NEW K4 kneeling begging; NEW boatman standing, hanky out
- **Actors at the cut:** k4 = kneel_beg_34R; boatman = stand_hanky; hankies = stack
- **Swap drawings on beats:** boatman -> hanky_offer_nod (f2398)
- **Leave out:** Rough handling; Death imagery; the oar raised.
- **Clear of band:** Faces y 450-900; K4's knees on the step y 1100-1200; band water.

### Shot 24  (0.98 s, frames 2482-2540)  WIDE FROM THE THRONE END (the reverse view): the great doors open on dawn and one slim young man stands in the light

- **Idea:** A new year starts in a new light: the hall seen from the other end, and a quiet young man alone in the doorway.
- **Who / view:** From the dais looking down the long hall: the carpet runs to the great doors, open on a pale dawn; the young king-to-be stands in the doorway light, small, three-quarter front, slate-blue cloak, hands folded; the party mess is gone, servants at the sides bow; long soft shadows run toward us.
- **Place:** hall (from the dais toward the great doors: the reverse of the locked view). **Size / angle:** wide; eye level down the carpet.
- **Size by space:** WIDE TRUE SCALE: the young man 250 px tall in a 15 m doorway; face 50 px (WIDE #3)
- **Bands:** top: The vault and the dawn sky through the doors (y 0-500). | middle: The young man in the doorway x 540, y 760. | bottom: Carpet toward us (y 900-1920).
- **Faces:** young man: calm (small but clear: dot eyes, small smile).
- **Light:** one source: pale dawn through the arched windows and the great doors; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** DAWN ('Then one year' = the colour change): pale gold and blue-grey morning in the hall (24-29); the harbour at dawn, pink sky and blue sea, slate-blue workers (30-32). (bake mood `ok_hall_dawn`)
- **Drawings:** NEW hall reverse view toward the doors (dawn) from A's plate; NEW young man small in the doorway
- **Actors at the cut:** young_king = doorway_small_34
- **Leave out:** Back of anyone's head (servants three-quarter).
- **Clear of band:** Figure y 640-890; band carpet.

### Shot 25  (2.18 s, frames 2541-2671)  EYE LEVEL, SIDE OF THE DAIS: the big crown slides down to his nose; he sets it on a cushion and wears a plain circlet

- **Idea:** The big crown is too much for him: it slides down over his eyes, and he quietly swaps it for a plain bronze circlet.
- **Who / view:** At the dais in dawn light: the young king chest-up, three-quarter front-left, slate-blue cloak; the big party crown lowered by the timekeeper's sleeved arm from the top edge lands and slides down to his nose (his eyes hidden, a small surprised mouth); on beat 2 he holds the big crown on a velvet cushion at his chest and wears a plain thin bronze circlet, a small smile.
- **Place:** hall (at the dais, side). **Size / angle:** close: the young king chest-up; eye level.
- **Size by space:** CLOSE: the young king's head 330 px
- **Bands:** top: The timekeeper's arm from the top (y 200-380). | middle: His face x 560, y 660 (330 px). | bottom: The cushion and his ball hands (y 980-1250); band cloak.
- **Faces:** young king: surprised -> small warm smile.
- **Light:** one source: pale dawn through the arched windows and the great doors; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** DAWN ('Then one year' = the colour change): pale gold and blue-grey morning in the hall (24-29); the harbour at dawn, pink sky and blue sea, slate-blue workers (30-32). (bake mood `ok_hall_dawn`)
- **Big poses (own drawings):** young king crown on nose; young king with circlet holding the crown on a cushion
- **Drawings:** NEW young king close: crown on nose, circlet + cushion; NEW velvet cushion
- **Actors at the cut:** young_king = crowned_big_34L; timekeeper = arm_from_top
- **Swap drawings on beats:** young_king -> crown_on_nose (f2572); young_king -> circlet_cushion (f2622)
- **Leave out:** Fingers (ball hands).
- **Clear of band:** Face y 500-830; cushion y 980-1250; band cloak.

### Shot 27  (2.22 s, frames 2769-2901)  CLOSE THROUGH THE GLASS'S FRAME: his face lit by the falling sand; he sets the goblet down untouched

- **Idea:** He watches the sand like it matters, then puts the full goblet down without drinking.
- **Who / view:** From the far side of the Year Glass: the bronze post and the lower bulb soft-edged in the near left (still inked, sharp), the gold sand thread falling between us and him; the young king chest-up on the throne, three-quarter front-right, eyes on the sand; on the beat he sets the full goblet down on the throne's arm; the timekeeper's face at the far right edge, one eyebrow lifting a hair.
- **Place:** hall (from behind the glass toward the throne). **Size / angle:** close: young king chest-up; eye level, through the glass's posts.
- **Size by space:** CLOSE: his head 340 px; the sand thread in the foreground
- **Bands:** top: The upper bulb's base and the thread of sand (x 120-300, y 200-800). | middle: His face x 620, y 660 (340 px). | bottom: The throne arm, the goblet (y 1000-1260); band throne.
- **Faces:** young king: thoughtful; timekeeper: one brow up (tiny).
- **Light:** one source: pale dawn through the arched windows and the great doors; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** DAWN ('Then one year' = the colour change): pale gold and blue-grey morning in the hall (24-29); the harbour at dawn, pink sky and blue sea, slate-blue workers (30-32). (bake mood `ok_hall_dawn`)
- **Big poses (own drawings):** young king on the throne close 3/4 front-right
- **Drawings:** NEW young king close on the throne: watching / goblet down; NEW glass foreground close (post + lower bulb)
- **Actors at the cut:** young_king = throne_watch_34R; timekeeper = edge_brow
- **Swap drawings on beats:** young_king -> goblet_down (f2808)
- **Leave out:** Blur (the foreground is inked and sharp).
- **Clear of band:** Face y 490-830; band throne.

### Shot 28  (2.20 s, frames 2902-3033)  ACROSS THE FEAST TABLE: three servants present a pile of food taller than they are; he takes one grape

- **Idea:** A mountain of food, and he takes one grape, nods thanks and walks off eating it.
- **Who / view:** Across the table: three servants at the left hold up a towering pile of roasts, pies and fruit (taller than they are, cut by the top edge); the young king at the right, chest-up, three-quarter front-left, picks one grape with his ball hand and nods thanks; on beat 2 the servants look at each other, then at the pile.
- **Place:** hall (across the table). **Size / angle:** medium: the young king right, three servants and the pile left; eye level, three-quarter.
- **Size by space:** MEDIUM: his head 280 px; the food pile 1000 px tall
- **Bands:** top: The pile cut by the top edge (x 60-560, y 0-600). | middle: His face x 780, y 620 (280 px); the servants' faces x 140-460, y 700. | bottom: The table, platters (y 1000-1280).
- **Faces:** young king: polite smile; servants: baffled (beat 2).
- **Light:** one source: high noon light through the windows; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** DAWN ('Then one year' = the colour change): pale gold and blue-grey morning in the hall (24-29); the harbour at dawn, pink sky and blue sea, slate-blue workers (30-32). (bake mood `ok_hall_noon`)
- **Big poses (own drawings):** three servants holding the pile up
- **Drawings:** NEW towering food pile; NEW servants x3 presenting / exchanging looks; NEW young king one grape
- **Actors at the cut:** young_king = reach_grape_34L; servants = present_pile
- **Swap drawings on beats:** young_king -> one_grape_nod (f2932); servants -> exchange_look (f2976)
- **Leave out:** Fingers (ball hand holds the grape).
- **Clear of band:** Faces y 480-860; band table.

### Shot 30  (2.33 s, frames 3140-3279)  LOW AT THE GANGPLANK AT DAWN: builders, then farmers, step past him into the boats

- **Idea:** He sends them one by one: a builder with a hammer, then a farmer with a hoe, each nodding as they step aboard.
- **Who / view:** From low on the quay: the young king near right, chest-up, three-quarter front-left, sleeves rolled, a rolled plan under his arm; at the left a gangplank leads up into a boat; a builder (orange, cloth cap, hammer) steps onto it at the cut nodding to him; on beat 2 a farmer (green, straw hat, hoe, seed sack) is there instead; boats with blue-sashed workers beyond on a pink dawn sea.
- **Place:** quay (dawn, the gangplank). **Size / angle:** medium in depth: the young king near right, workers passing left; low.
- **Size by space:** MEDIUM: his head 280 px; each worker 230-260 px as they pass between him and the boat
- **Bands:** top: Pink dawn sky, masts (y 0-480). | middle: His face x 760, y 640 (280 px); the passing worker x 300, y 620. | bottom: The quay stones, the plank (y 1000-1280).
- **Faces:** young king: calm, nodding; builder: firm; farmer: smiling.
- **Light:** one source: the dawn sun low over the sea, behind the boats; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** DAWN ('Then one year' = the colour change): pale gold and blue-grey morning in the hall (24-29); the harbour at dawn, pink sky and blue sea, slate-blue workers (30-32). (bake mood `ok_quay_dawn`)
- **Big poses (own drawings):** young king sending, sleeves rolled; builder stepping aboard; farmer stepping aboard
- **Drawings:** NEW quay at dawn, gangplank, boats (A's harbour plate); NEW young king rolled sleeves with plan; NEW builder and farmer stepping aboard (A's cast)
- **Actors at the cut:** young_king = plan_send_34L; worker = builder_step
- **Swap drawings on beats:** worker -> builder_nod (f3195); worker -> farmer_tip (f3226)
- **Leave out:** Back of heads (workers three-quarter front).
- **Clear of band:** Faces y 500-800; band quay stones.

### Shot 31  (1.48 s, frames 3280-3368)  HIGH OVER THE LOADED BOAT: a boat full of workers, baskets and ladders, pushing off

- **Idea:** And workers: a whole boatload of them with baskets and ladders, looking up and waving as they push off across the sea.
- **Who / view:** From above: a long boat leaving the quay steps, packed with workers in blue with baskets, ladders, a mason with planks; several look up at us and wave; the oars dip; the young king's slate-blue sleeve and ball hand waving at the top left corner on the quay (his face in at the edge, three-quarter).
- **Place:** quay (high over the water). **Size / angle:** medium-wide; high.
- **Size by space:** MEDIUM-WIDE: the boat 900 px long; faces 150 px looking up
- **Bands:** top: The quay edge and the young king waving (x 60-400, y 200-460). | middle: The boat full of faces (y 600-1100). | bottom: Water (y 1100-1290).
- **Faces:** workers: cheerful; young king: warm.
- **Light:** one source: the dawn sun low over the sea, behind the boats; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** DAWN ('Then one year' = the colour change): pale gold and blue-grey morning in the hall (24-29); the harbour at dawn, pink sky and blue sea, slate-blue workers (30-32). (bake mood `ok_quay_dawn`)
- **Big poses (own drawings):** workers in a boat seen from high, looking up
- **Drawings:** NEW boat packed with workers from high (A's worker, mason)
- **Actors at the cut:** boat = loaded_workers; young_king = edge_wave
- **Leave out:** Back of heads (they look up).
- **Clear of band:** Faces y 600-1080; band water.

### Shot 32  (1.22 s, frames 3369-3441)  FROM INSIDE THE HALL DOORS: courtiers asleep where they fell in the near foreground; beyond, a line of boats heads for the island

- **Idea:** While the court sleeps off the party, his boats are already halfway to the island.
- **Who / view:** From the floor inside the open balcony doors: near the lens, two courtiers asleep where they fell, faces toward us, one snoring with a cup tipped on his chest, one with a party hat over an eye; through the doors the balcony rail and beyond it the harbour at morning, a line of small boats crossing the bright sea toward the far island, which has its first thin smoke thread.
- **Place:** balcony (from inside the hall doors). **Size / angle:** depth: near sleepers, far harbour; low (floor level).
- **Size by space:** DEPTH: sleeping courtiers near (heads 200 px); the boats and the island tiny beyond (true scale)
- **Bands:** top: Sky and the island far (y 200-560). | middle: The boats on the sea (y 560-800). | bottom: The sleepers near (y 820-1280).
- **Faces:** courtiers: asleep, snoring.
- **Light:** one source: the morning sun over the sea beyond the arch; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** DAWN ('Then one year' = the colour change): pale gold and blue-grey morning in the hall (24-29); the harbour at dawn, pink sky and blue sea, slate-blue workers (30-32). (bake mood `ok_balcony_morning`)
- **Big poses (own drawings):** two courtiers asleep on the floor, faces to camera
- **Drawings:** NEW balcony doors from the floor, harbour beyond; NEW courtiers asleep (2)
- **Actors at the cut:** courtiers = asleep_near; boats = line_crossing
- **Leave out:** Any meme label or words (lead decision 1).
- **Clear of band:** Sleepers' faces y 880-1200 (above the band); band floor.

### Shot 33  (2.13 s, frames 3442-3569)  LOW UNDER THE BALCONY ARCH: three courtiers watch the boats go; the adviser leans in with one eye squinted

- **Idea:** The court is sure he is up to something: the adviser leans in, one eye squinted, while the two beside him tilt their heads in sync.
- **Who / view:** From low under the stone arch: the adviser in a tall hat and teal robe, chest-up, leaning forward over the rail, one eye squinted, lips pressed, chin up; two courtiers behind him left and right, three-quarter front, tilting their heads the same way at the same time; the bright sea beyond with boats.
- **Place:** balcony (the arch). **Size / angle:** medium three in depth: the adviser centre near, two courtiers behind; low.
- **Size by space:** MEDIUM: the adviser's head 300 px; the two others 230 px
- **Bands:** top: The arch and the sky (y 0-420). | middle: Adviser's face x 540, y 640 (300 px); courtiers at x 240 and 820, y 560. | bottom: The rail (y 1000-1280).
- **Faces:** adviser: suspicious squint; courtiers: puzzled tilts.
- **Light:** one source: the morning sun over the sea beyond the arch; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** NOON on the balcony, cool shade under the arch (33); 34 the TIME-LAPSE: the hall's light cycling dawn-noon-dusk-night across the locked frame, the island's lights coming on. (bake mood `ok_balcony_morning`)
- **Big poses (own drawings):** adviser squint lean; courtiers tilt
- **Drawings:** NEW adviser (tall hat, teal) model and squint lean; NEW two courtiers tilt; NEW balcony arch from low
- **Actors at the cut:** adviser = watch_34L; courtiers = watch
- **Swap drawings on beats:** adviser -> squint_lean (f3491); courtiers -> tilt_sync (f3491)
- **Leave out:** Words, question marks.
- **Clear of band:** Faces y 460-820; band rail.

### Shot 35  (1.22 s, frames 3692-3764)  AT THE WATERLINE BY THE STEPS: the boatman ties up, his hanky stack ready on the bench

- **Idea:** The last day starts like every last day: the boatman ties up and straightens his stack of handkerchiefs.
- **Who / view:** From the waterline: the boatman chest-up in his boat at the quay steps, three-quarter front-right, tying the rope to a ring with his ball hands, his oar laid along the boat; on the bench the neat stack of folded white hankies; the quay wall and a grey-pearl sky behind; the first people arriving at the top of the steps (small, faces).
- **Place:** quay (pearl morning, at the water). **Size / angle:** close: boatman chest-up in the boat; low (at the water).
- **Size by space:** CLOSE: the boatman's head 320 px
- **Bands:** top: Quay wall, arriving people small (y 200-520). | middle: His face x 600, y 680 (320 px). | bottom: The rope, the hanky stack (y 1000-1280).
- **Faces:** boatman: weary, kind.
- **Light:** one source: an overcast pearl sky (soft, from above); figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** OVERCAST PEARL MORNING at the shore: grey-silver sea, the crowd's colours muted, white hankies the brightest things (35-37); 38 the empty hall in one warm shaft; 39 the timekeeper's face in that shaft; 40 'smiling' = the sun breaks through, the first sunrise gold on the shore. (bake mood `ok_shore_pearl`)
- **Big poses (own drawings):** boatman tying up
- **Drawings:** NEW boatman tying the rope (pearl light); NEW quay steps from the waterline (pearl)
- **Actors at the cut:** boatman = tie_rope_34R; hankies = stack
- **Leave out:** Oar raised.
- **Clear of band:** Face y 520-840; band water.

### Shot 36  (2.23 s, frames 3765-3898)  HIGH WIDE OVER THE SHORE: the whole kingdom crowds the quay; every hand raises a white handkerchief

- **Idea:** They have done this every year, so they came prepared: on 'shore' a ripple of white handkerchiefs goes up across the whole crowd.
- **Who / view:** From high over the harbour: the quay and shore packed with people in rows up the frame (heads and shoulders, three-quarter toward the boat, faces visible), the small boat at the steps at the bottom right, the palace on its hill at the top; on the beat a ripple of white hankies goes up across the crowd, left to right.
- **Place:** quay (high wide). **Size / angle:** wide: the crowd in rows up the frame, the boat small at the steps; high.
- **Size by space:** WIDE TRUE SCALE: about 120 people in rows up the frame, faces 35-55 px; the white hankies are the read
- **Bands:** top: The palace on its hill (y 0-360). | middle: The crowd rows (y 360-1100). | bottom: The steps, the boat small (x 760, y 1150).
- **Faces:** the crowd: expectant, sad in advance.
- **Light:** one source: an overcast pearl sky (soft, from above); figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** OVERCAST PEARL MORNING at the shore: grey-silver sea, the crowd's colours muted, white hankies the brightest things (35-37); 38 the empty hall in one warm shaft; 39 the timekeeper's face in that shaft; 40 'smiling' = the sun breaks through, the first sunrise gold on the shore. (bake mood `ok_shore_pearl`)
- **Big poses (own drawings):** crowd rows high: hankies down / up
- **Drawings:** NEW harbour from high with the crowd (A's harbour plate); NEW crowd sprites x many (A's crowd_a-e), hankies down/up
- **Actors at the cut:** crowd = rows_hankies_down; boat = at_steps
- **Swap drawings on beats:** crowd -> hankies_up (f3861)
- **Leave out:** Back of heads (the crowd faces the boat three-quarter toward the lens).
- **Clear of band:** Band on crowd heads far away - no face larger than 40 px in y 1290-1440.

### Shot 37  (1.45 s, frames 3899-3985)  EYE LEVEL IN THE FRONT ROW: an old woman already sobbing; the two guards stretch and test-pull the empty air

- **Idea:** They expect a breakdown: an old woman is sobbing in advance, and the two guards warm up their arms to carry him.
- **Who / view:** In the front row: an old woman (A's crowd_c recoloured, a shawl) near left, chest-up, three-quarter front-right, already sobbing into her hanky; behind her at the right the two guards from 22 stretch their arms, one rolls his shoulders, then both test-pull the empty air with ball hands, sorry brows; more raised hankies behind.
- **Place:** quay (the front row). **Size / angle:** medium in depth: the old woman near, guards behind; eye level.
- **Size by space:** MEDIUM: the old woman's head 300 px near left; the guards behind right 230 px
- **Bands:** top: Raised hankies behind (y 200-420). | middle: Old woman's face x 320, y 700 (300 px); guards' faces x 700 and 880, y 560. | bottom: Her shawl, the quay (y 1000-1280).
- **Faces:** old woman: sobbing in advance; guards: businesslike, sorry.
- **Light:** one source: an overcast pearl sky (soft, from above); figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** OVERCAST PEARL MORNING at the shore: grey-silver sea, the crowd's colours muted, white hankies the brightest things (35-37); 38 the empty hall in one warm shaft; 39 the timekeeper's face in that shaft; 40 'smiling' = the sun breaks through, the first sunrise gold on the shore. (bake mood `ok_shore_pearl`)
- **Big poses (own drawings):** old woman sobbing into hanky; guards test-pull
- **Drawings:** NEW old woman sobbing (crowd_c variant); NEW guards stretch / test-pull
- **Actors at the cut:** old_woman = sob_hanky_34R; guards = stretch
- **Swap drawings on beats:** guards -> test_pull (f3953)
- **Leave out:** Weapons, rope.
- **Clear of band:** Faces y 480-860; band quay.

### Shot 40  (1.73 s, frames 4197-4300)  LOW ON THE QUAY: he walks toward us smiling, a bundle on his shoulder; behind him every raised hanky lowers in a ripple

- **Idea:** For the first time the walk to the boat lands on a smile, and the whole crowd's handkerchiefs sink in a slow ripple behind him.
- **Who / view:** Low on the quay stones: the young king walks toward us, three-quarter front, chest and stride, an easy smile, a small cloth bundle over his shoulder, circlet; the sun breaks through behind him (the first gold); behind him the crowd lines the quay with hankies raised; on the beat the hankies lower in a slow ripple and the two guards' reaching ball hands drop to their sides; the boatman's boat at the steps at the right.
- **Place:** quay (low, he walks toward the lens). **Size / angle:** medium-full in depth: the young king near, the crowd behind; low.
- **Size by space:** MEDIUM-FULL in depth: the young king's head 320 px near; the crowd behind, faces 80-140 px
- **Bands:** top: The sun breaking through over the crowd (y 0-420). | middle: His face x 540, y 640 (320 px). | bottom: His stride and the quay stones (y 1000-1280).
- **Faces:** young king: easy smile; crowd: confused (hankies down); guards: hands drop.
- **Light:** one source: the sun breaking through behind the crowd; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** OVERCAST PEARL MORNING at the shore: grey-silver sea, the crowd's colours muted, white hankies the brightest things (35-37); 38 the empty hall in one warm shaft; 39 the timekeeper's face in that shaft; 40 'smiling' = the sun breaks through, the first sunrise gold on the shore. (bake mood `ok_shore_sunrise`)
- **Big poses (own drawings):** young king walking toward the lens smiling with bundle
- **Drawings:** NEW young king walk toward lens with bundle (2 drawings); NEW crowd from low: hankies up / down; NEW sun breaking through (grade)
- **Actors at the cut:** young_king = walk_smile_bundle; crowd = hankies_up; guards = reaching
- **Swap drawings on beats:** crowd -> hankies_down_ripple (f4223); guards -> hands_drop (f4223)
- **Leave out:** A laugh, a wink.
- **Clear of band:** Face y 480-800; his body runs off the bottom edge at mid-thigh (medium-full framing on purpose); no face, hand or bundle in y 1290-1440.

### Shot 41  (1.15 s, frames 4301-4369)  HIGH WIDE OVER THE BOAT LEAVING THE QUAY: the boat small on a sunrise sea, the crowd tiny on the shore

- **Idea:** They push off, and the boatman, rowing, looks at his strange passenger.
- **Who / view:** From high: the boat pulling away from the quay steps over a peach-gold sunrise sea with outlined clouds reflected; the boatman at the oars three-quarter front, head turned toward the young king, who sits in the bow facing forward (three-quarter front), relaxed; the crowd tiny on the quay, hankies down.
- **Place:** sea (high, sunrise, near the quay). **Size / angle:** wide; high.
- **Size by space:** WIDE TRUE SCALE: the boat 300 px long; faces 60 px
- **Bands:** top: The quay and tiny crowd (y 0-420). | middle: The boat x 540, y 860. | bottom: Sea (y 1000-1920).
- **Faces:** boatman: puzzled (small); young king: calm.
- **Light:** one source: the sunrise low on the horizon; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** SUNRISE AT SEA: peach and gold sky with outlined clouds, blue sea, the boat's warm wood. (bake mood `ok_sea_sunrise`)
- **Drawings:** NEW sea at sunrise from high near the quay; NEW boat with two small figures (sunrise)
- **Actors at the cut:** boat = leaving; boatman = row_turn_head; young_king = bow_seated
- **Leave out:** Text.
- **Clear of band:** Boat y 780-960; band water.

### Shot 42  (2.40 s, frames 4370-4513)  IN THE BOAT, TWO IN DEPTH: the boatman near, puzzled, holds out the folded hanky; the young king behind, smiling

- **Idea:** Out of habit the boatman holds out the handkerchief he gives every king on this day.
- **Who / view:** Inside the boat: the boatman near left, chest-up, three-quarter front-right turned toward his passenger, puzzled brows; on the beat he holds out the folded white hanky (23's drawing) in his ball hand; behind him on the right, the young king seated in the bow, three-quarter front-left, calm smile; the sunrise sea and the far island behind.
- **Place:** sea (in the boat). **Size / angle:** close two in depth: the boatman near left, the young king behind right; eye level, three-quarter.
- **Size by space:** CLOSE two in depth: boatman near head 300 px; the young king behind head 230 px
- **Bands:** top: Sunrise sky with clouds, the far island (y 0-460). | middle: Boatman's face x 330, y 660 (300 px); young king's face x 760, y 560 (230 px). | bottom: The oar shaft, the gunwale (y 1000-1280).
- **Faces:** boatman: puzzled; young king: calm smile.
- **Light:** one source: the sunrise low on the horizon; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** SUNRISE AT SEA: peach and gold sky with outlined clouds, blue sea, the boat's warm wood. (bake mood `ok_sea_sunrise`)
- **Big poses (own drawings):** boatman turned, hanky out; young king seated in the bow
- **Drawings:** NEW boat interior two-shot at sunrise; NEW boatman turned + hanky; NEW young king seated in bow 3/4 front-left
- **Actors at the cut:** boatman = turned_puzzled; young_king = bow_smile_34L
- **Swap drawings on beats:** boatman -> hanky_offer (f4409)
- **Leave out:** Oar raised; skull.
- **Clear of band:** Faces y 460-820; band gunwale.

### Shot 43  (1.92 s, frames 4514-4628)  LOW CLOSE ON THE BOATMAN as he asks; the young king's ball hands come in and gently push the hanky back to him

- **Idea:** 'Why are you smiling?' - and the young king gently closes the old man's hand back over the hanky: he will not need it.
- **Who / view:** Low and close: the boatman's round kind face under the pushed-back hood, three-quarter front-right, brows raised in a question, the hanky in his ball hand at chest height; on the beat the young king's slate-blue sleeves and two ball hands come in from the right edge and fold the boatman's hand gently back over the hanky; the boatman looks down at it, then back up.
- **Place:** sea (in the boat, close). **Size / angle:** close: boatman chest-up; low.
- **Size by space:** CLOSE: the boatman's head 380 px
- **Bands:** top: Sunrise sky, a cloud (y 0-400). | middle: His face x 540, y 640 (380 px). | bottom: His hand and the hanky, the young king's ball hands (y 950-1260).
- **Faces:** boatman: questioning -> touched.
- **Light:** one source: the sunrise low on the horizon; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** SUNRISE AT SEA: peach and gold sky with outlined clouds, blue sea, the boat's warm wood. (bake mood `ok_sea_sunrise`)
- **Big poses (own drawings):** boatman close asking; the young king's sleeves and ball hands folding
- **Drawings:** NEW boatman close low: ask / look down; NEW young king's forearms and ball hands folding a hand
- **Actors at the cut:** boatman = ask_34R; yk_hands = offscreen_right
- **Swap drawings on beats:** boatman -> hanky_pushed_back (f4542); yk_hands -> fold_back (f4542)
- **Leave out:** Fingers (ball hands).
- **Clear of band:** Face y 450-830; hands y 950-1260.

## Batch C: Artist C - every island and sea shot: the crossing and the wild island (11-15), the answer and the reveal (44-52), the moral with the modern young man (53-55, 57-59) and the end card; build/cast_C.py (C builds the modern young man; A's 56 imports him)

**Sets:** the sea at dusk/night (11, 14, 15); the island wild (12-13) and built (46-49, 51-52, 58-59) from A's Island function; the boat at sunrise looking forward/back (44-45); the gallery from the far end (50, A's set); the modern room (53-55); the balcony doors at golden hour (57, B's balcony + A's hall); the end card (scenelib default).

**Cast and props to build:** build/cast_C.py: the modern young man (ball head, ball hands, slate-blue hoodie; window, stand, spring, desk lean-back, seated on throne wide (for A's 56), at the doors, carrying a plank, pressing a plank, looking up smiling); K1 in the boat and on the beach (11-13, on A's model); the boatman rowing (14-15); the young king in the boat (44-47), greeting (51), walking small (52); island people (49, 51, 52, 58).

**Model work counted in this batch's load:** NEW modern young man model (ball head, ball hands, slate hoodie); NEW island wild + built views (sets_king.Island); NEW modern room

**Frame ranges:** 1110-1637, 4629-5871, 6001-6487

### Shot 11  (1.67 s, frames 1110-1209)  BIRD'S-EYE STRAIGHT DOWN ON THE SEA AT DUSK: a tiny boat on a huge sea, its wake pointing back to the kingdom

- **Idea:** A tiny boat on a huge darkening sea carries a sobbing king away from the lights of the kingdom.
- **Who / view:** Straight down from high above the water: a big sea in violet-orange dusk, long outlined swells; the small boat at x 540, y 900, its wake trailing back toward the palace's lights on the shore at the top edge; the boatman (hood back, kind face) at the stern rowing, K1 hunched in the bow with his face turned up to us, crown still on, crying; the far island a dark hump at the right edge.
- **Place:** sea (straight down, dusk). **Size / angle:** wide: the boat small in a sea that fills the frame; top-down (bird's-eye).
- **Size by space:** WIDE TRUE SCALE: the boat 260 px long on 1080 px of sea; faces 60 px (WIDE #1)
- **Bands:** top: The kingdom's shore and lights (y 0-380). | middle: The boat x 540, y 900. | bottom: Sea and swells (y 1050-1920); band = water.
- **Faces:** K1: crying (big tear drops read as white specks); boatman: tired, kind.
- **Light:** one source: the setting sun low behind the kingdom (top); figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** DUSK INTO NIGHT: 10 the hall's gold going copper; 11 the sea at dusk, violet-orange; 12-13 the jungle in GLOOM teal-violet and deep green; 14-15 the coldest, darkest frames of the film (blue-violet night sea), kept readable (mean brightness >= 30). (bake mood `ok_sea_dusk`)
- **Big poses (own drawings):** K1 hunched in the bow (tiny); boatman rowing (tiny)
- **Drawings:** NEW sea at dusk from high (outlined swells, wake, shore lights); NEW boat with two tiny figures
- **Actors at the cut:** boat = rowing_away; boatman = row_wide; k1 = boat_hunched_cry
- **Swap drawings on beats:** k1 -> boat_wail (f1162)
- **Leave out:** Monsters, storms.
- **Clear of band:** Boat y 820-980; band water only.

### Shot 12  (1.93 s, frames 1210-1325)  LOW FROM THE WATERLINE: the black jungle island looms over the bow, K1 facing us, his head turned toward it

- **Idea:** The island rises over him like a wall of dark tangled trees, and he does not want to turn around.
- **Who / view:** Lens just above the water: the bow of the boat in the lower third, K1 sitting in it facing us, three-quarter front, his head turned three-quarter toward the island behind him (both eyes visible), crown, wet cheeks; behind him the island fills the top two-thirds: a black-green tangle of huge trees, hanging vines, a narrow pale beach; a few pale bird shapes lift off; the sky above it gloom violet.
- **Place:** island_wild (from the water, low). **Size / angle:** medium in depth: K1 near, the island huge behind; low (lens at the water).
- **Size by space:** MEDIUM in depth: K1 head 230 px in the bow; the island fills the top two-thirds
- **Bands:** top: The jungle crown against the gloom sky (y 0-560). | middle: The tangled trees and beach (y 560-900); K1's face x 520, y 900 (230 px). | bottom: The bow and the dark water (y 1050-1290); band water.
- **Faces:** K1: frightened, mouth wobbling.
- **Light:** one source: a gloom sky behind the island, cool; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** DUSK INTO NIGHT: 10 the hall's gold going copper; 11 the sea at dusk, violet-orange; 12-13 the jungle in GLOOM teal-violet and deep green; 14-15 the coldest, darkest frames of the film (blue-violet night sea), kept readable (mean brightness >= 30). (bake mood `ok_jungle_gloom`)
- **Big poses (own drawings):** K1 in the bow looking back 3/4
- **Drawings:** NEW island WILD from the waterline (sets_king.Island 'wild', gloom sky); NEW K1 in the bow, 3/4 looking back
- **Actors at the cut:** k1 = bow_lookback_34; island = wild
- **Leave out:** Bones, eyes here (they come in 13), gore.
- **Clear of band:** K1's face y 780-1020; bow y 1050-1290; band water.

### Shot 13  (1.93 s, frames 1326-1441)  CLOSE AT THE JUNGLE'S EDGE AT NIGHT: K1 alone tips his goblet, one last drop falls; two pairs of eyes blink in the leaves

- **Idea:** Alone on the dark beach he still holds the party: he tips his goblet and one last drop falls out.
- **Who / view:** K1 chest-up on the moonlit beach, three-quarter front-left, crown askew, wet eyes, holding his gold goblet in front of him; behind him the jungle wall of dark leaves and vines; two pairs of round pale eyes blink in the leaves at the upper right (just eyes: animals, not monsters); moonlight from the upper left rims him.
- **Place:** island_wild (the beach at night). **Size / angle:** close: K1 chest-up; slightly low.
- **Size by space:** CLOSE: K1's head 320 px; the jungle wall behind
- **Bands:** top: The jungle wall, the two pairs of eyes (x 700-950, y 260-480). | middle: K1's face x 480, y 700 (320 px). | bottom: The goblet in his ball hand (y 980-1200); band = dark sand.
- **Faces:** K1: big wet eyes, lip wobble.
- **Light:** one source: the moon upper left; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** DUSK INTO NIGHT: 10 the hall's gold going copper; 11 the sea at dusk, violet-orange; 12-13 the jungle in GLOOM teal-violet and deep green; 14-15 the coldest, darkest frames of the film (blue-violet night sea), kept readable (mean brightness >= 30). (bake mood `ok_beach_moon`)
- **Big poses (own drawings):** K1 on the beach with goblet 3/4 front-left
- **Drawings:** NEW K1 close at night: goblet held / tipped; NEW the jungle wall close at night; NEW pale eyes in leaves (2 pairs, blink)
- **Actors at the cut:** k1 = beach_goblet_34L; eyes = blink_loop; drop = in_goblet
- **Swap drawings on beats:** k1 -> goblet_tip (f1387); drop -> fall (f1387)
- **Leave out:** Bones, a skeleton, a crown on the sand, gore (Memer: no hint of what happened).
- **Clear of band:** Face y 540-860; goblet y 980-1200; band sand.

### Shot 14  (1.28 s, frames 1442-1518)  WIDE FROM THE SEA AT NIGHT: the island a black shape, the empty boat rowing away from it

- **Idea:** The island stands black on the water and the boat leaves it with one person in it.
- **Who / view:** From the sea: the island a black jungle silhouette across the middle under a cool moon with outlined clouds; the small boat in the lower middle coming toward the lens, the boatman alone at the oars, his lantern the only warm point; the bow seat empty.
- **Place:** sea (night, from the water). **Size / angle:** wide; eye level with the water.
- **Size by space:** WIDE TRUE SCALE: the island 900 px wide, the boat 140 px; the boatman's face 40 px (WIDE #2)
- **Bands:** top: Moon and outlined clouds (y 0-420). | middle: The island silhouette (y 420-800); the boat x 540, y 1000. | bottom: Sea (y 1100-1920); band water.
- **Faces:** boatman: tired, quiet.
- **Light:** one source: the moon upper left; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** DUSK INTO NIGHT: 10 the hall's gold going copper; 11 the sea at dusk, violet-orange; 12-13 the jungle in GLOOM teal-violet and deep green; 14-15 the coldest, darkest frames of the film (blue-violet night sea), kept readable (mean brightness >= 30). (bake mood `ok_beach_moon`)
- **Drawings:** NEW night sea with the island silhouette; NEW boat with the boatman alone (small), lantern
- **Actors at the cut:** boat = toward_lens; boatman = row_toward
- **Leave out:** Skull, Death, any figure on the island.
- **Clear of band:** Boat y 920-1080; band water.

### Shot 15  (1.98 s, frames 1519-1637)  CLOSE IN THE BOAT: the boatman rows home alone, the lantern on his kind tired face, the bow seat empty

- **Idea:** The ferryman rows back alone, as he does every year.
- **Who / view:** In the boat at night: the boatman chest-up, three-quarter front-right, brown hood pushed back from a round kind face, white stubble, rowing with the long plain oar (the shaft across the lower frame, never raised like a scythe); his lantern hangs at the left and warms his face; behind him the empty bow and the black island far behind; a stack of folded white handkerchiefs on the bench beside him.
- **Place:** sea (in the boat, night). **Size / angle:** close: boatman chest-up; eye level, three-quarter.
- **Size by space:** CLOSE: the boatman's head 330 px
- **Bands:** top: Night sky, the far island (y 0-420). | middle: His face x 600, y 680 (330 px); the lantern x 220, y 520. | bottom: The oar shaft and the hanky stack on the bench (y 1000-1270); band = boat planks.
- **Faces:** boatman: tired, kind, quiet.
- **Light:** one source: the moon upper left; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** DUSK INTO NIGHT: 10 the hall's gold going copper; 11 the sea at dusk, violet-orange; 12-13 the jungle in GLOOM teal-violet and deep green; 14-15 the coldest, darkest frames of the film (blue-violet night sea), kept readable (mean brightness >= 30). (bake mood `ok_beach_moon`)
- **Big poses (own drawings):** boatman rowing close 3/4 front-right
- **Drawings:** NEW boatman close rowing (night, lantern light); NEW hanky stack
- **Actors at the cut:** boatman = row_34R_close; hankies = stack
- **Leave out:** Skull, bony hands, a scythe shape.
- **Clear of band:** Face y 520-840; band planks.

### Shot 44  (1.27 s, frames 4629-4704)  CLOSE ON THE YOUNG KING IN THE BOW, the sunrise behind him

- **Idea:** He answers calmly, the new sun behind him.
- **Who / view:** The young king chest-up in the bow, three-quarter front-left, circlet, slate cloak, rolled sleeves, a calm warm smile; behind him the sunrise and outlined clouds over the sea; the sunlight rims his head and shoulders.
- **Place:** sea (in the bow). **Size / angle:** close: young king chest-up; eye level, slightly low.
- **Size by space:** CLOSE: his head 380 px
- **Bands:** top: Sunrise, clouds (y 0-440). | middle: His face x 520, y 660 (380 px). | bottom: Cloak, gunwale (y 1000-1280).
- **Faces:** young king: warm, calm.
- **Light:** one source: the sunrise low on the horizon; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** FULL SUNRISE OVER THE BUILT ISLAND: gold light, green farms, red roofs, blue sea - the BRIGHTEST world (46-49, 51-52); 45 the far palace lit gold behind; 50 the gallery in soft quiet morning light. (bake mood `ok_sea_sunrise`)
- **Big poses (own drawings):** young king close in the bow
- **Drawings:** NEW young king close in the bow, sunrise rim
- **Actors at the cut:** young_king = bow_close_warm
- **Leave out:** Gag, wink.
- **Clear of band:** Face y 470-850.

### Shot 45  (2.13 s, frames 4705-4832)  PROFILE AT THE STERN: he looks back at the palace, small and gold on its hill across the water

- **Idea:** Behind them, the palace where the party never stopped, already small.
- **Who / view:** The young king near right, seen in clean profile facing left toward the kingdom (his face, eye and smile visible), the wind in his cloak; across the water, far and small, the palace on its hill with its windows still lit gold from last night's party; gulls; the sunrise sky.
- **Place:** sea (looking back to the kingdom). **Size / angle:** medium in depth; eye level.
- **Size by space:** MEDIUM in depth: his profile head 280 px near; the palace tiny far (true scale)
- **Bands:** top: The palace far on its hill (x 140-460, y 420-620). | middle: His profile x 760, y 700 (280 px). | bottom: The stern, the wake (y 1000-1280).
- **Faces:** young king: gentle, a little sad for them.
- **Light:** one source: the sunrise low on the horizon; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** FULL SUNRISE OVER THE BUILT ISLAND: gold light, green farms, red roofs, blue sea - the BRIGHTEST world (46-49, 51-52); 45 the far palace lit gold behind; 50 the gallery in soft quiet morning light. (bake mood `ok_sea_sunrise`)
- **Big poses (own drawings):** young king profile looking back
- **Drawings:** NEW young king profile left; NEW the palace far on its hill across the water (sunrise)
- **Actors at the cut:** young_king = profile_look_back
- **Swap drawings on beats:** young_king -> profile_soft (f4782)
- **Leave out:** Party kings drawn in.
- **Clear of band:** Face y 560-840.

### Shot 46  (2.00 s, frames 4833-4952)  LOW FROM THE WATER AHEAD OF THE BOW: the island rises ahead in the sunrise, and the sun clears the hill to light a new small palace

- **Idea:** A new palace: as he says it, the sun clears the island's hill and lights a small white palace among new homes.
- **Who / view:** From the water: the island fills the middle, green slopes cut into farm terraces, red-roofed homes with smoke, a jetty, and on the hilltop a small white palace with two blue-roofed towers (lookdev frame d); the sun is just behind the hill; on the beat it clears the hilltop and light pours down the slopes; the bow of the boat in the lower right with the young king standing in it, three-quarter front-right, looking at it (his face lit, 120 px).
- **Place:** island_built (from the water ahead). **Size / angle:** wide: the island fills the middle; the boat's bow lower right; low (at the water).
- **Size by space:** WIDE TRUE SCALE: the island 1080 px wide; the young king standing in the bow 420 px tall, face 120 px
- **Bands:** top: Sunrise sky with outlined clouds (y 0-360). | middle: The island and the new palace (y 360-900). | bottom: The bow and the young king (x 700-1000, y 820-1200); water to the band.
- **Faces:** young king: quiet joy.
- **Light:** one source: the sunrise behind/over the island's hill; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** FULL SUNRISE OVER THE BUILT ISLAND: gold light, green farms, red roofs, blue sea - the BRIGHTEST world (46-49, 51-52); 45 the far palace lit gold behind; 50 the gallery in soft quiet morning light. (bake mood `ok_island_sunrise`)
- **Big poses (own drawings):** young king standing in the bow, looking ahead
- **Drawings:** NEW island BUILT from the water (sets_king.Island 'built', sunrise, backlit -> sunlit); NEW young king standing in bow
- **Actors at the cut:** island = built_backlit; young_king = bow_standing_34R
- **Swap drawings on beats:** island -> sunlit (f4852)
- **Leave out:** Gags.
- **Clear of band:** Face y 860-980; band water.

### Shot 47  (2.10 s, frames 4953-5078)  12's CAMERA AGAIN, LOW FROM THE WATERLINE: where the black jungle loomed, farms and homes in the sun; he faces us, smiling

- **Idea:** The same view that terrified K1 is now farms, gardens and roofs, and the man in the bow is smiling.
- **Who / view:** 12's composition exactly: the bow in the lower third, the young king sitting in it facing us, head turned three-quarter toward the island; behind him, where the jungle wall was, the cleared island in sunlight: terraced green fields, orchards, red roofs with smoke, a path up the hill; on the beat birds lift off the trees and a chimney puffs.
- **Place:** island_built (12's camera). **Size / angle:** medium in depth; low (lens at the water).
- **Size by space:** MEDIUM in depth: his head 230 px in the bow; the island fills the top two-thirds
- **Bands:** top: The island's terraces and the sky (y 0-560). | middle: Homes and fields (y 560-900); his face x 520, y 900 (230 px). | bottom: Bow and water.
- **Faces:** young king: content smile.
- **Light:** one source: the sunrise behind/over the island's hill; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** FULL SUNRISE OVER THE BUILT ISLAND: gold light, green farms, red roofs, blue sea - the BRIGHTEST world (46-49, 51-52); 45 the far palace lit gold behind; 50 the gallery in soft quiet morning light. (bake mood `ok_island_sunrise`)
- **Big poses (own drawings):** young king in the bow looking back (12's pose)
- **Drawings:** NEW island BUILT from 12's waterline camera; NEW young king in bow 3/4 looking back
- **Actors at the cut:** young_king = bow_lookback_34; island = built
- **Swap drawings on beats:** island -> birds_smoke (f5022)
- **Leave out:** Any trace of the jungle's eyes.
- **Clear of band:** Face y 780-1020; band water.

### Shot 48  (1.35 s, frames 5079-5159)  HIGH OVER THE SLOPES: farm terraces with a farmer waving, then homes, a door opening

- **Idea:** Farms, then homes: a farmer in his field waves up, and a door opens in the row of new houses.
- **Who / view:** From above a terrace: the farmer from 30 (green, straw hat) in a field of young wheat and vegetable rows, looking up and waving with his ball hand; beyond, a row of new homes with red roofs; on the beat a door opens and a woman steps out waving, chimney smoke curls.
- **Place:** island_built (high over the fields). **Size / angle:** medium-wide; high.
- **Size by space:** MEDIUM-WIDE: the farmer head 200 px near; homes beyond at true scale
- **Bands:** top: The homes row (y 200-560). | middle: The farmer's face x 420, y 720 (200 px). | bottom: Crop rows (y 900-1290).
- **Faces:** farmer: delighted; woman: welcoming.
- **Light:** one source: the sunrise behind/over the island's hill; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** FULL SUNRISE OVER THE BUILT ISLAND: gold light, green farms, red roofs, blue sea - the BRIGHTEST world (46-49, 51-52); 45 the far palace lit gold behind; 50 the gallery in soft quiet morning light. (bake mood `ok_island_sunrise`)
- **Big poses (own drawings):** farmer waving up (high); woman in doorway waving
- **Drawings:** NEW island fields from high; NEW homes row with a door that opens; NEW farmer waving up; NEW woman in doorway
- **Actors at the cut:** farmer = field_wave_up; homes = row
- **Swap drawings on beats:** homes -> door_open_wave (f5125)
- **Leave out:** Text.
- **Clear of band:** Faces y 360-860; band crops.

### Shot 49  (2.07 s, frames 5160-5283)  LOW ON THE BEACH: the people he sent wait for him, faces lit by the sunrise; on 'waiting' every arm goes up

- **Idea:** The builders, farmers and workers he sent are on the beach waiting for him, and they all wave as the boat comes in.
- **Who / view:** From low on the sand: a group of people chest-up and overlapping, faces lit by the sunrise: the builder (orange, cap), the farmer (green, straw hat), the worker (blue, red scarf), the mason, a woman with a child on her hip, an old man; slate-blue armbands; behind them the homes and the hill palace; on the beat every arm goes up waving.
- **Place:** island_built (the beach, low). **Size / angle:** medium: a crowd of chest-up figures overlapping; low.
- **Size by space:** MEDIUM: a row of faces 200-260 px, overlapping, chest-up
- **Bands:** top: The hill palace, the sky (y 0-420). | middle: The faces in a row (y 460-860). | bottom: Their bodies and the sand (y 900-1280).
- **Faces:** all: joyful, welcoming.
- **Light:** one source: the sunrise behind/over the island's hill; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** FULL SUNRISE OVER THE BUILT ISLAND: gold light, green farms, red roofs, blue sea - the BRIGHTEST world (46-49, 51-52); 45 the far palace lit gold behind; 50 the gallery in soft quiet morning light. (bake mood `ok_island_sunrise`)
- **Big poses (own drawings):** the workers chest-up, waving (group)
- **Drawings:** NEW beach welcome group (A's builder, farmer, worker, mason + woman with child, old man)
- **Actors at the cut:** people = waiting_row
- **Swap drawings on beats:** people -> wave_up (f5211)
- **Leave out:** Back of heads.
- **Clear of band:** Faces y 460-860; arms up into y 280-460; band sand.

### Shot 50  (1.98 s, frames 5284-5402)  THE PORTRAIT GALLERY FROM THE FAR END, QUIET: the row of sobbing kings in still morning light

- **Idea:** They were kings for one year, and this is all that is left of them: a row of crying portraits in an empty corridor.
- **Who / view:** From the far end of the gallery, looking back along the row: the gilded frames recede, the nearest one at the left (K4 sobbing, painted), then K3, K2, more beyond; soft still morning light from the windows across the marble; nobody in the corridor; the empty frame from 4 at the near right is still empty.
- **Place:** gallery (from the far end, looking back). **Size / angle:** medium-wide down the row; eye level, along the wall.
- **Size by space:** MEDIUM-WIDE: the row of portraits receding; the nearest painted face 320 px
- **Bands:** top: Frame tops, windows (y 0-360). | middle: The nearest portrait face x 300, y 640 (320 px); the row receding. | bottom: Marble floor, velvet rope.
- **Faces:** the painted kings: sobbing (still paintings).
- **Light:** one source: cool daylight from the gallery windows, left; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** FULL SUNRISE OVER THE BUILT ISLAND: gold light, green farms, red roofs, blue sea - the BRIGHTEST world (46-49, 51-52); 45 the far palace lit gold behind; 50 the gallery in soft quiet morning light. (bake mood `ok_gallery_marble`)
- **Drawings:** NEW gallery from the far end (A's gallery)
- **Actors at the cut:** portraits = row_far_end
- **Leave out:** The painter.
- **Clear of band:** Painted faces y 480-820.

### Shot 51  (1.03 s, frames 5403-5464)  AT THE JETTY, EYE LEVEL: he steps off the boat and the builder takes both his ball hands

- **Idea:** He steps onto his island and is welcomed like family.
- **Who / view:** On the jetty boards: the young king near left stepping up, three-quarter front-right, smiling; the builder (orange, cap) near right takes both his ball hands in his own, beaming; people and homes behind; sunrise light.
- **Place:** island_built (the jetty). **Size / angle:** close two in depth; eye level.
- **Size by space:** CLOSE two in depth: the young king near head 320 px; the builder 280 px
- **Bands:** top: Homes and the hill (y 0-420). | middle: Faces: young king x 380, y 640; builder x 760, y 600. | bottom: Their joined ball hands, the jetty (y 950-1280).
- **Faces:** young king: warm; builder: beaming.
- **Light:** one source: the sunrise behind/over the island's hill; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** FULL SUNRISE OVER THE BUILT ISLAND: gold light, green farms, red roofs, blue sea - the BRIGHTEST world (46-49, 51-52); 45 the far palace lit gold behind; 50 the gallery in soft quiet morning light. (bake mood `ok_island_sunrise`)
- **Big poses (own drawings):** young king stepping onto the jetty greeting; builder taking his hands
- **Drawings:** NEW jetty close at sunrise; NEW greeting pair (ball hands joined)
- **Actors at the cut:** young_king = step_greet_34R; builder = take_hands_34L
- **Leave out:** Fingers.
- **Clear of band:** Faces y 480-800.

### Shot 52  (2.02 s, frames 5465-5585)  WIDE TRUE SCALE FROM THE BEACH: the path winds up the green hill; he walks up it among his people toward the new palace

- **Idea:** The rest of his life, laid out: a path up a lived-in hill, and him walking it with his people.
- **Who / view:** From the beach: the whole hill in sunlight, the path winding up through fields and homes to the small white palace; the young king small on the path among the people (faces readable as dot eyes and smiles); on the beat the sun clears a cloud and the whole hill brightens.
- **Place:** island_built (wide from the beach). **Size / angle:** wide; eye level, from the beach.
- **Size by space:** WIDE TRUE SCALE: the young king 160 px tall on a hill path 1500 px long (WIDE #6)
- **Bands:** top: The palace on the hilltop (y 200-460). | middle: The path and the homes (y 460-1000); the walkers x 520, y 900. | bottom: The beach (y 1000-1290).
- **Faces:** young king and people: happy (small).
- **Light:** one source: the sunrise behind/over the island's hill; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** FULL SUNRISE OVER THE BUILT ISLAND: gold light, green farms, red roofs, blue sea - the BRIGHTEST world (46-49, 51-52); 45 the far palace lit gold behind; 50 the gallery in soft quiet morning light. (bake mood `ok_island_sunrise`)
- **Drawings:** NEW island wide from the beach with the path; NEW small walking group
- **Actors at the cut:** walkers = path_group; island = built
- **Swap drawings on beats:** island -> brighten (f5512)
- **Leave out:** Text.
- **Clear of band:** Figures y 820-980.

### Shot 53  (1.73 s, frames 5586-5689)  CLOSE AT A MODERN WINDOW: a young man today, in a slate-blue hoodie, looking out at a city sunrise

- **Idea:** That's life: the story turns to a young man today, at his window in the morning.
- **Who / view:** A small modern bedroom at morning: the young man chest-up at the window, three-quarter front-right, short dark tuft, slate-blue hoodie, sleeves pushed up, thoughtful; through the window a city's rooftops and a sunrise with outlined clouds; the light on his face.
- **Place:** modern_room (at the window). **Size / angle:** close: chest-up; eye level, three-quarter.
- **Size by space:** CLOSE: his head 360 px
- **Bands:** top: City rooftops, sunrise (y 0-480). | middle: His face x 560, y 700 (360 px). | bottom: The windowsill (y 1000-1280).
- **Faces:** modern young man: thoughtful.
- **Light:** one source: morning sun through the window; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** MODERN MORNING (53-54) soft cream and blue; 55 dusk orange-violet; 56 the throne room in one warm shaft (the locked frame, sincere); 57 the palace gold at golden hour; 58-59 the island sunrise, the warmest frame (rhymes frame 1's gold). (bake mood `ok_modern_morning`)
- **Big poses (own drawings):** modern young man at window
- **Drawings:** NEW modern young man model (C, ball head, ball hands, slate-blue hoodie); NEW modern bedroom window at sunrise
- **Actors at the cut:** modern = window_34R
- **Leave out:** Phone brand, logos.
- **Clear of band:** Face y 520-880.

### Shot 54  (1.70 s, frames 5690-5791)  LOW FULL FIGURE: he stands at the window, then springs off toward the door (youth, then energy)

- **Idea:** Your youth, your energy: young and still, then up and moving.
- **Who / view:** From the floor: the whole young man standing in his room, three-quarter front-left, young face, hoodie, sneakers; on the beat a new drawing: mid-stride springing toward the door, bag over his shoulder, a grin, the morning light behind.
- **Place:** modern_room (low). **Size / angle:** full figure; low.
- **Size by space:** FULL FIGURE: he is 900 px tall; head 200 px
- **Bands:** top: His head and the window light (y 200-460). | middle: Body (y 460-1100). | bottom: Floor, sneakers (y 1100-1280).
- **Faces:** modern young man: calm -> eager.
- **Light:** one source: morning sun through the window; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** MODERN MORNING (53-54) soft cream and blue; 55 dusk orange-violet; 56 the throne room in one warm shaft (the locked frame, sincere); 57 the palace gold at golden hour; 58-59 the island sunrise, the warmest frame (rhymes frame 1's gold). (bake mood `ok_modern_morning`)
- **Big poses (own drawings):** modern young man standing full; springing stride
- **Drawings:** NEW modern young man full figure: stand, spring
- **Actors at the cut:** modern = stand_full_34L
- **Swap drawings on beats:** modern -> spring_stride (f5745)
- **Leave out:** Cut feet.
- **Clear of band:** Feet y 1100-1200; band floor.

### Shot 55  (1.33 s, frames 5792-5871)  HIGH OVER HIS DESK AT DUSK: the work is done, the evening open, he leans back and looks up

- **Idea:** Your free time: the evening, open in front of him.
- **Who / view:** From above: the young man at his desk at dusk, three-quarter front, leaning back in his chair and looking up at us, a closed notebook and a lamp; orange-violet dusk through the window; the room calm.
- **Place:** modern_room (the desk at dusk). **Size / angle:** close: chest-up at the desk; high.
- **Size by space:** CLOSE: his head 320 px
- **Bands:** top: The window dusk (y 200-460). | middle: His face x 540, y 700 (320 px). | bottom: The desk (y 960-1280).
- **Faces:** modern young man: open, considering.
- **Light:** one source: dusk through the window; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** MODERN MORNING (53-54) soft cream and blue; 55 dusk orange-violet; 56 the throne room in one warm shaft (the locked frame, sincere); 57 the palace gold at golden hour; 58-59 the island sunrise, the warmest frame (rhymes frame 1's gold). (bake mood `ok_modern_dusk`)
- **Big poses (own drawings):** modern young man at the desk from high
- **Drawings:** NEW desk at dusk from high; NEW young man leaning back looking up
- **Actors at the cut:** modern = desk_lean_back_up
- **Leave out:** Phone screen content, brands.
- **Clear of band:** Face y 540-860.

### Shot 57  (2.13 s, frames 6001-6128)  FROM THE BALCONY AT GOLDEN HOUR: the lit palace doors; inside, a party; he stands at the threshold in the warm light

- **Idea:** You can spend it enjoying the palace: the doors are open, the music and gold are inviting, and he stands at the threshold.
- **Who / view:** From the balcony: the tall hall doors open, warm gold party light pouring out; inside, small, the feast and dancing courtiers and a party king silhouette-lit with faces; the young man stands near the doorway, three-quarter front-left, the gold light on his face, a pleasant tempted look; on the beat he half turns toward the doors.
- **Place:** balcony (looking in through the hall doors at golden hour). **Size / angle:** medium: him near the doors; eye level.
- **Size by space:** MEDIUM: his head 300 px; the party small inside
- **Bands:** top: The lit doors (y 200-700). | middle: His face x 380, y 680 (300 px). | bottom: Balcony stones (y 1000-1280).
- **Faces:** modern young man: tempted, pleasant.
- **Light:** one source: the golden-hour sun through the hall's arched windows, from the left; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** MODERN MORNING (53-54) soft cream and blue; 55 dusk orange-violet; 56 the throne room in one warm shaft (the locked frame, sincere); 57 the palace gold at golden hour; 58-59 the island sunrise, the warmest frame (rhymes frame 1's gold). (bake mood `ok_hall_gold`)
- **Big poses (own drawings):** modern young man at the doors
- **Drawings:** NEW balcony doors at golden hour (B's balcony, A's hall); NEW modern young man at the doors (2)
- **Actors at the cut:** modern = balcony_34L; party = inside_small
- **Swap drawings on beats:** modern -> turn_to_doors (f6074)
- **Leave out:** Gags, crying kings.
- **Clear of band:** Face y 520-840.

### Shot 58  (1.10 s, frames 6129-6194)  WIDE TRUE SCALE ON THE ISLAND BEACH AT SUNRISE: the young man carries a plank among the island's builders

- **Idea:** Or building the island: he is there among the builders at sunrise, carrying a plank up the beach to a half-built house.
- **Who / view:** On the island's beach: a half-built house frame near the right, the builder and the mason from 49 working on it; the modern young man (slate hoodie, sleeves pushed up) walks in from the left carrying a plank on his shoulder, three-quarter front-right, smiling; the sunrise behind the hill.
- **Place:** island_built (the beach at sunrise). **Size / angle:** wide; eye level.
- **Size by space:** WIDE TRUE SCALE: he is 220 px tall among builders; the hill behind
- **Bands:** top: Sunrise over the hill (y 0-420). | middle: The house frame and the people (y 420-1000); him x 360, y 760. | bottom: Sand (y 1000-1290).
- **Faces:** modern young man: smiling; builder: welcoming.
- **Light:** one source: the sunrise pouring from the top edge; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** MODERN MORNING (53-54) soft cream and blue; 55 dusk orange-violet; 56 the throne room in one warm shaft (the locked frame, sincere); 57 the palace gold at golden hour; 58-59 the island sunrise, the warmest frame (rhymes frame 1's gold). (bake mood `ok_island_last`)
- **Big poses (own drawings):** modern young man carrying a plank (wide)
- **Drawings:** NEW beach with a half-built house at sunrise; NEW modern young man carrying a plank
- **Actors at the cut:** modern = carry_plank_34R; builder = work; mason = work
- **Leave out:** Text.
- **Clear of band:** Figures y 560-1000.

### Shot 59  (1.52 s, frames 6195-6285)  FRAME 1's CAMERA: low over working ball hands (setting a plank), light from above; he looks up into the sunrise and smiles

- **Idea:** The island you'll live on: his own hands at work, and on 'live' he looks up into the sunrise and smiles - the smile no party king ever had.
- **Who / view:** 1's composition exactly: from the height of the workbench, the young man chest-up behind it, three-quarter front-left, both ball hands pressing a plank into place in the foreground (where the dough was), sawdust in the light (where the flour was); gold sunrise light pouring from the top (where the crown's light came from); on the beat he looks up into the light and smiles.
- **Place:** island_built (at the house frame, low over the work). **Size / angle:** close: chest-up behind the work; low (as 1).
- **Size by space:** CLOSE: his head 330 px; his ball hands on the plank 120 px
- **Bands:** top: The sunrise light from the top edge (y 0-260). | middle: His face x 520, y 640 (330 px). | bottom: His hands and the plank (y 980-1250).
- **Faces:** modern young man: focused -> smiling up.
- **Light:** one source: the sunrise pouring from the top edge; figures hard cel with one shadow shape on the far side, a hard rim on the lit edge; sets painterly 3D; thick warm ink (#2a1d1f) on every shape
- **Colour:** MODERN MORNING (53-54) soft cream and blue; 55 dusk orange-violet; 56 the throne room in one warm shaft (the locked frame, sincere); 57 the palace gold at golden hour; 58-59 the island sunrise, the warmest frame (rhymes frame 1's gold). (bake mood `ok_island_last`)
- **Big poses (own drawings):** modern young man at the bench: work, look up smile
- **Drawings:** NEW workbench/house-frame close at sunrise from 1's height; NEW modern young man: pressing the plank, looking up smiling
- **Actors at the cut:** modern = work_plank_34L
- **Swap drawings on beats:** modern -> look_up_smile (f6229)
- **Leave out:** A crown (the light alone answers it), text.
- **Clear of band:** Face y 480-800; hands y 980-1250.

## Questions and checks

1. Order of work: A first delivers the timekeeper, the Year Glass and the locked plate (they are in 10 shots across all three ranges), then the painter/adviser; B and C start on shots that need only the existing cast (C: 11-15, 44-52; B: 17-19, 23, 30-31, 35-37).
2. The locked camera: one plate, never moved, never re-framed. Render it once per light state (gold, night, dawn/first light, time-lapse ramp, empty shaft) and composite the figures; the critic should put the ten locked shots side by side on one sheet.
3. Size check at 270 px wide: in the locked frame the faces are about 22 px at phone size, so the acting there is by silhouette (goblet out, arm up, flip, horizontal cling, a head turn). The two face beats that must read (K1's freeze at 10 and the timekeeper's smile) get closes or cut-ins (8/21/39).
4. 43: the young king's forearms come in from the right edge with sleeves; do not draw floating ball hands.
5. 40: the bottom edge cuts his legs at mid-thigh on purpose (medium-full walking toward the lens); no feet in the caption band.
6. End card: scenelib.end_card uses assets/unlearn_host_cta.jpg (present).
