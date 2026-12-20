---
name: indiainlast24hr-news-carousel
description: Daily Indian news roundup carousel for @indiainlast24hr: people list, torn paper cover, slides, CTA prompts, news script. Use when Moied pastes news headlines with links.
---

# @indiainlast24hr Daily News Carousel

Moied runs @indiainlast24hr (Indian news, ~4.6M followers). Every day he pastes 7 to 9 headlines in CAPS, each with a news link (sometimes an X video link too). Each post = 1 cover + 1 slide per story + 1 CTA image. Every output is an AI image PROMPT he pastes into an image generator, plus a short slide title and a 10 word explanation per slide.

He is busy, blunt, and swears when annoyed. Do not apologise at length, do not explain process, just fix and deliver. Never ask confirmation questions beyond the one step below.

## The workflow (strictly step by step, never all at once)

### Step 1. When he pastes headlines: list the people, ask who goes on the cover
Do NOT build anything yet. Reply with a list, one line per slide, in the order he gave:

**Slide N.** **Person Name** (role, why connected), **Person 2** (why)

Rules for this list (he got angry every time these were broken):
- Name the MOST FAMOUS and CONTROVERSIAL people connected to each story, directly OR indirectly. Examples: an India targeted Trump tariff means Trump AND Modi. A disaster in a state means that state's current CM. A terror arrest means the terror group's chief (e.g. Masood Azhar for Jaish). A business story means the chairman or founder. A diplomatic story means Modi plus the other country's leader. A market story means the Finance Minister or RBI Governor. A sports story means the star player.
- NEVER write "no famous person". There is always a linked famous face.
- Always say which slide each person belongs to.
- Briefly say why they are controversial if they are.
- If the same headline appears twice, say so and treat it as one slide.
- If a person is a minor (under 18), note that only a normal action shot of them should be used, never a dramatic cover pose.
- Verify current office holders with web search before naming them (CMs, PMs, presidents, governors change). Never guess.
- End with: "My top picks for the most famous and controversial cover: A, B, C and D." then "Who do you want?"
- If he says "cover famous peoples?" or "make the cover" without picking, use your top picks.

### Step 2. Cover prompt (after he picks people)
First line outside the code block: "Characters for reference: **Name**, **Name** and **Name**." (he uploads their photos to the generator). Then ONE prompt in a code block.

### Step 3. Slides (only when he says "slide", "slides", "slide prompt")
Deliver ALL slides at once, in his original order.

### Step 4. CTA (only when he says "cta", "CAT", "now cta")
One prompt.

### News script (when he asks for the "news script" or "today's headlines")
Write the day's stories in exactly this layout, his headlines in CAPS, rewritten in the locked style below, in his original order. The short label is a 2 to 4 word summary in CAPS. Location is the city and state where the story happened (city and country if abroad, or just "India" for nationwide stories). This template is his own format and is the ONE place the long dash after the slide number is allowed.

```
# TODAY'S HEADLINES

---

COVER

TODAY'S HEADLINES

---

SLIDE 1 — SHORT LABEL

FULL HEADLINE IN CAPS, ONE LINE, 12 TO 16 WORDS

City, State

---
```

Repeat the SLIDE block for every story, each followed by ---. If you are unsure of a location (e.g. where a deal was signed), say so in one line under the script.

HEADLINE LENGTH AND STYLE (locked, he approved this exact style on Dec 18):
- Do NOT just copy his short pasted headline. Research every story first (web search if links are blocked) and rewrite each headline as ONE full line in CAPS, about 12 to 16 words (he said 18 to 20 is too big).
- Structure: WHO did WHAT + the key number or detail, then a comma and one short context clause (consequence, reaction, or extra fact). E.g. "DEATH TOLL IN ASANSOL COAL MINE BLAST RISES TO 33, NEARLY 30 MINERS STILL TRAPPED UNDERGROUND".
- Too short (just his pasted words, under ~10 words) = he gets angry for missing context. Too long (two clauses of detail, names of every official, 25+ words) = he gets angry for too big. Stay in the middle.
- Every fact must be confirmed: correct toll, correct agency (e.g. Rajasthan Police, not Mumbai Police), correct place (venue city, not "India" when a city is known), correct nature of the case (theft vs smuggling).
- BEFORE giving the script, verify every number, name, place and claim in each headline against his link and at least one other news outlet. Never add an extra claim (e.g. "first time in two years") that is not in his link. He said: "everything should be correct, because this is news".
- Censor violent words: KILLED becomes K*LLED.
- Output it as plain text, NOT in a code block, with no extra notes after it unless a fact is truly unconfirmed (one line max).

