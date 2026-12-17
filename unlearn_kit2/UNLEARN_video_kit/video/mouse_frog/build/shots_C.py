"""shots_C.py - mouse_frog, the posed pass: every animal shot gets its own key drawings from the pose library (cast_chars) and
its own camera (front close-ups, side wides), and moves through eased in-betweens of those keys (pose blends), not a stiff rig.
Overrides the same shot ids in shots_A / shots_B (render.py loads shots*.py in name order; the last one wins)."""
from shotkit import *
import cast_story as CS
from cast_story import plane_of, bg_of
import cast_animals as A
import shots_B as B
from shots_B import mk, run, light, DAY, WATER, DEEP, SKY, sparkle, bubbles_live, blink, POND, split_bg

def cyc(lf, period, step=.125, ph=0.0):
    """0..1..0 eased cycle (a loop between two key drawings), quantised to step"""
    return qz(.5 - .5 * math.cos(2 * math.pi * (lf / float(period) + ph)), step)
def ff(name, bl):
    """a frog face that blinks"""
    return dict(CS.F.face_of(name), lid=1.0) if bl else name
DREAMY = dict(lid=.5, tilt=-12, look=(0, .25), mouth="smile", open=.5, squint=.45)
DAYSUN = ((820, 330), "#fff0c0")


# ------------------------------------------------------------------ 1: the pond bank: the mouse ties, paws working in a loop
FOCUS = dict(lid=.38, tilt=10, look=(.5, -.8), mouth="smile", open=0, squint=.25)
def s1_cast(stt):
    k, form, bl = stt
    def d(c):
        CS.shadow(c, 300, 1252, 210); CS.shadow(c, 790, 1260, 240)
        fr = CS.frog(c, 300, 1250, 255, "sit", yaw=38, face=dict(CS.F.face_of("calm", look=(.5, -.6)), lid=1.0 if bl else .25))
        mx, my, ms = 790, 1258, 305
        mi = A.draw_mouse(c, mx, my, ms, ("tie_a", "tie_b", k), FOCUS, flip=-1)
        bowp = ((mi["paw_n"][0] + mi["paw_f"][0]) / 2, (mi["paw_n"][1] + mi["paw_f"][1]) / 2 + 6)
        mi_an = (mx - .2 * ms, my - .05 * ms)
        import shots_A as SA
        SA.tie_knot(c, fr["an1"], mi_an, bowp, form, 46, k)
        A.draw_mouse(c, mx, my, ms, ("tie_a", "tie_b", k), FOCUS, flip=-1)        # paws over the string
    return [plane_of(d, light=DAYSUN)]
S1 = Shot(1, lambda: bg_of(CS.pond_bank), dict(cast=s1_cast), light((820, 330, 700, (1, .9, .6), .35, 1.8)), dict(cast=(0, 1.0, False)), median=64, ver="c1")
def shot1(c, f, st):
    lf = st["lf"]
    frame(c, st, S1, [("cast", (cyc(lf, 26), qz(tw(lf, 0, 70), .125), blink_on(st, "frog", f, st["f0"], 50)), dict(dy=breath(f, 2, 120)))], drift=(-22, -8),
          live=lambda c: motes(c, f, (60, 300, 1020, 1100), 18, 1, col=(1, .95, .7)))


# ------------------------------------------------------------------ 45: close on the knot: tie, then the tug that pulls it tight
def s45_cast(stt):
    pull, bl = stt
    def d(c):
        CS.shadow(c, 240, 1262, 330); CS.shadow(c, 1000, 1266, 360)
        fr = CS.frog(c, 240, 1260, 400, "sit", yaw=40, face=dict(CS.F.face_of("calm", look=(.6, -.7)), lid=1.0 if bl else .2))
        mx, my, ms = 1070, 1262, 470
        pose = ("tie_b", "tug", pull)
        mi = A.draw_mouse(skia.Surface(8, 8).getCanvas(), mx, my, ms, pose, FOCUS, flip=-1)
        bowp = ((mi["paw_n"][0] + mi["paw_f"][0]) / 2 - 10, (mi["paw_n"][1] + mi["paw_f"][1]) / 2 + 8)
        import shots_A as SA
        SA.tie_knot(c, fr["an1"], (mx - .25 * ms, my - .05 * ms), bowp, .75 + .25 * pull, 118, pull)
        A.draw_mouse(c, mx, my, ms, pose, dict(FOCUS, look=(.5, -.6), mouth="smile", open=.5 * pull, tilt=10 - 20 * pull), flip=-1)
        if pull > .7:
            for k in range(6):
                a = math.radians(k * 60 + 15); c.drawLine(bowp[0] + math.cos(a) * 140, bowp[1] + math.sin(a) * 140, bowp[0] + math.cos(a) * 185, bowp[1] + math.sin(a) * 185, CS.stroke(CS.INKP, 7))
    return [plane_of(d, light=DAYSUN)]
