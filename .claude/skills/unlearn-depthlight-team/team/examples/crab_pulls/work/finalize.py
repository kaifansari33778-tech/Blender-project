import json, numpy as np
D=json.load(open("merged.json")); W=D["W"]
MODELS=("small.en","small","medium.en","medium")
F=[json.load(open(f"fa_{m}.json")) for m in MODELS]
chunks=F[0]["chunks"]; chw=F[0]["ch_words"]
first={ws[0]:c for c,ws in zip(chunks,chw)}; last={ws[-1]:c for c,ws in zip(chunks,chw)}
out=[]; spreads=[]
for w in W:
    i=w["i"]; est=[f["t"][str(i)][0] for f in F if str(i) in f["t"]]
    if i in first: t0=first[i][0]; src="acoustic onset"; sp=0.0
    else:
        est=sorted(est); t0=float(np.median(est)); sp=est[-1]-est[0]; src="aligner median of %d"%len(est)
        mid=sorted(est)[1:-1] if len(est)>=4 else est; spreads.append((mid[-1]-mid[0],sp,i,w["w"],est))
    out.append({"i":i,"w":w["w"],"s":w["s"],"t0":t0,"src":src,"spread":round(sp,3),"est":est})
for k,o in enumerate(out):
    i=o["i"]
    o["t1"]=last[i][1] if i in last else out[k+1]["t0"]
# monotonic repair inside chunks
for k in range(1,len(out)):
    if out[k]["t0"]<=out[k-1]["t0"]+0.04:
        print("REPAIR",out[k-1]["i"],out[k-1]["w"],out[k-1]["t0"],out[k]["w"],out[k]["t0"],out[k]["est"])
for o in out: o["t0"]=round(o["t0"],3); o["t1"]=round(o["t1"],3)
json.dump(out,open("final_words_raw.json","w"),indent=0)
sp=np.array([s[1] for s in spreads]); mid=np.array([s[0] for s in spreads])
print("interior words",len(sp),"full spread median %.3f p90 %.3f max %.3f"%(np.median(sp),np.quantile(sp,.9),sp.max()))
print("middle-two spread median %.3f p90 %.3f max %.3f"%(np.median(mid),np.quantile(mid,.9),mid.max()))
print("words with middle-two spread > 0.05:")
for s in sorted(spreads,reverse=True):
    if s[0]>0.05: print("  %3d %-12s mid %.3f full %.3f %s"%(s[2],s[3],s[0],s[1],s[4]))
