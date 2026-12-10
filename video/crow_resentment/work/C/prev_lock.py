import sys; sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import numpy as np, cv2, cast_C as C
from cast_C import Plane, D
L, rd, rimc = (.12, -.32, .94), (-.1, -1, 0), "#ffcf90"
outs = []
V = [(-50, 30, ("angry", "angry")), (-60, 25, ("raised", "angry")), (-45, 45, ("angry", "angry")), (-65, 15, ("angry", "angry"))]
for hy_, roll, brows in V:
    bg = Plane("#8a5a3a"); fig = Plane()
    sp = dict(eyes="open", lids=(.62, 0.0), eye_k=(.9, 1.4), brow_lr=brows[::-1], mouth="flat", mouth_w=.6, look=(-.8, -.4), mouth_lat=-30)
    # body three-quarter front-left; the head turned further (hy_) and cocked (roll)
    C.holder_fig(fig, 560, 700, 205, -30, 0, sp, L, rd, rimc, ink=13, bottom=7, hunch=1.0, roll=roll, collar_up=True, head=False)
    hp = Plane(); C.holder_head(hp, 560, 700, 205, hy_, -4, sp, L, rd, ink=13, rimc=rimc)
    M = cv2.getRotationMatrix2D((560, 700), -roll, 1.0)
    a = np.clip(cv2.warpAffine(hp.a, M, (1080, 1920)), 0, 1); rgb = np.minimum(np.clip(cv2.warpAffine(hp.rgb, M, (1080, 1920)), 0, None), a[..., None])
    img = D.compose([(bg, {})]); img = rgb + img * (1 - a[..., None])
    img = fig.rgb + img * (1 - fig.a[..., None])
    outs.append(cv2.resize(D.to8(img), (540, 960)))
cv2.imwrite("prev_lock.jpg", cv2.cvtColor(np.hstack(outs), cv2.COLOR_RGB2BGR))
