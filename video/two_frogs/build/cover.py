"""two_frogs Shorts cover v4 (the approved v4 kit: drawn frogs, ray-cast pit), 1080x1920 -> video/two_frogs/cover.png and sheets/cover_small.png.
Golden sky; C1 the bullfrog big on the rim at the top, sac up, shouting DOWN; frog 2 below him in the pit, calm, smiling, face 500+ px,
overlapping C1's rim. Title low and right in yellow: NOT EVERY VOICE / COUNTS (COUNTS bigger, a red hand-drawn underline).
The bottom-left corner (the view count) is kept clear of text and faces. No people. python3 build/cover.py"""
import os, sys, math
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kit_v4 as KV
from kit_v4 import W, H, D, R
sys.path.insert(1, os.path.join(HERE, "..", "..", "..", "agents", "artist", "kit")); import doodle

OUT = os.path.join(HERE, "..", "cover.png")
SMALL = os.path.join(HERE, "..", "sheets", "cover_small.png")
SUN = 9                     # the golden hour of shot 11

def picture():
    """the v4 pit from inside, looking up at the far rim (the rim-row language of 11): C1 big on the rim, sac up, shouting down;
    frog 2 below in the shaft, calm and smiling, his face 500+ px, overlapping the wall under C1"""
    KV.set_time(SUN)
    cm = KV.cam((0, D - 3.6, -2.6), (0, D + .06, R - .3), 1300, cy=760)
    pl = KV.pit_plate(cm, SUN, sun_xy=(790, 300), clouds=((200, 190, 260, 91), (900, 150, 200, 92)), bridge=False, tag="cover")
    S = skia.Surface(W, H); c = S.getCanvas()
    pl.draw_back(c)
    KV.crowd(c, pl, [dict(kind="c5", x=40, face=KV.face_of("shout", lid=1.0, open=.7), sac=.8, k=1.0),
                     dict(kind="c6", x=1040, face=KV.face_of("shout", look=(0, -.8), open=.8), sac=.8, k=1.0),
                     dict(kind="c1", x=400, s=360, face=KV.face_of("shout", look=(.4, -.9), open=1.0, tilt=30), sac=1.25, pitch=-10, yaw=10)])
    # the pit floor he sits on: inked mud, a warm pool of the light from the opening, pebbles, his contact shadow
    fl = skia.Path(); fl.moveTo(-20, 1430)
    for x in np.linspace(-20, W + 20, 30): fl.lineTo(x, 1430 + 22 * math.sin(x * .009 + 1) - 10 * math.sin(x * .023))
    fl.lineTo(W + 20, H + 20); fl.lineTo(-20, H + 20); fl.close()
    c.drawPath(fl, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([(0, 1420), (0, H)], [skia.Color(122, 84, 66), skia.Color(58, 42, 50)])))
    c.drawPath(fl, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial((600, 1480), 520, [skia.Color(255, 190, 110, 120), skia.Color(255, 190, 110, 0)])))
    c.drawPath(fl, KV.stroke("#2a1d1f", 6))
    for i, (x, y, r) in enumerate(((170, 1560, 30), (960, 1520, 24), (330, 1820, 22), (860, 1880, 34))): KV.V5.stone(c, x, y, r, 70 + i)
    c.drawOval(skia.Rect.MakeLTRB(600 - 380, 1500 - 40, 600 + 380, 1500 + 46), KV.fill("#1c1218", 150))
    sp = KV.draw(c, 600, 1500, 460, "frog2", yaw=-14, pitch=-8, face=KV.face_of("calm_smile", look=(-.4, .5), lid=0.0, low=.08, tilt=-12, mouth="smile", open=0, corners=2.6))
    # the warm smile read at phone size: the wide mouth line curls up at both corners into cheek creases, a soft blush
    inf = sp.at(600, 1500); hr = inf["head_r"]
    mx, my = sp.info["mouth"][0] + 600, sp.info["mouth"][1] + 1500
    for sd in (-1, 1):
        x0 = mx + sd * hr * .92; y0 = my + hr * .03
        c.drawOval(skia.Rect.MakeXYWH(x0 - sd * hr * .3 - hr * .14, y0 - hr * .2, hr * .28, hr * .12), KV.fill("#ff8a7a", 110))
        p = skia.Path(); p.moveTo(x0 - sd * hr * .22, y0 + hr * .05); p.quadTo(x0, y0 + hr * .06, x0 + sd * hr * .06, y0 - hr * .14)
        c.drawPath(p, KV.stroke("#2a1d1f", 10))
    a = S.makeImageSnapshot().toarray()[..., :3].astype(np.float32) / 255.0
    return a[..., ::-1]                                   # BGR -> RGB float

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
