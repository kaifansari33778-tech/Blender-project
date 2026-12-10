# Build contract: who writes what, and how the pieces meet (crow_resentment)

Video: crow_resentment (UNLEARN, "The Crow That Couldn't Let Go"), 1080x1920, 60 fps, **4979 frames (0..4978)** = 82.983 s x 60 from `../narration.wav` (voice v1, locked 2026-12-09; `../timing.md`; word frames in `../words.json`, 201 words, 22 sentences; captions in `../captions.json`, 78 phrases). End card (the standard UNLEARN card, `scenelib.end_card`) from **frame 4804** (the spoken "Follow", word 195) to the last frame. **Check render: frames 0..1425** (`timeline.SAMPLE_END = 1426` = "Days"); the user asked for the full video directly, so this is for the lead's own gate only, never sent.

Copied from video/genius_habits/build/ on 2026-12-09 by the Director (render.py, timeline.py, captions.py, grade.py, scenelib.py, test_timeline.py, this contract); none of its shot or cast modules (genius_cast.py, cast_B.py, cast_C.py, cc_base_C.py, shots_*.py, cover.py), no cache, no out. Env names are `CROW_SHOTLIST` / `CROW_BEATS`; the grade table is `grade.SHOT_CROW` (every story shot 1-49 = None: baked by its artist). The output of `render.py sample` is build/out/crow_sample.mp4. Fonts: every font resolves through `agents/artist/kit/doodle.py` (`doodle.face(<file name>)`, `doodle.FONTS` = project `fonts/` on Linux); no `C:/Windows/Fonts` path in this folder. Tested 2026-12-09: `test_timeline.py` ALL PASS; `still` 270 / 3500 / 4900 (stub cards, source tags, the end card with no caption); `run 2 --range 0 159` + `join --range 0 159` work (the 2.65 s clip fails only the loudness check, as expected).

**Inputs ready:** `../words.json`, `../captions.json`, `../timing.md` (Editor), `../shotlist_full.json` + `../shotlist.md` (Director, 49 story shots + the end card tiling 0..4979; written by `../work/director_shotlist_full.py` + `../work/crow_shots.py`), `../artist_requests.md`, `../motion_notes.md` (Director -> Choreographer). **Still to come:** `../beats_full.json` (Choreographer; until then every shot runs on shot-list defaults: actors' `drawing` at the cut, beats' `set` swaps, camera `zoom_from -> zoom_to` about `about`, overlays from `at_frame` or the cut).

## What is new for this video (against the genius_habits contract)

