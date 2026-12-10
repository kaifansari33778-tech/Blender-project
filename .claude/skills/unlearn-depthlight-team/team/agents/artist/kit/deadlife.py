"""Dead Life ("what happens after you're gone"): the modern cast, props and places for the UNLEARN motivational Short (2026-12-05).
Today: phones, office, cafe, apartment, funeral home, city. Same house look as the Musashi kit (importing musashi applies it in place: hard cel shading,
near-black bold contour, 4-finger gloves); this file adds modern hair, modern clothes, phones and the places.

YOU (the recurring young man, same in every frame):
    chestnut-brown quiff swept up and to his right, a mustard-yellow hoodie (hood rolled at the neck, white drawstrings, kangaroo pocket, ribbed hem),
    dark blue jeans, white sneakers. In the payoff he wears THE JACKET over the same hoodie: a loud hot-pink bomber with yellow lightning bolts and
    teal ribbing (opt jacket=True).
Other cast: "uncle" (big, black suit, moustache, balding), "mourner" n 0-3 (black clothes), "newbie" (the cheerful new employee), "friend" n 0-2 (cafe),
"crowd" n 0-7 (the judging crowd, dark clothes), "walker" n 0-3 (street people on phones).
    actor(c, "you", x, y, s, view="34", face=1, pose="clutch", stance="slump", expr="scared", opt=dict(jacket=False))
Frames: deadlife_samples.py."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import skia
import doodle
import musashi as MS                                                    # the look upgrades (applied in place on import)
from musashi import INKB, hexmix, cel, ground_shadow
MS.HAND_STYLE = os.environ.get("HAND_STYLE", "B")                    # Dead Life: round ball hands (user's choice, 2026-12-05); env HAND_STYLE=current|A|B still switches
from doodle import *
from places import *
import mithridates as M
from mithridates import actor, EXPR, S
import gags

doodle.HAIRCOL["chestnut"] = ("#6e4430", "#3e241e")
doodle.HAIRCOL["dark"] = ("#3a3238", "#1e181e")
doodle.HAIRCOL["auburn"] = ("#a2503a", "#62302a")

# ============================================================ colours
MUSTARD, MUSTARD_D = "#eaa52e", "#b06e1c"                               # YOU's hoodie: the one warm yellow of the film
JEANS = "#34466e"
SNEAK = "#f2efe8"
PINK, PINK_D = "#ff3f8e", "#b81e62"                                     # THE JACKET
BOLT = "#ffe23a"
TEAL = "#22c2b4"
BLACK = "#625a5c"                                                       # funeral black: a warm charcoal (the reference's black coats are mid-dark greys with lit edges, never a flat near-black)

# ============================================================ modern hair (hooks doodle.hair_path like musashi's "mane"; doodle.py untouched)
_HP = doodle.hair_path
def _quiff_front(yaw, seed):
    """YOU's quiff: short sides, the front swept UP and to his right in one big wave, one loose lock that stops above the brow"""
    sx = -yaw * .35; sl = lambda pts: [(x + sx * (1 - min(1, abs(x) / 112)), y) for x, y in pts]
    top = [(106, 20), (112, -70), (100, -112), (114, -150), (84, -146), (74, -182), (48, -160), (26, -190), (6, -158), (-20, -178), (-36, -146), (-64, -156), (-72, -124), (-100, -104), (-112, -50), (-108, 20)]
    fr = [(-100, 20), (-96, -30), (-80, -56), (-52, -70), (-24, -72), (2, -80), (30, -74), (58, -70), (82, -56), (98, -32), (100, 20)]
    return smooth(sl(top) + sl(fr), k=.07)
def _bob_front(yaw, seed):
    """a chin-length bob with a side part, framing the face (never over the eyes)"""
    sx = -yaw * .35; sl = lambda pts: [(x + sx * (1 - min(1, abs(x) / 112)), y) for x, y in pts]
    top = [(120, 96), (126, 40), (122, -30), (104, -90), (64, -124), (10, -134), (-50, -126), (-96, -96), (-120, -40), (-126, 30), (-122, 96), (-100, 104)]
    fr = [(-94, 60), (-96, 0), (-86, -40), (-60, -66), (-20, -72), (20, -60), (60, -66), (86, -44), (96, 0), (94, 60), (104, 104)]
    return smooth(sl(top) + sl(fr), k=.12)
def _comb_front(yaw, seed):
    """the uncle: bald on top with a thin combed-over band and full sides"""
    sides = union(*[smooth([(s * 82, -64), (s * 116, -36), (s * 122, 18), (s * 110, 58), (s * 94, 44), (s * 98, 0), (s * 90, -36)], k=.18) for s in (-1, 1)])
    sx = -yaw * .3; band = smooth([(-92 + sx * .4, -48), (-40 + sx, -98), (20 + sx, -104), (70 + sx * .5, -84), (60 + sx * .5, -70), (10 + sx, -86), (-40 + sx, -80), (-86 + sx * .4, -36)], k=.2)
    return union(sides, band)
def _hair_path_dl(style, yaw=0, seed=1, back=False):
    if style == "quiff":
        if back: return union(inter(oval(0, -6, 112, 108), rect(-140, -200, 140, 84)), smooth([(-100, -60), (-96, -120), (-64, -150), (-40, -176), (-10, -150), (16, -182), (40, -152), (70, -172), (84, -132), (104, -110), (100, -60)], k=.07)), []
        return MS._turn_mane(_quiff_front(yaw, seed), yaw, "short"), []
    if style == "bob":
        if back: return union(oval(0, -10, 122, 116), rect(-124, -10, 124, 104, 30)), []
        p = _bob_front(yaw, seed)
        if abs(yaw) >= 18:
            s_ = 1 if yaw > 0 else -1
            p = union(minus(p, oval(s_ * 64, 40, 86, 120)), MS._turn_mane(oval(0, -10, 1, 1), yaw, "bun"))
        return p, []
    if style == "comb":
        if back: return inter(oval(0, 0, 118, 112), rect(-140, -40, 140, 70)), []
        p = _comb_front(yaw, seed)
        return (MS._turn_mane(p, yaw, "bald_sides") if abs(yaw) >= 18 else p), []
    return _HP(style, yaw, seed, back)
doodle.hair_path = _hair_path_dl

# ============================================================ modern clothes (clothing functions: drawn inside the body, body units)
def _folds(c, i, col, k=1.0, hem=True):
    """cloth folds, the reference's way: a few long curved crease lines from the armpits and the waist, each a dark stroke with a thin light edge beside it, and a sagging hem curve"""
    X = _X(i); L = i["L"]; dk = shade_of(col, .55); lt = C(hexmix(col, "#ffffff", .22))
    sets = [[(X(150, -86), 150), (X(210, -64), 214), (X(260, -70), 268)], [(X(150, 86), 150), (X(206, 66), 210), (X(262, 76), 262)],
            [(X(300, -40), 300), (X(L * .78, -54), L * .78), (X(L - 16, -44), L - 16)], [(X(320, 46), 320), (X(L * .8, 60), L * .8), (X(L - 18, 52), L - 18)],
            [(X(230, -14), 236), (X(300, -6), 300)]]
    for pts in sets:
        ink_line(c, pts, 7 * k, dk); ink_line(c, [(x + 7, y + 2) for x, y in pts], 3.5 * k, lt)
    if hem: c.drawPath(smooth([(X(L - 40, -140), L - 40), (X(L - 26, 0), L - 22), (X(L - 40, 140), L - 40)], False), strokep(dk, 6 * k))
def _X(i):
    x, b = i["cx"], i["b"]; return lambda y, dx=0: x + dx + b(y)
def _rib(c, i, col, y0, y1):
    """a ribbed band (hoodie hem, bomber hem): a darker band, short vertical ribs, its top line"""
    c.drawRect(skia.Rect.MakeLTRB(-400, y0, 400, y1 + 30), fillp(C(col)))
    for k in range(-14, 15): x = k * 20 + i["b"](y0); c.drawLine(x, y0 + 8, x, y1 + 20, strokep(shade_of(col, .7), 3))
    c.drawPath(smooth([(-400, y0), (i["b"](y0), y0 + 4), (400, y0)], False), strokep(INKB, 5))
def _hood_rim(c, i, col):
    """the hood rolled round the neck: a thick soft collar that shows under the chin and on both shoulders"""
    X = _X(i); p = smooth([(X(56, -104), 60), (X(118, -64), 118), (X(140, 0), 140), (X(118, 64), 118), (X(56, 104), 60)], False)
    c.drawPath(p, strokep(INKB, 50)); c.drawPath(p, strokep(C(col), 38)); c.drawPath(moved(p, 0, 8), strokep(shade_of(col, .72), 12))
def _strings(c, i, col="#f6f2ea", L1=232, L2=214):
    X = _X(i)
    for s_, Ln in ((-1, L1), (1, L2)):
        x0, x1 = X(134, s_ * 20), X(Ln, s_ * 26)
        ink_line(c, [(x0, 134), (x0 + s_ * 2, (134 + Ln) / 2), (x1, Ln)], 12, INKB); ink_line(c, [(x0, 134), (x0 + s_ * 2, (134 + Ln) / 2), (x1, Ln)], 6.5, C(col))
        c.drawPath(rect(x1 - 6, Ln - 2, x1 + 6, Ln + 16, 4), fillp(C("#9a9aa8"))); c.drawPath(rect(x1 - 6, Ln - 2, x1 + 6, Ln + 16, 4), strokep(INKB, 3))
def hoodie(col=MUSTARD, strings=True, pocket=True):
    """a pullover hoodie: hood rolled at the neck (a big hood hanging on the back from behind), drawstrings, kangaroo pocket, ribbed hem; one cel shadow"""
    def f(c, i):
        L, back = i["L"], i["back"]; X = _X(i); sd = shade_of(col, .7)
        c.drawPaint(fillp(C(col)))
        _rib(c, i, hexmix(col, "#5a3010", .16), L - 40, L)
        if back:
            hood = smooth([(-92, 50), (92, 50), (112, 150), (70, 250), (0, 272), (-70, 250), (-112, 150)], k=.16)
            c.drawPath(hood, fillp(C(hexmix(col, "#ffffff", .06)))); c.drawPath(smooth([(-60, 70), (0, 200), (60, 70)], False), strokep(sd, 18)); c.drawPath(hood, strokep(INKB, 5.5))
            c.drawPath(minus(hood, moved(hood, -14, -10)), fillp(sd))
        else:
            if pocket:
                pk = smooth([(X(292, -84), 292), (X(292, 84), 292), (X(396, 112), 396), (X(396, -112), 396)], k=.08)
                c.drawPath(pk, fillp(C(hexmix(col, "#ffffff", .05)))); c.drawPath(pk, strokep(INKB, 5))
                for s_ in (-1, 1): ink_line(c, [(X(300, s_ * 84), 300), (X(386, s_ * 108), 386)], 9, sd)
            _folds(c, i, col, .9, hem=False)
            _hood_rim(c, i, hexmix(col, "#ffffff", .08))
            if strings: _strings(c, i)
        cel(c, i, 58)
    return f
def bomber(col=PINK, inner=MUSTARD, rib=TEAL, bolt=BOLT):
    """THE JACKET: a loud hot-pink bomber worn open over the mustard hoodie: yellow lightning bolts all over, teal-and-pink ribbed collar and hem"""
    def bolt_path(x, y, s_, a=0):
        p = poly([(0, -30), (14, -30), (4, -6), (16, -6), (-8, 34), (-2, 6), (-14, 6)]); m = skia.Matrix(); m.setTranslate(x, y); m.preRotate(a); m.preScale(s_, s_); p.transform(m); return p
    def f(c, i):
        L, back = i["L"], i["back"]; X = _X(i)
        c.drawPaint(fillp(C(col)))
        rnd = random.Random(7)
        for row in range(7):
            for k in range(-4, 5):
                x = k * 62 + (31 if row % 2 else 0) + rnd.uniform(-8, 8); y = 90 + row * 56 + rnd.uniform(-6, 6)
                bp = bolt_path(x + i["b"](y), y, .78, rnd.uniform(-20, 20)); c.drawPath(bp, fillp(C(bolt))); c.drawPath(bp, strokep(INKB, 3))
        _folds(c, i, col, 1.0, hem=False)
        _rib(c, i, rib, L - 42, L)
        for yy in (L - 30, L - 16): c.drawPath(smooth([(-400, yy), (i["b"](yy), yy + 3), (400, yy)], False), strokep(C(col), 5))
        if not back:
            panel = poly([(X(60, -44), 56), (X(60, 44), 56), (X(L, 50), L + 20), (X(L, -50), L + 20)])         # the open front: the hoodie underneath
            c.drawPath(panel, fillp(C(inner))); c.save(); c.clipPath(panel, doAntiAlias=True)
            pk = smooth([(X(300, -84), 300), (X(300, 84), 300), (X(400, 112), 400), (X(400, -112), 400)], k=.08); c.drawPath(pk, strokep(INKB, 5))
            c.drawPath(skia.Path(panel), strokep(shade_of(inner, .7), 26)); c.restore()
            _hood_rim(c, i, hexmix(inner, "#ffffff", .08)); _strings(c, i, L1=210, L2=196)
            for s_ in (-1, 1):                                            # the two front edges with their zip tape, a crisp shadow under each
                ed = [(X(64, s_ * 46), 64), (X(220, s_ * 48), 220), (X(L, s_ * 52), L + 16)]
                c.drawPath(poly([(X(70, s_ * 46), 70), (X(L, s_ * 52), L + 16), (X(L, s_ * 30), L + 16), (X(110, s_ * 30), 110)]), fillp(C("#1c1030", 70)))
                ink_line(c, ed, 16, INKB); ink_line(c, ed, 7, C("#d8d4e0"))
            for s_ in (-1, 1): c.drawPath(smooth([(X(58, s_ * 100), 56), (X(100, s_ * 64), 96), (X(110, s_ * 46), 70)], False), strokep(INKB, 30)), c.drawPath(smooth([(X(58, s_ * 100), 56), (X(100, s_ * 64), 96), (X(110, s_ * 46), 70)], False), strokep(C(rib), 20))
        else:
            c.drawPath(smooth([(-96, 56), (0, 80), (96, 56)], False), strokep(INKB, 32)); c.drawPath(smooth([(-96, 56), (0, 80), (96, 56)], False), strokep(C(rib), 22))
        cel(c, i, 60)
    return f
def suit(jacket=BLACK, shirt="#f4f1ea", tie_col="#141018", square="#f4f1ea", button=True):
    """a dark suit: white shirt in a V, a narrow black tie, peaked lapels, two buttons, a white pocket square"""
    def f(c, i):
        L, back = i["L"], i["back"]; X = _X(i); lt = hexmix(jacket, "#ffffff", .1)
        c.drawPaint(fillp(C(jacket)))
        if back:
            ink_line(c, [(X(300), 300), (X(L), L + 10)], 5, INKB); c.drawPath(smooth([(-80, 64), (0, 82), (80, 64)], False), strokep(C(shirt), 16)); cel(c, i, 60); return
        v = poly([(X(58, -42), 56), (X(58, 42), 56), (X(250, 0), 254)]); c.drawPath(v, fillp(C(shirt)))
        t = poly([(X(70, -10), 70), (X(70, 10), 70), (X(200, 14), 200), (X(236, 0), 236), (X(200, -14), 200)]); c.drawPath(t, fillp(C(tie_col))); c.drawPath(t, strokep(INKB, 3.5))
        c.drawPath(rect(X(66, -14), 62, X(66, 14), 84, 5), fillp(C(tie_col)))
        for s_ in (-1, 1):
            lp = poly([(X(58, s_ * 42), 56), (X(68, s_ * 96), 70), (X(118, s_ * 92), 116), (X(140, s_ * 70), 136), (X(254, s_ * 4), 254)])
            c.drawPath(lp, fillp(C(lt))); c.drawPath(lp, strokep(INKB, 5))
        _folds(c, i, jacket)
        ink_line(c, [(X(254), 254), (X(360, 4), 360), (X(L, -20), L + 10)], 6, INKB)
        if button:
            for y in (300, 368): c.drawCircle(X(y, 14), y, 8, fillp(C("#4a4450"))); c.drawCircle(X(y, 14), y, 8, strokep(INKB, 3))
        for s_ in (-1, 1): c.drawPath(rect(X(380, s_ * 70) - 34, 378, X(380, s_ * 70) + 34, 388, 3), fillp(shade_of(jacket, .5)))
        if square: sq = poly([(X(170, 58), 172), (X(170, 98), 166), (X(156, 92), 150), (X(160, 70), 158)]); c.drawPath(sq, fillp(C(square))); c.drawPath(sq, strokep(INKB, 3))
        cel(c, i, 60)
    return f
