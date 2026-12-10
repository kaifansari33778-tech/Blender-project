# 03 - Sound for narrated Shorts, and export / delivery

Research file for the Editor. Scope: one narrator recorded on ordinary equipment and delivered as an mp3, vertical 1080x1920 60 fps animated history Shorts of 70 to 95 seconds, assembled with Python and ffmpeg, for YouTube Shorts, Instagram Reels and TikTok.

House rule that sits above everything here: **the default sound track is VOICE ONLY.** Sound effects and music are added only when the owner asks, and music only after an approved sample. Sections H and I are there so the Editor can advise and do it properly when asked.

How to read the tags at the end of each rule:

- **(official/platform)** - a platform help page, a platform spec, or the ffmpeg documentation shipped with the installed build.
- **(standard)** - EBU R 128, ITU-R BS.1770, ATSC, AES, or a published research paper.
- **(named engineer)** - a claim by a named working engineer or researcher; the name is given.
- **(common practice)** - repeated across production guides, vendor blogs or forums; not a standard.
- **(my own derivation)** - worked out by me from the sources. Where it says **tested**, I ran it on this machine with ffmpeg 9.0.2 (gyan.dev full build) on Windows 11.

Every ffmpeg option named in this file was checked against `ffmpeg -h filter=...`, `ffmpeg -h encoder=...` or the documentation that ships with the installed build. Numbers come from the sources listed at the end; where sources disagree the disagreement is stated, and all disagreements are collected in section N.

---

## A. Source audio and working method

1. Keep the owner's original mp3 untouched in the project folder and never overwrite it. Every later step must be repeatable from the original. (common practice)
2. Decode the mp3 once to an uncompressed WAV and do all processing on WAV. Re-encoding one lossy format to another always loses quality and can never give it back. (standard: Hydrogenaudio knowledge base)
3. Encode to AAC exactly once, at the final mux. Each extra lossy generation between the owner's mp3 and the platform's own re-encode costs audible quality. (my own derivation, from rule 2)
4. If the owner can export WAV or a higher-bitrate file from the recording app, ask for that instead of mp3. Hydrogenaudio puts transparent mp3 at about 192 kbps and transparent AAC at about 150 to 170 kbps; a 128 kbps mp3 is already below that before the platform compresses it again. (standard: Hydrogenaudio knowledge base)
5. Work at 48 kHz from the first step to the last. YouTube's upload spec asks for 48 kHz and Instagram's spec caps the sample rate at 48 kHz. (official/platform)
6. Resample once, at the start of the chain (`aresample=48000`), not several times. A phone mp3 is usually 44.1 kHz and every conversion is one more processing pass. (named engineer: Allan Tepper, ProVideo Coalition, argues for 48 kHz end to end)
7. Take all word timings for captions and animation from the **final processed WAV**, not from the raw mp3. Processing can shift the audio: in my test `afftdn` moved the voice 25 ms late and `alimiter` 5 ms late. (my own derivation, tested)
8. An mp3 carries encoder delay at its start; ffprobe reported `start_time=0.025057` on a 44.1 kHz LAME file, which is 1105 samples. ffmpeg removes it on decode, so decode with ffmpeg and time from the result rather than trusting another tool's view of the mp3. (my own derivation, tested; background from Hydrogenaudio forum)
9. Listen to the whole raw recording once on headphones before touching anything, and write down what is actually wrong. Processing chosen from a list instead of from listening is how voices get ruined. (common practice)
10. Use as little processing as the recording needs. A forum engineer's reply to a podcaster with a six-stage chain was that it is "a lot of processing" and that most professionals use only compression and/or limiting, with EQ kept for fixing a real problem. (named engineer: DVDdoug, Audacity forum)
11. After each stage, compare processed against unprocessed at the same loudness. Louder always sounds "better", so an unmatched comparison lies. (common practice: Sound On Sound advises repeated bypass checks)
12. The cheapest fix is at the microphone: 3 to 6 inches from the mouth, a pop filter 1 to 2 inches in front of the mic, and speaking slightly across it rather than straight into it. Tell the owner this once rather than repairing plosives in every video. (named engineer: Jeff Towne, Transom)
13. Ask the owner to leave a few seconds of silence in the room at the start of each recording. A noise-only stretch is what a noise reducer learns from; iZotope suggests about 30 seconds, and even 2 to 3 seconds is far better than none. (common practice: iZotope; the 2 to 3 second floor is my own derivation)
14. If the recording is clipped (flat-topped peaks, crackly or fuzzy sound), ask for a re-record. Clipped audio cannot be properly repaired, and recording peaks should sit between about -12 and -6 dBFS. (common practice: Adorama)
15. Write the exact filter chain and measured loudness of every video into the build log. The next video with the same microphone can start from the same settings. (my own derivation)

## B. The voice clean-up chain: order

16. Default order: trim, repair (clicks, plosives), noise reduction, high-pass, corrective EQ cuts, de-ess, compression, optional small EQ boosts, limiter, loudness normalisation, convert to stereo, encode. Each stage hands the next a cleaner signal. (common practice; synthesis of Sound On Sound, iZotope, Splice)
17. Do repairs before noise reduction. iZotope says click removal should run first so later modules work more cleanly, and its voice clean-up order is plosives, then mouth noises, then background noise. (common practice: iZotope)
18. Do noise reduction before compression. A compressor raises quiet passages, which raises the noise with them, and then the noise reducer has to work harder and does more damage. (common practice)
19. Put the high-pass filter and the EQ cuts before the compressor. Otherwise the compressor reacts to rumble and mud that you are about to remove anyway. (common practice: Descript; Sound On Sound)
20. De-esser placement is disputed: Sound On Sound and Splice put it before compression, iZotope puts it after. Default to before, and check that the compressor's make-up gain has not brought the "s" sounds back. (named engineer: Trebor, Audacity forum, on make-up gain undoing de-essing)
21. Put any EQ boosts after the compressor, or keep them small. A boost before the compressor is partly flattened by it, and a treble boost after the de-esser undoes the de-essing. (common practice: Splice)
22. The limiter goes last in the tone chain and loudness normalisation goes after it. Normalising can push peaks toward clipping, so peaks must already be under control. (named engineer: DVDdoug, Audacity forum)
23. Do all loudness processing before encoding to AAC. Apple's spec states that compression does not usually change loudness but can clip the signal. (official/platform: Apple Podcasts audio requirements)

## C. The voice clean-up chain: each stage

### Trimming

