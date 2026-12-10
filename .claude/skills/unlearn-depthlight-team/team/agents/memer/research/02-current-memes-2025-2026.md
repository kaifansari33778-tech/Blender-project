# 02 - Current memes, slang and trends, 2024 to 9 Dec 2026 - and how to tell fresh from dead

Researcher job for the new Memer agent. Research date: 9 Dec 2026 (all "status today" calls are as of this date).

## 1. Question and scope
- Question: what memes, sounds, catchphrases, slang and trends are current (2025-2026, with 2024 for context), which are rising, peaking, fading or dead, and how Memer should judge that for drawn history Shorts that stay online for years.
- Done looks like: a dated timeline of at least 120 memes, a slang dictionary of at least 150 terms, a South Asian section, freshness rules with lifespans, a testable checklist and a monthly refresh routine, gaps and a source log.
- Result: 160 timeline entries, 162 slang terms, 52 South Asian entries, Google Trends curves for 15 terms, a 20-point checklist and a monthly routine with the queries that worked. Helper scripts saved in `agents/memer/research/tools-current-memes/`.

Tags: **SEEN** = I looked at the data myself (Google Trends numbers I pulled, headline lists with dates I pulled). **READ** = a dated source says so (source number in brackets, see section 10). **INFERRED** = my judgement from that evidence. Every "status today", "how we could use it", tone, safety and cringe call is INFERRED unless marked otherwise. I did not watch the meme videos themselves (see Gaps): descriptions come from Know Your Meme entries and news, not from my own viewing.

## 2. Short answer
1. Meme speed in 2026 is about one month. Know Your Meme's monthly "Meme of the Month" winners almost never return the next month (READ, S5-S7). Google Trends shows the same: Italian brainrot fell from 55 to 5 (relative) within 9 months of its May 2025 peak; Labubu from 93 (Jul 2025) to 3 (Dec 2026); "moye moye" in India from 100 (Dec 2023) to about 1 within a year (SEEN, S23).
2. Slang lives much longer than memes. "Rizz", "aura", "cap", "sigma", "mid", "delulu", "ate" are 2-4 years old and still in the 2026 most-searched lists (READ, S12, S13). Slang that names a feeling or a type of person lasts; slang tied to one clip dies with the clip (INFERRED).
3. The biggest 2026 currents: (a) AI-made characters and "slop" (Oxford's 2026 Word of the Year is "slopaganda", READ S26); (b) looksmax/"mog" vocabulary going mainstream (Collins 2026 Word of the Year "mogging", Dictionary.com "maxxing", READ S26); (c) streamers as meme factories (IShowSpeed, Kai Cenat, Jynxzi, CaseOh; READ S7, S43); (d) the World Cup (Jun-Jul 2026) and GTA 6 (released 19 Nov 2026) as the two biggest shared events (READ S9, S42); (e) 2016 nostalgia (TikTok's trend of the year, READ S25).
4. "6-7" is the clearest example of a meme killed by adults: it peaked as a kids' joke in autumn 2025, was Dictionary.com's 2025 Word of the Year, then a Pope did it (May 2026), and by Dec 2026 a celebrity's child was telling him it was outdated and the GTA 6 team said they avoided it to stay "timeless" (READ S18, S48). Lesson: when brands, politicians and parents use it, it is over for teens.
5. For our Shorts (which live for years) the safe core is **evergreen formats** (reaction archetypes, "POV", "villain arc", "speedrun", "side quest", "lore", "aura", "main character", "N men vs 1 gorilla"-style matchups, morning-routine parodies, "chat, is this real?") plus **true details told with today's words**. A timely meme is allowed only when it is under about 6-8 weeks old at publish time, still rising or at peak, and the gag still works for someone who has never seen the meme (INFERRED, rules in section 7).
6. South Asian audience: Bollywood and TV reaction lines (Hera Pheri's Baburao, "Rasode mein kaun tha", "Aayein? ... Baigan", "Bhai kya kar raha hai tu", "Moye moye") are evergreen inside South Asia but mostly not understood by a global English audience. The 2025-2026 Indian waves (Dhurandhar/FA9LA hookstep, Ravi Kishan's "Jaldi the late", "Everybody's from the village, Shanaya", Cockroach Janta Party) were big at home; only Ravi Kishan's crossed over (European football clubs used it in Aug 2026, READ S30).
7. Our own rules cut the usable list further: no generated or copied music (viral songs can only be referenced, not played), no parody of a named show or game character, gore allowed but no real-person tragedy memes, one joke per sentence, under 2 seconds (READ, project RULEBOOK and memory). More than half of the timeline (95 of 160) is marked NO for being dead, owned by others, AI-made, crude or about real tragedies; 62 are usable in some form.

## 3. Google Trends curves (SEEN, pulled 9 Dec 2026 via the Trends API, worldwide unless marked; 0-100 is relative to the highest point inside each set)

| Set | Term | Start | Peak (value, week) | Now (late Nov / early Dec 2026) | Shape |
|---|---|---|---|---|---|
| A (2024-2026) | skibidi toilet | 54 (Jan 2024) | already at peak in Jan 2024 | 17 | slow two-year decline with small bumps - a kids' franchise, not a meme |
| A | italian brainrot | 0 until Mar 2025 | 55 (May 2025) | 2 | spike, 60% gone in 2 months, near zero in 9 months |
| A | tung tung tung sahur | 0 until Mar 2025 | 60 (May 2025) | 14 | spike, then a long tail kept alive by games and toys (bump 28 in Apr 2026) |
| A | six seven | 3-5 through 2024 | 52-53 (Jan and Apr 2026) | 17 | late riser (Sep 2025), long plateau, decline from Jun 2026 |
| A | aura farming | 0 until mid 2025 | 20 (Jul 2025) | 5 | one spike, then a low steady plateau (term survives as slang) |
| B (Jun 2025-) | labubu | 65 (Jun 2025) | 93 (Jul 2025) | 3 | classic fad curve: 4 months up, 12 months down |
| B | punch the monkey | 0 | 3 (Mar 2026) | 0 | small next to Labubu: big on social, small in search |
| B | huss huss huss | 0-1 | 2 (Oct-Nov 2026) | 2 | noise level (the meme began 13 Nov 2026); search cannot judge it yet |
| B | clanker / jupiter incident | about 1 / 0 | - | 0-1 | social-only memes barely show in search |
| C (2023-2026) | unc | 21 (mid 2023) | 47-48 (Dec 2024, Nov 2025) | 35 | slang plateau, steady for 3 years |
| C | glazing / chopped / mogging / crashout | 4 / 7 / 0 / 0 | 11 / 14 / 3 / 1 | 8 / 11 / 3 / 1 | slow risers; slang grows for years, not weeks |
| D (2022-2026) | rizz / sigma / delulu / gyatt / mewing | - | see note | rizz 2, sigma 17 | single English words are too noisy in search (sigma = Greek letter, maths); do not judge slang by Trends alone |
| E (India) | moye moye | 0 until Oct 2023 | 100 (Dec 2023) | about 0-1 | Indian sound memes die in 2-3 months |
| E (India) | dhurandhar (film) | 0 | 100 (Mar 2026, sequel) | 2 | film memes live as long as the film's run |
| E (India) | 6 7 | 49 (Jan 2023, noise) | 81 (Sep 2026) | 53 | in India the number query is noisy; do not read as meme interest |
| E (India) | baburao / binod / rasode mein kaun tha | 0-1 | - | 0-1 | old Indian classics are used as images, not searched |

What the curves teach (INFERRED): event and product memes (Labubu, brainrot, moye moye) fall to under 10% of peak within 6-12 months; slang words grow slowly and plateau for years; memes that live only inside TikTok or Reels (Jupiter Incident, Punch) hardly register in search, so Trends confirms a meme is mainstream (and therefore close to the end for teens), it does not discover new ones.

## 4. Dated timeline of the biggest memes, Jan 2024 - Dec 2026 (160 entries)

Columns: month it broke out | name | what it is | where it started | the joke | peak | status today (INFERRED) | how we could use it in a drawn history Short (INFERRED; "NO" = do not use) | tag and source.
Status words: rising / peak / fading / dead / evergreen. "Dead" means teens no longer use it as a live joke; many dead memes are still recognised (nostalgia value), noted as "dead (recognised)".

### 2024 (context: what is now old)

| # | Month | Name | What it is | Started | The joke | Peak | Status | Use in a history Short | Tag, src |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Jan 2024 | Dancing Toothless | Animation of the dragon from How to Train Your Dragon dancing | TikTok | vibing against all odds | Jan 2024 (Meme of Month) | dead (recognised) | NO as named character (rule: no named film character parody); the idea "a beast vibing while chaos happens" can be our own drawn animal | READ S5 |
| 2 | Jan 2024 | "Imagine if Ninja got a low taper fade" | Hyperpop singer's freestyle line about a streamer's haircut | Twitch, then TikTok | absurdly specific haircut hype | spring 2024 | dead | "Imagine if Caesar got a low taper fade" would read as 2024; avoid | READ S9 |
| 3 | Feb 2024 | Sad Hamster | Hamster with big sad eyes plus a sad violin | TikTok | being treated unfairly by fate | Feb 2024 (MotM) | dead (recognised) | sad-eyes close-up of a loser king works without the meme; we cannot use the violin (no music rule) | READ S5 |
| 4 | Feb-Mar 2024 | Glasgow Willy Wonka Experience | A sad, AI-advertised children's event in Glasgow | news + X | the poster lied; reality was grim | Mar 2024 (MotM) | dead (recognised) | "expectation vs reality" of a grand ancient festival; use the split-screen format, not the name | READ S5 |
| 5 | Apr 2024 | "Erm, what the sigma?" | Squidward audio clip | TikTok | mock-confused reaction to cringe | Apr 2024 (MotM) | dead | NO | READ S5 |
| 6 | May 2024 | Unhinged Home Design ("galvanized square steel") | Chinese renovation videos with over-the-top narration | Bilibili, then TikTok | absurd cheap building bragged as genius | May 2024 (MotM) | dead | the phrase "eco-friendly wood veneers" over a mud-brick palace is dated; take only the format (proud narrator over a terrible build) | READ S5 |
| 7 | Jun 2024 | Hawk Tuah | Street-interview girl's crude answer | TikTok/YouTube | sexual joke | Jun-Jul 2024 | dead | NO (crude, dated, later scandal) | READ S4 |
| 8 | Jun 2024 | Brat summer | Charli XCX album colour and attitude | Instagram/TikTok | lime-green chaotic confidence | Jul-Aug 2024 | dead | NO | READ S9, S4 |
| 9 | Jun 2024 | Jigsaw's Final Challenge | Saw villain sets an "impossible" trap for a specific person | Instagram, then TikTok/X | trap that targets a weakness | Jun 2024 (MotM) | dead | format survives as "villain's trap built for one weakness" - drawable for a scheming courtier | READ S5 |
| 10 | Jul 2024 | Tiny Green Mall Wizard | A man in a gnome-wizard costume invading Warsaw malls | TikTok | wizard vs knights LARP war | Jul 2024 (MotM) | dead | NO | READ S5 |
| 11 | Jul 2024 | "Juice pila do mosambi ka" | Indian man flirtatiously asks a juice vendor for juice | YouTube/Instagram (India) | creepy-flirty voice | Aug 2024 | dead | NO | READ S9, S53 |
| 12 | Aug 2024 | Yusuf Dikec, the Turkish shooter | Olympic pistol shooter, hand in pocket, no gear, silver medal | Olympics broadcast, X | effortless cool | Aug 2024 (MotM, 32.5%) | evergreen as a pose | YES: an archer or musketeer firing one-handed, hand in pocket, bored face - the pose reads without knowing the meme | READ S5 |
| 13 | Aug 2024 | "Very demure, very mindful" | Creator's mock-polite description of her work look | TikTok | ironic modesty | Aug-Sep 2024 | dead | NO (Dictionary.com 2024 word; now cringe) | READ S9, S4 |
| 14 | Sep 2024 | Moo Deng | Bad-tempered baby pygmy hippo, Thai zoo | Instagram/TikTok | tiny angry icon | Sep-Oct 2024 | dead (recognised) | baby animal biting a keeper is generic; fine to draw our own grumpy baby hippo for an Egypt story | READ S9 |
| 15 | Sep 2024 | "I am Steve" | Jack Black's line from the Minecraft movie trailer | YouTube trailer, all platforms | flat delivery of an obvious line | Sep 2024 (MotM) | dead | NO (named film) | READ S5 |
| 16 | Sep 2024 | Pesto the penguin | Huge fluffy king-penguin chick, Melbourne aquarium | Instagram/TikTok | baby bigger than its parents | Sep 2024 | dead | NO | READ S9 |
| 17 | Oct 2024 | KSI "Thick of It" | YouTuber's earnest song, mocked | YouTube | so bad it's iconic | Oct 2024 (MotM) | dead | NO | READ S5 |
| 18 | Oct 2024 | "Ok Garmin, video speichern" | German driver near-crash, calmly tells dashcam to save | YouTube, then TikTok in 2025 | calm voice command after chaos | 2025 | fading | a charioteer after a crash calmly saying "scribe, write that down" - format only | READ S9, S1 |
| 19 | Nov 2024 | Chill Guy ("my new character") | Drawn dog-man in a sweater, hands in pockets | X, then TikTok | being unbothered | Nov-Dec 2024 (MotM) | fading | NO as the character; "unbothered hands-in-pockets general" is our own pose | READ S5, S9 |
| 20 | Nov 2024 | Cooked Dog | Old Labrador closing his eyes, accepting fate | TikTok | "it's over, I'm cooked" | 2025 | fading | a soldier closing his eyes before the elephant charge = "cooked" face; the word "cooked" is still current | READ S9 |
| 21 | Nov 2024 | "Sigma Sigma Boy" | Russian pop song using sigma slang | TikTok | catchy nonsense song | Dec 2024 | dead | NO (song) | READ S9 |
| 22 | Dec 2024 | Luigi Mangione alibi memes | Fake alibis for the suspect in a CEO killing | X/TikTok | collective cover story | Dec 2024 | dead | NO (real killing) | READ S9 |
| 23 | 2024 | Aura / "+1000 aura" | Imaginary coolness points | TikTok, sports X | scoring coolness like a game | 2024-2026 | evergreen (still top-10 searched slang in 2026) | YES: "+1000 aura" label over a general's calm entrance, "-5000 aura" over a king falling off a horse | READ S4, S12, S13 |
| 24 | 2024 | Brain rot / slop / lobotomy | Words for mindless content and its effect | TikTok, fandoms | self-mockery about scrolling | 2024-2025 | evergreen word | narrator line "medieval brain rot" over a court jester; keep as a word, not a format | READ S4 |
| 25 | late 2024 - Feb 2025 | Skrilla "Doot Doot (6 7)" released | Rap song whose "6 7" became the 2025 kids' joke | YouTube | (see #58) | - | - | sources disagree on the date: "late 2024" (S16, S17) vs "February" 2025 (S16 slang article) - unsure | READ S16, S17 |

### 2025

