import sys, os, time
sys.path.insert(0, "/home/user/Blender-project/video/friends/build")
import numpy as np, cv2
import friends_cast as FC
from friends_cast import Plane, D, HSPEC
L = (-.35, -.45, .82); rd = (.7, -.7)
def fig(fn, *a, **k):
    p = Plane(); fn(p, *a, **k); return p
items = []
t = time.time()
items.append(("max warm", fig(FC.max_hero, 540, 520, 130, yaw=25, L=L, rd=rd, look="warm", pose="stand", bottom=7)))
items.append(("max pyj", fig(FC.max_hero, 540, 520, 130, yaw=-20, L=L, rd=rd, look="pyjamas", pose="wave", bottom=7)))
items.append(("max worn hood", fig(FC.max_hero, 540, 520, 130, yaw=15, L=L, rd=rd, look="worn", pose="phone", hood=True, snow=.7, spec=HSPEC(mouth="flat", brows="sad"), bottom=7)))
items.append(("max feet", fig(FC.max_hero, 540, 520, 130, yaw=30, L=L, rd=rd, look="feet", pose="mug", bottom=7, holds=(FC.prop_hold("mug", 0, 40, 70), None))))
items.append(("theo", fig(FC.theo, 540, 520, 130, yaw=-25, L=L, rd=rd, pose="hold", bottom=4.0, legs="stand", ground=1400)))
items.append(("theo winter", fig(FC.theo, 540, 520, 130, yaw=20, L=L, rd=rd, winter=True, snow=.8, pose="stand", bottom=7)))
for k in FC.FRIENDS:
    hold = {"selfie": (FC.prop_hold("ringlight_phone", 0, -30, 60, 10), None), "boba": (FC.prop_hold("boba", 0, 40, 150), None)}.get(k)
    items.append((k, fig(lambda p, *a, **kw: FC.friend(k, p, *a, **kw), 540, 520, 130, yaw=20 if k in ("gym","suit","gamer") else -20, L=L, rd=rd, pose="phone" if k=="selfie" else ("mug" if k=="boba" else "stand"), holds=hold, bottom=7, hat=(k=="beats"))))
print("draw", time.time() - t)
bg = np.zeros((1920, 1080, 3), np.float32) + np.array(D.C("#5a5470"), np.float32)
tiles = []
for name, p in items:
    img = D.compose([(p, {})], base=bg)
    im = (np.clip(img, 0, 1) * 255).astype(np.uint8)[200:1500]
    im = cv2.resize(im, (540, 650)); cv2.putText(im, name, (10, 30), 0, .9, (255, 255, 255), 2)
    tiles.append(im)
while len(tiles) % 6: tiles.append(np.zeros_like(tiles[0]))
rows = [np.concatenate(tiles[i:i + 6], 1) for i in range(0, len(tiles), 6)]
out = np.concatenate(rows, 0)
cv2.imwrite(sys.argv[1] if len(sys.argv) > 1 else "/tmp/claude-0/s/446857730983/scratchpad/figtest.jpg", cv2.cvtColor(out, cv2.COLOR_RGB2BGR))
