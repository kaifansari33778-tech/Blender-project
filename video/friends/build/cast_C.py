"""cast_C.py - Artist C's own places and props for friends (shots 7-8, 27-41, 43-44). OWNER: Artist C.

People come ONLY from Artist A's shared cast (friends_cast.py, read-only); the bus shelter from B's cast_B.py (read-only). This file paints
the places only C's shots use, in 2D at C's own shot cameras, in the shared PAL colours (genius/old_mountain rule: painted sets for close
shots), as depthlight planes (premultiplied RGB + alpha, 1080x1920) with a light rig for friends_cast.light_pass:
  curb(...)           7  the club door's pink-purple glow on a wet street at 4 a.m., Max's small hatchback with the driver's window down
  car_in(tod, ...)    8, 32  inside the car from the open passenger door: roof lining, windshield, dash (clock 4:00 at night), driver's window
  car_profile()      33  close on the driver's side: the driver's window with the winter street sliding past
  car_high()         34  high between the seats: dash and windshield light at the top, the two seats, the console
  theo_lamp()        30  Theo's plain flat at night: warm plaster wall, THE LAMP, a cool window, the coat hook with the coral jacket
  theo_high(k, night) 31  high over the couch corner: the wall calendar (no numerals), the window cycling day/night, the plant, the table
  steps()            35  summer gold front steps, the building's warm facade, the door, a potted plant
  door(open_)        36  his own front door in summer sun; open_ = the door swung in onto warm light
  kitchen(cam, ...)  37-41  the bright summer kitchen with THE BIG WINDOW (sky, a tree, far roofs), counter, fruit bowl, coffee machine
Every set returns dict(back, front, L, fig_L, rim, rd(x, y), src, ...). No grain; no readable text except the dashboard clock "4:00" (8);
no signs, logos, brands or numerals anywhere else."""
import sys, os, math
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import friends_cast as MC
from friends_cast import D, Plane, form, ellipse, spline, poly, rast, mix, Mask

W, H = 1080, 1920
PAL = MC.PAL
INK = MC.INK_W


# ====================================================================================== small painting helpers
def rect(x0, y0, x1, y1): return poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])

def fullm(shape): return rast(shape).full()

def vnoise(shape, scale, seed=0, octaves=2):
    """smooth value noise in -1..1 (h, w): random grids upsampled with cubic filtering, summed over octaves"""
    h, w = shape; r_ = np.random.default_rng(abs(int(seed))); out = np.zeros((h, w), np.float32); amp = 1.0; tot = 0
    for o in range(octaves):
        s = max(2.0, scale / (2 ** o))
        g = r_.standard_normal((int(h / s) + 3, int(w / s) + 3)).astype(np.float32)
        up = cv2.resize(g, (int((w / s + 3) * s), int((h / s + 3) * s)), interpolation=cv2.INTER_CUBIC)[:h, :w]
        out += up * amp; tot += amp; amp *= .5
    out /= tot
    return np.clip(out / (out.std() + 1e-6) * .45, -1, 1)

def tex(p, m, amp=.08, scale=90, seed=0, col=None, octaves=2):
    """break a painted area with soft value noise (multiplicative light/dark), inside full-frame mask m (or the plane's alpha)"""
    m = p.a if m is None else m
    n = vnoise((H, W), scale, seed, octaves)
    k = (1 + amp * n)[..., None]
    if col is not None:
        cc = np.array(D.C(col), np.float32)
        t = (np.clip(n, 0, 1) * amp * 2)[..., None]
        p.rgb[:] = p.rgb * (1 - t * m[..., None]) + cc * p.a[..., None] * t * m[..., None]
    p.rgb[:] = p.rgb * (1 + (k - 1) * m[..., None])
    p.rgb[:] = np.minimum(np.maximum(p.rgb, 0), p.a[..., None])

def poster_tex(p, m, cols, scale=120, seed=0, a=.35, levels=4, blur=14):
    """posterized soft blotches in a few tones (dog A lesson: a painted mottle, not photo noise)"""
    n = vnoise((H, W), scale, seed, 2); q = np.floor((n * .5 + .5) * levels).clip(0, levels - 1)
    q = cv2.GaussianBlur(q.astype(np.float32), (0, 0), blur)
    for i, c in enumerate(cols):
        w_ = np.clip(1 - abs(q - i * (levels - 1) / max(1, len(cols) - 1)), 0, 1) * m * a
        cc = np.array(D.C(c), np.float32)
        p.rgb[:] = p.rgb * (1 - w_[..., None]) + cc * p.a[..., None] * w_[..., None]

