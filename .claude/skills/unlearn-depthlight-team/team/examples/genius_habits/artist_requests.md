# genius_habits: drawings for the Artists

From the Director, 2026-12-09. Shot list: `video/genius_habits/shotlist.md` (`shotlist_full.json`). Look: the crab_pulls depthlight look (`video/crab_pulls/build/crab_cast.py` + `cast_A.py` / `cast_C.py`, final file `crab_pulls_final.mp4`, sheet `work/v2_sheet.jpg`): white ball heads with dot eyes and lids, round ball hands, painted planes with soft form shading, a warm ink line, the source BEHIND the subject (glow, haze, rays, rim) with a warm front fill, one fixed grade baked per shot. Motion: `motion_notes.md` (for the Choreographer) and the Memer's acting notes (`meme_plan.md` 3.2).

**House rules for every shot.** Characters REDRAWN for each shot's camera ('Who / view'), never one rig tilted or warped. **Big, chest-up, overlapping figures**: the hero is 35-60 % of the frame width in every shot he leads (the crab_pulls first pass made the hero tiny and was sent back). **Never a back of head as a blank white egg**: every rear view shows the cheek line, the ear with the PENCIL, the tuft and the hood. **Round ball hands**, no digits, held props sink into the ball. **Animals are animals**: the cat, the owl and the pigeon have real bodies and real behaviour, no hands, nothing worn. **Big changes are new drawings** (lying, sitting up, the flop, the hood stages). **Caption band y 1290-1440** clear of faces, hands, paws, bulbs and tags; safe box x 60-960, y 210-1600. **Nothing cut by the frame edge** unless the row names a near shape cut on purpose. Grounded figures, contact shadows. No grain. Hard cuts only. **Bake the grade once per shot** (crab lesson: build/grade.py has every shot set to None; one tone fit per shot, never per state).

Split by world so each artist owns whole places and models: A = shots 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13 (37 NEW items); B = shots 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 42 (36 NEW items); C = shots 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, end (26 NEW items).

## Shared models (one owner; the others import read-only and ask the owner for changes)

