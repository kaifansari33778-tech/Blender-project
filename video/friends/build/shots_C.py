"""shots_C.py - Artist C, friends: shots 7-8 (G3b, the 4 a.m. pickup), 27-34 (the Theo stretch, quiet and warm, no gags), 35-41 (a year
later; G5 the group chat wakes up; G6b the smile and the call), 43-44 (the lesson's bad-days pair at the shelter). The end card stays the
renderer's default (scenelib.end_card, no CTA captions).
People ONLY from Artist A's shared cast (friends_cast, read-only, through cast_C.person); B's bus shelter (cast_B.Shelter, read-only);
C's own painted places and props in cast_C.py (Car, Theo's flat and the new flat are used only by these shots).
Method (old_mountain C): every drawing state is one finished picture (set planes + figure planes + the set's light pass + ONE fixed grade
per shot fitted on the shot's reference state; neutral darks; one per-channel black level measured where the camera shows; edge rows
lifted in the shot's shade colour), kept in build/cache_C/ keyed on friends_cast.py + depthlight.py + cast_C.py + cutil_C.py + the
builder sources. Per frame: the state from a LATCHED ladder of this file's own frames (gags 0-3 f before the stressed vowel; never a
pop-back, never a dissolve), moves of whole sprites on eased paths, the shot camera with a slow drift, the source tag outside the camera."""
import sys, os, math
import numpy as np, cv2, skia

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import friends_cast as FC
import shotutil as U
import cast_C as C
import cutil_C as CU
from friends_cast import D, Plane, form, ellipse, spline, poly, rast, mix, Mask

W, H = 1080, 1920
HS = FC.HSPEC
PAL = FC.PAL


# ====================================================================================== shared helpers
_SETS = {}
def set_of(fn, *a, **k):
    key = (fn.__name__, a, tuple(sorted(k.items())))
    if key not in _SETS: _SETS[key] = fn(*a, **k)
    return _SETS[key]

def fig(fn):
    p = Plane(); p.ink_k = 1.3; a = fn(p) or {}
    return p, a

def layers_of(*items):
    """items: lists of (Plane, opts) or bare Planes, back to front"""
    out = []
    for it in items:
        if it is None: continue
        if isinstance(it, list): out += it
        elif isinstance(it, tuple): out.append(it)
        else: out.append((it, {}))
    return out

def build(layers, L, figs=(), occl_extra=None, keep=None, lift=None, shade=None, cut=None, expo=None):
    occ = np.zeros((H, W), np.float32)
    for p in figs: occ = np.maximum(occ, p.a)
    occ = cv2.GaussianBlur(occ, (0, 0), 6)
    if occl_extra is not None: occ = np.maximum(occ, occl_extra)
    return dict(layers=layers, L=L, occl=occ, keep=keep, lift=lift, shade=shade, cut=cut, expo=expo)

def lerp(a, b, t): return a + (b - a) * t
def ease(t): t = min(1.0, max(0.0, t)); return t * t * (3 - 2 * t)
def ease_out(t): t = min(1.0, max(0.0, t)); return 1 - (1 - t) ** 3

def ladder(f, steps, first):
    """the state at frame f: steps = [(frame, state)] in order; latched (held from its frame on, never back)"""
    cur = first
    for fr, s in steps:
        if f >= fr: cur = s
    return cur

def blinking(f, starts):
    return any(s <= f < s + 3 for s in starts)

def snowfall(c, f, n=70, seed=0, box=(0, 0, W, H), speed=(2.0, 4.5), size=(2.0, 6.0), alpha=.75, wind=.6):
    """live falling snow inside the camera (flakes on fixed paths, never grain)"""
    r_ = np.random.default_rng(seed); x0, y0, x1, y1 = box; hh = y1 - y0
    pt = skia.Paint(AntiAlias=True, Color=skia.Color4f(.92, .95, 1.0, alpha))
    pb = skia.Paint(AntiAlias=True, Color=skia.Color4f(.92, .95, 1.0, alpha * .7), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 2.5))
    for k in range(n):
        x, y0_, v, s = r_.uniform(x0, x1), r_.uniform(0, hh), r_.uniform(*speed), r_.uniform(*size)
        y = y0 + (y0_ + v * f) % hh; xx = x + math.sin(f * .03 + k) * 8 + wind * v * f * .2
        xx = x0 + (xx - x0) % (x1 - x0)
        c.drawCircle(xx, y, s, pb if s > size[1] * .7 else pt)

def tag(c, st, f):
    for ov in st["shot"].get("overlays", []) or []:
        if ov.get("kind") == "source_tag": U.tag(c, st, f, ov["id"])

def LEGS(pose, hy, r, ground=None):
    """critic FIN-03: no chin-to-frame-bottom tubes - the cast's own hem and legs (stand | walk | sit), feet on the ground at hy + 6.6 r"""
    return dict(legs=pose, ground=ground if ground is not None else hy + 6.6 * r)

def SP(**kw):
    return HS(**kw)

def arm(hand, hr, sh="near", bend=.2, hold=None, **k):
    d = dict(sh=sh, hand=hand, hr=hr, bend=bend); d.update(k)
    if hold is not None: d["hold"] = hold
    return d


# ====================================================================================== 7: CURB LOW - the car glides in, Max in cloud pyjamas
F7_STOP = 661                        # beats: the car arrives on 'picked' (657), 661: the car stops (eased 26 f from the cut, a small settle)
F7_BLINK = (684,)
M7 = dict(hx=470, hy=730, r=135, yaw=-24)

def s7_full(blink=False, part="all"):
    s = set_of(C.curb)
    m = M7
    def mx(p):
        sp = SP(eyes="closed" if blink else "half", lid=.35, brows="up", mouth="smile", look=(-.1, .05))
        return C.person("max", p, s, m["hx"], m["hy"], m["r"], yaw=m["yaw"], pitch=6, spec=sp, look="pyjamas", pose="sit",
                        bottom=U.chest_up(m["hy"], m["r"]),
                        arms=[arm((700, 905), .3 * m["r"], sh="far", bend=.3, hold=lambda p_, h: C.travel_mug(p_, h[0] + 8, h[1] - 52, 34, s["fig_L"], (0, -1)))])
    pm, am = fig(mx); clip_y(pm, None, 1030)                                   # nothing of him below the window sill
    car = layers_of(s["inside"], pm, s["body"])
    if part == "bg": return build(layers_of(s["back"]), s["L"])
    lay = layers_of(s["back"], s["inside"], pm, s["body"])
    cut = None
    if part == "car":
        cut = np.zeros((H, W), np.float32)
        for pl, _ in car: cut = np.maximum(cut, pl.a)
    return build(lay, s["L"], figs=[pm], cut=cut, lift=[(1880, 1990, (.16, .12, .2), .5)])

B7 = CU.ShotBake("s07", {"full": lambda: s7_full(), "bg": lambda: s7_full(part="bg"), "car": lambda: s7_full(part="car"),
                         "car_bl": lambda: s7_full(True, part="car")}, ref="full", median=30.0)

def shot7(c, f, st):
    t = (f - st["f0"]) / float(F7_STOP - st["f0"])
    dx = 520 * (1 - ease_out(t)) if f < F7_STOP else 0.0
    if F7_STOP <= f < F7_STOP + 12: dx = -10 * math.sin((f - F7_STOP) / 12.0 * math.pi)       # the settle: a small rock forward and back
    dy = 2 * math.sin(f * .6) * (1 - min(1, t)) if f < F7_STOP else 0.0                         # the road's hum while it rolls
    with U.cam(c, st, (6, -4)):
        FC.put(c, B7.item("bg"))
        FC.put(c, B7.item("car_bl" if blinking(f, F7_BLINK) else "car"), dx=dx, dy=dy)


# ====================================================================================== 8: PASSENGER SIDE - 4:00, BEATS flops in on 'a.m.'
F8_FLOP = 720                         # beats: BEATS flops in on 'a.m.' (720)
F8_SET = 724                          # the 4 f settle: squashed into the seat, then settled
F8_BLINK = (706, 760)
M8 = dict(hx=610, hy=690, r=140, yaw=28)
B8P = dict(hx=840, hy=905, r=150, yaw=-30)

def s8_build(beats=0, blink=False):
    s = set_of(C.car_in, "club_night", 600)
    m = M8
    def mx(p):
        sp = SP(eyes="closed" if blink else "half", lid=.3, brows="up", mouth="smile", look=(.2, .05) if beats else (.1, 0))
        mug_hand = (830, 1010) if not beats else (800, 1040)
        hold = (lambda p_, h: C.travel_mug(p_, h[0] - 6, h[1] - 50, 32, s["fig_L"], (1, -.3))) if not beats else None
        return C.person("max", p, s, m["hx"], m["hy"], m["r"], yaw=m["yaw"], pitch=4, spec=sp, look="pyjamas", pose="sit",
                        bottom=U.chest_up(m["hy"], m["r"]),
                        arms=[arm((s["wheel_xy"][0] - 40, s["wheel_xy"][1] - 120) if beats != 2 else (s["wheel_xy"][0] + 10, s["wheel_xy"][1] - 250),
                                  .28 * m["r"], sh="far", bend=.3),                         # 724: pyjamas_wheel_free (the hand off the wheel, a sleepy hello)
                              arm(mug_hand, .28 * m["r"], sh="near", bend=.25, hold=hold)])
    pm, am = fig(mx)
    figs = [pm]; top = []
    clock = Plane(); C.dash_clock(clock, True)
    if beats:
        b = B8P; sq = 1.0 if beats == 2 else .96
        def bt(p):
            sp = SP(eyes="happy", brows="up", mouth="smile", look=(0, 0))
            return C.person("beats", p, s, b["hx"], b["hy"] + (0 if beats == 2 else 14), b["r"] * sq, yaw=b["yaw"], pitch=-4, spec=sp, pose="sit", phones_on=True,
                            bottom=U.chest_up(b["hy"], b["r"]),
                            arms=[arm((812, 1018), .28 * b["r"], sh="near", bend=.3,
                                      hold=lambda p_, h: C.travel_mug(p_, h[0] + 4, h[1] - 48, 32, s["fig_L"], (1, -.3)))])
        pb, ab = fig(bt); figs.append(pb); top = [pb]
    lay = layers_of(s["back"], clock, s["seat"], pm, s["wheel"], s["front"], *top)
    return build(lay, s["L"], figs=figs, lift=[(-60, 60, (.2, .14, .2), .4), (1860, 1990, (.14, .12, .18), .5)])

