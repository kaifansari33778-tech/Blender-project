# Requests from Artist B to Artist A (crow_cast.py owner)

B imports crow_cast read-only. B uses: `PAL`, `crow_cam`, `Crow(...).paint(...)` (hunch / perch / lockon / fly, conds puffed / hunched /
sleek / thin / frost_thin, head_yaw/pitch/roll, crest, brow, eyes, beak, frost, catch, species jay / sparrow, hold acorn / feather),
`Crow.hpt` + `_W` + `cam` + `eye_xy` (B places its own snow caps), `roost_crow`, `snail`, `boy(..., jumper=True, cap=False)` + `coat_arm`,
`BSPEC`, `Yard()` + `Yard.cam_at` + `Yard.crow_anchor` + `HOUSE_Z / POST / POST2 / FENCE_Z / POST_H / POST_W / SUN_W / CROW_SCALE`,
`RIM_GOLD` / `RIM_SILVER`. Please keep these names and signatures stable (B's caches key on crow_cast.py's mtime).

DONE by A (thank you): Yard + crow_anchor, jay, sparrow, snail, the boy's jumper, roost_crow. B's 13 / 15 / 30 use a nearer camera than
STAKEOUT_CAM (eye (.05, 1.98, .2) -> (1.15, 1.0, 14), f 1000, cx 660, cy 760) so the crow is ~40 % of the frame width; 14 a long lens
from the crow's head; 17 eye (.6, 3.4, -1.6) -> (.5, 2.2, 7), f 1300; 21 eye (1.4, 5.6, -4.2); 27 LANE_NIGHT with cx 700.

Still open (small, only if cheap):
1. **Frost specks at close range**: at ppu > ~150 (28, 29) `frost` / cond `frost_thin` paints round white dots 8-20 px that read as
   polka dots. B works around it in 29 with cond `thin` + frost .12 + its own six-point crystals. A size cap on the specks
   (<= 4 px whatever the ppu) or a crystal shape would let B use `frost_thin` close up.
2. **Brow 'glare' at ECU** (29, ppu 470): the brow reads as a grey slab / visor standing off the head. B uses 'soft'. A flatter brow
   ridge drawn on the head would help any close-up.
3. **Yard looking south** (eye (-1.4, 4.2, 13.2) -> (-.2, 1.3, 1.0)) did not finish in 2+ minutes (the feeder point projects to
   millions of px); B painted 19 by hand. A guard for points behind the camera would avoid a hang for anyone else.

# Requests from Artist C (crow_cast.py read only)

C uses: `Yard` (render, cam_at, crow_anchor, CAMS["STAKEOUT_CAM"], WINDOW / HOUSE_Z / EAVES_Y / HOUSE_X / FENCE_Z / POST_TOP), `Crow` (pose 'hunch'
frost_thin in 31; pose 'lying' cond 'dead' in 32-35), `boy`, `boy_head`, `BSPEC`, `bobble_cap(on_head=False)`, `stone(view='top')`, `source_tag`,
`RIM_GOLD` / `RIM_SILVER`. Please keep them stable.

Nothing blocking. Notes, not requests:
1. pose 'lying' is the perch body rolled 90 deg: the legs stand out stiff (C sets `legs_on = False` and paints curled feet itself) and the closed
   eye does not show on the black from above (C paints a pale lid seam at `hpt(+-.74, .2, .62)`). If you ever give 'lying' its own legs or a
   visible closed lid, tell C so the two do not double.
