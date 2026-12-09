# timing.md = timing_auto.md (build.py) + the Editor's notes for genius_habits, numbers read from words.json
import json
W=json.load(open("../words.json")); B={w["i"]:w for w in W}
C=json.load(open("../captions.json")); TOTAL=C["total_frames"]
U=json.load(open("unsure.json")); P=json.load(open("prom.json")); NOTES=json.load(open("notes.json"))
ST=json.load(open("stress.json"))
NS=max(w["sentence"] for w in W); cta=[w for w in W if w["sentence"]==NS]
gap={b["i"]:round(b["t0"]-a["t1"],3) for a,b in zip(W,W[1:])}
lines=open("script.txt",encoding="utf8").read().strip().split("\n")
x=[]; A=x.append
A("\n## Voice lock\n")
A("- Voice **v2 is locked** (work/voice_version.txt, 2026-12-09). Every frame number in this sheet, words.json and captions.json is on narration.wav v2. v1 (tightened, no headline beats) is kept untouched as work/narration_v1.wav (with work/final_words_snap_v1.json). Any change to the voice means all timings after it are redone.")
A("- v2 = v1 plus five beats of room tone after the five \"Number X\" headline lines, made with work/apply_pauses.py from work/pauses.json. No other sample changed (checked: outside the inserts v2 is v1 sample for sample).")
A("- Chain of v1 (work/clean_chain.txt): high-pass 80 Hz, light de-ess, 2:1 compressor from -22 dB, +6.6 dB, limiter at -3.0 dB (no noise reduction: the recording is already gated, floor about -84 to -90 dB); then the pause edits (work/tighten.py), then two-pass loudnorm on the two-channel file, second pass **linear**. v2 adds only room tone, so there is no new loudness pass.")
A(f"- Measured on narration.wav v2 (stereo, 48 kHz, 24-bit): **{NOTES['lufs']}**. The raw file read -17.4 LUFS mono (about -14.4 stereo) with a -0.4 dB true peak.")
A("- No speed change.")
A("\n## Pauses inserted for voice v2 (room tone, the headline beats)\n")
A("Each beat sits on a frame boundary inside the silent gap after the headline's last word: the frame asked for when the 60 ms around it is room tone (under -85 dB), otherwise the nearest frame that is. The room tone there is repeated, with 10 ms crossfades at both joins, so no click and no level step. A breath before the next word stays after the insert, joined to its word.\n")
A("| Pause | After word | Between | Inserted at v2 frame | v2 frames of tone | Added | Tone level | Gap v1 s | Gap v2 s | Why |\n|---|---|---|---|---|---|---|---|---|---|")
PA=json.load(open("pauses_applied.json")); sh=0
for p in PA:
    f2=p["at_v1_frame"]+sh
    A(f'| {p["id"]} | {p["after_word"]} | {p["between"]} | **{f2}** | {f2}-{f2+p["add_frames"]-1} | {p["add_frames"]} f ({p["add_frames"]/60:.3f} s) | {p["tone_db"]} dB | {p["v1_gap_s"]:.3f} | {p["v2_gap_s"]:.3f} | {p["why"]} |'); sh+=p["add_frames"]
A(f'\nTotal added: **{sum(p["add_frames"] for p in PA)} frames ({sum(p["add_frames"] for p in PA)/60:.3f} s)**. The beat after "Number X," itself (the number and the habit) was not lengthened; that pause is 0.26 to 0.31 s as tightened.')
A("\n## v1-to-v2 frame map\n")
A("v2 frame = v1 frame + shift. Exact (the inserts sit on frame boundaries).\n")
A("| v1 frames | Shift | v2 frames | Inserted v2 frames (room tone) |\n|---|---|---|---|")
lo=0; sh=0; V1END=NOTES["v1_frames"]-1
for p in PA:
    F=p["at_v1_frame"]; A(f'| {lo}-{F-1} | +{sh} | {lo+sh}-{F-1+sh} | |'); A(f'| ({p["id"]}, {p["add_frames"]} f) | | | {F+sh}-{F+sh+p["add_frames"]-1} |'); sh+=p["add_frames"]; lo=F