B8 = CU.ShotBake("s08", {"base": lambda: s8_build(0), "base_bl": lambda: s8_build(0, True), "flop": lambda: s8_build(1),
                         "set": lambda: s8_build(2), "set_bl": lambda: s8_build(2, True)}, ref="set", median=30.0)

def shot8(c, f, st):
    k = ladder(f, [(F8_FLOP, "flop"), (F8_SET, "set")], "base")
    if k != "flop" and blinking(f, F8_BLINK): k += "_bl"
    with U.cam(c, st, (-6, 4)):
        FC.put(c, B8.item(k))



# ====================================================================================== the shelter shots (B's Shelter, read-only)
def clip_y(p, y0=None, y1=None, soft=6):
    """cut a figure plane above y0 / below y1 (a sill, a bench edge): premultiplied, soft edge"""
    m = np.ones((H, W), np.float32); yy = np.arange(H, dtype=np.float32)[:, None]
    if y1 is not None: m = m * np.clip((y1 - yy) / soft + .5, 0, 1)
    if y0 is not None: m = m * np.clip((yy - y0) / soft + .5, 0, 1)
    p.a *= m; p.rgb *= m[..., None]; return p

def bag(kind, s_, L, rd):
    """a hold callback: a grocery bag hanging from the ball hand by its top (A's grocery_bag: bottom centre, height)"""
    return lambda p, h: FC.grocery_bag(p, h[0], h[1] + s_ * .78, s_, L=L, rd=rd, kind=kind)

def phone_lap(r, L, rd):
    return lambda p, h: FC.phone(p, h[0] - r * .35, h[1] - r * .05, r * .36, ang=-80, L=L, rd=rd, face="down", glow=0.0)

def night_band(k=.55, ds=.5):
    """the caption band's field: a cool dark multiply (REAL is red: luma < 90, r - b <= 10)"""
    return (1230, 1500, (.42, .46, .6), k, ds)


# ---------------------------------------------------------------------------------------- 27: SHELTER SIDE - Theo is there on 'night'
F27_ARRIVE = 2639                  # beats: Theo's latched entrance on 'night' (2640)
F27_LOOK = 2642                    # beats: Max's head lifts (reaction)
F27_BLINK = (2600, 2655)
L27 = dict(head=C.HM, xy=(300, 690), r=125, yaw=-62, pitch=-2, f=1300.0)
M27 = dict(hx=300, hy=690, r=125, yaw=26)
T27 = dict(hx=790, hy=600, r=140, yaw=-30)

def s27_build(arrive=False, blink=False, look=None):
    look = arrive if look is None else look
    s = set_of(C.shelter, tuple(sorted(L27.items())))
    m = M27
    def mx(p):
        if look: sp = SP(eyes="closed" if blink else "open", lid=.25, brows="up", mouth="flat", look=(.75, -.1))
        else: sp = SP(eyes="closed" if blink else "half", lid=.5, brows="sad", mouth="flat", look=(.1, .7))
        hy = m["hy"] - (6 if look else 0)
        return C.person("max", p, s, m["hx"], hy, m["r"], yaw=m["yaw"] + (14 if look else 0), pitch=-4 if look else 10, spec=sp, look="worn", hood=True,
                        snow=.3, **LEGS("sit", hy, m["r"]),
                        arms=[arm((m["hx"] + 40, hy + 2.55 * m["r"]), .3 * m["r"], sh="near", bend=.25, hold=phone_lap(m["r"], s["fig_L"], (1, -.3))),
                              arm((m["hx"] - 70, hy + 2.65 * m["r"]), .3 * m["r"], sh="far", bend=-.2)])
    pm, am = fig(mx); figs = [pm]
    duf = Plane(); FC.duffel(duf, 560, 1090, 150, L=s["fig_L"], rd=(1, -.3))
    layers = [s["back"], duf, pm]
    if arrive:
        t = T27
        def th(p):
            sp = SP(eyes="open", lid=.2, brows="calm", mouth="smile", look=(-.6, .1))
            return C.person("theo", p, s, t["hx"], t["hy"], t["r"], yaw=t["yaw"], pitch=0, spec=sp, winter=True, snow=.6, **LEGS("stand", t["hy"], t["r"]),
                            arms=[arm((t["hx"] - 1.25 * t["r"], t["hy"] + 2.0 * t["r"]), .3 * t["r"], sh="near", bend=.2, hold=bag("bread", 250, s["fig_L"], (1, -.3))),
                                  arm((t["hx"] + 1.3 * t["r"], t["hy"] + 2.05 * t["r"]), .3 * t["r"], sh="far", bend=-.2, hold=bag("oranges", 240, s["fig_L"], (1, -.3)))])
        pt, at = fig(th); figs.append(pt); layers.append(pt)
    layers.append(s["front"])
    return build(layers_of(*layers), s["L"], figs=figs, shade=night_band(.5), lift=[(1880, 1990, (.12, .14, .2), .5), (-60, 40, (.12, .14, .2), .4)])

B27 = CU.ShotBake("s27", {"alone": lambda: s27_build(), "alone_bl": lambda: s27_build(blink=True), "arrive0": lambda: s27_build(True, look=False), "arrive": lambda: s27_build(True),
                          "arrive_bl": lambda: s27_build(True, True)}, ref="arrive", median=30.0)

def shot27(c, f, st):
    k = ladder(f, [(F27_ARRIVE, "arrive0"), (F27_LOOK, "arrive")], "alone")
    if k != "arrive0" and blinking(f, F27_BLINK): k += "_bl"
    with U.cam(c, st, (0, -5)):
        FC.put(c, B27.item(k))
        snowfall(c, f, n=60, seed=27, size=(2, 5), alpha=.6)


# ---------------------------------------------------------------------------------------- 28: BENCH TWO LOW - he sits down with the groceries
F28_SET = 2700                      # 'groceries' (2681-2720): the bags land on the bench between them
F28_BLINK = (2718,)
L28 = dict(head=C.HM, xy=(320, 610), r=108, yaw=-28, pitch=8, f=1200.0)
M28 = dict(hx=320, hy=610, r=108, yaw=28)
T28 = dict(hx=720, hy=650, r=145, yaw=-32)

def s28_build(set_=False, blink=False):
    s = set_of(C.shelter, tuple(sorted(L28.items())))
    m, t = M28, T28
    def mx(p):
        sp = SP(eyes="closed" if blink else "open", lid=.2, brows="up", mouth="flat", look=(.7, 0))
        return C.person("max", p, s, m["hx"], m["hy"], m["r"], yaw=m["yaw"], pitch=-4, spec=sp, look="worn", hood=False, snow=.2,
                        **LEGS("sit", m["hy"], m["r"]),
                        arms=[arm((m["hx"] + 60, m["hy"] + 2.9 * m["r"]), .3 * m["r"], sh="near", bend=.25), arm((m["hx"] - 60, m["hy"] + 2.95 * m["r"]), .3 * m["r"], sh="far", bend=-.2)])
    bags = Plane()
    if set_:
        FC.grocery_bag(bags, 470, 1205, 230, L=s["fig_L"], rd=(1, -.3), kind="bread"); FC.grocery_bag(bags, 560, 1225, 220, L=s["fig_L"], rd=(1, -.3), kind="oranges")
    def th(p):
        sp = SP(eyes="open", lid=.25, brows="calm", mouth="smile", look=(-.5, .2) if not set_ else (-.7, 0))
        if set_: hands = [arm((585, 1040), .3 * t["r"], sh="near", bend=.25), arm((t["hx"] + 1.2 * t["r"], t["hy"] + 3.0 * t["r"]), .3 * t["r"], sh="far", bend=-.2)]
        else: hands = [arm((560, 930), .3 * t["r"], sh="near", bend=.3, hold=bag("bread", 230, s["fig_L"], (1, -.3))),
                       arm((t["hx"] + .3 * t["r"], t["hy"] + 2.0 * t["r"]), .3 * t["r"], sh="far", bend=-.25, hold=bag("oranges", 220, s["fig_L"], (1, -.3)))]
        return C.person("theo", p, s, t["hx"], t["hy"], t["r"], yaw=t["yaw"], pitch=6, spec=sp, winter=True, snow=.5, **LEGS("sit", t["hy"], t["r"]), arms=hands)
    pm, am = fig(mx); pt, at = fig(th)
    return build(layers_of(s["back"], pm, bags, pt, s["front"]), s["L"], figs=[pm, pt, bags], shade=night_band(.5),
                 lift=[(1880, 1990, (.12, .14, .2), .5), (-60, 40, (.12, .14, .2), .4)])

B28 = CU.ShotBake("s28", {"hold": lambda: s28_build(), "set": lambda: s28_build(True), "set_bl": lambda: s28_build(True, True)}, ref="set", median=30.0)

def shot28(c, f, st):
    k = ladder(f, [(F28_SET, "set")], "hold")
    if k == "set" and blinking(f, F28_BLINK): k = "set_bl"
    with U.cam(c, st, (5, 0)):
        FC.put(c, B28.item(k))
        snowfall(c, f, n=50, seed=28, size=(2, 5), alpha=.55)


# ---------------------------------------------------------------------------------------- 29: KEY LOW CLOSE - the spare key on its rope-cord loop
F29 = dict(set=2761, away=2765, closed=2775)       # beats: key in_palm 2761, Max hand_closed 2765 (Theo's hand withdraws, gone by 2775)
F29_BLINK = (2795,)
L29 = dict(head=C.HM, xy=(470, 560), r=150, yaw=-12, pitch=14, f=1300.0)
M29 = dict(hx=470, hy=560, r=150, yaw=6)
PALM = (500, 1030)

