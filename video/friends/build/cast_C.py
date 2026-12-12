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


# ====================================================================================== more painting helpers (friends)
def soft(p, s):
    """a blurred copy of a plane (out-of-focus layers baked once)"""
    q = Plane(); q.rgb = cv2.GaussianBlur(p.rgb, (0, 0), s); q.a = np.clip(cv2.GaussianBlur(p.a, (0, 0), s), 0, 1); return q

def plaster(p, sh, col, seed=0, dark=None, lit=None, amp=.1):
    """a painted wall: base fill, posterized blotches, a soft noise (never one flat colour: the 4 % gate)"""
    m = fullm(sh); p.flat(sh, col)
    poster_tex(p, m, [mix(col, dark or "#000000", .12), col, mix(col, lit or "#ffffff", .1)], scale=220, seed=seed, a=.3)
    tex(p, m, amp=amp * .7, scale=90, seed=seed + 1)
    return m

def wood(p, sh, col, seed=0, vertical=False, n=60, amp=.12):
    """painted wood: base, grain strokes along the board, a soft noise"""
    m = fullm(sh); p.flat(sh, col); r_ = np.random.default_rng(abs(int(seed)))
    ys, xs = np.nonzero(m > .5)
    if not len(xs): return m
    x0, y0, x1, y1 = xs.min(), ys.min(), xs.max(), ys.max()
    for k in range(n):
        c_ = mix(col, ["#000000", "#ffffff"][k % 2], r_.uniform(.08, .22))
        if vertical:
            x = r_.uniform(x0, x1); yy = r_.uniform(y0, y1); l_ = r_.uniform(120, 420)
            p.stroke([(x, yy), (x + r_.uniform(-6, 6), yy + l_ * .5), (x + r_.uniform(-8, 8), yy + l_)], r_.uniform(2, 5), 1, c_, alpha=r_.uniform(.3, .6), clip=m)
        else:
            y = r_.uniform(y0, y1); xx = r_.uniform(x0, x1); l_ = r_.uniform(120, 420)
            p.stroke([(xx, y), (xx + l_ * .5, y + r_.uniform(-6, 6)), (xx + l_, y + r_.uniform(-8, 8))], r_.uniform(2, 5), 1, c_, alpha=r_.uniform(.3, .6), clip=m)
    tex(p, m, amp=amp, scale=40, seed=seed + 2)
    return m

def fabric(p, sh, col, seed=0, amp=.14, fold=None):
    m = fullm(sh); p.flat(sh, col)
    poster_tex(p, m, [mix(col, "#000000", .18), col, mix(col, "#ffffff", .1)], scale=160, seed=seed, a=.28)
    tex(p, m, amp=amp * .6, scale=60, seed=seed + 1)
    return m

def bokeh(p, box, n, cols, r=(10, 40), a=(.3, .8), seed=0, clip=None):
    r_ = np.random.default_rng(seed); x0, y0, x1, y1 = box
    for _ in range(n):
        x, y = r_.uniform(x0, x1), r_.uniform(y0, y1); rr = r_.uniform(*r)
        p.add(ellipse(x, y, rr, rr), cols[r_.integers(len(cols))], alpha=r_.uniform(*a), blur=rr * .25, clip=clip)

def street_far(p, box, tod, seed=0, clip=None):
    """what is seen through a car window: night (the club street: dark facades, pink-purple glow, bokeh) or winter_day (pale offices,
    grey-blue sky, bare trees); no signs, no lettering"""
    x0, y0, x1, y1 = box; sh = rect(x0, y0, x1, y1)
    if tod == "club_night":
        p.grad(sh, [(0, "#24183a"), (.5, "#4a2a5e"), (1, "#7a3a7a")], (0, y0), (0, y1), clip=clip)
        building_row(p, y1, (y0 + 20, y0 + (y1 - y0) * .5), "#2a2038", "#ff8ad0", seed=seed, win_p=.18, x_range=(x0, x1), m=clip)
        bokeh(p, box, 26, ["#ff6ac8", "#b07aff", "#ffd0a0", "#ff9ae0"], r=(8, 34), seed=seed + 1, clip=clip)
    else:
        p.grad(sh, [(0, "#b8c8d8"), (.6, "#dfe6ec"), (1, "#eef0f0")], (0, y0), (0, y1), clip=clip)
        building_row(p, y1, (y0 + 10, y0 + (y1 - y0) * .45), "#8a96a6", "#f4e6c8", seed=seed, win_p=.3, x_range=(x0, x1), m=clip)
        r_ = np.random.default_rng(seed + 3)
        for k in range(int((x1 - x0) / 260)):
            tx = x0 + 80 + k * 260 + r_.uniform(-40, 40)
            p.stroke([(tx, y1), (tx + 4, y1 - 120), (tx - 10, y1 - 220)], 9, 3, "#5a5450", alpha=.85, clip=clip)
            for j in range(5):
                a = r_.uniform(-2.4, -.7)
                p.stroke([(tx, y1 - 150), (tx + math.cos(a) * 90, y1 - 150 + math.sin(a) * 90)], 4, 1, "#6a6460", alpha=.7, clip=clip)
    tex(p, clip if clip is not None else fullm(sh), amp=.06, scale=50, seed=seed + 2)


# ====================================================================================== 7: CURB LOW (club_night)
CURB_SRC = (560, 330)          # the club door's glow, behind the car

