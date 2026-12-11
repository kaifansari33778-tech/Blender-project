"""bake C's states with timings (warms the cache): python3 bake.py B42:bg42,b6 ..."""
import sys, time
sys.path.insert(0, "/home/user/Blender-project/video/old_mountain/build")
import faulthandler; faulthandler.dump_traceback_later(1500, exit=True)
import render, shots_C as S
for a in sys.argv[1:]:
    nm, sts = a.split(":")
    B = getattr(S, nm)
    for s in (sts.split(",") if sts != "all" else list(B.b)):
        t = time.time(); B.item(s); print(nm, s, "%.1fs" % (time.time() - t), flush=True)