| # | Month | Name | What it is | Started | The joke | Peak | Status | Use in a history Short | Tag, src |
|---|---|---|---|---|---|---|---|---|---|
| 26 | Jan 2025 | TikTok "refugees" move to RedNote | US users joined a Chinese app ahead of a ban that did not happen | TikTok, RedNote | cultures meeting, cat tax, language swaps | Jan 2025 | dead | the idea "refugees from one empire's app to its rival's" is a neat modern analogy for migrations; no need to name the app | READ S16 |
| 27 | Jan 2025 | "I've played these games before" (Squid Game) | Season 2 hero insisting he has been in the games | Netflix, then all platforms | veteran who has seen it all | Jan 2025 (MotM) | fading | a scarred veteran soldier saying it at the start of a second war; named-show face NO, line in our narrator's voice OK | READ S6 |
| 28 | Jan 2025 | ICL TS PMO copypasta | Wall of slang acronyms | X | unreadable teen text | Jan-Jun 2025 | dead | NO | READ S2, S9 |
| 29 | Jan 2025 | Italian brainrot begins (Tralalero Tralala) | AI-made hybrid creatures (shark in sneakers) with fake-Italian voiceover | TikTok | meaningless AI creature lore | May 2025 (Trends 55) | dead as a trend; lives on as kids' toys, games, lawsuits | NO for the characters (owned by others, lawsuit in 2026, S50); the idea "absurd hybrid war beast" can be our own drawing (e.g., a Carthaginian elephant-catapult) | READ S1, S9, S50; SEEN S23 |
| 30 | Feb 2025 | Cave diving memes | Horror at divers squeezing into tiny caves (Nutty Putty) | TikTok | claustrophobic dread | Feb 2025 (MotM) | dead | NO (real death behind it) | READ S6 |
| 31 | Feb 2025 | Ashton Hall's morning routine | Influencer's 3:50 a.m. routine (ice water face dunk, banana on face) | Instagram | hustle culture taken to absurdity | Mar 2025 | fading; the "morning routine" format is evergreen | YES as a format: "Napoleon's 4 a.m. morning routine" with time stamps; do not copy Hall's own actions | READ S3, S9 |
| 32 | Feb 2025 | Brr Brr Patapim | Italian-brainrot tree-monkey | TikTok | same as #29 | Mar 2025 | dead | NO | READ S9 |
| 33 | Mar 2025 | Bombardiro Crocodilo | Italian-brainrot crocodile bomber plane | TikTok | absurd AI creature | Mar 2025 (MotM) | dead | NO | READ S6 |
| 34 | Mar 2025 | Ballerina Cappuccina | Italian-brainrot ballerina with a coffee-cup head | TikTok | same | Mar-Apr 2025 | dead | NO | READ S9 |
| 35 | Mar 2025 | "Ghibli-fy me" AI filter | Selfies turned into Studio Ghibli-style pictures by AI | ChatGPT, Instagram, X | everyone becomes a cartoon | Mar-Apr 2025 | dead | NO (copies a studio style; AI-art backlash) | READ S21 |
| 36 | Mar 2025 | SYBAU picture | Rapper photo with "SYBAU" (rude "shut up") | TikTok | rude shutdown | mid 2025 | dead | NO (rude) | READ S2, S9 |
| 37 | Mar 2025 | "I am Pibble, wash my belly" | Baby-voiced French bulldog puppy | Instagram, TikTok | cute baby voice | mid 2025 | dead | NO | READ S3, S9 |
| 38 | Apr 2025 | Horse Race Tests | Crude coloured horse blobs bouncing round a maze until one wins | X | rooting for a random blob | Apr 2025 | dead (recognised) | YES as a staging idea: chariot race at the Circus Maximus as bouncing coloured blobs seen from top-down, with names; our own drawing | READ S1, S3, S9 |
| 39 | Apr 2025 | Le Poisson Steve | French chiptune song about a two-legged fish | TikTok | catchy nonsense | Apr 2025 | dead | NO | READ S9 |
| 40 | Apr 2025 | "Chicken jockey!" | Moviegoers shouting a line from A Minecraft Movie, chaos in cinemas | cinemas, TikTok | crowd ritual, cinema chaos | Apr 2025 (MotM) | dead | NO (named film); the "crowd erupts at one word" beat is ours to draw | READ S6, S46 |
| 41 | Apr-May 2025 | 100 men vs 1 gorilla | Debate: could 100 unarmed men beat one silverback? | TikTok, then X | absurd matchup debate | May 2025 (MotM) | fading; matchup format evergreen | YES, strong: "300 Spartans vs 1 Persian war elephant?" style matchup card with tally marks; works for battle stories | READ S6, S19 |
| 42 | May 2025 | Conclave and the American Pope | Real conclave right after the film; Pope Leo XIV trivia | X, Instagram | life copying a film | May 2025 | dead | NO for the real Pope; "white smoke" gag for any election story is evergreen | READ S19 |
| 43 | May 2025 | India-Pakistan meme war (Op Sindoor) | Memes on both sides during a 4-day conflict | X, Instagram | roasting the other side and own government | May 2025 | dead | NO (war, nationalism; splits our audience) | READ S19, S41 |
| 44 | May-Jun 2025 | Steal a Brainrot | Roblox game: steal Italian-brainrot creatures from other bases | Roblox, YouTube | collecting and stealing creatures | Jun-Sep 2025 | fading | NO (game IP) | READ S16 |
| 45 | Jun 2025 | Job application jumpscare, "j*b" | Job application forms as horror; the word "job" censored | X, Instagram | fear of working | Jun 2025 (MotM) | fading; joke evergreen | YES: a peasant hiding from a royal "Application for Employment" scroll; censored "J*B" on a sign | READ S6, S19 |
| 46 | Jun-Jul 2025 | SDIYBT | Crude slang acronym | X, TikTok | crude | Jul 2025 | dead | NO | READ S1, S9 |
| 47 | Jun-Jul 2025 | Labubu craze | Pop Mart's toothy plush monsters as bag charms | TikTok, Instagram, China | queues, fakes ("Lafufu"), status toy | Jul 2025 (Trends 93) | dead (sales slumping per BBC, Nov 2026) | NO as the brand; "everyone queues for a useless status toy" is a good analogy for tulip mania (1637) | READ S49; SEEN S23 |
| 48 | Jul 2025 | Coldplay kiss cam | A CEO and an HR head hide from the concert big screen | concert video, TikTok | caught on camera | Jul 2025 (MotM) | dead (recognised) | the format "caught on the arena big screen" for a Roman emperor in the Colosseum works without naming the real people | READ S6, S19 |
| 49 | Jul 2025 | "Nothing beats a Jet2 holiday" | Travel-ad voiceover and song laid over disasters | TikTok | cheerful ad over chaos | Jul-Aug 2025; reached London New Year fireworks 1 Jan 2026 (= fully mainstream) | dead | NO audio (licensed song); a cheerful narrator line over a disaster is our own device | READ S1, S45 |
| 50 | Jul 2025 | Indonesian boat racing kid ("aura farming") | Boy dancing coolly on the bow of a racing boat (Pacu Jalur) | TikTok | effortless cool = aura | Jul 2025 | fading; term "aura farming" current | YES: a drummer boy on a Viking longship bow, calm moves while oars thrash | READ S3, S9 |
| 51 | Jul 2025 | Japanese salarywoman | Photo of model Saori Araki in a grey suit pulling a face | X | relatable office face | Jul-Aug 2025 | dead | NO | READ S1, S9 |
| 52 | Jul 2025 | Saiyaara crying memes (India) | Viewers sobbing, IV drips in cinemas for a romance | Instagram (India) | over-the-top crying | Jul 2025 | dead | NO | READ S19, S20 |
| 53 | Jul 2025 | "Lizard lizard lizard" | Lizard pressing a "lizard" button (Elio post-credits) | CapCut green screen | mindless repetition | mid 2025 | dead | NO | READ S3, S9 |
| 54 | Jul 2025 | Steal-a-Brainrot rap, Tung Tung Sahur | AI songs of brainrot characters as "GigaChads" | TikTok | same | Jul-Aug 2025 | dead | NO | READ S9 |
| 55 | Aug 2025 | "Clanker" | Star Wars slur for droids used on AI and robots | TikTok | hating on AI, robots | Aug 2025 (MotM); still listed in 2026 top-searched slang | peak-to-evergreen | YES, carefully: the Mechanical Turk chess "robot" (1770) called a "clanker"; one label, no more | READ S2, S6, S12 |
| 56 | Aug 2025 | Performative male | Guy who shows off matcha, vinyl, feminist books to look good | TikTok, Instagram | inauthentic soft-boy signalling | Aug-Sep 2025 | fading | YES as a type: a Renaissance noble reading a scroll upside down to impress = "performative"; word still in 2026 guides | READ S2, S3, S14 |
| 57 | summer 2025 | KPop Demon Hunters | Netflix animated film, huge with kids | Netflix | (fandom) | summer 2025 | fading | NO (named film) | READ S16 (title only) |
| 58 | Sep 2025 | 6-7 / "6-7 kid" | Kids shouting "six-seven" with a juggling hand sign, from a Skrilla song and a basketball clip | YouTube, TikTok, schools | meaningless inside joke | Sep-Oct 2025 (MotM Sep; KYM Meme of the Year 2025, 27.5%); still top Gen Alpha search Jan-Aug 2026 | dead for teens (adults killed it, see #112, #159, #160) | NO in new videos; a "6-7" gag now signals an adult trying too hard | READ S1, S6, S13, S17, S48; SEEN S23 |
| 59 | Sep 2025 | Nepal Gen Z protests: #NepoKids, One Piece flag | Reels mocking politicians' children's luxury, then street protests; PM resigned 9 Sep 2025 | Instagram, TikTok, Discord (Nepal) | luxury vs poverty | Sep 2025 | dead as meme; history now | NO as a gag (deaths in protests); could be a serious history topic later | READ S35 |
| 60 | Sep 2025 | Kai Cenat Mafiathon 3 | 30-day stream, Twitch subscriber record (about 1.1 million) | Twitch | celebrity guests, endurance stream | Sep-Oct 2025 | dead | "a 30-day livestream of the siege" as a framing device works without naming him | READ S44 |
| 61 | Sep 2025 | Kirkification | Face-swapping the late Charlie Kirk onto everything | X, TikTok | shock edits after a killing | Nov 2025 (MotM; #2 meme of 2025) | dead | NO (real death, politics) | READ S1, S6 |
| 62 | Oct 2025 | "My mom is kinda homeless" (IShowSpeed 2021 stream) | Fan's sad story makes Speed fight laughter | YouTube clip revival | laughing at the wrong moment | Oct 2025 (MotM) | dead | NO (mocks poverty) | READ S1, S6 |
| 63 | Oct 2025 | Sora 2 videos | OpenAI's video app; fake clips of famous people and cartoons | Sora app, TikTok | uncanny fake realism | Oct 2025; app reported shut down Mar 2026 | dead | NO (AI-made, consent issues) | READ S47 |
| 64 | Oct 2025 | Hasan Piker dog shock-collar clip | Streamer controversy | Twitch, X | scandal | Oct 2025 | dead | NO | READ S1 |
| 65 | Oct 2025 | Louvre heist | Real jewel theft at the Louvre, mocked online | news, X | absurd ease of the robbery | Oct 2025 | dead | the history of famous heists (Mona Lisa 1911) could open with "the Louvre has a habit" - fact-check first | READ S22 headline (ABC, 11 Feb 2026) |
| 66 | Nov 2025 | Frieren looking up | Beginner's badly drawn anime jaw, the internet helped kindly | X | wholesome bad drawing | Nov 2025 | dead | NO | READ S1, S3 |
| 67 | Nov 2025 | AI baby holding a laugh | Baby rotoscoped onto an adult face trying not to laugh | Instagram | suppressed laugh | Nov 2025-early 2026 | fading | a court official suppressing a laugh at the king is our own drawing; skip the AI look | READ S1, S9 |
| 68 | Sep 2025, again May 2026 | "son 😭" (Anthony Mackie face) | Edited photo of the actor smirking, caption "son😭" | X | humorous disappointment | May 2026 (MotM) | fading | caption "son 😭" over a father-king watching his heir fail works as text without the face | READ S7 |
| 69 | Dec 2025 | "The Great Meme Reset of 2026" | Call to bring back 2010s memes (Big Chungus etc.) on 1 Jan 2026 | X, TikTok | nostalgia as a stunt | Jan 2026 | dead | NO | READ S1, S3 |
| 70 | Dec 2025 | Dhurandhar: Akshaye Khanna's FA9LA entry | Villain's swaggering entry dance to a Bahraini rap song | Instagram Reels (India), then Gulf | menacing cool, hookstep copied by police, athletes | Dec 2025; sequel peak Mar 2026 (India Trends 100) | fading (India Trends 2 now) | South Asia only: a villain vizier's entrance with a slow hookstep, no song (music rule) | READ S27; SEEN S23 |
| 71 | Dec 2025 | "Bazooka" ("Kaboom kablow, rest in peace my granny") | Underground rap about a granny hit by a bazooka | SoundCloud, TikTok | absurd tragic lyric | Jan 2026 | dead | NO | READ S9, S11 |
| 72 | 2025 | James Doakes "But you can't prove it" | Dexter actor's suspicious stare as a reaction image | X, Instagram | knowing someone is guilty but having no proof | 2025 (#5 meme of 2025) | evergreen reaction | YES, very strong: a guard glaring at the poisoner across the feast; the caption "but you can't prove it" in our own drawn face | READ S1, S3 |
| 73 | 2025 | J.D. Vance face edits | Edits of the US Vice President's face | X, Reddit | mocking a politician | 2025 (#4) | dead | NO (politics) | READ S1 |
| 74 | 2025 | Asgore runs over Dess | Deltarune fan-theory meme | X, Tumblr | fandom in-joke | 2025 (#3) | dead | NO | READ S1 |
| 75 | 2025 | Eye of Rah | Photoshopped one-eyed man in "hood lobotomy" edits | TikTok, Reels | surreal edit | 2025 | dead | NO | READ S3, S9 |
| 76 | 2025 | "Chopped" / "Unc" | "Chopped" = ugly; "unc" = old | TikTok, schools | insulting the old and ugly | 2025; both in 2026 lists | current | YES as labels: "UNC" over a 40-year-old Roman emperor (old for Rome), "CHOPPED" for a terrible statue restoration | READ S2, S12 |
| 77 | Feb 2025 | Dead rose emoji 🥀 | Wilted-rose emoji used for heartbreak, irony | X, TikTok (JuggTok) | over-dramatic sadness | 2025 | fading | 🥀 next to a defeated queen as a single label; may already look dated | READ S2 |
| 78 | 2025 | Labubu Matcha Dubai Chocolate | Saying the year's fads together as nonsense | TikTok | fad overload | mid 2025 | dead | NO | READ S2, S9 |
| 79 | 2025 | "Everything is a recession indicator" | "Everything is a recession indicator" | X, TikTok | economic dread as a running gag | mid 2025 | dead | "recession indicator" label on Roman coins being clipped (debasement) - format still understood, mild | READ S19 |
| 80 | 2025 | Vishal Mega Mart security guard (India) | Job ad turned into "everyone applies to be the guard" | X, Instagram (India) | elite people settling for a humble job | May 2025 | dead | NO (India-only, dated) | READ S21 |

### 2026

| # | Month | Name | What it is | Started | The joke | Peak | Status | Use in a history Short | Tag, src |
|---|---|---|---|---|---|---|---|---|---|
| 81 | Jan 2026 | "2026 is the new 2016" | Revisiting 2016 fashion, songs, bottle flips | TikTok | nostalgia for a "simpler" year | Jan-Feb 2026; TikTok's global trend of the year | fading; nostalgia format evergreen | YES: "1066 was the last good year" mock-nostalgia card for a medieval story | READ S11, S22 (Lifehacker 26 Jan 2026), S25 |
| 82 | Jan 2026 | Skeleton banging on shield ("Rahhhh") | Skyrim skeleton yelling and banging its shield | YouTube, TikTok, Reels | pure rage or hype | Jan 2026 (MotM, 22%) | fading but a timeless gesture | YES, best fit for war Shorts: our own drawn soldier banging his shield and yelling before a charge; no Skyrim look | READ S7, S9 |
| 83 | Jan 2026 | Conformity Gate | Fan theory of a secret Stranger Things finale on 7 Jan 2026 | X, TikTok | collective denial | Jan 2026 | dead | NO | READ S9, S10 |
| 84 | Jan 2026 | "City boy! City boy!" | Gravity Falls deputy mocking a city kid, revived | TikTok | mocking an outsider | Jan 2026 | dead | NO (named show); the taunt in our narrator's voice for a Roman in Gaul is fine | READ S7, S9 |
| 85 | Jan 2026 | Naoya hair flip | Jujutsu Kaisen fighter's arrogant hair flip | X, TikTok | smug flourish | Jan 2026 | dead | NO (named show); a smug hair flip by our own drawn courtier is generic | READ S7, S9 |
| 86 | Jan 2026 | "Computa guy" ("Computer, turn X into Y") | Creator commands strangers like a computer, they "transform" | TikTok (Chicago) | fake sci-fi command | Mar 2026 | fading | YES with care: a pharaoh commanding "Computer, make this man a mummy" - anachronism gag; first skit had a crude line, do not copy it | READ S7, S9 |
| 87 | Jan 2026 | "365 buttons" | Woman plans to buy 365 buttons, one a day, in her 2026 "rebrand" | TikTok comments | absurd resolution | Jan 2026 | dead | NO | READ S9, S22 (Forbes, 6 Jan 2026) |
| 88 | Jan 2026 | IShowSpeed Africa tour | 20 countries in 28 days, ended at AFCON final | YouTube live | streamer as world traveller | Jan 2026 | dead as news | "a world tour livestream" frame for Ibn Battuta or Alexander - name no streamer | READ S43 |
| 89 | Jan 2026 | "You the birthday" | Slang: you are the centre of attention (from Hunxho's "Birthday Girl") | TikTok | praise | early 2026 | fading | caption for a hero being carried by the crowd; may read as dated by publish date | READ S9, S10 |
| 90 | Feb 2026 | Punch the Monkey | Orphaned baby macaque at Ichikawa City Zoo clinging to an orangutan plush | X, TikTok | sad-cute underdog | Feb 2026 (MotM 25%); TikTok year highlight | fading; many clips later found to be AI fakes | YES (gentle): a lonely child-king clutching a toy among bigger courtiers - our own drawing, no monkey reference needed | READ S7, S9, S10, S11 |
| 91 | Feb 2026 | World War Mog / "frame mogged" | Looksmaxxing streamers "frame mogged" by a taller frat leader | Kick, X | being physically outclassed | Feb 2026 | fading; "mog" now mainstream | YES, light: a tiny Napoleon (myth) "frame mogged" by a tall guard - the word, not the streamers | READ S7, S9 |
| 92 | Feb 2026 | "First in my bloodline" | Posts about being the first in a family to do something | Instagram (India + global) | small or big "firsts" | Feb-Mar 2026 | fading | YES: "first in my bloodline to die of old age" over a Merovingian king; very good for dynasties | READ S34 |
| 93 | Feb 2026 | "Hum dispresan mein hain" | Pakistani memes after Babar Azam was demoted | X (Pakistan/India) | broken-English despair | Feb 2026 | dead | NO (one player, cricket rivalry) | READ S41 |
| 94 | Mar 2026 | "Thank you... Chainsaw Man" | Last chapter's oddly meta line, redrawn with other characters | X, manga fandom | being called by your own show's title | Mar 2026 (MotM) | dead | NO | READ S7, S9 |
| 95 | Mar 2026 | Sora app shut down | Reports that OpenAI's video app was closed | news | "the slop machine is dead" | Mar 2026 | dead | NO | READ S47 |
| 96 | Mar 2026 | Oscars: DiCaprio memed live | Host memes Leonardo DiCaprio, who reacts well | TV, X | celebrity good sport | Mar 2026 | dead | NO | READ S22 (People, E!, 15 Mar 2026) |
| 97 | Mar-Apr 2026 | Scientology speedruns | Running into Scientology centres to get as far as possible | TikTok, X | real-life video-game speedrun | Apr 2026 (MotM 17.5%) | fading | the word "speedrun" is evergreen: "speedrunning the Roman Empire's emperors (Year of Four Emperors)" - YES; the Scientology part NO | READ S7, S9, S10 |
| 98 | Mar 2026 | Dhurandhar 2 "luggage" memes | 4-hour sequel, viewers joke about packing for it | X, Instagram (India) | long film | Mar 2026 | dead | NO | READ S22 (Indian Express, 17 Mar 2026) |
| 99 | Apr 2026 | 7x7=49 | Slideshow claiming "7x7=49" is attractive | TikTok | absurd thirst | Apr 2026 | dead | maybe one label in a maths-history Short ("Fibonacci when 7x7=49") - already old by any 2027 publish; skip | READ S7, S9 |
| 100 | Apr 2026 | Doorbell Chud | Man breaks into a neighbour's home claiming to be a wizard | doorbell cam, X | real-life LARP | Apr 2026 | dead | NO (real crime, real person) | READ S7, S9 |
| 101 | Apr 2026 | Samay Raina "Still Alive" | Comedian's comeback special; brands' pun posts | YouTube, Instagram (India) | brands piling on | Apr 2026 | dead | NO | READ S33 |
| 102 | Apr 2026 | Kinda Chic | Calling small personal wins "kinda chic" | Instagram, TikTok | gentle self-praise | spring-summer 2026 | fading | caption "surviving the plague? kinda chic" - gentle, may suit wholesome stories | READ S7, S9, S15 |
| 103 | Apr 2026 | Monster House comeback, Invincible memes | Old film and comic memes revived | X | nostalgia, show memes | Apr-May 2026 | dead | NO (named works) | READ S7 |
| 104 | May 2026 | "Sonion" and "son" edits | Variants of #68 | X | pun edits | May 2026 | fading | NO beyond #68 | READ S7 |
| 105 | May 2026 | YBG Wallace | AI image of Wallace (of Wallace and Gromit) with a fade and mask | TikTok, Reels | absurd edit of a children's icon | Jun 2026 | dead | NO (named character, AI) | READ S7, S9 |
| 106 | May 2026 | Bowie Knife99 | Super-aggressive AI driver in Forza Horizon 6 | gaming clips, X | game NPC as villain | May 2026 | dead | NO (game); "the NPC who chose violence" is an evergreen line | READ S7, S9 |
| 107 | May 2026 | Realistic Troll Face | Hyper-real Trollface edits return | X, TikTok | old meme reborn | May 2026 | fading | NO | READ S7, S9 |
| 108 | May 2026 | Pope does "6-7" | Pope Leo XIV does the 6-7 gesture with children | news, X | the most adult person joins in | 18 May 2026 | marks 6-7's death | evidence for the freshness rule; do not use | READ S48 |
| 109 | May 2026 | John Travolta's beret at Cannes | Celebrity hat moment | Cannes, X | over-styled director look | May 2026 | dead | NO | READ S10 |
| 110 | May-Jul 2026 | Cockroach Janta Party (India) | Satirical youth "party" after a judge's "cockroach" remark; exam-leak protests | Instagram (India) | owning an insult | Jul 2026 | fading | NO (live politics) | READ S31 |
| 111 | Jun 2026 | "Du bist gut genug" / "Doobie scoot canoe" | German song's falsetto line, misheard in English | Reels, TikTok | angelic voice, misheard lyrics | Jun 2026 (MotM); Skepta remix later | dead | NO (song); "misheard lyric" gag possible with a Latin chant read wrong by a peasant | READ S7, S9, S11 |
| 112 | Jun 2026 | Kool-Aid pineapples | Pineapple spears soaked in Kool-Aid | TikTok | strange food glow-up | Jun 2026 | dead | NO | READ S9, S10 |
| 113 | Jun 2026 | The "Bangladesh" song | 49-second joke song by a Nashville musician, used as a punchline sound | TikTok | (joke barely about the country) | Jun-Aug 2026 | dead | NO (song) | READ S51 (artist name unsure) |
| 114 | Jun 2026 | Erling Haaland running | Haaland sprinting at an Iraqi defender, Norway v Iraq, 16 Jun 2026 | World Cup broadcast, X, TikTok | unstoppable charge | Jul 2026 (TikTok: search up 300% week on week) | fading | YES as a pose: a giant Viking charging a lone defender; Haaland's own "Viking row" celebration fits Norse stories - draw our own Viking, no footballer | READ S9, S11, S42 |
| 115 | Jun 2026 | IShowSpeed's World Cup song "Champions" | Streamer's song added to the official World Cup album; he cries at a Ronaldo goal | YouTube, FIFA | streamer becomes official | Jun-Jul 2026 | fading | NO (real person, song) | READ S43 |
| 116 | Jun 2026 | Paraguay fan's "calm down" gesture | Fan gesture at the World Cup | broadcast, X | smug calm-down hand | Jun 2026 | dead | the "calm down" palm-down gesture is generic; use as a pose for a smug diplomat | READ S22 (Complex, 30 Jun 2026) |
| 117 | Jun 2026 | Hatsune Miku World Cup custody battle | Fans joke the winner of each match "keeps" Miku | X | custody of a mascot | Jun-Jul 2026 | dead | NO | READ S7, S9 |
| 118 | Jul 2026 | Messi's nod / "FIFA princess" | Messi nods at an England player; conspiracy joke that FIFA favours Messi | X | favouritism | Jul 2026 | dead | NO | READ S9, S42 |
| 119 | Jul 2026 | Essie World Cup curse | Joke that a VTuber cursed every team she backed | X, Twitch | jinx | Jul 2026 | dead | the "jinx" idea suits Pharaoh's curse stories; no VTuber | READ S9 |
| 120 | Jul 2026 | Spain beat Argentina in the final | Memes about Messi losing the final | X | sports heartbreak | 19 Jul 2026 | dead | NO | READ S22 (Bleacher Report headline) |
| 121 | Jul 2026 | Scuba dance | Hold your nose and wave: "something stinks"; Mbappe used it as a goal celebration | TikTok, football | mocking a bad smell or take | summer 2026; "scuba" in late-2026 slang guides | current | YES: a guard holding his nose as the plague doctor walks by - a gesture anyone reads | READ S11, S14 |
| 122 | Jul 2026 | Shushing dance | Dance built on a shushing motion | TikTok | (dance) | summer 2026 | dead | NO | READ S11 |
| 123 | Jul 2026 | Jimothy the raccoon | Round raccoon with short spine syndrome, Seattle | Instagram | cute oddball | Jul 2026 (MotM); got a Google easter egg | fading | NO | READ S7, S9 |
| 124 | Jul 2026 | "Quiet on the creek" | Whispered hook of a Saucy Santana song = keep it secret | TikTok, then song (17 Jul 2026) | hush | Aug-Oct 2026; in Mental Floss top-24 2026 | current but fading | YES as one caption: conspirators before Caesar's murder, "quiet on the creek" - risk: needs the reference to land | READ S9, S12, S14 |
| 125 | Jul 2026 | Huss Valley | Roblox-made TikTok lore of a town | TikTok | (lore) | Jul 2026 | dead | NO | READ S7 |
| 126 | Aug 2026 | Ravi Kishan's "Jaldi the late" | Indian MP-actor's verbal slips as meme audio; used by Juventus, Dortmund, Liverpool | Instagram Reels (India), then football clubs | mixed-up English said with confidence | Aug 2026 | fading | South Asia: a messenger running in, "jaldi the late!" - spoken line by a character; global viewers will not get it | READ S30 |
| 127 | Aug 2026 | La Peace | Kai Cenat says "lapis lazuli" as "la peace" in a Minecraft hardcore stream with IShowSpeed | Twitch/YouTube, TikTok | mispronounced treasure | Aug 2026 | dead | YES for a lapis-lazuli history beat (it was ground for ultramarine): one label "la peace" - only if published within weeks; otherwise skip | READ S7, S9 |
| 128 | Aug 2026 | Gucci Morty | Edited Rick and Morty character in a Gucci shirt | Instagram | (edit) | Aug-Sep 2026 | dead | NO | READ S9, S22 |
| 129 | Aug 2026 | Lesbian Space Princess "fandom truce" | Fandoms unite to mock an animated film | X | common enemy | Aug 2026 (MotM) | dead | NO | READ S7 |
| 130 | Aug 2026 | John Politics (Glen Powell) | Photo of the actor looking like a stock politician | X | generic-president face | Aug 2026 | dead | NO | READ S7, S9 |
| 131 | Aug 2026 | Things To Say | Ironic hustle-culture lists of terrible things to say to people | TikTok, Instagram | bad advice presented as alpha wisdom | Sep 2026 (MotM) | fading | YES, good: "Things to say to the Pharaoh" list card with terrible lines - checklist device already in our rules | READ S7, S9 |
| 132 | Aug 2026 | AI Rumpelstiltskin "Tip Toein' in my Jordans" | AI fake '80s fantasy film clip with a rap song | Instagram | AI slop set to rap | Oct 2026 | dead | NO (AI) | READ S7, S9 |
| 133 | Sep 2026 | Chile memes | Jokes that everything in Chile is long and thin | X, Reddit | map shape | Sep 2026 (#2 MotM) | fading; map jokes evergreen | YES: map jokes are our home ground - "Chile-shaped" sword, "Italy is a boot" - keep it to geography | READ S7, S9 |
| 134 | Sep 2026 | Black cat clapping | AI cat with human hands slowly clapping | Instagram | sarcastic applause | Oct 2026 | fading | slow sarcastic clap from a courtier is generic and drawable; no AI cat | READ S7, S9 |
| 135 | Sep 2026 | "Remember November 2026 is coming" | AI polar bear singing about the 2023 "Polar Bear 2026" meme | TikTok | prophecy of nothing | Sep-Nov 2026 | dead (the date passed) | NO | READ S9, S22 |
| 136 | Sep 2026 | iPhone Duo roasts | Duolingo, Samsung, Amul and others mock Apple's foldable | X, Instagram | brands roasting brands | Sep 2026 | dead | evidence that brands jump on launches within hours | READ S22 |
| 137 | Sep 2026 | Nathan Fielder / Elizabeth Holmes | Memes from a documentary teaser | X | awkward-documentary energy | Sep 2026 | dead | NO | READ S7 |
| 138 | Sep-Oct 2026 | Malfoid | Fan-art trend of a girl version of Draco Malfoy | X | bratty rival | Oct 2026 (MotM 28%) | dead; suffix "-oid" is incel-derived | NO | READ S7, S9 |
| 139 | Oct 2026 | Biddy Blas, "Scrib doon" | Alien racer's line in a new Star Wars racing game | gaming, X | alien catchphrase | Oct 2026 | dead | NO | READ S7, S9 |
| 140 | Oct 2026 | "Scientists reveal the hi" | Fake BBC-style headline over a dog image, reworded | Instagram | fake news headline format | Oct 2026 (#2 MotM) | fading; fake-headline format evergreen | YES: "Scientists reveal: Roman soldiers were paid in salt?" headline card, then the true answer - fits our myth-busting | READ S7, S9 |
| 141 | Oct 2026 | O Algo / "keys keys keys" | AI dog-man character saying "keys" (= KYS) | TikTok, Reels | (self-harm insult) | Nov 2026 | peak | NO (self-harm slur) | READ S9 |
| 142 | Oct 2026 | Ethan Klein affair memes | Podcaster scandal memes | X | scandal | Oct 2026 | dead | NO | READ S7 |
| 143 | Oct-Nov 2026 | "I got so mad" trend | "I once got so mad I [tiny harmless act]" | TikTok (31 Oct 2026) | mild revenge as huge rage | Nov 2026 | peak / fading | YES, strong and timeless: "Caligula once got so mad he made his horse a consul" (myth - flag it) - works without knowing the trend | READ S7, S9 |
| 144 | Nov 2026 | Jynxzi "ahh almost, almost" | Streamer failing again and again to get a Fortnite pirate token | Twitch, TikTok | almost succeeding forever | Nov 2026 | peak | YES for a siege that nearly works ("ahh, almost, almost") as a spoken line in our narrator voice, only if published by Jan 2027 | READ S9, S22 |
| 145 | Nov 2026 | Pirate Shop Token frenzy | Fortnite item that players chased for nights | Fortnite, TikTok | grinding obsession | Nov 2026 | fading | NO (game) | READ S7 |
| 146 | Nov 2026 | Chicago Bears "Yuri era" | Bears fans adopt an Australian anime fan whose posts seem lucky | X | lucky charm | Nov 2026 | peak | NO | READ S9 |
| 147 | Nov 2026 | Jensen Huang affair memes | Bollywood-scene AI edits after reports about the Nvidia CEO's private life | X, Instagram (India), Korea | tech boss in a film romance | Nov 2026 | fading | NO (real person, unverified claims; details unsure) | READ S28 |
| 148 | Nov 2026 | Huss Huss Huss ("In this town everybody goes out partying except me") | Roblox character dribbling, lip-dub audio | TikTok (13 Nov 2026; 36 million views in 6 days) | lonely kid with no talents but basketball | Nov-Dec 2026 (36 million views in 6 days per KYM) | rising / peak | maybe: a lonely monk in a party town "huss, huss, huss" - only if published by early Jan 2027; NOTE: "huss" = "huzz" slang root, mildly sexist | READ S7, S9 |
| 149 | Nov 2026 | Robert Pattinson is James Bond / cast in everything | Official Bond account named him (16 Nov 2026); jokes he is cast in every role | X | one actor everywhere | Nov 2026 | peak | format "cast as everything" for a person who held every office (e.g., Cicero) - fun, but needs the reference | READ S7, S9 |
| 150 | Nov 2026 | GTA 6 released (19 Nov 2026); "we got X before GTA 6" retires | The 13-year wait ends; in-game text "Lucia will appreciate this" becomes a meme | all platforms | the long wait | Nov 2026 | "before GTA 6" format now dead; Lucia text edits at peak | NO for "before GTA 6" (it ended); a game-style "mission text box" for a historical love story is fine without naming the game | READ S9, S32 |
| 151 | Nov 2026 | Modi's GTA 5 vs GTA 6 post | Indian PM compares India 2013 vs 2026 using the game | X | politicians using youth memes | Nov 2026 | dead | evidence for "fellow kids" death signal | READ S32 |
| 152 | Nov 2026 | Jupiter Incident 2011 | Fake "black box" audio of streamers' doomed trip to Jupiter | TikTok (first post 31 Dec 2025, wave late Nov 2026) | invented disaster lore | Nov 2026 (MotM 21%) | peak | NO (needs streamer audio); the "fake black box recording" format could narrate a real lost expedition (Franklin, 1845) - our narrator voice | READ S7, S9 |
| 153 | Nov 2026 | "Everybody's from the village, Shanaya" | Line used to mock classist snobbery; the actress joined in | Instagram Reels (India) | snob put in place | Nov 2026 | peak in India | South Asia only: a Mughal noble sneering at a farmer, reply caption in Hinglish | READ S29 |
| 154 | Nov 2026 | "Baddie epidemic" audio (Nepal) | 2,200+ Nepali women reuse a TikToker's insult audio to show their achievements | TikTok (Nepal) | owning an insult | Nov 2026 | peak in Nepal | NO for global videos; note as a Nepali reference | READ S36 |
| 155 | Nov 2026 | Pleccative numbers | Joke "third kind of number" after positive and negative | X (30 Nov 2026) | fake maths discovery | Dec 2026 | rising | YES for a maths-history Short (zero, negative numbers): "and then someone invented pleccative numbers" - only within weeks | READ S9 |
| 156 | Nov-Dec 2026 | Words of the Year: "slopaganda" (Oxford), "mogging" (Collins), "maxxing" (Dictionary.com), "human" (Cambridge) | Dictionaries' picks | news | AI angst and looks culture | Nov-Dec 2026 | peak (news) | "mog" and "-maxxing" usable as labels (see slang); "slopaganda" good for a propaganda-history Short | READ S26 |
| 157 | Dec 2026 | Balen Shah's childhood photo (Nepal) | Vintage photo of Nepal's PM sparks memes | Facebook, Instagram (Nepal) | leader as a child | Dec 2026 | peak in Nepal | NO (current politician) | READ S36 |
| 158 | Dec 2026 | IShowSpeed back in China, speaking Mandarin | Streamer's return trip | YouTube live | streamer abroad | Dec 2026 | rising | NO | READ S43 |
| 159 | Dec 2026 | GTA 6 team avoided "6-7" to stay "timeless" | Developer says they skipped 6-7 jokes on purpose | gaming press | even meme-heavy games avoid dated memes | 8 Dec 2026 | - | evidence for our rule: avoid dated memes in work that must last | READ S48 |
| 160 | Dec 2026 | Matt Damon's daughter: stop saying "6-7" | Teen tells her father the meme is outdated | interviews | parent cringe | 5 Dec 2026 | - | evidence: adult use = death | READ S48 |

Counts: 160 entries (25 from 2024, 55 from 2025, 80 from 2026). Usable in some form (YES, maybe, or "format only"): 62; South Asia only: 3; NO: 95 (most for being dead, named IP, AI-made, crude or about real tragedies). INFERRED from the rows above.

## 5. Slang dictionary (162 terms)

Meanings are READ from the sources in the last column (paraphrased, not copied). Example sentences are mine, written for our history Shorts. Tone, "safe in a history video?", "cringe risk" and "status" are INFERRED.
- Safe? **Yes** = use freely as a label or line. **Care** = only on the right beat, once. **No** = never (rude, slur, sexual, harmful, or misread by our audience).
- Cringe risk = how bad it looks when an adult brand (us) says it: **Low** (words everyone uses now), **Med** (works only with self-aware irony, once), **High** (reads as "how do you do, fellow kids").
- Status (Dec 2026): current / fading / dated / dead / evergreen.
- Sources: S2 KYM top slang 2025; S4 KYM top slang 2024; S9 KYM entries; S12 Mental Floss top 24 Gen Alpha slang 2026 (Google data Jan-Aug 2026); S13 Euronews 2026; S14 Gabb parents' guide (updated 23 Nov 2026); S15 ETV Bharat 2026 slang year-ender; S16 Lifehacker 2025; S26 Words of the Year 2026.

### 5a. The 2026 core (top searched and Word-of-the-Year terms)

| # | Term | Meaning | Example (ours) | Tone | Safe? | Cringe risk | Status | Src |
|---|---|---|---|---|---|---|---|---|
| 1 | 6-7 | Meaningless kids' inside joke, with a juggling hand sign | (do not use) | ironic | No | High | dead for teens | S12, S13, S16 |
| 2 | 41 | Another meaningless number joke, often paired with 6-7 | (do not use) | ironic | No | High | dead | S14 |
| 3 | chud | Insult for an unpleasant, often aggressive man; political edge | (do not use) | ironic/hostile | No | High | current | S12, S13, S15 |
| 4 | rizz | Charm, flirting skill | "Casanova: 100% rizz, 0% savings." | both | Yes | Med | evergreen-ish | S12, S13 |
| 5 | rizzler | Someone with a lot of rizz | "The Sun King, original rizzler." | ironic | Care | High | fading | S14 |
| 6 | cap / no cap | Lie / "for real" | "He crossed the Alps with elephants. No cap." | both | Yes | Med | evergreen | S12, S13 |
| 7 | mog / mogging | To outshine or dominate someone (looks, skill); Collins Word of the Year 2026 | "Hagia Sophia mogged every church for 900 years." | ironic | Yes | Med | current (peak) | S12, S13, S26 |
| 8 | frame mog | Out-mog someone by sheer body size | "The guard frame-mogged the emperor." | ironic | Care | High | fading | S9, S12 |
| 9 | -maxxing | Going all in on something (sleepmaxxing, looksmaxxing); Dictionary.com WOTY 2026 | "Louis XIV was wigmaxxing." | ironic | Yes | Med | current (peak) | S14, S26 |
| 10 | looksmaxxing | Optimising appearance; from incel forums | "Roman men were looksmaxxing with lead makeup." | ironic | Care | Med | current | S9, S14 |
| 11 | bop | Now mainly a misogynistic insult for girls (older sense: catchy song) | (do not use) | hostile | No | High | current | S12, S13, S14 |
| 12 | larp / larper | Faking a persona or lifestyle | "He larped as a noble for 20 years." | ironic | Yes | Med | current | S12, S13, S15 |
| 13 | aura | Perceived coolness or presence | "Cleopatra's aura: unmatched." | both | Yes | Low | evergreen | S4, S12, S13 |
| 14 | aura points / +1000 aura | Imaginary score of coolness won or lost | "-10,000 aura." (king falls in the mud) | ironic | Yes | Low | current | S12, S14 |
| 15 | aura farming | Trying on purpose to look cool; mostly mocking | "Napoleon, aura farming on a horse he never rode like that." | ironic | Yes | Med | current | S2, S9, S12 |
| 16 | sigma | Lone-wolf "above alpha" male, manosphere origin; often ironic | "Diogenes: the first sigma." | ironic | Care | High | current but tired | S12, S13, S15 |
| 17 | crash out / crashout | Lose control, meltdown, reckless outburst | "Then Caligula crashed out." | both | Yes | Low | current | S9, S12, S13, S15 |
| 18 | glazing | Over-praising someone, bootlicking | "The court poet was glazing the king again." | ironic | Yes | Med | current | S9, S12, S15 |
| 19 | huzz | Kai Cenat term for attractive women; can offend | (do not use) | crude | No | High | current | S4, S9, S12 |
| 20 | chopped | Ugly or bad-looking | "The restored fresco? Chopped." | ironic | Yes | Med | current | S2, S9, S12, S15 |
| 21 | based | Admirably not caring what others think; or just "good" | "Based monk refuses to copy the boring book." | ironic | Care | Med | evergreen-ish (political tinge) | S12 |
| 22 | clanker | Slur for robots and AI | "The chess robot was a human in a box. Not even a clanker." | ironic | Care | Med | current | S2, S12, S14 |
| 23 | unc | "Uncle": calling someone old and out of touch | "Unc Hannibal, still crossing mountains at 45." | ironic | Yes | Low | current | S4, S12, S15 |
| 24 | ate | Did something extremely well | "Hatshepsut ate." | sincere | Yes | Low | evergreen | S12, S14 |
| 25 | ate and left no crumbs | Did it perfectly | "The Mongol cavalry ate and left no crumbs." | sincere | Yes | Med | fading | S14 |
| 26 | cheugy | Out of date, trying too hard (millennial-coded) | "Togas? Cheugy by 400 AD." | ironic | Care | High | dated | S12 |
| 27 | foid | Misogynist slur | (never) | hostile | No | - | current in hate spaces | S12, S14 |
| 28 | mid | Mediocre, disappointing | "The Colossus of Rhodes? Fell over in 56 years. Mid." | both | Yes | Low | evergreen | S12 |
| 29 | crine / "son I'm crine" | Crying laughing | "Son, I'm crine." (caption under a silly decree) | ironic | Care | High | current | S12, S14 |
| 30 | delulu | Delusional (sometimes positive: ambitious dreamer) | "Icarus was delulu." | both | Yes | Low | evergreen | S12, S15 |
| 31 | quiet on the creek | Keep it secret | "Brutus: quiet on the creek." | ironic | Care | High | fading | S9, S12, S14 |
| 32 | whimsy | Childlike joy in small things (2026 lifestyle word) | "Marie Antoinette's fake farm: peak whimsy." | sincere | Yes | Low | current | S15 |
| 33 | cooked | In serious trouble, finished | "The Spartans at Thermopylae: cooked, and they knew it." | both | Yes | Low | evergreen | S15 |
| 34 | FR / FRFR | For real (for real) | "He really ate the poisoned figs. FRFR." | both | Care | Med | evergreen | S15, S14 |
| 35 | lock in | Focus hard | "The monks locked in for 30 years to copy one Bible." | sincere | Yes | Low | current | S14, S15 |
| 36 | kinda chic | Small humble wins called stylish | "Survived the winter. Kinda chic." | sincere | Care | Med | fading | S9, S15 |
| 37 | cortisol spike | Something stressful ("high cortisol"/"low cortisol") | "The peasants when the tax man arrived: cortisol spike." | ironic | Yes | Med | current | S14, S15 |
| 38 | slopaganda | AI slop used as propaganda; Oxford WOTY 2026 | "Ramesses II invented slopaganda: carving one draw as a victory." | sincere | Yes | Low | current (news) | S26 |
| 39 | brain rot | Mindless content and its effect | "Gladiator games: Roman brain rot." | ironic | Yes | Low | evergreen | S4, S14, S16 |
| 40 | slop / AI slop | Low-effort, often AI-made content | "Medieval slop: 400 identical saints." | ironic | Yes | Low | current | S4, S16 |

### 5b. Everyday 2023-2026 slang still in use

| # | Term | Meaning | Example (ours) | Tone | Safe? | Cringe risk | Status | Src |
|---|---|---|---|---|---|---|---|---|
| 41 | NPC | Someone who just follows the crowd | "Every courtier: NPC." | ironic | Yes | Low | evergreen | S14 |
| 42 | main character | Person acting as if the story is about them | "Alexander had main-character syndrome." | ironic | Yes | Low | evergreen | S14 (as "main character" usage, INFERRED) |
| 43 | it's giving | It has the feel of | "It's giving tyrant." | ironic | Yes | Med | fading | S14 (INFERRED meaning) |
| 44 | slay | Do something impressively | "Boudica slayed. Literally." | both | Yes | Med | fading | S14 |
| 45 | chat | Addressing an imagined stream audience | "Chat, he's about to cross the Rubicon." | ironic | Yes | Med | current | S9, S14 |
| 46 | chat, is this real? | Mock-asking viewers whether something is real (IShowSpeed) | "Chat, is this real? A pope who was a woman?" (then the truth) | ironic | Yes | Med | evergreen | S9 |
| 47 | lowkey | Somewhat, quietly | "Lowkey, the Vikings were great at hair care." | both | Yes | Low | evergreen | S14 |
| 48 | highkey | Very, openly | "Highkey the worst siege ever." | both | Yes | Low | evergreen | S14 |
| 49 | ratio | A reply that gets more likes than the post (= public loss) | "The Senate got ratioed by a horse." | ironic | Care | Med | fading | INFERRED (common use; not in this job's sources) |
| 50 | W / L | Win / loss | "Huge L for Napoleon in Russia." | both | Yes | Low | evergreen | S14 (INFERRED) |
| 51 | hold this L | Take this loss | "Rome, hold this L." | ironic | Yes | Med | evergreen | INFERRED |
| 52 | GOAT / goated | Greatest of all time / excellent | "Archimedes: goated." | sincere | Yes | Low | evergreen | S14 |
| 53 | bet | OK, deal | "'Attack at dawn?' 'Bet.'" | sincere | Yes | Low | evergreen | S14 |
| 54 | bussin | Delicious, great | "Garum fish sauce: bussin (to Romans)." | ironic | Care | Med | fading | S14 |
| 55 | sus | Suspicious | "The new taster looks sus." | ironic | Yes | Low | evergreen | S14 |
| 56 | no shot | No way | "No shot he survived that." | both | Yes | Low | current | INFERRED |
| 57 | ong | On God (I swear) | "Ong, Romans paid tax on urine." (true: Vespasian) | ironic | Care | Med | current | S14 |
| 58 | periodt | End of discussion | "He was the best general. Periodt." | ironic | Care | High | fading | S14 |
| 59 | tea / spill the tea | Gossip | "The court historian spilled the tea." | ironic | Yes | Low | evergreen | S14 |
| 60 | shade | Subtle insult | "This mosaic throws shade at Carthage." | both | Yes | Low | evergreen | S14 |
| 61 | salty | Bitter, annoyed | "Carthage, very salty (Rome salted it - myth)." | ironic | Yes | Low | evergreen | S14 |
| 62 | pressed | Upset, bothered | "Why is Cato so pressed about figs?" | ironic | Yes | Low | current | S14 |
| 63 | tweaking | Acting strange or overreacting | "Bro is tweaking." (a prophet foaming) | ironic | Care | Med | current | S14 |
| 64 | yap / yapper | Talk too much | "Cicero: Rome's biggest yapper." | ironic | Yes | Low | current | S14 |
| 65 | pick me | Someone who seeks approval by putting others down | (avoid: gendered) | ironic | Care | Med | current | S14 |
| 66 | performative | Doing things for show | "Performative piety." | ironic | Yes | Low | current | S2, S14 |
| 67 | situationship | Undefined relationship | "Henry VIII and Anne Boleyn: a long situationship." | ironic | Yes | Low | evergreen | S14 |
| 68 | pookie | Cute nickname | "Napoleon's letters to his pookie Josephine." | ironic | Yes | Med | current | S14 |
| 69 | zesty | Flamboyant; can be a put-down | (avoid: can be homophobic) | both | No | High | current | S14 |
| 70 | fanum tax | Taking a bite of someone's food (after streamer Fanum) | "The food taster collected the Fanum tax." | ironic | Care | High | fading | S9, S14 |
| 71 | fambushing | Tracking a family member's location to show up for free food | (rarely fits) | ironic | Care | High | new 2026 | S14 |
| 72 | skibidi | Nonsense word from Skibidi Toilet; filler for "bad/good/weird" | (do not use) | ironic | No | High | dated | S9, S14 |
| 73 | gyatt | Exclamation, mostly about someone's body | (do not use) | crude | No | High | dated | S9, S14, S15 |
| 74 | mewing | Tongue posture claimed to sharpen the jaw | "Roman busts: all mewing." | ironic | Care | High | dated | S9, S14 |
| 75 | Ohio | "Weird place where cursed things happen" | (do not use) | ironic | No | High | dead | S9, S14 |
| 76 | let him cook | Let him keep going, he knows what he is doing | "Galileo, let him cook." | both | Yes | Low | evergreen | S14 |
| 77 | cooking / cooked | (see 33) "he's cooking" = doing well | "Newton was cooking in quarantine." | both | Yes | Low | evergreen | S14 |
| 78 | understood the assignment | Did exactly what was needed, perfectly | "The architect understood the assignment." | sincere | Yes | Low | fading | S14 |
| 79 | caught in 4K | Caught with clear proof | "Caught in 4K: Nero on the lyre." (myth) | ironic | Yes | Low | evergreen | S14 |
| 80 | rent free | Something stuck in your head | "Carthage lived rent free in Cato's head." | ironic | Yes | Low | evergreen | S14 |
| 81 | touch grass | Go outside, get off the internet | "The hermit touched too much grass." | ironic | Yes | Low | evergreen | S14 |
| 82 | hits different | Feels special | "Victory after 10 years hits different." | sincere | Yes | Low | evergreen | S14 |
| 83 | IYKYK | If you know, you know | (only on a true in-joke) | both | Care | Med | evergreen | S14 |
| 84 | sending me | Making me laugh hard | "This decree is sending me." | ironic | Care | Med | fading | S14 |
| 85 | I'm dead / 💀 | That's very funny | skull emoji label after a silly death | ironic | Care | Low | evergreen | S14 |
| 86 | bruh | Disbelief | "Bruh." (one word on a sign) | ironic | Yes | Low | evergreen | INFERRED |
| 87 | vibe / vibe check | Mood / test of mood | "Vibe check: failed." (Inquisition) | both | Yes | Low | evergreen | S14 |
| 88 | the ick | Sudden turn-off | "She got the ick when he ate with his dagger." | ironic | Yes | Low | evergreen | S14 |
| 89 | red flag / green flag / beige flag | Warning sign / good sign / boring quirk | "Red flag: he names his horse consul." | both | Yes | Low | evergreen | S14 |
| 90 | glow up / glow-up | Big improvement | "Edo to Tokyo: glow-up." | sincere | Yes | Low | evergreen | S14 |
| 91 | flex / weird flex but OK | Show off / odd boast | "Weird flex, but OK." (Pharaoh's 100 kids) | ironic | Yes | Low | evergreen | S14 |
| 92 | drip | Stylish clothes | "Samurai drip." | sincere | Yes | Med | fading | S14 |
| 93 | fire | Excellent | "This aqueduct is fire." | sincere | Yes | Low | evergreen | S14 |
| 94 | lit | Exciting | (dated) | sincere | Care | High | dated | S14 |
| 95 | on fleek | Perfect | (dead) | sincere | No | High | dead | S14, S18 |
| 96 | yeet | Throw hard | "Defenestration of Prague: they yeeted them." | ironic | Care | High | dead (recognised) | S14, S18 |
| 97 | OK boomer | Dismissing an older person | "OK boomer." (to a 60-year-old senator) | ironic | Care | Med | dated | S14 |
| 98 | basic | Unoriginal, mainstream | "Basic Roman villa." | ironic | Yes | Low | evergreen | S14 |
| 99 | extra | Over the top | "Versailles was extra." | ironic | Yes | Low | evergreen | S14 |
| 100 | savage | Brutally harsh, impressively bold | "Savage reply from the Spartans: 'If.'" | both | Yes | Low | evergreen | S14 |
| 101 | shook | Shocked | "Rome was shook." | both | Yes | Low | evergreen | S14 |
| 102 | say less | Understood, no need to explain | "'Burn the ships?' 'Say less.'" | sincere | Yes | Low | evergreen | S14 |
| 103 | standing on business | Doing what you said, seriously | "Cato stood on business: Carthage must be destroyed." | sincere | Yes | Med | current | S14 |
| 104 | big back | Someone who eats a lot | "Henry VIII: big back era." | ironic | Care | Med | current | S14 |
| 105 | biblically accurate | Strange, overwhelming to look at (from "biblically accurate angels") | "A biblically accurate cherub." | ironic | Yes | Low | current | S14 |
| 106 | menty b | Mental breakdown | (avoid: mental health) | ironic | Care | Med | fading | S14 |
| 107 | twin / twizzy | Close friend or look-alike | "Romulus and Remus: twin (literally)." | ironic | Care | Med | current | S14 |
| 108 | gng / vro / bro | Gang / bro (friend) | "'Gng, we're crossing the Rubicon.'" | ironic | Care | High | current | S2 (vro in copypasta), S14 |
| 109 | tuff | Cool, tough | "Ivan the Terrible's hat: tuff." | ironic | Yes | Med | current | S9 |
| 110 | holy airball | Someone's attempt badly missed | "Holy airball. The catapult hit their own wall." | ironic | Care | Med | fading | S9 |
| 111 | dead rose 🥀 / 💔 | Mock heartbreak | 🥀 next to a dumped queen | ironic | Care | Med | fading | S2 |
| 112 | TS / PMO / ICL / SYBAU | Rude acronyms ("this shit", "pisses me off", "I can't lie", "shut up") | (never) | crude | No | High | fading | S2, S9 |
| 113 | SDIYBT | Crude acronym | (never) | crude | No | High | dead | S9 |
| 114 | performative male | Man faking soft interests to attract | (as 66) | ironic | Care | Med | fading | S2, S9 |
| 115 | brat | Messy, confident, unbothered (2024) | (dated) | ironic | No | High | dead | S4 |
| 116 | demure / mindful | Mock-modest (2024) | (dated) | ironic | No | High | dead | S4, S9 |
| 117 | girl math / girl dinner | Funny "logic" for spending / snack plate as dinner | "Medieval peasant dinner: girl dinner." | ironic | Care | Med | fading | S14 |
| 118 | bed rot | Staying in bed all day on purpose | "Louis XV's bed-rot era." | ironic | Yes | Low | fading | S14 |
| 119 | delulu is the solulu | Delusion is the solution | "Columbus: delulu is the solulu." | ironic | Care | Med | fading | INFERRED (variant of 30) |
| 120 | core (-core) | An aesthetic ("cottagecore") | "Medievalcore." | sincere | Yes | Low | evergreen | INFERRED |
| 121 | era ("in my X era") | A life phase | "Rome in its decline era." | sincere | Yes | Low | evergreen | INFERRED |
| 122 | villain arc | Turning bad, story-style | "Octavian's villain arc." | ironic | Yes | Low | evergreen | INFERRED |
| 123 | lore | Backstory | "The lore of the Holy Roman Empire is insane." | ironic | Yes | Low | evergreen | INFERRED |
| 124 | canon event | A painful moment that had to happen | "Getting exiled: canon event." | ironic | Yes | Low | evergreen | INFERRED |
| 125 | side quest | A distraction from the main goal | "Napoleon's Egypt side quest." | ironic | Yes | Low | evergreen | INFERRED |
| 126 | speedrun | Doing something as fast as possible | "Four emperors in one year: a speedrun." | ironic | Yes | Low | evergreen | S7 (Scientology "speedrun" usage), INFERRED |
| 127 | skill issue | Your failure is your fault | "Lost to an army of 300? Skill issue." | ironic | Yes | Low | evergreen | INFERRED |
| 128 | POV | "Point of view": you are in this scene | "POV: you're a Roman taster." | sincere | Yes | Low | evergreen | INFERRED |
| 129 | nobody: / me: | Format: no one asked, yet someone does X | "Nobody: / Caligula: makes horse consul." | ironic | Yes | Low | evergreen | INFERRED |
| 130 | emotional damage | Mock pain after an insult | "Emotional damage." (Senate roast) | ironic | Care | Med | dated | INFERRED |
| 131 | hear me out | Proposing a strange idea | "Hear me out: wooden horse." | ironic | Yes | Low | evergreen | INFERRED |
| 132 | it's the X for me | Pointing to the funniest detail | "It's the tiny crown for me." | ironic | Care | Med | fading | INFERRED |
| 133 | no thoughts, head empty | Blank mind | (label over a guard) | ironic | Care | Med | dated | INFERRED |
| 134 | plot armour | Survives because the story needs him | "Rasputin had plot armour." | ironic | Yes | Low | evergreen | INFERRED |
| 135 | gatekeep / gaslight / girlboss | Mock self-help triad | "Catherine the Great: gaslight, gatekeep, girlboss." | ironic | Care | High | dated | INFERRED |
| 136 | simp | Someone overly devoted to a crush | "Mark Antony simped." | ironic | Care | Med | fading | S14 |
| 137 | stan | Obsessed fan | "Rome stanned Greece." | both | Yes | Low | evergreen | S14 |
| 138 | ship | Want two people together | "Historians ship them." | sincere | Yes | Low | evergreen | S14 |
| 139 | opp / opps | Enemies, rivals | "Rome vs its opps." | ironic | Care | Med | current | S14 |
| 140 | jit | Young kid (AAVE) | (avoid) | both | Care | High | current | INFERRED |
| 141 | finna | Going to | (avoid: AAVE in a brand's mouth reads as borrowing) | both | No | High | current | S14 |
| 142 | dub | A win | "Massive dub at Agincourt." | sincere | Yes | Med | current | S14 |
| 143 | valid | Acceptable, fair | "His reason was valid, honestly." | sincere | Yes | Low | evergreen | INFERRED |
| 144 | slaps | Is excellent (music, food) | "This war chant slaps." | sincere | Yes | Med | fading | S14 |
| 145 | sheesh | Impressed exclamation | "Sheesh." (sign held by a peasant at a pyramid) | ironic | Care | High | dated | INFERRED |
| 146 | no because... | Start of an incredulous reaction | "No because WHY did they eat the doctor?" | ironic | Care | Med | fading | INFERRED |
| 147 | hits / "this hits" | It is good | (as 82) | sincere | Yes | Low | evergreen | INFERRED |
| 148 | "-ahh" (goofy ahh, "ahh" sound) | Softened spelling of "ass" as a suffix ("goofy ahh") | (do not use) | ironic | No | High | current | INFERRED |
| 149 | menace | Troublemaker (often affectionate) | "Diogenes was a menace." | ironic | Yes | Low | evergreen | INFERRED |
| 150 | unhinged | Wildly irrational | "An unhinged decree." | ironic | Yes | Low | evergreen | INFERRED |
| 151 | feral | Wild, out of control | "The crowd went feral." | ironic | Yes | Low | evergreen | INFERRED |
| 152 | rizz / aura duel ("aura battle") | Kids' contests of coolness | "An aura battle at the Field of the Cloth of Gold." | ironic | Yes | Med | current (Lifehacker Sep 2026 headline) | S22 |
| 153 | loser core | Celebrating being a loser (aesthetic) | "Loser-core Byzantine emperor." | ironic | Care | High | new (Lifehacker Oct 2026 headline) | S22 |
| 154 | cheesin' | Grinning widely | "Cheesin' after the coronation." | ironic | Care | High | new (Lifehacker May 2026 headline) | S22 |
| 155 | you the birthday | You are the star | "Caesar walking in: you the birthday." | ironic | Care | High | fading | S9, S10 |
| 156 | I can't do Nathan | "I can't do anything" (from a 2026 gaming clip) | (only if it fits exactly) | ironic | Care | High | current | S14 |
| 157 | scuba | "Something stinks" hand gesture | "The plague city: scuba." | ironic | Yes | Med | current | S14, S11 |
| 158 | crashout (noun) | Person prone to crashing out | "The Senate's resident crashout." | ironic | Care | Med | current | S9 |
| 159 | jestermaxxing | Acting the fool on purpose (KYM Jan 2026 intro) | "The court jester was jestermaxxing." | ironic | Care | High | rare | S7 |
| 160 | NPC behaviour | Acting without a will of your own | (as 41) | ironic | Yes | Low | evergreen | S14 |
| 161 | glazer | Someone who glazes (see 18) | "The chronicler was a glazer." | ironic | Yes | Med | current | S9 |
| 162 | rizz party / "W rizz" / "L rizz" | Good or bad flirting | "L rizz: love letter in invisible ink." | ironic | Care | High | fading | INFERRED |

Rule from the table (INFERRED): the words that are both safe and low-cringe for us are the ones that describe a story shape (villain arc, lore, canon event, side quest, speedrun, plot armour, main character, POV, glow-up, cooked, mid, aura, delulu, unc, rent free, caught in 4K). Those fit history and will still read in 2028. Words from a single creator, a single song or with a crude core (huzz, gyatt, skibidi, 6-7, SYBAU, foid, bop, chud) are out.

## 6. South Asian meme culture (India, Nepal, Pakistan, Bangladesh) - 52 entries

How it works (READ S19-S21, S27-S31, S53; INFERRED pattern): South Asian meme culture runs on **a fixed bank of film and TV reaction faces and lines** (decades old, used as images and voice clips every day) plus **short national waves** (a song, a politician's slip, a cricket result) that last 1-3 months. Hinglish captions over a Bollywood face are the default format. Cricket and India-Pakistan rivalry produce the biggest spikes but are divisive. Since 2025, youth politics (Nepal Sep 2025, India's Cockroach Janta Party 2026) has run on memes, which makes many current Indian and Nepali memes political.

"Global?" = would a global English-speaking viewer get it without help (INFERRED): Yes / Partly (gets the face, not the line) / No.

### 6a. Evergreen reaction faces and lines (the bank)

| # | Meme | Source | What it means as a meme | Since | Status | Global? | Use in our Shorts | Tag, src |
|---|---|---|---|---|---|---|---|---|
| 1 | Baburao (Hera Pheri, Phir Hera Pheri) - Paresh Rawal | 2000 and 2006 films | the gold standard Indian reaction set: confusion, anger, panic | 2000s; memes renewed in 2025 when Rawal left and re-joined Hera Pheri 3 | evergreen | Partly | NO direct copy (real actor and film); our narrator can say a Baburao-style line in Hinglish for South Asian-targeted videos only | READ S39 |
| 2 | "Utha le re Baba" (Baburao) | Hera Pheri | "God, take me / take them away" - exasperation | 2000 | evergreen | No | caption idea for a fed-up minister (South Asia version) | READ S39 |
| 3 | "Ye Baburao ka style hai" | Phir Hera Pheri | swagger: "this is my style" | 2006 | evergreen | No | swagger label for a Mughal noble | INFERRED (common use; film year not checked this session) |
| 4 | "Rasode mein kaun tha?" | Saath Nibhaana Saathiya (2010 TV) remixed by Yashraj Mukhate | "who did it?" interrogation; answer "Rashi" | Aug 2020 | evergreen (recognised), not active | No | "Kitchen mein kaun tha?" when the royal food is poisoned - South Asia only | READ S38 |
| 5 | "Aayein?" ... "Baigan" | school-kid interview clip | confused "pardon?", absurd answer | 2023 | evergreen (recognised) | Partly (face) | a confused scribe: "Aayein?" (one word, spoken by character) | READ S37 |
| 6 | "Bhai kya kar raha hai tu" (Ashneer Grover) | Shark Tank India S1 | "bro, what are you doing?" at a bad idea | 2022 (KYM page says an episode date in "January 2021", which cannot be right for S1 - unsure) | evergreen | Partly | an advisor reacting to the king's plan; drawn face, not Grover | READ S9 |
| 7 | "Moye moye" | Serbian song "Dzanum" (Teya Dora) used as a sad sound | failure / sad moment sound | Nov-Dec 2023 (India Trends 100 in Dec 2023, about 0-1 now) | dead as a sound, recognised | Partly | NO (music); spoken "moye moye" by a character at a failure works in India | READ S40; SEEN S23 |
| 8 | "Ye kya ho raha hai?" | widely used Hindi exclamation over shocked faces | "what is happening?" | unsure origin - KYM search returned a different meme | evergreen phrase | No | spoken by a shocked peasant | unsure origin |
| 9 | Binod | YouTube comment-section name spam | random name spam = meme for nonsense | Jul 2020 | dead (recognised) | No | NO | READ S9 |
| 10 | "Ye hamari pawri ho rahi hai" (Dananeer, Pakistan) | Instagram clip | posh-accent "party" | Feb 2021 | dead (recognised) | Partly | NO | READ S9 |
| 11 | "Mere Karan Arjun aayenge" | Karan Arjun (1995) | stubborn faith someone will return | film era | evergreen | No | for a queen waiting for sons' return - South Asia only | INFERRED (not checked this session) |
| 12 | "Kitne aadmi the?" | Sholay (1975) | "how many were there?" interrogation | film era | evergreen | No | a general after a defeat | INFERRED |
| 13 | "How's the josh?" "High, sir!" | Uri (2019) | morale shout | 2019 | fading (political tinge) | No | Care | INFERRED |
| 14 | "Pushpa jhukega nahi" / Pushpa swagger | Pushpa (2021) | "I won't bow" | 2021-2024 | fading | Partly | Care | INFERRED |
| 15 | Jethalal faces (Taarak Mehta Ka Ooltah Chashmah) | TV sitcom | panic, scheming | 2010s | evergreen | No | South Asia only | INFERRED |
| 16 | Majnu bhai's painting (Welcome, 2007) | film | proud of terrible art | 2007 | evergreen | No | a pharaoh proud of a bad statue - South Asia version | INFERRED |
| 17 | "Tension lene ka nahi" (Munna Bhai) | film | don't worry | 2003 | evergreen | No | Care | INFERRED |
| 18 | Bhupendra Jogi | street interview, 2023 | absurd name repeat | 2023 | dead | No | NO | READ S22 (2023 headlines) |
| 19 | "Just looking like a wow" | Jasmeen Kaur's selling reels, 2023 | sing-song praise | 2023 | dead (recognised) | No | NO | READ S22 |
| 20 | "Ee sala cup namde" (RCB) | fan slogan "this year the cup is ours" | eternal hope; RCB won IPL in 2025 | 2017 onward | evergreen (now ironic in reverse) | No | a dynasty that "finally wins" after centuries | READ S9; READ Deccan Chronicle headline (RCB's historic IPL win, 2025) |
| 21 | "Maaro mujhe maaro" (Momin Saqib, Pakistan fan) | 2019 World Cup fan clip | "hit me!" despair after losing | 2019 | evergreen in India-Pakistan | Partly | NO (real fan) | INFERRED (not checked this session) |
| 22 | "Friendship ended with Mudasir" (Pakistan) | Facebook post; sold as NFT in 2021 | dramatic friendship break | first post unsure; NFT sale Aug 2021 | evergreen (recognised) | Partly | "Friendship ended with Sparta, now Athens is my best friend" - the format is the joke | READ S22 (Inshorts, Aug 2021 headline) |

### 6b. India 2024-2026 waves

| # | Meme | Month | What | Status | Global? | Use | Tag, src |
|---|---|---|---|---|---|---|---|
| 23 | "Juice pila do mosambi ka" | Jul-Aug 2024 | creepy-flirty juice request | dead | No | NO | READ S9, S53 |
| 24 | Dolly Chaiwala serves Bill Gates | 2024 | tea-seller meets billionaire | dead | Partly | NO | READ S22 (Indian Express 2024 headline) |
| 25 | Budget "Makhana Board" jokes | Feb 2025 | absurd budget item | dead | No | NO | READ S21 |
| 26 | Ghibli selfie trend | Mar 2025 | AI Ghibli filter | dead | Yes | NO | READ S21 |
| 27 | Vishal Mega Mart security guard | May 2025 | everyone "applies" for the guard job | dead | No | NO | READ S19, S21 |
| 28 | "Greatest Noida" (Nadaaniyan) | Mar 2025 | bad film line defending a city | dead | No | NO | READ S20 |
| 29 | Saiyaara crying | Jul 2025 | over-the-top cinema sobbing | dead | No | NO | READ S20 |
| 30 | Farah Khan and her cook Dilip | 2025 | YouTube cooking duo, Dilip a star | fading | No | NO | READ S20 |
| 31 | "Waah, Shampy, waah" | 2025 | viral marital-row line for betrayal | dead | No | NO | READ S55 (ThePrint via search summary only) |
| 32 | Ba***ds of Bollywood (Aryan Khan show) | Sep 2025 | meta-Bollywood show memes | dead | No | NO | READ S19 |
| 33 | Dhurandhar FA9LA entry and hookstep | Dec 2025 - Mar 2026 | villain swagger dance; police and athletes copied it | fading (Trends 100 in Mar 2026, 2 now) | Partly (Gulf too) | South Asia: silent hookstep entrance for a villain vizier | READ S27; SEEN S23 |
| 34 | "Yeh Oscar type aise hi hote hai sir" (Tees Maar Khan) revived | Dec 2025 | Akshaye Khanna old line | dead | No | NO | READ S27 |
| 35 | "First in my bloodline" | Feb-Mar 2026 | generational "firsts"; Zomato, Netflix India joined | fading | Yes | YES (see timeline #92) | READ S34 |
| 36 | Samay Raina "Still Alive" | Apr 2026 | comeback; brands pun on "Samay" (time) | dead | No | NO | READ S33 |
| 37 | Akshay Kumar "Hi Roopa, naha liya?" | Mar 2026 | old film line in real life | dead | No | NO | READ S22 |
| 38 | Met Gala Bollywood comparisons ("Shava Shava") | May 2026 | Hollywood looks matched to Bollywood songs | dead | Partly | NO | READ S22 (NDTV 5 May 2026) |
| 39 | Cockroach Janta Party | May-Jul 2026 | youth satire party; protest memes (Subway Surfers, GTA styles) | fading | No | NO (politics) | READ S31 |
| 40 | Ravi Kishan "Jaldi the late", "home from work" | Jul-Aug 2026 | confident verbal slips; Juventus, Dortmund, Liverpool used it | fading | Partly (football fans) | South Asia: spoken slip by a messenger | READ S30 |
| 41 | MEA uses a South Park meme on J&K claims | Jul 2026 | government meme reply | dead | No | NO | READ S22 (TNIE 29 Jul 2026) |
| 42 | "Main barbad..." / "Hum chip de chuke sanam" - Jensen Huang Bollywood edits | Nov 2026 | AI Bollywood scenes of a tech scandal | fading | Partly | NO | READ S28 |
| 43 | "Everybody's from the village, Shanaya" | Nov 2026 | anti-snob comeback line; the actress joined in | peak | No | South Asia only | READ S29 |
| 44 | Modi's GTA 5 vs GTA 6 post | Nov 2026 | PM uses the game launch for a development claim; parties argue in GTA memes | dead | Partly | NO | READ S32 |
| 45 | Golmaal's Vasooli Bhai as "Maharshi Vasooli" (Ramayana meme) | Nov 2026 | film face in a mythology meme | fading | No | NO (religious) | READ S22 (NDTV 11 Nov 2026) |

### 6c. Cricket

| # | Meme | Month | What | Status | Global? | Use | Tag, src |
|---|---|---|---|---|---|---|---|
| 46 | "114 all out" Pakistan influencer meltdown | Feb 2026 (T20 World Cup) | memes after another India win | dead | No | NO (rivalry) | READ S41 |
| 47 | "Hum dispresan mein hain" (Babar Azam demoted) | Feb 2026 | broken-English despair | dead | No | NO | READ S41 |
| 48 | Sanju Samson "Mallu in the team" | Mar 2026 | player references a fan meme | dead | No | NO | READ S22 (TOI 17 Mar 2026) |
| 49 | Kohli "algorithm" likes | Apr 2026 | jokes after a liked photo | dead | No | NO | READ S22 (NDTV 17 Apr 2026) |
| 50 | Medhavi Bidhuri's "6-7" celebration | Aug 2026 | cricketer celebrates with 6-7, takes jersey 67 | dead | No | NO | READ S22 (Yahoo Sports 21 Aug 2026) |
| 51 | Pakistan fan "India ko beat karna hai" plea | Sep 2026 | fan begs a coach | dead | No | NO | READ S41 |

### 6d. Nepal, Bangladesh

| # | Meme | Month | What | Status | Global? | Use | Tag, src |
|---|---|---|---|---|---|---|---|
| 52 | Nepal: #NepoKids (Sep 2025), "Expose Jholey" (Sep 2025), One Piece flag; "Baddie epidemic" audio (Nov 2026); Balen Shah childhood photo (Dec 2026) | Sep 2025 - Dec 2026 | protest memes that toppled a government; women reclaiming an insult; PM's childhood photo | Nepo Kids dead as meme (history now); baddie audio and Balen photo at peak in Nepal | No | NO for gags (politics, deaths in 2025 protests); the 2025 Nepal story itself is a possible serious Short later | READ S35, S36 |

Bangladesh: I found no Bangladesh-specific meme wave with dated coverage beyond the 2023 "moye moye" spread (S40 related: Asia News Network Oct 2023) and a Google study that Bangladeshi users lead "AI clothing edits" (Nov 2026 headline, S22). This is a gap.

### 6e. What a global English audience would still get (INFERRED)
- **Gets it:** shocked or angry faces (the face carries it), "first in my bloodline", cricket as "a sport" (not the players), Bollywood dance as dance, Ravi Kishan's clips only among football fans.
- **Does not get it:** any Hindi or Urdu line (Baburao, Rasode, Aayein, Jaldi the late, Shanaya), Indian TV characters, Indian politicians, cricket players' in-jokes.
- **Rule for us:** a South Asian meme can go in a video only if (a) the picture works alone for global viewers and (b) the Hindi line is a bonus for South Asian viewers, not the punchline. Otherwise make a separate South-Asia-targeted cut or skip it.

## 7. How to judge freshness

### 7a. Signals (READ where sourced, else INFERRED)
| Stage | Signals | Evidence |
|---|---|---|
| Rising | Many small creators reuse the sound/format within days; KYM "submission" or new entry with "popularized in [this month]"; first explainer headlines ("What is X?"); not yet in Google Trends or tiny there; teen comment sections use it straight | KYM entries list first posts and "gained N views in N days" (e.g., Huss Huss Huss: 36 million views in 6 days, S9); explainer headlines in Google News (S22) |
| Peak | Know Your Meme "Meme of the Month" nominee or winner; "explained" articles in Mashable, Know Your Meme, Yahoo; celebrities join; Google Trends spike | Monthly winners S5-S7; Trends spikes S23 |
| Fading | Brands post it ("moment marketing", hours after the moment); politicians, police, government accounts use it; schools ban it; "Is X dead?" articles; adults explain it to adults (Lifehacker "Out-of-Touch Adults' Guide", parents' slang guides) | Brands on Samay Raina and iPhone Duo within hours (S33, S22); Delhi and Mumbai Police on FA9LA (S27); schools banning 6-7 (S18); Brandwatch's stages: mainstreamification, irritation, backlash (S17) |
| Dead | Heads of state or the Pope do it; teens mock people who still say it; it appears in New Year fireworks or ads; "that meme is outdated" stories; Trends at under 10% of peak | Pope Leo does 6-7 (May 2026), Matt Damon's daughter (Dec 2026), GTA 6 team avoiding it to stay timeless (Dec 2026) (S48); Jet2 meme in London fireworks 1 Jan 2026 (S45); Yahoo "how 6-7 lost its grip" Mar 2026 (S48) |
| Evergreen | Used for 3+ years by many groups; no single clip needed to get it; has become a word or a reaction face | aura (2023-2026), rizz, delulu, mid, cooked, James Doakes face, "chat is this real" (S4, S9, S12) |

Brandwatch's point that matters most for us: a trend dead for 18-24-year-olds can still be peaking for 35-55-year-olds (READ S17). Our audience is young, so we must use the young clock.

### 7b. Typical lifespans by type (INFERRED from S5-S7, S17, S23)
| Type | Typical life at peak | Long tail | Examples |
|---|---|---|---|
| Viral sound / song clip | 2-6 weeks | 3-6 months as background | Gut Genug, Bazooka, Jet2, moye moye |
| One-off event or scandal meme | 1-3 weeks | recognised for 1-2 years | Coldplay kiss cam, Doorbell Chud, Jensen Huang |
| Monthly format (image macro, edit trend) | about 1 month | 3-6 months | Skeleton shield, Things to Say, Malfoid, Son |
| TikTok "trend" (dance, prompt) | 2-8 weeks | 3 months | I got so mad, scuba dance, first in my bloodline |
| Animal celebrity | 1-3 months | a year of follow-up news | Moo Deng, Punch, Jimothy |
| AI character universe (Italian brainrot) | 2-3 months | 1-2 years in kids' games and toys | Tung Tung Tung Sahur |
| Product fad | 3-6 months | 12 months down | Labubu, Dubai chocolate |
| Kids' catchphrase | 6-12 months | 12+ months among younger kids | 6-7 (Sep 2025 - mid 2026) |
| Slang word | 1-3 years rising | 3-10 years | aura, rizz, mid, cooked, unc |
| Reaction face / structural format | years | evergreen | James Doakes stare, "nobody: / me:", POV, speedrun, villain arc |

### 7c. The age rule for a video that lives for years
1. Our Shorts keep getting views for 1-3 years (INFERRED: Shorts are recommended long after upload). Any timely meme will be dead for most of that life.
2. **Default: evergreen only.** Use slang that names a story shape or a feeling (5a/5b "Yes, Low cringe"), reaction archetypes drawn in our own style, and structural formats (POV, "nobody: / me:", matchup cards, morning routine, fake headline, checklists, "things to say", speedrun).
3. **A timely meme is allowed** only if all are true: it broke out less than 6 weeks before the publish date; it is rising or at peak (not yet used by big brands, politicians or parents); the joke still works for a viewer who never saw the meme (the picture or line is funny on its own); and it is one beat, under 2 seconds, never the hook and never the ending.
4. **Never** use a meme older than 6 months that came from one clip, song or event, unless it has become evergreen (shown by 7a evidence).
5. **Never** pin the date in the joke itself ("2026 is coming", "before GTA 6", "6-7"). The GTA 6 team avoided 6-7 for exactly this reason (READ S48).
6. The hook and the last picture must be evergreen; timely gags go in the middle where they can be missed without loss.

## 8. Build list for Memer

### 8a. Checklist - run on every meme idea (each item is a yes/no test)
1. **Dated:** I can name the month it broke out and at least one dated source (KYM entry, news article). If not: do not use.
2. **Age at publish:** for a timely meme, publish date minus breakout date is under 6 weeks. For evergreen, the 7a evidence shows 2+ years of use.
3. **Stage:** it is not yet in the "fading" or "dead" signals of 7a (no brand wave, no politician or Pope, no "is X dead" story, no parents' explainer).
4. **Trends check:** Google Trends worldwide (and India for South Asian memes) is still rising or at peak in the last 4 weeks; or the meme is social-only and still rising on KYM.
5. **Stands alone:** a viewer who never saw the meme still laughs or understands (test: describe the beat without naming the meme; is it still funny?).
6. **Audience:** a global English viewer gets it; if it needs Hindi/Urdu, it is a bonus layer only (6e).
7. **Beat fit:** it lands on the exact word the narration is about, matches the emotion of the beat (rage, smugness, failure, triumph), and makes the history clearer, not vaguer.
8. **One joke per sentence, under 2 seconds** (project RULEBOOK humour rules).
9. **Not the hook and not the last picture** (unless evergreen).
10. **No music:** it does not need a copyrighted song or sound (no generated music rule; viral songs only as a spoken line or visual nod).
11. **No named IP parody:** it does not copy a named show, film, game or mascot character (project RULEBOOK); we draw our own version of the gesture or pose.
12. **No real-person harm:** it does not mock a real private person, a victim, a death, a crime, or a current politician (Kirkification, Luigi, Doorbell Chud, cave divers: no).
13. **Not crude, not a slur:** none of the "No" words in section 5 (huzz, gyatt, foid, bop, chud, SYBAU, TS PMO, "keys"), no sexual meaning.
14. **Not AI-made:** we do not paste AI slop images; AI-trend gags are redrawn in our style or skipped.
15. **Cringe test:** if a 40-year-old brand manager said it, would a 16-year-old wince? If yes, cut, or use only as a self-aware label on an object (rule: slang appears as a label on a thing, not in the narration - project humour study, point 8).
16. **True:** the historical fact under the joke is checked (the Writer's fact sheet), and any myth is flagged as myth.
17. **Drawable:** it can be drawn in our flat style in one shot (pose, label, sign, card, freeze), with round ball hands, no photo.
18. **Gag log:** it has not been used in our last 10 videos (fresh-gags rule).
19. **Spoken line rule:** if a character "says" the meme, it is a short line in the narrator's voice with mouth movement and text beside the speaker (memory rules).
20. **Fallback:** a non-meme version of the same beat is written, in case the Critic or user cuts it.

### 8b. Monthly refresh routine (about 1-2 hours, first week of each month)
Tools saved in `agents/memer/research/tools-current-memes/` (all worked on 9 Dec 2026). Run with `python -I -X utf8`.

1. **Know Your Meme monthly poll** (best single source of what peaked last month, with links to each entry):
   - Poll (last week of the month): `https://knowyourmeme.com/editorials/poll/cast-your-vote-for-<month>-<year>s-meme-of-the-month` (some months use `/editorials/` or `/editorials/meme-review/` instead of `/poll/`; try all three).
   - Winner (first days of next month): `https://knowyourmeme.com/editorials/poll/see-the-winner-of-<month>-<year>s-meme-of-the-month`.
   - Year end: `.../poll/cast-your-vote-for-the-meme-of-<year>` (early December) and `.../meme-review/meme-of-the-year-the-top-20-memes-of-<year>` (mid December), plus `.../meme-review/kym-review-the-top-slang-terms-of-<year>`.
   - Read the intro paragraph: it names 5-8 memes of the month. Then `kym.py "<name>"` for each to get the "About" and "Origin" with dates.
2. **Google News RSS** (dated headlines, newest first): `rss.py` with these queries (prefix `IN:` for the India edition):
   `"viral meme <Month> <Year>"`, `"Know Your Meme"`, `"Out-of-Touch Adults' Guide to Kid Culture"` (Lifehacker's weekly kids' culture column - dated, reliable), `"Gen Alpha slang <Year>"`, `"TikTok trend"`, `"viral TikTok sound"`, `"IShowSpeed"`, `"Kai Cenat"`, `"<current big event> memes"`, `IN:"viral meme India"`, `IN:"Bollywood meme viral"`, `IN:"cricket meme viral"`, `IN:"Nepal viral meme"`, `IN:"Pakistan viral meme"`, `"is <meme> dead"`.
3. **Google Trends** (shape of the curve): `gt.py "<12 months ago> <today>" "" term1 term2 ...` (max 5 terms; empty geo = worldwide, `IN` = India). Compare every candidate against a known reference (e.g., "aura farming") so the numbers mean something. Rising = last 4 weeks above the 8 weeks before. Note: single slang words are noisy (sigma, cap, 6 7) - use phrases.
   - Daily trending searches: `https://trends.google.com/trending/rss?geo=IN` (and `geo=US`) - shows what people search today with traffic numbers.
4. **Article bodies:** `body.py <url>` returns the date and text (works on most news sites; ThePrint and NDTV blocked it here - use another outlet).
5. **Slang:** each quarter, reread Mental Floss / Euronews "most searched Gen Alpha slang" (Unscramblerer Google data), the Gabb parents' guide (`https://gabb.com/blog/teen-slang/`, updated monthly) and Lifehacker's column. A term that appears in parents' guides is already peaking; one that appears in KYM first is rising.
6. **Year-end lists** (December): Know Your Meme top 20, Mashable, Rolling Stone, Hyperallergic, Daily Dot, TikTok "Year on TikTok", Dictionary Words of the Year (Oxford, Collins, Dictionary.com, Cambridge, Merriam-Webster), Indian year-enders (Indian Express, NDTV, ThePrint, Esquire India, Hollywood Reporter India).
7. **Update** this file's timeline: add new rows, move each old row's status (rising -> peak -> fading -> dead), and keep a "usable now" shortlist of at most 10 timely memes with their expiry date (breakout + 6 weeks).
8. **What did not work** (skip): Hyperallergic and Rolling Stone pages through curl (empty or paywall redirect); ThePrint (security check), NDTV via search; DesignRush (403); the browser pane for Google Trends charts while the pane is hidden (time-outs); TikTok and Instagram discovery without login (lessons file).

## 9. Gaps and doubts
1. **I did not watch the memes.** No TikTok, Reels or YouTube clip was viewed: the browser pane was hidden and timed out, and TikTok/Instagram need login (lessons file). Every "what it is" comes from Know Your Meme entries and news text (READ). Before Memer uses any meme, someone must watch the original once.
2. **Status calls are my judgement** (INFERRED) from dates, Trends shapes and the signals in 7a; only 15 terms have Trends data.
3. **Social-only memes are invisible in Trends** (Jupiter Incident, Punch, Clanker show 0-3), so Trends cannot rank them; KYM poll shares are the only numbers (and they are votes by KYM users, a meme-fan sample).
4. **Secondhand summaries:** some rows rest on search-engine summaries of articles I could not open (ThePrint memes 2025 "Waah Shampy", BuzzFeed TikTok 2026 list, Complex 2026 list, TikTok Year on TikTok 2026 via Tubefilter/PPC Land, Jensen Huang story, Bangladesh song, Ravi Kishan clubs, Samay Raina). They are marked READ but are weaker than KYM text I read in full. The Jensen Huang facts (affair report, resignation, "comeback") are unverified - treat as unsure.
5. **Not found / not read:** BBC's 2026 slang list (only via an ETV Bharat piece and a Slovak report), Hyperallergic "Best memes of 2026" (8 Dec 2026, page empty to my fetcher), NDTV "Desi memes that ruled 2025", Times of India "year Gen Z took centre stage" (6 Dec 2026), the full Mashable and Rolling Stone 2025 lists (paywall/redirect), Know Your Meme's 2026 ballot (needs login).
6. **Thin areas:** Bangladesh (almost nothing dated), Pakistan beyond cricket, Nepal beyond politics, Hinglish slang (e.g., "vasteguna huiya" from 2026 protests appeared in a search result but I did not verify its meaning), K-pop and anime fandom memes, Spanish/Portuguese memes that cross into English feeds.
7. **Older South Asian classics** (Sholay, Karan Arjun, Uri, Pushpa, Welcome, Munna Bhai, Jethalal, "Maaro mujhe maaro") are tagged INFERRED: they are common knowledge but I did not check their dates in this job.
8. **Conflicting dates:** Skrilla's "Doot Doot (6 7)" - late 2024 (Brandwatch, Lifehacker memes piece) vs February 2025 (Lifehacker slang piece); "Bhai kya kar raha hai tu" - KYM gives an impossible 2021 episode date; "Rasode mein kaun tha" - August 2020 (news) vs December 2020 (Wikipedia per search summary). I used the better-supported date and said so.
9. **Lifespan numbers** in 7b are patterns from about 40 dated examples, not a study; no academic study of meme lifespans after 2018 turned up in the news search.
10. Viral songs (Gut Genug, Bazooka, Jet2, Quiet on the creek) cannot be used as audio under our rules; I did not research licensing.

## 10. Source log
Accessed 9 Dec 2026 unless stated. KYM = Know Your Meme. Type: article / poll / entry / data / glossary.

| # | Link | Type | Creator | Date | What it showed | Used for | Tag |
|---|---|---|---|---|---|---|---|
| S1 | https://knowyourmeme.com/editorials/meme-review/meme-of-the-year-the-top-20-memes-of-2025 | poll result | KYM (Phillip Hamilton) | 17 Dec 2025 | top 20 memes of 2025 with vote shares; 6-7 won with 27.5% | 2025 rows | READ |
| S2 | https://knowyourmeme.com/editorials/meme-review/kym-review-the-top-slang-terms-of-2025 | article | KYM | 11 Dec 2025 | top slang 2025: TS PMO ICL, performative, clanker, chopped, aura farming, SYBAU, dead rose, Labubu Matcha Dubai Chocolate, 67 | slang, 2025 rows | READ |
| S3 | https://knowyourmeme.com/editorials/meme-review/the-know-your-meme-staffs-favorite-memes-of-2025 | article | KYM staff | 17 Dec 2025 | staff picks (Doakes, Pibble, Ashton Hall, boat kid, Horse Race Tests, Great Meme Reset...) | 2025 rows | READ |
| S4 | https://knowyourmeme.com/editorials/meme-review/kym-review-the-top-slang-terms-of-2024 | article | KYM | 9 Dec 2024 | top slang 2024: Hawk Tuah, demure, aura, freaky, brain rot/slop, unc, brat, huzz | slang, 2024 rows | READ |
| S5 | https://knowyourmeme.com/editorials/poll/see-the-winner-of-<month>-2024s-meme-of-the-month (Jan-Nov 2024) | poll results | KYM | monthly 2024 | winner each month with % | 2024 rows | READ |
| S6 | same pattern, 2025 (Jan-Nov) | poll results | KYM | monthly 2025 | winners: Squid Game "these games", cave divers, Bombardiro, Chicken Jockey, 100 men vs gorilla, job application, Coldplay CEO, clanker, 6-7 kid, Speed stream, Kirkification | 2025 rows | READ |
| S7 | https://knowyourmeme.com/editorials/poll/cast-your-vote-for-<month>-2026s-meme-of-the-month and .../see-the-winner-of-<month>-2026s-meme-of-the-month (Jan-Nov 2026) | polls + results | KYM | 27 Jan - 1 Dec 2026 | each month's nominees (intro text) and winner with % | 2026 rows | READ |
| S8 | https://knowyourmeme.com/editorials/poll/cast-your-vote-for-the-meme-of-2026 | poll | KYM (Zach Sweat) | 7 Dec 2026 | Meme of 2026 vote open until 15 Dec 2026 | refresh routine | READ |
| S9 | KYM entries via https://knowyourmeme.com/memes/<slug> (about 110 entries, e.g. jupiter-incident-2011, huss-huss-huss-in-this-town-everybody-goes-out-partying-except-me, pleccative-numbers, o-algo-keys, i-got-so-mad-trend-meme, robert-pattinson-casting-announcement-parodies-robert-pattinson-taking-jobs, world-war-mog, doorbell-chud-jason-thomas-nichols, 7x749, computa-make-x-into-y-computer-guy, ma-got-pranked-ybg-wallace, quiet-on-the-creek, you-the-birthday-you-da-birthday, skeleton-banging-shield, scientology-run-speedrun, jimothy-the-raccoon, du-bist-gut-genug, things-to-say, chile-memes, malfoid-female-draco-malfoy, scientists-reveal-the-hi, black-cat-clapping, la-peace, erling-haaland-running, hatsune-miku-world-cup-custody-battle, essie-world-cup-curse, chicago-bears-yuri-era, 365-buttons, punch-the-monkey-ichikawa-city-zoo, ahh-almost-almost, lucia-will-appreciate-this, we-got-x-before-gta-6, tralalero-tralala, brr-brr-patapim, pibble, ashton-halls-morning-routine, indonesian-boat-racing-kid, performative-male, chopped-slang, crashout-crash-out, glazing-slang, chat-is-this-real, fanum-tax, gyatt, mewing, unc-unc-status, huzz-slang, aura-farming, clanker, mogging, tuff-..., holy-airball, moye-moye-dzanum-by-teya-dora, bhai-kya-kar-raha-hai-tu, binod, pawri-ye-hamari-pawri-ho-rahi-hai, juice-pila-do-mosambi-ka, ee-sala-cup-namde-royal-challengers-bangalore-slogan) | entries | KYM editors | entry dates 2010-2026 | About + Origin with first-post dates | "what it is", dates | READ |
| S10 | https://www.complex.com/pop-culture/a/khal/best-viral-moments-2026 | article | Complex | 26 Jun 2026 | 10 viral moments of H1 2026 (Punch, Scientology runs, Kool-Aid pineapples, Conformity Gate, saxophones, "you the birthday") | 2026 rows | READ (via fetch summary) |
| S11 | https://www.buzzfeed.com/beccamonaghan/biggest-tiktok-trends-2026 | article | BuzzFeed | 4 Dec 2026 | 10 TikTok trends of 2026 (Haaland, 2016 nostalgia, Doobie Scoot Canoe, Scuba dance, Punch...) | 2026 rows | READ (via fetch summary) |
| S12 | https://www.mentalfloss.com/language/slang/top-gen-alpha-slang-2026 | article | Mental Floss (Eden Gordon) | 19 Sep 2026 | top 24 Gen Alpha slang by Google searches Jan-Aug 2026 | slang | READ (via fetch summary) |
| S13 | https://www.euronews.com/2026/09/28/from-chud-to-bop-most-searched-gen-alpha-slang-terms-of-2026-so-far-revealed | article | Euronews | 28 Sep 2026 | same data, top 10 | slang | READ |
| S14 | https://gabb.com/blog/teen-slang/ | glossary | Gabb (Jackie Baucom) | 19 Dec 2025, updated 23 Nov 2026 | 250+ terms with meanings; 2026 new terms (crine, I can't do Nathan, scuba, cortisol spike, fambushing) | slang | READ |
| S15 | https://www.etvbharat.com/en/lifestyle/decoding-2026-slang-yearender-2026-enn26120704708 | article | ETV Bharat | 7 Dec 2026 | Indian-English guide to 2026 slang (mogging, whimsy, crash out, cooked, lock in, kinda chic) | slang, India | READ |
| S16 | https://pipedot.org/72KB4 and https://pipedot.org/72BWQ (Lifehacker syndicated) | articles | Lifehacker (Stephen Johnson) | Dec 2025 / 5 Jan 2026 | memes of 2025 month by month; top 10 slang 2025 | 2025 rows, 6-7 dates | READ |
| S17 | https://www.brandwatch.com/email/192-how-trends-die/ | newsletter | Brandwatch | 5 Dec 2025 | stages of trend death; 6-7 mention data; audience-age difference | freshness | READ |
| S18 | https://thenightly.com.au/society/when-will-6-7-die-expert-predicts-when-the-gen-z-slang-term-will-no-longer-be-cool-c-20748293 | article | The Nightly (Dr Claire Madden quoted) | 24 Nov 2025, upd 5 Apr 2026 | saturation, adults, school bans kill slang | freshness | READ |
| S19 | https://www.esquireindia.co.in/entertainment/best-of-the-rest/the-memes-that-made-us-laugh-in-2025 | article | Esquire India | 29 Dec 2025 | 2025 memes incl. India-Pakistan meme war, Saiyaara, Jet2, 6-7 | India, 2025 rows | READ |
| S20 | https://www.hollywoodreporterindia.com/features/columns/the-best-desi-pop-culture-moments-of-2025-from-saiyaara-memes-to-zohran-mamdani | article | Hollywood Reporter India | 29 Dec 2025 | desi pop moments 2025 | India | READ |
| S21 | https://www.shethepeople.tv/laughter/viral-memes-2025-10613025 | article | SheThePeople | 6 Nov 2025 | Indian viral memes 2025 (Makhana board, Vishal Mega Mart, Ghibli) | India | READ |
| S22 | Google News RSS, `https://news.google.com/rss/search?q=<query>&hl=en-US&gl=US&ceid=US:en` (and en-IN) - 36 queries | headline lists | Google News | items dated Dec 2023 - 9 Dec 2026 | dated headlines (Lifehacker column titles, Pope 6-7, GTA 6, World Cup, India items) | dates, signals | SEEN (headlines) |
| S23 | Google Trends API (`trends.google.com/trends/api/explore` + `widgetdata/multiline`), 7 term sets | data | Google | pulled 9 Dec 2026 | weekly relative interest 2022-2026 | section 3, statuses | SEEN |
| S24 | https://trends.google.com/trending/rss?geo=IN | data | Google | 8 Dec 2026 | daily trending searches with traffic (football that day) | refresh routine | SEEN |
| S25 | https://www.tubefilter.com/2026/12/04/tiktok-just-revealed-the-songs-artists-and-videos-that-defined-its-platform-in-2026/ (and PPC Land, Korea Herald via search) | articles | Tubefilter etc. | 4-7 Dec 2026 | Year on TikTok 2026: "2026 is the New 2016" trend of the year; top song Ariana Grande; top artist CORTIS | 2026 rows | READ (search summary) |
| S26 | Irish Times (3 Nov 2026) https://www.irishtimes.com/culture/books/2026/11/03/mogging-collins-word-of-the-year-for-2026-has-roots-in-the-manosphere/ ; NYT headline "Oxford's 2026 Word of the Year Is 'Slopaganda'" (2 Dec 2026); Cambridge "human" (18 Nov 2026); Gabb for Dictionary.com "maxxing" | articles | various | Nov-Dec 2026 | Words of the Year 2026 | slang, short answer | READ |
| S27 | https://gulfnews.com/entertainment/bahrain-to-bollywood-how-arabic-rapper-flipperachi-went-viral-in-india-with-fa9la-from-bollywood-hit-dhurandhar-1.500383545 ; https://theprint.in/feature/indians-have-taken-on-the-dhurandhar-spy-trend-theyre-killing-it-one-meme-at-a-time/2807491 | articles | Gulf News, ThePrint | Dec 2025 | Dhurandhar FA9LA entry trend; police and athletes copied it | India | READ (search summary) |
| S28 | https://gulfnews.com/entertainment/bollywood/hum-chip-de-chuke-sanam-jensen-huang-and-alice-spark-bollywood-meme-fest-1.500745947 ; Indian Express headline 12 Nov 2026 | articles | Gulf News, Indian Express | 12-13 Nov 2026 | Bollywood AI edits of a tech scandal | India, 2026 | READ (search summary) |
| S29 | https://telanganatoday.com/shanaya-kapoor-laughs-off-viral-everybodys-from-the-village-trend ; https://www.deccanherald.com/trending-now/ooru-joins-the-shanaya-discourse-and-the-internet-has-plenty-to-say-4232641 | articles | Telangana Today, Deccan Herald | 19-27 Nov 2026 | "Everybody's from the village, Shanaya" | India | READ (search summary) |
| S30 | https://www.freepressjournal.in/viral/ravi-kishan-memes-go-global-football-clubs-juventus-borussia-dortmund-join-viral-trend-featuring-the-actor-politician ; Amar Ujala 4 Aug 2026 | articles | Free Press Journal, Amar Ujala | Aug 2026 | Ravi Kishan memes used by European clubs | India | READ (search summary) |
| S31 | https://www.onmanorama.com/news/india/2026/07/24/cjp-gen-z-protest-neet-leak-memes-subway-surfers-gta-rhiya-ahir.html ; https://foreignpolicy.com/2026/07/30/cockroach-janta-party-modi-social-media-gen-z-india-instagram/ | articles | Onmanorama, Foreign Policy | Jul 2026 | Cockroach Janta Party meme protests | India | READ (search summary) |
| S32 | https://respawn.outlookindia.com/gaming/gaming-news/pm-modis-gta-vi-post-sparks-debate-amid-record-game-sales ; IGN headline 19 Nov 2026 | articles | Outlook, IGN | Nov 2026 | PM's GTA post; GTA 6 out 19 Nov 2026 | India, 2026 | READ (search summary) |
| S33 | https://www.exchange4media.com/trends-watch-news/brands-jump-on-samay-rainas-still-alive-moment-153753.html | article | exchange4media | Apr 2026 | brands piling on within hours | India, signals | READ (search summary) |
| S34 | https://www.harpersbazaar.in/culture/story/what-is-the-first-in-my-bloodline-trend-taking-over-the-internet-1351921-2026-02-26 | article | Harper's Bazaar India | 26 Feb 2026 | "first in my bloodline" trend; brands joined | India, 2026 | READ (search summary) |
| S35 | https://kathmandupost.com/art-culture/2025/09/26/how-a-fictional-flag-fueled-real-life-revolution ; https://kathmandupost.com/national/2025/09/26/after-nepo-kids-nepalis-on-social-media-take-aim-at-party-jholeys ; Wikipedia "2025 Nepalese Gen Z protests" | articles | Kathmandu Post, Wikipedia | Sep 2025 | NepoKids, One Piece flag, PM resigned 9 Sep 2025 | Nepal | READ (search summary) |
| S36 | https://kathmandupost.com/art-culture/2026/11/21/why-a-viral-tiktok-about-baddies-has-struck-such-a-nerve-in-nepal ; https://kathmandupost.com/art-culture/2026/12/02/balen-s-childhood-photo-sends-social-media-into-a-meme-frenzy | articles | Kathmandu Post | 21 Nov, 2 Dec 2026 | Nepal 2026 memes | Nepal | READ (search summary) |
| S37 | https://www.thedailyjagran.com/lite/viral/baigan-meme-boy-aayein-triggers-meme-fest-on-internet-netizens-flood-social-media-with-hilarious-jokes-watch-viral-video-10109570 ; Hello India top memes 2023 | articles | Daily Jagran, Hello | 2023 | "Aayein... Baigan" | India | READ (search summary) |
| S38 | https://www.filmcompanion.in/interviews/yashraj-mukhate-creating-the-rasode-mein-kaun-tha-video-youtube-saath-nibhana-sathiya ; India TV | articles | Film Companion, India TV | Aug 2020 | Rasode mein kaun tha origin | India | READ (search summary) |
| S39 | https://knowyourmeme.com/memes/subcultures/hera-pheri-2000-film ; https://www.thestatesman.com/entertainment/bollywood/baburao-memes-reignite-laughter-as-paresh-rawal-steps-away-from-hera-pheri-3-1503435668.html | entry, article | KYM, The Statesman | 2025 | Baburao templates, 2025 revival | India | READ (search summary) |
| S40 | KYM moye-moye entry; Indian Express "What is 'moye moye'" (28 Nov 2023 headline) | entry, headline | KYM, Indian Express | 2023 | origin: Serbian song "Dzanum", Mar 2023 video | India | READ |
| S41 | Times of India headline "'Hum dispresan mein hain'" (19 Feb 2026); NDTV Sports "114 All Out" (16 Feb 2026); Moneycontrol Pakistan fan (8 Sep 2026) | headlines | TOI, NDTV, Moneycontrol | 2026 | cricket memes | cricket | SEEN (headlines) |
| S42 | https://euronews.com/culture/2026/07/17/vikings-trump-cards-and-baby-fans-the-10-biggest-viral-moments-of-the-world-cup-2026 ; ESPN "Viking row"; SI Messi nod (16 Jul 2026); Complex Paraguay fan (30 Jun 2026) | articles, headlines | various | Jun-Jul 2026 | World Cup 2026 memes | sports rows | READ (search summary) / SEEN (headlines) |
| S43 | BBC (18 Jan 2026) Africa tour; TOI (4 Jun 2026) "Champions" on World Cup album; Complex (23 Jun 2026); Tech Times (17 Nov 2026) GTA 6 stream; RADII (7 Dec 2026) China | headlines | various | 2026 | IShowSpeed 2026 | streamer rows | SEEN (headlines) |
| S44 | Tubefilter (1 Oct 2025) "1.1 million Twitch subs and a haircut from LeBron"; Forbes (6 Oct 2025) | headlines | Tubefilter, Forbes | Oct 2025 | Mafiathon 3 | streamer rows | SEEN (headlines) |
| S45 | NYT (18 Jul 2025) "What exactly is a Jet2 holiday"; Independent (1 Jan 2026) Jet2 meme in London fireworks | headlines | NYT, Independent | 2025-2026 | Jet2 meme rise and mainstreaming | 2025 rows, signals | SEEN (headlines) |
| S46 | NBC News (8 Apr 2025), Guardian (9 Apr 2025) chicken jockey chaos | headlines | NBC, Guardian | Apr 2025 | Chicken Jockey | 2025 rows | SEEN (headlines) |
| S47 | Fast Company (15 Oct 2025) "The memeification of Sora 2"; CNET (25 Mar 2026) "OpenAI's Slop Machine Sora Is Dead" | headlines | Fast Company, CNET | 2025-2026 | Sora 2 rise and end | AI rows | SEEN (headlines) |
| S48 | People/Newsweek (18 May 2026) Pope does 6-7; Yahoo (3 Mar 2026) "how 6-7 lost its grip"; AOL (5 Dec 2026) Matt Damon's daughter; GamingBolt (8 Dec 2026) GTA 6 avoided 6-7; USA Today (1 Dec 2026) "6-7 is two years old" | headlines | various | 2026 | death signals of 6-7 | freshness | SEEN (headlines) |
| S49 | BBC (7 Nov 2026) "Labubu sales are slumping"; FT (27 Oct 2026) Pop Mart sales fall | headlines | BBC, FT | Oct-Nov 2026 | Labubu decline | status | SEEN (headlines) |
| S50 | NPR (21 Aug 2026), Guardian (7 Oct 2026), Deadline (28 Aug 2026) Italian brainrot ownership fights; Insider Gaming (18 Mar 2026) Fortnite; Spin Master toys (26 Jan 2026) | headlines | various | 2026 | brainrot became IP and toys | status, IP rule | SEEN (headlines) |
| S51 | https://centraljersey.com/2026/08/12/bangladesh-song-ian-mcconnell-viral-trend/ ; USA Today (17 Jun 2026) | article | centraljersey.com | 12 Aug 2026 | "Bangladesh" joke song | 2026 row | READ (search summary) |
| S52 | Music Ally / MBW (1 Sep 2026): Katy Perry "The One That Got Away" TikTok Song of the Summer 2026 | headlines | Music Ally, MBW | Sep 2026 | 2016-era songs back | 2026 context | SEEN (headlines) |
| S53 | https://tribune.com.pk/story/2519273/desi-memes-that-dominated-2024-from-juice-pila-do-to-aha-tamatar ; Indian Express (28 Dec 2024) viral moments 2024 | article, headline | Express Tribune, Indian Express | Dec 2024 | desi memes 2024 | South Asia 2024 | READ (search summary) |
| S54 | Project files: `RULEBOOK.md` humour section; `07-humour-study-100-points.md`; user memory rules (no music, no named-IP parody, one voice, gags log) | project | this project | 2026 | our constraints | usage column, checklist | READ |
| S55 | https://theprint.in/feature/6-7-waah-shampy-waah-memes-2025/2815262 | article | ThePrint | Dec 2025 | 2025 memes incl. "Waah Shampy waah" (page blocked me; summary only) | India 2025 | READ (search summary, weak) |
