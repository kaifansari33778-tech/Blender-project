# old_mountain voice (from dog_farmer): no cuts; v2: nine room-tone inserts: the lead's beats after 'white.' and before 'The hill never changed.' + the Memer's P1-P7 (lead, 2026-12-11; keep 100-102 s). v3: P1-P7 topped up so the WORD gap (word end to next start, timing.md) hits the lead's target; the run under -45 dB is longer than the word gap by 50-100 ms.
# Pause runs at -45 dB, 5 ms windows (pauses_clean.txt), each named by whisper on the clip either side (edges.py, lesson 31).
import aio, numpy as np, json
raw,sr=aio.read("clean.wav"); x=raw
# old_mountain: the recording ends on a 20 ms stop click (raw 98.01-98.03 s, -39 dB) after the tail of "this." (-84 dB by 97.95): fade out 97.94-97.96, silence after
EC=int(97.94*sr); raw[EC:EC+int(sr*0.02)]*=np.linspace(1,0,int(sr*0.02)); raw[EC+int(sr*0.02):]=0
win=int(sr*0.005); n=len(raw)//win
env=20*np.log10(np.sqrt((raw[:n*win].reshape(n,win)**2).mean(1))+1e-9)
def run_at(t):
    i=int(round(t/0.005))+2
    assert env[i]<-45,(t,env[i])
    a=i
    while a>0 and env[a-1]<-45: a-=1
    b=i
    while b<n and env[b]<-45: b+=1
    return a*win,b*win
T={
 2.300:("clause","stone | and",None),
 4.600:("sentence","hill. | He",None),
 6.800:("clause + Memer P1 (lead): the fall onto his back lands","back, | and",0.686),
 8.150:("clause, before the reveal","up, | his",None),
 10.000:("sentence + BEAT after the face goes white (lead): the white face holds before the rule is told","white. | Everyone",1.10),
 13.300:("sentence","hill. | Fall",None),
 14.790:("clause","once, | and",None),
 17.700:("sentence","live. | He",None),
 19.800:("sentence","shaking. | He",None),
 21.350:("clause","bed, | and",None),
 22.900:("sentence","up. | He",None),
 24.300:("sentence","eating. | He",None),
 25.800:("sentence","talking. | His",None),
 27.700:("sentence","him. | Nothing",None),
 29.100:("sentence","worked. | Every",None),
 31.050:("clause","there, | counting.",None),
 31.950:("sentence, into the countdown","counting. | Three",None),
 33.350:("sentence (countdown) + Memer P2 (lead): 'Three years' holds","years. | Two",0.968),
 35.350:("sentence (countdown) + Memer P3 (lead)","months. | Two",0.958),
 37.050:("sentence (end of countdown) + Memer P4 (lead)","ten. | And",0.963),
 38.530:("clause","day | he",None),
 39.900:("section: the boy arrives (recorded 0.83 s, kept)","weaker. | Then",None),
 43.100:("sentence","visit. | He",None),
 44.650:("sentence","too. | He",None),
 48.100:("sentence, before the question","question. | If",None),
 50.950:("clause","years, | how",None),
 53.400:("sentence + BEAT after the question, Memer P5 (lead: 0.90 s, replaces the earlier 1.2 s ask)","twice? | The",0.950),
 55.850:("sentence","wide. | He",None),
 57.350:("clause (breath)","blanket, | walked",None),
 60.800:("sentence + Memer P6 (lead): the first fall plays out","fall. | He",0.963),
 62.900:("clause","bottom, | climbed",None),
 64.100:("clause","up, | fell",None),
 65.150:("clause (fall 2)","again, | again",None),
 65.950:("clause (fall 3)","again | and",None),
 67.650:("clause","again, | laughing",None),
 69.900:("section + Memer P7 (lead 1.2 s): the turn to the sincere ending","time. | He",1.303),
 72.400:("sentence + BREATH before the turn (lead): a short breath before 'The hill never changed.'","life. | The",0.75),
 74.050:("sentence","changed. | Only",None),
 76.550:("section: the lesson","did. | The",None),
 79.200:("clause","person | and",None),
 80.500:("sentence","another. | A",None),
 82.900:("clause","up | and",None),
 85.400:("sentence","morning. | A",None),
 87.700:("clause","career | and",None),
 89.200:("sentence","business. | So",None),
 91.800:("clause","counting, | climb",None),
 93.050:("clause","up | and",None),
 94.900:("sentence, before the call to action","again. | Follow",None),
}
INS_AT={}; TONE={}
XF=int(sr*0.010)
on=np.argmax(np.abs(raw)>10**(-50/20)); print("raw onset (-50 dB sample)",on/sr)
head=max(0,on-int(sr*0.012))
ops=[]; log=[]
for t in sorted(T):
    kind,ww,tg=T[t]; a,b=run_at(t); L=(b-a)/sr
    if tg is None or abs(tg-L)<0.005: log.append((t,kind,ww,L,L,None)); continue
    mid=(a+b)//2
    if tg<L:
        cut=int(round((L-tg)*sr)); c0=mid-cut//2; c1=c0+cut
        assert c0-XF>a and c1+XF<b
        ops.append(("cut",c0,c1))
    else:
        add=int(round((tg-L)*sr))
        # insert at the quietest 60 ms of room tone inside the run (at least 30 ms from the word end, 60 ms before the next sound)
        cand=range(a+4*XF,b-6*XF,int(sr*0.005)); lvf=lambda m:10*np.log10(np.mean(x[m-3*XF:m+3*XF]**2)+1e-20)
        mid=min(cand,key=lvf); lv=lvf(mid)
        if t in INS_AT:   # hand-set insert point and tone source (seconds on clean.wav)
            mid=int(INS_AT[t][0]*sr); s0,s1=INS_AT[t][1]; TONE[mid]=x[int(s0*sr):int(s1*sr)]; lv=10*np.log10(np.mean(TONE[mid]**2)+1e-20)
        assert lv<(-70 if t in INS_AT else -76),(t,lv); print("insert point %.3f tone %.1f dB"%(mid/sr,lv))
        ops.append(("ins",mid,add))
    log.append((t,kind,ww,L,tg,mid))