def black_dress(col=BLACK, pearls=True):
    """a mourner's plain black dress with a round neckline (and pearls)"""
    def f(c, i):
        X = _X(i); c.drawPaint(fillp(C(col)))
        if not i["back"]:
            c.drawPath(smooth([(X(60, -56), 58), (X(110, 0), 112), (X(60, 56), 58)], False), strokep(INKB, 6))
            if pearls:
                for k in range(-5, 6): y = 112 - 0.0 + abs(k) ** 1.6 * -2.2 + 8; x = X(y, k * 10); c.drawCircle(x, y, 6.5, fillp(C("#f4f1ea"))); c.drawCircle(x, y, 6.5, strokep(INKB, 2.2))
            c.drawPath(smooth([(-300, 330), (X(340), 346), (300, 330)], False), strokep(shade_of(col, .5), 14))
            _folds(c, i, col)
        cel(c, i, 55)
    return f
def tee(col="#4f8a5a", print_col=None):
    """a crew-neck t-shirt, an optional simple chest print"""
    def f(c, i):
        X = _X(i); c.drawPaint(fillp(C(col)))
        if not i["back"]:
            c.drawPath(smooth([(X(58, -50), 58), (X(104, 0), 104), (X(58, 50), 58)], False), strokep(INKB, 18)); c.drawPath(smooth([(X(58, -50), 58), (X(104, 0), 104), (X(58, 50), 58)], False), strokep(shade_of(col, .78), 9))
            if print_col:
                c.drawCircle(X(220, 10), 220, 42, fillp(C(print_col))); c.drawCircle(X(220, 10), 220, 42, strokep(INKB, 4)); c.drawCircle(X(220, 10), 220, 16, fillp(C(col)))
        cel(c, i, 58)
    return f
def shirt(col="#9cc8ec", tie_col=None, lanyard="#e84a3a", badge=True, pocket=True):
    """a button shirt (collar points, placket, buttons, breast pocket), an optional tie, a work lanyard with an ID badge"""
    def f(c, i):
        X = _X(i); c.drawPaint(fillp(C(col)))
        if not i["back"]:
            ink_line(c, [(X(100), 100), (X(L_ := i["L"]), i["L"] + 10)], 5, shade_of(col, .5))
            for y in (150, 220, 290, 360): c.drawCircle(X(y, 6), y, 6, fillp(C("#ffffff"))); c.drawCircle(X(y, 6), y, 6, strokep(INKB, 2.5))
            if pocket: c.drawPath(rect(X(180, -84) - 30, 176, X(180, -84) + 30, 236, 6), strokep(shade_of(col, .5), 4))
            if tie_col: t = poly([(X(80, -10), 80), (X(80, 10), 80), (X(230, 16), 230), (X(266, 0), 266), (X(230, -16), 230)]); c.drawPath(t, fillp(C(tie_col))); c.drawPath(t, strokep(INKB, 3.5))
            if lanyard:
                for s_ in (-1, 1): ink_line(c, [(X(64, s_ * 56), 64), (X(200, s_ * 18), 200), (X(250, s_ * 4), 252)], 9, C(lanyard))
                if badge:
                    bd = rect(X(260) - 34, 252, X(260) + 34, 336, 6); c.drawPath(bd, fillp(C("#ffffff"))); c.drawPath(bd, strokep(INKB, 4))
                    c.drawCircle(X(280), 282, 13, fillp(C("#9aa0b0"))); c.drawRect(skia.Rect.MakeLTRB(X(300) - 22, 306, X(300) + 22, 314), fillp(C("#9aa0b0")))
            for s_ in (-1, 1):
                cp = poly([(X(56, s_ * 6), 62), (X(56, s_ * 58), 54), (X(92, s_ * 44), 104)]); c.drawPath(cp, fillp(C(hexmix(col, "#ffffff", .3)))); c.drawPath(cp, strokep(INKB, 4))
        cel(c, i, 55)
    return f
def cardigan(col="#c8603c", top="#f2e6cc"):
    def f(c, i):
        X = _X(i); c.drawPaint(fillp(C(col)))
        if not i["back"]:
            panel = poly([(X(58, -50), 56), (X(58, 50), 56), (X(i["L"], 30), i["L"] + 20), (X(i["L"], -30), i["L"] + 20)]); c.drawPath(panel, fillp(C(top)))
            c.drawPath(smooth([(X(58, -44), 60), (X(96, 0), 96), (X(58, 44), 60)], False), strokep(INKB, 5))
            for s_ in (-1, 1): ink_line(c, [(X(58, s_ * 50), 56), (X(i["L"], s_ * 30), i["L"] + 16)], 7, INKB)
            for y in (200, 270, 340): c.drawCircle(X(y, -36), y, 7, fillp(C("#f4e2b0"))); c.drawCircle(X(y, -36), y, 7, strokep(INKB, 2.5))
        _rib(c, i, shade_of(col, .85) and hexmix(col, "#3a1a10", .15), i["L"] - 30, i["L"])
        cel(c, i, 58)
    return f
def denim(col="#5a7fb0", inner="#f2efe8"):
    def f(c, i):
        X = _X(i); c.drawPaint(fillp(C(col)))
        if not i["back"]:
            panel = poly([(X(58, -42), 56), (X(58, 42), 56), (X(i["L"], 36), i["L"] + 20), (X(i["L"], -36), i["L"] + 20)]); c.drawPath(panel, fillp(C(inner)))
            for s_ in (-1, 1):
                ink_line(c, [(X(58, s_ * 42), 56), (X(i["L"], s_ * 36), i["L"] + 16)], 7, INKB)
                cp = poly([(X(56, s_ * 42), 56), (X(56, s_ * 100), 60), (X(120, s_ * 60), 124)]); c.drawPath(cp, fillp(C(hexmix(col, "#ffffff", .12)))); c.drawPath(cp, strokep(INKB, 4))
                c.drawPath(rect(X(200, s_ * 80) - 34, 190, X(200, s_ * 80) + 34, 236, 4), strokep(C("#e8b050"), 3.5))
        cel(c, i, 58)
    return f

# ============================================================ held props: hold(c, hx, hy, angle, d) in body units at the hand
class _Hold:
    def __init__(self, fn, name, front=False): self.fn, self.name, self.front = fn, name, front
    def __call__(self, c, x, y, a, d): self.fn(c, x, y, a, d)
    def __repr__(self): return self.name
def phone_prop(c, x, y, s=1.0, ang=0, screen=False, col="#2b2833", glow="#9fd8ff", rec=True):
    """a smartphone, upright, centre (x, y). screen=True shows the lit screen (a little recording of YOU with the red REC dot), else the back with its lens"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    body = rect(-36, -66, 36, 66, 12); c.drawPath(body, strokep(INKB, 9)); c.drawPath(body, fillp(C(col)))
    if screen:
        sc = rect(-29, -56, 29, 56, 7); c.drawPath(sc, fillp(C(glow)))
        c.save(); c.clipPath(sc, doAntiAlias=True)
        c.drawPath(oval(0, 26, 22, 30), fillp(C(MUSTARD))); c.drawCircle(0, -6, 16, fillp(C("#ffffff"))); c.drawCircle(0, -6, 16, strokep(INKB, 2.5))
        c.drawPath(smooth([(-16, -14), (-4, -30), (14, -24), (16, -12)], k=.2), fillp(C("#6e4430")))
        if rec: c.drawCircle(-18, -44, 5, fillp(C("#ff3030")))
        c.restore()
    else:
        c.drawPath(rect(-28, -58, -2, -32, 7), fillp(C("#141218"))); c.drawCircle(-15, -45, 7, fillp(C("#4a5a7a"))); c.drawCircle(-15, -45, 3, fillp(C("#cfe4ff")))
        c.drawPath(rect(16, -58, 30, 66, 6), fillp(C("#ffffff", 26)))
    c.restore()
def phone(screen=False, dx=0, dy=-50, ang=0, s=1.0):
    return _Hold(lambda c, x, y, a, d: phone_prop(c, x + dx * d, y + dy, s, ang * d, screen), "phone(%s,%s,%s,%s,%s)" % (screen, dx, dy, ang, s))
def plate_pile(c, x, y, s=1.0):
    """a paper plate piled absurdly high: sandwiches, a drumstick, grapes, a cake slice, a sausage roll"""
    c.save(); c.translate(x, y); c.scale(s, s)
    pl = oval(0, 0, 120, 26); c.drawPath(pl, strokep(INKB, 9)); c.drawPath(pl, fillp(C("#f6f3ec"))); c.drawPath(oval(0, -2, 92, 16), strokep(C("#d8d2c6"), 4))
    def piece(p, col, sh=None):
        c.drawPath(p, strokep(INKB, 7)); c.drawPath(p, fillp(C(col)))
        if sh: c.save(); c.clipPath(p, doAntiAlias=True); c.drawPath(moved(p, -10, -8), fillp(C(sh))); c.restore(); c.drawPath(p, fillp(C(col), ) if False else skia.Paint())
    # stacked from the bottom up
    sw = lambda x0, y0, w, h, a: turned(poly([(x0 - w, y0 + h), (x0 + w, y0 + h), (x0 + w * .2, y0 - h)]), a, x0, y0)
    for (x0, y0, w, h, a, col) in ((-60, -30, 56, 26, -8, "#f2d9a0"), (40, -34, 58, 28, 10, "#f2d9a0"), (-10, -78, 60, 28, 2, "#f2d9a0"), (50, -112, 48, 24, -14, "#f2d9a0"), (-50, -116, 50, 24, 12, "#f2d9a0")):
        p = sw(x0, y0, w, h, a); c.drawPath(p, strokep(INKB, 7)); c.drawPath(p, fillp(C(col)))
        c.save(); c.clipPath(p, doAntiAlias=True); c.drawPath(moved(p, 0, h * 1.1), fillp(C("#7ab35a"))); c.drawPath(moved(p, 0, h * 1.35), fillp(C("#e86a5a"))); c.restore(); c.drawPath(p, strokep(INKB, 4))
    dr = union(oval(30, -168, 38, 30, -20), capsule(54, -186, 92, -214, 14), oval(96, -218, 12, 12), oval(98, -206, 12, 12)); c.drawPath(dr, strokep(INKB, 7)); c.drawPath(dr, fillp(C("#c9783a")))
    c.drawPath(oval(22, -160, 22, 12, -20), fillp(C("#a85a26")))
    for (gx, gy) in ((-70, -160), (-50, -170), (-60, -186), (-80, -176), (-40, -186), (-66, -202)):
        c.drawCircle(gx, gy, 13, strokep(INKB, 5)); c.drawCircle(gx, gy, 13, fillp(C("#8a4aa8"))); c.drawCircle(gx - 4, gy - 4, 4, fillp(C("#c9a0e0")))
    ck = poly([(-20, -214), (40, -236), (30, -196), (-24, -186)]); c.drawPath(ck, strokep(INKB, 7)); c.drawPath(ck, fillp(C("#f4e0c0"))); c.drawPath(poly([(-20, -214), (40, -236), (36, -226), (-20, -204)]), fillp(C("#7a3a2a")))
    c.drawPath(rect(-14, -252, 6, -232, 6), fillp(C("#e8303a"))); c.drawPath(rect(-14, -252, 6, -232, 6), strokep(INKB, 3))
    c.restore()
def plate_hold(s=1.0):
    return _Hold(lambda c, x, y, a, d: plate_pile(c, x + 40 * d, y - 30, s), "plate(%s)" % s)
def sandwich_prop(c, x, y, s=1.0, ang=0, bitten=True):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    p = poly([(-50, 26), (50, 26), (10, -34)])
    if bitten: p = minus(p, union(oval(28, -6, 16, 16), oval(14, -20, 14, 14)))
    c.drawPath(p, strokep(INKB, 8)); c.drawPath(p, fillp(C("#f2d9a0"))); c.save(); c.clipPath(p, doAntiAlias=True); c.drawRect(skia.Rect.MakeLTRB(-60, 4, 60, 12), fillp(C("#7ab35a"))); c.drawRect(skia.Rect.MakeLTRB(-60, 12, 60, 18), fillp(C("#e86a5a"))); c.restore(); c.drawPath(p, strokep(INKB, 4))
    c.restore()
def sandwich(dx=0, dy=-40, ang=-30): return _Hold(lambda c, x, y, a, d: sandwich_prop(c, x + dx * d, y + dy, 1.0, ang * d), "sandwich(%s,%s,%s)" % (dx, dy, ang))
def tissue_prop(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s); p = smooth([(-30, 20), (-36, -14), (-14, -40), (8, -30), (30, -44), (36, -6), (22, 24)], k=.2)
    c.drawPath(p, strokep(INKB, 7)); c.drawPath(p, fillp(C("#ffffff"))); ink_line(c, [(-12, -20), (2, 6)], 3, C("#c8c4d4")); c.restore()
def tissue(dx=0, dy=-50): return _Hold(lambda c, x, y, a, d: tissue_prop(c, x + dx * d, y + dy), "tissue(%s,%s)" % (dx, dy))
def mug_prop(c, x, y, s=1.0, col="#f4f1ea", text="#1 DAD", band="#e84a3a"):
    """YOU's mug: white with a red band"""
    c.save(); c.translate(x, y); c.scale(s, s)
    h_ = union(oval(46, 0, 26, 30), rect(-40, -50, 40, 50, 10)); c.drawPath(h_, strokep(INKB, 9))
    c.drawPath(oval(46, 0, 26, 30), fillp(C(col))); c.drawPath(oval(46, 0, 13, 17), fillp(C("#3a3038")))
    body = rect(-40, -50, 40, 50, 10); c.drawPath(body, fillp(C(col))); c.drawRect(skia.Rect.MakeLTRB(-40, -12, 40, 8), fillp(C(band)))
    c.drawPath(minus(body, moved(body, -16, 0)), fillp(C("#c8c4d4"))); c.drawPath(oval(0, -50, 40, 9), fillp(C("#5a3a2a"))); c.drawPath(oval(0, -50, 40, 9), strokep(INKB, 4)); c.drawPath(body, strokep(INKB, 4))
    c.restore()
