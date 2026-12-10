# transcribe clips [a,b] of the locked file to test where a word boundary lies
import sys, os, numpy as np
os.environ["HF_HUB_OFFLINE"]="1"
import aio
from faster_whisper import WhisperModel
x,sr=aio.read("../narration.wav",16000)
m=WhisperModel(os.environ.get("CTM","medium.en"),device="cpu",compute_type="int8")
for spec in sys.argv[1:]:
    a,b=map(float,spec.split(":"))
    seg=np.concatenate([np.zeros(8000),x[int(a*sr):int(b*sr)],np.zeros(8000)]).astype(np.float32)
    s,_=m.transcribe(seg,beam_size=5,condition_on_previous_text=False,vad_filter=False,without_timestamps=True)
    print(spec, "|", " ".join(t.text.strip() for t in s), flush=True)
