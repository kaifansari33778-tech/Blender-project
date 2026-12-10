# Edit measurements: how the five reference Shorts are cut, captioned, mixed and exported

Made by `work/measure_edit.py` (numbers in `work/edit_numbers.txt`), `work/caps.py` (`work/caption_numbers.txt`), and by looking at `work/capsA.jpg`, `work/capsB.jpg`, `work/end_*.jpg` and the spectrum pictures `work/spec_*.png`.

K = Kings and poison, P = Pope, U = USA borders, S = Suiyang, G = Paraguay. One frame = 1/60 s = 17 ms.

I cannot hear. Everything about sound below is measured from the signal (levels, spectrum), not listened to. What the music is, and what each sound effect sounds like, is not known.

---

## 1. The file

| | K | P | U | S | G |
|---|---|---|---|---|---|
| Length | 70.8 s | 80.1 s | 94.6 s | 94.7 s | 83.7 s |
| Picture | 1080×1920, 60 fps | same | same | same | same |
| Colour | bt709, limited range, 4:2:0 | same | same | same | same |
| Sound | AAC, 44.1 kHz, stereo, 128 kbps | same | same | same | same |

The video codec and bitrate we see (AV1, about 0.7 to 1.2 Mbps) are YouTube's re-encode, not what the channel uploaded. What carries over to us: **1080×1920, 60 frames per second, bt709, stereo sound.**

## 2. Loudness

| | K | P | U | S | G |
|---|---|---|---|---|---|
| Overall loudness (LUFS) | −15.9 | −16.3 | −15.4 | −14.9 | −16.2 |
| Loudness range (LU) | 2.0 | 1.2 | 0.9 | 1.4 | 1.2 |
| True peak (dBFS) | −0.6 | −2.4 | +0.1 | −1.1 | −0.6 |

- Loudness sits at **−15 to −16 LUFS** as delivered by YouTube (YouTube turns down anything louder than about −14 and does not turn up quieter files, so the upload was probably at or a little above this).
- The loudness range is tiny (1 to 2 LU): **the level never drops.** The voice is heavily evened out and there are no quiet passages.
- Peaks reach nearly full scale. For our own export, a ceiling of −1 dBTP is the safe copy of this.

## 3. The voice: speed and pauses

| | K | P | U | S | G |
|---|---|---|---|---|---|
| Words | 234 | 307 | 278 | 297 | 221 |
| Words per second | 3.3 | 3.8 | 3.0 | 3.2 | 2.7 |
| Words per minute | 199 | 230 | 177 | 189 | 159 |
| First word starts at | 0.00 s | 0.00 s | 0.00 s | 0.00 s | 0.00 s |
| Typical time from one word to the next | 0.28 s | 0.20 s | 0.32 s | 0.28 s | 0.30 s |
| Gaps over 0.6 s between word starts | 16 | 17 | 31 | 27 | 44 |
| Gaps over 1.0 s | 0 | 0 | 0 | 1 | 4 |
| Longest gap | 0.88 s | 0.84 s | 0.96 s | 1.36 s | 1.30 s |

- **The voice starts on frame one.** No intro, no logo, no silence.
- Speed is **160 to 230 words a minute**, middle about 190. That is fast talking with the breaths cut out.
- **There is almost never more than one second without a new word.** The few gaps over a second (5 in 425 s) are places where a picture gag plays (G: the "NO!" spin, the arrows).
- The last word ends 0.4 to 0.9 s before the file ends. No outro.

## 4. What is under the voice

| | K | P | U | S | G |
|---|---|---|---|---|---|
| Speech level (dBFS) | −15.3 | −15.9 | −15.4 | −14.7 | −16.1 |
| Quietest moments (dBFS) | −31.0 | −32.7 | −28.3 | −28.2 | −27.6 |
| Quietest moments below the voice | 16 dB | 17 dB | 13 dB | 13 dB | 12 dB |
| Pauses that go really quiet (25 dB down, over 0.15 s) | 0 | 1 | 0 | 0 | 0 |

- **It never goes silent.** In the gaps between words the level only falls 12 to 17 dB. So there is a **continuous bed under the voice from the first frame to the last**, sitting about 12 to 17 dB under the speech. The spectrum pictures show it as steady low and middle energy filling every gap; this is a music bed.
- Short bright vertical streaks in the spectrum at picture changes point to **sound effects on the beats** (pops, whooshes, hits). Not counted, not heard.
- Energy by band is the same in all five (strongest 300 Hz to 1 kHz, then 100 to 300 Hz): one voice, one microphone chain, one mix recipe across the channel.

**Conflict with the user's standing rule:** the reference has music all the way through. The user's rule is voice only, music only on request with an approved sample first. The user's rule wins; this is recorded so the user can decide later.

## 5. Where the cuts fall against the words

