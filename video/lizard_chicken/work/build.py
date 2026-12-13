# lizard_chicken (from friends): words.json, words.txt, captions.json, timing.md from final_words_snap.json (locked narration.wav)
import json, re, math, subprocess, os, numpy as np, aio
from PIL import ImageFont
FPS=60; OUT=".."; VER=open("voice_version.txt").read().strip()
UNSURE={int(k):v for k,v in json.load(open("unsure.json")).items()}
MAIN={int(k):v for k,v in json.load(open("stress_main.json")).items()}      # sentence -> word number
STRESS=set(json.load(open("stress_other.json")))|set(MAIN.values())
P=json.load(open("prom.json"))
W=json.load(open("final_words_snap.json"))
dur=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","../narration.wav"],capture_output=True,text=True).stdout)
TOTAL=math.ceil(round(dur*FPS,3)); RAW=88.451
fr=lambda t: max(0,int(math.floor((t-0.008)*FPS+1e-9)))     # 8 ms early bias: never late
norm=lambda w: {'1':'one'}.get(re.sub(r"[^a-z0-9]","",w.lower()),re.sub(r"[^a-z0-9]","",w.lower()))
for w in W: w["f0"]=fr(w["t0"]); w["f1"]=max(w["f0"]+1,int(math.floor(w["t1"]*FPS)))
# stressed vowel: first 10 ms window inside the stressed word that is voiced (energy over 4 kHz under 20%) and within 8 dB of the word's peak
x,sr=aio.read("../narration.wav")
HANDV={150:57.346,194:72.776,232:88.202,85:29.698,88:31.296,90:32.638}   # stressed vowel read on the spectrogram (v1 29.18, 30.78, 32.12 "noth" of another, v1 55.73 'tray', 71.16 'tec', 86.16 'learn', + insert offsets)
LATE_STRESS={85,88,90,150,194,204,232,144,154,192,42,101}   # a-NOTH-er, be-TRAY-al, pro-TECT-ing, self-WORTH, un-LEARN, psy-CHOL-, de-PEND, be-LIEVE, be-SIDE, un-TIL
def vowel(w):
    best=None; rows=[]
    for t in np.arange(w["t0"],w["t1"]-0.01,0.005):
        s=x[int(t*sr):int((t+0.01)*sr)]; S=np.abs(np.fft.rfft(s*np.hanning(len(s))))**2; f=np.fft.rfftfreq(len(s),1/sr)
        rows.append((t,10*np.log10(np.mean(s**2)+1e-20),S[f>4000].sum()/(S.sum()+1e-20)))
    pk=max(r[1] for r in rows)
    if w["i"] in HANDV: return HANDV[w["i"]]
    if w["i"] in LATE_STRESS:   # stress not on the first syllable: the loudest voiced window, walked back to the onset of its syllable
        v=[r for r in rows if r[2]<0.2]; k=max(range(len(v)),key=lambda j:v[j][1]); t=v[k][0]; idx=[r[0] for r in rows].index(t)
        while idx>0 and rows[idx-1][2]<0.2 and rows[idx-1][1]>v[k][1]-6: idx-=1
        return round(rows[idx][0],3)
    for t,l,h in rows:
        if h<0.2 and l>pk-8: return round(t,3)
    return w["t0"]
