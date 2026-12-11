import sys, time; sys.path.insert(0, "/home/user/Blender-project/video/friends/build")
import friends_cast as FC, depthlight as D, numpy as np, cv2
items = [("max", n) for n in FC.DRAWINGS["max"]] + [("theo", n) for n in FC.DRAWINGS["theo"]] + [("gym", n) for n in FC.DRAWINGS["six"]]
tiles = []
for actor, n in items:
    p = D.Plane(); kw = FC.drawing("six" if actor in FC.FRIENDS else actor, n)
    L = (-.4, -.5, .75); rd = (1, -.3)
    if actor == "max": FC.max_hero(p, 540, 700, 150, L=L, rd=rd, **kw)
    elif actor == "theo": FC.theo(p, 540, 700, 150, L=L, rd=rd, **kw)
    else: FC.friend(actor, p, 540, 700, 150, L=L, rd=rd, **kw)
    img = D.compose([(p, {})], base=np.full((1920, 1080, 3), .35, np.float32))
    t = cv2.resize(D.to8(img), (270, 480)); cv2.putText(t, n[:22], (4, 20), 0, .5, (255, 255, 0), 1); tiles.append(t)
while len(tiles) % 8: tiles.append(np.zeros_like(tiles[0]))
rows = [np.concatenate(tiles[i:i + 8], 1) for i in range(0, len(tiles), 8)]
cv2.imwrite("/tmp/claude-0/s/446857730983/scratchpad/drawings.jpg", cv2.cvtColor(np.concatenate(rows, 0), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 85])