def s29_build(step="reach", blink=False):
    s = set_of(C.shelter, tuple(sorted(L29.items())))
    m = M29; L, rd = s["fig_L"], (1, -.3)
    th_hand = {"reach": (650, 905), "set": (590, 975), "away": (800, 900)}.get(step)
    def mx(p):
        sp = SP(eyes="closed" if blink else "half", lid=.35, brows="up", mouth="flat", look=(.15, .85))
        def keyhold(p_, h):
            if step in ("away", "closed"): FC.key_loop(p_, h[0] + 10, h[1] - 22, 170, ang=-12, L=L, rd=rd)
        return C.person("max", p, s, m["hx"], m["hy"], m["r"], yaw=m["yaw"], pitch=24, spec=sp, look="worn", hood=False, snow=.15,
                        **LEGS("sit", m["hy"], m["r"]),
                        arms=[arm(PALM, .34 * m["r"], sh="near", bend=.3, hold=keyhold), arm((m["hx"] - 1.3 * m["r"], m["hy"] + 3.1 * m["r"]), .3 * m["r"], sh="far", bend=-.2)])
    pm, am = fig(mx); figs = [pm]; layers = [s["back"], pm]
    key = Plane()
    if step == "set":
        FC.key_loop(key, PALM[0] + 30, PALM[1] - 150, 170, ang=-8, L=L, rd=rd)          # resting in his palm, the loop up
    if th_hand is not None:
        hp = Plane()
        def hold(p_, h):
            if step == "reach": FC.key_loop(p_, h[0], h[1] + 10, 170, ang=-8, L=L, rd=rd)
        FC.sleeve(hp, (1180, 760), th_hand, L, rd, .34 * 150, col=PAL["canvas_grey"], shade=mix(PAL["canvas_grey"], "#140c18", .42), cuff=PAL["theo_green"],
                  w=.36 * 150, bend=-.15, hold=hold)
        figs.append(hp)
        layers += [key, hp] if step != "reach" else [hp]
    else:
        layers.append(key)
    layers.append(s["front"])
    return build(layers_of(*layers), s["L"], figs=figs + [key], shade=night_band(.45), lift=[(1880, 1990, (.12, .14, .2), .5), (-60, 40, (.12, .14, .2), .4)])

B29 = CU.ShotBake("s29", {k: (lambda k=k: s29_build(k)) for k in ("reach", "set", "away", "closed")} | {"closed_bl": lambda: s29_build("closed", True)},
                  ref="set", median=30.0)

def shot29(c, f, st):
    k = ladder(f, [(F29["set"], "set"), (F29["away"], "away"), (F29["closed"], "closed")], "reach")
    if k == "closed" and blinking(f, F29_BLINK): k = "closed_bl"
    with U.cam(c, st, (0, -4)):
        FC.put(c, B29.item(k))
        snowfall(c, f, n=40, seed=29, size=(2, 6), alpha=.5)


# ---------------------------------------------------------------------------------------- 43: SHELTER HIGH again = shot 16's lens, drawing and light
def shot43(c, f, st):
    """the exact lonely frame of 16 (artist_requests: '(reuse) 16's camera, drawing and light'): B's shot 16 function, read-only, then
    the screen-fixed source tag 'Rözer et al., 2020' outside the camera"""
    import shots_B
    shots_B.SHOTS[16](c, f, st)
    c.resetMatrix()
    tag(c, st, f)


# ---------------------------------------------------------------------------------------- 44: BENCH OTS - an orange on 'real'
F44 = dict(pass_=4196, took=4199)       # 'real.' 4192 (vowel 4197); sincere: the hand moves on the word
F44_BLINK = (4170, 4232)
L44 = dict(head=C.HM, xy=(380, 680), r=130, yaw=-95, pitch=-4, f=1600.0)
M44 = dict(hx=330, hy=700, r=138, yaw=30)            # lead review: side by side on the bench, both faces (no over-the-shoulder)
T44 = dict(hx=770, hy=680, r=146, yaw=-30)

def s44_build(step="look", blink=False):
    s = set_of(C.shelter, tuple(sorted(L44.items())))
    m, t = M44, T44; L, rd = s["fig_L"], (1, -.3)
    def mx(p):
        sp = SP(eyes="closed" if blink else "open", lid=.25, brows="up", mouth="smile" if step == "took" else "flat", look=(.7, .1) if step != "took" else (.5, .6))
        if step == "took":
            near = arm((510, 1010), .3 * m["r"], sh="near", bend=.3, hold=lambda p_, h_: C.orange(p_, h_[0] + 4, h_[1] - 34, 36, L, rd))
        else:
            near = arm((m["hx"] + 90, m["hy"] + 2.9 * m["r"]), .3 * m["r"], sh="near", bend=.25)
        return C.person("max", p, s, m["hx"], m["hy"], m["r"], yaw=m["yaw"], pitch=0, spec=sp, look="worn", hood=False, snow=.15,
                        **LEGS("sit", m["hy"], m["r"]), arms=[near, arm((m["hx"] - 1.25 * m["r"], m["hy"] + 3.0 * m["r"]), .3 * m["r"], sh="far", bend=-.2)])
    bags = Plane(); FC.grocery_bag(bags, 975, 1250, 230, L=L, rd=rd, kind="oranges")
    def th(p):
        sp = SP(eyes="closed" if blink and step != "pass_" else "open", lid=.2, brows="calm", mouth="smile", look=(-.7, .2))
        if step == "pass_":
            near = arm((585, 990), .3 * t["r"], sh="near", bend=.3, hold=lambda p_, h_: C.orange(p_, h_[0] - 10, h_[1] - 34, 36, L, rd))
        else:
            near = arm((t["hx"] - 90, t["hy"] + 2.9 * t["r"]), .3 * t["r"], sh="near", bend=.25)
        return C.person("theo", p, s, t["hx"], t["hy"], t["r"], yaw=t["yaw"], pitch=0, spec=sp, winter=True, snow=.5, **LEGS("sit", t["hy"], t["r"]),
                        arms=[near, arm((t["hx"] + 1.25 * t["r"], t["hy"] + 3.0 * t["r"]), .3 * t["r"], sh="far", bend=-.2)])
    pm, am = fig(mx); pt, at = fig(th)
    return build(layers_of(s["back"], bags, pt, pm, s["front"]), s["L"], figs=[pm, pt, bags], shade=night_band(.78, .9),
                 lift=[(1880, 1990, (.12, .14, .2), .5), (-60, 40, (.12, .14, .2), .4)])

B44 = CU.ShotBake("s44", {"look": lambda: s44_build(), "look_bl": lambda: s44_build(blink=True), "pass_": lambda: s44_build("pass_"),
                          "took": lambda: s44_build("took"), "took_bl": lambda: s44_build("took", True)}, ref="look", median=30.0)

def shot44(c, f, st):
    k = ladder(f, [(F44["pass_"], "pass_"), (F44["took"], "took")], "look")
    if k != "pass_" and blinking(f, F44_BLINK): k += "_bl"
    with U.cam(c, st, (-5, 0)):
        FC.put(c, B44.item(k))
        snowfall(c, f, n=45, seed=44, size=(2, 6), alpha=.55)
    c.resetMatrix(); tag(c, st, f)



# ====================================================================================== shared for 30-41
def rot_plane(p, ang, about, to=None):
    """turn a whole drawn figure plane (a sleeper lying down): ang degrees counter-clockwise about `about`, moved so `about` lands on `to`"""
    M = cv2.getRotationMatrix2D(about, ang, 1.0)
    if to is not None: M[0, 2] += to[0] - about[0]; M[1, 2] += to[1] - about[1]
    p.rgb = cv2.warpAffine(p.rgb, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)
    p.a = cv2.warpAffine(p.a, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)
    return p

def strip_plane(tod, box, seed, half):
    """one half of a seamless 2160 px passing street (a tile and its mirror, so both joins match), as a full-alpha plane"""
    q = Plane(); C.street_far(q, box, tod, seed=seed)
    t = q.rgb.copy()
    if half: t = t[:, ::-1].copy()
    p = Plane(); p.rgb = t.astype(np.float32); p.a = np.ones((H, W), np.float32)
    return p

def strip_L(L):
    """the set's light with the screen-fixed parts (glow, core, vignette, rays) taken out: for a layer that slides under the camera"""
    d = dict(L); d["glow"] = []; d["core"] = []; d["vig"] = 0.0; d["rays"] = None
    return d

def put_strip(c, B, f, f0, speed, a="tileA", b="tileB"):
    off = (-(f - f0) * speed) % 2160.0
    if speed < 0: off = ((f - f0) * -speed) % 2160.0; off = -off % 2160.0
    for nm, base in ((a, 0.0), (b, 1080.0)):
        x = (base + off) % 2160.0
        FC.put(c, B.item(nm), dx=x); FC.put(c, B.item(nm), dx=x - 2160.0)

def mouth_of(hx, hy, r, yaw):
    return (hx + r * .62 * math.sin(math.radians(yaw)), hy + r * .44)

SIX_COL = dict(gym="#28b8c8", selfie="#e8d040", suit="#3c6ee0", boba="#f08ab8", gamer="#9a6ad8", beats="#f09a3a")

