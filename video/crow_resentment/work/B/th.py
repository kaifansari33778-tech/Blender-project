import sys; sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import numpy as np, cv2, crow_cast as CC, shots_B as S
from cast_B import Plane
cam = S.s13_cam(); tiles = []
for hd, hy in [(60, 0), (60, 30), (-60, 0), (90, 0), (45, 40)]:
    p = Plane(); p.rgb[:] = .7; p.a[:] = 1
    an = CC.Yard.crow_anchor(cam); M = (an["M"][0], hd, an["M"][2])
    CC.Crow(pose="hunch", cond="hunched", head_yaw=hy, brow="flat").paint(p, cam, L=(.45, -.55, .55), rd=(.75, -.65, 0), M=M, rim=CC.RIM_GOLD)
    t = (np.clip(p.rgb, 0, 1) * 255).astype(np.uint8)[750:1450, 0:600, ::-1].copy()
    cv2.putText(t, "%d %d" % (hd, hy), (10, 40), 0, 1.2, (0, 0, 255), 2); tiles.append(t)
cv2.imwrite("th.jpg", np.hstack(tiles)[::2, ::2])