A(f'| {lo}-{V1END} | +{sh} | {lo+sh}-{V1END+sh} | |')
A("\n## Build constants\n")
A(f"- TOTAL_DEFAULT = **{TOTAL}** frames (0..{TOTAL-1}), {TOTAL/60:.3f} s.")
A(f"- END_CARD_FROM = **{cta[0]['f0']}**: \"Follow\" (word {cta[0]['i']}) starts at {cta[0]['t0']:.3f} s. The Unlearn History end card owns every frame from here to {TOTAL-1}; no caption word from this frame on unless the Director keeps the CTA caption over the card.")
A("\n## Sections\n")
A("| # | Section | Sentences | Words | First frame | Start s | Last word ends s | End frame | Length s |\n|---|---|---|---|---|---|---|---|---|")
SEC=[("Hook: five weird habits",1,1),("#5 You talk to yourself",2,4),("#4 Your room is a mess",5,8),("#3 You stay up late",9,11),("#2 You overthink everything",12,14),("#1 You enjoy being alone",15,18),("Outro: comments call",19,20),("Call to action (end card)",21,21)]
for k,(name,a,b) in enumerate(SEC):
    ws=[w for w in W if a<=w["sentence"]<=b]
    A(f'| {k+1} | {name} | {a}-{b} | {ws[0]["i"]}-{ws[-1]["i"]} | **{ws[0]["f0"]}** | {ws[0]["t0"]:.3f} | {ws[-1]["t1"]:.3f} | {int(ws[-1]["t1"]*60)} | {ws[-1]["t1"]-ws[0]["t0"]:.2f} |')
A("\nA section boundary is the first frame of its first word; the Director's cut sits on it or up to 2 frames after, never in the gap before.")
A("\n## Stressed word of each line\n")
A("One main stress per sentence (bold), chosen from the meaning and checked against the recording: **A** = the word also stands out acoustically in its sentence (work/prom.py: level, pitch, length; score over 1.5). Other candidate stresses are marked `\"stress\": true` in words.json. I cannot hear: confirm by ear. A hit lands on the frame or up to 2 frames early.\n")
MAIN=NOTES["main_stress"]
A("| Sent. | Line | Main stress (word no.) | Frame | Start s | Voice | Other stressed words (frame) |\n|---|---|---|---|---|---|---|")
for s in range(1,NS+1):
    i=MAIN[str(s)]; w=B[i]
    oth=", ".join(f'{B[int(k)]["w"].strip(",.?")} ({B[int(k)]["f0"]})' for k in ST if B[int(k)]["sentence"]==s and int(k)!=i)
    A(f'| {s} | {lines[s-1]} | **{w["w"].strip(",.?")}** ({i}) | {w["f0"]} | {w["t0"]:.3f} | {"A" if P[str(i)]["score"]>1.5 else ""} | {oth} |')
others=[w for w in W if not w["stress"] and P[str(w["i"])]["score"]>1.5]
A("\nWords the recording stresses that are not on the list: " + (", ".join(f'{w["i"]} {w["w"].strip(",.?")} (f{w["f0"]})' for w in others) or "none") + ".")
A("\n## Gaps of 0.4 s or more (previous word's end to this word's start)\n")
A("| Gap s | Frames | After word | Before word | Next word frame |\n|---|---|---|---|---|")
for a,b in zip(W,W[1:]):
    g=gap[b["i"]]
    if g>=0.4: A(f'| {g:.3f} | {round(g*60)} | {a["i"]} "{a["w"]}" | {b["i"]} "{b["w"]}" | {b["f0"]} |')
A("\n## Words checked by eye but still uncertain\n")
A("| Word | Text | Frame | Why |\n|---|---|---|---|")
for i,why in sorted(U.items(),key=lambda kv:int(kv[0])): A(f'| {i} | {B[int(i)]["w"]} | {B[int(i)]["f0"]} | {why} |')
if not U: A("| - | - | - | none |")
A("\n## How the word times were made\n")
for l in NOTES["method"]: A(l)
A("\n## What the user must listen for (I cannot hear)\n")
for l in NOTES["listen"]: A(l)
open("../timing.md","w",encoding="utf-8").write(open("timing_auto.md",encoding="utf-8").read().rstrip()+"\n"+"\n".join(x)+"\n")
print("ok")
