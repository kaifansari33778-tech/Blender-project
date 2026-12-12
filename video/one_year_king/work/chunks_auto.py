# chunk boundaries: every silent run >= 0.18 s of the locked file, named by the words either side from the raw pause map + punctuation
# (tighten.py table); each name is checked against the recognisers' median start of the next word (within 0.25 s of the run end).
import json, re
D=json.load(open("merged.json")); W=D["W"]; allruns0=[r for r in D["runs"] if r[0]>0.05 and r[0]<W[-1]["t0"]]
allruns=[]                                     # Army: runs split by a blip under 50 ms (breath tail, click) are one pause
for r in allruns0:
    if allruns and r[0]-allruns[-1][1]<0.05: allruns[-1]=(allruns[-1][0],r[1])
    else: allruns.append(tuple(r))
T=[(p["raw_t"],p["between"]) for p in json.load(open("pause_edits.json"))["pauses"]]
# short pauses kept as recorded and not in the tighten table: named here so the aligners get a chunk edge (raw times on clean.wav)
T+=[(1.20,"kingdom, | anyone"),(4.38,"king | ever"),(12.08,"year, | he"),(12.65,"have | anything"),(19.68,"boat | took"),
    (23.81,"there | alone."),(26.20,"there | ever"),(34.05,"partying, | trying"),(37.62,"came, | he"),(39.05,"boat, | crying,"),
    (40.07,"and | begging"),(42.95,"year, | a"),(46.80,"day, | he"),(51.93,"Instead, | every"),(52.86,"morning, | he"),
    (63.15,"day, | the"),(65.38,"shore, | waiting"),(80.80,"palace, | I"),(95.56,"youth, | your"),(96.47,"energy, | your")]
SKIP=set()
# one_year_king: runs the 1 ms map misses (a breath at -48 dB fills them); taken from the 5 ms map (pauses.py) on narration.wav
FORCE={"shore, | waiting":(64.910,65.005)}
pairs=[p for t,p in sorted(T) if p not in SKIP]
# each named pause -> the silent run (>= 60 ms) nearest the recognisers' boundary between its two words
runs=[]; k=1
for pair in pairs:
    p,q=[x.strip() for x in pair.split("|")]
    while not (W[k-1]["w"]==p and W[k]["w"]==q): k+=1
    m=(W[k-1]["t1"]+W[k]["t0"])/2
    near=[r for r in allruns if abs((r[0]+r[1])/2-m)<0.35]   # Army: the longest run near the boundary (the recognisers drift 100-250 ms here)
    r=max(near,key=lambda r:r[1]-r[0]) if near else min(allruns,key=lambda r:abs((r[0]+r[1])/2-m))
    if pair in FORCE: r=FORCE[pair]
    runs.append(r); k+=1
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
