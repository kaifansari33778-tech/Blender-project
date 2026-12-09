import os as _os
_P = _os.path.abspath(__file__)
while _P != _os.path.dirname(_P) and not _os.path.isdir(_os.path.join(_P, 'agents')): _P = _os.path.dirname(_P)
PROJECT_ROOT = _P  # the installed project folder (the one holding agents/)

import sys; sys.path.insert(0, _os.path.join(PROJECT_ROOT, r"video\genius_habits\build"))
import numpy as np, cv2, shots_C2 as S2, shots_C as S1, cast_C as C
out = []
for mod, fn, kw in ((S2, "_s29_build", dict(glint=1.0)), (S2, "_s33_build", dict(charge=1.0, cat_eyes="half")), (S2, "_s38_build", {}), (S2, "_s41_build", dict(yaw=30)),
                    (S2, "_s37_build", {}), (S1, "_s32_build", dict(stage="shut")), (S1, "_hw_build", dict(scene="34", f4="wave"))):
    r = getattr(mod, fn)(**kw); ly, Lp, oc = r[:3]
    img, _ = C.finish(ly, Lp, None, median=31, occl=oc)
    im = (np.clip(img, 0, 1) * 255).astype(np.uint8); cv2.rectangle(im, (0, 1290), (1079, 1440), (0, 255, 0), 3)
    out.append(cv2.resize(im, (360, 640)))
cv2.imwrite(sys.argv[1], cv2.cvtColor(np.hstack(out), cv2.COLOR_RGB2BGR))