S45 = Shot(45, lambda: bg_of(CS.pond_bank), dict(cast=s45_cast), light((820, 330, 700, (1, .9, .6), .35, 1.8)), dict(cast=(1.0, False)), median=62, ver="c1")
def shot45(c, f, st):
    lf = st["lf"]; pull = qz(keyed(lf, [(0, 0), (16, .35), (26, .15), (44, 1.0)]), .05)
    frame(c, st, S45, [("cast", (pull, blink_on(st, "frog", f, st["f0"], 52)), dict(dy=breath(f, 2, 120)))], drift=(10, -12), cover=1.05)


# ------------------------------------------------------------------ 2: the hug: the frog front-on, the mouse closes its arms round it
def d2(c, k, bl):
    CS.shadow(c, 380, 1252, 240); CS.shadow(c, 760, 1258, 200)
    fr = CS.frog(c, 380, 1250, 290, face=ff("weary", bl), front="lean")
    A.draw_mouse(c, 700, 1256, 300, ("hug_a", "hug_b", k), "happy", flip=-1, look=(.4, 0))
    CS.string(c, [fr["an1"], (fr["an1"][0] + 60, 1262), (660, 1250)])
    CS.bow(c, fr["an1"][0] + 50, 1250, 34, -6)
S2 = mk(2, POND, d2, DAY, (0.0, False), 66)
shot2 = run(S2, lambda lf, f, st: (qz(keyed(lf, [(0, 0), (24, 1.0)]), .1), blink(st, f)), (-16, 6), B.live2)


# ------------------------------------------------------------------ 3: close-up, front: the mouse dreamy, paws clasped, swaying
def d3(c, k):
    CS.frog(c, 190, 1120, 150, "sit", yaw=50, face="weary")
    A.draw_mouse_front(c, 560, 1780, 560, ("clasp", "hold", k), DREAMY)
S3 = mk(3, POND, d3, DAY, (0.0,), 64)
shot3 = run(S3, lambda lf, f, st: (cyc(lf, 110),), (0, -24), B.live3, move=lambda lf, f: dict(dx=6 * math.sin(lf * .04)))


# ------------------------------------------------------------------ 4: the daydream: the two of them front-on, sharing an acorn
def d4(c, bl):
    CS.shadow(c, 360, 1150, 220); CS.shadow(c, 730, 1150, 200)
    CS.frog(c, 360, 1148, 250, face=ff("calm_smile", bl), front="proud")
    mi = A.draw_mouse_front(c, 730, 1150, 300, "hold", "happy", look=(-.5, 0))
    CS.acorn(c, (mi["paw_n"][0] + mi["paw_f"][0]) / 2, (mi["paw_n"][1] + mi["paw_f"][1]) / 2 - 20, 70)
    CS.heart(c, 540, 700, 60)
S4 = mk(4, CS.dream, d4, light((540, 900, 900, (1, .85, .7), .4, 1.8), vig=.2), (False,), 70)
shot4 = run(S4, lambda lf, f, st: (blink(st, f),), (18, 0), B.live4)


# ------------------------------------------------------------------ 5: close-up, front: the frog sees the pond, eyes going wide, throat pulsing
def d5(c, sac, k):
    CS.shadow(c, 900, 1172, 110); CS.shadow(c, 470, 1292, 330)
    A.draw_mouse(c, 900, 1170, 150, "sit", "happy", flip=-1, look=(-.6, .2))
    CS.frog(c, 470, 1290, 400, face=dict(CS.F.face_of("wide"), look=(.7 * k, -.1)), front="lean", sac=sac)