def six_planes(s, lay, blow=0.0, droop=None, popper=None, boba_hat=False, clip=None, yaw=22, hats=True, front_lit=None, blow_k=2.1, blow_ang=None, hang=None):
    """THE SIX at the window: lay = [(kind, hx, hy, r)] back to front; blow = blower unroll 0..1 (None: no blowers); droop = {kind: 0..1};
    popper None | 'ready' | 'popped' (SELFIE's far hand); boba_hat: the hat slid down over BOBA's glasses; clip = (x0, y0, x1, y1) the window"""
    L, out = (front_lit or s["fig_L"]), []
    droop = droop or {}
    for kind, hx, hy, r in lay:
        p = Plane(); p.ink_k = 1.3
        rd = s["rd"](hx, hy)[:2] if front_lit is None else (0, -1)
        sp = SP(eyes="happy", brows="up", mouth="smile" if blow else "laugh", look=(.4, 0))
        hn = (hx + 1.05 * r, hy + 1.85 * r); hf = (hx - 1.1 * r, hy + 1.9 * r)
        hold_n = hold_f = None
        if kind == "gym": hold_n = lambda p_, h, r=r: FC.prop("shaker", p_, h[0], h[1] + r * .25, r * 1.5, L=L, rd=rd)
        if kind == "selfie":
            hold_n = lambda p_, h, r=r: FC.prop("ringlight_phone", p_, h[0] + r * .1, h[1] - r * .55, r * .55, ang=12, L=L, rd=rd)
            if popper: hold_f = lambda p_, h, r=r: FC.confetti_popper(p_, h[0], h[1] - r * .1, r * 1.0, ang=-25, popped=popper == "popped", L=L, rd=rd)
        if kind == "boba": hold_n = lambda p_, h, r=r: FC.prop("boba", p_, h[0], h[1] + r * .3, r * 1.3, L=L, rd=rd)
        if kind == "gamer": hold_n = lambda p_, h, r=r: FC.prop("console", p_, h[0] - r * .1, h[1] - r * .25, r * .9, ang=-10, L=L, rd=rd)
        arms = [arm(hn, .3 * r, sh="near", bend=.3, hold=hold_n), arm(hf, .3 * r, sh="far", bend=-.25, hold=hold_f)]
        C.person(kind, p, s, hx, hy, r, yaw=yaw, pitch=0, spec=sp, hat=hats and not (boba_hat and kind == "boba"), prop=True, arms=arms, bottom=4.5,
                 phones_on=False, L=L, rd=rd)
        if boba_hat and kind == "boba":                    # the hat slid down over the glasses
            FC.party_hat(p, hx + r * .05, hy + r * .55, r * .9, yaw=yaw, col=SIX_COL["boba"], L=L, rd=rd, tilt=-14)
        if blow is not None and blow > 0:
            mx_, my_ = mouth_of(hx, hy, r, yaw)
            if blow_ang is not None and droop.get(kind, 0.0) > 0:          # 41: the drooped drawing - hanging limp from the mouth, down the chest
                FC.blower(p, mx_, my_, r * blow_k * .75, ang=hang[kind], unroll=.95, col=SIX_COL[kind], L=L, rd=rd, droop=1.0)
            else:
                FC.blower(p, mx_, my_, r * blow_k, ang=(blow_ang or {}).get(kind, -6), unroll=blow, col=SIX_COL[kind], L=L, rd=rd,
                          droop=droop.get(kind, 0.0))
        if clip is not None:
            x0, y0, x1, y1 = clip
            clip_y(p, y0, y1)
            m = np.ones((H, W), np.float32); xx = np.arange(W, dtype=np.float32)[None, :]
            m = m * np.clip((xx - x0) / 6 + .5, 0, 1) * np.clip((x1 - xx) / 6 + .5, 0, 1)
            p.a *= m; p.rgb *= m[..., None]
        out.append(p)
    return out

def summer_lift():
    return [(1880, 1990, (.2, .16, .14), .45), (-60, 40, (.2, .16, .14), .35)]


# ---------------------------------------------------------------------------------------- 30: COUCH LAMP - Max slept; Theo at the lamp
F30_BLINK = (2850,)
T30 = dict(hx=760, hy=520, r=96, yaw=-34)
M30_HEAD = (350, 1010)

def s30_build(blink=False):
    s = set_of(C.theo_lamp)
    L = s["fig_L"]
    t = T30
    def th(p):
        sp = SP(eyes="closed" if blink else "half", lid=.3, brows="calm", mouth="smile", look=(-.6, .6))
        return C.person("theo", p, s, t["hx"], t["hy"], t["r"], yaw=t["yaw"], pitch=12, spec=sp, bottom=6.0,
                        arms=[arm((868, 640), .3 * t["r"], sh="far", bend=-.2), arm((t["hx"] - 60, t["hy"] + 2.9 * t["r"]), .3 * t["r"], sh="near", bend=.2)])
    pt, _ = fig(th)
    clip_y(pt, None, 830)                                                     # behind the couch back
    def mx(p):
        sp = SP(eyes="closed", lid=.6, brows="calm", mouth="smile", look=(0, 0))
        return C.person("max", p, s, 540, 700, 118, yaw=18, pitch=-6, spec=sp, look="worn", hood=False, duffel=False, bottom=3.2,
                        arms=[arm((560, 700 + 2.0 * 118), 35, sh="near", bend=.3), arm((500, 700 + 2.3 * 118), 35, sh="far", bend=-.3)])
    pm, _ = fig(mx)
    rot_plane(pm, 78, (540, 700), M30_HEAD)                                   # lying on his side, the body running off to the right
    pil = Plane()
    form(pil, spline([(190, 1010), (330, 950), (520, 975), (540, 1120), (330, 1160), (180, 1120)], t=.5), "#e8dcc8", shade="#9a8a70",
         light=(.5, -.5, .7), core=.05, grad=.6, rim="#ffc070", rim_dir=(1, -.4, 0), rim_px=6, ink=9, ink_col=C.INK)
    bl = Plane()
    bsh = spline([(430, 1060), (560, 960), (760, 930), (1000, 950), (1140, 940), (1140, 1990), (380, 1990), (400, 1200)], t=.35)
    C.blanket(bl, bsh, L=L, rd=(1, -.4), rim="#ffc070", folds=[[(520, 1080), (640, 1240), (700, 1480)], [(820, 1040), (880, 1300)]])
    lay = layers_of(s["back"], pt, s["mid"], pil, pm, bl)
    return build(lay, s["L"], figs=[pt, pm], shade=(1240, 1500, (.56, .5, .62), .45, .4), lift=[(1880, 1990, (.18, .12, .12), .5), (-60, 40, (.16, .12, .12), .4)])

B30 = CU.ShotBake("s30", {"base": lambda: s30_build(), "bl": lambda: s30_build(True)}, ref="base", median=30.0)

def shot30(c, f, st):
    with U.cam(c, st, (0, -4)):
        FC.put(c, B30.item("bl" if blinking(f, F30_BLINK) else "base"))


# ---------------------------------------------------------------------------------------- 31: COUCH HIGH - three months: calendar, window, stack, plant
F31 = [(2908, (1, True, 1)), (2910, (1, True, 0)), (2914, (2, False, 1)), (2916, (2, False, 0)), (2920, (3, True, 1)), (2922, (3, True, 0)),
       (2926, (3, False, 0))]
M31 = dict(hx=560, hy=640, r=128, yaw=14)

def s31_build(k=0, night=False, curl=0):
    s = C.theo_high(k, night, curl=curl * .9) if curl else set_of(C.theo_high, k, night)
    m = M31; L = s["fig_L"]
    def mx(p):
        sp = SP(eyes="half", lid=.55, brows="calm", mouth="flat", look=(.1, .9))
        pen = lambda p_, h: p_.stroke([(h[0] - 10, h[1] + 14), (h[0] + 34, h[1] - 40)], 7, 5, "#2a2a38", taper=(0, .6))
        return C.person("max", p, s, m["hx"], m["hy"], m["r"], yaw=m["yaw"], pitch=18, spec=sp, look="worn", hood=False, duffel=False,
                        bottom=U.chest_up(m["hy"], m["r"]),
                        arms=[arm((620, 990), .3 * m["r"], sh="near", bend=.35, hold=pen), arm((420, 1010), .3 * m["r"], sh="far", bend=-.3)])
    pm, _ = fig(mx); clip_y(pm, None, 1300)
    tb = C.coffee_table(k)
    ex = None if not night else .86                                    # the night step stays above 45 % of the day light (linear)
    return build(layers_of(s["back"], s["room"], pm, tb), s["L"], figs=[pm], expo=ex,
                 shade=(1250, 1480, (.6, .56, .62), .4, .3), lift=[(1880, 1990, (.16, .12, .12), .5), (-60, 40, (.16, .12, .12), .4)])

B31 = CU.ShotBake("s31", {"%d%s%d" % (k, "n" if n else "d", cu): (lambda k=k, n=n, cu=cu: s31_build(k, n, cu))
                          for k, n, cu in [(0, False, 0)] + [v for _, v in F31]}, ref="3d0", median=32.0)

def shot31(c, f, st):
    k, n, cu = ladder(f, F31, (0, False, 0))
    with U.cam(c, st, (4, 0)):
        FC.put(c, B31.item("%d%s%d" % (k, "n" if n else "d", cu)))


# ---------------------------------------------------------------------------------------- 32: DRIVER SWAP - Theo drives him, the tie, the folder
F32_TIE = (3063, 3067)
F32_BLINK_T = (3010, 3075); F32_BLINK_M = (3032, 3090)
T32 = dict(hx=380, hy=620, r=125, yaw=24)
M32 = dict(hx=770, hy=770, r=138, yaw=-26)
DRV_WIN = [(660, 290), (1040, 300), (1040, 760), (630, 760)]
WSH_WIN = [(-60, 250), (560, 270), (500, 700), (-60, 700)]

def tie_on(m, L, rd, s_=1.0):
    """a pale shirt collar showing at Max's zipped neck and the borrowed tie over it"""
    def fn(p):
        x, y = m["hx"] + m["r"] * .55 * math.sin(math.radians(m["yaw"])), m["hy"] + m["r"] * 1.12
        form(p, poly([(x - 46, y - 18), (x + 46, y - 18), (x + 24, y + 70), (x - 24, y + 70)]), "#e8ecf0", shade="#9aa0b0", light=L, core=.1, ink=6, ink_col=C.INK)
        FC.tie(p, x, y, 210 * s_, L=L, rd=rd, col="#2e3448")
    return fn

