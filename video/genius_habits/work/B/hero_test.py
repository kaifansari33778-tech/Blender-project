import os as _os
_P = _os.path.abspath(__file__)
while _P != _os.path.dirname(_P) and not _os.path.isdir(_os.path.join(_P, 'agents')): _P = _os.path.dirname(_P)
PROJECT_ROOT = _P  # the installed project folder (the one holding agents/)

import sys, time
sys.path.insert(0, _os.path.join(PROJECT_ROOT, r"video\genius_habits\build"))
import genius_cast as G, cast_B as B
from cast_B import D, Plane
import numpy as np, cv2
t=time.time(); tiles=[]
for yaw,pitch,spec in [(-30,0,G.HSPEC()),(-90,10,G.HSPEC(eyes="open",look=(0,.6))),(35,-8,G.HSPEC(mouth="flat",brows="sad")),(150,20,G.HSPEC())]:
    bg=Plane("#3a3448"); p=Plane()
    G.hero(p,540,700,200,yaw,pitch,spec,(.5,-.5,.6),(-1,-.3,0),arms=[dict(sh="near",hand=(700,1250),bend=.2)])
    tiles.append(cv2.resize(D.to8(D.compose([(bg,{}),(p,{})])),(360,640)))
print(time.time()-t)
cv2.imwrite(_os.path.join(PROJECT_ROOT, r"video\genius_habits\work\B\hero_test.jpg"),cv2.cvtColor(np.hstack(tiles),cv2.COLOR_RGB2BGR))
