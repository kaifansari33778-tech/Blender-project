import cv2, numpy as np, glob, os, sys
sys.path.insert(0, '/home/user/Blender-project/agents/artist/kit')
parts = sorted(p for p in glob.glob('out/parts/p*.mp4') if '.tmp' not in p)
def span(p): a, b = os.path.basename(p)[1:-4].split('_'); return int(a), int(b)
mine = [p for p in parts if 431 <= span(p)[0] < 1585 or span(p)[0] == 2923]
shots = {5:(431,495),6:(495,571),7:(571,720),8:(720,779),9:(779,868),10:(868,997),11:(997,1128),12:(1128,1266),13:(1266,1342),14:(1342,1455),15:(1455,1585),30:(2923,3047)}
swaps = [459,529,596,625,746,802,828,904,954,1039,1197,1295,1401,1426,1516,1554,2983]
want = sorted(set([ (a+b)//2 for a,b in shots.values()] + swaps + [1470,1495]))
frames = {}; black = []
for p in mine:
    a, b = span(p); cap = cv2.VideoCapture(p); f = a
    while True:
        ok, im = cap.read()
        if not ok: break
        g = im.mean(axis=2)
        rows = np.where(g.mean(axis=1) < 4)[0]
        cols = np.where(g.mean(axis=0) < 4)[0]
        if len(rows) or len(cols): black.append((f, len(rows), len(cols)))
        if f in want: frames[f] = im
        f += 1
print("black rows/cols frames:", len(black), black[:10])
tw, th = 270, 480; tiles = []
for f in want:
    if f not in frames: continue
    t = cv2.resize(frames[f], (tw, th), interpolation=cv2.INTER_AREA)
    sh = [k for k,(a,b) in shots.items() if a <= f < b][0]
    cv2.rectangle(t, (0,0), (tw, 26), (0,0,0), -1)
    cv2.putText(t, "s%d f%d" % (sh, f), (6, 19), cv2.FONT_HERSHEY_SIMPLEX, .6, (255,255,255), 1, cv2.LINE_AA)
    tiles.append(t)
n = 8; rows = []
while tiles:
    r = tiles[:n]; tiles = tiles[n:]
    while len(r) < n: r.append(np.zeros((th, tw, 3), np.uint8))
    rows.append(np.hstack(r))
cv2.imwrite('work/B/sheet_B.jpg', np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88])
for f in (459, 1039, 1197, 1495): 
    if f in frames: cv2.imwrite('work/B/full_%d.jpg' % f, frames[f])
print("tiles", len(want))
sys.path.insert(0, '/home/user/Blender-project/video/fish_market/work/C')
from gate import flat_gate
worst = {}
for f in want:
    if f not in frames: continue
    g, _ = flat_gate(frames[f][..., ::-1].copy())
    sh = [k for k,(a,b) in shots.items() if a <= f < b][0]
    worst[sh] = max(worst.get(sh, (0,0)), (round(g, 2), f))
print("flat gate worst per shot:", worst)
