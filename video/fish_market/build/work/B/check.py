import cv2, numpy as np, glob, os
def frames(a, b):
    out = {}
    for p in sorted(x for x in glob.glob('out/parts/p*.mp4') if '.tmp' not in x):
        s, e = [int(v) for v in os.path.basename(p)[1:-4].split('_')]
        if e <= a or s >= b: continue
        cap = cv2.VideoCapture(p); f = s
        while True:
            ok, im = cap.read()
            if not ok: break
            if a <= f < b: out[f] = im
            f += 1
    return out
F = frames(1395, 1456)
print("s14 luma", [(f, round(float(cv2.cvtColor(F[f], cv2.COLOR_BGR2GRAY).mean()), 1)) for f in range(1398, 1440, 2)])
def strip(fr, crop, name, sc=.5):
    F = frames(min(fr), max(fr) + 1)
    t = []
    for f in fr:
        x0, y0, x1, y1 = crop; im = cv2.resize(F[f][y0:y1, x0:x1], None, fx=sc, fy=sc)
        cv2.putText(im, str(f), (5, 20), cv2.FONT_HERSHEY_SIMPLEX, .6, (0, 0, 255), 2); t.append(im)
    cv2.imwrite('work/B/%s.jpg' % name, np.hstack(t))
strip(range(614, 622), (0, 500, 1080, 1920), "st7", .25)
strip(range(1515, 1527), (0, 300, 1080, 1700), "st15", .2)
strip(range(733, 741), (300, 650, 780, 1100), "st8", .4)
strip(range(1127, 1135), (0, 0, 1080, 1920), "st12", .15)
strip([1340, 1400, 1430, 2990, 3040], (0, 1100, 1080, 1600), "band", .3)
strip(range(897, 903), (0, 500, 1080, 1700), "st10", .2)
strip(range(1029, 1036), (0, 300, 1080, 1700), "st11", .2)
