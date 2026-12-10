import os as _os
_P = _os.path.abspath(__file__)
while _P != _os.path.dirname(_P) and not _os.path.isdir(_os.path.join(_P, 'agents')): _P = _os.path.dirname(_P)
PROJECT_ROOT = _P  # the installed project folder (the one holding agents/)

import sys; sys.path.insert(0, _os.path.join(PROJECT_ROOT, r"video\genius_habits\build"))
import numpy as np, cv2, genius_cast as G
from genius_cast import D
R = G.Bedroom(); cam = G.Cam((2.0, .8, 2.0), (0, 1.0, 2.4), f=620)
r = R.render(cam, "dusk", n_lit=4, scale=2)
img = D.to8(r["img"]).copy()
for P, col in (((.7, .55, 3.38), (255, 0, 0)), ((0, 1.05, 3.76), (0, 255, 0)), ((.05, 1.9, 3.35), (0, 0, 255)), ((.05, 1.9, .95), (255, 255, 0))):
    x, y = cam.pt(P); cv2.circle(img, (int(x), int(y)), 30, col, 8)
cv2.imwrite("troom3.jpg", cv2.cvtColor(cv2.resize(img, (540, 960)), cv2.COLOR_RGB2BGR))
