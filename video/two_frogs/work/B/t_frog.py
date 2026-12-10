import sys, time; sys.path.insert(0, '/home/user/Blender-project/video/two_frogs/build')
import cast_B as B, numpy as np, cv2
views = [dict(az=35, el=12), dict(az=90, el=5), dict(az=0, el=25), dict(az=-40, el=8)]
tiles = []
for sp in ("frog2",):
    for v in views:
        t = time.time()
        R = B.frog_render(sp, B.frog_rig(), dict(v, dist=5, ppu=380), fill=("#ffd8a0", .25))
        print(sp, v, R["a"].shape, "%.1fs" % (time.time() - t))
        im, _ = B.frog_rgba(R)
        bg = np.zeros((560, 560, 3), np.uint8) + np.array([70, 90, 100], np.uint8)
        a = im[..., 3:4] / 255.
        h, w = im.shape[:2]; y0 = (560 - h) // 2; x0 = (560 - w) // 2
        sub = bg[max(0, y0):y0 + h, max(0, x0):x0 + w]
        hh, ww = sub.shape[:2]
        sub[:] = (im[-min(0,y0):-min(0,y0)+hh, -min(0,x0):-min(0,x0)+ww, :3] * a[-min(0,y0):-min(0,y0)+hh, -min(0,x0):-min(0,x0)+ww] + sub * (1 - a[-min(0,y0):-min(0,y0)+hh, -min(0,x0):-min(0,x0)+ww])).astype(np.uint8)
        tiles.append(bg)
rows = [np.hstack(tiles[i:i + 4]) for i in range(0, len(tiles), 4)]
cv2.imwrite('/home/user/Blender-project/video/two_frogs/work/B/t_frog.png', cv2.cvtColor(np.vstack(rows), cv2.COLOR_RGB2BGR))
