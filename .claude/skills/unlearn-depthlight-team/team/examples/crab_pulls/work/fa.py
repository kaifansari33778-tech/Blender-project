import sys, json, os, re, numpy as np
os.environ["HF_HUB_OFFLINE"]="1"
import aio
from faster_whisper import WhisperModel
from faster_whisper.tokenizer import Tokenizer
from faster_whisper.audio import pad_or_trim
MODEL=sys.argv[1]; LIMIT=int(sys.argv[2]) if len(sys.argv)>2 else 10**9
D=json.load(open("merged.json")); W=D["W"]; runs=[r for r in D["runs"] if r[1]-r[0]>=0.12]
x,sr=aio.read("../narration.wav",16000)
dur=len(x)/sr
CH=json.load(open(sys.argv[3] if len(sys.argv)>3 else "chunks.json")); chunks=[tuple(c) for c in CH["chunks"]]; ch_words=CH["ch_words"]
OUTF=sys.argv[4] if len(sys.argv)>4 else f"fa_{MODEL}.json"
SPOKEN={"200":"two hundred","60":"sixty","300":"three hundred","25":"twenty five","40":"forty","500":"five hundred","100":"a hundred"}
import unicodedata
def pieces(w):
    w=SPOKEN.get(w.strip(".,?!"),w); w=unicodedata.normalize("NFKD",w).encode("ascii","ignore").decode(); w=w.replace("-"," "); w=re.sub(r"[^A-Za-z0-9' ]","",w); return [p.strip("'") for p in w.split()]
m=WhisperModel(MODEL,device="cpu",compute_type="int8")
tok=Tokenizer(m.hf_tokenizer,m.model.is_multilingual,task="transcribe",language="en")
ONLY=set(int(v) for v in os.environ.get("ONLY","").split(",") if v)
out={k:v for k,v in json.load(open(OUTF))["t"].items()} if ONLY else {}
for k,((a,b),ws) in enumerate(zip(chunks,ch_words)):
    if k>=LIMIT: break
    if ONLY and k not in ONLY: continue
    PAD=0.30
    seg=x[max(0,int((a-0.02)*sr)):int((b+0.02)*sr)]
    off=max(0,int((a-0.02)*sr))/sr-PAD
    audio=np.concatenate([np.zeros(int(PAD*sr)),seg,np.zeros(int(PAD*sr))]).astype(np.float32)
    feats=m.feature_extractor(audio); nf=feats.shape[-1]
    enc=m.encode(pad_or_trim(feats)[None] if hasattr(feats,"shape") else feats)
    pcs=[pieces(W[i-1]["w"]) for i in ws]
    text=" "+" ".join(p for pc in pcs for p in pc)
    ids=tok.encode(text)
    res=m.find_alignment(tok,[ids],enc,nf)[0]
    res=[r for r in res if r["word"].strip() and r["tokens"][0]<tok.eot]
    exp=sum(len(p) for p in pcs)
    if len(res)!=exp:
        print("PIECE MISMATCH chunk",k,text,[r["word"] for r in res]); continue
    j=0
    for i,pc in zip(ws,pcs):
        out[str(i)]=[round(float(res[j]["start"])+off,3),round(float(res[j+len(pc)-1]["end"])+off,3)]; j+=len(pc)
    print(k,"%.3f-%.3f"%(a,b),text,"|"," ".join("%.2f"%out[str(i)][0] for i in ws),flush=True)
json.dump({"chunks":chunks,"ch_words":ch_words,"t":out},open(OUTF,"w"))
