# friends voice (from old_mountain tighten.py): no cuts; recorded pauses kept. Room-tone inserts (10 ms crossfades) only where a
# picture or beat needs room. INS: clean.wav time inside the pause -> (why, "a | b", add_s). add_s is set from the WORD gap
# measured on v1 (lesson 34: insert = target word gap - current word gap). Run: python tighten.py v1|v2
import aio, numpy as np, json, sys
VER=sys.argv[1]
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
INS=json.load(open("inserts.json")) if VER!="v1" else {}
XF=int(sr*0.010)
on=np.argmax(np.abs(raw)>10**(-50/20)); print("raw onset (-50 dB sample)",on/sr)
head=max(0,on-int(sr*0.012))
ops=[]; log=[]
for t in sorted(INS,key=float):
    why,ww,add_s=INS[t]; a,b=run_at(float(t)); L=(b-a)/sr
    add=int(round(add_s*sr))
    # quietest 60 ms of room tone inside the run, at least 40 ms after the run start and 60 ms before the next sound
    cand=range(a+4*XF,b-6*XF,int(sr*0.005)); lvf=lambda m:10*np.log10(np.mean(x[m-3*XF:m+3*XF]**2)+1e-20)
    mid=min(cand,key=lvf); lv=lvf(mid)
    assert lv<-76,(t,lv); print("insert point %.3f tone %.1f dB"%(mid/sr,lv))
    ops.append((mid,add)); log.append((float(t),why,ww,L,L+add/sr,mid))
out=[]; pos=head; f=np.linspace(0,1,XF); joins=[]
olen=lambda: sum(len(o) for o in out)
for mid,add in ops:
    out.append(x[pos:mid]); j0=olen()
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
for l in log: print("%7.3f %-60s %-22s run %.3f -> %.3f"%l[:5])
for j in joins: print("%-6s raw %.3f  len %.3f  at new %.3f"%j)
json.dump({"head_trim_s":head/sr,"pauses":[{"raw_t":l[0],"kind":l[1],"between":l[2],"was":round(l[3],3),"now":round(l[4],3)} for l in log],
 "joins":[{"kind":j[0],"raw_s":round(j[1],3),"len_s":round(j[2],3),"tight_s":round(j[3],3)} for j in joins]},open("pause_edits.json","w"),indent=1)
