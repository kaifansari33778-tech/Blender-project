import cv2, numpy as np, glob, os
D = os.path.dirname(os.path.abspath(__file__))
fs = sorted(glob.glob(os.path.join(D, "f[0-9][0-9][0-9][0-9].png")))
shot = lambda f: [1,2,3,4,5,6,7,17,19,20,38][[0,86,153,232,302,415,522,1536,1768,1865,3759].index(max(x for x in [0,86,153,232,302,415,522,1536,1768,1865,3759] if x <= f))]
tiles = []
for p in fs:
    f = int(os.path.basename(p)[1:5]); im = cv2.resize(cv2.imread(p), (270, 480), interpolation=cv2.INTER_AREA)
    cv2.rectangle(im, (0, 0), (270, 26), (30, 24, 30), -1)
    cv2.putText(im, "shot %d  f%d" % (shot(f), f), (6, 19), cv2.FONT_HERSHEY_DUPLEX, .55, (230, 230, 230), 1, cv2.LINE_AA)
    cv2.line(im, (0, 322), (270, 322), (0, 200, 255), 1); cv2.line(im, (0, 360), (270, 360), (0, 200, 255), 1)   # caption band 1290-1440
    tiles.append(im)
cols = 9
while len(tiles) % cols: tiles.append(np.zeros_like(tiles[0]))
rows = [np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]
out = np.vstack(rows)
cv2.imwrite(os.path.join(os.path.dirname(D), "sheet_A.jpg"), out, [cv2.IMWRITE_JPEG_QUALITY, 90]); print(out.shape, len(fs))
