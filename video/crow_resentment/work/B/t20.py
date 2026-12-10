import sys; sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import numpy as np, cv2, crow_cast as CC
from cast_B import Plane
tiles = []
for vy, vp, hy in [(30, -22, -40), (40, -22, 0), (-30, -22, 30), (-40, -20, 60), (20, -25, -60)]:
    p = Plane(); p.rgb[:] = .7; p.a[:] = 1
    cam = CC.crow_cam(vy, vp, 540, 1500, 120, anchor=(0, 0, 0))
    CC.Crow(pose="hunch", cond="puffed", head_yaw=hy, head_pitch=-6, crest=.2, brow="glare").paint(p, cam, L=(.4, -.55, .55), rd=(.5, -1, 0), ink=12, rim=CC.RIM_SILVER)
    t = (np.clip(p.rgb, 0, 1) * 255).astype(np.uint8)[700:1600, 90:990, ::-1].copy(); cv2.putText(t, "%d %d %d" % (vy, vp, hy), (10, 50), 0, 1.4, (0, 0, 255), 3); tiles.append(t)
cv2.imwrite("t20.jpg", np.hstack(tiles)[::3, ::3])
p = Plane(); p.rgb[:] = .7; p.a[:] = 1; tiles = []
for vy, vp in [(-80, -40), (-90, -60), (0, -70), (-60, -30)]:
    p = Plane(); p.rgb[:] = .7; p.a[:] = 1
    CC.roost_crow(pose="fly", wing=.6).paint(p, CC.crow_cam(vy, vp, 540, 960, 50, anchor=(0, 3, 0)), L=(.4, -.55, .55), rd=(.5, -1, 0), ink=5, rim=CC.RIM_SILVER)
    t = (np.clip(p.rgb, 0, 1) * 255).astype(np.uint8)[660:1260, 240:840, ::-1].copy(); cv2.putText(t, "%d %d" % (vy, vp), (10, 50), 0, 1.4, (0, 0, 255), 3); tiles.append(t)
cv2.imwrite("t20b.jpg", np.hstack(tiles)[::2, ::2])
