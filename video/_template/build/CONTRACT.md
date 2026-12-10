# Build contract: who writes what, and how the pieces meet (genius_habits)

Video: genius_habits (UNLEARN, "Five weird habits that might mean you're secretly a genius"), 1080x1920, 60 fps, **4383 frames (0..4382)** = 73.050 s x 60 from `../narration.wav` (voice v2, locked; `../timing.md`; word frames in `../words.json`, 187 words, 21 sentences; captions in `../captions.json`, 74 phrases). End card (UNLEARN, the crab_pulls card) from **frame 4233** ("Follow Unlearn for more like this." starts at 70.559 s) to the last frame. **Check render: frames 0..1782** (`timeline.SAMPLE_END = 1783` = "Number three"); the user asked for the full video directly, so this is for the lead's own gate only, never sent.

Copied from video/crab_pulls/build/ on 2026-12-09 by the Director (render.py, timeline.py, captions.py, grade.py, scenelib.py, test_timeline.py, this contract); none of its shot or cast modules, no cache, no out. Env names are `GENIUS_SHOTLIST` / `GENIUS_BEATS`; the grade table is `grade.SHOT_GENIUS` (every story shot 1-42 = None: baked by its artist). The output of `render.py sample` is build/out/genius_sample.mp4. Tested 2026-12-09: `test_timeline.py` ALL PASS; `still` (grey and end card); `run 2 --grey --range 0 188` + `join --range 0 188` work (the short clip fails only the loudness checks, as expected for 3 s).

**Inputs ready:** `../words.json`, `../captions.json`, `../timing.md` (Editor), `../shotlist_full.json` + `../shotlist.md` (Director, 43 shots tiling 0..4383), `../artist_requests.md`, `../motion_notes.md` (Director -> Choreographer). **Still to come:** `../beats_full.json` (Choreographer; until then every shot runs on shot-list defaults: actors' `drawing` at the cut, beats' `set` swaps, camera `zoom_from -> zoom_to` about `about`, overlays from `at_frame` or the cut).

## Changes from the crab_pulls contract (what is new for this video)

