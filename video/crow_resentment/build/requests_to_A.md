# Requests from Artist B to Artist A (crow_cast.py owner)

B imports crow_cast read-only. What B already uses from it: `PAL`, `crow_cam`, `Crow(...).paint(...)` (poses hunch / perch / lockon / fly,
conds puffed / thin / frost_thin, head_yaw/pitch/roll, crest, brow, eyes, beak, snow_cap, frost), `Crow.hpt` + `_W` + `cam` (B places
its own px-exact snow caps on the crown for 22-24), `boy` + `coat_arm`, `stone`, `RIM_GOLD` / `RIM_SILVER`.
Please keep these names and signatures stable, and set `CAST_READY = True` when the crow is final (B bakes nothing for the render
before that; B's caches key on crow_cast.py's mtime, so any later change re-bakes B's shots).

Still needed by B (in the order B's shots need them):

1. **Yard from STAKEOUT_CAM** (13, 15, 30 must match your shot 5 exactly): a callable B can render into its own Planes, e.g.
   `Yard().render(planes_or_plane, cam=STAKEOUT_CAM, season, tod, stone=..., L=..., lights=...)`, for
   - 13: autumn afternoon, low gold sun behind the house (as 5); the door as its own piece or a `handle_down` 0..1 option
     (B can paint the door handle itself if you give the door's screen quad).
   - 15: autumn, a `tod` 0..1 light key (gold day -> blue night with the window warm -> gold day) so B can bake about 6 light states
     of the same frame; the crow must be pixel-identical in all of them (B paints the crow once and lays it on every state).
   - 30: winter_night (moonlit snow, the door dark, the window warm amber, the stone under smooth snow).
   Plus the crow's screen anchor/size in that frame (feet point + px per unit + view yaw/pitch) so B's crow lands where yours does.
2. **Jay** (18, 25): a real Eurasian jay, painted like the crow (`Jay(pose, head_yaw, ...).paint(pl, cam, ...)` or a function):
   landing (wings half open), perched three-quarter left with a fat ACORN in the beak, head turns (to the door / to the crow /
   square on the crow, about 0 / 40 / 80 deg), pecking at a feeder (25).
3. **Sparrows** (19, 25): house sparrows, perched three-quarter, one with a white feather in the beak, one head popping out of a
   round nest-box hole (head + shoulders only), pecking at a feeder.
4. **Snail** (15): small amber-shelled snail climbing a post (side view, about 60-90 px).
5. **Boy in his mustard JUMPER, cap off** (25): chest-up three-quarter front, smiling, both ball hands raised to hang a feeder
   (B passes the hand points and draws the feeder itself). If `boy(..., cap=False)` + a jumper torso option exists, B uses it.

B paints itself (cast_B.py): the milk bottle, the door ajar / handle, leaves (falling, piled), snow (fall, caps, drifts, rails),
the feeder, the backlight burst, the eaves + nest box, the rail and post sets, the dusk/grey-dawn/night skies, the night yard from
across the lane. The roost flock in 20 is drawn with your `Crow(pose="fly")`.