S5 = mk(5, POND, d5, DAY, (0.0, 0.0), 64)
def live5(c, f, lf):
    for j, (x, y) in enumerate(((650, 960), (820, 1010), (480, 1060), (930, 930))): sparkle(c, x, y, 10 + 12 * abs(math.sin(lf * .12 + j * 1.3)))
shot5 = run(S5, lambda lf, f, st: (qz(.5 + .5 * math.sin(lf * .25), .5), qz(tw(lf, 10, 30), .25)), (-24, 0), live5)


# ------------------------------------------------------------------ 6: the leap: crouch, then airborne; the string yanks the mouse off its feet
def d6(c, t):
    if t < .3:                                                         # key 1: the crouch, the mouse still sitting
        k = t / .3
        fr = CS.frog(c, 640, 1250, 260, ("sit", "crouch", k), yaw=90, face="determined")
        mi = A.draw_mouse(c, 250, 1250, 230, "sit", "happy", flip=1)
        CS.string(c, [mi["ankle"], ((mi["ankle"][0] + fr["an1"][0]) / 2, 1262), fr["an1"]])
    else:                                                              # key 2: airborne, legs trailing; the mouse jerked forward
        k = (t - .3) / .7
        fr = CS.frog(c, 640 + k * 90, 980 - k * 120, 240, ("swim_tuck", "jump", min(1, k * 2)), yaw=90, roll=-20, face="happy")
        mi = A.draw_mouse(c, 250 + k * 90, 1290 - k * 60, 230, ("kick_b", "kick_a", k), "panic", flip=1, roll=55 + k * 20)
        CS.string(c, [mi["ankle"], ((mi["ankle"][0] + fr["an1"][0]) / 2, (mi["ankle"][1] + fr["an1"][1]) / 2 + 20 - 40 * k), fr["an1"]])
S6 = mk(6, POND, d6, DAY, (0.0,), 64)
shot6 = run(S6, lambda lf, f, st: (qz(keyed(lf, [(0, 0), (10, .3), (12, .32), (46, 1.0)]), .05),), (30, 0), move=lambda lf, f: {})


# ------------------------------------------------------------------ 7: the frog swims: a kick cycle, legs folding and shooting back
def d7(c, k):
    CS.frog_in_water(c, 560, 1330, 240, 1250, pose=("swim_tuck", "jump", k), yaw=-90, face="happy")
    CS.string(c, [(760, 1258), (880, 1300), (1000, 1330)], w=6)
S7 = mk(7, lambda c: CS.water_low(c, 1000, (820, 330)), d7, DAY, (0.0,), 62)
shot7 = run(S7, lambda lf, f, st: (cyc(lf, 40),), (-40, 0), B.live7, move=lambda lf, f: dict(dx=-lf * .6 - 18 * math.sin(2 * math.pi * lf / 40), dy=3 * math.sin(lf * .1)))


# ------------------------------------------------------------------ 8: home: the frog front-on on its lily pad, content
def d8(c, bl):
    CS.lily(c, 540, 1225, 330, 80, flower_=True)
    CS.frog(c, 540, 1222, 300, face=dict(CS.F.face_of("calm_smile"), lid=1.0 if bl else .55), front="sit")
S8 = mk(8, lambda c: CS.water_low(c, 1000, (760, 300)), d8, DAY, (False,), 62)
shot8 = run(S8, lambda lf, f, st: (blink(st, f, first=20),), (0, -14), move=lambda lf, f: dict(dy=4 * math.sin(lf * .08)))


