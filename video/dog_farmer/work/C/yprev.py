"""prev.py FUNC 'kwargs' out.jpg [median] - one drawing through the finish (no cache), half size"""
import sys, os, time
B = "/home/user/Blender-project/video/dog_farmer/build"; sys.path.insert(0, B); sys.argv[3] = os.path.abspath(sys.argv[3]); os.chdir(B)
import numpy as np, cv2
import shots_C_yard as S, cast_C as C
t = time.time()
fn = getattr(S, sys.argv[1]); kw = eval("dict(%s)" % sys.argv[2])
res = fn(**kw); ly, L, oc = res[:3]
fx = eval(sys.argv[5]) if len(sys.argv) > 5 else None
img, prm = C.finish(ly, L, fx, median=float(sys.argv[4]) if len(sys.argv) > 4 else 40, occl=oc)
bk = np.clip(np.percentile(img.reshape(-1, 3)[::7], 2, axis=0) - .045, 0, .45); img = np.clip((img - bk) / (1 - bk), 0, 1)
out = (img * 255).astype(np.uint8)[..., ::-1]
full = sys.argv[3].replace(".jpg", "_full.png")
cv2.imwrite(full, out)
o = cv2.resize(out, (540, 960), interpolation=cv2.INTER_AREA)
cv2.rectangle(o, (0, 645), (539, 720), (0, 0, 255), 1)
cv2.imwrite(sys.argv[3], o, [cv2.IMWRITE_JPEG_QUALITY, 90])
sys.path.insert(0, "/home/user/Blender-project/video/fish_market/work/C"); from gate import flat_gate
g, _ = flat_gate((img * 255).astype(np.uint8))
y = (img * 255) @ np.array([.299, .587, .114])
print("prm", prm, "flat %.2f%%" % g, "luma p.5 %.1f" % np.percentile(y, .5), "ch p2", np.percentile((img * 255).reshape(-1, 3), 2, axis=0).round(1), "mean %.1f" % y.mean(), "%.1fs" % (time.time() - t))
