# Motion measurements: how the five reference Shorts actually move

Two kinds of measurement.

1. **Every frame of all five Shorts** (60 frames per second, about 25,400 frames), comparing each frame with the one before: `work/energy.py`.
2. **22 chosen moves looked at frame by frame**: `work/move_*.jpg` (17 strips at 30 frames per second over 1.2 s, 5 strips at 15 per second over 2.4 s), made by `work/strips.py`.

K = Kings and poison, P = Pope, U = USA borders, S = Suiyang, G = Paraguay. Times are seconds in the video. One frame = 1/60 s = 17 ms.

---

## 1. Whole-video numbers

| | K | P | U | S | G |
|---|---|---|---|---|---|
| Frames identical to the one before | 10% | 21% | 20% | 9% | 15% |
| Share of the video that is fully still (stretches over 0.1 s) | 8% | 20% | 17% | 9% | 12% |
| Typical still stretch | 0.27 s | 0.48 s | 0.57 s | 0.42 s | 0.95 s |
| Longest still stretch | 1.2 s | 2.2 s | 4.2 s | 1.2 s | 2.1 s |
| New drawing on every frame while moving | 99% | 99% | 98% | 99.7% | 98.5% |
| Part of the picture changing in a moving frame | 6.7% | 5.7% | 3.9% | 5.8% | 6.3% |

What this says:

- **The videos are 60 frames per second and move on every frame.** There is no "on twos" stepping. Slides, zooms and settles are smooth.
- **Something is moving 80 to 91% of the time.** Mostly it is the slow camera push plus small loops (a flag, a hand, a mouth), not big actions.
- **Full stillness is rare and short**: about half a second at a time. P and U have more because chat screens and maps hold still. The 4.2 s stillness in U is a map held while the narrator explains.
- **Only about 6% of the picture changes per frame.** Movement is small and local: one thing moves at a time.

## 2. The main finding: poses are swapped, not travelled

In 14 of the 22 moves the character goes from one pose to the next **in a single frame**. There are no in-between drawings of an arm travelling from A to B. What makes it feel alive is what happens just before and just after the swap.

| Move | Before the swap | The swap | After the swap |
|---|---|---|---|
| S soldier droops (2.2) | sword tips back for 0.10 s | 1 frame, with a camera jump | head bobs up then down, 0.13 s; stomach lines fade in over 0.2 s |
| G López rips his coat (23.7) | whole figure shrinks and ducks for 0.13 s | up into the new pose in 0.07 s | arrives too big, settles in 0.10 s |
| G López points at the map (16.8) | sinks slowly for 0.30 s | 1 frame | arm overshoots a little, 0.1 s |
| P sly look (31.6) | none | 1 frame | head keeps tilting for 0.13 s; light dims over 0.3 s |
| K king poisoned (10.1) | none | 1 frame (pose and colour together) | eyes and blood keep changing for 0.6 s |
| K taster chokes (28.4) | none | 1 frame | held 0.17 s, then he slides out |
| P hat goes on (1.2) | hat held high, tiny bob | on a cut | arms fly up over 0.15 s |
| U Uncle Sam's face falls (1.27) | sign drops for 0.2 s | 1 frame, as the sign lands | hold |
| G arm thrown forward (0.13) | none (first frames of the video) | 0.07 s, 4 frames | hold with slow push |
| K spotlight on the taster (20.9) | camera rises 0.6 s in the dark | 1 frame, lights on | hold |

**The pattern: (short wind-up) → swap in 1 to 4 frames → settle of about 0.10 to 0.15 s.** The wind-up is used on about half the swaps, for the bigger moments. The settle is on nearly all of them.

- Wind-up: 0.10 to 0.13 s for a normal beat, up to 0.30 s for a big one. The figure moves **opposite** to where it is about to go (down before up, back before forward) or shrinks slightly.
- Settle: the new pose arrives slightly too far (too big, too high, too tilted) and eases back in 6 to 9 frames.
- The swap lands **on the stressed word**: "KILLED" (K 10.13), "WEIRD" (U 1.27), "MASSIVE" (G 23.63 to 23.73), "STARVE" (S 2.23 to 2.43).

