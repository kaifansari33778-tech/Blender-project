# 02 - Objective measurement and comparison (Critic research file)

Purpose: give the Critic tool-based ways to check and compare our vertical Short (1080x1920, 60 fps, 70 to 95 s) against the local reference mp4 files, and to know where each tool stops being trustworthy. The Critic cannot hear and cannot watch motion, so everything here works from still frames, frame strips and numbers.

How to read the tags at the end of each rule:
- (study) = a paper or research summary I read (usually the abstract or a summary page, not the full paper).
- (official/standard) = a standards body or platform owner page.
- (tool documentation: NAME) = the tool's own documentation.
- (common practice) = widely repeated working practice, from tutorials, engineering blogs or encyclopaedia summaries.
- (my own derivation) = my own reasoning or arithmetic; not sourced; test before trusting.

Nothing in this file was run. Every command and snippet is marked "not run" unless it is copied word for word from official documentation, in which case it is marked "verbatim from docs".

---

## A. Ground rules for measuring instead of guessing

1. Always run the same measurement on the reference files and on our file with the same settings, and report the two numbers side by side; a number for our video alone means nothing. (my own derivation)
2. Treat every threshold in this file as a starting value to be tuned on the reference videos first, because every tool's default was chosen for live-action or broadcast material, not flat-colour animation. (my own derivation)
3. Report a measurement together with the tool, the settings and the exact file it was run on, so another agent can repeat it. (common practice)
4. A subjective score is only meaningful with its test context; scores from separate tests cannot be compared directly, so never compare a number from one setup with a number from another setup. (official/standard: ITU-T P.800.2 as summarised on the Mean opinion score page)
5. Prefer several simple measurements that can each be explained in one sentence over one clever combined score, because shot-detection research itself notes that combining scores helps but each score has known blind spots. (common practice)
6. When a number and the picture disagree, look at the picture again at full size before trusting either; then say which one you believe and why. (my own derivation)
7. Separate three kinds of finding in every report: measured fact (number and tool), observed fact (seen in a named frame), and opinion. (my own derivation)
8. Keep the per-frame data (CSV or text log) for every check, not only the summary, so that a strange summary can be traced to exact frame numbers. (common practice)
9. Convert all times to frame numbers at 60 fps (frame = round(seconds x 60)) so that findings can be handed to the Editor and Choreographer in the unit they build in. (my own derivation)

## B. File and delivery checks

10. Read container and stream facts with ffprobe using -show_format and -show_streams, restricted with -select_streams and -show_entries, and print as JSON with -of json so Python can parse it. (tool documentation: ffprobe)
11. ffprobe's -count_frames option counts the real number of frames per stream and reports it in the stream section; use it instead of trusting the header's frame count. (tool documentation: ffprobe)
12. Check that width is 1080, height is 1920, the pixel format is 4:2:0 (yuv420p) and there is no rotation tag, because a rotated or 4:4:4 file can play wrongly on phones. (my own derivation)
13. Compare r_frame_rate with avg_frame_rate; if they differ, or if real frame count divided by duration is not 60, suspect variable frame rate or dropped frames. (common practice; the ffprobe page I read does not define these fields, so this is from general use)
14. Use the vfrdet filter to confirm constant frame rate: it reports how many frames had a variable timestamp gap and how many had a constant one, plus min, max and average gap if any varied. (tool documentation: FFmpeg vfrdet)
15. As a second check, dump every frame's timestamp and confirm that all gaps equal 1/60 s; any gap twice that size is a dropped frame. (my own derivation)
16. YouTube's recommended upload settings are MP4 with the moov atom at the front (fast start), H.264 High Profile, progressive, 4:2:0, AAC-LC audio at 48 kHz, and BT.709 colour for SDR. (official/standard: YouTube Help)
17. YouTube's recommended SDR bitrate for 1080p is 8 Mbps at 24 to 30 fps and 12 Mbps at 48 to 60 fps; a 60 fps file far below 12 Mbps risks visible blocking on flat colour gradients after YouTube re-encodes it. (official/standard: YouTube Help for the numbers; the gradient remark is my own derivation)
18. YouTube's recommended stereo audio bitrate is 384 kbps and mono is 128 kbps, at 48 kHz. (official/standard: YouTube Help)
19. Check that colour primaries, transfer and matrix are tagged BT.709 and the range is limited (tv); untagged files can be shown too dark, too bright or with shifted colour by some players. (official/standard: YouTube Help for BT.709; the consequence is common practice)
20. blackdetect finds stretches that are almost fully black; its defaults are 2.0 s minimum duration, 0.98 picture-black ratio and 0.10 pixel-black threshold, so the duration must be lowered to catch short accidental black frames. (tool documentation: FFmpeg blackdetect)
21. To catch a single black frame, set blackdetect d to about one frame (0.017) and read the lavfi.black_start and lavfi.black_end tags, which are written regardless of the minimum duration. (tool documentation: FFmpeg blackdetect for the tags; the 0.017 value is my own derivation)
22. signalstats gives per-frame luma minimum, maximum, average, 10th and 90th percentiles, saturation statistics, hue median and the average frame-to-frame luma difference (YDIF); it is the cheapest per-frame brightness and saturation log. (tool documentation: FFmpeg signalstats)
23. Check the first and last frames by eye as well as by number, because an accidental blank first frame or a cut-off end card passes every codec check. (my own derivation)
24. Check audio and video stream durations separately; a difference of more than a frame or two means the tail of one stream is missing or padded. (my own derivation)

## C. Shot and cut detection

25. Most cut detectors score how different each pair of neighbouring frames is and declare a cut when the score passes a threshold; the differences between tools are the score and the threshold rule. (common practice)
26. FFmpeg's select filter exposes a "scene" value from 0 to 1 per frame, where higher means more likely a new scene; the documentation says comparing it against a value between 0.3 and 0.5 is "generally a sane choice". (tool documentation: FFmpeg select)
27. FFmpeg's scdet filter does the same job with a threshold expressed as a percentage of maximum change, default 10, with 8 to 14 described as good, and writes lavfi.scd.score on every frame. (tool documentation: FFmpeg scdet)
28. PySceneDetect's ContentDetector compares neighbouring frames in HSV (hue, saturation, brightness, optionally edges) with a default threshold of 27; it is meant for fast cuts. (tool documentation: PySceneDetect)
29. PySceneDetect's AdaptiveDetector uses the same score but compares it with a rolling average of nearby frames (default ratio 3.0, minimum content value 15, window 2), which reduces false cuts during fast camera movement. (tool documentation: PySceneDetect)
30. PySceneDetect's ThresholdDetector looks at average pixel brightness against a level (default 12) and is the one to use for fades to and from black. (tool documentation: PySceneDetect)
31. PySceneDetect's HistogramDetector compares brightness histograms of neighbouring frames (default threshold 0.2, 128 bins), and HashDetector compares perceptual hashes (default 0.35). (tool documentation: PySceneDetect)
32. PySceneDetect ignores cuts closer together than its minimum scene length, 15 frames in Python and 0.6 s on the command line; for a 60 fps Short with very fast cutting this must be lowered or real cuts are merged. (tool documentation: PySceneDetect for the defaults; the warning is my own derivation)
33. PySceneDetect can write a per-frame statistics CSV (-s / --stats); use it to plot the score and choose a threshold from the reference videos instead of guessing. (tool documentation: PySceneDetect)
34. Plain pixel-difference scores are very sensitive: fast camera movement, explosions or a light switching on cause false cuts, and they hardly react to soft transitions. (common practice, from the shot transition detection summary)
35. Histogram scores give fewer false cuts from in-shot motion, but two very different pictures can share a histogram, so they can miss real cuts. (common practice)
36. Edge-change scores react strongly to hard cuts and catch many soft ones, but in basic form miss wipes. (common practice)
37. Dissolves, wipes and fades are harder to detect than hard cuts, and one soft transition can be wrongly counted as two hard cuts. (common practice)
38. On the MSU shot boundary benchmark the best open tools score about 0.73 to 0.85 F1, with PySceneDetect about 0.73 to 0.75 and FFmpeg about 0.73, so expect roughly one in four boundaries to be missed or invented without tuning. (study: MSU benchmark page; the "one in four" reading is my own derivation)
39. A learned detector, TransNet V2, reports state-of-the-art results but its authors say perfect accuracy is still out of reach; it needs a deep-learning install, so treat it as optional. (study, abstract only)
40. In flat-colour animation expect these false cuts: a full-screen flash or colour pop, a fast whip pan or zoom, a large graphic or caption block popping in, and a background colour swap inside one shot. (my own derivation, extending the documented failure cases for flashes and fast motion)
41. In flat-colour animation expect these missed cuts: a cut between two shots that share the same background colour and layout, and any cut hidden inside a wipe or a matched zoom. (my own derivation)
42. Run two detectors of different kinds (for example FFmpeg scene score and PySceneDetect adaptive) and inspect only the frames where they disagree; agreement of two different scores is far more reliable than either alone. (my own derivation, following the documented advice that combining scores improves performance)
43. Verify every detected cut by saving the frame before and the frame after as a pair and looking at them; a cut list that has not been looked at is a guess. (common practice)
44. Decide and write down what counts as a "shot" for this style before counting: a pose swap inside the same background is a change inside a shot, not a cut, and the detector must be tuned so it agrees with that definition on the reference. (my own derivation)

## D. Shot length statistics (cinemetrics practice)

45. Average shot length is running time divided by number of shots; one worked example in the film literature is 117 minutes and 1,292 shots giving about 5.4 s. (common practice)
46. Shorter shots tend to read as faster and more urgent, longer shots as calmer, so shot length is a pacing measure, not a quality measure. (common practice)
47. Report the median shot length and the spread (10th and 90th percentiles, shortest, longest) as well as the mean, because a few long shots pull the mean up. (common practice in cinemetrics; I could not open a cinemetrics source page, so this is from general knowledge)
48. Shot lengths are usually strongly skewed with many short shots and a few long ones, so compare the whole distribution (a sorted list or histogram), not one number. (common practice; not confirmed from a page I read)
49. Also report shot length over time (for example the average per 10 s block), because a Short that starts fast and slows down has the same average as one that does the opposite. (my own derivation)
50. Measure separately the length of the opening shot and the time of the first cut, since the hook is judged in the first seconds. (my own derivation)

## E. Motion measurement

51. The simplest motion number is the mean absolute difference between neighbouring frames; FFmpeg's freezedetect uses exactly this across all components against a noise floor. (tool documentation: FFmpeg freezedetect)
52. signalstats YDIF gives the same idea (average luma difference from the previous frame) for every frame with no code. (tool documentation: FFmpeg signalstats)
53. Frame difference mixes together how much of the picture moved and how strongly its colours differ, so a small bright object moving on a dark background can score higher than a large low-contrast move. (my own derivation)
54. Report two difference numbers per frame: the mean absolute difference, and the fraction of pixels that changed by more than a small amount; the second says how much of the frame is alive. (my own derivation)
55. Optical flow estimates a per-pixel displacement between two frames and assumes a point keeps its brightness from one frame to the next. (common practice, optical flow summary)
56. Brightness constancy gives one equation for two unknowns at each pixel (the aperture problem), so flow along a straight edge or inside a flat area is ambiguous and must be filled in by smoothing. (common practice)
57. Flat-colour animation is mostly flat areas and clean edges, which is the worst case for optical flow: expect flow to be reliable only at corners, textured areas and outlines, and treat flow inside flat fills as invented. (my own derivation from the aperture problem)
58. Classical flow linearises the brightness equation and so only holds for small displacements; coarse-to-fine pyramids extend the range, but a pose swap that jumps a limb far in one frame is not a flow problem at all. (common practice for the first part; my own derivation for pose swaps)
59. OpenCV offers Lucas-Kanade (sparse, tracks chosen points), Farneback (dense, every pixel) and DIS (dense, fast); all run on CPU with opencv-python. (common practice; the OpenCV documentation pages refused my requests, so details are from general knowledge)
60. RAFT is a deep network for optical flow that builds correlation between all pairs of pixels and refines the flow repeatedly; its authors report large error reductions on standard benchmarks. (study, abstract only)
61. Learned flow models are usually trained on synthetic data and can generalise poorly to different footage, and all-pairs models can need very large memory at full HD, so RAFT is optional and unproven for this style. (common practice, optical flow summary)
62. Summarise flow per frame as median magnitude (overall movement), 95th percentile magnitude (fastest part), and fraction of pixels moving more than about one pixel (how much moves). (my own derivation)
63. Motion energy over time (the difference or flow magnitude plotted per frame) is the single most useful motion picture for a critic who cannot watch video: peaks are actions or cuts, flat zero stretches are holds. (my own derivation)
64. Remove cut frames from the motion series before averaging, otherwise each cut adds one huge value and the "motion" average mostly measures cutting rate. (my own derivation)
65. Compare the proportion of time spent in three states per shot: fully still, small ambient motion (blinks, drift), and large motion; this captures the feel of limited animation better than an average. (my own derivation)
66. Limited animation reuses drawings, holds characters still, moves only parts such as the mouth or eyes, and uses cycles; a reference in this family will show long near-zero difference stretches broken by short bursts. (common practice, limited animation summary)
67. Downscale frames (for example to 270x480) and convert to grey before differencing or flow, to make numbers stable against compression noise and fast enough to run on every frame. (common practice)
68. Compressed video is never perfectly still: one user report found frames seconds apart in a "still" video were not identical, so use a small tolerance instead of testing for zero. (common practice; seen only in a search summary)
69. Vision models themselves have been shown to perceive speed and direction poorly even from video, so motion questions must be answered with numbers and difference images, not by asking a model to look at two frames and guess. (study: TempCompass abstract)

