"""The Artist's drawing kit, part 2: places, light and props.
Places are real drawn spaces (perspective room, stone wall, sky with shaped clouds, hills), never one flat colour (111-130).
Background lines are thinner than character lines and take the colour of what they outline (72, 118).
Light is added last as its own layer over the whole picture (131-140)."""
import math, random
import numpy as np
import skia
from doodle import *

BG = 9.0                                    # background line width: about half the character contour

def dark(hexs, k=.4): return shade_of(hexs, k, (40, 26, 50))
def lite(hexs, k=.25):
    h = hexs.lstrip("#"); return skia.Color(*[int(int(h[i:i + 2], 16) * (1 - k) + 255 * k) for i in (0, 2, 4)])
def box(c, path, fill, line=None, w=BG):
    c.drawPath(path, fillp(C(fill) if isinstance(fill, str) else fill))
    if line is not False: c.drawPath(path, strokep(line if line is not None else (dark(fill) if isinstance(fill, str) else INK), w))
def vgrad(c, r, top, bottom):
    c.drawRect(skia.Rect.MakeLTRB(*r), skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[(0, r[1]), (0, r[3])], colors=[C(top), C(bottom)])))

# ------------------------------------------------------------ outdoors
def sky(c, top="#4f9fe0", bottom="#cfeaf8", horizon=1100): vgrad(c, (0, 0, W, horizon), top, bottom)
def cloud(c, x, y, s=1.0, col="#ffffff", under="#cfe0f2", seed=1):
    """a shaped cloud: flat base, round lumps, a lighter top and a shaded underside, no outline (126)"""
    r = random.Random(seed); p = rect(x - 150 * s, y - 34 * s, x + 150 * s, y, 17 * s)
    for i in range(6): p = union(p, oval(x + (-120 + i * 48 + r.uniform(-10, 10)) * s, y - (34 + r.uniform(0, 44) * math.sin((i + .5) / 6 * math.pi)) * s, (46 + r.uniform(-8, 12)) * s, (40 + r.uniform(-6, 10)) * s))
    c.drawPath(p, fillp(C(under))); c.save(); c.clipPath(p, doAntiAlias=True); c.drawPath(moved(p, -6 * s, -14 * s), fillp(C(col))); c.restore()
def hills(c, y, col, amp=70, seed=1, line=True, step=180):
    r = random.Random(seed); pts = [(-40, y + r.uniform(-amp, amp) * .3)]
    x = -40
    while x < W + 200: x += step * r.uniform(.7, 1.3); pts.append((x, y - r.uniform(0, amp)))
    p = smooth(pts, False, k=.2); p.lineTo(W + 300, H); p.lineTo(-40, H); p.close(); box(c, p, col, None if line else False)
def peaks(c, y, col, snow="#eef4f8", seed=1, hgt=260):
    r = random.Random(seed); x = -80
    while x < W + 100:
        w = r.uniform(260, 420); h = hgt * r.uniform(.6, 1.0); p = poly([(x, y), (x + w * .45, y - h), (x + w * .55, y - h * .93), (x + w, y)]); box(c, p, col)
        c.save(); c.clipPath(p, doAntiAlias=True); c.drawPath(poly([(x + w * .5, y - h - 5), (x + w, y + 10), (x + w * .62, y - h * .3), (x + w * .5, y - h * .55)]), fillp(dark(col, .75)))
        c.drawPath(poly([(x + w * .25, y - h * .62), (x + w * .45, y - h - 10), (x + w * .8, y - h * .6), (x + w * .62, y - h * .7), (x + w * .5, y - h * .56), (x + w * .4, y - h * .72)]), fillp(C(snow))); c.restore(); x += w * r.uniform(.5, .8)
def pine(c, x, y, s=1.0, col="#2f6b4f"):
    box(c, rect(x - 9 * s, y - 40 * s, x + 9 * s, y), "#6b4a3a")
    for i in range(3): yy = y - 30 * s - i * 52 * s; w = (74 - i * 16) * s; t = poly([(x - w, yy), (x, yy - 96 * s), (x + w, yy)]); box(c, t, col); c.save(); c.clipPath(t, doAntiAlias=True); c.drawPath(poly([(x, yy - 96 * s), (x + w, yy), (x + w * .1, yy)]), fillp(dark(col, .78))); c.restore()
def tuft(c, x, y, s=1.0, col="#3f8a54"):
    for dx, h in ((-12, 22), (0, 34), (12, 24)): spike(c, x + dx * s * .6, y, x + dx * s, y - h * s, 9 * s, C(col))
def grass_marks(c, y0, y1, col="#a8d98a", n=40, seed=2):
    """small light three-stroke marks scattered over grass, bigger toward the viewer (124)"""
    r = random.Random(seed)
    for i in range(n):
        y = y0 + (y1 - y0) * r.random() ** .8; x = r.uniform(0, W); k = .5 + 1.3 * (y - y0) / max(1, y1 - y0)
        for j in range(3): c.drawPath(oval(x + j * 17 * k, y - (5 if j == 1 else 0) * k, 6 * k, 3.6 * k, -20), fillp(C(col, 190)))
def ground(c, y, col="#7fbf6a", far=None):
    vgrad(c, (0, y, W, H), far or col, col); c.drawLine(0, y, W, y, strokep(dark(col), BG))
