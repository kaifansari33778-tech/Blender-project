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
    pm, am = fig(mx)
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
                        arms=[arm((s["wheel_xy"][0] - 40, s["wheel_xy"][1] - 120), .28 * m["r"], sh="far", bend=.3),
                              arm(mug_hand, .28 * m["r"], sh="near", bend=.25, hold=hold)])
    pm, am = fig(mx)
    figs = [pm]; top = []
    clock = Plane(); C.dash_clock(clock, True)
    if beats:
        b = B8P; sq = 1.0 if beats == 2 else .96
        def bt(p):
            sp = SP(eyes="happy", brows="up", mouth="smile", look=(0, 0))
            return C.person("beats", p, s, b["hx"], b["hy"] + (0 if beats == 2 else 14), b["r"] * sq, yaw=b["yaw"], pitch=-4, spec=sp, pose="sit",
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

def night_band(k=.55):
    """the caption band's field: a cool dark multiply (REAL is red: luma < 90, r - b <= 10)"""
    return (1230, 1500, (.42, .46, .6), k, .5)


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
                        snow=.3, bottom=U.chest_up(hy, m["r"]),
                        arms=[arm((m["hx"] + 40, hy + 2.55 * m["r"]), .3 * m["r"], sh="near", bend=.25, hold=phone_lap(m["r"], s["fig_L"], (1, -.3))),
                              arm((m["hx"] - 70, hy + 2.65 * m["r"]), .3 * m["r"], sh="far", bend=-.2)])
    pm, am = fig(mx); figs = [pm]
    duf = Plane(); FC.duffel(duf, 560, 1090, 150, L=s["fig_L"], rd=(1, -.3))
    layers = [s["back"], duf, pm]
    if arrive:
        t = T27
        def th(p):
            sp = SP(eyes="open", lid=.2, brows="calm", mouth="smile", look=(-.6, .1))
            return C.person("theo", p, s, t["hx"], t["hy"], t["r"], yaw=t["yaw"], pitch=0, spec=sp, winter=True, snow=.6, bottom=U.chest_up(t["hy"], t["r"]),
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
                        bottom=U.chest_up(m["hy"], m["r"]),
                        arms=[arm((m["hx"] + 60, m["hy"] + 2.9 * m["r"]), .3 * m["r"], sh="near", bend=.25), arm((m["hx"] - 60, m["hy"] + 2.95 * m["r"]), .3 * m["r"], sh="far", bend=-.2)])
    bags = Plane()
    if set_:
        FC.grocery_bag(bags, 470, 1205, 230, L=s["fig_L"], rd=(1, -.3), kind="bread"); FC.grocery_bag(bags, 560, 1225, 220, L=s["fig_L"], rd=(1, -.3), kind="oranges")
    def th(p):
        sp = SP(eyes="open", lid=.25, brows="calm", mouth="smile", look=(-.5, .2) if not set_ else (-.7, 0))
        if set_: hands = [arm((585, 1040), .3 * t["r"], sh="near", bend=.25), arm((t["hx"] + 1.2 * t["r"], t["hy"] + 3.0 * t["r"]), .3 * t["r"], sh="far", bend=-.2)]
        else: hands = [arm((560, 930), .3 * t["r"], sh="near", bend=.3, hold=bag("bread", 230, s["fig_L"], (1, -.3))),
                       arm((t["hx"] + .3 * t["r"], t["hy"] + 2.0 * t["r"]), .3 * t["r"], sh="far", bend=-.25, hold=bag("oranges", 220, s["fig_L"], (1, -.3)))]
        return C.person("theo", p, s, t["hx"], t["hy"], t["r"], yaw=t["yaw"], pitch=6, spec=sp, winter=True, snow=.5, bottom=U.chest_up(t["hy"], t["r"]), arms=hands)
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
                        bottom=U.chest_up(m["hy"], m["r"]),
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
M44 = dict(hx=380, hy=680, r=130, yaw=-28)
T44 = dict(hx=880, hy=760, r=220, yaw=-112)

def s44_build(step="look", blink=False):
    s = set_of(C.shelter, tuple(sorted(L44.items())))
    m, t = M44, T44; L, rd = s["fig_L"], (1, -.3)
    def mx(p):
        sp = SP(eyes="closed" if blink else "open", lid=.3, brows="up", mouth="smile" if step == "took" else "flat", look=(.6, .1) if step != "took" else (.4, .5))
        h = (m["hx"] + 150, m["hy"] + 2.4 * m["r"]) if step == "took" else (m["hx"] + 70, m["hy"] + 3.0 * m["r"])
        hold = (lambda p_, h_: FC.prop("orange", p_, h_[0] + 4, h_[1] - 26, 34, L=L, rd=rd) if hasattr(FC, "orange") or True else None) if step == "took" else None
        return C.person("max", p, s, m["hx"], m["hy"], m["r"], yaw=m["yaw"], pitch=0, spec=sp, look="worn", hood=False, snow=.15, bottom=U.chest_up(m["hy"], m["r"]),
                        arms=[arm(h, .3 * m["r"], sh="near", bend=.25, hold=(lambda p_, h_: C.orange(p_, h_[0] + 6, h_[1] - 30, 34, L, rd)) if step == "took" else None),
                              arm((m["hx"] - 1.2 * m["r"], m["hy"] + 3.05 * m["r"]), .3 * m["r"], sh="far", bend=-.2)])
    bags = Plane(); FC.grocery_bag(bags, 640, 1250, 250, L=L, rd=rd, kind="oranges")
    def th(p):
        sp = SP(eyes="open", brows="calm", mouth="smile", look=(-.5, 0))
        hand = (600, 960) if step == "pass_" else (760, 1180)
        hold = (lambda p_, h_: C.orange(p_, h_[0] - 20, h_[1] - 30, 36, L, rd)) if step == "pass_" else None
        return C.person("theo", p, s, t["hx"], t["hy"], t["r"], yaw=t["yaw"], pitch=0, spec=sp, winter=True, snow=.5, bottom=U.chest_up(t["hy"], t["r"]),
                        arms=[arm(hand, .3 * t["r"], sh="near", bend=.2, hold=hold)])
    pm, am = fig(mx); pt, at = fig(th)
    return build(layers_of(s["back"], pm, bags, pt, s["front"]), s["L"], figs=[pm, pt, bags], shade=night_band(.6),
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


SHOTS = {7: shot7, 8: shot8, 27: shot27, 28: shot28, 29: shot29, 43: shot43, 44: shot44}
