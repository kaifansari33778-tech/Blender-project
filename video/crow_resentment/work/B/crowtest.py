import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "build"))
import numpy as np, cv2, cast_B as B, crow_cast as CC
from cast_B import Plane
import itertools
tiles = []
for (pose, cond, yaw, pitch, hy) in [("hunch", "puffed", 35, -8, 0), ("hunch", "puffed", 35, -8, -30), ("lockon", "puffed", 35, -8, -60), ("perch", "thin", 90, 0, 0), ("hunch", "frost_thin", -35, -15, 0), ("lockon", "hunched", 150, 12, 0)]:
    pl = Plane(); pl.rgb[:] = (.55, .62, .72); pl.a[:] = 1
    cam = CC.crow_cam(yaw, pitch, 540, 900, 170)
    cr = CC.Crow(pose=pose, cond=cond, head_yaw=hy, crest=.2).paint(pl, cam, L=(.25, -.5, .6), rd=(.45, -1, 0), rim=CC.RIM_SILVER)
    img = B.D.to8(pl.straight()); a = pl.a
    ys, xs = np.nonzero(a < 2)  # dummy
    t = cv2.resize(img, (360, 640)); cv2.putText(t, f"{pose} {cond} y{yaw} p{pitch} h{hy}", (5, 630), 0, .45, (255, 255, 0), 1); tiles.append(t)
    print(pose, cond, "head_px", round(cr.head_px, 1))
g = np.hstack(tiles); cv2.imwrite(os.path.join(os.path.dirname(__file__), "crowtest.png"), cv2.cvtColor(g, cv2.COLOR_RGB2BGR))
