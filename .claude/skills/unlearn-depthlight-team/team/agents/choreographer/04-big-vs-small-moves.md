# Big changes are new drawings, small moves are animated (measured 2026-12-04)

User correction, 2026-12-04: our Mithridates deaths (a standing or seated rig bent down to lying) "look way too fake". In the reference a big change is **a new drawing of the same character in the new pose**, with its own framing and background, and the video cuts to it. Small moves (a hand gesture, a mouth, a walk, a small body move) are animated on the character.

Sources: all 10 reference Shorts (`reference/shorts/<id>/video.mp4`). Tools and evidence in `work/bigsmall/`:
- `cuts_<id>.jpg` (fingerprint.py cuts: last/first frame of every hard cut), `s1_<id>.jpg` (one frame a second, whole video), `events.py` -> `ev_<id>.txt`, `e_<id>.npy` (per-frame share of picture changed, and of the border = background).
- 30 fps strips: `st_dethrone`, `st_shot`, `st_sword_kill`, `st_fall_cliff`, `st_walk_kneel`, `st_taster_out`, `st_facepalm`, `st_sword_raise`.
- Ours: `m_deaths.jpg` (the four death shots at 10 fps), `e_mith.npy`.
- **Contact sheet: `work/bigsmall/sheet.jpg`** (16 frames: big-change pairs, small moves, ours last).

Ids: P = 2IoM5KZNTvQ (pope), A = G-4NtKNZYtw (bunkers), K = IQSpWEA1BL4 (taster), U = Rt6JZNOGlwU (borders), G = gnhlnzT18s8 (Paraguay), S = vEt2gMQmBJo (Suiyang), F = mvdD6aMkxyE (potatoes), B = xD4pNo3VbSI (beer flood), D = 4JTpX2wPYu4 (duels), N = BteeqtodOng (Napoleon/Elba).

---

## 1. Catalogue of big state changes (24 found in 10 Shorts)

| # | Change | Where | How it is shown |
|---|---|---|---|
| 1 | standing -> defeated, lying | N 26.63 | **Cut** to a new drawing: Napoleon lying foreshortened toward camera, a coalition soldier standing over him, new sky and smoke. No fall. |
| 2 | duellist dead | D 23.0-25.0 | **New shot opens on the body already lying**: arm and gun in a blood pool, top-down floor, footprints. |
| 3 | "drop dead" (taster) | K 40.4-41.0 | **Cuts**: gravestone, then chalk outline with evidence markers. No body animation at all. |
| 4 | mistress killed | S 48.77-52.3 | Sword held up still 0.8 s; strike 4 frames (2 drawings of the arm); **1-frame swap** to a new two-figure drawing (stab, both bodies redrawn) on "killed"; colour to red in 3 frames; cut to red silhouettes on black; **cut** to her body drawn lying on a table. |
| 5 | general executed | S 90.48 | Wide drawing: kneeling, knife held to him. **Cut** to the empty landscape. |
| 6 | 30 000 eaten / bodies | S 78-81 | New drawing: wrapped bodies lying in blood, seen from behind soldiers. |
| 7 | Francisco killed in battle | G 77.85-79.2 | Hit: **1-frame swap** to a "thrown back" drawing; that drawing drifts as one rigid piece 55 f, then tumbles off the cliff and out of frame in about 20 f (translate + rotate, no limb change). Lying never shown. |
| 8 | soldiers sent to die | G 60-66 | Rigid drawings walk off a plank and drop out of frame. |
| 9 | critics shot / died of starvation | G 67-69 | New drawing: bodies lying in beds beside the shooter. |
| 10 | being shot (Jackson) | D 32.6-34.4 | No hit shown. 1.8 s held; **cut** to a closer framing with a new standing drawing (hand on chest). |
| 11 | taster poisoned | K 28.42-29.1 | **1-frame swap** to a choking drawing (pose and colour), held 10 f, then the whole drawing slides out down-right in 30 f, ease-in. |
| 12 | slow poison hits | K 33.5 -> 35.57 | **Cut** to the same framing, redrawn: clutching chest, lightning background. |
| 13 | king poisoned | K 10.1 | **1-frame swap**, pose and colour together, then eyes/blood change 0.6 s. |
| 14 | stand -> kneel | P 26.97-27.02 | **1-frame swap** of a small figure (about 20% of frame height) in a wide held shot (camera drifting). Then **cut** (30.17) to a close-up of the kneeling kiss, then another angle. |
| 15 | seated pope | P 77 | **Cut** to a seated drawing, new set (throne, ballot box). |
| 16 | stand -> walking off/away | P 24.98-27 | No walk: the figure is still; the camera pans; the bishop slides in (4 f). |
| 17 | dictator panics | A 17.5 | **Cut** to a new drawing, hands over face, new background. |
| 18 | shock (worker) | B 20.78 | **Cut** to a new drawing with a new blue background. |
| 19 | dethroned king kneels / weeps | N 27-30 | Separate drawings per shot (punch, lying, kneeling over). |
| 20 | starving -> eating | S 29-32 | Same framing, months pass: **1-frame swaps** of the arm and face (4-5% of picture) as the sign changes. |
| 21 | French starving | F 6.0 | **1-frame swap** to a red colour version of the same drawing. |
| 22 | farmer steals at night | F 46 | **Cut** to a new night drawing, arm raised with a potato. |
| 23 | eight people died | B 53.2 | A grid of tiles, no bodies. |
| 24 | officers killed (4 000) | D 46-50 | Chart and skull. |