def hand_line(c, x0, y0, x1, y1, col, w=BG, seed=None, wob=1.0):
    """a background line drawn by hand: a little bowed, thick in the middle, thin at the ends, never ruler-straight and never one width (71, 76)"""
    L = math.hypot(x1 - x0, y1 - y0) or 1; r = random.Random(seed if seed is not None else int(x0 * 7 + y0 * 13 + x1 * 3 + y1)); n = max(2, int(L / 150) + 1)
    nx, ny = -(y1 - y0) / L, (x1 - x0) / L; a = min(4.5, 1.0 + L / 240) * wob
    pts = [(x0 + (x1 - x0) * i / n + (nx * r.uniform(-a, a) if 0 < i < n else 0), y0 + (y1 - y0) * i / n + (ny * r.uniform(-a, a) if 0 < i < n else 0)) for i in range(n + 1)]
    ink_line(c, pts, w * r.uniform(.85, 1.35), col)
def stone_wall(c, x0, y0, x1, y1, col="#b9b2a6", bw=120, bh=58, seed=3, battlements=False, top_line=True):
    """a wall built block by block: courses of uneven height, blocks of uneven length, a few lighter and darker, joints drawn by hand with gaps,
    a crack here and there, darker toward the bottom (115, 120). Lines in a darker shade of the stone."""
    r = random.Random(seed); c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, y0, x1, y1)); c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), fillp(C(col))); ln = dark(col, .5); row = 0; y = y0
    while y < y1:
        h = bh * r.uniform(.84, 1.18); x = x0 - (bw / 2 if row % 2 else 0) - r.uniform(0, 30)
        while x < x1:
            w = bw * r.uniform(.66, 1.4); k = r.random()
            if k < .36: c.drawPath(rect(x + 3, y + 3, x + w - 3, y + h - 3, 10), fillp(dark(col, .86) if k < .13 else (lite(col, .14) if k < .25 else dark(col, .94))))
            if r.random() < .84: hand_line(c, x + r.uniform(0, 12), y + h, x + w - r.uniform(0, 12), y + h + r.uniform(-2.5, 2.5), ln, BG * r.uniform(.55, 1.2), r.randrange(10 ** 6))
            if r.random() < .88: hand_line(c, x + w, y + r.uniform(2, 9), x + w + r.uniform(-4, 4), y + h - r.uniform(2, 9), ln, BG * r.uniform(.55, 1.1), r.randrange(10 ** 6))
            if r.random() < .06: cx_, cy_ = x + w * r.uniform(.2, .8), y + r.uniform(0, h * .3); ink_line(c, [(cx_, cy_), (cx_ + 9, cy_ + h * .3), (cx_ - 5, cy_ + h * .55), (cx_ + 6, cy_ + h * .8)], BG * .55, ln)
            if r.random() < .1: c.drawPath(oval(x + w * r.uniform(.2, .8), y + h * r.uniform(.3, .7), 7, 4, 20), fillp(dark(col, .8)))
            x += w
        y += h; row += 1
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[(0, y0), (0, y1)], colors=[skia.Color(26, 14, 40, 0), skia.Color(26, 14, 40, 64)])))
    c.restore()
    if battlements:
        x = x0
        while x < x1: box(c, rect(x, y0 - 70, x + 86, y0 + 2), col, dark(col, .55)); x += 150
    if top_line: hand_line(c, x0, y0, x1, y0, dark(col, .5), BG * 1.4)
