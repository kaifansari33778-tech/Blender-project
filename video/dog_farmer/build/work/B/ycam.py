import sys; sys.path.insert(0, "/home/user/Blender-project/video/dog_farmer/build")
sys.argv, args = ["x"], sys.argv[1:]
import numpy as np, cv2, shots_B as S, depthlight as D
out = []
for a in args:
    kw = eval(a); r = S.yard(**kw)
    print(kw, {k: tuple(int(x) for x in v) for k, v in r["pts"].items() if -500 < v[0] < 1600 and -500 < v[1] < 2400}, "hz", int(r["horizon"]))
    out.append(cv2.resize(np.ascontiguousarray(D.to8(r["img"])[..., :3][..., ::-1]), (360, 640)))
cv2.imwrite("/home/user/Blender-project/video/dog_farmer/build/work/B/yt.jpg", np.hstack(out))
