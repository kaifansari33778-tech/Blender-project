# Build contract: who writes what, and how the pieces meet (dog_farmer)

Video: dog_farmer (UNLEARN, the farmer and the dog: hedonic adaptation), 1080x1920, 60 fps, **5699 frames (0..5698)** = 94.983 s x 60 from `../narration.wav` (locked 2026-12-10; `../timing.md`; word frames in `../words.json`, 240 words, 24 sentences; captions in `../captions.json`, 105 phrases). End card (the standard UNLEARN card, `scenelib.end_card`) from **frame 5516** (the spoken "Follow", word 234) to the last frame, with no caption over it (CTA phrases 103-105 hidden). **Check render: frames 0..1457** (`timeline.SAMPLE_END = 1458` = "From"; hook, bridge and the rescue, shots 1-14); the user asked for the full video directly, so this is for the lead's own gate only, never sent.

Copied from video/fish_market/build/ on 2026-12-10 by the Director (render.py, timeline.py, captions.py, grade.py, scenelib.py, test_timeline.py, placeholder.py, this contract); none of its cast or shot code (fish_cast.py's fish cast, cast_B.py, cast_C.py, cc_base_C.py, cutil_C.py, cover.py, shots_*.py), no cache, no out, no parts, no work images. Env names are `DOG_SHOTLIST` / `DOG_BEATS`; the grade table is `grade.SHOT_DOG` (every story shot 1-52 = None: baked by its artist). The output of `render.py sample` is build/out/dog_sample.mp4. Fonts: every font resolves through `agents/artist/kit/doodle.py` (`doodle.face(<file name>)`, project `fonts/` on Linux); no `C:/Windows/Fonts` path in this folder. Tested 2026-12-10: `test_timeline.py` ALL PASS (placeholder test: 23 sentences before the CTA + end, end card at 5516); `still 250` (stub card for shot 3, the "A parable" tag, red BIT) and `still 5600` (the end card, no caption) render. Known caption warning for the Editor: phrase 31 'EVERY SINGLE EVENING' is 809 px wide (limit 800).

**Inputs ready:** `../words.json`, `../captions.json`, `../timing.md` (Editor), `../meme_plan.md` (Memer), `../shotlist_full.json` + `../shotlist.md` (Director, 52 story shots + the end card tiling 0..5699; written by `../work/director_shotlist_full.py` + `../work/dog_shots.py`), `../artist_requests.md`, `../motion_notes.md` (Director -> Choreographer). **Still to come:** `../beats_full.json` (Choreographer; until then every shot runs on shot-list defaults: actors' `drawing` at the cut, beats' `set` swaps, camera `zoom_from -> zoom_to` about `about`, overlays from `at_frame` or the cut).

## What is new for this video (against the fish_market contract)

1. **Shared cast file: `build/dog_cast.py`, owned by Artist A** (A writes, B and C import read-only, `import dog_cast as DC`, and ask A for changes in `build/requests_to_A.md`). Holds: the FARMER (flat cap, grey moustache, indigo shirt, brown vest, the red-and-white checked scarf), the DOG in every state, the MOTHER and the SON (A builds, C poses), THE DINNER, PLATED UP (`bowl`, `crate`, `cloth`, `basin`, `meat`, `bone` = a RAW large knuckle bone, `stack`), the `tiffin` with a tier count, THE FARMYARD + KENNEL + house step as ONE 3D layout (`Farmyard()`, cameras `YARD_CAMS`, light states `YARD_TOD`), THE RAIN ROAD (`RainRoad()`, `ROAD_CAMS`), the shared palette `PAL`, and the helpers kept from fish_market: `Keeper` / `put` / `sprite_of`, `grade_params` / `grade_fixed` / `finish` / `light_pass`, `grade_clamp` (black <= .05, gamma .45-2.6), `keep_mix`, `restore`, `source_tag(c, text, p)`, `cast_hash()`. **Now a Director stub** (`CAST_READY = False`, `FARMYARD_READY = False`, `ROAD_READY = False`): the helpers, `PAL`, `SECTION_BG`, the switch tuples and the camera / light-state names are real; every cast function and both layouts raise NotImplementedError until A delivers. Keep the `PAL` values: one palette per shared place across all artists.
2. **The bake key (fish lesson):** `DC.Keeper(folder, version, files=[...])` keys every kept picture on the hash of dog_cast.py + depthlight.py + the `files` given (never on modification times). B passes `files=[cast_B.py]`, C `files=[cast_C.py]`, so an edit to either their own file or A's shared file re-bakes. Caches `build/cache_A/`, `cache_B/`, `cache_C/`.
3. **Per-artist files:** `build/cast_B.py` (B: the farmer's kitchen and larder, `Kitchen()`; memory treatment helpers), `build/cast_C.py` (C: THE LESSON KITCHEN as one layout, `LessonKitchen()`, cameras `KT_*`; the thought bubble is B's, in cast_B). Shot modules: `build/shots_A.py` (shots 1-6, 16-19, 52), `build/shots_B.py` (7-15, 20-23, 28-34), `build/shots_C.py` (24-27, 35-51); the end card stays the renderer default. **Now Director stubs:** every shot draws a placeholder card (`build/placeholder.py`: shot number, camera, idea, source tags). Delete `placeholder.py` when no shot uses it; the lead greps for "placeholder" before the final join.
4. **Continuity switches only through dog_cast's named arguments** (`shot["state"]` holds them per shot; the generator fails if story time ever goes back; flash-forward hook 1-6 and memories 29-31 are flagged): dog `body` thin_wet -> recovering -> fed0 -> fed8 -> fed15 (`DOG_BODY`), dog `collar` none -> strip (from 14), farmer `scarf` whole -> wrap_dog -> torn -> napkin -> bandage (`SCARF_STATES`; damage never goes back: the torn strip is the dog's collar from 14, the bandage from 28), tiffin `tiers` 1..5 non-decreasing with `full=` per tier (the fifth tier bare from 44).
5. **Grade:** each artist bakes ONE fixed grade per shot inside its kept images (the shot list's `mood` names it, `df_*`); `grade.SHOT_DOG` = None for 1-52, so `build/grade.py` never grades a story shot twice; the end card is never graded. `grade_clamp`; `keep_mix` inside the black-and-tan dog, the red scarf, the indigo shirt and the teal top (crow lesson). Night shots mean >= 30; light changes inside a shot (6: dusk drains to rain; 29-31: memories drain to grey) fitted in linear light, keeping 45 %+ of the start brightness. Blacks: luma p0.5 <= 13 on rendered parts. Rain and sky shots pass the 4 % flat gate (textured road, mottled sky, puddle rings).
6. **Overlays in the shot list** (`shot["overlays"]`): `source_tag` only (screen-fixed, top band x 80 y 236, cap 38 px; `at_frame` on the shot it enters in, `from_cut` on the shots it is carried over: draw it OUTSIDE `scenelib.camera`, no new entrance). Four tags, each ending on a cut: "A parable" (f0-293, shots 1-3), "Frederick & Loewenstein, 1999" (f3647-4266, shots 35-40), "Lucas et al., 2003" (f4281-4593, shots 41-43), "Kahneman & Tversky, 1979" (f4608-4921, shots 44-46). No other readable text in any picture (no labels, numerals, clock digits, 'z', calendars, phone UI).
7. **Hard cuts only**: no transitions, no shake. The match cut 35 -> 36 on "hedonic" (f3714): same side-on angle, same light side, hand + bowl -> hand + tiffin. The opening freeze (2) and the snap cut on "bit" (f224). The last frame (52) uses frame 1's camera KEN_IN_LOW.
8. **Caption band y 1290-1440, safe box x 60-960, y 210-1600.** Red caption words BIT (224-293), DYING (794-867), BONE (2475-2577), MEAT (3532-3632), EXPECTED (4447-4549), EXPECTATIONS (5394-5516) sit over a dark or cool field. Hands, props and chins out of the band at the shot's largest camera scale. Scan every frame for pure-black rows before delivery. Range re-renders use whole-shot ranges (F1 exclusive).
9. **Captions over the end card:** none. The CTA phrases 103-105 start at 5516 and captions.py hides every phrase from the end card's first frame (lead).

## Files

| File | Owner | What |
|---|---|---|
| `../shotlist_full.json`, `../shotlist.md`, `../artist_requests.md`, `../motion_notes.md` | Director | shots, frames, what is in each; written by `../work/director_shotlist_full.py` + `dog_shots.py` (re-run after any words.json change) |
| `../beats_full.json` | Choreographer | per-shot keyframe tracks (formats: video/musashi/beats_spec.md section M) |
| `../captions.json`, `../words.json`, `../timing.md` | Editor | caption phrases, word frames, red words |
| `build/timeline.py` | Editor | the shot list + beats evaluated per frame; END_CARD_FROM 5516, TOTAL_DEFAULT 5699, SAMPLE_END 1458 |
| `build/render.py` | Editor | frame loop, grade, captions, ffmpeg pipe, stills, sheets, strips, parts, join, sample |
| `build/captions.py` | Editor | the caption for a frame (copied unchanged) |
| `build/grade.py` | Editor | the grade engine unchanged; `SHOT_DOG` = None for 1-52 (baked) |
| `build/test_timeline.py` | Editor | formula tests (ALL PASS 2026-12-10 on this video's words.json) |
| `build/scenelib.py` | Artist A | copied from fish_market unchanged (`camera(c, st)`, `end_card`, cache helpers) |
| `build/dog_cast.py` | Artist A | the shared cast, the dinner set, the tiffin, the farmyard and rain-road layouts, PAL and helpers (see 1); Director stub until A delivers |
| `build/cast_B.py`, `build/cast_C.py` | Artists B, C | their own sets and props (to be written) |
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
      st["end_card"]  True on the end-card shot (frames 5516-5698)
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
- **Colour**: `build/grade.py` grades every shot after the shot function and before the caption. Look-up order: `grade.SHOT_DOG[str(id)]` (the Editor's table, empty for now), then the shot list's `grade` or `mood` field if it names a mood in `grade.MOODS`, then a place keyword, then `neutral`. Do not grade inside a shot.
- **End card**: every frame from 5516 belongs to the end-card shot (id `end`). With no shot function for it the renderer draws `scenelib.end_card` (host photo in the gold ring, UNLEARN, FOLLOW FOR MORE STORIES LIKE THIS) on its teal ground. The voice says "Follow UNLEARN for more stories like this."; the card prints UNLEARN and FOLLOW FOR MORE STORIES LIKE THIS (the standard card, lead). Never graded; no caption word from 5516 (CTA phrases 103-105 hidden).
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
| **Bump** | `{"f", "kind": "bump", "frames": 1, "dx", "dy"}` | one-frame directional push (not used in this video: no shake, lead) |
| **Secondary motion** | `actors[id].follow = {"hair.rot": {"from": "head.rot", "lag": 2-6, "gain": 1}}` | the channel trails its source by `lag` frames |
| **Blink** | `{"f", "frames": 3, "half": false}` | shut for all 3 frames (the reference blink); without `half` the old 6-frame half/shut/half |
| **Smooth** | camera keys, actor `x y dx dy alpha` (sliding layers), overlays, light | eased at 60 fps as before (linear, out_cubic, in_cubic, in_out_cubic, out_back:o, pop:o) |

Superseded for this video: the Emu War rule "every pose change is an 8-14 f eased blend" (beats_spec Emu War section 8). Pose changes are swaps; `pose_b`/`blend` still evaluate if keyed but should not be used on figures.

## Renderer commands (Editor), run from video/dog_farmer

```
python build/render.py sample [n]                          the check render (shots 1-14): frames 0..1457, n processes, then the join and the file checks -> build/out/dog_sample.mp4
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
Every command grades the picture (build/grade.py) after the shot and before the caption. A part for export never draws a placeholder card (it stops); `--cards` allows them in a test. No caption word from the end card's first frame (phrases 103-105, the CTA, hidden).

## Grade table entries
| shots | grade.SHOT_DOG | who | why |
|---|---|---|---|
| 1-52 | None (not graded by grade.py) | Director, 2026-12-10 (crab lesson) | every artist bakes one fixed grade per shot; grading again doubled the contrast in crab_pulls. Change only together with the shot's artist. |
