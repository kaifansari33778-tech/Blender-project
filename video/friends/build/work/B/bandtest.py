"""bandtest.py: on EVERY frame of B's shots, count key pixels (faces, hands, the jupan - logged by the shots_B wrappers into each baked
state's k_<state> sprite) that land in the caption band y 1290-1440, x 60-960, and outside the safe box x 60-960, y 210-1600.
It runs each shot's own draw path (pick / draw / crossfades / sprites / cam_lock / drift / the shot-list camera) with every state
swapped for its key sprite, on a transparent canvas, and reads the alpha. live and screen hooks are off (steam, motes, washes).
usage: python3 work/B/bandtest.py [sid ...]   (needs the states baked: it reads them from the cache)"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); BUILD = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, BUILD); argv = sys.argv[1:]; sys.argv = ["x"]
import numpy as np, skia, shots_B as S, timeline as T

import json
_sl = json.load(open(os.path.join(os.path.dirname(BUILD), "shotlist_full.json"), encoding="utf-8"))
SPANS = {int(x["id"]): (int(x["f0"]), int(x["f1"])) for x in (_sl["shots"] if isinstance(_sl, dict) else _sl)
         if str(x.get("id")).isdigit() and int(x["id"]) in S.SPEC}
_orig = S.shot_states
def keyed(sid):
    st_ = _orig(sid)
    return {k: st_["k_" + k] for k in st_ if not k.startswith("k_") and "k_" + k in st_}
S.shot_states = keyed
tl = T.Timeline(); W, H = S.W, S.H
sf = skia.Surface(skia.ImageInfo.MakeN32Premul(W, H))
sids = [int(a) for a in argv] or sorted(SPANS)
bad = 0
for sid in sids:
    sp = S.SPEC[sid]; keep = (sp.get("live"), sp.get("screen"), sp.get("dark_paint"), sp.get("levels")); sp["live"] = sp["screen"] = sp["dark_paint"] = sp["levels"] = None
    a, b = SPANS[sid]; worst = (0, None); out = (0, None); low = 0
    for f in range(a, b):
        st = tl.state(f); c = sf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
        S.SHOTS[sid](c, f, st)
        al = sf.makeImageSnapshot().toarray()[..., 3]
        m = al > 100
        n = int(m[1290:1440, 60:960].sum())
        safe = m.copy(); safe[210:1600, 60:960] = False; o = int(safe.sum())
        ys = np.nonzero(m.any(axis=1))[0]
        if len(ys): low = max(low, int(ys.max()))
        if n > worst[0]: worst = (n, f)
        if o > out[0]: out = (o, f)
    sp["live"], sp["screen"], sp["dark_paint"], sp["levels"] = keep
    flag = "FAIL" if worst[0] > 400 else ("warn" if worst[0] > 0 else "ok")
    if flag == "FAIL": bad += 1
    print("shot %d: %s  band key px max %d%s | outside safe box max %d%s | lowest key y %d" % (
        sid, flag, worst[0], " at f%d" % worst[1] if worst[1] else "", out[0], " at f%d" % out[1] if out[1] else "", low))
print("shots failing the band: %d" % bad)
