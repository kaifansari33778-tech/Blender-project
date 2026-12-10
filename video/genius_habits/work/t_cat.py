import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "build"))
import numpy as np, cv2
import genius_cast as G
from genius_cast import D, Plane
out = []
specs = [("sit", 25, 8, {}), ("sit", -60, 5, dict(eyes="half")), ("loaf", 30, 12, dict(head_yaw=-30, look=(.8, 0))), ("stand", 80, 8, {}),
         ("leap", 70, 5, {}), ("curl", 20, 45, dict(eyes="closed")), ("sit_paw", 15, -10, dict(paw=(.55, 1.3, 1.9))), ("chatter", -85, 0, dict(head_pitch=-20, mouth="chatter"))]
for pose, vy, vp, kw in specs:
    bg = Plane("#5a6a7a"); p = Plane(); p.ink_k = 1.2
    cam = G.cat_cam(vy, vp, 540, 1000, 150, anchor=(0, 2.0, 0))
    G.Cat(pose, **kw).paint(p, cam, L=(-.45, -.55, .7), rd=(1, -.4, 0), ink=10)
    img = D.compose([(bg, {}), (p, {})])
    out.append(cv2.resize(D.to8(img), (270, 480)))
sheet = np.hstack(out)
cv2.imwrite(sys.argv[1], cv2.cvtColor(sheet, cv2.COLOR_RGB2BGR))
