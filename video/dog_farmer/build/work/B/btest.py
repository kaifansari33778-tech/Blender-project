import sys; sys.path.insert(0, "/home/user/Blender-project/video/dog_farmer/build")
import numpy as np, cv2, cast_B as B, depthlight as D
p = B.Plane(); p.rgb[:] = (.08, .1, .16); p.a[:] = 1
pic = B.Plane(); B.steak_picture_standin(pic, 560, 440, 230)
bub = B.Plane(); B.thought_bubble(bub, 560, 440, 330, 210, picture=(pic.straight(), pic.a))
for i, (x, y, r) in enumerate(((470, 700, 26), (430, 790, 18), (400, 860, 12))): B.thought_dot(bub, x, y, r)
img = D.compose([(p, {}), (bub, {})])
D.save(img, "work/B/bub.png"); cv2.imwrite("work/B/pv.jpg", cv2.resize(cv2.imread("work/B/bub.png"), (540, 960)))
