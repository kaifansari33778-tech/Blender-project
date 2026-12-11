import json, re, difflib, sys
NUM={}
def norm(w):
    w=re.sub(r"[^a-z0-9']","",w.lower()).replace("'","").replace(",","")
    return NUM.get(w,w)
def script():
    S=[]
    for si,line in enumerate(open("script.txt",encoding="utf8").read().strip().split("\n")):
        for w in line.split(): S.append({"w":w,"s":si+1})
    return S
def load(path):
    A=json.load(open(path)); out=[]
    for a in A:
        if (a["w"].startswith("-") or a["w"]=="%") and out: out[-1]["w"]+=a["w"]; out[-1]["t1"]=a["t1"]; out[-1]["p"]=min(out[-1]["p"],a["p"])
        else: out.append(dict(a))
    return out
def align(S,A):
    sm=difflib.SequenceMatcher(None,[norm(x["w"]) for x in S],[norm(x["w"]) for x in A],autojunk=False)
    m={}; diffs=[]
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=="equal":
            for k in range(i2-i1): m[i1+k]=A[j1+k]
        elif tag=="replace":
            t0=A[j1]["t0"]; t1=A[j2-1]["t1"]; L=[len(x["w"]) for x in S[i1:i2]]; tot=sum(L); c=0
            for k in range(i2-i1):
                m[i1+k]={"w":S[i1+k]["w"],"t0":t0+(t1-t0)*c/tot,"t1":t0+(t1-t0)*(c+L[k])/tot,"p":0}; c+=L[k]
            diffs.append((tag," ".join(x["w"] for x in S[i1:i2])," ".join(x["w"] for x in A[j1:j2]),A[j1]["t0"]))
        else: diffs.append((tag," ".join(x["w"] for x in S[i1:i2])," ".join(x["w"] for x in A[j1:j2]),A[j1]["t0"] if j1<len(A) else None))
    return m,diffs
if __name__=="__main__":
    S=script(); print(len(S),"script words")
    for p in sys.argv[1:]:
        m,d=align(S,load(p)); print(p,"matched",len(m),"diffs",d)
