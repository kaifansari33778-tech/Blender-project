# 02 - Motion design and cut-out animation technique, with numbers

Research file for the Choreographer. Built from pages actually read on the open web (list at the end). Written for a team that draws every frame in Python from positions, rotations, scales, opacity and pose swaps of flat cut-out pieces, in 9:16, at 30 or 60 fps, with shots of 1 to 5 seconds.

## How to read the tags

Every rule ends with a strength tag and a short source name.

- **(official guideline)** - published by a platform or standards body (Material Design, IBM Carbon, Microsoft Fluent, Apple, W3C/WCAG, Netflix timed-text guide, Android/Remotion/GSAP/Motion documentation).
- **(named practitioner)** - a named working designer, animator, studio or school (Nielsen Norman Group, Val Head, Josh Comeau, Dan Ebberts, School of Motion, Disney's principles, Vlambeer-style game-feel writers, UX in Motion).
- **(common tutorial practice)** - repeated in tutorials and forum answers, no single authority.
- **(my own derivation)** - my arithmetic or my adaptation of a sourced rule to this kind of video. Treat as a starting value to test, not as fact.

Frame conversions used throughout: 1 frame = 33.3 ms at 30 fps and 16.7 ms at 60 fps. 100 ms = 3 frames at 30 fps = 6 frames at 60 fps.

---

## 1. First principles: purpose and hierarchy of motion

1. Give every move a job: show where to look, what changed, or how hard something hit. Motion that does none of these competes with the story. (official guideline - Carbon: motion should be "purposeful, responsive, meticulous, unobtrusive"; UX in Motion: motion is behaviour, not decoration)
2. Build one clear focal path in one direction per beat. Scenes where many elements move at once or cross paths have no focal point and the viewer does not know where to look. (official guideline - Material 1 choreography)
3. Sort every mover in a shot into three ranks: hero (one item; largest, longest, strongest easing, may overshoot), support (quicker, smaller, no bounce) and ambient (loops so small they are felt, not watched). This is how you get a hierarchy instead of noise. (my own derivation, from Carbon's productive/expressive split and Material's focal-point rule)
4. Use the shortest duration that is not jarring. Animations that are too long are far more common than ones that are too short, and long ones read as delay. (named practitioner - Nielsen Norman Group)
5. Never give everything one fixed duration such as 200 ms. Work in ranges: small change at the short end, large travel or bouncy easing at the long end. (named practitioner - Val Head)
6. The more often the viewer sees a move, the shorter and plainer it must be. Caption word-pops that happen 100 times a video must be the fastest, least decorated motion in it; the once-per-video hero reveal can be rich. (named practitioner - Nielsen Norman Group, applied)
7. Keep two styles and do not mix them up: "productive" (fast, subtle, for routine things) and "expressive" (slower, more character, reserved for occasional important moments). (official guideline - IBM Carbon)
8. Check motion on a real phone. Subtle motion that reads on a desktop monitor can be missed on a small screen, so small moves need more contrast in distance or speed. (official guideline - IBM Carbon)
9. Moves that belong together must look related: same easing family and durations in a fixed ratio. Unrelated curves in one shot look like parts from different videos. (official guideline - IBM Carbon)
10. Remember three perception anchors: under about 100 ms reads as instant, about 230 ms is the average time to visually register something, and 1,000 ms is the limit of unbroken attention on one thing. Most single moves should therefore live between 100 and 500 ms. (named practitioner - Val Head, citing Nielsen Norman Group and the Model Human Processor)

## 2. Easing

11. Do not move, scale or rotate anything at constant (linear) speed between two rests. Almost nothing physical moves that way and it reads as mechanical. (official guideline - Carbon "avoid strictly linear movement"; named practitioner - Nielsen Norman Group)
12. Linear is correct in a few places only: opacity and colour fades, constant-speed things (a wheel spinning, a conveyor, a scrolling background, a rolling counter digit), and as the middle of a long move whose ends are eased. (named practitioner - Josh Comeau says linear is "rarely best"; the exceptions are my own derivation)
13. Entrances use ease-out (fast start, slow finish). The element arrives at full speed and settles, which feels responsive and lets the eye lock onto the final position. (official guideline - Material, Fluent; named practitioner - Nielsen Norman Group)
14. Exits use ease-in (slow start, fast finish). The element looks like it gathers speed to get out of the way and no time is wasted watching it leave. (official guideline - Material, Fluent; named practitioner - Nielsen Norman Group)
15. Use ease-in only when the element ends off-screen or invisible. An ease-in that stops on screen ends in a jolt, and no change of duration softens that jolt. (named practitioner - Josh Comeau; official guideline - web.dev)
16. Use ease-in-out for anything that starts and ends on screen (A to B moves, growing, shrinking) and for loops that go back and forth. (official guideline - Material "standard curve"; named practitioner - Josh Comeau)
17. Make ease-in-out asymmetric: short acceleration, long deceleration. Material's classic standard curve is cubic-bezier(0.4, 0, 0.2, 1), which is 40% influence out and 80% in when set in After Effects; symmetric curves look less natural. (official guideline - Material Design 1)
18. Material 3 pushes the same idea further: standard cubic-bezier(0.2, 0, 0, 1), standard decelerate (0, 0, 0, 1), standard accelerate (0.3, 0, 1, 1), emphasized decelerate (0.05, 0.7, 0.1, 1), emphasized accelerate (0.3, 0, 0.8, 0.15). Use the emphasized pair for hero entrances and exits. (official guideline - Material 3 tokens as published in Material Components for Android)
19. IBM Carbon gives six curves: standard productive (0.2, 0, 0.38, 0.9), standard expressive (0.4, 0.14, 0.3, 1), entrance productive (0, 0, 0.38, 0.9), entrance expressive (0, 0, 0.3, 1), exit productive (0.2, 0, 1, 0.9), exit expressive (0.4, 0.14, 1, 1). (official guideline - IBM Carbon)
20. Carbon's choice rule: standard easing when the element stays visible for the whole move, entrance easing when it appears, exit easing when it leaves for good; an element that leaves but stays nearby (a side panel) uses standard. (official guideline - IBM Carbon)
21. Microsoft Fluent uses the most extreme pair: entering cubic-bezier(0, 0, 0, 1) ("the object travelled from far away at extreme velocity"), exiting cubic-bezier(1, 0, 1, 1). Use these when you want a snap. (official guideline - Microsoft Fluent / WinUI)
22. For an element that leaves but may come straight back, Material's "sharp" curve cubic-bezier(0.4, 0, 0.6, 1) is quicker at both ends than standard. (official guideline - Material Design 1)
23. The named easing families are one idea at rising strength: sine, quad (power 2), cubic (3), quart (4), quint (5), expo. Ease-out of power p is 1 - (1 - t)^p; higher p means a faster start and a longer, softer landing. (named practitioner - Robert Penner's equations as listed on easings.net)
24. Default to ease-out cubic or quart for most entrances; go to quint or expo when you need a snappy "arrive and settle"; drop to sine or quad for slow, gentle drifts. A library default such as GSAP's power1.out (quad) is deliberately mild and professionals usually strengthen it. (official guideline - GSAP default, web.dev calls quintic ease-out "a very nice, albeit quick, ease"; the mapping is my own derivation)
25. "Easy ease" in After Effects is only a starting point; its default curve is a gentle symmetric S that is "rarely exactly what you need". Professionals reshape it so there is a burst of speed and a long settle, or a hard stop. (named practitioner - School of Motion)
26. Know the two graphs. The value graph plots the property itself against time; the speed graph plots how fast it is changing. In code the speed graph is simply value[frame] - value[frame-1]; print it when a move feels wrong. (named practitioner - School of Motion; the code check is my own derivation)
27. Speed must not jump between two chained moves unless you want an impact. A visible hitch in the middle of a move is almost always a speed discontinuity where one eased segment ends at zero and the next starts at zero. (my own derivation; Apple makes the same point that springs keep velocity continuous)
28. With simple eases, plan 200 to 500 ms; with bounce or elastic eases, plan 800 to 1,200 ms so the effect has time to settle. Shorter bouncy moves feel aggressive. (official guideline - web.dev)
29. Use bounce and elastic sparingly and only when the tone is playful. In a comedy history Short they are allowed, but for the hero item of a shot, not for every label. (official guideline - web.dev; the allowance is my own derivation)
30. Entrances should take slightly longer than exits: for example 300 ms in and 200 to 250 ms out, or Material's 225 ms entering and 195 ms leaving. The viewer needs to read what arrives, not what leaves. (named practitioner - Nielsen Norman Group; official guideline - Material Design 1)
31. Move things on arcs, not straight diagonals. Natural motion follows arcs and straight lines read as mechanical; cartoon motion that breaks strict physics often looks more right. (named practitioner - Disney's arcs principle; Nielsen Norman Group)
32. A cheap arc in code: ease x and y with different curves (for a thrown object, x near-linear and y on a parabola). Android's animation system offers the same thing as quarter-ellipse "arc above / arc below" paths. (official guideline - Android Compose ArcMode; the two-curve trick is my own derivation)
33. Ease zooms in log space, not linear scale. Scale is linear but apparent depth is exponential, so a linear scale ramp looks like it slows down as it zooms in; multiply the scale by a constant factor per frame instead. (common tutorial practice - Adobe community answer pointing to After Effects' "exponential scale")
34. Keep fades short and plain: about 110 ms for a small fade, linear or gentle ease-out. Elaborate easing on opacity is invisible and long fades look like mush. (official guideline - Carbon duration-fast-02 "micro-interactions such as fades")
35. Ease-in is the right curve for a hit: the fist, stamp or falling object accelerates all the way into contact and stops dead on the contact frame, then the reaction (shake, squash, recoil) takes over. (my own derivation, from web.dev's note that ease-in ends in a jolt)
36. A quick-in, slow-out pair feels alive: about 125 ms to react and about 450 ms to relax back. Use it for highlight states, glows and scale emphasis. (named practitioner - Josh Comeau)
37. Model motion as actions, not states: give "appear", "emphasise" and "leave" their own curve and duration instead of one setting reused for all three. (named practitioner - Josh Comeau)
38. Use stepped ("steps") easing when you want a held-pose look inside a smooth file, for example a pose that snaps rather than glides. (official guideline - GSAP steps ease exists for this)

## 3. Overshoot, bounce, settle and springs

39. An overshoot (go past the target, then settle back) reads as weight and energy; many actions do not come to a mechanical stop but go slightly beyond and ease back. Use it as the punctuation of a pop-in. (common tutorial practice - animation courses; School of Motion names "text overshooting then slamming into place")
40. The standard "back" ease-out, 1 + c3(t-1)^3 + c1(t-1)^2 with c1 = 1.70158 and c3 = 2.70158, overshoots by exactly 10% of the travel, peaking at about 58% of the duration. Its bezier approximation is cubic-bezier(0.34, 1.56, 0.64, 1). (named practitioner - Penner constant via easings.net; the 10% and 58% are my own calculation from the formula)
41. To pick your own overshoot with the back formula, peak overshoot = 4s^3 / (27(s+1)^2): s = 1.17 gives about 5%, s = 1.70 gives 10%, s = 2.16 gives 15%, s = 2.59 gives 20%. (my own derivation)
42. Working range for scale pop-ins: about 105 to 110% for labels and small icons, 110 to 115% for hero objects, up to 120% only for deliberate comedy. A game-feel source uses exactly 1.0 to 1.1 to 1.0 as its "critical hit" scale pulse. (common tutorial practice - freegamesprites game-juice guide for the 110%; the range is my own derivation)
43. One overshoot and one small undershoot is enough. In the standard After Effects overshoot expression (frequency 3 per second, decay 5) the wobble loses half its size every 139 ms and is about 5% of its start size after 600 ms. (named practitioner - Dan Ebberts' expression; the half-life is my own calculation)
44. Overshoot size should come from incoming speed: in the Ebberts expression amplitude = speed / (2 pi x frequency). A fast arrival overshoots more than a slow one, and a higher wobble frequency makes the overshoot smaller. (named practitioner - Dan Ebberts, motionscript.com)
45. A real bounce is different from an overshoot: it is a series of parabolas that get shorter and faster. The standard expression keeps 70% of the speed each bounce (elasticity 0.7) and caps at 9 bounces; use 2 or 3 visible bounces for a dropped object. (named practitioner - Dan Ebberts; the 2 to 3 is my own derivation)
46. Use overshoot (sine wobble) for things that pop, swing or are attached by something springy; use bounce (parabolas) for things that fall onto a surface. Mixing them up is why some drops look like jelly. (named practitioner - Dan Ebberts explains the two models)
47. Springs are described by stiffness (how hard it pulls, higher = faster and bouncier), damping or friction (how quickly the wobble dies, zero = wobbles forever) and mass (heavier = slower, more inertia). (named practitioner - Josh Comeau)
48. Springs are not only for bounce: with high damping they give a smooth stop that looks more natural than a bezier, especially in the last part of the move. Save springs for position, scale and rotation, not colour or opacity. (named practitioner - Josh Comeau)
49. Known spring presets (mass 1): react-spring default tension 170 / friction 26 (no visible bounce), gentle 120 / 14, wobbly 180 / 12, stiff 210 / 20, slow 280 / 60, molasses 280 / 120. Remotion's default is mass 1, damping 10, stiffness 100. (official guideline - react-spring and Remotion documentation)
50. The one number that predicts bounce is the damping ratio z = damping / (2 x sqrt(stiffness x mass)). Peak overshoot = exp(-pi z / sqrt(1 - z^2)): z = 0.4 gives 25%, 0.5 gives 16%, 0.6 gives 9.5%, 0.7 gives 4.6%, 1.0 gives none. (my own derivation from the standard damped-spring equation)
51. So: Remotion's default (z = 0.5) overshoots about 16% and peaks about 0.36 s after start (11 frames at 30 fps); react-spring "wobbly" (z = 0.45) overshoots about 20%; "gentle" (z = 0.64) about 7%; "stiff" (z = 0.69) about 5%. Pick z between 0.55 and 0.7 for a tasteful pop. (my own derivation from the published presets)
52. Material 3's own springs are almost bounce-free: damping ratio 0.9 for things that move (stiffness 1400 fast, 700 default, 300 slow) and 1.0 for effects such as colour and opacity (stiffness 3800, 1600, 800). Bounce is not the default even in an "expressive" system. (official guideline - Material Components for Android motion tokens)
53. Apple's simpler spring model uses two numbers: perceptual duration and bounce. Bounce 0 is a smooth, critically damped spring and "the most versatile"; 0.15 is barely bouncy with a brisker tail; 0.3 is a noticeable bounce; above about 0.4 is likely too much for interface use. Example durations in the talk are 0.4 to 0.6 s. (official guideline - Apple WWDC 2023 "Animate with springs")
54. Apple's order of decisions is worth copying: choose duration first for pacing, then add bounce for character, and when unsure use no bounce. Stiffness = (2 pi / duration)^2 with mass 1. (official guideline - Apple WWDC 2023; note the damping formula in the transcript summary I read was garbled, so only the stiffness relation is quoted here)
55. A spring's true settling time is unpredictable and longer than it looks; time the next beat from the perceptual duration (roughly when it first reaches the target), not from when the last wobble dies. (official guideline - Apple WWDC 2023)
56. An anticipation dip before a pop (shrink to about 90 to 95% or pull back a few pixels, then fire) prepares the eye for the action, the same way a pitcher winds up. Keep it to 2 to 4 frames at 30 fps for graphics; game attack wind-ups run 6 to 10 frames at 60 fps (100 to 167 ms) and 15 to 25 frames for huge blows. (named practitioner - Disney's anticipation principle; game numbers from the freegamesprites guide; the 90 to 95% is my own derivation)
57. A published 24 fps example of the full pattern: anticipation pose on frame 7, overshoot on frame 11, settled on frame 19. That is 4 frames from anticipation to overshoot and 8 frames to settle, a 1:2 ratio worth keeping. (common tutorial practice - LinkedIn Learning 2D animation lesson, seen as a search excerpt only)
58. Do not put overshoot on everything. Reserve it for one or two elements per shot; when every label bounces, nothing is emphasised and the frame looks like jelly. (my own derivation, consistent with web.dev's "use sparingly" and Apple's "keep bounce consistent with character")
59. Offset width and height by 1 to 2 frames on a pop (one axis leads) for a wobblier, more organic bounce than uniform scale. (common tutorial practice - seen as a search excerpt; weakly sourced)
60. Never overshoot opacity, colour or text that must be read immediately; never overshoot a camera move. Overshoot belongs to objects with mass. (my own derivation; Josh Comeau gives the opacity/colour part)

## 4. Durations

61. Small feedback-sized changes (a tick, a toggle, a tiny highlight): about 100 ms. This is the low end of perceivable motion and feels immediate. (named practitioner - Nielsen Norman Group; official guideline - Carbon fast-01 70 ms and fast-02 110 ms)
62. Small elements and small amounts of change: 200 to 300 ms. Much below 200 ms a move risks not being seen as motion at all. (named practitioner - Val Head)
63. Large moves that cover a lot of the screen, and anything with bounce: 400 to 500 ms. Treat 500 ms as the ceiling for a single ordinary move, half of the one-second attention limit. (named practitioner - Val Head)
64. Nielsen Norman's ladder: 100 ms simple feedback, 200 to 300 ms substantial changes, 400 ms "very slow, for big movements", 500 ms "feels like a drag". (named practitioner - Nielsen Norman Group)
65. Material 1's phone numbers: typical transition about 300 ms, complex or full-screen up to 375 ms, entering 225 ms, leaving 195 ms, and anything over 400 ms may feel too slow. A 9:16 Short is a phone screen, so these apply directly. (official guideline - Material Design 1)
66. Material 3's token ladder runs short 50 / 100 / 150 / 200 ms, medium 250 / 300 / 350 / 400, long 450 / 500 / 550 / 600, extra-long 700 / 800 / 900 / 1,000. Build your own ladder like this and only pick from it. (official guideline - Material 3 tokens via Material Components for Android)
67. Carbon's ladder with uses: 70 ms (button-size), 110 ms (fades), 150 ms (small expansion, short distance), 240 ms (expansion, toasts), 400 ms (large expansion, important notices), 700 ms (background dimming). (official guideline - IBM Carbon)
68. Fluent's three control speeds are 83 ms, 167 ms and 250 ms. Note how many systems treat about 250 ms as "normal". (official guideline - Microsoft WinUI)
69. Duration grows with distance and with size change, but not in proportion: a move four times as far should take perhaps twice as long, not four times. Carbon states its scale is non-linear so that perceived speed stays consistent. (official guideline - IBM Carbon; the "twice" is my own derivation)
70. Bigger screens and bigger objects need longer: Material lengthens phone durations by about 30% on tablets (300 to 390 ms) and shortens them 30% on watches (300 to 210 ms). An object filling the frame should get the tablet treatment. (official guideline - Material Design 1)
71. Small changes in duration are visible: 250 ms and 300 ms can feel very different. Tune in steps of one frame at 30 fps and watch the result. (named practitioner - Nielsen Norman Group)
72. Convert every duration to whole frames before committing: at 30 fps the usable ladder is 2, 3, 4, 5, 6, 8, 10, 12, 15 frames (67, 100, 133, 167, 200, 267, 333, 400, 500 ms). A "250 ms" move is 7 or 8 frames, not 7.5. (my own derivation)
73. At 30 fps a move shorter than 3 frames (100 ms) is a cut, not an animation: there is no in-between picture to carry it. If you need that speed, add a smear frame or render at 60 fps. (my own derivation from the 100 ms perception floor)
74. Video can be slower than interface: a viewer is watching, not waiting to tap. Use the interface numbers for labels, captions and icons, and allow 1.2 to 1.5 times longer for hero story moments. Still, beginners' animations are usually too slow; one tutorial source advises trimming first-pass timing by about 30%. (my own derivation; the 30% trim is common tutorial practice, seen as a search excerpt)
75. Background dimming and other large, quiet changes can take 700 ms because they should not attract the eye. Slow means "do not look at me". (official guideline - Carbon slow-02)
76. Keep the total of a staggered group under about 500 ms from first item start to last item start. Beyond that the first item has been read before the last arrives and the wait feels like lag. (common tutorial practice - designhubs motion notes)

## 5. Stagger, offset and overlapping action for graphics

77. When several things appear together, stagger them: do not start them on the same frame. Items that all appear at once are overwhelming and have no clear focus. (official guideline - Material Design 1; Fluent prefers staggered entry)
78. Keep the stagger quick and slight. Material 1's limit is no more than 20 ms between items; do not wait for one item to finish before the next starts. (official guideline - Material Design 1)
79. Practical ranges: 20 to 50 ms between items of a list, 50 to 100 ms between distinct sections or bigger objects. Library examples use 50 ms (Motion, Flutter) and 100 ms (GSAP, Chrome). (common tutorial practice - designhubs; official guideline - Motion, Flutter, GSAP documentation examples)
80. At 30 fps that means 1 frame (33 ms) between list items and 2 to 3 frames (67 to 100 ms) between larger objects; at 60 fps 2 to 3 frames and 4 to 6 frames. (my own derivation)
81. Overlap must be large: with a 300 ms move and a 33 to 50 ms stagger, each item starts when the previous one is only about 10 to 15% through. That is what makes a group read as one wave rather than a queue. (my own derivation from the Material rule)
82. For many items, fix the total and divide it: delay per item = total / (count - 1). GSAP calls this "amount" as opposed to "each". Twelve map pins over 400 ms is 36 ms each. (official guideline - GSAP stagger documentation)
83. Stagger in reading direction: top to bottom for vertical lists, left to right for rows, and left to right then top to bottom for grids. Staggering against reading direction feels wrong. (official guideline - Material Design 1; common tutorial practice - designhubs)
84. Other orders exist and have meanings: from the centre outward (an explosion or reveal), from the edges inward (gathering), from a chosen index (a ripple from where something hit), or random (scatter, sparkle). (official guideline - GSAP and Motion stagger options)
85. Things nearer to the cause react sooner than things farther away. For a ripple, delay = distance from the origin x a constant. (official guideline - Material Design 1 "radial reaction")
86. Ease the stagger itself: start with larger gaps and shorten them, so the wave accelerates. Both Fluent ("start with larger gaps and shorten them gradually") and GSAP (an ease on the distribution) describe this. (official guideline - Microsoft Fluent 2, GSAP)
87. Items in one stagger read as equals; an item that moves before the group reads as their heading or parent. Use this to show hierarchy: title first, then its bullet items as a wave. (common tutorial practice - designhubs)
88. Do not stagger things that must be understood as one object (the parts of one sign, the contents of one box): move them together. (common tutorial practice - designhubs)
89. Very large groups (a crowd of 50 dots) should not be staggered one by one because it takes too long; animate them together or in three or four clumps. (official guideline - Microsoft Fluent 2)
90. Offset and delay also tell the viewer what is grouped and what is separate: same start time means "one thing", different start times means "separate things". (named practitioner - UX in Motion manifesto, Issara Willenskomer)
91. A cheap follow-the-leader in code: every follower plays the leader's curve delayed by index x gap (value at time minus delay). After Effects tutorials do exactly this with 0.1 s for trails and up to 0.5 s for whole words. (common tutorial practice - Pro Video Coalition expressions series)
92. Give parts of one graphic overlapping action: the box lands, then its shadow tightens 1 to 2 frames later, then its label settles 2 to 3 frames after that. "Things don't come to a stop all at once." (named practitioner - Walt Disney, quoted in The Illusion of Life via Wikipedia; frame values are my own derivation)

## 6. Text animation

93. On-screen text needs reading time. The Netflix subtitle standard is up to 20 characters per second for adults and 17 for children, with a minimum of 20 frames at 24 fps (five-sixths of a second) even for one word. (official guideline - Netflix timed-text style guide)
94. Working formula: hold time = max(0.83 s, characters / 20) + the entrance time. "MISSION PASSED" (14 characters) needs at least 0.83 s fully readable; a 40-character line needs 2 s. Use 17 characters per second if the audience is young or the font is decorative. (my own derivation from the Netflix numbers)
95. Start text on the first frame of the spoken word, with 1 to 2 frames of tolerance. Text that leads or lags the voice by more than that looks out of sync. (official guideline - Netflix subtitle timing)
96. Leave text up at least half a second after the voice finishes the word (15 frames at 30 fps, 30 frames at 60 fps) if nothing replaces it. (official guideline - Netflix subtitle timing)
97. Leave at least 2 frames of empty screen between one caption and the next; a 2-frame gap reads as a clean change while a zero-frame swap reads as a glitch. (official guideline - Netflix subtitle timing)
98. Do not let a caption straddle a cut: end it 2 frames before the cut or start it on the first frame of the new shot. (official guideline - Netflix subtitle timing)
99. Keep any single line under about 42 characters and any caption to two lines; in 9:16 the frame is narrow, so aim for much less, about 12 to 18 characters per line. (official guideline - Netflix for the 42; the 9:16 figure is my own derivation)
100. Text that is still moving cannot be read. Count readable time only from the frame the text reaches rest, so keep text entrances at the short end, 100 to 200 ms. (my own derivation from the reading-speed rule)
101. Per-word pop for captions: each word appears on its spoken syllable, scales from about 80% to 100% (or 100 to 108 to 100) in 3 to 4 frames at 30 fps, with no rotation. It happens constantly, so it must be the plainest motion in the video. (my own derivation from rules 6 and 62)
102. Per-letter stagger is for titles only: at 1 frame (33 ms) per letter a 14-letter title takes 0.43 s just to start every letter, which is the most a title can afford. If letters all move at the same speed with no offset they bunch together. (common tutorial practice - Envato Tuts+ kinetic type lesson for the bunching; the arithmetic is my own)
103. Hero text ("MISSION PASSED", a year, a name) may overshoot: scale 0 to 110 to 100% over 250 to 400 ms, or slam in from 300% to 100% on an ease-in and stop dead with a 2 to 4 frame shake. Choose "pop" for good news and "slam" for impact. (my own derivation from the overshoot and impact rules)
104. A text group should reveal in reading order as a short wave, heading first. Words related to each other stay as one unit; never stagger so slowly that the first word has been read and gone before the last arrives. (common tutorial practice - designhubs)
105. Animate a changing value as a change: a number that counts, a label that flips. Showing the change is how the viewer understands the value is live and what caused it. (named practitioner - UX in Motion manifesto, "value change")
106. Counters are built by animating one hidden number and showing it rounded: value = round(start + (end - start) x ease(t)). Round to whole numbers or fixed decimals so digits do not flicker with long fractions. (common tutorial practice - Noble Desktop and Photofocus counter tutorials)
107. Ease a count-up with ease-out: digits blur past at the start and visibly slow onto the final number, which is the number the viewer must read. Linear counting gives equal weight to every number and a dull stop. (common tutorial practice - community counter expressions use easeOut; the reasoning is my own)
108. With a strong ease-out the last few values crawl. Either use a moderate curve (cubic, not expo), or cut the tail and snap to the final number with a small scale pulse so the landing is a clear beat. (my own derivation)
109. Keep counter digits from jittering sideways: use fixed-width (tabular) digits or draw each digit in its own fixed slot, and anchor the number by its right edge or decimal point. (my own derivation)
110. A tick ("+1", a year advancing) is a stepped change, not a smooth one: hold, then jump in 1 frame with a small pop on the changed digit only. (my own derivation)
111. Typewriter reveals go at reading-comfortable speed, 15 to 25 characters per second (1 to 2 characters per frame at 30 fps), and should always finish before the voice finishes the line. (my own derivation from the 20 characters per second standard)
112. Chat-screen messages: a bubble should pop from the corner it "speaks" from in 150 to 250 ms with slight overshoot, the next bubble should push earlier ones up with ease-in-out, and each message needs its full reading time before the next. (my own derivation)
113. Emphasis flash on a word: change colour or brightness for 2 to 4 frames at 60 fps (33 to 67 ms) or pulse scale 100 to 110 to 100%. Flash the word, never the full screen. (named practitioner - freegamesprites hit-flash numbers; uhiyama-lab's warning against full-screen white flashes)
114. Shake on an impact word: 4 to 8 pixels of offset decaying over about 250 ms, starting on the frame the word lands, and only on words that describe an impact. (named practitioner - freegamesprites heavy-shake numbers, applied)
115. Wiggle for "alive" or nervous text is low and slow: 1 to 4 wiggles per second at a few pixels. A stated subtle setting is frequency 1, amplitude 25 px (on a full HD comp); 4 per second at 20 px is clearly visible. (named practitioner - School of Motion and Pro Video Coalition wiggle examples)
116. Do not track (letter-space) body captions over time; animated tracking is a slow, elegant title effect and makes fast-read text harder to read. (my own derivation)
117. Kinetic type is classified by what the text does, not how it looks: text that moves in a layout, text that scrolls or recedes, and letterforms that change shape. Choose one behaviour per piece of text. (named practitioner - Barbara Brownie's model and Y. Y. Wong's principle, via Wikipedia)
118. Showing words one at a time in the same spot is fast to take in but tiring and loses comprehension at high rates, because the reader cannot glance back. Keep the previous words visible (highlight the current one) for anything that carries meaning. (named practitioner - research summarised on Wikipedia's RSVP page; the caption advice is my own)
119. Time text to the voice track: lay markers on the spoken words first, then attach each text beat to a marker. (common tutorial practice - Creative Bloq / PremiumBeat kinetic type tutorials)

## 7. Draw-on lines, arrows, routes, fills, wipes and reveals

120. A line "draws on" by animating how much of its path is shown, end from 0 to 100% ("trim paths"). In code, draw the path only up to fraction e(t) of its total length. (common tutorial practice - Noble Desktop trim paths lesson)
121. Ease the draw. A constant-speed draw looks mechanical; shape it so the line comes to a slow stop, or ease in and out for a long route. (common tutorial practice - Adobe and Noble Desktop trim-path lessons)
122. Use round line caps on drawn lines. A square cap shows a hard, twitching end as it grows. (common tutorial practice - Noble Desktop)
123. A tutorial-typical draw-on is about 13 frames (roughly 0.4 s), and the same lesson erases the line by animating the start from 0 to 100% in 8 frames: drawing on slower than wiping off. (common tutorial practice - Noble Desktop; frame rate not stated in the source)
124. Scale draw time with length: about 300 to 500 ms for a short arrow, 600 to 1,200 ms for a route across a map, and never longer than the sentence that describes it. (my own derivation from the duration ladder)
125. The arrowhead rides the tip: place it at the current end point and rotate it to the path direction at that point. Pop the head in during the first 2 to 3 frames rather than have it exist before the line. (common tutorial practice - general After Effects practice, not confirmed by a page I read)
126. A travelling segment (a "comet" or a marching convoy) is a fixed-length window moved along the path by animating its offset, not by redrawing. (common tutorial practice - Noble Desktop: offset is "great for chase animations")
127. Dotted or dashed routes should be revealed dash by dash (reveal by path length), then may march by shifting the dash phase at constant speed. Constant speed is right here because it is a conveyor-type motion. (my own derivation)
128. When several lines draw, sequence them as groups with a stagger, not all at once. (official guideline - Adobe's multi-line pattern lesson)
129. A map region fills by revealing its colour through a growing mask: a circle expanding from the capital or the point of invasion, or a wipe in the direction of the advance. The direction of the fill is information; an all-at-once colour change carries none. (named practitioner - UX in Motion "masking": the visible area defines meaning; the map application is my own)
130. Spread fills take 400 to 800 ms with ease-out for conquest (fast then slowing at the borders) or ease-in-out for gradual change; several regions fill in geographical order with a 3 to 6 frame stagger. (my own derivation)
131. A wipe or mask reveal needs a soft or shaped leading edge and should move in the direction of the story's motion. Full-screen wipes are the most likely motion to trigger discomfort in sensitive viewers, so keep them under about 500 ms and not back to back. (named practitioner - Val Head in A List Apart on full-screen wipes; the duration is my own derivation)
132. New things should come from somewhere: grow a label out of the thing it names, clone a new icon out of an existing one while attention is on it. Things that appear with no origin feel pasted on. (official guideline - Material Design 1 "tie new surfaces to the element that creates them"; named practitioner - UX in Motion "cloning")

## 8. Squash and stretch, smears, multiples and motion blur

133. Squash and stretch gives flat shapes weight: stretch along the direction of travel while moving fast, squash on contact. Rigid things (a sword, a stone tablet) do not squash; soft and living things do. (named practitioner - Disney's first principle)
134. Keep the volume constant. In 2D that means area: if you scale the long axis by s, scale the other by 1/s. Stretching without thinning looks like the object is growing. (named practitioner - Disney animators' rule, via Wikipedia)
135. Extreme squash and stretch is comic; mild is realistic. For this style use about 5 to 15% on characters in normal action, 20 to 40% on a hard landing or a fast-thrown prop, and 2x or more only inside a one-frame smear. (named practitioner - Disney for the principle; all percentages are my own derivation, no source gave numbers)
136. Squash lasts 1 to 2 frames on the contact, then recovers with a small overshoot (slightly tall) and settles. A soft part takes 1 to 3 frames at 24 fps to settle. (named practitioner - RebusFarm animation guide for the settle frames)
137. A smear is a single distorted frame that stands in for motion blur: it bridges two poses that are far apart on screen so the eye joins them. It lasts 1 to 2 frames. (named practitioner - Richard Williams' term, via Wikipedia; CG-Wire)
138. Five smear types to choose from: elongated in-between (stretch the object across the gap), multiples (several copies along the path), duplicated parts trailing behind, smear trails (triangles and speed lines off the back edge), and blob (the object becomes a streak of its own colour). (named practitioner - Wikipedia's smear frame classification)
139. Use a smear when the object moves more than about its own length between two frames; below that, ordinary in-betweens are enough. The smear should span from where the object was to where it will be. (my own derivation; CG-Wire says smears "connect shapes that are spaced far apart")
140. Use multiples for repeated or vibrating actions (shaking a fist, running legs, a head-shake) and elongated smears for a single fast swipe (a punch, a sword cut, a whip-turn). (named practitioner - Wikipedia / CG-Wire)
141. Keep one smear language per video and do not overuse it; too many smears clutter the frame and confuse the viewer. (named practitioner - CG-Wire)
142. Motion blur suits things meant to look camera-filmed. It hurts when weight and contact matter, because it hides the contact frames, and when you want a crisp cut-out or stop-motion look. Do not switch it on for everything by default. (named practitioner - School of Motion)
143. For a flat cartoon look prefer smears, multiples, trails and speed lines to computed blur. Computed blur on flat shapes gives muddy in-betweens. (named practitioner - School of Motion; CG-Wire)
144. If you do compute blur, think in shutter angle: exposure = (angle / 360) x frame time. 180 degrees (half the frame time) is the normal film look, 360 is maximum smear, 90 is crisp, 45 is staccato. (official guideline - standard cinematography definition, via Wikipedia and Fora Soft)
145. In code a 180 degree shutter means averaging several sub-frame renders spread over half a frame of motion (8 to 16 samples); on a whip pan go to 360 degrees so the streaks join. (my own derivation)
146. At 60 fps you need less blur and fewer smears than at 30 fps, because each frame's jump is half as big. A move that needs a smear at 30 fps may be fine with plain in-betweens at 60. (my own derivation)
147. Trails behind fast objects can dull an impact, because the eye follows the trail instead of the hit. Cut the trail on the contact frame. (named practitioner - Game Developer "Squeezing more juice")
148. Speed lines and dust are separate cut-outs with their own short life (200 to 400 ms) that stay where they were made while the object moves on. (named practitioner - freegamesprites particle lifetimes, applied)

## 9. Cut-out puppet rigs

149. Put each pivot exactly on the anatomical joint (shoulder, elbow, hip, knee, neck base) before animating anything. A pivot a few pixels off makes the limb slide off the body as it turns. (official guideline - Godot cut-out animation manual)
150. Build a parent chain with the hips as root: hips, then torso, then neck and head, upper arms, forearms, hands; thighs, shins, feet. A child inherits its parent's move so you only animate what changes. (official guideline - Godot manual)
151. Limbs are rotation-only. Key rotation on joints and keep position and scale tracks off them, so a limb cannot drift or stretch by accident. (official guideline - Godot manual)
152. Separate draw order from hierarchy. The far arm must be drawn behind the torso while still being moved by it; keep an explicit z-order per part that you can change per pose. (official guideline - Godot manual)
153. Keep a rest pose you can always return to, and define every other pose as a difference from it. (official guideline - Godot manual)
154. Use inverse kinematics only for planted extremities (a foot on the ground, a hand holding a spear): place the hand or foot and let the two upper bones solve. Free-swinging limbs are easier and better with plain rotations. (official guideline - Godot manual)
155. Combine the rig with swapped drawings for the parts that change shape: hands, mouths, eyes. A cut-out rig that never swaps a drawing is what looks like a paper doll. (official guideline - Godot manual recommends cel-style frames "in specific parts (hands, faces)")
156. Hide joints with overlap: round the ends of limb pieces and let them overlap by a circle centred on the pivot, or cover the joint with clothing or a patch of the same colour. (common tutorial practice - general cut-out rigging; the Toon Boom page I tried to read for this was not available)
157. A mechanical joint only allows fixed motion; that stiffness is the natural weakness of cut-out. Every fix below is about breaking that stiffness. (named practitioner - Wikipedia's cut-out animation article on jointed figures)
158. Animate in layers, not all at once: body and hips first, then legs, then arms, then head and face, locking timing at each layer before adding the next. (named practitioner - School of Motion)
159. Offset every child joint in time behind its parent. Starting values at 24 fps: torso to shoulders 1 to 2 frames, shoulders to elbows 2 to 3, elbows to hands 2 to 3, head to hair tips 2 to 4. (named practitioner - RebusFarm animation guide)
160. In our frame rates that is about 40 to 125 ms per joint: 1 to 4 frames at 30 fps, 3 to 8 frames at 60 fps. Start with 2 frames per joint at 30 fps. (my own derivation from rule 159)
161. A simple way to do it: copy the parent's rotation keys to each child down the chain and shift each copy later by 1 frame, or 2 frames for a softer, floppier result, so the tip moves last. (named practitioner - School of Motion follow-through tutorial)
162. Offset the stopping points too: let each part stop 2 to 4 frames after the part it hangs from. A character whose every part stops on the same frame looks frozen. (named practitioner - RebusFarm)
163. After the body stops, loose parts keep going and settle: soft tissue 1 to 3 frames, heavy clothes 2 to 4, capes 3 to 6, hair 4 to 8 frames (at 24 fps). Add one or two small extra swings that shrink. (named practitioner - RebusFarm; School of Motion "one or two extra bounces")
164. Lighter and more flexible means more lag and more follow-through; heavy and rigid means less. A helmet plume overlaps a lot, a shield barely. (named practitioner - RebusFarm)
165. Order of motion in a turn: torso, then neck, then head, then hair or loose cloth. Leading with the torso and letting the head arrive late kills the "everything rotates together" look. (named practitioner - GarageFarm guide)
166. An automatic overlap in code: child angle = its own animation + k x (parent angle now minus parent angle a few frames ago). The lag term swings the child opposite to the parent's turn and dies when the parent stops. (my own derivation, from the delayed-value expression method described by Adobe and Pro Video Coalition)
167. Avoid "twins": both arms or both legs in mirrored positions doing the same thing at the same time. Offset one side by a few frames or give it a different pose. (named practitioner - Disney's solid drawing principle, via Wikipedia)
168. Use asymmetric, exaggerated poses with the opposite arm forward to the forward leg; push the pose further than feels comfortable, then pull back a little. (named practitioner - School of Motion)
169. Show weight: the body dips on a foot contact and rises as the other leg passes; add a small settle on landing; feet and hands must stay on the surfaces they touch. Characters with no up-and-down float. (named practitioner - School of Motion)
170. Pose swaps happen in one frame, hidden inside a fast move: change the hand drawing in the middle of the arm swing, on the frame with the largest movement or under a smear. A swap during a hold is seen as a pop. (my own derivation, from the smear rules)
171. Soften a pose swap with a 2-frame squash or a 105% scale pop on the swapped part so it reads as an action, not a jump cut. (my own derivation)
172. Mouths are replacement drawings switched on the syllables of the voice track, each held at least 2 frames at 24 to 30 fps. Limited animation often moves only the mouth and an occasional blink while the body holds. (named practitioner - Wikipedia's limited animation article; the hold length is my own derivation)
173. A character who is "stopped" must still be slightly alive: a moving hold. Keep breathing, a slow settle of the soft parts or a tiny drift going while the pose is held. (named practitioner - Disney's "moving hold", via Wikipedia)
174. Idle breathing: scale the chest about 1 to 2% or lift the shoulders 1 to 3 pixels on a sine wave with a 3 to 4 second period; let the head follow a few frames later. (my own derivation; no page I read gave numbers)
175. Blinks: the old rule of thumb "blink every 2 seconds" is described by an animation school as outdated; real people often hold a look for well over 10 seconds. Blink on head turns, on changes of thought, and at random intervals of several seconds, never on a regular beat. (named practitioner - Animation Mentor, seen as a search excerpt only)
176. A blink is short: about 3 to 6 frames at 30 fps (close fast, open slightly slower). Vary the gap between blinks randomly so it does not tick like a clock. (my own derivation; Adobe Character Animator exposes exactly this "randomness" setting)
177. Random wiggle is for hand-held life, not for acting: a low-frequency noise of 1 to 2 per second and a degree or two on a head or prop keeps it alive, but noise cannot replace a posed action. (named practitioner - Pro Video Coalition on wiggle; the amounts are my own derivation)
178. Give every noise its own seed and frequency. Two parts wiggling in step look glued; parts wiggling at unrelated rates look alive. (named practitioner - Pro Video Coalition: After Effects seeds wiggle by layer so duplicates differ)
179. Secondary action must support the main action, not compete: a hand gesture during a line is good, a hand gesture more interesting than the line is wrong. Put face changes at the start or end of a big move, not in the middle where they are lost. (named practitioner - Disney's secondary action principle)
180. Props stay in the hand by parenting to the hand piece with their own pivot at the grip; add 1 to 2 frames of lag to long props (spear, flag pole) so the far end drags. (my own derivation from the parent-chain and drag rules)
181. Every important action has three parts: anticipation, action, reaction. Give the anticipation and the reaction more frames than the action itself; the fast middle is what makes it feel strong. (named practitioner - Disney's anticipation and timing principles; the proportion is common tutorial practice)

## 10. Camera

182. Use zoom and dolly to say "this is inside, in front of or behind what you were looking at". A camera move is a statement about space, so do not use one where a cut would be clearer. (named practitioner - UX in Motion "dolly and zoom")
183. A slow push-in for a held shot: about 1 to 2% scale per second, so 3 to 8% over a 3 to 4 second shot. Tool defaults are much bigger (100 to 120% over 10 seconds is a typical "Ken Burns" default, 2% per second). (common tutorial practice - Slider Revolution and movielite defaults, seen as search excerpts; the 1 to 2% recommendation is my own derivation)
184. A slow push should be linear or have only very long, soft eases, and must not stop inside the shot. A push that eases to rest before the cut makes the shot feel finished and dead. (my own derivation)
185. Compute slow pushes in floating point and draw with sub-pixel sampling. A 1% per second push on a 1080-pixel-wide frame moves the edges about 0.18 pixels per frame at 30 fps; rounding to whole pixels makes it stair-step. (my own derivation; Josh Comeau notes whole-pixel rounding causes stepped motion)
186. Parallax: nearer layers move faster and farther, far layers slower. Faster reads as closer. (named practitioner - UX in Motion; multiplane camera principle: "the further away from the camera, the slower the speed")
187. Set each layer's movement in proportion to 1 / distance. With the main subject at 100%: foreground props 150 to 200%, mid background 50%, far background 20 to 30%, sky 5 to 10%. A classic three-layer game example uses ground 16 : plants 2 : clouds 1. (my own derivation from perspective; the 16:2:1 example is from Wikipedia's parallax scrolling article)
188. Apply the same ratio to zoom: if the subject layer scales 10%, a layer twice as far scales 5% and one five times as far 2%. Scaling all layers the same amount is a flat zoom with no depth. (my own derivation; an Adobe community answer confirms a per-layer percentage approach and its limits)
189. Three to five depth layers are enough; Disney's multiplane camera used up to seven. In 9:16 make sure at least one layer is a true foreground element that crosses the frame edge. (named practitioner - Wikipedia multiplane camera article; the 9:16 advice is my own)
190. Moving the foreground and background in opposite directions creates the feeling of rotating around the subject. Use it for a hero reveal. (named practitioner - Disney's Snow White potion scene, via Wikipedia)
191. Keep parallax gentle. Exaggerated parallax is one of the most common triggers of motion discomfort. (official guideline - W3C WCAG 2.3.3 understanding document; named practitioner - Val Head)
192. A whip pan is a pan so fast the picture becomes streaks; it works as a transition because the blur hides the cut. Use it to jump place or time, to show frantic pace, or to punctuate a joke. (named practitioner - Wikipedia whip pan article; No Film School)
193. Both halves of a whip pan must travel in the same direction at about the same speed; cut where the blur of the outgoing shot is strongest and where the incoming shot's blur is about to end. (named practitioner - No Film School)
194. Match colour and brightness at the cut point (bright wall to bright sky); if they cannot match, add a very short cross dissolve of a few frames. (named practitioner - No Film School)
195. Live-action editors cut a whole captured whip of about 24 frames between shots; for animated graphics a much shorter move works: accelerate out over 3 to 5 frames, cut at peak speed, decelerate in over 4 to 6 frames (30 fps), about 250 to 350 ms in total. (named practitioner - PremiumBeat for the 24 frames; the animated version is my own derivation)
196. The outgoing half is an ease-in, the incoming half a strong ease-out (quint or expo), and the frames around the cut need streak blur along the pan direction or a stretched smear of the whole frame. (my own derivation from the easing and blur rules)
197. Move at least one full frame-width during the pan so the two pictures never overlap recognisably, and fill behind the moving picture with stretched edge colour, not black. (common tutorial practice - whip-pan tutorials mention repeating edge pixels to avoid black edges)
198. A snap zoom is the same trick on the depth axis: 4 to 6 frames at 30 fps on a strong ease-out, usually with a 2 to 3 frame overshoot of a few percent and a small shake on landing. Use it on the single most important word of a shot. (my own derivation)
199. A zoom-through transition scales the outgoing shot up past the frame (toward a dark or single-colour area) on an ease-in, cuts when that area fills the frame, and brings the new shot from slightly too large to 100% on an ease-out. Total 300 to 500 ms. (my own derivation from the whip-pan logic)
200. A spin transition is a whip pan on the rotation axis: rotate 90 to 180 degrees with ease-in, cut at peak speed, continue the same rotation direction into the new shot. It is the highest-risk move for dizziness, so use it at most once or twice per video and keep it under 400 ms. (my own derivation; the risk is from A List Apart and WCAG guidance on large rotating and scaling motion)
201. Hand-held drift for "documentary" shots is low and slow: about one wiggle per second with small amplitude. A published subtle setting is frequency 1, amplitude 25 px on a full HD frame (about 1 to 2% of the width); apply it to a parent of the whole scene so everything moves together. (named practitioner - School of Motion camera shake tutorial)
202. Add complexity to drift with a second, faster and weaker layer of noise rather than by raising the frequency. After Effects' wiggle defaults to 1 octave with each extra octave at half strength. (named practitioner - Pro Video Coalition on wiggle octaves)
203. Scale the scene up a few percent when shaking or drifting so the frame edges never show. (named practitioner - School of Motion says to scale up when shaking images or video; the amount is my own derivation: scale at least 1 + 2 x amplitude / frame width)
204. During a big transition keep one element continuous (a character, a shape, a colour field) so the viewer is carried across. (official guideline - Carbon: full-screen transitions "should include continuous elements to guide the user"; Material's shared element)
205. Camera moves get ease-in-out or critically damped motion, never bounce. A bouncing camera reads as a mistake unless it is a deliberate impact recoil. (my own derivation; Apple: use bounce 0 when unsure)

## 11. Impact, "juice" and game feel

206. Impact feel comes from stacking several small effects on the same frame: a flash on the thing hit, particles from the contact point, sound, shake and a freeze. No single one of them is enough. (named practitioner - uhiyama-lab game-feel primer; Game Developer "Squeezing more juice")
207. Order on the contact frame: particles and sound first, then camera shake, then the freeze; the hit object flashes during the freeze. (named practitioner - uhiyama-lab)
208. Hit-stop (freeze the action on the contact frame) should be 60 to 120 ms; longer than that feels like lag, not punch. A default of 50 to 80 ms is typical. (named practitioner - Godot game-feel tutorial on DEV Community; uhiyama-lab default 0.05 s)
209. Scale the freeze with the weight of the hit: weak 0 to 30 ms, strong 50 to 80 ms, critical 100 to 150 ms. In frames at 60 fps: light 2 to 3, medium 4 to 6, heavy 6 to 10. At 30 fps: 1, 2 to 3, 3 to 5. (named practitioner - uhiyama-lab and freegamesprites; the 30 fps conversion is mine)
210. Freeze both the hitter and the thing hit. Freezing only the target makes it look like it hiccupped. (named practitioner - freegamesprites)
211. Do not freeze on every small hit, or the video feels sticky. In a run of blows, freeze the first and the last. (named practitioner - uhiyama-lab; Coddy pygame lesson, seen as a search excerpt)
212. During the freeze, keep something alive: the flash, the shake and the particles continue while the characters hold. A totally frozen frame looks like a rendering stall. (my own derivation from rules 207 and 208)
213. Hit flash: turn the hit object white (or a tint) for 2 frames at 60 fps for a normal hit and 4 frames for a critical one; that is 1 and 2 frames at 30 fps. (named practitioner - freegamesprites)
214. Flash the object, not the screen. Full-screen white flashes are a photosensitivity risk. (named practitioner - uhiyama-lab; see also the flash limits in section 14)
215. Screen shake amounts from 2D game practice: light 1 to 2 pixels decaying over 100 ms; heavy 4 to 8 pixels decaying over 250 ms; a rotational micro-shake of plus or minus 2 degrees for the heaviest hits. Those figures are for game screens; on a 1080-pixel-wide frame treat them as roughly 0.3 to 0.5% and 1 to 1.5% of the width. (named practitioner - freegamesprites; the percentage conversion is my own derivation)
216. Shake must decay. Keep a "trauma" value from 0 to 1 that each impact adds to (0.3 to 0.4 for a normal hit) and that drains at about 4 per second; shake = maximum offset x trauma squared. Squaring keeps small hits subtle and makes big ones kick. (named practitioner - Squirrel Eiserloh's method as implemented in the Godot tutorial, with decay 4.0 per second and maximum offset 12 px)
217. Drive shake with smooth noise sampled over time rather than a fresh random number each frame, and shake rotation a little as well as position; it reads as a camera being hit instead of digital jitter. (named practitioner - Eiserloh's method as described in a GameDev.tv implementation)
218. Shake in the direction of the force for the first frame (a downward slam kicks the frame down), then let it go random as it decays. One Vlambeer trick is to kick the camera opposite to the direction of fire. (named practitioner - Jan Willem Nijman's "Art of Screenshake" as reported by Game Developer; the first-frame rule is my own derivation)
219. Save strong shake for moments that earn it. If every hit shakes, the viewer tunes it out by the third time. (named practitioner - game-feel writers, seen as a search excerpt)
220. Scale punch on the thing that matters: 100 to 110 to 100% over about 6 to 9 frames at 30 fps. Use it for "+1", for a coin, for the word that lands. (named practitioner - freegamesprites scale pulse; the duration is my own derivation)
221. Particles on impact: 6 to 12 pieces, thrown within a 90 degree arc away from the hit, living 200 to 400 ms and shrinking to nothing. Warm colours for damage. (named practitioner - freegamesprites)
222. Knock-back or recoil: start fast and lose about 15% of speed per frame at 60 fps, coming to rest in 200 to 400 ms. That is an ease-out expo shape. (named practitioner - freegamesprites)
223. Bigger wind-up, bigger hit: 6 to 10 frames at 60 fps for a normal action, 15 to 25 for a giant one. The wind-up is what makes the hit readable at phone size. (named practitioner - freegamesprites, citing Hades and Hollow Knight timings)
224. Sound leads picture slightly on impacts: a whoosh 50 to 100 ms before contact, a thud peaking within 30 to 80 ms, a tail of 200 to 500 ms. Give the sound designer the contact frame number. (named practitioner - freegamesprites)
225. The basic juice list for any object that enters, lands or is collected: ease it, squash and stretch it, add a small bounce, give it particles or dust, shake a little, and add sound. Each addition is small; together they change the feel completely. (named practitioner - Martin Jonasson and Petri Purho's "Juice it or lose it" as summarised by Game Developer)
226. Leave marks. Dust that hangs, a crack, smoke, a dent: things that stay after the hit ("permanence") make the hit feel real. (named practitioner - Vlambeer "Art of Screenshake" step list, via a university game-feel handout seen as a search excerpt)
227. "MISSION PASSED" type cards: bring the text in with a slam or pop (rule 103), hold the action behind it in a freeze or slow motion, and keep the text up for its full reading time. (my own derivation)

## 12. Frame rate, holds and stepped motion

228. Frame rate and quality of motion are different things: well-posed, well-timed 24 fps beats badly spaced 60 fps. Smoothness does not fix weak poses. (named practitioner - IdeaRocket)
229. Cartoons traditionally run at lower pose rates: "on twos" is 12 drawings a second in a 24 fps film and is the most common choice; "on threes" is 8 a second and visibly choppy but stylish. (named practitioner - standard animation practice, via an animator's published notes)
230. There is no rule that one rate must be used throughout. Animate on twos or threes for acting and switch to ones for fast action or subtle slow moves. (named practitioner - same notes)
231. Twos fail when they must carry motion that is too fast (it strobes), and when a character on twos moves against a background or camera moving on ones. Put fast actions and anything locked to a camera move on ones. (common tutorial practice - animator forum answers, seen as search excerpts)
232. Very smooth, interpolated motion can read as cheap or "soap opera", because audiences link 24 fps with film and high rates with video. For character acting, held poses with fast transitions look more like animation than even gliding. (named practitioner - IdeaRocket; Fora Soft on the soap-opera effect)
233. In a 30 fps file, "twos" gives 15 poses a second and "threes" 10. In a 60 fps file use holds of 4 frames (15 a second) or 5 frames (12 a second). (my own derivation)
234. Hold lengths must be even. Mixed holds of 2 and 3 frames are exactly the 3:2 pulldown pattern that makes 24 fps judder on 60 Hz screens, so do not author 24 fps motion inside a 30 or 60 fps file. (official guideline - display cadence as explained by Fora Soft; the authoring rule is my own derivation)
235. A good split for this style: characters and pose swaps on stepped holds (twos at 30 fps); camera moves, slow pushes, draw-on lines, counters and text pops on ones (every frame). Graphics want smoothness, characters want snap. (my own derivation)
236. Block with stepped keys first: set only the key poses and let playback jump between them, so timing and hold lengths can be judged without mushy in-betweens. Then convert to smooth and restore any snap the interpolation softened. (named practitioner - CG-Wire stepped animation guide)
237. Spacing sets speed: keys close together in time read as sudden, keys far apart read as slow and emphasised. Change the frame count before you change the pose. (named practitioner - CG-Wire; Disney's timing principle)
238. Slow in and slow out in drawings: more pictures near the start and end of an action, fewer in the middle. With stepped poses this means small pose changes at the ends and one big jump in the middle. (named practitioner - Disney's sixth principle)
239. 60 fps doubles the frames to render and roughly raises bitrate 50 to 70% for the same quality. Choose it only if the fast graphics really need it. (named practitioner - Fora Soft)
240. 30 and 60 fps both play cleanly on phone screens (60 and 120 Hz); 24 fps only plays cleanly where the player handles it. That is a reason to deliver at 30 or 60 and create the "on twos" look inside the file. (named practitioner - Fora Soft)

## 13. Loops and secondary motion in backgrounds

241. Drive ambient motion with sine waves: value = centre + amplitude x sin(2 pi t / period + phase). It loops perfectly when the shot length is a whole number of periods. (named practitioner - Game Developer "Squeezing more juice": procedural sine and cosine motion)
242. Layer two or three sines of different periods and sizes so the loop does not look like a pendulum. For wind on plants: a slow big sway plus a faster small flutter. (named practitioner - Game Developer)
243. Offset the phase of each object by its position, so a row of flags or reeds moves as a travelling wave, not in unison. (named practitioner - Game Developer: wind offset by world position)
244. Keep ambient motion below the threshold of attention: rotations of 1 to 3 degrees, position shifts of 2 to 6 pixels on a 1080-wide frame, periods of 2 to 5 seconds. If the eye goes to it, halve it. (my own derivation; no page gave numbers)
245. Loops use ease-in-out or sine motion, never ease-out; a symmetric curve is the one that repeats without a visible seam. (named practitioner - Josh Comeau)
246. Flags and cloth: the fixed edge barely moves, each segment farther out lags the previous by a few frames and moves more, which is the same child-delay rule as hair and capes (3 to 8 frames to settle at 24 fps). (named practitioner - RebusFarm follow-through numbers, applied)
247. Flames and glows: animate scale and opacity of a few soft shapes at unrelated rates (for example periods of 0.3, 0.5 and 0.8 s) and never loop them in step. (named practitioner - Game Developer: scale and opacity of transparent circles for bonfires and lamps; the periods are my own derivation)
248. Clouds and far scenery drift linearly and very slowly, at the far-layer parallax rate; they are the one place constant speed is right. (my own derivation from rules 12 and 187)
249. A still background behind moving characters is acceptable in limited animation, but in a 2 to 5 second shot one or two living details (smoke, a flag, water glint) stop the frame feeling like a slide. (named practitioner - limited animation practice via Wikipedia; the advice is my own derivation)

## 14. Comfort and safety on phones

250. Never flash more than three times in any one second. This is the hard line for photosensitive seizures. (official guideline - W3C WCAG 2.3.1)
251. A flash counts when brightness swings by 10% or more of full white and the darker state is below 0.80 relative luminance, and it is dangerous when it covers more than a quarter of the central 10 degrees of vision. On a phone held close a full-screen flash always exceeds that area. (official guideline - W3C WCAG 2.3.1 thresholds)
252. Saturated red flashes are treated more strictly than any other colour. Avoid red-to-dark flicker completely, even for battle scenes. (official guideline - W3C WCAG 2.3.1)
253. Practical limits for this team: at most one full-frame flash per impact, lasting 1 to 2 frames, with at least 350 ms before the next, and prefer flashing only the object. (my own derivation from the three-per-second rule)
254. The motion most likely to cause dizziness or nausea is large relative to the screen: full-screen wipes, big zooms, fast pans, exaggerated parallax and motion that covers a large virtual distance quickly. Small-area motion is much safer whatever its style. (named practitioner - Val Head, A List Apart; official guideline - WCAG 2.3.3)
255. Changes that do not move anything (fade, colour, blur) are unlikely to cause problems. When a transition would otherwise be a third full-screen move in a row, make it a cut or a short fade. (named practitioner - Val Head; official guideline - WCAG 2.3.3 excludes colour, blur and opacity from "motion animation")
256. Scaling and panning of large objects are the specific triggers named in browser accessibility guidance; a dissolve is the suggested gentler replacement. (official guideline - MDN / web.dev on reduced motion)
257. Do not chain big camera moves. Follow a whip pan, spin or zoom-through with at least one shot whose camera is still or only pushing slowly. (my own derivation from rules 254 to 256)
258. Mismatched directions add to discomfort: avoid backgrounds sliding one way while the subject or text slides the other at speed. (named practitioner - Val Head, on motion that opposes the expected direction)
259. Shake limits for comfort: keep the peak offset at or under about 1.5% of frame width, let it die within 250 to 400 ms, and never run continuous shake under text the viewer must read. (my own derivation from the game-feel numbers in rule 215)
260. Full-screen motion that carries no readable picture (whips, spins) is fine for a third of a second, but anything the viewer must read during a move has to be slow: about 1 to 2% of scale per second, or held still. (my own derivation)
261. Vestibular problems are common: about 8 million American adults report a chronic balance problem. Treat comfort as a normal audience need, not an edge case. (named practitioner - Val Head, citing US health statistics)
262. A viewer cannot turn on "reduced motion" for a video, so the restraint has to be built in. (my own derivation from WCAG's requirement that non-essential motion can be disabled)

## 15. Common mistakes

263. Everything linear. Fix: no position, scale or rotation move without an ease (rule 11). (official guideline - Carbon; Nielsen Norman Group)
264. Everything at once. Fix: one focal move, the rest staggered behind it by 1 to 3 frames (rules 2, 77 to 80). (official guideline - Material Design 1)
265. The same duration for everything. Fix: a duration ladder tied to size and distance (rules 5, 66, 69). (named practitioner - Val Head)
266. Overshoot everywhere. Fix: one bouncing hero per shot (rule 58). (my own derivation; web.dev says use bounce sparingly)
267. Too slow. Fix: start at interface speeds and trim; long animation reads as delay (rules 4, 74). (named practitioner - Nielsen Norman Group)
268. Easing the wrong way round: ease-in on entrances (sluggish start, sudden stop) or ease-out on exits (lingers on the way out). Fix: out for in, in for out (rules 13, 14). (official guideline - Material, Fluent)
269. No hierarchy: background loops as big as the hero move. Fix: three ranks (rule 3). (my own derivation)
270. Animating all parts of a character at once with the same keys, so it turns like a board. Fix: layer the animation and offset the children (rules 158 to 162). (named practitioner - School of Motion lists this among the most common beginner errors)
271. Letting the software interpolate between two poses and accepting the result. Fix: shape the curve yourself; auto in-betweens are evenly spaced and lifeless. (named practitioner - School of Motion)
272. Stiff symmetrical poses and floating characters. Fix: asymmetry, weight shifts, contact (rules 167 to 169). (named practitioner - School of Motion)
273. Text that animates in beautifully and leaves before it can be read. Fix: reading time counted from rest (rules 93, 94, 100). (my own derivation from the Netflix reading-speed standard)
274. Motion blur switched on for everything, hiding contacts. Fix: smears and multiples by choice (rules 142, 143). (named practitioner - School of Motion)
275. No reference. Fix: film the action on a phone and step through it for timing, not for tracing. (named practitioner - School of Motion)

## 16. How motion is planned

276. Plan the whole structure before animating anything. An animatic (rough still frames cut to the voice and music) exposes timing, composition and transition problems while they are cheap to fix. (named practitioner - School of Motion)
277. Use the real or a scratch voice track to set every length; the voice defines the duration of each beat. Note under each rough frame the key motion, sound effect and spoken words. (named practitioner - School of Motion)
278. Lock timing at the animatic. After that point no new story beats and no changes to overall lengths; animation fills the time, it does not renegotiate it. (common tutorial practice - animation production guides, seen as a search excerpt)
279. Keep a dope sheet (exposure sheet): one row per frame, with columns for action notes, the dialogue broken into sounds on the exact frames where they fall, each layer's drawing or pose, and camera instructions. For a coded video this is a table of frame number, word, pose, graphic event and camera. (named practitioner - traditional exposure sheet, via Wikipedia)
280. Work pose to pose: decide the key poses and the frames they land on first, then add breakdowns and in-betweens. It keeps composition and timing under control; drawing straight ahead is only for chaotic things such as fire and smoke. (named practitioner - Disney's fourth principle)

---

## Table A - Easing curves

| Name | cubic-bezier or formula (t from 0 to 1) | Use it for | Source |
|---|---|---|---|
| Linear | (0, 0, 1, 1); f = t | Fades, constant spins, scrolling loops, rolling digits | Material tokens |
| CSS ease-out family: sine out | (0.61, 1, 0.88, 1); sin(pi t / 2) | Gentle drift to rest | easings.net |
| Quad out | (0.5, 1, 0.89, 1); 1 - (1 - t)^2 | Mild entrance; GSAP's default ease | easings.net, GSAP |
| Cubic out | (0.33, 1, 0.68, 1); 1 - (1 - t)^3 | Default entrance for most graphics | easings.net |
| Quart out | (0.25, 1, 0.5, 1); 1 - (1 - t)^4 | Snappier entrance, objects from frame edge | easings.net |
| Quint out | (0.22, 1, 0.36, 1); 1 - (1 - t)^5 | Quick "arrive and settle" | easings.net, web.dev |
| Expo out | (0.16, 1, 0.3, 1); 1 - 2^(-10 t) | Incoming half of a whip pan, snap zoom, recoil | easings.net |
| Circ out | (0, 0.55, 0.45, 1); sqrt(1 - (t - 1)^2) | Very fast start with rounded landing | easings.net |
| Cubic in | (0.32, 0, 0.67, 0); t^3 | Exits, falling into a hit | easings.net |
| Quart in / quint in | (0.5, 0, 0.75, 0) / (0.64, 0, 0.78, 0) | Stronger exits, outgoing half of a whip | easings.net |
| Expo in | (0.7, 0, 0.84, 0); 2^(10 t - 10) | Zoom-through exit | easings.net |
| Sine in-out | (0.37, 0, 0.63, 1); -(cos(pi t) - 1) / 2 | Idle loops, breathing, sway | easings.net |
| Cubic in-out | (0.65, 0, 0.35, 1); t < 0.5: 4 t^3, else 1 - (-2 t + 2)^3 / 2 | On-screen A to B moves | easings.net |
| Quart / quint / expo in-out | (0.76, 0, 0.24, 1) / (0.83, 0, 0.17, 1) / (0.87, 0, 0.13, 1) | Dramatic A to B, full-screen moves | easings.net |
| Back out | (0.34, 1.56, 0.64, 1); 1 + 2.70158 (t - 1)^3 + 1.70158 (t - 1)^2 | Pop-in with 10% overshoot | easings.net |
| Back in | (0.36, 0, 0.66, -0.56); 2.70158 t^3 - 1.70158 t^2 | Exit with a small pull-back (anticipation) first | easings.net |
| Back in-out | (0.68, -0.6, 0.32, 1.6) | Anticipate, move, overshoot in one curve | easings.net |
| Elastic out | 2^(-10 t) sin((10 t - 0.75) (2 pi / 3)) + 1 | Springy wobble; needs 800 to 1,200 ms | easings.net, web.dev |
| Bounce out | four parabolas, n1 = 7.5625, d1 = 2.75 (see formulas) | Object dropped onto a surface | easings.net |
| Material 1 standard | (0.4, 0, 0.2, 1) | Moves that stay on screen, grow and shrink | Material 1 |
| Material 1 deceleration | (0, 0, 0.2, 1) | Entering | Material 1 |
| Material 1 acceleration | (0.4, 0, 1, 1) | Leaving | Material 1 |
| Material 1 sharp | (0.4, 0, 0.6, 1) | Leaves but may return | Material 1 |
| Material 3 standard | (0.2, 0, 0, 1) | General on-screen moves | Material 3 tokens |
| Material 3 standard decelerate / accelerate | (0, 0, 0, 1) / (0.3, 0, 1, 1) | Ordinary enter / exit | Material 3 tokens |
| Material 3 emphasized decelerate / accelerate | (0.05, 0.7, 0.1, 1) / (0.3, 0, 0.8, 0.15) | Hero enter / exit | Material 3 tokens |
| Carbon standard productive / expressive | (0.2, 0, 0.38, 0.9) / (0.4, 0.14, 0.3, 1) | Routine / important on-screen moves | IBM Carbon |
| Carbon entrance productive / expressive | (0, 0, 0.38, 0.9) / (0, 0, 0.3, 1) | Routine / important entrances | IBM Carbon |
| Carbon exit productive / expressive | (0.2, 0, 1, 0.9) / (0.4, 0.14, 1, 1) | Routine / important exits | IBM Carbon |
| Fluent decelerate | (0, 0, 0, 1) | Objects entering the scene at "extreme velocity" | Microsoft Fluent |
| Fluent accelerate | (1, 0, 1, 1) | Objects leaving the scene | Microsoft Fluent |
| Spring, no bounce | damping ratio 1.0 (Apple bounce 0; Material "effects" springs) | Smooth natural stop | Apple, Material 3 |
| Spring, slight bounce | damping ratio about 0.7 to 0.9 (Apple bounce 0.15; Material spatial 0.9) | Lively but polite pop | Apple, Material 3 |
| Spring, clear bounce | damping ratio about 0.45 to 0.65 (react-spring wobbly / gentle; Remotion default 0.5) | Comic hero pop | react-spring, Remotion |

Apple's Human Interface Guidelines page could not be read (script-only page), so no Apple bezier values are listed; Apple's current system is spring-based rather than bezier-based according to the WWDC talk.

## Table B - Recommended durations

Frames are rounded to whole frames. "Basis" says where the number comes from.

| # | Kind of motion | Duration (ms) | Frames at 30 fps | Frames at 60 fps | Basis |
|---|---|---|---|---|---|
| 1 | Tiny state change (tick, highlight, colour snap) | 70 to 110 | 2 to 3 | 4 to 7 | Carbon fast-01 / fast-02; NN/g 100 ms |
| 2 | Simple fade in or out of a small element | 110 to 150 | 3 to 5 | 7 to 9 | Carbon fast-02, moderate-01 |
| 3 | Caption word pop | 100 to 150 | 3 to 4 | 6 to 9 | My derivation (most frequent move must be shortest) |
| 4 | Small icon or label pop-in | 150 to 250 | 5 to 8 | 9 to 15 | Carbon moderate-01; Val Head 200 to 300; Material short3 to medium1 |
| 5 | Small element exit | 100 to 200 | 3 to 6 | 6 to 12 | Material 1 leaving 195 ms; exits shorter (NN/g) |
| 6 | Medium object entering (sign, card, speech bubble) | 225 to 300 | 7 to 9 | 14 to 18 | Material 1 entering 225, typical 300; Carbon 240; NN/g 200 to 300 |
| 7 | Medium object leaving | 195 to 250 | 6 to 8 | 12 to 15 | Material 1 195; NN/g 200 to 250 |
| 8 | Large object entering from a frame edge | 350 to 500 | 11 to 15 | 21 to 30 | Material 1 up to 375, +30% for large; Val Head 400 to 500; Carbon slow-01 400 |
| 9 | Large object leaving | 250 to 350 | 8 to 11 | 15 to 21 | Exit shorter than entrance (NN/g, Material) |
| 10 | On-screen move from A to B, short distance | 150 to 250 | 5 to 8 | 9 to 15 | Carbon moderate-01 / 02 |
| 11 | On-screen move from A to B, across the frame | 300 to 450 | 9 to 14 | 18 to 27 | Material 300 to 375; NN/g 400 "big movements" |
| 12 | Title or hero text entrance | 250 to 400 | 8 to 12 | 15 to 24 | My derivation from rows 6 and 8 |
| 13 | Pop with overshoot (back ease) | 250 to 400 | 8 to 12 | 15 to 24 | My derivation; Apple spring examples 400 to 600 perceptual |
| 14 | Spring pop including settle | 400 to 800 | 12 to 24 | 24 to 48 | Apple 0.4 to 0.6 s; Remotion default settles in about 0.8 s (my calculation) |
| 15 | Bounce or elastic with several wobbles | 800 to 1,200 | 24 to 36 | 48 to 72 | web.dev |
| 16 | Emphasis pulse (100 to 110 to 100%) | 200 to 300 | 6 to 9 | 12 to 18 | freegamesprites pulse; duration my derivation |
| 17 | Quick-in / slow-out highlight | 125 in, 450 out | 4 in, 14 out | 8 in, 27 out | Josh Comeau |
| 18 | Stagger gap, items in a list | 20 to 50 | 1 | 1 to 3 | Material 1 (20 ms max); designhubs; Motion / Flutter 50 ms |
| 19 | Stagger gap, larger objects or sections | 50 to 100 | 2 to 3 | 3 to 6 | designhubs; GSAP 100 ms examples |
| 20 | Whole staggered group, first start to last start | under 500 | under 15 | under 30 | designhubs |
| 21 | Anticipation dip before a graphic pop | 67 to 133 | 2 to 4 | 4 to 8 | My derivation |
| 22 | Character wind-up, normal / huge | 100 to 167 / 250 to 420 | 3 to 5 / 8 to 13 | 6 to 10 / 15 to 25 | freegamesprites |
| 23 | Hit-stop, light / medium / heavy | 33 to 50 / 67 to 100 / 100 to 150 | 1 / 2 to 3 / 3 to 5 | 2 to 3 / 4 to 6 / 6 to 10 | freegamesprites, uhiyama-lab, DEV tutorial (60 to 120 ms) |
| 24 | Hit flash, normal / critical | 33 / 67 | 1 / 2 | 2 / 4 | freegamesprites |
| 25 | Screen shake, light / heavy | 100 / 250 | 3 / 8 | 6 / 15 | freegamesprites |
| 26 | Impact particles' lifetime | 200 to 400 | 6 to 12 | 12 to 24 | freegamesprites |
| 27 | Recoil or knock-back to rest | 200 to 400 | 6 to 12 | 12 to 24 | freegamesprites |
| 28 | Smear frame | 1 to 2 frames | 1 to 2 | 2 to 3 | Wikipedia, CG-Wire (1 to 2 frames at 24 fps) |
| 29 | Squash on contact | 33 to 67 | 1 to 2 | 2 to 4 | My derivation; settle 1 to 3 frames at 24 fps (RebusFarm) |
| 30 | Child joint lag (per joint down a limb) | 40 to 125 | 1 to 4 | 3 to 8 | RebusFarm (1 to 3 frames at 24 fps); School of Motion (1 to 2 frames) |
| 31 | Hair, cape, plume settling after a stop | 170 to 330 | 5 to 10 | 10 to 20 | RebusFarm (4 to 8 frames at 24 fps) |
| 32 | Draw-on, short arrow | 300 to 500 | 9 to 15 | 18 to 30 | Noble Desktop example about 13 frames; my derivation |
| 33 | Draw-on, long route across a map | 600 to 1,200 | 18 to 36 | 36 to 72 | My derivation |
| 34 | Map region colour spread | 400 to 800 | 12 to 24 | 24 to 48 | My derivation |
| 35 | Counter count-up | 600 to 1,200 | 18 to 36 | 36 to 72 | My derivation |
| 36 | Whip pan (animated, both halves) | 250 to 350 | 8 to 10 | 15 to 21 | My derivation; live-action splice is about 24 frames (PremiumBeat) |
| 37 | Snap zoom | 133 to 200 | 4 to 6 | 8 to 12 | My derivation |
| 38 | Zoom-through or spin transition | 300 to 500 | 9 to 15 | 18 to 30 | My derivation; Material full-screen 375; Material 3 long 450 to 600 |
| 39 | Full-screen wipe or slide | 300 to 500 | 9 to 15 | 18 to 30 | Material 1 375 ms; Val Head 400 to 500 |
| 40 | Background dim or slow colour change | 700 | 21 | 42 | Carbon slow-02 |
| 41 | Minimum time any text is readable at rest | 833, or characters / 20 s if longer | 25 | 50 | Netflix timed-text guide |
| 42 | Text stays after its spoken word ends | 500 or more | 15 | 30 | Netflix timed-text guide |
| 43 | Gap between two captions | 2 frames | 2 | 2 to 4 | Netflix timed-text guide |
| 44 | Blink | 100 to 200 | 3 to 6 | 6 to 12 | My derivation (no reliable source read) |
| 45 | Breathing cycle | 3,000 to 4,000 | 90 to 120 | 180 to 240 | My derivation |
| 46 | Slow push-in | whole shot, 1 to 2% scale per second | n/a | n/a | My derivation; tool defaults about 2% per second |

## Ready formulas

All take `t` as progress from 0 to 1 unless stated, where `t = clamp((frame - start_frame) / duration_frames, 0, 1)`, and return progress to feed into `value = a + (b - a) * e`.

**Ease-out cubic (and the general power family)**

```
ease_out(t, p=3)  = 1 - (1 - t) ** p          # p=2 quad, 3 cubic, 4 quart, 5 quint
ease_in(t, p=3)   = t ** p
ease_out_expo(t)  = 1 if t >= 1 else 1 - 2 ** (-10 * t)
```

**Ease-in-out**

```
ease_in_out(t, p=3) = 2 ** (p - 1) * t ** p            if t < 0.5
                      1 - (-2 * t + 2) ** p / 2        otherwise
ease_in_out_sine(t) = -(cos(pi * t) - 1) / 2
# asymmetric (short accelerate, long decelerate): evaluate the bezier (0.4, 0, 0.2, 1) as described below
```

To evaluate any cubic-bezier(x1, y1, x2, y2) at time `t`: solve `x(u) = 3(1-u)^2 u x1 + 3(1-u) u^2 x2 + u^3 = t` for `u` (a few Newton steps or bisection), then return `y(u) = 3(1-u)^2 u y1 + 3(1-u) u^2 y2 + u^3`.

**Back / overshoot**

```
ease_out_back(t, s=1.70158) = 1 + (s + 1) * (t - 1) ** 3 + s * (t - 1) ** 2
ease_in_back(t, s=1.70158)  = (s + 1) * t ** 3 - s * t ** 2
# peak overshoot = 4 s^3 / (27 (s + 1)^2):  s=1.17 -> 5%,  1.70158 -> 10%,  2.16 -> 15%,  2.59 -> 20%
```

**Damped spring (step from 0 to 1, starting at rest; `time` in seconds)**

```
w  = sqrt(stiffness / mass)                    # natural frequency, rad/s
z  = damping / (2 * sqrt(stiffness * mass))    # damping ratio
if z < 1:                                      # bouncy
    wd = w * sqrt(1 - z * z)
    x  = 1 - exp(-z * w * time) * (cos(wd * time) + (z * w / wd) * sin(wd * time))
elif z == 1:                                   # smooth, fastest without bounce
    x  = 1 - exp(-w * time) * (1 + w * time)
# peak overshoot      = exp(-pi * z / sqrt(1 - z*z))        z 0.4 -> 25%, 0.5 -> 16%, 0.6 -> 9.5%, 0.7 -> 4.6%
# time of first peak  = pi / wd
# settled within 2%   ~ 4 / (z * w)
# design from a feel: choose peak time T and ratio z, then  w = pi / (T * sqrt(1 - z*z)),  stiffness = w*w (mass 1),  damping = 2*z*w
# Apple-style:        stiffness = (2 * pi / perceptual_duration) ** 2  with mass 1
```

Overshoot added after an ordinary move (the Ebberts expression, for when a keyed move should wobble on arrival), `time` in seconds after arrival and `v` the speed on arrival in units per second:

```
offset = (v / (2 * pi * freq)) * sin(2 * pi * freq * time) * exp(-decay * time)      # freq = 3, decay = 5 are the usual defaults
```

Bounce on a surface (parabolas): after landing with speed `v`, each bounce `n` launches at `v * e**n` (e = 0.7), lasts `2 * v * e**n / g`, and inside a bounce `height = d * (launch_speed - g * d / 2)` where `d` is time since that bounce began.

**Decaying shake**

```
# simple, one impact at time 0 (time in seconds):
k      = 1 - time / shake_time                 # 1 -> 0;  shake_time 0.10 light, 0.25 heavy
amp    = max_offset * max(k, 0) ** 2           # max_offset: about 0.3-0.5% of frame width light, 1-1.5% heavy
dx     = amp * noise(seed_x, time * freq)      # smooth noise in -1..1;  freq about 20-30 per second for impacts, 1 for hand-held drift
dy     = amp * noise(seed_y, time * freq)
angle  = max_angle * max(k, 0) ** 2 * noise(seed_r, time * freq)     # max_angle up to 2 degrees, heaviest hits only

# trauma version, several impacts adding up:
trauma = min(1, trauma + hit_strength)         # 0.3-0.4 per ordinary hit
trauma = max(0, trauma - 4.0 * dt)             # drains in about a quarter second from full
shake  = trauma ** 2                           # multiply max_offset and max_angle by this
```

(The 20 to 30 per second noise rate for impacts is my own starting value; the sources give the amplitude, decay and the squared-trauma rule but not a frequency.)

**Stagger**

```
delay(i)           = i * gap                               # gap 0.02-0.05 s list items, 0.05-0.10 s larger objects
delay(i)           = total * i / (n - 1)                   # fixed total ("amount"), keep total under about 0.5 s
delay(i)           = total * ease(i / (n - 1))             # eased distribution: gaps shrink or grow along the wave
delay_from_centre  = gap * abs(i - (n - 1) / 2)
delay_ripple       = distance(item_position, origin) / wave_speed
t_i                = clamp((time - start - delay(i)) / duration, 0, 1)
```

**Smear stretch (volume-preserving, along the direction of travel)**

```
speed   = distance moved since the previous frame (pixels)
stretch = clamp(1 + k * speed / object_length, 1, max_stretch)     # k about 0.5-1.0;  max_stretch 1.4 normal action, 2.0-3.0 for a one-frame smear
scale_along_motion  = stretch
scale_across_motion = 1 / stretch                                  # keeps the area constant
rotate the scaling axes to atan2(dy, dx) so the stretch follows the path
# single smear frame between far-apart poses: draw the object stretched from the old position to the new one
#   length = object_length + distance,  width = object_width * object_length / length  (not thinner than about 40%)
```

(The constants k, max_stretch and the 40% floor are my own starting values; the sources give the principle and the 1 to 2 frame length but no numbers.)

**Other small ones used above**

```
counter_text      = format(round(start + (end - start) * ease_out(t, 3)))
reading_hold_s    = max(0.833, characters / 20) + entrance_s        # use 17 instead of 20 for young viewers
parallax_shift    = camera_shift * (subject_distance / layer_distance)
zoom(t)           = s0 * (s1 / s0) ** ease(t)                       # exponential (constant-ratio) zoom
idle(t)           = centre + amp * sin(2 * pi * time / period + phase)
child_lag_angle   = own_angle(time) + k * (parent_angle(time) - parent_angle(time - lag))   # lag 0.04-0.12 s per joint
shutter_samples   = render at time + (j / n) * (shutter_angle / 360) / fps for j in 0..n-1, then average
```

---

## Pages actually read

Official guidelines and documentation
1. IBM Carbon Design System - Motion overview - https://carbondesignsystem.com/elements/motion/overview/
2. Microsoft Learn - Timing and easing (Windows apps) - https://learn.microsoft.com/en-us/windows/apps/design/motion/timing-and-easing
3. Microsoft Fluent 2 - Motion - https://fluent2.microsoft.design/motion
4. Material Design 1 - Duration and easing - https://m1.material.io/motion/duration-easing.html
5. Material Design 1 - Choreography - https://m1.material.io/motion/choreography.html
6. Material Components for Android - Motion theming (Material 3 easing, duration and spring tokens) - https://raw.githubusercontent.com/material-components/material-components-android/master/docs/theming/Motion.md
7. Android Developers - Customize animations (Compose) - https://developer.android.com/develop/ui/compose/animation/customize
8. Apple WWDC 2023 - Animate with springs - https://developer.apple.com/videos/play/wwdc2023/10158/
9. W3C - Understanding SC 2.3.3 Animation from Interactions - https://www.w3.org/WAI/WCAG21/Understanding/animation-from-interactions.html
10. W3C - Understanding SC 2.3.1 Three Flashes or Below Threshold - https://www.w3.org/WAI/WCAG21/Understanding/three-flashes-or-below-threshold.html
11. MDN - prefers-reduced-motion - https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion
12. web.dev - prefers-reduced-motion - https://web.dev/articles/prefers-reduced-motion
13. web.dev - Choosing the right easing - https://web.dev/articles/choosing-the-right-easing
14. Netflix - Timed Text Style Guide: Subtitle Timing Guidelines - https://partnerhelp.netflixstudios.com/hc/en-us/articles/360051554394-Timed-Text-Style-Guide-Subtitle-Timing-Guidelines
15. Netflix - English Timed Text Style Guide - https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-Timed-Text-Style-Guide
16. GSAP - Eases - https://gsap.com/docs/v3/Eases/
17. GSAP - Staggers - https://gsap.com/resources/getting-started/Staggers/
18. Motion - stagger - https://motion.dev/docs/stagger
19. react-spring - Configs - https://www.react-spring.dev/docs/advanced/config
20. Remotion - spring() - https://www.remotion.dev/docs/spring
21. Godot Engine docs - Cutout animation - https://docs.godotengine.org/en/stable/tutorials/animation/cutout_animation.html

Easing references
22. easings.net (list of named easings) - https://easings.net/
23. easings.net source - easing functions - https://github.com/ai/easings.net/blob/master/src/easings/easingsFunctions.ts
24. easings.net source - cubic-bezier values - https://raw.githubusercontent.com/ai/easings.net/master/src/easings.yml
25. Dan Ebberts, MotionScript - Realistic bounce and overshoot - https://www.motionscript.com/articles/bounce-and-overshoot.html

Named practitioners, schools and blogs
26. Nielsen Norman Group - Executing UX animations: duration and motion characteristics - https://www.nngroup.com/articles/animation-duration/
27. Val Head - How fast should your UI animations be? - https://valhead.com/2016/05/05/how-fast-should-your-ui-animations-be/
28. Val Head, A List Apart - Designing safer web animation for motion sensitivity - https://alistapart.com/article/designing-safer-web-animation-for-motion-sensitivity/
29. Josh W. Comeau - An interactive guide to CSS transitions - https://www.joshwcomeau.com/animation/css-transitions/
30. Josh W. Comeau - A friendly introduction to spring physics - https://www.joshwcomeau.com/animation/a-friendly-introduction-to-spring-physics/
31. UX Magazine - Creating usability with motion: the UX in Motion manifesto - https://uxmag.com/articles/creating-usability-with-motion-the-ux-in-motion-manifesto
32. Toptal - Motion design principles - https://www.toptal.com/designers/ui/motion-design-principles
33. School of Motion - Using the graph editor in After Effects - https://www.schoolofmotion.com/blog/graph-editor-after-effects
34. School of Motion - New to 2D character animation? Most common mistakes - https://schoolofmotion.com/blog/new-to-2d-character-animation-here-are-the-most-common-mistakes-and-how-to-avoid-them
35. School of Motion - Should you use motion blur in After Effects? - https://schoolofmotion.com/blog/motion-blur-after-effects
36. School of Motion - Animation tricks: follow-through in After Effects - https://www.schoolofmotion.com/blog/animation-tricks-follow-through-after-effects
37. School of Motion - How to simulate camera shake in After Effects - https://www.schoolofmotion.com/blog/how-to-simulate-camera-shake-adobe-after-effects
38. School of Motion - What are animatics and why are they important? - https://schoolofmotion.com/blog/what-are-animatics-and-why-are-they-important
39. Pro Video Coalition - Deeper modes of expression: time (delays, follow the leader) - https://www.provideocoalition.com/dmoe6_time/amp/
40. Pro Video Coalition - Deeper modes of expression: wiggle - https://www.provideocoalition.com/dmoe9_wiggle/
41. RebusFarm - Follow through and overlapping action - https://rebusfarm.net/blog/follow-through-and-overlapping-action-the-animation-principle-that-prevents-stiff-motion
42. GarageFarm - Follow through and overlapping action in animation - https://garagefarm.net/blog/follow-through-and-overlapping-action-in-animation
43. CG-Wire - How smear frames enhance animation - https://blog.cg-wire.com/smear-frames/
44. CG-Wire - The art of stepped animation - https://blog.cg-wire.com/stepped-animation
45. Animating on the ones, twos and threes (animator's published notes) - https://publish.obsidian.md/mister-chad/animation/animating+on+the+ones%2C+two%2C+and+threes
46. IdeaRocket - Frame rate in animation: the myth of "higher is better" - https://idearocketanimation.com/28671-frame-rate-in-animation-the-myth-of-higher-is-better/
47. Fora Soft - Frame rate 24 / 60 / 120 fps, judder and motion blur - https://www.forasoft.com/learn/video-encoding/articles/frame-rate-24-60-120-fps-judder-motion-blur
48. No Film School - How to do a whip pan - https://nofilmschool.com/how-to-do-a-whip-pan
49. PremiumBeat - Create seamless transitions with the whip pan - https://www.premiumbeat.com/blog/create-seamless-transitons-whip-pan/
50. PremiumBeat - Kinetic typography tutorials (thin: topic list only) - https://www.premiumbeat.com/blog/kinetic-typography-tutorial
51. Noble Desktop - Trim paths in After Effects - https://www.nobledesktop.com/learn/after-effects/trim-paths
52. Noble Desktop - Number counter in After Effects - https://www.nobledesktop.com/learn/after-effects/number-counter
53. designhubs - Delay and stagger - https://designhubs.pages.dev/motion/mo06-delay-and-stagger
54. Adobe Community - Parallax scale with null object (forum answers) - https://community.adobe.com/t5/after-effects/parallax-scale-with-null-object/m-p/9941626
55. Descript help - Ken Burns animation (thin: options only) - https://help.descript.com/effects-animations-transitions/ken-burns-animation

Game feel
56. Game Developer - Squeezing more juice out of your game design - https://www.gamedeveloper.com/design/squeezing-more-juice-out-of-your-game-design-
57. uhiyama-lab - A game feel primer with hit stop, flash, shake and sound (Unity) - https://uhiyama-lab.com/en/notes/unity/unity-game-feel-hit-feedback/
58. DEV Community - Godot 4 screen shake and hit stop in one script - https://dev.to/saltmire/godot-4-screen-shake-and-hit-stop-in-one-script-11eh
59. freegamesprites - Game feel: 2D combat juice tricks - https://freegamesprites.com/es/news/game-feel-2d-combat-juice-tricks
60. GameDev.tv community - Enhanced camera shake with Perlin noise (after Eiserloh's talk) - https://community.gamedev.tv/t/enhanced-camera-shake-with-perlin-noise/204230

Reference articles
61. Wikipedia - Twelve basic principles of animation - https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation
62. Wikipedia - Follow through and overlapping action - https://en.wikipedia.org/wiki/Follow_through_and_overlapping_action
63. Wikipedia - Squash and stretch - https://en.wikipedia.org/wiki/Squash_and_stretch
64. Wikipedia - Smear frame - https://en.wikipedia.org/wiki/Smear_frame
65. Wikipedia - Cutout animation - https://en.wikipedia.org/wiki/Cutout_animation
66. Wikipedia - Limited animation - https://en.wikipedia.org/wiki/Limited_animation
67. Wikipedia - Exposure sheet - https://en.wikipedia.org/wiki/Exposure_sheet
68. Wikipedia - Multiplane camera - https://en.wikipedia.org/wiki/Multiplane_camera
69. Wikipedia - Parallax scrolling - https://en.wikipedia.org/wiki/Parallax_scrolling
70. Wikipedia - Rotary disc shutter (shutter angle) - https://en.wikipedia.org/wiki/Rotary_disc_shutter
71. Wikipedia - Whip pan - https://en.wikipedia.org/wiki/Whip_pan
72. Wikipedia - Kinetic typography - https://en.wikipedia.org/wiki/Kinetic_typography
73. Wikipedia - Rapid serial visual presentation (thin: no numbers) - https://en.wikipedia.org/wiki/Rapid_serial_visual_presentation

Total: 73 pages opened and read, of which about 68 gave usable content. In addition, about 25 web searches were run; where a rule rests only on a search-result excerpt and not on a page I opened, the rule says "seen as a search excerpt".

## Honest notes on gaps

- **Pages that would not load** (so nothing from them is used): Material 3 and Material 2 motion pages and Apple's Human Interface Guidelines motion page (script-only, returned empty); Adobe's After Effects help pages on keyframe speed and expression examples (blocked); Toon Boom Harmony's cut-out rig page (not found); the BBC subtitle guidelines and Ofcom's flashing-images guidance (blocked); SAP Fiori motion; two UX Collective articles (one on overshoot in interface animation); Animation Mentor's blink article; three game-juice pages that turned out to be empty placeholders; the "Art of Screenshake" recreation devlog. Material 3 values come from the Material Components for Android documentation instead, which publishes the same tokens.
- **After Effects "easy ease = 33.33% influence"** is widely repeated, but I could not open Adobe's page to confirm it, so the number is not stated as a rule.
- **Apple spring conversion**: the stiffness relation is quoted; the damping formula in the talk summary I received was garbled, so it is left out. The usual reading (damping ratio = 1 - bounce) is not confirmed here.
- **Overshoot percentages for pop-ins (105 to 120%)**: no authoritative page gives a range. The only sourced figure is a 1.0 to 1.1 to 1.0 pulse from a game-feel guide, plus the 10% built into the standard back ease (calculated). The working ranges in rule 42 are mine.
- **Squash, stretch and smear amounts in percent**: no page read gives numbers; all percentages and the smear formula constants are my own starting values.
- **Whip pan, snap zoom, spin and zoom-through timings for animated graphics**: tutorials read gave the method (same direction, same speed, cut in the blur, about 24 frames for a live-action splice) but no frame counts for motion-graphic versions. The frame counts are mine.
- **Slow push-in rate**: no cinematography source with a number was found; only software defaults (about 2% per second). The 1 to 2% per second advice is mine.
- **Parallax ratios**: the 1 / distance rule is geometry, not a quoted source; the only sourced ratio is the 16 : 2 : 1 game example.
- **Blink and breathing rates, idle loop sizes, flame and flag numbers**: nothing reliable was read; all are my own starting values and should be checked against reference footage.
- **Screen-shake frequency**: sources give amplitude, decay and the squared-trauma rule but no frequency; the 20 to 30 per second value is mine. Pixel amplitudes come from game guides without a stated screen resolution, so the conversion to percent of frame width is approximate.
- **"Juice it or lose it" and "The Art of Screenshake"**: the talks themselves are videos and were not watched; they are represented by written summaries (Game Developer and an implementation post) and search excerpts. The full list of Nijman's 30 steps was not found in text form.
- **Map-region fills, chat-screen messages, game-style text cards**: no tutorial specific to these was found; the rules are adaptations of masking, stagger, pop and reading-time rules.
- **Text reading time** uses subtitle standards (Netflix). Nothing was found on reading speed for large animated single words on a phone, which is probably faster than subtitle reading; treat the formula as a safe minimum rather than a measured optimum.
- **Timing charts** (the animator's spacing charts drawn on key drawings) were not covered by any page read; only exposure sheets and pose-to-pose are sourced.
- **Frame-rate advice on mixing stepped characters with smooth graphics** is my own synthesis; the sources support the parts (twos, strobing against moving backgrounds, 3:2 judder, soap-opera effect) but none describes this exact hybrid.
