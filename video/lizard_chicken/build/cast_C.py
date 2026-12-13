"""cast_C.py - Artist C's own places for lizard_chicken: THE PEOPLE PLACES P4-P7 (shots 35-43). OWNER: Artist C.

People and the lizard's shadow come ONLY from Artist A's shared cast (lizard_cast.person / lizard_shadow, read-only). This file paints the
places only C's shots use, in 2D at C's own shot cameras, in the shared PAL colours, as depthlight planes (premultiplied RGB + alpha,
1080x1920) with a light rig for lizard_cast.light_pass. friends critic rule: NO noise or mottle paint to pass the flat gate. Every large
area is broken by DRAWN detail: bricks and mortar, window frames and curtain folds, paving slabs and kerbs, puddles and lamp streaks,
hedge leaves, stars and moon haze, column fluting and step nosings. Nights are never flat black: moon rims, lamp rims, blue-violet darks.
  street_wall(lamp)        35 WALL_TWO      dusk street: terraced house, hedge, low brick garden wall, a street lamp behind it (off | on)
  wall_lit()               36 WALL_SHADOW   the reverse from the lamp's side: the warm lit house wall (the lizard shadow's screen), hedge
  rain_street()            37 STREET_WALK   across a wet night street: house fronts, lamps receding, the far pavement, a wet road
  umbrella_ground()        38 UMBRELLA      from slightly above: wet paving under a lamp, puddles
  rain_wall()              39 FACE_UMBRELLA a lit wet wall behind YOU (the shadow's tail slides across it)
  street_high()            40 STREET_SHADOW high across the street: the lamp pool on the wet pavement, kerb, road
  home(lamp)               41 HOME          a front door, one curtained window (lamp off | on), brick, dark garden
  office()                 42 OFFICE        a frosted-glass door with a clear strip, corridor, a blank lanyard card
  building(flood)          43 BUILDING      a plain columned building at dusk, no flag / emblem / words; floodlights off | on
Every set returns dict(back=[(Plane, opts)], front=[(Plane, opts)], L, fig_L, rim, rd(x, y), src, + named anchors). No grain; no readable
text, signs, numerals, flags, emblems or logos anywhere."""
import sys, os, math
import numpy as np, cv2, skia

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import lizard_cast as LC
from lizard_cast import D, Plane, form, ellipse, spline, poly, rast, mix, Mask

W, H = 1080, 1920
PAL = LC.PAL
INK = LC.INK_W


# ====================================================================================== small painting helpers
def rect(x0, y0, x1, y1): return poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])

def fullm(shape): return rast(shape).full()

def C3(c): return np.array(D.C(c), np.float32)

def rdir(x, y, src):
    v = np.array([src[0] - x, src[1] - y], float); v /= (np.linalg.norm(v) + 1e-6); return (float(v[0]), float(v[1]), 0.0)

def light_dict(glow=(), core=(), haze=(), rays=None, bloom=(.82, .3, (1, .86, .7)), vig=.16, vig_col=(.06, .06, .09), sat=.95, motes=None):
    L = dict(glow=list(glow), core=list(core), haze=list(haze), bloom=bloom, vig=vig, vig_col=vig_col, sat=sat)
    if rays is not None: L["rays"] = rays
    if motes is not None: L["motes"] = motes
    return L

def skp(col, a=1.0, blur=0.0, stroke=None, cap=True):
    r, g, b = D.C(col)
    pt = skia.Paint(AntiAlias=True, Color=skia.Color4f(float(r), float(g), float(b), float(a)))
    if blur: pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, float(blur)))
    if stroke:
        pt.setStyle(skia.Paint.kStroke_Style); pt.setStrokeWidth(float(stroke))
        pt.setStrokeCap(skia.Paint.kRound_Cap if cap else skia.Paint.kButt_Cap)
    return pt

def sk(p, draw, clip=None, alpha=1.0):
    """draw many small things at once with skia (bricks, slabs, leaves, stars), then lay them over the plane (clip: full-frame mask)"""
    arr = np.zeros((H, W, 4), np.uint8); s = skia.Surface(arr); draw(s.getCanvas())
    a = arr[..., 3].astype(np.float32) / 255 * alpha; rgb = arr[..., :3].astype(np.float32) / 255
    if clip is not None: a = a * clip
    p.rgb = rgb * a[..., None] + p.rgb * (1 - a[..., None]); p.a = a + p.a * (1 - a)

def sk_mul(p, draw, col, alpha=1.0, clip=None):
    """multiply what is painted by col where draw() paints (cast shade shapes)"""
    arr = np.zeros((H, W, 4), np.uint8); s = skia.Surface(arr); draw(s.getCanvas())
    a = (arr[..., 3].astype(np.float32) / 255 * alpha)
    if clip is not None: a = a * clip
    k = C3(col); p.rgb = p.rgb * (1 - a[..., None] + a[..., None] * k)

def sk_add(p, draw, alpha=1.0, clip=None):
    """screen-add light where draw() paints (its colours), only where the plane has paint"""
    arr = np.zeros((H, W, 4), np.uint8); s = skia.Surface(arr); draw(s.getCanvas())
    a = (arr[..., 3].astype(np.float32) / 255 * alpha)[..., None]; col = arr[..., :3].astype(np.float32) / 255
    if clip is not None: a = a * clip[..., None]
    A = p.a[..., None]; p.rgb = p.rgb + (A - p.rgb) * a * col

def path_of(pts, closed=True):
    pa = skia.Path(); pa.moveTo(*pts[0])
    for q in pts[1:]: pa.lineTo(*q)
    if closed: pa.close()
    return pa

def radial(p, cx, cy, r, col, k, clip=None, power=1.6):
    """a painted light falloff ON the surface (the lamp's own pool: reads as light and cuts big fields into rings, never noise)"""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    t = np.clip(1 - np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r, 0, 1) ** power * k
    if clip is not None: t = t * clip
    A = p.a[..., None]; p.rgb = p.rgb + (A * C3(col) - p.rgb) * t[..., None]

def ellip_radial(p, cx, cy, rx, ry, col, k, clip=None, power=1.4):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    t = np.clip(1 - np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2), 0, 1) ** power * k
    if clip is not None: t = t * clip
    A = p.a[..., None]; p.rgb = p.rgb + (A * C3(col) - p.rgb) * t[..., None]


# ====================================================================================== drawn detail
def sky(p, box, stops, seed=0, stars=0, moon=None, clouds=()):
    """a sky: a vertical ramp, stars (drawn dots with a few crosses), a moon with its haze rings, long thin cloud bands"""
    x0, y0, x1, y1 = box
    p.grad(rect(x0, y0, x1, y1), stops, (0, y0), (0, y1))
    r_ = np.random.default_rng(abs(int(seed)))
    if stars:
        def st(c):
            for k in range(stars):
                x, y = r_.uniform(x0, x1), r_.uniform(y0, y0 + (y1 - y0) * .75); s = r_.uniform(1.2, 3.4); a = r_.uniform(.35, .95)
                c.drawCircle(x, y, s, skp("#eef2ff", a))
                if s > 3.0:
                    c.drawLine(x - 9, y, x + 9, y, skp("#eef2ff", a * .6, stroke=1.4)); c.drawLine(x, y - 9, x, y + 9, skp("#eef2ff", a * .6, stroke=1.4))
        sk(p, st)
    for (cx, cy, w, h, col, a) in clouds:
        def cl(c, cx=cx, cy=cy, w=w, h=h, col=col, a=a):
            for j in range(5):
                dx = r_.uniform(-.3, .3) * w; c.drawOval(skia.Rect(cx + dx - w / 2, cy - h / 2 + j * h * .22, cx + dx + w / 2, cy + h / 2 + j * h * .22),
                                                          skp(col, a * r_.uniform(.5, 1), blur=h * .3))
        sk(p, cl)
    if moon is not None:
        mx, my, mr = moon
        def mo(c):
            for k, a in ((5.0, .08), (3.2, .12), (2.0, .18)):
                c.drawCircle(mx, my, mr * k, skp("#c8d4ec", a, blur=mr * .6))
            c.drawCircle(mx, my, mr, skp(PAL["moon"]))
            for (dx, dy, rr) in ((-.3, -.2, .22), (.25, .3, .16), (.1, -.45, .1)):
                c.drawCircle(mx + dx * mr, my + dy * mr, rr * mr, skp("#d8dccf", .8))
        sk(p, mo)


