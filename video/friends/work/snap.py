import json, re, numpy as np, aio
W=json.load(open("final_words_raw.json"))
x,sr=aio.read(__import__("os").environ.get("NARR","narration_v1.wav"))
hop=48; win=192
cs=np.concatenate([[0],np.cumsum(x*x)]); idx=np.arange(0,len(x)-win,hop)
env=10*np.log10((cs[idx+win]-cs[idx])/win+1e-12)   # index = ms
NOSNAP=re.compile(r"^(\"?[aeiouAEIOU]|st|sp|sk)",re.I)
try: MAN=json.load(open("manual.json"))
except Exception: MAN={}
n=0
EXACT=set(json.load(open("exact.json")))   # dog_farmer: hand-set on the spectrogram (mkmanual.py M), no re-snap
LASTS={ws[-1] for ws in json.load(open("chunks.json"))["ch_words"]}
for k,w in enumerate(W):
    w["raw_t0"]=w["t0"]
    if str(w["i"]) in MAN: 
        e=MAN[str(w["i"])]
        if w["i"] in EXACT: w["t0"]=round(e,3); w["src"]="set by hand on the spectrogram"; continue
        a=max(0,int((e-0.03)*1000)); b=int((e+0.03)*1000); m=a+int(np.argmin(env[a:b]))
        if env[m]<=-42 and env[m:m+60].max()-env[m]>=18:
            j=m
            while j<m+60 and env[j]<env[m]+12: j+=1
            if abs(j/1000-e)<=0.035: e=j/1000
        w["t0"]=round(e,3); w["src"]="front-cut test (first clean clip - 10 ms), onset refined"; continue
    if w["src"].startswith("acoustic"): continue
    if NOSNAP.match(w["w"].strip('"')): continue
    e=w["t0"]; a=int((e-0.03)*1000); b=int((e+0.07)*1000)
    seg=env[a:b]; m=a+int(np.argmin(seg))
    after=env[m:m+80].max()
    if env[m]<=-42 and after-env[m]>=18:
        # onset: first ms after the dip where level has risen 12 dB above the dip floor
        j=m
        while j<m+80 and env[j]<env[m]+12: j+=1
        t=j/1000
        if abs(t-e)>0.004:
            w["t0"]=round(t,3); w["src"]="aligner, then moved to the acoustic onset after a dip (%+.0f ms)"%((t-e)*1000); n+=1
for k in range(len(W)-1):
    if W[k]["src"].startswith("acoustic") and False: pass
    nxt=W[k+1]
    if W[k]["i"] not in LASTS: W[k]["t1"]=nxt["t0"]
bad=[(a["i"],a["w"],a["t0"],b["w"],b["t0"]) for a,b in zip(W,W[1:]) if b["t0"]<a["t0"]+0.05]
print("snapped",n,"too-close pairs",bad)
json.dump(W,open("final_words_snap.json","w"),indent=0)
for w in W:
    if w["t0"]!=w["raw_t0"]: print("%3d %-13s %.3f -> %.3f"%(w["i"],w["w"],w["raw_t0"],w["t0"]))
