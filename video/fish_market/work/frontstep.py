# lesson 29 front-cut test, stepping: for each word, cut the clip at t0+o for o in the offsets (in order) and stop at the first clip
# that opens on the word itself (first recognised token = the word or a listed homophone). Writes {i: [offset, text]} (offset None = never clean).
import sys, os, json, re, numpy as np
os.environ["HF_HUB_OFFLINE"]="1"
import aio
from faster_whisper import WhisperModel
x,sr=aio.read("../narration.wav",16000)
W=json.load(open(sys.argv[1])); OUT=sys.argv[2]; offs=[float(v) for v in sys.argv[3].split(",")]; ONLY=[int(v) for v in sys.argv[4].split(",")]
HOMO={"youll":{"youll","you","yule","yall"},"four":{"four","for","4","fore"},"three":{"three","3","free"},"five":{"five","5"},"whos":{"whos","whose","who"},
      "theyre":{"theyre","there","their","they"},"youre":{"youre","your","you","yore"},"unlearn":{"unlearn","unlearned","unlearning","learn"},"too":{"too","to","two","2"},
      "a":{"a","uh","the"},"the":{"the","a"},"it":{"it"},"its":{"its","it's","it"},"are":{"are","our","r"},"for":{"for","four","4"},"ones":{"ones","once","one"},"chose":{"chose","choose","shows"},
      "choose":{"choose","chose","chews"},"dont":{"dont","do"},"in":{"in","and"},"one":{"one","won","1"},"day":{"day","stay"},"sit":{"sit","set"},"thing":{"thing","sing"},
      "who":{"who","whom"},"not":{"not","knot"},"more":{"more","moore"},"you":{"you","u","ya"},"your":{"your","youre","you"},"so":{"so","sew"},"at":{"at"},"and":{"and","an","in"}}
CH=json.load(open("chunks.json")); cend={}
for (a,b),ws in zip(CH["chunks"],CH["ch_words"]):
    for i in ws: cend[i]=b
m=WhisperModel("small.en",device="cpu",compute_type="int8")
n=lambda s: re.sub(r"[^a-z0-9]","",s.lower())
res=json.load(open(OUT)) if os.path.exists(OUT) else {}
for i in ONLY:
    w=W[i-1]; tw=n(w["w"]); ok=HOMO.get(tw,{tw}); res[str(i)]=[None,""]
    for o in offs:
        t=round(w["t0"]+o,3); b=min(t+1.0,cend[i]+0.03)
        seg=np.concatenate([np.zeros(4800),x[int(t*sr):int(b*sr)],np.zeros(4800)]).astype(np.float32)
        s,_=m.transcribe(seg,beam_size=5,condition_on_previous_text=False,vad_filter=False,without_timestamps=True,language="en")
        txt=" ".join(q.text.strip() for q in s); toks=[n(v) for v in txt.split() if n(v)]
        print(i,w["w"],"%+.3f"%o,"|",txt,flush=True)
        if toks and toks[0] in ok: res[str(i)]=[o,txt]; break
    json.dump(res,open(OUT,"w"),indent=0)