def bricks(p, sh, base, seed=0, course=30, length=84, var=.07, mortar=None, persp=None, lit=None, clip=None):
    """a brick wall: each brick its own small tone step (drawn, one shape per brick), mortar lines, a lit top edge on some bricks"""
    m = fullm(sh) if clip is None else clip
    p.flat(sh, mix(base, "#000000", .25))
    ys, xs = np.nonzero(m > .5)
    if not len(xs): return m
    bx0, by0, bx1, by1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
    r_ = np.random.default_rng(abs(int(seed))); bc = C3(base)
    def dr(c):
        y = by0; row = 0
        while y < by1:
            x = bx0 - (length / 2 if row % 2 else 0) - r_.uniform(0, 10)
            while x < bx1:
                t = r_.uniform(-var, var); col = np.clip(bc * (1 + t) + r_.uniform(-.015, .015, 3), 0, 1)
                pt = skia.Paint(AntiAlias=True, Color=skia.Color4f(float(col[0]), float(col[1]), float(col[2]), 1.0))
                c.drawRoundRect(skia.Rect(x + 2, y + 2, x + length - 2, y + course - 2), 3, 3, pt)
                if lit is not None and r_.random() < .5:
                    c.drawLine(x + 5, y + 3.5, x + length - 6, y + 3.5, skp(lit, .35, stroke=2))
                x += length
            y += course; row += 1
    sk(p, dr, clip=m)
    return m


def window(p, x0, y0, x1, y1, glass=("#1a2234", "#2a3650"), lit=None, frame="#d8d2c4", bars=(1, 1), sill=True, curtain=None, seed=0,
           L=(-.3, -.5, .8), shade="#6a6458", ink=6):
    """a sash window: frame, glass (dark night glass with a sky reflection streak, or a lit room colour), glazing bars, sill, curtains"""
    gs = rect(x0, y0, x1, y1)
    if lit is None:
        p.grad(gs, [(0, glass[1]), (1, glass[0])], (x0, y0), (x1, y1))
        p.stroke([(x0 + (x1 - x0) * .2, y1), (x0 + (x1 - x0) * .55, y0)], 10, 10, "#8a9ab8", alpha=.18)
        p.stroke([(x0 + (x1 - x0) * .45, y1), (x0 + (x1 - x0) * .8, y0)], 5, 5, "#8a9ab8", alpha=.14)
    else:
        p.grad(gs, [(0, mix(lit, "#ffffff", .25)), (1, mix(lit, "#6a3a1a", .25))], (x0, y0), (x0, y1))
    if curtain:
        cw = (x1 - x0) * .28
        for side in (0, 1):
            cx0 = x0 if side == 0 else x1 - cw; cx1 = cx0 + cw
            cs = rect(cx0, y0, cx1, y1); m = fullm(cs)
            p.flat(cs, curtain)
            r_ = np.random.default_rng(abs(int(seed)) + side)
            for k in range(5):
                fx = cx0 + cw * (k + .5) / 5 + r_.uniform(-4, 4)
                p.stroke([(fx, y0), (fx + r_.uniform(-3, 3), (y0 + y1) / 2), (fx + r_.uniform(-6, 6), y1)], 6, 9, mix(curtain, "#000000", .35), alpha=.55, clip=m)
                p.stroke([(fx + 7, y0), (fx + 8, y1)], 2, 3, mix(curtain, "#ffffff", .4), alpha=.45, clip=m)
    bw = max(5, (x1 - x0) * .035)
    nx, ny = bars
    for i in range(1, nx + 1):
        xx = x0 + (x1 - x0) * i / (nx + 1); p.flat(rect(xx - bw / 2, y0, xx + bw / 2, y1), frame)
    for j in range(1, ny + 1):
        yy = y0 + (y1 - y0) * j / (ny + 1); p.flat(rect(x0, yy - bw / 2, x1, yy + bw / 2), frame)
    fw = bw * 1.8
    form(p, path_diff_rect(x0 - fw, y0 - fw, x1 + fw, y1 + fw, x0, y0, x1, y1), frame, shade=shade, light=L, core=None, grad=.4, ink=ink, ink_col=INK)
    if sill:
        form(p, rect(x0 - fw * 2, y1 + fw * .6, x1 + fw * 2, y1 + fw * 2.4), frame, shade=shade, light=(0, -.9, .4), core=None, grad=.5, ink=ink, ink_col=INK)
        p.flat(rect(x0 - fw * 2, y1 + fw * 2.4, x1 + fw * 2, y1 + fw * 3.4), "#0e0d10", alpha=.55, blur=3)


def path_diff_rect(ox0, oy0, ox1, oy1, ix0, iy0, ix1, iy1):
    return skia.Op(D.P(rect(ox0, oy0, ox1, oy1)), D.P(rect(ix0, iy0, ix1, iy1)), skia.PathOp.kDifference_PathOp)


def hedge(p, box, col, lit, seed=0, n=900, leaf=(9, 18), rim=None, rim_dir=(0, -1), dark=None):
    """a clipped privet hedge: a dark body, then hundreds of drawn leaves, lighter toward the top, a rim on the lit side"""
    x0, y0, x1, y1 = box; r_ = np.random.default_rng(abs(int(seed)))
    top = [(x, y0 + 14 * math.sin(x * .02 + seed) + r_.uniform(-6, 6)) for x in np.linspace(x0, x1, 40)]
    body = poly(top + [(x1, y1), (x0, y1)]); m = fullm(body)
    p.flat(body, dark or mix(col, "#000000", .55))
    cl, cd = C3(lit), C3(col)
    def lv(c):
        for k in range(n):
            x = r_.uniform(x0, x1); y = r_.uniform(y0 - 8, y1); t = 1 - np.clip((y - y0) / max(1, y1 - y0), 0, 1)
            cc = np.clip(cd * (.55 + .5 * t) + (cl - cd) * t * r_.uniform(0, .6), 0, 1)
            s = r_.uniform(*leaf); a = r_.uniform(0, math.pi)
            c.save(); c.translate(x, y); c.rotate(math.degrees(a))
            c.drawOval(skia.Rect(-s, -s * .45, s, s * .45), skia.Paint(AntiAlias=True, Color=skia.Color4f(float(cc[0]), float(cc[1]), float(cc[2]), .95)))
            c.restore()
    sk(p, lv, clip=cv2.dilate(m, np.ones((9, 9), np.uint8)))
    if rim:
        def rm(c):
            for x, y in top[1:-1]:
                c.drawCircle(x + r_.uniform(-8, 8), y + 6, r_.uniform(7, 14), skp(rim, .55, blur=3))
        sk(p, rm)
    return m


def paving(p, quad, base, seed=0, rows=10, cols=6, gap="#14141c", var=.06, wet=None):
    """paving slabs in perspective: quad = [(near-left), (near-right), (far-right), (far-left)], each slab its own tone, dark joints"""
    nl, nr, fr, fl = [np.array(q, float) for q in quad]
    m = fullm(poly([tuple(nl), tuple(nr), tuple(fr), tuple(fl)])); p.flat(poly([tuple(nl), tuple(nr), tuple(fr), tuple(fl)]), gap)
    r_ = np.random.default_rng(abs(int(seed))); bc = C3(base)
    def pt_at(u, v):        # v 0 near .. 1 far (perspective-ish: rows shrink with distance)
        vv = 1 - (1 - v) ** 1.6 if False else v
        l = nl + (fl - nl) * vv; r = nr + (fr - nr) * vv; return l + (r - l) * u
    def dr(c):
        for j in range(rows):
            v0, v1 = (j / rows) ** .7, ((j + 1) / rows) ** .7
            off = .5 / cols if j % 2 else 0
            for i in range(-1, cols + 1):
                u0, u1 = i / cols + off, (i + 1) / cols + off
                u0, u1 = max(0, u0), min(1, u1)
                if u1 <= u0: continue
                a, b, cc, d = pt_at(u0, v0), pt_at(u1, v0), pt_at(u1, v1), pt_at(u0, v1)
                gw = .0045
                a2, b2, c2, d2 = pt_at(u0 + gw, v0 + gw * 2), pt_at(u1 - gw, v0 + gw * 2), pt_at(u1 - gw, v1 - gw), pt_at(u0 + gw, v1 - gw)
                col = np.clip(bc * (1 + r_.uniform(-var, var)), 0, 1)
                c.drawPath(path_of([tuple(a2), tuple(b2), tuple(c2), tuple(d2)]),
                           skia.Paint(AntiAlias=True, Color=skia.Color4f(float(col[0]), float(col[1]), float(col[2]), 1)))
    sk(p, dr, clip=m)
    return m


