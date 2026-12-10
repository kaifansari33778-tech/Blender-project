import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "build"))
import numpy as np, cv2
import shots_A as A, genius_cast as G
from genius_cast import D
eye = eval(sys.argv[1]); P = eval(sys.argv[2]); sx, sy, f = map(float, sys.argv[3:6]); tod = sys.argv[6]; nl = int(sys.argv[7]); out = sys.argv[8]
cam = A.aim(eye, P, sx, sy, f)
r = A.room().render(cam, tod, n_lit=nl, scale=2)
img = G.grade_fixed(r["img"], G.grade_params(r["img"], 40))
im = D.to8(img).copy()
for y in range(0, 1920, 100): cv2.line(im, (0, y), (1080, y), (0, 255, 255) if y % 500 == 0 else (90, 90, 90), 1); cv2.putText(im, str(y), (2, y + 14), 0, .45, (0, 255, 255), 1)
for x in range(0, 1080, 100): cv2.line(im, (x, 0), (x, 1920), (90, 90, 90), 1); cv2.putText(im, str(x), (x + 2, 14), 0, .45, (0, 255, 255), 1)
cv2.rectangle(im, (0, 1290), (1080, 1440), (255, 0, 0), 2)
for nm, q in [("desk_front", (2.4, .78, 3.72)), ("desk_mid", (2.4, .78, 4.0)), ("deskL", (1.6, .78, 4.0))]:
    print(nm, cam.pt(q), "px/m", cam.rad(q, 1))
print("target", cam.e, cam.fwd)
cv2.imwrite(out, cv2.cvtColor(cv2.resize(im, (540, 960)), cv2.COLOR_RGB2BGR))
