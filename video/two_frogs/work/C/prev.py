"""quick preview of a shot builder: python3 prev.py 42 [kwargs-json] -> work/C/p42.png (caption band marked)"""
import sys, os, json, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "build"))
import numpy as np, cv2
import shots_C as S, cast_C as C
sid = sys.argv[1]; kw = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
t = time.time()
res = getattr(S, "_s%s_build" % sid)(**kw)
med=float(os.environ.get("MED","34")); img, prm = C.finish2(res[0], res[1], None, median=med, occl=res[2], sat_a=res[4] if len(res) > 4 else None)
print("built %.1fs prm %s" % (time.time() - t, prm))
im = C.D.to8(img)[..., ::-1].copy()
cv2.rectangle(im, (60, 210), (960, 1600), (0, 255, 0), 2); cv2.rectangle(im, (0, 1290), (1079, 1440), (0, 0, 255), 2)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "p%s%s.png" % (sid, sys.argv[3] if len(sys.argv) > 3 else ""))
cv2.imwrite(out, cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA)); print(out)
