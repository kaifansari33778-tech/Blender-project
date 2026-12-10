import os as _os
_P = _os.path.abspath(__file__)
while _P != _os.path.dirname(_P) and not _os.path.isdir(_os.path.join(_P, 'agents')): _P = _os.path.dirname(_P)
PROJECT_ROOT = _P  # the installed project folder (the one holding agents/)

import sys, json
sys.path.insert(0, _os.path.join(PROJECT_ROOT, r"video\crab_pulls\build"))
import shots_C as S, cast_C as C, skia, os
ly, Lp, oc, pl = S._s30_build(); img, prm = C.finish(ly, Lp, occl=oc)
json.dump(pl["marks"], open(os.path.join(C.CACHE, "s30_marks.json"), "w"))
S._s30_states = lambda: {"full": (C.to_skia(C.rgba8(img)), (0, 0))}
for sc, name in ((1.0, "p30_100.png"), (1.0698, "p30_107.png"), (1.40, "p30_140.png")):
    sf = skia.Surface(1080, 1920); c = sf.getCanvas(); c.clear(skia.ColorBLACK)
    S.shot30(c, 0, {"camera": {"scale": sc, "cx": 540, "cy": 860}})
    sf.makeImageSnapshot().save(name, skia.kPNG)
print("ok")
