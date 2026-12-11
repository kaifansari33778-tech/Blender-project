"""pit_v4.py - the v4 pit: a real perspective shaft (cylinder of strata rings) that ENCLOSES, cel-stepped light from the opening only,
cool dark bottom, wet mud floor, overhanging grass + root lip with hanging roots, outlined golden sky. 3 lookdev frames -> pit_v4_sheet.png"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, skia, cv2
import frog2d as G
from frog2d import fill, stroke, mix, INKP, ell_path

W, H = 1080, 1920
R, D = 3.0, 13.0             # shaft radius, depth (frog sits ~1.3 tall: the walls are 10x frog height)
OUT = "/home/user/Blender-project/video/two_frogs/lookdev/pit_v4_sheet.png"

# ------------------------------------------------------------------ camera
class Cam:
    def __init__(self, pos, tgt, f, cx=W / 2, cy=H / 2):
        self.p = np.array(pos, float); fw = np.array(tgt, float) - self.p; fw /= np.linalg.norm(fw)
        rt = np.cross(np.array([0, 1.0, 0]), fw); rt /= np.linalg.norm(rt); up = np.cross(fw, rt)
        self.M = np.stack([rt, up, fw]); self.f, self.cx, self.cy = f, cx, cy
    def cs(self, P): return self.M @ (np.asarray(P, float) - self.p)
    def pr(self, q): return (self.cx + self.f * q[0] / q[2], self.cy - self.f * q[1] / q[2])
    def P(self, P):
        q = self.cs(P); return self.pr(q) if q[2] > .05 else None
    def scale(self, P): return self.f / max(.05, self.cs(P)[2])
    def poly(self, pts, near=.08):
        """near-clipped screen polygon of a 3D polygon"""
        q = [self.cs(p) for p in pts]; out = []
        for i in range(len(q)):
            a, b = q[i], q[(i + 1) % len(q)]
            ia, ib = a[2] >= near, b[2] >= near
            if ia: out.append(a)
            if ia != ib:
                t = (near - a[2]) / (b[2] - a[2]); out.append(a + (b - a) * t)
        if len(out) < 3: return None
        pth = skia.Path(); s = [self.pr(v) for v in out]; pth.moveTo(*s[0]); [pth.lineTo(*v) for v in s[1:]]; pth.close(); return pth
    def line(self, pts, near=.08):
        """near-clipped polyline as a list of screen runs"""
        runs, cur = [], []
        for p in pts:
            q = self.cs(p)
            if q[2] >= near: cur.append(self.pr(q))
            elif cur: runs.append(cur); cur = []
        if cur: runs.append(cur)
        return runs

def wallp(th, y, r=R): return np.array([r * math.sin(th), y, r * math.cos(th)])

# ------------------------------------------------------------------ palette and cel light
STRATA = [(D - .9, "#4a3224"), (D - 2.6, "#6b4530"), (D - 4.6, "#94603a"), (D - 5.4, "#7c6e62"), (D - 8.0, "#a27048"),
          (D - 9.0, "#6e5a4e"), (D - 10.6, "#8a5a3c"), (D - 11.6, "#6a5450"), (-1, "#7a5238")]        # (bottom of band, colour) from the top down
COOL = "#2e3a6e"
def strata(y):
    for yb, col in STRATA:
        if y > yb: return col
    return STRATA[-1][1]
LEVELS = [.34, .48, .64, .82, 1.0]
def lit(y):
    t = max(0, min(1, y / D)); L = .45 + .6 * t ** 1.3
    return min(LEVELS, key=lambda v: abs(v - L)), t
def wall_col(y):
    L, t = lit(y); col = strata(y)
    c = mix("#000000", col, L) if L < 1 else col
    k = round(((1 - t) ** 1.4) * .55 * 4) / 4          # cool, in steps
    return mix(c, COOL, k)

def ring_ys():
    ys = sorted(set([D] + [b for b, _ in STRATA[:-1]] + list(np.arange(0, D, .35)) + [0.0]), reverse=True)
    return ys

SUN_TH = math.pi           # the far (+z) wall from a camera at -z ... light falls on the wall at angle SUN_TH
def sun_low(th):          # lower edge of the hard light patch on the wall
    c = math.cos(th - SUN_TH)
    return D * (.5 + .38 * (1 - c)) if c > -.1 else D + 1

# ------------------------------------------------------------------ sky
def sky(c, cam, horizon_y=None):
    c.drawRect(skia.Rect.MakeWH(W, H), fill("#f6c445"))
    for k, col in ((.38, "#f8d567"), (.2, "#fbe48c")):
        pass
    # stepped bands are drawn around the sun
    sx, sy = W * .62, H * .1
    for r, col in ((900, "#f7cc52"), (600, "#f9d86c"), (360, "#fbe58e")):
        c.drawCircle(sx, sy, r, fill(col))
    c.drawCircle(sx, sy, 120, fill("#fff3c0")); c.drawCircle(sx, sy, 120, stroke(INKP, 6))
    rnd = random.Random(4)
    for cx_, cy_, w in ((180, 120, 300), (860, 330, 260), (420, 420, 220), (980, 60, 240)):
        pth = skia.Path()
        lobes = [(cx_ + w * (i / 4 - .5), cy_ - w * .12 * math.sin(i / 4 * math.pi) - rnd.uniform(0, w * .06), w * rnd.uniform(.16, .24)) for i in range(5)]
        for x, y, r in lobes: pth.addCircle(x, y, r)
        pth.addRect(skia.Rect.MakeLTRB(cx_ - w * .5, cy_ - w * .05, cx_ + w * .5, cy_ + w * .12))
        pth = skia.Op(pth, skia.Path().addRect(skia.Rect.MakeLTRB(cx_ - w, cy_ + w * .12, cx_ + w, cy_ + w)), skia.PathOp.kDifference_PathOp)
        c.drawPath(pth, fill("#fff1cf")); c.drawPath(pth, stroke(INKP, 5))

# ------------------------------------------------------------------ the shaft
def shaft(c, cam, seed=1, outside=False):
    ys = ring_ys(); N = 120; ths = np.linspace(0, 2 * math.pi, N + 1)
    def vis(th, y0, y1):
        mid = wallp(th, (y0 + y1) / 2, R); n = -np.array([math.sin(th), 0, math.cos(th)])
        return np.dot(n, cam.p - mid) > 0
    # wall rings: one cel colour per band of rings, drawn as strips of quads (seams covered by a hairline of the same colour)
    for i in range(len(ys) - 1):
        y0, y1 = ys[i], ys[i + 1]; col = wall_col((y0 + y1) / 2)
        pth = skia.Path()
        for j in range(N):
            a, b = ths[j], ths[j + 1]
            if not vis((a + b) / 2, y0, y1): continue
            p = cam.poly([wallp(a, y0), wallp(b, y0), wallp(b, y1), wallp(a, y1)])
            if p: pth.addPath(p)
        c.drawPath(pth, fill(col)); c.drawPath(pth, stroke(col, 1.6))
    # the hard light patch from the opening (the light layer: flat warm, hard edged)
    pts = []
    for th in np.linspace(SUN_TH - 1.6, SUN_TH + 1.6, 60):
        pts.append(wallp(th, sun_low(th) if sun_low(th) < D else D - .02))
    for th in np.linspace(SUN_TH + 1.6, SUN_TH - 1.6, 60):
        pts.append(wallp(th, D - .02))
    lp = cam.poly(pts)
    if lp:
        c.save(); c.clipPath(lp, doAntiAlias=True)
        c.drawPaint(skia.Paint(Color=skia.Color(255, 196, 92, 92), BlendMode=skia.BlendMode.kScreen))
        c.restore()
        c.drawPath(lp, stroke(mix("#ffd27a", "#6b4530", .3), 3))
    # strata ink lines, wet seams and cracks
    rnd = random.Random(seed)
    for yb, _ in STRATA[:-1]:
        wob = [wallp(th, yb + .08 * math.sin(th * 5 + yb), R) for th in np.linspace(0, 2 * math.pi, 240)]
        for run in cam.line(wob):
            pp = skia.Path(); pp.moveTo(*run[0]); [pp.lineTo(*q) for q in run[1:]]
            c.drawPath(pp, stroke(INKP, 3.2))
    def wall_ok(th, y): return np.dot(-np.array([math.sin(th), 0, math.cos(th)]), cam.p - wallp(th, y)) > .2
    # stones, pebbles, root ends set into the wall
    for i in range(260):
        th = rnd.uniform(0, 2 * math.pi); y = rnd.uniform(.3, D - .4)
        if not wall_ok(th, y): continue
        P = wallp(th, y, R - .02); q = cam.cs(P)
        if q[2] < .9: continue
        x0, y0 = cam.pr(q); s = cam.f / q[2]
        n = -np.array([math.sin(th), 0, math.cos(th)]); v = cam.p - P; v /= np.linalg.norm(v); fz = max(.25, abs(np.dot(n, v)))
        kind = rnd.random()
        base = wall_col(y)
        if kind < .55:
            r = min(rnd.uniform(.08, .22) * s, 110)
            tx = cam.pr(cam.cs(P + np.array([math.cos(th), 0, -math.sin(th)]) * .1))
            ang = math.degrees(math.atan2(tx[1] - y0, tx[0] - x0))
            sp = ell_path(x0, y0, r, r * fz * .8 + r * .2 * fz, ang)
            stc = mix(base, "#c8b8a8", .35)
            c.drawPath(sp, fill(stc))
            c.save(); c.clipPath(sp, doAntiAlias=True); mv = skia.Path(sp); mv.offset(-r * .3, -r * .35)
            d = skia.Op(sp, mv, skia.PathOp.kDifference_PathOp)
            if d: c.drawPath(d, fill(mix(stc, COOL, .45)))
            c.restore(); c.drawPath(sp, stroke(INKP, max(1.5, min(5, r * .12))))
        elif kind < .8:
            r = rnd.uniform(.04, .07) * s
            c.drawCircle(x0, y0, r, fill(mix(base, "#000000", .35))); c.drawCircle(x0, y0, r * .55, fill(mix(base, "#e6c49a", .4)))
            c.drawCircle(x0, y0, r, stroke(INKP, max(1.2, r * .25)))
        else:
            w = rnd.uniform(.15, .45) * s
            c.drawLine(x0 - w / 2, y0, x0 + w / 2, y0 + rnd.uniform(-.05, .05) * s, stroke(mix(base, "#000000", .5), max(1.5, .025 * s)))
    # wet drips near the bottom (cool glints)
    for i in range(0):
        th = rnd.uniform(0, 2 * math.pi); y = rnd.uniform(.2, 3.5)
        if not wall_ok(th, y) or cam.cs(wallp(th, y))[2] < 3.0: continue
        runs = cam.line([wallp(th, y + .25 - t * .25, R - .01) for t in np.linspace(0, 1, 6)])
        for run in runs:
            pp = skia.Path(); pp.moveTo(*run[0]); [pp.lineTo(*q) for q in run[1:]]
            s = cam.scale(wallp(th, y)); c.drawPath(pp, stroke("#7d8fb8", max(1.5, .03 * s)))

def floor(c, cam, seed=2):
    rnd = random.Random(seed)
    pts = [wallp(th, 0, R) for th in np.linspace(0, 2 * math.pi, 120)]
    fp = cam.poly(pts)
    if not fp: return
    c.drawPath(fp, fill("#3a2e34"))
    c.save(); c.clipPath(fp, doAntiAlias=True)
    # the light from the opening reaching the floor (one hard pool)
    pool = cam.poly([np.array([1.0 + 1.6 * math.cos(t), 0, -.6 + 1.2 * math.sin(t)]) for t in np.linspace(0, 2 * math.pi, 60)])
    if pool: c.drawPath(pool, fill("#5a4640"))
    # mud rings
    for i in range(14):
        cx_, cz = rnd.uniform(-2, 2), rnd.uniform(-2, 2); r0 = rnd.uniform(.2, .55)
        for k in range(rnd.randint(1, 3)):
            rp = cam.poly([np.array([cx_ + (r0 + k * .12) * math.cos(t), .005, cz + (r0 + k * .12) * .9 * math.sin(t)]) for t in np.linspace(0, 2 * math.pi, 40)])
            if rp: c.drawPath(rp, stroke("#2a2028", max(1.5, cam.scale((cx_, 0, cz)) * .018)))
    # the puddle, reflecting the golden opening
    pu = cam.poly([np.array([-.9 + 1.25 * math.cos(t) * (1 + .12 * math.sin(3 * t)), .01, .9 + .8 * math.sin(t)]) for t in np.linspace(0, 2 * math.pi, 60)])
    if pu:
        c.drawPath(pu, fill("#3e5884"))
        c.save(); c.clipPath(pu, doAntiAlias=True)
        gl = cam.poly([np.array([-.7 + .55 * math.cos(t), .012, 1.0 + .3 * math.sin(t)]) for t in np.linspace(0, 2 * math.pi, 30)])
        if gl: c.drawPath(gl, fill("#f2c450"))
        for k in range(3):
            st = cam.line([np.array([-1.6 + k * .3 + t, .013, .5 + k * .35]) for t in np.linspace(0, .7, 6)])
            for run in st:
                pp = skia.Path(); pp.moveTo(*run[0]); [pp.lineTo(*q) for q in run[1:]]; c.drawPath(pp, stroke("#9fb8e6", 4))
        c.restore(); c.drawPath(pu, stroke(INKP, 4))
    c.restore()
    # fallen leaves
    for i in range(16):
        x, z = rnd.uniform(-2.6, 2.6), rnd.uniform(-2.6, 2.6)
        if x * x + z * z > (R - .25) ** 2: continue
        a = rnd.uniform(0, 6.3); L = rnd.uniform(.22, .36)
        d = np.array([math.cos(a), 0, math.sin(a)]); n = np.array([-math.sin(a), 0, math.cos(a)])
        P0 = np.array([x, .02, z])
        lp = cam.poly([P0 - d * L, P0 - d * L * .2 + n * L * .38, P0 + d * L, P0 - d * L * .2 - n * L * .38])
        if not lp: continue
        col = rnd.choice(["#e0902c", "#c8642a", "#d8b03c", "#9a5a2a"])
        c.drawPath(lp, fill(col)); c.drawPath(lp, stroke(INKP, max(1.5, cam.scale(P0) * .02)))
        for run in cam.line([P0 - d * L * .9, P0 + d * L * .9]):
            c.drawLine(*run[0], *run[-1], stroke(mix(col, "#2a1d1f", .5), max(1, cam.scale(P0) * .012)))
    c.drawPath(fp, stroke(INKP, 3))

def lip(c, cam, seed=3, front_only=False, roots=True, tufts=True, band=True):
    """the overhanging grass + root lip around the opening, and roots hanging down the wall"""
    rnd = random.Random(seed)
    def side_ok(th): return np.dot(-np.array([math.sin(th), 0, math.cos(th)]), cam.p - wallp(th, D - 1.5)) > 0
    # the overhang: a dark soil band jutting in (y D .. D-.5, radius R .. R-.35)
    out = [wallp(th, D + .05, R - .38 - .1 * math.sin(th * 7)) for th in np.linspace(0, 2 * math.pi, 180)]
    if roots:
        for i in range(46):
            th = rnd.uniform(0, 2 * math.pi)
            if not side_ok(th): continue
            L = rnd.uniform(.8, 3.6); pts = []
            for t in np.linspace(0, 1, 14):
                r_ = R - .25 - .15 * math.sin(t * 3) * (1 - t)
                pts.append(wallp(th + .06 * math.sin(t * 6 + i), D - .1 - t * L, r_))
            for run in cam.line(pts):
                if len(run) < 2: continue
                w = max(2.0, cam.scale(pts[0]) * rnd.uniform(.03, .06))
                pp = skia.Path(); pp.moveTo(*run[0]); [pp.lineTo(*q) for q in run[1:]]
                c.drawPath(pp, stroke(INKP, w + 4)); c.drawPath(pp, stroke(rnd.choice(["#8a6040", "#a47a50", "#6e4a34"]), w))
                # little side rootlets
                if len(run) > 6:
                    q = run[len(run) // 2]; c.drawLine(q[0], q[1], q[0] + w * 3, q[1] + w * 2.5, stroke(INKP, max(1.5, w * .4)))
    # the lip band (soil + grass mat) as a ring between two circles
    band_o = [wallp(th, D, R + .02) for th in np.linspace(0, 2 * math.pi, 180)]
    band_i = [wallp(th, D - .45, R - .32 - .08 * math.sin(th * 9)) for th in np.linspace(0, 2 * math.pi, 180)]
    for j in range(179 if band else 0):
        th = j / 179 * 2 * math.pi
        p = cam.poly([band_o[j], band_o[j + 1], band_i[j + 1], band_i[j]])
        if p: c.drawPath(p, fill("#3a2a20")); c.drawPath(p, stroke("#3a2a20", 1.5))
    top_i = [wallp(th, D + .02, R - .34 - .08 * math.sin(th * 9)) for th in np.linspace(0, 2 * math.pi, 180)]
    for j in range(179 if band else 0):
        p = cam.poly([band_o[j], band_o[j + 1], top_i[j + 1], top_i[j]])
        if p: c.drawPath(p, fill("#4f8a2c")); c.drawPath(p, stroke("#4f8a2c", 1.5))
    for run in (cam.line(band_i) if band else []):
        pp = skia.Path(); pp.moveTo(*run[0]); [pp.lineTo(*q) for q in run[1:]]; c.drawPath(pp, stroke(INKP, 4))
    if tufts:
        for i in range(260):
            th = rnd.uniform(0, 2 * math.pi); r_ = R - .3 - rnd.uniform(0, .12)
            base = wallp(th, D + .02, r_); q = cam.cs(base)
            if q[2] < .3: continue
            s = cam.f / q[2]; x0, y0 = cam.pr(q)
            inward = cam.pr(cam.cs(wallp(th, D - .25, r_ - .45)))
            dx, dy = inward[0] - x0, inward[1] - y0; n = math.hypot(dx, dy) + 1e-6; dx, dy = dx / n, dy / n
            up = cam.pr(cam.cs(base + np.array([0, .4, 0]))); ux, uy = up[0] - x0, up[1] - y0; un = math.hypot(ux, uy) + 1e-6
            L = rnd.uniform(.25, .55) * s; bend = rnd.uniform(.3, .9)
            tx, ty = x0 + (ux / un * (1 - bend) + dx * bend) * L, y0 + (uy / un * (1 - bend) + dy * bend) * L
            w = max(4.0, .07 * s)
            bl = skia.Path(); bl.moveTo(x0 - w / 2, y0); bl.quadTo((x0 + tx) / 2 - w * .3, (y0 + ty) / 2, tx, ty); bl.quadTo((x0 + tx) / 2 + w * .3, (y0 + ty) / 2, x0 + w / 2, y0); bl.close()
            col = rnd.choice(["#6cb03a", "#4f8a2c", "#8cc44a", "#3e7426"])
            c.drawPath(bl, fill(col)); c.drawPath(bl, stroke(INKP, max(1.5, w * .22)))

def ground_out(c, cam):
    """the meadow around the hole (seen from above), with the hole cut out"""
    big = skia.Path(); big.addRect(skia.Rect.MakeWH(W, H))
    hole = cam.poly([wallp(th, D, R) for th in np.linspace(0, 2 * math.pi, 160)])
    g = skia.Op(big, hole, skia.PathOp.kDifference_PathOp) if hole else big
    c.save(); c.clipPath(g, doAntiAlias=True)
    c.drawPaint(fill("#7cb440"))
    for r, col in ((5.5, "#6aa43a"), (4.2, "#5a9434")):
        p = cam.poly([np.array([r * math.sin(t), D, r * math.cos(t)]) for t in np.linspace(0, 2 * math.pi, 80)])
        if p: c.drawPath(p, fill(col))
    rnd = random.Random(9)
    for i in range(160):
        x, z = rnd.uniform(-9, 9), rnd.uniform(-9, 9)
        if x * x + z * z < (R + .2) ** 2: continue
        P = np.array([x, D, z]); q = cam.cs(P)
        if q[2] < .5: continue
        s = cam.f / q[2]; x0, y0 = cam.pr(q)
        for k in range(3):
            a = -math.pi / 2 + (k - 1) * .45
            c.drawLine(x0, y0, x0 + math.cos(a) * .25 * s, y0 + math.sin(a) * .25 * s, stroke("#3e7426", max(2, .04 * s)))
    c.restore()

def contact(c, x, y, rx, k=.5):
    c.drawOval(skia.Rect.MakeLTRB(x - rx, y - rx * .2, x + rx, y + rx * .2), skia.Paint(AntiAlias=True, Color=skia.Color(16, 12, 26, int(255 * k))))

def cool_frog(c, fn):
    """draw a frog, then lay the pit's cool bottom light over him (flat, multiplied), and a warm rim from above"""
    layer = skia.Surface(W, H); lc = layer.getCanvas(); lc.clear(skia.Color(0, 0, 0, 0)); info = fn(lc)
    img = layer.makeImageSnapshot()
    c.drawImage(img, 0, 0)
    return info, img

