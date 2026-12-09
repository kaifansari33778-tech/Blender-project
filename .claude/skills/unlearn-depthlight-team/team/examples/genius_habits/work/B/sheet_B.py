"""work/sheet_B.jpg: 2-3 frames per shot of Artist B (shot functions called directly, no caption, no grade.py),
caption band y 1290-1440 outlined in red, shot id + local frame under each."""
import os as _os
_P = _os.path.abspath(__file__)
while _P != _os.path.dirname(_P) and not _os.path.isdir(_os.path.join(_P, 'agents')): _P = _os.path.dirname(_P)
PROJECT_ROOT = _P  # the installed project folder (the one holding agents/)

import sys, os, json
ROOT = _os.path.join(PROJECT_ROOT, r"video\genius_habits")
sys.path.insert(0, os.path.join(ROOT, "build"))
import numpy as np, cv2, skia
import shots_B as SB
sh = {str(s["id"]): s for s in json.load(open(os.path.join(ROOT, "shotlist_full.json"), encoding="utf-8"))["shots"]}
pick = {"14": (10, 70, 110), "15": (10, 120), "16": (20, 80, 90), "17": (30,), "18": (5, 110), "19": (10, 60, 130), "20": (2, 40),
        "21": (10, 70), "22": (20, 45, 80, 112), "23": (5, 20, 40), "24": (20, 100), "25": (8, 40), "26": (20, 50, 100), "27": (10, 55), "42": (10, 45)}
only = sys.argv[1:] or list(pick)
tiles = []
for sid in only:
    s = sh[sid]
    for lf in pick[sid]:
        f = s["f0"] + lf
        if f >= s["f1"]: continue
        st = dict(id=s["id"], lf=lf, f0=s["f0"], f1=s["f1"], shot=s, beats=False, end_card=False,
                  camera=dict(scale=1.0, cx=540, cy=960, rot=0), shake=(0, 0), actors={}, overlays={})
        sf = skia.Surface(1080, 1920); c = sf.getCanvas(); c.clear(skia.ColorBLACK)
        SB.SHOTS[sid](c, f, st)
        img = np.ascontiguousarray(sf.makeImageSnapshot().toarray()[..., :3])
        sm = cv2.resize(img, (180, 320), interpolation=cv2.INTER_AREA); V = cv2.cvtColor(sm, cv2.COLOR_BGR2HSV)[..., 2] / 2.55
        print(f"  V mean {V.mean():5.1f}  low25% {V[240:].mean():5.1f}", flush=True)
        cv2.rectangle(img, (0, 1290), (1079, 1440), (40, 40, 230), 4)
        t = cv2.resize(img, (270, 480), interpolation=cv2.INTER_AREA)
        cv2.putText(t, f"{sid} lf{lf}", (6, 470), cv2.FONT_HERSHEY_SIMPLEX, .6, (255, 255, 255), 2)
        tiles.append(t); print(sid, lf, flush=True)
cols = 8; rows = -(-len(tiles) // cols)
while len(tiles) < rows * cols: tiles.append(np.zeros_like(tiles[0]))
grid = np.vstack([np.hstack(tiles[r * cols:(r + 1) * cols]) for r in range(rows)])
out = os.path.join(ROOT, "work", "sheet_B.jpg" if len(sys.argv) == 1 else "B/sheet_part.jpg")
cv2.imwrite(out, grid, [cv2.IMWRITE_JPEG_QUALITY, 90]); print("wrote", out)
