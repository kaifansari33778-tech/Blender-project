# 01 - Animation principles and acting: rules for the Choreographer

Research file for the Choreographer (the animator who decides how everything moves) of vertical 9:16 history Shorts with round white-headed, dot-eyed, bean-bodied cut-out characters moved by code.

How to read this file

- Frame counts are at 24 fps unless the rule says otherwise. One frame at 24 fps is about 42 ms.
- Numbers in square brackets, like [19], point to the numbered list of pages read at the end.
- "(cut-out)" marks a rule where a hand-drawn principle has been adapted to flat pieces moved by code (position, rotation, scale, swapped poses).
- "(own reasoning)" marks a rule or number that is my own working-out from the sources, not something a source states.
- Sources disagree on many numbers. Treat every number as a starting point to test by eye, not a law.

---

## A. Frame rates and converting numbers

1. Convert every 24 fps frame count before using it: multiply by 1.25 for 30 fps and by 2.5 for 60 fps, or better, store durations in seconds (frames divided by 24), because code-moved pieces can use any frame rate. (own reasoning)
2. Keep this small table in your head: 2 frames = 83 ms, 3 = 125 ms, 4 = 167 ms, 6 = 250 ms, 8 = 333 ms, 12 = 0.5 s, 16 = 0.67 s, 24 = 1 s. Most single actions in cartoon animation live between 3 and 24 frames. (own reasoning from [26][43])
3. Film animation counts 24 frames a second; "ones" means a new picture every frame (24 a second), "twos" every second frame (12 a second), "threes" every third frame (8 a second). [51][80]
4. Most movement reads fine on twos; only very fast movement needs ones, and at about 4 pictures a second the illusion of movement can break altogether. [80]
5. Threes look choppy and energetic and suit stylised motion; you may mix rates freely, starting on twos or threes and adding pictures only where an action is quick or subtle. [51][39]
6. (cut-out) Because the computer fills every frame for free, choose on purpose whether a move is smooth (every frame) or stepped (update the pose every 2 or 3 frames); stepped updates give the hand-made, less "digital" look that South Park staff ask for when motion looks "floaty" or "too digital". [33][51]
7. (cut-out) When the camera or background pans, move the pan on every frame even if the character updates on twos, or the character will judder against the background. [80]
8. A shot of 1 to 5 seconds is 24 to 120 frames, and a change every 1.6 seconds is about 38 frames; one full action with wind-up and settle (about 18 frames) plus a readable hold (about 20 frames) fills one such beat. (own reasoning from [19][3])

## B. Timing and spacing

9. Timing is how many frames an action takes; spacing is how far the thing travels between each frame. Timing sets the rhythm, spacing sets the feel, and they must be decided separately. [6][8]
10. Close spacing reads as slow and wide spacing as fast, so the same 12 frames (0.5 s) can feel quick or sluggish depending on where the in-between positions sit. [8][68]
11. There are four basic spacings: even (constant speed), ease out (speeding up), ease in (slowing down) and ease in-and-out; pick one on purpose for every move because even spacing looks mechanical. [8]
12. The same two poses mean different things at different speeds: a shoulder-to-shoulder head turn in 3 frames (0.125 s) reads as "hit by a great force", 5 frames as "hit by a frying pan", 7 as a nervous twitch, 9 as dodging something, 11 (0.46 s) as a crisp order, 15 (0.63 s) as "sees something inviting", 21 (0.88 s) as thinking, 23 (0.96 s) as stretching a sore muscle. [26][43]
13. Weight comes from timing more than from the drawing: heavy things need more time and force to start, stop or change direction, light things need little. [70][43]
14. Big characters move slower and small ones faster; a giant and a mouse doing the same action must not share a frame count. [70][28]
15. Emotion sets speed: happy characters move faster with less time on the ground and head up, sad ones move slower with more time on the ground and head down. [70][78]
16. To show which of two colliding objects is heavier, change the result, not the poses: if the ball bounces off and the box stays, the box is heavy; if the box flies away, it is light. [43]
17. More in-betweens do not automatically give smoother animation; badly spaced extra frames make motion "too floaty", while a few well-spaced pictures hit harder. [6]
18. Cartoon motion is "snappy": most pose changes complete in only a few frames, with short eases, while realistic motion spends more time travelling between poses. [20]
19. A change between two strong poses may need only about 3 frames (0.125 s), so choose those few transition frames very carefully. [62]
20. Even a snappy move should ease over at least a couple of frames; about 3 frames (0.125 s) of ease is enough to stop a limb looking stiff. [20]
21. A hold of 6 frames (0.25 s) or more starts to read as a hold rather than as motion, so anything you want noticed as "stopped" needs at least that. [13]
22. A timing chart is a plan drawn between two key poses that shows how many in-betweens there are and where each sits, so the spacing is designed before any in-between is made. [71][18]
23. (cut-out) A timing chart for code is an easing curve: write down for each move its start frame, end frame and curve (ease in, ease out, both, or none), instead of leaving the default curve on everything. [18][66]
24. Find timing by acting the action out with a stopwatch or by filming yourself, then convert seconds to frames; guessing from imagination usually gives wrong timing and weight shifts. [13][18][9]
25. Spend the right time on each of the three parts of an action (wind-up, action, reaction): too long and the viewer's attention wanders, too short and they miss it. [43][70]
26. Hit sound accents and narration beats on time or one frame early, never late; a late accent loses its energy. [3]
27. Time a story point slightly ahead of the audience to surprise them, or slightly behind to let them know something before the character does; too far either way confuses or bores. [70][78]

## C. Squash and stretch

28. Squash and stretch shows weight and softness: a body flattens on impact and lengthens when moving fast. [7][47]
29. Keep the volume the same: if a ball squashes to half its height it must become about twice as wide, otherwise it looks as if it shrinks or grows. [20][47]
30. (cut-out) For a flat piece, keep the area constant: when you scale height by a factor, scale width by one divided by that factor. (own reasoning from [47][13])
31. (cut-out) Squash around the contact point, not the centre: move the piece's pivot to the ground before squashing so the base stays planted. [13]
32. Stretch must point along the direction of travel, so rotate the piece to face its path before stretching it. [47]
33. A bouncing ball stretches more and more as it falls, squashes on contact, stretches again as it leaves, and is back to its normal shape at the top. [74][13]
34. Hold the squashed contact picture a frame longer than the others (3 frames instead of 2 when working on twos) so the eye registers the impact. [13]
35. Stretch on fast moves also prevents strobing: when an object jumps so far between frames that its positions do not overlap, lengthen it so they do. [47]
36. Squash only the soft parts and keep hard forms rigid (in animals the ribcage and pelvis do not squash); rigid shapes beside soft ones make the softness believable. [83][47]
37. (cut-out) For a bean character, treat the head as nearly rigid and let the body bean do most of the squashing and stretching. (own reasoning from [83])
38. A stiff or jointed character can still squash and stretch by folding and unfolding, as the Luxo lamp crouches before a hop; a cut-out character can do it by bending at the waist and pulling the head down. [20][47]
39. More squash is not the main way to show weight; timing, spacing, overlap and slow-in do more. [6]

## D. Anticipation

40. Every action has three parts: the preparation (anticipation), the action, and the end of the action. Plan all three. [44]
41. Anticipation is a move in the opposite direction first: back before forward, down before up, a look down before a look up. [21]
42. Anticipation also simply points the viewer's eye: a character looks at an object before picking it up, or looks off-screen before someone enters. [44][7]
43. The faster the main action, the longer and clearer its anticipation must be, because the action itself is too quick to read. [20][44]
44. A sprinter-style exit can be told by the anticipation alone: static pose, wind-up, then a blur or an empty frame; a convincing wind-up lets you leave the run out. [21][30]
45. Exaggerate the wind-up; a subtle anticipation "usually looks like a mistake". [14]
46. Ease into the wind-up pose and hold the last wind-up picture for about 3 drawings (3 to 6 frames, 0.125 to 0.25 s) before releasing. [14]
47. For a snappy small move, 2 frames (83 ms) going the opposite way and then a snap to the target is enough. [40]
48. Heavy, old or weak characters need bigger, slower anticipation; quick, nimble ones need less. [21]
49. Anticipation shows weight: a heavy person puts hands on the chair arms before standing, a light person just stands. [44]
50. Before speaking, a small move of the head or face is the anticipation of the line. [21][85]
51. Skip the anticipation when the pose is already "loaded" (a crouching cat does not crouch again before it jumps), and when an outside force moves the character. [20][70]
52. Not every move needs an anticipation or an overshoot; use them where there is energy or strong feeling. [62]
53. Small "intention cues" before an action make a character seem to plan: fingers open and close before a grab, a hand settles on a sword hilt, the mouth opens and shuts before an unsure character speaks, the feet point toward the exit before leaving. [85]

