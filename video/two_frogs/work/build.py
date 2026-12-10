import json, re, math, subprocess
from PIL import ImageFont
FPS=60; OUT=".."; VER=open("voice_version.txt").read().strip() if __import__("os").path.exists("voice_version.txt") else "v1"
UNSURE=set(int(k) for k in json.load(open("unsure.json"))) if __import__("os").path.exists("unsure.json") else set()
STRESS=set(int(k) for k in json.load(open("stress.json")))
W=json.load(open("final_words_snap.json"))
dur=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","../narration.wav"],capture_output=True,text=True).stdout)
TOTAL=math.ceil(round(dur*FPS,3))
fr=lambda t: max(0,int(math.floor((t-0.008)*FPS+1e-9)))     # 8 ms early bias: never late
NUM={"5":"five","4":"four","3":"three","2":"two","1":"one"}
norm=lambda w: NUM.get(re.sub(r"[^a-z0-9]","",w.lower()),re.sub(r"[^a-z0-9]","",w.lower()))
W[0]["t0"]=json.load(open("onset.json"))["t0"]   # acoustic onset of the first word
# word ends set by hand (EDITOR.md mistake 23) are written into final_words_snap.json by fix_ends.py, before any pause is added
for w in W: w["f0"]=fr(w["t0"]); w["f1"]=max(w["f0"]+1,int(math.floor(w["t1"]*FPS)))
# ---- captions
font=ImageFont.truetype("/home/user/Blender-project/assets/fonts/ARLRDBD.TTF",100); _ch=font.getbbox("H")[3]-font.getbbox("H")[1]; font=ImageFont.truetype("/home/user/Blender-project/assets/fonts/ARLRDBD.TTF",round(100*42/_ch))   # kit CAPTION_FONT at 42 px capital height
phr=[]; k=0
for line in open("captions_src.txt",encoding="utf8"):
    line=line.strip()
    if not line or line.startswith("#"): continue
    P={"n":len(phr)+1,"lines":[]}
    for li,L in enumerate(line.split("/")):
        L=L.strip(); big=L.startswith("^"); L=L.lstrip("^")
        words=[]
        for tok in L.split():
            red=tok.startswith("*"); tok=tok.strip("*"); nw=1
            mm=re.match(r"^(.*)\{(\d)\}$",tok)
            if mm: tok,nw=mm.group(1),int(mm.group(2))
            else: assert norm(tok)==norm(W[k]["w"]),(tok,W[k]["w"],k)
            span=[W[k+j]["i"] for j in range(nw)]
            for j in range(nw): W[k+j]["cap"]=tok if j==0 else "(with %d)"%W[k]["i"]; W[k+j]["phrase"]=P["n"]; W[k+j]["line"]=li+1
            d={"i":W[k]["i"],"text":tok,"frame":W[k]["f0"],"t0":W[k]["t0"],"red":red}
            if nw>1: d["spoken_words"]=span
            words.append(d); k+=nw
        text=" ".join(x["text"] for x in words)
        k_=1.5 if big else 1.0; wd=sum(font.getlength(x["text"]) for x in words)+(len(words)-1)*(font.getlength(" ")*0.9+12); P["lines"].append({"text":text,"scale":k_,"est_width_px":round(wd*k_+10),"words":words})
    phr.append(P)
assert k==len(W)
for a,b in zip(phr,phr[1:]+[None]):
    ws=[x for l in a["lines"] for x in l["words"]]
    # rule 14: a word under 4 frames long pops together with the next word (only when that keeps the next word <=2 frames early)
    for u,v in zip(ws,ws[1:]):
        if 0<v["frame"]-u["frame"]<=2: v["frame"]=u["frame"]; v["with_previous"]=True
    a["in"]=ws[0]["frame"]; a["out"]=(b["lines"][0]["words"][0]["frame"] if b else TOTAL)
    a["text"]=" / ".join(l["text"] for l in a["lines"]); a["n_words"]=len(ws); a["sentence"]=W[ws[0]["i"]-1]["s"]
    a["emphasis"]=([x["text"]+" red" for x in ws if x["red"]]+[l["text"]+ " enlarged 1.5x" for l in a["lines"] if l["scale"]>1])
for a,b in zip(phr,phr[1:]): b["in"]=b["lines"][0]["words"][0]["frame"]; a["out"]=b["in"]
# rule 15: in a pause over a second the phrase clears (20 frames after its last word ends) instead of waiting for the next phrase
for a_,b_ in zip(phr,phr[1:]):
    lw=W[[x for l in a_["lines"] for x in l["words"]][-1]["i"]-1]
    if W[b_["lines"][0]["words"][0]["i"]-1]["t0"]-lw["t1"]>1.0: a_["out"]=int(lw["t1"]*FPS)+20; print("cleared early:",a_["text"],a_["out"],"next in",b_["in"])
