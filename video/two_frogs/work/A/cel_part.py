
# ====================================================================== v3 HOUSE LOOK: illustrated cel sets (skia vector, ink on every shape)
# Everything here draws on a skia canvas at 1080x1920 and is SHARP: flat fills, one soft core shadow per form, a warm dark ink
# line on every shape (sets 4-6 px, figures 6-9 px), no blur, no haze. Depth = overlap, size, a lighter and greyer far plane.
#   S = cel_surface(); c = S.getCanvas()          a fresh transparent canvas;  cel_np(S) -> (rgb, a) float arrays
#   cel_layers([...]) composes back to front: each item is (rgb, a) or a depthlight Plane
#   sky_cel(c, top, bottom, horizon, sun=(x, y, r), clouds=[(x, y, s), ...])      gradient sky, outlined clouds, a low sun
#   hills_cel, treeline_cel, trunk_cel, canopy_cel, fern_cel, mushroom_cel, tuft_cel, log_cel, stone_cel, puddle_cel, ground_cel
#   pit_up_cel(c, ...)   inside the pit looking up: strata bands, stones, roots, the rim lip, the sky disc; returns the geometry
#   pit_edge_cel(c, ...) the top of the pit wall seen from just inside, the crowd's rim above it
import random as _rnd
import skia as _sk

CEL_INK = "#2a1d1f"
SET_W = 5.0                      # set line width
def _col(h, a=255):
    h = h.lstrip("#"); return _sk.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
def _mixh(a, b, t):
    a = a.lstrip("#"); b = b.lstrip("#")
    return "#%02x%02x%02x" % tuple(int(int(a[i:i + 2], 16) * (1 - t) + int(b[i:i + 2], 16) * t) for i in (0, 2, 4))
def _shade(h, k=.72, cool="#3a3050"): return _mixh(h, cool, 1 - k)
def _lite(h, k=.25): return _mixh(h, "#ffffff", k)
def _fill(col, a=255, blur=0):
    p = _sk.Paint(AntiAlias=True, Color=_col(col, a) if isinstance(col, str) else col)
    if blur: p.setMaskFilter(_sk.MaskFilter.MakeBlur(_sk.kNormal_BlurStyle, blur))
    return p
def _stroke(col, w, cap=_sk.Paint.kRound_Cap):
    return _sk.Paint(AntiAlias=True, Color=_col(col) if isinstance(col, str) else col, Style=_sk.Paint.kStroke_Style, StrokeWidth=w,
                     StrokeCap=cap, StrokeJoin=_sk.Paint.kRound_Join)
def _smooth(pts, closed=True, k=1 / 6):
    p = _sk.Path(); n = len(pts)
    if n < 2: return p
    P_ = list(pts)
    p.moveTo(*P_[0])
    rng = range(n if closed else n - 1)
    for i in rng:
        p0 = P_[(i - 1) % n] if (closed or i > 0) else P_[i]; p1 = P_[i]; p2 = P_[(i + 1) % n]; p3 = P_[(i + 2) % n] if (closed or i + 2 < n) else P_[(i + 1) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) * k, p1[1] + (p2[1] - p0[1]) * k); c2 = (p2[0] - (p3[0] - p1[0]) * k, p2[1] - (p3[1] - p1[1]) * k)
        p.cubicTo(*c1, *c2, *p2)
    if closed: p.close()
    return p
def _oval(cx, cy, rx, ry): return _sk.Path().addOval(_sk.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry))
def _poly(pts, closed=True):
    p = _sk.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    if closed: p.close()
    return p
def _no_specks(p, min_size=12):
    """drop the tiny contours (slivers and pin-holes) a union leaves, so the ink does not ring them as dots"""
    out = _sk.Path(); cur = None; it = _sk.Path.Iter(p, True)
    def flush(q):
        if q is not None:
            bb = q.computeTightBounds()
            if max(bb.width(), bb.height()) >= min_size: out.addPath(q)
    while True:
        v, pts = it.next()
        if v == _sk.Path.kDone_Verb: break
        if v == _sk.Path.kMove_Verb: flush(cur); cur = _sk.Path(); cur.moveTo(pts[0])
        elif v == _sk.Path.kLine_Verb: cur.lineTo(pts[1])
        elif v == _sk.Path.kQuad_Verb: cur.quadTo(pts[1], pts[2])
        elif v == _sk.Path.kConic_Verb: cur.conicTo(pts[1], pts[2], it.conicWeight())
        elif v == _sk.Path.kCubic_Verb: cur.cubicTo(pts[1], pts[2], pts[3])
        elif v == _sk.Path.kClose_Verb: cur.close()
    flush(cur); out.setFillType(p.getFillType()); return out
def _union(*ps):
    out = ps[0]
    for q in ps[1:]: out = _sk.Op(out, q, _sk.kUnion_PathOp)
    return _no_specks(out)
def _minus(a, b): return _sk.Op(a, b, _sk.kDifference_PathOp)
def _moved(p, dx, dy): q = _sk.Path(p); q.offset(dx, dy); return q

CEL_GRAD = [.22]                 # v3b: strength of the soft light-to-shade gradient inside every inked shape (0 = flat)
CEL_LIGHT = [(.45, -1.0)]        # the direction the light comes FROM on screen (x right, y down): the sun high-right by default
def inked(c, path, col, w=SET_W, shade=None, shade_col=None, soft=2.0, ink=CEL_INK, hi=None, hi_col=None, grad=None):
    """fill, a soft gradient inside the form (light side to shade side), one core shadow (a path clipped to the shape),
    an optional light shape, then the ink line"""
    c.drawPath(path, _fill(col))
    g = CEL_GRAD[0] if grad is None else grad
    if g > 0:
        b = path.computeTightBounds(); lx, ly = CEL_LIGHT[0]; n = math.hypot(lx, ly) or 1; lx, ly = lx / n, ly / n
        cx_, cy_ = b.centerX(), b.centerY(); R_ = max(b.width(), b.height()) * .5 + 1
        p0 = (cx_ + lx * R_, cy_ + ly * R_); p1 = (cx_ - lx * R_, cy_ - ly * R_)
        c.save(); c.clipPath(path, doAntiAlias=True)
        c.drawRect(b, _sk.Paint(Shader=_sk.GradientShader.MakeLinear(points=[p0, p1],
                   colors=[_col("#fff2d8", int(150 * g)), _col("#fff2d8", 0), _col("#2a1838", 0), _col("#2a1838", int(210 * g))], positions=[0, .38, .55, 1])))
        c.restore()
    if shade is not None or hi is not None:
        c.save(); c.clipPath(path, doAntiAlias=True)
        if shade is not None: c.drawPath(shade, _fill(shade_col or _shade(col), 255, soft))
        if hi is not None: c.drawPath(hi, _fill(hi_col or _lite(col, .3), 255, soft))
        c.restore()
    if w: c.drawPath(path, _stroke(ink, w))

