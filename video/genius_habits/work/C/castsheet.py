import os as _os
_P = _os.path.abspath(__file__)
while _P != _os.path.dirname(_P) and not _os.path.isdir(_os.path.join(_P, 'agents')): _P = _os.path.dirname(_P)
PROJECT_ROOT = _P  # the installed project folder (the one holding agents/)

import sys, os
sys.path.insert(0, _os.path.join(PROJECT_ROOT, r"video\genius_habits\build"))
import cast_C as C
from cast_C import D, Plane, ellipse
import numpy as np, cv2
L = (-.4, -.5, .7); rd = (1, -.3, 0); rimc = "#ffd0a0"
bg = Plane("#5a3a4a")
fig = Plane()
sp = dict(eyes="open", lid=.15, brows="calm", mouth="smile", look=(0, 0), mouth_lat=-30)
pos = [("friend3", 200, 420, 120, 25), ("friend2", 540, 420, 120, -20), ("friend1", 880, 420, 120, 30), ("friend4", 200, 1100, 120, -30), ("hero", 540, 1100, 120, 20)]
for who, x, y, r, yaw in pos:
    C.dressed(fig, who, x, y, r, yaw, 0, sp, L, rd, rimc, bottom=3.3)
for k, st in enumerate(("open", "half", "shut")):
    C.dressed(fig, "hero", 800 + 0, 1050 + k * 0, 100, 15, 0, sp, L, rd, rimc, bottom=2.5, hood_up=st) if k == 2 else None
img, _ = C.finish([(bg, {}), (fig, {})], dict(sun=(540, 200), glow=[(540, 200, 400, (1, .8, .6), .4)], vig=.1))
cv2.imwrite("castsheet.png", cv2.cvtColor(D.to8(img), cv2.COLOR_RGB2BGR))
