"""two_frogs Shorts cover v3 (cel look), 1080x1920 -> video/two_frogs/cover.png and sheets/cover_small.png.
Golden sky; C1 the bullfrog big on the rim at the top, sac up, shouting DOWN; frog 2 below him in the pit, calm, smiling, face 500+ px,
overlapping C1's rim. Title low and right in yellow: NOT EVERY VOICE / COUNTS (COUNTS bigger, a red hand-drawn underline).
The bottom-left corner (the view count) is kept clear of text and faces. No people. python3 build/cover.py"""
import os, sys, math
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import frogs_cast as F
from frogs_cast import W, H
import shots_A as A
import doodle

OUT = os.path.join(HERE, "..", "cover.png")
SMALL = os.path.join(HERE, "..", "sheets", "cover_small.png")
PK = 9                      # the golden-hour palette
LIP = 860
C1 = (390, 430, 560)        # head point x, y, head size
F2 = (650, 1050, 600)

def back():
    F.CEL_LIGHT[0] = (.5, -1.0)
    return F.cel_draw(lambda c: F.rim_below_cel(c, lip_y=LIP, part="back", sun=(640, 300, 62),
                                                 clouds=((210, 150, .7), (860, 110, .5), (560, 520, .42)), P=F.pal(PK)))

def front():
    """the lip over C1's feet, the pit wall behind frog 2 (roots, stones), the pit floor he sits on"""
    F.CEL_LIGHT[0] = (.5, -1.0)
    def draw(c):
        F.rim_below_cel(c, lip_y=LIP, part="front", P=F.pal(PK), seed=31)
        A.wall_fill(c, LIP + 40, seed=31, bottom=1480)
        fl = F._smooth([(-40, 1530), (300, 1500), (640, 1515), (W + 40, 1495), (W + 40, H + 40), (-40, H + 40)], True, k=.15)
        c.drawPath(fl, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(points=[(0, 1500), (0, H)], colors=[F._col("#8a7462"), F._col("#6a5a58")])))
        c.drawPath(fl, F._stroke(F.CEL_INK, 5.5))
        F.soil_marks(c, fl, 0, 1500, W, H, "#8a7462", n=110, seed=5, s=1.3)
        for i, (x, y) in enumerate(((160, 1600), (930, 1840), (520, 1880))): F.stone_cel(c, x, y, 34, 20, col="#9a8e86", seed=60 + i)
        F.pebbles(c, 250, 1700, 4, 1.4, seed=3); F.pebbles(c, 880, 1640, 4, 1.3, seed=4)
        F.root_cel(c, [(-30, 900), (60, 1080), (30, 1280), (100, 1450)], w=24, seed=3)
        F.fern_cel(c, (1120, 1460), (880, 1200), w=110, col="#3f8a34", seed=4, lw=5.5)
        F.contact(c, F2[0] + 10, 1520, 330, 42, .5)
    return F.cel_draw(draw)

def c1():
    x, y, hp = C1
    return A.frog_layer("c1", x, y, hp, "shout", (("open", 0), ("look", (.45, -.9)), ("down", .25)), vy=-16, vp=-8, head=(0, 16, 0), sac=1.25,
                        pk=PK, mouth=("shout", 1.0, 1.05))[0]

def f2():
    x, y, hp = F2
    return A.frog_layer("frog2", x, y, hp, "bright", (("look", (-.45, .85)), ("corners", .9), ("grin", .25), ("lid", .12)), vy=6, vp=10,
                        head=(0, -4, 0), pk=PK)[0]

def picture():
    return F.cel_layers([back(), c1(), front(), f2()])

def title(img):
    surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    tf = skia.Typeface.MakeFromFile(os.path.join(doodle.FONTS, "ariblk.ttf"))
    yel = skia.Color(255, 210, 26); ink = skia.Color(26, 14, 10)
    def line(txt, maxw, y, s0):
        s = s0
        while skia.Font(tf, s).measureText(txt) > maxw: s -= 2
        f = skia.Font(tf, s); w = f.measureText(txt); x = W - 46 - w
        blob = skia.TextBlob.MakeFromString(txt, f)
        c.drawTextBlob(blob, x + 9, y + 12, skia.Paint(AntiAlias=True, Color=skia.Color(10, 6, 4, 200)))
        c.drawTextBlob(blob, x, y, skia.Paint(AntiAlias=True, Color=ink, Style=skia.Paint.kStroke_Style, StrokeWidth=s * .15, StrokeJoin=skia.Paint.kRound_Join))
        c.drawTextBlob(blob, x, y, skia.Paint(AntiAlias=True, Color=yel))
        return x, w, s
    x1, w1, s1 = line("NOT EVERY VOICE", 940, 1540, 150)
    x2, w2, s2 = line("COUNTS", 900, 1540 + s1 * .2 + 180, 220)
    yb = 1540 + s1 * .2 + 180 + 34                        # the accent: a red brush underline under COUNTS
    p = skia.Path(); p.moveTo(x2 + 10, yb + 8); p.cubicTo(x2 + w2 * .35, yb - 6, x2 + w2 * .7, yb + 2, x2 + w2 - 4, yb - 10)
    c.drawPath(p, skia.Paint(AntiAlias=True, Color=ink, Style=skia.Paint.kStroke_Style, StrokeWidth=34, StrokeCap=skia.Paint.kRound_Cap))
    c.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.Color(228, 48, 42), Style=skia.Paint.kStroke_Style, StrokeWidth=20, StrokeCap=skia.Paint.kRound_Cap))
    print("title", round(x1), round(s1), round(x2), round(s2), "underline y", round(yb))
    t = surf.makeImageSnapshot().toarray().astype(np.float32) / 255.0     # BGRA premultiplied
    return img * (1 - t[..., 3:4]) + t[..., [2, 1, 0]]

if __name__ == "__main__":
    img = title(np.clip(picture(), 0, 1))
    out = (np.clip(img, 0, 1) * 255 + .5).astype(np.uint8)[..., ::-1]
    cv2.imwrite(OUT, out)
    os.makedirs(os.path.dirname(SMALL), exist_ok=True)
    cv2.imwrite(SMALL, cv2.resize(out, (270, 480), interpolation=cv2.INTER_AREA))
    print("ok", os.path.abspath(OUT), os.path.abspath(SMALL))
