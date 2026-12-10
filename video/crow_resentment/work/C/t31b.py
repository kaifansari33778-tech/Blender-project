import sys; sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import numpy as np, cv2, crow_cast as CC
from depthlight import Plane
import depthlight as D
outs = []
bg = np.full((1920, 1080, 3), (.85, .82, .8), np.float32)
for vy, hy, hp in [(35, 8, -10), (45, 0, -10), (50, 10, -12), (40, -5, -14)]:
    p = Plane()
    ccam = CC.crow_cam(vy, 4, 520, 1190, 105, anchor=(0, 0, 0))
    CC.Crow(pose="hunch", cond="frost_thin", frost=.8, eyes="half", head_yaw=hy, head_pitch=hp, seed=31).paint(p, ccam, (.4, -.45, .6), (.3, -1, 0), ink=9, rim_k=1.2)
    img = p.rgb + (1 - p.a[..., None]) * bg
    o = D.to8(img)[500:1300, 100:900]; o = cv2.resize(o, (400, 400)); cv2.putText(o, "%d %d %d" % (vy, hy, hp), (10, 390), 0, .8, (255, 0, 0), 2); outs.append(o)
cv2.imwrite("t31b.jpg", cv2.cvtColor(np.hstack(outs), cv2.COLOR_RGB2BGR))