def s32_build(tie_k=0, blink_t=False, blink_m=False, part="fg"):
    s = set_of(C.car_in, "winter_day", 440)
    L = s["fig_L"]; t, m = T32, M32; wx, wy = s["wheel_xy"]
    if part in ("tileA", "tileB"):
        return build(layers_of((strip_plane("winter_day", (-60, 150, 1140, 900), 51, part == "tileB"), dict(blur=2.6, haze=.25, haze_col="#e8eef4"))), strip_L(s["L"]))
    def th(p):
        sp = SP(eyes="closed" if blink_t else "open", lid=.25, brows="calm", mouth="smile", look=(-.5, 0))
        return C.person("theo", p, s, t["hx"], t["hy"], t["r"], yaw=t["yaw"], pitch=2, spec=sp, bottom=U.chest_up(t["hy"], t["r"]),
                        arms=[arm((wx - 70, wy - 150), .3 * t["r"], sh="far", bend=-.2), arm((wx + 60, wy - 60), .3 * t["r"], sh="near", bend=.25)])
    pt, _ = fig(th)
    def mx(p):
        sp = SP(eyes="closed" if blink_m else "open", lid=.3, brows="up" if tie_k else "sad", mouth="flat", look=(.1, .5) if not tie_k else (-.2, .3))
        fx, fy = m["hx"], m["hy"] + 2.95 * m["r"]
        folder = lambda p_, h: FC.folder(p_, fx + 10, fy + 30, 250, ang=-4, L=L, rd=(1, -.3))
        near = {0: (fx + 110, fy - 10), 1: (m["hx"] + 60, m["hy"] + 2.0 * m["r"]), 2: (m["hx"] + 10, m["hy"] + 1.3 * m["r"])}[tie_k]
        return C.person("max", p, s, m["hx"], m["hy"], m["r"], yaw=m["yaw"], pitch=6, spec=sp, look="worn", hood=False, duffel=False,
                        bottom=U.chest_up(m["hy"], m["r"]), front_fn=None,
                        arms=[arm((fx - 120, fy + 6), .3 * m["r"], sh="far", bend=-.2, hold=folder), arm(near, .3 * m["r"], sh="near", bend=.3)])
    pm, _ = fig(mx)
    tie = Plane(); tie_on(m, L, (1, -.3))(tie)
    hand = Plane()
    if tie_k:                                                                 # his near hand over the knot again (drawn over the tie)
        nh = {1: (m["hx"] + 60, m["hy"] + 2.0 * m["r"]), 2: (m["hx"] + 10, m["hy"] + 1.3 * m["r"])}[tie_k]
        FC.ball(hand, nh[0], nh[1], .3 * m["r"], L, (1, -.3))
    lay = layers_of(s["back"], s["seat"], pt, s["wheel"], s["front"], pm, tie, hand)
    if part == "fg":
        cut = np.zeros((H, W), np.float32)
        for pl, _ in layers_of(s["seat"], pt, s["wheel"], s["front"], pm, tie, hand): cut = np.maximum(cut, pl.a)
        cab = s["back"][1][0]; cut = np.maximum(cut, cab.a)
        wm = rast(poly(WSH_WIN)).full(); cut = np.maximum(cut, wm)
        return build(lay, s["L"], figs=[pt, pm], cut=cut, lift=[(1880, 1990, (.14, .14, .18), .5), (-60, 40, (.14, .14, .18), .4)])
    return build(lay, s["L"], figs=[pt, pm], lift=[(1880, 1990, (.14, .14, .18), .5), (-60, 40, (.14, .14, .18), .4)])

_b32 = {"full": lambda: s32_build(part="full"), "tileA": lambda: s32_build(part="tileA"), "tileB": lambda: s32_build(part="tileB")}
for _tk in (0, 1, 2):
    for _bt, _bm in ((0, 0), (1, 0), (0, 1)):
        _b32["fg%d%d%d" % (_tk, _bt, _bm)] = (lambda tk=_tk, bt=_bt, bm=_bm: s32_build(tk, bool(bt), bool(bm)))
B32 = CU.ShotBake("s32", _b32, ref="full", median=34.0)

def win_glow(c, pts, cx, cy, r, col=(1, 1, 1), a=.22):
    """the screen-fixed window light over a sliding street (the strip tiles carry no glow of their own)"""
    path = skia.Path(); path.moveTo(*pts[0])
    for q in pts[1:]: path.lineTo(*q)
    path.close()
    sh = skia.GradientShader.MakeRadial((cx, cy), r, [skia.Color4f(col[0], col[1], col[2], a), skia.Color4f(col[0], col[1], col[2], 0)])
    pt = skia.Paint(AntiAlias=True, Shader=sh, BlendMode=skia.BlendMode.kPlus)
    c.save(); c.clipPath(path, doAntiAlias=True); c.drawRect(skia.Rect(-100, -100, W + 100, H + 100), pt); c.restore()

def shot32(c, f, st):
    tk = 0 if f < F32_TIE[0] else (1 if f < F32_TIE[1] else 2)
    bt = int(blinking(f, F32_BLINK_T)); bm = int(blinking(f, F32_BLINK_M)) if not bt else 0
    with U.cam(c, st, (5, -3)):
        put_strip(c, B32, f, st["f0"], 16.0)
        win_glow(c, DRV_WIN, 900, 480, 520, (.92, .95, 1), .2)
        FC.put(c, B32.item("fg%d%d%d" % (tk, bt, bm)))


# ---------------------------------------------------------------------------------------- 33: THEO PROFILE - and not once (the wallet comes in)
F33_IN = 3125; F33_EASE = 10
F33_BLINK = (3150, 3192)
T33 = dict(hx=540, hy=640, r=196, yaw=-32)          # lead review: three-quarter to camera, both eyes, face 36 % of the width

def s33_build(blink=False, part="fg"):
    s = set_of(C.car_profile)
    L = s["fig_L"]; t = T33
    if part in ("tileA", "tileB"):
        return build(layers_of((strip_plane("winter_day", (-60, 150, 1140, 760), 61, part == "tileB"), dict(blur=2.2, haze=.2, haze_col="#e8eef4"))), strip_L(s["L"]))
    if part == "hand":
        hp = Plane()
        FC.sleeve(hp, (1240, 1180), (850, 930), L, (1, -.3), .3 * 150, col=PAL["max_coral"], shade=PAL["max_coral_sh"], cuff=mix(PAL["max_coral"], "#3a3040", .25),
                  w=.42 * 150, bend=.1, hold=lambda p_, h: C.wallet(p_, h[0] - 40, h[1] - 30, 120, ang=-10, L=L, rd=(1, -.3)))
        full = s32_none = None
        def th0(p):
            return C.person("theo", p, s, t["hx"], t["hy"], t["r"], yaw=t["yaw"], pitch=0, spec=SP(eyes="open", lid=.2, brows="calm", mouth="smile", look=(-.6, 0)),
                            bottom=U.chest_up(t["hy"], t["r"]), arms=[arm((330, 1020), .3 * t["r"], sh="near", bend=.2), arm((170, 1080), .3 * t["r"], sh="far", bend=-.2)])
        pt, _ = fig(th0)
        return build(layers_of(s["back"], pt, s["wheel"], hp), s["L"], figs=[pt, hp], cut=hp.a.copy(), lift=[(1880, 1990, (.14, .14, .18), .5)])
    def th(p):
        sp = SP(eyes="closed" if blink else "open", lid=.2, brows="calm", mouth="smile", look=(-.6, 0))
        return C.person("theo", p, s, t["hx"], t["hy"], t["r"], yaw=t["yaw"], pitch=0, spec=sp, bottom=U.chest_up(t["hy"], t["r"]),
                        arms=[arm((330, 1020), .3 * t["r"], sh="near", bend=.2), arm((170, 1080), .3 * t["r"], sh="far", bend=-.2)])
    pt, _ = fig(th)
    lay = layers_of(s["back"], pt, s["wheel"])
    if part == "fg":
        cut = np.maximum(np.maximum(s["back"][0][0].a * (1 - s["win"]), pt.a), s["wheel"][0][0].a)
        return build(lay, s["L"], figs=[pt], cut=cut, lift=[(1880, 1990, (.14, .14, .18), .5), (-60, 40, (.14, .14, .18), .4)])
    return build(lay, s["L"], figs=[pt], lift=[(1880, 1990, (.14, .14, .18), .5), (-60, 40, (.14, .14, .18), .4)])

B33 = CU.ShotBake("s33", {"full": lambda: s33_build(part="full"), "fg": lambda: s33_build(), "fg_bl": lambda: s33_build(True),
                          "hand": lambda: s33_build(part="hand"), "tileA": lambda: s33_build(part="tileA"), "tileB": lambda: s33_build(part="tileB")},
                  ref="full", median=34.0)

def shot33(c, f, st):
    with U.cam(c, st, (-4, 0)):
        put_strip(c, B33, f, st["f0"], -24.0)
        win_glow(c, [(-60, 170), (1140, 170), (1140, 730), (-60, 740)], 760, 420, 700, (.93, .95, 1), .22)
        FC.put(c, B33.item("fg_bl" if blinking(f, F33_BLINK) else "fg"))
        if f >= F33_IN:
            dx = 420 * (1 - ease_out((f - F33_IN + 1) / float(F33_EASE)))
            FC.put(c, B33.item("hand"), dx=dx, dy=dx * .25)


# ---------------------------------------------------------------------------------------- 34: WALLET CLOSE HIGH - coffee instead
F34 = dict(give=3222, hold=3225)
F34_BLINK = (3212, 3262)
M34 = dict(hx=720, hy=640, r=142, yaw=-30)
T34 = dict(hx=170, hy=560, r=128, yaw=34)

