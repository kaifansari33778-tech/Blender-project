import sys; sys.path.insert(0, "/home/user/Blender-project/video/dog_farmer/build")
import numpy as np, cv2, dog_cast as DC, depthlight as D
out = []
for a in sys.argv[1:]:
    name, tod = a.split(":")
    Y = DC.Farmyard(); r = Y.render(Y.cam(name), tod, door=1.0, lamp=1.0)
    print(name, tod, {k: (tuple(round(float(x)) for x in v) if hasattr(v, '__len__') else v) for k, v in r["pts"].items()}, "lamp", r.get("lamp_xy"), "hor", r.get("horizon"))
    im = D.to8(r["img"]) if r["img"].dtype != np.uint8 else r["img"]
    out.append(cv2.resize(np.ascontiguousarray(im[..., :3][..., ::-1]), (360, 640)))
cv2.imwrite("/home/user/Blender-project/video/dog_farmer/build/work/B/yt.jpg", np.hstack(out))
