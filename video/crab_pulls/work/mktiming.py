# timing.md = timing_auto.md (build.py) + the Editor's notes for crab_pulls, numbers read from words.json
import json
W=json.load(open("../words.json")); B={w["i"]:w for w in W}
C=json.load(open("../captions.json")); TOTAL=C["total_frames"]
U=json.load(open("unsure.json")); P=json.load(open("prom.json"))
NS=max(w["sentence"] for w in W); cta=[w for w in W if w["sentence"]==NS]
gap={b["i"]:round(b["t0"]-a["t1"],3) for a,b in zip(W,W[1:])}
x=[]; A=x.append
A("\n## Voice lock\n")
A("- Voice **v2 is locked** (work/voice_version.txt, 2026-12-09). Every frame number in this sheet, words.json and captions.json is on narration.wav v2. v1 is kept untouched as work/narration_v1.wav (with work/final_words_snap_v1.json, words_v1.json, captions_v1.json, timing_v1.md). Any change to the voice means all timings after it are redone.")
A("- v2 = v1 plus four pauses of room tone asked for in the Memer's plan (meme_plan.md section 5), made with work/apply_pauses.py from work/pauses.json. No other sample changed (checked: outside the four inserts v2 is v1 sample for sample).")
A("- Chain of v1 (work/clean_chain.txt): high-pass 80 Hz, light de-ess, 2:1 compressor from -22 dB, +5.8 dB, limiter at -3.0 dB; then the pause edits (work/tighten.py), then two-pass loudnorm on the two-channel file, second pass **linear**. v2 adds only the inserts, so there is no new loudness pass.")
A("- Measured on narration.wav v2 (stereo, 48 kHz, 24-bit): **-14.0 LUFS (loudnorm -14.02, ebur128 -14.0), true peak -1.8 dBTP, loudness range 2.3 LU** (v1: -14.01, -1.8, 2.0). The raw file read -16.6 LUFS mono (about -13.6 stereo) with a -0.5 dB peak, already gated (floor about -90 dB).")
A("- No speed change. The tighten pass only shortened pauses (table above); v2 inserts the four below.")
A("\n## Pauses inserted for voice v2 (room tone)\n")
A("Each pause sits on a frame boundary inside the silent gap after the word: the frame the plan asked for when the 60 ms around it is room tone (under -85 dB), otherwise the nearest frame that is. The room tone at that point is repeated, with 10 ms crossfades at both joins (the same joins as the tighten pass). Inserted level -86 to -88 dB; the largest sample step at any join is -78 dB, smaller than the steps in the v1 silence nearby. No breath was split from its word: the only breath in these gaps (before \"When\", from v1 47.51 s, 207 ms before the word) stays after the insert, joined to its word.\n")
A("| Pause | After word | Between | Asked v1 frame | Placed v1 frame | Added | Tone level | Gap v1 s | Gap v2 s | Why |\n|---|---|---|---|---|---|---|---|---|---|")
PA=json.load(open("pauses_applied.json"))
for p in PA: A(f'| {p["id"]} | {p["after_word"]} | {p["between"]} | {p["asked_v1_frame"]} | **{p["at_v1_frame"]}** | {p["add_frames"]} f ({p["add_frames"]/60:.2f} s) | {p["tone_db"]} dB | {p["v1_gap_s"]:.3f} | {p["v2_gap_s"]:.3f} | {p["why"]} |')
A(f'\nTotal added: {sum(p["add_frames"] for p in PA)} frames ({sum(p["add_frames"] for p in PA)/60:.3f} s). P3 went in at v1 frame 1491, not 1486: frames 1486-1490 are the decaying tail of "goes." (-76 to -88 dB), and tone inserted there would make a level step. P2 (after "top.") was not applied.')
A("\n## v1-to-v2 frame map\n")
A("v2 frame = v1 frame + shift. Exact for every frame (the inserts sit on frame boundaries); the inserted frames have no v1 frame.\n")
A("| v1 frames | Shift | v2 frames | Inserted v2 frames (room tone) |\n|---|---|---|---|")
lo=0; sh=0
for p in PA:
    F=p["at_v1_frame"]; A(f'| {lo}-{F-1} | +{sh} | {lo+sh}-{F-1+sh} | |'); A(f'| ({p["id"]}, {p["add_frames"]} f) | | | {F+sh}-{F+sh+p["add_frames"]-1} |'); sh+=p["add_frames"]; lo=F