def s34_build(step="wallet", blink=False):
    s = set_of(C.car_high)
    L = s["fig_L"]; m, t = M34, T34; rd = (1, -.3)
    def th(p):
        sp = SP(eyes="closed" if blink and step != "give" else "half", lid=.3, brows="calm", mouth="smile", look=(.7, .4))
        return C.person("theo", p, s, t["hx"], t["hy"], t["r"], yaw=t["yaw"], pitch=22, spec=sp, bottom=U.chest_up(t["hy"], t["r"]), arms=[])
    pt, _ = fig(th)
    def mx(p):
        if step == "hold": sp = SP(eyes="closed" if blink else "open", lid=.2, brows="up", mouth="smile", look=(-.6, .1))
        else: sp = SP(eyes="open", lid=.2, brows="sad", mouth="flat", look=(-.7, .2))
        if step == "hold":
            hs = [arm((650, 960), .3 * m["r"], sh="near", bend=.3, hold=lambda p_, h: C.paper_cup(p_, h[0] + 40, h[1] - 50, 70, L, rd)),
                  arm((740, 990), .3 * m["r"], sh="far", bend=-.3)]
        else:
            hs = [arm((640, 1030), .3 * m["r"], sh="near", bend=.3, hold=lambda p_, h: C.wallet(p_, h[0] + 70, h[1] - 10, 130, ang=-6, L=L, rd=rd)),
                  arm((800, 1050), .3 * m["r"], sh="far", bend=-.3)]
        return C.person("max", p, s, m["hx"], m["hy"], m["r"], yaw=m["yaw"], pitch=24, spec=sp, look="worn", hood=False, duffel=False,
                        bottom=U.chest_up(m["hy"], m["r"]), arms=hs)
    pm, _ = fig(mx)
    tie = Plane(); tie_on(m, L, rd, .9)(tie)
    over = Plane()
    if step == "hold": C.wallet(over, 730, 1120, 130, ang=4, L=L, rd=rd)                  # the wallet pushed back into his lap
    hp = Plane()
    if step == "give":
        FC.sleeve(hp, (-80, 1000), (610, 980), L, rd, .3 * 128, col=PAL["theo_green"], shade=PAL["theo_green_sh"], cuff=mix(PAL["theo_green"], "#140c18", .3),
                  w=.4 * 128, bend=.15, hold=lambda p_, h: C.paper_cup(p_, h[0] + 30, h[1] - 60, 70, L, rd))
    lay = layers_of(s["back"], pt, pm, tie, over, hp, s["front"])
    return build(lay, s["L"], figs=[pt, pm, hp], shade=(1250, 1480, (.5, .5, .6), .4, .3), lift=[(1880, 1990, (.14, .14, .18), .5), (-60, 40, (.14, .14, .18), .4)])

B34 = CU.ShotBake("s34", {"wallet": lambda: s34_build(), "wallet_bl": lambda: s34_build(blink=True), "give": lambda: s34_build("give"),
                          "hold": lambda: s34_build("hold"), "hold_bl": lambda: s34_build("hold", True)}, ref="hold", median=34.0)

def shot34(c, f, st):
    k = ladder(f, [(F34["give"], "give"), (F34["hold"], "hold")], "wallet")
    if k != "give" and blinking(f, F34_BLINK): k += "_bl"
    with U.cam(c, st, (0, -4)):
        FC.put(c, B34.item(k))


# ---------------------------------------------------------------------------------------- 35: STEPS LOW - a year later (the colour slam)
F35_BLINK = (3330,)
M35 = dict(hx=500, hy=640, r=150, yaw=22)

def s35_build(blink=False, part="full"):
    s = set_of(C.steps)
    L = s["fig_L"]; m = M35; rd = (1, -.3)
    if part == "bg": return build(layers_of(s["back"], s["front"]), s["L"])
    def mx(p):
        sp = SP(eyes="closed" if blink else "open", lid=.1, brows="calm", mouth="smile", look=(.2, -.1))
        ring = lambda p_, h: FC.key_loop(p_, h[0] + 4, h[1] + 18, 150, ang=6, L=L, rd=rd)
        return C.person("max", p, s, m["hx"], m["hy"], m["r"], yaw=m["yaw"], pitch=-10, spec=sp, look="feet",
                        **LEGS("walk", m["hy"], m["r"]),
                        arms=[arm((770, 1010), .3 * m["r"], sh="near", bend=.25, hold=ring), arm((255, 1060), .3 * m["r"], sh="far", bend=-.25)])
    pm, _ = fig(mx)
    return build(layers_of(s["back"], s["front"], pm), s["L"], figs=[pm], cut=pm.a.copy(), lift=summer_lift(),
                 shade=(1250, 1480, (.66, .6, .66), .35, .25))

B35 = CU.ShotBake("s35", {"bg": lambda: s35_build(part="bg"), "max": lambda: s35_build(), "max_bl": lambda: s35_build(True),
                          "ref": lambda: dict(s35_build(), cut=None)}, ref="ref", fixed=(.055, 1.15))

def shot35(c, f, st):
    t = (f - st["f0"]) / float(st["f1"] - st["f0"])
    bob = -abs(math.sin((f - st["f0"]) * math.pi / 18.0)) * 12                         # a climbing step every 18 f
    with U.cam(c, st, (0, -3)):
        FC.put(c, B35.item("bg"))
        FC.put(c, B35.item("max_bl" if blinking(f, F35_BLINK) else "max"), dy=bob + 30 * (1 - t), scale=1.0 + .05 * t, about=(500, 1900))


# ---------------------------------------------------------------------------------------- 36: DOOR KEY - back on his feet (the rope-loop key on his ring)
F36 = [(3404, "turned"), (3407, "ajar"), (3410, "open"), (3416, "open_b"), (3422, "open_c")]
F36_BLINK = (3440,)
M36 = dict(hx=640, hy=520, r=150, yaw=-30)
D36 = dict(shut=(0.0, 0, 4), turned=(0.0, 1, 16), ajar=(.45, 1, -14), open=(1.0, 1, 10), open_b=(1.0, 1, -6), open_c=(1.0, 1, 2))

def s36_build(step="shut", blink=False):
    o, turned, swing = D36[step]
    s = C.door(o) if 0 < o < 1 else set_of(C.door, o > 0)
    L = s["fig_L"]; m = M36; rd = (1, -.3)
    lx, ly = s["lock"]
    def mx(p):
        warm = o > .3
        sp = SP(eyes="closed" if blink else ("happy" if warm else "open"), lid=.1, brows="up" if warm else "calm", mouth="smile", look=(-.6, .7))
        return C.person("max", p, s, m["hx"], m["hy"], m["r"], yaw=m["yaw"], pitch=12, spec=sp, look="feet", **LEGS("stand", m["hy"], m["r"]),
                        arms=[arm((lx + 30, ly + 30), .3 * m["r"], sh="near", bend=.35), arm((m["hx"] + 1.3 * m["r"], m["hy"] + 3.1 * m["r"]), .3 * m["r"], sh="far", bend=-.25)])
    pm, _ = fig(mx)
    key = Plane()                                                             # the key in the lock, the ring and THE SPARE on its rope loop
    kang = 90 if turned else 0
    a = math.radians(kang)
    key.stroke([(lx, ly - 20), (lx + 40 * math.cos(a), ly - 20 + 40 * math.sin(a))], 12, 10, "#c8ccd0", taper=(0, 0))
    form(key, ellipse(lx + 52 * math.cos(a), ly - 20 + 52 * math.sin(a), 24, 18, rot=kang), "#c8ccd0", shade="#6a7078", light=L, core=.1, ink=5, ink_col=C.INK)
    rx, ry = lx + 30 * math.cos(a) + 6, ly + 6 + 30 * math.sin(a)
    key.stroke([(rx - 22, ry), (rx, ry - 22), (rx + 22, ry), (rx, ry + 22), (rx - 22, ry)], 6, 6, "#b8bcc0", taper=(0, 0))
    FC.key_loop(key, rx, ry + 20, 190, ang=swing, L=L, rd=rd)
    hand = Plane(); FC.ball(hand, lx + 30, ly + 30, .3 * m["r"], L, rd)       # the hand over the key head
    return build(layers_of(s["back"], pm, key, hand), s["L"], figs=[pm, key], lift=summer_lift(), shade=(1250, 1480, (.6, .56, .62), .45, .3))

B36 = CU.ShotBake("s36", {k: (lambda k=k: s36_build(k)) for k in D36} | {"shut_bl": lambda: s36_build("shut", True), "open_c_bl": lambda: s36_build("open_c", True)},
                  ref="open_c", fixed=(.03, 1.15))

def shot36(c, f, st):
    k = ladder(f, F36, "shut")
    if k in ("shut", "open_c") and blinking(f, F36_BLINK): k += "_bl"
    with U.cam(c, st, (0, -3)):
        FC.put(c, B36.item(k))


# ---------------------------------------------------------------------------------------- 37: COUNTER LOW - the dead phone, the cobweb, the spider
F37_HUM = 12; F37_BLINK = (3490,)
M37 = dict(hx=640, hy=560, r=112, yaw=26)
PH37 = (430, 1110); BOWL37 = (850, 1040)

