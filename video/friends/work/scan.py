# lesson 27/30 scan: for every word, level in its first 30 ms (start in quiet?), silences > 100 ms inside the word,
# and for chunk-first words the first voiced 10 ms after the start (a breath = noise with no voicing before the word).
import json, sys, numpy as np, aio
W=json.load(open(sys.argv[1] if len(sys.argv)>1 else "final_words_snap.json"))
x,sr=aio.read(__import__("os").environ.get("NARR","narration_v1.wav"),16000)
def lev(a,b): s=x[int(a*sr):int(b*sr)]; return 10*np.log10(np.mean(s**2)+1e-20)
def voiced(t):
    s=x[int(t*sr):int(t*sr)+480]; f=s-s.mean(); ac=np.correlate(f,f,"full")[479:]; 
    return ac[40+int(np.argmax(ac[40:200]))]/(ac[0]+1e-12)>0.5 and lev(t,t+0.03)>-40
CH=json.load(open("chunks.json")); first={ws[0] for ws in CH["ch_words"]}
for w in W:
    l=lev(w["t0"],w["t0"]+0.03); fl=[]
    if l<-40: fl.append("START IN QUIET %.0f dB"%l)
    t=w["t0"]+0.03; run=0; mx=0
    while t<w["t1"]-0.01:
        if lev(t,t+0.01)<-45: run+=0.01; mx=max(mx,run)
        else: run=0
        t+=0.01
    if mx>0.1: fl.append("SILENCE %.0f ms inside"%(mx*1000))
    if w["i"] in first:
        t=w["t0"]
        while t<w["t0"]+0.4 and not voiced(t): t+=0.005
        fl.append("chunk start; first voicing +%.0f ms; levels 0-30/30-60/60-90 ms: %.0f %.0f %.0f"%((t-w["t0"])*1000,lev(w["t0"],w["t0"]+.03),lev(w["t0"]+.03,w["t0"]+.06),lev(w["t0"]+.06,w["t0"]+.09)))
    if fl: print("%3d %-10s %.3f  %s"%(w["i"],w["w"],w["t0"]," | ".join(fl)))