def plant_prop(c, x, y, s=1.0, droop=0.0):
    """a small potted succulent / leafy plant in a terracotta pot; droop 0..1 bends the leaves down"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for k, a in enumerate((-60, -30, -8, 14, 40, 66)):
        a2 = a + droop * (70 if a > 0 else -70) * (abs(a) / 66 + .3)
        L = 90 + (k % 2) * 20; ra = math.radians(a2 - 90); ex, ey = math.cos(ra) * L, -60 + math.sin(ra) * L
        lf = smooth([(0, -50), (ex * .5 - 14, -55 + (ey + 55) * .5), (ex, ey), (ex * .5 + 14, -55 + (ey + 55) * .5)], k=.2)
        c.drawPath(lf, strokep(INKB, 7)); c.drawPath(lf, fillp(C("#5aa85a" if k % 2 else "#4a9050"))); ink_line(c, [(0, -50), (ex * .8, -55 + (ey + 55) * .8)], 3, C("#2e6a3a"))
    pot = poly([(-46, -56), (46, -56), (36, 20), (-36, 20)]); c.drawPath(pot, strokep(INKB, 8)); c.drawPath(pot, fillp(C("#d0703e"))); c.drawPath(rect(-52, -64, 52, -40, 4), fillp(C("#e0844e"))); c.drawPath(rect(-52, -64, 52, -40, 4), strokep(INKB, 5))
    c.drawPath(poly([(10, -40), (46, -40), (36, 20), (14, 20)]), fillp(C("#a8542c")))
    c.restore()

# ============================================================ YOU's portrait (the funeral photo, the desk frame)
def you_portrait(c, x, y, w, h, frame="#2a2228", mat="#f4f1ea", ribbon=True, bg="#9fc4e0", expr="smile", s=None, tilt=0):
    """a framed photo of YOU (head and shoulders, smiling), centred at (x, y), w x h outside; a black mourning ribbon on the corner"""
    c.save(); c.translate(x, y); c.rotate(tilt)
    fr = rect(-w / 2, -h / 2, w / 2, h / 2, 6); c.drawPath(fr, strokep(INKB, 10)); c.drawPath(fr, fillp(C(frame)))
    m_ = w * .08; inner = rect(-w / 2 + m_, -h / 2 + m_, w / 2 - m_, h / 2 - m_, 3); c.drawPath(inner, fillp(C(mat)))
    m2 = w * .15; ph = rect(-w / 2 + m2, -h / 2 + m2, w / 2 - m2, h / 2 - m2); c.save(); c.clipPath(ph, doAntiAlias=True)
    pw, phh = w - 2 * m2, h - 2 * m2; vgrad(c, (-pw / 2, -phh / 2, pw / 2, phh / 2), bg, hexmix(bg, "#ffffff", .5))
    sc = s or pw / 300; old = doodle.LIGHT[0]; doodle.LIGHT[0] = (-.6, -1.0)
    actor(c, "you", 0, -phh * .02, sc, view="front", face=1, expr=expr, ground=False)
    doodle.LIGHT[0] = old; c.restore(); c.drawPath(ph, strokep(INKB, 4))
    c.drawPath(fr, strokep(INKB, 6))
    if ribbon:
        rb = poly([(w / 2 - w * .34, -h / 2), (w / 2, -h / 2 + w * .34), (w / 2, -h / 2 + w * .2), (w / 2 - w * .2, -h / 2)])
        c.save(); c.clipPath(fr, doAntiAlias=True); c.drawPath(rb, fillp(C("#0e0c10"))); c.restore()
    c.drawPath(rect(-w / 2 + 10, -h / 2 + 10, -w / 2 + w * .2, h / 2 - 10, 4), fillp(C("#ffffff", 22)))
    c.restore()

# ============================================================ the cast
def _you(view, d, jacket=False):
    head = dict(hair="quiff", hair_col="chestnut", seed=3, brow_w=1.35)
    if jacket:
        return S(head, dict(build="mid", robe=False, cloth=PINK, legs=JEANS, shoe="shoe", shoes=SNEAK, clothing=[bomber()]), dict(w=62, reach=1.0, hand_scale=.9, cuff=TEAL), scale=1.0)
    return S(head, dict(build="mid", robe=False, cloth=MUSTARD, legs=JEANS, shoe="shoe", shoes=SNEAK, clothing=[hoodie()]), dict(w=60, reach=1.0, hand_scale=.9, cuff=hexmix(MUSTARD, "#5a3010", .16)), scale=1.0)
def _uncle(view, d):
    """the big uncle: balding with a comb-over, a bushy moustache, a straining black suit"""
    return S(dict(hair="bald_sides", hair_col="grey", seed=5, brow_w=1.5, moustache="silver", marks=("wrinkles_soft",)),
             dict(build="wide", robe=False, length=470, cloth=BLACK, legs="#1e1c22", shoe="shoe", shoes="#141016", clothing=[suit(tie_col=OLIVE_TIE)]), dict(w=70, reach=1.0, hand_scale=.92), scale=1.04)
OLIVE_TIE = "#6b7a3a"                                                     # the uncle's one colour in every shot (Director, Dead Life 15 s)
def _cousin(view, d):
    """the teen cousin: short black hair under a black beanie (drawn over the head by the shot), white earbuds, a black hoodie"""
    return S(dict(hair="short", hair_col="black", seed=9), dict(build="slim", robe=False, cloth="#4a4650", legs="#2a2830", shoe="shoe", shoes="#f2efe8", clothing=[hoodie("#4a4650", pocket=True)]), dict(w=54, reach=1.0, hand_scale=.9), scale=.95)
def _mourner(n=0):
    def spec(view, d):
        """mourners in black: 0 an older woman (bun, pearls), 1 a young woman (bob), 2 a man in a suit, 3 a grey-haired man in a suit"""
        n_ = n % 4
        if n_ == 0: return S(dict(hair="bun", hair_col="grey", seed=2, marks=("wrinkles_soft",)), dict(build="mid", robe=True, cloth=BLACK, shoes="#141016", clothing=[black_dress()]), dict(w=56, reach=1.0), scale=.94)
        if n_ == 1: return S(dict(hair="bob", hair_col="auburn", seed=4), dict(build="slim", robe=True, length=560, cloth="#2c2833", shoes="#141016", clothing=[black_dress("#2c2833", pearls=False)]), dict(w=54, reach=1.0), scale=.93)
        if n_ == 2: return S(dict(hair="short", hair_col="black", seed=6), dict(build="mid", robe=False, cloth=BLACK, legs="#1e1c22", shoes="#141016", clothing=[suit()]), dict(w=62, reach=1.0), scale=1.0)
        return S(dict(hair="bald_sides", hair_col="grey", seed=7, marks=("wrinkles_soft",)), dict(build="stout", robe=False, cloth="#2e2c36", legs="#1e1c22", shoes="#141016", clothing=[suit("#2e2c36", tie_col="#1a1820")]), dict(w=64, reach=1.0), scale=.98)
    return spec
def _newbie(view, d):
    """the new employee: cheerful, glasses, light-blue shirt, lanyard and badge, chinos"""
    return S(dict(hair="curls", hair_col="black", seed=8, glasses=True), dict(build="slim", robe=False, cloth="#9cc8ec", legs="#c9a878", shoe="shoe", shoes="#6a4a34", clothing=[shirt()]), dict(w=56, reach=1.0, hand_scale=.9), scale=.98)
def _friend(n=0):
    def spec(view, d):
        n_ = n % 3
        if n_ == 0: return S(dict(hair="short", hair_col="brown", seed=2, stubble=True), dict(build="stout", robe=False, cloth="#4f8a5a", legs="#3a3a48", shoes="#2a2630", clothing=[tee("#4f8a5a", "#f2c84b")]), dict(w=60, reach=1.0), scale=1.0)
        if n_ == 1: return S(dict(hair="long", hair_col="black", seed=3), dict(build="slim", robe=False, cloth="#c8603c", legs="#2a3048", shoes="#2a2630", clothing=[cardigan()]), dict(w=54, reach=1.0), scale=.95)
        return S(dict(hair="tuft", hair_col="blond", seed=5), dict(build="mid", robe=False, cloth="#5a7fb0", legs="#2a2630", shoes="#f2efe8", clothing=[denim()]), dict(w=58, reach=1.0), scale=.98)
    return spec
_CROWD = (("short", "black", "#2e3448", "#22252e"), ("bob", "brown", "#4a3048", "#26222c"), ("comb", "dark", "#3a3a3e", "#1e1e22"), ("long", "blond", "#2c4a4a", "#20262a"),
          ("curls", "brown", "#5a3a2a", "#24222a"), ("tuft", "black", "#2a3a5a", "#1e2028"), ("bun", "black", "#4a2a2a", "#26222a"), ("short", "ginger", "#3a4a34", "#22262a"))
def _crowd(n=0):
    def spec(view, d, glasses=False):
        h, hc, col, lg = _CROWD[n % len(_CROWD)]
        cl = [hoodie(col, pocket=False)] if n % 3 == 0 else [tee(col)] if n % 3 == 1 else [denim(col, "#d8d4e0")]
        return S(dict(hair=h, hair_col=hc, seed=n + 3, glasses=glasses or n in (2, 5)), dict(build=("slim", "mid", "stout")[n % 3], robe=False, cloth=col, legs=lg, shoes="#1a1820", clothing=cl), dict(w=56, reach=1.0), scale=.96 + (n % 3) * .03)
    return spec
_WALK = (("short", "black", "#6a7a8a", "#3a3a48", "suit"), ("bob", "brown", "#c9a26a", "#3a3040", "coat"), ("tuft", "ginger", "#5a6a4a", "#2a2a30", "tee"), ("long", "black", "#8a5a6a", "#2a2a3a", "coat"))
def _walker(n=0):
    def spec(view, d):
        h, hc, col, lg, k = _WALK[n % len(_WALK)]
        cl = [suit(col, tie_col="#2a2a3a")] if k == "suit" else [tee(col)] if k == "tee" else [denim(col, "#f2efe8")]
        return S(dict(hair=h, hair_col=hc, seed=n + 11), dict(build=("mid", "slim")[n % 2], robe=False, cloth=col, legs=lg, shoes="#2a2630", clothing=cl), dict(w=56, reach=1.0), scale=.96)
    return spec
CAST = {"you": _you, "uncle": _uncle, "cousin": _cousin, "newbie": _newbie, "mourner": lambda view, d, n=0: _mourner(n)(view, d), "friend": lambda view, d, n=0: _friend(n)(view, d),
        "crowd": lambda view, d, n=0, **k: _crowd(n)(view, d, **k), "walker": lambda view, d, n=0: _walker(n)(view, d)}
M.CAST.update(CAST)

# ============================================================ poses (each arm: elbow, wrist, hand from its shoulder, for a figure facing right) and faces
def _poses_dl(o):
    hb = ((-o, 84), (-o - 6, 158), "fist")
    return {
        "clutch": dict(a=((o + 4, 62), (24, 66), "fist"), b=((-o - 4, 64), (-20, 70), "fist"), rot=0, head_rot=0),          # both fists pulled in at the chest, gripping the hoodie strings
        "phone_up": dict(a=((86, 30), (128, -40), "grip"), b=hb),                                                             # filming: the phone raised beside the face
        "phone_high": dict(a=((70, -60), (90, -200), "grip"), b=hb, head_rot=-4),                                              # filming over the heads: the arm up high
        "phone_look": dict(a=((o + 10, 70), (o + 50, 40), "grip"), b=hb, head_rot=8),                                         # looking down at the phone at chest height
        "eat": dict(a=((o + 20, 64), (o + 62, 48), "cup"), b=((40, 30), (92, -60), "grip"), head_rot=-4),                     # plate at the belly in the lead hand, food to the mouth with the other
        "tissue": dict(a=((60, 40), (66, -42), "grip"), b=((-o + 10, 80), (10, 120), "open"), head_rot=6),                   # a tissue at the eyes, the other hand on the belly
        "hug_self": dict(a=((o + 6, 70), (-10, 96), "open"), b=((-o - 6, 70), (10, 100), "open"), head_rot=8),
        "spin": dict(a=((96, -20), (170, -70), "open"), b=((-80, -10), (-150, -60), "open"), rot=-6, head_rot=-8),            # arms flung out wide in the spinning chair
        "laugh_slap": dict(a=((o + 40, 70), (o + 110, 104), "open"), b=((-o, 76), (-o + 30, 140), "open"), rot=6, head_rot=-10),   # one hand slapping the table, the other on the belly
        "laugh_point": dict(a=((80, 20), (150, 20), "point"), b=((-o + 10, 70), (0, 120), "open"), rot=4, head_rot=-6),
        "laugh_back": dict(a=((o + 10, 60), (o + 50, 110), "open"), b=((-o + 10, 60), (-o + 40, 112), "open"), rot=-8, head_rot=-12),
        "hold_up": dict(a=((70, 20), (60, -66), "grip"), b=((o - 4, 84), (o + 30, 138), "grip"), head_rot=6),                # holding a hanger up at the chin; the other hand holds the hem
        "neck_rub": dict(a=((o + 10, 60), (o + 40, 100), "grip"), b=((-30, -20), (-10, -96), "open"), head_rot=8),
        "stride_swing": dict(a=((46, 92), (112, 150), "fist"), b=((-56, 88), (-112, 146), "fist"), rot=2),                     # walking tall: the near arm forward, the far one back
        "fist_pump": dict(a=((96, 10), (120, -86), "fist"), b=((-o - 10, 78), (-o - 40, 136), "fist"), rot=-2, head_rot=-4),
        "glance": dict(a=((o, 86), (o + 2, 164), "open"), b=((-o + 10, 80), (10, 118), "grip"), head_rot=0),
        "box": dict(a=((o + 10, 80), (o + 70, 100), "open"), b=((-o + 30, 80), (o - 20, 110), "open")),
    }
_P0 = M._poses
M._poses = lambda o: dict(_P0(o), **_poses_dl(o))
M.POSES = sorted(M._poses(70))
EXPR.update({
    "dread": dict(eyes="terror", brows="sad", mouth="wavy", sweat=True),                    # the reference's dread: hollow white eyes with tiny pupils, wobbling mouth
    "panic": dict(eyes="terror", brows="sad", mouth="scream", sweat=True),
    "wail": dict(eyes="closed", brows="sad", mouth="shout", tear=True),                     # crying out loud: shut eyes, big open mouth
    "smug": dict(eyes="half", brows=("angry", "flat"), mouth="smirk"),
    "scoff": dict(eyes="half", brows=("flat", "angry"), mouth="open"),
    "cocky": dict(eyes=("half", "dot"), brows=("flat", "up"), mouth="grin"),
    "chomp": dict(eyes="closed", brows="up", mouth="open"),
    "anxious": dict(eyes="up", brows="sad", mouth="wavy", sweat=True),                       # YOU in the hook: eyes up at them, brows pinched, mouth wobbling
    "hesitant": dict(eyes="left", brows=("sad", "flat"), mouth="wavy", sweat=True),
    "confident": dict(eyes="dot", brows=("flat", "up"), mouth="grin"),
    "beaming": dict(eyes="happy", brows="up", mouth="grin"),
    "stuffed": dict(eyes="happy", brows="up", mouth="o"),
    "sob": dict(eyes="closed", brows="sad", mouth="frown", tear=True),
    "judge": dict(eyes="half", brows=("angry", "flat"), mouth="frown"),
    "sneer": dict(eyes=("half", "dot"), brows=("flat", "angry"), mouth="smirk"),
    "gawk": dict(eyes="wide", brows="up", mouth="flat"),
    "howl": dict(eyes="happy", brows="up", mouth="shout", tear=True),
    "giggle": dict(eyes="happy", brows="up", mouth="open"),
})

# ============================================================ helpers: layers, rim light, grounding
def layer(draw, w=W, h=H):
    """draw into a transparent BGRA premultiplied numpy layer"""
    buf = np.zeros((h, w, 4), np.uint8); sf = skia.Surface(buf, skia.ColorType.kBGRA_8888_ColorType, skia.AlphaType.kPremul_AlphaType); draw(sf.getCanvas()); return buf
def put(c, buf, alpha=1.0):
    img = skia.Image.fromarray(buf, colorType=skia.ColorType.kBGRA_8888_ColorType, alphaType=skia.AlphaType.kPremul_AlphaType)
    c.drawImage(img, 0, 0, skia.SamplingOptions(), skia.Paint(Alphaf=alpha))
def _shift(a, dx, dy):
    out = np.zeros_like(a); dx, dy = int(round(dx)), int(round(dy)); h, w = a.shape
    ys, yd = (slice(0, h - dy), slice(dy, h)) if dy >= 0 else (slice(-dy, h), slice(0, h + dy))
    xs, xd = (slice(0, w - dx), slice(dx, w)) if dx >= 0 else (slice(-dx, w), slice(0, w + dx))
    out[yd, xd] = a[ys, xs]; return out
def rim(buf, L, d1, d2, col, a=1.0):
    """a hard rim band just inside the silhouette on the side toward the light L (vector toward the light), from d1 to d2 px in (past the ink line)"""
    A = buf[:, :, 3] > 140; lx, ly = L; n = math.hypot(lx, ly) or 1; lx, ly = lx / n, ly / n
    band = A & _shift(A, lx * d1, ly * d1) & ~_shift(A, lx * d2, ly * d2)
    dark_ = buf[:, :, :3].max(axis=2) < 60                                  # keep the ink line
    band &= ~dark_
    r, g, b = (int(col.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)); al = band.astype(np.float32)[..., None] * a
    buf[:, :, :3] = (buf[:, :, :3] * (1 - al) + np.array([b, g, r], np.float32) * al).astype(np.uint8); return buf
def outer_glow(buf, col, r=18, a=.8):
    """a soft halo of light round a figure (its alpha blurred), drawn under it"""
    import cv2
    al = cv2.GaussianBlur(buf[:, :, 3].astype(np.float32) / 255, (0, 0), r) * a; out = np.zeros_like(buf)
    rr, gg, bb = (int(col.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)); out[:, :, 3] = (al * 255).clip(0, 255)
    for ch, v in ((0, bb), (1, gg), (2, rr)): out[:, :, ch] = (al * v).clip(0, 255)
    return out
def darken(buf, k=.5, tint=(20, 16, 34)):
    al = buf[:, :, 3:4].astype(np.float32) / 255; t = np.array(tint[::-1], np.float32)
    buf[:, :, :3] = np.clip(buf[:, :, :3] * k + t * al * (1 - k), 0, 255).astype(np.uint8); return buf
def soles(buf):
    """(bottom y, [(x0, x1) per foot], centre x, width) measured on a figure layer"""
    a = buf[:, :, 3]; rows = np.where(a.max(axis=1) > 128)[0]
    if not len(rows): return None
    yb = int(rows[-1]); band = a[max(0, yb - 22):yb + 1].max(axis=0) > 128; xs = np.where(band)[0]; runs = []; st = pv = xs[0]
    for xv in xs[1:]:
        if xv > pv + 6: runs.append((int(st), int(pv))); st = xv
        pv = xv
    runs.append((int(st), int(pv))); runs = [r_ for r_ in runs if r_[1] - r_[0] > 8] or runs
    x0 = min(r_[0] for r_ in runs); x1 = max(r_[1] for r_ in runs); return yb, runs, (x0 + x1) / 2, max(60, x1 - x0)
def plant(c, buf, light_dir=-1.0, col="#1a1020", cast=(1.0, .16), a_cast=110, a_contact=220, sink=4, extra=None):
    """stand a figure layer on the floor: a hard contact shadow under each sole and an oval cast shadow away from the light, then the figure"""
    m = soles(buf)
    if m is not None:
        yb, runs, cx, w = m; y = yb - sink; L_ = w * (.9 + .9 * abs(light_dir)) * cast[0]
        c.drawPath(oval(cx - light_dir * L_ * .45, y + 4, L_ * .64, max(12, w * cast[1])), fillp(C(col, a_cast)))
        for fx0, fx1 in runs: c.drawPath(oval((fx0 + fx1) / 2, y + 3, (fx1 - fx0) / 2 + 12, max(8, w * .05)), fillp(C(col, a_contact)))
        if extra: extra(c, cx, y, w)
    put(c, buf)
    return m
def fig(who, x, y, s, **kw):
    """a cast member on its own layer (ground=False: the kit's soft disc is replaced by plant())"""
    kw.setdefault("ground", False); return layer(lambda c: actor(c, who, x, y, s, **kw))

# ============================================================ time tags ("1 HOUR LATER"): our own, a tilted strip of tape with heavy lettering
def time_tag(c, txt, x, y, s=1.0, col="#ffd23a", ink="#1d1418", rot=-4):
    """a pop-in time tag: heavy white capitals on a slightly tilted strip (yellow by default), hard dark edge and drop, a clock at the left"""
    f = gags.font(gags.F_BLACK, 64 * s); w = f.measureText(txt) + 150 * s; h = 104 * s
    c.save(); c.translate(x, y); c.rotate(rot)
    p = rect(-w / 2, -h / 2, w / 2, h / 2, 16 * s)
    c.drawPath(moved(p, 8 * s, 10 * s), fillp(C(ink))); c.drawPath(p, fillp(C(col))); c.drawPath(p, strokep(C(ink), 8 * s))
    cx = -w / 2 + 62 * s; c.drawCircle(cx, 0, 32 * s, fillp(C("#ffffff"))); c.drawCircle(cx, 0, 32 * s, strokep(C(ink), 7 * s))
    c.drawLine(cx, 0, cx, -20 * s, strokep(C(ink), 6 * s)); c.drawLine(cx, 0, cx + 14 * s, 8 * s, strokep(C(ink), 6 * s))
    gags.letter(c, txt, 46 * s, 23 * s, 64 * s, fill="#ffffff", edge=ink, ew=12 * s, fn=gags.F_BLACK)
    c.restore()

# ============================================================ places (each draws itself, sets the light, returns anchors and front(c))
def _light(v): doodle.LIGHT[0] = v
def wall_quad(c, vp, edge_x, t, b, x0, x1, fy0, fy1):
    """a quad on a side wall: the wall meets the back wall at screen x edge_x (from y t to b); x0..x1 are screen x positions along the wall,
    fy0..fy1 heights as fractions of the wall (0 = top, 1 = floor). Returns the polygon points."""
    vx, vy = vp
    def at(X, fy):
        k = (X - vx) / (edge_x - vx); top = vy + (t - vy) * k; bot = vy + (b - vy) * k; return (X, top + (bot - top) * fy)
    return [at(x0, fy0), at(x1, fy0), at(x1, fy1), at(x0, fy1)]
def lily_spray(c, x, y, s=1.0, seed=1, w=1.0):
    """a spray of white lilies and roses with dark leaves"""
    r = random.Random(seed); c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(14):
        a = math.radians(r.uniform(180, 360)); L = r.uniform(60, 150); lf = smooth([(0, 0), (math.cos(a) * L * .5 * w - 12, math.sin(a) * L * .5 - 6), (math.cos(a) * L * w, math.sin(a) * L), (math.cos(a) * L * .5 * w + 12, math.sin(a) * L * .5 + 6)], k=.2)
        c.drawPath(lf, strokep(INKB, 6)); c.drawPath(lf, fillp(C(("#3e6a44", "#2e5236")[k % 2])))
    for k in range(9):
        fx, fy = r.uniform(-110, 110) * w, r.uniform(-120, -10); rr = r.uniform(22, 32)
        if k % 3 == 0:
            ro = oval(fx, fy, rr, rr * .9); c.drawPath(ro, strokep(INKB, 6)); c.drawPath(ro, fillp(C("#f4eef0"))); c.drawPath(smooth([(fx - 10, fy), (fx, fy - 10), (fx + 10, fy), (fx, fy + 6)], k=.3), strokep(C("#c8b8c4"), 3))
        else:
            pet = union(*[turned(oval(fx, fy - rr * .7, rr * .34, rr * .78), a_, fx, fy) for a_ in range(0, 360, 60)])
            c.drawPath(pet, strokep(INKB, 6)); c.drawPath(pet, fillp(C("#fbf8f4"))); c.drawCircle(fx, fy, 6, fillp(C("#e8b84a")))
    c.restore()
def flower_stand(c, x, y, s=1.0, seed=2):
    """a tall funeral flower stand: a thin dark stand and a big round spray on top"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for dx in (-50, 50): c.drawLine(0, -380, dx, 0, strokep(INKB, 14)); c.drawLine(0, -380, dx, 0, strokep(C("#3a3036"), 7))
    c.restore(); lily_spray(c, x, y - 380 * s, s * 1.15, seed, 1.0)
def coffin(c, x0, x1, y, h=130, top=34, col="#7a4a2e", drape="#3c2a44", stand=170, split=None):
    """a closed coffin seen a little from above on a draped stand; long side toward us. (x0..x1, y) = the floor line under the stand.
    split = fraction along x0..x1 of the split-lid seam (v2: the same casket as shots 1 and 16: a brass seam across the lid, the head half a hair higher)"""
    sy = y - stand
    st = rect(x0 + 20, sy, x1 - 20, y, 6); box(c, st, drape, INKB, 7)
    for k in range(1, 6): xx = x0 + 20 + (x1 - x0 - 40) * k / 6; ink_line(c, [(xx, sy + 20), (xx + 4, y - 6)], 5, shade_of(drape, .55))
    body = poly([(x0, sy), (x1, sy), (x1 - 12, sy - h), (x0 + 12, sy - h)]); box(c, body, col, INKB, 8)
    c.drawRect(skia.Rect.MakeLTRB(x0, sy - h * .42, x1, sy - h * .3), fillp(shade_of(col, .7)))
    for xx in (x0 + (x1 - x0) * .22, x0 + (x1 - x0) * .5, x0 + (x1 - x0) * .78): c.drawPath(rect(xx - 34, sy - h * .62, xx + 34, sy - h * .5, 6), fillp(C("#d8b860"))); c.drawPath(rect(xx - 34, sy - h * .62, xx + 34, sy - h * .5, 6), strokep(INKB, 4))
    lid = poly([(x0 + 6, sy - h), (x1 - 6, sy - h), (x1 - 34, sy - h - top), (x0 + 34, sy - h - top)]); box(c, lid, hexmix(col, "#ffffff", .14), INKB, 8)
    c.drawPath(poly([(x0 + 40, sy - h - top + 6), (x1 - 40, sy - h - top + 6), (x1 - 60, sy - h - top + 14), (x0 + 60, sy - h - top + 14)]), fillp(C("#ffffff", 60)))
    if split is not None:
        sx = x0 + (x1 - x0) * split; yt, yb = sy - h - top, sy - h
        c.drawPath(poly([(sx - 8, yb + 2), (sx + 8, yb + 2), (sx + 8 - 10, yt), (sx - 8 - 10, yt)]), fillp(C(CASKET_BRASS))); c.drawPath(poly([(sx - 8, yb + 2), (sx + 8, yb + 2), (sx - 2, yt), (sx - 18, yt)]), strokep(INKB, 4))
        c.drawRect(skia.Rect.MakeLTRB(sx - 6, yb, sx + 6, yb + h * .3), fillp(C(CASKET_BRASS, 200)))                 # the seam runs down the side a little
        c.drawPath(poly([(sx + 10, yb), (sx + 34, yb), (sx + 22, yt), (sx - 2, yt)]), fillp(C("#1a0c06", 70)))          # the head half's lip shadow on the foot half
    return (x0 + x1) / 2, sy - h - top
def easel(c, x, y, s=1.0, col="#5a3a28"):
    """a wooden display easel: legs to the floor at y"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for (a, b) in (((-30, -760), (-150, 0)), ((30, -760), (150, 0)), ((0, -700), (0, 30))):
        c.drawLine(*a, *b, strokep(INKB, 24)); c.drawLine(*a, *b, strokep(C(col), 14))
    box(c, rect(-180, -330, 180, -300, 6), hexmix(col, "#ffffff", .1), INKB, 6)
    c.restore()
def funeral_room(c, view="34"):
    """the funeral home's viewing room: sage walls over a dark wood wainscot, wine carpet, a tall window with soft daylight from the right.
    view "34": seen a little off-centre (the back wall on the left, the window wall on the right); "side": the long wall square on (the food table side)."""
    _light((0.8, -0.6))
    if view == "34":
        vp, back = (420, 720), (40, 330, 650, 1010)
        R = room(c, vp=vp, back=back, wall="#8fa08e", side="#a3b2a0", floor="#6a3a44", ceiling="#e8e2d6", pattern="stripes", pat_col="#98a996", wainscot="#4e3428", floor_kind="tiles", floor2="#62343e")
        q = wall_quad(c, vp, back[2], back[1], back[3], 860, 1040, .12, .72)
        p = poly(q); c.drawPath(p, strokep(C("#3a2a24"), 40)); c.drawPath(p, strokep(C("#efe8dc"), 26))
        c.save(); c.clipPath(p, doAntiAlias=True); vgrad(c, (840, 0, 1080, 1300), "#bfe0f4", "#f4f8f4")
        tree(c, 990, 900, .7, "#7aa070", seed=3); c.restore()
        a, b_ = q[0], q[3]; mid = [((q[0][0] + q[1][0]) / 2, (q[0][1] + q[1][1]) / 2), ((q[3][0] + q[2][0]) / 2, (q[3][1] + q[2][1]) / 2)]
        c.drawLine(*mid[0], *mid[1], strokep(C("#efe8dc"), 12)); hm = [(q[0][0], (q[0][1] + q[3][1]) / 2), (q[1][0], (q[1][1] + q[2][1]) / 2)]; c.drawLine(*hm[0], *hm[1], strokep(C("#efe8dc"), 12))
        c.drawPath(p, strokep(C("#3a2a24"), 6))
        for k_ in (-1, 1):                                               # heavy curtains each side of the window
            cx_ = q[0][0] - 40 if k_ < 0 else q[1][0] + 10
            cur = smooth([(cx_ - 34, q[0][1] - 60), (cx_ + 34, q[0][1] - 64), (cx_ + 46, q[3][1] + 120), (cx_ - 30, q[3][1] + 130)], k=.1); box(c, cur, "#6a3a4a", INKB, 6)
        beam(c, [(860, 470), (1040, 400), (700, 1500), (180, 1500)], "#fff6dc", 40, 30)
        glow(c, 950, 650, 420, "#f4f8ff", 110)
        # a framed painting and two wall lamps on the back wall
        box(c, rect(110, 470, 330, 640, 4), "#c8a060", INKB, 7); vgrad(c, (128, 488, 312, 622), "#a8c4d8", "#e8dcc0"); hills(c, 590, "#7a9a6a", 18, 3, False, 70) if False else None
        c.drawPath(smooth([(128, 600), (190, 560), (250, 590), (312, 556), (312, 622), (128, 622)], k=.15), fillp(C("#7a9a6a"))); c.drawPath(rect(110, 470, 330, 640, 4), strokep(INKB, 7))
        for lx in (60, 420):
            box(c, rect(lx - 10, 520, lx + 10, 560, 3), "#c8a060", INKB, 5); c.drawPath(poly([(lx - 30, 470), (lx + 30, 470), (lx + 20, 520), (lx - 20, 520)]), fillp(C("#f8eed0"))); c.drawPath(poly([(lx - 30, 470), (lx + 30, 470), (lx + 20, 520), (lx - 20, 520)]), strokep(INKB, 5))
            glow(c, lx, 500, 120, "#ffe8b0", 120)
        vignette(c, 70, "#1a1420")
        return dict(R=R, floor=back[3])
    # "side": the long wall square on, the food table against it, the coffin far off on the left
    c.drawRect(skia.Rect.MakeWH(W, H), fillp(C("#8fa08e")))
    for x in range(-40, W + 80, 86): c.drawRect(skia.Rect.MakeLTRB(x, 0, x + 34, 1040), fillp(C("#98a996")))
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, 120), fillp(C("#e8e2d6"))); hand_line(c, -10, 120, W + 10, 120, C("#5a4a40"), 9)
    c.drawRect(skia.Rect.MakeLTRB(0, 130, W, 170), fillp(C("#efe8dc")))
    wy = 760; c.drawRect(skia.Rect.MakeLTRB(0, wy, W, 1060), fillp(C("#4e3428"))); c.drawRect(skia.Rect.MakeLTRB(0, wy - 16, W, wy + 6), fillp(C("#6a4a38")))
    for i in range(6): c.drawRect(skia.Rect.MakeLTRB(i * 190 + 20, wy + 30, i * 190 + 170, 1030), strokep(C("#3a2418"), 7))
    hand_line(c, -10, wy - 16, W + 10, wy - 16, C("#2a1a12"), 7)
    c.drawRect(skia.Rect.MakeLTRB(0, 1060, W, H), fillp(C("#6a3a44")))
    for k in range(8): y_ = 1060 + (k ** 1.5) * 40; hand_line(c, -10, y_, W + 10, y_, C("#5a2e38"), 4)
    vgrad(c, (0, 1060, W, 1140), "#3a1e28", "#6a3a44")
    hand_line(c, -10, 1060, W + 10, 1060, C("#2a1a12"), 9)
    # the tall window on the right, light falling across
    box(c, rect(760, 200, 1010, 740, 4), "#efe8dc", C("#3a2a24"), 10); vgrad(c, (782, 222, 988, 718), "#bfe0f4", "#f4f8f4"); tree(c, 900, 760, .6, "#7aa070", seed=5)
    c.drawRect(skia.Rect.MakeLTRB(760, 200, 1010, 222), fillp(C("#efe8dc"))); c.drawLine(885, 210, 885, 730, strokep(C("#efe8dc"), 12)); c.drawLine(770, 470, 1000, 470, strokep(C("#efe8dc"), 12))
    c.drawPath(rect(760, 200, 1010, 740, 4), strokep(C("#3a2a24"), 7))
    for cx_ in (720, 1040): box(c, smooth([(cx_ - 38, 170), (cx_ + 38, 170), (cx_ + 46, 1000), (cx_ - 40, 1010)], k=.1), "#6a3a4a", INKB, 6)
    beam(c, [(780, 230), (1000, 230), (640, 1600), (60, 1600)], "#fff6dc", 36, 30)
    glow(c, 880, 470, 380, "#f4f8ff", 110)
    vignette(c, 70, "#1a1420")
    return dict(floor=1060)
