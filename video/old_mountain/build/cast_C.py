"""cast_C.py - Artist C's own sets for old_mountain (the modern rhymes, shots 52-56). OWNER: Artist C.

The people, the letter, the wristband and the box come from Artist A's shared cast (mountain_cast.py, read-only). This file paints only
the PLACES, as depthlight planes (premultiplied RGB + alpha, 1080x1920), each with its own light rig for mountain_cast.light_pass:
  shelter(tod)     52  a glass bus shelter at cool dawn, no signs: roof underside and fascia, back glass with the waking street behind
                       it (pink-teal dawn, warm windows), steel posts, a slat bench, wet paving in cool shade
  mbed(...)        53  the modern bedroom seen straight down, built to TOPDOWN_LOCK (head (540, 430) r 120, chest prop (540, 800)):
                       board floor, bed frame, sheet, pillow, a grey duvet as its OWN plane (laid over the man, under his hands),
                       a bedside table with a glass of water, grey window light from the right
  park(sun)        54  a grassy park slope at dawn from low on the path: pink-teal sky with lit cloud banks, a tree line on the crest,
                       a lamp post, the path climbing to the crest; sun = 0 (below the crest) .. 1 (its edge cleared)
  street(tod)      55  tod='noon': an office back-step, a plain grey wall with a shut steel door, flat grey noon
                   56  tod='evening': the same wall at warm evening with a cloth awning and a string of warm bulbs
Every set returns dict(back=[(Plane, opts)], front=[(Plane, opts)] (drawn over the people), L=light rig, fig_L=key for figures,
rim=rim colour, rd(x, y)=rim direction toward the source, ...). No grain anywhere; no readable text, no signs, no logos, no numbers."""
import sys, os, math
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import mountain_cast as MC
from mountain_cast import D, Plane, form, ellipse, spline, poly, rast, mix, Mask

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


# ====================================================================================== 52: THE BUS SHELTER AT DAWN
SH_SUN = (650, 905)           # the dawn source low behind the street (between the two figures)
SH_HORIZON = 960              # the far street's base line seen through the glass
SH_GLASS = (318, 1150)        # the back glass from the top rail to the bottom rail
SH_GROUND = 1170              # where the back of the shelter meets the paving