A(f'| {lo}-3958 | +{sh} | {lo+sh}-{3958+sh} | |')
A("\nOne difference from the plan's table: v1 frames 1486-1490 shift +18, not +42, because P3 sits at 1491. No word, caption or cut lies in those five frames (\"goes.\" ends at v1 1478, \"None\" starts at v1 1494), so every word-anchored frame in the plan converts with the plan's table as written. Plan frames that point into those five frames (\"hold to the end of P3\") should be re-anchored on \"None\" (v2 frame 1536).")
A("\n## Build constants\n")
A(f"- TOTAL_DEFAULT = **{TOTAL}** frames (0..{TOTAL-1}), {TOTAL/60:.3f} s.")
A(f"- END_CARD_FROM = **{cta[0]['f0']}**: \"Follow\" (word {cta[0]['i']}) starts at {cta[0]['t0']:.3f} s. The Unlearn History end card owns every frame from here to {TOTAL-1}.")
A("\n## Sections\n")
A("| # | Section | Sentences | Words | First frame | Start s | Last word ends s | End frame | Length s |\n|---|---|---|---|---|---|---|---|---|")
SEC=[("Hook: the bucket with no lid",1,3),("The climb: crabs pull each other down",4,8),("The fisherman's line",9,10),("The turn: people do the same",11,19),("The lesson",20,21),("The moral",22,23),("Call to action (end card)",24,24)]
for k,(name,a,b) in enumerate(SEC):
    ws=[w for w in W if a<=w["sentence"]<=b]
    A(f'| {k+1} | {name} | {a}-{b} | {ws[0]["i"]}-{ws[-1]["i"]} | **{ws[0]["f0"]}** | {ws[0]["t0"]:.3f} | {ws[-1]["t1"]:.3f} | {int(ws[-1]["t1"]*60)} | {ws[-1]["t1"]-ws[0]["t0"]:.2f} |')
A("\n## Candidate stressed words (for the Memer)\n")
A("Marked `\"stress\": true` in words.json. Chosen from the script's meaning (the punch, the contrast, the turn) and checked against the voice: **A** = the word also stands out in the recording (loudness, pitch and length against its own sentence, work/prom.py, score over 1.5). I cannot hear; the voice's real stress must be confirmed by ear. Frame = the word's caption frame; a hit lands on it or up to 2 frames early.\n")
A("| Word | Text | Frame | Start s | Gap before s | Voice | Sentence |\n|---|---|---|---|---|---|---|")
for w in W:
    if w["stress"]:
        A(f'| {w["i"]} | {w["w"].strip(",.?")} | {w["f0"]} | {w["t0"]:.3f} | {gap.get(w["i"],0):.3f} | {"A" if P[str(w["i"])]["score"]>1.5 else ""} | {w["sentence"]} |')
others=[w for w in W if not w["stress"] and P[str(w["i"])]["score"]>1.5]
A("\nWords the recording stresses that are not on the list (the voice leans on them; mostly openers and names): " + ", ".join(f'{w["i"]} {w["w"].strip(",.?")} (f{w["f0"]})' for w in others) + ".")
A("\n## Gaps of 0.4 s or more (gap = previous word's end to this word's start)\n")
A("| Gap s | Frames | After word | Before word | Next word frame | Next word stressed? |\n|---|---|---|---|---|---|")
G=[(gap[b["i"]],a,b) for a,b in zip(W,W[1:])]
for g,a,b in G:
    if g>=0.4: A(f'| {g:.3f} | {round(g*60)} | {a["i"]} "{a["w"]}" | {b["i"]} "{b["w"]}" | {b["f0"]} | {"yes" if b["stress"] else "no"} |')
