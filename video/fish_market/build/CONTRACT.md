# Build contract: who writes what, and how the pieces meet (fish_market)

Video: fish_market (UNLEARN, "Your Friends Are a Room Too"), 1080x1920, 60 fps, **3348 frames (0..3347)** = 55.800 s x 60 from `../narration.wav` (voice v2, locked 2026-12-10; `../timing.md`; word frames in `../words.json`, 153 words, 21 sentences; captions in `../captions.json`, 59 phrases). End card (the standard UNLEARN card, `scenelib.end_card`) from **frame 3189** (the spoken "Follow", word 148) to the last frame, with no caption over it. **Check render: frames 0..867** (`timeline.SAMPLE_END = 868` = "You"); the user asked for the full video directly, so this is for the lead's own gate only, never sent.

Copied from video/crow_resentment/build/ on 2026-12-10 by the Director (render.py, timeline.py, captions.py, grade.py, scenelib.py, test_timeline.py, this contract); none of its cast or shot modules (crow_cast.py, cast_B.py, cast_C.py, cc_base_C.py, cutil_C.py, shots_*.py, cover.py), no cache, no out. Env names are `FISH_SHOTLIST` / `FISH_BEATS`; the grade table is `grade.SHOT_FISH` (every story shot 1-31 = None: baked by its artist). The output of `render.py sample` is build/out/fish_sample.mp4. Fonts: every font resolves through `agents/artist/kit/doodle.py` (`doodle.face(<file name>)`, project `fonts/` on Linux); no `C:/Windows/Fonts` path in this folder. Tested 2026-12-10: `test_timeline.py` ALL PASS; `still` 230 / 2000 / 3250 with `--cards` (stub cards, the proverb and Mas & Moretti tags, the end card with no caption); `run 2 --range 0 185 --cards` renders; `join` correctly REFUSES parts that hold placeholder cards (it exports only real shots).

**Inputs ready:** `../words.json`, `../captions.json`, `../timing.md` (Editor), `../shotlist_full.json` + `../shotlist.md` (Director, 31 story shots + the end card tiling 0..3348; written by `../work/director_shotlist_full.py` + `../work/fish_shots.py`), `../artist_requests.md`, `../motion_notes.md` (Director -> Choreographer). **Still to come:** `../beats_full.json` (Choreographer; until then every shot runs on shot-list defaults: actors' `drawing` at the cut, beats' `set` swaps, camera `zoom_from -> zoom_to` about `about`, overlays from `at_frame` or the cut).

## What is new for this video (against the crow_resentment contract)

