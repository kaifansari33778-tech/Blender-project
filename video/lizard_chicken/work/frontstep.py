# lesson 29 front-cut test, stepping: for each word, cut the clip at t0+o for o in the offsets (in order) and stop at the first clip
# that opens on the word itself (first recognised token = the word or a listed homophone). Writes {i: [offset, text]} (offset None = never clean).
import sys, os, json, re, numpy as np
os.environ["HF_HUB_OFFLINE"]="1"
import aio
from faster_whisper import WhisperModel
x,sr=aio.read(__import__("os").environ.get("NARR","narration_v1.wav"),16000)
W=json.load(open(sys.argv[1])); OUT=sys.argv[2]; offs=[float(v) for v in sys.argv[3].split(",")]; ONLY=[int(v) for v in sys.argv[4].split(",")]
HOMO={"a":{"a","uh","the"},"the":{"the","a"},"his":{"his","is"},"him":{"him","them","em","in"},"dogs":{"dogs","dog","dogs"},"and":{"and","an","in","n"},
      "one":{"one","won","1"},"80":{"80","eighty","80s"},"20":{"20","twenty"},"he":{"he","hey"},"heres":{"heres","here","hears"},"its":{"its","it"},"it":{"it"},
      "in":{"in","and"},"on":{"on"},"for":{"for","four","4"},"too":{"too","to","two"},"their":{"their","there","theyre"},"theyre":{"theyre","there","their"},
      "you":{"you","u","ya"},"your":{"your","youre","you"},"unlearn":{"unlearn","unlearned","unlearning","learn"},"three":{"three","3"},"four":{"four","4","for"},"4":{"4","four","for","4am"},"10":{"10","ten"},"am":{"am","a"},"max":{"max","maxs"},"theo":{"theo","theodore"},"bro":{"bro","brother","bra"},"im":{"im","i"},"lets":{"lets","let"},"whos":{"whos","who"},"youre":{"youre","your","you"},"wont":{"wont","want"},"won":{"won","one","want"},"held":{"held"},"rope":{"rope"},"soon":{"soon"},"heart":{"heart","hard"},"two":{"two","2","to","too"},"ten":{"ten","10"},"eleven":{"eleven","11"},"once":{"once","wants"},"fell":{"fell","fel"},"rule":{"rule","rules"},"hill":{"hill","hills","heal"},"read":{"read","red"},"lie":{"lie","lye","lay"},"lay":{"lay","lei"},"news":{"news"},"free":{"free"},"knew":{"knew","new"},"mans":{"mans","man","men"},"ends":{"ends","ends"},"wide":{"wide","why"},"white":{"white","wide"},"up":{"up"},"get":{"get"},"too":{"too","to","two","2"},"a":{"a","uh","the","an"},"an":{"an","and","a"},"meat":{"meat","meet"},"bit":{"bit","bitten"},
      "bite":{"bite","byte"},"right":{"right","write"},"rain":{"rain","reign"},"bread":{"bread","bred"},"tail":{"tail","tale"},"ate":{"ate","eight","8"},
      "gave":{"gave"},"i":{"i","eye"},"that":{"that"},"by":{"by","buy","bye"},"so":{"so","sew"},"real":{"real","reel"},"bones":{"bones"},"was":{"was"},"didnt":{"didnt","didn"},
      "night":{"night","knight"},"dont":{"dont","do"},"see":{"see","sea"},"its":{"its","it"},"more":{"more","moore"},"value":{"value"},"care":{"care"},"hes":{"hes","his","he"},"lizard":{"lizard","lizards"},"chicken":{"chicken","chickens"},"chickens":{"chickens","chicken"},"cant":{"cant","can"},"theyre":{"theyre","there","their","they"},"whole":{"whole","hole"},"homes":{"homes","home"},"rock":{"rock","rocks"},"rescue":{"rescue"},"wet":{"wet","what"},"worth":{"worth"},"self":{"self","selfworth"},"selfworth":{"selfworth","self"},"went":{"went","when"},"follow":{"follow"},"psychologists":{"psychologists","psychologist"},"blindness":{"blindness"},"betrayal":{"betrayal"},"hero":{"hero"},"where":{"where","were","wear"},"no":{"no","know"},"know":{"know","no"},"our":{"our","are","hour"},"us":{"us"},"we":{"we"},"till":{"till","until"},"until":{"until"}}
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
