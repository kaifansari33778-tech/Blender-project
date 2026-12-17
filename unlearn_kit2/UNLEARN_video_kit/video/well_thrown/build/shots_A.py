"""shots_A.py - well_thrown. Sample frames first: 1 hook (into the well), 2 the mother begs, 3 'You monster!', 4 he cuts the rope, 5 into the light."""
from shotkit import *
import cast_story as CS

NIGHT_RIM = "#bfc8ff"


def clip_plane(p, m):
    p.rgb *= m[..., None]; p.a *= m; return p


def hole_mask(cx, cy, rx, ry):
    m = np.zeros((H, W), np.float32); cv2.ellipse(m, (int(cx), int(cy)), (int(rx), int(ry)), 0, 0, 360, 1.0, -1, cv2.LINE_AA); return m


# ------------------------------------------------------------------ 1: high angle down into the well. The father lowers the boy hand over hand; the boy sinks into the dark, swinging
L1, RD1 = (-.55, -.25, .78), (-1, -.4, 0)
WX, WY, ORX, ORY, IRX, IRY = 540, 1560, 600, 420, 450, 300
DEEP = (540, 1380)                                       # the point the boy shrinks toward as he goes down
def cobbles(p, seed, y0=0, y1=H, col="#3a3044", alt="#463a4e", lit_x=None):
    """round cobblestones in perspective: small and dark far away (top), big and lit near the lantern"""
    rng = np.random.default_rng(seed); y = y0 - 10
    while y < y1:
        k = .35 + .65 * (y / H); h = 34 + 70 * k * k; x = -rng.uniform(0, h)
        while x < W + 40:
            w = rng.uniform(.9, 1.5) * h * (1.2 + .4 * k); c = col if rng.random() < .55 else alt
            c = mix(c, "#120c16", (1 - k) * .6)
            if lit_x is not None: c = mix(c, "#8a6a58", max(0, 1 - math.hypot(x - lit_x, (y - 1250) * 1.4) / 650) * .6)
            sh = ellipse(x + w / 2, y + h / 2, w / 2 - 4, h / 2 - 4)
            p.flat(sh, c); p.flat(ellipse(x + w / 2 - w * .12, y + h / 2 - h * .14, w * .22, h * .14), "#ffffff", alpha=.08); p.ink(sh, 2 + 3 * k); x += w + rng.uniform(2, 10)
        y += h * .82
def straw(p, seed, box, n=40, col="#c8a050"):
    rng = np.random.default_rng(seed); x0, y0, x1, y1 = box
    for _ in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1); a = rng.uniform(0, math.pi); l = rng.uniform(20, 46)
        p.stroke([(x, y), (x + l * math.cos(a), y + l * math.sin(a) * .5)], 4, 3, col, alpha=.8, taper=(0, .4))
VP = (WX + 15, WY + 120)                                 # where the shaft's bottom sits on screen: under the near rim, as when you peer down a real well
def ring_at(i):
    """ring i of the shaft (0 = the rim's inner edge): centre and radii in perspective"""
    s = 1 / (1 + .21 * i)
    return VP[0] + (WX - VP[0]) * s, VP[1] + (WY - VP[1]) * s, IRX * s, IRY * s, s
