"""sheet.py: sheets/sheet_A.jpg from the RENDERED parts (build/out/parts): per shot first+3, middle, last-3 and every swap frame, each
tile labelled with blacks, flat gate, black rows and (red spans) the red field; per shot the ghost scan and an image pop scan over every
frame. Prints the numbers too."""
import os, sys, glob, json
import numpy as np, cv2
BUILD = "/home/user/Blender-project/video/lizard_chicken/build"
sys.path.insert(0, BUILD); os.chdir(BUILD)
import shotutil as U, timeline as T
tl = T.Timeline()
SWAPS = {1: [41], 2: [202], 3: [294], 8: [778], 10: [], 12: [], 13: [1303], 19: [1779], 20: [1873], 21: [1954, 2008], 28: [2722],
         29: [2814], 30: [2890], 53: [4994], 54: [5081], 55: [5192, 5195, 5197, 5199, 5202, 5206]}
RED = {12: (1142, 1198), 54: (5081, 5167)}
def frames_of(mp4):
    cap = cv2.VideoCapture(mp4); out = []
    while True:
        ok, fr = cap.read()
        if not ok: break
        out.append(fr[..., ::-1])
    return out
tiles, lines = [], []
for sid in sorted(SWAPS):
    sh = [x for x in tl.sl["shots"] if str(x.get("id")) == str(sid)][0]; f0, f1 = int(sh["f0"]), int(sh["f1"])
    mp4 = os.path.join(BUILD, "out", "parts", "p%05d_%05d.mp4" % (f0, f1))
    if not os.path.exists(mp4): lines.append("shot %d: NO PART %s" % (sid, mp4)); continue
    fr = frames_of(mp4)
    small = [cv2.resize(x, (270, 480), interpolation=cv2.INTER_AREA) for x in fr]
    gh = U.ghost_scan(small, f0)
    pops = []
    for i in range(1, len(small) - 2):
        a, b = small[i - 1].astype(np.int16), small[i].astype(np.int16)
        ch = (np.abs(b - a).max(2) > 40).sum()
        if ch < 1500: continue
        for j in (i + 1, i + 2):
            back = (np.abs(small[j].astype(np.int16) - a).max(2) > 40).sum()
            if back < ch * .25: pops.append(f0 + i); break
    pick = sorted(set([f0 + 3, (f0 + f1) // 2, f1 - 4] + [s for s in SWAPS[sid] if f0 <= s < f1] + [s - 1 for s in SWAPS[sid] if f0 < s < f1]))
    worst = dict(bl=0, fl=0, rows=0)
    for f in pick:
        img = fr[f - f0]
        bl = U.blacks(img); fl = U.flat_gate(img); rw = U.black_rows(img)
        rows = rw if isinstance(rw, (int, float)) else len(rw) if hasattr(rw, "__len__") else rw
        worst["bl"] = max(worst["bl"], bl[0]); worst["fl"] = max(worst["fl"], fl); worst["rows"] = max(worst["rows"], rows)
        t = cv2.resize(img, (270, 480), interpolation=cv2.INTER_AREA)[..., ::-1].copy()
        cv2.rectangle(t, (0, 0), (270, 44), (0, 0, 0), -1)
        cv2.putText(t, "s%d f%d%s" % (sid, f, " SWAP" if f in SWAPS[sid] else ""), (4, 14), 0, .42, (255, 255, 255), 1)
        txt = "bk %.1f d2 %s fl %.3f r %s" % (bl[0], bl[1], fl, rows)
        if sid in RED and RED[sid][0] <= f < RED[sid][1]: txt += " red %s" % (U.red_field(img),)
        col = (80, 255, 80) if (bl[0] <= 13 and max(bl[1]) < 20 and fl < .04 and not rows) else (60, 60, 255)
        cv2.putText(t, txt, (4, 32), 0, .32, col, 1)
        tiles.append(t)
    reds = ""
    if sid in RED:
        r = [U.red_field(fr[f - f0]) for f in range(max(f0, RED[sid][0]), min(f1, RED[sid][1]), 4)]
        reds = " red field worst luma %.1f r-b %.1f" % (max(x[0] for x in r), max(x[1] for x in r))
    lines.append("shot %d (%d-%d): blacks p0.5 worst %.1f, flat worst %.3f, black rows %s, ghosts %s, pops %s%s" %
                 (sid, f0, f1, worst["bl"], worst["fl"], worst["rows"], gh[:6], pops[:8], reds))
    print(lines[-1], flush=True)
cols = 8; rows_ = (len(tiles) + cols - 1) // cols
sheet = np.zeros((rows_ * 480, cols * 270, 3), np.uint8)
for i, t in enumerate(tiles): sheet[(i // cols) * 480:(i // cols + 1) * 480, (i % cols) * 270:(i % cols + 1) * 270] = t
os.makedirs("../sheets", exist_ok=True)
cv2.imwrite("../sheets/sheet_A.jpg", sheet, [cv2.IMWRITE_JPEG_QUALITY, 88])
open("../work/A/sheet_A.txt", "w").write("\n".join(lines) + "\n")