# ---- captions
font=ImageFont.truetype("/home/user/Blender-project/fonts/ARLRDBD.TTF",100); _ch=font.getbbox("H")[3]-font.getbbox("H")[1]
font=ImageFont.truetype("/home/user/Blender-project/fonts/ARLRDBD.TTF",round(100*42/_ch))   # kit CAPTION_FONT (Linux stand-in) at 42 px capital height
phr=[]; k=0
for line in open("captions_src.txt",encoding="utf8"):
    line=line.strip()
    if not line or line.startswith("#"): continue
    Ph={"n":len(phr)+1,"lines":[]}
    for li,L in enumerate(line.split("/")):
        L=L.strip(); big=L.startswith("^"); L=L.lstrip("^"); words=[]
        for tok in L.split():
            red=tok.startswith("*"); tok=tok.strip("*")
            assert norm(tok)==norm(W[k]["w"]),(tok,W[k]["w"],k)
            W[k]["cap"]=tok; W[k]["phrase"]=Ph["n"]; W[k]["line"]=li+1
            words.append({"i":W[k]["i"],"text":tok,"frame":W[k]["f0"],"t0":W[k]["t0"],"red":red}); k+=1
        kk=1.5 if big else 1.0; wd=sum(font.getlength(q["text"]) for q in words)+(len(words)-1)*(font.getlength(" ")*0.9+12)
        Ph["lines"].append({"text":" ".join(q["text"] for q in words),"scale":kk,"est_width_px":round(wd*kk+10),"words":words})
    phr.append(Ph)
assert k==len(W)
B={w["i"]:w for w in W}
for a,b in zip(phr,phr[1:]+[None]):
    ws=[q for l in a["lines"] for q in l["words"]]
    for u,v in zip(ws,ws[1:]):
        if 0<v["frame"]-u["frame"]<=2: v["frame"]=u["frame"]; v["with_previous"]=True
    a["in"]=ws[0]["frame"]; nxt=b["lines"][0]["words"][0]["frame"] if b else TOTAL
    lastw=B[ws[-1]["i"]]; gap=(B[b["lines"][0]["words"][0]["i"]]["t0"] if b else dur)-lastw["t1"]
    a["out"]=nxt
    if b and gap>1.0:   # caption rule 15: in a pause over a second, clear it (0.4 s after the last word ends)
        a["out"]=int(math.floor((lastw["t1"]+0.4)*FPS)); a["cleared_in_pause"]=True
    a["text"]=" / ".join(l["text"] for l in a["lines"]); a["n_words"]=len(ws); a["sentence"]=B[ws[0]["i"]]["s"]
    a["emphasis"]=[q["text"]+" red" for q in ws if q["red"]]+[l["text"]+" enlarged 1.5x" for l in a["lines"] if l["scale"]>1]
caps={"fps":FPS,"total_frames":TOTAL,"audio":"narration.wav","voice":VER,
 "frame_rule":"frame = floor((t0 - 0.008 s) * 60); a word shows from its frame; the phrase clears on 'out', the same frame the next phrase's first word shows (in a pause over 1 s the phrase clears 0.4 s after its last word ends; listed per phrase as cleared_in_pause)",
 "style":{"case":"capitals","cap_height_px":42,"fill":"white","red":"#f0262c (kit red)","outline_px":6,"centre_x":540,"line1_top_y":1321,"line_pitch_px":68,"pop_frames_scale":[0.80,1.10,1.03,1.00],"enlarged_scale":1.5,"font":"ARLRDBD.TTF (kit CAPTION_FONT)","width_note":"est_width_px measured with fonts/ARLRDBD.TTF (the Linux stand-in the kit resolves) at 42 px capital height, word gap = space x 0.9 + 12 px; limit 800"},
 "end_card_from":None,
 "phrases":[{kk:p[kk] for kk in ("n","sentence","in","out","text","n_words","emphasis","lines")} for p in phr]}
NS=max(w["s"] for w in W); cta=[w for w in W if w["s"]==NS]; caps["end_card_from"]=cta[0]["f0"]
json.dump(caps,open(f"{OUT}/captions.json","w"),indent=1)
json.dump([{"i":w["i"],"w":w["w"],"t0":w["t0"],"t1":w["t1"],"f0":w["f0"],"f1":w["f1"],"sentence":w["s"],"cap":w["cap"],"phrase":w["phrase"],"timing":w["src"],"check":w["i"] in UNSURE,"stress":w["i"] in STRESS} for w in W],open(f"{OUT}/words.json","w"),indent=0)
with open(f"{OUT}/words.txt","w",encoding="utf8") as f:
    f.write(f"Lizard and chicken narration.wav ({VER})  |  {len(W)} words  |  {dur:.3f} s  |  {TOTAL} frames at 60 fps\n")
    f.write("no.  sent  frame   start    end     word            caption        how timed\n")
    for w in W:
        fl=" CHECK IN ROUGH REEL" if w["i"] in UNSURE else ""
        f.write("%3d  s%-3d %5d  %7.3f %7.3f  %-15s %-14s %s%s\n"%(w["i"],w["s"],w["f0"],w["t0"],w["t1"],w["w"],w["cap"],w["src"],fl))