def cel_surface(): return _sk.Surface(W, H)
def cel_np(S):
    a8 = S.makeImageSnapshot().toarray().astype(np.float32) / 255.0          # BGRA premultiplied
    a = a8[..., 3]; rgb = a8[..., [2, 1, 0]] / np.maximum(a[..., None], 1e-4)
    return np.clip(rgb, 0, 1), a
def cel_layers(items, base=None):
    """compose back to front: (rgb, a) pairs or Planes"""
    out = np.zeros((H, W, 3), np.float32) if base is None else base.copy()
    for it in items:
        if hasattr(it, "rgb"): rgb, a = it.rgb, np.clip(it.a, 0, 1)
        else: rgb, a = it
        out = out * (1 - a[..., None]) + rgb * a[..., None]
    return out
def cel_draw(fn):
    S = cel_surface(); c = S.getCanvas(); c.clear(_sk.ColorTRANSPARENT); fn(c); return cel_np(S)

# ---------------------------------------------------------------- sky
GOLD_SKY = ("#8c74a8", "#e8909a", "#ffc88a")       # golden hour: violet top, peach-pink middle, gold at the horizon
GOLD_CLOUD = ("#a87ea8", "#7a5a8c", "#ffd0a0")     # cloud body, its shade underside, the sun-lit top edge
def cloud_cel(c, x, y, s=1.0, col="#ffffff", under="#d8e2f4", seed=1, w=4.5, lit=None):
    r = _rnd.Random(seed)
    p = _sk.Path().addRRect(_sk.RRect.MakeRectXY(_sk.Rect.MakeLTRB(x - 150 * s, y - 30 * s, x + 150 * s, y + 6 * s), 18 * s, 18 * s))
    for i in range(6):
        p = _union(p, _oval(x + (-118 + i * 47 + r.uniform(-10, 10)) * s, y - (26 + r.uniform(0, 42) * math.sin((i + .5) / 6 * math.pi)) * s,
                            (44 + r.uniform(-6, 12)) * s, (38 + r.uniform(-6, 10)) * s))
    inked(c, p, col, w, shade=_sk.Path().addRect(_sk.Rect.MakeLTRB(x - 200 * s, y - 14 * s, x + 200 * s, y + 40 * s)), shade_col=under, soft=1.5,
          hi=_minus(p, _moved(p, -8 * s, 10 * s)) if lit else None, hi_col=lit, grad=0)

def sky_cel(c, top="#5aa6e6", bottom="#ffe2b0", horizon=1000, sun=None, sun_col="#fff4d6", clouds=(), cloud_col="#ffffff", cloud_under="#f0cfc0",
            mid=None, cloud_lit=None, y0=0):
    """sky gradient (top, mid, bottom), a sun with a glow shape, outlined clouds. gold(): the golden-hour preset."""
    mid = mid or _mixh(top, bottom, .45)
    c.drawRect(_sk.Rect.MakeLTRB(0, y0, W, horizon + 40), _sk.Paint(Shader=_sk.GradientShader.MakeLinear(
        points=[(0, y0), (0, horizon)], colors=[_col(top), _col(mid), _col(bottom)], positions=[0, .55, 1])))
    if sun:
        sx, sy, sr = sun
        c.drawCircle(sx, sy, sr * 3.2, _sk.Paint(AntiAlias=True, Shader=_sk.GradientShader.MakeRadial((sx, sy), sr * 3.2,
                     [_col(sun_col, 150), _col(sun_col, 40), _col(sun_col, 0)], [0, .4, 1])))
        c.drawCircle(sx, sy, sr, _fill(sun_col))
    for i, cl in enumerate(clouds):
        cx, cy, cs = cl[:3]
        cloud_cel(c, cx, cy, cs, cloud_col, cloud_under, seed=i + 3, lit=cloud_lit)
def gold(**kw):
    """sky_cel keyword preset for the golden hour"""
    d = dict(top=GOLD_SKY[0], mid=GOLD_SKY[1], bottom=GOLD_SKY[2], sun_col="#fff0c8", cloud_col=GOLD_CLOUD[0], cloud_under=GOLD_CLOUD[1], cloud_lit=GOLD_CLOUD[2])
    d.update(kw); return d
def sun_glow(c, x, y, r, col="#fff0c8", k=1.0):
    """the low sun: a big soft glow shape and a crisp disc (the one soft light shape allowed)"""
    c.drawCircle(x, y, r * 6, _sk.Paint(AntiAlias=True, Shader=_sk.GradientShader.MakeRadial((x, y), r * 6,
                 [_col(col, int(200 * k)), _col(col, int(70 * k)), _col(col, 0)], [0, .35, 1])))
    c.drawCircle(x, y, r, _fill(col))

# ---------------------------------------------------------------- land
def hills_cel(c, y, col, amp=60, seed=1, step=200, w=SET_W):
    r = _rnd.Random(seed); pts = [(-60, y)]; x = -60
    while x < W + 200: x += step * r.uniform(.7, 1.3); pts.append((x, y - r.uniform(0, amp)))
    p = _smooth(pts, False, k=.2); p.lineTo(W + 300, H + 50); p.lineTo(-60, H + 50); p.close()
    inked(c, p, col, w)

