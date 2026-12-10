"""quick preview of a shots_B builder: python3 work/B/prev.py <builder> [key=val ...] [--med 40] -> work/B/prev_<builder>.png
prints mean V (HSV, 0-100), lower-40% V, flat gate (largest flat Lab region %), p1 / p50 L."""
import sys, os, time, json
HERE = os.path.dirname(os.path.abspath(__file__)); BUILD = os.path.join(HERE, "..", "..", "build")
sys.path.insert(0, BUILD)
import numpy as np, cv2
import cast_B as B, shots_B as S

def flat_gate(rgb8):
    lab = cv2.cvtColor(cv2.GaussianBlur(rgb8, (0, 0), 1), cv2.COLOR_RGB2LAB).astype(np.int32)
    q = (lab[..., 0] // 6) * 10000 + (lab[..., 1] // 5) * 100 + (lab[..., 2] // 5)
    best = 0
    for v in np.unique(q):
        m = (q == v).astype(np.uint8)
        if m.sum() < best: continue
        n, lab_, st, _ = cv2.connectedComponentsWithStats(m, 4)
        if n > 1: best = max(best, st[1:, cv2.CC_STAT_AREA].max())
    return best / q.size * 100

def stats(rgb8, tag=""):
    hsv = cv2.cvtColor(rgb8, cv2.COLOR_RGB2HSV)
    L = cv2.cvtColor(rgb8, cv2.COLOR_RGB2LAB)[..., 0] / 2.55
    print(f"{tag} V {hsv[...,2].mean()/2.55:.1f}  low40 V {hsv[int(1920*.6):,:,2].mean()/2.55:.1f}  flat {flat_gate(rgb8):.2f}%  L p1 {np.percentile(L,1):.1f} p50 {np.median(L):.1f} p99 {np.percentile(L,99):.1f}")

def band(img8):
    o = img8.copy(); o[1290:1292] = (255, 0, 0); o[1438:1440] = (255, 0, 0)
    o[:, 60:62] = (0, 255, 0); o[:, 958:960] = (0, 255, 0); o[210:212] = (0, 255, 0); o[1598:1600] = (0, 255, 0)
    return o

if __name__ == "__main__":
    name = sys.argv[1]; kw = {}; med = 40.0
    a = sys.argv[2:]
    if "--med" in a: i = a.index("--med"); med = float(a[i + 1]); a = a[:i] + a[i + 2:]
    for x in a:
        k, v = x.split("="); kw[k] = eval(v)
    t = time.time()
    layers, Lp, occl, planes = getattr(S, name)(**kw)
    if "keep" not in Lp and "crow" in planes: Lp["keep"] = [(planes["crow"], .75)]
    img, prm = B.finish(layers, Lp, None, median=med, occl=occl, warm=.2)
    rgb8 = B.D.to8(img)
    print("build+finish %.1f s, grade" % (time.time() - t), prm)
    stats(rgb8, name)
    out = os.path.join(HERE, "prev_%s.png" % name)
    cv2.imwrite(out, cv2.cvtColor(band(rgb8), cv2.COLOR_RGB2BGR)); print(out)
