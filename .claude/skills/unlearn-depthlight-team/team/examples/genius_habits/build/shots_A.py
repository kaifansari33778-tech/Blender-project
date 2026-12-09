"""shots_A.py - Artist A: genius_habits shots 1-13 (the hook at the desk, #5 talks to yourself, #4 the mess to the papers).

Every shot = a few kept pictures (one per drawing state: the place from build/genius_cast.Bedroom + painted figures, the
light pass and ONE fixed grade per shot), split into a background and figure sprites so small idle moves (breathing, a slide,
a falling pen) are drawn per frame without re-baking. States come from the beats file's actor 'drawing' keys when they
exist, else from the shot list's own beat frames (defaults below). Captions are never drawn here."""
import os, sys, math, json, hashlib
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import genius_cast as G
from genius_cast import D, Plane, form, ellipse, spline, poly, rast, mix, Cam, INK_W, RIM, W, H, LIN
import scenelib as SL
from genius_cast import bean

KP = G.Keeper(os.path.join(HERE, "cache_A"), "A1")
ROOM = None
def room():
    global ROOM
    if ROOM is None: ROOM = G.Bedroom()
    return ROOM

_WORDS = None
def words():
    global _WORDS
    if _WORDS is None: _WORDS = json.load(open(os.path.join(os.path.dirname(HERE), "words.json"), encoding="utf-8"))
    return _WORDS

