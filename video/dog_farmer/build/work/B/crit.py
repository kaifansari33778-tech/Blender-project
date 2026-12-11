"""crit.py img|part:F ... : the Critic's GRADE-01 measure - luma p0.5 and the MEAN RGB of the darkest 2% of pixels by luma
(caption band y 1290-1440 left out)"""
import sys, numpy as np, cv2
sys.path.insert(0, "/home/user/Blender-project/video/dog_farmer/build/work/B")
from gate import frame
def crit(rgb):
    v = np.concatenate([rgb[:1290], rgb[1440:]]).reshape(-1, 3).astype(np.float64)
    y = v @ np.array([.299, .587, .114])
    k = np.argsort(y)[:int(len(y) * .02)]
    return float(np.percentile(y, .5)), v[k].mean(0)
if __name__ == "__main__":
    for a in sys.argv[1:]:
        rgb = frame(int(a[5:])) if a.startswith("part:") else cv2.imread(a)[..., ::-1].copy()
        p, m = crit(rgb)
        print("%s p0.5 %.1f dark2%%mean %s %s" % (a, p, [round(x, 1) for x in m], "OK" if p <= 13 and m.max() < 20 else "FAIL"))
