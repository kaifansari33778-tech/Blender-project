import sys, time; sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
import shots_B as S
for nm in sys.argv[1:]:
    t = time.time()
    fn = getattr(S, nm)
    if nm == "_r3_states":
        for cap in (15, 40, 70): fn(cap)
    else: fn()
    print(nm, "%.0f s" % (time.time() - t), flush=True)
