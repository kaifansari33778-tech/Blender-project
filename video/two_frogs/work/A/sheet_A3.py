"""A's v3 sheet FROM THE RENDERED PARTS: tiles at the beats' swap frames + per-part checks, and the 11-vs-41 payoff pair at full size.
python3 work/A/sheet_A3.py -> sheets/sheet_A_v3.jpg, sheets/sheet_A_v3_pair_11_41.jpg"""
import os, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
PARTS = os.path.join(ROOT, "build", "out", "parts")
RANGES = {4: (322, 412), 5: (412, 485), 6: (485, 629), 7: (629, 713), 8: (713, 855), 9: (855, 976), 10: (976, 1051), 11: (1051, 1140),
          22: (2155, 2256), 23: (2256, 2375), 24: (2375, 2464), 39: (3844, 3926), 40: (3926, 3985), 41: (3985, 4099)}
PICK = {4: (335, 370, 405), 5: (418, 448, 470), 6: (500, 566, 580, 610), 7: (650, 690), 8: (720, 752, 800, 820, 840), 9: (860, 900, 945),
        10: (985, 1020), 11: (1058, 1075, 1110), 22: (2170, 2210, 2235), 23: (2265, 2340, 2365), 24: (2380, 2440), 39: (3860, 3910),
        40: (3940, 3975), 41: (3995, 4060, 4090)}
PAIR = ((11, 1110), (41, 4060))
def frames(sid):
    f0, f1 = RANGES[sid]; mp4 = os.path.join(PARTS, "p%05d_%05d.mp4" % (f0, f1))
    if not os.path.exists(mp4): return None
    cap = cv2.VideoCapture(mp4); out = []
    while True:
        ok, im = cap.read()
        if not ok: break
        out.append(im)
    return out
tiles, report, keep = [], [], {}
for sid, (f0, f1) in RANGES.items():
    fr = frames(sid)
    if fr is None: report.append("%s: MISSING" % sid); continue
    n = len(fr); still = 0; prev = None; dark = 0
    for im in fr:
        dark = max(dark, float((im.max(2) < 30).mean()))
        sm = cv2.resize(im, (180, 320), interpolation=cv2.INTER_AREA).astype(np.int16)
        if prev is not None and (np.abs(sm - prev).max(2) > 12).mean() < .0015: still += 1
        prev = sm
    report.append("%s: %d frames (want %d), near-black share max %.3f, still frames %.0f%%" % (sid, n, f1 - f0, dark, 100 * still / max(1, n - 1)))
    for f in PICK[sid]:
        if f - f0 < n:
            im = fr[f - f0]; keep[(sid, f)] = im
            t = cv2.resize(im, (360, 640), interpolation=cv2.INTER_AREA)
            cv2.putText(t, "%s  f%d" % (sid, f), (8, 26), cv2.FONT_HERSHEY_SIMPLEX, .7, (0, 0, 0), 4, cv2.LINE_AA)
            cv2.putText(t, "%s  f%d" % (sid, f), (8, 26), cv2.FONT_HERSHEY_SIMPLEX, .7, (255, 255, 255), 1, cv2.LINE_AA)
            tiles.append(t)
    for s2, f in PAIR:
        if s2 == sid and f - f0 < n: keep[(sid, f)] = fr[f - f0]
print("\n".join(report))
cols = 8; rows = [tiles[i:i + cols] for i in range(0, len(tiles), cols)]
rows = [np.concatenate(r + [np.full_like(tiles[0], 245)] * (cols - len(r)), 1) for r in rows]
os.makedirs(os.path.join(ROOT, "sheets"), exist_ok=True)
out = os.path.join(ROOT, "sheets", "sheet_A_v3.jpg"); cv2.imwrite(out, np.concatenate(rows, 0), [cv2.IMWRITE_JPEG_QUALITY, 88]); print(out)
if all(k in keep for k in PAIR):
    pr = np.concatenate([keep[PAIR[0]], np.full((1920, 24, 3), 245, np.uint8), keep[PAIR[1]]], 1)
    out2 = os.path.join(ROOT, "sheets", "sheet_A_v3_pair_11_41.jpg"); cv2.imwrite(out2, pr, [cv2.IMWRITE_JPEG_QUALITY, 92]); print(out2)
