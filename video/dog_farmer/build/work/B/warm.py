import sys; sys.path.insert(0, "/home/user/Blender-project/video/dog_farmer/build"); sys.argv = ["x"]
import shots_B as S, time
for sid in sorted(S.SPEC):
    t = time.time(); St = S.shot_states(sid)
    for k in St: St[k]
    print("warm", sid, round(time.time() - t, 1), flush=True)
for sid, (b, kw, src) in {29: (S._s11_build, {}, 11), 30: (S._s13_build, dict(eat=1), 13), 31: (S._s31_build, {}, None)}.items():
    sp = S.SPEC.get(src, {})
    with S.fast_blur():
        M = S.memory_states(sid, b, kw, sp.get("fixed"), median=sp.get("median", 34.0), toe=sp.get("toe", (.16, 1.2, .03)), deep=sp.get("deep", True))
    print("warm mem", sid, flush=True)