def office(c):
    """an open-plan office from desk height: fluorescent panels running to the vanishing point, big windows on a grey city, low partitions; grey carpet"""
    _light((-0.3, -1.0)); VX, VY = 600, 1010
    vgrad(c, (0, 0, W, VY), "#d6dade", "#c4cad0")
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, 560), fillp(C("#e4e6e8")))
    for k in range(-6, 8):                                               # ceiling grid lines toward the vanishing point
        x0 = VX + k * 260; hand_line(c, VX + (x0 - VX) * .0, VY, x0 * 2.4 - VX * 1.4, -200, C("#b8bcc2"), 4)
    for j, y_ in enumerate((40, 170, 270, 350, 410, 455, 490)):
        hand_line(c, -10, y_, W + 10, y_, C("#b8bcc2"), 4)
        if j < 6:
            yb = (40, 170, 270, 350, 410, 455, 490)[j + 1]
            for k in (-2, 0, 2):                                          # the lit panels
                f = lambda X, Y: VX + (X - VX) * (VY - Y) / (VY - 0)
                xa0 = VX + (k * 260 - 90) * (VY - y_) / VY * 1.6; xa1 = VX + (k * 260 + 90) * (VY - y_) / VY * 1.6
                xb0 = VX + (k * 260 - 90) * (VY - yb) / VY * 1.6; xb1 = VX + (k * 260 + 90) * (VY - yb) / VY * 1.6
                pn = poly([(xa0, y_ + 6), (xa1, y_ + 6), (xb1, yb - 6), (xb0, yb - 6)]); c.drawPath(pn, fillp(C("#fbfdff"))); c.drawPath(pn, strokep(C("#a8acb4"), 3))
    # the window wall at the back
    c.drawRect(skia.Rect.MakeLTRB(0, 560, W, VY), fillp(C("#8a96a6")))
    for k in range(7):
        x0 = 20 + k * 160; wr = rect(x0, 590, x0 + 140, VY - 20, 3); c.drawPath(wr, fillp(C("#b8d4ea")))
        c.save(); c.clipPath(wr, doAntiAlias=True)
        for b_ in range(3): bx = x0 + b_ * 60 - 20; c.drawRect(skia.Rect.MakeLTRB(bx, 700 + (b_ * 47 + k * 31) % 120, bx + 50, VY), fillp(C(("#8aa2bc", "#9ab0c8", "#7a92ae")[(b_ + k) % 3])))
        c.restore(); c.drawPath(wr, strokep(C("#5a6472"), 6))
    glow(c, 540, 760, 560, "#ffffff", 70)
    # the partitions (low cubicle walls) across the middle
    for (x0, x1, y0, y1, col) in ((-20, 420, 830, 1010, "#5a7896"), (680, 1100, 850, 1010, "#5a7896")):
        box(c, rect(x0, y0, x1, y1, 6), col, INKB, 7); c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y0 + 16), fillp(C("#9aa6b4")))
    # the floor: grey carpet tiles, running toward us
    c.drawRect(skia.Rect.MakeLTRB(0, VY, W, H), fillp(C("#7a7e88")))
    rows = [VY]; y = VY
    while y < H + 100: y += 18 + (y - VY) * .32; rows.append(y)
    for j in range(len(rows) - 1):
        for k in range(-30, 31):
            if (k + j) % 2: continue
            f = lambda X, Y: VX + (X - VX) * (Y - VY) / (H - VY)
            x0 = VX + k * 180; q = poly([(f(x0, rows[j]), rows[j]), (f(x0 + 180, rows[j]), rows[j]), (f(x0 + 180, rows[j + 1]), rows[j + 1]), (f(x0, rows[j + 1]), rows[j + 1])])
            c.drawPath(q, fillp(C("#727680")))
    vgrad(c, (0, VY, W, VY + 60), "#5a5e68", "#7a7e88")
    hand_line(c, -10, VY, W + 10, VY, C("#4a4e58"), 8)
    vignette(c, 50, "#1a1a24")
    return dict(floor=VY, vp=(VX, VY))