# ---- timing sheet
S={}
for w in W: S.setdefault(w["s"],[]).append(w)
lines=open("script.txt",encoding="utf8").read().strip().split("\n")
pe=json.load(open("pause_edits.json")); NOTES=json.load(open("notes.json"))
md=[]; A=md.append
story=[w for w in W if w["s"]<NS]
A(f"# Lizard and chicken: timing sheet (voice {VER}, locked)\n")
A("Made by the Editor from `narration.wav`. All times are on the prepared file, not on the raw recording. Frames are at 60 fps; frame = floor((start - 0.008 s) x 60), so a word never shows late.\n")
A("**I cannot hear.** Everything here is measured. See the last section for what the user must listen for.\n")
A("## Totals\n")
A(f"- Length: **{dur:.3f} s = {TOTAL} frames** (0..{TOTAL-1}). Raw recording {RAW:.3f} s. The file ends {dur-W[-1]['t1']:.2f} s after the last word.")
A(f"- Words: {len(W)} ({len(story)} story and lesson + {len(cta)} call to action). Sentences: {NS}.")
A(f"- Pace: **{len(W)/dur*60:.0f} words a minute** over the whole file (raw recording {len(W)/RAW*60:.0f}). "+NOTES["pace_note"]+"")
A(f"- First word starts at {W[0]['t0']:.3f} s (frame {W[0]['f0']}).")
A(f"- Story and lesson end (\"...Now you will.\"): {story[-1]['t1']:.3f} s, frame {int(story[-1]['t1']*60)}.")

A(f"- **END CARD: frame {cta[0]['f0']}** = the spoken \"Follow\" (word {cta[0]['i']}, starts {cta[0]['t0']:.3f} s). The Unlearn end card owns every frame from {cta[0]['f0']} (0 to 2 frames later allowed) to the last frame {TOTAL-1}. \"Follow UNLEARN for more stories like this.\" ends {cta[-1]['t1']:.3f} s (frame {int(cta[-1]['t1']*60)}); tail {dur-cta[-1]['t1']:.2f} s.\n")
A("## Sections\n")
A("| # | Section | Sentences | Words | First frame | Start s | Last word ends s | End frame | Length s |\n|---|---|---|---|---|---|---|---|---|")
for n,(name,a,b) in enumerate(NOTES["sections"]):
    ws=[w for w in W if a<=w["s"]<=b]
    A(f'| {n+1} | {name} | {a}-{b} | {ws[0]["i"]}-{ws[-1]["i"]} | **{ws[0]["f0"]}** | {ws[0]["t0"]:.3f} | {ws[-1]["t1"]:.3f} | {int(ws[-1]["t1"]*60)} | {ws[-1]["t1"]-ws[0]["t0"]:.2f} |')
A("\nA section boundary is the first frame of its first word; a cut sits on it or up to 2 frames after, never in the gap before.\n")
A("## Sentences, with the stressed word and its vowel\n")
A("Cut point = the frame of the sentence's first word. Stress = the one main stress of the line, chosen from the meaning and checked on the recording (**A** = it also stands out acoustically in its sentence: work/prom.py level + pitch + length, score over 1.5). Vowel frame = the first voiced 10 ms of the stressed word within 8 dB of its peak (the frame for a hit; a hit lands on it or up to 2 frames early). I cannot hear: confirm the stresses by ear.\n")
A("| # | First-word frame | Start s | End s | End frame | Pause before s | Stressed word (no.) | Word frame | Vowel frame | Voice | Sentence |\n|---|---|---|---|---|---|---|---|---|---|---|")
prev=None; VOW={}
for s in sorted(S):
    ws=S[s]; g="" if prev is None else "%.3f"%(ws[0]["t0"]-prev); i=MAIN[s]; w=B[i]; v=vowel(w); VOW[i]=v
    A("| %d | %d | %.3f | %.3f | %d | %s | **%s** (%d) | %d | **%d** | %s | %s |"%(s,ws[0]["f0"],ws[0]["t0"],ws[-1]["t1"],int(ws[-1]["t1"]*60),g,w["w"].strip(",.?"),i,w["f0"],fr(v),"A" if P[str(i)]["score"]>1.5 else "",lines[s-1]))
    prev=ws[-1]["t1"]
