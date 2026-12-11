"""shots_C.py - Artist C, old_mountain: shots 7, 8, 12, 26, 38, 42-58 (the village, the montage end, the porch years later, the lesson,
the modern rhymes, the empty mat). People ONLY from Artist A's shared cast (mountain_cast, read-only); places: A's Pass and Room for the
village / room shots, C's own sets (cast_C.py) for the modern rhymes 52-56.
Method (dog_farmer C): every drawing state is one finished picture (set planes + figure planes + the set's light pass + ONE fixed grade
per shot, fitted on the shot's reference state; neutral darks; one per-channel black level measured where the camera shows), kept in
build/cache_C/ keyed on mountain_cast.py + depthlight.py + cast_C.py + cutil_C.py + the builder sources + this module's constants.
Per frame: the state from a LATCHED swap ladder (no pop-backs), in-betweens of 12 f on sincere eases (no overshoot), the shot camera
with a slow drift, the source tag outside the camera."""
import sys, os, math
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import mountain_cast as MC
import shotutil as U
import cast_C as C
import cutil_C as CU
from mountain_cast import D, Plane, form, ellipse, spline, poly, rast, mix, Mask

W, H = 1080, 1920
HS = MC.HSPEC
EASE_N = 12                      # sincere eases (motion notes): 12 frames, no overshoot


# ====================================================================================== shared helpers
_SETS = {}
def set_of(name, *a, **k):
    key = (name, a, tuple(sorted(k.items())))
    if key not in _SETS: _SETS[key] = C.SETS[name](*a, **k)
    return _SETS[key]

def fig(fn):
    p = Plane(); a = fn(p) or {}; return p, a

def assemble(s, figs, top=(), keep=None, extra_glow=()):
    """the set's back planes, the figures, the set's front planes (duvet, awning, near panel), then anything on top (hands over a duvet)"""
    layers = list(s["back"]) + [(p, {}) for p in figs] + list(s["front"]) + [(p, {}) for p in top]
    occ = np.zeros((H, W), np.float32)
    for p in list(figs) + list(top): occ = np.maximum(occ, p.a)
    occ = cv2.GaussianBlur(occ, (0, 0), 6)
    L = dict(s["L"]); L["glow"] = list(L.get("glow", [])) + list(extra_glow)
    return dict(layers=layers, L=L, occl=occ, keep=keep)

def lerp(a, b, t): return a + (b - a) * t
def lerp2(a, b, t): return (lerp(a[0], b[0], t), lerp(a[1], b[1], t))

def land(st, actor, names, frame):
    """the frame a swap latches on (held from there; never earlier than the shot's own frame)"""
    U.latched(st, actor, names, frame, int(st.get("f0", 0)))
    return U._LATCH[(int(st.get("f0", 0)), actor, tuple(names), frame)]

def ease_step(f, f_land, n=EASE_N, steps=4):
    """the in-between index 0..steps for a 12 f ease on threes, starting at the landing frame"""
    if f < f_land: return 0
    return min(steps, int((f - f_land) / (n / steps)) + 1)

TS = [0.0, .2, .5, .8, 1.0]      # eased in-between positions (ease_io on quarters, rounded)

def blinking(f, starts): return any(s <= f < s + 3 for s in starts)

def mods(kind, p, hx, hy, r, yaw, pitch, spec, s, **kw):
    """an A modern figure lit by the set (front fill + the set's rim toward its source)"""
    return MC.modern(kind, p, hx, hy, r, yaw=yaw, pitch=pitch, spec=spec, L=s["fig_L"], rd=s["rd"](hx, hy)[:2], rim=s["rim"], **kw)


# ====================================================================================== 52: the bus shelter at dawn
M52 = dict(hx=320, hy=790, r=225, yaw=24)           # the diagnosis man, near left
W52 = dict(hx=800, hy=650, r=100, yaw=-30)          # the diagnosis woman, far right on the bench end
F52 = (5063, 5153, 5121)

