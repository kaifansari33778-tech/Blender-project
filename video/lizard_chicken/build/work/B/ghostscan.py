"""ghostscan.py: find dissolves (a frame that is a mix of the frames around it) in B's rendered parts.
For each frame f, with A = f-2 and C = f+2: on the pixels where A and C differ a lot, fit f = a*A + (1-a)*C. A good fit with a between
.2 and .8 means f is a blend of the two (a ghost, or a light crossfade). Prints the runs per shot so each can be judged: a drawing
(a figure, a prop) must never dissolve; a light change may.
usage: python3 work/B/ghostscan.py [shot ids]"""
import os, sys, json, cv2, numpy as np
BUILD = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PARTS = os.path.join(BUILD, "out", "parts")
sl = json.load(open(os.path.join(os.path.dirname(BUILD), "shotlist_full.json"), encoding="utf-8"))
SH = {int(x["id"]): (int(x["f0"]), int(x["f1"])) for x in (sl["shots"] if isinstance(sl, dict) else sl)
      if str(x.get("id")).isdigit() and int(x["id"]) in (4, 5, 6, 7, 9, 11, 14, 15, 16, 17, 18, 22, 23, 24, 25, 26, 27, 31, 32)}
def frames(p):
    cap = cv2.VideoCapture(p); out = []
    while True:
        ok, im = cap.read()
        if not ok: break
        out.append(cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA).astype(np.float32))
    return out
ONLY = {int(x) for x in sys.argv[1:]}
for sid, (a, b) in sorted(SH.items()):
    if ONLY and sid not in ONLY: continue
    p = os.path.join(PARTS, "p%05d_%05d.mp4" % (a, b))
    if not os.path.exists(p): print("shot %d: no part" % sid); continue
    fr = frames(p); hits = []
    for i in range(3, len(fr) - 3):
        A, F, C = fr[i - 3], fr[i], fr[i + 3]
        d = np.abs(A - C).max(axis=2)
        m = d > 80                                   # big changes only: camera drift leaves thin edges below this area
        if m.sum() < 1500: continue
        x = (A - C)[m]; y = (F - C)[m]
        k = np.abs(x) > 60
        r = y[k] / x[k]                              # per-pixel alpha: a dissolve has one alpha everywhere, motion has 0s and 1s
        mid = float(((r > .25) & (r < .75)).mean())
        al = float(np.median(r))
        if mid > .5: hits.append((a + i, round(al, 2), int(m.sum())))
    runs = []
    for h in hits:
        if runs and h[0] - runs[-1][-1][0] <= 2: runs[-1].append(h)
        else: runs.append([h])
    print("shot %d: %s" % (sid, "no dissolve" if not runs else "; ".join("f%d-%d (alpha %s, %d px)" % (r[0][0], r[-1][0], r[len(r) // 2][1], r[len(r) // 2][2]) for r in runs)))
