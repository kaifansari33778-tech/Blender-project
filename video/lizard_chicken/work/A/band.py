"""band.py [shot ids]: through each shot's own camera (push included), every 3rd frame, the alpha of each drawn layer that lands in
the caption band y 1290-1440. Bodies may cross the band; faces, claws and key props may not - the worst frame per layer is saved
as work/A/band_<shot>_<layer>.png (band rows marked) to judge by eye."""
import os, sys
import numpy as np, skia, cv2
BUILD = "/home/user/Blender-project/video/lizard_chicken/build"
sys.path.insert(0, BUILD); os.chdir(BUILD)
import shots_A as A, timeline as T
tl = T.Timeline()
ids = sys.argv[1:] or sorted(A.SHOTS, key=int)
rec = []
orig = A.frame
def spy(c, st, S, items, bump=(0, 0), shade=None):
    rec.append((st, S, [i for i in items if i is not None]))
A.frame = spy
for sid in ids:
    sh = [x for x in tl.sl["shots"] if str(x.get("id")) == str(sid)][0]
    worst = {}
    for f in range(int(sh["f0"]), int(sh["f1"]), 3):
        st = tl.state(f); rec.clear()
        surf = skia.Surface(1080, 1920); A.SHOTS[sid](surf.getCanvas(), f, st)
        for st2, S, items in rec:
            for it in items:
                nm = it[0]; kw = dict(it[2]) if len(it) > 2 else {}
                ldy = A.LAYER_DY.get(int(S.n), {}).get(nm)
                if ldy: kw["dy"] = kw.get("dy", 0) + ldy
                s2 = skia.Surface(1080, 1920); c = s2.getCanvas(); c.clear(skia.ColorTRANSPARENT)
                with A.SL.camera(c, st2):
                    A.own_lens(c, int(S.n)); A.put(c, S.layer(nm, it[1]), **kw)
                a = s2.makeImageSnapshot().toarray()[..., 3]
                n = int((a[1290:1440] > 127).sum())
                if n > worst.get(nm, (-1,))[0]: worst[nm] = (n, f, a)
    out = []
    for nm, (n, f, a) in worst.items():
        out.append("%s %d px @f%d" % (nm, n, f))
        if n:
            v = cv2.cvtColor(a, cv2.COLOR_GRAY2BGR); v[1290:1440, :, 2] = 255
            cv2.imwrite("/home/user/Blender-project/video/lizard_chicken/work/A/band_%s_%s.png" % (sid, nm), cv2.resize(v, (270, 480)))
    print("shot %s: " % sid + "; ".join(out), flush=True)