def s52_build(t=0.0, blink=False):
    s = set_of("shelter")
    m, w = M52, W52
    def man(p):
        hy = m["hy"] + 14 * t; r = m["r"]
        hand = lerp2((m["hx"] + .78 * r, m["hy"] + 1.6 * r), (m["hx"] + .55 * r, m["hy"] + 1.92 * r), t)
        spec = HS(eyes="closed" if blink else ("open" if t < .5 else "half"), brows="up" if t < .5 else "sad", mouth="flat",
                  look=lerp2((.25, 0), (.1, .5), t), lid=.05 + .25 * t)
        def hold(p_, h):
            MC.letter(p_, h[0] + .15 * r, h[1] - .3 * r, .78 * r, lerp(-12, 8, t), s["fig_L"], (1, -.3))
        return mods("diag_man", p, m["hx"], hy, r, m["yaw"], lerp(-4, 16, t), spec, s, bottom=U.chest_up(hy, r),
                    arms=[dict(sh="near", hand=hand, hr=.3 * r, bend=.35, wristband=True, hold=hold)])
    def woman(p):
        r = w["r"]
        hand = lerp2((w["hx"] - .55 * r, w["hy"] + 2.35 * r), (w["hx"] - .15 * r, w["hy"] + 3.2 * r), t)
        spec = HS(eyes="open", brows="up" if t < .5 else "calm", mouth="flat", look=(-.2, 0), lid=.08)
        def hold(p_, h):
            if t < .9: MC.letter(p_, h[0] - .1 * r, h[1] - .25 * r, .95 * r * (1 - .5 * t), lerp(10, 60, t), s["fig_L"], (-1, -.3))
        return mods("diag_woman", p, w["hx"], w["hy"], r, w["yaw"], 0, spec, s, bottom=4.9,
                    arms=[dict(sh="near", hand=hand, hr=.3 * r, bend=.3, wristband=True, hold=hold)])
    pw, aw = fig(woman); pm, am = fig(man)
    near = C.shelter_near()
    return assemble(s, [pw], top=[near, pm])

STATES52 = {"t%d" % i: (lambda i=i: s52_build(TS[i])) for i in range(5)}
STATES52["bl"] = lambda: s52_build(0.0, True)
B52 = CU.ShotBake("s52", STATES52, ref="t0", median=34.0)

def shot52(c, f, st):
    fl = land(st, "diag_man", ["letter_down"], F52[2])
    k = ease_step(f, fl)
    stt = "t%d" % k
    if k == 0 and blinking(f, (5085,)): stt = "bl"
    CU.draw(c, st, B52.item(stt), drift=(0, -6))
    CU.tags(c, st, f)


# ====================================================================================== 53: the top-down lock in a modern bed
F53 = (5153, 5231, 5203)

def s53_build(t=0.0, blink=False):
    s = set_of("mbed")
    hx, hy = MC.TOPDOWN_LOCK["head"]; r = MC.TOPDOWN_LOCK["head_r"]
    cx, cy = MC.TOPDOWN_LOCK["chest_prop"]
    def body(p):
        spec = HS(eyes="closed" if blink else ("open" if t < .5 else "half"), brows="calm" if t < .5 else "sad", mouth="flat", look=(0, 0) if t < .5 else (-.4, .1), lid=.15 + .2 * t)
        return mods("diag_man", p, hx, hy, r, lerp(0, -62, t), 0, spec, s, bottom=7.5)
    def hands(p):
        L = s["fig_L"]; rd = (1, -.2)
        a = MC._anchors(hx, hy, r, 0)
        MC.letter(p, cx, cy, 1.55 * r, 0, L, rd)
        for sg, hpt in ((-1, (cx - .38 * r, cy + .12 * r)), (1, (cx + .34 * r, cy - .02 * r))):
            sh = a["left"] if sg < 0 else a["right"]
            MC.sleeve(p, (sh[0], sh[1] + .15 * r), hpt, L, rd, .32 * r, ink=13, w=.33 * r, bend=-.25 * sg, col=MC.PAL["cardigan"], shade="#4e5056",
                      rim=s["rim"], wide=1.0, hand_under=(lambda p_, h: MC.wristband(p_, h[0], h[1] - .32 * r * .95, .32 * r, L, rd)) if sg > 0 else None)
    pb, _ = fig(body); ph, _ = fig(hands)
    return assemble(s, [pb], top=[ph])

STATES53 = {"t%d" % i: (lambda i=i: s53_build(TS[i])) for i in range(5)}
STATES53["bl"] = lambda: s53_build(0.0, True)
B53 = CU.ShotBake("s53", STATES53, ref="t0", median=36.0)

def shot53(c, f, st):
    fl = land(st, "diag_man", ["topdown_turn_away"], F53[2])
    k = ease_step(f, fl)
    stt = "t%d" % k
    if k == 0 and blinking(f, (5172,)): stt = "bl"
    CU.draw(c, st, B53.item(stt), drift=(0, -4))
    CU.tags(c, st, f)


