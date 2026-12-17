"""shots_B.py - well_thrown, the rest of the story. Shot ids follow plan.py. Shared helpers first, then one block per shot."""
from shotkit import *
import cast_story as CS
import shots_A as A
import hashlib, json, re

WF = {w["i"]: w["f0"] for w in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "words.json"), encoding="utf8"))}
TALK = ("open", "o", "talk", "open", "grit", "talk")


def _key(x): return re.sub(r" at 0x[0-9a-f]+", "", repr(x))
def mk(n, bg, light, layers, ref, median=36, extra=()):
    """a Shot whose version follows every parameter its closures were built with, so a change always redraws"""
    ver = hashlib.sha1(_key([getattr(f, "_p", None) for f in (bg, *layers.values())] + list(extra)).encode()).hexdigest()[:10]
    return Shot(n, bg, layers, light, ref, median=median, ver="b" + ver)


def per(who, hx, hy, r, yaw, pitch, L, RD, arms=(), cry=0.0, bottom=12.0, clip=None, **spec):
    """a person as one layer; state = (mouth, blink)"""
    def fn(stt):
        mouth, bl = stt
        sp = dict(spec); sp["mouth"] = mouth
        if bl: sp["eyes"] = "closed"
        p = CS.figure(who, hx, hy, r, yaw, pitch, SP(**sp), L, RD, arms=arms, cry=cry, bottom=bottom)
        return [A.clip_plane(p, clip()) if clip else p]
    fn._p = (who, hx, hy, r, yaw, pitch, L, RD, arms, cry, bottom, clip and clip._p, sorted(spec.items()))
    return fn