def cafe(c):
    """a cafe at night: a big window onto the city's lights, warm pendant lamps over the table, brick and wood"""
    _light((0.0, -1.0))
    c.drawRect(skia.Rect.MakeWH(W, H), fillp(C("#5a3428")))
    for row in range(40):                                                # brick wall
        y0 = row * 46; off = 60 if row % 2 else 0
        for k in range(-1, 10): x0 = k * 120 + off; r_ = rect(x0 + 4, y0 + 4, x0 + 116, y0 + 42, 4); c.drawPath(r_, fillp(C(("#7a4030", "#6e3a2c", "#84483a")[(k + row) % 3])))
    win = rect(60, 160, 1020, 980, 10); c.drawPath(win, strokep(C("#2a1a14"), 44)); c.drawPath(win, strokep(C("#4a3020"), 30))
    c.save(); c.clipPath(win, doAntiAlias=True); vgrad(c, (60, 160, 1020, 980), "#141c3e", "#2a3a6a")
    r = random.Random(4)
    for k in range(14):                                                  # the city outside: buildings with lit windows, a moon
        bx = 40 + k * 76 + r.uniform(-10, 10); bt = r.uniform(420, 720); col = ("#1e2650", "#262e5a", "#1a2046")[k % 3]
        c.drawRect(skia.Rect.MakeLTRB(bx, bt, bx + 70, 990), fillp(C(col)))
        for wy in range(int(bt) + 20, 960, 34):
            for wx in range(int(bx) + 8, int(bx) + 62, 18):
                if r.random() < .45: c.drawRect(skia.Rect.MakeLTRB(wx, wy, wx + 9, wy + 14), fillp(C("#ffd88a")))
    moon(c, 860, 290, 46, "#f6f1cf"); stars(c, 500, 30, 6, "#dfe6ff")
    for k in range(6): c.drawCircle(120 + k * 160, 900 + (k % 2) * 30, 40, fillp(C(("#ff6a6a", "#ffd86a", "#6affd0")[k % 3], 80)))
    c.restore()
    c.drawPath(rect(60, 160, 1020, 980, 10), strokep(INKB, 6))
    c.drawPath(win, strokep(C("#ffffff", 30), 4))
    # gold lettering on the glass (backwards from inside): an invented cafe name
    # the pendant lamps
    for (lx, ly) in ((260, 330), (540, 300), (820, 330)):
        c.drawLine(lx, -10, lx, ly - 60, strokep(INKB, 6))
        sh_ = poly([(lx - 70, ly), (lx + 70, ly), (lx + 30, ly - 64), (lx - 30, ly - 64)]); box(c, sh_, "#2e4a3a", INKB, 7)
        c.drawPath(oval(lx, ly, 70, 14), fillp(C("#fff2c0"))); c.drawPath(oval(lx, ly, 70, 14), strokep(INKB, 5))
        glow(c, lx, ly + 60, 380, "#ffcf7a", 170); glow(c, lx, ly + 20, 120, "#fff2c8", 160)
    c.drawRect(skia.Rect.MakeLTRB(0, 1180, W, H), fillp(C("#3a2218")))
    for k in range(8): y_ = 1180 + k ** 1.6 * 28; hand_line(c, -10, y_, W + 10, y_, C("#2a160e"), 5)
    vignette(c, 90, "#140a10")
    return dict(floor=1180)
def bedroom(c):
    """YOU's bedroom in the evening: a teal-grey wall, a warm bedside lamp at the left, a poster, a window with dusk, a wooden floor"""
    _light((-0.9, -0.5))
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, 1180), fillp(C("#4e6a72")))
    for x in range(-40, W + 80, 120): c.drawRect(skia.Rect.MakeLTRB(x, 0, x + 6, 1180), fillp(C("#46626a")))
    hand_line(c, -10, 1180, W + 10, 1180, C("#2a3a40"), 9); c.drawRect(skia.Rect.MakeLTRB(0, 1140, W, 1180), fillp(C("#e8e2d6")))
    box(c, rect(40, 180, 300, 560, 6), "#20304a", INKB, 6)                 # window, dusk
    vgrad(c, (54, 194, 286, 546), "#2a3a6e", "#e88a6a"); c.drawLine(170, 186, 170, 556, strokep(C("#e8e2d6"), 10)); c.drawPath(rect(40, 180, 300, 560, 6), strokep(C("#e8e2d6"), 10))
    for k in range(3): c.drawRect(skia.Rect.MakeLTRB(60 + k * 80, 470 - k * 40, 120 + k * 80, 548), fillp(C("#3a2a4a")))
    box(c, rect(370, 260, 520, 470, 3), "#f2c84b", INKB, 6); c.drawCircle(445, 340, 40, fillp(C("#e84a3a"))); gags.letter(c, "GO", 445, 440, 40, fill="#ffffff", ew=5, drop=False)      # a poster
    # the bed at the left edge with a crumpled duvet, a chair with clothes piled on it
    box(c, rect(-60, 1000, 300, 1240, 10), "#6a4a34", INKB, 7); box(c, smooth([(-60, 900), (140, 880), (310, 930), (320, 1070), (-60, 1080)], k=.15), "#d8d0e4", INKB, 7)
    c.drawPath(smooth([(30, 940), (120, 990), (220, 950)], False), strokep(C("#aaa0c0"), 8))
    vgrad(c, (0, 1180, W, H), "#8a5a3a", "#5a3a26")
    for k in range(1, 9): x_ = k * 135; hand_line(c, x_ - 40, 1180, x_ * 1.4 - 250, H, C("#4a2e1e"), 5)
    for y_ in (1260, 1400, 1600, 1850): hand_line(c, -10, y_, W + 10, y_, C("#4a2e1e"), 4)
    # bedside lamp
    box(c, rect(320, 1050, 420, 1190, 4), "#6a4a34", INKB, 6); box(c, poly([(320, 960), (420, 960), (440, 1040), (300, 1040)]), "#ffe8b0", INKB, 6)
    glow(c, 370, 1000, 620, "#ffc670", 190); glow(c, 370, 1000, 200, "#fff2c8", 170)
    vignette(c, 90, "#0e0a14")
    return dict(floor=1180)
def street(c, HZ=1150):
    """a city street at sunrise, from a low camera: one-point perspective down the road, the sun coming up at the far end behind the hero, long warm light"""
    _light((0.0, -1.0)); VX = 540
    vgrad(c, (0, 0, W, 700), "#4a5aa0", "#e8889a"); vgrad(c, (0, 700, W, HZ), "#e8889a", "#ffd89a")
    for (x_, y_, s_, sd) in ((180, 260, 1.2, 1), (860, 380, .9, 2), (560, 160, .7, 3)): cloud(c, x_, y_, s_, "#ffd8c8", "#e89aa8", sd)
    glow(c, VX, HZ - 120, 900, "#ffe0a0", 220); c.drawCircle(VX, HZ - 90, 130, fillp(C("#fff6d8"))); glow(c, VX, HZ - 90, 260, "#ffffff", 200)
    r = random.Random(3)
    def bld(side, x_near, x_far, t_near, col, win_col):
        # a building face along the street, from x_near (at the frame edge) to x_far (toward the VP)
        f = lambda X: (HZ - (HZ - t_near) * (X - VX) / (x_near - VX))
        p = poly([(x_near, f(x_near)), (x_far, f(x_far)), (x_far, HZ + (H - HZ) * 0 + 0), (x_near, H)])
        top = lambda X: f(X); bot = lambda X: HZ + (H - HZ) * (X - VX) / (x_near - VX)
        q = poly([(x_near, top(x_near)), (x_far, top(x_far)), (x_far, bot(x_far)), (x_near, bot(x_near))]); box(c, q, col, INKB, 7)
        for k in range(6):                                               # window columns
            X = x_far + (x_near - x_far) * ((k + .5) / 6) ** 1.6; X2 = X + (x_near - X) * .08
            for fy in (.12, .3, .48, .66):
                y0 = top(X) + (bot(X) - top(X)) * fy; y1 = top(X) + (bot(X) - top(X)) * (fy + .1)
                c.drawPath(poly([(X, y0), (X2, top(X2) + (bot(X2) - top(X2)) * fy), (X2, top(X2) + (bot(X2) - top(X2)) * (fy + .1)), (X, y1)]), fillp(C(win_col)))
    bld(-1, -60, 380, -200, "#3a3a5e", "#ffcf8a"); bld(1, W + 60, 700, -120, "#4a3a5a", "#ffcf8a")
    for (x0, x1, t, col) in ((380, 450, 820, "#5a4a6e"), (630, 700, 760, "#6a4a6a")): box(c, rect(x0, t, x1, HZ), col, INKB, 6)
    glow(c, VX, HZ - 120, 520, "#ffd28a", 160)
    # the road and pavements
    road = poly([(VX - 40, HZ), (VX + 40, HZ), (W + 600, H), (-600, H)]); c.drawPath(road, fillp(C("#4a3e52")))
    for side in (-1, 1): c.drawPath(poly([(VX + side * 40, HZ), (VX + side * 120, HZ), (VX + side * 2200, H), (VX + side * 1100, H)]), fillp(C("#8a6a7a")))
    for k in range(9):                                                   # lane dashes
        t0 = (k / 9) ** 2.2; t1 = ((k + .45) / 9) ** 2.2; y0 = HZ + (H - HZ) * t0; y1 = HZ + (H - HZ) * t1
        c.drawPath(poly([(VX - 3 - 20 * t0, y0), (VX + 3 + 20 * t0, y0), (VX + 3 + 20 * t1, y1), (VX - 3 - 20 * t1, y1)]), fillp(C("#ffe0a0")))
    for k in range(6):                                                   # the crossing near us
        y0 = HZ + (H - HZ) * .62 + k * 0; xx = -200 + k * 290
        c.drawPath(poly([(xx, 1600), (xx + 150, 1600), (xx + 170, 1680), (xx - 10, 1680)]), fillp(C("#e8d8d0", 200)))
    hand_line(c, -10, HZ, W + 10, HZ, C("#2a2030"), 6)
    beam(c, [(VX - 60, HZ - 100), (VX + 60, HZ - 100), (W + 200, H), (-200, H)], "#ffd8a0", 34, 40)
    for (lx, ly, s_) in ((150, 1520, 1.0), (930, 1520, 1.0), (330, 1260, .55), (760, 1260, .55)):            # street lamps
        c.drawLine(lx, ly, lx, ly - 900 * s_, strokep(INKB, 22 * s_)); c.drawLine(lx, ly, lx, ly - 900 * s_, strokep(C("#3a3048"), 12 * s_))
        c.drawPath(oval(lx + 40 * s_ * (1 if lx < VX else -1), ly - 900 * s_, 50 * s_, 18 * s_), fillp(C("#3a3048"))); c.drawPath(oval(lx + 40 * s_ * (1 if lx < VX else -1), ly - 900 * s_, 50 * s_, 18 * s_), strokep(INKB, 5))
    vignette(c, 60, "#1a0e20")
    return dict(horizon=HZ)

# ============================================================ Dead Life full video: SHARED MODELS (built by Artist batch A, 2026-12-05; batch B imports, does not edit)
#   cast "person" (the one YOU never talked to), "judge" (the hook judges n2 / n6 in court robes), person_extras (braid + yellow clip), wig, paperback,
#   guitar, you_room(view, time), cafe_outside, cafe_chair_view, bus_stop. Poses: guitar_a/_b/_low, read_book, card_up, gavel_up, gavel_down, wave_a/_b,
#   hug_open/hug_closed, chat_a/chat_b, reach_out.
TEAL_CARD = "#2a9a94"                                                     # the person's teal cardigan (her one colour)
CLIP_YEL = "#ffd23a"
def _person(view, d, judge=False):
    """the person YOU never talked to: black hair pulled back into a long braid (drawn by person_extras), a yellow clip, a teal cardigan over cream"""
    head = dict(hair="bob", hair_col="black", seed=12, brow_w=1.1)
    if judge:
        return S(head, dict(build="slim", robe=True, length=600, cloth="#1e1a22", shoes="#141016", clothing=[judge_robe()]), dict(w=58, reach=1.0, hand_scale=.9), scale=.95)
    return S(head, dict(build="slim", robe=False, cloth=TEAL_CARD, legs="#3a3048", shoe="shoe", shoes="#f2efe8", clothing=[cardigan(TEAL_CARD, "#f2e6cc")]), dict(w=54, reach=1.0, hand_scale=.9), scale=.95)
def judge_robe(col="#1e1a22"):
    """a court robe: black with a little white neck band (two tabs)"""
    def f(c, i):
        X = _X(i); c.drawPaint(fillp(C(col)))
        if not i["back"]:
            for s_ in (-1, 1): ink_line(c, [(X(60, s_ * 40), 58), (X(i["L"], s_ * 60), i["L"] + 20)], 6, C("#3a3440"))
            tabs = union(rect(X(60, -16) - 12, 50, X(60, -16) + 2, 110, 4), rect(X(60, 16) - 2, 50, X(60, 16) + 12, 110, 4))
            c.drawPath(tabs, fillp(C("#f4f1ea"))); c.drawPath(tabs, strokep(INKB, 3))
        _folds(c, i, col, .8)
        cel(c, i, 58)
    return f
def _judge(n=2):
    def spec(view, d):
        h, hc, col, lg = _CROWD[n % len(_CROWD)]
        return S(dict(hair=h, hair_col=hc, seed=n + 3, glasses=n in (2, 5)), dict(build=("slim", "mid", "stout")[n % 3], robe=True, length=600, cloth="#1e1a22", shoes="#141016", clothing=[judge_robe()]), dict(w=56, reach=1.0), scale=.96 + (n % 3) * .03)
    return spec
CAST.update({"person": lambda view, d, judge=False: _person(view, d, judge), "judge": lambda view, d, n=2: _judge(n)(view, d)})
M.CAST.update(CAST)

