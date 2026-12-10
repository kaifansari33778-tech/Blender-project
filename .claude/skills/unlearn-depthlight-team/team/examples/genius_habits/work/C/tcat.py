import os as _os
_P = _os.path.abspath(__file__)
while _P != _os.path.dirname(_P) and not _os.path.isdir(_os.path.join(_P, 'agents')): _P = _os.path.dirname(_P)
PROJECT_ROOT = _P  # the installed project folder (the one holding agents/)

import sys, os; sys.path.insert(0, _os.path.join(PROJECT_ROOT, r"video\genius_habits\build"))
import numpy as np, cv2
import genius_cast as G
from genius_cast import D, Plane
out = []
specs = [("sit", 150, 5, dict(head_pitch=-35, head_yaw=15)), ("sit", 150, 5, dict(head_pitch=-35, head_yaw=-20, head_roll=18)),
         ("curl", 10, 35, dict(eyes="open", lid=.4)), ("curl", 10, 35, dict(eyes="closed")), ("curl", 80, 5, dict(eyes="closed"))]
for pose, vy, vp, kw in specs:
    bg = Plane("#5a4a6a"); p = Plane(); p.ink_k = 1.2
    cam = G.cat_cam(vy, vp, 540, 1000, 150, anchor=(0, 2.0, 0))
    try:
        G.Cat(pose, **kw).paint(p, cam, L=(-.45, -.55, .7), rd=(1, -.4, 0), ink=10)
    except Exception as e: print(pose, e)
    img = D.compose([(bg, {}), (p, {})])
    out.append(cv2.resize(D.to8(img), (360, 640)))
cv2.imwrite("tcat.jpg", cv2.cvtColor(np.hstack(out), cv2.COLOR_RGB2BGR))
