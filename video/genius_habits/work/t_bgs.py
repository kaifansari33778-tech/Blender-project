import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "build"))
import numpy as np, cv2
import genius_cast as G
from genius_cast import D, Plane
CAMS = {
 1: ((2.05, .84, 3.05), (2.62, 1.08, 4.4), 1000, "night_lamp", 0, {}),
 2: ((1.75, .86, 3.95), (3.2, .98, 4.12), 1300, "night_lamp", 0, {}),
 3: ((2.2, .72, 3.25), (2.62, 1.18, 4.4), 1000, "night_lamp", 0, {}),
 4: ((2.9, 1.3, 2.5), (0, 1.45, 2.3), 950, "morning", 1, {}),
 5: ((2.78, 1.42, 3.45), (2.25, 1.5, 6.6), 1050, "morning", 1, {}),
 6: ((3.95, 1.75, 2.0), (2.9, .45, 3.0), 900, "morning", 1, {}),
 7: ((3.55, .8, 1.7), (2.3, 1.05, 4.4), 950, "morning", 1, {}),
 8: ((3.05, .35, 2.9), (2.5, 1.7, 4.4), 800, "morning", 1, {}),
 9: ((2.7, 1.05, 2.2), (0, 1.35, 2.2), 950, "morning", 1, {}),
 10: ((.42, 1.62, 3.95), (.05, 1.98, 2.0), 900, "overcast", 1, {}),
 11: ((2.2, 2.55, 2.1), (2.2, 0, 2.11), 640, "overcast", 2, dict(up=(0, 0, 1))),
 12: ((3.0, .15, 2.6), (3.53, 1.3, 4.03), 780, "overcast", 2, {}),
 13: ((2.55, 1.15, 2.95), (2.3, 1.05, 4.4), 950, "overcast", 2, {}),
}
R = G.Bedroom()
out = []
for k, (e, t, f, tod, nl, kw) in CAMS.items():
    cam = G.Cam(e, t, f=f, **kw)
    r = R.render(cam, tod, n_lit=nl, scale=2)
    img = G.grade_fixed(r["img"], G.grade_params(r["img"], 38))
    im = cv2.resize(D.to8(img), (270, 480)); cv2.putText(im, str(k), (8, 30), 0, 1, (255, 255, 0), 2)
    print(k, "lamp", cam.pt(G.LAMP_BULB), "bulb1", cam.pt((.05, 1.9, G.BULB_Z[0])))
    out.append(im)
rows = [np.hstack(out[i:i + 7] + [np.zeros_like(out[0])] * (7 - len(out[i:i + 7]))) for i in range(0, len(out), 7)]
cv2.imwrite(sys.argv[1], cv2.cvtColor(np.vstack(rows), cv2.COLOR_RGB2BGR))