For every cut found by the detector, the time of the cut minus the start of the nearest word (YouTube's own word timings, which can be off by 0.1 to 0.2 s).

| | K | P | U | S | G | All |
|---|---|---|---|---|---|---|
| Cuts measured | 20 | 21 | 13 | 21 | 17 | 92 |
| Within 0.1 s of a word start | 17 | 19 | 11 | 17 | 15 | 79 (86%) |
| Middle value | +0.04 s | +0.03 s | +0.02 s | 0.00 s | −0.02 s | about +0.02 s |
| Cut lands before the word start | 7 | 5 | 4 | 10 | 9 | 35 |
| Cut lands after it | 12 | 16 | 9 | 9 | 6 | 52 |

- **Cuts are on the word**: 86% within a tenth of a second of a word starting. No cut floats in the middle of a pause.
- The typical cut is **1 to 3 frames after the first sound of the first word of the new line**: the new sentence begins, and the picture changes just as its first word is heard. The sound leads the picture by a hair.
- First cut: 1.1 to 3.3 s in. The opening shot is short.
- Shot lengths from the detector: shortest 0.26 to 0.57 s, middle 3.3 to 4.1 s (U 8.1 s, where many changes are inside one map shot), longest 7.4 to 15.7 s. Long shots are the ones with many changes inside them (Director's tables).
- Almost all are **hard cuts**. Spin and whip transitions are a few per video (Choreographer's file, section 7).

## 6. Captions

### Where and how big

| | K | P | U | S | G |
|---|---|---|---|---|---|
| Frames with a caption on screen | 97% | 94% | 99% | 98% | 95% |
| One line | 70% | 72% | 68% | 58% | 63% |
| Two lines | 28% | 27% | 32% | 35% | 32% |
| Three or more (mostly big stress words counted as tall) | 2% | 0% | 0% | 6% | 6% |
| Capital letter height | 42 px | 42 px | 42 px | 42 px | 42 px |
| Top of first line | y 1321 | y 1321 | y 1321 | y 1321 | y 1321 |
| Centre of a full two-line caption | x 538 | x 538 | x 538 | x 538 | x 538 |
| Letters taller than 60 px (enlarged stress words) | 8% | 3% | 4% | 6% | 13% |
| Frames with a red word | 3% | 1% | 2% | 3% | 2% |

- **One fixed caption style for the whole channel**: same size, same place, every video.
- Capital height **42 px** (2.2% of the frame height). First line spans y 1321 to 1363; the second line sits about 68 px lower (line pitch about 1.6 times the capital height). The block is centred on the frame, at **69 to 74% of the way down**.
- Captions are on screen **94 to 99% of the time**. The only frames without one are transitions and big on-screen words that replace the caption.
- **Two lines at most.** A full caption is 4 to 7 words (examples: "THE MOST COMMON / WAY RULERS GOT KILLED", "COMPLETELY DISCONNECTED / FROM AMERICA", "WHEN FRANCISCO FINALLY / GOT KILLED IN BATTLE"). Widest lines are about 800 px, leaving 140 px each side.

### The look

- All capitals, heavy sans-serif with slightly rounded corners, white fill.
- Black outline about 5 to 6 px all round, plus a soft dark shadow or glow behind, a little lower than the text. Readable on any background without a box or strip.
- **Stress word in red** (fill pure red, same outline): "STARVE". About one caption in 40 frames; used for death, danger, the punch word. Never more than one red word at a time.
- **Stress word enlarged**: the line is set about 1.4 to 1.6 times bigger ("AND MASSIVE", "THE 69%"). 3 to 13% of frames.

### How the words arrive

- The caption **builds word by word**: each word appears when it is spoken and stays; earlier words do not move. Each word is drawn at its final place in the finished, centred two-line layout, so the line grows left to right ("HE'D" appears off-centre at the left, where it will sit when the line is complete).
- Each new word **pops**: small, then about 130% for one or two frames, then 100% (Choreographer's file, section 8; visible in `work/end_IQSpWEA1BL4.jpg` where "IMMUNITY" is caught tiny on its first frame).
- When the phrase is complete it **clears in one frame** and the next phrase starts with its first word. No fade, no slide.
- **Timing: the word appears on the frame it is spoken.** Caption change minus word start: middle value 0 to +13 ms, half of all words within about ±25 to ±40 ms (K +10 ms, P 0, U +13, S +3, G 0). That is within two frames. (This also shows YouTube's word timings are good to a few frames for these videos.)
- No highlight colour travelling across the words, no karaoke fill, no box behind the text, no emoji.
- Captions sit **over** the picture, including over drawn text in the scene (P: caption on top of a document). The Director keeps faces and key props out of the band y 1290 to 1440.

## 7. Beginnings and endings

- **Frame 1**: full picture, first word spoken, first caption word on screen. Nothing before it.
- **End**: no end card. The last picture is held; in K a red "SUBSCRIBE!" button pops in over the top of the final character during the last second, while the last words are still being said. G ends on a big on-screen "WAR: OVER" with the counter. The file stops 0.4 to 0.9 s after the last word.
- The channel spends **zero seconds** on a separate outro. Our required Unlearn History end card is a deliberate difference (flagged in the Director's file as costing retention; the user's rule wins).

## 8. What this means for our Editor

1. Export 1080×1920 at 60 fps, bt709, stereo AAC; loudness about −14 to −16 LUFS with a −1 dBTP ceiling and a loudness range under 3 LU.
2. Voice starts at 0.00 s. Trim breaths and pauses so no gap between words is over about 0.9 s unless a picture gag fills it. Aim for 170 to 200 words a minute after trimming.
3. Put every cut on the first word of the new line, 0 to 3 frames after that word starts; never in a silent gap.
4. Captions: one style, capitals, 42 px capital height, white with a 5 to 6 px black outline and soft shadow, centred, first line at y 1321, two lines at most, 4 to 7 words per phrase, built word by word in place, each word on its spoken frame (within 2 frames), pop 130% then settle, clear in one frame.
5. One red word or one enlarged line for the punch word, a few times per video.
6. Sound bed: the reference has continuous music 12 to 17 dB under the voice plus effects on the beats. Ours is voice only unless the user asks for music.
7. End on the last word plus about half a second, then the user's end card.
