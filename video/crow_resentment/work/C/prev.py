"""prev.py SHOT key[,key...] - build the kept states of a shot through its _sNN_states() and write a strip with the caption band drawn"""
import sys, importlib, numpy as np, cv2
sys.path.insert(0, "/home/user/Blender-project/video/crow_resentment/build")
mod = importlib.import_module(sys.argv[1]); fn = getattr(mod, "_s%s_states" % sys.argv[2])
S = fn(); keys = sys.argv[3].split(",") if len(sys.argv) > 3 else list(S)[:4]
import skia
sys.path.insert(0, '/home/user/Blender-project/video/crow_resentment/work/C'); from gate import flat_gate
outs = []
for k in keys:
    img, (x0, y0) = S[k]
    sf = skia.Surface(1080, 1920); c = sf.getCanvas(); c.clear(skia.ColorBLACK); c.drawImage(img, x0, y0)
    a = sf.makeImageSnapshot().toarray()[..., :3].copy()          # BGRA on this build: [:3] is BGR
    a[1288:1292] = (0, 0, 255); a[1438:1442] = (0, 0, 255)
    g, _ = flat_gate(sf.makeImageSnapshot().toarray()[..., :3][..., ::-1].copy())
    print(k, "mean V", a.max(axis=2).mean().round(1), "flat %.2f%%" % g)
    cv2.imwrite("/home/user/Blender-project/video/crow_resentment/work/C/full_%s_%s.jpg" % (sys.argv[2], k), sf.makeImageSnapshot().toarray()[..., :3])
    outs.append(cv2.resize(a, (540, 960)))
cv2.imwrite("/home/user/Blender-project/video/crow_resentment/work/C/prev_%s.jpg" % sys.argv[2], np.hstack(outs))
