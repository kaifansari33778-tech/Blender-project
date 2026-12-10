import sys, os; sys.path.insert(0, "/home/user/Blender-project/video/dog_farmer/build")
import numpy as np, cv2, dog_cast as DC, depthlight as D
from depthlight import Plane
out = []
for kw in [eval(a) for a in sys.argv[1:]]:
    p = Plane(); p.rgb[:] = (.3, .32, .38); p.a[:] = 1
    q = Plane()
    a = kw.pop("args")
    an = DC.dog(q, *a, **kw)
    img = D.compose([(p, {}), (q, {})])
    out.append(cv2.resize(D.to8(img)[..., ::-1], (360, 640)))
    print({k: v for k, v in an.items() if k in ("head", "eye_l", "eye_r", "chest", "collar")})
cv2.imwrite("/home/user/Blender-project/video/dog_farmer/build/work/B/pv.jpg", np.hstack(out))
