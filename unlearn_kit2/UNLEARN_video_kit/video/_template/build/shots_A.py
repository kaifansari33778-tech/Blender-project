"""shots_A.py - worked example: three shots drawn only with code. Replace them with your story (add shots_B.py, shots_C.py for more).
Pattern of every shot: a place function, layer functions (state -> planes), a light L, one Shot(...), one function that moves the layers."""
from shotkit import *
import cast_story as CS

# ------------------------------------------------------------------ 1: the king from below, torch light from the left, two guards behind
L1, RD1 = (-.55, -.35, .75), (-1, -.5, 0)
def s1_bg(): return cv2.GaussianBlur(CS.hall(Cam((0, 1.0, -1.5), (0, 4.6, 14), f=900)), (0, 0), 1.8)
def s1_light(): return dict(glow=[(40, 560, 760, (1, .62, .28), .55, 1.8), (1060, 600, 560, (1, .5, .25), .28, 2.0)], bloom=(.8, .35, (1, .8, .55)), vig=.26, sat=1.0, vig_col=(.10, .05, .10))
def s1_guard(side):
    x = 165 if side < 0 else 915
    p = CS.figure("guard", x, 640, 122, 26 * -side, -8, SP(mouth="flat", brows="angry", lid=.2, look=(.3 * -side, 0)), L1, RD1)
    s = P(1.2); CS.spear(s, x + side * 112, 330, 1950, 122, L1, RD1); G.sleeve(s, (x + side * 120, 830), (x + side * 112, 1130), CS.LOOKS["guard"], L1, RD1, 38, ink=10, bend=.25 * side)
    return [p, s]
def s1_king(stt):
    lift, talk, bl = stt                                                # lift 0..1 = the pointing arm coming up; talk = mouth shape
    hand = arc_hand((700, 1029), lin(380, 285, min(1, lift * 1.6)), lin(78, -56, lift))
    sp = SP(mouth=talk, brows="angry", lid=.18, look=(.15, .25), iris="#5a3018")
    if bl: sp["eyes"] = "closed"
    return [CS.figure("king", 470, 690, 226, 10, -12, sp, L1, RD1, arms=[dict(side=-1, hand=(180, 1480), bend=-.2), dict(side=1, hand=hand, bend=lin(.14, -.30, lift))])]
