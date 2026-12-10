"""dev preview: python prev.py <builder> <out.png> [args as k=v]: builds one state, finishes it, saves (no cache)"""
import os as _os
_P = _os.path.abspath(__file__)
while _P != _os.path.dirname(_P) and not _os.path.isdir(_os.path.join(_P, 'agents')): _P = _os.path.dirname(_P)
PROJECT_ROOT = _P  # the installed project folder (the one holding agents/)

import sys, time
sys.path.insert(0, _os.path.join(PROJECT_ROOT, r"video\crab_pulls\build"))
import shots_C as S, cast_C as C
from cast_C import D
fn = getattr(S, sys.argv[1]); out = sys.argv[2]
kw = {}
for a in sys.argv[3:]:
    k, v = a.split("=", 1)
    try: v = eval(v)
    except Exception: pass
    kw[k] = v
t = time.time()
r_ = fn(**kw); layers, Lp, occl = r_[:3]
img, prm = C.finish(layers, Lp, occl=occl)
D.save(img, out); print("wrote", out, round(time.time() - t, 1), "s", prm)