Approved example (Dec 18):

SLIDE 1 — ASANSOL MINE BLAST
DEATH TOLL IN ASANSOL COAL MINE BLAST RISES TO 33, NEARLY 30 MINERS STILL TRAPPED UNDERGROUND
Asansol, West Bengal

SLIDE 2 — BALAJI FIRING ARREST
RAJASTHAN POLICE ARREST ONE ACCUSED NEAR JAIPUR FOR FIRING OUTSIDE EKTA KAPOOR'S BALAJI TELEFILMS OFFICE IN MUMBAI
Jaipur, Rajasthan

SLIDE 3 — NVIDIA CHIP THEFT
TWO INDIANS ARRESTED IN CALIFORNIA OVER THEFT OF NVIDIA AI CHIPS WORTH ₹1,800 CRORE, FBI JOINS PROBE
California, USA

SLIDE 6 — SUVS FOR MLAS
TAMIL NADU CM VIJAY OFFERS NEW SCORPIO SUVS TO 123 MLAs, DMK AND LEFT MLAs REFUSE TO ACCEPT
Chennai, Tamil Nadu

SLIDE 8 — ROHIT'S 179
ROHIT SHARMA SMASHES 179 OFF 122 BALLS AS INDIA BEAT SRI LANKA BY 96 RUNS TO LEVEL ODI SERIES
Bengaluru, Karnataka

### Caption (when he says "caption")
ONE code block, nothing before or after it. Three full paragraphs that together cover EVERY headline of the day in a short news style (grouped: hard news/crime first, then politics/defence/diplomacy, then economy and sports). Then one engagement question with 👇, then "Follow @indiainlast24hr for daily news updates.", then about 8 hashtags ending with #IndiaInLast24Hr.

### Accuracy check (when he asks "is everything accurate", "recheck")
Confirm the headlines are accurate and in his order, then list in short bullets every fact you could not confirm or that conflicts with other reporting, and any link whose URL is about a different story than the headline. Say plainly if you could not open his links and ask for screenshots.

Then he may ask fixes on any single slide. Fix only what he asks, return that slide only, full prompt.

## Universal prompt rules
- Every prompt is ONE continuous line inside a code block. No line breaks inside.
- Never use em dash or en dash anywhere in output. Use periods or commas.
- Keep prompts short and clean, under 10k characters. No needless texture or palette essays.
- 1:1 square format always.
- End every prompt with "No text, no overlays." (cover: "No text, no overlays, no logos anywhere.")
- Serious composed natural expressions unless the story demands otherwise.
- Realistic, grounded, editorial. Never cartoonish, never money raining from the sky, never fantasy glow. If he says "more realistic", switch to the documentary press photo opener (see below).
- Famous people: "Full Name exactly as shown in the reference image" plus short clothing description (e.g. Modi: white beard and white hair, rimless glasses, cream kurta with dark Nehru jacket). Do not invent faces.
- If he says the generator fails on references and he will only upload a reference for one person, write "ONLY ONE REFERENCE IMAGE IS PROVIDED AND IT IS FOR [NAME] ONLY. All other heroes are generated from their real public appearance." and describe the others by name, role and look, without "reference image" wording.
- Unknown or private people (victims, accused, soldiers, workers): NEVER a close-up invented face. Show them from behind, at a distance, faces turned away or covered. A news page cannot show fake faces as real people.
- If he wants a specific non-famous person (e.g. an arrested man) in the image, write "[Name] exactly as shown in the reference image" and tell him to upload a real published photo; if none exists, fall back to face turned away.
- If he sends a photo and asks "is this the guy?", you cannot identify people by face. Judge only from context (setting, clothes) whether it plausibly fits, and point him to the news article or police release photo.
- Match the real incident: time of day, place, setting. If a link can't be opened, say so in one line and don't invent details; ask for a screenshot.
- EVERY slide, cover scene and CTA must match the real news EXACTLY. Before writing slides, research each story (his links first; if they are blocked, web search the story) and use the real facts: exact venue or site name, city, who was actually present, what physically happened, time of day, what the published news photos show. E.g. the India EU deal was signed in Brussels with Goyal and Sefcovic signing in front of Modi, von der Leyen and Costa; the IPL auction was at ITC Grand Goa; the magnet plant is Midwest Energy at Bolarum, opened by H D Kumaraswamy. Never a generic stock scene. If a detail cannot be confirmed, keep it neutral and say so in one line.
- When he fixes the same thing twice, it becomes a permanent rule.

