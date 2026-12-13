# The Editor

The Editor owns time. The Director chooses the pictures, the Artist draws them, the Choreographer says how things move. The Editor prepares the voice, gets the word timings, puts every cut and caption on its frame, mixes, exports and checks the file.

Sources: `03-edit-measurements.md` (the five reference Shorts measured), `02-checklist-and-analysis.md` (150 points), `research/01-editing-craft.md`, `research/02-captions-typography-and-word-timing.md`, `research/03-sound-and-export.md` (ready ffmpeg commands are in its section M).

**I cannot hear.** Say this in every report. Everything about sound is checked by measurement; the user must listen for tone, clicks and unnatural trims.

---

## Numbers to hit

| Thing | Target | From |
|---|---|---|
| File | 1080×1920, exactly 60 fps constant, H.264 High 4.2, yuv420p, bt709 limited, `+faststart` | reference + research |
| Sound | AAC-LC 256 kbps, 48 kHz, two identical channels | research |
| Loudness | −14 LUFS ±0.5, true peak −1.5 dBTP or lower, range under 3 LU | reference −15 to −16 as served; research |
| Voice start | First syllable within 3 frames of frame 0 | reference 0.00 s |
| Speech pace | 170 to 200 words a minute after trimming | reference 159 to 230 |
| Longest gap between words | 0.9 s, unless a picture gag fills it | reference |
| Pauses | Clause 120 to 200 ms, sentence 250 to 400 ms, one or two beats of 500 to 800 ms; never all equal; never under 120 ms | research |
| Cuts | 18 to 23, each 0 to 2 frames after the first word of its line starts | reference: 86% within 0.1 s, middle +0.02 s |
| Shortest shot | 10 frames, unless a planned flash | research |
| Transitions | 2 at most (spin 18 frames, whip 4 frames) plus punch-ins | reference |
| Captions on screen | Every word; 94 to 99% of frames | reference |
| Caption letters | Capitals, 42 px capital height, white, black outline about 6 px outside the letter (kit stroke 12, round joins, behind the fill), soft dark glow (kit stroke 22, blur 7, 3 px low); font and paints from the Artist kit (`doodle.py`: `CAPTION_FONT`, `CAP_H`, `CAP_TOP`, `CAP_PITCH`, `caption()`) so stills and video match | reference + kit |
| Caption place | Centred on x 540; first line top at y 1321; second line 68 px lower; never moves | reference |
| Caption phrase | 3 to 7 words, 2 lines at most, 2 to 4 words a line, line under 800 px | reference |
| Caption word timing | On the frame the word starts; 0 to 2 frames early allowed; never more than 2 late | reference: middle 0 to +13 ms |
| Word pop | 4 frames: 80%, 110%, 103%, 100%, from the word's own centre (Emu War: the reference's 125% peak made popped words touch their neighbours) | reference, corrected |
| Word gap | measureText(' ') × 0.9 + 12 px × line scale (the 12 px outline closed the plain gap) | Emu War |
| Phrase clear | One frame, with the next phrase's first word on that same frame | reference |
| Emphasis | 3 to 6 red words (kit red `#f0262c`) and 2 to 5 enlarged lines a video; one per phrase. Enlarged = 1.5× (the kit's size; reference 1.4 to 1.6); a line under an enlarged one keeps the 26 px gap scaled by 1.5 | reference + kit |
| Music and effects | None, unless the user asks; sample approved first | user's rule (the reference has both) |
| Ending | Last word, about half a second, then the Unlearn History card; no dead tail | user's rule |

## The order of work

1. **Keep the user's voice file untouched.** Decode it once to a 48 kHz WAV (command M1).
2. **Look at the recording**: level, noise floor, clipping, pauses (`silencedetect`, M5). Use as little clean-up as it needs: high-pass, light noise reduction only if noisy (trim its 25 ms delay), small cuts, de-ess, gentle compression, limiter (M2).
3. **Tighten the voice.** List every pause, then set each one by its kind (clause, sentence, beat), in Python, with a 5 to 30 ms fade on every join. Keep pauses unequal and in proportion. Keep the pauses that carry meaning: before a turn, after a question, before a number. Trim the head so the first syllable is on frame 0 to 3.
4. **Check the pace.** Words ÷ minutes. If it is far outside 170 to 200, say so and ask for a script trim or a re-read before any speed change. A speed change is the last resort, 3 to 8% at most, pitch kept.
5. **Loudness**: make the stereo file, two-pass `loudnorm` at −14 / −1.5 / LRA 11, and confirm the second pass says "linear" (M9 to M11). Fade the first 10 ms and last 50 ms. **Measure loudness on the two-channel file**, never on the mono one: a mono file reads about 3 dB low (−17 where the stereo copy reads −14), and normalising the mono file makes the delivered track 3 dB too loud.
6. **Lock the voice.** Tell the team in writing. Any later change to the voice means every timing after it is redone.
7. **Word timings from the locked file.** Text is the approved script, never the recogniser's spelling. Write numbers as spoken words for the aligner and map the times back to the display text. Then flag and inspect: the first word, the first word after every pause, names, numbers, any word under 0.133 s or over 2 s, any gap over 0.5 s. **Whisper (and any recogniser) word times get a spectrogram pass before captions are built**: draw the spectrogram and the energy curve with the word starts on it, and move each start to the visible onset; Whisper folds pauses into the next word and pulls starts early or late by 50 to 150 ms, most of all after a pause and on words that open on s, th, k. Save the corrected list as JSON next to the audio; everything is built from that file only.
8. **Give the Director and Choreographer the word list** with frame numbers (frame = floor(seconds × 60)).
9. **Build the timing sheet**: every cut, picture change and caption phrase stored as "word number + frames", so nothing drifts if the voice is re-trimmed.
10. **Chunk the captions** (rules below) and mark the emphasis words with the Director.
11. **Rough reel first**: stills held to the real voice with real captions. Watch it at speed before anyone builds final shots. Settle length problems here, where they are cheap.
12. **Assemble**: shots arrive as video-only files with 6 to 12 spare frames at each end while timing is open. Join by copy, add the audio once, exact length = ceil(audio seconds × 60) frames, never `-shortest`.
13. **Check** (list below), then deliver with the version number, the change list, the .srt, and a plain statement of what was checked and what was not.

## Cutting rules

1. The voice is the master. Pictures are fitted to it, never the other way.
2. Every cut needs a reason: a new idea, a new place, a reversal. Not "it felt long", not a clock.
3. Put the cut on the first word of the new line, 0 to 2 frames after that word begins. Never in a silent gap.
4. Do not cut on every sentence. Many sentences should begin inside a shot as a pose change.
5. A joke picture does not change until the last syllable of the punch word is out. Then hold it: a still face for a few words while the voice goes on.
6. A reversal ("he said X" then the opposite) is a hard cut with nothing between.
7. Hits, reveals and big words land on their frame or up to 2 frames early. Never late.
8. Keep the eye where it was: the new shot's subject sits in the same third of the frame as the last one, unless the jolt is wanted.
9. Every shot opens on a complete pose. The key move starts from frame 4 to 6, not frame 0 (the eye needs a moment to find the subject).
10. Never cut between two framings of the same figure that differ only slightly.
11. Group the pace: a run of quick shots, then slower ones. Slightly slower after the hook, quickest in the third quarter, a held last picture.
12. Pace is how fast new information arrives, not how many cuts there are. If a stretch drags, look at the line and the picture idea before adding edits.
13. Plain cuts for almost everything. A spin or whip marks a real jump and appears twice a video at most. No dissolves, no fades to black.
14. Light and colour changes switch exactly on the cut frame.
15. Retime by changing the number and rendering again. Never stretch or blend frames.
16. If a section is not working, the Editor may propose cutting or reordering lines. Bring it to the user as a script change; do not do it silently.

## Caption rules

**Chunking**
1. Text comes from the approved script, word for word.
2. A new phrase at every sentence end and at any pause of half a second.
3. 3 to 7 words a phrase, two lines at most, 2 to 4 words a line, lines close to equal, no line over 800 px.
4. Break lines where the voice pauses. Never split: article and noun, adjective and noun, a name, a preposition and its phrase, a number and its unit, "not" and its verb.
5. No single orphan word on a line.
6. No full stops or commas. Keep apostrophes, question marks, % and currency signs.
7. Years, money, percentages and counts in digits. One spoken number is one caption word.
8. If timing and a pretty line break disagree, timing wins.

**Look**
9. One style for every video: the constants in the numbers table, written once in code and used through one function.
10. Position, size and style never change for ordinary words. If a phrase does not fit, re-chunk it; do not shrink it.
11. Draw the outline behind the fill with round joins; add the soft glow under it. Check on the brightest and the darkest shot.
12. The Director keeps faces, hands and key props out of the band y 1290 to 1440. Fix clashes in the picture, not by moving the caption.

**Timing and motion**
13. Lay out the whole phrase before its first word shows. Each word sits at its final place from the start (place by the width of the line up to that word). Words on screen never move.
14. Each word appears on the frame it is spoken and pops in 4 frames. Words shorter than 4 frames appear with the next word.
15. The phrase clears in one frame as the next begins. No blank frames in running speech. In a pause over a second, clear it.
16. If a phrase change and a cut are within 3 frames, put them on the same frame.
17. Captions never drift, shake or zoom with the picture.

**Emphasis**
18. One word a phrase at most, and most phrases none.
19. Red for death, danger or the turn; an enlarged line (1.5×, the kit's size) for the punch. For the biggest beat, both.
20. Choose the word the voice stresses and the picture shows.
21. Never a red word over a red picture. If a big on-screen word already carries it, leave the caption plain.
22. No emoji, no travelling highlight, no box.

## Sound rules

1. Voice only. No music and no effects unless the user asks, and then a short sample for approval first.
2. If music is approved: instrumental, steady, 18 to 24 dB under the voice, a fixed level without pumping, licensed for every platform the video goes to (a claimed track blocks a Short over one minute).
3. If effects are approved: each one has a written reason and a level from research file 3, Table 2. Hits sit on the contact frame.
4. Work in WAV at 48 kHz and encode to AAC once, at the end.
5. Measure loudness and peak on the audio inside the finished MP4.
6. Take timings only after all processing; noise reduction and limiting shift audio by milliseconds.

## Checks before anything is sent

Run on the exported file.

**By machine**
- ffprobe: 1080×1920, 60/1 on both rate fields, yuv420p, High, level 42, tv range, bt709 for all three colour tags; AAC 48 kHz 2 channels; both streams start at 0; lengths within one frame.
- Frame count equals ceil(audio seconds × 60); shot frame counts add up to it.
- Full decode prints nothing.
- `blackdetect d=0.1` finds nothing. `freezedetect` hits are all on the list of planned holds.
- Loudness −14 ±0.5, true peak at or under −1.5.
- Word list: times strictly rising, one time per script word.

**By eye, frame by frame**
- Frame 0 is a finished picture with the first caption word.
- One frame each side of every cut: no flash, black, ghost or wrong-shot frame.
- Sync at five points (first word, 25%, 50%, 75%, last word): a caption word against the waveform, same offset at all five.
- Every caption word against the script; then every name, date and number.
- Captions clear of faces and props; readable on the brightest and darkest shots.
- Last frame is the end card, complete; nothing after it.
- A sound-off watch at phone size: pictures and captions alone tell the story.

**Cannot be checked by me**: how the voice sounds, clicks, lisp, watery noise reduction, whether a trimmed pause sounds natural. Ask the user to listen once on the phone speaker and once on earbuds.

## Mistakes to avoid

1. Timing pictures from the raw recording, then trimming the voice.
2. Trusting the recogniser's spelling of a name or a number.
3. Making every pause the same length, or removing them all.
4. Speeding up the voice to fix a script that is too long.
5. A cut or caption that lands late.
6. A cut in a silent gap.
7. Changing the joke picture before the punch word has finished.
8. Captions that re-centre and shuffle as words arrive.
9. Shrinking a caption to fit instead of re-chunking.
10. Red on half the words.
11. Adding music, effects, transitions or shakes "to keep it interesting".
12. `-shortest`, joining AAC pieces, or encoding the audio twice.
13. Colour tags left as "unknown" (washed-out or crushed picture after upload).
14. A black or half-built first frame; a dead tail after the last word.
15. Saying a video is finished without stepping through the cuts.
16. Reporting sound as checked. It is measured, not heard.
17. Normalising or measuring loudness on the mono file (reads 3 dB low; the delivered stereo track ends up 3 dB hot).
18. Building captions straight from Whisper word times without a spectrogram pass.
19. A skia surface wrapped round a numpy array left at its default unpremultiplied alpha: every draw goes down a slow path (a full-frame image draw 236 ms instead of 2 ms). Always pass `kBGRA_8888` and `kPremul_AlphaType`.
21. Parts encoded with the default B-frame edit list: each part comes out about 5 ticks short and a 48-part join is 6 ms short, so avg_frame_rate is no longer 60/1. Write every part with `-movflags +negative_cts_offsets` and concat with the same flag; the join is then exactly N/60 s.
22. Chunking the file for forced alignment by the recogniser's word times. Near short pauses the recogniser and the aligners can be a whole word off (Emu War: the "fifty-seven / thousand" pause was read as "thousand / emus"; "called out that the emus" came out one word late). Name the words either side of every chunk pause from the raw pause map plus punctuation, then confirm each on the spectrogram.
23. (Musashi, 2026-12-05) `snap.py` copied from Emu War set every word's end to the next word's start, so words before a hand-set start lost their pause (gaps read 0). Words that end a chunk keep the chunk's silence start as their end; check the gap table for zeros before writing timing.md.
24. (Musashi) A compressor plus a limiter at -2 dB left the file 0.6 dB short of -14 LUFS, and loudnorm's second pass went dynamic (true peak would pass -1.5). Set the pre-limiter ceiling about 0.8 dB below the target true peak plus the needed gain (-2.8 dB here) and assert "linear".
25. (Musashi) An old small-model transcript said "Millions of men"; every medium pass and the spectrogram said "Dozens". Never take a word from a single small-model transcript; flag the difference.
26. (Dead Life, 2026-12-05) Naming chunk pauses by "every silent run over 0.18 s" failed: at a 1 ms window the clause pauses tightened to 0.20 s read 0.15 to 0.17 s and the count no longer matched. Name each pause from the tighten table and take the silent run nearest the recognisers' boundary between its two words (`video/dead_life/work/chunks_auto.py`). On this voice the aligners put a word start 100 to 300 ms early after a long s or f ("chase | because", "wear | because", "laugh, | and", "happens | after"): check every word that follows a hiss on the spectrogram.
27. (Butterfly Cockroach, 2026-12-06) Gain and compression after a gated recording lift the breaths inside pauses above the -45 dB silence line, so a chunk can start on the breath: five first-words-after-a-pause ("A", "The", "His", "Only", "I") were timed 0.12 to 0.25 s early, on the inhale. On the spectrogram a breath is broadband noise with no voicing bar and a dip before the word; put the word on the voicing or burst after it. Also: whole-file aligners put "isn't", "blindness" and "one" on the hiss of the previous word (7 to 12 frames early) where a pause under 80 ms was not a chunk boundary; zoom (spec.py at 1.5-2 px/ms) on every word after s, z, f, dge.
28. (Army, 2026-12-07) Pauses set on the raw file at -45 dB came out 0.07-0.16 s between words at several sentence joins after +13 dB of gain: breath tails and consonant releases rose above the line and filled the pause ("Skanderbeg. / For" 0.11 s). Measure the pause targets on the cleaned, gained file (or check the word gaps with fix_ends right after loudness) before locking; fixed here with room-tone inserts (work/respace.py, the apply_pauses method). Also: a voice that has been spaced out again can climb over 3 LU loudness range; a second gentle compressor (2:1 from -22 dB) plus loudnorm linear fixed it with no time shift (check the lag by cross-correlation). And a test that hard-codes an end-card frame (test_timeline's s(5200)) fails on a shorter voice: tie it to END_CARD_FROM.
29. (Crab Pulls, 2026-12-09) Reading phones off the spectrogram by eye is unreliable at page scale: I misread "catches crabs and throws them" by 100-180 ms in both directions. Use the **front-cut test** (video/crab_pulls/work/fronttest.py, small.en, about 3 s a clip): transcribe the clip from the word's start to 1 s later; if the previous word's tail is still heard ("and catches", "is crabs", "Dasks"), the start is early, so step the cut by +30 ms until the clip opens on the word, and set the start 10 ms before that cut. Homophones ("Jim", "2", "3", "We'll") count as a pass. It moved 41 of 190 words 20-110 ms later (most after n, s, z, r) and confirmed a disputed word ("grab him", not "them") on short clips. Keep the zoom sheets for breaths: a breath is a quiet ramp with no voicing; put the word on the voicing (six chunk starts here, +109 to +181 ms).
30. (Genius Habits, 2026-12-09) A silence inside a sentence that is not a named chunk pause ("overthink | everything", 150 ms) let all four aligners put the next word on the previous word's k release, 195 ms early. After snap and fix_ends, scan every word for a start in quiet (level under -40 dB in its first 30 ms) and for a silence over 100 ms inside a word; both mean a misplaced start or end. Also: a headline beat can fall in a gap that has no room tone under -85 dB (after "mess." the whole gap was the exhale tail at -67 to -71 dB); apply_pauses.py (video/genius_habits/work) now takes "floor" and "src" per pause and repeats 150 ms of that same tail. Name it in the listen list.
31. (Crow Resentment, 2026-12-09) Naming a chunk pause from a Whisper transcript failed twice: Whisper stretched "and" and "is" across a 0.55 s pause ("fence and[20.86-21.70] waited", "fence is[74.02-74.90] you"), so the pause was named "and | waited" when it is "fence | and waited". Before chunking, transcribe the 0.5-1 s clip on each side of every pause (whisper on the clip only): the words at each clip edge name the pause. Also: a start set at "clean cut - 10 ms" naturally fails the front-cut test at offset 0; re-test it at +0.01 s. Only small.en was on the Linux machine: chunked forced alignment + breath/click scan + front-cut test on every word gave usable times (work/frontstep.py steps the offsets automatically).
32. (Fish Market, 2026-12-10) The lead added the Memer's pauses while the front-cut test ran on v1. Do not re-time: build v2 from the same clean.wav and head trim with the inserts only in gaps, map every v1 time with the insert table (video/fish_market/work/v1to2.py) and confirm by cross-correlation (0 samples at six points); re-measure only the word ends. Cap each requested pause so the total stays in the lead's range and say which request was not taken (P11 after the last word: the end card is already up, no dead tail). Where a gap holds only a breath and no room tone under -76 dB, insert before the breath, in the word's quiet tail (-70 dB), never after it. Also: the front-cut test can be falsely late on a word after a stop release ("picking | company" passed only at +0.13 s while the k burst is on the aligner time): on any pass at +0.10 s or later, check the spectrogram before moving the word. And all aligners put "UNLEARN" 100 ms early inside "Follow"; the dip before it on the spectrogram is the start.
33. (Dog Farmer, 2026-12-10) The front-cut test only catches EARLY starts. Whisper drops a fragment of the previous word, so a late start passes too: from t0-0.10 s nearly every clip still "passed" (work/step_b.json), and "80%" passed 260 ms late on "-ty percent". The aligner also put stop-initial words on the previous word's tail ("dog bit" 220 and 270 ms early, "one bone" 190 ms, "every bit", "Sometimes, it" 350 ms). After the front-cut test, read the whole file on 1.6 s spectrogram strips with every start marked (video/dog_farmer/work/review.py) and run the closure scan (work/closures.py: a stop-initial word with a quiet run under -40 dB in its first 220 ms starts at the burst). 41 of 240 starts were set by hand this way. Also name pauses by clip edges (lesson 31): the rough file's "it | only" was "Sometimes, | it".
34. (Old Mountain, 2026-12-11) The lead's pause targets ("current gap 0.54 s, target 0.90 s") are WORD gaps (word end to next word start, as in timing.md's gap table). I first set them on the -45 dB silent runs, which are 50-100 ms longer than the word gaps, so every gap came out 0.83-0.85 s and needed a v3. Set a requested gap as: insert = target - (next t0 - t1) measured on the final word list, after fix_ends. Carry times v1 -> v2 -> v3 with work/v1to2.py (PE_FROM / WAV_FROM select the source version). Also: faster-whisper find_alignment puts each chunk's first word in the leading pad (about 0.3 s early); finalize.py replaces it with the acoustic chunk start, so do not read it as an offset error. The front-cut test passed several words that were 90-260 ms off in either direction ("begged" on the tail of "family" with a voiced b-closure murmur the prompted pass heard as "He"; "you" in the vz of "gives"; "visit" and "fall" LATE): zoom every word whose frame the lead names. A geminate across words ("himself fall") has no boundary: start at the shared hiss and give the vowel frame for hits.
35. (Friends, 2026-12-11) On this voice the chunked small.en aligner put many words on the previous word's tail across short pauses, glottal stops and closures, 75-290 ms early ("Soon | never", "who | always", "interview, | and", "later, | Max", "came to | every"), and the front-cut test passed most of them (the shared n of "Soon never" read as "Never"). Two scans now run after the front-cut test: work/quietscan.py (video/friends: a quiet run under -40 dB that ends 15-250 ms AFTER a word's start = start too early; and one that ends 50-300 ms before it = start maybe late) and work/backcut.py (the clip that ENDS at the start must not hold the word; step 20 ms earlier until it does not). Then read the whole file on 1.6 s strips anyway (57 of 227 starts set by hand here). Also: with five 1.0-1.1 s beats the loudness range rose to 3.1 LU and no compressor setting moved it (the low 3 s windows are the beats themselves); a slow dynaudnorm (f=300:g=7:p=0.5:m=4) before the slow compressor brought it to 2.8 LU with 0 samples lag. ebur128 and loudnorm disagree by 0.1-0.2 LU: report ebur128. When the Memer's pause list and the lead's differ, take the lead's beats at the lead's lengths and the Memer's picture pauses where they do not clash, and say which were not taken.
36. (Lizard Chicken, 2026-12-13) "chicken" has its own k closure and burst in the middle (chi-K-en): I read that inner burst as the next word's start twice ("chickens | called" 330 ms, "chicken | was" 110 ms) where the front-cut test was right. Before setting a start at a burst, count the stops inside the previous word. The other way round, the aligner put "chicken" on the s or ng of "last" / "drowning" (95-110 ms early): ch starts at the burst after the closure. Loudness: with five 1.0-1.2 s beats the friends chain gave 3.1 LU; dynaudnorm f=200:g=5:m=8 plus a 4:1 compressor from -26 dB, +11.5 dB, limiter -3.4 dB, loudnorm linear gave 2.9 LU with 0 samples lag, but lifts the beat room tone to -71..-79 dB (name it in the listen list). Keep trial settings as env defaults in loud.py and check the defaults rebuild narration.wav sample for sample. And a recogniser "word" at probability under 0.1 in a word's tail ("will. Well,") is not speech: check it with the clip-edge transcripts, never add it.
20. Two render processes writing the same temporary file. Every part gets its own temporary name and a lock; `--force` is for one process only.

## The renderer (built for Mithridates, reusable)

`video/<story>/build/`: `timeline.py` (beats.json evaluated per frame, formulas of the Choreographer's beats_spec), `captions.py` (the one caption style, from captions.json plus the Director's `captions.overrides`), `render.py` (commands below), `test_timeline.py` (formula tests on a hand-made beats file).

```
python build/render.py still <frame> <out.png>          one frame with caption
python build/render.py sheet <out.jpg>                  middle frame of every shot
python build/render.py strip <f0> <f1> <step> <out.jpg>
python build/render.py part <f0> <f1> <out.mp4>         restartable, lockable, several at once
python build/render.py run <n>                          one part per shot, n processes, skips parts already up to date
python build/render.py join <out.mp4>                   concat by copy + narration.wav once + all file checks + .srt + .check.txt
python build/render.py capcheck <video.mp4>             caption arrivals in the file against captions.json and words.json
options: --grey (cards instead of shots) --nocap --force --parts DIR
```
- A part is up to date when its sidecar `.json` says ok and is newer than every input (build/*.py, the Artist kit, beats.json, shotlist.json, captions.json).
- A missing or failing shot draws a grey numbered card; the traceback is logged once.
- Caption words are never moved off their frames to merge a word under 4 frames with the next one (that would make it late); a 3-frame word simply pops while the next arrives.
- No caption word from the end card's first frame.
- `agents/artist/kit/grade.py` is an old Mithridates copy; with the kit first on sys.path, `import grade` picks it up silently. render.py (Emu War on) loads build/grade.py by file path and registers it as `grade` before anything else imports it.
- Musashi (2026-12-05): the timeline carries the reference motion model (agents/REFERENCE_MOTION_RULES.md): a stepped `drawing` channel per actor that swaps, actors held on twos/threes (read on the grid rounded UP, so early never late; `smooth` channels and the camera every frame), `snap` keys (past rest, settle 4-8 f), `pop:o` ease and overlay `popin` (0 -> 1.10 -> 1.0 in 6 f), shake 10-15 px 3-8 f plus a 1-frame `bump`, `follow` for trailing hair. Spec: video/musashi/beats_spec.md section M. Frames outside the shot list are grey gap shots; the end card owns every frame from the CTA's first word (5152). Shot ids may be strings; every build/shots*.py is loaded.
- The widened word gap can push a line over 800 px (Musashi: 'SWORD SCHOOL IN KYOTO' 817 px). Run `python build/captions.py` after any change to the gap or font and re-chunk; never shrink.
- Shot lists change shape between videos (Emu War: camera `zoom_from/zoom_to/about`, overlays as note strings). Check timeline.py's no-beats defaults against the new shot list before the first sheet; `join --range F0 F1` tests a stretch at the final export settings.

## The user's standing rules that bind the Editor

- Voice only; music on request with an approved sample.
- One narrator voice.
- The Unlearn History end card ends every video. It shows the host photo `assets/unlearn_host_suit.jpg` (the approved current photo, confirmed by the coordinator 2026-12-06; `scenelib.end_card` draws it in the gold ring with UNLEARN) in a circle, with the channel name, while the narrator says the call to action (Butterfly Cockroach: "Follow Unlearn for more stories like this."). `assets/unlearn_host_cta.jpg` (blue background, 2026-12-03) is the older photo; do not use it.
- 1080×1920.
- (2026-12-06, relayed for mouse_jar and every later video) Where shots would change 2-3 times in a second, stretch it: pause the voice, show the picture, then the voice continues. No shot under about 0.8 s. The Editor locks a first voice (v1, kept untouched as work/narration_v1.wav), the Director lists pauses ("after word N, add F frames"), and work/apply_pauses.py (video/mouse_jar) inserts room tone into the gap after word N with 10 ms crossfades, never inside a word; where two words run together it cuts at the quietest 10 ms just before the next word and borrows room tone from the nearest silence. Then re-issue narration.wav, words.json, captions.json, timing.md and the build constants; loudness stays -14 LUFS (silence is under the gate, measure anyway). Word ends (t1) must be real (work/fix_ends.py) before pauses are placed. (Crab Pulls v2, 2026-12-09: video/crab_pulls/work/apply_pauses.py puts each insert on a frame boundary, at the requested frame when the 60 ms there is room tone under -85 dB, else the nearest frame that is; this makes the v1-to-v2 frame map exact. A requested frame can sit in the previous word's decay tail (-76 dB, "goes." P3 moved 5 frames later): never insert tone into a tail. A breath before the next word stays after the insert. Check that v2 equals v1 sample for sample outside the inserts.)
- Work in approval stages; send files, since the user is often on a phone.
- Check a render while it runs and before sending.
- With every video: a YouTube title line under 90 characters with hashtags, an Instagram caption, and a cover image (the Writer and Artist make them; the Editor confirms they carry the same version).

## Known gaps

- The reference font is not identified. The nearest free face needs a download, which needs the user's OK. Letter spacing must be matched against a reference frame.
- The reference cuts land a frame or two after the word; research derives "a frame or two before". Neither is tested on our own videos. We copy the reference for cuts.
- No tested loudness figure exists for Instagram or TikTok.
- The reference has continuous music and effects. Ours has none by the user's rule; the videos will sound barer than the reference until the user decides otherwise.
- The end card costs watch time compared with the reference, which has none.

## User approval (2026-12-04): colour grade in the render
Every final render runs the colour grade (build/grade.py) on the picture before the caption pass; never export with --nograde. Check the graded file's black point (~3-4) and mid grey (~105) on a sample of frames.

- Emu War (2026-12-04): caption word gap was measureText(' ')*0.9 only; the thick outline closed it (WEREVETERANS). Gap is now space*0.9 + 12*k. Check a full-size crop of a 2-line caption before any render.