# ====================================================================================== 54: the park slope at dawn
W54 = dict(hx=540, hy=800, r=225, yaw=-24)
F54 = (5231, 5360, 5308)

def s54_build(step=0, sun=0.0, blink=False):
    s = set_of("park", round(sun, 2))
    w = W54; r = w["r"]; bob = -5 if step else 0
    hy = w["hy"] + bob
    def woman(p):
        sw = 1 if step else -1
        hand = (w["hx"] + 1.25 * r + sw * .1 * r, hy + 3.35 * r)
        spec = HS(eyes="closed" if blink else "open", brows="calm", mouth="flat", look=(-.1, -.05), lid=.12)
        def pocket(p_, bm):
            px_, py_ = w["hx"] - .62 * r, hy + 1.95 * r
            MC.letter(p_, px_, py_ - .22 * r, .5 * r, 72, s["fig_L"], (1, -.3))
            form(p_, poly([(px_ - .32 * r, py_ - .08 * r), (px_ + .32 * r, py_ - .14 * r), (px_ + .34 * r, py_ + .3 * r), (px_ - .3 * r, py_ + .32 * r)]),
                 MC.PAL["rain_jacket"], light=s["fig_L"], shade="#16484e", core=.1, rim=s["rim"], rim_dir=(1, -.3), rim_px=4, ink=8, ink_col=MC.INK_W)
        return mods("diag_woman", p, w["hx"], hy, r, w["yaw"], -4, spec, s, bottom=U.chest_up(hy, r), front_fn=pocket,
                    arms=[dict(sh="right", hand=hand, hr=.3 * r, bend=-.12, wristband=True)])
    pw, _ = fig(woman)
    breath = Plane()
    if step:
        bx, by = w["hx"] - .9 * r, hy + .35 * r
        breath.flat(ellipse(bx, by, .3 * r, .14 * r, -20), "#f4f2f8", alpha=.28, blur=12)
        breath.flat(ellipse(bx - .3 * r, by - .08 * r, .2 * r, .1 * r, -20), "#f4f2f8", alpha=.18, blur=14)
    return assemble(s, [pw], top=[breath])

SUN54 = (0.0, .35, .7, 1.0)
STATES54 = {"w%d_s%d" % (st_, i): (lambda st_=st_, i=i: s54_build(st_, SUN54[i])) for st_ in (0, 1) for i in range(4)}
STATES54["bl"] = lambda: s54_build(0, 0.0, True)
B54 = CU.ShotBake("s54", STATES54, ref="w0_s0", median=34.0)

def shot54(c, f, st):
    fl = land(st, "diag_woman", ["sun_up", "morning"], F54[2])
    si = 0 if f < fl else min(3, 1 + int((f - fl) / 10))                # the sun's edge clears over 30 f (a light change, no flash)
    step = (f - F54[0]) // 18 % 2                                        # the walk: two drawings on 18s with a 5 px bob
    stt = "w%d_s%d" % (step, si)
    if si == 0 and step == 0 and blinking(f, (5262,)): stt = "bl"
    CU.draw(c, st, B54.item(stt), drift=(0, -10))
    CU.tags(c, st, f)


# ====================================================================================== 55 / 56: the back-step, then the stall
W55 = dict(hx=420, hy=650, r=160, yaw=26)
BOX = dict(x=790, y=C.ST_STEP + 14, w=400)
F55 = (5360, 5489, 5441)

def s55_build(t=0.0, blink=False):
    s = set_of("street", "noon")
    w = W55; r = w["r"]
    def woman(p):
        lamp = (BOX["x"] + .2 * BOX["w"], BOX["y"] - .31 * BOX["w"] - .3 * BOX["w"])
        hand = lerp2((w["hx"] + .55 * r, w["hy"] + 2.9 * r), (w["hx"] + 1.35 * r, w["hy"] + 1.75 * r), t)
        spec = HS(eyes="closed" if blink else "open", brows="calm" if t < .5 else "sad", mouth="flat", look=lerp2((.15, .35), (.6, -.1), t), lid=.2)
        return mods("layoff_woman", p, w["hx"], w["hy"], r, w["yaw"], lerp(10, -2, t), spec, s, outfit="blouse", bottom=(C.ST_STEP + 20 - w["hy"]) / r,
                    arms=[dict(sh="near", hand=hand, hr=.3 * r, bend=.3, hold=(lambda p_, h: desk_lamp(p_, h, r, s)) if t > .5 else None)])
    def boxp(p):
        MC.box(p, BOX["x"], BOX["y"] - BOX["w"] * .31, BOX["w"], s["fig_L"], (0, -1), contents=t <= .5)
    pw, _ = fig(woman); pb, _ = fig(boxp)
    return assemble(s, [pb, pw])