def puddles(p, clip, n, box, col, seed=0, rings=True, scale=1.0):
    """flat wet puddle shapes with a lighter rim and a few rain rings (drawn, static)"""
    x0, y0, x1, y1 = box; r_ = np.random.default_rng(abs(int(seed)))
    def dr(c):
        for k in range(n):
            x, y = r_.uniform(x0, x1), r_.uniform(y0, y1); t = (y - y0) / max(1, y1 - y0)
            rx = r_.uniform(50, 140) * (.5 + t) * scale; ry = rx * r_.uniform(.18, .3)
            c.drawOval(skia.Rect(x - rx, y - ry, x + rx, y + ry), skp(col, .55))
            c.drawOval(skia.Rect(x - rx, y - ry, x + rx, y + ry), skp(mix(col, "#ffffff", .35), .35, stroke=2.5))
            if rings:
                for q in range(2):
                    rr = rx * r_.uniform(.15, .4); xx = x + r_.uniform(-.5, .5) * rx
                    c.drawOval(skia.Rect(xx - rr, y - rr * .3, xx + rr, y + rr * .3), skp("#e8eef8", .35, stroke=1.6))
    sk(p, dr, clip=clip)


def streak(p, x, y0, y1, w, col, a=.7, clip=None, wob=6, seed=0):
    """a lamp's reflection on wet ground: a vertical broken streak, widest at its top, in short dashes"""
    r_ = np.random.default_rng(abs(int(seed)))
    def dr(c):
        y = y0
        while y < y1:
            t = (y - y0) / max(1, y1 - y0); l = r_.uniform(10, 34); ww = w * (1 - .6 * t) * r_.uniform(.6, 1.2)
            xx = x + r_.uniform(-wob, wob)
            c.drawRoundRect(skia.Rect(xx - ww / 2, y, xx + ww / 2, y + l), ww / 2, ww / 2, skp(col, a * (1 - .7 * t) * r_.uniform(.6, 1), blur=1.5))
            y += l + r_.uniform(3, 12)
    sk(p, dr, clip=clip)


def lamp_post(p, x, base_y, top_y, on, L=(-.3, -.5, .8), arm=1, col="#2a2e3a", head_col=None, s=1.0):
    """a plain street lamp: a tapered post, a short arm, a lantern head (glass lit warm when on); returns the bulb point"""
    form(p, poly([(x - 12 * s, base_y), (x + 12 * s, base_y), (x + 6 * s, top_y), (x - 6 * s, top_y)]), col, shade="#12141c", light=L, core=.1,
         grad=.5, rim="#8a9ab8", rim_dir=(1, -.2, 0), rim_px=3, ink=5, ink_col=INK)
    form(p, rect(x - 20 * s, base_y - 60 * s, x + 20 * s, base_y), col, shade="#12141c", light=L, core=.1, ink=5, ink_col=INK)
    hx = x + arm * 60 * s; hy = top_y + 30 * s
    p.stroke([(x, top_y + 6 * s), (x + arm * 30 * s, top_y - 6 * s), (hx, top_y + 4 * s)], 9 * s, 7 * s, col, taper=(0, 0))
    glass = poly([(hx - 26 * s, hy - 10 * s), (hx + 26 * s, hy - 10 * s), (hx + 18 * s, hy + 36 * s), (hx - 18 * s, hy + 36 * s)])
    if on:
        p.grad(glass, [(0, "#fff4d8"), (1, PAL["lamp_warm"])], (hx, hy - 10 * s), (hx, hy + 36 * s))
    else:
        p.grad(glass, [(0, "#3a4256"), (1, "#22283a")], (hx, hy - 10 * s), (hx, hy + 36 * s))
    p.ink(glass, 4 * s, INK)
    form(p, poly([(hx - 34 * s, hy - 10 * s), (hx, hy - 34 * s), (hx + 34 * s, hy - 10 * s)]), head_col or col, shade="#12141c", light=L, core=.1, ink=5, ink_col=INK)
    return (hx, hy + 14 * s)


def rain_lines(p, box, n, seed=0, col="#c8d4e8", a=.35, ln=(30, 70), ang=.12):
    """static rain streaks painted onto a backdrop (the falling rain itself is drawn live per frame by the shot)"""
    x0, y0, x1, y1 = box; r_ = np.random.default_rng(abs(int(seed)))
    def dr(c):
        for k in range(n):
            x, y, l = r_.uniform(x0, x1), r_.uniform(y0, y1), r_.uniform(*ln)
            c.drawLine(x, y, x - l * ang, y + l, skp(col, a * r_.uniform(.4, 1), stroke=r_.uniform(1.2, 2.4)))
    sk(p, dr)


def dark_seams(p, clip, step, col="#0e0e14", a=.5, vertical=False, seed=0, w=2.5):
    """drawn joints across a dark field (door panel boards, road seams): they break one-tone darks with real lines"""
    r_ = np.random.default_rng(abs(int(seed)))
    def dr(c):
        for k in range(0, 2400, step):
            o = k + r_.uniform(-step * .15, step * .15)
            if vertical: c.drawLine(o, 0, o + r_.uniform(-6, 6), H, skp(col, a, stroke=w))
            else: c.drawLine(0, o, W, o + r_.uniform(-10, 10), skp(col, a, stroke=w))
    sk(p, dr, clip=clip)


# ====================================================================================== P4: THE STREET
S35_LAMP = (905, 330)          # 35: the street lamp behind the garden wall (upper right, behind the protector)
S35_WALL_Y = 1000              # the top of the low garden wall

def street_wall(lamp=False, seed=35):
    """35 WALL_TWO: a dusk street from across the pavement: dusk sky, a terraced house with windows and a door, a hedge, a low brick
    garden wall (its top at S35_WALL_Y: the protector sits on it, upper right), a street lamp behind the wall (off | on), the pavement
    (YOU stands on it, lower left). The band y 1290-1440 holds the dark pavement."""
    skyp, house, wall, pav = Plane(), Plane(), Plane(), Plane()
    sky(skyp, (-60, -60, 1140, 700), [(0, "#2a2c52"), (.55, "#5a4a78"), (1, "#c88a7a")], seed=seed, stars=40,
        clouds=[(260, 300, 520, 26, "#e8a890", .35), (820, 220, 420, 20, "#d89aa0", .3)])
    # the terraced house: brick, a roof line with chimneys, two windows upstairs (one lit), a door and a window downstairs
    roof = poly([(-60, 330), (1140, 290), (1140, 380), (-60, 410)])
    form(house, poly([(-60, 300), (1140, 260), (1140, 390), (-60, 420)]), "#3a3446", shade="#1e1a28", light=(0, -.8, .5), core=None, grad=.5, ink=6, ink_col=INK)
    for cx in (180, 700):
        form(house, rect(cx, 190, cx + 90, 320), "#5a4048", shade="#2a1e26", light=(-.6, -.3, .7), core=.1, ink=6, ink_col=INK)
        form(house, rect(cx - 8, 176, cx + 98, 196), "#4a3640", shade="#24181e", light=(0, -.9, .4), core=None, ink=5, ink_col=INK)
    bricks(house, rect(-60, 400, 1140, 1010), "#7a5a52", seed=seed + 1, course=28, length=76, lit="#c89a8a")
    window(house, 90, 480, 330, 720, glass=("#141a2c", "#3a4466"), bars=(1, 1), seed=seed)
    window(house, 600, 470, 860, 720, lit=PAL["window_warm"], curtain=PAL["curtain"], bars=(1, 1), seed=seed + 2)
    window(house, 90, 800, 330, 1000, glass=("#141a2c", "#2e3858"), bars=(1, 0), sill=False, seed=seed + 3)
    # the front door (dark blue, a fanlight with no numbers)
    form(house, rect(430, 760, 560, 1010), "#24304a", shade="#121826", light=(-.4, -.4, .8), core=.08, ink=6, ink_col=INK)
    for (a, b, c_, d) in ((448, 790, 542, 880), (448, 900, 542, 990)): house.ink(rect(a, b, c_, d), 3, "#0e121c")
    house.flat(rect(436, 730, 554, 758), "#c8a070"); house.ink(rect(436, 730, 554, 758), 4, INK)
    form(house, ellipse(540, 890, 7, 7), "#c8a050", shade="#6a5020", light=(-.3, -.5, .8), core=.1, ink=3, ink_col=INK)
    # the hedge behind the wall (right part), a drainpipe
    house.stroke([(380, 400), (380, 1010)], 10, 10, "#2a2a34", taper=(0, 0))
    hedge(wall, (560, 830, 1140, 1010), "#2a4a30", "#7a9a5a", seed=seed + 4, n=700, rim="#e8b080")
    # the street lamp behind the wall
    bulb = lamp_post(wall, S35_LAMP[0] - 60, 1010, S35_LAMP[1] - 30, lamp, s=1.0)
    # the low garden wall: brick courses, a stone coping (the protector's seat)
    bricks(wall, rect(420, S35_WALL_Y + 22, 1140, 1210), "#8a5e4e", seed=seed + 5, course=34, length=88, lit="#d8a080")
    form(wall, rect(408, S35_WALL_Y, 1140, S35_WALL_Y + 26), "#b8ada0", shade="#6a6470", light=(0, -.9, .4), core=None, grad=.5,
         rim="#ffd8a8" if lamp else "#c8b8d8", rim_dir=(0, -1, 0), rim_px=4, ink=6, ink_col=INK)
    wall.flat(rect(408, S35_WALL_Y + 26, 1140, S35_WALL_Y + 36), "#16121a", alpha=.8)
    form(wall, rect(408, S35_WALL_Y + 26, 440, 1210), "#9a8a80", shade="#5a5058", light=(-.5, -.3, .8), core=None, ink=5, ink_col=INK)   # the wall's end pier
    # the pavement: slabs to the frame bottom, the kerb at the far left
    pm = paving(pav, [(-200, 1960), (1280, 1960), (1140, 1010), (-60, 1010)], "#4a4a5a", seed=seed + 6, rows=12, cols=6, gap="#24242e")
    pav.multiply(rect(-60, 1206, 1140, 1240), (.4, .4, .5), alpha=.8, blur=10)         # the wall's foot shadow
    if lamp:
        ellip_radial(pav, 820, 1300, 520, 240, PAL["lamp_warm"], .32, clip=pm)
        radial(house, bulb[0], bulb[1], 520, "#ffcf9a", .28)
    ellip_radial(pav, 540, 1700, 900, 400, "#1a1a28", .35, clip=pm)                     # the near pavement in shade (the caption field)
    glow = [(bulb[0], bulb[1], 260, "#ffc070", .75, 1.6), (bulb[0], bulb[1], 70, "#fff0d0", .9, 2.0)] if lamp else []
    L = light_dict(glow=glow + [(540, 640, 900, "#d88a8a", .16, 1.6)], core=[(560, 760, 380, "#ffe0c0", .06)],
                   haze=[(500, 760, "#8a7a9a", .14)], vig=.2, vig_col=(.05, .05, .08), bloom=(.8, .3, (1, .82, .6)))
    src = bulb if lamp else (540, 420)
    return dict(back=[(skyp, dict(blur=1.2)), (house, dict(blur=1.0, haze=.12, haze_col="#6a5a80"))], front=[(wall, dict(blur=.6)), (pav, dict(blur=.4))],
                L=L, fig_L=(-.2, -.5, .85), rim="#ffc890" if lamp else "#d8b8e0", rd=lambda x, y: rdir(x, y, src), src=src, bulb=bulb,
                wall_y=S35_WALL_Y)


