import sys; sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import numpy as np, cv2, crow_cast as CC
from cast_B import Plane
tiles = []
for vy, hy in ((40, -25), (40, -95), (40, 60), (-40, 60), (-40, -40), (90, 0)):
    p = Plane(); p.rgb[:] = .7; p.a[:] = 1
    cam = CC.crow_cam(vy, -6, 540, 1300, 92, anchor=(0, 0, 0))
    CC.Crow(species="jay", pose="perch", crest=.3, hold="acorn", head_yaw=hy).paint(p, cam, L=(.35, -.55, .55), rd=(.4, -1, 0), ink=8)
    tiles.append((np.clip(p.rgb, 0, 1) * 255).astype(np.uint8)[600:1400, 140:940, ::-1])
cv2.imwrite("tj.jpg", np.hstack(tiles)[::3, ::3])
