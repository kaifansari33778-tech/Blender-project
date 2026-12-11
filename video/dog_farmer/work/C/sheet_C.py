"""sheet_C.py - Artist C's checking sheet FROM THE RENDERED PARTS (build/out/parts): every C shot's middle frame and every swap frame,
then per part a black-rows scan and the brightness, and per sheet frame the flat gate (< 4 %), luma p0.5 (<= 13) and the darkest 2 % per
channel (< 20). Writes sheets/sheet_C.jpg."""
import os, glob, subprocess, sys
import numpy as np, cv2
ROOT = "/home/user/Blender-project/video/dog_farmer"
PARTS = sorted(p for p in glob.glob(os.path.join(ROOT, "build/out/parts/p*.mp4")) if ".tmp" not in p)
sys.path.insert(0, os.path.join(ROOT, "build"))
import timeline as T
tl = T.Timeline()

def part_of(f):
    for p in PARTS:
        a, b = os.path.basename(p)[1:-4].split("_")
        if int(a) <= f < int(b): return p, int(a), int(b)
    return None, None, None

def grab(f):
    p, a, _ = part_of(f)
    if p is None: return None
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", "%.4f" % ((f - a) / 60.0), "-i", p, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                       capture_output=True)
    if len(r.stdout) < 1080 * 1920 * 3: return None
    return np.frombuffer(r.stdout[:1080 * 1920 * 3], np.uint8).reshape(1920, 1080, 3)

C_IDS = {24, 25, 26, 27} | set(range(35, 52))
C_SHOTS = [s for s in tl.shots if str(s.id) in {str(i) for i in C_IDS}]
frames = [((s.f0 + s.f1) // 2, "%s mid" % s.id) for s in C_SHOTS] + [(s.f0 + 3, "%s f0+3" % s.id) for s in C_SHOTS] + [(s.f1 - 3, "%s f1-3" % s.id) for s in C_SHOTS]
SWAPS = [(2490, "24 lift"), (2530, "24 inspect"), (2625, "25 ears"), (2712, "26 lip"), (2802, "27 back"), (3682, "35 down"),
         (3750, "36 sharp"), (3885, "37 reach"), (3992, "38 bliss"), (4068, "39 squint"), (4122, "39 heart"), (4225, "40 jolt"),
         (4324, "41 nod"), (4430, "42 fade"), (4493, "43 place"), (4530, "43 slide"), (4560, "43 flat"), (4646, "44 set"),
         (4720, "45 swell"), (4822, "46 curl"), (4929, "47 up"), (5027, "48 tilt"), (5152, "49 on"), (5241, "50 down"), (5364, "51 step")]
frames = sorted(frames + SWAPS)
sys.path.insert(0, "/home/user/Blender-project/video/fish_market/work/C"); from gate import flat_gate
tiles, rows_txt = [], []
for f, lab in frames:
    im = grab(f)
    if im is None:
        im = np.full((1920, 1080, 3), 60, np.uint8); lab += " MISSING"
    else:
        rgb = im[..., ::-1].copy()
        g, _ = flat_gate(rgb)
        # the critic's measure (GRADE-01): caption band rows and the tag row left out; luma p0.5 and the mean RGB of the darkest 2 %
        keep = np.ones(1920, bool); keep[1290:1440] = False; keep[180:290] = False
        px = rgb[keep].reshape(-1, 3).astype(np.float32)
        y = px @ np.array([.299, .587, .114], np.float32)
        p05 = float(np.percentile(y, .5)); ch = px[y <= np.percentile(y, 2)].mean(axis=0)
        ok = g < 4 and p05 <= 13 and (ch < 20).all()
        rows_txt.append("f%-5d %-12s flat %5.2f%%  luma p0.5 %5.1f  mean %5.1f  dark2%% RGB %s  %s" % (f, lab, g, p05, y.mean(), ch.round(1), "PASS" if ok else "FAIL"))
    t = cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA)
    t = np.vstack([t, np.full((34, 270, 3), 20, np.uint8)])
    cv2.putText(t, "f%d %s" % (f, lab), (6, 504), cv2.FONT_HERSHEY_SIMPLEX, .5, (240, 240, 240), 1, cv2.LINE_AA)
    tiles.append(t)
cols = 8
while len(tiles) % cols: tiles.append(np.full_like(tiles[0], 20))
out = os.path.join(ROOT, "sheets/sheet_C.jpg"); os.makedirs(os.path.dirname(out), exist_ok=True)
cv2.imwrite(out, np.vstack([np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 88]); print("wrote", out)
print("\n".join(rows_txt))
# black-rows scan + brightness per C part (every 6th frame)
for p in PARTS:
    a, b = [int(x) for x in os.path.basename(p)[1:-4].split("_")]
    if not any(s.f0 == a for s in C_SHOTS): continue
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", "select='not(mod(n\\,6))',scale=270:480", "-vsync", "0", "-f", "rawvideo", "-pix_fmt",
                        "bgr24", "-"], capture_output=True)
    n = len(r.stdout) // (270 * 480 * 3)
    v = np.frombuffer(r.stdout[:n * 270 * 480 * 3], np.uint8).reshape(n, 480, 270, 3)
    black = int((v.max(axis=3).max(axis=2) < 12).sum())
    print("%s frames %d  meanV %.1f  minV(frame) %.1f  black rows %d" % (os.path.basename(p), n, v.max(axis=3).mean(), v.max(axis=3).mean(axis=(1, 2)).min(), black))
