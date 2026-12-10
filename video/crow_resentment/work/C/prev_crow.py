import sys; sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import numpy as np, cv2, crow_cast as CC
from depthlight import Plane
import depthlight as D
L, rd = (.15, -.4, .9), (0, -1, 0)
outs = []
for vy, hyaw, hroll, pose in [(-35, 0, 0, "perch"), (-35, 78, -14, "lockon"), (-35, -78, 14, "lockon"), (-35, 60, -40, "lockon")]:
    p = Plane("#6a4a3a")
    cam = CC.crow_cam(vy, 4, 540, 700, 95, anchor=(0, 3.0, 0))
    CC.Crow(pose=pose, cond="sleek", head_yaw=hyaw, head_roll=hroll, head_pitch=-4, crest=1.0 if pose == "lockon" else 0, brow="glare" if pose == "lockon" else "flat").paint(p, cam, L, rd, ink=11)
    img = np.clip(p.rgb + (1 - p.a[..., None]) * 0, 0, 1)
    outs.append(cv2.resize(D.to8(img), (540, 960)))
cv2.imwrite("prev_crow.jpg", cv2.cvtColor(np.hstack(outs), cv2.COLOR_RGB2BGR))