S36_LAMP = (-40, 1150)         # 36: the lamp low at the left (off frame) throws the shadow up the wall

def wall_lit(seed=36):
    """36 WALL_SHADOW: the reverse from the lamp's side: the warm lit house wall fills the top two-thirds (the lizard shadow's screen),
    a strip of night sky and the eaves at the top (moon behind the house: cool rim on the roof), a window to one side, the low garden wall
    and a dark hedge base at the bottom (the band: dark, cool, under BETRAYAL / BLINDNESS)."""
    skyp, house, low = Plane(), Plane(), Plane()
    sky(skyp, (-60, -60, 1140, 260), [(0, "#141a30"), (1, "#2a3456")], seed=seed, stars=30)
    form(house, poly([(-60, 150), (1140, 120), (1140, 210), (-60, 236)]), "#2e2a3a", shade="#16121e", light=(0, -.8, .5), core=None, grad=.5,
         rim=PAL["moon_rim"], rim_dir=(0, -1, 0), rim_px=5, ink=6, ink_col=INK)
    hm = bricks(house, rect(-60, 230, 1140, 1180), "#b07a5a", seed=seed + 1, course=30, length=82, var=.06, lit="#ffd0a0")
    window(house, 820, 330, 1040, 600, glass=("#141a2c", "#2a3450"), bars=(1, 1), seed=seed)
    house.stroke([(760, 230), (760, 1180)], 11, 11, "#3a2e30", taper=(0, 0))                     # a drainpipe
    for y in (420, 760, 1060): house.flat(rect(748, y, 772, y + 14), "#2a2224")
    # the lamp's light: a warm wash from the low left, falling off up and to the right (painted, so the wall is never one field)
    ellip_radial(house, 60, 1120, 1300, 1100, "#ffd8a0", .42, clip=hm, power=1.2)
    house.multiply(rect(-60, 230, 1140, 330), (.55, .5, .62), alpha=.8, blur=30)                 # under the eaves
    # the low garden wall and the dark hedge base (the band)
    hedge(low, (-60, 1120, 1140, 1990), "#1e3024", "#4a6a4a", seed=seed + 2, n=1600, leaf=(10, 20), dark="#0e1612")
    form(low, rect(-60, 1180, 1140, 1206), "#8a8494", shade="#3a3644", light=(-.6, -.5, .6), core=None, grad=.5, rim="#ffd8a8",
         rim_dir=(-1, -.3, 0), rim_px=4, ink=6, ink_col=INK)
    low.multiply(rect(-60, 1206, 1140, 1990), (.55, .58, .72), alpha=.7, blur=30)
    L = light_dict(glow=[(S36_LAMP[0], S36_LAMP[1], 700, "#ffb860", .45, 1.4), (900, 60, 420, "#9ab0e0", .18, 1.6)],
                   core=[(500, 820, 420, "#ffe0c0", .06)], haze=[(1100, 1300, "#3a3a52", .1)], vig=.2, vig_col=(.04, .04, .07),
                   bloom=(.82, .28, (1, .82, .6)))
    return dict(back=[(skyp, dict(blur=1.0)), (house, dict(blur=.8))], front=[(low, dict(blur=.5))], L=L, fig_L=(-.7, -.1, .7),
                rim="#ffc890", rd=lambda x, y: rdir(x, y, S36_LAMP), src=S36_LAMP, wall_mask=hm)


def _house_row(p, y_top, y_base, seed, lit_p=.45, shade_k=0.0):
    """a terrace of house fronts across the street (37): brick, windows (some lit, curtains), doors, roofs and chimneys"""
    r_ = np.random.default_rng(abs(int(seed))); x = -80
    while x < 1140:
        w = r_.uniform(240, 320); top = y_top + r_.uniform(-20, 20)
        base = ["#6a4a44", "#5a4a50", "#7a5a4a", "#4e4652"][int(r_.integers(4))]
        bricks(p, rect(x, top, x + w, y_base), base, seed=seed + int(x), course=18, length=46, var=.08, lit="#a88070")
        form(p, poly([(x - 6, top + 4), (x + w + 6, top + 4), (x + w - 10, top - 40), (x + 10, top - 40)]), "#2a2634", shade="#141218",
             light=(0, -.8, .5), core=None, ink=4, ink_col=INK, rim=PAL["moon_rim"], rim_dir=(0, -1, 0), rim_px=3)
        cx = x + r_.uniform(.15, .7) * w
        form(p, rect(cx, top - 90, cx + 36, top - 30), "#4a3a40", shade="#24181e", light=(-.6, -.3, .7), core=.1, ink=4, ink_col=INK)
        for (wx, wy, ww, wh) in ((x + .14 * w, top + 40, .3 * w, 110), (x + .56 * w, top + 40, .3 * w, 110), (x + .56 * w, y_base - 270, .3 * w, 150), (x + .14 * w, top + 200, .3 * w, 110)):
            lit = r_.random() < lit_p
            window(p, wx, wy, wx + ww, wy + wh, lit=PAL["window_warm"] if lit else None, curtain=PAL["curtain"] if lit else None,
                   bars=(1, 1), seed=seed + int(wx), ink=4)
        dx = x + .16 * w
        form(p, rect(dx, y_base - 290, dx + .26 * w, y_base), ["#24304a", "#4a2428", "#2a3a2a"][int(r_.integers(3))], shade="#0e0e16",
             light=(-.4, -.4, .8), core=.08, ink=4, ink_col=INK)
        x += w


S37_LAMPS = [(150, 470), (560, 520), (900, 545)]

