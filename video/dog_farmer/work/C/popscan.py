"""popscan.py - the critic's out-and-back pop detector on the rendered C parts at 135x240: a frame unlike both neighbours while the
neighbours match each other (MOT-01). Caption band rows are left out (words change by themselves). Also prints the MIN-02 field test
for 43's red word and writes the MOT-01 / MOT-02 strips."""
import os, glob, subprocess, sys, numpy as np, cv2
ROOT = "/home/user/Blender-project/video/dog_farmer"; OUT = os.path.join(ROOT, "work/C")
PARTS = sorted(p for p in glob.glob(os.path.join(ROOT, "build/out/parts/p*.mp4")) if ".tmp" not in p)
def frames(p, w=135, h=240):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", "scale=%d:%d" % (w, h), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True)
    n = len(r.stdout) // (w * h * 3); return np.frombuffer(r.stdout[:n * w * h * 3], np.uint8).reshape(n, h, w, 3).astype(np.float32)
pops = []
for p in PARTS:
    a, b = [int(x) for x in os.path.basename(p)[1:-4].split("_")]
    if not (2475 <= a < 2897 or 3632 <= a < 5405): continue
    v = frames(p); v[:, int(1290 / 8):int(1440 / 8)] = 0
    for i in range(1, len(v) - 1):
        dn = np.abs(v[i - 1] - v[i + 1]).mean(); d1 = np.abs(v[i] - v[i - 1]).mean(); d2 = np.abs(v[i] - v[i + 1]).mean()
        if d1 > 4 and d2 > 4 and dn < .35 * min(d1, d2): pops.append((a + i, round(d1, 1), round(d2, 1), round(dn, 1)))
print("out-and-back pops in 24-27, 35-51:", pops if pops else "none")
def strip(f0, f1, step, name):
    t = []
    for f in range(f0, f1 + 1, step):
        p = [q for q in PARTS if int(os.path.basename(q)[1:6]) <= f < int(os.path.basename(q)[7:12])][0]; a = int(os.path.basename(p)[1:6])
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", "%.4f" % ((f - a) / 60), "-i", p, "-frames:v", "1", "-vf", "scale=216:384", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True)
        im = np.frombuffer(r.stdout[:216 * 384 * 3], np.uint8).reshape(384, 216, 3).copy(); cv2.putText(im, str(f), (4, 18), 0, .55, (0, 255, 255), 2); t.append(im)
    rows = [np.hstack(t[i:i + 12] + [np.zeros_like(t[0])] * (12 - len(t[i:i + 12]))) for i in range(0, len(t), 12)]
    cv2.imwrite(os.path.join(OUT, name), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 85])
strip(3988, 4000, 1, "strip_mot01_38.jpg"); strip(4062, 4076, 1, "strip_mot01_39.jpg"); strip(2748, 2770, 2, "strip_mot02_27.jpg")
# MIN-02: the 40 px above and below the caption band in 43 while the red word shows (f4477-4549)
p = [q for q in PARTS if os.path.basename(q).startswith("p04477")][0]; v = frames(p, 1080, 1920)[:4549 - 4477]
for nm, sl in (("above", slice(1250, 1290)), ("below", slice(1440, 1480))):
    m = v[:, sl, 120:960].reshape(-1, 3).mean(axis=0)[::-1]; L = m @ np.array([.299, .587, .114])
    print("MIN-02 43 field %s: mean RGB %s luma %.1f  %s" % (nm, m.round(1), L, "PASS" if L < 60 and m[2] >= m[0] else "FAIL"))
