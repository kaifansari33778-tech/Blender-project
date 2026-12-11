import sys, os
sys.path.insert(0, "/home/user/Blender-project/video/old_mountain/build")
import numpy as np, cv2
import mountain_cast as MC
from mountain_cast import D, Plane
ims = []
L = (-.3, -.45, .85)
for i, (kind, yaw, kw) in enumerate([("diag_man", 30, {}), ("diag_man", -30, {}), ("diag_woman", -30, {}), ("layoff_woman", 30, dict(outfit="blouse")),
                                     ("layoff_woman", 30, dict(outfit="apron")), ("customer", 140, {})]):
    p = Plane("#808890")
    hand = (540 + 120, 640 + 160 * 2.3)
    a = MC.modern(kind, p, 540, 640, 160, yaw=yaw, pitch=0, spec=MC.HSPEC(), L=L, rd=(1, -.3), bottom=8,
                  arms=[dict(sh="near", hand=hand, hr=50, wristband=True, hold=lambda p_, h: MC.letter(p_, h[0] + 20, h[1] - 30, 150, -10, L))], **kw)
    im = D.to8(D.compose([(p, {})]))
    cv2.putText(im, "%s %d" % (kind, yaw), (20, 60), 0, 1.5, (255, 255, 0), 3)
    ims.append(cv2.resize(im, (360, 640)))
cv2.imwrite("/home/user/Blender-project/video/old_mountain/work/C/figtest.jpg", cv2.cvtColor(np.hstack(ims), cv2.COLOR_RGB2BGR))