def canopy_cel(c, x, y, s, col, seed=1, w=SET_W):
    r = _rnd.Random(seed); cn = _oval(x, y, 120 * s, 90 * s)
    for i in range(7):
        a = i / 7 * 6.283 + r.uniform(-.3, .3); cn = _union(cn, _oval(x + 120 * s * math.cos(a), y + 80 * s * math.sin(a), r.uniform(55, 85) * s, r.uniform(50, 75) * s))
    inked(c, cn, col, w, shade=_minus(cn, _moved(cn, -22 * s, -36 * s)), shade_col=_shade(col, .74))
    for i in range(6):
        lx, ly = x + r.uniform(-130, 100) * s, y + r.uniform(-90, 30) * s
        c.drawPath(_smooth([(lx - 18 * s, ly + 6 * s), (lx, ly - 6 * s), (lx + 18 * s, ly + 6 * s)], False), _stroke(_lite(col, .22), 5 * s))

def trunk_cel(c, x, yb, yt, w, col="#8a6048", seed=1, lw=SET_W, roots=True):
    """an outlined tree trunk from yb up to yt (off the top), slightly tapered and bent, bark lines, roots at the foot"""
    r = _rnd.Random(seed); bend = r.uniform(-.06, .06) * (yb - yt)
    L = [(x - w / 2, yb), (x - w * .45 + bend * .5, (yb + yt) / 2), (x - w * .4 + bend, yt)]
    R_ = [(x + w * .4 + bend, yt), (x + w * .45 + bend * .5, (yb + yt) / 2), (x + w / 2, yb)]
    pts = L + R_
    if roots:
        pts = [(x - w * .95, yb + 6), (x - w * .55, yb - w * .25)] + L[1:] + R_[:-1] + [(x + w * .55, yb - w * .25), (x + w * 1.0, yb + 6)]
    p = _smooth(pts, True, k=.12)
    sh = _poly([(x + w * .12 + bend, yt - 10), (x + w * .6 + bend, yt - 10), (x + w * 1.1, yb + 20), (x + w * .15, yb + 20)])
    inked(c, p, col, lw, shade=sh, shade_col=_shade(col, .7))
    for i in range(int((yb - yt) / 110)):
        yy = yt + 60 + i * 110 + r.uniform(-30, 30); xx = x + r.uniform(-.25, .2) * w + bend * (1 - (yy - yt) / (yb - yt))
        c.drawPath(_smooth([(xx, yy), (xx + r.uniform(-6, 6), yy + 40), (xx + r.uniform(-4, 4), yy + 70)], False), _stroke(_shade(col, .55), 3.2))

def fern_cel(c, base, tip, w=50, col="#4f9a3a", seed=1, lw=4.0):
    r = _rnd.Random(seed); (bx, by), (tx, ty) = base, tip
    mx, my = (bx + tx) / 2 + (ty - by) * .12, (by + ty) / 2
    stem = [(bx, by), (mx, my), (tx, ty)]
    n = 9
    for i in range(1, n):
        t = i / n; px = (1 - t) ** 2 * bx + 2 * (1 - t) * t * mx + t * t * tx; py = (1 - t) ** 2 * by + 2 * (1 - t) * t * my + t * t * ty
        dx, dy = 2 * (1 - t) * (mx - bx) + 2 * t * (tx - mx), 2 * (1 - t) * (my - by) + 2 * t * (ty - my); L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L; ln = w * (1 - t * .75)
        for sgn in (-1, 1):
            ex, ey = px + nx * ln * sgn + dx / L * ln * .35, py + ny * ln * sgn + dy / L * ln * .35
            leaf = _smooth([(px, py), ((px + ex) / 2 + dx / L * ln * .18, (py + ey) / 2 + dy / L * ln * .18), (ex, ey), ((px + ex) / 2 - dx / L * ln * .12, (py + ey) / 2 - dy / L * ln * .12)], True, k=.22)
            inked(c, leaf, col if sgn > 0 else _shade(col, .82), lw * .8)
    c.drawPath(_smooth(stem, False), _stroke(CEL_INK, lw * 1.4)); c.drawPath(_smooth(stem, False), _stroke(_shade(col, .6), lw * .6))

def mushroom_cel(c, x, y, s=1.0, cap="#d8483a", stem="#f2e6cc", lw=SET_W):
    st = _smooth([(x - 16 * s, y), (x - 12 * s, y - 50 * s), (x + 12 * s, y - 50 * s), (x + 18 * s, y)], True, k=.15)
    inked(c, st, stem, lw, shade=_poly([(x + 2 * s, y - 60 * s), (x + 30 * s, y - 60 * s), (x + 30 * s, y + 5), (x + 4 * s, y + 5)]))
    cp = _smooth([(x - 56 * s, y - 42 * s), (x - 40 * s, y - 84 * s), (x, y - 100 * s), (x + 40 * s, y - 84 * s), (x + 56 * s, y - 42 * s), (x, y - 50 * s)], True, k=.18)
    inked(c, cp, cap, lw, shade=_oval(x + 30 * s, y - 50 * s, 50 * s, 20 * s))
    for dx, dy, rr in ((-24, -74, 9), (10, -86, 7), (30, -66, 8), (-6, -60, 6)):
        c.drawPath(_oval(x + dx * s, y + dy * s, rr * s, rr * .8 * s), _fill("#fff6e6")); c.drawPath(_oval(x + dx * s, y + dy * s, rr * s, rr * .8 * s), _stroke(CEL_INK, 2.2))

def tuft_cel(c, x, y, s=1.0, col="#5aa83e", lw=3.6, seed=1, n=5, lean=0.0):
    r = _rnd.Random(seed)
    for i in range(n):
        dx = (i - (n - 1) / 2) * 9 * s; h = r.uniform(26, 52) * s * (1.2 - abs(i - (n - 1) / 2) / n); bend = (r.uniform(-12, 12) + lean * 20) * s
        bl = _smooth([(x + dx - 5 * s, y), (x + dx + bend * .5, y - h * .55), (x + dx + bend, y - h), (x + dx + bend * .4 + 2 * s, y - h * .5), (x + dx + 5 * s, y)], True, k=.15)
        inked(c, bl, col if i % 2 else _shade(col, .8), lw)

