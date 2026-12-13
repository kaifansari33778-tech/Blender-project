"""cast_B.py - Artist B's own helpers for lizard_chicken (shots 4-7, 9, 11, 14-18, 22-27, 31-32). OWNER: Artist B.
Everything drawn (the lizard, the hens, the frog, THE ROCK, the piles, RiverWorld) comes from build/lizard_cast.py (Artist A, READ ONLY).
This file holds only B's pipeline (from friends cast_B): finish with ONE fixed grade + toe + keep, black level, neutral darks, bake
(kept in build/cache_B/ keyed on lizard_cast.py + depthlight.py + this file + the shot's functions), and small drawn-detail helpers
(stars, ripples, reeds, ferns, sand strokes). NO noise, NO mottle paint: flat areas are broken with drawn detail only."""
import sys, os, math, json, hashlib, inspect
import numpy as np, cv2, skia

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
KIT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(HERE))), "agents", "artist", "kit")
if KIT not in sys.path: sys.path.insert(0, KIT)
import depthlight as D
from depthlight import ellipse, spline, poly, rast, mix, Mask
import lizard_cast as MC

W, H = 1080, 1920
INK = MC.INK
CACHE = os.path.join(HERE, "cache_B")
KEEP = MC.Keeper(CACHE, "b1", files=[os.path.abspath(__file__)])
PAL = MC.PAL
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


def _rng(seed): return np.random.default_rng(abs(int(seed)))

# ====================================================================== small helpers
def ease(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def ease_out(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def ease_in(t): t = max(0.0, min(1.0, t)); return t ** 3
def lerp(a, b, t): return a + (b - a) * t
def C3(c): return np.array(D.C(c), np.float32)
def box_(x0, y0, x1, y1): return poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])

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
    r = _rng(seed)
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy) + 1e-6
    nx, ny = -dy / L, dx / L; b = r.uniform(-bow, bow)
    pl.stroke([p0, (mx + nx * b, my + ny * b), p1], w * r.uniform(.85, 1.1), w * r.uniform(.7, 1.0), col, alpha=alpha, clip=clip, taper=(.08, .08))

def grain_lines(pl, clip, box, n, col, seed=0, vertical=False, alpha=.3, w=(1.5, 3.5)):
    """wood grain strokes in a board"""
    r = _rng(seed); x0, y0, x1, y1 = box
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
    img = MC.light_pass(img, Lp, occl)
    if prm is None: prm = MC.grade_clamp(MC.grade_params(img, median))
    img = MC.grade_fixed(img, prm)
    img = MC.warm_darks(img, Lp.get("warm", .05))
    lum = D.lum(img)[..., None]; img = np.clip(lum + (img - lum) * chroma, 0, 1)
    for (pl_, k) in keep:
        vis = pl_.a.copy(); after = False
        for (q, _) in layers:
            if q is pl_: after = True; continue
            if after: vis = vis * (1 - np.clip(q.a, 0, 1))
        img = MC.keep_mix(img, painted, vis, keep=k, prm=prm)
    img = toe_curve(img, toe)
    img = D.soften(img, .3, 1.0)
    return img, prm

def lit(glows=(), core=(), haze=(), rays=None, bloom=(.8, .3, (1, .86, .66)), vig=.16, sat=.97, motes=None, vig_col=(.08, .07, .1), warm=.05):
    Lp = dict(glow=list(glows), core=list(core), haze=list(haze), bloom=bloom, vig=vig, sat=sat, vig_col=vig_col, warm=warm)
    if rays: Lp["rays"] = rays
    if motes: Lp["motes"] = motes
    return Lp

def sprite(img, a, pad=3):
    return MC.sprite_of(img, np.clip(a, 0, 1), pad)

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
    w = np.clip(np.clip(1 - y / knee, 0, 1) ** 1.5 * k, 0, 1)[..., None]
    return (img * (1 - w) + y[..., None] * w).astype(np.float32)

