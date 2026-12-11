---
name: indiainlast24hr-news-carousel
description: Daily Indian news roundup carousel for @indiainlast24hr: people list, torn paper cover, slides, CTA prompts. Use when Moied pastes news headlines with links.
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

### Step 5. Script (when he says "script", "post script", "make the script")
The text he types onto the images. See SCRIPT below.

### Step 6. Caption (only when asked)
See Captions below.

If he says "whole process" after picking people, deliver cover, slides, CTA, script and caption in one reply.

Then he may ask fixes on any single slide. Fix only what he asks, return that slide only, full prompt.

If he asks a QUESTION about a slide (e.g. "are we using X as the main person?"), ANSWER ONLY. Do not regenerate the prompt unless he asks for it. He got angry when a whole prompt was dumped in reply to a yes or no question.

If he says a headline is the same story as a previous day's, point it out in the people list and ask whether to swap it.

If he asks who is more famous between two people, answer in two or three lines with a clear pick and why (national recognition, his audience).

## Universal prompt rules
- Every prompt is ONE continuous line inside a code block. No line breaks inside.
- Never use em dash or en dash anywhere in output (prompts, slide lines, captions). Use periods or commas. Only exception: the "SLIDE N — TITLE" lines in the SCRIPT format.
- Keep prompts short and clean, under 10k characters. No needless texture or palette essays.
- 1:1 square format always.
- End every prompt with "No text, no overlays." (cover: "No text, no overlays, no logos anywhere.")
- Serious composed natural expressions unless the story demands otherwise.
- Realistic, grounded, editorial. Never cartoonish, never money raining from the sky, never fantasy glow. Slides and CTA use the documentary press photo opener by default (see SLIDES); the cover keeps the torn paper collage style.
- Famous people: "Full Name exactly as shown in the reference image" plus short clothing description (e.g. Modi: white beard and white hair, rimless glasses, cream kurta with dark Nehru jacket). Do not invent faces.
- If he says the generator fails on references and he will only upload a reference for one person, write "ONLY ONE REFERENCE IMAGE IS PROVIDED AND IT IS FOR [NAME] ONLY. All other heroes are generated from their real public appearance." and describe the others by name, role and look, without "reference image" wording.
- Unknown or private people (victims, accused, soldiers, workers): NEVER a close-up invented face. Show them from behind, at a distance, faces turned away or covered. A news page cannot show fake faces as real people.
- If he wants a specific non-famous person (e.g. an arrested man) in the image, write "[Name] exactly as shown in the reference image" and tell him to upload a real published photo; if none exists, fall back to face turned away.
- If he sends a photo and asks "is this the guy?", you cannot identify people by face. Judge only from context (setting, clothes) whether it plausibly fits, and point him to the news article or police release photo.
- Match the real incident: time of day, place, setting. If a link can't be opened, say so in one line and don't invent details; ask for a screenshot.
- When he fixes the same thing twice, it becomes a permanent rule.

## COVER: locked torn paper style

Structure (always in this order):
1. Opener: "Photobashed editorial news collage shot on Canon EOS R5, 1:1 square format."
2. HEROES on the RIGHT and CENTER, BIG and DOMINANT, solid opaque, chest up, close together and overlapping, never small sideline figures. ALWAYS a dynamic STAGGERED arrangement at different heights and depths, never standing in a straight line: biggest hero FRONT RIGHT AND LOWER (closest to camera), second HIGHER UP behind his shoulder with head near the top edge, third at MIDDLE HEIGHT toward center, fourth LOWER toward center. Write the position labels in caps in the prompt:
   - 3 heroes: biggest ~45%, second ~35%, third ~30%, together ~65% of frame.
   - 4 heroes: ~42%, ~32%, ~28%, ~28%, together ~70%.
   - Make sure every face is FULLY VISIBLE. If one gets hidden, rewrite as a staggered side by side row with only shoulders overlapping, each in its own clear space, heads at similar height.
   - Indian tricolour ghosted at 10% opacity behind the biggest hero. Foreign leaders get their own flag ghosted behind them.
   - The highest placed hero's head reaches near the top edge.
   - Brand signatures: if he asks, a founder can get their company logo ghosted at ~20% behind them (e.g. Flipkart logo behind Sachin Bansal). Then the closing line becomes "No text, no overlays, no other logos anywhere except the [Brand] logo behind [Name]."
   - If the generator fails on one person's face: remove anything near the face (bandages, props), say "his face copied precisely from the reference photo with the same facial structure", describe key features, "face turned directly toward the camera, clearly lit and fully unobstructed with nothing overlapping his face", and tell him to upload one clear front facing photo.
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

