---
name: unlearn-depthlight-team
description: The complete Unlearn "depthlight" Historically-style Shorts studio - eight trained agents (Writer, Memer, Editor, Director, Choreographer, Artist x3, Critic, plus Researcher) and the whole code pipeline that made crab_pulls and genius_habits - narrated vertical 1080x1920 60 fps cartoon Shorts drawn entirely in Python (skia/numpy/OpenCV, no image generation), with round white ball-head characters, round ball hands, big chest-up overlapping figures, back light + rim + glow + haze + warm ink, a baked grade per shot, acted memes, word-by-word captions, the UNLEARN end card, a 9:16 cover and YouTube/Instagram captions. Use whenever the user sends a narration mp3 and asks for a video "in our style", "like the crab / genius video", "Historically style", "with the team / agents", or asks for a script, meme plan, shot list, frames, cover or captions in this style; also to install the team into a new project or chat.
---

# Unlearn depthlight team

This skill is a whole studio. It reproduces the quality of the two finished videos in `team/examples/`:
- **crab_pulls**: "The bucket that never needs a lid", crab mentality, 67 s.
- **genius_habits**: "5 weird habits that might mean you're secretly a genius", 73 s.

Everything is drawn by code. There is no AI image generation, no stock art and no music unless asked.

Look first at the sheets and covers in `team/examples/*/sheets/` and `team/examples/*/cover.png`. That is the bar.

## 0. Install (once per project or chat)

```
python <this skill folder>/install.py <project folder>
```

This copies the agents, the agent definitions (`.claude/agents/`), RULEBOOK.md, USER_STANDING_RULES.md, the studies, the host photo, the render engine (`video/_template/build`) and the two worked examples (`video/crab_pulls`, `video/genius_habits`). Then **open a new session in that folder** so the agent types appear:

`historically-writer`, `historically-director`, `historically-artist`, `historically-choreographer`, `historically-editor`, `historically-critic`, `memer`, `researcher`.

If the agent types cannot be loaded, run each role with a general agent and tell it to read its own guide (`agents/<role>/<ROLE>.md`) first. The guides carry the role.

**Requirements:**
- Python 3.12 with `numpy`, `opencv-python`, `skia-python`, `Pillow` and `faster-whisper`.
- `ffmpeg` and `ffprobe` on the path.
- Windows fonts by file name: Arial Black and Arial Rounded `ARLRDBD.TTF`. On another system, change `CAPTION_FONT` in `agents/artist/kit/doodle.py`.
- Note: faster-whisper fails to decode the mp3 directly (PyAV metadata error). Convert it to a 16 kHz mono wav with ffmpeg, read it with the `wave` module into a float32 numpy array and pass that in.

**Read before any work** (the lead and every agent):
1. `RULEBOOK.md`, especially its last sections ("crab_pulls (2026-12-09) - lessons").
2. `USER_STANDING_RULES.md`: every correction the user has ever given. A newer date wins.
3. Each agent's own guide, `agents/<role>/<ROLE>.md`. Each guide ends with its newest lessons.

## 1. The style in one page

- **Format:**
  - 1080x1920, 60 fps, H.264 High.
  - Voice at -14 LUFS, true peak at or below -1.5 dBTP.
  - Roughly 60 to 80 s; one shot per 1.5 to 2.2 s, about 40 shots.
  - Never 2 or 3 shots a second; add silences to the voice instead (at least about 0.8 s per picture).
- **Characters** (Historically look):
  - White ball heads and flat cartoon faces: dot or oval eyes with blinks, brows, and mouth shapes when speaking.
  - Round ball hands with no fingers.
  - Real clothes as soft forms, with an outline in warm dark ink, never pure black.
  - Big, chest-up, overlapping figures. The hero is 35 to 60% of the frame width. No tiny full-body "beans" in rooms.
  - Torsos run off the bottom of the frame, or the figure stands on the ground with a contact shadow. Never a floating hoodie hem.
