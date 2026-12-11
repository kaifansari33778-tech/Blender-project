# Build contract: who writes what, and how the pieces meet (friends)

Video: friends (UNLEARN, "Seven friends held the rope": six let go, quiet Theo never did), 1080x1920, 60 fps, **5247 frames (0..5246)** from `../narration.wav` (locked 2026-12-11; `../timing.md`; word frames in `../words.json`, 227 words, 28 sentences; captions in `../captions.json`, 91 phrases). End card (the standard UNLEARN card, `scenelib.end_card`) from **frame 5069** (the spoken "Follow", word 221) to the last frame, with no caption over it (CTA phrases 89-91 hidden by captions.py). **Check render: frames 0..1079** (`timeline.SAMPLE_END = 1080` = "Then, one winter"; the hook and the good days, shots 1-11); for the lead's own gate only.

Copied from video/old_mountain/build/ on 2026-12-11 by the Director (render.py, timeline.py, captions.py, grade.py, scenelib.py, test_timeline.py, placeholder.py, shotutil.py, this contract) and the generic helpers of old_mountain's final mountain_cast.py (into friends_cast.py); none of its cast, layout or shot code, no cache, no out, no parts, no work images. Env names are `FRIENDS_SHOTLIST` / `FRIENDS_BEATS`; the grade table is `grade.SHOT_FRIENDS` (every story shot = None: baked by its artist). The output of `render.py sample` is build/out/friends_sample.mp4. Fonts: every font resolves through `agents/artist/kit/doodle.py` (`doodle.face(<file name>)`, project `fonts/`); no `C:/Windows/Fonts` path in this folder. `build/out/test_*.json` are fixtures test_timeline.py writes.

