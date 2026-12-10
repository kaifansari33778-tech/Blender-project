"""preview A's shots straight from the shot functions: python3 work/A/prev.py <shot> f1 f2 ... -> work/A/prev_<shot>.jpg"""
import sys, os, time
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "build"); sys.path.insert(0, B)
import importlib.util as u
sp = u.spec_from_file_location("grade", os.path.join(B, "grade.py")); g = u.module_from_spec(sp); sys.modules["grade"] = g; sp.loader.exec_module(g)
import numpy as np, cv2, skia
import timeline as T, shots_A as A
tl = T.Timeline(); n = sys.argv[1]; fs = [int(x) for x in sys.argv[2:]]
outs = []
for f in fs:
    t = time.time(); st = tl.state(f); assert str(st["id"]) == n, (st["id"], n)
    sf = skia.Surface(1080, 1920); c = sf.getCanvas(); c.clear(skia.ColorBLACK)
    A.SHOTS[n](c, f, st)
    im = sf.toarray()[..., :3].copy()          # BGRA -> BGR
    cv2.rectangle(im, (60, 1290), (960, 1440), (0, 0, 255), 2); cv2.rectangle(im, (60, 210), (960, 1600), (0, 255, 0), 1)
    cv2.putText(im, "f%d" % f, (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255, 255, 255), 3)
    cv2.imwrite(os.path.join(os.path.dirname(os.path.abspath(__file__)), "full_%s_%d.png" % (n, f)), sf.toarray()[..., :3].copy()); outs.append(cv2.resize(im, (540, 960))); print(f, round(time.time() - t, 1), "s")
cv2.imwrite(os.path.join(os.path.dirname(os.path.abspath(__file__)), "prev_%s.jpg" % n), np.concatenate(outs, 1))