def bake(name, builder, jobs, median=34.0, fixed=None, toe=(.16, 1.2, .03), deps=(), v=1, deep=True, neutral=0.0, deep_each=False, post=None, lift=None):
    """jobs: [(builder kwargs, {key: 'full' | (plane tag, None | box, [tags in front])})]; the FIRST job is the grade reference.
    builder(**kw) -> (layers, Lp, occl, planes{tag: Plane}, keep[(tag, k)]). Returns {key: (skia image, (x0, y0))}, all kept."""
    deps = tuple(deps) + (builder,)
    src = hashlib.sha1("".join(MC._deep_src(d) for d in deps).encode()).hexdigest()[:12]
    meta = dict(prm=None)
    def run_all():
        out = {}; prm = list(fixed) if fixed else None; bk = None
        for kw, ex in jobs:
            layers, Lp, occl, planes, keep = builder(**kw)
            img, prm2 = finish(layers, Lp, prm, median=median, occl=occl, toe=toe, keep=[(planes[t], k) for t, k in keep if t in planes])
            if deep:   # (fish GRADE-01) one per-channel black level for the whole shot, measured on the reference state
                if bk is None:
                    bk = black_level(img, deep); print("bake %s black level %s" % (name, np.round(bk, 3)))
                # deep_each: a light change baked as states (the door flooding open, the blaze) lifts the inks with it; each
                # state then takes its own black level ON TOP of the shot's (never shallower), so the inks stay at the floor
                img = apply_black(img, np.maximum(bk, black_level(img, deep)) if deep_each else bk)
            img = neutral_darks(img, neutral)
            if post is not None: img = post(kw, img, occl, planes)
            if lift: img = lift_rows(img, lift)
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
        res[k] = KEEP.kept("%s_%s" % (name, k), fn, src, v, repr(jobs), repr(fixed), repr(toe), median, deep, neutral, deep_each)
    return res

def lift_rows(img, lifts):
    """(y0, y1, rgb hex, k): a soft additive lift of a dark band in the shot's own shade colour (no black edge rows)"""
    yy = np.arange(img.shape[0], dtype=np.float32)[:, None, None]
    for y0, y1, col, k in lifts:
        t = np.clip(np.minimum(yy - y0, y1 - yy) / max(1.0, (y1 - y0) * .25), 0, 1)
        img = img + C3(col)[None, None, :] * t * k * np.clip(1 - D.lum(img)[..., None] / .25, 0, 1)
    return np.clip(img, 0, 1).astype(np.float32)

def put(c, item, dx=0.0, dy=0.0, alpha=1.0, scale=1.0, about=None, rot=0.0):
    MC.put(c, item, dx, dy, alpha, scale, about, rot)




# ====================================================================== DRAWN detail (never noise): breaks flat fields with real marks
def stars(pl, box, n, seed=0, col="#e8eefc", r=(1.6, 4.2), clip=None, twinkle=.25):
    """night stars: dots of several sizes, a few with a soft cross; drawn, not grain (>= 3 px each)"""
    g = _rng(seed); x0, y0, x1, y1 = box
    for i in range(n):
        x, y = g.uniform(x0, x1), g.uniform(y0, y1); rr = g.uniform(*r) * (1.0 + (g.random() < .12) * 1.2)
        pl.flat(ellipse(x, y, rr, rr), col, alpha=g.uniform(.55, 1.0), clip=clip)
        if rr > 4.5 and g.random() < twinkle * 3:
            pl.add(ellipse(x, y, rr * 2.2, rr * 2.2), col, alpha=.12, blur=2, clip=clip)

def moon(pl, x, y, r, col=None, halo=(2.6, .35), clip=None, craters=True):
    """the moon disc with drawn craters and two halo rings (moon haze)"""
    col = col or PAL["moon"]
    for k_, a_ in ((halo[0] * 1.8, halo[1] * .35), (halo[0], halo[1])):
        pl.add(ellipse(x, y, r * k_, r * k_), PAL["moon_rim"], alpha=a_, blur=r * .9, clip=clip)
    pl.flat(ellipse(x, y, r, r), col, clip=clip)
    if craters:
        g = _rng(7)
        for i in range(6):
            a, d = g.uniform(0, 6.28), g.uniform(0, .62) * r; cr = g.uniform(.08, .2) * r
            pl.flat(ellipse(x + math.cos(a) * d, y + math.sin(a) * d, cr, cr * .85), "#d4d8d0", alpha=.55, clip=clip)

