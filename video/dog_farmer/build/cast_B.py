"""cast_B.py - Artist B's sets and props for dog_farmer shots 7-15, 20-23 and 28-34.

Owns (B only): THE FARMER'S KITCHEN AND LARDER (`Kitchen()`, cameras TABLE_HIGH (20), TABLE_LOW (21), LARDER_HIGH (23)), the round
money tin and its one coin, the clay crock with its cloth cover, the tin plate and bread, the kitchen oil lamp, the rain layers laid
over A's RainRoad and the eave (streaks, drops, puddle rings, the eave's rain curtain: drawn LIVE per frame, cheap), the memory
treatment (vignette + bloom + the drain to grey, fitted in linear light, 45 %+ of the start brightness kept) and the thought bubble.
People, the dog, the dinner set, the yard and the road come ONLY from build/dog_cast.py (Artist A, READ ONLY).

Method (fish_market cast_B): every drawing of a shot is painted once with depthlight Planes, finished with the shot-18 light pass and
ONE fixed grade per shot (black point <= .05, gamma clamped .45-2.6, measured on the shot's reference job), a smooth toe with a floor
for deep neutral blacks (fish GRADE-01), the painted colours mixed back inside the dog / scarf / shirt (keep_mix), then kept in
build/cache_B/ (dog_cast.Keeper: keyed on dog_cast.py + depthlight.py + THIS file + the shot's own functions). No grain anywhere."""
import sys, os, math, json, hashlib, inspect
import numpy as np, cv2, skia

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
KIT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(HERE))), "agents", "artist", "kit")
if KIT not in sys.path: sys.path.insert(0, KIT)
import depthlight as D
from depthlight import ellipse, spline, poly, rast, mix, Mask
import dog_cast as DC

W, H = 1080, 1920
INK = DC.INK
CACHE = os.path.join(HERE, "cache_B")
KEEP = DC.Keeper(CACHE, "b1", files=[os.path.abspath(__file__)])
PAL = DC.PAL
LIN = skia.SamplingOptions(skia.FilterMode.kLinear)


class Plane(D.Plane):
    """depthlight Plane whose default line colour is the warm ink (never near-black)"""
    def ink(self, shape, w, col=INK, alpha=1.0, clip=None):
        return D.Plane.ink(self, shape, w, col, alpha, clip)
    def stroke(self, pts, w0, w1=None, col=INK, alpha=1.0, clip=None, taper=(0.25, 0.25), blur=0):
        return D.Plane.stroke(self, pts, w0, w1, col, alpha, clip, taper, blur)

def form(pl, shape, col, **kw):
    kw.setdefault("ink_col", INK)
    return D.form(pl, shape, col, **kw)


# ====================================================================== small helpers
def ease(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def ease_out(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def ease_in(t): t = max(0.0, min(1.0, t)); return t ** 3
def lerp(a, b, t): return a + (b - a) * t
def C3(c): return np.array(D.C(c), np.float32)
def box_(x0, y0, x1, y1): return poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])

def noise(h, w, cells, seed, blur=0.0):
    """smooth value noise 0..1 (h, w), cells = (cy, cx)"""
    r = np.random.default_rng(seed)
    a = cv2.resize(r.random(cells).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    if blur: a = cv2.GaussianBlur(a, (0, 0), blur)
    return (a - a.min()) / (a.max() - a.min() + 1e-6)

def fbm(h, w, seed, octaves=((5, 3, .5), (14, 9, .3), (40, 26, .2))):
    """three octaves (cells y, cells x, weight) of smooth noise, 0..1-ish, mean .5"""
    out = np.zeros((h, w), np.float32)
    for i, (cy, cx, wt) in enumerate(octaves):
        out += (noise(h, w, (cy, cx), seed + 17 * i) - .5) * wt
    return out + .5

def tex(pl, clip, k=.16, seed=0, octaves=None, tint=(1.0, .97, .94), lift=None):
    """paint variation (never grain): multiply the plane's colour by 1 +- k with a three-octave field, inside clip (full-frame alpha)"""
    n = fbm(H, W, seed, octaves or ((5, 3, .5), (14, 9, .3), (40, 26, .2)))
    f = 1 + (n - .5) * 2 * k
    m = np.clip(clip, 0, 1)[..., None]
    col = f[..., None] * np.float32(tint) + (1 - np.float32(tint)) * (1 - f[..., None])
    pl.rgb[:] = pl.rgb * (1 - m) + pl.rgb * col * m
    if lift is not None:
        pl.rgb[:] = pl.rgb + m * pl.a[..., None] * lift
    return n

def radial(cx, cy, r, h=H, w=W):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    return np.clip(1 - np.hypot(xx - cx, yy - cy) / r, 0, 1)

def light_paint(pl, clip, cx, cy, r, col, k=.5, p=1.6):
    """a soft pool of colour light painted INTO the plane (the lamp on the wall); the light pass adds the glow on top"""
    g = (radial(cx, cy, r) ** p)[..., None] * k * np.clip(clip, 0, 1)[..., None]
    pl.rgb[:] = pl.rgb + (C3(col) * pl.a[..., None] - pl.rgb) * g * .6 + C3(col) * g * .25 * pl.a[..., None]

def shade_paint(pl, clip, fn, col=(.35, .28, .32), k=.6):
    """darken by a full-frame field fn (0..1) inside clip"""
    a = (np.clip(fn, 0, 1) * k * np.clip(clip, 0, 1))[..., None]
    pl.rgb[:] = pl.rgb * (1 - a + a * C3(col))

def hline(pl, p0, p1, w, col=INK, alpha=1.0, clip=None, bow=1.5, seed=0):
    """a hand-drawn background edge: slightly bowed, tapered ends, uneven weight"""
    r = np.random.default_rng(seed)
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy) + 1e-6
    nx, ny = -dy / L, dx / L; b = r.uniform(-bow, bow)
    pl.stroke([p0, (mx + nx * b, my + ny * b), p1], w * r.uniform(.85, 1.1), w * r.uniform(.7, 1.0), col, alpha=alpha, clip=clip, taper=(.08, .08))

def grain_lines(pl, clip, box, n, col, seed=0, vertical=False, alpha=.3, w=(1.5, 3.5)):
    """wood grain strokes in a board"""
    r = np.random.default_rng(seed); x0, y0, x1, y1 = box
    for i in range(n):
        if vertical:
            x = x0 + (x1 - x0) * (i + r.uniform(.2, .8)) / n
            pts = [(x + r.uniform(-2, 2), y0 - 5), (x + r.uniform(-5, 5), (2 * y0 + y1) / 3), (x + r.uniform(-5, 5), (y0 + 2 * y1) / 3), (x + r.uniform(-2, 2), y1 + 5)]
        else:
            y = y0 + (y1 - y0) * (i + r.uniform(.2, .8)) / n
            pts = [(x0 - 5, y + r.uniform(-2, 2)), ((2 * x0 + x1) / 3, y + r.uniform(-4, 4)), ((x0 + 2 * x1) / 3, y + r.uniform(-4, 4)), (x1 + 5, y + r.uniform(-2, 2))]
        pl.stroke(pts, r.uniform(*w), r.uniform(w[0] * .6, w[1] * .8), col, alpha=alpha * r.uniform(.5, 1.2), clip=clip, taper=(.15, .15))


# ====================================================================== the finish: light pass + ONE fixed grade + toe + keep
def toe_curve(img, toe):
    """fish GRADE-01: a smooth toe on luminance below `knee` (no kink), a floor (never pure black), the very darkest pulled neutral"""
    if not toe: return img
    knee, q0 = toe[:2]; fl = toe[2] if len(toe) > 2 else .036
    l = np.clip(D.lum(img), 1e-5, 1)
    t = np.clip(l / knee, 1e-5, 1)
    y = np.where(l < knee, knee * np.power(t, 1 + q0 * (1 - t) ** 2), l)
    y = np.maximum(y, np.minimum(l, fl))
    out = img * (y / l)[..., None]
    n = np.clip(1 - y / (knee * .6), 0, 1)[..., None] * .92
    out = out * (1 - n) + y[..., None] * n
    return np.clip(out, 0, 1).astype(np.float32)

def finish(layers, Lp, prm=None, median=34.0, occl=None, toe=(.16, 1.2, .03), keep=(), chroma=.92):
    """layers [(Plane, opts)] back to front -> (float RGB, prm). keep: [(Plane, k)] painted colours mixed back where SEEN."""
    img = D.compose(layers)
    painted = img.copy()
    img = DC.light_pass(img, Lp, occl)
    if prm is None: prm = DC.grade_clamp(DC.grade_params(img, median))
    img = DC.grade_fixed(img, prm)
    img = DC.warm_darks(img, Lp.get("warm", .05))
    lum = D.lum(img)[..., None]; img = np.clip(lum + (img - lum) * chroma, 0, 1)
    for (pl_, k) in keep:
        vis = pl_.a.copy(); after = False
        for (q, _) in layers:
            if q is pl_: after = True; continue
            if after: vis = vis * (1 - np.clip(q.a, 0, 1))
        img = DC.keep_mix(img, painted, vis, keep=k, prm=prm)
    img = toe_curve(img, toe)
    img = D.soften(img, .3, 1.0)
    return img, prm

