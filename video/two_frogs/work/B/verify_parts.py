"""sheet_B: frames pulled from the RENDERED parts (build/out/parts) at the beats' swap frames of shots 12-21, 25-29; also a
black-rows scan and the share of fully still frames per part. python3 work/B/verify_parts.py"""
import cv2, numpy as np, os, glob
HERE = os.path.dirname(os.path.abspath(__file__)); V = os.path.abspath(os.path.join(HERE, "..", ".."))
D = os.path.join(V, "build", "out", "parts")
picks = [(1150, "12 open"), (1200, "12 look up"), (1300, "13 f1 nod"), (1335, "13 f2 turn"), (1380, "14 apex"), (1403, "14 drop"),
         (1440, "15 belly"), (1495, "15 chin+bub"), (1525, "16 eyes"), (1590, "16 blanket"), (1690, "17 smile"), (1727, "17 foot up"),
         (1735, "17 rock"), (1745, "17 rock"), (1775, "18 crouch"), (1800, "18 leap"), (1830, "18 splat"), (1876, "19 fall"),
         (1904, "19 near"), (1910, "19 print"), (1940, "19 end"), (1950, "20 crouch"), (1956, "20 leave"), (1990, "20 cling"),
         (2013, "20 slip"), (2040, "20 tip"), (2060, "20 flip"), (2085, "20 landed"), (2098, "20 last"), (2120, "21 grin"),
         (2505, "25 slits"), (2545, "26 coil"), (2558, "26 harder"), (2606, "26 higher"), (2629, "26 again"), (2665, "26 hang"),
         (2692, "27 up"), (2702, "27 down"), (2760, "28 head"), (2800, "28 freeze"), (2837, "28 sun"), (2855, "28 rim"),
         (2870, "29 open"), (2888, "29 drop"), (2896, "29 land"), (2930, "29 stare")]
parts = sorted([q for q in glob.glob(os.path.join(D, "p*_*.mp4")) if "tmp" not in q])
def src(f):
    for p in parts:
        a, b = [int(x) for x in os.path.basename(p)[1:-4].split("_")]
        if a <= f < b: return p, f - a
tiles = []
for f, lab in picks:
    s = src(f)
    if not s: print("no part for", f); continue
    cap = cv2.VideoCapture(s[0]); cap.set(cv2.CAP_PROP_POS_FRAMES, s[1]); ok, img = cap.read(); cap.release()
    if not ok: continue
    t = cv2.resize(img, (270, 480), interpolation=cv2.INTER_AREA)
    cv2.rectangle(t, (0, 322), (269, 360), (40, 40, 200), 1)
    cv2.putText(t, f"{lab} f{f}", (6, 470), cv2.FONT_HERSHEY_SIMPLEX, .5, (0, 0, 0), 3)
    cv2.putText(t, f"{lab} f{f}", (6, 470), cv2.FONT_HERSHEY_SIMPLEX, .5, (255, 255, 255), 1)
    tiles.append(t)
cols = 10; rows = -(-len(tiles) // cols)
while len(tiles) < rows * cols: tiles.append(np.zeros_like(tiles[0]))
g = np.vstack([np.hstack(tiles[r * cols:(r + 1) * cols]) for r in range(rows)])
out = os.path.join(V, "sheets", os.environ.get("SHEET", "sheet_B.jpg")); os.makedirs(os.path.dirname(out), exist_ok=True)
cv2.imwrite(out, g, [cv2.IMWRITE_JPEG_QUALITY, 88]); print("wrote", out)
# scans: black rows, still share
for p in parts:
    a, b = [int(x) for x in os.path.basename(p)[1:-4].split("_")]
    if not (1140 <= a < 2155 or 2464 <= a < 2970): continue
    cap = cv2.VideoCapture(p); prev = None; still = n = blk = 0
    while True:
        ok, img = cap.read()
        if not ok: break
        n += 1
        rows_ = img.max(axis=(1, 2)); blk = max(blk, int((rows_ < 8).sum()))
        sm = cv2.resize(img, (180, 320), interpolation=cv2.INTER_AREA).astype(np.int16)
        if prev is not None and (np.abs(sm - prev).max(axis=2) > 12).mean() < .0015: still += 1
        prev = sm
    print(os.path.basename(p), "frames", n, "max black rows", blk, "still %.0f%%" % (100 * still / max(1, n - 1)))
