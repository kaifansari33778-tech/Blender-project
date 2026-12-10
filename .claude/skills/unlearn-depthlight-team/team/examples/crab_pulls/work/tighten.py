import aio, numpy as np, json
raw,sr=aio.read("clean.wav"); x=raw
assert len(raw)==len(x)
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
# raw start of silent run -> (kind, words either side, target seconds; None = keep as recorded)
T={
 2.955:("clause","bucket, | no",0.24),
 3.875:("clause, list","lid, | nothing",0.22),
 5.020:("sentence, the man arrives","top. | A",0.36),
 7.295:("clause, before the question","asks, | aren't",0.24),
 9.100:("sentence, after the question","out? | The",0.36),
 10.820:("beat, before the answer","smiles, | just",0.30),
 11.935:("beat, after 'just watch'","watch. | One",0.48),
 14.110:("clause","climbing, | claw",0.24),
 15.865:("clause","claw, | almost",0.24),
 17.270:("sentence, the turn","top. | Then",0.32),
 19.990:("clause, unpunctuated","leg | and",0.20),
 21.555:("sentence","down. | He",0.36),
 23.025:("clause","again, | higher",0.22),
 24.145:("sentence","time. | Three",0.34),
 25.945:("beat, before the punch","him, | down",0.28),
 27.305:("sentence","goes. | None",0.32),
 28.900:("clause-kept","out | and",None),
 31.180:("sentence, into the fisherman's line","leave. | That's",0.38),
 33.165:("clause-kept","lid, | the",None),
 34.280:("sentence","says. | They",0.30),
 35.715:("section, the turn to people","in. | People",0.50),
 37.805:("sentence","thing. | You",0.34),
 39.485:("sentence, before the jab","gym. | Who",0.28),
 41.305:("sentence, after the question","impress? | You",0.34),
 42.800:("sentence, before the jab","business. | That",0.26),
 44.195:("sentence","works. | You",0.34),
 45.540:("list clause-kept","reading, | saving,",None),
 46.240:("list clause-kept","saving, | changing.",None),
 46.980:("sentence","changing. | You",0.34),
 48.865:("beat, after the question, before the reveal","now? | That's",0.42),
 50.325:("sentence","hate. | That's",0.30),
 51.575:("section, into the lesson","bucket. | When",0.44),
 53.065:("clause-kept","climb, | you",None),
 55.205:("sentence","too. | And",0.28),
 57.695:("section, into the moral","fall. | So",0.40),
 59.265:("clause","climbing, | not",0.24),
 60.915:("clause","behind, | but",0.22),
 63.280:("sentence","real. | And",0.32),
 65.120:("clause","leg, | don't",0.24),
 66.315:("clause, before the last words","back, | just",0.26),
 67.680:("sentence, before the call to action","going. | Follow",0.50),
}
XF=int(sr*0.010)
on=np.argmax(np.abs(raw)>10**(-50/20)); print("raw onset (-50 dB sample)",on/sr)
head=max(0,on-int(sr*0.012))
ops=[]; log=[]
for t in sorted(T):
    kind,ww,tg=T[t]; a,b=run_at(t); L=(b-a)/sr
    if tg is None or abs(tg-L)<0.005: log.append((t,kind,ww,L,L)); continue
    mid=(a+b)//2
    if tg<L:
        cut=int(round((L-tg)*sr)); c0=mid-cut//2; c1=c0+cut
        assert c0-XF>a and c1+XF<b
        ops.append(("cut",c0,c1))
    else:
        add=int(round((tg-L)*sr)); ops.append(("ins",mid,add))
    log.append((t,kind,ww,L,tg))
out=[]; pos=head; f=np.linspace(0,1,XF)
for op in ops:
    if op[0]=="cut":
        _,c0,c1=op; A=x[pos:c0].copy(); A[-XF:]=A[-XF:]*(1-f)+x[c1-XF:c1]*f
        out.append(A); pos=c1
    else:
        _,mid,add=op; out.append(x[pos:mid])
        src=x[mid-XF*3:mid+XF*3]; tile=np.resize(src,add)   # repeat the recorded silence (floor about -83 dB)
        out.append(tile); pos=mid
out.append(x[pos:]); y=np.concatenate(out)
last=len(y)-np.argmax(np.abs(y[::-1])>10**(-43/20))
endt=last/sr+0.5; frames=int(np.ceil(endt*60)); N=frames*sr//60
y=np.concatenate([y[:min(len(y),N)],np.zeros(max(0,N-len(y)))])
y[:int(sr*0.010)]*=np.linspace(0,1,int(sr*0.010)); y[-int(sr*0.05):]*=np.linspace(1,0,int(sr*0.05))
aio.write("tight.wav",y)
print("head",head/sr,"new dur",len(y)/sr,"frames",frames,"last sound",last/sr)
for l in log: print("%7.3f %-40s %-20s %.3f -> %.3f"%l)
json.dump({"head_trim_s":head/sr,"pauses":[{"raw_t":l[0],"kind":l[1],"between":l[2],"was":round(l[3],3),"now":round(l[4],3)} for l in log]},open("pause_edits.json","w"),indent=1)