then the prompt in a code block.

Title rules: short, just the person's name or the key point (e.g. "Rohit Sharma", "Delhi E-Rickshaw Fire", "Rupee Gains"). No numbers or dates in the title if they appear in the explanation. No hashtags or numbering.

Explanation: EXACTLY 10 words. Count them. Numbers count as one word each.

Two slide types. ALWAYS use the REALISTIC documentary style below by default (he said the cinematic "Photobashed editorial" slides all looked AI generated). Pick the lens that fits: 35mm for scenes, 70-200mm for people, 400mm for sports, underwater housing for underwater.

A) Famous person slide (story is directly about a famous person, or a famous linked person fits naturally):
"Real documentary press photograph shot on Canon EOS R5 with 70-200mm lens, 1:1 square format. [Name] exactly as shown in the reference image, [clothes], [natural expression], framed head to chest in the CENTER of the frame as the main subject, filling 60% of the frame. Behind him [real setting of the story with details that make the story obvious], natural daylight (or natural indoor lighting), natural true to life colors and skin tones, no glow, no dramatic effects, realistic news agency photo look like PTI or Reuters coverage, sharp focus, slight background softness. No text, no overlays."
- The famous subject ALWAYS goes in the CENTER, never off to the side.
- Not too extreme a close-up: head to chest (athletes waist up).
- Two leaders meeting or deal: "Close-up shot of A ... shaking hands with B ..., framed head to chest in the CENTER as the main subjects, clasped hands visible in the lower middle, filling 65% of the frame", both flags behind.
- Only put a famous person on a slide when it is truthful. Don't show a terror chief on a slide about someone else's arrest, don't show a jailed leader on an aid shipment story.
- The background must clearly tell the story. Business or funding story: the company's real logo as signage plus its app on screens (e.g. Navi HQ in Bengaluru with Navi logo on the wall); suggest he uploads the logo as a second reference if it comes out wrong.
- Fame or trending stories: tell it through a real press moment (a row of press photographers with long lenses pointed at him, camera flashes across the stands), NEVER gimmicks like phones showing Google pages. He called that "cheap". Aim for a premium sports magazine or Getty Images feel.

B) Scene slide (accidents, crimes, disasters, economy, unknown people):
"Real documentary press photograph shot on Canon EOS R5 with 35mm lens, 1:1 square format. [Specific real location, time of day, what happened, rescuers or police or officials, small real world details like plastic chairs, tin roofs, dusty compound], candid unposed moment, natural true to life colors, no glow, no dramatic effects, realistic news agency photo look like PTI or Reuters coverage, sharp focus, slight background softness. No text, no overlays."
- No invented close-up faces. People from behind or at distance, accused with faces covered.
- Economy stories: real places (BSE, RBI Mint Road building, trading floors, money changer counters, ports, factories, coffee warehouses, markets with UPI QR codes), never cartoon money.
- Don't repeat the same setting as a previous day's slide for a similar story; pick a different real location.

## CTA

"Real documentary photograph shot on Canon EOS R5 with 50mm lens, 1:1 square format. Close-up shot of a smartphone standing upright in the CENTER of the frame, leaning against [one object from the day's most dramatic story], phone occupying 55% of frame in sharp focus, screen facing directly toward camera displaying the reference Instagram profile image exactly as shown. Behind the phone in shallow depth of field bokeh, a single scene of [ONE element of that same story], natural daylight, natural true to life colors, no glow, no dramatic effects, realistic news photo look. No text, no overlays."
- ONLY ONE scene from ONE story. Never mix several stories in the CTA.
- Phone ALWAYS in the CENTER, a bit close up (about 55% of frame), ALWAYS standing upright, never lying flat.
- Never describe the Instagram interface. He feeds the profile screenshot as reference.

## SCRIPT (the text he types onto the images)

Plain text, NOT in code blocks, EXACTLY this format (this format uses the em dash after SLIDE N; that is the one allowed exception to the no dash rule because he set this format himself):

# TODAY'S HEADLINES

---

COVER

TODAY'S HEADLINES

---

SLIDE 1 — SHORT PUNCHY TITLE

HIS FULL HEADLINE IN CAPS, EXACTLY AS HE GAVE IT