**Inputs ready:** `../words.json`, `../captions.json`, `../timing.md` (Editor), `../meme_plan.md` (Memer, with the lead's decisions at its end), `../factsheet.md`, `../packaging.md`, `../shotlist_full.json` + `../shotlist.md` (Director, 52 story shots + the end card tiling 0..5247; written by `../work/director_shotlist_full.py` + `../work/friends_shots.py`), `../artist_requests.md`, `../motion_notes.md` (Director -> Choreographer). **Still to come:** `../beats_full.json` (Choreographer; until then every shot runs on shot-list defaults: actors' `drawing` at the cut, beats' `set` swaps, camera `zoom_from -> zoom_to` about `about`, overlays from `at_frame` or the cut). No cover.py yet.

## What is new for this video (against the old_mountain contract)

1. **Shared cast file: `build/friends_cast.py`, owned by Artist A** (A writes, B and C import read-only, `import friends_cast as FC`, and ask A for changes in `build/requests_to_A.md`). Holds: MAX with `look=` warm | pyjamas | worn | feet (coral jacket always; charcoal hoodie / dark navy shirt under it: never white cloth under the caption band), THEO (`winter=`, `snow=`; forest green, beanie, carabiner key), THE SIX (`friend(kind, ...)` for `FRIENDS` = gym, selfie, suit, boba, gamer, beats; `FRIEND_MARKS`; `hat=` party hats in their colours, never green or red; each with one mark and one prop, constant), the duck and ducklings, THE ROPE (`rope(..., state=rope_state(frays 0-6, cobwebs, slack, snow, knot))`: thick ink outline, >= `ROPE_MIN_PX` 27 px where it passes Max, one green strand >= `GREEN_STRAND_MIN_PX` 6 px, fray tufts), `knot`, `key_loop` (the spare key on its rope-cord loop), `phone` (blank glow, face up/down, cobweb, dust), `bubble` (the ONE plain bubble "I'm not okay"; blank reply bubbles; icons), `prop(name, ...)`, and the layouts with named cameras and light states: `RopeWorld` (`ROPE_CAMS` x `ROPE_TOD`), `Bistro`, `Car`, `MaxFlat`, `TheoFlat`, `NewFlat` (`*_CAMS`, `*_TOD`), the shared palette `PAL` and `SECTION_BG`, and the helpers kept from old_mountain: `Keeper` / `put` / `sprite_of`, `grade_params` / `grade_fixed` / `finish` / `light_pass`, `grade_clamp` (black <= .05, gamma .45-2.6), `keep_mix`, `restore`, `source_tag(c, text, p)`, `cast_hash()`. **Now a Director stub** (`CAST_READY = ROPE_READY = SETS_READY = False`): the helpers, `PAL`, the switch tuples and the camera / light-state names are real; every cast function and every layout raises NotImplementedError until A delivers. Keep the `PAL` values: one palette per shared place across all artists. **Freeze the cast API** (names and arguments) once B or C have rendered a shot with it. **A tests the rope at 270x480 first** (shots 4, 24, 51).
2. **`build/shotutil.py` (Director, shared, read-only):** `cam`, `beat_frame`, `swapped` / `latched` (latch every pose swap), `blend_of`, `blink`, `ease_io`, `prog`, `consts_key(globals())` and `bake_key(*files, extra)`, `arr_cache`, `chest_up`, `tag(c, st, f, oid)` (screen-fixed source tag), and the checks `band_hits(alpha, st)`, `blacks(img, box)`, `flat_gate(img)`, `pop_scan`, **new here:** `neutral_darks`, `lift_rows` (lift edge black rows in the shot's own shade colour), `black_rows`, `red_field(img)` (the caption band behind a red word: luma < 90 and r - b <= 10) and `ghost_scan(frames, f0)` (the dissolve detector: a pose fading over another).
3. **The bake key:** `FC.Keeper(folder, version, files=[...])` keys every kept picture on the hash of friends_cast.py + depthlight.py + the `files` given, plus `shotutil.consts_key(globals())` of the shot module's constants (never modification times). B passes `files=[cast_B.py]`, C `files=[cast_C.py]` if it has one. Caches `build/cache_A/`, `cache_B/`, `cache_C/`.
4. **Per-artist files:** `build/cast_B.py` (B: THE BUS SHELTER, rendered read-only by C in 27-29 and 43-44; the office with SUIT's desk, the stairwell, GAMER's flat, SELFIE's mirror, the gym / dance floor / café panels and the SPLIT3 frame); C has no layouts (a `cast_C.py` only for its own pose helpers). Shot modules: `build/shots_A.py` (1-4, 24-26, 45-52), `build/shots_B.py` (5-6, 9-23, 42), `build/shots_C.py` (7-8, 27-41, 43-44); the end card stays the renderer default. **Now Director stubs:** every shot draws a placeholder card (`build/placeholder.py`). Delete `placeholder.py` when no shot uses it; the lead greps for "placeholder" before the final join.
5. **Continuity switches only through friends_cast's named arguments** (`shot["state"]` holds them per shot; the generator fails if story time goes back; the rope world (`world: rope`) and the lesson's callbacks 42-44 (`memory`) are outside story time): Max's look warm (5-11; pyjamas 7-8) -> worn (12-34) -> feet (35-41), always warm in the rope world; season good -> winter (12-34) -> summer (35-41); key theo_only -> given (from 29: the key on Max's ring in 36, Theo's twin on his carabiner in 51); the rope: frays 0 (1-2), 1 (3), 6 from the end of 4 on; cobwebs only 24-26; slack only 45-46; snow 24-26; the KNOT only from 51 (hidden by framing in 25, 47 and 50).
6. **Grade:** each artist bakes ONE fixed grade per shot inside its kept images (the shot list's `mood` names it, `fr_*`); `grade.SHOT_FRIENDS` = None for every shot, so `build/grade.py` never grades a story shot twice; the end card is never graded. `grade_clamp`; `keep_mix` inside dark marks (Theo's beanie, GAMER's headset, the ink of the rope). Night means >= 30; light changes inside a shot (12, 13, 14, 24, 31) fitted in linear light, keeping 45 %+ of the start brightness. Blacks: luma p0.5 <= 13, the darkest 2 % per channel < 20, neutral. Skies, walls, water and grass pass the 4 % flat gate.
7. **Overlays in the shot list** (`shot["overlays"]`): `source_tag` only (screen-fixed, top band x 80 y 236, cap 38 px; `at_frame` on the shot it enters in, `from_cut` on the shots it is carried over; draw it OUTSIDE `scenelib.camera`; `shotutil.tag`). Two tags (lead's frames): "Rözer et al., 2020" (4098-4251: shots 43-44) and "Dunbar, 2018" (4616-4727: shot 49). Other readable text: only THE ONE BUBBLE "I'm not okay" (18) and the dashboard clock "4:00" (8). No chat screens, lettering, signs, labels, brands or logos.
8. **Hard cuts only**: no transitions, no shake, no dissolves. The only edit device is the 3-tier split in 23. 38 -> 39 is the same locked lens (the six pop into the window on the cut, rhyme_ok). R_CAM is locked in 1, 4, 24, 45 and gets one slow push in 52 (the last frame on frame 1's lens).
9. **Caption band y 1290-1440, safe box x 60-960, y 210-1600.** Red caption words LET GO (229-312, shot 3), OKAY (1609-1674, shot 18), SOON (2133-2236, shot 24), REAL (4192-4250, shot 44), WON'T (4788-4897, shot 51) sit over a cool or dark field for their whole span (`shotutil.red_field`). Hands, props and chins out of the band at the shot's largest camera scale, checked through the shot camera (`shotutil.band_hits`). Scan every frame for pure-black rows before delivery (`shotutil.black_rows`, fix with `lift_rows`). Range re-renders use whole-shot ranges (F1 exclusive).
10. **Captions over the end card:** none. The CTA phrases 89-91 start at 5069 and captions.py hides every phrase from the end card's first frame (lead).

## Files

| File | Owner | What |
|---|---|---|
| `../shotlist_full.json`, `../shotlist.md`, `../artist_requests.md`, `../motion_notes.md` | Director | shots, frames, what is in each; written by `../work/director_shotlist_full.py` + `friends_shots.py` (re-run after any words.json change) |
| `../beats_full.json` | Choreographer | per-shot keyframe tracks (formats: video/musashi/beats_spec.md section M) |
| `../captions.json`, `../words.json`, `../timing.md` | Editor | caption phrases, word frames, red words |
| `build/timeline.py` | Editor | the shot list + beats evaluated per frame; END_CARD_FROM 5069, TOTAL_DEFAULT 5247, SAMPLE_END 1080 |
| `build/render.py` | Editor | frame loop, grade, captions, ffmpeg pipe, stills, sheets, strips, parts, join, sample |
| `build/captions.py` | Editor | the caption for a frame (copied unchanged) |
| `build/grade.py` | Editor | the grade engine unchanged; `SHOT_FRIENDS` = None for every story shot (baked) |
| `build/test_timeline.py` | Editor | formula tests |
| `build/scenelib.py` | Artist A | copied unchanged (`camera(c, st)`, `end_card`, cache helpers) |
| `build/friends_cast.py` | Artist A | the shared cast, the rope, the key, the phone and bubble, the props, the RopeWorld and the five layouts, PAL and helpers (see 1); Director stub until A delivers |
| `build/shotutil.py` | Director | shared helpers and checks (see 2); read-only for the artists, changes through the lead |
| `build/cast_B.py` (and `cast_C.py` if wanted) | Artists B, C | their own sets and poses (to be written) |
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
      st["end_card"]  True on the end-card shot (frames 5069-5246)
      st["camera"]    scale, cx, cy, rot (+ any keyed channel: pan_x, pan_y, blur); smooth, every frame
      st["shake"]     (dx, dy) px: apply through scenelib.camera(c, st)
      st["actors"]    {actor_id: shot-list fields + every keyed channel (see Motion model), loops added,
                       "drawing": the drawing id to show (stepped, swapped, never interpolated),
                       "blink": bool, "eyes", "mouth", "held_f": the grid frame the drawing-level channels were read at}
      st["overlays"]  {overlay_id: "on", "p" (entrance progress, can exceed 1: popin peaks at 1.10), "alpha", keyed values}
      st["light"], st["bg"], st["travel"], st["freeze"]
    """
```

- Before a beats entry exists for a shot, `st` runs on shot-list defaults: the camera drifts linearly `zoom_from` -> `zoom_to` about `about`; actors are the shot list's actors; overlays {}; light {}; shake (0, 0). Shot functions must draw a sensible still from these defaults (`.get(key, default)` everywhere; an overlay missing from `st["overlays"]` is off).
- The renderer applies nothing itself except the grade, the caption and the encode. Camera and shake are applied by the shot function through `scenelib.camera(c, st)`, so foreground layers and screen-fixed tags can be drawn outside it.
- Shot functions are deterministic for a given (f, st). Average under about 60 ms a frame: places and each distinct drawing are drawn once into a kept image and then only placed, moved and scaled. Draw at sub-pixel positions.
- Do not draw captions; keep the caption band (y 1290-1440, 1470 under an enlarged line) free of faces, hands and key props.
- **No grain, anywhere.**
- **Colour**: `build/grade.py` grades every shot after the shot function and before the caption. Look-up order: `grade.SHOT_FRIENDS[str(id)]` (None = not graded), then the shot list's `grade` or `mood` field if it names a mood in `grade.MOODS`, then a place keyword, then `neutral`. Do not grade inside a shot beyond the one baked grade.
- **End card**: every frame from 5069 belongs to the end-card shot (id `end`). With no shot function for it the renderer draws `scenelib.end_card` on its teal ground. Never graded; no caption word from 5069.
- **Gaps**: frames no shot covers are blue-grey cards "NOT IN THE SHOT LIST"; the timeline never fails on them.
- `grade` must be build/grade.py, never `agents/artist/kit/grade.py`.

## Motion model - what the timeline evaluates

Full formulas and key formats: `video/musashi/beats_spec.md` section M. Drawing swaps are stepped (never blended); actors held on twos by default (`on` 1-3); drawing cycles; snap (overshoot) on swap keys; pop-in for overlays; blinks of 3 frames; camera, `x y dx dy alpha`, overlays and light eased at 60 fps. Pose changes are swaps; `pose_b`/`blend` must not be used on figures (ghost_scan fails them). No shake in this video.

## Renderer commands (Editor), run from video/friends

```
python build/render.py sample [n]                          the check render (shots 1-11): frames 0..1079 -> build/out/friends_sample.mp4
python build/render.py still <frame> <out.png>             one frame, with caption
python build/render.py sheet <out.jpg> [--range F0 F1]     middle frame of every shot (inside the range)
python build/render.py strip <f0> <f1> <step> <out.jpg>    frames of one move
python build/render.py part <f0> <f1> <out.mp4>            video part f0..f1-1, no sound
python build/render.py run <n> [--range F0 F1]             one part per shot (clipped to the range), n processes
python build/render.py join <out.mp4> [--range F0 F1]      join parts + narration.wav cut to the same frames, final export, file checks
python build/render.py capcheck <video.mp4>                caption arrivals against captions.json and words.json
options: --grey  --nocap  --force  --nograde  --cards  --parts DIR  --shotlist PATH  --beats PATH
python build/test_timeline.py
```
A part for export never draws a placeholder card (it stops); `--cards` allows them in a test.

## Grade table entries
| shots | grade.SHOT_FRIENDS | who | why |
|---|---|---|---|
| 1-52 | None (not graded by grade.py) | Director, 2026-12-11 (crab lesson) | every artist bakes one fixed grade per shot; grading again doubled the contrast in crab_pulls. Change only together with the shot's artist. |
