import sys; sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import numpy as np, cv2, crow_cast as CC
from depthlight import Plane
import depthlight as D
L, rd = (.15, -.4, .9), (0, -1, 0)
outs = []
for hyaw, hroll in [(40, 14), (60, -14), (78, -14), (78, 25), (60, 35)]:
    p = Plane("#8a6a4a")
    cam = CC.crow_cam(32, 2, 540, 700, 110, anchor=(0, 3.4, 0))
    CC.Crow(pose="lockon", cond="sleek", head_yaw=hyaw, head_roll=hroll, head_pitch=-4, crest=1.0, brow="glare").paint(p, cam, L, rd, ink=11)
    img = p.rgb + (1 - p.a[..., None]) * np.array([.55, .42, .3], np.float32)
    o = cv2.resize(D.to8(img), (432, 768)); cv2.putText(o, "%d %d" % (hyaw, hroll), (10, 740), 0, 1, (255, 255, 255), 2); outs.append(o)
cv2.imwrite("prev_crow2.jpg", cv2.cvtColor(np.hstack(outs), cv2.COLOR_RGB2BGR))
