import os as _os
_P = _os.path.abspath(__file__)
while _P != _os.path.dirname(_P) and not _os.path.isdir(_os.path.join(_P, 'agents')): _P = _os.path.dirname(_P)
PROJECT_ROOT = _P  # the installed project folder (the one holding agents/)

import sys; sys.path.insert(0, _os.path.join(PROJECT_ROOT, r"video\genius_habits\build"))
import numpy as np, cv2, genius_cast as G, cast_C as C, shots_C2 as S
from genius_cast import D, Plane
out=[]
for L, rd in (((-.15, -.5, .85), (-1, -.5, 0)), ((-.45, -.55, .7), (1, -.4, 0))):
    bg = Plane("#e0a492"); p = Plane(); p.ink_k = 1.2
    cm = G.cat_cam(-142, -10, 560, 1120, 126, anchor=(0, 2.0, 0))
    G.Cat("sit", eyes="open", head_pitch=-34, head_yaw=24, head_roll=-14).paint(p, cm, L=L, rd=rd, ink=12)
    out.append(cv2.resize(D.to8(D.compose([(bg, {}), (p, {})])), (432, 768)))
ly, Lp, oc = S._s30_build(); img, _ = C.finish(ly, Lp, None, median=40, occl=oc); out.append(cv2.resize(D.to8(np.clip(img,0,1)), (432, 768)))
print(np.median(img[700:1300, 400:700].reshape(-1,3),0))
cv2.imwrite("tcat3.jpg", cv2.cvtColor(np.hstack(out), cv2.COLOR_RGB2BGR))