def column(c, x, y0, y1, w=120, col="#e6dccb", flutes=4, capital=True, base=True, seed=1):
    """a Greek column: the shaft narrows a little toward the top, flutes are tapered hand lines, a scroll capital, a ringed base,
    one crisp shadow band on the side away from the light"""
    q = 1 if LIGHT[0][0] <= 0 else -1; tw, bw_ = w * .84, w; ya, yb = y0 + (54 if capital else 0), y1 - (44 if base else 0); ln = dark(col, .42)
    shaft = poly([(x - tw / 2, ya), (x + tw / 2, ya), (x + bw_ / 2, yb), (x - bw_ / 2, yb)]); c.drawPath(shaft, fillp(C(col))); c.save(); c.clipPath(shaft, doAntiAlias=True)
    c.drawPath(poly([(x + q * tw * .16, ya), (x + q * w, ya), (x + q * w, yb), (x + q * bw_ * .2, yb)]), fillp(dark(col, .8))); c.drawPath(poly([(x - q * tw * .4, ya), (x - q * tw * .3, ya), (x - q * bw_ * .3, yb), (x - q * bw_ * .4, yb)]), fillp(lite(col, .3)))
    for i in range(flutes): t = (i + .5) / flutes - .5; hand_line(c, x + tw * t, ya + 14 + 10 * (i % 2), x + bw_ * t, yb - 12 - 14 * ((i + 1) % 2), dark(col, .62), BG * .75, seed * 31 + i)
    c.restore(); hand_line(c, x - tw / 2, ya, x - bw_ / 2, yb, ln, BG * 1.35, seed * 7 + 1); hand_line(c, x + tw / 2, ya, x + bw_ / 2, yb, ln, BG * 1.35, seed * 7 + 2)
    if capital:                                                           # Ionic: an egg cushion under one sagging scroll band that rolls into a big volute at each end, a thin slab on top
        vr = tw * .36; vy = ya - vr * .5; vx_ = tw * .66; lw = max(3.5, BG * tw / 90)
        box(c, oval(x, ya + 2, tw * .52, max(9, tw * .16)), dark(col, .9), ln, lw)
        for i in (-1, 0, 1): c.drawPath(oval(x + i * tw * .26, ya + 2, tw * .07, tw * .09), strokep(ln, lw * .6))
        band = smooth([(x - vx_, vy - vr), (x - vx_ * .4, vy - vr + 2), (x, vy - vr + vr * .22), (x + vx_ * .4, vy - vr + 2), (x + vx_, vy - vr), (x + vx_, vy + vr * .1), (x, vy + vr * .34), (x - vx_, vy + vr * .1)], k=.16); box(c, band, lite(col, .08), ln, lw)
        for s_ in (-1, 1):
            vx = x + s_ * vx_; box(c, oval(vx, vy, vr, vr), lite(col, .08), ln, lw); c.save(); c.clipPath(oval(vx, vy, vr, vr), doAntiAlias=True); c.drawPath(oval(vx + (1 if LIGHT[0][0] <= 0 else -1) * vr * .5, vy + vr * .4, vr, vr), fillp(dark(col, .82))); c.restore()
            sp = skia.Path(); n_ = 26
            for k in range(n_ + 1): a = -math.pi / 2 + k / n_ * math.pi * 3.2; rr = vr * (.78 - .62 * k / n_); (sp.moveTo if k == 0 else sp.lineTo)(vx - s_ * rr * math.cos(a) * -1, vy + rr * math.sin(a))
            c.drawPath(sp, strokep(ln, lw * .7)); c.drawCircle(vx, vy, max(2.5, vr * .13), fillp(ln)); c.drawPath(oval(vx, vy, vr, vr), strokep(ln, lw))
        box(c, rect(x - vx_ - vr * .5, vy - vr - max(10, tw * .2), x + vx_ + vr * .5, vy - vr + 1, 4), col, ln, lw)
    if base:
        for (yy, hw, hh) in ((yb, bw_ * .58, 17), (yb + 17, bw_ * .66, 15), (yb + 30, bw_ * .76, 16)): box(c, rect(x - hw, yy, x + hw, yy + hh, 7), lite(col, .06) if hh != 15 else dark(col, .9), ln, BG * 1.1)
def meander(c, x0, x1, y, h=36, col="#e9c65a", w=6):
    """a Greek key band drawn as one hand-wide line"""
    u = h * 1.5; x = x0; p = skia.Path()
    while x < x1:
        for i, (px, py) in enumerate(((0, h), (0, 0), (u * .78, 0), (u * .78, h * .72), (u * .36, h * .72), (u * .36, h * .36))): (p.moveTo if i == 0 else p.lineTo)(x + px, y + py)
        x += u
    c.drawPath(p, strokep(C(col), w)); c.drawLine(x0, y + h, x1, y + h, strokep(C(col), w)); c.drawLine(x0, y - h * .3, x1, y - h * .3, strokep(C(col), w * .7))
def tree(c, x, y, s=1.0, col="#2f6b4f", trunk="#5a4034", seed=1, line=True):
    """a wild broad-leaf tree: a bent trunk with two boughs, a canopy of uneven lumps with one shadow shape under it (121)"""
    r = random.Random(seed); lean = r.uniform(-34, 34) * s; tx, ty = x + lean, y - 300 * s
    tr = union(tube([(x - 4 * s, y), (x + lean * .2, y - 150 * s), (tx, ty)], 44 * s), tube([(x + lean * .4, y - 190 * s), (tx - 90 * s, ty - 30 * s)], 22 * s), tube([(x + lean * .5, y - 220 * s), (tx + 96 * s, ty - 50 * s)], 20 * s), poly([(x - 40 * s, y), (x, y - 50 * s), (x + 42 * s, y)]))
    box(c, tr, trunk, dark(trunk, .45), BG * 1.1); c.save(); c.clipPath(tr, doAntiAlias=True); c.drawPath(moved(tr, 16 * s, 0), fillp(dark(trunk, .72))); c.restore(); box(c, tr, skia.Color(0, 0, 0, 0), dark(trunk, .45), BG * 1.1)
    cn = oval(tx, ty - 90 * s, 150 * s, 110 * s)
    for i in range(8): a = i / 8 * 6.283 + r.uniform(-.3, .3); cn = union(cn, oval(tx + 150 * s * math.cos(a), ty - 90 * s + 100 * s * math.sin(a), r.uniform(60, 92) * s, r.uniform(54, 80) * s))
    c.drawPath(cn, fillp(C(col))); c.save(); c.clipPath(cn, doAntiAlias=True); c.drawPath(minus(cn, moved(cn, -26 * s, -44 * s)), fillp(dark(col, .68)))
    for i in range(7): lx, ly = tx + r.uniform(-150, 110) * s, ty - 90 * s + r.uniform(-110, 40) * s; ink_line(c, [(lx - 20 * s, ly + 6 * s), (lx, ly - 7 * s), (lx + 20 * s, ly + 6 * s)], 7 * s, lite(col, .2))
    c.restore()
    if line: c.drawPath(cn, strokep(dark(col, .4), BG))
