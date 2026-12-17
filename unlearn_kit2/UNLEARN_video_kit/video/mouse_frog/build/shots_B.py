"""shots_B.py - mouse_frog: every shot that is not a sample. Each shot: a place (cast_story, inked 2D), one cast layer drawn with skia
(animals) or with the kit's people + mitten hands, a few quantised states for its motion."""
import hashlib, inspect, re
from shotkit import *
import cast_story as CS
from cast_story import plane_of, bg_of
import cast_animals as A

def light(*glows, vig=.14, bloom=.22): return dict(glow=list(glows), bloom=(.86, bloom, (1, .92, .75)), vig=vig, sat=1.0, vig_col=(.10, .08, .14))
DAY = light((820, 330, 700, (1, .9, .6), .3, 1.8))
WATER = light((300, 200, 700, (.8, .95, 1), .25, 1.8), vig=.22)
DEEP = light((540, -100, 900, (.7, .9, 1), .3, 1.8), vig=.3)
SKY = light((900, 200, 800, (1, .95, .8), .25, 1.8), vig=.16)
WARM = light((880, 560, 800, (1, .8, .5), .4, 1.8), vig=.18)

def _src(f):
    try: return inspect.getsource(f)
    except (OSError, TypeError): return repr(f)

def sun_of(bgdraw):
    """the shot's sun and rim colour, read from its place"""
    src = _src(bgdraw)
    if "underwater" in src: return ((250, -200), "#d8f6ff")
    if "deep" in src: return ((540, -400), "#b8ecff")
    m = re.search(r"water_low\(c, \d+, \((\d+), (\d+)\)\)", src)
    if m: return ((int(m.group(1)), int(m.group(2))), "#fff0c0")
    if "street" in src: return ((880, 560), "#ffd8a0")
    if "dream" in src or "split_bg" in src: return ((540, 700), "#ffe6cc")
    if "sky_high" in src: return ((900, 150), "#fff6dc")
    if "rocks" in src: return ((880, 200), "#fff0c8")
    return ((820, 330), "#fff0c0")

def mk(n, bgdraw, draw, L, ref, median=60, people=False):
    """draw(c, *state) paints the cast with skia; people=True: draw(*state) returns kit Planes"""
    ver = hashlib.sha1((_src(draw) + _src(bgdraw)).encode()).hexdigest()[:10]
    lay = (lambda stt: draw(*stt)) if people else (lambda stt: [plane_of(lambda c: draw(c, *stt), light=sun_of(bgdraw))])
    return Shot(n, lambda: bg_of(bgdraw), dict(cast=lay), L, dict(cast=ref), median=median, ver=ver)

def run(S, state, drift=(20, 0), live=None, move=None):
    def shot(c, f, st):
        lf = st["lf"]; kw = move(lf, f) if move else dict(dy=breath(f, 2, 120))
        frame(c, st, S, [("cast", state(lf, f, st), kw)], drift=drift, live=(lambda c: live(c, f, lf)) if live else None)
    return shot

def sparkle(c, x, y, r, a=230):
    p = skia.Path(); p.moveTo(x, y - r); p.quadTo(x, y, x + r, y); p.quadTo(x, y, x, y + r); p.quadTo(x, y, x - r, y); p.quadTo(x, y, x, y - r)
    c.drawPath(p, CS.fill(CS.col4("#fffbe0", a))); c.drawPath(p, CS.stroke(CS.INKP, 3))

def bubbles_live(x0, x1, y0, y1, n=10, speed=3.0, seed=0):
    import random
    r = random.Random(seed); pts = [(r.uniform(x0, x1), r.uniform(0, 1), r.uniform(6, 16)) for _ in range(n)]
    def live(c, f, lf):
        CS.bubbles(c, [(x + 6 * math.sin(lf * .1 + k), y1 - ((t * (y1 - y0) + lf * speed) % (y1 - y0)), rr) for k, (x, t, rr) in enumerate(pts)])
    return live

def tw2(lf, a, n): return qz(tw(lf, a, n), .1)
def blink(st, f, who="a", first=60): return blink_on(st, who, f, st["f0"], first)
def frog_face(name, bl): return dict(CS.F.face_of(name), lid=1.0) if bl else name
POND = CS.pond_bank


# ------------------------------------------------------------------ 2: the mouse hugs the frog: friendship
def d2(c, bl):
    CS.shadow(c, 330, 1252, 200); CS.shadow(c, 740, 1258, 230)
    fr = CS.frog(c, 330, 1250, 240, "sit", yaw=30, face=frog_face("weary", bl))
    mx, my, ms = 740, 1256, 290
    CS.string(c, [fr["an1"], (fr["an1"][0] + 90, 1262), (mx - .02 * ms, my - .06 * ms)])
    CS.bow(c, fr["an1"][0] + 60, 1248, 34, -6)
    A.draw_mouse(c, mx, my, ms, "sit", "happy", flip=-1, look=(-.4, 0))
