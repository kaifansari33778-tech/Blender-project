# front-cut test: transcribe [t, t+1.0 s (inside the chunk)] and check that the clip starts exactly on word i
# exact = first recognised word is word i; frag = something before word i (previous word's tail still in: start is later);
# miss = word i not recognised (cut too late: start is earlier)
import sys, os, json, re, numpy as np
os.environ["HF_HUB_OFFLINE"]="1"
import aio
from faster_whisper import WhisperModel
x,sr=aio.read("../narration.wav",16000)
W=json.load(open(sys.argv[1])); OUT=sys.argv[2]; offs=[float(v) for v in sys.argv[3].split(",")]
ONLY=[int(v) for v in sys.argv[4].split(",")] if len(sys.argv)>4 else None
CH=json.load(open("chunks.json")); cend={}
for (a,b),ws in zip(CH["chunks"],CH["ch_words"]):
    for i in ws: cend[i]=b
m=WhisperModel(os.environ.get("FTM","small.en"),device="cpu",compute_type="int8")
n=lambda s: re.sub(r"[^a-z]","",s.lower())
res=json.load(open(OUT)) if os.path.exists(OUT) else {}
for w in W:
    i=w["i"]
    if ONLY and i not in ONLY: continue
    if not ONLY and i==1: continue
    for o in offs:
        t=round(w["t0"]+o,3); b=min(t+1.0,cend[i]+0.03)
        seg=np.concatenate([np.zeros(4800),x[int(t*sr):int(b*sr)],np.zeros(4800)]).astype(np.float32)
        s,_=m.transcribe(seg,beam_size=5,condition_on_previous_text=False,vad_filter=False,without_timestamps=True,language="en")
        txt=" ".join(q.text.strip() for q in s).replace("NOLID","no lid"); toks=[n(v) for v in txt.split() if n(v)]
        tw=n(w["w"]); nxt=n(W[i]["w"]) if i<len(W) else ""
        if toks and toks[0]==tw: c="exact"
        elif tw in toks[1:3]: c="frag"
        else: c="miss"
        res.setdefault(str(i),{})["%+.3f"%o]=[t,c,txt]
        print(i,w["w"],"%+.3f"%o,c,"|",txt,flush=True)
json.dump(res,open(OUT,"w"),indent=0)
