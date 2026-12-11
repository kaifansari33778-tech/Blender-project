# Build contract: who writes what, and how the pieces meet (old_mountain)

Video: old_mountain (UNLEARN, the old man who fell on Three-Year Hill: the same news crushes or frees), 1080x1920, 60 fps, **6121 frames (0..6120)** from `../narration.wav` (voice v3, locked 2026-12-11; `../timing.md`; word frames in `../words.json`, 257 words; captions in `../captions.json`, 105 phrases). End card (the standard UNLEARN card, `scenelib.end_card`) from **frame 5935** (the spoken "Follow", word 250) to the last frame, with no caption over it (CTA phrases 103-105 hidden by captions.py). **Check render: frames 0..1114** (`timeline.SAMPLE_END = 1115` = "He walked"; the hook, the fall and the rule, shots 1-11); the user asked for the full video directly, so this is for the lead's own gate only, never sent.

Copied from video/dog_farmer/build/ on 2026-12-11 by the Director (render.py, timeline.py, captions.py, grade.py, scenelib.py, test_timeline.py, placeholder.py, this contract); none of its cast or shot code (dog_cast.py's cast, cast_B.py, cast_C.py, cover.py, shots_*.py), no cache, no out, no parts, no work images. Env names are `MOUNTAIN_SHOTLIST` / `MOUNTAIN_BEATS`; the grade table is `grade.SHOT_MOUNTAIN` (every story shot 1-60 = None: baked by its artist). The output of `render.py sample` is build/out/mountain_sample.mp4. Fonts: every font resolves through `agents/artist/kit/doodle.py` (`doodle.face(<file name>)`, project `fonts/` on Linux); no `C:/Windows/Fonts` path in this folder. Tested 2026-12-11: `test_timeline.py` ALL PASS (placeholder test: 29 sentences before the CTA + end, end card at 5935); `sheet --cards` (60 placeholder cards + the card), `still 990 --cards` (shot 10's card, red 3) and `still 6000` (the end card, no caption) render. `build/out/test_*.json` are fixtures test_timeline.py writes.

