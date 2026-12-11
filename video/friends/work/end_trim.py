# after fix_ends.py: a word end that still runs over a silence (< -45 dB for 80 ms, 10 ms windows; breaths after the gain sit above -50)
# is pulled back to the start of that silence + 20 ms. Starts are not touched.
import json, numpy as np, aio
x,sr=aio.read(__import__("os").environ.get("NARR","narration_v1.wav"),16000)
lev=lambda t: 10*np.log10(np.mean(x[int(t*sr):int((t+0.01)*sr)]**2)+1e-20)
W=json.load(open("final_words_snap.json"))
for w in W:
    t=w["t0"]+0.08
    while t<w["t1"]-0.08:
        if all(lev(t+k*0.01)<-45 for k in range(8)): print(w["i"],w["w"],w["t1"],"->",round(t+0.02,3)); w["t1"]=round(t+0.02,3); break
        t+=0.01
json.dump(W,open("final_words_snap.json","w"),indent=0)
