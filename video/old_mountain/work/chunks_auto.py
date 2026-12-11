# chunk boundaries: every silent run >= 0.18 s of the locked file, named by the words either side from the raw pause map + punctuation
# (tighten.py table); each name is checked against the recognisers' median start of the next word (within 0.25 s of the run end).
import json, re
D=json.load(open("merged.json")); W=D["W"]; allruns0=[r for r in D["runs"] if r[0]>0.05 and r[0]<W[-1]["t0"]]
allruns=[]                                     # Army: runs split by a blip under 50 ms (breath tail, click) are one pause
for r in allruns0:
    if allruns and r[0]-allruns[-1][1]<0.05: allruns[-1]=(allruns[-1][0],r[1])
    else: allruns.append(tuple(r))
src=open("tighten.py",encoding="utf-8").read(); T=re.findall(r'^\s*([\d.]+):\("[^"]*","([^"]*)"',src,re.M)
SKIP=set()
pairs=[p for t,p in sorted(T,key=lambda x:float(x[0])) if p not in SKIP]
# each named pause -> the silent run (>= 60 ms) nearest the recognisers' boundary between its two words
# dog_farmer: each named pause is mapped from clean.wav to narration.wav by the exact insert table (pause_edits.json), then the
# longest 1 ms silent run overlapping it is taken (the recognisers' word boundaries drift; "Then, | one" fell on the previous run)
PE=json.load(open("pause_edits.json")); HEAD=PE["head_trim_s"]; INS=[(j["raw_s"],j["len_s"]) for j in PE["joins"]]
mp=lambda t: t-HEAD+sum(L for r,L in INS if r<=t)
raw=[]
for l in open("pauses_clean.txt").read().split("\n")[1:]:
    p=l.split()
    if len(p)>=3: raw.append((float(p[0]),float(p[1])))
TT=sorted(float(t) for t,p in T)
runs=[]
for t in TT:
    a,b=min(raw,key=lambda r:0 if r[0]<=t<=r[1] else 9); ins=[L for r,L in INS if a<r<b]
    A,B=mp(a),mp(b)+(sum(ins) if ins else 0)-(sum(ins) if ins else 0)
    B=mp(b)
    ov=[r for r in allruns if r[1]>A and r[0]<B]
    if not ov: print("NO RUN",t,a,b,A,B,[r for r in allruns0 if r[1]>A-0.3 and r[0]<B+0.3]); ov=[(A,B)]
    runs.append(max(ov,key=lambda r:r[1]-r[0]))
for pr,r in zip(pairs,runs): print(pr,r)
assert all(b[0]>a[1] for a,b in zip(runs,runs[1:]))
print(len(runs),"named pauses matched")
cut=[]; k=1
for r,pair in zip(runs,pairs):
    p,q=[x.strip() for x in pair.split("|")]
    while not (W[k-1]["w"].strip(",.?")==p.strip(",.?") and W[k]["w"].strip(",.?")==q.strip(",.?")): k+=1
    flag="" if abs(W[k]["t0"]-r[1])<0.25 else "  <-- recognisers far from the run"
    cut.append(k); print("%.3f-%.3f (%3.0f ms) %-12s| %-12s next word median t0 %.3f%s"%(r[0],r[1],(r[1]-r[0])*1000,p,q,W[k]["t0"],flag)); k+=1
END=[r for r in D["runs"] if r[0]>W[-1]["t0"]][-1][0]
starts=[0.0]+[b for a,b in runs]; ends=[a for a,b in runs]+[END]
bounds=[0]+cut+[len(W)]
ch=[list(range(bounds[i]+1,bounds[i+1]+1)) for i in range(len(bounds)-1)]
json.dump({"chunks":list(zip(starts,ends)),"ch_words":ch},open("chunks.json","w"))
print(len(ch),"chunks; end",END)
