"""render real frames through the renderer (captions, tags, camera): python3 frames.py out.jpg F F F ... (tiles at 0.4)"""
import sys, os, time
sys.path.insert(0, "/home/user/Blender-project/video/old_mountain/build"); os.chdir("/home/user/Blender-project/video/old_mountain/build")
import numpy as np, cv2
import render, faulthandler; faulthandler.dump_traceback_later(900, exit=True)
R = render.Renderer(grey=False, nocap=False, grade=True)
ims = []
for a in sys.argv[2:]:
    f = int(a); t = time.time(); img = R.image(f)
    import skia
    im = img.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].copy()
    print(f, "%.1fs" % (time.time() - t), flush=True)
    ims.append(cv2.resize(im, (432, 768), interpolation=cv2.INTER_AREA))
    cv2.putText(ims[-1], str(f), (8, 760), cv2.FONT_HERSHEY_SIMPLEX, .6, (255, 255, 0), 2)
rows = [np.hstack(ims[i:i + 6] + [np.zeros_like(ims[0])] * (6 - len(ims[i:i + 6]))) for i in range(0, len(ims), 6)]
cv2.imwrite(sys.argv[1], cv2.cvtColor(np.vstack(rows), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 88])
