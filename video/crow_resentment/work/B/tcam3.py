import sys; sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import crow_cast as CC
C = [("17a", (.3, 2.3, -.4), (.9, .9, 10), 900), ("17b", (.5, 2.6, -.9), (.8, .8, 9), 1100), ("21a", (1.1, 1.7, -.3), (.6, 2.4, 14), 1000),
     ("21b", (-1.0, 2.4, .0), (1.4, 1.2, 14), 1000), ("27a", (.7, 1.55, -.6), (1.0, 2.3, 14), 950), ("27b", (.9, 1.5, -1.0), (1.2, 2.4, 14), 1300)]
for nm, e, t, f in C:
    cam = CC.Yard.cam_at(e, t, f=f, cx=540, cy=960)
    an = CC.Yard.crow_anchor(cam)
    pts = {k: tuple(int(v) for v in cam.pt(p)) for k, p in (("door", (1.1, 1.2, 14)), ("stone", CC.STONE if hasattr(CC, "STONE") else (.02, 0, 1.32)), ("win", (3.5, 1.6, 14)))}
    print(nm, "feet", [int(v) for v in an["feet"]], "ppu", round(an["ppu"]), pts)
