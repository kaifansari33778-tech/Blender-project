# The Artist: working rules

Trained 2026-12-03 from web research (four files in `research/`), a 200-point checklist and a second-by-second study of five Historically Shorts (`02-checklist-and-analysis.md`).

Kit files (`kit/`): `doodle.py` (the character), `places.py` (places, props, light), `frames.py` / `sheet.py` (worked examples), `mithridates.py` + `mithridates_demo.py` (the Mithridates cast and places), `grade.py` (the approved colour grade), `gags.py` + `gags_demo.py` (reaction faces and gag overlays, see "Drawing gags" below).

## The look in twelve lines
1. Head: a near-perfect circle, pure white, no nose, no ears. One large crisp light-grey shadow shape on the side away from the light, and a crisp shadow thrown down the face by the hat or hair. The lit part stays pure white in every scene, dark ones too.
2. Face: two upright black ovals set wide apart (every expression is that same oval cut, stretched or closed; never a second eye design), short tapered brows, a small mouth. Features slide and squeeze when the head turns; the outline stays a circle. In profile an open mouth breaks the circle.
3. Body: a pear, narrow under the head and widest at the belly, about 2.5 heads tall under the head (head radius 100, ground at 600 in body units; the Critic measured the reference at 2.4 to 2.5). A child is made with a shorter body and `foot`, never a smaller head ratio trick alone. No neck. Small dark shoes; legs only with short tunics.
4. Arms: one smooth tube from the side of the body, a cuff or a bell sleeve, a hem line and a dark sleeve mouth the hand comes out of, then a white hand with the body's dark outline, separate rounded fingers and one grey shadow shape.
5. Line: dark purple-brown, never black. Outer contour about 5% of the head width; inner lines about half; background lines thinner again and in a darker shade of what they outline. Strokes taper at the ends.
6. Colour: flat fills, one shadow shape with a crisp edge, shadows pulled toward purple-blue, a slight darkening toward the bottom of a body.
7. Costume tells who it is: one hat or hairstyle, one or two clothing pieces (sash, belt, coat panel, stripes that curve round the body).
8. Places are real spaces: a room in perspective with patterned wall, wainscot, floor boards or tiles, windows; walls built stone by stone; sky with shaped clouds. Never a flat colour card behind a figure.
9. Light is its own last layer: a colour wash, a glow at the source, beams, a light vignette, and the grade's form light, sun shafts and colour mood. NO grain, no noise: the picture is smooth (user, 2026-12-04). Close-ups put the place out of focus.
10. Views are mixed: front, three-quarter, profile, back, looking up, looking down; a low camera with a big foreground back for power.
11. 9:16: main face in the upper half, nothing important under the caption line, caption in heavy rounded white capitals 42 px high with a solid black edge about 6 px and a soft glow, top of the first line fixed at y 1321, centred, at most two lines; the key word in red, or the whole phrase enlarged 1.5 times. The caption never moves, so hands, faces and props are staged out of y 1290 to 1440.
12. Devices: maps where the lands have faces, game-screen overlays (bars, rank tags, arc text) over a real place.

## Mistakes already made (do not repeat)
- Body wider than the head with shoulder bumps: looked like a gingerbread man. Keep the top of the body narrow.
- Soft blurred shading: the reference edge is crisp.
- Fingers spread like a fan with gaps: fingers lie together, parted only by thin lines.
- Angry and sad brows swapped (inner end low = angry, inner end high = sad).
- Hair fringe or a low cap over the eyes.
- A caption placed across hands or props.
- Tilting a wall with a perspective matrix turned it into a floor: draw the wall flat and show the low camera by placing and size.

- (User, 2026-12-03) Arms had a visible border where they met the body, white cuffs, and were too long for the body. Now: the sleeve joins the body with no line at the shoulder, no cuff unless the costume needs one, the arm is short (wrist about level with the belly) and the hand a little smaller.

- (User, 2026-12-03, replaces the earlier "remove hand outline") **"Outline like reference"**: hands carry the same dark outline as the body, separate rounded fingers drawn with that outline, and one grey shadow shape. The Critic found every reference hand has it and ours faded on pale grounds without it.

- Stiff, upright, symmetrical figures: the reference tilts the head, leans the body and swings the belly toward where the figure faces. Use `rot`, `head_rot`, `head_dx` and the body `turn` in every pose.
- Thin crescent shadow on bodies: the reference shades a large part of the body in one shape.
- Pale thin background lines: background lines are dark and about two thirds of the character line.
- A lighter patch at the shoulder where the arm joins: the body's shading must carry on over the join.

- (User, 2026-12-03) "Fix cloth detail": every costume now gets cloth pieces from the kit, never a plain bean: `folds` (hem folds with shadow wedges), `creases` (pull lines from the arms, roll at the waist), `hem` (trim band), `open_coat` (shirt, lapels, front edges), `mantle` (fur collar with ermine spots), `trim_front`, `fringe_sash`, plus belt, collar, apron. Keep a fur collar between the shoulders: drawn wider, the arms cut it and it reads as a white bib.

## Known weak points (2026-12-03, before the user's review)
- Hands in complex poses (praying, holding paper) are still stiffer than the reference.
- Hair is basic: fringe, bowl, curls, long. The reference has sculpted, shaded locks.
- Caption font is Arial Bold; the reference uses a rounder geometric face.
- Map coastlines are plotted by hand from memory and are rough.

## After the Critic's first review (2026-12-03)
The Critic refused the first six test frames (`agents/critic/work/artist_review/REVIEW.md`). What changed in the kit, and must stay:
- **Our own designs.** A frame, costume, wall pattern or device that can be traced to one reference video is a blocker. The "years served / rank" screen, the brown flat cap on the taster and the red wall with the curved net were dropped. Devices are invented per story (the chat screen in test 6 is ours).
- **Light goes on the place, not on the people.** Order in every frame: place, then wash, glow and vignette, then the characters, then the grade (form light, light map, shafts, curve, mood), then the caption. No grain (user, 2026-12-04). A wash over the characters turned the heads grey.
- **Shadows are crisp shapes**, on heads, bodies, hair, hats, cloth and the ground. No blurred shading on characters.
- **Hair** stands out past the head circle, in three flat tones (base, one shadow shape, one light streak), with tapered locks.
- **Cloth**: folds and pulls are shadow shapes with one short root line. No thin forked ticks, no stitch marks on sleeves.
- **Background line** is 9 px (was 6.5); big building edges take the character ink. Day scenes need real darks: a dark gateway, dark trees, a dark foreground shape.
- **Rooms are seen a little off-centre**, and two guards are never mirror copies.
- Backups of the kit before these changes: `kit/*_before_critic.py.bak`.

## Round 4: the Mithridates job (2026-12-03, not yet reviewed by the Critic)
Kit backups before this round: `kit/doodle_before_mithridates.py.bak`, `kit/places_before_mithridates.py.bak`. The old test frames (`out/test_*.png`) were re-rendered with the changed kit.

Added to `doodle.py` (general, reusable):
- Hair: `wild` (a mane swept up off the brow), `tuft`, `short`, `bun`, `bald_sides`, `gaul` (spikes), each with its own back view; colour `silver`. `_turn_hair` now covers the back of the ball and clears the facing side in every turned view, for every style.
- Face: `marks=("mole", "wrinkles")`, `brow_w`, `moustache=<hair colour>`.
- Headwear: `diadem` (cloth band, knot and two ends; the knot moves to the back of the head as it turns), `fillet`, `veil` (with `stephane`), `kyrbasia`, `phrygian_helmet`, `montefortino`, `crest_helmet("fore" | "cross")`.
- Body: `skirt=True` (short flared tunic), `legs=None` (bare legs), `shoe="shoe" | "boot" | "sandal" | None` drawn by `shoe_path` (heel, arch, toe pointing the way the figure faces; front view toes out), `foot=` (ground line, for children), `leg_fx` (`leg_checks`, `leg_zigzag`), `back` passed to clothing as `info["back"]`. `info["cx"]` now moves WITH the face (it moved the wrong way before; the crown gem too).
- Arms: `bare=True, short=True` gives a short sleeve with a dark mouth over a bare arm.
- `person(behind=, over=, front=)`: hooks for a cloak behind the body, a cloak over the back, a shield in front.
- Cloth: `wrap` (himation; `curved=True, stripe=` for a toga), `chlamys` + `cape`, `pleats`, `overfold` (peplos), `cuirass`, `pteruges`, `mail`, `torc`, `baldric`, `pelt`, `zigzag`, `clavi`, `girdle`.
Added to `places.py`: `hand_line` (bowed, tapered, uneven weight: use it instead of `c.drawLine` for every background edge), a rebuilt `stone_wall` (uneven courses and blocks, joints with gaps, cracks, darker toward the bottom), `column`, `meander`, `tree`, `rock`, `moon`, `stars`, `campfire`. `room()` floor lines and edges now use `hand_line`.
Story file: `kit/mithridates.py` (cast through `actor()`, props, places, map), worked examples in `kit/mithridates_demo.py`.

Learned this round:
- A place returns anchors and, where furniture stands in front of people, a `front(c)` to draw after the figures (workshop bench, fortress table, foreground column, foreground tree). Drawing the table inside the place put a man on top of it.
- Clothing meant for the front (`trim_front`, knots, brooches, torc) must check `info["back"]`; a front band showed on a courtier's back as a tie. Use `front_only()`.
- A white fan crest reads as a chef's hat at phone size. Crests are red or black.
- Hard boxes for a land's extent show as ruler edges on a map; use smooth shapes clipped to the land.
- The poison green (`#a8e04a`) is used for nothing else; plants are dull olive.
- A diadem band drawn at full width sticks out past the brow in profile like a visor: it stops at the head edge on the facing side.
- Model sheets need a row pitch of at least 580 px at s = .56, or labels sit on the next row's helmets.

Still weak (my own judgement):
- Profile heads: the hair meets the face on one hard arc, and the diadem still reads a little like a visor.
- Bare legs are two white posts; knees and calves are not drawn. Robes are better but the big purple robe is still one dark mass at close range. (Fixed in round 10.)
- Character line is still nearly one weight (the Group contour); only background lines vary.
- Column capitals are stacked slabs with small scrolls, not a convincing Ionic capital.
- The low-angle general is a keystone stretch of a front-built figure, not a real up-shot.
- The wide map is honest geography, so the Black Sea is small in a tall frame; coasts are plotted from memory (Crimea too fat, Aegean coarse).
- Sitting, kneeling and lying figures are not built: the king stands before the throne, the sleeping boy is a turned standing figure under a pelt.

## Round 5: after the Critic's STOP on the Mithridates stills (2026-12-03)

Rules that came out of it (do not repeat the faults):
- A body that only stands is not a cast. Every figure gets a `stance` (the whole body) as well as a `pose` (the arms). In one frame no two figures share a stance, and the main figure's spine is off vertical.
- Sitting, kneeling, lying and riding are real bodies: `stance="sit" | "sit_front" | "sit_ground" | "kneel" | "kneel2" | "lie_back" | "lie_side"`, and `rider()` for a horse. Never fake them by turning a standing figure or by a blanket over a tube.
- A long robe has no legs to bend, so for those stances the robe is cut at the hip and the lap and shins are drawn as cloth round each leg, OVER the body, with the hip joined without a line.
- Check every new body as a black fill at phone size: the limbs must read with no inside line.
- A lying figure on dark ground needs something pale under it (a fleece, a sheet) or it disappears in grey.
- Hands: the hand is drawn in two layers, base then prop then thumb or finger lobes, so the prop passes through the hand. The open hand is a mitten (fingers together, short dividing lines), never a fan of points.
- The outline is heavier on the shadow side: the contour is stamped three times toward the shadow (about 6 px lit side, 14 px shadow side at s = 1).
- The diadem and any ribbon are clipped to the head circle: they follow the skull and stop at its edge. Hair meets the face with two uneven curved locks, never one clean arc and never saw teeth; no loose ticks on spikes.
- Republican Roman helmets have NO brim: a bowl to the brow, a top knob, cheek pieces, and a neck guard at the back only (a small lip behind the head in a turned view, a short flare low down from behind).
- No clear glass and no corks in 63 BC: poison lives in a stone alabastron, a clay bottle with a wax plug or a lead pot (`bottle()`); what is inside is shown by a green drip and glow, not through the wall.
- An ancient cell door is plain planks in a square stone frame with a wooden bar: no arch, no iron bands, studs or hatch, no wall chain.
- A low camera is never a stretch of the figure. It is made by placing: horizon low, the subject high and big against sky, smaller figures lower down, and a dark foreground shape (`foreground()`) we look past. Both eyes show in a three-quarter head.
- The limbo is never purple or violet (the lead's rule, because a reference video puts its poison king on purple). Default teal; `LIMBO` lists the other allowed colours; a purple hex is turned to teal.
- Map labels: only names the script speaks. "CRIMEA" on the peninsula, the fortress an unnamed dot (`dots=("fort",)`), no "KERCH", no "SINOPE".
- A wide map of Rome to Pontus is 2.5 times wider than tall, so north-up it can never fill a tall frame. `view="wide"` turns it 38 degrees (with a north arrow) and lays it on the king's table, whose near edge and props fill the lowest fifth; `view="tall"` turns it 62 degrees and fills the height, but Italy is then hard to know. `view="flat"` is the old north-up map.
- The lowest fifth of every frame holds part of a figure, a foreground shape or story detail. Places return `front(c)`; `foreground(c, kind)` gives grass, rocks, spear-and-helmet silhouettes, bars, a drape, jars.
- At least half the frames are medium or closer: the main figure about 2.0 scale, head near y 700, body running out of the bottom.
- Sample captions are real words of the script in their order; red on one word in at most one frame of four.
- A fresh `actor()` costs 0.1 s (small) to 1.4 s (s = 2.1); a place 0.4 to 1.2 s; grain 0.4 s. Never draw them fresh per frame at 60 fps: keep the place as an image and use `actor_cached()` (about 2 ms a figure, a whole frame about 7 ms).

Still weak after round 5 (my own judgement, not yet seen by the Critic):
- Stances on robed figures are a lean, a hip shift and a belly curve; the robe hides the legs, so "stride" and "lean in" differ less than they do on a soldier.
- Seated robes lose their hem band and pleats on the lap and shins (plain cloth round the legs).
- The pinch hand hides most of a small bottle; the taster's "cower" hands sit on his face.
- Throne hall is still close to centred; only the fortress room is clearly off-centre.
- Hair in a three-quarter head still covers a lot of the far side of the face; the Gaul's locks read as blobs.
- The wide map is a compromise (see above); Italy is a leaning boot.
- The horse is one drawing with three leg sets; the rider's far leg is not shown.

## Round 6: the scene library (video/mithridates/build/scenelib.py, 2026-12-04)

What I added (full list and examples in `video/mithridates/build/SCENELIB.md`):
- Kit:
  - Eye states `up`, `down`, `left`, `right`, `camera`. The glance shifts are 16 / 11 / 13 px at s = 1: at 8 px "up" did not read at phone size.
  - Poses `raise` (the bowl at eye level, the other hand on the lap) and `lap` (both hands on the knees).
  - Held items `bowl_empty_down`, `ticket_crushed`, `seal`; props `ticket_crushed()`, `seal_stamp()`.
- The anchor of a scenelib figure is its REAL head centre for every stance (the kit's `at="head"` puts the standing head there and lowers a seated one). Seat top = head + 364 k.
- Each place keeps the light direction it was drawn with, and `draw_place` sets `doodle.LIGHT` from it. The global LIGHT made figures lit from the wrong side after another place had been drawn.
- Every kept image is premultiplied (`to_raster`). An unpremultiplied image costs about 100 times more to draw.

Mistakes made in this round (do not repeat):
- **Speed rule (measured on this machine's skia build).** Per frame, only a plain source-over draw of a kept image at its own size is cheap (full frame 3 ms). Everything else is slow:
  - A translucent full-frame colour fill costs about 240 ms.
  - Any blend mode other than source-over (overlay, soft light, screen, multiply, plus) costs 170-350 ms.
  - A scaled image costs 10-40 ms; a turned image about 550 ms.

  My first finish() (overlay grain, soft-light wash) cost 380-700 ms a frame. So, per frame:
  - Grain is a source-over speck tile, the wash a kept solid image, glows kept sprites (`glow_s`).
  - Static props go through `prop()`, figures are drained with `grey=` (not a full-frame layer), held pictures with `held()`.
  - Mostly-empty layers are trimmed (`trim`).
  - A turned camera is baked once per layer (`camera_baked`, `fig_baked`, `turned`), with vectors for what moves.
- Seated king at s 2.15 in pose `offer`: the hanging hand and what it holds reach head + 631 px. With the head at y 640 they fall into the caption band (1290-1440), and the open hand reaches past x 960. Keep the head at y 520 or above; use `lap`/`raise`, or s 2.1.
- In a two-figure medium, check that the main figure's held prop does not cover the second figure's face (shot 42: the bowl in the front hand sat on Bituitus' face).
- Place props on the floor, not on the wall. A view whose wall meets the floor at y 1440 leaves anything "standing" at y 1250 floating against the wall. The fortress `window` view now puts the wall base at y 1190.
- A diadem drawn as a thick hoop with two stiff legs reads as a strange crown. It is a narrow cloth band: a thin loop, a knot at one side, two long thin ends that swing.
- A standard's break line must be on the pole, under the banner (y 1010 in shot 34, not 900).
- `blade(c, x, y, 180, s)`: (x, y) is the middle of the grip and the point is L x s below it (celtic L = 440). The guard's top is at y + 22 s.

Still weak after round 6 (my judgement):
- Shot 34 averages about 117 ms a frame. The strain and the fall of the standard are vectors (about 35 ms each), and the camera moves outside the freeze.
- The kit's glow under a screen blend looked richer than the source-over sprites. Per-frame glows are a little flatter now; places keep the old glows.
- The empty bowl on its side in shot 47 reads like a gold shell standing on its rim.
- In shot 42 the knee hand's fingers reach x 990.

## Round 7: shots 17-32 (video/mithridates/build/shots_b.py, 2026-12-04)
Mistakes made and fixed in this round (do not repeat):
- A place registered in a shot file is kept on disk by its name and arguments only (the cache stamp covers the kit and scenelib, not the shot file). After changing a registered place, change an argument (`v=2`) or the old image and front come back.
- `layer()` / `cached_image()` take the draw function's return value as meta: a `lambda cc: (a(cc), b(cc))` returns a tuple and crashes. Return None.
- A scroll that "unrolls" in the next shot must start from what the last shot showed (shot 20 started empty at p 0 after a full page in 19).
- Kit pose "up" at s 2.15 spreads the hands 780 px: one off the frame, one under the card. Shot 21 uses a stretch pose added from the shot file (`b_stretch`, hands meeting over the hair).
- A front-view shrug at s 2.15 puts the hands 410 px either side of the head: the head must be at x 470 or more for both to stay in frame.
- The mortar at the shot list's s 1.6 covered the pestle hand; stand it on the bench top under the fist (rim just under the hand) at s 1.25, and give the bench its own layout so there is one mortar, not two.
- The puff: small lumps (22-44 px) rising above the rim, translucent; at 34-72 px they hid the hands and the mortar.
- Map figures go at the shot list's (x, y), not on the town anchors (Sinope y 381, Rome y 1495 are outside the safe box); a figure must not cover a spoken place name; to move a map up, project it higher (`P=dict(oy=...)`), never a `look` shift, which leaves a black band.
- A seated king pushed in 8 %: check the hanging hand at the END of the push (it moved from y 1276 to 1317).
- A waving hand over a guard's face (22): move the guard to the other side.
- Hand from the frame edge over table-top letters needs s about 1.6 or it reads as a pole with a dot.
- Standing mediums at s 2.15+ with a slow push (30, 32): hip fists and a lowered hand fall into the caption band by the end of the push. Raise the head to y 560 and/or drop s to about 1.95; check the LAST frame of the push.
- The kit "shrug" (hands at o+88) spans about 1030 px even at s 1.9: for big mediums use a close shrug (hands at o+46), never a smaller figure.
- A strike row of tickets above a crowned king: place it above the crown top (y 215 at size 88), not on the hair.
- Beats v3 fix round (in-betweens): any own helper that builds a figure from the actor state (kept turned figures for sways) must call `L._apply_to(a)` and pass `L.BLEND_KEYS` and "legs", or a move snaps at its end; warm each move once (`L.warm_blend`) on its first frame.
- A kit map label under a camera push: letter the labels yourself in a registered place and keep them inside x 100-960 and above y 1190 (the kit's ROME sat in the band and left of x 60); drop a dot that lands in the band rather than lift the whole map (250 px up put Pontus on the top edge).
- When the camera keys change size (v3: 18 opens at 122 %, 31 holds at 126 %), re-fit every figure and screen-fixed panel to the BIGGEST scale: a screen-fixed panel over a pushed face (18), a shrug hand over the face of the man behind (31). A face flip through the front view opens both arms: size the figure for the open-arm middle drawing (22: s 2.0, not 2.3).
- A hold that switches to nothing mid-move (v3 switches hold at blend 0.5): never let the prop vanish; drop it from the hand with gravity and a slow turn, out of frame before any freeze (23).
- An arm from the frame edge: upper arm, a visible elbow bend, a flared sleeve end with a cuff, then the hand; the wrist bends so the hand and the stamp point straight down whatever the forearm's angle. A straight tube reads as a pole.

## Round 8: shots 33, 35-41, 43-46, 48 (video/mithridates/build/shots_c.py, 2026-12-04)
Mistakes made and fixed in this round (do not repeat):
- A place drawn inside a kept layer/held() leaves doodle.LIGHT stale: call the light for the current place again before drawing any figure after the layer.
- Over-the-shoulder foreground heads need s 2.2+ with the head low (y 1600) or they read as a grey hair ball.
- A bowl the king pours into must be drawn before the king and on a table low enough that the arm and bottle do not cover it; the kit has no pouring hold, so make a callable hold with a stable __repr__ (figure cache keys use repr).
- Top-down hands from the frame edge must come in on a diagonal; straight down they read as poles.
- Colour draining over a whole layer: crossfade to a kept drained copy, never drain_filter per frame (333 ms).
- end_card re-blurs the background for every follow_alpha value: keep the card once, letter the follow line on top yourself.
- "calm" expression smiles: in quiet or grief shots set a neutral or tired face explicitly.
- Pointing hand at s 2+ crosses the face of the person pointed at: shift the look, not the pointer.

## Round 9: shots 2-16 (video/mithridates/build/shots_a.py, 2026-12-04)
Mistakes made and fixed in this round (do not repeat):
- The disk cache (`cached_image`) keys on the kit and scenelib only: a sprite drawn in a shot file came back stale after the draw changed (shot 6 curtain, shot 2 ray). Pass the shot file's own mtime as an argument (`a_src=`) to every cached_image you call.
- Mediums under a camera push: check the hanging or holding hand at both ends of the push against x 60-960 (shots 3/4 head moved to (480, 540) s 2.0; shot 11 guardian moved right to x 690).
- "offer" pose at s 2+ pushes a held bowl past x 960: use "hold" with the item low.
- The kit's battlefield with armies=False still draws spears, shields and smoke: a horse paddock needs its own place (sky, hills, fence into depth, trough).
- A "rough cloak" without a new costume: a sepia colour matrix on the kept figure (rows that keep white white, or the face turns cream).
- The timeline does not evaluate keyed bg channels (shot 5 map_mix never reaches st["bg"]): read beats.json and evaluate with timeline.Track in the shot file.
- A zoom between two map views: fade the close map in only when it nearly fills the frame (mix > .72), or its edges show as a box; and map_mix is already eased, do not ease it twice.
- A rising sun hidden behind a guard does not read: leave a gap in the figures for it and draw the disc itself, not only a glow.
- The counter flip's clip leaves a stripe at small sizes: use a short pulse per change.
- A hall place with a throne in it, used for a banquet: hang a curtain over the throne or it reads as the throne room.
- kneel2 with lean 38 leaves the head on the seat, not under it: lean 60 and dy +60 for "looking under the throne".
- An actor whose rot_add sways (the timeline's idle loops) costs about 300 ms a frame turned in skia, even trimmed (200-450 ms). Draw it upright once, trimmed, turn it with cv2.warpAffine per 0.25 degree, keep each turn, and hold the flattened scene per quantised state (shots_a.py live_actor / scene_live). Shots 9 and 10 went from about 300 to about 50 ms.
- A held() keyed on continuous values (lean, rot) redraws every frame: quantise the value (shot 16's duck in quarters).
- Timing on this machine is shared with other renders: the same shot measured 47 and 181 ms an hour apart. Time with no other python running, or time twice.
Still weaker than the reference: the wide colonnade (2) keeps figures small; the map zoom shows doubled labels for 2-3 frames; the tipped bowl (6) still reads more as a gold shell than a spilled cup.


## User corrections (2026-12-04)

- **In-betweens.** `actor()` must draw any point between two poses: `pose_b` and `blend` (0..1); arm points travel on an arc round the shoulder, numeric stance controls (lean, hip, drop, legs, pitch, head_rot) interpolate, the hand kind and expression switch at blend 0.5, held props follow the hand. Cache in-betweens at steps of 1/12.
- **Dead bodies.** A character who dies lies on the floor on the death word (`stance="lie_back"` or `lie_side`, eyes closed, mouth flat, no blood). ~~with a falling in-between from standing or sitting~~ (overridden 2026-12-04: drawn lying for its own shot; see "Big changes are new drawings" at the end). Never remove a dying character from the picture.
- No squash/stretch size pops on figures.

### How the in-betweens are built (2026-12-04; backups `kit/*_before_inbetween.py.bak`)
- `actor(..., pose_b, stance_b, blend, expr_b, face_b, view_b, legs_b)`: every plain drawing is first written out as numbers (`_cfg`: robe length, lean, hip, drop, bend, legs as knee and ankle points in body units, arm elbow/wrist offsets, yaw, pose rot, lean pivot), two of them are mixed (`_mix`), then drawn (`_render`). blend 0 and 1 are the plain drawings themselves; checked pixel for pixel against `_actor_plain` (max difference 3 levels at the ends of a pose move).
  - Arms: elbow on an arc round the shoulder, wrist on an arc round the elbow (angle and length), the hand about 8 % ahead of the elbow. Hand kind, expression, cloak, robe-over-lap and which arm is behind switch at 0.5. A held prop is drawn by the hand every step, so it never leaves it.
  - A robe between standing and sitting: the robe shortens and the legs are cloth tubes UNDER it (`cloth: True`), going over the lap at 0.5 with the cloak.
  - A face flip passes through a front-view, arms-loose, mirror-symmetric drawing at 0.5 (`_TURN_MID`), so nothing mirrors.
- `stance="fall"` (a death) and `stance_b="lie_back"/"lie_side"` (lying down): key drawings (buckle / slump, slide, sit on floor / kneel facing us) mixed piecewise; the body turns about the feet (standing) or hip (seated) with gravity (turn ~ u^1.3), and the path is solved so blend 1 lands exactly on the plain lying drawing. Dead face = "dead": straight shut lids, flat brows, flat mouth, arms "limp". Never the curved lids, "o" mouth or Z of sleep.
- In-betweens are cached in 1/24 steps: at 1/12 a fall over 18 frames showed held frames then 160-240 px jumps, and a 10-frame eased pose move skipped steps in its middle.
- Stage a death: keep fall_from and fall_dir on the lying key after the fall, or the plain lying drawing is anchored elsewhere and jumps; a lying adult at s 1.25 is about 1000 px long, so leave the floor for him (the first proof of the seated king at s 1.7 put his head off the frame).
- Speed mistake found in this round: a kept figure placed at its own size but at a fractional pixel offset (every at="head" figure, since the real head is fractional) cost 35 ms a frame; on whole pixels 4 ms. draw_fig now rounds unscaled draws.
- A cloak that comes off when sitting or lying fades over blend 0.25-0.75 (a pop at 0.5 was the most visible step of stand -> sit).
- Do not test a walk on a robed figure: under a robe only the feet move. The legged cast (boy, soldiers, guards, Pharnaces, generals) walk.

## Round 10: shots 2-16 on beats v3 (in-betweens and deaths, 2026-12-04)
Mistakes made and fixed in this round (do not repeat):
- A held() key or a hand-built figure() call that lists channels by name silently drops new ones (pose_b, blend, to, fall_from ...): key on every channel (blend quantised to 1/24) and get drawings through one helper that mirrors place_actor (shots_a.py fig_of).
- A shot-file override of a pose ("offer" -> "hold") must also replace pose_b inside the move, or the move draws the old pose.
- A colour swap tied to an opt that switches at blend 0.5 (the sepia "rough cloak" until crowned) pops in one frame: crossfade the two drawings over the move (blend .25-.75).
- Restaged figure (shot 6 father at s 0.75, feet anchor): rebuild the furniture from his seated drawing (seat = head + 364 k), and give him a floor to lie on: the hall place's steps and brazier stand sat under the body.
- Overlay positions: read beats v3's spec first; the shot list's top-level copy (x 300) was stale.
- A zoom between two map views of different projections cannot align: keep the crossfade to the last 14 % of the zoom and zoom the place's front (table) with the map, or it vanishes on the first zoom frame.
- A lying sleeper reads at s 1.3 low in the frame (ground at y 1700); the fire behind his head, above the caption band.

## Round 10: the Critic's rough-cut review, kit side (2026-12-04; backups `kit/*_before_kitfix.py.bak`, `build/scenelib_before_kitfix.py.bak`)
What changed (details in `video/mithridates/build/SCENELIB.md` section 6; proof `build/proof_kitfix.py` -> `build/out/kitfix/`):
- ART-01 Bituitus: hair `gaul_long` in `flax`, a redrawn two-strand moustache, torc kept.
- RR-12: legs with knee, calf and ankle; seated robes with a knee break, folds, the hem on the shin, a dark robe mouth and ankle.
- RR-13: the horse redrawn in one side view; the rider sits in the back and his leg wraps the flank.
- RR-05: crowd rows of people, not grey beans. RR-15: `letters_fit` centres by ink and shrinks into the safe box. RR-09: `battlefield(smoke=True)` and `caption_shade()`.

Mistakes made and fixed (do not repeat):
- Spikes in gold round the top of a head read as a crown at phone size, and a moustache drawn as one block from the middle of the lip reads as a beak. A Gaul is long heavy hair to the shoulders, no ring of points, a moustache of two separate tapered strands hanging past the mouth corners, in a straw colour that is not the gold of his torc.
- Face details on a turned head go on the ball (x = R sin(asin(x0 / R) + yaw)), never squeezed toward the middle by one factor: the squeezed far strand of the moustache lay along the edge of the face like a hook.
- A hair style cut on the facing side by a rectangle leaves a step on the brow; cut it with an oval.
- Group draws every outline first and then every fill with a thin inner line: separate parts give a visible joint (the knee break), one union gives one coat (horse body and neck). Painting the join out afterwards left a dark line.
- Horse legs drawn over the barrel read as posts stuck on; their tops go in under the body.
- One outline round a head and a bean is a gravestone. A crowd needs shoulders wider than the head, the head outlined on its own, different head shapes, heights and colours, and overlap.
- Centre lettering on its ink, not its advance width (the edge and shadow push the ink right), and check both ends against x 60-960.
- In scenelib, never insert a function between `@register_place(...)` and its `def`: the decorator registered the new function as the place.
- A red caption word over a red-orange sky: give the place a dark, cool band behind y 1290-1440 (a smoke bank on the battlefield) rather than changing the word's colour.

Still weaker than the reference (my judgement):
- The Gaul's hair in a turned head has a small hook at the brow on the facing side; the back view reads as a cape of hair.
- Seated robed thighs are still plain sausages from the side; the hem band is close to the shoe in short-shinned poses.
- The rider's leg is short against a big horse (rider s 1.12 on hs 1.42): it reaches the belly line, not below it. The horse's head is still one wedge with no separate muzzle shape.
- The crowd figures have no arms; at the far rows they read as a texture, which is intended.

## Round 10: smooth-motion fix of shots 1, 33-48 (shots_c.py, shots_peaks.py, 2026-12-04)
Mistakes made and fixed in this round (do not repeat):
- A held()/layer composite keyed on pose and expr only froze the v3 in-betweens: key every held composite that holds a figure on the whole actor state (`shots_c.akey`: pose, pose_b, stance, stance_b, fall_from, to, the blend in 1/24 steps, x/y + dx/dy in whole pixels). A breathing dy loop inside a kept layer is lost: hold the layer per whole-pixel dy.
- A shot drawn without `L.camera` ignores the beat sheet's camera (shot 33 had no 150 % close-up). Every shot draws its picture inside the camera, even a "locked" one.
- Two lying bodies: each is (FT + 250) x k long (a daughter at s 1.0 is 800 px). Lay them feet to feet, head to the side each fell, and pick s so both fit x 60-960 (40: .75 / .64); one behind the other they read as a heap. Remap the keyed x path (`remap_x`) instead of retiming it.
- A seated figure's fall from a couch: the couch stands under the FIRST key's x, not under the sliding body; the foreground drape covered the lying head - pull it out of frame.
- A diadem that slides off a lying head: start it beyond the top of the head (never across the face), end it flat on the floor beside the head, above the caption band.
- "sword_low" with hold "celtic" holds the blade point UP: "lowered, point down" is hold "celtic_down".
- With the kit's new seated legs (knee and shin) a seated king at 2.15 puts his lap in the caption band and his point reaches the next figure's face: 1.6-1.7 and the two figures further apart.
- A finished pose move with a hold switch at 0.5 makes a prop vanish (45 bowl): draw where it went (set down on the couch).
- Arms from the frame edge seen from above: shoulder off frame, elbow IN the frame, about 90 degrees bend, sleeve ending in a turned-back cuff, bare wrist, then the glove (`shots_c.arm_top`).
- The break of a standard must be the largest change in its frame: s 1.85 in the left third, clear of the rider's face before the snap, top falling across the frame (not out of its edge).
- Warm the moves: `shots_c.warmed(sid, fn)` draws every frame of every keyed move on the shot's first call, so the in-betweens are made with the shot's own s and light before the render loop.
- A walk seen straight from behind reads as standing (the stride is all depth). The kit has no back three-quarter view, so shot 12 keeps the back drawing and multiplies the knee and ankle x of the beats legs by 2.6 so the feet travel sideways on screen (shots_a.py s12_back34).

### No-jump fixes (2026-12-04, backups `kit/mithridates_before_xfade.py.bak`, `build/scenelib_before_xfade.py.bak`)
- Nothing that cannot interpolate switches in one frame any more. Props, hand kinds, expression and costume cross-dissolve over blend 0.2-0.8 on the same moving body: A at (1 - a), B added with kPlus, so the parts both drawings share do not change. New kit arguments `hold_to`, `hold_b_to`, `opt_b` ("-" = nothing); scenelib's `to.hold / hold_b / opt` now feed them instead of switching at 0.5.
- A diadem going from the hand to the head (hold "diadem" -> empty, opt_b crowned) is carried by both hands to the temples (pose `_crown`, blend 0-0.4), let go there, and dissolves into the band on the head (0.3-0.5).
- Arm swings over 120 degrees take the lower way round (through the hanging arm), never up across the chest and face (`_ang_route`). Up -> hips crossed the fists over the chest in two frames.
- A fall from the floor (sit_ground, kneel) sinks sideways at once: the legs stay folded until she lands, and the head goes to her back. A fall_dir toward her own legs is ignored, because a mirrored end drawing swung the legs through and lifted her upright first.
- The eased blend is fastest in its middle: a window of 0.4-0.6 in blend lasts about one frame of a 12-frame in_out_cubic move. Dissolve windows must be at least 0.2-0.8.

### Round 10, last checks (shots 34 and 45)
- A foreground prop at a deeper camera depth (the standard at depth 1.5) swings across the frame on a push: check the push's end frame for what it covers. In 34 it hid the whole horse head at f3910; the standard now moves with the scene (depth 1.0) and stands at x 430.
- On this machine's skia build a turned (rotated) image costs about 0.12 us a pixel (a 600 x 1500 standard: 160 ms), and the kit's vector standard 90-250 ms. Turn each piece once per quarter degree and keep it (shots_peaks._std_draw); per frame draw it unturned.
- A prop set down must be drawn after the figure that sets it down, somewhere the eye can see it. In 45 the empty bowl was put "on the couch beside him" behind his body: it vanished. It now lands on the free end of the couch past his knees.

## Cover: Mithridates (video/mithridates/build/cover.py, 2026-12-04)
- A threat figure behind the main one: draw it on its own layer through a darkening colour matrix (x .27, cool tint), with a green copy offset toward the light source underneath as a rim. Grey-drained alone (x .46) it read as a pale ghost, not a threat.
- A held sword on a darkened figure goes dark with him: draw the blade separately in near-natural steel FIRST, then the dark figure, so his fist closes over the grip. A green-tinted blade breaks the rule that poison green is used for nothing else.
- A guard placed behind a big front figure vanishes (only his shield showed); for "rulers never alone" on a cover use the kit's `foreground("spears")` helmets along the bottom edge.
- Measure the title's ink (shadow included) against y 1690: the first block ended at 1689.

## Colour grade (video/mithridates/build/grade.py, 2026-12-04; numbers in agents/artist/work/grade/GRADE_STUDY.md)
The user: the finished video "is missing colour grading". Measured against the median of six reference Shorts:
our black point 16 vs 3, white point 245 vs 253, mid grey 92 vs 105, saturation 30 vs 36 (shadows 33 vs 41), shadows violet (b -6.5) vs warm-neutral (b +1.8), edges 0.75 of the centre vs 0.95. No bloom in the reference.
Rules from it (do not repeat the faults):
- The grade is a step of its own, after the shot and before the caption (render.py calls `grade.apply` on the frame). Captions are never graded; the end card (48) is not graded.
- Keep pure white at 255 in every curve and keep the saturation matrix rows summing to 1, so the kit's white heads stay white and pale greys keep their hue (checked: a/b of pale greys move < 2.2).
- A grade differs per shot through a small table (WARM, COOL, DRAIN, PAGE) over one BASE: drained shots stay drained, night keeps its blue, parchment keeps its cream.
- The frame vignette was far too strong (`finish()` now draws it at 30 % under the grade). Darkness belongs in the drawn light of the place, not in a ring round the frame.
- Per-frame code that does not change a kept image must not change the cache key. scenelib.py's modification time is part of every kept place's key: put per-frame tuning in its own file (grade.py). After the two small scenelib hooks I set scenelib.py's mtime back to its old value (1796332336) because no kept drawing changed; do that only when that is true.
- A gain map in 1/128 steps leaves faint rings on smooth skies: 1/200 steps with a half-step dither.
- `--nograde` (render.py) must stay byte for byte the old picture; check it against the pre-grade renderer (`build/render_before_grade.py.bak`).
Still weaker: shadows still lean violet (b -2.9 vs +1.8) because the king's robe and the places' purple vignette colours are most of our dark area; edges 0.82 vs 0.95.

## User approval (2026-12-04): colour grade
The user asked for colour grading like the reference and approved the grade in `agents/artist/kit/grade.py` (copy of video/mithridates/build/grade.py). Use it on every video, applied before captions. Numbers and method in agents/artist/work/grade/GRADE_STUDY.md and skill LESSONS.md. Draw places with lighter vignettes and warm-neutral shadows from the start.

## Drawing gags (user, 2026-12-04)
The user: our videos miss the reference's visual jokes; most of the humour must be in the picture. Trained on `research/05-visual-humour-craft.md`, `agents/director/03-humour-reference-catalogue.md` (176 gags in 10 Shorts) and reference frames grabbed to `work/gags/ref/ref_sheet.jpg`. Kit: `kit/gags.py` (demo `kit/gags_demo.py`, sheet `work/gags/gag_kit_sheet.jpg`, example frames `work/gags/frame_*.jpg`, `gag_frames_4.jpg`).

What the reference does when it draws a gag (seen on its frames, not to be copied):
- The joke lives in ONE place in the frame: a face, a word, or a modern object. Everything else plays it straight.
- Faces act with the same face parts: eyes become lids, lines, chevrons, rings, spirals, stars; the head stays the white circle. Marks (sweat drops, shock lines, sparkles, the anger mark, gloom) sit on the edge of the head or just off it, never over the eyes.
- Joke lettering is heavy, chunky, with a solid dark edge and a hard drop shape; read in one glance. Modern formats are flat and clean, a little brighter than the world, so they read as an overlay.

How each top type is drawn in our style:
1. **Reaction face (40 of 176).** `actor(..., expr=<reaction>)` then `gags.reaction_fx(c, head_x, head_y, s, <reaction>, side=)`; or `gags.reaction_head()` for a head alone. Set: deadpan, side_eye, sweat, shock, dead_eyes, smug_sparkle, tiny_tear, disgust, horror, dazed, starry, creepy_grin, derp, facepalm, fury, nervous_smile. One reactor per shot; everyone else neutral. A deadpan stare is front view, eyes "deadpan", mouth "line", held still. The marks go on the side AWAY from the other figure and away from the caption.
2. **Picture contradicts the words (31).** No kit item: it is staging. Draw the opposite calmly, with a straight face (Writer and Director decide; I draw it plainly).
3. **Literal phrase (30).** Draw the phrase as a real object in the period world, at a wrong scale if that is the joke (scale props stay at the kit's line weight: draw them at their size, never scale a drawn prop by more than 1.5).
4. **Anachronism / modern object (25).** Only as a floating overlay in the kit's flat UI look: `chat_screen`, `review_card`, `receipt`, `progress_bar`, `tracking`, `search_bar`, `notification`, `slide`, `scoreboard`. Never held as a period object unless the script makes that the joke, and then drawn in the same line and palette as the world. No brands, logos or real app colours.
5. **Joke sign / lettering (23).** In-world: `sign(kind=wood|post|placard|hanging|parchment|banner|crate)`, `hang_tag`, `carved`, `tally`, `wanted`, `stamp`. Period materials, period lettering (slab or stencil, a slight hand wobble). Over-world: `big_word`, `status_line`, `label_arrow`, `freeze_tag`.
6. **Game UI (17).** `health_bar`, `hearts_bar`, `plus_one`, `achievement`, `quest_log`, `button_prompt`, `status_line`, `big_word`. Recolour per story. Never for death counts.
7. **Background gag (15).** Small, lower contrast, upper or middle third, never on a key word; drawn with the place (it is part of the picture, not an overlay).
8. **Meme / slang (15).** Only as our own lettering (`big_word`, `status_line`, `sign`); never a copied meme picture.

Rules for every gag item:
- **Text: 6 words at most on screen at once** (counting all gag text), 1-4 words per item. The punch word at cap height 56 px or more on the 1080 frame (Director's rule); supporting text (chat bubbles, receipt rows, card lines) at cap height 28 px or more. At s below 0.7 check the small text on the phone-size image.
- **Placement:** every gag item above y 1230 and inside x 60-960, out of the caption band (1290-1440). Nothing important under the caption line. Labels sit next to what they name, with the arrow ending ON it, never across a face.
- **Contrast:** dark lettering on pale panels, white or gold lettering with the dark edge over the picture. A red word over a red place gets a dark band behind it (round 10 rule).
- **Faces stay the kit white.** No colour change on the head for a reaction (no purple poison face, no red rage face); the reaction is in the eyes, mouth and marks.
- **Period:** gag props in the world are period objects (wax seal, stone, parchment, wood, clay). A deliberate anachronism is an overlay in the same flat style, never a photo look, and one modern thing per picture.
- **Our own gags only:** never a specific reference video's gag (same object doing the same job on the same kind of line is a Critic blocker), no famous cartoon characters, no masthead with a real name. Invent the masthead per story.
- **Truth:** numbers on a scoreboard, receipt or certificate are the real ones (Rome 2 - Pontus 1 for the three Mithridatic wars; Sulla's terms at Dardanus 2,000 talents and 70 ships).
- **Speed:** every overlay is kept with `gags.sprite(item, s=, **text)` (0.3 s once) and drawn with `gags.put()` (0.2-0.9 ms a frame). Pop-ins use `pop_scale(t)` over about 8 frames, a stamp lands with `stamp_in()` over about 9; the Choreographer decides the timing. A freeze grey-out is `grey_out(buf, k)` on the frame before the overlay.
- Importing `gags` adds the new eye and mouth shapes to `doodle.draw_face` by a hook (doodle.py is not edited, so no disk-cache key changes) and registers the reactions in `mithridates.EXPR`. Import it before drawing any reaction.

Mistakes made while building it (do not repeat):
- A function argument named `name` in draw()/sprite() clashed with items that take a `name` text (review card, freeze tag): kit dispatchers take `item`.
- The first stamp frame put the certificate and stamp under the caption line and the stamp over the punch line of the certificate: the stamp goes on a corner, the line it judges stays readable, and the paper sits above y 1230.
- The king's pointing hand landed on the taster's face (rule from round 8 again): move the target, not the pointer.
- An anger mark drawn as four outward arcs reads as a red square at phone size; the arcs bow IN toward an empty centre. Steam puffs at the temples read as horns: dropped from "fury".

Still weaker than the reference (my judgement):
- Reactions are eyes, mouth and marks only; the reference also acts with the whole body (idiot pose, head in hands, double take, slump). Body poses for face-palm, head in hands, thumbs-up and peek are not built (`facepalm` is a floating hand and sleeve on the head).
- Expressions switch by the kit's cross-dissolve (blend 0.2-0.8); there is no true in-between of a lid closing or a pupil sliding.
- Carved stone lettering reads as printed, not cut. The newspaper's grey columns are bars, not small pause-reward text.
- No animal reactors, no lands or objects with faces, no God-ray light pack yet (Director's items 12, 14, 16).

## Big changes are new drawings (user, 2026-12-04)

The user rejected our deaths as "way too fake": the same rig bent from standing or seated down to lying (Mithridates 6, 15, 40, 47; last frame of `agents/choreographer/work/bigsmall/sheet.jpg`). The reference draws the character **entirely in the new pose** for a new shot (`agents/choreographer/04-big-vs-small-moves.md`). This overrides "a falling in-between from standing or sitting" above; `stance="fall"` and blended stance moves are not used for big changes.

- Each big pose is its own full drawing for that shot: same character design and face, colours, costume and props, but body, hands and props **drawn in the pose** with weight (cheek, shoulder, hip, knees really on the ground or seat), overlap (an arm over the body, a figure over another), foreshortening toward the camera, and props at rest (cup spilled, crown off, sword lowered). Not the rig's limbs bent, not a standing figure rotated.
- Compose it for its own shot: lying bodies across or diagonal in the frame, above the caption band; the set and light belong to that shot.
- Standing pose drawings the kit needs, per character, in at least two views (3/4 and side, plus top-down for lying): **sitting** (chair, throne, floor), **kneeling** (one knee, both knees, bowed), **lying dead** (on back, on side, face down, slumped over a table), **sleeping**, **falling** (one rigid thrown-back drawing for a fall that leaves the frame), **being hit / recoiling**, **collapsed / slumped**, **riding** (on a horse, standing horse), **crouching / hiding**, **running** (one drawing for a slide), **old / injured** variants when the story needs them.
- Small moves (arm, hand, head, face, mouth, walk steps) stay rig in-betweens as before.


## Gags are made fresh for each story (user, 2026-12-04)
The gag kit (`agents/artist/kit/gags.py`) is a toolbox, not a template. Do not put the same chat screen, scoreboard or stamp into every video. For each video, plan the jokes from that story: its script, period, places, objects and people. Ask "what is the funniest true picture for THIS line?" first, and only then whether a kit piece helps. Build new story-specific gag props each time (for the Emu War: a tally counter, a bounty ledger, a newsreel camera, a tactics board), drawn in our style and added to the kit afterwards.
- Variety: no gag format used in the last 2 videos may be the running joke again, and no more than 2 of the same format in one video.
- Log: every gag that reaches a finished video goes into `agents/director/gag_log.md` (video, line, gag type, format, drawn content). Read it before planning, so jokes do not repeat across videos.
- Taste: a gag must fit the story world and the period, except for deliberate modern anachronisms, which must make a point about that line.

## Emu War round: mistakes made and fixed (2026-12-04, kit `kit/emuwar.py`)
- **Slouch hat side flap floated** beside the head like a second hat. The pinned-up flap sits ON the brim edge, at the wearer's left side (fx = 116*cos(yaw)), leaning into the crown; check it in front, 3/4 and back.
- **Emu ruff read as a pasted dark star** with saw-tooth locks. Shaggy bodies are ONE outline: union the ruff into the body, soft rounded lock tips, fewer points, smoothed. Draw the neck before the body in every view so the body overlaps its base.
- **Prone figure seen from behind read as sitting** (twice). A prone body only reads from the side (or top-down): cheek on the stock, elbows on the ground, body and legs flat along the ground. Use `prone_side()`; `gunner_prone_back()` is kept only as a failed try.
- **Empty halves.** Frame 1 had 800 px of empty sky, frames 1 and 3 had empty stubble floors. Raise the horizon for crowd shots, and fill the near ground with story props (ammo box, spare drums, a near fence, ruts) or the figure itself.
- **Fence gap fell in the caption band** (1290-1440). Place the story's key action (the broken fence) above the band before drawing the rest.
- **`C("#555")` crashes** - colours must be 6-digit hex.
- **Contact sheet thumbnails came out blue**: a skia snapshot is BGRA on this machine; ask `toarray(colorType=kBGRA_8888)` and convert BGRA2BGR, never RGBA2BGR.
- **Model sheet labels overlapped** (an extra emu over the "walk" label, farmer ages on the MP block, telegrams over the 999+ badge). Lay out the sheet on a grid and look at it at full size before calling it done.
- **Prone from behind, solved (user asked for the planned shot).** The first two tries read as sitting because the legs were long even-width tubes hanging DOWN from an upright, shoulder-wide torso. What reads as lying: boot SOLES nearest and biggest at the bottom (heel block up, hobnails, toe dug in), legs WIDER at the boots and narrower at the hips, converging like the ground rows; a low, wider-than-tall back hump with webbing; elbows planted out level with the shoulders; the back of the hat tipped onto the gun; the gun foreshortened INTO the picture (drum seen from just above, shroud shrinking to a small muzzle). Put a light haze behind a dark gun when it sits against a dark crowd. `gunner_prone_rear()` in kit/emuwar.py.
- **Back-view emu head was a flat dark cap.** Now: blue-grey skull, a ragged dark crown that runs down the nape as a narrow stripe, the beak tip and an eye rim just showing past the cheek (head turned a touch). Never a solid dark disc.

## Emu War round, shots 1-24 (video/emuwar/build/shots_a.py, 2026-12-04): mistakes made and fixed
- **Moves timed by hand while beats.json existed.** Read every move from st: breaths are the actor's `dy`, pose moves `pose_b`/`blend` (helper `mv`; a target held in `to` via `mv_to`), bespoke parts their dotted channel (`thumb.dy`, `arm.rot`, `binos.rot`, `spanner.rot`), walks `step` (two kept drawings, `ph2(step)`), overlays `p`/`alpha`/`scale` and their own channels (`digits`, `badge_a`, `tear`, `glow`, `crank`, board `rot`/`wipe`/`write`/`text`). Our own frames are only the fallback. Overlay ids are the Choreographer's (`tag20k`, `lab_sgt_gun`, `lab_cam`), never guessed ones.
- **Positions rounded to whole pixels** (put, draw_fig, breath offsets, slides): a 2 px breath then holds still on most frames (37.5 % still instead of 9.5 %). Place everything at float positions with linear sampling; quantise only the DRAWING state of a kept image (blend steps, spanner angle), never where it is placed. A breath moves the kept sprite (`sput(..., dy=breath)`), it is not baked into the key.
- **The camera ignored `pan_x`/`pan_y`** (the whips and the tilt). `L.camera` now applies them; `whip_in` reads `pan_x`/`blur` and only adds the speed ghosts.
- **The rig's 'hold' pose lifted the veteran's hand to his chest and laid the rifle across his face** (shot 5). Keep the rig arm down (pose spear) and let the props and the clerk's hand carry the move; carry a shovel blade-down so the blade reads inside the frame.
- **Figures too big for the place** (shot 15: the minister's body covered the desk map; shot 18: the three backs hid the flock they walk toward). Decide what the shot must show first (the map and the truck under his palm; the flock beyond them), then size and place the figures round it.
- **A rig hold for a tool read as a microphone** (shot 24 spanner). For a hand turning a tool on a fixed part, draw the tool turning about the part (the nut) and the arm from the shoulder to its handle; the rig arm stays down out of sight.
- **Dead birds stacked and upright** (shot 22). Lying birds: flatter body, both legs out stiff with toes, necks along the ground, spread over the field with two farther off; still no wound or blood.
- **A foreground sprite box started at x 60** and left a bare strip at the left edge (shot 11). Boxes of full-width layers run from x 0 (or past the edge).
- **`places.box` takes a skia Color for the line**, not a hex string: shots_a wraps it.
- **Speed**: per-frame vector groups (hand + counter, props in a hand, spanner + arm) are kept in memory per quantised state (`memo`); flock groups are boxed sprites, not full frames. All 24 shots now draw in 15-57 ms.

## Emu War round, shots 25-49 (video/emuwar/build/shots_b.py, kit/emuwar_b.py, 2026-12-04): mistakes made and fixed
- **Eyes that are not kit eyes draw no eyes at all.** "squeeze" and "side" do not exist (shot 34: the PM had a blank face). Kit eyes: dot, up, down, left, right, camera, closed, shut, drowsy, happy, half, wide, x, angry. Map beats.json "side" to "right"/"left" in the rig helper; check every new expr's eyes against this list.
- **Pose units are not pixels.** At s 2.7 a wrist at (o+6) landed about 370 px out. Make a new pose small, draw it once at the shot's size and look before using it (eb_big was narrowed, eb_hang raised so the hands cleared the board).
- **Near figures as full standing bodies** (shot 34 PM, shot 36 farmer) read as blobs or stood on the floor behind a bench. A figure seated behind a bench, or cut by the frame, is a `bust()` drawn before the bench row, its paper/hands after; a hug of a big prop is the rig at s 2.7 with its own pose (eb_hug).
- **Text on boards overflowed** (shot 34). `big_board` measures and shrinks its lettering to its frame; a board's key number must sit clear of any cap or hand (shot 40 "10.0" was under the cap: bigger board, placed higher, blank third row).
- **Places for pull-back shots drawn exactly frame-sized** showed edges when the camera scale went below 1. Draw such places with a margin (office_red: W+120 x H+160 at -60,-80).
- **Order for hands over counters**: counter back, figure, props on the counter, counter front strip, then the reaching hand re-drawn clipped to its strip so it reads over the strip (shots 42-44). Put the second figure (farmer back) where it does not cover the clerk's action.
- **Coins landed on the pen arm** (shot 46): place the landing spots after the hand's path is known.
- All 25 shots draw in about 20-50 ms warm (first draws of new in-between sprites up to 160 ms; shot 31's blur transition frames slower).

## Cover: The Great Emu War (video/emuwar/build/cover.py, 2026-12-04)
- Import the story's grade by path (importlib from build/grade.py): `import grade` picked up the kit's grade.py first, which has no story table (no SUN).
- The emu pose "tilt" lifts the head and looks UP and away; to have a giant emu look down at someone use pose "stand" with pose_b "peck" at blend about .17, and view "34" so the deadpan eye faces the camera.
- The emu's neck must stay clear of the front figure's hat: with the gunner's head at x 790, the emu at x 250, s 2.4.
- A slouch hat at s 1.4 with face -1 shows its turned-up flap toward us and reads as two hats; turn the figure face 1 (flap on the far side).
- A gun "dropped in defeat" must show its whole length above the title: the Lewis gun hangs from the near hand at about 17 degrees, muzzle down-left, scale .66 x the figure. Steeper, the barrel went under the title and only the butt and drum showed.
- Kit `lewis_gun` with face -1: a negative angle points the muzzle UP.

## Emu War fix round, shots 1-24 (cut figures, gunfire, gore, shake, board, beats.json v2; 2026-12-04): mistakes made and fixed
- **Hands that entered the frame as loose arms** (shots 1-2 counter, 6 deed, 7 coin, 13-14 pen). A hand coming in must read as part of a person: run the sleeve and forearm to the frame edge on a natural line (from the bottom corners, not the side at mid-height), or put the person in shot. From straight above (shots 13-14) the owner is kit `top_person` (hat brim and shoulders), the arm starting at its right shoulder.
- **People and animals cut by the frame edge for no reason** (shot 11 rabbits behind posts and legs; shots 12, 15, 16, 24 figures on the edge; shot 21 prone crew's boots cut at the right). Before keeping a placement, work out the figure's full extent (prone_side spans about x-260*s .. x+1020*s for face -1, plus the camera push of up to 8 %) and keep it inside the frame. Only planned close-ups crop a body.
- **The muzzle was off the frame in the gun close-up** (shot 3): the gun has to fire IN the picture. Size the gun so the muzzle, the flash and the brass all land inside.
- **Gunfire is drawn, not implied**: kit `gunfire` (a flash star whose shape changes each round, on the round frame and the next, sparks, glow, smoke 40 f, brass arcs 22 f), `recoil` 2-3 px, a warm light pop (`L.glow_s`) on the gunner's face and the ground on flash frames, `hit_burst` (feathers and red puffs) on the hit birds, `blood_pool` under the dead. Firing stops on the jam word.
- **Camera shake**: only during bursts, 3.5-5 px a round in its own direction, eased out over 6 frames (squared), added on top of st["shake"] through `shaken(st, shake(f, shots, amp))` in the shot; nothing outside firing. Close gun shot stronger than the far one.
- **The round board's "ROUND" was 27 px tall** (Critic RR-11, the rule is 56 px). The kit board now never draws under 1.6x and "ROUND" fills its top line alone (cap 58 px); the number and "- EMUS" share line two. Measure lettering cap height with `font.measureText(bounds=...)`, not by eye at contact-sheet size.
- **A board wipe rounded up to the new number one frame early** (16 kept wipe steps: .988 -> 16/16 drew "2" written in, then the write started from nothing). An unfinished wipe never rounds to the end state: cap the key at 15/16.
- **beats.json channels not read**: blinks (`eyes` half/closed while `blink`) were ignored on figures drawn with a fixed eyes argument (shots 3, 15, 16, 17, 24). Every figure takes `eyes=eyes_of(st, id)`; a kit drawing that has a head (prone_side) takes an `eyes` argument and is kept per eye state. A blink inside a look-up keeps the look-up drawing (shot 17).
- **A pose that returns was drawn only one way** (shot 10: stand -> eat, then eat -> stand with the wheat; `mv` only knew the first). When pose is the old target and pose_b the way back, draw the blend back (`pose`, `pose_b`, `blend` read directly).
- **Removing a folder of temp images by wildcard is blocked**: write new outputs to a new folder instead.

## Smooth picture and reference lighting (user, 2026-12-04, Emu War rough cut; study `work/lighting/LIGHTING_STUDY.md`, sheet `work/lighting/SHEET.jpg`)
The user: grain on top of the video does not look good, everything must be smooth; fix the lighting, grade and highlights like the reference. Measured against ten reference Shorts:
- **No grain, no noise, ever.** Our grain gave 2-6 levels of high-frequency noise in flat areas, the reference 0.2. `scenelib.GRAIN_ON = False` (flag only); the kit's `places.grain()` is not called on any delivered frame or cover. Never add a random dither to a grade map either (it measured 0.6): make smooth maps small and scale them up.
- **Soft form light over the crisp shapes.** The reference turns every white face softly to rose-grey along its lower contour (face shade L 72-76) and darkens grounds toward the viewer. The grade now makes this from our outlines (`form light` in build/grade.py and kit/grade.py): keep forms outlined in the kit ink so it works.
- **Real blacks, deeper mids, held-down pale tones.** Black point 20 with a soft toe (ink luma ~12), mid gamma 1.06-1.12 on sunlit places (our noon places were p50 ~200, the reference 79-158), a highlight shoulder that keeps 255 = 255.
- **A colour mood per place** (coordinator / Critic): NOON, GOLD, MORNING, HAZE, DUST, DUSK, DRAIN, SEPIA, PAGE, LAMP, REDROOM, OLIVE, OFFICE, GREEN, DAYLIGHT in the grade's SHOT table. Plan the mood in the shot list's "colour" line; draw places less uniformly yellow from the start (our mid b 28 vs the reference 1-13: the grade cannot take it out without greening the white heads).
- Still weaker: broad soft body gradients and figure-on-wall cast shadows (kit drawing, not grade); dark browns stay highly saturated; the form light leaves a faint dark rim outside dark shapes on a bright sky.
- **Gunfire drawn too small to read** (lead check: a 140 px star, half cut at the frame edge, tiny red dots on far birds). A gunshot in this style is BIG: kit `gunfire(..., big=True)` draws a lobed fireball with 4 starburst points (orange with ink line, yellow, hot white core, about 230-280 px across at s 1.25), a screen-mode light pool (`flash_light`) of radius 300*s that visibly lights the barrel, face, hands and ground, thick spark streaks flying forward for 6 frames, big grey smoke drifting back over the gun, large brass. Frame the gun so the whole flash lands inside. Hits go on MID-GROUND birds (150-200 px tall), as splats (lobed blob with pointed splashes), with feathers already flung out on the hit frame, and the bird cut to a lying drawing with blood under it; never a round red ball (it read as a tomato).

## Emu War round 2, shots 25-49 (user after the rough cut + Critic review 2, 2026-12-04): mistakes made and fixed
- **Hands cut off from their person** (user: "the hand when the paper shows, the hand that signs... is cut"). 29 had an aide's two stick-arms from the top edge, 30 an aide's hand from the top and Pearce's from the corner, 37 a sleeve from the left edge, 41 a chalk hand from the right edge, 45/46 forearms that ended mid-frame, 48 two floating fists. Rule now: a hand belongs to a person in the shot. Tools in kit/emuwar_b.py: `reach_arm()` (a whole arm from a VISIBLE shoulder to any hand point, elbow by IK, stretched a little rather than broken), `top_person()` (a person seen from above-behind at the near edge of a desk shot: shoulders and head), `sign_arm2()` (an arm coming OUT of a pile, telegrams over the shoulder). A person holds his own paper (29: Pearce's bust and his arms). If an arm must come from the edge (46, 48 clerk), the sleeve runs all the way to the edge in every frame (draw it per frame from a fixed off-frame point, never a sprite whose edge end moves into the picture).
- **A kept sprite of a hand-from-the-edge was moved by an offset**: its cut sleeve end slid into the frame (46). Arms that track a moving hand are drawn per frame from a fixed shoulder or edge.
- **Hidden replace bug**: `s.index('SHOTS = {')` matched the module docstring and duplicated the whole file (the old shot functions overrode the new ones). Anchor file surgery on a unique string (`'SHOTS = {25'`) and grep `^def shot_` after every scripted edit.
- **Payoff pictures that did not read** (Critic RR-03/04): 32 is now a closer wide, three tiers of Members filling y 300-1000, the PM big in the lower middle at the despatch box, the table filling the bottom, tiers swapped on one frame; 48 is Meredith whole behind a lower desk, the ledgers a STACK of bound books (`ledger_stack()`: spines, gold bands, page blocks, labels) beside his thin report, desk drawers filling the bottom. A slab with a label is not a book: draw the cues that name the object (page block, boards, bands).
- **Eye glance by dissolving two eye drawings** gave four eyes. `doodle.draw_face` is wrapped in emuwar_b so eyes "look:gx,gy" slides ONE pair (shot 48 reads `look`).
- **Props in the caption band** (34 paper, 36 hands, 38 form and pen, 47 chins, 28 tank barrel): check the lowest point of every prop at its lowest move (paper.dy, ledger dy) against y 1290; shadows that must read go below 1440.
- **Lower halves empty** (31, 33, 35): a row of Members' backs (`backs_row`), the gunner's kit near the lens.
- **The end card darkened shot 48 to black**: scenelib's card darkens 85 %. `card_layer()` keeps only the card's own elements (drawn twice on a transparent picture, the difference kept) over shot 48 dimmed to about half.
- **Gunfire** (user): `gun_fire()` draws a burst (3 drawn flash shapes in turn, sparks, smoke puffs drifting, brass cases arcing out of the receiver, a warm light pool on everything round the muzzle) and returns the recoil (3 px eased out in 2 frames) for the gun-and-gunner layer; `dirt_kick()` for the misses; `fire_shake()` + `shaken()` add a small decaying camera shake through st["shake"] with a constant 1.2 % extra zoom so no edge shows. Put the muzzle point where the barrel really ends (measure on a still; the old glow sat mid-barrel).
- **No grain**: my `finish()` now passes grain 0.
- **Translucent fills are slow on this machine** (about 100 ns a pixel: a full-frame translucent rect 200 ms, an 800 px oval 50 ms under load). Big smoke puffs from 10 rounds cost over 100 ms a frame, and `places.glow` 16 ms a call. Keep only the newest 5 puffs (32 frames), use a kept gradient image drawn scaled for lights (`flash_light`), and check the cost of any big translucent effect before keeping it.

- (Lead, Emu War fire frames) My first muzzle flash (about 120 px) read as a spark, not a gunshot. A firing gun near the camera needs the kit's BIG flash: E._gunfire_big / E.gunfire(big=True), a 3-4 point starburst 200-250 px across, white core, orange rim, thick forward sparks, big smoke, large brass. Add an E.flash_light pool (source-over, alpha 170-190, "#ffb040") on the gunner's face and the truck or ground on the round's frame. A screen-blend pool barely shows on a sunlit scene. To bring a prone gunner closer and keep him whole, shorten him (prone_toss feet_up: knees down, boots in the air) and tilt the gun up toward the horizon, rather than cropping his boots.

## Miyamoto Musashi sample frames (2026-12-05, kit/musashi.py, work/musashi/): mistakes made and fixed
- **Look patches live in the story kit, not in doodle.py**: hard cel (Group.part soft 0), bolder black line (Group defaults INKB 10.5/5.4), 4-finger gloves (`hand_parts4`), oval `ground_shadow`, grade with ao .03 and no grain. Check the result at full size before trusting a patch.
- **`shade_of()` returns a skia Color int, not hex**: never wrap it in C(); use `hexmix()` when a hex string is needed.
- **A beard drawn as one dark shape over the lower face became a black mask.** Map the beard onto the ball, keep its top edge below the nose line, cut a mouth hole, use a warm dark grey (#5a4e54), not ink.
- **Jagged hair fringes ("wild", "tuft") throw their cel shadow over the eyes.** Musashi's "mane" starts from a high hairline.
- **The face-edge locks of `_turn_hair` (rule 53) read as a crack or blot across the cheek** on the jagged mane and on the samurai's `bald_sides` hair. This story drops them (`_turn_mane`, `_turn_hair_ms`). A tied tail drawn as a head part sits OVER the head and read as an ear or a lock across the face: it is now shown only from the back.
- **`M._floor_shield` drew a purple star disc under a lying figure**: no-op in this story.
- **The actor's returned y is not the head for kneeling stances**: `at_head()` measures the drawing's top.
- **Foreground back views at scale 1.6-1.75 read as pots or bombs** (a back head with no shoulders). Draw them at about 1.0 with the head at y 1700-1760 so the shoulders show, give them hair (young=True), a weapon, and a warm rim.
- **The hook's samurai hid the boy and his hilt poked the boy's face**: stage the small figure clear of the big one's silhouette; keep the big figure's head inside the frame (x <= 790 at s 1.7).
- **Props drawn after a figure hide its hand** (desk over the brush): draw furniture first.
- **toarray() of a skia surface on Windows is BGRA**: take [:, :, :3] as BGR, no colour conversion (the model sheet came out blue for red).
- **Hands with separation marks** (user, 2026-12-05: "the hands are not that smooth, there are separation marks"). The glove was its own Group pasted on the sleeve end: its full outline cut across the wrist, with a hem line, a cuff band and a dark sleeve mouth stacked there; grip fingers were separate outlined ovals; the fist thumb a closed pill; thick lines split the fingers; and the glove's shadow was cast in the hand's rotated space (wrong side). Fix in kit/musashi.py (`draw_arm`, `draw_hand`, same arguments as doodle's): all outlines first (sleeve at body weight, sleeve+glove union at `HAND_OUT` .78), glove fill with its hard cel shadow in the arm's space, sleeve fill OVER the wrist (its edge is the only hand/arm line), prop, then the wrapping fingers (thick line only where they lie over the prop), then short thin tapered finger lines (`HAND_LINE`) last. Fingers over a prop are ONE unioned shape; thumbs lying on the glove are one curved line, not a closed shape. Check: `kit/musashi_hands_sheet.py <kit> <out>` and work/musashi/hands/.
- **A writing brush pointing up** does not write: the brush points DOWN (wield("brush", 92, 120, 24, -6)) with its tip inside the paper's shape, clear of the sleeve. **A strike lands where the impact star is**: draw the star BEFORE the figures so the weapon's contact with the head stays visible, and keep blood splashes off the striker's hands.
- Still weak after this round: some hands are hidden by props or other figures (F1 the boy's hands behind Arima's arm; F2 Musashi's bokken hand behind his own hilts; F4 the carving pinch under the knife); the grip finger block reads a little like an "E" at 2x; F3 is busy and its foreground spearmen are dim; F5's oar lands on the face more than the crown and Kojiro's own miss is not shown; the cave rocks are blobby lumps; places are flatter and less textured than the reference's painted backgrounds; Arima's far hand is cut by the right edge in F1.

## Musashi 15 s motion test shots (2026-12-05, video/musashi/build/shots_15s.py): mistakes made and fixed
- **Placing figures by guessed feet put them too small, too low or cut by the frame.** Place each figure by a head target, reading the head point from the sprite's meta (`by_head`), never by guessing where the feet are.
- **The sprite cache key only covered each draw function, so changes to helpers and pose tables did not show up and old drawings came back.** The key must cover the whole file: VER = hash of the shots file.
- **Turning or scaling a big image every frame costs 40-400 ms.** Pre-bake turns at fixed steps (`turned_spr`, 0.1-0.5 degrees), bake slow-turning full layers such as rays per 0.2 degrees, draw fast spinners at reduced res, and turn and smear a whole-frame spin at half size before one upscale.
- **In a shot with the tilt baked in (shot 3), placing figures with the camera mapper `rk()` pushed them outward with the cover enlargement.** Inside a baked camera, place in plain screen coordinates.
- **A pose arm may be None (a back-view figure with hidden arms).** Without that, floating dark fists showed on a silhouette.
- **A short boy cannot strike a tall man's crown with arms at shoulder height.** Give him a jump or tiptoe and arms raised above the target's crown (`strike_down`).
- **A pointing glove gets hidden behind a near foreground silhouette.** Check the line from hand to camera and move the silhouette aside (shot 2: boy at x 110, not 250).
- Still weak after this round:
  - **Shot 2:** the boy's back is cut at the left edge, and Arima's point is small.
  - **Shot 3:** the stick crosses Arima's face rather than landing cleanly on his crown.
  - **Shot 4:** the villager's body is only implied.
  - **Shot 5:** the hero is small and dark, and the grass is heavy.
  - **Shot 6:** the challengers overlap Musashi and the counter.
  - **Shot 7:** not a true close high-angle shot, and the WINS/LOSSES lettering is small.
  - **Shot 8:** shows Musashi's whole body instead of a head-and-shoulders close, and the incense crosses his face.
  - **Shot 9:** the 3/4-back head is a pasted profile.
  - **All shots:** the places are flat.

## Musashi 15 s fix round (2026-12-05, after the rendered test, Gemini's notes and the frame-jump check): mistakes made and fixed
- **Shot 7: a hard vertical edge cut Musashi's spiky hair.** The kept sprite's canvas was too small for the hair: 1900x1500 with the anchor at 1300. Give every sprite canvas 300+ units of air above the hair spikes, and look at the bare sprite (scratch sp.py) before placing it.
- **The kit's head point (meta hx, hy) is wrong for leaning or shifted stances.** Measured offsets: stride about 90-180 px right of the drawn head; Arima's stagger 140 px. Measure the drawn head on the bare sprite and correct it, or anchor on a point you record yourself (the stick tip). Never trust by_head blindly on a leaning drawing.
- **A strike must land: anchor the striking drawing at the weapon's tip.** The hold function records the tip (local()), the sprite is re-anchored there and placed on the target's crown, and the beat's 70-104-100 % scale then grows about the tip, so the tip never leaves the crown. Show the overshoot as new drawings: a bent stick bowing past for 3 frames, springing back for 3, then straight (bent_stick, bow along sin(pi t) with the hand and tip fixed).
- **Anticipation reads only if the face stays seen.** Hands raised high in a side view cover the face. Put the hands behind the head line, with the stick up and back.
- **A peeking head at the frame edge floats.** Show the shoulders, and both hands gripping something (shot 4: a fence rail seen from above, both fists on it).
- **A 3/4-back head is its own drawing.** The kit's yaw past 90 degrees does not wrap the hair, and a clipped profile pasted on the back body reads as looking sideways. Draw the back hair over about 70 % of the ball, then the ear, cheek line, one eye, brow, nose tip and the beard edge at the far side. Hair parts that trail (the tied tail, the band knot and tails) are one layer pivoting at the knot, with the kit's own copy removed from the body drawing (a hat that draws only the band) so nothing doubles.
- **A frozen final hold:** breathe 1-2 % in sy about the feet, and sway the trailing hair 1-2 degrees slowly.
- **Chibi proportions cannot give "head, shoulders, hands in the upper 60 %" and "no legs" from a full figure.** For a close-up, use a scale of 3.3 with the hands in front of the obi (shot 8). For a high-angle close with the prop raised to chest height, let the body below the obi fall into a shadow gradient (shot 7).
- **Legs in the caption band:** cover them with a near wall and near ground (shot 6), rather than moving the figures up out of the shot.
- **A tumble is a set of drawings on threes, not one rigid sprite turning:** two flailing drawings alternate every 3 frames, the turn is stepped on threes, and the tilt is added.
- **A foreshortened point at the lens:** draw the arm as its own layer, short and fat and widening toward us with the sleeve's mouth open, with a glove at 2.7x. Keep it clear of the near silhouette.
- **Captions:** a line must never open on a word of two letters or fewer, or hold one word alone. The word-by-word reveal shows it alone ("HOW HE PULLED / IT"). captions.py now re-splits same-size two-line phrases (_rebalance).
- **Sprite light leaks between shots:** MS._light is global, and a kept sprite takes the light of whichever shot drew first. Set the light inside the sprite's own draw.

## Musashi fight stills, set A (2026-12-05): C1-C5, M1-M2, A1-A6
- Render a figure alone on a grid before placing it in a close frame: the head point, the fists and the hair overhang are not where the numbers suggest (C1's cord was first drawn across his face).
- A big dark foreground mass (Arima in C1) must sit at the frame edge, clear of the hero's face. The first pass hid the boy's face behind it.
- Silhouettes and figures in the air need ground=False, or the kit draws a ground shadow under them in mid-air (C3/C4).
- A leaping figure scaled up so that its feet reach the other man's head reads as standing on him. Make it smaller, higher and tipped forward.
- "Through the legs" built from two plain flared shapes reads as curtains. It needs an obi or waist across the top and rim light on the inner edges, and it is still weak.
- The cast shadow on a wall must not sit behind the title, or neither reads. Keep it to one side and dark (alpha 200 or more).
- skia-python has no Matrix.Skew. Use skia.Matrix().setSkew(kx, ky, px, py). box() needs a Color for its line colour, not a hex string.

## Musashi fight frames, the ambush B1-B9 (2026-12-05, kit/musashi_fights_b.py, kit/fight_frames_b.py, work/musashi/fights/)
Mistakes made and fixed (do not repeat):
- **Heads leaning in from a frame edge got tube arms** (B1): two draw_arm sleeves per head became a tangle of brown tentacles. A head from the edge is the head plus a shoulder mass toward the edge plus at most two gloves braced at the shoulder ends. No full arms.
- **Round vermilion pillar feet seen from above read as red balls.** A top-down architectural edge is a straight beam along the frame edge with joints.
- **Weapons rising in front of the main figure crossed his face** (B2, first try). Place every rising spear, bow and gun in the gaps between figures and end them below the faces.
- **A rig arm plus a separately drawn sword arm gave Musashi two right arms** (B6). When you draw an arm yourself, remove the rig's arm on that side (pose `bk_left`: a=None).
- **The rig's sword arm in a big back view put the hand and blade in the caption band at the frame edge.** Draw the sword arm by hand from the shoulder up into the upper frame (hand about y 880).
- **The sword in a front walk at s 1.8 points through the caption band whatever the angle down.** Hold it point-up and angled out (katana_red(-78)), or put it in a smaller figure.
- **Near figures at the side edges, turned by `rot` and `recoil`, put their faces past x 60 / 960.** Move them about 60 px inward after turning, and check the face itself, not the anchor.
- **ECU eyes (s 5-7): the beard's moustache sits right under the eyes and reads as a second pair.** Drop `scruff` for the ECU; dim, rather than black out, the band where the headband is, so the red still reads.
- **The flying crow from one drawing turned was a tangle.** Draw the far wing, then the body turned on its own, then the near wing over it.
- A sheathed pair at the hip plus a drawn katana in the hand doubles the sword: `opt=dict(swords=False)` when he holds it drawn.
New tools: `rim()` (a hard rim band INSIDE the silhouette, past the ink line, on the light side; the cel equivalent of a rim light) and `outer_rim()`; `rimmed()` in the frame file; `layer()`, `put_layer()`, `darken()`, `blur_layer()` (a motion-blurred foreground); cast "student" (one Yoshioka brown, headband or helmet, `armour=True`), "matashichiro" (the boy leader, too-big helmet, gold crest), "musashi_r" (red headband); `kabuto()`, `crow()`, `great_pine()` with textured needle pads, `yoshioka_banner(cut=, lean=, fall=)`, `lantern()`, `matchlock()`, `bow_prop()`, `spear_prop()`, `top_man()` (top-down helmet and spear).
Still weak (my judgement): B3's lone figure from above is a red ring on a blob, and the crossroads paths are still loud. B2's lower half is a wall of bushes. B4's folded arms read as praying hands. B7's lower half is empty black. B8/B9's lower 40 % is only his hakama. The near men's inner rim on small figures straddles the ink line, so it shows as an orange outline.
- Fix round, set A (2026-12-05):
  - Bare forearms: copy the cast spec with arm=dict(..., bare=True, short=True). That gives the sleeves-tied-back look without a new rig.
  - Legs in the air: pass legs=(dict(K=..., A=...), dict(...)) to actor. The values are in leg lengths, with x toward where the figure faces.
  - The kit's hair has a white streak (doodle.draw_head: a strokep with alpha 70 and width 13). To hide it, wrap doodle.strokep for that one figure.
  - A dark foreground mass beside the hero hides the hero's hands every time. Draw the big man BEHIND the hero; dark and huge still reads as a wall.
  - Legs from behind need sandals with heels and straps, pleats with lit edges and a shadowed outer side. Without them they read as curtains.
  - Two weapons meeting tip to tip must meet at an angle. Collinear blades read as one stick.
  - Wrapped grips: draw the glove as one contour (palm, four finger rolls, thumb), hilt longer than the hand, the tsuba and the wrapped grip left showing.

### Ambush fix round (B6a/B6b/B6c added, 2026-12-05)
- A raised second-hand weapon must clear the face: put the raised wrist behind and above the head (b wrist about (-110,-150)), never in front of it; test poses on a plain sheet (scratch pose test) before placing them in a frame.
- Silhouette/impact frames: blacked-out figures merge into one blob unless they are spaced with sky between them; keep figures at s .55-.85 and leave orange gaps around every head and weapon.
- Light-strip ECU: feather the strip edges (about 26 px) or it reads as a flag of flat bands; the strip must include the brows, not only the eyes.
- Foreground needles or foliage never go across the eyes of an ECU: corners and the dark lower band only.
- Lower 40% under a low-angle fight: fill it with blurred near legs, a dropped weapon or helmet, never leave plain dark ground.
- A step under a long hakama does not show; if a step is required, draw the lifted sandal and knee by hand instead of trusting legs=step.

## 2026-12-05 school-fight video, shots 1-14 (lessons)
- Never guess where a hand or wrist lands: draw the same pose once with gloves and once without, diff the alpha and take the components' centres (used for shot 9's stumps and shot 11's hands). A guessed stump landed on the face.
- A pose with arms spread wide puts hands at the frame edge as soon as the body moves; for a split-in-half body use a compact pose (hands to cheeks) so the halves can slide far.
- Let a cut reveal something: shot 8's halves part to show Musashi far behind in the gap. A 12 px slide read as two red lines and nothing else.
- Flying props travel away from faces and screen-fixed plates; plot the path against the head circle and the counter box before drawing.
- Sheathing reads only with three things: the scabbard mouth in the off hand at the hip, the steel visible between mouth and guard, the scabbard wide enough to hide the curved blade.
- Read the beats file's ids and timing first (ALIAS table in shots_school_a.py); a default-timed shot that ignores the Choreographer's swap frames is a bug, not a fallback.
- (correction, same day) "Cut in half" must read as two separate objects: draw the whole man first (3 f, guard up), then cut a body with hands at its sides into halves, each with its own ink outline along the cut, a wide solid red cut face (58 px) and a bone line, and tip each half out over its own foot so the background gap is 150+ px at the waist. Hands on the cheeks plus two red lines read as one man, not a cut.
- (correction) Raised stumps: front view, both forearms up and apart at chest height with the red end, a white bone dot and spray; a 3/4 pose with arms across the chest reads as a hug. The kit has no gaze control yet: eyes cannot be aimed at a prop.

### School fight video, shots 15-21 (build/shots_school_b.py, 2026-12-05)
- Read the beat sheet's drawing ids (beats_school.md) before drawing: every id must map to a kept drawing (DRAWINGS + check_beats()); parts like face.drawing / faceA.drawing pick face variants of one kept group drawing.
- The scratchpad is shared with other agents: keep test scripts in a folder of my own (scratchpad/artistb/) and import render.py by file path, never by name.
- A true-perspective floor shadow balloons at the near end and stops reading as a man; use a mild trapezoid (width x0.55 at the door to x1.3 near) so mane, shoulders and hilts stay readable.
- A dark sleeve on a dark kimono vanishes: a broken or important limb goes against the sky or a light ground, in a lighter sleeve value, with a rim.
- An overhead two-hand strike in profile hides the face behind the arms; use the 3/4 view and keep the hands forward at head height, so the eye and the gritted teeth show between arm and mane.
- "On top of the head" needs the hands at or above the crown's height: put the victim's head lower than the striker's hands (reeling), never the bokken rising from below.
- Crack lines stay on the top of the skull (above the brows); a zigzag down the face reads as a scar.
- In a tilted shot, everything that reads points from another kept drawing (crack, blood, star) must be drawn in the same tilted frame; points recorded inside fig_buf are in untilted drawing coordinates.
- Bloodshot rings round the eyes read as glasses; use two short red veins at the outer corner.
- (correction, review) Screen-fixed plates go at the very top (counter centre y 92, scale .54); faces never under a plate. Check flying props against the plate too.
- (correction, review) A head peeking into a top-down shot needs its body: shoulders, chest and both fists on a rail. Never turn a face upside down: wide eyes and an open mouth upside down read as a smile. Lean him in from a side edge (rotated 90 degrees) instead.
- (Review fix) A floor shadow is mapped with the hall's own perspective as a plane-to-plane homography (4 plan corners -> P(X, z, Y=0)), clipped for the reveal, with a DstIn gradient: dark at the feet, fading toward the camera. A hand-made trapezoid warp read as a ghost standing up.
- (Review fix) Check raised weapons against the frame top AND the caption band together: a long held weapon (wield L) does not shrink with the figure scale; size it so the tip stays in frame, and keep fists and weapon above y 1150.
- (montage v2) Before moving cut pieces, check which side of the line each piece is: a half-plane named "left of the direction" flipped meaning with the line's direction and moved the legs instead of the top half in 4 of 9 kills. halves() in montage2.py now returns (left/upper, right/lower) for downward or leftward lines.
- (montage v2) skia ColorFilters.Matrix offsets are 0..1, not 0..255 (an offset of 10 burned the blade reflection to white).
- (montage v2) A decapitated head must come from a pose with the hands below the neck, or the hands fly off with the head.

### Kyoto duels redrawn as cuts (kit/kyoto2.py, D1-D8, 2026-12-05)
- Hold callbacks get the hand in the figure's LOCAL units: map with c.getTotalMatrix() before using it on the canvas (aim(), rec(), probe() in kyoto2.py). Aiming two blades at one canvas point is how a clash reads.
- at="head" is not the real head for kneeling or leaning stances; use the real-head offset (musashi._top difference) and measure shoulders/stumps with probe(), never guess offsets.
- s=1.0 is a ~690 px tall, very wide figure: a two-man wide shot needs s ~0.6; a clash with both full blades fits at s ~1.1 with heads 700 px apart.
- The kit's "shout" mouth with closed or angry eyes reads as LAUGHING at phone size: a howl of pain needs the wail() overlay (big dark mouth with teeth, tear streams, stress lines).
- A cut-off limb at the shoulder hides under the head in 3/4: leave a short sleeve stub (hand None) and put the red end on it, the jet going into open sky.
- A sliding upper half must slide AWAY from the other figure and off the cut line a little (perpendicular push), or the halves overlap and the cut stops reading.
- (correction, user 2026-12-05) "Characters look like they are in the air." Every standing figure goes through grounding.stand() (kit/grounding.py): soles measured from the drawing, a hard contact shadow under each foot, a cast oval away from the light, floor marks overlapping the soles; cut pieces are planted at their slid feet; lower frames get floor_fill(). actor(..., ground=True) draws a soft disc that reads as a hovering plate (shot 11): pass ground=False and use stand().
- (Grounding, user note) "Characters look like they are in the air": every standing or kneeling figure gets (1) its real ground line measured from the drawing (kyoto2.feet_of: lowest opaque row, foot runs in the bottom 14 rows; at="feet" is NOT the floor for kneeling or leaning stances), (2) a dark hard contact under each foot plus a flattened cast shadow away from the light, drawn BEFORE the figure and never inside a rim-lit layer (the rim would outline the shadow), (3) the surface lapping over the soles AFTER it (grass blades; flat clods on dirt, since an arc read as an eyebrow). Wide shots need real ground in the empty lower 40%: path, stones and tufts growing with depth, near grass at the bottom edge, plank joints in perspective.
- For a shot with its own figure loops, run the same loop once with actor() swapped for the contact (shots_school_b.contact_pass), so shadows sit exactly where the figures are.
- Shot ids move when the shot list is reworked (school-v2: old 15-17 -> 20-22, D1-D8 = 23-30). Check the shot list's ids before trusting SHOTS keys; a stale key paints over another Artist's shot.
- (Animating approved stills) Split each still into PARTS (kyoto2.PARTS: part id, draw fn, pivot), each cached as its own trimmed layer over a cached background; channels are offsets from the still, so (0,0,0) reproduces the approved frame exactly. Re-render the stills from the parts and diff them against the approved ones before animating. Warm frames take 50-150 ms.
- A trail that belongs to the air (blood drops behind a flying arm) is its own part that follows the piece's dx/dy only; drawn inside the piece, it spins with the piece's rot and reads wrong (shot 25).
- (speed, montage v2) Kept layers must be cropped to what they drew: placing eight full-frame transparent images with a transform cost 500-1000 ms a frame; cropped (makeSubset) they cost 150-350 ms. Blit untransformed layers without a filter.
- (correction, Critic via Gemini, shot 29) The upper half "tilted back like a stiff cardboard cutout": a body piece that falls needs weight (ease IN: slow start, fast end, never out_cubic into the floor), a drawing swap for follow-through (arms lag up while it drops, flop down on the hit), a bounce and settle on the boards with a dust and blood splash, and the part left standing must react too (legs buckle in in-betweens, hips sink, feet stay grounded; the cut line sinks with the hips). Keep the landing pose inside the frame: measure the fallen piece's extents before choosing the curve.

### 2026-12-05 walks (Gemini on school v2: "a sticker shrinking", "a flat rig slide")
- A figure that travels must step. Use `kit/walks.py`: 8 drawings (contact, down, passing, up on each leg) swapped on threes, a 9 px bob (down is lowest, up is highest, made with `drop` so the feet stay planted), a roll of about 2.5 degrees over the standing leg, a hard contact shadow under the planted foot. `walk_draw` / `walk_fn` draw it; `walk_args(who, i, view)` gives the actor() arguments for a caller's own kept sprite. Views: back, front, 34, side.
- A full-length hakama hides the legs, so a walk reads as a slide. Walking robed figures go through `walks._walker`: the hem rises 120 units and each leg below is a wide trouser leg in the hakama colour (TROUSER table; pass `trouser=` for anyone else).
- Never move a whole figure 400 px in 8 frames on twos (the shot 5 villager): that is a pop. Start partly in the picture and lean in on ones with an eased start, 8 px past, 4 f back.
- Keep the caption band (y 1290-1440) off the feet: lift the figure (shot 19: S9_LIFT 110) or crop on purpose (shot 17: the body fades fully to black above y 1290).
- A beat key the drawing code ignores is a bug (shot 6 shadow scale 68 -> 104 -> 100 % was in the beats and never drawn). Check that every channel in a shot's beats is read.
- (Ambush 31-42, ambush2.py + build/shots_full_b.py) Sword kills in a montage: draw a TERROR drawing (victims whole, afraid, weapons up) and a CUT set (halves via split_at, limbs via limb()/region clips with cut_face + stump), swap on the hit, then part the pieces on t. Keep the hit's flash and the pieces in separate kept layers; the flash lives in the beats.
- A part's coordinates come from a grid test (scratch grid.py: the figure over a 100 px grid) before choosing cut lines; guessing a limb's place wastes renders.
- Star-imports skip _names (fight_frames_b._hold): import them by name.
- Windows file names are case-insensitive: never write sheetF.py from sheetf.py with sed > (it truncates the source).
- A shot whose light changes inside it (B9's sun) must not get its own grade mood if the previous shot is the same frame: the cut jumps colour. Give it the previous shot's grade (GRADE in the part file) and draw the light change in the shot.
- Continuity beats the brief: B1 asked for a cracked skull, but the approved D7/D8 cut Denshichiro in two; B1 shows him in halves. Say so in the report.

### 2026-12-05 secret, cave and ending (shots 62-79, build/shots_full_a2.py)
- A near-white beard on a white face reads as a jagged crack across the face (old Musashi, 71). An old man's beard is a mid grey fill: `scruff_salt` in kit/musashi.py, not `scruff_grey`.
- Grey streaks in a mane must stay inside the hair shape. Locks that run past the outline read as needles stuck in the head.
- A writer needs the brush in the hand (`hold=wield("brush", 92, 120, 24, -6)`), and the desk drawn BEFORE him, so the tip lands on the paper and not under it. Place the desk where the brush tip falls; do not move the arm to the desk.
- A kneeling figure's daisho sticks out behind him and is cut by the frame edge. A man sitting at home or writing has laid his swords aside: `opt=dict(swords=False)`.
- A wide open "shout" mouth on the round face reads as a laugh. Fury gets gritted teeth (`grit`) with angry eyes and brows.
- A line-up of five must fit in the frame, the punchline figure (Musashi, on the end) included. Do not pan past him.
- A stamp goes where its meaning is: "0 LOSSES" across the WINS tallies read as crossing out his wins. It goes down the empty LOSSES column.
- Captions come from the narration. If the voice says a number the fact sheet bans on screen ("61"), the caption shows it. Report it to the Editor; the drawing cannot fix it.
- 2026-12-05 (shots 32/37/38 fixes): a cut face drawn along the clip line extended across the frame becomes a long red-and-white pole once the halves part; draw the cut face only along the body's own length (ambush2.split_seg), keep it thin (w 9-16) and part the halves only a little (about 12 px, 2.5 deg) so the split reads like the approved B6a. Cut-off lower bodies in a top-down shot do not read as legs if they come from a front-view figure clipped in half (they turn into grey boxes or a dark ring): draw the legs by hand (two legs, feet, waist cut), lit cloth, a contact shadow, lying sideways and spaced out, at the figures' scale. A thing that must not be seen before its beat is not drawn at all before the beat; do not depend on an animation flag such as `visible`.
- 2026-12-05 (shot 37 again): "subtle" is wrong for a kill the user must read on a phone. A cut-in-half man is a K1 split: front view, lit, a thin line on the hit frame, then the halves tip about 10 deg apart about the feet so the head gap is 200 px or more, with a full red face and bone on each half and drops flying out of the gap. Clear every shaft out of the gap, and check at 1/3 size.

### 2026-12-05 the Kojiro duel (shots 43-61, build/shots_full_c.py, kit/kojiro.py)
- A layer turned in skia on this machine costs 80-300 ms (boat 140 ms, full frame 300 ms). Turn kept layers with cv2.warpAffine on the pixel array (3 ms): `_blit_rot` in shots_full_c.py. Keep the array in BGRA: a kRGBA image drawn on the BGRA surface costs 50 ms in conversion alone.
- A camera tilt (camera rot) goes into the turned layers (the boat's own turn, or baked into each layer with a translate-rotate before drawing), never a full-frame turn.
- Arm poses for a figure facing left (face=-1): x in the pose is mirrored, so a wrist at negative x goes BEHIND him. Check every new pose on a model strip (scratch m3.py pattern) before using it in a shot; three of mine put the hand in front of the face.
- A held blade must stay in the frame: at scale 1.6-1.9 a nodachi at -60 degrees leaves the frame and only the hilt shows. Hold it up and forward (nodachi_hold(285, 200) with kj_out), and check the tip lands inside.
- A layer drawn at (0, 0) on a small canvas is cut to a quarter. Draw small props at the canvas middle and blit with dx = x - middle.
- Hands behind the head (ms_sleep) on a front view are drawn in front of the face, translucent. A sleeper or a lying man uses ms_behind (hands behind the back).
- An "open" mouth with X eyes reads as laughing. Dead or dying gets "wavy" plus a drawn tongue.
- A body on the sand and the man walking away must not overlap: place the walker below and to the side of the body's feet, and walk him along the shore, not up through the body.
- Read the beat sheet's drawing ids through small tables per shot (`bd(st, actor, part, table, default)`), numbers through `an(...)`, overlays through `ovd(...)`; with no beats every shot runs its own default timing, so a missing id never blanks a figure.
- Cover (build/cover.py): a figure is about 600 px per unit of scale from the feet to the head centre. Work out the scale from where the head must sit; do not guess it. At 2.35 Musashi filled the whole cover.
- A towering enemy in 3/4 view with both arms over his head hides his face behind his own arms. Use the front view so the rage reads, and keep his head clear of the hero's head.
- (Critic full review v1, shots 45/58/60/61) A pose change that moves a prop (sword in hand -> on the back) is either a drawn hand-over or a CUT to a new framing; never a one-frame swap inside one framing. Shot 45 now cuts at f2247 to a closer, lower framing.
- A kill crack must read at 360 px wide: `KJ.crack_bold` (black V notch with a white edge breaking the head outline, a 14 px black zigzag with a white halo for black hair, branch, blood beads and runs), at least a third of the head wide. A thin red zigzag disappears on the red burst.
- A dead man is a lying drawing, not the standing one turned: arms at rest (`kj_dead_lie`), legs apart, head lolled, a contact shadow (the body's silhouette offset, 45 % dark sand) along the whole body, and nothing of him on a prop.
- Kojiro had the slim build with a full robe and read stretched next to the cast; kojiro.py now gives him the mid build, robe length 548, scale 1.03 (a little taller than Musashi). Compare every cast member side by side on a model strip before the first shot.
- A top-down close-up of feet needs the bodies too: shoulders and heads from above (`KJ.top_person` at about 4x) over the hems, the feet sticking out in front.
- 2026-12-05 (Critic v1): (a) a beats key whose drawing is a LIST (a cycle with cycle_on) was read as its first entry only, so the walk stood still for 95 frames; any list-valued drawing must be cycled in the shot code. A front-view walk in a full hakama shows no steps; walk in split trousers (walk_fn trouser=) so the feet show, and keep the stop drawing in the same costume. (b) Blood spray drawn from a cut point outward across the flying body reads as slash marks on a whole body; spray sideways out of the gap, and give cut victims pain faces and a wide (26) red face at the cut.
- 2026-12-05: at small scale the "shout" mouth (a wide trapezoid) plus solid wide eyes reads as a cheerful grin. For terror use doodle eyes="terror" (a white ringed eye with a tiny pupil) and mouth="scream" (tall, narrow at the top, no smile curve), plus sweat (EXPR b_terror38).

### 2026-12-05 Critic full-v1 fixes
- A light channel from the beats can run past 1.0 (a flicker loop added to 1.0). Clamp every light value to 0..1 before it becomes an alpha; a negative alpha crashed shot 77 into a placeholder card (FILE-01).
- A "SOURCE:" line makes every word beside it a claim. The counter's default has no source line; its label is 76 px, so it reads on a phone at the montage's scale of .54 (TEXT-01, MIN-06).
- A caption line never ends on A / AN / THE / OF. captions.py `_rebalance` now gives those a heavy penalty, and a line may open on an article.
- Caption band: check every kill frame for hands, hilts and blade tips in y 1290-1450, including the victim's own half-drawn sword. Raise the figure or change the blade angle in the kit drawing (montage2 K2-K6).
- A dead body at the frame edge with only the head showing reads as a severed head. Lay the body full length in frame with a contact shadow along it.
- A back-view walk on a fixed set is a walk in place. Scroll the ground under him, one step per stride (shot 69: steps69(u), u = lf % 12 / 12).
- The rig has no seiza: kneel2 reads as a folded standing figure. Draw seiza as the rig's upper body clipped at the hip, a low hakama mound with the knees forward, tabi soles just showing behind, and hands flat on the thighs (seiza_elder in shots_full_a2).
- A gag that repeats an earlier joke (the third "late" joke) gets replaced, not polished. Shot 66 is now the Fire book's "sun at your back".

### 2026-12-05 Dead Life (modern cast, UNLEARN) sample round
- Kit: `kit/deadlife.py` (modern cast YOU / uncle / mourner / newbie / friend / crowd / walker, modern clothes, phones, plates, portrait frame, funeral room, office, cafe, bedroom, sunrise street, `time_tag`), `kit/deadlife_samples.py` (s1-s7 + sheet; prints every hand outside the safe box).
- A smooth swept-up quiff reads as a bowl helmet or a beanie. Hair needs jagged lock tips at the top (deadlife "quiff") to read as hair at thumbnail size.
- A comb-over drawn in silver on a bald man reads as headphones; bald sides still read a little like ear muffs. Give old men a clear bald dome with small side tufts, checked at 360 px.
- A held prop (jacket on a hanger, plate) goes at the hand position the rig really drew: clear `MS.HAND_LOG`, draw the figure, read `HAND_LOG[-1]`, then hang the prop there. Guessed positions left a floating glove.
- In a high-angle crowd shot the figures below the hero are nearer the camera: draw them after the hero, or their phones and hands vanish behind him.
- A back-view figure holding something in front shows its hands on its back. Use profile for "holding up in front" beats.
- A jacket held up in front of a mirror reflection covers the face unless it hangs below the chin with the hands at its shoulders.
- Time tags: "1" in Gill Sans reads as "I"; use the F_BLACK font for numbers.
- A backlit hero standing in front of the sun hides the sun. Put a big disc behind the torso (it shows under the arms and between the legs) plus long rays, so "light behind him" still reads.
- "Not looking" background people: phone_look with eyes="down", or back views walking away; a bored front face with side eyes still reads as staring at the hero.
- A fore-and-aft arm swing (both wrists low, one forward one back) reads as walking; both wrists out at shoulder height reads as "ta-da".

### 2026-12-05 Dead Life v1 REJECTED: "does not match Historically" - the close-up lesson
- The user rejected seven well-built WIDE shots (small full-length figures standing in rooms). The reference's openings are almost all medium close-ups or close-ups: heads in the top 15-45 %, bodies cut by the bottom edge at the chest or waist, the main figure 50-80 % of the frame width, 2-3 people overlapping with one big in front, and a hand, phone or back of a head in the near edge. Read video/dead_life/style_notes_openings.md and look at the reference openings BEFORE staging any new story.
- Rendering on our rig at close-up scale (kit/deadlife_cu.py): `person()` = thin lines (k .42: our contour was about 5 % of the head width, the reference's is about 2 %), `warm_ink` (near-black line to warm brown 74,52,44), `mute` (saturation .82-.9; one accent colour only), `paint_shade` (soft painted gradient away from the light plus rounded darkening at the edges, over the hard cel). `backdrop()` draws the kit's full set and zooms 1.35-1.55x into the part behind the heads, blurred 2-3 px and muted, so the place stays readable but softer than the people. `light_behind()` puts the strong warm light behind the main head; `drop_shadow()` gives the overlap depth.
- Rim light and outer glow at close-up scale must stay thin (3-9 px, glow alpha .4-.5); at 6-20 px the rim reads as a cream sticker outline round the figure.
- doodle.HAIR_SHINE (new, default 70) turns off the white streak on hair; in close-up it reads as a headband.
- The hoodie's rolled hood rim (deadlife._hood_rim) reads as see-through smudges in close-up; the close-up script leaves it out. An arm whose upper part lies over the torso (clutch) also smudges: use "clutch_w" (elbows out), "collar", "laugh_belly" and the other close-up poses in deadlife_cu.py.
- A back-view head needs hair down to the nape (quiff back path now reaches y 84), or the white lower head reads as a face upside down.
- A held prop on a wide-build arm reaches far: check HAND_LOG and pull the wrist in (eat_hi) before it leaves the frame.
- Gags in the reference's manner: tag_ref (heavy white capitals with a thin coloured bar, like the LONDON 1814 card), mission() gold banner, hud_bar (name, LV, bar), toast ("NEW PLAYER JOINED"), a counter ("JUDGED x47").

## 2026-12-05 Dead Life round 3 + the 15 s shot drawings (lessons)
- Emotion needs light, not just a face: dread/shame/grief = gloom() shade over the upper face to the eyes + gloom lines + pale grey-blue skin; then a colour wash per mood (violet judged, blue-grey grief, warm hunger), with a lit hole kept on the reacting character.
- Sets behind close-ups: zoomed kit set, blurred, line ink lifted to a mid warm tone, contrast down, warm haze thicker at the top. No hard black lines behind faces.
- Funeral black is a warm charcoal (#625a5c) with folds (_folds), never near-black. Close-ups need doodle.ARM_JOIN=False (the join patch made see-through arm lobes) and HAIR_SHINE=0.
- HAND_LOG lists the b (rear) arm FIRST. Calibrate a new pose with a zero-wrist probe, then solve the wrist offsets; never guess signs (I guessed wrong three times on shot 1 and 8).
- stance="lean_in" moves the head far off (x, y): useless for placed heads; use stand + rot.
- A full-frame turned drawImage costs ~0.5 s: draw the spin flat once and turn it at half size with ghosts (spin_draw), ~0.25 s a frame.
- Build shots as kept layers (build/shots_15s.py: builders -> build/cache/dl15 PNGs), read every keyed id/channel from the beat sheet and the beat frames from the shot list; never hard-code a beat frame (shot 6 BITE=46 left the crumbs hanging).

## 2026-12-05 hand styles A / B (user: "the problem is still in the arms, only where his fingers are")
- musashi.HAND_STYLE ("current" | "A" pointy gloves | "B" round hands), read from the env var HAND_STYLE at import; shots_15s.VER includes it, so each style caches apart. Default stays "current" until the user picks one.
- A: every finger is `cone()` (a soft cone bent on a quadratic curve, sharp tip), the hand is ONE union with no inner lines; a white glove cuff sits at the arm's end, its line clipped out inside the palm, and the palm is refilled over the sleeve end (else a thin blue sleeve strip shows between cuff and hand).
- B: a ball; a held prop sinks into it (the ball's lower lens drawn back over the prop) with a small contact shadow; the cuff ring is in the BALL's frame, the ball redrawn over it.
- Cuffs and bars: on very short (end-on) arms the sleeve end is the whole arm. A cuff laid along a turned hand swings out into a white bar; lay an A cuff across the ARM's end, and keep B's cuff under the ball.
- Pointy fingers turn to claws or teeth when their tips fan out (open hands hanging down) or stand in a row (curled grip). Keep a grip's tips bent back into the wrap (pw .35, bend 7) and cones short and fat (pw .5).
- s8: in B, Grandma's figure is drawn with hand=None and her two balls are overlays in front of the phone corners. The right ball STRETCHES up the screen to tap, as one capsule and never as a second ball. Three balls read as three hands.
- The stuffed-cheeks overlay in s6 is cleared in a circle round the sandwich hand (S6_HAND), so the hand stays in front of the face.
- Shot 8's tap is at f760-765 (phone_tap). Check the beat sheet's drawing names before choosing a still frame; my first pick, f765, was already back to phone_a.

## 2026-12-05 style B made the Dead Life default; 15 s weak spots fixed
- deadlife.py sets MS.HAND_STYLE = env HAND_STYLE or "B"; Musashi and the other kits keep "current". shots_15s VER hashes MS.HAND_STYLE.
- B on end-on arms: the sleeve's flared end capsule showed as a bar under the ball. In B the sleeve ends in a plain round end and the WHOLE ball is drawn after the sleeve; any prop is drawn after the ball and the lens goes back over it.
- A ball tap is a POKE: the ball nudges 7 then 22 px toward the screen, with two thin white rings on the glass. A stretched capsule read as a squeeze.
- The under-eye wrinkle curve reads as a second pair of shut eyes on a 3/4 head. Use marks=("wrinkles_soft",): crow's feet and brow lines only. It is in doodle.py and all three Dead Life elders use it.
- Back-view heads need hair to read: soft lighter strands clipped to the head (back_hair), a top rim from the light ahead, darkening .93 rather than .8. A bun with a spiral read as an eye; use three strand arcs and a pin.
- A raised plate must be held BESIDE the head (elbow out), not across it, and at plate scale .7 or more. At .5 the food pile is unreadable.
- Seen from high up, rows of chair backs read as a brick wall. Draw only the chairs people sit on, plus one or two empty ones, with carpet and an aisle runner round them, and spread the people apart.
- Overlays (the app panel) are placed by an on-screen transform (APP8) so that they never cover a face.

## 2026-12-05 Dead Life full video, batch B (shots 24-40)
- Name kept drawings by the beat sheet's ids from the start (b24_you_small_blank ...). Writing shots under my own names first meant rewriting all 16 when beats_full.json came in.
- Batch A's shared models went into deadlife.py (you_room, person + person_extras, bus_stop), not into a deadlife_a.py. Check the kit files for a "SHARED MODELS" banner before building stand-ins.
- A thought bubble over a head-and-chest close-up has to sit fully above the hair: head top is about y - 1.6 * 113 * s. At s 2.2 with the head at y 840, a bubble ending at 630 covered the quiff (shot 31). Fix: s 2.0 at y 930 and the bubble ending near 540.
- If the gesture is aimed at a figure, the figure must stay clear of the arm. In shot 28 the flick hid the cardboard uncle until he was moved in front of the other two, with YOU pushed right.
- The person seen from behind, close to the lens: shade_layer .6 on black hair turns into a black blob. Use .82-.9 and two warm rims (side and top) so the head still reads.
- Eye glints placed by the head-circle math landed on the brow line. Use the warm glow only, or put glints at the face kit's own eye positions.
- Every edit to shots_full_b.py changes VER, so every b-shot gets rebuilt (about 3 min). Batch the fixes before running the sheet again.

## 2026-12-05 Dead Life full video, batch A (shots 9-23)
- Head radius for overlays on a K.person head is about 85 * s * spec scale, not 110. The wig sized from 110 covered the eyes; the braid sat off the head.
- Accessories that must be drawn over the hair (wig, clip on the wig, court tabs) are overlay functions in deadlife.py (wig, wig_clip, judge_tabs, person_extras), drawn after the figure. The clip goes on AFTER the wig or the wig hides it.
- Read MS.HAND_LOG / HAND_CTR at build time: it showed hands in the caption band (shot 17 hands_down at y 1364, the shot 18 strum hand at 1434) before any picture was looked at. Use chest poses (clutch) or raise the wrist.
- A guitar is placed from the two ball hands, not by a hold: draw the figure with hand None, lay the guitar along strum hand -> neck hand (neck hand 300 units up the neck), then draw the balls over it. At 270 units the headstock left the frame.
- Scorecards held up go on the OUTER arm (pose card_hi, b arm). With the lead arm, the cards of both side judges covered the middle judge's face.
- A speech bubble beside a 3/4 head must sit outside the head circle (x < head x - R), not merely near the mouth. The 70 px "hi" first landed on YOU's own cheek.
- Same colour on same colour vanishes: YOU's mustard sleeve against a rail of mustard hoodies. Put the rail in shade (lwash dark with a keep hole on the lit jacket) and give the sleeve a top rim, an under rim and a heavier shadow.
- Silhouette shadows only read on a lit patch: paint a moonlight parallelogram on the wall where the shadows fall.
- Thought-bubble tail puffs drawn white next to ball hands read as extra hands. Tint them in the bubble's mood colour.
- In a wide shot of many identical things (the graveyard rows), the one that matters needs light (a soft glow), size and a different texture (tall grass) to be found in 1 s.
- An empty lower third under a window shot: mirror the lit window on wet pavement (the cached layers drawn again with sy=-1 about the sill, clipped below it, at alpha .2).
- Raised scorecards on side judges: keep the hand inside x 60-1020 (wrist only about -12 out from the shoulder at s 1.2). The first outer-arm try put both balls on the frame edges (x 33 and 1022).
- Silhouette shadows from side-view figures read as heads (round bumps) at alpha .86 on a lit patch, but glasses and a bun do not survive as silhouette. Add the profile shapes by hand if the gag needs them.
- Coordinator review of batch B, 2026-12-05: a small full-length figure in an empty room was rejected again (shot 24), and so were front-on symmetrical poses with the arms hanging (26, 31, 34, 39). Every YOU now gets a three-quarter turn, a lean, and arms that act: hands in the pocket hunched, a hand rubbing the neck, a collar pop with a fist up, a striding fist. Even the "empty" beat is knees-up and fills 75 % of the height; the room around him carries the emptiness.
- A held instrument: draw it as a whole prop (body and neck) along the line between the two ball centres, with the strum ball on the strings below the hole, then draw the balls again on top. A body-only guitar with erased circles read as a disc. Batch A's guitar_a pose with a held guitar does not work seated: it threw the guitar out of the frame.
- A raised fist on the side facing the frame edge gets cut. Mirror the figure (face=-1) so the fist rises over the open side, and keep the ball 60 px inside.
- A board lying on the floor reads only when drawn as a board: light top face, a darker cut-edge strip, an ink outline, a contact shadow and an arrow. Squashing the standing picture flat gave an unreadable dark smear.
- Seated background figures: a table in front that hides their laps, with leg shadows, grounds them in one move.

### Dead Life batch A, pose fixes (2026-12-05)

- **Front-on with both ball hands at the chest reads stiff.** The coordinator flagged s17 and s18 for it. Give the near hand and the far hand different jobs: one up at the head, or one on a prop, and the other resting low. Turn the body three-quarter and tilt it a little (rot about 4-6).
- **A strum hand drawn as a lone ball over the sound hole reads as a disc.**
  - Put the strum hand just below the hole: guitar local x -80, between the hole and the bridge.
  - Bring a wide sleeved forearm (150 px) to it, over the top of the lower bout.
  - Code: `place_guitar_34` and `strum_arm` in shots_full_a.py.
- **A back-of-head in the foreground goes flat when darkened hard.** Darken it less (.62 instead of .78). Tilt it about 10 degrees, show an ear past the hair edge, add a lit sheen crescent on the lamp side, and put the rim on that side.
- **Wide dark areas such as bench fronts and floors are dead space.** Carve them with lighter panels and a gold crest, and lead in with a carpet in perspective. Keep the mood colour.
- **A bed in the foreground solves "sitting up" without drawing legs.** It also keeps the near hand above the caption band: rest the hand on the duvet's top edge and draw that hand over the duvet.
- **sheet15.py changes directory into video/dead_life.** Always give it absolute output paths.

## Cover: Dead Life (video/dead_life/build/cover.py, 2026-12-05)
- **Judges in lean_in with rot were huge and showed no phones.** Their heads landed about 100*s px from the anchor, and the phone hands went behind the other judges' heads. The first two layouts were just a wall of faces.
- **Without a stance, the figure's (x, y) is its head centre.** The phone_up phone then sits about (+188*s, -12*s) from it, on the side the figure faces. Place the phones first, then the heads.
- **Two raised phones on the same column read as clutter.** Give the far row arms crossed, and keep phones only on the near judges.
- **The phone prop's screen already shows YOU and a REC dot.** Do not add REC dots by hand: guessed positions landed on the faces.

## Dead Life Critic minors, batch A (critic_full_v1.md, 2026-12-05)
- **MIN-03 / PAT-01, shot 10:** the new hire was a standing rig turned about 25 degrees as one piece, not in the chair and cut by the right edge.
  - "Sits in your chair" means stance `sit_front` with a seat, hips on a seat cushion, a gas lift and wheels, and feet on the floor with contact shadows. The lean comes from the pose, never from turning the whole figure.
  - Print the figure's alpha x-span at build time and keep it inside 60-1020.
- **MIN-02, shot 11:** the window name was reversed. Reversed is right only when the camera is INSIDE. `cafe_glass` now takes `mirror=`; from the pavement use `mirror=False`.
- **MIN-01, shot 15:** a banner sliding in at the top covered the bird's head, the thing it is a gag about. Work out the bird's head top (y about 343 here) and keep every overlay, including its settle overshoot, above it.
- Critic v1 on batch B (MAJ-01..04, PAT-01, MIN-04), 2026-12-05:
  - Run band_check after every pose. A ball hand hanging at the side lands about 2-2.6 x s x (the hand's y in the pose) below the head centre. At s 1.8-2.4 that is in the caption band. Lowered hands go to the zip or pocket (pose y at most ~100); a held bag is lifted to the chest.
  - Neighbouring shots must not share both camera height and arm pose. Plan the run as a table first: 24 high + seated on the bed, 26 eye + hands in the pocket, 27 low + arms opening, 28 profile + flick, 29 past the board's back + bag at the chest.
  - Low camera: warp the figure layer with low_cam (top pulled in), pitch -20, and add a chest rise and a 3 % push-in that settle within the shot. On the pay-off beat, view "34" turned his face away from the lens; use "front" with asymmetric arms.
  - The person thread needs her face. A back-of-head figure never pays off the "kind stranger" beat. Show her three-quarter front below the band, smiling, with the clip and the book lowered.
  - In this kit, head_rot is a head tilt (roll), not a turn. view "side" already gives a one-eye profile.
  - The beat sheet's dx for a crowd layer can push edge figures out of the frame. Scale it (x .55) and say so to the Choreographer.

### 2026-12-05 Dead Life full-v2 (funeral opening 1-3, wake-up 16-17; build/shots_v2.py)
- Mourners seen from above (shot 1): fade_body keeps the head plus the OUTER shoulder only, capped at the head's inner side; never darken-and-fade a whole limp body: the soft dark arms and their blurred drop shadows made a dark smear across YOU's eyes. No blurred drop shadows on figures leaning into a top-down frame.
- A figure drawn and then rotated with warpAffine (lying profile, shot 2) must be drawn well inside the canvas first: drawn at x 960 its face ran past x 1080 and was cut flat before the turn.
- Restage when a mourner hides behind the hero (shot 16: the uncle at (340, 540) was fully behind YOU's head). Check every listed person is visible in the first render.
- Wide-armed poses (bolt_up) at s 2.3 put a ball hand off the frame edge: check MS.HAND_CTR against 0..1080 and shrink or move the figure.
- A face-on prop used as a full-frame wipe must still read as that prop at full size: plain satin quilt read as wallpaper; wood with a raised panel, brass corners and an R.I.P. plate reads as a lid.
- A white petal on top of a head reads as a halo; keep it small, tilted, and inside the hair mass. A petal beside the cheek reads as an earring.
- Ids and channels follow the Choreographer's beat sheet names exactly (beats_full.md 'full-v2 redraws'); swap drawings (flash, blink) are whole drawings, not alpha overlays.

### 2026-12-06 Mouse Jar shared models (kit/mousejar.py, work/mouse_jar/model_sheet.jpg)
- The rat is a real rat (four legs, haunches, thin front legs with pink hands, ringed tail); only the face is cartoon (the cast's oval eyes, short brows, talk mouths, buck teeth). Sitting up = on the haunches with the front paws curled at the chest; straight front legs to the ground read as a man on stilts.
- Cartoon animal heads need about 1.2x a real proportion or the expressions vanish at story scale; keep eyes and brows inside the cranium (a brow over the snout's slope floats outside the outline).
- Eating: paws and the grain sit under the snout, never over the eye.
- deadlife.rim(L) puts the rim band on the side AWAY from L (it tests p - L*d outside): for a rim on the upper left pass L=(0.4, 1).
- Rice against the glass must be packed (about 900 grains per 0.5 m of jar), or it reads as snow in water.
- In the from-below jar view, anything on the rim is clipped inside the opening and the rim ring drawn over it.

### 2026-12-06 Mouse Jar batch A shots (video/mouse_jar/build/shots_full_a.py)
- An overlay kept as a layer (tag, z bubble, rolling grain) must be drawn at its real place inside the layer and scaled about that point; drawn at (0, 0) and moved with dx/dy, half of it was cut off at the layer's edge (JUMP: EASY showed as 'EAS').
- Side-view rats are about 3.5 body-lengths wide with the tail: at s 1.45 from x 420 the tail ran off the left edge. Check that the tail end (-380*s from the ground point) stays inside 0..1080 before choosing the scale.
- A top-down jar needs a world around it (shelf boards from above); a black surround reads as a hole in the frame.
- Pure white rice under the cold night light reads as snow; rice behind glass gets a warm cream (#eedcb2), and close-up beds use bigger grains (gs 3.2-3.4) so they stay calm.
- A head with no body (the friend over the rim from below) must not end in a hard straight cut: fade the neck out over about 70 px under the chin.
- Shot timings come from the shot-list beat frames through bt(); the defaults in the code only matter if a beat is missing, so a re-timed shot list needs no code change. A shot that is removed (3b) is dropped from SHOTS, and its beat moves into the shot that now covers it.

### 2026-12-06 Mouse Jar batch B shots 20-42 (video/mouse_jar/build/shots_full_b.py, kit/mousejar_b.py)
- The mouse_jar timeline only moves the camera for 'zoom_from'; the shot list writes camera {z0, z1, about}. Until beats exist each shot drives its own camera from those (autocam(st)); otherwise every shot is locked at 1.0.
- A fat side-view rat on four legs hides its legs under the belly: 'stand' at size fat reads as lying down. Weak-legs shots need their own pose with the body lifted about 170 units (stand_tall / _w / _b) so the thin legs show.
- On his back with the paws up over the head (back_c) the face disappears behind the paws. 'Belly heavy' = back_ball: the paws up from the chest, the body ry x1.3, so the belly is the biggest shape.
- The rotated jump pose (rot -58) turns the near ear over the face; at rot about -34 (jump_b) the face still reads.
- From high behind the rat (paws on glass) long thin forearms from the frame edge read as two poles; the back of his head and shoulders at the bottom plus short, thick forearms read as a rat looking down.
- Rat paws: four short fingers (about 40 units), never long human fingers; at extreme-close scale the long version read as starfish hands.
- A big flat pale oval behind the paws (his belly) reads as an egg; through-the-glass fur is a soft dark gradient with fur strokes, blurred.
- Cold dawn shots outside the glass went flat grey (pale wall + glass haze + wash): the cold wall must be dark (#4e566a to #262c3a), glass highlights at 0.7 strength, vignette about 215, and one warm pool on the rat.
- 'JUMP: IMPOSSIBLE' at full size runs off the right edge at x 790: long tags move in and shrink (x 770, s .84). In a shot where a character owns the top right (42, the friend on the rim) the tag goes top left.
- YOU in the dead_life kit: K.person(y) is the head centre, the head radius 88*s, the feet about 620*s below; ball-hand y = y + (pose y + about 160)*s, so a typing pose needs pose y near -15 to put the hands on a desk at head + 145*s. Check MS.HAND_CTR against the band before keeping a pose.
- A lying figure = the upright drawing turned once with warpAffine (+72 degrees: the body goes right, head on a pillow at the left) with a blanket drawn over the body; the phone hand then sits up by the face on its own.
- A zoom of 2.4x into a small room needs the room as a 2.4x layer (Hi) laid over the 1x set; but at 2.4x every dark prop near the start framing dominates: keep dark objects (the guitar case) out of the zoom's start framing.
- (review) The hook frame must be cinematic: the light source in the picture (the glowing rice behind the glass), the rat big, pressed on it (cheek and paws flattened on the glass line), lit from the source side with a cold edge on the other, the far side in shadow, the frame filled. A front-on rat spread like a cross on an empty glass wall is not a hook.
- (review) A side-view head turned to the glass loses its face when the snout is cut at the glass: press with the front view turned 3/4 (yaw .7) instead, so eyes and nose stay visible.
- (review) Rats never lie spread-eagled like a person: on the side (collapse), curled, or belly-down with legs tucked; on the back only briefly, knees bent (pose 'lounge').
- (review) Do not run four top-down circles back to back (10, 15, 17, 18): restage the talking shots low and from the side, or over the shoulder at an angle (jar mouth squashed to an ellipse).
- (review) Small figures on a big plain block of rice read as empty: frame the rat big with the level mark next to him, the tail not under the tick.
- (review) Every shot gets one motivated light: FALL in shots_full_a.py adds a falloff from the light source to the light layer, and the rats carry a deeper painted shade (.26).
- (beats) Once beats_full.json exists, every shot is driven by it: name kept drawings exactly as the sheet's ids (rat_flat, climb_a, dazed_b, talk + mouth, r0-r2, disc_bite, full_mark ...), place every actor through its channels (dx, dy, scale, rot_add about the drawing's own pivot, alpha, visible), build one drawing per mouth (m a e o f) for talking actors, and read the rice clock 'level' (side views: px offset; inside-up: sky-circle scale). Check the ids against beats_full.md section 1 before building, not after.

### Mouse Jar batch B, beat-sheet pass (2026-12-06)
- Name kept layers with the beat sheet's drawing ids (head_up, talk_m, breath_in, cling...) and read every channel through put()/chf()/ov()/lightch()/bgch(); a shot that runs its own timing while the sheet exists is a bug.
- A talking line needs the mouth in clear view: no paw or food at the mouth during talk drawings (21: sit_up_c to talk, sit_eat_c only for bite/chew); any add-on (cheek pouch) must be placed from the same pose's head point.
- A cross-fade between two tags: both on one centre and one size, or the two rectangles double up.
- A figure leaning in over a round opening seen from below: head toward the centre, body pointing outward, clipped by the opening; never let it touch the hero's hair (42).
- Rice clock in a side view: rice as its own layer, moved by (level0 - level) * jar height and clipped at the jar bottom; the rat rides on it.

### Mouse Jar batch A, Critic fixes (2026-12-06)
- The hook needs three layers that fill the frame: a foreground press (rat 3/4, cheek and paws flat on the glass, reflection bands, breath fog), the light source in the middle (gold rice), and a back layer (shelves, window, moon). No flat empty area over 20 % of the frame.
- Two shots in a row on the same subject change the camera height, not only the pose: 16 is low, so 17 is a high 3/4 from the friend's spot over the rim (friend's head lit in the foreground, never a silhouette), and 18 stays top-down.
- Labels on jars and heads seen from behind are placed out of the caption band (y 1290-1440) when the shot is designed, not moved after the Critic finds them.
- Calendars: one month starting MON 1; day n shows weekday (n-1) mod 7 from MON. Check every calendar against the DAY counter before drawing.
- "He grew fat" is a low camera looking up at the rat with the FULL mark far above: height is told by the angle.
- A dark figure under a big graphic (red X) needs its own rim and size, or it disappears behind the graphic.
- A helper called in a builder must exist before the sheet runs: build each changed builder alone (render.py still on one of its frames) after every edit; a missing helper shows as SHOT FUNCTION FAILED on the sheet.

### Mouse Jar batch B, Critic fix round (2026-12-06)
- Calendars are story clocks: day n = weekday WD[(n-1)%7] from MON 1, matching the DAY counter in the same frame, never running backwards (helper wd(n)); a static calendar in a shot whose counter rolls is a wrong word on screen.
- A cross-fade of two tags must never show both: old out fully, then new in.
- Never stack the same camera height three cuts in a row. A cheap, honest angle change on a finished picture: draw off-screen and tilt (warped(): 'low' = verticals converge upward, 'high' = downward, widened edge cropped, never shrunk); a real redraw is better where the shot is key (30 from the rim, 40 straight down onto the bed).
- A friend "waiting on the rim" seen from below: a bust (ears to the rim, chin to the middle) that melts into the light (fade_dir), paws beside the head on the rim edge - never the full body cone, never upside down.
- A head-only reflection must be the size of his head: fade the reflected body away.
- Labels, props, faces off y 1290-1440: raise the jar and shelf (base ~1180, shelf ~1320) rather than cramming; a rat on rice needs >= 60 px and a rim light to be found at phone size.
- Gag words must be readable at phone size: one big word per tile, or one big sticky note in front of everything.
- A crouch is a spring (crouch_t: haunches up, head low), never the flat 'land' drawing; lying on the side (side_lie) is not lying on the back.
- When a replace eats into a line that ends in a comment, the rest of the line becomes comment: check the shot after every scripted edit (40 lost its blanket this way).
- (touch-ups) A rat on his back is lazy, not spread: hind legs tucked, knees bent together over the belly; only the front paws sweep, long and thick enough to read at phone size, pointing out to their own side (never crossing over the head).
- A low camera reads only with three cues together: walls converging upward, the rim small and high with sky in it, and the subject's eyes turned up with whites showing (eye kind "upw"); a dot pupil moved 5 px does not read. A beat that slides a key mark out of frame is scaled down until the mark stays in frame.
- A figure must not sit under a big graphic: move the graphic onto the thing it cancels (the X over the cat's eye, over the bin) and the figure clear of it; then check both frame edges for nose and tail.
- Tails that hang into the caption band get a curled tail path (rat_front tail=...), or the figure is raised.
- (17 fix-check) Never pass a pose index as `k` through rat_v / view_layer: there `k` is the LINE WEIGHT, so k=1, 2 drew the sweep frames with ink 2-4x thicker, which read as a dark rat with doubled limbs every swap. Pass it under its own name (rat_top sweep=). After any cycle of drawings, measure the mean brightness of each drawing's frame: they must match.
- Drooped ears hang down beside the head (top below the crown), not tilted ears still standing above it.

## Circle Toon 3D look (learned 2026-12-06)
3D videos in the Circle Toon History look are built by the Blender artist (`.claude/agents/historically-blender.md`,
kit in `build/blender_ct/`). The 2D Artist still owns the 2D assets the 3D needs: **the face drawings**, covers and the
caption font. The spec is in `reference/circletoon/analysis/TEACH_ARTIST.md`:
- **Faces**: flat black 2D features on a white ball (no nose, ears or hair). Line weight is about 2 % of the head diameter, thick and brush-like with tapered ends. Eyes at y 0.42 and x 0.35 / 0.65, brows at y 0.30, mouth at y 0.60 (fractions of the head square).
  - The atlas is `build/blender_ct/faces.py` → `tex/faces.png`, with 16 cells so far. TEACH_ARTIST section 3 lists the 20 faces to draw. Add the missing ones to the same atlas grid.
  - Tongues are pink (230, 180, 180). Ink is pure black even in the shadow side.
- **Head**: one hard grey shadow (about 160 grey against white, no gradient) and a thick black outline, 2-3 % of the head width. Gloves get the same, with three fingers plus a thumb.
- **Everything else is realistic**: costumes, props and places are photoreal PBR, never drawn or outlined.
- **Colour**: heroes in neutral, indigo or dark; enemies in red.
- **Captions**: one uppercase white word with a 5-6 px black outline, 77 px tall, centred at x 540 and y 1345-1422. Font Komika Axis (fallback Luckiest Guy).

## Butterfly & Cockroach kit (learned 2026-12-06)
Kit: `kit/butterfly.py` (cast, faces, poses, props, insects, dog) + `kit/butterfly_b.py` (3D-projected places and their light). Sheets: `video/butterfly_cockroach/work/model_sheet.py`, `places_sheet.py`.
- **Turned hair blots the cheek.** The kit's turned hair adds two face-edge locks; on short styles in 3/4 they read as a dark blot on the cheek. Use the `<style>_m` variants (`tuft_m`, `short_m`, `bun_m`), which turn the hair with MS._turn_mane and leave the locks out.
- **`shade_of()` returns a colour int, not a hex string.** Never wrap it in C(). Colours given to C() must be 6-digit hex ("#333" crashes).
- **A moustache is two parted lobes, mapped onto the ball** with the same q() as doodle's Gaul moustache. One wide shape reads as a beard mask. Use a lighter brown than the hair.
- **A dark beard round an open mouth reads as one huge mouth** (the father's scream). Beards are warm mid-brown (`dadbeard`), never near-black, and the mouth stays clear.
- **Back-of-head hair in a 3/4 is a narrow band at the far edge.** A horseshoe ring cut only at the middle hangs under the chin like a beard on the wrong side (bald_ring, first try).
- **Probe the hands before keeping a pose.** Print the ball-hand position relative to the head (scratch probe.py), then tune. Clap, hand_mouth and chin each took 2-3 rounds.
- **A held shoe is held by the heel.** The hand sits in the heel counter and the shoe runs out along the arm's angle. The first version put the toe in the hand, upside down.
- **Places are built in 3D cm and projected** (butterfly_b Cam / Scene: back-face-culled boxes, floor drawn first, decals per group). One layout gives every camera (wide, worm's-eye 3 cm, top-down, high, over-the-shoulder). A 3 cm camera shows a blank near tile; that is correct, so give it texture (crumbs, scuffs, a reflection).
- **Extras on the head go through a draw_head wrapper** (`_head_bc`): spectacles (round / red / pink), hair bows, a pencil in the bun. Draw them after the original from `marks`. Never edit doodle.py.
- **Eyespots are placed from the wing's own bounds**, so the top, front, fly and 3/4 views all keep the pattern. Fixed coordinates only fit the top view, which is why the first front view read as noise.
- **The dead butterfly is dulled, with its eyes shut.** The dead cockroach is flat with X eyes. Neither shows fluid.
- **Pitch works for faces from below and above.** pitch -25 slides the features up the ball (from below), +25 slides them down (from above). The hair does not foreshorten with pitch. For a true worm's-eye, also place the figure low and big with the head high in frame.
- **Horizon = cy - f*tan(pitch)** for a butterfly_b Cam. Tilting the camera up moves the horizon DOWN the frame by f*tan(pitch). Set cy from where the horizon must sit, never by guesswork (shots 1, 3, 17: the butterfly first floated above the floor because it was placed above the horizon).
- **A desk-height camera clips the near desk at the near plane** and shows the floor through it. Draw the desk top and the page by hand in screen space from cam.pt() points on their far edges, extended to the bottom edge (shot 1).
- **A camera pull-out below scale 1 shows the plate's edges.** For a crane that pulls back to scale k, draw the plates with f*k and cx, cy pulled toward the scale centre, and show them at 1/k about that centre (shot 9, K9 = .72): same picture, but it covers the whole pull.
- **A big soft foreground shoulder must stay in the corner.** The full back-view figure at head 640 covered the left 60 % of the frame and hid the cockroach in shot 7. Put the head centre off the left edge (x -90) and fade the body out under the shoulder.
- **In the pure side view a raised near arm hides the face** (the boy lifting the shoe, shot 12). Use the 3/4 view facing the same way, with the shoe arm on the far side of the face.
- **Never put a second figure's feet on another figure's chair leg.** In a worm's-eye group, give each standing figure its own floor contact shadow. Spread the chair legs away from the people in front (shot 11, where the sister seemed to stand on a pole).
- **Beats drawing ids are mapped, not renamed.** Each shot's draw function maps the Choreographer's ids (beats_full.md section 4) to its kept layer names with bd(st, actor, {id: layer}, default). With no beats file the shot still times itself.
- **Source-tag plates are sized to their text**: measure it with SL._font(h*.54) and pass w = text width + 120. At a fixed w=700, "OFTEN CREDITED TO NIETZSCHE" was cut at the left.
- **The cinematic look comes from one falloff per plate** (shots_full_a.falloff): one warm key pool, edges down to 30-40 %, cooler and more muted in the falloff, plus a vignette of 160-170. Flat bright kitchens were the Coordinator's note on the first samples.
- **Never draw a translucent full-frame rect or a blurred path per frame on the render surface.** Measured on the butterfly renderer: a translucent full-frame drawRect costs about 280 ms, a blurred contact-shadow oval 30-140 ms, and an opaque rect 2 ms. Use kept sprite images stretched with drawImageRect: shots_full_a.tint() and soft_oval() take 1-4 ms. This was the whole cost of the slow shots (3, 5, 13, 19, 20).
- **A scolding face needs wide eyes, angry-sad brows and an open shout mouth** (EXPR "hurt"). Half-shut "judge" eyes with talk mouths e/a read as amused (shot 23, the Coordinator's note). Map the talk shapes to scream, o and frown. Never use grin or the open smile, and never "shout": its upturned open mouth also reads as a laugh.
- **A cast shadow must clear the figure that casts it.** The horned wall shadow at x1.45 sat mostly behind the boy's own silhouette and never read (shot 6). Scale it so its head sits well above his, and light the wall brightest where the shadow falls.
- **Clapping hands need a shape and a motion.** Plain ball pairs read as white balls. Use mitten palms with a thumb and a white cuff, motion arcs while they are apart, and impact ticks when they meet (hand_pair, shots 14 and 20).
- **A flying butterfly never takes the wings-flat drawing near the ground**: near the tile it reads as lying dead. Keep the wings open .45 or more and give it a soft floor shadow that darkens as it comes down (shot 17).

## Butterfly & Cockroach batch B (Artist B, 2026-12-06; shots 27-54, kit/butterfly_c.py)
- **Top-down in the kitchen: the camera must stay under the 262 cm ceiling.** At 300 cm the plate shows only the ceiling; use 255 cm and a wide lens.
- **A cast shadow only reads on a lit wall.** The horned shadow in 28 was invisible on a dark wall. Light the wall broadly first (red, fading up to blue-black), then throw a slightly smaller silhouette.
- **doodle.on_head takes DEGREES**, with R = 100 head units. Eyes are at on_head(+-30, 6). A blindfold band is latitudes about -12..22, sagged by cos(angle + yaw).
- **Find heads with butterfly_c.HEAD_LOG** (a draw_head wrapper that logs screen x, y, radius, yaw, pitch). It is cleared by the caller before each fig().
- **In this kit, yaw +35 turns the face to screen right.** The near eye is on_head(-30): pass side=-1 for the peeking eye on a right-facing 3/4. The first peek put the eye on the far limb.
- **Overlays drawn over a finished figure cover its hands** (the blindfold hid the pinching hand). Draw the hand in the overlay itself, after the cloth.
- **The blindfold knot goes on the back of the head**: x = -copysign(88, yaw), never at a fixed side.
- **Shadows drawn inside insect_layer turn into rings.** The finish pass inks their edges. Draw contact shadows in a separate plain layer().
- **Front-view 34front / ecu cockroaches with spread legs read as spiders.** In the dark use the elongated top view at an angle; for the horror ECU add a big smile line and cheeks so the face reads.
- **Flat green or pink washes make figures look like plastic.** Tint .25-.45 and add the colour as light (add_light) on one side; keep the ink dark.
- **A stance with lean (stride) shifts a front-view head sideways by 160 px.** Use stance stand for a front-on walk and swing only the arms (poses walk_a / walk_b).
- **The beat camera at scale 1.3 about (540, 600) shows 830 x 1477 px**, which is taller than any face. "Rims outside the frame" is impossible; in 47 the glasses fade in over the first 10 frames of the pull-out.
- **place() and layer() default to H.** A plate made taller for pan_y (37: H + 140) must pass h, or its bottom rows show black.
- **The memory limit is shared with other agents.** Build each shot's kept drawings in its own process (one python per shot); one process building many shots ran out of memory.
- **Live translucent full-frame fills and blurred ovals cost about 280 ms each on this surface** (Artist A). Keep them as kept images; per frame, only place images.

## Cover lessons (butterfly/cockroach cover, Dec 2026)
- On a cover the face must show both eyes: use view="front" (view "34" with face=-1 shows only one eye). Make the head big enough to read at 270x480.
- A rim light in a cold accent colour (#9affb0) looks like a cut-out fringe around the figure. Use a thin warm rim from the key side (rc "#ffcf90").
- A raised prop (the sneaker) must never cover the second subject's body. Before you settle the angle, check where the prop's tip ends up against the subject's centre, and keep the tip inside the frame. For sneaker_hold("side", a), a=-110/-95 covers whatever is above-left; -60 (s .74) clears it.
- A menacing background creature: scale it up and put it behind the head, offset to the side. Give it a green under-light ramp and white glints in the eyes. Fade the legs with a radial mask so they read as shapes, not spider lines.

## Critic v1 fix round (butterfly/cockroach shots 1-25, Dec 2026)
- An angle is a drawing, not a label. A front rig at eye level is an eye-level shot whatever the brief says. For a LOW or worm's-eye shot:
  - put the horizon or floor line below the waist (horizon = cy - f*tan(pitch); push cy down and pitch up);
  - set the face pitch to -25 so the chin underside shows;
  - loom the figure layer: `loom(b, top_k<1, bot_k>1, drop)` (homography) makes the feet or hips big and the head small;
  - draw the near hands or limbs bigger than the head (`big_hand`), and show an underside: chair seat, ceiling, lamp.
- PROFILE: view="side", one eye. Three things go wrong in profile:
  - open mouths stick out like a beak: keep the mouth flat and use a small nod for talk;
  - a raised near arm hides the face: lay the standing head (above the chin line) over the raised-arm drawing;
  - the pose must not turn the body or head: use "shoe_up_level", or the two heads will not match.
- Caption band y 1290-1440: no face, hand or named subject in it on the mid or last frame. Check every shot with the band lines drawn on.
  - On a floor-level camera, keep insects either near the horizon or near the bottom edge.
  - With a floor-level group, put the legs in the band.
- Deaths must read at phone size. The kit's flat cockroach (speed ticks, splayed legs) read as alive; use B.cockroach_dead instead (belly up, legs hooked in, a pale head so the X eyes show). A dead butterfly: dull the colour by about 50 %, fold one wing, tilt it.
- Grounded: a figure "on" a chair has its soles on the seat top: compute the drop from bbox y1 to the seat. Every animal needs a floor under its paws and a contact shadow.
- A black after an impact lasts 30 frames or fewer; then dim light on the still result. Read the Choreographer's `dark` light channel and the drawing names (tips_wing / tips_wing_dead).

### Critic round 1 fixes (Artist B, 2026-12-06)
- A named LOW or HIGH angle needs the angle drawn into the figure, not only into the room. Use fig pitch -30 (low) or +34 (high), then keystone the finished layer with ks(): low = top narrowed by k .13-.16; high = low=False with the bottom narrowed. Map hand and head points through warp_pts(Mx, ...).
- The printed hands from fig() can sit 100-180 px away from the drawn ball (arms_cross, card_up). Check the band on the rendered frame with red lines at 1290/1440, never on the printed numbers alone. When the hands won't clear the band, change the pose (hands_low) or move the figure, not the caption.
- A tracking walker is drawn inside the camera. The beats dx and the pan cancel, so the figure stays put and the floor scrolls one stride per `travel` unit, using kept floor phase layers (10 phases). The contact shadow goes at the measured lowest alpha row of the contact drawing, never at a guessed y.
- An ECU pull-out uses one drawing at ss 2.3 with the eyes moved onto the zoom centre (from HEAD_LOG plus on_head(+-30, 6)). No fade between two drawings. To clear the hands from the last frame, make the figure bigger (s 4.2) so the hands fall fully below the edge.
- From a floor camera behind a big foreground subject, the far figure's feet must land just above 1290 and the near subject below 1440. Let only thin parts (antennae) cross the band.
- After an impact and its black, never bring back the same pre-impact picture: it reads as a replay or a miss. Show the result. In shot 19 the sole lifts AWAY (smaller, up and out of frame by the cut) over the flat, dull wing tips, in dim light.
- (fix-check v2) pitch only slides the face features, and a keystone of k .16 still reads as eye level. To get a real HIGH or LOW, remap the whole figure with persp() in shots_full_b.py: it maps the alpha box onto a trapezoid with projective row spacing. HIGH used top 1.12-1.18 x, bottom .4-.45 x, with the figure squeezed small at the bottom of a steep floor plate (camera pitch -58). LOW used top .5 x, bottom 1.3 x, stretched to about 3400 px so the head is small and high and the hands big below the band, against a background camera tilted up 40° so the ceiling lights show. Also tilt the place's camera to match, never only the figure.
- The kit's cockroach 34back still draws the cartoon eyes from the top view, so the back view showed a face. roach_back() in shots_full_b.py leaves the eyes off.
- Kills shown as kills (user note, Dec 2026). When the narrator says "kill", the shoe lands on the stressed syllable and the body holds to the cut.
  - The fall is a 12-frame accelerating curve; the contact is the one hard frame; the shoe lifts away.
  - Cartoon gore is allowed when the moment needs it. Kit drawings:
    - `goo()`: a creamy-yellow splat with droplets;
    - `cockroach_dead(burst=True, twitch=)`: burst in its puddle; twitch twice, then still;
    - `butterfly_crushed()`: torn flat wings in a scale-dust smear and a small dark splat.
  - Drain the colour of dead things (`_drain`). On a floor-level camera, squash the top-view body onto the floor (`_flat_on_floor`).
  - Use the same splat for the same kind of death throughout the video.

### User correction: redraw the character for every camera (2026-12-07)
User's words: we drew "a simple character design, then [added] the same character in every scene, only moving his arm", and "when the camera goes from above to down you just tilt it and, because it is 2D, it looks like a cutout photo".
- **This replaces the earlier low/high rules above.** The rules to use pitch plus `ks()`, `persp()` or `loom()` keystones (Critic round 1, fix-check v2) are withdrawn. Never warp a finished figure layer to fake a camera. Those warps made the butterfly boy's low angle and the "I knew it" boss's egg head.
- **The new method** is `agents/artist/kit/angles.py`, with the rules in `research/per_angle_drawing_study.md`.
  - Build each shot as a small scene:
    - `Cam` placed where the camera really is;
    - a sphere head (the outline is always a circle; features, hair and hat move on it);
    - a lathe body (bands arch from below and sag from above by themselves);
    - tube limbs on IK, with ball hands;
    - a brim-ring hat;
    - a 3D place.
  - Then draw it all with flat line and one shadow shape per form.
  - Worked example: `video/army/work/angle_shots.py`, eight shots.
- **Lessons from the build:**
  - Lathe normals must use the profile slope, and the head's latitude and longitude come from the true direction `P - Ce`. Faceted normals gave staircase hair edges.
  - Never union many small strips with skia `Op`: it hangs. Build each region as one outline polygon per chain of ring runs (`Lathe.region`).
  - Hat order: if the camera is above the brim plane, draw head, then brim, then crown. If it is below, draw crown and back brim, then head, then front brim. Clip the head with the cap above the brim plane (`hat_cap`), not with the inner ring, or the face disappears from below.
  - Back of the head: the hair must run from under the brim down to the nape (latitude about -52 at the back). If it stops higher, the bald white back and a small hair island read as an eye patch.
  - In aiming poses, place the trigger hand behind the cheek and the fore-end hand forward. Check that no ball hand covers the face, and move the hand rather than the camera.
  - Low shots: frame the figure big and stand him on something high against the sky (the parapet), with the camera just above his footing. A camera deep in the trench gave a steep shot of the wall with a tiny man.
  - Turn the head about 20° toward the lens in a low 3/4, and tip it down so the eyes read under the brim.
- **Check every angle against the matching reference crop side by side** (`video/army/work/angle_test.jpg`). If the bands do not curve, the near and far parts are not different sizes, or no underside or top shows, the angle is not drawn yet.
- **Coordinator pass, same day:**
  - **Coloured light:** set `angles.LIGHTING = dict(key=(r,g,b), fill=(r,g,b), keep={...})` while drawing. Every flat colour is then made under that light: the lit side takes the key, and shadows and SKIN_SH take the fill. Never put a colour filter over the finished picture.
    - Night trench values: key (1.04, .92, .76) for warm firelight, fill (.60, .62, .84) for cold blue.
    - Draw the place with a darker, bluer pair, so the figure stands off the ground.
    - A fill below about .5 turns the head shadows a loud saturated blue.
  - **Hands:** sleeves are rolled to mid-forearm. Draw the bare white forearm from the roll to the wrist before the ball, so a hand in front of the chest never floats. Show a grip with two knuckle creases on the ball. A thumb ball read as an extra ball, so it was rejected (we keep fingerless hands).
  - **Slouch hat:** felt crown with a crease, taller and tapered (a flat-topped straight crown reads as a boater), pleated puggaree, and the left brim pinned up (`hat_pin`). A drooping front and back brim read as a pith helmet.
  - **Reachable targets:** an IK target the arm cannot reach makes the hand stop short and the held object float. Set hand targets from the real shoulders (`Figure(pose).sh`), then put the held object at the solved hand (`.arms[side]["Hc"]`).
  - **Wind-up:** shoot it from the throwing-arm side, or the cocked arm hides behind the head. Draw that arm in front with `bias`.
- **Third pass (coordinator):**
  - **Skin is never tinted by a coloured light.** Under `LIGHTING`, white stays cream (`skin`, #fff6e6) and SKIN_SH becomes a warm grey-tan (`skin_sh`, #d2bea6). The cold fill applies to clothes and the set only; a blue fill on faces gave purple skin.
  - **Hand size:** the projected ball radius is capped at 0.44 of the head's projected radius, and the ball sits on the wrist in screen space. Near-lens perspective made the hands bigger than the heads.
  - **Night brightness:** a brighter flare wash, a fire on the parapet (`fire()` in angle_shots.py), a lighter set tint (.72, .72, .90) and a weaker vignette. Keep night mid tones readable, not crushed.
  - **Crown seen from above:** light the shot from above (key mostly +y) so the crown top takes the light, and add the warm lip along the crease.

## Lessons from the army samples (Job A/B, 2026-12-07)
- Kit side convention: the figure's "R" (+x) shows on screen RIGHT when it faces the camera. Decide which hand holds what from the camera, not from the brief wording. Check before rendering (frame 9 shield/spear came out swapped).
- A far-side arm is put in the back list. Adding it to `over` brings it forward but can cross the face. For a throw, cock the arm straight back behind the head and move the camera toward the thrower's back. Do not force it over the face (frame 45).
- Helmets and hoods go in SHELLS as a bigger ball over a hairless head. From below, raise the helmet's lower edge and turn the head toward the camera, or the rim shows as an open ring that hides the face.
- Props go in the pose "props" list with far/bias so they sort in depth. Use "behind_head" for things that must sit behind the head.
- plane_text must auto-fit the plane width, or long names clip. Keep names clear of figures.
- For the Gurkha, always use A.standing (it carries the slouch hat), never samples.standing.
- A top-down prone figure reads as a standing one unless the head is pitched about -84, the face features are hidden, and the hands reach past the head.
- Horses are lathe barrels, so give them a heavy neck and head and a dark bay coat, or they read as llamas. Keep the riders' scale consistent with the infantry.
- Background bodies (a fallen enemy) need a ground point solved through the camera before you place them, or they land off-frame.

## Correction: weakest samples redone (2026-12-07, second pass)
- When the 3D rig cannot make a body read from a camera (a rearing horse, a body lying flat seen from above, a prone profile), draw that body BY HAND for that one camera in screen space, with the house finish (ink under, flat fill, one shadow shape, warm rim). Keep the kit's sphere head for the face. This is still "redrawn for the camera"; it is not a warp. Files: video/army/work/samples2.py (horse2d, f25, f29).
- Horse: draw the back parts, then the rider, then the neck, mane, head and near foreleg in front of him. Redraw the rider's head last so the mane never covers his face. The rider stays at about 1.1x scale so he reads as big on top.
- Prone from above shows the hood top, the shoulders, the back with its belt, the backs of the legs splayed and the boot soles turned up. Put the rifle under the head (cheek on the stock) with the barrel running out ahead. A lone black line reads as a rope, so always show the stock, bolt and front sight.
- White-on-white: separate a white figure from snow with a dark treeline behind it, a grey-blue (#8d9cb6) shadow on the camo, a cream face and cold-red cheeks.
- Puffed cheeks are ONE merged shape (a union of ovals) over the lower face. Two separate ovals with blush read as a pig snout.
- Janissary börk: its hanging sleeve is clipped out behind the head and torso when it falls on the far side.
- A dropped weapon must lie on the ground away from any hand, or it reads as held.

## Correction: user notes on samples_sheet (2026-12-07, third pass)
- QUALITY BAR = shot 8 (heroic low 3/4, one hand up, brim shading the eyes, expression clear). The user said "awesome", so never re-render it (samples.py a8). Measure every frame against it.
- DETAILED EYES in close and medium shots (user rule). Open and wide eyes get a coloured iris, a darker ring, a black pupil, a white highlight and an upper lid line, all painted on the ball (angles.Head.detailed_eye).
  - Set the iris per kit: brown by default, Simo blue #3f86c9.
  - It switches on when the head radius is at least 70 px (Head.iris_min).
  - The lid shows the mood: angry tilts the inner end down, sad tilts it the other way, flat and up give an arc lid.
  - When a hat brim hides the brows, the lid carries the expression.
- Shot 1: the user called the chest-up barrel torso "worse". Worm's-eye means the lens at the boots in the deep trench, the walls converging to the sky, the body turned 3/4 and one hand up. Never a close chest-up from below that makes the torso a barrel.
- "Dynamic" means:
  - a tilted camera (roll) on trouble beats;
  - the body on a diagonal;
  - big near shapes at the lens (sandbag chunks, blurred snow, a foreshortened barrel);
  - motion (debris with streaks, sand spray, smoke, speed lines).
- Never shoot a prone figure straight down. From any high camera a body lying UP the frame reads as standing. Lay it ACROSS the frame (rotate the drawing about 30-40 degrees), show the scrape and the shadow hugging it, toes dug in, the rifle running out of frame.
- Hoods: a soft rounded opening with a cloth ruff (samples3.soft_hood), never a hard square cut. When the face is on the far side, draw the face crescent by hand. The kit shell's opening fails when it sits on the limb.
- Combined head rolls: body roll plus camera roll can turn the face sideways. Check where the eyes and mouth fall and counter-roll the head until the face reads upright.
- Helmets with face openings (Corinthian) need an eye band wide enough (|lon| < 46) for detailed eyes. Keep a long weapon on a strong diagonal clear of the face, and the shield as the counter-diagonal.
- Find the reference frame first and name it on the sheet beside the new frame (samples_sheet.py pairs).

## Correction: frame 25 (Simo prone) failed again, fourth try (2026-12-07)
- **The mistake:** a full-length prone figure from far above. It came out as a small white puppet over empty snow, with tube limbs, ball joints, a stick rifle, no contact and no shadow, and the top half of the frame empty.
- **The fix:** go CLOSE (shot 8 size) from high behind the shoulder. Head, hood and back fill the frame and the legs run out of the bottom.
- **Body:** draw it as ONE continuous smock shape. Add soft blurred folds (never ink seam lines), a belt with pouches and a puukko for colour, and snow dusting.
- **Arms:** cloth sleeves made from the tube plus bulging bunches, with a cuff. Draw the upper arm and the forearm as separate shapes, so the bend reads without a ball joint.
- **Grounding:** snow `berm()` ridges have no closed outline. Use only a tapered ink lip on the crest, shade that melts into the ground, and a blurred cast shadow on the side away from the sun. Closed-outline "mounds" read as white pillows.
- **Rifle:** draw it in two parts. The far part (handguard, barrel, bands, hooded front sight, sling) goes behind the face. The near part (butt, wrist, receiver, straight bolt toward the lens) goes IN FRONT of the jaw. That makes the cheek weld read.
- **Ground letters:** use `glyph_on_ground` (samples4.py) to fit a letter to a world rectangle by homography. On a high camera, keep a far line of trees on the horizon only; birches standing in the middle distance look like fence posts.

## Correction: shots 1 and 9 rejected, "the character is not looking 3D" (2026-12-07)
- **Cause:** the torso was one flat pear or barrel with flat colour and a single offset shadow. Shot 1 also kept the composition of the first test.
- **How the reference builds volume** (vEt2gMQmBJo_1/_54, BteeqtodOng_25):
  - separate round masses that overlap: the shoulder balls sit over the chest, the near arm over the body;
  - bands, plates and straps drawn as ellipse arcs that WRAP the form;
  - a soft form gradient, a hard core shadow, a cool bounce inside the shadow edge and a thin warm rim;
  - cast shadows from one form onto the next.
- **New tools in samples5.py:**
  - `vol()`: gradient, core shadow, bounce, specular and rim in one call.
  - `cast()`: a cast shadow clipped to the receiving form.
  - `wrap_line()` / `ell_arc()`: wrapping bands and grooves.
  - Mills bomb with wrapping grooves; a 3D slouch hat on the head frame; a muscled bronze cuirass; a shield bowl with rim thickness and a sweep sheen.
- **Rule:** close and medium hero shots get hand-drawn bodies built with `vol()`, not the rig's lathe torso. Keep the kit's sphere heads for the faces.
- **Rule:** a rejected shot gets a new IDEA, not a re-lit copy of the same composition.
- **Rim:** cap the rim band at about 14 px and soften it. A wide rim on every edge reads as an orange outline.
- **Sheet:** the names in sheets.ref may not show the frame you expect. Look at each reference tile before writing its caption.
- `samples5.py` now writes angles/shot_1.png and samples/frame_09.png. Do not re-run b1/f9 in samples3.py over them.

## Army video, Artist B, shots 28-54: lessons (2026-12-07)
- **Volume standard for rig bodies:** `VFigure` (video/army/build/army_kit_b.py) is angles.Figure with every form painted by `vol()`. It adds:
  - the lathe's real terminator as the hard core shadow;
  - cool bounce, wrap folds, a blurred rim;
  - shoulder masses as ovals along the upper arm, with a cast shadow onto the torso;
  - the arm's cast shadow on the chest;
  - roll cuffs, the collar V with the neck, pockets, and belt pouches (kit flags `collar`, `belt_pouches`).
- To paint a sample function's bodies this way without editing it, wrap the call in `with K.volume():`. That swaps A.Figure for VFigure while the sample runs.
- **doodle.oval() takes its rotation in DEGREES.** Passing radians left the shoulder ovals almost unturned, so they read as extra heads. Also clip the shoulder masses out of the head disk.
- **Brim shadow:** the base `hat_shadow()` shades the whole cap of the head ball, so any back or over-the-shoulder view came out as a BLACK DISK where the head should be. Limit it to the face hemisphere (`|lon| < 75`). This is already done in VFigure.
- **Bishnu's sample topi** paints its side hair as a black band, which covers the face in profile. Use `topi_b` (hair only at the back).
- **Interiors seen from high:** the coach ceiling hides everything, and the lamp glows blow up when the camera sits above the ceiling. For a top-down or high three-quarter, draw a CUTAWAY: floor and berth blocks, walls cut at berth height, no ceiling (`aisle_place`).
- **Depth is easy to get wrong.** Before trusting a set-up, check:
  - The camera distance to the nearest head. Under about 3 units at f around 1000, the head fills the frame (shots 37, 40 and 48 each needed the camera pulled back).
  - Which way yaw 0 faces. It faces +z, toward a camera placed at +z. Robbers drawn "toward us" with yaw 180 came out as backs.
- **Staggered lines of figures** (the five): place each one so its screen angle from the look axis steps by about 4-8 degrees. Figures placed along the view line stack behind the nearest one.
- **Keep animated parts off the cached picture.** Breath clouds, grenades in flight, muzzle flashes and shadow rows are drawn by the shot function at positions computed from the same camera (`ots_geom`, `back_geom`). They are never baked into the drawing.
- **Drawing cache:** key each drawing by the source of its function plus the drawing functions it calls. Kit (helper) edits do NOT invalidate it, so clear build/cache_b after any kit change.

## Army video, Artist A, shots 2-27: lessons (2026-12-07)
- Volume standard on every body: `army_kit_a.volfig` paints each form with samples5's `vol` (gradient, hard core, cool bounce, warm rim) and casts arm/shoulder shadows on the torso. Kept sample frames (f14, f20, f25) are re-rendered inside `volume_figures(rim)`, which swaps `angles.Figure.draw` only for that block so the other artist's shots are untouched.
- Facing in angles.py, measured: yaw 0 faces +z, yaw 90 faces +x, yaw 180 faces -z. With the camera at -z looking +z, world +x is screen LEFT and yaw 180 looks into the lens. Probe `F[2] @ cam.tocam(head)` (positive = facing the camera) before rendering. Don't guess.
- Pure profile (yaw exactly 90 against a front camera) loses the eye and mouth off the silhouette edge. Turn 25-30 degrees toward the lens (yaw ~118) for a readable "profile".
- A wide hat, turban or crown drawn as a lathe after the head paints over the face from a low camera. Draw the wide part BEFORE the head (`pose["behind_head"]`, see `turban_wrap`). Only the band, the plume and the jewel go after it. Keep crown bases above the brow (base ~.8 of the head radius, set back a little).
- Hood shells bigger than about 1.07 of the head cover the face in profile. Keep the face opening wide (|lon| < 84).
- A diagonal line of figures in depth (five heroes on a ridge, a shield wall) does not come out of one world camera: the far men collapse onto the vanishing point. Draw each man for his own low or eye-height camera (`Cam(..., cx=X, cy=Y)` with focal = size) and place them on a planned screen curve, then draw the ground line through their feet. Each body is still redrawn for its camera.
- Back-lit silhouettes: paint the figures normally on a clear layer, then `army_kit_a.silhouette` (13% of the painting kept, a hot rim from the alpha edge). They stay 3D and still read as shapes.
- `snap()` from skia's toarray gives straight alpha, but `to_img` reads premultiplied, so semi-transparent sprites (tints, smoke) glowed and washed out the frame. snap now premultiplies.
- Big white beards over the chest: a tube prop starting at the chin (about .95 below the head centre, .5 forward), not at the mouth, or it covers the face.

## Correction: army B stills, black head discs and pear bodies (coordinator review, 2026-12-07)
- **The mistake:** in 33, 34, 37, 42, 45, 46, 48 and 50 the head read as a black half-disc with a cream crescent.
  - **Cause 1:** the kit's hair runs from the temples to the nape (lat -52). From behind or in a lost profile it covers HALF the ball.
  - **Cause 2:** the camera was put behind the hero on his own hero beats.
- **Fix (hair):** under a hat the head has NO hair (`LACH hair=None`); it reads as the white round head. Bishnu's `topi_b` keeps only a short nape band (|lon| > 125, lat -12 to 22).
- **Fix (staging):** on a hero beat the face turns three-quarter toward the lens, even when the brief says "from behind". Shots 42, 48 and 50 were re-staged as low three-quarter front at the parapet.
- **The mistake:** the rig torso was a pear: belly widest at h .55, chest narrower.
- **Fix:** `HERO_PROF` in VFigure makes the chest widest (h 1.75-2.7) and the waist narrower. `_chest_plane()` paints the forward-facing chest a step lighter, with a crisp lower edge and a belly wrap line (a plane change, not a sack).
- **Rule:** a sample that was approved stays the drawing. Port it (`with K.volume(): S.f45()`) and draw the neighbouring poses from ITS pose, head and camera. Never rewrite it from memory (my 45 rewrite lost the face).
- **Rule:** top-down crowd shots get the camera HIGH and far (y 13, f 1150) with the hero off-centre. A camera 5 units above a standing man makes his hat a pie that hides everyone else.
- (coordinator review, same day) Black head discs: in back and three-quarter-back views, dark hair caps, hat shadows, hoods or cap shells that cover half the ball read as a burnt blank face. The head must stay the white round head. Show the ear (`paint_head` draws it on the visible side), the cheek edge or the face. Keep hair to a small nape. Hero beats turn the face three-quarter toward the camera, even when the body is seen from behind.
- Barrel bodies: the lathe body reads as one sack in close and medium shots. Close and medium figures now use the painted build from samples5, `army_kit_a.body`: far arm, torso planes with folds, straps and belt clipped to the torso and wrapping round, separate shoulder masses with cast shadows, the head from `kit_head` on its own camera with its hat, then the near arm over the torso. Use the 3D `volfig` only for small or far figures.
- Horses and guns in close shots are painted forms too (`paint_horse`, `wheel`, the tapered bronze barrel with wrapping rings and a highlight). The tube horse from `samples.Horse` reads as sticks up close.
- Grade once: `kept()` now switches off the kit grade inside the sample finishers. Baked kit grade plus build/grade.py dropped the 5th-percentile luminance from 24 to 7 (crushed blacks).

### Army video, Artist A, round 3 (2026-12-07): "more cinematic, according to the references" on shots 2, 8, 10, 13, 18, 20, 21, 26
- A rejected shot gets a NEW idea, found by pulling 1-3 reference frames of the same kind of moment first (pair sheet
  work/redo_refs.jpg). Tweaking the old composition is not a redo.
- kit_head gaze moves the whole EYE on the ball, not the pupil: gaze (-26, 0) pushed one eye round the side and the face read
  one-eyed. Keep gaze within about +-8; turn the head with Ry instead, and keep Ry small (under about 20) when both eyes must read.
- A cap that sits on the brow (budenovka_a, brim latitude 8) hides the eyes on a front view: use budenovka_hi (brim 30) for
  faces toward the camera.
- A white beard on a white face disappears and any beard built from surface points on BOTH sides of a turned head
  self-intersects. Paint it from visible points only (facing > .12), sort by x, give it ink, a grey core and strands
  (skan_beard, persian_beard).
- A face turned to the camera under a backlit sky goes grey unless the head light has a +z part: give the scene a warm
  near source (the wall torch in 18) and key3 like (.75, .3, .6).
- A line of pieces that runs ALONG the camera axis reads as a caterpillar, and dominoes falling along it look like they are
  still standing. Run the near part ACROSS the view (resample a control polyline by arc length) so the fall shows sideways.
- Big near figures at the frame edge: check that raised arms and blades go up or inward, not out of frame; the outer arm
  raised straight up keeps the hand inside the safe box.
- The beat camera can pan (pan_x) past the picture's edge (shot 10: -48 px) and leave a black strip: bleed() stretches the
  edge columns under the camera. Tell the Choreographer when a pan is that large.
- Near shapes at the lens: draw them inside `with lens(c, r)` (a blurred layer): a snowy bough, clods, dust, a lion armrest.
  Keep the blur at 6-14 px; at 16+ a gold armrest became an unreadable blob.
- Rounded smooth() shapes for masonry read as barrels; use poly() for merlons and walls.

## Look study: depth, light and bespoke characters (shots 18 and 13, 2026-12-07)
Study: research/historically_depth_light_study.md. Kit: kit/depthlight.py. Worked examples: video/army/work/lookdev/shot18.py and shot13.py. Sheets: lookdev/diagnosis.jpg and lookdev/compare.jpg. measure.py re-measures any frame against the references: `python measure.py new.png "[far box]" "[hero box]"`.

**Measured targets.** Hit these before showing a frame:
- Hero ink 11-16 px, near-neutral dark. Far ink 3-8 px, tinted toward its plane.
- Cloth chroma about 11-19; the distance muted.
- Soft-gradient share on the hero at least .4. Faces median L 70-92, never paper white.
- The brightest area behind the hero, with glow. Corners about as bright as the centre (vignette ≤ .18).
- Far contrast about half the hero's.

**Rule change.** "Soft blurred shading" was listed above as a mistake. That still holds for a blurry smear. But the reference form is a crisp core shadow PLUS a broad soft gradient (`depthlight.form`). Flat cel alone measured as half the reference's soft share and read as "no smoothness".

**Depth.** Depth is haze, value, overlap and rim light, NOT big blur. Measured far blur is only 1-3 px. Only the sky and the lens plane go really soft.

**Back light is the aura.**
- Put the sun behind or beside the hero.
- Use warm rims inside the ink (`rim_px` 8-12) and `silhouette_rim` so the light eats the outline.
- Add `rays()` from the sun through the gaps, and bloom.
- Keep the face in half light.

**Bespoke characters.** Each figure is drawn for its one shot by hand with `form()` / `stroke()`: cape folds radiating from the collar, beard locks, wrapping bands, the goat crest, the kidaris battlements. The face plan comes first: where it sits on the ball for THIS camera.

**Mistakes made in this round:**
- **A back-view head with one eye at the edge read as a cyclops.** Then a centred face read as front-on and lost the over-the-shoulder idea. What worked: face 3/4 on the right half of the ball, both eyes (the far one squeezed), and the near shoulder drawn IN FRONT of the beard.
- **A steel pauldron with a plain env gradient read as a grey thumb.** It needs a gilt edge band, a rivet and lames.
- **A Persian beard built from a grid of shaded balls read as chain mail, and "C" strokes read as letters.** Use wavy lock grooves plus a scalloped bottom edge with ringlet ends.
- **A guard's beard offset sideways read as a beak.** Beards hang UNDER the face centre.
- **A lens-plane lion head (frontal or profile, blurred) read as a cookie, then a duck or dog.** It was dropped. A blurred near object must be a simple shape that still reads when blurred: a rail, a lap or a merlon edge.
- **Crown battlements with a narrow top step read as crosses.** Use three-step ziggurats.
- **A long robe to the frame bottom read as a bean or dress on a seated king.** Add the sash and the lap and knee at the lens.
- **Valley haze .55 plus strong rays washed the camp out.** Use haze ≤ .4 at the horizon, falling to .05 near.
- **Pipeline:** wrap every multi-step scripted edit in one try. A failed `str.index` in the first edit silently skipped all the later edits.

## Army round 4, Artist G4: shots 42-54 in the approved look (2026-12-07)
Files: video/army/build/shots_r4_g4.py (shots), build/army_g4_draw.py (helpers on top of the frozen kit/depthlight.py), cache build/cache_g4, sheet video/army/work/r4_g4.jpg.
- **Cache key must follow the helpers.** A drawing id like `def lach_back_low(): return _lach42(False)` has the same source after `_lach42` changes, so the cache served the old picture. `army_g4_draw.kept` now hashes the drawing function plus every same-module function it calls, recursively, plus the lib and depthlight sources.
- **Ears read as eyes.** A closed white oval ear with an ink ring next to a back or profile face reads as a second big eye (the shot 42 glance, the shot 45 profile). Draw the ear as shaded skin with no closed outline: an open C rim stroke plus an inner fold.
- **Knuckle creases on a ball hand facing the lens read as two eyes (a face).** Leave them off, or put them on the side edge.
- **Hat crown from a low camera:** the convex hull of the crown rings includes the far half of the base ring, which projects onto the face. Cut the crown below the visible hat line (the near half of the base ring) inside the head disk.
- **Dutch-tilted shots (camera rot) zoom by the cover scale (about 1.27 at 14 degrees) and push the corners out.** Check the key point through `SL.rk(rot, x, y)` before painting. In 47 the shattered hand landed at x -110. Fix: pull the whole painted picture in (warpAffine scale .8, +120, +40, border replicate), and keep far hands hidden behind the body, not at the frame edge.
- **A long arm drawn as one bare-skin tube reads as a white sausage** (49 first pass). Keep the skin forearm short, from the rolled cuff to the ball; let the khaki sleeve carry the length.
- **Ball-hand arms in front of the face:** in a release pose the near arm must pass below the chin line or above the hat, never across the face (45 first pass).
- **Fonts:** "Arial Black" is not installed here, so skia falls back to Segoe UI. Use "Stencil" for crate lettering and "Impact" for heavy capitals.
- **Shot 54 geometry:** a figure turned three-quarter to screen right always has his LEFT hand on the screen-right side. A brief asking for the left hand at top-left cannot be met without a cross-body raise. I kept the raised rifle at the top right.

## Rollout of the approved look, shots 1-13 (2026-12-07): corrections made on the way
- A hand at the jaw reads as a gag over the mouth (shot 3): keep hands and props off the mouth line; the rifle runs under the chin, the trigger hand in front of the face.
- A back-of-head view reads as a face when the hair is a dark disc inside a pale ring (shot 8: "black eye") or a nape line curves like a smile, or an ear sits where an eye would. Hair fills the whole head except a thin cheek sliver on the turned side; no curved line across the lower head.
- Crowds of thousands: paint them straight on a skia canvas (skplane) and hand the result to compose as one Plane: 50x faster than one Plane.flat per figure.
- Short hex colours ("#000") crash D.C: always six digits.
- A relief map from round lumps reads as boulders/olives; ridge spines with a lit and a shaded flank read better but still scratchy. Next time: one shaded land mass + a few long ridge spines + hachures, fewer and bigger.
- Falling ranks drawn as vertically squashed figures do not read at Shorts size; a fall needs a side-tilted drawing with a dust cloud, and fewer, bigger rows.
- Valley walls drawn before the army get covered by it: in compose, walls go after the crowd.
- Fix round (coordinator, same day): falling ranks read once each man is ROTATED about his feet (side-tilt, dominoes) with a soft dust puff, and the fallen ones are darkened through a colour-matrix layer (cream faces lying in a row bloomed into white stripes). Fewer, bigger rows (5, not 10).
- A Corinthian helmet pushed up must show its face-plate tipped forward over the brow with the empty eye-holes and nose guard, a dome behind, and a crest with strands on a holder; a big rounded red crest on a dome reads as a beret.
- Hoplons in a wall: thick bronze rim + dished bronze face + a highlight arc + the next shield's cast shadow; space them along the line so they don't stack into capsules.
- A charging mass: random clumps, sizes growing steeply toward the lens (s ~ t^2.2), haze added per man by distance, smoke bands between; never a regular grid.
- Relief map: one shaded land mass + a few long ridge spines with wide blurred lit/shade flanks; no rows of thin scratches.
- A plane put at camera depth .7 shows its edge on a pan: bg and its bleed must use the same depth.

## Army round 4, Artist G3: shots 28-41 in the approved look (2026-12-07)
Files: video/army/build/shots_r4_g3.py (shots and drawings), build/army_g3_lib.py (Face/head, Cam3 sets, kukri, topi, cloth, cache), cache build/cache_g3, sheet video/army/work/r4_g3.jpg.
- **Face pitch sign:** in army_g3_lib `Face`, a POSITIVE pitch tips the face DOWN (we see the top of the hat). A low hero shot needs a negative pitch (-8 to -12) or the topi brim swallows the eyes (39 first pass showed one eye).
- **Numpy floats into form() R crash dome()** (cv2 Sobel on float64). Wrap Cam3.scale / Cam3.pt results with float() before using them as radii or R.
- **One fixed counter zone (y 230-520) over a top-down aisle hides whatever lies there.** Keep the key bodies below y 560; anything under the counters is seen only before they pop.
- **Lying bodies 1.65 m long do not fit a 1 m aisle seen from above.** Shorten the chibi body (u scaled .8) and lay them diagonally; never let feet run out of the frame.
- **A beats drop (dy px) planned for a different drawing may not clear the door/threshold.** Scale the drop in the shot (kdy) so the figure really leaves the frame; keep the timing keys untouched.
- **Back of head from behind:** hair cap at clat about 26, theta about 86 leaves only a thin nape strip; a wider skin area under the hair reads as a faceless face.
- **A ceiling lamp as the hero's back light needs a hard white core (small glow k 2) plus a wide warm glow and rays,** or the grade flattens it into a beige ceiling. Put the raised blade across the lamp.

## Army round 4, Artist G4: lead review fixes, shots 43-50 (2026-12-07)
- **A back view in a story beat about stamina reads as faceless.** "Kept fighting / HOUR 4" needs the face: redrawn as a low three-quarter FRONT, waist up, cheek near the stock, heavy lids, blood down the cheek.
- **An over-the-shoulder firing view with a lost-profile head is muddled.** Use a low three-quarter front (yaw about -60) with the cheek on the comb. Put the enemy beyond the muzzle side of the frame, and let the flash light the face.
- **A close-up of a hand must show the arm attached to a shoulder in frame.** Use shoulder, epaulette and brace, the upper arm, a bend, the cuff, the forearm, then the hand. Never a straight tube from a corner. Draw the bolt knob AFTER the ball hand, at its lower edge, so the grip reads.
- **Rifles:** use `enfield()` (army_g4_draw): drooping butt and toe, pistol-grip wrist, magazine, bolt and cocking piece, wood to the blunt nose cap with its ears. Its "up" normal is chosen so the top faces up whichever way it points. The first pass drew it upside down when it pointed left.
- **Sandbags read as sacks only with a tied tuft, string, creases pulling to the tie and dog-eared corners** (`sack()`). A weave grid stronger than alpha .07 reads as graph paper.
- **No empty dark bottom third.** Fill it with lit trench floor, duckboards, puddles holding the light, sacks to the lens, cases, dropped kit, and a fire glow from below so the grade does not crush it. Check every shot, not only the ones called out (45 had the same fault).
- **A fixed source tag (about y 1540-1595 on screen) sits over whatever is there:** keep heads above it and let backs or floor take it.
- **Water bottles on a wall read as grenades in a grenade shot:** no oval props near the bomb.
- **Legs from mid-depth that stop mid-frame read as pillars.** In a macro shot use one big boot plus puttee with the trouser leg running out the top of the frame.
- **A crowd as a wave:** clusters with gaps per depth band, two runners out in front, an officer with a raised sword. Not a filled block.
- **When moving an overlay the beats fix (stamp), move it in the shot function and say so in a comment.**
- **Shell variables in backgrounded subshells:** `O=x && (...) & (...) &` leaves O empty in the later groups. Export the variable first.

## Army round 4, Artist G2: shots 14-27 in the approved look (2026-12-07)
Files: video/army/build/shots_r4_g2.py (shots), build/army_dl_g2.py (depthlight copy + layered sprite cache + faces/beards/std_light), cache build/cache_g2, sheet video/army/work/r4_g2.jpg, key stills video/army/work/r4_g2/.
- **A head-on rearing horse is unreadable.** "Lollipop" hooves on stick legs. Draw a horse in three-quarter profile (here rearing, facing screen right), with the sun behind its head.
- **A janissary börk is a tall white felt column that folds over into a flap hanging behind, on a gilt band** (`bork()`). A cone reads as a dunce cap.
- **A secret mountain path drawn as straight zig-zag segments reads as lightning.** Use one soft spline with a dotted glow.
- **Ball hands have no fingers, ever.** One drawn finger on a ball hand is a correction. Mittens are the same ball.
- **An arm drawn as a straight vertical tube is a pole.** Bend it at the elbow on a diagonal. Give it a sleeve with folds, a cuff and a rim.
- **A cannon seen from behind drawn as a symmetric vertical shape reads as a vase or urn.** Put the barrel on a diagonal with straight perspective sides (`ax23(u, v)` maps along the axis and across it). Add the round back face of the breech toward the lens in its own shade, the cascabel knob, rings bowing toward the muzzle, and dolphins. Do not draw a dark bore at the far end: from behind it is never visible.
- **The kit's `K.muzzle_flash` is a cartoon star with a disk.** In this look, draw the blast yourself: a screen-blended bloom, flame tongues along the barrel line and sparks (`flash23`).
- **A big figure in one flat coat colour reads as a pillar.** Break the mass with a dolama or vest of another value, a sash, a powder flask and the far arm hanging.
- **A long column of tiny figures needs a near anchor:** here the Sultan on his white horse at the back of the column, bigger than the rest.
- **Reusing an approved figure in another shot:** draw it into a temp Plane and `cv2.warpAffine` it (mirror plus scale) into the hero plane (`warp_into`). Shot 24 reuses shot 18's back view over the other shoulder, so the hero stays the same man.
- **A number "pressed in the snow":** take the glyph path from the caption font (`font.getPath`) and transform it onto the ground plane with a skia Matrix. Paint it with a blue floor, a shadow band along the far wall, a white lip (thick white ink) and thin blue ink. Put the hero INSIDE it (Simo in the 3's middle arm, with a near snow lip over his back) so he is not floating on top. skia-python has no Matrix copy constructor: use `skia.Matrix.Concat`.
- **Rack focus:** build each depth twice (sharp and soft) as layered states. Keep the sharp sprite opaque up to halfway (alpha `min(1, 2*(1-focus))`) under the soft one. A plain crossfade shows the background through the near object.
- **Text in beats_full.json is mojibake** (KRUJÃ‹, -40Â°). Repair it on the way in with `fix_text` (cp1252 → utf-8), never in the beats file.
- **The look-study files use the kit's `depthlight.Mask` and `Plane`.** A copied kit with its own classes fails their isinstance checks ("Mask has no len"). Alias `Mask = _KD.Mask` and `Plane = _KD.Plane` in the copy.
- **Layered sprite cache:** each picture is built once per drawing state. Every group after the first is extracted as a premultiplied sprite: `comp_k - comp_{k-1}*(1-a_k)`. The cache key holds a hash of that shot's section of the file, plus the file header, plus the kit. Editing the header or the kit rebuilds everything. Editing one shot rebuilds only that shot.
- **Watch the render log for "IMPORT FAILED".** A crash at import time makes render.py fall back to the old shots silently. My still helper filtered the line out, and I judged an old picture as mine. Never grep away the module lines.
- **Lead review fixes (same day):** (1) Empty white snow under a hero gets bleached by the grade. Fill the lower half with drift mounds whose near faces are blue-grey (sun behind), a dark stump with its shadow, and a dark spruce at the lens (`snow_fore`). Thin wind-ridge lines on blue read as water, and a lone dark capsule reads as a pill. (2) Figures need a shoulder mass, a waist with a belt and arms with elbows; long splines to the frame bottom read as capsules. Make a grab readable with his fist over her wrist, her arm stretched straight, her body leaning away with the heels dug in, and tug lines. (3) A lost profile at yaw about 98 needs a hand-drawn ear (skin, open C rim) and dark back hair under the topi, cut by the sphere cap and not by a straight line. Otherwise it reads as a plain disc. (4) Bodies seen from above need the house proportions (head radius about 0.34 of the body scale, thick limbs, compact torso) at a size of about 150-200 px. Face roll on a lying body = axis angle + 90. (5) A head turned past yaw 100 shows a blank white face. For a look back over the shoulder use about -74 so an eye and the yell show.
- **Lead review fixes (same day):**
  - **26:** an over-the-shoulder lost profile was rejected ("his face must show"). A nervous soldier needs a three-quarter FRONT: wide eyes glancing the wrong way, sweat, breath and the red star, with the threat (the mound's eyes) behind him over his shoulder.
  - **25:** the hero inside a giant number must be big and lie ALONG its arm. Give him a cast shadow, elbows sunk in the snow and a near lip of snow. Dark spruce at the edges is needed for contrast on white snow.
  - **21:** guns in front of a crowd must be three-quarter (`gun21q`: diagonal barrel, muzzle face, wheel, trail) and pushed to the sides or below the caption band. Head-on guns read as cups and hide the faces.
  - **23:** a robe needs fold strokes 3x stronger than feels right (alpha .85) to survive the grade at sheet size.
  - **19:** a contact-sheet key frame taken mid-counter-roll shows an in-between year (1449). Take the key frame after the roll ends.

## Arms: one shape, no joint (user test, 2026-12-07)
- The user wants the whole arm, shoulder to ball hand, as ONE silhouette inked once: no elbow cut, no separate forearm, cuff, wrist or palm piece. A bend is a smooth curve; its only mark is a crease on the inside.
- Reference (Historically): one continuous sleeve tube. At an elbow, one or two short curved tapered crease strokes (about 0.6 of the outline weight) leave the inner contour diagonally in a "<". The hand comes straight out of the sleeve opening; the sleeve edge is a thin line, not a band. (Napoleon's red cuffs are costume, not construction.)
- Test helper: work/armtest/arm.py `one_arm()`. It takes the union of the tube and the ball; cloth shading over all of it; skin only on the ball outside the tube; a thin hem line; one crease set at the sharpest bend; ink once.
- Mistakes on the way:
  - Re-laying a "lip" of sleeve over the hand made a squared, differently shaded block, which read as a cuff.
  - Creases at every control point, drawn straight across the arm, read as hairs or stitches.
  - A hand pushed only 0.3 r out of the sleeve almost disappears; use 0.6-0.8.

## Cover: army (video/army/build/cover.py, 2026-12-07)
- The shadow army behind the hero: chest-up giant silhouettes in ranks that get bigger toward the top, with ember eye slits. The first pass used haze .3 plus an orange haze map r 520 round the sun. That turned the whole army a flat mauve-grey and it no longer read as a threat. What worked: dark cool colours (#2a2c46 down to #1c1a2a), haze .06-.16, a sun haze map only r 380, and a silhouette_rim toward the sun on each rank.
- The back-lit hero silhouettes (shots_r4_g1.sil_fig) need a light vector pointing away from the camera (lt z < 0). With a front light their fronts went a muddy brown and lost the silhouette.
- A neck form drawn after the torso, down to the collar, reads as a white pedestal under the ball head. Keep it short (about 0.45 r below the head) and raise the torso's neckline over it.

### Army redo5, Artist G3 (shots 28-41 raised toward lookdev 13/18)
- Every costume region gets the craft pass straight after its form(): fabric texture (tweed/weave/check), 3-6 folds drawn as a dark crease plus a lit ridge, a stitched seam, buttons or trims. A plain form() with soft blurred folds reads as "mid" even when the shading is good. Helpers in shots_r4_g3.py: tweed_up, cream_up, smock_up, wood_grain, snow_paint.
- Snow is not a white gradient: paint wind ripples (a blue crescent with a white ridge above it) and sparkles inside every drift and ground plane.
- Night exteriors: coach sides need seams, rivets, a roof-edge rim, grime, window frames, bars and a warm spill under each lit window; the ground needs stone-by-stone ballast and a textured near bank. Cap the radius of near-camera scatter (the stones blew up into balls at z < .3).
- Painted lettering on a 3D surface must be built from cam.poly quads; screen-space offsets put the coach number off the coach.
- The lost-profile head (shot 37) still reads as a white disc unless the hair cap covers about 80 degrees around the back; even then the hair edge falls on a hard straight line. Next time, break the hairline with sideburn tufts.
- The gate's flat-max metric flags dark leather and black ground bands; break them up with a sheen stroke, tooling, scuffs or texture before calling the shot done.

## Redo5 lessons (shots 14-27, Dec 2026)
- A flat-region gate PASS is not "belongs beside shot 18". Shots 17, 21 and 22 passed the gate and still read as repeated sprites or empty walls. After every gate, look at the still at full size against shot 18.
- Crowds: the front row carries the costume. Give each man his own mood, glance and moustache, plus coat folds, frogging, a collar braid and felt creases on the hat; give some a musket. Far rows may stay simple, but jitter their size and position. Tents and crowd marks must shrink to the horizon. A field of equal-sized repeated shapes reads as wallpaper (the first shot 22 camp).
- Three-quarter means asymmetry. Make the far shoulder and arm smaller and closer in, move the plate's centre ridge toward the far side, and keep the hands busy (one on the sword grip, one fist on the hip). Two equal pauldrons read as front-on even when the face is turned.
- Horse hind legs: draw one outline (thigh and gaskin) down to a hock that juts BACK, then a thin straight cannon with its tendon, the fetlock knob, a sloped pastern and a hoof wider at the ground. Never two tubes (`DT.horse_hind`).
- Prone figures: draw them for the camera (high three-quarter, body foreshortened away), add a blue contact-shadow hollow under them, and put snow banks over their edges. A white bank on a white smock disappears, so give the bank a cool outline stroke and keep the smock a shade greyer.
- Idle life costs almost nothing. `DT.motes(c, f, kind)` (embers, snow or dust) runs every frame, and `DT.idle(f, period)` drives a breath dy on the hero sprite. Put the cape on its own layer so it can lag and sway.
- skia: `Paint.setMaskFilter(None)` raises an error. Build a separate Paint for the blurred glow. When a shot fails, render.py shows a grey "SHOT FUNCTION FAILED" card and the gate still measures it, so read the render log for "failed at frame".
- Changing a function shared with an approved shot (`skan18_back`, used by shot 18's alternate state): add a flag (rich=True) for the new shot. Never change the approved shot's look.
- Lead SEND BACK on redo5 (texture alone is not enough): the gap to shot 18 is LIGHT AND DEPTH. Every shot needs:
  - a bright source behind the hero, with bloom and rays (back_light)
  - haze lifting each plane back (yramp haze or an air() band)
  - a warm/cool split on the body
  - a strong rim on every figure
  - a big chest-up three-quarter hero
  Plan the source position before drawing; a front-lit even scene reads flat whatever the texture.
- Lost profiles: yaw about 64 (not 98+) gives cheek, eye edge, moustache tip and ear. Past about 90 the ball is a blank disc whatever hair you add.
- Crowds: one big three-quarter leader in front, with the rows behind smaller, hazier (haze .5 at the top) and desaturated.
- Dead in a wide shot: 2-3 big bodies in the near snow (house dead_robber body, drift over them, blood), the rest small and hazy behind. A field of tiny scattered sprites is the "tiny sprite crowd" mistake.

## Army redo 5, shots 43-46 (video/army/build/g4r5_shots_a.py, 2026-12-07)
- **A detailed crowd soldier needs a real cap, not a sprite cap.** `jp_soldier()`: the Type 98 cap is the part of the head sphere above a head-space plane (`cap_path`: raster the sphere, keep head-space y > .46, contour to a path), so it sits right at any yaw/pitch. With the band at y .30 the cap swallowed the brows; .46 leaves the brows showing under the visor. Neck flaps end at head-space y -.72; longer ones read as long hair.
- **Body-width helper bug:** a squeeze term `u * (1 + turn * .3 * u)` must take u in units, not pixels. In pixels it blew the torso into huge horizontal blades.
- **A charge "up a slope" seen from the trench needs the feet line to climb:** y = 400 + 880/z (not a flat horizon line at 600), or every depth band piles into one strip. Mid bands of 2-4 per cluster keep gaps; two big lead soldiers are enough. Side lead soldiers at the frame edges get cut: leave them out.
- **Moving crowd layer:** keep the crowd as its own kept layer lit with the world behind it (`layered()`), so scaling it toward the camera never drags lens colours with it.
- **Worm's-eye comrades:** pitch over 25 squeezes the face into the top third and the top light paints the lower face beige like a beard. Use pitch 12-14, eyes looking up, and a frontal key (z .78).
- **Profile throw:** the near shoulder sits behind the face in a profile, so a forward throw crosses the face unless the elbow stays low (under the chin) and the hand ends well right of the head. Fixed actor paths (grenade start at 640,560) decide where the head may be: put him left and lower first, then draw the arm.
- **Macro "hand reaching":** a pitched-down head under a slouch hat shows no face. From mud level the camera looks up: pitch +8 with the eyes looking down at the bomb.

## Army redo 5, group 1, shots 1-12 (video/army/build/shots_r4_g1.py, REDO5 section at the end, 2026-12-07)
User verdict on the earlier cut: "mid, does not even look like the Historically style" (only the king shot and number 4 passed). What fixed it, shot by shot:
- **Measure flatness, do not guess.** `work/redo5/flatcheck.py` (Lab quantised, 1 px blur, largest connected region). Shot 18 is 1.3%, the refs are at most 3%, the old stills were up to 13.8%. The big offenders were always the same: an empty foreground (dirt, rock, a dark lower back), not the hero.
- **Cloth needs three passes, not one:** `folds()` (a dark multiply trough plus a lit ridge offset toward the light), `mottle()` (low-frequency multiply, not grain), and real kit drawn on it: pockets, buttons, stitches, buckles, trims. Folds at alpha .6 vanish on a big dark cloak; on capes use direct `multiply` troughs at alpha .85-.9 with blur 12-16, width 50-70.
- **Back-lit figures go black.** Light from behind (z < 0) puts every form in shade: the cloak and helmet became one dark blob (flat 5.7%). Keep the light vector in front (`(.35, -.55, .45)`), let the rim do the back light, and mix the shade 35% toward the base colour.
- **Silhouettes still need costumes.** Shot 6's five dark beans were "simple geometric figures". Give each real costume colours pushed down to 55-85% value: hat, puggaree, topi, snow smock, breastplate, cuirass, greaves, cloak. Add a rim on top and a fold or two. They still read as backlit.
- **A crowd of identical sprites is the named mistake.** Fixes that worked:
  - fewer, bigger men, with the far ones dark against the smoke and given a rim (shot 4)
  - fallen men drawn as bodies with random tilt, mirror and scale (shot 8)
  - unit blocks, banners, a camp and a fleet painted on a mass shape (shot 11)
  - a big foreground figure in front of a hazed host (shot 12)
- **Maps:** soft blurred relief reads as a smudge. Draw the peaks one by one (a lit face and a shade face), from back to front, then trees, the road, a landmark (the hot springs) and ships.
- **Muted look (Critic):** run `grade5()` at the end of every picture (lift about .9, sat about .86-.9), and keep `glow_k` at .4-.6, not .75. Strong glow washes the centre flat.
- **Idle life:** every shot gets `life()` embers or dust inside the camera, plus `breathe()` on the hero layer. Wrap the old shot function (`_base = SHOTS[n]`, then redefine it) so states and overlays stay untouched.
- **Gore (HAND-01):** a torn stump with bone ends, pink flaps and blood runs, and blood as irregular splats (`splash()`), never round dots.
- **Do not overwrite the shared `gate.py`.** Use its own syntax (`python gate.py sNN.png NN REF`) and pass the matching ref each time. Rerunning it with the wrong ref overwrites a good gate.
- **A kit helper used across shots (`rock_face` scrub) changes every shot that uses it.** Re-render and re-gate all of them after touching it.

## Army redo 5, Artist B: shots 47, 51, 52, 54 (2026-12-07)
File: video/army/build/g4r5_shots_b.py (raw_stump, dead_head, fallen_jp, jp_cap, the legends, shadow_soldier). Stills and gates in video/army/work/redo5/.
- **A torn stump drawn as a symmetric box with even white "teeth" reads as a mouth, a cupcake or glasses.** What reads: a lumpy asymmetric meat mass wider than the wrist (fibres, wet lumps, black crevices, a yellow fat line), skin edge torn in UNEVEN flaps with a red raw band, one flap peeled back and hanging, two tapered bone shafts with splintered tips sticking well past the meat (no blood smear over the whole bone, only specks), sinews hanging with drops. Test it alone at large scale on a flat ground before judging it in the shot; r must equal the forearm's half width or the skin shape sticks out as a white cuff.
- **Keep the stump off the brightest pixel of the frame.** On the blast's white core the bloom erased it; move the blast beside it.
- **G.hair_cap is drawn in screen space and breaks on a rolled head** (hair on the wrong half). For a lying head build the hair from the sphere (a ring of h.S points at lat ~20, extended along the head's projected up axis, intersected with the head circle). Dead faces: X eyes and a slack open mouth read at every size; "shut" eyes vanish below r 60.
- **kit_front draws the belt plate at ny + 770 s even when the torso is clipped by `bottom`.** A hero half hidden by a parapet showed a floating brass rectangle; zero the hero plane below the parapet line before drawing his arms and the sacks.
- **Grey dawn measured chroma 9 vs 35 in shot 18** and read dead. Keep the dawn rose/peach in the sky and warm the mud; desat on planes no more than .1.
- **Rocks as rounded lumps with flat bottoms read as bread rolls.** Use angular outlines (spline t .25) sunk into the slope.
- **An overlay wipe done with clipRect shows a hard vertical box edge.** Feather it with a saveLayer + linear-gradient DstIn mask.
- Repeated ideas count as mistakes: reusing 37's back-of-head drawing for 41 was sent back. Each shot needs its own pose and camera, even with the same character in the same place.
- Three-quarter standing body (bish_tq):
  - near shoulder big and low, far shoulder foreshortened toward the neck
  - coat opening pushed to the far side, with only a strip of the inner garment showing
  - near arm drawn last, over the coat
  - head turned back toward camera less than the body (body about 35 deg, head about 14 deg)
- Backlit snow figure: multiply the whole figure cool (.72, .76, .9) and give it a wide warm rim. A white smock lit from the front by the sun bleaches into a blob.
- Do not screen back_light over a full-frame drawing that already has its own sun glow; together they wash out the sky and the figure.
- Keep counters clear of the hero's face: move the hero sprite (dy), never the overlay places.
- Lead review of redo5, round 2 (shots 21, 25, 26, 27):
  - Snow shots need the section's low gold winter sun: gold in the sky band, warm haze on the far trees, long blue shadows on the snow, then `DT.back_light` and `DT.snow_warm` per frame (copied from g3). A pale white-on-white picture reads as empty even when it is busy.
  - A hero has to be big. To enlarge a finished drawing, draw it at base size with ink_k divided by the scale, then warp it up with INTER_CUBIC, so the ink lands back at hero weight.
  - A head in the air with no body reads as a floating ball. Give it shoulders and ground it (waist-deep in a drift).
  - Crowds: aerial haze should rise with distance (it can go as high as .8, bluish-grey, desaturated) so the back ranks melt away. Put one big foreground figure in costume detail in front of the crowd.
  - Rack focus: never let the subject the line is about (the -40 thermometer) blur past about 2 px.

- (army 49, redo5) A limb drawn before a wide prop disappears under it: the bandaged stump vanished under the 330 px rifle. Anything the shot is ABOUT (the stump, the wound) is drawn after the props it touches, and checked at full size before gating.
- (army 50, redo5) A crossfade between two lit versions (night and dawn) can look "unchanged" if both test frames sit past the ramp: read the beats' light keys and gate one frame from each end.
- An aimed rifle seen from behind the shooter:
  - the butt sits in the shoulder and the cheek lies on the stock (draw the rifle after the head)
  - taper hard into depth (w0 about 118 to w1 about 14), with the muzzle at the target line
  - the support arm runs under the rifle (draw it first); the hand grips the forestock and is drawn after the rifle
  - keep the face and hand above the caption band (y 1290-1440)
- **Lead review fixes, same day:**
  - **Bronze must read as metal, not yellow paint.** Use the `bronze()` helper: a deep core shadow (core about .42), the sky reflected as a bright tapered streak with a dark reflection band beside it, a few soft rubbed patches, scratches, and a little tarnish. Muscle forms are soft troughs with a lit lip below each. Separate small raised plates read as buttons, and many small light ellipses read as polka dots.
  - **Back light needs the figure a shade under the sky.** Multiply the hero plane by about .88, then give it a hot silhouette rim (width 10-12, k about 1). Put the sun beside the crest, between the overlays, not behind the face.
  - **Avoid symmetric front-on heroes.** Move the face centre to one side of the head (fx = hx - 95), turn the cuirass with its centre line off-middle, and bring one shoulder near with the shield on it at an angle.
  - **Stopwatch text:** 60 s must read "1:00", not "0:60". The fix is a local copy of K.stopwatch with m:ss, swapped in only while our shots draw. The kit file is untouched.
  - **Wide ground behind the heroes is empty unless the far subject comes nearer.** Push the rows forward and up to s about 78, and fill the near ground with big, slightly blurred debris (a split shield, a broken spear, a spilled quiver, arrows stuck in the dirt) so the ground recedes in steps.
- **No black head disc from behind (shot 8 fix).** A back or three-quarter-back head is cream skin in warm-grey shadow (about #d8ccc0 / #968880), not brown-black. Keep the hair a short patch at the back and nape only. Show the ear, the jaw and the cheek edge turning toward what he looks at, with a gold sun rim along that edge, and the hat's shadow across the head and neck. Redraw the hat afterwards, on top.
- **Debris must follow the story state.** Bloody, dropped kit appears only after the men fall. In the standing state, show only stones and earlier arrows.

## Army redo 5, shot 51 restaged (lead: "tiny bodies read as sprites", 2026-12-07)
File: video/army/build/g4r5_shots_b.py (new helpers _seg, _boot51, _limb51, _tunic51, _dhead51, _pool51, _barb51, _picket51, _coil51, _mud51, _glare51, _stain51, _fade51; poses _draped51, _slumped51, _prone51, _supine51).
- **Dead in the near ground, one pose each:** thrown over the top strand (hips on the wire, torso hanging our side, head upside down, legs down the far side with the lower strands drawn BETWEEN legs and torso), sat dead against a picket (one knee up, head dropped on the shoulder), face down tangled in a concertina coil, on his back with one arm raised. A kneeling man folded forward read as a jumble (or as praying): dropped.
- **A cap visor on a dropped head hides the face.** Knock the cap off into the mud beside him; X eyes need the face plan clear.
- **Planes are premultiplied** (D.compose: out = rgb + out*(1-a)). Fading only `pl.a` leaves the colour in and makes a hard seam. Fade rgb and a together (`_fade51`).
- **A parapet in the hero layer gets the grade's figure halo along its whole edge.** Keep the parapet in the world; cut the hero at its top contour instead.
- **Module constants are not in the kept-scene key** (`G._deep_src` hashes function source). After changing SRC51 the old picture came back: touch the builder's source (a comment) too.
- **char_contrast (L std in [200,600,900,1280]) is lowered most by per-frame mist ovals and strong rays/wide glow,** which lift every dark in the box. Mist alpha <= .09, k_rays about .2, wide_r about 460 brought it from 23 to 26.6; darkening the ground alone did nothing (the grade's gamma lifts it back).
- Low sun behind the trench: put it at the horizon right behind the hero's shoulder (the shot 18 arrangement), key his face from that side, and let the wet slope carry long glare streaks under the sun. Scattered small glints read as confetti.
- Check the shot's first frame too: at camera scale 1.05 a body near y 1900 runs off the bottom edge. Keep raised hands below the citation tag (bottom about y 1655 on screen).

## Army shots 44 and 46 redo (2026-12-07)
- A high or low view down a trench is built with a real 3D camera (Cam44 in g4r5_shots_a.py: yaw, pitch, focal length, position), and every wall, sack, board and man is projected through it. Hand-placed perspective did not hold the depth.
- Any quad or sack that reaches behind the camera must be skipped (z < .8), never clamped. Clamping z gave a garbage polygon that fogged the whole frame and made giant "sausage" sacks at the lens.
- The gate's char_contrast cannot be raised by darkening, because grade18 re-normalises the median. Spread the values instead: darker on the side away from the key, and fewer whole-figure glows. Big soft adds over a figure (light rays, a wide flare, a broad "hot side" add) only milk it. In 46, cutting k_rays from .4 to .22 and the wide flare from 460 to 300 took contrast from 24.7 to 26.8.
- A foreground prop the hero reaches past (the grenade in 46) must be its own graded layer in front, kept with kept_layers; drawn in one plane, it went behind him.
- lach_bust draws its belt plate and pouch studs below `bottom`. Zero the plane rows under the mud line, or they float.
- A few dark spots on a round prop read as a face, and short dark ruts on the ground read as spikes. Keep prop marks to the pattern itself.
- L_p50 barely moves with local brightening, because the grade pins it. Lighting the lower mud did not lift it from 35.7.
- (army redo5, lead review 2) The approved frame beats any later note: the Critic's "lift the mids" made every shot lighter and flatter than lookdev 18, and the lead threw it out. When a note fights the approved frame, match the frame and say so.
- (army redo5) Grade once, in the shared scene builder (g4r5.grade18: one gamma to a median target, local contrast and deeper core on the figure, warm halo round the outline), with a per-shot target so the FINISHED frame (overlays, camera, captions) lands at ~37-40 L. A shot with its own layer builder skips the shared grade unless you wire it in.
- (army redo5) Sameness: nine shots shared one sandbag wall across the bottom and one pink sky. For each shot pick a different camera height and a different foreground (low from the slope with silhouettes; extreme close-up at night; side view with the parapet receding in perspective; high view down the trench).
- (army 49) An extreme close-up hand on a bolt must sit away from the face: the ball hand under the chin read as part of the head. Move the prop, not the face.

## Lessons from crab_pulls lookdev (2026-12-09)
- Real animals (crabs) are a 3D model painted per camera (`video/crab_pulls/build/crab_cast.py` Crab): shell outline + dome height field, 2-bone IK legs, IK claws, eyestalks with the house eye, painter's sort. Expressive through eyes (lid, tilt) and claw pose only. First pass was spidery and tiny: shorter thicker legs, claws folded in front, big in frame.
- Interior of a bucket: ray-cast the cylinder per pixel (BucketInside). Put the sun at a CHOSEN screen pixel, never behind the hero's body (it blew the shell out). Place background figures by ray-casting a pixel onto the wall and check their alpha bbox against frame edges and the caption band.
- Values: our frames came out washed (p5 21, median 54 vs shot 18's 2.4/32). `grade18()` (black point + gamma toward median L 34-37) fixes it; then lighten the hero's own colours so it does not go near-black.
- Caustics read as glowing wires unless wide, blurred and fading fast. Wall drips read as needles or rain: short streaks only, deep in the shot. White speed lines read as rain: use short dark ticks.
- Water hits at infinity give NaN: `np.where(np.isfinite(P), P, 0)`.
- A "spike" on a body was my own tug lines drawn across it: effect lines start outside the body silhouette and point along the motion.
- Beards on a white ball head: jaw beard with the mouth on bare skin above, curved back down under the ear; grey body, strands, a separate moustache shape. `top <= -90` = moustache only. Ears: an open C rim, never a closed oval (reads as an eye).
- Determined face: brow inner end well down (angry dy_in r*.11) + a WIDE clenched-teeth box; the small grit oval read as bored.
- Staging: the hero's action (curl, crab held up) must sit against the bright window/sky, never behind another character's head. Chest-up torsos running to the frame bottom need print/pocket/fold detail or they become two big plain slabs.
- (lead review, 2026-12-09) Gym v1 FAILED: two flat torsos under flat grey light, nothing saying "gym". v2 passed on the shot-18 recipe: a big sunset window behind the hero (glow, rays through the mullions, motes, haze), a low camera with the doubter seated near and three-quarter (smirk, pointing hand, sneakers with sole/laces/stripe), readable props (plate tree, dumbbell rack, bench, kettlebell, chalk cloud), costume detail (raglan seams, pocket stitching, chest badge, rib cuffs, jogger stripe). A tank top drawn over a tee read as an apron: one garment, with its print and seams.
- Clouds: D.cloud gives flat lobes with notches and hard bases. Use `crab_cast.cloud2` / `cloud_sky`: lumps merged and shaded as ONE form (distance-field dome -> normals), soft gradient over a firmer core, the underside/sun side lit, a faint rim, a feathered flat base, layered banks small/high to larger/low. Shading each lump separately looked like cotton balls.
- An arm that ends on a prop must show its wrist: draw the arm in the same plane as the prop, after it (frame 1's hand on the bail floated while the arm was hidden behind the bucket). A shoulder must start inside the torso silhouette.
- Spoken lines use the caption font (ARLRDBD.TTF via doodle.face), never Impact: `crab_cast.speech_line` now defaults to it.
- Wet wood: soaked darker patch under the wet object, dark drip runs with a faint warm edge highlight; bright drop blobs read as sparkles.

## Crab pulls, Artist B (inside the bucket), 2026-12-09
- A baked bucket shot = bg (set + light, opaque) + one RGBA sprite per actor group + a light layer drawn with SCREEN, all through ONE tone curve fitted on the key composite (bucket_kit.finish_state). Never tone each part on its own: the parts stop matching.
- Place actors by the picture, not by guessing world numbers: wall_at_px / water_at_px / ray_at_px give the world point under a pixel. A pixel above the horizon has no water under it: the ray lands behind the camera and the crab paints at a million pixels (OpenCV out-of-memory). Check the printed screen positions every time.
- A wall facing away from the sun is in its own shadow: the bucket's lit test needs the facing check, or the near wall glows cream under a back-lit crab and the crab turns into a black cut-out.
- When the sun must sit in the frame but the scene must be back-lit, light the set with its own light_dir and keep the glow at the sun's pixel.
- Crabs in water: cut them at the NEAR edge of the waterline ellipse per screen column, not at a flat line through the centre; a low camera otherwise cuts the face off. Add a bright wet line where the body meets the water.
- Water glints made of sin x sin read as a polka-dot grid. Use smooth noise in world (x, z) and take thin crest lines; strength from the sun column only.
- Tally and scratch marks drawn as plain thin white lines read as stray strings. A tally = a bold gouge (dark groove, scraped bright lip, chips at the ends); slide marks = three ragged tines side by side.
- Do not use "|" in state names that become file names on Windows (the PNG silently fails to save).
- A camera pan in the beats on a frame-sized bake shows empty edges: the shot camera grows the zoom just enough to cover, and caps a pan that would need more than +7 % (the tilt reads smaller than planned). Plan tilts as new drawings or bake a taller set.
- Cartoon stretch claws (claw_geo stretch=True) carry the smear and the long-distance clamp gags; keep them for gags only.

## Crab pulls, Artist A (the pier: shots 1-7, 17, 19, 20, 38), 2026-12-09
- A crab seen from below needs its UNDERSIDE (cast_A.CrabA): flange, pale band, sternum with plate seams, a SMALL rounded abdomen flap with thin ink and the mouthparts. A big flap with heavy ink read as the letter "A".
- A hand holding a crab from below: clutch the REAR edge of the shell, drawn after the crab in its plane, forearm below; the hand hidden behind the shell read as a floating crab.
- A bucket seen from a low camera floats unless it is grounded: a dark base ring, a contact ellipse under it AND the long shadow on the boards toward the camera when the sun is behind. `Plane.multiply` only darkens what is already in THAT plane: shadows on the set must be multiplied into the set's own plane or the finished base array (shots_A.ground_shade), never into an empty actor plane (they silently vanish).
- Bucket from above: ray-cast deck, outer wall, rolled rim and inside per pixel (cast_A.BucketView) and ink the rim and wall by the mask contours. A plain light outer wall read as a paper cup: darker galvanised ramp, spangle, ribs, streaks, darker toward the base.
- One fixed grade per shot (cast_A.grade_fixed, black point and gamma stored on disk per shot key): grading each kept state on its own made the states flicker.
- The full figure from BEHIND (fisherman, 3/4 rear): yaw about +-140 so the beard edge and an open-C ear show; nothing across the back of the head. A grey nape patch drawn as a band read as a blindfold/visor, and hair strokes read as teeth.
- A standing figure seen from waist height must have LEGS to its boots on the boards; a torso running to the frame bottom read as a long dress. Chibi legs: wide and short.
- Over-the-shoulder shots: the far figure's walk and bend path must stay clear of the near figure (the sprites are drawn after the base picture; overlap puts the far man in front of the near head).
- Read the beats' channels before trusting them: in shot 3 the lid's `fly` was already .58 while still attached, so the arc runs on its own clock from the release frame. Say so in the code and the report.
- Bird's-eye wides: figures at 30 px read as dots. Scale them up (about 1.8x) until the bucket reads as a grey circle with crabs and the lid reads in the hand; long shadows say "sunset" from above.
- Keep spoken lines inside the frame: the shot list's text x is a suggestion; centre the line so its widest row clears both edges.

## Crab pulls, Artist C (the people: shots 21-33), 2026-12-09
- Bake = one plate (actors skipped) + per-actor sprites cut from FULL finished renders with that plane's alpha. Subtract every plane that covers the actor (`front` lists in shots_C.bake), or the sprite carries a piece of what was in front (a red sign fragment rode on the hero).
- Measure the grade on the picture the camera ENDS on (shot 22: the top-down crane end), then fix it for every state; grading on the first state blew the top-down floor to red.
- `np.roll` for letter wobble wraps rows round: pad the mask and clip the roll, or letters grow dashes.
- K.paint_hair can get an EMPTY quiff mask at some yaw/pitch (yaw 78, pitch -14 raised a TypeError): move the pitch a few degrees.
- The back of a head at yaw 180 drawn with the face routine left a white face band: draw the head with face=False and hair down to the nape.
- Claws reaching up from people seen from above: thin sleeves (w ~48, not 62) from shoulders BESIDE the faces; the far arms rise from behind their own heads (drawn before the head). Fat sleeves across faces hid the doubters.
- Chest-up figures: the torso must run off the frame bottom (bottom >= 8 radii); a bean that ends at y 1800 reads as a capsule standing on nothing.
- A crane that stops at a fixed scale (shot 30, 1.070): lay out the set AT that scale first (rim + sky ring fully inside), then check 1.40 and 1.00. Below the near rim draw the bucket's outside and the boards, not sky.
- Tallies seen from far up are 4 px scratches: redraw them as plain I / II strokes in screen space beside the stack, about 55 px tall, the gouge style kept.
- Pose-swap shots (29-33) baked as full pictures per step and the NEAREST step drawn per frame (no cross-fade ghosting); steps every ~2 frames of the move.
- (lead review of sheet_A, 2026-12-09) REDO of 1, 3, 5, 17, 19, 38. Historically staging applies to every people shot: big chest-up figures that overlap and fill the frame, acting in the pose; full-body pillars with tube arms fail even when they "read".
  - Back views: the ear must stick out PAST the silhouette (a C drawn before the ball, so the ball covers its inner half), plus one cheek line from under the ear toward the chin, the beard edge at the jaw and the beanie crown fold. An ear drawn inside the ball was eaten by the heavy outline, and the head became a blank disc again.
  - A wind-up reads from the body, not the hand: turn the shoulders (shift and lean the torso toward the far hip), take the prop back past the hip where we can see it, and give the flick an arc trail.
  - Two people talking: go over one person's shoulder (big, soft back of the head and coat in front), with the other chest-up and acting (one brow up, a half-smile). Two equal slabs side by side fail.
  - A held prop must not cover the holder's face (shot 1: the crab moved up and out, the head down and left).
  - Bird's-eye wides need everything readable at 270 px sheet size: about 2.3x closer, wood knots and nails, crab eyes in the bucket.
  - A long cast shadow fails the flat gate after the grade: fade it with distance and break it with board seams and wet glints.
  - Character ink: Plane.ink_k 1.3-1.35 on character planes (about 10-14 px lines); finish() takes chroma down to 0.86.
- (Artist B, measure gate) Check line_rgb from measure.py, not only the flat gate. The reference ink is a warm dark (about 33,26,29). Our crab lines in shots 8, 34 and 35 measured near pure black (3,1,2 / 7,6,7), which reads as cut-out stickers. Tint the ink by the scene. Shot 36 hit L_p95 = 100 (clipped sky), and the dawn shots 34/35 had bloom of about 40 (the reference is 2 to 22). Cap the light layer before calling a shot done.
- LEAD REVIEW (2026-12-09), shots 23 and 27-33 sent back: tall plain bean bodies and small figures in big rooms break the Historically staging rule. Every people shot is chest-up, big, overlapping heads that fill the frame, with costume detail (shots_C.dressed: hoodie hood/strings/badge/pocket, coat lapels/shirt/tie/buttons/pocket, a knit triangle shawl with a fringe), back light and rim. A bean over a third of the frame tall is a slab: crop tighter.
- A rhyme shot (28 = 15) must copy the reference composition literally: hero spread on top, three long claws crossing in an X from three heads below, each arm starting at its owner's shoulder.
- Plane.add is SCREEN-ADD light (red on white stays white). Paint colour with Plane.flat; use add only for light.
- Eye stalks that must look DOWN at something: cast_C.stalks(lean=(0, ~100), droop=~2): lean moves the tips forward (z), droop down (y). lean[0] alone only swings them sideways/back.
- Wide reveal inside the bucket (30): raise the room's floor (y 21 of a 30-high bucket) so the room is near enough to read; people as small but whole figures (legs, arms, ball hands, hair) via a person() helper, not dots.
- A book tower seen from above: covers with a title stroke, and on the lens side alternately a cloth spine (gold bands, title dashes) or page edges; far books smaller and darker. Bars of colour read as a toy.
- Keep a sky ring warm: gradient fill + soft clouds, glow k <= .3; check L p95 <= 96.
- Grade once: build/grade.py runs over every frame after the shot. Shots graded inside their bakes are set to None in grade.SHOT_CRAB and recorded in CONTRACT.md.

### Crab pulls, Artist A, round 2 (2026-12-09)
- When a back view keeps reading as a blank egg after two tries, stop fighting it: turn the figure to 3/4 FRONT so the face can act. The action (wind-up, flick) still reads from the arm arc.
- Shot 3 failed the flat gate at 8 % because of the dark navy shade side. The fix was front fill on the figure (light z .75), lit knit stitches, cable columns and sweater folds, plus oilskin mottle and creases on the bib. The gate result after the fix was 2.1 %. Helpers in cast_A: `fisher_fig(..., tex=True)`, `cloth_tex`, `knit_lit`, `sweater_folds`.
- A soft blurred foreground coat needs BIG texture to survive the blur: a fold shadow from the shoulder, a back seam and soft mottle. Small scuffs in a dark colour read as dirt stains, so keep them light (#9a8262 on the tan coat).
- A high 3/4 view (about 35 deg down) beats a top-down view for small figures: heads stay faces. Put the subject prop big in the foreground (bucket rim), with eyes over its far rim. Foreshorten standing legs (`pb_full(legk=.82, pitch=22)`) instead of keystoning the whole figure.
- Crab eye stalks must grow from a body; floating eyes and separate crab "beans" in the water read as snails or sweets. Put the crabs climbing the far inner wall, with legs splayed on it.
- (Artist B, lead review of sheet_B) THE HERO WAS A SPECK. Most bucket shots put the camera across the bucket, so the hero was 10-20% of the frame and every shot became the same "look up the bucket" frame. Historically staging means the hero should fill 35-60% of the frame width. Check it with the size estimate `s * 3 * f / depth` before baking, and put the camera within about 6-11 units of the hero (shot 9 is the model). Use the long-lens across-the-bucket view at most once (shot 36), and only when the whole wall must tell the story.
- (Artist B) No telescope arms. A claw that has to reach a far crab means the crabs are staged wrong. Put the grabbing crab within reach (about 1.4 x s x sqrt(k)) and draw a normal claw. `stretch=True` is only for a one-frame smear.
- (Artist B) Belly-up needs a belly drawing. crab_cast now draws the underside (pale plates, sternum seams and the apron) whenever the camera sees -ey. This means a rim crab seen from far below also shows its belly. To get a back-view silhouette there, put him on the wall's inside face tipped out over the rim, not on top of the rim.
- (Artist B) Back-lit crabs go dark. Give them a front fill with S["Lw"] = -cam.fwd + a little up and right. Set it inside `extra`, so the set (rim, wall) keeps its own Lw and does not blow out. Put the sun right behind the subject (sun pixel just above his shell) for the rim and glow.
- (Artist B) Close up, the water-line cut shows as a box (shot 16 heap). Close crabs sit on the water with no cut.
- (Artist B) Bump the shot's `ver` after every change to a scene. `render.py still` reuses the cached bake for a given (shot, state, ver), and `preview` only rebakes the states you name. So an edit you didn't preview silently renders the old drawing (shot 14's deflate stayed in the old place for one round). Also remember the beats add their own dx/dy on top of the drawing, so a drop drawn into the bake gets doubled; leave big moves to the beats.
- (Artist B) The warm ink is not enough on its own. INK (51,38,43) still measures near black (1-13) after the tone curve (black=.03) in the hope, dawn and rose palettes. It needs a line lift in finish_state, or tone black ~0, before measure.py's line_rgb comes near the reference (33,26,29). This is still open.
- Cover with two crabs (crab_pulls): one shared camera put the "behind and bigger" crab either in front or on the same screen spot. The fix was to paint each crab with ITS OWN camera, staged in 2D. The puller's grip target is found by casting a ray through the hero's leg point (from the hero's camera) into the puller's space, then the puller's claw is set with `stretch=True`. Put the grip on a leg that hangs clear of the body: a grip next to the shell reads as a toothy mouth. Paste a small round cut-out of the gripping claw over the leg so the clamp sits in front.
- CRITIC (v1 file): a prop lowered on a beat must stay out of the caption band (y 1290-1440) for its whole path; check the END pose against the line at y 1280, not only the start.
- A reveal crane-out must be RENDERED as a zoom (focal length f*zs, principal point moved so the zoom is about a screen pivot), one bake per frame, grade measured on the wide and fixed; scaling the finished bitmap blurs. People in a zoomed set need an off-frame guard (paint_hair crashes on an empty mask). Start where the figures are the size of the previous shot.
- FILE-01 (crab_pulls shot 7): a whip/tilt beat (`camera.pan_y` up to -900) slid the kept picture off the frame and left 31 % pure-black rows. `put()` now over-scans: when there is a pan, the picture's edge strips are stretched past the frame on the trailing side. Every pan or push at a shot's end needs over-scan. Check the black ROWS per frame, not only whole black frames.
- GAG-03: a callback prop must be the clearest thing in the frame on its word. Draw it in the sharp layer, never behind a soft foreground head. Time the take to the word with the shot's own clock if the beats land early. Show the identifying part (the ring handle) when the prop changes use, so a lid never reads as a saucer.

## Lessons from the crab_pulls Critic review (round 3, Artist B)
- One tone fit per shot. Fitting the tone curve per state makes each state its own grade, so a state change flashes (shot 36 jumped to pale cream; shot 18 opened violet, then popped to the graded look). Fit once on a reference state (`tone_ref`) and pass that fit (`prm`) to every state.
- The baked light layer belongs to the place, not to an actor that moves. If the beats carry an actor far from where it was baked, a SCREEN layer drawn over it recolours it (the blue hero turned salmon-pink in shot 34). Draw the light under the actors (`fx_under`) and give him his own rim.
- Light changes ease in over 40 frames and stay up. Never a 14-frame flare on a sincere line.
- Tallies are a running gag, so they must read at 240 px: at least 120 px long on screen, dark gouge with a bright lip, and II as two strokes. A mark drawn under an actor must not be covered by the claw that scratches it; put the claw beside the mark's end.
- A "many claws" gag works top-down, with every crab whole and already in frame, each with a normal claw. Never giants sliding in from the edges.
- A redrawn fall pose must start at the size of the pose before it. Swapping to a nearer, bigger drawing popped 1.5x.
- Foreground crabs blurred at the edge are still cut characters. Drop them, or move them fully into frame.
- Warm the darks after the tone fit (`warm_darks`). The tone curve alone leaves the bucket's shadows blue-violet.

## Genius habits, Artist C (shots 28-41), 2026-12-09
- A chest-up figure whose hoodie hem shows inside the frame is a floating bean. Set `bottom` so hy + r*bottom > 1920 (about 7 head radii at r 190, hy 690). Caught on 38-41 in the first preview.
- A desk or notebook the hero writes on goes IN FRONT of his torso: draw the body without the writing arm, then the desk, then the arm (`G.harm` from the returned 'near' anchor) with the pencil.
- A cat seen from behind is in its own shadow under a side light. With L at (-.5, -.45, .7) A's ginger cat came out brown. Turn the key toward the lens (-.15, -.5, .85) so the ginger still reads.
- Knuckle marks (`knuckles=2`) on a small ball hand look like two eyes, a face on the hand. Leave them off below about 70 px hand radius.
- A high wide party with head radius 64 gave figures about 12% of the frame width: tiny people, against the Historically staging rule. Redrawn at r 112 with the front pair low at the sides. Keep faces above y 1290 by putting feet no lower than about 1650.
- A's ray-cast bedroom looks plain at close sizes: big flat wall and a flat duvet. For close and medium bedroom shots, paint the room in 2D to match its colours (peach stripes, mustard duvet, mauve sofa, five-bulb string). Use the ray-cast only for the wides.
- Faster checking: a small `work/C/prev.py` calls the shot builders directly and writes a 5-up preview with the caption band drawn in. It takes about 12 s per picture, compared with a full `render.py` bake.

## Genius habits, Artist B (shots 14-27, 42), 2026-12-09
- Painted figures in A's ray-cast night room came out crushed: the median grade fit read the full-albedo duvet (most of the frame) as the scene's level and darkened the room to black. Bring every painted plane into the room's light BEFORE the grade (`night_tint` in shots_B: cool ambient x albedo + a warm falloff from the bulbs + a cool phone-screen term), and lift the night plate (x2 to x2.4) so the fit has something to keep.
- Compute where set pieces land before framing (door corners, the clothes summit, the window sill) with `cam.pt`. In shot 24 the door fell behind his head, and in 42 the cat went off the top edge. A 10-line projection search finds a camera in seconds. Cam convention: when looking +z, world +x is screen LEFT.
- Physical limits decide over the brief's coordinates. In 42 the outside sill always projects below the clothes summit, so the owl stands on the real sill at about y 870 instead of the brief's y 560. Say so in the report; don't float the owl.
- Quilt stitching: the min of two grid distances makes DOTS at the crossings. A grid line is the max of two line masks. Keep stitches faint (x .16) and the cells big (about 250 px), or the duvet reads as a waffle.
- Hands holding a phone above the face (lying in bed, high camera) read as two pillars covering the face. Hold the phone over the chest with the hands at its sides, face clear above.
- The owl: draw the head BEFORE the body and overlap the head's lower edge with a scalloped breast edge (no neck), or it reads as a toy ball on a barrel. Use 3 rows of scallop coverts, barred primaries, a pale V brow and a dark facial-disc rim.
- Owl "head turn nearly all the way round" from a front or profile view is drawn as the real owl head TILT about the face axis (45/90/135/170, face stays on the page and goes upside down) at about yaw 50. A yaw turn would show a blank back of the head.
- Shot 19 (the block at night): with sky fill only, the lower facade fell near-black. Give the low frame its own warm source (a wall lamp over the door, its pool on the setts).
- (lead, round 2) A high wide of the group was still tiny beans at head radius 112. The rule is a group that fills the frame: hero head radius 180 in the middle (36% of the width), the front pair at radius 180 low at the sides, the back pair at about 140, the door still clear at the upper left. In each wide, draw every figure in its own plane, back to front by foot y.
- A walker sprite drawn over the finished plate lands in front of people who stand nearer the lens. After the walker, draw the nearer people again as sprites cut from the same finished picture. Walk-outs: the two step drawings alternate on eights along an eased path, with a bob on each step, getting smaller with distance and fading in the doorway. Never one sprite sliding.
- Brown cat, real cause: in a bright, low-contrast picture the standard grade fit puts the black point at about .28. That cuts the blue out of the ginger, and orange turns brown. Fix: hold the black point at .05, fit only the gamma, and give the animal's alpha region back its saturation (in HSV, S x1.75). Check the result against the cast sheet.
- In left profile at yaw -74, A's hood bunch sticks out behind the neck and reads as a second arm. Draw the body with head=False, paint one smooth hunched back with the hood folded into it, then draw the head.
- A pointing gesture needs its own silhouette: the arm straight out past the body's side, not a hand dropped beside the hoodie.
- beats_full.json gives each swap as drawing -> drawing_b with a blend. shots_C.bv(st, actor, name) reads it (0..1), and chan() reads lids. Swap at blend .5 and fall back to the shot-list frames only when the beats do not name the drawing.

## Genius habits, Artist A (cast owner + shots 1-13), 2026-12-09
- The tuft made of spikes whose base width lies along the head's horizontal tangent collapses to thin antennae in profile (the tangent points at the lens). Measure the base on screen: if it is narrower than the spike's own half-width, rebuild the base perpendicular to the spike's screen direction. Same for anything hung in the wall plane (the sock on the bulb string): seen along the wall it is edge-on, so build it as a billboard across the screen.
- A wavy (sine) hairline reads as chocolate drips. Use a smooth hairline with a few pointed fringe locks.
- The pencil behind the ear crossed the face in three-quarter. Draw it before the face so the ear overlaps it, with a short front end.
- grade_params can produce gamma 5.5 and a black point of .24 on a bright night picture (lamp glow plus white paper filling the frame). Everything turned grey-brown. The fit is now clamped: black point at most .05, gamma .75-1.8. A tone fit, never a re-light.
- Big white paper sheets laid in perspective near a low lens fill half the frame (a sheet's size in metres at 0.3 m is enormous). Size props by their screen size, and keep the near desk for small objects (eraser, shavings, the book corner).
- A head lying on a desk: roll the head about 40 degrees, not 70 (at 70 a face reads upside down). The torso rolls with it, coming off the desk edge, so it reads as slumped, not as a head on a sack.
- Cat eyes: "half" already sets lid .48; adding lid .5 on top closes the eyes. Use eyes="half", lid=0 for a side-eye.
- An arm drawn in the body layer sits behind a head layer drawn later. A hand that must be in front of the face is its own layer after the head.
- A neighbour (or anything) seen through a window must be clipped to that window's opening, also each step of a sliding curtain (bake each step clipped, never slide one clipped sprite).
- A room lamp right behind the over-shoulder head reads as a beige balloon growing out of his skull. Take it out of that shot's room (filter Bedroom.obj).
- Grazing views of a wall need the camera almost parallel to it; a camera half-facing the wall gives 40% plain wallpaper.
- Ray-casting the room per pixel against every object was over 120 s a frame: cull per object by screen rectangle (now 9-20 s, kept on disk). The exit wall of a box room is argmin of t_max, not argmax.
- (Genius A, sheet check) Shot 12's worm's-eye cut off the cat's head on the summit and put the hero's chin in the caption band. With aim(eye, target), raising the target TILTS UP, which moves high things DOWN the frame. Lowering the target pushed the cat further off the top; I tried that first and it was wrong. Check the held end frame for headroom; only the opening tilt-reveal frame may crop the subject.
- On Windows, skia's `toarray()` is already BGRA, which is OpenCV's order. Reversing the channels before `cv2.imwrite` swapped red and blue on the whole sheet (teal hoodies olive, ginger cat blue). Check one known colour on every new sheet script before judging the pictures.
- `owl(head=dict(nod=...))` takes 0..1. Passing the hero's nod in degrees (0-20) dropped the owl's head into its chest. Check a parameter's units in the docstring or the code before sharing one table between two characters.
- A numpy float64 from `cam.pt` passed as a size into `form()` breaks OpenCV's Sobel (float64 buffer). Cast screen sizes to float() before drawing.
- (Genius A, lead review) The beats file swaps drawings as `drawing` -> `drawing_b` with a `blend` ramp. sched() read only `drawing`, so in the full render NONE of the swaps happened: bulbs never lit (shots 4, 10), no smug face (8), no squint (7), no point (9), no cat peek (11), no curtain (5), no swipes (13). The stills from t_shot (no beats) looked right, which hid it. Rule: take each swap frame from the beats file (the blend midpoint), keep the shot code's own names, and check the RENDERED part, not only t_shot stills.
- (Genius A) A glow plane's sprite carries the background inside its soft alpha, so a big glow pool drawn over a hanging shirt turns the shirt into a ghost. Keep glows tight next to foreground objects (the sock bulb gets only its own small halo).
- (Genius A) Falling props drawn BEHIND the figure that fills the lower frame vanish. Draw them over the figure, bigger (growing toward the camera), with an offset shadow so they read on a light wall.
- (Genius A) A shot with no character (shot 10, the empty wall) was rejected. Every shot needs a face, even a prop beat; here the cat peeks out of the clothes heap and reacts to the bulb with a new drawing.
- Grade fit, two traps (genius 2026-12-09, lead's note):
  - A raised black point (about .28) killed the ginger cat: hold the black point at .05 or below and fit gamma only.
  - A frame brighter than its target median stacked four gamma steps to 15x and turned the whole frame olive-monochrome. Clamp the TOTAL gamma to .45-2.6 (cast_B.grade_params).
  - Keep painted characters below 1.0 before the light pass. A hot warm key (1.26 in red) clips the hue, and the cat goes lemon.
- Masking a premultiplied Plane: `p.a *= m` alone leaves the colour behind, and the cut part shows as a white ghost. Multiply `p.rgb` too, or don't cut at all.
- Props drawn for one figure size don't survive a resize of the figure. To enlarge a finished drawing with its props (shot 26 clones, 52 to 66 px heads), draw at the tuned size and warpAffine the whole plane about its spot.
- Peaks need big figures: the head-room (17) and the clone ring (26) failed with tiny figures from too high or far a camera. The hero should be about 35% of the frame width, and each ending must read at phone size.
- (Genius B) Same drawing_b bug in shots_B: 22 (nod/page), 23 (flicker) and 24 (dart) read only `drawing`. Fixed with cur_drawing() (blend >= .5 means drawing_b) and nod_amount() (depth from the blend ramp). Checked with work/B/verify_parts.py, which pulls frames from the RENDERED parts at each beats swap frame into one sheet. Run that after every re-render, not just the stills sheet.
- (Critic review 2, genius_habits) One room keeps one palette across all artists. I gave the desk room purple walls with violet shadows (dark b -5 to -9), and it read as a different room. The bedroom is A's peach stripe at every time of day, with only the light changing. Shadows stay warm: vignette colour (.12, .08, .05), warm_darks at least .1 tinted (.55, .38, .2), colour strength at most 43 (light-pass saturation .86).
- A held insert still needs life: drifting dust in the light (drawn live per frame), steam off a mug, a blink, a thread swaying a few px (thread baked as its own sprite cut from the finished picture). 86% still frames is a fail.
- A small detail must sit on clean ground, never on a face. A dew drop over a blurred forehead reads as a bead or a third eye. Give it 60+ px of dark glass around it.
- An almond-shaped hole with marks inside it reads as an eye. "Only his nose out" means a round hole with a nose in it.
- The ear pencil crosses the face at profile and close three-quarter angles. Draw the head with pencil=False there (`hero_fig(..., pencil=False)`).
- A curled cat with its face hidden cannot do a slow blink. Turn its face to the lens (view_yaw about 0) and make it big enough that the eyes read.
- A screen-fixed source tag must stay on through every shot of its claim. Call source_tag in each of those shots, not only the first and last.
- (Genius B, Critic review 2 - MOT-B1) Baked full-frame states are DEAD between swaps: 15, 16, 18, 19 and 22 measured 80-99 % fully still (the test: under 0.15 % of a 180x320 copy changing by 12 levels). Breathing of 2-3 px is too slow to count. Measured on the rendered parts: a camera drift of 0.5 px a frame passes, 0.35 does not. Now every B shot has a slow drift inside cam() (DRIFT table, the picture scaled just enough to cover), dust motes in its light, and the beats' blinks / dy / sub-drawings honoured. Check with work/B/measure_parts.py (the Critic's numbers per part) before handing in.
- (Genius B) Read the WHOLE beats entry, not only drawing/blend: per actor dy, blinks, 'eyes.drawing' / 'head.drawing' sub-drawings, smooth channels (win_a.., fly, sweat, lids, feathers) and loops. I had ignored the owl's 30 px drop, the hero blinks, the eye darts and the window channels. An actor the beats move must be a sprite over a plate baked without it.
- (Genius B, MODEL-B1) Using A's Cat class is not enough to be on-model: my views made it a long tabby on stick legs (stand pose seen from the side, view pitch -10 from below) or a faceless lump (view yaw 132 from behind). Keep A's camera habits: view yaw within about +-30, pitch -4..+16, front light (-.25, -.45, .75), night=False, ppu 85-130. 'huge' pupils fill the almond eye and read sleepy: use 'round' to show the iris for "wide awake". Check side by side with A's frame 60.
- (Genius B) 'Half in, half out of the doorway': the near jamb must cut the body. Clip the cat by the jamb line (colour and alpha together) and paint the door casing strip over the cut. The door must be big enough on screen for the cat (camera close on the door).
- (Genius B) Owl from behind: 14 separate fanned feathers read as a turkey tail and two narrow folded wings as feathered trousers. One broad rounded wing (scalloped trailing edge, bars along it, only 4 finger slots at the tip); folded wings as two broad overlapping shields with the tips crossing over the tail; the head turned over the shoulder so the round facial disc and both eyes face us.
- (Genius B, LOOK-B1) Night shots baked at median 32-36 rendered at brightness 13-24 (reference 48-65). Night stays night through the light, not the exposure: bake median 44-50, rooms x2.6-3.2, warm practicals strong, and the lower 40 % filled (quilt stripes, things lying on the duvet, light pools, figures below the caption band). Measure the GRADED frame (work/B/stills.py prints V), never the ungraded sheet.
- (Genius A, Critic review 2) BLOCKER: shot 12's beats camera tilted by pan_y 0 -> 160 px. That slid the set off the 50 px bleed and left a pure-black band about 105 px tall at the top. Over-scan every tilt or pan, or turn the move into a scale about the frame edge it reveals from (1.1 -> 1.0 about the bottom), which can never show an edge. Run a black-rows scan on every rendered part before reporting (work/scanA.py).
- (Genius A) A dark foreground that the grade crushes to 0 (shot 9's floor under the bed) also counts as black rows. Keep near-black areas at 30+ in the paint, not 14.
- (Genius A) GAG "the clean patch shaped like him": a 20 px halo does not read on a phone. The bare-floor outline needs 80+ px all round, and must show FLOORBOARDS painted into the patch, not whatever furniture the room picture has underneath.
- (Genius A) A prop gag (the cat pushing the pen) needs the prop big (260 px long) and the paw ON it: draw the prop under the paw and place it at the paw's screen point.
- (Genius A) Idle life: measure the share of fully still frames per part. Shot 9 was 66% still: breath alone at 2-3 px is lost in the encode when the camera is locked. Add a slow push-in (3-4%) when the beats camera holds still.
- (Genius B) A dark, low-contrast plate (the night block, 19) stayed 85-92 % "still" even with a 0.5-0.6 px/frame drift: the drift only changes pixels at high-contrast edges. It needs things that really move: four bats flitting across the moonlit sky took it to 1.4 %. Measure every re-rendered part; a near miss (0.10 % against 0.15 %) is still a fail.
- (Genius B) B.kept caches key on source and deps, NOT on a module constant such as S26_MED: changing the median did nothing until v was bumped. Bump v whenever a bake's parameters change.
- (Crow B) cast_B.grade_params measures a FAKE L* (sRGB treated as linear), so the median target is not a real L*. Bright snow or pale-wall frames at median 40-60 pinned the gamma at the 2.6 clamp: the whites went drab grey and the black crow was crushed into one flat silhouette (flat gate 9-15 %). Read the printed (black, gamma) of every preview: aim for gamma 1.0-1.6. Snow / pale walls need median 74-86, autumn yard 72, night 50-56.
- (Crow B) warm_darks k .5 turned the black crow brown. Keep warm=.2 when the hero is black.
- (Crow B) A backlit black bird (light z < 0, the sun behind the subject) is a silhouette with a rim and no face. Light the crow from the front side (L about (.45, -.55, .55)) and keep the rim direction rd toward the sun. The sheen then reads, and so do the eye and the beak.
- (Crow B) From behind the post the crow's head must be turned into profile toward its target (head_yaw +55..70 for a door to screen right) so the eye and the beak show. "Face in every shot" holds even in over-the-shoulder views.
- (Crow B) Eased beats rows (a reset, a gust, a tilt, a "pulls tighter") must be drawn by the blend, not cut at .5: bake 4-8 in-between drawings (ladder() in shots_B) and step through them, or cross-dissolve neighbours when the change is only feathers (the gust) or a tilt (29). Overshoot blends (1.04-1.06) are a small scale pop about the feet.
- (Crow B) A yard rendered from a 3D layout reads flat (one lawn colour, flat gate 7-9 %). Add the long shadows of the fence and the post toward the lens (low sun behind the house), two mottles and a darker near ground. yard_dress() in shots_B does this.
- (Crow B) depthlight wood_grain crashes on a post or rail thinner than about 20 px (the knot's random range goes negative). Keep far posts >= 22 px and rails >= 24 px, or skip the knot.
- (Crow C) skia's toarray() on this Linux build returns BGRA: [..., :3] is already BGR for cv2.imwrite. My first previews had red and blue swapped and I nearly "fixed" the palette. Check one known colour before judging any preview.
- (Crow C) A memoised background Plane that a build paints over (a lamp pool multiplied in place) STACKS on every state, so each later state is darker. _memo must return a deep copy.
- (Crow C) Snow pictures fitted to a median pinned the gamma at the clamp (b .18, gamma 3.2 -> 2.6): flat grey snow and a dead-black crow with no sheen or closed eye. For very bright snow bakes, set a fixed grade (black .03, gamma ~1.45: cutil_C.step_states(fixed=...)) and read the printed prm of every preview.
- (Crow C) A dead bird seen from straight above in plain profile reads as a perched or flying bird, and a fanned loose wing reads as flight. What read as dead: the profile mirrored so the belly and the curled feet face up, the head dropped (head_pitch 45), the closed eye drawn as a pale lid seam on a dark-grey lid (the model's closed eye vanishes on the black), a dent and contact shadow in the snow.
- (Crow C) Two curved grooves side by side on a box top read as a FACE (closed eyes or brows). Worn grip marks are two slots leaning the same way.
- (Crow C) A figure "sitting on the post" drawn chest-up and upright floats. Draw him upright with the coat hem on the post cap, then rotate the whole plane about the seat to lean him toward what he stares at.
- (Crow C) Night kitchen shots at median 33 still read as daytime rooms (mean V 120-140), because the wall is lit evenly. Night needs darkness on the far walls (a lamp-pool multiply), the black window, and a warm lamp, not a lower exposure.

## Crow resentment, Artist A (cast owner + shots 1-12), 2026-12-10
- (Crow A) The genius Cam maps world +x to screen LEFT when looking +z. A yard laid out "x east" came out mirrored (the post on the wrong side). Fix the camera (YCam: r negated), not the layout, and check one known landmark on the first render.
- (Crow A) A crow seen from behind with its head turned TOWARD what it watches shows the back of its head: no eye, no beak, a black egg. Put the camera on the side the head turns to (behind-RIGHT when it looks right) so the turned head shows its profile, eye and beak.
- (Crow A) One fixed grade fitted to median 36 turns a frame that is mostly black crow BROWN (the fit lifts the black). For an extreme close-up of the crow use median ~24, and kill the haze band and most of the sun glow.
- (Crow A) The sun's core glow paints over the figures unless the light pass gets an occluder: Shot(..., occl="ref") = the union alpha of the reference figures (blurred), kept on disk.
- (Crow A) A crow_cam with a short lens (f / ppu under ~3 crow units) puts the lens INSIDE the bird: you see its back and a beak pointing up. Low "feet huge" shots: f 1500, ppu ~235, anchor at the feet.
- (Crow A) coat_arm stopped the sleeve at 84 % of the path: on a long arm (a throw) the ball hand floated past the cuff. The sleeve now ends one hand radius short of the hand. A raised throwing arm bent toward the head hides behind it: bend it AWAY from the head (positive), hand beside the cap, not behind it.
- (Crow A) A boy's head pitched negative (down) hides the eyes under the cap brim; "looking up at the lens from below" is pitch POSITIVE.
- (Crow A) Species on one rig: colour dict + head-frame strokes for markings worked (jay, sparrow). Wide 3-point strokes read as stickers (rectangles); patches need taper (.4-.5) and a blur, and the crow's brow ridge must be skipped on other species (it read as a grey box).
- (Crow A) Leaves on the lawn close to the lens are drawn as ovals with a centre line and read as coffee beans. Still weak; keep the near lawn blurred or out of frame.
- (Crow A, lead gate) The warm light pass + warm_darks + the median fit turned every crow brown-olive, though the cast sheet was blue-black. `restore` (saturation) alone does not bring it back: mix the painted colours under the SAME fixed tone curve (no light pass, no warm darks) back in inside the crow's mask (shots_A Shot(..., keep=dict(crow=.7))). Compare the crow in a finished frame against the cast sheet every time.
- (Crow A, lead gate) "Over the shoulder to the boy" with the boy as a 70 px full figure is a tiny bean. Keep him >= 25 % of the frame width with a readable face, even in a deep shot: bring him closer, not the camera.
- (Crow A, lead gate) A shot that ends on an empty doorway or the back of a head has no face. Restage so a face stays in frame (the crow landing on the porch post, locked on to the door; the bolting boy three-quarter rear with cheek and one eye).
- (Crow A, lead gate) Clouds from cloud2 with a light rim and no blur read as white-outlined stickers in an overcast sky: rim_k 0, blur the cloud plane ~5 px, and keep lit close to base. Don't leave the lower third an empty dark band: aim the camera so the house wall (windows, door) fills it.
- (Crow A, lead gate) A dive keyed as t^2 (gravity) shown as a scale grows the bird from nothing: map back to time (sqrt) and ease, and start it at >= 12 % of the frame width so it reads as a crow at once.
- (Crow A, lead gate) The lead read a white feather held in a sparrow's beak as "a long white tusk beak". A prop in a beak must read as its own object (a vane with rachis and barbs, hanging, not continuing the beak line).
- (Crow B, lead gate 1) "Face in every shot" also means SIZE: a crow at 5-12 % of the frame width is a speck. Each shot needs the crow at 25-35 %+ with its eye readable. Keep the wide context with a lower, closer camera that has the house beyond, not a high far one. On a post seen from the path, turn the BODY (Crow.paint M heading about 75) so the crow sits in profile toward the door. Turning only the head of a back view left it faceless.
- (Crow B) After the grade, mix the crow's painted colours back inside its mask at about .75 (A's `keep`; cast_B.bake now adds it for any plane named "crow"). The sheen and the blue-black then survive a grade fitted to a bright yard. Add eye_light() (a catchlight plus a warm brow rim) to every big puffed or backlit crow so the eye reads inside the black.
- (Crow B) A night yard (A's winter_night lawn) fails the flat gate on its own (5.5-6.8 %): dark values quantise into one big region. Give night snow a stronger mottle (x1.7) and soft wind ridges (a blue trough under a lit crest).
- (Crow B) A knocked-off snow cap moved as one sprite reads as a white wedge. Break it into falling clumps and powder (live circles with gravity), or drop it.
- (Crow B) Birds at a feeder or a nest box must be about 20 % of the frame width to read on a phone (sparrow ppu 56-66, jay 56). Push in on the box and fill the lower frame with near detail (snowy shrub, a window gap onto the yard), never an empty haze.
- (Crow C, lead gate) Snow painted as one pale colour with a few blurred ripples is "blank paper" and fails the 4 % flat gate by 17-39 %. Snow with form (shots_C3.snow_top / ridges / snow_dress): a far-to-near grade; wind ridges that are each a form (a lit face toward the low sun, a warm dawn line on the crest, a cold-blue lee that is crisp at the crest and fades down-frame); mottle in three octaves (big soft, mid, small); soft old dents; a two-part contact shadow (a wide pool and a tight dark core) under anything lying in it. A ridge's lee must fade out at both ends, or the ridges read as stacked shelves.
- (Crow C, lead gate) An empty sky or a smooth Yard wall is often the biggest flat region once the snow is fixed (3.6-6 %). Give the sky its own mottle (masked to 1 - occl) and measure again; check the gate on the full-size frame, not the half-size preview.
- (Crow C, lead gate) "The crow on its post at dawn" as a 150 px speck under a high camera has no subject. The subject picture: camera level with the post top, crow 40-45 % of the frame width, three-quarter front with the head DROPPED (head_pitch +14; negative lifts the beak) and eyes 'half', the low sun just behind its shoulder for a thin gold rim, the house small at the side. Paint the post cap yourself under it and skip the Yard post, fence and oak (the oak's twigs behind its shoulder read as a crest).
- (Crow C, lead gate) A family "in the window" from the stake-out camera is 130 px of window with 15 px heads. Push in from the same eye with a long lens (f ~4400) until the glass is ~50 % of the width, and paint the room as its own picture (wall, lamp, people chest-up at heads r 140-160 in a 1080-wide room) warped into the glass quad with a perspective transform; keep the transom ABOVE the heads and the mullion between two people.
- (Crow C, lead gate) The warm window glow over a large slate-blue night wall turned it lavender (a* +5..+7). Take some red out of the night yard before the light pass (rgb x (.86, 1, .98)) and check a* of the wall in the finished frame.
- (Crow C, lead gate) The moral's key figure must be BIG and whole: the holder on the post at head r 166 (body ~42 % of the width), seated on a painted cap with thighs foreshortened over the front edge and shins hanging, arms wrapped round himself with dark gloves (white ball hands read as two extra heads), snow on his tops as a thin crust along the alpha's upper edges (not floating discs).
- (Crow C, lead gate) An extreme close-up face left paper white (24 % flat). A big ball face needs: an ambient tone, a core shadow on the side away from the light, a warm lift where the light lands, and the window's warm rim only on the outer edge of the ball (find the skin by colour, fill its holes, mask by radius, so the rim does not run under the hat brim or round the eyes).

## Cover: crow_resentment (video/crow_resentment/build/cover.py, 2026-12-10, Artist A)
- **`doodle.face('ariblk.ttf')` already returns a skia Typeface**, not a path: pass it straight to skia.Font. Do not wrap it in MakeFromFile, and do not copy the C:/Windows path from the genius cover.
- **A Crow with frost > .3 turns its gold rim silver.** Over a warm background that reads as a white halo round the whole bird. On a gold-rim cover, set `cr.frost = .28` after building a `frost_thin` crow: a few specks, and the rim stays gold.
- **The kit's `snow_cap` pad reads as a white beret at cover size.** It looks the same at .15 as at .6. For "snow-capped", lay a snow ridge along the top edge of the back instead. Find that edge from the crow plane's own alpha, below the eye line, so the head and crest stay black.
- **A figure seen through a window must be cut to the glass** (multiply its plane's rgb and alpha by the opening's mask). Otherwise its body runs down past the sill onto the wall.
- **A held prop at the sill line disappears behind the sill.** Lift the hand about half a head above it.
- **An empty snow lawn in the lower half reads as dead space.** A fence running back from the hero's post, with snow-topped pickets that shrink toward the left, fills it. It adds the far depth, its lines lead to the crow, and it leaves the bottom-left corner as background.
- (Crow B, Critic B-1) The colour mix-back (`keep`) used the crow's whole alpha, so the crow's feet were pasted back OVER the snow drift painted in front of it, and the drift became a see-through grey dome. Mix back only where the crow is seen: crow.a x (1 - every layer drawn after it). cast_B.bake now does this.
- (Crow B, Critic B-2) A time-lapse day/night cycle on a 2 s beat is a strobe: three near-black dips in 0.6 s is a photosensitivity fault. Keep the night at 65 % or more of the day brightness (mean grey >= 80), and let the warm window carry "night".
- (Crow B, Critic B-3) A rule of three needs a step you can see at 270x480: snow caps of 38 / 66 / 100 px read; 15 / 40 / 70 px did not (22 and 23 looked like the same frame).
- (Crow B, Critic B-4) A prop knocked off at a pose swap must start from where the head IS in the new drawing (the lock-on head sits 200 px higher). Starting from the old crown put the snow on the chest.

## crow_resentment critic v1, Artist A fixes (shots 1, 2, 3, 10, 11; 2026-12-10)
- **A-1, the bobble came off the hat in a swap.** `bobble_dx/dy` of half a head radius made the bobble "fly" 40 px off the crown. A held drawing is not a motion blur: keep the bobble within about 5 px of its seat.
- **A-2, the stone was invisible.**
  - A layer is kept as a sprite cut to the frame. A prop drawn at x 0 with its smear off the left edge lost its smear and half the stone.
  - Draw moving props INSIDE the frame and move them with dx.
  - A thrown stone needs about 100 px of stone, a dark streak (it reads against a bright sky) and speed lines. Check it at 270x480.
- **A-3, Crow `head_pitch` + is beak DOWN.**
  - From a camera behind the bird (view_yaw -150), a pitched-down head hides the beak behind the skull.
  - Turn the head toward profile as well (head_yaw -90 with pitch 52) so the beak shows pointing down at the thing.
- **A-5, a dive seen as a speck carries nothing.** On the stressed word, the hero must be at least 25 % of the frame width, with its target in shot. Here that is the underside of the boy's umbrella and his cap along the bottom, kept clear of the caption band.
  - An upward view of a house front read as "unclear geometry": use the sky alone.
- **A-6, an attack needs contact on screen.**
  - The crow's toes hook the cap's bobble and carry the cap 10 frames before letting go, away from the boy's head.
  - The cap layer drawn with `bobble_cap(on_head=False)` has NO bobble: add `G.bobble` yourself.
  - A bird that perches beside its victim before the door slams reads as "nothing happened": land it after the slam.
- **A-7: a prop's resting place must be checked against the caption band (y 1290-1440)** at its resting scale, not only at its centre.
- (crow_resentment, critic B-2 follow-up) Fit an anti-strobe night lift in LINEAR luminance, not sRGB grey: the flash tool counts
  swings of >= 0.10 linear. A sRGB night at mean grey 90 against a day at 122 still swung 0.13 linear and counted 3 flashes; the night
  had to come up to about grey 104 (gamma-lifted plates, the crow lifted only by g**.5 so he keeps his blue-black). The sky blocks still
  swing (sun glow vs night sky), so a fast day/night cycle is at the block limit by nature: say so, or ask the Director for a slower cycle.
- Check the caption-band clearance on the FEET, not the body: shot 21's feet touched y 1285 when the body looked clear. Leave a 25 px+ margin.
- (Crow C, critic v1) A contact shadow drawn as an ellipse offset 60 px down-frame makes a body lying in snow HOVER. Take the shadow from the body's own alpha (shift a few px away from the light, a tight dilated core plus a wide soft pool) so it touches the underside everywhere (shots_C3.contact_of).
- (Crow C, critic v1) A ball hand resting on a table needs its sleeve from the shoulder in the same plane; one arm drawn and the other hand alone reads as a floating hand (user rule). Check every hand for its arm.
- (Crow C, critic v1) A reflection in an eye must be masked to that iris (the dark below the lid line, eroded) and sized to it; otherwise it reads as a little man standing on the eye.
- (Crow C, critic v1) Crossfading two head turns (yaw +26 to -28) shows two faces at once. Swap whole drawings through a real in-between (head facing up) instead, and ink the head's whole outline from its alpha so a white face never melts into a white pillow.
- (Crow C, critic v1) "The wound is old" framed over a radiator put the eye on the radiator. The subject leads: him chest-up and big behind the sill, the dusty stone big in front, the lower frame plain cupboard doors in shadow (form, not a second subject).
- (Crow C, critic v1) The human half's flat gate failures were all the same three things: paper-white faces (face_form), plain coats (coat_falloff: a core shadow away from the light, darkening downward, a warm lift on the lit shoulder) and bare tables or walls (planks, the lamp falling off, the family's things on the table, a framed drawing on the dark side of the wall).
- (Crow C, critic v1) Gate the rendered part, not only the preview still. Shot 34 measured 2.84% in preview but 4.59% at f3259 in the render: the move and the bloom spread the lower snow into one even field. When a change adds a tight shadow or lowers the bloom, run `gate.py part:F` on several frames of the rendered shot. Lower snow needs its own mottle pass, weighted toward the bottom of the frame (snow_mottle with a y ramp).

## fish_market, Artist B (shots 5-15, 30; 2026-12-10)
- **Bright pale sets (pink perfume shop, pale office) wash grey under the median-fit grade:** the fit pins gamma at its limit (2.6). Give such shots a FIXED grade (`bake(..., fixed=(black, gamma))`, here .03 with gamma 1.1-1.25) and check the black point stays <= .05.
- **Lean a figure about its own head point**, not a far pivot: a far pivot swings the whole body off frame.
- **A wide pan (2.4x) needs no wide canvas.** The kit uses module-level W everywhere, so do not monkeypatch it. Bake three ordinary panels at ox 0 / 756 / 1512, each drawing the world shifted by -ox, lay them side by side per frame (later panel over earlier), and put each panel's left edge inside a FLAT pillar; draw anything crossing a seam (the table band) in world coordinates with no random texture; no vignette in the panel light. The seams were invisible at the first try (fish shot 15).
- **Motion blur on a fast pan:** draw the panels at n taps across the blur width with alpha 1/(i+1); 5 taps over 50 px strobed into copies, use about 3 + blur/5 taps (max 11).
- **A curly-haired hero head near the frame edge crashed A's hair code:** draw him centred and shift the finished plane (shift_plane), or ask A.
- **A seen-from-high table hidden under the sitters reads as people floating on a tiled floor:** move the table so its rim shows between the back row and the near figure.
- **A scarf (scarf_roll) on a head pitched down covers the mouth:** seat it lower (hy + .28 r) when the face has to read.

## fish_market, Artist A (cast owner + shots 1-4, 24; 2026-12-10)
- **A peakless paper cap on a ball head reads as a skullcap (or an X bowtie from the side).** A fishmonger's cap needs a peak: draw it as a white flat_cap.
- **Hands that hold a titled prop must never cover the title.** Run the sleeves UNDER the book, draw the book, then put lone ball hands (`G.ball`) back on its lower corners or side edges. Check the first and last letters ("M", "N") are clear.
- **Tube sleeves at w = 1.15 x the hand radius read as boxy blocks** on chest-up figures. The default is now 1.0 (fish_cast.sleeve), which changes every artist's arms.
- **A function parameter that shadows a kit function** (person(..., head=True) next to head()) fails as "'bool' object is not callable". Keep an alias (`ball_head = head`) and call the alias.
- **A peopled edge needs the head, not the apron alone.** The fishmonger cut down to an apron at the frame edge read as a teal jug. Show his smiling head cut by the edge, with the arm from his real shoulder anchor (`G._anchors`).
- **Two fish on the same row facing each other read as kissing.** A display lays fish in rows with the heads all one way.
- **A high view from the stairs foreshortens the body:** a big head, a short torso (bottom ~2.5 r), short thighs and the shoes. A full-length torso standing on the rug reads as a bust on the floor. Add the near banister, blurred, so the "from the stairs" view reads.
- **Night ice drawn with the day ice's contrast is a harsh mosaic.** Give it its own plane: lower contrast (lit and shade close together) and a ~2 px blur. Drop the small heaped-ice strip at night.
- **Beats `drop` (and the saw `cyc` loop) were evaluated as steps in shot 3** (0.0 mid-flight, then 1). For a flight keyed linear between two keys, check the value at the middle frame. If it steps, draw the flight from the key frames themselves.
- **The payoff (24) is staged big from frame one:** the cover at 420 px wide (title cap ~64 px) dead centre, both faces clear above it, and the bench top as a lit foreground running out of the frame, so nothing below the band is blank.
- **fish_cast.py's whole-file hash is part of every Keeper key** (Keeper.lib = _filehash(fish_cast.py, depthlight.py)), so even a docstring edit in the cast file throws away every kept picture for A, B and C. Batch cast edits and log them in one edit, never while others are rendering.

## fish_market, Artist C (shots 16-23, 25-29, 31; 2026-12-10)
- **(Fish C) One room = one palette, even when your own set is "nearly ready".** I had painted my own workshop (vertical boards, pegboard, drawers) before A's ray-cast room landed; A's is brown BRICK with an island bench. Two different rooms for one place would have cut badly against 24 and 30. Once WORKSHOP_READY is true, throw the stand-in away and render the owner's room for every camera (cache it per camera; key the cache on the owner's file hash).
- **(Fish C) A ray-cast room plate gives you occlusion for free:** keep its depth; the part of the plate nearer than a figure (the bench top in front of a seated builder) is cut out by `depth < t` and laid OVER that figure; the figure's forearms and tools go on a plane after it. No hand-drawn cut lines.
- **(Fish C) Real camera framing and cartoon framing disagree.** Cartoon heads sized to the shot list are ~2.5x life size, so place people in SCREEN space at the shot list's x/y/size and use the 3D room only for the background, the lamps (project WS_LAMPS for the glows) and depth cuts. To put a wall feature (the whiteboard) high in the frame without tilting the camera into the ceiling, move the principal point (cy=430-470).
- **(Fish C) Faces seen from above:** rotating a whole drawn figure 180 to make it "lean in from the far side" turns the FACE upside down (beard over eyes). Draw the face upright, tipped down (pitch 30-45), with the shoulders drawn separately BEHIND and above the head (head=False, offset up 1.5 r), and clip the head drawing to a disc so the garment's buttons and drawstrings below it do not leak.
- **(Fish C) A body that ends in the frame reads as a sack / sleeping bag.** Chest-up figures need `bottom` large enough to leave the frame (bottom >= (1920 - hy) / r + .5).
- **(Fish C) A near-edge partner drawn with her head turned away (yaw ~120-130) is a blurred white egg.** Turn her to ~70-100 so the cheek, ear and eye line show; or draw the shoulder only (head=False).
- **(Fish C) A reach that ends beside where the hand already was is invisible.** Put the target (the pencil) 150+ px from the clutching hand before drawing the eased steps.
- **(Fish C) A "plain" notebook from the owner's model (view='back') still ghosted MY 5-YEAR PLAN through:** for the newcomer's own book I paint a plain kraft cover with the elastic, so the title stays the only readable text.
- **(lead note, B gate) A torso whose width rises to full in the first third and then stays flat reads as a mustard pillar,** with square-ended sleeves as epaulettes. Give the torso a measured silhouette in head radii (neck .5, rounded shoulders 1.1-1.28, chest, waist ~.92, soft hem), make the sleeve ONE shape with a round shoulder cap seated a little below the shoulder line, and bunch the hood at the neck.
- **Mask crops `x0 = xs.min() - 3` go negative at the frame edge** and slice to an empty mask (the crash surfaces far away, in D.dome). Clamp every crop start at 0.
- **A full-width ink line (the counter rail's bottom edge) stacked on a multiplied shadow band scans as a black row.** Start the shadow below the ink and put a pale grout or highlight line under it.
- **Garment details (buttons) must stop at the hem** (`bottom`), or they float below a chest-up torso.
- **(Fish C, sent back v1)** Sizes from the 3D room made everyone small: the hero at r 160-170 showed 6+ head radii of body and read as a long mustard tube. Chest-up in 1080x1920 means r 200-265 for the lead (35-60 % of the width) with the head centre at y 680-860, and `bottom = (1990 - hy) / r` so the body always leaves the frame.
- **(Fish C, sent back v1)** A beat the beats file keys (17's `slide`) must be DRAWN: I read the channel and then ignored it. Grep each shot's channels in motion_notes and give every one a picture.
- **(Fish C, sent back v1)** A reaction swap on a small face (17 brows up) is invisible. Change the whole head: lift it (pitch 38 -> 12), wide eyes, o mouth, a hand coming in.
- **(Fish C, sent back v1)** Marking a board above him: the face three-quarter TO the camera (yaw -18, pitch -16) and the arm up past the far side of the head. Tipping the face up to the board (pitch -36) and lifting the arm across it hides the face.
- **(Fish C, sent back v1)** Straight top-down on four seated people shows crowns. A high three-quarter from the bench end (eye 2.45 m, 1.5 m below in front) shows the far faces tipped down and lets the near pair stand at the frame edges in three-quarter.
- **(Fish C, sent back v1)** A projected lamp glow that lands on a face washes it out. Move the glow above the head (y < hy - 2.2 r) and drop its hot core (wsL(face=...)).
- **(Fish C, sent back v1)** Arms with bend .1-.2 read as stiff straight tubes. Use .35-.45 for any arm reaching forward or onto a table.
- (fish B, lead gate v1) **Chest-up means the frame bottom at mid-chest, not a smaller body.** Hero heads at r 230-245 with hy 950-1000 and bottom 4.6-5: the long mustard tube with its pocket went away. Where a desk or table is in shot, set its edge about 1.2 r below the head centre so it cuts him at mid-chest (office_high_set(desk_y=...)).
- (fish B, lead gate v1) **Background people at the edges need 3/4 faces** (yaw about 50 toward the hero, the head no more than 20% cut). A blur of 6 on them turns them into white blobs; keep it near 1.5.
- (fish B, lead gate v1) **A black uniform from the cast is one flat field.** Run cloth_model(p, L) on the person's plane after drawing it: it lifts the light side, adds long soft folds and a rim light on the dark paint only. It took shot 6 from 4.9% to 3.4%.
- (fish B, lead gate v1) **What failed the flat gate here was the large empty planes:** a pink wall (wallpaper() lattice plus a falloff into the corner), bright office glass (venetian blinds), rain glass (the street across, through blur_out), the road (speckle, a drain, a manhole, leaves) and a table front (plank joints, knots, falloff, umbrellas and a bag). Measure every shot's swap frames on the rendered part.
- (fish B, lead gate v1) **A hero who leads holds the notebook below the caption band** (centre about hy + 700-790 with r 215-236), or above y 1290 when a desk is in shot.
- (fish B, lead gate v1) **The cheek-on-hand pose covers the mouth when the head is turned toward the hand.** For a sigh face, put the hand out at the cheek edge (hx + .9 r).
- (fish B, sheet check v2) **A "closed" beat with the arms crossed is no reason to turn the head away.** At yaw 70 the curly hero was hair with one eye. Keep yaw at 30 or less, so both eyes, the mouth and the crossed arms all read.
- (fish B, sheet check v2) **Over the shoulder means about a third of the head inside the frame, with cheek, eye and brow** (head centre around x 240 at r 230), not a sliver on the edge.
- (fish B, sheet check v2) **Key the bake cache on the cast file's hash as well as the shot's functions.** Before this, A's sleeve fix would never have reached my baked parts. bake_shot now passes cast=sha1(fish_cast.py).

## Cover: fish_market (video/fish_market/build/cover.py, 2026-12-10)
- **A side figure's raised arm passes BEHIND the big centre hero** and leaves a floating ball hand on a fish. On a crowded cover, do not raise the side figure's arm toward the hero: hang the prop (a fish on a string and hook from the rail) and let the side figure just act with the face.
- **A chest-up hero with nothing in front of him reads as a mustard pillar below the title.** Run a foreground edge (counter lip / bench plank) across the bottom just under the title, split like the back; it cuts him at the chest and keeps the bottom-left corner calm for the view count.
- **Bench shavings drawn as small ticks or loops read as birds or footprints** at cover size. Leave them out on a cover.
- Split covers: one light pass and ONE grade over the whole picture; the two rooms get their colour from the painting (cold palette left, A's lamp-lit plate right) and the hero gets a warm rim on one side and a cold rim on the other (`D.silhouette_rim` twice).
- (fish B, critic v1) **Choose drawings by a frame ladder built from swap_frame, not by the live drawing/blend.** In shot 14 the beats eased squint_up's blend back toward 0 over 1407-1424, cur_drawing fell back to the first drawing, and the sunbeam state blinked off for 8 frames. A state that is on stays on until the next swap.
- (fish B, critic v1) **Land the punch drawing on the stressed vowel + 1 (timing.md, words.json), even when the beats key it later.** Override in the shot and say so. Here: closed 617 -> 618, choose 899 -> 900, chose about 1031 -> 1032.
- (fish B, critic v1) **A pan that reveals a punch must hide it until the vowel.** An in_out ease shows the face 15 frames early. Use one accelerating move (t^8) that arrives on the vowel, with a small damped settle, and take the blur from the slower of the two neighbouring frame steps, so the settle frame is sharp.
- (fish B, critic v1) **Bake a planned blink as its own sprite** (eyes closed, cut around the face) and put it on the frames where beats say blink. A plate-only shot never shows a blink. No landing drop on a cut, and no blink on a startled face.
- (fish B, critic v1) **After the builder beat the hero is look="builder" in every shot** (goggles, pencil, rolled sleeves). Give him a hand in front of the chest so the white forearm and its cuff actually read.
- (Fish C, critic v1) **Black point is per channel, not per luma.** The grade's black was <= .05 but the warm dusk plates still left the darkest 0.5% of luma at 33-35 and the darkest 2% brown (R about 60). Measure the darks of every shot on the rendered part: luma p0.5 <= 13 and each channel's p2 < 20. Fix: after the keep-mix, take the per-channel 2nd percentile of the ref state, minus .045, and subtract that same black level from every state in the shot (cutil_C.step_states deep=True). Check with work/C/darks.py.
- (Fish C, critic v1) **"Rolled sleeves" only reads if the forearm is long enough to see.** A hand parked at the shoulder (shot 19's glue gun) hides the cuff, so the sleeve reads as down. Cross the arm over the chest with roll .4 so the white forearm and the cuff show. Check continuity in every shot after the beat that changes the costume.
- (Fish C, critic v1) **Do the hand arithmetic against the band.** A ball hand at hy + 3.1r with r = 205 lands at 1355, right in the caption band. Resting hands go at <= hy + 2.4r (bottom <= 1280) or >= hy + 3.5r (top >= 1460). The same goes for chins and chin-rub hands: lift the whole figure so they sit above 1230. Props laid on a bench (a ruler) go below 1440 too.
- (Fish C, critic v1) **Top-down figure: the shoulders are one shape round the head, level with it,** and the arms come from them, short and foreshortened, to the hands. Never run the arms from the frame edge. Pitch the face to about 26 so the planned mouth still shows from above.
- (Fish C, critic v1) **Land a gesture on the vowel from words.json + 1, not on the beat key.** Shot 20's 'talk' was keyed 6 frames late.
- (Fish C, critic v1) **A planned blink needs its own baked state for each pose it can fall in** (hblink at reach 0, hblink1 at reach 1), keyed by frame (3 frames from the beat), or it never renders.
- **(critic v1, GRADE-01) A black point of .05 does not make deep blacks when the fitted gamma is below 1** (shot 24: gamma .81 under a lamp glow). The ink came out at luma 37. Bake a smooth TOE into the shot's one grade (shots_A.toe_curve: f(t) = t^(1 + q0 (1-t)^2) under a knee, so f(1) = 1 and f'(1) = 1, with no kink). Give it a FLOOR (luma ~7-9: without one it crushed shots 1 and 4 to 0 and made black rows), and blend the deepest darks to neutral grey (warm ink measured R-heavy). Measure on the RENDERED part outside the band: p0.5 luma <= 13 and the darkest 2% < 20 on every channel.
- **A toe darkens every dark ground, not only the ink:** a navy rug field went to a black stripe. Keep the colour fields you want to keep above the knee.
- **(PAT-01) Check the band at the shot's largest camera scale:** picture y must be <= cy + (1285 - cy) / scale above the band and >= 1440 below it. Props on a bench or display: the slapped fish, the dog's paws, the robot toy.
- **(CONT-01) Rolled sleeves must SHOW:** with a held book the forearms hide behind it and the sleeves read as down. Put the hands on the book's side edges, bow the elbows out, and roll at ~.34 so the white forearm shows beside the cover. Cast switch: hero(sleeves='rolled', roll_at=).
- **(MOT-05) Read the beats' blink in EVERY drawing state** (stt carries it into the kept picture): shot 3 never passed it, so the f225 blink did not render.
- **(CAP-02) A red caption word needs a cool or dark field behind it:** change the place under the band (a blue field across the runner), never the caption colour.

## dog_farmer, Artist C (shots 24-27, 35-51, 2026-12-10)
- (dog C) **On a bright kitchen set the median grade fit is murky** (black .19-.29, gamma ~1.9; flat gate 9.7%). Give bright interiors a FIXED grade (.03, 1.15) through step_states(fixed=...) and keep the per-channel black level (deep=True). At night the median fit went the other way (black .17, gamma .7) and turned the cool boards maroon: night yard shots use a fixed (.03, 1.0).
- (dog C) **Name every drawing state the shot function can pick in every lookup it feeds.** Shot 39 added a blink state 'base_bl' but the steam-height dict still only knew base/squint/heart, and the part failed at the blink frame (KeyError). Use dict.get(key, default) for per-state offsets.
- (dog C) **A chest-up figure with nothing in front of it, at head y ~560, is a tube torso down to the bottom edge.** In the yard there is no table to cut it: give the kneeling or seated figure a lap (the thighs coming toward the camera, cast_C_yard.farmer(kneel=)) and the sitting dog its front legs and paws on the ground (dog_body pose='sit_legs', low=ground y). From behind (an over-the-shoulder view) draw the BACK of the vest, never the front torso with its buttons.
- (dog C) **A specular highlight on a black ball reads as a grey disc,** not as gloss. Give a black coat its gloss with short light fur strokes in two tones (BLK_HI and a cool blue-grey) and a cool bounce low on the body; that also keeps the flat gate under 4% on big black shapes.
- (dog C) **Dark floors fail the flat gate when the straw is drawn before the shadow multiply** (the multiply flattens it to one tone). Multiply the shadow first, then mottle and lay a second layer of straw on top.
- (dog C) **For a bite, the ball hand goes INTO the muzzle:** place the hand at the muzzle's middle (k ~1.15 on the head ball), draw the arm before the head and the muzzle over the hand, then a few small teeth across the hand's edge. A hand at the nose tip only reads as a touch.
- (dog C) **gate.py from fish_market writes its red-mask jpgs into fish_market/work/C.** When using it for another video, call flat_gate() from your own script instead, or delete the jpgs it leaves.
- (dog C) **render.py treats every part as out of date after an edit to ANY build .py** (inputs_mtime). Render by --range per shot group, and warm the kept-picture cache in ONE process first: two workers building the same states at the same time have raced.
- (dog C) **A's Farmyard night_moon plate has the lamp OFF (lamp=0) and its ground goes flat near-black below the figures:** the first A-cast yard drawings failed the flat gate at 22-34%. Pass lamp explicitly (lamp=.8) and paint the floor back in after bg_of: a cool moon wash, a mottle, then 1-2k straw strokes (n 2200, k 1.3 for a wide floor); a flat black sky gets the same wash + mottle. 24 went 22% -> 2.1%, 35 27% -> under 6%.
- (dog C) **An over-the-shoulder from behind the dog or the farmer shows the BACK of a head** (dog yaw 140, farmer yaw -140 = a blank ball). Before staging an OTS, tile 4 yaw/head_yaw pairs on grey in one quick script and pick one that shows an eye and the muzzle/moustache: the dog seated at yaw -150, head_yaw -90 shows his eye and profile while his back is still to camera; the farmer from above needs yaw ~-80, not -140.
- (dog C) **A ball face wider than the frame is one flat white field** (shot 47 ECU at r 600: flat gate 16 %, and far past 35-60 % width). A multiply smudge on the face to break it reads as a bruise. Bring the head to r ~260 (about half the width), give the wall behind real plaster (C.plaster) and an object, and give a big hoodie fold strokes; a mottle alone under the light pass barely shows.
- (dog C) **step_states' cache key does not include `ref`:** changing which drawing the black point is measured on changes nothing until v is bumped. Measure the black point on the LIGHTER drawing when a swap state fails ch p2 by a hair (38 bliss R 20 -> 15).
- (dog C) **A Farmyard camera is a wide set shot; a peak beat needs a chest-up push-in.** The lead sent back 24, 27 and 50 for small full-length figures over 40 % empty floor. Push A's plate in (cv2.warpAffine by z 1.6-1.75 about the subject, the light rig's core/glow/haze points moved by the same matrix: shots_C_yard.zoomed/push), then draw the farmer at r 205-220 with bottom 6+ (the vest runs off) and fill the lower frame with the prop (a tall crate under the bowl with wood grain). For an already-built drawing, warp every plane and mask by the same matrix (push()).
- (dog C) **A bite reads only if the hand is drawn OVER the dog, in the open mouth:** the farmer's arm reaching behind the dog's head hid the hand completely. Draw the farmer, then the dog, then the ball hand on top at the gap between the jaws (about nose + (-.59, +.59) x s for snap at yaw -40, jaw .55), with a soft shadow of the upper teeth on it.
- (dog C) **Check the caption band against the shot camera, every frame, not on one sheet frame:** a row of tiers at y 1130-1210 sat in the band under a 1.0-1.1 push about cy 700-760. work/C/bandtest.py moves each tier's own alpha through scenelib.camera + the drift frame by frame; put foreground rows BELOW the band (y 1650+) where the push only moves them further down.
- (dog C) **Compose for the END of the shot's push, not the drawing:** screen = cy + scale x (y - cy). At scale 1.13 about cy 860 a cap top at y 236 lands at 156 (cut by the safe box) and a hand bottom at 1268 lands at 1312 (in the caption band). Before baking, put the head top >= cy - (cy - 210) / max_scale and every hand, chin and red-word field the same way against 1290.
- (dog C) **A drawing swap read from the beats per frame pops back for one frame when an overshoot key dips under .5** (38 at 3995, 39 at 4070). Latch it: find the first frame in the shot where the swap lands (never earlier than the shot's own landing frame) and hold the new drawing on every frame after (cutil_C.latched). Run work/C/popscan.py (out-and-back detector) before the join.
- (dog C) **A prop that leaves a hand needs its fall baked as positions, not one resting drawing:** shot 27's bone sat on the vest for 57 f then teleported. Bake one state per 2 f of the keyed fall (t^2 from the hand, a small bounce, rest) and pick by frame (BONE27).
- (dog C) **Measure the blacks where the camera shows and the way the critic does:** the darkest 2 % BY LUMA, mean RGB, with the caption band and tag row left out. A maroon floor is the darkest-luma red in a bright kitchen (36: R 35); the per-channel p2 never sees it. Lay a neutral shadow plane over it and take the black point on the camera's visible box (step_states bk_box).

## dog_farmer, Artist A (cast owner; shots 1-6, 16-19, 52, 2026-12-10)
- (dog A) **A chest-up figure "beyond the gate" in a 3D yard must match the yard's own scale.** At r 135 from a low camera inside the run, a standing farmer 2 m behind the fence is a tube body through the ground. Make him kneel at the gate (legs='kneel', ground = where the yard floor is at that depth) so head size, hips and ground agree; open the gate in the render (gate=1) instead of drawing the fence over his arm.
- (dog A) **Fit a named yard camera to the shot's screen points, not by eye:** solve eye/target/f so the lamp and the step land where the shot list puts them (a 6-parameter Nelder-Mead on two projected points). The lamp was moved over the door so one camera can put the lamp straight above the seated farmer (52) and above the kneeling farmer (1).
- (dog A) **A grey moustache on a white ball reads as a lip** when it is pale with a hard ink outline: darken it (mix toward #6a645e), thin its ink (x.45), widen it and droop the ends. Brows at latitude 20 hide under a flat cap's peak: put them at 13.
- (dog A) **A dog drawn at head scale s px/unit is ~4.7 s tall standing:** a 560 px profile head puts the legs off the bottom of the frame. For a big-head shot pick a lying / eating pose, or accept the cut and keep the paws out of the band.
- (dog A) **A side view of an up ear is a spike** unless the ear has depth front-to-back: give the ear base z spread (~.7 head units).
- (dog A) **skia-python saveLayer takes (bounds, paint):** c.saveLayer(None, paint) for an alpha crossfade; a bare Paint argument raises.
- (dog A) **Keeper hashes the layer function's source, not the module constants it reads.** Moving FARM6 = (x, y, r) left the kept picture stale; bump the Keeper version (KP = Keeper(..., "A2")) on every edit of a constant a kept layer reads, or pass the constant through the keep key.
- (dog A) **The yard's run plane (planks, kennel, wire) is a full-frame occluder:** drawn over a dog that stands INSIDE the run it hides him. For a "through the fence" shot draw a local mesh_screen over the dog only and leave the run in the background.
- (dog A) **Fill a dark floor with mottle, never a flat dark ramp:** a smooth ramp to (.07,.07,.11) failed the flat gate at 12%; a two-frequency mottle into a cooler, lighter tone (.12,.12,.19) keeps it dark and passes.

## dog_farmer, Artist B (shots 7-15, 20-23, 28-34, 2026-12-10)
- (dog B) **A very wide Gaussian is the hidden cost of a close camera.** A place's lamp wash blurs with sigma = radius x .45; with the lens 1.3 m from the lamp that is sigma 600 px and one render ran 20+ minutes. Run place renders and bakes inside a `fast_blur()` context (sigma > 48 done on a 1/16-size copy and scaled back): same soft look, 20 s instead of 20 min. Profile with `faulthandler.dump_traceback_later` before guessing.
- (dog B) **A per-shot black level subtracts p2 - offset: a SMALLER offset gives DEEPER blacks.** deep=.12 made darks worse (p0.5 22); deep=.015 gave 8. Default .05 is right for most; go lower only for a grey rain picture with no ink-black area.
- (dog B) **The memory drain lifts the blacks** (edge blur, contrast toward the mean, a grey vignette colour): p0.5 went 10 -> 43. Ease contrast only where luminance is above the toe, vignette into near-black (#141012), and set the black level again after the pass.
- (dog B) **A shared 3D place may not suit an extreme camera.** Under-the-eave and top-down views of A's yard gave degenerate planes (a wall seen edge-on, a horizon above the frame crashing the sky code). Paint the ground yourself for those: `boards()` (planks converging on a vanishing point above the frame, own tone per plank, grain, joints, nails, wet sheen) and `straw_floor(top_down=True)`.
- (dog B) **Chest-up in a far doorway: put the set in front of him.** A full standing figure at 220 px reads as a stick man; with the crate and cloth in front of him at the waist he reads chest-up and the empty hands sit just above the cloth.
- (dog B) **Hands at a dog's neck when the farmer is BEHIND the dog:** find the neck edges from the dog's mask row at the knot height, run upper arm (shoulder -> elbow down his front) and forearm (elbow -> neck edge) behind the dog, then draw only the ball hands over the fur. Arms from the shoulders straight to the knot cross the dog's eyes.
- (dog B) **A foreground knee only cuts a tube torso if it reads as out of focus:** darken it and blur it 7 px; with a patch on it, sharp, it read as a rock.
- (dog B) **Check the paws against the band after scaling a lying dog up:** at s 205 the front paws fell at y 1370. Paws and props move with s; size from the band, not only from the requested head width.
- (dog B) **Big white shapes fail the flat gate too:** the thought bubble needs a warm-to-cool gradient and a little paint texture inside.
- (dog B) **Read A's signatures before writing calls** (`farmer` has no pose=, arms use sh=, faces go through HSPEC + brows=, `bowl(p, x, y, w, el, state, L, rd)`): a positional L into `el` failed only at bake time and the preview silently kept the old still. Check each still's timestamp.
- (dog B) **deep=0 switches the black level OFF** (`if deep:`): shot 12's darks jumped to p0.5 28. For "as deep as possible" pass a tiny positive offset (.005).
- (dog B, critic CHAR-01) **The cast's `chin` pose at a big scale inflates a thin dog's head into a round ball:** the thin_wet body was right but the picture read fed. For the starving shots use the views where the cast shape shows: `lie` at a side or three-quarter view (pointed muzzle, ribs along the flank) and `side` with roll -60 seen from above for the rib ridges and the hip point. Judge "thin" on the silhouette at 270x480, not on the body parameter.
- (dog B, critic GRADE-01) **A mood tint, a warm lamp or a memory vignette colour (#141012) colours the black floor:** the per-channel black level does not fix it (darkest-2% mean R 25 in 12, B 24 in 22). Pull every pixel below a luma knee (.16-.25) toward its own grey (`neutral_darks`), then set the black point again. Measure the way the Critic does: the MEAN RGB of the darkest 2% of pixels by luma on f0+3, mid and f1-3 (work/B/crit.py), not only channel percentiles.
- (dog B, critic MIN-04) **A blink the timing sheet asks for needs its own baked state:** `register(..., blinks=("dog",))` adds a closed-eye state per actor and the ladder switches to it on the blink frames. Check a crop of the frames around it for 3 closed frames.
- (dog B, critic CONT-01) **The cast hides the strip collar behind a lifted chin,** and a mesh in front hides the rest. When a continuity prop must read, draw it yourself in front: a red-check band (cloth_form) along the neck just under the chin, 35-40 px deep, the knot and frayed ends, and fade the mesh off across it. Measure its height in red pixels on the asked frames.
- (dog A) **"Chest-up, body off the bottom" with the head at y 250-560 is a vest tube 8-11 head radii long.** It only works when the head sits low enough that the chest reaches the edge in ~4 r (hy ~ 1920 - 4r). Otherwise give the figure its knees (kneel, ground = hy + 6.2 r) or its legs (stand, ground = hy + 7.6 r). The flat gate finds the tube: the vest is the biggest flat patch.
- (dog A) **A near 3D ground is one smooth tone at the bottom of the frame** (flat gate 5-8%). Lay a screen-space floor grain on ground nearer than ~9 m (ground_depth): posterized blotches in four soft-edged tones, a fine tooth, straw strokes, a little grit. Unposterized noise passes the gate but looks like a photo.
- (dog B, sheet v1) **A dog eating from a bowl seen from above shows only the back of his head.** Turn the head three-quarter toward the lens (head_yaw ~25, head_pitch ~-10), so one open eye and the snout show at the rim. Give the eye a strong catchlight and check it at 270x480. A memory replay of the shot then inherits the face automatically.
- (dog B, sheet v1) **Hands and a carried bundle at the chest drift into the caption band.** Keep their lowest point near y 1230, because the drift scale plus the camera scale push it down by about 50 px. Draw them into their own measuring plane, then run work/B/bandtest.py on every frame (the band rect mapped back through the canvas matrix). A far hand left "out of the way" low at y 1300 was the culprit in shot 31.
- (dog B, sheet v1) **A foreground knee must enter from the frame edge** (under 15% of the width) and needs a rim and a crease. A big dark soft blob in the corner reads as an unexplained shape.
- (dog A, sheet A sent back) **Chest-up means the head is 35-60% of the frame width (r ~190-210) and the vest runs off the bottom edge; never a full-length figure with boots over an empty lower 40%.** In a 3D yard "push the camera in": the same eye and target, focal x k, the picture scaled about a screen point (zcam: f' = k f, c' = Z + k (c - Z)), choose Z so the step / lamp / run sit above his shoulder; then bring the dog and props up to his scale so they overlap him (the shot-19 framing is the model). bottom = (1990 - hy) / r with hy ~ 1040-1080 keeps the face above the caption band.
- (dog A) **A bite reads only when the jaw is clamped ON the hand:** jaw ~.3 (not .6), the ball hand (r ~ .37 x the dog's head scale) drawn between the jaws so the upper muzzle covers its top, then a separate layer of a few big teeth (r x .3 long) over the ball's top and bottom edges, each with a small dent under the tip. Wide-open jaws around a ball read as "holding a ball".
- (dog A) **A bite mark is one curved row of small dark-red dents with the two deeper canine marks at its ends.** Two facing arcs read as a dashed ring (a diagram); an arc with two dots under it reads as a smiley face.
- (dog A) **A hand insert needs the sleeve to the wrist and the big ball overlapping the cuff:** run the sleeve to a smaller hand inside the big one, then draw the big ball over it. A bare white forearm under a ball reads as a microphone.
- (dog A) **The Shot cache must hash the module constants too** (consts_key(): every UPPER-CASE tuple/dict/number in the module). Without it, moving a camera or a figure constant leaves the kept bg and layers stale, and a duplicate constant further down the file silently overrides the new one (grep ^NAME before trusting a placement).
- (dog A) **A dog's black coat at head scale > ~100 px is one flat tone after the toe:** lay short fur strokes in two tones (a blue-grey highlight and a cool mid) over the black only (mask: alpha > .95 and luminance < .25, eroded), alpha .55-.85, about one per 380 px of coat; faint strokes vanish under the grade.

## Cover: dog_farmer (video/dog_farmer/build/cover.py, 2026-12-11)
- **The shots' toe (.42, 5.0) crushes a night cover.** Every value under about .15 went to the floor (L* 2-6), so the dark near floor was one flat region (flat gate 5-9 %) however much straw was painted. On a cover with a dark lower third, use a mild toe (.2, 1.5, .02): darks still came out at p0.5 2.5 and ch p2 [5, 3, 2], gate 2.65 %.
- **The cast's snarl does not bare the teeth.** mouth='snarl' with jaw 0 cracks one tooth; with jaw > 0 the open mouth reads as barking. Bared teeth = a lifted lip line above the cast's lip, a pink gum band, a dark slit, upper teeth with two long canines and a short lower row. Take the lip and jaw lines from the Dog's own frame (d.lpt, d.S, d.facing), then lay the teeth in SCREEN space along them (resample by arc length). Teeth built per-point in 3D came out as a jumble. Put the nose back afterwards (copy the plane's pixels in a nose mask first), because the lifted lip runs under it.
- **coat_sheen at full density reads as scribble on a dog head at s 200+.** Give the black coat broad form light instead (the lamp's warm sheen falling off across the head and neck, a faint cool top, darker toward the belly) plus coat_sheen at dens .3. The coat stays black and the gate passes.
- **Bite marks, again:** an even shallow row of dents reads as a baseball seam, and big end dots plus a blood drop under the arc read as a little face. A tight arch of short slits, each pointing into the arch, on a pink swelling, reads as punctures.
- Write the 270x480 check to build/out/ (gitignored), so the commit holds only cover.py and cover.png.
- (dog A, critic CHAR-02 / CAP-01) **The cast's `eat` pose drops the head below the chest: at a three-quarter or profile view it reads as a second head coming out of the chest, with the collar left on the back.** For a dog eating from a floor bowl use the lying `chin` pose behind the bowl (head over the rim, collar at the neck, as in shot 52); check the collar centre is within one head-width (about 1.9 x the head scale) of the chin using dog()'s own `collar` and `chin` anchors before baking.
- (dog A) **Every eating or lick gag: the face above y 1250 and the bowl's lowest pixel above 1290 for the whole gag,** and no hand between the camera and the dog's face. Move the bowl, not the caption.
- (dog A) **A "stern" farmer is often the upper-lid line, not the brows:** HSPEC lid defaults to .1, which draws a dark slanted wedge over each eye that reads as a frown after the grade. For a kind held face set lid=0.0.
- (dog A) **A long chest-up vest is the frame's biggest flat patch:** cross it with the other arm (a hand to the chest in shock) rather than shrinking the figure.

## old_mountain, Artist B (shots 13-25, 27-37; 2026-12-11)
- **A mood string the cast does not know falls back silently.** `brows="shot_up"` is not in A's long_brows table (calm/sad/up/lifted/angry/joy), so shot 36's "brows shot up" drew calm brows with no error. Grep the cast's mood dict before passing any string; the big brow hit is `lifted`.
- **The beats carry more than drawings:** shot `light` channels (grey, dusk, sweep, flood, tier, dim, strip), per-actor `mouth` lip-sync tracks, and brow ramps inside the keys. Hard-coding a crossfade at the shot-list frame missed shot 19's 20 f day-night-day sweep (spread over the whole shot) and shot 24's dim step by 6 f. Read every channel with one interpolator (light_val) and a mouth reader (mouth_at); drive crossfades from them.
- **Lip-sync on a baked figure = one baked state per (pose, mouth, blink) the frames actually use.** Scan the shot's frames once at registration and bake only those (31: 7 + 1 blink), never the full product.
- **A seated child "chest-up" with the head at y ~600 is a 9 r brown tube through the band.** Seat him (legs="cross"): the hip lands at hy + 3.1 r and the folded legs end above y 1290.
- **G3 deadpan:** eyes on the ceiling with no blinks; the only drift is the grey light, done as a screen-space wash (multiply + desaturate) after the camera, so the three bed states stay one bake each.
- **The band test reads keys, not pixels:** the figure wrappers log head discs, hand discs and the jupan box into a `keys` plane kept beside every state (k_<state>); work/B/bandtest.py swaps every state for its key sprite and runs the shot's own draw path (camera, drift, sprites), so the test sees every frame the render sees.
- (Critic MAJ-05) **A count change on a prop reads only if nothing covers the piece that moves.** I had hands over the jupan's ends and the flick under a palm: at 270x480 no bead could be seen to change. Hands go BESIDE the box ends (ball hands at the box edge +- .75 r); ONE finger comes in from the side along the beam and stops short of the moved bead (max moved x + .11 w). Find the moved beads by drawing the prop twice on scratch planes (before, after) and diffing the bead lists, never by guessing rods.
- **Mark the change for 6 frames, then let it rest:** A's `jupan(..., hi=[(rod, bead)])` warms the moved beads; bake it as its own state (`move_hi`) shown f0..f0+6, with `MC.bead_clack` ticks above the beam at that rod, then the plain `move` state. A local ring of my own drawn in `live` duplicated the cast's job and drifted from it: use the cast's hook once it exists.
- (Critic MIN-03) **An entrance is a latch, never a fade.** Shot 27's boy came in through a blend in `seq_draw`: a ghost at half alpha for 3 frames. Draw the door in 2-3 positions (shut, a crack, half, open) with `n=0` (latch) and let the figure appear only in the drawing where the door is past .6. Check rendered parts with work/B/ghostscan.py (fits frame f as a*f-2 + (1-a)*f+2 on changed pixels; a dissolve shows one alpha across the changed blob; camera drift and pushes leave thin edges with 0/1 alphas, light changes are allowed). Run it on EVERY shot, not only the one flagged: it found the same fade in shot 18 (the family at the door, `seq_draw(..., n=6)`), which no review had caught.
- (Critic MIN-02) **A prop must keep its colour between states.** Shot 37's flying quilt sat in a different light pass from the landed one and came out tan (182,102,30 vs the orange 248,109,28 elsewhere). Push it back with a premultiplied per-channel gain before the bake (`persimmon(p, (1.8, 1.12, .75))`) and measure the two states' mean hue side by side; a grid pattern on it also read as a net, so the flying sheet keeps only two soft seams.

## old_mountain, Artist C (shots 7-8, 12, 26, 38, 42-58; 2026-12-11)
- **Never Write a shared file.** I created build/requests_to_A.md with Write moments after `ls` showed it absent; B had written its note in between and I erased it. Shared files (requests_to_A.md, notes, ARTIST.md) are appended with `>>` or Edit, always.
- **Seeds from coordinates go negative.** `np.random.default_rng(seed + int(x))` crashes for a stone at x < 0 (and A's Pass had the same bug for cams at negative world x). Seed with `abs(int(seed))`.
- **A chest-up figure with nothing in front reads as a sleeping bag** (8 and 12 first pass: r 190-200, hy 620-770, the bean running 1100 px to the frame bottom). The reference always puts something across the lower body: a counter, a wall, stones, grass, a bowl row. Give every standing chest-up figure a near foreground at y ~1150-1300 (cast_C `grass_fg`, `wall_fg`, `wash_fg`, `cairn_fg`) and use the band for that foreground in cool shade.
- **A's plate can be slid.** When the layout camera puts the interesting slope too low for the shot list's "top" (VILLAGE_STREAM horizon at y ~1290), move the plate up (`shift_render`: image, occl, pts, sun and every light-rig point together) and cover the repeated bottom rows with my own near foreground.
- **Shadowed band as a raw multiply** (`st["shade"] = (y0, y1, rgb, k)` in cutil_C.raw_of) goes before the light pass and grade, so the red words get a cool field without a separate flat overlay.
- **The per-shot black level maps the darkest 2% to near black: when a shadowed floor, a dark wall or a shaded quilt IS that 2%, it lands at 8-11 in one tone and fails the flat gate (10-39% in 18, 24, 29, 34).** Keep big shadow areas well above the inks: a gentle shadow multiply (k x .55), an additive cool lift, and softly posterized paint variation inside it. Then the darkest 2% are the inks, which is what the black numbers want.
- **A room_eye floor can stop short of the frame bottom at a low camera** (34: a hard black box under y 1473). Lay a base floor colour under the room first.
- **A's white yo seen from above clips to one white tone** (flat 9-18% in 21-23). Paint it: texture, a little below white, the quilting lines (mat_paint).

## old_mountain, Artist A (the cast, the Pass, the Room; shots 1-6, 9-11, 39-41, 59-60; 2026-12-11)
- **A counting device has to be read at 270x480 before anything else.** Dark beads on a dark wooden board vanished entirely. A pale board behind the rods fixed that, but two rods of 12 still read only as slivers, and 2+11 against 2+10 could not be told apart. One rod of 12 big beads, about 45% of the frame wide, does read as "counted cluster + gap + rest". Set the fallback before anyone draws a shot with it, and keep the hands off the counted end.
- **A white brow on a white ball head is invisible:** give it a dark ink under-stroke (offset down-right) and a grey mid stroke under the white.
- **A bun or headpiece drawn after the head lands ON the face** (it read as glasses or a black blob). Draw everything behind the head (bun, ponytail, braid down the back) BEFORE the ball, and let the ball cover it.
- **A ray-marched hill: a convex (cosine) slope hides its own crest from anywhere on the path,** so the stone, the crest and the shrine pile up on one skyline. A concave profile (z^1.5) keeps the crest in view from below. Even then, looking along a slope foreshortens it hard: the stone and the crest end up only ~2-10 degrees apart from a path-level eye. Compose a "long slope" from the side or from far below, not along the path.
- **Ray-march holes:** grazing rays over a gentle slope need a minimum step that grows with distance (.02 + .006 t), plus a half-res pass that seeds the full-res one (eroded, so no ray starts past a ridge). Check: count unhit pixels below each column's first hit (must be 0).
- **A sun below the skyline must not glow on the grass:** when the projected sun lands on terrain, move the glow to the skyline above it.
- **Layout objects need caps:** stroke counts that scale with projected size (bark, needles, straw) went into the thousands for a tree next to the lens, and a render hung for 15 minutes. Cap every count, and skip trees whose top is behind or over the lens (a top-down lens).
- **A light step drawn over the finished frame must not use screen or plus:** they lift the inks with the mids (31: p0.5 9 -> 19 once the tier glow came up). Use soft light, which leaves black at black.
- **A shot whose baked states carry a light change** (27's door flooding open, 34's blaze) **lifts its inks in the bright states when the black level is measured on the first state only** (ch2% 26-37). Opt in to `deep_each`: each state also takes its own black level, never shallower than the shot's. The grade prm stays one per shot.
- **The red peak word needs its field checked on the rendered frame:** after the floor lifts, 34's band went mid grey-tan behind TWICE?. Put a dark cool multiply on the band itself.
- **"The darkest frame" is relative:** check it against the other shots' means. 25 measured 83 while 19's night measured 59, so 25 needed the whole picture taken down a step.
- **A layout camera that does not frame the shot list's picture: make my own lens, never fake it.** DOOR_HALF put the mat's head end
  0.75 m under the lens (a giant pillow, the head at the frame bottom). `Room.cam_at(eye, target, f, cy=...)` with the eye on the room's
  west side found the shot list's picture (head (352, 840), the door at the upper right) in four numeric tries of the projected pts, before
  any render. The principal point (cy) moves the picture up without the repeated rows a plate shift leaves.
- **Floor props from an oblique lens: paint them top-down and warp by the floor homography**, with the four source points well inside the
  view (a canvas corner behind the lens projects to -9999 and wrecks the homography). Paint only the prop's own area.
- **A big plain sky fails the flat gate after the grade** (A's smooth gradient skies: 6-16 %). A soft value-noise light breakup (4.5 %) plus
  a diagonal ramp on the plate's sky (1 - occl) fixes it without visible texture.
- **A dying light must not go to black.** Animating the room's door_glow to 0 crushed 18 % of shot 50 to (0, 0, 0); the beats asked "mean
  kept above 30". Fade it to half and let the cool shade band do the rest.
- **Read the beats before timing anything.** The Choreographer's swaps land 2-12 f off the shot list's frames, the push-ins go to 1.08-1.13
  (47 starts at 1.558), blinks and light channels (sunset, season, dark, sun, dim) are per frame: `stepk()` snaps the beats' blend to the
  eased in-betweens on threes and latches it; `lightv()` reads the light channels.
- **(old_mountain A, shots) The toe crushes painted darks:** the Shot toe (.42, 4.0) works on LINEAR luminance, so a near-grass painted at
  sRGB .28 (lin .06) went to the floor (8/255): a black hedge across the bottom of shots 1, 39, 41. Paint fg colours a step lighter
  (#6a8c5c) and let the toe darken them; check one fg layer's finished mean before rendering.
- **A lying figure seen from straight above reads as STANDING** unless the ground says otherwise: a soft offset contact shadow, grass
  tufts growing over the outline, knees fallen outward, feet turned out (no sole-down sandals at the bottom).
- **A chest-up body run to the frame bottom (chest_up) is a tube.** Widen it below the chest into a bell; do it in your own shots file
  (a scoped copy of the cast's torso) when the cast is frozen: every cast edit re-bakes every artist's cache (Keeper's cast hash).
- **Upper-case globals feed consts_key**, which keys the Pass renders: a new UPPER constant (a cache version string) re-rendered every
  plate. Keep cache-version strings lower-case and key them on the layers only.
- **A rotate-about-the-heels fall throws the head out of frame** (1000 px radius): move the sprite with the angle so the face lands in.
- **A near pine's crown with its trunk out of frame floats like a saucer at the edge:** paint it out with the sky's own column beside it.
- **(old_mountain A) A 12-bead rod abacus reads as a LADDER at full size** (lead correction): many thin beads on long rods become rungs.
  Draw the real thing: 5-7 short rods ACROSS the frame, 1 bead over a heavy crossbeam + 4 under, fat bicone beads ~1/6 of the width
  with dark outlines and gaps, counted beads against the beam, on a pale board. Test at 270x480 at every size a shot uses before
  freezing a prop; a prop's silhouette matters more than its counting logic.
- (lead review of sheet B) **A shared lock composition sized for a wide establishing shot is too small for a gag.** TOPDOWN_LOCK put the face at 20% and the jupan at 15% of the width, so G3's flick could not be read on a phone. The countdown gets its own push-in: face ~37%, the jupan across the chest at w 300-360 (A's count reads from w 250), and the hands on it. Still locked, with no push inside the shot.
- (lead review) **"Eyes went wide" needs whites, not bigger dots.** Draw a local override over the cast's eyes: whites ~2.5x the calm eye, small pupils with a catchlight, and the long white brows high off the eyes with an ink edge. Check it at 270x480.
- (lead review) **A top-view mat in a room drawn with wall perspective reads as a board standing against the wall.** Never mix them. Restage at eye level with 30's lying turn (roll -70, yaw 50) so the face turns three-quarter toward the other person.
- (lead review) **A quilt in flight is a sheet, not a blob:** wide (w ~ 0.8 of the frame), a waving hem, the pale lining peeking along the lifted edge, the stitch grid, and fold troughs. Keep its path above both faces until it lands. After it lands, show whose face is under it (the boy peeking under the hem, r 100).
- **When a cast prop is redrawn (the jupan: 0.36 w tall -> 0.8 w tall), every placement is wrong:** re-size and re-place each one, re-run the band test (it reads the prop's box), and use the new anchors (hand_at) rather than bead indices.
- **A prop redraw in the shared cast changes its box, not just its look** (A's jupan went from .36 w to .8 w tall in b6bfae0). Every
  placement sized by the old box overlapped something: the second jupan in 44 sat on the boy's chin, the raised pair in 46 on his hair, the
  knee jupan in 47 reached the band at the 1.558 pull. Keep prop sizes in px (w 250+ where the count must read) and re-run the key band
  test (work/C/bandkeys.py reads the jupan box from the anchor) after any cast change, then re-render with --force.
- **`render.py run` without --force after a cast change** re-renders exactly the parts whose bake key moved and skips the rest: run it on
  every range once more after the forced shots so no part is left from the old cast.
- **A red word over a warm prop: desaturate, then cool and darken, and run the shadow to the frame bottom.** 50's orange quilt and 51's
  white robe sat in the band: a plain cool multiply left the field at luma 100-130 with red > blue (popscan FAIL). Desaturating inside the
  band first (`shade = (y0, y1, rgb, k, desat)`) fixed the hue, but a band-only stripe read as a blue bar across the picture; running it
  from y ~1050 to the frame bottom reads as the lower frame in shadow. The shot's own grade fit then lifted the field again (it re-centres
  the median): give such a shot a set grade (`fixed=`) and re-measure the field, not just the stills.
- **(old_mountain A, lead review) NEVER dissolve between two poses.** Shot 5 drew both drawings with the beats' blend as opacity: two
  ghosted bodies on f456-460 (hard fail). Every drawing change is a latched swap (`swap()`), one frame old, the next new; the beats'
  eased blend may only drive positions, never opacity. A ghost scan (every frame: a pose layer at 30-70 % or drawn in two states) is
  now in work/A/sheet_A.py. And a swap must keep the face to camera (three-quarter at most): no blank back of the head.
- **A body lying flat seen from above: straight legs, soles to the lens, arms out flat, a darker pressed-grass dent all round.**
  Bent splayed knees read as a squat, whatever the shadow says.
- **A rolling hero must fill the frame (80-95 % of the width, face 20 %+)** with the camera panning with him (the plate slides), plus a
  1.12 x .88 squash for 2 frames on each contact. Check the head end is inside the frame at the push-in's largest scale.
- **"On all fours" needs a slope and parts:** draw the bank (its edge rising to the top right), the torso along it, hands planted ahead
  on the edge, one knee up, the head upright and three-quarter to camera. An upright chest-up figure with hands down reads as sitting
  behind a ledge. A background figure needs legs and must be clearly smaller and further up.
- (old_mountain C, shot 50) A red word over a lit room needs a dark cool field, but darkening the whole grade (fixed gamma) crushes the near floor into one flat black region and fails the flat gate. Darken the field with the shade band; then keep the near floor alive with a low cool glow pool placed right in the crushed corner (here (200,1880) r620 k .4). Measure the field and the gate together after each change: fixing one moved the other twice.
- (old_mountain C, lead review) **White cloth in the caption band is a fail even when the band test (heads, hands) is clear.** Shot 47's crossed white legs sat under "A LONG HAPPY": measure the band field without captions (work/C/bandluma.py: mean luma of y 1290-1440, x 120-960 on real renderer frames at the camera's push, not on stills) and keep it under 90: the eaves' shade (y 1180 to the bottom, slate, k .95, desat .35) took 47 from 158 to 64.
- **A figure lying on its back seen from above must not be drawn upright.** Shot 45 read as a standing tube: draw him chest-up (face ~40 % of the width), then TURN the drawn planes (cv2.warpAffine on rgb and alpha, and the band keys with them) so the body lies on a diagonal; add the pressed-grass dent and contact shadow under head and shoulders, blades over the body's edges, the knocked-off hat seen from above (a round brim, never a side-view hat: it reads as a halo), and a laugh drawn by hand (a big D mouth: teeth, tongue) since the face kit's laugh is small under a moustache.
- **The back of the head is never a staging, whatever the lens name says.** "DOORWAY_OTS" put the hero at the frame edge as a white back. Turn the lens around (my own cam_at from inside the room toward the door): the man three-quarter to camera in front of the lattice, the mat and the jupan in the lower middle. A jupan painted into the floor canvas is foreshortened to a smear: draw it to read, on the mat point.
- **Black bars at the frame edges come from the black level, not the plate.** The black level is measured inside the camera box (y 230-1580), so the frame's top and bottom strips crush to 0 under a steep fitted gamma; a lift in the raw picture is cancelled by the grade. Lift on the finished picture (cutil_C.lift_rows: a soft additive band in the shot's shade colour, weighted to the darks only) and re-check rows whose max V < 12.

## Cover: old_mountain (video/old_mountain/build/cover.py, 2026-12-11)
- **A back-lit sunrise sun clips to one white disc, and that disc is the flat gate's biggest region** (7.5 %, then 4.8 % after halving the glow). Turning the glow down alone is not enough, because the Pass sky already carries the sun's glow. Darken the raw sky round the sun before the light pass (`1 - .34 exp(-(d/430)^2)`, sky only). Keep a small hot core and let a wide, warm glow do the rest. Find the region with a where-is-it scan (box + rgb of the largest quantised component) before you change anything.
- **The gates can pass only because of the title.** The first passing version had luma p0.5 9 / ch2 [10, 8, 12] with the title, but the picture alone was p0.5 23 / ch2 [31, 35, 26] (green grass, not neutral). The black came from the title's outline. Print the picture-alone numbers too, and make the picture pass on its own: take the near grass at the lens toward a deep cool near-neutral (x .4 toward (.08, .09, .11)). At x .62 it crushed to one black band (5.5 % flat).
- **Sunrise warmth: tint the sky, don't add light.** A ratio multiply (1.22, .9, .66) gave mauve. A lerp toward the sky's own luma in peach (lum x (1.32, .98, .7)), weighted toward the skyline and round the sun, reads as dawn and clips nothing.
- **One hand holds, one finger flicks.** The cast's far arm has to cross the chest to reach a jupan held on the near side, and it covers the goatee, which hangs to about hy + .95 r. Hang the far arm out of frame behind the near grass. Let the near ball hand grip the jupan's bottom bar under rod 1, then draw ONE finger (a sausage with an ink edge) up to the bead caught half-way (years 3.55 = `beads[9]`) and two speed ticks beside it.
- **A small figure "behind" on a cover is a head over a crest,** not a chest-up body. The boy's brown vest ran down to the near grass and read as a pillar, and his raised sleeve read as a banana. Paint a crest bank in front of him (grass_fg from y 930) and leave the arms off. Show the idea with a drawn bulb over his head, not with a gesture.
- **(old_mountain A, Critic v1) Check each change against the stressed vowel, not the beats' key.** The beats put the trip 10 f, the
  count 12 f and the drain 12-19 f after their words. When the keys are late and the beats file is shared, retime locally (read the
  actor's channels N frames ahead, clamped in the shot) and list every override at the top of the shots file.
- **A count the viewer must read needs its own beat:** the hand BESIDE the frame (or from below), never over the rods; a 6-frame glow
  ring + clack ticks on the moved bead(s) on the spoken frame; a push-in so the prop is 60 %+ of the width for the punch count; any
  holding arm goes BEHIND the prop with only its ball hand over the end bar.
- **A seen fall has no hang time:** key it per frame as an accelerating drop (angle ~ t^2) to a contact with a squash, then rest.
- (old_mountain C, Critic MAJ-04) **A montage of "again"s is the hero's, not the counter's.** Three shots of the boy chest-up with the old man as a 20 px speck failed the payoff. Swap the depth: the old man big (face 30 %+), mid-roll, laughing; the counter small behind; a new angle per shot (low toward the lens / straight down / side-on); one readable reaction near him per shot (agape, laundry dropped, kids copying); and a picture change 0-3 f before every "again". Build him as SPRITES (baked with the shot's plate and grade, `cut` key) composited with put(rot, scale, about) per frame on twos, and check his head and hand discs per frame against the band yourself (work/C/herocheck.py): bandkeys only sees baked keys.
- **A somersault ball is drawn, not posed.** legs="kneel" on a rotated figure reads as a standing hop; cut the body at the waist and draw the pulled-up knees (two shaded cloth ovals), bare feet and the hands back on top. Upside-down on alternate drawings = head over heels.
- **Moving white sprites cross the caption band: veil the band over everything** (a gradient to 60 % slate drawn after the sprites, outside the camera push) instead of shading the plate only.
- **Never put another artist's range in a --force loop.** A shared machine runs A's and B's parts too; list only your own ranges, and stop only your own job.
- **A "dims a step" is a step:** one latched swap to a state with the exposure down 20 % (cutil_C `expo`), 1 f before the word, not an eased crossfade that the grade and vignette cancel.

## friends C (shots 7-8, 27-41, 43-44; 2026-12-11)
- **A street sliding past a car window cannot carry the light pass.** Baked with the shot's L, the glow, core and vignette slide with the strip and the light swims. Bake the strip as two mirrored halves (a tile and its flip, so both joins match: seamless over 2160 px) with `strip_L` (glow, core, vig and rays removed), put them at the wrapped offset, then draw a screen-fixed radial Plus glow clipped to the window path, then the cab sprite cut as everything but that window.
- **A rear or profile three-quarter Theo (yaw beyond about -80) is mostly a black hair block.** For an over-the-shoulder shot, -112 shows ear and cheek. For a profile, keep the eye on the near side and check it at 270x480.
- **The cast's "near" arm is on the side the head turns toward.** With yaw < 0 (facing screen-left), "near" is the LEFT shoulder. A mug given to the near arm at the screen-right crossed the whole chest twice (shots 40, 41). Put the held prop on the arm whose shoulder is on that side.
- **The six in a window: put their heads just above the sill.** Heads high in a big window leave long dark clipped bodies that read as columns. With heads at sill minus 3 r, the sill cuts them at the chest.
- **Theo's carabiner keys default to his belt, and under a chest-up framing the belt is in the caption band.** Pass carab=False (cast_C.person now does it by default) unless the keys are the point of the shot.
- **A lying sleeper: draw him upright with his arms folded onto his chest, then turn the plane.** Default pose arms turned 78 degrees stick out above the blanket like a pole.

## friends B (shots 5-6, 9-23, 42; 2026-12-11)
- **The keep pass must use each figure's VISIBLE alpha.** With two or more figure planes, keep_mix on each plane's full alpha painted the covered figure back through the one in front (Theo showed through Max's head in shot 9; the baked sprite was fully opaque, so the fault was in the composite). finish_planes now keeps each figure only where no later figure and no front layer covers it.
- **A's ball heads do not turn past three-quarter.** At yaw 120-160 the hood opening and face swing toward the lens: the drawing is a front view, not a rear one. For an over-the-shoulder brief (17, 21), use a near profile (yaw about +/-65 to 78) big at the frame edge, with the eye and cheek on the near side and the phone or mirror beyond it. Never ask the cast for a back view it cannot draw.
- **The Choreographer's swap list is the authority for latch frames, not my reading of the beats keys.** A step key at 1606 to 1607 reads as 1607, but the lead's list says 1608 (shot 18). shots_B.swap_frame now reads work/choreo/swaps_full.txt first.
- **A booth table at eye level eats half the frame.** Lower the table top (y .62 against seated heads at 1.03). Pull it toward the diners (z 1.85-2.32 against them at 2.55). Give it a cloth to the floor and put the floor in front of it in the front layer, so the chest-up bodies end behind the cloth and not on the floor in front of it. For a reverse angle (the camera on the diners' side), keep that floor in the back layer.
- **A red caption word over a coral jacket fails red_field even when it is dark.** The test also needs r - b <= 10, and luma < 40 alone does not pass it. In 18 the jacket fades to a cool near-black under y 1020 (multiply plus a blue-black tint), and the band then reads luma 37, r-b -9.
- **A set's room in a mirror: do not ray-cast the reflected lens through the mirror quad.** It sees the quad's own back (black). Paint the glass with the room's wall texture under a vertical falloff, plus the fairy lights, and draw the reflected figure into it.

## friends A (shared cast, RopeWorld, shots 1-4, 24-26, 45-52; 2026-12-11)
- **Every edit to the shared cast file re-bakes every artist's kept pictures.** After CAST_READY, keep shot-only geometry in the shot file and drive the layout through its options (RopeWorld.render(sun=..., footprints=...)) instead of editing it. Log any change you must make in CHANGES.
- **A cast argument must never share a name with a cast function.** theo(knot=True) and RopeWorld.render(duck=False) shadowed knot() and duck() inside the function body, and the call died with "bool is not callable". Rename the argument or keep a module alias (`_knot_fn`).
- **From a lens 20 cm over the water, a 1 m bank hides everyone on its top past about 7 m.** The "line of seven receding" in the brief can't be projected from the 3D stations. Place the line in screen space on a designed diagonal, and cut each figure by the plate's own bank mask (water + bank face) so the lip crosses their waists.
- **A hanging hero with his legs running off the frame over open water reads as standing in the pond.** Keep him in the bank's cool shade below the lip (a multiply ramp on his layer). Better: frame him so his hands are clearly over his head on the rope and the hem reaches the band, with dark jeans under a red word. Never full legs.
- **A standing hero "in the same screen spot" as a low-lens hanging shot needs ground in front of him.** Paint a near spit of bank (grass lip, mud face, waterline) OVER his lower body. Draw it after the figure and before the prop he holds out to the lens.
- **Grip hands on a rope: one per holder, drawn over the rope.** Two white balls per friend along a diagonal read as a string of pearls.
- **The "sun behind the target" rule puts the sun under the bank top for a low lens.** Pass a lifted sun (sun=(x, .5, z)) for toe-cam and low-water lenses, or the glow lands on the mud face.
- **A low median on a bright plate drives the grade gamma to its 1.8 cap.** Shot 26 (snow, median 56) turned Theo's green beanie and hair into one black disc, and shot 46 (gamma 1.3) turned the six into silhouettes. Print every shot's prm after the first stills: a gamma above about 1.2 on a daylight shot means the median is set too low. Raise the median (72 for snow), and use a softer toe (.22-.3 knee) on a bright plate.
- **An over-the-shoulder head from the shade side reads as a black ball even at the right yaw.** It needs the cheek and ear in the frame (yaw about -98, not -115), and the head kept below the caption band.
- **When a shared lens can't hold the whole group, build your own with RW.cam_at in the shot file.** It costs nothing; editing CAMS re-bakes everyone.
- **A hard toe floor makes its own flat fields.** toe_curve's floor sends every dark between about .03 and .15 to the same .03, so black leggings became a 5-8 % flat region (shot 3). The fix is in the grade first, not in the drawing: lower the gamma (raise the median) and soften the toe. Only then add a cool sheen or leaf dapple, and keep the dapple faint (it reads as dirt on a grey apron).
- **"2 % of the camera area under 20" needs real dark SHAPES; ink lines are not enough.** In a sunny low shot there are none. Draw them where the light really goes dark: the shadow under the grass overhang, the wet mud at the waterline, the hero's jeans deep in the bank's shade. Neutralise them (neutral_darks after the toe) so the darkest 2 % per channel stays neutral, not blue water or brown mud.
- **A rope-world plate's "bank" mask (mat 1|3) includes the WATER.** Use mat == 3 for the mud face only.
- **Lens-foreground silhouettes must skip the light pass and the grade.** Drawn as an ordinary layer, near-black reeds came out at 25-50 (gamma .75, haze, bloom). Mark the layer fn `raw` so the shot keeps its own colours and cuts it straight to a sprite. Give every blade its own near-black (.015-.075) so the silhouette is never one flat field. Plane.add is a SCREEN-ADD of light, not a fill: use flat/grad/stroke for dark shapes.
- **U.red_field measured on a finished frame includes the red word itself.** A big WON'T inside x 200-880 reads r - b 25-40 over a cool field. Measure the field with the caption's red and white letters masked out as well, and report both numbers.

## friends B, takeover (render, lead fixes 5, 6, 10, 18; 2026-12-12)
- **"The table at most the bottom quarter" is a set option, not a crop.** Bistro.build(table_y, table_z): a lower table (.45-.5) pulled toward the lens puts its far edge at y ~1465 under chest-up diners; cropping in would have pushed the outer friends off the frame. The bodies run to the frame bottom behind the front-layer cloth, so no gap opens.
- **Six friends round a hero at chest-up do not fit through a 3D lens at that size.** Place them in screen space in two overlapping rows (back row higher and smaller, drawn first; the outer two cut by the frame edges with their eyes in), the hero last.
- **A prop that enters while the friends must read comes in from the side at its landing height.** The waiter's sleeve from the top edge covered two faces and carried the bill through the caption band; sliding it in from the right at table level keeps both clear.
- **"Standing on the landing" means the landing is in the lens.** From the foot of a 13-step flight the landing sat behind Max's head; a short flight (Stairwell(n=8)) and a turned, flatter lens (yaw 20, pitch 10) put it beside him, and BOBA is projected onto it with a contact shadow. Before placing a figure on a set surface, project the surface.
- **The contract's flat gate only sees the darkest 4096 colours, so its failures are near-black fields** (13's night 38%, 16's shelter panel 17%, 21's mirror frame 11%). A fixed low-frequency paint (50-140 px blobs, 0-9/255, screen blend, inside the camera so it sticks to the picture) breaks them without grain and lifts the inks by only ~3; a regional extra amplitude handles one big panel. An olive-tinted black (42) takes a per-channel black point as a ColorFilter layer (offsets in 0-1 units in skia).
- **Ghost-scan hits at alpha ~.5 over 1500-3000 px in long runs are slow motion (drift, snow), not dissolves;** a large one on a light channel (13's lobby_off, 15's hall_off) is an allowed light change. Read the pick function before calling either a ghost.
- **Scan every 6th rendered frame, not the sheet's three tiles.** The first pass passed 13 and 16 on single stills and still failed on other frames (13's night 12%, 9's lavender body to the frame bottom 5%, 15's lit hall at the cut with its darkest 2% at 23). A low body in one mid-dark tone takes a multiply ramp to the frame bottom; a lit start that dims inside the shot takes a black point that fades with the light channel; and a later `levels` line replaces an earlier one, so add the paint's own offset back in.
- **Hanging reads from the legs, not the arms (lead, friends shot 1).** Draw the legs bent, one foot higher and the trainers toes-down, with a hand's-width gap and a soft reflection on the water. A chest-up hanger whose dark jeans run off the bottom of the frame reads as standing waist-deep. A standing hero on a near spit must be cut at the spit's lip, or he stands in the water too.
- **A receding line of six at phone size needs the near place freed and each exit drawn on the OPEN side.** Remove whoever has already left. Turn the exiting friend AWAY from the line, toward the far side, so the prop lands over the farther neighbour, not under the nearer one. Hold the prop at face height (selfie, sip, console); with arms-up "cheer" poses the props go off the top of the frame.
- **"Push in" on a world lens can mean dropping projection for the figures.** Keep the plate's lens and place the group and the hero in screen space at the sizes the shot needs, and lay the slack rope on the grass between them.
- **Two flat gates disagree: the contract's shotutil.flat_gate sees only the 4096 darkest colours; the sheet's work/B/gate.py (LAB bins L6 a5 b5, all colours) also fails smooth bistro walls, violet rooms and lit floors.** Pass both with a paint baked into every state (cast_B.POST_BAKE -> shots_B.field_paint): the light's own radial falloff from the brightest area (reads as light, cuts big fields into bands), a mottle of 25-150 px on the set and on dark or coloured cloth (brights only darken, or they clip flat), a cool lift of the big dark fields, and NEVER on faces, hands and key props (the keys plane, dilated). Key the bake on the paint code and settings, or the cache serves the old picture. Above a ~.3 swing it reads as grime: shot 14's lit floor still sits at 5-6% on gate.py at .4, and I left it there rather than dirty the shot further.
- **A runtime screen layer is drawn in the band test too:** a full-frame opaque paint image made every band pixel a "key" (135000 px fails). The band test turns off live, screen, dark_paint and levels.

## Cover: friends (video/friends/build/cover.py, 2026-12-12)
- **"Holder big in front, the held one smaller behind AND below" comes free from a lens low over the water looking along the bank** (cam_at, eye 1.6 m, the bank on the right): the far lip descends toward the horizon, so the far figure lands lower on screen, and the near bank face cuts the holder at the waist and is the title's dark field. Place the figures in screen space on that plate; cut the holder by (mat == 3) | (mat == 1) and paint the lip grass over him.
- **person()'s `lean` is in PIXELS** (`lean * t` down the body), so the shots' -.1 to -.2 do nothing. A visible lean back against a load is about -.9 r (here -150 px at r 170).
- **A taut rope is one straight line.** Put every grip ON it: define the line through the far grip and the shoulder it goes over, and compute the hands from it. The rope's over-the-shoulder stub is drawn BEFORE the holder and runs down into his silhouette, or its cut end shows as a stick.
- **FC.rope(end='fray') frays the path's END:** order the path so the end is the free end. A rope tail drawn over a hanging figure read as a green stripe through his curls; draw the tail as its own plane behind him.
- **Hanging hands straight over the head hide the arms behind the ball** (they read as arms hanging at the sides). Put the hands up and OUT to the rope side (near hand about hx + 1.5 r, hy - 1.6 r; the far one on the same rope line, just outside the head).
- **The cast's `sweat` mark sits at lat 35: on Theo it lands on the beanie cuff and reads as a blue gem.** Draw the drop yourself at the temple.
- **Orange glow over a plain blue sky reads green-grey.** Tint the low sky toward its own value in peach (old_mountain recipe), weighted to the skyline and round the sun.
- **A darkened, blurred bank face goes to one flat near-black field** (3.5-3.9 %) that dark-paint lifts of a few levels do not break (the LAB bins are wide at the bottom). Lift the face instead (shade it cool, not dark) and keep the true blacks to the lens reeds; a local-contrast boost of the mud strata above about 1.0 turns into a checker weave.
- friends A, critic round: an arm whose hand is not drawn exactly at the grip makes a third ball hand. Brace poses: set each arm's `hand` equal to its grip point, then count the hands.
- friends A: arms raised straight up behind a head read as rabbit ears. Put the hands wide, beside and above the shoulders, with the rope running through both.
- friends A: thin cobwebs disappear at phone size. Draw the silk thick and bright (about 4.5 px white over a 9 px dark edge, few spokes, sagging rings) as a raw layer, and test at 270x480.
- friends A: if the sky plate clips, dimming the glow does nothing. Put a highlight shoulder on the plate itself (above .62, keep 30%).
- (friends C, critic FIN-03) **"Chest-up" must not mean stretching the coat to the frame bottom.** bottom=chest_up(hy, r) gave 4-8 head-radii tubes. Give the cast its own hem and legs (legs="stand"/"walk"/"sit", ground = hy + 6.6 r) and paint a floor where the feet land (kitchen KFLOOR, a porch). A seated passenger standing on the car floor broke the car shots, so they stay chest-up: list such skips.
- (friends C, critic FIN-04) **A background gag must change a lot of pixels.** Six blowers pointing sideways behind a head changed about 1 % of the frame. Point them straight UP (nothing above them), make them about 4 r long and 20 px thick and sharp, and let the droop hang them down and outward over the friends' own chests, away from the hero. Check it at 270x480 on the swap frame.
- **Darks for the blacks check must sit where the push-in keeps them.** A dark strip under the band slid below y 1600 at the end of a push, and the darkest 2 % rose to 22. Put real near-blacks above the band too (the shadow under a counter lip, under step nosings, door gaps).
- (friends B, critic v1 "dirty look") **Never pass the flat gate with paint on people.** Mottle on cloth and skin reads as grime. Pass the gate with drawn set detail: wall stripes and rails, a rug, building fronts with lit and unlit windows, storefront mullions, posters, step edges, club light spots. Composite the detail over set pixels only (occl and keys masked out). Black trousers and big dark coats may still fail the strict gate: report them as cloth and do not paint them.
- (friends B) **A closed `stroke` path is smoothed into a blob.** A frame drawn as stroke([(x,y),(x+w,y),...,(x,y)]) came out as a wobbly ring 40 px outside the poster. Draw straight frames as four thin flat boxes.
- (friends B) **`Plane.add` screens toward the plane's own alpha.** On a fresh Plane (alpha 0) it adds nothing. Set gp.a[:] = 1 before using a fresh Plane as an additive glow layer.
- (friends B) **After removing a screen paint, re-measure every per-shot black point.** The levels had been tuned with the paint in place; without it, shot 9's cake darks went blue (dm 0,3,14) and shot 42's went blue (8,9,13).

## lizard_chicken C (shots 33-52; 2026-12-13)
- **Seat an animal on a plate's rock from the plate's own points, never from the brief's face position.** In 46 I put the lizard's head where the brief said (y 470) and he floated 200 px over THE NEW ROCK; the plate's `pts["new_top"]` (after the cy shift) gives the seat, and the moon goes behind the head from there.
- **Drawn ground detail can still read as noise.** 700 round pebbles in two tones under the hen house (48) passed the flat gate but looked like static at 270x480; straw strokes (thin lines of one family of colours, longer toward the lens) and a few big stones pass it and read as a yard.
- **A crushed black field sits at the black level, not in the drawing.** 38's road below the kerb was painted near black and the per-shot black level took it to 0,0,0 (a 4 % flat field). Paint such areas mid-dark with seams, a lamp streak and puddles; the inks give the darkest 2 %.
- **Ghost-scan hits on a still shot are usually the caption pop-in.** 42 (3964), 48 (4553-4558) and 49 (4625) hit on the frames where a caption word arrives; check words.json before calling them dissolves.
- **A shadow that "slides past behind her" must cross behind the HEAD, not the top edge.** 39's tail first ran at y 300-500, hidden by the umbrella rim; lowered to cross the wall at her head height it reads.

## lizard_chicken A (cast + shots 1-3, 8, 10, 12-13, 19-21, 28-30, 53-55; 2026-12-13)
- **A hard core (form core=.1) on a big bean with a small R leaves a blot, not a shadow.** The dome is flat across the middle, so ndl drops below the core only at the corner away from the light, and you get a round brown spot that reads as a stain on the sweater (C's 39). On a big soft cloth form use core=None with a large R (about 2.2 r) and grad .8, or give it a real crescent. Check every cast figure on a plain grey plane before it ships.
- **Run the flat gate's own region finder, not your guess.** Label the biggest 4-connected one-colour region and print its colour and bbox. Each time it was somewhere other than where I was painting: the night sky top (fix: a blue gradient, sky_lift), a silhouette lizard (fix: a body gradient and faint drawn rings), the rock foot under an insert (fix: a gradient plus strata), and the near water below the band (fix: a cool body gradient plus long lit reflection lines).
- **A dark river at the bottom of a back-of-rock lens is about 40 % of the frame.** Give it a body colour that deepens toward the lens and long sky reflection lines; ripple strokes alone over black stay one flat field.
- **A red word over a dawn field: cool the foot shade itself** (multiply toward blue, SHADE_COL), not only darken it. Darkening alone left r - b at 15.
- **Keep the multiply foot shade in one place (frame() after items):** it gives every shot real darks above and under the band without painting the figures.
- **Do not patch a frozen cast to fix your own shot.** LC.falling_feather has a bug, and shot 30 draws its own path with LC.feather, so the cast hash (and everyone's bakes) stayed put.
- **A wrong key in a bg lambda does not stop the render: the frame comes out as one flat grey field** (flat .95). If one still jumps to luma 100 / flat .9, look for an exception in the background first.
- (lead review) **A head_yaw step of 20-40 degrees does not read as a scan at 270x480.** The scan drawings in 34 must be clear profiles: turn the whole animal's yaw (-95 snout left, +75 snout right), not only head_yaw on a three-quarter body.
- (lead review) **A dark animal on a dark rock is a blob.** Give the lizard a bright rim (rim "#fff0c8"), only half the night tint (the rings must read), a core glow on the head, and 35-50 % of the width; keep the near hen off his face.
- (lead review) **A red word over a standing figure's sweater fails red_field however dark the shade.** Sit the figures on the wall so the band falls on their dark trousers and the hedge (36).
- (lead review) **Many round lichen dots on a shaded rock read as bokeh noise.** Use long cracks plus a few flat crust patches with a pale edge.

## lizard_chicken B (shots 4-7, 9, 11, 14-18, 22-27, 31-32; 2026-12-13)
- **A blown sun bloom is the biggest flat region in a day sky (6, 18: 5 %).** Lay a few thin tapered cloud streaks across the bloom AFTER the light pass, behind the figures (cast_B.sun_streaks as the shot's post); drawn, not mottled. Shot 6 went 4.9 -> 2.1 %.
- **Overlapping near figures join their heavy ink into one region (18: four hens 5.2 %; 27: Goldie s1500 7.7 %).** Let the outline catch the light: a smooth ramp lifts the ink toward a cool grey from the light side (cast_B.ink_moon, axis 0 or 1). Keep k <= .55 by day or the darkest 2 % rise past 20.
- **A huge close figure's shade side is a flat field once the ink is fixed (27).** Draw the plumage: covert-feather strokes over the wing, small scallop rows on the belly, clipped to the figure. 27 went 7.7 -> 3.8 %.
- **Furrows must be continuous long strokes that overlap, not dashes**; scattered strokes over a dark ground leave the gaps connected (6: 18 % -> 2 %).
- **Night logs tinted dark are one flat bar (26: 5.6 %).** Draw the bark grain into log_tube itself: long thin strokes along the axis, light on the top half, dark below, clipped to the log.
- **A red word over mud: the shade colour must be BLUE, not only dark.** "#5a6a9a" at .62 left r - b 18-21; "#4a5c8e" at .8 gives 7.6.
- **neutral_darks with k > 1 overshoots unless w is clipped to 1.** Reddish/greenish darks (11 R 27, 32 G 23) need neutral=3 with the clip.
- **A sheet's flat number and a quick check must use the same measure.** shotutil.flat_gate (RGB, tol 3) and the critic's LAB measure (work/B/gate.py) differ by 2-4 points on the same frame; map the region with the measure the gate uses (work/B/flatmap.py).
- **A state image that shifts with a channel leaves black edge rows (32).** Scale about the centre (1.24) so the shift never uncovers the edge.
- **A long-alpha ghost-scan run on a slow drift or a whip is not a dissolve** when the code only latches; still look at it on the sheet, and say so in the report.
- **deep=.0 in bake turns the black level OFF (falsy), it does not mean "floor at zero".** 11 and 32 jumped to darks 22-33; use deep=.01.
- **red_field on a rendered (captioned) frame counts the red word itself** (shot 6: 33/15 with the glyphs, 20/5 without). Measure the field with glyph pixels left out (work/B/sheet.py), and map the band back through the camera: with cy 760 zoom 1.14 the frame band y1290-1440 is plate y ~1050-1180, above where I first put the shade.
- **Run the band test on every layer, not only the heads.** In lizard_chicken, the lizard's fore-claws in the RESCUE_LOW pose (2, 19-21) and his hind claw in 8 sat on the top rows of the band. The fix was a per-shot, per-layer dy (LAYER_DY in frame(), -40 to -50 px, the whole figure together, so the frozen drawing stays the same) and not a new pose. Push-ins carry feet down into the band at the end: test at the last frame.
- **A slow push-in sets off the ghost scan** (alpha about .5 on the first frames of every pushed shot: linear motion looks like a mix of the neighbours). Check the camera scale before you call a hit a dissolve.
- (lead review) **A dark animal in a bright, golden, toe-crushed shot goes black (5: painted .17-.30 came out .05-.15).** Lift the figure's painted colours by a gamma before the bake, leaving the ink alone (shots_B.lift_fig), and turn him (yaw -70, head_yaw -25, chin up) until the eye faces the lens. Test the face at 270x480.
- (lead review) **"They saw the lizard" needs the lizard IN the picture (7).** If the line names him, put him in frame (on the rock behind the row) and have the hens look at him.
- (lead review) **Four hens whipping their heads move each head about 290 px.** Put the bodies where BOTH head positions stay inside x 60-960, and stagger them in two depth rows so their outlines separate (18).
- (lead review, lizard_chicken) **One animal, one colour across artists.** My lizard rendered near-black while B's was lifted grey-brown (shots_B.lift_fig). Before the first render, compare your hero against the other artists' tiles and use the shared lift (shots_A.liz_draw wraps LC.lizard with it).
- (lead review) **A monitor facing the lens reads as a frog.** Keep the long snout: three-quarter at most (body yaw about -24, head_yaw -20, head_pitch -22), with the eye turned to the lens.
- (lead review) **Frame 0 of the hook: the held animal must hang clear of the holder's head,** with a gap, a light rim round her and a drawn tuft pinched in the jaws. Overlapping dark shapes merge into one blob at 270x480.

## Cover: lizard_chicken (video/lizard_chicken/build/cover.py, 2026-12-16)
- **"Crowd behind him" from a low lens: look from the river side up the bank,** and the yard (crowd) is behind the rock. Draw the rock in screen space (LC.rock view 'back': its hollow faces us, a home for the easy-to-miss feathers) over a plate rendered with rock/house/log off, and lay the flock region just above the rock-top line so the rock hides their feet.
- **A night tint on the lizard greys his yellow rings to beige.** After lift_fig, tint the body with the night colour but keep the warm pixels (r - b > .1, lum > .4: the ring rows, daisy hearts, eye) on a warm multiply (.95, .9, .66). The rings then read as lit yellow at 270x480.
- **D.silhouette_rim on a cast figure paints OVER its outline** (the band starts at the alpha edge, where the ink is). Save the ink pixels (straight colour lum < .14) before the rim and put them back after; use a width bigger than the ink (26 px on a 10 px line) so the rim shows inside it. The cast's own rim (rim=) already glows round every edge; a cool extra rim reads only on a body darkened to about (.62, .6, .7).
- **A big lizard's near forefoot lands where a hen at his feet puts her tail.** Check the foot anchors against her box; turn her more to the lens (yaw -30) and slide her toward his chest.
- **hen(wet > .5) draws a heavy upper lid** (annoyed at cover size). For an adoring wet hen use wet .45, face 'awed', look up, a small beak open, blush ovals, and draw the drips yourself.
- (critic, lizard_chicken) **A gamma lift on a dark hero under a blue night tint goes lavender and kills the ring colour.** Match the other artists' model instead: cast colours, a warm bright rim, and HALF the night tint on the hero (tinted() checks a `liz` flag). Then compare against their frames in one lineup.
- (critic) **Rows of pointed laced feathers read as teeth at 270x480.** Draw a hero hen's ruff as round scallops with a thin dark edge and a highlight.
- (critic) **A WATERLINE hook means the lens is ON the water:** cut the figure at the waterline just under the neck, put the foam ring round the neck (not over the held animal), and keep the held hen's face above the water.
- (critic v1) **One lizard: his look must not depend on the shot's grade.** The toe and the dark grades took the cast's olive to olive-black with small dots in my day shots (4, 6, 9, 15, 17), while the night and forest shots read brown-grey with big pale rings. Lift his painted colours the same way in every shot (LIZ_LIFT with lift_fig) and check a line-up of one frame per lizard shot before rendering.
- (critic v1) **A state that is "wilting" must read wilting at 270x480.** The cast's wilting chain is cream and barely drooped. In my wilting shots I draw it with the brown state's droop in a yellowed brown (wlizard), and the cast's table is restored after the call.
- (critic v1) **A shot whose subject has just gone still needs a face.** Shot 14 had 46 frames of an empty log end; a second hen further along the log now opens ONE eye at the gap.
- (critic v1) **A white caption over a yellow hen: put her shade side or a dark log under the band** (25: hen and log raised; 26, 27: shade_band on her lower body). Measure the band luma on the look, aim under 90.
- **Life on baked drawings (Choreographer revision): breath, tail sway, garland settle and blinks without new drawings.** Breath is a smooth local warp weighted 0 at the figure's lowest row and 1 at its top, so the feet stay put; the tail tip swings with a gaussian warp; blinks are lids drawn in the head's own colour (ring samples around the eye, on the figure, off the ink, comb and rim). Save the anchors beside the bake (cache_B/life) because a cached bake does not rerun the builder. When a head is rotated after drawing (27's tilt), rotate the eye anchors with it.

### lizard_chicken C, critic v1 (2026-12-16)
- A "scan" is a HEAD turn: keep one body drawing for the whole shot and swap only the head (read the beats' head_yaw channel, latched in quarter steps). Swapping whole-body views inside a close shot reads as pops.
- The same character must keep the same look in every shot: a backlit morning plate turned the olive, ringed lizard into a black blob on a black rock. Check him beside his other shots and lift the fill until he matches.
- Shade bands are drawn in picture space but the caption sits in screen space: with a 1.2 push the band moves up the picture (screen y 1290 at scale 1.22 about cy 760 is picture y about 1194). Shade from the END scale, and move haze and big glows off the treads, because they are added after the shade.
- Baked whole-frame shots can still breathe: cut the figures as a sprite from the same finished picture and redraw it stretched about the feet by the dy/pulse channels. Keep the stretch at or above 1 so the sprite always covers its own original (no double edge). Keep props such as a gate out of that mask.
- A black-level box narrowed to the pushed view crushed the paving joints into black rows; deepen real darks (contact shadows) instead.
