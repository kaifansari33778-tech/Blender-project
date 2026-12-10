# crab_pulls: meme plan (Memer, 2026-12-09)

Voice v1 (locked), 60 fps, 3959 frames. **All frames below are v1 frames** (words.json). After the Editor applies the 4 pauses in section 5 the video becomes voice v2; the shift table there converts every frame.

Read with: `timing.md`, `factsheet.md`, `lookdev/sheet*.jpg`, `build/crab_cast.py` (Crab `eyes=dict(look, lid, tilt, stalk, pupil, size, wide, glint)`, `claws=dict(hand, dir, open, k)`; ball head `draw_face(spec)`).

---

## 1. Header: house rules for this video

- **Voice only.** No meme sounds, no music (none asked for). Every "sound idea" column is "none".
- **No pasted meme images.** Every meme is acted by our own cast and drawn in code. No real person, no likeness, no branded or cartoon character, no logos.
- **Crabs are real crab bodies.** Eight walking legs, two claws, eyes on stalks. Expression lives only in the stalks (bend, swing, `stalk=(dx,dy)`), the eye lids and tilt, and the claw poses and body weight. No arms, no hands, no props worn by crabs (no headband, no sweatband).
- **Truth.** The bucket is a folk saying, not biology (factsheet claim 2). No label, stamp or device may say "fact", "science" or "proven". No device shows a number. The pulls are slapstick and bloodless: **no leg ever comes off.** The one real study is about injured legs in buckets, so leg damage is not a joke here.
- **Slang only on labels**, never in the narration. This plan adds no slang label at all (see 3.3); the only on-screen words are diegetic (OPEN / CLOSED on a shop sign).
- **No chat screen.**
- **Caption band y 1290-1440** stays clear of every face, claw, hand, eye stalk, sign and prop. Gag action sits between y 300 and y 1230.
- **Look to camera: 2 in the video**, both used (M4 fisherman, M7 puller). No other character looks into the lens.
- **Colour rhyme (keep it, the callbacks depend on it):** the hero crab is blue with orange tips, and the human hero always wears teal, blue or green with one warm accent. The puller is rust, and the doubters wear rust, maroon or olive. Every crab claw grown on a doubter is the **puller's rust claw** (`CRAB_LOOKS["puller"]`).

**Quiet lines (no meme, no label, no device, no comic acting):**
- **2862-3045** "When you climb, you remind them they could climb too." Acted sincerely (M19), no joke.
- **3208-3742** "So keep climbing ... just keep going." The sincere close. The running format returns here once, played straight (M21).
- **3766-3958**, the end card.

**Where the jokes stop:** the last joke is M20 ("...watching you fall", it ends at 3207). From the frame of "So" (3208) to the end card the meme layer is silent.

---

## 2. Beat table

Str = sound-off strength (3 = funny with the sound off, 2 = funny once you hear the line, 1 = a small touch).

**What the status labels mean.** The EVERGREEN labels were checked on 2026-12-09 against the catalogue (research 01) and a web search:
- Carcinization: a meme since 2019; Scientific American calls the word the internet's shorthand, and Know Your Meme has an entry.
- "Lock in": still current in 2026, but it is not used in this plan.
- "Crabs in a bucket": no 2026 meme variant was found; it is an idiom, not a timely meme.