def lit(glows=(), core=(), haze=(), rays=None, bloom=(.8, .3, (1, .86, .66)), vig=.16, sat=.97, motes=None, vig_col=(.08, .07, .1), warm=.05):
    Lp = dict(glow=list(glows), core=list(core), haze=list(haze), bloom=bloom, vig=vig, sat=sat, vig_col=vig_col, warm=warm)
    if rays: Lp["rays"] = rays
    if motes: Lp["motes"] = motes
    return Lp

def sprite(img, a, pad=3):
    return DC.sprite_of(img, np.clip(a, 0, 1), pad)

def black_level(img, deep=True):
    v_ = np.concatenate([img[:1290], img[1440:]]).reshape(-1, 3)[::5]
    return np.clip(np.percentile(v_, 2, axis=0) - (.05 if deep is True else float(deep)), 0, .3).astype(np.float32)

def apply_black(img, bk):
    img = np.clip((img - bk) / (1 - bk), 0, 1)
    fl_ = np.clip(1 - img / .1, 0, 1); return img + .03 * fl_ * fl_      # a floor: deep, never pure black

def deep_black(img, deep=True):
    return apply_black(img, black_level(img, deep)) if deep else img

def neutral_darks(img, k=1.0, knee=.16):
    """(critic GRADE-01) the floor of the picture neutral: below the knee each pixel's colour is pulled toward its own grey, fully at
    black, none at the knee, so the darkest 2 % carry no magenta or blue lift. Mids and lights keep their tint."""
    if not k: return img
    y = img @ np.float32([.299, .587, .114])
    w = (np.clip(1 - y / knee, 0, 1) ** 1.5 * k)[..., None]
    return (img * (1 - w) + y[..., None] * w).astype(np.float32)

def bake(name, builder, jobs, median=34.0, fixed=None, toe=(.16, 1.2, .03), deps=(), v=1, deep=True, neutral=0.0):
    """jobs: [(builder kwargs, {key: 'full' | (plane tag, None | box, [tags in front])})]; the FIRST job is the grade reference.
    builder(**kw) -> (layers, Lp, occl, planes{tag: Plane}, keep[(tag, k)]). Returns {key: (skia image, (x0, y0))}, all kept."""
    deps = tuple(deps) + (builder,)
    src = hashlib.sha1("".join(DC._deep_src(d) for d in deps).encode()).hexdigest()[:12]
    meta = dict(prm=None)
    def run_all():
        out = {}; prm = list(fixed) if fixed else None; bk = None
        for kw, ex in jobs:
            layers, Lp, occl, planes, keep = builder(**kw)
            img, prm2 = finish(layers, Lp, prm, median=median, occl=occl, toe=toe, keep=[(planes[t], k) for t, k in keep if t in planes])
            if deep:   # (fish GRADE-01) one per-channel black level for the whole shot, measured on the reference state
                if bk is None:
                    bk = black_level(img, deep); print("bake %s black level %s" % (name, np.round(bk, 3)))
                img = apply_black(img, bk)
            img = neutral_darks(img, neutral)
            if prm is None: prm = prm2; print("bake %s prm %s" % (name, [round(float(x), 3) for x in prm]))
            for key, spec in ex.items():
                if spec == "full": out[key] = (img, None, (0, 0)); continue
                tag, bx, front = (spec + (None, (), ))[:3] if len(spec) == 2 else spec
                a = planes[tag].a.copy()
                for t2 in (front or ()): a *= 1 - np.clip(planes[t2].a, 0, 1)
                if bx is not None:
                    bm = np.zeros_like(a); x0, y0, x1, y1 = bx; bm[y0:y1, x0:x1] = 1
                    a *= cv2.GaussianBlur(bm, (0, 0), 6)
                out[key] = sprite(img, a)
        return out
    res = {}
    cache = {}
    def get_all():
        if "d" not in cache: cache["d"] = run_all()
        return cache["d"]
    keys = [k for _, ex in jobs for k in ex]
    for k in keys:
        def fn(k=k):
            r = get_all()[k]
            return r if r[1] is not None else (r[0], None)
        res[k] = KEEP.kept("%s_%s" % (name, k), fn, src, v, repr(jobs), repr(fixed), repr(toe), median, deep, neutral)
    return res

def put(c, item, dx=0.0, dy=0.0, alpha=1.0, scale=1.0, about=None, rot=0.0):
    DC.put(c, item, dx, dy, alpha, scale, about, rot)


# ====================================================================== cloth model (fish B): a dark flat garment gets form
def cloth_model(p, L, thr=.24, rim_col=(1, .86, .82), k=1.0, seed=0):
    a = p.a; st_ = p.straight(); lum = st_ @ np.float32([.3, .59, .11])
    d = ((a > .9) & (lum < thr)).astype(np.uint8)
    if d.sum() < 500: return
    d = cv2.erode(d, np.ones((7, 7), np.uint8)).astype(np.float32); d = cv2.GaussianBlur(d, (0, 0), 3)
    ys, xs = np.nonzero(d > .05); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    lx = -1.0 if L[0] < 0 else 1.0
    tx = (xx - x0) / max(1, x1 - x0); tx = tx if lx > 0 else 1 - tx
    ty = (yy - y0) / max(1, y1 - y0)
    rng = np.random.default_rng(seed)
    ph = cv2.resize(rng.uniform(0, 6.28, (8, 3)).astype(np.float32), (x1 - x0, y1 - y0), interpolation=cv2.INTER_CUBIC)
    folds = (.5 + .5 * np.sin(xx / 26.0 + ph * 1.4 + yy / 300.0)) ** 3
    lift = (.10 * tx ** 1.5 + .06 * (1 - ty) + .09 * folds * (.4 + .6 * tx)) * k
    dk = d[y0:y1, x0:x1][..., None]
    st_[y0:y1, x0:x1] = st_[y0:y1, x0:x1] + dk * lift[..., None] * np.float32([.9, .86, 1.0])
    p.rgb = np.clip(st_, 0, 1) * a[..., None]

def face_fill(p, hx, hy, r, col="#fff0dc", k=.18):
    """the warm front fill on a ball face (crow lesson: a back-lit face must not go grey)"""
    p.add(ellipse(hx - r * .1, hy + r * .05, r * .9, r * .85), col, alpha=k, blur=r * .3, clip=p.a)

def wet_sheen(p, L, k=.5, seed=0, col=(.82, .9, 1.0)):
    """wet fur/cloth: small bright streak highlights on the light side of dark paint (rain), inside the plane"""
    a = p.a; st_ = p.straight(); lum = st_ @ np.float32([.3, .59, .11])
    d = ((a > .9) & (lum < .3)).astype(np.float32)
    if d.sum() < 200: return
    r = np.random.default_rng(seed)
    hl = np.zeros((H, W), np.float32)
    ys, xs = np.nonzero(d[::6, ::6] > .5)
    if not len(xs): return
    idx = r.choice(len(xs), min(len(xs), 260), replace=False)
    for i in idx:
        x, y = xs[i] * 6, ys[i] * 6; ln = r.uniform(6, 16); ang = r.uniform(60, 120)
        x2, y2 = x + math.cos(math.radians(ang)) * ln, y + math.sin(math.radians(ang)) * ln
        cv2.line(hl, (int(x), int(y)), (int(x2), int(y2)), float(r.uniform(.4, 1.0)), 2, cv2.LINE_AA)
    hl = cv2.GaussianBlur(hl, (0, 0), 1.0) * d
    side = np.ones_like(hl)
    xs_ = np.nonzero(a.max(axis=0) > .5)[0]
    if len(xs_):
        xx = np.arange(W, dtype=np.float32); t = np.clip((xx - xs_.min()) / max(1, xs_.max() - xs_.min()), 0, 1)
        side = (t if L[0] > 0 else 1 - t)[None, :] * .7 + .3
    st_ = st_ + (hl * side * k)[..., None] * np.float32(col)
    p.rgb = np.clip(st_, 0, 1) * a[..., None]


