# 03 - Comic timing in animation, and synchronising motion to a voice track

Research file for the CHOREOGRAPHER (the person who decides how and WHEN everything moves).
Format assumed: vertical 9:16 cartoon Shorts, cut-out pieces moved by code, one fast narrator (2.6 to 3 words per second), shots of 1 to 5 seconds, something changes about every 1.6 seconds, every change placed on a spoken word.

## How to read this file

- All frame counts are at 24 frames per second. 1 frame = 41.7 ms. 2 = 83 ms, 3 = 125 ms, 4 = 167 ms, 6 = 250 ms, 8 = 333 ms, 12 = 500 ms, 24 = 1000 ms.
- Tags: **(study)** = measured research; **(named director/animator)** = a statement or documented practice of a named person; **(common practice)** = repeated in craft guides without a study; **(my own derivation)** = my arithmetic or reasoning from the other items, not found stated anywhere.
- `[S12]` points to the numbered source list at the end. All of those pages were opened and read.
- A dagger **†** means the number was seen only in a search-result summary of the page (the page itself was blocked or not opened). Treat † numbers as weaker.
- "Early" always means the picture comes BEFORE the sound. "Late" means the picture comes after the sound.

---

## TABLE - how long things take

| # | Event | Number | In frames @24 | Source strength |
|---|---|---|---|---|
| 1 | Picture accent leading its sound (animators' rule) | 1 to 2 frames early | 1-2 | Common practice, several animation teachers [S5][S45]; Disney's Eric Larson said it is usual but not universal † |
| 2 | Picture LATE (sound first) becomes noticeable | about 45 ms | 1 | Study, broadcast standard ITU-R BT.1359-1 [S6] |
| 3 | Picture EARLY (sound after) becomes noticeable | about 125 ms | 3 | Study, same standard [S6] |
| 4 | Picture late / early becomes unacceptable | 90 ms / 185 ms | 2 / 4.5 | Study, same standard [S6] |
| 5 | Stricter broadcast targets | ATSC: sound no more than 15 ms early, 45 ms late; EBU: 40 ms early, 60 ms late; film: 22 ms either way | under 1 / 1 to 1.5 | Standards, as listed on Wikipedia [S12]; film figure also in [S6] |
| 6 | Real mouths start moving before the voice | 100 to 300 ms | 2.5-7 | Study [S42] |
| 7 | Closed-lip shapes (M, B, P) minimum hold | 2 frames | 2 | Common practice [S45][S46] |
| 8 | Mouth lead on a heavily stressed sound | 6 to 8 frames | 6-8 | One animator's rule [S5]; conflicts with row 1 |
| 9 | Hand gesture: latest it may land | stroke ends at or before the stressed syllable, never after | 0 | Study (McNeill's rule, quoted in [S7]) |
| 10 | Gesture 500 ms EARLY vs in sync | no loss of recall | 12 | Study, 81 people [S7] |
| 11 | Gesture 500 ms LATE | recall falls to the level of no gesture at all; sharp drop after about 400 ms late | 10-12 | Study [S7] |
| 12 | Beat-gesture start judged most natural | about 520 ms before the word | 12 | Study (Dimitrova 2016, cited in [S7]) |
| 13 | Gap between one gesture stroke and the next | 870 to 1120 ms | 21-27 | Study, one speaker, 1,334 gestures [S36] |
| 14 | Eyebrow raise | starts about 270 ms before its peak; whole raise 300 to 600 ms | 6 / 7-14 | Study, five speakers [S34] |
| 15 | A take (anticipation, accent, settle) | 4 + 7 + 7 frames, or 6 + 1 + 7 with a one-frame pop | 14-18 | One tutorial (School of Motion) [S15] |
| 16 | Double take | anticipation 4, two extra head turns 3 frames apart, 9 to the accent, settle 7 | about 23-26 | Same tutorial [S15]; total is my sum |
| 17 | Held, vibrating accent | two poses swapped every 2 frames, at least 4 swaps | 8+ | Same tutorial [S15] |
| 18 | Coyote goes over the edge to the puff of dust | 13 frames | 13 | Named director (Chuck Jones), one secondary source † |
| 19 | Jones hold on a pose before a cut (one measured case) | 11 frames | 11 | Frame study of one cartoon [S10] |
| 20 | Shortest action the eye registers (Tex Avery) | 5 frames | 5 | Named director's own rule of thumb [S1] |
| 21 | Falling object shown before it hits (Avery) | 4 to 5 frames | 4-5 | Named director [S1] |
| 22 | Long hold then instant exit (Clampett's Buckaroo Bugs) | 36-frame lean back, 2-frame exit | 36 / 2 | Frame study of one cartoon [S62] |
| 23 | Smear (stretched in-between) | 1 to 2 frames | 1-2 | Reference article [S23] |
| 24 | Snappy pose change (The Dover Boys) | pose to pose with three in-betweens on ones | about 4 | Named animator (Bobe Cannon) [S24] |
| 25 | Extra hold to add to a pose you think is done | 8 to 10 frames | 8-10 | Named animator (Alex Williams) [S31] |
| 26 | A single held drawing that still feels right | 12 exposures or more, if deliberate | 12+ | Named director (Jones) [S37] |
| 27 | Graphic move / pop-in duration | 100 to 500 ms; 100 ms feels instant; 400 ms is already very slow; over 500 ms drags | 2.5-12 | Usability research group guidance [S44] |
| 28 | Entering vs leaving | in about 300 ms, out 200 to 250 ms | 7 / 5-6 | Same [S44] |
| 29 | Text start relative to its audio | on the first frame of audio, or within 1 to 2 frames | 0-2 | Industry standard (Netflix) [S30] |
| 30 | Shortest time a text may stay | 20 frames, and only for one or two words | 20 | Industry standard [S30] |
| 31 | Text stays after its audio ends | at least half a second | 12 | Industry standard [S30] |
| 32 | Gap between two texts | exactly 2 frames, or 12 frames and more; never 3 to 11 | 2 or 12+ | Industry standard [S30] |
| 33 | Reading load limit | 20 characters per second for adults, 17 for children; 42 characters per line; 2 lines | - | Industry standard [S29] |
| 34 | Text near a cut | text due within 12 frames after a cut starts ON the cut; text ends 2 frames before a cut | 12 / 2 | Industry standard [S30] |
| 35 | Spot a picture you were told to look for | 13 ms | under 1 | Study [S13][S63] |
| 36 | Name what a new picture shows | about 900 ms (category: about 600 ms) | 22 (14) | Study [S63] |
| 37 | Remember a picture later | 250 ms each: about half remembered; needs about 500 ms of thinking time; 1 s good; 2 s over 90% | 6 / 12 / 24 / 48 | Study [S63] |
| 38 | A following picture wipes out the one before | strongest under 100 ms; meaning-level wiping up to 500 ms or more | 2.5 / 12 | Study [S63] |
| 39 | "Attentional blink" after one important item | the next item 200 to 500 ms later is often missed | 5-12 | Study [S25] |
| 40 | One look (eye fixation) | 250 to 400 ms; 3 to 4 looks per second | 6-10 | Study [S63][S53] |
| 41 | Moving things the eye can follow | about 4 (people range from 1 to 6); which-is-which is lost | - | Study [S26] |
| 42 | Cuts not noticed at all | 1 in 4 same-scene cuts; 1 in 3 if the cut lands on a sudden start of motion | - | Study [S19] |
| 43 | Screen time for content | familiar object about 1 s; old photograph about 4 s; chart about 8 s | 24 / 96 / 192 | One vendor guide [S70] |
| 44 | Scene length in narration-led videos | median 3.62 s; 81% under 6 s (4,412 scenes) | 87 | One vendor's own data [S70] |
| 45 | Fastest feature-film average shot | about 1.5 s | 36 | Film statistician (Barry Salt) [S55] |
| 46 | Pause before a punchline | NO agreed number; measured joke-telling showed no significant pause † | - | Disputed, see rules 52-54 |
| 47 | Hold after a punchline | "too long beats too short"; live laughs about 2.2 to 2.6 s in one measured set † | - | Coaching advice [S66]; one anecdote † |
| 48 | Delayed reaction ("slow to realise") | no source gave a number; I suggest 12 to 24 frames | 12-24 | My own derivation (rule 97) |
| 49 | Beat lengths | 8 frames = 180 bpm, 10 = 144, 12 = 120, 16 = 90, 24 = 60 | - | Named animator-director (Mark Mayerson) [S2] |

---

## A. Ground rules for this format

1. Count in frames, and write every cue as a frame number plus milliseconds. Chuck Jones called timing the discipline of the craft, worked out on sheets that account for every 24th of a second. (named director/animator) [S62]
2. At 2.6 to 3 words a second, one word lasts about 330 to 385 ms, which is 8 to 9 frames. So "on the word" really means "inside an 8-frame slot", and 2 frames is a quarter of a word. (my own derivation)
3. A change every 1.6 seconds is one change per 38 frames, or one per 4 to 5 spoken words. Plan one visual event per phrase, not one per word. (my own derivation)
4. This narration (156 to 180 words a minute) is about the speed of a radio news bulletin (168) and a little faster than an audiobook (150 to 160). The ear is fully loaded, so each picture change must be simple. (study + my own derivation) [S51][S56]
5. Give time to three things in order: prepare the viewer, do the action, show the reaction. Too long on any one and attention wanders; too short and the action is over before anyone noticed it. (named director/animator: Whitaker and Halas †)
6. Show one idea at a time and make it unmistakable. The Disney "staging" principle exists because viewers can only take the one thing you point at. (named director/animator: Thomas and Johnston) [S69]
7. Timing is how many frames a move takes; spacing is how the distance is shared between those frames. Fix both: the same 6 frames can be a drift or a snap. (common practice) [S18]
8. Decide all timing before anything is drawn or coded. The 1933 Warner bar sheets show a whole cartoon planned to the frame by a director and a musician before any animation existed, which saved rework. (named director/animator) [S3]
9. Decide a count first with a beat in your head, then check it at full speed. Sliding things about on a timeline until it "looks right" does not build a sense of timing. (named director/animator: Mark Mayerson) [S2]
10. The count of in-betweens changes the meaning of the same two poses: none = hit by a huge force, one = hit by a brick, two = a nervous twitch, three = dodging, four = a crisp order. Choose the count for the meaning, not for smoothness. (named director/animator: Thomas and Johnston) [S18]

## B. What the great directors actually did

11. Chuck Jones gave the Coyote's fall the same number of frames every time, so the audience learned the rhythm and the crew could build up to the punchline. Fix the length of your recurring gags the same way. (named director/animator) [S8]
12. Jones is reported to have found that 13 frames between the Coyote leaving the cliff and the tiny puff of dust got the biggest laugh. That is about half a second of nothing before the result. (named director/animator †)
13. Jones is quoted as saying a laugh can depend on one frame out of 24, and Tex Avery really did add or remove single frames from finished negatives. Budget time to nudge every punch by one frame each way. (named director/animator) [S38] and †
14. Jones said every frame has meaning, yet a single drawing may be held for 12 exposures or more if the hold is on purpose. A deliberate freeze is a choice, not a fault. (named director/animator) [S37]
15. In one Road Runner gag Jones holds the pose for 11 frames, then cuts. Under half a second is enough to let a pose land before the cut. (named director/animator, single measured case) [S10]
16. Jones added extra poses to show the Coyote slowly working out what is about to happen. The realising is the joke, so it gets drawings of its own. (named director/animator) [S10]
17. Jones timed some takes so short that they stay on screen only a few frames, barely long enough to register. A take can be felt without being studied. (named director/animator) [S65]
18. Jones wanted a cut to arrive exactly when the expected thing happens (the cut to the telephone lands as it rings). The viewer should feel the effect, not notice the cut. (named director/animator) [S37]
19. Jones found about 11 gags right for a 7-minute Road Runner cartoon, roughly 38 seconds per fully built gag. A 40 to 60 second Short has room for one built gag plus quick ones, not five built gags. (named director/animator + my own derivation) [S37]
20. What's Opera, Doc? has 104 cuts in 6 minutes, about 3.5 seconds a shot. Even a classic that felt fast held its pictures longer than our 1.6-second change rate, so most of our changes should be moves inside a shot, not cuts. (named director/animator + my own derivation) [S37]
21. Give each character a tempo. Pepe Le Pew walks on a 12-frame beat while others use 8, and never speeds up for anyone; in Buckaroo Bugs the sly Bugs moves on a 9-frame beat and the slow cowboy on 14. (named director/animator) [S37][S62]
22. Tex Avery held that the eye can register an action in about 5 frames. Use 5 frames (208 ms) as the floor for anything that must be seen. (named director/animator) [S1]
23. Avery brought a falling anvil into view only 4 or 5 frames before it hit. The object needs just enough frames to be recognised; any more and the surprise leaks away. (named director/animator) [S1]
24. Avery described the hit as a long drawn-out lead-in followed by an instant bang. The contrast of slow then sudden is the gag. (named director/animator) [S1]
25. The force of a wild take comes from how suddenly the face snaps into it. Avery's 1940 take is so slow it hardly reads as a take; by 1949 it is near instant. (named director/animator) [S1]
26. Avery kept gags coming without pause and complained that inserted song numbers ruined the gags. Do not park the comedy for a block of plain explanation. (named director/animator) [S38]
27. An Avery ending in which Bugs "dies" three times was judged to drag on too long. A repeated topper has a limit; stop at the strongest repeat. (named director/animator) [S38]
28. Jones said Bob Clampett started his films at the top and then went up. Each new gag should be bigger or faster than the last. (named director/animator) [S64]
29. Clampett worked out the music with Carl Stalling first, wrote the actions under the notes on bar sheets, then copied the timings to exposure sheets. Key moments got a strong picture accent together with a musical sting. For us the voice track plays the part of the music. (named director/animator) [S4][S65]
30. In Clampett's unit a scene's length was often set by how long the tune took, and small actions were invented to fill it. Likewise let the sentence set the shot length and invent small actions for the spare beats. (named director/animator) [S62]
31. Clampett changed a door's colour or the background's perspective across two successive frames to add snap. A 1 to 2 frame flash of change can sharpen an accent. (named director/animator) [S64]
32. Friz Freleng timed straight onto musical bar sheets and only then copied to exposure sheets; most other Warner directors timed on exposure sheets with a beat in mind. Either way the beat came first. (named director/animator) [S62]
33. Early sound cartoons hit every beat mechanically; by the 1940s even cartoons without songs kept an invisible meter running underneath. Keep a pulse, but hide it. (named director/animator: John Kricfalusi's account) [S65]
34. In Buckaroo Bugs most actions sit on the tempo, and the surprises are placed off the beat on purpose. Regular beat for flow, off-beat for the joke. (named director/animator, frame study) [S62]
35. In the same film a horse leans back running on the spot for 36 frames, then leaves in 2. The longer the wind-up, the shorter the exit can be. (named director/animator, frame study) [S62]
36. In both cartoons studied, the anticipation takes more time than the action. Spend your frames before the move, not on it. (frame study) [S62]
37. Chaplin's three steps, taught by Richard Williams: show what is going to happen, do it, show that it has been done. (named director/animator) [S62]
38. Bill Hanna timed with a metronome: 144 beats a minute gives a 10-frame beat. Warner even printed exposure sheets ruled for 8, 10 and 12-frame beats. (named director/animator) [S61][S2]
39. A stopwatch is too coarse to tell 12 frames from 14; a metronome can. Tap or click along to feel a length before you type it. (named director/animator: Mayerson) [S2]
40. Hanna-Barbera's TV work used 8 to 12 new drawings a second and held heads still while only mouths changed. With so little movement the poses had to be funny on their own, and writing, gags, camera and sound carried the rest. That is our situation too. (named director/animator: Iwao Takamoto's account) [S61]
41. Shows that leaned only on talk failed: the first Flintstones scripts had no sight gags, and Top Cat was told it lacked the laughs that make a cartoon a cartoon. Every stretch of narration needs something funny to look at. (named director/animator: Joe Barbera's account) [S61]
42. In The Dover Boys Bobe Cannon went pose to pose with three in-betweens on ones, and smears lasted 1 to 2 frames. That is the origin of the "snap, hold, snap" look that cut-out comedy uses. (named director/animator) [S24][S23]
43. Genndy Tartakovsky thinks of action as music: "fight, fight, fight... slow... fight, fight, fight". Fast runs need a slow bar to push against. (named director/animator) [S16]
44. Tartakovsky felt his early work was rushed and left no room for sound effects or music to land. Leave a few frames of quiet picture for each sound. (named director/animator) [S16]
45. Joe Barbera taught that a wild take needs an equally wild sound. If the picture pops and the track does nothing, the pop is weaker. (named director/animator, reported by Tom Ruegger) [S1]
46. Chuck Jones complained in 1946 about music that copies every movement exactly ("Mickey Mousing"), and critics call it childish. Hitting every single word with a picture is the same fault. (named director/animator) [S68]
47. A game studio animated all its transitions on 6, 12, 18 or 24 frames and found the fixed set read as a consistent language. Pick a small family of move lengths and stick to it. (named director/animator: Tim Borrelli) [S8]

## C. The anatomy of a gag in time

48. A gag has five timed parts: set-up, beat (a pause), punch, hold, and reaction. Write a frame length for each one. (common practice) [S11][S62]
49. A "beat" is a pause that either lets the audience catch up or raises suspense before the punch. Decide which of the two each pause is for. (common practice) [S11]
50. The pause before the punch lets the audience form an expectation that the punch then breaks; if it runs too long they stop caring. (common practice) [S66]
51. In comic strips the silent panel usually sits second from last, as the pause before the punchline; removing it weakens the joke. Our version is one quiet, still picture just before the punch picture. (common practice, strip analysis) [S9]
52. DISAGREEMENT: measurements of 20 recorded joke performances found speakers did not pause or change speed before the punchline, so the folk theory of the pause is doubted. A 2026 study of 828 stand-up sets says timing features predict laughs well. (study †, two conflicting)
53. So do not expect a fast narrator to pause for you. Make the beat with the picture: stop all motion for 6 to 12 frames before the punch word while the voice keeps going. (my own derivation)
54. When the answer is obvious, skip the pause. The strip study shows that an obvious reply lands best straight away. (common practice) [S9]
55. Rule of three: the first two items set a pattern, the third breaks it and should be the funniest. Two items only suggest a pattern; a fourth is one too many. (common practice) [S40]
56. Deliver a triple fast, so the audience has less time to guess the break. In time: items one and two at equal spacing (for example 12 frames apart), the third on the stressed word. (common practice + my own derivation) [S40]
57. After a punch, wait; too long is safer than too short, because a short pause cuts the laugh off. Move on when the laugh has peaked and begun to fade. (common practice) [S66]
58. A live laugh lasted about 2.2 to 2.6 seconds in one measured set †. A Short cannot spare that, so hold the punch picture still for at least 12 to 20 frames and let the next clause start over it. (my own derivation)
59. Bring the hitting object in 4 to 5 frames before contact and give the hit itself no in-between. Zero in-betweens reads as huge force. (named director/animator) [S1][S18]
60. "The longer you hold an anticipation, the faster the action can be." A long wind-up buys you a 1 to 2 frame action. (named director/animator: Jay Falkner) [S32]
61. Delay the consequence. The Coyote does not fall until he looks down; a fall delayed after a slip gets the laugh. (named director/animator) [S8][S50]
62. After a long wait, make the result small: a far-off puff and a faint splat. Jones's distant, quiet result was partly a happy accident, and it stayed because understatement after suspense is funnier than a big crash. (named director/animator) [S8]
63. Keep a formula's timing fixed while it works, and change it the moment it goes stale. (named director/animator: Borrelli) [S8]
64. Jones wanted a cartoon that starts with one gag and keeps building on it. A running gag should grow each time it returns, not just repeat. (named director/animator) [S37]
65. Bait and switch: OverSimplified's main visual joke shows what the narrator's words lead you to expect, then swaps it. Show the expected picture through the set-up words and make the swap on the key word. (named director/animator + my own derivation) [S22]
66. Hide extra jokes in the background (OverSimplified's habit). They need no timing, so place them where the main action is holding, never on a key word. (named director/animator + my own derivation) [S22]
67. A completely dead hold is acceptable only as a choice: shock, blankness, or a comic beat. Everywhere else a frozen figure looks like a mistake. (common practice) [S32]
68. Holds mean something only against movement, like rests in music. If the hold has the same rhythm as everything around it, it goes flat. (common practice) [S32]
69. Silence can be the punchline: Jack Benny answered a question about his age with nothing but a long stare. A character who simply does not react can be the joke. (named director/animator) [S11]
70. Fast talk gives a frantic, silly mood by itself. With a fast narrator, calm pictures play as deadpan; frantic pictures double the frenzy. Choose one. (common practice + my own derivation) [S11]
71. The set-up picture must have been understood before the switch. A picture needs roughly half a second of thinking time to stick, so keep the set-up on screen at least 12 frames, better 24. (study + my own derivation) [S63]
72. Break a set-up into small pieces with tiny pauses so the audience is ready when the punch comes. In pictures: add one element per clause, not everything at once. (common practice) [S66]
73. The "button" is a last small gag after the main punch that closes the scene. Keep it shorter than the punch and get out. (common practice; no page I read gave a length)
74. A silent last panel turns the line before it into a punchline: one beat to think, one for it to sink in. End a shot on a wordless reaction instead of on the line. (common practice) [S9]
75. A pause that feels dramatic to the maker can feel merely awkward to the viewer. Test holds on someone who has not seen the film. (common practice) [S50][S72]

## D. Takes and reactions

76. A take has four poses: start, anticipation (a small move the opposite way), accent (the most extreme pose), settle (a calmer version). (common practice) [S15]
77. Starting numbers: 4 frames into the anticipation, 7 into the accent, 7 into the settle. About 18 frames, three quarters of a second. (common practice, one tutorial) [S15]
78. Snappier version: 6 frames into the anticipation, then a 1-frame pop to the accent with no in-between, then 7 to settle. (common practice, one tutorial) [S15]
79. Takes need hard accents; soft ones are not clearly seen. Ease heavily into and out of the anticipation, and move in straight lines into and out of the accent. (common practice) [S15]
80. The accent is felt more than seen. The settle is the pose the audience actually reads as the new feeling, so the settle is the one to hold. (common practice) [S15]
81. Double take: after the anticipation add two quick head turns 3 frames apart (look, look away, look back), then 9 frames to the accent, then settle. About one second in all. (common practice, one tutorial) [S15]
82. For a bigger build, add a first, slow anticipation of about 12 frames before the normal 4-frame one. (common practice, one tutorial) [S15]
83. To hold an accent, swap between two close versions of it every 2 frames at least four times. This vibrating hold suits fear and anger. (common practice, one tutorial) [S15]
84. Shrink first: Jim Tyer made the character briefly smaller before the big expression, so the blow-up hit harder. (named director/animator) [S1]
85. Build up, then go further than expected: a drum roll before the take, and a reaction more extreme than the audience guessed. (named director/animator: Hanna and Barbera's Tee for Two) [S1]
86. In limited animation, sharp timing and extreme poses turn the lack of in-betweens into an advantage. Cut-out pieces are ideal for takes. (named director/animator: Pat Ventura's work) [S1]
87. Small reactions follow the same pattern: before a blink, head turn or mood change, add a tiny anticipation (dip the head, shut the eyes), then accent, then settle. (common practice) [S15]
88. Do not snap back to a neutral face after a strong expression. When you think a pose is finished, add another 8 to 10 frames. (named director/animator: Alex Williams) [S31]
89. A test from a working animator: hold the key pose 4 extra frames and ask whether it got funnier or just duller †. (common practice †)
90. A reaction must come after the audience has seen the cause. If cause and reaction share a frame, nobody knows what was reacted to. (named director/animator: Chaplin's order, rule 37) [S62]
91. Use a take as an arrow: Jones's takes point the eye to where the next gag will happen. Aim the reacting character's eyes at the next event's screen position. (named director/animator) [S65]
92. Blink pattern carries meaning: no blinking reads as hard concentration, rapid blinking as agitation, a steady rate as someone taking things in. (named director/animator: Walter Murch) [S33]
93. People blink at natural break points, when a thought is finished †. Put a blink just before the anticipation of a realisation: it marks "old thought ends here". (study † + my own derivation) [S54]
94. Listeners were found to blink about 250 to 500 ms after the speaker blinks †. Use 6 to 12 frames as a natural delay for a second character copying or following a first. (study † + my own derivation)
95. Stagger group reactions: no source gave a number, so start with 2 to 4 frames between neighbours and 6 to 12 for the slow one. All at once looks mechanical; a ripple also tells the eye where to travel. (my own derivation)
96. Put the slowest reactor last and hold on that one. The eye follows only a few moving things, so the final reaction is the one people keep. (my own derivation) [S26]
97. Delayed reaction ("slow to realise"): no source gave a length. Reasoning from one look of the eye (250 to 400 ms), a delay under 6 to 8 frames is not seen as a delay; 12 to 24 frames reads as slow-witted; more than about 36 frames costs a whole change-slot at our pace. (my own derivation) [S63][S53]

## E. Timing by contrast: snap, drift and holds

98. Work pose to pose in almost every case: block the key poses as hard switches first, set the lengths, and only then add any movement between. (common practice) [S15][S58]
99. Stretch and shorten by sliding the pose keys: later keys = longer hold, earlier keys = faster action. Preview in real time, since stepped poses are cheap to render. (common practice) [S58]
100. A snappy pose change takes about 4 frames (three in-betweens on ones) with a 1 to 2 frame smear in the middle. (named director/animator) [S24][S23]
101. Graphic moves belong between 100 and 500 ms (2.5 to 12 frames). 100 ms feels instant; 400 ms is already very slow and is for big travel only; beyond 500 ms it drags. (common practice, usability research group) [S44]
102. Things arriving need a little longer than things leaving: about 300 ms in, 200 to 250 ms out (7 frames in, 5 to 6 out). (common practice) [S44]
103. Arrivals slow down into place; exits speed up as they go. Perfectly even (linear) movement looks unnatural, except straight into a hard accent. (common practice) [S44][S15]
104. One extra frame can make a tiny move, such as an eye shift, readable. Before lengthening a whole move, try adding a single frame. (common practice) [S58]
105. DISAGREEMENT on the minimum hold: Avery says 5 frames registers an action [S1]; one forum post says about 8 frames or more to read a pose †; one document says 4 †; Williams says add 8 to 10 [S31]. Given one eye fixation is 250 to 400 ms, I use 8 frames as the floor for a pose that must be read and 12 for a change of expression on a small phone screen. (my own derivation)
106. Keep holds alive: a held figure should still breathe, blink or drift a little. Arrive just short of the extreme pose and let the body ease the rest of the way during the hold. (common practice) [S32][S59]
107. In cut-out work the cheap way to keep a hold alive is the Hanna-Barbera way: body still, one small part changing (mouth, eyes, a prop). (named director/animator + my own derivation) [S61]
108. When a fast move stops, add a small jiggle or overshoot and a settle of about 7 frames. A dead stop after speed looks stuck on. (common practice) [S59][S15]
109. Use snap in some transitions, not all. If everything pops, popping stops meaning anything. (named director/animator: a Valve animator) [S59]
110. Fewer frames exaggerate a move and suit comedy; wide spacing reads as energetic, close spacing as careful and real. (common practice) [S50][S18]
111. Light things react faster than heavy things. Give a crown or a boulder more frames than a feather or a hat. (common practice) [S69]
112. Set contrast at the blocking stage: decide which moves are 2 frames and which holds are 30 before polishing anything. (common practice) [S32]
113. Exaggerate first and pull back later. A dull move is harder to repair than an overdone one. (common practice) [S50]
114. Pick a house family of lengths, for example 2 frames (pop), 4 (snap), 8 (move), 12 (travel), and holds of 12, 24 and 36. A fixed set makes the film feel like one hand made it. (my own derivation from rule 47)
115. A quick move followed by a long hold reads better on a phone than a slow move: the picture is still for most of its time on screen, and still pictures are the ones people read. (my own derivation) [S63]

## F. Sync to the voice: how early, how tight

116. Put the picture accent 1 to 2 frames BEFORE its sound. This is the standard animators' rule for mouths and it carries over to any accent. (common practice) [S5][S45]
117. A mouth that opens and closes exactly on the frames of the sound will seem slightly late. Exact is not the same as in sync. (common practice) [S5][S45]
118. Eric Larson of Disney noted that two frames early is usual but not a law: sometimes dead-on syncs better, and an arm gesture often goes 1 to 2 frames ahead of the body, which is itself 1 to 2 frames ahead of the words †. (named director/animator †)
119. The broadcast research agrees with the direction: viewers notice sound arriving 45 ms before its picture, but tolerate sound arriving up to 125 ms after. Picture-first is forgiven almost three times more than picture-late. (study) [S6]
120. So a picture 1 frame LATE is already at the edge of notice, while a picture 3 frames EARLY is only just at the edge. Safe window for hard accents: 0 to 3 frames early, never late. (my own derivation) [S6]
121. Beyond 90 ms late or 185 ms early, viewers call the sync unacceptable. Nothing that is meant to hit a sound may be more than 2 frames late or 4 frames early. (study) [S6]
122. DISAGREEMENT between standards: ITU's limits are loose (45 / 125 ms); ATSC allows sound only 15 ms early and 45 ms late; EBU 40 and 60 ms; film practice 22 ms either way. All agree that picture-late is the worse error. (study / standards) [S12][S6]
123. Why early works: in real speech the mouth starts moving 100 to 300 ms before the voice sounds, so people are used to seeing first and hearing second. (study) [S42]
124. Sharp impacts need tighter sync than speech: a hammer blow passed as in sync only from about 75 ms sound-early to 188 ms sound-late, while a talking narrator passed over a wider span, 131 ms sound-early to 258 ms sound-late. (study, Dixon and Spitz, cited in [S20])
125. The faster the rhythm, the narrower the window: for drumming it was about 200 ms at 60 beats a minute and 150 ms at 120. A quick run of accents must be synced more tightly than a lone one. (study, cited in [S20])
126. People differ: the offset that looked "in sync" ranged across viewers from about 100 ms sound-early to 250 ms sound-late. Do not sit at the edge of the window; stay near 1 to 2 frames early. (study) [S20]
127. The brain fuses seen and heard speech over a window of roughly 150 to 450 ms, wider when the picture leads. The McGurk illusion weakens once sound leads by 60 ms or trails by 240 ms. (study) [S21][S57]
128. Closer views of a speaker make bad sync easier to notice. Close-ups need your tightest sync; wide shots forgive more. (study, cited in [S20])
129. Playback equipment adds its own drift between sound and picture. This is one more reason to sit safely on the early side. (study + my own derivation) [S6]
130. DISAGREEMENT: one teacher says a heavily stressed sound may need the mouth 6 to 8 frames ahead [S5]; everyone else says 1 to 2. I read the 6 to 8 as anticipation (start opening early) rather than moving the whole accent that far. (my own derivation)
131. Hold closed-lip shapes (M, B, P) for at least 2 frames, then open. The lips press and release a puff of air, and a 1-frame closure is not seen even in fast talk. (common practice) [S45][S46]
132. Do not move the mouth on every syllable. English runs at about 4 to 5 syllables a second, one every 5 to 6 frames, so pick the main shapes and glide over the rest. (common practice + study) [S45][S56][S42]
133. Push the mouth shapes further on the loud, stressed moments of the line. (common practice) [S45]
134. The felt "beat" of a syllable sits near the start of its vowel, not at the first consonant †. For a word like "STRike", aim at the "i", which can be several frames after the waveform begins. (study †)
135. Sort every cue into hard or soft. Hard (impacts, pops, word-highlights): 0 to 2 frames early. Soft (pose changes, gestures): 2 to 6 frames early. Scene changes may lead their sentence by more. (my own derivation from rules 119-126 and 146-149)
136. A visual can do one of three jobs: lead the words to build anticipation, land on the key phrase for emphasis, or follow the words as a reveal. Label each cue with which one it is. (common practice, one vendor guide) [S70]
137. Bring a picture in when the narrator starts naming its subject, not after the name is finished. If in doubt, slightly early beats late. (common practice, two vendor guides) [S70][S71]
138. A number on screen must arrive with the spoken number, not two seconds after. (common practice) [S70]

## G. Stressed words, gestures, eyebrows and nods

139. McNeill's rule from gesture research: the stroke of a gesture comes before or ends at the stressed syllable, and does not follow it. Land every pose accent on or just before the stress. (study) [S7]
140. In a measured lecture, 83% of gesture strokes overlapped a pitch-accented syllable. Hitting the stressed syllable is what real speakers do. (study, one speaker) [S36]
141. A gesture moved 500 ms early cost nothing in recall (0.539 against 0.551 in sync). A gesture moved 500 ms late dropped recall to 0.460, the same as having no gesture (0.443). Late movement is wasted movement. (study, 81 people) [S7]
142. The damage from lateness climbs sharply after about 400 ms. So even a soft cue may never be more than about 9 frames behind its word. (study) [S7]
143. Start the wind-up early: beat gestures whose movement began about 520 ms before the word were judged most natural, and animation researchers assume a stroke about 200 ms before the word † looks right. Begin preparation 5 to 12 frames ahead so the stroke lands on time. (study) [S7] and †
144. The brain links gesture and word automatically only when they fall within about 200 ms of each other (other work says 160 to 360 ms). Outside that, the viewer has to work to connect them. (study, cited in [S7])
145. A gesture has four parts: preparation, stroke, hold, retraction. Put the stroke on the stress, hold through the rest of the word, and retract in the gap between phrases. (study terms [S36]; the timings are my own derivation)
146. A real speaker left 870 to 1120 ms between one stroke and the next. One accent per character about every second is natural; faster than that looks like twitching. (study, one speaker) [S36]
147. Many stressed words get no gesture at all, and about 17% of strokes miss the stress. Do not gesture on every stressed word. (study) [S36]
148. Any visual beat on a word (hand flick, nod or brow) makes that word seem more stressed and the other words less so. One beat per phrase, on THE key word; a beat on the wrong word moves the emphasis to the wrong place. (study) [S35]
149. The kind of beat makes no difference to its effect. Rotate between brow, nod, hand and prop for variety. (study) [S35]
150. An eyebrow raise starts rising about 270 ms before its peak and lasts 300 to 600 ms overall. Start the brow 6 frames before the stressed word and keep it up for 7 to 14 frames. (study, five speakers) [S34]
151. DISAGREEMENT on brows: one study found raises on average 63 ms from the nearest pitch accent but with a huge spread (458 ms); another found brow action in the 250 ms before the key word; a third found no synchrony at all. Brows are forgiving: 6 frames either way will pass. (study) [S34]
152. Brows tend to go up when the voice's pitch goes up and down when it falls. On a rising question, raise them. (study, Bolinger's observation) [S35]
153. When the stressed syllable is the last in its phrase, gesture and pitch peaks come earlier †. At sentence ends, land the accent a little early, not on the dying tail of the word. (study †)
154. Our narrator is off screen, so a "gesture" here is any pose pop, prop move or graphic accent on a figure. Treat every one of them by the gesture rules above. (my own derivation)
155. When a character speaks a short line, flap the mouth at the speech rhythm (2 to 7 open-closes per second, typically 4 to 5), and close it on the M, B, P sounds. (study + my own derivation) [S42][S46]

## H. On-screen text, labels and captions

156. Words and their pictures must arrive together: in eight out of eight tests people learned better when narration and animation were simultaneous rather than one after the other (median effect d = 1.31, very large) †. (study †)
157. That effect shrinks when the out-of-step pieces are short †. A couple of frames either way is harmless; a label a whole sentence late is not. (study †)
158. Start a text on the first frame of its audio, or within 1 to 2 frames of it. (common practice, industry standard) [S30]
159. Putting rules 119 and 158 together: start a label 0 to 2 frames before the vowel of its word, never after. (my own derivation)
160. Never show a text for less than 20 frames, and use that minimum only for one or two words. (common practice, industry standard) [S30]
161. Leave a text up at least 12 frames after its spoken word has ended, if nothing replaces it. (common practice, industry standard) [S30]
162. Between two texts leave exactly 2 frames, or else 12 frames or more. Gaps of 3 to 11 frames read as a flicker. (common practice, industry standard) [S30]
163. Reading load: no more than 20 characters a second for adults (17 for children), 42 characters a line, two lines. (common practice, industry standard) [S29]
164. People read silently faster (about 300 words a minute in the classic measurements) than our narrator speaks (156 to 180). A label of up to about three words is read inside the time those words are spoken; longer labels fall behind the voice. (study + my own derivation) [S51]
165. At 3 words a second each word gets only 8 frames, far below the 20-frame minimum for a text. So do not flash single words alone; keep the phrase on screen and move a highlight through it. (my own derivation) [S30]
166. In one test (captions on AR glasses, a different setting) a karaoke-like moving highlight beat one-word-at-a-time, single-line and multi-line captions for understanding †. This supports rule 165 but is not proof for video. (study †)
167. Near a cut: if a text is due within 12 frames after a cut, start it on the cut's first frame; end a text 2 frames before a cut, or carry it at least 12 frames past. A text that pops in 3 to 11 frames after a cut looks like an error. (common practice, industry standard) [S30]
168. For a text that fades in or out, time it from the middle of the fade. (common practice, industry standard) [S30]
169. Holding time is reading time: a familiar object about 1 second, an old photograph about 4, a chart about 8. A map or diagram needs far longer than a doodle. (common practice, one vendor guide) [S70]
170. Keep evidence (a date, a map, a number) on screen past the sentence that introduced it if the next sentence is still about it. (common practice) [S70]
171. Make the label and the caption-word highlight change on the same frame. Two text events 3 to 10 frames apart split the eye and fall in each other's blind spot (rule 196). (my own derivation)
172. Do not move other things while a key text must be read. Motion pulls the gaze, and viewers follow only a few items. (study + my own derivation) [S26][S54]

## I. Rhythm and pacing across the Short

173. Think of the whole Short as music with highs and lows, fast and slow. Constant speed feels flat because nothing is fast unless something else is slow. (named director/animator: Tartakovsky) [S16]
174. In real films shot lengths rise and fall in waves as scene types alternate. Plan fast passages and slow passages, not an average. (study: Barry Salt) [S55]
175. DISAGREEMENT: James Cutting's team reported that Hollywood shot lengths have drifted toward a natural attention pattern called 1/f; Barry Salt replies that shot lengths are forced by dialogue and action, not chosen for attention. Both agree that variation, not sameness, is normal. (study) [S54][S55]
176. Even the fastest-cut features bottom out at about 1.5 seconds average per shot. Our 1.6-second change rate is at that limit, so most changes must be moves, pops and pose swaps inside a shot. (study + my own derivation) [S55]
177. DISAGREEMENT on speed and retention: creator advice says change something every 1 to 2 seconds, or every 4, or every 5 to 7 †; a study of Facebook brand Reels found pacing made little difference and slower pacing kept 7.8% more viewers at 30 seconds. Fast is a style choice, not a proven need. (study, one platform) [S67]
178. In narration-led videos one tool-maker measured a median scene of 3.62 seconds across 4,412 scenes, with 81% under 6 seconds. A 1 to 5 second shot range is normal for this kind of film. (study, vendor data) [S70]
179. Find the voice's pulse. English stress falls about every 2 to 3 syllables, so at this speed expect a stressed syllable roughly every 12 to 18 frames (80 to 120 beats a minute). Measure your own track; this is an estimate. (my own derivation) [S56]
180. Run that pulse as an invisible meter: most moves on stresses, none between, and the gaps as rests. (named director/animator: rule 33) [S65]
181. Save the off-beat for surprises: put the gag hit between two stresses, where nothing was expected. (named director/animator: rule 34) [S62]
182. Editors warn that cutting on every beat gets monotonous and looks like a music video; a cut a few frames before or after the beat often feels more natural. (common practice) [S43]
183. Editors on forums report that a cut 6 to 12 frames late makes a scene feel gentler †. Late for calm, early for urgency. (common practice †, weak)
184. Walter Murch ranks the reasons for a cut: emotion first (51%), story (23%), rhythm (10%), eye position (7%), flat-screen layout (5%), 3D space (4%). The order matters more than the numbers: never trade the story point for a neat rhythm. (named director/animator) [S33]
185. Murch: a blink marks the end of a thought, and a cut belongs where a blink would fall. Cut at the end of a clause, not in mid-word. (named director/animator) [S33][S54]
186. Viewers blink together at low-information moments †. Give them one such moment (a plain, calm hold) every few seconds, or they will take it during something important. (study † + my own derivation) [S54]
187. After a dense run of three or four quick changes, give one longer hold. That is the "slow" in fight-fight-fight-slow. (named director/animator: Tartakovsky) [S16]
188. Build toward the end: start high and go higher. Raise the rate of change approaching the climax, then stop dead on the final image. (named director/animator: Clampett + my own derivation) [S64]
189. A run of shots of equal length reads as one unit, a montage. Use equal lengths for a list, then break the pattern to end the list. (study: Salt's Rocky IV note + my own derivation) [S55]
190. Shorts need quicker changes and earlier reveals than long videos, which need holds and quiet scenes. Show the hook picture in the first second. (common practice) [S70]
191. Bill Wurtz gives some topics a single second and punctuates with tiny jingles †. A one-second item works if it holds one idea and is clearly closed off before the next. (named director/animator †)
192. Calculate each cue's frame from its own time stamp. Adding a fixed frame interval over and over drifts off the audio (11 frames per beat at 128 beats a minute slips a quarter of a frame every beat) †. (common practice †)

## J. Timing with no music: the voice is the score

193. Record the voice first and let it set all timing. Kurzgesagt, the Clampett unit and Kricfalusi all cut pictures to a finished track. (named director/animator) [S47][S65]
194. The words' lengths are fixed; your freedom is in the action around them. Mayerson left dialogue sheets blank and timed everything else. (named director/animator) [S2]
195. Have the line read as a performance, not flat, so the timing you plan to is the real one. Listen for where it drags and trim before animating. (common practice) [S72]
196. A gap under half a second in the voice is treated as continuous speech by subtitle standards. So only a pause of 12 frames or more is a real hole for a silent gag; smaller gaps hold a pop at most. (common practice + my own derivation) [S30]
197. Listeners take a longer silence as a bigger break in the talk. Put scene changes on the long pauses and pose changes on the short ones. (study) [S36]
198. Scenes with no talk at all get the strongest audience reactions, says Tartakovsky. If the edit allows, open a short silent hole for the best sight gag. (named director/animator) [S16]
199. If the narrator gives no pause before the punch word, try adding 6 to 12 frames of silence in the edit, and test both versions: the research on that pause is split (rule 52). (my own derivation)
200. A sound effect can stand in for a drawing: the right noise suggests an action that was never animated. (common practice) [S72]
201. With no music to hide behind, a picture move on every word turns the voice into a click track. Leave about half the stressed words with no picture change. (my own derivation) [S36][S68]

## K. Perception limits: what the eye can actually take

202. People can spot a picture they were told to look for when it flashes for 13 ms. That is detection of something expected; it does not mean a new picture is understood in one frame. (study) [S13][S63]
203. Naming what a fresh picture shows takes about 900 ms, and sorting it into a category about 600 ms. Budget a second for anything unfamiliar. (study) [S63]
204. For memory: at 250 ms per picture only half are recalled; the viewer needs about 500 ms of thinking time; at 1 second recall is good; at 2 seconds it is over 90%. (study) [S63]
205. Thinking time does not need the picture to stay: 173 ms of picture followed by 827 ms of blank did nearly as well as a full second of picture. A fast pop followed by calm is remembered. (study) [S63]
206. A flash followed at once by another flash is lost: adding a blank after each 110 ms picture lifted recall from 20% to 84%. Never chain two new pictures back to back. (study) [S63]
207. A new meaningful picture can wipe out the one before it for up to half a second or more. Leave 12 frames after a key image before the next new image. (study) [S63]
208. After the viewer catches one important thing, a second arriving 200 to 500 ms later (5 to 12 frames) is often missed. Put two key things on the same frame, or 12 or more frames apart, never in between. (study) [S25]
209. The eye makes 3 to 4 looks a second, each 250 to 400 ms, and needs 100 to 140 ms to choose the next target. In a 1-second shot the viewer gets two or three looks, so offer at most two or three things to look at. (study + my own derivation) [S63][S53][S13]
210. After a cut, viewers' eyes scatter and then regroup, and one in four ordinary cuts is not even noticed. Do not start a small pop-in in the first 6 to 8 frames after a cut unless it sits exactly where the eye already was. (study + my own derivation) [S53][S19]
211. A cut is missed more often (one in three) when it lands on a sudden start of motion. To hide a cut, cut on movement; to make a comic smash cut felt, cut from stillness to stillness. (study + my own derivation) [S19]
212. A blank of only 67 to 80 ms between two versions of a picture hides the change, and background changes are noticed least. Do not swap a prop across a cut and expect anyone to see it. (study) [S27][S63]
213. Things appearing are noticed far more than things vanishing, and brand-new objects most of all. Reveal by pop-in in mid-shot; if a removal matters, animate it as an action. (study) [S27]
214. People follow about four moving things at once (from 1 to 6 by person) and lose track of which is which. Move at most three at a time, and only one when it carries the joke. (study) [S26]
215. Tracking fails when things pass the same spot more than about three times a second, even slowly. Do not criss-cross moving pieces. (study) [S26]
216. A blink costs the viewer roughly 400 ms of picture †. Anything on screen for less than 12 frames will be missed entirely by some viewers. (study † + my own derivation)
217. Avery's 5 frames (208 ms) matches the length of one short look. It is a floor for noticing, not for understanding. (named director/animator + my own derivation) [S1][S63]
218. Small screens suit close-ups and simple poses; that is why Hanna-Barbera chose close-ups and talk for television. On a phone, prefer a big face change to a small body move. (named director/animator) [S39]

## L. Planning tools, and how to write timing so another person or a program can follow it

219. A bar sheet is a strip of musical bars with the action, dialogue and effects written under each bar: a whole film's rhythm on a few pages. Make one line per sentence of narration. (named director/animator) [S2][S3][S62]
220. An exposure sheet has one line per frame, a heavier line every 8 frames (three blocks to a second), the dialogue broken into sounds on the frames where they occur, one column per layer, and a camera column. (common practice) [S41]
221. Build a "word sheet" for every Short: each word with its start frame, the frame of its stressed vowel, and its end frame, with pauses listed as their own rows. Every cue is then written against a word. (my own derivation) [S41]
222. Number the beats. The analyst who rebuilt Warner bar sheets found numbering essential for writing them. (common practice) [S62]
223. Use fixed short codes on the sheet. Jones wrote codes such as ANT (anticipate) and BAL (balance) on his exposure sheets, and new animators had to learn them †. (named director/animator †)
224. Make an animatic to the real voice before building anything. Hanna and Barbera shot their story sketches as a timed "pose reel" †; Kricfalusi cuts boards to the track. (named director/animator) [S65][S72] and †
225. Show the animatic to someone who does not know the story, and note where they laugh and where they drift. (common practice) [S72]
226. Before placing pictures, mark the sync anchors on the script: people, dates, places, numbers, actions, contrasts, reveals. (common practice) [S70]
227. Write each cue the same way: WHAT changes; ANCHOR word and syllable; OFFSET in frames (minus = early); LENGTH of the move in frames; EASE; HOLD until which word. Example: "crown pops onto head | 'KING', vowel | -2 | 3 | overshoot | hold to 'however'". (my own derivation)
228. Give eases as numbers, as the take tutorial does (33% out of rest, 90% into the anticipation, straight line into the accent, 70% into the settle), so a program can reproduce them. (common practice) [S15]
229. Fix timing centrally before work is shared out. Mayerson did this so that several animators would keep one pace. (named director/animator) [S2]
230. Review in five passes: is it the right picture, entry timing, events inside the shot, hold time, exit timing. Fix a wrong picture or wrong shot boundary before polishing any motion. (common practice, one vendor guide) [S70]
231. Test doubtful cues by nudging: move the cue 2 frames earlier, then 2 later, watch each at normal speed, keep the best. This is Avery's frame-trimming in modern form. (common practice) [S70][S38]
232. Never slow a move down to fill narration. If the words outlast the pictures, add a real event or cut words. (common practice) [S70]
233. Tap along to the voice track and mark the taps; that gives the pulse without any music. (named director/animator: Mayerson's metronome habit, adapted) [S2][S62]

## M. Common timing mistakes

234. Everything on the beat. Early sound cartoons did it and it looked mechanical; the fix is a hidden meter with off-beat surprises. [S65][S62][S68] (named director/animator)
235. Every move the same length and the same ease. Without contrast there is no fast and no slow. [S32][S16] (common practice)
236. No holds: poses replaced before they are read, faces snapping back to neutral. Add 8 to 10 frames. [S31] (named director/animator)
237. Dead holds by accident: a frozen figure where life was intended. [S32][S59] (common practice)
238. The punch arriving before the set-up has been read (under about 12 frames of set-up picture). [S63] (study + my own derivation)
239. The reaction starting with or before the cause. [S62] (named director/animator)
240. Pictures late on the voice. Late by 400 to 500 ms is as bad as no picture; late by even 1 to 2 frames is visible on hard accents. [S7][S6] (study)
241. Sync placed exactly on the sound and therefore feeling late. [S5][S45] (common practice)
242. Takes that ease in slowly and so never read as takes. [S1] (named director/animator)
243. Anticipation too small or too short: the audience is not warned and misses the action. [S62] and † (common practice)
244. Motion running while the key word or label has to be read. [S26] (my own derivation)
245. More than three things moving at once, or pieces crossing each other's paths. [S26] (study)
246. A second important pop 5 to 12 frames after the first, or a small pop just after a cut. [S25][S19] (study + my own derivation)
247. New picture straight onto new picture with no calm in between. [S63] (study)
248. Text on screen under 20 frames, or text gaps of 3 to 11 frames. [S30] (common practice)
249. A beat gesture on the wrong word, or on every stressed word. [S35][S36] (study)
250. A repeated gag kept going after its strongest repeat. [S38] (named director/animator)
251. Talk with nothing funny to look at. [S61] (named director/animator)
252. Rushing so there is no room for a sound or a reaction to land. [S16] (named director/animator)
253. A pause that pleases the maker but only confuses the viewer; test it. [S50] (common practice)
254. Cues placed by repeating a frame interval, drifting off the voice. † (common practice)

---

## Disagreements between sources, in one place

- **Is there a pause before a punchline?** Comedy teaching says yes [S11][S66]; measured joke-telling says no significant pause or change of speed †; a 2026 stand-up study says timing features predict laughs †. (Rules 50-53.)
- **How far should the picture lead?** 1 to 2 frames [S5][S45]; "not always, sometimes dead-on" (Larson †); 6 to 8 frames for heavy stress [S5]; gestures up to 500 ms early are fine [S7]. These fit together if hard accents lead by 0 to 2 frames and wind-ups start much earlier. (Rules 116-135, 143.)
- **How tight must sync be?** ITU 45 / 125 ms [S6]; ATSC 15 / 45 ms; EBU 40 / 60 ms; film 22 ms [S12]. All say picture-late is worse.
- **Minimum hold:** 4 frames †, 5 frames (Avery [S1]), 8 frames †, "add 8 to 10" (Williams [S31]), 12+ deliberate (Jones [S37]). (Rule 105.)
- **Eyebrows and stress:** aligned on average [S34]; just before the word [S34]; not aligned at all (Berger and Zellers, cited in [S34]). (Rule 151.)
- **Does fast pacing hold viewers?** Creator advice says yes †; Reels data says it barely matters and slower was slightly better [S67]. (Rule 177.)
- **Shot length and attention:** Cutting's 1/f claim [S54] against Salt's reply [S55]. (Rule 175.)
- **On the beat or off it?** Flow comes from being on the beat [S65]; surprise and a natural feel come from being off it [S62][S43]. (Rules 180-183.)
- **Does visible speech really lead the voice by 100 to 300 ms?** Reported by [S42] for lip consonants only; I looked for the known rebuttal (Schwartz and Savariaux) but could not open it.

---

## Pages actually read (opened and content returned)

- S1. Cartoon Brew - A Thrilling Tour Through The History Of Wild Takes In Animation - https://www.cartoonbrew.com/classic/a-thrilling-tour-through-the-history-of-wild-takes-in-animation-243744.html
- S2. Mayerson on Animation - Bar Sheets and Metronomes - https://mayersononanimation.blogspot.com/2006/08/bar-sheets-and-metronomes.html
- S3. Animation Resources - Technique: Musical Timing Rediscovered - https://animationresources.org/technique-musical-timing-rediscovered
- S4. John K Stuff - Timing Story to Melody - https://johnkstuff.blogspot.com/2009/05/timing-story-to-melody.html
- S5. Animation Apprentice - Why Lipsync Should Be Two Frames Ahead - https://animationapprentice.blogspot.com/2022/04/why-lipsync-should-be-two-frames-ahead.html
- S6. ITU-R Recommendation BT.1359-1, Relative timing of sound and vision for broadcasting (full PDF) - https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1359-1-199811-I!!PDF-E.pdf
- S7. Nirme et al. 2024 - Early or synchronized gestures facilitate speech recall - https://pmc.ncbi.nlm.nih.gov/articles/PMC11002957/
- S8. Game Developer - Opinion: Designing Animation For Speed (Tim Borrelli) - https://gamedeveloper.com/art/opinion-designing-animation-for-speed
- S9. Steven Greydanus - Silence speaks: A Cartoon Critic essay - https://greydanus.substack.com/p/silence-speaks-a-cartoon-critic-essay
- S10. Tralfaz - Catapulting to Failure - https://tralfaz.blogspot.com/2024/10/catapulting-to-failure.html
- S11. Wikipedia - Comic timing - https://en.wikipedia.org/wiki/Comic_timing
- S12. Wikipedia - Audio-to-video synchronization - https://en.wikipedia.org/wiki/Audio-to-video_synchronization
- S13. MIT News - In the blink of an eye (13 ms picture detection) - https://news.mit.edu/2014/in-the-blink-of-an-eye-0116
- S14. Wikipedia - Saccadic masking - https://en.wikipedia.org/wiki/Saccadic_masking (read; not used for any number)
- S15. School of Motion - How to Animate Character Takes - https://www.schoolofmotion.com/blog/how-to-animate-character-takes
- S16. Cartoon Brew - Primal creator Genndy Tartakovsky: "Animation Is Too Fast. I Wanted To Slow Things Down" - https://www.cartoonbrew.com/interviews/primal-creator-genndy-tartakovsky-animation-is-too-fast-i-wanted-to-slow-things-down-184158.html
- S17. AV Club - Genndy Tartakovsky walks us through the defining moments of his career - https://www.avclub.com/genndy-tartakovsky-walks-us-through-the-defining-moment-1838893448 (read; text holds no timing statements, the content is in a video)
- S18. Full Frontal - Animation fundamentals: timing and spacing - https://fullfrontal.moe/animation-fundamentals-timing-and-spacing/
- S19. Smith and Henderson - Edit Blindness (abstract page), Journal of Eye Movement Research - https://bop.unibe.ch/JEMR/article/view/2264
- S20. Eg and Behne 2015 - Perceived synchrony for realistic and dynamic audiovisual events - https://pmc.ncbi.nlm.nih.gov/articles/PMC4451240/
- S21. fMRI study of asynchronous audiovisual speech (temporal window 150-450 ms) - https://pmc.ncbi.nlm.nih.gov/articles/PMC2818746
- S22. Creator Handbook - article on OverSimplified and Bill Wurtz - https://www.creatorhandbook.net/?p=4579
- S23. Wikipedia - Smear frame - https://en.wikipedia.org/wiki/Smear_frame
- S24. Wikipedia - The Dover Boys - https://en.wikipedia.org/wiki/The_Dover_Boys
- S25. Wikipedia - Attentional blink - https://en.wikipedia.org/wiki/Attentional_blink
- S26. Wikipedia - Multiple object tracking - https://en.wikipedia.org/wiki/Multiple_object_tracking
- S27. Wikipedia - Change blindness - https://en.wikipedia.org/wiki/Change_blindness
- S28. Wikipedia - Rapid serial visual presentation - https://en.wikipedia.org/wiki/Rapid_serial_visual_presentation (read; contained no numbers)
- S29. Netflix - English Timed Text Style Guide - https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-Timed-Text-Style-Guide
- S30. Netflix - Timed Text Style Guide: Subtitle Timing Guidelines - https://partnerhelp.netflixstudios.com/hc/en-us/articles/360051554394-Timed-Text-Style-Guide-Subtitle-Timing-Guidelines
- S31. Animation Apprentice - Why Animators Should Hold Their Poses - https://animationapprentice.blogspot.com/2025/08/why-animators-should-hold-their-poses.html
- S32. anim.works - Art of the Hold - https://anim.works/?p=25924
- S33. PremiumBeat - Cutting on the Blink: Editing Tips from Walter Murch - https://www.premiumbeat.com/blog/cutting-on-the-blink-editing-tips-from-walter-murch
- S34. Study of eyebrow raises and pitch in talk-show speech - https://pmc.ncbi.nlm.nih.gov/articles/PMC9854528
- S35. Swerts and Krahmer 2007 - Acoustic Effects of Visual Beats (full PDF) - https://www.isca-archive.org/avsp_2007/swerts07_avsp.pdf
- S36. Shattuck-Hufnagel and Ren 2018 - prosodic timing of non-referential gestures - https://pmc.ncbi.nlm.nih.gov/articles/PMC6137092
- S37. Reg Hartt's Cineforum - Chuck Jones interview - https://reghartt.ca/cineforum/?p=39962
- S38. Wikipedia - Tex Avery - https://en.wikipedia.org/wiki/Tex_Avery
- S39. Wikipedia - Limited animation - https://en.wikipedia.org/wiki/Limited_animation
- S40. Wikipedia - Rule of three (writing) - https://en.wikipedia.org/wiki/Rule_of_three_(writing)
- S41. Wikipedia - Exposure sheet - https://en.wikipedia.org/wiki/Exposure_sheet
- S42. Chandrasekaran et al. 2009 - The Natural Statistics of Audiovisual Speech - https://pmc.ncbi.nlm.nih.gov/articles/PMC2700967
- S43. PremiumBeat - How to Edit a Film to Music Without It Becoming a Music Video - https://www.premiumbeat.com/blog/how-to-edit-a-film-to-music-without-it-becoming-a-music-video
- S44. Nielsen Norman Group - Executing UX Animations: Duration and Motion Characteristics - https://www.nngroup.com/articles/animation-duration/
- S45. Pluralsight - Proven Tips for Animating Believable Lip Sync - https://www.pluralsight.com/resources/blog/software-development/proven-tips-animating-believable-lip-sync
- S46. Escape Studios Animation - Why Animators Hold Ms Bs Ps for Two Frames - https://escapestudiosanimation.blogspot.com/2025/02/why-animators-hold-ms-bs-ps-for-two.html
- S47. Kurzgesagt - Our video process - https://kurzgesagt.org/youtube/
- S48. Gigazine - summary of "How to Make a Kurzgesagt Video in 1200 Hours" - https://www.gigazine.net/gsc_news/en/20200217-science-animation-making/
- S49. Cartoon Brew - Video essay on Rick and Morty's animation - https://www.cartoonbrew.com/video-essay/video-essay-why-the-animation-on-rick-and-morty-needs-to-change-208756.html (read; nothing on timing)
- S50. Prolific Studio - Timing in Animation - https://prolificstudio.co/blog/timing-in-animation/
- S51. Wikipedia - Words per minute - https://en.wikipedia.org/wiki/Words_per_minute
- S52. Wikipedia - Backward masking - https://en.wikipedia.org/wiki/Backward_masking (read; no usable numbers)
- S53. Hutson et al. - eye movements and comprehension in film ("tyranny of film") - https://pmc.ncbi.nlm.nih.gov/articles/PMC5698392
- S54. Scientific American - The Innate Irresistibility of Film - https://www.scientificamerican.com/blog/literally-psyched/the-innate-irresistibility-of-film/
- S55. Cinemetrics - Barry Salt's comments on "Attention and the Evolution of Hollywood Film" - https://cinemetrics.uchicago.edu/article/7026830d-73a7-4b27-b8fe-41ebe823589b
- S56. Wikipedia - Speech tempo - https://en.wikipedia.org/wiki/Speech_tempo
- S57. Wikipedia - McGurk effect - https://en.wikipedia.org/wiki/McGurk_effect
- S58. School of Motion - Pose to Pose Character Animation in After Effects - https://www.schoolofmotion.com/blog/pose-to-pose-character-animation-after-effects
- S59. 80 Level - Valve animator talks about hitting poses in animation - https://80.lv/articles/valve-animator-talks-about-hitting-poses-in-animation/
- S60. Wikipedia - Subtitles - https://en.wikipedia.org/wiki/Subtitles (read; no usable numbers)
- S61. Illustration History - Hanna-Barbera: The Architects of Saturday Morning - https://illustrationhistory.org/essays/hanna-barbera-the-architects-of-saturday-morning
- S62. Toonamir - Musical Timing 2 (from a master's thesis; frame studies of Buckaroo Bugs and The Mechanical Monsters) - https://toonamir.blogspot.com/2011/09/musical-timing-2-from-masters-thesis.html
- S63. Mary Potter 2012 - Recognition and memory for briefly presented scenes, Frontiers in Psychology - https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2012.00032/full
- S64. Uncle Eddie's Theory Corner - Milt Gray's Clampett article, conclusion - https://uncleeddiestheorycorner.blogspot.com/2008/08/milts-clampett-article-conclusion.html
- S65. John K Stuff - April 2006 archive (what cartoon directors do; timing to music; Jones's takes) - https://johnkstuff.blogspot.com/archives/2006_04_01_johnkstuff_archive.html
- S66. Creative Standup - 4 Ways to Use Pauses in Your Stand-Up Comedy - https://creativestandup.com/4-ways-to-use-pauses-in-your-stand-up-comedy/
- S67. Emplifi - analysis of pacing and retention in Facebook brand Reels - https://emplifi.io/?p=23678
- S68. Wikipedia - Mickey Mousing - https://en.wikipedia.org/wiki/Mickey_Mousing
- S69. Wikipedia - Twelve basic principles of animation - https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation
- S70. OverseerOS - How to Sync Visuals to Voiceover - https://www.overseeros.com/blog/how-to-sync-visuals-to-voiceover
- S71. Skillground - Perfect sync narration - https://skillground.com/en/blogg/perfect-sync-narration
- S72. StudioBinder - How to Make an Animatic - https://www.studiobinder.com/blog/how-to-make-an-animatic

### Seen only as search-result summaries (page blocked, a PDF that would not open, or not fetched) - marked † in the rules

- Senses of Cinema, Rick Thompson's tribute to Chuck Jones (the 13-frame fall-to-puff figure) - https://www.sensesofcinema.com/?p=6179 (403)
- Boing Boing, The other side of Chuck Jones (the one-frame quote) - https://boingboing.net/2010/03/25/the-other-side-of-ch.html (403)
- Attardo and Pickering 2011, Timing in the performance of jokes, Humor (no pause before punchlines) - https://www.degruyterbrill.com/document/doi/10.1515/HUMR.2011.015/pdf (405)
- 2026 CogSci paper on 828 Chinese stand-up performances - https://ppyyqq.github.io/static/publications/cogsci26_talkshow/paper.pdf (PDF unreadable)
- Mayer, temporal contiguity principle, Multimedia Learning (d = 1.31, 8 of 8) - Cambridge University Press chapter pages
- Eric Larson's dialogue notes (accents 1 to 2 frames ahead, "not a rule") - Scribd document, only a stub visible
- Wang and Neff 2013, gesture and prosody alignment (assumed -0.2 s) - https://www.cs.ucdavis.edu/~neff/papers/ProsodyAlignment_WangNeff_2013 (PDF unreadable)
- Nakano et al. 2009, blink synchronisation (about 400 ms lost per blink; listener blinks 0.25 to 0.5 s after speaker) - https://pmc.ncbi.nlm.nih.gov/articles/PMC2817301 (browser check)
- P-centre literature (beat of a syllable near vowel onset) - Cambridge core reader page (404)
- AR captioning study, karaoke-like captions - https://arxiv.org/pdf/2501.02233 (too large)
- Whitaker and Halas, Timing for Animation (prepare / act / react; hold = reading time) - O'Reilly and AWN excerpt pages (403)
- Esteve-Gibert et al., head nod timing and phrase position - search summary only
- Michael Barrier, Hollywood Cartoons excerpts; Cartoon Research on Jones's exposure-sheet codes and the Hanna-Barbera pose reel - search summaries only
- Wikipedia on Bill Wurtz (topics for one second, jingles); forum advice on late cuts; a vendor note on frame-rounding drift; a creator-advice set on "pattern interrupts"; a Renderosity forum post and a Scribd document on minimum holds; an Animation Mentor post on testing 4 extra frames - search summaries only

---

## Honest notes on gaps

1. **Modern cut-out and Flash comedy (South Park, Total Drama, Wander Over Yonder, Gravity Falls, Rick and Morty):** I found no page giving frame counts or stated timing rules for any of them. Searches returned production trivia only. Nothing in this file is sourced from those shows; the snap-and-hold numbers come from The Dover Boys, a take tutorial and usability guidance. Someone should step through a few clips frame by frame.
2. **YouTube animators (OverSimplified, Sam O'Nella, TheOdd1sOut, Jaiden Animations, Casually Explained, Kurzgesagt, Bill Wurtz):** only general descriptions were available (OverSimplified's bait-and-switch and background gags; Kurzgesagt's voice-first process; Wurtz's one-second topics). No source measured how they hit words. Rules 65, 66, 191 and 193 are the only ones touching them, and their timing parts are my derivation. A frame count of two or three of their videos would fill this.
3. **Chuck Jones's exact numbers:** the famous 13 frames comes from one secondary article I could not open; the Barrier interviews and Jones's own books were not reachable. Treat rule 12 as "reported".
4. **Richard Williams and Whitaker/Halas:** the two standard books on timing and takes are not on the open web. Their rules appear here only at second hand.
5. **Delayed reaction, staggered group reactions, the button, the blink before a realisation:** no source gave any duration. Rules 73, 93-97 are reasoning from eye-fixation and blink research and are flagged as such.
6. **Pause before the punchline:** I could not open either study, so the disagreement in rule 52 rests on search summaries.
7. **Word-by-word captions:** no study on short-form video captions was found. The only evidence is one AR-glasses study (unread) plus subtitle standards written for film and TV, which may be too cautious for Shorts.
8. **Attention after a cut:** I found that gaze scatters and regroups after cuts, but no page gave the recovery time in milliseconds. The 6 to 8 frame figure in rule 210 is my estimate from fixation length.
9. **Sync tolerances** were all measured on real talking heads, hammers and drums, not on cartoon pops. They are the best available guide, not a direct measurement of this format.
10. **Gesture phase durations** (how long preparation, hold and retraction last) were not reported in any paper I could open.
11. **Retention versus pace on Shorts:** only one data set (Facebook brand Reels) was found, and it does not define "slow". The team's own 1.6-second rule is neither confirmed nor contradicted by research.
12. Several pages I opened turned out to hold nothing useful (S14, S17, S28, S49, S52, S60); they are listed for honesty, not as support.
13. All the frame conversions assume 24 frames a second. If the Shorts are rendered at 30, keep the millisecond figures and recalculate the frames.
