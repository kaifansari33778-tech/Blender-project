"""preview C's sets alone (light pass + a fitted grade), with the caption band marked"""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "build"))
import numpy as np, cv2
import cast_C as C, mountain_cast as MC, cutil_C as CU, shotutil as U
from mountain_cast import D
out = os.path.dirname(os.path.abspath(__file__))
which = sys.argv[1:] or ["shelter", "mbed", "park0", "park1", "noon", "evening"]
ims = []
for w in which:
    t = time.time()
    s = {"shelter": lambda: C.shelter(), "mbed": lambda: C.mbed(), "park0": lambda: C.park(0), "park1": lambda: C.park(1),
         "noon": lambda: C.street("noon"), "evening": lambda: C.street("evening")}[w]()
    st = dict(layers=s["back"] + s["front"], L=s["L"])
    raw = CU.raw_of(st); lp = MC.light_pass(raw, st["L"])
    prm = MC.grade_clamp(MC.grade_params(lp, 36)); img = CU.finish_state(st, prm)
    bk = CU.black_level(img); img = np.clip((img - bk) / (1 - bk), 0, 1)
    print(w, "%.1fs" % (time.time() - t), "prm", prm, "gate %.3f" % U.flat_gate(img), "blacks", U.blacks(img))
    cv2.imwrite(os.path.join(out, "set_%s.png" % w), cv2.cvtColor(D.to8(img), cv2.COLOR_RGB2BGR))
    im = D.to8(img).copy(); im[1290:1293] = (255, 0, 0); im[1437:1440] = (255, 0, 0)
    ims.append(cv2.resize(im, (360, 640), interpolation=cv2.INTER_AREA))
cv2.imwrite(os.path.join(out, "sets.jpg"), cv2.cvtColor(np.hstack(ims), cv2.COLOR_RGB2BGR))