def rain_street(seed=37):
    """37 STREET_WALK: across a wet night street: house fronts with lit windows (y 210-760), lamps in a row receding along the far
    pavement, the far pavement where the pair walks (feet at y ~1100), the kerb, the wet road with lamp streaks and puddle rings to the
    frame bottom (the band: dark wet road)."""
    skyp, fr, pav, road = Plane(), Plane(), Plane(), Plane()
    sky(skyp, (-60, -60, 1140, 400), [(0, "#121a30"), (1, "#26304e")], seed=seed, stars=0, moon=None)
    _house_row(fr, 210, 1010, seed + 1, lit_p=.5)
    fr.multiply(rect(-60, 160, 1140, 1010), (.62, .66, .82), alpha=.55)
    bulbs = []
    for (x, y) in S37_LAMPS:
        s = .85 + .25 * (x / 1080)
        bulbs.append(lamp_post(fr, x, 1060, y, True, s=s, arm=-1 if x > 540 else 1))
    pm = paving(pav, [(-60, 1150), (1140, 1150), (1140, 1010), (-60, 1010)], "#4a4e60", seed=seed + 2, rows=4, cols=8, gap="#181a24")
    for (bx, by) in bulbs: ellip_radial(pav, bx, 1090, 260, 70, PAL["lamp_warm"], .45, clip=pm)
    form(pav, rect(-60, 1150, 1140, 1176), "#7a7a88", shade="#3a3a48", light=(0, -.9, .4), core=None, grad=.5, rim="#ffd8a8",
         rim_dir=(0, -1, 0), rim_px=3, ink=5, ink_col=INK)
    pav.flat(rect(-60, 1176, 1140, 1200), "#0e0e14")
    rs = rect(-60, 1200, 1140, 1990); rm = fullm(rs)
    road.grad(rs, [(0, "#1e2438"), (.4, "#181c2c"), (1, "#20263a")], (0, 1200), (0, 1990))
    dark_seams(road, rm, 150, col="#0c0c12", a=.6, seed=seed)
    for i, (bx, by) in enumerate(bulbs):
        streak(road, bx, 1210, 1960, 34, PAL["lamp_warm"], a=.75, clip=rm, seed=seed + i)
    for k, x in enumerate((60, 330, 470, 700, 1000)):                     # lit windows' reflections, thin and cool-warm
        streak(road, x, 1220, 1700, 12, "#e8c890", a=.35, clip=rm, seed=seed + 20 + k, wob=3)
    puddles(road, rm, 9, (0, 1260, 1080, 1900), "#3a4462", seed=seed + 3)
    L = light_dict(glow=[(b[0], b[1], 200 * (.85 + .25 * b[0] / 1080), "#ffc070", .7, 1.6) for b in bulbs] +
                   [(b[0], b[1], 50, "#fff0d0", .9, 2.0) for b in bulbs],
                   core=[(540, 900, 380, "#ffe0c0", .05)], haze=[(380, 760, "#3a4466", .16), (1000, 1120, "#4a4a66", .12)], vig=.22,
                   vig_col=(.04, .04, .07), bloom=(.78, .32, (1, .82, .6)))
    src = bulbs[1]
    return dict(back=[(skyp, dict(blur=1.0)), (fr, dict(blur=1.2, haze=.1, haze_col="#3a4466")), (pav, dict(blur=.8))], front=[(road, dict(blur=.5))],
                L=L, fig_L=(-.2, -.4, .9), rim="#ffc890", rd=lambda x, y: rdir(x, y, src), src=src, bulbs=bulbs, ground_y=1110)


S38_LAMP = (930, 120)

def umbrella_ground(seed=38):
    """38 UMBRELLA: from slightly above: the wet paving round the pair under the lamp (upper right, off the top), puddles with rain rings,
    a kerb running diagonally across the lower left, the road beyond it dark (the band: dark wet pavement)."""
    g = Plane()
    pm = paving(g, [(-400, 2100), (1500, 2100), (1240, -80), (-160, -80)], "#4e5266", seed=seed, rows=18, cols=8, gap="#181a24", var=.15)
    ellip_radial(g, 760, 520, 900, 760, PAL["lamp_warm"], .34, clip=pm)
    ks = poly([(-60, 1500), (600, 1990), (480, 1990), (-60, 1600)])
    form(g, poly([(-60, 1460), (660, 1990), (600, 1990), (-60, 1510)]), "#8a8a98", shade="#3a3a48", light=(.3, -.8, .5), core=None, ink=5, ink_col=INK)
    g.flat(poly([(-60, 1510), (600, 1990), (-60, 1990)]), "#262a3c")
    rm = fullm(poly([(-60, 1510), (600, 1990), (-60, 1990)]))
    dark_seams(g, rm, 70, col="#0e1018", a=.8, seed=seed, w=3)
    streak(g, 200, 1560, 1980, 30, PAL["lamp_warm"], a=.55, clip=rm, seed=seed + 5)
    puddles(g, rm, 4, (0, 1650, 420, 1900), "#4a5474", seed=seed + 6)
    puddles(g, fullm(rect(-60, -60, 1140, 1990)), 14, (0, 200, 1080, 1800), "#3a4460", seed=seed + 1, scale=1.4)
    g.multiply(rect(-60, 1150, 1140, 1990), (.5, .52, .66), alpha=.55, blur=60)
    L = light_dict(glow=[(S38_LAMP[0], S38_LAMP[1], 700, "#ffc070", .45, 1.5)], core=[(520, 760, 380, "#ffe0c0", .06)],
                   haze=[(0, 300, "#4a4a66", .1)], vig=.22, vig_col=(.04, .04, .07), bloom=(.8, .3, (1, .82, .6)))
    return dict(back=[(g, dict(blur=1.4))], front=[], L=L, fig_L=(.4, -.6, .7), rim="#ffc890", rd=lambda x, y: rdir(x, y, S38_LAMP), src=S38_LAMP)


S39_LAMP = (930, 200)

def rain_wall(seed=39):
    """39 FACE_UMBRELLA: a lit wet wall behind YOU (the lamp behind her, upper right): wet brick with rain runs, a window edge at the
    right, the lamp's warm falloff; the lower part in shade (her collar and the shaded side in the band)."""
    w = Plane()
    hm = bricks(w, rect(-60, -60, 1140, 1990), "#9a6a58", seed=seed, course=34, length=92, var=.07, lit="#ffd0a0")
    window(w, 860, 300, 1160, 760, glass=("#141a2c", "#2e3858"), bars=(1, 1), seed=seed)
    ellip_radial(w, S39_LAMP[0], S39_LAMP[1], 1000, 1100, "#ffd8a0", .32, clip=hm, power=1.4)
    w.multiply(rect(-60, -60, 1140, 1990), (.72, .7, .8), alpha=.6)
    r_ = np.random.default_rng(seed)
    def runs(c):                         # wet runs down the brick: thin lighter lines
        for k in range(40):
            x = r_.uniform(0, 1080); y0 = r_.uniform(0, 900); l = r_.uniform(120, 500)
            c.drawLine(x, y0, x + r_.uniform(-6, 6), y0 + l, skp("#ffe8c8", r_.uniform(.15, .3), stroke=r_.uniform(1.5, 3)))
    sk(w, runs)
    w.multiply(rect(-60, 1050, 1140, 1990), (.42, .44, .6), alpha=.75, blur=80)
    L = light_dict(glow=[(S39_LAMP[0], S39_LAMP[1], 520, "#ffc070", .55, 1.5), (S39_LAMP[0], S39_LAMP[1], 110, "#fff0d0", .7, 2.0)],
                   core=[(500, 680, 340, "#ffe0c0", .06)], vig=.22, vig_col=(.04, .04, .07), bloom=(.8, .3, (1, .82, .6)))
    return dict(back=[(w, dict(blur=2.2))], front=[], L=L, fig_L=(.5, -.5, .7), rim="#ffc890", rd=lambda x, y: rdir(x, y, S39_LAMP), src=S39_LAMP,
                wall_mask=hm)


S40_LAMP = (560, 150)

def street_high(seed=40):
    """40 STREET_SHADOW: high across the street: the far pavement at the top with house steps and railings, the lamp at the top (its pool
    round the pair), the near pavement where the long shadows fall toward us, the kerb and the wet road at the bottom (the band)."""
    g, top = Plane(), Plane()
    bricks(top, rect(-60, -60, 1140, 190), "#6a4a44", seed=seed, course=20, length=50, lit="#a88070")
    for x in range(-40, 1140, 360):
        form(top, rect(x, 60, x + 120, 190), "#24304a", shade="#0e0e16", light=(-.4, -.4, .8), core=.08, ink=4, ink_col=INK)
    railm = rect(-60, 160, 1140, 200)
    form(top, railm, "#3a3a46", shade="#16161e", light=(0, -.8, .5), core=None, ink=4, ink_col=INK)
    pm = paving(g, [(-300, 1240), (1380, 1240), (1140, 190), (-60, 190)], "#50546a", seed=seed + 1, rows=11, cols=6, gap="#181a24")
    ellip_radial(g, S40_LAMP[0], 520, 620, 420, PAL["lamp_warm"], .5, clip=pm, power=1.1)
    puddles(g, pm, 6, (40, 300, 1040, 1200), "#3e4864", seed=seed + 2)
    form(g, rect(-60, 1240, 1140, 1272), "#8a8a98", shade="#3a3a48", light=(0, -.9, .4), core=None, grad=.5, rim="#ffd8a8", rim_dir=(0, -1, 0),
         rim_px=3, ink=5, ink_col=INK)
    g.flat(rect(-60, 1272, 1140, 1300), "#0e0e14")
    rs = rect(-60, 1300, 1140, 1990); rm = fullm(rs)
    g.grad(rs, [(0, "#1a2034"), (1, "#20263a")], (0, 1300), (0, 1990))
    dark_seams(g, rm, 130, col="#0c0c12", a=.6, seed=seed)
    streak(g, S40_LAMP[0] + 40, 1310, 1960, 40, PAL["lamp_warm"], a=.6, clip=rm, seed=seed + 4)
    puddles(g, rm, 5, (0, 1480, 1080, 1900), "#323a56", seed=seed + 3)
    form(top, rect(S40_LAMP[0] - 14, -60, S40_LAMP[0] + 14, 170), "#2a2e3a", shade="#12141c", light=(-.3, -.5, .8), core=.1, ink=5, ink_col=INK)
    L = light_dict(glow=[(S40_LAMP[0], S40_LAMP[1], 420, "#ffc070", .55, 1.5), (S40_LAMP[0], S40_LAMP[1], 90, "#fff0d0", .7, 2.0)],
                   core=[(540, 560, 360, "#ffe0c0", .06)], vig=.22, vig_col=(.04, .04, .07), bloom=(.8, .3, (1, .82, .6)))
    return dict(back=[(g, dict(blur=.9)), (top, dict(blur=1.0))], front=[], L=L, fig_L=(0, -.7, .7), rim="#ffc890",
                rd=lambda x, y: rdir(x, y, S40_LAMP), src=S40_LAMP)