def person_extras(c, x, y, s, face=1, view="34", back=False, scale=.95):
    """the person's braid (over her far shoulder, or down her back) and the yellow clip, over a figure drawn at (x, y, s)"""
    R = 85 * s * scale
    if back:
        pts = [(x + R * .05 * k * (1 if k % 2 else -1), y + R * (.95 + k * .28)) for k in range(7)]
        clip = (x + R * .25, y - R * .2, 0)
    else:
        sx = x - face * R * .9
        pts = [(sx - face * R * .04 * k, y + R * (.45 + k * .3)) for k in range(7)]
        clip = (x - face * R * .62, y - R * .66, -face * 30)
    for k, (px, py) in enumerate(pts):                                 # the braid: plaited lobes getting smaller, a band and a tuft at the end
        r_ = R * (.2 - k * .015); lb = oval(px, py, r_ * 1.05, r_ * .8, 0)
        c.drawPath(lb, strokep(INKB, 6 * s)); c.drawPath(lb, fillp(C("#24202a"))); c.drawPath(oval(px - r_ * .25, py - r_ * .25, r_ * .45, r_ * .22), fillp(C("#4a4454")))
    ex, ey = pts[-1]; c.drawPath(rect(ex - R * .09, ey + R * .1, ex + R * .09, ey + R * .18, 3), fillp(C(CLIP_YEL)))
    tf = poly([(ex - R * .08, ey + R * .18), (ex + R * .08, ey + R * .18), (ex + R * .12, ey + R * .42), (ex - R * .12, ey + R * .42)]); c.drawPath(tf, strokep(INKB, 5 * s)); c.drawPath(tf, fillp(C("#24202a")))
    cx_, cy_, a_ = clip; cl = turned(rect(cx_ - R * .2, cy_ - R * .07, cx_ + R * .2, cy_ + R * .07, R * .05), a_, cx_, cy_)
    c.drawPath(cl, strokep(INKB, 6 * s)); c.drawPath(cl, fillp(C(CLIP_YEL))); c.drawPath(turned(rect(cx_ - R * .15, cy_ - R * .05, cx_ + R * .1, cy_ - R * .01, 2), a_, cx_, cy_), fillp(C("#fff2a8")))

def wig(c, x, y, s, scale=1.0):
    """a white curly court wig over the head circle at (x, y): a top of rolls and two side falls of curls"""
    R = 85 * s * scale; parts = [oval(x, y - R * .78, R * 1.08, R * .48)]
    for row in range(3):
        for sd in (-1, 1): parts.append(oval(x + sd * R * 1.06, y - R * .36 + row * R * .34, R * .26, R * .2))
    top = union(*parts)
    c.drawPath(top, strokep(INKB, 8 * s)); c.drawPath(top, fillp(C("#f4f1ea")))
    for k in range(5): c.drawPath(skia.Path().addArc(skia.Rect.MakeXYWH(x - R * .85 + k * R * .34, y - R * 1.05, R * .3, R * .3), 200, 220), strokep(C("#c8c2b8"), 4 * s))
    for row in range(3):
        for sd in (-1, 1): c.drawPath(skia.Path().addArc(skia.Rect.MakeXYWH(x + sd * R * 1.06 - R * .13, y - R * .44 + row * R * .34, R * .26, R * .17), 200, 220), strokep(C("#c8c2b8"), 4 * s))
def wig_clip(c, x, y, s, face=1, scale=1.0):
    """the person's yellow clip, pinned on the front of the court wig (so the judge is still her)"""
    R = 85 * s * scale; cx_, cy_ = x - face * R * .42, y - R * .98
    cl = turned(rect(cx_ - R * .22, cy_ - R * .08, cx_ + R * .22, cy_ + R * .08, R * .06), -face * 18, cx_, cy_)
    c.drawPath(cl, strokep(INKB, 6 * s)); c.drawPath(cl, fillp(C(CLIP_YEL)))
def judge_tabs(c, x, y, s, scale=1.0):
    """the white court tabs and a white collar band under the chin of a head at (x, y)"""
    R = 85 * s * scale; cy = y + R * 1.08
    band = oval(x, cy, R * .5, R * .14); c.drawPath(band, strokep(INKB, 5 * s)); c.drawPath(band, fillp(C("#f4f1ea")))
    for sd in (-1, 1):
        tb = poly([(x + sd * R * .04, cy), (x + sd * R * .24, cy), (x + sd * R * .22, cy + R * .62), (x + sd * R * .06, cy + R * .62)])
        c.drawPath(tb, strokep(INKB, 5 * s)); c.drawPath(tb, fillp(C("#f4f1ea")))

def paperback_prop(c, x, y, s=1.0, ang=0, page=0):
    """an open paperback held up (pages toward the reader, the cover toward us): page 1 = a page mid-turn"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    cv = poly([(-62, -46), (0, -40), (62, -46), (62, 44), (0, 50), (-62, 44)]); c.drawPath(cv, strokep(INKB, 7)); c.drawPath(cv, fillp(C("#e85a3a")))
    c.drawPath(poly([(-50, -30), (-10, -26), (-10, -8), (-50, -12)]), fillp(C("#f6e2b0"))); ink_line(c, [(0, -40), (0, 50)], 5, C("#a8382a"))
    if page: pg = smooth([(0, -40), (30, -70), (52, -60), (40, -10), (0, 30)], k=.2); c.drawPath(pg, strokep(INKB, 5)); c.drawPath(pg, fillp(C("#fbf6ea")))
    c.restore()
def paperback(page=0, dx=0, dy=-30, ang=0, s=1.0): return _Hold(lambda c, x, y, a, d: paperback_prop(c, x + dx * d, y + dy, s, ang * d, page), "paperback(%s)" % page)

def guitar_prop(c, x, y, s=1.0, ang=-30, dust=False):
    """an acoustic guitar: body centre (x, y), neck along ang degrees (from the body toward the head)"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    nk = rect(60, -14, 330, 14, 4); c.drawPath(nk, strokep(INKB, 8)); c.drawPath(nk, fillp(C("#6a4228")))
    for k in range(8): c.drawLine(100 + k * 28, -14, 100 + k * 28, 14, strokep(C("#c8b890"), 2.5))
    hd = poly([(326, -20), (380, -26), (386, 24), (326, 18)]); c.drawPath(hd, strokep(INKB, 7)); c.drawPath(hd, fillp(C("#4a2e1c")))
    for k in range(3):
        for sd in (-1, 1): c.drawCircle(340 + k * 16, sd * 28, 6, fillp(C("#d8d0c0"))); c.drawCircle(340 + k * 16, sd * 28, 6, strokep(INKB, 2.5))
    bd = union(oval(-70, 0, 92, 84), oval(30, 0, 72, 66)); c.drawPath(bd, strokep(INKB, 9)); c.drawPath(bd, fillp(C("#d8944a")))
    c.save(); c.clipPath(bd, doAntiAlias=True); c.drawPath(moved(bd, 0, 22), fillp(C("#b0703a"))); c.restore()
    c.drawPath(bd, strokep(C("#7a4a24"), 3)); c.drawPath(oval(10, 0, 26, 26), fillp(C("#2a1810"))); c.drawPath(oval(10, 0, 30, 30), strokep(C("#7a4a24"), 5))
    c.drawPath(rect(-104, -22, -88, 22, 3), fillp(C("#4a2e1c")))
    for k in range(-2, 4): c.drawLine(-96, k * 6, 386, k * 6 * .6, strokep(C("#f2ead8", 200), 1.6))
    if dust: c.drawPath(bd, fillp(C("#b8b0a0", 90)))
    c.restore()
def guitar(ang=-34, dx=0, dy=0, s=1.0): return _Hold(lambda c, x, y, a, d: guitar_prop(c, x + dx * d, y + dy, s, ang if d > 0 else 180 - ang), "guitar(%s)" % ang)

def guitar_case(c, x, y, s=1.0, dust=True):
    """a black guitar case leaning on the wall, a strap, dust on its top edge"""
    c.save(); c.translate(x, y); c.scale(s, s)
    cs = union(oval(0, 260, 120, 140), oval(0, 60, 90, 100), rect(-40, -300, 40, 40, 30))
    c.drawPath(cs, strokep(INKB, 9)); c.drawPath(cs, fillp(C("#2a2630"))); c.save(); c.clipPath(cs, doAntiAlias=True); c.drawPath(moved(cs, 26, 0), fillp(C("#1c1a22"))); c.restore()
    c.drawPath(smooth([(-30, -260), (-70, 0), (-60, 260)], False), strokep(C("#8a5a3a"), 10))
    if dust:
        for k in range(18): c.drawCircle(-30 + (k * 37) % 70, -296 + (k * 13) % 8, 3, fillp(C("#c8c0b0", 160)))
        c.drawPath(smooth([(-40, -300), (0, -306), (40, -300)], False), strokep(C("#c8c0b0", 150), 6))
    c.restore()

def flyer(c, x, y, s=1.0, ang=-4):
    """the OPEN MIC flyer pinned on the wall: cream paper, a microphone, the words, a red pin"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    p = rect(-100, -130, 100, 130, 4); c.drawPath(moved(p, 6, 8), fillp(C("#1a1018", 80))); c.drawPath(p, strokep(INKB, 6)); c.drawPath(p, fillp(C("#f2e6c8")))
    c.drawPath(rect(-90, -120, 90, -40, 3), fillp(C("#e85a3a")))
    gags.letter(c, "OPEN", 0, -76, 46, fill="#ffffff", edge="#2a1c22", ew=4, fn=gags.F_BLACK, drop=False)
    gags.letter(c, "MIC", 0, -16, 56, fill="#2a1c22", edge="#f2e6c8", ew=0, fn=gags.F_BLACK, drop=False)
    mc = union(oval(0, 30, 18, 22), rect(-4, 50, 4, 100, 2)); c.drawPath(mc, strokep(INKB, 4)); c.drawPath(mc, fillp(C("#3a3440")))
    c.drawCircle(0, -124, 9, fillp(C("#e8403a"))); c.drawCircle(0, -124, 9, strokep(INKB, 3))
    c.restore()

def cobweb(c, x, y, r=120, corner=1):
    """a cobweb in a top corner: threads fanning from the corner and sagging rings"""
    for k in range(6):
        a = math.radians(90 + corner * (k * 18)); c.drawLine(x, y, x + math.cos(a) * r * corner, y + math.sin(a) * r, strokep(C("#e8e4ec", 120), 2))
    for j in range(1, 4):
        pts = [(x + math.cos(math.radians(90 + corner * k * 18)) * r * j / 4 * corner, y + math.sin(math.radians(90 + corner * k * 18)) * r * j / 4) for k in range(6)]
        c.drawPath(smooth(pts, False, k=.25), strokep(C("#e8e4ec", 110), 2))

def you_room(c, view="door", time="night", flyer_at=(470, 650)):
    """YOU's room (shared model). view: 'door' (shot 17: the wall with the moon window, the flyer, the guitar case, the shopping bag; seen from the door),
    'lamp' (18: the lamp corner by the window), 'window' (the window wall close), 'wardrobe' (20), 'wide' (the room from the ceiling corner: bed, rug, wardrobe,
    mirror, window). time: 'night' (moon, cold), 'day' (dull grey daylight), 'sun' (morning sun). Returns dict(floor=y)."""
    night = time == "night"; wall = "#5a4a5e" if night else ("#c8c0b4" if time == "day" else "#e8d8b8"); floor_y = 1260
    vgrad(c, (0, 0, W, floor_y), hexmix(wall, "#000000", .1), wall)
    for x in range(-40, W + 80, 140): c.drawRect(skia.Rect.MakeLTRB(x, 0, x + 5, floor_y), fillp(C(hexmix(wall, "#000000", .12))))
    c.drawRect(skia.Rect.MakeLTRB(0, floor_y - 40, W, floor_y), fillp(C(hexmix(wall, "#ffffff", .25)))); hand_line(c, -10, floor_y, W + 10, floor_y, INKB, 8)
    vgrad(c, (0, floor_y, W, H), "#6a4a34" if not night else "#4a3430", "#3a2620" if not night else "#2a1c1e")
    for k in range(1, 10): x_ = k * 120; hand_line(c, x_ - 30, floor_y, x_ * 1.5 - 300, H, C("#2a1a14"), 5)
    def window(x0, y0, x1, y1):
        box(c, rect(x0, y0, x1, y1, 6), "#20304a", INKB, 7)
        if night: vgrad(c, (x0 + 12, y0 + 12, x1 - 12, y1 - 12), "#121a36", "#2a3a62"); moon(c, x0 + (x1 - x0) * .65, y0 + (y1 - y0) * .32, (x1 - x0) * .16, "#eef0ff"); glow(c, x0 + (x1 - x0) * .65, y0 + (y1 - y0) * .32, (x1 - x0) * .6, "#cfe0ff", 120)
        elif time == "day": vgrad(c, (x0 + 12, y0 + 12, x1 - 12, y1 - 12), "#b8c4d0", "#d8dde2")
        else: vgrad(c, (x0 + 12, y0 + 12, x1 - 12, y1 - 12), "#8ac4f0", "#ffe8b0"); glow(c, x0 + (x1 - x0) * .5, y1 - 40, (x1 - x0) * .7, "#fff2c0", 200)
        c.drawLine((x0 + x1) / 2, y0, (x0 + x1) / 2, y1, strokep(C("#e8e2d6"), 12)); c.drawLine(x0, (y0 + y1) / 2, x1, (y0 + y1) / 2, strokep(C("#e8e2d6"), 12)); c.drawPath(rect(x0, y0, x1, y1, 6), strokep(C("#e8e2d6"), 14))
        c.drawPath(rect(x0 - 20, y1, x1 + 20, y1 + 26, 4), fillp(C("#e8e2d6"))); c.drawPath(rect(x0 - 20, y1, x1 + 20, y1 + 26, 4), strokep(INKB, 5))
    if view == "door":
        window(640, 150, 1000, 560)
        flyer(c, flyer_at[0], flyer_at[1], 1.0, -4)
        cobweb(c, 0, 0, 220, 1)
    elif view in ("lamp", "window"):
        window(560, 160, 1000, 820)
        if view == "lamp":
            box(c, rect(100, 900, 360, 1260, 6), "#6a4a34", INKB, 7); box(c, poly([(150, 700), (310, 700), (350, 830), (110, 830)]), "#ffe2a0", INKB, 7)
            c.drawLine(230, 830, 230, 900, strokep(INKB, 10)); glow(c, 230, 780, 700, "#ffc670", 200); glow(c, 230, 780, 220, "#fff2c8", 190)
    elif view == "wardrobe":
        c.drawRect(skia.Rect.MakeWH(W, H), fillp(C("#3a2418")))
    elif view == "wide":
        window(620, 120, 960, 480); flyer(c, 380, 360, .8, -4)
    if night: c.drawRect(skia.Rect.MakeWH(W, H), fillp(C("#1a1a3a", 60)))
    vignette(c, 90, "#0e0a14")
    return dict(floor=floor_y)

def cafe_outside(c, part="all"):
    """the cafe from the pavement at dusk (shared model): a brick front, one big window with warm light inside (pendant lamps, a back counter),
    the pavement. part: "inside" (brick wall + the lit interior: put people between this and the front), "front" (the window frame, sill, pavement), "all".
    The glass itself (reflections, the reversed name, rain) is cafe_glass(); people inside go between "inside" and cafe_glass/"front"."""
    _light((0.6, -0.8))
    if part in ("all", "inside"):
        vgrad(c, (0, 0, W, H), "#3a3a5a", "#2a2a40")
        for row in range(44):
            y0 = row * 44; off = 60 if row % 2 else 0
            for k in range(-1, 10): x0 = k * 120 + off; c.drawPath(rect(x0 + 4, y0 + 4, x0 + 116, y0 + 40, 4), fillp(C(("#5a3a3e", "#4e3236", "#62424a")[(k + row) % 3])))
        win = rect(40, 220, 1040, 1180, 10)
        c.save(); c.clipPath(win, doAntiAlias=True); vgrad(c, (40, 220, 1040, 1180), "#c8884a", "#7a4a2a")
        for row in range(16):
            y0 = 220 + row * 46
            for k in range(10): c.drawPath(rect(40 + k * 110 + (40 if row % 2 else 0), y0 + 4, 140 + k * 110 + (40 if row % 2 else 0), y0 + 40, 4), fillp(C(("#a8643e", "#9a5a38", "#b46e44")[(k + row) % 3])))
        box(c, rect(60, 780, 1020, 1180, 0), "#6a4028", INKB, 6); c.drawRect(skia.Rect.MakeLTRB(60, 780, 1020, 810), fillp(C("#8a5a38")))      # the back counter
        for (lx, ly) in ((240, 400), (540, 380), (840, 400)):
            c.drawLine(lx, 220, lx, ly - 50, strokep(INKB, 6)); sh_ = poly([(lx - 70, ly), (lx + 70, ly), (lx + 30, ly - 60), (lx - 30, ly - 60)]); box(c, sh_, "#2e4a3a", INKB, 7)
            c.drawPath(oval(lx, ly, 70, 14), fillp(C("#fff2c0"))); glow(c, lx, ly + 80, 380, "#ffcf7a", 190)
        c.restore()
    if part in ("all", "front"):
        win = rect(40, 220, 1040, 1180, 10)
        c.drawPath(win, strokep(INKB, 40)); c.drawPath(win, strokep(C("#2e4a3a"), 26))
        c.drawPath(rect(10, 1180, 1070, 1240, 6), fillp(C("#2e4a3a"))); c.drawPath(rect(10, 1180, 1070, 1240, 6), strokep(INKB, 7))
        vgrad(c, (0, 1240, W, H), "#4a4a5e", "#2e2e3e")
        for k in range(6): hand_line(c, -10, 1300 + k * k * 22, W + 10, 1300 + k * k * 22, C("#3a3a4a"), 4)
    return dict(floor=1240, win=(40, 220, 1040, 1180))
def cafe_glass(c, x0=40, y0=220, x1=1040, y1=1180, name="CAFE", drips=True, mirror=True):
    """what lies ON the cafe's glass: reflections of the street, the gold name, rain drips (drips=False: draw them with rain_drips on their own layer).
    mirror=True: the name reads reversed (seen from INSIDE); mirror=False: it reads normally (seen from the pavement, outside)"""
    c.save(); c.clipPath(rect(x0, y0, x1, y1, 10), doAntiAlias=True)
    for k in range(4): c.drawPath(poly([(x0 + 80 + k * 260, y0), (x0 + 160 + k * 260, y0), (x0 - 40 + k * 260, y1), (x0 - 120 + k * 260, y1)]), fillp(C("#cfe0ff", 26)))
    c.save(); c.translate((x0 + x1) / 2, y0 + 90); c.scale(-1 if mirror else 1, 1); gags.letter(c, name, 0, 0, 92, fill="#e8c25a", edge="#6a4a20", ew=6, fn=gags.F_BLACK, drop=False); c.restore()
    c.restore()
    if drips: rain_drips(c, x0, y0, x1, y1)
def rain_drips(c, x0=40, y0=220, x1=1040, y1=1180, seed=7, n=14):
    """rain drips on a window (a separate layer so they can slide)"""
    c.save(); c.clipPath(rect(x0, y0, x1, y1, 10), doAntiAlias=True); r = random.Random(seed)
    for k in range(n):
        x = r.uniform(x0 + 20, x1 - 20); y = r.uniform(y0 + 60, y1 - 60); L_ = r.uniform(30, 90)
        c.drawPath(capsule(x, y, x + 2, y + L_, 5), fillp(C("#e8f0ff", 90))); c.drawCircle(x + 2, y + L_, 6, fillp(C("#ffffff", 120)))
    c.restore()
def chalkboard(c, x, y, s=1.0, lines=("OPEN MIC", "THURSDAY")):
    """an A-frame chalkboard on the pavement"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for sd in (-1, 1): c.drawLine(sd * 110, -150, sd * 140, 200, strokep(INKB, 16)); c.drawLine(sd * 110, -150, sd * 140, 200, strokep(C("#8a5a36"), 9))
    bd = rect(-120, -170, 120, 120, 8); c.drawPath(bd, strokep(INKB, 9)); c.drawPath(bd, fillp(C("#8a5a36"))); c.drawPath(rect(-104, -154, 104, 104, 4), fillp(C("#2a302c")))
    for k, t in enumerate(lines): gags.letter(c, t, 0, -80 + k * 76, 48 if k == 0 else 42, fill="#f4f1ea", edge="#2a302c", ew=0, fn=gags.F_BLACK, drop=False)
    c.drawPath(smooth([(-70, 70), (-20, 60), (30, 74), (70, 64)], False), strokep(C("#ffd23a"), 5))
    c.restore()