def curb(seed=7):
    """returns the set (club facade, wet road) and the car parts as separate planes: car_back (the interior through the window, drawn
    behind Max) and car_front (the body, door, mirror, sill, roof and its road reflection, drawn over Max's lower body)"""
    fac, road, inside, body = Plane(), Plane(), Plane(), Plane()
    # the facade: dark plum brick, the door's glow, a queue rope on two brass posts, no sign, no lettering
    fs = rect(-60, -60, 1140, 1000); m = fullm(fs)
    fac.grad(fs, [(0, "#1c1424"), (.6, "#2e2036"), (1, "#3a2a40")], (0, -60), (0, 1000))
    for y in range(-40, 1000, 34):
        off = 0 if (y // 34) % 2 else 40
        fac.stroke([(-60, y), (1140, y)], 2, None, "#140e1a", alpha=.55, clip=m, taper=(0, 0))
        for x in range(-60 + off, 1140, 80):
            fac.stroke([(x, y), (x, y + 34)], 2, None, "#140e1a", alpha=.45, clip=m, taper=(0, 0))
    poster_tex(fac, m, ["#2a1c30", "#3e2a44", "#4a3048"], scale=70, seed=seed, a=.4)
    fac.flat(rect(420, 80, 700, 780), "#d04aa0")                                         # the doorway: lit pink-purple
    fac.grad(rect(440, 100, 680, 780), [(0, "#ffb0e8"), (.5, "#d04aa0"), (1, "#6a2a8a")], (0, 100), (0, 780))
    form(fac, rect(400, 60, 440, 800), "#2a2030", shade="#120c16", light=(.6, -.3, .7), core=.1, rim="#ff8ad8", rim_dir=(1, 0, 0), rim_px=6, ink=7, ink_col=INK)
    form(fac, rect(680, 60, 720, 800), "#2a2030", shade="#120c16", light=(-.6, -.3, .7), core=.1, rim="#ff8ad8", rim_dir=(-1, 0, 0), rim_px=6, ink=7, ink_col=INK)
    form(fac, rect(380, 40, 740, 84), "#2a2030", shade="#120c16", light=(0, .8, .6), core=.1, rim="#ff9ae0", rim_dir=(0, 1, 0), rim_px=5, ink=7, ink_col=INK)
    fac.add(rect(-60, 600, 1140, 1000), "#a03a90", alpha=.22, blur=60)                  # the glow on the pavement wall
    for x in (230, 880):                                                                 # the queue posts and the velvet rope (purple)
        form(fac, rect(x - 9, 640, x + 9, 900), "#c8a050", shade="#6a4a20", light=(.4, -.5, .7), core=.1, rim="#ffd0f0", rim_dir=(0, -1, 0), rim_px=4, ink=6, ink_col=INK)
        form(fac, ellipse(x, 640, 16, 16), "#d8b060", shade="#6a4a20", light=(.4, -.5, .7), core=.1, ink=6, ink_col=INK)
    fac.stroke([(230, 660), (420, 720), (560, 740)], 12, 12, "#6a2a6a", taper=(0, 0)); fac.stroke([(560, 740), (720, 720), (880, 660)], 12, 12, "#6a2a6a", taper=(0, 0))
    fac.flat(rect(-60, 900, 1140, 1000), "#4a3a4a")                                     # the far kerb
    tex(fac, fullm(rect(-60, 900, 1140, 1000)), amp=.12, scale=30, seed=seed + 4)
    # the wet road: dark asphalt with long pink and violet reflections of the door
    rs = rect(-60, 1000, 1140, 1990); rm = fullm(rs)
    road.grad(rs, [(0, "#3a2e44"), (1, "#3e3048")], (0, 1000), (0, 1990))
    road.add(ellipse(540, 1880, 760, 260), "#9a6ab0", alpha=.35, blur=70)            # a wet pool of the door's light near the lens
    poster_tex(road, rm, ["#1e1826", "#2c2436", "#38304a"], scale=60, seed=seed + 5, a=.5)
    r_ = np.random.default_rng(seed + 6)
    for k in range(110):
        x = r_.uniform(380, 740) + r_.uniform(-520, 520) * (k % 2 == 0); y = r_.uniform(1020, 1960) if k % 3 else r_.uniform(1600, 1960)
        ww = r_.uniform(3, 12)
        road.add(spline([(x - ww, y), (x + ww, y), (x + ww * .6, y + r_.uniform(60, 180)), (x - ww * .6, y + 120)], t=.5), ["#ff7ad0", "#c08aff", "#ffc0e8"][k % 3],
                 alpha=r_.uniform(.12, .35), blur=9, clip=rm)
    strokes(road, rm, (-60, 1020, 1140, 1960), 140, (40, 160), (2, 5), ("#5a4a6a", "#120e16", "#7a5a8a"), ang=(-.05, .05), a=(.3, .6), seed=seed + 7)

    # the car (a small teal-grey hatchback, side on, the driver's window down): interior behind Max, the body over him
    ins = rect(150, 470, 1010, 1020)
    inside.grad(ins, [(0, "#2a2430"), (1, "#141018")], (0, 470), (0, 1020))
    fabric(inside, rect(760, 560, 990, 1020), "#2e2a34", seed=seed + 8)                  # the passenger seat back + headrest
    form(inside, spline([(800, 560), (960, 556), (970, 660), (790, 664)], t=.5), "#3a3440", shade="#1a161e", light=(.3, -.5, .8), core=.1,
         rim="#ff9ae0", rim_dir=(0, -1, 0), rim_px=5, ink=7, ink_col=INK)
    fw = fullm(rect(190, 500, 980, 760))                                                  # the far window: the street beyond, pink
    inside.flat(rect(190, 500, 980, 760), "#3a2448", clip=fw)
    street_far(inside, (190, 500, 980, 760), "club_night", seed=seed + 9, clip=fw)
    inside.multiply(rect(150, 760, 1010, 1020), (.5, .45, .55), alpha=.7, blur=20)
    inside.add(ellipse(560, 500, 260, 90), "#ffd8a0", alpha=.25, blur=30)                # the warm dome light
    # body: roof, A-pillar, B-pillar, door with sill, handle, mirror; reflections of the pink door; the wheel arches
    bc, bs = mix(PAL["car_body"], "#1a2430", .35), mix(PAL["car_body"], "#101418", .7)
    roof = spline([(30, 520), (120, 400), (420, 360), (1000, 364), (1140, 400), (1140, 470), (1010, 476), (150, 486), (90, 560)], t=.3)
    form(body, roof, bc, shade=bs, light=(.1, -.8, .55), core=.0, grad=.7, rim="#ffa0e0", rim_dir=(0, -1, 0), rim_px=8, ink=10, ink_col=INK)
    form(body, poly([(30, 520), (150, 470), (180, 486), (110, 1030), (40, 1030)]), bc, shade=bs, light=(.3, -.5, .8), core=.05, grad=.6,
         rim="#ffa0e0", rim_dir=(-1, -.3, 0), rim_px=6, ink=10, ink_col=INK)                                         # A-pillar
    form(body, rect(1000, 470, 1140, 1030), bc, shade=bs, light=(-.3, -.5, .8), core=.05, grad=.6, rim="#ffa0e0", rim_dir=(1, 0, 0), rim_px=6, ink=10, ink_col=INK)
    door_sh = spline([(-60, 1010), (1140, 1000), (1140, 1600), (1000, 1640), (200, 1650), (-60, 1610)], t=.2); dm = fullm(door_sh)
    form(body, door_sh, bc, shade=bs, light=(.0, -.75, .65), core=-.1, grad=.75, rim="#ffb0e8", rim_dir=(0, -1, 0), rim_px=8, ink=10, ink_col=INK)
    body.stroke([(-60, 1210), (600, 1200), (1140, 1196)], 5, 5, mix(bc, "#000000", .55), alpha=.8, clip=dm, taper=(0, 0))      # the body crease
    body.stroke([(-60, 1216), (600, 1206), (1140, 1202)], 3, 3, "#c0e0f0", alpha=.35, clip=dm, taper=(0, 0))
    body.stroke([(980, 1030), (990, 1600)], 3, 3, mix(bc, "#000000", .6), alpha=.7, clip=dm, taper=(0, 0))                    # the door seam
    form(body, spline([(760, 1110), (900, 1106), (902, 1136), (760, 1140)], t=.4), "#6a8a9a", shade="#2a3a44", light=(0, -.7, .7), core=.1, ink=6, ink_col=INK)
    for k in range(5):                                                                    # pink reflections streaking the door
        x = 360 + k * 70
        body.add(poly([(x, 1030), (x + 40, 1030), (x - 60, 1620), (x - 100, 1620)]), "#ff8ad8", alpha=.10 + .04 * (k % 2), blur=10, clip=dm)
    tex(body, dm, amp=.07, scale=40, seed=seed + 10)
    body.multiply(rect(-60, 1230, 1140, 1650), (.5, .48, .62), alpha=.6, blur=30)
    strokes(body, dm, (-60, 1240, 1140, 1640), 60, (60, 220), (2, 4), ("#7a9aaa", "#1a2028"), ang=(-.03, .03), a=(.15, .35), seed=seed + 12)        # the door's lower half in shade (the band field)
    form(body, rect(-60, 990, 1140, 1030), mix(bc, "#000000", .3), shade=bs, light=(0, -.9, .4), core=None, grad=.5, rim="#ffc0ec",
         rim_dir=(0, -1, 0), rim_px=5, ink=8, ink_col=INK)                                 # the window sill (the rubber strip)
    form(body, spline([(60, 960), (200, 950), (215, 1060), (80, 1074)], t=.5), bc, shade=bs, light=(.3, -.6, .7), core=.05, rim="#ffa0e0",
         rim_dir=(-1, -.3, 0), rim_px=5, ink=8, ink_col=INK)                                # the wing mirror
    for cx in (120, 1080):                                                                # the wheel arches and tyres at the bottom
        body.flat(ellipse(cx, 1720, 230, 200), "#1e1824"); tex(body, fullm(ellipse(cx, 1720, 230, 200)), amp=.25, scale=18, seed=seed + 20)
        form(body, ellipse(cx, 1740, 190, 180), "#36303e", shade="#141018", light=(0, -.6, .8), core=.2, rim="#ff9ae0", rim_dir=(0, -1, 0), rim_px=6, ink=8, ink_col=INK)
        for j in range(10):                                                              # the tread
            aa = j * math.pi / 5
            body.stroke([(cx + 150 * math.cos(aa), 1740 + 142 * math.sin(aa)), (cx + 184 * math.cos(aa), 1740 + 174 * math.sin(aa))], 8, 8, "#120e16", alpha=.7, taper=(0, 0))
        form(body, ellipse(cx, 1740, 100, 96), "#8a8e96", shade="#3a3c42", light=(-.3, -.6, .7), core=.1, ink=6, ink_col=INK)
    body.flat(rect(310, 1640, 890, 1700), "#2a2432", blur=4); tex(body, fullm(rect(310, 1640, 890, 1700)), amp=.25, scale=14, seed=seed + 21)
    body.add(rect(150, 1760, 1000, 1990), "#8a6a9a", alpha=.3, blur=20)
    for k in range(14):
        x = 200 + k * 58
        body.add(rect(x, 1720, x + 22, 1990), ["#ff7ad0", "#c08aff"][k % 2], alpha=.18, blur=8)                  # its reflection on the wet road
    L = light_dict(glow=[(CURB_SRC[0], CURB_SRC[1], 700, "#ff7ad0", .45, 1.6), (CURB_SRC[0], CURB_SRC[1], 260, "#ffd0f0", .4, 2.0)],
                   core=[(520, 600, 300, "#ffd8a0", .18)], haze=[(0, 900, "#8a4a90", .12)], vig=.2, vig_col=(.05, .03, .07), sat=.95,
                   bloom=(.8, .3, (1, .8, .9)))
    return dict(back=[(fac, dict(blur=2.2)), (road, dict(blur=.8))], inside=[(inside, dict(blur=1.2))], body=[(body, {})], L=L,
                fig_L=(-.2, -.45, .87), rim="#ff9ae0", rd=lambda x, y: rdir(x, y, CURB_SRC), src=CURB_SRC)


# ====================================================================================== 8, 32: CAR INSIDE from the open passenger door
def car_in(tod="club_night", drv_x=600, seed=8):
    """drv_x: the driver's head x (8: Max 600; 32: Theo 440). Returns back (outside + interior behind the driver), seat (the driver's seat
    back, drawn behind the driver), wheel (drawn over the driver's chest, under his hands), front (the near passenger seat and door edge)"""
    night = tod == "club_night"
    out, cab, seat, wheel, front = Plane(), Plane(), Plane(), Plane(), Plane()
    # outside, seen through the windshield (left) and the driver's window (right, behind the driver)
    street_far(out, (-60, 150, 1140, 900), tod, seed=seed)
    # the cab: roof lining, A-pillar, B-pillar, the window frames, the dashboard (a hole for each window)
    lin = "#3a343c" if night else "#8a8480"; lin_sh = mix(lin, "#000000", .5)
    cabsh = D.path_diff(D.path_diff(rect(-60, -60, 1140, 1990),
                                    poly([(-60, 250), (560, 270), (500, 700), (-60, 700)])),                    # the windshield
                        poly([(660, 290), (1040, 300), (1040, 760), (630, 760)]))                                # the driver's window
    cm = fullm(cabsh); cab.flat(cabsh, lin)
    cab.grad(rect(-60, -60, 1140, 300), [(0, mix(lin, "#000000", .35)), (1, lin)], (0, -60), (0, 300), clip=cm)
    tex(cab, cm, amp=.06, scale=70, seed=seed + 1)
    form(cab, poly([(560, 250), (660, 270), (600, 760), (500, 720)]), lin, shade=lin_sh, light=(.3, -.5, .8), core=.05, rim=None, ink=9, ink_col=INK)
    form(cab, poly([(1030, 260), (1140, 240), (1140, 1200), (1040, 1200)]), lin, shade=lin_sh, light=(-.3, -.5, .8), core=.05, ink=9, ink_col=INK)
    cab.ink(poly([(-60, 250), (560, 270), (500, 700), (-60, 700)]), 8, INK)
    cab.ink(poly([(660, 290), (1040, 300), (1040, 760), (630, 760)]), 8, INK)
    if night: cab.add(ellipse(760, 150, 90, 34), "#fff0c8", alpha=.9, blur=4)            # the dome light, on (warm)
    else: form(cab, ellipse(760, 150, 90, 34), "#c8c4bc", shade="#8a8680", light=(0, .5, .8), core=.1, ink=6, ink_col=INK)
    # the door panel behind the driver (below his window)
    dp = rect(620, 760, 1140, 1400); dpm = fullm(dp)
    form(cab, dp, mix(lin, "#000000", .25), shade=mix(lin, "#000000", .6), light=(-.4, -.6, .7), core=.0, grad=.7, ink=8, ink_col=INK)
    tex(cab, dpm, amp=.1, scale=30, seed=seed + 2)
    cab.stroke([(640, 900), (1120, 890)], 6, 6, mix(lin, "#000000", .55), alpha=.7, clip=dpm, taper=(0, 0))
    # the dashboard: a long dark slab under the windshield, vents, the clock (night: 4:00 glowing; day: dark, no digits)
    dash = "#2a2e34" if night else "#3e4248"
    dsh = spline([(-60, 690), (300, 650), (560, 700), (620, 820), (560, 940), (-60, 1000)], t=.3)
    form(cab, dsh, dash, shade="#101216", light=(0, -.8, .6), core=.0, grad=.7, rim="#ff9ae0" if night else "#e8f0ff", rim_dir=(0, -1, 0),
         rim_px=6, ink=10, ink_col=INK)
    tex(cab, fullm(dsh), amp=.1, scale=20, seed=seed + 3)
    for vx in (70, 360):
        form(cab, spline([(vx, 760), (vx + 120, 752), (vx + 124, 800), (vx + 4, 808)], t=.5), "#16181c", shade="#08090b", light=(0, -.5, .8), core=.1, ink=6, ink_col=INK)
        for j in range(4): cab.stroke([(vx + 10, 766 + j * 10), (vx + 112, 760 + j * 10)], 3, 3, "#3a3e44", alpha=.8, taper=(0, 0))
    form(cab, spline([(110, 598), (300, 590), (304, 690), (114, 698)], t=.25), "#0c0e12", shade="#050608", light=(0, -.5, .8), core=.1, ink=7, ink_col=INK)
    # the driver's seat back (behind the driver) and its headrest
    sx = drv_x
    sb = spline([(sx - 190, 760), (sx - 150, 620), (sx + 150, 610), (sx + 200, 760), (sx + 220, 1990), (sx - 220, 1990)], t=.4)
    fabric(seat, sb, "#2e2a32" if night else "#4a4650", seed=seed + 4)
    form(seat, spline([(sx - 120, 520), (sx + 110, 514), (sx + 120, 640), (sx - 130, 646)], t=.5), "#3a3640" if night else "#5a5660",
         shade="#141218", light=(.2, -.5, .8), core=.05, rim="#ff9ae0" if night else "#e8f0ff", rim_dir=(1, -.4, 0), rim_px=6, ink=8, ink_col=INK)
    seat.ink(sb, 9, INK)
    # the steering wheel (an ellipse ring seen from the side, the column down to the dash)
    wx, wy = drv_x - 150, 980
    ring = D.path_diff(ellipse(wx, wy, 130, 210, rot=-8), ellipse(wx, wy, 96, 172, rot=-8))
    form(wheel, poly([(wx - 40, wy + 40), (wx + 20, wy + 40), (wx - 30, 1200), (wx - 120, 1200)]), "#1a1c20", shade="#08090a", light=(.3, -.5, .8), core=.1, ink=7, ink_col=INK)
    form(wheel, ring, "#202226", shade="#0a0b0d", light=(.4, -.6, .7), core=.1, rim="#ff9ae0" if night else "#e8f0ff", rim_dir=(-1, -.3, 0), rim_px=5, ink=9, ink_col=INK)
    form(wheel, ellipse(wx, wy, 50, 80, rot=-8), "#2a2c30", shade="#0e0f12", light=(.3, -.6, .7), core=.1, ink=7, ink_col=INK)
    # the near side: the console between the seats, the passenger seat (near, right, soft) and the open door's edge
    con = spline([(300, 1300), (700, 1260), (760, 1990), (240, 1990)], t=.3)
    fabric(front, con, "#2e2a36" if night else "#3e3c46", seed=seed + 5)
    front.ink(con, 9, INK)
    ps = spline([(700, 1060), (1140, 1000), (1140, 1990), (640, 1990)], t=.3)
    fabric(front, ps, "#3a3444" if night else "#4e4a56", seed=seed + 6)
    form(front, spline([(700, 1060), (1140, 1000), (1140, 1080), (690, 1130)], t=.4), "#3a3640" if night else "#56525c", shade="#121016",
         light=(0, -.8, .6), core=.1, rim="#ffb0e8" if night else "#f0f4ff", rim_dir=(0, -1, 0), rim_px=5, ink=9, ink_col=INK)
    front.multiply(rect(-60, 1200, 1140, 1990), (.6, .56, .66), alpha=.35, blur=40)
    for k in range(7): front.stroke([(260 + k * 4, 1360 + k * 80), (1140, 1300 + k * 90)], 5, 3, "#ff9ae0" if night else "#f0f4ff", alpha=.12, blur=6, taper=(.2, .2))
    form(front, poly([(1060, -60), (1140, -60), (1140, 1990), (1080, 1990)]), PAL["car_body"], shade="#1c2830", light=(-.5, -.3, .8),
         core=.1, rim="#ffb0e8" if night else "#f0f4ff", rim_dir=(-1, 0, 0), rim_px=5, ink=9, ink_col=INK)          # the door edge
    src = (840, 420) if night else (300, 380)
    if night:
        L = light_dict(glow=[(840, 420, 620, "#ff7ad0", .4, 1.6), (200, 420, 500, "#b07aff", .3, 1.8)],
                       core=[(760, 200, 380, "#ffd8a0", .22)], haze=[(150, 700, "#8a4a90", .1)], vig=.2, vig_col=(.05, .03, .07),
                       bloom=(.8, .3, (1, .82, .9)))
    else:
        L = light_dict(glow=[(300, 380, 720, "#f0f4ff", .4, 1.6), (900, 480, 500, "#e8eef8", .3, 1.8)],
                       core=[(500, 500, 420, "#fff0d8", .12)], haze=[(150, 700, "#dde4ec", .14)], vig=.16, vig_col=(.06, .07, .1),
                       bloom=(.82, .25, (.95, .97, 1)))
    rim = "#ff9ae0" if night else "#eef4ff"
    return dict(back=[(out, dict(blur=2.6, haze=.25, haze_col="#ffb0e0" if night else "#e8eef4")), (cab, dict(blur=.6))], seat=[(seat, dict(blur=.5))],
                wheel=[(wheel, {})], front=[(soft(front, 3.0), {})], L=L, fig_L=(-.25, -.45, .86), rim=rim,
                rd=lambda x, y: rdir(x, y, src), src=src, wheel_xy=(wx, wy))

def dash_clock(p, night=True, x=205, y=644):
    """THE ONLY in-world digits (lead): the dashboard clock '4:00' glowing cyan (night). Day: dark glass, no digits."""
    if not night: return
    import skia
    from doodle import face as dface
    img = np.zeros((120, 260, 4), np.uint8)
    surf = skia.Surface(260, 120); cv = surf.getCanvas(); cv.clear(skia.ColorTRANSPARENT)
    fnt = skia.Font(dface("ARLRDBD.TTF"), 64)
    paint = skia.Paint(AntiAlias=True, Color=skia.Color4f(.56, .88, 1.0, 1.0))
    w = fnt.measureText("4:00"); cv.drawString("4:00", 130 - w / 2, 84, fnt, paint)
    a = surf.makeImageSnapshot().toarray()[..., 3].astype(np.float32) / 255
    m = Mask(a, x - 130, y - 60)
    col = np.array(D.C(PAL["dash_clock"]), np.float32)
    p.over_box(m, np.broadcast_to(col, a.shape + (3,)), a)
    g = cv2.GaussianBlur(a, (0, 0), 6) * .7
    p.add(Mask(g, x - 130, y - 60), "#8fe0ff", alpha=1.0)


# ====================================================================================== 33: THEO PROFILE (winter_day), the street slides
PROF_WIN = (-60, 170, 1140, 720)      # the driver's window behind Theo (the street strip slides through it)

def street_strip(tod="winter_day", seed=33, w=2400):
    """a wide strip of the passing street for 32/33 (drawn behind the car with an x offset; no signs)"""
    p = Plane(); old = D.W
    big = np.zeros((H, w, 3), np.float32)
    for k in range(int(math.ceil(w / 1080.0))):
        q = Plane(); street_far(q, (-60, PROF_WIN[1] - 20, 1140, PROF_WIN[3] + 40), tod, seed=seed + k)
        x0 = k * 1080; x1 = min(w, x0 + 1080)
        big[:, x0:x1] = q.rgb[:, :x1 - x0]
    return big

def car_profile(seed=33):
    """the driver's side close: window frame (a hole: the street strip shows through), door panel, the wheel at the lower left"""
    cab, wheel = Plane(), Plane()
    lin = "#8a8480"
    sh = D.path_diff(rect(-60, -60, 1140, 1990), spline([(-60, 200), (1140, 180), (1140, 730), (-60, 740)], t=.15))
    cm = fullm(sh); cab.flat(sh, lin); tex(cab, cm, amp=.06, scale=70, seed=seed)
    cab.grad(rect(-60, -60, 1140, 200), [(0, "#4a4644"), (1, lin)], (0, -60), (0, 200), clip=cm)
    form(cab, spline([(-60, 730), (1140, 720), (1140, 820), (-60, 840)], t=.2), "#4e4a50", shade="#24222a", light=(0, -.8, .6), core=.0,
         rim="#eef4ff", rim_dir=(0, -1, 0), rim_px=6, ink=10, ink_col=INK)                    # the window sill
    dp = rect(-60, 820, 1140, 1990); dm = fullm(dp)
    cab.grad(dp, [(0, "#5a5660"), (1, "#2a2830")], (0, 820), (0, 1990), clip=dm)
    poster_tex(cab, dm, ["#3a3840", "#4e4a54", "#5e5a64"], scale=150, seed=seed + 1, a=.3)
    cab.stroke([(-60, 1010), (1140, 990)], 8, 8, "#24222a", alpha=.7, clip=dm, taper=(0, 0))
    cab.stroke([(-60, 1016), (1140, 996)], 3, 3, "#8a8690", alpha=.4, clip=dm, taper=(0, 0))
    form(cab, spline([(620, 1060), (900, 1050), (910, 1110), (630, 1120)], t=.5), "#3a3840", shade="#1a181e", light=(0, -.6, .8), core=.1, ink=7, ink_col=INK)
    cab.ink(spline([(-60, 200), (1140, 180), (1140, 730), (-60, 740)], t=.15), 9, INK)
    cab.multiply(rect(-60, 1180, 1140, 1990), (.5, .5, .58), alpha=.6, blur=40)
    # the wheel rim at the lower left (Theo's hands on it), the dash's edge
    wx, wy = 150, 1180
    ring = D.path_diff(ellipse(wx, wy, 200, 250, rot=-12), ellipse(wx, wy, 150, 200, rot=-12))
    form(wheel, ring, "#202226", shade="#0a0b0d", light=(.4, -.6, .7), core=.1, rim="#eef4ff", rim_dir=(1, -.3, 0), rim_px=6, ink=10, ink_col=INK)
    src = (760, 420)
    L = light_dict(glow=[(760, 420, 760, "#eef3ff", .38, 1.6), (200, 380, 500, "#e0e8f4", .25, 1.8)],
                   core=[(560, 600, 380, "#fff0dc", .1)], haze=[(160, 740, "#e4eaf0", .12)], vig=.16, vig_col=(.06, .07, .1),
                   bloom=(.82, .25, (.95, .97, 1)))
    win = np.zeros((H, W), np.float32); win[:] = 1 - cm
    return dict(back=[(cab, {})], wheel=[(wheel, {})], front=[], L=L, fig_L=(-.2, -.45, .87), rim="#eef4ff",
                rd=lambda x, y: rdir(x, y, src), src=src, win=win)


# ====================================================================================== 34: WALLET CLOSE HIGH (winter_day)
def car_high(seed=34):
    """high between the seats, looking forward: windshield light and the dash across the top, the two seat backs, the console"""
    out, cab, front = Plane(), Plane(), Plane()
    street_far(out, (-60, -60, 1140, 330), "winter_day", seed=seed)
    ds = spline([(-60, 300), (1140, 280), (1140, 470), (-60, 500)], t=.2)
    form(cab, ds, "#3e4248", shade="#16181c", light=(0, -.8, .6), core=.0, grad=.7, rim="#eef4ff", rim_dir=(0, -1, 0), rim_px=8, ink=10, ink_col=INK)
    tex(cab, fullm(ds), amp=.08, scale=40, seed=seed + 1)
    for vx in (420, 600):
        form(cab, spline([(vx, 360), (vx + 110, 356), (vx + 112, 400), (vx + 2, 404)], t=.5), "#16181c", shade="#08090b", light=(0, -.5, .8), core=.1, ink=6, ink_col=INK)
    form(cab, spline([(-60, 480), (1140, 450), (1140, 520), (-60, 560)], t=.2), "#2e3238", shade="#121418", light=(0, -.6, .8), core=.1, ink=8, ink_col=INK)
    # the cabin floor / footwells far below, dark
    fl = rect(-60, 520, 1140, 1990)
    cab.grad(fl, [(0, "#3a3840"), (1, "#22202a")], (0, 520), (0, 1990))
    poster_tex(cab, fullm(fl), ["#2a2830", "#34323a", "#423e48"], scale=150, seed=seed + 2, a=.3)
    # the seat backs: Theo's (left edge) and Max's (right), both their tops seen from above, and the console between
    fabric(cab, spline([(-60, 560), (330, 540), (360, 1990), (-60, 1990)], t=.3), "#4a4650", seed=seed + 3)
    fabric(cab, spline([(520, 560), (1140, 520), (1140, 1990), (500, 1990)], t=.3), "#4a4650", seed=seed + 4)
    cab.ink(spline([(520, 560), (1140, 520), (1140, 1990), (500, 1990)], t=.3), 9, INK)
    con = spline([(330, 900), (520, 890), (560, 1990), (300, 1990)], t=.3)
    form(front, con, "#46444e", shade="#1e1c24", light=(.2, -.6, .7), core=.0, grad=.7, rim="#eef4ff", rim_dir=(0, -1, 0), rim_px=5, ink=9, ink_col=INK)
    cm_ = fullm(con); tex(front, cm_, amp=.22, scale=18, seed=seed + 5)
    for j in range(12): front.stroke([(320 + j * 2, 1120 + j * 70), (540 + j * 2, 1110 + j * 70)], 4, 4, ["#6a6874", "#141218"][j % 2], alpha=.5, clip=cm_, taper=(0, 0))
    form(front, spline([(350, 1250), (500, 1244), (512, 1420), (346, 1428)], t=.4), "#5a5862", shade="#24222a", light=(.2, -.6, .7), core=.05,
         rim="#eef4ff", rim_dir=(0, -1, 0), rim_px=4, ink=7, ink_col=INK)                    # the handbrake boot
    form(front, ellipse(430, 1060, 60, 40), "#16141a", shade="#08070a", light=(0, -.6, .8), core=.2, ink=6, ink_col=INK)      # a cup holder
    front.multiply(rect(-60, 1220, 1140, 1990), (.5, .5, .6), alpha=.55, blur=40)
    src = (540, 120)
    L = light_dict(glow=[(540, 120, 800, "#eef3ff", .45, 1.6)], core=[(700, 700, 400, "#fff0dc", .12)], haze=[(0, 420, "#e8eef6", .15)],
                   vig=.17, vig_col=(.06, .07, .1), bloom=(.82, .25, (.95, .97, 1)))
    return dict(back=[(out, dict(blur=3.0, haze=.3, haze_col="#eef2f6")), (cab, dict(blur=.5))], front=[(front, {})], L=L,
                fig_L=(-.15, -.55, .82), rim="#eef4ff", rd=lambda x, y: rdir(x, y, src), src=src)


# ====================================================================================== 30: THEO'S FLAT, COUCH_LAMP (lamp_night)
LAMP = (905, 400)              # the lamp shade's centre (the source behind Theo)

def lamp_shape(p, x, y, w, on=1.0):
    """a plain floor lamp: a drum shade glowing warm, a thin pole"""
    p.stroke([(x, y + w * .4), (x + 4, y + 1200)], 12, 12, "#3a3028", taper=(0, 0))
    sh = poly([(x - w * .42, y - w * .3), (x + w * .42, y - w * .3), (x + w * .52, y + w * .34), (x - w * .52, y + w * .34)])
    form(p, sh, mix("#c89860", "#f0c890", on), shade="#8a5a30", light=(0, 0, 1), core=None, grad=.4, ink=8, ink_col=INK)
    p.add(sh, "#ffb860", alpha=.35 * on, blur=6)

def theo_lamp(seed=30):
    wall, win, couch, front = Plane(), Plane(), Plane(), Plane()
    plaster(wall, rect(-60, -60, 1140, 1100), mix(PAL["theo_wall"], "#3a3040", .35), seed=seed)
    # the window at the left: a cool snowy night, a plain curtain
    ws = rect(40, 220, 330, 760); wm = fullm(ws)
    win.grad(ws, [(0, "#1a2436"), (1, "#3a4a66")], (0, 220), (0, 760))
    building_row(win, 760, (520, 660), "#1e283a", "#ffd8a0", seed=seed + 1, win_p=.2, x_range=(40, 330), m=wm)
    r_ = np.random.default_rng(seed + 2)
    for _ in range(40):
        x, y = r_.uniform(40, 330), r_.uniform(220, 760); rr = r_.uniform(2, 5)
        win.add(ellipse(x, y, rr, rr), "#e6ecf2", alpha=r_.uniform(.4, .9), clip=wm)
    form(win, D.path_diff(rect(24, 204, 346, 776), ws), "#d8d0c0", shade="#8a8070", light=(.4, -.5, .7), core=.1, ink=8, ink_col=INK)
    form(win, rect(185, 220, 195, 760), "#d8d0c0", shade="#8a8070", light=(.4, -.5, .7), core=.1, ink=5, ink_col=INK)
    fabric(win, spline([(300, 190), (380, 190), (400, 820), (330, 830)], t=.4), "#7a6a5a", seed=seed + 3)
    win.ink(spline([(300, 190), (380, 190), (400, 820), (330, 830)], t=.4), 7, INK)
    # the coat hook with Max's coral jacket hanging
    form(wall, ellipse(500, 300, 14, 14), "#8a7a6a", shade="#3a3028", light=(.3, -.5, .8), core=.1, ink=5, ink_col=INK)
    jk = spline([(470, 300), (530, 300), (610, 420), (600, 700), (400, 700), (390, 420)], t=.5)
    form(wall, jk, PAL["max_coral"], shade=PAL["max_coral_sh"], light=(.5, -.4, .75), core=.05, grad=.6, rim="#ffc890", rim_dir=(1, -.3, 0), rim_px=6, ink=9, ink_col=INK)
    for k in range(4): wall.stroke([(400 + k * 2, 470 + k * 60), (600, 460 + k * 60)], 3, 3, PAL["max_coral_sh"], alpha=.5, clip=fullm(jk), taper=(0, 0))
    wall.stroke([(500, 330), (500, 700)], 4, 4, PAL["max_coral_sh"], alpha=.7, clip=fullm(jk), taper=(0, 0))
    lamp_shape(wall, LAMP[0], LAMP[1], 230)
    # the couch: the backrest across the middle, its arm at the left (under Max's pillow), the seat front at the bottom
    cg = PAL["couch_green"]; cgs = mix(cg, "#0e1410", .55)
    back = spline([(-60, 840), (300, 800), (1140, 790), (1140, 1100), (-60, 1110)], t=.3)
    form(couch, back, cg, shade=cgs, light=(.3, -.7, .6), core=.0, grad=.6, rim="#ffc070", rim_dir=(.4, -1, 0), rim_px=8, ink=10, ink_col=INK)
    tex(couch, fullm(back), amp=.12, scale=30, seed=seed + 4)
    arm = spline([(-60, 900), (150, 880), (260, 940), (270, 1500), (-60, 1520)], t=.4)
    form(couch, arm, mix(cg, "#ffffff", .05), shade=cgs, light=(.4, -.6, .7), core=.05, grad=.6, rim="#ffc070", rim_dir=(.3, -1, 0), rim_px=7, ink=10, ink_col=INK)
    tex(couch, fullm(arm), amp=.12, scale=30, seed=seed + 5)
    for k in range(3): couch.stroke([(60 + k * 60, 930), (70 + k * 60, 1480)], 4, 4, cgs, alpha=.35, clip=fullm(arm), taper=(.2, .2))
    seat = rect(-60, 1180, 1140, 1990); sm = fullm(seat)
    couch.grad(seat, [(0, mix(cg, "#000000", .25)), (1, mix(cg, "#000000", .5))], (0, 1180), (0, 1990))
    tex(couch, sm, amp=.22, scale=26, seed=seed + 6)
    strokes(couch, sm, (-60, 1200, 1140, 1980), 70, (40, 140), (3, 6), (mix(cg, "#ffffff", .15), "#0e1410"), ang=(-.4, .4), a=(.25, .5), seed=seed + 8)
    for k in range(5): couch.stroke([(-60, 1300 + k * 130), (1140, 1290 + k * 130)], 4, 4, "#0e1410", alpha=.3, clip=sm, taper=(0, 0))
    src = LAMP
    L = light_dict(glow=[(LAMP[0], LAMP[1], 760, "#ffb860", .55, 1.5), (LAMP[0], LAMP[1], 260, "#ffe0a8", .5, 2.0), (180, 480, 380, "#8aa0d0", .2, 1.8)],
                   core=[(LAMP[0] - 200, LAMP[1] + 300, 520, "#ffb060", .2)], haze=[(200, 900, "#e0a070", .08)], vig=.22, vig_col=(.06, .04, .05),
                   bloom=(.78, .32, (1, .84, .62)))
    return dict(back=[(wall, dict(blur=1.0)), (win, dict(blur=1.4))], mid=[(couch, {})], front=[], L=L, fig_L=(.35, -.4, .85), rim="#ffc070",
                rd=lambda x, y: rdir(x, y, src), src=src)


# ====================================================================================== 31: THEO'S FLAT, COUCH_HIGH (cycle3)
def calendar(p, x, y, w, page=0, curl=0.0):
    """a wall calendar: a plain picture (no numerals, no month names) over a grid of blank day boxes; page picks the picture.
    curl 0..1: the flip drawing - last month's page torn up and over the top, its pale back showing (drawn after the new page)"""
    h = w * 1.25
    _cal_page(p, x, y, w, h, page)
    if curl > 0:
        old = (page - 1) % 4; top = y - h / 2; yy = top - h * (.25 + .5 * curl)
        bk = spline([(x - w / 2, top), (x + w / 2, top), (x + w * .56, yy + h * .08), (x + w * .1, yy - h * .04), (x - w * .5, yy + h * .1)], t=.35)
        form(p, bk, "#ece4d2", shade="#a89c86", light=(-.3, -.6, .7), core=None, grad=.6, ink=7, ink_col=INK)
        for j in range(3): p.stroke([(x - w * .35, top - h * (.08 + .1 * j) * curl), (x + w * .35, top - h * (.06 + .1 * j) * curl)], 3, 3, "#c8bca4", alpha=.7, taper=(0, 0))
        p.multiply(rect(x - w / 2, top, x + w / 2, top + h * .25), (.72, .7, .74), alpha=.55, blur=12)        # the lifted page's shadow
    p.stroke([(x - 8, y - h / 2 - 22), (x, y - h / 2 - 6), (x + 8, y - h / 2 - 22)], 4, 4, "#5a4a3a", taper=(0, 0))

def _cal_page(p, x, y, w, h, page):
    form(p, rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2), PAL["calendar_paper"], shade="#b8ae9a", light=(-.3, -.5, .8), core=None, grad=.4, ink=7, ink_col=INK)
    pics = [("#a8c8e8", "#e8eef2", "#7a8aa0"), ("#c8d8a8", "#88a868", "#5a7a4a"), ("#e8c8a0", "#f0a860", "#8a6a4a"), ("#a8d8c8", "#f0e890", "#4a8a6a")][page % 4]
    pr = rect(x - w * .42, y - h * .44, x + w * .42, y - h * .02); pm = fullm(pr)
    p.grad(pr, [(0, pics[0]), (1, pics[1])], (0, y - h * .44), (0, y))
    p.flat(spline([(x - w * .42, y - h * .05), (x - w * .1, y - h * .22), (x + w * .15, y - h * .12), (x + w * .42, y - h * .26), (x + w * .42, y - h * .02), (x - w * .42, y - h * .02)], t=.4), pics[2], clip=pm)
    p.ink(pr, 4, INK)
    for i in range(5):
        for j in range(4):
            bx, by = x - w * .4 + i * w * .16, y + h * .05 + j * h * .095
            p.flat(rect(bx, by, bx + w * .13, by + h * .07), "#d8d0bf")

