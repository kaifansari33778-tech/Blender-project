"""shots_A.py - mouse_frog: the sample shots (1, 9, 17, 20, 32). Every place and animal is drawn 2D with ink (cast_story)."""
from shotkit import *
import cast_story as CS
from cast_story import plane_of, bg_of
import cast_animals as A

LIT = dict(glow=[], bloom=(.86, .22, (1, .92, .75)), vig=.14, sat=1.0, vig_col=(.10, .08, .14))
def light(*glows, vig=.14, bloom=.22): return dict(LIT, glow=list(glows), vig=vig, bloom=(.86, bloom, (1, .92, .75)))


# ------------------------------------------------------------------ 1: the pond bank: the mouse ties the string, paws working, the frog looks down puzzled
DAYSUN = ((820, 330), "#fff0c0")
FOCUS = dict(lid=.38, tilt=10, look=(-.7, -.9), mouth="smile", open=0, squint=.25)
def tie_knot(c, fr_an, mi_an, bowp, form, size, tug):
    """the string wrapped round both ankles and drawn into a bow between the mouse's paws; form 0..1 = the bow being made"""
    for (x, y), r in ((fr_an, size * .42), (mi_an, size * .36)):              # a loop round each ankle
        e = CS.ell_path(x, y, r * .45, r, 10); c.drawPath(e, CS.stroke(CS.INKP, 13)); c.drawPath(e, CS.stroke(CS.col4(CS.STRING), 7))
    CS.string(c, [fr_an, ((fr_an[0] + bowp[0]) / 2, (fr_an[1] + bowp[1]) / 2 + 16 - tug * 10), bowp])
    CS.string(c, [mi_an, ((mi_an[0] + bowp[0]) / 2, (mi_an[1] + bowp[1]) / 2 + 16 - tug * 10), bowp])
    CS.bow(c, *bowp, size * (.35 + .65 * form), -8 + tug * 6)
def s1_bg(): return bg_of(CS.pond_bank)
def s1_cast(stt):
    paws, form, bl = stt
    def d(c):
        CS.shadow(c, 300, 1252, 210); CS.shadow(c, 790, 1260, 240)
        fr = CS.frog(c, 300, 1250, 255, "sit", yaw=38, face=dict(CS.F.face_of("calm", look=(.5, -.6)), lid=1.0 if bl else .25))
        mx, my, ms = 790, 1258, 305
        bowp = (mx - .9 * ms, my - .36 * ms - paws * 8)
        mi_an = (mx - .02 * ms + (-1) * .2 * ms, my - .05 * ms)
        A.draw_mouse(c, mx, my, ms, "tie", FOCUS, flip=-1, paws=paws)
        tie_knot(c, fr["an1"], mi_an, bowp, form, 46, abs(paws))
        for k in range(3):                                                     # little action ticks by the busy paws
            a = math.radians(200 + k * 35); x0, y0 = bowp[0] + math.cos(a) * 70, bowp[1] + math.sin(a) * 70
            c.drawLine(x0, y0, x0 + math.cos(a) * 26, y0 + math.sin(a) * 26, CS.stroke(CS.INKP, 5))
    return [plane_of(d, light=DAYSUN)]
S1 = Shot(1, s1_bg, dict(cast=s1_cast), light((820, 330, 700, (1, .9, .6), .35, 1.8)), dict(cast=(0, 1.0, False)), median=64, ver="2")
def shot1(c, f, st):
    lf = st["lf"]; paws = qz(math.sin(lf * .45), .5); form = qz(tw(lf, 0, 70), .125)
    frame(c, st, S1, [("cast", (paws, form, blink_on(st, "frog", f, st["f0"], 50)), dict(dy=breath(f, 2, 120)))], drift=(-22, -8),
          live=lambda c: motes(c, f, (60, 300, 1020, 1100), 18, 1, col=(1, .95, .7)))


