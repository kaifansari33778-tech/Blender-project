"""render stills of given frames through render.py's machinery in one process and tile them at 270x480 (+ gates)"""
import sys, os, subprocess
sys.path.insert(0, "/home/user/Blender-project/video/lizard_chicken/build")
import numpy as np, cv2
import shotutil as U
OUT = "/tmp/claude-0/s/446857730983/scratchpad"
frames = [int(x) for x in sys.argv[1].split(",")]; name = sys.argv[2] if len(sys.argv) > 2 else "stills"
tiles = []
for f in frames:
    p = os.path.join(OUT, "st_%d.png" % f)
    r = subprocess.run(["python3", "render.py", "still", str(f), p], capture_output=True, text=True)
    if not os.path.exists(p): print(f, "FAILED", r.stdout[-800:], r.stderr[-1500:]); continue
    im = cv2.imread(p)[..., ::-1].copy(); os.remove(p)
    g = U.flat_gate(cv2.resize(im, (540, 960), interpolation=cv2.INTER_AREA)); b = U.blacks(im); rf = U.red_field(im)
    print(f, "flat %.2f%%" % (g * 100), "blacks", b, "band", rf, "rows", U.black_rows(im)[:3], flush=True)
    t = cv2.resize(im, (360, 640), interpolation=cv2.INTER_AREA)
    cv2.putText(t, str(f), (6, 630), cv2.FONT_HERSHEY_SIMPLEX, .6, (255, 255, 0), 2); tiles.append(t)
while len(tiles) % 5: tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite(os.path.join(OUT, name + ".jpg"), np.vstack([np.hstack(tiles[i:i+5]) for i in range(0, len(tiles), 5)])[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 85])
