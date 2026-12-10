import sys, os, time; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "build"))
import numpy as np, skia, cv2
import shots_A as A
n = int(sys.argv[1]); frames = [int(x) for x in sys.argv[2].split(",")]; out = sys.argv[3]
f0 = {1: 0, 2: 109, 3: 188, 4: 249, 5: 417, 6: 510, 7: 622, 8: 709, 9: 797, 10: 974, 11: 1034, 12: 1161, 13: 1235}[n]
ims = []
for f in frames:
    t = time.time()
    sf = skia.Surface(1080, 1920); c = sf.getCanvas(); c.clear(skia.ColorBLACK)
    st = dict(id=n, f0=f0, beats=False, camera=dict(scale=1.0, cx=540, cy=960, rot=0), actors={}, overlays={})
    A.SHOTS[n](c, f, st)
    im = np.frombuffer(sf.makeImageSnapshot().tobytes(), np.uint8).reshape(1920, 1080, 4)[..., :3].copy()
    cv2.rectangle(im, (0, 1290), (1079, 1440), (0, 0, 255), 2)
    ims.append(im); print(f, "%.1fs" % (time.time() - t))
cv2.imwrite(out, np.hstack(ims) if len(ims) > 1 else ims[0])
