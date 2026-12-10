import os,sys,numpy as np; os.environ["HF_HUB_OFFLINE"]="1"
import aio
from faster_whisper import WhisperModel
x,sr=aio.read("clean.wav",16000); m=WhisperModel("medium.en",device="cpu",compute_type="int8")
for t in [float(v) for v in sys.argv[1:]]:
    for a,b,lab in ((t,t+0.7,"after"),(t-0.9,t,"before")):
        seg=np.concatenate([np.zeros(4800),x[int(a*sr):int(b*sr)],np.zeros(4800)]).astype(np.float32)
        s,_=m.transcribe(seg,beam_size=5,condition_on_previous_text=False,without_timestamps=True,language="en")
        print(t,lab,"|"," ".join(q.text.strip() for q in s))