S2 = mk(2, POND, d2, DAY, (False,), 66)
def live2(c, f, lf):
    for k in range(3):
        t = (lf * .9 + k * 40) % 120; CS.heart(c, 560 + 40 * math.sin(k * 2 + lf * .05) + (k - 1) * 70, 640 - t * 2.2, 26 + 6 * k)
shot2 = run(S2, lambda lf, f, st: (blink(st, f),), (-16, 6), live2)


# ------------------------------------------------------------------ 3: close on the mouse, dreamy: never apart
DREAMY = dict(lid=.55, tilt=-12, look=(0, .3), mouth="smile", open=.6, squint=.45)
def d3(c, bl):
    CS.frog(c, 210, 1150, 150, "sit", yaw=-50, face="weary")
    A.draw_mouse(c, 600, 1840, 560, "sit", DREAMY, flip=-1)
S3 = mk(3, POND, d3, DAY, (False,), 64)
def live3(c, f, lf):
    for k in range(4):
        t = (lf * .7 + k * 35) % 140; CS.heart(c, 300 + k * 150 + 20 * math.sin(lf * .06 + k), 760 - t * 2, 20 + 4 * (k % 2))
shot3 = run(S3, lambda lf, f, st: (False,), (0, -24), live3)


# ------------------------------------------------------------------ 4: the daydream: life together forever
def d4(c, bl):
    CS.shadow(c, 390, 1142, 180); CS.shadow(c, 690, 1150, 210)
    CS.frog(c, 390, 1140, 220, "sit", yaw=30, face=frog_face("calm_smile", bl))
    A.draw_mouse(c, 690, 1148, 260, "sit", "happy", flip=-1, look=(-.5, .2))
    CS.heart(c, 540, 760, 60)
S4 = mk(4, CS.dream, d4, light((540, 900, 900, (1, .85, .7), .4, 1.8), vig=.2), (False,), 70)
def live4(c, f, lf):
    for k in range(7): sparkle(c, 120 + k * 140, 420 + 90 * math.sin(k * 1.7) + 6 * math.sin(lf * .1 + k), 14 + 8 * abs(math.sin(lf * .08 + k)))
shot4 = run(S4, lambda lf, f, st: (blink(st, f),), (18, 0), live4)


# ------------------------------------------------------------------ 5: the frog sees the pond
def d5(c, sac):
    CS.shadow(c, 900, 1172, 120); CS.shadow(c, 380, 1292, 270)
    A.draw_mouse(c, 900, 1170, 150, "sit", "happy", flip=-1, look=(-.6, .2))
    CS.frog(c, 380, 1290, 330, "sit", yaw=48, face="wide", sac=sac)
S5 = mk(5, POND, d5, DAY, (0.0,), 64)
def live5(c, f, lf):
    for k, (x, y) in enumerate(((650, 960), (820, 1010), (480, 1060), (930, 930))): sparkle(c, x, y, 10 + 12 * abs(math.sin(lf * .12 + k * 1.3)))
shot5 = run(S5, lambda lf, f, st: (qz(.5 + .5 * math.sin(lf * .25), .5),), (-24, 0), live5)


# ------------------------------------------------------------------ 6: the frog leaps, the string yanks the mouse off its feet
def d6(c, t):
    fr = CS.frog(c, 620 + t * 60, 900 - t * 40, 230, "jump", yaw=90, roll=-18, face="happy")
    mi = A.draw_mouse(c, 230 + t * 40, 1250, 200, "swim", "panic", flip=1, roll=28 + t * 10)
    CS.string(c, [mi["ankle"], ((mi["ankle"][0] + fr["an1"][0]) / 2, (mi["ankle"][1] + fr["an1"][1]) / 2), fr["an1"]])
S6 = mk(6, POND, d6, DAY, (0.0,), 64)
shot6 = run(S6, lambda lf, f, st: (tw2(lf, 0, 40),), (30, 0), move=lambda lf, f: {})


# ------------------------------------------------------------------ 7: the frog swims round, happy and free
def d7(c, k):
    CS.frog_in_water(c, 560, 1330, 240, 1250, pose="jump", yaw=-90, face="happy", roll=-4 + 4 * k)
    CS.string(c, [(760, 1258), (880, 1300), (1000, 1330)], w=6)
