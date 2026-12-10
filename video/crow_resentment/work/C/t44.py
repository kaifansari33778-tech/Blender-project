import sys; sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import numpy as np, cv2, crow_cast as CC
cam = CC.Yard.cam_at((.62, 2.02, -.92), (3.5, 1.5, 14.0), f=4700, cy=760)
r = CC.Yard().render(cam, "winter_night", stone="under_snow", feeder=True)
x0, x1, y0, y1 = CC.WINDOW; z = CC.HOUSE_Z
print([tuple(int(v) for v in cam.pt(P)) for P in ((x0, y1, z), (x1, y1, z), (x1, y0, z), (x0, y0, z))], "ground at house", cam.pt((3.5, 0, z)))
cv2.imwrite("t44.jpg", cv2.cvtColor((np.clip(r["img"], 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2BGR)[::2, ::2])
