import os as _os
_P = _os.path.abspath(__file__)
while _P != _os.path.dirname(_P) and not _os.path.isdir(_os.path.join(_P, 'agents')): _P = _os.path.dirname(_P)
PROJECT_ROOT = _P  # the installed project folder (the one holding agents/)

import sys, os, time; sys.path.insert(0, _os.path.join(PROJECT_ROOT, r"video\genius_habits\build"))
import numpy as np, cv2
import genius_cast as G
from genius_cast import D
R = G.Bedroom(); out=[]
for eye, tgt, tod, nl, f in [((2.6, 2.4, 1.2), (.7, .5, 3.0), "night_bulbs", 3, 700), ((2.9, 1.2, 1.3), (.6, .9, 3.2), "night_bulbs", 3, 760),
                             ((2.5, 1.0, 2.2), (.4, .9, 3.4), "night_moon", 4, 800), ((3.2, 1.5, .9), (.6, 1.0, 2.6), "overcast", 2, 700)]:
    cam = G.Cam(eye, tgt, f=f); t=time.time(); r = R.render(cam, tod, n_lit=nl); print(tod, round(time.time()-t,1))
    pl = G.Plane(); G.bulbs(pl, cam, n_lit=nl)
    img = D.compose([(pl, {})], base=r["img"]) if "base" in D.compose.__code__.co_varnames else r["img"]
    out.append(cv2.resize(D.to8(np.clip(img,0,1)), (360, 640)))
cv2.imwrite(sys.argv[1], cv2.cvtColor(np.hstack(out), cv2.COLOR_RGB2BGR))