# ====================================================================================== P5: THE HOME
S41_WIN = (180, 470, 900, 1080)     # the window: YOU behind the left half, the curtain (the shadow's screen) on the right half
S41_CURT = (560, 470, 900, 1080)

def home(lamp=False, seed=41):
    """41 HOME: across a dark street: a plain house front at night; one big sash window (a room behind: wall, a picture-less frame of
    a shelf, a standard lamp off | on), a pale curtain drawn across its right half (the lamp behind it lights it: the shadow's screen),
    a front door with a step at the right edge, the roof edge and a dark starry sky at the top, a dark garden with a low fence and a
    hedge at the bottom (the band). Returns the room (back), the curtain (mid, drawn over YOU) and the front (frame, wall, garden)."""
    room, curt, front = Plane(), Plane(), Plane()
    x0, y0, x1, y1 = S41_WIN
    rs = rect(x0 - 10, y0 - 10, x1 + 10, y1 + 10)
    on = 1.0 if lamp else 0.0
    room.grad(rs, [(0, mix("#5a4a5a", "#e8b070", on * .8)), (1, mix("#3a2e3a", "#a8703a", on * .8))], (x0, y0), (x0, y1))
    for yy in range(y0 + 60, y1, 46):                                       # wallpaper stripes (drawn)
        pass
    def wp(c):
        for xx in range(x0 - 10, x1 + 10, 38):
            c.drawLine(xx, y0, xx, y1, skp(mix("#7a5a50", "#ffd8a0", on * .6), .35, stroke=6))
    sk(room, wp)
    form(room, rect(x0 + 30, y0 + 360, x0 + 300, y0 + 380), "#6a4a34", shade="#3a2618", light=(-.3, -.5, .8), core=None, ink=4, ink_col=INK)  # a shelf
    for k, cc in enumerate(("#8a5a4a", "#4a6a8a", "#c8a060", "#5a7a5a")):
        form(room, rect(x0 + 50 + k * 34, y0 + 300 - k * 6, x0 + 78 + k * 34, y0 + 360), cc, shade=mix(cc, "#000000", .5), light=(-.3, -.5, .8), core=.1, ink=3, ink_col=INK)
    curt_s = rect(S41_CURT[0], y0 - 10, x1 + 10, y1 + 10); cm = fullm(curt_s)
    ccol = mix(PAL["curtain"], "#fff0d0", .35 * on) if lamp else mix(PAL["curtain"], "#4a3a48", .45)
    curt.flat(curt_s, ccol)
    r_ = np.random.default_rng(seed)
    for k in range(7):                                                     # curtain folds: dark troughs and lit ridges
        fx = S41_CURT[0] + (x1 - S41_CURT[0]) * (k + .5) / 7 + r_.uniform(-6, 6)
        curt.stroke([(fx, y0), (fx + r_.uniform(-4, 4), (y0 + y1) / 2), (fx + r_.uniform(-10, 10), y1)], 10, 16, mix(ccol, "#3a2018", .45), alpha=.6, clip=cm)
        curt.stroke([(fx + 14, y0), (fx + 16, y1)], 3, 5, mix(ccol, "#fff8e8", .5), alpha=.5, clip=cm)
    curt.stroke([(S41_CURT[0] + 4, y0), (S41_CURT[0] + 10, y1)], 6, 8, mix(ccol, "#2a1a14", .5), alpha=.8)          # the leading edge
    if lamp: ellip_radial(curt, 780, 760, 340, 520, "#fff0c8", .45, clip=cm)
    # the house front: brick round the window, the frame and glazing bars over everything inside, the door at the right
    hs = path_diff_rect(-60, 160, 1140, 1240, x0, y0, x1, y1)
    form(front, poly([(-60, 120), (1140, 100), (1140, 190), (-60, 200)]), "#2a2634", shade="#141218", light=(0, -.8, .5), core=None,
         rim=PAL["moon_rim"], rim_dir=(0, -1, 0), rim_px=5, ink=6, ink_col=INK)
    bm = fullm(hs); bricks(front, hs, "#5a4048", seed=seed + 1, course=30, length=80, lit="#8a6a78", clip=bm)
    front.multiply(hs, (.7, .72, .9), alpha=.5)
    if lamp: ellip_radial(front, (x0 + x1) / 2, (y0 + y1) / 2, 700, 700, "#ffb870", .3, clip=bm)
    window(front, x0, y0, x1, y1, glass=("#000000", "#000000"), lit="#000000", bars=(1, 1), sill=True, seed=seed)
    # (window() painted the glass; clear it back out so the room shows: the frame and bars stay)
    gl = fullm(rect(x0, y0, x1, y1)); bars = np.zeros((H, W), np.float32)
    bw = max(5, (x1 - x0) * .035); xm = (x0 + x1) / 2; ym = (y0 + y1) / 2
    bars[int(y0):int(y1), int(xm - bw / 2):int(xm + bw / 2)] = 1; bars[int(ym - bw / 2):int(ym + bw / 2), int(x0):int(x1)] = 1
    keep = 1 - gl * (1 - bars)
    front.rgb *= keep[..., None]; front.a *= keep
    def refl(c):                                                            # glass reflections: two pale diagonal streaks
        for (a, b, wdt) in ((.08, .3, 16), (.6, .78, 9)):
            c.drawPath(path_of([(x0 + (x1 - x0) * a, y1), (x0 + (x1 - x0) * (a + .06), y1), (x0 + (x1 - x0) * (b + .06), y0), (x0 + (x1 - x0) * b, y0)]),
                       skp("#c8d8f0", .1))
    sk(front, refl)
    # the door at the right edge, a step
    form(front, rect(960, 560, 1140, 1180), "#3a2228", shade="#1a0e12", light=(-.4, -.4, .8), core=.08, ink=6, ink_col=INK)
    front.ink(rect(985, 600, 1140, 860), 3, "#120a0c"); front.ink(rect(985, 900, 1140, 1150), 3, "#120a0c")
    form(front, rect(940, 1180, 1140, 1220), "#7a7484", shade="#3a3644", light=(0, -.9, .4), core=None, ink=5, ink_col=INK)
    # the dark garden: a low picket fence and a hedge across the bottom (the band)
    hedge(front, (-60, 1150, 1140, 1990), "#16241a", "#3a5240", seed=seed + 2, n=1500, leaf=(10, 22), dark="#0c120e")
    def fence(c):
        for x in range(-40, 1140, 64):
            c.drawPath(path_of([(x, 1990), (x, 1330), (x + 18, 1300), (x + 36, 1330), (x + 36, 1990)]), skp("#3a3a4a"))
            c.drawLine(x + 30, 1330, x + 30, 1990, skp("#1a1a24", .8, stroke=5))
            c.drawLine(x + 2, 1335, x + 18, 1306, skp(PAL["moon_rim"], .45, stroke=3))
        c.drawRect(skia.Rect(-60, 1420, 1140, 1446), skp("#2e2e3c")); c.drawRect(skia.Rect(-60, 1700, 1140, 1726), skp("#2e2e3c"))
    sk(front, fence)
    front.multiply(rect(-60, 1240, 1140, 1990), (.6, .62, .78), alpha=.6, blur=30)
    sk_sky = Plane(); sky(sk_sky, (-60, -60, 1140, 220), [(0, "#0e1428"), (1, "#20294a")], seed=seed, stars=36, moon=(860, 60, 34))
    lamp_pt = (800, 760)
    L = light_dict(glow=([(lamp_pt[0], lamp_pt[1], 560, "#ffb860", .45, 1.5)] if lamp else []) + [(860, 60, 260, "#a8bce8", .25, 1.6)],
                   core=[(420, 760, 300, "#ffe0c0", .05)], vig=.22, vig_col=(.04, .04, .07), bloom=(.8, .3, (1, .82, .6)))
    src = lamp_pt if lamp else (860, 60)
    return dict(back=[(sk_sky, dict(blur=1.0)), (room, dict(blur=2.0))], mid=[(curt, dict(blur=.8))], front=[(front, dict(blur=.5))], L=L,
                fig_L=(.6, -.3, .75), rim="#ffc890" if lamp else "#a8b8d8", rd=lambda x, y: rdir(x, y, src), src=src, curtain_mask=cm)


