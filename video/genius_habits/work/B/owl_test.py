import os as _os
_P = _os.path.abspath(__file__)
while _P != _os.path.dirname(_P) and not _os.path.isdir(_os.path.join(_P, 'agents')): _P = _os.path.dirname(_P)
PROJECT_ROOT = _P  # the installed project folder (the one holding agents/)

import sys, os, time
sys.path.insert(0, _os.path.join(PROJECT_ROOT, r"video\genius_habits\build"))
import cast_B as B
from cast_B import D, Plane
import numpy as np, cv2
t=time.time()
tiles=[]
cfgs=[("profile",dict(),"folded"),("profile",dict(nod=1),"folded"),("profile",dict(yaw=50,tilt=90),"folded"),("profile",dict(yaw=50,tilt=170),"folded"),
      ("rear34",dict(),"folded"),("rear34",dict(),"open"),("rear34",dict(),"half"),("front34",dict(),"folded")]
for view,hd,wg in cfgs:
    bg=Plane("#20203a"); p=Plane()
    B.owl(p,540,1350,620,view=view,face=1,head=hd,wings=wg,L=(.5,-.4,.6),rim="#cfe0ff",rim_dir=(-1,-.4,0))
    img=D.compose([(bg,{}),(p,{})])
    tiles.append(cv2.resize(D.to8(img),(360,640)))
print(time.time()-t)
sheet=np.vstack([np.hstack(tiles[:4]),np.hstack(tiles[4:])])
cv2.imwrite(_os.path.join(PROJECT_ROOT, r"video\genius_habits\work\B\owl_test.jpg"),cv2.cvtColor(sheet,cv2.COLOR_RGB2BGR))
