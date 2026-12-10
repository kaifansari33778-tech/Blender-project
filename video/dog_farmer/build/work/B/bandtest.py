"""bandtest.py: on every frame of shots 11, 12, 29, 31 count hand / bundle / meat pixels that land in the caption band y 1290-1440, x 120-960
(the shot's own camera drift and the shot-list camera applied: the band rect is mapped back into picture coordinates)"""
import sys; sys.path.insert(0, "/home/user/Blender-project/video/dog_farmer/build"); sys.argv = ["x"]
import numpy as np, skia, shots_B as S, timeline as T
S._s11_build(); S._s12_build(0); S._s12_build(1); S._s31_build()
masks = {11: lambda f, st: S.HB[(11, "a")], 29: lambda f, st: S.HB[(11, "a")], 31: lambda f, st: S.HB[(31, "a")],
         12: lambda f, st: S.HB[(12, S._s12_pick(st, f))]}
span = {11: (1109, 1192), 12: (1192, 1251), 29: (3013, 3068), 31: (3207, 3332)}
tl = T.Timeline(); sf = skia.Surface(8, 8)
for sid, (a, b) in span.items():
    worst = 0; worst_f = None; ymax = 0
    for f in range(a, b):
        st = tl.state(f); c = sf.getCanvas(); c.save()
        with S.cam(c, st):
            m = c.getTotalMatrix()
        c.restore()
        inv = skia.Matrix(); m.invert(inv)
        p0 = inv.mapXY(120, 1290); p1 = inv.mapXY(960, 1440)
        x0, y0, x1, y1 = int(min(p0.x(), p1.x())), int(min(p0.y(), p1.y())), int(max(p0.x(), p1.x())) + 1, int(max(p0.y(), p1.y())) + 1
        mk = masks[sid](f, st) > .5
        n = int(mk[max(0, y0):y1, max(0, x0):x1].sum())
        ys = np.nonzero(mk.any(axis=1))[0]; low = m.mapXY(540, float(ys.max())).y() if len(ys) else 0
        ymax = max(ymax, low)
        if n > worst: worst, worst_f = n, f
    print("shot %d: band pixels (hands/bundle/meat) max over all frames = %d%s; lowest point on screen y %.0f" % (sid, worst, "" if worst_f is None else " at f%d" % worst_f, ymax))