Counts: **14 cuts to a new drawing, 7 one-frame swaps to a new full drawing inside a held shot, 3 shown without the body (chart, grid, empty landscape). 0 animated transitions** where a limb or body bends from one stance into another. 2 falls (7, 8) are **rigid**: one falling drawing moves and turns as a whole. Mounting, sitting down, standing up and lying down are never shown happening; the next drawing simply has the new stance.

How the new drawing differs from the one before (rows 1, 2, 4, 9, 12, 14, 15, 17):
- **Framing changes** in 12 of 14 cuts (wide -> close, side -> top-down, eye level -> low). The pose fills the frame its own way: a lying body runs across or diagonally, foreshortened toward the camera (N 26.7, D 23.5).
- **Background changes** in 13 of 14 (new place, new light, plain colour or effect background for emotion).
- **The pose is drawn, not bent**: weight on the ground (cheek, shoulder, hip on the floor; limbs splayed), overlap (one arm over the body, a figure kneeling over another), props at rest (gun beside the hand, crown off), a second character giving the reason (the puncher, the stabber).
- **Same character design**: face, hat, hair, colours, costume carried exactly.

## 2. Small moves that ARE animated (measured)

| Move | Where | Frames | Size |
|---|---|---|---|
| Mouth while talking | A 41-47, many | stepped, a new shape every 8 f | mouth only; 5-7% of picture per step at close-up |
| Arm gesture (chin -> facepalm) | A 5.78 | 1-frame swap + settle 6-8 f | arm crosses the torso; 12% of picture on the swap frame |
| Gesture / tag pose | P 22.47, G 16.8 | 1 f swap, wind-up 6-18 f, settle 6-9 f | arm or head only |
| Eating, eyes | S 29-32 | 1 f swaps, 24 f apart | 3-5% of picture |
| Strike (sword down) | S 48.77-48.83 | 4 f, 2 smear drawings | arm + sword only |
| Arm thrown out | G 0.13 | 4 f | arm |
| Settle after any swap | everywhere | 6-9 f, ease-out | 5-10% overshoot of the whole drawing |
| Idle loops (tremble, wave, twirl, sip) | S 0.4-1.6, P 21.1, U 0.6, K 9.6 | 15-20 f a cycle | under 2% of frame width |
| Whole drawing slides in/out, rises, drops, tumbles | K 28.6, P 26.4, G 79 | 4-30 f in, 30 f out; fall out of frame about 20 f | one rigid piece; no part of it changes shape |
| Walk | none seen in 10 Shorts | - | travel is a rigid slide or a camera pan |

Per-frame share of picture changed: in-shot swaps 3-22% on the swap frame (median 6%), hard cuts 45-92%. Background (frame border) change: swaps under 12%, cuts over 35%.

