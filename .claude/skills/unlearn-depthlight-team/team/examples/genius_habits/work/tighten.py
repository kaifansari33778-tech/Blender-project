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
 3.770:("section, hook into #5","genius. | Number",0.42),
 5.180:("clause, after the number","five, | you",0.30),
 6.710:("sentence, after the #5 headline","yourself. | People",0.36),
 8.505:("clause-kept","strange, | but",None),
 13.175:("sentence, before the joke","faster. | You're",0.32),
 14.410:("clause","crazy, | you're",0.22),
 16.225:("section, into #4","stereo. | Number",0.44),
 17.520:("clause, after the number","four, | your",0.28),
 19.435:("sentence, after the #4 headline","mess. | Clothes",0.33),
 20.900:("list clause-kept","chair, | papers",None),
 22.465:("sentence","everywhere. | One",0.26),
 26.890:("sentence, before the punch","ideas. | Chaos",0.34),
 28.350:("clause, inside the punch","outside, | ideas",0.24),
 29.975:("section, into #3","inside. | Number",0.42),
 31.190:("clause, after the number","three, | you",0.27),
 32.600:("sentence, after the #3 headline","late. | While",0.35),
 36.090:("sentence","up. | Research",0.30),
 40.310:("section, into #2","tests. | Number",0.43),
 41.515:("clause, after the number","two, | you",0.26),
 43.605:("sentence, after the #2 headline","everything. | One",0.34),
 46.880:("sentence (the 125 ms run before it is kept)","endings. | It's",0.17),
 48.035:("clause","exhausting, | but",0.24),
 50.870:("section, into #1","miss. | And",0.46),
 52.165:("clause, after the number","one, | you",0.31),
 54.015:("sentence, after the #1 headline","alone. | Parties",0.34),
 55.500:("clause","you, | quiet",0.22),
 57.290:("sentence","you. | One",0.31),
 62.265:("sentence, before the last line of #1","around. | You're",0.29),
 63.745:("clause","antisocial, | you",0.22),
 65.600:("section, into the outro","silence. | So,",0.42),
 66.440:("beat, before the question","So, | how",0.25),
 67.700:("sentence, after the question","get? | Tell",0.32),
 69.465:("clause-kept","comments | and",None),
 72.075:("sentence, before the call to action, kept","five. | Follow",None),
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