def s37_build(hum=0, blink=False):
    s = set_of(C.kitchen, "COUNTER_LOW")
    L = s["fig_L"]; m = M37; rd = (1, -.3)
    def mx(p):
        sp = SP(eyes="closed" if blink else "half", lid=.4, brows="calm", mouth="hum" if hum else "smile", look=(.6, .2))
        return C.person("max", p, s, m["hx"], m["hy"] + (3 if hum else 0), m["r"], yaw=m["yaw"] + (4 if hum else 0), pitch=6 + (4 if hum else 0), spec=sp,
                        look="feet", bottom=U.chest_up(m["hy"], m["r"]),
                        arms=[arm((860, 790), .3 * m["r"], sh="near", bend=.3), arm((520, 870), .3 * m["r"], sh="far", bend=-.25)])
    pm, _ = fig(mx); clip_y(pm, None, 902)
    near = Plane()
    C.fruit_bowl(near, BOWL37[0], BOWL37[1], 230)
    FC.phone(near, PH37[0], PH37[1], 200, ang=-78, L=L, rd=rd, face="down", dust=.7)
    C.cobweb(near, (PH37[0] + 150, PH37[1] - 50), (BOWL37[0] - 100, BOWL37[1] - 50), sag=26, n=6)
    C.cobweb(near, (PH37[0] + 120, PH37[1] - 30), (BOWL37[0] - 60, BOWL37[1] - 80), sag=10, n=3)
    C.spider(near, (PH37[0] + BOWL37[0]) / 2 + 30, BOWL37[1] - 10, 13)
    return build(layers_of(s["back"], s["wall"], pm, s["counter"], near), s["L"], figs=[pm, near], lift=summer_lift(),
                 shade=(1250, 1480, (.58, .56, .62), .4, .3))

B37 = CU.ShotBake("s37", {"a": lambda: s37_build(), "b": lambda: s37_build(1), "a_bl": lambda: s37_build(0, True)}, ref="a", fixed=(.03, 1.15))

