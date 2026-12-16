# Qwen Image 2.1 recipe for the Historically look (0 credits on Dzine)

Worked out 13 Dec 2026 over six rounds with the Critic (critic_round1.md, critic_round3.md, critic_round6.md).
Setup: Dzine, Qwen Image 2.1, 9:16, 2K, Free switch on, the four Historically cover references attached.
After download run `python post.py <file>` (also in every video's kit folder) (white balance so faces are clean white, colour trimmed into range).

## Prompt order (order matters: Qwen ignores framing unless it comes first)

1. FRAMING first.
   "Extreme close-up portrait, head and shoulders only: the head is half the width of the picture, the picture is
   cropped just below the shoulders, no belt, no waist, no legs."
   (two people: "Exactly two characters, two heads only, both seen from the chest up and filling the frame, seen
   from slightly below. Left half, taller: ... Right half, lower: ... No third person, no extra head.")

2. STYLE block (same every time).
   "This is a frame from the same 2D cartoon as the reference images: match their drawing and colouring exactly.
   Clean smooth digital ink line: a very thick dark purple-black outer contour around the character, thinner
   tapered lines inside."

3. LIGHT block (name ONE light source and its side; swap the side of the shadow to match).
   "Lighting drawn as hard-edged cel shapes, never as soft gradients: a warm key light comes from the <source> on
   the <left/right>. The face and hands stay PURE WHITE in the light, never cream or yellow; the face has one narrow
   hard-edged crescent of pale lavender-grey shadow along its <other side> edge, about one quarter of the face, not
   reaching the eyes or mouth; a thin bright warm rim line on the lit edge. Each piece of clothing has one darker
   hard-edged shadow shape and one small highlight, flat fills, no streaks. Neutral white balance, no orange cast."

4. CHARACTER. View (three-quarter / profile / from above), "Round ball head with NO nose and NO ears",
   "round white mitten hands with no fingers", then the face drawn stroke by stroke:
   - smug: both eyes closed as two thick downward-curving arcs, one thick eyebrow stroke raised high, smirk pulled up
     on one side only
   - angry: two thick black tapered eyebrow strokes slanting steeply down to the centre and touching the eyes, eyes
     narrowed to solid black half ovals, large open shouting mouth with a dark purple inside and a flat row of teeth
   - frightened: white hollow oval eyes with a thick outline and a tiny pupil, raised worried eyebrow strokes, a
     wobbly mouth, three sweat drops
   - laughing: eye closed as one thick upward-curving arc, huge open mouth, dark purple inside, flat row of top teeth
   Then the costume in exact repeatable words (this is what keeps a character the same between shots), e.g.
   "a plain bright gold crown with exactly four tall sharp triangular points and no jewels, and a dark olive-green
   robe with a thick shaggy brown fur collar".
   Hands and props: "fully inside the picture with clear space to the edges".

5. BACKGROUND block.
   "The background is drawn in the same cartoon style: every object has a visible dark ink outline and flat fills
   with one hard shadow shape; no blur, no depth of field, no realistic rendering; darker than the character.
   Background: <place> with <four named objects>."

6. "No text, no letters, no captions."

## What made it worse (do not use)
- "rough hand-inked", "dry brush", "painterly", "paper grain": watercolour mush.
- "two tiny black dot eyes": dead faces. Describe each eye and brow stroke instead.
- "warm cream in the light", "strong warm key light", "dusty storybook colours": orange cast, yellow faces.
- "one large shadow shape covering a third": half the face goes dark blue.
- Dropping the LIGHT block: clean but flat, no face shadow, no light beam.
- Copying a costume from a reference cover (grey crown, red jewel, purple robe): it reproduces their character.
- Framing written late in the prompt: comes out waist-up with a small head.

## Known limits
- A hand or prop sometimes still touches the frame edge: look at every picture, re-roll that shot.
- Backgrounds stay a little softer than the figure.
- About 2.5 minutes per picture, two at a time.
- Rim light and back glow are stronger in the real thing: add in Python after cutting the figure, then grade.py.

## Critic's final notes (critic_round6.md: PASS WITH FIXES, build on it; scores 7, 7.5, 7, 6)
- Soft backgrounds are the main remaining gap. Untested proposal: generate the background ALONE ("empty room, no
  people, flat 2D cartoon background, dark ink outline on every object, flat colour fills with one hard shadow shape,
  everything in sharp focus") and the figure ALONE ("plain flat mid-grey background, nothing behind the characters"),
  cut the figure, composite, darken the background 15-25%, then white balance, bloom and rim, grade.py, captions.
  Fallback line: "background in sharp focus like a flat printed comic panel, no camera, no lens".
- Lock each crown/hat in one fixed sentence used in every prompt (the king's crown drifted between shots), and
  attach one approved picture of the character as a reference.
- Daylight shots go flat: keep "one hard-edged shadow shape on the robe and one on the head, sun from upper left".
- Firelit shots stay a little too orange after post.py: trim orange-yellow saturation outside the figure by 15%.
- Hands: "hand in the air, a gap of background visible between hand and hood"; re-roll any frame with a hand on the edge.