# ====================================================================== B's PROPS (no text anywhere)
def money_tin(pl, x, y, r, L, rd=None, upside=True, tilt=0.0, open_side="down", ink=8, show_inside=False, below=0.0):
    """the round biscuit-tin money box (generic, no brand, no print): a deep drum of radius r (screen), height .8 r, painted a worn
    dark green with a dull silver rolled rim; tilt turns it about (x, y). upside=True: held upside down, mouth DOWN. below 0..1: how much
    of the underside we see (a low camera under an upturned tin sees its OPEN MOUTH: a dark hollow ellipse with a lit inner wall)."""
    hgt = r * .8; ry = r * .34
    ca, sa = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    def R_(px, py): return (x + (px - x) * ca - (py - y) * sa, y + (px - x) * sa + (py - y) * ca)
    top, bot = y - hgt / 2, y + hgt / 2
    side = poly([R_(*p) for p in [(x - r, top)] + [(x - r * math.cos(t), bot + ry * math.sin(t)) for t in np.linspace(0, math.pi, 30)] + [(x + r, top)]])
    body = D.path_union(side, ellipse(*R_(x, top), r, ry, rot=tilt))
    m = form(pl, body, "#3e5a46", light=L, shade="#1e2a26", core=-.05, grad=.9, spec=(.25, 24),
             rim=DC.RIM if rd is not None else None, rim_dir=rd, rim_px=9, ink=ink, R=r * .5)
    cm = m.full()
    # rolled silver rims top and bottom, scuffs to bare metal, a dent
    for yy in (top, bot):
        band = D.path_and(D.path_diff(ellipse(*R_(x, yy), r * 1.01, ry * 1.05, rot=tilt), ellipse(*R_(x, yy - hgt * .1), r * 1.01, ry * 1.05, rot=tilt)), body)
        form(pl, band, "#a8acb0", light=L, shade="#4e545c", core=-.1, env=("#e8ecee", "#a8acb0", "#3e3a3c"), ink=ink * .5, R=6, clip=cm)
    rng = np.random.default_rng(7)
    for _ in range(9):
        px, py = x + rng.uniform(-.8, .8) * r, y + rng.uniform(-.25, .35) * hgt
        pl.flat(ellipse(*R_(px, py), rng.uniform(4, 14), rng.uniform(2, 5), rot=tilt + rng.uniform(-20, 20)), "#9aa0a4", alpha=.7, clip=cm)
    pl.add(ellipse(*R_(x - r * .45, y), r * .16, hgt * .45, rot=tilt), "#ffffff", alpha=.22, blur=6, clip=cm)
    if upside:
        pl.ink(ellipse(*R_(x, top), r * .8, ry * .78, rot=tilt), max(2, ink * .4), "#1a2420", alpha=.7, clip=cm)
    if below > 0:
        mo = ellipse(*R_(x, bot), r * .97, ry * (.35 + .9 * below), rot=tilt)
        mm = rast(mo).full()
        pl.flat(mo, "#a8acb0"); pl.flat(ellipse(*R_(x, bot - ry * .06), r * .88, ry * (.3 + .82 * below), rot=tilt), "#161214")
        pl.add(ellipse(*R_(x + r * .35, bot - ry * .3 * below), r * .45, ry * .4 * below + 2, rot=tilt), "#7a6a60", alpha=.5, blur=8, clip=mm)
        pl.ink(mo, ink * .8, INK)
    if show_inside:
        mo = ellipse(*R_(x, bot), r * .92, ry * .9, rot=tilt)
        pl.flat(mo, "#141016"); pl.add(ellipse(*R_(x + r * .3, bot - ry * .2), r * .4, ry * .3), "#5a4a48", alpha=.6, blur=6, clip=rast(mo).full())
        pl.ink(mo, ink * .8, "#2a2228")
    return m

def coin(pl, x, y, r, L, flat=.35, ang=0.0, ink=3, glint=True):
    """one small bright brass coin: an ellipse (flat = minor/major), an edge band, a lit spot. Blank faces (no numerals)."""
    ry = max(r * .12, r * flat)
    edge = ellipse(x, y + r * .12 * (1 - flat), r, ry, rot=ang)
    form(pl, edge, "#8a6a2a", light=L, shade="#4a3418", core=None, ink=0, R=r * .3)
    face = ellipse(x, y, r, ry, rot=ang)
    m = form(pl, face, "#e8b850", light=L, shade="#a8782a", core=-.3, spec=(.6, 20), ink=ink, R=r * .5)
    pl.ink(ellipse(x, y, r * .72, ry * .72, rot=ang), max(1, ink * .5), "#9a7028", alpha=.7, clip=m.full())
    if glint: pl.add(ellipse(x - r * .3, y - ry * .3, r * .25, ry * .25), "#fff8e0", alpha=.9, blur=1.5)
    return m

def crock(pl, x, y, h, L, rd=None, cover_lift=0.0, ink=9, seed=3):
    """the old clay crock: a fat glazed brown jar standing with its base centre at (x, y), height h; a cloth cover tied with string;
    cover_lift 0..1 lifts the front of the cloth (the hand does it); the inside stays hidden by the rim (we never see what is in it)."""
    w = h * .78; top = y - h; mo = w * .36
    body = spline([(x - mo * 1.1, top + h * .08), (x - w * .5, top + h * .35), (x - w * .48, y - h * .2), (x - w * .3, y - 2), (x + w * .3, y - 2),
                   (x + w * .48, y - h * .2), (x + w * .5, top + h * .35), (x + mo * 1.1, top + h * .08)], t=.75)
    m = form(pl, body, "#8a5232", light=L, shade="#4a2a1e", core=.0, grad=.85, spec=(.28, 18), rim=DC.RIM if rd is not None else None,
             rim_dir=rd, rim_px=10, ink=ink, R=w * .32, bounce="#6a4a5a", bounce_k=.25)
    cm = m.full()
    # the glaze stops in a drippy line two thirds down: the lower part is raw clay
    pts = [(x - w * .55, y - h * .32)] + [(x - w * .5 + i * w / 9, y - h * .32 + (14 if i % 2 else -4) + (6 if i % 3 == 0 else 0)) for i in range(10)] + [(x + w * .55, y - h * .32)]
    raw = poly(pts + [(x + w * .6, y + 10), (x - w * .6, y + 10)])
    pl.flat(raw, "#a07858", alpha=.7, clip=cm); pl.multiply(raw, (.7, .62, .62), alpha=.5, clip=cm)
    tex(pl, cm, k=.12, seed=seed)
    pl.stroke([(x - w * .3, top + h * .25), (x - w * .36, top + h * .5)], 10, 4, "#f4d8b8", alpha=.45, clip=cm, taper=(.3, .3))
    # neck and the cloth cover
    neck = ellipse(x, top + h * .08, mo * 1.15, h * .06)
    form(pl, neck, "#6e4028", light=L, core=.1, ink=ink * .8, R=10)
    lift = cover_lift
    cl = [(x - mo * 1.5, top + h * .14), (x - mo * 1.4, top - h * .05 - lift * h * .12), (x - mo * .2, top - h * .1 - lift * h * .28),
          (x + mo * 1.0, top - h * .12 - lift * h * .32), (x + mo * 1.55, top + h * .02 - lift * h * .1), (x + mo * 1.45, top + h * .16)]
    cloth_ = spline(cl, t=.7)
    cm2 = form(pl, cloth_, "#d8c8a8", light=L, shade="#8a7a68", core=.05, grad=.6, ink=ink * .8, R=30)
    for i in range(4):
        pl.stroke([(x - mo + i * mo * .6, top - h * .06 - lift * h * .2), (x - mo * .9 + i * mo * .62, top + h * .12)], 6, 3, "#8a7860", alpha=.45, clip=cm2.full())
    pl.stroke([(x - mo * 1.25, top + h * .1), (x, top + h * .13), (x + mo * 1.25, top + h * .1)], 5, 5, "#6a4a32", alpha=.9, taper=(.05, .05))
    if lift > .2:      # the dark gap under the lifted front edge (the inside hidden: only shadow)
        gap = spline([(x - mo * .9, top + h * .02), (x, top - h * .02 - lift * h * .1), (x + mo * .9, top + h * .0), (x, top + h * .06)], t=.8)
        pl.flat(gap, "#1e1418", alpha=.85, clip=cm2.full())
    return m

def tin_plate(pl, x, y, r, L, crumbs=True, ink=6, seed=2):
    """the farmer's tin plate seen from a little above: a grey enamel ring and well, crumbs"""
    ry = r * .36
    m = form(pl, ellipse(x, y, r, ry), "#a8a49c", light=L, shade="#5e5a58", core=-.2, env=("#e0dcd4", "#a8a49c", "#4a4446"), ink=ink, R=r * .2)
    well = ellipse(x, y + ry * .06, r * .7, ry * .66)
    pl.flat(well, "#8e8a84", clip=m.full()); pl.multiply(ellipse(x - r * .2, y - ry * .2, r * .6, ry * .4), (.7, .7, .74), alpha=.5, blur=8, clip=m.full())
    pl.ink(well, ink * .5, "#4a4446", alpha=.8)
    if crumbs:
        r_ = np.random.default_rng(seed)
        for _ in range(16):
            a = r_.uniform(0, 6.28); d = r_.uniform(0, .6)
            cx, cy = x + math.cos(a) * r * d, y + math.sin(a) * ry * d
            pl.flat(ellipse(cx, cy, r_.uniform(3, 7), r_.uniform(2, 5), rot=r_.uniform(0, 180)), PAL["bread"], alpha=.95)
            pl.ink(ellipse(cx, cy, 4, 3), 1.2, "#6a4a2a", alpha=.5)
    return m

