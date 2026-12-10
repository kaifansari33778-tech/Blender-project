# Build contract: who writes what, and how the pieces meet (crab_pulls)

Video: crab_pulls (UNLEARN, the crab bucket, motivational), 1080x1920, 60 fps, **4039 frames (0..4038)** = 67.317 s x 60 from `../narration.wav` (voice v2, 2026-12-09: v1 plus the Memer's pauses P1 P3 P4 P5, 80 frames; v1-to-v2 frame map in ../timing.md; word times in `../work/final_words_snap.json`, 190 words, 24 sentences). End card (UNLEARN) from **frame 3846** ("Follow Unlearn for more stories like this." starts at 64.117 s) to the last frame. **Sample: frames 0..2029** (`timeline.SAMPLE_END = 2030`, the whole crab story; frame 2030 = "People do the same thing.").

Copied from video/army/build/ on 2026-12-09 (render.py, timeline.py, captions.py, grade.py, scenelib.py, test_timeline.py, this contract); none of its shot modules, no cache, no out. Env names are `CRAB_SHOTLIST` / `CRAB_BEATS`; the grade table is `grade.SHOT_CRAB` (empty). The output of `render.py sample` is build/out/crab_sample.mp4.

**Still to come from the Editor before anything renders:** `../words.json` and `../captions.json` (from work/final_words_snap.json), then `../shotlist_full.json` (Director) and `../beats_full.json` (Choreographer).

**Artist's cast library:** `build/crab_cast.py` (Crab with Cam, BucketInside / bucket_outside / bail, the ball head with faces, hair, beanie, beard, caps, arm, bean, folds, knit, speech_line, grade18). Shot modules `build/shots*.py` import it. Look frames that each shot family starts from: `../lookdev/frame1_fisherman.py`, `frame2_climb.py`, `frame3_pull.py`, `frame4_gym.py`. Note: the look frames end with `grade18`; inside shots, leave the grade to build/grade.py (set a crab mood there with the Editor) so it is not applied twice.

---- everything below is the Army contract, unchanged except the names; where it gives Army frame numbers (5441, 5519, 1695), read 3846, 4039, 2030 ----

## Files

| File | Owner | What |
|---|---|---|
| `../shotlist_full.json`, `.md` | Director | shots, frames, what is in each |
| `../beats_full.json` | Choreographer | per-shot keyframe tracks (formats: video/musashi/beats_spec.md section M) |
| `../captions.json`, `../words.json`, `../words.txt`, `../timing.md` | Editor | caption phrases, word frames, red words, 1.5x lines |
| `build/timeline.py` | Editor | the shot list + beats evaluated per frame; END_CARD_FROM 5441, TOTAL_DEFAULT 5519, SAMPLE_END 1695 |
| `build/render.py` | Editor | frame loop, grade, captions, ffmpeg pipe, stills, sheets, strips, parts, join, sample |
| `build/captions.py` | Editor | the caption for a frame (pop 80/110/103/100 %, word gap = space x 0.9 + 12 px) |
| `build/grade.py` | Editor | the Musashi grade engine unchanged; Army mood table `SHOT_CRAB` empty until the shot list is final (shots take their shot-list `grade`/`mood` field, a place keyword, or neutral). The MOODS dict holds the Musashi/Emu War/Dead Life moods; this story's moods (Thermopylae, the Albanian castle, the Finnish snow, the night train, the jungle trench) come from the Director/Choreographer |
| `build/test_timeline.py` | Editor | formula tests on a hand-made shot list and beats file (ALL PASS 2026-12-07 on voice v2; the placeholder test counts the sentences in ../words.json; the end-card flag test now reads END_CARD_FROM instead of a fixed frame) |
| `build/scenelib.py` | Artist | copied from butterfly_cockroach at setup, unchanged (it still imports the kit's `musashi.py` and `mithridates.py`; `end_card` uses assets/unlearn_host_suit.jpg and UNLEARN). From now on the Artist owns it. |
| `build/shots*.py` | Artist(s) | one function per shot, `SHOTS = {shot_id: draw_fn}` |

## The meeting point

```python
def draw_fn(c, f, st):
    """Draw the shot picture for global frame f onto skia canvas c (1080x1920), WITHOUT captions.
      st["id"]        shot id as written in the shot list (int or str; SHOTS keys are matched as strings)
      st["lf"]        local frame (f - f0);  st["f0"], st["f1"]
      st["shot"]      the shot's dict from the shot list (read only)
      st["beats"]     True if the beats file has this shot, False while it runs on shot-list defaults
      st["end_card"]  True on the end-card shot (frames 5441-5518)
      st["camera"]    scale, cx, cy, rot (+ any keyed channel: pan_x, pan_y, blur); smooth, every frame
      st["shake"]     (dx, dy) px: apply through scenelib.camera(c, st)
      st["actors"]    {actor_id: shot-list fields + every keyed channel (see Motion model), loops added,
                       "drawing": the drawing id to show (stepped, swapped, never interpolated),
                       "blink": bool, "eyes", "mouth", "held_f": the grid frame the drawing-level channels were read at}
      st["overlays"]  {overlay_id: "on", "p" (entrance progress, can exceed 1: popin peaks at 1.10), "alpha", keyed values}
      st["light"], st["bg"], st["travel"], st["freeze"]
    """
```

- Before a beats entry exists for a shot, `st` runs on shot-list defaults: the camera drifts linearly `zoom_from` -> `zoom_to` about `about`; actors are the shot list's actors (a shot without actors: the Artist draws from the shot's own fields and `drawings`); overlays {}; light {}; shake (0, 0). Shot functions must draw a sensible still from these defaults (`.get(key, default)` everywhere; an overlay missing from `st["overlays"]` is off).
- The renderer applies nothing itself except the grade, the caption and the encode. Camera and shake are applied by the shot function through `scenelib.camera(c, st)`, so foreground layers and screen-fixed tags can be drawn outside it.
- Shot functions are deterministic for a given (f, st). Average under about 60 ms a frame: places and each distinct drawing are drawn once into a kept image (scenelib's cache) and then only placed, moved and scaled. Draw at sub-pixel positions (float translate, linear filtering).
- Transitions (spins, whips) are overlays or camera keys inside the two shots, never a renderer feature.
- Do not draw captions; keep the caption band (y 1290-1440, 1470 under an enlarged line) free of faces, hands and key props.
- **No grain, anywhere.** `scenelib.finish()` no longer adds grain (its grain arguments are ignored); `GRAIN_ON` is False and is not read.
- **Colour**: `build/grade.py` grades every shot after the shot function and before the caption. Look-up order: `grade.SHOT_CRAB[str(id)]` (the Editor's table, empty for now), then the shot list's `grade` or `mood` field if it names a mood in `grade.MOODS`, then a place keyword, then `neutral`. Do not grade inside a shot.
- **End card**: every frame from 5441 belongs to the end-card shot (id `end`, or the id of a shot-list shot that starts exactly at 5441). With no shot function for it the renderer draws `scenelib.end_card` (host photo `assets/unlearn_host_suit.jpg` in the gold ring, UNLEARN, FOLLOW FOR MORE STORIES LIKE THIS) on its teal ground. The voice says "Follow for more."; the card's printed line still reads FOLLOW FOR MORE STORIES LIKE THIS (Artist: change it if it should match the voice). Never graded; no caption word from 5441 (CTA phrase 54 hidden).
- **Gaps**: frames no shot covers are blue-grey cards "NOT IN THE SHOT LIST"; the timeline never fails on them.
- `grade` must be build/grade.py, never `agents/artist/kit/grade.py`. render.py registers build/grade.py as `grade` before anything imports it; a test script of your own run from another folder should put build/ first on sys.path.

## Motion model (agents/REFERENCE_MOTION_RULES.md, 2026-12-05) - what the timeline evaluates

Full formulas and key formats: `../beats_spec.md` section M. In short:

| Thing | How it is keyed | How it is evaluated |
|---|---|---|
| **Drawing swap** | actor key `{"f": L, "drawing": "<id>"}` (parts: `"<part>.drawing"`) | stepped: the new drawing from its frame, no in-between, never a blend |
| **Held on twos/threes** | `actors[id].on` = 1, 2 or 3 (default `meta.on`, default **2**); `on_from` (default the shot's f0); `smooth` (default `x, y, dx, dy, alpha`) | every channel of the actor not in `smooth`, plus its loops, blinks and mouth, is read on the grid `on_from + k*on`, **rounded up**: a key off the grid shows 1-2 frames early, never late. Put keys on the grid to land exactly. |
| **Drawing cycle** | `{"f": F, "drawing": ["a", "b", "c"], "cycle_on": 3, "once": false}` | one drawing every `cycle_on` frames from F, looping (or held on the last with `once`) |
| **Snap (overshoot)** | on the swap key: `"snap": {"by": o or {channel: o}, "frames": 4-8}` | lands `o` past the rest value (past = the direction it travelled; as signed when it did not move), settles `o * (1 - t/n)^3` over n frames |
| **Pop-in** | overlay `"in": {"kind": "popin"}` (6 f, 10 %); actor channel `scale` keyed 0 -> 1 with `"ease": "pop:0.10"` | 0 -> 1.10 at 2/3 of the move -> 1.0; over 6 f: 1.10 on frame 4, 1.0 on frame 6 |
| **Camera shake** | shot `"shake": [{"f", "frames": 3-8, "amp_px": 10-15}]` | decaying jitter added to `st["shake"]`; outside 10-15 px or 3-8 f is warned |
| **Bump** | `{"f", "kind": "bump", "frames": 1, "dx", "dy"}` | one-frame directional push (e.g. the 15 px slam at f406) |
| **Secondary motion** | `actors[id].follow = {"hair.rot": {"from": "head.rot", "lag": 2-6, "gain": 1}}` | the channel trails its source by `lag` frames |
| **Blink** | `{"f", "frames": 3, "half": false}` | shut for all 3 frames (the reference blink); without `half` the old 6-frame half/shut/half |
| **Smooth** | camera keys, actor `x y dx dy alpha` (sliding layers), overlays, light | eased at 60 fps as before (linear, out_cubic, in_cubic, in_out_cubic, out_back:o, pop:o) |

Superseded for this video: the Emu War rule "every pose change is an 8-14 f eased blend" (beats_spec Emu War section 8). Pose changes are swaps; `pose_b`/`blend` still evaluate if keyed but should not be used on figures.

## Renderer commands (Editor), run from video/army

```
python build/render.py sample [n]                          the 15 s sample: frames 0..1171, n processes, then the join and the file checks -> build/out/crab_sample.mp4
python build/render.py still <frame> <out.png>             one frame, with caption
python build/render.py sheet <out.jpg> [--range F0 F1]     middle frame of every shot (inside the range)
python build/render.py strip <f0> <f1> <step> <out.jpg>    frames of one move
python build/render.py part <f0> <f1> <out.mp4>            video part f0..f1-1, no sound
python build/render.py run <n> [--range F0 F1]             one part per shot (clipped to the range), n processes, skips parts up to date
python build/render.py join <out.mp4> [--range F0 F1]      join parts tiling the range + narration.wav cut to the same frames, final export settings, file checks
python build/render.py capcheck <video.mp4>                caption arrivals in a full-length file against captions.json and words.json
options: --grey  --nocap  --force  --nograde  --cards  --parts DIR  --shotlist PATH  --beats PATH
python build/test_timeline.py
```
Every command grades the picture (build/grade.py) after the shot and before the caption. A part for export never draws a placeholder card (it stops); `--cards` allows them in a test. No caption word from the end card's first frame (phrase 54, the CTA, hidden).


## Grade table entries
| shots | grade.SHOT_CRAB | who | why |
|---|---|---|---|
| 21-33 | None (not graded by grade.py) | Artist C, 2026-12-09 | graded once in the bake (cast_C.finish, fixed curve per shot); grading again doubled the contrast. Editor: change only together with Artist C. |
