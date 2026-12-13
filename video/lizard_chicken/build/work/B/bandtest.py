"""bandtest.py [shot ids]: the caption band y 1290-1440 through each shot's own camera (push and drift included), every 3rd frame:
the key layer of the state ON at that frame (head discs, faces, feathers, the frog: k_<state>) is drawn with the shot's camera and
the pixels landing in the band are counted. 0 is the pass. Also checks the safe box (keys outside x 60-960, y 210-1600)."""
import os, sys
import numpy as np, skia
BUILD = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, BUILD); os.chdir(BUILD)
import shots_B as SB, cast_B as B, timeline as T
tl = T.Timeline()
ids = [int(a) for a in sys.argv[1:]] or sorted(SB.SHOTS)
for sid in ids:
    S = SB.shot_states(sid); sp = SB.SPEC[sid]
    sh = [x for x in tl.sl["shots"] if str(x.get("id")) == str(sid)][0]
    worst = (0, None, 0); out_safe = 0
    for f in range(int(sh["f0"]), int(sh["f1"]), 3):
        st = tl.state(f)
        nm = sp["pick"](st, f) if "pick" in sp else sp["states"][0][0]
        surf = skia.Surface(1080, 1920); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
        with SB.cam(c, st): B.put(c, S["k_" + nm])
        a = surf.makeImageSnapshot().toarray()[..., 3]
        n = int((a[1290:1440] > 127).sum())
        o = int((a > 127).sum() - (a[210:1600, 60:960] > 127).sum())
        out_safe = max(out_safe, o)
        if n > worst[0]: worst = (n, f, nm)
    print("shot %d: band %s%s; keys outside the safe box max %d px" % (sid, "PASS" if worst[0] == 0 else "FAIL", "" if worst[0] == 0 else " (%d px at f%d, %s)" % worst, out_safe))