## E. Overshoot, settle, holds and moving holds

54. Fast parts do not stop dead: they go slightly past the final pose and come back (overshoot and settle). [20][57]
55. The sharper and more sudden the action, the bigger the overshoot; strong emotion overshoots because there is no time to stop cleanly. [62]
56. A standard reaction can use 7 frames (0.29 s) into the extreme pose and another 7 frames to ease back into the settled pose. [19]
57. Make the settle pose a less extreme version of the extreme pose; the viewer reads the settle as the character's new attitude. [19]
58. If a move feels floaty, make the settle happen sooner and shorter than instinct suggests; long gentle eases after contact are the usual cause. [11]
59. A dead hold is when every part is perfectly still; fix it by adding a small overshoot and return on one or two parts (for example chest and head) over a few frames. [11]
60. A moving hold keeps a held pose alive: some part keeps drifting slightly in the same direction the last move was going. [70][2]
61. The drift of a moving hold must follow the last momentum, stay simple (one small shift plus one small rotation), and must not start leaking into the next move too early. [2]
62. Four cheap sources of life during a hold are leftover momentum, breathing, eye darts and correct head support. [2]
63. Breathing is a small rise and fall of chest or shoulders; at rest a person breathes about 12 times a minute, so one breath is about 5 s (120 frames), and after hard effort about 40 times a minute (1.5 s, 36 frames). [77][2]
64. (cut-out) In a 1 to 5 second shot there is room for at most one calm breath, so use a slow 1 to 3 percent body scale or a 2 to 4 pixel shoulder rise over the shot, or a faster breath after running or shouting. (own reasoning from [77])
65. Hand-drawn 2D can hold a single drawing and stay alive, while 3D dies the moment it stops; flat cut-outs sit in between, so a true freeze is allowed if it is short or deliberate. [70]
66. (cut-out) A traditional "traced-back" hold redraws the same pose two or three times and cycles the copies (Lemay holds 2 seconds, 48 frames, this way); imitate it with a 1 to 2 pixel wobble or a slight line boil instead of a perfectly frozen image. [17]
67. Holding still is one of the hardest things in animation (Milt Kahl), and a deliberate freeze, such as a frozen smile hiding anger, can be the strongest choice, but only when the viewer can feel something going on inside. [56][89]
68. Hold poses longer than real life at the point you want read (the top of a jump, the end of a sword swing) so the viewer can take them in. [65]
69. Before a big move, show the build-up of energy inside the hold (hips sink a little, spine and head oppose slightly) so the move does not start from nothing. [62]

## F. Slow in, slow out and arcs

70. Things need time to speed up and slow down, so put more in-between positions near the start and end of a move and fewer in the middle. [7]
71. Not every move eases at both ends: a falling rock starts slow and ends fast with no ease into the ground; a sneeze eases out of the wind-up but not into the release; a car that speeds past eases in only. [14][65]
72. A hit, landing or impact should arrive at full speed with no ease in; ease only after the contact. [64][65]
73. (cut-out) Never leave the tool's default interpolation on everything; the same ease on every move is one of the named causes of robotic motion. [11][9]
74. Living things move in arcs, machines in straight lines; check that every hand, head and prop travels along a curve. [7][68]
75. In a head turn the head dips (or rises) at the midpoint so the nose travels an arc; a flat turn looks dead. [17][20][21]
76. (cut-out) A cut-out head "turn" is usually a slide of the face features across the head plus a pose swap; make the features travel on a curved path and dip the whole head a few pixels at the middle so it does not look like features sliding on a plate. [21][57]
77. A pointing fingertip, a thrown object and a swinging mallet must each follow one clean curve between the extreme poses; a path that leaves its arc for no reason looks erratic. [7][14]
78. (cut-out) Rotating a limb around a joint gives an arc for free, while moving a piece in a straight line between two positions does not; move hands by rotating shoulder and elbow, or add a middle key that bows the path outward. [7][55]
79. Too many perfect arcs can look floaty; break the arc on purpose at a contact or a hit so it has a hard corner. [65]
80. Check arcs by showing the trail of a point (hand, head, foot) across frames, or by onion-skinning before and after a fix. [14][11]

## G. Follow-through, overlap, joints and drag

81. "Things don't come to a stop all at once; first there's one part and then another": when the body stops, loose parts keep going, pass the stopping point, and settle back. [79][7]
82. Overlapping action means parts move at different rates and times; nothing on a living body starts and stops on the same frame. [7][20]
83. Drag: when the body starts moving, loose parts take a few frames to catch up and trail behind the direction of travel. [7][21]
84. A chain of joints "breaks" in order: the root moves first and each next joint starts and stops slightly later, like a javelin throw going hips, shoulder, elbow, wrist, fingertips. [20][21]
85. In a wave, the shoulder moves first, then the arm, then the elbow, and the hand lags a few frames behind. [68]
86. (cut-out) In a rigged chain, delay each next piece's rotation by 1 frame (42 ms) from the piece before, or 2 frames (83 ms) for a softer, more obvious lag. [37]
87. Put the peak of a trailing part a few frames after the base stops; that late peak is the follow-through the viewer sees. [37]
88. Heavier parts lag further and stop more slowly; a light, stiff part (an insect feeler) lags and then catches up quickly. [42]
89. Coats, hair, scarves, plumes and cloaks drag against the walking direction, keep moving after the character stops, then settle; give them one or two extra small swings after the main action ends. [21][9]
90. A flag or cloth on a stick keeps going the old way after the hand changes direction, until it runs out of slack, then follows the hand again. [21]
91. (cut-out) Give hats, crests, tassels, capes and held banners their own pivot and offset their keys a few frames behind the body, instead of parenting them rigidly; rigid parenting makes the character look like solid plastic. [9]
92. Do not finish one action completely before starting the next: start the second before the first has fully ended so there is no dead time. [42][70]
93. On a two-footed landing, let the feet hit a few frames apart and let the arms keep moving longer than the body. [20]
94. When an outside force drives the character (a hit, a pull), the body moves first and the head snaps back and trails; the usual "head leads" order is reversed. [70]
95. Animate from the root outwards: body or hips first, then legs, arms, head, and face and fingers last, so each layer's timing can be judged on its own. [20][9]

## H. Staging, silhouette, posing, balance and weight