def tint(c, img, col, alpha, mode=skia.BlendMode.kMultiply):
    """a flat colour over a sprite's own pixels only"""
    s = skia.Surface(W, H); k = s.getCanvas(); k.clear(skia.Color(0, 0, 0, 0)); k.drawImage(img, 0, 0)
    k.drawPaint(skia.Paint(Color=G.C(col, alpha), BlendMode=skia.BlendMode.kSrcATop))
    c.drawImage(s.makeImageSnapshot(), 0, 0, skia.SamplingOptions(), skia.Paint(BlendMode=mode))

# ------------------------------------------------------------------ the three frames
def frame1():
    S = skia.Surface(W, H); c = S.getCanvas()
    cam = Cam((0, .55, -2.65), (0, 6.2, 1.9), 640)
    sky(c, cam); shaft(c, cam); floor(c, cam); lip(c, cam)
    # the frogs, chest-up, big; bottom of the pit is cool, the warm light only on their tops
    contact(c, 300, 1910, 330); contact(c, 760, 1930, 380)
    def f1(k): return G.draw_frog(k, 290, 2090, 520, "frog1", "sit", yaw=24, pitch=-4, face=G.face_of("tired", look=(.4, .5)))
    def f2(k): return G.draw_frog(k, 760, 2200, 600, "frog2", "sit", yaw=-20, pitch=-4, face=G.face_of("determined", look=(-.1, .9)))
    for fn in (f1, f2):
        info, img = cool_frog(c, fn)
        tint(c, img, "#8a94c8", 70)
    return S