S7 = mk(7, lambda c: CS.water_low(c, 1000, (820, 330)), d7, DAY, (0,), 62)
def live7(c, f, lf):
    for j in range(4):
        x = 760 + j * 60 + (lf * 2) % 60; c.drawLine(x, 1250 + j * 8, x + 50, 1250 + j * 8, CS.stroke(CS.col4("#ffffff", 200), 4))
shot7 = run(S7, lambda lf, f, st: (qz(math.sin(lf * .1), .5),), (-40, 0), live7, move=lambda lf, f: dict(dx=-lf * .6, dy=3 * math.sin(lf * .1)))


# ------------------------------------------------------------------ 8: home: the frog on a lily pad, eyes closed, content
def d8(c, bl):
    CS.lily(c, 540, 1225, 330, 80, flower_=True)
    CS.frog(c, 520, 1215, 270, "sit", yaw=20, face="calm_smile")
S8 = mk(8, lambda c: CS.water_low(c, 1000, (760, 300)), d8, DAY, (False,), 62)
shot8 = run(S8, lambda lf, f, st: (False,), (0, -14))


# ------------------------------------------------------------------ 10, 11: the mouse kicks, the mouse fights
def d10(c, k):
    A.draw_mouse(c, 540, 1270, 330, "swim", "strain", flip=1, roll=k * 8, look=(0, .9))
S10 = mk(10, lambda c: CS.underwater(c, 380), d10, WATER, (0,), 50)
shot10 = run(S10, lambda lf, f, st: (qz(math.sin(lf * .6), .5),), (0, 10), bubbles_live(300, 800, 400, 1300, 12, 4, 1), move=lambda lf, f: dict(dy=3 * math.sin(lf * .6)))

def d11(c, k):
    A.draw_mouse(c, 560, 1250, 340, "swim", "panic", flip=-1, roll=k * 10, look=(.3, .8))
S11 = mk(11, lambda c: CS.underwater(c, 300), d11, WATER, (0,), 50)
shot11 = run(S11, lambda lf, f, st: (qz(math.sin(lf * .7), .5),), (0, -10), bubbles_live(250, 850, 300, 1300, 14, 5, 2), move=lambda lf, f: dict(dx=4 * math.sin(lf * .7)))


# ------------------------------------------------------------------ 12: every bit of strength: close on the straining face
def d12(c, k):
    A.draw_mouse(c, 470, 1980, 640, "swim", "strain", flip=1, roll=k * 3, look=(0, 1))
S12 = mk(12, lambda c: CS.underwater(c, 160), d12, WATER, (0,), 48)
shot12 = run(S12, lambda lf, f, st: (qz(math.sin(lf * .9), .5),), (0, 30), bubbles_live(200, 900, 100, 1200, 10, 3, 3), move=lambda lf, f: dict(dx=2 * math.sin(lf * 1.3)))


# ------------------------------------------------------------------ 13: never made for deep water: the mouse tiny, the frog's legs far above
def d13(c, k):
    CS.frog(c, 640, 300, 120, "jump", yaw=-90, face="happy", roll=-90)
    A.draw_mouse(c, 520, 1120, 130, "swim", "panic", flip=1, roll=k * 10)
    CS.string(c, [(560, 1100), (600, 700), (650, 330)], w=5)
S13 = mk(13, lambda c: CS.underwater(c, 160), d13, WATER, (0,), 46)
shot13 = run(S13, lambda lf, f, st: (qz(math.sin(lf * .6), .5),), (0, 30), bubbles_live(420, 660, 300, 1050, 6, 3, 4))

def d42(c, k):
    A.draw_mouse(c, 540, 1050, 150, "swim", "strain", flip=1, roll=12 + k * 6, look=(0, 1))
    CS.string(c, [(570, 990), (580, 600), (600, -20)], w=5)
S42 = mk(42, lambda c: CS.deep(c, .55), d42, DEEP, (0,), 40)
shot42 = run(S42, lambda lf, f, st: (qz(math.sin(lf * .4), .5),), (0, -10), bubbles_live(480, 640, -40, 900, 8, 4, 5), move=lambda lf, f: dict(dy=lf * .8))


# ------------------------------------------------------------------ 14: slowly it went still
def d14(c, bl):
    A.draw_mouse(c, 540, 1260, 300, "limp", "limp", flip=1, roll=-18)
    CS.string(c, [(600, 1250), (700, 900), (760, -20)], w=6)
S14 = mk(14, lambda c: CS.deep(c, .35), d14, DEEP, (False,), 44)
def live14(c, f, lf):
    y = 800 - lf * 3; CS.bubbles(c, [(600 + 8 * math.sin(lf * .1), y, 14)]) if y > 80 else None