96. Staging means presenting one idea so it is completely and unmistakably clear; only one idea at a time. [7][48]
97. In a still scene the moving thing draws the eye, and in a busy scene the still thing does; use this to choose who the viewer watches. [48][70]
98. Only one character should do something important at any moment; the other waits, or moves less and slower. [70][86]
99. Big motions steal attention from small ones, so do not run a big body move at the same time as a small face or hand action that matters. [86]
100. A pose should read as a black silhouette; if it does not, it is not a strong pose. [20][48]
101. Action shown to the side of the body, in the clear, reads better than action in front of the body: scratching the side is clearer than scratching the stomach. [48]
102. (cut-out) Round white heads and bean bodies make blobby silhouettes, so keep hands, props and weapons outside the body outline and against the background, never overlapping the torso. (own reasoning from [48][10])
103. No part of a pose may contradict the rest, such as a sad body with a big grin, unless the contradiction is the point. [20]
104. The line of action is the main flow of energy through the body; it should be one clear curve, and the whole body supports one main action. [84]
105. Draw the action, not the object ("verbs, not nouns"): get the first impression of the gesture down simply and leave detail out. [38]
106. Give each character a "power centre" that leads the body: chest for heroic or aggressive, chin for regal or official, forehead for thinkers, belly for heavy, hips for swagger. [23][84]
107. High status reads as stillness, a direct gaze and ease; low status reads as looking down, touching the face and tension. Useful for kings versus servants. [23]
108. The centre of gravity must sit over the feet (the base of support) in every held pose, or the character looks as if it is falling. [84]
109. Held key poses must be balanced; in-between poses often only work when they are off balance, because moving is falling and catching. [84]
110. Usually one leg carries most of the weight; shifting weight to the other leg is a good small change to tie to a new thought. [84]
111. Avoid "twins": both arms, both legs or both brows doing the same thing at the same time looks stiff and lifeless. [7][3][20]
112. Fix twinning two ways: make the two sides different shapes, and offset their timing so they do not hit their extremes on the same frame. [20][3]
113. Use opposition: when one leg is forward the opposite arm is forward, and when the body leans one way the far shoulder drops. [9]
114. Tilt shoulders, head and hips at different angles and change those angles from pose to pose; equal, parallel tilts are dull. [86][88]
115. Push every pose further than feels comfortable, then pull back if needed. [9]
116. Each new pose needs a reason and must grow out of the one before; change posture only when something (a new aim, a surprise) causes it. [88]
117. Very different poses need time on screen to register; fast switching between strong poses overwhelms the viewer. Use fewer, better poses. [88]
118. Carrying a heavy load changes the whole pose: lean away from the load, bend the legs, slow the walk, and make the first step very slow. [21]
119. Run a four-point check on every key pose: is the silhouette clear, is the line of action strong, do the tilts differ, is symmetry avoided? [86]
120. Viewers cannot read the first 6 to 8 frames (0.25 to 0.33 s) of a scene, and need about 4 to 6 frames after a cut to take in the picture, so start each shot on a readable pose and begin the action after that. [41][3]

## I. Contact and props

121. Feet and hands must really connect with what they touch; a planted foot or hand that drifts even a few pixels makes the whole character float. [11][9]
122. Treat a planted foot or hand as a lock first: fix it in place and move the rest of the body around it, rather than nudging other parts to hide a slide. [11][28]
123. (cut-out) At the moment of grabbing, parent the prop to the hand on that exact frame with matching positions, or it will pop or "swim" in the hand. [11]
124. Before a grab, the eyes go to the object and the arm reaches along an arc; the fingers may open slightly just before contact. [44][85]
125. Picking something up starts at the elbow and ripples through to the hand, not with the whole arm moving as one stick. [21]
126. Group fingers unevenly and give one finger an extra bend; evenly spread, symmetrical fingers merge into one dull shape. Do this only when the hand is the subject. [87]
127. (cut-out) Glove hands should be a small library of swapped poses (open, fist, point, grip, flat); South Park's front view alone uses about 12 different hands. [33]
128. After a throw, the hand keeps travelling along its path after the object is released. [42]

## J. Acting: thought, eyes, blinks, brows and expression

129. Show ideas and thoughts through attitudes and actions, not through mechanical movement; before animating, ask what the character is thinking. [41]
130. Thought comes before action: emotion and movement come from a thought, so show the decision before the move. [23][70]
131. Play one action until something happens that makes the character play a different one; every move needs a purpose the character could explain. [22][23][88]
132. Audiences connect with emotion, not information, so each beat should show what the character feels about the fact the narrator states. [22][24]
133. Give the character time to think: see, judge, then act. A reaction that starts instantly feels forced. [3][86]
134. Lead with the eyes: the eyes move first and lock on the target a few frames before the head moves, and the head moves a few frames before the body. [70]
135. The more thought behind an action, the longer the eyes and head lead; ducking a flying object leads by only a couple of frames (about 83 ms), a big decision by much more. [70]
136. A character with no eyes, or eyes too small to read at phone size, must lead with the head. [70]
137. (cut-out) For dot eyes, "eye direction" is the position of the dots inside the head shape; shift both dots toward the target 2 to 4 frames before the head or body moves. (own reasoning from [70][1])
138. A change of where the eyes look takes 3 to 4 frames (0.125 to 0.17 s), and an eye dart takes 3 frames: start, one in-between, end. [1]
139. Eye darts have meanings: side to side when talking to someone, up and down when sizing someone up or in fear, a triangle (left, right, up) when entering a new place. [1]
140. Eyes move in small sudden jumps, not smooth glides; floating pupils are a typical amateur mistake. [82]
141. During a head turn the eyes jump ahead to the target and should not stay locked on the old target for more than a few frames. [82]
142. If you want an eye move noticed, do it after the body has come to a hold, not during a body move. [82]
143. Blink for a reason: on a fast head turn, on a change of thought, or after a long stare to keep the character alive. [1]
144. A normal blink is 6 frames (0.25 s): 2 closing, 1 shut, 3 opening. A fast, nervous or angry blink is 5 frames with no hold (2 closing, 3 opening). A long blink for a change of thought or a long head move is 9 frames (0.375 s): 3 closing, 2 shut, 4 opening. [1]
145. In a head turn, put the fully closed eyes on the middle position of the turn. [57]
146. Characters "blink before they speak" (a fixed South Park rule), which gives a tiny thought beat before a line. [33]
147. Slow blinks make a character look tired, sad or dim; quick blinks look alert or nervous. [90]
148. A single blink is enough to make a background character alive without stealing the scene. [90]
149. Blinking eyelids slightly out of step makes a character look stupid, and lids that stop at different times look like a nervous tic; use this for fools and frightened characters. [90]
150. A dim character reacts late: a blink a full second (24 frames) after being hit is funnier than a funny face. [89]
151. Eyes can betray what the body hides: a calm body with eyes darting about shows a liar or a frightened man. [82]
152. Eye contact is strong: use it for threat, challenge or closeness, and break it to show lower status or guilt. [23][88]
153. Hold the body still for the instant an expression changes, then move to the next pose; put the change at the start or the end of a big move, never in the middle, where it is lost. [3][7]
154. Lift the body attitude about 4 frames (0.17 s) before the stressed word of a line. [41]
155. Keep the expression change and the main sounds of a line inside one held pose, because head movement hides them. [41]
156. Brows drive the eyes: the eye area moves because the brow moves, so a brow change is the first and cheapest way to change a dot-eyed face. [41]
157. Small honest tells play better than big reactions, and a held-back emotion can hit harder than a full display. [23]
158. Characters are always doing something and always have an opinion; even a waiting guard has an attitude. [86]
159. Give each character a different way of moving; two characters doing the same task (bowing, striking) should do it differently by size, age and energy. [78]

## K. Takes and reactions

160. A take has four poses: start (has just seen it), anticipation (a smaller move the opposite way, usually down with eyes shut), accent (the big extreme, usually up with eyes wide), and settle (a milder version of the accent). [19]
161. Standard take timing: about 4 frames (0.17 s) into the anticipation, 7 frames (0.29 s) up to the accent, 7 frames easing into the settle; about 18 frames (0.75 s) in all. [19]
162. Cartoony take: 6 frames (0.25 s) into the anticipation, then pop to the accent in 1 frame, then 7 frames to settle; the accent is felt more than seen. [19]
163. Ease strongly into the anticipation, move straight (no ease) into and out of the accent, and ease into the settle. [19]
164. For a bigger take, add an "anticipation of the anticipation": a slow 12 frame (0.5 s) drift the other way before the 4 frame anticipation. [19]
165. Double take: turn away from the thing, turn back and away again with the two head positions 3 frames (0.125 s) apart, then go to the accent over about 9 frames and settle over 7. [19]
166. To hold an extreme, flicker between the accent and a slightly smaller accent every 2 frames at least four times (a stagger); it suits fear and anger. [19][17]
167. For the hardest hit, cut straight into the extreme take pose with no in-between. [17]
168. Use the take pattern in miniature for small things: dip the head and close the eyes as you enter a head turn or a change of mood, then pop slightly past the new pose and settle. [19]

