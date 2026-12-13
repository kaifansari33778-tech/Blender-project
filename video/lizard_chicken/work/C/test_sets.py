"""quick look at C's painted sets (no figures): light pass + a fitted grade, tiled at 360x640, flat gate per set"""
import sys, os, time
sys.path.insert(0, "/home/user/Blender-project/video/lizard_chicken/build")
import numpy as np, cv2
import lizard_cast as LC, cast_C as C, shotutil as U
from lizard_cast import D
names = sys.argv[1].split(",") if len(sys.argv) > 1 else [("street_wall", dict(lamp=True)), "wall_lit", "rain_street", "umbrella_ground", "rain_wall", "street_high", ("home", dict(lamp=True)), "office", ("building", dict(flood=True))]
tiles = []
for n in names:
    kw = {}
    if isinstance(n, tuple): n, kw = n
    elif "=" in n: n, k = n.split(":"); kw = {k.split("=")[0]: True}
    t0 = time.time(); s = C.SETS[n](**kw)
    raw = D.compose(s["back"] + s.get("mid", []) + s["front"])
    lp = LC.light_pass(raw, s["L"]); prm = LC.grade_clamp(LC.grade_params(lp, 34)); img = LC.finish(raw, s["L"], prm)
    g = U.flat_gate(img); bl = U.blacks(img)
    print(n, kw, "%.1fs" % (time.time() - t0), "flat %.2f%%" % (g * 100), "blacks", bl, "prm", [round(v, 3) for v in prm], "mean", round(float(img.mean() * 255), 1))
    t = cv2.resize(D.to8(img), (360, 640), interpolation=cv2.INTER_AREA)
    cv2.putText(t, n, (6, 20), cv2.FONT_HERSHEY_SIMPLEX, .55, (255, 255, 0), 1)
    tiles.append(t)
while len(tiles) % 5: tiles.append(np.zeros_like(tiles[0]))
im = np.vstack([np.hstack(tiles[i:i + 5]) for i in range(0, len(tiles), 5)])
cv2.imwrite("/tmp/claude-0/s/446857730983/scratchpad/sets.jpg", im[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 88])
