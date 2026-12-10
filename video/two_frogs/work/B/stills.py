"""B's quick check: python3 work/B/stills.py out.jpg F F F ...  -> grid of rendered frames (caption on), 4 per row, 360 px wide"""
import sys, os
sys.argv_ = sys.argv; HERE = os.path.dirname(os.path.abspath(__file__)); BUILD = os.path.join(HERE, "..", "..", "build")
sys.path.insert(0, BUILD); os.chdir(os.path.join(HERE, "..", ".."))
import render as RM, numpy as np, cv2
R = RM.Renderer()
out = sys.argv_[1]; fs = [int(x) for x in sys.argv_[2:]]
tiles = []
for f in fs:
    img = R.image(f)
    a = img.toarray() if hasattr(img, "toarray") else np.asarray(img)
    a = np.ascontiguousarray(a[..., :3])
    t = cv2.resize(a, (360, 640), interpolation=cv2.INTER_AREA).copy()
    cv2.putText(t, str(f), (8, 26), cv2.FONT_HERSHEY_SIMPLEX, .8, (255, 255, 255), 2)
    cv2.rectangle(t, (0, 430), (359, 480), (0, 0, 255), 1)
    tiles.append(t); print(f, flush=True)
while len(tiles) % 4: tiles.append(np.zeros_like(tiles[0]))
rows = [np.hstack(tiles[i:i + 4]) for i in range(0, len(tiles), 4)]
cv2.imwrite(out, np.vstack(rows))
