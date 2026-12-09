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
 8.835:("sentence","food. | It",None),
 10.750:("sentence, before the reveal","thing. | It",None),
 12.485:("sentence","boy. | Every",None),
 17.320:("sentence","attacked. | When",0.48),
 19.195:("clause","inside, | the",None),
 21.035:("clause, held","and | waited.",None),
 22.210:("section, time passes","waited. | Days",0.52),
 24.300:("list clause","that, | then",None),
 25.515:("list clause","weeks, | then",None),
 26.890:("sentence","came. | The",None),
 30.720:("list clause","shelter, | getting",None),
 31.495:("sentence, the turn","ready. | But",0.50),
 34.200:("clause","fence, | still",None),
 35.455:("clause","watching, | still",None),
 37.760:("sentence","revenge. | Every",0.50),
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
 72.085:("sentence","life. | The",None),
 74.235:("held, before the last word","is | you.",None),
 75.340:("section, into the share line","you. | Send",0.55),
 78.840:("sentence, before the call to action","go. | Follow",None),
}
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
        add=int(round((tg-L)*sr)); src=x[mid-XF*3:mid+XF*3]
        lv=10*np.log10(np.mean(src**2)+1e-20); assert lv<-80,(t,lv)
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
        tile=np.resize(x[mid-XF*3:mid+XF*3],add)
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