def desk_lamp(p, h, r, s):
    """the little desk lamp lifted out of the box (A's box draws it inside; held, it is drawn here in A's colours)"""
    L = s["fig_L"]; x, y = h
    p.stroke([(x, y), (x + .25 * r, y - .7 * r), (x - .2 * r, y - 1.0 * r)], .1 * r, .1 * r, "#3a3a40", taper=(0, 0))
    form(p, ellipse(x - .35 * r, y - 1.05 * r, .32 * r, .2 * r, 20), "#3a4a5a", light=L, shade="#1a2430", rim=s["rim"], rim_dir=(0, -1), rim_px=3, ink=8, ink_col=MC.INK_W)
    form(p, ellipse(x, y + .05 * r, .3 * r, .12 * r), "#3a3a40", light=L, shade="#18181c", ink=6, ink_col=MC.INK_W)

STATES55 = {"t%d" % i: (lambda i=i: s55_build(TS[i])) for i in range(5)}
STATES55["bl"] = lambda: s55_build(0.0, True)
B55 = CU.ShotBake("s55", STATES55, ref="t0", median=36.0)

def shot55(c, f, st):
    fl = land(st, "layoff_woman", ["lamp_lift"], F55[2])
    k = ease_step(f, fl)
    stt = "t%d" % k
    if k == 0 and blinking(f, (5392,)): stt = "bl"
    CU.draw(c, st, B55.item(stt), drift=(0, -6))
    CU.tags(c, st, f)


W56 = dict(hx=420, hy=630, r=160, yaw=28)
CUST = dict(hx=1000, hy=700, r=150, yaw=98)
F56 = (5489, 5589, 5528)

def s56_build(t=0.0, blink=False):
    s = set_of("street", "evening")
    w = W56; r = w["r"]; cu = CUST
    tray_far = (BOX["x"] - .05 * BOX["w"], BOX["y"] - .62 * BOX["w"] - .1 * r)
    tray_near = (BOX["x"] + .25 * BOX["w"], BOX["y"] - .62 * BOX["w"] - .5 * r)
    def woman(p):
        hand = lerp2(tray_far, (tray_near[0] - .25 * r, tray_near[1] + .1 * r), t)
        spec = HS(eyes="closed" if blink else ("open" if t < .5 else "happy"), brows="calm", mouth="smile", look=(.5, 0), lid=.05)
        return mods("layoff_woman", p, w["hx"], w["hy"], r, w["yaw"], 0, spec, s, outfit="apron", bottom=U.chest_up(w["hy"], r),
                    arms=[dict(sh="near", hand=hand, hr=.3 * r, bend=.35, hold=lambda p_, h: tray(p_, h[0] + .32 * r, h[1] - .08 * r, r, s))])
    def customer(p):
        hand = lerp2((cu["hx"] - .7 * r, cu["hy"] + 2.9 * r), (tray_near[0] + .45 * r, tray_near[1] + .05 * r), t)
        spec = HS(eyes="open", brows="calm", mouth="smile", look=(-.4, 0))
        return mods("customer", p, cu["hx"], cu["hy"], cu["r"], cu["yaw"], 0, spec, s, bottom=U.chest_up(cu["hy"], cu["r"]),
                    arms=[dict(sh="near", hand=hand, hr=.3 * cu["r"], bend=.25)] if t > .3 else [])
    def counter(p):
        MC.box(p, BOX["x"], BOX["y"] - BOX["w"] * .31, BOX["w"], s["fig_L"], (-1, -.3), stall=1.0)
        pan(p, BOX["x"] - .3 * BOX["w"], BOX["y"] - .62 * BOX["w"] - 10, r, s)
    pw, _ = fig(woman); pcn, _ = fig(counter); pc, _ = fig(customer)
    return assemble(s, [pw, pcn, pc])

