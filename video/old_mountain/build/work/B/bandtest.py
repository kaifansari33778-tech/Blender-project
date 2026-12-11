"""bandtest.py: on EVERY frame of B's shots, count key pixels (faces, hands, the jupan - logged by the shots_B wrappers into each baked
state's k_<state> sprite) that land in the caption band y 1290-1440, x 60-960, and outside the safe box x 60-960, y 210-1600.
It runs each shot's own draw path (pick / draw / crossfades / sprites / cam_lock / drift / the shot-list camera) with every state
swapped for its key sprite, on a transparent canvas, and reads the alpha. live and screen hooks are off (steam, motes, washes).
usage: python3 work/B/bandtest.py [sid ...]   (needs the states baked: it reads them from the cache)"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); BUILD = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, BUILD); argv = sys.argv[1:]; sys.argv = ["x"]
import numpy as np, skia, shots_B as S, timeline as T

SPANS = {13: (1232, 1323), 14: (1323, 1416), 15: (1416, 1501), 16: (1501, 1573), 17: (1573, 1703), 18: (1703, 1794), 19: (1794, 1895),
         20: (1895, 1963), 21: (1963, 2072), 22: (2072, 2220), 23: (2220, 2348), 24: (2348, 2445), 25: (2445, 2525), 27: (2629, 2727),
         28: (2727, 2797), 29: (2797, 2872), 30: (2872, 3010), 31: (3010, 3097), 32: (3097, 3176), 33: (3176, 3255), 34: (3255, 3348),
         35: (3348, 3430), 36: (3430, 3489), 37: (3489, 3580)}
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
    sp = S.SPEC[sid]; keep = (sp.get("live"), sp.get("screen")); sp["live"] = None; sp["screen"] = None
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
    sp["live"], sp["screen"] = keep
    flag = "FAIL" if worst[0] > 400 else ("warn" if worst[0] > 0 else "ok")
    if flag == "FAIL": bad += 1
    print("shot %d: %s  band key px max %d%s | outside safe box max %d%s | lowest key y %d" % (
        sid, flag, worst[0], " at f%d" % worst[1] if worst[1] else "", out[0], " at f%d" % out[1] if out[1] else "", low))
print("shots failing the band: %d" % bad)