A("\nGaps of 0.4 s or more **before a stressed word**: " + "; ".join(f'"{b["w"].strip(",.?")}" (word {b["i"]}, frame {b["f0"]}, {g:.3f} s)' for g,a,b in G if g>=0.4 and b["stress"]) + ".")
A("\nFor reference, the next longest gaps (0.30 to 0.39 s), where a picture could also use a little more room:\n")
A("| Gap s | Frames | After word | Before word | Next word frame | Next word stressed? |\n|---|---|---|---|---|---|")
for g,a,b in sorted(G,key=lambda t:-t[0]):
    if 0.30<=g<0.4: A(f'| {g:.3f} | {round(g*60)} | {a["i"]} "{a["w"]}" | {b["i"]} "{b["w"]}" | {b["f0"]} | {"yes" if b["stress"] else "no"} |')
IN=[(g,a,b) for g,a,b in G if a["sentence"]==b["sentence"]]; mx=max(IN,key=lambda t:t[0])
A("\nFour pauses were inserted for v2 (above). Inside sentences the longest gap is " + f'{mx[0]:.3f} s ("{mx[1]["w"]} / {mx[2]["w"]}"); the shortest sentence pause is ' + f'{min(g for g,a,b in G if a["sentence"]!=b["sentence"]):.3f} s.')
A("\n## Words checked by eye but still uncertain\n")
A("| Word | Text | Frame | Why |\n|---|---|---|---|")
for i,why in sorted(U.items(),key=lambda kv:int(kv[0])): A(f'| {i} | {B[int(i)]["w"]} | {B[int(i)]["f0"]} | {why} |')
A("\n## How the word times were made\n")
A("1. Text: the approved script (190 words). Three recognisers on the locked file (small.en, medium.en, medium) all read it word for word; the raw-file medium pass read \"grab them\" once, and two short clip tests with medium and medium.en read \"grab him\", so the script stands.")
A("2. Pauses named from the raw pause map plus punctuation; the file cut into 41 chunks at those pauses (\"reading, | saving,\" is not a chunk boundary: its 120 ms pause is under 60 ms of silence after loudness). Chunk starts = the acoustic onset at the end of the silence.")
A("3. Inside chunks: median of four forced alignments (small.en, small, medium.en, medium), then snapped to an acoustic onset after a dip where there is one.")
A("4. New this video, **front-cut test** (work/fronttest.py): the clip from the word's start to 1 s later is transcribed; if the previous word's tail is still heard (\"and catches\", \"is crabs\"), the start is too early, and the cut is moved by 30 ms steps until the clip opens on the word. 41 words moved 20 to 110 ms later, one (\"him\", word 51) 40 ms earlier.")
A("5. Breaths: seven chunk starts opened on a breath (quiet broadband noise, no voicing). Six moved to the voicing: \"A\" (16) +126 ms, \"Then\" (43) +167 ms, \"and\" (73) +149 ms, \"When\" (138) +181 ms, \"not\" (159) +113 ms, \"And\" (172) +109 ms. \"Three\" (60) and \"Who\" (107) open on their own th and h and stay.")
A("6. Word ends from the level (work/fix_ends.py).")
A("\n## What the user must listen for (I cannot hear)\n")
A("- The four inserted pauses (v2 times): \"watch. / One\" (about 11.1 s), \"goes. / None\" (25.2 s), \"now? / That's\" (45.7 s), \"bucket. / When\" (48.4 s). Each should sound like the same room going quiet a little longer: no click, hum, hiss change or dropout at either edge, and the breath before \"When\" still leads into the word.")
A("- The pause edits: every shortened pause is listed above. Listen that no join sounds clipped, most of all \"top. / A man\", \"watch. / One\", \"down. / He\", \"in. / People\" and \"going. / Follow\".")
A("- The tone after the light de-ess and 2:1 compression: no lisp, no pumping. Once on a phone speaker, once on earbuds.")
A("- The six words in the uncertain table, against their captions in the rough reel.")
A("- Whether the stressed words above are the ones the voice really leans on.")
open("../timing.md","w",encoding="utf-8").write(open("timing_auto.md",encoding="utf-8").read().rstrip()+"\n"+"\n".join(x)+"\n")
print("ok")
