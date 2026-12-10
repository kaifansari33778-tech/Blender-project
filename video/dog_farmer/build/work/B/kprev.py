import sys, os, time
sys.path.insert(0, "/home/user/Blender-project/video/dog_farmer/build")
import numpy as np, cv2
import cast_B as B, depthlight as D
cams = sys.argv[1:] or B.Kitchen.CAMS
for cam in cams:
    t = time.time()
    back, front = B.Plane(), B.Plane()
    an = B.Kitchen().render(cam, back, front, L=(.4, -.5, .7))
    lx, ly = an["lamp"]
    Lp = B.lit(glows=[(lx, ly, 380, (1, .7, .35), .7), (lx, ly, 90, (1, .9, .7), .8)], haze=[(0, 900, "#ffb070", .06)], motes=dict(box=(lx-300, ly-200, lx+300, ly+500), n=30, seed=2, col="#ffe0b0"))
    img, prm = B.finish([(back, dict(blur=1.0)), (front, {})], Lp, median=30)
    print(cam, prm, round(time.time()-t, 1), "s", an)
    D.save(img, "/home/user/Blender-project/video/dog_farmer/build/work/B/k_%s.png" % cam)