def theo_high(k=0, night=False, seed=31, curl=0.0):
    """k = 0..3: the calendar page, the printout stack height and the plant size grow with k; night: the window dark, the lamp on"""
    wall, win, room = Plane(), Plane(), Plane()
    plaster(wall, rect(-60, -60, 1140, 700), mix(PAL["theo_wall"], "#3a3040", .2 if not night else .45), seed=seed)
    calendar(wall, 230, 375, 230, page=k, curl=curl)
    ws = rect(620, 110, 1040, 560); wm = fullm(ws)
    if night:
        win.grad(ws, [(0, "#121a2c"), (1, "#2a3a58")], (0, 110), (0, 560))
        building_row(win, 560, (380, 470), "#182234", "#ffd8a0", seed=seed + 1, win_p=.25, x_range=(620, 1040), m=wm)
        win.grad(ws, [(0, "#2a3a5a"), (1, "#121a2c")], (0, 110), (0, 380), clip=wm)
        r_s = np.random.default_rng(seed + 5)
        for _ in range(60):
            x_, y_ = r_s.uniform(620, 1040), r_s.uniform(110, 560); rr = r_s.uniform(2, 5)
            win.add(ellipse(x_, y_, rr, rr), "#e6ecf2", alpha=r_s.uniform(.4, .9), clip=wm)
    else:
        win.grad(ws, [(0, "#b8cce0"), (1, "#e8eef4")], (0, 110), (0, 560))
        building_row(win, 560, (380, 470), "#8a96a6", "#f0e8d0", seed=seed + 1, win_p=.2, x_range=(620, 1040), m=wm)
    form(win, D.path_diff(rect(600, 92, 1060, 580), ws), "#d8d0c0", shade="#8a8070", light=(-.3, -.5, .7), core=.1, ink=8, ink_col=INK)
    form(win, rect(600, 560, 1070, 600), "#e0d8c8", shade="#8a8070", light=(0, -.8, .6), core=.1, ink=7, ink_col=INK)          # the sill
    # the plant on the sill (grows with k)
    ps = .6 + .18 * k
    form(win, poly([(820, 560), (900, 560), (890, 512), (830, 512)]), "#b86a40", shade="#6a3a20", light=(-.3, -.5, .8), core=.1, ink=6, ink_col=INK)
    r_ = np.random.default_rng(seed + 9)
    for j in range(int(5 + 3 * k)):
        a = -math.pi / 2 + r_.uniform(-1.0, 1.0); l_ = r_.uniform(70, 120) * ps
        tip = (860 + math.cos(a) * l_, 515 + math.sin(a) * l_)
        win.stroke([(860, 515), ((860 + tip[0]) / 2, (515 + tip[1]) / 2 - 8), tip], 12 * ps, 2, ["#4a8a4a", "#6aa850"][j % 2], taper=(0, .8))
    # the floor and the couch back seen from high; the coffee table in front of Max with the printouts
    fl = rect(-60, 640, 1140, 1990)
    room.grad(fl, [(0, "#6a5040"), (1, "#3a2a24")], (0, 640), (0, 1990)); wood(room, fl, "#5a4234", seed=seed + 2, n=80, amp=.1)
    cg = PAL["couch_green"]; cgs = mix(cg, "#0e1410", .55)
    cb = spline([(-60, 600), (1140, 590), (1140, 820), (-60, 830)], t=.3)
    form(room, cb, cg, shade=cgs, light=(.3, -.7, .6), core=.0, grad=.6, rim="#fff0d8" if not night else "#ffc070", rim_dir=(0, -1, 0), rim_px=7, ink=10, ink_col=INK)
    tex(room, fullm(cb), amp=.12, scale=30, seed=seed + 3)
    form(room, spline([(-60, 700), (200, 690), (230, 900), (-60, 910)], t=.4), mix(cg, "#ffffff", .06), shade=cgs, light=(.3, -.7, .6), core=.05, ink=9, ink_col=INK)
    form(room, spline([(40, 680), (220, 676), (226, 740), (40, 748)], t=.5), "#8a6aa0", shade="#4a3a5a", light=(.3, -.7, .6), core=.1, ink=7, ink_col=INK)  # folded blanket
    return dict(back=[(wall, dict(blur=.8)), (win, dict(blur=1.0))], room=room, L=theo_cycle_light(night), fig_L=(-.15, -.5, .85),
                rim="#ffc070" if night else "#f4f6ff", rd=lambda x, y: rdir(x, y, (130, 330) if night else (830, 330)), src=(830, 330))