def mouth_at(lf, f0, spans, rest):
    """mouth shape: talking inside any (first word, last word) span, else rest"""
    for a, b in spans:
        if WF[a] - f0 - 2 <= lf <= WF[b] - f0 + 16: return TALK[(lf // 6) % len(TALK)]
    return rest


def vbg(eye, at, mood="night", well_at=(0, 8), board=False, damage=False, f=800, blur=1.6, flip=False, dark=1.0, warm=None):
    def fn():
        img = CS.village(Cam(eye, at, f=f), mood=mood, well_at=well_at, board=board, damage=damage)
        if flip: img = cv2.flip(img, 1)
        img = img * dark
        if warm is not None:                        # fire light from below
            y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
            img = img + np.array(D.C(warm), np.float32) * (y ** 2) * .55
        return cv2.GaussianBlur(img, (0, 0), blur)
    fn._p = (eye, at, mood, well_at, board, damage, f, blur, flip, dark, warm)
    return fn


def light(glow=(), core=(), vig=.28, bloom=(.8, .35, (1, .8, .55)), vig_col=(.06, .04, .12), sat=1.0):
    return lambda: dict(glow=list(glow), core=list(core), bloom=bloom, vig=vig, sat=sat, vig_col=vig_col)


# ------------------------------------------------------------------ looking UP the shaft from the bottom of the well
OX, OY, ORAD = 540, 450, 170                               # the opening (sky disc) on screen
def up_ring(k):
    s = 1 / (1 - .056 * k)
    return OX, OY + 95 * (s - 1), ORAD * s, ORAD * .9 * s, s
def up_bg(sky="night", board=False):
    def fn():
        p = Plane("#05030a"); rng = np.random.default_rng(11)
        dawn = sky == "dawn"
        cx, cy, rx, ry, _ = up_ring(0)                      # the sky disc
        if dawn:
            p.flat(ellipse(cx, cy, rx, ry), "#ffd89a"); p.flat(ellipse(cx - 20, cy - 30, rx * .8, ry * .7), "#8ab4e8", blur=26)
        else:
            p.flat(ellipse(cx, cy, rx, ry), "#1c2450"); p.flat(ellipse(cx - 30, cy + 40, rx * .9, ry * .7), "#2c3870", blur=30)
            for _ in range(14): p.flat(ellipse(cx + rng.uniform(-.8, .8) * rx, cy + rng.uniform(-.8, .8) * ry, 2.2, 2.2), "#f4f0ff")
            p.flat(ellipse(cx + 70, cy - 60, 34, 34), "#fff4d8"); p.flat(ellipse(cx + 70, cy - 60, 60, 60), "#fff4d8", alpha=.25, blur=16)
        if board:                                           # planks across the mouth, thin slits of light between them
            for j in range(5):
                x0 = cx - rx * 1.1 + j * rx * .45
                q = [(x0, cy - ry * 1.2), (x0 + rx * .41, cy - ry * 1.2), (x0 + rx * .41, cy + ry * 1.2), (x0, cy + ry * 1.2)]
                p.flat(poly(q), mix("#1a120c", "#2e2016", rng.uniform(0, 1)) if not dawn else mix("#3a2414", "#5a3a20", rng.uniform(0, 1)))
                p.ink(poly(q), 3)
        NK = 16
        for k in range(NK - 1, -1, -1):                     # courses of stone, nearest (biggest) first so the far ones sit on top
            cx0, cy0, rx0, ry0, s0 = up_ring(k + 1); cx1, cy1, rx1, ry1, s1 = up_ring(k)
            n = 22; off = (k % 2) * .5; lit = math.exp(-.17 * k) if not dawn else .35 + .65 * math.exp(-.12 * k)
            lit = .05 + lit * (.55 if not dawn else 1.0)
            ts = [2 * math.pi * (j + off + rng.uniform(-.1, .1)) / n for j in range(n + 1)]
            for t0, t1 in zip(ts[:-1], ts[1:]):
                q = [(cx0 + rx0 * math.cos(t0), cy0 + ry0 * math.sin(t0)), (cx0 + rx0 * math.cos(t1), cy0 + ry0 * math.sin(t1)),
                     (cx1 + rx1 * math.cos(t1), cy1 + ry1 * math.sin(t1)), (cx1 + rx1 * math.cos(t0), cy1 + ry1 * math.sin(t0))]
                base = mix("#6a5a6a", "#8a7a7a", rng.uniform(0, 1)) if not dawn else mix("#9a7a6a", "#c09a7a", rng.uniform(0, 1))
                tm = (t0 + t1) / 2
                c = mix("#030208", base, min(1, lit * (.75 + .25 * -math.sin(tm)) * rng.uniform(.85, 1.1)))
                p.flat(poly(q), c); p.ink(poly(q), max(2, min(9, 2.5 * s1)))
                if k > 3 and rng.random() < .12: p.flat(ellipse((q[0][0] + q[3][0]) / 2, (q[0][1] + q[3][1]) / 2, 14 * s1, 5 * s1), "#3a5a30", alpha=.8)
        q = [(-50, 1480), (1130, 1480), (1130, 1980), (-50, 1980)]      # the dry floor under the camera
        p.flat(spline([(-50, 1520), (300, 1470), (780, 1480), (1130, 1530), (1130, 1980), (-50, 1980)], t=.2), "#2a1e16" if not dawn else "#5a4030")
        for _ in range(40): p.flat(ellipse(rng.uniform(0, 1080), rng.uniform(1520, 1920), rng.uniform(8, 22), rng.uniform(4, 10)), mix("#3a2c22", "#6a5444", rng.uniform(0, 1)), alpha=.9)
        for _ in range(30):
            x, y = rng.uniform(0, 1080), rng.uniform(1500, 1900); a = rng.uniform(0, 3.14)
            p.stroke([(x, y), (x + 30 * math.cos(a), y + 12 * math.sin(a))], 3, 2, "#b08a40" if dawn else "#5a4420", taper=(0, 0))
        return D.compose([(p, {})], base=None)
    fn._p = ("up", sky, board, OX, OY, ORAD)
    return fn
def disc_mask():
    m = A.hole_mask(OX, OY, ORAD, ORAD * .9); return m
disc_mask._p = ("disc", OX, OY, ORAD)
LU, RDU = (0, -.85, .5), (0, -1, 0)
def rim_head(who, hx, hy, r, arm=None, cry=0.0, **spec):
    """someone leaning over the mouth of the well, seen from the bottom: the head (and a reaching arm) against the sky"""
    def fn(stt):
        mouth, bl = stt
        sp = dict(spec); sp["mouth"] = mouth; sp.setdefault("ears", False)
        if bl: sp["eyes"] = "closed"
        look = CS.LOOKS[who]; p = P(1.3)
        p.flat(ellipse(hx, hy - r * 1.1, r * 1.6, r * .9), look["col"])
        p.ink(ellipse(hx, hy - r * 1.1, r * 1.6, r * .9), ink_for(r))
        if arm: G.sleeve(p, (hx + r * .9, hy - r * .4), arm, look, LU, RDU, r * .3, ink=ink_for(r), bend=-.15)
        q = P(1.3); G.head_full(q, look, hx, hy, r, 0, -4, SP(**sp), LU, RDU, ink=ink_for(r))
        if cry: CS.tears(q, hx, hy, r, 0, -4, k=cry)
        G.over(p, q)
        return [A.clip_plane(silrim(p, RDU, .4, 6), disc_mask())]
    fn._p = ("rim", who, hx, hy, r, arm, cry, sorted(spec.items()))
    return fn                           # light falls from the opening
def up_light(dawn=False, k=1.0):
    col = (1, .85, .55) if dawn else (.7, .78, 1)
    return light(glow=[(OX, OY, 900 if dawn else 650, col, .7 * k if dawn else .45 * k, 1.6)], core=[(OX, OY, 200, col, .6 if dawn else .3)],
                 vig=.38, bloom=(.8, .4, col), vig_col=(.02, .02, .05))


def falling(c, f, x0, y0, x1, y1, s0, s1, n=4, period=50, seed=0):
    """bread falling (live): from (x0,y0) to (x1,y1), size s0 -> s1"""
    r_ = np.random.default_rng(seed)
    for k in range(n):
        ph = ((f + k * period / n) % period) / period; jx = r_.uniform(-40, 40)
        x, y = x0 + jx + (x1 + jx * .5 - x0 - jx) * ph, y0 + (y1 - y0) * ph * ph; s = s0 + (s1 - s0) * ph
        rr = skia.Rect.MakeXYWH(x - s, y - s * .62, 2 * s, 1.24 * s)
        c.save(); c.rotate(f * 4 + k * 70, x, y)
        c.drawOval(rr, skia.Paint(AntiAlias=True, Color=skia.Color4f(*D.C("#c88a40"), 1)))
        c.drawOval(skia.Rect.MakeXYWH(x - s * .6, y - s * .45, s * 1.0, s * .5), skia.Paint(AntiAlias=True, Color=skia.Color4f(*D.C("#f0c070"), 1)))
        c.drawOval(rr, skia.Paint(AntiAlias=True, Color=skia.Color4f(.18, .1, .08, 1), Style=skia.Paint.kStroke_Style, StrokeWidth=max(2, s * .16)))
        c.restore()


def grit(c, f, x0, y0, x1, y1, n=6, col=(.85, .75, .6)):
    for k in range(n):
        ph = ((f * .012 + k * .173) % 1); xs = x0 + k * (x1 - x0) / max(1, n - 1)
        c.drawCircle(xs + 20 * math.sin(k * 2.3), y0 + (y1 - y0) * ph, 2 + 2 * ph, skia.Paint(AntiAlias=True, Color=skia.Color4f(*col, .55 * (1 - abs(ph - .5) * 2) + .1)))


def rope_live(c, a, b, sag=0.0, w=13):
    pa = skia.Path(); pa.moveTo(*a); pa.quadTo((a[0] + b[0]) / 2 + sag, (a[1] + b[1]) / 2, *b)
    for ww, col in ((w + 11, (.13, .09, .1)), (w, (.69, .54, .32))):
        c.drawPath(pa, skia.Paint(AntiAlias=True, Color=skia.Color4f(*col, 1), Style=skia.Paint.kStroke_Style, StrokeWidth=ww, StrokeCap=skia.Paint.kRound_Cap))


def board_top(off):
    """the round plank lid over the well, seen from above (the shot-1 view), slid off to the right by off px"""
    def fn(_):
        p = P(1.2); rng = np.random.default_rng(4); cx = A.WX + off; cy = A.WY - 6; rx, ry = A.ORX - 40, A.ORY - 30
        lid = A.hole_mask(cx, cy, rx, ry)
        e = P(1.0); e.flat(ellipse(cx, cy + 26, rx, ry), "#2a1a10"); e.ink(ellipse(cx, cy + 26, rx, ry), 7)       # the lid's thickness
        q = P(1.2)
        for j in range(7):
            x0 = cx - rx + j * 2 * rx / 7; x1 = x0 + 2 * rx / 7
            pl = [(x0, cy - ry - 20), (x1, cy - ry - 20), (x1, cy + ry + 20), (x0, cy + ry + 20)]
            form(q, poly(pl), mix("#8a5c36", "#a8784a", rng.uniform(0, 1)), light=A.L1, shade="#4a2c18", core=.1, ink=5, R=6)
            for _ in range(3):
                yy = rng.uniform(cy - ry, cy + ry); q.stroke([(x0 + 16, yy), (x1 - 16, yy + rng.uniform(-5, 5))], 3, 2, "#5a361e", alpha=.5, taper=(.3, .3))
        for yy in (cy - ry * .45, cy + ry * .45):
            form(q, poly([(cx - rx, yy - 26), (cx + rx, yy - 26), (cx + rx, yy + 26), (cx - rx, yy + 26)]), "#6a4428", light=A.L1, shade="#2a160a", core=.1, ink=6, R=8)
            for xx in np.linspace(cx - rx * .8, cx + rx * .8, 7): q.flat(ellipse(xx, yy, 7, 7), "#2a2228")
        A.clip_plane(q, lid); q.ink(ellipse(cx, cy, rx, ry), 8)
        return [e, q]
    fn._p = ("lid", off)
    return fn


def top_parent(who="father", hands=((478, 1120), (585, 1100)), lean=0, mood="worried", mouth="frown", eyes="open", look=(-.3, .75)):
    def fn(stt):
        bl = stt
        sp = SP(eyes="closed" if bl else eyes, lid=.35, look=look, brows=mood, mouth=mouth, iris="#3a2418")
        hx, hy, r = 660, 600 + lean, 225
        p = CS.figure(who, hx, hy, r, -30, 34, sp, A.L1, A.RD1, arms=[dict(side=-1, hand=hands[0], bend=.22), dict(side=1, hand=hands[1], bend=.12)])
        keep = 1 - A.hole_mask(A.WX, A.WY, A.ORX, A.ORY); keep[:A.WY - A.ORY] = 1
        return [A.clip_plane(p, keep)]
    fn._p = (who, hands, lean, mood, mouth, eyes, look)
    return fn


def boy_top(face="o", look=(.3, -.7), arms_up=True, cry=0.0):
    def fn(stt):
        bl = stt
        sp = SP(eyes="closed" if bl else "open", lid=0, look=look, brows="worried", mouth=face, marks=("sweat",), iris="#4a3020")
        hx, hy, r = A.BOY1
        p = CS.figure("son", hx, hy, r, -15, 30, sp, A.L1, A.RD1, cry=cry, arms=[dict(side=-1, hand=A.BOY_HANDS[0], bend=-.3), dict(side=1, hand=A.BOY_HANDS[1], bend=.3)])
        fade = np.clip((hy + r * 1.5 - np.arange(H, dtype=np.float32)) / (r * .9), 0, 1)[:, None] * np.ones((1, W), np.float32)
        return [A.clip_plane(p, fade * A.hole_mask(A.WX, A.WY, A.IRX - 4, A.IRY - 4))]
    fn._p = (face, look, arms_up, cry)
    return fn


def s1bg(): return A.s1_bg()
s1bg._p = ("s1bg", "v7")
HAND_MID = ((A.BOY_HANDS[0][0] + A.BOY_HANDS[1][0]) / 2, (A.BOY_HANDS[0][1] + A.BOY_HANDS[1][1]) / 2)
def boy_map(sc):
    return A.VP[0] + (HAND_MID[0] - A.VP[0]) * sc, A.VP[1] + (HAND_MID[1] - A.VP[1]) * sc


def ring_top(_): return A.ring(True)
ring_top._p = ("rt",)
def ring_front(_): return A.ring(False)
ring_front._p = ("rf",)


# ================================================================== 2: from the bottom of the well, looking up: the father's head at the rim; he leaves
S2 = mk(2, up_bg("night"), up_light(), dict(
    fa=rim_head("father", 560, 360, 95, brows="angry", lid=.35, look=(0, .5), iris="#3a2418"),
    boy=per("son", 520, 1060, 230, 10, -20, LU, RDU, cry=.8, brows="worried", lid=0, look=(.05, -.95), marks=("sweat",), iris="#4a3020",
            arms=[dict(side=1, hand=(520 + 230 * 1.75, 1060 - 230 * 1.0), bend=-.2)])), dict(fa=("frown", False), boy=("o", False)), median=30)
def shot2(c, f, st):
    lf = st["lf"]; f0 = st["f0"]; gone = tw(lf, WF[18] - f0 - 6, 22)
    items = [("fa", ("frown", blink_on(st, "fa", f, f0, 40)), dict(dy=-170 * gone, alpha=1 - gone)),
             ("boy", ("open" if lf > WF[18] - f0 else "o", False), dict(dy=breath(f, 4, 80)))]
    frame(c, st, S2, items, drift=(0, 30), live=lambda c: grit(c, f, 420, 520, 660, 1500))


# ================================================================== 3: "The boy was only ten." alone at the bottom, hugging his knees
S3 = mk(3, up_bg("night"), up_light(k=.8), dict(
    boy=per("son", 540, 1000, 250, -12, -6, LU, RDU, cry=1.0, brows="worried", lid=.2, look=(-.3, -.2), iris="#4a3020",
            arms=[dict(side=-1, hand=(460, 1190), bend=-.4), dict(side=1, hand=(630, 1180), bend=.4)])), dict(boy=("frown", False)), median=30)
def shot3(c, f, st):
    items = [("boy", ("frown", blink_on(st, "by", f, st["f0"], 50)), dict(dy=breath(f, 4, 70), scale=1 + .02 * math.sin(f * .3) * (st["lf"] < 60)))]
    frame(c, st, S3, items, drift=(14, -20), live=lambda c: grit(c, f, 450, 520, 640, 1300, 4))


# ================================================================== 5: "He wouldn't listen." the father turns his face away; the mother small behind, crying
L5, RD5 = (-.6, -.4, .7), (-1, -.5, 0)
S5 = mk(5, vbg((-1, 1.4, -2), (1, 2.4, 10), well_at=(2, 7), blur=3.0), light(glow=[(150, 700, 700, (1, .6, .28), .5, 1.8)]), dict(
    mo=per("mother", 260, 760, 140, 35, -6, L5, RD5, cry=1.0, brows="worried", lid=0, look=(.6, 0), iris="#4a2a18", arms=[dict(side=1, hand=(400, 990), bend=-.3)]),
    fa=per("father", 640, 880, 280, 48, -8, L5, RD5, brows="angry", lid=.5, eyes="closed", look=(.6, 0), iris="#3a2418")), dict(mo=("open", False), fa=("flat", False)), median=34)
def shot5(c, f, st):
    lf = st["lf"]
    items = [("mo", (TALK[(lf // 6) % 6] if lf < 50 else "frown", False), dict(dy=breath(f, 3, 60))), ("fa", ("flat", False), dict(dy=breath(f, 2, 100), dx=lf * .15))]
    frame(c, st, S5, items, drift=(-24, 0), live=lambda c: motes(c, f, (40, 200, 1040, 1200), 20, 3, col=(1, .8, .5)))


# ================================================================== 6: "Soon the whole village had gathered." the crowd around the well, torches
L6, RD6 = (.0, -.6, .7), (0, -1, 0)
CROWD = (("man3", 330, 760, 115, 30, "worried", (1, 1)), ("man1", 790, 740, 112, -30, "angry", (-1, 1)),
         ("man2", 150, 1000, 175, 40, "worried", (1, 1)), ("woman1", 930, 1010, 170, -40, "worried", (-1, 1)))
def s6_crowd(stt):
    out = []
    for who, hx, hy, r, yaw, br, (side, tch) in CROWD:
        sp = SP(mouth="o" if stt else "flat", brows=br, lid=.1, look=(-.6 * side * -1 if False else (.5 if yaw > 0 else -.5), 0))
        tx = hx - side * r * 1.2
        arms = []
        if tch and r < 150:
            q = P(1.0); CS.torch(q, tx, hy + r * .55, r * 1.5, L6, RD6); out.append(q); arms = [dict(side=-side, hand=(tx, hy + r * .8), bend=.2 * side)]
        out.append(CS.figure(who, hx, hy, r, yaw, -6, sp, L6, RD6, arms=arms))
    return out
s6_crowd._p = (CROWD,)
S6 = mk(6, vbg((0, 2.2, -2), (0, 1.0, 9), well_at=(0, 7.5), blur=1.2), light(glow=[(540, 760, 700, (1, .6, .3), .5, 1.8)]), dict(
    fa=per("father", 540, 640, 80, 0, 0, L6, RD6, brows="angry", lid=.3, look=(0, .2)),
    crowd=s6_crowd), dict(fa=("flat", False), crowd=False), median=36)
def shot6(c, f, st):
    lf = st["lf"]
    items = [("fa", ("flat", False), dict(dy=breath(f, 2, 90))), ("crowd", lf > 50, dict(dy=breath(f, 3, 70)))]
    def live(c):
        for who, hx, hy, r, yaw, br, (side, tch) in CROWD:
            if r < 150: CS.flame(c, hx - side * r * 1.2, hy + r * .55 - r * 1.5 * 1.15, r * .38, f, hx)
        motes(c, f, (40, 300, 1040, 1100), 30, 7, col=(1, .7, .35), vy=-.8)
    frame(c, st, S6, items, drift=(0, -26), live=live)


# ================================================================== 8: "That's your own child!" a woman shouts, pointing down at the well
L8, RD8 = (.55, -.45, .7), (1, -.5, 0)
S8 = mk(8, vbg((0, .6, -6), (1, 3.6, 10), well_at=(5, 7), blur=2.6), light(glow=[(900, 520, 800, (1, .6, .26), .55, 1.8)]), dict(
    bk=per("man2", 820, 640, 130, -20, -8, L8, RD8, brows="angry", lid=.1, look=(-.4, 0)),
    wo=per("woman1", 470, 880, 250, 25, -10, L8, RD8, brows="angry", lid=.1, look=(.6, .3), marks=("sweat",),
           arms=[dict(side=1, hand=arc_hand((470 + 250, 880 + 375), 260, -30), bend=-.1)])), dict(bk=("grit", False), wo=("open", False)), median=36)
def shot8(c, f, st):
    lf = st["lf"]
    items = [("bk", ("grit", False), dict(dy=breath(f, 3, 60))), ("wo", (mouth_at(lf, st["f0"], [(47, 50)], "grit"), False), dict(dy=breath(f, 3, 50)))]
    frame(c, st, S8, items, drift=(18, 14), live=lambda c: motes(c, f, (40, 150, 1040, 1100), 30, 8, col=(1, .7, .35), vy=-.9))


# ================================================================== 9: "The father dragged a wooden board over the well" (the shot-1 view from above)
BOFF = [qz(560 * (1 - t), 1) for t in np.linspace(0, 1, 9)]
S9 = mk(9, s1bg, A.s1_light, dict(rt=ring_top, rf=ring_front,
        **{"fa%d" % k: top_parent(hands=((min(900, A.WX + o - 380), 1150 - 0), (min(980, A.WX + o - 270), 1140)), lean=20, mood="angry", mouth="grit", look=(.2, .7)) for k, o in enumerate(BOFF)},
        **{"bd%d" % k: board_top(o) for k, o in enumerate(BOFF)}),
        dict(fa0=False, rt=0, rf=0, bd0=0), median=34)
def shot9(c, f, st):
    lf = st["lf"]; t = tw(lf, WF[53] - st["f0"], 70); k = int(round(t * 8))
    items = [("fa%d" % k, blink_on(st, "fa", f, st["f0"], 50)), ("rt", 0), ("rf", 0), ("bd%d" % k, 0)]
    frame(c, st, S9, items, drift=(-10, 24), live=lambda c: (CS.flame(c, 130, 1290, 36, f), motes(c, f, (40, 900, 700, 1500), 20, 1, col=(1, .8, .5))))


# ================================================================== 10: "and said only this," the father faces the crowd
L10, RD10 = (-.5, -.5, .7), (-1, -.6, 0)
S10 = mk(10, vbg((0, 1.5, -1), (0, 2.3, 10), well_at=(0, 4.5), board=True, blur=2.4), light(glow=[(900, 760, 700, (1, .6, .28), .5, 1.8), (120, 300, 500, (.7, .75, 1), .3, 1.8)]), dict(
    fa=per("father", 540, 820, 250, -8, -6, L10, RD10, brows="angry", lid=.35, look=(0, 0), iris="#3a2418")), dict(fa=("flat", False)), median=34)
def shot10(c, f, st):
    lf = st["lf"]
    items = [("fa", ("flat", blink_on(st, "fa", f, st["f0"], 30)), dict(dy=breath(f, 2, 90)))]
    frame(c, st, S10, items, drift=(0, -24), live=lambda c: motes(c, f, (40, 200, 1040, 1200), 20, 9, col=(1, .8, .5)))


# ================================================================== 11: "Hide your children." low angle, one finger up
L11, RD11 = (-.5, -.6, .6), (-1, -.7, 0)
S11 = mk(11, vbg((0, .3, -1), (0, 3.4, 10), well_at=(1.2, 3.5), blur=2.0, dark=.8), light(glow=[(140, 260, 700, (.7, .75, 1), .4, 1.8)], vig=.34, vig_col=(.02, .02, .08)), dict(
    fa=per("father", 600, 820, 270, -18, -22, L11, RD11, brows="angry", lid=.4, look=(-.2, .1), iris="#3a2418",
           arms=[dict(side=-1, hand=(250, 640), bend=-.3)])), dict(fa=("talk", False)), median=30)
def shot11(c, f, st):
    lf = st["lf"]
    items = [("fa", (mouth_at(lf, st["f0"], [(64, 66)], "flat"), False), dict(dy=breath(f, 2, 90)))]
    frame(c, st, S11, items, drift=(0, 30), live=lambda c: motes(c, f, (40, 100, 1040, 1500), 16, 10, col=(.8, .85, 1), k=.4))


# ================================================================== hills under the moon (12, 26, 36)
def hills_bg(mood="night"):
    def fn():
        night = mood != "dawn"
        img = CS.sky("#0a0c24", "#2a2448", "#6a2a30", .5) if night else CS.sky("#4a4a8a", "#e08a5a", "#ffd890", .5)
        p = Plane()
        if night:
            CS.stars(p, 70, 3, 700)
            p.flat(ellipse(720, 760, 150, 150), "#fff0d0"); p.flat(ellipse(720, 760, 260, 260), "#fff0d0", alpha=.18, blur=30)
        else:
            p.flat(ellipse(300, 1000, 160, 160), "#fff4c0"); p.flat(ellipse(300, 1000, 320, 320), "#ffe0a0", alpha=.3, blur=40)
        cols = (("#2a2040", "#1a1430", "#0e0a1a", "#07050c") if night else ("#a07a8a", "#7a5a70", "#4a3448", "#2a1e2a"))
        rng = np.random.default_rng(2)
        for j, (base, col) in enumerate(zip((860, 960, 1060, 1200), cols)):
            xs = np.linspace(-60, 1140, 13); ys = [base + rng.uniform(-60, 60) - 90 * math.sin(x / 300 + j) for x in xs]
            p.flat(spline(list(zip(xs, ys)) + [(1140, 1980), (-60, 1980)], t=.25), col)
        if not night:
            for k in range(3): p.flat(ellipse(780 + k * 70, 1050 - k * 140, 50 + k * 30, 40 + k * 26), "#3a2a30", alpha=.35 - k * .08, blur=12)
        return D.compose([(p, {})], base=img)
    fn._p = ("hills", mood)
    return fn


def horse(c, x, y, s, f, ph=0.0, col=(.04, .03, .06), rim=(1, .85, .7)):
    """a galloping horse and rider, in silhouette facing left; legs cycle with f"""
    pt = lambda u, v: (x + u * s, y + v * s)
    paint = skia.Paint(AntiAlias=True, Color=skia.Color4f(*col, 1))
    rimp = skia.Paint(AntiAlias=True, Color=skia.Color4f(*rim, .9), Style=skia.Paint.kStroke_Style, StrokeWidth=max(1.5, s * .025))
    b = skia.Path(); b.moveTo(*pt(-.45, -.05))
    b.cubicTo(*pt(-.4, -.28), *pt(.35, -.32), *pt(.5, -.12)); b.cubicTo(*pt(.58, .05), *pt(.4, .14), *pt(.2, .12))
    b.lineTo(*pt(-.3, .12)); b.cubicTo(*pt(-.45, .1), *pt(-.5, .02), *pt(-.45, -.05)); b.close()
    nk = skia.Path(); nk.moveTo(*pt(-.3, -.15)); nk.lineTo(*pt(-.55, -.55)); nk.lineTo(*pt(-.68, -.58)); nk.lineTo(*pt(-.86, -.38))
    nk.lineTo(*pt(-.8, -.32)); nk.lineTo(*pt(-.62, -.4)); nk.lineTo(*pt(-.42, .02)); nk.close()
    tl = skia.Path(); tl.moveTo(*pt(.48, -.15)); tl.cubicTo(*pt(.7, -.2), *pt(.75, .05), *pt(.72, .25)); tl.lineTo(*pt(.62, .1)); tl.cubicTo(*pt(.6, -.05), *pt(.55, -.08), *pt(.48, -.08)); tl.close()
    for pth in (b, nk, tl): c.drawPath(pth, paint)
    g = (f * .35 + ph)
    legs = [(-.32, .0), (-.2, 1.6), (.3, 3.1), (.42, 4.6)]
    for u, o in legs:
        a = .55 * math.sin(g + o); top = pt(u, .08); kn = (top[0] + math.sin(a) * s * .2, top[1] + math.cos(a) * s * .2)
        a2 = a + .5 * math.sin(g + o + 1.2); ft = (kn[0] + math.sin(a2) * s * .2, kn[1] + math.cos(abs(a2)) * s * .2)
        lp = skia.Paint(AntiAlias=True, Color=skia.Color4f(*col, 1), Style=skia.Paint.kStroke_Style, StrokeWidth=s * .07, StrokeCap=skia.Paint.kRound_Cap)
        pa = skia.Path(); pa.moveTo(*top); pa.lineTo(*kn); pa.lineTo(*ft); c.drawPath(pa, lp)
    c.drawOval(skia.Rect.MakeXYWH(*pt(-.12, -.62), .26 * s, .36 * s), paint)          # rider
    c.drawCircle(*pt(.0, -.72), .12 * s, paint)
    cp = skia.Path(); cp.moveTo(*pt(.05, -.6)); cp.cubicTo(*pt(.3, -.55), *pt(.45, -.4), *pt(.55, -.3)); cp.lineTo(*pt(.1, -.35)); cp.close(); c.drawPath(cp, paint)
    tp = skia.Paint(AntiAlias=True, Color=skia.Color4f(*col, 1), Style=skia.Paint.kStroke_Style, StrokeWidth=s * .035)
    c.drawLine(*pt(-.08, -.5), *pt(-.22, -1.0), tp)
    for pth in (b, nk): c.drawPath(pth, rimp)
    c.drawCircle(*pt(.0, -.72), .12 * s, rimp)
    CS.flame(c, *pt(-.22, -1.0), s * .09, f, ph)


# ================================================================== 12: "Dangerous days are coming." the father looks at the dark hills
L12, RD12 = (.6, -.4, .7), (1, -.6, 0)
S12 = mk(12, hills_bg("night"), light(glow=[(720, 760, 800, (1, .85, .7), .45, 1.8), (540, 1100, 900, (.9, .3, .2), .25, 1.8)], vig=.34, vig_col=(.04, .02, .06)), dict(
    fa=per("father", 300, 1060, 230, 55, -6, L12, RD12, brows="angry", lid=.45, look=(.9, -.1), iris="#3a2418")), dict(fa=("flat", False)), median=30)
def shot12(c, f, st):
    items = [("fa", ("flat", blink_on(st, "fa", f, st["f0"], 50)), dict(dy=breath(f, 2, 90)))]
    frame(c, st, S12, items, drift=(30, 0), live=lambda c: motes(c, f, (40, 100, 1040, 1100), 16, 12, col=(1, .6, .5), k=.35))


# ================================================================== 13: "They thought he'd lost his mind." two villagers whisper; one circles a finger by his temple
L13, RD13 = (.4, -.5, .7), (1, -.6, 0)
CUCKOO = [(qz(330 - 215 + 35 * math.cos(a), 1), qz(880 - 120 + 35 * math.sin(a), 1)) for a in np.linspace(0, 2 * math.pi, 7)[:-1]]
S13 = mk(13, vbg((2, 1.5, -2), (-1, 2.2, 10), well_at=(-3, 8), board=True, blur=2.8), light(glow=[(900, 600, 700, (1, .6, .28), .45, 1.8)]), dict(
    wo=per("woman1", 790, 920, 200, -25, -6, L13, RD13, brows="raised", lid=.3, look=(-.6, 0)),
    **{"m%d" % k: per("man2", 330, 880, 210, 28, -6, L13, RD13, brows="raised", lid=.35, look=(.7, 0), arms=[dict(side=-1, hand=h, bend=.35)]) for k, h in enumerate(CUCKOO)}),
    dict(wo=("smirk", False), m0=("smirk", False)), median=36)
def shot13(c, f, st):
    lf = st["lf"]; k = (lf // 5) % 6
    items = [("wo", ("smirk" if lf < 40 else "o", blink_on(st, "wo", f, st["f0"], 30)), dict(dy=breath(f, 3, 70))), ("m%d" % k, (mouth_at(lf, st["f0"], [(71, 76)], "smirk"), False), dict(dy=breath(f, 3, 80)))]
    frame(c, st, S13, items, drift=(-24, 0))


# ================================================================== 14: "The first night, he dropped bread into the dark" (from above, the board half open)
S14 = mk(14, s1bg, A.s1_light, dict(rt=ring_top, rf=ring_front, bd=board_top(560),
        fa=top_parent(hands=((470, 1250), (650, 1110)), lean=30, mood="worried", mouth="flat", look=(-.2, .8)),
        boy=boy_top("o", cry=0)), dict(fa=False, rt=0, rf=0, bd=0, boy=False), median=34)
def shot14(c, f, st):
    lf = st["lf"]
    items = [("fa", blink_on(st, "fa", f, st["f0"], 40)), ("rt", 0), ("boy", False, dict(scale=.3, about=A.VP, rot=2 * math.sin(f * .05))), ("rf", 0), ("bd", 0)]
    def live(c):
        if lf > WF[81] - st["f0"] - 6: falling(c, f - st["f0"], 470, 1290, A.VP[0], A.VP[1] - 120, 26, 7, n=3, period=60)
        CS.flame(c, 130, 1290, 36, f); motes(c, f, (40, 900, 700, 1500), 20, 1, col=(1, .8, .5))
    frame(c, st, S14, items, drift=(-10, 24), live=live)


# ================================================================== 15: "like he was feeding fish." from the bottom: bread rains down, the boy catches it
S15 = mk(15, up_bg("night"), up_light(), dict(
    fa=rim_head("father", 540, 360, 95, arm=(500, 500), brows="calm", lid=.3, look=(0, .5), iris="#3a2418"),
    boy=per("son", 540, 1080, 230, -6, -20, LU, RDU, brows="raised", lid=0, look=(0, -.95), iris="#4a3020",
            arms=[dict(side=-1, hand=(400, 760), bend=-.3), dict(side=1, hand=(690, 760), bend=.3)])), dict(fa=("flat", False), boy=("o", False)), median=30)
def shot15(c, f, st):
    lf = st["lf"]
    items = [("fa", ("flat", False), dict(dy=breath(f, 2, 60))), ("boy", ("o" if (lf // 20) % 2 else "open", False), dict(dy=breath(f, 4, 50)))]
    frame(c, st, S15, items, drift=(0, 24), live=lambda c: falling(c, lf, 520, 470, 545, 760, 8, 34, n=4, period=36, seed=3))


# ================================================================== 16: "The second night," the board is shut; moonlight through the slits; the boy looks up
S16 = mk(16, up_bg("night", board=True), up_light(k=.6), dict(
    boy=per("son", 540, 1060, 230, 12, -20, LU, RDU, cry=.8, brows="worried", lid=.1, look=(0, -.95), iris="#4a3020",
            arms=[dict(side=-1, hand=(420, 1260), bend=-.4)])), dict(boy=("frown", False)), median=28)
def shot16(c, f, st):
    lf = st["lf"]
    items = [("boy", ("open" if lf > WF[96] - st["f0"] else "frown", blink_on(st, "by", f, st["f0"], 40)), dict(dy=breath(f, 4, 60)))]
    frame(c, st, S16, items, drift=(0, 28), live=lambda c: grit(c, f, 440, 520, 640, 1500, 4, (.7, .75, .9)))


# ================================================================== 17: "Father, please let me out!" close, shouting up, one hand reaching
S17 = mk(17, up_bg("night", board=True), up_light(k=.6), dict(
    boy=per("son", 470, 980, 300, -14, -26, LU, RDU, cry=1.2, brows="worried", lid=0, look=(.1, -.95), iris="#4a3020", marks=("sweat",),
            arms=[dict(side=1, hand=(470 + 300 * 1.6, 980 - 300 * .95), bend=-.2)])), dict(boy=("open", False)), median=28)
def shot17(c, f, st):
    lf = st["lf"]
    items = [("boy", (mouth_at(lf, st["f0"], [(97, 101)], "open"), False), dict(dy=breath(f, 4, 40), dx=3 * math.sin(f * .9) * (lf < 100)))]
    frame(c, st, S17, items, drift=(0, 34))


# ================================================================== 18: "The father whispered, not a sound." kneeling by the board, a finger at his lips
L18, RD18 = (-.5, -.4, .7), (-1, -.5, 0)
def s18_board(_):
    p = P(1.2); rng = np.random.default_rng(6)
    for j in range(7):
        x0 = -40 + j * 175
        q = [(x0, 1500), (x0 + 168, 1500), (x0 + 190, 1980), (x0 + 14, 1980)]
        form(p, poly(q), mix("#5a3a22", "#7a5232", rng.uniform(0, 1)), light=L18, shade="#2a1a10", core=.1, ink=8, R=10)
    return [p]
s18_board._p = ("b18",)
S18 = mk(18, vbg((0, 1.0, -1), (0, 2.0, 10), well_at=(0, 3), blur=3.0, dark=.8), light(glow=[(130, 300, 700, (.7, .75, 1), .35, 1.8), (900, 1500, 700, (.9, .7, .5), .2, 1.8)], vig=.34, vig_col=(.02, .02, .08)), dict(
    bd=s18_board,
    fa=per("father", 560, 860, 270, -20, 18, L18, RD18, brows="worried", lid=.45, look=(-.2, .5), iris="#3a2418",
           arms=[dict(side=-1, hand=(500, 1040), bend=-.45)])), dict(bd=0, fa=("o", False)), median=30)
def shot18(c, f, st):
    lf = st["lf"]
    items = [("bd", 0), ("fa", (mouth_at(lf, st["f0"], [(105, 107)], "flat") if lf > WF[105] - st["f0"] - 2 else "flat", blink_on(st, "fa", f, st["f0"], 30)), dict(dy=breath(f, 2, 100)))]
    frame(c, st, S18, items, drift=(-18, 10))


# ================================================================== 19, 20: the mother screams at him
L19, RD19 = (-.6, -.4, .7), (-1, -.5, 0)
S19 = mk(19, vbg((1.5, 1.2, -3), (-1.5, 2.6, 10), well_at=(-1.6, 9), board=True, blur=2.6), light(glow=[(90, 640, 700, (1, .6, .28), .5, 1.8)]), dict(
    mo=per("mother", 520, 860, 270, 20, -8, L19, RD19, cry=1.3, brows="angry", lid=0, look=(.5, 0), iris="#4a2a18", marks=("sweat",),
           arms=[dict(side=-1, hand=(330, 1250), bend=.3), dict(side=1, hand=(740, 1250), bend=-.3)])), dict(mo=("open", False)), median=34)
def shot19(c, f, st):
    lf = st["lf"]
    items = [("mo", (mouth_at(lf, st["f0"], [(110, 110), (111, 114)], "grit"), False), dict(dy=breath(f, 4, 40)))]
    frame(c, st, S19, items, drift=(16, -16), live=lambda c: motes(c, f, (40, 200, 1040, 1200), 20, 2, col=(1, .8, .5)))
S20 = mk(20, vbg((1.5, 1.2, -3), (-1.5, 2.6, 10), well_at=(-1.6, 9), board=True, blur=3.2), light(glow=[(90, 640, 700, (1, .6, .28), .5, 1.8)]), dict(
    fa=per("father", 960, 980, 260, -60, -4, L19, RD19, brows="angry", lid=.4, look=(-.8, 0)),
    mo=per("mother", 380, 820, 300, 26, -10, L19, RD19, cry=1.4, brows="angry", lid=0, look=(.8, 0), iris="#4a2a18",
           arms=[dict(side=1, hand=arc_hand((380 + 300, 820 + 450), 280, -8), bend=-.1)])), dict(fa=("flat", False), mo=("open", False)), median=34)
def shot20(c, f, st):
    lf = st["lf"]
    items = [("fa", ("flat", False), dict(dy=breath(f, 2, 90))), ("mo", (mouth_at(lf, st["f0"], [(115, 117)], "grit"), False), dict(dy=breath(f, 4, 40), scale=1 + .04 * tw(lf, 8, 8), about=(380, 820)))]
    frame(c, st, S20, items, drift=(-16, 10))


# ================================================================== 21: "The third night, she crept out with a rope." looking back over her shoulder
L21, RD21 = (-.5, -.5, .7), (-1, -.6, 0)
def s21_coil(_):
    p = P(1.2)
    for k in range(5): p.stroke(list(zip(560 + 120 * np.cos(np.linspace(0, 6.4, 40)) + k * 4, 1180 + 70 * np.sin(np.linspace(0, 6.4, 40)) + k * 6)), 16, 16, "#b08a52", taper=(0, 0))
    for k in range(5): p.ink(ellipse(560 + k * 4, 1180 + k * 6, 120, 70), 3)
    return [p]
s21_coil._p = ("coil",)
S21 = mk(21, vbg((-2, 1.2, -1), (1, 2.0, 10), well_at=(2.5, 6), board=True, blur=2.4, dark=.75), light(glow=[(130, 260, 700, (.7, .75, 1), .4, 1.8)], vig=.36, vig_col=(.02, .02, .08)), dict(
    mo=per("mother", 540, 860, 240, -55, 6, L21, RD21, brows="worried", lid=.1, look=(-.9, 0), iris="#4a2a18", marks=("sweat",),
           arms=[dict(side=-1, hand=(450, 1200), bend=-.3), dict(side=1, hand=(680, 1200), bend=.3)]),
    coil=s21_coil), dict(mo=("flat", False), coil=0), median=28)
def shot21(c, f, st):
    lf = st["lf"]; dx = -60 * lf / 160; bob = -10 * abs(math.sin(lf * .1))
    items = [("mo", ("flat" if lf < 80 else "o", blink_on(st, "mo", f, st["f0"], 50)), dict(dx=dx, dy=bob)), ("coil", 0, dict(dx=dx, dy=bob))]
    frame(c, st, S21, items, drift=(-20, 0), live=lambda c: motes(c, f, (40, 100, 1040, 1500), 16, 13, col=(.8, .85, 1), k=.35))


# ================================================================== 22: "The boy grabbed it and began to climb." from above, the mother at the rim, the boy coming up
S22 = mk(22, s1bg, A.s1_light, dict(rt=ring_top, rf=ring_front,
        mo=top_parent("mother", hands=((478, 1120), (585, 1100)), lean=10, mood="worried", mouth="o", look=(-.3, .8)),
        boy=boy_top("grit", look=(.2, -.8), cry=.5)), dict(mo=False, rt=0, rf=0, boy=False), median=34)
def shot22(c, f, st):
    lf = st["lf"]; up = tw(lf, WF[132] - st["f0"] - 10, 90)
    sc = .32 + .4 * up
    hx2, hy2 = boy_map(sc)
    items = [("mo", blink_on(st, "mo", f, st["f0"], 40)), ("rt", 0), ("boy", False, dict(scale=sc, about=A.VP, rot=3 * math.sin(lf * .12))), ("rf", 0)]
    def live(c):
        rope_live(c, (478, 1130), (hx2, hy2 - 10 * sc)); rope_live(c, (hx2, hy2 + 10), (hx2 + 10, A.VP[1] - 30), w=int(6 + 6 * sc))
        CS.flame(c, 130, 1290, 36, f); motes(c, f, (40, 900, 700, 1500), 20, 1, col=(1, .8, .5))
    frame(c, st, S22, items, drift=(-10, 24), live=live)


# ================================================================== 23: "Then his father stepped out of the dark" moonlight finds him
L23, RD23 = (-.6, -.5, .6), (-1, -.6, 0)
S23 = mk(23, vbg((0, .4, -1), (-1, 3.4, 10), well_at=(1.2, 3.5), f=700, flip=True, blur=2.4, dark=.45), light(glow=[(100, 220, 700, (.7, .75, 1), .4, 1.8)], vig=.5, vig_col=(.0, .0, .03)), dict(
    fa=per("father", 600, 880, 280, -26, -14, L23, RD23, brows="angry", lid=.5, look=(-.5, -.1), iris="#3a2418")), dict(fa=("flat", False)), median=24)
def shot23(c, f, st):
    lf = st["lf"]; t = tw(lf, WF[138] - st["f0"] - 4, 30)
    items = [("fa", ("flat", False), dict(dx=-60 * (1 - t), dy=breath(f, 2, 90)))]
    def live(c):
        c.drawRect(skia.Rect.MakeXYWH(-200, -200, W + 400, H + 400), skia.Paint(Color=skia.Color4f(0, 0, .02, .72 * (1 - t))))
        motes(c, f, (40, 100, 1040, 1500), 14, 14, col=(.8, .85, 1), k=.35)
    frame(c, st, S23, items, drift=(-10, 24), live=live)


# ================================================================== 25: "That same night," back at the bottom, the boy in the dark
S25 = mk(25, up_bg("night", board=True), up_light(k=.45), dict(
    boy=per("son", 520, 1100, 230, -14, -14, LU, RDU, cry=1.2, brows="worried", lid=.15, look=(.1, -.6), iris="#4a3020",
            arms=[dict(side=-1, hand=(450, 1200), bend=-.4), dict(side=1, hand=(620, 1190), bend=.4)])), dict(boy=("frown", False)), median=26)
def shot25(c, f, st):
    items = [("boy", ("frown", blink_on(st, "by", f, st["f0"], 40)), dict(dy=breath(f, 4, 60)))]
    frame(c, st, S25, items, drift=(0, 26))


# ================================================================== 26: "horsemen came down from the hills." riders with torches across the moon
L26, RD26 = (0, -.5, .7), (0, -1, 0)
S26 = mk(26, hills_bg("night"), light(glow=[(720, 760, 900, (1, .85, .7), .5, 1.8)], vig=.32, vig_col=(.04, .02, .06)), dict(
    ), dict(), median=28)
RIDERS = [(0, 880, 210, 0), (260, 950, 185, 1.3), (520, 1000, 165, 2.4), (-300, 1060, 240, 3.1), (760, 1040, 150, .7)]
def shot26(c, f, st):
    lf = st["lf"]
    def live(c):
        for x0, y0, s, ph in RIDERS:
            x = 1250 + x0 - 6.5 * lf; y = y0 + .3 * lf
            horse(c, x, y + 6 * abs(math.sin(f * .35 + ph)), s, f, ph)
    items = []
    frame(c, st, S26, items, drift=(-24, 0), live=live)


# ================================================================== 27: "Screams filled the village." fire, people running
L27, RD27 = (.2, .5, .7), (0, 1, 0)
S27 = mk(27, vbg((0, 1.6, -2), (0, 2.4, 10), well_at=(0, 8), damage=True, blur=2.2, dark=.8, warm="#ff6a20"),
         light(glow=[(540, 1100, 1000, (1, .5, .2), .7, 1.8), (200, 700, 500, (1, .5, .2), .4, 1.8), (900, 650, 500, (1, .5, .2), .4, 1.8)], vig=.3, vig_col=(.12, .03, .02)), dict(
    m3=per("man1", 280, 760, 150, 40, -4, L27, RD27, brows="worried", lid=0, look=(.8, 0), marks=("sweat",), arms=[dict(side=1, hand=(470, 960), bend=-.3)]),
    wo=per("woman1", 640, 960, 270, -15, -8, L27, RD27, brows="worried", lid=0, look=(-.2, -.2), marks=("sweat",),
           arms=[dict(side=-1, hand=(300, 760), bend=-.3), dict(side=1, hand=(980, 760), bend=.3)])), dict(m3=("open", False), wo=("open", False)), median=34)
def shot27(c, f, st):
    lf = st["lf"]
    items = [("m3", ("open", False), dict(dx=-3 * lf, dy=-8 * abs(math.sin(lf * .25)))), ("wo", ("open" if (lf // 8) % 3 else "o", False), dict(dy=breath(f, 4, 30)))]
    def live(c):
        for x, y, s in ((130, 560, 70), (930, 520, 80), (420, 470, 50), (760, 430, 45), (40, 900, 60), (1030, 880, 66)): CS.flame(c, x, y, s, f, x)
        motes(c, f, (0, 200, 1080, 1500), 50, 15, col=(1, .6, .25), vy=-2.2, k=.7)
    frame(c, st, S27, items, drift=(20, 10), live=live)


# ================================================================== 28: "By morning," the village at dawn, emptied, smoke rising
L28, RD28 = (-.6, -.45, .7), (-1, -.6, 0)
S28 = mk(28, vbg((1, 3.0, -4), (-.5, 1.4, 10), mood="dawn", well_at=(0, 6), board=True, damage=True, blur=1.2), light(glow=[(330, 600, 1000, (1, .7, .4), .5, 1.8)], vig=.22, vig_col=(.08, .05, .12)), dict(
    wo=per("woman1", 760, 960, 150, -20, -6, L28, RD28, cry=1.0, brows="worried", lid=.3, look=(-.4, .3))), dict(wo=("frown", False)), median=44)
def shot28(c, f, st):
    items = [("wo", ("frown", blink_on(st, "wo", f, st["f0"], 50)), dict(dy=breath(f, 3, 70)))]
    frame(c, st, S28, items, drift=(-30, 0), live=lambda c: motes(c, f, (40, 200, 1040, 1300), 26, 16, col=(.9, .8, .7), vy=-.6))


# ================================================================== 29: "every young boy," the grieving: a man holds a weeping woman
S29 = mk(29, vbg((1, 1.4, -2), (-.5, 2.2, 10), mood="dawn", well_at=(2.5, 5), board=True, damage=True, blur=3.0), light(glow=[(330, 700, 1000, (1, .7, .4), .5, 1.8)], vig=.22, vig_col=(.08, .05, .12)), dict(
    m2=per("man2", 330, 800, 210, 30, -4, L28, RD28, cry=.8, brows="worried", lid=.4, look=(.5, .3), arms=[dict(side=1, hand=(700, 1080), bend=-.3)]),
    wo=per("woman1", 700, 960, 230, -25, 6, L28, RD28, cry=1.4, brows="worried", lid=0, eyes="closed", look=(0, 0))), dict(m2=("frown", False), wo=("open", False)), median=44)
def shot29(c, f, st):
    lf = st["lf"]
    items = [("wo", ("open" if (lf // 14) % 2 else "frown", False), dict(dy=breath(f, 4, 40))), ("m2", ("frown", blink_on(st, "m2", f, st["f0"], 50)), dict(dy=breath(f, 3, 60)))]
    frame(c, st, S29, items, drift=(20, -10))


# ================================================================== 30: "every boy but one." under the board, dawn light through the slits: the one boy left
S30 = mk(30, up_bg("dawn", board=True), up_light(dawn=True, k=.5), dict(
    boy=per("son", 540, 1080, 240, -10, -12, LU, RDU, cry=.6, brows="worried", lid=.1, look=(0, -.8), iris="#4a3020",
            arms=[dict(side=-1, hand=(460, 1270), bend=-.4), dict(side=1, hand=(630, 1270), bend=.4)])), dict(boy=("flat", False)), median=34)
def shot30(c, f, st):
    items = [("boy", ("flat", blink_on(st, "by", f, st["f0"], 40)), dict(dy=breath(f, 4, 70)))]
    frame(c, st, S30, items, drift=(0, 24), live=lambda c: grit(c, f, 450, 520, 640, 1400, 6, (1, .9, .6)))


# ================================================================== 31: "The father pulled away the board, reached down" light floods the shaft
def s31_board(off):
    def fn(_):
        p = P(1.0); rng = np.random.default_rng(8)
        for j in range(5):
            x0 = OX - ORAD * 1.1 + j * ORAD * .45 + off
            q = [(x0, OY - ORAD * 1.1), (x0 + ORAD * .41, OY - ORAD * 1.1), (x0 + ORAD * .41, OY + ORAD * 1.1), (x0, OY + ORAD * 1.1)]
            p.flat(poly(q), mix("#3a2414", "#5a3a20", rng.uniform(0, 1))); p.ink(poly(q), 3)
        return [A.clip_plane(p, disc_mask())]
    fn._p = ("b31", off)
    return fn
L31 = dict(
    fa=rim_head("father", 540, 370, 100, arm=(600, 590), cry=.8, eyes="happy", brows="worried", lid=0, look=(0, .5), iris="#3a2418"),
    boy=per("son", 520, 1060, 230, 8, -22, LU, RDU, cry=1.0, brows="worried", lid=0, look=(0, -.95), iris="#4a3020",
            arms=[dict(side=1, hand=(520 + 230 * 1.75, 1060 - 230 * 1.0), bend=-.2)]))
for _k in range(6): L31["b%d" % _k] = s31_board(_k * 70)
S31 = mk(31, up_bg("dawn"), up_light(dawn=True), L31, dict(fa=("o", False), boy=("o", False)), median=40)
def shot31(c, f, st):
    lf = st["lf"]; f0 = st["f0"]; t = tw(lf, 0, 40); k = int(round(t * 6))
    reach = tw(lf, WF[178] - f0 - 4, 30)
    items = [("fa", ("smile", False), dict(dy=-30 * (1 - tw(lf, 20, 30)), alpha=tw(lf, 20, 24)))]
    if k < 6: items.append(("b%d" % k, 0))
    items.append(("boy", ("open" if reach > .5 else "o", False), dict(dy=breath(f, 4, 60))))
    frame(c, st, S31, items, drift=(0, 24), live=lambda c: grit(c, f, 450, 520, 640, 1400, 8, (1, .9, .6)))


# ================================================================== 33: "and his mother finally understood." dawn, hands at her heart
L33, RD33 = (-.6, -.45, .7), (-1, -.6, 0)
S33 = mk(33, vbg((1, 1.4, -2), (-.5, 2.2, 10), mood="dawn", well_at=(2.5, 5), damage=True, blur=3.0), light(core=[(300, 600, 220, (1, .85, .55), .4)], glow=[(300, 600, 1000, (1, .7, .4), .5, 1.8)], vig=.2, vig_col=(.08, .05, .12)), dict(
    mo=per("mother", 560, 840, 270, -16, -6, L33, RD33, cry=1.2, brows="worried", lid=0, look=(-.3, -.1), iris="#4a2a18",
           arms=[dict(side=-1, hand=(500, 1230), bend=-.35), dict(side=1, hand=(610, 1250), bend=.35)])), dict(mo=("o", False)), median=46)
def shot33(c, f, st):
    lf = st["lf"]
    items = [("mo", ("o" if lf < 70 else "smile", blink_on(st, "mo", f, st["f0"], 60)), dict(dy=breath(f, 3, 80)))]
    frame(c, st, S33, items, drift=(0, -24), live=lambda c: motes(c, f, (40, 200, 1040, 1300), 26, 17, col=(1, .9, .6)))


# ================================================================== 34: "Not all strictness is love," the father, quiet, dawn behind
S34 = mk(34, vbg((-1, 1.4, -2), (1, 2.4, 10), mood="dawn", well_at=(2, 7), damage=True, blur=3.2), light(core=[(800, 500, 220, (1, .85, .55), .4)], glow=[(800, 500, 1000, (1, .7, .4), .5, 1.8)], vig=.22, vig_col=(.08, .05, .12)), dict(
    fa=per("father", 480, 860, 270, 16, -4, (.6, -.45, .7), (1, -.6, 0), brows="calm", lid=.4, look=(.3, .2), iris="#3a2418")), dict(fa=("flat", False)), median=44)
def shot34(c, f, st):
    lf = st["lf"]
    items = [("fa", ("flat" if lf < 70 else "smile", blink_on(st, "fa", f, st["f0"], 40)), dict(dy=breath(f, 2, 90)))]
    frame(c, st, S34, items, drift=(-24, 0), live=lambda c: motes(c, f, (40, 200, 1040, 1300), 22, 18, col=(1, .9, .6)))


# ================================================================== 35: "but sometimes the no you hated most" the father wags a finger; the son sulks
L35, RD35 = (-.6, -.45, .7), (-1, -.6, 0)
WAG = [(qz(720 + 40 * math.sin(a), 1), 560) for a in np.linspace(0, 2 * math.pi, 7)[:-1]]
S35 = mk(35, vbg((1, 1.4, -2), (-.5, 2.2, 10), mood="dawn", well_at=(2.5, 5), board=True, damage=False, blur=3.0), light(glow=[(330, 600, 1000, (1, .7, .4), .5, 1.8)], vig=.22, vig_col=(.08, .05, .12)), dict(
    son=per("son", 790, 1000, 190, -30, -4, L35, RD35, brows="angry", lid=.3, look=(.6, .1), iris="#4a3020",
            arms=[dict(side=-1, hand=(740, 1250), bend=-.4), dict(side=1, hand=(860, 1240), bend=.4)]),
    **{"fa%d" % k: per("father", 330, 760, 230, 30, -4, L35, RD35, brows="angry", lid=.3, look=(.6, .3), iris="#3a2418", arms=[dict(side=1, hand=h, bend=-.25)]) for k, h in enumerate(WAG)}),
    dict(son=("frown", False), fa0=("talk", False)), median=44)
def shot35(c, f, st):
    lf = st["lf"]; k = (lf // 5) % 6
    items = [("fa%d" % k, (TALK[(lf // 6) % 6] if lf < 60 else "flat", False), dict(dy=breath(f, 2, 90))), ("son", ("frown", blink_on(st, "sn", f, st["f0"], 50)), dict(dy=breath(f, 3, 70)))]
    frame(c, st, S35, items, drift=(18, -12))


# ================================================================== 36: "was a shield against a danger you couldn't see." the father, arms out, before his son; riders far on the hills
L36, RD36 = (.5, -.5, .7), (1, -.6, 0)
S36 = mk(36, hills_bg("dawn"), light(core=[(300, 1000, 260, (1, .85, .55), .5)], glow=[(300, 1000, 1100, (1, .7, .4), .5, 1.8)], vig=.24, vig_col=(.08, .05, .12)), dict(
    son=per("son", 230, 870, 140, 25, -6, L36, RD36, brows="raised", lid=0, look=(.6, -.3), iris="#4a3020"),
    fa=per("father", 600, 820, 230, -10, -8, L36, RD36, brows="angry", lid=.3, look=(0, 0), iris="#3a2418",
           arms=[dict(side=-1, hand=(270, 1060), bend=.25), dict(side=1, hand=(900, 1070), bend=-.25)])), dict(son=("o", False), fa=("flat", False)), median=40)
def shot36(c, f, st):
    lf = st["lf"]
    def live(c):
        for x0, y0, s, ph in RIDERS[:4]: horse(c, 930 + x0 * .3 - .3 * lf, 790 + y0 * .03, s * .22, f, ph, col=(.16, .1, .14), rim=(1, .8, .6))
        motes(c, f, (40, 200, 1040, 1300), 22, 19, col=(1, .9, .6))
    items = [("son", ("o", blink_on(st, "sn", f, st["f0"], 50)), dict(dy=breath(f, 3, 70))), ("fa", ("flat", blink_on(st, "fa", f, st["f0"], 80)), dict(dy=breath(f, 2, 90)))]
    frame(c, st, S36, items, drift=(0, -24), live=live)


SHOTS = {2: shot2, 3: shot3, 5: shot5, 6: shot6, 8: shot8, 9: shot9, 10: shot10, 11: shot11, 12: shot12, 13: shot13, 14: shot14, 15: shot15,
         16: shot16, 17: shot17, 18: shot18, 19: shot19, 20: shot20, 21: shot21, 22: shot22, 23: shot23, 25: shot25, 26: shot26, 27: shot27,
         28: shot28, 29: shot29, 30: shot30, 31: shot31, 33: shot33, 34: shot34, 35: shot35, 36: shot36}