def lamppost(c, x, y_top, y_bot, s=1.0):
    c.drawLine(x, y_top, x, y_bot, strokep(INKB, 34 * s)); c.drawLine(x, y_top, x, y_bot, strokep(C("#2a3038"), 22 * s))
    c.drawPath(rect(x - 30 * s, y_bot - 80 * s, x + 30 * s, y_bot, 8), fillp(C("#2a3038"))); c.drawPath(rect(x - 30 * s, y_bot - 80 * s, x + 30 * s, y_bot, 8), strokep(INKB, 6))

def bus_stop(c, view="a"):
    """the bus stop on YOUR street at late afternoon (shared model). view 'a': from YOU's side (shot 22): the shelter roof across the top, the timetable,
    a glass side panel, the bench at the left, shop fronts soft behind, the low peach sun upper left. view 'b' (reverse, batch B builds its own)."""
    _light((-0.8, -0.6))
    vgrad(c, (0, 0, W, 1100), "#f2b48a", "#ffdcb0"); glow(c, 120, 260, 700, "#fff0c8", 230); c.drawCircle(120, 260, 90, fillp(C("#fff6e0")))
    for k, (x0, x1, t, col) in enumerate(((-20, 300, 420, "#b87a6a"), (300, 640, 380, "#c89a7a"), (640, 1100, 440, "#a87a8a"))):        # shop fronts across the street
        box(c, rect(x0, t, x1, 1150), col, INKB, 6); c.drawPath(rect(x0 + 30, t + 120, x1 - 30, t + 380, 6), fillp(C("#f8e4c8", 200)))
        c.drawPath(rect(x0 + 20, t + 60, x1 - 20, t + 110, 6), fillp(C(("#5a8a7a", "#d85a5a", "#5a6a9a")[k])))
    c.drawRect(skia.Rect.MakeLTRB(0, 1150, W, 1260), fillp(C("#7a6a78"))); vgrad(c, (0, 1260, W, H), "#c8a890", "#a88a78")
    for k in range(5): hand_line(c, -10, 1300 + k * k * 30, W + 10, 1300 + k * k * 30, C("#8a6e60"), 4)
    for x in (60, 1020): c.drawLine(x, 180, x, 1400, strokep(INKB, 24)); c.drawLine(x, 180, x, 1400, strokep(C("#5a6a7a"), 14))   # shelter posts
    roof = poly([(-40, 120), (1120, 120), (1120, 220), (-40, 240)]); c.drawPath(roof, fillp(C("#3a4a5a"))); c.drawPath(roof, strokep(INKB, 8))
    c.drawPath(poly([(-40, 220), (1120, 200), (1120, 216), (-40, 240)]), fillp(C("#e8a07a")))
    tt = rect(800, 280, 1000, 560, 8); c.drawPath(tt, strokep(INKB, 7)); c.drawPath(tt, fillp(C("#f4f1ea")))
    c.drawPath(rect(816, 296, 984, 350, 4), fillp(C("#3a6aa8"))); gags.letter(c, "BUS", 900, 338, 40, fill="#ffffff", edge="#3a6aa8", ew=0, fn=gags.F_BLACK, drop=False)
    for k in range(5): c.drawLine(820, 380 + k * 34, 980, 380 + k * 34, strokep(C("#8a8a9a"), 6))
    gl = rect(60, 260, 420, 1200, 4); c.drawPath(gl, fillp(C("#cfe8f0", 50))); c.drawPath(gl, strokep(C("#ffffff", 120), 4))
    bench = rect(-40, 1150, 520, 1210, 10); c.drawPath(bench, strokep(INKB, 8)); c.drawPath(bench, fillp(C("#6a7a8a")))
    for k in range(6): c.drawPath(poly([(200 + k * 150, 1260), (330 + k * 150, 1260), (60 + k * 150 + 600, H), (-80 + k * 150 + 600, H)]), fillp(C("#7a5a60", 40)))   # long shadows
    return dict(floor=1260)

# poses for batch A (and B): figure facing right; face=-1 mirrors
def _poses_full_a(o):
    return {
        "guitar_a": dict(a=((60, 70), (150, 40), "grip"), b=((-o - 10, 90), (-10, 150), "fist"), rot=0, head_rot=-8),     # holding a guitar across the body: neck hand out front, strum hand at the body
        "guitar_b": dict(a=((60, 70), (150, 40), "grip"), b=((-o - 10, 90), (0, 172), "fist"), rot=0, head_rot=-8),       # the strum hand down
        "guitar_low": dict(a=((50, 110), (110, 170), "grip"), b=((-o - 10, 96), (-6, 176), "fist"), rot=2, head_rot=6),     # lowered
        "read_book": dict(a=((o + 20, 80), (60, 30), "cup"), b=((-o - 20, 84), (30, 40), "cup"), head_rot=10),            # a paperback held up at the chest, reading
        "card_up": dict(a=((80, 30), (70, -60), "grip"), b=((-o - 20, 90), (0, 120), "open"), head_rot=0),                # a scorecard held up beside the face
        "gavel_up": dict(a=((80, -20), (60, -150), "grip"), b=((-o - 20, 90), (-o + 30, 60), "grip"), head_rot=-4),       # the gavel wound up high, the book in the other hand
        "gavel_down": dict(a=((96, 40), (150, 110), "grip"), b=((-o - 20, 90), (-o + 30, 60), "grip"), head_rot=6),
        "wave_a": dict(a=((80, -10), (110, -140), "open"), b=((-o - 6, 84), (-o + 10, 150), "open"), head_rot=-6),
        "wave_b": dict(a=((86, -10), (150, -120), "open"), b=((-o - 6, 84), (-o + 10, 150), "open"), head_rot=-6),
        "hug_open": dict(a=((86, 10), (160, -20), "open"), b=((-86, 10), (-150, -30), "open"), rot=-4, head_rot=-6),        # arms flung open for a hug
        "hug_closed": dict(a=((80, 50), (150, 60), "open"), b=((-70, 50), (60, 70), "open"), rot=6, head_rot=4),          # arms round someone in front
        "chat_a": dict(a=((o + 10, 80), (60, 70), "open"), b=((-o - 10, 90), (-o + 20, 150), "open"), head_rot=-4),
        "chat_b": dict(a=((80, 30), (130, 0), "open"), b=((-o - 10, 90), (-o + 20, 150), "open"), head_rot=6),
        "reach_out": dict(a=((80, 40), (190, 20), "open"), b=((-o - 6, 84), (-o + 10, 150), "open"), head_rot=0),
        "hands_down": dict(a=((o + 6, 84), (o + 10, 160), "open"), b=((-o - 6, 84), (-o - 10, 160), "open"), head_rot=0),
    }
_P_FA = M._poses
M._poses = lambda o: dict(_P_FA(o), **_poses_full_a(o))
M.POSES = sorted(M._poses(70))

# ============================================================ Dead Life v2 (funeral opening + wake-up): the split-lid casket, shared by shots 1, 2, 3, 4, 16
CASKET_WOOD, CASKET_WOOD_D, CASKET_BRASS = "#8a5634", "#5e3620", "#d8b860"
SATIN, SATIN_D, SATIN_L = "#f6f1ea", "#d9cfc4", "#fffdf8"
def _grain(c, path, x0, y0, x1, y1, col, n=9, vertical=False, seed=4):
    r = random.Random(seed); c.save(); c.clipPath(path, doAntiAlias=True)
    for k in range(n):
        if vertical:
            x = x0 + (x1 - x0) * (k + .5) / n + r.uniform(-8, 8); ink_line(c, [(x, y0), (x + r.uniform(-14, 14), (y0 + y1) / 2), (x + r.uniform(-10, 10), y1)], 3, C(col, 120))
        else:
            y = y0 + (y1 - y0) * (k + .5) / n + r.uniform(-6, 6); ink_line(c, [(x0, y), ((x0 + x1) / 2, y + r.uniform(-10, 10)), (x1, y + r.uniform(-6, 6))], 3, C(col, 120))
    c.restore()
def quilt(c, path, x0, y0, x1, y1, step=70, col=SATIN, line=SATIN_D, buttons=True):
    """tufted satin: a diamond grid of soft seams with a button at each crossing, a soft sheen"""
    c.drawPath(path, fillp(C(col))); c.save(); c.clipPath(path, doAntiAlias=True)
    k = -int((y1 - y0) / step) - 2
    while k * step < (x1 - x0) + (y1 - y0):
        a = x0 + k * step; c.drawLine(a, y0, a + (y1 - y0), y1, strokep(C(line), 3)); c.drawLine(a + (y1 - y0), y0, a, y1, strokep(C(line), 3)); k += 1
    if buttons:
        for i in range(int((x1 - x0) / step) + 2):
            for j in range(int((y1 - y0) / step) + 2):
                bx, by = x0 + i * step + (step / 2 if j % 2 else 0), y0 + j * step / 2 * 1.0
                c.drawCircle(bx, by, 5, fillp(C(line)))
    c.drawPath(moved(path, 0, 30), fillp(C("#ffffff", 0)))
    c.restore()
def satin_folds(c, path, x0, y0, x1, y1, seed=3, n=7):
    """the casket bed: white satin with soft folds (light ridges and grey troughs)"""
    c.drawPath(path, fillp(C(SATIN))); r = random.Random(seed); c.save(); c.clipPath(path, doAntiAlias=True)
    for k in range(n):
        x = x0 + (x1 - x0) * (k + .5) / n + r.uniform(-20, 20)
        c.drawPath(smooth([(x, y0), (x + r.uniform(-40, 40), (y0 + y1) / 2), (x + r.uniform(-30, 30), y1)], False), strokep(C(SATIN_D, 150), 14))
        c.drawPath(smooth([(x + 16, y0), (x + 16 + r.uniform(-30, 30), (y0 + y1) / 2), (x + 16, y1)], False), strokep(C(SATIN_L), 6))
    c.restore()
def handle_bar(c, x0, y0, x1, y1, w=16):
    c.drawLine(x0, y0, x1, y1, strokep(INKB, w + 8)); c.drawLine(x0, y0, x1, y1, strokep(C(CASKET_BRASS), w)); c.drawLine(x0, y0, x1, y1 - 3, strokep(C("#fff2c0", 150), w * .3))

def casket_top(c, x0=110, x1=970, rim_y=300, split_y=1250, bot=1960, lid=True, side=True, rim=42, wall=58, lid_h=190):
    """the open split-lid casket seen from above, tipped about 70 deg so its left side wall shows (side=True).
    Interior x0..x1 from rim_y; the head half is open (its lid standing up behind the head end, quilted face toward us, lid_h tall);
    the foot half is closed from split_y down (wood lid with a brass seam). Returns dict(bed=(l, t, r, b), pillow=(x, y)).
    Draw the body between casket_top and casket_foot_lid (the closed foot half goes OVER the legs)."""
    if lid:                                                                                      # the raised head lid: its satin face, a wood edge round it
        lp = poly([(x0 - 30, rim_y - lid_h), (x1 + 30, rim_y - lid_h), (x1 + 6, rim_y + 6), (x0 - 6, rim_y + 6)])
        lw = poly([(x0 - 60, rim_y - lid_h - 34), (x1 + 60, rim_y - lid_h - 34), (x1 + 30, rim_y + 10), (x0 - 30, rim_y + 10)])
        box(c, lw, CASKET_WOOD, INKB, 9); _grain(c, lw, x0 - 60, rim_y - lid_h - 34, x1 + 60, rim_y, CASKET_WOOD_D, 6)
        quilt(c, lp, x0 - 30, rim_y - lid_h, x1 + 30, rim_y, 64); c.drawPath(lp, strokep(INKB, 6))
        c.drawPath(rect(x0 - 40, rim_y - lid_h - 4, x1 + 40, rim_y - lid_h + 22, 8), fillp(C(SATIN_D)))            # the lining's ruffled hem
    if side:                                                                                     # the left side wall, foreshortened, with two brass bars
        sw = poly([(x0 - rim - 74, rim_y + 40), (x0 - rim, rim_y - 4), (x0 - rim, bot), (x0 - rim - 74, bot)])
        box(c, sw, CASKET_WOOD_D, INKB, 9); _grain(c, sw, x0 - rim - 74, rim_y, x0 - rim, bot, "#3e2414", 4, True)
        for yy in (700, 1380):
            if yy < bot - 40: handle_bar(c, x0 - rim - 50, yy, x0 - rim - 50, yy + 240, 14)
    fr = rect(x0 - rim, rim_y - 4, x1 + rim, bot + 40, 14); box(c, fr, CASKET_WOOD, INKB, 9)               # the rim (top edge of the walls)
    _grain(c, fr, x0 - rim, rim_y, x1 + rim, bot, CASKET_WOOD_D, 10, True, 6)
    c.drawPath(rect(x0 - rim + 6, rim_y + 2, x1 + rim - 6, rim_y + 12, 4), fillp(C("#c08a58")))                # lit top edge
    inner = rect(x0, rim_y + rim * .6, x1, bot + 40, 10)
    quilt(c, inner, x0, rim_y, x1, bot, 58); c.drawPath(inner, strokep(INKB, 6))                              # the inner walls, quilted
    bed = rect(x0 + wall, rim_y + rim * .6 + wall * .8, x1 - wall, bot + 40, 30)
    satin_folds(c, bed, x0 + wall, rim_y + wall, x1 - wall, bot); c.drawPath(bed, strokep(C(SATIN_D), 5))
    c.save(); c.clipPath(inner, doAntiAlias=True)                                                             # shade under the rim: the walls throw a soft shadow inward
    c.drawPath(minus(inner, moved(inner, 26, 30)), fillp(C("#5a4a3a", 70))); c.restore()
    px, py = (x0 + x1) / 2, rim_y + rim + wall + 130
    pl = smooth([(px - 300, py - 90), (px + 300, py - 100), (px + 330, py + 60), (px + 280, py + 120), (px - 290, py + 116), (px - 330, py + 40)], k=.3)
    box(c, pl, SATIN_L, C(SATIN_D), 6); c.drawPath(smooth([(px - 200, py - 40), (px, py - 70), (px + 220, py - 30)], False), strokep(C(SATIN_D), 5))
    return dict(bed=(x0 + wall, rim_y + wall, x1 - wall, bot), pillow=(px, py), split=split_y)
