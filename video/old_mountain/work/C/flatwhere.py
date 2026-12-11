import cv2, numpy as np, sys
for fn in sys.argv[1:]:
    x = cv2.imread(fn)[..., ::-1]
    q = (cv2.GaussianBlur(x, (0, 0), 1.5) // 3).astype(np.int32); lab = q[..., 0] * 65536 + q[..., 1] * 256 + q[..., 2]
    best = (0, None, None)
    for v in np.unique(lab)[:4096]:
        m = (lab == v).astype(np.uint8)
        if m.sum() <= best[0]: continue
        n, cc, st, _ = cv2.connectedComponentsWithStats(m, connectivity=4)
        if n > 1:
            i = st[1:, 4].argmax() + 1
            if st[i, 4] > best[0]: best = (st[i, 4], v, st[i, :4])
    v = best[1]; print(fn, round(best[0] / (1080 * 1920) * 100, 1), "% box", best[2], "rgb", [(v >> 16) * 3, ((v >> 8) & 255) * 3, (v & 255) * 3])
