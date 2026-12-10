import sys; sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import numpy as np, cv2, crow_cast as CC
for eye, tgt, f in [((-1.2, 1.75, -2.6), (0.6, 1.5, 14.0), 1500), ((-1.2, 1.75, -2.6), (1.2, 1.7, 14.0), 1700)]:
    cam = CC.Yard.cam_at(eye, tgt, f=f, cy=900)
    x0, x1, y0, y1 = CC.WINDOW; z = CC.HOUSE_Z
    q = [tuple(int(v) for v in cam.pt(P)) for P in ((x0, y1, z), (x1, y0, z))]
    print(eye, tgt, f, "window", q, "post top", [int(v) for v in cam.pt(CC.POST_TOP)], "door", [int(v) for v in cam.pt((1.0, 1.0, z))])
r = CC.Yard().render(cam, "winter_night", stone="under_snow", feeder=True, skip=("post",))
cv2.imwrite("t46.jpg", cv2.cvtColor((np.clip(r["img"], 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2BGR)[::2, ::2])
