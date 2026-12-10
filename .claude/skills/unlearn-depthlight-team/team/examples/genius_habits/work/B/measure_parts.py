"""Critic's numbers per rendered B part: brightness (HSV V mean, 0-100), still % (frames with <0.15% of 180x320 changed by >12),
longest still run (frames). Same method as agents/critic/kit/fingerprint.py motion()."""
import subprocess, sys, glob, os, numpy as np, cv2
W, H = 180, 320
ROOT = os.path.join(os.path.dirname(__file__), "..", "..", "build", "out", "parts")
B = ["p01338_01473", "p01473_01606", "p01606_01712", "p01712_01783", "p01783_01936", "p01936_02082", "p02082_02135", "p02135_02226",
     "p02226_02389", "p02389_02444", "p02444_02581", "p02581_02649", "p02649_02760", "p02760_02829", "p04157_04233"]
names = sys.argv[1:] or B
for nm in names:
    v = os.path.join(ROOT, nm + ".mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", v, "-vf", f"scale={W}:{H}", "-pix_fmt", "bgr24", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    prev = None; e = []; val = []; low = []
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        f = np.frombuffer(b, np.uint8).reshape(H, W, 3); g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY).astype(np.int16)
        if prev is not None:
            d = np.abs(g - prev); pic = np.concatenate([d[:int(H * .62)], d[int(H * .78):]]); e.append((pic > 12).mean())
        prev = g
        val.append(cv2.cvtColor(f, cv2.COLOR_BGR2HSV)[..., 2].mean() / 2.55)
        low.append(cv2.cvtColor(f, cv2.COLOR_BGR2HSV)[int(H * .75):, :, 2].mean() / 2.55)
    e = np.array(e); still = e < .0015; run = k = 0
    for s in still:
        k = k + 1 if s else 0; run = max(run, k)
    print(f"{nm}  bright {np.mean(val):5.1f}  low {np.mean(low):5.1f}  still {still.mean()*100:5.1f}%  longest {run:3d} f")
