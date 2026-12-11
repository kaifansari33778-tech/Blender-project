import sys, time; sys.path.insert(0, "/home/user/Blender-project/video/friends/build")
import friends_cast as FC, depthlight as D, numpy as np, cv2
names = sys.argv[1].split(",") if len(sys.argv) > 1 else ["R_CAM"]
tod = sys.argv[2] if len(sys.argv) > 2 else "golden"
RW = FC.RopeWorld(); tiles = []
for n in names:
    t = time.time(); cm = RW.cam(n); R = RW.render(cm, tod, show_duck=True, front_depth=1.5)
    img = FC.light_pass(R["img"], R["L"], R["occl"])
    img = D.compose([(D.Plane(), {})], base=img)
    out = D.to8(img)
    for k, (x, y) in R["pts"].items():
        if -50 < x < 1130: cv2.circle(out, (int(x), int(y)), 9, (255, 0, 0), 3); cv2.putText(out, k, (int(x) + 10, int(y)), 0, 1.0, (255, 0, 0), 2)
    print(n, "%.1fs" % (time.time() - t), {k: (int(v[0]), int(v[1])) for k, v in R["pts"].items()}, "hz", int(R["horizon"]), "sun", R["sun_xy"])
    tiles.append(cv2.resize(out, (540, 960)))
row = np.concatenate(tiles, 1)
cv2.imwrite("/tmp/claude-0/s/446857730983/scratchpad/world.jpg", cv2.cvtColor(row, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 85])