def coffee_table(k=0, seed=131):
    """the coffee table seen from high, in front of Max (drawn over his lower body); the stack of job printouts grows with k"""
    t = Plane()
    ts = poly([(140, 900), (940, 900), (1040, 1290), (40, 1290)])
    wood(t, ts, "#8a6a4a", seed=seed, n=50)
    t.ink(ts, 10, INK)
    form(t, poly([(40, 1290), (1040, 1290), (1040, 1340), (40, 1340)]), "#5a4030", shade="#2a1c14", light=(0, -.3, .9), core=None, grad=.5, ink=9, ink_col=INK)
    # under the table: a striped rug and the table's legs (the floor there was one flat dark region at night)
    rug = rect(-60, 1340, 1140, 1990); rgm = fullm(rug)
    t.flat(rug, "#7a4a3e"); tex(t, rgm, amp=.14, scale=40, seed=seed + 3)
    for j in range(9): t.stroke([(-60, 1380 + j * 70), (1140, 1370 + j * 70)], 12, 12, ["#c89a5a", "#3a5a6a", "#e0c8a0"][j % 3], alpha=.55, clip=rgm, taper=(0, 0))
    for lx_ in (90, 990):
        form(t, rect(lx_ - 22, 1330, lx_ + 22, 1560), "#5a4030", shade="#2a1c14", light=(.3, -.4, .8), core=.1, ink=7, ink_col=INK)
    t.multiply(rect(-60, 1180, 1140, 1990), (.6, .56, .62), alpha=.4, blur=30)
    n = 3 + 4 * k
    for i in range(n):                                   # the stack beside the hand (left of the writing sheet)
        y = 1090 - i * 7
        form(t, poly([(220, y - 40), (440, y - 46), (450, y + 30), (214, y + 34)]), PAL["printout"], shade="#b8b0a0", light=(0, -.8, .6), core=None, grad=.3, ink=5, ink_col=INK)
    form(t, poly([(470, 930), (700, 922), (716, 1040), (470, 1048)]), PAL["printout"], shade="#b8b0a0", light=(0, -.8, .6), core=None, grad=.3, ink=6, ink_col=INK)
    for j in range(6): t.stroke([(492, 948 + j * 15), (680 - (j % 3) * 30, 944 + j * 15)], 3, 3, "#8a8a96", alpha=.6, taper=(0, 0))
    form(t, ellipse(830, 1080, 62, 40), "#e8e0d0", shade="#a89880", light=(0, -.8, .6), core=.1, ink=6, ink_col=INK)              # a mug
    t.flat(ellipse(830, 1072, 46, 26), "#5a3a24")
    return t

