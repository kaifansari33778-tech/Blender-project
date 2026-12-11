"""checking sheet FROM THE RENDERED PARTS (build/out/parts) at the beats' swap frames -> sheets/sheet_C_v4.jpg"""
import cv2, numpy as np, os, glob, sys
ROOT = "/home/user/Blender-project/video/two_frogs"
PARTS = os.path.join(ROOT, "build/out/parts")
FR = [(1, 10), (1, 30), (1, 80), (1, 140), (2, 170), (2, 200), (2, 240), (3, 260), (3, 310), (30, 3000), (30, 3025), (31, 3110), (31, 3160), (31, 3175), (32, 3240), (33, 3285), (33, 3320), (34, 3380), (34, 3410), (35, 3480), (35, 3520), (36, 3590), (36, 3610), (37, 3670), (37, 3715), (38, 3765), (38, 3790), (42, 4120), (42, 4200), (43, 4270), (43, 4340), (44, 4380), (44, 4440), (45, 4490), (45, 4540), (45, 4600), (46, 4650), (46, 4700), (46, 4740), (47, 4800), (47, 4865), (47, 4890), ("end", 4950)]
parts = []
for p in glob.glob(os.path.join(PARTS, "p?????_?????.mp4")):
    a, b = os.path.basename(p)[1:-4].split("_"); parts.append((int(a), int(b), p))
tw, th = 216, 384; cols = 8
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
out = os.path.join(ROOT, "sheets/sheet_C_v4.jpg"); cv2.imwrite(out, sheet, [cv2.IMWRITE_JPEG_QUALITY, 88]); print(out, sheet.shape)
