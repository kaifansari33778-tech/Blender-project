# lesson 31: name every pause >= 0.17 s by transcribing the 0.9 s clip before it and after it (whisper on the clip only)
import os, re, numpy as np, aio, json
os.environ["HF_HUB_OFFLINE"]="1"; os.environ["HF_HUB_DISABLE_XET"]="1"
from faster_whisper import WhisperModel
x,sr=aio.read("clean.wav",16000)
m=WhisperModel("small.en",device="cpu",compute_type="int8")
R=[]
for l in open("pauses_clean.txt").read().split("\n")[1:]:
    p=l.split()
    if len(p)<3: continue
    a,b,L=map(float,p[:3])
    if L<0.17 or a<0.1 or b>92.2: continue
    def tr(t0,t1):
        seg=np.concatenate([np.zeros(4800),x[int(t0*sr):int(t1*sr)],np.zeros(4800)]).astype(np.float32)
        s,_=m.transcribe(seg,beam_size=5,condition_on_previous_text=False,vad_filter=False,without_timestamps=True,language="en")
        return " ".join(q.text.strip() for q in s)
    before=tr(a-1.0,a+0.02); after=tr(b-0.02,b+1.0)
    print("%7.3f %7.3f %.3f | ...%s || %s..."%(a,b,L,before,after),flush=True)
    R.append([a,b,before,after])
json.dump(R,open("edges.json","w"),indent=0)
