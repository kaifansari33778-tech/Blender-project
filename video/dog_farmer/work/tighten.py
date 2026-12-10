# dog_farmer voice (from fish_market): no cuts; ten room-tone inserts: the Editor's three beats (after 'him.', 'hurts.', before 'Why') + the Memer/lead requests (2026-12-10; keep 92-97 s).
# Pause runs at -45 dB, 5 ms windows (pauses_clean.txt), each named by whisper on the clip either side (edges.py, lesson 31).
import aio, numpy as np, json
raw,sr=aio.read("clean.wav"); x=raw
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
 2.970:("clause","cage, | and",None),
 4.400:("sentence + BEAT after the first bite (lead: a short beat after 'the dog bit him.')","him. | Not",0.75),
 5.410:("clause","warning, | a",None),
 6.630:("clause","bite, | right",None),
 8.170:("sentence, into the turn + Memer P1 (+0.18): the blow on the hand holds","hand. | But",0.885),
 10.200:("section: the flashback, a new time and place (room for the cut to the dying dog in the rain)","hurts. | One",0.75),
 11.540:("clause","earlier, | that",None),
 13.600:("clause","dying, | skin",None),
 17.480:("sentence","road. | The",None),
 19.090:("clause","up, | carried",None),
 20.130:("clause","home, | and",None),
 21.360:("sentence","bread. | He",None),
 23.320:("section","life. | From",None),
 24.660:("clause","on, | every",None),
 26.030:("clause","evening, | the",None),
 28.040:("clause","meat, | and",None),
 29.340:("clause","evening, | the",None),
 32.230:("section: the money runs out + Memer P2 (+0.10): the nose-push and look up land","all. | Then,",0.89),
 33.150:("clause","Then, | one",None),
 34.350:("clause","month, | the",None),
 35.600:("sentence + Memer P3 (+0.35, lead): the coin settles, the one-eye peer holds (gag fills the gap: over the 0.9 s line)","out. | The",0.96),
 37.960:("clause","anymore, | but",None),
 39.880:("clause, before the reveal","something, | one",None),
 41.390:("sentence + Memer (+0.14, sincere): the one bone is seen before the smile","bone. | He",0.87),
 43.380:("clause, before the second bite","smile, | and",None),
 46.570:("section: the turn (recorded 1.0 s, kept)","him. | In",None),
 47.900:("clause","moment, | the",None),
 49.740:("sentence","rain. | He",None),
 51.250:("sentence","bread. | He",None),
 54.030:("sentence","meat. | Only",None),
 56.420:("sentence + BEAT before the dog's thought (lead: a short beat before 'Why didn't I get meat today?')","head. | Why",0.9),
 58.640:("section: into the lesson (recorded 0.97 s, kept)","today? | Psychologists",None),
 62.160:("sentence","adaptation. | At",None),
 63.230:("clause","start, | every",None),
 65.700:("sentence + Memer P4 (+0.10): the gasp holds","gift. | Extra",0.485),
 66.780:("list clause","effort, | extra",None),
 67.810:("list clause","love, | extra",None),
 69.090:("sentence + Memer P5 (+0.12): the jolt awake and the stir","time. | But",0.85),
 70.310:("clause","slowly, | gifts",None),
 71.860:("clause","normal, | and",None),
 74.030:("LEAD BEAT 1.2 s, Memer P7: the breath before the sincere 'Then one day' (exception to the 0.9 s ceiling)","expected. | Then",1.2),
 75.140:("clause","day, | you",None),
 77.190:("clause","80%, | and",None),
 79.640:("sentence","gave. | They",None),
 82.580:("section: the moral","didn't. | Giving",None),
 85.850:("sentence","value. | Sometimes,",None),
 89.300:("sentence, before the call to action","expectations. | Follow",None),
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
