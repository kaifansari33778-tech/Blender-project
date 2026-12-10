# 03 - Memes in video: the editing, timing, sounds and visual devices

Researcher, 9 Dec 2026. For the new **Memer** agent (flat cartoon "Historically" look, drawn in code, 1080x1920, 60 fps, the user's own narration).

**Question.** How do top creators put meme edits *into* narrated videos (zooms, freezes, cut-ins, image effects, faces, on-screen text, fake UI, sounds), how long does each last, where does it land against the words, how many per minute, and how do we make each one in code?

**Done looks like.** A catalogue of 80+ devices with look, sound, beat, length and a code recipe; 12+ real videos studied frame by frame with insert timelines and density numbers; timing rules in frames; a numbered build list; gaps; source log.

**Tags.** SEEN = I looked at the frames or measured the signal myself. READ = a source says so (number in the source log). INFERRED = my conclusion; the evidence is named.

**The big limit, said first.** I cannot hear. Every statement about sound in the studied videos comes from the signal (spectrum, level, onsets, the left-minus-right "side" channel that removes a centred voice), not from listening. I can say *where* a sound event is and *what shape* it has (low boom with a long tail, broadband whoosh, beat grid). I cannot say *which* meme sound it is. All self-made sound recipes in this file are untested by ear: the user must listen before any of them is used.

---

## 1. Short answer

1. **Two families, and only one fits us.** (SEEN) The "classy" family (Historically, History Matters, OverSimplified, Sam O'Nella, Study with Figaro, Flat Out True) puts a *drawn* joke on a *word*: one at a time, held 1 to 5 s, after a short breath in the voice. The "brainrot edit" family (Scorpo, TUfRolxx, DazZleHistory) has no narration at all: music only, a caption bar for the whole video, a new meme image on every beat (one change every 0.94 to 1.7 s, 47 to 81 picture changes a minute). Our channel is narrated history, so the classy family is the model. Brainrot devices are useful only as single, rare stings inside it.
2. **In Historically the meme edit rides on the cut.** (SEEN, measured on 10 local Shorts, 176 catalogued gags) 64 % of gags start on a hard cut, 22 % on a fast scale move (snap zoom or pull-back), 43 % on a sound onset in the side channel (a whoosh, pop or hit that is not the voice). 84 % have at least one of the three.
3. **The joke lands after a breath.** (SEEN) The gap in the voice before the word that starts a gag has a median of **0.56 s**; 57 % of gags start after a gap longer than 0.5 s, against 17 % of all word gaps. Bigger asides in long-form get 1.2 to 2.2 s of silence first (Sam O'Nella 1.25 s, OverSimplified 1.81 s, Study with Figaro 2.17 s).
4. **Frame accuracy.** (SEEN) Hard cuts land a median **+1.4 frames** after the nearest word onset; fast scale moves **+2.4 frames**; side-channel sound onsets at cuts **0 frames**. So: picture and sound on the first frame of the stressed word, give or take 3 frames.
5. **Edit-level devices are few; drawn gags are many.** (SEEN) Historically: about 13.6 drawn gags a minute (Director's catalogue), but only about 8.6 fast scale moves a minute, 5 held freezes in 777 s, and a continuous quiet music bed (sub-bass ~11 dB under the voice band). The memes are mostly *in the drawing*, not in the edit.
6. **Opening move.** (SEEN) 8 of 10 Historically Shorts open with a pull-back settle: frame 0 is 11 to 31 % too close and settles out in 3 to 27 frames. One (4JTpX2wPYu4) shows a different cover-like frame for about 0.1 s first.
7. **Sound rights.** (READ) Content ID claims are automatic, and a claimed Short longer than one minute is blocked. Ours run 70 to 95 s. Most classic meme sounds belong to someone (film, TV, label, game, Microsoft; the Taco Bell bong is even a registered sound trademark). **Rule: never paste original meme audio into our Shorts; make look-alike stings ourselves or use cleared libraries.**
8. **House rules that bind Memer.** (READ, project files) The default soundtrack is voice only; sound effects only when the user asks, music only after an approved sample. No brands, no copied characters, no jokes on real victims (gore and dark humour are allowed). So Memer's first job is the *picture* side of each device; the sound side is a menu to offer the user.

---

## 2. The meme-edit device catalogue (92 devices)

How to read the table: **Len** is in seconds and in frames at 60 fps. "M" in the Tag column = the length was measured by me in a studied video; otherwise the length is a starting value (INFERRED) to be tuned on our footage. **Code** names our tools: skia (drawing), numpy (pixel maths), cv2 (blur, warps, JPEG damage), ffmpeg (audio synthesis and mixing). Shared helpers are in section 2.9.

### 2.1 Zooms and camera moves

| # | Device | Looks / sounds like | Beat it serves | Len | Code | Tag |
|---|---|---|---|---|---|---|
| 1 | Snap zoom (punch-in) | Frame jumps 8 to 15 % closer in a few frames, ease-out, no blur; often with a pop or thud | Stressed word, a reveal word ("neither", "poison") | 3-10 f in, then hold; median 7 f, median size 11 % | `cam_scale(t)=1+A*ease_out_back(u)`, anchor on the face; skia `canvas.scale(s,s)` about the anchor | M (Historically, 111 events) |
| 2 | Crash zoom on a face | 2x to 3x push into the eyes in 4-8 f with motion blur on the first 2-3 f; low boom or whoosh-hit | Shock, a character realising | 4-8 f push, hold 0.6-1.2 s | as 1 but A=1.0-2.0, radial blur (2.9 `zoom_blur`) on frames 1-3 | INFERRED; nearest SEEN: Flat Out True crash into the "COME WORK WITH ME" scroll, ~0.5 s |
| 3 | Zoom + vine boom | Hard 2-step punch-in on a deadpan face, boom on the first frame, desaturate slightly | Absurd fact said deadpan; "the Rock eyebrow" beat | punch 1-2 f, hold ~1.0-1.3 s (the boom tail is 1.255 s) | 1 with A=0.25, no ease (cut-zoom); boom from 2.8 `boom()` | READ: boom file 1.255 s [R3]; pairing with eyebrow raise [R57] |
| 4 | Triple punch-in | Three snap zooms in a row, each closer, one per word ("no. no. NO.") | Escalating disbelief | 3 x 6-10 f | 1 repeated with A=0.12, 0.25, 0.5 | INFERRED |
| 5 | Pull-back reveal (crash zoom out) | Close-up pulls back fast to show the thing is tiny/huge/absurd | Scale gag: "the empire was ... one island" | 6 f, -45 % scale | `cam_scale` from 1.8 to 1.0, ease_out_expo | M (BteeqtodOng 40.2 s, -44.7 % in 6 f) |
| 6 | Opening punch-out settle | Frame 0 starts too close and settles out | First frame of the video | 3-27 f, -11 to -31 % | `cam_scale` 1.2->1.0, ease_out_cubic | M (8 of 10 Historically Shorts) |
| 7 | Whip-blur transition + whoosh | Picture smears sideways/vertically for 1-3 frames into the next scene; broadband whoosh | Sentence start that changes place or topic ("But...") | blur ~0.1-0.25 s (6-15 f) | translate +/- 1.5 frame widths with directional blur (cv2 `filter2D` line kernel), cut at mid-blur | M (vEt2gMQmBJo 40.0 s; xD4pNo3VbSI 60.5 s; DazZleHistory 0.24 s between portraits) |
| 8 | Zoom-blur push into a "format" scene | Radial blur rush into a quiz show / game screen | Entering a modern-format joke | ~0.2 s | 2.9 `zoom_blur` strength rising then falling around the cut | M (G-4NtKNZYtw 3.38 s into the quiz board) |
| 9 | Dutch tilt snap | Frame rotates 5-10 degrees in 3-4 f; captions stay level | Trouble beat, betrayal, "uh oh" | 3-4 f in, hold the shot, next shot level | skia `canvas.rotate(deg)` about centre, overscan 6 % | READ (RULEBOOK camera section) |
| 10 | Impact shake | 4-8 px jolts decaying over 6-12 f | A hit, a door slam, a dropped weight | 6-12 f | `offset = A*exp(-k*f)*noise(f)` (2.9 `shake`), A=18 px at 1080 wide | INFERRED (our detector over-fired on pans; see gaps) |
| 11 | Rumble shake | Small continuous 2-4 px shake under a long low sound | Earthquake, stampede, "the army arrives" | 1-3 s | `shake` with A=3, no decay; low rumble 2.8 `rumble()` | INFERRED; low rumble SEEN in signal at xD4pNo3VbSI 8.75 s (vat reveal) |
| 12 | Slow-mo push + choir | Everything slows (pose held, particles slow), slow push-in, light rays, choir "aaah" | Mock-epic arrival ("you employ: the taster") | 1.5-3 s | slow `cam_scale` 1.0->1.08, god rays (skia gradient wedges), pad from 2.8 `choir()` | INFERRED; spotlight hero reveal SEEN in IQSpWEA1BL4 20.4 s (catalogue) |
| 13 | Iris-out on a face | Black circle closes on the character's face, holds, then cut | End of a bit, "and that was the end of him" | close 12-18 f, hold 0.3-0.5 s | skia path: full rect minus circle, radius eased to 0 | INFERRED |
| 14 | Split-screen reaction | Frame splits top/bottom: event above, reacting face below | Someone reacts to news | 1.5-3 s | two surfaces composited, 6 px divider | INFERRED |

### 2.2 Freeze frames and time tricks

| # | Device | Looks / sounds like | Beat | Len | Code | Tag |
|---|---|---|---|---|---|---|
| 15 | Freeze + record scratch ("yep, that's me") | Action stops mid-motion; scratch; a label or arrow names the character; narrator: "you're probably wondering how I got here" | Cold open on the climax, then rewind | freeze 2-4 s | hold frame N; slight desaturation; 2.8 `scratch()`; label pop (2.9 `pop_in`) | READ origin [R18]; INFERRED len |
| 16 | Freeze + red circle / arrow | Frame freezes; a hand-drawn red circle draws itself round a detail; arrow points; sometimes zooms in | "Notice something?" detail; hidden joke in the background | circle draw 8-12 f, hold 1-2 s | skia stroke path, `PathMeasure.getSegment(0, L*u)`; colour #E3242B, 10-14 px, slight wobble | INFERRED |
| 17 | "To be continued" sepia freeze | Freeze just before disaster, sepia tint, arrow box "TO BE CONTINUED", guitar riff | Right before an obvious fail | 1.5-2.5 s | numpy sepia matrix (2.9); arrow box drawn in skia; slide in 10 f | READ origin [R26]; riff not usable (label-owned) |
| 18 | Grey-out freeze for the narrator's correction | Picture stops and goes grey (sometimes tilts) while the narrator corrects himself | "Okay, maybe not everywhere" | 1.1-1.7 s | hold frame; luma mix to 85 % grey over 4-6 f | M (G-4NtKNZYtw 32.5-34.2 s; xD4pNo3VbSI 65-72 s tilt+grey, catalogue) |
| 19 | Freeze + stamp word | Picture greys, a rubber stamp slams "MYTH" / "FAKE" / "DENIED" with a thud | Debunk, refusal | ~1.1 s | stamp scale 1.6->1.0 in 4 f, rotate -8 deg, ink texture via noise mask | M (4JTpX2wPYu4 11.2-12.3 s, catalogue) |
| 20 | Rewind | VHS rewind: picture plays backwards fast, scan lines, "<<" | Undoing a claim, "let's go back" | 0.5-1.0 s | reverse frame order at 4x; horizontal line jitter via numpy roll per row band | INFERRED |
| 21 | Time card | Full-screen card, hand lettering "3 HOURS LATER", narrator voice or silence | Time skip played for laughs | 1.0-1.5 s | flat colour card, our lettering; no copied SpongeBob card | READ origin [R25]; INFERRED len |
| 22 | Pause screen | Big "II" icon and dim layer, "PAUSED" | Narrator stops the story to explain | 1-2 s | dim 40 %, skia icon | INFERRED |
| 23 | Fast-forward | ">> x8" icon, pose cycles fast, clock hands spin | Boring waiting period | 0.8-1.5 s | play loop at 4-8x; icon | INFERRED |
| 24 | Held deadpan still | Total stillness (not even the camera) while the narrator keeps talking | Awkward fact | 0.5-0.65 s measured (longer ones exist) | hold the frame; nothing moves | M (freezes >=0.5 s: 2IoM5KZNTvQ 71.3 s 32 f; BteeqtodOng 69.2 s 39 f; Rt6JZNOGlwU 34.3 s 39 f; G-4NtKNZYtw 33.7 s 31 f) |

### 2.3 Reaction cut-ins, cards and silence

| # | Device | Looks / sounds like | Beat | Len | Code | Tag |
|---|---|---|---|---|---|---|
| 25 | Reaction image cut-in | Full-frame cut to a single reacting face (disgust, stare, cry), then back | After a gross or stupid fact | 0.6-1.2 s | a pre-drawn reaction face from our kit, full frame, 1-2 f pop-in | INFERRED; reaction faces are 40 of 176 Historically gags (READ, catalogue) |
| 26 | Reaction GIF loop | A 2-4 drawing loop (nodding, slow clap, blinking) cut in | Mock approval | 1-2 s, loop 6-8 f per drawing | cycle drawings at 8-10 fps on a 60 fps timeline | INFERRED |
| 27 | Sudden cut to black + silence | Picture cuts to black and the sound drops out completely | Something too dark to show; "and he was never seen again" | 0.5-1.5 s | black frames; mute every track | M nearest: Flat Out True darkens to black on "cut out" in ~0.7 s (fade, not cut) |
| 28 | Black text card | Black frame, one short line in red or white | A stark number ("HALF A MILLION OF THEM") | ~0.55 s | black + centred text, 1-frame in | M (G-4NtKNZYtw 13.85-14.4 s, followed by a scene-change hit in the side channel) |
| 29 | Awkward silence + crickets | Narration stops, a character stares, crickets chirp | Nobody laughs, nobody answers | 1.5-2.5 s | hold pose, blink at 0.8 s; 2.8 `crickets()` | INFERRED |
| 30 | Cut to white void (aside) | Everything vanishes; one character on white, explaining | Narrator aside, side-note | 3-5 s | flat white, character + soft ground shadow | M (Sam O'Nella 103.2 s) |
| 31 | "???" card | Plain card filling with question marks | Nobody knows why; a nonsense decision | 1.1 s | marks pop in one per 4-6 f | M (History Matters, Elba Short 5.15-6.24 s) |
| 32 | Peek from the frame edge | A head rises from the bottom edge, looks at us, sinks | Someone is listening; awkward presence | 1.3 s | slide y over 10 f with ease_out_back | M (History Matters 21.8-23.1 s; catalogue background gags) |
| 33 | Hard cut to an outside "screenshot" after silence | Long silence, then a full-frame fake web page or document | Segue or reveal | held ~5 s | our drawn fake page (no real site, no brand) | M (OverSimplified Pig War: 1.81 s silence at 355.6 s, cut at 357.4 s to a fake cat website; this one opens a sponsor read) |
| 34 | Smash cut to aftermath | Plan stated confidently; hard cut to the ruined result, silence or a small sound | "What could go wrong?" | 1.5-3 s | cut, no transition | INFERRED |
| 35 | Black act card with logo | Short black card with the channel mark | Act break in long-form | ~0.5 s | black + small logo | M (Sam O'Nella 60.0-60.5 s) |

### 2.4 Image effects

| # | Device | Looks / sounds like | Beat | Len | Code | Tag |
|---|---|---|---|---|---|---|
| 36 | Shaky cam drift | Handheld wobble, 1-3 px, low frequency | Panic, chaos, "found footage" | 1-4 s | sum of two sines per axis (0.7 Hz, 1.3 Hz) | INFERRED |
| 37 | Deep-fry / saturation blast | Over-saturated, over-sharpened, crushed JPEG blocks, lens flare on the eyes, bass boost | Peak absurdity, ironic "epic" | 0.5-1.5 s | 2.9 `deep_fry`: saturation x2.5, contrast x1.6, unsharp, JPEG q=8 twice | SEEN (DazZleHistory portraits are sharpened and fried for the whole video) |
| 38 | Bulge / pinch on a face | Face swells toward the lens | Smugness, stupidity | 8-12 f in, hold, 8 f out | cv2 `remap` with radial map r' = r*(1-k*exp(-r^2/s^2)) | INFERRED |
| 39 | RGB split hit | Red and cyan copies jump apart 6-12 px for 2-4 f | Glitch, shock, "error" | 2-4 f | shift R and B channels in numpy | INFERRED |
| 40 | Impact frame | 2-4 f of inverted or two-tone (black/white or black/red) silhouette | A blow, a reveal, a sting | 2-4 f | threshold luma; colourise; RULEBOOK impact frame styles | READ (RULEBOOK section on impact frames) |
| 41 | White flash | Frame goes white or yellow-white for a few frames | Explosion, drop, cut on a beat | 0.24 s (~14 f) | add white with alpha 1->0 | M (Scorpo "AXIS" Short 6.20-6.44 s) |
| 42 | Flash to grey | Bright flash, then a dim grey fade into a social screen | Opening a fake social post | ~0.5 s | luma lift then 60 % grey | M (TUfRolxx Short 0.81 s) |
| 43 | Slow-mo glow ("heavenly") | Soft glow, bloom, light rays, slight slow motion | Mock-holy moment | 1.5-3 s | gaussian blur of highlights added back (bloom) | INFERRED |
| 44 | Glowing eyes / eye glint | Eyes flash red or white with a star glint | Sigma stare, villain plan | 6-10 f flash | additive radial gradient on eye centres | INFERRED |
| 45 | Tunnel vignette | Edges crush to black, only the face remains | Focus, menace, realisation | 10-20 f in | radial alpha mask | INFERRED |
| 46 | Speed lines | Anime focus lines rushing to the centre | Shock, sudden realisation | 0.5-1.0 s | 60-120 thin wedges from the edge, re-randomised every 2 f | INFERRED; RULEBOOK anime FX |
| 47 | Censor pixels | Mosaic over the object | Gross, rude or forbidden thing | as long as the object is shown | downscale block 24 px, nearest-neighbour up | M (IQSpWEA1BL4 15.8-20.4 s, catalogue) |
| 48 | Art-style switch | The cartoon face suddenly drawn ugly-realistic, lightning behind | Horror realisation | ~2.0 s | a second, detailed face drawing swapped in | M (IQSpWEA1BL4 33.5-35.5 s, catalogue) |
| 49 | Sepia / old-film tint | Brown tint, dust specks, gate weave | Flashback, "back in my day" | 1-3 s | numpy sepia + sparse random specks | INFERRED (our rule: no grain on the main picture, so use only inside this device) |

### 2.5 Character faces and "edit" poses

| # | Device | Looks / sounds like | Beat | Len | Code | Tag |
|---|---|---|---|---|---|---|
| 50 | Sigma / phonk edit | Grey or deep-fried picture, slow push, cold stare, phonk bass, beat cuts | A ruthless historical move played as "cold" | a stretch of 4-8 s; cuts every 0.94 s in the studied edit | desaturate 70-100 %, contrast up, 2.9 `deep_fry` light; beat-grid cuts | M (DazZleHistory "Good leaders and Sigma leaders": cuts every 0.94 s, section switch at 7.54 s, sub-bass 11 dB above the voice band) |
| 51 | Cold walk loop ("Bateman walk") | Character walks toward camera, steady, headphones or not, not looking at anything | Leaving the scene after something terrible | 2-4 s | our walk cycle at 0.8x speed, slight low camera; never a copied film still | READ origin [R58]; INFERRED build |
| 52 | Eyebrow raise | One eyebrow rises in 4-6 f, slow push-in, boom | Suspicion, "excuse me?" | 1.0-1.5 s | brow control 0->1 with ease_out_back; device 3 | READ [R57] |
| 53 | Corner reaction cut-out | A small reacting character in a bottom corner, over the main picture | Running commentary on a list | whole section | composite a 30 % frame-height figure at a corner | M (DazZleHistory: pointing figure bottom-left for the whole 15.6 s) |
| 54 | Meme face paste | A flat meme face stuck on a soldier or crowd member | Mockery of a side, mass "derp" | 1-2 s | draw our own flat comic face layer over the head | M (Scorpo "SONviet" Short 4.94-6.58 s) |
| 55 | Thousand-yard stare | Face goes blank, colour drains, distant war sounds | Trauma flashback played dry | 1.5-2.5 s | desaturate, eyes to dots, slow push | INFERRED |
| 56 | Look to camera | Character turns and stares at us | Narrator aside, the ending | 1-3 s | head turn drawing swap | READ (catalogue: 7 of 10 videos, 0-2 per video) |
| 57 | Sweat drop / double take | Head snaps away and back; sweat drop appears | Caught out | ~1.1 s | 2 drawings + 6 f pop of a drop | M (4JTpX2wPYu4 3.7-4.8 s, catalogue) |
| 58 | Smug side-eye push | Eyes slide sideways, mouth smirk, slow push | "Sure, it was an accident" | 1-1.5 s | eye offset tween 8 f | INFERRED |

### 2.6 On-screen text, fake UI and formats

All UI must be our own generic design: no real logos, brand colours or fonts that identify a company (project rule).

| # | Device | Looks / sounds like | Beat | Len | Code | Tag |
|---|---|---|---|---|---|---|
| 59 | Subtitle contradicts narrator | Narrator says one thing; the caption, a sign, or small text says the truth | "He retired peacefully" / text: (he did not) | as long as the line | a second caption style (italic, smaller, grey) | INFERRED; catalogue: picture contradicts words 31 of 176 |
| 60 | Emphasis word pop | One caption word jumps to 1.3x, colour change | Key number, punch word | 8 f pop, hold to end of word | scale 0->1.3->1.0 (2.9 `pop_in`) | INFERRED |
| 61 | POV caption bar | White band on top with a black caption for the whole video | The whole Short is "POV: ..." | whole video | 22-25 % of height | M (Scorpo Shorts, both) |
| 62 | Fake comment overlay | A comment bubble with a made-up username slides up, like count ticks | The audience's obvious objection | 1.5-2.5 s | rounded rect, avatar circle, 2 lines max | INFERRED |
| 63 | Fake post + reply scroll | A post asking a question; replies scroll up | "Name a time when..." | 2-6 s scroll | list of cards scrolled with ease | M (TUfRolxx Short, scroll 7.5-13 s) |
| 64 | Chat screen | Messages pop in one by one with typing dots | A negotiation, an ultimatum | under 3 s | see RULEBOOK; OFF by default | READ (RULEBOOK: chat screen off unless the user asks) |
| 65 | Phone notification | Banner drops from the top: "Pope: we need to talk" | News arrives | 1.5-2 s, drop 10 f | rounded banner, shadow, our app icon | INFERRED |
| 66 | System error dialog | Grey dialog, "Critical error: army not found", OK button pressed | A plan failing | 1-2 s | generic window (not Windows); error chime from 2.8 `error_chime()` | INFERRED |
| 67 | Achievement unlocked | Toast slides in bottom-centre with a trophy icon | A dumb "achievement" | 2 s | slide 12 f, hold, slide out | INFERRED |
| 68 | Health bar / damage numbers | A bar over a head drains; "-50" floats up | A hit, starvation, losing morale | 1-2 s | bar width tween; number rises 40 px, fades | READ (catalogue: hunger bar, critical hit) |
| 69 | Level up / XP bar | XP bar fills, "LEVEL UP!" burst, arpeggio | Promotion, new title | 1.5 s | burst star polygon, gold text | INFERRED |
| 70 | Aura counter (+1000 / -500 aura) | Number flies up with a sparkle (or drops in red) | A cold move (+) or an embarrassing one (-) | ~1 s | text rise + fade; sparkle particles | INFERRED (slang current in 2024-26 Shorts; no measured example) |
| 71 | Mission passed / game banner | Big banner "MISSION PASSED +RESPECT" | A success played like a game | 1.5-2.5 s | banner slide + glow | READ (catalogue game UI 17 of 176) |
| 72 | Quiz show board | Answer slots fill; host buzzer | "Which country has the most...?" | 3-7 s | board grid; slots pop per answer | M (G-4NtKNZYtw 0-7 s, catalogue) |
| 73 | Kill feed | Top-right lines "X eliminated Y" | Deaths of soldiers in a battle (not civilians) | 1-3 s, line every 0.3-0.5 s | text rows slide in | READ (catalogue, beer Short) |
| 74 | Loading bar | "Thinking..." bar crawls, freezes at 99 % | Slow realisation | 1.5-2 s | rect fill tween | INFERRED |
| 75 | Running rank HUD | A small rank or score sits in a corner across many shots | A career climb | whole section | persistent overlay layer | READ (catalogue, Pope Short 72 s HUD) |
| 76 | "Directed by" end credits | Freeze, credits roll up on black: "Directed by [the villain]" | Ending on a fail | 3-5 s | our own credit card; never the real name or the real tune | READ origin [R21]; INFERRED build |
| 77 | Two-panel expectation / reality | Split frame: the plan vs the result | A plan that failed | 2-3 s | two panels with labels | READ (Director research 04, 2.22) |
| 78 | Prize cheque / certificate | Giant cheque or award with a joke line | A total, an honour | 2-4 s | rect, signature scribble | M (G-4NtKNZYtw 7.1-13.8 s, catalogue) |
| 79 | Countryball / map character reaction | Countries as round faces reacting | Diplomacy, wars | 3-6 s per item | our flat round faces with flag fills | M (Polandball Official "Shortest Wars": 5 sections of 3-6 s, 9.8M views) |

### 2.7 Audio devices (picture side always drawn; sound only with the user's yes)

| # | Device | Looks / sounds like | Beat | Len | Code | Tag |
|---|---|---|---|---|---|---|
| 80 | Bass-boost drop | Music cuts out for 2-6 f, then a distorted sub-heavy hit; picture deep-fries or flashes | The biggest absurd beat | drop 0.1 s, hit 0.5-1 s | silence gap + 2.8 `boom()` through `acrusher`/overdrive; picture device 37 or 41 | READ origin [R27]; INFERRED build |
| 81 | Punchline sting | A short sound on the punch word (pop, thud, slide whistle, boing) | Any visual joke | 0.1-0.5 s | 2.8 recipes; peak on the joke frame | READ placement [R55] |
| 82 | Awkward-outro freeze | Freeze, small zoom, jaunty tuba/mandolin cue, credits | A cringe ending | 3-5 s | device 76 + an original cue (never "Frolic") | READ [R19, R20] |
| 83 | "Oh no" freeze | Freeze just before the fall, a sung "oh no" style sting | Right before an obvious fail | 1-2 s | freeze + original 3-note falling sting | READ [R22, R23]; INFERRED build |
| 84 | Roast stamp ("emotional damage" type) | A brutal line, then a stamp "EMOTIONAL DAMAGE" style word and a thud | A harsh insult or put-down in the story | ~1 s | stamp device 19; our own words; never the creator's voice clip | READ origin [R24] |
| 85 | Riser into reveal | Rising noise or tone for 1-2 s, ends on the reveal frame | Big reveal | 1-3 s | 2.8 `riser()`; end exactly on the cut | READ (Editor research, Table 2) |
| 86 | Music stop (record stop) | The music bed slows and stops; silence | "Wait, what?" | 0.3-0.6 s slow-down | `atempo`/`asetrate` ramp down then mute | INFERRED |
| 87 | Beat-grid cutting | Every picture change sits on a kick or every second kick | Montage, list, "edit" sections | cuts every 0.94-1.7 s | snap cut times to the music's beat list | M (DazZleHistory 0.94 s grid; Scorpo 1.2-1.7 s) |
| 88 | Section drop | A new section starts exactly on a music drop with a new caption | "Good leaders" -> "Sigma leaders" | instant | cut + new title on the drop frame | M (DazZleHistory 7.54 s) |
| 89 | Whoosh on a whip | Broadband swell peaking on the cut | Device 7 | 0.2-0.5 s, starts 6-12 f before the cut | Editor M25 whoosh (ffmpeg band-passed noise) | M (signal at vEt2gMQmBJo 40.0 s and xD4pNo3VbSI 60.5 s) |
| 90 | Low rumble under a big reveal | Low broadband rumble, 1 s or more | A giant object, a crowd, a wave | 1-2 s | 2.8 `rumble()` | M (signal at xD4pNo3VbSI 8.75 s) |
| 91 | "Inside his head" voice | Narrator line filtered thin (telephone EQ) or echoed | A thought, a whisper | the line | ffmpeg `highpass=400,lowpass=3000` or `aecho` | INFERRED |
| 92 | Ear-ring after a blast | Picture whites out, a high steady tone, sound muffled | After an explosion | 1-2 s | 3 kHz sine at -24 dB + low-pass the rest | INFERRED |

### 2.8 The meme sound library

Rights column: "owned" means a company or person holds the recording; using it risks a claim or a mute, and a claimed Short over 60 s is blocked [R50]. "Uses per video" is my cap (INFERRED from Epidemic's "one sound per joke" [R55], editors' "1-2 booms per video" [R2, weak], and that 176 gags in 777 s of Historically carried no identifiable repeated stinger in the signal). Self-made recipes are designs, not tested by ear.

| Sound | What it signals | Max uses per 70-95 s Short | Rights / Content ID | Royalty-free or self-made | Tag |
|---|---|---|---|---|---|
| Vine boom | Shock; deadpan fact; "the Rock eyebrow" beat | 1 (2 if 60 s apart) | Not free-licensed; Remotion says "probably fine" but takes no responsibility [R3]; no documented claim found | Self-made: falling sine 85->45 Hz, 1.3 s decay, short hall (2.8 `boom`) | READ / INFERRED |
| Bruh | Disappointment | 1 | Voice clip of unclear owner [R5] | Record a new "bruh" (the narrator can) | READ / INFERRED |
| Metal pipe falling | Random ironic punch | 1 | Library file of unnamed owner; first used by Jixaw 2020 [R6] | Synth inharmonic clang + 3 bounces, or record a real pipe | READ / INFERRED |
| Taco Bell bong | Comic hit / cut-off | 0 as itself | **Registered US sound trademark** (single bell strike) [R8] | A generic low bell (2.8 `bell`), different pitch and timbre | READ |
| Windows XP error / shutdown | Something broke | 0 as itself | Microsoft system audio; no clear permission [R11] | Our own two-note chime (2.8 `error_chime`) | READ / INFERRED |
| Sad violin | Mock sympathy | 1 | Origin unclear [R12] | Our own short minor phrase (2.8 `sad_violin`) | INFERRED |
| Among Us sus / meeting | Suspicion, accusation | 0 as itself | Innersloth game audio; fan policy is non-commercial only [R13] | Own low brass stab + rising sting | READ / INFERRED |
| "Oh hell nah" | Refusal, outrage | 0 (voice of a real person) | Several clips with different owners [R15, R16] | Narrator says a dry "no." instead | READ |
| "Rizz" sound | Flirt success | 0 | No defined source found | Spring boing (pitch-bent sine) | INFERRED |
| "Fahhh" | Failure, near miss | 0 (a streamer's voice, viral Aug-Sept 2025) [R17] | Not free-licensed [R4] | Narrator exhale or a drawn "FAHH" caption only | READ |
| Record scratch | Freeze + "yep, that's me" | 1 | Generic sound; libraries carry it [R55] | Synth: noise through a band-pass swept 3 kHz->600 Hz->2 kHz in 0.35 s | READ / INFERRED |
| Curb theme ("Frolic") | Awkward ending | 0 | Copyrighted composition (Michelini, 1974); no claim documented but not cleared [R19] | Original tuba-mandolin cue | READ |
| "Oh no" (Capone) | Fail incoming | 0 | Label-owned with a 1964 sample [R22, R23] | Original falling 3-note sting | READ |
| "Emotional damage" | Roast | 0 | Creator's own skit voice [R24] | Drawn stamp word only | READ |
| To Be Continued (Roundabout) | Freeze before disaster | 0 | Label-owned rock song [R26] | Original 2-bar guitar riff, or silence | READ |
| Airhorn (MLG) | Ironic hype | 1 | Stock sound; no claims found [R28] | Synth: detuned saw stack ~440/466 Hz, three blasts | READ / INFERRED |
| Hitmarker | Ironic "pro" hit | 2 | Game audio (Activision) [R29] | 2-4 kHz click, 15 ms | INFERRED |
| Discord-type ping | Distraction | 1 | App sound [R31] | Two-tone soft sine blip | INFERRED |
| Phone message tone | Text arrives | 2 | App/OS sound; owner not checked | Three short marimba-like sines | INFERRED |
| Huh? cat | Confusion | 0 | User video [R32] | Narrator's own "huh?" | READ |
| Phonk tracks (Kordhell etc.) | Sigma, "lock in", aura | 0 | Label-released songs [R34]; phonk dominates brainrot Shorts (Tubefilter 2026) [R35] | An original phonk loop (cowbell + 808), only if the user wants music | READ / INFERRED |
| Law-and-Order "dun dun" | Dramatic reveal | 0 | NBC property [R36] | Two low piano hits, our pitches | READ / INFERRED |

**Newer sounds, 2024-2026 (READ, all [R37-R47]):** "fahhh" (viral Aug-Sept 2025), "6 7" (2025), "chicken jockey" (2025 film trailer line), "Tung Tung Tung Sahur" and "Tralalero Tralala" (Italian brainrot, 2025, AI voices), "Nothing beats a Jet2 holiday" (an airline advert, 2025), "erm what the sigma" (2024), the OIIAI spinning cat (2024), "goofy ahh" cartoon SFX mixes, Skibidi (2023), the "favourite cereal" lip trill (Aug 2026, weak source), "Wow, that's awesome!" AI voice (2023). **Every one of these is a real person's voice, a label song, a film line or an advert.** For us they are usable only as *ideas* (a dry drawn caption, a pose), never as audio. They also age in months (INFERRED from the dates), so Memer must check "is this still current?" before using any of them even as a reference.

### 2.9 Shared code helpers (for every device above)

All INFERRED designs written for our stack; Memer must test each on a 3 s sample.

```python
import numpy as np, cv2, skia
FPS = 60
def ease_out_back(u, s=1.70158): u -= 1; return u*u*((s+1)*u + s) + 1
def ease_out_expo(u): return 1 - 2**(-10*u) if u < 1 else 1
def pop_in(f, n=8):                       # scale for a word/icon pop: 0 -> 1.15 -> 1
    u = min(f/n, 1); return ease_out_back(u, 2.2)
def shake(f, A=18, k=0.35, seed=7):      # decaying jolt, pixels at 1080 wide
    r = np.random.default_rng(seed + f); return A*np.exp(-k*f)*r.uniform(-1, 1, 2)
def zoom_about(canvas, s, cx, cy):        # skia: scale the whole frame about a point
    canvas.translate(cx, cy); canvas.scale(s, s); canvas.translate(-cx, -cy)
def zoom_blur(img, strength, cx, cy, n=8): # radial blur: average n scaled copies
    acc = np.zeros_like(img, np.float32)
    for i in range(n):
        s = 1 + strength*i/n
        M = np.float32([[s, 0, cx*(1-s)], [0, s, cy*(1-s)]])
        acc += cv2.warpAffine(img, M, img.shape[1::-1], borderMode=cv2.BORDER_REFLECT)
    return (acc/n).astype(np.uint8)
def grey(img, amt=0.85):                   # grey-out freeze
    l = img[..., :3] @ np.array([0.299, 0.587, 0.114])
    out = img.astype(np.float32); out[..., :3] = out[..., :3]*(1-amt) + l[..., None]*amt
    return out.clip(0, 255).astype(np.uint8)
def sepia(img):
    m = np.array([[.393,.769,.189],[.349,.686,.168],[.272,.534,.131]])
    out = img.copy(); out[..., :3] = (img[..., :3] @ m.T).clip(0, 255); return out
def deep_fry(img, q=8):                    # saturation blast + crunch (BGR input)
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[..., 1] = (hsv[..., 1]*2.5).clip(0, 255); out = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
    out = cv2.convertScaleAbs(out, alpha=1.6, beta=-60)
    out = cv2.addWeighted(out, 1.8, cv2.GaussianBlur(out, (0, 0), 3), -0.8, 0)
    for _ in range(2): out = cv2.imdecode(cv2.imencode('.jpg', out, [cv2.IMWRITE_JPEG_QUALITY, q])[1], 1)
    return out
def rgb_split(img, d=10): out = img.copy(); out[..., 2] = np.roll(img[..., 2], d, 1); out[..., 0] = np.roll(img[..., 0], -d, 1); return out
def draw_circle_on(canvas, path, u, color=0xFFE3242B, w=12):   # red circle drawing itself
    pm = skia.PathMeasure(path, False); seg = skia.Path(); pm.getSegment(0, pm.getLength()*u, seg, True)
    canvas.drawPath(seg, skia.Paint(Color=color, Style=skia.Paint.kStroke_Style, StrokeWidth=w, AntiAlias=True, StrokeCap=skia.Paint.kRound_Cap))
```

**Self-made sounds (ffmpeg, no licence needed; never listened to by me):**

```bash
# boom (vine-boom-like): falling sine 85->45 Hz, 1.3 s decay, small echo
ffmpeg -f lavfi -i "aevalsrc='0.9*sin(2*PI*(45*t+40*(1-exp(-20*t))/20))*exp(-3*t)':s=48000:d=1.4" -af "aecho=0.8:0.6:50|90:0.35|0.25,lowpass=f=300,afade=t=out:st=1.2:d=0.2" boom.wav
# rumble: low noise, 1.5 s
ffmpeg -f lavfi -i "anoisesrc=color=brown:d=1.5:a=0.6" -af "lowpass=f=120,afade=t=in:d=0.3,afade=t=out:st=1.0:d=0.5" rumble.wav
# record scratch: band-passed noise with a fast pitch-like sweep (approximation)
ffmpeg -f lavfi -i "anoisesrc=d=0.35:a=0.7" -af "bandpass=f=1500:w=1.2,vibrato=f=9:d=1,afade=t=out:st=0.25:d=0.1" scratch.wav
# error chime (generic, two falling notes)
ffmpeg -f lavfi -i "aevalsrc='0.4*sin(2*PI*880*t)*exp(-6*t)*lt(t,0.18)+0.4*sin(2*PI*587*(t-0.18))*exp(-5*(t-0.18))*gte(t,0.18)':s=48000:d=0.8" error_chime.wav
# crickets: 4.5 kHz chirps gated at 25 Hz in two bursts
ffmpeg -f lavfi -i "aevalsrc='0.2*sin(2*PI*4500*t)*gt(sin(2*PI*25*t),0)*(lt(mod(t,0.9),0.25))':s=48000:d=2.5" crickets.wav
# low bell (not the Taco Bell pitch): inharmonic partials
ffmpeg -f lavfi -i "aevalsrc='(0.5*sin(2*PI*196*t)+0.3*sin(2*PI*196*2.76*t)+0.2*sin(2*PI*196*5.4*t))*exp(-2.2*t)':s=48000:d=2" bell.wav
# riser: noise band sweeping up over 1.5 s
ffmpeg -f lavfi -i "anoisesrc=d=1.5:a=0.5" -af "highpass=f=300,volume='t/1.5':eval=frame,afade=t=in:d=1.2" riser.wav
# whoosh: see agents/editor/research/03-sound-and-export.md M25
```

Mixing (READ, Editor research Table 2): stings 6 to 10 dB under voice peaks, short impacts may sit closer, never on top of a key word; 2-10 ms fade-in on every clip; normalise the full mix to -14 LUFS.

---

## 3. Studied examples

### 3.1 Method (what I actually did)

- **Historically, 10 local Shorts** (`reference/shorts/<id>/video.mp4`, 1080x1920, 60 fps, 777 s): the Director's catalogue already holds the 176 drawn gags with times. I did not repeat it. I measured the *edit layer* under those gags with new scripts in `agents/memer/research/work/`:
  - `analyse.py`: hard cuts, flashes, still runs (54x96 grey frames).
  - `camera.py` + `camsum.py`: per-frame camera scale/shift from optical flow (cv2), giving fast scale moves (snap zooms, pull-backs), freezes, and a shake detector (which over-fires on pans; not used for counts).
  - `sidefx.py`: sound onsets in the side channel (L-R), which strips the centred narrator and leaves music and stereo effects.
  - `probe.py`: one image per event with side and mid spectrograms plus 9 frames from -0.33 s to +1.0 s. I looked at 10 such events by eye (probe1-4.png).
  - `merge.py`: which catalogued gags start on a cut, a fast scale move or a side-channel sound (within 0.25 s).
  - Word timings: YouTube auto-captions already on disk (`video.en.json3`).
- **9 online videos** watched in the browser pane in two tabs of my own. Hidden-pane timers are throttled, so I drove capture from a Web Audio `ScriptProcessor` callback: while the video played (sound routed to a zero-gain node, so nothing was heard on the machine) it stored a thumbnail every 0.25-0.5 s and the spectrum every ~21 ms (bands: sub 30-110 Hz, voice 300-3000 Hz, high 5-11 kHz; mid and side levels). Nothing was downloaded. Some captures dropped early frames (noted per video). Words were **not** available for these (captions fetch returns empty in the pane), so the "line it hit" column is filled only where text is on screen.

### 3.2 Historically (classy, drawn): edit layer under the gags, all 10 Shorts

| Short | Len | Hard cuts | Fast scale moves | Freezes >= 0.5 s | Cuts with a side-channel sound onset | Long low "boom-like" onsets |
|---|---|---|---|---|---|---|
| How to be Pope (2IoM5KZNTvQ) | 80 s | 24 | 5 | 1 | 5 | 3 |
| Why risk a duel (4JTpX2wPYu4) | 72 s | 21 | 10 | 0 | 5 | 0 |
| Smallest empire (BteeqtodOng) | 88 s | 24 | 11 | 2 | 8 | 3 |
| 500K bunkers (G-4NtKNZYtw) | 48 s | 14 | 7 | 1 | 3 | 1 |
| Kings and poison (IQSpWEA1BL4) | 71 s | 26 | 14 | 0 | 3 | 1 |
| Weird US borders (Rt6JZNOGlwU) | 95 s | 16 | 13 | 1 | 6 | 3 |
| Paraguayan War (gnhlnzT18s8) | 84 s | 21 | 16 | 0 | 2 | 1 |
| French and potatoes (mvdD6aMkxyE) | 59 s | 23 | 8 | 0 | 6 | 1 |
| Siege of Suiyang (vEt2gMQmBJo) | 95 s | 27 | 8 | 0 | 9 | 6 |
| Beer tsunami (xD4pNo3VbSI) | 85 s | 30 | 19 | 0 | 4 | 5 |
| **All** | **777 s** | **226 (17.5/min)** | **111 (8.6/min)** | **5 (0.4/min)** | **51 (23 % of cuts)** | **24** |

All SEEN (measured). Caveats: "fast scale move" = any run of frames where the whole picture scales by more than 0.6 % per frame and by more than 5 % in total; it includes pop-in scale gags, not only camera zooms. "Boom-like" = side-channel sub-bass rise of 10 dB or more with a tail of 0.5 s or more; the probes showed these are mostly whooshes with low content on scene changes, **not** identifiable vine booms.

**What the probes showed (SEEN, `work/probe1-4.png`):**

| Time | Short | Picture | Signal | Line (auto-captions) |
|---|---|---|---|---|
| 13.85-14.4 | G-4NtKNZYtw | Black card, red text "HALF A MILLION OF THEM", then hard cut to a US/USSR flag scene | Broadband burst in the side channel at the new scene | "...of them. During the Cold War," |
| 3.28-3.5 | G-4NtKNZYtw | Zoom-blur rush into the quiz board (-28.7 % in 4 f) | Broadband whoosh, side channel | "you probably say..." |
| 40.0-40.3 | vEt2gMQmBJo | Horizontal whip-blur (2 blurred frames) to a new scene | Strong broadband whoosh, starts on the blur | "But those run out" |
| 60.5-60.9 | xD4pNo3VbSI | Crossed-out "STOP TRYING" sign holds, then whip-blur to the brewer | Whoosh starting just before the blur | "But, the craziest..." |
| 8.75 | xD4pNo3VbSI | Hard cut to a giant vat from below; word "GIGANTIC" | Whoosh + low rumble lasting more than 1 s | "had this gigantic..." |
| 40.2 | BteeqtodOng | Pull-back from a crowned close-up to a tiny king on a small island (-44.7 % in 6 f) | Low drone begins at the cut | "you're allowed to stay emperor" |
| 0.0-0.2 | Rt6JZNOGlwU | Frame 0 too close on Uncle Sam; settles out in 10 f | Music bed from frame 0 | "really weird borders" |
| 0.0-0.1 | 4JTpX2wPYu4 | A different, cover-like comic frame for ~0.1 s, then the first scene | - | "If you really..." |
| 22.8 | IQSpWEA1BL4 | Bowl slides through the scanner (a pan; my shake detector misfired here) | - | "Every meal..." |

**Gags vs edit layer (SEEN, `merge.py`, 176 gags):** 112 start on a hard cut (64 %), 38 on a fast scale move (22 %), 75 on a side-channel sound onset (43 %), 148 on at least one of these (84 %). Catalogue times are +/-0.5 s, so these shares are approximate.

**Timing against words (SEEN):** hard cut minus nearest word onset, median +1.4 f (IQR -1.4 to +3.8 f, n=226); fast scale move start, median +2.4 f (IQR -3.0 to +5.4, n=111); side-channel onset at a cut, median 0.0 f (IQR -2.4 to +3.0, n=51). Auto-caption word times have their own error of a few frames, so read these as "on the word", not as exact offsets.

**Breath before the gag (SEEN):** gap between the word that starts a gag and the word before it: median 0.56 s (n=167), 57 % longer than 0.5 s. All word gaps: median 0.28 s, 17 % longer than 0.5 s. Speaking rate 161-230 words a minute (median ~185).

**Sound balance (SEEN):** median sub-bass (30-110 Hz) minus voice band (300-3000 Hz): -7 to -14 dB across the 10 Shorts; highs (5-11 kHz) -18 to -23 dB. A music bed runs under the whole video (horizontal harmonic lines in every side spectrogram; no silent runs of 0.25 s found in the full mix).

**Two Historically timelines (gags from the Director's catalogue; the last three columns are my measurements):**

500K bunkers (G-4NtKNZYtw, 48 s): 12 gags, 15.0/min.

| Time | Hold | Line | Insert | Cut | Fast scale | Sound onset |
|---|---|---|---|---|---|---|
| 0.0-3.3 | 3.3 | "If you had to guess which country ... has the most bunkers" | Quiz host slams a buzzer; bunker domes pop over a map | - | yes (opening settle) | yes |
| 3.3-7.1 | 3.8 | "you'd probably say Russia or the US. But it's neither" | Quiz board fills; host face-palms on "neither" | yes | yes (zoom-blur in) | yes |
| 7.1-13.8 | 6.7 | "this tiny country ... half a million" | Giant prize cheque "500K BUNKERS" | yes | - | yes |
| 14.2-17.4 | 3.2 | "Albania's dictator, Enver Hoxha" | Anxious leader with name tag on a stick | - (black card before) | yes | yes |
| 17.4-21.0 | 3.6 | "everyone was going to invade him" | Screaming face; arrows from every side | yes | - | yes |
| 21.0-24.5 | 3.5 | "The Soviets, NATO, Yugoslavia" | Flags pop one per name | yes | - | - |
| 24.5-28.8 | 4.3 | "Put bunkers everywhere" | Strategy-game base | yes | - | - |
| 28.8-32.5 | 3.7 | "On beaches, in mountains, in cities" | Phone tourism ad | yes | - | yes |
| 32.5-34.2 | 1.7 | "next to people's homes. Okay, maybe not everywhere" | Bunker in a toilet; grey-out | yes | - | yes; freeze 33.68 s, 31 f |
| 34.2-38.4 | 4.2 | "the massive invasion ... never happened" | Teacher at a whiteboard "Nothing Ever happens" | yes | - | yes |
| 38.4-44.0 | 5.6 | "left with ... concrete mushrooms" | Host interviews a sad contestant | yes | - | - |
| 44.0-47.9 | 3.9 | "removing them is too expensive" | Game "REMOVE? $$$$" button, cursor backs off | - | yes (slow push) | - |

Kings and poison (IQSpWEA1BL4, 71 s): 21 gags, 17.8/min. Edit layer: 15 of 21 gags start on a cut, 6 on a fast scale move, 7 on a side-channel onset; 3 (+1 pick-up, RIP gravestone, the guards) on none, i.e. inside a continuing shot. Full rows: Director catalogue; merged rows in `work/merged.json`.

### 3.3 Online videos (9)

Times in seconds of the video. "Sound" is from the signal only.

**A. Scorpo, "AXIS Were Stupidmaxxing in WW2" (sQulC6sCq8o), 13.0 s, 360x640 served, 1.9M views. Brainrot meme edit.**
Audio: music only, no voice (no voice-band dominance; beat onsets every ~0.22-0.25 s, kicks ~0.72 s apart). Picture: white top band with "Axis powers be like: 'Let's go, in and out, 5 years adventure'" for the whole video; AI-rendered duck soldiers.

| Time | Device | Sound | Hold |
|---|---|---|---|
| 0.0 | POV caption bar (61), whole video | music from frame 0 | 13 s |
| 0.23, 1.43, 3.10, 4.78 | Beat cut to the next "country" duck (87) | on kicks | 1.2-1.7 s |
| 6.20-6.44 | White-yellow flash (41) into an explosion | big onset | 0.24 s |
| 7.87, 9.05, 10.71, 11.91 | Beat cuts | on kicks | 1.2-1.7 s |
Density: 12 picture changes in 13 s (55/min). Share on words: none (no words). SEEN.

**B. Scorpo, "SONviet Union" (qNh7UQM0610), 12.8 s, 8.2M views. Brainrot.**
"POV: Last thing Germany saw in 1945 before getting the Cold war Treatment" bar for the whole video; clips of animated war footage; meme faces pasted on soldiers (54) at 4.94-6.58 s; cuts at 0.48, 1.42, 2.12, 3.53, 4.94, 6.81, 7.99, 11.51 s; music only, kicks ~0.41 s apart; 4 long low onsets (0.07, 1.33, 4.30, 7.73 s). 10 changes in 12.8 s (47/min). SEEN.

**C. TUfRolxx, "Name a villain in history who was actually a Hero" (Ca9Mq4F-GYk), 13.4 s, 1M views. Fake social UI.**
0-0.8 fake post; 0.81 flash to grey (42); 1-7.3 post held with a "14K" reply count; 7.5-13.4 reply list scrolls (63). Music only; 6 long low onsets. 3 hard changes + 1 scroll. SEEN (early frames lost on the first pass; second pass complete).

**D. DazZleHistory, "'Good' leaders and 'Sigma leaders' edit" (zDnTv08a3G8), 15.6 s. Sigma/phonk edit.**
"GOOD LEADERS" section 0-7.5 s (modern politicians' photos), "SIGMA LEADERS" section from 7.54 s (historical conquerors' paintings, sharpened and fried). A pointing film-character cut-out sits bottom-left for the whole video (53). Each portrait enters with a ~0.24 s vertical motion-blur whip (7). Cuts every 0.94 s (21 changes in 15.6 s, 81/min including blur frames). Audio: sub-bass 11 dB **above** the voice band, highs almost absent (dark, bass-boosted track). SEEN. Note: the subject choice (praising conquerors as "sigma") is the format's point; for us the format is usable only as an ironic, clearly mocking sting.

**E. History Matters, "Why was Napoleon exiled to Elba?" (kzrLRExlvkc), 42.8 s, 2.3M views. Classy, drawn, deadpan.**
Mono narration (side channel -64 dB), almost no low end (sub 24 dB under the voice), short pauses 0.21-0.33 s. Cuts at 2.08, 5.15, 6.56, 7.82, 9.21, 11.48, 13.41, 16.5, 18.52, 23.43, 26.51, 30.9, 32.95, 34.28 s (~2-3 s shots).

| Time | Device | Hold |
|---|---|---|
| 5.15-6.24 | "???" card (31) | 1.1 s |
| 7.82-9.2 | Chalkboard "The reason why" (label) | 1.4 s |
| 13.41-15.5 | Character holds a "Love me" sign (label sign) | 2.1 s |
| 16.5-18.5 | "Exile him" sign in a council room | 2.0 s |
| 21.8-23.1 | Napoleon's head peeks up from the bottom edge of the map (32) | 1.3 s |
| 36.6-37.0 | Chalkboard "As such" | 0.4 s+ |
| 39.5-40.5 | Napoleon stares at camera, deadpan (56) | 1.0 s |
About 7 comic inserts in 43 s (~9.8/min), every one drawn, no zooms, no shakes, no meme sounds visible in the signal. SEEN (words not available).

**F. OverSimplified, "The Pig War" (QLq6GEiHqR8), 38:43, 40M views. Long-form, classy.** Window 300-400 s.
Shots are long: 300.5-322.8 (22 s, officers in a map room), 322.8-328.7 (map), 328.7-357.4 (28 s, farm with the pig). The jokes here come from voiced characters and acting, not edit devices. At 355.6 s the voice stops for **1.81 s**, then a hard cut (357.4 s) to a fake "Good Morning Kitten" website with a login pop-up: the segue into the sponsor read, which then uses real stock photos (368-374 s). Narration with a quiet bed (side 18 dB under mid). One edit-level insert in 57 s of story. SEEN (the 0-60 s window I first took was the sponsor/merch section and was dropped).

**G. Sam O'Nella Academy, "World War II's Unluckiest Ship" (zz0PYzzfixY), 6:51, 13.4M views. Long-form, crude drawings, deadpan.** Window 60-120 s.
60.0-60.5 black card with the channel logo (35); 60.5-71.7 one 11 s shot (stick figure and an old woman, tiny face changes); **1.25 s silence at 68.8 s**; 71.8-77.6 ship; 77.7-82.5 a map held on a blue field; 86-92 slow pan along ships; 103.2 cut to a white void with one stick figure (30). Mono. 2 edit-level inserts in 60 s. SEEN.

**H. Polandball Official, "Shortest Wars in History" (b-9gko2AtP0), 31.1 s, 9.8M views. Drawn list.**
Five wars, one countryball scene each (79): cuts at 3.22, 8.52, 14.54, 17.68, 22.59 s (3-6 s per item); title text plus a "13 days"-style counter on each; smug or angry ball faces. Mostly music; one 0.34 s quiet gap. 5 changes in 31 s (~10/min). SEEN.

**I. Study with Figaro, "He Lowered a Thousand Men Down His Wall" (K-17EP_nOUk), 60 s, 3.3M views. Classy, Historically-like.**
Mono narration, word captions; a **2.17 s silence at 7.89 s** before the straw-men reveal; night-wall scenes 5.2-17 s; cut-ins of soldiers with arrows 19.6-24 s; a comic figure-row at 23.6 s; red-lit general close-up 35.4 s. Capture missed the first 2.8 s. About 1 comic insert per 6-8 s. SEEN.

**J. Flat Out True, "He Invited You Over, Then Took Your Kneecaps" (Jg72cEfzfa0), 173.6 s (studied 0-61 s), 465K views. Classy-plus, 3D-rendered cartoon.**
Word-by-word captions. 3.86-4.80 s crash zoom into a scroll "COME WORK WITH ME" until it fills the frame (2) on "and he's invited you"; 7.66-8.36 s a board with two kneecap silhouettes on "he has your kneecaps"; 8.36-9.06 s darken to black on "cut out" (27). Pauses 0.21-0.87 s (median ~0.3 s). Mono. Busy edit: ~62 picture changes in 61 s by my detector (includes moves). SEEN.

### 3.4 Density, placement and hold, compared

| Family | Videos | Meme/comic inserts per minute | On words or on beats | Typical hold | Sound |
|---|---|---|---|---|---|
| Classy drawn (Historically) | 10 | 13.6 drawn gags/min (READ, catalogue); edit-level devices: 8.6 fast scale moves/min, 0.4 freezes/min (SEEN) | 82 % start on a stressed or key word (READ, catalogue); 57 % after a >0.5 s breath (SEEN) | 3.7 s median gag (READ); freeze 0.5-0.65 s; black card 0.55 s (SEEN) | Quiet music bed; whooshes and hits on scene changes; no identifiable meme stinger (SEEN, signal) |
| Classy long-form (OverSimplified, Sam O'Nella) | 2 | ~1-2 edit-level inserts per minute in the windows (SEEN) | After a 1.25-1.81 s silence (SEEN) | Shots 6-28 s; void/aside 3-5 s | Narration-led |
| Classy short (History Matters, Figaro, Flat Out True, Polandball) | 4 | ~8-10/min (History Matters, Polandball) (SEEN) | Signs and cards sit on the line they label | 1-2 s for cards, 3-6 s for list items | Mono voice, little low end |
| Brainrot edit (Scorpo x2, TUfRolxx, DazZleHistory) | 4 | Every shot is a meme: 47-81 picture changes/min (SEEN) | 0 % on words (no narration); cuts on the beat grid (0.94-1.7 s) | 0.94-1.7 s | Music only, often bass-boosted (+11 dB sub over voice band in the sigma edit) |

**Which suits us (INFERRED from the above and the house rules):** the classy family. Our product is narration; brainrot edits have none and run on the music grid, which our voice-only default does not have. Take from brainrot only single devices, used once, as a sting inside a narrated beat: the POV bar idea as an opening caption, one fake-post screen, one deep-fry or sigma flash on a ruler's ruthless move, beat-cut lists only if the user approves music.

---

## 4. Rules of timing

All numbers at 60 fps. M = measured above; I = inferred.

1. **Picture on the stressed word.** The meme picture (cut, zoom start, stamp, card) starts on the first frame of the stressed word's onset, window 0 to +3 frames. (M: medians +1.4 f for cuts, +2.4 f for zooms.) Never more than 6 frames late; never before the word unless it is a whip whose blur straddles the cut.
2. **Sound transient on the same frame.** Hits, booms, stamps and pops: the first transient on the picture frame (M: side-channel onsets at cuts, median 0 f; READ [R55]: line up the peak with the joke frame). Whooshes and risers start early so that their *peak* is on the cut: whoosh 6-12 f early, riser 1-3 s early (READ, Editor rules 189-190; M: the whoosh in vEt2gMQmBJo starts with the blur).
3. **Breath before.** Leave 0.5-0.7 s of no voice before a meme beat (M: median 0.56 s). For a big aside, a cut to black or an awkward-silence beat, 1.2-2.2 s (M: 1.25, 1.81, 2.17 s). Ask the Editor to cut these pauses into the narration (house rule: pause the voice for fast shots).
4. **Silence after.** A sound-led meme (boom, scratch, sting) needs the voice to stay off for at least its attack plus ~0.4 s (I); the vine-boom-type tail is 1.255 s long (READ [R3]), so duck it 10 dB when the voice comes back.
5. **Hold.** A drawn meme gag holds one beat: median 3.7 s, range 0.5-8.6 s (READ, catalogue). A pure edit device (freeze, black card, flash) holds 0.24-1.7 s (M). Text must stay at least as long as it takes to read it twice (I).
6. **How many.** (I, from the measured families) Drawn gags: 10-17 a minute is the reference range and is not "noise". Edit-level meme devices (zoom-stings, freezes, cards, fake UI, deep-fry, sound stings): **at most 4 a minute and never two within 3 s**; freezes 1-2 per video (RULEBOOK); each named sound at most once per video (a boom twice only if 60 s apart). Above about one edit device every 2 s the video reads as a brainrot edit (M: 47-81 changes/min in that family).
7. **First 10 s.** Open on a meme beat in frame 0 (M: pull-back settle in 8 of 10; READ, catalogue: 9 of 10 Historically Shorts have a gag at 0.0 s, the tenth at 2.5 s); 3-4 inserts before 10 s (READ, catalogue).
8. **Never on victims.** No meme edit (no sound sting, no zoom-boom, no game UI, no "+aura", no roast stamp) on: a real massacre, genocide, famine, disaster or plague victims; civilian deaths; real suffering of ordinary people; a named real victim. The joke may target the powerful, the plan, the absurd decision, the perpetrator's vanity. Gore is allowed where the story needs it, played straight. (READ: brief; DIRECTOR section 7 and its gore override; Historically itself puts gags on cannibalism lines in the Suiyang Short and we deliberately differ.) When a death line arrives, the meme layer goes quiet: plain picture, no sound sting, for the whole sentence.
9. **Do not explain the meme.** If the viewer needs a caption to recognise the format, drop it (READ, Director research 02 rule 110). Do not stack a meme on a line the narrator already jokes; one clown per moment (READ, catalogue point 1).

---

## 5. Build list for Memer (testable)

For one Short, after the Director's shot list is approved and the Editor has word timings (`words.json`).

1. **Read the house rules first** and write them at the top of `meme_plan.md`: voice only unless the user asked for sound; no brands or copied characters; no meme on victims. Test: the three lines are present.
2. **Mark the forbidden lines.** From the script, list every sentence about real victims or civilian deaths. Test: each has `MEME: none (victims)`.
3. **Find the candidate beats.** For every sentence, find the stressed word and the gap before it in `words.json`. Candidates are words after a gap of 0.4 s or more, or words the Director marked as punch. Test: a table of (time, word, gap) exists.
4. **Pick devices from section 2**, one per beat, matching the beat type (shock -> 2/3/28; correction -> 18; debunk -> 19; dumb decision -> 31/66/74; scale -> 5; aside -> 30; time skip -> 21; game-like progress -> 67-71). No device twice in a row; no device more than twice per video (stamps, pops excepted). Test: count per device in the plan.
5. **Check density.** Edit-level devices <= 4 per minute, none closer than 3 s, 1-2 freezes per video, 3-4 meme beats in the first 10 s, frame 0 has one. Test: a script reads the plan and prints these numbers; all pass.
6. **Ask for pauses.** Where a beat has less than 0.5 s before it (or less than 1.2 s for an aside or a black cut), send the Editor a pause request with the exact time. Test: list of pause edits; the new `words.json` shows the gaps.
7. **Write each device as frames.** start frame = stressed-word onset frame (+0 to +3); length from section 2; easing named. Test: every device row has start, end, ease, anchor point.
8. **Draw the picture side in skia/numpy** with the 2.9 helpers, inside our look (flat colours, our characters, our lettering; no real UI or logos). Test: a 3 s sample per new device type, 1080x1920, 60 fps.
9. **Frame check every device.** Contact sheet at 1-frame steps for the first 12 frames and 4-frame steps after. Check: no size pop on frame 1 unless the device is a snap; the picture lands on the word frame; nothing cut by the frame edge; captions still readable. Test: sheet saved and reviewed.
10. **Sound side only if the user said yes.** Offer a menu (device, sound, time). Make every sound with the 2.8 recipes or a cleared library; never paste original meme audio. Test: each sound file has a "made by" line; no file came from a meme site.
11. **Place sounds by their peak**: hits on the picture frame; whooshes 6-12 f early; risers end on the cut; 2-10 ms fades; 6-10 dB under voice peaks; never over a key word. Test: a script prints sound peak frame minus picture frame for each; all within +/-2 f (whoosh peaks on the cut).
12. **Mix and measure.** Full mix -14 LUFS integrated; voice still dominant (voice band at least 6 dB over stings in the same 100 ms window, measured). Test: numbers in the plan. Say plainly that nobody on the team has heard it until the user listens.
13. **Victim check.** Replay every death or suffering line: no device, no sound. Test: the plan's victim list vs the device list has no overlap.
14. **Freshness check.** For any reference to a current meme (aura, sigma, a trending phrase), note when it peaked (section 2.8 dates); skip anything older than about 18 months unless it is a lasting format (I). Test: a date per reference.
15. **Log the gags** in the Director's `gag_log.md` so the same device on the same kind of line is not reused next video. Test: rows added.

---

## 6. Gaps and doubts

1. **I could not hear anything.** Sound identities in the studied videos are unknown; I only located onsets and shapes. I found no identifiable classic meme stinger in the Historically signal, but a quiet vine boom under the voice could hide in the mid channel. A human should listen to 2-3 of the reference Shorts and confirm.
2. **No word timings for the 9 online videos** (captions do not load in the hidden pane). Their "line it hit" column is mostly empty; History Matters' cards and Flat Out True's captions were read off the frames.
3. **Hidden-pane capture lost frames** at the start of several online videos (Villain post first pass, Figaro first 2.8 s, Sigma first pass). I re-ran where needed; Figaro was not re-run.
4. **Detectors over-fire.** My shake detector flagged pans and slides (seen in probe3); I did not use it for counts. "Fast scale moves" include pop-in scale gags, so 8.6/min is an upper bound for camera zooms.
5. **Catalogue times are +/-0.5 s**, so the 64/22/43 % shares are approximate.
6. **Not studied:** Kurzgesagt, Ludwig-style stream edits, a narrated "brainrot history" channel with meme sounds over a voice (I looked; the high-view "history meme" Shorts I found were all 7-15 s music-only edits; that itself is a finding but leaves the "narrated + vine boom" type under-measured). The "classic" device lengths for record-scratch, to-be-continued, Curb outro and similar come from convention (INFERRED), not from measured examples.
7. **Rights facts** come mostly from Know Your Meme search excerpts (KYM blocks direct fetches) and a helper's search; I re-checked Remotion's vine-boom licence note and Epidemic Sound's advice myself. The Taco Bell trademark page returned 403 to me; that fact rests on the helper's read of the Justia record.
8. **The caps in rule 6 (4 edit devices a minute, one boom per video)** are my judgment from the measured families, not a tested retention result. No source gave measured retention effects of meme edits.
9. **Self-made sounds are untested by ear** and may sound nothing like the meme they stand in for. The user must approve each.

---

## 7. Source log

Local (SEEN): `reference/shorts/{2IoM5KZNTvQ,4JTpX2wPYu4,BteeqtodOng,G-4NtKNZYtw,IQSpWEA1BL4,Rt6JZNOGlwU,gnhlnzT18s8,mvdD6aMkxyE,vEt2gMQmBJo,xD4pNo3VbSI}/video.mp4` and `video.en.json3`; `agents/director/03-humour-reference-catalogue.md` (READ); `agents/editor/research/03-sound-and-export.md` (READ); `agents/director/research/04-visual-humour-craft.md` and `02-visual-comedy-and-explainer-directing.md` (READ); `RULEBOOK.md` humour, music, camera, impact-frame sections (READ). Measurement scripts and outputs: `agents/memer/research/work/` (analyse.py, camera.py, camsum.py, sidefx.py, spec.py, probe.py, merge.py; *_cam.json, *_fx.json, camsum.json, merged.json; probe1-4.png).

| # | Link | Type | Creator | Date | What it showed | Used for | Tag |
|---|---|---|---|---|---|---|---|
| V1 | https://www.youtube.com/shorts/sQulC6sCq8o | video | Scorpo | ~Sep 2026 | POV bar, beat cuts 1.2-1.7 s, white flash 0.24 s, music only | 3.3 A, devices 41, 61, 87 | SEEN |
| V2 | https://www.youtube.com/shorts/qNh7UQM0610 | video | Scorpo | ~Jun 2026 | POV bar, meme faces pasted on soldiers, 47 changes/min | 3.3 B, device 54 | SEEN |
| V3 | https://www.youtube.com/shorts/Ca9Mq4F-GYk | video | TUfRolxx | 2026 | Fake post, flash to grey, reply scroll | 3.3 C, devices 42, 63 | SEEN |
| V4 | https://www.youtube.com/shorts/zDnTv08a3G8 | video | DazZleHistory | ~2023 | Sigma edit: 0.94 s beat cuts, section drop 7.54 s, corner cut-out, fried portraits, bass-heavy | 3.3 D, devices 37, 50, 53, 87, 88 | SEEN |
| V5 | https://www.youtube.com/shorts/kzrLRExlvkc | video | History Matters | ~2023 | "???" card, signs, edge peek, deadpan stare, mono | 3.3 E, devices 31, 32 | SEEN |
| V6 | https://www.youtube.com/watch?v=QLq6GEiHqR8 | video | OverSimplified | ~2021 | 22-28 s shots; 1.81 s silence then hard cut to a fake web page (sponsor segue) | 3.3 F, device 33, rule 3 | SEEN |
| V7 | https://www.youtube.com/watch?v=zz0PYzzfixY | video | Sam O'Nella Academy | older | Black logo card 0.5 s, 11 s held shot, 1.25 s silence, white-void aside | 3.3 G, devices 30, 35 | SEEN |
| V8 | https://www.youtube.com/shorts/b-9gko2AtP0 | video | Polandball Official | ~2025 | Countryball list, 3-6 s per item | 3.3 H, device 79 | SEEN |
| V9 | https://www.youtube.com/shorts/K-17EP_nOUk | video | Study with Figaro | Nov 2026 | Narrated, 2.17 s silence before the reveal | 3.3 I, rule 3 | SEEN |
| V10 | https://www.youtube.com/shorts/Jg72cEfzfa0 | video | Flat Out True | Nov 2026 | Crash zoom into a scroll, x-ray board, darken to black on "cut out" | 3.3 J, devices 2, 27 | SEEN |
| R2 | https://meme.com/memes/vine-boom | article (weak) | meme.com | - | "1-2 booms per video hit hardest"; origin dates disputed | sound caps | READ |
| R3 | https://www.remotion.dev/docs/sfx/vine-boom | docs | Remotion | - | Not free-licensed, "probably fine", no responsibility; file 1.255 s | sound table, rule 4 | READ (checked by me) |
| R4 | https://www.remotion.dev/docs/sfx/fah | docs | Remotion | - | Same licence caveat for "fah" | sound table | READ (helper) |
| R5-R7 | https://knowyourmeme.com/memes/bruh-sound-effect-2 ; /metal-pipe-falling-sound-effect ; /taco-bell-bong-sound-effect | wiki | KYM | - | Origins of bruh, metal pipe, Taco Bell bong | sound table | READ (search excerpts) |
| R8 | https://trademarks.justia.com/778/05/n-77805701.html | record | Justia | 2010 reg. | Taco Bell bell as a registered sound mark | sound table | READ (helper; 403 to me) |
| R9-R11 | https://knowyourmeme.com/memes/windows-xp-system-sound-remixes ; https://boingboing.net/2006/07/19/windows-xp-sounds-cr.html/amp ; Microsoft answers thread | wiki/news/forum | various | - | XP sounds, no clear permission | sound table | READ (helper) |
| R12-R14 | KYM sad-violin; https://innersloth.com/fanpolicy.php ; KYM among-us | wiki/policy | - | - | Sad violin origin unclear; Innersloth non-commercial fan policy | sound table | READ (helper) |
| R15-R17 | KYM chris-brown-saying-hell-nah ; angry-grandpas-oh-hell-no ; https://knowyourmeme.com/memes/fahh | wiki | KYM | 2024-2025 | "Oh hell nah" sources; "fahh" viral Aug-Sept 2025 | sound table, newer sounds | READ (helper) |
| R18 | https://knowyourmeme.com/memes/record-scratch-freeze-frame | wiki | KYM | - | Freeze-frame "yep, that's me" format | device 15 | READ (helper) |
| R19-R21 | https://en.wikipedia.org/wiki/Frolic_(instrumental) ; KYM curb-your-enthusiasm-theme-remixes ; https://en.wikipedia.org/wiki/Bob_Weide | wiki | - | - | Curb theme ownership; credits meme | devices 76, 82 | READ (helper) |
| R22-R23 | KYM capone-oh-no-tiktok-trend ; https://www.udiscovermusic.com/news/oh-no-tiktok-song/ | wiki/news | - | - | "Oh no" freeze before a fail; sample origin | device 83 | READ (helper) |
| R24-R27 | KYM emotional-damage ; spongebob-time-cards ; yes-roundabout-to-be-continued ; song-playing-from-another-room | wiki | KYM | - | Origins of roast, time card, TBC, bass boosted | devices 17, 21, 80, 84 | READ (helper) |
| R28-R36 | KYM air-horn-remixes ; montage-parodies ; oh-baby-a-triple ; 1-hour-of-silence-broken-by-sound-effects ; huh-cat ; you-on-kazoo-kazoo-kid ; sleep-phonk ; https://www.tubefilter.com/2026/02/24/gen-alpha-brainrot-shorts-phonk-music-brazil/amp/ ; KYM dun-dun | wiki/news | - | to Feb 2026 | Origins; phonk dominates brainrot Shorts | sound table | READ (helper) |
| R37-R47 | KYM 67-meme ; chicken-jockey-minecraft-movie ; tung-tung-tung-sahur ; tralalero-tralala ; goofy-ahh editorial ; erm-what-the-sigma ; nothing-beats-a-jet2-holiday ; oo-ee-a-e-a-cat-remixes ; skibidi-toilet ; meme.com whats-your-favorite-cereal (weak) ; wow-thats-awesome-tiktok-sound-effect | wiki | - | 2023-2026 | Newer sounds and dates | 2.8 newer sounds | READ (helper) |
| R48 | https://knowyourmeme.com/memes/rizz | wiki | KYM | - | No defined "rizz sound" | sound table | READ (helper) |
| R49-R53 | https://support.google.com/youtube/answer/6013276 ; /13053317 ; /10623810 ; /13486873 ; /3376882 | official | YouTube Help | - | Claims automatic; claimed Shorts over 1 min blocked; remix limits; Audio Library safe | rights rules | READ (helper) |
| R54 | https://freesound.org/forum/legal-help-and-attribution-questions/41930 | forum | Freesound | - | CC0 sounds can be claimed through songs; disputes usually win | rights | READ (helper) |
| R55 | https://www.epidemicsound.com/youtube/meme-sound-effects/ | guide | Epidemic Sound | - | "Use one sound per joke"; peak on the joke frame; under the voice; meme rights belong to others | rules 2, 6; sound caps | READ (checked by me) |
| R56 | https://elevenlabs.io/sound-effects/vine-boom | tool page | ElevenLabs | - | Generated "vine boom" offers; licence to check | sound table | READ (helper) |
| R57 | https://knowyourmeme.com/memes/the-rock-eyebrow-raise | wiki | KYM | 2021 pairing | Eyebrow raise paired with a distorted vine boom, March 2021 | devices 3, 52 | READ (search excerpt) |
| R58 | https://knowyourmeme.com/memes/patrick-bateman-walking | wiki | KYM | - | Walking scene from the 2000 film re-edited with other songs | device 51 | READ (search excerpt) |
| R59 | https://streamlabs.com/de-de/content-hub/post/how-to-edit-youtube-videos | guide | Streamlabs | - | Start with one or two sound effects per video | rule 6 | READ (search summary) |
| S1 | YouTube search pages (Shorts filter) for "history meme shorts", "history brainrot", "sigma history edit", "oversimplified shorts", etc., via curl | search | YouTube | 9 Dec 2026 | Candidate list; most "history meme" Shorts are 7-15 s music-only edits | choosing V1-V10 | SEEN |
