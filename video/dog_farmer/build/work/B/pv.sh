#!/bin/bash
# pv.sh "7 760" "8 830" ... -> work/B/pv.jpg (half-size strip) + gates
cd /home/user/Blender-project/video/dog_farmer/build
files=()
for a in "$@"; do set -- $a; python3 shots_B.py still $@ 2>&1 | grep -v "^/home" | tail -3; for fr in "${@:2}"; do files+=("work/B/s$1_$fr.png"); done; done
python3 work/B/gate.py "${files[@]}"
python3 -c "
import cv2,numpy as np,sys
ims=[cv2.resize(cv2.imread(f),(360,640)) for f in sys.argv[1:]]
cv2.imwrite('work/B/pv.jpg',np.hstack(ims))" "${files[@]}"
