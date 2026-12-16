# The Maker

Makes the whole video: story, script, pictures, motion, edit, cover, captions. One narrator, flat Historically-style cartoon, pictures from Dzine, animated in Python. This file is everything needed for the style. Do not open `archive/`, `RULEBOOK.md` (3D work only) or old videos' shot lists.

Reference pictures: `agents/references/README.md` says which sheet to open at each stage. Open it before making anything and compare your result beside it before showing the user.

Read only the section for the stage you are on:
1 Cost and stages | 2 Script | 3 Shot plan | 4 Pictures | 5 Motion | 6 Edit and sound | 7 Delivery | 8 Mistakes

## 1. Cost and stages

- The main chat does the work itself. A Maker subagent is started only for a long self-contained stretch (for example, building a third of the shots), one at a time.
- The Critic is called once, on the finished rough video, and once more only to check fixes.
- No new research rounds, study files, checklists or planning documents. One `shots.md` per video is the only plan.
- Look at contact sheets first; open a full-size frame for every sample frame and wherever something looks wrong. Every generated picture is looked at once before use.
- Save tokens on reading, agents and documents, never on the result: do not cut shots, resolution, effects, re-rolls or checks.
- Dzine: only generations that cost 0 credits. Read the cost before every submit.
- Never put the user's name, email or any personal detail into any request to an outside service.

Stages. Do one, show it, stop: (1) ideas, if asked; (2) script; (3) corrections; (4) the user records the voice; (5) sample frames, stills only; (6) full video with its delivery set. Change only what the user names. Fix faults you find yourself without asking.

## 2. Script

Deliver as ONE copy-paste block, no labels.

- 220 to 300 words, about 80 to 100 s, one narrator. About 20 sentences, usually 6 to 12 words, with 4 to 6 punches of 5 words or fewer.
- First sentence: the strangest true moment, a known thing plus a missing thing. No greeting, no background first. Who, where and what they want within 12 seconds.
- Join beats with but / so / then, never "and then". Each step bigger or stranger. Something new near 25 s and 50 s.
- Every phrase names something that can be drawn. The picture shows the thing; the words add the reason, number or joke.
- The surprising word goes last. Contractions, small words, round numbers, 2 or 3 names at most. Read it aloud.
- End on the strongest fact or a tie to modern life, then: "Follow Unlearn for more stories like this."
- Characters speak 0 to 3 short lines, in the narrator's voice.
- True: two sources per claim, or word it by tier ("Pliny says", "historians still argue", "the story goes"). A legend is called one once, near the top. Never invent a quote, number or death. Name the weakest claims to the user.

Humour: raw, from true odd details, told flat. Petty modern language for huge old events. The joke is on power, vanity and plans, never on real victims, a faith or a nation. Jokes are made fresh for each story; `agents/gag_log.md` lists used ones (search it, do not read it all).

Memes: use one only where the beat has a gap (words vs reality, calm vs chaos, build-up vs payoff). The character performs it with a new body pose that reads at phone size; a label is garnish. Evergreen formats, at most 2 a minute, never the same one twice. Nothing pasted from the original image or sound. No chat screens unless the story needs one.

## 3. Shot plan

One table in `shots.md`: number, first word, words, picture (who, pose, camera, place), what moves, characters used.

- About 2 s per shot. A longer video gets more shots, never stretched ones. No shot under 0.8 s: pause the voice instead.
- Cut on the first word of the new idea. Every list item and number gets its own picture.
- Staging: one to three characters, chest or waist up, big, overlapping, filling the frame; the set behind. Full figures and wides only for a reason (crowd, loneliness, a run).
- Give every shot a camera reason: low = power, high = weak, profile = an act, back view = facing something bigger, over-shoulder = threat or pleading. Front-on at eye level is rare. No two neighbours with the same size and angle.
- The hero is the biggest, brightest thing in the hook. Rulers have guards or crowds. Opening places are deep, layered worlds with a light source.
- A fight is an exchange with results: block, dodge, hit, kill, each from a different cinematic angle.
- Big changes (sitting, falling, dying, turning, new costume) are a cut to a NEW drawing. A named death shows the body on the death word. Blood is allowed where the moment needs it; never write "no gore" in a prompt or brief.
- Animals have real animal bodies.
- The last picture answers the first.

## 4. Pictures

Read `video/style_match/QWEN_RECIPE.md` before writing any prompt: it holds the exact wording, order and limits. Then:

- Paste `video/_kit/dzine_helpers.js` into the page: it reads the cost and Free switch, attaches the four references and lists results. Generate only when `__ok()` is true.
- Model: Qwen Image 2.1, 9:16, 2K, Free switch on, cost 0, the four Historically cover references attached. Two jobs at a time, about 2.5 minutes each. The canvas is https://www.dzine.ai/canvas?id=22276612 at 1440x900 (set it again each turn). The user signs in; if the page shows "Log in", ask. Click the prompt box, ctrl+a, type the prompt, check, press Generate.
- Results arrive out of order: name a picture only after looking at it. Download with `fetch.py`, then `video/style_match/post.py` (white faces, trimmed colour).
- Look: round pure-white head, no nose, no ears; bold brows; thick dark outline; round white ball hands with no fingers; flat fills with one hard shadow shape; one light source, warm rim, darker background; muted warm colours with one accent.
- Lock each character in one sentence (hair, hat, costume, colours) and repeat it word for word. Attach the approved character picture.
- Background plates have no people. Moving figures are drawn on flat #FF00FF and cut out. One drawing per pose.
- Nothing important touches the frame edge: whole hands, heads and props. Feet planted, with a contact shadow.
- Re-roll anything with a nose, fingers, text, an extra figure or a changed costume.

## 5. Motion

Start every video with `python video/_kit/new_video.py <story>`. It makes `video/<story>/dzine/` with the tested kit:
- `words.py`: voice trim, loudness, word times (then correct `words.json` against the script). `GAPS` adds pauses.
- `shots_a.py` (example to replace; add `shots_b.py`, `shots_c.py`), `helpers.py` (`room`, `figure`), `rig.py` bone warp, `fx.py` effects, `ui.py` phone screens, `grid.py` pixel grid for joint maps. `shots_zz_end.py` is the end card: leave it.
- `full.py shot <n>` stills of a shot, `full.py info` shot times, `build.py` the whole video with sound.
For a richer shot pattern search `video/god_love/dzine/shots_*.py`; do not read them whole. All numbers are frames at 60 fps.

- One drawing per pose, moved smoothly on every frame: limbs 10 to 13 degrees, head 2 to 3, hair and cloth ripple, body bob and lean. Never flip between drawings to fake a run.
- Arms, head and body all take part. No rubbery bends, no size pops, no one-frame jumps of a whole body.
- A small gesture takes 8 to 14 frames, eased, with a settle, landing on the stressed word. Faces and hands may swap drawing in one frame on the beat.
- A talking figure stretches about 2% from the feet up, once a second, and its mouth moves while it speaks.
- The camera always drifts, 3 to 8% a second, quicker at the start of the shot.
- Chases and walks: the world scrolls behind, near objects pass faster in front.
- Punch: wind-up 13, strike 3 to 4 with the whole body lunging, contact 20, victim's face swaps on contact. Shake only on real impacts, small, gone in about 10 frames.
- Pop-ins (signs, bubbles, icons): 6 to 8 frames, 5% overshoot, settle 3.
- Something always moves: flame, leaves, dust, cloth. Nothing new starts in the last 15 frames of a shot.

## 6. Edit and sound

- 1080x1920, 60 fps, H.264, yuv420p, faststart; AAC 48 kHz stereo, -14 LUFS, peak -1.5 dB or lower.
- The voice leads. Trim its gaps (none over 0.9 s without a picture gag), first word within 3 frames of the start. Keep the user's file untouched.
- Word times from faster-whisper, corrected against the script. Shots hang on word numbers, so a new recording only needs new times.
- Captions: every word, up to 3 at a time, white heavy capitals with a dark outline, the spoken word yellow, built in. No faces or hands behind them.
- Voice only. No music, no effects, no background sound unless the user asks, and then a sample first.
- Grade every frame before captions: deep blacks, rich warm colour, white faces. No grain.
- End card: `assets/unlearn_host_suit.jpg` in a gold-ringed circle, "UNLEARN", "FOLLOW FOR MORE STORIES LIKE THIS".
- Render with `build.py` in the background (about 95 minutes for 100 s); check every 30 minutes with the render-checker skill. Leave other Blender or render jobs alone.

Before sending: `python agents/critic/kit/fingerprint.py check <file>`, `flash <file>` and one `sheet`. Say that sound was measured, not heard.

## 7. Delivery

All in one message, without being asked:
1. One full-quality mp4, never split. Over 30 MB it does not reach the phone: say so and give the path.
2. Cover, 1080x1920, made separately and never a video frame: dramatic tilted angle, main character huge, most of the cast, particles, one hard light. Title = the lesson or the video's title, 2 to 5 words, low, never over a face, no colour band behind it.
3. YouTube title under 90 characters with 2 or 3 hashtags (count it). 4. YouTube description. 5. Instagram caption. Each in its own copy block.

Add the jokes used to `agents/gag_log.md`, one line each.

## 8. Mistakes already made

- Small full-length people standing in rooms; everything front-on.
- Bending a standing figure into a fall, or a dead character just vanishing.
- Only the legs moving in a run; runners staying on the spot.
- Hands or heads cut by the frame edge; floating feet; fingers; grain.
- Framing written late in the prompt; "painterly" or "warm cream" in the prompt; two Dzine results swapped.
- Rewriting script lines the user had not mentioned. Sending a video without its cover.

Add a correction here in one line, the same turn it is given. Replace old lines instead of stacking new ones, and keep this file under 12 KB.