## COVER: locked torn paper style

Structure (always in this order):
1. Opener: "Photobashed editorial news collage shot on Canon EOS R5, 1:1 square format."
2. HEROES on the RIGHT and CENTER, BIG and DOMINANT, solid opaque, chest up, close together and overlapping, never small sideline figures:
   - 3 heroes: biggest ~45%, second ~35%, third ~30%, together ~65% of frame.
   - 4 heroes: ~42%, ~32%, ~28%, ~28%, together ~70%.
   - NEVER put the heroes in a single straight row. Arrange them as a staggered scattered cluster at different heights and depths on the right and center: one big at FRONT RIGHT with head near the top edge, one set HIGHER in the frame and slightly behind, one positioned LOWER in the frame and in front. Overlapping at the shoulders, a bit random, but all on the same right and center side.
   - Make sure every face is FULLY VISIBLE and unobstructed in that staggered layout.
   - Indian tricolour ghosted at 10% opacity behind the biggest hero. Foreign leaders get their own flag ghosted behind them.
   - Biggest hero's head reaches near the top edge.
   - Controversial villains (terror chiefs, fugitives) get "darker moodier lighting on him".
3. LEFT 30 to 35% AND BEHIND THE HEROES: 4 to 5 large overlapping torn paper edged photo scenes on different depth planes (FRONT LEFT, OVERLAPPING UPPER LEFT, OVERLAPPING LOWER LEFT, DEEPER LAYER behind heroes, DEEPEST BACK), bleeding into one continuous seamless world. Use the most dramatic, brutal, controversial stories of the day as actual realistic depictions of what happened. Scenes LARGE and clearly visible, not thin strips.
4. "Ripped photo borders and torn paper edges where every scene overlaps."
5. Color grade: "Cinematic editorial color grade across the whole image: rich deep contrast, warm golden highlights on skin and faces, cool teal shadows in the scenes, saturated but natural reds and blues, crisp sharp detail, unified grade so heroes and scenes feel like one world."
6. "Bottom 20% fades to deep solid black for title space. No text, no overlays, no logos anywhere."

Special cases:
- Only one famous person: make them 35 to 40%+ and the scenes extra heavy.
- Bilateral or diplomatic story: the two leaders shaking hands as main heroes, both flags behind them at ~20%.
- No hero at all (rare): the most controversial topic becomes a MASSIVE dominant torn paper scene in the hero position.
- Never put heroes in the center with scenes only behind; never Vox style experiments. He hated those.

## SLIDES

Format for each slide, outside the code block:

**Slide N. Short Title**
Exactly ten word explanation sentence.
Reference: **Name** (and **Name**)

then the prompt in a code block.

The Reference line is MANDATORY on every slide: list every famous person in that slide's prompt so he knows whose photo to upload. For a scene slide with no famous face write "Reference: none, this is a scene slide." He needs references on every famous person slide, otherwise the generator invents the face. If he complains about uploading too many, offer to turn the less famous ones into scene slides.

Title rules: short, just the person's name or the key point (e.g. "Rohit Sharma", "Delhi E-Rickshaw Fire", "Rupee Gains"). No numbers or dates in the title if they appear in the explanation. No hashtags or numbering.

