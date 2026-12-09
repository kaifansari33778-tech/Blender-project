import os as _os
_P = _os.path.abspath(__file__)
while _P != _os.path.dirname(_P) and not _os.path.isdir(_os.path.join(_P, 'agents')): _P = _os.path.dirname(_P)
PROJECT_ROOT = _P  # the installed project folder (the one holding agents/)

import sys, os; sys.path.insert(0, _os.path.join(PROJECT_ROOT, r"video\genius_habits\build"))
import numpy as np, cv2
import genius_cast as G
from genius_cast import D, Plane
out = []
VY = -125
for kw in (dict(head_pitch=-25, head_yaw=20), dict(head_pitch=-25, head_yaw=30, head_roll=-22), dict(head_pitch=-30, head_yaw=-10), dict(head_pitch=-30, head_yaw=-10, head_roll=22)):
    bg = Plane("#5a4a6a"); p = Plane(); p.ink_k = 1.2
    cam = G.cat_cam(VY, -8, 540, 900, 95, anchor=(0, 2.0, 0))
    G.Cat("sit", **kw).paint(p, cam, L=(-.45, -.55, .7), rd=(1, -.4, 0), ink=10)
    ys, xs = np.nonzero(p.a > .5); print(xs.min(), xs.max(), ys.min(), ys.max())
    img = D.compose([(bg, {}), (p, {})])
    out.append(cv2.resize(D.to8(img), (360, 640)))
cv2.imwrite("tcat2.jpg", cv2.cvtColor(np.hstack(out), cv2.COLOR_RGB2BGR))
