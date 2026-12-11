import sys
sys.path.insert(0, "/home/user/Blender-project/video/friends/build")
import numpy as np, cv2
import friends_cast as FC
from friends_cast import Plane, D
L = (-.35, -.45, .82); rd = (-.6, -.8)
S = "/tmp/claude-0/s/446857730983/scratchpad/"
def bg():
    yy = np.linspace(0, 1, 1920)[:, None, None]
    top = np.array(D.C("#f2c27a")); bot = np.array(D.C("#56703a"))
    img = np.where(yy < .45, top * (1 - yy) + np.array(D.C("#a8b850")) * yy, bot * 1.0)
    return np.broadcast_to(img, (1920, 1080, 3)).astype(np.float32).copy()
out = []
for name, st in (("exit f6", FC.rope_state(6)), ("cobweb", FC.rope_state(6, cobwebs=True, snow=.6))):
    p = Plane()


    path = [(330, 470), (470, 560), (560, 600), (470, 540), (330, 450), (180, 350), (40, 260)]
    FC.rope(p, path, 34, L, rd, state=st, w1=10, tufts=(.38, .5, .6, .7, .8, .9))
    out.append(D.compose([(p, {})], base=bg()))
p = Plane()
p.flat(D.ellipse(540, 900, 520, 700), "#2f5d3a")
FC.knot(p, 540, 860, 600, L, rd)
FC.carabiner(p, 830, 960, 90, L, rd)
out.append(D.compose([(p, {})], base=bg()))
full = np.concatenate([np.clip(o, 0, 1) for o in out], 1)
cv2.imwrite(S + "rope_full.jpg", cv2.cvtColor((full * 255).astype(np.uint8), cv2.COLOR_RGB2BGR))
small = np.concatenate([cv2.resize(np.clip(o, 0, 1), (270, 480), interpolation=cv2.INTER_AREA) for o in out], 1)
cv2.imwrite(S + "rope_small.png", cv2.cvtColor((small * 255).astype(np.uint8), cv2.COLOR_RGB2BGR))
