# dog_farmer: words that open on a stop (b d g p t k c q) and have a quiet run (< -40 dB, >= 30 ms, 2 ms hop) starting within
# their first 220 ms: the aligner put the start on the previous word's tail and the closure; the audible start is the burst.
import json, numpy as np, aio, sys
x,sr=aio.read(__import__("os").environ.get("NARR","narration_v1.wav"),16000)
W=json.load(open(sys.argv[1] if len(sys.argv)>1 else "final_words_snap_pass1.json"))
h=32; win=96; cs=np.concatenate([[0],np.cumsum(x*x)]); idx=np.arange(0,len(x)-win,h)
env=10*np.log10((cs[idx+win]-cs[idx])/win+1e-12)
q=env<-40; runs=[]; i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        if (j-i)*h/sr>=0.03: runs.append((i*h/sr,(j*h+win)/sr-win/sr/2))
        i=j
    else: i+=1
out={}
for k,w in enumerate(W[:-1]):
    if w["w"][0].lower() not in "bdgptkcq": continue
    nx=W[k+1]["t0"]
    for a,b in runs:
        if w["t0"]-0.01<=a<w["t0"]+0.22 and b<nx-0.03:
            out[w["i"]]=[round(a,3),round(b,3)]
            print("%3d %-10s t0 %.3f  quiet %.3f-%.3f (%3.0f ms)  -> burst %.3f (%+.0f ms)"%(w["i"],w["w"],w["t0"],a,b,(b-a)*1000,b,(b-w["t0"])*1000)); break
json.dump(out,open("closures.json","w"))