def bread_heel(pl, x, y, s, L, ang=-15.0, ink=7, rd=None):
    """a heel of bread (crust and crumb) for a ball hand"""
    pts = [(-1, .2), (-.8, -.55), (-.2, -.85), (.6, -.7), (1, -.1), (.85, .45), (-.2, .55)]
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    P = [(x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s) for px, py in pts]
    m = form(pl, spline(P, t=.8), "#b87a3a", light=L, shade="#6a3e1e", core=0, grad=.7, ink=ink, R=s * .4, rim=DC.RIM if rd else None, rim_dir=rd)
    cut = ellipse(x + s * .55 * ca, y + s * .55 * sa - s * .05, s * .38, s * .5, rot=ang)
    pl.flat(cut, PAL["bread"], clip=m.full()); pl.ink(cut, ink * .5, "#8a5a2a", clip=m.full())
    r = np.random.default_rng(4)
    for _ in range(10):
        pl.flat(ellipse(x + s * .55 * ca + r.uniform(-.25, .25) * s, y + r.uniform(-.35, .3) * s, 3, 2.5), "#a87a48", alpha=.7, clip=m.full())
    return m

def oil_lamp(pl, x, y, s, L, ink=6, flame=True):
    """the kitchen oil lamp: brass base and font, a glass chimney with the flame (base centre at (x, y), height ~ 2.6 s)"""
    base = spline([(x - s * .55, y), (x - s * .5, y - s * .18), (x - s * .2, y - s * .3), (x - s * .5, y - s * .6), (x - s * .45, y - s * .95),
                   (x + s * .45, y - s * .95), (x + s * .5, y - s * .6), (x + s * .2, y - s * .3), (x + s * .5, y - s * .18), (x + s * .55, y)], t=.6)
    form(pl, base, "#b88a3a", light=L, shade="#5a3a1a", core=-.2, spec=(.6, 30), env=("#ffe0a0", "#b88a3a", "#3a2410"), ink=ink, R=s * .3)
    collar = box_(x - s * .28, y - s * 1.12, x + s * .28, y - s * .95)
    form(pl, collar, "#8a6a2a", light=L, ink=ink * .8, R=6)
    ch = spline([(x - s * .25, y - s * 1.1), (x - s * .38, y - s * 1.5), (x - s * .2, y - s * 1.95), (x - s * .16, y - s * 2.6),
                 (x + s * .16, y - s * 2.6), (x + s * .2, y - s * 1.95), (x + s * .38, y - s * 1.5), (x + s * .25, y - s * 1.1)], t=.6)
    pl.flat(ch, "#ffe8c0", alpha=.35); pl.ink(ch, ink * .6, "#7a5a3a", alpha=.7)
    if flame:
        fl = spline([(x, y - s * 1.95), (x - s * .14, y - s * 1.5), (x, y - s * 1.22), (x + s * .14, y - s * 1.5)], t=.9)
        pl.flat(fl, "#ffd890"); pl.flat(ellipse(x, y - s * 1.42, s * .06, s * .14), "#fffaf0")
        pl.add(ch, "#ffcf80", alpha=.4, blur=6)
    return (x, y - s * 1.5)


