import json
N={"sections":[["Hook: the bite",1,2],["The turn: the part that hurts",3,3],["Flashback: the rescue",4,6],["Every evening, fresh meat",7,7],
 ["The money runs out: one bone",8,9],["The second bite",10,10],["He didn't remember",11,15],["The lesson: hedonic adaptation",16,18],
 ["Gifts become expected",19,19],["The 80 and the 20",20,21],["The moral",22,23],["Call to action (end card)",24,24]],
"sources":[["A parable",1,14],["Frederick & Loewenstein, 1999",165,186],["Lucas et al., 2003",187,195],["Kahneman & Tversky, 1979",196,211]],
"voice":[
"- Voice **v2 is locked** (work/voice_version.txt). The user's file narration_raw.mp3 is untouched; decoded once to work/voice_48k.wav (48 kHz mono). v1 (the Editor's three beats only, 93.43 s) is kept as work/narration_v1.wav; nothing was measured on it (the forced alignment was stopped when the lead's pause list arrived, and every word time was made on v2).",
"- Raw recording: 92.447 s, -15.2 LUFS (as two-channel), true peak -0.5 dBTP, loudness range 3.6 LU, no clipped samples; pauses are gated to a -84 to -135 dB floor: no noise reduction needed.",
"- Chain (work/clean_chain.txt): high-pass 80 Hz (24 dB/oct), light de-ess, 2:1 compressor from -22 dB, +6 dB, limiter -3 dB -> clean.wav; ten room-tone inserts (work/tighten.py) -> tight.wav; second gentle compressor 2.5:1 from -26 dB, +9.8 dB, limiter -3.2 dB; two-channel; two-pass loudnorm -14 / -1.5, second pass **linear** (work/loud.py). No speed change. Cross-correlation tight.wav vs narration.wav at seven points: 0 samples lag.",
"- Measured on narration.wav (stereo 48 kHz 24-bit): **-14.0 LUFS integrated, true peak -1.7 dBTP, loudness range 2.7 LU**.",
"- No pause was shortened and nothing was cut. Each join is a 10 ms crossfade into a repeated 60 ms of room tone from the quietest point of that same pause (-85 to -101 dB), placed at least 60 ms before the next word; where a breath follows a word, the insert sits after the breath in the quiet before the next word. The tail is padded to 0.5 s after the last sound."],
"method":[
"- Text = the approved script (24 sentences, 240 words); both small.en transcripts of the locked file (with and without a prompt) match it word for word (the prompted pass repeats 'every' once and the unprompted pass adds a stray 'night,' in a pause; both ignored). 80% and 20% were aligned as 'eighty percent' / 'twenty percent' and mapped back to one caption word each.",
"- Every pause of 0.17 s or more was named by transcribing the clip on each side of it (work/edges.py, lesson 31); all 47 names agree with the script (the rough file's 'and | they' at 76.9 s is '80%, | and').",
"- Chunked forced alignment (small.en, faster-whisper find_alignment) between the 47 named pauses (work/chunks_auto.py maps each pause from clean.wav through the exact insert table, chunks.json); the first word of each chunk starts at the end of its silent run.",
"- Onsets snapped to the energy rise after a dip (work/snap.py); word ends from fix_ends.py (-50 dB for 80 ms), then end_trim.py.",
"- Front-cut test on every word 2-240 (lesson 29, work/frontstep.py, step_a.json): the clip is cut at the start + 0, 20, 40 ... 160 ms; the first clip that opens on the word sets the start (minus 10 ms). Then a spectrogram check (work/specs/) of the words flagged by the scan (work/scan.py) and the hand cases listed in work/mkmanual.py.",
"- Frame = floor((start - 0.008 s) x 60): never late, up to 1 frame early."],
"listen":[]}
json.dump(N,open("notes.json","w"),indent=1)
