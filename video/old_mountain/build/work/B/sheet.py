"""sheet_B.jpg from the RENDERED parts (build/out/parts): every B shot's first+3, middle and last-3 frames plus every beats swap frame
(the .5 point of each drawing -> drawing_b ramp), a black-rows/cols scan on every frame, a pop scan (a frame that differs from both
neighbours far more than they differ from each other, inside a hold), the flat gate and the blacks (luma p0.5, darkest 2% per channel,
darkest-2% mean) per tile."""
import cv2, numpy as np, glob, os, sys, json
B = "/home/user/Blender-project/video/old_mountain/build"
os.chdir(B); sys.path.insert(0, B + "/work/B")
from gate import flat_gate, darks
sl = json.load(open("../shotlist_full.json"))["shots"]
IDS = [13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37]
SHOTS = {}
for s in sl:
    if s.get("id") in IDS:
        fr = s.get("frames") or [s.get("f0"), s.get("f1")]
        SHOTS[s["id"]] = (int(fr[0]), int(fr[1]) + (1 if "frames" in s and len(fr) == 2 and fr[1] < 99999 and s.get("f1") is None else 0))
if len(sys.argv) > 1 and sys.argv[1] == "--spans": print(SHOTS); sys.exit()
bt = json.load(open("../beats_full.json"))["shots"]
SWAPS = []
for sid in IDS:
    for a, v in ((bt.get(str(sid)) or {}).get("actors") or {}).items():
        keys = v.get("keys") or []
        for i, k in enumerate(keys):
            if k.get("drawing_b") and k.get("drawing_b") != k.get("drawing"):
                b0 = float(k.get("blend") or 0)
                for k2 in keys[i + 1:]:
                    if k2.get("blend") is not None and float(k2["blend"]) >= .5:
                        f0, f1, b1 = int(k["f"]), int(k2["f"]), float(k2["blend"])
                        SWAPS.append(int(round(f0 + (f1 - f0) * (.5 - b0) / max(1e-3, b1 - b0)))); break
parts = sorted(p for p in glob.glob("out/parts/p*.mp4") if ".tmp" not in p)
def span(p): a, b = os.path.basename(p)[1:-4].split("_"); return int(a), int(b)
def shot_of(f): return [k for k, (a, b) in SHOTS.items() if a <= f < b]
mine = [p for p in parts if any(a <= span(p)[0] < b for a, b in SHOTS.values())]
want = set(SWAPS)
for a, b in SHOTS.values(): want |= {a + 3, (a + b) // 2, b - 4}
want = sorted(want)
frames, black, pops, seen, missing = {}, [], [], 0, []
for p in mine:
    a, b = span(p); cap = cv2.VideoCapture(p); f = a; prev = []
    while True:
        ok, im = cap.read()
        if not ok: break
        if shot_of(f):
            seen += 1; g = im.mean(axis=2)
            rows = np.where(g.mean(axis=1) < 4)[0]; cols = np.where(g.mean(axis=0) < 4)[0]
            if len(rows) or len(cols): black.append((f, len(rows), len(cols)))
            if f in want: frames[f] = im
            sm = cv2.resize(im, (135, 240), interpolation=cv2.INTER_AREA).astype(np.float32)
            prev.append((f, sm))
            if len(prev) >= 3:
                (fa, A), (fb, Bm), (fc, Cm) = prev[-3:]
                dab, dbc, dac = np.abs(A - Bm).mean(), np.abs(Bm - Cm).mean(), np.abs(A - Cm).mean()
                if dab > 6 and dbc > 6 and dac < .35 * min(dab, dbc): pops.append((fb, round(float(dab), 1), round(float(dac), 1)))
        f += 1
cover = sorted(f for a, b in SHOTS.values() for f in range(a, b))
have = set()
for p in mine:
    a, b = span(p); have |= set(range(a, b))
missing = [f for f in cover if f not in have]
print("frames scanned %d; frames with no part %d; black rows/cols frames: %d %s; pops (A-B-A): %d %s" % (seen, len(missing), len(black), black[:10], len(pops), pops[:12]))
tw, th = 270, 480; tiles = []; rep = {}; flat_max = 0
for f in want:
    if f not in frames: continue
    sh = shot_of(f)[0]; rgb = frames[f][..., ::-1].copy()
    g, _ = flat_gate(rgb); l05, c2, mean, dm = darks(rgb)
    ok = g < 4 and l05 <= 13 and max(c2) < 20 and max(dm) < 20
    rep.setdefault(sh, []).append((f, round(g, 2), round(l05), [round(x) for x in c2], [round(x) for x in dm], round(mean), "OK" if ok else "FAIL"))
    t = cv2.resize(frames[f], (tw, th), interpolation=cv2.INTER_AREA)
    cv2.rectangle(t, (0, 0), (tw, 26), (0, 0, 0), -1)
    cv2.putText(t, "s%d f%d%s" % (sh, f, " swap" if f in SWAPS else ""), (6, 19), cv2.FONT_HERSHEY_SIMPLEX, .55, (255, 255, 255), 1, cv2.LINE_AA)
    cv2.rectangle(t, (0, 26), (tw, 30), (0, 160, 0) if ok else (0, 0, 220), -1)
    cv2.putText(t, "flat %.1f p.5 %d d2 %d" % (g, l05, max(dm)), (6, th - 8), cv2.FONT_HERSHEY_SIMPLEX, .45, (255, 255, 255), 1, cv2.LINE_AA)
    tiles.append(t)
n = 10; rows = []
while tiles:
    r = tiles[:n]; tiles = tiles[n:]
    while len(r) < n: r.append(np.zeros((th, tw, 3), np.uint8))
    rows.append(np.hstack(r))
hdr = np.zeros((70, tw * n, 3), np.uint8)
cv2.putText(hdr, "Artist B old_mountain shots 13-25, 27-37 (rendered parts) | frames %d | black-row frames %d | pops %d | missing %d" % (seen, len(black), len(pops), len(missing)),
            (10, 45), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 255, 255), 2, cv2.LINE_AA)
cv2.imwrite("work/B/sheet_B.jpg", np.vstack([hdr] + rows), [cv2.IMWRITE_JPEG_QUALITY, 86])
print("tiles", sum(len(v) for v in rep.values()), "of", len(want))
for sh in sorted(rep):
    for r in rep[sh]: print("s%d f%d flat %.2f%% p0.5 %d ch2%% %s dark2%%mean %s mean %d %s" % ((sh,) + r))
