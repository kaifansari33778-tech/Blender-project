"""verify_parts.py - one_year_king (Director, 2026-12-11; made generic from video/two_frogs/work/B/verify_parts.py).
Pulls frames from the RENDERED parts (build/out/parts/p<F0>_<F1>.mp4) at every beat swap frame (and each shot's middle) of one
batch's shots, tiles them at phone size (270x480, the caption band y 1290-1440 outlined) into build/out/verify_<batch>.jpg, and scans
every part of that batch for pure-black rows and the share of fully still frames.
Run: python3 build/verify_parts.py [A|B|C|all]"""
import cv2, numpy as np, os, glob, json, sys
HERE = os.path.dirname(os.path.abspath(__file__)); V = os.path.dirname(HERE)
D = os.path.join(HERE, "out", "parts")
batch = (sys.argv[1] if len(sys.argv) > 1 else "all").upper()
SL = json.load(open(os.path.join(V, "shotlist_full.json"), encoding="utf-8"))
shots = [s for s in SL["shots"] if s["id"] != "end" and (batch == "ALL" or s["batch"] == batch)]
picks = []
for s in shots:
    picks.append(((s["f0"] + s["f1"]) // 2, "%s mid" % s["id"]))
    for b in s.get("beats", []):
        if "frame" in b: picks.append((min(b["frame"] + 10, s["f1"] - 1), "%s %s" % (s["id"], b.get("word", b["phrase"]))))
picks.sort()
parts = sorted(q for q in glob.glob(os.path.join(D, "p*_*.mp4")) if "tmp" not in q)
def rng(p): return [int(x) for x in os.path.basename(p)[1:-4].split("_")]
def src(f):
    for p in parts:
        a, b = rng(p)
        if a <= f < b: return p, f - a
tiles = []
for f, lab in picks:
    s = src(f)
    if not s: print("no part for", f, lab); continue
    cap = cv2.VideoCapture(s[0]); cap.set(cv2.CAP_PROP_POS_FRAMES, s[1]); ok, img = cap.read(); cap.release()
    if not ok: continue
    t = cv2.resize(img, (270, 480), interpolation=cv2.INTER_AREA)
    cv2.rectangle(t, (0, 322), (269, 360), (40, 40, 200), 1)
    for col, w in (((0, 0, 0), 3), ((255, 255, 255), 1)): cv2.putText(t, "%s f%d" % (lab, f), (6, 470), cv2.FONT_HERSHEY_SIMPLEX, .45, col, w)
    tiles.append(t)
if tiles:
    cols = 10; rows = -(-len(tiles) // cols)
    sheet = np.full((rows * 480, cols * 270, 3), 30, np.uint8)
    for k, t in enumerate(tiles): sheet[(k // cols) * 480:(k // cols + 1) * 480, (k % cols) * 270:(k % cols + 1) * 270] = t
    out = os.path.join(HERE, "out", "verify_%s.jpg" % batch.lower()); cv2.imwrite(out, sheet, [cv2.IMWRITE_JPEG_QUALITY, 88]); print("sheet:", out)
ids = {(s["f0"], s["f1"]) for s in shots}
for p in parts:
    a, b = rng(p)
    if batch != "ALL" and not any(a < f1 and b > f0 for f0, f1 in ids): continue
    cap = cv2.VideoCapture(p); black = still = n = 0; prev = None
    while True:
        ok, img = cap.read()
        if not ok: break
        n += 1; g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        if (g.max(axis=1) < 6).any(): black += 1
        if prev is not None and np.abs(g.astype(np.int16) - prev).max() <= 2: still += 1
        prev = g.astype(np.int16)
    cap.release()
    print("%s: %d frames, %d with black rows, %.0f %% fully still" % (os.path.basename(p), n, black, 100.0 * still / max(1, n - 1)))
