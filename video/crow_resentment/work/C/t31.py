import sys; sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import numpy as np, cv2, crow_cast as CC
from depthlight import Plane
import depthlight as D
outs = []
cam = CC.Yard.cam_at((-0.2, 1.62, -2.2), (1.8, 2.6, 14.0), f=620, cy=900)
r = CC.Yard().render(cam, "frozen_morning", stone="under_snow", skip=("post", "fence"))
print("sun", r["sun"], "pts", {k: tuple(int(x) for x in v) for k, v in r["pts"].items()})
bg = r["img"].astype(np.float32)
for vy, eyes in [(25, "half"), (35, "half"), (155, "half")]:
    p = Plane()
    ccam = CC.crow_cam(vy, 4, 520, 1190, 105, anchor=(0, 0, 0))
    CC.Crow(pose="hunch", cond="frost_thin", frost=.8, eyes=eyes, head_yaw=-8, head_pitch=-6).paint(p, ccam, (.4, -.45, .6), (.3, -1, 0), ink=9, rim_k=1.2)
    img = p.rgb + (1 - p.a[..., None]) * bg
    ys, xs = np.nonzero(p.a > .5); print(vy, "w", xs.max() - xs.min(), "h", ys.max() - ys.min(), ys.min(), ys.max())
    o = cv2.resize(D.to8(img), (432, 768)); cv2.putText(o, "%d" % vy, (10, 740), 0, 1, (255, 0, 0), 2); outs.append(o)
cv2.imwrite("t31.jpg", cv2.cvtColor(np.hstack(outs), cv2.COLOR_RGB2BGR))
