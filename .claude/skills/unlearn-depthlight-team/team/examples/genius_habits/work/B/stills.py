"""graded frames through the real renderer (beats, grade, captions): python work/B/stills.py out.jpg f1 f2 ... ; prints V mean per frame"""
import os as _os
_P = _os.path.abspath(__file__)
while _P != _os.path.dirname(_P) and not _os.path.isdir(_os.path.join(_P, 'agents')): _P = _os.path.dirname(_P)
PROJECT_ROOT = _P  # the installed project folder (the one holding agents/)

import sys, os
ROOT = _os.path.join(PROJECT_ROOT, r"video\genius_habits")
sys.path.insert(0, os.path.join(ROOT, "build")); os.chdir(ROOT)
sys.argv = [sys.argv[0]] + sys.argv[1:]
import numpy as np, cv2
import render as RM
R = RM.Renderer()
out = sys.argv[1]; frames = [int(x) for x in sys.argv[2:]]
tiles = []
for f in frames:
    img = np.ascontiguousarray(R.image(f).toarray()[..., :3])
    sm = cv2.resize(img, (180, 320), interpolation=cv2.INTER_AREA); V = cv2.cvtColor(sm, cv2.COLOR_BGR2HSV)[..., 2] / 2.55
    print(f"f{f}: V {V.mean():5.1f}  below1440 {V[240:].mean():5.1f}", flush=True)
    t = cv2.resize(img, (540, 960), interpolation=cv2.INTER_AREA); cv2.putText(t, f"f{f} V{V.mean():.0f}", (8, 950), cv2.FONT_HERSHEY_SIMPLEX, .8, (255, 255, 255), 2)
    tiles.append(t)
cols = min(4, len(tiles)); rows = -(-len(tiles) // cols)
while len(tiles) < rows * cols: tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite(out, np.vstack([np.hstack(tiles[r * cols:(r + 1) * cols]) for r in range(rows)]), [cv2.IMWRITE_JPEG_QUALITY, 90]); print("wrote", out)
