import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "build"))
import numpy as np, cv2
import shots_A as A, genius_cast as G
from genius_cast import D, Plane
eye = eval(sys.argv[1]); P = eval(sys.argv[2]); sx, sy, f = map(float, sys.argv[3:6]); tod = sys.argv[6]; nl = int(sys.argv[7]); out = sys.argv[8]
kw = eval(sys.argv[9]) if len(sys.argv) > 9 else {}
cam = A.aim(eye, P, sx, sy, f, **kw)
r = A.room().render(cam, tod, n_lit=nl, scale=2)
p = Plane(); G.bulbs(p, cam, n_lit=nl)
img = D.compose([(p, {})], base=r["img"])
img = G.grade_fixed(img, G.grade_params(img, 40))
im = D.to8(img).copy()
for y in range(0, 1920, 100): cv2.line(im, (0, y), (1080, y), (90, 90, 90), 1); cv2.putText(im, str(y), (2, y + 14), 0, .45, (0, 255, 255), 1)
for x in range(0, 1080, 100): cv2.line(im, (x, 0), (x, 1920), (90, 90, 90), 1); cv2.putText(im, str(x), (x + 2, 14), 0, .45, (0, 255, 255), 1)
cv2.rectangle(im, (0, 1290), (1080, 1440), (255, 0, 0), 2)
for q in eval(sys.argv[10]) if len(sys.argv) > 10 else []: print(q, cam.pt(q))
cv2.imwrite(out, cv2.cvtColor(cv2.resize(im, (540, 960)), cv2.COLOR_RGB2BGR))