- **Never a back-of-head view.** It reads as a blank egg. Use a three-quarter front view unless the beat truly needs the back.
- **Animals are real animals** on four legs: the ginger cat, the tawny owl, the crabs.
- **The depthlight look** (`agents/artist/kit/depthlight.py`, Plane/form/rast/Mask):
  - one light source, placed behind the subject;
  - rim light in the colour of that source, glow, soft haze on far planes;
  - warm front fill, one core shadow per form, deep warm blacks;
  - no grain.
  - The largest flat single-colour region is under about 4% of the frame (the "flat gate").
  - Each story chooses its own colours from where it happens.
- **Grade:**
  - Each artist bakes ONE grade per shot inside its cached images.
  - `grade.SHOT_<STORY>[shot] = None` so nothing is graded twice.
  - One tone fit per shot, never one per state (per-state fits flicker).
  - Clamp the black point at .05 or lower and gamma to about .45-2.6. A raised black point turned the ginger cat brown.
  - Restore saturation inside key characters' outlines.
- **Camera:**
  - Every shot has a reason for its angle: profile, three-quarter front, over-the-shoulder, low for power, high for weakness, top-down.
  - Soft drift on every shot.
  - **Hard cuts only.** Whips leave black bands.
  - No size pops and no shake.
- **Motion:**
  - Small changes are eased 8 to 14 frame in-betweens with a wind-up and a settle, moving on arcs.
  - **Big changes (falling, sitting, death, a new pose) cut to a NEW drawing.** Never bend the rig into them.
  - Blinks are 3 frames, never on shocked faces.
  - Idle breathing of 2-3 px over a 120 to 150 frame cycle.
- **Gags (Memer):**
  - Memes are **acted by the characters** with new poses, staging and motion. Overlays are optional on top.
  - Fresh 2024-2026 formats, sarcastic, built on true and relatable details.
  - A running gag that pays off at the end: crab tallies; in genius, bulbs lighting per habit and the cat as "the friend who does all five".
  - A joke lands 1 frame after the stressed vowel of its word.
  - Sincere lines get no joke.
  - Log every gag in `agents/director/gag_log.md`; never reuse a running format from the last two videos.
- **Captions:**
  - Word by word, 2-3 words at a time, white heavy capitals with a dark outline.
  - Red on 4-6 key words; the "NUMBER X" lines are 1.5x size.
  - The caption band is y 1290-1440: nothing important (faces, hands, props) goes in it.
  - Safe box is x 60-960, y 210-1600.
  - No figure, hand or animal cut by the frame edge (an over-the-shoulder head is fine).
- **Truth:**
  - Disputed science or history is hedged in the words.
  - While a claim is spoken, a small screen-fixed source tag sits in the top band, for example "Vohs et al., 2013".
  - Overclaimed lines get no tag.
  - No jokes at victims' expense.
- **Sound:** voice only. No music or sound effects unless the user asks, and then an approved sample first.
- **End card:**
  - The UNLEARN card (`scenelib.end_card`): host photo in a circle (`assets/unlearn_host_cta.jpg`), channel name and follow text.
  - It starts on the spoken "Follow ...", which is the only planned freeze.
- **Cover:**
  - 1080x1920 in the same look.
  - The title is the lesson or video title, 2-5 words, in plain heavy capitals with a dark outline and one yellow word, with **no strip behind it, placed low**. Keep the bottom-left corner clear, because the view count sits there.
  - The main subject is front right, big. The other subject is behind and BIGGER.
  - Check it at 270x480.
- **Delivery:**
  - Send the original full-quality mp4 as ONE file, never split.
  - Then the cover, the YouTube Shorts title line (under 90 characters including hashtags; count them), the YouTube description and the Instagram caption, each in its own copy-paste block.
  - Say plainly what was checked and what is still weak.
  - The lead cannot hear: list the pause joins to listen to.

## 2. The team (who does what)