# ------------------------------------------------------------------ 45: close on the knot: both faces, the bow pulled tight between the two ankles
def s45_cast(stt):
    pull, bl = stt
    def d(c):
        CS.shadow(c, 240, 1262, 330); CS.shadow(c, 1000, 1266, 360)
        fr = CS.frog(c, 240, 1260, 400, "sit", yaw=40, face=dict(CS.F.face_of("calm", look=(.6, -.7)), lid=1.0 if bl else .2))
        mx, my, ms = 1070, 1262, 470
        A.draw_mouse(c, mx, my, ms, "tie", dict(FOCUS, look=(-.6, -.6), mouth="smile", open=.5 * pull), flip=-1, paws=-1 + 2 * pull)
        bowp = (mx - .93 * ms, my - .36 * ms - 10)
        mi_an = (mx - .25 * ms, my - .05 * ms)
        tie_knot(c, fr["an1"], mi_an, bowp, .75 + .25 * pull, 118, pull)
        if pull > .7:                                                          # the snap of it pulled tight
            for k in range(6):
                a = math.radians(k * 60 + 15); c.drawLine(bowp[0] + math.cos(a) * 140, bowp[1] + math.sin(a) * 140, bowp[0] + math.cos(a) * 185, bowp[1] + math.sin(a) * 185, CS.stroke(CS.INKP, 7))
    return [plane_of(d, light=DAYSUN)]
S45 = Shot(45, s1_bg, dict(cast=s45_cast), light((820, 330, 700, (1, .9, .6), .35, 1.8)), dict(cast=(1.0, False)), median=62, ver="1")
def shot45(c, f, st):
    lf = st["lf"]; pull = qz(keyed(lf, [(0, 0), (14, .3), (24, .1), (40, 1.0)]), .1)
    frame(c, st, S45, [("cast", (pull, blink_on(st, "frog", f, st["f0"], 52)), dict(dy=breath(f, 2, 120)))], drift=(10, -12), cover=1.05)


# ------------------------------------------------------------------ 9: split waterline: the frog happy on top, the mouse drowning under it
SURF9 = 600
def s9_bg(): return bg_of(lambda c: CS.underwater(c, SURF9))
def s9_cast(stt):
    kick, = stt
    def d(c):
        fr = CS.frog(c, 700, SURF9 + 150, 150, "jump", yaw=-90, face="happy")
        mx, my, ms = 470, 1255, 240
        mi = A.draw_mouse(c, mx, my, ms, "swim", "panic", flip=1, roll=kick * 6, look=(.2, .9))
        CS.string(c, [fr["an1"], (fr["an1"][0] + 30, (fr["an1"][1] + mi["ankle"][1]) / 2), mi["ankle"]])
        A.draw_mouse(c, mx, my, ms, "swim", "panic", flip=1, roll=kick * 6, look=(.2, .9))   # over the string again: the string goes behind
        CS.bubbles(c, [(mi["nose"][0] + 20, mi["nose"][1] - 60, 16), (mi["nose"][0] - 10, mi["nose"][1] - 130, 11), (mi["nose"][0] + 30, mi["nose"][1] - 190, 8),
                       (mi["head"][0] - 90, mi["head"][1] - 200, 10), (mi["paw_n"][0], mi["paw_n"][1] - 50, 9)])
    return [plane_of(d, light=((250, -200), "#d8f6ff"))]
def s9_veil(_):
    def d(c):
        c.drawRect(skia.Rect.MakeLTRB(0, SURF9 + 4, W, SURF9 + 90), skia.Paint(Color=skia.Color(60, 170, 205, 90)))
        wave = [(x, SURF9 + 8 * math.sin(x * .02)) for x in range(-20, 1121, 40)]
        c.drawPath(CS.smooth(wave), CS.stroke(CS.col4("#e8fbff"), 10)); c.drawPath(CS.smooth(wave), CS.stroke(CS.INKP, 5))
    return [plane_of(d)]
