"""preview a v3 builder: python3 v3prev.py <sid> '<json kw>' [part] [tag] -> work/C/v<sid><tag>.png (half size)"""
import sys, os, json, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "build"))
import numpy as np, cv2, shots_C as S
sid = sys.argv[1]; kw = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
part = sys.argv[3] if len(sys.argv) > 3 else None; tag = sys.argv[4] if len(sys.argv) > 4 else ""
t = time.time(); parts = getattr(S, "_s%s_build" % sid)(**kw)
items = []
for k in (["back", "crowd", "front"] if "back" in parts and part is None else (part or "full").split("+")): items += parts[k]
rgb, a = S.compose(items)
im = (np.clip(rgb, 0, 1) * 255 + .5).astype(np.uint8)[..., ::-1].copy()
cv2.rectangle(im, (0, 1290), (1079, 1440), (0, 0, 255), 2)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "v%s%s.png" % (sid, tag)); cv2.imwrite(out, cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA))
print(out, "%.1fs" % (time.time() - t))