# ====================================================================== THE FARMER'S KITCHEN AND LARDER (B owns)
class Kitchen:
    """The farmer's kitchen and larder, painted per camera (close cameras: painted 2D walls, the genius lesson), one palette:
    PAL kitchen_wall / kitchen_lamp / kitchen_table / kitchen_door / larder_moon. cams: TABLE_HIGH (20), TABLE_LOW (21), LARDER_HIGH (23).
    render(cam, back, front, L, yard_fn=None) paints into two Planes (behind / in front of the figure) and returns anchors:
    lamp (x, y) flame, glow radius, table_top y, door box, shelf y, tin (x, y, r), floor box."""
    CAMS = ("TABLE_HIGH", "TABLE_LOW", "LARDER_HIGH")
    LAMP = {"TABLE_HIGH": (880, 300), "TABLE_LOW": (300, 330), "LARDER_HIGH": (980, 1500)}

    def render(self, cam, back, front, L=(.3, -.5, .7), yard_fn=None, seed=1):
        return getattr(self, "_" + cam.lower())(back, front, L, yard_fn, seed)

    # ---------------------------------------------------------------- shared painting
    def _wall(self, pl, poly_, lamp, seed, base=None, dark=(.42, .3, .28), k=.2):
        base = base or PAL["kitchen_wall"]
        m = pl.flat(poly_, base); cm = m.full()
        tex(pl, cm, k=k, seed=seed, tint=(1.0, .96, .9))
        # plaster: patches of lighter skim where it was mended, a few hairline cracks
        r = np.random.default_rng(seed)
        for _ in range(7):
            cx, cy = r.uniform(0, W), r.uniform(0, 1100)
            pl.flat(spline([(cx + r.uniform(-1, 1) * 90 * math.cos(t), cy + r.uniform(.6, 1) * 60 * math.sin(t)) for t in np.linspace(0, 6.28, 9)[:-1]]),
                    mix(base, "#c8a07a", .25), alpha=.35, blur=6, clip=cm)
        for _ in range(4):
            x0, y0 = r.uniform(80, W - 80), r.uniform(150, 900)
            pts = [(x0, y0)]
            for _ in range(4): pts.append((pts[-1][0] + r.uniform(-30, 30), pts[-1][1] + r.uniform(25, 55)))
            pl.stroke(pts, 2.5, 1.2, "#3a2620", alpha=.45, clip=cm, taper=(.2, .6))
        if lamp is not None:
            shade_paint(pl, cm, 1 - radial(lamp[0], lamp[1], 1100) ** .8, col=(.32, .24, .26), k=.7)
            light_paint(pl, cm, lamp[0], lamp[1], 700, PAL["kitchen_lamp"], k=.55, p=1.5)
        return cm

    def _boards_v(self, pl, box, n, col, seed, clip=None, joint="#2a1c16", shade_y=None):
        x0, y0, x1, y1 = box
        m = pl.flat(box_(x0, y0, x1, y1), col, clip=clip); cm = m.full() if clip is None else m.full() * clip
        r = np.random.default_rng(seed); w = (x1 - x0) / n
        for i in range(n):
            bx0 = x0 + i * w
            pl.multiply(box_(bx0, y0, bx0 + w, y1), mix("#ffffff", "#c8b0a0", r.uniform(0, 1)), alpha=r.uniform(.3, .7), clip=cm)
            grain_lines(pl, cm, (bx0 + 4, y0, bx0 + w - 4, y1), 4, mix(col, "#1a1010", .5), seed=seed + i, vertical=True, alpha=.35)
            if i: hline(pl, (bx0, y0), (bx0, y1), 4.5, joint, alpha=.85, clip=cm, seed=seed + i)
        tex(pl, cm, k=.12, seed=seed + 5)
        return cm

    def _boards_persp(self, pl, quad, n, col, seed, vp, joint="#2a1c16", clip=None, alpha=1.0):
        """floor or table boards in perspective: quad (4 pts: far-left, far-right, near-right, near-left), joints toward vp"""
        m = pl.flat(poly(quad), col, alpha=alpha, clip=clip); cm = m.full() if clip is None else m.full() * clip
        (fl, fr, nr, nl) = quad; r = np.random.default_rng(seed)
        for i in range(n + 1):
            t = i / n
            pf = (fl[0] + (fr[0] - fl[0]) * t, fl[1] + (fr[1] - fl[1]) * t); pn = (nl[0] + (nr[0] - nl[0]) * t, nl[1] + (nr[1] - nl[1]) * t)
            if 0 < i < n: hline(pl, pf, pn, 2 + 4 * (1 - abs(t - .5)), joint, alpha=.85, clip=cm, seed=seed + i)
            if i < n:
                t2 = (i + 1) / n
                pf2 = (fl[0] + (fr[0] - fl[0]) * t2, fl[1] + (fr[1] - fl[1]) * t2); pn2 = (nl[0] + (nr[0] - nl[0]) * t2, nl[1] + (nr[1] - nl[1]) * t2)
                pl.multiply(poly([pf, pf2, pn2, pn]), mix("#ffffff", "#b8a090", r.uniform(0, 1)), alpha=r.uniform(.25, .6), clip=cm)
                for g in range(3):
                    u = r.uniform(.2, .8)
                    a_ = (pf[0] + (pf2[0] - pf[0]) * u, pf[1]); b_ = (pn[0] + (pn2[0] - pn[0]) * u, pn[1])
                    pl.stroke([a_, ((a_[0] + b_[0]) / 2 + r.uniform(-4, 4), (a_[1] + b_[1]) / 2), b_], 2.5, 1.5, mix(col, "#140c0a", .5), alpha=.3, clip=cm, taper=(.2, .2))
                # board ends (butt joints) at random depths
                if r.random() < .6:
                    s = r.uniform(.25, .85)
                    e0 = (pf[0] + (pn[0] - pf[0]) * s, pf[1] + (pn[1] - pf[1]) * s); e1 = (pf2[0] + (pn2[0] - pf2[0]) * s, pf2[1] + (pn2[1] - pf2[1]) * s)
                    hline(pl, e0, e1, 2.5, joint, alpha=.7, clip=cm, seed=seed + 50 + i)
        tex(pl, cm, k=.14, seed=seed + 9)
        return cm

    def _shelf(self, pl, x0, x1, y, depth, L, seed, items=True, tin=None, lamp=None, ink=7):
        """a plank shelf on two brackets with jars, a jug, the tin and the lamp standing on it"""
        top = poly([(x0, y - depth), (x1, y - depth), (x1, y), (x0, y)])
        form(pl, top, "#9a7048", light=L, core=None, ink=ink, R=6)
        front = box_(x0, y, x1, y + 22)
        form(pl, front, "#6a4428", light=L, core=None, ink=ink, R=6)
        grain_lines(pl, rast(front).full(), (x0, y, x1, y + 22), 2, "#3a2418", seed=seed, alpha=.4)
        for bx in (x0 + 60, x1 - 60):
            br = poly([(bx - 8, y + 22), (bx + 8, y + 22), (bx + 8, y + 90), (bx - 8, y + 30)])
            form(pl, br, "#5a3a22", light=L, core=None, ink=ink * .8, R=4)
            pl.multiply(box_(bx - 40, y + 22, bx + 50, y + 140), (.5, .4, .42), alpha=.35, blur=14)
        pl.multiply(box_(x0, y + 22, x1, y + 90), (.45, .36, .38), alpha=.55, blur=12)
        out = {}
        if items:
            r = np.random.default_rng(seed)
            xs = [x0 + 70, x0 + 150, x0 + 235]
            for i, xx in enumerate(xs):
                if lamp and abs(xx - lamp[0]) < 90: continue
                if tin and abs(xx - tin[0]) < tin[2] + 50: continue
                h = r.uniform(70, 120); w = h * r.uniform(.55, .75)
                col = ["#7a5a3a", "#5a6a5a", "#8a5a3a"][i % 3]
                jar = spline([(xx - w * .4, y - depth * .4), (xx - w * .5, y - depth * .4 - h * .5), (xx - w * .3, y - depth * .4 - h), (xx + w * .3, y - depth * .4 - h),
                              (xx + w * .5, y - depth * .4 - h * .5), (xx + w * .4, y - depth * .4)], t=.7)
                form(pl, jar, col, light=L, core=.0, spec=(.3, 20), ink=ink, R=w * .3)
                form(pl, ellipse(xx, y - depth * .4 - h, w * .3, w * .1), mix(col, "#000000", .35), light=L, core=None, ink=ink * .6, R=4)
        if tin:
            money_tin(pl, tin[0], tin[1] - tin[2] * .35, tin[2], L, upside=False, ink=ink)
        if lamp:
            out["flame"] = oil_lamp(pl, lamp[0], y - depth * .4, lamp[2], L, ink=ink)
        return out

    # ---------------------------------------------------------------- TABLE_HIGH (20): across the table, slightly high
    def _table_high(self, back, front, L, yard_fn, seed):
        lamp = (880, 470 - 130)
        wall = self._wall(back, box_(-20, -20, W + 20, 1100), lamp=(880, 330), seed=seed)
        # wainscot boards below the chair rail (behind the table)
        self._boards_v(back, (-20, 860, W + 20, 1100), 9, "#5a3e2a", seed + 3)
        form(back, box_(-20, 846, W + 20, 870), "#6e4c30", light=L, core=None, ink=6, R=6)
        shade_paint(back, wall, 1 - radial(880, 330, 1300) ** .7, col=(.4, .3, .32), k=.55)
        # the open door at the left: frame, the blue yard, the leaf swung in
        dx0, dx1, dy0 = 60, 380, 150
        frame_ = D.path_diff(box_(dx0 - 34, dy0 - 34, dx1 + 34, 1120), box_(dx0, dy0, dx1, 1120))
        yard = Plane();
        sky = box_(dx0, dy0, dx1, 1120)
        yard.grad(sky, [(0, "#1c2848"), (.45, "#33466e"), (.62, "#5a6a96")], (0, dy0), (0, 700))
        tex(yard, rast(sky).full(), k=.12, seed=seed + 11, tint=(.95, .97, 1.0))
        # far fence, the kennel roof, the ground
        yard.flat(poly([(dx0, 640), (dx1, 620), (dx1, 1120), (dx0, 1120)]), "#2c3450")
        tex(yard, rast(poly([(dx0, 640), (dx1, 620), (dx1, 1120), (dx0, 1120)])).full(), k=.15, seed=seed + 12)
        for i in range(7):
            px = dx0 + 10 + i * 48
            yard.flat(box_(px, 560 + (i % 2) * 6, px + 10, 660), "#1e2440")
        yard.flat(box_(dx0, 590, dx1, 600), "#1e2440")
        kr = poly([(170, 690), (300, 640), (395, 690), (395, 860), (170, 860)])
        form(yard, kr, "#3a3a52", light=(.4, -.6, .6), core=.1, ink=4, ink_col="#1a1828", R=30)
        yard.flat(box_(205, 740, 290, 860), "#141626")
        yard.add(ellipse(230, 700, 220, 120), "#8aa0d0", alpha=.12, blur=40)
        if yard_fn: yard_fn(yard)
        cm = rast(sky).full()
        back.rgb[:] = yard.rgb * cm[..., None] + back.rgb * (1 - cm[..., None] * yard.a[..., None])
        form(back, frame_, "#5a3a24", light=L, core=None, ink=8, R=12)
        leaf = poly([(dx0 - 34, dy0 - 30), (dx0 - 34 - 70, dy0 - 80), (dx0 - 34 - 70, 1160), (dx0 - 34, 1120)])
        form(back, leaf, "#4a3222", light=L, core=None, ink=8, R=10)
        grain_lines(back, rast(leaf).full(), (dx0 - 104, dy0 - 80, dx0 - 34, 1160), 4, "#2a1a12", seed=seed, vertical=True, alpha=.5)
        # the shelf with the lamp and the round tin
        an = self._shelf(back, 590, W + 20, 470, 34, L, seed + 4, tin=(1000, 470, 58), lamp=(880, 470, 62))
        # a hanging pot and ladle on pegs (left of the lamp), a dish rack
        for i, (px, sz) in enumerate(((560, 64), (470, 46))):
            back.stroke([(px, 210), (px, 250)], 4, 4, "#2a1a14")
            form(back, ellipse(px, 250 + sz, sz, sz * .9), "#3a3a40", light=L, core=.0, spec=(.3, 20), ink=7, R=sz * .5, env=("#8a7060", "#4a4448", "#1e1a1e"))
        # the table (front plane): far edge 1010, boards to the frame bottom, a dark near lip
        tq = [(-60, 1010), (W + 60, 1010), (W + 240, H + 40), (-240, H + 40)]
        tcm = self._boards_persp(front, tq, 6, PAL["kitchen_table"], seed + 7, vp=(540, -400))
        front.flat(box_(-60, 1000, W + 60, 1018), "#3a2418")
        shade_paint(front, tcm, np.clip((np.arange(H)[:, None] - 1200) / 700, 0, 1) * np.ones((1, W)), col=(.3, .22, .24), k=.75)
        light_paint(front, tcm, 760, 1050, 650, PAL["kitchen_lamp"], k=.45)
        tin_plate(front, 560, 1150, 160, L, crumbs=True)
        # a mug and a knife on the table
        mug = spline([(850, 1120), (845, 1040), (930, 1040), (925, 1120)], t=.6)
        form(front, mug, "#c8c0b0", light=L, core=.0, ink=7, R=20)
        front.flat(ellipse(887, 1040, 42, 12), "#3a2a22"); front.ink(ellipse(887, 1040, 42, 12), 4)
        front.stroke([(927, 1060), (965, 1075), (925, 1105)], 9, 9, "#b8b0a0", taper=(.05, .05)); front.ink(spline([(927, 1060), (965, 1075), (925, 1105)], closed=False), 3)
        front.stroke([(250, 1200), (420, 1160)], 14, 10, "#c0c4c8", taper=(.1, .3)); front.stroke([(160, 1225), (250, 1200)], 18, 18, "#5a3a22", taper=(.1, .1))
        front.multiply(ellipse(560, 1185, 175, 42), (.4, .3, .3), alpha=.5, blur=12)
        return dict(lamp=an.get("flame", (880, 300)), table=1010, door=(dx0, dy0, dx1, 1120), tin=(1000, 470 - 58 * .35, 58))

    # ---------------------------------------------------------------- TABLE_LOW (21): low across the table top
    def _table_low(self, back, front, L, yard_fn, seed):
        wall = self._wall(back, box_(-20, -20, W + 20, 1200), lamp=(760, 300), seed=seed + 20)
        self._boards_v(back, (-20, 900, W + 20, 1200), 9, "#5a3e2a", seed + 23)
        form(back, box_(-20, 886, W + 20, 910), "#6e4c30", light=L, core=None, ink=6, R=6)
        shade_paint(back, wall, 1 - radial(760, 300, 1250) ** .7, col=(.4, .3, .32), k=.6)
        an = self._shelf(back, 520, W + 20, 420, 30, L, seed + 24, items=True, tin=None, lamp=(760, 420, 60))
        # a window at the far left: night blue, cross bar, a pot of herbs on the sill
        wq = box_(40, 240, 330, 700)
        back.grad(wq, [(0, "#1a2442"), (1, "#3a4c78")], (0, 240), (0, 700))
        tex(back, rast(wq).full(), k=.12, seed=seed + 25, tint=(.95, .97, 1.0))
        back.add(ellipse(120, 330, 40, 40), "#dce4f4", alpha=.6, blur=10)
        frm = D.path_diff(box_(20, 220, 350, 720), wq)
        form(back, frm, "#5a3a24", light=L, core=None, ink=7, R=10)
        form(back, box_(178, 240, 192, 700), "#5a3a24", light=L, core=None, ink=5, R=4)
        form(back, box_(40, 462, 330, 476), "#5a3a24", light=L, core=None, ink=5, R=4)
        form(back, box_(10, 712, 360, 740), "#6e4c30", light=L, core=None, ink=6, R=6)
        pot = spline([(220, 712), (210, 640), (300, 640), (290, 712)], t=.6)
        form(back, pot, "#9a5a3a", light=L, core=.0, ink=6, R=20)
        for i in range(6):
            a = -2.6 + i * .35
            back.stroke([(255, 645), (255 + math.cos(a) * 70, 645 + math.sin(a) * 80)], 9, 3, "#4a6a3a", taper=(.1, .5))
        # the table top: a thin band seen from table height, front face below
        top = [(-80, 1060), (W + 80, 1060), (W + 120, 1250), (-120, 1250)]
        tcm = self._boards_persp(front, top, 9, "#7a5638", seed + 27, vp=(540, 700))
        light_paint(front, tcm, 600, 1080, 600, PAL["kitchen_lamp"], k=.5)
        lip = box_(-20, 1250, W + 20, 1290)
        form(front, lip, "#5a3a24", light=L, core=None, ink=7, R=8)
        apron = box_(-20, 1290, W + 20, H + 20)
        acm = self._boards_v(front, (-20, 1290, W + 20, H + 20), 6, "#4a3222", seed + 28)
        # a drawer with a knob, a hanging checked tea cloth over the edge (blue/white, no text)
        dr = box_(300, 1330, 780, 1560)
        form(front, dr, "#56392a", light=L, core=None, ink=7, R=14)
        form(front, ellipse(540, 1445, 22, 22), "#b88a3a", light=L, core=.0, spec=(.5, 20), ink=5, R=10)
        cl = spline([(820, 1240), (980, 1240), (990, 1520), (930, 1560), (880, 1530), (830, 1560), (810, 1500)], t=.6)
        ccm = form(front, cl, "#e8e2d8", light=L, shade="#8a8a9a", core=.05, ink=7, R=30).full()
        for i in range(5):
            front.flat(box_(820 + i * 36, 1240, 836 + i * 36, 1570), "#6a6a8a", alpha=.55, clip=ccm)
            front.flat(box_(800, 1270 + i * 60, 1000, 1286 + i * 60), "#6a6a8a", alpha=.45, clip=ccm)
        shade_paint(front, acm, np.clip((np.arange(H)[:, None] - 1300) / 500, 0, 1) * np.ones((1, W)), col=(.3, .22, .24), k=.55)
        tex(front, acm, k=.3, seed=seed + 29, octaves=((6, 4, .45), (18, 10, .35), (50, 30, .2)))
        # the stool's legs and rung under the table, his boot toe in the shadow (form in the dark lower frame)
        for (x0, x1) in ((140, 180), (420, 455)):
            leg = poly([(x0, 1560), (x0 + 36, 1560), (x1 + 20, H + 20), (x1 - 16, H + 20)])
            form(front, leg, "#3a2618", light=L, core=None, ink=6, R=8)
        form(front, poly([(150, 1760), (450, 1745), (452, 1772), (152, 1788)]), "#3a2618", light=L, core=None, ink=5, R=6)
        form(front, spline([(620, 1880), (650, 1800), (780, 1790), (860, 1850), (860, 1930), (620, 1930)], t=.6), "#2a2024", light=L, shade="#141012", core=.0, spec=(.2, 20), ink=7, R=30)
        front.add(ellipse(600, 1600, 420, 200), PAL["kitchen_lamp"], alpha=.08, blur=60, clip=acm)
        front.multiply(box_(-20, 1290, W + 20, 1360), (.4, .3, .3), alpha=.6, blur=14)
        return dict(lamp=an.get("flame", (760, 300)), table=1060, table_near=1250)

    # ---------------------------------------------------------------- LARDER_HIGH (23): high in the larder corner
    def _larder_high(self, back, front, L, yard_fn, seed):
        cx = 700           # the corner line
        floor_y = 900
        # the floor boards from high (converging toward the corner), drawn FIRST; the walls go over them
        fcm = self._boards_persp(back, [(cx - 900, floor_y - 60), (cx + 900, floor_y - 60), (W + 600, H + 60), (-700, H + 60)], 11, "#5e4a3e", seed + 33, vp=(cx, floor_y))
        lw = poly([(-20, -20), (cx, -20), (cx, floor_y), (-20, floor_y + 400)])
        rw = poly([(cx, -20), (W + 20, -20), (W + 20, floor_y + 110), (cx, floor_y)])
        base = mix(PAL["kitchen_wall"], PAL["larder_moon"], .45)
        lcm = self._wall(back, lw, lamp=None, seed=seed + 30, base=mix(base, "#2a2638", .35))
        rcm = self._wall(back, rw, lamp=None, seed=seed + 31, base=base)
        back.stroke([(cx, -20), (cx, floor_y)], 5, 5, "#2a2230", alpha=.8, taper=(0, 0))
        back.stroke([(-20, floor_y + 400), (cx, floor_y)], 6, 6, "#2a2230", alpha=.9, taper=(0, 0)); back.stroke([(cx, floor_y), (W + 20, floor_y + 110)], 6, 6, "#2a2230", alpha=.9, taper=(0, 0))
        fcm = fcm * (1 - np.maximum(lcm, rcm))
        # stone courses low on the walls
        for (cm, a0, a1, s) in ((lcm, -20, cx, 0), (rcm, cx, W + 20, 1)):
            r = np.random.default_rng(seed + 40 + s)
            for row in range(4):
                for k in range(8):
                    x = a0 + (a1 - a0) * (k + r.uniform(.05, .3)) / 8
                    yb = (floor_y + (cx - x) * .55 if s == 0 else floor_y + (x - cx) * .29) - 60 - row * 58
                    back.ink(spline([(x, yb), (x + 70, yb - 4), (x + 74, yb + 46), (x + 2, yb + 50)], t=.5), 3, "#2a2230", alpha=.35, clip=cm)
        # the slit window on the right wall with the moon behind it
        sw = poly([(820, 250), (880, 256), (880, 470), (820, 462)])
        back.grad(sw, [(0, "#cfd8ee"), (1, "#7a8ab8")], (0, 250), (0, 470))
        back.add(ellipse(850, 300, 24, 24), "#ffffff", alpha=.8, blur=6)
        form(back, D.path_diff(poly([(800, 230), (900, 238), (900, 492), (800, 482)]), sw), "#5a5260", light=L, core=None, ink=6, R=8)
        # shelves on the left wall in shadow: jars, a sack
        for i, y in enumerate((300, 520)):
            sh = poly([(60, y + 20 + (cx - 60) * 0), (cx - 20, y), (cx - 20, y + 20), (60, y + 46)])
            form(back, sh, "#5a4030", light=L, core=None, ink=6, R=4)
            r = np.random.default_rng(seed + 60 + i)
            for k in range(4):
                xx = 120 + k * 140 + r.uniform(-20, 20); h = r.uniform(80, 130); w = h * .6
                yy = y + 18 + (cx - xx) * 0 - 2
                jar = spline([(xx - w * .4, yy), (xx - w * .5, yy - h * .5), (xx - w * .3, yy - h), (xx + w * .3, yy - h), (xx + w * .5, yy - h * .5), (xx + w * .4, yy)], t=.7)
                form(back, jar, ["#6a5a4a", "#4a5a5a", "#7a5a40", "#5a4a5a"][k], light=L, core=.0, spec=(.25, 20), ink=6, R=w * .3)
                back.flat(ellipse(xx, yy - h, w * .32, w * .1), "#d8c8a8"); back.ink(ellipse(xx, yy - h, w * .32, w * .1), 3)
        sack = spline([(90, 880), (70, 760), (110, 690), (150, 700), (190, 650), (240, 700), (260, 860), (240, 900)], t=.7)
        form(back, sack, "#a8946a", light=L, shade="#5a4a3a", core=.05, ink=7, R=40)
        tex(back, rast(sack).full(), k=.18, seed=seed + 70)
        # the moon shaft: a pale wedge from the slit down-left across the floor (the light pass adds rays too)
        shaft = poly([(820, 262), (880, 268), (640, 1500), (300, 1460)])
        back.add(shaft, PAL["larder_moon"], alpha=.18, blur=30)
        patch = poly([(330, 1400), (470, 1380), (600, 1590), (440, 1615)])
        back.add(patch, "#b8c8e8", alpha=.4, blur=5, clip=fcm)
        # the warm spill from the kitchen door (off frame, bottom right)
        shade_paint(back, fcm, np.clip((np.arange(H)[:, None] - 1000) / 900, 0, 1) * np.ones((1, W)), col=(.3, .26, .34), k=.45)
        light_paint(back, fcm, 1100, 1700, 600, PAL["kitchen_lamp"], k=.3)
        shade_paint(back, np.maximum(lcm, rcm), np.clip(1 - radial(850, 360, 1100), 0, 1), col=(.3, .28, .38), k=.45)
        # front: a broom leaning in the near left, a basket of potatoes at the bottom right (out of the band? the band holds floor)
        br = poly([(40, 1100), (56, 1100), (130, 1900), (114, 1900)])
        form(front, br, "#7a5a3a", light=L, core=None, ink=6, R=4)
        bh = spline([(80, 1700), (190, 1660), (230, 1940), (40, 1960)], t=.6)
        form(front, bh, "#b89a5a", light=L, shade="#6a5230", core=.0, ink=7, R=30)
        grain_lines(front, rast(bh).full(), (40, 1660, 230, 1960), 8, "#6a5030", seed=seed, vertical=True, alpha=.6)
        return dict(lamp=(1100, 1600), moon=(850, 330), floor=floor_y, corner=cx)


