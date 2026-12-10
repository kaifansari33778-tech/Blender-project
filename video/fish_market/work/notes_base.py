import json
N={"sections":[["Hook: the fish market",1,3],["The perfume shop",4,6],["The point: the room chose it",7,8],["The turn: friends are a room",9,9],
 ["Two tables: complainers and builders",10,13],["How it spreads",14,16],["The advice: who is next to you",17,20],["Call to action (end card)",21,21]],
"voice":[
"- Voice **v1 is locked** (work/voice_version.txt). The user's file narration_raw.mp3 is untouched; decoded once to work/voice_48k.wav (48 kHz mono).",
"- Raw recording: 52.689 s, -15.1 LUFS (as two-channel), true peak -0.9 dBTP, loudness range 3.5 LU; pauses are gated to digital silence or a -84 to -95 dB floor: no noise reduction needed.",
"- Chain (work/clean_chain.txt): high-pass 80 Hz (24 dB/oct), light de-ess, 2:1 compressor from -22 dB, +6 dB, limiter -3 dB -> clean.wav; four room-tone inserts (work/tighten.py) -> tight.wav; second gentle compressor 2.5:1 from -26 dB, +9.8 dB, limiter -3.2 dB; two-channel; two-pass loudnorm -14 / -1.5, second pass **linear** (work/loud.py). No speed change. Cross-correlation tight.wav vs narration.wav: 0 samples lag.",
"- Measured on narration.wav (stereo 48 kHz 24-bit): **-14.0 LUFS integrated, true peak -2.1 dBTP, loudness range 2.3 LU**.",
"- No pause was shortened: the recorded pauses (0.22 to 0.67 s) are already unequal and in proportion, and the lead asked for 52-56 s. Each join below is a 10 ms crossfade into the quietest 60 ms of room tone of that same pause (-89 to -100 dB); no word, syllable or breath was cut. The tail is padded with silence to 0.5 s after the last sound."],
"method":[
"- Text = the approved script (21 sentences, 153 words); both small.en transcripts of the locked file (with and without a prompt) match it word for word (one stray 'you.' before 'Follow' in the no-prompt pass, ignored).",
"- Chunked forced alignment (small.en, faster-whisper find_alignment) between the 24 named pauses (work/chunks_auto.py, chunks.json); the first word of each chunk starts at the end of its silent run.",
"- Onsets snapped to the energy rise after a dip (work/snap.py); word ends from fix_ends.py (-50 dB for 80 ms).",
"- Front-cut test on every word 2-153 (lesson 29, work/frontstep.py, step_a.json): the clip is cut at the start + 0, 20, 40 ... 160 ms; the first clip that opens on the word sets the start (minus 10 ms). Then a spectrogram check (work/specs/) of the words flagged by the breath/quiet scan (work/scan.py): 33 closed, 82 And, 107 It, 148 Follow, 149 UNLEARN, 153 this.",
"- Frame = floor((start - 0.008 s) x 60): never late, up to 1 frame early."],
"listen":[
"- The four inserted beats (after 'for you.', 'four.', 'building too.', 'sticks.'): do they sound like natural breaths, or like held silence? The room tone there is near digital silence, so a dead-air feel is the risk.",
"- Any click or thump at the four joins (10 ms crossfades in room tone).",
"- Sibilance on 'stink', 'still', 'sticks', 'sitting' after the de-esser and two compressors: harsh or lisping?",
"- Overall tone after +16 dB of compression and gain: pumping, or breaths too loud in the pauses?",
"- 'UNLEARN' in the call to action: the timing puts it at the clear break after 'Follow'; confirm the caption lands on it.",
"Listen once on the phone speaker and once on earbuds."]}
json.dump(N,open("notes.json","w"),indent=1)
