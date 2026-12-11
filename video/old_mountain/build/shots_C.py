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

KEYS = []                         # head and hand discs of every figure drawn since the last assemble (the band test reads them)

def fig(fn):
    p = Plane(); a = fn(p) or {}
    if isinstance(a, dict):
        if a.get("head"): KEYS.append(tuple(a["head"])[:3])
        for h in a.get("hands") or []: KEYS.append(tuple(h)[:3])
    return p, a

def key(x, y, r): KEYS.append((x, y, r))

def assemble(s, figs, top=(), keep=None, extra_glow=()):
    """the set's back planes, the figures, the set's front planes (duvet, awning, near panel), then anything on top (hands over a duvet)"""
    layers = list(s["back"]) + [(p, {}) for p in figs] + list(s["front"]) + [(p, {}) for p in top]
    occ = np.zeros((H, W), np.float32)
    for p in list(figs) + list(top): occ = np.maximum(occ, p.a)
    occ = cv2.GaussianBlur(occ, (0, 0), 6)
    if s.get("occl") is not None: occ = np.maximum(occ, s["occl"])
    L = dict(s["L"]); L["glow"] = list(L.get("glow", [])) + list(extra_glow)
    ks = list(KEYS); KEYS.clear()
    return dict(layers=layers, L=L, occl=occ, keep=keep, keys=ks)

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

def blinking(f, starts, st=None, actor=None):
    """a 3 f blink: from the beats' blink keys when the shot has beats for this actor, else at the given frames"""
    if st is not None and actor is not None and st.get("beats") and actor in (st.get("actors") or {}):
        return bool(((st.get("actors") or {}).get(actor) or {}).get("blink"))
    return any(s <= f < s + 3 for s in starts)

def _state_at(st, g):
    if U._TL and g != st.get("f"):
        try: return U._TL[0].state(g)
        except Exception: return st
    return st

