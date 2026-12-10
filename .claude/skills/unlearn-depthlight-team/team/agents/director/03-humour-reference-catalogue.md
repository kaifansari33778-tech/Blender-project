# 03 — Humour reference catalogue: the visual gags of ten Historically Shorts

Made 2026-12-04 for the user's note that our videos lack the visual jokes the reference Shorts are full of. The aim is to learn the craft: **ordinary narration made funny by the picture**. Nothing here is to be copied into our videos. Using one of these specific gags (the same object doing the same job on the same kind of line) is a blocker for the Critic.

## Sources and method

- Ten Shorts in `reference/shorts/<id>/video.mp4` (1080x1920, 60 fps). Six were already there. Four were added from the channel's Shorts list, chosen because their topics differ from the six and the titles suggested plenty of gags: `mvdD6aMkxyE` (why the French hated potatoes, 59 s), `xD4pNo3VbSI` (the London beer tsunami, 85 s), `4JTpX2wPYu4` (why risk a duel, 72 s), `BteeqtodOng` (the smallest empire in history, 88 s). Each was downloaded with its auto-captions (`video.en.json3`).
- Words came from the YouTube auto-captions, which have word timings. Faster-whisper was not needed. Ours came from `video/mithridates/words.json`.
- Frames: `agents/director/work/humour/prep.py` made one frame per second for every video. Each frame was labelled with its time and the words spoken around it (`work/humour/sheets/*.jpg`, 51 sheets). Every sheet was looked at by eye. Cut lists are in `work/humour/<id>_words.txt`.
- The catalogue is data: `work/humour/gags.py` holds one row per gag. `work/humour/build.py` computes the measurements, writes the tables below and makes the contact sheet. To add a video or fix a row, edit `gags.py` and run `python build.py stats|tables|sheet|doc`.
- **What counts as a gag:** a thing in the picture that is there to be funny, through exaggeration, a wrong thing in the wrong place, a modern format, a comic face or a joke label. A plain illustration of the line does not count (a map with an arrow, a caption made bigger). A counter or chart counts only when it carries a joke.
- **Strength** (sound-off test): 3 = funny with the sound off; 2 = clearly a joke once you hear the line; 1 = a small comic touch.
- **Source:** P = the narration is plain and the joke is only in the picture. B = the script jokes and the picture adds a different joke of its own. S = the picture only illustrates a joke the script already makes.
- Times are within ±0.5 s, read from 1-fps sheets. Hold = how long the gag stays on screen. The Pope Short's running rank HUD (72 s) is left out of the hold figures.
- Contact sheet of 24 of the best gag frames, sized for a phone: `agents/director/work/humour/gag_frames.jpg` (1080 x 3264, 4 across).

## Measurements

| Measure | Reference (10 Shorts, 777 s) | Ours (Mithridates, 91 s of story) |
|---|---|---|
| Gags | 176 | 16 |
| Gags per minute | **13.6** (one every 4.4 s); range 10.1 to 17.8 | 10.6 (one every 5.7 s) |
| Strong gags (funny with sound off) per minute | **5.3** | **0.7** |
| Picture-only (P) | **74 %** | 31 % |
| Script and picture both joke, differently (B) | 16 % | 0 % |
| Picture only illustrates the script's joke (S) | 9 % | **69 %** |
| Hold, median (range) | 3.7 s (0.5 to 8.6 s) | 2.0 s (1.4 to 3.2 s) |
| Gag starts on a stressed or key word | 82 % | 88 % |
| Modern references | 35 % of gags, **4.8 per minute** | 19 %, 2.0 per minute |
| Look or act to camera | 7 in 10 videos (0 to 1 per video, at most 2) | 1 |
| Gags on death, killing or suffering lines | 24 % of all gags | 19 % |
| First gag | at 0.0 s in 9 of 10 (2.5 s in the other) | at 2.0 s (weak) |
| Longest stretch with no gag on screen | usually under 5 s; longest 12 s (Elba, a sea-crossing stretch) | **12.3 s** (65.9 to 78.2 s) |

**Most common gag types** (one gag can have several types; counts out of 176):

1. Reaction face or take: 40 (disgust, sweat drop, face-palm, panic, double take, idiot pose, face fall)
2. Picture contradicts or undercuts the words: 31 (smug villain in front of a funeral, "accidentally" shown as slapping a big button)
3. Literalised phrase: 30 ("go down" as a 10-ton weight, "had his eyes on" as binoculars, "fanboy" as a fan T-shirt)
4. Anachronism or modern object: 25 (airport scanner, pizza delivery, cars in the wave, foam finger)
5. Label, sign or joke lettering: 23 (gravestone joke, "MYTH" stamp, weights that spell a word)
6. Game UI or game text: 17 (mission passed, +1 pick-up, critical hit, hunger bar, GG, remove? button)
7. Background gag: 15 (spies at the window, joke text to read on pause, a cameo creature in the sea)
8. Internet meme or slang: 15 ("patience maxxing", "RIP bozo", "nothing ever happens", "BRUH", ban hammer)

Next come escalation (14), callback (14), stat overlay (13), icon bubble (12), deadpan (11), scale (10), slapstick (8), cameo (7), chat or phone screen (7), fake document (7), look to camera (6), costume stereotype (6), and reveal, mock-epic and freeze or grey-out (5 each).

**Where gags cluster:**

- **The first 10 s run hottest:** 20.4 gags per minute, against 12.8 in the middle and 11.4 in the last 10 s. Every video opens on a gag, usually in frame 1. Most have three or four gags before 10 s.
- **The middle is steady:** a new gag every 4 to 5 s, each held about one beat (3 to 4 s). They come one at a time and rarely overlap, except for a running overlay (rank HUD, quiz show) sitting under the others.
- **The ending is one punch picture**, often dark or deadpan, with Subscribe on it: a blank stare, a guillotine, blood splats with a smiling lamp, "WAR: OVER", a "BRUH" headline.
- **They do not stop for death.** 43 gags sit on death or suffering lines. Suiyang has 14 of its 19 gags on cannibalism lines; the beer Short marks eight deaths with a game kill-feed. Gags thin out only where the aftermath is revealed (Suiyang 74 to 81 s: the gates open on the two survivors, with no gag for 7 s). **This is where we deliberately differ** (DIRECTOR.md section 7: civilian deaths go quiet). Learn the timing from them, not their treatment of victims.
- **Who reacts:** in 40 gags a character's face does the joke, nearly always someone inside the scene (worker, guard, villain, map country, even a house). Looks to camera are rare, 7 in 10 videos, and are kept for the narrator's aside or the ending.
- **Modern references:** about 5 a minute. They are mostly **formats**: game UI, chat, phone ads, quiz shows, newspapers, awards, crime scenes, delivery. Pop-culture cameos (famous cartoon characters) are a minority, 7 in all. Our rules forbid brands and copied characters, so the formats are what to learn from.

**Per video:**

| Short | Length | Gags | Per min | Picture-only | Modern | Strong |
|---|---|---|---|---|---|---|
| Kings and poison | 71 s | 21 | 17.8 | 81 % | 10 | 8 |
| How to be Pope | 80 s | 21 | 15.7 | 71 % | 11 | 11 |
| Weird borders of the USA | 95 s | 16 | 10.1 | 62 % | 1 | 3 |
| Siege of Suiyang | 95 s | 19 | 12.0 | 79 % | 5 | 6 |
| Paraguayan War | 84 s | 19 | 13.6 | 63 % | 5 | 8 |
| 500K bunkers | 48 s | 12 | 15.0 | 83 % | 10 | 8 |
| French and potatoes (added) | 59 s | 16 | 16.2 | 88 % | 6 | 6 |
| Beer tsunami (added) | 85 s | 20 | 14.1 | 65 % | 5 | 9 |
| Why risk a duel (added) | 72 s | 17 | 14.1 | 71 % | 6 | 7 |
| Smallest empire (added) | 88 s | 15 | 10.2 | 87 % | 3 | 3 |

## What they do that we don't