## 3. The rule, as numbers

A change is **BIG** if any one is true:
1. the body's support changes: feet -> seat, knees, back, side, horse, air (sit, stand up, kneel, lie, fall, mount, jump);
2. the figure dies, is hit, collapses or is thrown;
3. the view turns (front <-> side <-> back) or the face changes side;
4. the torso tilts more than about 30 degrees, or the figure's height in frame changes more than 20%;
5. the character's look changes (older, new costume, injured, transformed).

A change is **SMALL** if the feet (or seat) stay where they are, the torso tilts under about 15-20 degrees and the change is in the arms, hands, head tilt, face, eyes or mouth (under about 12% of the picture on its biggest frame).

- **SMALL**: animate. With the user's smooth-motion rule (2026-12-04) this is the eased 8-14 f in-between (up to 18 for a big gesture), arcs round the shoulder, settle as 2-4 px position; mouths stepped every 6-8 f; loops under 2% of width. Walks (user: walking is a small move) use the two-drawing step at 15 f a step.
- **BIG**: never tween. The Director plans a **new shot** for it, cut on the trigger word, with its own framing, angle and background; the Artist draws the character in that pose as its own full drawing. Allowed alternative only in a wide held shot where the figure is under about 25% of frame height: a 1-frame swap to the new full drawing (P 27.0). A fall that must be seen is a **rigid** falling drawing that moves and turns as one piece and leaves the frame or ends on a cut (12-30 f); the lying body is the next shot.
- Deaths: the trigger word cuts to the body already lying, drawn for that shot (no blood or gore, eyes closed). Or a stand-in (outline, empty place, object left) when the Director wants it, but a named character is never just removed.

## 4. Our mistakes in the Mithridates video (`beats.json`, final graded file)

Animated through a big change (should have been a cut to a new drawing):

| Shot | Frames | What we did | Should be |
|---|---|---|---|
| 6 father | f657-671 (14 f) | seated rig bent backward onto the floor (`fall` -> `lie_back`) on "murdered" | hold seated; cut on "MURdered" to a new shot: body lying on the floor by the couch, spilled cup, new angle (high, looking down) |
| 15 mother | f1803-1823 (20 f) | sitting-on-floor rig sinks sideways to `lie_side` | cut on "died" to her lying in the cell, close and low through the bars |
| 32 king | f3662-3676, f3709-3727 | rig staggers, slumps (14 f) and rises to sword-up (18 f) | two drawings: slumped (cut), then standing with sword (cut or 1-frame swap) |
| 40 daughters | f4544-4568, f4548-4568 (20 f each) | two standing rigs fall to `lie_side` | hold "drank first"; cut on "died" to both drawn lying, top-down, cups on the floor |
| 47 king | f5338-5358 (20 f) | seated rig falls to `lie_back` beside Bituitus | cut on "died" to the king drawn lying, Bituitus standing with lowered sword, new framing |

Also big changes done inside the shot that should be cuts or 1-frame swaps: shot 33 ageing (`mith_king` -> `mith_old` swapped at f3823), face/view flips stepped inside shots 16 (f1935), 22 (f2571), 39 (f4447). Recoils in shots 2 (f188-200), 17 (f2044-2056), 45 (f5093-5105): keep as small moves only if the feet stay planted and the lean is under 15 degrees; otherwise a new drawing. Measured: our falls change 3-8% of the picture per frame for 14-24 frames; the reference never has a body changing shape for more than 6 frames (the strike).

## 5. What still differs from the reference (for the next video)

- The kit has `stance="lie_back" | "lie_side" | "sit" | "kneel"` as rig bends, not drawn poses; they read as the same rig bent (sheet.jpg, last frame). The Artist must draw these as their own pose drawings (weight, overlap, foreshortening) before the Director can cut to them.
- Our reference strips are 30 fps; a 1-frame swap at 60 fps can hide between samples. Swap frames above were confirmed from the 60 fps energy arrays.
- 24 big changes is a small sample; mounting and getting up were not found in any of the 10 Shorts.