def rock(c, x, y, s=1.0, col="#8d8894", seed=1):
    r = random.Random(seed); pts = [(x - 120 * s, y), (x - 104 * s, y - 60 * s * r.uniform(.8, 1.2)), (x - 40 * s, y - 112 * s * r.uniform(.8, 1.2)), (x + 36 * s, y - 100 * s * r.uniform(.8, 1.2)), (x + 106 * s, y - 50 * s), (x + 124 * s, y)]
    p = poly(pts); box(c, p, col, dark(col, .42), BG * 1.1); c.save(); c.clipPath(p, doAntiAlias=True); c.drawPath(poly([pts[2], pts[3], pts[4], pts[5], (x + 10 * s, y), (x + 20 * s, y - 50 * s)]), fillp(dark(col, .72))); c.restore()
    ink_line(c, [pts[2], (x + 20 * s, y - 50 * s), (x + 10 * s, y - 8 * s)], BG * .7, dark(col, .5)); c.drawPath(p, strokep(dark(col, .42), BG * 1.1))
def moon(c, x, y, r=70, col="#f6f1cf", phase=.0):
    glow(c, x, y, r * 4.2, "#cfd8ff", 70); c.drawCircle(x, y, r, fillp(C(col)))
    for (dx, dy, rr) in ((-.3, -.2, .2), (.25, .3, .14), (.1, -.4, .1)): c.drawCircle(x + dx * r, y + dy * r, rr * r, fillp(dark(col, .9)))
    if phase: c.drawPath(minus(oval(x, y, r + 1, r + 1), oval(x - phase * r, y - phase * r * .3, r, r)), fillp(C("#1c2550", 215)))
def stars(c, y1=900, n=60, seed=3, col="#ffffff"):
    r = random.Random(seed)
    for i in range(n):
        x, y, k = r.uniform(0, W), r.uniform(0, y1), r.random()
        if k < .12: c.drawPath(poly([(x, y - 11), (x + 3, y - 3), (x + 11, y), (x + 3, y + 3), (x, y + 11), (x - 3, y + 3), (x - 11, y), (x - 3, y - 3)]), fillp(C(col, 230)))
        else: c.drawCircle(x, y, 1.6 + k * 2.6, fillp(C(col, int(90 + 150 * k))))
def campfire(c, x, y, s=1.0):
    for a in (-24, 22): c.save(); c.rotate(a, x, y); box(c, rect(x - 62 * s, y - 13 * s, x + 62 * s, y + 9 * s, 8 * s), "#5a4034", dark("#5a4034", .4)); c.restore()
    f = smooth([(x - 40 * s, y - 6 * s), (x - 30 * s, y - 60 * s), (x - 8 * s, y - 84 * s), (x - 2 * s, y - 140 * s), (x + 20 * s, y - 90 * s), (x + 34 * s, y - 60 * s), (x + 40 * s, y - 8 * s), (x, y + 6 * s)], k=.2)
    c.drawPath(f, fillp(C("#ff8a2e"))); c.drawPath(smooth([(x - 20 * s, y - 4 * s), (x - 10 * s, y - 44 * s), (x + 2 * s, y - 84 * s), (x + 18 * s, y - 40 * s), (x + 20 * s, y - 6 * s), (x, y + 2 * s)], k=.2), fillp(C("#ffe27a"))); c.drawPath(f, strokep(C("#a8431c"), BG * .8))
def house(c, x, y, w=260, h=200, wall="#e9dcc0", roof="#b0503c", door="#6b4a3a"):
    box(c, rect(x, y - h, x + w, y), wall); rf = poly([(x - 26, y - h), (x + w / 2, y - h - 130), (x + w + 26, y - h)]); box(c, rf, roof)
    c.save(); c.clipPath(rf, doAntiAlias=True); c.drawPath(poly([(x + w / 2, y - h - 130), (x + w + 26, y - h), (x + w * .62, y - h)]), fillp(dark(roof, .78))); c.restore()
    box(c, rect(x + w * .38, y - h * .55, x + w * .62, y, 0), door); box(c, rect(x + w * .1, y - h * .7, x + w * .28, y - h * .42), "#35405e")
    c.drawRect(skia.Rect.MakeLTRB(x + w * .78, y - h, x + w, y), fillp(C("#1a1020", 50)))

