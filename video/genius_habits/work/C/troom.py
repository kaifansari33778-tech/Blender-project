import os as _os
_P = _os.path.abspath(__file__)
while _P != _os.path.dirname(_P) and not _os.path.isdir(_os.path.join(_P, 'agents')): _P = _os.path.dirname(_P)
PROJECT_ROOT = _P  # the installed project folder (the one holding agents/)

import sys, os, time; sys.path.insert(0, _os.path.join(PROJECT_ROOT, r"video\genius_habits\build"))
import numpy as np, cv2
import genius_cast as G
from genius_cast import D, Plane
R = G.Bedroom()
out = []
for eye, tgt, tod, nl in [((1.0, .8, 2.3), (0, 1.75, 2.7), "dusk", 4), ((1.6, 1.9, 2.6), (.3, .5, 2.9), "blue_hour", 5), ((1.2, 1.15, 2.6), (2.4, 1.3, 4.4), "blue_hour", 5)]:
    cam = G.Cam(eye, tgt, f=900)
    t = time.time(); r = R.render(cam, tod, n_lit=nl); print(tod, time.time() - t)
    pl = Plane(); pl.rgb = r["img"].copy(); pl.a[:] = 1
    G.bulbs(pl, cam, n_lit=nl)
    out.append(cv2.resize(D.to8(np.clip(pl.rgb, 0, 1)), (360, 640)))
cv2.imwrite("troom.jpg", cv2.cvtColor(np.hstack(out), cv2.COLOR_RGB2BGR))