City, State

---

(repeat for every slide, ending each with ---)

- Short title: 2 to 4 words in caps, punchy (e.g. VADODARA TERROR PLOT, ROHIT MI CAPTAIN, MANGALURU CASH SPILL).
- Headline: his own headline text, fix only typos or stray characters.
- Censor kill words: KILLED becomes K*LLED, KILLS becomes K*LLS.
- Location line: City, State (or City, Country for foreign; just "India" when national with no city).

## Captions (only if asked)
ONE caption in a code block, nothing else around it. A FULL caption: 3 paragraphs that cover EVERY headline in a short line or two each, with key numbers, names and places, flowing prose. Then the engagement question like "Which headline hit you the hardest? 👇", then around 8 specific relevant hashtags ending with #IndiaInLast24Hr.

## Example cover (reference quality)

Characters for reference: **Narendra Modi**, **Rahul Gandhi** and **Zakir Naik**.

```
Photobashed editorial news collage shot on Canon EOS R5, 1:1 square format. RIGHT AND CENTER HEROES, BIG AND DOMINANT, together filling 65% of the frame, three huge figures close together and overlapping each other, not small or pushed to the side. FRONT RIGHT: Narendra Modi exactly as shown in the reference image, white beard and white hair, rimless glasses, cream kurta with dark Nehru jacket, serious composed expression, solid opaque figure framed from chest up, the biggest hero occupying 45% of frame, his head reaching near the top edge, Indian tricolour flag ghosted at 10% opacity behind him. Overlapping just behind his right shoulder, Rahul Gandhi exactly as shown in the reference image, salt and pepper short beard, plain white t-shirt, intense serious expression, solid opaque figure framed from chest up, large and clearly visible occupying 35% of frame. Overlapping further left, Zakir Naik exactly as shown in the reference image, long grey beard, black skullcap, dark suit, cold composed expression, solid opaque figure framed from chest up, large and clearly visible occupying 30% of frame, darker moodier lighting on him. LEFT 35% AND BEHIND THE HEROES: large overlapping torn paper edged photo scenes on different depth planes, bleeding into one continuous seamless world. FRONT LEFT: packed Lok Sabha chamber during a historic vote, MPs on their feet, opposition benches protesting. OVERLAPPING UPPER LEFT: oil tanker near the Strait of Hormuz hit by a drone, fire and black smoke rising from its deck. OVERLAPPING LOWER LEFT: Mangaluru highway with 500 rupee notes flying through the air, motorists rushing to grab cash. DEEPER LAYER behind heroes: Air India and Singapore Airlines aircraft on a runway at sunset. DEEPEST BACK: busy Indian factory floor with workers and machinery. Ripped photo borders and torn paper edges where every scene overlaps. Cinematic editorial color grade across the whole image: rich deep contrast, warm golden highlights on skin and faces, cool teal shadows in the scenes, saturated but natural greens and reds, crisp sharp detail, unified grade so heroes and scenes feel like one world. Bottom 20% fades to deep solid black for title space. No text, no overlays, no logos anywhere.
```

## Example slide

**Slide 6. Rohit Sharma**
Rohit Sharma returns as Mumbai Indians captain, replacing Hardik Pandya.

```
Real documentary sports photograph shot on Canon EOS R5 with 400mm lens, 1:1 square format. Rohit Sharma exactly as shown in the reference image, in blue and gold Mumbai Indians jersey, proud confident captain expression, framed waist up in the CENTER of the frame as the main subject, filling 60% of the frame. Behind him a packed Wankhede Stadium in Mumbai under floodlights, sea of blue flags and cheering fans, natural stadium lighting, natural true to life colors and skin tones, no glow, no dramatic effects, realistic sports agency photo look like PTI or Reuters coverage, sharp focus, slight background softness. No text, no overlays.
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
- Cinematic "photobashed" slides that looked AI generated; slides now use the realistic documentary opener by default.
- Cover heroes standing in a straight line; always stagger them at different heights.
- CTA mixing several stories or with the phone off center; one scene only, phone centered and close.
- Dumping a whole prompt when he only asked a question.
- Gimmicky "cheap" storytelling (phones showing Google pages); use real press moments instead.
- Weak story cues on business slides (Navi funding slide had no Navi branding).
- Script in code boxes; the script is plain text in his exact format.
- Short, thin captions; captions cover every headline across 3 full paragraphs.