## L. Gestures, hands and how much to move

169. "Don't move anything unless you understand its purpose" (Ollie Johnston); movement for its own sake weakens the shot. [41][20]
170. In scenes with lines, limit body movement so the face stays readable. [18]
171. Human gestures start before the word they go with; one speech-and-gesture study assumes about 0.2 s (about 5 frames) early as the most natural lead. (seen only in a search summary; treat as a starting point)
172. Do not hold every part still while one limb moves, or the character becomes a statue with a moving arm; let a gesture cause a small change in the whole pose. [3][67]
173. But also do not move everything at once; plan how the motion travels through the body with staggered starts. [3]
174. Secondary action (a second, smaller action such as wiping the brow while walking) must support the main action and never compete with it; if it steals attention, cut it. [7][75]
175. Start a scene in the middle of an action, not at its beginning; in a Short there is no time to walk in and sit down. [22]
176. Treat a scene between two characters as a negotiation: one pushes, the other blocks, avoids or gives way, and the turning point should be visible in the poses. [22][88]
177. Exaggerate, but in balance: push the stressed moments and keep the rest quieter, so the exaggeration has something to stand out from. [20][7]

## M. Mouths and lip sync for very simple mouths

178. Do not animate every syllable; hit the stressed sounds and the big open and closed positions and glide over the rest. [34][15][41]
179. Do not use a plain open-close flap that ignores the sounds either; aim between literal and vague. [15]
180. The jaw (open or closed) carries more visual weight than lip shape, so block open and closed first. [15]
181. Open the mouth 1 to 2 frames (42 to 83 ms) before the sound is heard; a mouth exactly on the sound looks late at full speed. [34][35]
182. For a strongly stressed vowel or consonant, the shape may need to lead by 6 to 8 frames (0.25 to 0.33 s). [35]
183. Hold closed-mouth sounds (M, B, P) for 2 frames (83 ms) and then pop open; never blend through them. [34]
184. At the end of a sentence, keep the mouth open 2 to 3 frames (83 to 125 ms) past the end of the sound before closing, and sometimes up to 5 or 6 frames. [36]
185. Do that extension only at the ends of sentences, not on every word, and not when the last sound is itself a closed sound like M. [36]
186. Hold key mouth shapes a few frames longer than feels natural, because animation reads slower than speech. [15]
187. Rest the mouth in a neutral shape between words so it does not snap between extremes. [15]
188. The classic set (Preston Blair) has 10 mouths: A/I, E, O, U, the consonant group C/D/G/K/N/R/S/Th/Y/Z, F/V, L, M/B/P, W/Q, and rest. [73]
189. (cut-out) A 4-shape set covers most of it: closed (M B P and rest), small open (consonant group and E), wide open (A and I), round (O, U, W); add an F/V teeth-on-lip shape and a smile if you can afford 6. (own reasoning from [73][15][16])
190. Limited TV animation holds the whole head and swaps only the mouth; the head can stay on screen for many frames while mouth pieces change. [4][53]
191. Get the body and attitude right before the mouth; lip sync done first weakens the acting. [3]
192. Check lip sync at the size it will be watched (a phone), because detail that reads on a monitor vanishes there. [15]
193. Extreme limited animation can drop the mouth altogether: South Park's Canadians talk by flapping the top half of the head. For a one-narrator video, a short spoken line needs only an open-close mouth with correct lead and holds plus a head accent. [60]

## N. Walks, runs, sneaks and marching

194. A normal walking step takes a third to two thirds of a second, about half a second on average: 8 to 16 frames at 24 fps (10 to 20 at 30 fps). [28]
195. Tempo ladder per step at 24 fps: 4 frames (0.17 s) a fast run, 6 frames (0.25 s) a slow run or "cartoon walk", 8 frames a fast walk, 12 frames (0.5 s) a brisk natural or march walk, 16 frames (0.67 s) a stroll, 20 frames (0.83 s) an old or tired walk, 24 frames (1 s) a slow step. [26][29][27]
196. In a 12-frame step, the key poses are: contact on frames 1 and 13, down (lowest, front knee bent to take the weight) on 4 and 16, passing on 7 and 19, push-off (highest) on 10 and 22, and frame 25 repeats frame 1. [26][29]
197. The body is lowest just after contact and highest around passing and push-off; a body that stays at one height looks as if it is floating. [29][21][9]
198. Arms swing opposite to the legs, trail the body by a few frames like pendulums, and keep a slight bend. [28][29]
199. The head stays fairly level and bobs slightly; excited characters bob more, sad ones carry the head low. [28]
200. A planted foot must travel back at exactly the same speed as the ground or background passes; any mismatch shows as sliding feet. [28][21]
201. (cut-out) For a walk in place with a moving background, move the background each frame by exactly the distance the planted foot slides back, the same on every frame. [21]
202. Walking is controlled falling: the body leans forward and the next foot catches it. Even a legless bean should lean into its direction of travel. [28]
203. A run has a moment with both feet off the ground, a stronger forward lean (more lean, more speed), bigger up and down, and arms driving with bent elbows. [21]
204. A sneak puts the feet down gently with exaggerated up and down movement and slow timing (Williams shows one with about 24 frames a step). [29]
205. Give walks personality through stride length, speed, lean and arm swing: short sharp steps, a slow limp, a clipped businessman's walk, a wandering drunk. [21]
206. Limited TV walks: Hanna-Barbera's early walk was 8 drawings each held 2 frames (a 16 frame, 0.67 s cycle) over a slightly shifted background, repeated; often only the lower legs cycled while the body was held. [4]
207. The cheapest "walk" is a slide: Hanna-Barbera slid an unmoving car across a looping background (one pass took 32 frames), and South Park characters have no real walk cycle but move on simple tweens with a side-to-side wobble. [4] (South Park detail seen only in a search summary)
208. (cut-out) For short-legged or legless bean characters, sell a walk with body motion alone: an up and down bob once per step (low just after each "contact"), a slight forward lean, a small side-to-side rock, and trailing arms; frame the shot at the waist so the feet are never seen. (own reasoning from [28][29][4][60])
209. (cut-out) A march is the same bob made stiff: a 12 frame step (0.5 s, 120 steps a minute), no lean, no rock, arms or spears locked, and every soldier exactly in step. A rabble uses different step lengths for each man. (own reasoning from [26][28])
210. Do not give two characters the same gait: if one takes 12 frames a step, give the next 10 or 15. [28]
211. Cycles look sterile if they run long; in a 1 to 5 second shot two to six steps is all there is time for, which hides the loop. [28] (the shot-length point is own reasoning)

## O. Crowds and groups

212. Offset the start time and the length of each crowd member's loop so they never move in mechanical unison. [46]
213. Give crowds simple repeating cycles: breathing, a nod, a small gesture, a cheer. [46]
214. Reduce detail and movement with distance; broad, slower moves read better far away, and far figures can be plain silhouettes with no faces. [46]
215. Keep the crowd quieter than the main character so the eye stays where it should; darken or soften them. [46]
216. Make crowd movement fit the mood: laughing in a happy scene, murmuring in a tense one, standing dead still in a dramatic pause. [46]
217. The same animation can be reused for crowd members if you change its timing or change one arm or head motion on each. [70]
218. (cut-out) For a group reaction, let it spread as a wave: the nearest figure reacts first and each further one 2 to 4 frames later, with one or two late "slow" ones for comedy; a disciplined army reacts on the same frame. (own reasoning from [46][20][89])

## P. Limited animation methods