1. **Shared cast file: `build/genius_cast.py`, owned by Artist A** (A writes, B and C import read-only and ask A for changes). Holds: the hero (ball head, tuft, pencil behind the right ear, teal hoodie with mustard drawstrings, joggers; any yaw/pitch; faces, mouths, blinks; hood stages; smile sizes 1-4), the cat (real ginger-and-white shorthair: sit, loaf, walk, leap, curl, chatter, slow blink, any view), the bedroom as ONE 3D layout with a `Cam` (desk + lamp, window + alley + neighbour's window, bed + bed wall, drawers, the chair / clothes mountain, door, sofa corner) and a time-of-day argument (`night_lamp`, `morning`, `overcast`, `night_bulbs`, `dusk`, `blue_hour`, `night_moon`), the fairy-light string `bulbs(n_lit, sock=False, flicker=None, charge=None)`, and the source-tag plate `source_tag(c, text, p)`. Built on `agents/artist/kit/depthlight.py` and, where useful, copied helpers from `video/crab_pulls/build/crab_cast.py` (Cam, head(), arm/ball hand, form shading) - copy into genius_cast.py, never import from the crab folder.
2. **Per-artist files:** `build/cast_B.py` (owl, clones + skeleton, tiny hero/cat, phone, time card, head-room, the block), `build/cast_C.py` (four friends, party room, sofa props, quiet-window props); shot modules `build/shots_A.py` (shots 1-13), `build/shots_B.py` (14-27, 42), `build/shots_C.py` (28-41; the end card stays the renderer default). Caches `build/cache_A/`, `cache_B/`, `cache_C/` (kept images keyed on source + inputs, as in crab).
3. **Grade:** each artist bakes ONE fixed grade per shot inside its kept images (the shot list's `mood` names it; the depthlight light pass: source behind, glow, haze, rays, rim, warm front fill; deep blacks, warm shadows). `grade.SHOT_GENIUS` = None for 1-42, so `build/grade.py` never grades a story shot twice; the end card is never graded. One tone fit per shot, never per state (crab: per-state fits flickered).
4. **Overlays in the shot list** (`shot["overlays"]`): `source_tag` (screen-fixed, top band x 80 y 236, cap 38 px; `at_frame` on the shot it enters in, `from_cut` on the shots it is carried over: draw it OUTSIDE `scenelib.camera`, with no new entrance), `speech_bubble_icon` (6: key icon, no text), `time_card` (18: "1:07 AM"). The timeline turns them on from `at_frame` or the cut until the Choreographer's beats exist.
5. **State per shot** (`shot["state"]`): `bulbs` (0-5, never goes back), `bulb_note`, `cat_habit`. Draw the bulb string from it; the beats' `set` with id `bulbs` swaps `lit_N`, `lit_2_sock`, `lit_4_flicker`, `charge_5`.
6. **Hard cuts only**: no transitions; the push into the ear (16) is a camera key (zoom 1 -> 6 about (700, 740), 20 f eased in from f1682) inside shot 16.
7. **Caption band y 1290-1440, safe box x 60-960, y 210-1600** (the shot list's `caption_band` and `safe_box`). Scan every frame for pure-black rows before delivery (crab lesson). Range re-renders use whole-shot ranges (F1 exclusive).

## Files

| File | Owner | What |
|---|---|---|
| `../shotlist_full.json`, `../shotlist.md`, `../artist_requests.md`, `../motion_notes.md` | Director | shots, frames, what is in each; written by `../work/director_shotlist_full.py` + `genius_shots.py` (re-run after any words.json change) |
| `../beats_full.json` | Choreographer | per-shot keyframe tracks (formats: video/musashi/beats_spec.md section M) |
| `../captions.json`, `../words.json`, `../words.txt`, `../timing.md` | Editor | caption phrases, word frames, red words, 1.5x lines |
| `build/timeline.py` | Editor | the shot list + beats evaluated per frame; END_CARD_FROM 4233, TOTAL_DEFAULT 4383, SAMPLE_END 1783 |
| `build/render.py` | Editor | frame loop, grade, captions, ffmpeg pipe, stills, sheets, strips, parts, join, sample |
| `build/captions.py` | Editor | the caption for a frame (pop 80/110/103/100 %, word gap = space x 0.9 + 12 px) |
| `build/grade.py` | Editor | the grade engine unchanged; `SHOT_GENIUS` = None for 1-42 (baked) |
| `build/test_timeline.py` | Editor | formula tests (ALL PASS 2026-12-09 on this video's words.json) |
| `build/scenelib.py` | Artist A | copied from crab_pulls unchanged (`camera(c, st)`, `end_card`, cache helpers) |
| `build/genius_cast.py` | Artist A | the shared cast and set (see change 1) |
| `build/cast_B.py`, `build/cast_C.py` | Artists B, C | their own cast and sets |
| `build/shots_A.py`, `shots_B.py`, `shots_C.py` | Artists A, B, C | one function per shot, `SHOTS = {shot_id: draw_fn}` |

## The meeting point

```python
def draw_fn(c, f, st):
    """Draw the shot picture for global frame f onto skia canvas c (1080x1920), WITHOUT captions.
      st["id"]        shot id as written in the shot list (int or str; SHOTS keys are matched as strings)
      st["lf"]        local frame (f - f0);  st["f0"], st["f1"]
      st["shot"]      the shot's dict from the shot list (read only)
      st["beats"]     True if the beats file has this shot, False while it runs on shot-list defaults
      st["end_card"]  True on the end-card shot (frames 4233-4382)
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
- **End card**: every frame from 4233 belongs to the end-card shot (id `end`, or the id of a shot-list shot that starts exactly at 4233). With no shot function for it the renderer draws `scenelib.end_card` (host photo `assets/unlearn_host_suit.jpg` in the gold ring, UNLEARN, FOLLOW FOR MORE STORIES LIKE THIS) on its teal ground. The voice says "Follow Unlearn for more like this."; the card's printed line reads FOLLOW FOR MORE STORIES LIKE THIS (the crab_pulls card, kept by the lead; Artist C changes it only if the lead asks). Never graded; no caption word from 4233 (CTA phrases 72-74 hidden).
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

## Renderer commands (Editor), run from video/genius_habits

```
python build/render.py sample [n]                          the check render (hook, #5, #4): frames 0..1782, n processes, then the join and the file checks -> build/out/genius_sample.mp4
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
Every command grades the picture (build/grade.py) after the shot and before the caption. A part for export never draws a placeholder card (it stops); `--cards` allows them in a test. No caption word from the end card's first frame (phrases 72-74, the CTA, hidden).



## Grade table entries
| shots | grade.SHOT_GENIUS | who | why |
|---|---|---|---|
| 1-42 | None (not graded by grade.py) | Director, 2026-12-09 (crab lesson) | every artist bakes one fixed grade per shot; grading again doubled the contrast in crab_pulls. Change only together with the shot's artist. |

## Notes from Artist A (genius_cast.py)
- 2026-12-09: `build/genius_cast.py` is usable; model sheet `work/cast_sheet_genius.jpg` (made by `work/cast_sheet.py`). B and C can start.
  - Hero: `hero(p, hx, hy, r, yaw, pitch, HSPEC(...), L, rd, arms=[dict(sh='near'|'far'|(x,y), hand=(x,y), bend, hold=fn, front)], tuft_flat, swing)`; head alone `hero_head(...)`; sleeves `harm(...)`; pencil `pencil_2d`. yaw + turns the face to screen right; pitch + = seen from above. Rear 3/4 = yaw about +-140 (ear + pencil + tuft + hood show). The pencil is on the head's RIGHT ear (screen left at yaw 0). A lying head: draw upright into its own Plane, then `roll_plane(pl, ang, cx, cy)` with `unroll_light(L, ang)`.
  - Cat: `Cat(pose, head_yaw, head_pitch, eyes, look, lid, mouth, pupils, ears, paw, step).paint(pl, cam, L, rd, ink)`; poses sit, sit_paw, chatter, loaf, stand, walk, frozen, leap, curl, peek. Stage it in 2D with `cat_cam(view_yaw, view_pitch, cx, cy, px_per_unit, anchor)` (view_yaw 0 = its face to us, 90 = profile facing screen LEFT, -90 facing RIGHT; cat units: head radius 1, sitting height about 4.8).
  - Bedroom: `Bedroom(chair=True, sofa=True).render(Cam(eye, target, f=..), tod, n_lit=..., scale=1|2)` -> dict(img, id, depth, P, N); tod in `TOD` (night_lamp, morning, overcast, night_bulbs, dusk, blue_hour, night_moon). Layout constants at the top of the bedroom section (RX, RY, RZ, WIN, NWIN, ALLEY_Z, LAMP_BULB, BULB_Z, STRING). A render at scale 1 takes 9-20 s: keep it (Keeper). Bulb 1 is at the WINDOW end of the string, bulb 5 over the sofa.
  - `bulbs(pl, cam, n_lit, sock, charge, lit_set)` -> glows [(x, y, r, k)] for the light pass; `source_tag(c, text, p)` screen-fixed; `clothes_mountain(pl, cam, base, height)` -> summit point.
  - Finish: `light_pass(img, L, occl)`, `grade_params(img, median)` once per shot on the reference state, `finish(img, L, prm, occl)`; `Keeper(folder).kept(name, fn, *extra)` / `.json(...)`.