| # | v1 frames (s) | Stressed word, gap before | The gap (why it's funny) | Engine | Format / device | Status | Redrawn how (character performance first) | On screen | Hold | Str | Sound |
|---|---|---|---|---|---|---|---|---|---|---|---|
| M1 | 0-105 (0.0-1.8) | "crabs" f52, no gap (frame-0 gag) | He's caught, and he is already climbing the air | E12 | classic cartoon air-run (no named format) | EVERGREEN | Hero crab held up by its shell, legs cycling, claws reaching, determined eyes. Its stalks find the bucket below, then look up again | none | 105 f | 2 | none |
| M2 | 188-302 (3.1-5.0) | "lid" f201 (0.24 s before "no") | The narrator says "no lid"; the picture shows he HAS one and flings it away without looking | E12 + E7 | acted (no format) | EVERGREEN | Fisherman backhands the lid over his shoulder like a disc, eyes never leave the bucket; then a top-down shot of the open bucket | none | 70 f on "nothing" | 3 | none |
| M3 | 302-522 (5.0-8.7) | "scared" f434, "climb" f469 | The lid rolls straight to the one man who wants a lid | E7 | acted; sets up the M11 callback | EVERGREEN | Passer-by catches the rolling lid and leans back from the bucket, offering the lid at arm's length | none | 88 f | 2 | none |
| M4 | 522-680 (8.7-11.3) + P1 | "watch" f622 (0.25 s before "just") | Total calm against the man's panic; the viewer is let in on it | E13 + E12 | knowing look to camera (fourth-wall glance, our fisherman, no likeness) | EVERGREEN | Leans back on the crate with his arms folded; eyes, then head, turn to the lens; one-sided smirk, one brow up | none | 76 f (with P1) | 3 | none |
| M5 | 680-963 (11.3-16.0) | "One" f680 (0.44 s), "claw" f783, "claw" f835, "almost" f876, "top" f913 | A heroic summit climb, by a crab, in a bucket. SETUP for M6-M7, not counted as a gag | E22 setup | mock-epic montage (no label) | EVERGREEN | Worm's-eye, then a close reach on each "claw", then a crane to the rim; the claw hooks over the rim into sun flare; eyes go wide with glints. The first **tally mark I** is scratched at the high point | none | to 963 | (1) | none |
| M6 | 963-1031 (16.0-17.2) | "another" f977 (0.45 s before "Then") | The puller isn't trying to escape at all. He's watching the climber | E14 | side-eye (reaction archetype) + garnish: `memekit.stare_zoom` | EVERGREEN | Bored hunched puller; stalks swing slowly up to the hero, lids stay flat; then a NEW POSE: he leans back and his big claw rises half-way, opened | none | 52 f | 3 | none |
| M7 | 1031-1198 (17.2-20.0) | "grabs" f1031, "leg" f1065, "pulls" f1117, "down" f1160 | He yanks without effort and stares flatly at us while he does it | E14 + E19 | look to camera #2 | EVERGREEN | The claw shoots up and clamps; the puller's eyes turn to the lens; the yank peels the hero off the wall, which falls belly-up with stalks trailing and claw tips scratching two long lines down the metal | none | 38 f on "down" | 3 | none |
| M8 | 1198-1326 (20.0-22.1) | "again" f1218, "higher" f1258 (0.18 s) | Hope, rerun; the puller is now bored of stopping him | E5 + E14 | acted; **running format: tally marks**, return 1 | EVERGREEN | Hero climbs past tally I and scratches **II** higher; below, the puller rolls its stalk-eyes in a full circle and sags | (tally II, diegetic) | 68 f | 2 | none |
| M9 | 1326-1494 (22.1-24.9) + P3 | "Three" f1326 (0.26 s), "down" f1419 | Three against one. The hero is reduced to two eye stalks poking out of a pile | E19 | dog-pile (no named format) | EVERGREEN | Three claws clamp three legs in a 4-frame ripple, their owners' eyes all deadpan and all looking the same way; cut top-down to the pile; the hero's stalks blink, then droop | none (caption DOWN HE GOES BIG) | 83 f incl. P3 | 3 | none |
| M11 | 1726-1894 (28.8-31.6) | "lid" f1788 (0.33 s before "That's") | The man is STILL holding the lid out, 25 s later. The fisherman takes it and uses it as a tea tray | E12 + E6, callback M2-M3 | acted | EVERGREEN | Passer-by in the exact M3 offer pose; the fisherman takes the lid, flips it, sets his tea mug on it, sips with happy-closed eyes; the man's empty hands slowly lower | none | 106 f | 2-3 | none |
| M12 | 1894-2091 (31.6-34.9) | "each" f1915, "People" f1988 (0.45 s), "same" f2030 | Literal: they keep EACH OTHER in, as a closed ring. Then the same picture, with people | E6 then E16 | "they're the same picture" as a match-cut (no panel) | EVERGREEN | Top-down crab ring, every claw clamped on the next crab's leg, the ring turning slowly like a clock. Match-cut to a round family dinner table from straight above, same ring and same centre, then a crane down | none | 197 f | 2 | none |
| M13 | 2091-2282 (34.9-38.0) | "Who" f2177 (0.23 s), "impress" f2225 | The friend's "harmless" question IS the puller's claw. **Carcinization, stage 1** | E16 + E2 | carcinization ("everything turns into a crab") | EVERGREEN (2019-2026) | Hero curls with the hero crab's exact determined eyes; the friend gives the puller's exact side-eye; on "impress" his ball hand swaps to a rust crab claw that pinches the hero's sleeve | none | 57 f | 3 | none |
| M14 | 2282-2442 (38.0-40.7) | "never" f2367 (0.22 s before "That") | One sentence of doubt closes the whole business. **Carcinization, stage 2** | E7 + E2 | carcinization | EVERGREEN | Hero flips his stall sign to OPEN and stands proud. The uncle's eyes rise out of his head on stalks; on "works" his claw flips the sign to CLOSED; the hero's smile drops | OPEN / CLOSED (painted sign) | 52 f | 3 | none |
| M15 | 2442-2602 (40.7-43.4) | "reading" f2463, "saving" f2489, "changing" f2548 | Claw-over-claw rhythm again: he climbs a stack, one level per word. SETUP, not counted | E2 setup, callback M5 | acted | EVERGREEN | Three cut-in-place drawings on the three words: books, then books + coin jar, then standing tall in new shoes; the camera tilts up one level each time | none | to 2602 | (1) | none |
| M16 | 2602-2709 (43.4-45.2) + P4 | "better" f2634, "now" f2667 | The M9 dog-pile, with people. **Carcinization, stage 3** (every doubter has claws) | E16 + E19 | callback composition | EVERGREEN | Same camera and the same 4-frame clamp ripple as M9: three rust claws clamp the hero's ankle; on "now" a tug, the hero windmills, the stack wobbles | none | 50 f + P4 | 3 | none |
| M17 | 2709-2777 (45.2-46.3) | "hate" f2734 (0.35 s before "That's") | "Not hate", said while caught red-clawed | E14 + E7 | caught-out innocence (reaction archetype) | EVERGREEN | All three whip their claws behind their backs on the same frame; eyes to the ceiling; the aunt whistles (drawn notes, no sound); the uncle's stalks half-retract | none | 68 f | 3 | none |
| M18 | 2777-2862 (46.3-47.7) + P5 | "bucket" f2805 | Reveal: they were standing in a bucket all along | E6 + E15 | crane-up reveal (no device) | EVERGREEN | Crane up and back: the living-room walls curve into the same riveted bucket wall, with **tally marks I and II scratched on it**; the sunset sky ring above; the hero on his stack near the rim | none (caption BUCKET red) | 105 f incl. P5 | 3 | none |
| M19 | 2862-3045 | - | QUIET. Sincere acting only | - | - | - | The doubters look up; the uncle looks at his own claw for a beat | none | - | - | none |
| M20 | 3059-3208 (51.0-53.5) | "hurts" f3080, "fall" f3161 | They brought popcorn to watch him fall, in a **popcorn bucket**. The fall isn't happening | E6 + E7 | acted (bucket pun) | EVERGREEN | Doubters sit on the floor like a cinema row; his shadow climbs off their faces; their faces sour; the uncle freezes mid-bite; on "fall" the aunt slowly lowers the tub. LAST JOKE | none | 148 f | 2-3 | none |
| M21 | 3208-3742 | - | QUIET, sincere. Running format, last return, played straight | E9 (sincere twist) | - | - | Hero climbs past I and II, glances down kindly, crests the rim at sunrise; the puller looks up and scratches **his own tally I** at the bottom. A claw grabs the hero's leg; he doesn't kick back, it slips off, he steps over | none | to 3742 | (sincere) | none |