219. Limited animation is planning what not to animate: reuse parts, hold poses, cycle, and move only what the idea needs. [5][53]
220. Hanna-Barbera's "planned animation" used roughly 12 or 8 new drawings a second instead of 24, and reused as much of each drawing as possible. [53]
221. Split the character into levels (head, mouth, body, arms) so one part can change while the rest holds; collars and neckties were drawn to hide the seam between a moving head and a held body. [53][52]
222. With little movement, the poses themselves must be strong and funny, and script, gags, camera and sound must carry more. [53]
223. Limited animation "can be the best way to put across a humorous idea" (Ward Kimball); stillness plus one sharp change is a comic tool, not only a saving. [53]
224. Hold an expression or a take as a still pose; early Hanna-Barbera held shocked faces with almost no movement and they read well. [4]
225. UPA chose flat, stylised design and reduced movement on purpose, as an alternative to realism; simple design and simple movement belong together. [61]
226. The Dover Boys style: characters either hold a strong pose or move so fast they smear between poses. This "pose, zip, pose" pattern is the natural style for code-moved cut-outs. [5][30]
227. Anime saves work by shooting on threes, holding a drawing while only the mouth (and now and then a blink) moves, long shots of still backgrounds, and reusing "bank" sequences. [5][39]
228. Terry Gilliam's cut-outs jumped from point to point rather than moving smoothly, which saved time and helped the comic timing; South Park copies this jerky look deliberately. [72][60]
229. South Park's rules: at least four views per character (left, right, front, back), special poses swapped in as whole replacement drawings, head turns before the body, blink before speaking, and timing chosen for comedy rather than realism. [33]
230. A Flash-style puppet works best with many reusable poses: extreme poses mixed with calm ones, used in different orders, with new expressions pasted onto old heads and new arms onto old bodies. [52]
231. The named failures of computer-tweened puppets are "melting" forms, disjointed parts and floaty movement; cure them by deciding poses, timing and spacing yourself and not letting the software decide. [67]
232. (cut-out) Do not let the computer in-between slowly between two poses; have a real pose at least every 4 frames (0.17 s) during a move, or the move goes floaty. [64]
233. Narrated explainer channels time the animation to the finished voice track (Kurzgesagt), and OverSimplified builds its characters in After Effects with blocky bodies, stick limbs and big heads whose acting is carried by eyebrows and mouths. [50][69]

## Q. Smears, multiples, speed lines, impacts and shake

234. A smear is a single distorted in-between that joins two far-apart poses so a fast move reads as a streak instead of a jump. [30][58]
235. Use a smear only when the move is too fast to read on ones; first try twos, then ones, and only then a smear or multiple. (seen only in a search summary)
236. Keep it to one frame (42 ms); use two only for truly violent action. [31]
237. Place the smear between two strong poses, on the arc, never on the impact pose itself. [31]
238. Protect the outer silhouette: distort the inside, but the outline should still say who it is. [31]
239. Kinds of smear: a stretched in-between, multiples (copies of the part along the path), trailing copies behind the silhouette, speed trails or lines off the edges, and a plain coloured blob or streak. [58]
240. (cut-out) Multiples suit puppets best because nothing has to be redrawn: for one frame, show two or three copies of the arm, sword or head along the arc. A 2D-puppet show (Super Science Friends) used multiples for exactly this reason. [58][31]
241. A head whip can use a "strobe" in-between showing several head positions in one picture, held on twos. [17]
242. Speed lines and dry-brush streaks show direction and speed with less distortion than a stretch; good for props and exits. [31][30]
243. A zip exit can be: wind-up pose, one smear frame, empty frame. [30]
244. Impact frames are stylised, usually one-colour or two-tone pictures flashed on a hit, explosion or gunshot, built on strong contrast and direction. [91]
245. Keep a hit flash to 1 or 2 frames; longer reads as something else. [45]
246. A freeze on impact (hit-stop) sells weight: in game practice, a light hit freezes 2 to 4 frames at 60 fps (33 to 67 ms) and a heavy hit 6 to 10 frames at 60 fps (100 to 167 ms, about 2 to 4 frames at 24 fps). [45]
247. A comic hit can use the Emperor's New Groove pattern: contact for 1 frame, a 1 frame delay, then a sudden camera pull-out, then a slower push back in. [40]
248. Camera shake should be short: about 4 to 8 frames at 60 fps (67 to 133 ms) for a blow and 10 to 16 frames at 60 fps (167 to 267 ms) for an explosion, as one strong wave and a quick tail; drop sideways shake first if it is tiring, and keep vertical. [45]
249. Put the sound hit, the freeze, the flash and the contact pose on the same frame; if they are more than one frame apart, fix it. [45]
250. Sell a hit by the reaction: after one or two frames of the blow, spend many frames on the result (the victim flying, the pillar crumbling). [40][65]

## R. TABLE: typical durations for common actions

Frames are at 24 fps. For 30 fps multiply by 1.25; for 60 fps multiply by 2.5. "Basis" gives the source number; "est." means my own estimate scaled from the sourced rows (mainly the head-turn ladder in rule 12 and the take in rule 161) and must be tested by eye.

| # | Action | Frames @24 | Seconds | Anticipation | Settle / after | Basis |
|---|--------|-----------|---------|--------------|----------------|-------|
| 1 | Normal blink | 6 (2 close, 1 shut, 3 open) | 0.25 | none | none | [1] |
| 2 | Fast blink (nervous, angry) | 5 (2 close, 3 open) | 0.21 | none | none | [1] |
| 3 | Long blink (thought change) | 9 (3 close, 2 shut, 4 open) | 0.375 | none | none | [1] |
| 4 | Eye-bat (flirt) | 3 (1 to three-quarters shut, 2 open) | 0.125 | none | none | [1] |
| 5 | Eye dart | 3 | 0.125 | none | none | [1] |
| 6 | Change of where the eyes look | 3 to 4 | 0.125 to 0.17 | none | hold after | [1] |
| 7 | Head whipped by a blow | 3 to 5 | 0.125 to 0.21 | none (outside force) | head trails body | [26][43][70] |
| 8 | Head turn, twitch or dodge | 7 to 9 | 0.29 to 0.375 | eyes 2 f ahead | small overshoot | [26][43][70] |
| 9 | Head turn, decided ("crisp order") | 11 | 0.46 | eyes a few f ahead | small overshoot | [26][43] |
| 10 | Head turn, interested | 15 | 0.625 | eyes lead | soft settle | [26][43] |
| 11 | Head turn, thinking | 21 | 0.875 | eyes lead longer | soft settle | [26][43] |
| 12 | Slow head turn, "no" | 30 | 1.25 | - | - | [20] |
| 13 | Standard take | 18 total | 0.75 | 4 f down | 7 f up to accent, 7 f settle | [19] |
| 14 | Cartoony "pop" take | 14 total | 0.58 | 6 f down | 1 f pop, 7 f settle | [19] |
| 15 | Double take | about 26 total | about 1.1 | 4 f | two turns 3 f apart, 9 f to accent, 7 f settle | [19] |
| 16 | Stagger on an extreme | 8 or more | 0.33 or more | - | 2 f per pose, 4 or more swaps | [19] |
| 17 | Walk step, brisk or march | 12 per step | 0.5 | - | - | [26][29] |
| 18 | Walk step, fast or cartoon | 6 to 8 per step | 0.25 to 0.33 | - | - | [26][29] |
| 19 | Stroll step | 16 per step | 0.67 | - | - | [26][29] |
| 20 | Tired or old step | 20 per step | 0.83 | - | - | [26] |
| 21 | Slow step, sneak | 24 per step | 1.0 | - | - | [26][29] |
| 22 | Run step | 4 to 6 per step | 0.17 to 0.25 | lean first | - | [26] |
| 23 | Standing jump, realistic | 100 total | 4.2 | 30 f crouch | 15 f push-off, 27 f in air, 28 f land and recover | [63] |
| 24 | Cartoon hop | about 16 after the crouch | 0.67 | crouch reached by f 17 | 10 f up to peak, 6 f down | [64] |
| 25 | Fall of 1 m | 11 | 0.45 | none | squash 2 to 3 f | physics, own calculation |
| 26 | Fall of 2 m | 15 | 0.64 | none | squash 2 to 3 f | physics, own calculation |
| 27 | Smear or multiple frame | 1 (2 if violent) | 0.04 to 0.08 | strong pose before | strong pose after | [31] |
| 28 | Hit flash | 1 to 2 | 0.04 to 0.08 | - | - | [45] |
| 29 | Freeze on impact, light / heavy | about 1 to 2 / 2 to 4 | 0.03-0.07 / 0.10-0.17 | - | - | [45] converted from 60 fps |
| 30 | Camera shake, blow / explosion | about 2 to 3 / 4 to 6 | 0.07-0.13 / 0.17-0.27 | - | quick tail | [45] converted from 60 fps |
| 31 | Mouth opens before sound | 1 to 2 early (6 to 8 for strong stress) | 0.04-0.08 (0.25-0.33) | - | - | [34][35] |
| 32 | Closed mouth hold (M, B, P) | 2 | 0.083 | - | pop open | [34] |
| 33 | Mouth stays open after sentence | 2 to 3 (range 1 to 6) | 0.08 to 0.125 | - | then close | [36] |
| 34 | Body lift before stressed word | 4 early | 0.17 | - | - | [41] |
| 35 | Lag between joints in a chain | 1 to 2 per joint | 0.04 to 0.08 | - | peak a few f after base stops | [37] |
| 36 | Wind-up hold before fast action | 3 drawings (3 to 6 f) | 0.125 to 0.25 | - | - | [14] |
| 37 | Quick opposite move before a snap | 2 | 0.083 | - | - | [40] |
| 38 | Reading pause after a cut | 4 to 6 (Ollie: first 6 to 8 unread) | 0.17 to 0.33 | - | - | [3][41] |
| 39 | Breath, at rest / after effort | 120 / 36 | 5.0 / 1.5 | - | - | [77] converted |
| 40 | Late "dim" reaction blink | 24 after the hit | 1.0 | - | - | [89] |
| 41 | Nod (down and up) | 8 to 12 | 0.33 to 0.5 | 2 f tiny lift | 2 to 4 f | est. |
| 42 | Shrug | 8 up, hold 6 to 8, 8 to 10 down | about 1.0 | 2 to 3 f sink | ease down | est. |
| 43 | Point | 4 to 6 for the arm | 0.17 to 0.25 | 3 to 4 f pull back | 4 to 6 f overshoot and settle | est. |
| 44 | Wave (one swing) | 6 to 8 per swing | 0.25 to 0.33 | arm up 8 f | hand lags 1 to 2 f | est. with [68] |
| 45 | Sit down | 16 to 24 | 0.67 to 1.0 | slight forward lean | 6 to 8 f settle | est. with [7] |
| 46 | Pick up a light object | reach 8 to 12, grip 2 to 4, lift 8 to 10 | about 1.0 | eyes to object first | - | est. with [44] |
| 47 | Throw | release 2 to 4 | 0.08 to 0.17 | 8 to 12 f wind-up | 8 to 12 f follow-through | est. with [21][42] |
| 48 | Punch, sword cut, hit | strike 1 to 3 | 0.04 to 0.125 | 4 to 8 f | hold the end pose 6 f or more | est. with [40][65] |