# ------------------------------------------------------------ indoors: a room in one-point perspective
def room(c, vp=(540, 900), back=(190, 420, 890, 1180), wall="#8e2f3a", side=None, floor="#b98a5a", ceiling="#3e2c34", pattern="ogee", pat_col=None,
         wainscot="#5a3a34", floor_kind="planks", floor2=None, seed=1):
    """back = the far wall's rectangle on screen. Everything else runs from its corners away from the vanishing point (112-116)."""
    vx, vy = vp; l, t, r, b = back; side = side or wall
    ray = lambda px, py, Y: vx + (px - vx) * (Y - vy) / (py - vy)
    c.drawRect(skia.Rect.MakeWH(W, H), fillp(dark(side, .8)))
    lw = poly([(l, t), (l, b), (ray(l, b, H), H), (-400, H), (-400, -200), (ray(l, t, -200), -200)]); rw = poly([(r, t), (r, b), (ray(r, b, H), H), (W + 400, H), (W + 400, -200), (ray(r, t, -200), -200)])
    for p, k in ((lw, .86), (rw, .7)): c.drawPath(p, fillp(dark(side, k)))
    # ceiling and floor
    c.drawPath(poly([(l, t), (r, t), (ray(r, t, -200), -200), (ray(l, t, -200), -200)]), fillp(C(ceiling)))
    fl = poly([(l, b), (r, b), (ray(r, b, H), H), (ray(l, b, H), H)]); flo = poly([(-2000, b), (W + 2000, b), (W + 2000, H), (-2000, H)])
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, b, W, H)); c.drawPath(flo, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear(points=[(0, b), (0, H)], colors=[dark(floor, .72), C(floor)]))); ln = dark(floor, .55)
    rows = [b + (H - b) * ((1.55 ** i - 1) / (1.55 ** 7 - 1)) for i in range(8)]
    if floor_kind == "tiles":
        xs = [l + (r - l) * i / 6 for i in range(-14, 21)]
        for j in range(len(rows) - 1):
            for i in range(len(xs) - 1):
                if (i + j) % 2 == 0: c.drawPath(poly([(ray(xs[i], b, rows[j]), rows[j]), (ray(xs[i + 1], b, rows[j]), rows[j]), (ray(xs[i + 1], b, rows[j + 1]), rows[j + 1]), (ray(xs[i], b, rows[j + 1]), rows[j + 1])]), fillp(C(floor2) if floor2 else dark(floor, .8)))
        for x in xs: hand_line(c, x, b, ray(x, b, H), H, ln, BG * .85)
        for y in rows: hand_line(c, 0, y, W, y, ln, BG * .85)
    else:
        rnd = random.Random(seed); xs = [l + (r - l) * i / 6 for i in range(-12, 19)]
        for x in xs: hand_line(c, x, b, ray(x, b, H), H, ln, BG * .9)
        for i, x in enumerate(xs[:-1]):
            for j in range(len(rows) - 1):
                if rnd.random() < .45: y = rows[j] + (rows[j + 1] - rows[j]) * rnd.random(); hand_line(c, ray(x, b, y), y, ray(xs[i + 1], b, y), y, ln, BG * .8)
    c.restore()
    # the far wall: colour, pattern, wainscot
    c.save(); c.clipRect(skia.Rect.MakeLTRB(l, t, r, b)); c.drawRect(skia.Rect.MakeLTRB(l, t, r, b), fillp(C(wall))); pc = C(pat_col) if pat_col else lite(wall, .22)
    if pattern == "ogee":
        cw = 86
        for i in range(int((r - l) / cw) + 3):
            x = l - cw + i * cw
            for flip in (0, 1):
                pa = skia.Path(); pa.moveTo(x + (cw if flip else 0), t); y = t; k = flip
                while y < b: nx = x + (cw if k % 2 == 0 else 0); ox = x + (0 if k % 2 == 0 else cw); pa.cubicTo(ox, y + 44, nx, y + 76, nx, y + 120); y += 120; k += 1
                c.drawPath(pa, strokep(pc, 4))
    elif pattern == "dots":                                               # our own wall: rows of small diamonds, offset every other row
        row = 0; y = t + 40
        while y < b:
            x = l + (43 if row % 2 else 0)
            while x < r + 60: c.drawPath(poly([(x, y - 15), (x + 11, y), (x, y + 15), (x - 11, y)]), fillp(pc)); x += 86
            y += 74; row += 1
    elif pattern == "stripes":
        x = l
        while x < r: c.drawRect(skia.Rect.MakeLTRB(x, t, x + 34, b), fillp(pc)); x += 86
    elif pattern == "stone": c.restore(); stone_wall(c, l, t, r, b, wall, 110, 56, seed, top_line=False); c.save(); c.clipRect(skia.Rect.MakeLTRB(l, t, r, b))
    if wainscot:
        wy = b - (b - t) * .3; c.drawRect(skia.Rect.MakeLTRB(l, wy, r, b), fillp(C(wainscot))); c.drawRect(skia.Rect.MakeLTRB(l, wy - 16, r, wy + 6), fillp(lite(wainscot, .18))); n = 5; pw = (r - l) / n
        for i in range(n): c.drawRect(skia.Rect.MakeLTRB(l + i * pw + 18, wy + 26, l + (i + 1) * pw - 18, b - 22), strokep(dark(wainscot, .6), BG * .8))
        c.drawLine(l, wy - 16, r, wy - 16, strokep(dark(wainscot, .5), BG * .8)); c.drawLine(l, wy + 6, r, wy + 6, strokep(dark(wainscot, .5), BG * .8))
    c.drawRect(skia.Rect.MakeLTRB(l, t, r, t + 140), skia.Paint(Shader=skia.GradientShader.MakeLinear(points=[(0, t), (0, t + 140)], colors=[C("#000000", 90), C("#000000", 0)])))
    c.restore()
    if wainscot:                                                          # the wainscot carries on along the side walls
        wy = b - (b - t) * .3
        for (cx, sgn, X) in ((l, -1, -400), (r, 1, W + 400)):
            Yb = vy + (b - vy) * (X - vx) / (cx - vx); Yw = vy + (wy - vy) * (X - vx) / (cx - vx); q = poly([(cx, wy), (cx, b), (X, Yb), (X, Yw)]); c.drawPath(q, fillp(dark(wainscot, .82 if sgn < 0 else .68))); c.drawLine(cx, wy, X, Yw, strokep(dark(wainscot, .45), BG))
    edge = dark(wall, .42)
    for (px, py) in ((l, t), (r, t)): hand_line(c, px, py, ray(px, py, -200), -200, edge, BG * 1.3)
    for (px, py) in ((l, b), (r, b)): hand_line(c, px, py, ray(px, py, H), H, edge, BG * 1.6)
    for (a_, b_) in (((l, t), (r, t)), ((r, t), (r, b)), ((r, b), (l, b)), ((l, b), (l, t))): hand_line(c, *a_, *b_, edge, BG * 1.5)
    return dict(ray=ray, rows=rows, back=back, vp=vp)

