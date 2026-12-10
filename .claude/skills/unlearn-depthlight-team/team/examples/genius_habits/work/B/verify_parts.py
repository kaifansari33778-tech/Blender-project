"""frames pulled from the RENDERED parts at the beats' swap moments (stills without beats hide swaps)"""
import os as _os
_P = _os.path.abspath(__file__)
while _P != _os.path.dirname(_P) and not _os.path.isdir(_os.path.join(_P, 'agents')): _P = _os.path.dirname(_P)
PROJECT_ROOT = _P  # the installed project folder (the one holding agents/)

import cv2, numpy as np, os, glob
D = _os.path.join(PROJECT_ROOT, r"video\genius_habits\build\out\parts")
picks = [(1402, "14 blink"), (1430, "14 flick"), (1520, "15 mid"), (1560, "15 tall"), (1620, "16 air"), (1660, "16 air+40"), (1700, "16 push"),
         (1790, "18 lit2"), (1835, "18 blink"), (1900, "18 1:07"), (1960, "19 lit"), (1990, "19 dark"), (2040, "19 eyes"), (2090, "20 leap"), (2104, "20 leap2"),
         (2170, "21 land"), (2182, "21 fold"), (2186, "21 fold2"), (2200, "21 perch"), (2243, "22 blink"), (2270, "22 nod"), (2312, "22 page"), (2345, "22 tilt"),
         (2405, "23 off"), (2420, "23 on"), (2423, "23 flick"), (2476, "24 blink"), (2508, "24 left"), (2518, "24 right"), (2535, "24 dart"),
         (2590, "25 send"), (2625, "25 regret"), (2690, "26 ring"), (2740, "26 all"), (2780, "27"), (2790, "27 buzz"),
         (4165, "42 chat"), (4186, "42 turn"), (4196, "42 lens"), (4201, "42 blink")]
tiles = []
parts = sorted(glob.glob(os.path.join(D, "p*_*.mp4")))
for f, lab in picks:
    src = None
    for p in parts:
        a, b = [int(x) for x in os.path.basename(p)[1:-4].split("_")]
        if a <= f < b: src = (p, f - a)
    if not src: continue
    cap = cv2.VideoCapture(src[0]); cap.set(cv2.CAP_PROP_POS_FRAMES, src[1]); ok, img = cap.read(); cap.release()
    if not ok: continue
    t = cv2.resize(img, (216, 384), interpolation=cv2.INTER_AREA)
    cv2.putText(t, f"{lab} f{f}", (5, 376), cv2.FONT_HERSHEY_SIMPLEX, .45, (255, 255, 255), 1)
    tiles.append(t)
cols = 10; rows = -(-len(tiles) // cols)
while len(tiles) < rows * cols: tiles.append(np.zeros_like(tiles[0]))
g = np.vstack([np.hstack(tiles[r * cols:(r + 1) * cols]) for r in range(rows)])
out = _os.path.join(PROJECT_ROOT, r"video\genius_habits\work\B\parts_verify.jpg")
cv2.imwrite(out, g, [cv2.IMWRITE_JPEG_QUALITY, 88]); print("wrote", out)