def log_cel(c, x0, y0, x1, y1, r=60, col="#8a6048", moss="#6aa840", lw=SET_W):
    ang = math.atan2(y1 - y0, x1 - x0); nx, ny = -math.sin(ang), math.cos(ang)
    body = _poly([(x0 + nx * r, y0 + ny * r), (x1 + nx * r, y1 + ny * r), (x1 - nx * r, y1 - ny * r), (x0 - nx * r, y0 - ny * r)])
    inked(c, body, col, lw, shade=_poly([(x0 + nx * r, y0 + ny * r), (x1 + nx * r, y1 + ny * r), (x1 + nx * r * .2, y1 + ny * r * .2), (x0 + nx * r * .2, y0 + ny * r * .2)]))
    end = _sk.Path().addOval(_sk.Rect.MakeLTRB(x1 - r * .55, y1 - r, x1 + r * .55, y1 + r))
    inked(c, end, "#d8b080", lw); c.drawPath(_oval(x1, y1, r * .3, r * .55), _stroke("#a07850", 3)); c.drawPath(_oval(x1, y1, r * .12, r * .25), _stroke("#a07850", 3))
    mp = _smooth([(x0 + nx * -r * 1.05, y0 - ny * r * 1.05), ((x0 + x1) / 2 - nx * r * 1.25, (y0 + y1) / 2 - ny * r * 1.25), (x1 - r * .3 - nx * r * 1.05, y1 - ny * r * 1.05),
                  (x1 - r * .4 - nx * r * .6, y1 - ny * r * .6), ((x0 + x1) / 2 - nx * r * .7, (y0 + y1) / 2 - ny * r * .55), (x0 - nx * r * .5, y0 - ny * r * .5)], True, k=.2)
    inked(c, mp, moss, lw * .8, shade=_moved(mp, 0, r * .25))

def stone_cel(c, x, y, rx, ry=None, col="#9a8e86", seed=1, lw=SET_W):
    ry = ry or rx * .7; r = _rnd.Random(seed)
    pts = [(x + rx * math.cos(a) * r.uniform(.85, 1.1), y + ry * math.sin(a) * r.uniform(.85, 1.1)) for a in np.linspace(0, 6.283, 9)[:-1]]
    p = _smooth(pts, True, k=.18)
    inked(c, p, col, lw, shade=_oval(x + rx * .35, y + ry * .45, rx * .9, ry * .7), hi=_oval(x - rx * .35, y - ry * .45, rx * .35, ry * .22), hi_col=_lite(col, .35))

def puddle_cel(c, x, y, rx, ry, sky="#a8c8e8", lw=4.0, rim="#6a5a48"):
    p = _smooth([(x + rx * math.cos(a) * (1 + .12 * math.sin(3 * a)), y + ry * math.sin(a)) for a in np.linspace(0, 6.283, 13)[:-1]], True, k=.2)
    inked(c, p, sky, lw, ink=rim, shade=_oval(x, y + ry * .55, rx * 1.1, ry * .6), shade_col=_shade(sky, .8))
    c.drawLine(x - rx * .5, y - ry * .2, x + rx * .15, y - ry * .2, _stroke("#ffffff", 4)); c.drawLine(x + rx * .25, y - ry * .2, x + rx * .4, y - ry * .2, _stroke("#ffffff", 4))

def ground_cel(c, y, near="#6aa040", far="#9cc060", lw=SET_W, patches=10, seed=3):
    p = _sk.Path().addRect(_sk.Rect.MakeLTRB(-20, y, W + 20, H + 20))
    c.drawPath(p, _sk.Paint(AntiAlias=True, Shader=_sk.GradientShader.MakeLinear(points=[(0, y), (0, H)], colors=[_col(far), _col(near)])))
    r = _rnd.Random(seed)
    for i in range(patches):
        yy = y + (H - y) * r.random() ** 1.3; k = .4 + 1.4 * (yy - y) / (H - y); xx = r.uniform(0, W)
        c.drawPath(_oval(xx, yy, 90 * k, 14 * k), _fill(_shade(near, .86)))
    c.drawLine(-20, y, W + 20, y, _stroke(CEL_INK, lw))

def treeline_cel(c, y, col="#6a9a70", seed=2, lw=SET_W, h=(80, 160)):
    r = _rnd.Random(seed); pts = [(-60, y)]; x = -60
    while x < W + 100:
        w = r.uniform(70, 130); hh = r.uniform(*h)
        for a in np.linspace(math.pi, 0, 5): pts.append((x + w / 2 + w / 2 * math.cos(a), y - hh * .6 - hh * .4 * math.sin(a)))
        x += w * .85
    pts += [(W + 60, y), (W + 60, H + 40), (-60, H + 40)]
    inked(c, _poly(pts), col, lw)

