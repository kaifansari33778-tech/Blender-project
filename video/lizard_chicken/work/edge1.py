# edges.py for hand-picked pauses: python edge1.py a,b a,b ...
import os, sys, numpy as np, aio
os.environ["HF_HUB_OFFLINE"]="1"; os.environ["HF_HUB_DISABLE_XET"]="1"
from faster_whisper import WhisperModel
x,sr=aio.read(os.environ.get("SRC","clean.wav"),16000)
m=WhisperModel("small.en",device="cpu",compute_type="int8")
def tr(t0,t1):
    seg=np.concatenate([np.zeros(4800),x[int(t0*sr):int(t1*sr)],np.zeros(4800)]).astype(np.float32)
    s,_=m.transcribe(seg,beam_size=5,condition_on_previous_text=False,vad_filter=False,without_timestamps=True,language="en")
    return " ".join(q.text.strip() for q in s)
for p in sys.argv[1:]:
    a,b=map(float,p.split(","))
    for L in (0.6,1.0): print("%.3f %.3f L%.1f | ...%s || %s..."%(a,b,L,tr(a-L,a+0.02),tr(b-0.02,b+L)),flush=True)
