# lesson 32: map a v1 time (narration_v1.wav) to v2 (narration.wav) through the two insert tables (inserts sit only in silences)
import json
import os
P1=json.load(open(os.environ.get("PE_FROM","pause_edits_v1.json"))); P2=json.load(open("pause_edits.json"))
assert abs(P1["head_trim_s"]-P2["head_trim_s"])<1e-9
def to_raw(t,P):   # v -> clean.wav time
    r=t+P["head_trim_s"]
    for j in sorted(P["joins"],key=lambda j:j["raw_s"]):
        if j["tight_s"]+j["len_s"]<=t: r-=j["len_s"]
        elif j["tight_s"]<t: raise ValueError("inside insert %.3f"%t)
    return r
def to_v(r,P): return r-P["head_trim_s"]+sum(j["len_s"] for j in P["joins"] if j["raw_s"]<=r)
m=lambda t: to_v(to_raw(t,P1),P2)
if __name__=="__main__":
    import aio, numpy as np
    a,sr=aio.read(os.environ.get("WAV_FROM","narration_v1.wav")); b,_=aio.read("../narration.wav")
    for t in (1,6.0,20,30,40,50,58,61,70,80,83):
        u=m(t); n=int(t*sr); k=int(round(u*sr)); s=a[n:n+sr//2]; w=b[k-400:k+sr//2+400]
        c=np.correlate(w,s,"valid"); print("v1 %.3f -> v2 %.3f  lag %d samples"%(t,u,np.argmax(c)-400))
