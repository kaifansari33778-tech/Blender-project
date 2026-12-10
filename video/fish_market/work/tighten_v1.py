# fish_market voice (adapted from crow_resentment): no cuts; four picture beats lengthened with room tone. Raw (cleaned) pause runs at -45 dB,
# 5 ms windows (pauses_clean.txt), named by the words either side from the rough transcript + punctuation. Target None = keep as recorded.
# The lead asked for about 52-56 s and joins only where a picture needs room; the recorded pauses (0.22-0.67 s) are already unequal and natural.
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
 2.505:("sentence","night. | Don't",None),
 4.010:("sentence, before the punch","thing. | You'll",None),
 6.000:("section, place 1 -> place 2 (the stink lands; 0.635 s already a beat)","you. | Now",None),
 8.560:("sentence","shop. | Keep",None),
 10.840:("sentence","day. | People",None),
 12.945:("section, the two places -> the point (0.665 s already a beat)","wearing. | You",None),
 15.330:("sentence","smell. | The",None),
 17.150:("BEAT for the picture: the turn from rooms to friends","you. | And",0.75),
 19.370:("section, into the two tables","too. | Sit",None),
 22.535:("sentence, held tight (the fourth arrives fast)","day. | And",None),
 24.210:("BEAT for the picture: the fourth complainer, before the second table","four. | Sit",0.70),
 26.830:("sentence","something. | And",None),
 29.730:("BEAT for the picture: catching yourself building, into the explanation","too. | You",0.60),
 31.435:("list clause","talk, | how",None),
 32.400:("list clause","work, | what",None),
 34.385:("sentence, before the short lines","possible. | Nobody",None),
 35.885:("sentence","you. | It",None),
 37.450:("BEAT for the picture: 'it just sticks' lands, into the advice","sticks. | So",0.65),
 40.085:("clause","years, | look",None),
 41.615:("sentence","you. | They're",None),
 43.310:("sentence","it. | Pick",None),
 45.450:("sentence","something. | Because",None),
 47.580:("clause, held before the last line","company, | you're",None),
 49.750:("sentence, before the call to action (0.655 s already a beat)","into. | Follow",None),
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
        assert lv<-76,(t,lv); print("insert point %.3f tone %.1f dB"%(mid/sr,lv))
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
