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
    k=min(range(len(S)),key=lambda k:abs(m[k]["t0"]-b)); k2=min(range(len(S)),key=lambda k:abs(m2[k]["t0"]-b))
    print("%7.3f %7.3f %.3f  %-12s| %-12s  en %.2f med %.2f %s"%(a,b,b-a,S[k-1]["w"] if k else "^",S[k]["w"],m[k]["t0"],m2[k2]["t0"],"" if k==k2 else "DISAGREE "+S[k2]["w"]))
