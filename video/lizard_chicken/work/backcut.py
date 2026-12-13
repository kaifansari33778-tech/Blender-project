# friends: back-cut test (the late-start check lesson 33 asks for). For each word, transcribe the clip that ENDS at its start
# (from max(chunk start, t0-1.2 s) to t0+o). If the start is late, the clip ends with a fragment of the word itself and whisper
# writes it. A pass = the clip's last token is the previous word (or a homophone). Writes {i: [o, text, pass]}.
import sys, os, json, re, numpy as np
os.environ["HF_HUB_OFFLINE"]="1"
import aio
from faster_whisper import WhisperModel
x,sr=aio.read(os.environ.get("NARR","narration_v1.wav"),16000)
W=json.load(open(sys.argv[1])); OUT=sys.argv[2]; offs=[float(v) for v in sys.argv[3].split(",")]; ONLY=[int(v) for v in sys.argv[4].split(",")]
CH=json.load(open("chunks.json")); cst={}
for (a,b),ws in zip(CH["chunks"],CH["ch_words"]):
    for i in ws: cst[i]=a
m=WhisperModel("small.en",device="cpu",compute_type="int8")
n=lambda s: re.sub(r"[^a-z0-9]","",s.lower())
SP={"4":"four","10":"ten","am":"am"}
res=json.load(open(OUT)) if os.path.exists(OUT) else {}
for i in ONLY:
    w=W[i-1]; p=W[i-2]; prev=n(p["w"]); cur=n(w["w"])
    for o in offs:
        t=round(w["t0"]+o,3); a=(t-1.5) if os.environ.get("WIDE") else max(cst[i]-0.02,t-1.2)
        seg=np.concatenate([np.zeros(4800),x[int(a*sr):int(t*sr)],np.zeros(4800)]).astype(np.float32)
        s,_=m.transcribe(seg,beam_size=5,condition_on_previous_text=False,vad_filter=False,without_timestamps=True,language="en")
        txt=" ".join(q.text.strip() for q in s); toks=[n(v) for v in txt.split() if n(v)]
        last=toks[-1] if toks else ""
        ok=last==prev or (prev in ("4","am") and last in ("4am","am","four","4")) or (len(prev)>3 and last.startswith(prev[:4])) or (last!=cur and not cur.startswith(last[:3]) and last not in ("the","a"))
        print(i,w["w"],"%+.3f"%o,"|",txt,"|","pass" if ok else "LATE?",flush=True)
        res[str(i)]=[o,txt,ok]
        if ok: break
    json.dump(res,open(OUT,"w"),indent=0)
