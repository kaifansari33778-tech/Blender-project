import sys, numpy as np, cv2
sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import shots_C3 as S3
outs = []
for hd, rot in [((0, 45, 0), 15), ((0, 30, 0), 15), ((0, 0, 0), 15), ((0, 45, 0), 40)]:
    q, info = S3.dead_crow(92, 0, 89.9, (380, 640), rot=rot, rim_k=.9, splay=1.0, head=hd, flip=True)
    img = np.ones((1920, 1080, 3), np.float32) * .9
    img = q.rgb + img * (1 - q.a[..., None])
    outs.append(cv2.resize((np.clip(img, 0, 1)[..., ::-1] * 255).astype(np.uint8), (540, 960)))
cv2.imwrite("prev_dead3.jpg", np.hstack(outs))