24. Trim the dead air before the first word and after the last word, but leave about 50 to 100 ms of room sound before the first word. A voice that starts at sample zero sounds chopped. (my own derivation)
25. Put a 5 to 20 ms fade at every cut point in the audio. A cut that lands on a non-zero sample makes a click, and a short fade removes it without being heard. (common practice: Transom's Jeff Towne crossfades every edit edge; the 5 to 20 ms figure is my own derivation)
26. Never cut a pause to digital silence. Fill or keep room tone, because a gap that drops to nothing between words is noticed on earbuds. (common practice: Such A Voice advises replacing a removed breath with the same length of room tone)

### Noise reduction

27. Reduce noise only as far as needed for the quiet gaps to stop distracting. iZotope's advice for hiss is to remove just enough, because some noise is part of a natural recording. (common practice: iZotope)
28. Start around 10 to 12 dB of reduction and go higher only if the noise is still plainly audible. ffmpeg's `afftdn` defaults to 12 dB and its own examples use 10 dB. (official/platform: ffmpeg docs; the "start here" advice is my own derivation)
29. Listen for the artefacts of too much reduction: a watery or chirping shimmer on held vowels, "s" sounds going soft, word endings fading. iZotope calls this musical noise and blames aggressive settings. (common practice: iZotope)
30. Audition what is being removed. With `afftdn` set `om=n` to hear only the removed noise; if you can make out words in it, the reduction is taking voice. (official/platform: ffmpeg docs for the option; method from iZotope)
31. Set `afftdn`'s noise floor (`nf`, range -80 to -20 dB, default -50) near the recording's real noise level, or turn on tracking with `tn=1`. A floor set too high treats quiet speech as noise. (official/platform: ffmpeg docs)
32. `afftdn` can learn the noise from a silent stretch using `sample_noise` start and stop commands; the documented example samples the first 0.4 s. Use it when the recording begins with clean room noise. (official/platform: ffmpeg docs)
33. `afftdn` delays the audio: in my test by 1200 samples at 48 kHz, which is 25 ms or 1.5 frames at 60 fps. Remove it with `atrim=start_sample=1200,asetpts=PTS-STARTPTS` straight after the filter, or simply time everything from the processed file. (my own derivation, tested)
34. `anlmdn` (non-local means) delayed the audio by 384 samples (8 ms) in my test and crashed on one synthetic input. Prefer `afftdn` on this build. (my own derivation, tested)
35. `arnndn` (neural speech denoiser) needs an external model file through its `model` option and the installed build ships none. Do not download model files without the owner's say-so. (official/platform: ffmpeg docs)
36. Do not stack several noise tools one after another. Each one removes a little voice, and the damage adds up before the noise is gone. (common practice)
37. As a yardstick for "quiet enough", the audiobook platform ACX requires a noise floor no higher than -60 dB RMS. A phone recording rarely reaches that, so aim to get close without artefacts rather than to hit it. (official/platform: ACX figure, seen in search summaries only; the page itself did not load)

### High-pass filter

38. High-pass the voice at about 80 Hz for a low voice and about 100 Hz for a higher voice. Nothing useful in speech sits below that, and rumble and handling noise do. (common practice: Tuts+ voice EQ guide; Music Guy Mixing)
39. For a recording made outdoors or with heavy handling noise, move the high-pass up to 120 to 150 Hz. (common practice: Tuts+)
40. ffmpeg's `highpass` is at most 2 poles, which is 12 dB per octave. For the steeper 24 dB per octave slope that mixing guides use, chain two `highpass` filters at the same frequency. (official/platform: ffmpeg docs; chaining is my own derivation)
41. If the result sounds thin, lower the cut-off; if a thump remains, raise it. The starting number is only a starting number. (named engineer: Jeff Towne, Transom)
42. Do not high-pass above about 150 Hz for a normal recording. Male voice fundamentals sit around 80 to 180 Hz and female around 160 to 260 Hz, so a higher filter removes the body of the voice. (common practice: Tuts+ for the ranges; the limit is my own derivation)

### EQ

43. Cut before you boost, and keep any single move within 3 to 5 dB. A voice that needs more than that has a recording problem EQ cannot fix. (common practice: Tuts+)
44. Boomy or thick: a broad cut of 2 to 4 dB somewhere in 100 to 300 Hz. This is also where small-room resonances sit in home recordings. (common practice: Tuts+)
45. Muddy: cut around 300 to 400 Hz. (common practice: Tuts+)
46. Boxy, "recorded in a cupboard": a narrow cut around 400 to 600 Hz. (common practice: Tuts+; Music Guy Mixing names 500 Hz)
47. Nasal: a cut around 1 to 2 kHz; hollow: a small boost there. Moves in this band flip quickly from one fault to the other, so go gently. (common practice: Music Guy Mixing)
48. Dull or unclear: a gentle wide boost somewhere in 2 to 6 kHz. This is the band that makes words readable, and it also raises "s" sounds, so check sibilance afterwards. (common practice: Tuts+; Sound On Sound gives 2 to 7 kHz for presence)
49. Harsh or sizzling: cut in 3 to 5 kHz, or use the de-esser, instead of boosting anything. (common practice: Tuts+)
50. "Air": a shelf from about 10 kHz up, used sparingly. On an mp3 source there is often nothing real up there to raise, only codec noise. (common practice: Sound On Sound for the shelf; the mp3 warning is my own derivation)
51. Use wide, gentle bands for tone and narrow bands only for a specific resonance. To find a resonance, boost a narrow band, sweep until the fault jumps out, then turn the boost into a cut. (common practice: Sound On Sound)
52. EQ cannot add what the microphone did not record. A phone mic with no low end will not gain warmth from a bass boost, only noise. (common practice: Tuts+)

### De-essing

53. Sibilance usually sits around 5 to 8 kHz; guides place male voices lower (3 to 6 kHz, Sound On Sound says about 6 kHz) and female voices higher (5 to 8 kHz, about 7 kHz). Find it by ear for this narrator once and keep the setting. (common practice: Splice; Sound On Sound; Apple's Logic guide for the male/female ranges, seen in a search summary)
54. A normal amount of de-essing is 3 to 4 dB of reduction on the "s" sounds; very sharp ones may need up to about 10 dB. (common practice: Splice)
55. Too much de-essing sounds like a lisp and makes the whole voice dark. If you hear either, back off. (common practice: Splice)
56. ffmpeg's `deesser` has no frequency in hertz: `i` is trigger intensity (0 to 1, default 0), `m` is the amount of treble ducking (default 0.5), `f` is how much original frequency content to keep (default 0.5). With the default `i=0` it does almost nothing, so set `i`. (official/platform: ffmpeg docs)
57. Set `deesser` to `s=e` to hear only what it removes. You should hear "s" and "sh", not vowels. (official/platform: ffmpeg docs)
58. Sibilance that is fierce throughout is best fixed at the recording (mic slightly off-axis), not with heavy de-essing. (common practice: Sound On Sound)

### Compression

59. A gentle starting point for narration is a 2:1 to 3:1 ratio with 3 to 6 dB of gain reduction on the loud words. (common practice: Descript uses 2:1 as its example; the 3 to 6 dB figure appears in several vocal-chain guides)
60. A firmer documented setting is 4:1 with a soft knee, threshold around -20 dB, a fast attack, about 250 ms release, and no more than about 6 dB of gain reduction. (common practice: Sound On Sound)
61. Keep gain reduction on the main voice inside roughly 3 to 7 dB. Beyond that the voice sounds squashed and unnatural. (common practice: iZotope)
62. A very fast attack catches every peak but can make an abrupt, unnatural dip at the start of words. Start around 10 ms and shorten only if peaks escape. (common practice: Descript for the warning; the 10 ms start is my own derivation)
63. Too short a release makes the room noise and breaths surge up between words (pumping). If you hear the background breathe, lengthen the release. (common practice)
64. If one compressor has to work hard, use two gentle ones: the first levels (about 4:1), the second catches only peaks (about 8:1, high threshold). (common practice: Sound On Sound)
65. In ffmpeg's `acompressor`, threshold can be written in dB (`threshold=-20dB`), ratio runs 1 to 20, attack 0.01 to 2000 ms (default 20), release 0.01 to 9000 ms (default 250), and `makeup` is a linear factor from 1 to 64, not dB. (official/platform: ffmpeg docs and `ffmpeg -h filter=acompressor`)
66. Leave make-up gain at 1 and let the loudness stage set the final level. Two stages both setting level fight each other. (my own derivation)
67. Compression raises breaths, mouth noise and room sound along with quiet words. If they become distracting after compression, reduce the compression before reaching for more clean-up. (common practice)

### Limiting

68. Put a limiter after the compressor to catch the few peaks that escape, taking off only a dB or two. A limiter doing constant work is covering for a mix problem. (common practice)
69. In ffmpeg's `alimiter`, set `level=false`. Its default auto-levels the output back up to 0 dB, which defeats the ceiling you just set. (official/platform: ffmpeg docs)
70. Set `latency=true` on `alimiter`. Without it the limiter's look-ahead delays the audio by the attack time, 5 ms by default. (official/platform: ffmpeg docs; delay confirmed in my test)
71. `alimiter` limits sample peaks, not true peaks. The ffmpeg docs recommend upsampling 2x or 4x before it, and the final true-peak ceiling should be enforced by `loudnorm` and then measured with `ebur128=peak=true`. (official/platform: ffmpeg docs)
72. For reference, Spotify's own playback limiter uses a 5 ms attack and 100 ms decay. ffmpeg's `alimiter` defaults are 5 ms attack and 50 ms release. (official/platform: Spotify; ffmpeg docs)

### De-click and mouth noise

73. Remove only the clicks you can hear at normal volume, and start with the lightest setting. Blanket click removal over a whole recording damages consonants. (common practice: The Podcast Host and iZotope, seen in search summaries)
74. ffmpeg's `adeclick` exists (window 55 ms, threshold 2 by default) and shifted the audio by only 11 samples in my test. Treat it as a last resort and compare before and after on "t", "k" and "p" sounds. (official/platform: ffmpeg docs; shift measured by me)
75. Lip clicks cluster high, around 11 kHz. A narrow cut that only acts when a click occurs is better than a permanent treble cut, which removes the voice's air. (common practice: Music Guy Mixing)

### Plosives

76. Fix a plosive ("p", "b" thump) by high-passing only that fraction of a second at about 100 Hz, with a tiny crossfade at each edge. A high-pass on the whole file at that setting thins the entire voice. (named engineer: Jeff Towne, Transom)
77. Plosive energy sits low: bursts are visible below 100 Hz and guides place the thump around 120 to 150 Hz. (common practice: iZotope; Music Guy Mixing)
78. In Python, find plosives as short bursts of energy below about 150 Hz that are far above the average for that band, and apply the local high-pass there. This is the code version of Towne's manual fix. (my own derivation)

### What not to do to a voice

79. Do not add reverb or echo to narration for short-form. Reverb reduces clarity, and clarity is the whole job on a phone speaker. (common practice: iZotope on reverb reducing intelligibility)
80. Do not normalise by peak. Peak normalisation leaves large loudness differences between files, which is exactly why loudness measurement was introduced. (standard: EBU R 128)
81. Do not "fix" a noisy recording with a noise gate alone. A gate opening and closing makes the background pump in and out around every word. (common practice: iZotope lists gating surges as an artefact)
82. Do not use `dynaudnorm` or `speechnorm` as the final loudness step. They change gain continuously through the file, so the result has no single predictable loudness and quiet noise gets pulled up. (my own derivation, from the ffmpeg docs' description of the filters)
83. Do not boost bass to add "warmth" for phone viewers. Phone speakers cannot play it, and it eats headroom that the loudness stage then has to limit away. (common practice: Sound On Sound; Sonarworks)
84. Do not rely on the limiter to fix a mix. If the limiter is always working, lower what feeds it. (common practice: Overseer OS)
85. Do not pitch-shift or heavily speed up the narrator. It stops sounding like the same person, and the channel is built on one voice. (my own derivation)

### Phone recordings and mp3 sources

86. Expect four faults from a phone recording: room echo, hiss, plosives and thin low end. Treat hiss and plosives; do not try to rebuild low end or remove heavy echo with ffmpeg filters. (my own derivation)
87. Room echo is the hardest fault to remove and aggressive denoising makes reverb tails wobble. If a recording is echoey, ask for a re-record closer to the mic in a soft room (cupboard of clothes, duvet) rather than process it. (common practice: iZotope on reverb and denoising)
88. An mp3's top end above about 16 kHz is often already cut by the encoder. Do not boost there, and do not add a low-pass either; there is nothing to gain from either move. (my own derivation)
89. If the mp3 is stereo with the same voice on both sides, mix it to mono before processing. One channel is easier to process and removes left-right differences from a phone's two mics. (my own derivation)
90. If the phone recording comes as m4a/AAC or opus instead of mp3, the same rules apply: decode once to 48 kHz WAV and work there. (my own derivation)

## D. Loudness: what the numbers mean

91. LUFS and LKFS are the same unit under two names: loudness relative to digital full scale, measured as ITU-R BS.1770 defines. One LU equals one dB of level change. (standard: EBU R 128)
92. The measurement applies K-weighting, a filter curve that models how loud sounds are perceived, before averaging. That is why two files with equal peaks can measure very differently. (standard: ITU-R BS.1770 as described by Auphonic)
93. Integrated loudness (I) is the average over the whole programme and is the number platforms normalise to. Aim the finished file at it, not individual moments. (standard: EBU R 128)
94. Integrated loudness is gated: everything below -70 LUFS is ignored, and then everything more than 10 LU below the running average is ignored. Pauses and silence therefore do not drag the reading down. (standard: EBU R 128 / BS.1770)
95. Momentary loudness (M) uses a 400 ms window and short-term (S) a 3 second window; neither is gated. Use short-term to find a sentence that is much louder or quieter than the rest. (standard: EBU Tech 3341 as summarised in the EBU R 128 article)
96. Loudness range (LRA) describes how much the loudness varies across the programme, in LU. EBU R 128 itself says not to rely on LRA for programmes shorter than one minute because there are too few data points, so treat it as a rough indicator on a 70 to 95 second Short. (standard: EBU R 128, footnote 2)
97. For steady narration expect a small LRA. A sample of podcasts and radio measured by Auphonic averaged 6 LU and ranged from about 3 to 12.5 LU. (named engineer: Auphonic's published measurements)
98. True peak (dBTP) is the peak of the reconstructed waveform between samples, found by oversampling. It can be higher than the highest sample, which is why a file whose samples never reach 0 dBFS can still clip on playback. (standard: EBU R 128; iZotope explains the 4x oversampling)
99. EBU R 128 sets broadcast loudness at -23 LUFS, with a tolerance of +/-0.5 LU (+/-1 LU for live) and a maximum true peak of -1 dBTP. This is a television standard, not a target for phones. (standard: EBU R 128)
100. The EBU's streaming supplement says that for phone-type playback with limited gain and noisy surroundings, content may be distributed in the range -20 to -16 LUFS. So even the broadcast body accepts that phones need louder files than television. (standard: EBU R 128 s2)
101. Auphonic's listening tests found -23 LUFS too quiet for speech on mobile devices and settled on -16 LUFS; Thomas Lund also puts mobile audio at about -16 LUFS. (named engineer: Auphonic; Thomas Lund as cited by Auphonic)
102. Apple Podcasts asks for about -16 LKFS with a +/-1 dB tolerance and true peaks no higher than -1 dBFS. This is the main "speech" reference number. (official/platform: Apple)
103. The true-peak ceiling exists because lossy encoding changes the waveform and can push peaks higher than they were. EBU R 128 notes that the permitted peak may need to be lower for data-reduced distribution. (standard: EBU R 128)
104. Spotify asks for true peaks below -1 dBTP, and below -2 dBTP when the master is louder than -14 LUFS, because louder tracks distort more easily when transcoded. (official/platform: Spotify)
105. A mono file and a two-channel file with the same voice in both channels do not measure the same. In my test a mono file measured -14.0 LUFS, and the same audio copied at full level into both channels measured -11.0 LUFS. (my own derivation, tested; Podnews gives the same 3 LU gap as "-19 mono equals -16 stereo")
106. ffmpeg's `-ac 2` on a mono file lowers each channel by 3 dB, so the LUFS reading stays the same and peaks drop 3 dB. A `pan=stereo|c0=c0|c1=c0` copy keeps full level in each channel and reads 3 LU louder. Know which one you used. (my own derivation, tested)
107. Because of rules 105 and 106, always normalise and measure the final two-channel file, not the mono working file. That is the file the platform measures. (my own derivation)

## E. Loudness: what the platforms do, and the target

### Table 1 - loudness behaviour and upload specs side by side

| | YouTube Shorts | Instagram Reels | TikTok | Spotify (reference only) |
|---|---|---|---|---|
| Playback loudness reference | about -14 LUFS (measured by engineers; YouTube publishes no number) | no published number; guides say about -14 LUFS; one meter author says it does not normalise | no published number; sources conflict (about -14, or not normalised at all) | -14 LUFS, official |
| Turns loud uploads down? | yes | disputed | disputed | yes |
| Turns quiet uploads up? | **no** | unknown; one guide says yes, without evidence | unknown | yes, but keeps 1 dB of peak headroom |
| Where to check | Stats for nerds, "content loudness" | no tool | no tool | not applicable |
| Other loudness processing | "Stable volume" on by default in the mobile app | not documented | not documented | limiter only in "Loud" mode (-11 LUFS) |
| True-peak advice | -1 dBTP (practice) | -1 dBTP (practice) | -1 dBTP (practice) | -1 dBTP; -2 dBTP if louder than -14 LUFS (official) |
| Container | MP4, moov atom at front, no edit lists | MOV or MP4, moov atom at front, no edit lists | MP4 or MOV | n/a |
| Video codec | H.264 High profile, progressive, CABAC, 2 consecutive B-frames, closed GOP of half the frame rate, 4:2:0 | H.264 or HEVC, progressive, closed GOP, 4:2:0 | H.264 recommended by guides | n/a |
| Frame rate | upload at the rate made; 24 to 60 listed | 23 to 60 fps | 23 to 60 fps (posting API) | n/a |
| Resolution | vertical or square counts as a Short; 1080x1920 standard | max 1920 px horizontal; 9:16 recommended | 1080x1920 recommended; 540x960 minimum for 9:16 | n/a |
| Video bitrate | 8 Mbps at 1080p30, 12 Mbps at 1080p60 recommended; no limit required | VBR, 25 Mbps maximum | no official figure; 516 kbps minimum (ads) | n/a |
| Audio | AAC-LC, 48 kHz, stereo 384 kbps (mono 128 kbps) | AAC, 48 kHz max, 1 or 2 channels, 128 kbps | AAC (guides) | n/a |
| Colour | BT.709 primaries, transfer and matrix; full range is converted to limited | not documented | not documented | n/a |
| Length | Short = up to 3 minutes | 3 seconds to 15 minutes (API spec) | 3 s to 10 min (API); longer on upload | n/a |
| File size | 256 GB or 12 hours | 300 MB maximum (API spec) | about 72 MB Android app, 287 MB iOS app, 500 MB to 1 GB web (third-party guides, they disagree) | n/a |
| Music risk | a Short over 1 minute with any active copyright claim is blocked worldwide | muted or restricted on a rights match | business accounts limited to the Commercial Music Library | n/a |

Sources for the table: YouTube Help (recommended upload encoding settings; Shorts up to three minutes; upload limits; stable volume), Meta's Instagram Graph API media reference, TikTok Ads help, Spotify for Artists, and for the unpublished loudness behaviour Ian Shepherd (Production Advice), MeterPlugs, Youlean, Fora Soft, TrackGleam. Rows marked practice, guides or third-party are not official.

108. YouTube turns loud videos down to its reference level and does not turn quiet videos up. A video uploaded at -20 LUFS plays at -20 and sounds weaker than the video before and after it. (named engineer: Ian Shepherd, Production Advice; MeterPlugs)
109. YouTube's reference has been about -14 LUFS since September 2019. YouTube does not publish this number; it comes from engineers' measurements. (named engineer: MeterPlugs / Ian Shepherd)
110. To check a published video on YouTube, right-click it on desktop, open "Stats for nerds" and read "content loudness". A positive number is how many dB YouTube is turning you down; a negative number means you are quieter than the reference and are left alone. (named engineer: Ian Shepherd)
111. Aim for a content-loudness reading between about 0 and +1 dB. Large positive values waste dynamics; negative values mean you are quieter than your neighbours in the feed. (my own derivation, from Shepherd's "avoid large positive or negative values")
112. YouTube's mobile app has "Stable volume" on by default, which keeps adjusting level between quiet and loud parts. A voice with already even loudness gives it nothing to do, which is one more reason to compress gently and evenly. (official/platform: YouTube Help for the feature; the consequence is my own derivation)
113. Instagram and TikTok publish no loudness target. Treat every figure you read for them as an estimate. (common practice; stated plainly by Fora Soft and The Post Flow)
114. Sources disagree on what Instagram and TikTok do: Youlean's author says Instagram and Facebook do not normalise; Fora Soft says the level is adaptive and roughly -14; TrackGleam says Reels normalise to about -14 and TikTok's feed did not normalise at all as of July 2026. None shows a controlled test. (common practice, conflicting)
115. Target for every video: **-14 LUFS integrated, true peak no higher than -1.5 dBTP**, measured on the final stereo AAC inside the MP4. (my own derivation, from rules 100 to 114)
116. Why -14 and not -16: YouTube never turns quiet content up, so a -16 file is 2 dB quieter than neighbours for its whole life, while a -14 file is turned down by nothing. On platforms that may not normalise at all, -14 also holds its own. (my own derivation)
117. Why not -12 or louder: on YouTube it is simply turned back down, and getting a single voice that loud needs heavy limiting that can be heard. Fora Soft calls anything from -10 to -12 on social a deliberate creative choice, not a need. (common practice: Fora Soft; reasoning my own)
118. Why -1.5 dBTP: -1 is the standard floor, Spotify asks for -2 on loud masters, and every platform re-encodes our AAC to a low bitrate (Instagram's spec is 128 kbps), which is when peaks overshoot. -1.5 sits between the two published ceilings. (my own derivation)
119. A tolerance of +/-0.5 LU on the final measurement is tight enough. EBU allows +/-0.5 LU for produced programmes and Apple allows +/-1 dB. (standard: EBU R 128; official/platform: Apple)
120. Re-measure after encoding. Encoding can move both loudness and peaks, and only the encoded file's numbers count. (common practice: Fora Soft; Apple's spec gives the reason)
121. Deliver two identical channels (stereo), not a single mono channel. YouTube's upload spec lists stereo, Apple rejects single-channel WAV and asks for two identical channels, and it removes any doubt about how a platform measures mono. (official/platform: YouTube, Apple; the conclusion is my own derivation)
122. Phone speakers are effectively mono and one measured phone (iPhone 7 Plus) fell away quickly below about 600 Hz and above about 9 kHz, with a usable band of roughly 500 Hz to 10 kHz. Everything that carries the story must live inside that band. (common practice: Sonarworks measurement)
123. The 1 to 4 kHz region carries consonants and is what makes speech understood on small speakers. If a choice must be made, protect clarity there over warmth below 300 Hz. (common practice: Sound On Sound)
124. To hear roughly what a phone will play, listen to the mix summed to mono through a band-pass of about 400 Hz to 6 kHz. If a word is lost there, it is lost on a phone. (common practice: Sonarworks' small-speaker check)
125. Heavy limiting makes a mix sound smaller on phones, not bigger; perceived punch on small speakers comes from clear transients and balance. (common practice: Sound On Sound)

## F. ffmpeg audio in practice

126. Use two-pass `loudnorm` for files. Pass one measures and prints the numbers; pass two is given those numbers and can then apply one fixed gain to the whole file. (named engineer: Kyle Swanson, author of loudnorm; ffmpeg docs)
127. `loudnorm` options and ranges: `I` -70 to -5 (default -24), `LRA` 1 to 50 (default 7), `TP` -9 to 0 (default -2). The defaults are broadcast-style, so always set `I` and `TP` yourself. (official/platform: ffmpeg docs)
128. Pass one: add `print_format=json` and send output to `-f null -`. Read `input_i`, `input_tp`, `input_lra`, `input_thresh` and `target_offset` from the JSON block that ffmpeg prints on stderr. (named engineer: Kyle Swanson)
129. Pass two: feed them back as `measured_I`, `measured_TP`, `measured_LRA`, `measured_thresh` and `offset`, with `linear=true`. (official/platform: ffmpeg docs)
130. Linear mode (one fixed gain, no pumping) only happens when all four measured values are given, the target LRA is not lower than the source LRA, and the gain needed does not push the true peak past `TP`. Otherwise `loudnorm` silently falls back to dynamic mode. (official/platform: ffmpeg docs)
131. Check `normalization_type` in the **second** pass output and insist on `linear`. In my test pass one printed "dynamic" (it had no measurements yet) and pass two printed "linear", so only the second reading means anything. (my own derivation, tested)
132. If pass two reports dynamic because of peaks, the voice needs more peak control before `loudnorm` (rules 59 to 71), not a louder target. Limiting first gives `loudnorm` the headroom to stay linear. (my own derivation, from the fallback conditions in the docs)
133. Set `LRA=11` or higher in both passes for narration. The default of 7 can be lower than the source's LRA, which forces dynamic mode. (official/platform: ffmpeg docs state the condition; ffmpeg-normalize documents the same fallback and offers "keep loudness range target" to avoid it)
134. In dynamic mode `loudnorm` upsamples to 192 kHz internally and the output stays at 192 kHz unless you say otherwise. Always follow it with `aresample=48000` or `-ar 48000`. (official/platform: ffmpeg docs; Kyle Swanson)
135. `loudnorm` did not shift the audio in time in my test, in either mode. (my own derivation, tested)
136. Measure any file with `ebur128=peak=true`. The summary at the end gives integrated loudness (I), loudness range (LRA) and true peak; during the run it logs momentary (M) and short-term (S) ten times a second. (official/platform: ffmpeg docs)
137. Add `framelog=quiet` to `ebur128` when you only want the final summary. Otherwise it prints ten lines per second of audio. (official/platform: ffmpeg docs for the option; tested)
138. `volumedetect` reports only mean and maximum sample level in dB. It is a quick clipping check, not a loudness measurement. (official/platform: ffmpeg docs)
139. `equalizer` takes a centre frequency `f`, a width type `t` (use `q`), a width `w` and a gain `g` in dB. One `equalizer` per band; chain several with commas. (official/platform: ffmpeg docs)
140. `lowpass` is rarely needed on a voice. Use it only to remove a known high whine, and never below about 10 kHz. (my own derivation)
141. `silencedetect` reports silences without changing the audio. Its defaults are a -60 dB noise tolerance and a 2 second minimum, both useless for narration; use about `noise=-35dB` to `-40dB` and `d=0.25`. (official/platform: ffmpeg docs for defaults; the narration values are my own derivation, tested on a noisy sample)
142. Set the silence threshold about 10 dB above the recording's noise floor. A threshold below the noise floor finds no pauses at all in a phone recording. (my own derivation)
143. `silenceremove` shortens pauses in one pass: `stop_periods=-1` makes it act on every pause, `stop_duration` is how long a silence must be before it is cut, `stop_silence` is how much silence to keep. (official/platform: ffmpeg docs)
144. Prefer measuring with `silencedetect` and cutting in Python over blind `silenceremove`. You then choose a pause length per pause (sentence end against comma), put a short fade at each join, and know the new timings exactly. (my own derivation)
145. Tighten pauses before measuring word timings, never after. Removing audio moves every later word. (my own derivation)
146. `atempo` changes speed without changing pitch, in the range 0.5 to 100. Above 2 it skips samples instead of blending, so chain instances for big changes. (official/platform: ffmpeg docs)
147. For narration keep `atempo` within about 1.03 to 1.08. It is for trimming a 97 second read to 95, not for making a slow read sound energetic; beyond a few percent the voice starts to sound processed. (my own derivation; listen before using)
148. `afade` takes `t=in` or `t=out`, `st` (start, seconds) and `d` (duration, seconds); the default curve is `tri` (linear). Its default length is 44100 samples, about a second, so always set `d`. (official/platform: ffmpeg docs)
149. `acrossfade` also defaults to 44100 samples. For joining two voice clips set `d=0.01` to `0.03`; for sound effects or music beds use longer. (official/platform: ffmpeg docs for the default; durations are my own derivation)
150. Fade the last 20 to 50 ms of the whole track and the first 5 to 10 ms. A file that ends on a non-zero sample clicks when the Short loops. (my own derivation)
151. Use the native `aac` encoder at a fixed bitrate. If no bitrate is given it uses 128 kbps; the default profile is AAC-LC, the most compatible. (official/platform: ffmpeg docs)
152. `libfdk_aac` is not in the installed build (it is not GPL-compatible, so standard Windows builds leave it out). Do not write commands that depend on it. (my own derivation, checked with `ffmpeg -encoders`)
153. Encode the audio at 256 kbps stereo. YouTube recommends 384 kbps stereo, Instagram says 128 kbps, and at 95 seconds 256 kbps is about 3 MB, a cheap way to give each platform's re-encode a clean source. (my own derivation, from the official figures)
154. Never upload at 128 kbps or below when the source was already an mp3. That would be the third lossy generation before the platform makes the fourth. (my own derivation, from rule 2)
155. Set the channel layout explicitly with `-ac 2` and the rate with `-ar 48000` on the final encode. Do not leave either to ffmpeg's defaults. (my own derivation)
156. Do not join separately encoded AAC pieces. Every AAC stream begins with priming samples and ends with padding, so joins click or drift; mix all audio as WAV and encode once. (my own derivation, from Apple's description of AAC priming and remainder samples)

## G. Pauses, pace and breaths

157. In read speech, pauses fall into two groups: brief ones centred around 100 to 150 ms and medium ones centred around 500 to 600 ms. The median pause for read English in the study was 493 ms. (standard: Campione and Veronis 2002, about 6000 pauses in five languages)
158. Pauses longer than 1 second appeared only in spontaneous speech, and read speech had none over 2 seconds. Any narration pause over a second is dead air unless it was written into the script. (standard: Campione and Veronis 2002)
159. Pauses under 200 ms are hard to tell apart from the closed part of consonants like "p", "t", "k". Never cut a pause below about 120 to 150 ms or you will be cutting into words. (standard: Campione and Veronis for the ambiguity; the floor is my own derivation)
160. Short-form editing guides suggest keeping pauses of 200 to 400 ms and trimming longer ones. That is tighter than natural reading (about 500 ms) but still inside the natural range. (common practice: Syllaby; no evidence offered)
161. Working pause targets: 120 to 200 ms inside a sentence, 250 to 400 ms between sentences, and a deliberate 500 to 800 ms before a reveal or punchline. (my own derivation, from rules 157 to 160)
162. Do not make every pause the same length. Natural pause lengths spread widely (the distribution is log-normal), and identical gaps sound machine-cut. (standard: Campione and Veronis for the distribution; the advice is my own derivation)
163. Leave the pauses that carry meaning: before a turn in the story, after a question, before a number. Tightening is for hesitation, not for drama. (my own derivation)
164. Conversational narration runs at about 130 to 160 words per minute; documentary style about 135 to 150, casual conversational 150 to 165, promotional up to about 170 to 180. (common practice: Syllaby; Speechify gives 150 to 160 for animated video, seen in a search summary)
165. Guides link under 120 wpm with boredom and over 180 wpm with listening fatigue. No study is cited for either figure. (common practice: Syllaby)
166. Measure pace on the finished track as words divided by total minutes including pauses. One published measurement of a 57-word read gave 161 wpm including all silence. (common practice: Typecast)
167. For a 70 to 95 second Short at 150 to 170 wpm the script is about 175 to 270 words. If the owner's read is far outside that, raise it at the script stage, not in the edit. (my own derivation)
168. Narration editors usually leave breaths in and only lower the ones that are loud for no reason; commercial-style editors remove them. Short-form narration sits closer to commercials in pace but must still sound human. (named engineer: Such A Voice editing guide)
169. Default for this channel: keep breaths but lower each one, and remove a breath entirely only where the pause is being tightened anyway. A voice with no breaths at all sounds synthetic. (my own derivation, from rule 168)
170. When a breath is removed, replace it with room tone of the length you want the pause to be. Cutting to silence or closing the gap completely both sound wrong. (named engineer: Such A Voice)
171. A gasp or sharp intake that is part of the performance stays at full level. (named engineer: Such A Voice)
172. Compression makes breaths louder. Decide breath levels after compression, or lower breaths before the compressor and check again after. (my own derivation)

## H. Sound effects (only when the owner asks)

173. The default is no sound effects. Add them only when the owner asks, and then to the specific moments agreed. (house rule)
174. Every effect needs a reason you could write in a table: time, what is on screen, the sound, what it is for. If the "what it is for" cell is empty, cut the effect. (common practice: Overseer OS's spotting table)
175. The standard palette and its jobs: whoosh for something that visibly moves fast; pop for an object or caption appearing; click or tick for a small on-screen action; ding for a correct answer or idea; thud or impact for a hit or a hard reveal; riser for build-up before a reveal; record scratch for an abrupt comic stop; typing for text being written; cash register for money; boing for a comic bounce. (common practice: Uppbeat, Overseer OS)
176. A whoosh belongs only on a movement the viewer can see. Hard cuts and slow dissolves usually need no sound at all. (common practice: Overseer OS)
177. A riser belongs only where the script actually builds to something. A pause before a reveal often works better than a riser. (common practice: Overseer OS; a Shorts sound-design guide seen in a search summary)
178. Rank the moments: no sound for minor points, a small accent for useful ones, one clear impact for a major reveal, and the biggest treatment once, for the central moment. (common practice: Overseer OS)
179. Do not put an effect on every cut, caption or statistic. One guide's example of an exhausting mix is 6 whooshes, 4 impacts and 3 clicks in 20 seconds; fifteen cuts a minute do not need fifteen whooshes. (common practice: Overseer OS)
180. Run the "remove half" test: mute half of the decorative effects and keep whichever version feels cleaner. It is usually the emptier one. (common practice: Overseer OS)
181. Never repeat the identical sample at the identical level several times in one video. Vary the sample, pitch, length or level, or the video sounds templated. (common practice: Overseer OS)
182. The voice comes first: no effect may sit on top of a word that carries the meaning of the sentence. Place effects in the gaps or on unstressed words. (common practice: Overseer OS)
183. Typical absolute levels in mixing guides: dialogue peaking -12 to -6 dBFS, sound effects -15 to -10 dBFS, ambience -30 to -20 dBFS, with loud momentary hits allowed higher. That puts an ordinary effect about 4 to 9 dB under the voice's peaks. (common practice: Adorama; Krotos gives about -20 dB for footsteps and about -10 dB for hits)
184. There is no universal dB figure for effects; judge each by its role against the narration, in the full mix, by ear. Use Table 2 as a starting point only. (common practice: Overseer OS)
185. A very short impact (around 200 ms) can sit closer to the voice level than a long sound, provided it does not cover a key word. Length, not just level, decides how intrusive an effect is. (common practice: Overseer OS)
186. Effects with energy in the speech band, such as bright snares and metallic hits, hide words even at low meter levels. Choose darker or shorter sounds, or cut the effect around 1 to 4 kHz. (common practice: Overseer OS for masking; the band is from Sound On Sound's intelligibility range)
187. Sync: place the start of the sound on the frame where the action happens, or up to one frame later. Viewers notice sound that arrives early far sooner than sound that arrives late. (standard: ATSC IS-191 allows audio 15 ms early but 45 ms late; ITU-R BT.1359 detectability is 45 ms early, 125 ms late)
188. At 60 fps one frame is 16.7 ms. One frame early is already at the ATSC limit of 15 ms, so never place a hit sound early; one or two frames late is inside every published tolerance. (my own derivation, from rule 187)
189. Sync to the loudest instant of the sound, not to the start of the file. A whoosh's peak should land on the moment of passing and an impact's first transient on the contact frame. (my own derivation)
190. A whoosh may start before the movement so that its peak lands on the movement; a riser by definition starts early and ends on the reveal frame. This is anticipation, not a sync error. (common practice: Uppbeat on anticipation sounds)
191. Layer for weight instead of turning one sound up: a low thud for body plus a short bright click for definition reads as one bigger hit. Phone speakers play only the click layer, so every impact needs one. (common practice: Sonarworks on layering a click above low sounds for small speakers)
192. Put a 2 to 10 ms fade on the start and a longer fade on the end of every effect clip so none of them clicks. (common practice: Overseer OS; durations are my own derivation)
193. High-pass effects at 80 to 100 Hz and check them through the phone band-pass of rule 124. An effect that disappears there is doing nothing for most viewers. (my own derivation)
194. Simple effects can be made in code and so carry no licence at all: a whoosh is band-passed noise with a swell and fade, a pop is a short falling sine with a fast decay, a tick is a few milliseconds of filtered noise. The sfxr family of generators builds game sounds the same way, from a waveform (square, saw, sine, noise), an envelope and a pitch slide. (common practice: sfxr/jsfxr documentation, seen in search summaries; the ffmpeg recipes in section M are my own, tested)
195. Freesound sounds carry one of three licences: CC0 (use freely, including commercially; you may not claim authorship), CC BY (credit required) or CC BY-NC (credit required and no commercial use). Use only CC0 or CC BY, and keep a note of each sound's page and licence on the day you download it. (official/platform: Freesound FAQ)
196. A monetised channel is commercial use, so CC BY-NC sounds are out. (my own derivation, from the Freesound FAQ definition)
197. Freesound warns that its sounds used "raw" can trigger YouTube Content ID claims when someone else has registered a track containing the same sound. Processing, layering and keeping the download record are the defence. (official/platform: Freesound FAQ)
198. Pixabay's licence allows free use without credit and allows modification, but forbids selling or redistributing the content on its own. Its summary page does not mention Content ID. (official/platform: Pixabay licence summary)
199. Zapsplat's free tier requires a credit; paying removes that requirement. Read the current licence before using it on a monetised video, because third-party summaries disagree on scope. (official/platform: Zapsplat FAQ, seen in a search summary; the page blocked direct reading)
200. The BBC Sound Effects archive is free only for personal, educational and research use under the RemArc licence. Commercial use, which may include ad-supported publishing, needs a paid licence, so do not use it for the channel. (common practice: CDM article carrying a correction from the BBC; press coverage seen in search summaries agrees)
201. YouTube's own Audio Library offers sound effects and music that YouTube states will not be claimed by Content ID and can be used in monetised videos. Some tracks require a credit in the description. (official/platform: YouTube Help)
202. No source I read gives measured evidence that sound effects raise retention. Guides assert that sound "keeps viewers hooked" and suggest a pattern change every 10 to 15 seconds, without data. Treat it as craft opinion. (common practice, unproven)
203. Sound effects count toward the -14 LUFS measurement. Normalise the full mix, voice plus effects, not the voice alone. (my own derivation)

### Table 2 - sound-effect types and starting levels relative to the voice

"Voice" here means the narration after clean-up, with peaks around -6 dBFS before final normalisation. Levels are peak-to-peak starting points derived from the absolute ranges in rule 183 and the guidance in rules 184 to 186; no source gives these as relative figures, so every row is **my own derivation** and must be finished by ear.

| Effect | Typical job | Start level relative to voice peaks | Length | Notes |
|---|---|---|---|---|
| Whoosh / swish | fast visible movement, slide-in | -10 to -6 dB | 200 to 500 ms | peak lands on the movement; noisy, so keep it out of key words |
| Pop | caption or object appearing | -12 to -8 dB | 30 to 120 ms | the first to become tiresome when repeated |
| Click / tick | small on-screen action, counter | -14 to -10 dB | 5 to 50 ms | very bright; a little is enough |
| Ding / bell | correct, idea, win | -12 to -8 dB | 300 to 800 ms | long ring; fade it under the next words |
| Thud / impact | hit, hard reveal, title | -6 to -3 dB | 150 to 400 ms | short, so it may sit close to the voice; needs a click layer for phones |
| Riser | build-up before a reveal | starts -24, ends about -10 dB | 1 to 3 s | ends on the reveal frame; use at most once or twice |
| Record scratch | abrupt comic stop | -8 to -5 dB | 300 to 600 ms | belongs in a gap in the voice |
| Typing / writing | text being written | -16 to -12 dB | as long as the action | continuous, so it must sit low |
| Cash register | money, price | -10 to -6 dB | 400 to 800 ms | bright and ringing; trim the tail |
| Boing / spring | comic bounce | -10 to -6 dB | 200 to 500 ms | once per video at most |
| Ambience / room | sense of place | -30 to -20 dB | under the whole scene | keep continuous across cuts in the same place |

## I. Music under narration (only when asked, and only after an approved sample)

204. No music unless the owner asks for it, and then send a short sample with the voice for approval before building the full track. (house rule)
205. Under narration, start the music 18 to 24 dB below the voice for documentary and history content; denser explanation wants 22 to 30 dB, sparse emotional storytelling 15 to 20 dB. (common practice: Overseer OS)
206. Work it as loudness, not peaks: music loudness = narration loudness minus the separation. Narration at -14 LUFS with 20 LU of separation puts the bed near -34 LUFS during speech. (common practice: Overseer OS's formula; numbers re-worked for our target)
207. Other guides give smaller gaps: dialogue peaking -12 to -6 dBFS with music at -25 to -18 dBFS is roughly 12 to 13 dB. Start at the larger separation and come up only if the music is truly inaudible on a phone. (common practice: Adorama; the choice is my own derivation)
208. If the bed already sounds right, duck it a further 3 to 6 dB while the voice is speaking and let it come back in longer pauses. (common practice: Overseer OS)
209. Reference ducking defaults from Audacity's Auto Duck: 12 dB of reduction, 0.5 s fade down, 0.5 s fade up, trigger threshold -30 dB, and at least 1 s of pause before the music returns. (official/platform: Audacity manual)
210. Use slow duck fades under voice-over. Fast fades make the music visibly "jump" around every phrase; slower fades suit background music behind narration. (official/platform: Adobe Audition's own guidance)
211. In ffmpeg, ducking is `sidechaincompress` with the music as the main input and a copy of the voice as the side-chain: start around ratio 4, attack 20 ms, release 300 to 500 ms, and set the threshold so the music drops only when the voice is present. (official/platform: ffmpeg docs for the filter and option ranges; the settings are my own derivation, tested to run)
212. At 70 to 95 seconds with few long pauses, a fixed low level with a rise only at the intro and the end card is simpler and steadier than side-chain ducking. (my own derivation)
213. If lowering is not enough, cut a broad dip in the music where speech is understood, about 1 to 4 kHz, rather than turning the whole bed down further. (common practice: Overseer OS and an Adobe forum editor describe the technique; the band is from Sound On Sound)
214. Choose instrumental music with a restrained melody, controlled percussion and steady dynamics. Vocals, bright lead lines, busy snares and big drops all fight a narrator. (common practice: Overseer OS)
215. Choose a tempo that fits the reading pace and cut picture changes on the beat only where it costs the story nothing. No source I read gives a tested tempo rule for narration, so this stays a judgement. (my own derivation)
216. Music adds low end the voice does not have. High-pass the bed around 100 to 150 Hz for phone listening and re-check the true peak, because bass uses headroom fast. (common practice: Sound On Sound on low end and headroom; the cut-off is my own derivation)
217. On YouTube, a Short longer than one minute with any active copyright claim is blocked worldwide and cannot be played or monetised until the claim is resolved. Every video on this channel is over a minute, so one claimed track kills the upload. (official/platform: YouTube Help)
218. Songs from YouTube's in-app Shorts library can usually be used for only up to 90 seconds of a three-minute Short, some for 60 or 30. A baked-in track has no such allowance. (official/platform: YouTube Help)
219. Music from the YouTube Audio Library is stated by YouTube not to be claimed through Content ID. It is the safest source for a baked-in bed on YouTube, though that statement covers YouTube only. (official/platform: YouTube Help)
220. Platform libraries do not travel: Meta's Sound Collection is licensed for Meta's products, and TikTok's Commercial Music Library for TikTok. One file posted to three platforms needs music licensed for all three. (official/platform: TikTok Ads help for the CML; Meta's terms as summarised by a licensing consultancy in a search result)
221. On TikTok, business accounts must use the Commercial Music Library; the general library is not cleared for commercial use. (official/platform: TikTok Ads help)
222. "Royalty-free" is not "claim-free". Keep the licence document and the download date for every track, and prefer libraries that offer channel whitelisting. (common practice: Uppbeat)
223. Normalise the full mix to -14 LUFS after the music is in, then confirm the voice alone is still within about 1 LU of where it was. A bed that is too loud shows up as the voice being pulled down. (my own derivation)

## J. Video export for vertical short-form

224. Export 1080x1920, 9:16. It is the size every platform's guidance centres on, Instagram's spec caps the horizontal size at 1920 px, and one guide reports that TikTok compresses 4K uploads harder than 1080p. (official/platform: Meta; common practice: Kapwing)
225. Export at exactly 60 frames per second (60/1, not 59.94) with a constant frame rate. YouTube's instruction is to upload at the frame rate the content was made at, and the frames here are generated at a true 60. (official/platform: YouTube Help; the 60/1 point is my own derivation)
226. All three platforms accept 60 fps on upload (YouTube lists 60, Instagram's spec is 23 to 60, TikTok's posting API is 23 to 60), but none documents that every viewer is shown 60, and Instagram says playback depends on device and connection. So never let a story-critical image live for a single 60 fps frame; hold it for at least 2. (official/platform for the accepted ranges; Vidova, quoting Instagram's creator blog, for playback; the hold rule is my own derivation)
227. Codec: H.264, High profile, progressive, 4:2:0 chroma, pixel format `yuv420p`, as both YouTube and Instagram specify. Set level 4.2, because 1080-line video at 60 fps is above what level 4.0 allows. (official/platform; level confirmed by my test encode reporting level 42)
228. Use a closed GOP with a keyframe at least every half second: `-g 30` at 60 fps. YouTube asks for a closed GOP of half the frame rate, and Instagram asks for a closed GOP. (official/platform)
229. Use 2 consecutive B-frames (`-bf 2`), as YouTube's spec says. Note that `-tune animation` adds two extra B-frames unless you set the number yourself. (official/platform: YouTube; x264 manual for the tune)
230. Leave x264's scene-cut detection on. Animated Shorts are full of hard cuts, and a keyframe on each cut gives the first frame of every shot full quality; `-g` only sets the longest allowed gap. (my own derivation)
231. Export the upload file at CRF 14 to 16; x264's CRF scale runs 0 to 51, the default is 23, about 18 is visually transparent, and 6 steps roughly halve or double the file size. The platform re-encodes at a far lower bitrate, so this file's job is to be the cleanest possible source, and flat cartoon colour keeps it small even at low CRF. (named engineer: Werner Robitza for the scale; the choice is my own derivation)
232. Cap the peak bitrate with `-maxrate 20M -bufsize 40M`. Instagram's spec allows at most 25 Mbps and 300 MB, and 95 seconds at 25 Mbps would already be about 297 MB. (official/platform: Meta for the limits; named engineer: Werner Robitza for capped CRF and "bufsize about twice maxrate"; the 20M choice is my own derivation)
233. If the file will be posted from the TikTok app on an Android phone, guides report a 72 MB upload limit there (287 MB on iOS, 500 MB or more on the web). At 95 seconds that is about 6 Mbps in total, so upload to TikTok from the web or make a second, smaller encode. (common practice: Kapwing; third-party figures that disagree with each other)
234. Use `-tune animation` for flat-colour cartoon frames. It strengthens the deblocking filter (1:1), lowers psy-rd to 0.4 and aq-strength to 0.6, and doubles reference frames, all of which favour flat areas and clean lines over film grain. (official/platform: x264 manual)
235. Always add `-movflags +faststart`. It moves the index (moov atom) to the front of the file, which YouTube and Instagram both ask for. (official/platform: YouTube, Meta; ffmpeg docs for the flag)
236. Both YouTube and Instagram also say "no edit lists", but ffmpeg writes one by default to hide AAC's priming samples and the B-frame delay. In my tests turning them off (`-use_editlist 0`) left the video starting 33 ms late and the audio 21 ms late, so keep the default and add `negative_cts_offsets` so the video track starts at zero. (my own derivation, tested; see gaps)
237. Tag and convert colour as BT.709, limited ("tv") range. YouTube states BT.709 for primaries, transfer and matrix, assumes BT.709 when tags are missing, and converts full-range uploads to limited range itself. (official/platform: YouTube Help)
238. Washed-out picture (grey blacks, weak colour) or crushed picture (blocked shadows, clipped whites) after export is almost always a range mismatch: full-range data labelled limited, or the reverse. Check `color_range` with ffprobe first. (common practice: ffmpeg bug tracker and user list threads, seen in search summaries; Canva)
239. Do the RGB to YUV conversion explicitly: `scale=in_range=pc:out_range=tv:out_color_matrix=bt709`, then `format=yuv420p`. In my test a red of (200,30,30) came back as (200,29,30) and a cream of (235,225,200) as (233,224,199) after encode and decode. (my own derivation, tested)
240. On the installed ffmpeg 9.0.2 the output options `-color_primaries` and `-color_trc` were **not** written to the file when frames came through a filter chain; ffprobe showed "unknown". Adding `setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709` at the end of the filter chain fixed it. (my own derivation, tested)
241. H.264 at 4:2:0 stores colour at half resolution in each direction, which is why saturated red text and thin coloured lines turn soft or bleed while white and black text stay sharp. The sharpness of any letter or outline must come from a brightness difference, not a colour difference. (common practice: RTINGS and OBS forum, seen in search summaries; the design rule is my own derivation)
242. Give captions and outlines a strong light-against-dark edge: white or pale yellow text with a dark outline, dark outlines around coloured shapes. Avoid pure red on blue, red on black, and any coloured line thinner than about 4 px, since 4 px is only 2 colour samples. (my own derivation, from rule 241)
243. Every platform re-encodes every upload. YouTube builds its own ladder and in Jan Ozer's 2021 sampling gave AV1 only to videos with millions of views and VP9 to a 4K video with tens of thousands; at 720p and 1080p AV1 was most efficient, then VP9, then H.264. (named engineer: Jan Ozer)
244. Instagram produces a basic encoding for everything and spends its better "advanced" encodings where watch time is. Its head has confirmed that videos which stop being watched are moved to a lower-quality version, on a sliding scale that favours creators with more views. (official/platform: Meta engineering blog; Adam Mosseri as reported by TechCrunch)
245. So design the picture to survive the cheapest encode. Flat colour, clean edges and still backgrounds cost almost nothing; fine animated grain, dense texture and full-frame motion are what turn to blocks. (my own derivation, from rules 243 and 244)
246. Banding, visible steps in a smooth gradient, comes from having only 256 levels per channel and is worst in large dark gradients and soft vignettes. The textbook cure is dither, but forum reports say fine dither often does not survive a platform's re-encode, so prefer shorter gradients, a drawn texture, or flat tone steps that look deliberate. (common practice: JET encoding guide, forum reports seen in search summaries; the design advice is my own derivation)
247. Do not sharpen before upload. Sharpening and compression are the two named causes of ringing and halos beside lines, and compression then exaggerates what sharpening started. (common practice: JET encoding guide)
248. Some creators upload at 1440p or 4K because forum users report it makes YouTube use VP9 instead of H.264. One Shorts guide says the Shorts feed serves 1080x1920 so there is no benefit. Nobody shows a controlled Shorts test, and Instagram's spec would reject the width, so stay at 1080x1920 unless a test on this channel shows otherwise. (common practice, conflicting: OBS forum against FFmpeg Micro)
249. A custom Shorts thumbnail can be uploaded in YouTube Studio: 9:16, 2160x3840 recommended, at least 640 px high, JPG or PNG, up to 50 MB on desktop. Export the cover as its own image file as well as any use inside the video. (official/platform: YouTube Help)

## K. ffmpeg video in practice

250. Pipe frames from Python as raw video: `-f rawvideo -pixel_format rgb24 -video_size 1080x1920 -framerate 60 -i -`. The raw demuxer's default frame rate is 25 and its default pixel format is yuv420p, so all three must be stated. (official/platform: ffmpeg docs)
251. One 1080x1920 rgb24 frame is exactly 6,220,800 bytes. Write whole frames only; a short write produces ffmpeg's "Invalid buffer size ... expected frame_size" error or a shifted, torn picture. (my own derivation; error text from an ffmpeg-user thread)
252. Do not capture ffmpeg's stdout or stderr with `subprocess.PIPE` unless another thread reads them continuously. A full pipe blocks ffmpeg, ffmpeg stops reading frames, and Python hangs on the next write. Send the log to a file. (common practice: ffmpeg-python issue threads; the gist I read had exactly this fault)
253. When the last frame is written, close stdin, wait for ffmpeg, and check the return code; `+faststart` and the file index are written only at the end, so a killed run leaves an unplayable file. Render to a temporary name and rename it only after exit code 0 and the checks in rules 260 to 265 pass. (official/platform: ffmpeg docs for faststart's second pass; the rest is my own derivation)
254. For long renders, write each shot or scene as its own video-only file with identical settings, then join them. A crash then costs one shot, not the whole video. (my own derivation)
255. Join with the concat demuxer and `-c copy`: a text file with `ffconcat version 1.0` on the first line and one `file 'name.mp4'` line per piece. All pieces must have the same codec, size, frame rate and time base. (official/platform: ffmpeg docs)
256. Keep the pieces video-only and add the audio once, to the joined video. The docs warn that the concat demuxer adjusts timestamps globally and leaves gaps when a file's streams are not exactly the same length, which is always the case with AAC. (official/platform: ffmpeg docs)
257. Work out the frame count from the audio: N = ceiling(audio seconds x 60), then make the audio exactly N/60 seconds long by padding the end with silence (`apad`) and cutting with `-t`. Video and audio then end on the same instant. (my own derivation, tested)
258. Do not rely on `-shortest` to match lengths. ffmpeg's bug tracker has long-standing reports of it leaving video longer than audio, cutting audio early, or misbehaving together with `apad`. An explicit `-t` cannot be misread. (common practice: ffmpeg bug tracker tickets, seen in search summaries)
259. AAC needs priming: the encoder emits 1024 samples (21.3 ms at 48 kHz) before the real audio. ffmpeg's MP4 muxer records this in an edit list, and in my test both streams then reported `start_time=0.000000` with the first audio packet at -0.021333. (named engineer: Apple Technical Note TN2258 for priming; ffmpeg behaviour tested by me)
260. Verify the frame count with `ffprobe -count_frames` and compare `nb_read_frames` with N. A mismatch means frames were dropped, duplicated or never written. (official/platform: ffprobe; tested)
261. Verify with ffprobe that `r_frame_rate` and `avg_frame_rate` are both `60/1` (if they differ the file is variable frame rate), both streams report `start_time=0.000000`, and the two durations differ by less than one frame. Also verify `pix_fmt=yuv420p`, `profile=High`, `level=42`, `color_range=tv`, `bt709` for colour space, transfer and primaries, and audio `aac` LC at 48000 Hz with 2 channels. (my own derivation, tested)
262. Run a full decode to nowhere (`ffmpeg -v error -i file -f null -`). Any line printed is a damaged frame or packet. (common practice)
263. Run `blackdetect` with a short minimum (`d=0.1`). Its defaults (2 s minimum, 98 % of pixels black, pixel threshold 0.10) are built for finding ad breaks and would miss a three-frame black flash. (official/platform: ffmpeg docs for defaults; the setting is my own derivation)
264. Run `freezedetect` with `d` a little longer than the longest hold you intended. Its defaults are a noise tolerance of -60 dB (0.001) and 2 seconds; cartoons hold poses on purpose, so compare each hit against the shot list instead of treating every hit as an error. (official/platform: ffmpeg docs; the method is my own derivation)
265. Measure loudness on the audio inside the final MP4, not on the WAV you fed in. That is the only measurement of what the platform receives. (my own derivation, tested; see rule 120)

## L. Final checks and delivery

266. Check by ear and eye, every time, on the exported MP4: first word not clipped, last word not cut, no click at any edit, no lisping "s", no watery noise-reduction sound; mouth and action in sync, colours matching the source frames, clean caption edges, no banding. Tools (frame count, tags, loudness, true peak, black and freeze detection) cover the rest but cannot hear or see any of these. (common practice: iZotope's artefact list; the rest is my own derivation)
267. Listen once on a phone speaker at low volume with captions covered; if a word cannot be understood, the audio needs work, not the captions. Listen once on earbuds too, because they reveal clicks, hiss, mouth noise and bad edits that a phone speaker hides. (common practice: Overseer OS, Sound On Sound)
268. After upload, look at the platform's processed version before the video goes public where possible: on YouTube read "content loudness" in Stats for nerds and compare colour and sharpness with the local file. (named engineer: Ian Shepherd for the loudness check; the rest is my own derivation)
269. Also upload a caption file to YouTube: it accepts plain SubRip (.srt) in UTF-8 with times written `00:00:01,000 --> 00:00:02,500`, and an accurate file replaces automatic captions, which misspell historical names. YouTube states the benefit as reaching deaf, hard-of-hearing and other-language viewers and says nothing about search, so do not expect a ranking gain. (official/platform: YouTube Help; the names point is my own derivation)
270. Generate the SRT from the same word timings that drive the burned-in captions, so the two can never disagree. (my own derivation)

---

## M. Ready ffmpeg commands

All commands are single lines with double quotes, so they paste into Windows PowerShell or cmd unchanged. File names are examples. Every command was run on ffmpeg 9.0.2 on this machine unless marked otherwise. In Python, pass the same arguments as a list to `subprocess.run` and you avoid shell quoting altogether.

**M1. Decode the owner's mp3 once to a 48 kHz mono working WAV.** Everything else works from this file.

```
ffmpeg -hide_banner -y -i "voice_raw.mp3" -af "aresample=48000" -ac 1 -c:a pcm_s24le "voice_48k.wav"
```

**M2. Voice clean-up chain (starting values; adjust by ear).** High-pass twice for 24 dB per octave, noise reduction with its 25 ms delay trimmed off, a mud cut, a small clarity lift, de-esser, compressor, limiter with look-ahead compensated.

```
ffmpeg -hide_banner -y -i "voice_48k.wav" -af "highpass=f=80:poles=2,highpass=f=80:poles=2,afftdn=nr=10:nf=-45:tn=1,atrim=start_sample=1200,asetpts=PTS-STARTPTS,equalizer=f=300:t=q:w=1.2:g=-3,equalizer=f=3500:t=q:w=1.0:g=2,deesser=i=0.4:m=0.5:f=0.5,acompressor=threshold=-20dB:ratio=3:attack=10:release=150:knee=4:makeup=1,alimiter=limit=-1.5dB:attack=5:release=50:level=false:latency=true" -c:a pcm_s24le "voice_clean.wav"
```

Leave out `afftdn=...,atrim=...,asetpts=...` when the recording is already quiet. The `1200` is correct only at 48 kHz on this build; re-measure after any ffmpeg update.

**M3. Hear what the noise reducer is removing.** If words are audible in this file, lower `nr`.

```
ffmpeg -hide_banner -y -i "voice_48k.wav" -af "afftdn=nr=10:nf=-45:tn=1:om=n" "removed_noise.wav"
```

**M4. Hear what the de-esser is removing.** Only "s" and "sh" should be audible.

```
ffmpeg -hide_banner -y -i "voice_48k.wav" -af "deesser=i=0.4:m=0.5:f=0.5:s=e" "removed_ess.wav"
```

**M5. List the pauses (no change to the audio).** Prints `silence_start`, `silence_end` and `silence_duration` for every gap of 0.25 s or more.

```
ffmpeg -hide_banner -nostats -i "voice_clean.wav" -af "silencedetect=noise=-35dB:d=0.25" -f null -
```

**M6. Tighten pauses in one pass.** Every silence longer than 0.45 s is cut down to 0.30 s, and leading silence is trimmed to 0.08 s. Do this before any word timing is measured.

```
ffmpeg -hide_banner -y -i "voice_clean.wav" -af "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08:stop_periods=-1:stop_duration=0.45:stop_threshold=-45dB:stop_silence=0.30:detection=rms:window=0.02" -c:a pcm_s24le "voice_tight.wav"
```

**M7. Fades at the head and tail so the track cannot click.** Replace `94.95` with the track length minus 0.05.

```
ffmpeg -hide_banner -y -i "voice_tight.wav" -af "afade=t=in:st=0:d=0.01,afade=t=out:st=94.95:d=0.05" -c:a pcm_s24le "voice_faded.wav"
```

**M8. Small speed change without pitch change.** 1.04 turns 98.8 s into 95.0 s. Keep within about 1.03 to 1.08.

```
ffmpeg -hide_banner -y -i "voice_faded.wav" -af "atempo=1.04" -c:a pcm_s24le "voice_fast.wav"
```

**M9. Make the two-channel file that will be normalised.** Same voice at full level in both channels.

```
ffmpeg -hide_banner -y -i "voice_faded.wav" -af "pan=stereo|c0=c0|c1=c0" -c:a pcm_s24le "voice_stereo.wav"
```

**M10. Loudness, pass 1: measure.** Prints a JSON block; copy `input_i`, `input_tp`, `input_lra`, `input_thresh` and `target_offset`.

```
ffmpeg -hide_banner -nostats -i "voice_stereo.wav" -af "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json" -f null -
```

**M11. Loudness, pass 2: apply.** Put the five measured values in (the numbers shown are from my test file). The summary must say `Normalization Type: Linear`.

```
ffmpeg -hide_banner -nostats -y -i "voice_stereo.wav" -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=-24.55:measured_TP=-12.18:measured_LRA=1.10:measured_thresh=-34.58:offset=-0.01:linear=true:print_format=summary,aresample=48000" -c:a pcm_s24le "voice_final.wav"
```

**M12. The same two passes as one Python function (tested).** Reads the JSON from stderr, so no copying by hand.

```python
import json, re, subprocess

def loudnorm_two_pass(src, dst, I=-14.0, TP=-1.5, LRA=11.0):
    base = f"loudnorm=I={I}:TP={TP}:LRA={LRA}"
    p1 = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", src,
                         "-af", base + ":print_format=json", "-f", "null", "-"],
                        capture_output=True, text=True)
    m = json.loads(re.findall(r"\{[^{}]*\}", p1.stderr)[-1])
    af = (f"{base}:measured_I={m['input_i']}:measured_TP={m['input_tp']}"
          f":measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}"
          f":offset={m['target_offset']}:linear=true:print_format=json,aresample=48000")
    p2 = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-y", "-i", src,
                         "-af", af, "-c:a", "pcm_s24le", dst],
                        capture_output=True, text=True)
    r = json.loads(re.findall(r"\{[^{}]*\}", p2.stderr)[-1])
    if r["normalization_type"] != "linear":
        raise RuntimeError("loudnorm fell back to dynamic: control peaks first")
    return m, r
```

**M13. Measure loudness and true peak of any file, including the final MP4.** Read `I`, `LRA` and `Peak` from the summary.

```
ffmpeg -hide_banner -nostats -i "final.mp4" -map 0:a:0 -af "ebur128=peak=true:framelog=quiet" -f null -
```

**M14. Quick clipping check.** Prints mean and maximum sample level.

```
ffmpeg -hide_banner -nostats -i "voice_final.wav" -af "volumedetect" -f null -
```

**M15. Phone-speaker audition file.** Mono, band-limited to about 400 Hz to 6 kHz. For listening only, never for delivery.

```
ffmpeg -hide_banner -y -i "voice_final.wav" -af "pan=mono|c0=0.5*c0+0.5*c1,highpass=f=400:poles=2,lowpass=f=6000:poles=2" "phone_check.wav"
```

**M16. Video from piped frames (the ffmpeg half).** Python writes 1080x1920 rgb24 frames to stdin. Converts to BT.709 limited range, tags it, encodes H.264 High 4.2 at CRF 16 capped at 20 Mbps, keyframe at least every 30 frames.

```
ffmpeg -hide_banner -y -f rawvideo -pixel_format rgb24 -video_size 1080x1920 -framerate 60 -i - -vf "scale=in_range=pc:out_range=tv:out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=yuv420p,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709" -c:v libx264 -preset slow -tune animation -crf 16 -maxrate 20M -bufsize 40M -profile:v high -level:v 4.2 -g 30 -bf 2 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -fps_mode cfr -an "video_only.mp4"
```

**M17. The Python half (tested).** Log goes to a file, whole frames only, return code checked.

```python
import subprocess, numpy as np

W, H, FPS = 1080, 1920, 60
cmd = ["ffmpeg", "-hide_banner", "-y",
       "-f", "rawvideo", "-pixel_format", "rgb24", "-video_size", f"{W}x{H}",
       "-framerate", str(FPS), "-i", "-",
       "-vf", ("scale=in_range=pc:out_range=tv:out_color_matrix=bt709:"
               "flags=accurate_rnd+full_chroma_int,format=yuv420p,"
               "setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709"),
       "-c:v", "libx264", "-preset", "slow", "-tune", "animation", "-crf", "16",
       "-maxrate", "20M", "-bufsize", "40M", "-profile:v", "high", "-level:v", "4.2",
       "-g", "30", "-bf", "2", "-fps_mode", "cfr", "-an", "video_only.tmp.mp4"]

with open("ffmpeg_video.log", "wb") as log:
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=log, stderr=log)
    for frame in frames():                      # each: uint8 array, shape (H, W, 3)
        assert frame.shape == (H, W, 3) and frame.dtype == np.uint8
        p.stdin.write(np.ascontiguousarray(frame).tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise RuntimeError("ffmpeg failed: see ffmpeg_video.log")
```

**M18. Join video-only pieces without re-encoding.** `list.txt` has `ffconcat version 1.0` on line one, then one `file 'shot01.mp4'` line per piece.

```
ffmpeg -hide_banner -y -f concat -safe 0 -i "list.txt" -c copy "video_only.mp4"
```

**M19. Final mux with exact sync.** Video is copied, audio is encoded once to AAC 256 kbps stereo 48 kHz, padded with silence and cut to the video's exact length. Replace `95.000` with frames divided by 60.

```
ffmpeg -hide_banner -y -i "video_only.mp4" -i "voice_final.wav" -map 0:v:0 -map 1:a:0 -c:v copy -af "apad" -c:a aac -b:a 256k -ar 48000 -ac 2 -t 95.000 -movflags +faststart+negative_cts_offsets "final.mp4"
```

**M20. Check streams, timing and tags.** Compare against rule 261.

```
ffprobe -v error -show_entries "stream=index,codec_name,profile,level,pix_fmt,color_range,color_space,color_transfer,color_primaries,r_frame_rate,avg_frame_rate,sample_rate,channels,bit_rate,start_time,duration,nb_frames:format=duration,size,bit_rate" -of default=nw=1 "final.mp4"
```

**M21. Count the frames that actually decode.** Must equal the number of frames written.

```
ffprobe -v error -select_streams v:0 -count_frames -show_entries stream=nb_read_frames -of csv=p=0 "final.mp4"
```

**M22. Full decode check.** Silence means no errors.

```
ffmpeg -v error -i "final.mp4" -f null -
```

**M23. Find black and frozen stretches.** Prints `black_start`/`black_end` and `freeze_start`/`freeze_end`; set the freeze duration just above the longest intended hold.

```
ffmpeg -hide_banner -nostats -i "final.mp4" -vf "blackdetect=d=0.1:pic_th=0.98:pix_th=0.10,freezedetect=n=-60dB:d=1.5" -an -f null -
```

**M24. Pull one frame back out as PNG to compare colours with the source frame.**

```
ffmpeg -hide_banner -y -ss 10 -i "final.mp4" -frames:v 1 -vf "scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb24" "check_frame.png"
```

**M25. Only when asked: a whoosh made from noise (no licence needed).** 0.35 s of band-passed noise that swells and fades.

```
ffmpeg -hide_banner -y -f lavfi -i "anoisesrc=color=white:duration=0.35:amplitude=0.5" -af "bandpass=f=1800:width_type=q:w=0.8,afade=t=in:d=0.2:curve=qsin,afade=t=out:st=0.25:d=0.1,volume=-12dB" -ar 48000 "whoosh.wav"
```

**M26. Only when asked: a pop made from a falling sine.** 0.12 s, fast decay.

```
ffmpeg -hide_banner -y -f lavfi -i "aevalsrc='sin(2*PI*(900-2500*t)*t)*exp(-30*t)':d=0.12:s=48000" -af "afade=t=in:d=0.003,volume=-10dB" "pop.wav"
```

**M27. Only when asked and approved: music ducked under the voice.** Music is set 20 dB down, then pushed further down whenever the voice is present; both are mixed without ffmpeg's automatic level change. Normalise the result again with M10 and M11.

```
ffmpeg -hide_banner -y -i "music.wav" -i "voice_stereo.wav" -filter_complex "[1:a]asplit=2[v][sc];[0:a]volume=-20dB[m];[m][sc]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[duck];[v][duck]amix=inputs=2:duration=first:normalize=0[out]" -map "[out]" -c:a pcm_s24le "mix.wav"
```

---

## N. Where the sources disagree

- **Loudness target for social video.** -14 LUFS (most guides, YouTube's measured reference, Spotify) against -16 LUFS (Apple Podcasts, Auphonic, AES speech guidance, the ffmpeg docs' own note about online material) against -12 or louder (some social-video tools). I chose -14 because YouTube never turns quiet content up.
- **Do Instagram and TikTok normalise at all?** Youlean's author: Instagram and Facebook do not. Fora Soft: adaptive, roughly -14, no fixed rule. TrackGleam: Reels yes (about -14), TikTok's feed no, as of July 2026. Audio Forge: Instagram raises quiet audio and lowers loud audio. None publishes a test.
- **True-peak ceiling.** -1 dBTP (EBU, Apple, most guides), -2 dBTP (Spotify for loud masters, Amazon, ATSC, loudnorm's default), about -0.3 dBTP (one iZotope author's personal habit), -1.5 dBTP (loudnorm's author's example, and my choice).
- **De-esser before or after the compressor.** Before: Sound On Sound, Splice. After: iZotope. Both sides agree make-up gain and later treble boosts can undo it.
- **EQ before or after compression.** Descript describes both and the different result of each; most chains put cuts before and boosts after.
- **How far music sits under a voice.** 18 to 24 dB (Overseer OS), about 12 to 13 dB (Adorama's ranges), "about -20 dB" absolute (Krotos), 12 dB of ducking (Audacity's default).
- **Sound-effect levels.** -15 to -10 dBFS (Adorama), -20 to -10 dB (Krotos), "no universal figure" (Overseer OS).
- **Pause length.** Natural read speech centres near 500 ms (Campione and Veronis); short-form guides say keep 200 to 400 ms and trim the rest (Syllaby), and that same guide gives two different ranges in two places.
- **Speaking rate.** 130 to 160, 140 to 155, 150 to 160 and 150 to 165 wpm are all given for "conversational" narration, sometimes within one article.
- **Breaths.** Remove (commercial practice) against keep and lower (narration practice); both are in the same Such A Voice guide.
- **Linear or dynamic loudnorm for speech.** One guide recommends dynamic for speech; ffmpeg-normalize's documentation and loudnorm's author prefer linear when possible. I require linear.
- **Uploading above 1080p to get a better YouTube codec.** OBS forum users say 1440p or 4K uploads get VP9; a Shorts guide says the Shorts feed serves 1080x1920 so it gains nothing. No controlled Shorts test found.
- **Does 60 fps survive?** Vendors variously say Shorts keep it, TikTok plays it on capable devices, and Reels sometimes serve 30. No platform states it.
- **TikTok file-size limits.** 72 MB Android, 287 MB iOS, 500 MB or 1 GB web in guides; 10 GB in an API guide; 500 MB in TikTok's ads help.
- **Dither against banding.** The encoding guide says dither after debanding; forum uploaders say fine dither does not survive YouTube.
- **Edit lists.** YouTube and Instagram specs say none; ffmpeg writes them by default and removing them costs sync accuracy.
- **Do uploaded captions help search?** Vendors say yes; YouTube's help pages do not say so.
- **Mono loudness.** Podnews says a mono file should be made 3 LU quieter than a stereo one (-19 against -16); Auphonic's leveller does not adjust for mono; ffmpeg offers `dual_mono` to compensate. I avoid the question by delivering and measuring two channels.

## O. Pages actually read

Opened and read (86):

1. YouTube Help - Recommended upload encoding settings - https://support.google.com/youtube/answer/1722171?hl=en
2. Kyle Swanson - loudnorm - https://k.ylo.ph/2016/04/04/loudnorm.html
3. EBU R 128 (November 2023), full PDF - https://tech.ebu.ch/docs/r/r128.pdf
4. EBU R 128 s2, Loudness in Streaming (November 2023), full PDF - https://tech.ebu.ch/docs/r/r128s2.pdf
5. Production Advice (Ian Shepherd) - YouTube Stats for nerds - https://productionadvice.co.uk/stats-for-nerds/
6. MeterPlugs - YouTube changes loudness reference to -14 LUFS - https://www.meterplugs.com/blog/2019/09/18/youtube-changes-loudness-reference-to-14-lufs.html
7. Fora Soft - LUFS targets per platform 2026 - https://www.forasoft.com/learn/audio-for-video/articles-audio/lufs-targets-per-platform-2026
8. The Post Flow - YouTube loudness and specs - https://thepostflow.com/?p=8367
9. Spotify for Artists - Loudness normalization - https://support.spotify.com/us/artists/article/loudness-normalization/
10. Sound On Sound - Vocal processing - https://www.soundonsound.com/techniques/vocal-processing
11. iZotope - Crafting a basic vocal chain - https://www.izotope.com/en/learn/crafting-a-basic-vocal-chain.html
12. Audacity Forum - For podcasters: what order do you apply effects - https://forum.audacityteam.org/t/for-podcasters-what-order-do-you-apply-effects-on-you-voice/92510
13. FFmpeg filters docs mirror - loudnorm - https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Audio/loudnorm.html
14. Same - silenceremove - https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Audio/silenceremove.html
15. Same - afftdn - https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Audio/afftdn.html
16. Same - deesser - https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Audio/deesser.html
17. Same - atempo - https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Audio/atempo.html
18. Same - alimiter - https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Audio/alimiter.html
19. Same - arnndn - https://ayosec.github.io/ffmpeg-filters-docs/7.1/Filters/Audio/arnndn.html
20. Auphonic - Loudness measurement and normalization (EBU R128, CALM Act) - https://auphonic.com/blog/2012/08/02/loudness-measurement-and-normalization-ebu-r128-calm-act/
21. Auphonic - Loudness targets for mobile audio, podcasts, radio and TV - https://auphonic.com/blog/2013/01/07/loudness-targets-mobile-audio-podcasts-radio-tv/
22. Apple Podcasts - Audio requirements - https://podcasters.apple.com/support/893-audio-requirements
23. Wikipedia - EBU R 128 - https://en.wikipedia.org/wiki/EBU_R_128
24. iZotope - What are LUFS - https://www.izotope.com/en/learn/what-are-lufs.html
25. Youlean - Loudness standards comparison table - https://youlean.co/loudness-standards-full-comparison-table/
26. YouTube Help - Shorts up to three minutes - https://support.google.com/youtube/answer/15424877?hl=en
27. TikTok Ads Help - Video ads specifications - https://ads.tiktok.com/help/article/video-ads-specifications
28. Meta for Developers - Instagram Graph API, IG User Media (Reel specifications) - https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/media
29. TrackGleam - LUFS streaming targets - https://trackgleam.com/learn/lufs-streaming-targets
30. Audio Forge - Reels vs Shorts audio - https://audioforgepro.com/blog/instagram-reels-vs-youtube-shorts-audio-comparison
31. Transom (Jeff Towne) - P-pops and plosives - https://transom.org/2016/p-pops-plosives/
32. Descript - Using EQ and compression for better video sound - https://www.descript.com/blog/article/using-eq-and-compression-for-better-video-sound
33. iZotope - Audio artifacts - https://www.izotope.com/en/learn/audio-artifacts
34. Syllaby - Voiceover pacing, silence trimming, retention editing - https://syllaby.io/blog/voiceover-pacing-silence-trimming-retention-editing/
35. Campione and Veronis - A large-scale multilingual study of silent pause duration (2002), full PDF - https://mail.sprosig.org/sp2002/pdf/campione-veronis.pdf
36. Streaming Learning Center (Jan Ozer) - Which codec does YouTube use, part III - https://streaminglearningcenter.com/codecs/which-codec-does-youtube-use-part-iii.html
37. Canva Engineering - A journey through colour space with FFmpeg - https://www.canva.dev/blog/engineering/a-journey-through-colour-space-with-ffmpeg/
38. Krotos - How to balance music and sound effects - https://krotos.studio/blog/how-to-balance-music-and-sound-effects
39. Adobe - Audition deep dive: auto-ducking music - https://blog.adobe.com/en/publish/2017/11/02/audition-deep-dive-auto-ducking-music
40. Audacity Manual - Auto Duck - https://manual.audacityteam.org/man/auto_duck.html
41. Adorama - Mastering audio levels - https://www.adorama.com/alc/mastering-audio-levels/
42. Werner Robitza - CRF guide - https://slhck.info/video/2017/02/24/crf-guide.html
43. Werner Robitza - Understanding rate control modes - https://slhck.info/video/2017/03/01/rate-control.html
44. ffmpeg-normalize - project page - https://github.com/slhck/ffmpeg-normalize
45. ffmpeg-normalize - normalization options - https://slhck.info/ffmpeg-normalize/usage/normalization-options/
46. Apple Technical Note TN2258 - AAC encoder delay and synchronization - https://developer.apple.com/library/archive/technotes/tn2258/_index.html
47. Sound On Sound - Mixing for mobile - https://www.soundonsound.com/techniques/mixing-mobile
48. Sonarworks - Make your mix sound great on small speakers - https://www.sonarworks.com/blog/learn/make-your-mix-sound-great-on-small-speakers
49. Freesound - FAQ - https://www.freesound.org/help/faq
50. Pixabay - Licence summary - https://pixabay.com/service/license-summary/
51. TechCrunch - Instagram is lowering video quality for unpopular videos - https://techcrunch.com/2024/10/27/instagram-is-lowering-video-quality-for-unpopular-videos/
52. Meta Engineering - Reducing Instagram's basic video compute time by 94 percent - https://engineering.fb.com/2022/11/04/video-engineering/instagram-video-processing-encoding-reduction/
53. YouTube Help - Add subtitles and captions - https://support.google.com/youtube/answer/2734796?hl=en
54. YouTube Help - Supported subtitle and closed caption files - https://support.google.com/youtube/answer/2734698?hl=en
55. YouTube Help - Audio Library - https://support.google.com/youtube/answer/3376882?hl=en
56. Wikipedia - Audio-to-video synchronization - https://en.wikipedia.org/wiki/Audio-to-video_synchronization
57. GitHub gist - piping numpy frames to ffmpeg - https://gist.github.com/mjlbach/a4cbd2e5d2e08fec9962aa5052328fa9
58. ffmpeg-user list - rawvideo "Invalid buffer size" - https://ffmpeg.org/pipermail/ffmpeg-user/2021-February/051807.html
59. YouTube Help - Stable volume - https://support.google.com/youtube/answer/14106294?hl=en
60. FFmpeg Micro - YouTube Shorts video settings that survive the re-encode - https://www.ffmpeg-micro.com/blog/youtube-shorts-video-settings-that-survive-the-re-encode
61. TikTok Ads Help - About the Commercial Music Library - https://ads.tiktok.com/help/article?aid=10005905
62. Uppbeat - Copyright-safe music for Shorts, Reels and TikTok - https://uppbeat.io/blog/royalty-free-and-copyright-free-music/copyright-safe-music-for-shorts-reels-and-tiktok-how-to-post-without-claims-or-mutes
63. Hydrogenaudio forum - MP3 decoder delay thread - https://hydrogenaudio.org/index.php/topic,39431.0.html
64. Hydrogenaudio Knowledgebase - Transcoding - https://wiki.hydrogenaudio.org/index.php?title=Transcoding
65. Such A Voice - To breathe or not to breathe: editing breaths 101 - https://www.suchavoice.com/?p=16018
66. CDM - BBC gives away 16k WAV sound effects - https://cdm.link/bbc-gives-away-16k-wav-sound-effects-disallows-using/
67. Overseer OS - YouTube sound design - https://www.overseeros.com/blog/youtube-sound-design
68. Overseer OS - Background music volume under voiceover - https://www.overseeros.com/blog/background-music-volume-under-voiceover
69. Uppbeat - A YouTuber's guide to using sound effects - https://uppbeat.io/blog/sound-effects-guide/
70. JET encoding guide - Recognizing artifacts - https://jaded-encoding-thaumaturgy.github.io/JET-guide/master/filtering/recognizing-artifacts
71. ProVideo Coalition (Allan Tepper) - All audio production and distribution should go 48 kHz - https://www.provideocoalition.com/all-audio-production-distribution-should-go-48-khz-learn-why/
72. OBS Forum - YouTube choosing its own encoders - https://obsproject.com/forum/threads/youtube-choosing-its-own-encoders-how-to-get-the-best-quality-1080p.154105/
73. Adobe Community - YouTube upload 59.94 fps vs 60 fps - https://community.adobe.com/t5/premiere-pro-discussions/youtube-upload-59-94-fps-vs-60fps/m-p/13245497
74. Ayrshare - TikTok media guidelines - https://ayrshare.com/docs/media-guidelines/tiktok
75. Kapwing - TikTok video size guide - https://kapwing.com/resources/the-best-tiktok-video-size-guide-for-2022/
76. Vidova - 30 fps vs 60 fps for Reels and TikTok - https://vidova.ai/blog/30fps-vs-60fps-for-reels-and-tiktok
77. YouTube Help - Add video thumbnails - https://support.google.com/youtube/answer/72431?hl=en
78. Typecast - Words per minute voice over - https://typecast.ai/learn/?p=15068
79. Music Guy Mixing - EQ for voice over - https://www.musicguymixing.com/eq-for-voice-over/
80. Envato Tuts+ - A master guide to voice equalization - https://music.tutsplus.com/a-master-guide-to-voice-equalization-how-to-apply-eq-to-voice-recordings--cms-25184t
81. Splice - What is a de-esser - https://splice.com/blog/what-is-a-de-esser/
82. Debian manpages - x264(1) - https://dyn.manpages.debian.org/trixie/x264/x264.1.en.html
83. YouTube Help - Upload videos longer than 15 minutes (limits) - https://support.google.com/youtube/answer/71673?hl=en
84. iZotope - How to clean up voice recordings for video and podcasts - https://www.izotope.com/en/learn/how-to-clean-up-voice-recordings-video-podcasts
85. Podnews - LUFS and LKFS FAQ for podcasters - https://podnews.net/article/lufs-lkfs-for-podcasters
86. Sound On Sound - Ian Shepherd: loudness and dynamics - https://www.soundonsound.com/techniques/ian-shepherd-loudness-dynamics

Also read, locally: the official FFmpeg documentation shipped with the installed build (`ffmpeg-all.html`, version 9.0.2), sections for aac, libx264, rawvideo, concat, mov/mp4 muxer options, main options (`-itsoffset`, `-fps_mode`, `-shortest`, `-apad`) and the filters loudnorm, ebur128, silencedetect, silenceremove, deesser, alimiter, atempo, afade, blackdetect, freezedetect; plus `ffmpeg -h filter=` output for about 30 filters and `ffmpeg -h encoder=` for libx264 and aac.

Seen only as search-result summaries, not opened (used sparingly and marked so in the rules): ACX audio submission requirements, Apple's Logic de-esser guide, Wikipedia on de-essing, the FFmpeg colourspace wiki and bug tracker tickets on `-shortest`, RTINGS and the OBS forum on chroma subsampling, The Podcast Host on mouth noise, jsfxr documentation, Zapsplat's FAQ, Speechify on voice-over pace, press coverage of the BBC sound effects licence, a licensing consultancy on Meta's Sound Collection, Instagram's creator blog on playback (via Vidova).

Tried and failed to load: the FFmpeg wiki (bot protection) and its mirror, web.archive.org, AES technical document TD1008, NPR Training pages (timeouts), Sweetwater, zZounds, Dedicated to VO, Zapsplat, BBC Sound Effects licensing, Audiokinetic's phone-speaker measurements, Instagram Help Center pages, the ACX help page, an ffmpeg-user thread on linear loudnorm.

## P. Honest notes on gaps

- **Instagram and TikTok loudness is unknown.** No official figure and no controlled test was found. Rule 115 is a reasoned default. The way to close this is to upload the same clip at -20, -14 and -10 LUFS to a private account, record the playback, and measure.
- **Whether 60 fps reaches viewers on each platform is unconfirmed.** Only accepted upload ranges are documented. A test upload inspected on a phone would settle it for this channel.
- **What bitrate and codec each platform delivers for a Short is not documented** and I found no measured figures for Shorts, Reels or TikTok. Jan Ozer's YouTube data is from 2021 and from long-form 4K videos.
- **The "upload at 1440p or 4K for VP9" claim was not verified for Shorts.**
- **The AES streaming recommendation (TD1008 / AES77) could not be opened.** Its figures here come second-hand through Auphonic, Ian Shepherd and Fora Soft.
- **The FFmpeg wiki pages on AAC, H.264, concatenation and colourspace could not be opened.** I used the official documentation shipped with the build and my own tests instead, so wiki-specific advice (for example its ranking of AAC encoders) is not in this file.
- **Edit lists.** YouTube and Instagram both say "no edit lists", yet default ffmpeg output has one. I found no source on whether either platform actually rejects or mishandles such files; common experience is that they process normally. Watch the first uploads for a sync offset.
- **sRGB against BT.709 transfer curve.** Frames drawn on a computer are sRGB; the export tags them BT.709 without a gamma conversion, which is the usual web practice but is not exact. The Canva article shows the exact route with the `colorspace` filter. Compare a decoded frame with the source PNG (command M24) on a phone before deciding it matters.
- **Sound-effect levels relative to the voice have no real source.** Guides give absolute dBFS ranges or refuse to give numbers. Table 2 is my derivation.
- **No evidence was found that sound effects or music improve retention**, only assertions.
- **Compressor attack and release for speech** came from one detailed source (Sound On Sound) plus general guides; narration-specific pages I tried were blocked.
- **Noise-reduction "how much is too much"** has no agreed dB figure. The 10 to 12 dB start is ffmpeg's default and example, not a studied limit.
- **The pause study is of read speech in a lab**, not short-form narration, and the short-form pause figures come from a vendor blog with no data.
- **Phone-speaker response** rests on one measured phone (iPhone 7 Plus, via Sonarworks) and general statements; Audiokinetic's multi-phone measurements could not be opened.
- **`afftdn`'s 25 ms delay and `anlmdn`'s crash** were measured on one build (9.0.2, Windows) at 48 kHz. Re-measure after an ffmpeg update or at another sample rate.
- **TikTok upload limits and behaviour** come mostly from third-party guides that disagree; TikTok's own consumer help pages were not found.
- **Licence terms change.** The Freesound, Pixabay, YouTube and TikTok statements are as read on 3 December 2026; Zapsplat and BBC terms were not read first-hand.
- **Rule count: 270.** Sections H and I apply only when sound effects or music are requested.
