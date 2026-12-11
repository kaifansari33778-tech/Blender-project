"""full-width dark rows of saved stills: python3 rows.py p_48_summer.png ... (rows whose max V < 12, at full res)"""
import sys, cv2, numpy as np
for fn in sys.argv[1:]:
    v = cv2.imread(fn).max(axis=2).max(axis=1); ys = np.nonzero(v < 12)[0]
    print(fn, len(ys), (ys.min(), ys.max()) if len(ys) else "")
