# Apply the front-cut test (EDITOR mistake 29): where the clip at +0 still opens on the previous word's tail and a later cut opens
# on the word, the start goes 10 ms before that first clean cut. Words that never open cleanly are listed for the zoom sheet.
import json
W=json.load(open("final_words_snap.json")); R={}
for f in ("front_a.json","front_b.json","front_c.json"): R.update(json.load(open(f)))
MAN=json.load(open("manual.json")); moved={}; bad=[]
for k,r in R.items():
    i=int(k); w=W[i-1]
    offs=sorted((float(o),c) for o,(c,_) in r.items())
    ex=[o for o,c in offs if c=="exact" and o>=0]
    if not ex: bad.append((i,w["w"],w["t0"],r)); continue
    o=ex[0]
    if o>0: moved[k]=round(w["t0"]+o-0.01,3)
print(len(moved),"moved:",{k:(W[int(k)-1]["w"],W[int(k)-1]["t0"],v) for k,v in moved.items()})
print(len(bad),"never clean:")
for b in bad: print(" ",b)
json.dump(moved,open("front_moves.json","w"),indent=0)
