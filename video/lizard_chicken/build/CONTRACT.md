# Build contract: who writes what, and how the pieces meet (lizard_chicken)

Video: lizard_chicken (UNLEARN, the lizard who rescued a drowning chicken, was crowned a hero, and ate the flock one a night from THE ROCK), 1080x1920, 60 fps, **5441 frames (0..5440)** from `../narration.wav` (locked; `../timing.md`; word frames in `../words.json`, 237 words, 25 sentences; captions in `../captions.json`, 94 phrases). End card (the standard UNLEARN card, `scenelib.end_card`) from **frame 5255** (the spoken "Follow", word 231) to the last frame, with no caption over it (CTA phrases 92-94 hidden by captions.py). **Check render: frames 0..641** (`timeline.SAMPLE_END = 642` = "That night"; the hook and the crowning, shots 1-6); for the lead's own gate only (the user wants the full video, no samples).

Copied from video/friends/build/ on 2026-12-13 by the Director (render.py, timeline.py, captions.py, grade.py, scenelib.py, test_timeline.py, placeholder.py, shotutil.py, this contract) and the generic helpers of friends_cast.py (into lizard_cast.py); none of its cast, layout, cover or shot code (friends_cast.py, cast_B.py, cast_C.py, cutil_C.py, cover.py left behind), no cache, no out, no parts, no work images. Env names are `LIZARD_SHOTLIST` / `LIZARD_BEATS`; the grade table is `grade.SHOT_LIZARD` (every story shot 1-55 = None: baked by its artist). The output of `render.py sample` is build/out/lizard_sample.mp4. Fonts: every font resolves through `agents/artist/kit/doodle.py` (`doodle.face(<file name>)`, project `fonts/`); no `C:/Windows/Fonts` path in this folder. `build/out/test_*.json` are fixtures test_timeline.py writes.