def window(c, x, y, w, h, arch=True, frame="#5a3a34", top="#6fb6ea", bottom="#d9f0fb", bars=True, night=False):
    p = union(rect(x, y + (w / 2 if arch else 0), x + w, y + h), oval(x + w / 2, y + w / 2, w / 2, w / 2)) if arch else rect(x, y, x + w, y + h)
    c.drawPath(p, strokep(dark(frame, .5), 40)); c.drawPath(p, strokep(C(frame), 28))
    c.save(); c.clipPath(p, doAntiAlias=True); vgrad(c, (x, y, x + w, y + h), "#1c2550" if night else top, "#41508c" if night else bottom)
    if night: c.drawCircle(x + w * .66, y + h * .3, w * .16, fillp(C("#f6f1cf")))
    else: cloud(c, x + w * .55, y + h * .42, w / 420, seed=4)
    c.restore(); c.drawPath(p, strokep(dark(frame, .5), BG))
    if bars: c.drawLine(x + w / 2, y, x + w / 2, y + h, strokep(dark(frame, .6), 10)); c.drawLine(x, y + h * .55, x + w, y + h * .55, strokep(dark(frame, .6), 10))
def pillar(c, x, y0, y1, w=110, col="#cfc6b8"):
    box(c, rect(x - w / 2, y0, x + w / 2, y1), col); c.drawRect(skia.Rect.MakeLTRB(x + w * .12, y0, x + w / 2, y1), fillp(dark(col, .8)))
    for dx in (-.25, 0): c.drawLine(x + w * dx, y0 + 40, x + w * dx, y1 - 40, strokep(dark(col, .68), BG * .8))
    for yy, hh in ((y0, 44), (y1 - 44, 44)): box(c, rect(x - w * .68, yy, x + w * .68, yy + hh, 6), lite(col, .1), dark(col, .5))
def banner(c, x, y, w=150, h=380, col="#b8323c", trim="#e9c65a", sign=None):
    p = poly([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x, y + h - 60), (x - w / 2, y + h)]); box(c, p, col); c.save(); c.clipPath(p, doAntiAlias=True)
    c.drawRect(skia.Rect.MakeLTRB(x + w * .22, y, x + w, y + h), fillp(dark(col, .8))); c.drawRect(skia.Rect.MakeLTRB(x - w, y, x + w, y + 26), fillp(C(trim))); c.restore(); c.drawPath(p, strokep(dark(col, .5), BG))
    if sign: sign(c, x, y + h * .42)
    c.drawLine(x - w / 2 - 20, y, x + w / 2 + 20, y, strokep(dark("#6b4a3a", .7), 14))
def torch(c, x, y, s=1.0):
    box(c, poly([(x - 12 * s, y), (x + 12 * s, y), (x + 7 * s, y + 90 * s), (x - 7 * s, y + 90 * s)]), "#6b4a3a"); f = smooth([(x - 26 * s, y - 6 * s), (x - 16 * s, y - 60 * s), (x + 2 * s, y - 110 * s), (x + 14 * s, y - 56 * s), (x + 26 * s, y - 8 * s), (x, y + 8 * s)])
    c.drawPath(f, fillp(C("#ff9a2e"))); c.drawPath(smooth([(x - 12 * s, y - 4 * s), (x - 4 * s, y - 40 * s), (x + 4 * s, y - 66 * s), (x + 12 * s, y - 6 * s), (x, y + 4 * s)]), fillp(C("#ffe27a"))); c.drawPath(f, strokep(C("#a8431c"), BG * .8))
def table(c, x0, x1, y, depth=120, col="#8c5c40", cloth=None, drop=260):
    """a table seen a little from above: top as a trapezium, front edge, cloth or legs (160)"""
    top = poly([(x0 + depth * .35, y - depth), (x1 - depth * .35, y - depth), (x1, y), (x0, y)]); fc = cloth or col
    if cloth: fr = smooth([(x0, y), (x1, y), (x1 - 8, y + drop), (x1 - (x1 - x0) * .25, y + drop - 26), ((x0 + x1) / 2, y + drop), (x0 + (x1 - x0) * .25, y + drop - 26), (x0 + 8, y + drop)], k=.1)
    else: fr = rect(x0, y, x1, y + 46)
    if not cloth:
        for lx in (x0 + 30, x1 - 70): box(c, rect(lx, y + 40, lx + 40, y + drop), dark(col, .8), dark(col, .45))
    box(c, fr, C(fc) if False else dark(fc, .84), dark(fc, .45)); box(c, top, fc, dark(fc, .45))
    if cloth:
        for k in (.2, .5, .8): xx = x0 + (x1 - x0) * k; spike(c, xx, y + drop - 20, xx + 6, y + 40, 8, dark(fc, .6))
