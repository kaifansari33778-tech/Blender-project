"""4 s test clip at 60 fps: freeze_label on 'the rest ran' (army, frames 4080-4319), voice kept, no added sound.
usage: python clip_freeze.py"""
import os, sys, subprocess
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
import memekit as M
import samples_army as SA
ROOT = SA.ROOT; VID = os.path.join(ROOT, "video", "army", "build", "out", "army_full_v2.mp4")
OUT = os.path.join(SA.OUT, "freeze_label_test_60fps.mp4")
F0, F1, TRIG, NF = 4080, 4320, 4146, 76      # 'ran' starts at 4141; 4146 = +5 f, the robber is clear of the frame edge; ends on the cut at 4222
raw = subprocess.check_output(["ffmpeg", "-v", "error", "-ss", "%.4f" % (F0 / 60), "-i", VID, "-frames:v", str(F1 - F0),
                               "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
fr = np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080, 3)
bg = np.array(Image.open(os.path.join(SA.NOCAP, "f%d.png" % TRIG)).convert("RGB")); P = M.palette(bg)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "60", "-i", "-",
                        "-ss", str(F0 / 60), "-t", str((F1 - F0) / 60), "-i", VID, "-map", "0:v", "-map", "1:a?",
                        "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", OUT], stdin=subprocess.PIPE)
for i in range(F1 - F0):
    f = F0 + i; lf = f - TRIG
    if 0 <= lf < NF:
        img = SA.caption_on(M.render(bg, lambda c, b: M.freeze_label(c, lf, b, "YEP. THAT'S ROBBER 37.", target=(590, 760), rx=130, ry=170,
                                                                       strip_y=330, from_side=1, pal=P, n=NF)), f)
    else:
        img = fr[i]
    enc.stdin.write(np.ascontiguousarray(img).tobytes())
enc.stdin.close(); enc.wait(); print("wrote", OUT)
