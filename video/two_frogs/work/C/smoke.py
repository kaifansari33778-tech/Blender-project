import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "build"))
import skia, timeline as T, shots_C as S
TL = T.Timeline()
R = {1:(0,155),2:(155,252),3:(252,322),30:(2970,3083),31:(3083,3182),32:(3182,3272),33:(3272,3358),34:(3358,3459),35:(3459,3569),36:(3569,3661),37:(3661,3755),38:(3755,3844),42:(4099,4259),43:(4259,4356),44:(4356,4472),45:(4472,4632),46:(4632,4778),47:(4778,4905)}
surf = skia.Surface(1080, 1920); c = surf.getCanvas()
for sid in map(int, sys.argv[1:]) if len(sys.argv) > 1 else R:
    f0, f1 = R[sid]; t = time.time()
    for f in range(f0, f1, 7):
        st = TL.state(f); assert str(st["id"]) == str(sid), (f, st["id"])
        S.SHOTS[sid](c, f, st)
    print(sid, "ok %.1fs" % (time.time() - t), flush=True)
