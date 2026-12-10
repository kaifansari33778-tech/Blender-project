"""gate.py img.jpg [...] | gate.py part:FRAME - flat gate (<4%): biggest 4-connected blob of one quantised LAB colour; writes gate_<name>.jpg with it red"""
import sys, numpy as np, cv2, subprocess, glob, os
def flat_gate(rgb8, want_mask=False):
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
def frame(f):
    for p in sorted(q for q in glob.glob("/home/user/Blender-project/video/fish_market/build/out/parts/p*.mp4") if ".tmp" not in q):
        a, b = [int(x) for x in os.path.basename(p)[1:-4].split("_")]
        if a <= f < b:
            raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", "%.4f" % ((f - a) / 60), "-i", p, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
            return np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3)
if __name__ == "__main__":
    for a in sys.argv[1:]:
        if a.startswith("part:"): rgb = frame(int(a[5:])); name = a[5:]
        else: rgb = cv2.imread(a)[..., ::-1].copy(); name = os.path.basename(a).split(".")[0]
        g, m = flat_gate(rgb)
        out = rgb[..., ::-1].copy()
        if m is not None: out[m] = (0, 0, 255)
        cv2.imwrite("/home/user/Blender-project/video/fish_market/work/C/gate_%s.jpg" % name, cv2.resize(out, (540, 960)))
        print(name, "flat %.2f%%" % g, "PASS" if g < 4 else "FAIL")