# ---------------------------------------------------------------- the pit, illustrated
PIT_BANDS = ["#c99a62", "#b5845a", "#a07458", "#8a6a5e", "#75626a", "#5e5e72", "#4f5a70", "#465468"]
def pit_up_cel(c, cx=540, cy=300, rx=470, ry=150, floor_y=1430, sky=("#58a4e6", "#ffe0b0"), sun=None, clouds=(), bands=PIT_BANDS,
               seed=5, lw=SET_W, crowd_draw=None, floor_col=("#7a6a5c", "#5e5a60"), puddle=(330, 1640, 170, 34), roots=7, stones=26, part="all",
               dense=True, clusters=10, cloud=None):
    """looking up from inside the pit: the sky disc at the top, the wall in strata bands (warm brown at the top to cool teal-violet
    lower), outlined stones and hanging roots, the rim lip with grass tufts, and the floor (mid-tone damp earth with a puddle).
    crowd_draw(c, rim_pts): draws the crowd at the rim BEFORE the lip grass goes over their feet. Returns the opening (cx, cy, rx, ry)."""
    r = _rnd.Random(seed)
    if part == "lip": return _pit_lip(c, cx, cy, rx, ry, lw)
    # the wall: bands as nested ellipses, outermost (lowest, nearest) first; every band outlined
    nb = len(bands)
    for i in reversed(range(nb)):
        t = (i + 1) / nb
        erx = rx + (W * .95 - rx) * t ** 1.1 + 260 * t; ery = ry + (floor_y - cy + 220) * t ** 1.25; ecy = cy + 20 * t
        p = _smooth([(cx + erx * math.cos(a) * (1 + .035 * math.sin(5 * a + i)), ecy + ery * math.sin(a) * (1 + .03 * math.sin(7 * a + i * 2)))
                     for a in np.linspace(0, 6.283, 41)[:-1]], True, k=.17)
        col = bands[i]
        inked(c, p, col, lw * .9)
        if dense: soil_marks(c, p, cx - erx, ecy - ery, cx + erx, ecy + ery, col, n=int(40 + 50 * t), seed=seed * 13 + i, s=.7 + .6 * t)
        c.save(); c.clipPath(p, doAntiAlias=True)
        # the light side (sun side, upper right of each band) a little warmer: one soft core shadow on the far side
        c.drawPath(_oval(cx - erx * .9, ecy + ery * .2, erx * .6, ery * .9), _fill(_shade(col, .8), 255, 30))
        c.restore()
    # stones and roots in the bands
    for i in range(stones):
        a = r.uniform(.15, math.pi - .15); t = r.uniform(.15, .95)
        erx = rx + (W * .95 - rx) * t ** 1.1 + 260 * t; ery = ry + (floor_y - cy + 220) * t ** 1.25
        x = cx + erx * math.cos(a) * r.uniform(.6, 1.0); y = cy + ery * math.sin(a) * r.uniform(.5, .95)
        if y > floor_y - 30: continue
        sz = 10 + 26 * t
        stone_cel(c, x, y, sz, sz * .65, col=_mixh("#a09088", bands[min(nb - 1, int(t * nb))], .35), seed=i, lw=lw * .8)
    for i in range(roots):
        a = r.uniform(.25, math.pi - .25); x0 = cx + rx * 1.02 * math.cos(a) * -1; y0 = cy + ry * math.sin(a) * .9 + 8
        x0 = cx + r.uniform(-1, 1) * rx * .95; y0 = cy + ry * math.sqrt(max(0, 1 - ((x0 - cx) / rx) ** 2)) + 10
        L = r.uniform(120, 300); pts = [(x0, y0), (x0 + r.uniform(-30, 30), y0 + L * .4), (x0 + r.uniform(-50, 50), y0 + L * .75), (x0 + r.uniform(-60, 60), y0 + L)]
        c.drawPath(_smooth(pts, False), _stroke(CEL_INK, 9)); c.drawPath(_smooth(pts, False), _stroke("#7a5440", 5))
        c.drawPath(_smooth([pts[1], (pts[1][0] + r.uniform(-40, 40), pts[1][1] + 50)], False), _stroke(CEL_INK, 5.5))
        c.drawPath(_smooth([pts[1], (pts[1][0] + r.uniform(-40, 40), pts[1][1] + 50)], False), _stroke("#7a5440", 2.5))
    if dense:
        for i in range(clusters):
            a = r.uniform(.1, math.pi - .1); t = r.uniform(.2, .9)
            erx = rx + (W * .95 - rx) * t ** 1.1 + 260 * t; ery = ry + (floor_y - cy + 220) * t ** 1.25
            x = cx + erx * math.cos(a) * r.uniform(.55, .95); y = cy + ery * math.sin(a) * r.uniform(.45, .9)
            if y < floor_y - 40: pebbles(c, x, y, n=r.randint(3, 5), s=.6 + .7 * t, col="#a09088", seed=200 + i, lw=lw * .7)
    # the floor: mid-tone damp earth (never black), stones, a puddle with a reflection line
    fl = _smooth([(-40, floor_y + 30), (260, floor_y - 10), (540, floor_y - 24), (820, floor_y - 8), (W + 40, floor_y + 30), (W + 40, H + 40), (-40, H + 40)], True, k=.15)
    c.drawPath(fl, _sk.Paint(AntiAlias=True, Shader=_sk.GradientShader.MakeLinear(points=[(0, floor_y), (0, H)], colors=[_col(floor_col[0]), _col(floor_col[1])])))
    c.drawPath(fl, _stroke(CEL_INK, lw))
    for i in range(10):
        x = r.uniform(30, W - 30); y = floor_y + 40 + (H - floor_y - 60) * r.random() ** 1.4; s = .5 + (y - floor_y) / (H - floor_y)
        stone_cel(c, x, y, 22 * s, 14 * s, col="#8a7e7a", seed=40 + i, lw=lw * .8)
    if dense:
        soil_marks(c, fl, 0, floor_y, W, H, floor_col[0], n=90, seed=seed + 77, s=1.2)
        for i in range(5): pebbles(c, r.uniform(60, W - 60), r.uniform(floor_y + 80, H - 60), n=4, s=1.2, col="#8a7e7a", seed=300 + i, lw=lw * .8)
    if puddle: puddle_cel(c, *puddle, sky=_mixh(sky[-1], "#ffffff", .1))
    # the sky disc and the crowd at the rim
    op = _oval(cx, cy, rx, ry)
    c.save(); c.clipPath(op, doAntiAlias=True)
    c.drawRect(_sk.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry), _sk.Paint(Shader=_sk.GradientShader.MakeLinear(
        points=[(0, cy - ry), (0, cy + ry)], colors=[_col(k) for k in sky])))
    if sun:
        sx, sy, sr = sun
        c.drawCircle(sx, sy, sr * 2.6, _sk.Paint(AntiAlias=True, Shader=_sk.GradientShader.MakeRadial((sx, sy), sr * 2.6, [_col("#fff4d6", 160), _col("#fff4d6", 0)], [0, 1])))
        c.drawCircle(sx, sy, sr, _fill("#fff4d6"))
    ccol = cloud or (GOLD_CLOUD if len(sky) > 2 else ("#ffffff", "#f0d4c8", None))
    for i, cl in enumerate(clouds): cloud_cel(c, cl[0], cl[1], cl[2], ccol[0], ccol[1], seed=i + 11, w=3.5, lit=ccol[2])
    c.restore()
    rim_pts = [(cx + rx * math.cos(a), cy + ry * math.sin(a)) for a in np.linspace(math.pi, 2 * math.pi, 40)]
    if crowd_draw: crowd_draw(c, rim_pts)
    if part == "all": _pit_lip(c, cx, cy, rx, ry, lw)
    return (cx, cy, rx, ry)

