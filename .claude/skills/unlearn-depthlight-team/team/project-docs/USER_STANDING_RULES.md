# The user's standing rules (from long-term memory, every correction they ever gave)

Read with RULEBOOK.md. Where two rules conflict, the newer one (higher date) wins. Rules about other styles (3D Musashi, news, Vox, chalk) are kept for context; the Historically depthlight team follows the 2D ones.


---
## action-first-voice-later

From 2026-12-06 for the 3D Musashi video: the action is made first, then the voice and music are fitted to the action at the very end (not the action to the voice). The user gives the voice script last.
- Sound effects go in with the action: sword swings, slashes, impacts, cloth, water, subtle footsteps - subtle but "best".
- Samples (~10 s) render at 480p (480x854), the full action video at 720p (720x1280), 30 fps. Never lower the quality of moves or effects to save time; the low resolution is the saving.

**Why:** the user wants fights that breathe instead of being squeezed to fit the narration, and fast-to-render samples.
**How to apply:** build/blender_ct/s_arima_anim.py (two passes: frames, then masks), fx_post.py, arima_assemble.py, arima_sfx.py. Set CT_TEXLIMIT=CLAMP_1024 for multi-frame runs (AMD driver runs out of memory at 2048). Kill leftover blender.exe from stopped runs before starting new ones. Supersedes the voice-first timing of [[pause-voice-for-fast-shots]] for this video; see [[anime-fight-fx]].


---
## always-send-full-quality

Always send the full-quality render (the original mp4 from the join) as one single file with SendUserFile, every time a video is delivered. NEVER split a video into parts: the user was angry when a 58 MB video was sent as two halves (2026-12-05), because they would have to join them in an editor. Don't add extra versions or workarounds they did not ask for.

**Why:** the user uploads the full-quality file and wants exactly one finished video.
**How to apply:** send the full file. If it is over the 30 MB limit, the tool only shows it in the desktop app on the PC; say that in one line with the file path. Do NOT make or send a phone copy: on 2026-12-08 (army video) the user said "don't make the phone copy, only give me the full version".


---
## animals-as-animals

On 2026-12-01, after the donkey video (a donkey drawn on the person rig, standing upright with arms), the user said angrily: "why are the animals also standing like humans? Animals should be like the animals."

**Why:** the fox/rabbit/donkey kits reused the approved person's body, so every animal stood on two legs with hands. The user finds that wrong.

**How to apply:** for every animal, draw its real anatomy and movement (frog: crouched, four legs, folded back legs, webbed toes, hops and clings; donkey: four legs). Keep the face rules (expressive eyes, moving mouth when speaking). Pattern: `build/frog_kit.py`. Rule is in RULEBOOK.md section 3. Related: [[rulebook-keep-updated]], [[movement-quality-in-betweens]].


---
## anime-fight-fx

