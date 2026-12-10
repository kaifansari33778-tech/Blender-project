import sys, os, time, numpy as np, cv2, json
sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import cast_B as B, crow_cast as CC
from cast_B import Plane
# usage: ty.py out season eye target f cx cy [crowkw-json] [yardkw-json]
out, season = sys.argv[1], sys.argv[2]
eye = eval(sys.argv[3]); tgt = eval(sys.argv[4]); f = float(sys.argv[5]); cx = float(sys.argv[6]); cy = float(sys.argv[7])
ckw = json.loads(sys.argv[8]) if len(sys.argv) > 8 else {}
ykw = json.loads(sys.argv[9]) if len(sys.argv) > 9 else {}
cam = CC.Yard.cam_at(eye, tgt, f=f, cx=cx, cy=cy)
R = CC.Yard().render(cam, season, **ykw); print({k: tuple(int(x) for x in v) for k, v in R["pts"].items()})
an = CC.Yard.crow_anchor(cam); print("feet", [int(x) for x in an["feet"]], "ppu", round(an["ppu"], 1))
img = R["img"]
if ckw is not None and ckw != "none":
    pl = Plane()
    cr = CC.Crow(**ckw).paint(pl, cam, L=(.2, -.5, -.8), rd=(.3, -1, 0), M=an["M"], rim=CC.RIM_SILVER if "winter" in season else CC.RIM_GOLD)
    ys, xs = np.nonzero(pl.a > .5)
    if len(xs): print("crow box", xs.min(), xs.max(), ys.min(), ys.max(), "w%", round((xs.max() - xs.min()) / 10.8))
    img = img * (1 - pl.a[..., None]) + pl.rgb
print("mean V", round(float(img.max(2).mean() * 255), 1))
cv2.imwrite(out, cv2.cvtColor((np.clip(img, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2BGR)[::2, ::2])