S9 = Shot(9, s9_bg, dict(cast=s9_cast, veil=s9_veil), light((300, 200, 700, (.8, .95, 1), .25, 1.8), vig=.22), dict(cast=(0,), veil=0), median=50)
def shot9(c, f, st):
    lf = st["lf"]; kick = qz(math.sin(lf * .5), .5)
    frame(c, st, S9, [("cast", (kick,), dict(dy=2 * math.sin(lf * .3))), ("veil", 0, dict(dx=-lf * .4 % 80))], drift=(0, 18))


# ------------------------------------------------------------------ 17: eye level with the water: the eagle dives out of the sun at the limp mouse
def s17_bg(): return bg_of(lambda c: CS.water_low(c, 1080, (760, 300)))
def s17_mouse(_):
    def d(c):
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, 1192))
        mi = A.draw_mouse(c, 330, 1330, 175, "limp", "limp", flip=1, roll=-24)
        c.restore()
        CS.string(c, [(420, 1192), (470, 1230), (520, 1300)], w=6)
        c.drawLine(60, 1190, 640, 1190, CS.stroke(CS.col4("#e8fbff"), 6))
        for rx in (200, 260): CS.ripple(c, 330, 1192, rx, rx * .14, a=230, w=5)
    return [plane_of(d, light=((760, 300), "#fff0c0"))]
def s17_eagle(stt):
    reach, = stt
    def d(c): A.draw_eagle(c, 700 - reach * 30, 470 + reach * 70, 225, "dive", flip=1, roll=-14)
    return [plane_of(d, light=((760, 300), "#fff0c0"))]
S17 = Shot(17, s17_bg, dict(mouse=s17_mouse, eagle=s17_eagle), light((760, 300, 900, (1, .9, .6), .45, 1.6), vig=.16, bloom=.3), dict(mouse=0, eagle=(1.0,)), median=60)
def shot17(c, f, st):
    lf = st["lf"]; reach = qz(tw(lf, 0, 40), .1)
    frame(c, st, S17, [("mouse", 0, dict(dy=2 * math.sin(lf * .1))), ("eagle", (reach,), {})], drift=(10, 20))


# ------------------------------------------------------------------ 20: high in the sky: the eagle, the mouse in its talons, the frog dangling below
def s20_bg(): return bg_of(CS.sky_high)
def s20_cast(stt):
    flap, sw = stt
    def d(c):
        ex, ey, es = 560, 520, 185
        tal = A.draw_eagle(skia.Surface(8, 8).getCanvas(), ex, ey, es, "carry", flip=1, flap=flap)["talons"]
        tx, ty = (tal[0][0] + tal[1][0]) / 2, (tal[0][1] + tal[1][1]) / 2
        ms = 150; mx, my = tx - .05 * ms, ty + 1.2 * ms + 10
        fx, fy = mx - 30 + sw * 30, 1085
        A.draw_eagle(c, ex, ey, es, "carry", flip=1, flap=flap)
        mi = A.draw_mouse(c, mx, my, ms, "dangle", "scared", flip=1)
        for (x, y) in tal:                                               # the claws hooked over its shoulders
            for k in (-1, 0, 1):
                cl = skia.Path(); cl.moveTo(x + k * 14, y + 4); cl.quadTo(x + k * 18 + 10, y + 34, x + k * 12 - 4, y + 44)
                c.drawPath(cl, CS.stroke(CS.INKP, 13)); c.drawPath(cl, CS.stroke(CS.col4("#3a3438"), 8))
        fr = CS.frog(c, fx, fy, 135, "jump", yaw=-90, roll=-90 + sw * 12, face="shout")
        CS.string(c, [mi["ankle"], ((mi["ankle"][0] + fr["an1"][0]) / 2 + 10, (mi["ankle"][1] + fr["an1"][1]) / 2), fr["an1"]])
    return [plane_of(d, light=((900, 150), "#fff6dc"))]