def stepk(st, f, actor, names, frame):
    """the in-between index 0..4 of a swap: the beats' blend (sampled on threes, snapped to TS), held by the latch (never back);
    without beats naming it: the 12 f ease centred on the frame"""
    fl = land(st, actor, names, frame)
    f0 = int(st.get("f0", 0)); g = f - (f - f0) % 3
    a = ((_state_at(st, g).get("actors") or {}).get(actor)) or {}
    d, db, bl = str(a.get("drawing") or ""), str(a.get("drawing_b") or ""), a.get("blend")
    if any(n in db for n in names) and bl is not None:
        b = min(1.0, max(0.0, float(bl))); k = min(range(5), key=lambda i: abs(TS[i] - b))
    elif any(n in d for n in names):
        k = 4
    else:
        k = ease_step(f, fl - EASE_N // 2)
    return max(k, 2) if f >= fl else min(k, 1)

def lightv(st, ch, default=0.0):
    return float((st.get("light") or {}).get(ch, default))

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
        hand = lerp2((m["hx"] + .78 * r, m["hy"] + 1.6 * r), (m["hx"] + .55 * r, m["hy"] + 1.72 * r), t)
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
    d = assemble(s, [pw], top=[near, pm])
    d["lift"] = [(-40, 90, (.3, .36, .5), .12)]       # the roof edge at the top of the frame: dark slate, never a black bar
    return d

STATES52 = {"t%d" % i: (lambda i=i: s52_build(TS[i])) for i in range(5)}
STATES52["bl"] = lambda: s52_build(0.0, True)
B52 = CU.ShotBake("s52", STATES52, ref="t0", median=34.0)

def shot52(c, f, st):
    k = stepk(st, f, "diag_man", ["letter_down"], F52[2])
    stt = "t%d" % k
    if k == 0 and blinking(f, (5085,), st, "diag_man"): stt = "bl"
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
    k = stepk(st, f, "diag_man", ["topdown_turn_away"], F53[2])
    stt = "t%d" % k
    if k == 0 and blinking(f, (5172,), st, "diag_man"): stt = "bl"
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
    sv = lightv(st, "sun", -1.0)
    if sv < 0:
        fl = land(st, "diag_woman", ["sun_up", "morning"], F54[2]); si = 0 if f < fl else min(3, 1 + int((f - fl) / 10))
    else:
        si = int(round(min(1.0, max(0.0, sv)) * 3))                     # the beats' sun channel in three steps (a light change, no flash)
    step = (f - F54[0]) // 18 % 2                                        # the walk: two drawings on 18s with a 5 px bob
    stt = "w%d_s%d" % (step, si)
    if si == 0 and step == 0 and blinking(f, (5262,), st, "diag_woman"): stt = "bl"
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
        return mods("layoff_woman", p, w["hx"], w["hy"], r, w["yaw"], lerp(10, -2, t), spec, s, outfit="blouse", legs="sit_step", ground=C.ST_GROUND - 20,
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
    k = stepk(st, f, "layoff_woman", ["lamp_lift"], F55[2])
    stt = "t%d" % k
    if k == 0 and blinking(f, (5392,), st, "layoff_woman"): stt = "bl"
    CU.draw(c, st, B55.item(stt), drift=(0, -6))
    CU.tags(c, st, f)


W56 = dict(hx=420, hy=630, r=160, yaw=28)
CUST = dict(hx=1000, hy=700, r=150, yaw=112)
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
    k = stepk(st, f, "layoff_woman", ["apron_hand_tray"], F56[2])
    stt = "t%d" % k
    if k == 0 and blinking(f, (5505,), st, "layoff_woman"): stt = "bl"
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
    if r.get("occl") is not None:          # the sky: a soft cloud-light breakup so a big sky is never one flat colour (flat gate)
        sky = np.clip(1 - np.asarray(r["occl"], np.float32), 0, 1)
        if sky.mean() > .05:
            n = C.vnoise((H, W), 220, 11, 3); ramp = np.linspace(-1, 1, W, dtype=np.float32)[None, :] * np.linspace(1, .3, H, dtype=np.float32)[:, None]
            img = np.clip(img * (1 + (.055 * n + .05 * ramp) * sky)[..., None], 0, 1)
    if r.get("cam", ("pass",))[0] == "room":   # hanji paper and plaster: a faint breakup (the paper door panels failed the flat gate in 57)
        img = np.clip(img * (1 + .05 * C.vnoise((H, W), 90, 23, 3))[..., None], 0, 1)
    L = dict(r.get("L") or {})
    sun = tuple(r.get("sun_xy") or r.get("sun") or r.get("lamp_xy") or (540, 300))[:2]
    return dict(back=[(CU.plane_from(img), {})], front=[], L=L, fig_L=tuple(r.get("fig_L", (-.3, -.45, .85))), rim=r.get("rim", rim),
                rd=lambda x, y: C.rdir(x, y, sun), sun=sun, raw=r, pts=r.get("pts", {}),
                occl=None if r.get("occl") is None else np.clip(np.asarray(r["occl"], np.float32), 0, 1))

def shift_render(r, dy):
    """move A's plate up by dy px (the near ground it pushes out is covered by my foreground); the bottom rows repeat"""
    if not dy: return r
    r = dict(r); dy = int(dy)
    def sh(a):
        if a is None: return None
        a = np.asarray(a); return np.concatenate([a[dy:], np.repeat(a[-1:], dy, 0)], 0)
    r["img"] = sh(r["img"]); r["occl"] = sh(r.get("occl"))
    r["pts"] = {k: (v[0], v[1] - dy) for k, v in (r.get("pts") or {}).items()}
    if r.get("sun_xy") is not None: r["sun_xy"] = (r["sun_xy"][0], r["sun_xy"][1] - dy)
    L = dict(r.get("L") or {})
    for k in ("glow", "core", "pools"): L[k] = [(g[0], g[1] - dy) + tuple(g[2:]) for g in L.get(k, [])]
    L["haze"] = [(g[0] - dy, g[1] - dy) + tuple(g[2:]) for g in L.get("haze", [])]
    if L.get("rays"):
        rs = dict(L["rays"]); rs["src"] = (rs["src"][0], rs["src"][1] - dy); rs["mask"] = sh(rs["mask"]); L["rays"] = rs
    r["L"] = L
    return r

PLATE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache_C", "plates")

def make_cam(kind, cam, camk):
    """a named layout camera, or my own lens: cam = ("AT", eye, target, f)"""
    Lc = MC.Pass if kind == "pass" else MC.Room
    if isinstance(cam, tuple): return Lc.cam_at(cam[1], cam[2], cam[3], **camk)
    return Lc.cam(cam, **camk)

def _render_cached(kind, cam, tod, opts, camk=()):
    """A's layout render, kept on disk per (cam, tod, opts) and the cast hash (one render is 20-40 s)"""
    import pickle, hashlib
    os.makedirs(PLATE_DIR, exist_ok=True)
    h = hashlib.sha1((MC.cast_hash() + repr((kind, cam, tod, sorted(opts.items()), tuple(camk)))).encode()).hexdigest()[:16]
    path = os.path.join(PLATE_DIR, "%s_%s_%s_%s.pkl" % (kind, cam if isinstance(cam, str) else "AT", tod, h))
    if os.path.exists(path):
        try:
            with open(path, "rb") as fh: return pickle.load(fh)
        except Exception: pass
    lay = MC.Pass() if kind == "pass" else MC.Room()
    camo = make_cam(kind, cam, dict(camk))
    r = lay.render(camo, tod, **opts)
    keep = {k: v for k, v in r.items() if k in ("img", "occl", "pts", "L", "sun_xy", "horizon", "door_mask", "pool_mask")}
    keep["img"] = np.asarray(keep["img"], np.float32)
    keep["cam"] = (kind, cam)
    tmp = path + ".tmp%d" % os.getpid()
    with open(tmp, "wb") as fh: pickle.dump(keep, fh, protocol=4)
    os.replace(tmp, path)
    return keep

def plate(kind, cam, tod, dy=0, camk=None, **opts):
    """A's Pass / Room for a named camera and light state (CAST/PASS/ROOM_READY are set: no stand-ins are left in the export)"""
    ck = tuple(sorted((camk or {}).items()))
    key = ("plate", kind, cam, tod, dy, ck, tuple(sorted(opts.items())))
    if key in _SETS: return _SETS[key]
    sd = from_render(shift_render(_render_cached(kind, cam, tod, opts, ck), dy))
    sd["camname"] = (kind, cam); sd["camk"] = dict(ck)
    _SETS[key] = sd
    return sd

def floor_paint(s, draw, x0, x1, z0, z1, px=900):
    """paint something lying FLAT on the room floor (the yo, the quilt seen from the room's corner): draw(p, T) on a top-view canvas
    where T(x, z) gives canvas px for world metres, then warp the canvas onto the camera's floor by the homography of its 4 corners"""
    kind, cname = s["camname"]; cam = make_cam(kind, cname, s.get("camk", {}))
    sc = px / max(x1 - x0, z1 - z0); cw, ch = int((x1 - x0) * sc) + 2, int((z1 - z0) * sc) + 2
    T = lambda x, z: ((x - x0) * sc, (z1 - z) * sc)
    q = Plane(); draw(q, T, sc)
    # the homography from four floor points well inside the lens (a canvas corner can sit behind the camera: pt() gives -9999)
    xa, xb = x0 + .3 * (x1 - x0), x0 + .7 * (x1 - x0); za, zb = z0 + .3 * (z1 - z0), z0 + .7 * (z1 - z0)
    src = np.float32([T(xa, zb), T(xb, zb), T(xb, za), T(xa, za)])
    dst = np.float32([MC.Room.floor_pt(cam, xa, zb), MC.Room.floor_pt(cam, xb, zb), MC.Room.floor_pt(cam, xb, za), MC.Room.floor_pt(cam, xa, za)])
    M = cv2.getPerspectiveTransform(src, dst)
    out = Plane()
    out.rgb = cv2.warpPerspective(q.rgb[:ch, :cw] if q.rgb.shape[0] >= ch else q.rgb, M, (W, H), flags=cv2.INTER_LINEAR)
    out.a = cv2.warpPerspective(q.a[:ch, :cw] if q.a.shape[0] >= ch else q.a, M, (W, H), flags=cv2.INTER_LINEAR)
    return out

def with_fg(sd, *planes):
    d = dict(sd); d["front"] = list(sd["front"]) + [(q, {}) for q in planes]; return d

def olds(p, hx, hy, r, yaw, pitch, spec, s, **kw):
    return MC.old_man(p, hx, hy, r, yaw=yaw, pitch=pitch, spec=spec, L=s["fig_L"], rd=s["rd"](hx, hy)[:2], rim=s["rim"], **kw)

def boys(p, hx, hy, r, yaw, pitch, spec, s, **kw):
    return MC.boy(p, hx, hy, r, yaw=yaw, pitch=pitch, spec=spec, L=s["fig_L"], rd=s["rd"](hx, hy)[:2], rim=s["rim"], **kw)

def vill(kind, p, hx, hy, r, yaw, pitch, spec, s, **kw):
    return MC.villager(kind, p, hx, hy, r, yaw=yaw, pitch=pitch, spec=spec, L=s["fig_L"], rd=s["rd"](hx, hy)[:2], rim=s["rim"], **kw)

def jup(p, x, y, w, ang, s, **kw):
    a = MC.jupan(p, x, y, w, ang, s["fig_L"], (0, -1), **kw)
    if a and a.get("box"):
        x0, y0, x1, y1 = a["box"]; KEYS.append(((x0 + x1) / 2, (y0 + y1) / 2, max(x1 - x0, y1 - y0) / 2, (x0, y0, x1, y1)))
    return a

def simple_shot(B, steps, drift=(0, -6), blink_at=(), blink_state=None):
    """a shot drawn from a ladder of latched swaps: steps = [(state, actor, names, frame)] (first = the cut's state)"""
    def fn(c, f, st):
        stt = CU.ladder(st, f, steps)
        if blink_state and stt == steps[0][0] and blinking(f, blink_at): stt = blink_state
        CU.draw(c, st, B.item(stt), drift=drift)
        CU.tags(c, st, f)
    return fn


# ====================================================================================== 7: the grandmothers at the stream
GA7 = dict(hx=770, hy=650, r=190, yaw=-32)
GB7 = dict(hx=240, hy=730, r=160, yaw=80)
OLD7 = dict(hx=470, hy=610, r=17)

def s7_build(blink=False):
    s = with_fg(plate("pass", "VILLAGE_STREAM", "afternoon_warm", dy=350), C.wash_fg())
    def far_old(p):
        h = OLD7; r = h["r"]
        return olds(p, h["hx"], h["hy"], r, -20, 8, HS(eyes="half", brows="sad", mouth="flat"), s, cheeks="drained", health="shaken",
                    clothes="outdoor", legs="stand", bottom=6.0, stick=(h["hx"] + 1.3 * r, h["hy"] + 2.2 * r, h["hx"] + 1.6 * r, h["hy"] + 6.1 * r),
                    arms=[dict(sh="near", hand=(h["hx"] + 1.3 * r, h["hy"] + 2.4 * r), hr=.3 * r)])
    def gb(p):
        g = GB7; r = g["r"]
        cl = lambda p_, h: p_.stroke([(h[0] - .5 * r, h[1] - .1 * r), (h[0], h[1] + .15 * r), (h[0] + .5 * r, h[1] - .05 * r)], .28 * r, .22 * r,
                                     MC.PAL["laundry_white"], taper=(.2, .2))
        return vill("grandma_b", p, g["hx"], g["hy"], r, g["yaw"], 10, HS(eyes="half", brows="calm", mouth="flat", look=(.5, .3)), s,
                    bottom=U.chest_up(g["hy"], r),
                    arms=[dict(sh="near", hand=(g["hx"] + 1.0 * r, g["hy"] + 2.0 * r), hr=.3 * r, bend=.3, hold=cl),
                          dict(sh="far", hand=(g["hx"] + 1.45 * r, g["hy"] + 1.95 * r), hr=.3 * r, bend=.2, front=False)])
    def ga(p):
        g = GA7; r = g["r"]
        def bat(p_, h):
            form(p_, D.taper_poly([(h[0], h[1]), (h[0] + .15 * r, h[1] - 1.1 * r)], .26 * r, .32 * r, taper=(0, .05)), "#b08e60", light=s["fig_L"],
                 shade="#5a4028", core=.1, rim=s["rim"], rim_dir=(0, -1), rim_px=4, ink=9, ink_col=MC.INK_W)
        sp = HS(eyes="closed" if blink else "open", brows="sad", mouth="flat", look=(-.35, -.45), lid=.1)
        return vill("grandma_a", p, g["hx"], g["hy"], r, g["yaw"], -8, sp, s, bottom=U.chest_up(g["hy"], r),
                    arms=[dict(sh="near", hand=(g["hx"] - .75 * r, g["hy"] + 1.9 * r), hr=.3 * r, bend=.3, hold=bat)])
    po, _ = fig(far_old); pb, _ = fig(gb); pa, _ = fig(ga)
    d = assemble(s, [po, pb, pa])
    d["layers"] = list(s["back"]) + [(po, dict(blur=1.0)), (pb, {}), (pa, {})] + list(s["front"])
    return d

B7 = CU.ShotBake("s7", {"base": lambda: s7_build(), "bl": lambda: s7_build(True)}, ref="base", median=36.0)
shot7 = simple_shot(B7, [("base", None, (), 0)], drift=(0, -5), blink_at=(678,), blink_state="bl")


# ====================================================================================== 8: the jige farmer at the cairn
FA8 = dict(hx=330, hy=620, r=190, yaw=30)

def s8_build(bow=False):
    s = with_fg(plate("pass", "CAIRN_NEAR", "afternoon_warm"), C.grass_fg(1250, seed=8, cool=.5, dark=.55))
    cx, cy = s.get("pts", {}).get("cairn", (805, 831))
    top = (cx - 40, cy - 5)                    # A's 'cairn' point is the heap's top: the hand sets the stone there
    def farmer(p):
        g = FA8; r = g["r"]; hy = g["hy"] + (10 if bow else 0)
        stone = lambda p_, h: form(p_, ellipse(h[0] + .05 * r, h[1] - .12 * r, .3 * r, .2 * r), MC.PAL["stone_grey"], light=s["fig_L"],
                                   shade=MC.PAL["stone_dark"], core=.05, rim=s["rim"], rim_dir=(0, -1), rim_px=4, ink=9, ink_col=MC.INK_W)
        sp = HS(eyes="closed" if bow else "half", brows="calm", mouth="flat", look=(.6, .35), lid=.1)
        return vill("jige_farmer", p, g["hx"], hy, r, g["yaw"], 24 if bow else 6, sp, s, bottom=U.chest_up(g["hy"], r),
                    arms=[dict(sh="right", hand=top, hr=.3 * r, bend=.25, hold=stone)])
    pf, _ = fig(farmer)
    d = assemble(s, [pf])
    d["shade"] = (1180, 1500, (.5, .56, .7), .6)            # the cairn's shadowed stones and grass in the band
    return d

B8 = CU.ShotBake("s8", {"place": lambda: s8_build(False), "bow": lambda: s8_build(True)}, ref="place", median=36.0)
shot8 = simple_shot(B8, [("place", None, (), 0), ("bow", "jige_farmer", ["bow"], 793)], drift=(0, -5))


# ====================================================================================== 12: the walk home at blue dusk
OM12 = dict(hx=480, hy=700, r=200, yaw=-28)

def s12_build(shiver=0, look=False):
    s = with_fg(plate("pass", "LANE_TRACK", "dusk_blue"), C.grass_fg(1250, seed=12, cool=.6))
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
    look = U.latched(st, "old", ["walk_lookback"], 1177, f)
    ph = "ab"[(f // 3) % 2]                              # the 2-drawing shiver on threes
    CU.draw(c, st, B12.item(("l" if look else "") + ph), drift=(0, -8))
    CU.tags(c, st, f)


# ====================================================================================== 26: the boy at the yard gate
BY26 = dict(hx=430, hy=740, r=195, yaw=24)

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
    k = stepk(st, f, "boy", ["turn_house"], 2580)
    stt = "t%d" % k
    if k == 0 and blinking(f, (2545,), st, "boy"): stt = "bl"
    CU.draw(c, st, B26.item(stt), drift=(0, -6))
    CU.tags(c, st, f)


# ====================================================================================== 38: he strides back through the lane, the son behind
OM38 = dict(hx=560, hy=680, r=200, yaw=22)
SON38 = dict(hx=170, hy=720, r=62)

def s38_build(step=0, turn=False):
    s = with_fg(plate("pass", "LANE_LOW", "morning_gold"), C.grass_fg(1280, seed=38, cool=.35, dark=.5))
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
    turn = U.latched(st, "son", ["turn_watch"], 3655, f)
    k = (f - 3579) // 14 % 2                             # the stride: two drawings on 14s, arms swinging, a 6 px bob
    CU.draw(c, st, B38.item(("t" if turn else "m") + str(k)), drift=(0, -10))
    CU.tags(c, st, f)



# ====================================================================================== 42-44: the montage (MAJ-04: the old man big, mid-roll)
# The payoff. The old man is the hero: big in the foreground, laughing, mid-roll; the boy small behind, clacking the count.
# One angle per shot: 42 low at the slope (he somersaults down toward the lens), 43 straight down (he spins on his back),
# 44 side-on (he tumbles past along the slope). Each "again" (4026 / 4072 / 4125 / 4172) gets its own picture change, 0-3 f early:
# 42: he lands sprawled + the farmer goes agape (4024); 43: the cut; 44: the cut; 44: the grandmothers drop the laundry and the
# second jupan lands (4171). Local timing overrides (beats_full.json is not edited: A and B work on it in parallel).
SIDE_Z = 18.0
def _side_cam():
    px = float(MC.path_x(SIDE_Z)); gh = float(MC.ground_h(px, SIDE_Z))
    return ("AT", (round(px + 9.0, 4), round(gh + 1.6, 4), SIDE_Z + 1.0), (round(px, 4), round(gh + .9, 4), SIDE_Z - .5), 1000.0)
MONT_CAM = {42: ("FOOT_SIT", None), 43: ("FOOT_TOPDOWN", dict(zoom=1.15, cx=600.0, cy=900.0)), 44: (_side_cam(), None)}
HERO_R = {42: 200.0, 43: 175.0, 44: 165.0, 46: 92.0}
PIV = (540.0, 960.0)                                   # every sprite is drawn with its pivot (body centre / chest) here

def mont_plate(shot):
    cam, camk = MONT_CAM[shot]
    return plate("pass", cam, "morning_high", camk=camk)

def big_laugh(p, hx, hy, r, yaw=0.0, pitch=0.0, louder=False):
    """the laugh drawn to read at phone size: a wide D mouth, top teeth, tongue (the face kit's laugh is small under his moustache)"""
    mx, my, _ = MC.on_ball(hx, hy, r, 0, -34, yaw, pitch)
    ww, hh = (.36 if louder else .3) * r, (.3 if louder else .24) * r
    shp = spline([(mx - ww, my - hh * .45), (mx + ww, my - hh * .45), (mx + ww * .75, my + hh * .45), (mx, my + hh * .75),
                  (mx - ww * .75, my + hh * .45)], t=.6)
    p.flat(shp, "#4a1e26"); sm = rast(shp).full()
    p.flat(ellipse(mx, my + hh * .5, ww * .62, hh * .42), "#e07c86", clip=sm)
    p.flat(poly([(mx - ww * 1.1, my - hh), (mx + ww * 1.1, my - hh), (mx + ww * 1.1, my - hh * .2), (mx - ww * 1.1, my - hh * .2)]), "#fbf6ee", clip=sm)
    p.ink(shp, max(4, .04 * r), "#1a1418")

def hero_fig(s, kind, v, r, louder=False):
    """the old man in his stained whites, laughing, drawn upright with his pivot at PIV (turned by the shot when composited).
    kind tuck: knees up, hugging them (the somersault ball) | star: flat out, arms and legs wide (on his back / cartwheel)"""
    hx, hy = PIV[0], PIV[1] - 1.5 * r
    sp = HS(eyes="happy", mouth="laugh", brows="up", marks=("blush",), lid=0)
    def fn(p):
        if kind == "tuck":
            arms = ([dict(sh="left", hand=(hx - .6 * r, hy + 2.2 * r), hr=.3 * r, bend=.35), dict(sh="right", hand=(hx + .6 * r, hy + 2.2 * r), hr=.3 * r, bend=-.35)]
                    if v == 0 else
                    [dict(sh="left", hand=(hx - 1.7 * r, hy - .5 * r), hr=.3 * r, bend=.2), dict(sh="right", hand=(hx + .6 * r, hy + 2.2 * r), hr=.3 * r, bend=-.35)])
            a = olds(p, hx, hy, r, 12 if v == 0 else -12, -8, sp, s, cheeks="returned", health="strong", clothes="bed", stains=3,
                     bottom=2.7, arms=arms)
            cl, csh = "#f3f0e8", "#b9b6c4"                     # the knees pulled up to the chest: a cannonball (white baji, bare feet)
            for sg in (-1, 1):
                form(p, ellipse(hx + sg * .5 * r, hy + 3.05 * r, .42 * r, .5 * r), cl, light=s["fig_L"], shade=csh, core=.2, grad=.7,
                     rim=s["rim"], rim_dir=s["rd"](hx, hy)[:2], rim_px=5, ink=11, R=.45 * r)
                form(p, ellipse(hx + sg * .55 * r, hy + 3.5 * r, .26 * r, .19 * r), MC.SKIN, light=s["fig_L"], shade=MC.SKIN_SH, core=.2,
                     grad=.7, rim=s["rim"], rim_dir=s["rd"](hx, hy)[:2], rim_px=4, ink=10, R=.2 * r)
            for sg in (-1, 1):
                form(p, ellipse(hx + sg * .48 * r, hy + 2.45 * r, .5 * r, .52 * r), cl, light=s["fig_L"], shade=csh, core=.2, grad=.7,
                     rim=s["rim"], rim_dir=s["rd"](hx, hy)[:2], rim_px=5, ink=11, R=.5 * r)
            for h in a.get("hands") or []:                     # the hands back over the knees, hugging them
                if h[1] > hy + 1.8 * r: MC.ball(p, h[0], h[1], h[2], s["fig_L"], s["rd"](h[0], h[1])[:2], rim=s["rim"])
        else:
            up = v == 0
            arms = [dict(sh="left", hand=(hx - 2.2 * r, hy + (-.3 if up else 1.7) * r), hr=.3 * r, bend=.2),
                    dict(sh="right", hand=(hx + 2.2 * r, hy + (-.3 if up else 1.7) * r), hr=.3 * r, bend=-.2)]
            a = olds(p, hx, hy, r, 0, -8, sp, s, cheeks="returned", health="strong", clothes="bed", stains=3, legs="stand", bottom=5.4, arms=arms)
        big_laugh(p, hx, hy, r, 12 if (kind == "tuck" and v == 0) else (-12 if kind == "tuck" else 0), -8, louder)
        return a
    return fn

def kid_fig(s, kind, v, r):
    """a village child copying him: flat on the back, arms and legs wide, laughing (top-down)"""
    hx, hy = PIV[0], PIV[1] - 1.5 * r
    def fn(p):
        up = v == 0
        return vill(kind, p, hx, hy, r, 0, 0, HS(eyes="happy", mouth="open", brows="up"), s, bottom=5.0, legs="stand",
                    arms=[dict(sh="left", hand=(hx - 2.0 * r, hy + (-.2 if up else 1.6) * r), hr=.3 * r),
                          dict(sh="right", hand=(hx + 2.0 * r, hy + (-.2 if up else 1.6) * r), hr=.3 * r)])
    return fn

def sprite(shot, fn):
    s = mont_plate(shot) if shot != 46 else plate("pass", "FOOT_CROWD", "morning_high")
    n0 = len(KEYS); p, _ = fig(fn(s)); del KEYS[n0:]                 # sprite keys are checked per frame (hero_check), not here
    d = assemble(s, [p]); d["cut"] = p.a
    return d

def hand_jupan(p, s, jx, jy, jw, years, hi=None, clack=False, second=False, from_side=1, col="#6a7a9a"):
    """a jupan held in two ball hands whose sleeves run off the frame edge (the boy's, or the peddler's for the second one)"""
    r = jw / 1.65
    for k_, dy in ((0, -.25), (1, .3)):
        hand = (jx + from_side * (.5 * jw + .12 * r), jy + dy * jw)
        MC.sleeve(p, (jx + from_side * (jw * 2.2), hand[1] + (-.3 + .6 * k_) * r), hand, s["fig_L"], s["rd"](*hand)[:2], .3 * r, w=.6 * r,
                  bend=.1 * from_side, col=col, shade=mix(col, "#140c18", .45), rim=s["rim"])
    a = jup(p, jx, jy, jw, -6 * from_side, s, state=MC.jupan_state(years, 0, 0), second=second, hi=hi)
    for k_, dy in ((0, -.25), (1, .3)):
        hand = (jx + from_side * (.5 * jw + .12 * r), jy + dy * jw)
        MC.ball(p, hand[0], hand[1], .3 * r, s["fig_L"], s["rd"](*hand)[:2], rim=s["rim"])
    if clack and a and a.get("beam"):
        (bx0, by0), (bx1, by1) = a["beam"]; MC.bead_clack(p, (bx0 + bx1) / 2 - .1 * jw, min(by0, by1) - .22 * jw, 30)
    return a

def small_boy(s, hx, hy, r, years, look=False, clack=False, hi=None, second=None, second_hi=None):
    """the boy small behind (full figure on the slope), the jupan at his chest; second: the peddler's hand brings the second one"""
    def fn(p):
        jx, jy, jw = hx, hy + 2.05 * r, 2.2 * r
        def jp(p_):
            a = jup(p_, jx, jy, jw, 0, s, state=MC.jupan_state(years, 0, 0), hi=hi)
            if clack and a and a.get("beam"):
                (bx0, by0), (bx1, by1) = a["beam"]; MC.bead_clack(p_, (bx0 + bx1) / 2, min(by0, by1) - .3 * jw, 30)
        sp = HS(eyes="open", brows="raised" if look else "up", mouth="o" if look else "smile", look=(-.5, .3) if look else (-.4, 0))
        a = boys(p, hx, hy, r, -30, 4, sp, s, bottom=6.4, legs="stand", braid_side=1, jupan=jp,
                 arms=[dict(sh="left", hand=(jx - .48 * jw, jy + .1 * r), hr=.3 * r, bend=.2), dict(sh="right", hand=(jx + .48 * jw, jy), hr=.3 * r, bend=-.2)])
        if second is not None:
            hand_jupan(p, s, jx + 1.35 * jw, jy - .1 * jw, jw * .95, second, hi=second_hi, clack=second_hi is not None, second=True, col="#8a7a62")
        return a
    return fn

def laundry_gran(s, kind, hx, hy, r, yaw, drop):
    """a grandmother chest-up holding the wet laundry; drop: agape, hands flung up, the cloth falling away below her hands"""
    def fn(p):
        if not drop:
            sp = HS(eyes="open", mouth="smile", brows="calm", look=(.4, -.1))
            hands = [(hx - .6 * r, hy + 2.1 * r), (hx + .7 * r, hy + 2.05 * r)]
        else:
            sp = HS(eyes="wide", mouth="o", brows="raised", look=(.5, -.2))
            hands = [(hx - 1.15 * r, hy + .7 * r), (hx + 1.2 * r, hy + .6 * r)]
        def cloth(p_):
            if not drop:
                q = [(hands[0][0] - .1 * r, hands[0][1] - .1 * r), (hands[1][0] + .1 * r, hands[1][1] - .1 * r), (hands[1][0] + .25 * r, hands[1][1] + 1.6 * r),
                     (hands[0][0] - .2 * r, hands[0][1] + 1.65 * r)]
            else:                                    # the cloth in the air, falling, folding over as it goes
                cx_, cy_ = hx + .1 * r, hy + 2.6 * r
                q = [(cx_ - 1.35 * r, cy_ - .35 * r), (cx_ + .3 * r, cy_ - .75 * r), (cx_ + 1.35 * r, cy_ + .1 * r), (cx_ - .15 * r, cy_ + .75 * r)]
            form(p_, spline(q, t=.35), "#f2f0ea", light=s["fig_L"], shade="#a9b0c0", core=.15, grad=.7, rim=s["rim"], rim_dir=s["rd"](hx, hy)[:2],
                 rim_px=4, ink=10, R=.6 * r)
            if drop:
                for k_ in (-1, 0, 1):
                    x0 = hx + .1 * r + k_ * .55 * r
                    p_.stroke([(x0, hy + 1.45 * r), (x0 + .05 * r, hy + 1.75 * r)], .06 * r, .025 * r, "#1a1418", taper=(.2, .5))
        a = vill(kind, p, hx, hy, r, yaw, 0, sp, s, bottom=U.chest_up(hy, r),
                 arms=[dict(sh="left", hand=hands[0], hr=.3 * r, bend=.25), dict(sh="right", hand=hands[1], hr=.3 * r, bend=-.25)])
        cloth(p)
        if not drop:                                  # her hands over the wet cloth she holds
            for h in hands: MC.ball(p, h[0], h[1], .3 * r, s["fig_L"], s["rd"](*h)[:2], rim=s["rim"])
        return a
    return fn

def farmer42(s, agape):
    hx, hy, r = 165, 930, 104
    def fn(p):
        sp = HS(eyes="wide", mouth="o", brows="raised", look=(.6, -.2)) if agape else HS(eyes="open", mouth="smile", brows="calm", look=(.6, -.3))
        hands = [(hx + .55 * r, hy + .55 * r), (hx + 1.25 * r, hy + .6 * r)] if agape else [(hx + .2 * r, hy + 2.6 * r), (hx + 1.1 * r, hy + 2.5 * r)]
        return vill("jige_farmer", p, hx, hy, r, 38, 0, sp, s, bottom=U.chest_up(hy, r),
                    arms=[dict(sh="left", hand=hands[0], hr=.3 * r, bend=.3), dict(sh="right", hand=hands[1], hr=.3 * r, bend=-.3)])
    return fn

def mont_bg42(agape, years, hi=None, clack=False):
    s = mont_plate(42)
    pb, _ = fig(small_boy(s, 935, 430, 54, years, clack=clack, hi=hi))
    pf, _ = fig(farmer42(s, agape))
    d = assemble(s, [pb, pf])
    return d

def mont_bg43(years, hi=None, clack=False, kids=True):
    s = mont_plate(43)
    def jp(p): hand_jupan(p, s, 905, 1020, 230, years, hi=hi, clack=clack)
    pj, _ = fig(jp)
    d = assemble(s, [pj])
    return d

def mont_bg44(drop, look, second=None, second_hi=None):
    s = mont_plate(44)
    pb, _ = fig(small_boy(s, 680, 360, 64, 12, look=look, second=second, second_hi=second_hi))
    pa, _ = fig(laundry_gran(s, "grandma_a", 420, 905, 92, 20, drop))
    pg, _ = fig(laundry_gran(s, "grandma_b", 660, 975, 86, 10, drop))
    d = assemble(s, [pb, pa, pg])
    return d

HI9, HI12, HI3 = [(1, 4)], [(0, 1), (1, 2)], [(1, 3)]
B42 = CU.ShotBake("m42", {"bg_calm": lambda: mont_bg42(False, 6), "bg_agape": lambda: mont_bg42(True, 6),
                          "bg_clack": lambda: mont_bg42(True, 9, HI9, True), "bg_nine": lambda: mont_bg42(True, 9),
                          "tuck0": lambda: sprite(42, lambda s: hero_fig(s, "tuck", 0, HERO_R[42])),
                          "tuck1": lambda: sprite(42, lambda s: hero_fig(s, "tuck", 1, HERO_R[42])),
                          "loud1": lambda: sprite(42, lambda s: hero_fig(s, "tuck", 1, HERO_R[42], True)),
                          "loud0": lambda: sprite(42, lambda s: hero_fig(s, "tuck", 0, HERO_R[42], True))}, ref="bg_calm", median=40.0)
B43 = CU.ShotBake("m43", {"bg_nine": lambda: mont_bg43(9), "bg_clack": lambda: mont_bg43(12, HI12, True), "bg_twelve": lambda: mont_bg43(12),
                          "star0": lambda: sprite(43, lambda s: hero_fig(s, "star", 0, HERO_R[43])),
                          "star1": lambda: sprite(43, lambda s: hero_fig(s, "star", 1, HERO_R[43], True)),
                          "kid0": lambda: sprite(43, lambda s: kid_fig(s, "child_a", 0, 78)),
                          "kid1": lambda: sprite(43, lambda s: kid_fig(s, "child_b", 1, 74))}, ref="bg_nine", median=40.0)
B44 = CU.ShotBake("m44", {"bg_hold": lambda: mont_bg44(False, False), "bg_look": lambda: mont_bg44(False, True),
                          "bg_drop": lambda: mont_bg44(True, True, 3, HI3), "bg_dropped": lambda: mont_bg44(True, True, 3),
                          "tuck0": lambda: sprite(44, lambda s: hero_fig(s, "tuck", 0, HERO_R[44])),
                          "tuck1": lambda: sprite(44, lambda s: hero_fig(s, "tuck", 1, HERO_R[44], True))}, ref="bg_hold", median=40.0)

def _lerp_path(pts, t):
    """piecewise-linear along [(t, x, y, scale, rot)]"""
    for a, b in zip(pts, pts[1:]):
        if t <= b[0]:
            u = (t - a[0]) / max(1e-6, b[0] - a[0]); return tuple(a[i] + (b[i] - a[i]) * u for i in range(1, 5))
    return tuple(pts[-1][1:])

def hero_at(shot, f):
    """[(bake, state, x, y, scale, rot)] for the sprites of a frame (x, y = where the pivot lands). Motion on twos."""
    g = f - (f % 2)
    out = []
    if shot == 42:
        if g < 4024:                                 # somersaulting down the slope toward the lens: upright / upside down on 4s
            t = (g - 4009) / 15.0; x, y, sc, _ = _lerp_path([(0, 600, 640, .82, 0), (1, 600, 760, .98, 0)], t)
            k = ((g - 4009) // 4) % 2
            out.append((B42, "tuck%d" % (((g - 4009) // 8) % 2), x, y, sc, -14 + 6 * t if k == 0 else 172))
        else:                                        # "again": he bounces up right at the lens, laughing louder, rocking (on 6s)
            k = ((g - 4024) // 6) % 2
            out.append((B42, "loud%d" % (1 - k), 640, 880 - (24 if k else 0), 1.06, -9 if k else 8))
    elif shot == 43:                                 # spinning on his back, on threes, two drawings on 6s
        g3 = f - ((f - 4072) % 3)
        out.append((B43, "star%d" % (((g3 - 4072) // 6) % 2), 470, 725, 1.0, ((g3 - 4072) // 3) * 21.0))
        if f >= 4084:                                # the children copy him (from just before the clack)
            out.append((B43, "kid0", 200, 300, 1.0, -((g3 - 4084) // 3) * 24.0 - 30))
            out.append((B43, "kid1", 880, 330, 1.0, ((g3 - 4084) // 3) * 24.0 + 40))
    elif shot == 44:                                 # tumbling past, down the slope right to left, rolling (on twos)
        if g < 4168:                                 # the pass: fast, right to left down the slope, then out of frame
            t = (g - 4125) / 42.0; x, y, sc, _ = _lerp_path([(0, 1240, 640, 1.0, 0), (1, -300, 840, 1.0, 0)], t)
            out.append((B44, "tuck%d" % (((g - 4125) // 6) % 2), x, y, sc, -(g - 4125) * 14.0))
        elif g >= 4186:                              # he rolls back in at the left and sits up rocking with laughter
            t = min(1.0, (g - 4186) / 14.0); x = -260 + 380 * t
            rot = -(1 - t) * 300.0 + (0 if t < 1 else (6 if ((g - 4200) // 6) % 2 else -6))
            out.append((B44, "tuck%d" % (1 if t >= 1 and ((g - 4200) // 6) % 2 == 0 else 0), x, 760 + 120 * t, 1.0, rot))
    return out

def hero_head(shot, f, b=None):
    """screen heads of the sprites at frame f (for the band check): (x, y, r)"""
    res = []
    for B, stt, x, y, sc, rot in hero_at(shot, f):
        r = HERO_R[shot] if stt[:3] != "kid" else 78
        ox, oy = 0.0, -1.5 * r                       # head centre relative to the pivot, before the turn
        ca, sa = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        res.append((x + sc * (ca * ox - sa * oy), y + sc * (sa * ox + ca * oy), sc * r))
    return res

def band_veil(c, y0=1170, y1=1290, col=(14, 22, 40), a=.62):
    """the caption field in shade over EVERYTHING drawn (plate and the moving sprites): no white cloth behind the words"""
    import skia
    sh = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)],
                                        [skia.Color(*col, 0), skia.Color(*col, int(255 * a))])
    c.drawRect(skia.Rect.MakeXYWH(0, y0, W, y1 - y0), skia.Paint(Shader=sh))
    c.drawRect(skia.Rect.MakeXYWH(0, y1, W, H - y1), skia.Paint(Color=skia.Color(*col, int(255 * a))))

def mont_draw(c, f, st, shot, bg):
    with U.cam(c, st, (0, 0), 1.0):
        B = {42: B42, 43: B43, 44: B44}[shot]
        MC.put(c, B.item(bg))
        for B_, stt, x, y, sc, rot in hero_at(shot, f):
            MC.put(c, B_.item(stt), dx=x - PIV[0], dy=y - PIV[1], scale=sc, about=PIV, rot=rot)
    band_veil(c)
    CU.tags(c, st, f)

def shot42(c, f, st):
    bg = "bg_calm" if f < 4024 else ("bg_agape" if f < 4039 else ("bg_clack" if f < 4045 else "bg_nine"))
    mont_draw(c, f, st, 42, bg)

def shot43(c, f, st):
    bg = "bg_nine" if f < 4087 else ("bg_clack" if f < 4093 else "bg_twelve")
    mont_draw(c, f, st, 43, bg)

def shot44(c, f, st):
    bg = "bg_hold" if f < 4140 else ("bg_look" if f < 4171 else ("bg_drop" if f < 4177 else "bg_dropped"))
    mont_draw(c, f, st, 44, bg)


# ====================================================================================== 45: the grass angel, top-down
OM45 = dict(hx=450, hy=560, r=212, rot=27.0)          # pushed in on the grass angel: face ~40 % of the width, the body on a diagonal
CAMK45 = dict(zoom=1.75)

def _turn(planes, M, n0):
    """turn drawn planes (and the band keys they registered) by the 2x3 affine M: a figure lying at a diagonal"""
    for p in planes:
        p.rgb = cv2.warpAffine(p.rgb, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)
        p.a = cv2.warpAffine(p.a, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)
    for i in range(n0, len(KEYS)):
        k = KEYS[i]; x, y = M @ np.array([k[0], k[1], 1.0])
        KEYS[i] = (float(x), float(y), k[2]) + tuple(k[3:])

def s45_build(k=0, louder=False):
    """lying back in the long grass, laughing: two drawings on 8s (the jolt); louder = bigger mouth, a hand slapping the grass, laugh lines"""
    s = plate("pass", "FOOT_TOPDOWN", "morning_gold", camk=CAMK45)
    g = OM45; hx, hy, r = g["hx"], g["hy"], g["r"]
    jolt = k == 1
    n0 = len(KEYS)
    def dent(p):                                     # the pressed grass: a dark dent and the contact shadow round head and shoulders
        p.flat(ellipse(hx + .1 * r, hy + 1.5 * r, 2.15 * r, 2.7 * r), "#22381a", alpha=.55, blur=28)
        p.flat(ellipse(hx + .05 * r, hy + .12 * r, 1.22 * r, 1.18 * r), "#14220e", alpha=.6, blur=14)
        p.flat(ellipse(hx + .1 * r, hy + 1.9 * r, 1.45 * r, 1.4 * r), "#14220e", alpha=.5, blur=22)
        for a in range(-80, 260, 16):                  # flattened blades fanning out from the body
            ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
            x0, y0 = hx + ca * 1.25 * r, hy + .6 * r + sa * 1.6 * r
            p.stroke([(x0, y0), (x0 + ca * .7 * r, y0 + sa * .7 * r)], .07 * r, .02 * r, "#3c5e26", alpha=.55, taper=(.1, .7))
    def laughlines(p):
        for a in (28, 52, 76):                         # the laugh in the air: short strokes off the side of the head, away from the hat
            ca, sa = math.cos(math.radians(a - 90)), math.sin(math.radians(a - 90))
            x0, y0 = hx + ca * 1.22 * r, hy + sa * 1.22 * r
            p.stroke([(x0, y0), (x0 + ca * .42 * r, y0 + sa * .42 * r)], .075 * r, .04 * r, "#1a1418", taper=(.2, .5))
    def old(p):
        sp = HS(eyes="happy", mouth="laugh", brows="up", marks=("blush",), mouth_w=1.55 if louder else 1.2,
                mouth_lat=-30, lid=0)
        if louder:                                     # the near hand slaps the grass (up on one drawing, flat down on the other); the other holds the belly
            sl = (hx - 1.55 * r, hy + .55 * r) if jolt else (hx - 2.45 * r, hy + 1.55 * r)
            arms = [dict(sh="left", hand=sl, hr=(.36 if jolt else .3) * r, bend=.3),
                    dict(sh="right", hand=(hx + .45 * r, hy + 2.35 * r), hr=.3 * r, bend=-.3)]
        else:                                          # arms flung out flat on the grass
            arms = [dict(sh="left", hand=(hx - 2.0 * r, hy + (1.3 if jolt else 1.65) * r), hr=.3 * r, bend=.2),
                    dict(sh="right", hand=(hx + 2.0 * r, hy + (1.3 if jolt else 1.65) * r), hr=.3 * r, bend=-.2)]
        a = olds(p, hx, hy, r, 0, -10, sp, s, cheeks="returned", health="strong", clothes="bed", stains=3, bottom=7.5, grass=True, arms=arms)
        mx, my, _ = MC.on_ball(hx, hy, r, 0, -34, 0, -10)        # the laugh, wide open: teeth, tongue, the dark of the mouth
        ww, hh = (.36 if louder else .28) * r, (.3 if louder else .22) * r
        shp = spline([(mx - ww, my - hh * .45), (mx + ww, my - hh * .45), (mx + ww * .75, my + hh * .45), (mx, my + hh * .75),
                      (mx - ww * .75, my + hh * .45)], t=.6)
        p.flat(shp, "#4a1e26"); sm = rast(shp).full()
        p.flat(ellipse(mx, my + hh * .5, ww * .62, hh * .42), "#e07c86", clip=sm)
        p.flat(poly([(mx - ww * 1.1, my - hh), (mx + ww * 1.1, my - hh), (mx + ww * 1.1, my - hh * .2), (mx - ww * 1.1, my - hh * .2)]), "#fbf6ee", clip=sm)
        p.ink(shp, max(4, .04 * r), "#1a1418")
        return a
    def slap(p):
        if not (louder and not jolt): return
        x, y = hx - 2.45 * r, hy + 1.55 * r
        for a in (20, 80, 140, 200):
            ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
            p.stroke([(x + ca * .5 * r, y + sa * .5 * r), (x + ca * .85 * r, y + sa * .85 * r)], .06 * r, .03 * r, "#1a1418", taper=(.2, .5))
    pd = Plane(); dent(pd)
    po, _ = fig(old)
    pl = Plane()
    if louder: laughlines(pl)
    slap(pl)
    M = cv2.getRotationMatrix2D((hx, hy), g["rot"] + (2.5 if jolt else 0.0), 1.0)
    M[1, 2] += -14 if jolt else 0.0                    # the jolt: the whole body bounces with the laugh
    _turn([pd, po, pl], M, n0)
    def hat(p):                                       # beside his head: a few long blades pressed flat where his head went down (no hat: MIN-01)
        rng = np.random.default_rng(451)
        for k_ in range(9):
            a = math.radians(rng.uniform(150, 250)); x0 = hx + math.cos(a) * 1.15 * r; y0 = hy + math.sin(a) * 1.1 * r
            L_ = rng.uniform(.55, .9) * r; b = a + rng.uniform(-.35, .35)
            p.stroke([(x0, y0), (x0 + math.cos(b) * L_ * .5, y0 + math.sin(b) * L_ * .5 + .05 * r), (x0 + math.cos(b) * L_, y0 + math.sin(b) * L_)],
                     .07 * r, .015 * r, ("#3c5e26", "#4f7a2e", "#2e4a1e")[k_ % 3], alpha=.9, taper=(.1, .8))
    def blades(p):                                    # long blades over the edges of the body: he is lying IN the grass
        rng = np.random.default_rng(45)
        cs, _ = cv2.findContours((po.a > .5).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        pts = np.vstack([c_[:, 0] for c_ in cs])[::14]
        for x, y in pts:
            if y < hy + .9 * r or y > H - 10 or x < 6 or x > W - 6 or rng.random() > .6: continue
            a = math.radians(rng.uniform(-120, -60)); L_ = rng.uniform(.18, .34) * r
            p.stroke([(x, y + .1 * r), (x + math.cos(a) * L_ * .4, y + math.sin(a) * L_)], .045 * r, .01 * r,
                     ("#4f7a2e", "#5e8a36", "#3f6626")[int(rng.integers(3))], alpha=.9, taper=(.1, .8))
    ph, _ = fig(hat); pg = Plane(); blades(pg)
    d = assemble(s, [pd, ph, po, pg, pl]); d["shade"] = (1210, 2000, (.3, .38, .52), .85, .35)   # the lower body in the cool shade under the caption
    return d

B45 = CU.ShotBake("s45", {"a0": lambda: s45_build(0), "a1": lambda: s45_build(1), "l0": lambda: s45_build(0, True), "l1": lambda: s45_build(1, True)},
                  ref="a0", median=40.0)

def shot45(c, f, st):
    loud = U.latched(st, "old", ["angel_laugh_louder"], 4250, f)
    k = (f - 4222) // 8 % 2                          # the sweep: two drawings on 8s
    CU.draw(c, st, B45.item(("l" if loud else "a") + str(k)), drift=(0, 0))
    CU.tags(c, st, f)


# ====================================================================================== 46: the crowd cheers at the foot; the light warms
BOY46 = dict(hx=720, hy=760, r=175, yaw=-26)

def s46_build(cheer=0, tod="morning_high"):
    s = with_fg(plate("pass", "FOOT_CROWD", tod), C.grass_fg(1320, seed=46, cool=.55))
    def crowd(p):
        rows = [(560, 26, [("son", 180), ("daughter_in_law", 250), ("granddaughter", 310)]),
                (620, 30, [("grandma_a", 120), ("grandma_b", 400), ("peddler", 470)]),
                (700, 36, [("jige_farmer", 90), ("child_a", 330), ("child_b", 420)])]
        for y, r, who in rows:
            for kind, x in who:
                yy = y - (6 if (cheer + x // 100) % 2 else 0)
                sp = HS(eyes="happy", mouth="open", brows="up")
                hand = dict(sh="right", hand=(x + .9 * r, yy - (1.4 if cheer else .6) * r), hr=.3 * r)
                if kind in ("son",): MC.son(p, x, yy, r, yaw=-10, spec=sp, L=s["fig_L"], rd=s["rd"](x, yy)[:2], bottom=4.0, arms=[hand])
                elif kind == "daughter_in_law": MC.daughter_in_law(p, x, yy, r, yaw=10, spec=sp, L=s["fig_L"], rd=s["rd"](x, yy)[:2], bottom=4.0, arms=[hand])
                elif kind == "granddaughter": MC.granddaughter(p, x, yy, r * .8, yaw=0, spec=sp, L=s["fig_L"], rd=s["rd"](x, yy)[:2], bottom=4.0, arms=[hand])
                else: vill(kind, p, x, yy, r, 0, 0, sp, s, bottom=4.0, arms=[hand])
    def roll_in(p):
        r = 30; hx, hy = 180, 930
        olds(p, hx, hy, r, 30, 0, HS(eyes="happy", mouth="laugh", brows="up"), s, cheeks="returned", health="strong", clothes="bed", stains=3,
             legs="stand", bottom=6.0, arms=[dict(sh="left", hand=(hx - 2.2 * r, hy - .4 * r), hr=.3 * r), dict(sh="right", hand=(hx + 2.2 * r, hy - .4 * r), hr=.3 * r)])
    def boy(p):
        g = BOY46; r = g["r"]
        def two(p_):
            jup(p_, 590, 440 - (14 if cheer else 0), 260, -12, s, state=MC.jupan_state(12, 0, 0))
            jup(p_, 880, 440 - (0 if cheer else 14), 260, 12, s, state=MC.jupan_state(3, 0, 0), second=True)
        sp = HS(eyes="happy" if cheer else "open", mouth="open", brows="up", look=(-.2, -.5))
        return boys(p, g["hx"], g["hy"], r, g["yaw"], -8, sp, s, bottom=U.chest_up(g["hy"], r), braid_side=1, jupan=two,
                    arms=[dict(sh="left", hand=(590 + .1 * r, 440 + 104 - (14 if cheer else 0)), hr=.3 * r, bend=.3),
                          dict(sh="right", hand=(880 - .1 * r, 440 + 104 - (0 if cheer else 14)), hr=.3 * r, bend=-.3)])
    pc, _ = fig(crowd); pb, _ = fig(boy)
    d = assemble(s, [pc, pb]); d["shade"] = (1250, 1490, (.56, .6, .78), .55)
    return d

_S46 = {"%s%d" % (t[0], k): (lambda k=k, t=t: s46_build(k, t)) for k in (0, 1) for t in ("morning_high", "sunset_amber")}
_S46.update({"roll0": lambda: sprite(46, lambda s: hero_fig(s, "tuck", 0, HERO_R[46])),
             "roll1": lambda: sprite(46, lambda s: hero_fig(s, "tuck", 1, HERO_R[46], True))})
B46 = CU.ShotBake("s46", _S46, ref="m0", median=40.0)

def roll46(f):
    """MAJ-04: he rolls in among them from the left (face to us, laughing), then sits up rocking with laughter in front of the rows"""
    g = f - (f % 2)
    if g < 4362:
        t = (g - 4308) / 54.0; x = -150 + 480 * t; y = 905 + 25 * math.sin(math.pi * t)
        return ("roll%d" % (((g - 4308) // 6) % 2), x, y, math.degrees((x + 150) / (2.3 * HERO_R[46])))
    k = ((g - 4362) // 6) % 2
    return ("roll1" if k else "roll0", 330, 905, -6 if k else 6)

def shot46(c, f, st):
    k = (f - 4308) // 6 % 2                           # the cheer: two drawings on 6s
    w = lightv(st, "sunset", -1.0)
    if w < 0: w = 0.0 if f < 4338 else min(1.0, (f - 4338) / 30.0)
    w = min(1.0, max(0.0, w))
    w = round(w * 6) / 6                              # the 30 f warm-up in steps (dissolve between the two baked lights)
    with U.cam(c, st, (0, -4), 1.0):
        MC.put(c, B46.item("m%d" % k), alpha=1.0)
        if w > 0: MC.put(c, B46.item("s%d" % k), alpha=w)
        stt, x, y, rot = roll46(f)
        MC.put(c, B46.item(stt), dx=x - PIV[0], dy=y - PIV[1], about=PIV, rot=rot)
    CU.tags(c, st, f)



# ====================================================================================== 47: the porch at dusk, years later (pull back from 1.35)
OM47 = dict(hx=600, hy=640, r=160, yaw=24)
GB47 = dict(hx=290, hy=560, r=125, yaw=40)

def s47_build(turn=0.0, blink=False):
    s = plate("pass", "PORCH_DUSK", "dusk_years")
    g = OM47; r = g["r"]; jx, jy = g["hx"] + .1 * r, 1085
    def grown(p):
        b = GB47; rb = b["r"]
        sp = HS(eyes="happy" if turn > .5 else "open", brows="calm", mouth="smile", look=lerp2((.3, .4), (.7, 0), turn))
        return MC.boy(p, b["hx"], b["hy"], rb, yaw=lerp(b["yaw"], 70, turn), pitch=lerp(8, 0, turn), spec=sp, L=s["fig_L"],
                      rd=s["rd"](b["hx"], b["hy"])[:2], rim=s["rim"], age="grown", legs="cross",
                      arms=[dict(sh="near", hand=(b["hx"] + 1.2 * rb, b["hy"] + 2.6 * rb), hr=.3 * rb, bend=.2)])
    def old(p):
        def jp(p_): jup(p_, jx, jy, 255, -6, s, state=MC.jupan_state(12, 12, 0))
        sp = HS(eyes="closed" if blink else "half", brows="calm", mouth="smile", look=(-.2, .5), lid=.2)
        return olds(p, g["hx"], g["hy"], r, g["yaw"], 6, sp, s, cheeks="returned", health="strong", age="later", clothes="later",
                    legs="cross", bottom=3.4, jupan=jp,
                    arms=[dict(sh="near", hand=(jx - .2 * r, jy - .15 * r), hr=.3 * r, bend=.2),
                          dict(sh="far", hand=(jx + .95 * r, jy + .1 * r), hr=.3 * r, bend=-.2, front=False)])
    pg, _ = fig(grown); po, _ = fig(old)
    d = assemble(s, [pg, po], extra_glow=[(g["hx"] + 120, g["hy"] - 200, 420, "#ffb870", .25, 1.8)])
    d["shade"] = (1180, 2000, (.28, .3, .44), .95, .35)   # the crossed white legs in the eaves' shade: a mid-dark field under the caption
    return d

STATES47 = {"t%d" % i: (lambda i=i: s47_build(TS[i])) for i in range(5)}
STATES47["bl"] = lambda: s47_build(0, True)
B47 = CU.ShotBake("s47", STATES47, ref="t0", median=34.0)

def shot47(c, f, st):
    k = stepk(st, f, "boy", ["grown_turn_smile"], 4491); stt = "t%d" % k
    if k == 0 and blinking(f, (4444,), st, "old"): stt = "bl"
    CU.draw(c, st, B47.item(stt), drift=(0, 0))
    CU.tags(c, st, f)


# ====================================================================================== 48: the seasons over the pass, he looks up at it
OM48 = dict(hx=380, hy=700, r=150, yaw=100)
SEASONS = [("summer", "day_soft"), ("autumn", "autumn"), ("winter", "winter"), ("spring", "spring")]

def s48_build(tod):
    s = with_fg(plate("pass", "SEASONS_LOCK", tod, dy=420), C.wash_fg(48))     # the slope up into the frame so its colour turns
    g = OM48; r = g["r"]
    def old(p):
        sx = g["hx"] + 1.1 * r
        return olds(p, g["hx"], g["hy"], r, g["yaw"], -14, HS(eyes="open", brows="calm", mouth="smile", look=(.4, -.6)), s, cheeks="returned",
                    health="strong", age="later", clothes="later", bottom=U.chest_up(g["hy"], r), stick=(sx, g["hy"] + 1.6 * r, sx + .1 * r, 2000),
                    arms=[dict(sh="near", hand=(sx, g["hy"] + 1.8 * r), hr=.3 * r, bend=.2)])
    po, _ = fig(old)
    d = assemble(s, [po]); d["shade"] = (1440, 2000, (.55, .6, .75), .3)     # the near stream in shade: the band field and the darks
    d["lift"] = [(1780, 1960, (.3, .4, .55), .12)]   # the near water at the frame bottom: deep blue, never a black bar
    return d

B48 = CU.ShotBake("s48", {n: (lambda t=t: s48_build(t)) for n, t in SEASONS}, ref="winter", median=38.0)   # the brightest season sets the black level

def shot48(c, f, st):
    names = ["summer", "autumn", "winter", "spring"]
    v = lightv(st, "season", -1.0)
    if v < 0: v = sum(min(1.0, max(0.0, (f - fr) / 14.0)) for fr in (4602, 4624, 4645))
    v = min(3.0, max(0.0, v)); i = int(v); w = round((v - i) * 4) / 4        # the dissolve in four steps
    with U.cam(c, st, (0, -4), 1.0):
        MC.put(c, BM48(names[i]))
        if w > 0 and i < 3: MC.put(c, BM48(names[i + 1]), alpha=w)
    CU.tags(c, st, f)

def BM48(n): return B48.item(n)


# ====================================================================================== 49: at the stone, years later; the calm smile
OM49 = dict(hx=640, hy=640, r=165, yaw=-30)

def s49_build(smile=0.0, blink=False):
    s = with_fg(plate("pass", "STONE_STAND", "dusk_years"), C.grass_fg(1330, seed=49, cool=.45, dark=.6))
    g = OM49; r = g["r"]
    def old(p):
        sx, sy = g["hx"] - .4 * r, g["hy"] + 1.8 * r
        sp = HS(eyes="closed" if blink else ("half" if smile < .5 else "happy"), brows="calm", mouth="flat" if smile < .5 else "smile",
                look=(-.3, .3), lid=lerp(.1, .3, smile))
        return olds(p, g["hx"], g["hy"], r, g["yaw"], lerp(4, 10, smile), sp, s, cheeks="returned", health="strong", age="later", clothes="later",
                    bottom=U.chest_up(g["hy"], r), stick=(sx, sy - .1 * r, sx - .1 * r, 2000),
                    arms=[dict(sh="near", hand=(sx, sy + .1 * r), hr=.3 * r, bend=.2), dict(sh="far", hand=(sx + .1 * r, sy + .55 * r), hr=.3 * r, bend=-.2)])
    po, _ = fig(old)
    d = assemble(s, [po]); d["shade"] = (1260, 1500, (.58, .58, .72), .5)
    return d

STATES49 = {"t%d" % i: (lambda i=i: s49_build(TS[i])) for i in range(5)}
STATES49["bl"] = lambda: s49_build(0, True)
B49 = CU.ShotBake("s49", STATES49, ref="t0", median=34.0)

def shot49(c, f, st):
    k = stepk(st, f, "old", ["stone_smile_later"], 4729); stt = "t%d" % k
    if k == 0 and blinking(f, (4779,), st, "old"): stt = "bl"
    CU.draw(c, st, B49.item(stt), drift=(0, -5))
    CU.tags(c, st, f)



# ====================================================================================== 50 / 51 / 57 / 58: his room (A's Room)
ROOM_DRAWS_BED = False          # A: the Room does not draw the yo / ibul / begae / soban: I draw them at its pts (floor_paint)
MATW = MC.MAT

def room(cam, tod, camk=None, **opts):
    return plate("room", cam, tod, camk=camk, **opts)

def bed_floor(s, quilt="on", jupan=None, flat=0.0, soban=False):
    """the yo + begae, the quilt (on | folded | thrown) and optionally the jupan lying on the quilt, painted flat on the floor"""
    x, zh, zf, w = MATW["x"], MATW["z_head"], MATW["z_feet"], MATW["w"]
    def draw(p, T, sc):
        L = s["fig_L"]
        cx, cy = T(x, (zh + zf) / 2 + .1)
        if quilt != "quilt": MC.mat(p, cx, cy, w * sc, (zh - zf + .25) * sc, 0, L, (0, -1), view="top")
        if quilt in ("on", "quilt"):
            qx, qy = T(x, (1.75 + zf) / 2)
            qm = MC.quilt(p, qx, qy, w * 1.12 * sc, (1.75 - zf + .1) * sc, 0, L, (0, -1), view="top", flat=flat)
            if qm is not None:                      # the padding's soft lumps and a few long folds (the flat gate on a big quilt)
                C.tex(p, None, amp=.12, scale=60, seed=50)
                MC.folds(p, qm.full(), [[(qx - .3 * sc, qy - .5 * sc), (qx - .1 * sc, qy + .4 * sc)], [(qx + .25 * sc, qy - .3 * sc), (qx + .3 * sc, qy + .5 * sc)],
                                [(qx - .4 * sc, qy + .2 * sc), (qx + .1 * sc, qy + .7 * sc)]], w=.05 * sc, dark="#8a4a2a", lit="#ffb070", a=.45, blur=6)
        elif quilt == "folded":
            qx, qy = T(x, zf + .32); MC.quilt(p, qx, qy, w * 1.08 * sc, .62 * sc, 0, L, (0, -1), view="top", flat=.2, wrinkle=.9)
        elif quilt == "thrown":
            qx, qy = T(x + .55, .8); MC.quilt(p, qx, qy, w * 1.0 * sc, 1.0 * sc, 24, L, (0, -1), view="top", flat=.3, wrinkle=1.0)
        if jupan is not None:
            jx, jy = T(x, zf + .38); MC.jupan(p, jx, jy, .42 * sc, 90, L, (0, -1), state=MC.jupan_state(*jupan))
        if soban:
            sx, sy = T(.55, 2.0); MC.soban(p, sx, sy, .5 * sc, L, (0, -1), view=1.0, bowl=False)
    return floor_paint(s, draw, x - .75, x + 1.15, zf - .15, zh + .25)

def head_r(s, z, x=None, m=.12):
    """screen radius of a .12 m head lying on the mat at depth z"""
    cam = make_cam("room", s["camname"][1], s.get("camk", {})); x = MATW["x"] if x is None else x
    a, b = MC.Room.pt(cam, (x - m, .15, z)), MC.Room.pt(cam, (x + m, .15, z))
    return max(40.0, math.hypot(b[0] - a[0], b[1] - a[1]) / 2)

# ---- 50: the frail past self under the quilt; the door's light dies
CAM50 = ("AT", (-1.2, .95, 1.4), (.4, .3, 2.1), 800.0)   # my lens from the room's west side, slightly high: head at (352, 840), door at the upper right
def s50_build(door_k=1.0):
    s = room(CAM50, "dark_cool", camk=dict(cy=586.0), door=0.0, door_glow=("#cfe0ff", .9 * (.5 + .5 * door_k)))
    hx, hy = s["pts"]["mat_head"]; hx += 30; hy -= 10; r = 128.0
    cx, cy = s["pts"]["mat_chest"]
    def old(p):
        sp = HS(eyes="open", brows="sad", mouth="flat", look=(-.2, -.9), lid=.35)
        return olds(p, hx, hy, r, -34, -40, sp, s, cheeks="drained", health="frail", clothes="bed", bottom=2.4, arms=[])
    bed = bed_floor(s, "quilt", flat=.5)
    def top(p):
        jup(p, cx + 20, cy - 10, 260, -18, s, state=MC.jupan_state(2, 10, 0))
    under = bed_floor(s, None)                     # the yo and begae under him; the quilt over his body
    po, _ = fig(old); pt, _ = fig(top)
    d = assemble(s, [under, po], top=[bed, pt], extra_glow=[(200, 1880, 620, "#5a6c94", .4, 1.4)])   # the cool door light on the near floor
    d["shade"] = (1040, 2000, (.13, .17, .42), .9, .9)                   # DARK COOL field for the red CRUSH (the quilt desaturated in it)
    return d

B50 = CU.ShotBake("s50", {"d%d" % i: (lambda i=i: s50_build(1 - i / 3.0)) for i in range(4)}, ref="d0", median=30.0,
                  fixed=(.05, .8))     # a set grade: the fit lifted the band field under CRUSH

def shot50(c, f, st):
    v = lightv(st, "dark", -1.0)
    if v < 0: v = 0.0 if f < 4907 else min(1.0, (f - 4907) / 20.0)
    k = int(round(min(1.0, max(0.0, v)) * 3))                           # the door light dies in three steps
    CU.draw(c, st, B50.item("d%d" % k), drift=(0, -4))
    CU.tags(c, st, f)

# ---- 51: the door slides open; he stands in it, free
def s51_build(door=.5):
    s = room("DOOR_HALF", "door_bright", door=door)
    g = dict(hx=800, hy=760, r=230, yaw=-82); r = g["r"]           # turned to the door at the left: eye, brow tips, goatee in profile
    def old(p):
        sp = HS(eyes="open", brows="up", mouth="smile", look=(.6, -.3))
        return olds(p, g["hx"], g["hy"], r, g["yaw"], -6, sp, s, cheeks="returned", health="strong", clothes="bed", bottom=U.chest_up(g["hy"], r),
                    arms=[])
    po, _ = fig(old)
    d = assemble(s, [po], extra_glow=[(g["hx"] + 80, g["hy"] - 120, 640, "#fff0c8", .3 * door, 1.6)])
    d["L"]["glow"] = list(d["L"]["glow"]) + [(g["hx"] - 220, g["hy"] + 120, 420, "#ffe0b0", .1, 2.0),
                                             (300, 1900, 700, "#4a5c8c", .45, 1.3)]     # the door's sky light on the near floor   # front fill from the room
    d["shade"] = (1020, 2000, (.1, .13, .36), .92, .9)                   # the floor (and his robe) in COOL DARK shadow behind the red FREE
    return d

B51 = CU.ShotBake("s51", {"o%d" % i: (lambda i=i: s51_build(lerp(.5, 1.0, TS[i]))) for i in range(5)}, ref="o4", median=40.0,
                  fixed=(.05, 1.15))     # a set grade: the fit brightened the band field under FREE

def shot51(c, f, st):
    k = stepk(st, f, "door", ["open_full"], 5016)
    CU.draw(c, st, B51.item("o%d" % k), drift=(0, -4))
    CU.tags(c, st, f)

# ---- 57: over his shoulder in the doorway: the empty mat, the jupan left on it
OM57 = dict(hx=860, hy=560, r=210, yaw=-38)          # three-quarter to camera, chest-up, looking down at the mat (lead review: no back of head)
CAM57 = ("AT", (-1.55, 1.85, 1.25), (1.8, .45, 1.0), 760.0)   # my lens from the doorway, higher: the mat opens up in the lower middle
CAMK57 = dict(cx=560.0, cy=560.0)

def s57_build(down=0.0):
    s = room(CAM57, "day_grey", camk=CAMK57, door=.5)
    g = OM57; r = g["r"]
    bed = bed_floor(s, "folded")
    def jp(p):                                       # the jupan left on the mat: drawn to read (a foreshortened floor jupan is a grey smear)
        mx, my = s["pts"]["mat_chest"]; jup(p, mx, my - 20, 250, -14, s, state=MC.jupan_state(2, 10, 0))
    def old(p):
        sp = HS(eyes="half" if down < .5 else "closed", brows="calm", mouth="flat", look=(-.7, lerp(.5, .9, down)), lid=lerp(.3, .5, down))
        return olds(p, g["hx"], g["hy"], r, g["yaw"], lerp(10, 18, down), sp, s, cheeks="returned", health="strong", age="later", clothes="later",
                    bottom=U.chest_up(g["hy"], r), arms=[])
    pj, _ = fig(jp); po, _ = fig(old)
    d = assemble(s, [bed, pj, po], extra_glow=[(420, 1820, 560, "#6a7896", .3, 1.4)]); d["shade"] = (1230, 2000, (.3, .33, .46), .92, .35)   # the near mat in the shade under the caption: no white field behind the words
    return d

B57 = CU.ShotBake("s57", {"t%d" % i: (lambda i=i: s57_build(TS[i])) for i in range(5)}, ref="t0", median=34.0)

def shot57(c, f, st):
    CU.draw(c, st, B57.item("t%d" % stepk(st, f, "old", ["doorway_eyes_down"], 5628)), drift=(0, -3))
    CU.tags(c, st, f)

# ---- 58: the empty mat, straight down (no face: the lock's emptiness IS the picture)
def s58_build(dim=0.0):
    s = room("BED_TOPDOWN", "day_grey")
    bed = bed_floor(s, "folded", soban=True)
    cx, cy = MC.TOPDOWN_LOCK["chest_prop"]
    def jp(p): jup(p, cx, cy, MC.TOPDOWN_LOCK["prop_w"] * 1080, 90, s, state=MC.jupan_state(2, 10, 0))
    pj, _ = fig(jp)
    d = assemble(s, [bed, pj]); d["shade"] = (1240, 1500, (.55, .58, .7), .5)
    d["lift"] = [(120, 260, (.42, .36, .3), .1 + .1 * dim)]    # the wall top across the frame: dark wood, never a black bar
    d["L"] = dict(d["L"])
    if dim: d["L"]["vig"] = d["L"].get("vig", .16) + .15 * dim; d["expo"] = 1 - .2 * dim     # MIN-05: the grey light dims a step
    d["L"]["motes"] = dict(box=(100, 300, 980, 1200), n=40, seed=58, col="#fff4dc")
    return d

B58 = CU.ShotBake("s58", {"lit": lambda: s58_build(0), "dim": lambda: s58_build(1)}, ref="lit", median=34.0)

def shot58(c, f, st):
    w = 1.0 if f >= 5688 else 0.0                    # MIN-05: one step down, landing on "COUNTING" (5689), 1 f early (local override of the beats' 5695-5715 ease)
    with U.cam(c, st, (0, 0), 1.0):
        MC.put(c, B58.item("dim" if w else "lit"))
    CU.tags(c, st, f)


from placeholder import shots_for as _stub
SHOTS = dict(_stub("C"))
SHOTS.update({50: shot50, 51: shot51, 57: shot57, 58: shot58, 47: shot47, 48: shot48, 49: shot49, 42: shot42, 43: shot43, 44: shot44, 45: shot45, 46: shot46, 7: shot7, 8: shot8, 12: shot12, 26: shot26, 38: shot38, 52: shot52, 53: shot53, 54: shot54, 55: shot55, 56: shot56})
SHOTS = {str(k): v for k, v in SHOTS.items()}
_CK = U.consts_key(globals())                    # an edit to a placement constant re-bakes (dog_farmer A)
for _b in [v for k, v in list(globals().items()) if isinstance(v, CU.ShotBake)]: _b.extra = _CK
