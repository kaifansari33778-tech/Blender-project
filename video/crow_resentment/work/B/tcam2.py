import sys; sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import crow_cast as CC, itertools
for ex, ey, ez, f in itertools.product((.6, 1.2, 1.8), (2.6, 3.4), (-1.6, -.6), (1000, 1300)):
    cam = CC.Yard.cam_at((ex, ey, ez), (0.5, 1.0, 7.0), f=f, cx=540, cy=900)
    p = cam.pt(CC.POST_TOP); d = cam.pt((1.1, 1.2, 14)); an = CC.Yard.crow_anchor(cam)
    print(ex, ey, ez, f, "post", int(p[0]), int(p[1]), "door", int(d[0]), int(d[1]), "gap", int(d[0] - p[0]), "ppu", round(an["ppu"]))
