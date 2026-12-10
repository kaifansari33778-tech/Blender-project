
## From Artist B (2026-12-10)
1. **Sleeve shoulder end** (`sleeve()`): the sleeve tube starts with a flat square end (taper (0, 0)), so with the arms drawn over the
   torso the tops read as two boxes / epaulettes on the shoulders (seen in shot 5: arms down to hold the notebook at the chest). Could
   the shoulder end be rounded and blended into the torso (a round cap, no ink across the top, or the first 15 % clipped to the torso
   mask)? Crow lesson "Arms: one shape, no joint".
2. **`person()` crash**: `assistant(...)` raised `TypeError: 'bool' object is not callable` at `if not tool_front: tool()` (fish_cast
   line ~1914) when called with no tool. (Seen 15:45; may already be fixed.)
3. B needs, for the tug in shot 11, an arm whose hand is held by another person's hand: I will pass `hand=` points and draw the
   puller's ball hands over the hero's with `hold`; nothing new needed unless you prefer a joined-hands helper.
4. **curly_hair crash near the frame edge**: `hero(p, hx=30..120, 820, 205, yaw=140, ...)` raises TypeError in D.dome (R None) from curly_hair/form_m; at hx 540 it works. B works around it by drawing at x 540 and shifting the plane.

## From Artist C (2026-12-10)
1. **Newcomer's hair**: the brief for 31 says "short dark bob"; OUTFIT['newcomer'] has hair='long'. I followed your model (long). If the bob is wanted, only OUTFIT needs to change; my shot picks it up on its next build.
2. **notebook(view='back')** still shows a faint MY 5-YEAR PLAN through the back cover (seen on the newcomer's book in 31). I paint her plain kraft book myself (shots_C.plain_book), so nothing is blocking; for 25 I use view='back' while he holds it, and the ghost title is visible there too. A clean back cover (no title) would help.
3. **Workshop renders reused**: I render Workshop() with my own cam_at framings (and cy offsets for the whiteboard shots 20, 22) and cache them keyed on fish_cast.py's hash. Any edit to fish_cast.py re-renders my 14 plates (~8 s each) - please batch edits.
4. **person() at near-profile yaw (60-90)**: the hair mass covers most of the face on the hero (curly_hair) at yaw > 70: in 25 (profile at the dusk window) only the eye and nose tip show. A profile-friendly hairline (hair stops behind the temple at high yaw) would let 25 read as a true profile.