**Inputs ready:** `../words.json`, `../captions.json`, `../timing.md` (Editor), `../meme_plan.md` (Memer, with the lead's decisions of 2026-12-13 at its end, which override), `../factsheet.md`, `../packaging.md`, `../shotlist_full.json` + `../shotlist.md` (Director, 55 story shots + the end card tiling 0..5441; written by `../work/director_shotlist_full.py` + `../work/lizard_shots.py`), `../artist_requests.md`, `../motion_notes.md` (Director -> Choreographer). **Still to come:** `../beats_full.json` (Choreographer; until then every shot runs on shot-list defaults: actors' `drawing` at the cut, beats' `set` swaps, camera `zoom_from -> zoom_to` about `about`, overlays from `at_frame` or the cut). No cover.py yet.

## What is new for this video (against the friends contract)

1. **Shared cast file: `build/lizard_cast.py`, owned by Artist A** (A writes, B and C import read-only, `import lizard_cast as LC`, and ask A for changes in `build/requests_to_A.md`). Holds: THE LIZARD (`lizard(..., pose=LIZ_POSES, face=LIZ_FACES public | private | scan | lens, belly 0-2, tongue 0-3, garland=GARLAND_STATES, wet)`; an animal on four legs, no hands; olive-black with pale yellow rings, his alone), the hens (`hen(kind)` for `HENS`, one mark each `HEN_MARKS`; `goldie(...)` with the BLACK-LACED GOLDEN RUFF always visible, wet in 1-4), `flock(n in FLOCK_SIZES)`, the frog, THE ROCK (`rock(which='old'|'new', letters=LETTER_STATES, daisies, pile, feathers)`), the feather pile (`pile(h 0..PILE_MAX 13 | new 0..NEW_PILE_MAX 3, golden)`), the garland, `feather_burst` and `blood` (flat cartoon red, shot 29), the hen-house `gate`, the people (`person(role in ROLES plain | you | protector)`, `lizard_shadow`), the layout `RiverWorld` (`RIVER_CAMS` x `RIVER_TOD`, sites old / forest / new) and the names of C's `StreetWorld` (`STREET_CAMS` x `STREET_TOD`; C may build it in cast_C.py), the shared palette `PAL` and `SECTION_BG`, and the helpers kept from friends: `Keeper` / `put` / `sprite_of`, `grade_params` / `grade_fixed` / `finish` / `light_pass`, `grade_clamp` (black <= .05, gamma .45-2.6), `keep_mix`, `restore`, `source_tag(c, text, p)`, `cast_hash()`. **Now a Director stub** (`CAST_READY = RIVER_READY = SETS_READY = False`): the helpers, `PAL`, the switch tuples and the camera / light-state names are real; every cast function and every layout raises NotImplementedError until A delivers. Keep the `PAL` names: one palette per shared place across all artists. **Freeze the cast API** (names and arguments) once B or C have rendered a shot with it. **A tests at 270x480 first**: the rescue pose (2), the pile at stages 1, 7, 13, Goldie's ruff in a crowd and alone, the tongue (10), HERO in the mud (6), the frog (15), the lizard shadow (36).
2. **`build/shotutil.py` (Director, shared, read-only, unchanged but for the import):** `cam`, `beat_frame`, `swapped` / `latched` (latch every pose swap), `blend_of`, `blink`, `ease_io`, `prog`, `consts_key(globals())` and `bake_key(*files, extra)`, `arr_cache`, `chest_up`, `tag(c, st, f, oid)` (screen-fixed source tag), and the checks `band_hits(alpha, st)`, `blacks(img, box)`, `flat_gate(img)`, `pop_scan`, `neutral_darks`, `lift_rows`, `black_rows`, `red_field(img)` and `ghost_scan(frames, f0)`.
3. **The bake key:** `LC.Keeper(folder, version, files=[...])` keys every kept picture on the hash of lizard_cast.py + depthlight.py + the `files` given, plus `shotutil.consts_key(globals())` of the shot module's constants (never modification times). B passes `files=[cast_B.py]` if it has one, C `files=[cast_C.py]`. Caches `build/cache_A/`, `cache_B/`, `cache_C/`.
4. **Per-artist files and batches** (balanced by NEW drawings: A 50 + the whole cast file, B 60, C 63): `build/shots_A.py` (1-3, 8, 10, 12-13, 19-21, 28-30, 53-55: frames 0-329, 736-868, 920-1033, 1142-1328, 1776-2076, 2693-2943, 4935-5255), `build/shots_B.py` (4-7, 9, 11, 14-18, 22-27, 31-32: frames 329-736, 868-920, 1033-1142, 1328-1776, 2076-2693, 2943-3100), `build/shots_C.py` (33-52: frames 3100-4935; the people places P4-P7 in its own cast_C.py); the end card stays the renderer default. **Shared lenses rendered by another artist:** B renders A's R_CAM in 22-23, C renders A's NR_CAM in 47 and 50; if A changes either lens or its light states afterwards, the other artist re-renders those shots with `--force`. **Now Director stubs:** every shot draws a placeholder card (`build/placeholder.py`). Delete `placeholder.py` when no shot uses it; the lead greps for "placeholder" before the final join.
5. **Continuity switches only through lizard_cast's named arguments** (`shot["state"]` holds them per shot; the generator fails if any goes back): the old flock 200 -> 199 -> 150 -> 120 -> 80 -> 25 -> 12 -> 4 -> 1 -> 0 (never grows); the old pile 0 -> 13 (never shrinks, never counted; white first, golden last on top from 30); the garland none -> fresh -> wilting -> brown -> dead -> fresh2 (the new flock's chain from 44); HERO letters none -> fresh (6) -> faint -> washed; belly 0 -> 2 (never shrinks inside a section); the new pile 0 -> 3 (44-55); wet hens only Goldie (1-4), Rusty (19), the black hen (20), the speckled hen (21; and the new flock's).
6. **Grade:** each artist bakes ONE fixed grade per shot inside its kept images (the shot list's `mood` names it, `lc_*`); `grade.SHOT_LIZARD` = None for every shot, so `build/grade.py` never grades a story shot twice; the end card is never graded. `grade_clamp`; `keep_mix` inside the lizard's dark body (the warm grade must never turn him brown). Nights never flat black: moon rims, blue-violet palette, mean >= 30. Light changes inside a shot fitted in linear light, keeping 45 %+ of the start brightness. Blacks on the camera area: luma p0.5 <= 13, the darkest 2 % per channel < 20, neutral. Skies, walls, water and sand pass the 4 % flat gate with DRAWN detail, never noise or mottle.
7. **Overlays in the shot list** (`shot["overlays"]`): `source_tag` only (screen-fixed, top band x 80 y 236, cap 38 px; `at_frame` on the shot it enters in, `from_cut` on the shots it is carried over, `out_frame` where it leaves inside a shot; draw it OUTSIDE `scenelib.camera`; `shotutil.tag`). Four tags (lead's frames): "Freyd, 1996" (3422-3542: shot 36), "Freyd & Birrell, 2013" (3542-3849: shots 37-40, out at 3849), "Smith & Freyd, 2014" (3909-4029: shots 41-42, gone before "even"), "Stark, 2007" (4441-4699: shots 47-49). Other readable text: only HERO scratched in the mud on THE ROCK's front (6 onward). No signs, numerals, flags, emblems, labels, brands or logos (the building in 43 has none; the office lanyard card is blank).
8. **Hard cuts only**: no transitions, no shake, no dissolves. The one impact: a 1 f 8 px bump on the strike in 29. R_CAM is locked in 8, 12, 13, 22, 23; NR_CAM in 47, 50 and pushes 1.00 -> 1.10 in 54 (the payoff); RESCUE_LOW is the same lens and the same frozen drawing in 2, 19, 20, 21 (rhyme_ok). 34 -> 35 is the match cut from the new bend to the street.
9. **The kill (29, "He ate", frames 2798-2861):** SHOWN, never softened to a shadow (user standing rule): the jaws clamp on Goldie on the moonlit rock top with the strike drawing latched at 2814 (vowel of "ate" 2816), a feather burst, flat cartoon-red blood on the rock; hard cut to 30, her golden feather landing on top of the pile. No gag on the kill, the montage (22-30) or anywhere from "Psychologists" (3291) on (lead).
10. **Caption band y 1290-1440, safe box x 60-960, y 210-1600.** Red caption words HERO (556-642, shot 6), MISSING (1142-1198, shot 12), BETRAYAL / BLINDNESS (3422-3542, shot 36), PROTECTING (4356-4441, shot 46), ROCK (5081-5167, shot 54) sit over a cool or dark field for their whole span (`shotutil.red_field`). Hands, props, snouts and tails out of the band at the shot's largest camera scale, checked through the shot camera (`shotutil.band_hits`). Scan every frame for pure-black rows before delivery (`shotutil.black_rows`, fix with `lift_rows`). Range re-renders use whole-shot ranges (F1 exclusive).
11. **Captions over the end card:** none. The CTA phrases 92-94 start at 5255 and captions.py hides every phrase from the end card's first frame (lead). Two caption lines are wider than the 800 px limit (phrase 48 "DO YOU KNOW WHERE" 817 px, phrase 91 "NOW YOU WILL" 832 px): the Editor's to split or shrink.

## Files

| File | Owner | What |
|---|---|---|
| `../shotlist_full.json`, `../shotlist.md`, `../artist_requests.md`, `../motion_notes.md` | Director | shots, frames, what is in each; written by `../work/director_shotlist_full.py` + `lizard_shots.py` (re-run after any words.json change) |
| `../beats_full.json` | Choreographer | per-shot keyframe tracks (formats: video/musashi/beats_spec.md section M) |
| `../captions.json`, `../words.json`, `../timing.md` | Editor | caption phrases, word frames, red words |
| `build/timeline.py` | Editor | the shot list + beats evaluated per frame; END_CARD_FROM 5255, TOTAL_DEFAULT 5441, SAMPLE_END 642 |
| `build/render.py` | Editor | frame loop, grade, captions, ffmpeg pipe, stills, sheets, strips, parts, join, sample |
| `build/captions.py` | Editor | the caption for a frame (copied unchanged) |
| `build/grade.py` | Editor | the grade engine unchanged; `SHOT_LIZARD` = None for every story shot (baked) |
| `build/test_timeline.py` | Editor | formula tests |
| `build/scenelib.py` | Artist A | copied unchanged (`camera(c, st)`, `end_card`, cache helpers) |
| `build/lizard_cast.py` | Artist A | the shared cast, THE ROCK and the piles, the burst and blood, the people and the lizard shadow, the RiverWorld layout, PAL and helpers (see 1); Director stub until A delivers |
| `build/shotutil.py` | Director | shared helpers and checks (see 2); read-only for the artists, changes through the lead |
| `build/cast_B.py`, `build/cast_C.py` (if wanted) | Artists B, C | their own poses; C's StreetWorld (P4-P7) |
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
      st["end_card"]  True on the end-card shot (frames 5255-5440)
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
- **Colour**: `build/grade.py` grades every shot after the shot function and before the caption. Look-up order: `grade.SHOT_LIZARD[str(id)]` (None = not graded), then the shot list's `grade` or `mood` field if it names a mood in `grade.MOODS`, then a place keyword, then `neutral`. Do not grade inside a shot beyond the one baked grade.
- **End card**: every frame from 5255 belongs to the end-card shot (id `end`). With no shot function for it the renderer draws `scenelib.end_card` on its teal ground. Never graded; no caption word from 5255.
- **Gaps**: frames no shot covers are blue-grey cards "NOT IN THE SHOT LIST"; the timeline never fails on them.
- `grade` must be build/grade.py, never `agents/artist/kit/grade.py`.

## Motion model - what the timeline evaluates

Full formulas and key formats: `video/musashi/beats_spec.md` section M. Drawing swaps are stepped (never blended); actors held on twos by default (`on` 1-3); drawing cycles; snap (overshoot) on swap keys; pop-in for overlays; blinks of 3 frames; camera, `x y dx dy alpha`, overlays and light eased at 60 fps. Pose changes are swaps; `pose_b`/`blend` must not be used on figures (ghost_scan fails them). No shake in this video (only the 1 f bump on the strike in 29).

## Renderer commands (Editor), run from video/lizard_chicken

```
python build/render.py sample [n]                          the check render (shots 1-6): frames 0..641 -> build/out/lizard_sample.mp4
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
| shots | grade.SHOT_LIZARD | who | why |
|---|---|---|---|
| 1-55 | None (not graded by grade.py) | Director, 2026-12-13 (crab lesson) | every artist bakes one fixed grade per shot; grading again doubled the contrast in crab_pulls. Change only together with the shot's artist. |