def s1_bg():
    p = Plane("#1a1420"); cobbles(p, 1, lit_x=150)
    straw(p, 2, (40, 900, 420, 1180)); straw(p, 3, (760, 1150, 1060, 1400), 30)
    p.flat(ellipse(WX, WY + 20, ORX + 50, ORY + 40), "#0a060c", blur=22, alpha=.85)
    p.flat(ellipse(WX, WY, IRX, IRY), "#020106")
    rng = np.random.default_rng(5); NR = 17
    fx, fy, frx, fry, _ = ring_at(NR)                      # the dry floor, far down: cracked earth and a few stones, barely lit
    p.flat(ellipse(fx, fy, frx, fry), "#2a2018"); p.flat(ellipse(fx - frx * .2, fy - fry * .2, frx * .5, fry * .4), "#4a3a2a", blur=8, alpha=.7)
    for k in range(5): p.flat(ellipse(fx + rng.uniform(-.6, .6) * frx, fy + rng.uniform(-.5, .5) * fry, 7, 4), "#5a4a3a", alpha=.8)
    for k in range(4):
        x0 = fx + rng.uniform(-.5, .5) * frx; p.stroke([(x0, fy - fry * .3), (x0 + rng.uniform(-14, 14), fy + fry * .3)], 2, 1, "#120c08", taper=(0, 0))
    for i in range(NR - 1, -1, -1):                        # courses of rough blocks, deepest first; each row darker than the one above
        cx0, cy0, rx0, ry0, s0 = ring_at(i); cx1, cy1, rx1, ry1, s1 = ring_at(i + 1)
        n = 20; off = (i % 2) * .5
        ts = [(math.pi * 2) * (j + off + rng.uniform(-.12, .12)) / n for j in range(n + 1)]
        light = math.exp(-.26 * i)
        for t0, t1 in zip(ts[:-1], ts[1:]):
            q = [(cx0 + rx0 * math.cos(t0), cy0 + ry0 * math.sin(t0)), (cx0 + rx0 * math.cos(t1), cy0 + ry0 * math.sin(t1)),
                 (cx1 + rx1 * math.cos(t1), cy1 + ry1 * math.sin(t1)), (cx1 + rx1 * math.cos(t0), cy1 + ry1 * math.sin(t0))]
            tm = (t0 + t1) / 2
            side = .55 + .45 * max(0, math.cos(tm))      # the lantern is at the left rim, so its light lands on the right-hand wall
            base = mix("#6a5866", "#8a7470", rng.uniform(0, 1))
            c = mix("#030208", base, min(1, light * side * rng.uniform(.85, 1.1)))
            p.flat(poly(q), c); p.ink(poly(q), max(1, 5 * s0))
            if i < 5 and rng.random() < .2: p.flat(ellipse((q[0][0] + q[1][0]) / 2, (q[0][1] + q[1][1]) / 2, 20 * s0, 6 * s0), "#4a6a3a", alpha=.75 * light)
    for k in range(5):                                     # roots hanging down the far wall
        t = math.pi * rng.uniform(1.15, 1.85); x0, y0 = WX + IRX * math.cos(t) * .98, WY + IRY * math.sin(t) * .98
        pts = [(x0, y0)]
        for j in range(1, 6):
            cx, cy, rx, ry, _ = ring_at(j * .7); pts.append((cx + rx * math.cos(t) * .97 + rng.uniform(-6, 6), cy + ry * math.sin(t) * .97))
        p.stroke(pts, 7, 2, "#2a1c14", taper=(0, 1))
    hz = np.zeros((H, W), np.float32)                      # haze: the deep middle sinks into darkness
    cv2.ellipse(hz, (int(VP[0]), int(VP[1] - 60)), (int(IRX * .55), int(IRY * .55)), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
    hz = cv2.GaussianBlur(hz, (0, 0), 50) * .55
    p.rgb *= (1 - hz[..., None])
    return D.compose([(p, {})], base=None)
def s1_light(): return dict(glow=[(170, 1270, 760, (1, .62, .28), .6, 1.8)], bloom=(.8, .35, (1, .8, .55)), vig=.3, sat=1.0, vig_col=(.06, .04, .10))
def ring(top):
    """the well's rim seen from above: rough capstones with moss, the near half with its outer stone face"""
    p = P(1.2); rng = np.random.default_rng(9)
    n = 26; ts = np.linspace(0, 2 * math.pi, n + 1)
    for t0, t1 in zip(ts[:-1], ts[1:]):
        tm = (t0 + t1) / 2
        if (math.sin(tm) < 0) != top: continue
        j0, j1 = t0 + rng.uniform(-.02, .02), t1 + rng.uniform(-.02, .02)
        q = [(WX + IRX * math.cos(j0), WY + IRY * math.sin(j0)), (WX + ORX * math.cos(j0), WY + ORY * math.sin(j0)), (WX + ORX * math.cos(j1), WY + ORY * math.sin(j1)), (WX + IRX * math.cos(j1), WY + IRY * math.sin(j1))]
        lit_k = .5 + .5 * max(0, -math.cos(tm - .3))                          # the lantern side (left) is lit
        col = mix("#5a4a54", "#a8969a", lit_k * rng.uniform(.8, 1.05))
        form(p, spline(q, t=.15), col, light=L1, shade="#3a2a34", core=.1, ink=7, rim=RIM, rim_dir=RD1, rim_px=3, R=30)
        if rng.random() < .3:
            mx, my = WX + (IRX + ORX) / 2 * math.cos(tm), WY + (IRY + ORY) / 2 * math.sin(tm)
            for d_ in range(3): p.flat(ellipse(mx + rng.uniform(-30, 30), my + rng.uniform(-10, 10), rng.uniform(14, 26), rng.uniform(6, 10)), "#5a7a3a", alpha=.85)
    if not top:                                                               # the near outer face: two courses of blocks
        for row in range(2):
            ts2 = np.linspace(0.05, math.pi - .05, 9 + row)
            for t0, t1 in zip(ts2[:-1], ts2[1:]):
                y0 = 4 + row * 48; y1 = y0 + 46
                q = [(WX + ORX * math.cos(t0), WY + ORY * math.sin(t0) + y0), (WX + ORX * math.cos(t1), WY + ORY * math.sin(t1) + y0),
                     (WX + ORX * math.cos(t1), WY + ORY * math.sin(t1) + y1), (WX + ORX * math.cos(t0), WY + ORY * math.sin(t0) + y1)]
                form(p, poly(q), mix("#4a3a44", "#7a6870", max(0, -math.cos((t0 + t1) / 2)) * rng.uniform(.7, 1)), light=L1, shade="#2a1e26", core=.1, ink=6, R=20)
        CS.lantern(p, 130, 1150, 200, L1, RD1)
        bk = P(1.0)                                                            # the bucket and a coil of spare rope by the rim
        form(p, poly([(905, 1205), (1035, 1205), (1015, 1345), (925, 1345)]), "#7a5232", light=L1, shade="#3a2414", core=.1, ink=8, R=20)
        p.flat(ellipse(970, 1205, 65, 20), "#2a1a12"); p.ink(ellipse(970, 1205, 65, 20), 7)
        for yy in (1245, 1305): p.stroke([(912, yy), (1028, yy)], 9, 9, "#4a4a52", taper=(0, 0))
        for k in range(4): p.ink(ellipse(250 - k * 4, 1830 - k * 10, 110 - k * 18, 40 - k * 6), 14); p.stroke([(250 + (110 - k * 18) * math.cos(t), 1830 - k * 10 + (40 - k * 6) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40)], 9, 9, "#b08a52", taper=(0, 0))
    return [p]
def s1_ring_top(_): return ring(True)
def s1_ring_front(_): return ring(False)
BOY1 = (520, 1700, 140)
BOY_HANDS = ((455, 1480), (565, 1470))
def s1_boy(stt):
    face, bl = stt
    sp = SP(eyes="closed" if bl else "open", lid=0, look=(.3, -.7), brows="worried", mouth=face, marks=("sweat",), iris="#4a3020")
    hx, hy, r = BOY1
    p = CS.figure("son", hx, hy, r, -15, 30, sp, L1, RD1, cry=.6 if face == "open" else 0, arms=[dict(side=-1, hand=BOY_HANDS[0], bend=-.3), dict(side=1, hand=BOY_HANDS[1], bend=.3)])
    fade = np.clip((hy + r * 1.5 - np.arange(H, dtype=np.float32)) / (r * .9), 0, 1)[:, None] * np.ones((1, W), np.float32)   # the body melts into the dark below
    return [clip_plane(p, fade * hole_mask(WX, WY, IRX - 4, IRY - 4))]
def s1_dark(d):
    p = P(1.0); p.flat(ellipse(VP[0], VP[1] - 70, IRX * .42, IRY * .42), "#04020a", alpha=d * .75, blur=40)
    return [p]
def s1_father(stt):
    lean, bl = stt
    sp = SP(eyes="closed" if bl else "open", lid=.35, look=(-.3, .75), brows="worried", mouth="frown", iris="#3a2418")
    hx, hy, r = 660, 600 + lean, 225
    p = CS.figure("father", hx, hy, r, -30, 34, sp, L1, RD1, arms=[dict(side=-1, hand=(478, 1120 + lean * 1.4), bend=.22), dict(side=1, hand=(585, 1100 + lean * .6), bend=.12)])
    keep = 1 - hole_mask(WX, WY, ORX, ORY); keep[:WY - ORY] = 1
    return [clip_plane(p, keep)]
S1 = Shot(1, s1_bg, dict(father=s1_father, ring_top=s1_ring_top, boy=s1_boy, dark=s1_dark, ring_front=s1_ring_front), s1_light,
          dict(father=(0, False), ring_top=0, boy=("o", False), dark=0.0, ring_front=0), median=34, ver="7")
def descent(lf): return tw(lf, 100, 130)                                  # 0 = at the rim, 1 = deep; starts on "lowered"
def shot1(c, f, st):
    lf = st["lf"]; d = descent(lf)
    lean = qz(30 * d, 3)
    sc = .9 * (1 - .68 * d)
    rot = 5 * math.sin(lf * .07) * (1 - .5 * d)                                # the boy swings on the rope
    face = "open" if 40 < lf < 120 else "o"
    hand_mid = ((BOY_HANDS[0][0] + BOY_HANDS[1][0]) / 2, (BOY_HANDS[0][1] + BOY_HANDS[1][1]) / 2)
    dy = 0
    hx2, hy2 = VP[0] + (hand_mid[0] - VP[0]) * sc, VP[1] + (hand_mid[1] - VP[1]) * sc
    items = [("father", (lean, blink_on(st, "fa", f, st["f0"], 70))), ("ring_top", 0),
             ("boy", (face, False), dict(scale=sc, about=VP, rot=rot)), ("dark", qz(d, .1)), ("ring_front", 0)]
    def live(c):
        top = (478, 1120 + lean * 1.4); mid = (hx2, hy2 - 12 * sc)
        pa = skia.Path(); pa.moveTo(*top); pa.quadTo(top[0] + 4, (top[1] + mid[1]) / 2, *mid)
        for w, col in ((24, (.13, .09, .1)), (13, (.69, .54, .32))):
            c.drawPath(pa, skia.Paint(AntiAlias=True, Color=skia.Color4f(*col, 1), Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap))
        for k in range(6):                                                      # grit falling down the shaft
            ph = ((f * .012 + k * .173) % 1); x0 = 420 + k * 45; y0 = 1300
            x, y = x0 + (VP[0] - x0) * ph, y0 + (VP[1] - 60 - y0) * ph
            c.drawCircle(x, y, 3 * (1 - ph) + 1, skia.Paint(AntiAlias=True, Color=skia.Color4f(.85, .7, .5, .6 * (1 - ph))))
        CS.flame(c, 130, 1290, 36, f); motes(c, f, (40, 900, 700, 1500), 20, 1, col=(1, .8, .5))
    frame(c, st, S1, items, drift=(-10, 26), live=live)


# ------------------------------------------------------------------ 2: the mother begs; over the father's shoulder, low, a torch on a pole behind her
L2, RD2 = (-.6, -.4, .7), (-1, -.5, 0)
def s2_bg(): return cv2.GaussianBlur(CS.village(Cam((1.5, 1.2, -3), (-1.5, 2.6, 10), f=820), well_at=(-1.6, 9)), (0, 0), 1.6)
def s2_light(): return dict(glow=[(90, 640, 700, (1, .6, .28), .55, 1.8)], bloom=(.8, .35, (1, .8, .55)), vig=.28, sat=1.0, vig_col=(.06, .04, .12))
def s2_mother(stt):
    talk, bl = stt
    sp = SP(eyes="closed" if bl else "open", lid=0, look=(.6, -.25), brows="worried", mouth=talk, iris="#4a2a18")
    hx, hy, r = 380, 860, 215
    return [CS.figure("mother", hx, hy, r, 30, -10, sp, L2, RD2, cry=1.0,
                      arms=[dict(side=1, hand=(500, 1150), bend=-.3), dict(side=-1, hand=(420, 1185), bend=.35)])]
def s2_father(_):
    sp = SP(mouth="flat", brows="angry", lid=.35, look=(-.4, 0))
    return [CS.figure("father", 900, 900, 300, -114, -4, sp, L2, RD2)]
def s2_pole(_):
    p = P(1.0); CS.torch(p, 95, 700, 260, L2, RD2); return [p]
S2 = Shot(2, s2_bg, dict(pole=s2_pole, mother=s2_mother, father=s2_father), s2_light, dict(pole=0, mother=("open", False), father=0), median=36, ver="5")
def shot2(c, f, st):
    lf = st["lf"]
    talk = ["open", "o", "talk", "open"][(lf // 6) % 4] if 20 < lf < 200 else "frown"
    items = [("pole", 0), ("mother", (talk, blink_on(st, "mo", f, st["f0"], 90)), dict(dy=breath(f, 4, 60))), ("father", 0, dict(dy=breath(f, 2, 100), dx=lf * .05))]
    def live(c): CS.flame(c, 95, 455, 60, f); motes(c, f, (40, 200, 700, 1100), 24, 2, col=(1, .8, .5))
    frame(c, st, S2, items, drift=(22, -12), live=live)


# ------------------------------------------------------------------ 3: "You monster!" low angle, the shouting villager pointing, the mob with torches behind
L3, RD3 = (.55, -.45, .7), (1, -.5, 0)
def s3_bg(): return cv2.GaussianBlur(CS.village(Cam((0, .6, -6), (1, 3.6, 10), f=760), well_at=(5, 7)), (0, 0), 1.8)
def s3_light(): return dict(glow=[(900, 520, 800, (1, .6, .26), .6, 1.8), (200, 560, 500, (1, .55, .25), .35, 2.0)], bloom=(.8, .35, (1, .8, .55)), vig=.26, sat=1.02, vig_col=(.08, .04, .10))
MOB = (("woman1", 790, 640, 120, -20, "angry", "grit", 1), ("man2", 210, 610, 125, 22, "angry", "open", 1), ("man3", 640, 560, 110, 5, "angry", "grit", -1))
def s3_mob(_):
    out = []
    for who, hx, hy, r, yaw, br, mo, side in MOB:
        tx = hx + side * r * 1.35
        q = P(1.0); CS.torch(q, tx, hy + r * .5, r * 1.5, L3, RD3)
        out += [q, CS.figure(who, hx, hy, r, yaw, -10, SP(mouth=mo, brows=br, lid=.1, look=(.2, 0)), L3, RD3, arms=[dict(side=side, hand=(tx, hy + r * .75), bend=-.2 * side)])]
    return out
def s3_man(stt):
    point, talk, bl = stt
    sp = SP(eyes="closed" if bl else "open", lid=.15, look=(-.8, -.1), brows="angry", mouth=talk, marks=("sweat",), iris="#3a2418")
    hx, hy, r = 540, 930, 240
    hand = arc_hand((hx - r * 1.0, hy + r * 1.5), 270, lin(-80, -122, point))
    tq = P(1.0); CS.torch(tq, 930, 1200, 300, L3, RD3)
    return [tq, CS.figure("man1", hx, hy, r, -30, -14, sp, L3, RD3, arms=[dict(side=-1, hand=hand, bend=lin(-.12, .05, point)), dict(side=1, hand=(930, 1235), bend=-.25)])]
S3 = Shot(3, s3_bg, dict(mob=s3_mob, man=s3_man), s3_light, dict(mob=0, man=(1.0, "open", False)), median=36, ver="7")
def shot3(c, f, st):
    lf = st["lf"]
    point = qz(tw(lf, 60, 12), .1)
    talk = ["open", "grit", "open", "talk"][(lf // 6) % 4] if 60 < lf < 110 else ("open" if lf >= 110 else "grit")
    items = [("mob", 0, dict(dy=breath(f, 3, 50))), ("man", (point, talk, False), dict(dy=breath(f, 3, 70)))]
    def live(c):
        CS.flame(c, 930, 1200 - 300 * 1.15, 80, f, 1); motes(c, f, (40, 150, 1040, 1100), 40, 4, col=(1, .7, .35), vy=-.9)
        for who, hx, hy, r, yaw, br, mo, side in MOB:
            tx = hx + side * r * 1.35; CS.flame(c, tx, hy + r * .5 - r * 1.5 * 1.15, r * .38, f, hx)
    frame(c, st, S3, items, drift=(-20, 18), live=live)


# ------------------------------------------------------------------ 4: "...and cut it." The father close, from below, moonlight from the left, the knife through the rope
L4, RD4 = (-.55, -.55, .65), (-1, -.7, 0)
def s4_bg():
    img = CS.village(Cam((0, .4, -1), (-1, 3.4, 10), f=700), well_at=(1.2, 3.5))
    return cv2.GaussianBlur(cv2.flip(img, 1) * .6, (0, 0), 2.0)
def s4_light(): return dict(glow=[(100, 220, 700, (.7, .75, 1), .4, 1.8)], bloom=(.7, .3, (.8, .85, 1)), vig=.36, sat=.95, vig_col=(.02, .02, .08))
def s4_rope(stt):
    p = P(1.0)
    if not stt: CS.rope(p, [(150, 1980), (232, -40)], 16)
    else:
        CS.rope(p, [(170, 1980), (196, 1300), (180, 800)], 16)     # the lower end drops into the well
        CS.rope(p, [(262, -40), (240, 420), (250, 520)], 16)
    return [p]
def s4_father(stt):
    hand_t, bl = stt
    sp = SP(eyes="closed" if bl else "open", lid=.45, look=(-.5, -.25), brows="angry", mouth="grit", iris="#3a2418")
    hx, hy, r = 750, 860, 280
    kh = (lin(300, 268, hand_t), lin(760, 700, hand_t))
    return [CS.figure("father", hx, hy, r, -26, -18, sp, L4, RD4, arms=[dict(side=-1, hand=kh, bend=-.32, hold_over=lambda p, h: CS.knife(p, h[0] + 5, h[1], 190, 180, L4, RD4))])]
S4 = Shot(4, s4_bg, dict(rope=s4_rope, father=s4_father), s4_light, dict(rope=False, father=(0.0, False)), median=30, ver="4")
def shot4(c, f, st):
    lf = st["lf"]
    hand_t = qz(tw(lf, 140, 10), .1)
    cut = lf >= 152
    items = [("rope", cut), ("father", (hand_t, blink_on(st, "fa", f, st["f0"], 60)), dict(dy=breath(f, 3, 90)))]
    frame(c, st, S4, items, drift=(-14, 30), live=lambda c: motes(c, f, (40, 100, 1040, 1500), 18, 5, col=(.8, .85, 1), k=.4))


# ------------------------------------------------------------------ 5: sunrise. The father lifts his son out and hugs him, both crying with relief
L5, RD5 = (-.6, -.45, .7), (-1, -.6, 0)
def s5_bg(): return cv2.GaussianBlur(CS.village(Cam((1, 1.4, -2), (-.5, 2.2, 10), f=800), mood="dawn", well_at=(2.5, 5), board=False, damage=True), (0, 0), 1.6)
def s5_light(): return dict(core=[(330, 700, 220, (1, .85, .55), .5)], glow=[(330, 700, 1000, (1, .7, .4), .5, 1.8)], bloom=(.8, .4, (1, .82, .6)), vig=.2, sat=1.02, vig_col=(.08, .05, .12))
def s5_father(_):
    sp = SP(eyes="happy", lid=0, brows="worried", mouth="smile", iris="#3a2418")
    return [CS.figure("father", 380, 660, 215, 28, -6, sp, L5, RD5, cry=1.1)]
def s5_son(_):
    sp = SP(eyes="happy", lid=0, brows="worried", mouth="laugh", iris="#4a3020")
    hx, hy, r = 680, 960, 180
    return [CS.figure("son", hx, hy, r, -22, -8, sp, L5, RD5, cry=1.0, arms=[dict(side=1, hand=(900, 760), bend=-.3)])]
def s5_fsleeves(_):
    p = P(1.3); lk = CS.LOOKS["father"]; r = 215
    G.sleeve(p, (380 - r * .9, 660 + r * 1.5), (520, 1190), lk, L5, RD5, r * .30, ink=ink_for(r), bend=-.2)
    G.sleeve(p, (380 + r * .9, 660 + r * 1.5), (860, 1195), lk, L5, RD5, r * .30, ink=ink_for(r), bend=.1)
    return [p]
def s5_hands(_):
    p = P(1.3); lk = CS.LOOKS["father"]
    CS.ball_hand(p, 520, 1190, 62, L5, RD5, lk["cuff"], lk["cuff_sh"], ang=200); CS.ball_hand(p, 860, 1195, 62, L5, RD5, lk["cuff"], lk["cuff_sh"], ang=-20)
    return [p]
S5 = Shot(5, s5_bg, dict(father=s5_father, fsleeves=s5_fsleeves, son=s5_son, hands=s5_hands), s5_light, dict(father=0, fsleeves=0, son=0, hands=0), median=46, ver="4")
def shot5(c, f, st):
    lf = st["lf"]
    lift = 40 * tw(lf, 150, 14)
    items = [("father", 0, dict(dy=breath(f, 3, 80))), ("fsleeves", 0, dict(dy=-lift * .5 + breath(f, 3, 80))), ("son", 0, dict(dy=-lift + breath(f, 3, 70))), ("hands", 0, dict(dy=-lift + breath(f, 3, 70)))]
    frame(c, st, S5, items, drift=(-18, -24), live=lambda c: motes(c, f, (40, 200, 1040, 1300), 30, 6, col=(1, .9, .6)))


SHOTS = {1: shot1, 2: shot2, 3: shot3, 4: shot4, 5: shot5}
