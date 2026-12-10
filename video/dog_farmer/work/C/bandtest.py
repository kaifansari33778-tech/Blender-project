"""bandtest.py - zero bowl pixels in the caption band (y 1290-1440, x 120-960) on every frame of 45, 46, 48: each tier's own alpha
(drawn alone, dilated by its layer blur) moved through the shot camera (scenelib.camera + cutil_C.cam drift) frame by frame"""
import sys, numpy as np, cv2
B = "/home/user/Blender-project/video/dog_farmer/build"; sys.path.insert(0, B)
import os; os.chdir(B)
import shots_C as S, cast_C as C, timeline as T
from cast_C import Plane
tl = T.Timeline(); LF = S.LF
def mask(row, w, blur):
    p = Plane()
    for k, (x, y, kind) in enumerate(row): C.tier_open(p, x, y, w, kind, LF, (0, -1), seed=k, rimc=S.RIM_CO)
    m = (p.a > .02).astype(np.uint8)
    if blur: m = cv2.dilate(m, np.ones((int(2 * blur) * 2 + 1,) * 2, np.uint8))
    return m
cases = {"45": (mask(S.TIERS_ROW, 190, 0), (0, -10)), "46": (mask(S.ROW46, S.W46, 7), (0, -10)), "48": (mask(S.ROW48, S.W48, 0), (0, -10))}
bad = 0
for sh in tl.shots:
    if str(sh.id) not in cases: continue
    m, drift = cases[str(sh.id)]; worst = 0
    for f in range(sh.f0, sh.f1):
        st = tl.state(f); cm = st.get("camera") or {}
        lf, n = st.get("lf", f - sh.f0), max(1, st.get("f1", sh.f1) - st.get("f0", sh.f0))
        sc = max(float(cm.get("scale", 1.0)), 1.0); cx, cy = float(cm.get("cx", 540)), float(cm.get("cy", 960))
        px = float(cm.get("pan_x") or 0) + drift[0] * (lf / n - .5); py = float(cm.get("pan_y") or 0) + drift[1] * (lf / n - .5)
        shk = st.get("shake") or (0, 0)
        M = np.float32([[sc, 0, cx - sc * cx + px + shk[0]], [0, sc, cy - sc * cy + py + shk[1]]])
        o = cv2.warpAffine(m, M, (1080, 1920), flags=cv2.INTER_NEAREST)
        c = int(o[1290:1440, 120:960].sum()); worst = max(worst, c)
    print("shot", sh.id, "frames", sh.f0, sh.f1, "max bowl px in band", worst, "PASS" if worst == 0 else "FAIL"); bad += worst > 0
print("ALL PASS" if not bad else "FAIL")