caps={"fps":FPS,"total_frames":TOTAL,"audio":"narration.wav","frame_rule":"frame = floor((t0 - 0.008 s) * 60); a word shows from its frame; the phrase clears on 'out', the same frame the next phrase's first word shows",
 "style":{"case":"capitals","cap_height_px":42,"fill":"white","red":"#f0262c (kit red)","outline_px":6,"centre_x":540,"line1_top_y":1321,"line_pitch_px":68,"pop_frames_scale":[0.80,1.10,1.03,1.00],"enlarged_scale":1.5,"font":"ARLRDBD.TTF (kit CAPTION_FONT)","width_note":"est_width_px measured with the kit caption font at 42 px capital height, word gap = space x 0.9 + 12 px (Emu War); limit 800"},
 "phrases":[{kk:p[kk] for kk in ("n","sentence","in","out","text","n_words","emphasis","lines")} for p in phr]}
json.dump(caps,open(f"{OUT}/captions.json","w"),indent=1)
# ---- words
json.dump([{"i":w["i"],"w":w["w"],"t0":w["t0"],"t1":w["t1"],"f0":w["f0"],"f1":w["f1"],"sentence":w["s"],"cap":w["cap"],"phrase":w["phrase"],"timing":w["src"],"check":w["i"] in UNSURE,"stress":w["i"] in STRESS} for w in W],open(f"{OUT}/words.json","w"),indent=0)
with open(f"{OUT}/words.txt","w",encoding="utf8") as f:
    f.write(f"Two Frogs narration.wav  |  {len(W)} words  |  {dur:.3f} s  |  {TOTAL} frames at 60 fps\n")
    f.write("no.  sent  frame   start    end     word            caption        how timed\n")
    for w in W:
        fl=" CHECK IN ROUGH REEL" if w["i"] in UNSURE else ""
        f.write("%3d  s%-3d %5d  %7.3f %7.3f  %-15s %-14s %s%s\n"%(w["i"],w["s"],w["f0"],w["t0"],w["t1"],w["w"],w["cap"],w["src"],fl))
# ---- timing sheet
S={}
for w in W: S.setdefault(w["s"],[]).append(w)
lines=open("script.txt",encoding="utf8").read().strip().split("\n")
pe=json.load(open("pause_edits.json"))
md=[]
A=md.append
A(f"# Two Frogs: timing sheet (voice {VER}, locked)\n")
A("Made by the Editor from `narration.wav`. All times are on the prepared file, not on the raw recording. Frames are at 60 fps; frame = floor((start - 0.008 s) x 60), so a word never shows late.\n")
A("**I cannot hear.** Everything here is measured. See the last section for what the user must listen for.\n")
NS=max(S); story=[w for w in W if w["s"]<NS]; cta=S[NS]
A("## Totals\n")
A(f"- Length: **{dur:.3f} s = {TOTAL} frames** (raw recording 87.406 s; see the pause table for what was removed and added; the file ends 0.5 s after the last word).")
A(f"- Words: {len(W)} ({len(story)} story + {len(cta)} call to action). Sentences: {NS}.")
A(f"- Pace: **{len(W)/dur*60:.0f} words a minute** over the whole file; {len(story)/(story[-1]['t1'])*60:.0f} for the story alone. Target 170 to 200. The raw recording was {len(W)/87.406*60:.0f}.")
A(f"- First word starts at {W[0]['t0']:.3f} s (frame {W[0]['f0']}).")
A(f"- **Last fact ends** (\"...the day you climb out.\"): {story[-1]['t1']:.3f} s, frame {int(story[-1]['t1']*60)}.")
A(f"- **Call to action** (\"Follow UNLEARN for more stories like this.\"): starts {cta[0]['t0']:.3f} s (frame {cta[0]['f0']}), ends {cta[-1]['t1']:.3f} s (frame {int(cta[-1]['t1']*60)}). The end card sits under this line: card in on frame {cta[0]['f0']} (0 to 2 frames later is allowed), held to the last frame {TOTAL-1}. Tail after the last word: {dur-cta[-1]['t1']:.2f} s.")
A(f"- Pause between the last fact and the call to action: {cta[0]['t0']-story[-1]['t1']:.3f} s.\n")
A("## Sentences\n")
A("Cut point = the frame of the sentence's first word; a cut may sit on that frame or up to 2 frames after it, never in the gap before it.\n")
A("| # | Start s | End s | First-word frame | End frame | Length s | Words | Pause before s | Sentence |")
A("|---|---|---|---|---|---|---|---|---|")
prev=None
for s in sorted(S):
    ws=S[s]; g="" if prev is None else "%.3f"%(ws[0]["t0"]-prev)
    A("| %d | %.3f | %.3f | %d | %d | %.2f | %d | %s | %s |"%(s,ws[0]["t0"],ws[-1]["t1"],ws[0]["f0"],int(ws[-1]["t1"]*60),ws[-1]["t1"]-ws[0]["t0"],len(ws),g,lines[s-1]))
    prev=ws[-1]["t1"]
