"""checking sheet FROM THE RENDERED PARTS (build/out/parts) at the beats' swap frames -> sheets/fix_C_v3.jpg"""
import cv2, numpy as np, os, glob, sys
ROOT = "/home/user/Blender-project/video/two_frogs"
PARTS = os.path.join(ROOT, "build/out/parts")
FR = [(42, 4120), (42, 4165), (42, 4200), (42, 4250), (45, 4490), (45, 4540), (45, 4600), (45, 4625), (46, 4650), (46, 4670), (46, 4700), (46, 4715), (46, 4740), (46, 4770), (47, 4800), (47, 4850), (47, 4865), (47, 4890)]
parts = []
for p in glob.glob(os.path.join(PARTS, "p?????_?????.mp4")):
    a, b = os.path.basename(p)[1:-4].split("_"); parts.append((int(a), int(b), p))
tw, th = 270, 480; cols = 6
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
out = os.path.join(ROOT, "sheets/fix_C_v3.jpg"); cv2.imwrite(out, sheet, [cv2.IMWRITE_JPEG_QUALITY, 88]); print(out, sheet.shape)
