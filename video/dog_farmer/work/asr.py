import sys, json, os
os.environ["HF_HUB_OFFLINE"]="1"; os.environ["HF_HUB_DISABLE_XET"]="1"
from faster_whisper import WhisperModel
import subprocess, numpy as np
src, dst, MODEL = sys.argv[1], sys.argv[2], sys.argv[3]
m = WhisperModel(MODEL, device="cpu", compute_type="int8")
prompt = os.environ.get("PROMPT","A farmer threw a bone into his dog's cage. Psychologists call this hedonic adaptation. Follow UNLEARN for more stories like this.")
raw=subprocess.run(["ffmpeg","-v","error","-i",src,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout
audio=np.frombuffer(raw,dtype=np.float32)
segs, info = m.transcribe(audio, word_timestamps=True, initial_prompt=prompt, beam_size=5, condition_on_previous_text=False, vad_filter=False)
out=[]
for s in segs:
    for w in s.words: out.append({"w":w.word.strip(),"t0":round(w.start,3),"t1":round(w.end,3),"p":round(w.probability,2)})
json.dump(out, open(dst,"w"), indent=0)
print(len(out)); print(" ".join(x["w"] for x in out))
