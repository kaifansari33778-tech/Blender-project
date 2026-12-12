# Memer: lessons (dated)

Add what worked and what failed after every job. Newest at the bottom.

## 2026-12-09: memes in our style (study research/05, kit kit/memekit.py, samples video/army/work/meme_samples)
- Worked: measuring our own videos before planning. The army video already had the reference gag rate (13.2/min) but only one strong gag; the job is strength, not count.
- Worked: drawing devices on caption-free stills (`render.py still F OUT --nocap`) and redrawing the build's own caption on top. Compositing on the finished file first zoomed and greyed the burned-in caption with the picture.
- Worked: lighting plates as forms (lighter top, one crisp shadow band, warm rim from `palette(img)`) and using the caption font with its hard shadow: the devices sit beside the stopwatch and gold titles as one family.
- Failed: a red stamp multiplied onto Xerxes' red parasol disappeared. Fix: the claim goes on a paper slip and the stamp lands on the slip's corner.
- Failed: the snap zoom aimed at a back-view head (Skanderbeg, f1760) framed a helmet, not a face. A stare zoom needs a face drawn toward the lens; choose the frame for the face first.
- Failed: the first freeze ran 96 frames, into the next phrase ("And number one"). Fit the freeze to the silence and end it on the cut (`n` parameter).
- Failed: the first freeze target was placed from a later frame (4150) while the freeze held 4141; the robber had not risen into the door yet. Read the target position on the frozen frame itself.
- Failed: "25 YEARS, STILL UNBEATEN" was not true (Berat, 1455). Every device line goes through the fact sheet.
- Failed: the split left a dark empty slab under the panels, which is a flat card; the lower panel now runs on under the caption band.
- Learned: the army narration has no silences inside its sections; any meme beat needs a pause request.
- Learned: planned true-detail gags (the Spartan's comb, Simo's snow cheeks, the domino) were lost in drawing. A meme cannot rescue a detail that was never drawn big enough; flag them to the Artist in the plan.

## 2026-12-09: acted memes on the army video (kit/acted.py, video/army/work/meme_acted)
- Worked: rendering through the real `Renderer.draw(f)` with small hooks (source-patched face lines, wrapped `head`, `pic`, `lach_bust`, `kept_scene`, `layered`). Every acted frame has the shipped camera, light, grade and caption with no copy of the shot code.
- Worked: a meme clock with a held global frame. The performance plays on while the picture's world waits, which turns "needs a pause" into an exact number of frames for the Editor.
- Learned: `army_g3_lib.kept` and `g4r5.kept_scene` delete older cache files with the same name. An override must never go through them; cache to a scratch folder.
- Learned: the face kits already carry what a meme needs (look, lid, lid tilt, shut per eye, brow tilt and lat, mouth presets, head yaw). Most acted memes are eye and lid timing, not new bodies.
- Learned: a one-eye-open read needs the NEAR eye to open. The far eye on a three-quarter head is too small to carry the joke.
- Failed (lead review): round-1 memes 01, 03, 04 and 06 were eye, lid and brow tweaks on the same body. At phone size, nothing happened. The redo gives each a new pose drawing:
  - Xerxes leans back with a hand to his chest and a big sweat drop;
  - Skanderbeg sips from a goblet (new arm drawings), then a smug exhale;
  - Bishnu sleeps slumped with drool and Zs, then snaps upright with his hand on the kukri;
  - Lachhiman gets a new low-angle face with the brim shadow, eye glints and a slow push.
- Learned: `Plane.add` only brightens pixels that already have paint. A breath puff in empty air needs `flat(..., blur=)`.
- Learned: test the silhouette at 270 px wide before reporting. A white ball hand on a purple robe reads; a lean of 50 px on a 1920 frame does not.

## 2026-12-09: crab_pulls meme plan (video/crab_pulls/meme_plan.md)
- Worked: planning every meme as a body performance first (new pose per beat, phone-test line per beat) and putting garnish at one edit device for the whole video.
- Worked: the callback layer comes from the cast design itself: colour rhyme (hero blue/teal, puller rust/maroon), shared eye specs (determined, side-eye) and one composition reused (the clamp ripple), so the people section reads as the bucket again without labels.
- Worked: a story-built running prop (the lid) beats a named format (Roll Safe kept as the alternative); it also keeps the named-format count at 2 in 60 s.
- Learned: a locked voice turns punch-ups into picture or label options only; say so in the plan.
- Learned: the Editor's 0.9 s gap ceiling caps a pause request (P5 cut from 24 to 20 f).
- Open: carcinization on ball-hand people may clash with the round-hands rule; get a key-pose sheet approved before drawing the section.

## 2026-12-09: genius_habits meme plan (video/genius_habits/meme_plan.md)
- Planned from transcript_rough.txt (no words.json yet): every frame marked rough, re-anchor at stressed word +1 f (user rule for this video).
- The user suggested a tally; crab_pulls already uses scratched tally marks as its running format, so the repeat rule moved it to a 5-bulb fairy-light counter whose last return becomes a "charging" battery. Lesson: check the gag log before accepting a suggested running format, and offer the suggestion as the alternative.
- Payoff built from a silent co-star (the cat) mirroring each habit with a true cat behaviour; risk: background mirrors must be drawn big (25%+ width) or the payoff fails.
- Fact flags matter for listicles: the messy-desk study (Vohs 2013) failed a 2019 replication; the night-owl study also says under 7 h sleep hurts, so never draw "no sleep = smart".

## 2026-12-10: two_frogs meme plan (video/two_frogs/meme_plan.md)
- Planned from transcript_rough.txt while the Editor made frames: every gag keyed to its WORD, rough seconds only.
- Worked: the hero's running gag came from a true animal behaviour (foot-flagging frogs wave because calls are hard to hear near waterfalls). A true detail that re-reads after a reveal beats an invented one.
- Worked: a "like" with no UI (the crowd's synchronized nod) lets a comment section be acted with no chat screen; it then pays off on a side character (frog 1 nods along).
- Learned: on a story with a disability reveal, list the banned gag shapes up front (smile-and-nod, cupped ear, muffled sound, "huh?" face) so no earlier gag mocks it in hindsight.
- Learned: a callback payoff should reuse the exact earlier frame and re-light it; redrawing the composition loses the read.

## 2026-12-11: one_year_king meme plan (video/one_year_king/meme_plan.md)
- Planned from transcript_rough.txt, keyed to WORDS. The running gag (an hourglass in a locked throne-room camera) came from the story's own gap ("trying not to think about the end"), and it beat the lead's tally idea because it is wordless and not a repeat of crab_pulls' tally or genius_habits' bulb counter.
- Learned: check whether the story's sincere line matches a live meme. The reveal "while they enjoyed the palace, I built a new one" matches the live "while they are out partying" format (revived Oct-Nov 2026); I flagged it, so the reveal is not heard as a joke.
- Learned: a payoff that sits next to a no-joke line should be warm (a smile, a face change on a reused frame), and it should end before that line starts.