# ====================================================================== the rain: live layers (drawn per frame, cheap)
_RAIN = {}
def _streak_tile(n, seed, ang, ln, w, col, alpha, size=(1080, 1920)):
    k = (n, seed, ang, ln, w, col, alpha)
    if k in _RAIN: return _RAIN[k]
    sf = skia.Surface(size[0], size[1]); c = sf.getCanvas(); c.clear(0)
    r = np.random.default_rng(seed)
    dx, dy = math.sin(math.radians(ang)), math.cos(math.radians(ang))
    for _ in range(n):
        x, y = r.uniform(-100, size[0] + 100), r.uniform(0, size[1]); l = ln * r.uniform(.6, 1.3); a = alpha * r.uniform(.35, 1.0)
        p = skia.Paint(AntiAlias=True, StrokeWidth=w * r.uniform(.6, 1.3), StrokeCap=skia.Paint.kRound_Cap,
                       Shader=skia.GradientShader.MakeLinear([skia.Point(x, y), skia.Point(x + dx * l, y + dy * l)],
                                                              [skia.Color4f(col[0], col[1], col[2], 0).toColor(), skia.Color4f(col[0], col[1], col[2], a).toColor()]))
        for oy in (0, -size[1], size[1]):
            c.drawLine(x, y + oy, x + dx * l, y + dy * l + oy, p)
    _RAIN[k] = sf.makeImageSnapshot()
    return _RAIN[k]

