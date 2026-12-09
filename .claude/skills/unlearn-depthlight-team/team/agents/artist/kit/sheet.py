"""Model sheet: tests every part of doodle.py. Run: python sheet.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skia
from doodle import *

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out"); os.makedirs(OUT_DIR, exist_ok=True)

def label(c, s, x, y, size=30): text(c, s, x, y, size, fill="#ffffff", sw=6, shadow=False)

def heads():
    s, c = new_frame(2400, 2100); c.clear(C("#7f93a8"))
    views = [("front", 0, 0), ("3/4", 35, 0), ("profile", 68, 0), ("3/4 left", -35, 0), ("up", 20, -22), ("down", -20, 22), ("back", 0, 0)]
    for i, (n, yw, pt) in enumerate(views):
        x = 180 + i * 340; c.save(); c.translate(x, 190); c.scale(.95, .95)
        draw_head(c, yaw=yw, pitch=pt, back=(n == "back"), mouth="smile"); c.restore(); label(c, n, x, 350)
    exps = [("dot", "flat", "flat"), ("happy", "up", "open"), ("wide", "up", "o"), ("angry", "angry", "grit"), ("closed", "sad", "frown"), ("half", "flat", "smirk"), ("x", "flat", "wavy")]
    for i, (e, b, m) in enumerate(exps):
        x = 180 + i * 340; c.save(); c.translate(x, 560); c.scale(.95, .95)
        draw_head(c, yaw=(i - 3) * 10, eyes=e, brows=b, mouth=m, sweat=(i == 6), blush=(i == 1), tear=(i == 4)); c.restore(); label(c, f"{e}/{m}", x, 720)
    hairs = [("fringe", "tan", None), ("bowl", "black", None), ("curls", "ginger", None), ("long", "blond", None), (None, "brown", crown), (None, "brown", chef_hat), ("fringe", "brown", flat_cap)]
    for i, (h, col, hat) in enumerate(hairs):
        x = 180 + i * 340; c.save(); c.translate(x, 990); c.scale(.95, .95)
        draw_head(c, yaw=(i % 3 - 1) * 28, hair=h, hair_col=col, hat=hat, mouth="smile"); c.restore(); label(c, str(h or hat.__name__), x, 1150)
    hats = [skullcap(), mitre, bowler, wide_hat, helmet(), None, None]
    extra = [dict(), dict(), dict(glasses=True), dict(stubble=True), dict(mouth="shout", yaw=62), dict(beard="grey", hair="bowl", hair_col="grey"), dict(mouth="open", yaw=-64, hair="fringe")]
    for i, (hat, ex) in enumerate(zip(hats, extra)):
        x = 180 + i * 340; c.save(); c.translate(x, 1470); c.scale(.95, .95)
        kw = dict(yaw=20, mouth="flat"); kw.update(ex); draw_head(c, hat=hat, **kw); c.restore()
    for i, k in enumerate(["open", "fist", "point", "thumb", "flat", "grip"]):
        x = 260 + i * 360; draw_hand(c, x, 1980, 0, k, scale=1.6); label(c, k, x, 2060)
    save(s, os.path.join(OUT_DIR, "sheet_heads.png"))

def bodies():
    s, c = new_frame(2400, 1500); c.clear(C("#7f93a8"))
    A = lambda side, e, w: arm(side, e, w)
    person(c, 260, 260, 1.0, ground=True, head=dict(mouth="smile", hat=crown, yaw=15), body=dict(build="stout", cloth="#b8323c", clothing=[open_coat("#f4efe4"), hem("#e9c65a", 22, "#b8323c"), folds, sash("#e9c65a", 300, False), mantle("#b8323c")]),
           arms=[dict(pts=A(-1, (-130, 210), (-150, 320)), hand="open"), dict(pts=A(1, (125, 230), (110, 340)), hand="fist")])
    person(c, 720, 260, 1.0, ground=True, head=dict(mouth="flat", hat=chef_hat, yaw=-25, eyes="half"), body=dict(build="wide", cloth="#f4efe4", sleeve="#f4efe4", clothing=[folds, apron("#e8e0d0"), creases, buttons(2, 110, 34)]),
           arms=[dict(pts=A(-1, (-170, 210), (-120, 310)), hand="fist"), dict(pts=A(1, (170, 180), (230, 80)), hand="point")])
    person(c, 1180, 260, 1.0, ground=True, head=dict(mouth="open", hair="fringe", hair_col="tan", yaw=30, brows="up"), body=dict(build="slim", robe=False, cloth="#5e8a5a", clothing=[creases, belt(), collar()]),
           arms=[dict(pts=A(-1, (-130, 200), (-190, 110)), hand="open"), dict(pts=A(1, (130, 230), (90, 330)), hand="thumb")])
    person(c, 1640, 260, 1.0, ground=True, back=True, head=dict(hair="bowl", hair_col="black"), body=dict(build="mid", cloth="#4d5a86", clothing=[folds, hem("#8f97c9", 18), creases]),
           arms=[dict(pts=A(-1, (-120, 230), (-125, 340)), hand="fist", bell=True), dict(pts=A(1, (120, 230), (125, 340)), hand="open", bell=True)])
    person(c, 2100, 300, 1.0, ground=True, rot=6, head=dict(mouth="shout", yaw=64, brows="angry", eyes="angry", hat=helmet()), body=dict(build="mid", robe=False, cloth="#8b6b4a", bend=.2, clothing=[creases, belt("#3d3438")]),
           arms=[dict(pts=A(1, (170, 160), (260, 120)), hand="grip"), dict(pts=A(-1, (-120, 230), (-60, 300)), hand="fist", under=True)])
    for x, n in zip((260, 720, 1180, 1640, 2100), ("stout robe", "wide", "slim tunic", "back", "profile, bent")): label(c, n, x, 880)
    save(s, os.path.join(OUT_DIR, "sheet_bodies.png"))

heads(); bodies(); print("ok")
