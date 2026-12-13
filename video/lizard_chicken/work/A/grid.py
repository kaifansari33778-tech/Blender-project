import cv2, numpy as np, sys
fs = sys.argv[2:]; t = [cv2.resize(cv2.imread('work/A/f%s.png' % f), (270, 480), interpolation=cv2.INTER_AREA) for f in fs]
for im, f in zip(t, fs): cv2.putText(im, f, (6, 20), cv2.FONT_HERSHEY_SIMPLEX, .5, (0, 255, 255), 1)
cv2.imwrite(sys.argv[1], np.hstack(t))
