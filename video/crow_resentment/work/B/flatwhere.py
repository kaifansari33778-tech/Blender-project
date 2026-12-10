import sys, cv2, numpy as np
for fn in sys.argv[1:]:
    bgr = cv2.imread(fn); rgb8 = bgr[..., ::-1].copy()
    lab = cv2.cvtColor(cv2.GaussianBlur(rgb8, (0, 0), 1), cv2.COLOR_RGB2LAB).astype(np.int32)
    q = (lab[..., 0] // 6) * 10000 + (lab[..., 1] // 5) * 100 + (lab[..., 2] // 5)
    best = 0; bm = None
    for v in np.unique(q):
        m = (q == v).astype(np.uint8)
        if m.sum() < best: continue
        n, lb, st, _ = cv2.connectedComponentsWithStats(m, 4)
        if n > 1:
            i = 1 + st[1:, cv2.CC_STAT_AREA].argmax()
            if st[i, cv2.CC_STAT_AREA] > best: best = st[i, cv2.CC_STAT_AREA]; bm = lb == i; x, y, w, h = st[i, :4]
    print(fn, "%.2f%%" % (best / q.size * 100), "box", x, y, w, h, "mean rgb", rgb8[bm].mean(0).astype(int))