## 3. Entrances

| What comes in | How | Time | Example |
|---|---|---|---|
| A character appearing in place | starts squashed flat, stretches up too tall, settles | 0.13 s (8 frames) | U Uncle Sam on the map 19.67; P bishop 21.40 |
| A character rising from behind something | slides up, goes a little too high, settles | 0.13 s | K family members 56.07, 56.33, 57.20 |
| A character sliding in from the side | hand or prop first, body after; slows to a stop | 0.6 to 1.0 s | P hero with books 11.4 to 12.5 |
| A hand or pointer from an edge | slides in, slows to a stop | 0.20 s | U pointer 7.10 to 7.30 |
| Heads from the edges, one after another | each grows from small and slides in | 0.3 to 0.4 s each, 0.4 to 0.6 s apart | S 62.2 to 64.3 |
| An object dropping from the top | falls fast with blur, lands, tiny bounce | 0.20 s | K 10-ton weight 61.67 to 61.87; U sign 1.07 to 1.27 |
| Arrows falling as a group | steady fall, turning upright, slight slow-down at the end | 0.55 s | G war arrows 37.13 to 37.67 |
| A panel or box | grows from a point while turning, goes too big, settles | 0.30 s grow + 0.13 s settle | S reaction box 6.70 to 7.13 |
| A face inside the box | pops up from small | 0.10 s | S 7.07 to 7.17 |
| Big word ("NO!", "SIMULTANEOUSLY!") | scales up from small, 1 or 2 frames too big, settles; tilted 10 to 20 degrees | 0.07 to 0.10 s | G 54.53; G 37.20 |
| Game label ("MISSION PASSED") | fades in | 0.15 s | P 1.87 |
| Tag with a number | pops with the pose swap it belongs to | same frame | P cap and "$$$$$" 22.47 |
| Arrows drawn on a map | grow from their start point, one after another | 0.20 s each, 0.07 s apart | G 17.67 to 17.87 |
| Colour filling a country | spreads or fades in | 0.35 s | G 16.87 to 17.2 |
| Counter tick | number changes in 1 frame with a short glow | glow 0.2 s | P 11.4, 23.07 |

Rules read off this table: small things arrive in about 0.1 s; body-sized things in 0.13 to 0.2 s; things that travel a long way in 0.5 to 1.0 s. Almost every entrance **overshoots and settles**. Entrances in a list are spaced by the words, not by a fixed delay.

## 4. Exits

| What leaves | How | Time |
|---|---|---|
| K taster sinks out (28.6 to 29.1) | starts slowly, speeds up; arm is the last thing to go | 0.5 s |
| K bowl after he has gone (29.13) | wobbles | 0.2 s |
| S arrow and "x 30 000" label (6.5 to 6.7) | fades | 0.2 s |
| S general's hand in the foreground (6.5 to 6.9) | slides off | 0.4 s |
| Caption line | cut, no fade | 1 frame |

Exits **start slowly and speed up** (the opposite of entrances) and are a little longer than entrances. Something left behind reacts (the bowl).

## 5. Fast actions

- Sword swing down: 0.10 s (6 frames), S 48.73 to 48.83.
- Arm thrown forward: 0.07 s (4 frames), G 0.13 to 0.20.
- Weight drop: 0.20 s.
- Muzzle flash: 2 to 4 frames, G 54.83.
- Colour change to red silhouette: 0.10 s in three steps, then the silhouette is held almost still for more than 0.8 s, S 48.87 to 49.8.

Fast actions are 4 to 12 frames. After each there is a **hold at least four times longer than the action**.

## 6. Idle life (what moves when nothing happens)