# ------------------------------------------------------------------ 9: split waterline: the frog kicking on top, the mouse front-on drowning below
SURF9 = 600
def s9_cast(stt):
    k, = stt
    def d(c):
        fr = CS.frog(c, 700, SURF9 + 150, 150, ("swim_tuck", "jump", k), yaw=-90, face="happy")
        mi = A.draw_mouse_front(skia.Surface(8, 8).getCanvas(), 450, 1240, 330, ("swim_up", "swim_dn", k), "panic")
        CS.string(c, [fr["an1"], (fr["an1"][0] + 30, (fr["an1"][1] + mi["ankle"][1]) / 2), mi["ankle"]])
        mi = A.draw_mouse_front(c, 450, 1240, 330, ("swim_up", "swim_dn", k), "panic")
        CS.bubbles(c, [(mi["nose"][0] + 30, mi["nose"][1] - 90, 16), (mi["nose"][0] - 10, mi["nose"][1] - 160, 11), (mi["nose"][0] + 40, mi["nose"][1] - 230, 8)])
    return [plane_of(d, light=((250, -200), "#d8f6ff"))]
import shots_A as SA
S9 = Shot(9, SA.s9_bg, dict(cast=s9_cast, veil=SA.s9_veil), light((300, 200, 700, (.8, .95, 1), .25, 1.8), vig=.22), dict(cast=(0.0,), veil=0), median=50, ver="c1")
def shot9(c, f, st):
    lf = st["lf"]
    frame(c, st, S9, [("cast", (cyc(lf, 30),), dict(dy=2 * math.sin(lf * .3))), ("veil", 0, dict(dx=-lf * .4 % 80))], drift=(0, 18))


# ------------------------------------------------------------------ 10: the mouse kicks (side): legs scissoring
def d10(c, k):
    A.draw_mouse(c, 540, 1270, 330, ("kick_a", "kick_b", k), "strain", flip=1, roll=8 * (k - .5), look=(0, .9))
S10 = mk(10, lambda c: CS.underwater(c, 380), d10, WATER, (0.0,), 50)
shot10 = run(S10, lambda lf, f, st: (cyc(lf, 18),), (0, 10), bubbles_live(300, 800, 400, 1300, 12, 4, 1), move=lambda lf, f: dict(dy=4 * math.sin(lf * .7)))


# ------------------------------------------------------------------ 11: the mouse fights (front): arms clawing up at the light
def d11(c, k):
    A.draw_mouse_front(c, 540, 1240, 420, ("swim_up", "swim_dn", k), dict(MFACE_PANIC), roll=6 * (k - .5))
MFACE_PANIC = dict(lid=0, tilt=-20, look=(0, .9), mouth="scream", open=1.0, squint=0, sweat=True)
S11 = mk(11, lambda c: CS.underwater(c, 300), d11, WATER, (0.0,), 50)
shot11 = run(S11, lambda lf, f, st: (cyc(lf, 16),), (0, -10), bubbles_live(250, 850, 300, 1300, 14, 5, 2), move=lambda lf, f: dict(dx=4 * math.sin(lf * .7)))


# ------------------------------------------------------------------ 12: every bit of strength: close-up front, the straining face
def d12(c, k):
    A.draw_mouse_front(c, 540, 1700, 900, ("swim_up", "swim_dn", k), "strain", roll=3 * (k - .5))
S12 = mk(12, lambda c: CS.underwater(c, 160), d12, WATER, (0.0,), 48)
shot12 = run(S12, lambda lf, f, st: (cyc(lf, 34),), (0, 30), bubbles_live(200, 900, 100, 1200, 10, 3, 3), move=lambda lf, f: dict(dx=2 * math.sin(lf * 1.3)))


# ------------------------------------------------------------------ 13: never made for deep water: tiny, sinking, the frog's legs far above
def d13(c, k):
    CS.frog(c, 640, 300, 120, ("swim_tuck", "jump", k), yaw=-90, face="happy", roll=-90)
    A.draw_mouse(c, 520, 1120, 150, ("sink", "kick_a", k * .6), "panic", flip=1, roll=10 * (k - .5))
    CS.string(c, [(560, 1080), (600, 700), (650, 330)], w=5)
S13 = mk(13, lambda c: CS.underwater(c, 160), d13, WATER, (0.0,), 46)
shot13 = run(S13, lambda lf, f, st: (cyc(lf, 36),), (0, 30), bubbles_live(420, 660, 300, 1050, 6, 3, 4))

def d42(c, k):
    A.draw_mouse(c, 540, 1050, 170, ("sink", "float", k), dict(MFACE_PANIC, lid=.3 + .4 * k, open=.6 - .4 * k), flip=1, roll=12 + 6 * k)
    CS.string(c, [(570, 990), (580, 600), (600, -20)], w=5)
