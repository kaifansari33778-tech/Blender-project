import sys, time; sys.path.insert(0, "/home/user/Blender-project/video/fish_market/build")
import shots_C as S
for sh in map(int, sys.argv[1:]):
    t = time.time(); d = S.BUILDS[sh](); print(sh, len(d), "%.0fs" % (time.time() - t), flush=True)
