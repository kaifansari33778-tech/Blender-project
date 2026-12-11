# two_frogs v3 - LOOK FIX (lead, 2026-12-11). Read before drawing anything.

The user rejected v2: "This is not how it's made in our style." The voice, timing, captions text, shot list, beats and
gags stay. The PICTURES are redrawn in the real house look. Study these first, side by side with our v2 sheet:
- agents/artist/frames/pair_0.jpg .. pair_3.jpg and agents/artist/frames/<id>/sec_*.jpg, full_*.jpg  (the reference channel)
- video/crab_pulls/lookdev/*.png, lookdev/sheet*.jpg, video/crab_pulls/cover.png, video/genius_habits/cover.png (our approved bar)
- video/two_frogs/work/lead/v2_sheet.jpg (what was rejected)

## What was wrong in v2 (do not repeat)
1. Soft painterly gradient blobs with thin or missing outlines. Sets had NO ink at all.
2. Blur and bokeh everywhere: blurred foreground ground, blurred backgrounds, haze and glow over figures. The reference is SHARP edge to edge.
3. Muddy, dark, brown-black pit, low contrast, dull olive frogs, a large share of the frame near black.
4. Sets were textures (noise, pebbles, moss mush), not ILLUSTRATED places with shapes you can name.
5. Faces too small or hidden; frog bellies as pale blobs; see-through bodies.

## The house look (what every frame must have)
- INK: a thick, even, warm-dark outline (#2a1d1f-ish, about 6-9 px at 1080 wide for figures, 4-6 px for set shapes) on EVERY shape:
  frogs, sacs, eyes, leaves, rocks, roots, pit rim, clouds, tree trunks. Inner detail lines thinner.
- COLOUR: clean flat fills, ONE soft core shadow per form (cel style, soft-edged), a small specular highlight on wet frog skin and eyes.
  Saturated but not neon: frog 2 a clear leaf green, frog 1 a soft grey-olive that still reads, the crowd each a strong distinct colour.
- SHARP: no blur, no depth-of-field, no bokeh, no haze or glow over characters. Depth comes from overlap, size, a slightly lighter
  and less saturated far plane, and line weight - never from blur.
- LIGHT: one warm low sun behind (depthlight), shown as a rim line of light on the edges and a soft light shape, not a fog.
  Daylight readability: sky with clean outlined clouds (like the crab sky and pair_2), never a beige wash.
- SETS: illustrated, readable at phone size. The forest: outlined trunks, ferns, mushrooms, grass tufts, a mossy log. The pit: an
  earth wall drawn in layered strata BANDS with outlined stones and roots (like the crab bucket's clean metal wall), a clear rim lip
  with grass tufts, a puddle drawn as a flat shape with a reflection line. The pit floor is mid-tone damp earth, NOT black.
  Darkness in the pit is a gradient of colour (warm brown -> cool teal-violet), never near-black over a big area.
- FACES: Historically faces - big readable eyes with pupils and catch-lights, bold brows, a clear mouth shape; the frogs' faces read at
  270x480. Characters big (hero 35-60% of width), chest-up equivalent, overlapping.
- CAPTIONS stay as built (the renderer draws them).
- Check every frame at phone size (270x480) next to pair_0/pair_2: if ours looks softer, darker or blurrier, it is not done.

## Process for v3
1. LOOK GATE (Artist A, first): 4 lookdev frames at 1080x1920 in video/two_frogs/lookdev/ -
   (a) shot 1: the two frogs hopping in the forest; (b) shot 8: the crowd jeering at the rim, bullfrog sac out;
   (c) shot 17: frog 2 in the pit looking up, smiling, crowd small at the rim; (d) shot 43/45: a person in their pit, people at the rim.
   Plus lookdev/sheet.jpg (all four + the matching pair_0/pair_2 crops). The lead approves the look before any shot is rendered.
2. Then A, B and C redraw their shots in the approved look, using A's restyled cast and set functions. Old parts are moved aside.

## LOOK APPROVED (lead, round 2): lookdev/sheet.jpg, frames a-d.
The bar for every shot is lookdev/a..d_*.png. Worked code: work/A/lookdev.py (frame_a..frame_d, rim_crowd, shout_mouth, v_brows,
sad_brows) and the cel set kit in build/frogs_cast.py (cel_draw, cel_layers, inked(grad=), sky/cloud/hills/treeline/canopy/trunk/
fern/mushroom/tuft/log/stone/puddle/ground_cel, soil_marks, pebbles, root_cel, leaves_cel, grass_band, contact, figure_light,
pit_up_cel(dense=), rim_below_cel, gold/GOLD_SKY/sun_glow). Staged frogs: A.paint_staged(..., Lw=(-.35,.5,.8)).
People: doodle.person + figure_light(), chest-up, never a full-body bean.
Small notes carried into the shots: frog 1's eyes must read as eyes (not goggles); keep faces at least as big as in the lookdev;
fill the empty wall band between rim and hero with roots/stones/the hero's own overlap; story sun sinks shot by shot.
No blur, no haze over figures, no near-black areas, ink on every shape.