def rain(c, f, layers=((260, 1, 10, 70, 2.2, (.86, .9, 1.0), .5, 34), (120, 2, 10, 120, 3.4, (.9, .94, 1.0), .55, 58), (40, 3, 10, 200, 5.0, (.95, .97, 1.0), .5, 90)),
         box=None, alpha=1.0, lit=None):
    """rain streaks: three depths (n, seed, angle, length, width, colour, alpha, speed px/frame), each a tile scrolled down per frame.
    lit=(x, y, r, col) tints the streaks near a light (the lamp in the rain curtain)."""
    c.save()
    if box is not None: c.clipRect(skia.Rect.MakeLTRB(*box))
    for (n, seed, ang, ln, w, col, a, sp) in layers:
        img = _streak_tile(n, seed, ang, ln, w, col, a)
        oy = (f * sp) % H; ox = -oy * math.tan(math.radians(ang))
        ox = ox % W
        pt = skia.Paint(Alphaf=alpha)
        for ix in (-W, 0):
            for iy in (-H, 0):
                c.drawImage(img, ox + ix, oy + iy, LIN, pt)
    if lit is not None:
        x, y, r, col = lit
        p = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kPlus,
                       Shader=skia.GradientShader.MakeRadial(skia.Point(x, y), r, [skia.Color4f(col[0], col[1], col[2], .22 * alpha).toColor(), skia.Color4f(0, 0, 0, 0).toColor()]))
        c.drawRect(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), p)
    c.restore()

def rings(c, f, spots, period=40, col=(.86, .92, 1.0), alpha=.6, seed=0, flat=.32):
    """rain rings spreading in puddles: spots [(x, y, rx_max)]; each spot restarts a ring every `period` frames, phase random"""
    r = np.random.default_rng(seed)
    for (x, y, rm) in spots:
        ph = r.uniform(0, period); jx, jy = r.uniform(-.3, .3) * rm, r.uniform(-.3, .3) * rm * flat
        for k in range(2):
            t = (((f + ph + k * period / 2) % period) / period)
            rr = 4 + rm * t; a = alpha * (1 - t) ** 1.3
            if a < .02: continue
            p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=max(1.0, 3.0 * (1 - t) + 1), Color=skia.Color4f(col[0], col[1], col[2], a))
            c.drawOval(skia.Rect.MakeXYWH(x + jx - rr, y + jy - rr * flat, 2 * rr, 2 * rr * flat), p)

def splashes(c, f, box, n=30, seed=0, col=(.9, .94, 1.0), alpha=.6, per=14):
    """tiny splash crowns where drops hit the ground in box"""
    x0, y0, x1, y1 = box; r = np.random.default_rng(seed)
    for i in range(n):
        ph = r.integers(0, per * 3); cyc = (f + ph) // per
        rr = np.random.default_rng(seed * 1000 + i * 37 + int(cyc))
        x, y = rr.uniform(x0, x1), rr.uniform(y0, y1); t = ((f + ph) % per) / per
        if t > .5: continue
        a = alpha * (1 - t * 2); s = 3 + 9 * t
        p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.6, Color=skia.Color4f(col[0], col[1], col[2], a))
        c.drawOval(skia.Rect.MakeXYWH(x - s, y - s * .3, 2 * s, s * .6), p)
        for dx in (-1, 0, 1):
            c.drawLine(x + dx * s * .5, y - s * .2, x + dx * s * .9, y - s * (.9 - abs(dx) * .3), p)

def drops(c, f, pts, period=50, col=(.92, .96, 1.0), alpha=.85, fall=120, seed=0):
    """single drops falling from points (the cap's peak, the ear tip, the eave): a bead that grows, falls `fall` px and fades"""
    r = np.random.default_rng(seed)
    for (x, y) in pts:
        ph = r.uniform(0, period); t = ((f + ph) % period) / period
        if t < .55:
            s = 3 + 5 * (t / .55); yy = y
        else:
            u = (t - .55) / .45; s = 7; yy = y + fall * u * u
        a = alpha * (1 if t < .9 else (1 - (t - .9) / .1))
        p = skia.Paint(AntiAlias=True, Color=skia.Color4f(col[0], col[1], col[2], a))
        c.drawOval(skia.Rect.MakeXYWH(x - s * .7, yy - s, s * 1.4, s * 1.9), p)
        c.drawCircle(x - s * .2, yy - s * .3, s * .3, skia.Paint(AntiAlias=True, Color=skia.Color4f(1, 1, 1, a)))


