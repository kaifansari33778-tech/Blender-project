import json, aio, numpy as np
from align import script, load, align
S=script(); m,_=align(S,load("asr_raw_medium.en.json"))
x,sr=aio.read("voice_48k.wav"); win=int(sr*0.005); n=len(x)//win
env=20*np.log10(np.sqrt((x[:n*win].reshape(n,win)**2).mean(1))+1e-9)
s=env<-45; i=0
while i<n:
    if s[i]:
        j=i
        while j<n and s[j]: j+=1
        if (j-i)*0.005>=0.06:
            a,b=i*0.005,j*0.005; k=min(range(1,len(S)),key=lambda k:abs(m[k]["t0"]-b))
            print("%7.3f %7.3f %.3f  %-12s| %s"%(a,b,b-a,S[k-1]["w"],S[k]["w"]))
        i=j
    else: i+=1
