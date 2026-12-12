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
T={ 3.140:("sentence, after the hook","king. | But",0.36),
 6.660:(B+", after 'last day'","day. | The",0.90),
 8.400:("sentence","simple. | Every",0.34),
 10.960:("sentence","chosen. | For",0.30),
 13.950:("sentence, before the list","wanted. | Gold,",0.32),
 17.470:("sentence, the turn to the boat","servants. | But",0.42),
 19.020:("clause, kept (the gap is a breath at -55 dB)","day, | a",None),
 22.720:("clause","island | and",0.24),
 24.700:("sentence, before the warning","alone. | No",0.42),
 27.660:(B+", after 'never came back'","back. | So,",1.00),
 30.240:("sentence","thing. | He",0.30),
 36.130:("sentence + Memer P1 (+0.30 s for a gag)","end. | And",0.68),
 41.560:(B+", after 'begging to stay' (already 0.99 s, kept)","stay. | Then",None),
 44.940:("sentence, kept","crowned. | And",None),
 48.500:(B+", after 'something strange'","strange. | He",0.85),
 50.850:("sentence","feasts. | Instead,",0.40),
 57.820:("sentence, before 'No one understood'","island. | No",0.42),
 59.450:(B+", after 'No one understood' + Memer P2 (+0.25 s)","understood. | And",1.10),
 61.480:("beat, time passes, into the last day","by. | On",0.75),
 68.720:("sentence before the reversal","him. | But",0.45),
 70.410:("performed comma before 'smiling'","boat, | smiling.",0.45),
 71.760:("beat after 'smiling' + Memer P3 (+0.35 s)","smiling. | The",1.05),
 73.200:("clause before the boatman's line","asked, | every",0.36),
 75.395:(B+", before 'Why are you smiling?'","day. | Why",0.65),
 77.010:(B+", after 'Why are you smiling?'","smiling? | The",0.85),
 78.550:("clause before the answer","said, | because",0.36),
 82.340:(B+", after 'I built a new one'","one. | That",0.90),
 84.450:("sentence, kept (the gap is a breath tail at -63 dB)","anymore. | It",None),
 88.040:("sentence","me. | They",0.40),
 90.210:("sentence","year. | I'll",0.36),
 93.200:("beat before 'That's life'","life. | That's",0.80),
 94.620:(B+", after 'That's life', into the moral","life. | Your",1.00),
 97.610:("clause, kept (the gap is a breath at -58 dB)","time, | that's",None),
 99.870:("sentence","throne. | You",0.40),
 102.100:("contrast clause","palace | or",0.36),
 104.770:("before the call to action","on. | Follow",0.50),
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
