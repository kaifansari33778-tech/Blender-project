"""sheet_B.jpg from the RENDERED parts: each shot's middle + every swap frame; black rows/cols scan; flat gate; luma / darkest 2 %"""
import cv2, numpy as np, glob, os, sys
os.chdir("/home/user/Blender-project/video/dog_farmer/build")
sys.path.insert(0, "/home/user/Blender-project/video/dog_farmer/build/work/B")
from gate import flat_gate, darks
SHOTS = {7: (667, 794), 8: (794, 867), 9: (867, 995), 10: (995, 1109), 11: (1109, 1192), 12: (1192, 1251), 13: (1251, 1338), 14: (1338, 1458),
         15: (1458, 1562), 20: (2001, 2112), 21: (2112, 2218), 22: (2218, 2360), 23: (2360, 2475), 28: (2897, 3013), 29: (3013, 3068),
         30: (3068, 3207), 31: (3207, 3332), 32: (3332, 3420), 33: (3420, 3491), 34: (3491, 3632)}
SWAPS = [746, 940, 1041, 1279, 1381, 1523, 2054, 2146, 2180, 2293, 2388, 2959, 3114, 3275, 3368, 3436, 3532]
EXTRA = [3060, 3154, 3315, 2170]       # the drains near their end, the coin rolling
parts = sorted(p for p in glob.glob("out/parts/p*.mp4") if ".tmp" not in p)
def span(p): a, b = os.path.basename(p)[1:-4].split("_"); return int(a), int(b)
def shot_of(f): return [k for k, (a, b) in SHOTS.items() if a <= f < b]
mine = [p for p in parts if any(a <= span(p)[0] < b for a, b in SHOTS.values())]
want = sorted(set([(a + b) // 2 for a, b in SHOTS.values()] + SWAPS + EXTRA))
frames, black, seen = {}, [], 0
for p in mine:
    a, b = span(p); cap = cv2.VideoCapture(p); f = a
    while True:
        ok, im = cap.read()
        if not ok: break
        if shot_of(f):
            seen += 1; g = im.mean(axis=2)
            rows = np.where(g.mean(axis=1) < 4)[0]; cols = np.where(g.mean(axis=0) < 4)[0]
            if len(rows) or len(cols): black.append((f, len(rows), len(cols)))
            if f in want: frames[f] = im
        f += 1
print("frames scanned %d; black rows/cols frames: %d %s" % (seen, len(black), black[:10]))
tw, th = 270, 480; tiles = []; rep = {}
for f in want:
    if f not in frames: continue
    sh = shot_of(f)[0]; rgb = frames[f][..., ::-1].copy()
    g, _ = flat_gate(rgb); l05, c2, mean = darks(rgb)
    ok = g < 4 and l05 <= 13 and max(c2) < 20
    rep.setdefault(sh, []).append((f, round(g, 2), round(l05), [round(x) for x in c2], round(mean), "OK" if ok else "FAIL"))
    t = cv2.resize(frames[f], (tw, th), interpolation=cv2.INTER_AREA)
    cv2.rectangle(t, (0, 0), (tw, 26), (0, 0, 0), -1)
    cv2.putText(t, "s%d f%d" % (sh, f), (6, 19), cv2.FONT_HERSHEY_SIMPLEX, .6, (255, 255, 255), 1, cv2.LINE_AA)
    cv2.rectangle(t, (0, 26), (tw, 30), (0, 160, 0) if ok else (0, 0, 220), -1)
    tiles.append(t)
n = 8; rows = []
while tiles:
    r = tiles[:n]; tiles = tiles[n:]
    while len(r) < n: r.append(np.zeros((th, tw, 3), np.uint8))
    rows.append(np.hstack(r))
cv2.imwrite("work/B/sheet_B.jpg", np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88])
print("tiles", sum(len(v) for v in rep.values()), "of", len(want))
for sh in sorted(rep):
    for r in rep[sh]: print("s%d f%d flat %.2f%% p0.5 %d ch2%% %s mean %d %s" % ((sh,) + r))
