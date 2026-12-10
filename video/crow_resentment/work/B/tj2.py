import sys; sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import numpy as np, cv2, crow_cast as CC
from cast_B import Plane
tiles = []
for vy, vp, w in ((90, -4, .4), (60, -25, .8), (40, -15, 1.0), (120, -20, .6), (-60, -25, .8)):
    p = Plane(); p.rgb[:] = .7; p.a[:] = 1
    cam = CC.crow_cam(vy, vp, 540, 1000, 70, anchor=(0, 3, 0))
    CC.Crow(species="jay", pose="fly", wing=w, crest=.3, hold="acorn").paint(p, cam, L=(.35, -.55, .55), rd=(.4, -1, 0), ink=8)
    tiles.append((np.clip(p.rgb, 0, 1) * 255).astype(np.uint8)[500:1500, 40:1040, ::-1])
cv2.imwrite("tj2.jpg", np.hstack(tiles)[::4, ::4])