S42 = mk(42, lambda c: CS.deep(c, .55), d42, DEEP, (0.0,), 40)
shot42 = run(S42, lambda lf, f, st: (qz(tw(lf, 0, 60), .1),), (0, -10), bubbles_live(480, 640, -40, 900, 8, 4, 5), move=lambda lf, f: dict(dy=lf * .8))


# ------------------------------------------------------------------ 14: it went still: front, limp, turning slowly in the dark
def d14(c, r):
    A.draw_mouse_front(c, 540, 1160, 380, "limp", "limp", roll=r)
    CS.string(c, [(600, 1250), (700, 900), (760, -20)], w=6)
S14 = mk(14, lambda c: CS.deep(c, .35), d14, DEEP, (0.0,), 44)
shot14 = run(S14, lambda lf, f, st: (qz(-4 - 14 * tw(lf, 0, 110), 1.0),), (0, -16), B.live14, move=lambda lf, f: dict(dy=-lf * .3))


# ------------------------------------------------------------------ 15: it floated up: side, arms trailing above, rising
def d15(c, bl):
    A.draw_mouse(c, 470, 1040, 270, "float", "limp", flip=1, roll=-40)
    CS.string(c, [(560, 1010), (760, 1000), (900, 760), (1000, 640)], w=6)
    CS.frog_in_water(c, 980, 640, 110, 600, pose="stroke", yaw=90, face="happy")
S15 = mk(15, lambda c: CS.underwater(c, 600), d15, WATER, (False,), 50)
shot15 = run(S15, lambda lf, f, st: (False,), (0, 10), B.s15_veil, move=lambda lf, f: dict(dy=-tw(lf, 0, 90) * 230 + 130))


# ------------------------------------------------------------------ 17: the eagle dives at the floating mouse
def s17_mouse(_):
    def d(c):
        c.saveLayerAlpha(None, 110); c.clipRect(skia.Rect.MakeLTRB(0, 1196, W, H))
        A.draw_mouse(c, 470, 1350, 270, "limp", "limp", flip=1, roll=-90); c.restore()
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, 1198))
        A.draw_mouse(c, 470, 1350, 270, "limp", "limp", flip=1, roll=-90)
        c.restore()
        CS.string(c, [(620, 1196), (680, 1240), (740, 1300)], w=6)
        for rx in (200, 260): CS.ripple(c, 470, 1196, rx, rx * .14, a=230, w=5)
    return [plane_of(d, light=((760, 300), "#fff0c0"))]
def s17_eagle(stt):
    reach, = stt
    def d(c): A.draw_eagle(c, 700 - reach * 160, 430 + reach * 330, 225, "dive", flip=1, roll=-14 - reach * 10)
    return [plane_of(d, light=((760, 300), "#fff0c0"))]
S17 = Shot(17, SA.s17_bg, dict(mouse=s17_mouse, eagle=s17_eagle), light((760, 300, 900, (1, .9, .6), .45, 1.6), vig=.16, bloom=.3), dict(mouse=0, eagle=(1.0,)), median=60, ver="c1")
def shot17(c, f, st):
    lf = st["lf"]; reach = qz(keyed(lf, [(0, 0), (90, .35), (150, 1.0)]), .05)
    frame(c, st, S17, [("mouse", 0, dict(dy=2 * math.sin(lf * .1))), ("eagle", (reach,), {})], drift=(10, 20))


# ------------------------------------------------------------------ 18: under the water: the frog front-on, the string going tight above it
def d18(c, t):
    fr = CS.frog(c, 540, 1180 - t * 40, 300, face=dict(CS.F.face_of("wide"), look=(0, .8)), front="lean", roll=-6 * t)
    CS.string(c, [(fr["an1"][0] - 40, fr["an1"][1]), (fr["an1"][0] + 20, 700), (620, -40)], w=8)
S18 = mk(18, lambda c: CS.underwater(c, 420), d18, WATER, (0.0,), 50)
shot18 = run(S18, lambda lf, f, st: (qz(tw(lf, 50, 40), .1),), (0, 10), bubbles_live(300, 800, 420, 1200, 8, 2, 6), move=lambda lf, f: dict(dy=-tw(lf, 60, 50) * 60))


