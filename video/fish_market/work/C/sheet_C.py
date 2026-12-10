"""sheet_C.py - the checking sheet for Artist C FROM THE RENDERED PARTS (build/out/parts): each C shot's middle frame and every beats swap frame,
plus a black-rows scan and the mean brightness (V) of every part. Writes sheets/sheet_C.jpg and prints the scan."""
import os, glob, json, subprocess, sys
import numpy as np, cv2
ROOT = "/home/user/Blender-project/video/fish_market"
PARTS = sorted(p for p in glob.glob(os.path.join(ROOT, "build/out/parts/p*.mp4")) if ".tmp" not in p)
sys.path.insert(0, os.path.join(ROOT, "build"))
import timeline as T
tl = T.Timeline()

def part_of(f):
    for p in PARTS:
        a, b = os.path.basename(p)[1:-4].split("_")
        if int(a) <= f < int(b): return p, int(a)
    return None, None

def grab(f):
    p, a = part_of(f)
    if p is None: return None
    t = (f - a) / 60.0
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", "%.4f" % t, "-i", p, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True)
    if len(r.stdout) < 1080 * 1920 * 3: return None
    return np.frombuffer(r.stdout[:1080 * 1920 * 3], np.uint8).reshape(1920, 1080, 3)

C_IDS = {16, 17, 18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 31}
C_SHOTS = [s for s in tl.shots if s.id in C_IDS or str(s.id) in {str(i) for i in C_IDS}]
frames = []
for s in C_SHOTS:
    frames.append(((s.f0 + s.f1) // 2, "%s mid" % s.id))
SWAPS = [(1616, "16 work"), (1698, "17 brows"), (1811, "19 eyes"), (1848, "19 dbltake"), (1875, "19 shrug"), (1989, "20 gesture"),
         (2046, "21 fold2"), (2109, "22 marker"), (2160, "22 circle"), (2170, "22 widen"), (2244, "23 p chin"), (2261, "23 h chin"),
         (2479, "25 lay"), (2606, "27 turn"), (2730, "28 write"), (2770, "28 lines"), (2853, "29 smile"), (3112, "31 reach"), (3188, "31 last")]
frames += SWAPS
frames.sort()
tiles = []
for f, lab in frames:
    im = grab(f)
    if im is None: im = np.full((1920, 1080, 3), 60, np.uint8); lab += " MISSING"
    t = cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA)
    t = np.vstack([t, np.full((34, 270, 3), 20, np.uint8)])
    cv2.putText(t, "f%d %s" % (f, lab), (6, 504), cv2.FONT_HERSHEY_SIMPLEX, .5, (240, 240, 240), 1, cv2.LINE_AA)
    tiles.append(t)
cols = 8
while len(tiles) % cols: tiles.append(np.full_like(tiles[0], 20))
rows = [np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]
out = os.path.join(ROOT, "sheets/sheet_C.jpg")
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88]); print("wrote", out)

# black-rows scan + brightness per part (every 6th frame)
for p in PARTS:
    a, b = [int(x) for x in os.path.basename(p)[1:-4].split("_")]
    if b <= 1585 or a >= 3189 or (b <= 2441 and a >= 2301) or (a >= 2923 and b <= 3047): continue
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", "select='not(mod(n\\,6))',scale=270:480", "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                       capture_output=True)
    n = len(r.stdout) // (270 * 480 * 3)
    v = np.frombuffer(r.stdout[:n * 270 * 480 * 3], np.uint8).reshape(n, 480, 270, 3)
    rowmax = v.max(axis=3).max(axis=2)          # per frame, per row: the brightest pixel
    black = int((rowmax < 12).sum())
    print("%s frames %d  meanV %.1f  minV(frame) %.1f  black rows %d" % (os.path.basename(p), n, v.max(axis=3).mean(), v.max(axis=3).mean(axis=(1, 2)).min(), black))

# flat gate (< 4 %) on every C shot's middle frame and the sent-back swaps, measured on the rendered parts
sys.path.insert(0, os.path.join(ROOT, "work/C")); from gate import flat_gate
for f, lab in frames:
    im = grab(f)
    if im is None: continue
    g, _ = flat_gate(im[..., ::-1].copy())
    print("flat f%d %-10s %.2f%% %s" % (f, lab, g, "PASS" if g < 4 else "FAIL"))