def frame2():
    S = skia.Surface(W, H); c = S.getCanvas()
    cam = Cam((0, .9, -2.4), (0, 6.5, 3.0), 820, cy=H * .62)
    sky(c, cam); shaft(c, cam, seed=5); lip(c, cam, seed=6, tufts=False)
    # the crowd leaning over the far rim, faces down at us
    crowd = [("c5", -1.25, "pity", 0), ("c3", -.7, "cheer", 0), ("c1", 0.0, "shout", 1.2), ("c4", .7, "jeer", 0), ("c6", 1.25, "smug", 0)]
    items = []
    for k, th, fc, sac in crowd:
        P = wallp(th, D + .05, R - .15)
        q = cam.cs(P); x0, y0 = cam.pr(q); s = cam.f / q[2] * (3.1 if k == "c1" else 2.1)
        yaw = -math.degrees(th) * .18
        items.append((k, x0, y0, s, yaw, fc, sac))
    for k, x0, y0, s, yaw, fc, sac in sorted(items, key=lambda t: t[0] == "c1"):
        G.draw_frog(c, x0, y0 + s * .25, s, k, "lean", yaw=yaw, pitch=-8, face=G.face_of(fc, look=(0, -.9)), sac=sac)
    lip(c, cam, seed=6, roots=False, band=False)
    # frog 2's head at the bottom, looking up
    info, img = cool_frog(c, lambda k: G.draw_frog(k, 610, 2180, 640, "frog2", "sit", yaw=-30, pitch=-22, face=G.face_of("look_up", look=(-.2, 1.0))))
    tint(c, img, "#8a94c8", 60)
    return S