def tray(p, x, y, r, s):
    L = s["fig_L"]
    form(p, poly([(x - .4 * r, y - .08 * r), (x + .4 * r, y - .12 * r), (x + .34 * r, y + .14 * r), (x - .34 * r, y + .16 * r)]), "#f2ece0", light=L,
         shade="#b8ae9c", rim=s["rim"], rim_dir=(-1, -.3), rim_px=3, ink=7, ink_col=MC.INK_W)
    for j in range(3): p.flat(ellipse(x + (j - 1) * .2 * r, y - .06 * r, .11 * r, .07 * r), ["#c86a3a", "#d8a040", "#b05030"][j])

def pan(p, x, y, r, s):
    L = s["fig_L"]
    form(p, ellipse(x, y, .55 * r, .16 * r), "#3a3c42", light=L, shade="#16171b", rim=s["rim"], rim_dir=(-1, -.3), rim_px=3, ink=8, ink_col=MC.INK_W)
    form(p, ellipse(x, y - .02 * r, .45 * r, .11 * r), "#d89a4a", light=L, shade="#8a5020", ink=0)
    for j in range(5): p.flat(ellipse(x + (j - 2) * .16 * r, y - .03 * r, .07 * r, .04 * r), "#f0c070")

STATES56 = {"t%d" % i: (lambda i=i: s56_build(TS[i])) for i in range(5)}
STATES56["bl"] = lambda: s56_build(0.0, True)
B56 = CU.ShotBake("s56", STATES56, ref="t0", median=36.0)

def shot56(c, f, st):
    fl = land(st, "layoff_woman", ["apron_hand_tray"], F56[2])
    k = ease_step(f, fl)
    stt = "t%d" % k
    if k == 0 and blinking(f, (5505,)): stt = "bl"
    CU.draw(c, st, B56.item(stt), drift=(0, -6))
    steam(c, f, st, BOX["x"] - .3 * BOX["w"], BOX["y"] - .62 * BOX["w"] - 40)
    CU.tags(c, st, f)

def steam(c, f, st, x, y):
    import skia
    with U.cam(c, st, (0, -6)):
        pt = skia.Paint(AntiAlias=True); pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
        for i in range(4):
            ph = (f * .9 + i * 40) % 160
            yy = y - ph * 1.6; a = .32 * math.sin(math.pi * ph / 160)
            pt.setColor4f(skia.Color4f(1, .97, .92, a))
            c.drawOval(skia.Rect.MakeXYWH(x - 26 + 18 * math.sin(f * .05 + i), yy - 20, 52, 40), pt)



# ====================================================================================== A's Pass and Room as plates
def from_render(r, rim="#ffd8a0"):
    """A's layout render -> my set dict: the plate as the back plane, its light rig, a figure key from the front and a rim toward its sun"""
    img = np.clip(np.asarray(r["img"], np.float32), 0, 1)
    L = dict(r.get("L") or {})
    sun = tuple(r.get("sun_xy") or r.get("sun") or r.get("lamp_xy") or (540, 300))[:2]
    return dict(back=[(CU.plane_from(img), {})], front=[], L=L, fig_L=tuple(r.get("fig_L", (-.3, -.45, .85))), rim=r.get("rim", rim),
                rd=lambda x, y: C.rdir(x, y, sun), sun=sun, raw=r)

def plate(kind, cam, tod, **opts):
    """A's Pass / Room for a named camera and light state; a plain stand-in ONLY until A's flag is set (staging; never exported)"""
    key = ("plate", kind, cam, tod, tuple(sorted(opts.items())))
    if key in _SETS: return _SETS[key]
    ready = MC.PASS_READY if kind == "pass" else MC.ROOM_READY
    if ready:
        lay = MC.Pass() if kind == "pass" else MC.Room()
        sd = from_render(lay.render(lay.cam(cam), tod, **opts))
    else:
        sd = C.standin(kind, cam, tod)
    _SETS[key] = sd
    return sd

def with_fg(sd, *planes):
    d = dict(sd); d["front"] = list(sd["front"]) + [(q, {}) for q in planes]; return d

def olds(p, hx, hy, r, yaw, pitch, spec, s, **kw):
    return MC.old_man(p, hx, hy, r, yaw=yaw, pitch=pitch, spec=spec, L=s["fig_L"], rd=s["rd"](hx, hy)[:2], rim=s["rim"], **kw)

def boys(p, hx, hy, r, yaw, pitch, spec, s, **kw):
    return MC.boy(p, hx, hy, r, yaw=yaw, pitch=pitch, spec=spec, L=s["fig_L"], rd=s["rd"](hx, hy)[:2], rim=s["rim"], **kw)