def throne(c, x, y, s=1.0, col="#e9c65a", cushion="#b8323c"):
    b = union(rect(x - 150 * s, y - 520 * s, x + 150 * s, y, 24 * s), oval(x, y - 520 * s, 150 * s, 90 * s)); box(c, b, col, dark(col, .45), BG * 1.6)
    c.save(); c.clipPath(b, doAntiAlias=True); c.drawRect(skia.Rect.MakeLTRB(x + 70 * s, y - 700 * s, x + 200 * s, y), fillp(dark(col, .8))); c.restore()
    inner = union(rect(x - 106 * s, y - 500 * s, x + 106 * s, y - 60 * s, 16 * s), oval(x, y - 500 * s, 106 * s, 60 * s)); box(c, inner, cushion, dark(cushion, .5))
    for sx in (-1, 1): box(c, oval(x + sx * 150 * s, y - 560 * s, 30 * s, 30 * s), col, dark(col, .45), BG * 1.4); box(c, rect(x + sx * 150 * s - 34 * s, y - 250 * s, x + sx * 150 * s + 34 * s, y, 12 * s), col, dark(col, .45), BG * 1.4)

# ------------------------------------------------------------ props (held or set down; outlined like the characters when they are in the acting layer) (157-166)
def goblet(c, x, y, s=1.0, col="#e9c65a", wine="#7a1f33"):
    g = Group(out=7 * s, inn=4 * s); cup = smooth([(x - 34 * s, y - 92 * s), (x + 34 * s, y - 92 * s), (x + 28 * s, y - 46 * s), (x, y - 30 * s), (x - 28 * s, y - 46 * s)], k=.12)
    g.part(rect(x - 6 * s, y - 34 * s, x + 6 * s, y - 4 * s), C(col), dark(col, .7), amount=4); g.part(oval(x, y, 26 * s, 9 * s), C(col), dark(col, .7), amount=4)
    g.part(cup, C(col), dark(col, .72), amount=12 * s, after=lambda c: c.drawPath(oval(x, y - 90 * s, 31 * s, 8 * s), fillp(C(wine)))); g.draw(c)
def bottle(c, x, y, s=1.0, col="#6fbf7a", label=True):
    g = Group(out=7 * s, inn=4 * s); p = union(rect(x - 28 * s, y - 84 * s, x + 28 * s, y, 12 * s), rect(x - 11 * s, y - 126 * s, x + 11 * s, y - 70 * s, 4 * s))
    def det(c):
        c.drawRect(skia.Rect.MakeLTRB(x - 30 * s, y - 60 * s, x + 30 * s, y - 16 * s), fillp(C("#f4efe4")))
        c.drawCircle(x, y - 42 * s, 10 * s, fillp(INK)); c.drawRect(skia.Rect.MakeLTRB(x - 6 * s, y - 36 * s, x + 6 * s, y - 26 * s), fillp(INK)); c.drawLine(x - 16 * s, y - 20 * s, x + 16 * s, y - 20 * s, strokep(INK, 3 * s))
        c.drawRect(skia.Rect.MakeLTRB(x - 20 * s, y - 80 * s, x - 12 * s, y - 64 * s), fillp(C("#ffffff", 150)))
    g.part(p, C(col), dark(col, .7), amount=10 * s, after=det if label else None); g.part(rect(x - 13 * s, y - 140 * s, x + 13 * s, y - 122 * s, 3 * s), C("#8c5c40"), None); g.draw(c)
