import sys; sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import crow_cast as CC
for ex in (0.0, .15, .3):
  for f in (900, 1050):
    cam = CC.Yard.cam_at((ex, 1.98, .2), (1.15, 1.0, 14.0), f=f, cx=540)
    an = CC.Yard.crow_anchor(cam)
    print(ex, f, [int(v) for v in an["feet"]], round(an["ppu"]), [int(v) for v in cam.pt((1.1, 1.0, 14))], [int(v) for v in cam.pt((3.5, 1.6, 14))])
