# Reference motion measured frame by frame (Choreographer, 2026-12-05)

Two reference Shorts at their real 60 fps: S = Suiyang `vEt2gMQmBJo` (5680 frames), G = Paraguay `gnhlnzT18s8` (5017 frames).
Done to check the Gemini notes (`reference/analysis/*_gemini.md`) and `agents/REFERENCE_MOTION_RULES.md` against the pixels.

Tools, all in `work/measure05/`:
- `framescan.py <id>` - every frame: camera transform against the previous frame (ECC affine on a 270x480 grey copy; zoom, pan, tilt), then the residual after removing the camera (share of pixels changed, its box). Output `scan_<id>.npy`.
- `analyse.py` - drift per shot, still stretches, spacing of drawing changes.
- `strip1.py name id t0 dur [crop] [tile]` - every-frame strips with frame numbers: `s1_*.jpg`.
- `pupil.py` - pupil centroid per frame in a crop.

Frame numbers below are frames of the reference video (t x 60).

## 1. Pose swaps (strips `s1_g_shirt`, `s1_g_thumb`, `s1_s_droop`)

| Move | Wind-up (old drawing) | Swap | After the swap |
|---|---|---|---|
| G coat rip, f1401-1436 | f1416-1422 (7 f): the whole drawing shrinks and sinks, smoothly on every frame | 1 frame (f1423), new drawing appears small | grows f1423-1428 (6 f) to about 104 % (peak f1428-1429), settles f1429-1433 (4 f) |
| G thumbs-up, f2487-2522 | f2502-2506 (5 f): rifle drawing tilts down and shrinks, every frame | 1 frame (f2507) to the new drawing at about 60 % | grows f2507-2513 (6 f) to about 104 %, settles by f2516 (3-4 f) |
| S droop, f117-152 | f128-132 (5 f): sword drawing tips back, every frame | 1 frame (f133) plus a camera jump | head bobs up f134-139 (6 f) and back f140-146 (7 f); stomach lines and the STARVE word pop at f145-148 |
| S face in the reaction box, f423-434 | none | pops from a dot | grows f423-430 (8 f) to its peak, settles f430-433 (3 f) |

- **Swap: 1 frame, always.** No in-between drawing in any of the four.
- **The wind-up and the settle are whole-drawing transforms (scale, tilt, slide) on every frame at 60 fps**, not stepped. Only the drawing id changes once.
- **Overshoot: about 4 % of the figure's height** (by eye on the strips, 8-10 px of a 230-250 px figure in the tile), settle 3-4 f after a 5-6 f grow. On the big beats the new drawing grows from about 60 % (a squash-pop), not from 100 %.
- Wind-up: 5-7 f, shrink/sink or tilt-back of the old drawing.

## 2. How long drawings are held (ones, twos, threes)

- After removing the camera, the residual changes on **almost every frame** in moving stretches (spacing 1 between change frames: 4682 of 4777 in S, 4095 of 4180 in G). That is the smooth camera and the smooth transforms of drawings, not new drawings.
- Drawing ids themselves are held long: a face is the same drawing for 2 s (S f744-863), mouth drawings for 6-12+ f (G f960-995).
- The only clearly stepped cadences found: **background water and a falling-body loop on fours** (15 a second) in G 76.0-83.5 s (72 of the 85 isolated change spikes in G are 4 f apart); the 69 % -> 70 % ticker at G 77.6 s changes every 4 f.
- So "on twos/threes" is true of **drawing ids and loops of drawn cycles** (12-20 a second, here even 15). It is **not** true of camera, slides, pops, wind-ups or settles: those are on ones.

## 3. Blinks, breath, eyes

- **Blinks: none seen.** S soldier face held 2.0 s (f744-863, every frame): no blink, the face drawing never changes. G Lopez face f912-1031: no blink. The Gemini figure (3 f every 2-3.5 s) is not confirmed by these strips; it may come from other shots. Kept in our plan because the brief asks for it, at the low end (3 f, about one per held shot).
- **Breath: not measurable.** No vertical pulse was visible on the held faces; the push-in hides anything under about 1 %. Kept at 2 % (the brief's number) as a slow sine.
- **Eye darts are smooth pupil slides, not swaps.** G binoculars f1836-1931: the pupil wanders about 30 px in 1.5 s at 1-3 px a frame, with short stops (f1884-1899 still within 1 px). Our `eyes` channel is stepped; for darts in long holds the Artist may slide the pupil 2-4 frames rather than jump.

## 4. Camera

- **Drift never stops.** The camera moves on 99 % (S) and 96 % (G) of frames. Per-shot median zoom speed: median **3.8 %/s (S), 4.4 %/s (G)**; only 3 of 36 shots have a median under 0.5 %/s (a calendar, a 0.9 s shot, a crate hold at 1.6 %/s).
- Typical push after a cut **eases out**: S 12.4 s starts at 36 %/s and falls to 14 %/s in 0.8 s; G 31.0 s goes from 18 %/s to a stop over 40 f, then 5 f of full stillness.
- Pans when panning: median 33-42 px/s.
- **Full stillness is short:** runs of 6 f or more with no camera move and no residual: S 17 runs, median 10 f, longest 25 f, 3.4 % of the video; G 13 runs, median 15 f, longest 79 f (1.3 s), 5.5 %.

## 5. Shake and bumps

- G 45.3 s (weights crush the soldier): a **vertical jolt, not random jitter**: down about 5 px a frame for 3 f (about 15 px) then back up about 5 px a frame for 5 f. 8 f in all.
- S 7.0 s ("OH HELL NO" box): one jolt of 16-20 px over 2-3 f together with a 4-6 % zoom jump, then the box grows.
- G 77.8 s (gunshot) and S 89.1 s (CRITICAL HIT): no camera shake measured above 3 px; the "jitter" there is in the drawings.
- So: shakes are 12-20 px, 3-8 f, one or two direction changes. The build's decaying two-sine jitter (23/29 Hz) at 12 px over 8 f is close in size and length but busier in direction than G 45.3.

## 6. Numbers for the plan (what we copy)

| Thing | Reference | Our 15 s plan |
|---|---|---|
| pose swap | 1 f | 1 f (stepped `drawing`) |
| wind-up | 5-7 f, whole drawing shrinks/sinks or tilts, smooth | 5-6 f anticipation drawing + 3-5 % eased sink (laugh, strike) |
| overshoot | about 4 %, grow 5-6 f then settle 3-4 f | lands 4-5 % (scale) or 3-14 px, settles 5-8 f (`snap`) |
| drawing hold | ids held long; drawn cycles on fours | ids on threes (twos on the strike shot); mouth/laugh cycle 6 f; walk 12 f |
| transforms | every frame | `smooth` includes x, y, dx, dy, sx, sy, scale, rot_add, alpha |
| drift | 3.8-4.4 %/s, never stops | 2-5 %/s except the shots the Director locked (3, 6, 8) |
| stillness | median 10-15 f, longest 25-79 f | longest 22 f |
| shake | 12-20 px, 3-8 f | 12 px, 8 f on the strike only; a 15 px 1-f bump on MUSASHI |
| blink | not seen | 3 f, 7 in 16 s |

## 7. Limits

- ECC on a 270x480 copy: per-frame zoom under about 0.02 % is noise. Residual includes parallax layers and compression.
- Overshoot sizes are read by eye from 160 px tiles, about +-1 %.
- Only two Shorts; blinks and breath may exist in shots not stripped.