def vill(kind, p, hx, hy, r, yaw, pitch, spec, s, **kw):
    return MC.villager(kind, p, hx, hy, r, yaw=yaw, pitch=pitch, spec=spec, L=s["fig_L"], rd=s["rd"](hx, hy)[:2], rim=s["rim"], **kw)

def jup(p, x, y, w, ang, s, **kw):
    return MC.jupan(p, x, y, w, ang, s["fig_L"], (0, -1), **kw)

def simple_shot(B, steps, drift=(0, -6), blink_at=(), blink_state=None):
    """a shot drawn from a ladder of latched swaps: steps = [(state, actor, names, frame)] (first = the cut's state)"""
    def fn(c, f, st):
        stt = CU.ladder(st, f, steps)
        if blink_state and stt == steps[0][0] and blinking(f, blink_at): stt = blink_state
        CU.draw(c, st, B.item(stt), drift=drift)
        CU.tags(c, st, f)
    return fn


# ====================================================================================== 7: the grandmothers at the stream
GA7 = dict(hx=730, hy=720, r=200, yaw=-32)
GB7 = dict(hx=300, hy=800, r=165, yaw=78)
OLD7 = dict(hx=560, hy=370, r=20)

def s7_build(blink=False):
    s = with_fg(plate("pass", "VILLAGE_STREAM", "afternoon_warm"), C.wash_fg())
    def far_old(p):
        h = OLD7
        return olds(p, h["hx"], h["hy"], h["r"], -20, 8, HS(eyes="half", brows="sad", mouth="flat"), s, cheeks="drained", health="shaken",
                    clothes="outdoor", legs="stand", bottom=6.5, stick=(h["hx"] + 1.3 * h["r"], h["hy"] + 2.2 * h["r"], h["hx"] + 1.6 * h["r"], h["hy"] + 6.6 * h["r"]),
                    arms=[dict(sh="near", hand=(h["hx"] + 1.3 * h["r"], h["hy"] + 2.4 * h["r"]), hr=.3 * h["r"])])
    def gb(p):
        g = GB7; r = g["r"]
        cl = lambda p_, h: p_.stroke([(h[0] - .5 * r, h[1] - .1 * r), (h[0], h[1] + .15 * r), (h[0] + .5 * r, h[1] - .05 * r)], .28 * r, .22 * r,
                                     MC.PAL["laundry_white"], taper=(.2, .2))
        return vill("grandma_b", p, g["hx"], g["hy"], r, g["yaw"], 10, HS(eyes="half", brows="calm", mouth="flat", look=(.5, .3)), s,
                    bottom=U.chest_up(g["hy"], r),
                    arms=[dict(sh="near", hand=(g["hx"] + 1.0 * r, g["hy"] + 2.05 * r), hr=.3 * r, bend=.3, hold=cl),
                          dict(sh="far", hand=(g["hx"] + 1.45 * r, g["hy"] + 2.0 * r), hr=.3 * r, bend=.2, front=False)])
    def ga(p):
        g = GA7; r = g["r"]
        def bat(p_, h):
            form(p_, D.taper_poly([(h[0], h[1]), (h[0] - .2 * r, h[1] - .9 * r)], .28 * r, .3 * r, taper=(0, .05)), "#a8865a", light=s["fig_L"],
                 shade="#5a4028", core=.1, rim=s["rim"], rim_dir=(0, -1), rim_px=4, ink=9, ink_col=MC.INK_W)
        sp = HS(eyes="closed" if blink else "open", brows="sad", mouth="flat", look=(-.3, -.45), lid=.1)
        return vill("grandma_a", p, g["hx"], g["hy"], r, g["yaw"], -8, sp, s, bottom=U.chest_up(g["hy"], r),
                    arms=[dict(sh="near", hand=(g["hx"] - .6 * r, g["hy"] + 2.1 * r), hr=.3 * r, bend=.3, hold=bat)])
    po, _ = fig(far_old); pb, _ = fig(gb); pa, _ = fig(ga)
    d = assemble(s, [po, pb, pa])
    d["layers"] = list(s["back"]) + [(po, dict(blur=1.2)), (pb, {}), (pa, {})] + list(s["front"])
    return d

B7 = CU.ShotBake("s7", {"base": lambda: s7_build(), "bl": lambda: s7_build(True)}, ref="base", median=36.0)
shot7 = simple_shot(B7, [("base", None, (), 0)], drift=(0, -5), blink_at=(690,), blink_state="bl")


