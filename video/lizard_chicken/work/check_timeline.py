# lizard_chicken (from friends): checks on the delivered words.json / captions.json against narration.wav and the script (EDITOR.md "Checks")
import json, math, re, subprocess
W=json.load(open("../words.json")); C=json.load(open("../captions.json"))
dur=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","../narration.wav"],capture_output=True,text=True).stdout)
S=open("script.txt").read().split(); ok=lambda c,m: print(("PASS " if c else "FAIL ")+m)
ok(len(W)==len(S) and all(w["w"]==s for w,s in zip(W,S)),"one entry per script word, text identical (%d)"%len(W))
ok(all(b["t0"]>a["t0"] for a,b in zip(W,W[1:])),"start times strictly rising")
ok(all(w["t1"]>w["t0"] for w in W) and all(b["t0"]>=a["t1"] for a,b in zip(W,W[1:])),"ends after starts, no overlaps")
ok(all(w["f0"]==max(0,math.floor((w["t0"]-0.008)*60+1e-9)) for w in W),"frame = floor((t0-0.008)*60) for every word")
ok(C["total_frames"]==math.ceil(round(dur*60,3)),"total frames %d = ceil(%.3f s x 60)"%(C["total_frames"],dur))
ok(W[0]["f0"]<=3,"first word on frame %d"%W[0]["f0"])
cta=[w for w in W if w["sentence"]==max(x["sentence"] for x in W)]
ok(C["end_card_from"]==cta[0]["f0"] and cta[0]["w"]=="Follow","end card frame %d on 'Follow'"%C["end_card_from"])
P=C["phrases"]; cw=[q for p in P for l in p["lines"] for q in l["words"]]
B={w["i"]:w for w in W}
ok(len(cw)==len(W) and all(q["i"]==w["i"] for q,w in zip(cw,W)),"every word captioned once, in order")
late=[(q["i"],q["frame"],B[q["i"]]["f0"]) for q in cw if q["frame"]>B[q["i"]]["f0"]]; early=[(q["i"],B[q["i"]]["f0"]-q["frame"]) for q in cw if B[q["i"]]["f0"]-q["frame"]>2]
ok(not late and not early,"caption word frames on the word, up to 2 early, never late (late %s, >2 early %s)"%(late,early))
gaps=[(a["n"],a["out"],b["in"]) for a,b in zip(P,P[1:]) if a["out"]!=b["in"]]
ok(all(B[[q for l in P[n-1]["lines"] for q in l["words"]][-1]["i"]]["t1"]+1.0<=W[0]["t0"]+999 for n,_,_ in gaps),"blank gaps only where cleared in a >1 s pause: %s"%gaps)
ok(P[-1]["out"]==C["total_frames"],"last phrase runs to the last frame")
ok(all(l["est_width_px"]<=800 for p in P for l in p["lines"]),"every line <= 800 px (widest %d)"%max(l["est_width_px"] for p in P for l in p["lines"]))
red=[q["text"] for q in cw if q["red"]]; big=[l["text"] for p in P for l in p["lines"] if l["scale"]>1]
def oneterm(p):   # one red term per phrase: a single word or adjacent words (LET GO)
    r=[q["i"] for l in p["lines"] for q in l["words"] if q["red"]]; return not r or r==list(range(r[0],r[0]+len(r)))
ok(4<=len(red)<=6 and all(oneterm(p) for p in P),"red words %s (one red term per phrase at most)"%red)
ok(2<=len(big)<=5,"enlarged lines %s"%big)
ok(all(1<=p["n_words"]<=4 and (p["n_words"]>1 or p["text"] in ("WATCHED","WHENEVER")) for p in P),"group sizes: %s"%sorted(set(p["n_words"] for p in P)))
ok(max(b["t0"]-a["t1"] for a,b in zip(W,W[1:]))<=1.25,"no gap over 1.25 s")
ok(all(w["f1"]>w["f0"] for w in W),"every word has at least one frame")
on=C["total_frames"]-sum(b-a for _,a,b in gaps); ok(on/C["total_frames"]>0.94,"captions on %.1f%% of frames"%(100*on/C["total_frames"]))
mx=max((b["t0"]-a["t1"],a["w"]) for a,b in zip(W,W[1:])); print("longest gap %.3f s after %s"%mx)