def ripples(pl, box, n, col, seed=0, w=(2.5, 6.0), ln=(40, 160), alpha=(.35, .8), clip=None, persp=True):
    """water ripple strokes: short horizontal tapered arcs, longer and wider toward the lens (y down)"""
    g = _rng(seed); x0, y0, x1, y1 = box
    for i in range(n):
        y = g.uniform(y0, y1); t = (y - y0) / max(1.0, y1 - y0) if persp else .5
        L_ = g.uniform(*ln) * (.5 + t); x = g.uniform(x0 - 20, x1 + 20); b = g.uniform(1, 5) * (1 + t)
        pl.stroke([(x - L_ / 2, y), (x, y - b), (x + L_ / 2, y)], g.uniform(*w) * (.6 + t * .8), None, col,
                  alpha=g.uniform(*alpha), clip=clip, taper=(.3, .3))

def reed(pl, x, y, h, lean, col, w=7, seed=0, clip=None, head=True):
    """one reed: a tapered curved blade, sometimes with a seed head"""
    g = _rng(seed)
    pts = [(x, y), (x + lean * .3, y - h * .5), (x + lean, y - h)]
    pl.stroke(pts, w, w * .25, col, clip=clip, taper=(.0, .6))
    if head and g.random() < .45:
        hx, hy = x + lean * .95, y - h * .95
        pl.flat(ellipse(hx, hy + h * .06, w * .9, h * .07, rot=math.degrees(math.atan2(lean, h))), mix(col, "#5a3a20", .5), clip=clip)

def reeds(pl, box, n, cols, seed=0, h=(120, 320), w=(5, 10), clip=None):
    g = _rng(seed); x0, y0, x1, y1 = box
    for i in range(n):
        x = g.uniform(x0, x1); y = g.uniform(y0, y1)
        reed(pl, x, y, g.uniform(*h), g.uniform(-60, 60), cols[i % len(cols)], g.uniform(*w), seed + i, clip)

def fern(pl, x, y, ln, ang, col, lit=None, w=9, seed=0, clip=None, n=11, droop=.25):
    """a fern frond: a curved rachis with paired tapered leaflets, drawn"""
    g = _rng(seed); a = math.radians(ang); lit = lit or mix(col, "#e8f0a0", .35)
    pts = []
    for i in range(n + 1):
        t = i / n; aa = a + droop * t * t * (1 if math.cos(a) >= 0 else -1)
        pts.append((x + math.cos(aa) * ln * t, y - math.sin(aa) * ln * t + droop * ln * t * t * .6))
    pl.stroke(pts, w * .5, w * .15, mix(col, "#1a2410", .4), clip=clip, taper=(0, .5))
    for i in range(1, n):
        px, py = pts[i]; qx, qy = pts[i + 1]; d = math.atan2(qy - py, qx - px); t = i / n
        ll = ln * .26 * (1 - t * .75) * g.uniform(.85, 1.1)
        for s in (-1, 1):
            e = d + s * 1.05
            tip = (px + math.cos(e) * ll, py + math.sin(e) * ll + ll * .18)
            mid = (px + math.cos(e) * ll * .5 + math.cos(d) * ll * .12, py + math.sin(e) * ll * .5 + math.sin(d) * ll * .12)
            pl.stroke([(px, py), mid, tip], w * (1 - t * .5), w * .1, col if s < 0 else lit, clip=clip, taper=(.05, .7))