## F. Holds, frozen frames, ones and twos, judder

70. freezedetect reports frozen stretches; its defaults are a noise tolerance of -60 dB (0.001) and a minimum duration of 2 s, and it writes freeze_start, freeze_duration and freeze_end tags. (tool documentation: FFmpeg freezedetect)
71. For animation holds lower the freezedetect duration to a few frames (for example 0.1 s) and raise the noise tolerance (for example -50 dB) until it finds the holds you can see in the reference; then use the same values on ours. (my own derivation)
72. mpdecimate drops frames that do not differ greatly from the previous frame, using an 8x8 block rule (hi 768, lo 320, frac 0.33); counting what it drops is a ready-made duplicate-frame counter. (tool documentation: FFmpeg mpdecimate)
73. Animating "on ones" means a new drawing every frame, "on twos" a new drawing every second frame (about 12 drawings a second at 24 fps), and "on threes or fours" is used for slow movement. (common practice, inbetweening summary)
74. Modern animation mixes rates within one shot, for example a character on twos over a background panning on ones, so measure cadence per region, not only per whole frame. (common practice, inbetweening summary)
75. In a 60 fps file, a drawing rate of 30 per second shows as runs of 2 identical frames, 24 per second as alternating runs of 2 and 3, 15 per second as runs of 4, and 12 per second as runs of 5. (my own derivation, simple arithmetic)
76. To find the drawing cadence, mark each frame as "same as previous" or "new" with a small tolerance, then list the lengths of the runs of identical frames while something is moving; the most common run length is the cadence. (my own derivation; a search found no published method for this exact task)
77. Do the cadence test inside a moving region only (for example a box around the character), because captions, camera drift or grain can make every full frame count as "new". (my own derivation)
78. Judder shows up as an irregular run pattern, such as 2,2,3,2,2,3 or a lone doubled frame in an otherwise smooth move; a regular pattern is a style choice, an irregular one is a fault. (my own derivation)
79. A smooth code-driven move at 60 fps (camera drift, slide-in) should have no repeated frames at all; any repeated frame inside such a move is a dropped frame or a rounding step. (my own derivation)
80. Slow moves rendered to whole pixels produce a stair pattern (several identical frames, then a one-pixel jump); check slow drifts for this by tracking a point's position per frame. (my own derivation)
81. Too few drawings, such as four a second, can break the illusion of motion; if our cadence is much slower than the reference in an action, expect it to read as choppy. (common practice, inbetweening summary)
82. Report holds as a list of (start frame, length in frames) per shot, and compare the distribution of hold lengths with the reference, since hold length is a core part of comedic and narrative timing. (my own derivation)
83. A hold that is exactly identical for seconds may be intended in limited animation; compare against whether the reference keeps a small "alive" motion (blink, drift, breathing) during its holds before calling it a fault. (my own derivation)

## G. Camera motion and easing curves

84. Camera motion between two frames can be estimated by finding corner points in one frame, tracking them into the next with pyramidal Lucas-Kanade, and fitting one global transform to the matched points. (common practice, LearnOpenCV tutorial)
85. cv2.estimateAffinePartial2D fits translation, rotation and uniform scale; translation is M[0,2] and M[1,2] and rotation is arctan2(M[1,0], M[0,0]). (common practice, LearnOpenCV tutorial)
86. Scale (zoom) per frame is sqrt(M[0,0]^2 + M[1,0]^2) from the same matrix; a slow push-in shows as a scale a little above 1 on every frame. (my own derivation; the tutorial does not extract scale)
87. Adding up the per-frame values gives the camera path over the shot; plotting it shows whether a drift is linear, eased or shaky. (common practice, LearnOpenCV tutorial)
88. Corner detection can return nothing on blurred, dark or textureless frames, and a large moving foreground subject can bias the estimate, so flat-colour shots with one big character may give no usable camera estimate. (common practice, LearnOpenCV tutorial)
89. One global transform cannot describe parallax (layers moving at different speeds); for layered 2.5D shots measure the background and foreground separately with two boxes and report the speed ratio. (common practice for the limitation; the two-box method is my own derivation)
90. An easing function describes how a value moves between two values over time; linear motion has equal steps per frame, ease-in has growing steps, ease-out has shrinking steps. (common practice)
91. The animation principle "slow in and slow out" means more drawings near the start and end of a move and fewer in the middle; measured, that is small per-frame steps at both ends and large steps in the middle. (common practice, twelve principles summary)
92. To extract an easing curve, track one clear point through the move, list its position per frame, normalise position and time to 0..1, and compare the curve's shape with the reference move. (my own derivation)
93. Summarise an easing curve with three numbers: total frames of the move, the fraction of time at which half the distance is covered (0.5 is symmetric), and peak speed divided by average speed (1.0 is linear; higher means stronger easing). (my own derivation)
94. Overshoot and settle show as the position passing its final value and coming back; measure the overshoot as a percentage of the travel and the settle time in frames. (my own derivation)
95. Anticipation is a preparatory move before an action; measured, it is a short move in the opposite direction just before the main move, and its absence is checkable from the position list. (common practice for the definition; the measurement is my own derivation)

## H. Reading motion from frame strips, contact sheets and onion skins

96. A contact sheet shows every frame of a roll at once in order so that frames can be compared and the best chosen; the video equivalent is a tiled grid of frames. (common practice)
97. FFmpeg's tile filter lays consecutive frames into a grid (default 6x5) with optional padding and margin; combined with select and scale it makes contact sheets and frame strips. (tool documentation: FFmpeg tile)
98. Onion skinning shows several frames at once as translucent layers so the animator can compare neighbouring drawings and keep the motion smooth; the Critic can build the same view by blending frames. (common practice)
99. For one action, build a strip of every single frame from a few frames before the action to a few after; never judge an action from frames sampled a quarter-second apart, because the wind-up and settle live in between. (my own derivation)
100. In an onion-skin blend, even gaps between ghost positions mean constant speed, gaps that widen mean acceleration and gaps that narrow mean slowing down; this is the animator's spacing chart read from pixels. (my own derivation from the slow in and slow out principle)
101. Natural movement mostly follows curved paths; draw the tracked positions of a hand or head as dots on one image and check the dots form a smooth arc and not a straight line or a zigzag. (common practice for arcs, twelve principles summary; the dot plot is my own derivation)
102. A difference image between two neighbouring frames (absolute difference, brightened) shows exactly which pixels changed, which is how to confirm that "only the mouth moved" or that a prop slid when it should not have. (common practice)
103. Loose parts should keep moving after the body stops and then settle (follow-through); on a strip, look for hair, cloth or props changing for a few frames after the body's last change. (common practice, twelve principles summary)
104. Label every tile in a strip with its frame number burned in, and keep strips to about 8 to 12 tiles per image, so each tile stays large enough to see the pose after the model resizes the image. (my own derivation)
105. Always build the matching strip from the reference for a similar action and view the two strips one above the other at the same scale. (my own derivation)

## I. Image similarity metrics and why none of them measures style

106. PSNR is computed from mean squared pixel error; it performs poorly as a predictor of what people see and is only fair for comparing the same content through the same kind of codec. (common practice, PSNR summary)
107. SSIM compares local brightness, local contrast and local structure in sliding windows, usually on luma, and ranges up to 1 for identical images. (common practice, SSIM summary)
108. SSIM was designed for still images, has no model of time, and some studies find it behaves much closer to mean squared error than usually claimed. (study, as summarised on the SSIM page)
109. MS-SSIM applies SSIM at several scales and is reported to match or beat single-scale SSIM on subjective databases. (study, as summarised on the SSIM page)
110. FFmpeg's ssim and psnr filters need two inputs of the same resolution, pixel format and frame count and compare frame by frame; they can write a per-frame log. (tool documentation: FFmpeg ssim, psnr)
111. PSNR, SSIM and VMAF are full-reference: they need the same picture twice (before and after encoding). Our video and the reference show different pictures, so these numbers are meaningless between them. (my own derivation from the definitions)
112. The correct use of PSNR/SSIM/VMAF in this team is to compare our own lossless or high-quality master with our own final encode, to prove the export did not damage the picture. (my own derivation)
113. VMAF predicts perceived quality on a 0 to 100 scale by combining detail-loss and information-fidelity features with a frame-difference feature, and was built for compression and scaling artefacts in adaptive streaming. (official/standard: Netflix VMAF FAQ; components from the VMAF summary page)
114. The default VMAF model assumes a 1080p TV viewed at three screen heights; scores are not comparable across resolutions; a separate phone model exists that gives higher scores to the same material. (official/standard: Netflix VMAF FAQ; phone model from the VMAF summary page)
115. VMAF scores can be inflated by pre- or post-processing that does not improve what people see, so even for encode checks it is a guide and not proof. (study, as summarised on the VMAF page)
116. FFmpeg's libvmaf filter takes the distorted video first and the reference second and only exists if FFmpeg was built with libvmaf; check the build before planning to use it. (tool documentation: FFmpeg libvmaf)
117. LPIPS compares deep network features of two images; its authors found deep features match human similarity judgements far better than PSNR or SSIM. It needs torch, so it is optional. (study, abstract only)
118. DISTS combines a structure comparison with a texture comparison in deep features and is built to tolerate swapping one patch of a texture for another. Optional (needs torch). (study, abstract only)
119. DreamSim is a learned similarity that judges layout, pose and content more like people do and focuses heavily on foreground objects; it still compares two specific images, not a style. Optional. (study, abstract only)
120. All of these answer "is image B the same picture as image A?"; none answers "was image B drawn in the same style as image A?", which is the Critic's real question. (my own derivation)

## J. Style features (optional, heavy models)

121. In neural style transfer, style is represented by correlations between a network's filter responses within a layer (the Gram matrix), which capture texture and colour patterns and ignore where things are. (study, as summarised on the neural style transfer page)
122. Gram-matrix style distance therefore rewards matching textures and colours, and is blind to drawing quality, proportions, staging and line confidence. (my own derivation)
123. CLIP learns image features by matching images with their captions, so its features describe what is in the picture more than how it is drawn. (study, abstract only, plus my own derivation for the second half)
124. Images can be close in CLIP's feature space while being clearly different to the eye ("CLIP-blind pairs"), and models built on CLIP inherit those blind spots. (study: Eyes Wide Shut abstract)
125. DINO self-supervised features contain explicit information about object layout and segmentation, so they are better at "same shapes and layout" than at "same subject described in words". (study, abstract only)
126. Researchers who study style matching treat style as a subjective mix of colours, textures and shapes and built a dedicated style descriptor (CSD) because existing tools mainly match subject matter. (study: Measuring Style Similarity in Diffusion Models, abstract)
127. FID compares the distribution of features of two large sets of images, is biased with finite samples and sometimes disagrees with people; it cannot be used on a handful of frames. (study, as summarised on the FID page)
128. If a feature model is ever installed, use it only as a relative check: the distance between our frames and reference frames should be no larger than the distance between one reference video's frames and another's. (my own derivation)
129. Do not assume torch is installed; every method in this section is optional and the Critic's default style comparison must work with OpenCV and numpy statistics from sections K to M. (my own derivation)

## K. Colour statistics

