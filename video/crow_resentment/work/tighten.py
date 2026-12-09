# crow_resentment voice: light tightening + three picture beats. Raw (cleaned) pause runs at -45 dB, 5 ms windows (pauses_clean.txt),
# named by the words either side from the rough transcript + punctuation. Target None = keep as recorded.
# The user asked for a total of about 80-88 s, so only the longest pauses are shortened; three beats are lengthened for the pictures.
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
 2.060:("sentence","crow. | It",None),
 3.265:("clause, held (the turn)","missed, | but",None),
 5.555:("BEAT for the picture (a breath 6.05-6.15 follows, kept)","forgot. | From",0.68),
 8.835:("sentence + Memer P2 (+0.25 s): the worm leaves the toe","food. | It",0.69),
 10.750:("sentence, before the reveal","thing. | It",None),
 12.485:("sentence","boy. | Every",None),
 17.320:("sentence + Memer P4 (+0.15 s): door slam settles","attacked. | When",0.78),
 19.195:("clause + Memer P5 (+0.30 s): eye, recoil, curtain","inside, | the",0.67),
 21.035:("clause, held (front-cut test: the pause is before 'and')","fence | and",None),
 22.210:("section, time passes; kept as recorded (Memer G7b uses it)","waited. | Days",None),
 24.300:("list clause","that, | then",None),
 25.515:("list clause","weeks, | then",None),
 26.890:("sentence","came. | The",None),
 30.720:("list clause","shelter, | getting",None),
 31.495:("sentence, the turn + Memer P7 (+0.25 s): flock clears","ready. | But",0.88),
 34.200:("clause","fence, | still",None),
 35.455:("clause","watching, | still",None),
 37.760:("LEAD BEAT ~1.2 s: the tonal turn (exception to the 0.9 s ceiling)","revenge. | Every",1.20),
 40.070:("sentence","thinner. | Every",None),
 42.895:("clause, the turn","cold, | but",None),
 45.545:("section, into the end","door. | Until",0.52),
 47.755:("clause, held","morning, | it",0.50),
 49.755:("clause, held","fence, | and",0.48),
 51.410:("BEAT for the picture (the fall)","up. | The",0.85),
 53.505:("sentence, before the punch","it. | The",None),
 54.985:("BEAT for the picture (the grudge), into the lesson; recorded gap already 0.885 s, kept","did. | Psychologists",None),
 58.045:("clause","rumination, | replaying",None),
 61.320:("sentence","again. | The",0.50),
 62.975:("clause","old, | but",None),
 65.890:("section","day. | Holding",0.55),
 69.175:("sentence","you. | They're",None),
 70.420:("list clause","inside, | warm,",None),
 71.060:("list clause","warm, | living",None),
 72.085:("sentence","life. | The",None),
 74.235:("held, before the last words (front-cut test: the pause is before 'is')","fence | is",None),
 75.340:("section, into the share line","you. | Send",0.55),
 78.840:("sentence, before the call to action + Memer P9 (+0.15 s)","go. | Follow",0.66),
}
XF=int(sr*0.010)
# "inside, | the": the gap is the word's tail (to 19.21), a breath (19.25-19.47, -51 dB), then 40 ms of room tone at -80 dB before "the".
# No room tone before the breath, so the pause goes after the breath, into that 40 ms (repeated); the breath is not cut.
INS_AT={19.195:(19.522,(19.505,19.545))}; TONE={}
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
