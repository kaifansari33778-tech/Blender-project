"""A's checking sheet FROM THE RENDERED PARTS: frames at the beats' swap frames, plus per-part checks (black rows, still share).
python3 work/A/sheet_parts.py  -> sheets/sheet_A.jpg"""
import os, glob, json, cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, "..", "..")
PARTS = os.path.join(ROOT, "build", "out", "parts")
PICK = {4: (330, 370, 400), 5: (430, 448, 470), 6: (500, 566, 573, 610), 7: (650, 690), 8: (720, 790, 820, 852), 9: (860, 935),
        10: (980, 1020), 11: (1060, 1075, 1090, 1120), 22: (2170, 2210, 2235), 23: (2260, 2340, 2365), 24: (2380, 2420), 39: (3860, 3900),
        40: (3950,), 41: (3990, 4042, 4080)}
RANGES = {4: (322, 412), 5: (412, 485), 6: (485, 629), 7: (629, 713), 8: (713, 855), 9: (855, 976), 10: (976, 1051), 11: (1051, 1140),
          22: (2155, 2256), 23: (2256, 2375), 24: (2375, 2464), 39: (3844, 3926), 40: (3926, 3985), 41: (3985, 4099)}
import sys
ONLY = [int(x) for x in sys.argv[2:]] if len(sys.argv) > 2 else None
OUTNAME = sys.argv[1] if len(sys.argv) > 1 else "sheet_A.jpg"
tiles, report = [], []
for sid, (f0, f1) in RANGES.items():
    if ONLY and sid not in ONLY: continue
    mp4 = os.path.join(PARTS, "p%05d_%05d.mp4" % (f0, f1))
    if not os.path.exists(mp4): report.append("%s: MISSING %s" % (sid, os.path.basename(mp4))); continue
    cap = cv2.VideoCapture(mp4); frames = []
    while True:
        ok, im = cap.read()
        if not ok: break
        frames.append(im)
    n = len(frames); black = 0; still = 0; prev = None
    for i, im in enumerate(frames):
        rows = im.reshape(im.shape[0], -1).max(1)
        black = max(black, int((rows < 8).sum()))
        sm = cv2.resize(im, (180, 320), interpolation=cv2.INTER_AREA).astype(np.int16)
        if prev is not None and (np.abs(sm - prev).max(2) > 12).mean() < .0015: still += 1
        prev = sm
    report.append("%s: %d frames (want %d), pure-black rows max %d, still %.0f%%" % (sid, n, f1 - f0, black, 100 * still / max(1, n - 1)))
    for f in PICK[sid]:
        if f - f0 < n:
            im = cv2.resize(frames[f - f0], (360, 640), interpolation=cv2.INTER_AREA)
            cv2.rectangle(im, (20, 430), (320, 480), (0, 0, 255), 1)
            cv2.putText(im, "%s  f%d" % (sid, f), (8, 26), cv2.FONT_HERSHEY_SIMPLEX, .7, (0, 0, 0), 4, cv2.LINE_AA)
            cv2.putText(im, "%s  f%d" % (sid, f), (8, 26), cv2.FONT_HERSHEY_SIMPLEX, .7, (255, 255, 255), 1, cv2.LINE_AA)
            tiles.append(im)
print("\n".join(report))
cols = 8; rows = [tiles[i:i + cols] for i in range(0, len(tiles), cols)]
rows = [np.concatenate(r + [np.zeros_like(tiles[0])] * (cols - len(r)), 1) for r in rows]
out = os.path.join(ROOT, "sheets", OUTNAME)
cv2.imwrite(out, np.concatenate(rows, 0), [cv2.IMWRITE_JPEG_QUALITY, 85]); print(out)
