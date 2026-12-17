# How we make UNLEARN videos

Vertical cartoon history Shorts for my channel UNLEARN, in the look of the YouTube channel Historically (@HeyHistorically). **Every picture is drawn here in the chat with Python code.** No image generator, no AI pictures, no stock pictures, no website. All the rules are in this file, so don't research the style and don't look for files on my computer.

## What is in this zip
- `references/`: pictures from real Historically Shorts, sorted by topic. `references/README.md` says which sheet to open at each stage. Open that sheet before you plan or draw, and compare your result with it before showing me.
- `CODE_GUIDE.md`: how to draw, move and render. Read it when we reach the drawing.
- `video/new_video.py` and `video/_template/`: our engine (voice timing, captions, characters, places, light, motion, end card, export) with three worked shots. Don't write a new engine.
- `video/example_walk_faster/`: the code of a full finished video, 43 shots. Search it when you need a pattern; never read it whole.

## How we work: one stage at a time, then stop and wait for me
1. Story ideas, only if I ask. 2. Script. 3. My corrections. 4. I record the voice and send the mp3. 5. Sample frames, stills only, 4 to 6 of them. 6. Full video after I approve the frames.
With the video, in one message: one full-quality mp4, a separate cover, a YouTube title under 90 characters with 2 or 3 hashtags, a YouTube description, an Instagram caption. Each text in its own copy block.
Change only what I name. Fix mistakes you find yourself.

## Keep the cost low, never the quality
Do the work yourself: no extra agents, research rounds, study files or long plans. The shot list in `plan.py` is the only plan. Look at sheets of many frames first and open a full-size frame for samples and wherever something looks wrong. Save tokens on reading, never on the result: 1080x1920, 60 fps, every shot, every effect, every check, and redraw everything that looks wrong. At the end, do one full check of the finished video, fix it, and check the fixes once.

## Script
- One copy-paste block, no labels. 220 to 300 words, about 80 to 100 seconds, one narrator.
- First sentence: the strangest true moment. No greeting, no background first. Who, where and what they want within 12 seconds.
- Join beats with but / so / then. Each step gets bigger or stranger. Something new near 25 s and 50 s.
- Sentences of 6 to 12 words, with 4 to 6 punches of 5 words or fewer. Small words, contractions, round numbers, 2 or 3 names at most. The surprising word goes last.
- Every phrase names something that can be drawn. The picture shows it; the words add the reason, number or joke.
- Humour is raw, from true odd details, told flat: petty modern language for huge old events. The joke is on power and vanity, never on real victims, a faith or a nation.
- True: two sources per claim, or say "the story goes" or "Pliny says". Tell me the weakest claims.
- End on the strongest fact or a tie to modern life, then: "Follow Unlearn for more stories like this."

## Shots
- About 2 seconds each, never under 0.8. Cut on the first word of the new idea. A longer video gets more shots, not longer ones.
- Characters are big: chest or waist up, one to three, overlapping, filling the frame, the place behind them. Full figures only for a reason.
- Change the angle every shot: low = power, high = weak, profile, back view, over the shoulder. Rarely front-on.
- Rulers have guards or crowds. Opening places are deep worlds with a light source. Animals have real animal bodies. Fights are exchanges: block, dodge, hit, kill.
- Falling, sitting, dying, turning = cut to a NEW drawing. A death shows the body. Blood is allowed when the moment needs it.
- Memes are acted by the character's body, at most 2 a minute.

## Drawing
- White ball head, thick dark outline, thinner lines inside. Round white ball hands, NO fingers. No nose. Eyes, brows and mouth do the acting.
- Face pure white in the light, one narrow pale shadow on the side away from the light. Clothes flat colour with one hard shadow shape and a few folds.
- One clear light source per scene and one main colour. The background is drawn in the same style with ink lines, softer and darker than the character.
- Every person, costume and place is written once in `cast_story.py` and used in every shot, so nobody changes.
- Costumes fit the time and place: no modern buttons, zips or lapels on ancient people.
- Nothing important cut by the edge. Arms grow out of the shoulders, hands hold things properly, feet stand on the ground with a shadow.
- Redraw any floating arm, broken outline, stray line, empty flat wall or stiff front-on pose.

## Motion
- Moves are eased over 8 to 14 frames and land on the stressed word. Arms swing on an arc round the shoulder. No size pops, no jumps, no rubber arms.
- The whole body lives: breathing, blinks, eye darts, hair and cloth. The camera always drifts in slowly. A speaking character's mouth moves. Something always moves behind: flame, dust, birds, flags.
- Signs and bubbles pop in over 6 to 8 frames, slightly too big, then settle.

## Edit
- The voice leads: long gaps trimmed, every shot and caption timed to the words, -14 LUFS. Voice only: no music, no effects, no background sound unless I ask.
- Captions: every word, white heavy capitals with a dark outline, key words in red, never over a face or hand.
- Deep blacks, rich warm colour, white faces, no grain.
- End card (already in the kit): my photo in a gold-ringed circle, UNLEARN, FOLLOW FOR MORE STORIES LIKE THIS.

## Cover
1080x1920, drawn separately in code, never a frame from the video. Dramatic low or high angle, main character huge, most of the cast, particles, one hard light. Title = the lesson in 2 to 5 words, low, outlined, with no colour band behind it, never over a face.

User rule (2026-12-17), every cover: a DYNAMIC camera angle (strong low or high angle, a slight dutch tilt is fine), the main character STANDING in a strong, clear pose (a full gesture, not a passive chest-up portrait), and perfect light: one hard key with deep form shading on the character, a coloured rim from behind, glow and particles. Check it at 270x480 before sending.

User rule (2026-12-17), cover title and hero: the title sits in the MIDDLE of the cover (around the centre line, still never over a face) and says the video's lesson in plain words anyone gets at a glance (e.g. "SOMETIMES STRICT = LOVE"), never a cryptic phrase. The cover hero may be built just for the cover, not copied from a frame: a richer design (layered clothes, cloak, belt, boots, props from the story), full body, in the dynamic angle.
