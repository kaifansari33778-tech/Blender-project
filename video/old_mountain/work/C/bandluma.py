"""caption-band field luma without captions: python3 bandluma.py [out.jpg] F F ... (mean and p75 luma of y 1290-1440, x 120-960)"""
import sys, os
sys.path.insert(0, "/home/user/Blender-project/video/old_mountain/build"); os.chdir("/home/user/Blender-project/video/old_mountain/build")
import numpy as np, cv2, skia, render
R = render.Renderer(grey=False, nocap=True, grade=True)
args = sys.argv[1:]; out = args.pop(0) if args and args[0].endswith(".jpg") else None
ims = []
for a in args:
    f = int(a); im = R.image(f).toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].astype(np.float32)
    b = im[1290:1440, 120:960]; y = b @ np.array([.299, .587, .114], np.float32)
    print(f, "band luma mean %.1f p75 %.1f p95 %.1f" % (y.mean(), np.percentile(y, 75), np.percentile(y, 95)), flush=True)
    if out:
        t = cv2.resize(im.astype(np.uint8), (540, 960), interpolation=cv2.INTER_AREA)
        cv2.rectangle(t, (60, 645), (480, 720), (255, 0, 0), 2); cv2.putText(t, str(f), (8, 950), 0, .8, (255, 255, 0), 2); ims.append(t)
if out: cv2.imwrite(os.path.join("/home/user/Blender-project/video/old_mountain/work/C", out), cv2.cvtColor(np.hstack(ims), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 88])