# ====================================================================================== 8: the jige farmer at the cairn
FA8 = dict(hx=730, hy=720, r=200, yaw=-28)
CAIRN8 = (330, 760)              # the cairn's top on screen (from A's CAIRN_LOW; the hand sets the stone there)

def s8_build(bow=False):
    s = plate("pass", "CAIRN_LOW", "afternoon_warm")
    def farmer(p):
        g = FA8; r = g["r"]
        stone = lambda p_, h: form(p_, ellipse(h[0] - .1 * r, h[1] - .05 * r, .3 * r, .2 * r), MC.PAL["stone_grey"], light=s["fig_L"],
                                   shade=MC.PAL["stone_dark"], core=.05, rim=s["rim"], rim_dir=(0, -1), rim_px=4, ink=9, ink_col=MC.INK_W)
        sp = HS(eyes="closed" if bow else "half", brows="calm", mouth="flat", look=(-.5, .3), lid=.1)
        return vill("jige_farmer", p, g["hx"], g["hy"] + (10 if bow else 0), r, g["yaw"], 24 if bow else 6, sp, s, bottom=U.chest_up(g["hy"], r),
                    arms=[dict(sh="near", hand=(CAIRN8[0] + .3 * r, CAIRN8[1] - .25 * r), hr=.3 * r, bend=.25, hold=stone)])
    pf, _ = fig(farmer)
    return assemble(s, [pf])

B8 = CU.ShotBake("s8", {"place": lambda: s8_build(False), "bow": lambda: s8_build(True)}, ref="place", median=36.0)
shot8 = simple_shot(B8, [("place", None, (), 0), ("bow", "jige_farmer", ["bow"], 791)], drift=(0, -5))


# ====================================================================================== 12: the walk home at blue dusk
OM12 = dict(hx=480, hy=770, r=205, yaw=-28)

def s12_build(shiver=0, look=False):
    s = plate("pass", "LANE_TRACK", "dusk_blue")
    def old(p):
        g = OM12; r = g["r"]; dx = 3 * (1 if shiver else -1)
        sx = g["hx"] - .25 * r + dx
        sp = HS(eyes="wide" if not look else "open", brows="sad", mouth="frown" if not look else "flat", look=(.6, 0) if look else (-.1, .1), lid=0.0)
        return olds(p, g["hx"], g["hy"], r, 105 if look else g["yaw"], 4, sp, s, cheeks="drained", health="shaken", clothes="outdoor", bundle=True,
                    bottom=U.chest_up(g["hy"], r), stick=(sx, g["hy"] + 1.85 * r, sx - .05 * r, 2000),
                    arms=[dict(sh="near", hand=(sx, g["hy"] + 1.95 * r), hr=.3 * r, bend=.25),
                          dict(sh="far", hand=(sx + .12 * r, g["hy"] + 2.2 * r), hr=.3 * r, bend=.2)])
    po, _ = fig(old)
    return assemble(s, [po], extra_glow=[(OM12["hx"] + 420, OM12["hy"], 260, "#ffc070", .25, 1.8)])

B12 = CU.ShotBake("s12", {"a": lambda: s12_build(0), "b": lambda: s12_build(1), "la": lambda: s12_build(0, True), "lb": lambda: s12_build(1, True)},
                  ref="a", median=32.0)

