"""quick look at a set through its named cameras: python3 work/B/settest.py Shelter [CAM ...] -> work/B/set_<Set>_<CAM>.png"""
import sys, os, time
HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, HERE)
import numpy as np, cv2
import cast_B as B
name = sys.argv[1]; S = getattr(B, name)()
cams = sys.argv[2:] or list(S.CAMS)
tod = os.environ.get("TOD") or S.TOD[0]
for cn in cams:
    t = time.time()
    with B.fast_blur() if hasattr(B, "fast_blur") else open(os.devnull):
        r = S.render(cn, tod)
    layers = [(r["back"], {})] + ([(r["front"], dict(blur=6))] if r["front"].a.max() > 0 else [])
    img, prm = B.finish(layers, r["Lp"], None, median=float(os.environ.get("MED", 30)), toe=(.16, 1.2, .03))
    img = B.deep_black(img, .03); img = B.neutral_darks(img, 1.0)
    out = os.path.join(HERE, "work", "B", "set_%s_%s.png" % (name, cn))
    cv2.imwrite(out, cv2.cvtColor((np.clip(img, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2BGR))
    print(out, "%.1fs" % (time.time() - t), prm)
