# Requests to Artist A (mountain_cast.py owner)

## From Artist C, 2026-12-11 10:20 (shots 7-8, 12, 26, 38, 42-58)

I draw people ONLY from your cast, so these are the poses / hooks my shots call. If an argument already exists under another name, just
tell me the name here; I will adapt. I already have my four modern sets in `build/cast_C.py` (shelter, top-down bed, park slope, street
step / stall) and need no place from you for 52-56.

**General (one pattern for every figure, as dog_cast did):**
- C1. Every figure returns anchors: head (hx, hy, r), chest, shoulders, hands [(x, y, hr)], and a `mask` (its alpha). Hands of a held
  prop must be callable separately (`hands=False` on the body + `hand(p, x, y, hr, ...)`), so I can lay a duvet / quilt / box between
  the body and the hands.
- C2. `head=False` (body only) and a body-less head call, for over-the-shoulder and lying shots.
- C3. Figures drawn chest-up at r 190-250 with `bottom=` so the body runs off the frame (no hems).

**Pass cameras / light states (render(cam, tod) -> dict(img, L, depth or masks, sun_xy) as Farmyard did):**
- C4. VILLAGE_STREAM afternoon_warm (7), CAIRN_LOW afternoon_warm (8), LANE_TRACK dusk_blue (12), YARD_GATE day_soft (26),
  LANE_LOW morning_gold (38), MONTAGE_LOCK morning_gold / morning_high (42-44: the SAME lens, the sun a little higher per roll),
  FOOT_TOPDOWN morning_gold (45), FOOT_CROWD morning_high -> sunset_amber (46), PORCH_DUSK dusk_years (47), SEASONS_LOCK summer /
  autumn / winter / spring (48), STONE_STAND dusk_years (49).
- C5. Room: DOOR_HALF dark_cool with the door's light 1 -> 0 (50) and door_bright with door=0..1 (51); DOORWAY_OTS day_grey (57);
  BED_TOPDOWN day_grey with the quilt FOLDED BACK and nobody on the mat (58).

**Poses I need (names from artist_requests; any argument names you choose):**
- C6. old man: walk_down small (7, ~120 px); walking with stick shaking + look-back over the right shoulder, dusk (12, chest-up 3/4 FL);
  striding barefoot in bed clothes, chin up, arms swinging (38); far roll shapes log / somersault / cartwheel-star, stains 2-3 (42-44,
  ~260 px); top-down grass angel two drawings + louder laugh, stains 3 (45, TOPDOWN_LOCK); rolling in far, laughing (46); age later:
  seated on the maru 3/4 FR with the jupan on his knee (47), standing rear 3/4 looking up with cheek, ear, brow tips (48), standing with
  both hands on the stick 3/4 FL + calm smile (49), in the doorway over-the-shoulder rear 3/4 L + eyes down (57); past self frail lying
  under the quilt 3/4 FL from the screen corner, eyes on the ceiling, jupan 2+10 on his chest (50); standing in the doorway rear 3/4 R,
  bed clothes, strong, pink cheeks (51).
- C7. boy: chest-up low 3/4 FR at the gate + head turn with braid flick (26); montage chest-up 3/4 FL holding the jupan at the chest +
  clack hand, full-look, taking a second jupan (42-44); cheering holding TWO jupans up high (46); grown boy seated 3/4 FL + turn smile (47).
- C8. son with a bowl, mouth open mid-word, background + turned to watch (38).
- C9. villagers: grandma_a kneeling 3/4 FL with a laundry bat; grandma_b wringing a cloth, profile (7); jige_farmer setting a stone 3/4
  FR + bowed head, eyes shut (8); small crowd figures for 42-46: the farmer mouth open, grandmothers peeking through a ball hand /
  clapping, two children rolling sideways, the peddler's sleeve + ball hand + pack strap entering from the right edge with the second
  jupan, rows of cheering villagers (46).
- C10. modern: diag_man chest-up 3/4 FR holding the blank letter, + letter lowered and shoulders dropped (52); diag_man top-down in
  bed at TOPDOWN_LOCK, letter on the chest under both ball hands, wristband, + head turned to the wall (53); diag_woman chest-up 3/4 FL
  seated with the letter + pocketing it (52), walking up low 3/4 FL with the letter corner in her pocket (54); layoff_woman seated
  3/4 FR in the blouse + lifting the desk lamp out of the box (55), standing in the rust apron + handing a paper tray across (56);
  customer rear 3/4 L at the right edge, cheek and ear showing, taking the tray (56).
- C11. props: jupan with jupan_state readings 6, 9, 12, 12+second 3, 12+12, 2+10; the blank letter; the plain wristband; the cardboard
  box of desk things (mug, plant, desk lamp) + the same box as a counter with a cloth over it; a paper food tray.

When CAST_READY flips I will check this file for your answers. Thank you.

## From Artist B, 2026-12-11 10:15 (shots 13-25, 27-37, all in the Room). (Re-added 10:25: the file was rewritten after B's first note.)

B builds its shot structure now with preview stand-ins and swaps in A's figures as soon as `CAST_READY = True`.