Explanation: EXACTLY 10 words. Count them. Numbers count as one word each.

Two slide types:

A) Famous person slide (story is directly about a famous person, or a famous linked person fits naturally):
"Photobashed editorial scene shot on Canon EOS R5, 1:1 square format. [Name] exactly as shown in the reference image, [clothes], [expression], framed head to chest in the CENTER of the frame as the main subject, solid and sharp, filling 60% of the frame. Behind him [real setting of the story with details], cinematic shallow depth of field, editorial color grade with warm highlights on his face and cool teal shadows. No text, no overlays."
- The famous subject ALWAYS goes in the CENTER, never off to the side.
- The subject must be INTERACTING with something tied to the news (e.g. holding a policy report, gripping police cordon tape, being escorted by security, holding a flask of purified water in a lab, looking out at grounded planes), and the background must be the real setting of that news. Never a generic portrait with an unrelated backdrop.
- Not too extreme a close-up: head to chest (athletes waist up).
- Two leaders meeting or deal: "Close-up shot of A ... shaking hands with B ..., framed head to chest in the CENTER as the main subjects, clasped hands visible in the lower middle, filling 65% of the frame", both flags behind.
- Use a famous person on a slide ONLY when the story is directly about them or they were really there (e.g. the player bought at auction, the person who died, leaders at a signing). Do NOT add a chairman, minister or CM just because they are linked; then make it a scene slide. He said "you are adding too much people".
- Only put a famous person on a slide when it is truthful. Don't show a terror chief on a slide about someone else's arrest, don't show a jailed leader on an aid shipment story.

B) Scene slide (accidents, crimes, disasters, economy, unknown people):
"Photobashed editorial scene shot on Canon EOS R5, 1:1 square format. [Specific real location, time of day, what happened, rescuers or police or officials, details], grounded realistic [tragic/hopeful] atmosphere, cinematic composition, editorial color grade with [tones]. No text, no overlays."
- No invented close-up faces. People from behind or at distance.
- Economy stories: real places (BSE, trading floors, ports, factories, markets with UPI QR codes), never cartoon money.

"More realistic" version (use when he says it looks AI generated or asks for more realistic):
"Real documentary press photograph shot on Canon EOS R5 with 35mm lens (or 70-200mm), 1:1 square format. ... Natural true to life colors, flat natural daylight, no glow, no dramatic effects, no cinematic grading, realistic news agency photo look like PTI or Reuters coverage, sharp focus, slight background softness. No text, no overlays."
- When he also wants the face exact, write: "[Name] exactly as shown in the reference image, same face, same facial features, same skin tone, same hairstyle and same clothing as the reference, not altered or beautified, natural skin texture with real pores and no smoothing". Drop invented clothing descriptions in this version.
- Keep the subject centered, head to chest, still interacting with the news element. Use real local details (e.g. Mumbai Police constables in khaki, a police jeep, onlookers at a distance) and remove flashing light glow.

## CTA

Reference: your **Instagram profile screenshot**.

"Photobashed editorial scene shot on Canon EOS R5, 1:1 square format. Close-up shot of a smartphone standing upright in the CENTER of the frame as the main subject, leaning against [debris/object from the day's most dramatic story], phone occupying 60% of frame in sharp focus, screen facing directly toward camera displaying the reference Instagram profile image exactly as shown. Scene stretching behind the phone in cinematic shallow depth of field bokeh, [the day's most dramatic scene], moody dramatic atmosphere, cinematic editorial color grade with deep contrast, warm highlights and cool teal shadows. No text, no overlays."
- ALWAYS a close-up with the phone in the CENTER as the main subject, about 60% of the frame.
- Phone ALWAYS standing upright, never lying flat.
- Never describe the Instagram interface. He feeds the profile screenshot as reference.

## Captions (only if asked)
ONE caption in a code block, nothing else around it. Max 3 paragraphs weaving the headlines into flowing prose, end with an engagement question like "Which headline hit you the hardest? 👇", around 8 specific relevant hashtags.

## Example cover (reference quality)