def frame3():
    S = skia.Surface(W, H); c = S.getCanvas(); c.clear(skia.Color(0, 0, 0))
    cam = Cam((0, D + 9.5, -3.7), (0, 0, .6), 1250, cy=H * .46)
    shaft(c, cam, seed=7); floor(c, cam, seed=8)
    # the two small frogs at the bottom
    for k, x, z, fc, yw in (("frog1", -.65, .1, "hopeless", 20), ("frog2", .7, .3, "look_up", -15)):
        P = np.array([x, 0, z]); q = cam.cs(P); x0, y0 = cam.pr(q); s = cam.f / q[2]
        contact(c, x0, y0, s * .55, .55)
        info, img = cool_frog(c, lambda kk: G.draw_frog(kk, x0, y0, s, k, "sit", yaw=yw, pitch=40, face=G.face_of(fc, look=(0, .9))))
        tint(c, img, "#6a74b0", 90)
    ground_out(c, cam); lip(c, cam, seed=9)
    # the crowd heads in the foreground at the near rim, backs to us, looking down in
    P3 = wallp(0.25, D, R); q = cam.cs(P3); x0, y0 = cam.pr(q)
    G.draw_frog(c, x0 + 40, y0 + 30, cam.f / q[2] * 1.9, "c3", "lean", yaw=-15, pitch=50, face=G.face_of("jeer", look=(0, -.9)))
    G.draw_frog(c, 1010, 1930, 380, "c4", "lean", yaw=-62, pitch=40, face=G.face_of("jeer", look=(-.6, -.6)))
    G.draw_frog(c, 150, 1990, 470, "c1", "lean", yaw=58, pitch=40, face=G.face_of("shout", look=(.6, -.6)), sac=1.1)
    return S

def run():
    ims = []
    for i, fn in enumerate((frame1, frame2, frame3)):
        img = fn().makeImageSnapshot().toarray()[..., :3].copy()
        cv2.imwrite("/tmp/claude-0/s/731341091777/scratchpad/pit_f%d.png" % (i + 1), img); ims.append(img)
    gap = np.full((H, 24, 3), (182, 200, 218), np.uint8)
    sheet = np.concatenate([ims[0], gap, ims[1], gap, ims[2]], 1)
    cv2.imwrite(OUT, sheet)
    cv2.imwrite("/tmp/claude-0/s/731341091777/scratchpad/pit_small.jpg", cv2.resize(sheet, (sheet.shape[1] // 2, H // 2), interpolation=cv2.INTER_AREA))
    print(OUT, sheet.shape)

if __name__ == "__main__":
    run()