# ------------------------------------------------------------------ 19: the frog ripped out of the water, flailing upside down
def d19(c, k):
    fr = CS.frog(c, 540, 1050, 240, ("flail", "curl", k), yaw=-90, roll=-90, face="shout")
    CS.string(c, [fr["an1"], (fr["an1"][0] + 10, 300), (560, -40)], w=8)
    CS.splash(c, 520, 1320, 260, seed=3)
S19 = mk(19, lambda c: CS.water_low(c, 1250, (760, 300)), d19, DAY, (0.0,), 60)
shot19 = run(S19, lambda lf, f, st: (cyc(lf, 30),), (0, -30), B.live19, move=lambda lf, f: dict(dy=-tw(lf, 0, 40) * 220))


# ------------------------------------------------------------------ 20: high in the sky: eagle, mouse kicking in the talons, the frog flailing below
def s20_cast(stt):
    flap, sw, k = stt
    def d(c):
        ex, ey, es = 560, 520, 185
        tal = A.draw_eagle(skia.Surface(8, 8).getCanvas(), ex, ey, es, "carry", flip=1, flap=flap)["talons"]
        tx, ty = (tal[0][0] + tal[1][0]) / 2, (tal[0][1] + tal[1][1]) / 2
        ms = 210; mx, my = tx - .05 * ms, ty + 1.15 * ms * A.MOUSE_K * 1.2 + 10
        A.draw_eagle(c, ex, ey, es, "carry", flip=1, flap=flap)
        mi = A.draw_mouse(c, mx, my, ms, ("dangle", "dangle_b", k), "scared", flip=1)
        for (x, y) in tal:
            for j in (-1, 0, 1):
                cl = skia.Path(); cl.moveTo(x + j * 14, y + 4); cl.quadTo(x + j * 18 + 10, y + 34, x + j * 12 - 4, y + 44)
                c.drawPath(cl, CS.stroke(CS.INKP, 13)); c.drawPath(cl, CS.stroke(CS.col4("#3a3438"), 8))
        fr = CS.frog(c, mx - 30 + sw * 30, 1085, 150, ("flail", "curl", 1 - k), yaw=-90, roll=-90 + sw * 12, face="shout")
        CS.string(c, [mi["ankle"], ((mi["ankle"][0] + fr["an1"][0]) / 2 + 10, (mi["ankle"][1] + fr["an1"][1]) / 2), fr["an1"]])
    return [plane_of(d, light=((900, 150), "#fff6dc"))]
S20 = Shot(20, SA.s20_bg, dict(cast=s20_cast), light((900, 200, 800, (1, .95, .8), .25, 1.8), vig=.16), dict(cast=(.5, 0, 0.0)), median=60, ver="c1")
def shot20(c, f, st):
    lf = st["lf"]
    frame(c, st, S20, [("cast", (qz(.5 + .5 * math.sin(lf * .16), .125), qz(math.sin(lf * .07), .25), cyc(lf, 26, .25)), dict(dy=-lf * .5))], drift=(-20, -10))


# ------------------------------------------------------------------ 21, 22: it twisted (flail <-> curl, spinning), it pulled (curling up at the string)
def d21(c, r, k):
    fr = CS.frog(c, 540, 1000, 320, ("flail", "curl", k), yaw=-90, roll=-90 + r * 22, face="strained")
    CS.string(c, [fr["an1"], (fr["an1"][0] + 20, 300), (540, -40)], w=9)
S21 = mk(21, CS.sky_high, d21, SKY, (0.0, 0.0), 60)
shot21 = run(S21, lambda lf, f, st: (qz(math.sin(lf * .3), .25), cyc(lf, 20)), (0, 20), move=lambda lf, f: dict(dx=12 * math.sin(lf * .3)))

def d22(c, k):
    CS.string(c, [(540, 720), (560, 300), (580, -40)], w=9)
    fr = CS.frog(c, 520, 1060, 290, ("stroke", "curl", k), yaw=90, roll=90 - k * 20, face="determined" if k < .6 else "strained")
    CS.string(c, [fr["an1"], (540, 720)], w=9)
