"""quick look at C's baked states: python3 prev.py 52:t0 52:t4 53:t0 ... -> prev.jpg (band marked) + gate/blacks per state"""
import sys, os, time
sys.path.insert(0, "/home/user/Blender-project/video/old_mountain/build")
import numpy as np, cv2
import render  # registers build/grade.py as grade
import shots_C as S, shotutil as U
from mountain_cast import D
ims = []
for a in sys.argv[1:]:
    sid, stt = a.split(":"); t = time.time()
    B = getattr(S, "B%s" % sid) if hasattr(S, "B%s" % sid) else getattr(S, sid)
    img = B.image(stt)
    print(a, "%.1fs" % (time.time() - t), "gate %.3f" % U.flat_gate(img), "blacks", U.blacks(img), "cal", B.cal()[0])
    im = D.to8(img).copy(); im[1290:1294] = (255, 0, 0); im[1436:1440] = (255, 0, 0)
    cv2.imwrite("/home/user/Blender-project/video/old_mountain/work/C/p_%s_%s.png" % (sid, stt), cv2.cvtColor(D.to8(img), cv2.COLOR_RGB2BGR))
    ims.append(cv2.resize(im, (432, 768), interpolation=cv2.INTER_AREA))
cv2.imwrite("/home/user/Blender-project/video/old_mountain/work/C/prev.jpg", cv2.cvtColor(np.hstack(ims), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 90])