def shelter(tod="dawn", seed=52):
    sky_p, far, glass, frame_p, ground, bench, roof = (Plane() for _ in range(7))
    # sky: teal above, pink-peach at the street line, cloud banks lit from below by the low sun
    sky(sky_p, (-60, -60, 1140, SH_HORIZON + 40),
        [(0, "#557f96"), (.35, "#8eaab4"), (.68, "#e6b6aa"), (.85, "#f6cdb2"), (1, "#fbe0c4")], SH_SUN,
        banks=[(420, 46, 4, "#8e8aa0", "#ffd2b4", "#6a6e8c"), (640, 60, 3, "#a28a9c", "#ffdcbc", "#7a7290")], seed=seed)
    # the waking street beyond the glass: two rows of low-rise blocks in haze, a few warm windows, lamp posts
    building_row(far, SH_HORIZON, (690, 820), "#7c87a2", "#ffd8a0", seed=seed + 1, win_p=.08)
    building_row(far, SH_HORIZON + 8, (800, 900), "#5d6984", "#ffc887", seed=seed + 2, win_p=.14, w=(90, 200))
    far.flat(rect(-40, SH_HORIZON, 1120, SH_GROUND), "#6d7484")                                      # the far road
    fr = fullm(rect(-40, SH_HORIZON, 1120, SH_GROUND))
    far.add(rect(-40, SH_HORIZON + 6, 1120, SH_HORIZON + 22), "#ffd8c0", alpha=.35, blur=6)          # wet road sheen at the horizon
    strokes(far, fr, (-40, SH_HORIZON + 30, 1120, SH_GROUND - 10), 30, (60, 200), (3, 6), ("#8a90a0", "#5a6070"), ang=(-.03, .03), a=(.3, .6), seed=seed + 3)
    for x in (130, 880):                                                                              # two far street lamps, still lit
        far.flat(rect(x - 4, 700, x + 4, SH_HORIZON), "#3e4558")
        far.flat(ellipse(x + 14, 702, 18, 6), "#3e4558")
        far.add(ellipse(x + 18, 708, 10, 5), "#ffe0a8", alpha=.9, blur=2)
    tex(far, far.a, amp=.06, scale=60, seed=seed + 4)

    # the back glass: a faint cool tint, dirt mottle, long diagonal reflections
    gm = fullm(rect(-40, SH_GLASS[0], 1120, SH_GLASS[1]))
    glass.flat(rect(-40, SH_GLASS[0], 1120, SH_GLASS[1]), "#a8c0cc", alpha=.16)
    r_ = np.random.default_rng(seed + 5)
    for i in range(7):
        x = r_.uniform(-200, 1100); wdt = r_.uniform(30, 110)
        glass.flat(poly([(x, SH_GLASS[0]), (x + wdt, SH_GLASS[0]), (x + wdt - 260, SH_GLASS[1]), (x - 260, SH_GLASS[1])]), "#f4f0ff",
                   alpha=r_.uniform(.05, .13), clip=gm, blur=6)
    for i in range(26):
        x, y = r_.uniform(0, 1080), r_.uniform(SH_GLASS[0] + 400, SH_GLASS[1])
        glass.flat(ellipse(x, y, r_.uniform(20, 70), r_.uniform(8, 30)), "#9aa0a8", alpha=r_.uniform(.04, .1), clip=gm, blur=8)

    # steel frame: two posts, the top and bottom rails (one shape each, cool steel with a pink rim from the dawn)
    st, st_sh = "#5a6676", "#2a303c"
    for (x0, x1) in ((-10, 46), (1032, 1092)):
        form(frame_p, rect(x0, SH_GLASS[0] - 10, x1, SH_GROUND + 4), st, shade=st_sh, light=(.5, -.4, .75), core=.1, grad=.7,
             rim="#ffc8b0", rim_dir=rdir((x0 + x1) / 2, 800, SH_SUN), rim_px=5, ink=7, ink_col=INK)
    form(frame_p, rect(-40, SH_GLASS[0] - 14, 1120, SH_GLASS[0] + 12), st, shade=st_sh, light=(0, -.8, .6), core=.05, grad=.6, ink=7, ink_col=INK)
    form(frame_p, rect(-40, SH_GLASS[1] - 10, 1120, SH_GLASS[1] + 14), st, shade=st_sh, light=(0, -.8, .6), core=.05, grad=.6,
         rim="#ffd0b8", rim_dir=(0, -1, 0), rim_px=4, ink=7, ink_col=INK)

    # the paving: square slabs in perspective toward a vanishing point at eye height, wet, cool, darker toward the lens
    vp = (540, 720)
    gsh = rect(-60, SH_GROUND, 1140, 1980); gmk = fullm(gsh)
    ground.grad(gsh, [(0, "#8c919c"), (.25, "#7b808e"), (1, "#4c5160")], (0, SH_GROUND), (0, 1980))
    poster_tex(ground, gmk, ["#9096a2", "#6e7484", "#5a6070", "#8a8e98"], scale=140, seed=seed + 6, a=.35)
    for i in range(-14, 16):                                   # joints running toward the lens
        xb = 540 + i * 150
        x_far = vp[0] + (xb - vp[0]) * (SH_GROUND - vp[1]) / (1980 - vp[1])
        ground.stroke([(x_far, SH_GROUND), (xb, 1980)], 2.5, 6, "#3c4050", alpha=.55, clip=gmk, taper=(0, 0))
    y = SH_GROUND; d = 26
    while y < 1980:                                            # cross joints, spaced wider toward the lens
        ground.stroke([(-60, y), (1140, y)], 2 + (y - SH_GROUND) / 260, None, "#3c4050", alpha=.5, clip=gmk, taper=(0, 0))
        ground.stroke([(-60, y + 3), (1140, y + 3)], 1.5, None, "#b8bcc8", alpha=.25, clip=gmk, taper=(0, 0))
        y += d; d *= 1.32
    for i in range(6):                                         # puddle sheens catching the pink sky
        x, yy = r_.uniform(80, 1000), r_.uniform(1200, 1900)
        ground.add(ellipse(x, yy, r_.uniform(60, 160), r_.uniform(8, 22)), "#f0c8c0", alpha=r_.uniform(.12, .25), blur=6, clip=gmk)
    ground.multiply(rect(-60, SH_GROUND, 1140, SH_GROUND + 60), (.55, .58, .68), alpha=.6, blur=18)         # the shelter's shade line
    cool_band(ground, 1240, 1500, (.6, .66, .82), .5)

    # the slat bench along the back glass (the woman sits at its right end)
    bx0, bx1, by = 560, 1110, 1128
    for j, (y0_, y1_) in enumerate(((by, by + 20), (by + 26, by + 46), (by + 52, by + 72))):
        form(bench, rect(bx0 + j * 6, y0_, bx1, y1_), "#6e7c8c", shade="#343c4a", light=(0, -.8, .6), core=.1, grad=.6,
             rim="#ffd2bc", rim_dir=(0, -1, 0), rim_px=3, ink=5, ink_col=INK)
    for x in (620, 1000):
        form(bench, rect(x - 9, by + 70, x + 9, SH_GROUND + 30), "#3a424e", shade="#1e222a", light=(.5, -.3, .8), core=.1, ink=5, ink_col=INK)
        ground.multiply(ellipse(x, SH_GROUND + 32, 40, 9), (.45, .45, .55), alpha=.7, blur=5)

    # the roof seen from just below: dark underside panels running to the fascia, the fascia's lit lower edge
    rsh = poly([(-60, -60), (1140, -60), (1140, 300), (-60, 300)]); rm = fullm(rsh)
    roof.grad(rsh, [(0, "#2a2e3a"), (1, "#454a5a")], (0, -60), (0, 300))
    for i in range(-6, 8):
        x = 540 + i * 190
        roof.stroke([(540 + (x - 540) * .55, -60), (x, 250)], 5, 9, "#1c1f28", alpha=.7, clip=rm, taper=(0, 0))
        roof.stroke([(540 + (x - 540) * .55 + 8, -60), (x + 12, 250)], 2, 4, "#6a7084", alpha=.35, clip=rm, taper=(0, 0))
    form(roof, rect(-60, 240, 1140, 312), "#4e5566", shade="#262a34", light=(0, .8, .6), core=.05, grad=.6,
         rim="#ffd0bc", rim_dir=(0, 1, 0), rim_px=5, ink=8, ink_col=INK)
    roof.flat(rect(380, 150, 700, 182), "#8e94a2"); roof.ink(rect(380, 150, 700, 182), 4, INK)      # the strip light, off
    tex(roof, rm, amp=.06, scale=70, seed=seed + 8)

    back = [(sky_p, dict(blur=1.5)), (far, dict(blur=2.2, haze=.38, haze_col="#e8c2b6")), (glass, {}), (ground, {}), (bench, dict(blur=.6)),
            (frame_p, {}), (roof, {})]
    smask = np.clip(sky_p.a - far.a, 0, 1) * (np.arange(H)[:, None] < SH_HORIZON)
    L = light_dict(glow=[(SH_SUN[0], SH_SUN[1], 520, "#ffc8a0", .55, 1.6), (SH_SUN[0], SH_SUN[1], 170, "#fff0d8", .5, 2.0)],
                   haze=[(SH_HORIZON - 200, SH_HORIZON + 40, "#f2c8bc", .22)],
                   rays=dict(src=SH_SUN, mask=smask.astype(np.float32), k=.35, length=.6, tint=(1, .84, .72)),
                   vig=.18, vig_col=(.05, .06, .1), sat=.94)
    return dict(back=back, front=[], L=L, sun=SH_SUN, fig_L=(-.25, -.45, .86), rim="#ffd0b8", rd=lambda x, y: rdir(x, y, SH_SUN),
                fill="#9fb2d0")


# ====================================================================================== 53: THE MODERN BED, TOP-DOWN (TOPDOWN_LOCK)
TD = MC.TOPDOWN_LOCK
BED = (150, 150, 930, 1620)          # the bed frame's outer box on screen
DUVET_TOP = 668                      # the duvet's turned-down edge (the man's chest; the letter sits at TD chest_prop)
WIN_DIR = (1.0, -.25)                # grey window light from the right

