"""flatmap.py f [f ...]: rendered frame f, the largest flat region (gate.py's LAB measure) painted red -> work/B/flat_<f>.png (half size)"""
import sys, cv2
sys.path.insert(0, "work/B"); import gate
for f in map(int, sys.argv[1:]):
    im = gate.frame(f).copy(); g, m = gate.flat_gate(im)
    im[m] = (255, 0, 0)
    cv2.imwrite("work/B/flat_%d.png" % f, cv2.resize(im[..., ::-1], (540, 960), interpolation=cv2.INTER_AREA)); print(f, round(g, 2))
