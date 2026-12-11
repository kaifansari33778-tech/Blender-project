import sys, time; sys.path.insert(0, "/home/user/Blender-project/video/friends/build")
import friends_cast as FC, depthlight as D, numpy as np, cv2
jobs = [a.split(":") for a in sys.argv[1].split(",")]
tiles = []
for cls, cname, tod in jobs:
    L = getattr(FC, cls)(); t = time.time(); cm = L.cam(cname); R = L.render(cm, tod)
    img = FC.light_pass(R["img"], R["L"], R["occl"]); out = D.to8(img)
    for k, (x, y) in R["pts"].items():
        if -50 < x < 1130 and -50 < y < 1970: cv2.circle(out, (int(x), int(y)), 8, (255, 0, 0), 3); cv2.putText(out, k, (int(x) + 10, int(y)), 0, .9, (255, 0, 0), 2)
    print(cls, cname, tod, "%.1fs" % (time.time() - t), "p50 luma", int(np.median(D.lum(img)) * 255))
    tiles.append(cv2.resize(out, (432, 768)))
row = np.concatenate(tiles, 1)
cv2.imwrite(sys.argv[2] if len(sys.argv) > 2 else "/tmp/claude-0/s/446857730983/scratchpad/rooms.jpg", cv2.cvtColor(row, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 85])