## S. Working method, exaggeration and appeal

251. Use pose-to-pose: decide the key poses and their frames first, then the breakdowns, then the in-betweens; it gives control of timing and suits acted, planned scenes. [7][54]
252. Use straight-ahead (frame after frame with no plan) only for loose, unpredictable things such as fire, smoke, water, hair or a fluttering butterfly. [74][21]
253. A breakdown is the chosen middle pose between two keys; it tells the move its arc, what leads, what drags and where the spacing is fast or slow. Add one only when you can name what it solves. [62][55]
254. Judge the animation first as stepped poses with no in-betweening, at real speed; only when it reads that way add the smooth motion. [55][10]
255. Spend about half the time planning a shot and half animating it; thumbnail several versions and pick the clearest. [41]
256. Exaggeration means staying true to the action but showing it in a wilder, more extreme form; a faithful copy of reality looks stiff and dull. [7]
257. Appeal is charisma, not prettiness: simple, clear, easy-to-read design and posing; complicated or hard-to-read faces lack it. [7][6][74]

## T. Common mistakes and how to check your own work

258. Robotic motion comes from too many evenly spaced keys and the same ease on every move; delete keys and reshape one main curve to get a contrast of fast and slow. [11]
259. Floaty motion comes from unlocked contacts, too much ease on up-and-down moves, and settles that drift on too long; lock the contacts and shorten the tail after contact. [11]
260. Pops come from a missing breakdown or a curve that overshoots between two keys; add one breakdown at the midpoint on the correct side of the arc. [11]
261. Jitter comes from keys on neighbouring frames and tiny changes every frame; remove them and keep two or three meaningful keys (start, peak, settle). [11]
262. Dead holds come from every control being flat for too long; shorten the hold or add a controlled settle on one or two parts. [11]
263. Fix problems in this order: contacts and locks first, then pops, then jitter, then holds and contrast. [11]
264. Everything moving at once, and everything stopping at once, is the mark of a beginner; stagger starts and stops across parts. [3][65][20]
265. Do not copy reference frame by frame; study it for mechanics and timing, then caricature it, because traced motion looks lifeless. [3][21]
266. Everything important must read on the first viewing at normal speed. [86]
267. Check by silhouette: fill the character with black, or squint; if the idea still reads, the pose works. [10][20]
268. Check by flipping or scrubbing frame by frame and measuring how far each part moves per frame; accidental even spacing and drift after contact show up at once. [11][18]
269. Check arcs by tracking one point (hand, head tip, prop tip) through the shot and looking at the trail. [11][18]
270. Watch at real speed as well as frame by frame, and at the final viewing size; timing can only be judged at speed. [55][15]
271. Mark the "read frames", the frames where the viewer must understand something, and make sure a clear pose is on screen for each. [55]
272. Show the work to someone else and write down their notes at once; a fresh eye sees what you no longer can. [18]
273. Learn the rules and follow them most of the time, then break them on purpose; breaking rules you do not understand makes problems impossible to diagnose. [3]

---

Rule count: 273 numbered rules, plus the 48-row duration table in section R.

---

## Pages actually read (title, URL)

