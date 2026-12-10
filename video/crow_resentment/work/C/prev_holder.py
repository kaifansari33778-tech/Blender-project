import sys, os, time
sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import numpy as np, cv2
import cast_C as C
from cast_C import Plane, D
L, rd, rimc = (.2, -.35, .9), (0, -1, 0), "#ffc890"
outs = []
for roll, hunch, sp in [(0, 0, dict(eyes="open", lid=.2, brows="calm", mouth="smile", look=(-.4, 0))),
                        (50, 1, dict(eyes="open", lids=(0.0, .55), eye_k=(1.25, .95), brow_lr=("up", "angry"), mouth="flat", look=(-.7, 0))),
                        (-50, 1, dict(eyes="open", lids=(0.0, .55), eye_k=(1.25, .95), brow_lr=("up", "angry"), mouth="flat", look=(-.7, 0))),
                        (0, 1, dict(eyes="open", lid=.4, brows="sad", mouth="flat", look=(-.3, .2)))]:
    t = time.time()
    bg = Plane("#6a4a3a"); fig = Plane()
    sp = dict(sp, mouth_lat=-30)
    C.holder_fig(fig, 560, 700, 200, -25, 0, sp, L, rd, rimc, roll=roll, hunch=hunch, frost=1.0 if roll == 0 and hunch else 0)
    D.silhouette_rim(fig, (0, -1), rimc, width=10, k=.7)
    img, prm = C.finish([(bg, {}), (fig, {})], dict(sun=(540, 300), glow=[(540, 300, 400, (1, .8, .6), .3, 1.5)], vig=.2))
    outs.append(cv2.resize(D.to8(img), (540, 960))); print(time.time() - t)
cv2.imwrite("prev_holder.jpg", cv2.cvtColor(np.hstack(outs), cv2.COLOR_RGB2BGR))
