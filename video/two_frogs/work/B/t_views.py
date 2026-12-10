import sys; sys.path.insert(0, '/home/user/Blender-project/video/two_frogs/build')
import cast_B as B, numpy as np, cv2, depthlight as D
A = B.A()
tests = [
 ("a leap up h80", dict(pose="leap", face="straining", yaw=0, pitch=-20, M=((0,0,0), A._rot(0,-55,0), 1), head=(0,80,0))),
 ("b splat up h60", dict(pose="splat", face="straining", yaw=0, pitch=-30, M=((0,0,0), A._rot(0,-40,0), 1), head=(0,60,0))),
 ("c bellyup h+60", dict(pose="splat", face="bright", yaw=0, pitch=50, M=((0,0,0), A._rot(0,0,180), 1), head=(0,60,0))),
 ("d bellyup h-60 y180", dict(pose="splat", face="bright", yaw=180, pitch=50, M=((0,0,0), A._rot(0,0,180), 1), head=(0,-60,0))),
 ("e bellyup h+60 y180", dict(pose="splat", face="bright", yaw=180, pitch=55, M=((0,0,0), A._rot(0,0,180), 1), head=(0,60,0))),
 ("f bellyup flat h+80", dict(pose="flat", face="bright", yaw=0, pitch=40, M=((0,0,0), A._rot(0,0,180), 1), head=(0,80,0))),
 ("g coil below h20", dict(pose="lockin", face="lockin", yaw=0, pitch=-25, head=(0,25,0), fill_k=.25)),
 ("h c1 tele", dict(kind="c1", pose="lounge", face="furious", yaw=-4, pitch=12, head=(0,-12,0), sac=.75)),
]
tiles = []
for name, kw in tests:
    pl = D.Plane(); kind = kw.pop("kind", "frog2")
    B.frog(pl, kind, at=(540, 900), ppu=90, anchor=(0, 1.2, 0), up=.6, back=.8, rim="#ffd27a", rim_k=2.0, **dict(dict(fill_k=.35), **kw))
    img = D.compose([(pl, {})], base=np.full((1920, 1080, 3), (.25, .3, .32), np.float32))
    t = cv2.resize(D.to8(img), (360, 640)); cv2.putText(t, name, (8, 30), 0, .8, (255, 255, 255), 2)
    tiles.append(t)
cv2.imwrite('t_views.jpg', cv2.cvtColor(np.vstack([np.hstack(tiles[:4]), np.hstack(tiles[4:])]), cv2.COLOR_RGB2BGR))
