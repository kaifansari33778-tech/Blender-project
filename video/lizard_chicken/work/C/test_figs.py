import sys
sys.path.insert(0, "/home/user/Blender-project/video/lizard_chicken/build")
import numpy as np, cv2, lizard_cast as LC
from lizard_cast import D, Plane
L = (-.4, -.5, .75); rd = (1, -.3)
jobs = [("liz", dict(pose="rock_sit", yaw=-35, face="public", garland="dead", belly=2)),
        ("liz", dict(pose="rock_sit", yaw=35, face="scan", garland="fresh2")),
        ("liz", dict(pose="rock_bask", yaw=-30, face="public", garland="fresh2")),
        ("liz", dict(pose="chin_tuck", yaw=-30, face="public", garland="fresh2")),
        ("liz", dict(pose="rock_sit", yaw=-110, face="public", garland="fresh2")),
        ("hen", dict(kind="speckled", pose="stand", face="look_up", yaw=60)),
        ("hen", dict(kind="speckled", pose="run", face="panic", yaw=80)),
        ("hen", dict(kind="red", pose="peck", face="calm", yaw=-70)),
        ("hen", dict(kind="speckled", pose="sit", face="sleep", yaw=-40)),
        ("gate", dict(t=0.0)), ("gate", dict(t=1.0))]
tiles = []
for k, kw in jobs:
    p = Plane("#8090a8")
    if k == "liz": a = LC.lizard(p, 540, 700, 330, L=L, rd=rd, **kw)
    elif k == "hen": kind = kw.pop("kind"); a = LC.hen(kind, p, 540, 960, 500, L=L, rd=rd, **kw)
    else: a = LC.gate(p, 400, 1500, 900, kw["t"], L, rd)
    print(k, kw, {kk: (np.round(v, 0).tolist() if isinstance(v, (tuple, list)) and len(v) < 5 else None) for kk, v in (a or {}).items()}, flush=True)
    t = cv2.resize(D.to8(p.straight()), (270, 480)); cv2.putText(t, str(kw)[:40], (3, 14), cv2.FONT_HERSHEY_SIMPLEX, .33, (255, 255, 0), 1); tiles.append(t)
while len(tiles) % 6: tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite("/tmp/claude-0/s/446857730983/scratchpad/figs.jpg", np.vstack([np.hstack(tiles[i:i+6]) for i in range(0, len(tiles), 6)])[..., ::-1])