def shot37(c, f, st):
    k = "b" if ((f - st["f0"]) // F37_HUM) % 2 else "a"
    if k == "a" and blinking(f, F37_BLINK): k = "a_bl"
    with U.cam(c, st, (0, -3)):
        FC.put(c, B37.item(k))


# ---------------------------------------------------------------------------------------- 38/39: KITCHEN WIDE - the group chat woke up / Bro, party Saturday?
F38_TORN = 3533; F38_TURN = 3547
F39 = dict(half=3654, out=3657, pop=3675)
F39_BLINK = (3705, 3745)
M38 = dict(hx=820, hy=640, r=150)
PH38 = (250, 950); BOWL38 = (520, 950)
LAY39 = [("gym", 140, 560, 86), ("suit", 350, 545, 86), ("gamer", 560, 560, 86), ("selfie", 225, 770, 92), ("boba", 435, 760, 92), ("beats", 630, 770, 92)]
FRONT39 = (-.15, -.3, .94)                    # the six front-lit (a fill from the room), not dark against the sun
M39 = dict(hx=880, hy=830, r=118)                     # critic FIN-12: his whole face inside x 60-1020
WIN38 = (60, 150, 720, 902)

def k_max(s, look="mug", blink=False, m=None):
    """Max at the right with his mug: mug (humming at it), turn (to the phone on the counter), window (to the six, brows up)"""
    L = s["fig_L"]; m = m or M38; rd = (1, -.3)
    yaw, sp = {"mug": (-12, SP(eyes="half", lid=.3, brows="calm", mouth="hum", look=(-.1, .6))),
               "turn": (-46, SP(eyes="open", lid=0, brows="up", mouth="flat", look=(-.8, .5))),
               "window": (-38, SP(eyes="open", lid=0, brows="raised", mouth="o", look=(-.9, -.25)))}[look]
    if blink: sp["eyes"] = "closed"
    def mx(p):
        mug = lambda p_, h: FC.mug(p_, h[0] - 10, h[1] - 30, 80, L=L, rd=rd, steam=True)
        return C.person("max", p, s, m["hx"], m["hy"], m["r"], yaw=yaw, pitch=4, spec=sp, look="feet", **LEGS("stand", m["hy"], m["r"]),
                        arms=[arm((m["hx"] - 120, m["hy"] + 2.25 * m["r"]), .3 * m["r"], sh="near", bend=.35, hold=mug),
                              arm((m["hx"] + 1.3 * m["r"], m["hy"] + 3.1 * m["r"]), .3 * m["r"], sh="far", bend=-.25)])
    pm, _ = fig(mx)
    return pm

def s38_build(part="bg", hop=0, torn=False, look="mug", blink=False):
    if part == "bg39":                       # 39: Max is at the edge, so the bright tiles fill the band: a darker field under the words
        st = s38_build("bg"); st["shade"] = (1250, 1480, (.5, .48, .58), .62, .35)
        hd = Plane()                         # the cabinet handles and their gaps: real darks below the band (the push-in loses the others)
        for xx in (90, 420):
            form(hd, spline([(xx, 1550), (xx + 120, 1546), (xx + 122, 1570), (xx + 2, 1574)], t=.5), "#2a2622", shade="#0a0908", light=(0, -.6, .8), core=.2, ink=6, ink_col=C.INK)
        hd.flat(C.rect(-60, 1448, 662, 1500), "#0e0d0e"); hd.stroke([(-60, 1449), (662, 1449)], 3, 3, "#3a3632", taper=(0, 0))   # the drawer gap
        st["layers"] = st["layers"] + layers_of(hd); return st
    s = set_of(C.kitchen, "KITCHEN_WIDE")
    L = s["fig_L"]; rd = (1, -.3)
    bowl = Plane(); C.fruit_bowl(bowl, BOWL38[0], BOWL38[1], 200)
    if part == "bg":
        return build(layers_of(s["back"], s["wall"], s["counter"], bowl), s["L"], lift=summer_lift())
    if part == "max":
        pm = k_max(s, look, blink)
        return build(layers_of(s["back"], s["wall"], s["counter"], bowl, pm), s["L"], figs=[pm], cut=pm.a.copy(), lift=summer_lift())
    if part == "phone":
        ph = Plane()
        lift_ = (0, 16, 26)[hop]; tilt = (0, -8, 6)[hop]
        x, y = PH38[0], PH38[1] - lift_
        FC.phone(ph, x, y, 150, ang=-80 + tilt, L=L, rd=rd, face="down", dust=.5)
        if hop:                                                                # drawn buzz ticks (no sound)
            for sg in (-1, 1):
                for j in range(3):
                    a = math.radians(-40 + j * 40); r0, r1 = 170, 205 + 10 * hop
                    ph.stroke([(x + sg * r0 * math.cos(a), y + r0 * .55 * math.sin(a)), (x + sg * r1 * math.cos(a), y + r1 * .55 * math.sin(a))], 6, 4, "#3a2a22", taper=(0, .3))
        ph.add(ellipse(x, y + 20, 190, 70), "#fff4d0", alpha=.25 + .12 * hop, blur=30)
        a_, b_ = (x + 140, y - 10), (BOWL38[0] - 80, BOWL38[1] - 50)
        C.cobweb(ph, a_, b_, sag=18, n=5, torn=torn)
        if not torn: C.spider(ph, (a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2 + 22, 11)
        return build(layers_of(s["back"], s["wall"], s["counter"], bowl, ph), s["L"], figs=[ph], cut=ph.a.copy(), lift=summer_lift())
    if part == "spider":
        sp_ = Plane(); C.spider(sp_, 400, 900, 11)
        return build(layers_of(s["back"], s["wall"], s["counter"], bowl, sp_), s["L"], cut=sp_.a.copy(), lift=summer_lift())
    if part == "ref":
        pm = k_max(s, "turn")
        return build(layers_of(s["back"], s["wall"], s["counter"], bowl, pm), s["L"], figs=[pm], lift=summer_lift())

_b38 = {"bg": lambda: s38_build("bg"), "bg39": lambda: s38_build("bg39"), "ref": lambda: s38_build("ref"), "spider": lambda: s38_build("spider")}
for _lk in ("mug", "turn", "window"):
    _b38["max_" + _lk] = (lambda lk=_lk: s38_build("max", look=lk)); _b38["max_%s_bl" % _lk] = (lambda lk=_lk: s38_build("max", look=lk, blink=True))
for _h in (0, 1, 2):
    for _t in (0, 1): _b38["ph%d%d" % (_h, _t)] = (lambda h=_h, t=_t: s38_build("phone", hop=h, torn=bool(t)))

def s39_build(part="six", step="grin"):
    s = set_of(C.kitchen, "KITCHEN_WIDE")
    blow = {"grin": None, "half": .45, "out": 1.0, "pop": 1.0}[step]
    six = six_planes(s, LAY39, blow=blow, popper="popped" if step == "pop" else "ready", clip=WIN38, yaw=16, front_lit=FRONT39, blow_k=1.9)
    bowl = Plane(); C.fruit_bowl(bowl, BOWL38[0], BOWL38[1], 200)
    cut = np.zeros((H, W), np.float32)
    for p in six: cut = np.maximum(cut, p.a)
    lay = layers_of(s["back"], *six, s["wall"], s["counter"], bowl)
    if part in ("ref", "max39", "max39_bl"):
        pm = k_max(s, "window", blink=part == "max39_bl", m=M39)
        if part == "ref": return build(lay + layers_of(pm), s["L"], figs=six + [pm], lift=summer_lift())
        return build(lay + layers_of(pm), s["L"], figs=[pm], cut=pm.a.copy(), lift=summer_lift())
    return build(lay, s["L"], figs=six, cut=cut, lift=summer_lift())

for _st in ("grin", "half", "out", "pop"): _b38["six_" + _st] = (lambda st_=_st: s39_build("six", st_))
_b38["ref39"] = lambda: s39_build("ref")
_b38["max39"] = lambda: s39_build("max39"); _b38["max39_bl"] = lambda: s39_build("max39_bl")
B38 = CU.ShotBake("s38", _b38, ref="ref", fixed=(.055, 1.12))

def settle(f, f_swap, k0, f_end):
    if f < f_swap or f >= f_end: return 1.0
    return 1.0 + (k0 - 1.0) * (1 - (f - f_swap) / float(f_end - f_swap))

def shot38(c, f, st):
    hop = ((f - st["f0"]) // 2) % 3
    torn = f >= F38_TORN
    look = "turn" if f >= F38_TURN else "mug"
    with U.cam(c, st, (0, 0)):
        FC.put(c, B38.item("bg"))
        dxp = min(60.0, (f - st["f0"]) * .8)                                        # it hops along the counter
        FC.put(c, B38.item("ph%d%d" % (hop, int(torn))), dx=dxp, scale=settle(f, F38_TORN, 1.06, F38_TORN + 6), about=(PH38[0] + dxp, PH38[1]))
        if torn:                                                                     # the spider bails out on its thread
            t = ease_out((f - F38_TORN) / 14.0); sy = -40 + 150 * t + 6 * math.sin((f - F38_TORN) * .35) * t
            top = (BOWL38[0] - 80, BOWL38[1] - 50)
            sx = 400 - top[0]
            pt = skia.Paint(AntiAlias=True, Color=skia.Color4f(.94, .95, .97, .8), StrokeWidth=1.6, Style=skia.Paint.kStroke_Style)
            c.drawLine(top[0], top[1] - 60, top[0], 900 + sy - 12, pt)
            FC.put(c, B38.item("spider"), dx=top[0] - 400, dy=sy)
        FC.put(c, B38.item("max_" + look), scale=settle(f, F38_TURN, 1.04, F38_TURN + 6), about=(M38["hx"], 1900))

def confetti_live(c, f, f0, n=60, seed=39, box=(60, 300, 760, 700)):
    """falling confetti on drawn paths after the pop (each piece on its own drift and flutter)"""
    if f < f0: return
    r_ = np.random.default_rng(seed); x0, y0, x1, y1 = box; t = f - f0
    cols = ["#ffd040", "#40c8e0", "#f06aa0", "#8ad040", "#b07aff", "#ff8a3a"]
    for k in range(n):
        x = r_.uniform(x0, x1); y = r_.uniform(y0, y1); v = r_.uniform(4, 8); ph = r_.uniform(0, 6.28); col = cols[k % 6]
        yy = y + v * t - max(0, 18 - t) * 2.5; xx = x + math.sin(t * .15 + ph) * 14 + t * .6
        if yy > 1280: continue
        w_ = 8 * abs(math.cos(t * .25 + ph)) + 2
        cc = skia.Color4f(*[int(col[i:i + 2], 16) / 255.0 for i in (1, 3, 5)], 1.0)
        c.save(); c.translate(xx, yy); c.rotate((ph * 57 + t * 9) % 360)
        c.drawRect(skia.Rect(-w_ / 2, -3.5, w_ / 2, 3.5), skia.Paint(AntiAlias=True, Color=cc)); c.restore()

def shot39(c, f, st):
    k = ladder(f, [(F39["half"], "half"), (F39["out"], "out"), (F39["pop"], "pop")], "grin")
    sc = settle(f, F39["out"], 1.06, F39["out"] + 8) if k == "out" else settle(f, F39["pop"], 1.04, F39["pop"] + 6)
    mk = "max39_bl" if blinking(f, F39_BLINK) else "max39"
    with U.cam(c, st, (0, -3)):
        FC.put(c, B38.item("bg39"))
        FC.put(c, B38.item("six_" + k), scale=sc, about=(390, 900))
        FC.put(c, B38.item(mk))
        confetti_live(c, f, F39["pop"])


# ---------------------------------------------------------------------------------------- 40: SMILE CLOSE LOW - Max just smiled
F40 = [(3798, "half"), (3804, "warm"), (3807, "lift1"), (3810, "lift2"), (3813, "lift3")]
F40_BLINK = (3832,)
M40 = dict(hx=560, hy=720, r=180, yaw=-26)
LAY40 = [("gym", 50, 700, 62), ("selfie", 190, 760, 62), ("suit", 320, 690, 58), ("boba", 800, 690, 58), ("gamer", 930, 760, 62), ("beats", 1050, 700, 62)]

def s40_build(step="polite", blink=False):
    s = set_of(C.kitchen, "SMILE_CLOSE")
    L = s["fig_L"]; m = M40; rd = (1, -.3)
    six = six_planes(s, LAY40, blow=1.0, popper="popped", clip=(-60, 60, 900, 960), yaw=10)
    face = dict(polite=SP(eyes="open", lid=.15, brows="calm", mouth="flat", look=(-.6, -.2)),
                half=SP(eyes="open", lid=.3, brows="calm", mouth="smirk", look=(-.6, -.2)))
    sp = face.get(step, SP(eyes="happy", lid=.45, brows="calm", mouth="smile", look=(-.6, -.2)))
    if blink: sp["eyes"] = "closed"
    lift = {"lift1": .33, "lift2": .66, "lift3": 1.0}.get(step, 0.0)
    def mx(p):
        hand = (370 - 40 * lift, 1010 - 120 * lift)
        mug = lambda p_, h: FC.mug(p_, h[0] - 8, h[1] - 36, 96, L=L, rd=rd)
        return C.person("max", p, s, m["hx"], m["hy"] - (4 if step != "polite" else 0), m["r"], yaw=m["yaw"], pitch=-8, spec=sp, look="feet",
                        bottom=U.chest_up(m["hy"], m["r"]),
                        arms=[arm(hand, .3 * m["r"], sh="near", bend=.35, hold=mug), arm((m["hx"] + 1.35 * m["r"], m["hy"] + 3.0 * m["r"]), .3 * m["r"], sh="far", bend=-.25)])
    pm, _ = fig(mx)
    soft = [(p, dict(blur=3.5)) for p in six]
    return build(layers_of(s["back"], *soft, s["wall"], pm), s["L"], figs=[pm], lift=summer_lift(), shade=(1250, 1480, (.5, .48, .58), .62, .35))

B40 = CU.ShotBake("s40", {k: (lambda k=k: s40_build(k)) for k in ("polite", "half", "warm", "lift1", "lift2", "lift3")} |
                  {"polite_bl": lambda: s40_build("polite", True), "lift3_bl": lambda: s40_build("lift3", True)}, ref="warm", fixed=(.03, 1.12))

def shot40(c, f, st):
    k = ladder(f, F40, "polite")
    if k in ("polite", "lift3") and blinking(f, F40_BLINK + (3780,)): k += "_bl"
    with U.cam(c, st, (3, 0)):
        FC.put(c, B40.item(k))


# ---------------------------------------------------------------------------------------- 41: TURN WALK - and called Theo (the blowers droop)
F41_DROOP = 3867; F41_STEP = 3                         # a 3 f ripple left to right: 3867 .. 3882 (BOBA's hat on 'Theo')
F41_BLINK = (3905,)
M41 = dict(hx=520, hy=650, r=150, yaw=20)
LAY41 = [("gym", 80, 700, 62), ("selfie", 192, 712, 62), ("suit", 302, 700, 60), ("boba", 808, 712, 60), ("gamer", 912, 700, 62), ("beats", 1012, 712, 60)]
BANG41 = {k: -90 for k, *_ in LAY41}                   # blowers straight UP: nothing above them, clear of every head
HANG41 = dict(gym=62, selfie=62, suit=118, boba=62, gamer=118, beats=118)   # drooped: hanging limp down and out over the chests, away from Max

def s41_build(part="bg", n=0, blink=False):
    s = set_of(C.kitchen, "TURN_WALK")
    L = s["fig_L"]; m = M41; rd = (1, -.3)
    order = [k for k, *_ in LAY41]
    droop = {k: (1.0 if i < n else 0.0) for i, k in enumerate(order)}
    six = six_planes(s, LAY41, blow=1.0, droop=droop, popper="popped", clip=s["win"], boba_hat=n >= 6, yaw=14, front_lit=(0, -.2, .98), blow_k=3.9,
                     blow_ang=BANG41, hang=HANG41)
    soft = [(p, {}) for p in six]                  # sharp (critic: the droop must read at 270x480)
    base = layers_of(s["back"], *soft, s["wall"])
    if part == "bg": return build(base, s["L"], lift=summer_lift(), shade=(1250, 1480, (.5, .48, .58), .62, .35))
    def mx(p):
        sp = SP(eyes="closed" if blink else "happy", lid=.35, brows="calm", mouth="smile", look=(.1, 0))
        ph = lambda p_, h: FC.phone(p_, h[0] - 6, h[1] - 10, 58, ang=-14, L=L, rd=rd, face="down")
        return C.person("max", p, s, m["hx"], m["hy"], m["r"], yaw=m["yaw"], pitch=0, spec=sp, look="feet", **LEGS("walk", m["hy"], m["r"]),
                        arms=[arm((m["hx"] + .98 * m["r"], m["hy"] + .2 * m["r"]), .3 * m["r"], sh="near", bend=.15, hold=ph),
                              arm((m["hx"] - 1.3 * m["r"], m["hy"] + 3.1 * m["r"]), .3 * m["r"], sh="far", bend=-.25)])
    pm, _ = fig(mx)
    return build(base + layers_of(pm), s["L"], figs=[pm], cut=pm.a.copy() if part == "max" else None, lift=summer_lift(),
                 shade=(1250, 1480, (.5, .48, .58), .62, .35))

B41 = CU.ShotBake("s41", {"bg%d" % n: (lambda n=n: s41_build("bg", n)) for n in range(7)} |
                  {"max": lambda: s41_build("max"), "max_bl": lambda: s41_build("max", blink=True), "ref": lambda: s41_build("ref")},
                  ref="ref", fixed=(.03, 1.12))

def shot41(c, f, st):
    n = 0 if f < F41_DROOP else min(6, 1 + (f - F41_DROOP) // F41_STEP)
    t = (f - st["f0"]) / float(st["f1"] - st["f0"])
    bob = -abs(math.sin((f - st["f0"]) * math.pi / 16.0)) * 10
    with U.cam(c, st, (0, -3)):
        FC.put(c, B41.item("bg%d" % n))
        FC.put(c, B41.item("max_bl" if blinking(f, F41_BLINK) else "max"), dy=bob, scale=1.0 + .06 * t, about=(520, 1900))


SHOTS = {7: shot7, 8: shot8, 27: shot27, 28: shot28, 29: shot29, 30: shot30, 31: shot31, 32: shot32, 33: shot33, 34: shot34, 35: shot35,
         36: shot36, 37: shot37, 38: shot38, 39: shot39, 40: shot40, 41: shot41, 43: shot43, 44: shot44}
