"""pit_v5.py - the pit as the earthen twin of the crab bucket (crab_pulls lookdev frame2_climb / frame3_pull):
big clean planes, one rim arc across the top, 3-4 broad soft-graded strata bands with an ink line at each edge, a handful of features,
warm sunset light washing the upper wall and grading to dusky violet below, a wet mud floor with a gold-reflecting puddle.
Figures are the approved v4b frog2d frogs (hard cel, warm hard rim from above; no blur or haze over them).
-> lookdev/pit_v5_sheet.png : 3 frames 1080x1920 + the crab frame3_pull for comparison."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, skia, cv2
import frog2d as G
from frog2d import fill, stroke, mix, INKP, ell_path

W, H = 1080, 1920
OUT = "/home/user/Blender-project/video/two_frogs/lookdev/pit_v5_sheet.png"
REF = "/home/user/Blender-project/video/crab_pulls/lookdev/frame3_pull.png"
SCR = "/tmp/claude-0/s/731341091777/scratchpad"

def C(h, a=255): return G.C(h, a)
def lin(p0, p1, cols, pos=None):
    return skia.GradientShader.MakeLinear([p0, p1], [C(c) if isinstance(c, str) else c for c in cols], pos)
def rad(c0, r, cols, pos=None):
    return skia.GradientShader.MakeRadial(c0, r, [C(c) if isinstance(c, str) else c for c in cols], pos)
def shp(shader, a=255, mode=None):
    p = skia.Paint(AntiAlias=True, Shader=shader); p.setAlphaf(a / 255)
    if mode is not None: p.setBlendMode(mode)
    return p
def poly(pts, close=True):
    p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]
    if close: p.close()
    return p
def curve(f, x0=-60, x1=W + 60, n=80): return [(x, f(x)) for x in np.linspace(x0, x1, n)]

# ------------------------------------------------------------------ sky (golden hour, outlined clouds)
def sky(c, sun=(620, 330), top=0, bottom=900, clouds=()):
    c.drawRect(skia.Rect.MakeLTRB(0, top, W, bottom), shp(lin((0, top), (0, bottom), ["#a86a8c", "#e08a6c", "#f6b46a", "#ffd88c"], [0, .38, .72, 1])))
    c.drawCircle(*sun, 420, shp(rad(sun, 420, [skia.Color(255, 236, 170, 230), skia.Color(255, 214, 140, 90), skia.Color(255, 200, 120, 0)], [0, .4, 1])))
    c.drawCircle(*sun, 70, fill("#fff4cc")); c.drawCircle(*sun, 70, stroke(INKP, 5))
    for cx, cy, w, seed in clouds:
        rnd = random.Random(seed); p = skia.Path()
        for i in range(5):
            t = i / 4; p.addCircle(cx + w * (t - .5), cy - w * .1 * math.sin(t * math.pi) - rnd.uniform(0, w * .05), w * rnd.uniform(.13, .2))
        p.addRect(skia.Rect.MakeLTRB(cx - w * .5, cy - w * .04, cx + w * .5, cy + w * .08))
        p = skia.Op(p, skia.Path().addRect(skia.Rect.MakeLTRB(cx - w, cy + w * .08, cx + w, cy + w)), skia.PathOp.kDifference_PathOp)
        b = p.getBounds()
        c.drawPath(p, shp(lin((0, b.top()), (0, b.bottom()), ["#f6c09a", "#c88496", "#9a6486"], [0, .45, 1])))
        c.drawPath(p, stroke(INKP, 5))

# ------------------------------------------------------------------ the soil wall: broad bands, soft gradient inside, ink at edges
BANDS = [("#5a3a2a", "#3e2a26"), ("#8a5634", "#5e3c30"), ("#b07a46", "#7a5440"), ("#7a6458", "#4a3c44")]
def wall(c, region, edges, light_y0, light_y1, side_dark=True):
    """region: wall path. edges: list of curve functions y(x) for band boundaries, top to bottom (len = len(BANDS)-1)."""
    c.save(); c.clipPath(region, doAntiAlias=True)
    b = region.getBounds()
    ys = [lambda x: b.top() - 400] + edges + [lambda x: b.bottom() + 400]
    for i, (top, bot) in enumerate(zip(ys[:-1], ys[1:])):
        band = poly(curve(top) + curve(bot)[::-1])
        y0 = min(top(W / 2), b.bottom()); y1 = max(bot(W / 2), y0 + 10)
        c.drawPath(band, shp(lin((0, max(y0, b.top())), (0, min(y1, b.bottom() + 200)), [BANDS[i][0], BANDS[i][1]])))
    # the light: warm gold washes the upper wall, dusky violet pools below (gradients in the set only)
    c.drawRect(b, shp(lin((0, light_y0), (0, light_y1), [skia.Color(255, 190, 110, 150), skia.Color(255, 170, 100, 40), skia.Color(0, 0, 0, 0)], [0, .45, 1]),
                      mode=skia.BlendMode.kScreen))
    c.drawRect(b, shp(lin((0, light_y1 - 200), (0, b.bottom()), [skia.Color(0, 0, 0, 0), skia.Color(60, 50, 110, 150)]), mode=skia.BlendMode.kMultiply))
    if side_dark:
        c.drawRect(b, shp(lin((0, 0), (W, 0), [skia.Color(30, 20, 50, 150), skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 0), skia.Color(30, 20, 50, 150)], [0, .22, .78, 1]),
                          mode=skia.BlendMode.kMultiply))
    for e in edges:
        c.drawPath(poly(curve(e), close=False), stroke(INKP, 4.5))
    c.restore()

def light_shaft(c, region, top_l, top_r, bot_l, bot_r, a=70):
    c.save(); c.clipPath(region, doAntiAlias=True)
    p = poly([top_l, top_r, bot_r, bot_l])
    c.drawPath(p, shp(lin(((top_l[0] + top_r[0]) / 2, top_l[1]), ((bot_l[0] + bot_r[0]) / 2, bot_l[1]),
                          [skia.Color(255, 214, 140, a), skia.Color(255, 200, 120, 0)]), mode=skia.BlendMode.kScreen))
    c.restore()

def stone(c, x, y, r, seed, base="#8c7c70"):
    rnd = random.Random(seed); pts = []
    for i in range(9):
        a = i / 9 * 2 * math.pi; rr = r * rnd.uniform(.82, 1.08); pts.append((x + rr * math.cos(a) * 1.25, y + rr * math.sin(a) * .85))
    p = skia.Path(); p.moveTo(*pts[0])
    for i in range(9):
        q0, q1 = pts[i], pts[(i + 1) % 9]; p.quadTo(q0[0], q0[1], (q0[0] + q1[0]) / 2, (q0[1] + q1[1]) / 2)
    p.close()
    c.drawPath(p, fill(base))
    c.save(); c.clipPath(p, doAntiAlias=True)
    mv = skia.Path(p); mv.offset(-r * .28, -r * .34); d = skia.Op(p, mv, skia.PathOp.kDifference_PathOp)
    if d: c.drawPath(d, fill(mix(base, "#2a2236", .45)))
    c.drawPath(ell_path(x - r * .45, y - r * .35, r * .32, r * .1, -15), fill("#fff0d8", 170))
    c.restore()
    # the soil cups the stone: a dark crescent under it
    c.drawPath(p, stroke(INKP, 4.5))

def root(c, pts, w0, col="#9a6c48"):
    """a strong tapering root strand (ink outside, flat colour, one light edge)"""
    n = len(pts)
    for k, (wk, colk) in enumerate(((1.0, None), (1.0, col))):
        for i in range(n - 1):
            t = i / (n - 1); w = max(2.0, w0 * (1 - t * .85))
            if colk is None: c.drawLine(*pts[i], *pts[i + 1], stroke(INKP, w + 7))
            else: c.drawLine(*pts[i], *pts[i + 1], stroke(colk, w))
    for i in range(n - 1):
        t = i / (n - 1); w = max(1.5, w0 * (1 - t * .85))
        c.drawLine(pts[i][0] - w * .25, pts[i][1], pts[i + 1][0] - w * .25, pts[i + 1][1], stroke(mix(col, "#ffe0b0", .45), max(1.2, w * .25)))

def root_path(x, y, L, seed, sway=60):
    rnd = random.Random(seed); ph = rnd.uniform(0, 6); return [(x + sway * math.sin(ph + t * 3.2) * t, y + L * t) for t in np.linspace(0, 1, 22)]

def drip(c, x, y0, y1):
    c.drawLine(x, y0, x, y1, stroke(skia.Color(30, 24, 40, 110), 14))
    c.drawLine(x - 3, y0 + 10, x - 3, y1 - 6, stroke(skia.Color(255, 226, 170, 150), 3))
    c.drawCircle(x, y1 + 10, 8, fill("#c8b0b8")); c.drawCircle(x, y1 + 10, 8, stroke(INKP, 3))

def lip(c, edge, thick, seed, clumps=24, roots=()):
    """the overhanging lip along an edge curve y=edge(x): a dark soil underside band with an ink edge; grass clumps bending over its top"""
    rnd = random.Random(seed)
    under = curve(lambda x: edge(x) + thick * (1 + .25 * math.sin(x * .021 + seed) + .12 * math.sin(x * .06)))
    band = poly(curve(edge) + under[::-1])
    c.drawPath(band, shp(lin((0, edge(W / 2) - 10), (0, edge(W / 2) + thick * 1.3), ["#4a3224", "#24181c"])))
    c.drawPath(poly(under, close=False), stroke(INKP, 5))
    # the grass mat on top
    top = curve(lambda x: edge(x) - 16 - 6 * math.sin(x * .05 + seed))
    mat = poly(top + curve(edge)[::-1])
    c.drawPath(mat, fill("#4e8a2c")); c.drawPath(poly(top, close=False), stroke(INKP, 4))
    for x, y, L in roots: root(c, root_path(x, edge(x) + thick * .7, L, int(x)), 16)
    return band

def grass_clumps(c, edge, seed, n=22, size=1.0, over=1):
    """big grass clumps along the lip, blades bending OVER the edge (toward the viewer/down)"""
    rnd = random.Random(seed)
    for i in range(n):
        x = (i + rnd.uniform(-.3, .3)) / n * (W + 80) - 40; y = edge(x) - 10
        for k in range(rnd.randint(3, 5)):
            L = rnd.uniform(70, 130) * size; a = math.radians(rnd.uniform(-110, -60)); bend = rnd.uniform(.4, 1.0) * over
            tx = x + math.cos(a) * L * .6 + rnd.uniform(-30, 30); ty = y + math.sin(a) * L * .5 + L * bend * .9
            mx, my = x + math.cos(a) * L * .55, y + math.sin(a) * L * .7
            w = rnd.uniform(9, 15) * size
            bl = skia.Path(); bl.moveTo(x - w / 2, y + 6); bl.quadTo(mx - w * .4, my, tx, ty); bl.quadTo(mx + w * .4, my, x + w / 2, y + 6); bl.close()
            col = rnd.choice(["#6cb03a", "#5a9c30", "#8cc44a", "#4a8628"])
            c.drawPath(bl, fill(col)); c.drawPath(bl, stroke(INKP, 3.2))

# ------------------------------------------------------------------ figures
def sprite(fn):
    s = skia.Surface(W, H); k = s.getCanvas(); k.clear(skia.Color(0, 0, 0, 0)); info = fn(k); return s.makeImageSnapshot(), info
def put_lit(c, img, cool=55, rim=(255, 200, 120), rim_a=200, dy=7):
    """the frog, a flat cool tint (the dusk at the bottom), and a HARD warm rim on his top edges from the opening"""
    s = skia.Surface(W, H); k = s.getCanvas(); k.clear(skia.Color(0, 0, 0, 0)); k.drawImage(img, 0, 0)
    k.drawPaint(skia.Paint(Color=skia.Color(120, 130, 200, cool), BlendMode=skia.BlendMode.kSrcATop))
    base = s.makeImageSnapshot()
    c.drawImage(img, 0, 0); c.drawImage(base, 0, 0, skia.SamplingOptions(), skia.Paint(BlendMode=skia.BlendMode.kMultiply))
    # rim: the sprite's alpha minus itself shifted down = the top edges
    r = skia.Surface(W, H); k = r.getCanvas(); k.clear(skia.Color(0, 0, 0, 0))
    k.drawImage(img, 0, 0, skia.SamplingOptions(), skia.Paint(ColorFilter=skia.ColorFilters.Blend(skia.Color(*rim), skia.BlendMode.kSrcIn)))
    k.drawImage(img, 0, dy, skia.SamplingOptions(), skia.Paint(BlendMode=skia.BlendMode.kDstOut))
    p = skia.Paint(); p.setAlphaf(rim_a / 255)
    c.drawImage(r.makeImageSnapshot(), 0, 0, skia.SamplingOptions(), p)

def contact(c, x, y, rx, k=.55):
    c.drawOval(skia.Rect.MakeLTRB(x - rx, y - rx * .18, x + rx, y + rx * .18), skia.Paint(AntiAlias=True, Color=skia.Color(14, 10, 22, int(255 * k))))

def grip(c, x, y, s, kind, sd):
    """a hand on the lip edge: palm on top, four fingers hooked over the edge, round pads"""
    P = G.SP[kind]; lw = max(3.0, s * .02)
    for i in range(4):
        fx = x + (i - 1.5) * .07 * s
        c.drawLine(fx, y, fx + sd * .01 * s, y + .13 * s, stroke(INKP, .05 * s + lw * 1.6))
        c.drawLine(fx, y, fx + sd * .01 * s, y + .13 * s, stroke(P["toe"], .05 * s))
    palm = ell_path(x, y - .01 * s, .17 * s, .07 * s, 0)
    c.drawPath(palm, fill(P["toe"])); c.drawPath(palm, stroke(INKP, lw))
    for i in range(4):
        fx = x + (i - 1.5) * .07 * s + sd * .01 * s; r = .04 * s
        c.drawCircle(fx, y + .14 * s, r, fill(P["toe"])); c.drawCircle(fx + r * .25, y + .14 * s + r * .3, r * .5, fill(P["toe_sh"]))
        c.drawCircle(fx, y + .14 * s, r, stroke(INKP, lw * .7))

# ------------------------------------------------------------------ floor
def mud_floor(c, far, seed=3, puddle=(560, 1660, 330, 70), leaves=((210, 1790, 30), (880, 1720, -40), (690, 1870, 70))):
    p = poly(curve(far) + [(W + 60, H + 60), (-60, H + 60)])
    y0 = far(W / 2)
    c.drawPath(p, shp(lin((0, y0 - 40), (0, H), ["#4a3a3c", "#2e2430", "#221a26"], [0, .4, 1])))
    c.save(); c.clipPath(p, doAntiAlias=True)
    # gold light pooled on the far floor from the opening
    c.drawOval(skia.Rect.MakeXYWH(W * .2, y0 - 30, W * .6, 160), shp(rad((W / 2, y0 + 50), W * .32, [skia.Color(255, 190, 110, 70), skia.Color(255, 190, 110, 0)]), mode=skia.BlendMode.kScreen))
    rnd = random.Random(seed)
    for i in range(7):
        x, y = rnd.uniform(80, W - 80), rnd.uniform(y0 + 60, H - 40); rx = rnd.uniform(60, 140)
        for k in range(2):
            c.drawOval(skia.Rect.MakeXYWH(x - rx - k * 26, y - rx * .2 - k * 6, 2 * (rx + k * 26), 2 * (rx * .2 + k * 6)), stroke(skia.Color(16, 10, 18, 150), 3.5))
            c.drawOval(skia.Rect.MakeXYWH(x - rx - k * 26, y - rx * .2 - k * 6 + 4, 2 * (rx + k * 26), 2 * (rx * .2 + k * 6)), stroke(skia.Color(160, 120, 120, 60), 2))
    if puddle:
        px, py, rx, ry = puddle
        pp = skia.Path(); pp.addOval(skia.Rect.MakeXYWH(px - rx, py - ry, 2 * rx, 2 * ry))
        c.drawPath(pp, shp(lin((0, py - ry), (0, py + ry), ["#f6c070", "#d4805c", "#6a4a6a"], [0, .45, 1])))
        c.save(); c.clipPath(pp, doAntiAlias=True)
        for k in range(4):
            yy = py - ry * .4 + k * ry * .35; c.drawLine(px - rx * .7 + k * 20, yy, px + rx * .5 - k * 30, yy, stroke(skia.Color(255, 240, 200, 200), 3))
        c.drawOval(skia.Rect.MakeXYWH(px - rx * .2, py - ry * .75, rx * .45, ry * .35), fill("#fff2c8"))
        c.restore()
        c.drawPath(pp, stroke(INKP, 4.5))
    c.restore()
    for x, y, a in leaves:
        L = 46; m = skia.Matrix(); m.setRotate(a); m.postTranslate(x, y)
        lp = skia.Path(); lp.moveTo(-L, 0); lp.quadTo(-L * .2, -L * .55, L, 0); lp.quadTo(-L * .2, L * .55, -L, 0); lp.transform(m)
        c.drawPath(lp, fill(random.Random(x).choice(["#d8842c", "#c0602a", "#d6a83a"]))); c.drawPath(lp, stroke(INKP, 3.5))
        vp = skia.Path(); vp.moveTo(-L * .9, 0); vp.lineTo(L * .9, 0); vp.transform(m); c.drawPath(vp, stroke(INKP, 2))
    c.drawPath(poly(curve(far), close=False), stroke(INKP, 4))

# ------------------------------------------------------------------ storybook props
def fern(c, x, y, ang, L, seed, col="#4e9a34", sh="#2e6a2a"):
    """a fern frond: arched stem with paired leaflets, ink on every leaflet"""
    rnd = random.Random(seed); a = math.radians(ang); pts = []
    for t in np.linspace(0, 1, 16):
        bend = t * t * .9
        pts.append((x + math.cos(a + bend) * L * t, y + math.sin(a + bend) * L * t))
    for i in range(1, len(pts) - 1):
        t = i / (len(pts) - 1); (x0, y0), (x1, y1) = pts[i - 1], pts[i + 1]
        d = math.atan2(y1 - y0, x1 - x0); ll = L * .24 * (1 - t) ** .7 + 8
        for sd in (-1, 1):
            e = d + sd * 1.05
            tip = (pts[i][0] + math.cos(e) * ll, pts[i][1] + math.sin(e) * ll + ll * .25)
            lf = skia.Path(); lf.moveTo(*pts[i])
            lf.quadTo(pts[i][0] + math.cos(e - sd * .35) * ll * .6, pts[i][1] + math.sin(e - sd * .35) * ll * .6, *tip)
            lf.quadTo(pts[i][0] + math.cos(e + sd * .35) * ll * .6, pts[i][1] + math.sin(e + sd * .35) * ll * .6, *pts[i])
            c.drawPath(lf, fill(col if sd > 0 else sh)); c.drawPath(lf, stroke(INKP, 2.6))
    c.drawPath(poly(pts, close=False), stroke(INKP, 7)); c.drawPath(poly(pts, close=False), stroke("#6a8a2a", 3))

def moss(c, edge, x0, x1, seed, dy=0):
    rnd = random.Random(seed); p = skia.Path()
    x = x0
    while x < x1:
        r = rnd.uniform(18, 34); p.addCircle(x, edge(x) + dy + rnd.uniform(-4, 10), r); x += r * 1.2
    c.drawPath(p, fill("#6aa83a"))
    c.save(); c.clipPath(p, doAntiAlias=True); mv = skia.Path(p); mv.offset(8, -10)
    d = skia.Op(p, mv, skia.PathOp.kDifference_PathOp)
    if d: c.drawPath(d, fill("#3e7a2e"))
    c.restore(); c.drawPath(p, stroke(INKP, 4))
    for i in range(int((x1 - x0) / 30)):
        xx = rnd.uniform(x0, x1); c.drawCircle(xx, edge(xx) + dy + rnd.uniform(-10, 6), 3, fill("#b8e070"))

def root_bridge(c, p0, p1, lift, w, seed):
    """a tree root arching across the opening: bark band, one shadow edge, bark ink lines, rootlets"""
    rnd = random.Random(seed)
    mid = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 - lift)
    def at(t):
        return ((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * mid[0] + t * t * p1[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * mid[1] + t * t * p1[1])
    ts = np.linspace(0, 1, 60); P = [at(t) for t in ts]
    top, bot = [], []
    for i, t in enumerate(ts):
        a = P[max(0, i - 1)]; b = P[min(len(P) - 1, i + 1)]; d = math.atan2(b[1] - a[1], b[0] - a[0]); n = (-math.sin(d), math.cos(d))
        ww = w * (1.25 - .45 * math.sin(t * math.pi)) * (1 + .06 * math.sin(t * 17 + seed))
        top.append((P[i][0] - n[0] * ww / 2, P[i][1] - n[1] * ww / 2)); bot.append((P[i][0] + n[0] * ww / 2, P[i][1] + n[1] * ww / 2))
    band = poly(top + bot[::-1])
    c.drawPath(band, fill("#7a5236"))
    sh = poly([((a[0] + b[0]) / 2 * .4 + b[0] * .6, (a[1] + b[1]) / 2 * .4 + b[1] * .6) for a, b in zip(top, bot)] + bot[::-1])
    c.drawPath(sh, fill("#4e3226"))
    hi = poly(top + [(a[0] * .78 + b[0] * .22, a[1] * .78 + b[1] * .22) for a, b in zip(top, bot)][::-1])
    c.drawPath(hi, fill("#b08050"))
    for i in range(14):
        t0 = rnd.uniform(.05, .9); t1 = t0 + rnd.uniform(.04, .1); k = rnd.uniform(.3, .75)
        q = [(top[int(t * 59)][0] * (1 - k) + bot[int(t * 59)][0] * k, top[int(t * 59)][1] * (1 - k) + bot[int(t * 59)][1] * k) for t in np.linspace(t0, min(t1, 1), 5)]
        c.drawPath(poly(q, close=False), stroke(INKP, 3))
    c.drawPath(band, stroke(INKP, 6))
    for t in (.3, .55, .72):
        x, y = bot[int(t * 59)]; root(c, root_path(x, y - 6, rnd.uniform(60, 150), int(x), sway=18), 7)
    return at

def snail(c, x, y, r):
    p = skia.Path(); p.addCircle(x, y, r)
    c.drawPath(p, fill("#e6c79a")); c.save(); c.clipPath(p, doAntiAlias=True); c.drawCircle(x + r * .3, y + r * .35, r * .9, fill("#b8885e")); c.restore()
    sp = skia.Path(); sp.moveTo(x, y)
    for t in np.linspace(0, 4 * math.pi, 60):
        rr = r * .9 * t / (4 * math.pi); sp.lineTo(x + rr * math.cos(t), y + rr * math.sin(t))
    c.drawPath(sp, stroke(INKP, 3.5)); c.drawPath(p, stroke(INKP, 4.5))
    c.drawPath(ell_path(x - r * .4, y - r * .45, r * .28, r * .1, -30), fill("#fff4e0", 200))

def acorn(c, x, y, r, ang=20):
    c.save(); c.translate(x, y); c.rotate(ang)
    nut = skia.Path(); nut.addOval(skia.Rect.MakeXYWH(-r * .7, -r * .2, r * 1.4, r * 1.6))
    c.drawPath(nut, fill("#c88a3a")); c.save(); c.clipPath(nut, doAntiAlias=True); c.drawOval(skia.Rect.MakeXYWH(-r * .2, -r * .1, r * 1.2, r * 1.8), fill("#8e5a2a")); c.restore()
    c.drawPath(nut, stroke(INKP, 4))
    cap = skia.Path(); cap.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-r * .85, -r * .6, r * 1.7, r * .65), r * .35, r * .35))
    c.drawPath(cap, fill("#6e4a2a"))
    for i in range(4): c.drawLine(-r * .6 + i * r * .4, -r * .55, -r * .7 + i * r * .4, -r * .05, stroke(INKP, 2))
    c.drawPath(cap, stroke(INKP, 4)); c.drawLine(0, -r * .6, r * .1, -r * .9, stroke(INKP, 5))
    c.drawPath(ell_path(-r * .3, r * .3, r * .12, r * .3, 0), fill("#fff0d0", 190))
    c.restore()

def mushrooms(c, x, y, s, seed):
    rnd = random.Random(seed)
    for i, (dx, h, cw) in enumerate(((-s * .5, s * .9, s * .55), (0, s * 1.3, s * .75), (s * .55, s * .7, s * .45))):
        bx = x + dx
        st = skia.Path(); st.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(bx - cw * .16, y - h, cw * .32, h), cw * .1, cw * .1))
        c.drawPath(st, fill("#efe2c6")); c.drawPath(st, stroke(INKP, 3.5))
        cap = skia.Path(); cap.moveTo(bx - cw * .6, y - h + cw * .05); cap.quadTo(bx - cw * .5, y - h - cw * .6, bx, y - h - cw * .62)
        cap.quadTo(bx + cw * .5, y - h - cw * .6, bx + cw * .6, y - h + cw * .05); cap.close()
        c.drawPath(cap, fill("#d8643a"))
        c.save(); c.clipPath(cap, doAntiAlias=True); c.drawOval(skia.Rect.MakeXYWH(bx - cw * .1, y - h - cw * .4, cw, cw * .7), fill("#a8402e")); c.restore()
        for k in range(3): c.drawCircle(bx + rnd.uniform(-.35, .3) * cw, y - h - rnd.uniform(.15, .45) * cw, cw * .07, fill("#fff2d8"))
        c.drawPath(cap, stroke(INKP, 4))

def claw_marks(c, x, y, s, ang):
    c.save(); c.translate(x, y); c.rotate(ang)
    for i in range(4):
        dx = i * s * .22; L = s * (1 - abs(i - 1.5) * .15)
        g = skia.Path(); g.moveTo(dx, 0); g.quadTo(dx + s * .05, L * .5, dx - s * .02, L)
        c.drawPath(g, stroke(skia.Color(40, 26, 30, 230), s * .07)); c.drawPath(g, stroke(skia.Color(255, 222, 170, 150), s * .02))
    c.restore()

def trickle(c, pts):
    c.drawPath(poly(pts, close=False), stroke(INKP, 13)); c.drawPath(poly(pts, close=False), stroke("#7eb0d8", 8))
    c.drawPath(poly(pts, close=False), stroke(skia.Color(230, 246, 255, 220), 2.5))
    x, y = pts[-1]; c.drawOval(skia.Rect.MakeXYWH(x - 26, y - 6, 52, 14), fill("#7eb0d8")); c.drawOval(skia.Rect.MakeXYWH(x - 26, y - 6, 52, 14), stroke(INKP, 3))

def falling_leaf(c, x, y, a, L=40, col="#e08a2c", streak=True):
    m = skia.Matrix(); m.setRotate(a); m.postTranslate(x, y)
    lp = skia.Path(); lp.moveTo(-L, 0); lp.quadTo(-L * .2, -L * .6, L, 0); lp.quadTo(-L * .2, L * .6, -L, 0); lp.transform(m)
    c.drawPath(lp, fill(col)); c.drawPath(lp, stroke(INKP, 3.5))
    vp = skia.Path(); vp.moveTo(-L * .9, 0); vp.lineTo(L * 1.15, 0); vp.transform(m); c.drawPath(vp, stroke(INKP, 2.2))
    for k in ((-1, 1) if streak else ()):
        q = skia.Path(); q.moveTo(-L * 1.4 - 10, k * 10); q.lineTo(-L * 1.4 - 40, k * 18); q.transform(m); c.drawPath(q, stroke(skia.Color(255, 255, 255, 160), 2.5))

def hard_light(c, region, pts, a=120):
    """the sunset cutting a crisp diagonal shape across the upper wall (cel light: hard edge)"""
    c.save(); c.clipPath(region, doAntiAlias=True)
    p = poly(pts); c.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.Color(255, 196, 110, a), BlendMode=skia.BlendMode.kScreen))
    c.restore()

def side_planes(c, region, left, right):
    """the pit wall wrapping round us at both frame sides: darker planes with an ink turn line"""
    c.save(); c.clipPath(region, doAntiAlias=True)
    for pts in (left, right):
        p = poly(pts); c.drawPath(p, skia.Paint(AntiAlias=True, Color=skia.Color(40, 28, 60, 120), BlendMode=skia.BlendMode.kMultiply))
        inner = pts[1:3] if pts is left else pts[1:3]
        c.drawPath(poly(inner, close=False), stroke(INKP, 4))
    c.restore()

# ------------------------------------------------------------------ frame 1: the floor view, both frogs big in front
def frame1():
    S = skia.Surface(W, H); c = S.getCanvas()
    rim = lambda x: 560 - 90 * ((x - 540) / 540) ** 2 + 16 * math.sin(x * .017 + 1)
    floor_far = lambda x: 1440 - 50 * (1 - ((x - 540) / 600) ** 2) + 8 * math.sin(x * .015)
    sky(c, sun=(760, 330), bottom=rim(540) + 60, clouds=((250, 170, 330, 1), (860, 110, 250, 2)))
    region = poly(curve(rim) + curve(floor_far)[::-1])
    edges = [lambda x: rim(x) + 170 - 30 * ((x - 540) / 540) ** 2 + 14 * math.sin(x * .011),
             lambda x: 1020 - 10 * ((x - 540) / 540) ** 2 + 14 * math.sin(x * .012 + 1),
             lambda x: 1250 + 30 * ((x - 540) / 540) ** 2 + 12 * math.sin(x * .01 + 2)]
    wall(c, region, edges, rim(540) - 40, 1300, side_dark=False)
    # grass-root hairs in the topsoil
    rnd = random.Random(8)
    for i in range(26):
        x = rnd.uniform(20, W - 20); y = rim(x) + 70; L = rnd.uniform(40, 110)
        c.drawPath(poly(root_path(x, y, L, i, sway=10), close=False), stroke("#2a1c18", 2.5))
    hard_light(c, region, [(1100, 560), (1100, 860), (60, 1180), (-20, 1180), (-20, 980), (420, 640)], a=110)
    side_planes(c, region, [(-60, 300), (90, 300), (130, 1500), (-60, 1500)], [(W + 60, 300), (W - 90, 300), (W - 130, 1500), (W + 60, 1500)])
    stone(c, 180, 900, 48, 1); stone(c, 900, 1120, 60, 2); stone(c, 430, 1180, 34, 3); stone(c, 760, 860, 38, 4)
    snail(c, 610, 940, 38); acorn(c, 300, 1090, 34, -25)
    claw_marks(c, 470, 1010, 110, -14); claw_marks(c, 820, 960, 90, 10)
    trickle(c, [(940, 1260), (946, 1300), (938, 1340), (944, 1390), (940, 1440)])
    mushrooms(c, 140, 1330, 60, 5)
    mud_floor(c, floor_far, puddle=(560, 1530, 300, 52), leaves=((150, 1520, 20), (960, 1560, -30)))
    # the lip: overhang, moss, ferns, grass; a tree root arching across the opening
    lip(c, rim, 64, 4, roots=((130, 0, 300), (360, 0, 420), (930, 0, 380)))
    moss(c, rim, -20, W + 20, 6, dy=-6)
    root_bridge(c, (-40, rim(0) - 10), (W + 40, rim(W) - 30), 330, 70, 7)
    grass_clumps(c, rim, 5, n=14)
    fern(c, 40, rim(40) - 10, -40, 300, 1); fern(c, 1050, rim(1050) - 10, -150, 280, 2); fern(c, 760, rim(760) - 6, -70, 200, 3)
    falling_leaf(c, 300, 620, 35); falling_leaf(c, 850, 760, -50, 34, "#d6a83a")
    # the frogs: big, chest-up, overlapping
    for fn in (lambda k: G.draw_frog(k, 300, 2090, 460, "frog1", "sit", yaw=26, pitch=4, face=G.face_of("tired", look=(.45, .4))),
               lambda k: G.draw_frog(k, 760, 2200, 540, "frog2", "sit", yaw=-22, pitch=4, face=G.face_of("determined", look=(-.15, .9)))):
        img, info = sprite(fn); put_lit(c, img)
    return S

# ------------------------------------------------------------------ frame 2: up the wall to the crowd row on the rim
def frame2():
    S = skia.Surface(W, H); c = S.getCanvas()
    edge = lambda x: 760 - 200 * ((x - 540) / 600) ** 2 + 8 * math.sin(x * .02)
    sky(c, sun=(820, 250), bottom=H, clouds=((240, 150, 320, 11), (820, 100, 240, 12)))
    root_bridge(c, (-40, edge(0) - 120), (W + 40, edge(W) - 160), 260, 60, 17)
    region = poly(curve(edge) + [(W + 60, H + 60), (-60, H + 60)])
    edges = [lambda x: edge(x) + 260 - 40 * ((x - 540) / 540) ** 2, lambda x: edge(x) + 560 - 80 * ((x - 540) / 540) ** 2,
             lambda x: edge(x) + 860 - 120 * ((x - 540) / 540) ** 2]
    wall(c, region, edges, edge(540) - 20, 1500, side_dark=False)
    hard_light(c, region, [(1100, 780), (1100, 1080), (100, 1500), (-20, 1500), (-20, 1300)], a=100)
    side_planes(c, region, [(-60, 500), (110, 500), (170, H + 60), (-60, H + 60)], [(W + 60, 500), (W - 110, 500), (W - 170, H + 60), (W + 60, H + 60)])
    stone(c, 160, 1180, 46, 21); stone(c, 880, 1300, 56, 22); acorn(c, 640, 1130, 30, 15)
    claw_marks(c, 400, 1350, 120, -10); claw_marks(c, 700, 1420, 100, 12)
    mushrooms(c, 940, 1640, 54, 25)
    for x, L in ((90, 380), (1000, 300)): root(c, root_path(x, edge(x) + 60, L, x), 15)
    grass_clumps(c, edge, 13, n=12, over=.2)
    row = [("c5", 110, "pity", 165, 0), ("c3", 320, "cheer", 170, 0), ("c1", 540, "shout", 230, 1.25), ("c4", 760, "jeer", 165, 0), ("c6", 970, "smug", 160, 0)]
    heads = skia.Path(); sprites = []
    for k, x, fc, s, sac in row:
        ye = edge(x); tilt = math.degrees(math.atan(-2 * 200 * (x - 540) / 600 ** 2)) * .7
        f = G.face_of(fc, look=(0, -.9))
        if fc in ("pity", "smug"): f.update(mouth="open", open=.5)
        img, info = sprite(lambda kk: G.draw_frog(kk, x, ye + s * .5, s, k, "lean", yaw=0, pitch=-16, roll=tilt, face=f, sac=sac))
        sprites.append((img, info, k, x, ye, s))
        hx, hy = info["head"]; hr = info["head_r"]
        heads.addOval(skia.Rect.MakeXYWH(hx - hr * 1.02, hy - hr * 1.3, hr * 2.04, hr * 2.0))
        for (ex, ey), er in info["eyes"]: heads.addCircle(ex, ey, er * 1.3)
        if sac: heads.addCircle(hx, hy + hr * .95, hr * .62)
    for img, info, k, x, ye, s in sprites:
        p = skia.Paint(); c.drawImage(img, 0, 0)
    c.save(); c.clipPath(heads, skia.ClipOp.kDifference, True)
    lip(c, edge, 76, 14); moss(c, edge, -20, W + 20, 16, dy=-4)
    c.restore()
    for img, info, k, x, ye, s in sprites:
        hx, hy = info["head"]; hr = info["head_r"]
        for sd in (-1, 1): grip(c, hx + sd * hr * .78, ye + 30, s, k, sd)
    fern(c, -30, edge(0) + 150, -15, 200, 31); fern(c, 1110, edge(1080) + 150, -165, 200, 32)
    falling_leaf(c, 260, 1000, 40); falling_leaf(c, 820, 1180, -35, 32, "#d6a83a")
    img, info = sprite(lambda k: G.draw_frog(k, 560, 2240, 600, "frog2", "sit", yaw=-22, pitch=-16, face=G.face_of("look_up", look=(-.1, 1.0))))
    put_lit(c, img, cool=50)
    return S

# ------------------------------------------------------------------ frame 3: top-down into the deep shaft
def frame3():
    S = skia.Surface(W, H); c = S.getCanvas()
    # meadow in golden light
    c.drawRect(skia.Rect.MakeWH(W, H), shp(lin((0, 0), (W, H), ["#8a9a48", "#5e7a34", "#3e5a2c"])))
    c.drawRect(skia.Rect.MakeWH(W, H), shp(rad((900, 120), 900, [skia.Color(255, 200, 110, 120), skia.Color(255, 200, 110, 0)]), mode=skia.BlendMode.kScreen))
    rnd = random.Random(31)
    for i in range(60):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H)
        if ((x - 540) / 480) ** 2 + ((y - 760) / 350) ** 2 < 1.15: continue
        falling_leaf(c, x, y, rnd.uniform(0, 360), rnd.uniform(18, 30), rnd.choice(["#c8782c", "#a85a2a", "#c89a3a", "#7a8a30"]), streak=False)
    # the shaft: nested ellipses from the rim to the floor, offset toward us, clipped by the rim
    rim = (540, 760, 440, 320); flo = (570, 1000, 150, 92)
    hole = skia.Path(); hole.addOval(skia.Rect.MakeXYWH(rim[0] - rim[2], rim[1] - rim[3], 2 * rim[2], 2 * rim[3]))
    c.save(); c.clipPath(hole, doAntiAlias=True)
    def el(t):
        return tuple(a + (b - a) * t ** .8 for a, b in zip(rim, flo))
    stops = [0, .2, .45, .72, 1.0]; cols = [BANDS[0], BANDS[1], BANDS[2], BANDS[3]]
    for i in range(4):
        e0, e1 = el(stops[i]), el(stops[i + 1])
        p = skia.Path(); p.addOval(skia.Rect.MakeXYWH(e0[0] - e0[2], e0[1] - e0[3], 2 * e0[2], 2 * e0[3]))
        c.drawPath(p, shp(lin((0, e0[1] - e0[3]), (0, e1[1] - e1[3]), [cols[i][0], cols[i][1]])))
    c.drawRect(skia.Rect.MakeWH(W, H), shp(rad((570, 1000), 460, [skia.Color(20, 16, 40, 235), skia.Color(30, 24, 60, 150), skia.Color(0, 0, 0, 0)], [0, .45, 1]), mode=skia.BlendMode.kMultiply))
    c.drawRect(skia.Rect.MakeWH(W, H), shp(lin((0, 440), (0, 900), [skia.Color(255, 190, 110, 120), skia.Color(255, 190, 110, 0)]), mode=skia.BlendMode.kScreen))
    for i in range(1, 4):
        e = el(stops[i]); p = skia.Path(); p.addOval(skia.Rect.MakeXYWH(e[0] - e[2], e[1] - e[3], 2 * e[2], 2 * e[3]))
        c.drawPath(p, stroke(INKP, 4))
    # the floor at the bottom: mud + gold puddle, the two frogs
    e = el(1.0); fp = skia.Path(); fp.addOval(skia.Rect.MakeXYWH(e[0] - e[2], e[1] - e[3], 2 * e[2], 2 * e[3]))
    c.drawPath(fp, fill("#2a2030")); c.drawOval(skia.Rect.MakeXYWH(e[0] - 30, e[1] - 30, 120, 34), shp(lin((0, e[1] - 30), (0, e[1] + 4), ["#f2b866", "#8a5a6a"])))
    c.drawPath(fp, stroke(INKP, 4))
    for k, x, y, fc, yw in (("frog1", 500, 1030, "hopeless", 20), ("frog2", 640, 1035, "look_up", -15)):
        img, info = sprite(lambda kk: G.draw_frog(kk, x, y, 135, k, "sit", yaw=yw, pitch=45, face=G.face_of(fc, look=(0, .9))))
        put_lit(c, img, cool=70, rim_a=230, dy=4)
    for x, y, r, sd in ((330, 640, 30, 41), (760, 600, 36, 42), (640, 820, 22, 43)): stone(c, x, y, r, sd)
    c.restore()
    # the overhanging lip ring: dark underside inside the rim, grass on top, a few roots hanging into the shaft
    ring_o = skia.Path(); ring_o.addOval(skia.Rect.MakeXYWH(rim[0] - rim[2] - 30, rim[1] - rim[3] - 24, 2 * rim[2] + 60, 2 * rim[3] + 48))
    ring_i = skia.Path(); ring_i.addOval(skia.Rect.MakeXYWH(rim[0] - rim[2] + 26, rim[1] - rim[3] + 50, 2 * rim[2] - 52, 2 * rim[3] - 30))
    under = skia.Op(hole, ring_i, skia.PathOp.kDifference_PathOp)
    c.drawPath(under, fill("#2c1e1c")); c.drawPath(ring_i, stroke(INKP, 4))
    for x0, L in ((330, 260), (520, 330), (700, 240), (820, 200)):
        root(c, root_path(x0, 470 + abs(x0 - 540) * .12, L, x0, sway=30), 13)
    c.drawPath(hole, stroke(INKP, 6))
    rnd = random.Random(7)
    for i in range(40):
        a = i / 40 * 2 * math.pi + rnd.uniform(-.05, .05)
        x, y = rim[0] + (rim[2] + 10) * math.cos(a), rim[1] + (rim[3] + 8) * math.sin(a)
        for k in range(3):
            L = rnd.uniform(40, 70); dx, dy = -math.cos(a) * L * .6 + rnd.uniform(-14, 14), -math.sin(a) * L * .6 - L * .35
            bl = skia.Path(); bl.moveTo(x - 6, y); bl.quadTo(x + dx * .5, y + dy * .6, x + dx, y + dy); bl.quadTo(x + dx * .5 + 4, y + dy * .6, x + 6, y); bl.close()
            c.drawPath(bl, fill(rnd.choice(["#6cb03a", "#5a9c30", "#8cc44a"]))); c.drawPath(bl, stroke(INKP, 2.6))
    moss(c, lambda x: 760 - 320 * math.sqrt(max(0, 1 - ((x - 540) / 470) ** 2)) - 8, 90, 990, 51)
    root_bridge(c, (60, 560), (1040, 640), 120, 58, 52)
    fern(c, 110, 700, -100, 230, 53); fern(c, 980, 820, -60, 210, 54); fern(c, 300, 1080, 20, 200, 55)
    mushrooms(c, 860, 1080, 46, 56)
    falling_leaf(c, 470, 880, 60, 30, "#e0902c")
    # the crowd leaning in at the rim
    G.draw_frog(c, 700, 470, 210, "c3", "lean", yaw=-15, pitch=50, face=G.face_of("jeer", look=(0, -.9)))
    G.draw_frog(c, 1010, 1930, 380, "c4", "lean", yaw=-62, pitch=40, face=G.face_of("jeer", look=(-.6, -.6)))
    G.draw_frog(c, 150, 1990, 470, "c1", "lean", yaw=58, pitch=40, face=G.face_of("shout", look=(.6, -.6)), sac=1.1)
    return S

def run():
    ims = []
    for i, fn in enumerate((frame1, frame2, frame3)):
        img = fn().makeImageSnapshot().toarray()[..., :3].copy()
        cv2.imwrite(os.path.join(SCR, "v5_f%d.png" % (i + 1)), img); ims.append(img)
    ref = cv2.imread(REF); ref = cv2.resize(ref, (int(ref.shape[1] * H / ref.shape[0]), H), interpolation=cv2.INTER_AREA)
    gap = np.full((H, 24, 3), (182, 200, 218), np.uint8)
    sheet = np.concatenate([ims[0], gap, ims[1], gap, ims[2], gap, ref], 1)
    cv2.putText(sheet, "REF: crab frame3_pull", (sheet.shape[1] - ref.shape[1] + 30, 60), cv2.FONT_HERSHEY_DUPLEX, 1.4, (255, 255, 255), 3, cv2.LINE_AA)
    cv2.imwrite(OUT, sheet)
    cv2.imwrite(os.path.join(SCR, "v5_small.jpg"), cv2.resize(sheet, (sheet.shape[1] // 2, H // 2), interpolation=cv2.INTER_AREA))
    print(OUT, sheet.shape)

if __name__ == "__main__":
    run()