def casket_foot_lid(c, x0=110, x1=970, split_y=1250, bot=1960, rim=42):
    """the CLOSED foot half of the split lid, from above (drawn over the legs): wood, a moulded edge, the brass seam where the halves meet"""
    lp = rect(x0 - rim - 6, split_y, x1 + rim + 6, bot + 60, 16); box(c, lp, CASKET_WOOD, INKB, 10)
    _grain(c, lp, x0 - rim, split_y, x1 + rim, bot, CASKET_WOOD_D, 8, True, 9)
    c.drawPath(rect(x0 + 10, split_y + 40, x1 - 10, bot + 20, 12), strokep(C("#6a4026"), 8))                   # the raised panel
    c.drawPath(rect(x0 + 14, split_y + 44, x1 - 14, split_y + 58, 4), fillp(C("#b07c4e")))
    c.drawRect(skia.Rect.MakeLTRB(x0 - rim - 6, split_y - 6, x1 + rim + 6, split_y + 10), fillp(C(CASKET_BRASS))); hand_line(c, x0 - rim, split_y - 6, x1 + rim, split_y - 6, INKB, 5)
    c.drawPath(moved(rect(x0 - rim, split_y - 30, x1 + rim, split_y, 6), 0, 0), fillp(C("#2a1a10", 70)))          # its shadow up onto the satin and body
def casket_rim_below(c, y0=1000, y1=1080, wall_to=1520):
    """shot 2, from the pillow looking up: the casket's dark rim across the frame (y0..y1) and the quilted inner wall under it"""
    w = rect(-40, y1 - 4, W + 40, wall_to, 0); quilt(c, w, -40, y1, W + 40, wall_to, 66, SATIN, SATIN_D); c.drawPath(moved(w, 0, 0), strokep(INKB, 6))
    c.drawRect(skia.Rect.MakeLTRB(-40, y1, W + 40, y1 + 60), fillp(C("#2a1c14", 90)))
    r = rect(-40, y0, W + 40, y1, 10); box(c, r, CASKET_WOOD_D, INKB, 9); _grain(c, r, -40, y0, W + 40, y1, "#3a2010", 3)
    c.drawRect(skia.Rect.MakeLTRB(-40, y0 + 4, W + 40, y0 + 14), fillp(C("#b07c4e")))
def casket_foot_view(c, cx=540, rim_y=1030, half=430, bot=1960, stand=True):
    """shot 16, low from the casket's foot: the foot-end panel facing us (rim at rim_y), its brass handle, the draped stand, satin spilling over the rim"""
    body = poly([(cx - half, rim_y), (cx + half, rim_y), (cx + half - 30, rim_y + 520), (cx - half + 30, rim_y + 520)])
    if stand:
        st = rect(cx - half - 60, rim_y + 480, cx + half + 60, bot + 40, 10); box(c, st, "#4a3a54", INKB, 9)
        for k in range(1, 9): xx = cx - half - 60 + (2 * half + 120) * k / 9; ink_line(c, [(xx, rim_y + 500), (xx + 6, bot)], 6, C("#33283c"))
        c.drawRect(skia.Rect.MakeLTRB(cx - half - 60, rim_y + 480, cx + half + 60, rim_y + 520), fillp(C("#6a5a7a")))
    box(c, body, CASKET_WOOD, INKB, 10); _grain(c, body, cx - half, rim_y, cx + half, rim_y + 520, CASKET_WOOD_D, 8, True, 12)
    c.drawPath(rect(cx - half + 50, rim_y + 80, cx + half - 50, rim_y + 440, 14), strokep(C("#6a4026"), 8))
    c.drawPath(rect(cx - half + 56, rim_y + 86, cx + half - 56, rim_y + 100, 4), fillp(C("#b07c4e")))
    handle_bar(c, cx - 170, rim_y + 270, cx + 170, rim_y + 270, 18)
    for sx in (-1, 1): c.drawCircle(cx + sx * 170, rim_y + 270, 16, fillp(C(CASKET_BRASS))); c.drawCircle(cx + sx * 170, rim_y + 270, 16, strokep(INKB, 5))
    rr = rect(cx - half - 16, rim_y - 26, cx + half + 16, rim_y + 18, 10); box(c, rr, hexmix(CASKET_WOOD, "#ffffff", .1), INKB, 9)
    c.drawRect(skia.Rect.MakeLTRB(cx - half, rim_y - 22, cx + half, rim_y - 12), fillp(C("#d8a878")))
def casket_spill(c, cx=540, rim_y=1030, half=430):
    """satin spilling over the rim in front (drawn OVER the sitting body's waist)"""
    sp = smooth([(cx - half - 10, rim_y - 20), (cx - 160, rim_y - 50), (cx + 40, rim_y - 34), (cx + 220, rim_y - 56), (cx + half + 10, rim_y - 20), (cx + half - 40, rim_y + 60),
                 (cx + 180, rim_y + 110), (cx + 40, rim_y + 70), (cx - 120, rim_y + 130), (cx - half + 30, rim_y + 70)], k=.25)
    box(c, sp, SATIN, C(SATIN_D), 6)
    for xx in (cx - 220, cx - 40, cx + 150, cx + 300): c.drawPath(smooth([(xx, rim_y - 30), (xx + 14, rim_y + 30), (xx - 4, rim_y + 80)], False), strokep(C(SATIN_D), 6))
    rr = rect(cx - half - 16, rim_y - 26, cx + half + 16, rim_y + 18, 10); c.save(); c.clipPath(minus(rr, sp), doAntiAlias=True); c.restore()
def casket_lid(c, x, y, s=1.0, ang=0, face="satin", w=900, h=600):
    """the head half of the lid on its own (flying, or face-on filling the lens): face 'satin' shows the quilted underside inside a wood edge, 'wood' the top"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    out = rect(-w / 2, -h / 2, w / 2, h / 2, 40); box(c, out, CASKET_WOOD, INKB, 12); _grain(c, out, -w / 2, -h / 2, w / 2, h / 2, CASKET_WOOD_D, 12, False, 15)
    if face == "satin":
        inn = rect(-w / 2 + 50, -h / 2 + 50, w / 2 - 50, h / 2 - 50, 26); quilt(c, inn, -w / 2, -h / 2, w / 2, h / 2, 80); c.drawPath(inn, strokep(INKB, 7))
        c.drawPath(minus(inn, moved(inn, 30, 34)), fillp(C("#5a4a3a", 60)))
    else:
        c.drawPath(rect(-w / 2 + 40, -h / 2 + 40, w / 2 - 40, h / 2 - 40, 26), strokep(C("#6a4026"), 10))
        c.drawPath(rect(-w / 2 + 46, -h / 2 + 46, w / 2 - 46, -h / 2 + 62, 6), fillp(C("#b07c4e")))
        if w > 1000:                                                                   # face-on (the wipe): the raised panel, brass corners and the R.I.P. plate read 'lid'
            c.drawPath(rect(-w / 2 + 120, -h / 2 + 140, w / 2 - 120, h / 2 - 140, 30), strokep(C("#5a3420"), 16))
            c.drawPath(rect(-w / 2 + 128, -h / 2 + 148, w / 2 - 128, -h / 2 + 168, 8), fillp(C("#b07c4e")))
            for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
                cx_, cy_ = sx * (w / 2 - 150), sy * (h / 2 - 170); cp = poly([(cx_, cy_), (cx_ - sx * 90, cy_), (cx_, cy_ - sy * 90)]); box(c, cp, CASKET_BRASS, INKB, 6)
            pl = rect(-200, -90, 200, 90, 18); box(c, pl, CASKET_BRASS, INKB, 9); c.drawPath(rect(-180, -72, 180, -60, 6), fillp(C("#f4e2a0")))
            f = skia.Font(skia.Typeface("Georgia", skia.FontStyle.Bold()), 96); tw = f.measureText("R.I.P.")
            c.drawString("R.I.P.", -tw / 2, 34, f, fillp(C("#5a4010")))
    c.drawPath(rect(-w / 2 + 6, -h / 2 + 6, w / 2 - 6, -h / 2 + 20, 10), fillp(C("#c08a58")))
    c.restore()
def lily(c, x, y, s=1.0, ang=-40, stem=260, bloom=True):
    """one white lily: a green stem from (x, y) along ang (degrees, toward the bloom), a six-petal bloom with gold stamens, two leaves"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    ink_line(c, [(-40, 4), (stem * .5, -6), (stem, 0)], 12, C("#4a7a44"))
    for lx, sg in ((stem * .35, -1), (stem * .55, 1)):
        lf = smooth([(lx, 0), (lx + 40, sg * 34), (lx + 90, sg * 30), (lx + 50, sg * 8)], k=.25); c.drawPath(lf, strokep(INKB, 5)); c.drawPath(lf, fillp(C("#3e6a44")))
    if bloom:
        bx = stem + 40
        for a_ in range(0, 360, 60):
            p = turned(oval(bx + 46, 0, 50, 20), a_, bx, 0); c.drawPath(p, strokep(INKB, 6)); c.drawPath(p, fillp(C("#fbf8f4")))
            c.drawPath(turned(oval(bx + 40, 0, 30, 5), a_, bx, 0), fillp(C("#e8dcd0")))
        c.drawCircle(bx, 0, 20, fillp(C("#f2e6a0")))
        for a_ in range(0, 360, 72): sx, sy = bx + 30 * math.cos(math.radians(a_)), 30 * math.sin(math.radians(a_)); c.drawLine(bx, 0, sx, sy, strokep(C("#7a8a3a"), 3)); c.drawCircle(sx, sy, 7, fillp(C("#d8802a")))
    c.restore()
def petal(c, x, y, s=1.0, ang=0):
    """one loose white lily petal"""
    p = turned(oval(x, y, 44 * s, 16 * s), ang, x, y); c.drawPath(p, strokep(INKB, 5)); c.drawPath(p, fillp(C("#fbf8f4"))); c.drawPath(turned(oval(x - 6 * s, y, 26 * s, 4 * s), ang, x, y), fillp(C("#e8dcd0")))
def jacket_folded(c, x, y, s=1.0, ang=0, tag=True):
    """THE JACKET folded flat (top-down): a pink square stack with yellow bolts, the teal-and-pink ribbed collar at the top, a white price tag dangling on a string"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    body = rect(-130, -150, 130, 150, 18); c.drawPath(moved(body, 10, 14), fillp(C("#2a1a20", 80))); box(c, body, PINK, INKB, 9)
    c.save(); c.clipPath(body, doAntiAlias=True); r = random.Random(5)
    for row in range(6):
        for k in range(-3, 4):
            bx, by = k * 64 + (32 if row % 2 else 0), -120 + row * 56
            bp = poly([(0, -24), (11, -24), (3, -5), (13, -5), (-6, 27), (-2, 5), (-11, 5)]); m = skia.Matrix(); m.setTranslate(bx, by); m.preRotate(r.uniform(-20, 20)); bp.transform(m)
            c.drawPath(bp, fillp(C(BOLT))); c.drawPath(bp, strokep(INKB, 2.5))
    c.drawPath(rect(-130, -150, 130, -104, 0), fillp(C(TEAL))); [c.drawLine(xx, -150, xx, -104, strokep(C(PINK_D), 4)) for xx in range(-120, 130, 18)]
    c.drawRect(skia.Rect.MakeLTRB(-130, 90, 130, 104), fillp(C(PINK_D, 120))); c.drawLine(0, -104, 0, 150, strokep(C(PINK_D), 5))
    c.restore(); c.drawPath(body, strokep(INKB, 6))
    if tag:
        ink_line(c, [(110, 120), (150, 170), (190, 200)], 3, C("#f2efe8"))
        tg = poly([(176, 190), (240, 172), (262, 236), (198, 254)]); box(c, tg, "#fbf8f0", INKB, 5); c.drawCircle(198, 200, 7, fillp(C("#3a2a22")))
        gags.letter(c, "$89", 226, 232, 30, fill="#d83a32", edge="#fbf8f0", ew=0, fn=gags.F_BLACK, drop=False, rot=-16)
    c.restore()

def _poses_v2(o):
    return {
        "lily_fold": dict(a=((o - 4, 50), (-16, 4), "open"), b=((-o + 4, 52), (18, 12), "open"), head_rot=0),           # lying: both ball hands folded on the chest (a lily between them)
        "rim_hands": dict(a=((o + 14, 90), (o + 40, 176), "open"), b=((-o - 14, 90), (-o - 40, 176), "open"), head_rot=0),  # leaning over the casket: hands down on its rim
        "bolt_up": dict(a=((o + 40, 60), (o + 120, 120), "open"), b=((-o - 30, 50), (-o - 60, -20), "open"), head_rot=0),   # 16: bolt upright: one hand gripping the rim, one up with the lily
        "faint": dict(a=((o + 30, 30), (o + 70, -30), "open"), b=((-o - 30, 30), (-o - 70, -40), "open"), head_rot=0),      # Grandma fainting: both hands flung up
        "cheeks": dict(a=((o + 10, 40), (40, -70), "open"), b=((-o - 10, 40), (-40, -70), "open"), head_rot=0),             # the aunt screaming: ball hands on her cheeks
        "plate_fly": dict(a=((o + 30, 20), (o + 80, -60), "open"), b=((-o - 20, 50), (-o - 40, 0), "open"), head_rot=0),    # the uncle: hands up, the plate gone
        "pant_a": dict(a=((o, 60), (-6, 70), "open"), b=((-o - 6, 84), (-o - 2, 150), "open"), head_rot=-4),                # 17: one hand on the chest, the other hanging
        "pant_b": dict(a=((o, 50), (-6, 58), "open"), b=((-o - 6, 74), (-o - 2, 140), "open"), head_rot=-4),
    }
_P_V2 = M._poses
M._poses = lambda o: dict(_P_V2(o), **_poses_v2(o))
M.POSES = sorted(M._poses(70))
EXPR.update({
    "rest": dict(eyes="closed", brows="flat", mouth="smile"),                         # peaceful: asleep-looking, a faint smile
    "peek": dict(eyes=("closed", "right"), brows=("flat", "up"), mouth="smile"),       # 3: one eye open, pupil right, brow up
    "innocent_rest": dict(eyes="closed", brows="up", mouth="smile"),
    "gasp": dict(eyes="wide", brows="up", mouth="o"),                                  # 16: waking with a gasp (round eyes, brows up, open O): not terror
    "gasp_blink": dict(eyes="closed", brows="up", mouth="o"),
    "blank_m": dict(eyes="dot", brows="flat", mouth="flat"),                          # mourners mid-chat, before the double take
    "faint_x": dict(eyes="closed", brows="sad", mouth="o"),
    "scream_m": dict(eyes="wide", brows="up", mouth="scream"),
    "shock_m": dict(eyes="pin", brows="up", mouth="o"),
    "pant": dict(eyes="wide", brows="sad", mouth="open", sweat=True),                 # 17: panting, dazed
    "pant_r": dict(eyes="right", brows="sad", mouth="open", sweat=True),
    "pant_blink": dict(eyes="closed", brows="sad", mouth="open", sweat=True),
    "dazed": dict(eyes="half", brows="sad", mouth="o", sweat=True),                  # 17: the pant settles: heavy lids, small O, still sweating
})
