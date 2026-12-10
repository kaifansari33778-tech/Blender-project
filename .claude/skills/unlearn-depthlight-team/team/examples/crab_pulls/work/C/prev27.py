import os as _os
_P = _os.path.abspath(__file__)
while _P != _os.path.dirname(_P) and not _os.path.isdir(_os.path.join(_P, 'agents')): _P = _os.path.dirname(_P)
PROJECT_ROOT = _P  # the installed project folder (the one holding agents/)

import sys
sys.path.insert(0, _os.path.join(PROJECT_ROOT, r"video\crab_pulls\build"))
import shots_C as S, cast_C as C, cv2, numpy as np
ims = []; prm = None
for k in range(4):
    ly, Lp, oc, _ = S._s27_build2(level=k); img, p2 = C.finish(ly, Lp, prm, median=S.S27_MED, occl=oc); prm = prm or p2
    a = C.rgba8(img); ims.append(cv2.resize(cv2.cvtColor(a, cv2.COLOR_RGBA2BGR) if a.shape[2] == 4 else a, (360, 640)))
cv2.imwrite("sheet27.jpg", np.hstack(ims))
