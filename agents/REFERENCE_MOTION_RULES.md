# Reference motion and look rules (from Gemini watching the reference in motion, 2026-12-05)

Source: reference/analysis/vEt2gMQmBJo_gemini.md (Suiyang) and gnhlnzT18s8_gemini.md (Paraguay),
made with tools/viewer/gemini_view.py + tools/viewer/analysis_checklist.md. Timestamps in those
files are approximate; method findings are strong. These rules OVERRIDE older rules in the
guides where they conflict (notably the "8-14 frame eased in-between for every pose change" rule).

## 1. Drawing swaps, not rubber tweens  (biggest change)
- A change of pose, hand shape, expression or prop grip is a SWAP to a new drawing in 1-2 frames,
  with no in-between frames. Never morph or bend a rig through a pose change.
- The drawings change at about 12-24 per second ("on twos/threes"); only the camera, sliding
  layers and pop-ins move smoothly at 60 fps.
- A small action gets a snap: the new drawing lands slightly past its rest (overshoot of a few %
  or a few px) and settles in 4-8 frames. A kick or strike gets a 4-6 frame anticipation drawing first.
- Hands: 4-finger cartoon gloves, about 30% of head height, swapped between poses (point, grip,
  fist, open palm). A prop is fixed to its hand drawing and never drifts.

## 2. Rigid body, acting face and hands
- During talking/holding shots the torso, legs, armour and costume stay rigid. Eyes, brows, mouth,
  hands and the head do the acting.
- Secondary motion: hair, coat tails, ribbons trail the head/body by 2-6 frames.

## 3. Holds are never dead
- Something changes at least every 0.4-0.5 s: blink (3 frames closed) every 2-3.5 s, eye darts,
  a 2-3% breathing pulse (vertical scale), slow camera drift that never stops.
- Lip sync for spoken lines: 3-4 mouth drawings toggled on the voice's energy.

## 4. Big changes
- Stand/sit/fall/death/state change: hard cut or 1-frame swap to a new full drawing.
- A small distant figure falling may be one rigid pose that rotates and drops.
- Marches/walks: a slide with a small step bob, not a full walk cycle.

## 5. Look: hard cel shading, clean
- Hard-edged shadow shapes covering 20-30% of the character (one side, under chin, under
  clothing folds); no soft airbrush on characters. A simple oval cast shadow on the ground.
- Bold black outlines. Clean image: no grain or noise.
- Palette per scene; colour shifts with the mood of the story (e.g. bright to deep red when it
  turns violent). Strong contrast between characters and sky.

## 6. Camera
- Always a slow drift. Punch-in of about 10 frames with a fast ease-out on a punchline.
- Shake only on impacts, gunshots, shouts: 10-15 px for 3-8 frames, or a 1-frame directional bump.
- Transitions: mostly hard cuts on the word; a few spin/whip transitions (8-12 frames), object
  wipes (something passes or fills the lens), match cuts.

## 7. Pop-ins and graphics
- Signs, labels, bubbles, counters: scale 0 -> 110% -> 100% over about 6 frames.
- Thick-stroke white text with black outline; game/UI overlays allowed as jokes.

## 8. Staging in 9:16
- Main acting in the upper 60% of the frame; captions at 65-75% height; nothing important under them.
- Foreground layer (crowd heads, gate edges, a hand, a weapon) for depth; leaders low-angle,
  maps and overviews top-down.
- A hand entering from the edge comes with its sleeve and forearm (properly drawn, sized like a
  real arm); never a thin tube or a floating stump.

## 9. Violence
- Strong hits get flat red blood splashes and pools, silhouette on the killing blow, X-eyes,
  impact sparks (2-frame spiky yellow-white star). Cartoon, not realistic.