shot14 = run(S14, lambda lf, f, st: (False,), (0, -16), live14, move=lambda lf, f: dict(dy=-lf * .3))


# ------------------------------------------------------------------ 15: it floated up to the surface
def d15(c, bl):
    A.draw_mouse(c, 470, 1040, 250, "limp", "limp", flip=1, roll=-40)
    CS.string(c, [(560, 1010), (760, 1000), (900, 760), (1000, 640)], w=6)
    CS.frog_in_water(c, 980, 640, 110, 600, pose="jump", yaw=90, face="happy")
S15 = mk(15, lambda c: CS.underwater(c, 600), d15, WATER, (False,), 50)
def s15_veil(c, f, lf):
    c.drawRect(skia.Rect.MakeLTRB(0, 604, W, 680), skia.Paint(Color=skia.Color(60, 170, 205, 80)))
shot15 = run(S15, lambda lf, f, st: (False,), (0, 10), s15_veil, move=lambda lf, f: dict(dy=-tw(lf, 0, 90) * 230 + 130))


# ------------------------------------------------------------------ 16: high above, an eagle soared
def d16(c, fl):
    A.draw_eagle(c, 540, 820, 270, "carry", flip=-1, flap=fl)
S16 = mk(16, lambda c: CS.water_low(c, 1700, (540, 520)), d16, light((540, 520, 900, (1, .92, .65), .45, 1.6), bloom=.3), (.5,), 60)
shot16 = run(S16, lambda lf, f, st: (qz(.5 + .5 * math.sin(lf * .1), .125),), (30, 0), move=lambda lf, f: dict(dx=-120 + lf * 1.4, dy=8 * math.sin(lf * .05)))


# ------------------------------------------------------------------ 18: the string, still tied, runs down into the water to the frog
def d18(c, t):
    fr = CS.frog(c, 540, 1180, 270, "sit", yaw=20, face="wide", roll=-12 - 8 * t)
    CS.string(c, [fr["an1"], (fr["an1"][0] + 40, 700), (620, -40)], w=8)
S18 = mk(18, lambda c: CS.underwater(c, 420), d18, WATER, (0.0,), 50)
shot18 = run(S18, lambda lf, f, st: (tw2(lf, 30, 40),), (0, 10), bubbles_live(300, 800, 420, 1200, 8, 2, 6), move=lambda lf, f: dict(dy=-tw(lf, 60, 50) * 60))


# ------------------------------------------------------------------ 19: the frog ripped out of the water
def d19(c, t):
    fr = CS.frog(c, 540, 1050, 240, "jump", yaw=-90, roll=-90, face="shout")
    CS.string(c, [fr["an1"], (fr["an1"][0] + 10, 300), (560, -40)], w=8)
    CS.splash(c, 520, 1320, 260, seed=3)
S19 = mk(19, lambda c: CS.water_low(c, 1250, (760, 300)), d19, DAY, (0,), 60)
def live19(c, f, lf):
    for j in range(6):
        y = 1250 - (lf * 9 + j * 70) % 700; x = 380 + j * 60 + 10 * math.sin(j)
        CS.shape(c, CS.ell_path(x, y, 10, 15, 0), "#d8f4ff", "#7ac0e0", 3, k=.2)
shot19 = run(S19, lambda lf, f, st: (0,), (0, -30), live19, move=lambda lf, f: dict(dy=-tw(lf, 0, 40) * 220))


# ------------------------------------------------------------------ 21, 22, 23: twisted, pulled, couldn't break free
def d21(c, r):
    fr = CS.frog(c, 540, 1000, 320, "jump", yaw=-90, roll=-90 + r * 22, face="strained")
    CS.string(c, [fr["an1"], (fr["an1"][0] + 20, 300), (540, -40)], w=9)
S21 = mk(21, CS.sky_high, d21, SKY, (0,), 60)
shot21 = run(S21, lambda lf, f, st: (qz(math.sin(lf * .3), .5),), (0, 20), move=lambda lf, f: dict(dx=12 * math.sin(lf * .3)))

def d22(c, r):
    CS.string(c, [(540, 720), (560, 300), (580, -40)], w=9)
    fr = CS.frog(c, 520, 1060, 290, "jump", yaw=90, roll=90 - r * 14, face="determined")
    CS.string(c, [fr["an1"], (540, 720)], w=9)
S22 = mk(22, CS.sky_high, d22, SKY, (0,), 60)
shot22 = run(S22, lambda lf, f, st: (qz(abs(math.sin(lf * .25)), .5),), (0, -20), move=lambda lf, f: dict(dy=6 * math.sin(lf * .25)))

