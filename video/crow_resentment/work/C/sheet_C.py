"""sheet_C.py - the checking sheet for Artist C FROM THE RENDERED PARTS (build/out/parts): each C shot's middle frame and every beats swap frame,
plus a black-rows scan and the mean brightness (V) of every part. Writes sheets/sheet_C.jpg and prints the scan."""
import os, glob, json, subprocess, sys
import numpy as np, cv2
ROOT = "/home/user/Blender-project/video/crow_resentment"
PARTS = sorted(glob.glob(os.path.join(ROOT, "build/out/parts/p*.mp4")))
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

C_SHOTS = [s for s in tl.shots if 2860 <= s.f0 < 4979]
frames = []
for s in C_SHOTS:
    frames.append(((s.f0 + s.f1) // 2, "%s mid" % s.id))
SWAPS = [(2925, "31 sun"), (3108, "33 flake"), (3240, "34 stone"), (3518, "36 turn"), (3638, "37 cyc"), (3730, "38 band"), (3936, "40 flare"),
         (4014, "41 days"), (4024, "41 night"), (4181, "43 turn"), (4290, "44 lean"), (4480, "46 snow"), (4644, "48 bell"), (4664, "48 LOCK"),
         (4734, "49 nudge"), (4745, "49 narrow"), (4810, "end")]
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
    if b <= 2860 or a >= 4979: continue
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
