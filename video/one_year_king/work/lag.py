import aio,numpy as np,sys
a,sr=aio.read(sys.argv[1]); b,_=aio.read(sys.argv[2])
for t in (5,30,60,80):
    s=int(t*sr); A=a[s:s+sr]; best=None
    for L in range(-480,481,4):
        B=b[s+L:s+L+sr]; c=np.dot(A,B)/np.sqrt(np.dot(A,A)*np.dot(B,B)+1e-12)
        if best is None or c>best[0]: best=(c,L)
    c,L0=best
    for L in range(L0-4,L0+5):
        B=b[s+L:s+L+sr]; c=np.dot(A,B)/np.sqrt(np.dot(A,A)*np.dot(B,B)+1e-12)
        if c>best[0]: best=(c,L)
    print(t,"lag samples",best[1],"corr %.3f"%best[0])
