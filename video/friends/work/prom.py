# acoustic prominence per word: peak level (30 ms RMS), peak pitch (autocorrelation, voiced frames only), length;
# z-scored inside each sentence and summed. Writes prom.json {i: score}. Used only to support the Editor's stress marks.
import json, numpy as np, aio, sys
W=json.load(open(sys.argv[1] if len(sys.argv)>1 else "final_words_snap.json"))
x,sr=aio.read(__import__("os").environ.get("NARR","narration_v1.wav"),16000)
def feats(a,b):
    seg=x[int(a*sr):int(b*sr)]; L=[];F=[]
    for k in range(0,max(1,len(seg)-480),80):
        fr=seg[k:k+480]; 
        if len(fr)<480: break
        r=np.sqrt((fr*fr).mean()); L.append(20*np.log10(r+1e-9))
        f=fr-fr.mean(); ac=np.correlate(f,f,"full")[479:]; den=ac[0]+1e-12
        lag=40+int(np.argmax(ac[40:200])); v=ac[lag]/den
        if v>0.55 and r>0.01: F.append(sr/lag)
    return (max(L) if L else -90),(np.percentile(F,90) if len(F)>=2 else np.nan)
R=[]
for w in W:
    lv,f0=feats(w["t0"],w["t1"]); R.append((lv,f0,w["t1"]-w["t0"]))
S={}
for w,r in zip(W,R): S.setdefault(w["s"],[]).append((w["i"],r))
out={}
for s,L in S.items():
    a=np.array([r for _,r in L],float)
    def z(c):
        v=a[:,c]; m=np.nanmean(v); sd=np.nanstd(v)+1e-9; return np.nan_to_num((v-m)/sd)
    sc=z(0)+z(1)+0.7*z(2)
    for (i,_),q,r in zip(L,sc,a): out[i]={"score":round(float(q),2),"peak_db":round(float(r[0]),1),"f0":None if np.isnan(r[1]) else round(float(r[1])),"dur":round(float(r[2]),3)}
json.dump(out,open("prom.json","w"),indent=0)
for w in W:
    o=out[w["i"]]; print("%3d s%-2d %-12s %5.2f %6.1f dB %5s Hz %.2f s %s"%(w["i"],w["s"],w["w"],o["score"],o["peak_db"],o["f0"],o["dur"],"*" if o["score"]>1.5 else ""))
