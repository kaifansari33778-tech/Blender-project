import sys, os, time; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "build"))
import numpy as np, cv2
import genius_cast as G
from genius_cast import D
R = G.Bedroom()
out = []
for eye, tgt, tod, nl in [((3.6, 1.5, .5), (1.2, 1.0, 3.6), "morning", 1), ((2.2, 1.1, 2.0), (2.3, 1.2, 4.4), "night_lamp", 0), ((3.0, 1.3, 3.4), (0, 1.6, 2.2), "night_bulbs", 3), ((.6, 1.2, 1.0), (3.8, 1.0, 3.0), "overcast", 2)]:
    cam = G.Cam(eye, tgt, f=900)
    t = time.time(); r = R.render(cam, tod, n_lit=nl); print(tod, time.time() - t)
    out.append(cv2.resize(D.to8(np.clip(r["img"] * 1.0, 0, 1)), (360, 640)))
cv2.imwrite(sys.argv[1], cv2.cvtColor(np.hstack(out), cv2.COLOR_RGB2BGR))
