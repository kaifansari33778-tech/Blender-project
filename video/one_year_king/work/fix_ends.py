# Word ends (t1): from the word's start, the first point where the level stays under -50 dBFS for 80 ms (+20 ms tail);
# if no such quiet run before the next word, t1 = next word's start (words run together). Starts (t0) are not touched.
# Needed by apply_pauses.py (a pause goes into a real gap where there is one) and by the timing sheet.
import json, subprocess, numpy as np, sys
SR=48000; src=sys.argv[1] if len(sys.argv)>1 else "../narration.wav"
raw=subprocess.run(["ffmpeg","-v","error","-i",src,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout
x=np.frombuffer(raw,np.float32); H=SR//100
env=20*np.log10(np.sqrt(np.mean(x[:len(x)//H*H].reshape(-1,H)**2,1))+1e-9)
W=json.load(open("final_words_snap.json"))
for k,w in enumerate(W):
    nxt=W[k+1]["t0"] if k+1<len(W) else len(x)/SR
    a=int((w["t0"]+0.05)*100); b=min(int(nxt*100),len(env)); end=nxt
    for j in range(a,b-7):
        if all(env[j:j+8]<-50): end=j/100+0.02; break
    w["t1"]=round(min(end,nxt),3)
json.dump(W,open("final_words_snap.json","w"),indent=0)
g=[(W[k]["i"],W[k]["w"],round(W[k+1]["t0"]-W[k]["t1"],3)) for k in range(len(W)-1) if W[k+1]["t0"]-W[k]["t1"]>=0.04]
print(len(g),"gaps >= 40 ms"); print(g)
# one_year_king: a word that ends a chunk never ends after the chunk's silent run starts (pauses filled with breath at -45..-50 dB)
CH=json.load(open("chunks.json"))
for (a,b),ws in zip(CH["chunks"],CH["ch_words"]):
    w=W[ws[-1]-1]
    if w["t1"]>b: w["t1"]=round(b,3)
json.dump(W,open("final_words_snap.json","w"),indent=0)