out=[]; pos=head; f=np.linspace(0,1,XF); joins=[]
olen=lambda: sum(len(o) for o in out)
for op in ops:
    if op[0]=="cut":
        _,c0,c1=op; A=x[pos:c0].copy(); A[-XF:]=A[-XF:]*(1-f)+x[c1-XF:c1]*f
        out.append(A); joins.append(("cut",c0/sr,(c1-c0)/sr,olen()/sr)); pos=c1
    else:
        _,mid,add=op; out.append(x[pos:mid]); j0=olen()
        tile=np.resize(TONE.get(mid,x[mid-XF*3:mid+XF*3]),add)
        tile[:XF]=x[mid:mid+XF]*(1-f)+tile[:XF]*f; tile[-XF:]=tile[-XF:]*(1-f)+x[mid-XF:mid]*f   # 10 ms crossfades both ends
        out.append(tile); joins.append(("insert",mid/sr,add/sr,j0/sr)); pos=mid
out.append(x[pos:]); y=np.concatenate(out)
last=len(y)-np.argmax(np.abs(y[::-1])>10**(-43/20))
endt=last/sr+0.5; frames=int(np.ceil(endt*60)); N=frames*sr//60
y=np.concatenate([y[:min(len(y),N)],np.zeros(max(0,N-len(y)))])
y[:int(sr*0.010)]*=np.linspace(0,1,int(sr*0.010)); y[-int(sr*0.05):]*=np.linspace(1,0,int(sr*0.05))
aio.write("tight.wav",y)
print("head",head/sr,"new dur",len(y)/sr,"frames",frames,"last sound",last/sr)
for l in log: print("%7.3f %-55s %-24s %.3f -> %.3f"%l[:5])
for j in joins: print("%-6s raw %.3f  len %.3f  at new %.3f"%j)
json.dump({"head_trim_s":head/sr,"pauses":[{"raw_t":l[0],"kind":l[1],"between":l[2],"was":round(l[3],3),"now":round(l[4],3)} for l in log],
 "joins":[{"kind":j[0],"raw_s":round(j[1],3),"len_s":round(j[2],3),"tight_s":round(j[3],3)} for j in joins]},open("pause_edits.json","w"),indent=1)
