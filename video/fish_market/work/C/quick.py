"""quick.py SHOT [key ...] - draft one or more states of a shot (no cache), the caption band marked; writes q_<shot>.jpg"""
import sys, importlib, numpy as np, cv2, time
sys.path.insert(0, "/home/user/Blender-project/video/fish_market/build")
sys.path.insert(0, "/home/user/Blender-project/video/fish_market/work/C")
import shots_C as S, cast_C as C
from gate import flat_gate
sh = int(sys.argv[1]); t0 = time.time()
import cutil_C as U
grid = {}
orig = U.step_states
def cap(name, builder, g, **kw): grid.update(g); grid["_b"] = builder; return {}
U.step_states = cap
S.BUILDS[sh]()
U.step_states = orig
b = grid.pop("_b"); keys = sys.argv[2:] or list(grid)[:1]
outs = []
for k in keys:
    res = b(**grid[k]); ly, Lp, oc = res[:3]
    med = float(sys.argv[0] and __import__("os").environ.get("MED", "40")); img, prm = C.finish(ly, Lp, None, median=med, occl=oc)
    p2 = (min(prm[0], .05), min(max(prm[1], .45), 2.6))
    if tuple(p2) != tuple(prm): img, prm = C.finish(ly, Lp, p2, median=med, occl=oc)
    a = (np.clip(img, 0, 1) * 255).astype(np.uint8)
    g, _ = flat_gate(a.copy())
    bgr = a[..., ::-1].copy()
    cv2.imwrite("full_q%d_%s.jpg" % (sh, k), bgr)
    m = bgr.copy(); m[1288:1292] = (0, 0, 255); m[1438:1442] = (0, 0, 255)
    print(sh, k, "meanV", a.max(axis=2).mean().round(1), "flat %.2f%%" % g, "prm", np.round(prm, 3))
    outs.append(cv2.resize(m, (540, 960)))
cv2.imwrite("q_%d.jpg" % sh, np.hstack(outs)); print("%.1fs" % (time.time() - t0))
