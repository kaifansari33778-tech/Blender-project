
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
