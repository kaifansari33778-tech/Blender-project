"""python video/new_video.py <story>  -> video/<story>/ with the drawing engine, ready for narration_raw.mp3"""
import os, shutil, sys
H = os.path.dirname(os.path.abspath(__file__)); d = os.path.join(H, sys.argv[1])
if os.path.exists(d): sys.exit("already exists: " + d)
shutil.copytree(os.path.join(H, "_template"), d, ignore=shutil.ignore_patterns("__pycache__", "cache*", "out"))
print("ready:", d, "\n1 put narration_raw.mp3 there   2 python voice.py   3 edit plan.py, python plan.py   4 draw build/shots_A.py   5 python build/render.py sheet sheet.jpg")
