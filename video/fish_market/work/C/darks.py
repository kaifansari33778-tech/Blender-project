import glob, os, subprocess, sys, numpy as np
ROOT = "/home/user/Blender-project/video/fish_market/build/out/parts"
rng = [tuple(map(int, a.split("-"))) for a in sys.argv[1:]] or None
for p in sorted(q for q in glob.glob(ROOT + "/p*.mp4") if ".tmp" not in q):
    a, b = [int(x) for x in os.path.basename(p)[1:-4].split("_")]
    if rng and not any(a < r1 and b > r0 for r0, r1 in rng): continue
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", "select='not(mod(n\\,10))'", "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
    n = len(r.stdout) // (1080 * 1920 * 3); v = np.frombuffer(r.stdout[:n * 1080 * 1920 * 3], np.uint8).reshape(n, 1920, 1080, 3)[:, ::2, ::2]
    y = v @ np.array([.299, .587, .114])
    l05 = max(np.percentile(f, .5) for f in y); c2 = max(np.percentile(f[..., k], 2) for f in v for k in range(3))
    print("%s luma0.5%% %.0f  ch2%% %.0f %s" % (os.path.basename(p), l05, c2, "OK" if l05 <= 13 and c2 < 20 else "FAIL"))
