# kit_v4 - the shared v4 drawing kit (Artist A owns it; B and C import read-only and ask A for changes)

`import kit_v4 as KV` (build/ is on sys.path under render.py). Files: `frog2d.py` (the approved v4b frogs, + C2 and a `flat` pose),
`pit_v6.py` (the approved pit: damp-soil wall patches instead of plank streaks, clumpy moss band with grass tufts), `pit_v5.py` (props).
Example of every preset: build/kit_v4_test.py.txt (run it with python3 from anywhere; it writes kit_*.png in the current folder).

## The hour
- `KV.set_time(sun)` - sun = the shot's `state["sun"]` (14 high gold .. 0 on the rim; None = 12), or `"cold"` (39) / `"gold"` (41).
  Sets the pit's sun direction (elevation 52 -> 14 deg), key colour, ambient, puddle sky, the sky palette, and the frogs' rim / cool tint.
  Call it before drawing; `pit_plate(cm, sun)` and `forest_floor(c, sun)` call it for you. `KV.TOD` holds the current values.
- `KV.sky(c, sun_xy, top, bottom, clouds)` - the inked sky of the hour (screen space). `KV.bloom(c, x, y)` - 41's stadium bloom.
- `KV.desat_filter(k)` - a ColorFilter: k toward grey + cool tint (for a cold re-grade: `c.saveLayer(None, paint_with_it)`).

## Frogs
- Kinds: `frog2 frog1 c1 c2 c3 c4 c5 c6`. Poses: `sit`, `lean` (over a rim), `jump` (arc), `flat` (on the belly, dazed).
- Faces: `KV.FACES` names - calm, calm_smile, determined, strained, happy, tired, hopeless, shout, jeer, cheer, smug, pity, weary, wide,
  look_up. `KV.face_of(name, look=(x, y), lid=.., tilt=.., open=.., corners=.., blink=True, sweat=True, tear=True)`.
- Beats: `KV.beat_face(base, st["actors"][id], **over)` applies the beats' `mouth` (talk/open/o/shut), `jaw` (0..1 open), `lids`,
  `blink`, `eyes` (up/down/left/right/centre). Sac: `sac=KV.sac_of(beats_sac, kind)` (beats 0 none, 1 shout, 2 balloon wider than the head, C4 2.6 bigger than his body).
- `sp = KV.frog_sprite(kind, s, pose, yaw, pitch, roll, face, sac, lit=True)` - kept (per process), lit with the hour (cool tint + hard
  warm rim), trimmed. s = px per model unit: the head is about 1.1 s wide (C1 1.45 s); a sitting frog is 1.44 s tall.
  yaw > 0 turns the snout to screen right; pitch > 0 = seen from above; roll tilts the head to the right.
- `KV.put(c, sp, x, y, alpha, scale, flip)` places it with its ground point at (x, y); `KV.draw(c, x, y, s, kind, **kw)` = both.
  `sp.at(x, y)` -> screen info: `head`, `head_r`, `eyes [((x, y), r)]`.
- Values are quantised for the cache (s 0.5 px, angles 1 deg, face 0.05), so a held drawing costs nothing after its first frame.

## The pit (world: axis y, floor y 0, rim y D=9, radius R=3; the far wall is +z, the sun comes from -z)
- Cameras: `KV.cam_floor()` (floor view, v6 frame 1), `KV.cam_lookup()` (look up from the floor, v6 frame 2: the far rim is a U),
  `KV.cam_topdown()` (v6 frame 3), `KV.cam_rim_outside(th, dist, h, f)` (standing on the forest floor beyond the rim at angle th,
  looking across the opening), `KV.cam_under_lip(th, h, inset, tilt, f)` (inside, just below the lip, for close rim shots).
  Each takes keyword overrides (x, h, back, tilt, f, yaw, cy). Any camera: `KV.cam(pos, target, f, cx, cy)` / `KV.cam_elev(pos, deg, f)`.
- `pl = KV.pit_plate(cm, sun, sun_xy=(640, 170), clouds=(...), lip=True, bridge=True, worm=True, extra=None)` - the ray-cast pit with
  the ONE canonical dressing (same stones, roots, snail, acorn, claw marks, mushrooms, trickle, puddle, leaves in every shot; world placed),
  kept on disk in build/cache_kit4 (about 4 s the first time, then a PNG load). `pl.draw_back(c)`, then figures, then `pl.draw_front(c)`
  (the soil lip ring + root bridge for inside cameras). `pl.skymask` = the opening. Use `bridge=False` when the bridge would cover the crowd.
- Frogs on the floor at true scale: `KV.on_floor(c, cm, x, z, kind, face, turn=deg, k=KV.FROG_K, pose, sac)` - faces the camera
  (turn = degrees off it), with its contact shadow. FROG_K = .85: a sitting frog is about 1/7 of the wall height.
- The crowd on the rim, seen from inside: `KV.crowd(c, pl, members)` after `pl.draw_back(c)`. members = dicts:
  `kind`, `th` (rim angle, 0 = the far wall) or `x` (screen x on the rim; spread them evenly in screen), `face`, `sac`,
  `up` (0 still below the rim .. 1 popped up: a rising frog is hidden by the lip), optional `yaw/pitch/roll/dx/dy/k/pose`.
  It draws the bodies, the front (lip) layer, then the heads that lean over the lip and the hands gripping it.
  True scale: k = FROG_K * 1.25 (crowd frogs lean forward and are seen closer); C4 and C2 are smaller (KV.SIZE).
- Seen from above or outside: `KV.on_rim_outside(c, cm, th, kind, face, sac=..)` (on the turf just outside the rim, facing in).
- `KV.orient(cm, P, facing)` -> (yaw, pitch, roll) for a frog at world point P facing a world direction.

## The forest floor (non-pit shots)
`KV.forest_floor(c, sun, horizon=820, sun_xy, seed, clouds, trunks=True, near=True, pit_at=(x, y, width))` - the sky of the hour,
inked trunks in two depths with warm rims, fern banks on the horizon, turf with a warm pool toward the sun, leaf litter, stones,
mushrooms, optionally an inked pit mouth. Put frogs on it with `KV.draw` (pitch 5-12 for frog-height eyes).

## Rules that come with it
No blur or haze on figures; one fixed light per shot (the hour); place first, figures, front layer, captions never (renderer).
Draw kept images once and place them; never re-raycast per frame unless the camera itself moves (a crane: one plate per frame is ~4 s).