oth=[B[i] for i in sorted(STRESS) if i not in MAIN.values()]
A("\nOther stressed words (frame): "+", ".join(f'{w["i"]} {w["w"].strip(",.?")} ({w["f0"]})' for w in oth)+".")
loud=[w for w in W if w["i"] not in STRESS and P[str(w["i"])]["score"]>1.5]
A("Words the recording stresses that are not on the list: "+(", ".join(f'{w["i"]} {w["w"].strip(",.?")} (f{w["f0"]})' for w in loud) or "none")+".\n")
gaps=sorted([(b["t0"]-a["t1"],a,b) for a,b in zip(W,W[1:])],key=lambda g:-g[0])
A("## Longest silent gaps (word end to next word start; a breath before a word counts as gap)\n")
A("| Gap s | Frames | From s | To s | Between |\n|---|---|---|---|---|")
for g,a,b in gaps[:14]: A("| %.3f | %d | %.3f | %.3f | \"%s\" / \"%s\" |"%(g,round(g*60),a["t1"],b["t0"],a["w"],b["w"]))
A(f"\nLongest gap {gaps[0][0]:.3f} s after \"{gaps[0][1]['w']}\"; next {gaps[1][0]:.3f} s after \"{gaps[1][1]['w']}\". "+NOTES["gap_note"]+"\n")
A("## Voice preparation and the joins\n")
for l in NOTES["voice"]: A(l)
A("\n| # | Kind | Raw time s | Length s | Join at s (narration.wav) | Frame | Between | Pause was s | Pause now s | Why |\n|---|---|---|---|---|---|---|---|---|---|")
J=pe["joins"]; PP=pe["pauses"]
for n,j in enumerate(J):
    p=min(PP,key=lambda p:abs(p["raw_t"]-j["raw_s"]))
    A("| J%d | %s | %.3f | %s%.3f | %.3f | %d | %s | %.3f | %.3f | %s |"%(n+1,j["kind"],j["raw_s"],"+" if j["kind"]=="insert" else "-",j["len_s"],j["tight_s"],int(j["tight_s"]*60),p["between"].replace("|","/"),p["was"],p["now"],p["kind"]))
A(f'\nHead: {pe["head_trim_s"]*1000:.0f} ms of silence removed. Total inserted {sum(j["len_s"] for j in J if j["kind"]=="insert"):.3f} s, total cut {sum(j["len_s"] for j in J if j["kind"]=="cut"):.3f} s. Every other pause is as recorded (pause lengths above are silent runs under -45 dB on the cleaned file, 5 ms windows).\n')
A("## Frames the lead asked for\n")
A("Word frame = the frame the word starts (caption and cut). Vowel frame = the first voiced 10 ms of the word within 8 dB of its peak (the frame for a hit or reveal; land it on this frame or up to 2 early).\n")
A("| Word | No. | Sentence | Start s | Word frame | Vowel frame | Ends s | End frame |\n|---|---|---|---|---|---|---|---|")
for lab,ids in NOTES["asked"]:
    ws=[B[i] for i in ids]; v=vowel(ws[-1]) if len(ws)==1 else vowel(ws[0])
    A(f'| {lab} | {"-".join(str(i) for i in ids)} | {ws[0]["s"]} | {ws[0]["t0"]:.3f} | **{ws[0]["f0"]}** | {fr(v)} | {ws[-1]["t1"]:.3f} | {int(ws[-1]["t1"]*60)} |')
