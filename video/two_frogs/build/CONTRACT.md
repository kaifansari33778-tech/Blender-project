# Build contract: who writes what, and how the pieces meet (two_frogs)

Video: two_frogs (UNLEARN, "The two frogs in the pit", a parable), 1080x1920, 60 fps, **5087 frames (0..5086)** = 84.783 s x 60 from `../narration.wav` (voice v1, locked; `../timing.md`; word frames in `../words.json`, 218 words, 31 sentences; captions in `../captions.json`, 86 phrases). End card (UNLEARN) from **frame 4905** ("Follow UNLEARN for more stories like this." starts at 81.764 s) to the last frame. **Check render: frames 0..1643** (`timeline.SAMPLE_END = 1644` = "But the second frog"); the user asked for the full video directly, so this is for the lead's own gate only, never sent.

Copied from video/genius_habits/build/ on 2026-12-10 by the Director (render.py, timeline.py, captions.py, grade.py, scenelib.py, test_timeline.py, this contract); none of its shot or cast modules (genius_cast.py, cast_B.py, cast_C.py, cc_base_C.py, shots_*.py), no cover.py (it hard-coded C:/Windows/Fonts; a two_frogs cover must use doodle.FONTS), no cache, no out. Env names are `TWOFROGS_SHOTLIST` / `TWOFROGS_BEATS`; the grade table is `grade.SHOT_TWOFROGS` (every story shot 1-47 = None: baked by its artist). The output of `render.py sample` is build/out/twofrogs_sample.mp4. Host photo: scenelib looks for `assets/unlearn_host_cta.jpg` (lead brief) and falls back to `assets/unlearn_host_suit.jpg` (the only one in this checkout). Tested 2026-12-10 on Linux (python3 3.13): `test_timeline.py` ALL PASS; `still 1100`, `still 2830`, `still 4950` (end card) and `part 1040 1100` work with the stub shot modules (about 45-60 ms a frame).

**Inputs ready:** `../words.json`, `../captions.json`, `../timing.md` (Editor), `../shotlist_full.json` + `../shotlist.md` (Director, 47 story shots + the end card tiling 0..5087), `../artist_requests.md`, `../motion_notes.md` (Director -> Choreographer). **Still to come:** `../beats_full.json` (Choreographer; until then every shot runs on shot-list defaults: actors' `drawing` at the cut, beats' `set` swaps, camera `zoom_from -> zoom_to` about `about`).

## Changes from the genius_habits contract (what is new for this video)

1. **Shared cast file: `build/frogs_cast.py`, owned by Artist A** (A writes, B and C import read-only and ask A for changes). Holds: frog 2 (leaf green, cream belly, gold eyes with horizontal pupils, brown mask stripe over the tympanum, orange webbed toes), frog 1 (dusty olive-grey, heavy lids), the six crowd frogs C1-C6 with every vocal-sac size (rest, shout, balloon; C1's empty bag), the pit as ONE 3D layout with a `Cam` and a sun-height argument (the story clock in each shot's `state.sun`), the Keeper, and 11's kept layered frame for 39 and 41. Real frogs: four legs, crouched, no hands.
2. **Per-artist files:** `build/cast_B.py` (the sun disc and silhouettes, the sun shaft, the wet print and drip), `build/cast_C.py` (the oak leaf, the four people with ball hands, the people's pit at dawn, the fern-height forest floor); shot modules `build/shots_A.py` (4-11, 22-24, 39-41), `build/shots_B.py` (12-21, 25-29), `build/shots_C.py` (1-3, 30-38, 42-47; the end card stays the renderer default). **Today they are stubs** (`build/stubs.py`: a mood-coloured placeholder with the shot id and named camera, through `scenelib.camera`); each artist replaces its own entries. Caches `build/cache_A/`, `cache_B/`, `cache_C/`.
3. **Grade:** each artist bakes ONE fixed grade per shot inside its kept images (the shot list's `mood` names it). `grade.SHOT_TWOFROGS` = None for every story shot, so `build/grade.py` never grades a story shot twice; the end card is never graded.
4. **No overlays, no on-screen words** (Memer: none; fact sheet: no source tags for a fable).
5. **State per shot** (`shot["state"]`): `sun` (degrees over the rim line; falls 14 -> 0 at the main turn 28, None for memory/payoff 37-41, the moral's dawn rises -5 -> 2), `f1_mud` (frog 1 in the mud 0-3), `wall` (frog 2's best height 0-1), `sacs`.
6. **Hard cuts only**: no transitions; the crane in 6 is a camera key (`pan_y` 0 -> -2600 px over 40 f from f549, over a tall wall drawing, over-scanned).
7. **Caption band y 1290-1440, safe box x 60-960, y 210-1600.** Scan every frame for pure-black rows before delivery. Range re-renders use whole-shot ranges (F1 exclusive).
8. **Linux:** fonts through `doodle.FONTS` / `doodle.face()` (assets/fonts stand-ins); never a hard-coded `C:/Windows/Fonts` path in build/.

## The meeting point

```python
def draw_fn(c, f, st):
    """Draw the shot picture for global frame f onto skia canvas c (1080x1920), WITHOUT captions.
      st["id"]        shot id as written in the shot list (int or str; SHOTS keys are matched as strings)
      st["lf"]        local frame (f - f0);  st["f0"], st["f1"]
      st["shot"]      the shot's dict from the shot list (read only)
      st["beats"]     True if the beats file has this shot, False while it runs on shot-list defaults
      st["end_card"]  True on the end-card shot (frames 4905-5086)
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
- **Colour**: `build/grade.py` grades every shot after the shot function and before the caption. Look-up order: `grade.SHOT_TWOFROGS[str(id)]` (None for every story shot: baked), then the shot list's `grade` or `mood` field if it names a mood in `grade.MOODS`, then a place keyword, then `neutral`. Do not grade inside a shot.
- **End card**: every frame from 4905 belongs to the end-card shot (id `end`, or the id of a shot-list shot that starts exactly at 4905). With no shot function for it the renderer draws `scenelib.end_card` (host photo `assets/unlearn_host_cta.jpg`, else `unlearn_host_suit.jpg`, in the gold ring, UNLEARN, FOLLOW FOR MORE STORIES LIKE THIS) on its teal ground. The voice says "Follow UNLEARN for more stories like this."; the card's printed line reads FOLLOW FOR MORE STORIES LIKE THIS (it matches). Never graded; no caption word from 4905 (CTA phrases 84-86 hidden).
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

## Renderer commands (Editor), run from video/two_frogs

```
python build/render.py sample [n]                          the check render (the fall, the crowd, frog 1 gives up): frames 0..1643, n processes, then the join and the file checks -> build/out/twofrogs_sample.mp4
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
Every command grades the picture (build/grade.py) after the shot and before the caption. A part for export never draws a placeholder card (it stops); `--cards` allows them in a test. No caption word from the end card's first frame (phrases 84-86, the CTA, hidden).



## Grade table entries
| shots | grade.SHOT_TWOFROGS | who | why |
|---|---|---|---|
| 1-47 | None (not graded by grade.py) | Director, 2026-12-10 (crab lesson) | every artist bakes one fixed grade per shot. Change only together with the shot's artist. |