def _pit_lip(c, cx, cy, rx, ry, lw):
    # the lip: a dark-green turf ring with grass tufts hanging over the edge, ink
    op = _oval(cx, cy, rx, ry)
    lip = _minus(_oval(cx, cy, rx + 34, ry + 22), _oval(cx, cy, rx, ry))
    inked(c, lip, "#5a8a3a", lw, shade=_moved(_oval(cx, cy, rx + 34, ry + 22), 0, 24), shade_col="#3e6a34")
    c.drawPath(op, _stroke(CEL_INK, lw))
    for i, a in enumerate(np.linspace(0, 6.283, 34)[:-1]):
        x = cx + (rx + 6) * math.cos(a); y = cy + (ry + 4) * math.sin(a)
        tuft_cel(c, x, y + 8, .8 + .3 * math.sin(a * 3), "#6ab040", lw=3.2, seed=i, n=4)
    return (cx, cy, rx, ry)

PALS = {   # sky (top, mid, bottom), cloud (body, shade, lit edge), rim light, far hills, far trees: the story sun sinks shot by shot
    12: (("#8fa8dc", "#f2b8a8", "#ffe4b0"), ("#b8a8c8", "#8a7aa0", "#fff0d0"), "#ffd890", "#a8b0b8", "#8a9a8a"),
    11: (("#8c9ad0", "#f0a8a0", "#ffd8a0"), ("#b09cc0", "#86709a", "#ffe8c8"), "#ffd080", "#a8a0b0", "#8a908a"),
    10: (("#8a88c0", "#ec9c9c", "#ffd096"), ("#a88cb4", "#7e6494", "#ffdcb0"), "#ffc878", "#a894a8", "#8a8686"),
    9:  (("#8c74a8", "#e8909a", "#ffc88a"), ("#a87ea8", "#7a5a8c", "#ffd0a0"), "#ffc070", "#b08aa0", "#8a7a8a"),
    6:  (("#6a5090", "#e0707a", "#ff9a5a"), ("#9a6a9a", "#6a4a7a", "#ffb890"), "#ffa060", "#a07090", "#7a6080"),
    5:  (("#5a4488", "#d0607a", "#ff8040"), ("#8a5a90", "#5e3e72", "#ffa070"), "#ff9050", "#906088", "#6a5078"),
    "cold":    (("#4e5e80", "#7e8ea8", "#b4c0d0"), ("#8a96aa", "#5e6a80", "#d0dae6"), "#d0e0f4", "#7a8698", "#6a7686"),
    "stadium": (("#c0704a", "#ffa850", "#ffe8a0"), ("#e89a70", "#b06a50", "#fff4c8"), "#ffe080", "#d0906a", "#a87a5a"),
}
def pal(sun):
    """(sky3, cloud3, rim, hills, trees) for a sun value (12 high gold ... 5 red, 'cold', 'stadium')"""
    if sun in PALS: return PALS[sun]
    ks = [k for k in PALS if isinstance(k, int)]
    return PALS[min(ks, key=lambda k: abs(k - sun))]

def rim_below_cel(c, lip_y=1480, sky=None, sun=(860, 1180, 50), clouds=((260, 260, .8), (800, 420, .55), (520, 150, .45)),
                  bands=PIT_BANDS, seed=8, lw=SET_W, part="all", far=True, P=None, ground_top=None, ferns=0):
    """the rim seen from just inside the pit (a low camera) or at the crowd's height (ground_top < lip_y: a moss ledge from
    ground_top to the lip, with tufts and ferns): golden-hour sky with outlined clouds and a sun glow, far hills and treeline,
    then the pit's top wall bands from lip_y down (soil marks, pebble clusters, roots) and the turf lip.
    P: a pal() tuple (default: pal(9)). part="back": sky + far land (+ ledge); part="front": the lip + wall only (over the crowd's feet)."""
    r = _rnd.Random(seed)
    P = P or pal(9)
    hz = ground_top if ground_top is not None else lip_y
    if part in ("all", "back"):
        sk = sky or P[0]
        sky_cel(c, top=sk[0], mid=sk[1], bottom=sk[-1], horizon=hz, sun=sun, clouds=clouds, cloud_col=P[1][0], cloud_under=P[1][1], cloud_lit=P[1][2],
                sun_col="#fff0c8")
        if sun: sun_glow(c, *sun)
        if far:
            hills_cel(c, hz - 120, P[3], amp=70, seed=seed + 1, step=280, w=lw * .8)
            treeline_cel(c, hz - 20, col=P[4], seed=seed + 2, lw=lw * .85, h=(70, 140))
        if ground_top is not None and ground_top < lip_y:
            gp = _sk.Path().addRect(_sk.Rect.MakeLTRB(-20, ground_top, W + 20, lip_y + 40))
            c.drawPath(gp, _sk.Paint(AntiAlias=True, Shader=_sk.GradientShader.MakeLinear(points=[(0, ground_top), (0, lip_y)],
                       colors=[_col(_mixh("#8aa858", P[3], .35)), _col("#5a8a38")])))
            c.drawLine(-20, ground_top, W + 20, ground_top, _stroke(CEL_INK, lw))
            soil_marks(c, gp, 0, ground_top, W, lip_y, "#6a9a40", n=int((lip_y - ground_top) / 4), seed=seed + 9, s=.6 + (lip_y - ground_top) / 900)
            rr = _rnd.Random(seed + 3)
            for i in range(int(W / 70)):
                yy = ground_top + (lip_y - ground_top) * rr.random() ** .8
                tuft_cel(c, rr.uniform(0, W), yy, .5 + 1.0 * (yy - ground_top) / max(1, lip_y - ground_top), "#5aa83e", seed=i + 50, n=5)
            for i in range(ferns):
                bx = rr.uniform(-40, W + 40); by = lip_y - rr.uniform(0, 40)
                fern_cel(c, (bx, by), (bx + rr.uniform(-160, 160), by - rr.uniform(240, 420)), w=rr.uniform(70, 110), col=rr.choice(("#3f8a34", "#4f9a3a", "#357a30")), seed=i + 20, lw=5)
    if part in ("all", "front"):
        ys = [lip_y, lip_y + 150, lip_y + 300, H + 40]
        for i in range(3):
            y0, y1 = ys[i], ys[i + 1]
            pts = [(-40, y0)] + [(x, y0 + 10 * math.sin(x / 140 + i * 2 + seed)) for x in range(0, W + 80, 90)] + [(W + 40, y0), (W + 40, H + 40), (-40, H + 40)]
            p = _smooth(pts, True, k=.12)
            inked(c, p, bands[i], lw * .9, shade=_sk.Path().addRect(_sk.Rect.MakeLTRB(-40, y0 + (y1 - y0) * .55, W + 40, H + 40)), shade_col=_shade(bands[i], .86))
            soil_marks(c, p, 0, y0, W, min(H, y1 + 20), bands[i], n=70, seed=seed * 5 + i, s=1.1)
        for i in range(7):
            pebbles(c, r.uniform(40, W - 40), lip_y + r.uniform(70, H - lip_y - 30), n=r.randint(3, 5), s=1.2, col="#a09088", seed=60 + i, lw=lw * .8)
        for i in range(4):
            x0 = r.uniform(60, W - 60); y0 = lip_y + 30; L = r.uniform(160, 320)
            root_cel(c, [(x0, y0), (x0 + r.uniform(-30, 30), y0 + L * .4), (x0 + r.uniform(-50, 50), y0 + L * .75), (x0 + r.uniform(-60, 60), y0 + L)],
                     w=r.uniform(9, 14), seed=i + 3, lw=lw * .8)
        top = [(x, lip_y - 18 + 6 * math.sin(x / 70 + seed)) for x in range(-40, W + 80, 60)]
        bot = [(x, lip_y + 26 + r.uniform(-8, 14)) for x in range(W + 40, -80, -45)]
        turf = _smooth(top + bot, True, k=.14)
        inked(c, turf, "#5a8a3a", lw, shade=_sk.Path().addRect(_sk.Rect.MakeLTRB(-40, lip_y + 8, W + 40, lip_y + 60)), shade_col="#3e6a34")
        grass_band(c, lip_y - 8, s=1.15, col="#6ab040", seed=seed + 40, step=40)