1. **The narrator stays plain and the picture tells the joke.** Three in four of their gags are in the picture only. We did the reverse: 11 of our 16 gags draw a joke the script already makes ("next on the menu", "trust issues", "wellness routine", "interpreter"). Research 02 rule 52 says one clown per moment. **When the line is plain, the picture jokes. When the line jokes, the picture plays it straight or adds a different joke.**
2. **Strong gags come four times as often or more.** They have 5.3 sound-off gags a minute; we have 0.7. Our counters, scrolls and bubbles explain things, but they are not funny.
3. **Faces act.** Disgust, sweat drops, face-palms, panic, the idiot pose, the smug foreground and the flat deadpan all appear on almost every shot. Our faces are mostly pleasant and neutral. Every shot needs a face that tells the viewer how to take the line, and the face should be against the line half the time.
4. **Plain lines get turned into a familiar format.** Contacting a bishop becomes a chat screen, a dilemma becomes a quiz show, a total becomes a prize cheque, a good deed becomes an award, a defeat becomes a game death screen. They manage about 5 a minute; we managed 2.
5. **Figures of speech become objects.** "Go down", "had his eyes on", "fanboy", "lucked out", "used to", "ban". Many of these phrases are not idioms in the script at all; the director spotted one hidden in a plain line. We drew only the idioms the Writer had planted.
6. **Words appear inside the picture as jokes.** A gravestone line, a stamp, a headline, a cheque, a status line, weights that spell a word, small joke text that rewards a pause. Our lettering only labels things (source tags, name titles, counters).
7. **Wrong-scale props.** A drumstick as big as a head, a baguette held like a sword, binoculars as big as the face, a vat that fills the frame, a crown too big for the wearer.
8. **The third item of a list is absurd** (bunkers on beaches, in mountains, in a toilet), and plain lists are staged as escalation. Our lists are counted, not escalated.
9. **A running device returns two or three times with a twist** (rank HUD, quiz show, pixel potato, newspaper masthead, award rosette, the 70 % crate). We did this once (the tickets) and it was our only strong gag.
10. **Background and edge gags.** Spies at the window, heads rising from the bottom edge, a hand pinning an award on someone from off-screen, a creature in the sea. Our backgrounds hold guards who barely react.
11. **Gag density never dips for more than about 5 s.** Our last third has 12 s with no gag before the dark ending. That stretch is the war-and-collapse section, which could have carried jokes at the leader's expense.
12. **Each gag is held for a full beat**, a median of 3.7 s. That is long enough to read the lettering and the face. With our 2 s cuts, a gag has to carry across a cut (keep the prop and change the angle) or land in the first frame of the shot.
13. **The ending is a punch picture, not a fade-down.** This is compatible with our end card: the punch picture goes before it.

## The catalogue

Columns: time on screen, hold, the narration at that moment, what the picture shows, gag types, source (P/B/S), how it is drawn, whether it lands on the stressed word, whether it is a modern reference, whether it is played to camera, whether the line is about death or suffering, and strength (1 to 3).


### Kings and poison (IQSpWEA1BL4, 71 s): 21 gags, 17.8 per minute

| # | Time (s) | Hold | Words at that moment | What the picture shows | Gag type | Source | How it is drawn | Stressed word | Modern | Cam | Dark line | Strength |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0-2.1 | 2.1 | "Being a king is a very hungry job" | King seen from behind gnaws a drumstick as big as his head; long table of roasts runs away | literalised phrase, scale | B | giant prop, cheek bulge | Y | N | N | N | 2 |
| 2 | 2.1-4.7 | 2.6 | "I know, sounds weird, but hear me out" | Two cooks spy through the window; on 'hear me out' the maid grins and lifts a knife at the chef | background gag, reaction face or take | P | window peepers, evil grin, knife | Y | N | N | N | 2 |
| 3 | 4.7-7.8 | 3.1 | "everyone kinda just wants to kill you" | Swords, pistols, ray guns, a sci-fi turret and a rocket launcher poke in from every edge; king stays smug | anachronism / modern object, escalation or accumulation, deadpan stare or flat face | P | weapons entering from edges, smug face held | Y | Y | N | N | 3 |
| 4 | 7.8-11.4 | 3.6 | "most common way rulers got killed is by poison" | King drinks; cooks peep round the door; on 'poison' he turns purple, spiral eyes, drip at mouth | reaction face or take, background gag | P | colour change, spiral eyes | Y | N | N | Y | 2 |
| 5 | 11.7-15.5 | 3.8 | "Maybe the servant dropped some poison on your delicious steak" | Servant sprinkles poison with a big grin while the king laughs, unaware, behind her | picture contradicts or undercuts the words | P | viewer-knows-first, grin | N | N | N | N | 2 |
| 6 | 15.8-20.4 | 4.6 | "It's impossible to know if your food is safe. So, what can you do?" | Two giant heads study a pixel-censored steak with a magnifier; one prays; eye swells in the lens | label, reaction face or take | P | censor pixels, magnified eye | N | Y | N | N | 2 |
| 7 | 20.4-22.7 | 2.3 | "you employ: the taster" | Spotlight snaps on a hero pose on a pedestal; caption grows | reveal, mock-epic | P | silhouette then spotlight, hands on hips | Y | N | N | N | 2 |
| 8 | 22.7-26.9 | 4.2 | "Every meal ... this poor guy had to take the first bite" | Crowned bowl slides past an airport security scanner and barrier; taster's glum head leans in | anachronism / modern object, reaction face or take | P | warning sign, hazard barrier, glum eyes | N | Y | N | N | 3 |
| 9 | 26.9-31.1 | 4.2 | "If the food was poisoned, he'd find out first" | Taster sinks below the table; only his hand stays up, one finger raised for 'first' | literalised phrase, slapstick | P | hand-only acting | Y | N | N | Y | 3 |
| 10 | 31.1-33.5 | 2.4 | "But this plan wasn't foolproof" | Taster smug again, a stopwatch planted on his head | background gag | P | prop on head | N | N | N | N | 1 |
| 11 | 33.5-35.5 | 2.0 | "What if the poison was a slow killer?" | Style switch: his face turns ugly-realistic, lightning behind | freeze, internet meme or slang | P | art-style switch | Y | Y | N | N | 3 |
| 12 | 36.2-38.5 | 2.3 | "feel completely fine" | Pixel chicken leg and a green '+1' pop over his head | game UI or game text | P | pixel icon, +1 | Y | Y | N | N | 2 |
| 13 | 39.0-41.0 | 2.0 | "and then hours later drop dead" | Night falls, he is gone; gravestone 'RIP BOZO #67' rises | label, internet meme or slang | P | gravestone lettering | Y | Y | N | Y | 3 |
| 14 | 41.0-43.5 | 2.5 | "By then, the king had already eaten the same meal" | Chalk outline with a crown, numbered evidence markers, crime-scene tape | anachronism / modern object | P | tape lettering, markers | N | Y | N | Y | 3 |
| 15 | 43.5-48.5 | 5.0 | "a serious dilemma for rulers since basically the start of humanity" | Ghost kings of different ages rise one by one, shrugging; skull flask grows | escalation or accumulation | P | stacking figures | N | N | N | Y | 2 |
| 16 | 52.0-53.5 | 1.5 | "locking down their kitchens" | Heavy doors slide shut over the whole kitchen | literalised phrase | S | doors as a wipe | Y | N | N | N | 1 |
| 17 | 53.5-54.8 | 1.3 | "like military bases" | Bearskin guards rise in front of the doors, a security camera peeps over | literalised phrase, anachronism / modern object | S | CCTV camera | Y | Y | N | N | 2 |
| 18 | 54.8-58.5 | 3.7 | "chefs with big families and many kids" | Chef, wife and kids pop up one per word until the frame is packed | escalation or accumulation | S | pop-ins | Y | N | N | N | 2 |
| 19 | 58.5-62.8 | 4.3 | "the chef's entire family will go down with the king" | Maid's head laughs in the corner; a '10 TON' weight drops on the family | literalised phrase, slapstick, label | P | cartoon weight with lettering | Y | N | N | Y | 3 |
| 20 | 62.8-68.0 | 5.2 | "Some rulers ... deliberately took poison each day" | A famous cartoon princess on purple drips poison from a pipette | pop-culture cameo | P | pop-culture lookalike | N | Y | N | N | 2 |
| 21 | 68.0-70.8 | 2.8 | "just to build a natural immunity. Subscribe." | Same princess, blank deadpan stare at us; SUBSCRIBE button lands on her forehead | deadpan stare or flat face, look or act to camera | P | held blank face | Y | Y | Y | N | 3 |

### How to be Pope in 55 years (2IoM5KZNTvQ, 80 s): 21 gags, 15.7 per minute

