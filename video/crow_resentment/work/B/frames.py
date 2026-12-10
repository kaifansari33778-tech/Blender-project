"""python3 work/B/frames.py out.jpg cols tw f1 f2 ... -> grid of rendered frames (full renderer: beats, grade, captions)"""
import sys, os
BUILD = "/home/user/Blender-project/video/crow_resentment/build"
sys.path.insert(0, BUILD); os.chdir(BUILD)
import render as RD
out, cols, tw = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); fr = [int(x) for x in sys.argv[4:]]
R = RD.Renderer(grey=False, nocap=False, grade=True)
RD.grid(R, fr, ["f%d" % f for f in fr], out, cols, tw=tw); print("wrote", out)