S20 = Shot(20, s20_bg, dict(cast=s20_cast), light((900, 200, 800, (1, .95, .8), .25, 1.8), vig=.16), dict(cast=(.5, 0)), median=60)
def shot20(c, f, st):
    lf = st["lf"]; flap = qz(.5 + .5 * math.sin(lf * .16), .125); sw = qz(math.sin(lf * .07), .25)
    frame(c, st, S20, [("cast", (flap, sw), dict(dy=-lf * .5))], drift=(-20, -10))


# ------------------------------------------------------------------ 32: people: a man's wrist tied by the red string to a woman walking away
L32, RD32 = (.55, -.45, .7), (1, -.4, 0)
def s32_bg(): return bg_of(CS.street)
RAV, MIR = (330, 610, 205), (835, 690, 126)                               # head x, y, radius
def rav_hand(pull): return (640 + pull * 40, 1035 + pull * 6)
def mir_hand(pull): return (775 - pull * 20, 1110)
def sh_of(h, side): return (h[0] + side * h[2] * 1.02, h[1] + h[2] * 1.5)
def s32_mira(stt):
    pull, = stt
    return [CS.figure("mira", MIR[0] + pull * 10, MIR[1], MIR[2], 62, 0, SP(mouth="flat", brows="calm", lid=.25, look=(.6, 0)), L32, RD32,
                      arms=[dict(side=-1, hand=mir_hand(pull), bend=.1), dict(side=1, hand=(960, 1110), bend=-.15, front=False)])]
def s32_ravi(stt):
    pull, bl = stt
    sp = SP(mouth="grit", brows="worried", lid=0.0, look=(.7, .1), marks=("sweat",))
    if bl: sp["eyes"] = "closed"
    return [CS.figure("ravi", *RAV, 28, -4, sp, L32, RD32, arms=[dict(side=1, hand=rav_hand(pull), bend=-.05), dict(side=-1, hand=(120, 1250), bend=.2)])]
def s32_string(stt):
    pull, = stt
    def band(hand, sh, hr):
        dx, dy = hand[0] - sh[0], hand[1] - sh[1]; n = math.hypot(dx, dy); dx, dy = dx / n, dy / n
        return (hand[0] - dx * hr * .5, hand[1] - dy * hr * .5), math.degrees(math.atan2(dy, dx))
    def d(c):
        ra, mr = RAV[2] * .3, MIR[2] * .3
        (a, aa), (b, ba) = band(rav_hand(pull), sh_of(RAV, 1), ra), band(mir_hand(pull), sh_of((MIR[0] + pull * 10, MIR[1], MIR[2]), -1), mr)
        CS.string(c, [a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 22 - pull * 16), b], w=8)
        for (x, y), ang, r in ((a, aa, ra), (b, ba, mr)):
            e = CS.ell_path(x, y, r * .22, r * .72, ang); c.drawPath(e, CS.stroke(CS.INKP, 14)); c.drawPath(e, CS.stroke(CS.col4(CS.STRING), 8))
    return [plane_of(d)]
S32 = Shot(32, s32_bg, dict(mira=s32_mira, ravi=s32_ravi, string=s32_string), light((880, 560, 800, (1, .8, .5), .4, 1.8), vig=.18),
           dict(mira=(0,), ravi=(0, False), string=(0,)), median=58)
def shot32(c, f, st):
    lf = st["lf"]; pull = qz(tw(lf, 10, 30), .1)
    frame(c, st, S32, [("mira", (pull,), dict(dy=breath(f, 2, 110))), ("ravi", (pull, blink_on(st, "ravi", f, st["f0"], 60)), dict(dy=breath(f, 2, 130))),
                       ("string", (pull,), {})], drift=(16, -8))


SHOTS = {1: shot1, 45: shot45, 9: shot9, 17: shot17, 20: shot20, 32: shot32}