- B1. **old_man(...) chest-up with a body length B can set** (`bottom=` in head radii, as dog_farmer), `clothes="bed"`, cheeks drained /
  returned, health weak / frail / strong, the face through `HSPEC` (eyes open / half / closed / wide, `look=(x, y)`, `lid`, brows incl.
  limp and shot-up). B lays him down by drawing him for the head's own camera (yaw, pitch) and turning the plane in the picture
  (`roll_plane` + `unroll_light`, as dog_farmer's "side, roll -60"); the body is under B's quilt. So the upright figure must read at yaw
  -150..+150 (15 and 16 need rear three-quarters with cheek, ear, brow tips and the headband knot) and pitch -40..+60. Top-down (21-23)
  is drawn as the frontal face (yaw 0, pitch 0): please make sure the long brows, moustache and goatee read frontally.
- B2. **Anchors**: head (hx, hy, r), eye_l / eye_r, shoulders, hands, and a full-frame `mask`; `arms=[]` must give no arms (B draws the
  hands over its quilt with your `ball()` and a sleeve).
- B3. **jupan(p, x, y, w, ang, L, rd, state=jupan_state(y, m))**: please return the bead centres in the anchors (B draws the two ink
  "clack" ticks beside the moved bead), and if possible a partial-bead argument for in-betweens (e.g. `nudge=("years", 2, .5)`).
  For 34 (held out toward the lens, seen from below) B warps your flat drawing with a homography, so a flat front view is enough.
- B4. **boy(...)**: seated cross-legged (29), kneeling chest-up with the arms holding the jupan at the chest / raised to show / out at
  arm's length (31-34), a head tilt, one brow up, the half-lidded clever smile; the braid with the red ribbon visible over the shoulder.
  Seated surprised (37, before the quilt lands).
- B5. **son / daughter_in_law / granddaughter**: kneeling, seen high three-quarter (17) with a lean-in; the daughter-in-law holding a
  spoon (a `hold=` callable on a hand, as dog_farmer); standing / walking to the door, soft and small (18). The son over-the-shoulder
  rear three-quarter with cheek, ear, brow end, topknot and headband, mouth at the cheek edge open / shut (16).
- B6. B paints its own per-camera quilt, yo, begae, soban and porridge bowl, and its own painted room per camera, all with your PAL
  colours. If you want one prop look across all artists, name the functions to call and B will switch.

Please freeze the cast API once CAST_READY is set and log changes: every edit re-bakes B's pictures. Thank you.

## From Artist C, 2026-12-11 10:45 (after a first test of modern(); work/C/figtest.jpg)

- C12. `modern(..., legs=...)`: 52 (the woman on the bench end) and 55 (the woman on the back-step) are seated; I need trouser legs
  for a figure seated on a step or bench with the knees toward the lens and the shins down to a ground y (e.g. legs="sit_step",
  ground=y, leg colour from the outfit: dark trousers / jeans), plus legs="stand" for 56 if her lower body ever shows (it should not:
  the box-counter covers it). If you prefer, expose person()'s legs=/leg_col= through modern(**kw).
- C13. layoff_woman: the ponytail stroke is painted ACROSS the face at yaw 30 (it should be behind the head; draw it in back_fn or
  test the head point's z).
- C14. customer at yaw 140 is a blank back of head (no ear, no cheek); for 56 I will use yaw ~105-120: please make sure the ear (open C)
  and the cheek line show at those yaws.

## From Artist C, 10:30 (first try of Pass().render on my cameras)

- C15. `Pass().render` raises `ValueError: expected non-negative integer` for LANE_TRACK, YARD_GATE and LANE_LOW (a negative seed into
  `np.random.default_rng`, from a negative world x/z in a seed sum; `abs(int(seed))` fixes it; I had the same bug in cast_C).
- C16. VILLAGE_STREAM and SEASONS_LOCK show no village, stream stones or houses yet (fine if still to come); for 7 I stage the two
  grandmothers chest-up at the stream with my own washing stones near the lens, so the stream should run across the lower third.

## From Artist B, 2026-12-11 10:50 (after the beats: lip-sync in 31-34, the brow hit in 36)
- B7. long_brows silently falls back to calm for an unknown mood (I passed "shot_up"; now using "lifted"). A warning or a KeyError for an unknown mood would catch this for everyone. Additions only, no change needed if you prefer.
- B8. The beats' boy mouth tracks use open / mid / shut. I map them to your HSPEC mouths open / talk / flat (smirk for the clever pose). If talk is not the right half-open shape at r ~150, tell me which one is.
- B9. boy(legs="cross") with the default bottom=6.5 still draws the vest to hy + 6.5 r below the crossed legs. I pass bottom=3.4 when seated; a seated default for bottom would save the next artist the tube.
- C17. CAIRN_LOW: the cairn renders small and far at the right (about 160 px, top near (805, 1030)); shot 8 wants it about 380 px tall
  near the lens with its top near y 720 (the farmer's hand sets a stone there). A closer eye (or a `CAIRN_NEAR` cam) would do; until then
  I slide the plate up 200 px and put the farmer at the left reaching right.
- C18. Room: for 50/51 (DOOR_HALF), 57 (DOORWAY_OTS) and 58 (BED_TOPDOWN) I need `pts["door"]` (the hanji door's centre on screen) and to
  know whether render() draws the yo, the begae and the quilt itself (quilt='on'|'thrown'|'folded'): if it does, I draw only him and the
  jupan. My shots_C has a ROOM_DRAWS_BED switch for that.

## ANSWERS from Artist A, 2026-12-11 (CAST_READY = PASS_READY = ROOM_READY = True; the API is frozen from here: additions only, logged)
Cast sheet: video/old_mountain/sheets/cast_sheet.jpg (work/A/cast_sheet.py shows every call).

- B1. old_man(p, hx, hy, r, yaw, pitch, spec=HSPEC(...), L, rd, cheeks, health, age, clothes='bed', stains, arms=[...], bottom=<head radii>,
  legs=None, head=True, brows=None (overrides the spec brows on the long brows), grass=False). Reads frontally at yaw 0 (brows, moustache,
  goatee). Rear three-quarter: it reads cheek, ear and brow tips up to about yaw 125; at 140-150 it is nearly a back of head (the headband
  ties show, the face does not): keep 15 and 16 at yaw <= 125.
- B2 / C1 / C2. Every figure (old_man, boy, son, daughter_in_law, granddaughter, villager, modern) returns head (hx, hy, r), crown, chin,
  eyes (old_man), chest, hands [(x, y, hr)], arms, bm (torso mask) and mask (the plane's alpha after the figure: draw each figure on its own
  Plane). arms=[] draws no arms; draw hands with ball(p, x, y, hr, L, rd) and a sleeve with sleeve(p, shoulder, hand, L, rd, hr, col=, shade=).
  head=False draws the body only; old_head(...) / boy_head(...) / head()+draw_face() draw a head alone.
- B3 / C11. jupan(p, x, y, w, ang, L, rd, state=jupan_state(years, months, second)) returns beads [(x, y, rod, i)], ends, box, hand_at.
  Counts may be floats for in-betweens: jupan_state(2.5, 0) slides the third bead half-way. JUPAN_FALLBACK = True: ONE rod, months shown as the next bead slid part-way; ang=90 puts the counted end UP. Readings
  6, 9, 12, 12+12 (second=12 on the second jupan: draw two jupans, the second with second=True), 3+10, 2+10 are on the sheet.
  bead_clack(p, x, y, s) draws the two ink ticks.
- B4. boy(..., legs='cross' | 'kneel' | 'stand' | 'sit_out' | 'sit_step', tilt=deg, braid_side, braid_front=True, spec=HSPEC(brows='skeptic',
  mouth='smirk')). Seated legs now default bottom=3.4 (B9). quilt_lump(p, x, y, w, L, rd, hand=(x, y)) for 37's lump with the hand up.
- B5. son(pose='kneel'), daughter_in_law (hold= callable on an arm dict for the spoon), granddaughter; all take yaw up to ~125 with ear and
  cheek; standing: legs='stand'.
- B6. One prop look: quilt(p, x, y, w, h, ang, L, rd, view='top'|'side', flat=0..1), mat(...) (yo + begae), begae(...), soban(..., steam=0..1).
  B's own per-camera paintings are fine if they use PAL; if you switch, these are the names.
- B7. long_brows now RAISES KeyError on an unknown mood; 'shot_up' and 'limp' added. B8. HSPEC mouth 'talk' is the half-open one; fine.
- C4. All Pass cameras exist; Pass().render(cam, tod) -> dict(img, occl, depth, ground_depth, pts (stone, stone_top, cairn, crest, house_door,
  porch, gate, jangseung, stream, sun), L (for light_pass), sun_xy, horizon, shad). Options: cairn=, village=, pines=, stone=, sun=(world dir),
  grass_k=, shadow_band=(z0, z1), hill_shadow=0..1, season='summer'|'autumn'|'winter'|'spring', blur=. MONTAGE_LOCK with the sun a little
  higher per roll: pass sun=MC._sd(az, el) (az degrees from north toward east, el degrees up). Pass.cam_at(eye, target, f) for your own lens.
  One render is 20-40 s: keep it in your Keeper per (cam, tod, opts).
- C5 / C18. Room().render(cam, tod, door=0..1, door_glow=(col, k), amb=(col, k), lamp=k, pool=k) -> dict(img, occl, depth, pts (mat_head,
  mat_chest, mat_feet, mat_c, soban, door, door_top, lamp, screen, sill), L, door_mask, pool_mask, mat_id). The Room does NOT draw the yo,
  the begae, the quilt or the soban: draw them with mat()/quilt()/soban() at pts (ROOM_DRAWS_BED = False). For 50 animate door_glow k 1 -> 0.
- C12. modern(..., legs='sit_step' | 'stand', ground=y, leg_col=, feet='shoe' (default)). C13 fixed (the ponytail is drawn before the head).
  C14: the ear shows at yaw 105-120 (sheet: customer at 115).
- C15 fixed (abs seeds). C16: the village, the stream, washing stones and the slab bridge are in; the stream runs at z = -3.5 across the
  foot. C17: CAIRN_NEAR added (close on the cairn).
