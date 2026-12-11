"""v3 preview of A's shots: python3 work/A/prev3.py <shot> f1 f2 ... [--full]  -> work/A/v3_<shot>.jpg (half size, caption band marked)"""
import sys, os, time
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "build"); sys.path.insert(0, B)
import numpy as np, cv2, skia
import timeline as T, shots_A as A
tl = T.Timeline(); n = sys.argv[1]; full = "--full" in sys.argv; fs = [int(x) for x in sys.argv[2:] if x[0] != "-"]
outs = []; HERE = os.path.dirname(os.path.abspath(__file__))
for f in fs:
    t = time.time(); st = tl.state(f); assert str(st["id"]) == n, (st["id"], n)
    sf = skia.Surface(1080, 1920); c = sf.getCanvas(); c.clear(skia.ColorMAGENTA)
    A.SHOTS[n](c, f, st)
    im = sf.toarray()[..., :3].copy()
    if full: cv2.imwrite(os.path.join(HERE, "v3full_%s_%d.png" % (n, f)), im)
    cv2.rectangle(im, (60, 1290), (1020, 1440), (0, 0, 255), 2)
    cv2.putText(im, "%s f%d" % (n, f), (20, 60), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255, 255, 255), 3)
    outs.append(cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA)); print(n, f, round(time.time() - t, 1), "s", flush=True)
cv2.imwrite(os.path.join(HERE, "v3_%s.jpg" % n), np.concatenate(outs, 1), [cv2.IMWRITE_JPEG_QUALITY, 88])