130. Convert frames out of RGB before measuring colour: use HSV for hue, saturation and value distributions and Lab for colour distances, because Lab is roughly perceptually uniform and RGB distance ignores how people see colour. (common practice, colour difference summary)
131. In Lab, a Delta E of about 1 was designed as one just-noticeable difference, and for the simple CIE76 formula about 2.3 corresponds to a just-noticeable difference; CIE76 over-rates differences between saturated colours. (official/standard: CIE formulas as summarised on the colour difference page)
132. Extract a palette by clustering pixel colours with k-means; the result depends on the starting guess and on the number of clusters chosen, so fix the seed, run several attempts and use the same k for both videos. (common practice, colour quantisation summary)
133. Cluster in Lab instead of RGB so that cluster distance tracks seen colour difference. (common practice, colour quantisation summary)
134. Report each palette colour with its share of pixels; two videos can have the same eight colours and look nothing alike if one is 70 percent dark background and the other 70 percent cream. (my own derivation)
135. Compare palettes by matching each of our main colours to the nearest reference colour in Lab and reporting the Delta E and the difference in pixel share. (my own derivation)
136. The Hasler and Suesstrunk colourfulness measure uses rg = R - G and yb = 0.5(R + G) - B, and combines their standard deviations and means as sigma + 0.3 x mu. (study, via the PyImageSearch write-up; I could not open the paper itself)
137. The metric was fitted to people's ratings on a seven-step scale from "not colourful" to "extremely colourful" with over 90 percent correlation, and it ignores hue entirely. (study, from a search summary of the paper's record)
138. Because colourfulness ignores hue, two videos with opposite colour schemes can score the same; always pair it with a hue histogram. (my own derivation)
139. Hue is circular (0 and 360 are the same red) and is meaningless for near-grey and near-black pixels, so build hue histograms only from pixels above a saturation and value floor. (common practice)
140. Report saturation and value as distributions (10th, 50th, 90th percentiles), not only means; a flat-colour style has spiky distributions with a few exact values, a painted or lit style has smooth ones. (my own derivation)
141. signalstats gives SATAVG, SATLOW, SATHIGH, HUEMED, YAVG, YLOW and YHIGH per frame without any code, which is enough for a first colour comparison across whole videos. (tool documentation: FFmpeg signalstats)
142. Measure colour per shot (one middle frame or the shot average) and then summarise across shots, so that one long shot does not dominate the video's palette. (my own derivation)

## L. Line, edge, flat-fill and contrast statistics

143. Canny edge detection smooths the image, finds gradients, thins them and keeps edges using a high and a low threshold; no generic threshold works for all images, so use the same fixed thresholds on both videos and treat results as relative. (common practice, Canny summary)
144. Edge density is the fraction of pixels marked as edge; it is a simple "how busy is the drawing" number that separates clean flat styles from detailed or textured ones. (my own derivation)
145. To estimate outline thickness, make a mask of the dark line pixels, compute the distance from each line pixel to the nearest non-line pixel, and read twice that distance along the line's centre. (tool documentation: scikit-image, which describes distance on the medial axis as an estimate of local width; the factor of two is my own derivation)
146. scikit-image's medial_axis with return_distance=True returns the skeleton and the distance to background, and multiplying them gives the local half-width on the skeleton; skeletonize gives a cleaner one-pixel skeleton with fewer branches. (tool documentation: scikit-image)
147. Without scikit-image, cv2.distanceTransform on the line mask gives the same half-widths; taking the local maxima or simply a high percentile of the non-zero distances approximates half the stroke width. (my own derivation)
148. Report the stroke width as a distribution: a uniform-weight outline gives one narrow peak, a tapered brush line gives a wide spread; compare the shape with the reference, not only the average. (my own derivation)
149. Flat-fill ratio is the fraction of pixels whose small neighbourhood has almost no variation; it is high for flat vector-like styles and falls with gradients, texture, grain and lighting. (my own derivation)
150. Count how many distinct colours cover, say, 90 percent of the pixels after light quantisation; flat styles need a handful, shaded styles need many. (my own derivation)
151. RMS contrast is the standard deviation of pixel intensities scaled to 0..1 and measures overall contrast regardless of layout; Michelson contrast uses only the brightest and darkest values; Weber contrast suits a small feature on a large uniform background. (common practice, contrast summary)
152. Use Weber-style contrast (figure luminance against the background around it) for "does the character separate from the background", and RMS contrast for "how punchy is the whole frame". (my own derivation from the definitions)
153. Measure sharpness the same way on both (for example variance of the Laplacian at equal resolution) to catch a soft export or an upscaled asset; soft lines next to crisp reference lines is a visible mismatch. (common practice)

## M. Composition measures

154. A saliency map scores each pixel by how much it stands out; classic kinds are static (image statistics), motion (moving things) and objectness (likely object boxes). (common practice, saliency summary)
155. OpenCV's saliency module offers spectral residual and fine-grained static saliency, but it lives in the contrib build, so it needs opencv-contrib-python and is optional. (common practice, PyImageSearch tutorial; the package name is from general knowledge)
156. Saliency is not object detection: it proposes where something eye-catching may be and must not be read as "the character is here". (common practice, PyImageSearch tutorial)
157. Classic saliency was tuned on photographs and judged against eye-tracking data from small groups; on flat cartoons expect it to light up on text, high-contrast edges and saturated patches. (common practice for the eye-tracking basis; the cartoon behaviour is my own derivation)
158. A cheaper stand-in with plain OpenCV: weight each pixel by how different it is from the frame's dominant background colour, then compute the centre of mass and spread of that weight. (my own derivation)
159. Report the subject's centre as fractions of width and height, and compare where the reference keeps its subjects in the 9:16 frame; do this per shot and plot all centres on one tall rectangle. (my own derivation)
160. The rule of thirds is a convention: one study found highly rated photographs and paintings did not follow it more than others, so match the reference's actual placement habits instead of scoring against thirds. (study, as summarised on the rule of thirds page)
161. Negative space is the fraction of the frame that is background; measure it from the background mask and compare, since crowded versus airy framing is a strong part of a look. (my own derivation)
162. Measure figure size as the height of the character's bounding box divided by frame height, and head or face height divided by frame height, per shot; this is the numeric form of shot scale (wide, medium, close). (my own derivation)
163. Compare the mix of shot scales across the video (share of close, medium and wide shots) with the reference; a video that matches colours but is all medium shots will not feel the same. (my own derivation)

## N. Text and burned-in caption checks

164. Tesseract works best on dark text on a light background at around 300 DPI, with a small clean border, and may need the image inverted, rescaled and binarised first. (tool documentation: Tesseract "Improving the quality of the output")
165. Tesseract's default page mode assumes a full page; for a caption crop use --psm 7 (single line), 6 (single block) or 11 (sparse text). (tool documentation: Tesseract)
166. Tesseract assumes dictionary words; for names, numbers or unusual words switch off the dictionary files or expect "corrections" that are wrong. (tool documentation: Tesseract)
167. Before OCR, crop to the caption band, enlarge so capital letters are a few dozen pixels tall, convert to black text on white, and add about a 10 pixel white border. (tool documentation: Tesseract for border and scaling advice; the exact capital height is not stated on the page I read)
168. EasyOCR returns, for each piece of text, four corner points, the text and a confidence, which gives caption position and size directly; it needs PyTorch, so it is optional. (tool documentation: EasyOCR)
169. PaddleOCR is another detection-plus-recognition toolkit with Windows support and its own framework install; optional. (tool documentation: PaddleOCR)
170. OCR on stylised caption fonts with outlines, shadows or word-by-word colour highlights makes errors; a mismatch between OCR text and the script is a flag to look at the frame, not proof of a typo. (my own derivation)
171. Since our captions are made in code, the strongest spelling check is to compare the caption text the build used with the approved script as plain text; OCR is the second check that the right text actually reached the pixels. (my own derivation)
172. Compare OCR output with the script after lower-casing and stripping punctuation, and list every word that differs with its frame number. (my own derivation)
173. Measure caption cap height in pixels from the bounding box of a capital letter or from the text mask's row profile, and report it as a fraction of frame height so it can be compared with the reference. (my own derivation)
174. Measure caption position as the vertical centre of the text block as a fraction of frame height, plus left and right margins, on every caption, and check it stays constant unless a move is intended. (my own derivation)
175. WCAG contrast ratio is (L1 + 0.05) / (L2 + 0.05), where L is relative luminance 0.2126R + 0.7152G + 0.0722B computed on linearised sRGB channels; it ranges from 1:1 to 21:1. (official/standard: WCAG 2.1)
176. WCAG asks at least 4.5:1 for normal text and 3:1 for large text (about 24 px regular or 18.5 px bold in web pixels), applies to text in images, and does not round (4.499 fails). (official/standard: WCAG 2.1)
177. WCAG says to measure contrast from the defined text and background colours, not from anti-aliased edge pixels, and advises thicker fonts or more contrast for thin text. (official/standard: WCAG 2.1)
178. For captions over moving pictures, compute contrast against the worst background the text crosses (the nearest-luminance background pixels around the letters), on several frames, and report the minimum. (my own derivation)
179. If the caption has an outline or shadow, measure text against outline and outline against background separately; the outline is what guarantees legibility on a changing background. (my own derivation)
180. Netflix's English subtitle guide allows up to 42 characters per line, two lines, and up to 20 characters per second for adult programmes (17 for children's). Word-by-word Shorts captions are a different format, but these give an upper bound on how fast text can be read. (official/standard: Netflix Timed Text Style Guide; the last clause is my own derivation)
181. Check caption timing against word timings from forced alignment: for each word, the caption should be on screen at the word's start time, within a tolerance chosen from the reference (measure how early or late the reference captions appear). (my own derivation)
182. Third-party guides disagree on the size of the YouTube Shorts interface-free area (figures seen in a search summary range from about 840x960 to 900x1400 inside 1080x1920, with roughly 190 px on the right and several hundred pixels at the bottom covered); I could not read Google's own file. (common practice, search summary only)
183. Because the published safe-zone figures disagree, measure where the reference channel actually places captions and key faces, treat that band as the safe zone, and overlay it on our frames. (my own derivation)
184. Check text legibility at phone size: studies report phones are held about 32 to 37 cm from the eye, so shrink a frame to about 360 px wide and confirm the smallest text can still be read. (study, search summary only, for the distances; the test is my own derivation)

## O. Audio by measurement only

