"""append an 11-vs-41 full-size side-by-side (f1095 vs f4042, y 400-1300) under a sheet: python3 work/A/pair_11_41.py sheets/fix2_A.jpg"""
import os, sys, cv2, numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."); P = os.path.join(ROOT, "build", "out", "parts")
def grab(mp4, i):
    cap = cv2.VideoCapture(os.path.join(P, mp4)); cap.set(cv2.CAP_PROP_POS_FRAMES, i); ok, im = cap.read(); return im
a = grab("p01051_01140.mp4", 1095 - 1051)[400:1300]; b = grab("p03985_04099.mp4", 4042 - 3985)[400:1300]
for im, t in ((a, "11 f1095 (jeer)"), (b, "41 f4042 (payoff)")):
    cv2.putText(im, t, (16, 44), cv2.FONT_HERSHEY_SIMPLEX, 1.3, (0, 0, 0), 6, cv2.LINE_AA); cv2.putText(im, t, (16, 44), cv2.FONT_HERSHEY_SIMPLEX, 1.3, (255, 255, 255), 2, cv2.LINE_AA)
pair = np.concatenate([a, b], 1)
out = os.path.join(ROOT, sys.argv[1]); sh = cv2.imread(out)
pair = cv2.resize(pair, (sh.shape[1], int(pair.shape[0] * sh.shape[1] / pair.shape[1])), interpolation=cv2.INTER_AREA)
cv2.imwrite(out, np.concatenate([sh, pair], 0), [cv2.IMWRITE_JPEG_QUALITY, 85]); print(out, sh.shape, pair.shape)