def theo_cycle_light(night):
    if night:
        return light_dict(glow=[(130, 330, 700, "#ffb860", .5, 1.5), (830, 330, 300, "#6a80b0", .2, 1.8)], core=[(400, 700, 500, "#ffb060", .2)],
                          haze=[(0, 700, "#e0a070", .08)], vig=.22, vig_col=(.06, .04, .05), bloom=(.78, .3, (1, .84, .62)))
    return light_dict(glow=[(830, 330, 760, "#f4f6ff", .45, 1.5), (830, 330, 260, "#ffffff", .4, 2.0)], core=[(560, 700, 500, "#fff0dc", .12)],
                      haze=[(0, 700, "#eef0f4", .1)], vig=.16, vig_col=(.06, .06, .08), bloom=(.82, .28, (1, .96, .9)))


# ====================================================================================== summer gold (35-41): the new flat
SUMMER_SUN = (760, 230)

def summer_sky(p, box, sun, seed=0):
    x0, y0, x1, y1 = box
    sky(p, box, [(0, "#8ab8d8"), (.45, "#c8dce0"), (.8, PAL["summer_sky"]), (1, "#fff0c8")], sun,
        banks=[(y0 + (y1 - y0) * .35, 40, 3, "#e8d8c8", "#fff4dc", "#b8b0b8")], seed=seed)

def tree_far(p, cx, cy, s, seed=0, clip=None):
    p.stroke([(cx, cy + s * 1.4), (cx + 6, cy + s * .4)], s * .14, s * .1, "#5a4030", taper=(0, 0), clip=clip)
    tree_clump(p, cx, cy, s, s * .85, "#5a8a3a", "#c8d860", seed=seed, n=11, rim="#fff0b0", rim_dir=(0, -1), m=clip)

def steps(seed=35):
    """35: low on the sunny front steps: summer sky, the building's warm facade with its door and a potted plant; the steps below"""
    skyp, fac, st = Plane(), Plane(), Plane()
    summer_sky(skyp, (-60, -60, 1140, 1160), SUMMER_SUN, seed=seed)
    building_row(skyp, 1160, (820, 960), "#d8b890", "#fff0d0", seed=seed + 7, win_p=.1, x_range=(-60, 340))
    tree_far(skyp, 120, 420, 150, seed=seed + 1)
    for k in range(4): tree_clump(skyp, -20 + k * 110, 1080, 120, 90, "#4a7a3a", "#a8c850", seed=seed + 20 + k, n=8, rim="#fff0b0", rim_dir=(.5, -1))
    fs = poly([(330, 120), (1140, 40), (1140, 1150), (330, 1150)]); fm = plaster(fac, fs, PAL["summer_wall"], seed=seed + 2, lit="#fff8e0")
    for y in range(160, 1150, 60): fac.stroke([(330, y), (1140, y - 40 * (1140 - 330) / 810 * (1150 - y) / 1030)], 2, 2, "#c8a878", alpha=.4, clip=fm, taper=(0, 0))
    dr = rect(560, 300, 880, 1150); dm = fullm(dr)
    form(fac, rect(530, 270, 910, 1150), "#e8dcc0", shade="#a89070", light=(-.3, -.5, .8), core=.05, ink=9, ink_col=INK)
    wood(fac, dr, "#3a6a7a", seed=seed + 3, vertical=True, n=40)
    for (a, b, c_, d) in ((590, 340, 850, 700), (590, 740, 850, 1110)):
        fac.multiply(rect(a, b, c_, d), (.7, .74, .8), alpha=.6); fac.ink(rect(a, b, c_, d), 5, INK)
    fac.ink(dr, 8, INK)
    fac.flat(rect(872, 300, 892, 1150), "#0c0b0b"); fac.flat(rect(560, 1130, 880, 1150), "#0c0b0b")      # the door's gaps
    form(fac, ellipse(840, 760, 14, 14), "#d8b060", shade="#7a5a20", light=(-.3, -.5, .8), core=.1, ink=5, ink_col=INK)
    # the potted plant at the left of the door
    form(fac, poly([(360, 1150), (520, 1150), (500, 980), (380, 980)]), "#c0703a", shade="#6a3a1a", light=(.4, -.4, .8), core=.05, ink=8, ink_col=INK)
    tree_clump(fac, 440, 880, 130, 140, "#4a7a3a", "#a8c850", seed=seed + 4, n=12, rim="#fff0b0", rim_dir=(.5, -1))
    # the steps: treads (lit) and risers (shade) from the door down past the frame bottom
    y = 1150; i = 0
    while y < 1990:
        tr = 26 + 14 * i; rh = 70 + 26 * i
        form(st, rect(-60, y, 1140, y + tr), "#e8d0a8", shade="#a88a68", light=(0, -.9, .4), core=None, grad=.5, rim="#fff0c8", rim_dir=(0, -1, 0), rim_px=5, ink=8, ink_col=INK)
        rs = rect(-60, y + tr, 1140, y + tr + rh); form(st, rs, "#b89878", shade="#7a6048", light=(0, -.2, .95), core=None, grad=.5, ink=8, ink_col=INK)
        tex(st, fullm(rs), amp=.14, scale=30, seed=seed + 10 + i)
        st.flat(rect(-60, y + tr, 1140, y + tr + 16), "#0c0b0b")                       # the shadow under each nosing
        y += tr + rh; i += 1
    st.multiply(rect(-60, 1200, 1140, 1990), (.66, .64, .74), alpha=.45, blur=40)
    L = light_dict(glow=[(SUMMER_SUN[0], SUMMER_SUN[1], 820, "#ffd890", .5, 1.5), (SUMMER_SUN[0], SUMMER_SUN[1], 240, "#fff4d0", .55, 2.0)],
                   core=[(500, 700, 420, "#ffe0b0", .12)], haze=[(0, 900, "#ffe8b8", .12)], vig=.14, vig_col=(.08, .06, .05),
                   rays=dict(src=SUMMER_SUN, mask=(skyp.a * (1 - fac.a)).astype(np.float32), k=.3, length=.6, tint=(1, .88, .62)),
                   bloom=(.8, .32, (1, .88, .62)))
    return dict(back=[(skyp, dict(blur=2.0, haze=.2, haze_col="#ffe8c0")), (fac, dict(blur=1.6))], front=[(st, dict(blur=.6))], L=L,
                fig_L=(-.25, -.45, .86), rim="#ffd890", rd=lambda x, y: rdir(x, y, SUMMER_SUN), src=SUMMER_SUN)