M10 is held in reserve (section 3.4).

---

## 3. The acted performances (Artist, Choreographer, Director)

Grammar for every beat (MEMER 7c and 7d):
- The eyes lead the head by 3 f.
- A glance takes 10-12 f, eased.
- Lids and brows settle over 10-14 f.
- A blink is 3 f.
- A pose snap is a 1-3 f drawing swap; a big change is a **new drawing**, or 1-2 in-betweens 2 f apart.
- Turns over 30 degrees are redrawn at each in-between yaw.
- The hold is the joke.
- Nothing starts in the last 15 f before a cut.

Each beat lists its phone test (270 px wide) as **k1 -> meme pose**: the silhouette change that must read at a glance.

### M1, frame 0: the hero climbs the air
- **Camera:** low three-quarter, slightly under the crab. The hero crab sits front right and big (about 420 px wide); this is the hook, so the hero dominates. The fisherman sits behind it, larger and soft (as in lookdev frame 1). Slow push 1.00 -> 1.04 over the shot.
- **Hero crab:**
  - The fisherman's ball hand holds it by the back of the shell.
  - Legs: 4 drawings (A, pass, B, pass) on twos, an 8 f loop, from f0.
  - Claws: 2 reach drawings, swapped every 8 f in opposite phase to the legs.
  - Eyes: `lid .45, tilt +18` (determined), `look=(0,-1)` (up).
- **f52 "crabs":** both stalks swing down to the bucket below (`stalk dy -0.8`, 10 f in_out). Hold 12 f, then swing back up (10 f). He has seen the bucket and kept his plan.
- **Fisherman:** three-quarter left, `lid .5`, flat mouth, unbothered. Blink at f70.
- **Phone test:** eight legs splayed in mid-air against the sky, held in a hand.
- **Alternative:** the crab pinches the tip of the fisherman's beard; he doesn't flinch (E12).

### M2, "no lid, nothing on top": the lid goes
- **Camera:** three-quarter rear-side at waist height, so the throwing arm is a silhouette against the bright sky. Locked, with 1% drift.
- **New fisherman drawings:**
  - (a) f188 "no": lid in his right ball hand at the hip; he looks down into the bucket.
  - (b) f195: wind-up in-between, forearm across the body.
  - (c) f201 "lid": backhand flick, arm fully extended behind him, lid leaving the hand. A 2 f swap from (b).
- **The lid:** a galvanised disc with a ring handle. 4 spin drawings on ones. It flies on an eased arc out of frame left over f201-217, with a 2 f smear at release.
- **His eyes never move.** `lid .5`, looking down the whole time. That's the joke.
- **f232 "nothing":** cut to straight top-down into the open bucket. Crabs at the bottom, the sky ring reflected in the water, an empty rim. The hero's stalks point up at the lens. Hold to 302.
- **Phone test:** an arm straight out behind him plus a flying disc, against a pose with the arm down.

