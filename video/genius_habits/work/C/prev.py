import os as _os
_P = _os.path.abspath(__file__)
while _P != _os.path.dirname(_P) and not _os.path.isdir(_os.path.join(_P, 'agents')): _P = _os.path.dirname(_P)
PROJECT_ROOT = _P  # the installed project folder (the one holding agents/)

import sys, os, time; sys.path.insert(0, _os.path.join(PROJECT_ROOT, r"video\genius_habits\build"))
import numpy as np, cv2, shots_C2 as S, cast_C as C
out = []
for spec in sys.argv[2:]:
    fn, kw = spec.split(":", 1) if ":" in spec else (spec, "")
    kw = eval("dict(%s)" % kw)
    t = time.time(); ly, Lp, oc = getattr(S, fn)(**kw); img, _ = C.finish(ly, Lp, None, median=31, occl=oc)
    print(spec, round(time.time() - t, 1))
    im = (np.clip(img, 0, 1) * 255).astype(np.uint8)
    cv2.rectangle(im, (0, 1290), (1079, 1440), (0, 255, 0), 3)
    out.append(cv2.resize(im, (432, 768)))
cv2.imwrite(sys.argv[1], cv2.cvtColor(np.hstack(out), cv2.COLOR_RGB2BGR))
