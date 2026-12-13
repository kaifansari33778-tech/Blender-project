import json, numpy as np, aio
from align import script, load, align
S=script()
M=[align(S,load(f"asr_{m}.json"))[0] for m in ("small.en","small.en_np")]
x,sr=aio.read(__import__("os").environ.get("NARR","narration_v1.wav"))
hop=int(sr*0.001); win=int(sr*0.004)
cs=np.concatenate([[0],np.cumsum(x*x)])
idx=np.arange(0,len(x)-win,hop)
env=10*np.log10((cs[idx+win]-cs[idx])/win+1e-12)   # 1 ms hop, 4 ms window
TH=-45
sil=env<TH; runs=[]; i=0
while i<len(sil):
    if sil[i]:
        j=i
        while j<len(sil) and sil[j]: j+=1
        if (j-i)>=60: runs.append((i*hop/sr,(j*hop+win)/sr-0.004))   # sound ends at a, starts at b
        i=j
    else: i+=1
W=[]
for i,s in enumerate(S):
    t0s=[m[i]["t0"] for m in M if i in m]; t1s=[m[i]["t1"] for m in M if i in m]
    W.append({"i":i+1,"w":s["w"],"s":s["s"],"t0":float(np.median(t0s)),"t1":float(np.median(t1s)),"spread":max(t0s)-min(t0s),"n":len(t0s),"snap":""})
# acoustic snapping at pauses >= 60 ms: the word whose start is nearest the end of the silence
print(len(runs),"silent runs >=60 ms")
for a,b in runs:
    if a<0.05:  # head
        W[0]["t0"]=b; W[0]["snap"]="onset"; continue
    if b>len(x)/sr-0.02:
        W[-1]["t1"]=a; continue
    L=b-a
    k=min(range(1,len(W)),key=lambda k:abs(W[k]["t0"]-b))
    d=W[k]["t0"]-b
    if abs(d)<=0.12 or (W[k-1]["t1"]>=a-0.12 and W[k]["t0"]<=b+0.12 and W[k]["t0"]>=a-0.05):
        if L>=0.12:
            W[k]["t0"]=b; W[k-1]["t1"]=a; W[k]["snap"]="pause %.0f ms"%(L*1000)
        else:
            # short closure: may be a stop consonant inside or at the start of the word; only clamp into [a,b]
            if a<=W[k]["t0"]<=b+0.03: W[k]["snap"]="closure %.0f ms"%(L*1000)
            W[k]["closure"]=[round(a,3),round(b,3)]
    else:
        print("UNASSIGNED run %.3f-%.3f (%.0f ms) nearest word %d %s t0 %.3f"%(a,b,L*1000,k+1,W[k]["w"],W[k]["t0"]))
for k in range(len(W)-1):
    if W[k]["t1"]>W[k+1]["t0"]: W[k]["t1"]=W[k+1]["t0"]
    if not W[k+1]["t0"]>W[k]["t0"]: print("NUDGE",W[k+1]["w"]); W[k+1]["t0"]=W[k]["t0"]+0.01
json.dump({"runs":runs,"W":W},open("merged.json","w"),indent=0)
for w in W:
    fl=[]
    if w["spread"]>0.07 and not w["snap"].startswith(("pause","onset")): fl.append("MODELS DISAGREE %.0f ms"%(w["spread"]*1000))
    if w["t1"]-w["t0"]<0.133: fl.append("short")
    if w["n"]<2: fl.append("n=%d"%w["n"])
    print("%3d s%-2d %7.3f %7.3f %-13s %-14s %s"%(w["i"],w["s"],w["t0"],w["t1"],w["w"],w["snap"]," ".join(fl)))