**Inputs ready:** `../words.json`, `../captions.json`, `../timing.md` (Editor), `../meme_plan.md` (Memer), `../factsheet.md`, `../packaging.md`, `../shotlist_full.json` + `../shotlist.md` (Director, 60 story shots + the end card tiling 0..6121; written by `../work/director_shotlist_full.py` + `../work/mountain_shots.py`), `../artist_requests.md`, `../motion_notes.md` (Director -> Choreographer). **Still to come:** `../beats_full.json` (Choreographer; until then every shot runs on shot-list defaults: actors' `drawing` at the cut, beats' `set` swaps, camera `zoom_from -> zoom_to` about `about`, overlays from `at_frame` or the cut). No cover.py yet (packaging.md is the Writer's; the cover is a later task).

## What is new for this video (against the dog_farmer contract)

1. **Shared cast file: `build/mountain_cast.py`, owned by Artist A** (A writes, B and C import read-only, `import mountain_cast as MC`, and ask A for changes in `build/requests_to_A.md`). Holds: THE OLD MAN with every switch (`cheeks=` pink | drained | returned, `health=` well | shaken | weak | frail | strong, `age=` now | later, `clothes=` outdoor | bed | later, `stains=` 0..3), the BOY (`age=` boy | grown), the FAMILY (son, daughter-in-law, granddaughter), the VILLAGERS (`VILLAGERS`: grandmothers, jige farmer, peddler, children), the MODERN figures (`MODERN`: diagnosis man, diagnosis woman, layoff woman, customer), THE JUPAN (`jupan(state=jupan_state(years, months, second))`: two rods of 12, `JUPAN_FALLBACK` = one rod of 12 big beads at ~45 % width if the 270x480 test fails), the QUILT (`QUILT` on | thrown | folded) and the props, THE PASS as ONE 3D layout (`Pass()`, cameras `PASS_CAMS`, light states `PASS_TOD`), HIS ROOM as ONE 3D layout (`Room()`, `ROOM_CAMS`, `ROOM_TOD`), `TOPDOWN_LOCK` (one placement for every top-down body: shots 4, 21-23, 45, 53, 58), the shared palette `PAL` and `SECTION_BG`, and the helpers kept from dog_farmer: `Keeper` / `put` / `sprite_of`, `grade_params` / `grade_fixed` / `finish` / `light_pass`, `grade_clamp` (black <= .05, gamma .45-2.6), `keep_mix`, `restore`, `source_tag(c, text, p)`, `cast_hash()`. **Now a Director stub** (`CAST_READY = False`, `PASS_READY = False`, `ROOM_READY = False`): the helpers, `PAL`, the switch tuples and the camera / light-state names are real; every cast function and both layouts raise NotImplementedError until A delivers. Keep the `PAL` values: one palette per shared place across all artists. **Freeze the cast API** (names and arguments) once B or C have rendered a shot with it.
2. **`build/shotutil.py` (Director, shared, read-only):** `cam`, `beat_frame`, `swapped` / `latched` (latch every pose swap: no one-frame pop-backs), `blend_of`, `blink`, `ease_io`, `prog`, `consts_key(globals())` and `bake_key(*files, extra)` (the bake key), `arr_cache`, `chest_up`, `tag(c, st, f, oid)` (screen-fixed source tag with `out_frame` fade and `no_slide`), and the checks `band_hits(alpha, st)`, `blacks(img, box)`, `flat_gate(img)`, `pop_scan`.
3. **The bake key:** `MC.Keeper(folder, version, files=[...])` keys every kept picture on the hash of mountain_cast.py + depthlight.py + the `files` given, plus `shotutil.consts_key(globals())` of the shot module's constants (never modification times). B passes `files=[cast_B.py]` if it has one, C `files=[cast_C.py]`. Caches `build/cache_A/`, `cache_B/`, `cache_C/`.
4. **Per-artist files:** `build/cast_C.py` (C: the bus shelter, the top-down modern bedroom built to TOPDOWN_LOCK, the park slope, the street step / stall); B has no layouts of its own (everything is in A's Room; a `cast_B.py` only for its own poses and the tier light helpers). Shot modules: `build/shots_A.py` (1-6, 9-11, 39-41, 59-60), `build/shots_B.py` (13-25, 27-37), `build/shots_C.py` (7, 8, 12, 26, 38, 42-58); the end card stays the renderer default. **Now Director stubs:** every shot draws a placeholder card (`build/placeholder.py`: shot number, camera, idea, source tags). Delete `placeholder.py` when no shot uses it; the lead greps for "placeholder" before the final join.
5. **Continuity switches only through mountain_cast's named arguments** (`shot["state"]` holds them per shot; the generator fails if story time goes back; 50-51 are lesson pictures of his past self, flagged `memory`): cheeks pink (1-5) -> drained (on 'white', 6-35) -> returned (on 'wide', 36 on); health well -> shaken (6-12) -> weak -> frail (25-35) -> strong (36 on); age later from 47 (and 48-49, 57, 59, 60); clothes outdoor -> bed (13-46: he runs out in his bed clothes) -> later; stains 0 (38-39) -> 1 (40-41) -> 2 (42-43) -> 3 (44-46); the jupan reads 0 (1-9), 3 from 'three' (10-20), 3+0 / 2+11 / 2+10 (21-23, one move per line), 2+10 (24-30), 3 (31-33), 6 (34-37), 9 (42), 12 (43), 12 + a second jupan at 3 (44-46), 12 + 12 (47), 2+10 (50, 57, 58), 3+10 flicked up (60).
6. **Grade:** each artist bakes ONE fixed grade per shot inside its kept images (the shot list's `mood` names it, `om_*`); `grade.SHOT_MOUNTAIN` = None for 1-60, so `build/grade.py` never grades a story shot twice; the end card is never graded. `grade_clamp`; `keep_mix` inside the black headband, the jupan's dark beads and the boy's red ribbon. Night means >= 30; light changes inside a shot (6, 19, 24, 31-34, 48) fitted in linear light, keeping 45 %+ of the start brightness. Blacks: luma p0.5 <= 13 and the darkest 2 % per channel < 20, neutral. Skies, paper doors, white hanbok and grass pass the 4 % flat gate (cloud bands, haze, hanji fibres, grass strokes, hanbok folds and rim).
7. **Overlays in the shot list** (`shot["overlays"]`): `source_tag` only (screen-fixed, top band x 80 y 236, cap 38 px; `at_frame` on the shot it enters in, `from_cut` on the shots it is carried over, `out_frame` where it fades: draw it OUTSIDE `scenelib.camera`, no new entrance; `shotutil.tag`). Three tags (lead's frames): "A Korean folktale" (on from frame 0 with no slide, out at 261: shots 1-3), "Gross, 1998" (4579-4797: shots 48-49), "Crum et al., 2013" (4832-5038: shots 50-51). No other readable text in any picture (no numerals, lettering, signs, labels, calendars, clocks).
8. **Hard cuts only**: no transitions, no shake. The countdown 21-23 and the tiers 31-33 and the montage 42-44 are locked cameras with jump cuts (rhyme_ok). The last frame (60) uses frame 1's lens height on the path (PATH_WALK at sunrise).
9. **Caption band y 1290-1440, safe box x 60-960, y 210-1600.** Red caption words 3 (964-1023), TWICE? (3255-3347), FALL (3727-3818), CRUSH (4895-4915), FREE (4986-5063) sit over a cool or dark field (shots 10, 34, 39, 50, 51). Hands, props and chins out of the band at the shot's largest camera scale (`shotutil.band_hits`). Scan every frame for pure-black rows before delivery. Range re-renders use whole-shot ranges (F1 exclusive).
10. **Captions over the end card:** none. The CTA phrases 103-105 start at 5935 and captions.py hides every phrase from the end card's first frame (lead).

## Files

| File | Owner | What |
|---|---|---|
| `../shotlist_full.json`, `../shotlist.md`, `../artist_requests.md`, `../motion_notes.md` | Director | shots, frames, what is in each; written by `../work/director_shotlist_full.py` + `mountain_shots.py` (re-run after any words.json change) |
| `../beats_full.json` | Choreographer | per-shot keyframe tracks (formats: video/musashi/beats_spec.md section M) |
| `../captions.json`, `../words.json`, `../timing.md` | Editor | caption phrases, word frames, red words |
| `build/timeline.py` | Editor | the shot list + beats evaluated per frame; END_CARD_FROM 5935, TOTAL_DEFAULT 6121, SAMPLE_END 1115 |
| `build/render.py` | Editor | frame loop, grade, captions, ffmpeg pipe, stills, sheets, strips, parts, join, sample |
| `build/captions.py` | Editor | the caption for a frame (copied unchanged) |
| `build/grade.py` | Editor | the grade engine unchanged; `SHOT_MOUNTAIN` = None for 1-60 (baked) |
| `build/test_timeline.py` | Editor | formula tests (ALL PASS 2026-12-11 on this video's words.json) |
| `build/scenelib.py` | Artist A | copied from dog_farmer unchanged (`camera(c, st)`, `end_card`, cache helpers) |
| `build/mountain_cast.py` | Artist A | the shared cast, the jupan, the quilt and props, the Pass and Room layouts, TOPDOWN_LOCK, PAL and helpers (see 1); Director stub until A delivers |
| `build/shotutil.py` | Director | shared helpers and checks (see 2); read-only for the artists, changes through the lead |
| `build/cast_C.py` (and `cast_B.py` if wanted) | Artists C, B | their own sets and poses (to be written) |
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
      st["end_card"]  True on the end-card shot (frames 5935-6120)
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
- **Colour**: `build/grade.py` grades every shot after the shot function and before the caption. Look-up order: `grade.SHOT_MOUNTAIN[str(id)]` (the Editor's table, empty for now), then the shot list's `grade` or `mood` field if it names a mood in `grade.MOODS`, then a place keyword, then `neutral`. Do not grade inside a shot.
- **End card**: every frame from 5935 belongs to the end-card shot (id `end`). With no shot function for it the renderer draws `scenelib.end_card` (host photo in the gold ring, UNLEARN, FOLLOW FOR MORE STORIES LIKE THIS) on its teal ground. The voice says "Follow UNLEARN for more stories like this."; the card prints UNLEARN and FOLLOW FOR MORE STORIES LIKE THIS (the standard card, lead). Never graded; no caption word from 5935 (CTA phrases 103-105 hidden).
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

## Renderer commands (Editor), run from video/old_mountain

```
python build/render.py sample [n]                          the check render (shots 1-11): frames 0..1114, n processes, then the join and the file checks -> build/out/mountain_sample.mp4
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
| shots | grade.SHOT_MOUNTAIN | who | why |
|---|---|---|---|
| 1-60 | None (not graded by grade.py) | Director, 2026-12-11 (crab lesson) | every artist bakes one fixed grade per shot; grading again doubled the contrast in crab_pulls. Change only together with the shot's artist. |