def talking(f, i0, i1, step=4):
    """a mouth id while words i0..i1 are spoken (a new shape every `step` frames inside a word, closed between words)"""
    ws = words()
    ws = ws["words"] if isinstance(ws, dict) else ws
    for w in ws[i0:i1 + 1]:
        f0, f1 = w.get("f0", w.get("start_f", 0)), w.get("f1", w.get("end_f", 0))
        if f0 <= f < f1:
            if (f1 - f0) > 6 and f >= f1 - 3: return "closed"
            return ("talk", "open", "o", "talk")[((f - f0) // step + w.get("i", 0)) % 4]
    return "closed"

def act(st, aid):
    return (st.get("actors") or {}).get(aid) or {}

def drawing(st, aid, default):
    d = act(st, aid).get("drawing")
    return d if isinstance(d, str) and d else default

def ease(t):
    t = min(1.0, max(0.0, t)); return t * t * (3 - 2 * t)

def ease_out_back(t, o=1.4):
    t = min(1.0, max(0.0, t)) - 1; return 1 + t * t * ((o + 1) * t + o)

def settle(lf_since, amp, n=8):
    """a landed overshoot settling to 0 over n frames"""
    if lf_since < 0 or lf_since >= n: return 0.0
    return amp * (1 - lf_since / n) ** 3

def breath(f, amp=3.0, period=90.0, ph=0.0):
    return amp * math.sin(2 * math.pi * (f / period + ph))

# ---------------------------------------------------------------- cameras, places, cached arrays
def aim(eye, P, sx, sy, f, up=(0, 1, 0), roll=0.0):
    """the camera at eye that puts the world point P at screen (sx, sy)"""
    tgt = np.array(P, float)
    for _ in range(40):
        cam = Cam(eye, tuple(tgt), f=f, up=up, roll=roll)
        x, y = cam.pt(P); d = cam.depth(tgt)
        if abs(x - sx) < .2 and abs(y - sy) < .2: break
        tgt = tgt + cam.r * (x - sx) / f * d - cam.u * (y - sy) / f * d
    return cam

_ARR = {}
def arr_cache(name, fn, *extra):
    """a float picture kept on disk as float16 .npy (rooms and other heavy raw layers)"""
    key = hashlib.sha1((name + G._deep_src(fn) + KP.lib + repr(extra)).encode()).hexdigest()[:14]
    if key in _ARR: return _ARR[key]
    path = os.path.join(KP.folder, "arr_%s__%s.npy" % (name, key))
    if os.path.exists(path):
        a = np.load(path).astype(np.float32)
    else:
        a = np.asarray(fn(), np.float32)
        import glob
        for old in glob.glob(os.path.join(KP.folder, "arr_%s__*.npy" % name)):
            try: os.remove(old)
            except OSError: pass
        tmp = path[:-4] + ".%d.tmp.npy" % os.getpid(); np.save(tmp, a.astype(np.float16)); os.replace(tmp, path)
    _ARR[key] = a
    return a

def room_img(name, cam, tod, n_lit=0, blur=0.0, **kw):
    def mk():
        r = room().render(cam, tod, n_lit=n_lit, **kw)
        img = r["img"]
        if blur: img = cv2.GaussianBlur(img, (0, 0), blur)
        return img
    return arr_cache("room_" + name, mk, tuple(np.round(cam.e, 4)), tuple(np.round(cam.fwd, 4)), cam.f, cam.cx, cam.cy, tod, n_lit, blur, sorted(kw.items()))

def sheet3d(pl, cam, quad, col="#f4efe4", lines=True, seed=0, ink=4, maths=True, alpha=1.0, L=(-.4, -.5, .7), clip=None, curl=0.0):
    """a paper sheet: quad = 4 world corners (in order). Scribbled maths rows mapped onto it in perspective."""
    pts = [cam.pt(q) for q in quad]
    shp = poly(pts)
    m = pl.flat(shp, col, alpha=alpha, clip=clip)
    mm = m.full()
    pl.multiply(shp, (.93, .9, .92), alpha=.5 * alpha, clip=clip)
    def at(u, v):
        a, b, c, d = [np.array(q, float) for q in quad]
        p = a + (b - a) * u + (d - a) * v + (a - b + c - d) * u * v
        return cam.pt(p)
    if lines:
        r_ = np.random.default_rng(seed)
        for k in range(1, 12):
            v = k / 12.0
            pl.stroke([at(.06, v), at(.94, v)], 1.5, 1.5, "#9ab8d8", alpha=.5 * alpha, clip=mm, taper=(0, 0))
            if maths and k < 11 and r_.random() < .8:
                u = .08; n = r_.integers(3, 8)
                for _ in range(n):
                    w_ = r_.uniform(.04, .1)
                    if u + w_ > .92: break
                    pp = [at(u + w_ * t, v - .045 + .03 * math.sin(t * 9 + r_.uniform(0, 6))) for t in np.linspace(0, 1, 5)]
                    pl.stroke(pp, 2.2, 1.6, "#3a3a5a", alpha=.75 * alpha, clip=mm, taper=(.2, .2))
                    u += w_ + r_.uniform(.02, .05)
    pl.ink(shp, ink, INK_W, alpha=alpha)
    return m

def pen_2d(pl, a, b, w, L, rd=None, ink=5, col="#f2c22e"):
    """a yellow ballpoint pen: body, cap with clip, a metal tip; a -> tip, b -> cap end"""
    a, b = np.array(a, float), np.array(b, float); d = b - a; Ln = np.linalg.norm(d) + 1e-9; t = d / Ln; n = np.array([-t[1], t[0]])
    def P(u, s): q = a + t * Ln * u + n * w * .5 * s; return (float(q[0]), float(q[1]))
    tip = poly([P(0, 0), P(.08, .5), P(.08, -.5)])
    body = spline([P(.08, .8), P(.7, 1), P(.7, -1), P(.08, -.8)], t=.3)
    cap = spline([P(.68, 1.08), P(1.0, .9), P(1.0, -.9), P(.68, -1.08)], t=.4)
    whole = D.path_union(tip, body, cap)
    form(pl, tip, "#c8c4bc", light=L, shade="#5a5854", core=.1, spec=(.6, 10), ink=0, R=w * .3)
    form(pl, body, col, light=L, shade=mix(col, "#3a2008", .5), core=.05, grad=.6, rim=RIM, rim_dir=rd, rim_px=3, ink=0, R=w * .5)
    form(pl, cap, "#2a4a7a", light=L, shade="#10203a", core=.1, spec=(.5, 12), rim=RIM, rim_dir=rd, rim_px=3, ink=0, R=w * .5)
    pl.stroke([P(.74, -.9), P(.97, -1.25)], w * .22, w * .2, "#c8c4bc", taper=(0, 0))
    pl.ink(whole, ink, INK_W)

# ---------------------------------------------------------------- the bake: one fixed grade per shot, each layer kept on its own
class Shot:
    """A shot's kept pictures. bg(): the place (raw float rgb, full frame). layers: name -> fn(state) -> list of Planes (painted over bg).
    L: the light-pass dict; occl(): an optional occluder alpha. ref: {layer: state} for the reference picture the grade is measured on.
    Each (layer, state) is finished (light pass + the fixed grade) over the bg and cut to its own alpha, so layers move independently."""
    def __init__(self, n, bg, layers, L, ref, median=36.0, occl=None, chroma=.88):
        self.n, self.bgfn, self.layers, self.L, self.ref, self.median, self.occlfn, self.chroma = n, bg, layers, L, ref, median, occl, chroma
        self._bg = None; self._prm = None; self._occl = None
        self.src = G._deep_src(bg) + "".join(G._deep_src(f) for f in layers.values()) + repr(L)[:4000]
    def raw_bg(self):
        if self._bg is None: self._bg = arr_cache("bg%s" % self.n, self.bgfn)
        return self._bg
    def occl(self):
        if self.occlfn is None: return None
        if self._occl is None: self._occl = self.occlfn()
        return self._occl
    def L_of(self):
        return self.L() if callable(self.L) else self.L
    def prm(self):
        if self._prm is None:
            def mk():
                img = self.raw_bg()
                for nm, stt in self.ref.items():
                    img = D.compose([(p, {}) for p in self.layers[nm](stt)], base=img)
                return G.grade_params(G.light_pass(img, self.L_of(), self.occl()), self.median)
            self._prm = KP.json("prm%s" % self.n, mk, self.src, repr(self.ref), self.median)
        return self._prm
    def bg(self):
        def mk(): return G.finish(self.raw_bg(), self.L_of(), self.prm(), self.occl(), self.chroma)
        return KP.kept("s%s_bg" % self.n, mk, self.src, self.prm())
    def layer(self, nm, stt):
        def mk():
            pls = self.layers[nm](stt)
            img = D.compose([(p, {}) for p in pls], base=self.raw_bg())
            a = np.zeros((H, W), np.float32)
            for p in pls: a = 1 - (1 - a) * (1 - np.clip(p.a, 0, 1))
            fin = G.finish(img, self.L_of(), self.prm(), self.occl(), self.chroma)
            return G.sprite_of(fin, np.clip(a * 1.01, 0, 1))
        return KP.kept("s%s_%s_%s" % (self.n, nm, hashlib.sha1(repr(stt).encode()).hexdigest()[:10]), mk, self.src, self.prm(), repr(stt))

def frame(c, st, S, items, cam=True):
    """the finished bg under the camera, then items [(layer, state, dict(dx, dy, alpha, scale, about, rot))] in order"""
    ctx = SL.camera(c, st) if cam else None
    if ctx: ctx.__enter__()
    try:
        img, _ = S.bg()
        c.drawImageRect(img, skia.Rect.MakeLTRB(-30, -50, W + 30, H + 50), LIN)   # a bleed for shakes and tilts
        c.drawImage(img, 0, 0, LIN)
        for it in items:
            nm, stt = it[0], it[1]; kw = it[2] if len(it) > 2 else {}
            G.put(c, S.layer(nm, stt), **kw)
    finally:
        if ctx: ctx.__exit__(None, None, None)

def sched(st, f, aid, default, swaps):
    """the drawing of actor aid at frame f: the beats file's value when there is one, else the shot list's swaps [(frame, drawing)]"""
    if False:   # beats-file drawings are NOT used: its swaps are drawing/drawing_b + blend; the swap frames below are the beats file's
        d = act(st, aid).get("drawing")
        if isinstance(d, str) and d: return d
    cur = default
    for fr, dname in swaps:
        if f >= fr: cur = dname
    return cur

def since(f, fr): return f - fr

def blink_at(f, f0, every=(150, 95, 170, 120), dur=4, first=40):
    """a blink schedule: True on blink frames (first at f0+first, then the gaps in `every`)"""
    t = f0 + first; i = 0
    while t <= f:
        if t <= f < t + dur: return True
        t += every[i % len(every)]; i += 1
    return False


def on_plane(cam, sx, sy, y):
    """the world point on the horizontal plane at height y seen at screen (sx, sy)"""
    d = cam.fwd + cam.r * (sx - cam.cx) / cam.f - cam.u * (sy - cam.cy) / cam.f
    t = (y - cam.e[1]) / d[1]
    return tuple(cam.e + d * t)

def sheet_at(p, cam, cx, cy, w, h, ang, y=.781, **kw):
    """a paper sheet centred at screen (cx, cy) on the plane at height y, w x h metres, turned ang degrees"""
    c0 = np.array(on_plane(cam, cx, cy, y)); a = math.radians(ang)
    u = np.array([math.cos(a), 0, math.sin(a)]) * w / 2; v = np.array([-math.sin(a), 0, math.cos(a)]) * h / 2
    return sheet3d(p, cam, [tuple(c0 - u - v), tuple(c0 + u - v), tuple(c0 + u + v), tuple(c0 - u + v)], **kw)

# ====================================================================== SHOT 1: asleep on the maths, the cat pushes the pen (f 0-108)
NIGHT_L, NIGHT_RD = (-.25, -.45, .75), (.55, -1, 0)
def s1_cam(): return aim((1.66, .9, 3.76), G.LAMP_BULB, 760, 330, 950)
def s1_bg():
    cam = s1_cam()
    img = room().render(cam, "night_lamp", scale=1)["img"]
    p = Plane()
    sheet_at(p, cam, 700, 1010, .13, .1, -14, seed=1, ink=4)
    sheet_at(p, cam, 880, 900, .13, .1, 24, seed=2, ink=3)
    sheet_at(p, cam, 330, 850, .12, .09, 8, seed=3, ink=3)
    # a mug and a closed book at the back right
    form(p, spline([(890, 640), (980, 640), (985, 740), (885, 740)], t=.3), "#3e6a8a", light=NIGHT_L, shade="#1a2a40", core=.1, rim=RIM, rim_dir=NIGHT_RD, rim_px=6, ink=8, R=40)
    p.flat(ellipse(935, 642, 46, 10), "#2a1a12"); p.ink(ellipse(935, 642, 46, 10), 6, INK_W)
    p.stroke([(985, 665), (1010, 690), (984, 718)], 9, 9, "#3e6a8a", taper=(0, 0)); p.stroke([(985, 665), (1010, 690), (984, 718)], 15, 15, INK_W, alpha=.5, taper=(0, 0))
    G.contact(p, 935, 742, 60, 9, alpha=.6, blur=6)
    # near the lens: the maths textbook (closed, foreshortened), an eraser and a ruler
    bk = [(560, 1560), (1080, 1440), (1080, 1920), (700, 1920)]
    form(p, poly([(560, 1520), (1080, 1400), (1080, 1440), (560, 1560)]), "#f2ead8", light=NIGHT_L, shade="#a89880", core=.1, ink=0, R=30)
    for k in range(5): p.stroke([(565, 1526 + k * 7), (1080, 1406 + k * 7)], 1.5, 1.5, "#b8a890", alpha=.7, taper=(0, 0))
    form(p, poly([(540, 1470), (1080, 1345), (1080, 1400), (560, 1520)]), "#c8463a", light=NIGHT_L, shade="#6a1a1a", core=.1, rim=RIM, rim_dir=NIGHT_RD, rim_px=8, ink=0, R=60)
    p.ink(poly([(540, 1470), (1080, 1345), (1080, 1440), (560, 1560)]), 9, INK_W)
    p.flat(poly([(700, 1450), (900, 1405), (905, 1425), (705, 1470)]), "#f4e6b0", alpha=.9)
    form(p, poly([(150, 1240), (470, 1120), (490, 1160), (170, 1290)]), "#e8d07a", light=NIGHT_L, shade="#8a6a2a", core=.1, ink=7, R=20)
    for k in range(9):
        x0 = 170 + k * 34; y0 = 1235 - k * 12.6
        p.stroke([(x0, y0), (x0 + 3, y0 + (14 if k % 2 else 22))], 2, 2, "#5a4020", taper=(0, 0))
    form(p, spline([(820, 1180), (930, 1150), (950, 1200), (840, 1235)], t=.3), "#f0a0b0", light=NIGHT_L, shade="#9a5060", core=.1, rim=RIM, rim_dir=NIGHT_RD, rim_px=5, ink=8, R=30)
    G.contact(p, 885, 1225, 70, 10, alpha=.6, blur=6)
    return D.compose([(p, {})], base=img)
def s1_L():
    return dict(core=[(760, 330, 220, (1, .8, .5), .7)], glow=[(760, 330, 850, (1, .6, .3), .32, 1.8), (40, 300, 600, (.35, .45, .8), .2)],
                haze=[(500, 1000, (.95, .62, .4), .14)], motes=dict(box=(420, 120, 1040, 700), n=40, seed=1, col="#ffe0b0", k=.5),
                bloom=(.78, .4, (1, .8, .55)), vig=.22, sat=.98)
HX1, HY1, HR1 = 690, 800, 210
def s1_hero(stt):
    """the head lying on the maths (rolled 72 deg: crown to the right, pencil up), the slumped shoulders at the left desk edge,
    the near arm on the desk with the ball hand limp by his face"""
    eyes, mouth = stt
    p = Plane(); p.ink_k = 1.32
    hx, hy, r = HX1, HY1, HR1
    ang = 42
    Lr, rdr = G.unroll_light(NIGHT_L, ang), G.unroll_light((NIGHT_RD[0], NIGHT_RD[1], 0), ang)[:2]
    def unrot(x, y):
        a_ = math.radians(-ang); dx, dy = x - hx, y - hy
        return (hx + dx * math.cos(a_) - dy * math.sin(a_), hy + dx * math.sin(a_) + dy * math.cos(a_))
    bp = Plane(); bp.ink_k = 1.32
    G.hero(bp, hx, hy, r, -6, 4, G.HSPEC(), Lr, rdr, head=False, bottom=6.0, strings=True, pocket=False,
           arms=[dict(sh="near", hand=unrot(560, 1030), bend=-.45, hr=r * .3)])
    bp = G.roll_plane(bp, ang, hx, hy)
    G.over(p, bp)
    hp = Plane(); hp.ink_k = 1.32
    G.hero_head(hp, hx, hy, r, -6, 4, G.HSPEC(eyes=eyes, mouth=mouth, brows="calm"), Lr, rdr, ink=13, tuft=1.0)
    hp = G.roll_plane(hp, ang, hx, hy)
    M = np.float32([[1, 0, 0], [0, .94, (1 - .94) * (hy + r)]])     # the cheek squashed onto the desk
    hp.rgb = cv2.warpAffine(hp.rgb, M, (W, H), flags=cv2.INTER_CUBIC); hp.a = np.clip(cv2.warpAffine(hp.a, M, (W, H), flags=cv2.INTER_CUBIC), 0, 1)
    G.contact(p, hx - 10, hy + r * .9, r * .95, 26, alpha=0, blur=1)
    q = Plane(); G.contact(q, hx - 10, hy + r * .95, r * .9, 30, alpha=.0)
    G.over(p, hp)
    # drool on the paper under the mouth
    p.flat(ellipse(hx - 150, hy + r * .9, 30, 8), "#d8eef8", alpha=.85); p.ink(ellipse(hx - 150, hy + r * .9, 30, 8), 3, INK_W, alpha=.5)
    return [p]
def s1_shadow(stt):
    p = Plane()
    p.flat(ellipse(HX1 - 10, HY1 + HR1 * .96, HR1 * .95, 26), (.16, .08, .06), alpha=.55, blur=14)
    p.flat(ellipse(560, 1075, 90, 18), (.16, .08, .06), alpha=.5, blur=10)
    return [p]
def s1_cat(stt):
    p = Plane(); p.ink_k = 1.25
    cam = G.cat_cam(18, -4, 270, 605, 88, anchor=(0, 2.0, 0))
    paw = {"pen_push_1": (.62, .5, 2.1), "pen_push_2": (.75, .3, 2.5), "pen_push_3": (.85, .28, 2.7)}[stt]
    G.Cat("sit_paw", head_yaw=-6, eyes="open", look=(0, 0), paw=paw, pupils="round").paint(p, cam, L=NIGHT_L, rd=NIGHT_RD, ink=10)
    return [p]
def s1_catshadow(stt):
    p = Plane(); cam = G.cat_cam(18, -4, 270, 605, 88, anchor=(0, 2.0, 0)); g0 = cam.pt((0, 0, .3))
    p.flat(ellipse(g0[0] + 10, g0[1] + 2, 150, 20), (.16, .08, .06), alpha=.55, blur=10)
    return [p]
PEN1 = ((30, 800), (290, 760))      # big enough to read (260 px), cap end under the cat's paw
def s1_pen(stt):
    p = Plane(); p.ink_k = 1.3
    pen_2d(p, PEN1[0], PEN1[1], 36, NIGHT_L, NIGHT_RD, ink=7)
    return [p]
S1 = Shot(1, s1_bg, dict(hero=s1_hero, shadow=s1_shadow, cat=s1_cat, catshadow=s1_catshadow, pen=s1_pen), s1_L,
          dict(shadow=0, catshadow=0, hero=("closed", "o"), cat="pen_push_1", pen=0), median=38)

def shot1(c, f, st):
    cat = sched(st, f, "cat", "pen_push_1", [(57, "pen_push_2"), (85, "pen_push_3")])
    pk = {}
    if f >= 57: pk = dict(dx=-55 * ease((f - 57) / 8), dy=6 * ease((f - 57) / 8))
    if f >= 85:     # the pen tips over the edge (6 f), then falls out bottom-left, gone by +18 f
        t = f - 85; fall = max(0, t - 5)
        pk = dict(dx=-55 - 8 * min(t, 6) - 7 * fall, dy=6 + 1.6 * fall * fall, rot=-ease(t / 6) * 40 - 12 * fall, about=PEN1[0])
    br = breath(f, 2.5, 100)
    mouth = "o" if math.sin(f * 2 * math.pi / 100) > -.2 else "open"
    items = [("catshadow", 0), ("cat", cat), ("shadow", 0, dict(dy=br * .5)), ("hero", ("closed", mouth), dict(dy=br * .5))]
    if f < 85 + 24: items.insert(1, ("pen", 0, pk))      # under the cat: the paw sits ON it
    frame(c, st, S1, items)

def cat_leg_2d(p, a, b, w, L, rd, ink=10, stripes=4, pads_down=True):
    """a ginger foreleg from a (off-frame) to the round white paw at b: fur tube, tabby bands, white sock, toe lines"""
    a, b = np.array(a, float), np.array(b, float); d = b - a; Ln = np.linalg.norm(d); t = d / Ln; n = np.array([-t[1], t[0]])
    leg = D.taper_poly([tuple(a), tuple(a + d * .55 + n * w * .15), tuple(b - t * w * .3)], w * 1.15, w * .9, taper=(0, 0))
    m = form(p, leg, G.GINGER, light=L, shade=G.GINGER_SH, core=.08, grad=.8, rim=RIM, rim_dir=rd, rim_px=10, ink=ink, R=w * .6)
    mm = m.full()
    for k in range(stripes):
        c_ = a + d * (.12 + k * .16)
        p.stroke([tuple(c_ - n * w * .62), tuple(c_ + t * w * .12), tuple(c_ + n * w * .62)], w * .16, w * .1, G.GINGER_DK, alpha=.85, clip=mm, taper=(.3, .3))
    sock = D.taper_poly([tuple(b - t * w * 1.4), tuple(b - t * w * .3)], w * .95, w * .9, taper=(0, 0))
    form(p, sock, G.FUR_W, light=L, shade=G.FUR_W_SH, core=.08, rim=RIM, rim_dir=rd, rim_px=6, ink=ink * .8, R=w * .5)
    paw = ellipse(b[0], b[1], w * .62, w * .5)
    form(p, paw, G.FUR_W, light=L, shade=G.FUR_W_SH, core=.08, rim=RIM, rim_dir=rd, rim_px=5, ink=ink * .9, R=w * .5)
    for s_ in (-.25, .05, .33):
        q = b + n * w * s_ * 1.2
        p.stroke([(q[0], q[1] + w * .12), (q[0], q[1] + w * .42)], max(2, w * .05), max(1.5, w * .04), INK_W, alpha=.8, taper=(.2, .4))
    return m

# ====================================================================== SHOT 2: profile ECU on the desk, the paw lands on his head (f 109-187)
def s2_cam(): return aim((1.75, .84, 3.86), G.LAMP_BULB, 860, 240, 900)
def s2_bg():
    cam = s2_cam()
    img = room().render(cam, "night_lamp", scale=1)["img"]
    img = cv2.GaussianBlur(img, (0, 0), 5)     # the room behind is out of focus at this distance
    p = Plane()
    # the maths sheet under his cheek, foreshortened toward the lens
    sheet3d(p, cam, [on_plane(cam, 60, 1240, .781), on_plane(cam, 1000, 1210, .781), on_plane(cam, 1180, 1560, .781), on_plane(cam, -100, 1640, .781)], seed=7, ink=5)
    # near the lens on the desk: the pink eraser, pencil shavings, the corner of the red textbook
    form(p, spline([(700, 1700), (900, 1640), (940, 1760), (730, 1830)], t=.3), "#f0a0b0", light=NIGHT_L, shade="#9a5060", core=.1, rim=RIM, rim_dir=NIGHT_RD, rim_px=8, ink=12, R=60)
    p.flat(ellipse(830, 1835, 150, 22), (.16, .08, .06), alpha=.5, blur=10)
    for k, (x, y) in enumerate([(300, 1700), (380, 1760), (250, 1800), (450, 1690)]):
        sh_ = spline([(x - 40, y), (x, y - 25), (x + 45, y - 5), (x + 20, y + 20), (x - 30, y + 18)], t=.7)
        form(p, sh_, "#e8c890", light=NIGHT_L, shade="#9a7040", core=.1, ink=5, R=20)
        p.stroke([(x - 30, y + 12), (x + 15, y + 14)], 6, 4, "#c84a3a", alpha=.9, taper=(.2, .2))
    form(p, poly([(-20, 1430), (330, 1490), (300, 1920), (-20, 1920)]), "#c8463a", light=NIGHT_L, shade="#6a1a1a", core=.1, rim=RIM, rim_dir=NIGHT_RD, rim_px=10, ink=12, R=120)
    return D.compose([(p, {})], base=img)
def s2_L():
    return dict(core=[(860, 240, 200, (1, .8, .5), .7)], glow=[(860, 240, 800, (1, .6, .3), .32, 1.8)],
                haze=[(300, 900, (.95, .62, .4), .12)], motes=dict(box=(500, 60, 1040, 600), n=30, seed=2, col="#ffe0b0", k=.5),
                bloom=(.78, .4, (1, .8, .55)), vig=.22, sat=.98)
HX2, HY2, HR2 = 760, 880, 380
def s2_hero(stt):
    mouth, dent = stt
    p = Plane(); p.ink_k = 1.35
    hp = Plane(); hp.ink_k = 1.35
    ang = -8
    Lr = G.unroll_light(NIGHT_L, ang); rdr = G.unroll_light((NIGHT_RD[0], NIGHT_RD[1], 0), ang)[:2]
    # the hood and shoulder behind the head, going off the right edge
    form(hp, spline([(900, 1240), (1000, 1000), (1120, 960), (1120, 1290)], t=.6), G.TEAL, light=Lr, shade=G.TEAL_SH, core=.08, rim=RIM, rim_dir=rdr, rim_px=12, ink=15, R=200)
    G.hero_head(hp, HX2, HY2, HR2, -84, 2, G.HSPEC(eyes="closed", mouth=mouth, brows="calm"), Lr, rdr, ink=16, tuft=1.0, pencil=False)
    hp = G.roll_plane(hp, ang, HX2, HY2)
    sq = .9 - dent * .015
    M = np.float32([[1, 0, 0], [0, sq, (1 - sq) * (HY2 + HR2)]])
    hp.rgb = cv2.warpAffine(hp.rgb, M, (W, H), flags=cv2.INTER_CUBIC); hp.a = np.clip(cv2.warpAffine(hp.a, M, (W, H), flags=cv2.INTER_CUBIC), 0, 1)
    p.flat(ellipse(HX2 - 40, HY2 + HR2 * .93, HR2 * .9, 30), (.2, .12, .1), alpha=.55, blur=16)
    G.over(p, hp)
    # the cheek bulge where it presses, and the drool line onto the paper
    mx, my = HX2 - HR2 * .93, HY2 + HR2 * .38
    p.stroke([(mx + 6, my), (mx - 4, my + 70), (mx - 10, HY2 + HR2 * .9)], 7, 5, "#cfeaf6", alpha=.9, taper=(.2, 0))
    p.flat(ellipse(mx - 14, HY2 + HR2 * .91, 34, 9), "#d8eef8", alpha=.85)
    return [p]
def s2_paw(stt):
    p = Plane(); p.ink_k = 1.3
    cat_leg_2d(p, (930, -60), (785, 528), 120, NIGHT_L, NIGHT_RD, ink=12)
    return [p]
S2 = Shot(2, s2_bg, dict(hero=s2_hero, paw=s2_paw), s2_L, dict(hero=("open", 0), paw=0), median=38)

def shot2(c, f, st):
    br = breath(f, 2.5, 100)
    since_ = f - 149
    items = []
    dent = 0
    if since_ >= 12 and since_ < 18: dent = 1
    pdy = None
    if since_ >= 0:
        pdy = -560 * (1 - ease(since_ / 12)) + settle(since_ - 12, 6, 6)
    mouth = "open" if math.sin(f * 2 * math.pi / 100) > -.3 else "o"
    hd = (6 * (1 - (since_ - 12) / 6)) if 12 <= since_ < 18 else 0
    items.append(("hero", (mouth, 0), dict(dy=br * .5 + hd * .4)))
    if pdy is not None: items.append(("paw", 0, dict(dy=pdy + hd)))
    frame(c, st, S2, items)

# ====================================================================== SHOT 3: the 'genius' lifts his head, paper on his cheek (f 188-248)
def s3_cam(): return aim((2.05, .74, 3.3), G.LAMP_BULB, 470, 500, 1000)
def s3_bg():
    cam = s3_cam()
    img = room().render(cam, "night_lamp", scale=1)["img"]
    return cv2.GaussianBlur(img, (0, 0), 2.5)
def s3_L():
    return dict(core=[(470, 500, 240, (1, .82, .52), .55)], glow=[(470, 500, 900, (1, .6, .3), .28, 1.8), (1000, 300, 500, (.35, .45, .8), .18)],
                haze=[(400, 1000, (.95, .62, .4), .14)], motes=dict(box=(100, 100, 1000, 800), n=40, seed=3, col="#ffe0b0", k=.5),
                bloom=(.78, .4, (1, .8, .55)), vig=.22, sat=.98)
HX3, HY3, HR3 = 420, 700, 245
def s3_paper(p):
    """the maths sheet stuck flat on his LEFT cheek (screen right), one corner peeling, hanging off below the jaw"""
    hx, hy, r = HX3, HY3, HR3
    q = [G.head_pt(hx, hy, r, x, y, z, -25, -14)[:2] for (x, y, z) in [(.38, -.12, .93), (.95, .0, .3), (1.02, -.8, .1), (.5, -1.02, .5)]]
    q[2] = (q[2][0] + 40, q[2][1] + 60); q[3] = (q[3][0] + 10, q[3][1] + 90)
    shp = spline(q + [q[0]], t=.2) if False else poly(q)
    m = p.flat(shp, "#f4efe4"); mm = m.full()
    for k in range(6):
        a_ = (q[0][0] * (1 - k / 6) + q[3][0] * k / 6, q[0][1] * (1 - k / 6) + q[3][1] * k / 6)
        b_ = (q[1][0] * (1 - k / 6) + q[2][0] * k / 6, q[1][1] * (1 - k / 6) + q[2][1] * k / 6)
        p.stroke([a_, b_], 2, 2, "#9ab8d8", alpha=.6, clip=mm, taper=(0, 0))
        mid = ((a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2)
        p.stroke([(a_[0] + 12, a_[1] + 8), (mid[0], mid[1] + 4), (mid[0] + 20, mid[1] - 6)], 3, 2, "#3a3a5a", alpha=.7, clip=mm, taper=(.2, .2))
    p.multiply(shp, (.85, .82, .86), alpha=.5, clip=mm)
    # the peeling corner
    c_ = q[2]; fold = poly([c_, (c_[0] - 60, c_[1] - 10), (c_[0] - 20, c_[1] - 55)])
    p.flat(fold, "#e2d8c8"); p.ink(fold, 4, INK_W)
    p.ink(shp, 5, INK_W)
def s3_hero(stt):
    eyes = stt
    p = Plane(); p.ink_k = 1.32
    spec = G.HSPEC(eyes="open", lid=.55, mouth="o", brows="sad", look=(.4, .1)) if eyes == "open" else G.HSPEC(eyes="closed", mouth="o", brows="sad")
    G.hero(p, HX3, HY3, HR3, -25, -14, spec, NIGHT_L, NIGHT_RD, ink=13, bottom=3.2, tuft_flat=.75, paper=s3_paper,
           arms=[dict(sh="right", hand=(HX3 + 40, HY3 + HR3 * 1.05), bend=-.5, before_head=False, hr=HR3 * .3)])
    return [p]
def s3_desk(stt):
    """the desk's front edge just above the lens: the near desk top as a thin lit strip, the front board in shadow with its two
    drawers, a sticker and a charger cable hanging over the edge (a dark foreground frame)"""
    p = Plane(); p.ink_k = 1.3
    y0, y1 = 1250, 1215
    top = poly([(-20, y0 - 40), (1100, y1 - 40), (1100, y1), (-20, y0)])
    front = poly([(-20, y0), (1100, y1), (1100, 1920), (-20, 1920)])
    form(p, top, "#c89a68", light=NIGHT_L, shade="#7a5034", core=.0, grad=.5, rim=RIM, rim_dir=(0, -1, 0), rim_px=6, ink=0, R=40)
    p.grad(front, [(0, "#4a3022"), (1, "#1e120c")], (0, y0), (0, 1920))
    p.ink(poly([(-20, y0 - 40), (1100, y1 - 40), (1100, 1920), (-20, 1920)]), 12, INK_W)
    p.stroke([(-20, y0), (1100, y1)], 6, 6, INK_W, taper=(0, 0))
    for (xa, xb) in ((60, 500), (580, 1020)):          # two drawers
        ya, yb = 1455 - xa * .03, 1800
        d_ = poly([(xa, ya), (xb, ya - (xb - xa) * .03), (xb, yb), (xa, yb)])
        p.grad(d_, [(0, "#5a3a28"), (1, "#2a1a12")], (0, ya), (0, yb)); p.ink(d_, 7, INK_W)
        hx_ = (xa + xb) / 2
        form(p, spline([(hx_ - 70, ya + 70), (hx_ + 70, ya + 66), (hx_ + 70, ya + 92), (hx_ - 70, ya + 96)], t=.3), "#b8a890", light=NIGHT_L, shade="#4a3a2a", core=.1, spec=(.5, 10), ink=6, R=14)
    # a round sticker on the left drawer, a sticky note on the right
    form(p, ellipse(200, 1650, 52, 52), "#e8b23a", light=NIGHT_L, shade="#7a5a1a", core=.1, ink=6, R=40)
    p.stroke([(178, 1660), (200, 1672), (224, 1660)], 6, 6, "#4a2a12", taper=(0, 0)); p.flat(ellipse(184, 1638, 6, 8), "#4a2a12"); p.flat(ellipse(216, 1638, 6, 8), "#4a2a12")
    sn = poly([(760, 1600), (880, 1592), (884, 1700), (764, 1708)])
    p.flat(sn, "#e8e070", alpha=.85); p.ink(sn, 5, INK_W)
    for k in range(3): p.stroke([(775, 1625 + k * 22), (860, 1620 + k * 22)], 3, 3, "#4a4a6a", alpha=.6, taper=(0, 0))
    # the charger cable over the edge, its plug dangling
    cab = [(640, y0 - 52), (650, y0 + 10), (630, y0 + 180), (660, y0 + 430)]
    p.stroke(cab, 16, 16, INK_W, taper=(0, 0)); p.stroke(cab, 9, 9, "#e8e4dc", taper=(0, 0))
    form(p, poly([(640, 1680), (684, 1675), (688, 1740), (644, 1745)]), "#f0ece4", light=NIGHT_L, shade="#8a8680", core=.1, ink=6, R=20)
    p.flat(ellipse(560, y0 - 25, 160, 12), (.16, .08, .06), alpha=.5, blur=8)
    return [p]
def s3_cat(stt):
    p = Plane(); p.ink_k = 1.25
    cam = G.cat_cam(40, -8, 860, 960, 96, anchor=(0, 2.0, 0))
    G.Cat("sit", head_yaw=12, eyes="half", lid=0.0, look=(-.8, 0), pupils="round").paint(p, cam, L=NIGHT_L, rd=NIGHT_RD, ink=10)
    g0 = cam.pt((0, 0, .3)); p2 = Plane(); p2.flat(ellipse(g0[0], g0[1] + 4, 160, 20), (.16, .08, .06), alpha=.55, blur=10)
    return [p2, p]
S3 = Shot(3, s3_bg, dict(hero=s3_hero, cat=s3_cat, desk=s3_desk), s3_L, dict(hero="open", cat=0, desk=0), median=38)

def shot3(c, f, st):
    lf = f - 188
    blink = 30 <= lf < 34
    br = breath(f, 3, 90)
    sway = math.sin(lf / 61 * math.pi) * 6      # a slow groggy sway
    frame(c, st, S3, [("cat", 0), ("hero", "closed" if blink else "open", dict(dx=sway, dy=br)), ("desk", 0)])

# ---------------------------------------------------------------- shared by the morning shots
MORN_L, MORN_RD = (-.55, -.45, .6), (-1, -.35, 0)
_WF = None
def word_frames():
    global _WF
    if _WF is None:
        ws = words(); ws = ws["words"] if isinstance(ws, dict) else ws
        _WF = [(w["f0"], w["f1"], w.get("i", k)) for k, w in enumerate(ws)]
    return _WF
def talk_mouth(f, step=4, shapes=("talk", "open", "o", "talk")):
    """the mouth shape at frame f from the narration's word timings: a new shape every `step` frames inside a word, closed between"""
    for (a, b, i) in word_frames():
        if a <= f < b:
            if b - a > 6 and f >= b - 2: return "closed"
            return shapes[((f - a) // step + i) % len(shapes)]
    return "closed"
def bulb_layers(cam, sock=False, charge=None):
    """layer fns for the bulb string: state n_lit -> [glow plane, string plane]; the glow is painted (soft warm pools) so it can fade"""
    def fn(stt):
        n_lit = stt if not isinstance(stt, tuple) else stt[0]
        p = Plane(); p.ink_k = 1.25
        glows = G.bulbs(p, cam, n_lit=n_lit, sock=sock, charge=charge if not isinstance(stt, tuple) else stt[1])
        g = Plane()
        for (x, y, rb, k) in glows:
            if sock and rb > 30:      # the bulb inside the sock: only a tight orange halo, so its sprite never covers the shirts beside it
                g.flat(ellipse(x, y, rb * 2.2, rb * 2.4), "#ff8a2a", alpha=.5 * k, blur=rb * .9); continue
            g.flat(ellipse(x, y + rb * .8, rb * 9, rb * 8), "#ffb860", alpha=.45 * k, blur=rb * 4)
            g.flat(ellipse(x, y, rb * 3.2, rb * 3.2), "#fff0c0", alpha=.75 * k, blur=rb * 1.4)
        return [g, p]
    return fn

# ====================================================================== SHOT 4: the professor of one: bulb 1 snaps on (f 249-416)
def s4_cam(): return aim((3.0, 1.45, 2.2), (.08, 1.9, 3.35), 180, 290, 850)
def s4_bg():
    cam = s4_cam()
    return room().render(cam, "morning", n_lit=0, scale=1)["img"]
def s4_L():
    return dict(core=[(0, 420, 420, (1, .86, .6), .55)], glow=[(-60, 520, 1100, (1, .78, .48), .3, 1.6), (1080, 1200, 700, (.5, .62, .9), .14)],
                haze=[(200, 1100, (1, .85, .6), .12)], motes=dict(box=(0, 150, 700, 1000), n=45, seed=4, col="#fff0c8", k=.5),
                bloom=(.8, .35, (1, .86, .62)), vig=.18, sat=1.0)
HX4, HY4, HR4 = 660, 620, 200
def s4_body(stt):
    sw = stt
    p = Plane(); p.ink_k = 1.32
    G.hero(p, HX4, HY4, HR4, -72, 0, G.HSPEC(), MORN_L, MORN_RD, ink=13, bottom=7.5, head=False, swing=sw)
    return [p]
def s4_arm(stt):
    p = Plane(); p.ink_k = 1.32
    a = math.radians(-72); sh = (HX4 + math.copysign(HR4 * 1.05, math.sin(a)) * max(.35, abs(math.cos(a))) + math.sin(a) * HR4 * .1, HY4 + HR4 * 1.35)
    G.harm(p, sh, (420, 730 + stt), MORN_L, MORN_RD, HR4 * .3, ink=13, bend=-.3)
    return [p]
def s4_head(stt):
    mouth, eyes = stt
    p = Plane(); p.ink_k = 1.32
    G.hero_head(p, HX4, HY4, HR4, -72, 0, G.HSPEC(eyes=eyes, mouth=mouth, brows="raised", look=(-.6, 0)), MORN_L, MORN_RD, ink=13)
    return [p]
def s4_duvet(stt):
    """the bed corner near the lens, bottom left: the duvet the cat lies on"""
    p = Plane(); p.ink_k = 1.3
    shp = spline([(-40, 1080), (200, 1020), (420, 1050), (560, 1180), (580, 1500), (520, 1980), (-40, 1980)], t=.7)
    m = form(p, shp, "#e0b860", light=MORN_L, shade="#9a6a3a", core=.05, grad=.8, rim=RIM, rim_dir=MORN_RD, rim_px=10, ink=13, R=260)
    mm = m.full()
    for k in range(7):
        x0 = -40 + k * 95
        p.stroke([(x0, 1040), (x0 + 60, 1400), (x0 + 30, 1980)], 34, 30, "#c8903a", alpha=.55, clip=mm, taper=(0, 0))
    for k in range(4):
        p.stroke([(60 + k * 120, 1300 + k * 40), (140 + k * 120, 1360 + k * 40), (200 + k * 120, 1340 + k * 40)], 7, 3, "#8a5a2a", alpha=.6, clip=mm, taper=(.3, .3))
    return [p]
def s4_cat_cam(): return G.cat_cam(-30, 14, 290, 1040, 108, anchor=(0, 1.2, 0))
def s4_cat(stt):
    p = Plane(); p.ink_k = 1.25
    cam = s4_cat_cam()
    if stt == "side":
        c = G.Cat("loaf", head_yaw=-22, eyes="half", lid=0.0, look=(1, 0), pupils="round")
    else:
        c = G.Cat("loaf", head_yaw=-22, eyes="open", look=(.1, 0), pupils="round")
    sh = Plane(); g0 = cam.pt((0, 0, 0)); sh.flat(ellipse(g0[0], g0[1] + 6, 200, 34), (.3, .18, .1), alpha=.5, blur=14)
    c.paint(p, cam, L=MORN_L, rd=MORN_RD, ink=10)
    return [sh, p]
S4 = Shot(4, s4_bg, dict(body=s4_body, head=s4_head, arm=s4_arm, duvet=s4_duvet, cat=s4_cat, bulbs=bulb_layers(s4_cam())), s4_L,
          dict(bulbs=1, body=0, head=("talk", "open"), arm=0, duvet=0, cat="ahead"), median=42)

def shot4(c, f, st):
    lf = f - 249
    # the walk on twos: 4 drawings (drawstring swing), body bob 6 px, head follows
    ph = (f // 2) % 16 / 16.0
    sw = (-1, -.4, 1, .4)[int(ph * 4)]
    bob = -6 * abs(math.sin(ph * 2 * math.pi))
    eyes = "closed" if blink_at(f, 249, first=58) else "open"
    mouth = talk_mouth(f)
    cat = sched(st, f, "cat", "ahead", [(359, "side")])
    lit = sched(st, f, "bulbs", "lit_0", [(270, "lit_1")])
    items = [("bulbs", 0)]
    if lit != "lit_0":
        k = 1.0 if f >= 273 else ease((f - 270 + 1) / 4)
        items.append(("bulbs", 1, dict(alpha=k)))
    gest = int(round(-18 * math.sin(lf / 30.0 * math.pi) / 6)) * 6     # the lecturing hand beats up and down (3 drawings)
    items += [("body", sw, dict(dy=bob)), ("head", (mouth, eyes), dict(dy=bob * 1.1)), ("arm", gest, dict(dy=bob)), ("duvet", 0), ("cat", cat, dict(dy=breath(f, 2, 110)))]
    frame(c, st, S4, items)

# ====================================================================== SHOT 5: over his shoulder to the neighbour's window (f 417-509)
def s5_cam(): return aim((2.85, 1.45, 3.45), (2.25, 1.52, G.ALLEY_Z), 660, 600, 1120)
def s5_bg():
    cam = s5_cam()
    R = G.Bedroom(); R.obj = [o for o in R.obj if o["id"] not in ("lamp", "lampshade")]     # the lamp would sit behind his head here
    return R.render(cam, "morning", n_lit=1, scale=1)["img"]
def s5_win():
    cam = s5_cam(); x0, x1, y0, y1 = G.NWIN
    q = [cam.pt((x0 + .05, y1 - .05, G.ALLEY_Z)), cam.pt((x1 - .05, y1 - .05, G.ALLEY_Z)), cam.pt((x1 - .05, y0 + .05, G.ALLEY_Z)), cam.pt((x0 + .05, y0 + .05, G.ALLEY_Z))]
    return rast(poly(q)).full()
def clip_plane(p, m):
    p.rgb *= m[..., None]; p.a *= m; return p
def s5_L():
    return dict(core=[(1000, 330, 300, (1, .86, .6), .55)], glow=[(1060, 300, 900, (1, .78, .48), .35, 1.6)],
                rays=None, haze=[(300, 1000, (1, .88, .7), .16)], motes=dict(box=(300, 200, 1040, 1000), n=40, seed=5, col="#fff0c8", k=.45),
                bloom=(.8, .35, (1, .86, .62)), vig=.2, sat=1.0)
NB_L, NB_RD = (-.3, -.5, .7), (1, -.4, 0)
def s5_neighbour(stt):
    """the neighbour chest-up in his window, three-quarter front: brushing (2 drawings) or frozen staring at the hero"""
    p = Plane(); p.ink_k = 1.25
    hx, hy, r = 640, 560, 112
    frozen = stt in ("frozen", "flat")
    # the room behind him (dim), then him
    bp_, _ = bean(p, hx, hy + r * 1.05, r * 1.45, r * 3.2, -18, "#b8c4d8", NB_L, rim_dir=NB_RD)
    form(p, bp_, "#b8c4d8", light=NB_L, shade="#5a6480", core=.08, grad=.7, rim=RIM, rim_dir=NB_RD, rim_px=8, ink=9, R=r)
    spec = G.HSPEC(eyes="open", lid=0 if frozen else .3, brows="raised" if frozen else "calm", mouth="o", look=(-.7, .45) if frozen else (.2, 0))
    G.head(p, hx, hy, r, -18, 0, light=NB_L, rim=RIM, rim_dir=NB_RD, ink=9, spec=spec, face=False)
    G.paint_hair(p, hx, hy, r, -18, 0, "#6a4a32", G._hair_fn, NB_L, rim=RIM, rim_dir=NB_RD, ink=8, vol=1.06, locks=5, seed=8, shade="#3a2618")
    G.short_beard(p, hx, hy, r, -18, 0, "#6a4a32", NB_L, rim=RIM, rim_dir=NB_RD, ink=7, top=-30, moustache=False, seed=2)
    G.draw_face(p, hx, hy, r, -18, 0, spec, 9)
    # the towel on his shoulder
    form(p, spline([(hx + 40, hy + r * 1.1), (hx + 150, hy + r * 1.05), (hx + 170, hy + r * 2.6), (hx + 110, hy + r * 2.7), (hx + 70, hy + r * 1.5)], t=.7),
         "#f4f0e8", light=NB_L, shade="#9aa0b0", core=.08, rim=RIM, rim_dir=NB_RD, rim_px=6, ink=8, R=40)
    # foam at the lips and the toothbrush in the mouth (the hand moves it while brushing)
    mx, my = hx - r * .2, hy + r * .5
    brush_dx = {"brush1": -10, "brush2": 10}.get(stt, 0)
    hand = (mx - 70 + brush_dx, my + 70)
    G.arm(p, (hx - r * 1.1, hy + r * 1.5), hand, "#b8c4d8", NB_L, r * .28, rim_dir=NB_RD, ink=8, bend=.3)
    p.stroke([(hand[0] + 10, hand[1] - 10), (mx + 4, my)], 9, 9, "#e8483a", taper=(0, 0))
    p.stroke([(mx - 6, my - 6), (mx + 6, my + 2)], 12, 10, "#f4f4f4", taper=(0, 0))
    for (dx, dy, rr) in ((-8, 10, 10), (8, 14, 9), (0, 20, 8)):
        p.flat(ellipse(mx + dx, my + dy, rr, rr * .8), "#ffffff"); p.ink(ellipse(mx + dx, my + dy, rr, rr * .8), 3, INK_W, alpha=.6)
    if frozen:   # a foam drip running down while he stares
        p.stroke([(mx + 2, my + 22), (mx + 4, my + 52)], 7, 4, "#ffffff", taper=(0, .4))
    return [clip_plane(p, s5_win())]
def s5_curtain(stt):
    """his curtain: bunched at the right of his window; the same drawing slides left to close"""
    p = Plane(); p.ink_k = 1.25
    x0, y0, y1 = 800, 360, 800
    shp = spline([(x0, y0), (x0 + 130, y0), (x0 + 120, y1), (x0 - 20, y1)], t=.2)
    m = form(p, shp, "#c86a5a", light=NB_L, shade="#6a2a2a", core=.05, grad=.7, rim=RIM, rim_dir=NB_RD, rim_px=6, ink=8, R=60)
    mm = m.full()
    for k in range(5):
        x = x0 + 8 + k * 24
        p.stroke([(x, y0 + 10), (x - 6, (y0 + y1) / 2), (x - 2, y1 - 6)], 7, 5, "#7a3434", alpha=.7, clip=mm, taper=(.1, .1))
    return [clip_plane(p, s5_win())]
def s5_curtain_full(stt):
    """the drawn curtain: a flat sheet across the whole window (moves in from the right)"""
    p = Plane(); p.ink_k = 1.25
    x0, x1, y0, y1 = 380 + stt, 940 + stt, 340, 820
    m = form(p, poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), "#c86a5a", light=NB_L, shade="#6a2a2a", core=.05, grad=.6, rim=RIM, rim_dir=NB_RD, rim_px=6, ink=8, R=200)
    mm = m.full()
    for k in range(12):
        x = x0 + 20 + k * 48
        p.stroke([(x, y0 + 10), (x - 8, (y0 + y1) / 2), (x - 3, y1 - 6)], 9, 6, "#8a3c3c", alpha=.6, clip=mm, taper=(.1, .1))
    return [clip_plane(p, s5_win())]
def s5_curtain_full_clip(stt):
    return [clip_plane(s5_curtain_full(stt)[0], s5_win())]
HX5, HY5, HR5 = 260, 1120, 220
def s5_hero(stt):
    p = Plane(); p.ink_k = 1.35
    G.hero(p, HX5, HY5, HR5, 128, -4, G.HSPEC(mouth=stt), MORN_L, (1, -.5, 0), ink=14, bottom=4.0)
    return [p]
S5 = Shot(5, s5_bg, dict(neighbour=s5_neighbour, curtain=s5_curtain, curtainfull=s5_curtain_full, hero=s5_hero), s5_L,
          dict(neighbour="brush1", curtain=0, hero="closed"), median=42)

def shot5(c, f, st):
    nb = sched(st, f, "neighbour", "brushing", [(471, "frozen_stare"), (490, "curtain_draw")])
    if nb == "brushing": ns = "brush1" if (f // 6) % 2 == 0 else "brush2"
    else: ns = "frozen"
    items = []
    if nb != "curtain_draw" or f < 490 + 20:
        items.append(("neighbour", ns))
    items.append(("curtain", 0))
    if nb == "curtain_draw":
        t = ease(min(20, (f - 490) // 2 * 2) / 20)      # on twos: 10 drawings, each clipped to his window
        items.append(("curtainfull", int(round((1 - t) * 540))))
    # his head bobs with his talking (the jaw corner), a slow breath
    items.append(("hero", "closed", dict(dy=breath(f, 3, 90) + (2 if talk_mouth(f) != "closed" else 0))))
    frame(c, st, S5, items)

# ---------------------------------------------------------------- the drawer heap (6-8): cables, socks, receipts, a torch, a charger
HEAP_COLS = ["#c8463a", "#4a6a8a", "#e8b23a", "#8a8a90", "#6a4a72", "#3e5a4a", "#e8e4dc", "#b86a6a"]
def heap(p, x0, y0, x1, y1, L, rd, seed=1, scale=1.0, ink=8, n=26, keys=False):
    """a heap of drawer junk filling the box (x0..x1, y0..y1), back to front so nearer items overlap; scale = item size"""
    r_ = np.random.default_rng(seed)
    items = sorted([(r_.uniform(x0, x1), r_.uniform(y0, y1), r_.integers(0, 5), r_.integers(0, 8), r_.uniform(-40, 40)) for _ in range(n)], key=lambda q: q[1])
    for (x, y, kind, ci, ang) in items:
        k = scale * (.7 + .6 * (y - y0) / max(1, y1 - y0))
        col = HEAP_COLS[ci]
        a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
        R_ = lambda dx, dy: (x + (dx * ca - dy * sa) * k, y + (dx * sa + dy * ca) * k)
        if kind == 0:     # a balled sock with a stripe
            sh = spline([R_(-60, -10), R_(-20, -38), R_(50, -30), R_(64, 8), R_(20, 34), R_(-50, 26)], t=.8)
            m = form(p, sh, col, light=L, shade=mix(col, "#14101c", .55), core=.08, rim=RIM, rim_dir=rd, rim_px=6, ink=ink, R=40 * k)
            p.stroke([R_(-30, -30), R_(-24, 30)], 12 * k, 12 * k, "#f4f0e8", alpha=.8, clip=m.full(), taper=(0, 0))
        elif kind == 1:   # a cable loop with a plug
            pts = [R_(-90 + 30 * t_, 40 * math.sin(t_ * 1.7 + ang)) for t_ in np.linspace(0, 6, 14)]
            p.stroke(pts, 15 * k, 15 * k, INK_W, taper=(0, 0)); p.stroke(pts, 9 * k, 9 * k, col if ci % 2 else "#2a2a30", taper=(0, 0))
            pl_ = poly([R_(90, -12), R_(122, -12), R_(122, 12), R_(90, 12)])
            form(p, pl_, "#e8e4dc", light=L, shade="#8a8680", core=.1, ink=ink * .7, R=10 * k)
        elif kind == 2:   # a receipt, curled
            sh = poly([R_(-36, -50), R_(34, -46), R_(40, 50), R_(-30, 54)])
            p.flat(sh, "#f6f2e8"); mm = rast(sh).full()
            for j in range(4): p.stroke([R_(-24, -30 + j * 18), R_(24, -28 + j * 18)], 3 * k, 3 * k, "#8a8a9a", alpha=.6, clip=mm, taper=(0, 0))
            p.ink(sh, ink * .6, INK_W)
        elif kind == 3:   # the torch
            body = poly([R_(-70, -16), R_(40, -16), R_(40, 16), R_(-70, 16)])
            form(p, body, "#3a3a44", light=L, shade="#101014", core=.1, spec=(.6, 14), rim=RIM, rim_dir=rd, rim_px=4, ink=ink, R=14 * k)
            head_ = poly([R_(40, -24), R_(76, -28), R_(76, 28), R_(40, 24)])
            form(p, head_, "#c8c4bc", light=L, shade="#5a5854", core=.1, spec=(.7, 10), ink=ink, R=20 * k)
        else:             # a balled T-shirt
            sh = spline([R_(-80, -20), R_(-30, -50), R_(60, -44), R_(84, 10), R_(30, 46), R_(-70, 34)], t=.8)
            m = form(p, sh, col, light=L, shade=mix(col, "#14101c", .55), core=.06, grad=.8, rim=RIM, rim_dir=rd, rim_px=6, ink=ink, R=50 * k)
            p.stroke([R_(-50, 0), R_(0, 12), R_(50, -4)], 6 * k, 3 * k, mix(col, "#0a0610", .55), alpha=.6, clip=m.full(), taper=(.3, .3))

def key_bubble(p, cx, cy, w, tail):
    """a speech bubble holding only a KEY icon (no words); tail points to (x, y)"""
    h = w * .72
    shp = D.path_union(ellipse(cx, cy, w / 2, h / 2), poly([(cx - w * .12, cy + h * .3), (cx + w * .04, cy + h * .36), tail]))
    p.flat(shp, "#fbf6ee"); p.ink(shp, 9, INK_W)
    # the key: a ring bow, a shaft and two teeth, gold
    kx, ky, ks = cx - w * .16, cy, w * .14
    bow = D.path_union(ellipse(kx, ky, ks, ks))
    form(p, bow, "#e8b23a", light=(-.4, -.6, .7), shade="#8a5a1a", core=.1, spec=(.6, 10), ink=6, R=ks)
    p.flat(ellipse(kx, ky, ks * .45, ks * .45), "#fbf6ee"); p.ink(ellipse(kx, ky, ks * .45, ks * .45), 5, INK_W)
    shaft = poly([(kx + ks * .9, ky - ks * .22), (kx + ks * 3.4, ky - ks * .22), (kx + ks * 3.4, ky + ks * .22), (kx + ks * .9, ky + ks * .22)])
    t1 = poly([(kx + ks * 2.6, ky + ks * .2), (kx + ks * 2.95, ky + ks * .2), (kx + ks * 2.95, ky + ks * .8), (kx + ks * 2.6, ky + ks * .8)])
    t2 = poly([(kx + ks * 3.05, ky + ks * .2), (kx + ks * 3.4, ky + ks * .2), (kx + ks * 3.4, ky + ks * .6), (kx + ks * 3.05, ky + ks * .6)])
    kk = D.path_union(shaft, t1, t2)
    form(p, kk, "#e8b23a", light=(-.4, -.6, .7), shade="#8a5a1a", core=.1, spec=(.6, 10), ink=6, R=ks * .4)

TAG = "Lupyan & Swingley, 2012"
def tag_p(f, f_in):
    """slide-in progress of the source tag (10 f eased) from f_in"""
    return ease((f - f_in + 1) / 10.0) if f >= f_in else 0.0

# ====================================================================== SHOT 6: kneeling at the heaped drawer, says it out loud (f 510-621)
def s6_cam(): return aim((4.05, 2.0, 3.0), (3.0, .4, 2.95), 520, 760, 820)
def s6_bg():
    cam = s6_cam()
    return room().render(cam, "morning", n_lit=1, scale=1)["img"]
def s6_L():
    return dict(core=[(1000, 150, 300, (1, .88, .62), .5)], glow=[(1080, 80, 1000, (1, .8, .5), .3, 1.6)],
                haze=[(700, 1300, (1, .88, .7), .12)], motes=dict(box=(300, 100, 1060, 900), n=35, seed=6, col="#fff0c8", k=.45),
                bloom=(.8, .35, (1, .86, .62)), vig=.2, sat=1.0)
HX6, HY6, HR6 = 520, 740, 210
def s6_hero(stt):
    mouth, eyes = stt
    p = Plane(); p.ink_k = 1.32
    G.hero(p, HX6, HY6, HR6, -18, 34, G.HSPEC(eyes=eyes, mouth=mouth, look=(0, .8), brows="raised"), MORN_L, (1, -.8, 0), ink=13, bottom=4.0,
           arms=[dict(sh="right", hand=(790, 860), bend=-.3, hr=HR6 * .3, before_head=False)])
    return [p]
def s6_drawer(stt):
    """the open drawer from above in the near foreground, its heap spilling over the front"""
    p = Plane(); p.ink_k = 1.3
    # the chest's top and the drawer box (inside dark), the front board nearest the lens
    box_out = poly([(40, 1000), (1040, 1000), (1080, 1640), (0, 1640)])
    form(p, box_out, "#c8a070", light=MORN_L, shade="#7a5634", core=.0, grad=.5, ink=12, R=200)
    inner = poly([(90, 1030), (990, 1030), (1010, 1560), (70, 1560)])
    p.grad(inner, [(0, "#3a2418"), (1, "#1a100a")], (0, 1030), (0, 1560)); p.ink(inner, 8, INK_W)
    front = poly([(-20, 1560), (1100, 1560), (1100, 1920), (-20, 1920)])
    form(p, front, "#d4ac7c", light=MORN_L, shade="#8a6040", core=.0, grad=.5, ink=12, R=300)
    form(p, spline([(440, 1700), (640, 1700), (640, 1740), (440, 1740)], t=.3), "#5a4a3a", light=MORN_L, shade="#2a1a12", core=.1, spec=(.5, 10), ink=8, R=20)
    heap(p, 100, 1040, 980, 1560, MORN_L, (1, -.8, 0), seed=3, scale=1.25, n=34)
    # spilling over the front edge: a sock and a cable hanging down
    p.stroke([(300, 1560), (290, 1640), (310, 1720)], 16, 16, INK_W, taper=(0, 0)); p.stroke([(300, 1560), (290, 1640), (310, 1720)], 9, 9, "#2a2a30", taper=(0, 0))
    form(p, spline([(720, 1540), (800, 1550), (810, 1690), (760, 1720), (730, 1640)], t=.7), "#c8463a", light=MORN_L, shade="#6a1a1a", core=.08, rim=RIM, rim_dir=(1, -.8, 0), rim_px=6, ink=9, R=40)
    return [p]
def s6_bubble(stt):
    p = Plane(); p.ink_k = 1.2
    key_bubble(p, 760, 400, 300, (650, 600))
    return [p]
S6 = Shot(6, s6_bg, dict(hero=s6_hero, drawer=s6_drawer, bubble=s6_bubble), s6_L, dict(hero=("talk", "open"), drawer=0), median=42)

def shot6(c, f, st):
    mouth = talk_mouth(f); eyes = "closed" if blink_at(f, 510, first=70) else "open"
    br = breath(f, 3, 90)
    nod = 4 * math.sin((f - 510) / 9.0) if mouth != "closed" else 0     # the conducting head nods with the words
    items = [("hero", (mouth, eyes), dict(dy=br + nod)), ("drawer", 0)]
    if f >= 565:
        t = ease_out_back((f - 565 + 1) / 10.0, 1.6)
        items.append(("bubble", 0, dict(scale=max(.02, t), about=(650, 600), alpha=min(1, (f - 565 + 1) / 3))))
    frame(c, st, S6, items)
    G.source_tag(c, TAG, tag_p(f, 538))

def pigeon(p, x, y, s, L, rd, ink=7, bob=0, face=-1):
    """a city pigeon in profile on a ledge, facing screen left (face=-1) or right (1); bob lowers the head"""
    F = lambda dx, dy: (x + face * dx * s, y + dy * s)
    body = spline([F(-30, -10), F(10, -38), F(60, -20), F(95, 0), F(60, 22), F(0, 24), F(-30, 10)], t=.8)
    form(p, body, "#9aa0b0", light=L, shade="#4a5064", core=.08, grad=.8, rim=RIM, rim_dir=rd, rim_px=5, ink=ink, R=30 * s)
    wing = spline([F(10, -20), F(60, -14), F(98, 4), F(50, 8)], t=.7)
    form(p, wing, "#b8bcc8", light=L, shade="#6a7084", core=.1, ink=ink * .7, R=18 * s)
    for k in range(2): p.stroke([F(40 + k * 14, -8), F(52 + k * 14, 6)], 5 * s, 4 * s, "#3a3e4a", alpha=.8, taper=(0, 0))
    hy = -46 + bob
    neck = spline([F(-28, -4), F(-34, hy + 18), F(-20, hy + 8), F(-6, -22)], t=.7)
    m = form(p, neck, "#7a8094", light=L, shade="#3a4050", core=.1, ink=ink, R=14 * s)
    p.flat(ellipse(*F(-22, hy + 26), 10 * s, 12 * s), "#5aa08a", alpha=.7, clip=m.full())
    hd = ellipse(*F(-30, hy), 17 * s, 15 * s)
    form(p, hd, "#8a90a4", light=L, shade="#4a5064", core=.1, rim=RIM, rim_dir=rd, rim_px=4, ink=ink, R=15 * s)
    p.flat(poly([F(-44, hy - 2), F(-60, hy + 3), F(-44, hy + 6)]), "#3a3236"); p.flat(ellipse(*F(-46, hy - 3), 4 * s, 3 * s), "#f0f0f0")
    p.flat(ellipse(*F(-34, hy - 4), 4.5 * s, 4.5 * s), "#e8782a"); p.flat(ellipse(*F(-34, hy - 4), 2 * s, 2 * s), "#101010")
    for dx in (14, 34): p.stroke([F(dx, 22), F(dx + 2, 36)], 5 * s, 4 * s, "#d86a6a", taper=(0, 0))

# ====================================================================== SHOT 7: arm in the heap, the cat chatters at a pigeon (f 622-708)
def s7_cam(): return aim((3.55, 1.0, 2.55), (2.35, 1.55, G.RZ), 760, 520, 900)
def s7_bg():
    cam = s7_cam()
    img = room().render(cam, "morning", n_lit=1, scale=1)["img"]
    return cv2.GaussianBlur(img, (0, 0), 2.0)
def s7_L():
    return dict(core=[(900, 300, 220, (1, .88, .62), .3)], glow=[(900, 300, 900, (1, .8, .5), .22, 1.8), (60, 900, 600, (.5, .62, .9), .12)],
                haze=[(300, 1100, (1, .88, .7), .12)], motes=dict(box=(400, 250, 1060, 900), n=35, seed=7, col="#fff0c8", k=.45),
                bloom=(.8, .35, (1, .86, .62)), vig=.2, sat=1.0)
def s7_sill_y():
    cam = s7_cam(); return cam.pt((2.35, G.WIN[2] - .02, G.RZ - .12))
def s7_cat(stt):
    p = Plane(); p.ink_k = 1.25
    sx, sy = s7_sill_y()
    cam = G.cat_cam(-88, 4, sx - 80, sy - 112 * 2.0, 112, anchor=(0, 2.0, 0))
    G.Cat("chatter", head_pitch=-16, mouth="open" if stt == 1 else "closed", ears="forward", eyes="wide", pupils="huge").paint(p, cam, L=MORN_L, rd=(1, -.4, 0), ink=9)
    return [p]
def s7_pigeon(stt):
    p = Plane(); p.ink_k = 1.2
    sx, sy = s7_sill_y()
    pigeon(p, sx + 190, sy - 70, .95, MORN_L, (1, -.4, 0), bob=8 if stt else 0, face=-1)
    p.rgb = p.rgb * .9 + p.a[..., None] * np.array([.03, .05, .08], np.float32)      # seen through the glass
    p.stroke([(sx + 120, sy - 160), (sx + 250, sy - 40)], 10, 10, "#ffffff", alpha=.25)
    return [p]
HX7, HY7, HR7 = 380, 720, 205
def s7_hero(stt):
    eyes, deep = stt
    p = Plane(); p.ink_k = 1.32
    spec = G.HSPEC(eyes="squint", mouth="flat", brows="angry", look=(.4, .6)) if eyes == "squint" else (
        G.HSPEC(eyes="closed", mouth="flat") if eyes == "closed" else G.HSPEC(eyes="open", lid=.3, mouth="flat", look=(.5, .6), brows="calm"))
    G.hero(p, HX7, HY7, HR7, 28, 8, spec, (.3, -.5, .7), MORN_RD, ink=13, bottom=4.2,
           arms=[dict(sh="near", hand=(560, 1040 + deep), bend=.15, hr=HR7 * .3, before_head=False)])
    # the tongue at the mouth corner
    mx, my, _ = G.on_ball(HX7, HY7, HR7, 14, -34, 28, 8)
    p.flat(ellipse(mx + 22, my + 6, 12, 9), "#e87a8a"); p.ink(ellipse(mx + 22, my + 6, 12, 9), 4, INK_W)
    return [p]
def s7_heap(stt):
    p = Plane(); p.ink_k = 1.3
    heap(p, -40, 990, 1120, 1300, (.3, -.5, .7), MORN_RD, seed=11, scale=1.25, n=30)
    p2 = Plane(); p2.ink_k = 1.3
    heap(p2, -60, 1320, 1140, 1900, (.3, -.5, .7), MORN_RD, seed=12, scale=1.9, n=24)
    p2.rgb *= .85     # the near items are a little in shadow (the light is behind)
    return [p, p2]
S7 = Shot(7, s7_bg, dict(cat=s7_cat, pigeon=s7_pigeon, hero=s7_hero, heap=s7_heap), s7_L, dict(cat=0, pigeon=0, hero=("open", 0), heap=0), median=42)

def shot7(c, f, st):
    hs = sched(st, f, "hero", "arm_in_heap", [(671, "arm_in_heap_squint")])
    sq = hs.endswith("squint")
    eyes = "squint" if sq else ("closed" if blink_at(f, 622, first=20) else "open")
    deep = 30 if sq else 0
    items = [("cat", (f // 5) % 2), ("pigeon", (f // 14) % 2), ("hero", (eyes, deep), dict(dy=breath(f, 3, 90) + settle(f - 671, 6, 6))), ("heap", 0)]
    frame(c, st, S7, items)
    G.source_tag(c, TAG, 1.0)

def key_ring(p, x, y, s, swing, L, rd, ink=6):
    """a ring with three keys hanging from (x, y); swing in degrees (the 3 swing drawings: -14, 0, 14)"""
    ring = ellipse(x, y + 26 * s, 26 * s, 26 * s)
    p.stroke(D.sample_spline(ring, 40) if hasattr(D, "sample_spline") and False else [(x + 26 * s * math.cos(t), y + 26 * s + 26 * s * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40)],
             9 * s, 9 * s, INK_W, taper=(0, 0))
    p.stroke([(x + 26 * s * math.cos(t), y + 26 * s + 26 * s * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40)], 5 * s, 5 * s, "#d8d4cc", taper=(0, 0))
    for k, (off, col, ln) in enumerate(((-22, "#e8b23a", 120), (0, "#c8c4bc", 140), (22, "#b87a3a", 110))):
        a = math.radians(swing + off * .9)
        top = (x + math.sin(math.radians(off * 2)) * 22 * s, y + 50 * s)
        d = (math.sin(a), math.cos(a)); n = (-d[1], d[0])
        P = lambda u, v: (top[0] + d[0] * u * s + n[0] * v * s, top[1] + d[1] * u * s + n[1] * v * s)
        bow = ellipse(*P(22, 0), 22 * s, 22 * s)
        shaft = poly([P(38, -7), P(ln, -7), P(ln, 7), P(38, 7)])
        teeth = poly([P(ln - 34, 6), P(ln - 22, 6), P(ln - 22, 20), P(ln - 34, 20)])
        teeth2 = poly([P(ln - 16, 6), P(ln, 6), P(ln, 16), P(ln - 16, 16)])
        kk = D.path_union(bow, shaft, teeth, teeth2)
        form(p, kk, col, light=L, shade=mix(col, "#2a1a08", .55), core=.1, spec=(.7, 12), rim=RIM, rim_dir=rd, rim_px=4, ink=ink, R=12 * s)
        p.flat(ellipse(*P(22, 0), 8 * s, 8 * s), "#3a2a20"); p.ink(ellipse(*P(22, 0), 8 * s, 8 * s), ink * .6, INK_W)

# ====================================================================== SHOT 8: the ball hand bursts up with the keys, smug (f 709-796)
def s8_cam(): return aim((3.35, .25, 2.8), (2.35, 2.1, G.RZ), 640, 420, 760)
def s8_bg():
    cam = s8_cam()
    img = room().render(cam, "morning", n_lit=1, scale=1)["img"]
    return cv2.GaussianBlur(img, (0, 0), 3.0)
def s8_L():
    return dict(core=[(640, 420, 330, (1, .9, .66), .5)], glow=[(640, 400, 1000, (1, .8, .5), .3, 1.6)],
                haze=[(500, 1200, (1, .88, .7), .12)], motes=dict(box=(200, 150, 1060, 900), n=35, seed=8, col="#fff0c8", k=.45),
                bloom=(.8, .35, (1, .86, .62)), vig=.22, sat=1.0)
HX8, HY8, HR8 = 650, 900, 225
LOW_L, LOW_RD = (-.2, .35, .8), (.2, -1, 0)
def s8_hero(stt):
    up, eyes = stt
    p = Plane(); p.ink_k = 1.32
    if up:
        spec = G.HSPEC(eyes=eyes, mouth="smirk", lid=.42, brows="smug", look=(-.3, -.5))
        arms = [dict(sh="far", hand=(400, 560), bend=-.12, hr=118, w=HR8 * .62, before_head=False)]
    else:
        spec = G.HSPEC(eyes=eyes, mouth="flat", lid=.25, brows="calm", look=(0, .9))
        arms = [dict(sh="far", hand=(420, 1300), bend=.1, hr=HR8 * .3, before_head=True)]
    G.hero(p, HX8, HY8, HR8, 18, -30, spec, LOW_L, LOW_RD, ink=13, bottom=4.0, arms=arms)
    return [p]
def s8_keys(stt):
    p = Plane(); p.ink_k = 1.25
    key_ring(p, 405, 650, 1.9, stt, MORN_L, LOW_RD)
    return [p]
def s8_heap(stt):
    p = Plane(); p.ink_k = 1.3
    heap(p, -60, 1180, 1140, 1900, MORN_L, LOW_RD, seed=23, scale=2.1, n=22)
    p.rgb *= .88
    return [p]
S8 = Shot(8, s8_bg, dict(hero=s8_hero, keys=s8_keys, heap=s8_heap), s8_L, dict(hero=(True, "open"), keys=0, heap=0), median=42)

def shot8(c, f, st):
    hs = sched(st, f, "hero", "reach_heap_low", [(746, "keys_up_smug")])
    up = hs == "keys_up_smug"
    eyes = "closed" if blink_at(f, 709, first=24 if not up else 70) else "open"
    br = breath(f, 3, 90)
    items = [("hero", (up, eyes), dict(dy=br))]
    if up:
        t = f - 746
        ov = -24 * (1 - ease(t / 4)) if t < 4 else settle(t - 4, 8, 6)     # the burst: overshoot up then settle
        sw = (14, -10, 6, -3, 0)[min(4, max(0, t // 4))] if t < 20 else int(round(4 * math.sin(t / 7.0) / 4)) * 4
        sw = min((-14, 0, 14), key=lambda v: abs(v - sw))
        items = [("hero", (up, eyes), dict(dy=br + ov * .3)), ("keys", sw, dict(dy=ov))]
    items.append(("heap", 0))
    frame(c, st, S8, items)
    G.source_tag(c, TAG, 1.0)

# ====================================================================== SHOT 9: the stereo double (f 797-973)
def s9_cam(): return aim((2.95, 1.25, 2.15), (.08, 1.9, 2.15), 540, 300, 850)
def s9_bg():
    cam = s9_cam()
    return room().render(cam, "morning", n_lit=1, scale=1)["img"]
def s9_L():
    return dict(core=[(-40, 300, 360, (1, .86, .6), .45)], glow=[(-80, 400, 1000, (1, .78, .48), .28, 1.6), (1120, 400, 800, (1, .78, .48), .18, 1.6)],
                haze=[(150, 900, (1, .85, .6), .12)], motes=dict(box=(0, 150, 1080, 900), n=40, seed=9, col="#fff0c8", k=.45),
                bloom=(.8, .35, (1, .86, .62)), vig=.18, sat=1.0)
HX9, HY9, HR9 = 760, 640, 190
S9_L, S9_RD = (-.35, -.55, .65), (.4, -1, 0)
def s9_heroA(stt):
    pose, mouth, eyes = stt
    p = Plane(); p.ink_k = 1.32
    if pose == "point":
        spec = G.HSPEC(eyes=eyes, mouth="open", brows="raised", look=(-.7, 0))
        arms = [dict(sh="near", hand=(578, 770), bend=-.05, hr=HR9 * .3, before_head=False)]
    else:
        spec = G.HSPEC(eyes=eyes, mouth=mouth, brows="calm", look=(-.3, 0))
        arms = []
    G.hero(p, HX9, HY9, HR9, -34, -6, spec, S9_L, S9_RD, ink=13, bottom=8.5, arms=arms)
    return [p]
def flip_plane(p):
    q = Plane(); q.rgb = np.ascontiguousarray(p.rgb[:, ::-1]); q.a = np.ascontiguousarray(p.a[:, ::-1]); q.ink_k = p.ink_k; return q
def s9_heroB(stt):
    return [flip_plane(q) for q in s9_heroA(stt)]
def s9_cat(stt):
    p = Plane(); p.ink_k = 1.25
    cam = G.cat_cam(4, 4, 540, 1060, 84, anchor=(0, 2.0, 0))
    hy = {"left": 38, "front": 0, "right": -38}[stt]
    G.Cat("sit", head_yaw=hy, eyes="open", look=(.5 if stt == "left" else (-.5 if stt == "right" else 0), 0), pupils="round").paint(p, cam, L=S9_L, rd=S9_RD, ink=9)
    sh = Plane(); g0 = cam.pt((0, 0, .3)); sh.flat(ellipse(g0[0], g0[1] + 4, 130, 18), (.3, .18, .1), alpha=.5, blur=10)
    return [sh, p]
def s9_bed(stt):
    """the bed's foot board in front of them, low: the cat sits on it"""
    p = Plane(); p.ink_k = 1.3
    top = poly([(-20, 1220), (1100, 1220), (1100, 1262), (-20, 1262)])
    form(p, top, "#e0b860", light=S9_L, shade="#9a6a3a", core=.0, grad=.6, rim=RIM, rim_dir=S9_RD, rim_px=8, ink=0, R=40)
    # the floor under the bed's foot (dark, near), then the duvet hanging over the foot board with its stripes and folds
    fl = poly([(-20, 1262), (1100, 1262), (1100, 1920), (-20, 1920)])
    p.grad(fl, [(0, "#7a5236"), (1, "#3c2618")], (0, 1262), (0, 1920))     # dark but never crushed to black
    for k in range(6): p.stroke([(-20, 1600 + k * 70), (1100, 1580 + k * 72)], 4, 4, "#1a0e08", alpha=.6, taper=(0, 0))
    drape = spline([(-20, 1250), (1100, 1250), (1100, 1520), (900, 1560), (700, 1520), (480, 1570), (250, 1525), (-20, 1560)], t=.5)
    m = form(p, drape, "#e0b860", light=S9_L, shade="#9a6a3a", core=.05, grad=.8, rim=RIM, rim_dir=S9_RD, rim_px=8, ink=12, R=180)
    mm = m.full()
    for k in range(9): p.stroke([(-20 + k * 130, 1255), (-10 + k * 130, 1400), (0 + k * 130, 1560)], 30, 26, "#c8903a", alpha=.55, clip=mm, taper=(0, 0))
    for x in (230, 470, 700, 900): p.stroke([(x, 1300), (x + 15, 1430), (x, 1540)], 8, 3, "#8a5a2a", alpha=.6, clip=mm, taper=(.3, .3))
    # two slippers on the floor
    for (x, y, col) in ((260, 1760, "#4a6a8a"), (560, 1800, "#4a6a8a")):
        form(p, spline([(x - 110, y), (x - 40, y - 50), (x + 110, y - 40), (x + 130, y + 20), (x - 90, y + 40)], t=.7), col, light=S9_L, shade="#1a2a40", core=.08, rim=RIM, rim_dir=S9_RD, rim_px=6, ink=10, R=50)
        p.flat(ellipse(x + 20, y - 14, 60, 18), "#1a2232", alpha=.8)
    return [p]
S9 = Shot(9, s9_bg, dict(heroA=s9_heroA, heroB=s9_heroB, cat=s9_cat, bed=s9_bed, bulbs=bulb_layers(s9_cam())), s9_L,
          dict(bulbs=1, heroA=("idle", "smile", "open"), bed=0, cat="front"), median=42)

def shot9(c, f, st):
    # idle life: a slow push-in over the whole shot (the beats camera holds still here; 66% of frames were frozen)
    st = dict(st); cam = dict(st.get("camera") or {})
    cam["scale"] = float(cam.get("scale", 1.0)) * (1.0 + .035 * ease((f - 797) / 176.0)); cam.setdefault("cx", 540); cam.setdefault("cy", 760)
    st["camera"] = cam
    pa = sched(st, f, "hero", "easy_pocket_34", [(912, "point_mirror")])
    pb = sched(st, f, "hero_b", "offscreen_left", [(869, "mirror_idle"), (912, "point_mirror")])
    ct = sched(st, f, "cat", "sit_bed_front34", [(912, "tennis_heads")])
    point = pa == "point_mirror"
    eyesA = "closed" if blink_at(f, 797, first=50) else "open"
    eyesB = "closed" if blink_at(f, 797, first=110) else "open"
    mouth = talk_mouth(f, shapes=("smile", "talk", "open", "talk"))
    mouth = "smile" if mouth == "closed" else mouth
    stA = ("point", "open", eyesA) if point else ("idle", mouth, eyesA)
    stB = ("point", "open", eyesB) if point else ("idle", "smile", eyesB)
    items = []
    if ct == "tennis_heads":
        k = (f - 912) // 20
        cs = "right" if k % 2 == 0 else "left"
        if (f - 912) % 20 < 3: cs = "front"         # the head passes through front on the way (the in-between)
    else:
        cs = "front"
    if pb != "offscreen_left":
        t = ease((f - 869 + 1) / 12.0) if pb == "mirror_idle" else 1.0
        items.append(("heroB", stB, dict(dx=-760 * (1 - t) + (settle(f - 912, -6, 8) if point else 0), dy=breath(f, 3, 90, .5))))
    items.insert(0, ("heroA", stA, dict(dx=settle(f - 912, 6, 8) if point else 0, dy=breath(f, 3, 90))))
    items.insert(0, ("bulbs", 1))
    items += [("bed", 0), ("cat", cs)]
    frame(c, st, S9, items)

# ====================================================================== SHOT 10: along the wire, bulb 2 glows through a sock (f 974-1033)
OVC_L, OVC_RD = (-.3, -.6, .6), (.6, -1, 0)
def s10_cam():
    yb = float(G.string_y(G.BULB_Z[1])) - .1
    return aim((.62, 1.45, 4.2), (.05, yb - .08, G.BULB_Z[1]), 560, 720, 1450)
def s10_bg():
    cam = s10_cam()
    return room().render(cam, "overcast", n_lit=0, scale=1)["img"]
def s10_L():
    return dict(core=[(1040, 160, 300, (.8, .88, 1.0), .35)], glow=[(1080, 100, 900, (.75, .85, 1.0), .25, 1.6)],
                haze=[(100, 1100, (.86, .9, .95), .12)], motes=dict(box=(100, 100, 1060, 1000), n=30, seed=10, col="#f0f4ff", k=.35),
                bloom=(.8, .35, (1, .86, .62)), vig=.2, sat=.95)
def s10_clothes(stt):
    """a T-shirt and a hoodie sleeve hanging off the wire further along (bulbs 3-4)"""
    p = Plane(); p.ink_k = 1.25
    cam = s10_cam()
    ax = np.array([cam.r[0], 0.0, cam.r[2]]); ax = ax / (np.linalg.norm(ax) + 1e-9)
    for (z, col, ln, wd) in ((1.85, "#6a4a72", .34, .2), (1.25, G.TEAL, .42, .09)):
        y = float(G.string_y(z)); x = .07
        P = lambda dy, dz: cam.pt(tuple(np.array([x, y + dy, z]) + ax * dz))
        if cam.depth((x, y, z)) < .05: continue
        sh = spline([P(.01, -wd), P(.01, wd), P(-ln * .6, wd * 1.05), P(-ln, wd * .8), P(-ln, -wd * .8), P(-ln * .6, -wd * 1.05)], t=.6)
        form(p, sh, col, light=OVC_L, shade=mix(col, "#14101c", .55), core=.06, grad=.8, rim=RIM, rim_dir=OVC_RD, rim_px=6, ink=8, R=cam.rad((x, y, z), wd))
    # a poster corner low on the wall (bottom left), at a grazing angle
    q = [cam.pt((.005, 1.05, 3.6)), cam.pt((.005, 1.05, 3.0)), cam.pt((.005, .5, 3.0)), cam.pt((.005, .5, 3.6))]
    if all(cam.depth(Q) > .05 for Q in [(.005, 1.05, 3.6), (.005, .5, 3.0)]):
        form(p, poly(q), "#2f6a8a", light=OVC_L, shade="#143040", core=.0, grad=.4, ink=8, R=200)
        mm = rast(poly(q)).full()
        for k in range(3):
            a_ = cam.pt((.004, .95 - k * .12, 3.55)); b_ = cam.pt((.004, .95 - k * .12, 3.1))
            p.stroke([a_, b_], 14, 8, "#e8b23a" if k == 0 else "#f4efe4", alpha=.85, clip=mm, taper=(0, 0))
    return [p]
CAT10 = (430, 1110, 150)      # the cat's peek anchor on screen and its size (px per cat unit)
def s10_pile(stt):
    """the clothes heap in the near corner the cat peeks out of: stt 'back' (behind the cat) or 'front' (over its body)"""
    p = Plane(); p.ink_k = 1.3
    r_ = np.random.default_rng(10 if stt == "back" else 11)
    blobs = []
    if stt == "back":
        for k in range(9): blobs.append((r_.uniform(80, 900), r_.uniform(1090, 1250), r_.uniform(150, 230), r_.uniform(70, 110)))
    else:
        for k in range(12): blobs.append((r_.uniform(-40, 1120), r_.uniform(1240, 1900), r_.uniform(190, 290), r_.uniform(95, 150)))
        blobs.append((CAT10[0] - 160, 1235, 200, 85)); blobs.append((CAT10[0] + 190, 1245, 210, 90))
    for (x, y, a, b) in sorted(blobs, key=lambda q: q[1]):
        col = MESS[r_.integers(0, len(MESS))]; ang = r_.uniform(-25, 25)
        sh = spline([(x + a * math.cos(t) * math.cos(math.radians(ang)) - b * math.sin(t) * math.sin(math.radians(ang)) * (1 + .12 * math.sin(3 * t)),
                      y + a * math.cos(t) * math.sin(math.radians(ang)) + b * math.sin(t) * math.cos(math.radians(ang)) * (1 + .12 * math.sin(3 * t)))
                     for t in np.linspace(0, 2 * math.pi, 9)[:-1]], t=.8)
        m = form(p, sh, col, light=OVC_L, shade=mix(col, "#14101c", .55), core=.08, grad=.8, rim=RIM, rim_dir=OVC_RD, rim_px=7, ink=10, R=b)
        p.stroke([(x - a * .5, y - b * .15), (x + a * .3, y + b * .05)], 5, 5, mix(col, "#14101c", .6), alpha=.6, clip=m.full(), taper=(.3, .3))
    if stt == "back":      # the contact shadow where the heap meets the floor and wall
        sh = Plane(); sh.flat(ellipse(540, 1200, 620, 110), (.15, .1, .12), alpha=.35, blur=30); return [sh, p]
    return [p]
def s10_cat(stt):
    """the cat peeking out of the heap, three-quarter front, looking up at the bulb: 'sleepy' | 'wow'"""
    p = Plane(); p.ink_k = 1.25
    cam = G.cat_cam(-28, -12, CAT10[0], CAT10[1], CAT10[2], anchor=(0, 2.6, 0))
    if stt == "sleepy":
        c_ = G.Cat("peek", head_yaw=-18, head_pitch=-14, eyes="half", lid=.3, look=(.3, -.5), pupils="slit")
    else:
        c_ = G.Cat("peek", head_yaw=-22, head_pitch=-26, eyes="wide", look=(.45, -.8), pupils="huge", ears="forward")
    c_.paint(p, cam, L=(.3, -.7, .6), rd=(.5, -1, 0), ink=11)
    return [p]
S10 = Shot(10, s10_bg, dict(bulbs=bulb_layers(s10_cam(), sock=True), clothes=s10_clothes, pile=s10_pile, cat=s10_cat), s10_L,
           dict(bulbs=2, clothes=0, pile="front", cat="wow"), median=42)

def shot10(c, f, st):
    lit = sched(st, f, "bulbs", "lit_1_sock_on_2", [(995, "lit_2_sock")])
    items = [("clothes", 0), ("bulbs", 1)]
    if lit == "lit_2_sock":
        k = 1.0 if f >= 997 else ease((f - 995 + 1) / 2)
        items.append(("bulbs", 2, dict(alpha=k)))
        if f - 995 < 8:      # the glow settles: a small overshoot of the lit picture over 8 f
            items.append(("bulbs", 2, dict(alpha=.35 * (1 - (f - 995) / 8))))
    # the cat in the heap: sleepy until the bulb, then a new drawing (wide eyes, huge pupils) 2 f later, popping up 40 px
    wow = f >= 997
    up = -40 * ease_out_back(min(1, (f - 997 + 1) / 10.0)) if wow else 0.0
    items += [("pile", "back"), ("cat", "wow" if wow else "sleepy", dict(dy=up + breath(f, 2, 100))), ("pile", "front")]
    frame(c, st, S10, items)

# ====================================================================== SHOT 11: top-down, the clean patch shaped like him (f 1034-1160)
TOP_L, TOP_RD = (.05, -.7, .6), (0, -1, 0)
def s11_cam(): return Cam((2.2, 2.55, 2.1), (2.2, 0, 2.11), up=(0, 0, 1), f=640)
def s11_bg():
    return room().render(s11_cam(), "overcast", n_lit=2, scale=1)["img"]
def s11_L():
    return dict(core=[(540, -60, 400, (.85, .9, 1.0), .3)], glow=[(540, -100, 1100, (.8, .88, 1.0), .25, 1.6)],
                haze=[(0, 900, (.88, .9, .95), .1)], motes=None, bloom=(.82, .3, (1, .9, .7)), vig=.24, sat=.95)
HX11, HY11, HR11 = 540, 560, 140
def s11_body_planes(eyes="open"):
    p = Plane(); p.ink_k = 1.32
    # legs in jeans, spread, with sneakers (drawn first, under the hoodie hem)
    for (hip, foot) in (((485, 1010), (330, 1180)), ((595, 1010), (750, 1180))):
        leg = D.taper_poly([hip, ((hip[0] + foot[0]) / 2, (hip[1] + foot[1]) / 2 + 6), foot], 62, 54, taper=(0, 0))
        form(p, leg, "#4a6a9a", light=TOP_L, shade="#1e2e4a", core=.08, grad=.7, rim=RIM, rim_dir=TOP_RD, rim_px=6, ink=12, R=30)
        sx, sy = foot[0] + (foot[0] - hip[0]) * .12, foot[1] + 30
        form(p, ellipse(sx, sy, 44, 34), "#e8e4dc", light=TOP_L, shade="#8a8690", core=.1, rim=RIM, rim_dir=TOP_RD, rim_px=5, ink=11, R=30)
        p.stroke([(sx - 30, sy + 10), (sx + 30, sy + 10)], 8, 8, "#c8463a", taper=(0, 0))
    G.hero(p, HX11, HY11, HR11, 0, 0, G.HSPEC(eyes=eyes, lid=.48, mouth="flat", brows="calm", look=(0, 0)), TOP_L, TOP_RD, ink=12, bottom=3.4,
           arms=[dict(sh="left", hand=(150, 640), bend=.1, hr=HR11 * .32), dict(sh="right", hand=(930, 640), bend=-.1, hr=HR11 * .32)])
    return p
def s11_hero(stt):
    return [s11_body_planes(stt)]
MESS = ["#a8553e", "#d8a23c", "#6a4a72", "#4a6a8a", "#8a8a90", "#c8b8a0", "#3e5a4a", "#b86a6a", "#e8e4dc"]
def s11_mess(stt):
    """the floor buried edge to edge, except a wide band of bare boards round his outline (his shape, ~85 px all round, so the
    clean patch reads at phone size: 15+ px at 240 px wide)"""
    cut = s11_body_planes().a
    cut = cv2.dilate((cut > .05).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (171, 171))).astype(np.float32)
    cut = cv2.GaussianBlur(cut, (0, 0), 1.2)
    p = Plane(); p.ink_k = 1.3
    r_ = np.random.default_rng(31)
    items = [(r_.uniform(-80, 1160), r_.uniform(-80, 2000), r_.integers(0, 6), r_.integers(0, len(MESS)), r_.uniform(0, 180)) for _ in range(150)]
    for (x, y, kind, ci, ang) in items:
        col = MESS[ci]; a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
        R_ = lambda dx, dy: (x + dx * ca - dy * sa, y + dx * sa + dy * ca)
        if kind <= 1:     # a flung garment
            sh = spline([R_(-120, -30), R_(-40, -70), R_(90, -60), R_(130, 10), R_(60, 60), R_(-30, 40), R_(-110, 50)], t=.8)
            m = form(p, sh, col, light=TOP_L, shade=mix(col, "#14101c", .5), core=.06, grad=.8, rim=RIM, rim_dir=TOP_RD, rim_px=6, ink=9, R=60)
            mm = m.full()
            p.stroke([R_(-90, 0), R_(-10, 18), R_(80, -6)], 8, 3, mix(col, "#0a0610", .5), alpha=.6, clip=mm, taper=(.3, .3))
            p.stroke([R_(90, -40), R_(170, -70), R_(220, -50)], 40, 34, col, taper=(0, .2)); p.stroke([R_(90, -40), R_(170, -70), R_(220, -50)], 50, 44, INK_W, alpha=.0)
        elif kind == 2:   # a book, closed
            sh = poly([R_(-60, -80), R_(60, -80), R_(60, 80), R_(-60, 80)])
            form(p, sh, col, light=TOP_L, shade=mix(col, "#14101c", .5), core=.0, grad=.4, ink=9, R=60)
            p.stroke([R_(-50, -80), R_(-50, 80)], 6, 6, mix(col, "#0a0610", .5), alpha=.7, taper=(0, 0))
            p.flat(poly([R_(-30, -40), R_(40, -40), R_(40, -10), R_(-30, -10)]), "#f4ead0", alpha=.9)
        elif kind == 3:   # a mug from above
            form(p, ellipse(x, y, 46, 46), "#e8e4dc" if ci % 2 else col, light=TOP_L, shade="#7a7680", core=.1, spec=(.5, 10), ink=9, R=40)
            p.flat(ellipse(x, y, 34, 34), "#4a2a1a"); p.ink(ellipse(x, y, 34, 34), 5, INK_W)
            p.stroke([R_(44, -12), R_(70, 0), R_(44, 12)], 12, 12, INK_W, taper=(0, 0))
        elif kind == 4:   # papers
            sh = poly([R_(-70, -95), R_(70, -95), R_(70, 95), R_(-70, 95)])
            p.flat(sh, "#f6f2e8"); mm = rast(sh).full()
            for j in range(7): p.stroke([R_(-55, -75 + j * 24), R_(50, -75 + j * 24)], 3, 3, "#6a7a9a", alpha=.6, clip=mm, taper=(0, 0))
            p.ink(sh, 6, INK_W)
        else:             # a sock
            sh = D.taper_poly([R_(-60, 0), R_(30, 6), R_(50, 40)], 34, 30, taper=(0, .2))
            form(p, sh, col, light=TOP_L, shade=mix(col, "#14101c", .5), core=.08, rim=RIM, rim_dir=TOP_RD, rim_px=5, ink=8, R=20)
    # the pizza box, open, one slice left
    pz = poly([(60, 1330), (330, 1290), (370, 1540), (100, 1580)])
    form(p, pz, "#c8a070", light=TOP_L, shade="#7a5634", core=.0, grad=.4, ink=10, R=100)
    p.flat(poly([(200, 1440), (300, 1400), (290, 1500)]), "#e8b23a"); p.ink(poly([(200, 1440), (300, 1400), (290, 1500)]), 5, INK_W)
    for (dx, dy) in ((260, 1440), (280, 1470)): p.flat(ellipse(dx, dy, 9, 9), "#c8463a")
    p.rgb *= (1 - cut)[..., None]; p.a *= (1 - cut)
    # the clean patch is bare floorboards (never the furniture of the room picture showing through)
    fl = Plane(); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    plank = np.floor((xx + 18) / 74.0); r2 = np.random.default_rng(7).uniform(-.06, .06, 40)
    tone = .9 + r2[(plank.astype(int)) % 40] + .03 * np.sin(yy / 37.0 + plank * 2.1) + .02 * np.sin(yy / 9.0 + plank)
    wood = np.array([.62, .45, .3], np.float32)[None, None, :] * tone[..., None]
    seam = (np.abs(((xx + 18) % 74.0) - 0) < 3).astype(np.float32)
    ends = ((np.abs(((yy + plank * 211) % 420.0)) < 3)).astype(np.float32)
    wood *= (1 - .55 * np.clip(seam + ends, 0, 1))[..., None]
    fl.rgb[:] = wood * cut[..., None]; fl.a[:] = cut
    # soft shadow of the heap's edge onto the clean boards (the halo reads as a recess)
    sh = Plane(); edge = np.clip(cv2.GaussianBlur(p.a, (0, 0), 6) - p.a, 0, 1) * cut
    sh.rgb[:] = np.array([.12, .08, .1], np.float32) * (edge * .6)[..., None]; sh.a = edge * .6
    return [fl, sh, p]
def s11_basket(stt):
    p = Plane(); p.ink_k = 1.3
    cx, cy, R = 810, 380, 150
    form(p, ellipse(cx, cy, R, R * .96), "#c8a878", light=TOP_L, shade="#7a6040", core=.05, rim=RIM, rim_dir=TOP_RD, rim_px=6, ink=12, R=R)
    mm = rast(ellipse(cx, cy, R, R * .96)).full()
    for k in range(28):
        t = k / 28 * 2 * math.pi
        p.stroke([(cx + R * .78 * math.cos(t), cy + R * .76 * math.sin(t)), (cx + R * math.cos(t), cy + R * .96 * math.sin(t))], 5, 5, "#8a6a40", alpha=.7, clip=mm, taper=(0, 0))
    inner = ellipse(cx, cy, R * .78, R * .75)
    p.flat(inner, "#3a2a1a"); p.ink(inner, 7, INK_W)
    r_ = np.random.default_rng(5)
    for k in range(6):
        x, y = cx + r_.uniform(-70, 70), cy + r_.uniform(-60, 60); col = MESS[r_.integers(0, len(MESS))]
        form(p, ellipse(x, y, 58, 40), col, light=TOP_L, shade=mix(col, "#14101c", .5), core=.08, ink=7, R=40, )
    p.rgb *= rast(ellipse(cx, cy, R, R * .96)).full()[..., None] ** 0; return [p]
def s11_cat(stt):
    p = Plane(); p.ink_k = 1.25
    cam = G.cat_cam(0, 70, 805, 390, 84, anchor=(0, 2.6, 0))
    G.Cat("peek", head_pitch=24, eyes="open", look=(-.4, .6), pupils="round").paint(p, cam, L=TOP_L, rd=TOP_RD, ink=9)
    return [p]
S11 = Shot(11, s11_bg, dict(mess=s11_mess, hero=s11_hero, basket=s11_basket, cat=s11_cat), s11_L, dict(mess=0, hero="open", basket=0, cat=0), median=42)

def shot11(c, f, st):
    ct = sched(st, f, "cat", "basket_hidden", [(1095, "basket_peek")])
    eyes = "closed" if blink_at(f, 1034, first=40, every=(200,)) else "open"
    items = [("mess", 0), ("hero", eyes, dict(dy=breath(f, 2, 100))), ("basket", 0)]
    if ct == "basket_peek":
        t = ease((f - 1095 + 1) / 10.0)
        items.append(("cat", 0, dict(scale=.55 + .45 * t, about=(810, 400), alpha=min(1, t * 2))))
    frame(c, st, S11, items)

# ====================================================================== SHOT 12: worm's-eye up the clothes mountain (f 1161-1234)
def s12_cam(): return aim((3.05, .12, 3.0), (3.53, 2.4, 4.03), 560, 470, 820)
def s12_bg():
    cam = s12_cam()
    img = room().render(cam, "overcast", n_lit=2, scale=1)["img"]
    p = Plane(); p.ink_k = 1.3
    G.clothes_mountain(p, cam, base=(3.53, .5, 4.03), height=1.75, L=OVC_L, rd=(0, -1, 0), ink=10)
    return D.compose([(p, {})], base=img)
def s12_L():
    return dict(core=[(760, 300, 260, (.92, .95, 1.0), .22)], glow=[(760, 280, 1000, (.85, .9, 1.0), .2, 1.8)],
                haze=[(200, 900, (.9, .92, .96), .14)], motes=dict(box=(200, 100, 1000, 800), n=40, seed=12, col="#f4f8ff", k=.4),
                bloom=(.8, .35, (1, .92, .8)), vig=.22, sat=.95)
def s12_summit():
    cam = s12_cam(); return cam.pt((3.53, .5 + 1.75, 4.03))
def s12_cat(stt):
    p = Plane(); p.ink_k = 1.25
    sx, sy = s12_summit()
    cam = G.cat_cam(20, -14, sx, sy - 2.0 * 92 + 26, 92, anchor=(0, 2.0, 0))
    G.Cat("sit", head_pitch=-20, head_yaw=10, eyes="half", lid=0.0, look=(0, 0), pupils="round", chin_up=True).paint(p, cam, L=(-.3, -.4, .7), rd=(.3, -1, 0), ink=10)
    return [p]
def s12_hero(stt):
    p = Plane(); p.ink_k = 1.32
    G.hero(p, 245, 1090, 112, 140, -24, G.HSPEC(eyes=stt, mouth="o", brows="raised"), OVC_L, (.3, -1, 0), ink=11, bottom=8.0)
    return [p]
def s12_rays(stt):
    """the mock-epic window flare behind the summit: soft beams fanning out"""
    p = Plane()
    sx, sy = s12_summit(); cx, cy = sx + 20, sy - 120
    for k in range(9):
        a = math.radians(-90 + (k - 4) * 19); a2 = a + math.radians(5)
        L_ = 1300
        p.flat(poly([(cx, cy), (cx + math.cos(a) * L_, cy + math.sin(a) * L_), (cx + math.cos(a2) * L_, cy + math.sin(a2) * L_)]), "#ffd890", alpha=.42, blur=16)
    p.flat(ellipse(cx, cy, 240, 240), "#fff0c0", alpha=.6, blur=60)
    return [p]
S12 = Shot(12, s12_bg, dict(cat=s12_cat, hero=s12_hero, rays=s12_rays), s12_L, dict(cat=0, hero="open"), median=44)

def shot12(c, f, st):
    lf = f - 1161
    # the tilt up (reveal of the summit) over the first 22 f, eased; then hold
    t = ease(lf / 22.0)
    # the beats file's tilt is a pan_y of 0 -> 160 px, which slides the set off the top (black rows). Keep its timing but turn it
    # into a scale about the bottom edge (1.1 -> 1.0): it reveals the summit the same way and can never show an edge.
    st2 = dict(st); cam = dict(st.get("camera") or {})
    if st.get("beats"):
        t = min(1.0, max(0.0, float(cam.get("pan_y") or 0.0) / 160.0))
    cam = dict(scale=(1.0 + .1 * (1 - t)) * max(1.0, float(cam.get("scale", 1.0))), cx=540, cy=1920)
    st2["camera"] = cam
    items = [("cat", 0, dict(dy=breath(f, 2, 110))), ("hero", "closed" if blink_at(f, 1161, first=46) else "open")]
    if f >= 1195:
        items.insert(0, ("rays", 0, dict(alpha=ease((f - 1195 + 1) / 12.0))))
    frame(c, st2, S12, items)

# ====================================================================== SHOT 13: the cat sweeps the papers off, eye contact (f 1235-1337)
def s13_cam(): return aim((2.45, 1.1, 2.85), (2.3, 1.0, G.RZ), 480, 800, 950)
def s13_bg():
    cam = s13_cam()
    return room().render(cam, "overcast", n_lit=2, scale=1)["img"]
def s13_L():
    return dict(core=[(560, 420, 300, (.9, .94, 1.0), .35)], glow=[(560, 400, 1000, (.85, .9, 1.0), .25, 1.7)],
                haze=[(300, 1000, (.9, .92, .96), .12)], motes=dict(box=(150, 150, 1000, 900), n=30, seed=13, col="#f4f8ff", k=.4),
                bloom=(.8, .35, (1, .92, .8)), vig=.22, sat=.95)
CAT13 = (420, 985)     # the cat's ground point on the desk top
def s13_cat(stt):
    p = Plane(); p.ink_k = 1.25
    cam = G.cat_cam(-22, 2, CAT13[0], CAT13[1] - 2.0 * 92, 92, anchor=(0, 2.0, 0))
    paw = {"ready": (1.3, 1.1, 1.7), "swipe": (2.3, 1.0, 1.2)}[stt]
    G.Cat("sit_paw", head_yaw=22, head_pitch=8, eyes="open", lid=.2, look=(.6, .35), pupils="round", paw=paw).paint(p, cam, L=OVC_L, rd=OVC_RD, ink=10)
    sh = Plane(); sh.flat(ellipse(CAT13[0], CAT13[1] + 4, 170, 22), (.2, .14, .14), alpha=.5, blur=10)
    return [sh, p]
STACK13 = (690, 960)
def s13_stack(stt):
    """the paper stack on the desk at the cat's right: n sheets high"""
    n = stt
    p = Plane(); p.ink_k = 1.2
    x, y = STACK13
    for k in range(n):
        yy = y - k * 9; dx = math.sin(k * 1.7) * 8
        sh = poly([(x - 120 + dx, yy - 22), (x + 110 + dx, yy - 30), (x + 130 + dx, yy), (x - 100 + dx, yy + 8)])
        p.flat(sh, "#f4efe4" if k % 3 else "#eae4d6"); p.ink(sh, 4, INK_W)
    if n:
        top = y - (n - 1) * 9
        for j in range(4): p.stroke([(x - 80, top - 12 + j * 5), (x + 70, top - 18 + j * 5)], 2, 2, "#5a6a8a", alpha=.5, taper=(0, 0))
        p.flat(ellipse(x, y + 12, 140, 16), (.2, .14, .14), alpha=.45, blur=8)
    return [p]
def s13_sheet(stt):
    """one loose sheet in the air (3 drawings: flat, tilted, curled)"""
    p = Plane(); p.ink_k = 1.2
    x, y = 540, 960
    if stt == 0: q = [(x - 110, y - 20), (x + 110, y - 34), (x + 120, y + 26), (x - 100, y + 40)]
    elif stt == 1: q = [(x - 80, y - 70), (x + 90, y - 50), (x + 70, y + 70), (x - 100, y + 50)]
    else: q = [(x - 60, y - 90), (x + 40, y - 80), (x + 70, y + 80), (x - 30, y + 90)]
    sh = poly(q)
    sd = Plane(); sd.flat(poly([(a + 22, b + 34) for (a, b) in q]), (.12, .08, .1), alpha=.32, blur=14)    # its shadow, so it reads on the light wall
    form(p, sh, "#fffcf4", light=OVC_L, shade="#a8a49c", core=.0, grad=.6, rim=RIM, rim_dir=OVC_RD, rim_px=5, ink=5, R=60)
    mm = rast(sh).full()
    for j in range(5):
        a_ = (q[0][0] + (q[3][0] - q[0][0]) * (j + 1) / 6, q[0][1] + (q[3][1] - q[0][1]) * (j + 1) / 6)
        b_ = (q[1][0] + (q[2][0] - q[1][0]) * (j + 1) / 6, q[1][1] + (q[2][1] - q[1][1]) * (j + 1) / 6)
        p.stroke([a_, b_], 2.5, 2.5, "#7a8aaa", alpha=.55, clip=mm, taper=(0, 0))
    return [sd, p]
def s13_hero(stt):
    p = Plane(); p.ink_k = 1.35
    G.hero(p, 820, 1180, 190, 124, 6, G.HSPEC(eyes=stt, mouth="flat"), OVC_L, (-.4, -1, 0), ink=14, bottom=5.0)
    return [p]
def s13_floor(stt):
    """the sheets already on the floor below the desk edge (band: hood and floor sheets)"""
    p = Plane(); p.ink_k = 1.2
    r_ = np.random.default_rng(stt + 3)
    for k in range(stt):
        x, y = r_.uniform(80, 700), r_.uniform(1350, 1560); a = r_.uniform(-30, 30)
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        q = [(x + dx * ca - dy * sa, y + (dx * sa + dy * ca) * .45) for (dx, dy) in ((-110, -80), (110, -80), (110, 80), (-110, 80))]
        p.flat(poly(q), "#f0ebe0"); p.ink(poly(q), 4, INK_W)
    return [p]
S13 = Shot(13, s13_bg, dict(cat=s13_cat, stack=s13_stack, sheet=s13_sheet, hero=s13_hero, floor=s13_floor), s13_L,
           dict(cat="ready", stack=12, hero="open"), median=42)

SWIPES13 = [(1250, 1), (1268, 3), (1290, 8)]   # the beats file's swipe keys      # (frame, sheets off)
def shot13(c, f, st):
    cat = sched(st, f, "cat", "desk_paw_ready", [(fr, "swipe_%d" % (i + 1)) for i, (fr, _) in enumerate(SWIPES13)])
    gone = 0; last = None
    for fr, n in SWIPES13:
        if f >= fr: gone += n; last = fr
    pose = "swipe" if (last is not None and f - last < 5) else "ready"
    items = [("floor", min(12, sum(n for fr, n in SWIPES13 if f >= fr + 36)))]
    items.append(("stack", max(0, 12 - gone)))
    items.append(("cat", pose, dict(dy=breath(f, 2, 110))))
    items.append(("hero", "closed" if blink_at(f, 1235, first=60) else "open", dict(dy=breath(f, 3, 90))))
    # sheets in the air, drawn OVER the hero: each swipe flicks its sheets up off the stack, then they flutter down toward the
    # camera over the open floor at the left (growing as they near), turning through 3 drawings, landing by +36 f
    VX = (-11, -7, -14, -4)
    for i, (fr, n) in enumerate(SWIPES13):
        t = f - fr
        if 0 <= t < 36:
            for j in range(min(n, 4)):
                tt = t - j * 3
                if tt < 0: continue
                x0, y0 = STACK13[0] - 540 + j * 20, STACK13[1] - 960 - 30 - j * 12
                dx = x0 + VX[j] * tt + 30 * math.sin(tt / 5.0 + j); dy = y0 - 9 * tt + .55 * tt * tt
                items.append(("sheet", (tt // 3 + j) % 3, dict(dx=dx, dy=dy, rot=25 * math.sin(tt / 6.0 + j * 1.3), scale=1.15 + .022 * tt)))
    frame(c, st, S13, items)

SHOTS = {1: shot1, 2: shot2, 3: shot3, 4: shot4, 5: shot5, 6: shot6, 7: shot7, 8: shot8, 9: shot9, 10: shot10, 11: shot11, 12: shot12, 13: shot13}
