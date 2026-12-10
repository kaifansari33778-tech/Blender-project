# Pause edits on clean.wav (two_frogs). Each named silent run (under -45 dB, 5 ms windows, on the CLEANED file) is set to its target.
# Shorten: remove one stretch from inside the run, placed where the two join points are quietest, 40 ms clear of both edges
#          (the word's tail and any breath before the next word stay). One 10 ms crossfade.
# Lengthen: insert repeated room tone (the quietest 60 ms of that run) at the quietest point of the run, 10 ms crossfade in and out.
# Writes tight.wav (mono 48 k), pause_edits.json (every join with its time in the new file).
import aio, numpy as np, json
x,sr=aio.read("clean.wav")
win=int(sr*0.005); n=len(x)//win
env=20*np.log10(np.sqrt((x[:n*win].reshape(n,win)**2).mean(1))+1e-9)
def run_at(t):
    i=int(round(t/0.005))+2
    assert env[i]<-45,(t,env[i])
    a=i
    while a>0 and env[a-1]<-45: a-=1
    b=i
    while b<n and env[b]<-45: b+=1
    return a*win,b*win
B="BEAT (asked by the lead)"
T={ 2.405:("clause","forest | and",0.26),
 4.790:(B,"pit. | The",0.80),
 7.890:("sentence","down. | It",0.34),
 9.200:("clause","deep, | way",0.26),
 10.745:("clause","deep, | and",0.24),
 12.305:("clause, before the shouted line","shouting, | you'll",0.30),
 13.925:("sentence inside the shouting, kept","out. | Stop",None),
 16.815:("sentence inside the shouting, kept","strength. | It's",None),
 19.035:(B,"up. | The",0.80),
 21.230:("clause","them | and",0.24),
 23.325:("sentence","word. | He",0.36),
 24.770:("sentence","jumping. | He",0.32),
 26.495:("clause","mud | and",0.26),
 28.185:(B+", the turn","eyes. | But",0.85),
 30.675:("sentence","going. | He",0.34),
 31.785:("clause","jumped, | hit",0.22),
 33.845:("sentence","down. | He",0.30),
 37.125:("sentence, to the crowd; kept whole for the Memer (+0.21 s over the tightened 0.36)","back. | The",None),
 39.085:("sentence, kept","louder. | Stop!",None),
 42.430:("sentence before the reversal","impossible! | He",0.40),
 43.835:("sentence","stop. | He",0.30),
 49.165:("suspense beat","jump | and",0.42),
 50.650:(B,"out. | The",0.95),
 52.870:("beat after 'silent'","silent. | Nobody",0.46),
 54.715:("sentence","it. | How",0.36),
 56.475:("after a question","that? | Didn't",0.30),
 57.885:("after a question, into the reveal","us? | The",0.42),
 59.740:("clause","smiled | and",0.24),
 61.315:(B,"ears. | He",0.75),
 62.770:(B+", sincere","deaf. | All",0.66),
 66.070:("sentence","him. | Every",0.36),
 67.705:("clause","up, | he",0.22),
 69.725:(B+", into the moral","going. | There",1.15),
 72.935:("clause","pit, | telling",0.24),
 74.645:("list clause","deep, | too",0.26),
 75.635:("list clause","hard, | too",0.23),
 76.515:("sentence","late. | Not",0.40),
 79.305:("sentence","ears. | The",0.40),
 82.025:("clause before the payoff","ones | is",0.24),
 83.940:("before the call to action","out. | Follow",0.50),
}
XF=int(sr*0.010); W10=XF
lv=lambda s: 10*np.log10(np.mean(x[s:s+W10]**2)+1e-20)
on=np.argmax(np.abs(x)>10**(-50/20)); head=max(0,on-int(sr*0.012)); print("onset",on/sr,"head trim",head/sr)
ops=[]; log=[]
for t in sorted(T):
    kind,ww,tg=T[t]; a,b=run_at(t); L=(b-a)/sr
    if tg is None or abs(tg-L)<0.005: log.append(dict(raw_t=t,kind=kind,between=ww,was=L,now=L,op="kept")); continue
    lo,hi=a+int(0.04*sr),b-int(0.04*sr)
    if tg<L:
        cut=int(round((L-tg)*sr))
        assert hi-lo>cut+2*XF,(t,ww)
        cands=range(lo+XF,hi-cut-XF,48)
        c0=min(cands,key=lambda c:max(lv(c-XF),lv(c+cut-XF)))
        ops.append(("cut",c0,c0+cut)); op="shortened"; jl=max(lv(c0-XF),lv(c0+cut-XF))
    else:
        add=int(round((tg-L)*sr))
        cands=range(lo,hi-6*XF,48)
        m=min(cands,key=lambda c:10*np.log10(np.mean(x[c:c+6*XF]**2)+1e-20))
        ops.append(("ins",m+3*XF,add,m)); op="lengthened"; jl=10*np.log10(np.mean(x[m:m+6*XF]**2)+1e-20)
    log.append(dict(raw_t=t,kind=kind,between=ww,was=L,now=tg,op=op,join_db=round(float(jl),1),src_s=ops[-1][1]/sr))
out=[]; pos=head; f=np.linspace(0,1,XF); newpos=[]
cur=0
for op in ops:
    if op[0]=="cut":
        _,c0,c1=op; A=x[pos:c0].copy(); A[-XF:]=A[-XF:]*(1-f)+x[c1-XF:c1]*f
        out.append(A); cur+=len(A); newpos.append([cur-XF//2]); pos=c1
    else:
        _,mp,add,m=op; out.append(x[pos:mp]); cur+=mp-pos
        tone=x[m:m+6*XF]; tile=np.resize(tone,add).copy()
        tile[:XF]=x[mp:mp+XF]*(1-f)+tile[:XF]*f          # the signal flows into the tone
        tile[-XF:]=tile[-XF:]*(1-f)+x[mp-XF:mp]*f        # and back, ending on the samples just before x[mp], so x[mp:] follows smoothly
        out.append(tile); newpos.append([cur+XF//2,cur+len(tile)-XF//2]); cur+=len(tile); pos=mp
out.append(x[pos:]); y=np.concatenate(out)
last=len(y)-np.argmax(np.abs(y[::-1])>10**(-43/20))
endt=last/sr+0.5; frames=int(np.ceil(endt*60)); N=frames*sr//60
y=np.concatenate([y[:min(len(y),N)],np.zeros(max(0,N-len(y)))])
y[:int(sr*0.010)]*=np.linspace(0,1,int(sr*0.010)); y[-int(sr*0.05):]*=np.linspace(1,0,int(sr*0.05))
aio.write("tight.wav",y)
k=0
for l in log:
    if l["op"]!="kept": l["joins_s_in_tight"]=[round(v/sr,3) for v in newpos[k]]; k+=1
    l["was"]=round(l["was"],3)
print("head",head/sr,"new dur",len(y)/sr,"frames",frames,"last sound",last/sr)
for l in log: print("%7.3f %-34s %-20s %-10s %.3f -> %.3f %s"%(l["raw_t"],l["kind"][:34],l["between"],l["op"],l["was"],l["now"],l.get("joins_s_in_tight","")))
json.dump({"head_trim_s":head/sr,"pauses":log},open("pause_edits.json","w"),indent=1)
