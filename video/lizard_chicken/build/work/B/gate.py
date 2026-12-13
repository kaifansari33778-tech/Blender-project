"""gate.py img.png [...] | part:FRAME : flat gate (<4%) + luma p0.5 / darkest 2% per channel / darkest-2% MEAN (outside the caption band)"""
import sys, numpy as np, cv2, subprocess, glob, os
PARTS = "/home/user/Blender-project/video/lizard_chicken/build/out/parts"
def flat_gate(rgb8):
    lab = cv2.cvtColor(cv2.GaussianBlur(rgb8, (0, 0), 1), cv2.COLOR_RGB2LAB).astype(np.int32)
    q = (lab[..., 0] // 6) * 10000 + (lab[..., 1] // 5) * 100 + (lab[..., 2] // 5)
    best, bm = 0, None
    vals, cnt = np.unique(q, return_counts=True)
    for v in vals[np.argsort(-cnt)]:
        m = (q == v).astype(np.uint8)
        if m.sum() < best: break
        n, lab_, st, _ = cv2.connectedComponentsWithStats(m, connectivity=4)
        if n > 1:
            i = 1 + st[1:, cv2.CC_STAT_AREA].argmax()
            if st[i, cv2.CC_STAT_AREA] > best: best = st[i, cv2.CC_STAT_AREA]; bm = lab_ == i
    return best / q.size * 100, bm
def darks(rgb8):
    """luma p0.5, per-channel 2nd percentile, frame mean, and the MEAN RGB of the darkest 2% by luma (the Critic's measure)"""
    v = np.concatenate([rgb8[:1290], rgb8[1440:]]).reshape(-1, 3).astype(np.float64)
    y = v @ np.array([.299, .587, .114])
    k = np.argsort(y)[:int(len(y) * .02)]
    return float(np.percentile(y, .5)), [float(np.percentile(v[:, c], 2)) for c in range(3)], float(y.mean()), [float(x) for x in v[k].mean(0)]
def frame(f):
    for p in sorted(q for q in glob.glob(PARTS + "/p*.mp4") if ".tmp" not in q):
        a, b = [int(x) for x in os.path.basename(p)[1:-4].split("_")]
        if a <= f < b:
            raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", "%.4f" % ((f - a) / 60), "-i", p, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
            return np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3)
if __name__ == "__main__":
    for a in sys.argv[1:]:
        rgb = frame(int(a[5:])) if a.startswith("part:") else cv2.imread(a)[..., ::-1].copy()
        g, m = flat_gate(rgb); l05, c2, mean, dm = darks(rgb)
        print("%s flat %.2f%% %s | luma p0.5 %.0f ch2%% %s dark2%%mean %s mean %.0f %s" % (a, g, "PASS" if g < 4 else "FAIL", l05, [round(x) for x in c2],
              [round(x) for x in dm], mean, "OK" if l05 <= 13 and max(c2) < 20 and max(dm) < 20 else "DARKS-FAIL"))