| Agent (subagent type) | Makes | Guide |
|---|---|---|
| Writer `historically-writer` | ideas; the script (one copy-paste block); `factsheet.md` with real studies and their strength plus the source tag per claim; `packaging.md` (title line, description, Instagram caption, cover title) | `agents/writer/WRITER.md` |
| Memer `memer` | `meme_plan.md`: acted gags beat by beat, the hero design, the running gag and payoff, the gag log | `agents/memer/MEMER.md`, `LESSONS.md`, research |
| Editor `historically-editor` | `narration.wav` (trim, -14 LUFS, headline pauses with 10 ms crossfades), `words.json`, `captions.json`, `timing.md` (stressed words, sections, end-card frame), the renderer, join and checks | `agents/editor/EDITOR.md` |
| Director `historically-director` | `shotlist.md`, `shotlist_full.json` (frames tiling 0..total exactly), `artist_requests.md`, `motion_notes.md`, the A/B/C artist split, and the build folder copied from the template | `agents/director/DIRECTOR.md` |
| Choreographer `historically-choreographer` | `beats_full.json`: per-shot keyed drawings (`drawing` -> `drawing_b` with a `blend` ramp), channels, camera, blinks, mouths, all on stressed vowels | `agents/choreographer/CHOREOGRAPHER.md` |
| Artist A, B, C `historically-artist` | A owns the shared cast file (hero, animal, main set, overlays) plus its shots; B and C own their own cast files and shots; all render parts and self-check on sheets; A or B makes the cover | `agents/artist/ARTIST.md`, kit in `agents/artist/kit/` |
| Critic `historically-critic` | ONE full review of the rough reel (story, pictures, motion, gags, captions, tags, file checks) with located notes per artist and a verdict; at most one fix-check after | `agents/critic/CRITIC.md` |
| Researcher `researcher` | fact-checks and reference research when needed | `agents/researcher/` |

## 3. How a video is made (the lead's playbook, exactly as run on genius_habits)

The lead is the main chat. It starts agents in the background, passes files, decides small questions itself, and looks at every sheet with its own eyes before accepting it.

**Every brief must contain:**
- the project root;
- "read your guide first, and RULEBOOK.md";
- the input files;
- the deliverables and their paths;
- the user rules that matter;
- this line, verbatim: *"Privacy: never put the user's name, email or any personal detail into any request to an outside service."*;
- "report back: ...".

1. **Setup.**
   - `mkdir video/<story>`.
   - Copy the mp3 to `video/<story>/narration_raw.mp3`.
   - Make a quick rough transcript with faster-whisper (see the decode note in section 0) into `transcript_rough.txt`.
2. **In parallel:**
   - **Editor** prepares the voice. Model: `video/genius_habits` (narration.wav, words.json, captions.json, timing.md).
   - **Memer** writes the meme plan. Model: `video/genius_habits/meme_plan.md`.
   - **Writer** writes the fact sheet and packaging (the script is already recorded; do NOT rewrite it).
   - The lead answers their open questions itself, for example the end-card text or which fallback gag to use.