S22 = mk(22, CS.sky_high, d22, SKY, (0.0,), 60)
shot22 = run(S22, lambda lf, f, st: (cyc(lf, 24),), (0, -20), move=lambda lf, f: dict(dy=6 * math.sin(lf * .25)))


# ------------------------------------------------------------------ 23: it couldn't break free (carry, both struggling)
def carry(c, ex, ey, es, flap, sw, k, mface="scared", fface="hopeless"):
    tal = A.draw_eagle(skia.Surface(8, 8).getCanvas(), ex, ey, es, "carry", flip=1, flap=flap)["talons"]
    tx, ty = (tal[0][0] + tal[1][0]) / 2, (tal[0][1] + tal[1][1]) / 2
    ms = es * 1.1; mx, my = tx - .05 * ms, ty + 1.15 * ms * A.MOUSE_K * 1.2 + es * .05
    A.draw_eagle(c, ex, ey, es, "carry", flip=1, flap=flap)
    mi = A.draw_mouse(c, mx, my, ms, ("dangle", "dangle_b", k), mface, flip=1)
    for (x, y) in tal:
        for j in (-1, 0, 1):
            cl = skia.Path(); cl.moveTo(x + j * es * .07, y + 4); cl.quadTo(x + j * es * .09 + es * .05, y + es * .17, x + j * es * .06 - 4, y + es * .22)
            c.drawPath(cl, CS.stroke(CS.INKP, es * .07)); c.drawPath(cl, CS.stroke(CS.col4("#3a3438"), es * .04))
    fr = CS.frog(c, mx - es * .15 + sw * es * .15, my + es * 1.7, es * .75, ("flail", "curl", 1 - k), yaw=-90, roll=-90 + sw * 12, face=fface)
    CS.string(c, [mi["ankle"], ((mi["ankle"][0] + fr["an1"][0]) / 2 + 10, (mi["ankle"][1] + fr["an1"][1]) / 2), fr["an1"]])
def d23(c, fl, sw, k): carry(c, 540, 560, 150, fl, sw, k)
S23 = mk(23, CS.sky_high, d23, SKY, (.5, 0, 0.0), 60)
shot23 = run(S23, lambda lf, f, st: (qz(.5 + .5 * math.sin(lf * .16), .125), qz(math.sin(lf * .07), .25), cyc(lf, 30, .25)), (0, -20), move=lambda lf, f: dict(dy=-lf * .4))


# ------------------------------------------------------------------ 24, 25: let go, both falling: arms thrown up, tumbling
def d24(c, t):
    A.draw_eagle(c, 820 + t * 60, 330 - t * 40, 140, "carry", flip=-1, flap=.8)
    mi = A.draw_mouse(c, 470, 820 + t * 60, 190, ("dangle_b", "fall", min(1, t * 2)), "panic", flip=1, roll=20 + t * 30)
    fr = CS.frog(c, 520, 1120 + t * 40, 160, ("curl", "flail", min(1, t * 2)), yaw=-90, roll=-130 + t * 20, face="hopeless")
    CS.string(c, [mi["ankle"], ((mi["ankle"][0] + fr["an1"][0]) / 2 + 30, (mi["ankle"][1] + fr["an1"][1]) / 2), fr["an1"]])
S24 = mk(24, CS.sky_high, d24, SKY, (0.0,), 60)
shot24 = run(S24, lambda lf, f, st: (qz(tw(lf, 0, 80), .05),), (0, 30), B.speed)

def d25(c, t):
    mi = A.draw_mouse(c, 470, 540 + t * 260, 200, "fall", "panic", flip=1, roll=160 + t * 30)
    fr = CS.frog(c, 640, 380 + t * 260, 180, "flail", yaw=-90, roll=-120 - t * 30, face="shout")
    CS.string(c, [mi["ankle"], ((mi["ankle"][0] + fr["an1"][0]) / 2, (mi["ankle"][1] + fr["an1"][1]) / 2 - 20), fr["an1"]])
S25 = mk(25, CS.rocks_place, d25, DAY, (0.0,), 60)
shot25 = run(S25, lambda lf, f, st: (qz(tw(lf, 0, 100), .05),), (0, 40), B.live25)


