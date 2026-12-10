import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import cast_B as B, numpy as np, cv2
from cast_B import D, Plane
name = sys.argv[1]
far, front = Plane(), Plane()
L = (-.2, -.45, .8)
getattr(B, name)(far, front, L)
img = D.compose([(far, dict(blur=1.2)), (front, {})])
cv2.imwrite(os.path.join(os.path.dirname(os.path.abspath(__file__)), name + ".jpg"), cv2.cvtColor(D.to8(cv2.resize(img, (540, 960))), cv2.COLOR_RGB2BGR))
