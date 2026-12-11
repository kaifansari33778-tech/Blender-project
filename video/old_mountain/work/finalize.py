# crow_resentment: only small.en is on this machine. Start = chunk start (acoustic, after a silent run) for the first word of each chunk,
# else the chunked forced alignment (fa_small.en). The two free-running small.en transcripts (with / without prompt) are kept as a cross-check.
import json, numpy as np
from align import script, load, align
D=json.load(open("merged.json")); W=D["W"]; S=script()
F=json.load(open("fa_small.en.json")); chunks=F["chunks"]; chw=F["ch_words"]
A=[align(S,load(f))[0] for f in ("asr_small.en.json","asr_small.en_np.json")]
first={ws[0]:c for c,ws in zip(chunks,chw)}; last={ws[-1]:c for c,ws in zip(chunks,chw)}
out=[]
for w in W:
    i=w["i"]; fa=F["t"][str(i)][0]; asr=[a[i-1]["t0"] for a in A]
    if i in first: t0=first[i][0]; src="acoustic onset (end of the silent run)"
    else: t0=fa; src="forced alignment (small.en, chunked)"
    out.append({"i":i,"w":w["w"],"s":w["s"],"t0":round(t0,3),"src":src,"fa":fa,"asr":asr,"dis":round(max(abs(fa-q) for q in asr),3)})
for k,o in enumerate(out):
    o["t1"]=round(last[o["i"]][1] if o["i"] in last else out[k+1]["t0"],3)
for k in range(1,len(out)):
    if out[k]["t0"]<=out[k-1]["t0"]+0.04: print("REPAIR",out[k-1]["i"],out[k-1]["w"],out[k-1]["t0"],out[k]["w"],out[k]["t0"])
json.dump(out,open("final_words_raw.json","w"),indent=0)
print("words where fa and both transcripts differ by > 80 ms:")
for o in out:
    if o["dis"]>0.08 and o["i"] not in first: print("  %3d %-12s fa %.3f asr %s"%(o["i"],o["w"],o["fa"],o["asr"]))
