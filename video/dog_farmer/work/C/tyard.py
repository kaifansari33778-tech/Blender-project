import sys, os, time
B = "/home/user/Blender-project/video/dog_farmer/build"; sys.path.insert(0, B); os.chdir(B)
import numpy as np, cv2
import cast_C as C, cast_C_yard as Y
from cc_base_C import Plane, D
t=time.time()
p = Plane(); L = (-.3, -.45, .85)
Y.sky(p, (-40, -40, 1120, 700), "night_moon", moon=(850, 200, 50))
Y.boards(p, [(-40, 1100), (1120, 1100), (1120, 1980), (-40, 1980)], (540, 600), 10, seed=2, dark=.4)
rd = (.6, -.6, 0)
Y.dog_body(p, 300, 500, 120, 20, L, rd, pose="sit")
Y.dog_head(p, 300, 500, 120, 20, 5, L, rd, eyes="open")
Y.dog_head(p, 780, 420, 100, 85, 0, L, rd, eyes="open", lip=1.0, whale=.8)
Y.dog_head(p, 780, 760, 90, -30, -15, L, rd, eyes="hard", ears="flat")
Y.dog_head(p, 300, 1150, 90, 125, 0, L, rd, eyes="open")
o = Y.farmer(p, 760, 1180, 110, -25, 0, dict(eyes="open", mouth="smile"), L, rd, bottom=6)
Y.farm_arm(p, o["sh_l"], (560, 1450), L, rd, 110, bend=.2)
Y.bandage(p, 560, 1450, 36, L, rd)
Y.chipped_bowl(p, 250, 1600, 300, L, rd)
Y.basin(p, 700, 1750, 260, L, rd)
img = D.compose([(p, {})]); img = np.clip(img, 0, 1)
cv2.imwrite(sys.argv[1], cv2.cvtColor((img * 255).astype(np.uint8), cv2.COLOR_RGB2BGR)[::2, ::2])
print(time.time() - t)