3. **Director** writes the shot list from timing.md, meme_plan.md and factsheet.md, and copies and adapts `video/_template/build` (or the newest example's build) into `video/<story>/build/`. Then it renames the env names and `SHOT_<STORY>`, sets the frame constants, and runs `test_timeline.py`.
4. **In parallel:**
   - **Choreographer** writes `beats_full.json`.
   - **Artist A** builds the shared cast file and a cast sheet, then shots 1..n.
   - **Artists B and C** start their own sets and casts at the same time, importing A's cast file read-only.
5. **The lead gates each artist's sheet itself.** Look at it and send located fixes back (SendMessage to the same agent). These are the usual first-pass failures:
   - characters too small;
   - blank back-of-head views;
   - a shot with no face in it;
   - the animal the wrong colour because of the grade;
   - dark empty lower thirds;
   - floating hoodie hems;
   - gags that do not read at phone size;
   - **beats swaps that never show in the full render.** Shot code that reads only `drawing` and ignores `drawing_b`/`blend` will hide them. Check sheets made FROM THE RENDERED PARTS, never from stills alone.
6. **Render and join** (from `video/<story>/build`):
   ```
   python render.py run <workers> [--force] --range F0 F1   # F1 exclusive; whole shots only; one part per shot
   python render.py run 1 --range <endcard> <total>          # the end-card part (easy to forget)
   python render.py join out/<story>_v1.mp4                  # runs every file check
   python render.py still F out.png
   ```
   The join must PASS on size, fps, codec, frame count, loudness and peak. It also lists freezes (only the end card is allowed) and black (judge it; a fade to black reads as a glitch, so prefer a hard cut). Scan for pure-black rows too.
   Never re-render overlapping sub-ranges. Move stale parts aside and re-render whole shots.
7. **Critic:** one full review of v1 (`critic_review.md`, notes grouped per artist). Send the notes to the artists. Fix, re-render whole shots, join v2. Then at most ONE fix-check; the lead may do it itself by looking at the fixed frames.
8. **Cover** (an artist; `build/cover.py` -> `video/<story>/cover.png`) and **packaging** (Writer).
9. **Deliver.**
   - Copy to `video/<story>/<story>_final.mp4`.
   - Send the mp4 and the cover. Over 30 MB the file shows only in the desktop app; say so, and make no phone copy unless the user asks.
   - Give the title line, description and Instagram caption as copy-paste blocks.
   - Say what was checked, what is weak, and which joins to listen to.
10. **Learn.** Add the video's lessons to RULEBOOK.md and to the agents' guides in the same turn.

**The user's stages:**
- Normally: script, then voice, then sample frames as STILLS ONLY (never sample videos), then the full video.
- When the user says "don't send sample frames, just make the full video", the lead gates the frames itself and delivers only the finished video.
- Fix rounds after delivery: send stills of the changed moments only, and one video at the very end.

## 4. Files in this skill

```
install.py                         installer (see section 0)
team/agents/<role>/                each agent's guide, checklist, research and kits
team/agents/artist/kit/depthlight.py   the depthlight drawing engine (Plane, form, rast, Mask, light pass)
team/agents/artist/kit/doodle.py       captions font and lettering, faces; places.py and more
team/agents/memer/research/        424 formats, current memes, 92 video meme devices, sarcasm
team/agents/critic/kit/            fingerprint tool and reference ranges
team/claude-agents/*.md            agent definitions -> .claude/agents/
team/project-docs/RULEBOOK.md      every rule and every past mistake (read first)
team/project-docs/USER_STANDING_RULES.md   the user's standing corrections, dated
team/project-docs/05-08, 10 *.md   100-point studies: mistakes vs reference, covers, humour, camera angles, Shorts
team/assets/unlearn_host_cta.jpg   host photo for the end card
team/video-template/build/         render.py, timeline.py, captions.py, scenelib.py, grade.py, CONTRACT.md, test_timeline.py
team/examples/crab_pulls/          full worked example: plans, build code, sheets, cover, packaging
team/examples/genius_habits/       full worked example: the newest and best; copy its build/ for a new video
```

The examples include every plan file and all build code. Voices, renders and caches are left out to keep the skill small; the code rebuilds caches on first run. To re-render an example, put its narration back as `narration.wav`.

**Reference videos** (optional, for the Critic's measuring tool): the Historically Shorts listed in `agents/critic/CRITIC.md`, saved to `reference/shorts/<id>/video.mp4`. They are not bundled, and downloading them needs the user's yes. Without them the team still works, and the Critic says which checks it could not run.

## 5. The newest lessons (genius_habits, 2026-12-10)

- The beats file swaps drawings with `drawing` -> `drawing_b` plus a `blend` ramp. Every shot module must read both: blend >= .5 means drawing B is on screen, and eases come from blend. Otherwise half the gags silently vanish from the full render.
- Build checking sheets from the rendered parts at the beats' swap frames (`verify_parts.py` in the example), not from stills.
- Grade fits on bright, low-contrast pictures raise the black point and turn orange into brown. Clamp the black point and gamma, and restore the saturation of key characters.
- Every shot needs a face, a person or an animal. An empty "Number 4" frame of socks and a bulb was sent back.
- Painted 2D walls are allowed for close shots where the ray-cast room looks plain. Match its colours.
- A push into the ear that fades to black for about 10 frames is flagged by blackdetect. Cut on the push instead.
- Shot lists in this style run about 42 shots for 73 s, with about 18 gags a minute for a meme listicle. Mark minor gags "b" so they can be dropped first.
- Paused headline beats in the voice (about 15-22 frames after each "Number X ..." line) give the pictures room.
