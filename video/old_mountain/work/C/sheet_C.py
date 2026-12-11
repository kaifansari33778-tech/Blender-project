"""sheet_C.py - Artist C's checking sheet FROM THE RENDERED PARTS (build/out/parts): every C shot's middle frame and every swap frame,
then per part a black-rows scan and the brightness, and per sheet frame the flat gate (< 4 %), luma p0.5 (<= 13) and the darkest 2 % per
channel (< 20). Writes sheets/sheet_C.jpg."""
import os, glob, subprocess, sys
import numpy as np, cv2
ROOT = "/home/user/Blender-project/video/old_mountain"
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

C_IDS = {7, 8, 12, 26, 38} | set(range(42, 59))
C_SHOTS = [s for s in tl.shots if str(s.id) in {str(i) for i in C_IDS}]
frames = [((s.f0 + s.f1) // 2, "%s mid" % s.id) for s in C_SHOTS] + [(s.f0 + 3, "%s f0+3" % s.id) for s in C_SHOTS] + [(s.f1 - 3, "%s f1-3" % s.id) for s in C_SHOTS]
SWAPS = [(791, "8 bow"), (1175, "12 look"), (2574, "26 turn"), (3649, "38 son"), (4016, "42 tumble"), (4024, "42 again"), (4040, "42 clack"),
         (4084, "43 kids"), (4088, "43 clack"), (4141, "44 look"), (4171, "44 again"), (4200, "44 back"), (4247, "45 louder"),
         (4330, "46 roll"), (4338, "46 warm"), (4368, "46 sit"), (4480, "47 turn"),
         (4599, "48 autumn"), (4615, "48 winter"), (4644, "48 spring"), (4726, "49 smile"), (4896, "50 crush"), (4910, "50 dark"),
         (5008, "51 open"), (5020, "51 free"), (5121, "52 down"), (5203, "53 turn"), (5308, "54 sun"), (5441, "55 lamp"), (5528, "56 tray"),
         (5628, "57 eyes"), (5686, "58 lit"), (5688, "58 dim"), (5940, "end"), (6050, "end mid")]
frames = sorted(frames + SWAPS)
def flat_gate(rgb, tol=3):
    """shotutil.flat_gate (largest 4-connected one-colour region after a 3 px blur, tol 3), but testing colours by pixel count, largest
    first, and stopping once a colour has fewer pixels than the best region (same result, seconds not minutes)"""
    q = (cv2.GaussianBlur(rgb, (0, 0), 1.5) // tol).astype(np.int32)
    lab = (q[..., 0] * 65536 + q[..., 1] * 256 + q[..., 2]).ravel()
    vals, cnt = np.unique(lab, return_counts=True); order = np.argsort(-cnt); best = 0
    lab = lab.reshape(rgb.shape[:2])
    for i in order:
        if cnt[i] <= best: break
        m = (lab == vals[i]).astype(np.uint8)
        n, cc, st, _ = cv2.connectedComponentsWithStats(m, connectivity=4)
        if n > 1: best = max(best, int(st[1:, cv2.CC_STAT_AREA].max()))
    return best / rgb.shape[0] / rgb.shape[1] * 100, None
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
