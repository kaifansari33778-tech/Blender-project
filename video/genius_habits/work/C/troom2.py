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
for eye, tgt, f in [((2.0, .78, 2.0), (0, 1.45, 2.3), 620), ((2.2, .9, 2.4), (0, 1.5, 2.4), 560)]:
    cam = G.Cam(eye, tgt, f=f)
    print([tuple(int(v) for v in cam.pt((.05,float(G.string_y(z))-.09,z))) for z in G.BULB_Z])
    r = R.render(cam, "dusk", n_lit=4)
    pl = Plane(); pl.rgb = r["img"].copy(); pl.a[:] = 1
    G.bulbs(pl, cam, n_lit=4)
    out.append(cv2.resize(D.to8(np.clip(pl.rgb, 0, 1)), (360, 640)))
cv2.imwrite("troom2.jpg", cv2.cvtColor(np.hstack(out), cv2.COLOR_RGB2BGR))