def carry(c, ex, ey, es, flap, sw, mface="scared", fface="hopeless", fs=None):
    tal = A.draw_eagle(skia.Surface(8, 8).getCanvas(), ex, ey, es, "carry", flip=1, flap=flap)["talons"]
    tx, ty = (tal[0][0] + tal[1][0]) / 2, (tal[0][1] + tal[1][1]) / 2
    ms = es * .8; mx, my = tx - .05 * ms, ty + 1.2 * ms + es * .05
    A.draw_eagle(c, ex, ey, es, "carry", flip=1, flap=flap)
    mi = A.draw_mouse(c, mx, my, ms, "dangle", mface, flip=1)
    for (x, y) in tal:
        for k in (-1, 0, 1):
            cl = skia.Path(); cl.moveTo(x + k * es * .07, y + 4); cl.quadTo(x + k * es * .09 + es * .05, y + es * .17, x + k * es * .06 - 4, y + es * .22)
            c.drawPath(cl, CS.stroke(CS.INKP, es * .07)); c.drawPath(cl, CS.stroke(CS.col4("#3a3438"), es * .04))
    fs = fs or es * .7
    fr = CS.frog(c, mx - es * .15 + sw * es * .15, my + es * 1.8, fs, "jump", yaw=-90, roll=-90 + sw * 12, face=fface)
    CS.string(c, [mi["ankle"], ((mi["ankle"][0] + fr["an1"][0]) / 2 + 10, (mi["ankle"][1] + fr["an1"][1]) / 2), fr["an1"]])
def d23(c, fl, sw): carry(c, 540, 560, 150, fl, sw)
S23 = mk(23, CS.sky_high, d23, SKY, (.5, 0), 60)
shot23 = run(S23, lambda lf, f, st: (qz(.5 + .5 * math.sin(lf * .16), .125), qz(math.sin(lf * .07), .25)), (0, -20), move=lambda lf, f: dict(dy=-lf * .4))


# ------------------------------------------------------------------ 24: and in the end: the eagle lets go, both falling
def d24(c, t):
    A.draw_eagle(c, 820 + t * 60, 330 - t * 40, 140, "carry", flip=-1, flap=.8)
    mi = A.draw_mouse(c, 470, 820 + t * 60, 150, "dangle", "scared", flip=1, roll=40 + t * 20)
    fr = CS.frog(c, 520, 1120 + t * 40, 150, "jump", yaw=-90, roll=-130 + t * 20, face="hopeless")
    CS.string(c, [mi["ankle"], ((mi["ankle"][0] + fr["an1"][0]) / 2 + 30, (mi["ankle"][1] + fr["an1"][1]) / 2), fr["an1"]])
S24 = mk(24, CS.sky_high, d24, SKY, (0.0,), 60)
def speed(c, f, lf):
    for j in range(9):
        x = 300 + j * 50; y = 200 + (j * 173 + lf * 25) % 700; c.drawLine(x, y, x, y + 140, CS.stroke(CS.col4("#ffffff", 200), 5))
shot24 = run(S24, lambda lf, f, st: (tw2(lf, 0, 80),), (0, 30), speed)


# ------------------------------------------------------------------ 25: both fall onto the rocks below (cut before they land)
def d25(c, t):
    mi = A.draw_mouse(c, 470, 540 + t * 260, 160, "dangle", "scared", flip=1, roll=160)
    fr = CS.frog(c, 640, 380 + t * 260, 170, "jump", yaw=-90, roll=-120, face="shout")
    CS.string(c, [mi["ankle"], ((mi["ankle"][0] + fr["an1"][0]) / 2, (mi["ankle"][1] + fr["an1"][1]) / 2 - 20), fr["an1"]])
S25 = mk(25, CS.rocks_place, d25, DAY, (0.0,), 60)
def live25(c, f, lf):
    for j in range(10):
        x = 380 + j * 40; y = (j * 151 - lf * 30) % 900 - 200; c.drawLine(x, y, x, y + 160, CS.stroke(CS.col4("#ffffff", 210), 5))
shot25 = run(S25, lambda lf, f, st: (tw2(lf, 0, 100),), (0, 40), live25)


# ------------------------------------------------------------------ 26, 27: you might think the eagle killed them. It didn't.
def d26(c, fl):
    A.draw_eagle(c, 540, 860, 300, "carry", flip=-1, flap=fl)
S26 = mk(26, CS.rocks_place, d26, DAY, (0.0,), 58)
shot26 = run(S26, lambda lf, f, st: (qz(.1 + .1 * math.sin(lf * .1), .05),), (-20, 0))

def d27(c, fl):
    A.draw_eagle(c, 540, 620, 170, "carry", flip=1, flap=fl)
