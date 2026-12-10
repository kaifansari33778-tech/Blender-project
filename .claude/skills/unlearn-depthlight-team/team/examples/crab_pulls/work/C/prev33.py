import os as _os
_P = _os.path.abspath(__file__)
while _P != _os.path.dirname(_P) and not _os.path.isdir(_os.path.join(_P, 'agents')): _P = _os.path.dirname(_P)
PROJECT_ROOT = _P  # the installed project folder (the one holding agents/)

import sys
sys.path.insert(0, _os.path.join(PROJECT_ROOT, r"video\crab_pulls\build"))
import shots_C as S, skia, cv2
im = skia.Image.open("p33a.png")
sf = skia.Surface(1080, 1920); c = sf.getCanvas(); c.drawImage(im, 0, 0)
c.saveLayer(); S.climber_shadow(c, -620 + 1450 * .85, .62); c.restore()
sf.makeImageSnapshot().save("p33sh.png", skia.kPNG)
