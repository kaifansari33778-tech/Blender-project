import sys, time
sys.path.insert(0, "/home/user/Blender-project/video/lizard_chicken/build")
import numpy as np, cv2, lizard_cast as LC
from lizard_cast import D
RW = LC.RiverWorld()
jobs = [("NEW_ARRIVE", "morning", {}), ("SCAN", "morning", {}), ("STILL_LOW", "dusk", {}), ("ROOST_FOOT", "late_dusk", {}),
        ("MOON_GUARD", "night", {}), ("NR_CAM", "night", dict(new_pile=1)), ("GATE", "night", {}), ("REFLECT", "night", {}),
        ("NR_CAM", "bluehour", dict(new_pile=2)), ("REEDS_RUN", "bluehour", {}), ("CHIN_TUCK", "bluehour", {})]
tiles = []
for cam, tod, kw in jobs:
    t0 = time.time(); r = RW.render(RW.cam(cam), tod, **kw)
    img = LC.light_pass(r["img"], r["L"], r["occl"])
    print(cam, tod, "%.1fs" % (time.time() - t0), "pts", {k: tuple(int(v) for v in np.ravel(p)[:2]) for k, p in r["pts"].items() if np.ravel(p).size >= 2} , flush=True)
    t = cv2.resize(D.to8(img), (300, 534), interpolation=cv2.INTER_AREA)
    cv2.putText(t, cam + " " + tod, (4, 18), cv2.FONT_HERSHEY_SIMPLEX, .45, (255, 255, 0), 1); tiles.append(t)
while len(tiles) % 6: tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite("/tmp/claude-0/s/446857730983/scratchpad/plates.jpg", np.vstack([np.hstack(tiles[i:i+6]) for i in range(0, len(tiles), 6)])[..., ::-1])