1. **Shared cast file: `build/crow_cast.py`, owned by Artist A** (A writes, B and C import read-only and ask A for changes). Holds: the CROW (a real crow: perched calm, stake-out hunch, the LOCK-ON in every camera, head turns, membrane sweep, dive, landing, eye ECU; condition stages sleek / hunched / puffed / thin / frost_thin / dead), the BOY (ball head, red bobble cap, mustard raincoat or jumper), the YARD as ONE 3D layout with named cameras (`STAKEOUT_CAM`, `OAK_HIGH`, `LAWN_LOW`, `POST_TOP`, `DOORSTEP`) and six season states (autumn, late_autumn, first_snow, winter, winter_night, frozen_morning), THE STONE (visible / under snow / revealed), the jay, sparrows, roost flock, worm, snail, the shared palette `PAL`, and the source-tag plate `source_tag(c, text, p)`. **Now a Director stub** holding only `PAL`, the camera names and a stub `source_tag`; A replaces it (keep `PAL` values: one palette for the shared yard across all artists).
2. **Per-artist files:** `build/cast_B.py` (B's own props: leaves, snow layers and caps, feeder, backlight burst, night yard), `build/cast_C.py` (the holder, mum and dad, the cafe friends, the kitchen, the cafe, the grey replay figure); shot modules `build/shots_A.py` (shots 1-12), `build/shots_B.py` (13-30), `build/shots_C.py` (31-49; the end card stays the renderer default). Caches `build/cache_A/`, `cache_B/`, `cache_C/`. **Now Director stubs:** every shot draws a placeholder card (`build/placeholder.py`: shot number, angle, idea, source tags). Delete `placeholder.py` when no shot uses it; the lead greps for "placeholder" before the final join.
3. **Grade:** each artist bakes ONE fixed grade per shot inside its kept images (the shot list's `mood` names it, `cr_*`); `grade.SHOT_CROW` = None for 1-49, so `build/grade.py` never grades a story shot twice; the end card is never graded. One tone fit per shot, never per state; clamp the black point at .05 or lower, gamma about .45-2.6; restore the crow's sheen and the red cap inside their outlines (genius lesson). Night shots (27-30, 36-42, 44, 46-47): mean brightness 30 or more.
4. **Overlays in the shot list** (`shot["overlays"]`): `source_tag` only (screen-fixed, top band x 80 y 236, cap 38 px; `at_frame` on the shot it enters in, `from_cut` on the shots it is carried over: draw it OUTSIDE `scenelib.camera`, with no new entrance). Three tags: Marzluff et al., 2010 (f264-380), Nolen-Hoeksema et al., 2008 (f3468-3784), Witvliet et al., 2001 (f3799-4052).
5. **State per shot** (`shot["state"]`): `season`, `crow` (condition), `stone`, `snow_cap_px` (22-24), `holder`. The generator fails if season or condition ever goes back.
6. **Hard cuts only**: no transitions. The death is a hard cut on "fell" (f2990) to a new drawing (shot 32). The 1.2 s beat after "revenge." (f2290-2402) is in the voice: shot 25 holds still from f2360.
7. **Caption band y 1290-1440, safe box x 60-960, y 210-1600** (the shot list's `caption_band` and `safe_box`). Scan every frame for pure-black rows before delivery. Range re-renders use whole-shot ranges (F1 exclusive).
8. **Captions over the end card:** none. The CTA phrases 76-78 start at 4804 and captions.py hides every phrase from the end card's first frame (Director's choice, the Editor's suggestion; no override in the shot list).

## Files

| File | Owner | What |
|---|---|---|
| `../shotlist_full.json`, `../shotlist.md`, `../artist_requests.md`, `../motion_notes.md` | Director | shots, frames, what is in each; written by `../work/director_shotlist_full.py` + `crow_shots.py` (re-run after any words.json change) |
| `../beats_full.json` | Choreographer | per-shot keyframe tracks (formats: video/musashi/beats_spec.md section M) |
| `../captions.json`, `../words.json`, `../words.txt`, `../timing.md` | Editor | caption phrases, word frames, red words, 1.5x lines |
| `build/timeline.py` | Editor | the shot list + beats evaluated per frame; END_CARD_FROM 4804, TOTAL_DEFAULT 4979, SAMPLE_END 1426 |
| `build/render.py` | Editor | frame loop, grade, captions, ffmpeg pipe, stills, sheets, strips, parts, join, sample |
| `build/captions.py` | Editor | the caption for a frame (pop 80/110/103/100 %, word gap = space x 0.9 + 12 px) |
| `build/grade.py` | Editor | the grade engine unchanged; `SHOT_CROW` = None for 1-49 (baked) |
| `build/test_timeline.py` | Editor | formula tests (ALL PASS 2026-12-09 on this video's words.json) |
| `build/scenelib.py` | Artist A | copied from genius_habits unchanged (`camera(c, st)`, `end_card`, cache helpers) |
| `build/crow_cast.py` | Artist A | the shared cast and set (see 1); Director stub until A delivers |
| `build/cast_B.py`, `build/cast_C.py` | Artists B, C | their own cast and sets (to be written) |
| `build/shots_A.py`, `shots_B.py`, `shots_C.py` | Artists A, B, C | one function per shot, `SHOTS = {shot_id: draw_fn}`; Director stubs (placeholder cards) until replaced |
| `build/placeholder.py` | Director | stub card; delete when unused |

## The meeting point

```python
def draw_fn(c, f, st):
    """Draw the shot picture for global frame f onto skia canvas c (1080x1920), WITHOUT captions.
      st["id"]        shot id as written in the shot list (int or str; SHOTS keys are matched as strings)
      st["lf"]        local frame (f - f0);  st["f0"], st["f1"]
      st["shot"]      the shot's dict from the shot list (read only)
      st["beats"]     True if the beats file has this shot, False while it runs on shot-list defaults
      st["end_card"]  True on the end-card shot (frames 4804-4978)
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
- **Colour**: `build/grade.py` grades every shot after the shot function and before the caption. Look-up order: `grade.SHOT_CROW[str(id)]` (the Editor's table, empty for now), then the shot list's `grade` or `mood` field if it names a mood in `grade.MOODS`, then a place keyword, then `neutral`. Do not grade inside a shot.
- **End card**: every frame from 4804 belongs to the end-card shot (id `end`). With no shot function for it the renderer draws `scenelib.end_card` (host photo in the gold ring, UNLEARN, FOLLOW FOR MORE STORIES LIKE THIS) on its teal ground. The voice says "Follow Unlearn for more stories like this."; the printed line matches. Never graded; no caption word from 4804 (CTA phrases 76-78 hidden).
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

## Renderer commands (Editor), run from video/crow_resentment

```
python build/render.py sample [n]                          the check render (hook + the obsession, shots 1-14): frames 0..1425, n processes, then the join and the file checks -> build/out/crow_sample.mp4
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
Every command grades the picture (build/grade.py) after the shot and before the caption. A part for export never draws a placeholder card (it stops); `--cards` allows them in a test. No caption word from the end card's first frame (phrases 76-78, the CTA, hidden).



## Grade table entries
| shots | grade.SHOT_CROW | who | why |
|---|---|---|---|
| 1-49 | None (not graded by grade.py) | Director, 2026-12-09 (crab lesson) | every artist bakes one fixed grade per shot; grading again doubled the contrast in crab_pulls. Change only together with the shot's artist. |

## Notes from Artist A (crow_cast.py)
- CAST_READY = True since 2026-12-10 00:12 UTC. The full API and the change log are the docstring at the top of build/crow_cast.py
  (the docstring is the authority; this is the summary). Cast sheet: sheets/cast_sheet.jpg (raw paint, no light pass).
- `Crow(pose, cond, head_yaw, head_pitch, head_roll, crest, brow, eyes, membrane, beak, snow_cap, frost, wing, seed, catch, look, species, hold)`
  `.paint(p, cam, L, rd, ink=9, rim=RIM_GOLD, M=None, rim_px=None, rim_k=1, detail=1)` -> self (.head_px, .eye_xy, .eye_r, .beak_tip, .mask,
  .hpt(X, Y, Z), ._W); `crow_cam(view_yaw, view_pitch, cx, cy, px_per_unit, anchor=(0, 3, 0), f=2400)`. poses perch | hunch | lockon | dive |
  fly | flare | lying; conds sleek | hunched | puffed | thin | frost_thin | dead. `crest` is a float: pass the beats' lock-on channel
  (0 -> 1.08 -> 1) straight in. species 'jay' | 'sparrow' (+ jay(), sparrow(), roost_crow()); hold 'acorn' | 'feather' | 'worm'.
- `boy(p, hx, hy, r, yaw, pitch, BSPEC(...), L, rd, ink, rim, bottom, arms=[...], legs=dict(...), cap=True, jumper=False, ...)`, `boy_head`,
  `bobble_cap(..., on_head=False)` (the flying cap), `coat_arm`, `stone`, `stone_smear`, `worm`, `snail`, `source_tag(c, text, p)`.
- `Yard().render(cam, season, tod=None|'overcast'|'dusk', stone, feeder, door, skip, curtain, ...)` -> dict(img raw, occl, sun, pts);
  cameras `Yard.cam(name)` (STAKEOUT_CAM, OAK_HIGH, LAWN_LOW, POST_TOP, DOORSTEP, LANE_NIGHT) and `Yard.cam_at(eye, target, f)`;
  `Yard.crow_anchor(cam)` for a crow standing on the post in world scale. A yard render is ~3 s (10-30 s when the CPUs are shared):
  keep it (shots_A.yard_img caches it as .npy).
- Shot 5 (STAKEOUT_CAM) lays the crow NOT in world scale but as a near-lens figure: `crow_cam(-146, 14, 262, 1470, 165, anchor=(0, 0, 0))`
  (feet at screen (262, 1470), 165 px per crow unit, seen from behind-right, head turned right toward the door: perch head_yaw -70,
  hunch head_yaw -76 / head_pitch -8), with the post drawn by shots_A.post2d(p, 270, 1506, 2000, 220, ..., persp=.1) and the yard rendered
  with skip=('post',). B's 13 / 15 / 30 should copy these numbers to match.
- The open door in a Yard render shows a flat tan hall: paint shots_A.hall(p, cam) over it (a dim warm hall, stair rail, lamp glow).