# ---------------------------------------------------------------- v3b texture: still sharp, every mark drawn
def soil_marks(c, clip, x0, y0, x1, y1, col, n=60, seed=1, s=1.0):
    """drawn soil texture inside a band: short dark dashes and ticks, small light flecks, all crisp"""
    r = _rnd.Random(seed); c.save(); c.clipPath(clip, doAntiAlias=True)
    dk = _shade(col, .66); lt = _lite(col, .22)
    for i in range(n):
        x = r.uniform(x0, x1); y = r.uniform(y0, y1); L = r.uniform(10, 28) * s; a = r.uniform(-.35, .35)
        c.drawLine(x, y, x + L * math.cos(a), y + L * math.sin(a), _stroke(dk, r.uniform(2.2, 3.4) * s))
        if i % 3 == 0:
            c.drawCircle(x + r.uniform(-30, 30) * s, y + r.uniform(-14, 14) * s, r.uniform(2, 3.5) * s, _fill(lt))
    c.restore()

def pebbles(c, x, y, n=4, s=1.0, col="#a09088", seed=1, lw=3.5):
    """a cluster of small outlined pebbles, the biggest first"""
    r = _rnd.Random(seed)
    for i in range(n):
        rr = (16 - i * 2.2) * s * r.uniform(.8, 1.2)
        stone_cel(c, x + r.uniform(-28, 28) * s, y + r.uniform(-10, 10) * s, rr, rr * .7, col=_mixh(col, "#ffffff" if i % 2 else "#3a3050", .12), seed=seed * 7 + i, lw=lw)

def root_cel(c, pts, w=16, col="#7a5440", lw=SET_W, twigs=3, seed=1):
    """a thick outlined root (a tapered tube along pts) with a few thin twigs"""
    r = _rnd.Random(seed)
    path = _smooth(pts, False)
    c.drawPath(path, _stroke(CEL_INK, w + lw * 2)); c.drawPath(path, _stroke(col, w))
    c.drawPath(path, _stroke(_lite(col, .25), max(1.5, w * .22)))
    for i in range(twigs):
        k = r.randint(1, len(pts) - 1); (x, y) = pts[k]; L = r.uniform(40, 90) * w / 16; a = r.uniform(.6, 2.5)
        tw = _smooth([(x, y), (x + math.cos(a) * L * .5 + r.uniform(-10, 10), y + math.sin(a) * L * .5), (x + math.cos(a) * L, y + math.sin(a) * L)], False)
        c.drawPath(tw, _stroke(CEL_INK, w * .35 + lw)); c.drawPath(tw, _stroke(col, w * .35))

def leaves_cel(c, x, y, s=1.0, ang=0.0, col="#3f8a34", n=5, seed=1, lw=SET_W):
    """a spray of big outlined leaves from (x, y), fanning about the angle ang (degrees, 0 = right, -90 = up): frame-edge foreground"""
    r = _rnd.Random(seed)
    for i in range(n):
        a = math.radians(ang + (i - (n - 1) / 2) * 24 + r.uniform(-8, 8)); L = r.uniform(150, 230) * s; wd = L * .26
        ex, ey = x + math.cos(a) * L, y + math.sin(a) * L; nx, ny = -math.sin(a), math.cos(a)
        mx, my = x + math.cos(a) * L * .5, y + math.sin(a) * L * .5
        leaf = _smooth([(x, y), (mx + nx * wd, my + ny * wd), (ex, ey), (mx - nx * wd, my - ny * wd)], True, k=.2)
        cc = col if i % 2 else _shade(col, .84)
        inked(c, leaf, cc, lw, shade=_minus(leaf, _moved(leaf, nx * wd * .5, ny * wd * .5)), shade_col=_shade(cc, .72))
        c.drawPath(_smooth([(x, y), (mx, my), (ex - math.cos(a) * L * .1, ey - math.sin(a) * L * .1)], False), _stroke(_shade(cc, .6), 2.5))

def grass_band(c, y, x0=-20, x1=None, s=1.0, col="#5aa83e", seed=1, step=46):
    """a row of tufts along y"""
    x1 = W + 20 if x1 is None else x1; r = _rnd.Random(seed); x = x0
    while x < x1:
        tuft_cel(c, x, y + r.uniform(-6, 6), s * r.uniform(.8, 1.25), col, lw=3.6, seed=int(x) + seed, n=r.choice((4, 5, 6)), lean=r.uniform(-.4, .4))
        x += step * s * r.uniform(.7, 1.3)

