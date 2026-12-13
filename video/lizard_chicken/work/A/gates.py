import sys, cv2, numpy as np
sys.path.insert(0, 'build'); import shotutil as U
for f in sys.argv[1:]:
    a = cv2.imread('work/A/f%s.png' % f)[..., ::-1]
    x = a.astype(np.float32) / 255
    print(f, 'blacks', U.blacks(x), 'flat %.3f' % U.flat_gate(a), 'rows', len(U.black_rows(x)), 'red', U.red_field(x))
