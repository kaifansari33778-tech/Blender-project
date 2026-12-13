"""sheet_C.py - Artist C's checking sheet for friends, FROM THE RENDERED PARTS (build/out/parts): for every C shot its first+3, middle and
last-3 frames and every swap frame; per sheet frame the flat gate (< 4 %), luma p0.5 (<= 13) and the darkest 2 % per channel (< 20,
neutral); per C part a black-rows scan, a pop scan (a picture going A -> B -> A within 3 frames) and a ghost scan (shotutil.ghost_scan:
a frame that is a mix of its neighbours = a dissolve). Writes sheets/sheet_C.jpg and prints the numbers."""
import os, glob, subprocess, sys
import numpy as np, cv2
ROOT = "/home/user/Blender-project/video/lizard_chicken"
sys.path.insert(0, os.path.join(ROOT, "build"))
import timeline as T, shotutil as U
PARTS = sorted(p for p in glob.glob(os.path.join(ROOT, "build/out/parts/p*.mp4")) if ".tmp" not in p)
tl = T.Timeline()

def part_of(f):
    for p in PARTS:
        a, b = os.path.basename(p)[1:-4].split("_")
        if int(a) <= f < int(b): return p, int(a), int(b)
    return None, None, None

def grab(f):
    p, a, _ = part_of(f)
    if p is None: return None
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", "select=eq(n\\,%d)" % (f - a), "-vsync", "0", "-frames:v", "1", "-f", "rawvideo",
                        "-pix_fmt", "bgr24", "-"], capture_output=True)
    if len(r.stdout) < 1080 * 1920 * 3: return None
    return np.frombuffer(r.stdout[:1080 * 1920 * 3], np.uint8).reshape(1920, 1080, 3)

