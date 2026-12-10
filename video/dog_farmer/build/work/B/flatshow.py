import sys, cv2, numpy as np
sys.path.insert(0, "/home/user/Blender-project/video/dog_farmer/build/work/B")
from gate import flat_gate
out = []
for f in sys.argv[1:]:
    im = cv2.imread(f); g, m = flat_gate(im[..., ::-1].copy())
    im[m] = (0, 0, 255); out.append(cv2.resize(im, (270, 480)))
cv2.imwrite("/home/user/Blender-project/video/dog_farmer/build/work/B/flat.jpg", np.hstack(out))
