import sys; sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import numpy as np, cv2, crow_cast as CC
for tgt in [(7.0, 2.6, 14.0)]:
    cam = CC.Yard.cam_at((-0.2, 1.62, -2.2), tgt, f=560, cy=900)
    r = CC.Yard().render(cam, "frozen_morning", stone="under_snow", skip=("post", "fence"))
    print(tgt, "sun", [int(v) for v in r["sun"]], {k: tuple(int(x) for x in v) for k, v in r["pts"].items() if k in ("door", "window")})
    cv2.imwrite("t31c_%d.jpg" % tgt[0], cv2.cvtColor((np.clip(r["img"], 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2BGR)[::2, ::2])
