# friends: chunk boundaries = the 41 pauses >= 0.17 s on clean.wav, each named by whisper on the clip either side (edges.py, lesson 31;
# named_pauses.txt). Each is mapped to v1 (clean - head trim) and the longest 1 ms silent run (merged.json) overlapping it is taken.
import json
D=json.load(open("merged.json")); W=D["W"]
allruns=[]
for r in D["runs"]:
    if allruns and r[0]-allruns[-1][1]<0.05: allruns[-1]=(allruns[-1][0],r[1])
    else: allruns.append(tuple(r))
HEAD=json.load(open("pause_edits_v1.json"))["head_trim_s"]
P=[]
for l in open("named_pauses.txt"):
    a,b,rest=l.split(None,2); p,q=[s.strip() for s in rest.split("|")]; P.append((float(a)-HEAD,float(b)-HEAD,p,q))
runs=[]; cut=[]; k=1
for A,B,p,q in P:
    ov=[r for r in allruns if r[1]>A and r[0]<B]
    if not ov: print("NO RUN",A,B,p,q); ov=[(A,B)]
    r=max(ov,key=lambda r:r[1]-r[0]); runs.append(r)
    while not (W[k-1]["w"].strip(",.?:")==p.strip(",.?:") and W[k]["w"].strip(",.?:")==q.strip(",.?:")): k+=1
    flag="" if abs(W[k]["t0"]-r[1])<0.25 else "  <-- recognisers far from the run"
    cut.append(k); print("%.3f-%.3f (%3.0f ms) %-12s| %-10s next word median t0 %.3f%s"%(r[0],r[1],(r[1]-r[0])*1000,p,q,W[k]["t0"],flag)); k+=1
assert all(b[0]>a[1] for a,b in zip(runs,runs[1:]))
END=[r for r in D["runs"] if r[0]>W[-1]["t0"]][-1][0]
starts=[D["runs"][0][1] if D["runs"][0][0]<0.05 else 0.0]+[b for a,b in runs]; ends=[a for a,b in runs]+[END]
bounds=[0]+cut+[len(W)]
ch=[list(range(bounds[i]+1,bounds[i+1]+1)) for i in range(len(bounds)-1)]
json.dump({"chunks":list(zip(starts,ends)),"ch_words":ch},open("chunks.json","w"))
print(len(ch),"chunks; start",starts[0],"end",END)
