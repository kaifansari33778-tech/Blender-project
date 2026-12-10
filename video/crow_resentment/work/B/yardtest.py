import sys, os, time; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "build"))
import numpy as np, cv2, crow_cast as CC, cast_B as B
Y = CC.Yard()
tiles = []
for name, season, kw in [("STAKEOUT_CAM", "autumn", {}), ("STAKEOUT_CAM", "winter_night", dict(stone="under_snow")), ("OAK_HIGH", "late_autumn", {}), ("OAK_HIGH", "winter", dict(stone="under_snow")), ("LANE_NIGHT", "winter_night", dict(stone="under_snow"))]:
    t = time.time(); cam = CC.Yard.cam(name)
    r = Y.render(cam, season, **kw)
    print(name, season, "%.1fs" % (time.time() - t), {k: (round(v[0]), round(v[1])) for k, v in r["pts"].items()}, "sun", r.get("sun"))
    img = B.D.to8(np.clip(r["img"], 0, 1))
    tl = cv2.resize(img, (360, 640)); cv2.putText(tl, name + " " + season, (5, 625), 0, .45, (255, 255, 0), 1); tiles.append(tl)
cv2.imwrite(os.path.join(os.path.dirname(__file__), "yard.jpg"), cv2.cvtColor(np.hstack(tiles), cv2.COLOR_RGB2BGR))
