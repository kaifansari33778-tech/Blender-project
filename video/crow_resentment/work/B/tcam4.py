import sys; sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import numpy as np, cv2, crow_cast as CC
from cast_B import Plane
e, t, f, cx, cy, hd, season = eval(sys.argv[1]), eval(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]), sys.argv[7]
cam = CC.Yard.cam_at(e, t, f=f, cx=cx, cy=cy)
R = CC.Yard().render(cam, season, stone="under_snow" if "winter" in season else "visible")
an = CC.Yard.crow_anchor(cam); p = Plane()
CC.Crow(pose="hunch", cond="puffed", head_yaw=float(sys.argv[8]) if len(sys.argv) > 8 else 15).paint(p, cam, L=(.45, -.55, .55), rd=(.6, -.8, 0), M=(an["M"][0], hd, an["M"][2]), rim=CC.RIM_SILVER)
ys, xs = np.nonzero(p.a > .5); print("w%", round((xs.max() - xs.min()) / 10.8), "pts", {k: tuple(int(v) for v in q) for k, q in R["pts"].items() if k in ("door", "window", "stone")})
img = R["img"] * (1 - p.a[..., None]) + p.rgb
cv2.imwrite(sys.argv[9] if len(sys.argv) > 9 else "c.jpg", cv2.cvtColor((np.clip(img, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2BGR)[::3, ::3])
