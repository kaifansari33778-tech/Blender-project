# Historically depth and light: measured study (2026-12-07)

Why: the user said our army redraws (shots 8, 10, 13, 18, 20) have "no depth, no aura, no smoothness, no such lighting", and that the characters are generic kit figures pushed into scenes.

Method: eight reference frames pulled at full size (1080x1920) from reference/shorts with ffmpeg: BteeqtodOng 62, 24, 52, 80 (+66), mvdD6aMkxyE 26, 44, and 4JTpX2wPYu4 0, 14. These are in video/army/work/lookdev/refs/. Each was measured beside our previous stills (video/army/work/stills/shot_18, 13, 10, 20, 08) with video/army/work/lookdev/measure.py. Two hand-picked boxes per frame: "far" (background plane) and "char" (the hero). Raw numbers are in measure.json; the sheet is video/army/work/lookdev/diagnosis.jpg.

## Numbers

| measure | references (8 frames) | our previous stills (5) | what it means |
|---|---|---|---|
| Hero ink width (px at 1080 wide; distance-transform ridge of L<22) | 10-20, median 14 | 6-8 | Our line is half as heavy. |
| Far-plane ink | 4-10 (B_62 5.6, B_80 6, 4J_0 8) | 4-26; shot 18's far line (10) was thicker than its hero line (8) | The reference thins and lightens line with depth; we did not. |
| Ink colour (mean RGB of the ink cores) | (17-52, 20-47, 17-59): near-neutral dark | (34-67, 18-37, 19-35): purple-red | The reference ink is almost neutral. |
| Hero cloth chroma (Lab) | 5-21, median 11 | 16-33, median 22 | We were twice as saturated. |
| Far chroma | 8-32, median 14 | 19-45, median 34 | Our distance was the most saturated part, so it would not recede. |
| Soft-gradient share on the hero (pixels with 0.15-2 L/px) | 0.33-0.52, median 0.44 | 0.22-0.35, median 0.29 | Their forms are painted with gradients; ours were flat cel. |
| Face lightness (median L of the face) | 67-92; B_52 back-lit face 67 | 96-100 | Their faces sit in light and shade; ours were paper white. |
| Face soft share | 0.33-0.40 | 0.11-0.24 | Same as above. |
| Far vs hero contrast (L std) | B_24 6.5 vs 21; 4J_14 7.6 vs 32; others about equal when the far plane is a busy prop | 4.5-20 vs 24-32 | Haze takes distant contrast down to a third or a half. |
| Far-plane blur (equivalent Gaussian sigma of the strongest edges) | 0.8-1.5 px; skies 3.3 | 0.9-3 | They do NOT blur the background much. Depth comes from haze, value, overlap and rim light. Only the sky and the lens foreground go really soft. |
| Corners vs centre lightness | about equal (63/36, 48/55, 51/46, 37/46, 60/50) | shot 18 22/48, shot 08 11/37 | Our heavy vignette made the frame dark and cramped. |
| Top vs bottom lightness | the top is usually brighter (sky): 68/29, 81/41, 56/19 | about equal | Their brightest area is behind or above the hero. |
| Bloom (halo round the brightest 0.7% minus the median) | -8 to +22 | -14 to +8 | They glow round suns, windows and bright rims. |
| Blacks (5th percentile L) | 0-1 (deep ink), one at 9 | 2.7-7.5 | Our ink and darks were not deep enough. |
| Noise | 0.05-0.09 (compression only) | 0.02-0.04 | No grain in either. Never add grain. |

## What the eye sees (from the crops at 1:1)
- **Light:** one strong source, usually behind or beside the hero (sunset sky, sea, window). Forms facing it get a warm rim 8-20 px wide that eats into the dark outline: the line goes light on the lit edge (B_24 hat). The side toward us sits in soft mauve or warm shade. Shadows are one crisp shape PLUS a broad soft gradient over the whole form. A flat cel block alone is not enough.
- **Depth planes:** 4-5 planes. Sky (painted, soft, brush-like clouds), far land (hazy, light, low contrast), middle props (clean but thinner line, muted), hero (heavy line, full value range), and sometimes a near element at the lens (the hat brim in m_44, the rail in B_62).
- **Character drawing:** few, big, readable shapes. Faces are simple, expressive and set in light. Costume shows 2-3 telling pieces (epaulettes, cuffs, crown). Every pose acts the line: the hand on the hip, the head tipped back.
- **Smoothness:** clean anti-aliased edges, a slight overall softness, no texture noise, and gradients without banding.

## The five biggest differences
1. Line weight and colour: the reference uses 14 px near-neutral ink on the hero and 4-8 px lighter ink in the distance. Ours was 6-8 px purple-red everywhere.
2. Saturation: ours was twice the reference's in both cloth and distance.
3. Soft painted gradients: the reference covers 44% of the hero area, we covered 29%; their faces sit at L 67-92, ours at 96-100.
4. Value and light placement: the reference puts the brightest area behind the hero, with glow and almost no vignette. Ours were dark at the edges, with small hard lights.
5. Depth by haze and contrast: the reference's distance has a third of the contrast and is muted. Ours was as sharp, busy and saturated as the hero.

## The passes built from this (agents/artist/kit/depthlight.py)
- `Plane` + `compose()`: one premultiplied layer per depth plane, with per-plane `blur` (far 1.5-2.6, lens 6-10), `haze` (a scalar or a per-pixel map), `haze_col` and `desat`.
- `form()`: one call paints one form.
  - Flat colour, then a soft dome gradient (normals from the distance transform of the shape), then ONE hard core shadow (a terminator with a 1-2 px edge).
  - A cool or warm bounce in the shadow, and a rim band just inside the ink on the side facing the light (`rim_px`).
  - Metal is an environment reflection (`env` = sky, horizon, ground) plus `spec`.
  - Contact AO is painted under the form (`ao`, `ao_r`), then the ink.
- `Plane.ink_k`: line weight by depth. Hero planes ×1.15-1.2 (lands at ~11-16 px); far planes are drawn at 3-8 px in a tint of the plane colour.
- `silhouette_rim()`: back light eating the outline on the lit side of a whole plane.
- `rays()`: god rays, a radial smear of the visible sky minus the occluders away from the sun.
- `bloom()` (three blurs, screened), `glow()` (sun, fires), `haze_band()` (a horizon layer), `vignette()` (light, ≤ .18), `tone()` (black point so the ink reaches L 1-3, gentle contrast, saturation), and `soften()` (a 1 px smooth finish; never grain).
- Helpers: `spline`, `taper_poly` / `Plane.stroke` (tapered brush strokes for folds, hair and beard locks), `cloud()` (painted cumulus), `eye()` (the house detailed eye with a mood lid), `ball_hand()`.

## Results on the two redrawn shots (same measure.py boxes)
| | hero ink | cloth chroma | soft share | far chroma | blacks p5 |
|---|---|---|---|---|---|
| shot 18, before | 8 | 21 | .33 | 35 | 3.5 |
| shot 18, new | 10.8 | 18.5 | .52 | 16.5 | 2.4 |
| shot 13, before | 6 | 28 | .22 | 30 | 2.7 |
| shot 13, new | 10.8 | 19 | .44 | 30 (army robes) | 4.3 |
| references | 10-20 | 5-21 (11) | .33-.52 | 8-32 | 0-1 |

Cloth chroma is still above the reference median (the user asked for rich colour in 13). Blacks are still a few L above the reference.