def sword(c, x, y, ang=0, s=1.0, blade="#d5dbe3"):
    """drawn with the grip at (x, y) pointing up; rotate with ang"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); g = Group(out=7, inn=4)
    g.part(poly([(-15, -36), (-13, -300), (0, -338), (13, -300), (15, -36)]), C(blade), dark(blade, .78), amount=10, after=lambda c: c.drawLine(0, -40, 0, -310, strokep(dark(blade, .7), 3)))
    g.part(rect(-13, -40, 13, 46, 6), C("#6b4a3a"), None); g.part(rect(-58, -48, 58, -26, 9), C("#e9c65a"), dark("#e9c65a", .7), amount=5); g.part(oval(0, 52, 15, 15), C("#e9c65a"), None); g.draw(c); c.restore()
def spear(c, x, y, length=640, ang=0, s=1.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); g = Group(out=7, inn=4); g.part(rect(-9, -length * .62, 9, length * .38, 4), C("#8c5c40"), dark("#8c5c40", .7), amount=5)
    g.part(poly([(-26, -length * .62), (0, -length * .62 - 96), (26, -length * .62), (0, -length * .62 + 22)]), C("#d5dbe3"), dark("#d5dbe3", .75), amount=8); g.draw(c); c.restore()
def plate_bird(c, x, y, s=1.0):
    box(c, oval(x, y, 150 * s, 30 * s), "#f4efe4", dark("#b9b2a6", .6), BG * 1.2); box(c, oval(x, y - 3 * s, 112 * s, 20 * s), "#e3ddd0", False)
    g = Group(out=7 * s, inn=4 * s); body = smooth([(x - 96 * s, y - 16 * s), (x - 70 * s, y - 86 * s), (x + 10 * s, y - 106 * s), (x + 84 * s, y - 70 * s), (x + 96 * s, y - 18 * s), (x, y + 2 * s)])
    g.part(body, C("#b9743c"), dark("#b9743c", .7), amount=14 * s, hi=C("#e9b06a", 160)); g.part(smooth([(x + 40 * s, y - 40 * s), (x + 100 * s, y - 72 * s), (x + 128 * s, y - 52 * s), (x + 88 * s, y - 14 * s)]), C("#c98448"), dark("#b9743c", .7), amount=8 * s)
    g.part(oval(x + 132 * s, y - 62 * s, 13 * s, 11 * s), C("#f4efe4"), None); g.draw(c)
def scroll(c, x, y, w=220, h=280, lines=6, seal=True):
    g = Group(out=7, inn=4); g.part(rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2), C("#f1e3c0"), C("#cdb890"), amount=12, after=lambda c: [c.drawLine(x - w * .34, y - h * .3 + i * h * .6 / lines, x + w * (.34 - (.2 if i == lines - 1 else 0)), y - h * .3 + i * h * .6 / lines, strokep(C("#8a7a66"), 5)) for i in range(lines)])
    for yy in (y - h / 2, y + h / 2): g.part(rect(x - w / 2 - 16, yy - 15, x + w / 2 + 16, yy + 15, 15), C("#e3cf9f"), C("#b99f6c"), amount=6)
    g.draw(c)
    if seal: c.drawCircle(x + w * .24, y + h * .3, 24, fillp(C("#b8323c"))); c.drawCircle(x + w * .24, y + h * .3, 24, strokep(INK, 4))
def coin(c, x, y, r=26):
    c.drawCircle(x, y, r, strokep(INK, 14)); c.drawCircle(x, y, r, fillp(C("#f2cf6b"))); c.drawCircle(x, y, r * .62, strokep(C("#b9862f"), 4)); c.drawCircle(x, y, r, strokep(INK, 4))

# ------------------------------------------------------------ the light layer and finish (131-140, 193-200)
def wash(c, col, a=70, mode=skia.BlendMode.kMultiply): c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=C(col, a), BlendMode=mode))
def glow(c, x, y, r, col="#ffd9a0", a=150, mode=skia.BlendMode.kScreen):
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, BlendMode=mode, Shader=skia.GradientShader.MakeRadial(center=(x, y), radius=r, colors=[C(col, a), C(col, 0)])))
def beam(c, pts, col="#fff3c8", a=70, blur=18):
    p = skia.Paint(AntiAlias=True, Color=C(col, a), BlendMode=skia.BlendMode.kScreen); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur)); c.drawPath(poly(pts), p)
def vignette(c, a=120, col="#140a1c"):
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial(center=(W / 2, H * .46), radius=H * .72, colors=[C(col, 0), C(col, 0), C(col, a)], positions=[0, .55, 1])))
_GRAIN = {}
def grain(c, a=7, seed=7):
    """a little paper tooth over the finished frame, so flat fills do not look like plain vector fills (196)"""
    if seed not in _GRAIN:
        rng = np.random.default_rng(seed); n = rng.integers(96, 160, (H // 2, W // 2), dtype=np.uint8); arr = np.dstack([n, n, n, np.full_like(n, 255)]); _GRAIN[seed] = skia.Image.fromarray(np.ascontiguousarray(arr))
    p = skia.Paint(BlendMode=skia.BlendMode.kOverlay, Alphaf=a / 100); c.drawImageRect(_GRAIN[seed], skia.Rect.MakeWH(W, H), skia.SamplingOptions(skia.FilterMode.kLinear), p)
def soft_layer(c, draw, sigma=9, dim=0):
    """draw a background on its own surface and lay it in out of focus: used behind close-ups (139)"""
    s = skia.Surface(W, H); k = s.getCanvas(); draw(k); img = s.makeImageSnapshot(); c.drawImage(img, 0, 0, skia.SamplingOptions(), skia.Paint(ImageFilter=skia.ImageFilters.Blur(sigma, sigma)))
    c.drawImage(img, 0, 0, skia.SamplingOptions(), skia.Paint(ImageFilter=skia.ImageFilters.Blur(sigma, sigma), Alphaf=.999))
    if dim: c.drawRect(skia.Rect.MakeWH(W, H), fillp(C("#140a1c", dim)))
def cast_shadow(c, x, y, rx=150, ry=24, a=95): c.drawPath(oval(x, y, rx, ry), fillp(C("#1a1020", a), 7))

# ------------------------------------------------------------ maps (167-178)
def project(lon, lat, lon0, lat0, k, ox, oy): return ox + (lon - lon0) * math.cos(math.radians(lat0)) * k, oy - (lat - lat0) * k
def land(pts, lon0, lat0, k, ox, oy): return smooth([project(a, b, lon0, lat0, k, ox, oy) for a, b in pts], k=.12)
def sea(c, col="#5aa9d6", deep="#3f86bd"):
    vgrad(c, (0, 0, W, H), col, deep)
    r = random.Random(5)
    for i in range(26): x, y = r.uniform(0, W), r.uniform(0, H); ink_line(c, [(x - 26, y), (x - 9, y - 7), (x + 9, y + 5), (x + 26, y - 2)], 5, lite(col, .3))
def country(c, path, col, clip=None, line=INK, w=7):
    p = inter(path, clip) if clip is not None else path; c.drawPath(p, strokep(C("#bfe6f5", 120), 34)); c.drawPath(moved(p, 8, 12), fillp(C("#16304a", 110)))
    c.drawPath(p, fillp(C(col))); c.save(); c.clipPath(p, doAntiAlias=True); c.drawPath(minus(p, moved(p, -9, -12)), fillp(dark(col, .8), 2)); c.restore(); c.drawPath(p, strokep(line, w))