def mbed(seed=53):
    floor, bed, duvet = Plane(), Plane(), Plane()
    x0, y0, x1, y1 = BED
    # the floor: long oak boards (top-down), each its own tone, grain, gaps; a woven rug below the foot
    fsh = rect(-40, -40, 1120, 1960); fm = fullm(fsh)
    floor.flat(fsh, "#7e6a58")
    r_ = np.random.default_rng(seed)
    bw = 92; xx = -40
    while xx < 1120:
        c_ = mix("#8a7460", ["#6e5a48", "#9a846c", "#7a6450"][r_.integers(3)], r_.uniform(.2, .6))
        floor.flat(rect(xx, -40, xx + bw - 3, 1960), c_)
        yy = -40 + r_.uniform(0, 600)
        while yy < 1960:
            floor.stroke([(xx, yy), (xx + bw - 3, yy)], 2.5, None, "#3c2e24", alpha=.6, taper=(0, 0)); yy += r_.uniform(500, 900)
        xx += bw
    strokes(floor, fm, (-40, -40, 1120, 1960), 260, (80, 260), (1.5, 3.5), ("#5a4636", "#a08a72"), ang=(1.52, 1.62), a=(.2, .45), seed=seed + 1)
    for k in range(13):
        floor.stroke([(-40 + k * bw - 3, -40), (-40 + k * bw - 3, 1960)], 3, None, "#2c221c", alpha=.75, taper=(0, 0))
    rug = rect(220, 1600, 860, 1990)
    form(floor, rug, "#7c8494", shade="#4a5060", light=(.6, -.3, .75), core=None, grad=.4, ink=6, ink_col=INK)
    rm = fullm(rug)
    for k, yy in enumerate(range(1640, 1990, 36)):
        floor.stroke([(220, yy), (860, yy)], 8, None, ["#9aa2b0", "#5e6676"][k % 2], alpha=.45, clip=rm, taper=(0, 0))
    tex(floor, fm, amp=.06, scale=80, seed=seed + 2)

    # the bed: frame, sheet, pillow
    form(bed, rect(x0, y0, x1, y1), "#6e5a4a", shade="#3a2e28", light=(.6, -.3, .75), core=.05, grad=.5, ink=9, ink_col=INK)
    form(bed, rect(x0 - 6, y0 - 34, x1 + 6, y0 + 22), "#5e4c40", shade="#30261f", light=(.6, -.3, .75), core=.05, grad=.5, ink=9, ink_col=INK)
    sheet = rect(x0 + 24, y0 + 24, x1 - 24, y1 - 22)
    form(bed, sheet, "#d6dade", shade="#8e96a8", light=(.7, -.2, .7), core=None, grad=.5, ink=6, ink_col=INK)
    sm = fullm(sheet)
    strokes(bed, sm, (x0 + 30, y0 + 30, x1 - 30, DUVET_TOP + 40), 14, (60, 160), (5, 12), ("#a8b0bc",), ang=(-.6, .6), a=(.25, .45), seed=seed + 3, curve=.12)
    hx, hy = TD["head"]
    pil = spline([(hx - 270, hy - 120), (hx, hy - 138), (hx + 270, hy - 118), (hx + 286, hy + 4), (hx + 262, hy + 118), (hx, hy + 128),
                  (hx - 262, hy + 116), (hx - 284, hy)])
    form(bed, pil, "#eef0f2", shade="#a6aec0", light=(.75, -.25, .6), core=-.1, grad=.6, bounce="#c8ccd8", rim="#ffffff",
         rim_dir=(1, -.2, 0), rim_px=8, ink=8, ink_col=INK, smooth=.3)
    pm = fullm(pil)
    for a_ in (-.5, .3, 2.6, 3.5):                                                   # pillow pulls toward the corners
        bed.stroke([(hx + math.cos(a_) * 120, hy + math.sin(a_) * 60), (hx + math.cos(a_) * 250, hy + math.sin(a_) * 105)], 14, 4, "#a4acbc",
                   alpha=.4, clip=pm, blur=3)
    bed.multiply(ellipse(hx, hy + 10, 175, 82), (.78, .8, .88), alpha=.6, blur=26, clip=pm)        # the dent his head makes

    # the bedside table (right, part off frame) with a glass of water
    form(bed, rect(950, 300, 1120, 640), "#7a6250", shade="#43342a", light=(.6, -.3, .75), core=.05, grad=.5, ink=8, ink_col=INK)
    tm = fullm(rect(950, 300, 1120, 640))
    strokes(bed, tm, (950, 300, 1120, 640), 30, (40, 120), (1.5, 3), ("#5a4636", "#a08a72"), ang=(-.05, .05), a=(.2, .4), seed=seed + 4)
    form(bed, ellipse(1012, 420, 44, 44), "#c8d6dc", shade="#7a8a98", light=(.6, -.3, .75), core=None, grad=.6, ink=6, ink_col=INK, alpha=.85)
    form(bed, ellipse(1012, 420, 34, 34), "#9fb8c4", shade="#6a8494", light=(-.5, .3, .8), core=None, grad=.7, ink=0)
    bed.add(ellipse(1024, 408, 10, 6, -30), "#ffffff", alpha=.8, blur=1)
    bed.multiply(ellipse(990, 440, 50, 38), (.6, .58, .62), alpha=.0)

    # the duvet: its own plane (laid over the man's body), grey-blue, turned down at the chest, the body's ridge under it
    dv = spline([(x0 + 8, DUVET_TOP + 8), (540, DUVET_TOP - 10), (x1 - 8, DUVET_TOP + 6), (x1 + 18, 1100), (x1 + 4, 1560), (540, 1600),
                 (x0 - 4, 1560), (x0 - 18, 1100)], t=.6)
    form(duvet, dv, "#8e97a6", shade="#4e566a", light=(.75, -.25, .6), core=.0, grad=.55, bounce="#7a8298", ink=9, ink_col=INK, smooth=.35)
    dm = fullm(dv)
    # the body ridge: chest and hips, then two legs to the feet; lit on the window side, a long shadow on the other
    for pts, wd in (([(540, 740), (540, 1000), (545, 1150)], 220), ([(500, 1150), (480, 1330), (470, 1470)], 90),
                    ([(590, 1150), (608, 1330), (618, 1470)], 90)):
        duvet.stroke([(x + 34, y) for x, y in pts], wd * .9, wd * .7, "#e4ecf6", alpha=.32, clip=dm, blur=22)
        duvet.stroke([(x - wd * .55, y) for x, y in pts], wd * .5, wd * .4, "#3a4052", alpha=.32, clip=dm, blur=24)
    duvet.add(ellipse(478, 1488, 44, 30), "#dde4ee", alpha=.3, blur=10, clip=dm); duvet.add(ellipse(626, 1488, 44, 30), "#dde4ee", alpha=.3, blur=10, clip=dm)
    MC.folds(duvet, dm, [[(200, 900), (300, 960), (360, 1080)], [(880, 860), (800, 980), (760, 1120)], [(230, 1300), (330, 1360), (400, 1480)],
                         [(860, 1260), (760, 1340), (700, 1500)], [(300, 760), (380, 820)], [(800, 740), (720, 800)]],
             w=34, dark="#3a4052", lit="#eef2fa", a=.42, blur=7, light2=WIN_DIR)
    poster_tex(duvet, dm, ["#98a0b0", "#7e8698", "#8a92a4"], scale=110, seed=seed + 5, a=.25)
    for k in range(5):                                         # quilting channels across the duvet, faint
        yy = DUVET_TOP + 160 + k * 180
        duvet.stroke([(x0, yy), (540, yy + 14), (x1, yy)], 5, None, "#5a6276", alpha=.28, clip=dm, blur=2, taper=(0, 0))
    turn = spline([(x0 + 2, DUVET_TOP - 4), (540, DUVET_TOP - 24), (x1 - 2, DUVET_TOP - 6), (x1 + 8, DUVET_TOP + 70), (540, DUVET_TOP + 58),
                   (x0 - 8, DUVET_TOP + 70)], t=.5)
    form(duvet, turn, "#dfe4ea", shade="#98a2b4", light=(.75, -.25, .6), core=.05, grad=.6, rim="#ffffff", rim_dir=(1, -.2, 0), rim_px=6,
         ink=8, ink_col=INK, smooth=.3)
    duvet.multiply(rect(-40, 1250, 1120, 1600), (.62, .68, .84), alpha=.5, blur=50, clip=dm)              # the foot in cool shade
    # grey window light from the right: a slanted pale block with a mullion shadow, over the floor and the bed (place only)
    for p_ in (floor, bed):
        p_.add(poly([(1120, 180), (1120, 1500), (420, 1720), (420, 400)]), "#dfe6f2", alpha=.18, blur=60)
        p_.multiply(poly([(1120, 820), (1120, 860), (420, 1060), (420, 1020)]), (.82, .84, .9), alpha=.5, blur=10)
    floor.multiply(rect(-40, -40, 1120, 1960), (.86, .88, .94), alpha=.0)
    bed.multiply(poly([(x0 - 40, y0), (x0 + 40, y0), (x0 + 40, y1), (x0 - 40, y1)]), (.6, .62, .72), alpha=.55, blur=26)   # the bed's shadow side
    back = [(floor, {}), (bed, {})]
    front = [(duvet, {})]
    L = light_dict(glow=[(1150, 700, 900, "#c8d4e8", .35, 1.4)], haze=[], vig=.2, vig_col=(.05, .06, .09), sat=.9, bloom=(.86, .2, (.9, .94, 1)))
    return dict(back=back, front=front, L=L, fig_L=(.55, -.3, .78), rim="#e8f0ff", rd=lambda x, y: (1.0, -.2, 0.0), duvet_mask=duvet.a)