From 2026-12-06 the user wants the 3D Musashi fights staged like the Demon Slayer anime - ONLY the moves, sword techniques, cuts, impact frames, charge-up darkening and cinematic look. Characters, clothes and enemies stay true to Musashi's time (period kosode, hakama, chonmage topknots, daisho swords); never anything that reads as an anime villain (no hat-like shapes, no suit-like dark silhouettes, no hands resting on the head):
- Musashi's weapon pours flowing water (blue toon ribbon, foam curls, droplets) when he attacks; the first fight (Arima, with a stick) uses it too.
- When he cuts someone with a sword, the enemy is sliced into two halves (diagonal, horizontal, vertical, every angle) with blood spraying from the cut.
- Lighting changes shot to shot and is always NATURAL: sun or moon from a real sky photo (Poly Haven HDRI in build/blender_ct/tex/hdri), the source visible in frame where the angle allows. No lanterns, no invented glow discs.
- Every shot uses a deliberate cinematic angle (low, high, worm's-eye, top-down, over-shoulder), never flat side-on.
- Something always drifts in the air (dust motes, petals, leaves, embers, drops) for a cinematic feel.
- Voice gets pauses on the hits so the animation breathes; never speed fights up to fit the audio.

**Why:** the user wants the fights cinematic and anime-like, not flat.
**How to apply:** use build/blender_ct/ct_water.py, ct_fx.py (slice_character, blood_spray, light_shot, air_particles) and research 10/11. See [[circle-toon-3d-style]], [[cinematic-fights-strong-hook]].

2026-12-07: the user said the hero must NOT glow ("look a bit normal"): no rim glow on the charge-up or the rush, and no glow on the characters on hits. The world still tones down on a charge, but the hero keeps his normal lighting. Characters take the HDRI light colour (CH.set_light_colors: lit side gets the sun colour, shadow side the sky's average colour), and every non-impact frame gets the per-light film grade (fx_post LOOKS, read from <shot>_light.txt).
Fights should read simply: run in, jump, strike, knock-down. A grab-and-throw was too hard to follow. Fight cameras use auto-fit (FIT in s_story.py) so no character is cut by the frame edge.

2026-12-07: each fight uses a different Demon Slayer breathing style: water for the Arima stick duel, and thunder (Zenitsu's Thunderclap and Flash) for the Ichijoji fight against the whole Yoshioka school. The thunder fight goes: charge-up crouch with lightning, a top-down sky shot of one yellow-white trail running from student to student, then the aftermath. The "sixty duels" line is a wide plain of 60 duels with the camera rising into the sky. Scripts: build/blender_ct/s_sixty.py, s_thunder.py and the shared ct_pose.py. Headwear: Musashi wears a white hachimaki, opponents a jingasa or a topknot.

**Thunder look (2026-12-07, user: orange lightning "looks like lava or fire"):** studied the anime clips (notes in build/blender_ct/ref/thunder_reference_notes.md). Lightning = flat blown-out WHITE core, thin pale-yellow rim, dark ink edge, pale-yellow/white glow (post thunder_white, replaced thunder_gold), thin blue-white crackle arcs around it, tiny white flecks. Never orange in the lightning; orange only in clothes or fire.

**Manga look = impact frames only (2026-12-07):** user found the full manga-style frames "not that clear" but wants them used as the IMPACT FRAMES on cuts (black/white ink, screentone, white cut wedge, SFX kana) - a flash of a few frames on each hit, not a whole-scene style. Script: build/blender_ct/fx_manga.py (needs the `--id` pass from ct_idpass.py). Thunder lightning final recipe: flat cel layers white core / lemon yellow band / dark ink edge + yellow glow + 4-point star flare; seventh-form path wanders (straight, curve, zigzag), not a circle. Musashi design approved direction: strand hair combed into a tied ponytail, beard, red headband, dark kosode (PZ.musashi_look).


---
## approved-look-minos-scene

Copy the *essence* of `output/minos-scene.mp4` (code in `build/minos_scene.py`; ported as `cine()` in `build/maze_samples.py`): close-ups, scene tint with one big shadow shape, hard rim light, blurred glinting background, dark foreground shape, dust, bloom, vignette, simple creature shapes. Keep the tall human characters from `build/character.py`. Do NOT reuse its scenes or colours (sea, moon, rain, night blue): every setting and the colour theme come from the story being told.

**Why:** On 2026-11-27 the user said that video's cinematography and lighting were "next level" and to copy it. I then opened the maze story with its sea scene and painted everything its blue. On 2026-11-28 the user corrected: "copy the essence of that video and nothing else; it should be according to this, the colour theme and everything."

**How to apply:** For each new story pick places and a colour theme from its script (maze story: warm torch-lit stone, amber rim light, palace at dusk and dawn), then light and frame them with `cine()`. When the user praises earlier work, reuse its method and shapes, not its content. Details in RULEBOOK.md, see [[rulebook-keep-updated]].


---
## big-changes-are-new-drawings

On 2026-12-04 the user explained what the reference Historically Shorts do: small movements (a hand gesture, walking, small body moves) are animated on the character, but a big change (e.g. a man standing, then dead on the floor) is NOT the same rigged character animated into the new pose. That looked "way too fake", "weird", "not authentic" in our Mithridates video (the standing man animated down to lying). Instead the whole picture is redesigned for the new state: same character design and face, but the body, hands and pose are drawn entirely in that pose, with its own background/framing, and the video cuts to it.

**Why:** a rig bending from standing to lying reads as a puppet; a freshly drawn pose reads as a real illustration.

**How to apply:** Director plans every big state change as a cut to a new composed shot; Artist draws that pose as its own full drawing (not a rig pose); Choreographer animates only small moves (gestures, walks, breathing, eyes, mouth) with eased in-betweens. Applies to deaths too: on the death word, cut to the body drawn lying (still no gore, no blood). This refines [[movement-quality-in-betweens]] and [[deaths-shown-as-bodies]].


---
## camera-angles-with-reasons

On 2026-11-30 the user asked for "camera angle shots of scenes": characters shown from behind, different camera angles, "tilted or something like that", and a 100-point study of how the reference shorts use camera angles.

**Why:** the Spartans staging was first all front-on, then mixed views but mostly level, eye-height cameras. The references put the viewer inside the scene and change angle at nearly every cut.

**How to apply:** read `08-camera-angle-study-100-points.md` and the "Camera angles" section of RULEBOOK.md before any shot list. Give every shot a reason for its camera. Tilt only on trouble beats, short, 5 to 10 degrees; that tilt is allowed again is my reading of this message (an earlier note from 2026-11-28 said "not tilting"), so confirm if the user objects. Related: [[vary-angles-views-poses]], [[humour-raw-and-devices]].


---
## captions-with-every-video

When a video is finished, always give two captions with it, without being asked: a YouTube caption under 90 characters in total including relevant hashtags, and an Instagram caption with relevant hashtags.

**Why:** the user asked for this on 2026-11-28 after the Athena video ("always give me a YouTube caption... under 90 characters with relatable hashtags... and also the Instagram caption").
**How to apply:** count the YouTube caption's characters before sending. Put each caption in its own copy-paste block. Channel name is in [[unlearn-history-end-card]].


---
## change-only-what-asked

Edit only the part the user asks about. Leave everything else word for word. If I see something else that could be better, I can mention it in one line, but I must not apply it and must not offer it as a list of rewrites unless asked.

**Why:** on 2026-12-09, while writing the Musashi voice script:
- The user asked for the opening to match their earlier recording. I rewrote other lines as well, several times.
- When they asked about the ending, I suggested changing two other lines.
- The user, angry: "don't fucking change it. I only change when I tell you." They also said not to add "unnecessary things" to scripts.

**How to apply:**
- When asked to change X, change X and re-show the result.
- Keep scripts lean, with no filler jokes or extra facts that aren't on screen.
- Use the user's own earlier wording when they say "like before".

Related: [[script-as-single-block]], [[work-in-approval-steps]].

UPDATE 2026-12-09 (later): "lean" does not mean short. The user's standing rule for these scripts is that they are **a bit detailed**. The narration describes what happens in each part of the video, beat by beat: the board, the stick, the block, the throw, the door kick, the master falling, and so on. That way the long fights are narrated, not left as silent gaps. "Unnecessary" means invented filler or jokes that aren't on screen, not detail about what is on screen. When the user says "keep the starting part the same", keep exactly those lines and write the rest in detail to match the video.


---
## characters-grounded

Characters must look planted on solid ground: feet on the ground line, a dark contact shadow under each foot plus a cast shadow matching the light, ground texture and perspective under them, dust or grass overlapping the feet. Floating figures with no contact were flagged in the Musashi samples (2026-12-05).

**Why:** the user saw figures that looked like they were in the air.
**How to apply:** check every frame for contact shadows and feet-on-ground before sending; leaps and flying parts are the only exceptions. Related: [[no-grain-no-cut-figures]].


---
## cinematic-camera-hero-visible

Every fight shot keeps a cinematic camera, as in the early approved frames: a low or eye-level three-quarter view, the hero big in frame, his silhouette against the sky or the light. He must stay clearly visible in every frame of the shot, including the end and the launch. Never change the camera to a high or top-down view, or pull it in tight, just to show an effect (crater, cracks, ring). The effect is framed around the hero, not the other way round.

UPDATE 2026-12-08 (second note): even a shallow dent looked like he was "slowly going inside a puddle". So there is NO hole and NO dent at all. The ground stays flat while he charges. Only at the instant he finishes charging and dashes off does the flat ground crack, in a circular crack pattern where he pushed off. The camera should match the earlier cinematic angles the user liked (the thunder v2 sample he called "awesome"), in all fight shots.

The sun fight is an exception: the user preferred its v3 cameras, which follow the new move set (blade-continuity version), over both v1 and a v1-camera restore. So "liked camera" means the version the user last approved per fight; ask or compare before restoring an older one.

(Old note, superseded:) The power-up crater is a shallow round crater: a circular dent with a slightly raised rim and cracks spreading out, the kind seen in anime power-ups. It is not a deep hole that sinks him, and it is not dirt flying up out of a pit.

**Why:** 2026-12-08: the user compared the newer thunder charge frames with the first ones. To show the crater, the camera had moved high and close, then through a top-down "dinner plate" version, then a 50 mm close-up where he was lost by the end. The user said the camera angle got "extremely worst", that "we can't even see him", and that the crater should "just be a circular crater, not the ground digging".

**How to apply:** Before changing a camera to fix an effect, compare it with the earlier approved angle. Keep that angle and adjust the effect instead. Check the last frames of every shot for the hero's visibility. Related: [[camera-angles-with-reasons]], [[cinematic-fights-strong-hook]], [[real-sfx-and-flowing-chains]].


---
## cinematic-fights-strong-hook

Fight scenes, including a single win inside a montage ("60 duels"), must be shown cinematically: dramatic angles, silhouettes, impact frames, close-ups, aftermath. A plain side-on montage of enemies sliding in and getting batted away was rejected (Musashi 15 s test, 2026-12-05). The opening hook must make the main character the visual hero: big, lit, first thing the eye sees. Musashi small next to a big samurai read as "extremely weak".

Gore level (2026-12-05): sword kills show bodies cut in half (vertical through head/torso or diagonal), severed hands and arms, halves sliding apart, flat cartoon blood; blunt hits crack the skull visibly (crack line, dent, blood). Never just "strike, blood, dies". Every character shows emotion in every shot.

**Why:** the user felt the 15 s test's fights were flat and the hook did not highlight the hero.
**How to apply:** for any fight or hero introduction, plan cinematic frames first and show 5-10 sample frames for approval before building. Related: [[work-in-approval-steps]], [[camera-angles-with-reasons]].


---
## circle-toon-3d-style

Decided 2026-12-06: 3D history Shorts copy the craft of the Circle Toon History channel. The look:
- realistic, game-cinematic environments;
- chibi bodies in real clothes;
- a white toon ball head with a flat cartoon face;
- round white ball hands with no fingers (user's choice, 2026-12-06, over the reference's gloves);
- one-piece bodies skinned to a skeleton (bone-heat weights), never separate cloth pieces per bone;
- low, wide moving cameras;
- about one cut per second;
- one-word captions.

Reference videos are in `reference/circletoon/`, and the frame study is in `reference/circletoon/analysis/`.

The team gained a Blender agent:
- definition: `.claude/agents/historically-blender.md`;
- rules and mistakes: `agents/blender/BLENDER.md`;
- research: `agents/blender/research/01-04`.

The kit is in `build/blender_ct/`: `ct_char.py`, `ct_env.py`, `look_kit.py`, `faces.py`, and the sample scenes `s_field.py` and `s_beach.py`.

**Why:** the user rejected two of my own 3D looks ([[musashi-3d-exact-look]]) and named this channel as the target.

**How to apply:**
- Render with EEVEE only; there is no Cycles GPU, and frames take about 20–35 s.
- Ask before downloading assets or Mixamo clips.
- Bodies move only with recorded clips ([[recorded-motion-not-invented]]).


---
## colour-grade-like-reference

On 2026-12-04 the user said the Mithridates video was "missing colour grading" and asked for grading like the reference; they approved the grade samples ("this is good, I love it").

**Why:** the ungraded picture had grey blacks, low saturation, violet shadows and heavy dark edges compared with the reference Shorts.

**How to apply:** use `agents/artist/kit/grade.py` (copy of `video/mithridates/build/grade.py`) in every render, on the picture before captions; faces stay white, end card ungraded. Targets: black point ~3, mid grey ~105, contrast 67, saturation ~36, warm-neutral shadows, edges ~0.95 of centre. Study in `agents/artist/work/grade/GRADE_STUDY.md`. See [[never-replace-approved-look]].


---
## cover-image-with-every-video

Each video gets a cover image: one main character massive, all the other main characters in it too, a short title in heavy capitals (asked by the user on 2026-11-28 for the maze, Athena and bull videos).

On 2026-11-29 the user sent screenshots of the reference channel's Shorts and Videos tabs and asked for covers "like this, the lighting and every single thing", in Shorts format, after a 100-point study. So Shorts covers are 1080x1920 with a slanted pale strip across the picture carrying the title (white plus one loud colour, thick dark outline), a massive character cut by the frame, one clear light source, and a grain / colour-fringe finish.

On 2026-12-01 the user rejected the first fox / rabbit / carrot cover (title "THE RABBIT IS THE VILLAIN" in a strip at the very top, monster rabbit centred), angrily. Their words: "the title is way above", the title "should be something with the lesson or the title of the video", "the main subject should be on the right side, and then the other subject in the back or bigger". So:
- The title is the lesson or the video's own title, not a shock line I invent that gives the twist away.
- The title strip is not at the very top; put it lower in the picture.
- Layout: main subject in front on the right; the other subject behind it and bigger.
- Later the same day, on the redone cover: "the title should not be like behind any cover ... behind any color. It should be just the text there." So NO strip, band or colour behind the title: outlined text straight on the picture. This replaces the slanted pale strip from 2026-11-29.

Also 2026-12-01, on the Spartans video, which I had sent twice (and once more with music) with no cover: "Why the fuck are you not creating the cover? It should be every time you give me the post." So this is now stated, not my reading: every time a finished video is sent, the cover goes with it in the same message, without asking first. Do not end with "should I make the cover?".

Same day, on the first Spartans cover (title low, only two characters): "the title should not be on the side, it should be more in the center and show the army ... people fighting ... the bigger Spartan, the main one". So: the title crosses the CENTRE of the picture (this replaces "placed low"), never over a face; the cover shows the story's crowd and action (the army, a fight), not just two figures; the main character is the biggest thing in the picture.

On 2026-12-06 the user found the Mouse Jar cover weak and asked me to study all of Historically's Shorts covers first. The text must always be the lesson the video teaches or its main title. Study notes are in `agents/artist/cover_study_dec2026.md`. The designed covers are the most viewed. Their title says what the video teaches or asks, for example "HOW KINGS PREVENT POISON". It is two lines: a small white line, then a huge yellow line with a thick outline, low in the picture. Most sit on a slanted mint strip. The main character is huge, chest-up and sweating; the other subject is behind and bigger. One hard light. Because the user had earlier said "no colour behind the title", I made two versions: A with the strip, as Historically does, and B with plain text. Ask which one they keep, and update this file with the answer.

**Why:** The user wants the covers to match the reference channel's Shorts grid, and they want the title to say what the video is about. That these three points apply to every future cover (not only the fox video) is my reading; that a cover is wanted with every future video is also my reading.

**How to apply:** read `06-cover-study-100-points.md` in the project, then use `build/cover_v.py` (`plain()` in `cover_v_text.py` draws the title with no strip) (see "Cover images" in RULEBOOK.md); the older wide covers use `build/cover.py`. Lay out with the main subject front right and the second subject large behind; title from the lesson or video title, placed in the lower half and never across a face. Check the cover at thumbnail size before sending. Deliver it with the video and the captions from [[captions-with-every-video]]. Related: [[vertical-reels-format]], [[rulebook-keep-updated]].


---
## cowboy-remake-rejected

The Operation Cowboy practice remake (`build/cowboy_scene.py`, `build/cowboy_samples.py`, `output/cowboy-reel-9x16.mp4`) was rejected by the user as "mediocre" on 2026-12-03. The user said to forget the analysis that produced it.

**Why:** the result looked cheap: flat PIL props (map, tank, jeep, sunset), weak phone shot, crude horses, and hours spent patching frames.

**How to apply:** do not use the cowboy scene files, their shot list or that reference breakdown as a base or example for any new video. Start new videos from the approved look ([[approved-look-minos-scene]], [[never-replace-approved-look]]) and the normal approval steps ([[work-in-approval-steps]]). The arm and face rules that came from the user's own corrections (smooth arms, face parts inside the face, pose sheet before render) still stand.


---
## critic-one-or-two-reviews

On 2026-12-03 the user said the Critic should give its opinion or corrections only once or twice per video, covering everything in that pass, "so it does not use a lot of" tokens.

**Why:** separate Critic reviews per stage (stills, shot list, ...) were costing a lot of tokens and usage limit.

**How to apply:** for each video, one full Critic review covering all gates at once (normally on the rough reel), and at most one follow-up that only checks the fixes. Do not call the Critic per stage unless the user asks. Recorded in `agents/critic/CRITIC.md` ("Budget rule") and the critic agent definition. See [[fresh-start-shorts-kit]].

Update 2026-12-04: the two reviews are now Review 1 at pre-production (script, visual script, shot list, teaching) and Review 2 on the rough reel. See [[gags-fresh-and-critic-teaches]].


---
## deaths-shown-as-bodies

On 2026-12-04 (Mithridates rough cut) the user said that when a person dies they "just disappear from the scene"; instead, when the narrator says he died, the character's next pose should be dead on the floor.

**Why:** a character vanishing reads as a mistake, not a death; the story beat is lost.

**How to apply:** for every named character whose death the script tells, the picture shows the body lying on the floor (eyes closed, still, no gore or blood), on the word that tells the death. This replaces my earlier "no bodies" choice for the daughters and the father. Mass deaths (massacres) stay shown without piles of bodies unless the user asks. No jokes on the dead. See [[movement-quality-in-betweens]].


Update 2026-12-04: the body is NOT animated falling from standing (looked fake). Cut on the death word to a new picture with the body drawn lying, no blood. See [[big-changes-are-new-drawings]].

**Update 2026-12-04 (Emu War):** the user now wants gore. 'There is no such thing as safe for viewer sensitivity... I need the gore and all that, don't avoid it.' Cartoon blood on hits and around bodies is allowed, and gunfire flashes are big. The 'no gore, no blood' wording above is replaced by this.
The user also said the 'no jokes on victims' limit doesn't matter for animated deaths such as the emus ('it's just animation').

**Update 2026-12-06 (butterfly_cockroach):** I briefed the kills of the cockroach and butterfly with "no gore" and the user was angry: "When have I ever said there should be no gore? If gore is needed, blood and all that, use it. There is no limit." So: never put "no gore" in any brief. Kills and deaths show blood, guts or splats whenever the moment calls for it (cartoon Historically style), and the moment the narrator names the kill is shown happening, not implied.


---
## depthlight-skill-package

On 2026-12-10 the user asked for "every single thing" of this style and all its agents in one skill file they can download and upload to other chats for the same quality. Built `~/.claude/skills/unlearn-depthlight-team/` (SKILL.md, install.py, team/: 8 agents, claude-agents, RULEBOOK + USER_STANDING_RULES (memory export, name replaced by "the user"), studies, host photo, render engine template, crab_pulls + genius_habits examples with paths made project-relative) and zipped it to `unlearn-depthlight-team.zip` in the project root. Tested: clean install renders A, B, C and crab stills.

**Why:** the user wants the same quality in other chats.
**How to apply:** after a video changes the pipeline or lessons, rebuild with the builder (copy agents/docs/examples again, fix absolute paths, re-zip) so the package stays current. Related: [[memer-agent]], [[fresh-start-shorts-kit]].


---
## distance-fog-single-light

Every 3D scene gets two things:

1. **Distance fog.** Objects far from the character (far buildings, trees, hills, far crowd) fade into fog. Do it in the shader or with a mist/depth pass in post. Never use volumetric fog.
2. **One light source.** Each scene has a single motivated key light coming from one side: the sun in daytime, the moon at night when he is outside, and lamps, torches or street lights where those are the source. No lights from several directions. Only a weak sky fill for the shadows is allowed, so shadows fall one way and it looks realistic.

**Why:** On 2026-12-08 the user asked for fog on the further environment "but don't use volumetric fog", and for "only one light source... coming from a single side direction, like from the sun or the moon or the street lights... so it will look more realistic".

**How to apply:** The user asked for test sample frames first; roll it out to all scenes only after they approve the look. Extra rim or hair lights added earlier break this rule and have to go or be tied to the one source. Related: [[circle-toon-3d-style]], [[anime-fight-fx]], [[colour-grade-like-reference]], [[cinematic-camera-hero-visible]].


---
## fights-are-exchanges-slow-mo

Every strike must have a visible result: a block with sparks, a wound, a stagger, a throw-back or the kill. Never show a swing that does nothing. In a fight that is more than one blow, the enemy does not die on the first hit. Build an exchange:

1. Attack, and the enemy blocks it: the blades meet, sparks fly, there are impact frames and a clash shock.
2. Dodges.
3. A cut to the hand or arm.
4. A further wound.
5. The kill.

Key contacts go in slow motion: about 0.5–1 s of extra rendered in-betweens at 1/2–1/3 speed, then snap back to full speed. In leaps and flips the sword swings through a real cut arc (wind-up, cut, follow-through), never held stiff while the body moves.

**Why:** On 2026-12-07 the user watched the 240p Sun Breathing sample. The leaping head strike "does nothing", the flip "tries to kill but nothing happens", and the sword did not move with the jumps. The user then added this exchange structure as a standing rule.

**How to apply:** Use this in every fight shot list and animation. Use a one-blow kill only when the script says one blow, such as Kojiro: "Musashi strikes once". Even then, give the lead-up a dodge or clash. This is also in RULEBOOK.md under Musashi 3D fights. Related: [[cinematic-fights-strong-hook]], [[anime-fight-fx]], [[movement-quality-in-betweens]].


---
## fixes-as-frames-not-videos

When the user asks for changes, show the fix as **still frames**. Send only the changed moments: a few key frames, or a small sheet of the before and after. Do not re-render, re-assemble or send a video for each fix. The full video is made only once, after every part is fixed and approved.

**Why:** On 2026-12-08 the user asked for thunder and Arima fixes and said they only wanted "the frames of you fixing it". I sent a re-animated thunder video instead. The user was angry: "You don't have to give me the actual video every single time... We will generate the whole video after everything is done and fixed."

**How to apply:** For any correction to an animated part, render and send stills of the corrected beats, such as the key poses of a chain or the hair in the charge. Don't animate, assemble or send an mp4 until the user asks for the video, or until all the fixes are approved. This also saves render time. Related: [[work-in-approval-steps]], [[always-send-full-quality]].


---
## freeze-captions-on-side

2026-12-09 (Musashi): "The caption should be on the side in a aesthetic way... in a side and properly fitted way" for the freeze monologues (camera freezes, sudden close-up, he talks).

**Why:** centred subtitles sat over his face and body in the close-ups.

**How to apply:** use output/full/side_caption.py. It places a stacked, left-aligned column in the free side beside the face, sized to fit that gap. It has a headband-red bar, a small MUSASHI tag, words popping in one by one with the newest in gold, and a soft shadow with no strip behind. The position is held steady per phrase, using the face box at the end of the phrase. Never put the text over the face. This replaces the centred freeze subtitles in [[freeze-captions-on-side]]'s predecessor note in freeze_lines.md.


---
## fresh-start-shorts-kit

On 2026-12-03 the user restarted the Historically-style work: "Forget everything ... restart everything" with a team of trained agents, in this order: Artist, Director, Choreographer, Editor, Writer, Critic.

The method the user set for every agent: (1) go on the internet and learn the real craft in full detail; (2) write 100 to 200 things to analyse and learn; (3) analyse 5 Historically YouTube Shorts against that list. Each agent's files live in `agents/<role>/` in the project, with a definition in `.claude/agents/historically-<role>.md`.

Decisions the user made the same day:
- Artist test frames were shown; the user said the artist "is a bit still weak" and put it on hold: train all the other agents first, then come back to the artist (hair, hands, cloth, font were the open weak points).
- No test frames are needed for the other agents; train them straight through without stopping for approval between them.
- User corrections to the character: no border where the arm meets the body, arms shorter, no dark outline round the white hands, more cloth detail. These are recorded in `agents/artist/ARTIST.md`.

Progress: by the end of 2026-12-03 all six agents were trained and registered (Director, Choreographer, Editor, Writer, Critic done without test frames; the Critic has a measuring tool at `agents/critic/kit/fingerprint.py`). Next in the user's order is going back to the Artist's weak points. No video has been made with the new team yet.

Open points waiting on the user (my list, not decisions): reference has music and no end card while the user's rules say voice only and an end card; the reference caption font is unidentified (downloading Montserrat needs the user's yes); a phone screenshot would settle the Shorts safe zone.

**Why:** earlier results were not close enough to the reference; the user wants each role to have real craft knowledge before producing.

**How to apply:** do not load the old `unlearn-history-video` skill, `RULEBOOK.md`, the old engine, or treat `shorts_kit/` as approved. This overrides [[never-replace-approved-look]], [[approved-look-minos-scene]] and [[rulebook-keep-updated]] (the rule files to keep updated are now `agents/<role>/<ROLE>.md`). Working habits still hold: [[work-in-approval-steps]] for actual videos, [[vertical-reels-format]], [[script-as-single-block]].


---
## gags-fresh-and-critic-teaches

On 2026-12-04 the user said: (1) the Artist's new joke kit must not be used in every video; gags must come from each video's own script and story, and new story-specific things are added each time. (2) The Critic must know every craft better than the Director, Artist, Choreographer and Writer, including the jokes, and teach them early, at the visual script stage, what will look good and bad.

**Why:** a reused kit makes every video look the same; late criticism costs a re-render.

**How to apply:** gags planned per story, new props each video, `agents/director/gag_log.md` read before planning so nothing repeats. Critic's two reviews per video: Review 1 at pre-production (script + visual script + shot list, teaching with better options), Review 2 on the rough reel. Critic's knowledge file: `agents/critic/04-master-judge.md`. See [[critic-one-or-two-reviews]].


---
## historically-staging-big-characters

The Historically look is not only the character design: it is the staging. Characters are huge (chest or waist up, cut by the bottom edge, heads in the top half, filling most of the width), two or three overlapping with one big in front, the set behind them, muted warm colours with one accent, a strong back or rim light and a soft vignette, plus game-style gag pop-ins. The Dead Life samples (2026-12-05) showed small full-length people standing in rooms with bright colours, and the user rejected them: "does not match the style of Historically... look at the openings, how the characters are shown, cinematic aura".

**Why:** the user compares every frame with the reference channel's openings.
**How to apply:** before drawing sample frames, look at the reference openings (video/dead_life/style_notes_openings.md, ref_openings_*.jpg) and stage medium close-ups. Use full-length wides only for a reason (a silhouette, a crowd). Related: [[cinematic-fights-strong-hook]], [[camera-angles-with-reasons]].


---
## humour-raw-and-devices

The user wants the videos funny (asked on 2026-11-30 for the 300 Spartans video): "raw funny", from real odd facts and today's references found by searching, "not like making up random jokes". Visually: a chat-app ("Discord type") screen "only when it is needed", freeze frames, attitude poses, and held shots where something still moves (the user pointed at a smoking pose in a reference short).

Update, 2026-11-30: the user rejected the chat screen in the finished Spartans video ("as I said, only when necessary. In this one, it looks shit ... show the actual kings"). Chat screens are off unless the user asks for one in that video; show the characters themselves saying the lines. Same message: armies must be real drawn soldiers, never dots, and pose changes must be smooth (10 eased in-betweens), not snapping or 4-step.

**Why:** the user sent four more reference shorts and asked for a 100-point study of what makes them funny before any frames were made.

**How to apply:** read `07-humour-study-100-points.md` and the "Humour" section of RULEBOOK.md before writing or staging. Keep devices rare (one chat screen, one or two freezes per video) and tied to what the words say. Search the web for real references when writing a funny script. Related: [[script-as-single-block]], [[movement-quality-in-betweens]], [[reference-shorts-120-mistakes]].


---
## impact-guards-weapons-props

Never show a king or ruler alone: put armed guards round him, and carry the idea into other scenes with weapons, crowds and props (user, 2026-11-28, about the bronze bull video: "show his guards to bring more impact, take this idea as an inspiration and use this in other scenes, weapons or something like that").

Correction the same day: "don't overdo it", and in other scenes he did not mean the same guards again but other elements. So: two guards at most and only in a few shots; elsewhere add one or two small fitting details per place (tools on a wall, birds, a ship).

**Why:** the tyrant standing alone on his throne looked weak; extras and weapons show power.

**How to apply:** in every story, when a powerful character is introduced or gives an order, add guards or followers who act on the beat; give crowds and fighters things to hold. See "Impact" in RULEBOOK.md. Related: [[spoken-lines-subtitles-and-world-building]].


---
## india-news-page-cinematic-style

The user is choosing a video style for an India news page modelled on @indiainlast24hr (started 2026-12-03). It must look cinematic and never AI-made or cartoonish: real photos, real satellite imagery, real screenshots only.

Rejected: the page's own headline-card-over-footage look, and the paper styles (newspaper print, evidence board, dossier, poster, old TV, railway board) — "not just a newspaper and camera moving".

Six cinematic sample frames (dark documentary, satellite flyover, photo as 3D scene, grey 3D reconstruction, movie trailer, screen close-up) are in `news-style-samples/frames` in the project, with scripts and photo credits beside them. The user then chose to MIX all six in one video with 3D transitions (dive, card flip, push-through, whip, pull-back) and especially liked real photos placed in front of / inside 3D scenes. Everything is written in `news-style-samples/RULEBOOK.md` — read it first and keep it updated; the builder is `news-style-samples/scripts/video.py`.

**Why:** the user wants the page to stand apart from typical news reels and from AI-looking content.
**How to apply:** start from those samples and the user's pick; follow [[work-in-approval-steps]] and [[vertical-reels-format]]; no generated images of real people.

Update 2026-12-05: when the user asks for N new styles, every style must come from web research with a source (they caught invented lists), the sheet must show only the new ones (mixing in old looks made them angry), and every shot needs its own photo (they rejected reused pictures). 100 researched styles are in news-style-samples/STYLES_100_RESEARCH.md, and RULEBOOK section 17 records the user's picks.
Update 2026-12-05 (later): the user rejected the 100 because they were one look (a dark photo with a caption) with a filter, lens or chart added. To this user, a "new style" means a whole different world for the full screen (phone screen, flight-tracker app, cricket scorecard, spreadsheet, neon street, museum case and so on), each with its own layout, fonts and colours. The sheet of 20 worlds is frames/WORLDS_20.jpg, and RULEBOOK section 18 has the details.

2026-12-05: 3D samples must use real downloaded models (Sketchfab jets, signed in via the browser pane) and Poly Haven HDRI sky/asphalt, not hand-built shapes. See RULEBOOK section 20.


---
## longer-video-means-more-shots

When a short test is approved and a longer version is asked for, build new scenes with new pictures at the same speed; never stretch or slow the existing shots.

**Why:** on 2026-12-03 the 15-second news sample was the 5-second cut with holds stretched, and the user rejected it at once ("you have only slowed the video... I need new frame scenes every single second").

**How to apply:** for [[india-news-page-cinematic-style]] and other fast-cut styles, plan about one shot per second cut to the voice-over, gather enough real photos for that many shots, and keep rotating through the styles.

Update 2026-12-03: one shot per second was then called "way too fast... looks random". The working pace is about 2 seconds per shot, cut on spoken phrases, and the same visual style must not repeat within roughly 15 seconds (a 26-style library is in news-style-samples/RULEBOOK.md). 3D model shots must have real motion (the plane rolls, brakes, stops).


---
## memer-agent

On 2026-12-09 the user asked for a new agent called **Memer**. Its training: everything about memes. That covers the basics and formats, the memes that are current now, how memes are added into videos (sounds, zooms, freezes, overlays) and how people say things sarcastically online. The user's words: "do not compromise on anything".

Setup: research goes in `agents/memer/research/01..04`, the guide in `agents/memer/MEMER.md`, and the agent definition in `.claude/agents/memer.md`, which then joins the Historically team.

**Why:** the videos need more humour. The Director's humour catalogue measured 13.6 gags a minute in the reference against about 10 in ours.
**How to apply:** for every new video, Memer supplies the meme, sound and sarcastic-line ideas. It follows the user's rules: no jokes that mock real victims, gore allowed, no generated music, and meme images and clips redrawn in our own style rather than pasted. Related: [[humour-raw-and-devices]], [[gags-fresh-and-critic-teaches]].


---
## memes-acted-by-characters

On 2026-12-09 the user saw Memer's 10 overlay devices on army frames ("+1000 AURA", CAP stamp, freeze label, error box and so on). They loved them ("this is awesome... we will keep it") but said that is not enough. They want the characters themselves to become the meme: new drawings in the meme pose (refuse/approve, side-eye, smug sip, sigma walk, blank stare to camera), with motion that matches the meme's timing, and new things created from each video's story.

**Why:** a meme pasted on as text reads as an add-on. The joke lands when the character performs it inside the scene.

**How to apply:**
- For every meme beat, plan first the character performance: a new pose drawing for that camera, with eased motion and holds.
- Use the text, stamp and UI device only as a garnish.
- Big pose changes are cut to newly drawn poses, per [[big-changes-are-new-drawings]]. Motion follows [[movement-quality-in-betweens]].
- The meme is redrawn as our own characters, never traced.

Related: [[memer-agent]], [[redraw-character-per-angle]].


---
## movement-quality-in-betweens

Movement must not be two drawings with a jump. Every action travels through in-betweens, has a wind-up and a settle, uses the whole body, keeps props in the hand, and makes real contact (user, 2026-11-29).

Repeated on 2026-12-04 for the new agent team's Mithridates rough cut: "the motion of the characters is way too weird", "unnecessary sudden movement at the end", "the motion is not smooth". The Choreographer had copied the reference channel's 1-4 frame pose swaps plus 10% squash pops; the user rejects that even though the reference does it.

**Why:** a frame strip showed the whole body jumping from one pose to the next in one frame (f308 to f310 in shot 3) with a size pop on top.

**How to apply:** every pose change is a real in-between move of about 8-14 frames with ease in and out, arms travelling on arcs around the shoulder; no squash/stretch size pops, no camera shake; a change of stance (sit to stand) is eased, not cut. Look at every action at 30 fps strips before a full render. This user rule overrides the reference measurements in `agents/choreographer/`.


Update 2026-12-04: in-betweens are for small moves only (hands, walks, breathing). Big changes of pose or state are a cut to a newly drawn picture. See [[big-changes-are-new-drawings]].

**Update 2026-12-04:** a small, scene-driven camera shake is wanted on gunfire and similar impacts ('a little bit... according to the scene... not too much'): 3-6 px per shot, decaying within a few frames. Shake that is not driven by the scene is still out.

**Update 2026-12-05 (overrides the in-between rule above):** the user judged the Emu War motion 'shit' (rubbery tweened hands and arms, telegram piles teleporting). Gemini watched the reference in motion and found that pose, hand and expression changes are 1-2 frame swaps to new drawings, held on twos or threes, with a small overshoot and settle. Only the camera, sliding layers and pop-ins move smoothly. The rules are in agents/REFERENCE_MOTION_RULES.md. Gemini watches every rough cut with tools/viewer/gemini_view.py (key in tools/viewer/.gemini_key; use gemini-flash-latest on API v1beta).


---
## musashi-3d-exact-look

On 2026-12-06 the user asked to make the Musashi Short "everything 3D".

1. I built new cel-shaded Blender characters from scratch (`build/blender3d/lib3d.py`). The user stopped it: "That video is like shit".
2. The user then asked for the exact 2D textures in 3D. I made layered 2.5D shot 1 (`video/musashi/build3d/`). The user did not like that either.
3. The user then pointed to Circle Toon History (YouTube Short jbZZgdrbH64 and the channel's top videos) and said to make it "according to this". This is the current direction: [[circle-toon-3d-style]].

**Why:** the user judges 3D by a named reference channel. My own invented looks failed twice.

**How to apply:** for Musashi 3D, use the Circle Toon kit in `build/blender_ct/`. Do not reuse `lib3d.py` characters or the layered cards. Show sample frames beside a reference frame before building the whole video.


---
## musashi-final-1080p-45fps

2026-12-09 evening: after Vagon failed (about $20-30 spent), the user said to build the whole video here on this PC, "in 720p, proper animated motion of the whole full video". Final = 720x1280 vertical. Frame rate stays 45 fps (the user only changed the resolution).

Earlier the same day the target was 1080x1920 at 45 fps; that is replaced.

**Why:** the local PC (AMD integrated GPU) cannot do 1080p in reasonable time, and the cloud attempt failed.

**How to apply:** every final render and export of the Musashi video uses 720x1280 at 45 fps, toon2 look, full samples. Nothing else is lowered without asking ([[never-compromise-quality]]).


---
## musashi-sfx-picks

Approved on 2026-12-08 (files are in assets/sfx_real/, sources in SOURCES.md, listening reels in previews/):
- Sword swings, clashes, cuts, wood break (door kick = door slam + branch break + wood hit layered), fire whooshes, thunder (lightning crack mixed with eagle screech), impacts: all approved as downloaded.
- Water slash: the splash files were rejected ("sounds like rocks thrown in water"). Use the water_swing wave whooshes (the W1 reel from about 2 s in, not the magic swoosh at the start) and W3 (sea-crash rush cut like a swing plus a blade whoosh).
- Charge-up scream: a deep-voice scream and joined free yells were rejected. The user wanted Goku's own voice; I declined that as a copyright risk. The approved scream is generated on ElevenLabs in the user's Chrome: scream_generated/G1_anime_powerup_take1.wav (anime power-up, young male voice rising into "HAAAAH!").
- The short male yells (scream/ folder) go in quietly under his attacks.

**Why:** The user listened to every option. **How to apply:** Use exactly these in the sample and final mixes. For any new voice-like sound, generate an original or ask the user to record it; never rip anime clips. Related: [[real-sfx-and-flowing-chains]], [[no-generated-music]].


---
## musashi-vagon-plan

2026-12-09: the user tried the Vagon cloud PC with the handover pack (C:\Claude\musashi_vagon_pack.zip + VAGON_HANDOFF.md) and gave up after $20-30: "That fucker will not make it... we have to make it here in my PC."

**Why:** the cloud session could not build the animation.

**How to apply:** never suggest Vagon or another cloud PC again for this video. Build and render everything locally through run_locked.sh. VAGON_HANDOFF.md is still a useful status table of the parts. Target: [[musashi-final-1080p-45fps]] (now 720p 45 fps).


---
## narrator-only-scripts

Write every video script for one narrator voice, no speaker labels. Characters may speak short lines read by the same narrator ("she said, tie this to the door"), but only when a single character is telling someone something important. That character gets proper mouth movement for the line; all other mouths stay closed.

**Why:** On 2026-11-27 the user said their voice generator cannot change voice mid-script and rejected a five-speaker script. Later the same day, after the full court scene, they asked that characters also speak, in the narrator's voice, at important solo moments with mouth movement as in the reference.

**How to apply:** Mostly narration; two or three spoken lines a minute, each introduced with "said" so listeners know who talks. Related: [[script-as-single-block]], [[rulebook-keep-updated]].


---
## never-compromise-quality

Render time does not matter. Never reduce quality without the user's explicit OK. That covers:
- samples
- resolution or upscaling
- frame interpolation or holds used to save frames
- texture limits
- simplified effects or fewer characters

Choose the setting that gives the best result. If a hard technical limit (a crash, GPU memory) forces a change, tell the user and ask instead of applying it quietly.

**Why:** on 2026-12-09 I said a faster render setting could be offered for the 1080p 45 fps Musashi video. The user replied angrily: "I don't care how much time it takes... without asking me, don't compromise on quality or any single thing... You just have to be the best."

**How to apply:** Give render-time estimates only as information about the schedule, never as a reason to cut quality. Don't offer "cheaper" options. Related: [[musashi-final-1080p-45fps]], [[always-send-full-quality]].


---
## never-replace-approved-look

Never replace the approved character or the film lighting with a new design or a new drawing system. Add what is missing (fingers, eyes, elbows, movement) onto the existing character, inside the same engine and lighting, and show it side by side with the current one first.

**Why:** on 2026-11-29, after the user said "yes, redesign", I wrote a new flat-colour character rig (`build/char2.py`). The user saw the draft sheet and was furious: "the previous one was 1,000 times better", "you just downgraded it to zero". The approved look is what they value most.

**How to apply:** treat `build/character.py` plus `cine()` lighting as the base that must survive every change; "redesign" from this user means improve, not restart. Do not leave unreviewed drafts in `output/samples`; the user can open that folder. See [[approved-look-minos-scene]].


---
## news-generated-reporter-style-approved

User loved GEN_REPORTER_10s.mp4 (news-style-samples/frames/) on 2026-12-06: "you made it extremely good... let's save this style".

The style: Canva create-video (guide "generic", engine seedance, 9:16) makes a fictional reporter speaking Hinglish on camera at the scene, cut with generated moving scenes (people really move, image-to-video feel, like @indiainlast24hr). Then scripts/gen_overlay10.py adds popping 3D words (Impact, red/yellow, glow), red dashed circle drawing on, red label tags, counting numbers, word-by-word punchline, white flash on cuts; original audio kept. Shots ~3 s.

**Why:** matches how the reference page actually moves its pictures; earlier dark-cinematic and pure-3D samples were not what the user wanted.
**How to apply:** use this for India news reels; reporter and crowd fictional, never resembling real politicians; real victims/accused never generated; facts sourced; 720p for real videos (480p is soft). Details in RULEBOOK.md section 22. Supersedes the look parts of [[india-news-page-cinematic-style]].


---
## news-hook-headline-first

News/explainer scripts open with the shock headline: the death toll and how many victims first ("37 log mar gaye... sirf ek daaru ki wajah se. Aur 350 log hospital mein."), then "Toh aaiye bataate hain, <place> mein aakhir hua kya.", then the cause and details.

**Why:** 9 Dec 2026 the user was angry twice: a scene-setting opening ("Do December ki raat, Odisha ke Balasore mein...") is not a hook; they want clickbait numbers first, like a news anchor.

**How to apply:** first line = biggest number + what happened, second = how many more victims, third = "aaiye bataate hain...", then the cause. No dates/place descriptions before the numbers. Related: [[vox-style-project]], [[script-as-single-block]].


---
## no-generated-music

On 2026-12-01 the user said of the frog video's music: "Remove that music ... I think that sounds shit."

**Why:** The code-generated music tracks sound bad to the user.

**How to apply:** Deliver videos with the narration only. Add music only if the user asks for it, and get a short sample approved first. See [[rulebook-keep-updated]].


---
## no-grain-no-cut-figures

On 2026-12-04, after the Emu War rough cut, the user said: (1) many scenes cut characters unnecessarily — the rabbits at the start, and the hands holding/signing/writing on paper were cut off at the frame edge; fix those. (2) The grain over the video does not look good; the picture should be smooth, everything smoother. (3) Fix the lighting, colour grading and highlights by looking at Historically again.

**Why:** cut-off figures and hands look like mistakes, not framing; grain makes the clean flat-cartoon look dirty compared with the reference.

**How to apply:** no grain/noise layer in scenelib.finish or the grade; a hand or arm entering a shot must read as belonging to a person (sleeve and forearm, or the person in frame), animals and characters fully inside the frame unless the cut is a deliberate close-up; Critic checks edge cuts on every shot. Lighting/highlights matched to the reference by measurement. Refines [[colour-grade-like-reference]].

Also (same day): when a gun fires, show the firing: muzzle flash, sparks, smoke, flying cases and a small recoil, kept local to the muzzle (no full-screen flash, no shake).
Correction (same day): the user rejected the flash limit and asked for gore. Muzzle flashes are big and light the scene, and cartoon blood is allowed on hits. See [[deaths-shown-as-bodies]].


---
## pause-voice-for-fast-shots

When the shots would change extremely fast (2-3 shots in one second), stretch the timeline instead: pause the voice between phrases, show the picture, then let the voice continue. The voice recording's rhythm is not fixed. No shot shorter than about 0.8 s. Asked by the user on 2026-12-06 (mouse_jar).

**Why:** the user felt the fast runs (e.g. "wear it / say it / start it / chase it" in Dead Life, 0.7-0.9 s shots) were too quick to read.
**How to apply:** the Director writes voice_pauses.md ("after word N, add X frames"); the Editor inserts the silences at word gaps with short fades and re-issues the timings. Related: [[longer-video-means-more-shots]].


---
## real-sfx-and-flowing-chains

From the user on 2026-12-08, after watching the 240p thunder and Sun samples:

- **Chained cuts:** in a multi-kill run he arrives at the next man already halfway through the cut, swings through and dashes on at once. Never stop, let the camera settle, then cut.
- **Charging up:** an updraft from below lifts the hair, ponytail, headband tails and sleeves. They should be messy and moving every frame.
- **Sound:** synthesized SFX are "way too basic". Use real recorded, downloaded SFX for swords, clashes and breaking wood. Each breathing style gets its own sound:
  - fire breathing: a fire whoosh or roar on the fast swings;
  - thunder: lightning mixed with an eagle or hawk screech, the way anime and movies do it;
  - water: water slashes and splashes.
- **Order:** sound comes only after the frames are fixed.
- **Old scenes:** when the rules or the design change, update the older scenes too (Arima, sixty duels).

**Why:** the samples felt slow between kills, flat during the charge, and cheap in sound.

**How to apply:** use this in every fight animation and sound pass. It is also in RULEBOOK.md under the Musashi 3D fights rules. Related: [[fights-are-exchanges-slow-mo]], [[no-generated-music]].

Added 2026-12-08: **Sword path continues across cuts in every fight.** Each cut starts where the previous one ended. For example, after a low-to-high cut the next one starts high and goes on in a new direction. The blade never jumps to another side between shots. The first kill of a chain gets a slight slow motion, with extra in-betweens in the middle of the swing.

Added 2026-12-08: when he charges up, the ground breaks into a round crater dug into the earth, with radial cracks, debris and camera shake, growing through the charge. Thunder kills are flash-step dashes, not runs. He streaks through the victim, cuts as he passes and lands beyond him. A little running between dashes is fine. Ask the user whether everything is good before making the full video.


---
## recorded-motion-not-invented

Body movement comes from recorded motion (Mixamo-rig clips, CMU BVH mocap) retargeted with `build/blender/mocap_lib.py`; fingers come from the approved hand-pose library; I only assemble clips, cameras, lighting and props.

**Why:** On 2026-12-01 the user said code-made movement "bends weirdly" and is never accurate, and asked for a test with real motion (Marathon runner test, `build/blender/marathon_test.blend`).

**How to apply:** For any Blender character video, pick clips by action from the CMU index or Mixamo, retarget, lay them on NLA tracks. Details and gotchas in RULEBOOK.md "Blender motion pipeline". See [[rulebook-keep-updated]], [[movement-quality-in-betweens]].


---
## redraw-character-per-angle

On 2026-12-07, after the butterfly_cockroach video, the user said the main mistake is making one simple character design and reusing it in every scene, only moving the arm. When the camera angle changes (high to low), the team just tilts or keystones the same flat drawing, so it "looks shit" and "looks like a cutout photo". What they want: draw the same character differently for every frame, angle and shot: a new drawing built for that camera, with real foreshortening, overlap and construction. Study the references for how Historically does it.

**Why:** a flat 2D rig warped with persp() or pitch does not read as a camera angle. It reads as a paper cutout, which kills the cinematic look they asked for.

**How to apply:**
- Every shot's characters are drawn for that shot's camera: low, high, profile, back, over-the-shoulder, close-up.
- Low angle: the chin underside, a short neck, a large near hand or foot, the body tapering up.
- High angle: the top of the head big, the shoulders seen from above, the legs short, the floor behind.
- Turnaround sheets and the kit are a design guide only, not the picture.
- No keystone, persp() or pitch hacks as the angle.
- Check the references first, then send sample frames to the user before the full build.

**Update 2026-12-07 (army):** the user approved the per-camera method in agents/artist/kit/angles.py, which draws each shot as a small 3D scene with the camera placed where it really is. Their words: "this is better", and the extreme close-up with the eyes under the hat brim "was good". The worm's-eye low shot and the heroic low three-quarter shot were too small and too front-on, so frame them chest-up and three-quarter as Historically does. They want more sample frames before the build.
Later that day: shot 8 "awesome, I love it". This is the bar: waist-up, three-quarter turn, one hand raised gripping the kukri, brim over the eyes, dawn sky. Points to fix:
- Shot 1 redone as a chest-up barrel was "worse than before".
- Kills and close-ups (the blast, Simo) should be more dynamic.
- A straight top-down view of a body looks bad; use a high three-quarter angle and find a reference for it.
- No seam lines on clean costume legs.
- Next round: Leonidas, whose body was a flat bronze pear, was "shit... not looking 3D". Shot 1 was "still the same as the first one". So bodies need real volume: separate shoulder masses, overlapping limbs, armour and folds wrapping round the form, form shadow plus rim plus cast shadows. A redo must be a new cinematic idea, not the same composition again. The user also wants a still of every shot before animation.
- Round 3 (2026-12-07): "nothing like the references: no depth, no aura, no smoothness, no lighting". Wanted: every scene's character drawn for that scene, not a generic character forced in. The gap is in how light and depth are rendered: depth planes with blur and haze, glow, soft painted gradients, rim light. Prove the look on one or two shots first.
- APPROVED 2026-12-07: the look-study shots 18 and 13 in video/army/work/lookdev/ ("now this is better, I love it, use this type of style in all of it"). This is the house look from now on:
  - kit: agents/artist/kit/depthlight.py, study in agents/artist/research/historically_depth_light_study.md
  - heavy near-neutral ink, muted colour with haze in the distance
  - light source behind the hero, with glow
  - soft gradient shading over a crisp core shadow
  - each character drawn for its scene
- Close-ups need detailed eyes: coloured iris (blue for Simo), ring, pupil, highlight.

Related: [[camera-angles-with-reasons]], [[historically-staging-big-characters]], [[vary-angles-views-poses]], [[never-replace-approved-look]] (keep the look and the design; only the drawing per angle changes).


---
## reference-shorts-120-mistakes

On 2026-11-29 the user rejected the converted vertical bull samples ("a lot of scenes are cut", "I don't need these cutout scenes and that fake blur", no proper hand holding the hammer) and sent four reference shorts to study. The 120 faults found are in `05-mistakes-vs-reference-shorts.md` in the project, summarised in RULEBOOK.md under "Reference study 2".

**Why:** the user wants our videos to reach that level: composed for 9:16, fluid pose changes, hands with fingers, creative devices (modern references, question marks, labels).

**How to apply:** read that file before designing shots; compose natively for 9:16, never convert a wide shot; see [[vertical-reels-format]] and [[movement-quality-in-betweens]].


---
## render-checker-every-30-min

While a full video renders, check it every 30 minutes: errors, stuck parts, missing or black or frozen frames, and look at frames for missed actions (user, 2026-11-29, asked for this as a skill).

**Why:** renders are long; the user wants problems caught during the render, not after.

**How to apply:** use the project skill `render-checker` (`build/render_check.py`); report each check to the user in a few lines. Do not start other heavy renders at the same time.


---
## research-order-list-then-analyse

For a style study the order is fixed: (1) study the user's base videos, (2) write the 100-200 point analysis list, (3) use that list to analyse many videos across the internet - YouTube long-form, Shorts, Instagram, TikTok, Pinterest, every source - scoring each against the list, (4) merge findings, (5) only then make frames.

**Why:** on 9 Dec 2026 I made v3 frames while the list was still being written and called the research complete; the user was angry - the list is the tool for the wide analysis, and the research is not complete until that analysis is done.

**How to apply:** never call research "complete" or start frames before the list-driven wide analysis is finished. Say plainly what stage we are at. Related: [[vox-style-project]], [[work-in-approval-steps]].


---
## round-ball-hands

The user kept disliking the fingered hands ("the problem is still in the arms, where his fingers are"). They compared pointy one-outline gloves (A) with round ball hands (B) on the same three frames and chose B for the Dead Life video: no fingers, a ball on a small cuff, and held props sink into the ball with a contact shadow. It is switchable in the kit with HAND_STYLE (agents/artist/kit/musashi.py).

**Why:** the fingers looked wrong to the user in every earlier version; the ball hands are clean at phone size.
**How to apply:** use HAND_STYLE B for Dead Life. For the next video, ask once whether to keep ball hands; never go back to fingered hands without asking. Related: [[historically-staging-big-characters]].

Also for 3D (2026-12-06): the user asked again for round ball hands with no fingers in the Circle Toon Blender characters (`ball_hand` in build/blender_ct/ct_char.py).


---
## rulebook-keep-updated

The project folder `C:\Claude\heyhistorically style  yt  video` has a `RULEBOOK.md`. Read it before doing any work there. Every time anything is created or updated (a rule learned, a design change approved, a mistake made), write it into the rule book in the same turn: rules in the matching section, mistakes in the "Mistakes made" table with the rule that prevents a repeat, and a line in the change log.

**Why:** On 2026-11-27 the user asked for a rule book holding every improvement and every mistake "so you never repeat it again", and asked that it be saved to memory. They had corrected the same kinds of errors several times (character proportions, shoulders, jumping ahead to build).

**How to apply:** Start each session on this project by reading RULEBOOK.md, then `04-character-bible.md` if the work touches characters. Before ending any turn that changed the style, a character, a scene or the process, update the rule book. Related: [[work-in-approval-steps]], [[script-as-single-block]], [[narrator-only-scripts]].


---
## samples-as-frames-not-video

On 2026-12-09 the user said, about Memer's acted-meme samples: "don't render the whole video... I just need the frames to check, not the video. It takes a lot of time."

**Why:** rendering video is slow. The user judges look and pose from frames.

**How to apply:**
- Sample and test stages deliver key frames (full size), labelled contact sheets and frame-step sheets for motion.
- No mp4 clips and no full renders until the user approves and asks for the video.
- The finished video is still sent as one full-quality file, see [[always-send-full-quality]].

Related: [[work-in-approval-steps]].


---
## script-as-single-block

Every script ends with a spoken follow line as its last line: "Follow Unlearn History for more stories like this." (the user asked for it on 2026-11-30.)

Give voice scripts as a single block the user can copy once and paste into their voice generator. Do not split it into per-line or per-speaker code blocks, and do not add file names or stage directions inside it.

**Why:** On 2026-11-27 the user rejected a script delivered as seven separate labelled blocks ("not in parts, give me in a single way"). They generate the voice themselves and send back one audio file.

**How to apply:** One fenced text block, lines separated by blank lines. Put any notes about speakers outside the block. Related: [[work-in-approval-steps]].


---
## spoken-lines-subtitles-and-world-building

Two standing preferences for the Historically-style videos:

1. When a character speaks a line (in the narrator's voice, see [[narrator-only-scripts]]), the mouth must visibly move the whole time, and the line must appear as text beside the speaker (word by word, in quotes) so it reads as the character talking to the other one. Narration itself gets no text.
2. Establishing / world-building shots must be cinematic and complex: layered depth, a light source in the sky, a detailed many-part structure, a real camera move. A single flat building is not enough.

**Why:** On 2026-11-28 the user called the maze video "awesome" but asked for exactly these fixes: better world building at the start ("more cinematic, more complex, the palace and everything"), mouth movement while the character speaks "like in the sample videos", and "subtitles above him or somewhere".

**How to apply:** Rules and code names are in RULEBOOK.md ([[rulebook-keep-updated]]): `build_world()`, `mouth()`, `subtitle()` in `build/maze_scene.py`. Check a frame of each subtitle so it never covers a mouth, hand or prop.


---
## toon2-shading-approved

On 2026-12-09 the user saw the six-scene toontest sheet (output/new_parts/toontest/sheet.jpg). It compares fog1 on top with toon2 below. The user said "I think this is all good. Now we can just create the whole video."

`--look toon2` is built in build/blender_ct/ct_toon.py. On the characters only, it adds:
- a hard two-tone band with cast shadows
- a shadow tint for each scene
- the Genshin-style face rule
- a rim light from the one light
- outlines that scale with camera distance
- a hair band highlight and a stepped blade look

The research behind it is in build/blender_ct/ref/toon_shading_study.md.

Weak points that were known at approval and still open:
- Musashi's face renders grey in B (sixty low) and D (thunder charge, backlit by the moon).
- C night cloth is a bit warm.

**How to apply:** Render the full video with toon2. Fix the grey faces when they appear (keep the faces bright). Related: [[distance-fog-single-light]], [[circle-toon-3d-style]].


---
## unlearn-history-end-card

The channel is called Unlearn History. Every video in this project ends with a card: the user's picture (`build/assets/unlearn_host.png`) in a gold-ringed circle, with the text "Follow Unlearn History for more stories like this".

**Why:** the user asked for this on 2026-11-28 for the Athena video and supplied the picture.
On 2026-12-01 the user said the frog video is for their other page, "Unlearn". That page's card reads "Follow Unlearn for more stories like this" and uses `build/assets/unlearn_host2.jpg` (the photo in a suit). Ask which page each video is for.

On 2026-12-03 (new agent team) the user supplied a new host photo for the Unlearn History follow card: `assets/unlearn_host_cta.jpg` in the project (blue background, looking at a phone). The user also asked for the call to action to be spoken in the script: the last line is "Follow Unlearn History for more stories like this."

On 2026-12-05 (Musashi video) the user changed the card to read just "UNLEARN" (not "Unlearn History") and gave a new photo: suit and tie on a blue ground, saved as `assets/unlearn_host_suit.jpg` (scenelib.HOST_PHOTO). The line "FOLLOW FOR MORE STORIES LIKE THIS" stays under it. Use this for the team's videos from now on unless told otherwise. The spoken last line may still say "Unlearn History"; check it against the card.

**How to apply:** for the new team use the 2026-12-03 photo and spoken line (rules in `agents/writer/WRITER.md`, `agents/editor/EDITOR.md`, `agents/director/DIRECTOR.md`). Older note: use the card code in `build/athena_scene.py` (the `card` shot) for new videos; see [[rulebook-keep-updated]].


---
## vary-angles-views-poses

Repeat offence, 2026-11-30 (Spartans video): I staged a whole video front-on because helmets and crowns crashed the other views, and started rendering; the user stopped it angrily and pointed at the rule book. A view that crashes is a bug to fix, never a reason to go front-on. Before any render, count the views down the shot list (front must be the minority) and send check sheets for approval first.

Do not stage every shot with characters facing the camera. Mix three-quarter, profile and back views, over-the-shoulder shots, low and high camera angles and tilted frames, and change the character's pose whenever the narration gives a new action.

**Why:** on 2026-11-28 the user said the missing thing in the videos so far was that every character was shown from the front, while the reference changes angle and pose constantly.
**How to apply:** the view system lives in `build/bull_samples.py` (`view=`, `persp=`, `roll`). Details are in RULEBOOK.md, section "Angles, views and poses"; see [[rulebook-keep-updated]].


---
## vertical-reels-format

The user wants the Unlearn History videos in 9:16 (1080x1920) for Instagram Reels and YouTube Shorts, not wide.

**Why:** On 2026-11-29 the user rejected a wide video converted to tall ("cutout scenes", "fake blur", characters cut at the edges). The version that was then built and delivered draws every set taller (real sky, ceiling, floor), shows the main character whole, and puts every spoken word on screen in heavy capitals.

**How to apply:** Run scene files with `--v`. Never pad or blur a wide picture to fill the height; sets must be drawn past the wide frame (see "Tall 9:16 sets" in RULEBOOK.md). Check every shot's still for anything cut by the left or right edge. Correct the caption words by hand before rendering. Related: [[reference-shorts-120-mistakes]], [[never-replace-approved-look]], [[render-checker-every-30-min]].


---
## vox-style-project

On 2026-12-09 the user said to forget the earlier news-reel work in that chat and start a new style: "mostly Vox style" documentary edits. References (3 Pinterest pins): a vertical Jensen Huang documentary edit (serif title, small captions, desaturated grade, highlighted clipping, red label pill, halftone, talking head), a glowing satellite map animation, an old-newspaper collage with torn photo edges and focus-pull transitions. Breakdown in vox-style/00-references.md.

They asked for a separate Researcher agent that learns over time: .claude/agents/researcher.md + agents/researcher/RESEARCHER.md (rule book) + agents/researcher/LESSONS.md (appended after every job). New agent types only load in a new session; until then run general-purpose agents told to read those files.

Goal: find hundreds of similar videos, analyse them, and write 200-300 things to analyse to reach that quality (vox-style/).

**Why:** the user wants "the best of it" and a reusable research capability.
**How to apply:** use the Researcher for any research; keep LESSONS.md growing. FRESH START: build the Vox style ONLY from the vox-style/ research files - never reuse earlier kits (voxkit/documentary-template-2, roundup.py), looks or rules from other styles. Related: [[work-in-approval-steps]], [[rulebook-keep-updated]].


---
## work-in-approval-steps

When the user asks for a new video scene, do only the stage they asked for and stop: first the script, then their corrections, then a sample frame when they ask for one, and only then the full build.

**Why:** On 2026-11-27 the user asked for a new scene with lots of character interaction; I wrote the script, built the whole scene and started the full render without showing the script. They were angry: they had wanted only the script first and had many corrections to give before any building.

**How to apply:** Treat "let's make a scene" as a request for the script. Give the script as one copy-paste block (see [[script-as-single-block]]), then end the turn. Do not generate voices, build assets or render until the user says to. My interpretation: this applies to this user's video projects generally, not just this scene.


---
## world-first-movement-later

On 2026-12-06 the user said: work only on the textured world and the characters' textured clothing for now. Do not
build movement or animation until they say how the movement will go.

They also asked for:
- character design exactly as in the Circle Toon reference videos, but keeping round ball hands (confirmed again the
  same day);
- shapes first, then textures (blockout, then the texture pass);
- 2-3 research agents in parallel to go faster.

**Why:** the user wants the look settled before any motion work.

**How to apply:** no animation or mocap steps until the user describes the movement. Show textured stills.
Related: [[circle-toon-3d-style]], [[round-ball-hands]].