185. EBU R128 normalises programme loudness to -23 LUFS with a tolerance of plus or minus 0.5 LU and a maximum true peak of -1 dBTP; it sets no limit on loudness range. (official/standard: EBU R128, as summarised)
186. Momentary loudness uses a 400 ms window, short-term a 3 s window, and integrated loudness averages the whole programme with a -70 LUFS absolute gate and a relative gate 10 LU below the running value. (official/standard: EBU R128 / ITU-R BS.1770, as summarised)
187. FFmpeg's ebur128 filter measures M, S, I and loudness range, logs ten times a second by default, and measures sample peak and true peak when peak=sample or peak=true is set. (tool documentation: FFmpeg ebur128)
188. FFmpeg's loudnorm filter defaults to targets of I = -24, LRA = 7 and TP = -2, and with print_format=json it prints measured input loudness, range, true peak and threshold, which makes it a measuring tool as well. (tool documentation: FFmpeg loudnorm)
189. In its dynamic mode loudnorm upsamples to 192 kHz to find true peaks, so the output sample rate must be set explicitly; in linear mode it needs the four measured values from a first pass. (tool documentation: FFmpeg loudnorm)
190. YouTube turns loud videos down to its reference level but does not turn quiet videos up, so a Short that is quieter than the reference will simply play quieter. (common practice, mastering blog; not YouTube's own documentation)
191. The commonly reported YouTube reference is about -14 LUFS; this comes from blogs and measurements seen in search summaries, not from YouTube documentation, and the system has changed over time. (common practice, search summary only)
192. Do not chase a loudness figure as a goal; measure the reference Shorts' integrated loudness, true peak and loudness range and match those within about 1 LU. (common practice for the first half, mastering blog; the matching rule is my own derivation)
193. astats reports peak level, RMS level, crest factor, flat factor, peak count, noise floor, DC offset and dynamic range; a high flat factor or peak count suggests clipping or flat-topped peaks. (tool documentation: FFmpeg astats)
194. Clipping is best seen in the waveform, where peaks look squared off and truncated; a spectrogram is a poor tool for it. (tool documentation: iZotope RX)
195. A true peak above about -1 dBTP is the numerical warning for clipping after lossy encoding; check true peak, not only sample peak. (official/standard: EBU R128 for the limit; the encoding remark is common practice)
196. silencedetect reports stretches at or below a noise level (default -60 dB) lasting at least a duration (default 2 s); lower the duration to about 0.2 to 0.3 s and raise the level to about -40 to -35 dB to list pauses in narration. (tool documentation: FFmpeg silencedetect for defaults; the tuned values are my own derivation)
197. A spectrogram shows time left to right, frequency bottom to top and loudness as brightness; black means silence. (tool documentation: iZotope)
198. On a spectrogram, mains hum is a bright horizontal line at 50 or 60 Hz with fainter lines above it, hiss is speckle across all frequencies around the programme, and clicks or pops are vertical lines, brighter when louder. (tool documentation: iZotope RX)
199. An "s" sound shows as a bright band at high frequency (about 7 to 15 kHz in iZotope's example), and vowels sit low (hundreds of Hz); harsh sibilance is that high band being much brighter than the vowels around it. (tool documentation: iZotope for the example; the harshness reading is my own derivation)
200. Sustained music shows as steady horizontal lines (held notes) and regularly spaced vertical strokes (beats) that continue through the gaps between words; voice alone leaves the gaps dark. (my own derivation; not confirmed from a source I read)
201. A cheap music or ambience test with no model: measure the RMS level inside narration pauses; if it is far above the noise floor of a voice-only recording, there is a bed of music or effects. (my own derivation)
202. inaSpeechSegmenter splits audio into speech, music and noise zones (speech over music counts as speech); it needs TensorFlow, so it is optional. (tool documentation: inaSpeechSegmenter)
203. Forced alignment takes audio plus its transcript and returns a time-aligned transcript; the Montreal Forced Aligner needs audio, a written transcription and a pronunciation dictionary. (tool documentation: Montreal Forced Aligner)
204. WhisperX adds word-level times by aligning Whisper's transcript with a wav2vec2 model; words with characters missing from the alignment model's dictionary, such as numbers and currency, get no timing. (tool documentation: WhisperX)
205. Whisper's own timestamps are per utterance and "can be inaccurate by several seconds", so only aligned word times are fit for cut and caption checks. (tool documentation: WhisperX)
206. Speech rate is words (or syllables) divided by total time; articulation rate excludes pauses. English is around 4 syllables a second, and BBC radio news averaged about 168 words a minute. (study, as summarised on the speech tempo page)
207. Compute both rates from the word timings and compare with the reference narrator; a matched words-per-minute with very different pause time is a different delivery. (my own derivation)
208. STOI estimates intelligibility but is intrusive: it needs the clean reference signal as well as the degraded one, same length, so it cannot score a finished narration on its own. (tool documentation: pystoi)
209. PESQ is a telephony speech-quality standard that also needs the original signal and gives a 1 to 5 score; it was designed for phone networks, not for judging a voice-over. (official/standard: ITU-T P.862, as summarised)
210. DNSMOS and NISQA predict a quality score without a reference; NISQA also predicts noisiness, colouration, discontinuity and loudness, and has a model for how natural synthetic speech sounds. Both need deep-learning installs (optional) and NISQA's weights are non-commercial. (study: DNSMOS abstract; tool documentation: NISQA)
211. None of these speech metrics judge acting, emphasis, warmth, comic timing or whether the right word is stressed; they only catch technical damage such as noise, distortion and dropouts. (my own derivation)

## P. Audio-video sync by measurement

212. Controlled tests behind ITU-R BT.1359 found viewers start to detect sync errors at about 45 ms when sound is early and about 125 ms when sound is late. (official/standard: ITU-R BT.1359-1, as summarised)
213. EBU R37 recommends end-to-end sync between sound 40 ms early and 60 ms late; ATSC IS-191 recommends no more than 15 ms early and 45 ms late; film practice accepts about 22 ms either way. (official/standard: EBU R37 and ATSC IS-191, as summarised)
214. At 60 fps one frame is 16.7 ms, so the EBU window is roughly 2 frames early to 3.5 frames late and the ATSC window is under 1 frame early to under 3 frames late. (my own derivation)
215. People tolerate late sound much more than early sound, so when a visual hit cannot land exactly on the sound, put the picture change on or slightly before the sound, never after. (official/standard for the asymmetry; the placement rule is my own derivation)
216. An audio onset is the beginning of a sound; detectors look for rises in spectral energy (spectral flux), and simple loudness-rise detectors give many false hits and misses. (common practice, onset summary)
217. To check sync by numbers, list audio onset times (energy rises in the waveform) and visual event times (cuts, pose swaps, caption pops from the frame-difference series), pair each visual event with the nearest onset, and report the offsets in frames. (my own derivation)
218. Report the median offset (a constant shift means the whole track is offset) and the spread (a wide spread means individual events are mistimed). (my own derivation)
219. Soft sounds without a clear energy rise are missed by energy-based onset detection, so use word start times from forced alignment as the main audio anchors for narration-driven cuts. (common practice for the limitation; the anchor choice is my own derivation)
220. SyncNet is a network that estimates the lag between mouth movement and speech; it was trained on real faces and needs a deep-learning install, so it is unproven for cartoon mouths and optional. (study / tool page: SyncNet; the cartoon caveat is my own derivation)
221. For cartoon mouths, check lip movement by measurement instead: the mouth region's frame difference should be active during the character's words and still outside them, within the same frame tolerance. (my own derivation)

## Q. Photosensitive flash checks

222. WCAG defines a general flash as a pair of opposing changes in relative luminance of 10 percent or more of maximum where the darker image is below 0.80, and a red flash as any pair of opposing transitions involving a saturated red. (official/standard: WCAG 2.1)
223. Content passes if there are no more than three general or red flashes in any one second, or if the flashing area is small enough (no more than 25 percent of any 10 degree visual field, pictured as a quarter of a 341x256 block on a 1024x768 screen). (official/standard: WCAG 2.1)
224. ITU-R BT.1702 is the broadcast guidance on reducing photosensitive seizures from television; its current version is BT.1702-3 (2023). I read only its record page, not the text. (official/standard)
225. The Harding test is the broadcast check for luminance flashes, red flashes and spatial patterns; it is proprietary and required for UK television and used in Japan for anime. (common practice, Harding test summary)
226. PEAT is a free analysis tool following the WCAG thresholds, but it is old Windows software, wants AVI input, and its terms prohibit use on commercially produced entertainment material. (tool documentation: Trace Center PEAT)
227. EA's IRIS is an open-source library that detects luminance flashes, red saturation flashes and spatial patterns, fails content with more than 3 flashes in any second, and outputs per-frame CSV; it states it is not a certification tool and must be built from source. (tool documentation: EA IRIS)
228. FFmpeg has a photosensitivity filter that reduces flashing (it changes the picture; it is a filter, not a report), so it cannot serve as the check. (tool documentation: FFmpeg photosensitivity)
229. A first-pass check with numpy: compute each frame's mean relative luminance, find opposing swings of 0.10 or more where the darker value is under 0.80, and count swing pairs in every one-second window; more than three is a flag. (my own derivation from the WCAG definition; it ignores the area rule and is stricter or looser than a real tool depending on the picture)
230. Do the same count on a grid of blocks, not only the whole-frame mean, because a flashing region that covers part of the frame can hide in the whole-frame average. (my own derivation)
231. On a phone held at about 35 cm a 10 degree field is only about 6 cm across, so a quarter of it is a small share of a full-screen vertical video; treat any repeated full-frame flash cut as a real risk and count it. (my own derivation, rough arithmetic)
232. Flash cuts, white impact frames and rapid red-to-dark alternation are common in punchy Shorts editing; this is the one check where matching the reference is not a defence if the reference itself breaks the limit. (my own derivation)

## R. Perceptual evaluation method

233. ITU-R BT.500 ("Methodologies for the subjective assessment of the quality of television images", current version BT.500-15, 2023) is the root standard for subjective picture tests. I read its record page and a summary, not the text. (official/standard)
234. Double-stimulus methods show the reference and the test version together or back to back and ask for a rating of the difference; they exist because people judge differences far more reliably than absolute quality. (official/standard: BT.500 methods as summarised; the reason is common practice)
235. Subjective test guidance suggests at least about 15 observers (4 is the bare statistical minimum, more than 40 adds little); one judge, human or AI, is therefore one opinion and should be labelled as such. (official/standard: ITU-T guidance as summarised; the last clause is my own derivation)
236. Report viewing conditions (display, size, distance) with any judgement, because they change the result. (official/standard: as summarised on the subjective video quality page)
237. In a two-alternative forced choice the observer must pick one of two options and cannot say "no difference"; this removes the bias of a cautious observer who always answers "no". (common practice, 2AFC summary)
238. Use forced choice on the Critic itself: show two unlabelled frames, one ours and one reference, and require a pick for "which one has the thicker outline", then check the pick against the measurement. (my own derivation)
239. Pair comparison is the judging task where multimodal models agree best with people; absolute scoring and ranking a batch diverge much more. Prefer A-versus-B questions to "rate this out of 10". (study: MLLM-as-a-Judge abstract)
240. Model judges show position bias (favouring the first or second slot), so run each pair twice with the order swapped and only trust picks that survive the swap. (study, search summary of judge-bias papers)
241. A just-noticeable difference is the change detected on half of trials, and for many senses it is a fixed proportion of the starting level (Weber's law); judge differences as ratios, not absolute amounts. (common practice, JND summary)
242. A score difference only matters if viewers can perceive it; in one study of photographs a difference of about 0.46 on a five-point scale was needed for 75 percent of users to notice. (study, as summarised on the MOS page)
243. People keep only the gist of an image in memory and miss even large changes when there is a gap between views (change blindness), so never compare our frame with a remembered reference; put both in one image. (study, as summarised; the side-by-side advice is my inference from it)
244. Side by side shows layout and colour differences; flipping between two aligned images shows small position and size differences; a difference image shows exactly where. Use all three for a contested point. (my own derivation)
245. Pick representative frames by shot: one frame at the middle of each shot (or 25, 50 and 75 percent for long shots), because uniform sampling over-represents long shots and can land on transitions. (my own derivation)
246. Uniform sampling (for example one frame a second) is still right for whole-video statistics such as colour and brightness, where every moment should count equally. (my own derivation)
247. For pair comparisons, match like with like: our opening frame with their opening frame, our close-up with their close-up, our map with their map. Comparing our wide shot with their close-up measures the shot choice, not the style. (my own derivation)
248. View and judge every comparison twice: at full size for craft, and shrunk to phone size (about 360 px wide) for readability and staging. (my own derivation)

## S. Building and using a style fingerprint

249. A style fingerprint is a table: one row per measurement, with the value for each reference video, their minimum, median and maximum, and the value for ours. (my own derivation)
250. Compute each measurement per shot first, then per video, then across videos, so that variation inside one reference video is visible next to variation between videos. (my own derivation)
251. A z-score is (value - mean) / standard deviation and strictly needs the true population mean and spread; with a sample they are only estimates. (common practice, standard score summary)
252. With five reference videos the mean and spread are very uncertain; the prediction interval for a new video is mean plus or minus t x s x sqrt(1 + 1/n), and for n = 5 at 95 percent the multiplier is about 2.78 x 1.095, roughly 3 standard deviations. (official/standard formula as summarised on the prediction interval page; the arithmetic is my own)
253. The plain range from the smallest to the largest of five reference values only covers a new reference-like video about (n - 1)/(n + 1) = 67 percent of the time, so a value just outside the range of five is weak evidence of a mismatch. (official/standard formula as summarised; the reading is my own)
254. So use three bands: inside the reference range = fine; outside the range but within about 3 sample standard deviations = look at it; far outside = a real difference to report. (my own derivation)
255. Use the median and the median absolute deviation (times 1.4826 to compare with a standard deviation) instead of mean and standard deviation when one reference video is an oddball, because they are not dragged by outliers. (common practice, MAD summary)
256. Much more data comes from shots than from videos: five videos may give 150 or more shots, so build per-shot distributions (shot length, hold length, figure size) and compare percentile bands such as the 10th to 90th. (my own derivation)
257. Checking many measurements at once makes false alarms likely: with 100 independent tests at the 5 percent level, the chance of at least one false alarm is about 99.4 percent. Expect a few out-of-band numbers on any video, including a real reference video. (study, as summarised on the multiple comparisons page; the last sentence is my own derivation)
258. Calibrate the fingerprint by leaving one reference video out, building the bands from the other four, and seeing how many measurements the left-out video "fails"; that count is the normal false-alarm level. (my own derivation)
259. Rank measurements by how tight the reference videos are on them: a measurement on which all five agree closely is a real style rule; one on which they vary widely is a free choice and should not be scored. (my own derivation)
260. Record for each measurement which direction of miss is worse (for example captions too small is worse than too large), and report misses with direction, not only distance. (my own derivation)
261. Fingerprint the reference's variety too (how many different shot scales, palettes and layouts per video); matching the average of every number can produce a video more uniform than any real reference video. (my own derivation)

## T. What numbers cannot judge, and Goodhart's law

262. Goodhart's law: when a measure becomes a target, it stops being a good measure; a regularity tends to collapse once pressure is put on it. (common practice, Goodhart summary)
263. If the build team is told the Critic's numbers, they can be hit without the look being right (for example matching average shot length with badly placed cuts), so every numeric pass must be followed by looking at frames. (my own derivation)
264. Quality metrics have been gamed in practice: VMAF can be raised by processing that does not improve what people see, and FID sometimes prefers visibly worse images. (study, as summarised on the VMAF and FID pages)
265. Numbers cannot judge appeal, which the animation principles describe as the drawn equivalent of charisma, nor staging in the sense of an idea being "completely and unmistakably clear". (common practice, twelve principles summary; the "numbers cannot" claim is my own derivation)
266. Numbers cannot judge whether a joke lands, whether the idea of a shot is clear, whether a drawing is well constructed, or whether the story makes sense; for these the Critic must give a reasoned opinion, labelled as opinion, from named frames. (my own derivation)

## U. Limits of vision-language models as judges, and how to inspect carefully

267. On seven very simple visual tasks (do two circles overlap, how many times do two lines cross, which letter is circled, count the rows in a grid) four leading vision-language models averaged about 58 percent where people would score 100. (study: Vision language models are blind)
268. The same study found models fail when shapes overlap or sit close together and reach near 100 percent when shapes are spaced apart; so separate, enlarge and isolate the thing to be judged. (study)
269. Counting rows and columns of a grid and following paths were among the worst tasks; do not ask the model to count tiles, fingers, guards or frames in a strip. Count with code or label each item with a number. (study for the weakness; the practice is my own derivation)
270. Anthropic's documentation says counts are approximate, especially for many small objects; coordinates and localisation are approximate; and mistakes or invented details are likely on low-quality, rotated or very small images (under 200 px). (official/standard: Anthropic vision documentation)
271. Images above the model's size limit are scaled down before the model sees them (long edge 1,568 px on standard models, 2,576 px on newer high-resolution ones), which can make small text unreadable; a 1080x1920 frame or a big contact sheet may be shrunk. (official/standard: Anthropic vision documentation)
272. So send crops: Anthropic reports a consistent gain on image tasks when the model can zoom in on the relevant region with a crop tool. Crop the caption, the hand, the face, and view each at full pixel size. (official/standard: Anthropic prompting documentation)
273. When sending several images, label each ("Image 1: reference frame 512", "Image 2: ours frame 498") so they can be referred to by name; for a blind pick use neutral labels ("Image 1", "Image 2") and keep the key to which is ours in a separate note. (official/standard: Anthropic vision documentation for labelling; the blind variant is my own derivation)
274. Avoid heavy JPEG compression of evidence images; compression artefacts hurt model reading, especially of text. Save strips and crops as PNG. (official/standard: Anthropic vision documentation)
275. Vision-language models tend to describe objects that are not there, especially objects that often appear together with ones that are; ask "what is in the character's left hand?" rather than "is the sword in the left hand?". (study: POPE abstract for the tendency; the question form is my own derivation)
276. AI assistants consistently lean toward telling people what they want to hear; never ask "does ours match the reference?". Ask "list every difference you can find between Image 1 and Image 2" and require at least a fixed number of candidate differences before judging. (study: sycophancy paper abstract for the tendency; the practice is my own derivation)
277. Judge models can be pushed to higher scores by visual tricks in the image, and prompt wording alone did not remove the effect in one study; do not let labels, borders or captions on the evidence image reveal which is "ours". (study: Fooling the LVLM Judges abstract; the blinding practice is my own derivation)
278. Models that see video or frame sets still perceive speed and direction poorly; judge motion from position lists, difference images and frame-numbered strips, as in sections E to H. (study: TempCompass abstract)
279. Use a fixed checklist per frame pair (outline weight, fill flatness, palette, figure size, caption size and position, background detail, lighting) and answer each item separately with the measurement beside it; a free-form "overall impression" hides misses. (my own derivation)
280. Whenever a visual judgement can be turned into a measurement (size, position, count, colour, timing), do the measurement and use the model's eye only for what is left. (my own derivation)

---

## V. Table of metrics

| Metric | What it measures | What it cannot tell you | When to use it here |
|---|---|---|---|
| PSNR | Pixel error between two copies of the same picture | Anything perceptual; anything between different pictures | Master vs final encode only |
| SSIM / MS-SSIM | Local brightness, contrast and structure agreement between two copies | Time, motion, style; different pictures | Master vs final encode only |
| VMAF | Predicted viewer score for compression and scaling damage (TV at 3 screen heights by default) | Style, content, artefacts it was not trained on; cross-resolution comparison | Master vs final encode, if FFmpeg has libvmaf |
| LPIPS (optional) | Deep-feature distance between two images | Style as such; needs torch | Only as a relative check |
| DISTS (optional) | Structure plus texture similarity in deep features | Drawing quality, staging | Only as a relative check |
| DreamSim (optional) | Human-like similarity of layout, pose, content | Style across different content | Only as a relative check |
| Gram-matrix distance (optional) | Texture and colour pattern statistics | Shapes, proportions, layout, line quality | Rough texture match |
| CLIP similarity (optional) | "Same kind of subject" | How it is drawn; fine detail | Not for style; avoid |
| DINO similarity (optional) | Shapes and layout | Colour script, line quality | Relative layout check |
| FID | Distance between two large sets of images | Anything on a few images | Do not use |
| FFmpeg scene score / scdet | Frame-to-frame change as cut likelihood | Soft transitions; cut vs flash vs pop-in | Cut list (then verify by eye) |
| PySceneDetect content / adaptive | HSV change, fixed or rolling threshold | Same as above; fine cuts under min scene length | Second cut list for cross-check |
| Average / median shot length | Cutting pace | Whether cuts are well placed | Pacing comparison |
| Mean absolute frame difference / YDIF | How much pixels changed | What moved, in which direction | Motion energy curve, holds |
| Changed-pixel fraction | How much of the frame is alive | How far things moved | Still vs ambient vs action |
| Optical flow magnitude | Displacement per pixel | Motion in flat fills; pose swaps | Camera drift, slides, textured areas |
| Global affine fit | Camera pan, rotation, zoom per frame | Parallax, shots with few corners | Camera move curves |
| Identical-frame run lengths | Drawing cadence (ones, twos...) and judder | Whether the cadence suits the action | Cadence and dropped frames |
| freezedetect | Frozen stretches | Whether a hold is intended | Hold list |
| Colourfulness (Hasler-Suesstrunk) | Overall colour strength | Hue, palette, harmony | One line in the fingerprint |
| HSV percentiles / signalstats | Brightness and saturation distributions | Which colours, where | Whole-video colour profile |
| k-means palette in Lab + Delta E | Main colours and their shares | Colour placement and meaning | Palette comparison |
| Edge density (Canny) | Amount of line and detail | Line quality | Busy vs clean |
| Stroke width (distance transform) | Outline thickness distribution | Line confidence, taper intent | Outline weight match |
| Flat-fill ratio / colour count | Flatness of shading | Whether shading is good | Flat vs shaded style |
| RMS contrast / Weber contrast | Overall punch / figure-ground separation | Whether the right thing stands out | Readability of figure |
| Saliency / centre of mass | Where the eye-catching mass sits | What the subject is | Placement habits |
| Figure height fraction | Shot scale | Whether the scale suits the beat | Shot scale mix |
| OCR text + boxes | Caption words, size, position | Stylised fonts reliably | Spelling and layout check |
| WCAG contrast ratio | Text-to-background luminance ratio | Legibility over busy or moving backgrounds, font weight | Caption contrast minimum |
| Integrated loudness, LRA, true peak | Level, dynamics, peak safety | Tone, performance, mix balance | Level match to reference |
| astats flat factor / peak count | Clipping signs | Whether distortion is audible | Clipping flag |
| silencedetect | Pauses | Whether pauses are well placed | Pause profile |
| Words per minute (from alignment) | Delivery speed | Emphasis, energy | Pace match |
| STOI / PESQ | Intelligibility / quality vs a clean original | Anything without the clean original | Rarely applicable |
| DNSMOS / NISQA (optional) | Predicted technical speech quality | Acting, emphasis | Optional damage check |
| Onset-to-visual offset | A/V timing of hits | Whether the hit is the right one | Sync check in frames |
| Flash count per second | Seizure-risk flashes | Area rule, patterns (without a real tool) | Safety flag |

## W. Table: question about the video -> measurement -> tool

| Question | Measurement | Tool / command (see section X) |
|---|---|---|
| Is the file the right size, rate and format? | Width, height, pixel format, frame rates, codecs, colour tags | ffprobe (X1) |
| Is the frame rate truly constant 60? | Variable-gap frame count; timestamp gaps | vfrdet (X3), timestamps (X4) |
| Any black or blank frames? | Black intervals with 1-frame minimum | blackdetect (X5) |
| How many shots, and where are the cuts? | Scene score per frame, two detectors | select scene (X6), scdet (X7), PySceneDetect (X8), Python (Y2) |
| Is the pacing like the reference? | Median, mean, percentiles of shot length; shots per 10 s | Python on the cut list (Y3) |
| How much moves, and when? | Frame-difference curve, changed-pixel fraction | signalstats YDIF (X10), Python (Y1) |
| Are there holds, and how long? | Runs of near-identical frames | freezedetect (X11), Python (Y4) |
| Is it on ones or twos? Any judder? | Run lengths of identical frames in a moving box | mpdecimate (X12), Python (Y4) |
| Does the camera drift, push or shake? | Per-frame translation, rotation, scale | Python affine fit (Y6) |
| How is a move eased? | Position of a tracked point per frame | Python template tracking (Y7) |
| What does this action look like frame by frame? | Strip of consecutive frames; onion-skin blend; difference image | tile (X13), Python (Y8) |
| Do colours match? | HSV percentiles, colourfulness, Lab palette with shares | signalstats (X10), Python (Y9, Y10) |
| Is the line weight the same? | Stroke width distribution | Python distance transform (Y12) |
| Is the shading as flat? | Flat-fill ratio, colour count | Python (Y11) |
| Is it as detailed or as clean? | Edge density at fixed size | Python (Y11) |
| Where do subjects sit; how big are they? | Centre of mass; figure height fraction | Python (Y13) |
| Are captions spelled right? | Build text vs script; OCR vs script | text diff; Tesseract/EasyOCR (optional) |
| Are captions big enough and in the right place? | Cap height and block position as fractions of frame | Python on a text mask (Y14) |
| Do captions have enough contrast? | WCAG ratio vs worst background | Python (Y15) |
| Is the loudness like the reference? | Integrated LUFS, LRA, true peak | ebur128 (X14), loudnorm (X15) |
| Is the audio clipped? | True peak; flat factor; waveform picture | ebur128, astats (X16), showwavespic (X19) |
| How much pause is there? | Silence list | silencedetect (X17) |
| Is there music or hiss under the voice? | RMS in pauses; spectrogram picture | Python (Y16), showspectrumpic (X18) |
| How fast does the narrator speak? | Words per minute, with and without pauses | forced alignment output (optional tools) + Python |
| Do hits land on the sound? | Offset between audio onsets / word starts and visual events | Python (Y17) |
| Is there a flash risk? | Opposing luminance swings per second | Python (Y18); IRIS (optional) |
| Did the export damage the picture? | SSIM / PSNR / VMAF master vs final | ssim, psnr (X20), libvmaf (X21) |
| Does our frame look like theirs? | Side-by-side image at same scale, plus checklist | hstack (X22), then section U |

## X. Ready FFmpeg / ffprobe commands

All commands are written for Windows (PowerShell or cmd) with double quotes. Run them from inside the folder that holds the video, using simple file names such as `ours.mp4` and `ref1.mp4`, because drive letters and spaces inside filter strings need awkward escaping. `-f null -` throws the output away and keeps the log. Status of every command: NOT RUN, unless marked "verbatim from docs".

X1. Stream and format facts as JSON (not run):
```
ffprobe -v error -show_format -show_streams -of json ours.mp4
```

X2. Real frame count and both frame-rate fields (not run):
```
ffprobe -v error -select_streams v:0 -count_frames -show_entries stream=width,height,pix_fmt,r_frame_rate,avg_frame_rate,nb_frames,nb_read_frames,color_range,color_space,color_transfer,color_primaries,bit_rate -of default=nw=1 ours.mp4
```

X3. Constant frame rate check (not run):
```
ffmpeg -hide_banner -i ours.mp4 -vf vfrdet -an -f null -
```

X4. Every video frame timestamp, one per line (not run):
```
ffprobe -v error -select_streams v:0 -show_entries frame=pts_time -of csv=p=0 ours.mp4 > ours_pts.csv
```

X5. Black frames down to one frame long (not run; option names from docs):
```
ffmpeg -hide_banner -i ours.mp4 -vf "blackdetect=d=0.017:pic_th=0.98:pix_th=0.10" -an -f null -
```

X6. Mosaic of the first frames of detected scenes (verbatim from docs, FFmpeg select; file name and sizes are the documentation's):
```
ffmpeg -i video.avi -vf select='gt(scene,0.4)',scale=160:120,tile -frames:v 1 preview.png
```
Windows form with double quotes and vertical tiles (not run):
```
ffmpeg -i ours.mp4 -vf "select='gt(scene,0.4)',scale=135:240,tile=10x4" -frames:v 1 ours_scenes.png
```

X7. Scene score for every frame written to a text file (not run; scdet options from docs, the metadata print filter from general knowledge):
```
ffmpeg -hide_banner -i ours.mp4 -vf "scdet=t=10,metadata=mode=print:file=ours_scd.txt" -an -f null -
```

X8. PySceneDetect (optional install; these lines are verbatim from its docs, with its example file name):
```
scenedetect -i video.mp4 detect-content --threshold 27.5
scenedetect -i video.mp4 detect-adaptive --threshold 3.2
scenedetect -i video.mp4 list-scenes save-images
```
With a per-frame stats file and a short minimum scene length for fast cutting (not run):
```
scenedetect -i ours.mp4 -s ours_stats.csv -m 0.1s detect-adaptive list-scenes
```

X9. Print only chosen per-frame signal values (verbatim from docs, FFmpeg signalstats):
```
ffprobe -f lavfi movie=example.mov,signalstats -show_entries frame_tags=lavfi.signalstats.YMAX,lavfi.signalstats.YMIN
```

X10. Per-frame brightness, saturation, hue and frame difference as CSV (not run):
```
ffprobe -v error -f lavfi -i "movie=ours.mp4,signalstats" -show_entries frame_tags=lavfi.signalstats.YAVG,lavfi.signalstats.YLOW,lavfi.signalstats.YHIGH,lavfi.signalstats.SATAVG,lavfi.signalstats.HUEMED,lavfi.signalstats.YDIF -of csv=p=0 > ours_signal.csv
```

X11. Holds of 6 frames or more (not run; tune n and d on the reference first):
```
ffmpeg -hide_banner -i ours.mp4 -vf "freezedetect=n=-50dB:d=0.1" -an -f null -
```

X12. Count near-duplicate frames (not run; mpdecimate logs each kept and dropped frame at debug level; redirect the log to a file and count the lines containing "drop"):
```
ffmpeg -hide_banner -loglevel debug -i ours.mp4 -vf mpdecimate -an -f null - 2> ours_mpdec.log
```

X13. Strip of 12 consecutive frames starting at 12.0 s (not run):
```
ffmpeg -ss 12.0 -i ours.mp4 -frames:v 1 -vf "scale=216:-1,tile=12x1:padding=4" ours_strip_12s.png
```
One frame every second as a contact sheet (not run):
```
ffmpeg -i ours.mp4 -vf "fps=1,scale=135:240,tile=10x10:padding=2" -frames:v 1 ours_sheet.png
```

X14. Loudness analysis (verbatim from docs, FFmpeg ebur128):
```
ffmpeg -nostats -i input.mp3 -filter_complex ebur128 -f null -
```
With true peak on our file (not run):
```
ffmpeg -hide_banner -nostats -i ours.mp4 -filter_complex "ebur128=peak=true" -f null -
```

X15. Loudness summary as JSON (not run):
```
ffmpeg -hide_banner -nostats -i ours.mp4 -af "loudnorm=print_format=json" -vn -f null -
```

X16. Peak, RMS, crest factor, flat factor, noise floor (not run):
```
ffmpeg -hide_banner -nostats -i ours.mp4 -af astats -vn -f null -
```

X17. Silence detection (verbatim from docs, FFmpeg silencedetect):
```
ffmpeg -i silence.mp3 -af silencedetect=noise=0.0001 -f null -
```
Narration pauses of 0.25 s or more (not run):
```
ffmpeg -hide_banner -nostats -i ours.mp4 -af "silencedetect=n=-38dB:d=0.25" -vn -f null -
```

X18. Spectrogram picture for reading by eye (not run; filter not checked against docs in this research):
```
ffmpeg -hide_banner -i ours.mp4 -lavfi "showspectrumpic=s=1600x800:legend=1" ours_spec.png
```

X19. Waveform picture, to look for squared-off peaks (not run; filter not checked against docs in this research):
```
ffmpeg -hide_banner -i ours.mp4 -filter_complex "showwavespic=s=1600x400" -frames:v 1 ours_wave.png
```

X20. SSIM and PSNR, final encode against master, same size and frame count (not run):
```
ffmpeg -hide_banner -i final.mp4 -i master.mp4 -lavfi "[0:v][1:v]ssim=stats_file=ssim.log" -f null -
ffmpeg -hide_banner -i final.mp4 -i master.mp4 -lavfi "[0:v][1:v]psnr=stats_file=psnr.log" -f null -
```

X21. VMAF, distorted first and reference second, only if the build has libvmaf (not run):
```
ffmpeg -hide_banner -i final.mp4 -i master.mp4 -lavfi "[0:v][1:v]libvmaf=log_path=vmaf.json:log_fmt=json" -f null -
```

X22. One frame from each video side by side at the same height (not run):
```
ffmpeg -ss 5.0 -i ref1.mp4 -ss 5.0 -i ours.mp4 -filter_complex "[0:v]scale=-1:960[a];[1:v]scale=-1:960[b];[a][b]hstack" -frames:v 1 pair_5s.png
```

## Y. Short Python snippets (Python 3.12, opencv-python, numpy)

All snippets: NOT RUN. They need only `opencv-python` and `numpy` unless marked optional. Paths are placeholders.

Y1. Frame-difference curve and changed-pixel fraction (not run):
```python
import cv2, numpy as np
def motion_series(path, w=270, h=480, thresh=8):
    cap = cv2.VideoCapture(path); prev = None; mad = []; frac = []
    while True:
        ok, f = cap.read()
        if not ok: break
        g = cv2.cvtColor(cv2.resize(f, (w, h), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(np.int16)
        if prev is not None:
            d = np.abs(g - prev)
            mad.append(float(d.mean())); frac.append(float((d > thresh).mean()))
        prev = g
    cap.release()
    return np.array(mad), np.array(frac)   # index i = change from frame i to i+1
```

Y2. Simple cut candidates from an HSV histogram distance (not run; tune `k` on the reference):
```python
import cv2, numpy as np
def cut_candidates(path, k=6.0):
    cap = cv2.VideoCapture(path); prev = None; d = []
    while True:
        ok, f = cap.read()
        if not ok: break
        hsv = cv2.cvtColor(cv2.resize(f, (135, 240)), cv2.COLOR_BGR2HSV)
        hist = cv2.calcHist([hsv], [0, 1, 2], None, [12, 6, 6], [0, 180, 0, 256, 0, 256])
        hist = cv2.normalize(hist, None).flatten()
        if prev is not None:
            d.append(cv2.compareHist(prev, hist, cv2.HISTCMP_BHATTACHARYYA))
        prev = hist
    cap.release()
    d = np.array(d); med = np.median(d); mad = np.median(np.abs(d - med)) + 1e-6
    return [i + 1 for i in np.where((d - med) / (1.4826 * mad) > k)[0]]   # frame numbers that start a new shot
```

Y3. Shot length statistics from a cut list (not run):
```python
import numpy as np
def shot_stats(cut_frames, total_frames, fps=60.0):
    edges = [0] + sorted(cut_frames) + [total_frames]
    L = np.diff(edges) / fps
    return dict(shots=len(L), mean=L.mean(), median=np.median(L), p10=np.percentile(L, 10),
                p90=np.percentile(L, 90), shortest=L.min(), longest=L.max())
```

Y4. Holds and drawing cadence from identical-frame runs (not run; `mad` is from Y1, ideally computed on a box around the moving subject):
```python
import numpy as np
def runs_of_same(mad, tol=0.15):
    same = mad < tol                  # True where frame i+1 looks the same as frame i
    runs, n = [], 1
    for s in same:
        if s: n += 1
        else: runs.append(n); n = 1
    runs.append(n)
    return np.array(runs)             # length in frames each drawing is held
# cadence: np.bincount(runs)[:8]  -> mostly 1 = on ones at 60 fps; mostly 2 = 30 drawings/s;
# mix of 2 and 3 = 24/s; mostly 5 = 12/s. Long runs (for example > 12) are holds.
```

Y5. Dense flow summary with Farneback (not run; slow, use on chosen spans only):
```python
import cv2, numpy as np
def flow_summary(g0, g1):            # two grey uint8 frames of equal size
    fl = cv2.calcOpticalFlowFarneback(g0, g1, None, 0.5, 3, 15, 3, 5, 1.2, 0)
    mag = np.linalg.norm(fl, axis=2)
    return float(np.median(mag)), float(np.percentile(mag, 95)), float((mag > 1.0).mean())
```

Y6. Camera move per frame by corner tracking and a partial affine fit (not run):
```python
import cv2, numpy as np
def camera_step(g0, g1):
    p0 = cv2.goodFeaturesToTrack(g0, maxCorners=200, qualityLevel=0.01, minDistance=30, blockSize=3)
    if p0 is None: return None
    p1, st, _ = cv2.calcOpticalFlowPyrLK(g0, g1, p0, None)
    a, b = p0[st.ravel() == 1], p1[st.ravel() == 1]
    if len(a) < 3: return None
    M, _ = cv2.estimateAffinePartial2D(a, b)
    if M is None: return None
    dx, dy = M[0, 2], M[1, 2]
    rot = np.degrees(np.arctan2(M[1, 0], M[0, 0])); scale = float(np.hypot(M[0, 0], M[1, 0]))
    return dx, dy, rot, scale        # sum dx, dy, rot and multiply scale over a shot for the path
```

Y7. Easing curve of one object by template tracking (not run; `box` = x, y, w, h of the object in the first frame):
```python
import cv2, numpy as np
def track_positions(frames, box):
    x, y, w, h = box; tpl = frames[0][y:y+h, x:x+w]; pos = []
    for f in frames:
        r = cv2.matchTemplate(f, tpl, cv2.TM_CCOEFF_NORMED)
        _, score, _, loc = cv2.minMaxLoc(r); pos.append((loc[0], loc[1], score))
    p = np.array(pos)[:, :2].astype(float)
    dist = np.linalg.norm(p - p[0], axis=1); u = dist / max(dist[-1], 1e-6)   # 0..1 progress per frame
    speed = np.diff(u)
    half_time = float(np.argmax(u >= 0.5)) / max(len(u) - 1, 1)
    return u, half_time, float(speed.max() / max(speed.mean(), 1e-9)), float(u.max() - 1.0)   # curve, half-way time, peak/mean speed, overshoot
```

Y8. Onion-skin blend and difference image (not run):
```python
import cv2, numpy as np
def onion(frames):                    # list of BGR frames of one action
    return np.min(np.stack(frames), axis=0)      # dark lines of every frame survive on light backgrounds (use np.max for light-on-dark)
def diff_image(a, b, gain=4):
    return cv2.convertScaleAbs(cv2.absdiff(a, b), alpha=gain)
```

Y9. Colourfulness (Hasler and Suesstrunk, as coded in the PyImageSearch write-up) and HSV percentiles (not run):
```python
import cv2, numpy as np
def colourfulness(bgr):
    B, G, R = cv2.split(bgr.astype("float"))
    rg = np.absolute(R - G); yb = np.absolute(0.5 * (R + G) - B)
    return float(np.sqrt(rg.std()**2 + yb.std()**2) + 0.3 * np.sqrt(rg.mean()**2 + yb.mean()**2))
def hsv_profile(bgr, s_floor=40, v_floor=40):
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV); H, S, V = cv2.split(hsv)
    ok = (S > s_floor) & (V > v_floor)
    hue_hist = np.bincount((H[ok] // 10).ravel(), minlength=18) / max(int(ok.sum()), 1)   # 18 bins of 20 degrees
    return np.percentile(S, [10, 50, 90]), np.percentile(V, [10, 50, 90]), hue_hist
```

Y10. Lab palette by k-means with pixel shares (not run; OpenCV 8-bit Lab is scaled, so distances are comparable between runs but not exact Delta E):
```python
import cv2, numpy as np
def palette(bgr, k=8):
    small = cv2.resize(bgr, (108, 192), interpolation=cv2.INTER_AREA)
    lab = cv2.cvtColor(small, cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float32)
    cv2.setRNGSeed(0)
    crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5)
    _, labels, centres = cv2.kmeans(lab, k, None, crit, 5, cv2.KMEANS_PP_CENTERS)
    share = np.bincount(labels.ravel(), minlength=k) / len(labels)
    order = np.argsort(-share)
    return centres[order], share[order]
```

Y11. Edge density, flat-fill ratio and colour count (not run; always at the same size for both videos):
```python
import cv2, numpy as np
def line_and_fill(bgr):
    g = cv2.cvtColor(cv2.resize(bgr, (540, 960), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
    edge_density = float((cv2.Canny(g, 50, 150) > 0).mean())
    gf = g.astype(np.float32)
    mean = cv2.blur(gf, (5, 5)); var = cv2.blur(gf * gf, (5, 5)) - mean * mean
    flat_ratio = float((var < 4.0).mean())
    q = (cv2.resize(bgr, (270, 480)) // 16).reshape(-1, 3)
    _, counts = np.unique(q, axis=0, return_counts=True)
    c = np.sort(counts)[::-1]; n90 = int(np.searchsorted(np.cumsum(c) / c.sum(), 0.90) + 1)
    return edge_density, flat_ratio, n90           # n90 = colours needed to cover 90 % of pixels
```

Y12. Outline thickness from a dark-line mask (not run; set `dark` from the reference's line colour):
```python
import cv2, numpy as np
def stroke_width(bgr, dark=70):
    g = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    mask = (g < dark).astype(np.uint8)
    dist = cv2.distanceTransform(mask, cv2.DIST_L2, 5)
    ridge = (dist > 0) & (dist >= cv2.dilate(dist, np.ones((3, 3), np.uint8)) - 1e-3)   # local maxima = line centres
    w = 2.0 * dist[ridge]
    return np.percentile(w, [25, 50, 75]) if w.size else None   # widths in pixels; large values are filled dark areas, not lines
```

Y13. Subject centre, spread and negative space from distance to the dominant background colour (not run):
```python
import cv2, numpy as np
def subject_mass(bgr, thresh=18):
    small = cv2.resize(bgr, (135, 240), interpolation=cv2.INTER_AREA)
    lab = cv2.cvtColor(small, cv2.COLOR_BGR2LAB).astype(np.float32)
    q = (small // 24).reshape(-1, 3); vals, counts = np.unique(q, axis=0, return_counts=True)
    bg = lab.reshape(-1, 3)[(q == vals[counts.argmax()]).all(axis=1)].mean(axis=0)
    w = np.linalg.norm(lab - bg, axis=2); fg = w > thresh
    ys, xs = np.nonzero(fg)
    if xs.size == 0: return None
    cx = float((xs * w[fg]).sum() / w[fg].sum()) / 135; cy = float((ys * w[fg]).sum() / w[fg].sum()) / 240
    height_frac = (ys.max() - ys.min() + 1) / 240
    return cx, cy, height_frac, float(1.0 - fg.mean())    # centre x, centre y (0..1), foreground height, negative space
```

Y14. Caption block position and letter height from a text-colour mask (not run; `lo`, `hi` are BGR bounds of the caption fill colour, `band` limits rows to search):
```python
import cv2, numpy as np
def caption_box(bgr, lo, hi, band=(0.45, 0.95)):
    H, W = bgr.shape[:2]; y0, y1 = int(band[0] * H), int(band[1] * H)
    m = cv2.inRange(bgr[y0:y1], np.array(lo, np.uint8), np.array(hi, np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, _, stats, _ = cv2.connectedComponentsWithStats(m)
    letters = [s for s in stats[1:] if s[cv2.CC_STAT_AREA] > 60]
    if not letters: return None
    hs = np.array([s[cv2.CC_STAT_HEIGHT] for s in letters])
    xs = [s[cv2.CC_STAT_LEFT] for s in letters] + [s[cv2.CC_STAT_LEFT] + s[cv2.CC_STAT_WIDTH] for s in letters]
    ys = [s[cv2.CC_STAT_TOP] for s in letters] + [s[cv2.CC_STAT_TOP] + s[cv2.CC_STAT_HEIGHT] for s in letters]
    return dict(cap_height_frac=float(np.percentile(hs, 90)) / H, left=min(xs) / W, right=max(xs) / W,
                centre_y=(y0 + (min(ys) + max(ys)) / 2) / H)
```

Y15. WCAG contrast ratio between two colours (not run; formula from WCAG 2.1):
```python
def rel_lum(rgb):
    def lin(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(v) for v in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b
def contrast_ratio(rgb1, rgb2):
    a, b = sorted((rel_lum(rgb1), rel_lum(rgb2)), reverse=True)
    return (a + 0.05) / (b + 0.05)
```

Y16. Audio as numbers without extra packages: decode with ffmpeg to raw samples, then RMS per 10 ms and level in pauses (not run):
```python
import subprocess, numpy as np
def load_audio(path, sr=48000):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0, sr
def rms_db(x, sr, hop_ms=10):
    n = int(sr * hop_ms / 1000); x = x[: len(x) // n * n].reshape(-1, n)
    return 20 * np.log10(np.sqrt((x ** 2).mean(axis=1)) + 1e-9)        # one value per 10 ms
# bed test: compare np.percentile(rms, 5) (level in the quietest moments) between ours and the reference;
# clipping test: (np.abs(x) > 0.999).sum() and the longest run of such samples.
```

Y17. Offset between audio onsets and visual events, in frames (not run; `rms` from Y16, `mad` from Y1):
```python
import numpy as np
def audio_onsets(rms, hop_ms=10, rise_db=9, floor_db=-45):
    d = rms[3:] - rms[:-3]                                   # rise over 30 ms
    idx = np.where((d > rise_db) & (rms[3:] > floor_db))[0] + 3
    keep = [i for j, i in enumerate(idx) if j == 0 or i - idx[j - 1] > 8]
    return np.array(keep) * hop_ms / 1000.0                  # seconds
def offsets_in_frames(visual_event_frames, onset_times, fps=60.0):
    v = np.array(visual_event_frames) / fps
    off = np.array([(v_i - onset_times[np.argmin(np.abs(onset_times - v_i))]) for v_i in v]) * fps
    return off, float(np.median(off)), float(np.percentile(np.abs(off), 90))   # positive = picture after sound
```

Y18. First-pass flash count from mean relative luminance (not run; whole-frame only, ignores the area rule; repeat per grid block for a stricter check):
```python
import cv2, numpy as np
def flash_flags(path, fps=60):
    cap = cv2.VideoCapture(path); L = []
    while True:
        ok, f = cap.read()
        if not ok: break
        s = cv2.resize(f, (54, 96), interpolation=cv2.INTER_AREA).astype(np.float32) / 255.0
        lin = np.where(s <= 0.04045, s / 12.92, ((s + 0.055) / 1.055) ** 2.4)
        L.append(float((0.0722 * lin[..., 0] + 0.7152 * lin[..., 1] + 0.2126 * lin[..., 2]).mean()))
    cap.release(); L = np.array(L)
    trans, last, direction = [], L[0], 0                      # frames where a swing of >= 0.10 completes
    for i in range(1, len(L)):
        if abs(L[i] - last) >= 0.10 and min(L[i], last) < 0.80:
            new_dir = 1 if L[i] > last else -1
            if new_dir != direction: trans.append(i); direction = new_dir
            last = L[i]
        elif (direction == 1 and L[i] > last) or (direction == -1 and L[i] < last):
            last = L[i]
    t = np.array(trans)
    worst = max([int(((t >= a) & (t < a + fps)).sum()) for a in t], default=0)
    return worst // 2, trans        # flashes (pairs of opposing swings) in the worst one-second window; flag if > 3
```

Y19. Compare our value with the reference band (not run):
```python
import numpy as np
def band_report(ref_values, ours):
    r = np.array(ref_values, float); n = len(r)
    med = np.median(r); mad = 1.4826 * np.median(np.abs(r - med)); s = r.std(ddof=1) if n > 1 else 0.0
    inside = r.min() <= ours <= r.max()
    z = (ours - r.mean()) / s if s > 0 else float("inf")
    verdict = "inside reference range" if inside else ("near: look at it" if abs(z) <= 3 else "far outside: report")
    return dict(ref_min=r.min(), ref_median=med, ref_max=r.max(), robust_sd=mad, ours=ours, z=z, verdict=verdict)
```

Optional, heavier tools (do not assume installed): PySceneDetect (`scenedetect`), scikit-image (skeleton and medial axis), opencv-contrib-python (saliency), pytesseract plus the Tesseract program, EasyOCR (PyTorch), PaddleOCR (PaddlePaddle), WhisperX or Montreal Forced Aligner (word timings), pystoi, NISQA, DNSMOS, inaSpeechSegmenter (TensorFlow), LPIPS / DISTS / DreamSim / CLIP / DINO / RAFT / TransNet V2 / SyncNet (deep-learning frameworks), EA IRIS (C++ build).

## Z. Disagreements between sources

1. Sync tolerance. The detectability figures behind ITU-R BT.1359 (45 ms early, 125 ms late), EBU R37 (40 early, 60 late), ATSC IS-191 (15 early, 45 late) and film practice (22 either way) differ by a factor of up to eight. I recommend the tight end (ATSC, about 1 frame early to 3 frames late at 60 fps) for hard visual hits and the EBU window as the outer limit.
2. Loudness target. EBU R128 says -23 LUFS; FFmpeg's loudnorm defaults to -24; streaming services are reported at about -14 (blogs, not YouTube documentation), and one mastering source advises not to target a number at all. Resolve by measuring the reference Shorts and matching them.
3. Cut detection thresholds. FFmpeg's select documentation suggests 0.3 to 0.5 on a 0..1 score; scdet uses 8 to 14 on a 0..100 scale (which would be 0.08 to 0.14 if the scales were the same); PySceneDetect uses 27 on its own scale. These are different scores and cannot be converted; each must be tuned separately.
4. Minimum scene length. PySceneDetect documents 15 frames for the Python API and 0.6 s for the command line; at 60 fps these are 0.25 s and 0.6 s, so the same video can give different cut lists from the two entry points.
5. Is SSIM better than PSNR? Its authors and many users say yes; independent studies summarised on the SSIM page found it close to mean squared error and sometimes worse. For our use (encode check) either is adequate.
6. Is VMAF trustworthy? Netflix presents it as a perception predictor; other work found it can be inflated without visible gain and an early version did not beat SSIM on one dataset.
7. MSU benchmark size. The benchmark page itself gives 31 videos in one place and 50 in another, and its scores differ slightly from those quoted on the shot transition detection page (PySceneDetect 0.776 there, 0.735 to 0.753 on the benchmark page).
8. Rule of thirds. Photography teaching treats it as a rule; the one empirical study cited found it plays "only a minor, if any, role" in highly rated images.
9. Shorts safe zone. Third-party pages give safe areas from 840x960 to 900x1400 px and different bottom and right margins; none could be confirmed against Google's own file.
10. Colourfulness formula. The written formula uses rg = R - G and yb = 0.5(R + G) - B directly; the widely copied code takes absolute values first. Use one version consistently (the snippet here follows the code).
11. Subtitle reading speed. Netflix's English guide allows 20 characters per second for adults; other Netflix language guides and research quoted in search summaries give 17, and older practice 12. None was written for word-by-word Shorts captions.
12. Just-noticeable colour difference. Delta E formulas were designed so that 1.0 is one just-noticeable difference, but for the simple CIE76 formula the figure was later put at about 2.3.
13. Can a model judge images? The MLLM-as-a-Judge study found pair comparison close to human preference; "VLMs are blind", "Eyes Wide Shut" and the judge-bias papers show the same class of models failing simple and fine-grained visual tasks. Both hold: models are usable for coarse A-versus-B preference and unreliable for fine geometry, counting and small differences.
14. "VLMs are blind" numbers. The abstract gives a mean of 58.07 percent and best of 77.84 percent; the project page gives 58.57 and about 74; the versions differ slightly.

## AA. Pages actually read

Fetched and read (through an automatic summariser that answers questions about the page; for papers this was the abstract page only):

1. PySceneDetect - Detectors API - https://www.scenedetect.com/docs/latest/api/detectors.html
2. PySceneDetect - Command line reference - https://www.scenedetect.com/docs/latest/cli.html
3. PySceneDetect - Documentation home / quickstart - https://www.scenedetect.com/docs/latest/
4. FFmpeg filter docs (mirror, v7.1) - freezedetect - https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Video/freezedetect.html
5. FFmpeg - mpdecimate - https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Video/mpdecimate.html
6. FFmpeg - blackdetect - https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Video/blackdetect.html
7. FFmpeg - scdet - https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Video/scdet.html
8. FFmpeg - select - https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Multimedia/select.html
9. FFmpeg - ebur128 - https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Multimedia/ebur128.html
10. FFmpeg - loudnorm - https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Audio/loudnorm.html
11. FFmpeg - silencedetect - https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Audio/silencedetect.html
12. FFmpeg - astats - https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Audio/astats.html
13. FFmpeg - signalstats - https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Video/signalstats.html
14. FFmpeg - vfrdet - https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Video/vfrdet.html
15. FFmpeg - ssim - https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Video/ssim.html
16. FFmpeg - psnr - https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Video/psnr.html
17. FFmpeg - libvmaf - https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Video/libvmaf.html
18. FFmpeg - tile - https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Video/tile.html
19. FFmpeg - photosensitivity - https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Video/photosensitivity.html
20. FFmpeg Filters Documentation (official; only the first part and table of contents were readable) - https://ffmpeg.org/ffmpeg-filters.html
21. ffprobe Documentation - https://ffmpeg.org/ffprobe.html
22. Shot transition detection (Wikipedia) - https://en.wikipedia.org/wiki/Shot_transition_detection
23. MSU Shot Boundary Detection Benchmark - https://videoprocessing.ai/benchmarks/shot-boundary-detection.html
24. TransNet V2 (arXiv abstract) - https://arxiv.org/abs/2008.04838
25. Shot (filmmaking) (Wikipedia) - https://en.wikipedia.org/wiki/Shot_(filmmaking)
26. Optical flow (Wikipedia) - https://en.wikipedia.org/wiki/Optical_flow
27. RAFT (arXiv abstract) - https://arxiv.org/abs/2003.12039
28. Video Stabilization Using Point Feature Matching in OpenCV (LearnOpenCV) - https://learnopencv.com/video-stabilization-using-point-feature-matching-in-opencv/
29. Twelve basic principles of animation (Wikipedia) - https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation
30. Inbetweening (Wikipedia) - https://en.wikipedia.org/wiki/Inbetweening
31. Onion skinning (Wikipedia) - https://en.wikipedia.org/wiki/Onion_skinning
32. Limited animation (Wikipedia) - https://en.wikipedia.org/wiki/Limited_animation
33. Easing function (Wikipedia; very short) - https://en.wikipedia.org/wiki/Easing_function
34. Contact print (Wikipedia) - https://en.wikipedia.org/wiki/Contact_print
35. Structural similarity index measure (Wikipedia) - https://en.wikipedia.org/wiki/Structural_similarity_index_measure
36. Peak signal-to-noise ratio (Wikipedia) - https://en.wikipedia.org/wiki/Peak_signal-to-noise_ratio
37. The Unreasonable Effectiveness of Deep Features as a Perceptual Metric / LPIPS (arXiv abstract) - https://arxiv.org/abs/1801.03924
38. DISTS (arXiv abstract) - https://arxiv.org/abs/2004.07728
39. DreamSim (arXiv abstract) - https://arxiv.org/abs/2306.09344
40. VMAF FAQ (Netflix, GitHub) - https://github.com/Netflix/vmaf/blob/master/resource/doc/faq.md
41. Video Multimethod Assessment Fusion (Wikipedia) - https://en.wikipedia.org/wiki/Video_Multimethod_Assessment_Fusion
42. A Neural Algorithm of Artistic Style (arXiv abstract) - https://arxiv.org/abs/1508.06576
43. Neural style transfer (Wikipedia) - https://en.wikipedia.org/wiki/Neural_style_transfer
44. CLIP (arXiv abstract) - https://arxiv.org/abs/2103.00020
45. DINO (arXiv abstract) - https://arxiv.org/abs/2104.14294
46. Measuring Style Similarity in Diffusion Models / CSD (arXiv abstract) - https://arxiv.org/abs/2404.01292
47. Frechet inception distance (Wikipedia) - https://en.wikipedia.org/wiki/Fr%C3%A9chet_inception_distance
48. Computing image "colorfulness" with OpenCV and Python (PyImageSearch) - https://pyimagesearch.com/2017/06/05/computing-image-colorfulness-with-opencv-and-python/
49. Color difference (Wikipedia) - https://en.wikipedia.org/wiki/Color_difference
50. Color quantization (Wikipedia) - https://en.wikipedia.org/wiki/Color_quantization
51. Contrast (vision) (Wikipedia) - https://en.wikipedia.org/wiki/Contrast_(vision)
52. Canny edge detector (Wikipedia) - https://en.wikipedia.org/wiki/Canny_edge_detector
53. scikit-image - Skeletonize example - https://scikit-image.org/docs/stable/auto_examples/edges/plot_skeleton.html
54. Saliency map (Wikipedia) - https://en.wikipedia.org/wiki/Saliency_map
55. OpenCV Saliency Detection (PyImageSearch) - https://pyimagesearch.com/2018/07/16/opencv-saliency-detection/
56. Rule of thirds (Wikipedia) - https://en.wikipedia.org/wiki/Rule_of_thirds
57. Tesseract - Improving the quality of the output - https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html
58. EasyOCR (GitHub) - https://github.com/JaidedAI/EasyOCR
59. PaddleOCR (GitHub) - https://github.com/PaddlePaddle/PaddleOCR
60. WCAG 2.1 Understanding 1.4.3 Contrast (Minimum) - https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html
61. WCAG 2.1 Understanding 2.3.1 Three Flashes or Below Threshold - https://www.w3.org/WAI/WCAG21/Understanding/three-flashes-or-below-threshold.html
62. Netflix English Timed Text Style Guide - https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-Timed-Text-Style-Guide
63. YouTube recommended upload encoding settings - https://support.google.com/youtube/answer/1722171
64. EBU R 128 (Wikipedia) - https://en.wikipedia.org/wiki/EBU_R_128
65. LUFS (Wikipedia) - https://en.wikipedia.org/wiki/LUFS
66. YouTube "Stats for nerds" loudness explained (Production Advice) - https://productionadvice.co.uk/stats-for-nerds/
67. Understanding spectrograms (iZotope) - https://www.izotope.com/en/learn/understanding-spectrograms.html
68. Identifying Audio Problems (iZotope RX 6 help) - https://s3.amazonaws.com/izotopedownloads/docs/rx6/68-audio-problems/index.html
69. Montreal Forced Aligner user guide - https://montreal-forced-aligner.readthedocs.io/en/latest/user_guide/index.html
70. WhisperX (GitHub) - https://github.com/m-bain/whisperX
71. Whisper (arXiv abstract) - https://arxiv.org/abs/2212.04356
72. Speech tempo (Wikipedia) - https://en.wikipedia.org/wiki/Speech_tempo
73. pystoi (GitHub) - https://github.com/mpariente/pystoi
74. Perceptual Evaluation of Speech Quality (Wikipedia) - https://en.wikipedia.org/wiki/Perceptual_Evaluation_of_Speech_Quality
75. DNSMOS (arXiv abstract) - https://arxiv.org/abs/2010.15258
76. NISQA (GitHub) - https://github.com/gabrielmittag/NISQA
77. inaSpeechSegmenter (GitHub) - https://github.com/ina-foss/inaSpeechSegmenter
78. Onset (audio) (Wikipedia) - https://en.wikipedia.org/wiki/Onset_(audio)
79. Audio-to-video synchronization (Wikipedia) - https://en.wikipedia.org/wiki/Audio-to-video_synchronization
80. ITU-R BT.1359 record page - https://www.itu.int/rec/R-REC-BT.1359
81. EBU R 037 publication page - https://tech.ebu.ch/publications/r037
82. SyncNet / Lip Synchronisation (Oxford VGG) - https://www.robots.ox.ac.uk/~vgg/software/lipsync/
83. ITU-R BT.1702 record page - https://www.itu.int/rec/R-REC-BT.1702
84. Harding test (Wikipedia) - https://en.wikipedia.org/wiki/Harding_test
85. Trace Center PEAT - https://trace.umd.edu/peat/
86. EA IRIS (GitHub) - https://github.com/electronicarts/IRIS
87. ITU-R BT.500 record page - https://www.itu.int/rec/R-REC-BT.500
88. Subjective video quality (Wikipedia) - https://en.wikipedia.org/wiki/Subjective_video_quality
89. Mean opinion score (Wikipedia) - https://en.wikipedia.org/wiki/Mean_opinion_score
90. Two-alternative forced choice (Wikipedia) - https://en.wikipedia.org/wiki/Two-alternative_forced_choice
91. Just-noticeable difference (Wikipedia) - https://en.wikipedia.org/wiki/Just-noticeable_difference
92. Pairwise comparison (psychology) (Wikipedia) - https://en.wikipedia.org/wiki/Pairwise_comparison_(psychology)
93. Change blindness (Wikipedia) - https://en.wikipedia.org/wiki/Change_blindness
94. Standard score (Wikipedia) - https://en.wikipedia.org/wiki/Standard_score
95. Prediction interval (Wikipedia) - https://en.wikipedia.org/wiki/Prediction_interval
96. Median absolute deviation (Wikipedia) - https://en.wikipedia.org/wiki/Median_absolute_deviation
97. Multiple comparisons problem (Wikipedia) - https://en.wikipedia.org/wiki/Multiple_comparisons_problem
98. Goodhart's law (Wikipedia) - https://en.wikipedia.org/wiki/Goodhart%27s_law
99. Vision language models are blind (arXiv abstract) - https://arxiv.org/abs/2407.06581
100. Vision language models are blind (project page) - https://vlmsareblind.github.io/
101. Evaluating Object Hallucination in Large Vision-Language Models / POPE (arXiv abstract) - https://arxiv.org/abs/2305.10355
102. Towards Understanding Sycophancy in Language Models (arXiv abstract) - https://arxiv.org/abs/2310.13548
103. Eyes Wide Shut? Exploring the Visual Shortcomings of Multimodal LLMs (arXiv abstract) - https://arxiv.org/abs/2401.06209
104. MLLM-as-a-Judge (arXiv abstract) - https://arxiv.org/abs/2402.04788
105. Fooling the LVLM Judges (arXiv abstract) - https://arxiv.org/abs/2505.15249
106. TempCompass (arXiv abstract) - https://arxiv.org/abs/2403.00476
107. Anthropic - Vision documentation - https://platform.claude.com/docs/en/build-with-claude/vision
108. Anthropic - Prompting best practices (vision section) - https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices

Search result summaries only (the pages themselves were not opened; rules that rely on them say so):
- YouTube Shorts safe zones (several third-party tool pages such as Kapwing, Revid, Poster.ly, Somake, Adaptly).
- Detecting animation on twos / duplicate frames (forum threads; no published method found).
- Frozen-frame detection thresholds in Python (gists and forum posts).
- Subtitle reading speed research (Szarkowska and others; other Netflix language guides).
- CSD comparisons and a 2026 critique of raw CSD scores.
- Vision-model judge bias papers (position bias, MM-JudgeBias, VisionQ).
- YouTube -14 LUFS reports (Frame.io, MeterPlugs, Youlean and others).
- Hasler and Suesstrunk 2003 paper record (EPFL Infoscience) and later colourfulness studies.
- Smartphone viewing distance studies (PubMed, PLOS ONE and others).

Tried and failed (not counted): OpenCV official documentation pages (refused, error 403), the Cinemetrics article on Wikipedia (not found) and cinemetrics.lv (empty), the LPIPS Wikipedia page (not found), librosa onset_detect documentation (not found), FFmpeg wiki FFprobeTips (blocked), BBC subtitle guidelines (blocked), Google's Universal Safe Zones PDF (unreadable), the EPFL page for the colourfulness paper (not found). One fetched arXiv page turned out to be an unrelated paper and is not listed.

## AB. Honest notes on gaps

1. Nothing was run. Every command and snippet is untested on this machine; expect small fixes (quoting, option spelling, thresholds) on first use. Verify each once on a reference file before relying on it.
2. I read papers at abstract level only and several standards (BT.500, BT.1359, BT.1702, EBU R37, R128, BS.1770) only through record pages or encyclopaedia summaries, not the standards' own text. Numbers quoted from them are second-hand.
3. OpenCV's own documentation could not be opened. Function names and argument orders in the snippets come from the LearnOpenCV and PyImageSearch tutorials and from general knowledge; check `help(cv2.calcOpticalFlowFarneback)` and similar before use. DIS flow is mentioned but has no snippet for this reason.
4. No cinemetrics source could be opened, so the shot-length distribution advice (median, skew, lognormal-like shape) is general knowledge and not confirmed here.
5. I found no published method for detecting ones versus twos inside a 60 fps file; the run-length method in section F is my own and needs testing against a shot whose cadence is known.
6. I found no measured thresholds for flat-colour animation for any detector; all thresholds must be tuned on the reference files.
7. The Shorts safe zone has no confirmed official figure in this file. Measuring the reference's own caption and face placement is the fallback.
8. The colourfulness category boundaries from the original paper could not be confirmed and are deliberately left out.
9. The flash snippet implements only a whole-frame reading of the WCAG luminance definition; it does not implement the red-flash test, the area rule or pattern checks. A pass from it is not a safety certificate; IRIS is the open tool to build if this matters.
10. The audio-bed test (level in pauses) and the description of what music looks like on a spectrogram are my own reasoning; I found sources for hum, hiss, clicks, clipping and "s" sounds only.
11. No source was found that sets caption size or reading speed for word-by-word Shorts captions; broadcast subtitle limits are only an outer bound.
12. Statistical advice for five reference videos uses textbook formulas that assume roughly normal, independent values; real style measurements may be neither. The leave-one-out calibration in rule 258 is the practical safeguard.
13. Research on vision-model weaknesses moves quickly and the studies cited tested older models; the direction of the weaknesses (fine geometry, counting, small text, motion, agreeableness) is still the safe assumption, but the percentages will not match the current model.
14. I did not research HDR, 10-bit colour, or per-platform re-encoding behaviour beyond YouTube's recommended upload settings; Instagram Reels specifications are not covered.
15. Rule count: 280 numbered rules in 21 lettered sections (A to U).
