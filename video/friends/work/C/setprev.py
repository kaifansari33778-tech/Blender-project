"""quick look at C's sets: python3 work/C/setprev.py name [name...] -> work/C/set_<name>.jpg (light pass + a fit grade, band lines)"""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "build"))
import numpy as np, cv2
import friends_cast as FC, cast_C as C, shotutil as U
OUT = os.path.dirname(os.path.abspath(__file__))
ORDER = ("back", "inside", "wall", "seat", "mid", "wheel", "counter", "body", "front")
def look(name, s):
    layers = []
    for k in ORDER: layers += s.get(k, [])
    if "room" in s: layers.append((s["room"], {}))
    raw = FC.D.compose(layers)
    lp = FC.light_pass(raw, s["L"])
    prm = FC.grade_clamp(FC.grade_params(lp, 36.0))
    img = FC.finish(raw, s["L"], prm)
    fg = U.flat_gate(cv2.resize((img * 255).astype(np.uint8), (540, 960)))
    print(name, "prm", [round(v, 3) for v in prm], "flat %.1f%%" % (fg * 100), "blacks", U.blacks(img), "mean", round(float(img.mean() * 255), 1))
    o = (img[..., ::-1] * 255).astype(np.uint8).copy()
    for y in (1290, 1440): cv2.line(o, (0, y), (1080, y), (0, 255, 255), 2)
    cv2.rectangle(o, (60, 210), (960, 1600), (0, 200, 0), 1)
    cv2.imwrite(os.path.join(OUT, "set_%s.jpg" % name), cv2.resize(o, (540, 960)), [cv2.IMWRITE_JPEG_QUALITY, 88])
if __name__ == "__main__":
    for a in sys.argv[1:]:
        t = time.time(); nm, _, arg = a.partition(":")
        fn = getattr(C, nm); s = fn(*[eval(x) for x in arg.split(",") if x]) if arg else fn()
        look(a.replace(":", "_").replace(",", "_").replace("'", ""), s); print("  %.1fs" % (time.time() - t))