S1 = Shot(1, s1_bg, dict(guard=s1_guard, king=s1_king), s1_light, dict(guard=-1, king=(0.0, "flat", False)), median=40)
def shot1(c, f, st):
    lf = st["lf"]
    lift = qz(tw(lf, 18, 12), .1)                                        # eased move over 12 frames, baked in steps of a tenth
    talk = ["open", "o", "flat", "talk"][(lf // 5) % 4] if 16 < lf < 70 else "flat"
    items = [("guard", s, dict(dy=breath(f, 2, 100, s))) for s in (-1, 1)] + [("king", (lift, talk, blink_on(st, "king", f, st["f0"], 80)), dict(dy=breath(f, 3, 90)))]
    def live(c): CS.flame(c, 34, 620, 110, f); CS.flame(c, 1050, 640, 90, f, 2); motes(c, f, (60, 200, 1020, 1000), 30, 1, col=(1, .8, .5))
    frame(c, st, S1, items, drift=(26, -14), live=live)

# ------------------------------------------------------------------ 2: over the king's shoulder, the messenger shaking
L2, RD2 = (.5, -.4, .78), (1, -.6, 0)
def s2_bg(): return cv2.GaussianBlur(CS.hall(Cam((1.5, 3.2, 3), (-.6, 2.6, 20), f=950)), (0, 0), 2.4)
def s2_light(): return dict(glow=[(1000, 420, 800, (1, .66, .32), .5, 1.8)], bloom=(.8, .35, (1, .8, .55)), vig=.28, sat=1.0, vig_col=(.08, .05, .12))
def s2_man(stt):
    e, bl = stt; sp = SP(mouth="grit", brows="worried", lid=0.0, look=(e, -.35), marks=("sweat",), iris="#4a3020")
    if bl: sp["eyes"] = "closed"
    return [CS.figure("messenger", 630, 800, 205, -20, 6, sp, L2, RD2, arms=[dict(side=-1, hand=(588, 1236), bend=.30), dict(side=1, hand=(682, 1244), bend=-.30)])]
def s2_shoulder(_): return [CS.figure("king", 130, 1240, 330, 112, 4, SP(mouth="flat", brows="angry"), L2, RD2)]
S2 = Shot(2, s2_bg, dict(man=s2_man, shoulder=s2_shoulder), s2_light, dict(man=(0.0, False)), median=40)
def shot2(c, f, st):
    lf = st["lf"]; e = qz(keyed(lf, [(0, -.6), (20, -.6), (28, .5), (48, .5), (56, -.6)]), .1)
    shake = 2.2 * math.sin(lf * 1.1)
    frame(c, st, S2, [("man", (e, blink_on(st, "m", f, st["f0"], 60)), dict(dx=shake)), ("shoulder", 0, dict(dx=-10 + lf * .12, dy=breath(f, 3, 100)))], drift=(-24, 10),
          live=lambda c: motes(c, f, (80, 200, 1000, 1000), 24, 2, col=(1, .8, .5)))

# ------------------------------------------------------------------ 3: wide, dusk: layered hills, the palace, the king small on the terrace
L3, RD3 = (.2, -.6, .75), (.4, -1, 0)
SUN3 = (760, 640)
def s3_bg():
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]; a, b, d = (np.array(D.C(x), np.float32) for x in ("#3a3a78", "#e0688a", "#ffd08a"))
    sky = np.where(y < .28, a + (b - a) * (y / .28), b + (d - b) * np.clip((y - .28) / .2, 0, 1)) * np.ones((1, W, 1), np.float32)
    p = Plane(); p.flat(ellipse(*SUN3, 96, 96), "#fff3c4")
    for i, (x, yy, w, h) in enumerate(((230, 360, 420, 100), (820, 270, 460, 110), (560, 500, 360, 70))): D.cloud(p, x, yy, w, h, "#e88a9a", "#ffd8b0", "#8a5a90", seed=i, ink=5)
    for k, (base, amp, col) in enumerate(((930, 70, "#8a5a8a"), (1010, 90, "#64457a"), (1110, 70, "#46335e"))):
        pts = [(x, base - amp * (math.sin(x * .006 + k * 2) + .4 * math.sin(x * .017 + k))) for x in range(-40, 1140, 40)]
        form(p, poly(pts + [(1140, 1960), (-40, 1960)]), col, light=L3, grad=.3, ink=5 + k * 2, rim="#ffd8a0", rim_dir=RD3, rim_px=4, R=120)
    for x, w, h in ((170, 190, 330), (330, 150, 470), (470, 120, 300)):   # the palace on the left hill
        form(p, poly([(x - w / 2, 1180), (x - w / 2, 1180 - h), (x + w / 2, 1180 - h), (x + w / 2, 1180)]), "#b0708a", light=(.8, -.2, .6), shade="#54305e", core=.15, ink=9, rim="#ffe0a8", rim_dir=(1, -.3, 0), rim_px=7, R=50)
        form(p, poly([(x - w * .66, 1180 - h), (x, 1180 - h - w * .8), (x + w * .66, 1180 - h)]), "#c8443e", light=(.8, -.2, .6), shade="#5a1a30", core=.15, ink=9, rim="#ffe0a8", rim_dir=(1, -.3, 0), rim_px=6, R=40)
        for j in (-.2, .2): p.flat(ellipse(x + j * w, 1180 - h * .62, w * .07, w * .15), "#ffd870"); p.ink(ellipse(x + j * w, 1180 - h * .62, w * .07, w * .15), 4)
    form(p, poly([(-20, 1500), (1100, 1440), (1100, 1960), (-20, 1960)]), "#6a4a5a", light=L3, shade="#2a1a30", ink=10, rim="#ffd8a0", rim_dir=RD3, rim_px=6, R=160)
    for x in range(-10, 1100, 120): form(p, poly([(x, 1500 - x * .054), (x + 34, 1498 - x * .054), (x + 34, 1600 - x * .054), (x, 1602 - x * .054)]), "#8a6270", light=L3, shade="#3a2438", ink=7, R=16)
    return D.compose([(p, {})], base=sky)
def s3_light(): return dict(core=[(*SUN3, 240, (1, .85, .55), .5)], glow=[(*SUN3, 900, (1, .7, .4), .36, 1.8)], bloom=(.8, .4, (1, .82, .6)), vig=.2, sat=1.02, vig_col=(.08, .05, .14))
def s3_king(_): return [CS.figure("king", 700, 1120, 92, -38, 0, SP(mouth="frown", brows="calm", lid=.3, look=(-.6, 0)), L3, RD3, arms=[dict(side=-1, hand=(590, 1390), bend=-.15)])]
def s3_wall(_):
    p = P(1.4); form(p, poly([(-30, 1640), (1110, 1560), (1110, 1980), (-30, 1980)]), "#4a3044", light=L3, shade="#1c1020", ink=13, rim="#ffd8a0", rim_dir=RD3, rim_px=7, R=120)
    for x in range(40, 1080, 260): p.stroke([(x, 1650 - x * .07), (x + 14, 1960)], 8, 8, "#241426", taper=(0, 0))
    return [p]
S3 = Shot(3, s3_bg, dict(king=s3_king, wall=s3_wall), s3_light, dict(king=0, wall=0), median=44)
def shot3(c, f, st):
    lf = st["lf"]
    def live(c):
        motes(c, f, (60, 300, 1020, 1300), 26, 3)
        for k in range(5):                                              # birds crossing, wings beating
            x, y = -60 + (k * 130 + lf * 2.1) % 1200, 470 + 40 * math.sin(k * 2 + lf * .02); w = 13 * math.sin(lf * .35 + k)
            pa = skia.Path(); pa.moveTo(x - 22, y - w); pa.quadTo(x - 8, y - 5, x, y); pa.quadTo(x + 8, y - 5, x + 22, y - w)
            c.drawPath(pa, skia.Paint(AntiAlias=True, Color=skia.Color(40, 22, 50), Style=skia.Paint.kStroke_Style, StrokeWidth=5, StrokeCap=skia.Paint.kRound_Cap))
    frame(c, st, S3, [("king", 0, dict(dy=breath(f, 1.5, 90))), ("wall", 0, dict(dx=-lf * .1))], drift=(-30, -10), live=live)

SHOTS = {1: shot1, 2: shot2, 3: shot3}
