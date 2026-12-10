"""checking sheet FROM THE RENDERED PARTS (build/out/parts) at the beats' swap frames -> sheets/sheet_C.jpg"""
import cv2, numpy as np, os, glob, sys
ROOT = "/home/user/Blender-project/video/two_frogs"
PARTS = os.path.join(ROOT, "build/out/parts")
FR = [(1, 30), (1, 75), (1, 112), (1, 150), (2, 170), (2, 200), (2, 245), (3, 260), (3, 315), (30, 3000), (30, 3050),
      (31, 3103), (31, 3142), (31, 3156), (31, 3175), (32, 3200), (32, 3250), (33, 3285), (33, 3320), (34, 3380), (34, 3425),
      (35, 3470), (35, 3515), (36, 3590), (36, 3605), (36, 3640), (37, 3680), (37, 3720), (38, 3765), (38, 3800),
      (42, 4120), (42, 4175), (42, 4220), (43, 4290), (43, 4340), (44, 4400), (44, 4445), (45, 4500), (45, 4540), (45, 4600),
      (46, 4650), (46, 4690), (46, 4740), (47, 4800), (47, 4865), ("end", 4950)]
parts = []
for p in glob.glob(os.path.join(PARTS, "p?????_?????.mp4")):
    a, b = os.path.basename(p)[1:-4].split("_"); parts.append((int(a), int(b), p))
tw, th = 216, 384; cols = 10
rows = (len(FR) + cols - 1) // cols
sheet = np.full((rows * (th + 26), cols * tw, 3), 30, np.uint8)
for i, (sid, f) in enumerate(FR):
    got = [p for p in parts if p[0] <= f < p[1]]
    im = np.zeros((1920, 1080, 3), np.uint8); lab = "%s f%d" % (sid, f)
    if got:
        a, b, p = got[0]; cap = cv2.VideoCapture(p); cap.set(cv2.CAP_PROP_POS_FRAMES, f - a); ok, fr = cap.read()
        if ok: im = fr
        else: lab += " READ FAIL"
    else: lab += " NO PART"
    r, c = divmod(i, cols); y, x = r * (th + 26), c * tw
    sheet[y + 26:y + 26 + th, x:x + tw] = cv2.resize(im, (tw, th), interpolation=cv2.INTER_AREA)
    cv2.putText(sheet, lab, (x + 4, y + 19), cv2.FONT_HERSHEY_SIMPLEX, .55, (255, 255, 255), 1, cv2.LINE_AA)
out = os.path.join(ROOT, "sheets/sheet_C.jpg"); cv2.imwrite(out, sheet, [cv2.IMWRITE_JPEG_QUALITY, 88]); print(out, sheet.shape)