# ====================================================================================== P6: THE OFFICE
S42_DOOR = (170, 440, 910)          # door left, top, right (it runs off the frame bottom)
S42_GLASS = (230, 500, 850, 1170)   # the frosted panel
S42_STRIP = (330, 520, 590, 1150)   # the clear strip through it

def office(seed=42):
    """42 OFFICE: from the corridor: a pale door with a frosted-glass panel and a vertical clear strip; inside, the cool office (blinds,
    a desk lamp, a plant) seen through the strip; the frosted glass glowing with the office light (the shadow's screen); the corridor's
    ceiling lights at the top; a blank lanyard card hanging from the handle; the dark lower door panel and corridor floor (the band).
    Returns inside (back), the frosted glass (mid, drawn over YOU except in the strip) and the door + corridor (front)."""
    inside, glass, front = Plane(), Plane(), Plane()
    gx0, gy0, gx1, gy1 = S42_GLASS; sx0, sy0, sx1, sy1 = S42_STRIP
    ins = rect(gx0 - 10, gy0 - 10, gx1 + 10, gy1 + 10)
    inside.grad(ins, [(0, "#c8d4e0"), (1, "#7a8aa0")], (0, gy0), (0, gy1))
    def blinds(c):
        for y in range(gy0, gy0 + 380, 22):
            c.drawRect(skia.Rect(gx0, y, gx1, y + 12), skp("#e8eef4", .8)); c.drawLine(gx0, y + 12, gx1, y + 12, skp("#5a6a80", .6, stroke=2))
    sk(inside, blinds)
    inside.flat(rect(gx0 - 10, gy0 + 860, gx1 + 10, gy1 + 10), "#8a7a6a")                           # the desk top
    form(inside, rect(gx0 - 10, gy0 + 860, gx1 + 10, gy0 + 890), "#b8a48a", shade="#6a5a48", light=(0, -.9, .4), core=None, ink=4, ink_col=INK)
    glass.flat(ins, "#d8e2ea", alpha=1.0)
    gm = fullm(rect(gx0, gy0, gx1, gy1))
    ellip_radial(glass, 640, 760, 420, 520, "#f4f8fc", .5, clip=gm)
    def frost(c):                         # the frosted pattern: fine horizontal reeds (drawn lines)
        for y in range(gy0, gy1, 12):
            c.drawLine(gx0, y, gx1, y, skp("#b8c6d2", .45, stroke=2))
    sk(glass, frost)
    # cut the clear strip out of the frosted glass (a thin edge stays)
    st = fullm(rect(sx0, sy0, sx1, sy1)); glass.rgb *= (1 - st)[..., None]; glass.a *= (1 - st)
    glass.ink(rect(sx0, sy0, sx1, sy1), 4, "#9aaabb")
    def strip_refl(c):
        c.drawPath(path_of([(sx0 + 20, sy1), (sx0 + 60, sy1), (sx1 - 20, sy0), (sx1 - 60, sy0)]), skp("#e8f0f8", .12))
    sk(glass, strip_refl)
    # the door and corridor
    dx0, dy0, dx1 = S42_DOOR
    ds = path_diff_rect(dx0, dy0, dx1, 1990, gx0, gy0, gx1, gy1)
    cor = path_diff_rect(-60, -60, 1140, 1990, dx0 - 40, dy0 - 40, dx1 + 40, 1990)
    front.flat(cor, "#6a7486")
    def cor_d(c):
        for x in range(-60, 1140, 120): c.drawLine(x, 0, x, 1990, skp("#5a6476", .5, stroke=3))      # wall panel joints
        for x in (300, 780):                                                                         # ceiling lights
            c.drawRoundRect(skia.Rect(x - 120, 250, x + 120, 290), 8, 8, skp("#f4f8ff"))
            c.drawRoundRect(skia.Rect(x - 120, 250, x + 120, 290), 8, 8, skp("#8a96a8", 1, stroke=4))
        c.drawRect(skia.Rect(-60, 0, 1140, 236), skp("#4a5262"))
        for x in range(-60, 1140, 90): c.drawLine(x, 0, x + 30, 236, skp("#3a4252", .6, stroke=3))
        c.drawRect(skia.Rect(-60, 1700, 1140, 1990), skp("#3a4050"))
        for y in (1760, 1850, 1950): c.drawLine(-60, y, 1140, y, skp("#2a2e3a", .7, stroke=3))
    sk(front, cor_d, clip=fullm(cor))
    form(front, path_diff_rect(dx0 - 40, dy0 - 40, dx1 + 40, 1990, dx0, dy0, dx1, 1990), "#c8ccd4", shade="#6a7080", light=(-.3, -.5, .8),
         core=None, grad=.4, ink=6, ink_col=INK)
    form(front, ds, "#b8bec8", shade="#5a6070", light=(-.3, -.5, .8), core=.05, grad=.4, ink=6, ink_col=INK)
    dm = fullm(ds)
    front.multiply(rect(dx0, 1180, dx1, 1990), (.42, .45, .58), alpha=.85, blur=20)                  # the lower panel in shade
    front.ink(rect(dx0 + 50, 1250, dx1 - 50, 1560), 4, "#3a3e4c"); front.ink(rect(dx0 + 50, 1600, dx1 - 50, 1990), 4, "#3a3e4c")
    # the handle with the blank lanyard card
    form(front, rect(800, 1150, 870, 1180), "#c8ccd0", shade="#5a5e68", light=(-.3, -.6, .7), core=.1, spec=None, ink=4, ink_col=INK)
    front.stroke([(812, 1165), (800, 1230), (820, 1290)], 7, 7, PAL["lanyard"], taper=(0, 0))
    front.stroke([(858, 1165), (868, 1230), (842, 1290)], 7, 7, PAL["lanyard"], taper=(0, 0))
    form(front, rect(792, 1282, 872, 1390), PAL["card_blank"], shade="#8a9098", light=(-.3, -.5, .8), core=None, grad=.4, ink=4, ink_col=INK)
    front.flat(rect(810, 1296, 854, 1306), "#9aa4b0")                                                    # the clip hole, no text
    L = light_dict(glow=[(640, 760, 520, "#e8f0ff", .4, 1.4), (300, 270, 260, "#f0f4ff", .35, 1.8), (780, 270, 260, "#f0f4ff", .35, 1.8)],
                   core=[(460, 720, 260, "#fff0e0", .05)], vig=.18, vig_col=(.04, .04, .07), bloom=(.8, .28, (.9, .94, 1.0)), sat=.92)
    src = (640, 760)
    return dict(back=[(inside, dict(blur=1.6))], mid=[(glass, dict(blur=.6))], front=[(front, dict(blur=.4))], L=L, fig_L=(.4, -.4, .8),
                rim="#e8f0ff", rd=lambda x, y: rdir(x, y, src), src=src, glass_mask=gm * (1 - st), strip=S42_STRIP)


# ====================================================================================== P7: THE BUILDING
S43_COLS = [175 + i * 146 for i in range(6)]      # six column centres
S43_TOP, S43_BASE = 560, 1050                     # the columns between the entablature and the top step