# ====================================================================== the memory treatment (29-31)
def memory_pass(img, t, vig=.55, bloom=.25, grey=None, keep=.5):
    """img float RGB (a finished picture). The memory look: soft vignette into a dark warm-grey edge, a faint bloom, and the colour
    DRAINING to grey with t (0 vivid -> 1 grey). The drain is fitted in LINEAR light: the mean linear luminance stays >= keep of the
    start (no flash, crow lesson), and it is greyed out, never erased (fact sheet row 5)."""
    x = np.clip(img, 0, 1).astype(np.float32)
    lin = np.power(x, 2.2)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.hypot((xx - W / 2) / (W * .62), (yy - H * .46) / (H * .58))
    v = np.clip((d - .55) / .5, 0, 1) ** 1.4
    v = cv2.GaussianBlur(v, (0, 0), 20)
    # soft edges: the picture blurs toward the frame edge
    bl = cv2.GaussianBlur(lin, (0, 0), 9)
    lin = lin * (1 - v[..., None] * .85) + bl * (v[..., None] * .85)
    # bloom
    hi = np.clip(lin - .35, 0, 1); lin = lin + cv2.GaussianBlur(hi, (0, 0), 28) * bloom
    # the drain: chroma to zero, a cool grey tint, contrast down a little, brightness kept
    L0 = float((lin @ np.float32([.2126, .7152, .0722])).mean())
    e = ease(t)
    lum = (lin @ np.float32([.2126, .7152, .0722]))[..., None]
    g = C3(grey or PAL["memory_grey"]); g = g / (g @ np.float32([.2126, .7152, .0722]))
    gl = lum * np.power(g, 2.2) ** .25
    lin = lin * (1 - e) + gl * e
    lin = lin * (1 - .12 * e) + lum * .12 * e * np.clip(lum / .05, 0, 1)     # contrast eased a little, never lifting the blacks
    L1 = float((lin @ np.float32([.2126, .7152, .0722])).mean())
    if L1 < keep * L0: lin = lin * (keep * L0 / max(L1, 1e-6))
    # the vignette into a dark warm grey (memory edge)
    vc = np.power(C3("#141012"), 2.2)
    lin = lin * (1 - v[..., None] * vig) + vc * v[..., None] * vig
    out = np.clip(np.power(np.clip(lin, 0, 1), 1 / 2.2), 0, 1).astype(np.float32)
    return deep_black(out, .03)          # the blur and the grey lift the ink: set the black level again (GRADE-01)


# ====================================================================== the thought bubble (32-34)
def bubble_path(cx, cy, rx, ry, lobes=9, seed=5):
    """a cartoon cloud bubble: an ellipse of round lobes, soft and even"""
    r = np.random.default_rng(seed); p = None
    for i in range(lobes):
        a = 2 * math.pi * i / lobes + r.uniform(-.08, .08)
        lr = min(rx, ry) * r.uniform(.42, .52)
        e = ellipse(cx + math.cos(a) * (rx - lr * .55), cy + math.sin(a) * (ry - lr * .55), lr, lr)
        p = e if p is None else D.path_union(p, e)
    return D.path_union(p, ellipse(cx, cy, rx * .82, ry * .8))

def thought_dot(pl, x, y, r, L=(-.3, -.5, .8), ink=5):
    """one white cartoon thought dot (soft shade, warm ink)"""
    return form(pl, ellipse(x, y, r, r * .92), "#fbf6ee", light=L, shade="#c8bcc8", core=-.2, grad=.4, ink=ink, R=r * .6)

def thought_bubble(pl, cx, cy, rx, ry, picture=None, L=(-.3, -.5, .8), ink=9, glow="#ffd890"):
    """the bubble: a white cloud with a soft violet-grey shade, a warm inner glow; `picture` (float RGB + alpha, full frame) is set
    into an inner oval (the warm memory of evening 3), its edge softened. Returns the bubble's Mask."""
    path = bubble_path(cx, cy, rx, ry)
    m = form(pl, path, "#fbf4e8", light=L, shade="#d8c8cc", core=-.35, grad=.35, ink=ink, R=min(rx, ry) * .3)
    mf = m.full()      # the cloud keeps a soft warm-to-cool turn and a little paint (a flat white fails the flat gate)
    pl.grad(path, [(0, "#fff6e4"), (.55, "#f1e6ee"), (1, "#d4cce0")], (cx - rx * .4, cy - ry), (cx + rx * .3, cy + ry), alpha=.55, clip=mf)
    tex(pl, mf, k=.07, seed=int(cx + cy))
    if picture is not None:
        rgb, a = picture
        win = rast(ellipse(cx, cy, rx * .74, ry * .7)).full()
        win = cv2.GaussianBlur(win, (0, 0), 6) * np.clip(a, 0, 1)
        pl.rgb[:] = pl.rgb * (1 - win[..., None]) + rgb * win[..., None]
        pl.add(ellipse(cx, cy, rx * .74, ry * .7), glow, alpha=.12, blur=30, clip=m.full())
        pl.ink(ellipse(cx, cy, rx * .75, ry * .71), 3, "#d8b890", alpha=.6)
    return m


# ====================================================================== the evening-3 steak picture for the bubble (stand-in props)
def steak_picture_standin(pl, cx, cy, s, L=(-.3, -.6, .7)):
    """PREVIEW stand-in until A's cloth / bowl('steak') / basin(lifted=1) exist: the steak steaming on the blue-check cloth under the
    lifted basin, lit gold. s = picture half-width."""
    bg = box_(cx - s * 1.3, cy - s, cx + s * 1.3, cy + s)
    pl.grad(bg, [(0, "#8a4a3a"), (.5, "#e09048"), (1, "#6a3a30")], (cx, cy - s), (cx, cy + s))
    pl.add(ellipse(cx, cy - s * .2, s * .9, s * .6), "#ffd890", alpha=.6, blur=s * .25)
    cl = poly([(cx - s * 1.3, cy + s * .2), (cx + s * 1.3, cy + s * .1), (cx + s * 1.4, cy + s), (cx - s * 1.4, cy + s)])
    cm = pl.flat(cl, PAL["cloth_white"]).full()
    for i in range(-8, 9):
        pl.flat(poly([(cx + i * s * .16, cy + s * .15), (cx + i * s * .16 + s * .07, cy + s * .15), (cx + i * s * .2 + s * .09, cy + s), (cx + i * s * .2, cy + s)]), PAL["cloth_blue"], alpha=.75, clip=cm)
    for j in range(4):
        y = cy + s * .22 + j * s * .2
        pl.flat(box_(cx - s * 1.4, y, cx + s * 1.4, y + s * .07 + j * 4), PAL["cloth_blue"], alpha=.6, clip=cm)
    form(pl, ellipse(cx, cy + s * .42, s * .62, s * .2), PAL["bowl_enamel"], light=L, core=-.2, ink=5, R=10)
    pl.ink(ellipse(cx, cy + s * .38, s * .6, s * .17), 5, PAL["bowl_rim"])
    st = spline([(cx - s * .42, cy + s * .38), (cx - s * .35, cy + s * .2), (cx + s * .1, cy + s * .16), (cx + s * .45, cy + s * .26), (cx + s * .4, cy + s * .44), (cx - s * .1, cy + s * .48)], t=.8)
    m = form(pl, st, "#8a3a2a", light=L, shade="#4a1a14", core=.1, spec=(.35, 20), ink=5, R=20)
    pl.stroke([(cx - s * .3, cy + s * .24), (cx + s * .35, cy + s * .3)], 7, 5, PAL["meat_fat"], alpha=.8, clip=m.full())
    for k in range(3):
        pl.stroke([(cx - s * .2 + k * s * .2, cy + s * .12), (cx - s * .28 + k * s * .2, cy - s * .15), (cx - s * .16 + k * s * .2, cy - s * .4)], 12, 4, PAL["steam"], alpha=.7, blur=3, taper=(.2, .6))
    ba = spline([(cx + s * .1, cy - s * .35), (cx + s * .3, cy - s * .85), (cx + s * .95, cy - s * .9), (cx + s * 1.2, cy - s * .45), (cx + s * .65, cy - s * .2)], t=.8)
    form(pl, ba, PAL["basin"], light=L, shade=PAL["basin_sh"], core=-.1, env=(PAL["basin_hi"], PAL["basin"], PAL["basin_sh"]), spec=(.5, 30), ink=5, R=s * .3)
    return bg