def figure_light(rgb, a, light=None, rim_col="#ffd890", rim_px=5.0, ink_px=7.0, grad=.22, occl=None):
    """the light layer for a raster figure (people, props): a soft gradient inside the figure along the light, and a rim of
    light just inside the ink on the sun side. Dark pixels (the ink) are left alone. Returns (rgb, a)."""
    import cv2 as _cv
    lx, ly = light or CEL_LIGHT[0]; n = math.hypot(lx, ly) or 1; lx, ly = lx / n, ly / n
    m = a > .5
    if not m.any(): return rgb, a
    ys, xs = np.nonzero(m); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; R = max(x1 - x0, y1 - y0) / 2 + 1
    t = np.clip(((xx - cx) * lx + (yy - cy) * ly) / R, -1, 1)                   # +1 toward the light
    sub = rgb[y0:y1, x0:x1].copy(); lum = sub.mean(-1)
    keep = (lum > .22)[..., None]
    lite = np.array(D.C("#fff2d8"), np.float32); dark = np.array(D.C("#2a1838"), np.float32)
    up = np.clip(t, 0, 1)[..., None] * grad * .55; dn = np.clip(-t, 0, 1)[..., None] * grad
    sub = np.where(keep, sub * (1 - up - dn) + lite * up + dark * dn, sub)
    # rim: inside the figure, within ink_px..ink_px+rim_px of the edge, on the side facing the light
    am = (a[y0:y1, x0:x1] > .5).astype(np.uint8)
    dist = _cv.distanceTransform(np.pad(am, 2), _cv.DIST_L2, 5)[2:-2, 2:-2]
    sh = int(round(ink_px + rim_px))
    M = np.float32([[1, 0, -lx * sh], [0, 1, -ly * sh]])
    shifted = _cv.warpAffine(np.pad(am, 0), M, (am.shape[1], am.shape[0]), borderValue=0)
    rim = (dist > ink_px * .8) & (dist < ink_px + rim_px) & (shifted == 0) & keep[..., 0]
    rimf = _cv.GaussianBlur(rim.astype(np.float32), (0, 0), .7)[..., None]
    sub = sub * (1 - rimf * .85) + np.array(D.C(rim_col), np.float32) * rimf * .85
    out = rgb.copy(); out[y0:y1, x0:x1] = sub
    return out, a

def contact(c, x, y, rx, ry, k=.5):
    """a contact/occlusion shadow: a flat dark oval with a slightly soft edge where a form meets the ground"""
    c.drawOval(_sk.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry), _sk.Paint(AntiAlias=True, Color=_sk.Color(40, 22, 40, int(255 * k)),
               MaskFilter=_sk.MaskFilter.MakeBlur(_sk.kNormal_BlurStyle, max(2, ry * .25))))


def pit_down_cel(c, rim=(540, 560, 760, 640), floor=(540, 1330, 300, 120), P=None, bands=PIT_BANDS, seed=4, lw=SET_W, part="all"):
    """looking DOWN into the pit from high over its centre: moss ground outside the rim (top corners), the rim as a big ellipse,
    the wall in strata bands narrowing down to the floor (mid-tone earth, a puddle). part="back" / "lip" (the turf ring only)."""
    P = P or pal(9); r = _rnd.Random(seed)
    rx0, ry0, rrx, rry = rim; fx, fy, frx, fry = floor
    if part in ("all", "back"):
        c.drawRect(_sk.Rect.MakeLTRB(0, 0, W, H), _fill("#5a8a38"))
        soil_marks(c, _sk.Path().addRect(_sk.Rect.MakeLTRB(0, 0, W, H)), 0, 0, W, H, "#6a9a40", n=260, seed=seed + 1, s=1.2)
        nb = len(bands)
        for i in range(nb + 1):
            t = i / nb
            cx = rx0 + (fx - rx0) * t; cy = ry0 + (fy - ry0) * t ** .8
            ex = rrx + (frx - rrx) * t ** .7; ey = rry + (fry - rry) * t ** .7
            p = _smooth([(cx + ex * math.cos(a) * (1 + .03 * math.sin(5 * a + i)), cy + ey * math.sin(a) * (1 + .03 * math.sin(7 * a + i)))
                         for a in np.linspace(0, 6.283, 41)[:-1]], True, k=.17)
            col = bands[min(i, nb - 1)] if i < nb else "#7a6a5c"
            inked(c, p, col, lw * .9, shade=_moved(p, ex * .18, 0), shade_col=_shade(col, .82))
            if i < nb: soil_marks(c, p, cx - ex, cy - ey, cx + ex, cy + ey, col, n=40 + i * 6, seed=seed * 11 + i, s=1.0 - .5 * t)
        for i in range(12):
            a = r.uniform(0, 6.283); t = r.uniform(.1, .8)
            cx = rx0 + (fx - rx0) * t; cy = ry0 + (fy - ry0) * t ** .8; ex = rrx + (frx - rrx) * t ** .7; ey = rry + (fry - rry) * t ** .7
            pebbles(c, cx + ex * .85 * math.cos(a), cy + ey * .85 * math.sin(a), n=3, s=1.0 - .5 * t, seed=400 + i, lw=lw * .7)
        puddle_cel(c, fx - frx * .3, fy + fry * .25, frx * .35, fry * .25, sky=_mixh(P[0][-1], "#ffffff", .1))
    if part in ("all", "lip"):
        ring = _minus(_oval(rx0, ry0, rrx + 40, rry + 36), _oval(rx0, ry0, rrx, rry))
        inked(c, ring, "#5a8a38", lw, shade=_minus(_oval(rx0, ry0, rrx + 40, rry + 36), _moved(_oval(rx0, ry0, rrx + 40, rry + 36), 0, -24)), shade_col="#3e6a34")
        c.drawPath(_oval(rx0, ry0, rrx, rry), _stroke(CEL_INK, lw))
        for i, a in enumerate(np.linspace(0, 6.283, 60)[:-1]):
            tuft_cel(c, rx0 + (rrx + 10) * math.cos(a), ry0 + (rry + 8) * math.sin(a) + 6, .9, "#6ab040", lw=3.2, seed=i + 5, n=4)