# ------------------------------------------------------------------ 29, 38: water left (the frog kicking), land right (the mouse front-on)
def d29(c, k):
    fr = CS.frog_in_water(c, 260, 1130, 165, 1060, pose=("swim_tuck", "jump", k), yaw=90, face="happy")
    mi = A.draw_mouse_front(c, 820, 1150, 300, "sit", "happy", look=(-.6, 0))
    CS.string(c, [fr["an1"], (540, 1200), (mi["ankle"][0] - 60, mi["ankle"][1])], w=8)
S29 = mk(29, split_bg, d29, DAY, (0.0,), 64)
shot29 = run(S29, lambda lf, f, st: (cyc(lf, 40),), (0, -16))

def d38(c, k):
    CS.frog_in_water(c, 270, 1140, 165, 1060, pose=("swim_tuck", "jump", k), yaw=90, face="happy")
    A.draw_mouse_front(c, 820, 1150, 300, "clasp", "grin", look=(-.4, 0))
S38 = mk(38, split_bg, d38, DAY, (0.0,), 64)
shot38 = run(S38, lambda lf, f, st: (cyc(lf, 40),), (0, -16))


# ------------------------------------------------------------------ 30: never meant to live the same way: the mouse on the bank looking down, the frog below
def d30(c, k):
    A.draw_mouse(c, 700, 900, 260, "look_dn", "scared", flip=-1, look=(.5, .8))
    fr = CS.frog(c, 420, 1220, 200, ("swim_tuck", "jump", k), yaw=-90, face="weary")
    CS.string(c, [fr["an1"], (620, 1030), (680, 900)], w=7)
S30 = mk(30, lambda c: CS.underwater(c, 930, 1700), d30, WATER, (0.0,), 54)
shot30 = run(S30, lambda lf, f, st: (cyc(lf, 50),), (0, -18))


# ------------------------------------------------------------------ 35-37: nobody is the bad guy: both front-on, then each alone
def d35(c, bl):
    CS.shadow(c, 340, 1242, 220); CS.shadow(c, 750, 1248, 200)
    CS.frog(c, 340, 1240, 260, face=ff("calm", bl), front="sit")
    A.draw_mouse_front(c, 750, 1246, 300, "sit", "calm", look=(-.3, 0))
S35 = mk(35, POND, d35, DAY, (False,), 64)
shot35 = run(S35, lambda lf, f, st: (blink(st, f),), (0, -12))

def d36(c, bl):
    CS.lily(c, 540, 1240, 380, 90)
    CS.frog(c, 540, 1236, 380, face=ff("calm_smile", bl), front="proud")
S36 = mk(36, lambda c: CS.water_low(c, 1000, (760, 300)), d36, DAY, (False,), 62)
shot36 = run(S36, lambda lf, f, st: (blink(st, f),), (0, -14), move=lambda lf, f: dict(dy=3 * math.sin(lf * .08)))

def d37(c, k):
    CS.shadow(c, 540, 1262, 300)
    mi = A.draw_mouse_front(c, 540, 1260, 470, ("hold", "clasp", k), "grin", look=(.2, .2))
    CS.acorn(c, (mi["paw_n"][0] + mi["paw_f"][0]) / 2, (mi["paw_n"][1] + mi["paw_f"][1]) / 2 - 30, 90)
S37 = mk(37, POND, d37, DAY, (0.0,), 64)
shot37 = run(S37, lambda lf, f, st: (qz(keyed(lf, [(0, 0), (40, 0), (60, .3)]), .1),), (0, -14))


SHOTS = {1: shot1, 45: shot45, 2: shot2, 3: shot3, 4: shot4, 5: shot5, 6: shot6, 7: shot7, 8: shot8, 9: shot9, 10: shot10, 11: shot11,
         12: shot12, 13: shot13, 42: shot42, 14: shot14, 15: shot15, 17: shot17, 18: shot18, 19: shot19, 20: shot20, 21: shot21,
         22: shot22, 23: shot23, 24: shot24, 25: shot25, 29: shot29, 38: shot38, 30: shot30, 35: shot35, 36: shot36, 37: shot37}