def sand_strokes(pl, box, n, col, seed=0, w=(2, 4.5), ln=(14, 46), alpha=(.25, .55), clip=None):
    """wind and foot marks in sand / earth / mud: short drawn dashes and small pebbles, bigger toward the lens"""
    g = _rng(seed); x0, y0, x1, y1 = box
    for i in range(n):
        x, y = g.uniform(x0, x1), g.uniform(y0, y1); t = (y - y0) / max(1.0, y1 - y0)
        if g.random() < .3:
            r_ = g.uniform(2.5, 7) * (.6 + t); pl.flat(ellipse(x, y, r_ * 1.3, r_), col, alpha=g.uniform(*alpha), clip=clip)
        else:
            L_ = g.uniform(*ln) * (.6 + t); a = g.uniform(-.35, .35)
            pl.stroke([(x, y), (x + math.cos(a) * L_, y + math.sin(a) * L_)], g.uniform(*w) * (.6 + t), None, col,
                      alpha=g.uniform(*alpha), clip=clip, taper=(.3, .3))

def footprint(pl, x, y, s, ang, col, alpha=.6, clip=None):
    """a hen's three-toed print"""
    a = math.radians(ang)
    for d in (-.5, 0, .5):
        e = a + d
        pl.stroke([(x, y), (x + math.cos(e) * s, y - math.sin(e) * s * .5)], s * .16, s * .08, col, alpha=alpha, clip=clip, taper=(0, .4))
    pl.stroke([(x, y), (x - math.cos(a) * s * .45, y + math.sin(a) * s * .22)], s * .14, s * .08, col, alpha=alpha, clip=clip)

