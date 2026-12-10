"""render real frames of a shot through the timeline: python3 prevs.py <sid> f1 f2 ... -> work/C/s<sid>_<f>.png (half size)"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "build"))
import numpy as np, cv2, skia, timeline as T, shots_C as S
TL = T.Timeline(); sid = sys.argv[1]
for f in map(int, sys.argv[2:]):
    st = TL.state(f); surf = skia.Surface(1080, 1920); c = surf.getCanvas(); c.clear(skia.ColorBLACK)
    S.SHOTS[int(sid)](c, f, st)
    im = surf.makeImageSnapshot().toarray()[..., :3]
    im = np.ascontiguousarray(surf.makeImageSnapshot().toarray()[..., :3])
    cv2.rectangle(im, (60, 210), (960, 1600), (0, 255, 0), 2); cv2.rectangle(im, (0, 1290), (1079, 1440), (0, 0, 255), 2)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "s%s_%d.png" % (sid, f)); cv2.imwrite(out, cv2.resize(im, (540, 960))); print(out)