def building(flood=False, seed=43):
    """43 BUILDING: from low across an empty square at dusk: a plain stone building, six fluted columns, a blank pediment and frieze
    (NO flag, emblem, words or statue), a dark doorway between the middle columns, wide steps (the people stand on them), the square's
    paving to the bottom (the band: dark square). flood=True: lamps set in the bottom step light the columns from below."""
    skyp, bld, sq = Plane(), Plane(), Plane()
    sky(skyp, (-60, -60, 1140, 1100), [(0, "#1e2448"), (.55, "#4a4a7a"), (1, "#b88a8a")], seed=seed, stars=24,
        clouds=[(220, 260, 520, 24, "#c89aa8", .3), (860, 380, 440, 22, "#d8a8a8", .28)])
    stone = PAL["column_stone"]; sh = "#4a4658"
    # pediment and entablature
    form(bld, poly([(90, 470), (990, 470), (540, 300)]), stone, shade=sh, light=(.2, .8, .6) if flood else (0, -.8, .5), core=None, grad=.5,
         rim="#c8d0f0", rim_dir=(0, -1, 0), rim_px=5, ink=7, ink_col=INK)
    bld.ink(poly([(160, 455), (920, 455), (540, 330)]), 4, mix(stone, "#000000", .5))
    form(bld, rect(70, 470, 1010, 560), stone, shade=sh, light=(0, .8, .6) if flood else (0, -.8, .5), core=None, grad=.5, ink=7, ink_col=INK)
    for x in range(100, 1000, 60): bld.flat(rect(x, 490, x + 22, 530), mix(stone, "#000000", .3))          # plain dentils (no letters)
    # the wall behind the columns, the dark doorway
    ws = rect(110, 560, 970, S43_BASE); form(bld, ws, mix(stone, "#3a3a50", .45), shade="#2a2838", light=(0, -.5, .8), core=None, grad=.5, ink=0)
    def joints(c):
        for y in range(580, S43_BASE, 48): c.drawLine(110, y, 970, y, skp("#2a2838", .45, stroke=2.5))
    sk(bld, joints, clip=fullm(ws))
    form(bld, rect(470, 720, 610, S43_BASE), "#14121c", shade="#0a0a10", light=(0, -.5, .8), core=None, ink=5, ink_col=INK)
    # six fluted columns
    for cx in S43_COLS:
        cs = rect(cx - 40, S43_TOP, cx + 40, S43_BASE)
        form(bld, cs, stone, shade=sh, light=(.2, .7, .7) if flood else (-.4, -.3, .85), core=.12, grad=.6, rim="#c8d0f0",
             rim_dir=(1, 0, 0), rim_px=4, ink=6, ink_col=INK)
        cm = fullm(cs)
        for k in range(-3, 4):
            bld.stroke([(cx + k * 10, S43_TOP + 20), (cx + k * 10, S43_BASE - 20)], 3, 3, mix(stone, "#000000", .45), alpha=.55, clip=cm, taper=(0, 0))
        form(bld, rect(cx - 52, S43_TOP - 4, cx + 52, S43_TOP + 22), stone, shade=sh, light=(0, -.8, .5), core=None, ink=5, ink_col=INK)
        form(bld, rect(cx - 52, S43_BASE - 24, cx + 52, S43_BASE), stone, shade=sh, light=(0, -.8, .5), core=None, ink=5, ink_col=INK)
    # wide steps (treads lit, risers in shade, a dark line under each nosing)
    y = S43_BASE; i = 0
    while i < 5:
        tr, rh = 16 + 4 * i, 30 + 6 * i; ext = 30 + 26 * i
        form(bld, rect(70 - ext, y, 1010 + ext, y + tr), mix(stone, "#ffffff", .1), shade=sh, light=(0, -.9, .4), core=None, ink=5, ink_col=INK)
        form(bld, rect(70 - ext, y + tr, 1010 + ext, y + tr + rh), mix(stone, "#3a3a50", .3), shade=sh, light=(0, .3, .9), core=None, ink=5, ink_col=INK)
        bld.flat(rect(70 - ext, y + tr, 1010 + ext, y + tr + 6), "#14121c", alpha=.8)
        y += tr + rh; i += 1
    steps_bottom = y
    if flood:
        for cx in S43_COLS:
            ellip_radial(bld, cx, S43_BASE - 30, 110, 520, "#ffd8a0", .55, clip=bld.a, power=1.3)
    # the square: big paving slabs in perspective to the frame bottom
    pm = paving(sq, [(-900, 1990), (1980, 1990), (1180, steps_bottom), (-100, steps_bottom)], "#5a586a", seed=seed + 2, rows=10, cols=8, gap="#1c1a26")
    sq.multiply(rect(-60, steps_bottom, 1140, 1990), (.55, .56, .72), alpha=.6, blur=50)
    lamps = [(cx, S43_BASE + 8) for cx in S43_COLS] if flood else []
    L = light_dict(glow=[(540, 1000, 900, "#e8a8a0", .18, 1.5)] + [(x, y_, 120, "#ffd090", .6, 1.6) for x, y_ in lamps],
                   core=[(540, 800, 380, "#ffe0c0", .04)], haze=[(900, 1150, "#5a5070", .14)], vig=.2, vig_col=(.04, .04, .07),
                   bloom=(.8, .3, (1, .84, .62)))
    src = (540, 1060) if flood else (540, 980)
    return dict(back=[(skyp, dict(blur=1.0)), (bld, dict(blur=.7))], front=[(sq, dict(blur=.5))], L=L, fig_L=(.2, -.3, .9) if not flood else (0, .5, .8),
                rim="#c8d0f0", rd=lambda x, y: rdir(x, y, src), src=src, steps=(S43_BASE, steps_bottom))


SETS = dict(street_wall=street_wall, wall_lit=wall_lit, rain_street=rain_street, umbrella_ground=umbrella_ground, rain_wall=rain_wall,
            street_high=street_high, home=home, office=office, building=building)


# ====================================================================================== the new bend: C's drawn extras on A's plates
def ripples(p, box, n, col, seed=0, clip=None, w=(2.5, 6.0), ln=(40, 170), a=(.3, .75)):
    """drawn ripple lines on water: short horizontal strokes, longer and thicker toward the lens (never noise)"""
    x0, y0, x1, y1 = box; r_ = np.random.default_rng(abs(int(seed)))
    def dr(c):
        for k in range(n):
            x, y = r_.uniform(x0, x1), r_.uniform(y0, y1); t = (y - y0) / max(1, y1 - y0)
            l = r_.uniform(*ln) * (.4 + t); ww = r_.uniform(*w) * (.5 + t)
            pa = skia.Path(); pa.moveTo(x - l / 2, y); pa.quadTo(x, y - ww * .8, x + l / 2, y)
            c.drawPath(pa, skp(col, r_.uniform(*a), stroke=ww))
    sk(p, dr, clip=clip)


def moon_disc(p, x, y, r, clip=None):
    """a big moon with haze rings, painted only where clip (the sky) allows"""
    def mo(c):
        for k, a in ((4.5, .07), (3.0, .12), (1.8, .2)):
            c.drawCircle(x, y, r * k, skp("#c8d4ec", a, blur=r * .5))
        c.drawCircle(x, y, r, skp(PAL["moon"]))
        for (dx, dy, rr) in ((-.3, -.2, .22), (.28, .3, .16), (.1, -.45, .1), (-.15, .4, .12)):
            c.drawCircle(x + dx * r, y + dy * r, rr * r, skp("#d4d8cc", .85))
    sk(p, mo, clip=clip)


def splash(p, x, y, s, seed=0, col="#dce8f4"):
    """a fish splash: a crown of drops and a ring on the water"""
    r_ = np.random.default_rng(abs(int(seed)))
    def dr(c):
        c.drawOval(skia.Rect(x - s, y - s * .18, x + s, y + s * .18), skp(col, .6, stroke=s * .06))
        c.drawOval(skia.Rect(x - s * 1.6, y - s * .28, x + s * 1.6, y + s * .28), skp(col, .35, stroke=s * .04))
        for k in range(14):
            a = math.pi * (.1 + .8 * k / 13); d = s * r_.uniform(.5, 1.1)
            px, py = x + math.cos(a) * d * (1 if k % 2 else -1) * .9, y - math.sin(a) * d * 1.1
            c.drawCircle(px, py, s * r_.uniform(.04, .08), skp(col, .9))
            c.drawLine(x + (px - x) * .4, y + (py - y) * .4, px, py, skp(col, .5, stroke=s * .03))
    sk(p, dr)


def fish(p, x, y, s, ang=-30, L=(-.4, -.5, .75), rd=(1, -.3)):
    """a small silver river fish mid-leap (a plain drawn body, tail, one eye)"""
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def T(u, v): return (x + u * ca - v * sa, y + u * sa + v * ca)
    body = spline([T(-s, 0), T(-s * .3, -s * .32), T(s * .6, -s * .2), T(s, 0), T(s * .6, s * .2), T(-s * .3, s * .3)])
    form(p, body, "#9aa8b8", light=L, shade="#4a5868", core=.12, rim="#e8f0ff", rim_dir=(rd[0], rd[1], 0), rim_px=3, ink=4, ink_col=INK, R=s * .4)
    form(p, poly([T(-s * .9, 0), T(-s * 1.5, -s * .4), T(-s * 1.4, 0), T(-s * 1.5, s * .4)]), "#8a98a8", light=L, shade="#4a5868", core=None, ink=4, ink_col=INK)
    ex, ey = T(s * .6, -s * .05); p.flat(ellipse(ex, ey, s * .09, s * .09), "#101014")
    p.flat(ellipse(ex + s * .03, ey - s * .03, s * .03, s * .03), "#ffffff")
