# 05 - Memes in our style: what our videos do, where memes would land, and how to draw them

Memer, 9 Dec 2026. A study plus a sample stage. No finished video or shot file was changed.

Files made for this study:
- Contact sheets of our two videos, one frame every 0.5 s, labelled with the time and the words spoken: `agents/memer/research/work/ours/army_00..05.jpg`, `bc_00..05.jpg` (script `work/ours/sheets.py`; `work/ours/picks.py` pulls chosen frames at larger size, e.g. `army_zoom.jpg`, `ref_pope.jpg`, `ref_kings.jpg`).
- The kit: `agents/memer/kit/memekit.py` (10 devices), `samples_army.py` (the before/after samples), `clip_freeze.py` (the motion test).
- Samples: `video/army/work/meme_samples/*_before.png`, `*_after.png`, `sheet.jpg`, `freeze_label_test_60fps.mp4`; clean frames rendered with `python build/render.py still F OUT --nocap` in `meme_samples/nocap/`.

## 1. Short answer

1. **Our videos already run near the reference's gag rate, but very few gags are funny with the sound off.** Army: 13.2 gags a minute (reference 13.6) but 0.7 strong a minute (reference 5.3). Butterfly and Cockroach: 16.3 a minute and 3.7 strong. Army leans on one running device (the stopwatch, 6 of its 20 gags) whose returns are all strength 1.
2. **The army voice has almost no room for a meme.** Only 7 silences of 0.4 s or more, all at section turns ("Number four ...", "They are one"). Every meme beat inside a section needs a pause request to the Editor. The 0.82 s gap after "the rest ran" is the one natural slot, and it is the best meme moment in the video.
3. **A meme looks native when it is drawn like our gag lettering and lit like our world.** Same rounded heavy capitals with the dark edge and hard offset shadow as the captions and titles; ink 8-10 px in the dark purple-brown; plates lit as forms (lighter top, one crisp shadow band, warm rim in the scene's light colour); in-world devices (aura, stamp) take the scene's back light, screen devices (banner, error box) only a faint tint. Our characters act the meme; we never paste the photo.
4. **The best samples** are the record-scratch freeze on the fleeing robber (B), the CAP stamp on Herodotus' number (C) and the refuse/approve split for Simo (G). The weakest are the deep-fry (J: it turns faces orange, which breaks the "faces stay white" rule) and the side-eye zoom (H: it only frames a face the Artist has to redraw).
5. **The army proposal** (section 5) adds 5 meme devices and upgrades 2 existing gags, staying at 4 edit devices a minute, 2 freezes, and quiet on every death, wound and victim line. Projected strong gags: 0.7 to about 2.6 a minute.

## 2. Analysis of our two videos

Method: contact sheets every 0.5 s with the words under each frame, then single frames at full size around every gag (`army_zoom.jpg`). A gag counts only if it is there to be funny (catalogue 03's definition); counters and source tags that only inform do not count. Strength is the sound-off test: 3 funny with the sound off, 2 a joke once you hear the line, 1 a small touch. Story length excludes the end card (army 90.7 s, Butterfly 81.2 s).

### 2.1 Army (`video/army/build/out/army_full_v2.mp4`, 92 s)

| # | Time (s) | Line | Picture | Device | Str |
|---|---|---|---|---|---|
| 1 | 6.0-6.9 | "Give me 60 seconds" | stopwatch 1:00 over the war drained grey | modern format + freeze | 2 |
| 2 | 13.0-14.7 | "Number five, Leonidas" | stopwatch 0:53 by the cliff number | running return | 1 |
| 3 | 15.0-17.0 | "300 Spartans" | Spartan's hand at his helmet (the planned hair comb does not read) | true detail | 1 |
| 4 | 21.0-22.4 | "the world had ever seen" | 2,600,000 struck, FAR FEWER, Xerxes sours | contradiction + label | 2 |
| 5 | 24.5-25.4 | "until a traitor" | traitor weighs his purse, sly smile | second read | 2 |
| 6 | 29.0-30.4 | "Number four" | stopwatch 0:38 sweating | running return | 1 |
| 7 | 35.0-36.9 | "the strongest army on earth" | OTTOMAN EMPIRE boss health bar | game UI | 2 |
| 8 | 41.0-42.4 | "went home without it" | bar reads LEFT THE GAME, the army files away | game UI twist | 2 |
| 9 | 43.0-44.9 | "Number three" | stopwatch 0:23 frosted | running return | 1 |
| 10 | 45.0-45.9 | "The white death" | Soviet soldier stares past two eyes in the snow | contradiction | 2 |
| 11 | 46.0-47.4 | "Minus 40 degrees" | thermometer line hiding in the bulb | personification | 1 |
| 12 | 48.0-48.4 | "no scope" | crossed-out scope icon | icon | 1 |
| 13 | 49.5-51.0 | "snow in his mouth" | Simo's stare (the planned hamster cheeks do not read) | deadpan | 1 |
| 14 | 50.0-50.6 | "his breath" | breath cloud over the enemy | contrast | 1 |
| 15 | 56.5-57.9 | "Number two" | stopwatch 0:10 | running return | 1 |
| 16 | 58.0-59.4 | "on his way home" | GURKHA - RETIRED bag tag (too small to read on a phone) | sign | 1 |
| 17 | 68.5-70.4 | "the rest ran" | a robber dives out of the train door behind Bishnu's glare | reaction / slapstick | 3 |
| 18 | 70.5-72.4 | "And number one" | stopwatch -0:06 OVERTIME | running twist | 2 |
| 19 | 77.0-77.9 | "two grenades back" | RETURNED stamps (red on a dusk sky, hard to read) | stamp | 2 |
| 20 | 89.0-90.4 | "They are one" | his shadow is an army | literal idiom | 2 |

Planned but missing in the render: G2, the toy domino on "pulled it off" (11-12.5 s shows the five warriors standing; no toy).

### 2.2 Butterfly and Cockroach (`video/butterfly_cockroach/build/out/butterfly_cockroach_full_v4.mp4`, 85 s)

| # | Time (s) | Line | Picture | Device | Str |
|---|---|---|---|---|---|
| 1 | 0.0-1.4 | "How true it was" | the philosopher's nose to the bug, bottle glasses | true detail | 2 |
| 2 | 4.0-5.0 | "you are a hero" | sunburst hero silhouette with a shoe | mock-epic | 2 |
| 3 | 6.5-7.9 | "you are evil" | same pose, red light, red eyes | contradiction | 3 |
| 4 | 8.0-10.0 | "Morals have aesthetic criteria" | scorecard: ? for the roach, AWW for the butterfly | modern format | 2 |
| 5 | 14.0-15.4 | "Everyone screams" | the biggest man screams highest, on a chair | contradiction | 3 |
| 6 | 18.0-19.4 | "His family claps" | hands clapping from the top edge | edge gag | 1 |
| 7 | 19.5-21.9 | "Well done, good boy" | the dog thinks he won | second read | 2 |
| 8 | 29.0-30.9 | "nobody claps" | the same hands, still | callback | 2 |
| 9 | 32.5-33.9 | "His mother is shocked" | crash zoom on her gasp | modern format | 2 |
| 10 | 38.5-40.0 | "Yesterday I was a hero" | proud boy in a sunburst | mock-epic callback | 2 |
| 11 | 40.5-41.9 | "Today I'm a monster" | same boy, red light | contradiction callback | 2 |
| 12 | 45.0-46.4 | "Both were alive" | hearts between the two bugs | icon | 1 |
| 13 | 48.5-49.5 | "Only one thing" | the philosopher's eye fills the frame | scale callback | 2 |
| 14 | 50.5-51.9 | "One was ugly" | horror-green light on a smiling roach | contradiction | 3 |
| 15 | 52.0-53.9 | "one was beautiful" | shampoo-advert sparkle and wind | modern format | 2 |
| 16 | 57.0-58.9 | "we judge by looks" | blind justice peeks under her blindfold | contradiction | 3 |
| 17 | 59.0-59.9 | "A good-looking person" | the wind blows only on him | callback | 2 |
| 18 | 60.0-60.9 | "makes a mistake" | coffee over the Q3 report | literal | 1 |
| 19 | 61.0-62.9 | "Everyone deserves a second chance" | AWW card from a co-worker | running return | 2 |
| 20 | 65.5-66.4 | "I knew it" | smug co-worker | reaction | 2 |
| 21 | 66.5-67.4 | "Just look at him" | EW cards, wall of identical employees of the month | running twist | 3 |
| 22 | 77.0-77.9 | "ask yourself one question" | the scorecard is now a ? | running twist | 1 |

### 2.3 The numbers

| Measure | Reference (10 Shorts) | Army | Butterfly |
|---|---|---|---|
| Gags | 176 in 777 s | 20 in 90.7 s | 22 in 81.2 s |
| Gags per minute | **13.6** | 13.2 | 16.3 |
| Strong (3) per minute | **5.3** | **0.7** (1 gag) | 3.7 (5 gags) |
| Strength 2 / 1 | - | 9 / 10 | 14 / 3 |
| First gag | 0.0 s in 9 of 10 | 6.0 s | 0.0 s |
| Longest stretch with no gag | usually under 5 s, max 12 s | **11.1 s** (77.9-89.0, his wound and the sincere close: quiet by rule); 9.1 s (59.4-68.5, includes the girl, quiet by rule); longest stretch NOT forced quiet: 6.1 s (6.9-13.0) | 9.6 s (67.4-77.0, the moral); 7.1 s (21.9-29.0, the next day) |
| Modern references per minute | 4.8 | 6.6 (stopwatch 6x, boss bar 2x, icon, stamp) | 5.2 |
| Voice gaps of 0.4 s or more | median breath before a gag 0.56 s | **7** | 10 |

Army gaps of 0.4 s or more (word after the gap): 12.39 (0.40 s) "Number five"; 27.85 (0.42) "Number four"; 42.28 (0.42) "Number three"; 55.43 (0.42) "Number two"; **69.56 (0.82) "And number one"**; 88.61 (0.41) "They are one"; 89.93 (0.77) "Follow". Every one is a section turn already used by the number titles and the stopwatch.

Butterfly gaps: 7.36 (0.43) "Morals"; 10.86 (0.57) "A cockroach"; 21.26 (0.76) "The next day"; 27.88 (0.89) "This time"; 42.72 (0.85) "Both were small"; 51.42 (0.56) "and one was beautiful"; 53.53 (0.53) "We think"; 58.57 (0.41) "A good-looking"; 67.19 (0.49) "The most dangerous"; 80.99 (0.58) "Follow".

What this says:
1. **Density is fine; strength is not.** Army sits at the reference rate, but 10 of 20 gags are strength 1 and the running stopwatch makes up 6 of them. The stopwatch is a good running joke (it lands its twist, OVERTIME), but its four middle returns add count, not laughs.
2. **Planned gags got lost in drawing.** The comb (3), the hamster cheeks (13), the retired tag (16) and the domino (G2) were planned strong or readable and came out as strength 1 or missing. A meme layer cannot fix that; the Artist has to draw the true detail big enough to read in 1 s.
3. **Butterfly is our best-made comic video.** Its strong gags are all **light and contradiction** gags (same pose, new light; horror light on a smiling bug; justice peeking) plus one running format (the scorecards) that twists. That is the pattern to repeat.
4. **The reference look for memes** (seen in `ref_pope.jpg`, `ref_kings.jpg`): the phone, the rank HUD, the arc text, the evidence markers are all drawn in the world's own ink and shading, never flat stickers; the lettering is the same heavy rounded family with a coloured edge; the one "meme face" is an art-style switch on the same character, not a pasted face.

### 2.4 Missed meme moments (army)

| Time | Line | What would land | Engine | Why |
|---|---|---|---|---|
| 11.6 | "and how they pulled it off" | the planned toy domino (drawn gag, not a meme) | E19 | the promise line had no picture joke; nothing else fits |
| 15.6 | "300 Spartans" | **+1000 AURA** over the Spartan calmly combing his hair (sample A) | E12 | the true detail (Herodotus: the Persian scout found them combing their hair) is pure aura farming; "aura" is ALIVE in Dec 2026 |
| 21.3 | "the world had ever seen" | **CAP** stamp on Herodotus' 2.6 million (sample C); keep FAR FEWER as alternative | E7 | the boast vs the modern estimate is the gap; stamps are a power-targeted roast |
| 25.0 | "until a traitor" | sarcastic label **JUST A LOCAL TOUR GUIDE** (sample I) | E7 | he literally showed the Persians a path; the label says the cosy word for the betrayal |
| 28.3 | "Number four" (0.42 s gap) | side-eye snap zoom from Skanderbeg to the sweating stopwatch | E14 | turns a strength-1 return into a reaction; needs a drawn side-eye |
| 33.5 | "kept beating the Ottoman Empire" | achievement banner **CASTLE STILL STANDING** (sample D) | E11 | true (Kruje held until 1478, after his death); collides with the boss bar 1.5 s later, so alternative only |
| 40.0-41.5 | "to crush his castle / and went home" | error box **CASTLE NOT CRUSHED** with GO HOME lit (sample F) or a **FIVE MONTHS LATER...** card (sample E) | E4 / E3 | the 1450 siege ran from May to late October; LEFT THE GAME already covers the beat, so these are alternatives |
| 47.5-49.5 | "no scope, and snow in his mouth" | refuse/approve split: Simo refuses the scope, approves the snow (sample G) | E1 | two true choices in one line, both odd; the split also rescues the hamster-cheek stare |
| 65.4 | "his kukri" | deep-fry flash, 2 frames (sample J) | E12 | hero's power peak; but it tints faces and comes 1.5 s before a death line: alternative only |
| 69.2 | "the rest ran" + 0.82 s gap | **record-scratch freeze, YEP. THAT'S ROBBER 37.** (sample B, motion test) | E13 | the best slot in the video: an army of forty reduced to one named runner; the only natural silence inside a section |
| 70.4 | "And number one" | stare zoom on Lachhiman glancing at the OVERTIME stopwatch | E14 | strong, but 1.2 s after the freeze: breaks the 3 s rule. Use one or the other |
| 77.4 | "two grenades back" | make RETURNED a readable verdict stamp on a paper slip (kit `verdict_stamp` with `claim`) | E18 | the existing joke is right; it only fails the readability test |
| none | the hook, both wounds, Simo's kills, the girl, the dead in front of the trench, the close | **no meme** | - | his wound is not a joke; deaths and the victim go quiet for the whole sentence |

## 3. Translation rules: how each meme family becomes our style

### 3.1 Rules for every device (testable)
1. **Lettering.** ARLRDBD heavy rounded capitals (`doodle.CAPTION_FONT`), edge 0.2 x size in INKC #0c090b, hard offset shadow (black 150/255 at +0.05/+0.08 x size), no glow on letters. Same recipe as `scenelib.letters`. Test: put the device beside a caption and a gold name title; the letters are one family.
2. **Sizes.** Punch word cap height 56 px or more; support text 28 px or more; 6 words or fewer on screen at once, counting every gag text.
3. **Ink.** Overlay outlines 8-10 px (hero 11-16, far 3-8), INKC or the kit's dark purple-brown, never pure black, round joins.
4. **Colour.** House accents only: cream #fbf3dc, gold #ffe08a / #e9c46a, kit red #d0282e, dark plate #1d1418, paper #efe0b8, tick green #5fae4a. Everything else comes from the shot: `memekit.palette(img)` gives the scene's light and shadow colours, which tint plate gradients, rims and halftone dots.
5. **Light.**
   - In-world devices (aura, stamp on paper, label pinned to a person) take the scene's back light: a screen-blended glow in the light colour, a warm rim inside the top edge.
   - Screen devices (banner, error box, time ribbon) are lit as forms only: a lighter top, one crisp shadow band, a faint rim. No bloom, no rays.
   - Red never sits on red: a red stamp goes on a paper slip (sample C first try failed: CAP vanished into the red parasol).
6. **Place.** Inside x 60-1020 and above y 1230; the caption band y 1290-1440 stays clear. Full-frame effects (freeze, zoom, fry, split) are allowed under the band as picture, never with a face in it.
7. **Motion.** Entrances eased over 8-14 frames (out_cubic or out_back 1.2-1.4), exits 8-12 frames (in_cubic). Only devices whose joke IS the snap snap: the stamp landing (6 f), the record-scratch stop (1 f), the snap zoom (4 f), the deep-fry burn (2 f). No one-frame size pops anywhere else.
8. **Timing.** First frame on the stressed word, 0 to +3 frames (never more than +6). End on the next cut or before the next phrase, never under it (first freeze clip ran 1.6 s into "And number one": now `n` is fitted to the gap).
9. **Coexistence with our HUD.**
   - One running HUD per section (stopwatch, boss bar, day counter). A meme device goes in the opposite upper quadrant, at least 80 px clear of it, or replaces it for its own frames.
   - Never two screen devices in one shot (the achievement banner was dropped from the plan because the boss bar arrives 1.5 s later).
   - Number titles ("5", "4") and gold name titles keep their corners; a device never covers a name on its first 30 frames.
10. **Counts.** Edit-level devices at most 4 in any 60 s and never two within 3 s; freezes 1-2 per video (the 6 s stopwatch freeze counts); recognisable formats at most 2 per 60 s; one named format once per video.
11. **Truth.** Numbers, times and names on a device are real (2.6 million is Herodotus' figure; FIVE MONTHS is the 1450 siege; CASTLE STILL STANDING is true to 1468). "25 YEARS, STILL UNBEATEN" was written first and dropped: he lost at Berat in 1455.
12. **Already rejected, never use unless the user asks:** chat screens (Spartans, 30 Nov 2026); music or meme sounds without a yes for that video (no vine boom, record scratch or error chime is in any sample); pasted or traced meme pictures; flat colour cards behind figures (the time card dims the real shot instead of a black card; the split runs its lower panel under the caption band instead of leaving a dark slab); grain; blur fill; colour changes on faces (see 3.4, deep-fry).

### 3.2 Panel and choice formats
| Format | Our version | Rules |
|---|---|---|
| Refuse / approve | `split_choice`: two stacked panels of our own shots, the character acts the refuse and the approve himself, a cream tag of 1-3 words with a drawn red cross / green tick | 9:16 stacked, never side by side; panel 1 from the left (10 f), panel 2 from the right 8 f later; ink gutter 14 px; 1.5-2 s; the Artist draws the two acting poses for the panels (sample G reuses existing frames, so the refuse is only "eyes closed") |
| Gru's plan | 4 tiles pinned on an in-world board (a war-tent map table, a parchment), the character points at each, the 4th tile makes him stare | not in the kit yet; 4 tiles of 3 words max; 3-4 s; the stare is a drawn reaction, tile 4 holds 1 s |
| Galaxy brain | 3-4 tiers as the same character with a light that grows (depthlight glow on the head, rays in tier 4) | the tiers are light levels, never the meme's brain pictures; climbing tiers are words of the true sequence |
| Then vs now | the butterfly method: the same drawing, a new light (hero sunburst vs red villain light) | this is our strongest proven device (Butterfly gags 3, 10-11, 14) |

### 3.3 Reaction faces and poses
All are drawn on our white ball head with the two upright ovals (kit `gags.reaction_fx`): side-eye (pupils at the lid edge, lids flat), blank stare to camera (front view, `deadpan` eyes, `line` mouth, held still, camera on the eye line), pained smile (smile under worried brows, one sweat drop on the far edge), sweating (1-3 drops off the head edge, never over an eye), smug sip (half lids, a cup or the period's drink in a raised ball hand). Rules: one reactor per shot; the face stays kit white (no colour); marks sit on the side away from the other figure; `stare_zoom` only frames a face that is already drawn for it. A look to camera is 0-2 per video, kept for the aside or the end.

### 3.4 Edit devices
| Device | Kit | Length | Our version |
|---|---|---|---|
| Snap zoom | `stare_zoom` | 4 f snap, hold to 72 f, cut out | focus lines in ink for 10 f, dark vignette in the scene's shadow colour, face moved above the caption band |
| Record-scratch freeze "yep, that's me" | `freeze_label` | 1 f stop, n fitted to the gap (76-96 f) | 85 % grey and 22 % darker with halftone dots in the shadow colour; the target keeps its colour in a soft ellipse; cream strip slides in 12 f; hand arrow 10 f |
| +1000 aura | `aura_pop` | 8 f pop, 84 f total | gold number, cream word, rise 70 px, warm back-light glow and 3 sparkles on the target |
| Achievement / mission passed | `achievement` | 12 f drop, 120 f | dark lit plate with gold edge and inner line, a medal with a drawn shield or star; our words, no game's design |
| Fake error box | `error_box` | 8 f pop, cascade every 10 f, 110 f | cream window, dark title bar, ink '!' disc, the punch on the hot (gold, glowing) button |
| "One eternity later" card | `time_card` | 10 f dim, 12 f unroll, 84 f | parchment ribbon over the dimmed real shot, dark brown lettering, a 2 % push; real time only |
| Za Warudo freeze | use `freeze_label` with a colour invert ring | - | not built; risk of reading as an anime parody, so only on a "time stops" line |
| Deep-fry flash | `deep_fry` | 2 f burn, 16 f decay | saturation x2.4, contrast, warm push, sharpen, 4 % bulge, 10 px shake; once per video at most; it tints faces, which the Artist's rule forbids for reactions, so treat it as a candidate for rejection |
| Slow-mo | camera, not the kit | 0.5-1 s | a held pose with one moving thing (smoke, cloth) and a 1-2 % push, the house "held poses stay alive" rule |

### 3.5 Labels and stamps
- `sarcastic_label`: 6 words or fewer, turn word last, on a dark lit plate with a cream inner line, arrow ending ON the thing it names and never across a face; slang allowed here (never in the narration).
- `verdict_stamp`: the stamp lands (1.7 -> 0.94 -> 1.0 over 6 f) with a splash ring and a 1-frame camera bump (`bump_offset`); multiplied on PAPER, so the claim it judges is on a paper slip first and stays readable; one stamp word.

## 4. The kit (`agents/memer/kit/memekit.py`)

Every device is `device(c, f, ...)` on a 1080x1920 skia canvas; f is the local frame (0 = the stressed word's first frame). Helpers: `palette(img)`, `lit_plate()`, `letters()`, `hand_arrow()`, `glow()`, `sparkle()`, easing (`out_cubic`, `out_back`, `pop`, `env`), `to_image()`, `render()`. `DEVICES` lists them all.

| Device | Function and parameters | Frames (60 fps) |
|---|---|---|
| Record-scratch freeze + label | `freeze_label(c, f, bg, text, target, rx, ry, strip_y, from_side, pal, n=96)` | stop at 0; strip in 4-16; arrow 12-22; strip out n-16..n-6; colour back n-10..n |
| +N aura | `aura_pop(c, f, x, y, amount, word, target, pal)` | pop 0-8; rise over 84; fade 72-84 |
| Verdict / roast stamp | `verdict_stamp(c, f, x, y, text, colr, tilt, size, claim=(text, x, y, size, head), pal)`; `bump_offset(f)` | land 0-6; ring 0-5; hold to 80; fade 80-90 |
| Achievement banner | `achievement(c, f, line, head, y, icon, pal, colr)` | drop 0-12; medal 6-14; sparkle 10-30; out 106-118 |
| Time card | `time_card(c, f, bg, text, y, pal)` | dim 0-10; unroll 4-16; hold to 70; out 70-82 |
| Refuse / approve split | `split_choice(c, f, top_img, bot_img, top_label, bot_label, top_box, bot_box, pal)` | panel 1 0-10; panel 2 8-18; tags 8-16 and 16-24; out 108-120 |
| Snap stare zoom | `stare_zoom(c, f, bg, focus, k, lines, pal)` | snap 0-4; lines 0-12; hold to 72 |
| Sarcastic label | `sarcastic_label(c, f, text, x, y, to, pal, plate, fill, tilt)` | pop 0-8; arrow 6-16; fade 90-100 |
| Deep-fry flash | `deep_fry(c, f, bg, focus, pal)` | burn 0-2; decay 2-16 |
| Error box | `error_box(c, f, title, msg, buttons, x, y, copies, hot, pal)` | pop 0-8 per copy, every 10; out 100-110 |

Speed: each device is under about 15 ms a frame except `freeze_label` (the halftone loop, about 60 ms; cache the dot layer if used in a render) and `split_choice`.
Use in a build: call the device inside the shot function after `scenelib.finish()` and before the grade, so the grade and the caption sit on top as usual. The samples were composited on graded caption-free stills and the caption redrawn with the build's own `captions.Captions.draw`, so the order matches the renderer except that the device was not graded.

Samples (`video/army/work/meme_samples/`, all 1080x1920, before = the finished frame):
A aura_pop f948 · B freeze_label f4150 · C verdict_stamp f1258 · D achievement f1990 · E time_card f2470 · F error_box f2400 · G split_choice f2880+f3030 · H stare_zoom f4290 · I sarcastic_label f1500 · J deep_fry f3925. Motion test: `freeze_label_test_60fps.mp4`, frames 4080-4319, voice kept, no added sound.

## 5. Worked example: meme_plan for the army video (PROPOSAL, not applied)

**Header.** Voice only, no meme sounds (none asked for). No chat screen. Quiet lines (no meme, no label, no sting for the whole sentence): the hook (0-5.7 s, his hand), Simo's kills (51.5-55.4), the girl (62.5-64.5), "Three robbers down, eight wounded" (66.0-68.5), the third grenade to "four more hours" (78.0-85.0), "They never got past him" (85.0-86.9), the close. Gore stays as drawn.

| # | Time (stressed word, gap before) | The gap | Engine | Format / device | Status (checked) | Redrawn how | On screen | Hold | Sound |
|---|---|---|---|---|---|---|---|---|---|
| M1 | 6.0 "sixty" (0.2 s) | promise vs a 92 s video | E13 | KEEP the stopwatch freeze | evergreen | as built | 1:00 | 54 f | none |
| M2 | 15.6 "Spartans" (none; ask +0.4 s after) | combing hair before death | E12 | aura pop (pick); alt: label HAIR CHECK FIRST; alt 2: none, comb drawn big | ALIVE, "aura" in use Aug-Nov 2026 | Artist redraws the Spartan with a visible comb in the ball hand, calm half lids; `aura_pop` on him | +1000 AURA | 84 f | none |
| M3 | 21.3 "seen" (ask +0.5 s after) | the boast vs modern estimates | E7 | verdict stamp CAP on a Herodotus slip (pick); alt: keep FAR FEWER | evergreen slang (2019-2026) | `verdict_stamp` with claim slip; Xerxes' smile drops on the land frame | HERODOTUS: THE PERSIAN ARMY / 2,600,000 / CAP | 90 f | none |
| M4 | 25.0 "traitor" (none) | the betrayal said cosily | E7 | sarcastic label (pick); alt: purse weigh only | evergreen | `sarcastic_label`, arrow to his hood | JUST A LOCAL / TOUR GUIDE | 100 f | none |
| M5 | 41.3 "home" (none) | the boss quits | E4 | KEEP LEFT THE GAME (pick); alt: error box GO HOME at 40.0; alt 2: FIVE MONTHS LATER card at 40.6 | evergreen | boss bar as built | LEFT THE GAME | 90 f | none |
| M6 | 47.5 "scope" (ask +0.4 s after "scope") | two odd true choices | E1 | refuse/approve split (pick); alt: keep the no-scope icon | evergreen | Artist draws 2 panel poses: Simo pushes a scoped rifle away (side-eye, flat mouth); Simo with puffed snow cheeks, content, deadpan to camera | SCOPE (x) / SNOW (tick) | 120 f | none |
| M7 | 58.0 "home" | retired man vs 40 robbers | E19 | not a meme: redraw the bag tag big enough to read | - | tag cap height 56 px | GURKHA - RETIRED | 90 f | none |
| M8 | 69.0 "ran" (0.82 s after; ask +0.4 s more) | an army of 40 reduced to one runner | E13 | record-scratch freeze (pick); alt: hold the plain picture | evergreen | `freeze_label` at 4146, target the diving robber, n fitted to end on the cut | YEP. THAT'S ROBBER 37. | 76-100 f | none (the scratch sound only if the user says yes) |
| M9 | 77.4 "back" (ask +0.4 s after) | grenades returned like mail | E18 | KEEP RETURNED, redrawn with `verdict_stamp` on a cream slip, readable | evergreen | stamp size 100+, paper slip by the crate | RETURNED | 90 f | none |
| M10 | 89.0 "one" | - | - | none: the sincere close keeps the shadow army | - | - | - | - | - |

Alternatives kept in reserve: side-eye stare zoom at 28.3 "Number four" or at 70.4 "And number one" (only if M8 is dropped: within 3 s of it); achievement CASTLE STILL STANDING at 33.5 (only if the boss bar moves); deep-fry at 65.4 (only with the user's yes, it tints faces).

**Punch-up list** (the narrator's words are the user's; these are suggestions only)
1. "They held it for three days until a traitor showed the Persians a secret path around them."
   - Deadpan narrator: "...until a local showed the Persians a shortcut." (7/10: dry, but it softens "traitor")
   - Label: JUST A LOCAL TOUR GUIDE (9/10, winner: the line stays true, the picture jokes)
   - Template: "Ephialtes, for a small fee:" (6/10: explains itself)
2. "The Sultan himself came with a massive army to crush his castle and went home without it."
   - Deadpan narrator: keep as is (9/10, winner: already a perfect bathos line)
   - Label: LEFT THE GAME (as built, 8/10)
   - Template: "Sultan: I'll crush it. Also Sultan: goes home." (4/10: puts slang in the narration)
3. "Three robbers down, eight wounded, the rest ran."
   - Deadpan narrator: keep as is (9/10, winner)
   - Label: YEP. THAT'S ROBBER 37. (on the freeze, 9/10)
   - Template: "40 armed robbers vs 1 retired Gurkha" title card (6/10: spoils the line)

**Density check (proposal)**
- Drawn gags: 20 -> 21 (+ aura, + label, split replaces the icon; domino still missing) = 13.9 a minute.
- Edit-level devices: M1 freeze 6.0, M2 aura 15.6, M3 stamp 21.3, M6 split 47.5, M8 freeze 69.0, M9 stamp 77.4 = 6 in 90.7 s, 4.0 a minute; any 60 s window holds at most 4 (6.0-66.0: M1, M2, M3, M6); closest pair 5.7 s apart (M2-M3).
- Freezes: 2 (M1, M8). Recognisable formats: split and record-scratch, 21.5 s apart, 2 in a 60 s window.
- Strong gags (projected, sound-off): robber freeze 3, CAP stamp 3, split 3 if the cheeks are drawn, plus the existing robber dive 3 = 4 -> about 2.6 a minute (from 0.7).

**Pause requests for the Editor:** +0.4 s after "Spartans" (16.26 s); +0.5 s after "seen" (22.4 s); +0.4 s after "scope" (48.4 s); +0.4 s after "ran" (69.56 s); +0.4 s after "back" (77.5 s). Total +2.1 s; video 92 s -> about 94 s.

## 6. Gaps

1. The samples are composited on graded frames; in the build the device must be drawn before the grade, so its colours will shift a little (the grade warms shadows and deepens blacks).
2. Gru's plan, galaxy brain and Za Warudo are written as rules but not built.
3. The reaction faces the devices need (side-eye, puffed cheeks, pained smile) are the Artist's; the samples reuse existing faces, so G's "refuse" is only a closed-eye profile and H is a plain face zoomed.
4. The deep-fry conflicts with "faces stay kit white"; it needs the user's view before any use.
5. Strength scores are my own sound-off judgement from 0.5 s sheets and single frames (±0.5 s); a second rater (the Critic) should score them.
6. Sound was not tested: every device is silent by the house default.
7. "CAP" is old slang (2019) that is still searched; a viewer in 2028 may read it as dated. FAR FEWER is the evergreen fallback.
8. The freeze fires 5 frames after the onset of "ran" (allowed is up to 6) so the robber is clear of the door frame; a redrawn frame would let it land on 0-3.
