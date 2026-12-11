# dog_farmer: the front-cut test cannot see a LATE start (whisper drops the fragment of the previous word, so almost every clip
# from t0-0.10 still 'passes'; step_b.json). Acoustic check instead: spectral novelty (log spectrum, 5 ms hop, 30 ms either side)
# in [t0-0.15, t0+0.04]; a boundary clearly stronger than the one at t0 and over 40 ms before it is flagged for the spectrogram.
import json, numpy as np, aio
x,sr=aio.read(__import__("os").environ.get("NARR","narration_v1.wav"),16000)
W=json.load(open(__import__("sys").argv[1] if len(__import__("sys").argv)>1 else "final_words_snap_pass2.json")); CH=json.load(open("chunks.json")); first={ws[0] for ws in CH["ch_words"]}
hop=80; n=400
fr=np.lib.stride_tricks.sliding_window_view(np.pad(x,(n//2,n//2)),n)[::hop]*np.hanning(n)
S=np.log(np.abs(np.fft.rfft(fr,512,axis=1))[:,4:160]**2+1e-8)
lv=10*np.log10((fr**2).mean(1)+1e-12)
K=6
def nov(i): 
    a=S[max(0,i-K):i].mean(0); b=S[i:i+K].mean(0); return np.sqrt(((a-b)**2).mean())
out=[]
for w in W:
    if w["i"] in first or w["i"]==1: continue
    c=int(w["t0"]*sr/hop); cand=range(c-30,c+9)
    v=np.array([nov(i) for i in cand]); best=cand[int(np.argmax(v))]
    at=max(nov(i) for i in range(c-3,c+4))
    d=(best-c)*hop/sr
    if d<-0.04 and v.max()>at*1.25: out.append((w["i"],w["w"],w["t0"],round(d,3),round(float(v.max()/at),2))); print(out[-1])
json.dump(out,open("latecheck.json","w"))
print(len(out),"flagged")
