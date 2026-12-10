"""black rows and still frames in Artist A's parts (frames 0-1337). Caption band y 1290-1440 masked for the stillness test."""
import cv2, numpy as np, glob, os, json
P = sorted(p for p in glob.glob("build/out/parts/p*.mp4") if ".tmp" not in p)
sl = json.load(open("shotlist_full.json", encoding="utf-8"))
bad = []; still = {}; prev = None
for p in P:
    a, b = map(int, os.path.basename(p)[1:-4].split("_"))
    if a >= 1338: continue
    cap = cv2.VideoCapture(p); f = a; prev = None
    while True:
        ok, im = cap.read()
        if not ok or f >= 1338: break
        g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
        rows = (g.max(axis=1) <= 2).mean()
        if rows > .0: bad.append((f, round(rows * 100, 1)))
        m = np.ones_like(g, bool); m[1290:1440] = False
        if prev is not None:
            d = np.abs(g.astype(np.int16) - prev)[m].mean()
            still.setdefault(p, []).append(d < .15)
        prev = g.astype(np.int16); f += 1
print("frames with black rows:", len(bad), bad[:10])
for p, v in still.items(): print(os.path.basename(p), "still %.0f%%" % (100 * np.mean(v)))
