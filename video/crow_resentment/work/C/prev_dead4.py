import sys, numpy as np, cv2
sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import shots_C3 as S3
outs = []
for kw in [dict(flip=True, head=(0, 0, 0), rot=0), dict(flip=False, head=(0, 0, 0), rot=50), dict(flip=True, head=(0, 0, 0), rot=-45), dict(flip=False, head=(0, 20, 0), rot=60)]:
    q, info = S3.dead_crow(92, 0, 89.9, (380, 640), rim_k=.9, **kw)
    img = np.ones((1920, 1080, 3), np.float32) * .9
    img = q.rgb + img * (1 - q.a[..., None])
    outs.append(cv2.resize((np.clip(img, 0, 1)[..., ::-1] * 255).astype(np.uint8), (540, 960))[100:600])
cv2.imwrite("prev_dead4.jpg", np.hstack(outs))