S27 = mk(27, lambda c: CS.water_low(c, 1500, (300, 300)), d27, SKY, (0.5,), 60)
shot27 = run(S27, lambda lf, f, st: (qz(.5 + .5 * math.sin(lf * .2), .125),), (0, 0), move=lambda lf, f: dict(dx=lf * 4, dy=-lf * 2))


# ------------------------------------------------------------------ 28: the string did
def d28(c):
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), CS.fill(CS.col4("#1a1020", 90)))
    CS.rgrad(c, 540, 1000, 520, "#ff6a5a", 0, 70)
    CS.string(c, [(-30, 1160), (180, 960), (400, 1140), (560, 960), (740, 1120), (930, 940), (1120, 1060)], w=30)
    CS.bow(c, 560, 960, 150, 10)
S28 = mk(28, CS.rocks_place, d28, DAY, (), 58)
shot28 = run(S28, lambda lf, f, st: (), (0, -20), move=lambda lf, f: {})


# ------------------------------------------------------------------ 29: two lives tied together: water left, land right
def split_bg(c):
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, 540, H)); CS.water_low(c, 860, (260, 300)); c.restore()
    c.save(); c.clipRect(skia.Rect.MakeLTRB(540, 0, W, H)); CS.dream(c); c.restore()
    c.drawLine(540, 0, 540, H, CS.stroke(CS.INKP, 10)); c.drawLine(540, 0, 540, H, CS.stroke(CS.col4("#fff6e0"), 4))
def d29(c, bl):
    fr = CS.frog_in_water(c, 260, 1130, 165, 1060, pose="jump", yaw=90, face="happy")
    mi = A.draw_mouse(c, 820, 1140, 220, "sit", "happy", flip=-1)
    CS.string(c, [fr["an1"], (540, 1200), mi["ankle"]], w=8)
S29 = mk(29, split_bg, d29, DAY, (False,), 64)
shot29 = run(S29, lambda lf, f, st: (False,), (0, -16))


# ------------------------------------------------------------------ 30: never meant to live the same way: the mouse on land, the frog below
def d30(c, k):
    A.draw_mouse(c, 700, 900, 230, "sit", "scared", flip=-1, look=(-.3, .8))
    fr = CS.frog(c, 420, 1220, 200, "jump", yaw=-90, roll=k * 8, face="weary")
    CS.string(c, [fr["an1"], (620, 1030), (680, 900)], w=7)
S30 = mk(30, lambda c: CS.underwater(c, 930, 1700), d30, WATER, (0,), 54)
shot30 = run(S30, lambda lf, f, st: (qz(math.sin(lf * .1), .5),), (0, -18))


# ------------------------------------------------------------------ people
L_P, RD_P = (.55, -.45, .7), (1, -.4, 0)
def P_(who, hx, hy, r, yaw, mouth, brows, look=(0, 0), lid=.12, arms=(), marks=(), bl=False, pitch=0):
    sp = SP(mouth=mouth, brows=brows, look=look, lid=lid, marks=tuple(marks))
    if bl: sp["eyes"] = "closed"
    return CS.figure(who, hx, hy, r, yaw, pitch, sp, L_P, RD_P, arms=arms)
def wrist_band(c, hand, sh, hr):
    dx, dy = hand[0] - sh[0], hand[1] - sh[1]; n = math.hypot(dx, dy) or 1; dx, dy = dx / n, dy / n
    x, y = hand[0] - dx * hr * .5, hand[1] - dy * hr * .5; ang = math.degrees(math.atan2(dy, dx))
    e = CS.ell_path(x, y, hr * .22, hr * .72, ang); c.drawPath(e, CS.stroke(CS.INKP, 14)); c.drawPath(e, CS.stroke(CS.col4(CS.STRING), 8))
    return (x, y)
def shp(hx, hy, r, side): return (hx + side * r * 1.02, hy + r * 1.5)

# 31: we do this all the time: the two of them tied, standing awkwardly apart
def d31(bl):
    a = P_("ravi", 330, 640, 175, 22, "flat", "sad", (.6, 0), bl=bl, arms=[dict(side=1, hand=(520, 1060), bend=-.1), dict(side=-1, hand=(150, 1180), bend=.2)])
    b = P_("mira", 790, 660, 160, -24, "flat", "calm", (.8, 0), lid=.3, arms=[dict(side=-1, hand=(620, 1080), bend=.1), dict(side=1, hand=(950, 1170), bend=-.2)])
    def s(c):
        p = wrist_band(c, (520, 1060), shp(330, 640, 175, 1), 52); q = wrist_band(c, (620, 1080), shp(790, 660, 160, -1), 48)
        CS.string(c, [p, (570, 1110), q], w=8)
    return [b, a, plane_of(s)]
