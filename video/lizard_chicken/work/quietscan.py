# friends: a quiet run (< -40 dB, >= 50 ms, 5 ms hop) that ends 15-250 ms AFTER a word's start means the start sits on the
# previous word's tail or in a pause (Soon | never: 260 ms early). Lists every such word for the spectrogram.
import json, numpy as np, aio, os, sys
x,sr=aio.read(os.environ.get("NARR","narration_v1.wav"),16000)
W=json.load(open(sys.argv[1] if len(sys.argv)>1 else "final_words_snap.json"))
h=80; win=160; cs=np.concatenate([[0],np.cumsum(x*x)]); idx=np.arange(0,len(x)-win,h)
env=10*np.log10((cs[idx+win]-cs[idx])/win+1e-12)
q=env<-40; runs=[]; i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        if (j-i)*h/sr>=0.05: runs.append((i*h/sr,(j*h+win)/sr-0.005))
        i=j
    else: i+=1
for k,w in enumerate(W[1:],1):
    for a,b in runs:
        if w["t0"]+0.015<b<w["t0"]+0.25 and a<w["t0"]+0.2:
            print("%3d %-12s t0 %.3f  quiet %.3f-%.3f  ends %+4.0f ms after t0   prev %s"%(w["i"],w["w"],w["t0"],a,b,(b-w["t0"])*1000,W[k-1]["w"]))
print("--- late scan: a quiet run ends 50-300 ms BEFORE the start, after the previous word began, with sound in between")
for k,w in enumerate(W[1:],1):
    pv=W[k-1]
    c=[(a,b) for a,b in runs if pv["t0"]+0.05<a and w["t0"]-0.30<b<w["t0"]-0.05]
    if c:
        a,b=c[-1]; print("%3d %-12s t0 %.3f  quiet %.3f-%.3f ends %4.0f ms before t0   prev %s %.3f"%(w["i"],w["w"],w["t0"],a,b,(w["t0"]-b)*1000,pv["w"],pv["t0"]))
