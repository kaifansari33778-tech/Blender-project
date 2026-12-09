import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "build"))
import numpy as np, cv2
import genius_cast as G
from genius_cast import D, Plane, ellipse
out = []
for yaw, pitch, mood in [(0, 0, "smile"), (32, -8, "talk"), (78, 0, "open"), (-30, 18, "smirk"), (140, 5, "flat"), (-150, 0, "flat")]:
    bg = Plane("#6a5a70")
    p = Plane(); p.ink_k = 1.3
    L = (-.45, -.55, .7); rd = (1, -.3, 0)
    spec = G.HSPEC(mouth=mood, brows="raised" if mood == "talk" else "calm")
    G.hero(p, 540, 760, 200, yaw, pitch, spec, L, rd, arms=[dict(sh="near", hand=(540 + 330, 1300), bend=.2)])
    D.silhouette_rim(p, (1, -.3), "#ffd8a0", width=10, k=.6)
    img = D.compose([(bg, {}), (p, {})])
    out.append(cv2.resize(D.to8(img), (360, 640)))
sheet = np.hstack(out)
cv2.imwrite(sys.argv[1], cv2.cvtColor(sheet, cv2.COLOR_RGB2BGR))