### M3, the lid finds the worried man
- **Camera:** over the fisherman's shoulder (his beanie and shoulder big in the near left) onto the passer-by, so the lid is offered toward us.
- **Passer-by:**
  - f302: walks in from the left (4-drawing walk on the spot, 10 f a step, feet on the boards). The lid rolls past him on its rim with a 2-drawing wobble.
  - f340: he stops and picks it up (new drawing, bent, 2 in-betweens).
  - f369 "asks": the lid held at his chest in both ball hands, `wide` eyes, brows up.
  - **f434 "scared":** NEW POSE. He leans back 8 degrees from the bucket and holds the lid out at arm's length toward the fisherman ("you dropped this?").
  - f469 "climb": his eye dots dart down to the bucket (10 f). One sweat drop on his far side.
- Hold to 522.
- **Phone test:** a backward lean with straight arms holding a disc out.

### M4, "just watch": the knowing look
- **Camera:** front three-quarter right, medium close, chest up, at eye level. A slow 2% push from f610 to the cut, centred on his eyes (y about 700).
- **The fisherman:**
  - f522: NEW POSE (a). He leans back against the crate, arms folded over the yellow bib with the ball hands tucked in, head tipped back 6 degrees. This is a big silhouette change from his working pose.
  - f555 "smiles": the mouth swaps (2 f) to a one-sided smirk on the cheek nearer the lens, and the beard corner lifts.
  - f607: the eye dots slide to the lens (10 f).
  - f610 "just": the head turns from yaw 30 to 0 in **new head drawings** at 30, 24, 16, 10, 6, 3, 0, 2 f apart (12 f, eased out).
  - **f622 "watch":** lids drop to `.5`, the near brow goes up, the smirk widens (2 f swap).
- **HOLD 622 to the cut** (76 f with P1). Nothing new after f683.
- **Background:** the passer-by, soft, still in the M3 offer pose. Keep this; M11 pays it off.
- **Garnish (optional):** one drawn glint on the near eye at f622, lit with him. No text.
- **Phone test:** arms folded, head back, facing us, against bent over the bucket.

### M5, the climb (setup)
- **f680 "One":** worm's-eye view up the wall. The hero is small and dark against the bright sky ring. Eyes `lid .45, tilt +20`. This is the "locked in" spec; **reuse it in M13 and M15.**
- **f783 "claw", close side view:** the right claw reaches high, open (new drawing, 2 f swap, 10 f settle), then grips (`open 4`). Three water drops flick off the shell.
- **f835 "claw":** the left claw does the same, with **identical timing**, so the pair is a rhythm.
- "claw" (word 36) is on the uncertain list: it may start 8 f later. The Choreographer checks it by ear and moves both reaches if so.
- **f876 "almost":** crane up to rim level (20 f eased).
- **f913 "top":** NEW DRAWING. The claw tip hooks over the rim, the sun flares behind it, the eyes snap `wide`, `pupil 1.2` with glints.
- **The running format begins:** at the same frame, the claw tip leaves a short scratch on the inside wall, **tally I** (one vertical stroke, about 70 px, bright scraped metal).
- Hold to 963.

### M6, "Then another crab": the petty side-eye
- **Camera:** cut at f963 to the bottom. The puller is close in a low three-quarter view, front left. The hero is small, high at the rim, in frame top right.
- **The puller:**
  - Pose (a): hunched, claws tucked, `lid .55, tilt 0`, stalks forward. Bored.
  - f974: the eye dots slide up-right toward the hero (10 f).
  - **f977 "another":** both stalks swing toward the hero (`stalk` to full, 12 f in_out, redrawn every 2 f). The lids stay flat at `.55`. That flatness is the pettiness.
  - **f990: NEW POSE (b).** The body leans back, weight on the rear legs, and the big right claw rises half-way, opened. This is the wind-up.
- **Garnish:** `memekit.stare_zoom` on the puller's eyes. Snap 4 f at f977, `k 1.25`, ink lines 12 f, hold to f1028, out on the cut. This is the video's **only edit-level device.**
- **Phone test:** a crouched crab against a crab leaning back with one big claw up. The stalk swing alone would fail the test (MEMER 7d).

### M7, the grab and yank
- **Camera:** a locked vertical wide: the wall, the hero near the rim at the top, the puller at the bottom. A 10 px shake for 6 f on the landing (f1160) only.
- **f1031 "grabs":** NEW DRAWING (c). The puller's claw shoots fully up, with a 2 f smear in-between.
- **f1065 "leg":** the claw clamps the hero's rear leg (`open 20 -> 0` in 2 f). The hero's eyes jolt `wide`.
- **f1100:** the puller's eye dots turn to the lens (10 f), deadpan `lid .55`. **Look to camera #2.** He stares at us for the rest of the beat.
- **f1117 "pulls":** the claw comes down in 2 drawings, 2 f apart. NEW HERO DRAWING: belly-up and falling, eye stalks stretched upward (a drag drawing), two claw tips scraping two long scratch lines down the metal from tally I. The fall is gravity-eased (t squared) over 30 f.
- **f1160 "down":** splash at the bottom (6 f of splash drawings). The puller sets his claw down, still looking at us. Hold to 1198.
- **Phone test:** a claw straight up, then a body falling upside down with two long lines above it.

