"""the jupan at phone size: two 1080x1920 frames carrying the jupan at the sizes the shots use (B 21: w 180 and 330; B 34: w 500 tilt .35;
A 10: w 440; C: w ~250 at ang 90), shrunk to 270x480 and shown side by side (each also 2x nearest so the pixels can be judged), plus one
full-size close-up. Writes build/work/A/jupan_test.png.  python3 build/work/A/jupan_test.py"""
import os, sys
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..")))
import mountain_cast as MC
from mountain_cast import Plane, D, W, H

L = (-.35, -.45, .82); rd = (.5, -1)
def frame(items, bg):
    p = Plane()
    for (x, y, w, ang, yr, mo, tilt) in items:
        MC.jupan(p, x, y, w, ang, L, rd, state=MC.jupan_state(yr, mo), tilt=tilt)
    base = np.ones((H, W, 3), np.float32) * np.array(bg, np.float32)
    img = D.compose([(p, {})], base=base)
    return (np.clip(img, 0, 1) * 255).astype(np.uint8)

A = frame([(200, 300, 180, 0, 3, 0, 0), (640, 360, 330, 0, 2, 10, 0), (470, 930, 500, -6, 6, 0, .35), (300, 1550, 250, 90, 3, 0, 0),
           (780, 1550, 250, 0, 2.5, 0, 0)], (.42, .52, .36))
B = frame([(540, 980, 440, 0, 3, 0, 0), (250, 400, 180, 0, 12, 0, 0), (800, 400, 230, 70, 2, 10, 0), (540, 1600, 400, 0, 0, 0, 0)], (.30, .34, .48))
small = [cv2.resize(x, (270, 480), interpolation=cv2.INTER_AREA) for x in (A, B)]
big2 = [cv2.resize(s, (540, 960), interpolation=cv2.INTER_NEAREST) for s in small]
close = cv2.resize(A[700:1160, 200:740], (540, 460), interpolation=cv2.INTER_AREA)
col1 = np.vstack([small[0], small[1]])                                   # 270 x 960: true phone pixels
pad = np.full((960, 540, 3), 30, np.uint8); pad[:460] = close
strip = np.hstack([col1, big2[0], big2[1], pad])
cv2.imwrite(os.path.join(HERE, "jupan_test.png"), cv2.cvtColor(strip, cv2.COLOR_RGB2BGR))
print("wrote", os.path.join(HERE, "jupan_test.png"), strip.shape)
