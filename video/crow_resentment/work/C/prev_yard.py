import sys, time, numpy as np, cv2
sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import crow_cast as G
Y = G.Yard(); outs = []
for name, cam, season, kw in [
    ("oak", G.Yard.cam("OAK_HIGH"), "frozen_morning", dict(stone="under_snow")),
    ("low", G.Yard.cam_at((-.05, .16, .55), (1.1, 1.4, 14.0), f=1100), "frozen_morning", dict(stone="under_snow", skip=("post",))),
    ("cap", G.Yard.cam_at((-.55, 1.75, -.35), (1.1, .9, 14.0), f=1000), "frozen_morning", dict(stone="under_snow", skip=("post",))),
    ("stake", G.Yard.cam("STAKEOUT_CAM"), "winter_night", dict(stone="under_snow"))]:
    t = time.time(); r = Y.render(cam, season, **kw); print(name, round(time.time() - t, 1), r["sun"], {k: tuple(np.round(v, 0)) for k, v in r["pts"].items()})
    img = np.clip(r["img"], 0, 1)
    outs.append(cv2.resize((img[..., ::-1] * 255).astype(np.uint8), (540, 960)))
cv2.imwrite("prev_yard.jpg", np.hstack(outs))
