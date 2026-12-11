"""ymulti.py out.jpg 'fn:kw' ... - several yard drawings through the finish in ONE process, half-size tiles + gate numbers"""
import sys, os, os, time, traceback
B = "/home/user/Blender-project/video/dog_farmer/build"; sys.path.insert(0, B); out = os.path.abspath(sys.argv[1]); os.chdir(B)
import numpy as np, cv2
import shots_C_yard as S, cast_C as C
sys.path.insert(0, "/home/user/Blender-project/video/fish_market/work/C"); from gate import flat_gate
tiles = []
for a in sys.argv[2:]:
    fn, kw = a.split(":", 1); t = time.time()
    try:
        ly, L, oc = getattr(S, fn)(**eval("dict(%s)" % kw))[:3]
        img, prm = C.finish(ly, L, getattr(S, os.environ.get("YG", "NG")), occl=oc)
        bk = np.clip(np.percentile(img.reshape(-1, 3)[::7], 2, axis=0) - .045, 0, .45); img = np.clip((img - bk) / (1 - bk), 0, 1)
        u8 = (img * 255).astype(np.uint8); g, fm = flat_gate(u8, True); y = u8 @ np.array([.299, .587, .114])
        print(a, "flat %.2f%%" % g, "p.5 %.1f" % np.percentile(y, .5), "chp2", np.percentile(u8.reshape(-1, 3), 2, axis=0).round(1), "mean %.1f" % y.mean(), "%.0fs" % (time.time() - t), flush=True)
        o = cv2.resize(u8[..., ::-1], (540, 960), interpolation=cv2.INTER_AREA); cv2.rectangle(o, (0, 645), (539, 720), (0, 0, 255), 1)
        if fm is not None and g > 3: o[cv2.resize(fm.astype(np.uint8), (540, 960)) > 0] //= np.array([1, 3, 1], np.uint8)
    except Exception:
        traceback.print_exc(); o = np.full((960, 540, 3), 60, np.uint8)
    cv2.putText(o, a[:40], (6, 950), 0, .5, (0, 255, 255), 1); tiles.append(o)
cv2.imwrite(out, np.hstack(tiles), [cv2.IMWRITE_JPEG_QUALITY, 88])
