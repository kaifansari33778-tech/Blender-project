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

## 2026-12-09: crow_resentment meme plan (video/crow_resentment/meme_plan.md)
- First fable with a sincere moral: 12 gags, 11 of them before the turn (38.4 s); everything from "thinner" to "is you" is quiet; one light payoff at the CTA.
- Running gag built from the hero's own true body language (a bird's one-eye head tilt, "the lock-on") instead of a counter; its last return turns sincere ("eyes never left that door"), and the payoff is a person copying the pose. Lesson: for animal heroes, look for a true species behaviour first.
- Fact trap: the viral "crows hold grudges for 17 years" is unpublished data that actually says the scolding FADED by 2023. Check the primary source behind every viral animal fact before it reaches a label.
- Plants that pay off sincerely (the stone, the window, the fence composition) are not gags; list them apart so the Director draws them but nobody plays them for laughs.

## 2026-12-10: fish_market meme plan (video/fish_market/meme_plan.md)
- First motivational essay (no story): the gags live in the concrete half (fish market, perfume shop, complainers vs builders); from "So before you plan your next five years" on it is sincere. 9 gags + 1 CTA payoff.
- Running gag built as a prop that ABSORBS each room (the hero's "MY 5-YEAR PLAN" notebook: fish drop, spritz, coffee ring, sketches). Lesson: for an essay, make the theme a carried object; its title plants the sincere line, its pages become the sincere picture, and the CTA calls back the first room.
- Trio design by shared silhouette and light (complainers slump in grey, builders lean in under warm lamps) plus one constant hero colour (mustard) that clashes in one room and belongs in the other: the colour tells the story without labels.
- Fact traps for self-help scripts: "average of the five people" (a saying) and "complaining shrinks your brain" (viral, unsourced) stay off screen; nose-blindness (olfactory adaptation) is true and carries the stink gag.

## 2026-12-10: dog_farmer meme plan (video/dog_farmer/meme_plan.md)
- Sad parable, 7 light gags (3 "b"), no frame-0 gag, quiet on the rescue, the bite and everything from "80%" on. Running device built as TWO escalations crossing on one prop (the dinner service grows, the dog's gratitude shrinks) in one locked composition; its payoff is sincere (the same flourish lifts the basin on one bone), and a match cut carries it into the lesson (bowl -> 5-tier tiffin, which draws 80/20 exactly as 4 of 5 tiers). Lesson: when the script has a number, look for a prop that can BE the number. Fact trap: draw a raw large-animal bone, never a cooked one (cooked bones splinter).

## 2026-12-11: old_mountain meme plan (video/old_mountain/meme_plan.md)
- Folk tale that turns dread to joy, 5 gags (1 "b"), frame-0 gag, quiet from "He lived a long, happy life" on. Running device chosen so the turning question IS a move on it: the old man's own abacus (jupan) counts his life down, the boy does the "twice?" sum on it, it counts up through the rolling montage, and the last line is one bead flicked up. Lesson: when the story turns on a sum or a rule, pick the prop that does that sum, and let the turn reverse its direction. Composition rhyme (one top-down camera for the landing, the bed and the laughing grass angel) carries the dread-to-joy turn with the sound off. Cut after the Writer's factsheet: a "villagers tiptoe round the cursed hill" gag, because a colonial school reader once used this tale to mock "superstitious" Koreans; a folk belief is never the butt, the over-literal reading is. Read the factsheet's respect notes before locking any gag on a culture's belief. Traps: a round grassy hill reads as a Korean grave mound (draw a slope with a path), and "his face went white" cannot be drawn on a white ball head without a blush mark to drain.

## 2026-12-11: friends meme plan (video/friends/meme_plan.md)
- Modern loyalty parable, 6 gags (2 "b"), frame-0 gag, quiet on the losses, "I'm not okay", Theo's help and everything from "Your good days" on. Running device taken from the script's own metaphor (THE ROPE): exits leave fray tufts, Theo's hold is a knot he tied round his waist, and the spare key on a loop of the same cord carries the rope into the real story. Lesson: when the script names its metaphor in the hook AND the lesson, make that the prop, and give the two sides opposite marks on it (fray vs knot). The comic high point (the six pop up in ONE frame) mirrors the hook ("one by one"): an exit and a return drawn as opposite timings read with the sound off. Group chat with chat screens off: act it with phone glow on faces, synced thumbs and the people themselves. Check the narration's counts (2 read + 1 heart + 3 wrote = 6) and give each friend a fixed role. Trap: a sincere line that describes a gag picture ("only hold the rope when you're already safe") must not be spent on the gag; keep the party hats off it.

## 2026-12-13: lizard_chicken meme plan (video/lizard_chicken/meme_plan.md)
- Dark fable, 6 gags (2 "b"), frame-0 gag, cold from "Every night, the lizard took one" (except the frog "b"), sincere from "Psychologists" on. The comedy cools with the flock: warm-dark, then dry, then cold. Running device = a two-faced prop the script names (THE ROCK: honour on the side the victims see, a pile of their coloured feathers on the side only the audience sees); payoff turns the camera's privilege into the viewer's act ("Now you will": the predator looks back into the lens). Lesson: in a "nobody saw it" story, let the audience see the evidence from the first morning and make the payoff about being the first one who looks. The strongest gag came from one drawing that reads two ways (a hero's rescue = a predator carrying prey), reused pixel-identical as the repeated "staged rescue". True species detail again carried the lip-lick (a monitor's forked tongue flick). Trap: the lead's "implied kill" contradicts the user's standing rule (a named kill is shown happening; never brief "no gore"); stage it as a shadow and flag it, never silently pick one. Lesson part: ball-head people with the villain's silhouette as their shadow, and costume colours that rhyme with the animals, keep the fable thread without showing abuse.
