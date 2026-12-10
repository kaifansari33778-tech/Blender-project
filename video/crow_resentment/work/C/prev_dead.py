import sys, numpy as np, cv2
sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import crow_cast as G
from crow_cast import Plane, Crow, crow_cam
outs = []
for (vy, vp, croll, wing, ppu) in [(0, 89.9, -35, .0, 120), (0, 89.9, -35, .4, 120), (40, 6, 0, .0, 140), (-140, 6, 0, 0, 140)]:
    p = Plane("#dfe6ee")
    cr = Crow(pose="lying", cond="dead", frost=.4, wing=wing, beak=.15)
    cr.legs_on = False
    cam = crow_cam(vy, vp, 540, 960, ppu, anchor=(-2.6, 0, 0), roll=croll)
    cr.paint(p, cam, L=(-.3, -.5, .8), rd=(0, -1), M=((0, 0, 0), 0, 1.0, 90))
    img = np.clip(p.rgb, 0, 1)
    outs.append(cv2.resize((img[..., ::-1] * 255).astype(np.uint8), (540, 960)))
cv2.imwrite("prev_dead.jpg", np.hstack(outs))
