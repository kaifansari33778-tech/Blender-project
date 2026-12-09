import numpy as np, aio, sys
x,sr=aio.read(sys.argv[1]); th=float(sys.argv[2]) if len(sys.argv)>2 else -45
win=int(sr*0.005); n=len(x)//win
env=20*np.log10(np.sqrt((x[:n*win].reshape(n,win)**2).mean(1))+1e-9)
print("dur",len(x)/sr,"first>",np.argmax(env>th)*0.005,"last",(n-np.argmax(env[::-1]>th))*0.005)
s=env<th; i=0; R=[]
while i<n:
    if s[i]:
        j=i
        while j<n and s[j]: j+=1
        if (j-i)*0.005>=0.08: R.append((i*0.005,j*0.005,env[i:j].min(),np.median(env[i:j])))
        i=j
    else: i+=1
for a,b,mn,md in R: print("%7.3f %7.3f %5.3f  min%6.1f med%6.1f"%(a,b,b-a,mn,md))
print(len(R))
