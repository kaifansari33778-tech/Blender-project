"""C's frame check: python3 work/C/fr.py OUT.jpg f1 f2 ... -> real renderer frames (captions on), band lines, gate/blacks per frame"""
import sys, os, time
OUTD = os.getcwd(); B = "/home/user/Blender-project/video/friends/build"; sys.path.insert(0, B); os.chdir(B)
import numpy as np, cv2
import render as R, shotutil as U
out = os.path.abspath(os.path.join("/home/user/Blender-project/video/friends", sys.argv[1])); frames = [int(a) for a in sys.argv[2:]]
r = R.Renderer(); ims = []
for f in frames:
    t = time.time(); r.draw(f); a = r.buf[..., :3].copy()                 # BGR
    rgb = a[..., ::-1].astype(np.float32) / 255
    print(f, "%.1fs" % (time.time() - t), "gate %.3f" % U.flat_gate(cv2.resize(a, (540, 960))), "blacks", U.blacks(rgb), "band", U.red_field(rgb))
    im = a.copy(); im[1290:1293] = (0, 255, 255); im[1437:1440] = (0, 255, 255)
    cv2.putText(im, str(f), (20, 1880), cv2.FONT_HERSHEY_SIMPLEX, 2.0, (0, 255, 0), 4)
    ims.append(cv2.resize(im, (360, 640), interpolation=cv2.INTER_AREA))
rows = [np.hstack(ims[i:i + 6] + [np.zeros_like(ims[0])] * (6 - len(ims[i:i + 6]))) for i in range(0, len(ims), 6)]
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88])
print("std-in figures:", sorted(set(__import__("cast_C").USED_STANDIN)))
