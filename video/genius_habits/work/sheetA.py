import cv2, numpy as np, glob, os, sys
P = sorted(p for p in glob.glob("build/out/parts/p*.mp4") if ".tmp" not in p)
want = {1: [10, 70, 95], 2: [130, 170], 3: [200, 240], 4: [255, 300, 380], 5: [430, 480, 500], 6: [530, 600], 7: [640, 690], 8: [730, 770],
        9: [830, 890, 940], 10: [985, 1010], 11: [1060, 1130], 12: [1170, 1220], 13: [1245, 1258, 1278, 1300]}
tiles = []
for sid, fs in want.items():
    for f in fs:
        for p in P:
            a, b = map(int, os.path.basename(p)[1:-4].split("_"))
            if a <= f < b:
                cap = cv2.VideoCapture(p); cap.set(cv2.CAP_PROP_POS_FRAMES, f - a); ok, im = cap.read()
                if ok:
                    im = cv2.resize(im, (360, 640), interpolation=cv2.INTER_AREA)
                    cv2.putText(im, "%d f%d" % (sid, f), (8, 24), 0, .7, (0, 255, 255), 2); tiles.append(im)
cols = 8; rows = (len(tiles) + cols - 1) // cols
sh = np.zeros((rows * 640, cols * 360, 3), np.uint8)
for i, t in enumerate(tiles): sh[(i // cols) * 640:(i // cols + 1) * 640, (i % cols) * 360:(i % cols + 1) * 360] = t
cv2.imwrite(sys.argv[1], sh, [cv2.IMWRITE_JPEG_QUALITY, 88]); print(len(tiles))