# ====================================================================================== 54: THE PARK SLOPE AT DAWN
PK_CREST = lambda x: 958 - 60 * math.sin((x + 120) / 1300 * math.pi) + 26 * math.sin(x / 210)     # the crest line, a long soft rise
PK_SUN = (842, 952)

def park(sun=0.0, seed=54):
    sky_p, far, slope, lamp, path = Plane(), Plane(), Plane(), Plane(), Plane()
    sx = PK_SUN[0]; sy = PK_CREST(sx) + 34 - 80 * sun          # below the crest (0) -> its edge cleared (1)
    sky(sky_p, (-60, -60, 1140, 1100),
        [(0, "#4e7890"), (.3, "#86a8b6"), (.62, "#d8aeb0"), (.8, "#f4c4ae"), (1, "#ffdcb8")], (sx, sy),
        banks=[(300, 40, 4, "#8a86a0", "#ffd0b6", "#66698a"), (520, 54, 4, "#a08aa0", "#ffd8be", "#78708e"), (760, 64, 3, "#b08c9c", "#ffe0c4", "#866e86")],
        seed=seed)
    if sun > 0:                                                # the sun's disc, its edge clearing the crest
        sky_p.flat(ellipse(sx, sy, 58, 58), "#fff6e2"); sky_p.ink(ellipse(sx, sy, 58, 58), 3, "#ffd8a0", alpha=.8)
    # far tree line on the crest (blue-green, pink rim on top), with a gap where the sun comes up
    cm = fullm(poly([(-60, 1100)] + [(x, PK_CREST(x) + 6) for x in range(-60, 1160, 40)] + [(1140, 1100)]))
    for (cx, w_, h_) in ((60, 210, 150), (250, 170, 120), (420, 150, 96), (640, 120, 80), (1030, 200, 160)):
        tree_clump(far, cx, PK_CREST(cx) - h_ * .35, w_, h_, "#3c5662", "#6a7c88", seed=seed + cx, n=10, rim="#ffc8a8", rim_dir=rdir(cx, PK_CREST(cx), (sx, sy))[:2])
    tex(far, far.a, amp=.08, scale=40, seed=seed + 2)
    # the slope: cool green in the sun's shadow, a lit pink-gold lip on the crest, grass strokes and blades
    sl = poly([(-60, 1980)] + [(x, PK_CREST(x)) for x in range(-60, 1160, 30)] + [(1140, 1980)]); smk = fullm(sl)
    slope.grad(sl, [(0, "#5e7a5e"), (.15, "#4e6a56"), (.5, "#3e5a4c"), (1, "#2e4440")], (0, 900), (0, 1980))
    poster_tex(slope, smk, ["#55725a", "#46624e", "#3a5446", "#60785c"], scale=130, seed=seed + 3, a=.4)
    slope.add(poly([(-60, PK_CREST(-60) - 4)] + [(x, PK_CREST(x) - 4) for x in range(-60, 1160, 30)] + [(1140, PK_CREST(1140) + 40)]
                   + [(x, PK_CREST(x) + 36) for x in range(1140, -80, -30)]), "#ffc8a0", alpha=.45, blur=10, clip=smk)
    strokes(slope, smk, (-60, 960, 1140, 1980), 900, (24, 70), (2.5, 5), ("#2c4038", "#6e8a64", "#4a6450", "#86a07a"), ang=(-1.9, -1.2),
            a=(.35, .75), seed=seed + 4, taper=(0, .9))
    grass_blades(slope, smk, (-60, 940, 1140, 1990), 1700, h=(10, 36), cols=("#2a3e36", "#5c7a5c", "#7a9670", "#3a5244"), seed=seed + 5,
                 persp=(950, 1950, .35, 2.4))
    for x in range(-60, 1160, 9):                               # blades backlit along the crest
        y = PK_CREST(x); hh = 10 + 10 * ((x * 37) % 7) / 7
        slope.stroke([(x, y + 4), (x + 3, y - hh)], 3, .5, "#ffd8b4", alpha=.7, clip=None, taper=(0, .9))
    for i in range(80):                                        # dew glints
        r_ = np.random.default_rng(seed + 100 + i)
        x, y = r_.uniform(-40, 1120), r_.uniform(1000, 1900)
        slope.add(ellipse(x, y, 2.5, 2.5), "#ffe8d8", alpha=.7, blur=1, clip=smk)
    # the path climbing to the crest (narrow far, wide at the lens), gravel, edging, cool shade
    pth = poly([(492, PK_CREST(492) + 4), (556, PK_CREST(556) + 4), (1010, 1990), (60, 1990)]); pm = fullm(pth)
    path.grad(pth, [(0, "#b8a8a8"), (.3, "#8e8690"), (1, "#5e5c68")], (0, 960), (0, 1990))
    poster_tex(path, pm, ["#9a929a", "#7a7480", "#686470", "#a89ea0"], scale=60, seed=seed + 6, a=.18)
    r_ = np.random.default_rng(seed + 7)
    for i in range(700):
        y = r_.uniform(980, 1990); k = (y - 960) / 1030
        x = r_.uniform(524 - (524 - 60) * k, 524 + (1010 - 524) * k); s = .8 + 4 * k
        path.flat(ellipse(x, y, s, s * .6), ["#4a4652", "#c8bcb8", "#6e6874"][r_.integers(3)], alpha=.6, clip=pm)
    for side in ((492, 60), (556, 1010)):
        path.stroke([(side[0], PK_CREST(side[0]) + 4), (side[1], 1990)], 2, 12, "#3a3640", alpha=.7, clip=None, taper=(0, 0))
    path.add(poly([(500, PK_CREST(500) + 4), (548, PK_CREST(548) + 4), (620, 1150), (450, 1150)]), "#ffd0b0", alpha=.35, blur=20, clip=pm)
    cool_band(path, 1230, 1500, (.6, .64, .82), .5); cool_band(slope, 1230, 1500, (.62, .66, .82), .45)
    # the lamp post at the left, still lit
    lx = 150
    form(lamp, rect(lx - 11, 430, lx + 11, PK_CREST(lx) + 40), "#27333a", shade="#12181c", light=(.4, -.4, .8), core=.1, rim="#ffc0a0",
         rim_dir=(1, 0, 0), rim_px=4, ink=6, ink_col=INK)
    form(lamp, rect(lx - 20, PK_CREST(lx) + 10, lx + 20, PK_CREST(lx) + 46), "#27333a", shade="#12181c", light=(.4, -.4, .8), core=.1, ink=6, ink_col=INK)
    form(lamp, poly([(lx - 40, 380), (lx + 40, 380), (lx + 26, 440), (lx - 26, 440)]), "#ffe2b0", shade="#e0a070", light=(0, 0, 1), core=None, ink=6, ink_col=INK)
    form(lamp, poly([(lx - 52, 382), (lx, 340), (lx + 52, 382)]), "#27333a", shade="#12181c", light=(.4, -.4, .8), core=.1, ink=6, ink_col=INK)
    back = [(sky_p, dict(blur=1.2)), (far, dict(blur=2.5, haze=.35, haze_col="#e8c0b8")), (slope, {}), (path, {}), (lamp, dict(blur=1.0))]
    smask = (np.clip(sky_p.a - np.maximum(far.a, slope.a), 0, 1)).astype(np.float32)
    L = light_dict(glow=[(sx, sy, 600, "#ffc4a0", .5 + .2 * sun, 1.5), (sx, sy, 150, "#fff0d8", .25 + .15 * sun, 2.0),
                         (lx, 412, 90, "#ffd8a0", .55, 2.0)],
                   haze=[(840, 1010, "#f4c8bc", .22)],
                   rays=dict(src=(sx, sy), mask=smask, k=.3 + .25 * sun, length=.6, tint=(1, .84, .7)),
                   vig=.18, vig_col=(.05, .06, .1), sat=.95)
    return dict(back=back, front=[], L=L, sun=(sx, sy), fig_L=(-.25, -.45, .86), rim="#ffc8a8", rd=lambda x, y: rdir(x, y, (sx, sy)),
                crest=PK_CREST)


