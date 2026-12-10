import sys; sys.path.insert(0, "/home/user/Blender-project/video/dog_farmer/build")
import numpy as np, cv2, skia, cast_B as B, depthlight as D
im = cv2.imread("work/B/s20_2030.png")[..., ::-1].astype(np.float32) / 255
outs = []
for t in (0, .5, 1):
    m = B.memory_pass(im, t)
    l0 = (np.power(im, 2.2) @ np.float32([.2126, .7152, .0722])).mean(); l1 = (np.power(m, 2.2) @ np.float32([.2126, .7152, .0722])).mean()
    print(t, round(l1 / l0, 2))
    outs.append(cv2.resize(D.to8(m)[..., ::-1], (360, 640)))
# rain over a dark slate frame
sf = skia.Surface(1080, 1920); c = sf.getCanvas(); c.clear(skia.Color(58, 64, 72))
B.rain(c, 40); B.rings(c, 40, [(300, 1500, 90), (700, 1600, 120), (500, 1750, 100)]); B.splashes(c, 40, (0, 1300, 1080, 1920)); B.drops(c, 40, [(540, 400)])
sf.makeImageSnapshot().save("work/B/rain.png", skia.kPNG)
outs.append(cv2.resize(cv2.imread("work/B/rain.png"), (360, 640)))
cv2.imwrite("work/B/pv.jpg", np.hstack(outs))
