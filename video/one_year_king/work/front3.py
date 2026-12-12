# front-cut test (EDITOR mistake 29): clip from t0+o to 1 s later (inside the chunk); step o = 0, +30 ms ... until the clip opens on the word.
# also tries -30 ms when 0 is already exact, to see whether the start could be earlier.
import sys, os, json, re, numpy as np
os.environ["HF_HUB_OFFLINE"]="1"
import aio
from faster_whisper import WhisperModel
x,sr=aio.read("../narration.wav",16000)
W=json.load(open("final_words_snap.json")); OUT=sys.argv[1]; lo,hi=int(sys.argv[2]),int(sys.argv[3])
CH=json.load(open("chunks.json")); cend={}
for (a,b),ws in zip(CH["chunks"],CH["ch_words"]):
    for i in ws: cend[i]=b
m=WhisperModel("small.en",device="cpu",compute_type="int8",cpu_threads=2)
n=lambda s: re.sub(r"[^a-z]","",s.lower())
HOM={"two":{"to","too","2"},"too":{"to","two","2"},"to":{"too","two","2"},"one":{"1","won"},"ones":{"once"},"for":{"four","4"},"its":{"it","is"},"hear":{"here"},"deaf":{"death","def"},"second":{"nd"},"his":{"is"},"him":{"hm"},"ears":{"years"},"unlearn":{"unlearned","unlurn"},"sea":{"see"},"by":{"bye","buy"},"boat":{"vote"},"shore":{"sure"},"ill":{"i"},"a":{"the","uh"},"and":{"an","in"}}
def test(i,o):
    w=W[i-1]; t=round(w["t0"]+o,3); b=min(t+1.0,cend[i]+0.03)
    seg=np.concatenate([np.zeros(4800),x[int(t*sr):int(b*sr)],np.zeros(4800)]).astype(np.float32)
    s,_=m.transcribe(seg,beam_size=5,condition_on_previous_text=False,vad_filter=False,without_timestamps=True,language="en")
    txt=" ".join(q.text.strip() for q in s); toks=[n(v) for v in txt.split() if n(v)]; tw=n(w["w"])
    ok=bool(toks) and (toks[0]==tw or toks[0] in HOM.get(tw,()) or (len(tw)>3 and toks[0].startswith(tw[:4])))
    c="exact" if ok else ("frag" if tw in toks[1:3] else "miss")
    return c,txt
res={}
for i in [int(v) for v in os.environ["ONLY"].split(",")]:
    r={}
    for o in (0,0.03,0.06,0.09,0.12,0.15,0.18,0.21):
        c,txt=test(i,o); r["%+.2f"%o]=[c,txt]
        if c=="exact": break
    if r.get("+0.00",[""])[0]=="exact":
        c,txt=test(i,-0.03); r["-0.03"]=[c,txt]
    res[i]=r; print(i,W[i-1]["w"],r,flush=True)
json.dump(res,open(OUT,"w"),indent=0)