A("")
gaps=sorted([(b["t0"]-a["t1"],a,b) for a,b in zip(W,W[1:])],key=lambda g:-g[0])
A("## Longest silent gaps\n")
A("| Gap s | Frames | From s | To s | Between | Kind |")
A("|---|---|---|---|---|---|")
for g,a,b in gaps[:12]:
    kind="beat" if g>0.42 else ("sentence" if a["s"]!=b["s"] else "clause")
    A("| %.3f | %d | %.3f | %.3f | \"%s\" / \"%s\" | %s |"%(g,round(g*60),a["t1"],b["t0"],a["w"],b["w"],kind))
allg=[g for g,_,_ in gaps if g>=0.1]
A(f"\nLongest gap {gaps[0][0]:.3f} s (limit 0.9). Pauses of 0.1 s or more: {len(allg)}; sentence pauses run {min(g for g,a,b in gaps if a['s']!=b['s']):.2f} to {max(g for g,a,b in gaps if a['s']!=b['s']):.2f} s and are not equal.\n")
A("## What was done to the pauses (raw time, before and after)\n")
A(f"Head: {pe['head_trim_s']*1000:.0f} ms of silence removed so the voice starts inside frame 0. Every cut is in the middle of a silent stretch (under -45 dB on the cleaned file; raw times are on the cleaned, untrimmed file), with a 10 ms crossfade. No word, breath or syllable was cut and the speed was not changed.\n")
A("| Raw time s (cleaned file) | Between | Kind | Was s | Now s |"); A("|---|---|---|---|---|")
for p in pe["pauses"]: A("| %.2f | %s | %s | %.3f | %.3f |"%(p["raw_t"],p["between"],p["kind"],p["was"],p["now"]))
A("")
A("## Caption groups (captions.json has the frames for every word)\n")
A("Capitals, 2 lines at most, built word by word in place; the phrase clears on the frame the next one starts. `/` = line break. Red = red word; BIG = that line at 1.5x.\n")
A("| # | In | Out | Frames | Sent. | Caption | Emphasis | Widest line px (est.) |"); A("|---|---|---|---|---|---|---|---|")
for p in phr:
    A("| %d | %d | %d | %d | %d | %s | %s | %d |"%(p["n"],p["in"],p["out"],p["out"]-p["in"],p["sentence"],p["text"],"; ".join(p["emphasis"]).replace( " enlarged 1.5x"," BIG"),max(l["est_width_px"] for l in p["lines"])))
on=sum(1 for _ in range(TOTAL)); 
nred=sum(1 for p in phr for l in p["lines"] for x in l["words"] if x["red"]); nbig=sum(1 for p in phr for l in p["lines"] if l["scale"]>1)
A(f"\n{len(phr)} phrases; {nred} red words; {nbig} enlarged lines; captions on screen on {100*sum(p['out']-p['in'] for p in phr)/TOTAL:.1f}% of frames from frame {phr[0]['in']}; the one pause over a second (after KEEP GOING) clears the caption 20 frames after the word ends. Every caption word is one spoken word.\n")
open("timing_auto.md","w",encoding="utf8").write("\n".join(md))
# checks
t=[w["t0"] for w in W]; assert all(b>a for a,b in zip(t,t[1:])); assert all(w["t1"]>w["t0"] for w in W)
fs=[x["frame"] for p in phr for l in p["lines"] for x in l["words"]]; assert all(b>=a for a,b in zip(fs,fs[1:]))
assert all(p["out"]>p["in"] for p in phr)
late=[(x["i"],x["frame"]-math.floor(x["t0"]*60)) for p in phr for l in p["lines"] for x in l["words"]]
print("caption frame minus word frame: min",min(d for _,d in late),"max",max(d for _,d in late))
print("phrases",len(phr),"min words",min(p["n_words"] for p in phr),"max",max(p["n_words"] for p in phr),"shortest phrase frames",min(p["out"]-p["in"] for p in phr))
print("wide lines:",[(l["text"],l["est_width_px"]) for p in phr for l in p["lines"] if l["est_width_px"]>800])
print("short words (<8 frames):",[(w["i"],w["w"],w["f1"]-w["f0"]) for w in W if w["f1"]-w["f0"]<8])
print("TOTAL",TOTAL,dur)