def shot12(c, f, st):
    look = U.latched(st, "old", ["lookback"], 1175, f)
    ph = "ab"[(f // 3) % 2]                              # the 2-drawing shiver on threes
    CU.draw(c, st, B12.item(("l" if look else "") + ph), drift=(0, -8))
    CU.tags(c, st, f)


# ====================================================================================== 26: the boy at the yard gate
BY26 = dict(hx=420, hy=790, r=200, yaw=24)

def s26_build(turn=0.0, blink=False):
    s = with_fg(plate("pass", "YARD_GATE", "day_soft"), C.wall_fg(1180))
    def boy(p):
        g = BY26; r = g["r"]
        sp = HS(eyes="closed" if blink else "open", brows="skeptic" if turn < .5 else "raised", mouth="o" if turn > .5 else "flat",
                look=lerp2((.2, 0), (.7, -.1), turn), lid=0.0)
        return boys(p, g["hx"], g["hy"], r, lerp(g["yaw"], 62, turn), lerp(-6, -10, turn), sp, s, bottom=U.chest_up(g["hy"], r),
                    braid_side=1, braid_sway=lerp(0, .5, turn), tilt=lerp(0, 8, turn),
                    arms=[dict(sh="near", hand=(g["hx"] + 1.1 * r, 1150), hr=.3 * r, bend=.2)])
    pb, _ = fig(boy)
    return assemble(s, [pb])

STATES26 = {"t%d" % i: (lambda i=i: s26_build(TS[i])) for i in range(5)}
STATES26["bl"] = lambda: s26_build(0, True)
B26 = CU.ShotBake("s26", STATES26, ref="t0", median=36.0)

def shot26(c, f, st):
    fl = land(st, "boy", ["turn_house"], 2574)
    k = ease_step(f, fl, n=8)
    stt = "t%d" % k
    if k == 0 and blinking(f, (2545,)): stt = "bl"
    CU.draw(c, st, B26.item(stt), drift=(0, -6))
    CU.tags(c, st, f)


# ====================================================================================== 38: he strides back through the lane, the son behind
OM38 = dict(hx=540, hy=770, r=210, yaw=22)
SON38 = dict(hx=170, hy=720, r=62)

def s38_build(step=0, turn=False):
    s = plate("pass", "LANE_LOW", "morning_gold")
    def son(p):
        g = SON38; r = g["r"]
        bowl = lambda p_, h: form(p_, ellipse(h[0] + .3 * r, h[1] - .1 * r, .55 * r, .25 * r), "#e8e0d0", light=s["fig_L"], shade="#a8a090", rim=s["rim"],
                                  rim_dir=(0, -1), rim_px=3, ink=6, ink_col=MC.INK_W)
        sp = HS(eyes="wide", brows="up", mouth="open", look=(.4, 0) if not turn else (.8, .1))
        return MC.son(p, g["hx"], g["hy"], r, yaw=60 if turn else 28, pitch=0, spec=sp, L=s["fig_L"], rd=s["rd"](g["hx"], g["hy"])[:2],
                      bottom=U.chest_up(g["hy"], r), arms=[dict(sh="near", hand=(g["hx"] + .7 * r, g["hy"] + 2.2 * r), hr=.3 * r, hold=bowl)])
    def old(p):
        g = OM38; r = g["r"]; sw = 1 if step else -1; hy = g["hy"] - (6 if step else 0)
        sp = HS(eyes="open", brows="raised", mouth="smile", look=(.1, -.2), lid=0.0)
        return olds(p, g["hx"], hy, r, g["yaw"], -10, sp, s, cheeks="returned", health="strong", clothes="bed", stains=0, bottom=U.chest_up(hy, r),
                    arms=[dict(sh="near", hand=(g["hx"] + (1.25 + .25 * sw) * r, hy + (2.15 - .12 * sw) * r), hr=.3 * r, bend=.25 * sw),
                          dict(sh="far", hand=(g["hx"] - (1.1 - .25 * sw) * r, hy + (2.2 + .1 * sw) * r), hr=.3 * r, bend=-.2 * sw, front=False)])
    ps, _ = fig(son); po, _ = fig(old)
    d = assemble(s, [ps, po])
    d["layers"] = list(s["back"]) + [(ps, dict(blur=1.5)), (po, {})] + list(s["front"])
    return d

B38 = CU.ShotBake("s38", {"%s%d" % (t, k): (lambda k=k, t=t: s38_build(k, t == "t")) for k in (0, 1) for t in ("m", "t")}, ref="m0", median=36.0)

def shot38(c, f, st):
    turn = U.latched(st, "son", ["turn_watch"], 3649, f)
    k = (f - 3579) // 14 % 2                             # the stride: two drawings on 14s, arms swinging, a 6 px bob
    CU.draw(c, st, B38.item(("t" if turn else "m") + str(k)), drift=(0, -10))
    CU.tags(c, st, f)


from placeholder import shots_for as _stub
SHOTS = dict(_stub("C"))
SHOTS.update({7: shot7, 8: shot8, 12: shot12, 26: shot26, 38: shot38, 52: shot52, 53: shot53, 54: shot54, 55: shot55, 56: shot56})
SHOTS = {str(k): v for k, v in SHOTS.items()}
_CK = U.consts_key(globals())                    # an edit to a placement constant re-bakes (dog_farmer A)
for _b in [v for k, v in list(globals().items()) if isinstance(v, CU.ShotBake)]: _b.extra = _CK
