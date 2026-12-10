import os as _os
_P = _os.path.abspath(__file__)
while _P != _os.path.dirname(_P) and not _os.path.isdir(_os.path.join(_P, 'agents')): _P = _os.path.dirname(_P)
PROJECT_ROOT = _P  # the installed project folder (the one holding agents/)

import sys, os; sys.path.insert(0, _os.path.join(PROJECT_ROOT, r"video\genius_habits\build"))
import shots_A as S, numpy as np, cv2
cams = [((3.3, 1.25, 1.4), (.3, 1.75, 3.7)), ((3.4, 1.1, 2.0), (.0, 1.6, 3.0)), ((2.6, 1.2, 1.2), (1.0, 1.8, 4.6))]
outs = []
for e, t in cams:
    cam = S.aim(e, t, 540, 760, 820)
    img = S.room().render(cam, "night_bulbs", n_lit=5, scale=1)["img"]
    outs.append(cv2.resize((np.clip(img, 0, 1) * 255).astype(np.uint8)[..., ::-1], (540, 960)))
cv2.imwrite(sys.argv[1], np.hstack(outs))