A("\n### The asked phrases word by word\n")
A("| Phrase | Word | No. | Start s | Frame | Vowel frame | Ends s | End frame |\n|---|---|---|---|---|---|---|---|")
for lab,ids in NOTES["asked"]:
    for i in range(ids[0],ids[-1]+1):
        w=B[i]; A(f'| {lab} | {w["w"]} | {i} | {w["t0"]:.3f} | **{w["f0"]}** | {fr(vowel(w))} | {w["t1"]:.3f} | {int(w["t1"]*60)} |')
A("")
A("## Red words: the Artists must back these with a cool or dark field\n")
A("| Red word | No. | Phrase | On screen frames | Why |\n|---|---|---|---|---|")
for p in phr:
    for l in p["lines"]:
        for q in l["words"]:
            if q["red"]: A(f'| {q["text"]} | {q["i"]} | {p["text"]} | {q["frame"]}-{p["out"]} | {NOTES["red_why"][str(q["i"])]} |')
A("\nNo red word may sit over a red, orange or warm-brown field (fish_market lesson: red on a red-orange rug vanished). Keep a cool night sky, a blue phone glow, a shadowed wall or a dark interior behind each one, for the whole span listed.\n")
A("## Caption groups (captions.json has the frame of every word)\n")
A("Capitals, built word by word in place; the phrase clears on the frame the next one starts. `/` = line break. Red = red word; BIG = line at 1.5x.\n")
A("| # | In | Out | Frames | Sent. | Caption | Emphasis | Widest line px (est.) |\n|---|---|---|---|---|---|---|---|")
for p in phr:
    A("| %d | %d | %d | %d | %d | %s | %s | %d |"%(p["n"],p["in"],p["out"],p["out"]-p["in"],p["sentence"],p["text"],"; ".join(p["emphasis"]).replace(" enlarged 1.5x"," BIG")+("" if p.get("cleared_in_pause") else ""),max(l["est_width_px"] for l in p["lines"])))
nred=sum(1 for p in phr for l in p["lines"] for q in l["words"] if q["red"]); nbig=sum(1 for p in phr for l in p["lines"] if l["scale"]>1)
blank=sum(phr[n+1]["in"]-p["out"] for n,p in enumerate(phr[:-1]))+(TOTAL-phr[-1]["out"])
A(f"\n{len(phr)} phrases; {nred} red words; {nbig} enlarged lines; captions on screen on {100*(TOTAL-blank)/TOTAL:.1f}% of frames ({blank} blank frames). "+NOTES["caption_note"]+"\n")
A("## Words checked but still uncertain\n")
A("| Word | Text | Frame | Why |\n|---|---|---|---|")
for i,why in sorted(UNSURE.items()): A(f'| {i} | {B[i]["w"]} | {B[i]["f0"]} | {why} |')
if not UNSURE: A("| - | - | - | none |")
A("\n## How the word times were made\n")
for l in NOTES["method"]: A(l)
A("\n## What the user must listen for (I cannot hear)\n")
for l in NOTES["listen"]: A(l)
open(f"{OUT}/timing.md","w",encoding="utf8").write("\n".join(md)+"\n")
# checks
t=[w["t0"] for w in W]; assert all(b>a for a,b in zip(t,t[1:])); assert all(w["t1"]>w["t0"] for w in W)
fs=[q["frame"] for p in phr for l in p["lines"] for q in l["words"]]; assert all(b>=a for a,b in zip(fs,fs[1:]))
assert all(p["out"]>p["in"] for p in phr)
print("phrases",len(phr),"shortest phrase frames",min(p["out"]-p["in"] for p in phr),"wide lines:",[(l["text"],l["est_width_px"]) for p in phr for l in p["lines"] if l["est_width_px"]>800])
print("short words (<8 frames):",[(w["i"],w["w"],w["f1"]-w["f0"]) for w in W if w["f1"]-w["f0"]<8])
print("TOTAL",TOTAL,dur,"end card",cta[0]["f0"],"vowels",VOW)