C_IDS = {str(i) for i in range(33, 53)}
C_SHOTS = [s for s in tl.shots if str(s.id) in C_IDS]
frames = []
for s in C_SHOTS:
    frames += [(s.f0 + 3, "%s first+3" % s.id), ((s.f0 + s.f1) // 2, "%s mid" % s.id), (s.f1 - 3, "%s last-3" % s.id)]
SWAPS = [(3150, '33 admire'), (3193, '34 l1'), (3205, '34 left'), (3229, '34 r1'), (3241, '34 right'), (3351, '35 lamp'), (3465, '36 lean'), (3650, '38 tuck'), (3744, '39 tail'), (3760, '39 tail in'), (3814, '40 lower'), (3918, '41 lamp'), (4076, '43 flood'), (4198, '44 blink'), (4322, '45 tuck'), (4497, '47 feather'), (4507, '47 pile1'), (4561, '48 swing'), (4565, '48 shut'), (4620, '49 broken'), (4634, '49 gone'), (4730, '50 slide'), (4813, '51 run'), (4872, '52 chin up')]
frames = sorted(set(frames + SWAPS))

def flat_gate(rgb, tol=3):
    q = (cv2.GaussianBlur(rgb, (0, 0), 1.5) // tol).astype(np.int32)
    lab = (q[..., 0] * 65536 + q[..., 1] * 256 + q[..., 2]).ravel()
    vals, cnt = np.unique(lab, return_counts=True); order = np.argsort(-cnt); best = 0
    lab = lab.reshape(rgb.shape[:2])
    for i in order:
        if cnt[i] <= best: break
        m = (lab == vals[i]).astype(np.uint8)
        n, cc, st, _ = cv2.connectedComponentsWithStats(m, connectivity=4)
        if n > 1: best = max(best, int(st[1:, cv2.CC_STAT_AREA].max()))
    return best / rgb.shape[0] / rgb.shape[1] * 100

tiles, rows_txt, fails = [], [], 0
for f, lab in frames:
    im = grab(f)
    if im is None:
        im = np.full((1920, 1080, 3), 60, np.uint8); lab += " MISSING"; fails += 1
    else:
        rgb = im[..., ::-1].copy()
        g = flat_gate(cv2.resize(rgb, (540, 960), interpolation=cv2.INTER_AREA))
        p05, ch, tint = U.blacks(rgb)
        bl = U.red_field(rgb)
        bm = rgb.copy(); hot = (rgb.max(axis=2) > 200) | ((rgb[..., 0] > 150) & (rgb[..., 1] < 90)); bm[hot] = np.median(rgb[1290:1440, 200:880].reshape(-1, 3), axis=0); bl2 = U.red_field(bm)
        ok = g < 4 and p05 <= 13 and max(ch) < 20 and tint <= 8
        fails += not ok
        rows_txt.append("f%-5d %-14s flat %5.2f%%  luma p0.5 %5.1f  dark2%% RGB %s tint %.0f  band luma %.0f r-b %.0f (masked %.0f %.0f)  %s" % (f, lab, g, p05, ch, tint, bl[0], bl[1], bl2[0], bl2[1], "PASS" if ok else "FAIL"))
        lab += "  %.1f%% %.0f" % (g, p05)
    t = cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA)
    t[322:323] = (0, 200, 255); t[360:361] = (0, 200, 255)
    t = np.vstack([t, np.full((30, 270, 3), 20, np.uint8)])
    cv2.putText(t, "f%d %s" % (f, lab), (4, 500), cv2.FONT_HERSHEY_SIMPLEX, .42, (240, 240, 240), 1, cv2.LINE_AA)
    tiles.append(t)

def part_frames(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", "scale=270:480", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True)
    n = len(r.stdout) // (270 * 480 * 3)
    return np.frombuffer(r.stdout[:n * 270 * 480 * 3], np.uint8).reshape(n, 480, 270, 3)

def pops(v, big=12.0):
    """a picture change that comes back within 3 frames: d(i-1, i) big and d(i-1, i+k) small for k in 1..2"""
    out = []; v = v.astype(np.float32)
    for i in range(1, len(v) - 2):
        d = np.abs(v[i] - v[i - 1]).mean()
        if d < big: continue
        for k in (1, 2):
            if i + k < len(v) and np.abs(v[i + k] - v[i - 1]).mean() < d * .25: out.append(i); break
    return out

scan = []
for s in C_SHOTS:
    p = [q for q in PARTS if os.path.basename(q)[1:-4].split("_")[0] == "%05d" % s.f0]
    if not p: scan.append("%s: NO PART" % s.id); fails += 1; continue
    v = part_frames(p[0])
    br = U.black_rows(v[::6].max(axis=0))
    pp = pops(v); gh = U.ghost_scan(list(v), f0=s.f0)
    scan.append("%-4s f%d-%d  frames %d  black rows %s  pops %s  ghosts %s" % (s.id, s.f0, s.f1, len(v), br[:6] if br else "none",
                [s.f0 + i for i in pp] or "none", [g[0] for g in gh] or "none"))

head = np.full((150, 270 * 8, 3), 16, np.uint8)
cv2.putText(head, "lizard_chicken - Artist C - shots 33-52 - from the rendered parts", (12, 40), cv2.FONT_HERSHEY_SIMPLEX, .9, (240, 240, 240), 2, cv2.LINE_AA)
cv2.putText(head, "tile: frame, label, flat gate %%, luma p0.5 (caption band lines in yellow). Pass: flat < 4 %%, p0.5 <= 13, dark 2 %% < 20 neutral", (12, 80),
            cv2.FONT_HERSHEY_SIMPLEX, .6, (200, 200, 200), 1, cv2.LINE_AA)
cv2.putText(head, "frames checked %d, failing %d" % (len(frames), fails), (12, 118), cv2.FONT_HERSHEY_SIMPLEX, .7, (120, 255, 120) if not fails else (80, 80, 255), 2, cv2.LINE_AA)
cols = 8
while len(tiles) % cols: tiles.append(np.full_like(tiles[0], 20))
body = np.vstack([np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)])
foot = np.full((22 * (len(scan) + 1) + 10, body.shape[1], 3), 16, np.uint8)
for i, line in enumerate(["per part (every frame, 270x480): black rows, pop scan, ghost scan"] + scan):
    cv2.putText(foot, line, (12, 22 + i * 22), cv2.FONT_HERSHEY_SIMPLEX, .55, (220, 220, 220), 1, cv2.LINE_AA)
out = os.path.join(ROOT, "sheets/sheet_C.jpg"); os.makedirs(os.path.dirname(out), exist_ok=True)
cv2.imwrite(out, np.vstack([head, body, foot]), [cv2.IMWRITE_JPEG_QUALITY, 86]); print("wrote", out)
print("\n".join(rows_txt)); print("\n".join(scan)); print("failing frames:", fails)
