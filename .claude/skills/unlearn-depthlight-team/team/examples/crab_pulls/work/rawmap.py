import json, numpy as np, aio
from align import script, load, align
S=script(); m,_=align(S,load("asr_raw_medium.en.json")); m2,_=align(S,load("asr_raw_medium.json"))
x,sr=aio.read("clean.wav"); win=int(sr*0.005); n=len(x)//win
env=20*np.log10(np.sqrt((x[:n*win].reshape(n,win)**2).mean(1))+1e-9)
s=env<-45; i=0; R=[]
while i<n:
    if s[i]:
        j=i
        while j<n and s[j]: j+=1
        if (j-i)*0.005>=0.08: R.append((i*0.005,j*0.005))
        i=j
    else: i+=1
for a,b in R:
    mid=(a+b)/2
    k=max([i for i in range(len(S)) if m[i]["t0"]<mid],default=-1)
    k2=max([i for i in range(len(S)) if i in m2 and m2[i]["t0"]<mid],default=-1)
    p=S[k]["w"] if k>=0 else "^"; q=S[k+1]["w"] if k+1<len(S) else "$"
    print("%7.3f %7.3f %.3f  %-12s| %-12s  en_next_t0 %.2f  %s"%(a,b,b-a,p,q,m[k+1]["t0"] if k+1<len(S) else 0,"" if k==k2 else "MED DISAGREES"))