1. Bloop Animation, "How To Animate Blinks and Eye Movement" - https://www.bloopanimation.com/blinking-animation/
2. AnimSchool blog, "Animating Nothing: Create Moving Holds" - https://blog.animschool.edu/?p=858
3. Animator Island, "The 25 Fastest Ways to Fail at Animation" - https://www.animatorisland.com/the-25-fastest-ways-to-fail-at-animation/
4. Yowp, "The Hanna-Barbera Tricks" - https://yowpyowp.blogspot.com/2018/06/the-hanna-barbera-tricks.html
5. Wikipedia, "Limited animation" - https://en.wikipedia.org/wiki/Limited_animation
6. Cartoon Brew, "Avoid These 6 Common Mix-Ups To Improve Your Animation" (Toniko Pantoja) - https://www.cartoonbrew.com/how-to/six-animation-mix-ups-toniko-pantoja-215186.html
7. Wikipedia, "Twelve basic principles of animation" - https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation
8. Pluralsight, "Character Animation Fundamentals: Timing and Spacing" - https://www.pluralsight.com/resources/blog/software-development/character-animation-fundamentals-timing-spacing
9. School of Motion, "New to 2D Character Animation? Here Are The Most Common Mistakes" - https://www.schoolofmotion.com/blog/new-to-2d-character-animation-here-are-the-most-common-mistakes-and-how-to-avoid-them
10. Animation Apprentice, "Five Common Mistakes Made by Junior Animators" - https://www.animationapprentice.org/blog/five-common-mistakes-made-by-junior-animators-and-how-to-fix-them-5-nov-2025.html
11. Cursa, "Beginner Mistakes in 3D Timing and Motion: Diagnosis and Corrections" - https://cursa.app/en/page/beginner-mistakes-in-3d-timing-and-motion-diagnosis-and-corrections
12. Animator Island, "The Single Biggest Mistake Beginner Animators Make" - https://www.animatorisland.com/?p=3288
13. Kirupa, "Principles of Animation" part 1 (timing, twos, squash and stretch in Flash) - https://www.kirupa.com/flash/principles_animation.htm
14. Kirupa, "Principles of Animation" part 2 (arcs, slow in/out, anticipation) - https://www.kirupa.com/flash/principles_animation_pt2.htm
15. Figma resource library, "Lip sync animation" - https://www.figma.com/resource-library/lip-sync-animation/
16. Adobe, "Lip sync mouth shapes" (Character Animator) - https://www.adobe.com/learn/adobe-character-animator/web/lip-sync-mouth-shapes
17. Brian Lemay, "The Take: keys" - https://brianlemay.com/Pages/animationschool/animation/2ndsemesteranimation/05Take/takekeys.html
18. Brian Lemay, animation tips, part 3 (timing, planning, pencil test) - https://brianlemay.com/Pages/animationschool/tip3.html
19. School of Motion, "How to Animate Character Takes" - https://www.schoolofmotion.com/blog/how-to-animate-character-takes
20. Northwestern University, "Character Animation: Principles and Practice" - https://users.cs.northwestern.edu/~animation/slides/12PrinciplesAnimations/CharacterAnimation_PrinciplesandPractice.txt
21. Western Kentucky University, "Animation fundamentals" - https://people.wku.edu/joon.sung/edu/anim/3d/theory/fundamentals.html
22. Acting Coach Scotland, "Principles of Acting for Animators and Actors" (Ed Hooks' seven principles) - https://www.actingcoachscotland.co.uk/blog/principles-acting-animators-and-actors
23. Thinking Animation, "Acting and Performance Choices with Ed Hooks" - https://www.thinkinganimation.com/acting-for-animators
24. Game Developer, "Postcard from GDC 2004: Acting for Animators" - https://www.gamedeveloper.com/marketing/postcard-from-gdc-2004-acting-for-animators
25. Animator Island, "51 Great Animation Exercises to Master" - https://www.animatorisland.com/51-great-animation-exercises-to-master/
26. Monmouth University, "Movement: Walk Cycle" - https://animation.monmouth.edu/instruct/?p=351
27. Ulster University student blog (Scott Moore), walk cycle notes - https://blogs.ulster.ac.uk/scottmoore/?p=1719
28. SIGGRAPH Education, "Learning to Walk" - https://education.siggraph.hosting.acm.org/static/HyperGraph/animation/character_animation/walking/learning_to_walk.htm
29. IdeaRocket, "Animate a Walk Cycle" - https://idearocketanimation.com/27285-animate-a-walk-cycle/
30. Bloop Animation, "The Art of Smear Frames" - https://www.bloopanimation.com/the-art-of-smear-frames/
31. Prolific Studio, "Smear Frames: The One-Frame Cheat" - https://prolificstudio.co/blog/smear-frames/
32. CG-Wire, "How Smear Frames Enhance Animation" - https://blog.cg-wire.com/smear-frames/
33. Game Informer, "The Secrets Behind South Park's Painstaking Animation" - https://gameinformer.com/b/features/archive/2016/10/21/the-secrets-behind-south-park-s-pain-staking-animation.aspx
34. Pluralsight, "Proven Tips for Animating Believable Lip Sync" - https://www.pluralsight.com/resources/blog/software-development/proven-tips-animating-believable-lip-sync
35. Animation Apprentice, "Why Lipsync Should be Two Frames Ahead" (Cliff Nordberg) - https://animationapprentice.blogspot.com/2022/04/why-lipsync-should-be-two-frames-ahead.html
36. Animator Island, "A Lip-sync Must-Know for Limited Style Animation" - https://www.animatorisland.com/?p=3446
37. School of Motion, "Animation Tricks: Follow-Through in After Effects" - https://www.schoolofmotion.com/blog/animation-tricks-follow-through-after-effects
38. Signal v. Noise, "Forget the detail and other animation-inspired lessons" (Walt Stanchfield handouts) - https://signalvnoise.com/posts/153-forget-the-detail-and-other-animation-inspired-lessons
39. Anime News Network lexicon, "Shot on threes (ones, twos, etc.)" - https://www.animenewsnetwork.com/encyclopedia/lexicon.php?id=61
40. ART 379 course site, "Anticipation and impacts" - https://sites.google.com/view/art379/lessons/anticipation-impacts
41. Frank and Ollie, "Animation Notes from Ollie Johnston" - http://www.frankanollie.com/AnimationNotesFromOllie.html
42. SIGGRAPH Education, "Follow Through and Overlapping Action" - https://education.siggraph.hosting.acm.org/static/HyperGraph/animation/character_animation/principles/follow_through.htm
43. SIGGRAPH Education, "Timing and Motion" - https://education.siggraph.hosting.acm.org/static/HyperGraph/animation/character_animation/principles/timing.htm
44. SIGGRAPH Education, "Anticipation" - https://education.siggraph.hosting.acm.org/static/HyperGraph/animation/character_animation/principles/anticipation.htm
45. GamineAI, "Pixel art combat FX: hitstop, smear frames, impact timing" - https://gamineai.com/blog/pixel-art-combat-fx-hitstop-smear-frames-impact-timing-2026
46. CG-Wire, "Why Background Characters Matter More Than You Think" - https://blog.cg-wire.com/background-characters-animation
47. SIGGRAPH Education, "Squash and Stretch" - https://education.siggraph.hosting.acm.org/static/HyperGraph/animation/character_animation/principles/squash_and_stretch.htm
48. SIGGRAPH Education, "Staging" - https://education.siggraph.hosting.acm.org/static/HyperGraph/animation/character_animation/principles/staging.htm
49. 80 Level, "Valve Animator Talks About Hitting Poses in Animation" - https://80.lv/articles/valve-animator-talks-about-hitting-poses-in-animation/
50. Kurzgesagt, "Our video process" - https://kurzgesagt.org/youtube/
51. Mister Chad notes, "Animating on the ones, twos, and threes" - https://publish.obsidian.md/mister-chad/animation/animating+on+the+ones%2C+two%2C+and+threes
52. John K Stuff, "Early Flash Jetsons" - https://johnkstuff.blogspot.com/2009/10/early-flash-jetsons.html
53. Illustration History, "Hanna-Barbera: The Architects of Saturday Morning" - https://illustrationhistory.org/essays/hanna-barbera-the-architects-of-saturday-morning
54. Adobe, "Animation key poses" - https://www.adobe.com/creativecloud/animation/discover/animation-key-poses
55. Cursa, "Key Poses and Strong Breakdowns for 3D Animation Timing Control" - https://cursa.app/en/page/key-poses-and-strong-breakdowns-for-3d-animation-timing-control
56. Animator Island, "Wisdom From the Greatest Animator Who Ever Lived" (Milt Kahl) - https://www.animatorisland.com/?p=3366
57. Envato Tuts+, "Animation for Beginners: How to Animate a Head Turn" - https://design.tutsplus.com/tutorials/animation-for-beginners-how-to-animate-a-head-turn--cms-26487
58. Wikipedia, "Smear frame" - https://en.wikipedia.org/wiki/Smear_frame
59. Wikipedia, "Walk cycle" - https://en.wikipedia.org/wiki/Walk_cycle
60. Wikipedia, "South Park" (production and animation section, first part of page) - https://en.wikipedia.org/wiki/South_Park
61. Wikipedia, "United Productions of America" - https://en.wikipedia.org/wiki/United_Productions_of_America
62. AnimSchool blog, breakdown posts ("Blocking Plus Workflow: Breakdowns", "Breaking Down Breakdowns") - https://blog.animschool.edu/tag/breakdown-frames/
63. UAL student blog, "Body Mechanics Blocking" (jump frame plan) - https://25013834.myblog.arts.ac.uk/?p=33
64. UCBUGG, "Character Animation" lesson (jump, tangents) - https://ucbugg.github.io/learn.ucbugg/character-animation
65. Game Developer, "The 12 principles of animation in video games" - https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games
66. Envato Tuts+, "Flash Tips and Best Practices for Designers: Animation" - https://code.tutsplus.com/flash-tips-and-best-practices-for-designers-animation--active-9010t
67. Adobe Community, "What are some good ways to make character movements look smoother and more natural in Adobe Animate" - https://community.adobe.com/questions-540/what-are-some-good-ways-to-make-character-movements-look-smoother-and-more-natural-in-adobe-animate-1642106
68. Pluralsight, "What are the 12 Principles of Animation?" - https://www.pluralsight.com/resources/blog/software-development/understanding-12-principles-animation
69. Creator Handbook, "OverSimplified: a YouTube empire" - https://www.creatorhandbook.net/oversimplified-a-youtube-empire/
70. SIGGRAPH Education, John Lasseter, "Tricks to Animating Characters with a Computer" - https://education.siggraph.hosting.acm.org/static/HyperGraph/animation/character_animation/principles/lasseter_s94.htm
71. UAL student blog, "Time Chart" - https://isicazy.myblog.arts.ac.uk/?p=64
72. All The Tropes, "Limited Animation" - https://allthetropes.org/wiki/Limited_Animation
73. Gary C. Martin, "Preston Blair phoneme series" mouth shapes - http://www.garycmartin.com/mouth_shapes.html
74. Western Kentucky University, "12 Principles of Animation" - https://people.wku.edu/joon.sung/edu/anim/3d/theory/principles.html
75. SIGGRAPH Education, "Secondary Action" - https://education.siggraph.hosting.acm.org/static/HyperGraph/animation/character_animation/principles/secondary_action.htm
76. AnimSchool blog, "Breathing Life into Idle Animations" - https://blog.animschool.edu/2024/06/14/breathing-life-into-idle-animations
77. Second Life Wiki, "Animating Breathing and Other Subtle Motion" - https://wiki.secondlife.com/wiki/Animating_Breathing_and_Other_Subtle_Motion
78. Cartoon Brew, "Learn Three Storytelling Tricks from John Lasseter" - https://www.cartoonbrew.com/animators/learn-three-storytelling-tricks-john-lasseter-147534.html
79. Wikipedia, "Follow through and overlapping action" - https://en.wikipedia.org/wiki/Follow_through_and_overlapping_action
80. Wikipedia, "Inbetweening" - https://en.wikipedia.org/wiki/Inbetweening
81. Adobe, "Principles of animation" - https://www.adobe.com/creativecloud/animation/discover/principles-of-animation.html
82. Animator Island, "Eyes Q&A: Eyeball inside the head + Eye motions" - https://www.animatorisland.com/eyes-qa-eyeball-inside-the-head-eye-motions/
83. Animator Island, "Crouching Tiger, Hidden Squash and Stretch" - https://www.animatorisland.com/crouching-tiger-hidden-squash-and-stretch/
84. Animator Island, "Perfect Posing 1: Listen to the character and to physics" - https://www.animatorisland.com/perfect-posing-1-listen-to-the-character-and-to-physics/
85. Animator Island, "Intention Cues" - https://www.animatorisland.com/intention-cues/
86. Animator Island, "Animation Critique: The quarrel" - https://www.animatorisland.com/animation-critique-the-quarrel/
87. Animator Island, "2 Ways to Make Hand Poses STAND OUT" - https://www.animatorisland.com/2-ways-to-make-hand-poses-stand-out/
88. Animator Island, "Perfect Posing 3: One pose never comes alone" - https://www.animatorisland.com/perfect-posing-3/
89. Animator Island, "Studying the Masters: The Non-reaction" - https://www.animatorisland.com/studying-the-masters-the-non-reaction/
90. Animator Island, "Animation Secret: Brainless Slobs" - https://www.animatorisland.com/animation-secret-brainless-slobs/
91. 80 Level, "Learn how to add accents to your animations with impact frames" (thin: definition only) - https://80.lv/articles/learn-how-to-add-accents-to-your-animations-with-impact-frames

Read but with almost nothing usable: SIGGRAPH Education index page for Lasseter's 1987 principles paper (titles only); a Google Sites "12 principles" course page (names only, links to Alan Becker's video); Animator Island "Arthur Christmas" tips page (topic list only, content is in a video); Animation Field Notes "The Milt Kahl Method" (paywalled preview).