# ====================================================================================== 55-56: THE OFFICE BACK-STEP / THE STALL
ST_WALL_TOP = 300       # the wall's coping (sky above it)
ST_STEP = 1240          # the step's top edge (she sits on it; the box stands on it)
ST_RISER = 1300         # the step's front edge
ST_GROUND = 1468        # where the riser meets the alley

def street(tod="noon", seed=55):
    ev = tod == "evening"
    sky_p, wall, door, step, front = Plane(), Plane(), Plane(), Plane(), Plane()
    if ev:
        sky(sky_p, (-60, -60, 1140, ST_WALL_TOP + 40), [(0, "#6a6a98"), (.45, "#d88e70"), (1, "#f6b47c")], (300, 320),
            banks=[(150, 34, 4, "#9a6e78", "#ffcc98", "#6a5070")], seed=seed)
    else:
        sky(sky_p, (-60, -60, 1140, ST_WALL_TOP + 40), [(0, "#a6acb4"), (.6, "#c4c8cc"), (1, "#d6d8d8")], (540, -200),
            banks=[(140, 36, 5, "#a0a4ac", "#e4e6e8", "#8a8e98")], seed=seed)
        building_row(sky_p, ST_WALL_TOP + 20, (130, 230), "#8a9098", "#c4c8cc", seed=seed + 9, win_p=.0, w=(120, 260))
    # the wall: render over block, formwork lines, rain streaks, a vent grille, a drainpipe; darker toward the step
    wc, wsh = ("#9a8e88", "#5c4c4a") if ev else ("#8e9296", "#585c64")
    ws = rect(-60, ST_WALL_TOP, 1140, ST_STEP + 10); wm = fullm(ws)
    wall.grad(ws, [(0, mix(wc, "#ffffff", .12)), (.55, wc), (1, wsh)], (0, ST_WALL_TOP), (0, ST_STEP))
    poster_tex(wall, wm, [mix(wc, "#ffffff", .15), mix(wc, "#000000", .12), mix(wc, "#3a4048", .2), wc], scale=150, seed=seed + 1, a=.4)
    for yy in range(ST_WALL_TOP + 120, ST_STEP, 190):
        wall.stroke([(-60, yy), (1140, yy)], 3, None, mix(wsh, "#000000", .2), alpha=.45, clip=wm, taper=(0, 0))
        wall.stroke([(-60, yy + 4), (1140, yy + 4)], 2, None, mix(wc, "#ffffff", .3), alpha=.3, clip=wm, taper=(0, 0))
    r_ = np.random.default_rng(seed + 2)
    for i in range(16):
        x = r_.uniform(-40, 1120); y = ST_WALL_TOP + 30
        wall.stroke([(x, y), (x + r_.uniform(-6, 6), y + r_.uniform(140, 420))], r_.uniform(8, 22), 2, mix(wsh, "#2a2a30", .3),
                    alpha=r_.uniform(.1, .22), clip=wm, blur=3, taper=(.1, .9))
    form(wall, rect(-60, ST_WALL_TOP - 26, 1140, ST_WALL_TOP + 14), mix(wc, "#ffffff", .2), shade=wsh, light=(0, -.8, .6), core=.05, grad=.6,
         ink=8, ink_col=INK)
    gx, gy = 90, 470                                           # a plain louvred vent (no marks)
    form(wall, rect(gx, gy, gx + 150, gy + 110), mix(wc, "#000000", .1), shade=wsh, light=(0, -.6, .8), core=None, ink=6, ink_col=INK)
    for k in range(6): wall.stroke([(gx + 12, gy + 14 + k * 16), (gx + 138, gy + 14 + k * 16)], 6, None, mix(wsh, "#000000", .3), alpha=.7, taper=(0, 0))
    px_ = 1010
    form(wall, rect(px_ - 18, ST_WALL_TOP - 20, px_ + 18, ST_STEP + 6), "#6e7478" if not ev else "#7a6e6a", shade="#30343a",
         light=(-.5, -.3, .8), core=.1, grad=.6, rim="#ffd8a8" if ev else None, rim_dir=(-1, 0, 0), rim_px=4, ink=6, ink_col=INK)
    for yy in (520, 820, 1060): form(wall, rect(px_ - 26, yy, px_ + 26, yy + 16), "#5a6066", shade="#2a2e34", light=(-.5, -.3, .8), core=.1, ink=5, ink_col=INK)
    # the shut steel door behind her right shoulder: panel, frame, push bar, kick plate; no signs
    dx0, dx1, dy0 = 590, 910, 360
    form(door, rect(dx0 - 22, dy0 - 22, dx1 + 22, ST_STEP + 4), mix(wc, "#ffffff", .18), shade=wsh, light=(-.4, -.5, .75), core=.05, grad=.5,
         ink=8, ink_col=INK)
    dcol = "#53697e" if not ev else "#6a5a5e"
    dsh = rect(dx0, dy0, dx1, ST_STEP + 4); dm = fullm(dsh)
    form(door, dsh, dcol, shade=mix(dcol, "#10141c", .55), light=(-.4, -.5, .75), core=None, grad=.6, ink=8, ink_col=INK)
    poster_tex(door, dm, [mix(dcol, "#ffffff", .1), mix(dcol, "#000000", .15), dcol], scale=90, seed=seed + 3, a=.35)
    for (a0, a1) in ((dy0 + 40, 700), (740, ST_STEP - 60)):
        door.ink(rect(dx0 + 40, a0, dx1 - 40, a1), 4, mix(dcol, "#000000", .5), alpha=.6)
        door.add(rect(dx0 + 44, a0 + 4, dx1 - 44, a0 + 10), "#ffffff", alpha=.18)
    form(door, rect(dx0 + 30, 760, dx1 - 30, 790), "#b8bcc0", shade="#5a5e66", light=(0, -.8, .6), core=.05, ink=5, ink_col=INK)
    strokes(door, dm, (dx0, dy0, dx1, ST_STEP), 30, (30, 120), (2, 4), (mix(dcol, "#ffffff", .25), mix(dcol, "#000000", .3)), ang=(1.4, 1.75), a=(.15, .35), seed=seed + 4)
    # the step and the alley: concrete with a worn lip, the riser in shadow, the alley with a puddle; cool shade in the band
    stc = "#a0a2a4" if not ev else "#a69890"
    form(step, rect(-60, ST_STEP, 1140, ST_RISER), stc, shade="#6a6c72", light=(0, -.9, .4), core=None, grad=.5, ink=7, ink_col=INK)
    rsh = rect(-60, ST_RISER, 1140, ST_GROUND); rmk = fullm(rsh)
    step.grad(rsh, [(0, mix(stc, "#000000", .25)), (1, mix(stc, "#1a1c26", .55))], (0, ST_RISER), (0, ST_GROUND))
    step.ink(rect(-60, ST_RISER, 1140, ST_GROUND), 6, INK)
    gsh = rect(-60, ST_GROUND, 1140, 1990); gm = fullm(gsh)
    step.grad(gsh, [(0, "#4e525c" if not ev else "#5a4e54"), (1, "#2e3038" if not ev else "#342c34")], (0, ST_GROUND), (0, 1990))
    poster_tex(step, gm, ["#5a5e68", "#44484f", "#3a3e46", "#62666e"], scale=120, seed=seed + 5, a=.22)
    stm = fullm(rect(-60, ST_STEP, 1140, ST_GROUND))
    poster_tex(step, stm, [mix(stc, "#ffffff", .1), mix(stc, "#000000", .15), stc], scale=70, seed=seed + 6, a=.35)
    strokes(step, stm, (-60, ST_STEP, 1140, ST_GROUND), 60, (20, 80), (1.5, 3), ("#5a5c62", "#c8c8c8"), ang=(-.2, .2), a=(.2, .45), seed=seed + 7)
    for k in range(5):
        x = r_.uniform(0, 1080); step.stroke([(x, ST_STEP + 4), (x + r_.uniform(-30, 30), ST_RISER - 2)], 2, 1, "#4a4c52", alpha=.5, clip=stm)
    strokes(step, gm, (-60, ST_GROUND + 10, 1140, 1990), 160, (14, 60), (2, 5), ("#6e727a", "#22242a", "#8a8e96"), ang=(-3.1, 3.1), a=(.3, .6), seed=seed + 8)
    for i in range(500):                                       # grit catching the light
        x, y = r_.uniform(-40, 1120), r_.uniform(ST_GROUND + 10, 1990); s_ = 1 + 3 * (y - ST_GROUND) / 520
        step.flat(ellipse(x, y, s_, s_ * .6), ["#8a8e96", "#1e2026", "#a0a4aa"][r_.integers(3)], alpha=.55, clip=gm)
    for k in range(3):                                         # cracks in the asphalt
        x, y = r_.uniform(100, 1000), ST_GROUND + r_.uniform(60, 300); pts = [(x, y)]
        for _ in range(5): x += r_.uniform(-50, 50); y += r_.uniform(20, 60); pts.append((x, y))
        step.stroke(pts, 3, 1, "#18191e", alpha=.7, clip=gm, taper=(.2, .6))
    gr = rect(760, 1700, 1000, 1800)                           # a drain grate (plain bars)
    form(step, gr, "#3a3c42", shade="#16171b", light=(0, -.8, .6), core=None, ink=6, ink_col=INK)
    for k in range(8): step.stroke([(778 + k * 28, 1708), (778 + k * 28, 1792)], 6, None, "#101114", alpha=.9, taper=(0, 0))
    pu = ellipse(300, 1760, 240, 36)
    step.flat(pu, "#3a4250" if not ev else "#4a3a40", alpha=.8, clip=gm)
    step.add(ellipse(320, 1712, 200, 22), "#c8d0dc" if not ev else "#ffc890", alpha=.35, blur=8, clip=gm)
    step.multiply(rect(-60, ST_STEP, 1140, ST_STEP + 30), (.7, .72, .8), alpha=.0)
    cool_band(step, 1250, 1480, (.62, .66, .8), .45)
    if ev:                                                     # the stall: a cloth awning off the wall and a string of warm bulbs
        aw = poly([(-60, ST_WALL_TOP - 90), (1140, ST_WALL_TOP - 90), (1140, ST_WALL_TOP + 170)] +
                  [(1140 - k * 60 - 30 * (k % 2 == 0) * 0, ST_WALL_TOP + 170 + (24 if k % 2 else 0)) for k in range(0, 21)] + [(-60, ST_WALL_TOP + 170)])
        sc = spline([(-60, ST_WALL_TOP + 150)] + [(x, ST_WALL_TOP + 150 + 26 * (1 - abs(math.sin((x + 60) / 120 * math.pi)))) for x in range(0, 1141, 60)], closed=False)
        form(front, aw, PAL["stall_awning"], shade="#8a6a48", light=(0, .7, .7), core=None, grad=.6, rim="#ffd8a0", rim_dir=(0, 1, 0), rim_px=6,
             ink=9, ink_col=INK)
        am = fullm(aw)
        for k in range(10):                                    # broad cloth stripes (plain, two tones) and soft sag folds
            x = -60 + k * 130
            front.flat(poly([(x, ST_WALL_TOP - 90), (x + 64, ST_WALL_TOP - 90), (x + 70, ST_WALL_TOP + 200), (x + 4, ST_WALL_TOP + 200)]),
                       "#b84e34", alpha=.55, clip=am)
        MC.folds(front, am, [[(x, ST_WALL_TOP - 60), (x + 10, ST_WALL_TOP + 140)] for x in range(30, 1100, 130)], w=28, dark="#5a3a28",
                 lit="#ffe8c0", a=.35, blur=6, light2=(0, 1))
        for x in range(-40, 1140, 22):                         # the scalloped hem
            front.flat(ellipse(x, ST_WALL_TOP + 172, 13, 16), "#b84e34" if (x // 22) % 2 else PAL["stall_awning"])
        front.ink(rect(-60, ST_WALL_TOP + 158, 1140, ST_WALL_TOP + 160), 3, INK)
        bulbs = []
        for k in range(9):
            x = 40 + k * 125; y = 560 + 46 * math.sin(k * math.pi / 2.2) ** 2
            bulbs.append((x, y))
        front.stroke([(x, y - 18) for x, y in bulbs], 3, None, "#2a2228", alpha=.9, taper=(0, 0))
        for x, y in bulbs:
            front.flat(ellipse(x, y, 13, 16), "#fff0c8"); front.ink(ellipse(x, y, 13, 16), 3, INK)
            front.flat(rect(x - 6, y - 26, x + 6, y - 14), "#3a3038")
    back = [(sky_p, dict(blur=1.5)), (wall, {}), (door, {}), (step, {})]
    if ev:
        glow = [(300, 300, 700, "#ffb880", .45, 1.4)] + [(x, y, 70, "#ffd090", .6, 2.0) for x, y in bulbs]
        L = light_dict(glow=glow, haze=[(200, 420, "#ffcc98", .14)], vig=.2, vig_col=(.06, .04, .05), sat=.98, bloom=(.8, .35, (1, .84, .62)))
        return dict(back=back, front=[(front, {})], L=L, fig_L=(-.3, -.5, .82), rim="#ffcc90", rd=lambda x, y: rdir(x, y, (300, 300)), bulbs=bulbs)
    L = light_dict(glow=[(540, 120, 900, "#e8ecf0", .35, 1.3)], haze=[(260, 380, "#d8dcdf", .12)], vig=.18, vig_col=(.06, .06, .08), sat=.9,
                   bloom=(.86, .2, (.95, .97, 1)))
    return dict(back=back, front=[], L=L, fig_L=(-.2, -.6, .78), rim="#eef2f8", rd=lambda x, y: (0.0, -1.0, 0.0))


SETS = dict(shelter=shelter, mbed=mbed, park=park, street=street)


def shelter_near(seed=152):
    """52's near side panel of the shelter, lower right (frosted glass in a steel frame, out of focus): it hides the far woman's legs
    under the bench and fills the lower third; drawn over the far woman, under the near man"""
    p = Plane()
    sh = poly([(640, 1150), (1140, 1110), (1140, 1990), (640, 1990)]); m = fullm(sh)
    p.grad(sh, [(0, "#9aacbc"), (.5, "#7e90a4"), (1, "#56647a")], (0, 1110), (0, 1990))
    tex(p, m, amp=.12, scale=70, seed=seed)
    r_ = np.random.default_rng(seed)
    for i in range(5):
        x = r_.uniform(640, 1100)
        p.add(poly([(x, 1120), (x + 60, 1120), (x - 120, 1990), (x - 180, 1990)]), "#e8f0ff", alpha=r_.uniform(.1, .2), clip=m, blur=8)
    p.add(rect(640, 1110, 1140, 1150), "#ffd8c8", alpha=.4, blur=6, clip=m)
    form(p, poly([(620, 1140), (662, 1136), (662, 1990), (620, 1990)]), "#4a5464", shade="#22262e", light=(.4, -.4, .8), core=.1,
         rim="#ffc8b0", rim_dir=(-1, -.2, 0), rim_px=5, ink=8, ink_col=INK)
    form(p, poly([(640, 1100), (1140, 1062), (1140, 1112), (640, 1150)]), "#4a5464", shade="#22262e", light=(0, -.8, .6), core=.1,
         rim="#ffd0b8", rim_dir=(0, -1, 0), rim_px=4, ink=8, ink_col=INK)
    p.multiply(rect(600, 1240, 1140, 1500), (.62, .68, .84), alpha=.5, blur=40)
    q = Plane(); q.rgb = cv2.GaussianBlur(p.rgb, (0, 0), 3.5); q.a = cv2.GaussianBlur(p.a, (0, 0), 3.5)
    return q


# ====================================================================================== near foreground pieces over A's Pass plates
def stones_row(p, y_top, y_bot, col=PAL["stone_wall"], seed=0, n=9, lit="#ffd8a0", L=(-.3, -.6, .7), rd=(0, -1, 0), x0=-60, x1=1140, k_dark=.0):
    """a row of big rounded stones (a dry-stone wall seen near, or the flat washing stones): each its own tone, crisp core, lit top rim"""
    r_ = np.random.default_rng(seed); x = x0
    while x < x1:
        w_ = r_.uniform(140, 260); h_ = (y_bot - y_top) * r_.uniform(.55, .9); cy = y_top + h_ * .5 + r_.uniform(0, (y_bot - y_top) - h_)
        c_ = mix(col, ["#ffffff", "#3a3632", "#9a9488", "#6e6a62"][r_.integers(4)], r_.uniform(.05, .25))
        c_ = mix(c_, "#1c1a1e", k_dark)
        sh = spline([(x, cy), (x + w_ * .15, cy - h_ * .5), (x + w_ * .7, cy - h_ * .55), (x + w_ + 10, cy - h_ * .1), (x + w_ * .85, cy + h_ * .5),
                     (x + w_ * .2, cy + h_ * .48)], t=.6)
        form(p, sh, c_, shade=mix(c_, "#1a1620", .55), light=L, core=.05, grad=.7, rim=lit, rim_dir=rd, rim_px=7, ink=9, ink_col=INK)
        m = fullm(sh)
        tex(p, m, amp=.18, scale=26, seed=seed + int(x))
        for _ in range(3):
            a = r_.uniform(0, 6.28)
            p.stroke([(x + w_ * .5 + math.cos(a) * w_ * .3, cy + math.sin(a) * h_ * .25), (x + w_ * .5 + math.cos(a) * w_ * .1, cy + math.sin(a) * h_ * .1)],
                     3, 1, mix(c_, "#1a1620", .5), alpha=.5, clip=m)
        x += w_ * r_.uniform(.8, .95)

def wash_fg(seed=7):
    """shot 7: the flat washing stones across the lower frame with a white cloth on one, and the stream below them (cool water in the band)"""
    p = Plane()
    st = rect(-60, 1240, 1140, 1990); sm = fullm(st)
    p.grad(st, [(0, "#8fb0c0"), (.4, "#5e7e94"), (1, "#30485c")], (0, 1240), (0, 1990))
    for k in range(40):
        r_ = np.random.default_rng(seed + k); y = r_.uniform(1250, 1980); x = r_.uniform(-60, 1100); l_ = r_.uniform(80, 260)
        p.stroke([(x, y), (x + l_ * .5, y + r_.uniform(-6, 6)), (x + l_, y)], r_.uniform(3, 7), 1, ["#d8ecf4", "#3a5468", "#a8c8d8"][k % 3],
                 alpha=r_.uniform(.3, .65), clip=sm, taper=(.3, .3))
    p.multiply(rect(-60, 1240, 1140, 1300), (.55, .6, .7), alpha=.6, blur=12)
    stones_row(p, 1010, 1270, PAL["stone_grey"], seed=seed, lit="#ffe0b0", rd=(.2, -1, 0))
    cloth = spline([(560, 1050), (720, 1030), (900, 1060), (880, 1120), (700, 1135), (575, 1112)], t=.5)
    form(p, cloth, PAL["laundry_white"], shade="#a8aab8", light=(-.3, -.7, .6), core=.1, grad=.6, rim="#fff0d0", rim_dir=(0, -1, 0), rim_px=5, ink=8, ink_col=INK)
    MC.folds(p, fullm(cloth), [[(620, 1060), (700, 1100)], [(760, 1050), (820, 1110)]], w=18, dark="#6a6a80", lit="#ffffff", a=.4, blur=4)
    return p

def wall_fg(y_top=1170, seed=26, dark=.0):
    """shot 26: the yard's low stone wall at the gate, near the lens (the boy chest-up behind it); its face in shade for the band"""
    p = Plane()
    stones_row(p, y_top, y_top + 170, PAL["stone_wall"], seed=seed, lit="#ffd890", rd=(0, -1, 0), k_dark=dark)
    for row in range(5):
        stones_row(p, y_top + 140 + row * 150, y_top + 300 + row * 150, PAL["stone_wall"], seed=seed + 10 + row, lit="#c8b8a8", L=(-.2, -.3, .9),
                   rd=(0, -1, 0), x0=-60 - 70 * (row % 2), k_dark=.25 + dark + .08 * row)
    p.multiply(rect(-60, y_top + 120, 1140, 1990), (.6, .64, .78), alpha=.45, blur=30)
    form(p, rect(-60, y_top - 30, 1140, y_top + 6), "#a89880", shade="#5a5048", light=(0, -.9, .4), core=None, grad=.5, rim="#ffe0a8", rim_dir=(0, -1, 0), rim_px=4,
         ink=8, ink_col=INK)
    return p


def standin(kind, cam, tod, seed=0):
    """STAGING ONLY until A's layout lands (never rendered for export): a plain sky + ground in PAL colours so the figures can be placed"""
    sky_p, g = Plane(), Plane()
    skyc = {"dusk_blue": PAL["sky_dusk_blue"], "sunset_amber": PAL["sky_sunset"], "dusk_years": PAL["sky_sunset"], "winter": "#c8d0dc"}.get(tod, PAL["sky_morning"])
    hz = 760 if kind == "pass" else 1100
    sky_p.grad(rect(-60, -60, 1140, hz + 60), [(0, mix(skyc, "#2a3448", .3)), (1, mix(skyc, "#ffffff", .3))], (0, -60), (0, hz))
    gc = PAL["grass_mid"] if kind == "pass" else PAL["ondol_floor"]
    g.grad(rect(-60, hz, 1140, 1990), [(0, gc), (1, mix(gc, "#000000", .5))], (0, hz), (0, 1990))
    tex(g, g.a, .1, 60, seed)
    L = light_dict(glow=[(540, hz - 80, 600, "#ffd8a0", .4, 1.6)], vig=.18)
    return dict(back=[(sky_p, {}), (g, {})], front=[], L=L, fig_L=(-.3, -.45, .85), rim="#ffd8a0", rd=lambda x, y: rdir(x, y, (540, hz - 80)),
                standin=True, sun=(540, hz - 80))


def cairn_fg(cx=250, top=820, w=560, seed=8):
    """shot 8: the seonangdang stone heap near the lens at the left, rising to a top at (cx, top) where his hand sets the stone;
    rows of rounded stones getting wider down to the frame bottom, the near rows in shade for the band"""
    p = Plane(); r_ = np.random.default_rng(seed); y = top; row = 0
    while y < 1990:
        hw = w * (.22 + .78 * min(1, (y - top) / 700.0)) * .5; h_ = 120 + 20 * row
        stones_row(p, y, y + h_, PAL["stone_grey"], seed=seed + row, n=4, lit="#ffd8a0", rd=(.3, -1, 0), x0=cx - hw, x1=cx + hw,
                   k_dark=min(.45, .06 * row))
        y += h_ * .72; row += 1
    p.multiply(rect(-60, 1150, 1140, 1990), (.6, .64, .78), alpha=.4, blur=40)
    return p

def grass_fg(y_top=1180, seed=12, col=None, cool=.45, dark=.75):
    """a bank of tall grass and weeds near the lens across the bottom (lane shots): dark cool masses with lit blade tips"""
    col = col or PAL["grass_mid"]; p = Plane()
    sh = spline([(-60, y_top + 60), (200, y_top), (480, y_top + 50), (760, y_top - 10), (1140, y_top + 40), (1140, 1990), (-60, 1990)], t=.5)
    m = fullm(sh)
    p.grad(sh, [(0, mix(col, "#1a2030", .3 * dark / .75)), (1, mix(col, "#0c1018", dark))], (0, y_top), (0, 1990))
    tex(p, m, amp=.2, scale=30, seed=seed)
    r_ = np.random.default_rng(seed)
    for k in range(160):
        x = r_.uniform(-40, 1120); y = y_top + r_.uniform(-20, 300); l_ = r_.uniform(90, 260); lean = r_.uniform(-.5, .5)
        c_ = mix(col, ["#e8e0a0", "#1a2420", "#6a8a4a"][k % 3], .45)
        p.stroke([(x, y + l_), (x + lean * l_ * .4, y + l_ * .4), (x + lean * l_, y)], r_.uniform(6, 12), 1, c_, alpha=r_.uniform(.55, .9), taper=(0, .9))
    p.multiply(rect(-60, y_top + 150, 1140, 1990), (.55, .6, .75), alpha=cool, blur=30)
    return p