| Model | Owner | File | Used by |
|---|---|---|---|
| Hero (ball head, tuft, pencil, teal hoodie, mustard drawstrings, joggers): turnaround, faces, mouths, hood stages | A | `build/genius_cast.py` | A 1-13, B 14-27 (+ tiny hero 17, clones 26), C 28-41 |
| Cat (ginger-and-white shorthair): sit, loaf, walk, leap, curl, chatter, slow blink, any view | A | `build/genius_cast.py` | A 1-13, B 17, 18, 20, 23, 24, 42, C 30, 33, 37 (B and C wait for A's sheet) |
| Bedroom set (desk, window + alley + neighbour's window, bed, chair, drawers, door, sofa corner) as a 3D layout any camera can see | A | `build/genius_cast.py` (`Bedroom` with time of day: night-lamp, morning, overcast, night-bulbs, dusk, blue hour) | A (day), B (mess floor 14-16, night 18-27, 42), C (28-29 night window, 30, 33, 38-41) |
| 5-bulb fairy-light string (states: lit 0-5, sock on 2, flicker 4, charge level of 5) | A | `build/genius_cast.py` (`bulbs(n, sock, flicker, charge)`) | A 4, 9, 10; B 18, 20, 23, 24, 26, 27, 42; C 30, 33, 38, 39 |
| Source tag plate (cream text, dark rounded plate, cap 38 px, x 80 y 236) | A | `build/genius_cast.py` (`source_tag(c, text, p)`) | A 6-8; B 14-15, 21-22; C 34-36 |
| Clothes-chair mountain | A (12) | `build/genius_cast.py` | B 42 (at night, from the seat) |
| Owl (tawny, all views and head yaws) | B | `build/cast_B.py` | B 21, 22, 42 |
| Party room, four friends | C | `build/cast_C.py` | C only |

## Batch A: Artist A - the hero, the cat and the bedroom by day (hook at the desk, #5, #4 to the papers); OWNS build/genius_cast.py (hero, cat, bedroom layout, bulbs, tag plate)

**Sets:** the bedroom built ONCE as a 3D layout in genius_cast.py (A owns it): desk + lamp under the window, the window, the alley and the neighbour's window opposite (5), the bed and the bed wall with the bulb string, the chest of drawers with the heaped drawer (6-8), the chair -> clothes mountain (12), the floor buried in mess top-down with the hero-shaped clean patch (11). Times of day: night-lamp (1-3), morning (4-9), overcast (10-13).

**Cast and props to build:** OWNER of the hero and the cat (genius_cast.py: turnaround sheets FIRST so B and C can start) and of the bedroom layout, the bulb string, the clothes mountain and the source-tag plate; plus the neighbour (rust jumper, glasses, towel, toothbrush, curtain), the pigeon, the pen, keys, laundry basket, sock on the wire, the speech bubble with a key icon.

### Shot 1  (1.82 s, frames 0-108)  LOW THREE-QUARTER across the desk top: the genius asleep in his notes, the cat behind him at work

- **Idea:** 'Five weird habits' over a boy face-down asleep on his maths notes, while behind his head the cat pushes his pen to the desk edge, staring straight at us.
- **Who / view:** The hero from desk height, three-quarter front-left: his ball head lies on its right cheek on a sheet of maths, mouth squashed open, eyes shut, the hair tuft up, the pencil behind his ear pointing at the ceiling; one ball hand lies limp by his face, the other arm hangs off the desk edge. The desk top runs from the lens into depth (papers foreshortened). Behind his head, the cat sits on the desk, three-quarter front, head square to the lens, one front paw raised and resting on a yellow pen at the desk edge, the near paw bigger.
- **Place:** bedroom (desk, night). **Size / angle:** close: his head and shoulders 600 px wide, front right; the cat behind, 330 px wide; low (lens at desk height, looking slightly up).
- **Bands:** top: The desk lamp's amber glow behind and above his head (x 760, y 330), the dark window and the bulb string unlit above (y 210-420). | middle: His head x 680, y 760 (430 px), the cat x 330, y 620 (330 px wide), the pen at x 230, y 820 on the desk edge. | bottom: The desk front edge and papers spilling over it (y 1000-1290), his hanging sleeve at the bottom right (y 1100-1600, under the band only as cloth); band holds papers only.
- **Faces:** hero: asleep, mouth squashed open; cat: flat stare at the lens (look to camera #1).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the desk lamp behind and above his head (x 760, y 330): amber glow, rim on the tuft, the cat and the papers; cold blue fill from the dark window
- **Colour:** NIGHT AT THE DESK: deep blue room, one warm amber desk lamp behind his head (the source behind), papers glowing cream; the cat lit from the lamp side. (bake mood `gh_desk_night`)
- **Big poses (own drawings):** hero face-down on the desk, three-quarter front-left, from desk height; cat on the desk pushing a pen, square to the lens
- **Drawings:** NEW hero face-down asleep on the desk (desk-height three-quarter front-left); NEW cat sitting on the desk, paw on a pen, staring at the lens: 3 nudge drawings; NEW bedroom desk at night from desk height: lamp, papers, window, unlit bulb string; NEW pen (rolling, tipping, falling: 4 drawings)
- **Actors at the cut:** hero = facedown_desk_34L; cat = pen_push_1; pen = on_edge
- **Swap drawings on beats:** cat -> pen_push_2 (f48); cat -> pen_push_3 (f78)
- **Clear of band:** Hero head y 545-975; cat y 450-790; pen y 800-840; band holds papers.

### Shot 2  (1.32 s, frames 109-187)  DESK-LEVEL PROFILE extreme close: his squashed cheek, and a paw coming down from the top

- **Idea:** Pen gone, the cat now rests one paw on top of his head, deciding whether he goes off the desk next.
- **Who / view:** His ball head in left profile lying on the desk, the cheek flattened into the maths sheet (a soft bulge where it presses), mouth open with a drool line onto the paper, closed eye with lashes, the tuft and the pencil behind the ear at the top; the maths sheet foreshortened toward the lens with the equations sliding into soft focus. The cat's front leg and round paw come down from the top edge and settle on the crown of his head; the paw's pads face down, fur along the leg.
- **Place:** bedroom (desk, night). **Size / angle:** extreme close: his head 760 px wide, cut by the right edge on purpose at the back of the skull; eye level with the desk top (lens on the desk).
- **Bands:** top: The cat's foreleg from the top edge (x 420-560, y 0-430), lamp glow behind (x 900, y 300). | middle: His head profile x 560, y 760 (760 px), drool line to the paper at y 1010. | bottom: The maths sheet and desk top running to the lens (y 1050-1920), soft; band holds paper and equations only.
- **Faces:** hero: asleep, squashed; cat: (paw only).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind the paw at the top right: rim on the foreleg fur and the profile, warm glow on the paper
- **Colour:** NIGHT AT THE DESK: deep blue room, one warm amber desk lamp behind his head (the source behind), papers glowing cream; the cat lit from the lamp side. (bake mood `gh_desk_night`)
- **Big poses (own drawings):** hero profile, cheek squashed on the desk
- **Drawings:** NEW hero left profile, cheek squashed on the desk, drool (extreme close); NEW cat foreleg and round paw from the top edge (landing drawing); REUSE desk + maths sheet from 1 at desk level
- **Actors at the cut:** hero = profile_squash_desk; cat_paw = above_frame
- **Swap drawings on beats:** cat_paw -> on_head (f149)
- **Clear of band:** Paw y 0-470; head y 380-1140 (the drool line ends y 1010); band holds paper.

### Shot 3  (1.02 s, frames 188-248)  LOW THREE-QUARTER FRONT, tight: the 'genius' lifts his head

- **Idea:** On 'genius' he lifts his head, half-awake, with the sheet of maths stuck to his cheek; the cat sits beside him, unimpressed.
- **Who / view:** The hero raised on one elbow from a low three-quarter right: chin and jaw underside visible, the paper stuck flat on his left cheek and hanging off it (one corner peeling), eyes half-open and uneven, mouth slack, the tuft flattened on one side; one ball hand propping the jaw. The cat sits on the desk at his left, three-quarter front, looking at him with half-lids.
- **Place:** bedroom (desk, night). **Size / angle:** close: head and shoulders 640 px wide, centre-right; low (lens just under the desk edge).
- **Bands:** top: The lamp behind his head (x 640, y 300): glow, a hot rim on the tuft and the hanging paper. | middle: His face x 610, y 720 (430 px) with the paper; the cat x 290, y 760 (300 px). | bottom: Desk edge and his elbow on it (y 1020-1280); band holds desk front.
- **Faces:** hero: groggy half-lids; cat: unimpressed half-lids.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp straight behind his head: hot rim on the hanging paper and the tuft, glow; the cat rimmed
- **Colour:** NIGHT AT THE DESK: deep blue room, one warm amber desk lamp behind his head (the source behind), papers glowing cream; the cat lit from the lamp side. (bake mood `gh_desk_night`)
- **Big poses (own drawings):** hero raised on one elbow, paper stuck to the cheek, low three-quarter right; cat sitting on the desk, half-lids
- **Drawings:** NEW hero lifting from the desk, paper on the cheek (low three-quarter right); NEW cat sitting on the desk, half-lids; NEW hanging maths sheet (2 swing drawings)
- **Actors at the cut:** hero = lift_paper_cheek; cat = sit_desk_halflids
- **Clear of band:** Head y 500-940; cat y 600-930; band holds desk.

### Shot 4  (2.80 s, frames 249-416)  PROFILE, MEDIUM, the bulb string above: the professor of one

- **Idea:** Bulb 1 snaps on; he paces in profile lecturing his own raised ball hand, and the cat on the bed gives him a long side-eye.
- **Who / view:** The hero in right profile from the waist up, mid-stride toward screen left, one ball hand raised at shoulder height in front of his face like a lecturer, mouth open mid-word, brows up; the pencil behind the ear and the tuft on top; the hoodie's drawstrings swing. Above, the 5-bulb fairy-light string across the wall in a gentle sag (y 260-330), bulb 1 at the left end. In the left foreground, the cat lies on the duvet in a loaf, three-quarter front, its head turned toward him.
- **Place:** bedroom (the bed wall, morning). **Size / angle:** medium: hero waist-up 520 px wide, right of centre; cat lying on the bed in the foreground left, 330 px wide; eye level.
- **Bands:** top: The 5-bulb string across the wall (y 260-330), bulb 1 at x 180. | middle: His head x 660, y 620 (400 px), raised ball hand x 470, y 640. | bottom: The cat on the duvet (x 300, y 1080, 330 px wide), the bed edge; band holds duvet only.
- **Faces:** hero: earnest lecturer; cat: flat side-eye.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; morning sun through the window behind him (frame left): gold rim on his profile and the hand, haze, soft blue fill; bulb 1's own warm pool
- **Colour:** MORNING: pale gold sun through the window behind him, soft blue shadows, the teal hoodie the strongest colour; the neighbour's window cooler grey-blue (5); 9 a warm peach wall. (bake mood `gh_room_morning`)
- **Big poses (own drawings):** hero walking in right profile, ball hand raised, lecturing
- **Drawings:** NEW hero right-profile pacing, ball hand raised (walk 4 drawings on twos, mouth talk set); NEW cat loaf on the bed, three-quarter front (eyes ahead / side-eye); NEW 5-bulb fairy-light string (states: 0-5 lit, sock on 2, flicker, charge level 0-1); NEW bedroom bed wall, morning
- **Actors at the cut:** hero = pace_lecture_profile; cat = loaf_bed_34; bulbs = lit_0
- **Swap drawings on beats:** bulbs -> lit_1 (f264); cat -> loaf_sideeye (f350)
- **Clear of band:** Bulbs y 260-330; his face y 420-820; hand y 560-720; cat y 920-1240; band holds duvet.

### Shot 5  (1.55 s, frames 417-509)  OVER HIS SHOULDER, out of the window, across the alley to the neighbour's window

- **Idea:** 'People' is the neighbour across the alley, caught mid-toothbrush: he stops, stares at the man talking to himself, and draws the curtain.
- **Who / view:** The hero from behind his right shoulder, three-quarter rear: his cheek line, the right ear WITH THE PENCIL behind it, the tuft, the teal hood bunched at the neck, his mouth corner moving (still talking); not a blank back of head. Through his window and across a narrow alley, the neighbour framed in his own window chest-up, three-quarter front, toothbrush in his mouth, a towel on the shoulder, foam at the lips; his curtain bunched at the right.
- **Place:** bedroom window -> the alley -> the neighbour's window. **Size / angle:** over-shoulder: hero's head and shoulder bottom left (cut by the frame on purpose); the neighbour chest-up in his window, 300 px wide; eye level.
- **Bands:** top: The neighbour's window y 380-820 (x 420-900): him chest-up, toothbrush, curtain. | middle: The alley gap, a drainpipe, the window frames; morning sun behind the neighbour's building edge. | bottom: The hero's head and shoulder bottom left (head centre x 260, y 1120, 440 px; cut by the left edge at the shoulder only); band holds his shoulder and hood.
- **Faces:** neighbour: brushing -> frozen stare -> flat; hero: talking, unaware.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the sun behind the neighbour's building edge: rim on the neighbour and the window frames, haze in the alley; the hero's cheek rimmed
- **Colour:** MORNING: pale gold sun through the window behind him, soft blue shadows, the teal hoodie the strongest colour; the neighbour's window cooler grey-blue (5); 9 a warm peach wall. (bake mood `gh_room_morning`)
- **Big poses (own drawings):** hero three-quarter rear over the shoulder (cheek, ear, pencil); neighbour in his window brushing, frozen, drawing the curtain
- **Drawings:** NEW hero three-quarter rear from his right shoulder (cheek, ear with pencil, tuft; mouth corner talk); NEW neighbour chest-up in his window: brushing 2, frozen stare, curtain draw 3; NEW the alley and the neighbour's window, morning, from the hero's window
- **Actors at the cut:** hero = ots_rear34_talking; neighbour = brushing
- **Swap drawings on beats:** neighbour -> frozen_stare (f459); neighbour -> curtain_draw (f485)
- **Clear of band:** Neighbour y 380-820; hero head y 900-1340 is the near shape: ITS FACE PART (cheek, ear, pencil) at y 940-1200 is above the band; the band holds only hood and shoulder.

### Shot 6  (1.87 s, frames 510-621)  HIGH THREE-QUARTER over the heaped drawer

- **Idea:** 'But studies show': kneeling at a heaped drawer he says the word out loud, and a picture-only bubble shows a key.
- **Who / view:** Seen from above and in front, three-quarter: the top of his head and the tuft foreshortened, his face tilted down to an overflowing open drawer (cables, socks, receipts, a torch), mouth open saying a word, one ball hand raised as if conducting; his knees out of frame. The drawer front in the near foreground, contents spilling over the edge.
- **Place:** bedroom (the chest of drawers, morning). **Size / angle:** medium: hero chest-up 560 px wide, the open drawer at the bottom; high (lens above the drawers, looking down 35 degrees).
- **Bands:** top: The source tag 'Lupyan & Swingley, 2012' at y 236 (slides in on 'show'); the speech bubble with only a KEY icon (x 640, y 420, 300 px) on 'talking'. | middle: His face x 520, y 760 (420 px), looking down; window light behind him from the top right. | bottom: The drawer heap (y 1000-1290) spilling toward the lens; band holds drawer front wood.
- **Faces:** hero: concentrating, saying it out loud.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; window light behind him from the top right: rim on the tuft, haze over the heap
- **Colour:** MORNING: pale gold sun through the window behind him, soft blue shadows, the teal hoodie the strongest colour; the neighbour's window cooler grey-blue (5); 9 a warm peach wall. (bake mood `gh_room_morning`)
- **Overlays:** source_tag 'Lupyan & Swingley, 2012'; speech_bubble_icon 'key'
- **Big poses (own drawings):** hero kneeling at the drawer, from above three-quarter
- **Drawings:** NEW hero kneeling at a heaped drawer, high three-quarter front-left (mouth talk); NEW chest of drawers with an overflowing open drawer (from above); NEW speech bubble with a key icon (no text); NEW source tag plate (shared, A owns)
- **Actors at the cut:** hero = kneel_drawer_high34
- **Clear of band:** Tag y 210-270; bubble y 270-570; face y 550-970; heap y 1000-1290; band drawer front.

### Shot 7  (1.45 s, frames 622-708)  EYE LEVEL from behind the heap: his arm goes in to the elbow; the cat at the window beyond

- **Idea:** He plunges his arm into the heap to the elbow, eyes narrowed in focus, while behind him the cat chatters its jaw at a pigeon on the sill.
- **Who / view:** The hero from the drawer side, three-quarter front-right: his left arm sunk into the heap up to the elbow (the sleeve bunched at the heap's surface, no hand visible), face close to the heap, eyes narrowed, tongue at the mouth corner. Behind him the window: the cat on the sill in right profile, sitting tall, jaw open in a chatter, ears forward; outside on the ledge, a pigeon in profile, unbothered.
- **Place:** bedroom (drawers, window behind). **Size / angle:** medium: hero chest-up 600 px wide, left of centre; the cat on the sill behind right, 300 px wide; eye level (lens at the drawer's height, inside the heap's edge).
- **Bands:** top: The source tag (y 236, carried); the window with the cat and pigeon (y 300-760, x 560-960). | middle: His face x 380, y 720 (400 px), arm into the heap at x 520, y 1000. | bottom: Heap of cables, socks and receipts in the near foreground (y 950-1290, the near items bigger, cut by the bottom edge); band holds heap.
- **Faces:** hero: focused squint; cat: chattering at the pigeon; pigeon: blank.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the window behind the cat: the cat and the pigeon in rim light, glow; the hero lit from the front-left fill
- **Colour:** MORNING: pale gold sun through the window behind him, soft blue shadows, the teal hoodie the strongest colour; the neighbour's window cooler grey-blue (5); 9 a warm peach wall. (bake mood `gh_room_morning`)
- **Overlays:** source_tag 'Lupyan & Swingley, 2012'
- **Big poses (own drawings):** hero arm sunk to the elbow in the heap, three-quarter front-right
- **Drawings:** NEW hero arm-in-heap, three-quarter front-right (normal / squint); NEW cat on the window sill, right profile, jaw chatter 2 drawings; NEW pigeon on the outside ledge, profile (bob 2); REUSE drawers + heap from 6, seen from the side at eye level
- **Actors at the cut:** hero = arm_in_heap; cat = sill_chatter; pigeon = ledge_profile
- **Swap drawings on beats:** hero -> arm_in_heap_squint (f662)
- **Clear of band:** Tag y 210-270; cat y 300-640; face y 520-920; heap y 950-1290; band heap.

### Shot 8  (1.47 s, frames 709-796)  LOW INSERT from inside the heap: the ball hand bursts up with the keys

- **Idea:** First try: his ball hand bursts up out of the heap holding the keys, and his face behind is pure smug.
- **Who / view:** From inside the heap looking up: socks and a cable in the near foreground framing the bottom; his ball hand foreshortened toward the lens with a ring of three keys hanging from it (the keys hang through the ball's grip, no digits); behind, his face from below three-quarter front, chin underside visible, eyebrows up, a smug closed-mouth smile, the window light behind his head.
- **Place:** bedroom (the heap). **Size / angle:** insert: ball hand and keys 320 px in the middle band; his face 460 px behind; low (lens in the heap, looking up).
- **Bands:** top: Window glow behind his head (the source), the tag (y 236, carried). | middle: The keys and ball hand x 520, y 640; his face x 600, y 860 (460 px). | bottom: Heap foreground (y 1060-1290, near socks bigger); band holds heap.
- **Faces:** hero: smug.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the window behind his head: glow, rim on the keys and the ball hand
- **Colour:** MORNING: pale gold sun through the window behind him, soft blue shadows, the teal hoodie the strongest colour; the neighbour's window cooler grey-blue (5); 9 a warm peach wall. (bake mood `gh_room_morning`)
- **Overlays:** source_tag 'Lupyan & Swingley, 2012'
- **Big poses (own drawings):** hero ball hand up with keys from below, smug face behind
- **Drawings:** NEW hero from below: reaching (before) and ball hand up with keys, smug (after); NEW key ring (3 swing drawings); REUSE heap items, seen from inside
- **Actors at the cut:** hero = reach_heap_low
- **Swap drawings on beats:** hero -> keys_up_smug (f746)
- **Clear of band:** Tag y 210-270; keys y 500-780; face y 630-1090; heap y 1060-1290; band heap.

### Shot 9  (2.95 s, frames 797-973)  MIRRORED TWO-SHOT, waist-up, each in three-quarter toward the centre line

- **Idea:** 'You're not crazy': one of him, relaxed; on 'thinking' a second him slides in from the left edge, and on 'stereo' they point at each other while the cat watches left, right.
- **Who / view:** Hero A (the original) on the right, waist-up, three-quarter toward the centre, relaxed, one ball hand in the hoodie pocket. Hero B enters from the left edge as A's exact mirror (same tuft, same pencil on the OTHER ear because mirrored), near shoulders overlapping at x 540 so they share one space. On 'stereo' both raise the near arm straight, ball hands nearly touching in the middle, brows up, mouths open: a V of two arms. Low between them, the cat sits on the bed end, three-quarter front, head turning to A, then B.
- **Place:** bedroom (the warm bed wall). **Size / angle:** medium: two heroes, each 520 px wide, overlapping at the centre line; the cat low between them, 280 px; low (slightly: lens at chest height).
- **Bands:** top: The bulb string with bulb 1 lit (y 260-330) across both heads. | middle: Faces at y 620 (x 330 and x 750, 380 px each); the two ball hands meeting at x 540, y 820. | bottom: The cat on the bed end (x 540, y 1080, 280 px); band holds duvet.
- **Faces:** A: easy smile -> accusing; B: accusing; cat: tennis spectator.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; warm bed-wall light with the window behind both heads at the top: rims on the two tufts, haze
- **Colour:** MORNING: pale gold sun through the window behind him, soft blue shadows, the teal hoodie the strongest colour; the neighbour's window cooler grey-blue (5); 9 a warm peach wall. (bake mood `gh_room_morning`)
- **Big poses (own drawings):** hero waist-up three-quarter, hand in pocket; hero pointing pose (one drawing, mirrored for B); cat sitting, head left / front / right
- **Drawings:** NEW hero waist-up three-quarter toward centre: idle, pointing (mirrored for the double); NEW cat sitting on the bed end: head left 3/4, front, right 3/4; REUSE bed wall + bulb string (bulb 1 lit)
- **Actors at the cut:** hero = easy_pocket_34; hero_b = offscreen_left; cat = sit_bed_front34
- **Swap drawings on beats:** hero_b -> mirror_idle (f869); hero -> point_mirror (f906); hero_b -> point_mirror (f906); cat -> tennis_heads (f906)
- **Clear of band:** Bulbs y 260-330; faces y 430-810; arms y 760-880; cat y 950-1240; band duvet.

### Shot 10  (1.00 s, frames 974-1033)  LOW ALONG THE WIRE: bulb 2 with a sock hanging over it

- **Idea:** Bulb 2 snaps on and glows orange through a sock that hangs over it: the mess has reached the lights.
- **Who / view:** The fairy-light string seen from below and along its length: bulb 1 lit warm in the near left (big, soft), bulb 2 in the middle under a grey striped sock that hangs over the wire, bulbs 3-5 small and dark into depth toward the far wall; the wall's pin and the wire's sag foreshortened; a hoodie sleeve and a T-shirt also hang off the wire further along.
- **Place:** bedroom (the bulb string, overcast). **Size / angle:** insert: bulb 2 and the sock 360 px, the string running into depth; low (lens under the string, looking up along the wire).
- **Bands:** top: The ceiling corner and the overcast window glow behind the far end of the string (the source behind, top right). | middle: Bulb 2 and the sock x 560, y 700 (360 px); bulb 1 x 220, y 560. | bottom: The wall falling away, a poster corner, the top of the clothes chair pile at the bottom right (y 1100-1290); band holds wall.
- **Faces:** none.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the overcast window behind the far end of the string: cool glow; the sock glowing orange from bulb 2 inside it
- **Colour:** OVERCAST AFTERNOON MESS: grey-green light, clothes in muted rust, mustard and plum; the window behind the clothes mountain as a cool rim (12); 17 the INSIDE OF HIS HEAD: pale mint and cream, evenly lit, the cleanest frame of the video. (bake mood `gh_mess_overcast`)
- **Drawings:** NEW bulb string seen low along the wire (insert), with a sock over bulb 2 and clothes on the wire; REUSE bulb string states
- **Actors at the cut:** bulbs = lit_1_sock_on_2
- **Swap drawings on beats:** bulbs -> lit_2_sock (f989)
- **Clear of band:** Bulbs y 520-860; band holds wall.

### Shot 11  (2.12 s, frames 1034-1160)  TOP-DOWN over the floor: the only clean patch is shaped like him

- **Idea:** Straight down on a room buried in stuff: he lies starfished on the one clean patch of floor, which is exactly his shape; the cat's head pops up out of the laundry basket.
- **Who / view:** From directly above: the hero on his back, arms and legs out in a starfish, face up with flat eyes at the ceiling, the tuft and the pencil visible from above; around him the floor is buried edge to edge in clothes, books, mugs, a pizza box and papers, and the clean floorboards show only in a crisp halo exactly his outline (a 20 px clean margin). A round laundry basket at the upper right, full; on 'mess' the cat's head and front paws pop up out of it, looking down at him.
- **Place:** bedroom (the floor, overcast). **Size / angle:** full figure top-down: hero 560 px wide (arms and legs out), centre; top-down (straight down).
- **Bands:** top: The laundry basket (x 800, y 380, 280 px) with the cat inside; the bed's foot at the top edge. | middle: The hero starfished x 540, y 820 (head at y 560, 300 px). | bottom: Mess running to the bottom edge (y 1100-1920), his feet at y 1150; band holds clothes and books only.
- **Faces:** hero: flat stare at the ceiling; cat: curious.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; soft overcast skylight from the window side (top of frame, behind the basket): long soft shadows, haze over the mess
- **Colour:** OVERCAST AFTERNOON MESS: grey-green light, clothes in muted rust, mustard and plum; the window behind the clothes mountain as a cool rim (12); 17 the INSIDE OF HIS HEAD: pale mint and cream, evenly lit, the cleanest frame of the video. (bake mood `gh_mess_overcast`)
- **Big poses (own drawings):** hero starfished on his back, from directly above; cat peeking from a laundry basket, from above
- **Drawings:** NEW hero starfished, top-down; NEW bedroom floor buried in mess, top-down, with a hero-shaped clean patch; NEW cat in a laundry basket from above (hidden / peeking)
- **Actors at the cut:** hero = starfish_top; cat = basket_hidden
- **Swap drawings on beats:** cat -> basket_peek (f1095)
- **Clear of band:** Basket y 240-520; hero y 410-1180 (his feet end y 1180); band holds clothes.

### Shot 12  (1.23 s, frames 1161-1234)  WORM'S-EYE up the clothes mountain, tilting up to the summit

- **Idea:** The chair is a clothes mountain taller than him; at the summit the cat sits in a proud loaf, backlit by the window like a conqueror.
- **Who / view:** From the floor at the chair's legs looking straight up: the chair legs and seat edge at the bottom, then a tower of hoodies, jeans, towels and a duvet piled up and up, foreshortened, narrowing toward the top; at the summit the cat sits upright in a proud loaf, three-quarter front, chin up, chest out, rim-lit by the bright window behind it; a single sock hangs off the summit like a flag. The hero's own head enters bottom left, small, looking up at it (three-quarter rear-left, cheek and pencil visible).
- **Place:** bedroom (THE chair by the window, overcast). **Size / angle:** full height: the pile fills the frame bottom to y 380; the cat at the summit 300 px; worm's-eye (lens on the floor, looking up).
- **Bands:** top: The cat at the summit (x 560, y 420, 300 px) against the window glow (the source behind), rays. | middle: The pile tower (y 560-1100). | bottom: Chair legs and seat (y 1100-1290); the hero's head bottom left (centre x 180, y 1200, 220 px: only cheek/ear/pencil above the band); band holds chair legs.
- **Faces:** cat: proud, chin up; hero: awed.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the bright window directly behind the cat on the summit: glow, rays, a hot rim on the loaf (mock-epic)
- **Colour:** OVERCAST AFTERNOON MESS: grey-green light, clothes in muted rust, mustard and plum; the window behind the clothes mountain as a cool rim (12); 17 the INSIDE OF HIS HEAD: pale mint and cream, evenly lit, the cleanest frame of the video. (bake mood `gh_mess_overcast`)
- **Big poses (own drawings):** cat summit loaf, chin up, three-quarter front from far below; hero small at the bottom, looking up, three-quarter rear-left
- **Drawings:** NEW clothes-chair mountain from the floor (worm's-eye), sock flag; NEW cat summit loaf from below, rim-lit; NEW hero head small from below-behind, looking up
- **Actors at the cut:** cat = summit_loaf_proud; hero = small_lookup_rear34
- **Clear of band:** Cat y 270-570; pile y 560-1100; hero head y 1090-1290 (face part y 1100-1270, eye at y 1180); band chair legs.

### Shot 13  (1.72 s, frames 1235-1337)  OVER HIS SHOULDER at the desk: the cat sweeps the papers off, looking at him

- **Idea:** On the desk the cat paws one sheet off, then three, then the whole stack, holding eye contact with him the whole time.
- **Who / view:** The desk at eye height: the cat sits on it three-quarter front, one forepaw out over a stack of papers, its eyes fixed on him; sheets in the air below the desk edge. The hero's head and shoulder bottom right, three-quarter rear: cheek line, the right ear with the pencil, the tuft; the hood at the neck.
- **Place:** bedroom (the desk, overcast). **Size / angle:** over-shoulder: the cat on the desk 360 px, middle; his head near bottom right; eye level.
- **Bands:** top: The window behind the desk (the source), lamp; papers stacked high (y 400-640). | middle: The cat x 480, y 720 (360 px wide), the paw on the stack. | bottom: Falling sheets (y 900-1260) and his head bottom right (centre x 820, y 1180, 380 px; face part y 1030-1270); band holds his hood and sheets on the floor.
- **Faces:** cat: calm eye contact; hero: blank acceptance (seen in the cheek and brow).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the window behind the desk: rim on the cat and the falling sheets, haze
- **Colour:** OVERCAST AFTERNOON MESS: grey-green light, clothes in muted rust, mustard and plum; the window behind the clothes mountain as a cool rim (12); 17 the INSIDE OF HIS HEAD: pale mint and cream, evenly lit, the cleanest frame of the video. (bake mood `gh_mess_overcast`)
- **Big poses (own drawings):** cat on the desk swiping papers, three-quarter front (3 swipe drawings)
- **Drawings:** NEW cat on the desk: paw ready, swipe 1, 2, 3; NEW falling sheets (3 drawings) and the stack avalanche; NEW hero three-quarter rear-right at the desk (cheek, ear with pencil); REUSE desk by day
- **Actors at the cut:** cat = desk_paw_ready; hero = ots_rear34_desk
- **Swap drawings on beats:** cat -> swipe_1 (f1250); cat -> swipe_2 (f1262); cat -> swipe_3 (f1281)
- **Clear of band:** Cat y 540-900; papers y 380-1260; his face part y 1030-1270 above the band; band holds hood and floor sheets.

## Batch B: Artist B - the mess floor and the head (14-17), the night (#3, #2 to the flop), the owl, the payoff 42

**Sets:** from A's layout: the mess floor and heap 'dunes' at eye level and from high (14-16), the bedroom at NIGHT (bed from the foot high and low 18/20, the door to the hall 23, the bed 24-27 incl. the high ring 26 and mattress level 27, the window from the outside ledge 21 and edge-on two-sided 22, the clothes chair from the seat 42); its own: the head-room (17, matched to 16's ear circle - both B's now), the apartment block from the alley (19).

**Cast and props to build:** the owl (cast_B.py: all views, nod, head yaws 45/90/135/170); the ten clone endings + the teal-hoodie skeleton; the tiny hero and tiny cat; the sketch pad and page stack; phone (back and edge-on only) and buzz lines; the time card '1:07 AM'; the solved puzzle page; window glass and reflections; the apartment block.

### Shot 14  (2.25 s, frames 1338-1472)  EYE-LEVEL PROFILE in the heap: sketching fast

- **Idea:** He sits deep in the heap sketching fast on a pad on his knees; a sock slides off the pile onto the pad and he flicks it away without looking.
- **Who / view:** The hero in left profile sitting cross-legged sunk to the chest in clothes, head down over a sketch pad on his knees, the pencil from behind his ear now in his ball hand (the ear empty for this shot: say so), the other ball hand holding the pad; fast scribble lines and a lightbulb doodle on the pad; heaps behind him rising like dunes; on 'messy' a sock slides off the heap onto the pad and his elbow knocks it away, eyes never leaving the drawing.
- **Place:** bedroom (the floor in the mess). **Size / angle:** medium: hero chest-up 560 px wide, left of centre, the pad at the right; eye level (lens at his seated head height).
- **Bands:** top: The source tag 'Vohs et al., 2013' (y 236, slides in on 'found'); heaps against the window glow (the source behind, top left). | middle: His head x 380, y 700 (400 px), the pad x 640, y 900. | bottom: The heap he sits in (y 1000-1290), the near socks cut by the bottom edge; band holds heap.
- **Faces:** hero: absorbed.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the overcast window behind the heaps (top left): rim on his profile and the pad
- **Colour:** OVERCAST AFTERNOON MESS: grey-green light, clothes in muted rust, mustard and plum; the window behind the clothes mountain as a cool rim (12); 17 the INSIDE OF HIS HEAD: pale mint and cream, evenly lit, the cleanest frame of the video. (bake mood `gh_mess_overcast`)
- **Overlays:** source_tag 'Vohs et al., 2013'
- **Big poses (own drawings):** hero sitting in the heap sketching, left profile
- **Drawings:** NEW hero sitting deep in the heap, left profile, sketching (scribble 2, flick 1); pencil in hand, ear empty; NEW heap 'dunes' from eye level, overcast; NEW sketch pad with scribbles and a bulb doodle
- **Actors at the cut:** hero = sketch_profile; sock = on_pile
- **Swap drawings on beats:** hero -> sketch_flick (f1425)
- **Clear of band:** Tag y 210-270; face y 500-900; pad y 820-1000; band heap.

### Shot 15  (2.22 s, frames 1473-1605)  HIGH THREE-QUARTER REAR over his shoulder: the finished pages stack up beside him

- **Idea:** From above his shoulder: the finished pages pile up beside him into a stack taller than his head.
- **Who / view:** From above and behind his right shoulder: the crown and tuft foreshortened, his right ear and cheek, the pad on his knees with a drawing, the ball hand with the pencil moving; beside him a stack of finished sheets rising from the heap, foreshortened toward us at the top; the floor mess around fanned out below.
- **Place:** bedroom (the floor in the mess). **Size / angle:** medium: hero's head and shoulders 520 px, lower left; the page stack right; high (lens above and behind his right shoulder).
- **Bands:** top: The tag (carried, y 236); the top of the page stack (y 330-600). | middle: His head x 380, y 760 (360 px), the pad below; the stack x 760, y 600-1050. | bottom: Mess below (y 1050-1290); band holds mess.
- **Faces:** hero: absorbed, tiny smile (cheek).
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the window behind the page stack: rim on the stack edges and his crown
- **Colour:** OVERCAST AFTERNOON MESS: grey-green light, clothes in muted rust, mustard and plum; the window behind the clothes mountain as a cool rim (12); 17 the INSIDE OF HIS HEAD: pale mint and cream, evenly lit, the cleanest frame of the video. (bake mood `gh_mess_overcast`)
- **Overlays:** source_tag 'Vohs et al., 2013'
- **Big poses (own drawings):** hero sketching seen high from behind the right shoulder
- **Drawings:** NEW hero high three-quarter rear-right, sketching; NEW page stack (mid, tall); REUSE heap from 14, seen from above
- **Actors at the cut:** hero = sketch_high_rear34; stack = mid
- **Swap drawings on beats:** stack -> tall (f1524)
- **Clear of band:** Tag y 210-270; head y 580-940; stack y 330-1050; band mess.

### Shot 16  (1.77 s, frames 1606-1711)  CLOSE THREE-QUARTER on his face in the chaos, then the push into the ear

- **Idea:** 'Chaos outside': his calm face framed by flying mess; on 'ideas' the camera pushes into his ear until it goes dark.
- **Who / view:** His head close, three-quarter front-left so the right ear and the pencil behind it face the lens; calm face, eyes half-down in thought; around him the mess in motion: a T-shirt draped on his shoulder, a sock on the tuft, a mug, papers sliding off a heap behind.
- **Place:** bedroom (the mess). **Size / angle:** close: his head 500 px, ear at x 700, y 740; eye level.
- **Bands:** top: Heaps behind and the window glow (the source behind his head, top right). | middle: His face x 520, y 720 (500 px), ear x 700, y 740. | bottom: His shoulders and the T-shirt (y 1000-1290); band holds hoodie.
- **Faces:** hero: calm, thoughtful.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the window glow behind his head (top right): rim on the ear, haze in the flying mess
- **Colour:** OVERCAST AFTERNOON MESS: grey-green light, clothes in muted rust, mustard and plum; the window behind the clothes mountain as a cool rim (12); 17 the INSIDE OF HIS HEAD: pale mint and cream, evenly lit, the cleanest frame of the video. (bake mood `gh_mess_overcast`)
- **Drawings:** NEW hero close three-quarter front-left, ear toward the lens (a clean ear shape that goes dark inside); REUSE mess dressing
- **Actors at the cut:** hero = calm_34_ear
- **Clear of band:** Face y 470-970; band holds hoodie.

### Shot 17  (1.18 s, frames 1712-1782)  WIDE, SLIGHTLY HIGH, the dollhouse view of the tidy room inside his head

- **Idea:** Inside his head it is spotless: labelled shelves, one desk, a tiny calm him writing, and a tiny cat in a perfect loaf.
- **Who / view:** A pale mint-and-cream room seen slightly from above, built inside a round space: a round window at the top (the inside of the ear, matching 16's circle) lets light in; shelves of identical labelled boxes and ordered files along curved walls; in the middle one clean desk where a tiny hero (same teal hoodie, tuft, pencil) writes calmly, three-quarter front; beside the desk a tiny cat in a perfect loaf, side view; a potted plant; floor spotless.
- **Place:** headroom (inside his head). **Size / angle:** wide: the tiny hero 260 px wide at the desk, the room around him; high (slightly, a dollhouse view).
- **Bands:** top: The round window (x 700, y 300, matching the ear circle) pouring soft light (the source behind the room). | middle: Tiny hero x 540, y 820 (260 px), desk, the tiny cat x 380, y 900. | bottom: Spotless floor and a rug (y 1050-1290); band holds floor.
- **Faces:** tiny hero: serene; tiny cat: content.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the round window at the top behind the tiny room: soft even glow, gentle rays, haze
- **Colour:** OVERCAST AFTERNOON MESS: grey-green light, clothes in muted rust, mustard and plum; the window behind the clothes mountain as a cool rim (12); 17 the INSIDE OF HIS HEAD: pale mint and cream, evenly lit, the cleanest frame of the video. (bake mood `gh_headroom`)
- **Big poses (own drawings):** tiny hero writing at a desk, three-quarter front; tiny cat loaf, side
- **Drawings:** NEW the tidy head-room (wide, slightly high, round window); NEW tiny hero writing; NEW tiny cat loaf
- **Actors at the cut:** hero_tiny = write_calm_34; cat_tiny = loaf_side
- **Clear of band:** Window y 180-420; hero y 690-960; band floor.

### Shot 18  (2.55 s, frames 1783-1935)  HIGH from over the bed's foot: wide-eyed in bed, phone glow, the cat's huge pupils

- **Idea:** Bulb 3 snaps on; it's late, the bulbs are the only light, and he and the cat are both wide awake; a time card reads 1:07 AM.
- **Who / view:** From above the foot of the bed: the hero lying on his back, blanket pulled to the chin, head on the pillow foreshortened from above, eyes wide open, the phone held up in a ball hand above his face (its back toward us, edge-on), cold glow on his face; the bulb string on the wall above the headboard, bulbs 1-2 lit. At the bed's foot, the cat sits facing him, seen from behind three-quarter: ears up, the near eye's pupil huge and round.
- **Place:** bedroom (the bed, night). **Size / angle:** medium: his head on the pillow 420 px, blanket to the chin; the cat at the bed's foot 300 px; high (lens above the bed's foot, looking down 40 degrees).
- **Bands:** top: The bulb string above the headboard (y 240-330), the 1:07 AM time card upper right (x 700-960, y 380-470, 80 px clear of the bulbs). | middle: His face x 520, y 700 (420 px), the phone above it; the cat x 520, y 1050 (300 px). | bottom: The blanket and the cat's back (y 1000-1290); band holds blanket.
- **Faces:** hero: wide awake; cat: wide pupils.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lit bulbs on the wall behind his head (warm) + the phone's cold glow on his face; rim on the cat's ears from the bulbs
- **Colour:** NIGHT: deep indigo, the lit bulbs (1-3) the only warm light; 19 the block outside blue-black with one amber window; 21-22 moonlight cold behind the owl, the bulbs warm on his face. (bake mood `gh_night_bulbs`)
- **Overlays:** time_card '1:07 AM'
- **Big poses (own drawings):** hero lying in bed, from above the foot, phone up; cat at the bed's foot from behind three-quarter
- **Drawings:** NEW hero in bed seen from above the foot (eyes wide, phone up, blanket to the chin); NEW cat sitting at the bed's foot, rear three-quarter, huge pupils; NEW bedroom at night lit by the bulbs (warm) and the phone (cold); NEW time card '1:07 AM'
- **Actors at the cut:** hero = bed_awake_high; cat = bedfoot_rear34_pupils; bulbs = lit_2
- **Swap drawings on beats:** bulbs -> lit_3 (f1798)
- **Clear of band:** Bulbs y 240-330; card y 380-470; face y 490-910; cat y 900-1200; band blanket.

### Shot 19  (2.43 s, frames 1936-2081)  LOW WIDE from the alley up the apartment block: one window still lit

- **Idea:** Outside, the whole block's windows go dark one by one until only his is lit; in it, two eyes glint open.
- **Who / view:** The apartment block from the alley floor looking up: brick facade converging toward the night sky, a grid of 12 windows (3 x 4) with sills and a drainpipe; at the start four are still lit; his window (3rd row, middle) glows warm with the bulb string visible inside; on 'finally' his silhouette in the window shows two round eyes that glint open. The neighbour's dark window opposite at the frame's edge (near, big, cut on purpose).
- **Place:** alley (the block at night). **Size / angle:** wide: the block facade fills the frame, 12 windows; his window 180 px; low (lens in the alley looking up).
- **Bands:** top: The night sky with the moon behind the roofline (the source behind, x 300, y 240), glow, rooftop. | middle: The window grid y 400-1150; his window x 540, y 760. | bottom: The alley floor, bins, a sleeping street cat silhouette-free (no other animals); band holds alley wall.
- **Faces:** silhouette eyes only.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon behind the roofline (x 300, y 240): glow, haze down the facade; his window warm
- **Colour:** NIGHT: deep indigo, the lit bulbs (1-3) the only warm light; 19 the block outside blue-black with one amber window; 21-22 moonlight cold behind the owl, the bulbs warm on his face. (bake mood `gh_block_night`)
- **Drawings:** NEW apartment block from the alley at night, 12 windows with lit/dark states, his window with a silhouette (eyes off/on)
- **Actors at the cut:** block = four_lit
- **Swap drawings on beats:** block -> one_lit (f1971); block -> one_lit_eyes (f2050)
- **Clear of band:** Sky y 0-380; windows y 400-1150; band alley wall.

### Shot 20  (0.88 s, frames 2082-2134)  LOW from the bed's foot: he bolts upright; the cat mid-leap across the bed

- **Idea:** He bolts upright, tuft standing, eyes glinting, notebook up; at the same moment the cat flies across the bed in a night zoomie.
- **Who / view:** From the mattress at the bed's foot, low: the hero sitting bolt upright, chest-up, three-quarter front-right, blanket fallen to the waist, hair tuft standing straight, eyes wide with two glints, a notebook held up in both ball hands; behind him the bulbs 1-3 lit. Across the middle of the frame, the cat in full side view mid-leap, body stretched long, all four legs extended, tail straight out, ears back.
- **Place:** bedroom (the bed, night). **Size / angle:** medium: hero chest-up 600 px, upright; the cat mid-air 360 px across the middle; low (lens at mattress height at the bed's foot).
- **Bands:** top: Bulbs 1-3 lit above (y 240-330) behind his head (the source behind), glow. | middle: His face x 600, y 620 (440 px); the cat across x 200-640, y 860. | bottom: Duvet near the lens (y 1050-1290); band holds duvet.
- **Faces:** hero: electric, wide awake; cat: zoomie ears back.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; bulbs 1-3 behind his head: warm rim on the tuft and the cat's fur, glow
- **Colour:** NIGHT: deep indigo, the lit bulbs (1-3) the only warm light; 19 the block outside blue-black with one amber window; 21-22 moonlight cold behind the owl, the bulbs warm on his face. (bake mood `gh_night_bulbs`)
- **Big poses (own drawings):** hero bolt upright with a notebook, low three-quarter front-right; cat mid-leap side view (3 drawings)
- **Drawings:** NEW hero bolt upright holding a notebook, low from the bed's foot; NEW cat zoomie leap, side view, 3 drawings; REUSE night bedroom (bulbs 1-3)
- **Actors at the cut:** hero = bolt_upright_notebook; cat = zoomie_leap_a
- **Clear of band:** Bulbs y 240-330; face y 400-840; cat y 760-960; band duvet.

### Shot 21  (1.52 s, frames 2135-2225)  OVER THE OWL from the sill outside, low, into his lit window

- **Idea:** A tawny owl lands on his window sill; through the glass, he looks up from his notebook.
- **Who / view:** From the outside ledge, low: the tawny owl lands on the sill in the near left foreground, seen three-quarter from behind: the round head with the edge of its facial disc and one dark eye, barred back, wings just folding (landing drawing then perched); through the window glass beyond, the hero at the desk in the bulb light, three-quarter front, notebook in his ball hands, looking up at the owl; the bulb string behind him.
- **Place:** bedroom window (from outside, night). **Size / angle:** over-shoulder: the owl 420 px on the sill in the near foreground left; him inside 460 px; low (lens at the sill, looking slightly up into the room).
- **Bands:** top: The source tag 'Kanazawa & Perina, 2009' (y 236); the moon behind the owl's head upper left (the source behind), the window frame. | middle: Hero's face x 640, y 700 (380 px) inside; the owl x 300, y 820. | bottom: The sill and the brick below (y 1050-1290); band holds brick.
- **Faces:** hero: curious; owl: neutral.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon behind the owl's head (upper left): cold rim on the feathers, glow; the bulbs warm behind him inside
- **Colour:** NIGHT: deep indigo, the lit bulbs (1-3) the only warm light; 19 the block outside blue-black with one amber window; 21-22 moonlight cold behind the owl, the bulbs warm on his face. (bake mood `gh_window_moon`)
- **Overlays:** source_tag 'Kanazawa & Perina, 2009'
- **Big poses (own drawings):** tawny owl landing / perched, three-quarter rear-left, low; hero at the desk seen through the glass, looking up
- **Drawings:** NEW tawny owl landing (wings open, folding) and perched, rear three-quarter; NEW hero at the desk through the window glass at night (glass reflection, bulbs behind); NEW window and sill from outside at night
- **Actors at the cut:** owl = landing_wings; hero = desk_lookup_34_glass
- **Swap drawings on beats:** owl -> perched_rear34 (f2186)
- **Clear of band:** Tag y 210-270; owl y 560-1060; his face y 510-890; band brick.

### Shot 22  (2.72 s, frames 2226-2388)  PROFILE TWO-SHOT across the glass: hero inside right, owl outside left

- **Idea:** He and the owl lock eyes and give one slow mutual nod; he holds up a finished puzzle page and the owl turns its head nearly all the way round to read it.
- **Who / view:** The window seen edge-on from the room's side wall so the glass is a vertical line at x 520: inside on the right, the hero in left profile, chest-up, facing the glass; outside on the left, the owl on the sill in right profile facing him. On 'scores' both nod (the owl's bob 2 f behind his). On 'intelligence' he lifts a page with a solved puzzle grid (ticks, no numbers readable) to the glass. On 'tests' the owl's head turns about 180 degrees (drawn at 45, 90, 135, 170) to look at the page while its body stays still.
- **Place:** bedroom window (both sides of the glass, night). **Size / angle:** medium: hero chest-up 520 px on the right, owl 380 px on the left, the window frame between; eye level.
- **Bands:** top: The tag (carried, y 236); the moon behind the owl (the source behind, left), the bulbs behind him (right). | middle: His face x 760, y 660 (380 px); the owl's head x 290, y 660; the page at x 600, y 760 when raised. | bottom: Sill, desk edge, the window frame bottom (y 1000-1290); band holds frame and brick.
- **Faces:** hero: solemn respect -> proud; owl: solemn.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon behind the owl (left) and the bulbs behind him (right): two rims meeting at the glass
- **Colour:** NIGHT: deep indigo, the lit bulbs (1-3) the only warm light; 19 the block outside blue-black with one amber window; 21-22 moonlight cold behind the owl, the bulbs warm on his face. (bake mood `gh_window_moon`)
- **Overlays:** source_tag 'Kanazawa & Perina, 2009'
- **Big poses (own drawings):** hero left profile at the glass (nod down, page up); owl right profile on the sill: nod, head turned 45/90/135/170
- **Drawings:** NEW hero left profile at the window glass: neutral, nod-down, page raised; NEW owl right profile on the sill: nod, head yaw 45, 90, 135, 170 (body fixed); NEW window edge-on two-sided set (inside bulbs, outside moon); NEW solved puzzle page (ticks, no readable numbers)
- **Actors at the cut:** hero = profile_L_glass; owl = profile_R_sill
- **Swap drawings on beats:** hero -> nod (f2261); owl -> nod (f2261); hero -> page_up (f2298); owl -> head_170 (f2328)
- **Clear of band:** Tag y 210-270; heads y 470-850; page y 620-900; band frame.

### Shot 23  (0.92 s, frames 2389-2443)  HIGH from the bulb string down to the doorway: bulb 4 can't decide, nor can the cat

- **Idea:** Bulb 4 flickers on, off, on; below, in the doorway, the cat stands frozen half in and half out, one paw lifted.
- **Who / view:** Bulb 4 large in the near top right, soft, with the wire running across; below and beyond, the bedroom door ajar onto a dark hall: the cat in side view stands exactly in the gap, front half in the room, back half in the hall, one forepaw lifted mid-step and frozen, head turned toward the room, tail out in the hall.
- **Place:** bedroom (the string and the door, night). **Size / angle:** close: bulb 4 big in the near top (300 px); the cat in the doorway below 300 px; high (lens up by the string, looking down at the door).
- **Bands:** top: Bulb 4 (x 780, y 330, 300 px) and the wire; bulbs 1-3 lit off to the left, soft. | middle: The door and the cat (x 520, y 860, 300 px). | bottom: Floor in the violet room (y 1050-1290); band holds floor.
- **Faces:** cat: undecided.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; bulb 4 itself in the near top, the dark hall behind the cat lit by a faint hall light: rim on the cat
- **Colour:** PHONE GLOW: violet room, a cold blue-white glow on his face from below; bulb 4 flickering amber; 26 the ring of clones in the same violet; 28-29 QUIET: sodium-orange streetlight and blue night at the window, calm, no glow. (bake mood `gh_phone_violet`)
- **Big poses (own drawings):** cat standing half through a doorway, paw up, side view
- **Drawings:** NEW bulb 4 close from the side (off / on); NEW cat frozen in the doorway, side view, paw up; NEW bedroom door ajar onto a dark hall, from high
- **Actors at the cut:** bulbs = lit_3; cat = doorway_paw_up
- **Swap drawings on beats:** bulbs -> lit_4_flicker (f2404)
- **Clear of band:** Bulb y 180-480; cat y 720-1000; band floor.

### Shot 24  (2.28 s, frames 2444-2580)  EYE-LEVEL THREE-QUARTER: cross-legged on the bed, the phone's back to us

- **Idea:** He sits cross-legged on the bed staring at his phone, ball hand hovering over it, eyes darting; behind him the cat is still stuck in the doorway.
- **Who / view:** The hero cross-legged on the bed, chest-up, three-quarter front-left, hunched over a phone held in one ball hand with its back toward us (dark case), the other ball hand hovering over it; cold glow on his face from below; brows knotted. Behind him, the doorway with the cat still frozen half through it, smaller.
- **Place:** bedroom (the bed, night). **Size / angle:** medium: hero chest-up 600 px, centre-right; the doorway and cat small behind left (240 px); eye level.
- **Bands:** top: Bulbs 1-4 lit (y 240-330); the doorway upper left (x 230, y 620). | middle: His face x 620, y 700 (430 px), the phone x 560, y 940. | bottom: Duvet (y 1050-1290); band holds duvet.
- **Faces:** hero: anxious; cat: frozen.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; bulbs 1-4 behind him: warm rim; the phone's cold glow from below on his face
- **Colour:** PHONE GLOW: violet room, a cold blue-white glow on his face from below; bulb 4 flickering amber; 26 the ring of clones in the same violet; 28-29 QUIET: sodium-orange streetlight and blue night at the window, calm, no glow. (bake mood `gh_phone_violet`)
- **Big poses (own drawings):** hero cross-legged on the bed hunched over a phone, three-quarter front-left
- **Drawings:** NEW hero cross-legged with the phone (hover, eyes dart), three-quarter front-left; REUSE cat in the doorway (small); REUSE night bedroom violet
- **Actors at the cut:** hero = phone_hover_34; cat = doorway_paw_up_small
- **Swap drawings on beats:** hero -> phone_hover_dart (f2510)
- **Clear of band:** Bulbs y 240-330; face y 480-920; phone y 860-1020; band duvet.

### Shot 25  (1.13 s, frames 2581-2648)  CLOSE, phone-glow from below: he sends it, and regrets it at once

- **Idea:** He presses send; his face instantly drops into regret.
- **Who / view:** Close on his face three-quarter front-right lit cold from below by the phone (its top edge visible at the bottom, seen edge-on, no screen); his ball hand pressing at the phone's edge. On 'text' the face snaps from determined to instant regret: eyes wide, mouth a flat wobbly line, a sweat drop.
- **Place:** bedroom (night). **Size / angle:** close: his face 520 px, the phone edge at the bottom; eye level (lens just above the phone).
- **Bands:** top: The dark room and bulbs soft behind (the bulbs behind his head as the warm source). | middle: His face x 540, y 700 (520 px). | bottom: The phone edge and ball hand (y 1000-1260); band holds hoodie.
- **Faces:** hero: determined -> regret.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the bulbs behind his head (warm rim) and the phone's cold glow from below
- **Colour:** PHONE GLOW: violet room, a cold blue-white glow on his face from below; bulb 4 flickering amber; 26 the ring of clones in the same violet; 28-29 QUIET: sodium-orange streetlight and blue night at the window, calm, no glow. (bake mood `gh_phone_violet`)
- **Big poses (own drawings):** hero close, phone-glow from below: determined / regret
- **Drawings:** NEW hero close three-quarter front-right lit from below: determined, regret (sweat drop); NEW phone edge-on in a ball hand
- **Actors at the cut:** hero = send_determined
- **Swap drawings on beats:** hero -> regret (f2596)
- **Clear of band:** Face y 440-960; phone y 1000-1260; band hoodie.

### Shot 26  (1.85 s, frames 2649-2759)  HIGH, almost top-down over the bed: ten of him pop up round the bed

- **Idea:** Around the bed, ten clones of him pop in one by one, each acting a different ending; the tenth is a skeleton in his teal hoodie still holding the phone.
- **Who / view:** From high above the bed: the real hero in the centre cross-legged with the phone, looking up and around. In a ring on the bed and floor, the clones in order clockwise from the top: 1 grinning at a 'haha', 2 shrugging, 3 squinting re-reading, 4 crying into a pillow, 5 throwing the phone onto the bed, 6 packing a suitcase, 7 in a fake moustache with a suitcase ('moving cities'), 8 a hermit with a long beard on a rock of laundry, 9 an old man with a stick still checking the phone, 10 (bottom right, above the band) a teal-hoodie SKELETON slumped holding the phone. Each clone is the hero redrawn from this high camera, smaller.
- **Place:** bedroom (the bed and floor, night). **Size / angle:** wide: the real hero 380 px in the centre on the bed; ten clones 230 px each in a ring; high (lens above the bed, looking down 70 degrees).
- **Bands:** top: Clones 1-3 along the top (y 260-560); bulbs off frame. | middle: The real hero x 540, y 800 (380 px), clones 4-7 at the sides. | bottom: Clones 8-10 low (y 980-1250, the skeleton x 780, y 1120): none of their faces lower than y 1260; band holds floor.
- **Faces:** real hero: dread; each clone its own ending face; skeleton: none.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the bulbs behind the bed (top of frame, warm) + the phone glow on the real hero; rims on every clone
- **Colour:** PHONE GLOW: violet room, a cold blue-white glow on his face from below; bulb 4 flickering amber; 26 the ring of clones in the same violet; 28-29 QUIET: sodium-orange streetlight and blue night at the window, calm, no glow. (bake mood `gh_phone_violet`)
- **Big poses (own drawings):** hero cross-legged seen from high above; ten clone endings, each from high above (listed in 'seen')
- **Drawings:** NEW hero cross-legged from high above (head left/centre/right); NEW clones 1-9 from high above, each an ending pose and prop; NEW clone 10: teal-hoodie skeleton holding a phone, from high above; NEW bed and floor from high above at night
- **Actors at the cut:** hero = phone_center_high; clones = none
- **Swap drawings on beats:** clones -> ring_1_9 (f2676); clones -> ring_10 (f2713)
- **Clear of band:** Clones y 260-1250, every face above y 1260; band floor.

### Shot 27  (1.15 s, frames 2760-2828)  MATTRESS-LEVEL PROFILE: face-down in the pillow, the phone buzzing beside him

- **Idea:** The ring is gone: he lies face-down in the pillow, wiped out, while the phone buzzes face-down beside his head.
- **Who / view:** From the mattress surface: his head pressed face-down into the pillow, seen in right profile, the pillow bulging round it, tuft flattened, pencil still behind the ear, one ball hand limp on the duvet; next to his head the phone lying face-down with small buzz lines at its edges.
- **Place:** bedroom (the bed, night). **Size / angle:** close: head and shoulders 640 px across the frame; eye level with the mattress (lens on the duvet).
- **Bands:** top: Bulbs 1-4 soft behind (the warm source behind his head), wall. | middle: His head x 520, y 780 (640 px across), the phone x 860, y 900. | bottom: Duvet folds (y 1000-1290); band holds duvet.
- **Faces:** hero: (face hidden) exhausted body.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the bulbs behind his head on the wall: warm rim on the tuft and the pillow; buzz-glow from the phone
- **Colour:** PHONE GLOW: violet room, a cold blue-white glow on his face from below; bulb 4 flickering amber; 26 the ring of clones in the same violet; 28-29 QUIET: sodium-orange streetlight and blue night at the window, calm, no glow. (bake mood `gh_phone_violet`)
- **Big poses (own drawings):** hero face-down in the pillow, right profile at mattress level
- **Drawings:** NEW hero face-down in the pillow, mattress-level right profile; NEW phone face-down with buzz lines
- **Actors at the cut:** hero = facedown_pillow_profile; phone = facedown
- **Clear of band:** Head y 560-1000; phone y 860-940; band duvet.

### Shot 42  (1.27 s, frames 4157-4232)  LOW THREE-QUARTER up at the clothes-chair throne by the night window: the friend who does all five

- **Idea:** The friend is the cat: alone at night on top of the clothes chair by the window, chattering at the owl on the sill; its eyes slide to us and it gives a slow blink.
- **Who / view:** From low at the chair: the clothes mountain under the cat (sock flag still on it), the cat on the summit three-quarter front-left, head toward the window, jaw chattering at the tawny owl perched outside on the sill in the moonlight; bulbs 1-5 warm on the wall behind the chair, lighting the cat's fur; the room otherwise night-blue. On 'five' the cat's eyes slide to the lens and it slow-blinks.
- **Place:** bedroom (the clothes chair by the window, night). **Size / angle:** medium: the cat 420 px on the summit, the owl 240 px outside on the sill; low (lens at the chair seat, looking up).
- **Bands:** top: The moon behind the owl at the window (the source behind, upper right); the bulbs on the wall left (y 260-340). | middle: The cat x 480, y 700 (420 px); the owl x 800, y 560. | bottom: The clothes mountain (y 900-1290) and the chair legs; band holds clothes only.
- **Faces:** cat: chatter -> eyes to the lens -> slow blink; owl: blank.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the moon behind the owl at the window (upper right): cold rim on the owl and the cat's ears; bulbs 1-5 warm on the wall behind the chair lighting the fur
- **Colour:** 39-41 blue hour into night at the desk, the five bulbs warm behind him; 42 NIGHT: moonlit window, the bulbs' warm glow on the clothes chair, the owl outside (the warmest-and-coolest pair of the video, rhyming frame 1's lamp night). (bake mood `gh_payoff_night`)
- **Big poses (own drawings):** cat on the clothes-chair summit at night, three-quarter front-left, chattering; owl on the outside sill, front three-quarter
- **Drawings:** NEW cat on the clothes summit at night: chatter 2 drawings, eyes to the lens, slow blink; REUSE clothes mountain (12) seen from the seat at night; REUSE owl (21-22) perched front three-quarter, small, through the glass; REUSE night bedroom with all five bulbs
- **Actors at the cut:** cat = throne_chatter_34L; owl = sill_front34
- **Swap drawings on beats:** cat -> eyes_lens_blink (f4178)
- **Clear of band:** Bulbs y 260-340; cat y 490-910; owl y 440-680; band clothes.

## Batch C: Artist C - the quiet window (28-29), #1 and the outro (the party and the friends, the sofa, blue hour, the address to camera), the end card

**Sets:** the party room (31, 32, 34-36); from A's layout: the night window from inside and its corner insert (28-29, the first quiet stretch), the empty bed wall at dusk (30), the sofa corner (33), the desk and chair at blue hour (38-41); the alley from the neighbour's side looking into his window (37, the reverse of 5); the end card (scenelib default).

**Cast and props to build:** the four friends (cast_C.py: models, chat mouths, laugh lean, wave, walks, exits); cups; the sofa, blanket, cushion; notebook; the dew drop on a thread; the hero's hood stages, smile sizes 1-4 and the address poses (drawn on A's hero model).

### Shot 28  (1.02 s, frames 2829-2889)  QUIET PROFILE at the night window

- **Idea:** He sits up by the window, calm, looking out at the night.
- **Who / view:** The hero in left profile, chest-up, sitting on the bed's edge by the window, face calm, eyes soft, looking out; the window frame at the left with the night street beyond (a streetlamp's sodium glow); the pencil behind his ear; no phone.
- **Place:** bedroom (the window, night). **Size / angle:** medium: hero chest-up 560 px, left profile, right of centre; eye level.
- **Bands:** top: The streetlamp glow outside (the source behind the glass, upper left), the alley wall. | middle: His face x 660, y 680 (400 px). | bottom: The bed edge and his folded arms (y 1000-1290); band holds bed.
- **Faces:** hero: calm.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the streetlamp outside the glass behind him (upper left): sodium rim on his profile, haze
- **Colour:** PHONE GLOW: violet room, a cold blue-white glow on his face from below; bulb 4 flickering amber; 26 the ring of clones in the same violet; 28-29 QUIET: sodium-orange streetlight and blue night at the window, calm, no glow. (bake mood `gh_window_quiet`)
- **Big poses (own drawings):** hero sitting at the window, left profile, calm
- **Drawings:** NEW hero calm left profile at the window (sitting); NEW night window from inside with streetlamp glow
- **Actors at the cut:** hero = window_profile_calm
- **Clear of band:** Face y 480-880; band bed.

### Shot 29  (1.92 s, frames 2890-3004)  INSERT at the window corner: a dew drop on a spider thread, his face soft beyond the glass

- **Idea:** In the corner of the window a single dew drop hangs on a spider thread and catches the light: the thing others miss.
- **Who / view:** Extreme close on the outside corner of the window: a fine spider thread runs diagonally across the frame with one round dew drop hanging from it, sharp; behind it through the glass his face three-quarter front-left, large and soft, eyes on the drop, a faint reflection of the streetlamp in the glass.
- **Place:** bedroom (the window corner, night). **Size / angle:** insert: the drop 140 px, the thread across the frame; his face soft and big behind the glass; eye level.
- **Bands:** top: The thread's top end at the window frame (y 260); streetlamp glow behind (the source behind, upper right). | middle: The drop x 560, y 700 (140 px); his soft face x 560, y 780 (600 px). | bottom: The window's lower frame (y 1050-1290); band holds frame.
- **Faces:** hero: quiet attention.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the streetlamp behind the drop (upper right): the drop's glint, soft rim on his face beyond
- **Colour:** PHONE GLOW: violet room, a cold blue-white glow on his face from below; bulb 4 flickering amber; 26 the ring of clones in the same violet; 28-29 QUIET: sodium-orange streetlight and blue night at the window, calm, no glow. (bake mood `gh_window_quiet`)
- **Drawings:** NEW window corner insert: spider thread with a dew drop, the glass, his soft face behind
- **Actors at the cut:** hero = soft_behind_glass
- **Clear of band:** Drop y 630-770; face y 480-1080 soft; band frame.

### Shot 30  (1.08 s, frames 3005-3069)  LOW BEHIND THE CAT on the bed: bulb 5 stays dark

- **Idea:** 'Number one' and bulb 5 does NOT light: the room is empty; only the cat on the bed looks up at the dark bulb.
- **Who / view:** On the empty bed, from behind and to the right of the cat at duvet level: the cat sitting, its back and ears toward us, head tilted up at the string; the string across the wall above the headboard: bulbs 1-4 lit warm, bulb 5 dark (the near end). On 'one' the cat's head tilts the other way (a confused head tilt) because nothing happened.
- **Place:** bedroom (the bed wall, dusk). **Size / angle:** medium: the cat 360 px in the near foreground (rear three-quarter); the bulb string above; low (lens on the bed behind the cat, looking up the wall).
- **Bands:** top: The bulb string (y 260-360): 1-4 lit, 5 dark at x 820; dusk window glow behind (the source behind, upper left). | middle: The empty bed and pillow; the cat's head x 520, y 860. | bottom: The cat's back and the duvet (y 900-1290); band holds the cat's back fur and duvet only.
- **Faces:** cat: confused head tilt.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the dusk window behind the bed wall (upper left): rims on the cat's ears; bulbs 1-4 warm pools
- **Colour:** 30 dusk in the empty bedroom, bulb 5 dark; 31-32 the PARTY: warm coral and magenta, string lights behind every head, crowded light; 33 HOME: soft amber, bulb 5 rising; 34-36 the party room cooling to gold as it empties; 37-38 QUIET: blue hour outside, one warm window, all five bulbs soft. (bake mood `gh_dusk_empty`)
- **Big poses (own drawings):** cat sitting on the bed from behind, head up at the bulbs
- **Drawings:** NEW cat rear three-quarter on the bed looking up (tilt left / right); NEW empty bedroom at dusk, bulbs 1-4 lit, 5 dark
- **Actors at the cut:** cat = rear34_lookup; bulbs = lit_4
- **Swap drawings on beats:** cat -> tilt_confused (f3029)
- **Clear of band:** Bulbs y 260-360; cat head y 760-960; band fur and duvet.

### Shot 31  (2.15 s, frames 3070-3198)  EYE-LEVEL MEDIUM in the crowd of friends: squeezed in the middle

- **Idea:** 'You enjoy being alone' over him squeezed in the middle of a small party, cup in hand, polite smile straining; a friend laughs right into his face.
- **Who / view:** Chest-up figures packed together: the hero in the middle, three-quarter front, a cup held at his chest in a ball hand, a polite tight smile, eyes slightly too wide; friend 1 (curly red hair, coral shirt) near left in three-quarter, mouth wide laughing; friend 2 (green beanie) behind right; friend 3 (high bun) back left; friend 4 (bald, beard) near right shoulder cut by the edge. String lights behind every head.
- **Place:** party (a friend's living room). **Size / angle:** medium: the hero chest-up 480 px in the centre, four friends chest-up overlapping round him (two in front cut by the frame edges on purpose at the shoulders); eye level.
- **Bands:** top: String lights across the top (y 230-330) behind the heads (the source behind), bookshelf. | middle: His face x 540, y 680 (380 px); friend 1's laughing face x 230, y 720. | bottom: Shoulders and cups (y 1000-1290); band holds shoulders.
- **Faces:** hero: polite, pained smile; friend 1: laughing; others: chatting.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the string lights behind every head: warm rims, glow, haze of the room
- **Colour:** 30 dusk in the empty bedroom, bulb 5 dark; 31-32 the PARTY: warm coral and magenta, string lights behind every head, crowded light; 33 HOME: soft amber, bulb 5 rising; 34-36 the party room cooling to gold as it empties; 37-38 QUIET: blue hour outside, one warm window, all five bulbs soft. (bake mood `gh_party`)
- **Big poses (own drawings):** hero at a party with a cup, three-quarter front, pained smile; friend 1 leaning in laughing
- **Drawings:** NEW party room (string lights, bookshelf, lamp, evening window); NEW hero party pose with cup: polite, strained; NEW friends 1-4 chest-up (models + chat mouths), friend 1 lean-laugh
- **Actors at the cut:** hero = party_cup_34; friend1 = laugh_34; friend2 = chat_profile; friend3 = chat_34; friend4 = shoulder_cut
- **Swap drawings on beats:** friend1 -> lean_laugh (f3127); hero -> smile_strain (f3127)
- **Clear of band:** Lights y 230-330; faces y 480-900; band shoulders.

### Shot 32  (1.28 s, frames 3199-3275)  CLOSE, LOW FRONT THREE-QUARTER: he pulls the hood shut

- **Idea:** 'Parties drain you': he pulls the mustard drawstrings until the hood closes to a teal blob with only his nose out.
- **Who / view:** His head and shoulders close, three-quarter front-right from slightly below: the teal hood up, both ball hands gripping the mustard drawstrings; in three drawings the hood closes: open, half-shut round his face, shut to a small round hole with only his nose out, eyes squeezed shut in the last stage. The friends soft and warm behind, string lights.
- **Place:** party (close on him, friends soft behind). **Size / angle:** close: his head and hood 600 px; low (lens at chest height, looking up a little).
- **Bands:** top: String lights soft behind his head (the source behind), friends' heads soft. | middle: His face/hood x 560, y 700 (600 px). | bottom: His chest and cup (y 1000-1290); band holds hoodie.
- **Faces:** hero: tired -> eyes squeezed shut.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the string lights behind his hood: rim on the hood edge, bokeh glow
- **Colour:** 30 dusk in the empty bedroom, bulb 5 dark; 31-32 the PARTY: warm coral and magenta, string lights behind every head, crowded light; 33 HOME: soft amber, bulb 5 rising; 34-36 the party room cooling to gold as it empties; 37-38 QUIET: blue hour outside, one warm window, all five bulbs soft. (bake mood `gh_party`)
- **Big poses (own drawings):** hero hood stages: open, half, nose-only (low close three-quarter)
- **Drawings:** NEW hero close low three-quarter pulling the hood shut: 3 stages; REUSE party background soft
- **Actors at the cut:** hero = hood_open_close
- **Swap drawings on beats:** hero -> hood_shut (f3225)
- **Clear of band:** Hood y 400-1000; band hoodie.

### Shot 33  (1.78 s, frames 3276-3382)  HIGH THREE-QUARTER over the sofa: home, and bulb 5 charges

- **Idea:** Home on the sofa under a blanket, the cat on its own cushion at the far end; bulb 5 fills from dark to full like a battery, and they share a slow blink.
- **Who / view:** From above the sofa back: the hero reclined on the left of a small two-seat sofa, hood down, blanket to the chest, eyes half-closed, content; at the far right end the cat curled on its own cushion, apart from him, content; above them on the wall the end of the bulb string with bulbs 4 and 5, bulb 5 dark at the cut.
- **Place:** bedroom (the sofa corner, evening). **Size / angle:** medium: hero chest-up 520 px on the sofa left; the cat on the right cushion 300 px; bulb 5 above; high (lens above the sofa back, looking down 30 degrees).
- **Bands:** top: Bulbs 4-5 (y 240-340), bulb 5 x 760; a lamp behind the sofa (the warm source behind). | middle: His face x 340, y 760 (380 px); the cat x 760, y 860. | bottom: Blanket and the sofa seat (y 1000-1290); band holds blanket.
- **Faces:** hero: content; cat: content.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the lamp behind the sofa and bulb 5 rising: warm rims on both, glow
- **Colour:** 30 dusk in the empty bedroom, bulb 5 dark; 31-32 the PARTY: warm coral and magenta, string lights behind every head, crowded light; 33 HOME: soft amber, bulb 5 rising; 34-36 the party room cooling to gold as it empties; 37-38 QUIET: blue hour outside, one warm window, all five bulbs soft. (bake mood `gh_home_charge`)
- **Big poses (own drawings):** hero reclined on the sofa under a blanket, high three-quarter; cat curled on its own cushion
- **Drawings:** NEW sofa corner of the bedroom from high (lamp, blanket); NEW hero reclined under a blanket (open / blink); NEW cat curled on a cushion (open / slow blink); REUSE bulb string (charge level 0-1 on bulb 5)
- **Actors at the cut:** hero = sofa_blanket_high34; cat = cushion_curl; bulbs = lit_4
- **Swap drawings on beats:** bulbs -> charge_5 (f3317)
- **Clear of band:** Bulbs y 240-340; faces y 570-950; band blanket.

### Shot 34  (2.10 s, frames 3383-3508)  HIGH WIDE from the bookshelf corner: the party, and the first friend leaving

- **Idea:** The party from high in the corner: he stands in the middle with his cup; on 'smarter' the first friend waves and heads for the door.
- **Who / view:** From the top corner of the room: the floor, a rug, a sofa and the door to the left; the hero in the middle seen from above three-quarter with his cup; the four friends around him chatting; string lights along the wall; on 'smarter' friend 4 (bald, beard) turns toward the door with a wave of a ball hand.
- **Place:** party (high wide). **Size / angle:** wide: the hero 300 px chest-up in the middle, the four friends around, the door at the left; high (lens up in the bookshelf corner, looking down 40 degrees).
- **Bands:** top: The source tag 'Li & Kanazawa, 2016' (y 236, slides in on 'study'); the string lights and the window (the source behind, top right). | middle: The group y 600-1050, the hero x 560, y 760. | bottom: Rug and floor (y 1080-1290); band holds rug.
- **Faces:** hero: polite; friend 4: cheerful goodbye.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the window and string lights behind the group (top right): rims, haze
- **Colour:** 30 dusk in the empty bedroom, bulb 5 dark; 31-32 the PARTY: warm coral and magenta, string lights behind every head, crowded light; 33 HOME: soft amber, bulb 5 rising; 34-36 the party room cooling to gold as it empties; 37-38 QUIET: blue hour outside, one warm window, all five bulbs soft. (bake mood `gh_party`)
- **Overlays:** source_tag 'Li & Kanazawa, 2016'
- **Big poses (own drawings):** the party from high (hero + four friends); friend 4 waving and walking to the door, from high
- **Drawings:** NEW party room high wide from the bookshelf corner; NEW hero with cup from high; NEW friends 1-4 from high (chat, wave, walk)
- **Actors at the cut:** hero = party_high_cup; friend1 = high_chat; friend2 = high_chat; friend3 = high_chat; friend4 = high_chat
- **Swap drawings on beats:** friend4 -> wave_leave (f3466)
- **Clear of band:** Tag y 210-270; figures y 600-1050; band rug.

### Shot 35  (1.02 s, frames 3509-3569)  EYE-LEVEL MEDIUM: a friend leaves past the lens, his smile steps up

- **Idea:** Another friend walks out past the lens and his smile grows a size.
- **Who / view:** The hero chest-up, three-quarter front-left, cup in hand; friend 2 (green beanie, mustard cardigan) passes close in front of the lens on the left in profile, waving goodbye, soft and big, exiting frame left; behind, friends 1 and 3 still chatting, smaller.
- **Place:** party (medium). **Size / angle:** medium: hero chest-up 520 px right of centre; friend 2 crossing the near left, big and soft; eye level.
- **Bands:** top: String lights behind (the source behind). | middle: His face x 680, y 680 (400 px). | bottom: Shoulders (y 1000-1290); band shoulders.
- **Faces:** hero: smile size 2 -> 3; friend 2: cheerful.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the string lights behind him: rim on his face edge; friend 2 a soft dark shape
- **Colour:** 30 dusk in the empty bedroom, bulb 5 dark; 31-32 the PARTY: warm coral and magenta, string lights behind every head, crowded light; 33 HOME: soft amber, bulb 5 rising; 34-36 the party room cooling to gold as it empties; 37-38 QUIET: blue hour outside, one warm window, all five bulbs soft. (bake mood `gh_party`)
- **Overlays:** source_tag 'Li & Kanazawa, 2016'
- **Big poses (own drawings):** hero three-quarter front-left at the party, smile sizes 2 and 3; friend 2 walking past the lens, profile
- **Drawings:** NEW hero party three-quarter front-left: smile 2, smile 3; NEW friend 2 walking past the lens, profile, waving
- **Actors at the cut:** hero = smile_2_34L; friend2 = exit_past_lens
- **Swap drawings on beats:** hero -> smile_3 (f3542)
- **Clear of band:** Tag y 210-270; face y 480-880; band shoulders.

### Shot 36  (1.73 s, frames 3570-3673)  HIGH WIDE (34's camera): the room empties; alone and beaming

- **Idea:** The last friends leave; he stands alone in the middle of the empty room, beaming, cup raised to no one.
- **Who / view:** 34's exact camera: the room from the bookshelf corner, now emptying; on 'fewer' friends 1 and 3 walk out of the door at the left waving; on 'around' he stands alone in the middle, beaming hugely, cup raised to no one; the room's warm gold light.
- **Place:** party (high wide again). **Size / angle:** wide: the hero 320 px chest-up in the middle of the emptied room; high (34's camera).
- **Bands:** top: Tag (carried, y 236); string lights and the window (the source behind). | middle: The hero x 560, y 760 (320 px). | bottom: Rug, scattered cups (y 1080-1290); band rug.
- **Faces:** hero: beaming; friends: waving goodbye.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; 34's light: the window and lights behind; the room warmer and emptier
- **Colour:** 30 dusk in the empty bedroom, bulb 5 dark; 31-32 the PARTY: warm coral and magenta, string lights behind every head, crowded light; 33 HOME: soft amber, bulb 5 rising; 34-36 the party room cooling to gold as it empties; 37-38 QUIET: blue hour outside, one warm window, all five bulbs soft. (bake mood `gh_party_empty`)
- **Overlays:** source_tag 'Li & Kanazawa, 2016'
- **Big poses (own drawings):** hero alone from high, beaming, cup raised
- **Drawings:** NEW hero from high: smile 3, beaming with cup up; REUSE party room high wide (34), friends exiting through the door
- **Actors at the cut:** hero = high_smile_3; friend1 = high_chat; friend3 = high_chat
- **Swap drawings on beats:** friend1 -> exit_door (f3586); friend3 -> exit_door (f3586); hero -> beam_cup_up (f3627)
- **Clear of band:** Tag y 210-270; figure y 600-1050; band rug.

### Shot 37  (1.30 s, frames 3674-3751)  FROM THE NEIGHBOUR'S SIDE at blue hour: his lit window

- **Idea:** From across the alley at blue hour: his warm window, him writing at the desk, the cat asleep on the sill, five bulbs glowing softly.
- **Who / view:** The reverse of shot 5: from the neighbour's side of the alley, his window framed by brick in the blue hour, warm inside; the hero at the desk three-quarter front-right writing in a notebook, calm; the cat asleep in a curl on the sill against the glass; the five bulbs glowing softly on the wall behind him; the neighbour's own curtain edge cut by the frame's left edge.
- **Place:** alley (from the neighbour's side, blue hour). **Size / angle:** medium: his window fills the middle (580 px), him chest-up inside 340 px; eye level (from the neighbour's window).
- **Bands:** top: Blue-hour sky and the building edge; the warm window glow as the source behind the glass. | middle: The window (x 250-830, y 480-1100); his face x 560, y 700 (300 px). | bottom: Brick and the alley (y 1100-1290); band holds brick.
- **Faces:** hero: calm; cat: asleep.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; his window glow behind the glass (warm) against the blue hour outside; rim on the cat
- **Colour:** 30 dusk in the empty bedroom, bulb 5 dark; 31-32 the PARTY: warm coral and magenta, string lights behind every head, crowded light; 33 HOME: soft amber, bulb 5 rising; 34-36 the party room cooling to gold as it empties; 37-38 QUIET: blue hour outside, one warm window, all five bulbs soft. (bake mood `gh_bluehour_quiet`)
- **Big poses (own drawings):** hero writing at the desk seen through his window from outside; cat asleep on the inside sill
- **Drawings:** NEW his window from the neighbour's side at blue hour; NEW hero at the desk writing, seen through the window, three-quarter front-right; NEW cat asleep on the sill (side)
- **Actors at the cut:** hero = desk_write_34R_window; cat = sill_asleep
- **Clear of band:** Window y 480-1100; band brick.

### Shot 38  (1.97 s, frames 3752-3869)  CLOSE PROFILE writing, the five bulbs soft behind

- **Idea:** Close: he writes calmly; on 'silence' the pencil stops and a small smile comes.
- **Who / view:** His head in right profile, close, bowed to a notebook, the ball hand with the pencil writing; the five bulbs behind as soft warm discs (bokeh) in the top band; blue window light on the far side of his face.
- **Place:** bedroom (the desk, blue hour). **Size / angle:** close: his head and the notebook 600 px; eye level.
- **Bands:** top: Five bulb discs soft (y 240-420), warm behind his head (the source behind). | middle: His face x 560, y 720 (440 px), the notebook x 560, y 960. | bottom: Desk and notebook (y 1000-1290); band holds desk.
- **Faces:** hero: calm -> small smile.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the five bulbs behind his head as soft discs: warm rim; cool blue window fill on the far cheek
- **Colour:** 30 dusk in the empty bedroom, bulb 5 dark; 31-32 the PARTY: warm coral and magenta, string lights behind every head, crowded light; 33 HOME: soft amber, bulb 5 rising; 34-36 the party room cooling to gold as it empties; 37-38 QUIET: blue hour outside, one warm window, all five bulbs soft. (bake mood `gh_bluehour_quiet`)
- **Big poses (own drawings):** hero right profile writing, close
- **Drawings:** NEW hero close right profile writing (writing / smile); NEW bulbs as soft discs behind
- **Actors at the cut:** hero = write_profile_R
- **Swap drawings on beats:** hero -> smile_small (f3813)
- **Clear of band:** Bulbs y 240-420; face y 500-940; band desk.

### Shot 39  (1.68 s, frames 3870-3970)  SLIGHTLY LOW THREE-QUARTER: he turns to us and shows the five bulbs

- **Idea:** He turns from the desk to the lens and lifts a ball hand up at the five lit bulbs: how many did you get?
- **Who / view:** The hero on the desk chair, chest-up, turned toward us three-quarter front-right, eyes into the lens, an easy grin; one ball hand raised up and back toward the bulb string above him; the five bulbs lit warm across the top.
- **Place:** bedroom (the desk chair, blue hour). **Size / angle:** medium: hero chest-up 560 px, centre-right; low (slightly, lens at chest height).
- **Bands:** top: The five lit bulbs (y 240-330) - the counter complete (the warm source behind). | middle: His face x 620, y 680 (400 px); the raised ball hand x 380, y 420. | bottom: Chair back and desk (y 1000-1290); band holds chair.
- **Faces:** hero: friendly grin to the lens.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the five bulbs behind and above him: warm rim on the tuft and the raised ball hand
- **Colour:** 39-41 blue hour into night at the desk, the five bulbs warm behind him; 42 NIGHT: moonlit window, the bulbs' warm glow on the clothes chair, the owl outside (the warmest-and-coolest pair of the video, rhyming frame 1's lamp night). (bake mood `gh_bluehour_desk`)
- **Big poses (own drawings):** hero on the chair turned to the lens, three-quarter front-right
- **Drawings:** NEW hero turned to the lens on the chair (idle, hand up at the bulbs); REUSE desk + bulbs at blue hour
- **Actors at the cut:** hero = address_turn_34R
- **Swap drawings on beats:** hero -> address_bulbs (f3910)
- **Clear of band:** Bulbs y 240-330; hand y 360-480; face y 480-880; band chair.

### Shot 40  (1.62 s, frames 3971-4067)  HIGH, looking down at him looking up: 'down there, in the comments'

- **Idea:** From above, he looks up at us and gestures down toward the comments below.
- **Who / view:** From above: his face tipped up three-quarter front-left, eyebrows up, mouth mid-'comments'; one ball hand pointing down toward the bottom of the frame (the arm along his body, the ball hand stops at y 1200); the desk and the floor below him foreshortened.
- **Place:** bedroom (the desk chair, blue hour). **Size / angle:** medium: hero chest-up 560 px; high (lens above him, looking down 35 degrees).
- **Bands:** top: The window's blue light behind (the source behind, top), the bulbs off the top edge (their glow). | middle: His face x 520, y 640 (420 px). | bottom: His ball hand at x 700, y 1180 (stops at y 1200), the floor; band holds floor.
- **Faces:** hero: friendly.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the blue window behind and above him: cool rim, warm bulb glow from off the top edge
- **Colour:** 39-41 blue hour into night at the desk, the five bulbs warm behind him; 42 NIGHT: moonlit window, the bulbs' warm glow on the clothes chair, the owl outside (the warmest-and-coolest pair of the video, rhyming frame 1's lamp night). (bake mood `gh_bluehour_desk`)
- **Big poses (own drawings):** hero from above looking up, ball hand gesturing down
- **Drawings:** NEW hero from above looking up at the lens (idle, gesture down)
- **Actors at the cut:** hero = lookup_high_34L
- **Swap drawings on beats:** hero -> gesture_down (f4025)
- **Clear of band:** Face y 430-850; hand stops y 1200; band floor.

### Shot 41  (1.48 s, frames 4068-4156)  EYE-LEVEL CLOSE THREE-QUARTER: his eyes slide to screen left

- **Idea:** 'Send this to the friend' - and his eyes, then his head, turn to screen left, to someone in the room.
- **Who / view:** His head close, three-quarter front-right, then on 'friend' his eyes slide to screen left (3 f before the head) and the head turns toward the window corner off-frame left with a knowing half-smile.
- **Place:** bedroom (the desk, night falling). **Size / angle:** close: his head 480 px; eye level.
- **Bands:** top: The bulbs soft behind his head (the source behind). | middle: His face x 600, y 700 (480 px). | bottom: Hoodie shoulders (y 1000-1290); band hoodie.
- **Faces:** hero: knowing half-smile.
- **Light:** depthlight recipe (crab shot-18): source behind the subject, glow, haze, rim, warm front fill; the bulbs behind his head: warm rim
- **Colour:** 39-41 blue hour into night at the desk, the five bulbs warm behind him; 42 NIGHT: moonlit window, the bulbs' warm glow on the clothes chair, the owl outside (the warmest-and-coolest pair of the video, rhyming frame 1's lamp night). (bake mood `gh_bluehour_desk`)
- **Big poses (own drawings):** hero close three-quarter front-right (to lens / turned left)
- **Drawings:** NEW hero close three-quarter (eyes to lens, eyes and head turned left)
- **Actors at the cut:** hero = close_34R_lens
- **Swap drawings on beats:** hero -> turn_left (f4121)
- **Clear of band:** Face y 460-940; band hoodie.

## Questions and checks

1. Order of work: A first delivers the hero and cat turnaround sheets and the bedroom layout (genius_cast.py) - B and C wait for them, then all three draw in parallel. The lead gates the sheets (no sample frames to the user: the user asked for the full video directly).
2. Cat mirrors must read: in every mirror shot the cat is at least 270 px wide (25 % of frame) - 7, 12, 13, 20, 23, 33, 42. Critic: check the five mirrors on one sheet before 42 is drawn (Memer's worry).
3. Shot 26 has ten clones round a central hero from a high camera: every clone face above y 1260; if they do not fit at 230 px, drop clone 2 (shrug) and 3 (re-reading) to the outer edge cut by the frame (bodies only), never shrink below 200 px.
4. End card: the card prints FOLLOW FOR MORE STORIES LIKE THIS; the voice says 'Follow Unlearn for more like this.' Kept as the crab_pulls card per the lead; Artist C may change the printed line to FOLLOW FOR MORE LIKE THIS if the lead wants it to match.
5. Bake mood names (field 'mood') are for each artist's own fixed grade; build/grade.py does not grade 1-42.
6. Shot 16 -> 17 match: the ear's dark circle at the cut and 17's round window must sit at the same x, y and diameter (both B's).
