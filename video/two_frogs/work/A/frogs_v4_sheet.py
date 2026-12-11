"""frogs_v4_sheet.py - the v4 drawn-frog model sheet (crab-sheet finish): lookdev/frogs_v4_sheet.png 2160x1920"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, "/home/user/Blender-project/agents/artist/kit")
import frog2d as G, doodle, skia, numpy as np, cv2
W, H = 2160, 1920
OUT = "/home/user/Blender-project/video/two_frogs/lookdev/frogs_v4b_sheet.png"
TF = skia.Typeface.MakeFromFile(os.path.join(doodle.FONTS, "ariblk.ttf"))
S = skia.Surface(W, H); c = S.getCanvas(); c.clear(skia.Color(218, 202, 182))

def label(x, y, txt, size=30, col=(48, 34, 36)):
    f = skia.Font(TF, size); w = f.measureText(txt)
    c.drawString(txt, x - w / 2, y, f, skia.Paint(AntiAlias=True, Color=skia.Color(*col)))
def rule(y): c.drawRect(skia.Rect.MakeXYWH(40, y, W - 80, 4), skia.Paint(Color=skia.Color(150, 128, 110)))
def ground(x, y, rx): G.shadow(c, x, y + 4, rx, rx * .14, .22)

def head_box(x0, y0, w, h, kind, face, s, yaw=0, pitch=6, txt="", by=None, sac=0):
    """an expression close-up: the whole frog drawn big, clipped to a rounded box showing the head"""
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, y0, w, h), 26, 26)
    c.drawRRect(r, skia.Paint(AntiAlias=True, Color=skia.Color(232, 220, 204)))
    c.save(); c.clipRRect(r, doAntiAlias=True)
    b = G.SP[kind]["body"][1]
    hy = (by if by is not None else b * 2.03 + .06)
    G.draw_frog(c, x0 + w / 2, y0 + h * .5 + hy * s, s, kind, "sit", yaw=yaw, pitch=pitch, face=face, sac=sac)
    c.restore()
    c.drawRRect(r, skia.Paint(AntiAlias=True, Color=skia.Color(60, 44, 44), Style=skia.Paint.kStroke_Style, StrokeWidth=5))
    if txt: label(x0 + w / 2, y0 + h + 36, txt, 27)

# title
label(W / 2, 62, "TWO FROGS - v4b DRAWN CAST", 46)
# row A: frog 2 turnaround
ground(330, 640, 230); G.draw_frog(c, 330, 640, 330, "frog2", "sit", yaw=0, pitch=8, face="calm")
ground(930, 640, 250); G.draw_frog(c, 930, 640, 320, "frog2", "sit", yaw=38, pitch=10, face="calm_smile")
G.draw_frog(c, 1830, 500, 225, "frog2", "jump", yaw=90, pitch=4, face="determined")
ground(1760, 640, 170)
label(330, 705, "FROG 2 (hero) - front"); label(930, 705, "FROG 2 - three-quarter"); label(1790, 705, "FROG 2 - side, mid-jump")
rule(735)
# row B: frog 2 expressions
for i, (fc, tx) in enumerate((("calm_smile", "calm smile"), ("determined", "determined"), ("strained", "strained jump"), ("happy", "happy"))):
    head_box(30 + i * 530, 765, 510, 330, "frog2", fc, 330, yaw=(-12, 14, 0, 8)[i], txt="FROG 2 - " + tx)
rule(1150)
# row C: frog 1 + his faces; C1 at the right over rows C-D
ground(255, 1470, 170); G.draw_frog(c, 255, 1470, 200, "frog1", "sit", yaw=-34, pitch=8, face="calm")
label(255, 1515, "FROG 1 (gives up) - 3/4", 27)
head_box(520, 1180, 500, 290, "frog1", "tired", 300, yaw=-10, txt="FROG 1 - tired")
head_box(1050, 1180, 500, 290, "frog1", "hopeless", 300, yaw=8, pitch=12, txt="FROG 1 - hopeless")
ground(1870, 1800, 230); G.draw_frog(c, 1870, 1800, 300, "c1", "sit", yaw=-12, pitch=-6, face="shout", sac=1.4)
label(1870, 1862, "C1 BULLFROG - shouting, sac up", 27)
# row D: the crowd
crowd = (("c4", "C4 - blue dart frog", "jeer", 175, 14), ("c3", "C3 - pale glass frog", "cheer", 175, -16),
         ("c6", "C6 - orange tomato frog", "smug", 160, 10), ("c5", "C5 - brown toad", "pity", 165, -12))
for i, (k, tx, fc, s, yw) in enumerate(crowd):
    x = 170 + i * 405
    ground(x, 1840, s * .75); G.draw_frog(c, x, 1840, s, k, "sit", yaw=yw, pitch=6, face=fc)
    label(x, 1890, tx, 25)
img = S.makeImageSnapshot().toarray()[..., :3]
cv2.imwrite(OUT, img); cv2.imwrite("/tmp/claude-0/s/731341091777/scratchpad/sheet_small.jpg", cv2.resize(img, (1080, 960), interpolation=cv2.INTER_AREA))
print(OUT)