def strokes(p, m, box, n, ln, w, cols, ang=(-.3, .3), a=(.3, .7), seed=0, taper=(.2, .4), blur=0, curve=0.0):
    r_ = np.random.default_rng(seed); x0, y0, x1, y1 = box
    for _ in range(n):
        x, y = r_.uniform(x0, x1), r_.uniform(y0, y1); t = r_.uniform(*ang); L_ = r_.uniform(*ln)
        cx, cy = x + math.cos(t) * L_ * .5 - math.sin(t) * curve * L_, y + math.sin(t) * L_ * .5 + math.cos(t) * curve * L_
        p.stroke([(x, y), (cx, cy), (x + math.cos(t) * L_, y + math.sin(t) * L_)], r_.uniform(*w), r_.uniform(*w) * .6,
                 cols[r_.integers(len(cols))], alpha=r_.uniform(*a), clip=m, taper=taper, blur=blur)

def grass_blades(p, m, box, n, h=(18, 46), cols=("#3f5a3a", "#6c8e40"), seed=0, a=(.5, .9), lean=(-.35, .35), w=(3, 6), persp=None):
    """upright tapered blades; persp=(y_far, y_near, k_far, k_near) scales them with depth"""
    r_ = np.random.default_rng(seed); x0, y0, x1, y1 = box
    for _ in range(n):
        x, y = r_.uniform(x0, x1), r_.uniform(y0, y1)
        k = 1.0
        if persp: yf, yn, kf, kn = persp; k = kf + (kn - kf) * np.clip((y - yf) / (yn - yf), 0, 1)
        hh = r_.uniform(*h) * k; l_ = r_.uniform(*lean)
        p.stroke([(x, y), (x + l_ * hh * .4, y - hh * .55), (x + l_ * hh, y - hh)], r_.uniform(*w) * k, .6, cols[r_.integers(len(cols))],
                 alpha=r_.uniform(*a), clip=m, taper=(0.0, .9))

def sky(p, box, stops, sun, banks=(), seed=0):
    x0, y0, x1, y1 = box; sh = rect(x0, y0, x1, y1)
    p.grad(sh, stops, (0, y0), (0, y1))
    for i, b in enumerate(banks):
        MC.cloud_sky(p, sun, [b], seed=seed + i * 7)
    m = fullm(sh)
    tex(p, m, amp=.035, scale=160, seed=seed + 3)
    return m

def building_row(p, y_base, tops, col, win_col, seed=0, win_p=.25, x_range=(-40, 1120), w=(70, 170), m=None, roofs=True):
    """a far street: blocky low-rise silhouettes with a few warm lit windows, no signs"""
    r_ = np.random.default_rng(seed); x = x_range[0]; out = []
    while x < x_range[1]:
        ww = r_.uniform(*w); top = r_.uniform(*tops)
        c_ = mix(col, "#000000" if r_.uniform() < .5 else "#ffffff", r_.uniform(0, .12))
        p.flat(rect(x, top, x + ww, y_base), c_, clip=m)
        if roofs and r_.uniform() < .4:
            p.flat(rect(x + ww * .15, top - r_.uniform(8, 22), x + ww * .3, top), c_, clip=m)
        for yy in np.arange(top + 18, y_base - 24, 30):
            for xx in np.arange(x + 10, x + ww - 18, 24):
                if r_.uniform() < win_p:
                    p.flat(rect(xx, yy, xx + 10, yy + 14), mix(win_col, c_, r_.uniform(0, .4)), clip=m)
                elif r_.uniform() < .35:
                    p.flat(rect(xx, yy, xx + 10, yy + 14), mix(c_, "#000000", .18), clip=m)
        out.append((x, top, x + ww)); x += ww + r_.uniform(0, 10)
    return out

def tree_clump(p, cx, cy, rx, ry, col, lit, seed=0, n=9, rim=None, rim_dir=(0, -1), m=None):
    r_ = np.random.default_rng(seed)
    for i in range(n):
        a = r_.uniform(0, 6.28); d = r_.uniform(0, .6)
        x, y = cx + math.cos(a) * rx * d, cy + math.sin(a) * ry * d * .7 - ry * .1
        rr = r_.uniform(.35, .6)
        form(p, ellipse(x, y, rx * rr, ry * rr), mix(col, lit, r_.uniform(0, .25)), light=(rim_dir[0] * .3, -.6, .7), core=.0, grad=.7,
             rim=rim, rim_dir=(rim_dir[0], rim_dir[1], 0) if rim else None, rim_px=6, ink=0, clip=m)

def rdir(x, y, src):
    v = np.array([src[0] - x, src[1] - y], float); v /= (np.linalg.norm(v) + 1e-6); return (float(v[0]), float(v[1]), 0.0)

def cool_band(p, y0=1250, y1=1480, col=(.62, .68, .82), k=.55, blur=40):
    """the cool shade across the caption band (red words need a cool or dark field)"""
    p.multiply(rect(-60, y0, 1140, y1), col, alpha=k, blur=blur)

def light_dict(glow=(), core=(), haze=(), rays=None, bloom=(.82, .3, (1, .86, .7)), vig=.16, vig_col=(.06, .06, .09), sat=.95, motes=None):
    L = dict(glow=list(glow), core=list(core), haze=list(haze), bloom=bloom, vig=vig, vig_col=vig_col, sat=sat)
    if rays is not None: L["rays"] = rays
    if motes is not None: L["motes"] = motes
    return L