def door(open_=False, seed=36):
    """36: the door on the left in perspective (hinge at the far left edge, the lock near Max at about (440, 930)); open_: it swings in and
    a gap of warm gold interior light opens at its lock edge. The porch, the sun and a plant at the right behind Max."""
    bg, dr = Plane(), Plane()
    summer_sky(bg, (440, -60, 1140, 760), SUMMER_SUN, seed=seed)
    tree_far(bg, 980, 520, 170, seed=seed + 1)
    ps = rect(440, 700, 1140, 1990); pm = plaster(bg, ps, mix(PAL["summer_wall"], "#a08060", .1), seed=seed + 2)
    bg.multiply(rect(440, 1200, 1140, 1990), (.66, .64, .74), alpha=.5, blur=40)
    pf = rect(440, 1420, 1140, 1990); pfm = fullm(pf)
    bg.flat(pf, "#b89a78"); tex(bg, pfm, amp=.14, scale=30, seed=seed + 8)
    for k in range(9): bg.stroke([(440, 1440 + k * 64), (1140, 1440 + k * 64)], 3, 3, "#7a6048", alpha=.6, clip=pfm, taper=(0, 0))
    bg.multiply(pf, (.66, .62, .66), alpha=.45, blur=30)
    form(bg, rect(440, 680, 1140, 720), "#f0e0c0", shade="#a89070", light=(0, -.8, .6), core=None, rim="#fff0c8", rim_dir=(0, -1, 0), rim_px=4, ink=7, ink_col=INK)
    # the door frame (jamb) and the door
    jamb = poly([(470, -60), (560, -60), (560, 1990), (470, 1990)])
    form(dr, jamb, "#f0e6d0", shade="#a89878", light=(.5, -.4, .75), core=.05, rim="#fff0c8", rim_dir=(1, -.2, 0), rim_px=6, ink=9, ink_col=INK)
    o = float(open_); x1 = 470 - 220 * o
    if o > 0:
        gap = poly([(-60, -60), (470, -60), (470, 1990), (-60, 1990)])
        dr.grad(gap, [(0, "#ffe0a0"), (.5, "#f0b860"), (1, "#a06a38")], (0, -60), (0, 1990))
        tex(dr, fullm(gap), amp=.08, scale=80, seed=seed + 5)
        ds = poly([(-60, -60), (x1, 40 * o), (x1, 1990 - 90 * o), (-60, 1990)])
    else:
        ds = poly([(-60, -60), (470, -60), (470, 1990), (-60, 1990)])
    dm = wood(dr, ds, "#3a6a7a", seed=seed + 3, vertical=True, n=50)
    for (b, d) in ((80, 760), (830, 1700)):
        pnl = poly([(30, b), (x1 - 60, b + (20 if open_ else 0)), (x1 - 60, d - (20 if open_ else 0)), (30, d)])
        dr.multiply(pnl, (.72, .76, .82), alpha=.6, clip=dm); dr.ink(pnl, 5, INK)
    dr.multiply(rect(-60, 820, 1140, 1990), (.6, .6, .7), alpha=.5, blur=50, clip=dm)
    dr.ink(ds, 9, INK)
    lx = (x1 - 40, 930)
    form(dr, rect(lx[0] - 26, lx[1] - 70, lx[0] + 26, lx[1] + 70), "#c8a050", shade="#6a4a20", light=(.4, -.5, .7), core=.1, rim="#fff0c8",
         rim_dir=(1, -.3, 0), rim_px=4, ink=6, ink_col=INK)                                      # the brass lock plate
    form(dr, ellipse(lx[0], lx[1] - 20, 16, 16), "#d8b060", shade="#7a5a20", light=(.4, -.5, .7), core=.1, ink=5, ink_col=INK)
    src = (720, 260) if o < .5 else (200, 700)
    glow = [(SUMMER_SUN[0], SUMMER_SUN[1], 760, "#ffd890", .45, 1.5), (SUMMER_SUN[0], SUMMER_SUN[1], 220, "#fff4d0", .5, 2.0)]
    core = [(560, 560, 360, "#ffe0b0", .12)]
    if o > 0:
        glow.append((200, 700, 620, "#ffc870", .45 * o, 1.6)); core.append((560, 560, 420, "#ffc070", .22 * o))
    L = light_dict(glow=glow, core=core, haze=[(0, 800, "#ffe8b8", .1)], vig=.14, vig_col=(.08, .06, .05), bloom=(.8, .32, (1, .88, .62)))
    return dict(back=[(bg, dict(blur=2.2, haze=.15, haze_col="#ffe8c0")), (dr, {})], front=[], L=L, fig_L=(-.4, -.4, .82), rim="#ffd890",
                rd=lambda x, y: rdir(x, y, SUMMER_SUN), src=SUMMER_SUN, lock=lx)


# ------------------------------------------------------------------------------- the kitchen with THE BIG WINDOW
KCAMS = {
    #            window box (x0, y0, x1, y1)  sill y  counter top y  back blur  sun
    "COUNTER_LOW": ((380, 140, 1010, 760), 760, 1060, 1.8, (760, 330)),
    "KITCHEN_WIDE": ((60, 150, 720, 900), 900, 980, 1.2, (420, 300)),
    "SMILE_CLOSE": ((-60, 60, 900, 960), 960, None, 5.0, (380, 300)),
    "TURN_WALK": ((40, 120, 1040, 880), 880, None, 3.6, (300, 280)),
}

KFLOOR = dict(KITCHEN_WIDE=1555, TURN_WALK=1535)          # the floor line where the cast now stands on its own feet (critic FIN-03)

