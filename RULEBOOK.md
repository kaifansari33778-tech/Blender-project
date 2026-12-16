# Rule book: the "Historically" style project

Read this before any work on this project. Update it in the same turn as every change: new rule, new mistake, new decision. Newest entries go at the bottom of each section's log.

Detailed measurements live in `02-style-bible.md` (whole style) and `04-character-bible.md` (characters). This file is the short list of what to do and what never to do again.

## 1. How to work with the user
- To get the script of a reference video, transcribe its audio (download the audio only with yt-dlp into its own folder under `reference/`, then `build/words.py`), then fix misheard words by hand. Do not read it off the caption frames: the user called that out (2026-12-01: "You can just hear the voice and then make the script out of it"). Frames are for studying the pictures, not the words.
- A finished video is never sent alone. The cover, the YouTube line, the Instagram caption and the description go with it in the same message, without asking first (user, 2026-12-01, after the Spartans video was sent three times with no cover: "Why the fuck are you not creating the cover? It should be every time you give me the post."). Never end a delivery with "should I make the cover?".
- Every script ends with a spoken follow line, the last line of the script block, matching the end card: "Follow Unlearn History for more stories like this." (user, 2026-11-30: "at the end the CTA part, follow part, add that also").

1. One stage at a time: script, then corrections, then sample frames, then the build. Stop after the stage that was asked for.
9. Every finished video is delivered with a YouTube caption (under 90 characters including hashtags) and an Instagram caption with hashtags (user, 2026-11-28).
2. "Let's make a scene" means "write the script". Do not build.
3. Scripts go in one copy-paste block. Never split by line or speaker, no labels inside the block.
4. The user generates the voice and cannot change voice mid-script. Write every script for a single narrator voice. Characters MAY speak, read by the same narrator voice ("she said, tie this to the door"), but only when one character alone is telling someone something important. Two or three spoken lines a minute, no more. Everything else is narration.
5. Show sample frames before any video. Never render a full video until the user says so.
6. When the user corrects a detail, go back to the reference frames and check it there before changing anything.
7. Never copy the reference video's dialogue. Retell the myth in new words.
8. Report what was checked and what was not. Say plainly what is still weak.

## 2. Character rules (the current approved design)

Proportions
- 5 heads tall (head = white face circle). Head is 20 to 23% of the height.
- Below the chin: torso 1 head, skirt 2 heads, legs 1 head.
- Shoulders are narrower than the head (0.87 of its width). The belly is the widest part (1.75 head-widths).
- Silhouette is a bowling pin: small top, long slope out, round belly, two stubs.
- Children: same design at about 60% scale.

Head and face
- Head is a near circle. No nose, no ears, no neck.
- Eyes are thick short dashes, 42% down from the top of the head, set wide.
- Mouth sits just under the eyes (54% down). The lower 40% of the face stays blank.
- Brows are thin and do most of the acting.
- Women get two lash ticks at the outer end of each eye.
- Open round eyes only for shock.

Hair
- Tall curly mass (about a third of a head above the skull), sticking out a little at the sides.
- Arched, scalloped hairline that comes down both sides of the face. No zigzag points, no square side bars.
- Three tones, shaded by shape, never by a straight vertical split.
- Buns and long hair for women. Beards are scalloped clouds starting under the eyes.

Shoulders, arms, hands
- Collarbone, shoulder and arm are ONE continuous smooth shape. No outline, bump, seam or shading edge where the arm meets the torso.
- The only line between arm and torso starts lower, at the armpit.
- No shadow band across the chest or shoulders. Only a faint soft shadow right under the chin.
- Arms are thick: a third of a head-width, slightly thinner at the wrist, 2 heads long.
- Hands are blunt mittens barely wider than the wrist. Two knuckle lines for a fist, one fat finger for pointing, three stubby fingers when open.
- Arm shading fades out toward the shoulder.

Legs and feet
- Thick straight stubs, thicker than the arms, 1 head long, small gap between them.
- Flat base that flares slightly outward. No toes, no knees.

Clothing
- The skirt is a round bag filled by the belly, with a trim band at the hem and a thick belt at the top.
- Three long curved fold lines. Lighter in the middle of the belly, darker at the sides and bottom.
- Deep, slightly dull colours: wine red, slate blue, olive, cream, near black. Gold or white trim.

Line and shading
- Outer outline about 1% of the figure's height, very dark brown, never black. Inner lines about half that.
- Skin is white. Shadow is pale lavender, soft, small.
- No bright halo or coloured rim around characters.
- One light direction for everyone in a shot.

Construction
- Each character is two layers, body and head, so the head can tilt and sway by itself.
- Faces are separate shared layers (expression x mouth), placed with the head.

Creatures (Minotaur)
- When the user points at earlier work as the look they want, copy that drawing's shapes directly; do not redesign.
- The approved creature look is the white bull in `output/minos-scene.mp4` (`build_bull` in `build/minos_scene.py`): simple round shapes, white with pale blue shade, navy outline, curved horns, curl tuft, ink-slash eyes and brows, pink muzzle, cold blue glow behind it. Keep creatures this simple. No muscles, scars, fur spikes or detail. The Minotaur (`bullhead`, `mino_body` in `maze_samples.py`) is that same head on a plain round body with thick arms, a wine-red skirt and hooves.
- Creatures act like characters: full colour inside scenes, their own expressions (angry, smug, shocked) and an open mouth with teeth for speaking. Ink-on-parchment only when the narrator is merely describing them.

Faces
- Expressions available: wary, sad, angry, smug, shocked, happy (arched eyes, smile), determined (slanted brows, flat mouth), scared (round eyes, raised brows, wobbly mouth, sweat drop).

## 3. Scene and lighting rules

- Not full animation: finished drawings held 1 to 4 seconds, kept alive by a slow camera push.
- Selective focus in some shots, not all: one character sharp, the rest blurred and slightly dimmed. Wide shots keep everyone sharp.
- Depth comes from light: a hard sun and cool shadow split across the set, characters taking the light of where they stand, characters fading darker toward the floor, long soft floor shadows, heavy vignette, blurred foreground shapes.
- Outlines must stay dark. Never add light on top of them.
- Narration parts use sepia ink figures on parchment; acted parts use full colour.
- Maps are parchment on a candle-lit table with hand-lettered labels.
- A map is never empty. When a place is named, put its people on it: small full-colour characters in that place's clothing, standing on the land next to the label. Then cut to a close-up of each group as it is named.
- Each people gets its own costume and colour so they can be told apart (Athens: white and blue, plain; Crete: purple and wine red, darker hair and beards).
- Map figures stand beside the label, never on top of it.
- Side staging: when a character explains or says something important, put that character large at one side of the frame (cut off at the waist), sharp, with what they are talking to or about filling the rest of the frame, soft.
- Dark sets (maze, night) still need a warm light near every main character; ambient light alone turns them into dark blue shapes.
- 2:1 frame, hard cuts, about 3 seconds a shot.

- Creature arms follow the same rule as people: body, shoulder and arm are one melted shape with no outline or seam at the shoulder; the arm gets its own line only lower down.

- Minotaur proportions: head about a quarter of the height and 0.55 of the shoulder width; shoulders the widest part; chest tapers to the waist; arms thick, starting at round shoulders, fists reaching the hips; legs as wide as the arms. Never an egg-shaped body with a small head and dangling tube arms.

- Minotaur colour (user, 2026-11-27: "don't copy the character entirely, making white; how it actually looks, but terrifying"): dark brown hide, near-black outline, bone horns with dark tips, glowing red slit eyes under heavy brows (round yellow eyes when shocked), grey-brown muzzle, white fangs, wine-red skirt with gold. Lit like any character (scene tint, shadow shape, pale rim light) with a faint red glow behind. The white glowing version was only the sea bull; reuse shapes and lighting from earlier work, not its colours, unless asked.

### The approved look: `output/minos-scene.mp4` (user, 2026-11-27: "cinematography, lighting, everything was next level, just copy that")
This overrides anything above that conflicts with it. Human characters stay the current tall design; everything around them follows this.
- CORRECTION (user, 2026-11-28: "copy the essence of that video and nothing else; it should be according to this, the colour theme and everything"). Only the craft is copied: close-ups, tint and shadow shape, rim light, blurred glinting background, foreground shape, dust, bloom, vignette. The PLACES, WEATHER and COLOURS come from the story being told. Never reuse that video's sea, moon, rain or night blue unless the new story is set there.
- Each story gets its own colour theme, chosen from where it happens. Maze story: warm torch-lit stone, amber rim light, dark red-brown shadows, red for the Minotaur; palace at dusk above; lamp-lit palace hall for Ariadne; palace at dawn for the ending.
- One deep hue per scene, taken from the story's setting. No mixed neutral lighting.
- Close-ups: the speaking character fills the frame, head about 60% of the frame height, cut at the chest or waist, slightly off centre.
- Characters are tinted to the scene colour and get one big shadow shape down the side away from the light.
- A hard rim light in the colour of the scene's light source (amber by torch, pale blue by moon) on the lit side, outside the outline (this is allowed; the rejected halo was yellow and all the way round).
- Background heavily blurred and darker behind the character, with glints (sea, torch); light from the background wraps onto the character's edges.
- A dark blurred foreground shape in one corner, with a thin lit edge.
- Weather only if the story has it; floating dust indoors. Strong bloom on bright things, heavy vignette, black bars on the most dramatic shot.
- The white cold-glowing creature is only for the sea bull. The Minotaur is dark with a pale rim light and a faint red glow.
- Code: `cine()` and `finish()` in `build/maze_samples.py`, ported from `shot_king`, `shot_bull` and `finish` in `build/minos_scene.py`.

### World-building shots (user, 2026-11-28: "the world building can be better, more cinematic, more complex, the palace and everything")
- An establishing shot is a full world, not one flat building: sky with a light source (sun or moon) and clouds, far mountains, the main structure with many tiers, wings, towers, friezes, lit and dark openings, fire, trees, then the ground and what lies under it.
- Build it in layers that move at different speeds (sky slowest, mountains, main picture, dark foreground shapes fastest) so the camera move has depth.
- Make the picture bigger than the screen (two screens tall for the palace-to-maze drop) so the camera can really travel.
- Code: `build_world()` and `pal_view()` in `build/maze_scene.py`.

### Spoken lines (user, 2026-11-28)
- While a character speaks, the mouth must keep moving the whole time the voice is going: shape changes every 2 frames, picked by loudness, never holding one shape. The Minotaur has three shapes (closed, half, open); people have four.
- The spoken line appears on screen as text beside the speaker, word by word, in quotation marks, newest word in yellow. Bold serif, cream with a dark outline. Never over the speaker's mouth, eyes or the thing they hold. Narration gets no text.
- Code: `mouth()`, `SUBS`, `subtitle()` in `build/maze_scene.py`.

### Fight and action shots (user, 2026-11-28: "show him punching, with scene changing and motion images, character motion")
- Action is told as a run of fast cuts, one pose per cut, never one static shot with a flash.
- Motion is shown with drawn effects: sideways speed lines and a smeared wall when someone runs, a burst of light streaks behind a close-up at the big moment, a star burst with rays at every impact, cracks and flying stones on a wall hit, a curved trail behind a thrown body, dust at the feet.
- Bodies lean into what they do (whole-body `lean`), heads tilt further, mouths open, eyes change. The hit character snaps back and looks shocked.
- Characters stay front-facing; a punch or grip is an arm driven straight out to the side toward the other character.
- Poses added: punch, windup, up, hold, brace. Code and effects (`action_bg`, `streak_bg`, `speed_h`, `burst`, `rays`, `cracks`, `rubble`, `dust`, `arc_trail`) are in `build/maze_fight_samples.py`.

### Pacing and reactions (user, 2026-11-28: "the start is a bit slow; in the hall and with the kids show emotions on their faces when anything happens, more movement")
- The opening gets to the creature fast: the establishing shot moves almost at once (hold under half a second), and the creature is on screen within about 7 seconds.
- Whenever something happens in a shot, every face in it reacts: the expression changes, the head turns, the body gives a small jolt. In a group the reactions run down the line one after another, about 0.13 s apart.
- A character is never left with one expression for a whole shot if the narration gives a reason to change it. People enter a shot (slide in fast) instead of already standing there when the line is about them arriving.
- The video ends with the channel card (user, 2026-11-28): the host's picture (`build/assets/unlearn_host.png`) in a gold-ringed circle at the left, and at the right "Follow" / "Unlearn History" (large, gold) / "for more stories like this", on the blurred last setting. The channel is called Unlearn History.

### Angles, views and poses (user, 2026-11-28: "every character was from the same angle, from the front; the reference has back angle, side angle, different camera angles; poses should change with the narration")
- Checked against the reference sheets: it uses three-quarter faces, profiles, backs of heads, over-the-shoulder shots, looking up at a ruler, looking down at a small figure on a patterned floor, and tilted frames.
- Never stage a whole video front-on. Each scene mixes views: front, three-quarter (`view="3q"`), profile (`view="side"`), back (`view="back"`); `flip=True` turns the character to the right.
- Camera angles to use: low angle for power (`persp=+.3`, set drawn leaning in toward the top), high angle for the weak one (`persp` negative, floor set seen from above, frame tilted with `roll`), over-the-shoulder (a big blurred dark back in one corner, the subject small and sharp beyond), profile in the foreground watching something far off.
- Poses follow the words: a new pose whenever the narration gives a new action (hammering, presenting, pointing, hand on chin, climbing with arms up).
- Code: `actor()` with views, `head_back`, `head_side`, `face_side`, `persp`, `roll`, `place` in `build/bull_samples.py`.
- CORRECTION (user, 2026-11-28, on the first angle samples: "you're still making the same character from the front; when it is side look, show the proper side look; better cinematic camera angles, not tilting"): a profile needs a body drawn in profile (`body_side`: belly forward, rump back, one arm in front, feet pointing ahead), never a narrowed front body. The back view drops front-only details (sash). Do not tilt the frame to fake an angle (`roll` is not to be used); get angles from the set drawing, the view, `persp`, and where the camera sits.
- Poses follow the narration word by word (same message): the moment the narrator names an action, the character snaps into it (thinking: fist on chin; an idea: finger up; hammering; knocking; presenting; arms folded; pointing; pushing; climbing; begging). Use the word timings to place each change, with a small pop.
- Word timings: `build/voice_*/words.txt`, made with faster-whisper from the narration (feed it audio decoded by ffmpeg; its own file reader fails on this machine).
- Check a view sheet (every view of each new character, `bull_samples.py ... 0`) before any story frame.

### Weird stories (user, 2026-11-28: "the opening scene should be the weirdest, and a similar weird ending")
- For weird-myth videos the hook is the strangest moment of the story, said and shown in the first sentence (Zeus about to swallow his pregnant wife), then the story is told from the start.
- The ending is a second strange image, not a moral.
- Introduce the main character before the weird act (user, 2026-11-28): when the hook names someone with a title ("Zeus, king of the gods,"), give those words their own shot showing that character high and mighty (thunderbolt raised, sun and rays behind), then cut to the weird moment, and show the other person exactly when the voice names them.
- Big physical actions are fluid, not one cut (user, 2026-11-28, about the swallow): show every stage. For a swallow: the mouth opens in steps, the victim is tossed and travels on one smooth arc, turning head-first and shrinking into the mouth, the mouth shuts in steps, cheeks bulge and wobble, a lump travels down the throat, then the satisfied face. This overrides the no-travelling rule for that moment.
- Athena story theme: Olympus above the clouds (deep blue sky, gold sun, white marble, gold trim), pale lavender shadow, gold rim light. Red burst background for the headache, gold burst for the birth, a red cave with two eye-windows for the inside of Zeus's head.
- White-haired characters: keep the scene shadow pale (shade about (.76, .73, .90)); the normal shadow tone turns white hair purple.

### Impact: guards, weapons and props (user, 2026-11-28: "when you showed the king first, show his guards to bring more impact; use this idea in other scenes, weapons or something like that")
- A ruler is never shown alone. His first shot has armed guards on both sides (helmets, spears, shields), slightly smaller than him, and they do something on the beat (spears struck on the floor, with a shake).
- Carry the idea through the video: guards behind him whenever he gives an order, guards standing over a victim, a crowd with pitchforks and torches, weapons in hands wherever the story allows. Every power or threat shot should have people and objects that show the power.
- The extras react too: when the ruler is shocked, the guards' faces change a moment later.
- CORRECTION (user, same day: "don't overdo it; in other scenes not the same guards, some other elements"). Keep it light: two guards at most, only in the throne shots and where the ruler threatens someone; no guards repeated in every shot with him. Other scenes get their own small details instead: tools on the workshop wall, birds in the sky, a ship on the sea. One or two quiet additions per place, never crowding the main character.
- Code: `dress_sets()` and `birds()` in `build/bull_scene.py` draw the set details.
- Code: `guard()`, `g_gear()`, `g_helmet`, `pitchfork()` in `build/bull_scene.py`. Guards are front view only (the helmet is not drawn for side or back heads).

### Vertical format (user, 2026-11-29: "make it in Instagram reel format so I can upload it on YouTube Shorts")
- Videos are now made vertical, 1080x1920 (9:16), for Reels and Shorts. The wide 2:1 version is no longer the target.
- The sets stay as 1920x960 pictures. In vertical mode (`--v` as the LAST argument of `bull_scene.py`) only the screen changes: each shot gets a tall camera, zoomed 1.6x on the main character, with the set's edge colours carried on above and below.
- Every shot must be checked on a vertical sheet: the automatic framing loses anything far from the main character (the bull, the anvil, the guards, the victim). Fix those with per-shot keys in `VOVR`: `vfocus=(x, y)` world point to centre, `vz` zoom factor, `vdx` / `vdy` nudge, `vink` for parchment shots.
- Spoken-line text sits centred at about two thirds down; the end card stacks the photo over the text.
- Mistake made: padding the set with a mirror of itself put an upside-down bull in the sky. Pad with the edge colours only.
- Covers for Instagram are tall too (see Cover images).