S31 = mk(31, CS.street, d31, WARM, (False,), 58, people=True)
shot31 = run(S31, lambda lf, f, st: (blink(st, f),), (14, 0))

# 33: to friendships: a friend laughing, Ravi tied to him and uneasy
def d33(bl):
    a = P_("dev", 760, 640, 180, -24, "laugh", "raised", (-.4, 0), bl=bl, arms=[dict(side=-1, hand=(560, 1050), bend=.1), dict(side=1, hand=(940, 1180), bend=-.2)])
    b = P_("ravi", 300, 660, 170, 24, "grit", "sad", (.6, 0), marks=("sweat",), arms=[dict(side=1, hand=(470, 1070), bend=-.1), dict(side=-1, hand=(130, 1180), bend=.2)])
    def s(c):
        p = wrist_band(c, (470, 1070), shp(300, 660, 170, 1), 51); q = wrist_band(c, (560, 1050), shp(760, 640, 180, -1), 54)
        CS.string(c, [p, (515, 1100), q], w=8)
    return [a, b, plane_of(s)]
S33 = mk(33, CS.street, d33, WARM, (False,), 58, people=True)
shot33 = run(S33, lambda lf, f, st: (blink(st, f),), (-14, 0))

# 43: to places that were never right: tied to a lamp post, tired
def d43(bl):
    a = P_("ravi", 560, 700, 180, -18, "frown", "sad", (-.5, .2), lid=.45, bl=bl, arms=[dict(side=-1, hand=(330, 1090), bend=.1), dict(side=1, hand=(760, 1200), bend=-.2)])
    def s(c):
        p = wrist_band(c, (330, 1090), shp(560, 700, 180, -1), 54)
        CS.string(c, [p, (200, 1080), (110, 1010)], w=8); CS.tangle(c, 90, 1000, 40, 60, n=3)
    return [a, plane_of(s)]
S43 = mk(43, CS.street, d43, WARM, (False,), 56, people=True)
shot43 = run(S43, lambda lf, f, st: (blink(st, f),), (20, -10))

# 34: the tighter we hold on: both mitten hands clench the string, pulled taut off to the right
def d34(t_):
    a = P_("ravi", 420, 600, 215, 30, "grit", "angry", (.6, 0), marks=("sweat",), arms=[dict(side=1, hand=(640 + t_ * 20, 1000), bend=-.15), dict(side=-1, hand=(520 + t_ * 20, 1030), bend=.25)])
    def s(c):
        CS.string(c, [(430, 1060), (580 + t_ * 20, 1015), (800, 985), (1120, 950 - t_ * 20)], w=11)
        CS.tangle(c, 600 + t_ * 20, 1015, 150, 70, n=2 + int(t_ * 2))
    return [a, plane_of(s)]
S34 = mk(34, CS.street, d34, WARM, (0.0,), 54, people=True)
shot34 = run(S34, lambda lf, f, st: (tw2(lf, 10, 50),), (0, 0), move=lambda lf, f: dict(dx=2 * math.sin(lf * 1.1)))

# 44: the harder it gets to breathe: the string wound round his chest
def d44(bl):
    a = P_("ravi", 540, 560, 250, 8, "grit", "sad", (0, .2), marks=("sweat",), bl=bl, arms=[dict(side=1, hand=(820, 1200), bend=-.2), dict(side=-1, hand=(260, 1200), bend=.2)])
    def s(c): CS.tangle(c, 540, 1080, 620, 260, n=4)
    return [a, plane_of(s)]
S44 = mk(44, CS.street, d44, WARM, (False,), 54, people=True)
shot44 = run(S44, lambda lf, f, st: (False,), (0, 16), move=lambda lf, f: dict(dy=2 * math.sin(lf * .5)))


# ------------------------------------------------------------------ 35-38: nobody is the bad guy
def d35(c, bl):
    CS.shadow(c, 360, 1242, 200); CS.shadow(c, 740, 1248, 210)
    CS.frog(c, 360, 1240, 240, "sit", yaw=10, face=frog_face("calm", bl))
    A.draw_mouse(c, 740, 1246, 260, "sit", "calm", flip=-1, look=(0, 0))
S35 = mk(35, POND, d35, DAY, (False,), 64)
shot35 = run(S35, lambda lf, f, st: (blink(st, f),), (0, -12))

def d36(c, bl):
    CS.lily(c, 540, 1240, 340, 80)
    CS.frog(c, 540, 1230, 330, "sit", yaw=0, face=frog_face("calm_smile", bl))
