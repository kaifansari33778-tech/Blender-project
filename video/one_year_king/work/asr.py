import sys, json, os, wave, subprocess, numpy as np
os.environ["HF_HUB_OFFLINE"]="1"
from faster_whisper import WhisperModel
src, dst, MODEL = sys.argv[1], sys.argv[2], sys.argv[3]
tmp=dst+".16k.wav"
subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-ac","1","-ar","16000","-c:a","pcm_s16le",tmp],check=True)
with wave.open(tmp) as f: audio=np.frombuffer(f.readframes(f.getnframes()),dtype=np.int16).astype(np.float32)/32768.0
os.remove(tmp)
m = WhisperModel(MODEL, device="cpu", compute_type="int8")
prompt = "In one kingdom, anyone could become king. Follow Unlearn for more stories like this."
segs, info = m.transcribe(audio, word_timestamps=True, initial_prompt=prompt, beam_size=5, condition_on_previous_text=False, vad_filter=False, language="en")
out=[]
for s in segs:
    for w in s.words:
        out.append({"w":w.word.strip(),"t0":round(w.start,3),"t1":round(w.end,3),"p":round(w.probability,2)})
json.dump(out, open(dst,"w"), indent=0)
print(len(out)); print(" ".join(x["w"] for x in out))