### M8, "He tries again, higher this time"
- **The climb:** reuse the climb drawings at a faster step (every 6 f).
- **f1258 "higher":** the hero passes tally I and scratches **tally II** about 160 px higher (the line draws on over 8 f). The camera tilts up 20 f eased.
- **The puller (insert, small, in frame bottom):** from f1270 his stalk-eyes roll in a slow full circle (24 f, `lid .6`), then NEW DRAWING: deflated, body down 6 px, claws drooped.
- **Phone test:** two tally strokes at different heights; a flat, sagging crab.

### M9, "Three crabs grab him, down he goes"
- **Camera, f1326:** behind and below the hero on the wall. **Record this composition: M16 copies it.**
- **f1350, 1354, 1358:** three claws enter from below (olive, brown and the puller's rust) and clamp three legs, each with a 2 f snap. The three owners' eyes are all `lid .55`, all looking the same way (screen left): synchronised and mindless.
- **f1388 "him":** NEW HERO DRAWING. The claws lose their grip and open, splayed.
- **f1419 "down":** cut top-down. The pile of four crabs lands (4 f squash, 10 f settle). **Only the hero's two eye stalks poke out of the top of the pile.**
  - f1460: the stalks blink (3 f).
  - f1478: NEW DRAWING, the stalks droop sideways.
  - Hold to the cut (end of P3).
- **Placement:** keep the pile between y 700 and 1050 (the DOWN HE GOES caption is BIG).
- **Phone test:** a lump of shells with two little sticks on top.

### M11, "That's why I don't need a lid"
- **Camera:** low three-quarter two-shot, both men waist-up, overlapping and big (Historically staging).
- **f1726:** the passer-by is **in the M3 offer pose exactly** (same drawing). The comedy is that he never moved.
- **f1744:** the fisherman takes the lid (new drawing: his arm out, hand on the lid). The passer-by's hands stay up, now empty.
- **f1788 "lid":** NEW DRAWING. He flips the lid over and sets his steaming tea mug on it like a tray.
- **f1830:** NEW DRAWING. He sips, mug at his lips, eyes `closed` (happy), 2 drawn steam wisps.
- **f1855 "says":** the passer-by's empty hands lower slowly (14 f eased). "says" is uncertain by up to 6 f; nothing is anchored to it.
- **Phone test:** the lid under a mug at his chest, against the lid at arm's length.
- **Alternative (Roll Safe pose, EVERGREEN):** on "lid" the fisherman taps his temple with one ball hand and gives the passer-by the smug look. Use it only if the lid tray can't be drawn readably.

### M12, the ring, then the table
- **f1894:** straight top-down into the bucket. The crabs form one closed ring, each claw clamped on the next crab's rear leg (a wreath), all stalks pointing to the centre. The hero is in the ring.
- **f1915 "each":** the ring settles, then turns slowly (2 degrees a second), like a clock. "in" (f1937) is uncertain; nothing is anchored to it.
- **f1988 "People":** match-cut (or a 12 f dissolve) to a round family dinner table from straight above, with the **same ring diameter and the same centre**.
  - The heads sit in a ring.
  - The human hero (teal) sits where the hero crab sat.
- **f2030 "same":** a crane down and tilt to a three-quarter high view (60 f in_out).
- **Phone test:** two identical rings.

### M13, gym: carcinization, stage 1
- **Camera:** low three-quarter from the hero's side, both chest-up and overlapping. The lookdev frame4 v2 staging stands.
- **The hero:** a 2-drawing curl (30 f each). His eyes use **the hero crab's spec** (`lid .45, tilt +20`).
- **The friend (maroon), f2177 "Who":** his eyes slide to the hero, `lid .55, tilt 0`: **the puller's side-eye spec**.
- **f2210:** his ball hand lifts toward the hero's sleeve.
- **f2225 "impress":** 2 f swap. The ball hand becomes the **puller's rust crab claw** (`CRAB_LOOKS["puller"]`, at least 160 px, above y 1230) and pinches the hero's sleeve. The hero's dumbbell dips 10 px (10 f settle). The friend's face stays innocent.
- **Phone test:** a rust claw on a teal sleeve, where there was a white ball.

### M14, business: carcinization, stage 2
- **Camera:** eye-level three-quarter across a small street stall. The sign hangs in the upper third (y 500-700).
- **f2312 "business":** the hero flips the sign to OPEN (2 spin drawings + an 8 f swing settle), then a NEW POSE: hands on hips, proud smile.
- **f2340:** the uncle slides in from the left (14 f eased), arms crossed.
- **f2367 "never":** his **eyes rise out of his ball head on two stalks.** New drawings every 2 f, stalk length 0 to full over 8 f, eased out. The eyes keep the puller spec (`lid .55`).
- **f2390 "works":** a rust claw from his sleeve flips the sign to CLOSED (2 f swap, 8 f swing). The hero's smile swaps to a flat line (2 f).
- **Lettering:** OPEN and CLOSED are painted on the wood in ARLRDBD capitals, cap height 70 px or more.
- **Phone test:** stalks above the head; a sign word that changes.

### M15, "reading, saving, changing" (setup)
- **Three cut-in-place drawings, one level higher each:**
  - **f2463:** sitting on a stack of books, reading.
  - **f2489:** standing on the books plus a big coin jar, dropping a coin in.
  - **f2548:** standing tall on top in new running shoes, chin up.
- **Camera:** tilts up one level on each word (14 f eased).
- **Eyes:** the hero crab spec.
- The beat is a 3-step rhythm, matching "claw, over, claw".

### M16, "You think you're better than us now?": carcinization, stage 3
- **Composition:** the same camera and composition as M9 at f1326: behind and below the hero, his legs, claws reaching up from below.
- **The three doubters:** friend (claw), uncle (claw and stalks), aunt (both hands now claws, stalks).
- **f2634, 2638, 2642:** three rust claws clamp his ankle in **the M9 ripple timing.**
- **f2667 "now":** a tug. NEW HERO DRAWING: knee bent, arms windmilling. The stack wobbles 2 degrees (10 f settle). The three faces look up, deadpan.
- **Placement:** ankles and claws between y 900 and 1150, above the band.
- Hold through P4.
- **Phone test:** it must read as the same picture as M9. Put the two frames side by side on the sheet.

### M17, "That's not hate."
- **Camera:** low three-quarter on the three doubters, waist-up.
- **f2709:** on ONE shared frame (a 2 f swap), all three whip their claws behind their backs. NEW DRAWINGS: chests out, eyes up and to the left at `lid .3`.
  - The aunt's mouth becomes a small "o", with 3 drawn whistle notes drifting up 40 px over 50 f (no sound).
  - The uncle's stalks half-retract (8 f).
- Hold to 2777.
- **Phone test:** arms gone behind three backs, three faces tipped up.

### M18, "That's the bucket."
- **f2777:** a crane up and back to a high three-quarter view (60 f in_out_cubic, 2777-2837), then rest.
- **What it reveals:**
  - The room's walls curve into **the same riveted galvanised wall as the crab bucket.**
  - Tally marks I and II are scratched on it: the same strokes, at the same relative heights.
  - The rim and the sunset sky ring above.
  - The hero on his stack, near the rim.
  - The doubters below, looking up.
- The walls finish revealing on "bucket" (f2805). Hold through P5.
- **Alternative (stronger laugh, different meaning, ask the lead):** the fisherman's huge face looks over the rim with his M4 smirk. It implies someone keeps people in the bucket on purpose, which the script doesn't say.
- **Phone test:** a big round rim with a sky ring.

### M19, "When you climb, you remind them..." (quiet)
- The uncle's stalk-eyes follow the hero up (12 f eased).
- He looks down at his own claw: NEW DRAWING, the claw raised before his face.
- No joke, no garnish.

### M20, "And that hurts more than watching you fall."
- **Camera:** low and frontal on the three, seated on the floor in a row like a cinema audience. The aunt holds a striped **popcorn bucket**.
- **f3080 "hurts":** the hero's shadow climbs up and off their faces. Their mouths swap to a pained flat line and their brows tilt down. The uncle stops mid-bite: NEW DRAWING, a kernel held at his mouth.
- **f3161 "fall":** the aunt slowly lowers the tub to her lap (20 f eased).
- Hold to 3207. **This is the last joke.**
- **Phone test:** a tub at chest height, then in the lap.

### M21, the close (sincere, no meme)
- **Setting:** the crab bucket again, in warm morning-gold light.
- **f3223 "keep":** the hero climbs past the old tally marks I and II.
- **f3307 "leave":** he glances down at the crabs below. Kind eyes: `lid .2, tilt 0`.
- **f3428 "top":** the claw goes over the rim.
- **f3466 "real":** the sun flares.
- **The twist of the running format:**
  - Below, the puller's stalks slowly rise to look up at him (14 f).
  - He sets his big claw on the wall and scratches **his own tally I at the bottom.**
  - Keep it slow and sincere: no snap, no glint.
- **f3552 "pulls" / f3575 "leg":** an olive claw grabs the hero's rear leg.
- **f3614-3666 "don't pull back":** the hero's claws stay on the rim, his eyes stay forward and calm, and the grabbing claw slips off by itself (12 f).
- **f3696 "keep going":** he steps over the rim, a silhouette against the sun. Hold to 3742.
- **Alternative (human version):** the hero tops the giant bucket's rim, and below, the uncle's claw turns back into a ball hand and touches the first book.

### 3.4 Reserve (not in the pick)
- **M10, "none of them will let one leave" (f1675):** a small olive crab inches toward the wall and four claws snap onto it on the same frame (E19). Cut to keep density at 15/min and leave the eye a 4 s rest after M9.
- **"LOCKED IN" sarcastic label on M5** ("lock in" is current in 2026). Dropped: the climb must stay a sincere setup so the pull lands.
- **Crab cameo doubters** (the puller crab sitting on the gym bench, side-eyeing): weaker than carcinization, because it loses the human faces.
- **Record-scratch freeze at "top" (f913).** Dropped: the gag is the pull, not the freeze.

---

## 4. Punch-up list (voice v1 is locked, so these are label and picture options only; the user decides)

Scored on research 04, section 5.3 (10 points).

1. **"...no lid, nothing on top."**
   - **Narrator: keep as is, with the lid flung in the picture. 9/10, winner** (the picture turns it, and there is no new text).
   - Label: LID: OPTIONAL. 6/10 (explains the joke).
   - Template: "Fisherman's security system:". 5/10 (needs the voice changed, and the setup is too long).
2. **"He tries again, higher this time."**
   - **Picture: the scratched tally II. 9/10, winner** (diegetic, no words).
   - Label: ATTEMPT 2. 7/10.
   - Template: "Speedrun, attempt 2". 6/10 (slang, and it competes with the caption).
3. **"That never works."**
   - **Narrator: keep, with the OPEN to CLOSED sign. 10/10, winner.**
   - Label: an UNC VERDICT stamp. 5/10 (slang, an extra device, and the target turns into a person type).
   - Template: "Uncle, 0 businesses started:". 4/10 (punches down and explains).
4. **"That's not hate."**
   - **Narrator: keep, with the claws hidden behind their backs. 10/10, winner.**
   - Label: JUST ASKING QUESTIONS. 6/10 (4 words, but too much text over the caption).
   - Template: "POV: your biggest supporters". 5/10 (slang, and it spoils the next line's reveal).

---

## 5. Pause requests for the Editor (voice v1 to v2)

Insert silence in the middle of each existing gap. Do not cut a breath. The total stays at 2 s or less.

| # | After the word | Word i | v1 gap now | Insert at v1 frame | Add | Gap after | Why |
|---|---|---|---|---|---|---|---|
| P1 | "watch." | 31 (ends f654) | 0.444 s | 667 | **18 f (0.30 s)** | 0.744 s | The smirk-to-camera needs a 76 f hold |
| P3 | "goes." | 66 (ends f1478) | 0.281 s | 1486 | **24 f (0.40 s)** | 0.681 s | The eye stalks in the pile blink and droop |
| P4 | "now?" | 131 (ends f2689) | 0.350 s | 2699 | **18 f (0.30 s)** | 0.650 s | The tug and stack wobble land before "That's not hate" snaps |
| P5 | "bucket." | 137 (ends f2830) | 0.550 s | 2846 | **20 f (0.33 s)** | 0.883 s (under the 0.9 limit) | The crane reveal rests before the sincere turn |

- **Total: 80 f = 1.33 s.** The video goes from 3959 to 4039 frames (67.3 s). Story pace drops from about 176 to about 173 wpm.
- **Optional P2** (only if the Choreographer finds the M5 hope beat too short): after "top." (word 42, ends f936), insert at f949, +12 f (0.20 s). The total would then be 1.53 s.
- **v1 to v2 shift:**
  - f < 667: +0
  - 667-1485: +18
  - 1486-2698: +42
  - 2699-2845: +60
  - 2846 and after: +80
  - With P2: +12 more from f949.
- The END_CARD_FROM frame moves from 3766 to 3846.

---

## 6. Density check (on v2, story 0-3822 = 63.7 s, end card excluded)

- **Drawn gags counted:** 16. These are M1, M2, M3, M4, M6, M7, M8, M9, M11, M12, M13, M14, M16, M17, M18 and M20.
  - That is **15.1 a minute**, inside the reference range of 10-17.
  - The setups (M5, M15) and the sincere beats (M19, M21) are not counted.
- **Gag at frame 0:** yes (M1).
- **Gags before 10 s:** 3 (M1 at 0.0 s, M2 at 3.35 s, M3 at 5.0-7.2 s). M4 follows at 10.2 s.
- **Strong (3) projected:** 10, which is **9.4 a minute** (reference 5.3, Butterfly 3.7). This is my own sound-off judgement before drawing; the Critic should re-score it on the frames.
- **Edit-level devices:** **1** (`stare_zoom` at f977). The limit is 4 a minute and never two within 3 s.
- **Freezes:** 0.
- **Recognisable named formats:** **2**: the look to camera (M4, 10.4 s) and carcinization (M13-M16, 37.8-45.2 s). Both sit in one 60 s window, which meets the limit of 2. Side-eye, dog-pile and caught-out are counted as acted reaction archetypes, not named formats; see section 8.
- **Looks to camera:** 2 (M4, M7).
- **Named sounds:** 0. **Slang labels:** 0. **Chat screens:** 0.
- **Longest stretch with no gag:**
  - 9.3 s, from 53.5 s to the end of the story. This is the sincere close, quiet by rule; the reference maximum is 12 s.
  - The longest stretch not forced quiet is 4.1 s (M9 to M11).
- **Running format:** the tally marks.
  - I at 15.2 s, the slide scratches at 18.6 s, II at 21.3 s, the same marks on the human bucket at 47 s, and the hero passing them at 54 s.
  - **Twist at the last return:** the puller scratches his own I (57.8 s).
- **Callbacks from the bucket into the people section** (the colour rhyme is in the header):
  - carcinization (the puller's claw and stalks on the doubters, stage 1 to 3);
  - the side-eye spec (M6 to M13);
  - the determined spec (M5 to M13 and M15);
  - the M9 composition and clamp ripple reused in M16;
  - the ring to table match-cut (M12);
  - the same wall and tally marks in the reveal (M18);
  - the popcorn bucket (M20).

---

## 7. Hand-offs

- **Director:**
  - Stage the shots in the order above.
  - M9 and M16 are one composition: lock both together.
  - M12 needs the ring and the table at the same diameter and centre.
  - M18 needs the human-bucket set (the room inside the riveted wall).
  - About 2 s per shot still applies: M5, M7 and M15 are multi-cut.
- **Artist, new drawings:**
  - **Hero crab:** the air-run legs (4) and claws (2); climb reach R and L; the rim hook with wide glinting eyes; belly-up falling with stretched stalks; grip lost with splayed claws; the pile with only the stalks showing, then the stalks drooped; the kind downward glance; the rim step.
  - **Puller:** hunched and bored; leaning back with the claw half up; claw fully up plus a smear; the yank (2 drawings); eye-roll and deflate; looking up and scratching a tally.
  - **Fisherman:** lid at the hip; the flick (plus an in-between) with the arm behind; lean back with arms folded, plus head yaws 30/24/16/10/6/3/0 and the smirk mouth; taking the lid; the lid as a tray with the mug; the sip.
  - **Passer-by:** the walk (4); bending; lid at the chest; the lean-back offer; empty hands raised.
  - **Lid:** 4 spin drawings and a rolling wobble.
  - **Friend:** the claw-hand pinch.
  - **Uncle:** stalks at 4 lengths; the claw flipping the sign; the claw raised before his face.
  - **Aunt:** claws; the whistle mouth.
  - **All three doubters:** reaching up with claws; claws hidden behind the back; seated with the popcorn (the uncle mid-bite, the aunt lowering the tub).
  - **Hero human:** curl up and down; OPEN flip with hands on hips and the smile drop; the stack poses (3); the tugged windmill.
  - **Sets and props:** the OPEN/CLOSED sign; tally marks I and II (bright scraped metal); the dinner table top-down; the human bucket.
- **Choreographer:** every frame above is a stressed-word onset from words.json (v1), so shift them by the section 5 table. Check "claw" (word 36) by ear; its reach may need +8 f.
- **Editor:** apply P1, P3, P4 and P5 as voice v2 (`work/apply_pauses.py`) and re-issue words.json, captions.json and timing.md. The requests are also in section 5 for `../voice_pauses.md`.

---

## 8. What I am least sure of

1. **Carcinization on people against the "round ball hands" rule.** A rust claw replacing a doubter's ball hand is a deliberate metaphor swap, and the other hand stays a ball. It could read as body horror instead of a callback. Show the user M13 as a key-pose sheet before the rest of the people section is drawn. The fallback is the same claw as a **shadow-free prop**: the friend wears a crab-claw oven mitt. That is weaker but safe.
2. **Format count.** I count the side-eye, the dog-pile and the caught-out pose as acted reactions, not named formats. If the Critic counts the side-eye (M6) as a named format, there are 3 in one 60 s window. The fix is to drop the `stare_zoom` garnish so the side-eye stays pure acting.
3. **M20 popcorn tone.** The line is empathetic ("it hurts them"), and the popcorn mocks the doubters a little. If it feels mean, the reserve is the friend's claw reaching for the wall and pulling back (sincere, not a joke). The last joke would then be M18 at 47.7 s, making the quiet stretch about 15.6 s, over the 12 s reference maximum.
4. **Both looks to camera are used** (M4, M7). If the Director wants one for the close, cut the puller's stare in M7 and keep his eyes on the hero.
5. **The M18 set cost.** A living room inside a bucket is the biggest new drawing in the plan. If it is too much, a slower crane that reveals only the rim and the tally marks above the room still pays off.
6. **The stalk-only reads (M6, M8)** are exactly what failed the army phone test. I've given each one a body pose change; the Artist must still check them at 270 px.
7. **Strength scores are projections** from the plan, not from frames. The Critic must re-score them.