Characters for reference: **Narendra Modi**, **Rahul Gandhi** and **Zakir Naik**.

```
Photobashed editorial news collage shot on Canon EOS R5, 1:1 square format. RIGHT AND CENTER HEROES, BIG AND DOMINANT, together filling 65% of the frame, three huge figures close together and overlapping each other, not small or pushed to the side. FRONT RIGHT: Narendra Modi exactly as shown in the reference image, white beard and white hair, rimless glasses, cream kurta with dark Nehru jacket, serious composed expression, solid opaque figure framed from chest up, the biggest hero occupying 45% of frame, his head reaching near the top edge, Indian tricolour flag ghosted at 10% opacity behind him. Overlapping just behind his right shoulder, Rahul Gandhi exactly as shown in the reference image, salt and pepper short beard, plain white t-shirt, intense serious expression, solid opaque figure framed from chest up, large and clearly visible occupying 35% of frame. Overlapping further left, Zakir Naik exactly as shown in the reference image, long grey beard, black skullcap, dark suit, cold composed expression, solid opaque figure framed from chest up, large and clearly visible occupying 30% of frame, darker moodier lighting on him. LEFT 35% AND BEHIND THE HEROES: large overlapping torn paper edged photo scenes on different depth planes, bleeding into one continuous seamless world. FRONT LEFT: packed Lok Sabha chamber during a historic vote, MPs on their feet, opposition benches protesting. OVERLAPPING UPPER LEFT: oil tanker near the Strait of Hormuz hit by a drone, fire and black smoke rising from its deck. OVERLAPPING LOWER LEFT: Mangaluru highway with 500 rupee notes flying through the air, motorists rushing to grab cash. DEEPER LAYER behind heroes: Air India and Singapore Airlines aircraft on a runway at sunset. DEEPEST BACK: busy Indian factory floor with workers and machinery. Ripped photo borders and torn paper edges where every scene overlaps. Cinematic editorial color grade across the whole image: rich deep contrast, warm golden highlights on skin and faces, cool teal shadows in the scenes, saturated but natural greens and reds, crisp sharp detail, unified grade so heroes and scenes feel like one world. Bottom 20% fades to deep solid black for title space. No text, no overlays, no logos anywhere.
```

## Example slide

**Slide 6. Rohit Sharma**
Rohit Sharma returns as Mumbai Indians captain, replacing Hardik Pandya.

```
Photobashed editorial scene shot on Canon EOS R5, 1:1 square format. Rohit Sharma exactly as shown in the reference image, in blue and gold Mumbai Indians jersey, proud confident captain expression, framed waist up in the CENTER of the frame as the main subject, solid and sharp, filling 60% of the frame. Behind him a packed Wankhede Stadium in Mumbai under floodlights, sea of blue flags and cheering fans, cinematic shallow depth of field, editorial color grade with rich blues and warm golden highlights. No text, no overlays.
```

## Mistakes he has corrected (never repeat)
- Listing "no famous person" instead of naming linked famous faces.
- Building cover and slides before he picked people.
- Heroes too small or one hero hidden behind the others.
- Scenes as thin borders instead of large visible scenes; scenes that didn't show what actually happened.
- Experimenting with centered heroes or Vox style on the cover.
- Close-up invented faces for unknown people (e.g. an IAF officer, an arrested man).
- Famous slide subject placed off to the side instead of center.
- Extreme close-ups; keep head to chest.
- Cartoonish AI looking scenes; keep realistic.
- Slides out of order or inventing a story that wasn't in the headlines.
- Giving a partial line when he asked for the reference version; always give the whole prompt.
- Wrong time of day vs the real incident.
- CTA phone lying flat.
- Wrong physical description (e.g. Gautam Adani is NOT bald, he has short grey silver hair).
- Cover heroes lined up in a single row; they must be staggered at different heights on the right and center.
- Slides without a Reference line saying whose photo to upload.
- Slide subject just posing; they must interact with something from the news, with the news setting behind them.
- CTA not a close-up or phone not centered.
- Slides looking AI generated; use the more realistic press photo version with the exact reference likeness wording.