| # | Time (s) | Hold | Words at that moment | What the picture shows | Gag type | Source | How it is drawn | Stressed word | Modern | Cam | Dark line | Strength |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0-1.0 | 1.0 | "Here's how to guarantee to become" | Creepy-grinning old cleric lowers the papal hat onto the smiling hero | reaction face or take | P | creepy grin | N | N | N | N | 1 |
| 2 | 1.0-3.3 | 2.3 | "a pope in about 55 years" | 'MISSION PASSED! RESPECT +' in gold, '55 YEARS' in red | game UI or game text | P | game win lettering | Y | Y | N | N | 3 |
| 3 | 3.3-5.0 | 1.7 | "First, you have to be born a man" | Birth seen from below; glowing baby gets a 'DOODLIE LV.1 HP' plate | game UI or game text | P | character plate | Y | Y | N | N | 3 |
| 4 | 5.0-8.3 | 3.3 | "eliminates about 50% of your chances. Sorry, ladies" | 'HOW TO POPE 1- (male sign)' on a blackboard; pan to girls from other cartoons slumping | pop-culture cameo, reaction face or take, label | B | blackboard, slumped pupils | Y | Y | N | N | 2 |
| 5 | 8.3-80.0 | running | "(running from 'baptised' to the end)" | HUD: 'YEARS PASSED' arc counter and 'RANK: PLEB' that becomes CATHOLIC, PRIEST, BISHOP, CARDINAL, POPE | game UI or game text, stat overlay, callback or running gag | P | fixed overlay top right | Y | Y | N | N | 3 |
| 6 | 10.5-15.8 | 5.3 | "1 to 2 years ... history, theology and scripture" | Board says 'BAPTISM PREPARATION 2026-2028'; books land in his arms one per subject; he sweats | escalation or accumulation, anachronism / modern object, reaction face or take | P | modern dates on board, sweat drop | Y | Y | N | N | 2 |
| 7 | 15.8-20.8 | 5.0 | "contact your local bishop and ask if he will sponsor you" | Phone chat: 'HELLO', 'SPONSOR ME?? PLS???', typing dots, selfie reply 'K'; crying-meme phone charm | chat, internet meme or slang | P | chat bubbles, one-letter reply | Y | Y | N | N | 3 |
| 8 | 20.8-24.8 | 4.0 | "full funded education for the next 7 years" | Bishop thumbs-up; graduation cap and '$$$$$' pop on the hero | label, anachronism / modern object | P | cap, dollar signs | Y | Y | N | N | 2 |
| 9 | 24.8-29.8 | 5.0 | "pledge your full obedience to him" | Bishop's huge head in the foreground, hero tiny on a long red carpet | scale | P | size contrast | N | N | N | N | 2 |
| 10 | 29.8-32.8 | 3.0 | "Kiss his hand ... and then aim for his job" | Hand kiss in profile; light drops and his eyes narrow sideways | reaction face or take, picture contradicts or undercuts the words | B | sly side-eye, light change | Y | N | N | N | 3 |
| 11 | 32.8-38.8 | 6.0 | "appear completely humble ... for the next 20 years" | Praying face; 'PATIENCE MAXXING' huge words; counter runs 9 to 29 | internet meme or slang, stat overlay | P | meme lettering over held face | Y | Y | N | N | 3 |
| 12 | 38.8-44.3 | 5.5 | "your bishop will meet in secret with his colleagues" | Three bishops loom over 'POTENTIAL BISHOPS' papers with red-crossed faces, candle | fake document | P | document with faces and Xs | N | N | N | N | 2 |
| 13 | 44.3-49.3 | 5.0 | "If your name ... is on the list and the current pope approves" | Joke biography readable on pause ('I wonder if someone's gonna read this stuff'); stamp lands | fake document, background gag | P | small joke text, stamp | Y | N | N | N | 3 |
| 14 | 49.3-51.3 | 2.0 | "You now manage a massive region" | Strategy-game map seen from above | game UI or game text | P | game-map look | N | Y | N | N | 2 |
| 15 | 51.3-54.8 | 3.5 | "Pledge obedience to the Pope ... and secretly aim for his job" | Waves a foam finger reading 'POPE', then hides it behind his back with the sly look | anachronism / modern object, callback or running gag | B | foam finger, repeat of sly look | Y | Y | N | N | 3 |
| 16 | 54.8-58.0 | 3.2 | "you need to become a cardinal" | Framed papal arms wipe across; he is now a red cardinal bird | pun, literalised phrase | P | object wipe, transformation | Y | N | N | N | 3 |
| 17 | 58.0-60.0 | 2.0 | "Impress him over the next 20 years" | Pope on balcony gives two thumbs up | reaction face or take | P | thumbs up | N | N | N | N | 1 |
| 18 | 60.0-65.3 | 5.3 | "Wait for the Pope to resign or die (mainly die)" | Cardinal in front grins at us with a pocket watch while the Pope behind ages and falls | look or act to camera, picture contradicts or undercuts the words | B | grin to camera, ageing behind | Y | N | Y | Y | 3 |
| 19 | 65.3-69.3 | 4.0 | "Of all the 120 cardinals" | Rows of tiny cardinals; front row has moustaches, goggles, sunglasses | background gag, pop-culture cameo | P | odd faces in a crowd | N | N | N | N | 1 |
| 20 | 69.3-76.3 | 7.0 | "your homies from kindergarten did as well" | Group chat: 'IT'S TIME', 'IT'S BEEN 50 YEARS', 'BRO DID IT', anime meme image, 'DIBU IS (NOT) TYPING', 'WHAT' | chat, internet meme or slang | B | chat app, meme image | Y | Y | N | N | 3 |
| 21 | 76.3-80.0 | 3.7 | "You rig the vote and you've become the next Pope. Let's go" | Lounges on a 'VOTE' ballot box, winks, thumbs up; RANK flashes POPE | callback or running gag, look or act to camera | B | wink, rank flash | Y | N | Y | N | 2 |

### The weird borders of the USA (Rt6JZNOGlwU, 95 s): 16 gags, 10.1 per minute

| # | Time (s) | Hold | Words at that moment | What the picture shows | Gag type | Source | How it is drawn | Stressed word | Modern | Cam | Dark line | Strength |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0-2.0 | 2.0 | "America has some really weird borders" | Smug Uncle Sam; a 'WEIRD' arrow sign drops onto his map and his face falls | label, reaction face or take | B | arrow sign, face fall | Y | N | N | N | 2 |
| 2 | 6.5-8.8 | 2.3 | "Except... it isn't" | Chalk lumberjack and Uncle Sam flinch as the straight line breaks into a red zigzag | reaction face or take, reveal | P | chalk drawings react | Y | N | N | N | 2 |
| 3 | 8.8-11.9 | 3.1 | "created in the 1800s, without modern technology" | Bored workman with a plank on his head and a famous cartoon starfish's shorts; 'CIRCA 1800s' | pop-culture cameo, picture contradicts or undercuts the words | P | plank on head, cameo shorts | N | Y | N | N | 2 |
| 4 | 11.9-16.3 | 4.4 | "sent some chaps out with some thread" | Two tiny flat figures run along the border trailing thread | literalised phrase, scale | S | stickers running on the map | Y | N | N | N | 2 |
| 5 | 16.3-22.8 | 6.5 | "when you zoom in, it constantly zigzags" | Camera zooms; line snaps to zigzag; lumberjack and Uncle Sam glare across it | literalised phrase, reaction face or take | P | literal zoom, glare | Y | N | N | N | 2 |
| 6 | 22.8-30.8 | 8.0 | "tiny piece of Minnesota ... About 100 Americans live there" | Land piece gets a face and holds a 'NORTHWEST ANGLE' sign, then '100 x (Uncle Sam face)'; a hand waves from the USA | label, stat overlay, object or land with a face | P | land with face, sign flip | Y | N | N | N | 3 |
| 7 | 30.8-38.3 | 7.5 | "leave America, enter Canada, drive through Canada, enter America again" | Yellow car with his head at the window drives the route under numbered titles 1 to 4 | escalation or accumulation, label | S | numbered step titles | Y | N | N | N | 2 |
| 8 | 38.3-41.5 | 3.2 | "And the US somehow did this twice!" | Teacher face-palms | reaction face or take | B | face-palm | Y | N | N | N | 2 |
| 9 | 46.3-50.3 | 4.0 | "creating another American town completely disconnected" | A hand snips the peninsula tip with scissors; tip sparkles with a happy face; peninsula throws up its hands | literalised phrase, reaction face or take, object or land with a face | P | scissors, land with hands | Y | N | N | N | 3 |
| 10 | 50.3-58.8 | 8.5 | "But then there's Mexico ... Small problem" | Masked wrestler rises for Mexico; axolotl in the sea; red X over the two thread chaps | costume stereotype, background gag, callback or running gag | P | costume, X over earlier figures | N | N | N | N | 2 |
| 11 | 58.8-63.0 | 4.2 | "an American company needed water and accidentally moved" | Businessman cheerfully slaps a big red button and pulls a lever | picture contradicts or undercuts the words, slapstick | P | big button | Y | N | N | N | 2 |
| 12 | 66.8-73.8 | 7.0 | "A Mexican town was eventually built there" | Sombrero guitarist, poncho, wrestler, houses pop; teacher's head slides in peering | costume stereotype, background gag | P | pop-ins, head from edge | N | N | N | N | 1 |
| 13 | 73.8-77.3 | 3.5 | "people born in this Mexican town were technically a US citizen" | Ground turns red and every person swaps costume: cowboy hat, cap, blonde hair, star-spangled wrestler | costume stereotype, literalised phrase | P | costume swap in place | Y | N | N | N | 3 |
| 14 | 77.3-81.0 | 3.7 | "the funniest border is the American / Russian border" | Locator badge reads '[Insert Alaska Here]' | label | P | self-mocking label | N | N | N | N | 2 |
| 15 | 81.0-89.3 | 8.3 | "only 4 km apart ... almost an entire day apart" | '4 KM' ruler; date line drops; 'FRIDAY' and 'THURSDAY' tags; 'DAY APART!' | label, stat overlay | S | tags on each side | Y | N | N | N | 2 |
| 16 | 89.3-94.6 | 5.3 | "stand in America, look at Russia, and see tomorrow" | Over the shoulder of a soldier shading his eyes at the far island under a big moon | literalised phrase | S | pose | Y | N | N | N | 1 |

### The siege of Suiyang (vEt2gMQmBJo, 95 s): 19 gags, 12.0 per minute

| # | Time (s) | Hold | Words at that moment | What the picture shows | Gag type | Source | How it is drawn | Stressed word | Modern | Cam | Dark line | Strength |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0-3.3 | 3.3 | "you're almost guaranteed to starve to death" | Cheerful soldier swings a huge sword, then droops, stomach growling | reaction face or take, picture contradicts or undercuts the words | P | mood flip, wavy hunger lines | Y | N | N | Y | 2 |
| 2 | 3.3-6.8 | 3.5 | "unless your general finds a brand new meat source" | General holds knife and fork, eyeing tiny civilians; arrow tag 'x 30 000' | picture contradicts or undercuts the words, label | P | cutlery as the only clue | Y | N | N | Y | 3 |
| 3 | 6.8-8.0 | 1.2 | "Oh, hell no!" | Streamer-style reaction box bursts in with a crying face shouting | anachronism / modern object, internet meme or slang, reaction face or take | B | inset box, comic lettering | Y | Y | Y | Y | 3 |
| 4 | 12.3-15.8 | 3.5 | "outnumbered nearly 20 to 1" | Bored soldier; thought cloud 'x1 VS x20' with icons | stat overlay, icon in a speech or thought bubble | P | thought cloud | Y | Y | N | N | 2 |
| 5 | 15.8-17.5 | 1.7 | "So they quickly closed the city gates" | Soldier clutches his head, teeth gritted, as gates swing shut | reaction face or take | P | panic face | N | N | N | N | 2 |
| 6 | 17.5-19.3 | 1.8 | "and hid behind the city's walls" | Stone blocks slam in and build a wall over the view | literalised phrase | S | wall as a wipe | Y | N | N | N | 1 |
| 7 | 19.3-23.0 | 3.7 | "cut off the food supply, and the siege begins" | Steak icon on a dotted supply line; line cut; hooded rebel rises rubbing his hands | literalised phrase, icon in a speech or thought bubble, reaction face or take | P | icon on route, villain glee | Y | N | N | Y | 2 |
| 8 | 23.0-28.8 | 5.8 | "waits for reinforcements, while the rebels wait for the city to starve" | Lightning split: 'PENDING: +(3 figures)' over the general; pocket watch and white flag by the rebel | chat, icon in a speech or thought bubble | P | status tag like a delivery app | Y | Y | N | Y | 2 |
| 9 | 28.8-32.8 | 4.0 | "plenty of stored food, but that eventually runs out" | Month title flips; storehouse door grows cobwebs and a spider; soldier does a double take | stat overlay, literalised phrase, reaction face or take | P | flip title, cobwebs | Y | N | N | Y | 2 |
| 10 | 32.8-40.0 | 7.2 | "eat tree bark, tea leaves and paper, followed by horses, birds and rats" | General on a sunset platform holds up paper bags; icons appear one per word | escalation or accumulation, picture contradicts or undercuts the words, mock-epic | B | grand staging for a grim list | Y | N | N | Y | 2 |
| 11 | 40.0-46.8 | 6.8 | "those run out too ... the general wouldn't bear that dishonour" | Soldier shakes an empty sack, begs in tears; general turns his head away | reaction face or take | P | empty sack, head turn | Y | N | N | Y | 1 |
| 12 | 46.8-52.3 | 5.5 | "killed his own mistress, and offered her flesh" | Red silhouette flash for the blow; then he kneels holding a fork | freeze, picture contradicts or undercuts the words | P | silhouette, fork | N | N | N | Y | 1 |
| 13 | 52.3-56.3 | 4.0 | "he practically ordered them to eat it" | Soldier tied to a chair; general shoves a bone in like a parent feeding a child | literalised phrase, slapstick | P | force-feeding | Y | N | N | Y | 2 |
| 14 | 56.3-62.0 | 5.7 | "Officials ... killed their own servants to eat them" | Official with a bone sticking out of his mouth looks away innocently; a hand flips an '86 SERVANTS' sign | deadpan stare or flat face, label, pun | P | bone in mouth, counter sign | N | N | N | Y | 3 |
| 15 | 62.0-67.3 | 5.3 | "the only food left were the civilians" | Drooling soldier heads poke in from every edge around one small civilian | escalation or accumulation, callback or running gag | P | heads from edges | Y | N | N | Y | 2 |
| 16 | 67.3-74.3 | 7.0 | "First the women, then the elderly men and children" | Queue past a crossed-cutlery arrow; moustached chef ushers each one and checks his watch; '86 WOMEN!' tag | anachronism / modern object, label, picture contradicts or undercuts the words | P | restaurant host, watch check | Y | N | N | Y | 3 |
| 17 | 81.3-85.8 | 4.5 | "over 30,000 people were eaten in just 4 months" | Bar chart grows; skull-with-cutlery icon at its base | stat overlay | S | chart with icon | Y | N | N | Y | 1 |
| 18 | 85.8-90.3 | 4.5 | "the general ... was executed" | Tiny figures in a wide; 'CRITICAL HIT!!!' in green game letters | game UI or game text | P | game text | Y | Y | N | Y | 3 |
| 19 | 90.3-94.7 | 4.4 | "Just three days later, the reinforcements finally arrived" | Cheerful figure brings a stack of 'PIZZA' boxes; face falls at the gate | anachronism / modern object, picture contradicts or undercuts the words, reaction face or take | P | pizza boxes, face fall | Y | Y | N | Y | 3 |

### The Paraguayan War (gnhlnzT18s8, 84 s): 19 gags, 13.6 per minute

| # | Time (s) | Hold | Words at that moment | What the picture shows | Gag type | Source | How it is drawn | Stressed word | Modern | Cam | Dark line | Strength |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2.5-5.0 | 2.5 | "70% of your population is dead" | Leader stands on a mound of fallen soldiers, shading his eyes, looking for more | picture contradicts or undercuts the words, deadpan stare or flat face | P | pose on top of the result | Y | N | N | Y | 2 |
| 2 | 5.0-12.3 | 7.3 | "They 'only' lost about 15%" | Map in a machine panel; read-out types '15%'; caption puts 'only' in quote marks | label, stat overlay | B | panel read-out, quote marks | Y | N | N | Y | 1 |
| 3 | 15.0-19.0 | 4.0 | "What a clever idea: let's invade all my neighbours!" | His head pops up in front of the map, points; three arrows burst out | reaction face or take | B | spoken line, gesture | Y | N | N | N | 2 |
| 4 | 21.5-25.5 | 4.0 | "a massive Napoleon fanboy" | Rips his coat open to show a Napoleon fan T-shirt | literalised phrase, anachronism / modern object | B | T-shirt reveal | Y | Y | N | N | 3 |
| 5 | 25.5-30.5 | 5.0 | "he wanted Paraguay to become a major power with a big army" | His face pasted on a Napoleon statue; 'STATUS: NAPOLEON LARPER', '+AURA', '+ARMY SIZE' | game UI or game text, internet meme or slang | P | cut-out face, stat lines | Y | Y | N | N | 3 |
| 6 | 30.5-36.5 | 6.0 | "He specifically had his eyes on Brazil, Argentina and Uruguay" | Giant binoculars with eyes over a board-game map; flags plant one per name; a d20 die | literalised phrase, escalation or accumulation, background gag | P | binocular eyes, dice | Y | N | N | N | 3 |
| 7 | 36.5-40.0 | 3.5 | "simultaneously. What a great idea" | Three arrows with 'WAR' scrolls stick in; 'INTELLIGENCE 99' ticks to 100 | game UI or game text, picture contradicts or undercuts the words | B | stat bar | Y | Y | N | N | 3 |
| 8 | 40.0-43.0 | 3.0 | "the war started pretty well for Paraguay" | Soldier drops a far enemy, turns to us, smiles, thumbs up | look or act to camera | P | look to camera | N | N | Y | Y | 2 |
| 9 | 43.0-47.0 | 4.0 | "once the three countries teamed up, the odds quickly changed" | Hooded flag-faced giants in spotlights drop a safe, an anvil and a gold bar; the stack spells 'CONSE-QUEN-SES' | slapstick, pun, label | P | cartoon weights with lettering | Y | N | N | N | 3 |
| 10 | 47.0-50.0 | 3.0 | "Big surprise, huh? What are you thinking, Francisco?" | The same stack lands on his desk; he throws rock-on hands, X eyes, tongue out | reaction face or take, callback or running gag | B | idiot pose | Y | N | N | N | 3 |
| 11 | 50.0-52.5 | 2.5 | "military collapsed, the capital fell" | A giant hand topples in front of the palace; 'ASUNCION' title falls off | literalised phrase | P | title drops | Y | N | N | N | 2 |
| 12 | 52.5-56.5 | 4.0 | "Francisco pleaded for peace... No! Francisco kept fighting" | Fake-out pleading pose, then smash cut: firing a rifle, giant 'NO!' | reveal, picture contradicts or undercuts the words | B | giant word | Y | N | N | N | 2 |
| 13 | 56.5-59.5 | 3.0 | "this is where the 70% comes into play" | Crate stencilled '70%' rises with a skull tag | callback or running gag, literalised phrase | P | crate lettering | Y | N | N | Y | 2 |
| 14 | 59.5-63.0 | 3.5 | "suicidal human wave offensives" | Tiny soldiers walk off a diving board past his arm; he points with eyes shut | literalised phrase, picture contradicts or undercuts the words | P | diving board | Y | N | N | Y | 2 |
| 15 | 63.0-66.5 | 3.5 | "he'd send children and the elderly" | Empty plank; a gloved hand on a stick pushes an old man carrying a child | picture contradicts or undercuts the words | P | off-screen hand | Y | N | N | Y | 1 |
| 16 | 66.5-69.5 | 3.0 | "Critics were shot ... starvation and disease" | Critic knocked out of frame; stomach and germ badges pop | slapstick, icon in a speech or thought bubble | P | exit, icon badges | Y | N | N | Y | 1 |
| 17 | 69.5-75.5 | 6.0 | "turned his regular war into a guerrilla war, making the government go..." | He turns into a red racing car with a face; soldiers become masked fighters; government icon goes 'POOF' | pop-culture cameo, literalised phrase | P | transformation in place | Y | Y | N | N | 3 |
| 18 | 75.5-79.0 | 3.5 | "Francisco finally got killed in battle" | Tiny figure hit on a cliff tumbles out of a huge landscape | scale, slapstick | P | tiny fall | Y | N | N | Y | 2 |
| 19 | 79.0-83.7 | 4.7 | "the 69% became the 70%, and the war ended" | Skull counter ticks 69% to 70%; 'WAR: OVER' stamps in | callback or running gag, game UI or game text, stat overlay | B | counter, game end text | Y | Y | N | Y | 3 |

### The country that built 500K bunkers (G-4NtKNZYtw, 48 s): 12 gags, 15.0 per minute

| # | Time (s) | Hold | Words at that moment | What the picture shows | Gag type | Source | How it is drawn | Stressed word | Modern | Cam | Dark line | Strength |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0-3.3 | 3.3 | "If you had to guess which country ... has the most bunkers" | Quiz-show host in spotlights slams a buzzer; bunker domes pop over a map | anachronism / modern object | P | TV quiz set | Y | Y | N | N | 3 |
| 2 | 3.3-7.1 | 3.8 | "you'd probably say Russia or the US. But it's neither" | Quiz board fills '2.- RUSSIA', '3.- US??'; host face-palms on 'neither' | chat, reaction face or take | P | answer board, face-palm | Y | Y | N | N | 3 |
| 3 | 7.1-13.8 | 6.7 | "this tiny country in Europe ... a whopping half a million" | Host waves the flag; 'ALBANIA' title; a giant cheque 'GRAND PRIZE 500K BUNKERS $$$$' | fake document, anachronism / modern object | P | prize cheque lettering | Y | Y | N | N | 3 |
| 4 | 14.2-17.4 | 3.2 | "Albania's dictator, Enver Hoxha" | Anxious leader, hands on cheeks, name tag on a stick | reaction face or take | P | worried face | N | N | N | N | 1 |
| 5 | 17.4-21.0 | 3.6 | "convinced that basically everyone was going to invade him" | Screaming hands-on-cheeks face; inset map with arrows from every side | reaction face or take, internet meme or slang | P | famous scream pose | Y | Y | N | N | 2 |
| 6 | 21.0-24.5 | 3.5 | "The Soviets, NATO, Yugoslavia, take your pick" | Back at the quiz desk: flags pop one per name like answers | escalation or accumulation, callback or running gag, anachronism / modern object | B | flags as quiz answers | Y | Y | N | N | 2 |
| 7 | 24.5-28.8 | 4.3 | "his solution was simple. Put bunkers everywhere" | Isometric strategy-game base: bunker grid, crystals, a little alien and a drill unit | game UI or game text, pop-culture cameo | P | game look | Y | Y | N | N | 3 |
| 8 | 28.8-32.5 | 3.7 | "On beaches, in mountains, in cities" | Phone tourism ad 'VISIT ALBANIA!' changes picture per place | chat, escalation or accumulation, anachronism / modern object | P | phone ad | Y | Y | N | N | 3 |
| 9 | 32.5-34.2 | 1.7 | "next to people's homes. Okay, maybe not everywhere" | A bunker dome sits inside a toilet bowl; picture goes grey for the correction | escalation or accumulation, freeze | B | absurd third item, desaturate | Y | N | N | N | 3 |
| 10 | 34.2-38.4 | 4.2 | "the massive invasion ... never happened" | Grumpy teacher at a whiteboard 'Nothing Ever happens', '#1 teacher' mug; arrows map gets a red no-sign | internet meme or slang, label, background gag | P | whiteboard lettering, mug | Y | Y | N | N | 3 |
| 11 | 38.4-44.0 | 5.6 | "Albania is basically left with ... concrete mushrooms" | Host interviews a sad contestant over a map dotted with domes | reaction face or take, callback or running gag | P | mic, sad face | N | Y | N | N | 2 |
| 12 | 44.0-47.9 | 3.9 | "removing them is too expensive" | Game UI 'REMOVE? $$$$' button; a hand cursor hovers and backs off | game UI or game text, chat | P | button, cursor | Y | Y | N | N | 3 |

### Why the French hated potatoes (added) (mvdD6aMkxyE, 59 s): 16 gags, 16.2 per minute

| # | Time (s) | Hold | Words at that moment | What the picture shows | Gag type | Source | How it is drawn | Stressed word | Modern | Cam | Dark line | Strength |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0-2.0 | 2.0 | "French people hate potatoes" | Beret, striped shirt, moustache, baguettes, Eiffel Tower in the window; disgusted face holding a stinking potato | costume stereotype, reaction face or take | P | stink lines, disgust face | Y | N | N | N | 3 |
| 2 | 2.0-3.5 | 1.5 | "or at least used to" | It was an old photo labelled 'Back then' in an album; a modern man holds it over a plate of fries | reveal, picture contradicts or undercuts the words, anachronism / modern object | P | album lettering, fries | Y | Y | N | N | 3 |
| 3 | 3.5-6.9 | 3.4 | "the French were dying of starvation" | Starving peasant under a block-game health bar of hearts and drumsticks emptying | game UI or game text | P | game hearts | Y | Y | N | Y | 3 |
| 4 | 6.9-9.0 | 2.1 | "It wasn't like there wasn't anything to eat" | Empty plates covered in cobwebs | literalised phrase | P | cobwebs | N | N | N | N | 1 |
| 5 | 10.9-14.2 | 3.3 | "the French rather starve than eating a nutritious potato" | Woman refuses a pixel potato with a raised hand; man behind sticks his tongue out | game UI or game text, reaction face or take | P | pixel item, 'bleh' face | Y | Y | N | N | 2 |
| 6 | 14.2-19.0 | 4.8 | "they genuinely believed potatoes caused deadly illnesses" | A potato with angry red eyes floats among virus particles | object or land with a face, anachronism / modern object | P | villain face on object | Y | Y | N | N | 3 |
| 7 | 19.0-22.9 | 3.9 | "the French parliament even officially banned the cultivation" | Wigged parliamentarian glares and points; 'BANNED' red stamp-title | label, reaction face or take | S | stamp lettering | Y | N | N | N | 1 |
| 8 | 22.9-28.7 | 5.8 | "knew potatoes were actually a superfood" | Speech bubble: potato plus green tick, next to the king | icon in a speech or thought bubble | P | icon bubble | Y | N | N | N | 1 |
| 9 | 28.7-34.0 | 5.3 | "eat what they think is poisonous pig food" | Thought cloud over two peasants: potato = poison flask = pig | icon in a speech or thought bubble, stat overlay | P | icon equation | Y | N | N | N | 2 |
| 10 | 36.2-38.0 | 1.8 | "planted a bunch of potatoes" | Pixel potatoes drop into the field and plants pop up | game UI or game text, callback or running gag | P | pixel item | Y | Y | N | N | 2 |
| 11 | 38.0-42.0 | 4.0 | "paid armed guards to protect the farm at all costs" | Two guards with sabres, half-asleep bored faces; 'AT ALL COSTS' big | deadpan stare or flat face, picture contradicts or undercuts the words | P | bored faces | Y | N | N | N | 2 |
| 12 | 42.0-46.0 | 4.0 | "People assumed armed guards meant something very valuable" | A peasant's hat and wide eye rise from the bottom edge, peeping at crossed sabres | reaction face or take | P | head from edge | Y | N | N | N | 2 |
| 13 | 46.0-49.4 | 3.4 | "so they began to steal the potatoes" | Moonlit thief raises a potato to the sky like a trophy; sparkle | mock-epic, picture contradicts or undercuts the words | P | trophy pose, sparkle | Y | N | N | N | 3 |
| 14 | 49.4-54.9 | 5.5 | "accept bribes and to not actually catch anyone" | Speech bubble with handcuffs, then a red no-sign over them | icon in a speech or thought bubble | S | icon bubble | Y | N | N | N | 1 |
| 15 | 54.9-57.3 | 2.4 | "The reverse psychology worked amazing" | Man drools at a plate of fries; pixel potato glows above | callback or running gag, reaction face or take | P | drool, glow | N | Y | N | N | 2 |
| 16 | 57.3-59.2 | 1.9 | "and then the French Revolution started" | Black guillotine silhouette on an orange sky; SUBSCRIBE | picture contradicts or undercuts the words | P | silhouette | Y | N | N | Y | 3 |

### The London beer tsunami (added) (xD4pNo3VbSI, 85 s): 20 gags, 14.1 per minute

| # | Time (s) | Hold | Words at that moment | What the picture shows | Gag type | Source | How it is drawn | Stressed word | Modern | Cam | Dark line | Strength |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0-1.5 | 1.5 | "Imagine dying to a literal tsunami of beer" | Victorian street with beer mugs on the posts; a beer wave rises over the frame | literalised phrase, background gag | S | mugs as street furniture | Y | N | N | Y | 2 |
| 2 | 1.5-2.9 | 1.4 | "tsunami of beer" | Newspaper front page with the channel's name as masthead: 'BEER TSUNAMI', a man surfing with a mug | fake document | P | masthead, cartoon in paper | Y | N | N | N | 3 |
| 3 | 2.9-5.7 | 2.8 | "Yeah, you are laughing, but this really happened" | Bearded man crumples the paper and glares at us, then slams it into the lens | look or act to camera, reaction face or take | B | glare, paper to lens | Y | N | Y | N | 3 |
| 4 | 8.7-14.2 | 5.5 | "this gigantic 7-m tall wooden vat" | Two tiny men gawp up at a vat that fills the frame | scale | P | size contrast | Y | N | N | N | 2 |
| 5 | 14.2-17.2 | 3.0 | "held together by massive iron rings" | A sparkle glints on one ring | mock-epic | P | sparkle | Y | N | N | N | 1 |
| 6 | 17.2-20.8 | 3.6 | "a worker noticed one of those rings had fallen off" | Worker rubs his eyes; a '?' pops | reaction face or take, icon in a speech or thought bubble | P | question mark | Y | N | N | N | 1 |
| 7 | 20.8-23.4 | 2.6 | "You would think that's pretty concerning" | Worker on a blue swirl background tapping his fingers nervously, sweat lines | internet meme or slang, reaction face or take | P | nervous meme pose | Y | Y | N | N | 3 |
| 8 | 23.4-27.0 | 3.6 | "apparently this happened all the time. So he wrote a note to his boss" | Flat-mouthed worker writes a note; the boss, drinking beer at a bar, flicks the clipboard away unread | deadpan stare or flat face, picture contradicts or undercuts the words | P | deadpan mouth, toss | Y | N | N | N | 3 |
| 9 | 31.0-32.5 | 1.5 | "Half a million liters" | Vat bulges with red arrows and a '500K LITERS' label | label, stat overlay | S | label | Y | N | N | N | 1 |
| 10 | 37.2-42.0 | 4.8 | "1.5 million liters of beer to come crashing out" | A house with window-eyes looks terrified as beer jets past | object or land with a face, reaction face or take | P | building with a face | Y | N | N | N | 2 |
| 11 | 42.2-46.7 | 4.5 | "the weight of about a thousand cars suddenly rushing down the street towards you" | Woman screams as modern cars ride the wave at her; 'YOU DIED' in red game letters | anachronism / modern object, game UI or game text, literalised phrase | P | cars, game death screen | Y | Y | N | Y | 3 |
| 12 | 46.7-53.2 | 6.5 | "smashed through houses ... A total of eight people died" | Newspaper 'FLOODED!' with pause-reward joke text; on 'eight people' a game kill-feed stacks rows (wave icon beats person icon) | fake document, game UI or game text, background gag | P | small joke text, kill-feed | Y | Y | N | Y | 3 |
| 13 | 58.0-60.9 | 2.9 | "you can't just swim through a tsunami, guys. Stop trying to" | Big red no-sign over a swimmer in the wave | label | B | prohibition sign | Y | N | N | N | 2 |
| 14 | 60.9-65.0 | 4.1 | "the brewery didn't get blamed for any of it" | Smug owner with a beer and cash in his pockets; a hand pins a 'DID NOTHING WRONG AWARD' rosette on him | fake document, internet meme or slang | P | award lettering | Y | Y | N | N | 3 |
| 15 | 65.0-72.0 | 7.0 | "nobody could've predicted a literal beer tsunami (though they definitely could have)" | Judge thinks of a beer wave; on the aside the frame tilts and goes grey | icon in a speech or thought bubble, freeze | B | thought cloud, tilt and grey | Y | N | N | N | 2 |
| 16 | 72.2-73.7 | 1.5 | "ruled the whole thing an act of God" | The gavel's head is a stack of gold coins with a smiley; heavenly rays | picture contradicts or undercuts the words, mock-epic | P | coin-stack gavel | Y | N | N | N | 3 |
| 17 | 73.7-77.0 | 3.3 | "The victims' family got nothing for compensation" | Funeral with coffins; the smug owner in the foreground makes a cheeky hand gesture | picture contradicts or undercuts the words, deadpan stare or flat face | P | smug foreground | N | N | N | Y | 2 |
| 18 | 77.0-78.5 | 1.5 | "to really rub some salt in the wound" | Camera slides across the award rosette again | callback or running gag | P | award | N | N | N | N | 1 |
| 19 | 79.0-82.6 | 3.6 | "the government actually paid the brewery a refund" | Official presents a box of cash; owner gives double thumbs up | picture contradicts or undercuts the words | S | cash box, thumbs | Y | N | N | N | 2 |
| 20 | 82.6-85.4 | 2.8 | "saving them from bankruptcy. Oh my God" | Newspaper headline 'BRUH...' over a photo of the two giving thumbs up | fake document, internet meme or slang, callback or running gag | B | headline lettering | Y | Y | N | N | 3 |

### Why risk a duel? (added) (4JTpX2wPYu4, 72 s): 17 gags, 14.1 per minute

| # | Time (s) | Hold | Words at that moment | What the picture shows | Gag type | Source | How it is drawn | Stressed word | Modern | Cam | Dark line | Strength |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0-3.7 | 3.7 | "If you really hate someone, you can just shoot them" | In a coach, a passenger takes the line as advice and draws a pistol on his neighbour | literalised phrase, picture contradicts or undercuts the words | P | character obeys narrator | Y | N | N | N | 3 |
| 2 | 3.7-4.8 | 1.1 | "in the past. No, not now. Not that." | He freezes, sweat drop, as the narrator corrects him | reaction face or take, look or act to camera | B | sweat drop, caught look | Y | N | Y | N | 3 |
| 3 | 4.8-7.8 | 3.0 | "Dueling for the longest time was completely normal" | Western-film silhouettes at sunset, cow skull; one figure drops | anachronism / modern object | P | genre look | N | Y | N | Y | 2 |
| 4 | 7.8-11.2 | 3.4 | "But, contrary to popular belief" | Cowboy blows smoke off his gun, body behind | picture contradicts or undercuts the words | P | film cliche pose | N | Y | N | Y | 1 |
| 5 | 11.2-12.3 | 1.1 | "the goal wasn't actually to kill" | Scene goes grey; a rubber stamp slams 'MYTH' over it | label, freeze | P | stamp lettering | Y | N | N | N | 3 |
| 6 | 12.3-16.0 | 3.7 | "show you were willing to die to protect your reputation" | 'COWARD' speech bubble; man holds a gun to his own moustache, trembling but brave | literalised phrase, icon in a speech or thought bubble | P | bubble, gun to face | Y | N | N | N | 2 |
| 7 | 16.0-20.0 | 4.0 | "most duels ended with both people missing on purpose" | Split screen: two hands aim, then both tilt up to the sky | picture contradicts or undercuts the words | P | split frame | Y | N | N | N | 2 |
| 8 | 20.0-22.6 | 2.6 | "shaking hands, and going to grab a beer" | The duellists laugh together at a bar, beers up | picture contradicts or undercuts the words | S | beer mugs | Y | N | N | N | 1 |
| 9 | 25.0-28.2 | 3.2 | "Take Andrew Jackson, the seventh US president" | He stands in front of a giant twenty-dollar bill | background gag, anachronism / modern object | P | banknote background | N | Y | N | N | 3 |
| 10 | 28.2-31.0 | 2.8 | "He was in over 100 duels" | '100 DUELS' sign, tally marks scratched on the wall, smug pistol | label, background gag | S | tally marks | Y | N | N | N | 2 |
| 11 | 31.0-38.3 | 7.3 | "let his opponent shoot him first ... kill the man slowly" | Arms spread 'go on'; then charges a glowing anime energy blast in his pistol hand; white flash | anachronism / modern object, internet meme or slang | P | anime energy charge | Y | Y | N | Y | 3 |
| 12 | 38.3-42.3 | 4.0 | "lived the rest of his life with that bullet lodged next to his heart" | Deadpan Jackson; an X-ray-style inset of a heart with the bullet beside it | deadpan stare or flat face, icon in a speech or thought bubble | P | deadpan stare, inset | Y | N | N | N | 2 |
| 13 | 42.3-50.9 | 8.6 | "The French ... over 4,000 officers were killed" | A mime in stripes and beret duels a fencer under the Eiffel Tower; 'DUEL DEATHS OVER 20 YEARS' bar chart | costume stereotype, anachronism / modern object, stat overlay | P | stereotype costume, chart | Y | N | N | Y | 2 |
| 14 | 50.9-55.0 | 4.1 | "The king eventually had to ban it" | King face-palms over 'REPORTS', anger-vein mark, exasperated open hand | reaction face or take | P | face-palm, anger mark | Y | N | N | N | 2 |
| 15 | 55.0-55.5 | 0.5 | "running out of army officers" | A giant hammer labelled 'BAN HAMMER' slams | internet meme or slang, literalised phrase | P | lettered hammer | Y | Y | N | N | 3 |
| 16 | 62.9-69.6 | 6.7 | "30 years ago, politicians ... one-v-one-ing their political opponent" | Cartoon title card '30 YEARS AGO...'; two modern politicians in suits draw pistols | internet meme or slang, anachronism / modern object, literalised phrase | B | time card, suits | Y | Y | N | N | 3 |
| 17 | 69.6-72.3 | 2.7 | "And you know what? I like it. Subscribe." | Empty set, a smiling round lamp; blood splats hit the wall from both sides | picture contradicts or undercuts the words, deadpan stare or flat face | B | splats from off-screen | Y | N | N | Y | 2 |

### The smallest empire in history (added) (BteeqtodOng, 88 s): 15 gags, 10.2 per minute

| # | Time (s) | Hold | Words at that moment | What the picture shows | Gag type | Source | How it is drawn | Stressed word | Modern | Cam | Dark line | Strength |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.0-5.3 | 5.3 | "Definitely bigger than, I don't know, London" | Proud emperor; a tiny London (clock tower, red bus, flag) appears in a hand beside him | scale, literalised phrase | P | tiny model | Y | N | N | N | 2 |
| 2 | 5.3-10.7 | 5.4 | "an empire so tiny it could fit seven times in London" | London inset tiled with seven Elbas; a small cartoon creature cameo swims in the sea | stat overlay, scale, pop-culture cameo | P | tiling, cameo | Y | Y | N | N | 2 |
| 3 | 10.7-17.7 | 7.0 | "Meet the smallest empire to have ever existed" | Wall map; a giant magnifying glass is needed to find it | scale, label | P | magnifier | Y | N | N | N | 2 |
| 4 | 17.7-24.0 | 6.3 | "really had an emperor and was officially an empire" | On the cliff a fortress and then a gaudy crown-shaped palace pop up | escalation or accumulation | P | pop-ups | Y | N | N | N | 2 |
| 5 | 24.0-27.0 | 3.0 | "You know the emperor. It's Napoleon" | Hat hides the face; tilts up to a smirk | reveal | P | hat reveal | Y | N | N | N | 1 |
| 6 | 27.0-31.0 | 4.0 | "After Europe's sixth attempt to dethrone him, they finally lucked out" | Soldier with a wooden club stands over Napoleon flat out with spiral eyes | slapstick, picture contradicts or undercuts the words | P | club, spiral eyes | Y | N | N | N | 3 |
| 7 | 31.0-38.0 | 7.0 | "instead of executing Napoleon ... a French martyr" | Napoleon sulks in a washtub behind glass; skull speech bubble, then the skull crossed out | icon in a speech or thought bubble, background gag | P | tub, icon bubble | Y | N | N | N | 2 |
| 8 | 40.0-44.0 | 4.0 | "You are allowed to stay emperor, but only if you live on this tiny rock" | Tiny sulking crowned Napoleon on a tiny island; cage bars slam down | scale, literalised phrase | B | bars, sulk | Y | N | N | N | 3 |
| 9 | 44.0-47.0 | 3.0 | "never allowed to come back to France" | A boat rows off, a soldier waving bye-bye; Napoleon glum on the shore | reaction face or take, picture contradicts or undercuts the words | P | wave bye | N | N | N | N | 2 |
| 10 | 47.0-50.5 | 3.5 | "not having much of a choice, accepted" | Deadpan face holding his crown, then puts it on | deadpan stare or flat face | P | flat face | Y | N | N | N | 2 |
| 11 | 50.5-54.0 | 3.5 | "He took his new empire really serious" | Smug, eyes closed, crown far too big | reaction face or take, scale | P | oversized crown | Y | N | N | N | 2 |
| 12 | 54.0-60.0 | 6.0 | "redesigned the flag, taught people how to bake bread, constructed a hospital" | Waves the new flag, holds up a giant baguette, points at a hospital; locals in front look unimpressed | escalation or accumulation, costume stereotype, deadpan stare or flat face | P | giant baguette, flat watchers | Y | N | N | N | 2 |
| 13 | 60.0-67.0 | 7.0 | "an army, if you'd like to call it that: 600 men, a singular brig, and a hundred horses" | From behind him: a tiny army blob; the one ship and the horses get red outlines on their words | escalation or accumulation, label | B | outline highlight | Y | N | N | N | 2 |
| 14 | 67.0-72.0 | 5.0 | "That small army technically beat a country of 30 million" | Phone selfie: Napoleon tongue out, peace sign, 'GG' over the French flag | chat, game UI or game text, anachronism / modern object | P | phone, GG | Y | Y | N | N | 3 |
| 15 | 84.0-87.9 | 3.9 | "marched back to Paris and reinstated himself" | Marches toward a far-too-modern Eiffel Tower; SUBSCRIBE | anachronism / modern object, background gag | P | anachronistic landmark | N | Y | N | N | 1 |

### Ours: Mithridates final (story 0-90.7 s): 16 gags, 10.6 per minute

| # | Time (s) | Hold | Words at that moment | What the picture shows | Gag type | Source | How it is drawn | Stressed word | Modern | Cam | Dark line | Strength |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2.0-4.0 | 2.0 | "every morning, on purpose." | Guard edges away as the king drinks | reaction face or take, background gag | P | guard's lean | N | N | N | N | 1 |
| 2 | 15.7-17.1 | 1.4 | "and next on the menu." | Menu tablet: THE KING / HIS SON | literalised phrase, label | S | menu lettering | Y | Y | N | Y | 2 |
| 3 | 19.7-21.2 | 1.5 | "a dangerous horse," | Small boy on a big horse covering his eyes | scale | P | size | Y | N | N | N | 1 |
| 4 | 24.5-26.9 | 2.4 | "slept outdoors for seven years." | YEAR 1 to 7 YEARS counter over the sleeping boy, Zzz | stat overlay | S | counter | Y | N | N | N | 1 |
| 5 | 31.2-33.3 | 2.1 | "Now the king had trust issues." | Looks under his own throne, then glares round | literalised phrase, reaction face or take | S | pose | Y | N | N | N | 2 |
| 6 | 33.3-34.7 | 1.4 | "So he studied poisons" | Green puff; guard behind flinches | reaction face or take, background gag | P | guard's flinch | N | N | N | N | 1 |
| 7 | 34.7-36.7 | 2.0 | "the way other kings studied war." | Inset of a war scene; he holds up his bottle instead | picture contradicts or undercuts the words | S | inset panel | Y | N | N | N | 2 |
| 8 | 38.4-40.4 | 2.0 | "has thirty-six ingredients." | Scroll unrolls while a counter runs to 36 | stat overlay, escalation or accumulation | S | scroll, counter | Y | N | N | N | 1 |
| 9 | 40.4-42.0 | 1.6 | "Call it a wellness routine." | MORNING ROUTINE checklist: wake up, stretch, poison, antidote | fake document, anachronism / modern object | S | checklist | Y | Y | N | N | 2 |
| 10 | 42.0-44.4 | 2.4 | "Pliny says he learned twenty-two languages," | Speech bubbles in different scripts crowd in; counter to 22 | escalation or accumulation, stat overlay | S | bubbles | Y | N | N | N | 1 |
| 11 | 44.4-46.4 | 2.0 | "so he never needed an interpreter." | INTERPRETER label struck out; interpreter shrugs to camera | label, look or act to camera | S | struck label, shrug | Y | N | Y | N | 2 |
| 12 | 57.4-60.6 | 3.2 | "Rome sent three top generals, one after another." | Numbered tickets over the generals; NOW SERVING sign | anachronism / modern object, label | P | tickets, sign | Y | Y | N | N | 3 |
| 13 | 60.6-62.6 | 2.0 | "He survived two and kept coming back" | Tickets 1 and 2 struck out; he raises his sword, grinning | callback or running gag | S | struck tickets | Y | N | N | N | 2 |
| 14 | 62.6-64.4 | 1.8 | "for twenty-five years." | Counter to 25; his mane goes grey | stat overlay | S | counter, ageing | Y | N | N | N | 1 |
| 15 | 64.4-65.9 | 1.5 | "But the third one broke his army," | General holds ticket 3 | callback or running gag | P | ticket | Y | N | N | Y | 2 |
| 16 | 78.2-80.8 | 2.6 | "Nothing." | Deadpan hold: he sits looking at the empty bowl | deadpan stare or flat face | S | held face | Y | N | N | Y | 2 |


## Twenty missed chances in Mithridates

Each entry gives our line and its time, what we showed, and a reference-style visual gag we could have used. Every idea below is our own, built from a true detail of our story. None reuses a specific gag from the ten Shorts. P = the joke is in the picture only.

No gag is proposed for the massacre (50.3 to 57.4 s), the mother's death (29 to 31 s) or the daughters' deaths (73 to 78 s). Our rule keeps those quiet, and it stays.

| # | Time | Our line | What we showed | Missed gag (type, source) |
|---|---|---|---|---|
| 1 | 0.0 | "This king is said to have drunk poison" | Drop falls into the bowl and flares | His hunting dog sniffs the glowing bowl, flattens its ears and backs out of frame on four legs. A bystander animal reacts (P). |
| 2 | 2.0 | "every morning, on purpose." | Colonnade at sunrise; he drinks | A seven-slot box like a weekly pill organiser on the tray; he flips open today's lid, which has a skull drawn on it. Modern format (P). |
| 3 | 4.0 | "The story goes it worked," | Thumps his chest on the throne | Two servants wait behind him with a stretcher, then lower it, disappointed. The picture undercuts the words (P). |
| 4 | 7.5 | "In 120 BC, the king of Pontus, on the Black Sea," | Map with a date title | A mall-map "YOU ARE HERE" pin drops on Pontus, and Rome's red shape grows a frowning face that turns towards it. Modern format, land with a face (P). |
| 5 | 13.3 | "His son Mithridates was about thirteen," | Boy holding the diadem, guardians behind | He tries the diadem on; it drops past his ears and rests on his shoulders. Scale (P). |
| 6 | 15.7 | "and next on the menu." | Menu tablet, the same joke as the words | Keep the line and add a reaction instead: the boy reads the menu, gulps and sweats while the guardians behind him tuck napkins into their collars. The joke is aimed at the plotters (B). |
| 7 | 17.1 | "A Roman writer says the boy's own guardians tried" | Guardians put their heads together | A plotting board: a horse sketch and a bottle sketch joined by string, and one guardian holding a tablet marked "PLAN B". Fake document (P). |
| 8 | 19.7 | "a dangerous horse," | Boy on a big horse | A stable plaque reads "BITES. KICKS." and a guardian's hand slides over it as the boy is helped up. A sign undercuts the words (P). |
| 9 | 21.2 | "then poison." | Kind smile, glowing bowl | The bowl carries a little gift tag, "FOR OUR DEAR BOY", and the glow lights the guardian's too-wide grin. Joke lettering, contradiction (P). |
| 10 | 22.2 | "So the boy left, and by that account" | Boy walks off into the dusk | In the foreground the guardians' grins freeze; one hides the bowl behind his back and whistles. Reaction (P). |
| 11 | 24.5 | "slept outdoors for seven years." | Counter to 7 over the sleeping boy | Escalation in the background: a wolf comes a little closer each year, and by year 7 it is curled up asleep against his back. Escalation, animal drawn as an animal (P). |
| 12 | 26.9 | "Then he came back, took the crown," | Silhouette in a doorway, then the light | The cowering guardians in front sink slowly down and out of frame as the light reaches him. Comic exit (P). |
| 13 | 31.2 | "Now the king had trust issues." | Looks under his throne (the same joke as the words) | Play it straight but odd: he dozes upright on the throne with one eye open, sword across his knees, his cup locked in a little cage beside him. A phrase the script never says, drawn literally (B). |
| 14 | 33.3 | "So he studied poisons" | Grinding at the bench, guard flinches | A wall of sealed diplomas behind him: "POISONS I", "POISONS II", "ADVANCED POISONS". Modern format, fake documents (P). |
| 15 | 40.4 | "Call it a wellness routine." | Ticked routine list (the same joke as the words) | Picture straight, joke in the background: he does a calm sunrise stretch while the guard behind tries to copy it and topples his spear. Background gag (P). |
| 16 | 42.0 | "Pliny says he learned twenty-two languages," | Speech bubbles and a counter | He stands on a tower of 22 phrase-scrolls to be heard over a crowd of envoys. Scale and escalation (P). |
| 17 | 48.2 | "Then he went to war with Rome." | One red arrow on the map | When the arrow lands, Rome's face on the map spits out its drink. Land with a face, reaction (P). |
| 18 | 62.6 | "for twenty-five years." | Counter; his mane greys | Callback: the NOW SERVING sign behind him has grown cobwebs, and the waiting generals have grown beards and walking sticks. Callback, escalation (P). |
| 19 | 66.0 | "and his own son stole what was left." | Son lit by the fire, putting on the diadem | The son checks himself in a polished shield like a mirror and practises a regal wave while the soldiers look at each other. Contradiction, reaction (P). |
| 20 | 84.1 | "So he asked a Gaulish officer" | King points at the sword | The officer double-takes, looks behind him and points at his own chest: "me?". Reaction (P). Mild, because the line leads to a death; the Critic decides. |

With these, the last third would still have one gap: 68 to 84 s, where the fortress and the daughters' deaths are. That gap is chosen on purpose (our quiet rule), not missed.

## Rules for the team, from this study

1. **Aim for 10 to 14 gags a minute, at least 4 of them strong, and at least 70 % in the picture only.** Mark each shot's gag in the brief (a `GAG:` line: type, trigger word, how it is drawn). Mark "none, quiet" where our dark-material rule applies.
2. **Script joke means a straight picture.** If the Writer's line is the joke, the picture plays it straight or adds a different joke (source B), never the same one (source S).
3. **Hunt for hidden figures of speech in plain lines** and draw them literally, as long as the picture still shows the true fact (research 02 rule 64).
4. **Give every shot a reacting face**, and in about half the shots make it go against the line: smug at a disaster, bored at a threat, flat at a boast.
5. **About 4 modern formats a minute** (game, phone, quiz, paperwork, signage, award, queue, delivery). Never brands or copied characters. Every invented one must be obviously a joke (section 7).
6. **Joke lettering inside the world:** at least 3 a video, short enough to read in one beat. One of them should be small text that rewards a pause.
7. **Make the third item of every list absurd.** Bring a running device back 2 or 3 times, changing it each time.
8. **Open on a gag in frame 1. Never go more than 6 s without one**, except in a planned quiet stretch. **End on a punch picture** before the end card.
9. **Hold a gag a full beat (3 to 4 s)** by carrying its prop across our 2 s cuts. Do not use a new gag on every cut.
10. **Where the reference keeps joking over victims, we do not.** Jokes go at the leader, the plotters or the system, and the quiet beats stay.

## Limits of this study

- The count is one viewer's judgement from 1-fps frames. Moves faster than one second (a blink, a flinch) may be missed, and "strong" is a judgement. The Critic should re-count one video blind to check.
- All ten videos come from one channel. Their dark-humour choices are theirs, not ours.
- The four added Shorts were picked by title for gag-richness, so the sample leans towards funnier videos.
