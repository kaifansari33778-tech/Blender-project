import os as _os
_P = _os.path.abspath(__file__)
while _P != _os.path.dirname(_P) and not _os.path.isdir(_os.path.join(_P, 'agents')): _P = _os.path.dirname(_P)
PROJECT_ROOT = _P  # the installed project folder (the one holding agents/)

import sys, numpy as np, cv2
sys.path.insert(0, _os.path.join(PROJECT_ROOT, r"video\crab_pulls\build"))
import crab_cast as K
from crab_cast import D, Plane
tiles=[]
for eye in [(2.5,-4.5,6.5),(1.5,-3,7.5),(3,-6,4)]:
    bg=Plane("#d6c6b6"); p=Plane()
    cam=K.Cam(eye,(0,0,0),f=2000,cy=960)
    c=K.Crab((0,0,0),s=1.0,look="hero",seed=3,eyes=dict(look=(0,-1),lid=.45,tilt=18,size=1.3))
    c.paint(p,cam,(.3,-.6,.8),sun=(-6,2,-6),ink=12,shadow_plane=False)
    img=D.tone(D.compose([(bg,{}),(p,{})]))
    t=(np.clip(img,0,1)*255).astype(np.uint8)[...,::-1][420:1500]
    tiles.append(t)
cv2.imwrite("t_under.jpg",cv2.resize(np.hstack(tiles),None,fx=.5,fy=.5))