def kitchen(cam="KITCHEN_WIDE", seed=38):
    """returns outside (sky, tree, far roofs: behind the six), wall (the wall with the window hole, frame, sill, tiles, back counter),
    counter (the near counter for 37/38/39), L for the cam. The six pop up between outside and wall."""
    (x0, y0, x1, y1), sill, ctop, bl, sun = KCAMS[cam]
    fy = KFLOOR.get(cam, 1990)
    out, wall, cnt = Plane(), Plane(), Plane()
    summer_sky(out, (x0 - 40, y0 - 40, x1 + 40, y1 + 40), sun, seed=seed)
    building_row(out, y1 + 20, (y1 - 160, y1 - 60), "#d8b890", "#fff0d0", seed=seed + 1, win_p=.1, x_range=(x0 - 40, x1 + 40))
    tree_far(out, x0 + (x1 - x0) * .82, y0 + (y1 - y0) * .42, (x1 - x0) * .2, seed=seed + 2)
    ws = rect(x0, y0, x1, y1)
    wsh = D.path_diff(rect(-60, -60, 1140, 1990), ws)
    plaster(wall, wsh, PAL["summer_wall"], seed=seed + 3, lit="#fff8e0", amp=.08)
    fr = D.path_diff(rect(x0 - 28, y0 - 28, x1 + 28, y1 + 10), ws)
    form(wall, fr, PAL["window_frame"], shade="#b8ac98", light=(0, -.6, .8), core=.05, rim="#fff4d0", rim_dir=(0, 1, 0), rim_px=5, ink=9, ink_col=INK)
    form(wall, rect(x0 - 50, sill - 6, x1 + 50, sill + 34), PAL["window_frame"], shade="#a89c88", light=(0, -.85, .5), core=None, grad=.5,
         rim="#fff4d0", rim_dir=(0, -1, 0), rim_px=5, ink=9, ink_col=INK)                                  # the sill (the six's chins sit just over it)
    # the tiles below the window and the back counter (37: the coffee machine on it)
    ty0 = sill + 34
    if ty0 < 1990:
        ts = rect(-60, ty0, 1140, fy); tm = fullm(ts)
        wall.flat(ts, PAL["kitchen_tile"])
        for yy in range(int(ty0), 1990, 54): wall.stroke([(-60, yy), (1140, yy)], 3, 3, "#b8a888", alpha=.6, clip=tm, taper=(0, 0))
        for yy in range(int(ty0), 1990, 54):
            for xx in range(-60 + (27 if (yy // 54) % 2 else 0), 1140, 54): wall.stroke([(xx, yy), (xx, yy + 54)], 3, 3, "#b8a888", alpha=.6, clip=tm, taper=(0, 0))
        tex(wall, tm, amp=.08, scale=40, seed=seed + 4)
    if cam == "COUNTER_LOW":
        bc = rect(-60, 900, 1140, 960)
        form(wall, bc, "#c8b090", shade="#7a6448", light=(0, -.85, .5), core=None, grad=.5, rim="#fff0c8", rim_dir=(0, -1, 0), rim_px=5, ink=8, ink_col=INK)
        form(wall, rect(860, 700, 1000, 900), "#3a3a40", shade="#16161a", light=(-.4, -.5, .8), core=.05, rim="#ffe0a0", rim_dir=(0, -1, 0), rim_px=5, ink=8, ink_col=INK)
        form(wall, rect(880, 820, 980, 870), "#26262a", shade="#0e0e10", light=(-.4, -.5, .8), core=.1, ink=5, ink_col=INK)
    if ctop is not None:
        cx1 = 1140 if cam == "COUNTER_LOW" else 660
        top = poly([(-60, ctop), (cx1, ctop), (cx1, ctop + 80), (-60, ctop + 80)])
        form(cnt, top, "#d8c4a0", shade="#8a7050", light=(0, -.9, .4), core=None, grad=.5, rim="#fff0c8", rim_dir=(0, -1, 0), rim_px=6, ink=9, ink_col=INK)
        tex(cnt, fullm(top), amp=.1, scale=50, seed=seed + 5)
        fs = rect(-60, ctop + 80, cx1, fy); fm = fullm(fs)
        wood(cnt, fs, "#7a8a6a", seed=seed + 6, vertical=True, n=50)
        for xx in range(140, int(cx1), 330): cnt.stroke([(xx, ctop + 90), (xx, 1990)], 5, 5, "#3a4434", alpha=.7, clip=fm, taper=(0, 0))
        cnt.multiply(fs, (.5, .52, .58), alpha=.65, blur=20)
        cnt.ink(fs, 8, INK)
        cnt.flat(rect(-60, ctop + 80, cx1, ctop + 132), "#0b0a0b")                   # the shadow under the counter's lip (real darks above the band)
    if fy < 1990:                                              # the floor: warm oak boards in perspective, a skirting line
        fl = rect(-60, fy, 1140, 1990); flm = fullm(fl)
        wood(wall, fl, "#a87a50", seed=seed + 7, n=40, amp=.12)
        for k in range(-8, 14): wall.stroke([(540 + k * 60, fy), (540 + k * 150, 1990)], 3, 3, "#6a4a30", alpha=.55, clip=flm, taper=(0, 0))
        wall.multiply(fl, (.62, .58, .62), alpha=.45, blur=30)
        form(wall, rect(-60, fy - 14, 1140, fy + 4), "#e8dcc8", shade="#a89878", light=(0, -.8, .6), core=None, ink=6, ink_col=INK)
        if ctop is not None:
            form(cnt, rect(-60, fy - 30, 660, fy), "#4a5040", shade="#20241c", light=(0, -.6, .8), core=None, ink=6, ink_col=INK)   # the toe-kick
    L = light_dict(glow=[(sun[0], sun[1], 860, "#ffd890", .5, 1.5), (sun[0], sun[1], 260, "#fff4d0", .55, 2.0)],
                   core=[(700, 700, 420, "#ffe0b0", .12)], haze=[(y0, y1, "#ffe8b8", .12)], vig=.14, vig_col=(.08, .06, .05),
                   rays=dict(src=sun, mask=fullm(ws).astype(np.float32), k=.25, length=.5, tint=(1, .88, .62)), bloom=(.8, .3, (1, .88, .62)))
    return dict(back=[(out, dict(blur=bl * 1.3, haze=.15, haze_col="#ffe8c0"))], wall=[(wall, dict(blur=max(0, bl - 1.0)))],
                counter=[(cnt, {})] if ctop is not None else [], L=L, fig_L=(-.25, -.45, .86), rim="#ffd890",
                rd=lambda x, y: rdir(x, y, sun), src=sun, win=(x0, y0, x1, y1), sill=sill, ctop=ctop, blur=bl)

def fruit_bowl(p, x, y, w, seed=0):
    form(p, spline([(x - w / 2, y - 10), (x + w / 2, y - 10), (x + w * .3, y + w * .32), (x - w * .3, y + w * .32)], t=.5), PAL["fruit_bowl"],
         shade="#7a4a1a", light=(-.3, -.6, .7), core=.05, rim="#ffe0a0", rim_dir=(0, -1, 0), rim_px=5, ink=8, ink_col=INK)
    for i, (dx, dy, c_) in enumerate(((-.25, -.1, "#f0a030"), (0, -.2, "#e8c040"), (.25, -.12, "#d84a3a"), (-.08, -.32, "#8ab840"))):
        form(p, ellipse(x + dx * w, y + dy * w, w * .16, w * .15), c_, shade=mix(c_, "#3a1a10", .55), light=(-.3, -.6, .7), core=.05,
             rim="#fff0c8", rim_dir=(0, -1, 0), rim_px=4, ink=6, ink_col=INK)


# ====================================================================================== THE BUS SHELTER (Artist B's, read-only): 27-29, 43-44
_SHELTER = {}
HM = (-.42, 1.26, 2.72)          # Max's seated head (B's SEAT_L + HEAD_SIT)
HT = (.38, 1.26, 2.72)           # Theo's seated head (SEAT_R)
def shelter(lens=None, tod="night", focus=None, dof_k=.8, extra_lights=()):
    """B's Shelter rendered read-only through a lens made by B's Set.frame(head_P, xy, r_px, yaw, pitch, f) (lens = that dict), with
    B's depth of field focused on the head. Returns my set dict + head(P) -> (x, y, r) and pt(P) for staging in the same 3D world."""
    import cast_B as B
    if "S" not in _SHELTER: _SHELTER["S"] = B.Shelter()
    S = _SHELTER["S"]
    d = dict(lens)
    cm = S.frame(d["head"], d["xy"], d["r"], d.get("yaw", 0.0), d.get("pitch", 0.0), d.get("f", 1300.0), roll=d.get("roll", 0.0))
    o = S.render(cm, tod, extra_lights=list(extra_lights))
    bk = o["back"]
    if focus is not False: B.dof(bk, o["zbuf"], cm.depth(d["head"]) if focus is None else focus, k=dof_k)
    base = Plane(); base.rgb[:] = D.C("#141a26"); base.a[:] = 1
    L = dict(o["Lp"]); L.pop("warm", None)
    src = L["glow"][0][:2] if L.get("glow") else (540, 200)
    def head(P, r_m=.12): return S.head_at(cm, P, r_m)
    return dict(back=[(base, {}), (bk, {})], front=[(o["front"], dict(blur=6.0))] if o["front"].a.max() > 0 else [], L=L,
                fig_L=(-.2, -.45, .87), rim="#c8d8f0", rd=lambda x, y: rdir(x, y, src), src=src, head=head, pt=lambda P: cm.pt(P), S=S, cam=cm)


# ====================================================================================== C's props (drawn in the hand's plane, after the arm)
def _lit(p, sh, col, L, rd, rim="#fff0d0", ink=7, core=.05, shade=None, grad=.6):
    return form(p, sh, col, shade=shade or mix(col, "#1a1218", .55), light=L, core=core, grad=grad, rim=rim, rim_dir=(rd[0], rd[1], 0) if rd else None,
                rim_px=5, ink=ink, ink_col=INK)

def travel_mug(p, x, y, s, L=(-.3, -.5, .8), rd=(1, -.3), rim="#fff0d0", steam=False):
    """a plain travel mug (no logo), centre (x, y), height ~ 2.2 s"""
    _lit(p, poly([(x - s * .5, y - s * 1.0), (x + s * .5, y - s * 1.0), (x + s * .42, y + s * 1.1), (x - s * .42, y + s * 1.1)]), "#3a6a8a", L, rd, rim)
    _lit(p, rect(x - s * .56, y - s * 1.22, x + s * .56, y - s * .96), "#2a2e34", L, rd, rim, ink=6)
    p.flat(rect(x - s * .44, y - s * .2, x + s * .44, y + s * .1), "#e8e0d0", alpha=.9)
    if steam:
        for k in range(2): p.stroke([(x - s * .2 + k * s * .4, y - s * 1.3), (x + k * s * .3, y - s * 1.8), (x - s * .1 + k * s * .4, y - s * 2.3)], s * .12, 2, "#ffffff", alpha=.4, taper=(.3, .8))

def mug(p, x, y, s, L=(-.3, -.5, .8), rd=(1, -.3), rim="#fff0d0", col="#e8dcc8"):
    """a plain kitchen mug held at (x, y): body s wide, handle on the right"""
    p.stroke([(x + s * .45, y - s * .3), (x + s * .85, y - s * .1), (x + s * .45, y + s * .35)], s * .14, s * .14, mix(col, "#3a2a20", .3), taper=(0, 0))
    _lit(p, spline([(x - s * .5, y - s * .55), (x + s * .5, y - s * .55), (x + s * .46, y + s * .55), (x - s * .46, y + s * .55)], t=.15), col, L, rd, rim)
    p.flat(ellipse(x, y - s * .5, s * .44, s * .1), "#5a3a24")

def paper_cup(p, x, y, s, L=(-.3, -.5, .8), rd=(1, -.3), rim="#fff0d0"):
    _lit(p, poly([(x - s * .5, y - s * .9), (x + s * .5, y - s * .9), (x + s * .38, y + s * .9), (x - s * .38, y + s * .9)]), "#f0e8d8", L, rd, rim)
    _lit(p, poly([(x - s * .49, y - s * .2), (x + s * .49, y - s * .2), (x + s * .45, y + s * .3), (x - s * .45, y + s * .3)]), "#a87850", L, rd, rim, ink=5)
    _lit(p, rect(x - s * .56, y - s * 1.08, x + s * .56, y - s * .86), "#ffffff", L, rd, rim, ink=6)
    p.stroke([(x - s * .2, y - s * 1.2), (x, y - s * 1.6), (x - s * .1, y - s * 2.0)], s * .1, 2, "#ffffff", alpha=.35, taper=(.3, .8))

def wallet(p, x, y, s, ang=0.0, L=(-.3, -.5, .8), rd=(1, -.3), rim="#fff0d0", open_=True):
    """a brown leather wallet, open (two halves, a blank card edge, no notes printed)"""
    c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def tp(u, v): return (x + u * c - v * sn, y + u * sn + v * c)
    if open_:
        _lit(p, poly([tp(-s, -s * .55), tp(0, -s * .62), tp(0, s * .55), tp(-s, s * .5)]), "#7a4a2a", L, rd, rim)
        _lit(p, poly([tp(0, -s * .62), tp(s, -s * .55), tp(s, s * .5), tp(0, s * .55)]), "#8a5a34", L, rd, rim)
        p.flat(poly([tp(s * .12, -s * .42), tp(s * .86, -s * .38), tp(s * .86, -s * .12), tp(s * .12, -s * .16)]), "#d8dde2")
        p.stroke([tp(-s * .9, s * .1), tp(-s * .1, s * .12)], 3, 3, "#4a2a18", alpha=.6, taper=(0, 0))
    else:
        _lit(p, poly([tp(-s * .6, -s * .5), tp(s * .6, -s * .5), tp(s * .6, s * .5), tp(-s * .6, s * .5)]), "#7a4a2a", L, rd, rim)

def orange(p, x, y, s, L=(-.3, -.5, .8), rd=(1, -.3), rim="#fff0d0"):
    form(p, ellipse(x, y, s, s * .95), "#f08a28", shade="#9a4a14", light=L, core=.1, grad=.7, rim=rim, rim_dir=(rd[0], rd[1], 0), rim_px=5,
         spec=(.25, 30), ink=7, ink_col=INK)
    r_ = np.random.default_rng(int(x) % 97)
    for _ in range(14):
        a, d = r_.uniform(0, 6.28), r_.uniform(0, .8) * s
        p.flat(ellipse(x + math.cos(a) * d, y + math.sin(a) * d, 2.5, 2.5), "#c86a18", alpha=.6)
    p.stroke([(x + s * .1, y - s * .9), (x + s * .3, y - s * 1.15)], 6, 3, "#4a6a2a", taper=(0, .5))
    form(p, ellipse(x + s * .38, y - s * 1.05, s * .3, s * .14, rot=-25), "#5a8a3a", shade="#2a4a1a", light=L, core=.1, ink=4, ink_col=INK)

def grocery_bag(p, x, y, s, L=(-.3, -.5, .8), rd=(1, -.3), rim="#c8d8f0", seed=0, snow=.4):
    """a brown paper grocery bag (x, y = its top centre, s = width), a baguette, an orange and a milk carton showing; snow on the fold"""
    h = s * 1.2
    _lit(p, poly([(x - s * .14, y - s * .7), (x + s * .1, y - s * .78), (x + s * .26, y + s * .1), (x - s * .02, y + s * .14)]), "#e0b070", L, rd, rim)  # baguette
    _lit(p, rect(x + s * .12, y - s * .46, x + s * .42, y + s * .1), "#f2f2f0", L, rd, rim)                                                  # milk carton
    p.flat(rect(x + s * .12, y - s * .2, x + s * .42, y - s * .06), "#4a7ac8")
    orange(p, x - s * .24, y - s * .02, s * .17, L, rd, rim)
    bag = poly([(x - s * .5, y), (x + s * .5, y), (x + s * .46, y + h), (x - s * .46, y + h)])
    _lit(p, bag, "#b8885a", L, rd, rim, grad=.7)
    m = fullm(bag); tex(p, m, amp=.12, scale=24, seed=seed)
    for k in range(3): p.stroke([(x - s * .5 + k * s * .5, y + 6), (x - s * .48 + k * s * .48, y + h - 6)], 3, 3, "#8a5a34", alpha=.35, clip=m, taper=(0, 0))
    p.stroke([(x - s * .5, y + 10), (x + s * .5, y + 10)], 6, 6, "#8a5a34", alpha=.6, clip=m, taper=(0, 0))
    if snow: p.flat(spline([(x - s * .5, y + 4), (x - s * .1, y - 6), (x + s * .5, y + 2), (x + s * .4, y + 14), (x - s * .4, y + 16)], t=.5), PAL["snow"], alpha=snow)

def folder(p, x, y, w, ang=0.0, L=(-.3, -.5, .8), rd=(1, -.3), rim="#fff0d0", col="#3a5a8a"):
    c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def tp(u, v): return (x + u * c - v * sn, y + u * sn + v * c)
    _lit(p, poly([tp(-w * .5, -w * .36), tp(w * .5, -w * .36), tp(w * .5, w * .36), tp(-w * .5, w * .36)]), col, L, rd, rim)
    p.flat(poly([tp(-w * .44, -w * .42), tp(w * .4, -w * .42), tp(w * .4, -w * .36), tp(-w * .44, -w * .36)]), "#f0ece4")

def tie(p, x, y, s, L=(-.3, -.5, .8), rd=(1, -.3), rim="#fff0d0"):
    """a borrowed dark tie over a pale shirt triangle: knot at (x, y)"""
    _lit(p, poly([(x - s * .9, y - s * .7), (x + s * .9, y - s * .7), (x + s * .3, y + s * 3.4), (x - s * .3, y + s * 3.4)]), "#dfe6ee", L, rd, rim, ink=5)
    _lit(p, poly([(x - s * .32, y - s * .28), (x + s * .32, y - s * .28), (x + s * .2, y + s * .32), (x - s * .2, y + s * .32)]), "#2a3450", L, rd, rim, ink=5)
    _lit(p, poly([(x - s * .2, y + s * .3), (x + s * .2, y + s * .3), (x + s * .42, y + s * 3.0), (x, y + s * 3.4), (x - s * .42, y + s * 3.0)]), "#2a3450", L, rd, rim, ink=5)
    for k in range(4): p.stroke([(x - s * .3, y + s * (.8 + k * .6)), (x + s * .3, y + s * (.6 + k * .6))], 3, 3, "#4a5a80", alpha=.6, taper=(0, 0))

def blower(p, x, y, s, ang, state="out", col="#f2d04a", L=(-.3, -.5, .8), rd=(1, -.3), rim="#fff0d0"):
    """a party blower from a mouth at (x, y) toward ang (deg, 0 = right): 'rolled' (a curl), 'out' (straight, a fringe tip), 'droop' (hanging)"""
    c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    if state == "rolled":
        p.stroke([(x, y), (x + c * s * .35, y + sn * s * .35)], s * .12, s * .12, "#ffffff", taper=(0, 0))
        form(p, ellipse(x + c * s * .5, y + sn * s * .5 + s * .08, s * .18, s * .18), col, shade=mix(col, "#3a2010", .5), light=L, core=.1, ink=5, ink_col=INK)
        return
    if state == "out":
        pts = [(x, y), (x + c * s * .5, y + sn * s * .5 - s * .04), (x + c * s, y + sn * s)]
    else:
        pts = [(x, y), (x + c * s * .3, y + sn * s * .3 + s * .1), (x + c * s * .38, y + s * .75)]
    p.stroke(pts, s * .13, s * .1, mix(col, "#3a2010", .35), taper=(0, 0))
    p.stroke(pts, s * .1, s * .07, col, taper=(0, 0))
    for k in range(3):                         # the stripes
        t = .3 + k * .22; i = min(1, int(t * 2)); a_, b_ = pts[i], pts[i + 1]; u = t * 2 - i
        q = (a_[0] + (b_[0] - a_[0]) * u, a_[1] + (b_[1] - a_[1]) * u)
        p.flat(ellipse(q[0], q[1], s * .055, s * .055), "#ffffff", alpha=.8)
    tip = pts[-1]
    for k in range(4):
        aa = math.atan2(pts[-1][1] - pts[-2][1], pts[-1][0] - pts[-2][0]) + (k - 1.5) * .35
        p.stroke([tip, (tip[0] + math.cos(aa) * s * .16, tip[1] + math.sin(aa) * s * .16)], 4, 2, col, taper=(0, .6))
    p.flat(ellipse(x, y, s * .08, s * .06), "#ffffff")

def popper(p, x, y, s, fired=False, L=(-.3, -.5, .8), rd=(1, -.3), rim="#fff0d0", seed=0):
    """a confetti popper cone held at (x, y) pointing up-right; fired = a burst of confetti and streamers"""
    a = math.radians(-50); c, sn = math.cos(a), math.sin(a)
    tip = (x + c * s * 1.2, y + sn * s * 1.2)
    _lit(p, poly([(x - sn * s * .12, y + c * s * .12), (x + sn * s * .12, y - c * s * .12), (tip[0] + sn * s * .32, tip[1] - c * s * .32), (tip[0] - sn * s * .32, tip[1] + c * s * .32)]),
         "#e85a9a", L, rd, rim)
    for k in range(3): p.stroke([(x + c * s * (.3 + k * .3), y + sn * s * (.3 + k * .3) - 10), (x + c * s * (.3 + k * .3) + 10, y + sn * s * (.3 + k * .3))], 4, 4, "#ffd040", taper=(0, 0))
    if fired:
        r_ = np.random.default_rng(seed)
        for k in range(46):
            aa = a + r_.uniform(-.7, .7); d = r_.uniform(.3, 2.4) * s
            px_, py_ = tip[0] + math.cos(aa) * d, tip[1] + math.sin(aa) * d
            col = ["#ffd040", "#40c8e0", "#f06aa0", "#8ad040", "#b07aff", "#ff8a3a"][k % 6]
            p.flat(ellipse(px_, py_, r_.uniform(5, 10), r_.uniform(3, 6), rot=r_.uniform(0, 180)), col)
        for k in range(4):
            aa = a + r_.uniform(-.5, .5)
            pts = [tip] + [(tip[0] + math.cos(aa) * s * (.5 + j * .5) + r_.uniform(-20, 20), tip[1] + math.sin(aa) * s * (.5 + j * .5) + r_.uniform(-20, 20)) for j in range(4)]
            p.stroke(pts, 5, 3, ["#ffd040", "#40c8e0", "#f06aa0", "#b07aff"][k], taper=(0, .5))

def confetti(p, box, n, seed=0, fall=0.0):
    """confetti pieces in a box, falling by `fall` px on drawn paths"""
    r_ = np.random.default_rng(seed); x0, y0, x1, y1 = box
    for k in range(n):
        x = r_.uniform(x0, x1) + math.sin(fall / 40.0 + k) * 10; y = r_.uniform(y0, y1) + fall * r_.uniform(.7, 1.2)
        col = ["#ffd040", "#40c8e0", "#f06aa0", "#8ad040", "#b07aff", "#ff8a3a"][k % 6]
        p.flat(ellipse(x, y, r_.uniform(5, 9), r_.uniform(2.5, 5), rot=(r_.uniform(0, 180) + fall * 3) % 180), col)

def cobweb(p, a, b, sag=20, n=5, col="#eef2f6", alpha=.7, torn=False):
    """a few silk threads strung from a to b (torn: two loose ends hanging)"""
    for k in range(n):
        off = (k - n / 2) * 4
        if torn:
            mx = a[0] + (b[0] - a[0]) * .35; p.stroke([(a[0], a[1] + off), (mx, a[1] + sag * 1.6 + off * 2)], 2, 1, col, alpha=alpha, taper=(0, .5))
            mx2 = a[0] + (b[0] - a[0]) * .7; p.stroke([(b[0], b[1] + off), (mx2, b[1] + sag * 1.8 + off * 2)], 2, 1, col, alpha=alpha, taper=(0, .5))
        else:
            mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + sag + off)
            p.stroke([(a[0], a[1] + off * .3), mid, (b[0], b[1] + off * .3)], 2, 1.2, col, alpha=alpha, taper=(0, 0))
    if not torn:
        for t in (.3, .55, .8):
            pa = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t + sag * 4 * t * (1 - t))
            p.stroke([(pa[0], pa[1] - 10), (pa[0] + 6, pa[1] + 12)], 1.6, 1.0, col, alpha=alpha * .8, taper=(0, 0))

def spider(p, x, y, s, thread_top=None):
    if thread_top is not None: p.stroke([thread_top, (x, y - s)], 1.6, 1.6, "#eef2f6", alpha=.8, taper=(0, 0))
    for sg in (-1, 1):
        for k in range(4):
            a = (k - 1.5) * .45
            p.stroke([(x, y), (x + sg * s * 1.2 * math.cos(a), y + s * 1.0 * math.sin(a) - s * .4), (x + sg * s * 1.6 * math.cos(a), y + s * 1.3 * math.sin(a) + s * .3)],
                     s * .14, s * .08, "#2a2226", taper=(0, .3))
    p.flat(ellipse(x, y, s * .55, s * .6), "#2a2226"); p.flat(ellipse(x, y - s * .7, s * .35, s * .32), "#2a2226")
    p.flat(ellipse(x - s * .12, y - s * .78, s * .09, s * .09), "#ffffff"); p.flat(ellipse(x + s * .12, y - s * .78, s * .09, s * .09), "#ffffff")

def blanket(p, sh, L=(-.3, -.5, .8), rd=(1, -.3), rim="#ffc070", col="#8a6aa0", folds=()):
    m = fullm(sh)
    form(p, sh, col, shade=mix(col, "#140c18", .55), light=L, core=.0, grad=.7, rim=rim, rim_dir=(rd[0], rd[1], 0), rim_px=7, ink=10, ink_col=INK)
    tex(p, m, amp=.1, scale=30, seed=7)
    for f_ in folds: MC.folds(p, m, [f_], w=26, dark=mix(col, "#140c18", .6), lit="#ffffff", a=.4, blur=6)
    return m

def key_ring_c(p, x, y, s, swing=0.0, L=(-.3, -.5, .8), rd=(1, -.3), rim="#fff0d0", loop=True):
    """fallback key ring (A's key_loop is used when it exists): a steel ring, his own key, and THE SPARE KEY on its short loop of tan rope
    cord with one green strand, tied in a small knot, swinging by `swing` degrees"""
    p.stroke([(x - s * .3, y), (x, y - s * .3), (x + s * .3, y), (x, y + s * .3), (x - s * .3, y)], s * .07, s * .07, "#b8bcc0", taper=(0, 0))
    if loop and getattr(MC, "CAST_READY", False):
        try:
            MC.key_loop(p, x, y + s * .3, s * 1.6, ang=swing, L=L, rd=rd); return
        except Exception: pass
    a = math.radians(90 + swing); c, sn = math.cos(a), math.sin(a)
    top = (x, y + s * .3); bot = (x + c * s * 1.1, y + s * .3 + sn * s * 1.1)
    for k, col in enumerate((PAL["rope_tan"], PAL["rope_green"], PAL["rope_tan"])):
        off = (k - 1) * s * .07
        p.stroke([(top[0] + off, top[1]), (bot[0] + off - s * .2, bot[1]), (bot[0] + off, bot[1] + s * .12)], s * .1, s * .1, col, taper=(0, 0))
    p.ink(ellipse(bot[0], bot[1], s * .16, s * .14), 3, INK)
    form(p, ellipse(bot[0], bot[1], s * .16, s * .14), PAL["knot_tan"], shade=PAL["rope_tan_sh"], light=L, core=.1, ink=4, ink_col=INK)
    kb = (bot[0] + c * s * .35, bot[1] + sn * s * .35)
    form(p, ellipse(kb[0], kb[1], s * .2, s * .18), "#d8c070", shade="#7a6020", light=L, core=.1, ink=5, ink_col=INK)
    p.stroke([kb, (kb[0] + c * s * .8, kb[1] + sn * s * .8)], s * .12, s * .1, "#d8c070", taper=(0, 0))


# ====================================================================================== the people: ONLY A's cast (a grey stand-in for staging until CAST_READY)
STANDIN = {"max": PAL["max_coral"], "theo": PAL["theo_green"], "gym": PAL["gym_hoodie"], "selfie": PAL["selfie_puffer"], "suit": PAL["suit_navy"],
           "boba": PAL["boba_cardigan"], "gamer": PAL["gamer_purple"], "beats": PAL["beats_sequin"]}

def standin(who, p, hx, hy, r, yaw=0.0, L=(-.3, -.5, .8), rd=(1, -.3), rim="#fff0d0", bottom=6.0, arms=(), head=True, body=True, **kw):
    """STAGING ONLY (never exported; render refuses while it is used): a bean body in the character's colour, a white ball head with two
    dots, ball hands at the arm targets. Returns anchors like A's cast."""
    col = STANDIN.get(who, "#888888")
    if body:
        b = spline([(hx - r * 1.1, hy + r * .9), (hx - r * 1.7, hy + r * 1.8), (hx - r * 1.8, hy + r * bottom), (hx + r * 1.8, hy + r * bottom),
                    (hx + r * 1.7, hy + r * 1.8), (hx + r * 1.1, hy + r * .9)], t=.5)
        form(p, b, col, light=L, core=.05, rim=rim, rim_dir=(rd[0], rd[1], 0), ink=10, ink_col=INK)
    hands = []
    for a in arms or ():
        hx_, hy_ = a["hand"]; hr = a.get("hr", r * .3)
        sx = hx + (r * 1.4 if hx_ > hx else -r * 1.4); sy = hy + r * 1.6
        p.stroke([(sx, sy), ((sx + hx_) / 2, (sy + hy_) / 2 + r * .2), (hx_, hy_)], r * .42, r * .36, col, taper=(0, 0))
        form(p, ellipse(hx_, hy_, hr, hr), MC.SKIN, light=L, core=.2, ink=8, ink_col=INK)
        if a.get("hold"): a["hold"](p, (hx_, hy_))
        hands.append((hx_, hy_, hr))
    if head:
        form(p, ellipse(hx, hy, r, r), MC.SKIN, light=L, core=.15, rim=rim, rim_dir=(rd[0], rd[1], 0), ink=10, ink_col=INK)
        ex = math.sin(math.radians(yaw)) * r * .5
        for sg in (-1, 1): p.flat(ellipse(hx + ex + sg * r * .3 * math.cos(math.radians(yaw)), hy - r * .05, r * .08, r * .12), D.INK)
    return dict(head=(hx, hy, r), hands=hands, chest=(hx, hy + r * 1.8), mask=p.a)

USED_STANDIN = []

def person(who, p, s, hx, hy, r, yaw=0.0, pitch=0.0, spec=None, **kw):
    """one call for every figure: A's max_hero / theo / friend when CAST_READY, else the grey stand-in (staging). s = the set dict (its fig_L,
    rim and rd(x, y) light the figure as the set does)."""
    L = kw.pop("L", s["fig_L"]); rd = kw.pop("rd", s["rd"](hx, hy)[:2])
    if getattr(MC, "CAST_READY", False) or os.environ.get("C_FORCE_CAST"):
        if who == "max": return MC.max_hero(p, hx, hy, r, yaw=yaw, pitch=pitch, spec=spec, L=L, rd=rd, **kw)
        if who == "theo":
            kw.setdefault("carab", False)            # his keys at the belt fall in the caption band under a chest-up framing
            return MC.theo(p, hx, hy, r, yaw=yaw, pitch=pitch, spec=spec, L=L, rd=rd, **kw)
        return MC.friend(who, p, hx, hy, r, yaw=yaw, pitch=pitch, spec=spec, L=L, rd=rd, **kw)
    USED_STANDIN.append(who)
    keep = {k: kw[k] for k in ("bottom", "arms", "head", "body") if k in kw}
    return standin(who, p, hx, hy, r, yaw, L, rd, s.get("rim", "#fff0d0"), **keep)