1. **Shared cast file: `build/fish_cast.py`, owned by Artist A** (A writes, B and C import read-only and ask A for changes). Holds: the HERO (curly dark hair, mustard hoodie; looks `plain` and `builder`), THE NOTEBOOK (kraft, black elastic, cover MY 5-YEAR PLAN, states clean / drop / spritz / ring / sketched / full, open spreads), the fishmonger, the two perfume assistants, the complainer trio, the builder trio, the newcomer, the WORKSHOP as ONE 3D layout with named cameras (`WS_BENCH_LOW`, `WS_BENCH_HIGH`, `WS_BOARD_LOW`, `WS_TOP`, `WS_DOOR`), the shared palette `PAL`, and the helpers kept from crow_resentment: `Keeper` / `put` / `sprite_of` (the kept-picture cache), `grade_params` / `grade_fixed` / `finish` / `light_pass`, `grade_clamp` (black <= .05, gamma .45-2.6), `keep_mix` (painted colours mixed back inside a mask after the warm grade), `restore`, `source_tag(c, text, p)`. **Now a Director stub** (`CAST_READY = False`) with `PAL`, `WORKSHOP_CAMS`, `NOTEBOOK_STATES` and the helpers; A adds the cast under the names in its docstring (keep `PAL` values: one palette per shared place across all artists).
2. **Per-artist files:** `build/cast_B.py` (B: the perfume shop, the office and colleagues, the street of rooms, the cafe), `build/cast_C.py` (C's workshop props: glue gun, soldering iron and glow, the whiteboard circle, page art); shot modules `build/shots_A.py` (shots 1-4, 24), `build/shots_B.py` (5-15, 30), `build/shots_C.py` (16-23, 25-29, 31); the end card stays the renderer default. Caches `build/cache_A/`, `cache_B/`, `cache_C/`. **Now Director stubs:** every shot draws a placeholder card (`build/placeholder.py`: shot number, angle, idea, source tags). Delete `placeholder.py` when no shot uses it; the lead greps for "placeholder" before the final join.
3. **Grade:** each artist bakes ONE fixed grade per shot inside its kept images (the shot list's `mood` names it, `fm_*`); `grade.SHOT_FISH` = None for 1-31, so `build/grade.py` never grades a story shot twice; the end card is never graded. One tone fit per shot, never per state; `grade_clamp`; `keep_mix` the assistants' black uniforms, the black elastic, the dog, the mustard hoodie and the kraft notebook (crow lesson: a warm grade turns them brown). Night (2) and dusk (25-31) keep 45 %+ of the day's mean brightness (fit light changes in linear light: 2, 7, 14).
4. **Overlays in the shot list** (`shot["overlays"]`): `source_tag` only (screen-fixed, top band x 80 y 236, cap 38 px; `at_frame` on the shot it enters in, `from_cut` on the shots it is carried over: draw it OUTSIDE `scenelib.camera`, with no new entrance). Six tags: Based on an old proverb (f200-431), Hatfield et al., 1993 (f1143-1266), Schwartz-Mette & Rose, 2012 (f1281-1455), Nanda & Sørensen, 2010 (f1808-1932), Mas & Moretti, 2009 (f1947-2220, the ONE tag over 30.0-34.3 s), Chartrand & Bargh, 1999 (f2235-2441). None from "So before" (f2441) on.
5. **State per shot** (`shot["state"]`): `notebook` (clean, drop, spritz, ring, sketched, full) and `look` (plain, builder). The generator fails if either ever goes back.
6. **Hard cuts only**: no transitions. The Gilligan cut 1 -> 2 on "night." (f125, same camera, same hero drawing). Shot 15 is ONE continuous camera pan (`pan_x` on a 2.4x wide panorama) settling on "four." (f1516). The 1.2 s beat after "sticks." (f2344-2441) is in the voice: shot 24 holds the shrug-smile through it.
7. **Caption band y 1290-1440, safe box x 60-960, y 210-1600** (the shot list's `caption_band` and `safe_box`). Scan every frame for pure-black rows before delivery. Range re-renders use whole-shot ranges (F1 exclusive).
8. **Captions over the end card:** none. The CTA phrases 58-59 start at 3189 and captions.py hides every phrase from the end card's first frame (lead).

## Files

| File | Owner | What |
|---|---|---|
| `../shotlist_full.json`, `../shotlist.md`, `../artist_requests.md`, `../motion_notes.md` | Director | shots, frames, what is in each; written by `../work/director_shotlist_full.py` + `fish_shots.py` (re-run after any words.json change) |
| `../beats_full.json` | Choreographer | per-shot keyframe tracks (formats: video/musashi/beats_spec.md section M) |
| `../captions.json`, `../words.json`, `../words.txt`, `../timing.md` | Editor | caption phrases, word frames, red words, 1.5x lines |
| `build/timeline.py` | Editor | the shot list + beats evaluated per frame; END_CARD_FROM 3189, TOTAL_DEFAULT 3348, SAMPLE_END 868 |
| `build/render.py` | Editor | frame loop, grade, captions, ffmpeg pipe, stills, sheets, strips, parts, join, sample |
| `build/captions.py` | Editor | the caption for a frame (pop 80/110/103/100 %, word gap = space x 0.9 + 12 px) |
| `build/grade.py` | Editor | the grade engine unchanged; `SHOT_FISH` = None for 1-31 (baked) |
| `build/test_timeline.py` | Editor | formula tests (ALL PASS 2026-12-10 on this video's words.json) |
| `build/scenelib.py` | Artist A | copied from crow_resentment unchanged (`camera(c, st)`, `end_card`, cache helpers) |
| `build/fish_cast.py` | Artist A | the shared cast, the notebook, the workshop layout, PAL and helpers (see 1); Director stub until A delivers |
| `build/cast_B.py`, `build/cast_C.py` | Artists B, C | their own cast, props and sets (to be written) |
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
      st["end_card"]  True on the end-card shot (frames 3189-3347)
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
- **Colour**: `build/grade.py` grades every shot after the shot function and before the caption. Look-up order: `grade.SHOT_FISH[str(id)]` (the Editor's table, empty for now), then the shot list's `grade` or `mood` field if it names a mood in `grade.MOODS`, then a place keyword, then `neutral`. Do not grade inside a shot.
- **End card**: every frame from 3189 belongs to the end-card shot (id `end`). With no shot function for it the renderer draws `scenelib.end_card` (host photo in the gold ring, UNLEARN, FOLLOW FOR MORE STORIES LIKE THIS) on its teal ground. The voice says "Follow UNLEARN for more like this."; the card prints UNLEARN and FOLLOW FOR MORE STORIES LIKE THIS (the standard card, lead). Never graded; no caption word from 3189 (CTA phrases 58-59 hidden).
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

## Renderer commands (Editor), run from video/fish_market

```
python build/render.py sample [n]                          the check render (shots 1-9): frames 0..867, n processes, then the join and the file checks -> build/out/fish_sample.mp4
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
Every command grades the picture (build/grade.py) after the shot and before the caption. A part for export never draws a placeholder card (it stops); `--cards` allows them in a test. No caption word from the end card's first frame (phrases 58-59, the CTA, hidden).




## Grade table entries
| shots | grade.SHOT_FISH | who | why |
|---|---|---|---|
| 1-31 | None (not graded by grade.py) | Director, 2026-12-10 (crab lesson) | every artist bakes one fixed grade per shot; grading again doubled the contrast in crab_pulls. Change only together with the shot's artist. |