def bark(pl, shape_clip, box, n, col, seed=0, w=(3, 7), vertical=False, alpha=(.35, .7)):
    """log bark: long wavy grain strokes plus knots, clipped to the log"""
    g = _rng(seed); x0, y0, x1, y1 = box
    for i in range(n):
        if vertical:
            x = g.uniform(x0, x1); pts = [(x + g.uniform(-6, 6), y0 + (y1 - y0) * k / 4) for k in range(5)]
        else:
            y = g.uniform(y0, y1); xa = g.uniform(x0, x1 - 60); L_ = g.uniform(80, 340)
            pts = [(xa + L_ * k / 4, y + g.uniform(-4, 4)) for k in range(5)]
        pl.stroke(pts, g.uniform(*w), None, col, alpha=g.uniform(*alpha), clip=shape_clip, taper=(.25, .25))
    for i in range(max(1, n // 8)):
        kx, ky = g.uniform(x0, x1), g.uniform(y0, y1); kr = g.uniform(8, 20)
        pl.ink(ellipse(kx, ky, kr * 1.6, kr), 3.5, col, alpha=.7, clip=shape_clip)

def hyacinth(pl, x, y, s, col=None, flower=True, seed=0, clip=None, L=(-.4, -.7, .6)):
    """a water hyacinth rosette: 4-6 round glossy leaves, sometimes a lilac flower spike"""
    g = _rng(seed); col = col or PAL["hyacinth"]
    for i in range(g.integers(4, 7)):
        a = g.uniform(0, 6.28); d = s * g.uniform(.2, .55)
        cx, cy = x + math.cos(a) * d, y - abs(math.sin(a)) * d * .45
        form(pl, ellipse(cx, cy, s * .42, s * .3, rot=math.degrees(a)), col, light=L, core=.15, ink=3.5)
    if flower and g.random() < .6:
        for k in range(5):
            pl.flat(ellipse(x + g.uniform(-6, 6), y - s * .7 - k * s * .16, s * .13, s * .11), PAL["hyacinth_flower"], clip=clip)

def bamboo(pl, x, y0, y1, w, col, sh, seed=0, clip=None, lean=0.0, leaves=True):
    """one bamboo culm: segments with node rings, a shade side, a few leaf sprays"""
    g = _rng(seed); n = max(2, int((y1 - y0) / (w * 3.2)))
    for i in range(n):
        a, b = y0 + (y1 - y0) * i / n, y0 + (y1 - y0) * (i + 1) / n
        xa, xb = x + lean * (a - y0), x + lean * (b - y0)
        seg = poly([(xa - w / 2, a + 3), (xa + w / 2, a + 3), (xb + w / 2, b - 3), (xb - w / 2, b - 3)])
        pl.flat(seg, col, clip=clip)
        pl.flat(poly([(xa + w * .1, a + 3), (xa + w / 2, a + 3), (xb + w / 2, b - 3), (xb + w * .1, b - 3)]), sh, clip=clip)
        pl.stroke([(xb - w * .62, b), (xb + w * .62, b)], w * .16, None, mix(sh, "#000000", .3), clip=clip)
        if leaves and g.random() < .35:
            s_ = 1 if g.random() < .5 else -1
            for k in range(3):
                L_ = w * g.uniform(3, 5.5); aa = math.radians(g.uniform(10, 50)) * s_
                tip = (xb + s_ * L_ * math.cos(aa * .5), b + L_ * .25 + k * w * .5)
                pl.stroke([(xb, b), ((xb + tip[0]) / 2, b - w * .4 + k * w * .3), tip], w * .55, w * .05, sh, clip=clip, taper=(0, .8))

def night_sky(pl, moon_xy=(760, 420), moon_r=70, seed=0, top=None, low=None, n_stars=120, box=(0, 0, W, 1100)):
    """the blue night sky (never flat black): a vertical blue-violet ramp, moon with haze rings, stars"""
    top = top or PAL["night_blue"]; low = low or mix(PAL["night_violet"], "#6a6a90", .35)
    x0, y0, x1, y1 = box
    pl.grad(box_(x0, y0, x1, y1), [(0, mix(top, "#000010", .25)), (.6, top), (1, low)], (0, y0), (0, y1))
    stars(pl, (x0, y0, x1, y1 * .85), n_stars, seed)
    if moon_xy: moon(pl, moon_xy[0], moon_xy[1], moon_r)


def sun_streaks(img, occl, seed=0, col=(.86, .74, .58), n=9, alpha=.5, thr=.93):
    """(flat gate, drawn) thin tapered cloud streaks laid across a blown sun bloom, behind the figures: found as the bright sky blob"""
    y = img @ np.float32([.2126, .7152, .0722])
    m = ((y > thr) & (occl < .3)).astype(np.uint8)
    n_, cc, st, cen = cv2.connectedComponentsWithStats(m, connectivity=4)
    if n_ < 2: return img
    i = 1 + int(st[1:, cv2.CC_STAT_AREA].argmax())
    x0, y0, w_, h_ = [int(v) for v in st[i, :4]]
    g = np.random.default_rng(seed); cl = np.zeros(img.shape[:2], np.float32)
    for k in range(n):
        cy = y0 + (k + g.uniform(.2, .8)) / n * h_ * 1.2 - h_ * .1
        cx = x0 + w_ * g.uniform(.2, .8); ln = w_ * g.uniform(.5, 1.1); th = g.uniform(5, 14)
        cv2.ellipse(cl, (int(cx), int(cy)), (int(ln / 2), int(th / 2)), g.uniform(-3, 3), 0, 360, g.uniform(.5, 1.0), -1, cv2.LINE_AA)
    cl = cv2.GaussianBlur(cl, (0, 0), 1.2) * alpha * np.clip(1 - occl * 2, 0, 1)
    return (img * (1 - cl[..., None]) + np.float32(col) * cl[..., None]).astype(np.float32)

def ink_moon(img, a, col=(.2, .24, .36), k=.6, thr=.09, axis=0):
    """(flat gate) the heavy outline of a big near figure catches the moon: its ink (luma < thr where the plane a > 0) lifts toward a cool
    grey, strongest at the top of the frame, none at the bottom; one continuous light gradient, no texture"""
    y = img @ np.float32([.2126, .7152, .0722])
    ring = cv2.dilate((a > .3).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32)
    n_ = img.shape[axis]; ramp = np.clip(1 - np.arange(n_, dtype=np.float32) / n_, 0, 1) ** 1.2
    ramp = ramp[:, None] if axis == 0 else ramp[None, :]
    w = (np.clip(1 - y / thr, 0, 1) > 0).astype(np.float32) * ring * ramp * k
    w = cv2.GaussianBlur(w, (0, 0), 1.0)[..., None]
    return (img * (1 - w) + np.float32(col) * w).astype(np.float32)
