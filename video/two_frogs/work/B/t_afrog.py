import sys, time; sys.path.insert(0, '/home/user/Blender-project/video/two_frogs/build')
import frogs_cast as A, numpy as np, cv2, depthlight as D
tiles=[]
for kind, pose, face, vy, vp in [("frog2","sit","bright",-35,10),("frog2","leap","calm",90,0),("frog2","splat","dazed",0,0),("frog1","sit","sleepy",35,15),("frog2","lockin","lockin",-30,-5)]:
    t=time.time()
    fr = A.Frog(kind, pose=pose, face=A.FACE(face))
    cam = A.frog_cam(vy, vp, 540, 960, 150)
    pl, info = A.frog_plane(fr, cam)
    img = D.compose([(pl, {})], base=np.full((1920,1080,3), (.3,.36,.4), np.float32))
    print(kind, pose, "%.1fs"%(time.time()-t))
    tiles.append(cv2.resize(D.to8(img),(540,960)))
cv2.imwrite('t_afrog.png', cv2.cvtColor(np.hstack(tiles), cv2.COLOR_RGB2BGR))
