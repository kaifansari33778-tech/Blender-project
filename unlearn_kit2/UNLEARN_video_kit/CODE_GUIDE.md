# Drawing and rendering, all in code

Needs: Python 3.11+, ffmpeg, `pip install numpy opencv-python-headless pillow skia-python faster-whisper`.
Off Windows, put ArchivoBlack-Regular.ttf (free, Google Fonts) in `agents/artist/kit/` so captions stay heavy.
If faster-whisper cannot download its model here, write `words.json` by hand from the script and the voice, in the format `voice.py` writes.

## Steps
```
python video/new_video.py my_story
cd video/my_story                      put narration_raw.mp3 here
python voice.py                        voice, word times; correct wrong words in words.json
python plan.py                         after filling SHOTS in plan.py (shot number, first word number, zoom, what we see)
python build/render.py still 45 a.png        one frame
python build/render.py sheet sheet.jpg       the middle of every shot
python build/render.py strip 14 34 2 s.jpg   frames of one move: check every gesture this way
python build/render.py run 4                 all shots, 4 at a time (only redraws what changed)
python build/render.py join my_story.mp4     the finished video with sound and file checks
```
Run the full render in the background. If the chat has a time limit, run it again: finished shots are kept.

## Where to write
- `build/cast_story.py`: this story's people, costumes, props and places. The example has a king, guards, a messenger and a stone hall. Keep the helpers, change the rest.
- `build/shots_A.py` (then `shots_B.py`, `shots_C.py`): the shots, ending in `SHOTS = {number: function}`. Keep about 15 shots in a file.
- Leave the other files in `build/` alone.

## A shot
```python
from shotkit import *
import cast_story as CS
L1, RD1 = (-.55, -.35, .75), (-1, -.5, 0)                    # light from the left and above; direction of the bright rim
def s1_bg(): return CS.hall(Cam((0, 1, -1.5), (0, 4.6, 14), f=900))      # eye, target, lens. Low eye + high target = power
def s1_light(): return dict(glow=[(40, 560, 760, (1, .62, .28), .55, 1.8)], bloom=(.8, .35, (1, .8, .55)), vig=.26, sat=1.0)
def s1_king(state): ... return [plane]                        # drawn once for each different state, then kept
S1 = Shot(1, s1_bg, dict(king=s1_king), s1_light, dict(king=first_state), median=40)     # median = brightness, 34 dark to 50 bright
def shot1(c, f, st):                                          # every frame: choose states, move layers
    lift = qz(tw(st["lf"], 18, 12), .1)                       # eased 0 to 1 from frame 18 over 12 frames, in steps of .1
    frame(c, st, S1, [("king", (lift,), dict(dy=breath(f, 3, 90)))], drift=(26, -14), live=lambda c: motes(c, f, (60, 200, 1020, 1000)))
```
Layers are drawn in list order, back to front. Item options: dx, dy, scale, about, rot, alpha. Keep states few and rounded with `qz`, because each new one is a new drawing. Draw moving small things (flames, birds, rain, sparks) in `live`.

## People
`CS.figure(who, hx, hy, r, yaw, pitch, face, L, rd, arms=[...])`: head centre and head radius in pixels (r 200 to 260 for a hero, 90 to 130 behind).
- yaw: + turns to screen right, 90 profile, 180 from behind. pitch: - looks from below, + from above.
- face: `SP(eyes="open|closed|happy|squint", lid=0..1, look=(x, y), brows="calm|angry|worried|raised|smug", mouth="smile|smirk|flat|frown|open|talk|o|grit|laugh", marks=("sweat", "blush"))`.
- arms: `dict(side=-1 or 1, hand=(x, y), bend=.2, hold_under=lambda p, h: prop)`. The sign of bend chooses the elbow's side. Move a hand with `arc_hand(shoulder, length, degrees)`.
- Looks are in `LOOKS`: colour, shadow colour, cuffs, hair (short, bob, curly, bun, ponytail, tousled, bald), beard, width. `top="robe"` is plain cloth for any old period; bomber, coat, jacket, hoodie, shirt, puffer, cardigan are modern. `G.commuter(0..23)` gives ready modern people for crowds.
- New hats, armour, wigs: copy `crown`, `helmet` or `robe_trim` and change the points. Place them relative to hx, hy and r, so they work at any size.

## Shapes
`p = P()` is a drawing plane. `form(p, shape, colour, light=L, shade=dark, ink=9, rim=RIM, rim_dir=rd, rim_px=5, R=40)` draws a lit, inked form. `p.flat(shape, colour, alpha, clip, blur)`, `p.stroke(points, width0, width1, colour)`, `p.ink(shape, width)`. Shapes: `poly(points)`, `spline(points)`, `ellipse(x, y, rx, ry)`. Clouds: `D.cloud`.
Rooms and streets: `G.Painter(cam, fill)` with `.quad(four 3D points, colour)` and `.line(a, b, colour, width)`, in metres, far things first (see `CS.hall`). Landscapes: layered hills as in shot 3. Full street, station, lab and corridor: search `video/example_walk_faster/build/`.
Boxes, arrows, footprints, speech marks and source labels: `G.layer_box`, `layer_arrow`, `layer_footprints`, `bang`, `source_tag`.

## Cover
Write `build/cover.py` like `video/example_walk_faster/build/cover.py`: a place, big figures, one light, then the title.

## Check before showing
- [ ] Beside `references/01_target_look.jpg`: outline as thick, faces as white, figures as big, background as rich?
- [ ] Every shot in the sheet: no cut hand, stray line, see-through gap, empty wall, same angle twice in a row.
- [ ] Every gesture in a strip: the arm keeps its length, no jump between two frames.
- [ ] Captions: right words, not over a face or hand.
- [ ] `join` says ALL CHECKS PASS.
