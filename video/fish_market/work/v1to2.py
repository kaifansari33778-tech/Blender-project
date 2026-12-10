# map times on voice v1 (4 beats) to voice v2 (Memer P1-P10): both are clean.wav with the same head trim plus room-tone inserts in gaps.
import json
V1=json.load(open("pause_edits_v1.json")); V2=json.load(open("pause_edits.json")); H=V1["head_trim_s"]
def to_clean(t):
    c=t+H
    for j in sorted(V1["joins"],key=lambda j:j["raw_s"]):
        if j["kind"]=="insert" and t>=j["tight_s"]+j["len_s"]: c-=j["len_s"]
        elif j["kind"]=="insert" and t>j["tight_s"]: raise ValueError(("inside insert",t))
    return c
def to_v2(t):
    c=to_clean(t); return c-H+sum(j["len_s"] for j in V2["joins"] if j["kind"]=="insert" and j["raw_s"]<=c)
if __name__=="__main__":
    import sys
    for a in sys.argv[1:]: print(a,round(to_v2(float(a)),4))
