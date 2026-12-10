import os as _os
_P = _os.path.abspath(__file__)
while _P != _os.path.dirname(_P) and not _os.path.isdir(_os.path.join(_P, 'agents')): _P = _os.path.dirname(_P)
PROJECT_ROOT = _P  # the installed project folder (the one holding agents/)

import sys, time
sys.path.insert(0, _os.path.join(PROJECT_ROOT, r"video\crab_pulls\build"))
import cast_C as C
from cast_C import D, Plane, K, ellipse
t=time.time()
p = Plane("#d6c6b6")
L=(.5,-.55,.6); RD=(.9,-.4,0)
bm,_ = C.torso(p, 300, 600, 150, C.HOOD, C.HOOD_SH, L, RD)
C.friend_head(p, 300, 600, 150, 30, 0, dict(eyes="open", lid=.55, tilt=0, brows="calm", mouth="flat", look=(.8,0)), L, RD)
m, dr = C.sleeve(p, (440, 800), (620, 900), C.HOOD, C.HOOD_SH, L, RD, w=50, bend=.15)
C.rust_claw(p, (625, 903), (1, -.2, .2), size=200, open_=25, up=(0,-1,0), L=L, rd=RD)
bm,_ = C.torso(p, 760, 1300, 150, C.COAT, C.COAT_SH, L, RD)
for g,x in [(0.0, 260),(0.4,560),(1.0,860)]:
    C.uncle_head(p, x, 1300, 130, 20, 0, dict(eyes="open", lid=.5, brows="calm", mouth="flat"), L, RD)
    C.stalks(p, x, 1300, 130, 20, 0, grow=g, look=(.6,0), lid=.55, L=L, rd=RD)
print(time.time()-t)
D.save(D.tone(p.straight()), "t_parts.png")