### Tall 9:16 sets, drawn for real (user, 2026-11-29: "I don't need these cutout scenes and that fake blur"; then "now make the whole video, both")
This replaces the padded / blurred conversion described above. That method is dead.
- Every set is drawn beyond the wide picture: 600 px above and 960 px below (sky with clouds or stars, roof beam and rafters, ceiling, more steps, more floor). `tall(builder)` in `bull_scene.py` draws the builder three times through a shifted window and stacks the strips. A builder must therefore draw in world coordinates past y 0..960 (floors to `H + 1000`, new things above `y = -20` so the wide picture does not change). `TP[0]` is True during these passes for the few shapes that must differ.
- Anything placed on a set (`place`, `dusk`, `mirror`) records how to make its tall version; `tallof(bg)` builds it when a shot needs it. A background with no tall version prints a warning and carries its edges on: fix that, never ship it.
- The drawn tall sets are saved in `build/_tall_<story>_<hash>.npz` (first run draws them, about 4 minutes).
- Framing: with nothing set, the main character is shown whole, head in the upper third, feet near the bottom. Wide shots and two-person shots need `vfocus` and `vz` in `VOVR`. After any change render `stills 0 99 --v` and look at every shot: nothing important may be cut by the left or right edge.
- Captions in this format: every spoken word, heavy capitals (Arial Black), white with a thick dark outline, two or three words at a time, the word being said in yellow, always at the same height (y 1400). Text comes from `voice_<story>/words.txt`; read it first and correct names and dropped sentences by hand (the transcriber wrote "Perilos", "Philares", "Hol" for "Whole", and dropped a whole sentence in Athena).
- Parchment shots in the tall format: each ink figure gets its own place on the page (`vlay`), stacked, not side by side.
- Athena was remade as `build/athena_scene2.py`, generated from `athena_scene.py` by a script (kept in the project as `build/make_athena2.py`). It uses the current character kit and the tall machinery from `bull_scene.py`. Athena cannot use the three-quarter view (her helmet uses the head's `extra` hook, and so does that view).

### Checking renders (user, 2026-11-29: "add a skill that will be checker ... every 30 minutes of the rendering")
- Use the `render-checker` skill for every full render: `build/render_check.py` every 30 minutes and on the finished file, and look at its frame sheets before sending.
- Do not run other heavy renders while a video is rendering; the Instagram cover render halved the speed of the bull render.

### Reference study 2: four vertical shorts (user, 2026-11-29)
- Full list of 120 faults in our work against them: `05-mistakes-vs-reference-shorts.md`. Read it before designing any shot.
- What their shorts do that ours must: drawn for 9:16 from the start (no padding, no blur fill); head in the top third; big foreground heads at the bottom corners; angled sets in layers; every narrated word on screen in heavy outlined capitals, a few words at a time, one word emphasised in red; labels for names and dates; hands with fingers and a thumb that really grip things; characters that never stop moving (slow sway) and bend the other way before an action; modern references, question-mark boards, icons, charts, maps with routes, split screens; a new picture and palette almost every shot; spin transitions between sections.
- How to study a link: open it in the browser, pause, and draw frames onto a canvas grid by seeking (`__sheet` helper), then screenshot; an overview across the whole video, then runs 0.1 s apart on actions.
- Use their craft only. Do not copy their characters or drawings.
- User's words on our vertical samples: scenes are cut and "that fake blur" is not wanted; remake the scenes for the format.

### Improve inside the approved look (user, 2026-11-29: "the previous one was 1,000 times better ... you just downgraded it to zero")
- I answered "redesign" by writing a new flat-colour character from scratch (`build/char2.py`). The user hated it. That file is dead; never build on it.
- The approved character (`character.py`) and the film lighting (`cine()`) are the base and must survive every change. New abilities are added to them, and shown as BEFORE / AFTER frames of the same shots before going into a video.
- Do not leave unreviewed drafts in `output/samples`; the user can open that folder.
- Hands now have four fingers and a thumb (`hand_shape()` in `character.py`, used by the front body and the profile body): open hand, pointing hand with a thumb, fist with a thumb on top and three knuckle lines. They are part of the arm's own shape, so they take the same outline, shadow and light as before.
- A held tool crosses the palm at a right angle to the forearm and the fingers are drawn over its handle, in the hand's own lit colour (`ham_side` in `bull_scene.py`).
- A front-view or three-quarter face can glance: actor key `look=(x, y)`. Use it so characters look at each other and at what they think about (used in four bull shots so far).
- Elbows (user said "Yes, continue", 2026-11-29): an arm is a straight upper arm and a straight forearm meeting in a round joint (`arm_tube()`), with a short crease inside a bent elbow (`elbow_lines()`). The crease is a small loose tick at the moment; it should reach the arm's outline.
- Blinking: `face_layer(..., blink=True)` draws shut eyes; `life()` in `bull_scene.py` makes every actor blink every few seconds and sway slightly (head and body) so nobody is a frozen drawing between pose changes. `still=True` on an actor turns it off. Shocked and scared faces do not blink.
- In-between poses swing the elbow and hand round the shoulder on an arc (`tween` in `bull_scene.py`), not along a straight line.
- Full-size test frames: `python build/bull_scene.py <out> frames <name> <shot:seconds> ...`. Shot numbers start at 0; count them in `SHOTS` before picking (I picked wrong numbers once).
- Old versions kept as `*_before_elbows_backup.py`.
- Old versions kept as `character_v1_backup.py` and `bull_samples_v1_backup.py`.

### Armies and smooth movement (user, 2026-11-30, on the first Spartans video: "when you show army, show the actual army ... why the movement are in low FPS, make it smoother")
- An army or crowd is drawn as real characters in rows (`army()` in `spartan_scene.py`: far rows smaller, higher, dimmer and softer). Never dots or tiny marks standing in for people, including on top-down shots.
- No instant pose switches (`sw` on a pose) and no 4-step in-betweens: every pose change moves through 10 eased in-betweens over about 0.2 s (`mv()` and the finer `tween()` in `spartan_scene.py`). Repeating actions (combing, stretching, shoving) use the same 10 steps.

### Music (user, 2026-12-01: "add a suitable song, copyright free for YouTube, subtle; the voice should be higher than that")
- Background music is made from scratch by `build/make_music.py` (plucked strings, frame drum, low drone), so nothing is downloaded and there is no copyright on it. `python build/make_music.py <narration> <video> <out.mp4> [dB under voice, default 18]`.
- Music sits about 18 to 21 dB under the voice and dips further while the voice speaks; drums drop out for the sad section. Section times (`FIGHT`, `SAD`) are set per story at the top of the file.
- I cannot hear it: report the measured levels and say the sound itself is unchecked. Keep the no-music file too.

### Camera angles (user, 2026-11-30: "camera angle shots of scenes ... showing them from behind in a different camera angle shot ... they should be tilted or something like that ... find 100 reasons for the camera angles")
- The study is `08-camera-angle-study-100-points.md`. Read it before writing a shot list. Every shot needs a reason for where the camera is.
- From behind, large and close: open a scene on backs, then show faces. Over-the-shoulder: one cut-off dark head or back in a bottom corner, swapping corners between shots (`over_sh()` in `spartan_scene.py`).
- Low camera (`persp` +.2) for rulers, villains and boasters, with a slanted line behind them. High camera (`persp` negative, or a top-down set like `build_top()`) for victims, crowds, land and aftermath.
- Top-down, map-like shots whenever the story is about a place; people shown as small models on it.
- Tilted frame is allowed again, but ONLY for trouble beats (arrows, a clash, a traitor, weapons), 5 to 10 degrees, on short shots, followed by a level one: `over=tilted(deg)`; captions stay level. This replaces the 2026-11-28 "do not tilt the frame" for those beats; calm scenes stay level and tilt is never used in place of a real angle change. (That tilt is wanted again is my reading of the user's message.)
- Front-on is only for a reaction close-up, a line spoken to the viewer, or a joke pose.

### Humour (user, 2026-11-30: "make the video funny ... that Discord type of writing when it is needed, only when it is needed ... freezing the screen ... they still have motion when the scene was still")
- The study is `07-humour-study-100-points.md` (four reference shorts, frame by frame). Read it before writing a funny script or staging one.
- Scripts: "raw" funny. Use true odd details and things people already know from today; do not invent random jokes. The narration stays almost straight; the pictures carry most of the jokes.
- One joke per sentence at most, on the exact word, never explained, gone in under 2 seconds.
- Chat-app screen: OFF by default. The user rejected it in the Spartans video (2026-11-30: "as I said, only when necessary. In this one, it looks shit ... show the actual kings"). When characters exchange words, show the characters themselves saying them. Use a chat screen only if the user asks for it in that video.
- Old wording, kept for the record: Chat-app screen: at most once per video, under 3 seconds, and only where the story really has messages or an argument. Dark full screen, channel name with a hash, a cheerful welcome line, short messages arriving one by one with the character's own head in the circle, a "... is typing" line.
- Freeze frame: one or two per video, 1 to 3 seconds. The picture stops, gets printed dots and darker colour, and something from outside enters it (a hand, a stamp word, a label strip).
- Held poses stay alive: when a body is still, one small thing keeps moving (smoke, cloth, hair, a comb, sparks, a blinking light) and the camera drifts. The pose itself can be the joke (bored, smug, cool) against a serious story.
- Screen devices from today, three to five per video in total, each only where the words call for it: sign held by a character, crossed-out door sign, chart built from icons, stamp word, thought cloud, picture-only speech bubble, game-style text box, shop or product card, checklist.
- Attitude poses to have ready: smug, bored, thinking, chef's-kiss OK sign, peace sign, facepalm, dramatic lunge, sneaky look over an object, evil grin with light behind.
- Take the method only. Do not copy the reference channel's drawings, and do not parody a named show or game character.

### Cover images (user, 2026-11-28: "cover images with massive character and all the main characters, and a small title or something weird saying the character")
- Every video gets a 1920x1080 cover: one main character massive (cut at the chest or waist), every other main character also in it, all with strong expressions, in that story's own setting and light.
- A short two-line title in heavy capitals (white line, yellow line, dark outline, slightly turned) that says the weirdest thing in the story ("HE ATE HIS WIFE"), plus one or two small hand-written notes with an arrow to a character ("his pregnant wife", "the inventor").
- Text never covers a face; check the finished cover before sending.
- Instagram version (user, 2026-11-29): the same cover as a tall 1080x1920 picture, main character massive in the middle, the others in front at the bottom, title and note inside the middle 4:5 part so the grid crop keeps them. `cover.py artig <story>` then `textig <story>`; output `output/covers/cover-<story>-instagram.jpg`. The tall art is three cross-faded tiles; two plain stacked tiles left a visible line across the Minotaur's face.
- Shorts covers, 9:16 (user, 2026-11-29, sent the reference channel's Shorts and Videos tabs: "make the cover image like this, the lighting and every single thing"). The study is `06-cover-study-100-points.md`; read it before making a cover. The rules that come from it:
  - A slanted pale strip (mint or ice blue) right across the picture, turned 6 to 10 degrees, dark edge, hard shadow; heavy narrow capitals with a thick dark outline; white plus ONE loud colour (red or yellow) on the words that matter. Strip at the top or low across the chest, never across a face.
  - One massive character cut by the frame, a small victim or prop for it to react to, things overlapping, stacked top to bottom. Keep the bottom-left corner free (the view count sits there).
  - One clear light source, rim light, darker and softer background, dark corners. Finish: colour fringe at the edges, grain, faint printed dots, a little sharpening.
  - Loose marks ("?!") in the same outline style are allowed; never on a face.
  - Second pass (user said "yes, improve covers"): a red arrow with a dark outline plus a short word label in heavy capitals ("LUNCH" on the wife, "THE INVENTOR" with an arrow to the bull's door); brush-mark texture and pen hatching in the finish; the tyrant bigger with firelight on his face. Mistake: the first texture was too strong and in two directions, so it looked like dirty woven cloth over the white faces. Keep it faint, one direction, and only in the mid and dark tones.
  - Code: `build/cover_v.py` (`art <story> [variant ...]` renders layouts from `cover_v_spec.py` in tall mode using the drawn tall sets, slow start; `text [story]` applies the finish, strip and marks from `cover_v_text.py` in seconds). Output `output/covers/cover-<story>-9x16.jpg`. Render several layouts in one run and pick, because each run takes minutes to load.
  - Mistakes made: the scene file was compiled under a short name so `inspect.getsource` failed (compile with the full path); the fire is drawn over the characters, so a big head placed in front of it wore the fire like a crown (keep foreground heads clear of fire and glow effects); a mark was first placed over the wife's body.
- Code: `build/cover.py` (`art <story>` renders the picture from the scene file's own characters and sets, about 3 minutes; `text` adds the title and notes in seconds). Output `output/covers/cover-<story>.jpg`.

### Animal and object characters (fox, rabbit, carrot; 2026-11-30, "make this in the same style, show villain, emotion in the faces")
- Sample frames approved by the user on 2026-11-30 ("Now make the full video"), with no changes asked for.
- Animals get their own anatomy but are built from the approved kit's parts, in `build/fox_kit.py`: same ink outline, same arms with elbows and hands with fingers, same poses (`C.POSES`), body and head as two layers, the approved face (thin brows, eyes 42% down, mouth just under) with animal eyes and teeth added. The scene file sends any `who` listed in `FK.CRIT` to `FK.crit_actor`.
- Views drawn for real: front, true profile (snout, one eye, tail behind) and back. No three-quarter view for animals yet.
- The same character must be able to look like the villain and the hero, because the story turns on that: fox `expr="evil"` (yellow slit eyes, heavy brows, grin full of teeth) against `who="hero"` (cape, hands on hips, happy); rabbit `expr="happy"` against `expr="monster"` (red eyes, huge mouth, two great teeth). The light changes with it: red sun and red rim for the villain or monster, gold rays for the hero.
- The rabbit's ears act: `ears="down"` for scared and sad.
- Heads with tall ears are drawn 450 units lower on the canvas and moved back up when placed; the canvas ends 83 units above the top of a normal head and would cut them.
- "From the carrot's point of view" is shown with the camera, not with words: the camera sits in the furrow among the carrots (their backs and raised arms at the bottom of the frame), looking up at the animal (`persp` .14 to .20).
- Mistakes on the first pass: the rabbit's body was as long as a person's (now squeezed to 64%, `RK`); the carrot's arms reached across the frame and its presenting arm covered the listener's face (mistake 16 again; check every pose against the other actor's face); foreground carrots stood so low that the caption hid them (anything that matters must top out above screen y 1300); a figure placed at x 600 with a tail was cut by the left edge.

### Animals stand and move like animals (user, 2026-12-01, angry, after the donkey video: "why the fuck are the animals also standing like humans? Animals should be like the animals")
- This replaces the fox-kit method above for every new animal: no person's body with fur on it, no arms with hands, no standing on two legs. Draw the real animal's body: a frog crouches on four legs with big folded back legs and webbed toes; a donkey stands on four legs with a long back; it climbs, jumps, falls and walks the way that animal does.
- The face rules still apply (eyes that carry the feeling, lids and brows, mouths that move when they speak), placed where that animal's face really has them.
- `build/frog_kit.py` is the first kit built this way (side, front, back, climbing on a wall from behind, falling). Use it as the pattern.
- The fox, rabbit, carrot and donkey videos are already made in the old way; do not reuse their bodies for a new video.

## 4. Movement rules

- Hold poses. Change pose with one or two in-between frames (about 0.1 s) and a small overshoot.
- When a limb moves inside a pose, move it over about 0.3 s, slow at both ends.
- The head leads and moves separately from the body.
- One thing moves at a time. Background characters stay still or tremble slightly.
- When a character speaks a line (narrator voice), that character is alone in focus and its mouth moves for exactly the length of the line; every other mouth stays closed.
- More emotion, same held-pose style: every shot gives each visible character a clear feeling (brows, eyes, mouth shape, head angle, arm pose) and the feeling changes on the word that causes it. Creatures get faces and reactions too, not one fixed drawing.
- Mouth swaps about ten times a second between five shapes, driven by the voice loudness.
- No visible loops, no constant bobbing.
- Characters never travel across the frame. To move someone, CUT: show them at the start place, then cut to a new shot with them already at the new place.

### Movement quality (user, 2026-11-29, after a frame-by-frame check of the bull video: "tell me the mistakes in the movement ... more movement, objects better drawn, more depth")
This replaces "change pose with one or two in-between frames" above with a stricter rule, and overrides "one thing moves at a time" for the acting character.
- No two-drawing actions. Every change of pose travels through in-between drawings: at least three (a quarter, half, three quarters of the way) over about 0.1 to 0.15 s. Code: `seq()` and `tween()` in `build/bull_scene.py`.
- Every action has three parts: a wind-up the other way, the action, and a settle or bounce after it.
- The whole body acts, not one arm: the body leans into the action, the head tilts with it, and comes back after. Code: `kat()` gives the 0..1 amount to lean with.
- A prop never vanishes. A held thing is drawn in every frame, attached to the hand, and follows the arm (hammer: `ham_side`).
- Contact is real: a fist, hand or tool ends exactly on the thing it touches, and the effect (spark, ring) starts at that point. Work the contact point out from the pose, do not guess it.
- Things that are worked on change: the metal on the anvil gets flatter with every blow.
- Doors, lids and levers swing through in-between states; they never jump from open to shut. Code: `build_door()`, `door_bg()`.
- Getting into or through something is shown in stages (reach, pull up, body in, legs last), with the body hidden by the edge of the opening. Code: actor key `clip` (a world-space shape) and `HOLE`.
- Bystanders in the shot react when the action lands (face change, small pop), a beat later.
- Shadow colour must fit the light on the character: no purple hands in front of glowing bronze. Override `shade` on such shots.
- Before any full render, pull each action shot out at 15 frames a second and look at every frame (ffmpeg `fps=15,tile`). A sheet with two frames per shot does not show movement faults.
- Still missing in the engine (say so, do not pretend): eyes cannot look in a direction or blink, legs and feet cannot step, hair and cloth do not move.

## 5. Mistakes made, and the rule that prevents each

| # | Mistake | Never again |
|---|---------|-------------|
| 1 | Built and rendered a whole scene when only a script was asked for. | Do only the stage requested, then stop. |
| 2 | Delivered a script as seven separate labelled blocks. | One block, always. |
| 3 | Wrote a multi-voice script; the user can only make one voice. | Narrator only. |
| 4 | Characters 3.5 heads tall with a big head. | 5 heads. Measure against the reference crop before drawing. |
| 5 | Wide shoulders, no belly. | Shoulders narrower than the head, belly widest. |
| 6 | Thin arms, big ball hands. | Thick arms, blunt mittens. |
| 7 | Thin stick legs. | Thick stubs with a flared flat base. |
| 8 | Mouth placed near the chin. | Mouth just under the eyes, blank chin. |
| 9 | Huge afro hair, zigzag fringe, then square side bars. | Tall but hugging, arched scalloped hairline. |
| 10 | Yellow halo outline round every character. | No halo or rim. |
| 11 | Added light over the outlines so they turned pale and washed out. | Keep ink dark; keep glow and bloom low. |
| 12 | Arms drawn as separate tubes with their own outline stuck on the torso. | Melt arm and torso into one smooth shape at the shoulder. |
| 13 | A shadow band across the chest and shoulders. | Only a faint shadow under the chin. |
| 14 | Hair shaded with a hard vertical split. | Shade by shape with a soft edge. |
| 15 | Bent arms broke into stray triangles (shape folded over itself). | Build limbs from stamped circles along the path. |
| 16 | A foreground shape covered the character's pointing arm. | Check every sample for anything hiding the subject. |
| 17 | A main character was hidden behind others in a group. | Speaker or subject always in front and unobstructed. |
| 18 | A caption covered a label on screen. | Keep the bottom 12% clear of picture text. |
| 19 | Reused a variable name (`SH`) so a size became a colour and the render crashed. | Never reuse engine names in a scene file; use `E.` for engine values. |
| 20 | Drawing code ran on the whole canvas and a render took over 10 minutes. | Work only inside each shape's bounding box. |
| 21 | Sent samples I had not looked at after the last change. | View every image after the final render, or say which were not viewed. |
| 22 | Showed everyone in focus in every shot. | Use selective focus in some shots. |
| 23 | A blurred foreground character's arm covered the faces of the line-up in a check frame. | Foreground figures stay at the frame edge and never cross a face; render check frames for every shot before the full render. |
| 24 | Made the envoy walk across the hall. The reference never moves a character across the frame. | Change the shot instead of moving the character. |
| 25 | Opened on an empty map with only labels and a route. | Populate maps with costumed people and cut to close-ups. |
| 26 | Map figures were first placed on top of the ATHENS label. | Place figures beside labels and check the close-up frame. |
| 27 | In the last wide shot the envoy was placed in the shadow side of the hall, squeezed between two others, and turned purple. | In wide shots keep main characters on the sunlit side with clear space round them; check the shade line before placing anyone. |
| 28 | First Minotaur was a plain bull head on a body, ink only, with one fixed face. | Design creatures from the reference's own creature frames, in full colour with expressions. |
| 29 | First maze samples lit the Minotaur and Theseus by ambient light only, so they were almost invisible. | Put a warm light near every main character in dark sets. |
| 30 | Put the Minotaur's bull head on the human pear body; the user said it looked weird, not brutal. | Mythical creatures get their own anatomy, never the human body. |
| 31 | Over-designed the Minotaur as a detailed bodybuilder; the user wanted the simple bull from the first video. | Reuse the approved earlier drawing; simple shapes, no added detail. Ask which earlier piece is meant if unsure. |
| 32 | Kept inventing new lighting (flat warm hall light, grey maze) while the user's favourite look was the first video I made. | Use the minos-scene look for every scene; when the user praises earlier work, reuse its code, not a new idea. |
| 33 | Drew the Minotaur's arms as separate outlined tubes stuck on the body (mistake 12 again, on a creature). | The continuous-shoulder rule applies to every figure, creatures included. |
| 34 | Minotaur was an egg-shaped blob with a small head and arms out of proportion. | Check creature proportions on a full-body sheet next to a human before showing any story frame. |
| 35 | Copied the white sea bull's colour onto the Minotaur. | Copy style and shapes from approved work, but give each creature its own true colours. |
| 36 | Opened the maze story with the sea, moon and rain from minos-scene and painted the whole maze in its night blue. The user had asked for that video's essence, not its scenes or colours. | Copy the craft only. Every setting and the colour theme must come from the current story's script. |
| 37 | First palace opening was one flat three-step building on a plain sky; the user asked for better, more complex, more cinematic world building. | Establishing shots follow the world-building rules: layers, light source, many parts, depth. |
| 38 | Speaking mouths held one shape for stretches and there was no sign on screen that the character, not the narrator, was talking. | Mouth changes every 2 frames while the voice is going, and the line is shown as text beside the speaker. |
| 39 | First subtitle positions covered the Minotaur's mouth and Theseus's pointing arm. | Check a frame of every subtitle; keep text off faces, hands and props. |
| 40 | Zeus's white hair and beard came out purple because the standard shadow tone was multiplied onto white. | Use a pale shadow for white hair and check the hair colour in the first sample. |
| 41 | A fly's flight path drawn from loose points became random scratches across the frame. | Draw paths as one smooth curve cut into even dashes. |
| 42 | A lying ink figure was placed so its head went off the right edge of the frame. | A figure lying down needs its full height as width; check frame edges on the check sheet. |
| 43 | The blacksmith's axe blade was first a plain five-sided block. | Draw blades and curved props with an arc of points, not a few corners. |
| 44 | Every character in three videos was drawn from the front; the reference changes angle constantly. | Mix views and camera angles in every scene (see Angles, views and poses). |
| 45 | First profile heads had the face buried under hair, and a low-angle figure's head was cut by the black bar. | In profile the face needs the front third of the head clear; check bars against heads. |

| 46 | Hammering was two drawings with a hard jump, and the hammer was not drawn at all on the strike. | In-betweens for every action; props drawn in every frame, attached to the hand. |
| 47 | The knocking fist stopped short of the bronze and the ring of light appeared beside it. | Compute the contact point from the pose and put the effect there. |
| 48 | "Climbed in" was one frozen pose sliding upward; he never went through the door. | Show entering in stages and clip the body to the opening. |
| 49 | The door went from open to shut in one frame; the pushing hand was not near it. | Swing doors through in-between states; move the hand with the door. |
| 50 | Night shadow colour turned a hand and face purple in front of glowing bronze. | Check skin colour on every shot; override the shade where the light is warm. |
| 51 | Vertical framing cut characters and objects at the frame edge. | Zoom out for shots with more than one subject; keep heads, hands and props away from the edge; check every shot on a vertical sheet. |
| 52 | Rendered an Instagram cover while a video was rendering; the render ran at half speed. | Nothing else heavy runs during a render. |
| 53 | Spartans video, 2026-11-30: helmets and crowns crashed the three-quarter, side and back views, so I staged the whole video front-on and started the render. The user stopped it ("where are the poses, the side angle, other camera angle shots ... you had that in the rule book"). | A view that crashes is a bug to fix, never a reason to stage front-on. Every head piece needs a front, three-quarter, side and back drawing (`HATS` and `head_v` in `spartan_samples.py`). Before any render, go down the shot list and count the views: front must be the minority, with profiles, backs, over-the-shoulder, low and high camera in every scene. Send the check sheets for approval before rendering a video. |
| 55 | Operation Cowboy full video, 2026-12-01: arms had a hinge and a crease line at the elbow, sleeves looked like stiff slabs, and characters stood frozen in one pose per shot. The user: "there should never be separation for their elbow, it should just be a smooth arm, curving"; "look at the bull video, you change the poses very well"; "make the characters every single pose before rendering". | Arms are one smooth curve from shoulder to hand: no elbow joint, no crease (`C.arm_tube`, `C.elbow_lines` in `cowboy_samples.py`). Life comes from changing whole-body poses on the words (with in-betweens) plus a slow whole-body sway, not from wiggling hands. Before any video render, make the pose sheet (`cowboy_scene.py output poses`: every shot at 5 moments) and get it approved. |
| 54 | Operation Cowboy samples, 2026-12-01: the moustache, glasses, crazy eyes and sweat drops were drawn on the head layer or as a flat front-view overlay. On a three-quarter or tilted head they slid off the face: eyes past the cheek, brows outside the head, the moustache beside the mouth. The phone was a stick across the face, and in the panic shot the face was cut off at the edge. I sent the frames without looking closely. The user: "their eyebrow, beard, mustache, everything is going out of their face". | Anything that belongs to the face (moustache, glasses, special eyes, sweat, tears) is drawn ON the face layer (`face_x` with `expr="base+mods"` in `cowboy_samples.py`), so it turns, tilts and glances with the face. Never draw face parts in screen space. Before sending any frame, open every single frame at full size and check: every feature inside the face, hands attached to arms, props in the hand, faces not cut by the frame edge, text on its object. |

## 6. Files

- `10-shorts-study.md` and `reference/shorts/<id>/`: study of 6 Historically Shorts (videos, captions, frame sheets, cut lists), 2026-12-03.

- `build/engine.py`: drawing toolkit.
- `build/character.py`: current approved character and sample sheets.
- `build/court_v2.py`: CURRENT scene file. Full 40.5 s court scene (output `output/court-scene-full.mp4`) using the approved character, the throne hall (now in `engine.py`), and the user's narration. Shots are timed to pauses found in the narration with silence detection.
- `build/maze_samples.py`: sample frames for the maze scene (Minotaur, emotions, side staging, maze set). Holds `bullhead()`, `build_maze()`, `compose()`.
- `build/voice_maze/narration.mp3`: the user's narration for the maze scene, 54.1 s.
- `build/maze_scene.py`: CURRENT maze video, 54.1 s, 26 shots, output `output/maze-scene.mp4`. Loads characters and `cine()` from `maze_samples.py`. Check frames: `python -u build/maze_scene.py output stills` writes `output/maze_sheetN.jpg`. Holds `build_palace()` (palace above, maze cut-away below), `MAZE_W`, `HALL_NIGHT`, `WARMLOOK`, `LAMPLOOK`. `build/maze_scene_blue_backup.py` is the rejected blue version with the sea opening.
- `build/maze_scene2.py`: CURRENT. Maze story v2, 85.4 s, 46 shots, output `output/maze-scene-v2.mp4`. Loads shared code from `maze_scene.py` and fight code from `maze_fight_samples.py`. Check frames: `python -u build/maze_scene2.py output stills [first] [last]` writes `output/maze2_sheet*.jpg` (two frames per shot).
- `build/voice_maze2/narration.mp3`: narration for v2, 85.4 s.
- `build/athena_samples.py`: sample frames for the birth of Athena story (Zeus, pregnant Metis, Athena with helmet, giant swallowing mouth, pain face, fly, Olympus, inside of the head). Output `output/samples/athena-*.jpg`. `build/voice_athena/narration.mp3` is its narration, 81.7 s.
- `build/athena_scene.py`: CURRENT. Birth of Athena video, 81.7 s, 44 shots, output `output/athena-scene-v3.mp4`. Loads characters and `cine()` from `maze_samples.py`, effects from `maze_fight_samples.py`, Zeus/Metis/Athena and sets from `athena_samples.py`. Check frames: `python -u build/athena_scene.py output stills [first] [last]` (sheets `output/athena_sheet*.jpg`); one frame: `... frame <shot> <time>`; parallel render: `... part <first> <last> <file>` then join with ffmpeg concat. Holds `build_oworld()` (two-screen Olympus world), the blacksmith, `axe_u`, `crack_after`, `window_after`, armour close-ups (`p_helmet`, `p_spear`, `p_shield`), per-line subtitle timing.
- `build/bull_samples.py`: sample frames for the bronze bull story with the new views and camera angles. Output `output/samples/bull-*.jpg`. `build/voice_bull/narration.mp3` is its narration, 79.9 s.
- `build/bull_scene.py`: CURRENT. Bronze bull video, 79.9 s, 46 shots, output `output/bull-scene.mp4`. Same modes as `athena_scene.py` (stills, strip, part). Holds `build_akragas()`, `build_inside()`, fire, sound arcs, bolt close-up, pipes, parchment diagram, crowd from behind.
- `build/cover_v.py`, `cover_v_spec.py`, `cover_v_text.py`: tall 9:16 covers in the reference Shorts look (bull, athena). `06-cover-study-100-points.md` is the study behind them.
- `build/cover.py`: cover images for maze, athena and bull; add a new story by adding its composition under `art` and its title under `SPEC`.
- `build/hdr_samples.py`: ten HDR-style colour grades of one still from a video (`python build/hdr_samples.py <video> <time> output/hdr`), for choosing a grade. No grade chosen yet.
- `build/fox_kit.py`: the fox, the rabbit and the carrot (heads front / side / back with expressions, bodies, cape, scarf, `crit_actor`). `python -u build/fox_kit.py <folder>` draws two test sheets in seconds, without loading the scene code: use it to check a new animal or face before any frame.
- `build/fox_samples.py`: sample frames for "who is the villain" (fox, rabbit, carrot), 91.9 s narration in `build/voice_fox/`. Holds `build_meadow()`, `build_wood()`, `build_field(mode)` (day, doom, hero), saved tall in `build/_tall_fox_<hash>.npz`. Output `output/samples/fox-*.jpg`. One run takes about 5 minutes (it loads `bull_scene.py` first).
- `build/fox_scene.py`: CURRENT. "Who is the villain" video, 91.9 s, 51 shots, output `output/fox-reel-9x16.mp4`. Loads `fox_samples.py` up to its sample frames. Modes as `spartan_scene.py` (stills, strip, frames, part); sheets `output/fox_vsheet*.jpg`; parts `output/_fv1..3`.
- `build/court_scene.py`: old staging with the older character. Do not use.
- `build/minos_scene.py`: first finished 29 s scene (old character).
- `build/voice_court/narration.mp3`: the user's narration for the court scene, 40.5 s.
- `03-voice-script.md`: old multi-voice script, superseded by the narrator-only script.

## 7. Change log

- 2026-11-27: Style analysed (100 points), first test shot, Minos scene with robot voices.
- 2026-11-27: Court scene script rewritten for a single narrator; user's narration received.
- 2026-11-27: Characters made taller, lighting deepened, selective focus added.
- 2026-11-27: Character re-analysed (100 character points) and rebuilt: 5 heads, pear body, thick arms, stub legs, compact face, body and head as separate layers.
- 2026-11-27: Shoulder made continuous with the arm, shoulder shadow removed, join smoothed so there is no separation. Approved direction so far.
- 2026-11-27: Rule book created.
- 2026-11-27: 15 s sample video built (`court_v2.py`): map, ink figures, wide hall with the envoy walking in, the count along the line, envoy in focus, king begging, focus pull from king to envoy. Movement used: walk bob, head sway, pose swaps with overshoot, head jolts on the count.
- 2026-11-27: User feedback on the 15 s sample: no travelling characters (cut instead), and maps must show the people of each place with close-ups. Walk replaced by two cut shots; map opening rebuilt as wide map, Athenians close-up, Cretans close-up.

- 2026-11-27: User approved the 15 s sample. Full 40.5 s scene built: 24 shots. New: prince (auburn hair, circlet, deep blue and gold), Minotaur as an ink figure (bull head on the standard body), poses "ask" (one hand up) and "self" (hand on chest), door light burst, king's head shake.

- 2026-11-27: User feedback on the full scene: more emotion in characters and creatures, better character display, and characters may speak in the narrator's voice with proper mouth movement when one character alone says something important. 1-minute Minotaur labyrinth script written; waiting for corrections and voice.

- 2026-11-27: Maze narration received (54.1 s). User asked for a proper Minotaur in the style and for side staging of a character explaining. Six sample frames made: Minotaur sheet, emotion sheet, Ariadne speaking at the side, wide maze, Minotaur speaking, Theseus answering. Waiting for approval before building.

- 2026-11-27: User rejected the Minotaur on a human body. Rebuilt with its own muscular body, hooves, bigger sunken head and wide horns; samples 1, 5 and 6 re-rendered. Waiting for approval.

- 2026-11-27: User rejected the bodybuilder Minotaur and pointed to `minos-scene.mp4`. Minotaur redrawn from that bull (white, simple, glowing). Samples 1, 5, 6 re-rendered. Waiting for approval.

- 2026-11-27: User said the first video's cinematography and lighting were the best and to copy them; human characters stay. Maze samples 3 to 6 redone with that look.

- 2026-11-27: User approved the minos-scene look ("better") and asked for the Minotaur's arms to blend into the body. Arms melted into the body shape.

- 2026-11-27: User approved the dark Minotaur and said build. Maze video built: harbour opening, eyes in the doorway, ink "half man, half bull", the children, Ariadne's spoken line, one-word cuts for left/right/left/bones, the two spoken lines in the maze, dawn ending. Mouths move only inside the three spoken lines, driven by loudness.

- 2026-11-28: User said the sea opening was not needed and that only the essence of minos-scene should be copied, with colours fitting this story. Sea, rain and blue removed from the maze video. New opening: the palace of Crete at dusk, camera travels down under the ground to the maze with red eyes at its centre. Maze recoloured to warm torch-lit stone. Ariadne's scene moved to the lamp-lit palace hall. Ending is the palace at dawn. Video re-rendered.

- 2026-11-28: User called the warm version "awesome" and asked for a better opening world, visible mouth movement on spoken lines, and subtitles for those lines. Opening rebuilt as a layered two-screen world (sunset, mountains, large tiered palace with fire bowls, earth cut-away, big torch-lit maze). Mouths made livelier, Minotaur given a half-open shape. Spoken lines shown word by word beside the speaker. Video re-rendered.

- 2026-11-28: User approved the maze video ("everything was awesome") and asked for a longer complete script that also tells how Theseus beat the Minotaur. Script v2 written (about 80 s); waiting for the new voice file. Changes to make when the voice arrives: (1) faster pacing at the start, get to the Minotaur sooner, shorter holds; (2) in the hall and children shots, faces must react when something happens (expression changes, head turns, small jolts), more movement; (3) new fight shots: charge, horns hit the wall, Theseus holding the horns, thrown and getting up, final blow; (4) walk out along the thread to daylight and Ariadne at the door.

- 2026-11-28: New narration received for script v2 (85.4 s, `build/voice_maze2/narration.mp3`). User asked for sample frames of the fight first. Six fight samples made in `output/samples/fight-*.jpg` (charge, horns hit the wall, holding the horn, thrown, wind-up, the blow). Waiting for approval before building the full v2 video with the earlier requested changes (faster start, more reactions in hall and children shots, follow end card).

- 2026-11-28: User approved the fight frames and asked for the full v2 video with all earlier requests. Built `maze_scene2.py`: faster opening, children and hall shots with reactions, full fight (charge, dodge, wall hit, second charge, horn grab, hold, thrown twice, getting up twice, the Minotaur's doubt, last charge, wind-up, the blow, silence), walk out along the thread, daylight, Ariadne at the palace, follow card.

- 2026-11-28: Maze v2 video delivered (85.4 s). User asked for a new weird story with the weirdest moment as the opening; chose the birth of Athena. Script written with the hook "Zeus swallowed his pregnant wife"; voice received (81.7 s). Eight sample frames made (hook, Zeus's spoken line, the fly, the swallow, problem solved, the headache, inside the skull, Athena born). Waiting for approval before building.

- 2026-11-28: User approved the Athena sample frames and asked for the whole video. Built `athena_scene.py`: hook (mouth opens on "swallowed"), rise through the clouds to Olympus, prophecy and Cronus as ink drawings, Zeus's spoken line, the fly, the swallow, headache run (red burst, blows from inside, ringing), zoom into the head, Metis at the forge, helmet / spear / shield one cut each, the scream and the shaking mountain, the blacksmith with his axe (three spoken lines), the swing, the crack, Athena climbing out, the owl, the patched head, and the ending: a round window in Zeus's hair with Metis inside telling him what to do. Rendered in three parallel parts.

- 2026-11-28: User approved the Athena video ("everything is awesome") with one change: the opening words "Zeus, king of the gods" now get their own shot of Zeus with a raised thunderbolt, then the cut to Metis on his fist as the voice says "swallowed his pregnant wife". Output `output/athena-scene-v2.mp4` (new opening rendered, rest reused from the first render).

- 2026-11-28: User asked for a fluid swallow at the hook and a channel call-to-action with their picture. Swallow rebuilt in stages (`zgulp`, `zfull`, `met_at`, `lump_after`), end card rebuilt with the photo in a circle and "Follow Unlearn History for more stories like this". Output `output/athena-scene-v3.mp4`. Added `strip` mode (many test frames in one run).

- 2026-11-28: Athena v3 approved. Bronze bull script written and voiced (79.9 s). User asked for varied angles, views and poses like the reference before building. Added character views (three-quarter, profile, back), low and high camera, tilted frame, over-the-shoulder; drew the bronze bull, Perillos, Phalaris, courtyard day and night, throne hall from below, workshop, floor from above. Eight sample frames made. Waiting for approval.

- 2026-11-28: User said the angle samples still used front-drawn characters and asked for proper side views, better camera angles without tilting, poses that change with the narration, and the full video. Drew a true profile body, fixed profile heads, got word timings with speech recognition, and built `bull_scene.py` (46 shots).

- 2026-11-28: User asked for cover images for all three videos. Built `cover.py`; first Athena layout had the title over the wife's head and Athena cut off at the edge, fixed by moving the title to the empty top-right and Athena to the right.

- 2026-11-28: User asked for 10 HDR colour grading samples on one busy still. Made from the city shot of the bull video (`output/hdr/`). Waiting for the user to pick one.

- 2026-11-28: User dropped the HDR grading idea and asked for more impact: guards round the tyrant and weapons in other scenes. Added guards with spears and shields to seven bull shots and pitchforks to the crowd; check frames in `output/bull_guards_1.jpg`. Previous scene file kept as `build/bull_scene_v1_backup.py`. Full video not re-rendered yet.

- 2026-11-28: User said not to overdo the guards and to use other elements elsewhere. Cut to two guards in the throne shots and two over the begging man; removed them from the courtyard shots; added a tool rack in the workshop, birds over the courtyard and city, a ship on the sea. Check frames `output/bull_impact_1.jpg`. Full video not re-rendered yet.

- 2026-11-29: User asked to stop the wide bull render and remake the bull and Athena videos vertical (Reels / Shorts), Athena also in the new style (views, poses on the words, impact props), and asked for a render checker skill. Wide render stopped. Vertical mode added to `bull_scene.py`, 16 vertical sample frames sent (`output/bull_vertical_1.jpg`). Checker written (`build/render_check.py`, `.claude/skills/render-checker`). Waiting for approval of the vertical look before the full bull render; Athena restage not started. Wide scene file with guards kept as `build/bull_scene_wide_guards_backup.py`.

- 2026-11-29: Frame-by-frame check of the bull video's action shots found two-drawing movement, a vanishing hammer, no real climb, a door that never swings. Added in-between poses, a hammer fixed to the hand, a flattening piece on the anvil, door swing states, a clipped climb through the doorway, warmer shade on the door shots; vertical default zoom reduced from 1.6 to 1.45. Sample clip of the five reworked shots made for the user. Still to do on request: taller, better drawn sets with more depth, more movement in the remaining shots.

- 2026-11-29: User rejected the converted vertical samples (cut scenes, fake blur fill, no real hands holding the hammer) and sent four reference shorts. Studied them frame by frame; wrote 120 faults in `05-mistakes-vs-reference-shorts.md`. Fixing not started.

- 2026-11-29: Dropped the new-rig draft. Added fingers, thumbs and a real hammer grip to the approved character; before / after frames in `output/samples/hands-before-after-*.jpg`. Not done yet: elbows, blinking, tall sets, captions.

- 2026-11-29: User approved the hands. Added elbows, blinking, glances, arc in-betweens and a slow idle sway, all inside the approved look; before / after in `output/samples/elbows-before-after-*.jpg`, clip `output/motion-sample-elbows-blink.mp4` (wide, silent, five shots). Not done yet: tall 9:16 sets, on-screen captions, richer sets and props, bigger actions (wind-up, settle).

- 2026-11-30: User sent a finished narration (91.9 s, not a history story: a fox, a rabbit and a carrot, "the law of perspective") and asked for the same style with a villain and emotion in the faces, sample frames first. Word timings made (`build/voice_fox/words.txt`; a file written by PowerShell starts with a hidden mark that breaks the caption loader, so save it without one). Built `fox_kit.py` and `fox_samples.py`; eight frames and two character sheets in `output/samples/fox-*.jpg`. Waiting for approval; no video rendered.

- 2026-11-30: User approved the fox samples and asked for the full video. Built `build/fox_scene.py` (51 shots, 91.9 s): villain reveal with close-ups on teeth and eyes, the camera dropping to the carrot's height, the monster, the pull and the bite, the hero with cape, the young rabbit's question, the scarf card for "you know how that ends", the split screen for "the law of perspective", then people who grow carrot tops and a listener who grows rabbit ears. Devices used: label strips, stamps, a counter card, a thought cloud, a road sign crossed out, a heart behind bars, map pins. Mistakes found on the check sheets and fixed before rendering: a carrot's "chin" and "plead" poses put its hand over its own face (its face is on its body; use hips, wave, up, point); the raised single finger ("idea") on a big hand reads as a rude gesture (use the open-hand wave); marks on the back of a head read as a sleeping face (leave backs plain); very close shots show the shadow shape as a hard split down the face (lighten `shade` on them); the lower half of the split screen showed only a belly (slide that half down).

- 2026-12-01: Frog video (deaf frog climbs the tower, 93.2 s, `build/frog_scene.py`, 38 shots, `build/frog_kit.py`). The user complained that the animals stood like humans, so the frogs were redrawn as real frogs: crouched on four legs, side view, front view, and seen from behind while climbing the wall. Sets: marsh with the tower, close wall, the tower edge against the sky, a view straight down the tower, and the sunset top. Mistakes fixed from the check sheets: a `None` stop time crashed the climber (blank shot); racers too small; close frogs too big and cut by the frame (a .28, vz 2.2); water drawn as a box instead of full width; shout arcs covering faces (move them above the heads). Still weak: the clinging frog's profile looks egg-shaped, the splash frog is mostly under water, the frogs in shot 19 are small. Cover: big angry frog behind on the left, the proud hero in front on the right, the crowd behind, title "THEY SAID STOP. BE DEAF." across the middle.

- 2026-12-01: User on the frog video's music: "Remove that music ... I think that sounds shit." Sent the voice-only version (`output/frog-reel-9x16-nomusic.mp4`). The generated music (`frog_music.py` / `fox_music.py` style) is rejected: deliver videos with voice only unless the user asks for music and approves a sample of it first.

- 2026-12-01: The frog video is for the user's other page, "Unlearn". The end card now reads "Follow / Unlearn / for more stories like this" with the new photo `build/assets/unlearn_host2.jpg` (suit, blue background; crop (970, 294, 2459, 1784)). Set `HOST` in the scene file right before the last exec, because bull_scene loads the old photo earlier. Ask which page a video is for, and use the matching card.

- 2026-12-02: Snake and the saw (82.05 s, UNLEARN page, `build/snake_scene.py`, 37 shots, `build/snake_kit.py`). The user wanted the snake to feel in motion through "scenes and poses different ... multiple poses", not full animation. The kit draws a real snake (no limbs): a body built from short overlapping pieces drawn tail to head, so coils crossing over themselves keep their outline. Poses: slither (a travelling wave, `ph` rises with time while it slides), coil, rear, strike, head, wrap round the saw (the back loops are drawn before the blade and the front loops after it), and dead. The sets are the yard under the moon, the workshop and the bench close up, with night, fury (red), morning and grey looks. Fixes from the check sheets: the yard snake was tiny and under the captions; the strike head was cut by the frame edge; the "Dead." close-up missed the head; the snake left the frame too fast in "let go". `CARD_BG` must be set in each scene, or the end card shows the bull video's temple.

- 2026-12-02: Manipulator vs overthinker (76.2 s, UNLEARN page, `build/manip_scene.py`, 37 shots). It is a psychology piece, not a story, so I asked which style to use; the user chose this Historically style over the chalk style. People come from the approved kit through bull_samples: `manip` (dark robe, beard) and `over` (teal, hair up), plus `p1`–`p3` for passers-by. Sets: a dark hall with a chessboard floor, and a small room at night or by day. Devices: branching future paths out of the head, radar rings, a voice line that changes shape, thought clouds, red cuts from nobody, and a heart. Mistakes fixed: the talking mouths must be `small` / `mid` / `wide` (with "open" / "half" the shot rendered black); labels and thought clouds covered faces (labels now sit at y 1180, over the body; clouds sit high with the person framed lower); some heads were cut at the top; `cv2.ellipse(...) and None` fails because the call returns an array.

- 2026-12-02, Blender chess world (manipulator video): user asked for the SAME lighting as the sample videos with REAL light sources. Done as: visible hanging lamp (shade + glowing bulb + spot light under it, bulb/shade cast no shadow), candles with flames and point lights on the board corners, a glowing moon window behind with a strong blue area rim, deep blue world, thin fog, AgX Punchy. Film finish in build/blender_finish.py (bloom, dust, vignette, grain). Warm amber key vs blue rim, as in minos-scene.mp4.

- 2026-12-02, manipulator chess world: user dropped Blender ("let's not use Blender for this style") - everything in our own 2D engine, lit like the sample (real lamp, candles, moon window; warm key, blue rim, highlights). The manipulator appears as a GIANT from above, only his upper half, partly in shadow, standing BEHIND the chessboard (the board's far edge overlaps and cuts him), evil smile, holding the control bar with strings down to people standing as pieces. Poses are made first as separate cutout images (build/manip_poses.py -> output/poses, half-body versions where needed), then animated.

- 2026-12-02, manipulator video: "make that character like a teenager in the current time, not the old. This is not a history video ... his clothing, not the character style". Self-help/modern stories get TODAY's clothes on the same approved character: hoodie (hood collar, white drawstrings, front pocket, sleeves), trousers split into two legs, white sneakers, no beards. Code: build/modern_clothes.py (top="hoodie", pants=colour). Side view still falls back to the robe shape - fix before using profiles.

- 2026-12-03, manipulator video, user angry: "There are no scenes, there is no action ... you are not adding multiple scenes, a lot of scenes ... taking way too much time ... mediocre". The video sat in ONE hall with a red curtain for almost every shot. Rule: a modern/self-help video needs MANY real places from everyday life (school corridor, cafe, party, bedroom with phone glow, bus stop, classroom, kitchen...), a new picture and palette almost every shot, people talking and doing things (not standing posed), and every abstract line turned into a concrete scenario. When thought paths branch ("every possible version"), each branch ends in its own small scene picture. Speed: draw sets once and cache, render in 6 parallel parts, check only changed shots with `strip`, never redraw a big character every frame.

## 8. Scene-building method (added with the 15 s sample)

- Find the pauses in the narration first (ffmpeg silencedetect) and cut shots on them.
- One idea per shot, matched to the phrase being spoken.
- Cut the sample at a natural pause and fade out over 0.3 s.
- Before a full render, render a sheet of check frames (at least one per shot, two for shots with a change) and look at it.
- The Minotaur and anything the narrator only talks about (treasury, monster) is shown as sepia ink on parchment, never inside the hall.
- A running joke can reuse one ink drawing with a different pose or a closer camera.
- Check sheets: `python -u build/court_v2.py output stills [first_shot]` writes `output/full_sheetN.jpg`.
- One-word sentences ("Left. Right. Left.") get one hard cut each, same subject, different side of the set.
- Spoken lines: find each line's start and end from the pauses, and move the speaker's mouth only inside that window.
- Long renders: split the shot list into three parts and render them at the same time (`part` mode), then join; start-up is about 3 minutes per process.
- Subtitles for a spoken line with a pause in it are timed line by line, each line to its own stretch of voice.

- 2026-11-29: Tall sets drawn for real, captions, per-shot tall framing. Rendered `output/bull-reel-9x16.mp4` (79.9 s, checked with the render checker, sheet looked at). Athena remade in the same way as `athena_scene2.py`.

- 2026-11-29: User sent the reference channel's cover grids and asked for a 100-point study and Shorts covers for both videos in that look. Wrote `06-cover-study-100-points.md`, built `cover_v.py`, made `output/covers/cover-bull-9x16.jpg` and `cover-athena-9x16.jpg`. Still short of the references: painted texture and hatching, props with words, red arrows, three-quarter Zeus and Athena.

- 2026-11-30: User picked the 300 Spartans, asked for a funny script with real references, sent the voice (83.6 s, `build/voice_spartans/`) and four more reference shorts to study for humour. Wrote `07-humour-study-100-points.md` and the Humour rules above.
- 2026-11-30: Spartans sample frames made with `build/spartan_samples.py` (cast, the pass and the plain drawn tall, and the devices: chat screen, freeze with hand and ticket, level meter, hanging sign, shop card, label strip). Seven frames in `output/samples/spartans-*.jpg`, waiting for approval. Mistakes: the crown and helmet crash the three-quarter view (use front view for anyone with a head `extra`); set builders must run before the scene file switches to the tall screen size, so the sample file loads `bull_scene.py` in two halves; the first freeze was so dark the faces vanished; the ticket covered the main Spartan; the spy was placed off the edge.
- 2026-11-30: User approved the Spartans samples and asked for the full video with the T-shirt shot's background redone in style (now a souvenir stall in the pass). First full staging was all front-on and was stopped by the user mid-render. Fixed head pieces for every view, restaged all 32 shots with mixed views (`build/spartan_scene.py`), check sheets `output/spartans_vsheet0_*.jpg` sent for approval. Video not rendered yet.
- 2026-11-30: User asked for more camera-angle shots (from behind, tilted) and a 100-point study of the references' camera angles. Wrote `08-camera-angle-study-100-points.md`, added the Camera angles rules, added `tilted()` and the top-down pass `build_top()`, restaged again. Check sheets to be approved before rendering.
- 2026-11-30: User approved the camera-angle staging ("save this rule for every video and now start making it"). Rendered `output/spartans-reel-9x16.mp4` (83.4 s, 1080x1920, 28 MB) from `build/spartan_scene.py` in three parts, about 65 minutes; render checker clean, part sheets looked at. Not made yet: cover, captions, description.
- `build/spartan_scene.py` + `build/spartan_samples.py`: CURRENT model for a funny video with camera angles (devices, `tilted()`, `over_sh()`, `build_top()`, hats for every view).
- 2026-11-30: User watched the first Spartans render and rejected the chat screen, the dot armies and the jerky movement. Replaced the chat with three shots of the kings themselves, added `army()` with real soldiers, made all pose changes 10-step eased. Re-rendering (34 shots).
- 2026-11-30: Second Spartans render done: `output/spartans-reel-9x16.mp4` (83.6 s, 34 shots, 29 MB), about 2 hours because of the army shots (20+ characters each); render checker clean, the three part sheets looked at. Army shots are the slow ones: put them in separate parts or expect part 1 to finish last.

- 2026-11-30: Fox video rendered in three parts (about 100 minutes while another render was also running on the machine), checked every 30 minutes with the render checker, joined as `output/fox-reel-9x16.mp4` (91.9 s, 2756 frames, sound present). The file was 30.3 MB, over the 30 MB limit for sending to the user's phone: also make `-small.mp4` (crf 25) when a video is over 30 MB. Cover: `build/fox_cover.py` renders the art (`output/covers/_artv-fox-*.png`), then `cover_v.py output text fox`; the first three layouts put the fox at x 300 to 330 and the left edge cut him (keep cover figures inside x 450 to 1450 at vz .8). Output `output/covers/cover-fox-9x16.jpg`.

- 2026-12-01: User on the fox video (voice-typed: "when he saw the rabbit, evil and all that, show him. Actually, evil is smile and red is stone around him"). My reading: where the carrot sees the rabbit as the monster, the rabbit must look truly evil, with an evil SMILE (not an open roar) and a red tone all round him. Added rabbit `expr="wicked"` in `fox_kit.py` (red eyes, heavy brows, wide curled grin full of teeth, front and profile), stronger red glow, red shadow and an extra red light on shots 16 to 18; the roar stays only for the bite. Re-rendered those three shots (`part 16 19`) and spliced them in by frame number (565 to 717); first version kept as `output/fox-reel-9x16-v1.mp4`. Rule from this: a villain or monster is shown with an evil smile and its colour of light wrapped round it; a scream reads as fear, not evil. The cover still shows the roar.
- 2026-12-01: Added an original background track to the Spartans video: `output/spartans-reel-9x16-music.mp4` (music 20.6 dB under the voice by measurement; not heard). The version without music is still `output/spartans-reel-9x16.mp4`.

- 2026-12-01: User asked for background music that is copyright free for YouTube, "settled" in the background with the voice above it. I did not download a track: `build/fox_music.py` writes and synthesises an original one (plucked notes, warm chords, soft bass; playful in the meadow, low and dark for villain and monster, bright for the hero, warm for the lesson), so there is nothing to claim. Mix that measured right: music 18 dB under the voice while it speaks, about 13 dB under in the pauses (ffmpeg: music `volume=0.30`, `sidechaincompress=threshold=0.05:ratio=2` keyed by the voice, `amix normalize=0`). Mistakes: the first mix was 27 dB under (inaudible); `aformat` turned the mono voice to stereo 3 dB quieter (use `pan=stereo|c0=c0|c1=c0`); `alimiter` changes the level unless `level=0`. I cannot hear it: say so, and keep a copy without music (`output/fox-reel-9x16-nomusic.mp4`). Whether the user likes this kind of music is not known yet.

- 2026-12-01: User rejected the fox cover, angrily ("don't make the cover like this ... the title is way above ... it should be something with the lesson or the title of the video ... the main subject should be on the right side, and then the other subject in the back or bigger"). The rejected cover had the title THE RABBIT IS THE VILLAIN in a strip at the very top and the monster rabbit in the middle. Cover rules from this, for every cover: (1) the title is the video's own title or its lesson, never a shock line that gives the twist away; (2) the title strip sits low in the picture (strip centre about y 1590 of 1920), never at the very top, never across a face; (3) the main subject stands in front on the RIGHT, the second subject is behind it and BIGGER, cut by the frame; small third character at the left above the strip. New art `cov2` in `build/fox_cover.py` (variant e: cute rabbit front right, evil fox large behind, scared carrot at the left, dark wood); two titles made, `output/covers/cover-fox-9x16.jpg` (WHO'S THE VILLAIN?) and `cover-fox-9x16-lesson.jpg` (IT DEPENDS WHERE YOU STAND). Still weak: the scene's dark shadow colour puts a heavy purple shape on the white rabbit (per-actor `shade` is not supported by `cine()`).

- 2026-12-01: User on the new fox cover: "the title should not be like behind any cover ... behind any color. It should be just the text there." Cover rule (4), replacing the slanted pale strip of 2026-11-29: NO strip, band or colour behind the cover title. The title is heavy capitals with a thick dark outline and a hard offset shadow, straight on the picture, still low and slightly turned (`plain()` in `build/cover_v_text.py`). Whether the earlier bull and Athena covers should lose their strips too has not been asked.
- 2026-12-01: Spartans cover made after the user asked why there was none: `output/covers/cover-spartans-9x16.jpg` (Spartan front right, Xerxes bigger behind, plain title "300 MEN VS AN EMPIRE" low, no strip). Mistake on the way: the Spartan's spear tip landed on Xerxes's face; redone with arms folded. `cover_v.py` now takes `spartans`. Captions and description written in the same message.

- 2026-12-01: User chose the fox cover with the video's own title, WHO'S THE VILLAIN? (`output/covers/cover-fox-9x16.jpg`), over the lesson wording.
- 2026-12-01: User on the first Spartans cover: "the title should not be on the side, it should be more in the center and show the army ... people fighting ... the bigger Spartan, the main one". Cover rule (5): the title crosses the CENTRE of the picture (not the bottom, not the top), never over a face; the cover shows the story's crowd and action (the army, a fight), not only two characters; the main character is the biggest thing in the picture, at the bottom, cut by the frame. Redone as army rows on top, the clash in profile, title across the middle, the main Spartan huge below (`cover_v_spec.py` variants e / f, `cover_v_text.py`).

### The donkey in the pit (2026-12-01)
- User sent a 67.6 s narration (an old donkey in a pit, the farmer buries him, he shakes off each shovel of dirt and steps up; then the lesson) and asked for the FULL video straight away, after reading the rule book: "the dirt falling off the donkey and he is standing up ... the camera angle in a different way, the close-up shot of the character, the far shot of the character, everything we can see clearly". The sample-frame stop was skipped because the user asked for that; check sheets were still made and looked at before rendering.
- New: `build/donkey_kit.py` (the donkey, built like the fox kit: long ears with dark tips, mane, pale muzzle with nostrils, the dark stripe down the back and across the shoulders, hooves, a thin tail; old = grey muzzle, brow lines, bags under the eyes; expr `cry` adds tears). `build/donkey_scene.py` (40 shots; sets: farm, the pit cut open, inside the pit looking up, the rim looking down, sunrise). The farmer is the approved person with a straw hat in every view (`HATS`) and a shovel held in the fist through every pose (`draw_shovel`: the fist is redrawn over the handle in the colour the light gives the hand).
- Methods worth reusing: a pseudo-actor `who="fx"` draws anything in screen space with the right depth order (the earth filling the pit is drawn IN FRONT of the donkey, so whatever is below its top line is buried; stairs with labels); story-time functions (`Fill`, `Dk`, `shk`) keep the fill level, his height and the shakes the same in every shot that shows them; `flights()` throws a clump on one arc from the blade tip to his back; `dk_after()` keeps every lump on his back until he shakes, then throws them off with motion arcs.
- Mistakes found on the check sheets and fixed before rendering: the shovel's timing function was given story time twice (`shovel_side` must take story time); `persp` warps a body but not what `after` draws, so a held prop came off the hands (no `persp` on anyone holding a prop); clumps on the shoulders covered the scream (keep them outside the muzzle); stair labels at 60 px were unreadable.
- Delivered: `output/donkey-reel-9x16.mp4` (with original music from `build/donkey_music.py`, same mix as the fox video), `output/donkey-reel-9x16-nomusic.mp4`, cover `output/covers/cover-donkey-9x16.jpg` (`build/donkey_cover.py`; title SHAKE IT OFF. STEP UP. as plain text, donkey front right, farmer bigger behind).
- 2026-12-01: User sent the Operation Cowboy voice and asked for a shot-for-shot practice remake of the reference short. Started `build/cowboy_samples.py` (cast, horse, places). First samples are rough and were sent as asked: the character body is the Greek robe, so WWII soldiers look like they wear sleeveless dresses; side and back views show curly hair under every helmet; the bicorne reads as a beret; the rearing statue horse is a white blob off the frame. A modern story needs a new body (jacket with sleeves, belt, trousers, boots) before any frame is shown.

## Blender motion pipeline (test started 2026-12-01)
User, 2026-12-01: movement made by code "bends weirdly"; asked to test recorded motion instead.
- Never invent joint angles for body motion. Bodies move only with recorded motion: Mixamo-rig clips (three.js examples: Xbot, Soldier, Michelle) and CMU motion capture BVH files (github una-dinosauria/cmu-mocap, index in `cmu-mocap-index-text.txt`). Files live in `assets/mocap_test/`.
- Clips move onto our rig with `retarget()` in `build/blender/mocap_lib.py`: each bone copies the world rotation change from the clip's T-pose (CMU frame 1), bone lengths stay ours, hips path scaled to leg length. Check the facing with the left-to-right hip vector, not one hip.
- Fingers never come from clips; they use the approved hand-pose library (`HAND_POSES`: flat, relaxed, fist, grip, point) on its own NLA track.
- Upper-body gestures (nod) are separate actions with only spine, neck and head, laid over the walk on their own NLA track.
- Props (sword, helmet, eyes) are parented to bones. Call `view_layer.update()` before copying a new object's matrix_world, or it lands at the feet.
- Clothes are lofted shells skinned by height (`build/blender/marathon_costume.py`); hide body vertices under them with a Mask modifier so nothing pokes through.
- Blender 5.3 gotchas: world volume turned the whole render black (use a mist-pass haze in the compositor instead); compositor is `scene.compositing_node_group` with menu sockets (Glare 'Type' = 'Bloom'); bpy.ops importers need `temp_override` with a VIEW_3D area; toggling NLA track mute from a script can freeze evaluation, so rebuild the tracks instead.
- Test scene: `build/blender/marathon_test.blend`, scripts `marathon_*.py`, samples in `output/marathon_motion_test/`.
- Render gotchas found on the first full render (2026-12-01): (1) motion blur set to 'CENTER' smears the first frame of every shot with the last pose of the shot before; use `motion_blur_position = 'START'`. (2) A camera aimed with `to_track_quat().to_euler()` toward -Y sits at a 180-degree yaw and its keys flip between +180 and -180, so the frames between keys spin; run `Euler.make_compatible(previous)` on every camera rotation key, then scan for jumps before rendering.

### Hands on props and the motion checker (user, 2026-12-01: "the hands are not fully connected with the sword, the other hand is out of the line")
- A prop held in two hands: parent it to one hand bone, put an empty on the hilt for the other hand (`GripL`), and pin that hand with `pin_hand()` in `mocap_lib.py`. Recorded arms come from a person with other arm lengths, so a second hand never lands on the prop by itself.
- Do not use Blender's IK constraint on the imported Mixamo/glTF rigs: their bone tails are metres long and the solver chases the wrong point. `pin_hand()` is a two-bone solve written into the keys, starting each frame from the last solved frame (no flips).
- Blender 5 slots: giving an action to another object makes a new empty slot and keys go there. Always assign with `use_action()`.
- Never keyframe `hide_viewport` on a prop that something else follows: a hidden object stops updating and everything parented to it goes stale. Keyframe `hide_render` only.
- Changing an NLA strip's action range moves every later strip. Rebuild the timeline with `marathon_timeline.py` instead of editing a strip in place.
- Before every render, run `check_shot()` from `build/blender/motion_check.py` on every shot: hand-to-prop gap per frame, feet sliding or under the ground, knees bending backwards, any bone turning more than 35 degrees in one frame, camera spins. Then look at a `flipbook()` sheet (every 4th frame). Stills alone missed all of these.

## 9. Channel Shorts study (2026-12-03, live look at @HeyHistorically Shorts, "Deadliest War was in Paraguay")
- Shorts are drawn natively in 9:16: tall sets and low angles (hero on a hill of bodies with a flag over him, red sky). No wide frame cropped down.
- Real portrait painting shown first, then a cartoon of the same man in the same pose, the same red curtain and the same pillar. The swap from the real painting to the cartoon is the joke and the introduction.
- Captions: 1 to 3 words at a time, white heavy rounded capitals, thick black outline, soft drop shadow, centred about 70% down the frame.
- Game-style stat cards over the character ("STATUS: NAPOLEON LARPER", "+AURA", "+ARMY SIZE"): yellow-to-green gradient capitals with a black stroke, stacked and slightly tilted.
- Maps: grainy, halftone-textured land in beige, blue sea, the country of interest in red with a thick white outline and a yellow border, flags on poles stuck into countries, modern props on the map (a D20 die for a gamble).
- Fast pace: a new picture every 1 to 3 s; a wild hook in the first line ("Imagine going to war and six years later 70% of your population is...").
- (Added after studying 6 Shorts, full detail in `10-shorts-study.md`.) Shorts rules: narration about 195 words a minute; something new on screen every 1 to 2 s (pop-in items count, not only cuts); open on the most extreme result as the hook; give the whole Short one framing device (game rank HUD, quiz show, crime scene) when the topic allows; maps have faces and things move across them while the camera pans; captions 1 to 4 words, white heavy rounded capitals with a dark outline, about 70% down (35% when the lower half is busy), key numbers in red; flatter, brighter lighting than the long videos, with film lighting kept for dramatic beats.

- 2026-12-03 Pope corpse trial: full video built (35 shots, 84 s, voice 81.3 s, so the video is joined without -shortest and the end card plays after the voice). Expressions with +mods need the side-face wrapper. Cover: Stephen is cut by the left edge with his face half off - frame the big rear character with the face inside the frame next time.

### The rabbit didn't lose (tortoise and rabbit, 2026-12-04)
- Voice 92.4 s (`build/voice_turtle/`). User approved the cast sheet ("Yes, build it") and asked for the build straight away.
- New kit `build/race_kit.py`: rabbit on four legs (sit, run cycle, look back, lie asleep, front, back), tortoise (crawl cycle with sweat, front), crowd owl, squirrel, deer, horse, cheetah. Scene `build/turtle_scene.py` (39 shots, sets forest, finish, tree, dream of endless finish lines, city at dusk).
- Mistakes on the first check sheet: close shots framed on the lower padding showed only dirt (put the animal's feet near world y 950 and vfocus y = feet - 340/vz so the set shows behind and the feet stay above the caption); cv2.putText fails on float frames (draw text as a sprite with `word_spr` + `blit`); `tufts` with 900 strokes and 30 trees per set made one set take 12 minutes (keep a set under ~300 full-layer paints).

## Layered 3D of the 2D videos (Musashi, 2026-12-06)
- User rejected new toon-modelled 3D characters and sets ("like shit"); the 3D version must keep the 2D frames' exact art. User chose "layered 3D".
- Method (`video/musashi/build3d/`): `export_s1.py` draws each layer of a shot with the shot's own drawing code onto a transparent canvas with a 300 px margin (opaque sky edge-extended); `s1_scene.py` puts each layer on a card parallel to the start camera at its true depth (from the drawing's horizon: depth = camera height / ray drop at the line where the thing stands), the ground drawing projected onto a real floor, all materials emission + BLENDED (painter's order by origin distance = 2D layer order), Standard view, no dither. Camera frame 0 = the 2D frame exactly, then it moves. `post.py` adds the screen tags, build/grade.py and the captions through render.py's Renderer, and the narration.
- Tags and captions are screen overlays (post), never cards. Drawing swaps (blinks, new poses) are hide_render keys on twin cards.
- Grade only through render.py's Renderer: importing shots_school_a trims grade's table, so a hand-made grade call picks the wrong mood.

## Circle Toon 3D look (2026-12-06)
- The user rejected the layered 2.5D Musashi and pointed to Circle Toon History (Short jbZZgdrbH64 and the channel's top videos). 3D now follows that channel. Reference videos: `reference/circletoon/`.
- New team member: the Blender agent (`.claude/agents/historically-blender.md`). Its rules and mistakes list: `agents/blender/BLENDER.md`. Its research: `agents/blender/research/01-04`. Kit: `build/blender_ct/`.
- The world is realistic (PBR, real grass, sky, ray-traced light, depth of field). Only the ball head, face and round ball hands (no fingers) are toon. Bodies are one mesh skinned to the skeleton, never separate pieces per bone.
- Toon two-tone comes from `dot(normal, key)` with AgX-calibrated values (shade 0.2, white 1.0, gain 2.3). Use one sun lamp, sky strength 0.09, `sun_threshold` 0.
- Chibi scale: about 1.2 m tall; grass 0.05-0.14 m. Cameras: low (0.2-0.5 m), wide (18-24 mm), shallow focus.
- EEVEE only: this laptop has no Cycles GPU. Frames take about 20-35 s at 1080x1920.

## Musashi 3D fights: thunder, design, manga impact frames (2026-12-07)
Read this before touching any Musashi 3D fight shot. Scripts: `build/blender_ct/s_thunder.py` (Ichijoji thunder fight), `s_story.py` (Arima), `s_sixty.py` (60 duels), `fx_post.py` (2D treatment), `fx_manga.py` + `ct_idpass.py` (impact frames), `ct_pose.py` (`musashi_look`, `head_frame`, `fit_camera`). Reference notes: `build/blender_ct/ref/thunder_reference_notes.md`, `ref/manga_reference_notes.md`.

### Rules (each one is something the user asked for)
- **Process:** settle the whole story and every fight with 480p sample frames on this laptop FIRST. Only when the user says it is final, connect the Vagon PC and render there in best quality. Never push Vagon earlier.
- **Study the real reference before building an effect, then compare the result to it in words** (user: "extract the reference from the actual anime ... then compare"). Look twice: the first look at the thunder missed the flat layers.
- **Lightning (Thunder Breathing):** flat cel layers with hard edges: white-hot core, saturated lemon-yellow band, thin dark ink edge, then a yellow glow on the dark world, a 4-point star flare where he strikes, yellow-white crackle arcs, small bright sparks with streaks. The band's width swells and pinches. NEVER orange (orange reads as lava or fire). The glow must also be there in the view from above.
- **Seventh form from above:** many enemies (24+), a slash arc through every man, camera close. The path WANDERS: straight, a curve, doubling back, a zigzag. Not a straight line, not a neat circle.
- **Thunder chain order:** charge-up (the world tones down, the picture shakes, hero not glowing) -> first man cut -> (no freeze since 2026-12-08) a 0.35 s dash down the line with the camera running with him -> the second kill, opening mid-swing -> rise above for the seventh form -> close-up of him breathing hard, breath smoking from his mouth.
- **Before the fight:** show him hiding behind the great pine while the school arrives with torches, then the ring closing round him, from several camera angles (over his shoulder, close on his face, high over the ring, low from behind his back).
- **Musashi's design:** real strand hair (about a thousand strands) combed back into a tied ponytail that streams with his movement, loose strands by the face, a beard and moustache drawn flat on his face sheet (`tex/faces_mu.png`), a RED headband, dark worn kosode (palette `musashi_ronin`), two swords. No spikes, no plain hair cap, no white headband.
- **He must be seen SLASHING, not just running past** (user, 2026-12-07: "he is just running, not slashing them ... swing the sword wherever he goes"). Every kill shows a real two-handed swing pose with the blade through the man and the bright crescent of the blade's path (`zslash` in `s_thunder.py`, kinds diag / chop / horiz / rise; vary them). In the seventh form, afterimages of him mid-swing stand at the stops along the path. His face stays visible in the swing.
- **Musashi is slimmer than the other characters**: head and body about 12% narrower (`PZ.slim(rig, 0.88)` after `musashi_look`); enemies keep the normal build.
- **Musashi's sword is the real textured model** (user, 2026-12-07: "make him use the actual sword ... find a good textured model ... only the main character"). `PZ.katana` / `PZ.katana2` load Poly Haven "Antique Katana 01" (CC0, `build/blender_ct/models/antique_katana_01/`) for rigs named `mu*` and his afterimages `g*`: guard just outside the right fist, handle back through both fists, cutting edge turned into the swing. Enemies keep the simple tube swords. The steel is brightened (less mirror + a little self light) because dark metal goes black at night in EEVEE.
- **Dojo master fight = Sun Breathing (Hinokami Kagura) fire** (user, 2026-12-07: "when he is fighting the dojo masters he should be using sun breathing from that same anime ... extract the reference"). Reference notes: `build/blender_ct/ref/sun_breathing_reference_notes.md`. A flowing dance of round arcs, spins and flips; the fire is a wide ribbon along the blade's path in hard cel bands (white/pink core, yellow, orange, deep red rim, dark outline) with curling lobes on the trailing edge, streak ribbons, embers, black debris; fire lights the scene, the rest goes dark. Thunder stays for the Ichijoji field fight.
- **He enters the dojo by KICKING the door** (user, 2026-12-07): the impact shown on the door: cracks from the kick point, split planks, splinters, dust. With impact frames.
- **Manga look = impact frames.** Black ink and paper white, two screentones, clean contours, white cut wedge, solid black blood, sound-effect kana. Use it as a flash of a few frames on every cut AND on the charge-up. It is not a whole-scene style (the user found full manga frames "not that clear").
- **Keep this rule book current:** every new instruction and every mistake goes in here in the same turn (user, again, 2026-12-07: "write it in a way so you don't forget it").

- **Every strike has a result** (user, 2026-12-07, on the Sun fight sample: "he strikes on the enemy's head from vertically above and that does nothing... it should be doing something, or shown as the enemy blocked it with his sword, and there should be sparks"). A strike ends in a block with sparks, a wound, a stagger, a throw-back or the kill. Never a swing with no consequence.
- **The sword swings with the jump** (same message: "when he jumps, his sword does not move that way"). In leaps and flips the blade travels a real cut arc (wind-up, cut, follow-through) driven by arms and torso; never a body moving with a stiff sword.
- **Longer fights are exchanges, not one hit** (user, 2026-12-07: "if it is a bit longer fight, the enemy doesn't die in a single fight... first he attacks and the enemy blocks it, sparks and impact frames, the impact of both swords clashing, then he cuts the other guy's hand, then he cuts him more, or dodging, in slow mo"). Build the fight up: block with clash (sparks, impact frames, shockwave), dodge, wound (hand or arm), another wound, then the kill. Put slow motion (extra rendered in-betweens, about 0.5-1 s at 1/2-1/3 speed) on the key contacts, then snap back to speed. A one-blow fight is used only when the story says one blow.
- **Chained cuts flow, no reset between victims** (user, 2026-12-08, thunder sample: "when he attacks the first person and then goes to the second, the animation is way too slow... he should be already in the motion of cutting that guy... he's cut half and then swings the sword and then instantly moves forward"). In a multi-kill run, the cut on one man carries straight into the dash to the next; he arrives already mid-swing. No camera settling on the next man first, no stop-and-start.
- **Fix rounds are STILL FRAMES ONLY** (coordinator for the user, 2026-12-08): render only the frames a fix needs and deliver stills and frame sheets; never assemble an mp4 in a fix round. The full video is made once, at the end.
- **The blade path is one continuous line through a whole fight** (user, 2026-12-08: "if one cut moved the sword from lower-middle to up, the next must follow on from there ... when the sword is up, it must not magically point in another direction when he reaches the next person ... for every fight scene"). Plan every cut's start and end direction before posing; each cut starts where the last one ended, also across shot cuts and dashes; the swing crescent follows the same path. Write the plan down in the script (thunder: charge hand on hilt -> z1 rising draw low-left to high-right -> dash carries it overhead -> z3 chop high to low-forward -> afterimages rise / diagonal alternating -> last cut diagonal from high-right).
- **The first kill gets a slight slow motion** (same message): 6-8 extra rendered in-betweens through the middle of the swing at about 1/3 speed, the crescent and the cut halves slowed too, then snap back to speed.
- **Power-up = hair and clothes blown upward** (same message: "when he's charging up his hairs are flowing... some kind of air is coming from downside... messy flowing"). On any charge/breathing build-up, an updraft lifts the hair (loose strands, ponytail), headband tails and sleeves, messy and moving every frame.
- **Real sound effects, not synthesized** (same message: "the sound effect is way too basic... download real sound effects of swords and breaking"). Use real recorded SFX: sword swings, clashes, cuts, breaking wood. Fire breathing = fire whoosh/roar on fast swings; thunder = lightning crack mixed with a hawk/eagle screech (the anime/movie trick); water = water slash/splash. Sound comes after the frames are approved.
- **Sword path continues across cuts** (user, 2026-12-08: "if the previous shot went from lower to upper, the next should go from upper to some other direction, but start from where the last one ended... for every fight scene"). Each cut begins where the last ended, the blade never jumps sides between shots. The first kill of a chain gets a slight slow motion with extra mid-swing in-betweens.
- **Charge-up cracks the ground** (user, 2026-12-08: "the moment he starts charging up and in the middle of charging up, the ground creates a crater, a circle crater that digs the ground, with a shake"). A power-up breaks the ground under him: a round crater pushing down and out, radial cracks, lifted turf and rocks, dust, camera shake, growing through the charge.
- **Thunder kills are flash-step dashes, not running** (same message: "it shouldn't be him running to all of them, he is dashing from one character to another... so fast he kills the character and goes past him"). Each kill is an instant dash: he vanishes into a streak, cuts as he passes through, and lands past the victim. A little running is allowed between dashes, but the read is the dash.
- **Fix rounds = still frames only** (user, 2026-12-08, angry: "You don't have to give me the actual video every single time I tell you to change something... I only want the frames of you fixing it. We will generate the whole video after everything is done"). Show corrections as stills or small frame sheets of the changed moments. Never re-animate, assemble or send an mp4 for a fix; the full video is made once, at the end.
- **Every scene gets the current rules**: when the rules or the character design change, old scenes (Arima, sixty duels, anything built earlier) are brought up to date too: slim Musashi, hair that fits, weapons in fists, exchanges with impacts.
- The 240p / 20 fps animated samples were approved in principle ("this is awesome, I love it", 2026-12-07): pose-to-pose with eased in-betweens, impact frames, synthesized SFX.

### Mistakes made, and the rule that prevents each
| Mistake | Rule |
|---|---|
| A colour grade (`thunder_gold`) pushed the lightning to orange; it looked like lava | Lightning is white and yellow only; check the frame against the reference notes before sending |
| Emission strengths of 10-30 gave black rings round sparks (pixel-filter ringing) | Keep emission under about 6 and add glow in post; `filter_size` 0.9 |
| After fixing the rings the sparks were too small to see ("there are no sparks") | Sparks must be visible at 480p: check a crop before sending |
| The glow was computed after the frame was darkened, so the view from above had none | Add the bolt's glow before any darkening of the world |
| The slash grade desaturated the bolt with the background | The bolt is kept out of every world tone-down (`thunder_mask`) |
| The face stayed facing forward when the head bone turned (it was projected in object space) | The face uses Generated coordinates of the head mesh, so it rides the bone |
| Hair `flow` was given as a world direction and ended up pointing at the sky after the pose | Hair is built in the rest pose in his own frame; pick the direction it should have after the head pitches |
| A 3D beard shell read as a collar on the ball head | Facial hair is drawn flat on the face sheet |
| Hair as a few tubes, then spikes: rejected twice | Hair is strands (`hair_curves`), always |
| Close-up framed from a guessed head position: head cut, breath in the wrong place | Use `PZ.head_frame(rig)` for the real head centre, forward and radius |
| The hiding shot missed him and showed no trunk | Add the object the shot is about (the trunk) explicitly and frame from the character, then look at the frame |
| High ring shot cut figures at the frame edge | Use `PZ.fit_camera` on all the figures; no character cut by the frame |
| Manga pass guessed shapes from pixels: grass patches got outlines, figures became blobs | Shapes come from the ID pass (`--id`), never from colour guesses |
| `fx_masks` only holds two characters and was near empty in these shots | Do not rely on it for anything that needs all figures; use the ID pass |
| Edited the scene script while a render batch was running, so later frames used mixed code | Stop the batch before editing, or wait for it |
| Kill shots showed a running / follow-through pose with the blade behind him: no visible cut | Pose the instant the blade is through the man, with the swing crescent |
| First swing pose pitched the head forward: face hidden under the hair | In action poses keep the Head bone near upright so the face reads |
| The yellow band rendered khaki (AgX washes out bright yellow) | `thunder_color` in fx_post restores lemon yellow; check the raw pixel values, not only the look |
| Slimmed Musashi's head but the hair and headband stayed wide, like a helmet (user, 2026-12-07: "if you make the character slimmer, the hair should also be according to that ... you are not thinking") | Cause: hair radius was taken as head.dimensions x rig scale, 25% too big on scaled rigs. Now measured from the head's own points (`PZ.head_radius`). **When one part of a design changes, check every part attached to it (hair, band, beard, hat, weapon) in a front + side design render before any fight frame** |
| A stopped background batch kept rendering; a second render started beside it crashed and hung | After stopping a batch, list blender processes with ` -b ` and kill them before starting anything |
| fit_camera with wide side margins (0.22) on the narrow 9:16 frame pushed the camera far away: small figures, empty grass | Keep margins about 0.05-0.08 and add the head-ball points (`head_pts`) so heads are not cut |
| The sword floated beside his fist: "the sword is not connected with the arm, like he's not holding it" (user, 2026-12-07) | Cause: `slim` narrowed the meshes but not the skeleton, so the hand balls sat 5 cm off the hand bones where the sword is placed. `slim` now narrows the bones too. Two-handed swings use `PZ.katana2` (left hand brought onto the handle by `PZ.reach`), the sword has a guard and a handle long enough for both fists. **After any weapon pose, zoom in on the hands in the render and check the weapon passes through the fist** |
| Started 25-minute batches three times and had to kill them when the design changed | Render ONE design check frame, show it, then start the batch |
| Fire drawn as alpha cut-outs vanished in the ID pass; bright emission went white | Fire is real geometry, emission bands about 1.3 or less (core 2.6); saturation restored in post (fx_fire.py) |
| Camera fit on the whole effect pushed the camera through the dojo wall | Fit on the two fighters plus the blade end; camera under 2.35 m; the fire tail may leave the frame |
| Ring and sweep of fire seen edge-on as a thin line | Horizontal effects need the camera at 2 m or higher |
| Watchers at fixed wall spots were hidden or cut | Place watchers after the camera is set, only where whole in frame |
| White pool under the feet in the dojo walk | Specular off on fill lamps over a polished floor |
| Hero's face went black in the manga impact frame (seen through a hole / backlit) | Check the hero's face in the ink frame before sending |
| Door cracks did not read ("impact on the door and crack on the door", user 2026-12-07) | Cracks are real gaps with a light strip inside the board thickness, burning white against a dark door |
| Two kneeling foreground heads side by side merged or were cut in 9:16 | One near, one further back |
| Real sword lost against fire | White-hot blade with ink outline; fire starts 0.5 m out from the grip so the body is not buried |
| Upside-down flip shot unreadable (body foreshortened, heads stacked) | Flips are staged from the side with clear height between the two fighters |

### Animating the dojo stills (240p motion sample, 2026-12-07)
Scripts: `build/blender_ct/s_dojo_anim.py` (per-shot motion on top of `s_dojo.py`), `dojo_assemble.py` (post, trims, contact sheets, mp4), `dojo_sfx.py` (synth sound). Files: `output/new_parts/anim/dojo_kick_240p.mp4`, `sun_fight_240p.mp4`.
| Mistake | Rule |
|---|---|
| Assumed 240p frames were slow because of EEVEE features (22-37 s reported) | Measured: 240x426, 10 samples, volumetric samples 48, shadow rays 2, NO mask/ID passes = 4.5-8 s a frame (fire shots 7-13 s). Ray tracing, GI, overscan, compositor, hair each save under 1 s. The cost was the extra passes; find the fire by colour in post at this size |
| Output folder given as a relative `..\..` path: Blender wrote the frames to `C:\output\...` | `os.path.abspath` on every output path before it reaches `render.filepath` |
| Fight shots before the fire exists were black (the fire is the only light) | A low warm fill that fades as the fire grows (75 W was too dim, 420 W turned the hall flat orange: aim about 150-200 W), and check a PRE-fire frame, not only the hit |
| Changed the fill value and started the whole batch without a new check frame; one shot had to be stopped and redone | One check frame after EVERY lighting change, even a one-number change |
| Slow anticipation (8-12 frames of a figure hanging in the air) reads as floating | Wind-ups 4-6 frames at 20 fps; trim in the edit (`shot:first-last` in dojo_assemble) |
| Walk cycle: a hakama vertex of Musashi (`mu_hakama_top`) shoots up to the roof on some leg poses (a thin dark line for 1-2 frames, about 5 frames of 48) | NOT FIXED. Find the cause in ct_cloth (weights or pleat shape) before any final walk; test every key pose of a cycle with a tall-vertex check |
| "Body on the floor" made by laying the two cut halves down rigidly: reads as a lump behind the hero, shot nearly static | The body needs its own posed drawing and its own camera (body near the lens, hero beyond) |
| Turning Musashi's head far (turn_head 70 degrees) put hair over the face / a black smear | Keep his head turns small or rebuild the hair for the shot |
| Sword must stay in the fists while the arms move | Works: unparent the sword, drive it by the swing angle, then `PZ.reach` both hands onto it every frame; fire ribbon rebuilt each frame from the sampled blade path so its bright end is the blade |

### Sun fight fixes: every strike has a result (user, 2026-12-07)
User: "When he jumps, his sword does not move that way... when he strikes, it should be doing something, or ... the enemy blocked it with his sword, and there should be sparks." and "the enemy doesn't die in a single fight ... blocks it ... sparks and impact frames ... then he cuts the other guy's hand ... dodging ... in slow mo."
- Every strike ends in something seen: block (enemy sword up 2-3 frames before contact, hard stop, 2 impact frames, sparks, floor ring, shake, knees give, slide back, short blade lock), dodge, wound (blood, stagger, dropped guard), or kill. A cut that passes through air with no reaction is a mistake.
- A fight is an exchange, not one hit: block, counter and dodge, first wound (sword hand), second wound (down on one knee), then the kill.
- In a jump the sword travels its own arc: wound back at take-off, cut on the way down, follow-through after; the fire ribbon is rebuilt from the blade's sampled path each frame.
- Slow motion is a time-warp of the motion function (output frame -> motion time, 1/3 speed for about 3 motion frames around the contact), so every slow frame is a rendered in-between; fire, sparks and blood take their age from motion time and slow with it. Impact frames and shake are keyed to output frames.
- Mistakes: (1) Vulkan headless ran out of GPU memory on frame 3; use `--gpu-backend opengl`. (2) Brown beams across the frame were single garment vertices thrown metres away: wrong-limb weights from the transfer, plus Solidify "even thickness" at sharp folds, plus Bevel; clean the weights per garment, switch even thickness off, print any vertex more than 1.25 m from the hips before rendering. (3) An assumed FOV formula framed the hero out of shot: measure the lens scale with `world_to_camera_view`. (4) A parented sword pointed 87 degrees off the direction I assumed: measure a prop's axis from its mesh. (5) A block seen from the side with both blades in the view plane reads as one line: slant the blocking blade so the two cross in an X. (6) A camera behind the defender made the hero tiny and hid the contact behind a head. (7) The "pain" face reads as a smile at 240p: use shout, then scared. (8) A wide action in 9:16 needs a following camera fitted to the figures each frame, or the hero is cut by the edge at take-off and landing. (9) A patch script that aborts on a missing substring loses the edits before it: assert every count first, then write.

- Continuity across shots of one fight (2026-12-08): a shot rendered earlier must be re-staged when the shot before it changes the enemy's state. The kill was left as the old render, so the master stood up again with topknot and sword after kneeling wounded. Now `s_dojo.py` calls an optional `PRE_CUT` hook (set only by `s_dojo_anim.py`) that kneels him, removes the topknot, lays his sword on the boards and adds the wounds BEFORE the slice, so the cut halves and the body shot match. Before assembling, read the last frame of each shot against the first frame of the next: pose, props, wounds, hair.
- Dead holds are trimmed in the assembly (`shot:a-b`), not rendered away; a fast move that fills the frame in one step gets half-speed in-betweens in the time-warp.

- Sun fight cameras (2026-12-08): after a v1-camera restore (`liked_follow`, v1 position and lens, turning only), the USER preferred the v3 sun cameras (`auto_frame` following the new moves: wider lens and a slide along the hall). In the sun fight the v3 cameras stand; do not restore v1 there. The restore code is kept in `build/blender_ct/s_dojo_anim.bak_v7_liked.py`, and the sheets are in `output/new_parts/anim/sun_v4/stills`. Lesson: "restore the liked camera" (thunder) is not a general rule. Show the user both versions before replacing cameras that already follow new content.

- The sword path continues across cuts (user, 2026-12-08): each shot starts with the blade where the last shot ended, same position and direction of travel, then moves on; the blade never jumps to another side between shots. Mistake: each shot was animated from its own still, so the blade jumped at every cut (up at the end of the dance, out to the left at the start of the ring, and so on). Method in `s_dojo_anim.py`: the blade is measured against his own torso (shoulder line and spine, `torso()` / `carry_save()` with `--carry`, stored in `dojo_carry.json`) at the end/start of a shot, and the neighbouring shot blends its sword to that over 4-6 frames (`carry_blend`). Check with a sheet of last frame | first frame per cut with the blade arrow drawn (`<shot>_blade.json`). Fix rounds deliver still frames only, no mp4.

- The rule is about MOTION, not only position (user, 2026-12-08: "if the previous went lower to upper, the next goes upper to some other direction, starting from where the last one ended"). Mistake: my first fix matched the blade's position at each cut but let it come to rest before the cut and start from rest after it. Method now: a "bridge" per cut in `s_dojo_anim.py` (`BR`, `bridge_out`, `bridge_in`): one short arc of the blade, given against his torso at -4, 0 and +4 frames around the cut; the outgoing shot rides it up to its last frame and the incoming shot rides on from its first, so the blade is in the same place and travelling the same way on both sides. Every shot places the sword each frame (no sword left parented to a hand pose), the faceoff ends with the sword rising into frame, and the check sheet draws the blade and an arrow for the tip's travel on both frames of each cut. After adding a blade path, re-read the camera fit: the tip must stay inside the frame (lens range widened for the flip).

### Change log
- 2026-12-07: thunder lightning rebuilt twice from the anime reference; Musashi redesigned (strand ponytail, beard, red headband, dark clothes); seventh form given 24 enemies, slash arcs and a wandering path; new shots `hide`, `hideface`, `surround`, `surround_low`, `breath`; charge-up shake; manga impact frames (`fx_manga.py`, `ct_idpass.py`).

## Per-angle drawing and 3D bodies (army video, 2026-12-07)

### Rules (each one is something the user asked for)
- Redraw every character for every camera ("the character looks shit... like a cutout photo"). Each shot is its own drawing built for its camera: low, high three-quarter, profile, back, over-the-shoulder. Never tilt, keystone or warp one drawing. Method: agents/artist/kit/angles.py (a small 3D scene per shot), with hand-painted bodies where the rig can't do it (rearing horse, lying body).
- Bodies must look 3D ("the character is not looking 3D"):
  - separate round shoulder masses, with the near arm overlapping the chest;
  - chest and belly planes, narrower at the waist;
  - straps, belts, armour bands and folds that wrap round the form;
  - gradient, core shadow, cool bounce, warm rim, and cast shadows from arms and hats.
  - Helper: video/army/work/samples5.py `vol()`, reused in build/army_kit_a.py `body()` and army_kit_b.py `VFigure`.
- Quality bar: the army shot 8 angle test (work/angles/shot_8.png), "awesome, I love it": waist-up, three-quarter turn, one hand raised gripping the weapon, brim over the eyes, filled frame.
- Every shot gets a cinematic camera with a reason. The composition is dynamic: diagonals, near shapes big at the lens, depth, debris or snow flying on action beats.
- Never shoot a body from straight above. Use a high three-quarter instead.
- Close and medium shots have detailed eyes: a coloured iris with a darker ring, pupil, highlight and a lid line that shows the mood (Simo's are blue).
- Find similar reference frames for each shot BEFORE drawing, and show the reference beside the new frame.
- A rejected shot gets a NEW idea, not the same composition tweaked ("still the same as the first one").
- The user sees a still of every shot before anything is animated.

### Mistakes made, and the rule that prevents each
| Mistake | Rule |
|---|---|
| One flat rig tilted or keystoned for low and high cameras looked like a paper cutout | Redraw per camera with angles.py; no persp() or pitch hacks |
| A cold night fill turned the white faces lavender or purple | Faces and hands stay cream with a warm grey-tan shadow; coloured light touches clothes and set only |
| Ball hands were drawn as big as heads and read as extra heads | Hand at 0.35-0.45 of head width (up to ~0.6 at the lens), attached to the wrist and cuff |
| The picture was too dark at night | A bright flare or fire wash; mid tones like the reference, never crushed |
| A "chest-up" redo became a barrel torso, which was worse than before | Volume body build; never one rounded sack or pear |
| A straight top-down prone Simo read as a standing puppet or robot over empty snow | High three-quarter, close, body sunk in snow with a shadow, a real rifle |
| Back and lost-profile heads read as black half-discs, like burnt blank faces | Small hair cap or nape only, ear and face edge visible; hero beats turned toward camera |
| Hair drawn from the temples to the nape under a hat | `hair=None` under hats; a short nape band only |
| White on white (snow camo on snow) had no contrast | Blue-grey shading on the camo, dark treeline or rifle wood behind the figure |
| The kit grade and then grade.py graded twice, crushing the blacks | Grade once, in build/grade.py |
| A redo repeated the same idea | Every redo gets a new idea, after checking a new reference |
| Weak frames were sent to the user | The lead checks every sheet first; weak ones go back before the user sees them |
- 2026-12-07, later (user): "Even next to the references it is nothing like that... no depth, no aura, no smoothness, no lighting" (shots 8, 10, 18, 20), and "drawings designed for that individual scene, not a generic character used forcefully in those scenes" (13).
  - Rule: each scene's character is drawn for that moment (pose, acting, costume, light), never the kit figure dropped in.
  - Rule: match Historically's depth and light by measurement: depth planes with blur and haze, bloom and glow, soft gradient shading, rim and back light, line weight by depth. See agents/artist/research/historically_depth_light_study.md and kit/depthlight.py.
  - Rule: prove the look on 1-2 shots side by side with the references before rolling it out.
- 2026-12-07, first full cut of the army video (user, furious): "so fucked up... I got disgusted... only the king one (13) and number four (18) were good, all the others are mid, it does not even look like the Historically style." Lead's diagnosis, comparing frames side by side with shot 18 and the references:
  - Big flat single-colour areas: green or brown body blobs and coats with no folds, trims, texture or layered shading.
  - Figures built from simple geometry, with no costume detail.
  - Backgrounds empty or flat: plain walls, bare snow, a dark void.
  - Crowds are tiny repeated sprites.
  - Weak rim and glow on most figures.
  - Rule: every shot must reach the lookdev shot 13 and 18 level before it is rendered. Each shot is placed at full size beside shot 18 and a matching reference, and the lead approves it. The rollout artists' self-checks were not enough.

### Animating the thunder stills (2026-12-07)
- The render cost is character geometry and extra passes, not picture size or samples: find the cost by hiding things; time the second render after any settings change (the first recompiles shaders).
- Two-handed swings turn spine and both arms as one rigid piece so the sword stays in the fists.
- A shot whose camera sits where the hero starts must begin with him already mid-dash.
- Blood objects need a name per cut, or a second cut replaces the first cut's blood.
- Two chats were given the same job and one overwrote the other's script: before writing a kit file, check it does not exist and nothing is rendering to the same folder.

### Thunder chain v2: fluid kills and the updraft (2026-12-08)
`s_thunder_anim.py` v2 (v1 kept as `s_thunder_anim_v1.py`, video `thunder_240p_v1.mp4`). Chain timing: z1 15 f, z2 7 f, z3 13 f, z4 40 f.
| Mistake (user, 2026-12-08: "way too slow ... camera moves to him and then he cuts him") | Rule |
|---|---|
| z1 opened on 5 frames of the man standing alone before Musashi arrived; z3 opened on 6 frames of him standing in the wind-up | A kill shot OPENS with him arriving and the blade already half way through the cut (wind-up factor 0.5-0.8 on frame 0) |
| 12 settle frames after the first cut, 22-frame freeze on the second man, 18 frames of the second man falling | After the follow-through (3 frames) he tips forward and goes: the last 4-6 frames of a kill are the start of the next dash (lean, feet off the ground, smear bolt behind him, camera turning to follow). Cut while he moves |
| The "freeze looking down the line" became a hold where the camera waited for him | The between-men shot is a 0.3-0.4 s dash with the camera running with him, ending as the next swing starts |
| A rigid lean of 30-36 degrees about the feet on top of the lunge pose made him look like he fell on his face | Launch lean 5-17 degrees, lifted 5 cm, the pose stays the follow-through |
| A camera dolly of 2.2 m in 6 frames along the dash put the bolt band across the lens as a huge flat yellow shape | Track at about 0.4 of his speed plus a pan toward him; keep bands 2 m+ from the lens |
| Updraft hair first draft: each strand aimed at a random point of a wide cone with a big wave = a brown bird's nest above his head | Strands turn about their own root toward the sky (lift share 0.68), small cone (0.2) and wave (0.3) that change every frame: a messy flame, not a ball |
| Displace modifiers after the Armature (for the sleeve / hem lift) threw hem vertices 3-30 m away on some frames: a brown wall across the lens, a pale stick out of his back | Move the garment's REST mesh per frame instead (before the Armature), switch off Bevel and even-thickness Solidify on cloth that moves, and run `--bbox` (prints any piece of him more than 1.6 m from his origin) on every frame before assembling |
| The whip-pan smear at 28 px smeared him away on the dash frames | Smear at most about 9 px at 240 wide, protected over him |
- Slow motion only on the first and last contact: 3-4 rendered in-betweens (z1 frames 1-3, z4 frames 20-23), never repeated frames.
- One impact frame for a middle kill, two for the first and last.
- SFX are cued per frame in plan.json (`sfx`), so a re-timed shot carries its sounds with it.
- The updraft (`Updraft` + `Rise` in s_thunder_anim.py) works on ct_pose's output without editing it: hair_curves positions per frame (numpy, Rodrigues), tail core and headband tails turned about their roots, sleeves and hakama hem by two Displace modifiers (world Z + world RGB noise) after the Armature, dust/grass/sparks rising round him.

### Thunder chain v3 and the pre-fight stills (2026-12-08, fix round = stills only)
| Mistake | Rule |
|---|---|
| Changing the z1 cut to a RISE moved him to the far side of the first man; the camera stayed where it was and the man's back hid him through the whole slow-motion | When a cut's kind or side changes, re-aim the camera to the side he stands on (z1 view now `d*0.8 - side*0.9`) and look at frame 0 and the hit before rendering the rest |
| Big windups threw kosode / sleeve / hakama vertices 1.6-5.5 m (the `--bbox` FAR lines in z1 and z4; a brown wedge behind his head in z1 f9) | Bevel off and even-thickness Solidify off on HIS cloth in every fight shot, not only in the updraft shots; read the FAR lines after every render |
| p_hide: a 45 W blue "moonlight" fill to read the face washed his clothes grey and the headband salmon | Face light in a night shot is a small warm source with a story reason (the torches coming), 8-10 W, never a big cold fill from the camera |
| The pre-fight "night" shots rendered as a bright blue dusk with bright green grass: torches did not carry | Night before dawn: world background x0.28 and moon x0.45 on top of the moon preset, so the torches are the brightest thing in the frame; the calm post does not darken a render, so check the raw still |
| p_arrive: the whole school fitted across a 9:16 frame from far = 25 small men and half the frame empty grass | Crowds in vertical frames march in a narrow deep column (2-6 wide); fit the camera on the leader and the front row with a wide lens, the rows behind stack up the frame |
| p_step / p_ring seen from high above: tops of ball heads, he a dot in the middle | Over-shoulder from a little above head height (view up 0.2-0.45), never a near top-down for a character beat |
| p_step / p_ring v3: the pine's low branches sat right at the lens as a huge black blob; a ring of 20 fitted round him from a lowered camera left him tiny | Clear the lens (`clear_lens`: rays through a frame grid, hide trees closer than 3.5 m and men standing between lens and him); fit the camera on HIM first, then place the crowd only where a whole man fits in the frame (`fits`), so the far side of the ring stands up behind him |
| Rig forward taken as `world_dir(rig, (0,1,0))` put the "three-quarter front" camera behind him | Take his facing from the direction he was turned to (`PZ.face` target), not from the rig axis |
| Crater inputs set as `modifier[identifier] = v` on a Geometry Nodes modifier: TypeError in Blender 5.3 (id properties not supported) | Drive per-frame GN values with Value nodes inside the group (`node.outputs[0].default_value`), then `obj.update_tag()` |
| The streak frame stretched the whole rig object 3x along the dash: the hakama vertices went 18-87 m out (a beige wall over the frame) | Never scale the rig object non-uniformly; for a streak hide the body (bolt + dust + 2D smear only) or keep him whole and moving |
| The shock ring meant for f34-35 showed as a white ring from f0: `cull()` runs late frames before rendering and left it visible | Every effect that appears only on late frames is set (hidden) on EVERY frame in `state()`, never only switched on |
| Charge camera raised to 30 degrees showed only the crown of his bowed head (and a 15 degree test the same) | A bowed head hides the face from any raised camera: lift the head (Head aim (0,-0.15,1)) before raising the camera |
| p_ring foreground men: no candidate fitted with a big Musashi | A man's shoulders (~1 m) fit side to side in 9:16 only at ~2.5 m+ from a 20 mm lens; pull the camera back to ~4 m and place foreground men by screen position, printing every candidate |
| Charge v5-v9: each pass moved the camera (raised, near top-down, then a tight 50 mm) to show the crater, and the hero got lost; the user called the angle "extremely worst" | Never move the camera to show an effect if the hero gets lost. Keep the approved cinematic angle (charge: the round-4 low camera looking up, head and hair against the sky) and frame the effect around him; compare old and new frames side by side before reporting |
| The crater was a dug bowl with grey chalky earth and dirt erupting; then even a 5 cm dent read as "slowly going inside a puddle" | NO ground dent, hole, rim or bowl for a power-up: the ground stays flat and normal for the whole charge |
| Ground cracks shown all through the charge | Cracks ONLY on the dash: on the launch frames and the first dash frame the flat ground cracks (radial cracks + a broken ring, short yellow glow, a puff of dust, the grass blown flat); nothing sinks |
| v3/v4 content changes also moved the cameras (z1 from behind and above, the follow cameras, the charge cameras) and the user found most angles worse than the v2 sample they loved | When changing CONTENT, keep the cameras the user liked: restore their position, angle and lens and change only what was asked; prove it with a sheet of the liked version over the new frames at matching moments |
| The hair rim and back lights showed as a bright soft patch in the haze behind his head | Check any added light against the liked version; lights inside the haze/volume read as a glowing shape: keep them off unless asked |
| Since v4 the crater's Geometry Nodes cut (Delete Geometry, FACE domain, on the whole terrain geometry) removed EVERY grass instance (probe: 52241 -> 0): z1-z4 lost their grass | Separate Components first: Delete faces on the mesh, delete/rotate on the instances, then Join; give Rotate Instances a pivot (its own position). Count `depsgraph.object_instances` before and after any modifier added to a scattered surface |
| A content change (the round-3 swing fix) moved Musashi to the far side of the first man, so the v2 camera then saw him hidden behind the man | When content moves the hero, mirror the liked camera so it keeps the same relation to him (same side of the action, same height and lens), and check it against the liked frames |
| Launch cracks with the grass deleted and a smooth flat plate under him read as "the ground goes weird" | Cracks never remove the ground: keep the terrain, its texture and its grass; lay the grass flat outward a little, put the glowing cracks on the real ground height (ray cast with the grass modifier off), wide enough to show between the blades |
| The launch tip in `state()` was applied on top of the previous frame's matrix; `cull()` calls `state()` on many frames, so the tilt piled up (the approved round-4 lean was this accident) and f35 turned away at the frame edge | Any matrix change applied on top of `matrix_world` in a per-frame state must be undone at the start of the next call (store and restore); wanted poses (the lean) go in on purpose with a parameter |
| Strong yellow emission (3+) turned cream-white under AgX, and the compositor sharpen plus dispersion ringed it in dark blue: the cracks read as chalk | Glowing lines: saturated colour (1.0, 0.55, 0.06), strength under 2, sharpen 0 for the shot; the 2D pass adds the glow |

### Impact frame styles (user, 2026-12-08: "more impact frames, in different styles: when the character is landing a strike, or when he is powering up")
Script: `build/blender_ct/fx_impact.py --style <name>` (one frame) and `fx_impact_moments.py` (every moment of every fight, the sheets in `output/new_parts/impact/`). Inputs: the frame, its ID pass (`ct_idpass.write`) and an owner pass (`ct_idpass.write_who`: Musashi white, every other character its own code, so the VICTIM is told apart from the crowd) or the still's `_mask_mu` / `_mask_ar`. Animated shots: `s_thunder_anim.py --who`, `s_dojo_anim.py --who`, `s_sixty2.py --id --who` render the passes for the chosen frames only, into `impact/src`.

| Style | Looks like | Use it for |
|---|---|---|
| `manga` | B/W halftone page, ink contours, katakana SFX (fx_manga.py) | any clash or blow; the one style that carries SFX text |
| `invert` | negative two-tone: hero + victim black with white inner lines and flash-lit rims, crowd as line drawing, white (or `--field red`) ground, black focus lines and jagged cracks from the hit | blocks, clashes, kicks, the moment of contact |
| `red_black` | blood-red field, black hero and victim, crowd dark red, white slash crescents, black blood thrown across the cut | kills and cuts only |
| `color_burst` | full colour pushed hot, posterized cel steps, gradient map, radial burst lines, white flash core | big blows, launches; `--element` thunder / sun / water |
| `sumi_ink` | rice paper, ink brush stroke along the cut (an enso for a power-up), hero solid ink with white face and red-ink headband, red-ink blood, small red seal (`--seal 斬`) | finishing blows, samurai moments; one per fight |
| `speedline_zoom` | Musashi sharp on a zoom-blur tunnel of speed lines, RGB split on his edges, the victim half sharp | dashes, throws, power-ups (`--power`), charges |

Rules:
- 1-3 impact frames per key moment, flashed for 1-3 frames each; never the same style twice in a row inside one fight (last style of a moment != first of the next).
- Every impact frame shows the contact point (`--hit`) with a hard white flash with an ink outline, and Musashi readable (silhouette or face). The flash never covers his face or body (`keep_hero`), only the blade.
- Hero and victim own the black; the crowd is drawn quieter (line drawing, dark red, light grey). A frame where everyone is black is mush.
- Power-ups: centre the effect on him (`--power`), flash at the hand on the hilt; no slash line.
- SFX text only in `manga`; `sumi_ink` may carry a seal character. No grain in any style.
- Check every sheet: each impact frame must read in under half a second. Weak frames found so far: tiny hero in a wide shot (z2 dash), top-down crowds (z4): use colour styles there, not silhouette styles.

| Mistake | Rule |
|---|---|
| The sixty-duel ID passes were empty (rig names `mu3_` / `o3_` not known to ct_idpass), so silhouette styles came out blank | `ct_idpass.CHAR` now knows `mu\d*` and `o\d+`; open the `_id.png` before building on it |
| A grown/soft `_mask_mu` made the hero mask cover half the frame (sumi ink blob) | Hero mask = mask AND figure pixels of the ID pass |
| Overlapping figures are one connected blob: the whole crowd became the "victim" and went black | Victim comes from `_mask_ar` or the coded owner pass, never from connected components alone |
| The toon shade of a backlit head was taken for face features (black face) | Features = thin dark marks only (black-hat filter) |
| The flash star hid Musashi's face | Flash first, then put Musashi back outside a small radius round the hit |

## Ganryujima island stills (Kojiro duel, 2026-12-07/08)
Script: `build/blender_ct/s_island.py` (`--shot walkout|island|kojiro|boat|scabbard|charge|clash|strike|over`), post `build/blender_ct/fx_island.py`, helper `output/new_parts/island/run.sh <shot>` (lock, render, ID pass, post). Files in `output/new_parts/island/`.
| Mistake | Rule |
|---|---|
| Whole frame washed grey: sunset sky photo at strength 1.4 through AgX | Sky strength about 0.5-0.6 (sky x 0.4), sun lamp x 1.25; judge on a check frame |
| The sea was missing in front of the beach (brown ground): the Ocean modifier mesh spans -25..225 from its origin, not centred | Recentre the ocean from its evaluated bounding box onto the spot the camera looks at |
| Photo sand texture read as mossy rock; wide foam strips read as white planks | Procedural warm sand; ONE narrow foam band at the waterline |
| 400-900 W fill lamps near the figures bleached red and brown cloth to salmon pink | Fill lamps 110-320 W; check cloth colour against the palette on the check frame |
| Mirror steel blades vanished against the sky; the oar seen edge-on was a thin stick | Blades get an emissive bright steel with ink outline; the oar-sword gets a thick cross-section |
| Sun in frame behind the hero plus compositor bloom plus post glow swallowed his legs and the weapon | With the sun in frame: bloom 0.07 or less, post sun glow 0.4-0.5, and look at the hero's silhouette before sending |
| The sunset sky photo's sun is only 2 degrees up, so "sun directly behind the airborne hero" lands behind his knees; swapping to another sky photo (8.5 degrees) washed the frame pink | Pick the sky photo for the sun height the shot needs BEFORE building the shot; never swap the sky late without a new check frame |
| fit_camera fed water points and a long sword tip pushed the camera far and high | Fit on figures and weapon ends only; effects may leave the frame |
| Two full fighters side by side do not fit the 9:16 frame | Stack them in depth (over the shoulder) or in height (one in the air) |
| Dodge shot from top-down showed only the attacker's hair; hair `flow` blown backwards exploded when seen from behind | Dodge is staged over the attacker's shoulder with the dodger's face to the lens; attacker's hair hangs |
| A SIMPLE_DEFORM bend on a small cut-headband piece stretched it into a red line across the whole frame (modifier works about the object origin) | Small flying pieces are built bent (two short tubes), no deform modifiers |
| Body-field shot from behind: the hair curtain hid the hero and the nearest body's feet filled the lens | Walk-away shots from three-quarter front, bodies placed from the camera (`cam_pt`) behind him |
| Sunset sky photos gave a grey-violet overcast and a sun fixed at 2 degrees ("dull next to the dojo and thunder frames") | The island uses a DRAWN sunrise sky in `s_island.light()`: gold horizon towards the sun, teal, blue overhead, thin lit clouds, a sun disc at any height (`vis_el`, `disc`). Sun-behind-the-hero shots compute `vis_el` from the camera to his head |
| Sun "behind the hero's head" with a 20 mm lens needs a 40 degree sun | Use a long lens (70 mm) from 12-15 m, low: the sun stays low and the disc is huge behind him |
| First drawn sky was beige and the disc bloomed over the hero; sea glitter got ink outlines | World strength about 0.55, disc emission about 9, bloom 0.03-0.07, sun lamp specular 0.12 |
| Ocean waves raised to +-0.7 m put a low camera inside a wave (frame of smeared water) | Wave height stays about +-0.5 m; short wind (4) plus two ripple bumps in the sea normal make it read as waves; cameras over water at least 0.9 m up |
| The Ocean modifier's evaluated mesh uses `viewport_resolution`, not `resolution` | Set both the same before measuring the sea |
| Offshore foam strips came back as white planks in the water (second time) | Only the shoreline band; offshore foam comes from the Ocean foam attribute |
| Back view from the wrong shoulder hid the sword behind his body; a dropped sword on the ground lined up with his fist and read as a second blade | Camera behind the weapon-side shoulder; skip loose props that project near the hero's hands |
| Fit points on a long prop (the sculling oar's far end) pushed the camera back until the figures were tiny | Fit on figures and boat ends; long props may leave the frame |
| Edited the scene script while a batch was running (again) | Write the change as a patch file, apply it only when the batch log shows the last frame written |

## Arima opening remake (Hirafuku village stills, 2026-12-08)

Script `build/blender_ct/s_arima2.py` (village from `s_village.py --textured`, helpers copied from `s_island.py`),
frames in `output/new_parts/arima2/`. `probe.sh <shot>` = fast flat-ground staging render (8 samples, no village, no
passes); `run.sh <shot>` = full render through the lock plus `fx_island.py`.

### Rules
- Every weapon runs through its fist: both fists are put on the weapon by two-bone IK (`hold()`), and the log prints
  `REACH ... miss N cm (target X m from the shoulder, arm Y m)` for each hand. A miss over 2 cm is fixed before rendering.
- Stage by the arm, not by the weapon: the boy's arm is 0.39 m, Arima's 0.60 m. Choose the fist points first (in
  front of the chest, at shoulder height or lower) and solve the blade angle and the body position from them.
- Every shot prints `FACE <rig> ... to-lens angle`; the hero's face must be under about 60 degrees, the enemy's under
  about 75 unless the shot is about his back.
- Probe the staging of every shot on flat ground first (seconds); only then render the village.

### Mistakes made, and the rule that prevents each
| Mistake | Rule |
|---|---|
| Arima's fists missed the hilt by 25-35 cm: the hilt was 0.84 m from his shoulder, his arm is 0.60 m | Solve the blade from the shoulder height and put the fists' midpoint in front of the chest; check the printed reach |
| In the block the katana carried on past the contact point and ran through the boy's head | Contact point near the blade tip (0.98 of 1.12 m) and the stick held upright; the blade ends at the stick |
| The spark burst at the contact point hid the boy's face (the face was fine, only covered) | Bias sparks and splinters away from the face; debug with a camera on the face (`--facecam`) before moving bodies |
| Arima's near sleeve covered his face in the block and the standoff | Open the big man 35-50 degrees to the lens; his near arm goes down to the scabbard, never across his chest |
| Camera on the ditch bridge at y -3.3; crowd villagers spawned inside houses | The fight spot is the road at y 4.6; crowd spots go through a footprint check (`free()`) and are skipped if blocked |
| Dust puffs read as white pebbles | Dust is a BLENDED alpha material (about 0.32) plus a few dark clods |
| Arima's good clothes read brown next to the farmers | A distinct colour: crimson crepe satin kosode #7E1530, dark hakama, gold obi |
| Throw at 150 degrees of tumble was unreadable | The thrown man flat in the air, face up, sword flying from his hand, water arc under him |
| Low "hook" camera placed by hand next to the dead man's head cut his head and hands | Every camera goes through the fit (`fit_roll`) on all bone points, heads and weapon ends; no hand-placed cameras |
| The dropped katana lying across the frame was cut at the edge | Loose props lie pointing away from the lens and are included in the fit |
| Signing shot from behind the boy: his face turned 163 degrees away; turning the head 70 degrees flipped it the wrong way | The boy stands side-on to the board, half to the lens, and writes with the hand nearest the board; no big head turns |
| The board's writing is 1.6 m up in the village: the boy's brush could not reach | Step the boy in until the brush point is within arm reach; the brush is drawn from the fist to the nib so it always connects |
| A villager's "lean" pose carried a long pole that crossed the whole signing frame | Check crowd poses for props in tight shots; use "recoil", "point", "fold", "stand" there |
| The flying hat landed in front of the lens as a big black disc | Loose flying props go beyond the action, never between it and the lens |
| A stale `_id.png` from a full render made blue streaks in a quick re-render | Delete the old `_id.png` and `_fx.json` before any `--quick` run |
| (2026-12-08 fix round) The "black well hole" at the bottom of the last scene was Arima's knocked-off jingasa: a black lacquer cone with a gold dot, seen from above, reads as a hole in the road | No loose black hats in high shots; any dark disc prop must be checked from the shot camera, or left out |
| The blood pool under the dead man vanished in the village: the road there is 2 cm above z 0, the pool was buried | Pools (and anything flat) are dropped onto the real ground by a downward ray through people and props (`pool()` prints `POOL ... on road z`) |
| A tan pole crossed the hero in the body shots: the dead man's own scabbard and wakizashi sticking out of his hip when he lies down (and in the throw) | Lying and thrown men lose their scabbards (`hide_named("ar_saya", "ar_wtsuka", "ar_tsuka", "ar_tsuba")`); bounding-box corner tests miss long thin props, so ask "what is at this pixel" with a ray from the lens (`--whois x,y`) |
| Last scene: the boy small and level with the body (the fit had to hold a 1.5 m body lying ACROSS the view) | Lay the body ALONG the view, head towards us, the boy beside the head and nearer the lens; crowd placed beyond the body by its distance from the lens, never between |
| Grab: the fist stopped 4.7 cm short of the collar (target 0.43 m, arm 0.39 m) | Step the grabber in until the IK miss is under 1 cm (loop), then add bunched cloth folds from the fist into the lapel and lean the victim off balance |
| Loose face strands hung across the boy's face in close / throw / finish | `tidy_face(rig, 0.5)` shortens the 70 face strands towards their roots for every boy shot; head bone counter-pitched when the spine bends forward |
| Water trail over the boy's face in the finish | The trail starts at waist height (`came = f*0.9 + Z*0.25`), camera high and to the side: the ribbon projects under the face |
| Crimson crepe satin threw a glossy pink sheen: Arima's folded arms read as one blob | `matte("ar_")`: sheen 0.08, coat 0, specular 0.12, roughness at least 0.72 on his clothes |
| Two-figure medium shots had a strip of empty road under the feet (the fit centres the group) | `tighten(pts, anchor='bottom')`: feet on the bottom margin, the room goes to the sky / set above; plain `tighten` recentres and walks the lens in until a point would leave |
| Villagers cut by the frame edge | `crowd()` steps a cut villager towards the centre (lat x 0.8, 0.6, 0.4) and drops him if still cut |
| `anchor='bottom'` on signs and standoff gave half a frame of empty sky instead of empty road | Fix the empty foreground with the camera, not the anchor: signs from higher looking down (zmin 1.2), standoff over the shoulder (lens 30); the anchor only for low two-figure shots with set above |
| A board beam of the set right in front of the lens crossed the throw | Before the frame report, any set mesh within 1.3 m of the lens that is not a person, effect or ground is hidden and logged (`OCCLUDER hidden`) |
| The "wooden beam" across the throw was Arima's `ar_hakama_top`: upside down, its waist band skins into a 1 m spike over the lens (a near-lens hide, a fit on its vertices and a Mask by distance all failed; Mask indices do not match the evaluated mesh) | Find it with `--whois` at several points along the shape; for an upside-down body hide the hakama top (the kimono and the hakama legs cover him); check any inverted pose for cloth spikes |
| Last scene, steep camera: only one villager fitted in, the bottom 40 % was empty road | Flatter view (z 0.3) and a second fit that includes the crowd's head points beyond the body (`cam_pt(D + 1.3, lat) + Z*1.75`) |
| (Last fix round) A lying man's topknot (`ar_mage`) stood up off his head like a stake; upside down in the throw it stuck out of his face | Hide `ar_mage` on every lying or inverted man (keep the bun `ar_mageb`, scaled 0.7) |
| Throw: hiding the spiking hakama top left bare kimono at the waist | `rigid_to(obj, rig, "Hips")`: drop the Armature modifier and carry the piece rigidly on one bone in its pose; skinned legs stay skinned |
| Throw from the side: the arc ran ACROSS the 9:16 frame, the boy small with empty road and sky; head pitched down hid his face from the front | Shoot a throw from the landing side, a little off the line (`rot_about(-Dv, 24) + Z*0.3`): the arc runs up the frame; counter-pitch the thrower's head up (+0.25) when his spine bends |
| Signs, finish, standoff: an empty third (road, grass) under full figures; anchoring to the bottom then gave empty sky | Waist-up hero (`upper_pts`), `tighten(anchor='bottom')`, and a crowd placed to fill the room above; crowd spots always measured beyond the hero AND the body (`D_ = max(dist body, dist hero) + 1..2.6`), never by a fixed distance from the lens (they stood in front of the boy) |
| Standoff: a villager behind the boy lined up with the stick (read as holding it) | Before `crowd()`, project each spot's head; move any within 0.16 x / 0.25 y of the stick tip on screen by 1.4 m sideways |
| Last scene: the boy's hair hung over the dead face | Hair `flow` points away from the body on SCREEN (check which world axis is screen-right for that camera; +x was screen-left there) |
| Last scene: houses and trees behind the crowd were black at a low sun | A large warm area light (12 m, 9000 W, (1, 0.72, 0.45)) 5 m ahead and 6 m up, aimed at the set 15 m beyond |
| Sixty mid: a fit on 12 platform corners left every face unreadable | Fit on the PEOPLE of the two nearest duels, lined up in depth (view (1, -0.25, 0.55), lens 30), then `tighten` |
| Sixty mid/high: one flat olive ground | Gravel-road paths between the columns and every other row, a trampled-earth apron under each platform (straight, 3.9-4.2 m); loose rock patches read as floating dark boxes and were dropped |
| Sixty low: a bare neighbour deck in the foreground; a second body placed by grid offsets floated over the deck edge | Search the near decks densely (0.2 m steps) for the point whose screen position is nearest the empty spot; put only a sword and a blood pool and smear there |
| (Sixty duels, 2026-12-08) The duel field still showed the old Musashi with a stick | `s_sixty2.py` rebuilds every duel with `make_mu` (musashi_ronin, `musashi_look`, `slim 0.88`) and a real katana in both fists (IK both hands, `GRIP` under 1 cm); opponents vary by palette, scale and headwear |
| The real katana mesh is only used for rigs named `mu*` / `g*` | Name every Musashi rig `mu{k}_rig`, or `PZ.katana(real=True)` falls back to the stick |
| Burst rings that face the lens looked like flat discs on the 56 turned instances | Use `star3d` (flash spikes in all directions) for any effect seen on an instanced, turned duel |
| Blood, flashes and flying swords stayed only on the 4 real duels | Move every new object into its duel's collection (rename `fx_*` to `_d{k}`) before instancing |
| Low duel shot: the camera stood behind the opponent; then his raised hands covered his face | Open both fighters towards the low view (about 62 deg), side camera; the cut man's arms fling down and back, never over his face |
| The high three-quarter shot of 60 duels came out too close and skewed | High view (0, -0.75, 1), lens 45, fit step 0.6 m, then `tighten` |

- 2026-12-08, army v2: every shot except 13/18 redone by the four artists and lead-checked against shot 18 (2-4 rounds each). Lessons from the rounds: flat front light was the main gap, not texture: every shot needs the light source BEHIND the hero (glow, rays, haze, rim); a gate pass on flat colour does not prove a shot belongs beside 18, so judge each at full size; do not reuse one drawing for two shots (37/41); a back view must show cheek, ear and jaw edge, never a blank or dark disc; aimed rifles run into depth from the shoulder, never stand upright beside the face; nine shots sharing one sandbag wall and sky = repeated idea; shot 18's grade (mids about 37-40, contrast on the character 26+) wins over a generic "lift the mids" note. User 2026-12-08: no phone copy, send only the full-quality file.

## Look test "fog1": distance fog + one light (2026-12-09, NOT approved yet)
- Test only, behind `--look fog1` in s_arima2 / s_sixty2 / s_dojo / s_thunder_v2 / s_thunder_anim / s_island; without the flag the approved look is unchanged. Code in `build/blender_ct/ct_fog.py`, frames and sheet in `output/new_parts/fogtest/` (`run.sh A..F`, `make_sheet.py`). Backups: `*.bak_prefog.py`.
- Fog is in the shader (camera distance mixed to a flat fog colour before each material output), no volume and no mist pass; the old `fx_haze` volume boxes are hidden in this look. One lamp only (sun or moon); fills, rims, torch and lightning lamps are hidden; the sky's light is set apart from the sky the lens sees.
- Found while testing: with one light, check that it really reaches the people (`SUN CHECK` lines; a pine 12 m away and the great pine shadowed whole shots); a pure side sun (70 degrees) leaves the fronts we see dark, 45-55 degrees reads better; toon heads must take the real lamp direction or they contradict the shadows; the thunder "charge" post darkens the world, so its fog colour must be about twice as bright.

## Toon2 shading (test, not approved yet) (2026-12-09)
- Test only, behind `--look toon2` in the same six scripts as fog1 (s_arima2 / s_sixty2 / s_dojo / s_thunder_v2 / s_thunder_anim / s_island). toon2 = everything fog1 does (shader fog + one sun or moon) plus `build/blender_ct/ct_toon.py` on the CHARACTERS only; the set stays semi-real PBR. Without the flag, and with `--look fog1`, nothing changes. Frames and sheets: `output/new_parts/toontest/` (`run.sh <A..F> <fog1|toon2>`, `make_sheet.py` -> sheet.jpg + closeups.jpg). Backups: `*.bak_pretoon.py`; round-1 ct_toon kept as `ct_toon.r1.py`.
- How: Blender 5.3 Light Accumulation per light (shade colour as emission outside the loop, (lit - shade) x band x light colour inside); band = Light Evaluation Factor (0..1, no division by pi) stepped at 0.15 +- 0.02 x Shadow Raycast (offset 0.03 m on the normal) for cast shadows. Head: Genshin face rule (horizontal ramp against the light in head space) whose edge jumps out of the feature zone (|x| < 0.68), and inside that zone cast shadows are all-or-nothing (three soft shadow rays in front of the face, centre and both cheeks, averaged and stepped; a single centre ray let one loose hair strand darken the whole face in round 2), so no line ever crosses the eyes; the face atlas is drawn on top. Cloth keeps its full texture as lit colour, shade = texture x scene tint. Rim, hair specular band and stepped-matcap blade all from the same one light. Outlines: hull width from camera distance (head 0.78, hands 0.74, blade 0.6 of body), ink = dark shade of the scene's shadow hue. Colour management stays AgX Medium High Contrast (same as the set and fog1), toon colours pre-scaled (white x 2.3).
- Shadow colours come from the preset (day / dawn / night / room) pulled toward the sky photo average, the ground albedo under the hero and the fog colour, then CAPPED in saturation (night 0.40, room 0.35): uncapped, the night shade came out electric blue and the room shade pink (round 1). Dark cloth and hair need a shade floor + fresnel sheen scaled with the scene's ambient (room x3.2), or a hero standing in a cast shadow turns into a black blob.
- Mistakes this round: a unit test aimed the sun with `rel_dir` before `view_layer.update()` (camera matrix still identity, sun straight down) and I blamed the Vector Transform node for it; the ground sampler first read AO maps (skip Non-Color / ao / rough / normal images); rewriting a script from Python on Windows turned LF into CRLF (write with `newline='\n'`).

## 26. Vox style (new style from 9 Dec 2026)
- The user dropped the news-reel work and started "Vox style" documentary edits. References and research live in vox-style/: 00-references.md (3 Pinterest refs, frame by frame), research/01-catalogue.md (126 videos), research/02-how-its-made.md (28 techniques with code recipes), research/03-vertical-trend.md (98 vertical examples), 04-analysis-checklist-300.md (315 questions with benchmarks).
- Researcher agent: .claude/agents/researcher.md, rule book agents/researcher/RESEARCHER.md, lessons agents/researcher/LESSONS.md (append after every job). Several researchers share one browser pane: each must open its own tab (tabs_create) and never use "seed".
- FRESH START (user, 9 Dec 2026): build this style ONLY from the vox-style/ research (00-references, research/01-03, 04-checklist). Do not reuse earlier kits, engines, looks or rules (documentary-template-2/voxkit, roundup.py, news_0612, historically rules). Old files stay on disk (not deleted) but are not carried over.
- Content ideas for India news: vox-style/ideas/01-content-ideas.md (checked 9 Dec 2026). Script comes after the user picks one.
- Script format tried for the user's "something more" ask (9 Dec 2026, not yet approved): several of the week's stories side by side, one device per story, a scorecard, one question at the end. First one: vox-style/scripts/01-saza-kisko-milti-hai.md.
- Style frames v1 (9 Dec 2026): vox-style/frames/01/ (6 stills) from the new engine vox-style/engine/vf.py + frames01.py (skia, Windows fonts: Bodoni black titles, Franklin Gothic labels, Courier typewriter, Segoe UI captions). People and places are code-drawn stand-ins until real photo downloads are approved; India outline is hand-traced - final needs official Survey of India boundary data. On paper backgrounds captions are ink, not white.
- Google Images "vox style" (9 Dec 2026, vox-style/google-search/): the popular idea of the look is BRIGHTER than our v1 frames - layered torn-paper collage, B&W cut-out people with white sticker edges, halftone, yellow highlighter bars and big yellow circles, pops of primary blue and red, sunburst/spiral shapes, grid paper, tape, old TV frames, heavy serif or condensed titles.
- Style frames v2 (9 Dec 2026, vox-style/frames/01v2/, engine/frames02.py): bright collage - grid paper, blue rings, yellow sunbursts and discs, torn newsprint, tape, halftone cut-outs with white sticker edges, mixed scale (giant dog over a small stadium), Impact titles on torn strips, captions on black torn strips. People are still faceless halftone stand-ins until real photos are approved.
- INDIA MAP: use a normal, recognisable India outline (public map data, not my rough hand trace). The user says map precision does not matter much - viewers judge by what they see. No legal talk.
- Style frames v3 (9 Dec 2026, vox-style/frames/01v3/, engine/frames03.py): built on the two base Shorts - dark layered tinted backgrounds (S2), B&W cut-outs with thin rough white rim + soft glow, torn blue-sky strips as colour accent, huge italic Bodoni titles with paper grain bleeding off the sides and partly behind subjects, red marker loops + stamps + cork board (S1), tilted 3D map slab with raised glowing Odisha and black label boxes (R08), small caps caption pill at ~84% height, lifted blacks + grain + vignette.
- Wide analysis done (9 Dec 2026): research/10-13 measured ~350 videos (Vox channel, Harris + family, 80 vertical Shorts, 104 IG/TikTok/Pinterest) against the list; list 09 now 266 items with "Sub-looks found" and "Conflicts to decide" (X1-X11); Vox agent rule book agents/vox/VOX.md updated (house recipe 4c). Style frames v4 (vox-style/frames/01v4/, engine/frames04.py) = Vox house recipe: bright warm paper, B&W cut-outs on red discs, red owns the video, yellow only for flat highlight + caption keyword, flat maps with fixed labels, dot grid for deaths, pill captions with one yellow keyword, clean (no grain/halftone). Conflicts still to decide with the user.
- User feedback 9 Dec 2026: frames v1-v4 looked like "the exact same thing again and again" (same script, same 6 compositions, only the paint changed). Next: pick a stronger idea first (Vox = one "why" question behind the news, with pictures only that story has - vox-style/ideas/02-vox-explainer-ideas.md), then design new compositions from that story, not reskins.
- Idea chosen (9 Dec 2026): "India nakli sharaab se kyun marta rehta hai?" - script + fact sheet vox-style/scripts/02-nakli-sharaab.md (awaiting approval). Odisha toll varies 36-41; script says "kam se kam 37", recheck on recording day.
- Open decisions for the user before building (research says yes to all three): film grain as Overlay ~35%, 12 fps stutter on graphics, music bed under the voice.

- 2026-12-09: new team agent **Memer** (`.claude/agents/memer.md`, guide `agents/memer/MEMER.md`, research `agents/memer/research/01-04`). For every new video Memer writes `meme_plan.md` (meme beats on stressed words, redrawn formats, meme edits, labels, punch-ups) after the script and word timings, before the shot list. Memes are always redrawn in our style, never pasted; meme sounds only with the user's yes; no meme on real victims.
- 2026-12-09: new agent **Vox** (`.claude/agents/vox.md`, rule book `agents/vox/VOX.md` with 111 recipes, lessons `agents/vox/LESSONS.md`) - the Vox-style expert; built only from vox-style research, anchored on the two base Shorts S1 (research/05) and S2 (research/06). Working check list is now `vox-style/09-vox-analysis-list.md` (200 items; 04 kept on disk).
- Open after round 3 (not re-rendered, the 2-round limit was reached): the face shadow samples started in front of the face, so a light from behind the head's side self-shadowed the whole face (D, and B's Musashi); fixed in code (samples now start outside the ball on the light side, like the per-pixel rays). D and B need one check frame. fog1 re-rendered with the new scripts matches the old fog1 frames (mean pixel difference 0.001).

## Musashi freeze-monologue stills (2026-12-09, test stills, not approved yet)
- Lines and staging: `output/new_parts/freeze_lines.md`. Stills, sheet and subtitled copies in `output/new_parts/freeze/` (`run.sh <f1a..f2c>`, `finish.py`). Code: `build/blender_ct/fz_freeze.py`, hooked into `s_thunder_v2.py` by `--freeze <id>` (F1 on `--shot p_ring`, F2 on `--shot fz2`); `--nomask` skips the mask passes. Backups `*.bak_prefreeze.py`; F2 round-1 hook kept as `fz_freeze.r1.py`.
- toon2 faces are now ALWAYS lit (ct_toon `face_bright`, default on; `--toonface rule` = old): with the moon behind him the drawn face stays white with at most a strip at the far side. Checked with the moon at az 140 (F2).
- Freeze 1: sword in its scabbard, right fist on the hilt (the thunder charge is a draw from there); the two foreground men are dropped for the whole push. Talking faces come from `tex/faces_mu_fz.png` (`fz_faces.py`): cell 'blink' = smirk talk, cell 'worried' = cold talk (Musashi only).
- Mistakes this round: the first ring view kept its fit after the foreground men went (half the frame empty grass); a hakama wedge showed until Bevel / even Solidify were turned off on his cloth (`cloth_safe`); lying men were lifted by their own hip swords pointing into the ground (floating bodies) - hide a dead man's saya/tsuka before grounding him; the kit scabbard (2 cm) is thinner than the real blade (4 cm), so a sheathing shot needs a wider scabbard; a headless mask pass hung for 20 min once (killed; masks only where the freeze option needs them).
- Fix round (coordinator, same day): F2 cameras are FITTED on everything that must stay whole (head, fists, blade tip, handle end, the bodies wanted); the dead are placed by where they land in camera A's frame (`LAY` = screen x + distance); blood on the blade (`blade_blood`); F2 a blade rests straight back over his right shoulder (a sideways blade left the frame); F2 c he is about 7 m away beyond the dead, never behind a body; F1 cut check covers ball hands too; F1 a camera 0.72 m and aimed at his head.
- Still weak after it: F2 a is a medium shot (camera 4.7 m, 50 mm), not a close-up, with only one or two bodies readable behind him (four are hidden because the frame edge cut them); F1 a is still about 40 % grass; the bodies in F2 c read as a heap.

- 2026-12-09 Script 02 (nakli sharaab) frames v1: 15 frames in vox-style/frames/02 by the Vox agent, all different compositions, 11 with real news/PARI/Commons photos (log: vox-style/assets/02/ASSET_LOG.md). News photos = internal test only; licence needed before publishing. PARI photos are no-derivatives. Weak: rough hand-traced maps (f03, f14), repeated bottle (f13), busy evidence board (f06).
- (2026-12-09) Bodies behind a hero: place them by screen position from a raised lens and slide any that are cut into the frame; never hide them, never let them pile into one heap (see BLENDER.md "Freeze 2 body field").

## crab_pulls (2026-12-09) - lessons
- User: "don't send sample frames, just make it in our style and make the full video" -> lead gates the lookdev and each art group itself; samples are skipped only when the user says so.
- First artist passes made characters tiny (hero crab a speck) and people as tall plain bean bodies -> sent back; big chest-up overlapping figures and a hero crab 35-60% of frame width are the bar.
- Back-of-head views keep reading as blank white eggs; when the face is not needed for the beat, turn to a 3/4 front instead.
- Every artist bakes its own grade -> set grade.SHOT_<story> to None for baked shots so nothing is graded twice; one tone fit per shot, never per state (per-state fits caused the shot 36 flash and the ungraded shot 18).
- Camera whips that pan past the picture leave black bands (shot 7); prefer a hard cut. Scan every frame for pure-black rows before delivery - blackdetect misses partial black.
- Range re-renders must use whole-shot ranges (F1 exclusive) or join gets overlapping/missing parts.
- (2026-12-09, full build phase 1) The masked F2 re-run gave bluish faces because `--keyaz 140` had been typed by hand for the approved stills and was missing in `run.sh`; the moon came from in front and the pine shadowed him. Rule: every setting an approved frame used is stored in the script (`fz_freeze.KEYAZ`), never only on a command line. Final target from the user: 1080x1920, 45 fps, every frame rendered, full quality; render time does not matter, never trade quality for time. Edit list: `output/full/MASTER_EDL.md`.

## genius_habits (2026-12-10) - lessons
- Beats swap drawings with `drawing` -> `drawing_b` + `blend`; shot code that reads only `drawing` silently drops every gag in the full render. Check sheets made from RENDERED parts at the beats' swap frames, never stills alone.
- Grade fits on bright low-contrast pictures raise the black point and turn orange to brown: clamp black point <= .05, gamma ~.45-2.6, restore key characters' saturation.
- One shared cast file (Artist A) for hero AND animal; B and C must draw the animal from it (B drifted to a different cat).
- Night shots must stay readable: mean brightness >= 30 (reference 48-65), warm practicals and bounce, detail in the lower 40%.
- Holds must live: breathing, blinks, >= 0.5 px/frame camera drift, dust/steam; target <= 21% fully still frames per shot.
- Camera tilts can run off the drawn set and leave black bands: over-scan or scale-tilt, and run a black-rows scan before reporting.
- Every shot needs a face (person or animal); one palette for a shared room across all artists.
- Whole style + agents packed as skill `unlearn-depthlight-team` (zip in project root); rebuild it after a video changes the pipeline.

## crow_resentment (2026-12-10) - lessons
- First video built on Linux (cloud): fonts resolve through agents/artist/kit/doodle.py to the project's fonts/ stand-ins (Montserrat Black for ariblk/ARLRDBD, Liberation for arial); faster-whisper needs Hugging Face hosts allowed and HF_HUB_DISABLE_XET=1.
- A fable with a sincere moral: 12 acted gags, all before the tonal turn ("Every day it got thinner"); a 1.2 s beat after "revenge" marks the turn; the death is a cut to a new drawing. Loudness range 3.2 LU comes from that beat - accepted.
- A warm grade turns a black bird brown: mix the painted colours back inside the animal's mask after the grade (`keep=` .7-.85), only where nothing covers it (else feet paint over snow).
- Backlit animals from behind read as faceless silhouettes: turn the head to profile/3-4 and add a front-side fill, eye catchlight and brow rim.
- Snow and night skies fail the flat gate easily: wind ridges with lit face + cold lee shadow, mottle, contact shadows; gate the rendered part, not the preview.
- Day/night time-lapses can flash: keep the night above ~45% of day brightness (fit in linear light).
- Container restarts kill background agents: commit every 20 min, and resume agents with "continue where you left off".

## fish_market (2026-12-10) - lessons
- Keep the bake cache keyed on the shared cast file's hash too (B's cache keyed only on its own shot code, so A's torso change never reached B's parts until fixed).
- Body framing: the shared cast's long torso reads as a "tube" unless every shot crops chest-up with the body running off the frame bottom. Gate this on the first sheet.
- Blacks: a black point of .05 is not enough when the fitted gamma is below 1; measure luma p0.5 (<= 13) and the darkest 2% per channel (< 20) on rendered parts. A smooth toe with a floor, or a per-channel black level from the shot's darkest 2%, fixes brown, lifted blacks without black rows.
- Continuity switches (e.g. rolled sleeves from shot 18 on) belong in the shared cast as a named argument from day one; three artists each improvising one led to flip-flopping.
- A beat whose blend eases back toward 0 between two swaps makes the state fall back for frames (shot 14's sunbeam switched off). Pick the state per frame from the swap frames for on/off lighting.
- Check the caption band on every artist sheet at the largest camera scale: hands, props and chins drifted into y 1290-1440 in 11 shots.
- Red caption words need a cool or dark field behind them; red on a red-orange rug vanished.
- Close-up beats (clam, sniff) ran the hero to 72-93% of frame width; accepted as close-up framing, flagged as a known weak point.

## dog_farmer (2026-12-11) - lessons
- Push in to chest-up on every story shot: full-length figures left the lower 40% as empty floor in A's and C's first passes. Test: no boots or knees in frame, floor-only rows below y 1440 under 25%.
- A peak beat must show the action itself: the jaw visibly clamped on the hand, near frame centre, with the victim's whole face in frame.
- Body states must match the words: "dying, skin and bones" needs the thin body (ribs, hips) from a view where the silhouette shows it.
- The cast's `eat` pose at a three-quarter or profile view reads as a second head coming out of the chest; use the lying chin-over-bowl pose.
- Latch pose swaps: once a swap lands, hold the new drawing on every frame. One-frame pop-backs slipped through in shots 38 and 39; run a pop scan before the join.
- A falling prop needs its fall drawn frame by frame, not a jump to its resting place.
- Measure blacks on the area the camera shows, and neutralise tinted darks (pull each dark pixel toward its own grey); red- or blue-tinted floors failed in shots 12, 22, 36 and 46.
- Keep continuity props (the collar) across a cut even when the next shot is drawn by another artist.
- Check the caption band through the shot camera, push included, on every frame; gags belong above y 1280.
- The cast owner's later edits to the cast change its hash and invalidate other artists' bakes: freeze the cast once two artists are rendering, or make only pure additions.

## old_mountain (2026-12-11) - lessons
- No cross-dissolves between poses, ever: latch swaps only. Every sheet script runs a ghost scan (large changed area at one partial alpha) as well as the pop scan. Entrances (a figure arriving at a door) are latches too: door drawings, then the figure whole.
- A running prop (the jupan) must be tested at 270x480 at its real on-screen size before anyone renders. Hands sit BESIDE the prop; one finger enters from the side; the changed bead gets a 6-frame glow ring plus clack ticks (jupan(hi=...)). The final flick gets its own push-in (prop 60%+ of width).
- When a shared prop is redrawn (new aspect ratio), every artist re-checks its boxes against faces and the caption band, then re-renders --force.
- Key gags land 0-3 frames BEFORE the stressed vowel, not after the caption. Check the beats' keys against words.json before rendering; overrides go in the shot file, not beats_full.json, when artists work in parallel.
- A montage payoff needs the hero big (face 30%+), a new angle per shot, and a readable change within 0-3 frames of each repeated word. A small boy in front of a tiny hero kills the payoff.
- "Lying on his back" from above: straight legs, soles to camera, arms flat, a pressed-grass dent and contact shadow, blades flying on contact. Bent splayed knees read as a squat.
- White captions on white cloth: shade the band (luma under 90 behind the text), measured on real frames at the push.
- Edge black rows come from fitting the black level to the camera area; lift the darks in each shot's own shade colour on the finished frame.
- Continuity of costume: no prop the character never owns (the straw hat).

## friends (2026-12-12) - lessons
- Never pass a flat gate with a noise or mottle paint. It read as dirt at phone size (shot 14 floor, shot 18 jacket). Cloth and skin stay clean and flat-coloured; break up flat areas with drawn set detail (posters, window rows, floor seams, a lamp pool, a rug). A few dark-trouser tiles at 4-6% on the strict sheet gate are accepted when the contract gate passes.
- Count hands on every brace or grip pose: two arm rigs plus a separate grip ball gave Theo three hands (shots 25, 47). Raised arms must leave from the shoulders, beside the head, not from the crown ("rabbit ears", shot 48).
- Small gags (cobwebs, drooping blowers) must be big, bright and thick-stroked, with a 270x480 test saved before the join; otherwise they land on time but nobody sees them.
- Split-screen panels still obey the safe box: the lowest panel's face goes above y 1560.
- Standing medium shots: a coat that runs from chin to frame bottom reads as a tube. Either crop chest-up or give it a hem and legs at about 2.5 heads.
- When one artist reuses another's shot (43 from 16), re-render it with --force after every change to the source, before each join.
- When an agent runs out of context twice without rendering, commit its work and hand over to a fresh agent with a takeover brief; it finished the section in one go.
- After a container restart, commit everything at once and resume the agents by message; background watchers are lost.

## lizard_chicken (2026-12-16) - lessons
- A shared hero drawn by three artists drifted into four different animals (pale lavender, near-black blob, light grey, olive). Write ONE colour target into the cast file at the start (here: olive brown-grey, big pale-yellow rings, warm rim, at most half the night tint), with a reference frame number, and check a one-frame-per-shot lineup of the hero before any join.
- A gamma lift over a dark cast colour makes it lavender-grey; lift with rim light and a partial night tint instead.
- A user standing rule beats a brief: a kill the narrator names is SHOWN (jaws clamp, feathers, flat cartoon blood). Never write "implied" or "no gore" into a brief.
- Critic v1 measured 64.6% still frames against 9-21% in the reference. Plan idle channels (breath dy, tail.swing, tongue, blinks, pulse, head_yaw, eye.look) in the FIRST beats pass, and give every artist the same list of channels to read; this time each artist skipped a different subset.
- Bigger camera pushes move feet and claws into the caption band at the end of a shot: test the band at the LAST frame of the push, not the first.
- Breathing stretch and slow push-ins make the ghost scan flag long runs of in-between frames. Those are motion, not dissolves; confirm swaps are latched in code and spot-check one run before accepting.
- Captions over 800 px wide must be split in captions_src.txt before the Director measures them (two lines needed splitting here).
- A "look into the lens" turn needs pupils on the lens AND a front-ish three-quarter head; a pure profile never reads as looking at the viewer.
- Agents can stop at the weekly usage limit mid-render: commit WIP by hand and resume each one with SendMessage after the reset.
