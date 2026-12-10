import sys, os, time, numpy as np, cv2
sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import cast_B as B, crow_cast as CC
from cast_B import Plane
cx = float(sys.argv[1]) if len(sys.argv) > 1 else 540
pose = sys.argv[2] if len(sys.argv) > 2 else "hunch"
hy = float(sys.argv[3]) if len(sys.argv) > 3 else 0
cam = CC.Yard.cam_at((.05, 1.98, .2), (1.15, 1.0, 14.0), f=1000, cx=cx, cy=760)
t = time.time(); R = CC.Yard().render(cam, "autumn"); print("yard", time.time() - t, R["pts"])
an = CC.Yard.crow_anchor(cam); print(an)
pl = Plane()
cr = CC.Crow(pose=pose, cond="hunched", head_yaw=hy, brow="glare").paint(pl, cam, L=(.2, -.5, -.8), rd=(.3, -1, 0), M=an["M"], rim=CC.RIM_GOLD)
ys, xs = np.nonzero(pl.a > .5); print("crow box", xs.min(), xs.max(), ys.min(), ys.max(), "w%", (xs.max() - xs.min()) / 10.8)
img = R["img"] * (1 - pl.a[..., None]) + pl.rgb
cv2.imwrite("/home/user/Blender-project/video/crow_resentment/work/B/t13.jpg", cv2.cvtColor((np.clip(img, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2BGR)[::2, ::2])