- Slow camera push or pull, about 4% of scale per second (Director's measurement).
- One small loop per figure: a hand waving at about 3 to 4 waves per second (P 21.1), a beard being twirled (U 0.6), a sword trembling (S 1.6), a drinking arm bobbing (K 9.6).
- Flags wave and glows pulse in the background.
- Mouths: a speaking or laughing character changes mouth shape every 4 to 8 frames (0.07 to 0.13 s), with a small head or body bob (K maid 61.2; G López 15.6 to 17.9).
- **Blinks: none seen in 22 strips.** Eyes change only with a pose swap. (A small sample; a blink lasts about 0.1 s and could have been missed.)
- No breathing motion on bodies was seen.

## 7. Camera moves and transitions

- **Punch-in on a cut**: the new shot starts about 1.5 times too close and pulls back to its framing in 0.3 s, slowing to a stop (K 4.70 to 5.00). Used on hard turns.
- **Rise**: camera travels up a figure for 0.6 s before a reveal (K 20.3 to 20.9).
- **Quick push** on a beat: 0.2 s (U 1.13 to 1.30, with the sign landing).
- **Pan after a cut**: 0.5 s, slowing to a stop (S 62.0 to 62.5).
- **Spin transition**: 0.30 s (18 frames) of circular blur; the old picture dissolves into the new one in the middle of the spin; the first word of the new shot grows during the last 4 frames (G 54.33 to 54.63).
- **Whip transition**: about 0.07 s (4 frames) of blur (P 21.0).
- **Sunburst**: background rays turn slowly behind a held pose (P 1.2 to 1.8).

## 8. Caption words (noted for the Editor)

Each new word pops in over about 0.1 s: it appears small, jumps to about 130% size for one or two frames, then sits at 100% with the earlier words of the line. Lines clear with a cut. Stress words are red or stay enlarged.

## 9. What this means for our Choreographer

1. Build motion from **held poses**. Do not animate limbs travelling between poses.
2. Give each pose change a wind-up (when it is a big beat), a 1-to-4-frame swap, and an overshoot settle of 0.10 to 0.15 s.
3. Render at 60 frames per second with smooth easing on everything that slides, scales or fades.
4. Keep the frame alive between changes with a slow camera move and one small loop per figure; allow full stillness only in half-second pieces or for a deadpan.
5. One thing moves at a time; about 6% of the picture.
6. Entrances overshoot and slow to a stop; exits start slow and speed up.
7. Every change is placed on a word.

This overturns an older habit in this project (arms swinging on arcs through in-between frames). The reference does not do that; it swaps poses and uses wind-up and settle to sell them.

## 10. How close to the word does the picture land?

For 17 changes, the frame of the change was compared with the start of the word in YouTube's own word timings (`video.en.json3`). Those timings are automatic and can themselves be off by 0.1 to 0.2 s, so read this as a range, not an exact figure.

| Change | Word | Picture minus word |
|---|---|---|
| K poison colour | killed | +0.05 s |
| K weapons enter | everyone | −0.01 s |
| K spotlight | employ | −0.14 s |
| K weight drops | (go) down | −0.25 s |
| K family member | big | +0.15 s |
| K family member | families | +0.17 s |
| U face falls | weird | +0.03 s |
| U pointer enters | except | +0.02 s |
| S droop | starve | −0.17 s |
| S reaction box starts | oh | −0.26 s |
| S silhouette | killed | +0.15 s |
| G coat rip | massive | +0.23 s |
| G "NO!" | no | +0.03 s |
| G big word | simultaneously | −0.10 s |
| G points | invade | −0.30 s |
| P sly look | aim | −0.29 s |
| P bishop appears | accepts | +0.20 s |

- Middle value: +0.02 s. Range: −0.30 to +0.23 s. 9 of 17 are within 0.15 s of the word's start.
- The early ones (−0.25 to −0.30 s) are things that take time to arrive (a falling weight, a growing box) or are the **start of the phrase** rather than the word itself ("let's invade", "and then aim"): the move starts early so that it **lands** on the word.
- The late ones (+0.15 to +0.23 s) land inside the word, on its stressed syllable ("MAS-sive", "FAM-ilies").
- Rule: time the **landing** (the first frame of the new pose, or the moment a falling thing hits) to the stressed syllable of the word, within about 0.1 s. Start wind-ups and travel before the word so they finish on it. Never land more than 0.25 s late.