S36 = mk(36, lambda c: CS.water_low(c, 1000, (760, 300)), d36, DAY, (False,), 62)
shot36 = run(S36, lambda lf, f, st: (blink(st, f),), (0, -14))

def d37(c):
    CS.shadow(c, 560, 1262, 270)
    mi = A.draw_mouse(c, 560, 1260, 340, "sit", "grin", flip=1, look=(.2, .3))
    CS.acorn(c, mi["paw_n"][0] + 30, mi["paw_n"][1] - 40, 90)
S37 = mk(37, POND, d37, DAY, (), 64)
shot37 = run(S37, lambda lf, f, st: (), (0, -14))

def d38(c, bl):
    CS.frog_in_water(c, 270, 1140, 165, 1060, pose="jump", yaw=90, face="happy")
    A.draw_mouse(c, 820, 1140, 220, "sit", "happy", flip=-1)
S38 = mk(38, split_bg, d38, DAY, (False,), 64)
shot38 = run(S38, lambda lf, f, st: (False,), (0, -16))


# ------------------------------------------------------------------ 39: if you have to tie a knot to keep someone: tying a bow at his own wrist, worried
def d39(t_):
    a = P_("ravi", 470, 620, 210, 14, "frown", "sad", (.1, .8), lid=.3, arms=[dict(side=1, hand=(620 - t_ * 20, 1040), bend=-.2), dict(side=-1, hand=(430 + t_ * 20, 1060), bend=.2)])
    def s(c):
        CS.string(c, [(1120, 960), (800, 1010), (560, 1030)], w=10)
        CS.bow(c, 530, 1035, 56 + t_ * 10, 0)
    return [a, plane_of(s)]
S39 = mk(39, CS.street, d39, WARM, (0.0,), 56, people=True)
shot39 = run(S39, lambda lf, f, st: (qz(abs(math.sin(lf * .12)), .25),), (0, -10))


# ------------------------------------------------------------------ 40: let go of the string
def d40(bl):
    return [P_("ravi", 520, 660, 200, 10, "smile", "calm", (.3, -.4), lid=.2, bl=bl, arms=[dict(side=1, hand=(820, 880), bend=-.3), dict(side=-1, hand=(260, 1220), bend=.2)])]
S40 = mk(40, CS.street, d40, WARM, (False,), 58, people=True)
def live40(c, f, lf):
    x0, y0 = 860 + lf * 3, 860 - lf * 5
    CS.string(c, [(x0, y0), (x0 + 80, y0 - 60 + 20 * math.sin(lf * .2)), (x0 + 170, y0 - 150), (x0 + 240, y0 - 220 + 25 * math.sin(lf * .2 + 1))], w=8)
shot40 = run(S40, lambda lf, f, st: (blink(st, f),), (0, -14), live40)


# ------------------------------------------------------------------ 41: find the people you can breathe with
def d41(bl):
    a = P_("mira", 820, 720, 150, -20, "laugh", "raised", (-.4, 0), arms=[dict(side=-1, hand=(660, 1150), bend=.1), dict(side=1, hand=(980, 1170), bend=-.2)])
    b = P_("dev", 230, 720, 150, 22, "laugh", "raised", (.4, 0), arms=[dict(side=1, hand=(400, 1150), bend=-.1), dict(side=-1, hand=(90, 1170), bend=.2)])
    cc = P_("ravi", 530, 640, 180, 0, "laugh", "raised", (0, 0), bl=bl, arms=[dict(side=1, hand=(720, 1160), bend=-.2), dict(side=-1, hand=(340, 1160), bend=.2)])
    return [a, b, cc]
S41 = mk(41, CS.street, d41, WARM, (False,), 60, people=True)
def live41(c, f, lf):
    for k in range(6): sparkle(c, 120 + k * 170, 300 + 60 * math.sin(k * 2.1), 10 + 10 * abs(math.sin(lf * .1 + k)))
shot41 = run(S41, lambda lf, f, st: (blink(st, f),), (0, -18), live41)


SHOTS = {2: shot2, 3: shot3, 4: shot4, 5: shot5, 6: shot6, 7: shot7, 8: shot8, 10: shot10, 11: shot11, 12: shot12, 13: shot13, 42: shot42,
         14: shot14, 15: shot15, 16: shot16, 18: shot18, 19: shot19, 21: shot21, 22: shot22, 23: shot23, 24: shot24, 25: shot25,
         26: shot26, 27: shot27, 28: shot28, 29: shot29, 30: shot30, 31: shot31, 33: shot33, 43: shot43, 34: shot34, 44: shot44,
         35: shot35, 36: shot36, 37: shot37, 38: shot38, 39: shot39, 40: shot40, 41: shot41}
