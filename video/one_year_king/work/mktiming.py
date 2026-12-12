# timing.md = timing_auto.md (build.py) + the Editor's notes for one_year_king, numbers read from words.json / captions.json
import json, numpy as np, aio
W=json.load(open("../words.json")); B={w["i"]:w for w in W}
C=json.load(open("../captions.json")); TOTAL=C["total_frames"]
U=json.load(open("unsure.json")); P=json.load(open("prom.json")); NOTES=json.load(open("notes.json"))
PE=json.load(open("pause_edits.json"))
x,sr=aio.read("../narration.wav")
NS=max(w["sentence"] for w in W); cta=[w for w in W if w["sentence"]==NS]
lines=open("script.txt",encoding="utf8").read().strip().split("\n")
def vowel(w):
    # stressed-vowel nucleus: the 30 ms window of highest level inside the word (vowel energy peak)
    a,b=int(w["t0"]*sr),int(w["t1"]*sr); h=int(0.005*sr); L=int(0.03*sr)
    best=max(range(a,max(a+1,b-L),h),key=lambda s:np.mean(x[s:s+L]**2))
    t=(best+L/2)/sr; return t,int(t*60)
x_=[]; A=x_.append
A("\n## Voice lock\n")
A("- Voice **v1 is locked** (work/voice_version.txt). Every frame number in this sheet, words.json and captions.json is on narration.wav v1 (a copy is kept untouched as work/narration_v1.wav). Any change to the voice means every timing after it is redone.")
A("- Chain (work/clean_chain.txt): high-pass 80 Hz, light de-ess, 2:1 compressor from -22 dB, second 2:1 compressor from -24 dB (slow), +10.5 dB, limiter at -2.4 dB; then the pause edits (work/tighten.py, lead's headline beats and the Memer's P1-P3 included) on the cleaned file; then two-pass loudnorm on the two-channel file, second pass **linear** (offset -0.03 dB; no time shift, checked by cross-correlation). No noise reduction: the recording is clean (room floor about -84 to -94 dB).")
A(f"- Measured on narration.wav (stereo, 48 kHz, 24-bit): **{NOTES['lufs']}**. The raw file read -14.5 LUFS stereo, true peak -0.5 dBTP, range 3.4 LU.")
A("- No speed change. No word, syllable or breath was cut; three breath-filled gaps were left as recorded rather than cut into ('day, | a', 'anymore. | It', 'time, | that's').")
A("\n## Build constants\n")
A(f"- TOTAL_DEFAULT = **{TOTAL}** frames (0..{TOTAL-1}), {TOTAL/60:.3f} s.")
A(f"- END_CARD_FROM = **{cta[0]['f0']}**: \"Follow\" (word {cta[0]['i']}) starts at {cta[0]['t0']:.3f} s. The UNLEARN end card owns every frame from here to {TOTAL-1}. captions.json still carries the call-to-action pages (FOLLOW UNLEARN / FOR MORE / STORIES LIKE THIS) from this frame; the Director decides whether they show over the card (EDITOR.md: no caption from the card's first frame unless kept on purpose).")
A("\n## Sections\n")
A("| # | Section | Sentences | Words | First frame | Start s | Last word ends s | Last frame (before next section) | Frames | Length s |\n|---|---|---|---|---|---|---|---|---|---|")
SEC=NOTES["sections"]
for k,(name,a,b) in enumerate(SEC):
    ws=[w for w in W if a<=w["sentence"]<=b]
    nxt=[w for w in W if w["sentence"]==b+1]; last=(nxt[0]["f0"]-1) if nxt else TOTAL-1
    A(f'| {k+1} | {name} | {a}-{b} | {ws[0]["i"]}-{ws[-1]["i"]} | **{ws[0]["f0"]}** | {ws[0]["t0"]:.3f} | {ws[-1]["t1"]:.3f} | {last} | {last-ws[0]["f0"]+1} | {(last-ws[0]["f0"]+1)/60:.2f} |')
A("\nA section owns the frames from its first word's frame to the frame before the next section's first word (the pause belongs to the section it follows). The Director's cut sits on the first frame or up to 2 frames after it, never in the gap before.")
A("\n## Stressed vowels per line\n")
A("For each line: the stressed words (main stress in bold), each with the word's start frame and the frame of its stressed vowel (the 30 ms energy peak inside the word = the vowel nucleus). Hits, pops and nods land on the vowel frame or up to 2 frames early. Chosen from the meaning and checked against the recording: **A** = the word also stands out acoustically in its sentence (work/prom.py: level, pitch, length; score over 1.5). I cannot hear: confirm by ear.\n")
A("| Sent. | Line | Main stress: word no., start frame, **vowel frame** | Other stresses: word (start f / vowel f) |\n|---|---|---|---|")
ST=NOTES["stress"]
for s in range(1,NS+1):
    ids=ST[str(s)]; i=ids[0]; w=B[i]; t,f=vowel(w)
    oth=", ".join(f'{B[k]["w"].strip(",.?!")} ({B[k]["f0"]} / {vowel(B[k])[1]})' for k in ids[1:])
    A(f'| {s} | {lines[s-1]} | **{w["w"].strip(",.?!")}** ({i}) f{w["f0"]}, vowel **{f}** {"A" if P[str(i)]["score"]>1.5 else ""} | {oth} |')
others=[w for w in W if not w["stress"] and P[str(w["i"])]["score"]>1.5]
A("\nWords the recording stresses that are not on the list: " + (", ".join(f'{w["i"]} {w["w"].strip(",.?!")} (f{w["f0"]})' for w in others) or "none") + ".")
A("\n## Pause joins (every edit to the voice, frames on the final file)\n")
A("Every join is a 10 ms crossfade inside room tone (level at the join given). Shortened = one join where a stretch of silence was removed. Lengthened = room tone (the quietest 60 ms of that same pause, repeated) inserted: two joins, the tone runs between them. Kept = untouched.\n")
A("| # | Between | Kind | Gap was s (silent run) | Now s | Edit | Join frame(s) | Join level dB |\n|---|---|---|---|---|---|---|---|")
n=0
for p in PE["pauses"]:
    if p["op"]=="kept" and "BEAT" not in p["kind"] and "Memer" not in p["kind"]: continue
    n+=1; j=p.get("joins_s_in_tight",[])
    jf=" / ".join(f"{int(t*60)} ({t:.3f} s)" for t in j) or "-"
    A(f'| {n} | {p["between"].replace(" | "," / ")} | {p["kind"]} | {p["was"]:.3f} | {p["now"]:.3f} | {p["op"]} | {jf} | {p.get("join_db","")} |')
A(f'\nHead: {PE["head_trim_s"]*1000:.0f} ms of silence removed before the first word. Tail: 0.5 s after the last word, 50 ms fade.')
A("\n## Words still uncertain (check in the rough reel)\n")
A("| Word | Text | Frame | Why |\n|---|---|---|---|")
for i,why in sorted(U.items(),key=lambda kv:int(kv[0])): A(f'| {i} | {B[int(i)]["w"]} | {B[int(i)]["f0"]} | {why} |')
if not U: A("| - | - | - | none |")
A("\n## How the word times were made\n")
for l in NOTES["method"]: A(l)
A("\n## What the user must listen for (I cannot hear)\n")
for l in NOTES["listen"]: A(l)
open("../timing.md","w",encoding="utf-8").write(open("timing_auto.md",encoding="utf-8").read().rstrip()+"\n"+"\n".join(x_)+"\n")
print("ok")
