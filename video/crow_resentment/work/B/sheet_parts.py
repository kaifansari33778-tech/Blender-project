"""sheet_B.jpg from the RENDERED parts: each shot's middle + every beats swap frame of shots 13-30; plus a black-rows scan,
mean brightness and the still-frame share per part."""
import cv2, numpy as np, os, glob, json
ROOT = "/home/user/Blender-project/video/crow_resentment"
D = os.path.join(ROOT, "build", "out", "parts")
sl = json.load(open(os.path.join(ROOT, "shotlist_full.json")))["shots"]
shots = [s for s in sl if str(s["id"]).isdigit() and 13 <= int(s["id"]) <= 30]
swaps = {}
for line in open(os.path.join(ROOT, "work", "choreo", "swaps_full.txt")):
    if ":" not in line: continue
    sid, rest = line.split(":", 1)
    if not sid.strip().isdigit(): continue
    for it in rest.split(","):
        it = it.strip().split(" ")
        if it and it[0].isdigit(): swaps.setdefault(int(sid), []).append((int(it[0]), it[1] if len(it) > 1 else ""))
picks = []
for s in shots:
    sid = int(s["id"]); picks.append(((s["f0"] + s["f1"]) // 2, "%d mid" % sid))
    for f, nm in swaps.get(sid, []): picks.append((f + 1, "%d %s" % (sid, nm.split("->")[-1][:16])))
parts = [p for p in sorted(glob.glob(os.path.join(D, "p*_*.mp4"))) if ".tmp" not in p]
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
    t = cv2.resize(img, (216, 384), interpolation=cv2.INTER_AREA)
    cv2.rectangle(t, (0, 360), (216, 384), (0, 0, 0), -1)
    cv2.putText(t, "%s f%d" % (lab, f), (4, 377), cv2.FONT_HERSHEY_SIMPLEX, .42, (255, 255, 255), 1)
    tiles.append(t)
cols = 9; rows = -(-len(tiles) // cols)
while len(tiles) < rows * cols: tiles.append(np.zeros_like(tiles[0]))
g = np.vstack([np.hstack(tiles[r * cols:(r + 1) * cols]) for r in range(rows)])
out = os.path.join(ROOT, "sheets", "sheet_B.jpg"); os.makedirs(os.path.dirname(out), exist_ok=True)
cv2.imwrite(out, g, [cv2.IMWRITE_JPEG_QUALITY, 88]); print("wrote", out, len(tiles), "tiles")
# per part: black rows, brightness, stillness
for s in shots:
    p = os.path.join(D, "p%05d_%05d.mp4" % (s["f0"], s["f1"]))
    if not os.path.exists(p): print(s["id"], "MISSING"); continue
    cap = cv2.VideoCapture(p); prev = None; still = 0; n = 0; black = 0; V = []
    while True:
        ok, img = cap.read()
        if not ok: break
        n += 1
        if n % 3 == 0:
            black = max(black, int((img.max(axis=(1, 2)) <= 2).sum()))
            V.append(cv2.cvtColor(img, cv2.COLOR_BGR2HSV)[..., 2].mean() / 2.55)
        sm = cv2.resize(img, (180, 320), interpolation=cv2.INTER_AREA).astype(np.int16); sm[160 * 1290 // 960 // 1:160 * 1440 // 960] = 0
        if prev is not None and (np.abs(sm - prev).max(axis=2) > 12).mean() < .0015: still += 1
        prev = sm
    print("shot %s frames %d  black rows %d  V %.1f  still %.0f%%" % (s["id"], n, black, np.mean(V), 100 * still / max(1, n - 1)))