---

## Honest notes on gaps

Pages that were blocked or failed

- Animation Mentor blog (blinks, moving holds, hand gestures, jump): every page returned "403 Forbidden". Its blink numbers (3 to 5 frames closing, short hold, 2 to 4 opening) were seen only in a search summary and are not used as a rule.
- Toon Boom Learn (timing principle, take analysis, jump) and the Toon Boom forum: 403. Toon Boom Harmony cut-out documentation pages: 404. So there is no first-hand Toon Boom puppet guidance in this file.
- Keith Lango's tutorial site no longer resolves, and the Internet Archive could not be fetched from this tool, so none of his tutorials were read. Carlos Baena's eye notes: 404.
- AWN pages (lip sync book extract, "Unlimited Imagination", walk forum thread): 403. TV Tropes: 403 (All The Tropes read instead). Cartoon Research: did not resolve. Blender Studio blog and Adobe Character Animator behaviour help page: 403. Medium/UX Collective overshoot article: 403.
- PDFs of Lasseter's 1987 paper and a Stanchfield chapter downloaded as scanned or compressed files that could not be read as text; University of Washington lecture PDFs sit behind a login.

Books that were only reached second-hand

- Richard Williams, "The Animator's Survival Kit": not read. Walk tempos and the 12-frame step come from course pages that cite him [26][27][29].
- Thomas and Johnston, "The Illusion of Life": only through Wikipedia, the SIGGRAPH pages and Ollie Johnston's notes.
- Preston Blair: only the mouth chart [73]. Eric Goldberg's "Character Animation Crash Course": nothing usable found. Ed Hooks: three second-hand summaries [22][23][24]. Walt Stanchfield: a few quoted handout lines [38]. Glen Keane: only as the note-taker of [41]. Milt Kahl: one page of interview quotes [56].
- Alan Becker's 12 principles videos, Toniko Pantoja's videos (except the Cartoon Brew write-up [6]), Aaron Blaise, Pixar in a Box, 11 Second Club critiques, Sam O'Nella, Casually Explained and TheOdd1sOut: no written, readable material was found; video content could not be watched. What is said about OverSimplified is only a general style description [69], and about Kurzgesagt only that the voice track sets the timing [50].

Things seen only in search summaries (flagged in the rules where used)

- Gestures leading words by about 0.2 s (rule 171).
- "Try twos, then ones, then a smear" (rule 235).
- South Park characters moving on tweens with a wobble instead of walk cycles (rule 207).
- A Godot guide's 60 to 120 ms hit-stop range (not used as a rule; it agrees with [45]).
- A Lynda example of anticipation on frame 7, overshoot on 11, settle on 19 (not used).

Numbers that are weak or thin

- No source gave a firm frame count for overshoot size or length, for how many frames the eyes lead the head (Lasseter says only "a few" and "a couple"), for blink frequency, or for nods, shrugs, points, waves, sitting, picking up and throwing. Table rows 41 to 48 are my estimates and are labelled "est.".
- The standing-jump plan (row 23) is from one student blog and is a realistic, slow jump; the cartoon hop (row 24) is from one teaching loop.
- Hit-stop and shake numbers come from one game-art article at 60 fps and were converted by me.
- Sneak timing (24 frames a step) rests on one picture caption.
- Blink recipes rest on one source [1].

Rules that are my own reasoning (also marked in the text)

- 1, 2, 8 (frame-rate conversion and beat budgeting), 30, 37 (cut-out squash), 64 (breathing in short shots), 102 (silhouette for bean bodies), 137 (dot-eye direction), 189 (4-shape mouth set), 208, 209 (bean walk and march), 211 (cycle length in short shots), 218 (crowd reaction wave), and table rows 25, 26 and 41 to 48. All "(cut-out)" rules are adaptations: the principle is sourced, the way of applying it to code-moved flat pieces is mine.
