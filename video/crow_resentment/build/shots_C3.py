"""shots_C3.py - Artist C: crow_resentment shots 31-35 (the frozen morning: the crow still on its post, the body in the snow from above
and from snow level, the stone revealed, the empty post cap) and 43-47 (the boy asleep, the family in the warm window, the family at
the table, the holder on the fence in the crow's hunch, his frosted face).

Same pattern as shots_C.py: every drawing is a full finished picture (cast_C light pass + ONE fixed grade per shot measured on its
reference drawing) kept in build/cache_C/; per frame a shot only places kept pictures inside cutil_C.cam and draws live sparkle / snow /
breath. The yard comes from crow_cast.Yard (Artist A, read only), the crow from crow_cast.Crow (pose 'lying', cond 'dead' for 32-35),
the boy from crow_cast.boy. No blood, no injury: the death is a cut to a new drawing of the body already lying."""
import sys, os, math, copy
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_C as C
import cutil_C as U
from cast_C import K, D, Plane, form, ellipse, spline, poly, rast, mix, INK, Mask
import crow_cast as CC

W, H = 1080, 1920
YARD = CC.Yard()
import hashlib
CC_SRC = hashlib.sha1(open(CC.__file__, "rb").read()).hexdigest()[:12]      # every bake re-keys when A changes crow_cast.py (the crow, the yard, the boy)
_MEMO = {}
def _memo(k, fn):
    if k not in _MEMO: _MEMO[k] = fn()
    return copy.deepcopy(_MEMO[k])


# ============================================================================================== helpers
def act(st, aid):
    return (st.get("actors") or {}).get(aid) or {}

def light(st, name, default=None):
    v = (st.get("light") or {}).get(name)
    return default if v is None else v

def yard_plane(cam, season, blur=0.0, **kw):
    """the yard (raw, before the light pass) as a full opaque Plane; returns (plane, render info)"""
    r = YARD.render(cam, season, **kw)
    img = r["img"].astype(np.float32)
    if blur: img = cv2.GaussianBlur(img, (0, 0), blur)
    p = Plane(); p.rgb = img.copy(); p.a = np.ones((H, W), np.float32)
    return p, r

def over(dst, src):
    """src over dst (premultiplied planes)"""
    dst.rgb = src.rgb + dst.rgb * (1 - src.a[..., None]); dst.a = src.a + dst.a * (1 - src.a)

def warp_plane(p, M):
    q = Plane()
    q.rgb = cv2.warpAffine(p.rgb, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)
    q.a = cv2.warpAffine(p.a, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)
    return q

def rot_dir(v, deg):
    """rotate a screen direction (y down) clockwise by deg"""
    a = math.radians(deg); c, s = math.cos(a), math.sin(a)
    return (v[0] * c - v[1] * s, v[0] * s + v[1] * c)

def dead_crow(ppu, view_yaw, view_pitch, head_to, rot=0.0, rd_final=(0, -1), L=(-.3, -.5, .8), rim=CC.RIM_GOLD, rim_k=1.0, frost=.45,
              feet=True, ink=None, splay=0.0, head=(0.0, 0.0, 0.0), flip=False, own_legs=False):
    """the crow lying dead on its side (eyes closed, beak a little open, the feet curled), painted at the camera's centre, then turned
    clockwise by rot and moved so its head lands on head_to. Returns (plane, info)"""
    p = Plane()
    rd0 = rot_dir(rd_final, -rot)
    if flip: rd0 = (rd0[0], -rd0[1])          # lying on the other side: the profile mirrored top to bottom (belly and curled feet up)
    cr = CC.Crow(pose="lying", cond="dead", frost=frost, beak=.12, head_yaw=head[0], head_pitch=head[1], head_roll=head[2])
    if own_legs: cr.legs_on = False        # A's 'lying' (2026-12-10b) draws its own curled toes: keep them
    cam = CC.crow_cam(view_yaw, view_pitch, 540, 960, ppu, anchor=(-2.6, 0, 0))
    cr.paint(p, cam, L=L, rd=rd0, ink=ink or max(5, ppu * .09), rim=rim, rim_k=rim_k, M=((0, 0, 0), 0.0, 1.0, 90))
    hx, hy = cam.pt(cr._W(cr.hc))
    eyes = [cr._W(cr.hpt(sg * .74, .2, .62, rad=1.01)) for sg in (-1, 1)]
    ev = max(eyes, key=lambda P: float(cam.cam(P)[2]))
    if True:      # the closed eye made readable on the black: a pale lid seam on a soft dark-grey lid (the near side's eye)
        ex, ey = cam.pt(ev); er = ppu * .2
        p.flat(ellipse(ex, ey, er * 1.05, er * .8), "#3a3c4e", alpha=.9, blur=er * .15)
        arc = [(ex + er * math.cos(t), ey + er * .35 * math.sin(t)) for t in np.linspace(.1, math.pi - .1, 9)]
        p.stroke(arc, max(2.5, ppu * .055), max(2, ppu * .04), "#b8c0d8", alpha=.95, taper=(.3, .3))
    if splay > 0:   # one wing loose and a little spread on the snow (under the body): a fan of long primaries
        wp = Plane()
        sx_, sy_ = cam.pt(cr._W((0, 3.0, .3)))
        tx_, ty_ = cam.pt(cr._W((0, .4, -2.6)))
        base = math.degrees(math.atan2(ty_ - sy_, tx_ - sx_))
        for k in range(7):
            a = math.radians(base + 18 + k * 9 * splay)
            ln = ppu * (4.2 - abs(k - 2) * .25)
            ex, ey = sx_ + math.cos(a) * ln, sy_ + math.sin(a) * ln
            mx, my = (sx_ + ex) / 2, (sy_ + ey) / 2
            fm = form(wp, ellipse(mx, my, ln * .52, ppu * .34, rot=math.degrees(a)), "#1c1c26", light=L, shade="#0a0a10", core=.1,
                      grad=.5, rim=rim, rim_dir=rd0, rim_px=max(2, ppu * .05), ink=max(3, ppu * .05), R=ppu * .2)
            wp.stroke([(sx_ + math.cos(a) * ln * .1, sy_ + math.sin(a) * ln * .1), (ex, ey)], ppu * .04, ppu * .02, "#5a5e80", alpha=.5,
                      clip=fm.full(), taper=(0, .6))
        wp.rgb = wp.rgb * (1 - p.a[..., None]); wp.a = wp.a * (1 - p.a)
        p.rgb = p.rgb + wp.rgb; p.a = p.a + wp.a
    if feet and own_legs:      # the feet curled up against the belly (never stiff legs in the air)
        for sg, ph in ((1, 0.0), (-1, .5)):
            fx, fy = cam.pt(cr._W((.42 * sg, 1.0, .45)))
            r0 = ppu * .38
            pts = [(fx + r0 * (.2 + .9 * t) * math.cos(math.pi * (1.4 * t + ph * .2)), fy + r0 * .9 * math.sin(math.pi * 1.4 * t) * .8 + r0 * .3)
                   for t in np.linspace(0, 1, 7)]
            p.stroke(pts, ppu * .11, ppu * .05, "#2a2a32", alpha=1.0, taper=(0, .6))
            for k in range(3):
                bx, by = pts[-1]; a = math.radians(200 + 35 * k)
                p.stroke([(bx, by), (bx + ppu * .22 * math.cos(a), by + ppu * .22 * math.sin(a))], ppu * .05, ppu * .02, "#1a1a20", taper=(0, .8))
    M = cv2.getRotationMatrix2D((hx, hy), -rot, 1.0)
    M[0, 2] += head_to[0] - hx; M[1, 2] += head_to[1] - hy
    if flip:
        F = np.array([[1, 0, 0], [0, -1, 2 * hy], [0, 0, 1]], np.float64)
        M = (np.vstack([M, [0, 0, 1]]) @ F)[:2]
    q = warp_plane(p, M)
    return q, dict(head=head_to, M=M, cam=cam, cr=cr)

def info_km(body):
    return body.a.copy()

def crow_pt(info, P):
    """screen point of a crow-frame point after the placement"""
    x, y = info["cam"].pt(info["cr"]._W(P))
    M = info["M"]
    return (M[0, 0] * x + M[0, 1] * y + M[0, 2], M[1, 0] * x + M[1, 1] * y + M[1, 2])

def _noise(shape, cells, seed, blur=1.0):
    r = np.random.default_rng(seed)
    a = cv2.resize(r.random(cells).astype(np.float32), (shape[1], shape[0]), interpolation=cv2.INTER_CUBIC)
    if blur: a = cv2.GaussianBlur(a, (0, 0), blur)
    return (a - a.min()) / (a.max() - a.min() + 1e-6)

def _amask(fn):
    """a Mask from whatever fn paints on a scratch plane (strokes / shapes)"""
    t = Plane(); fn(t); return Mask(t.a, 0, 0)

SNOW_SH, SNOW_WARM = "#8ea6c8", "#ffcf8e"

def snow_mottle(p, cm, seed, k=.3, w=(.6, 1.0, .7), shade=SNOW_SH, lift="#ffeed8", scales=((4, 7, 40), (11, 18, 14), (26, 40, 5))):
    """two or three octaves of soft paint variation (cold hollows / warm lifts) so no stretch of snow is one flat colour"""
    for i, (cx, cy, bl) in enumerate(scales):
        n = (_noise((H, W), (cy, cx), seed + 11 * i, bl) - .5) * 2
        kk = k * w[i]
        p.multiply(Mask(np.clip(n, 0, 1) * kk * cm, 0, 0), shade)
        p.add(Mask(np.clip(-n, 0, 1) * kk * .55 * cm, 0, 0), lift)

def ridges(p, cm, box, n, r, shade=SNOW_SH, warm=SNOW_WARM, grow=0.0, h_rng=(34, 70), w_rng=(220, 480)):
    """wind ridges in the snow, each a form: lit face toward the low sun (up-frame), a warm dawn line on the crest, a crisp cold-blue lee
    fading down-frame. grow: how much bigger they get toward the bottom of box (perspective)"""
    x0, y0, x1, y1 = box
    for i in range(n):
        u = (i + r.uniform(.15, .85)) / n
        y = y0 + (y1 - y0) * u
        g = 1 + grow * u
        cx, w, h = r.uniform(x0, x1), r.uniform(*w_rng) * g, r.uniform(*h_rng) * g
        ph, amp, tilt = r.uniform(0, 6.28), r.uniform(8, 24) * g, r.uniform(-.12, .12)
        pts = [(x, y + amp * math.sin(ph + (x - cx) / w * 2.0) + h * .6 * ((x - cx) / w) ** 2 + tilt * (x - cx)) for x in np.linspace(cx - w, cx + w, 13)]
        lee(p, pts, h, shade, r.uniform(.5, .7), cm)
        p.add(_amask(lambda t: t.stroke([(x, yy - h * .35) for x, yy in pts], h * .6, h * .3, "#000000", taper=(.5, .5))), "#fffaf2", alpha=.45,
              blur=h * .3, clip=cm)
        p.stroke(pts, max(3, h * .13), max(1.5, h * .05), warm, alpha=.85, clip=cm, taper=(.45, .45), blur=1.5)
        p.stroke([(x, yy - h * .06) for x, yy in pts], max(1.5, h * .05), 1, "#ffffff", alpha=.8, clip=cm, taper=(.5, .5))

def snow_top(p, box=(0, 0, W, H), seed=0, far="#d4dde9", lit="#f2f1ee", shade=SNOW_SH, warm=SNOW_WARM, ripples=11, dents=(), k=.32,
             sparkle=150):
    """snow seen from above with the low dawn sun at the TOP of the frame (beyond the fence): a far-to-near grade, wind ripples each a
    form (a lit face toward the sun, a warm dawn line on the crest, a cold-blue lee shadow down-frame), soft old dents (each a shadowed
    upper wall and a lit lower wall), mottle in three octaves, baked sparkles. Returns the clip."""
    r = np.random.default_rng(seed)
    x0, y0, x1, y1 = box
    m = p.grad(poly([(x0 - 60, y0 - 60), (x1 + 60, y0 - 60), (x1 + 60, y1 + 60), (x0 - 60, y1 + 60)]), [(0, far), (.55, mix(far, lit, .7)), (1, lit)],
               (0, y0), (0, y1))
    cm = m.full()
    snow_mottle(p, cm, seed, k=k, shade=shade)
    ridges(p, cm, box, ripples, r, shade, warm)
    for (dx, dy, rx, ry, rot) in dents:           # old prints softened by the night's snow
        a = math.radians(rot)
        p.multiply(ellipse(dx, dy, rx, ry, rot=rot), shade, alpha=.18, blur=ry * .3, clip=cm)
        p.multiply(ellipse(dx + ry * .25 * math.sin(a), dy - ry * .3, rx * .85, ry * .45, rot=rot), shade, alpha=.38, blur=ry * .18, clip=cm)
        p.add(ellipse(dx, dy + ry * .45, rx * .85, ry * .4, rot=rot), warm, alpha=.3, blur=ry * .3, clip=cm)
    for _ in range(sparkle):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1); rr = r.uniform(1.2, 2.4)
        p.add(ellipse(x, y, rr, rr), "#ffffff", alpha=r.uniform(.5, 1.0), clip=cm)
    return cm

def lee(p, pts, h, shade, k, cm):
    """the cold-blue lee shadow of a snow ridge: crisp at the crest line, fading down-frame over ~h"""
    t = Plane(); t.flat(poly(list(pts) + [(x, yy + h * 1.6) for x, yy in pts[::-1]]), "#000000", blur=2)
    line = np.full((H, W), 255, np.uint8)
    cv2.polylines(line, [np.array(pts, np.int32)], False, 0, 3)
    d = cv2.distanceTransform(line, cv2.DIST_L2, 3)
    xs = np.array([q[0] for q in pts]); cx, hw = (xs.min() + xs.max()) / 2, (xs.max() - xs.min()) / 2
    fx = np.clip(1 - ((np.arange(W, dtype=np.float32) - cx) / hw) ** 2, 0, 1) ** .8
    a = t.a * np.exp(-d / (h * .55)) * k * fx[None, :]
    lx = cv2.GaussianBlur(a, (0, 0), 1.5)
    p.multiply(Mask(lx, 0, 0), shade, clip=cm)

def prints_trail(x0, y0, x1, y1, n, size=(34, 20), seed=0, wob=26):
    """a line of soft boot dents from (x0, y0) to (x1, y1), alternating left / right, growing toward the lens (y down)"""
    r = np.random.default_rng(seed); out = []
    for i in range(n):
        t = i / max(1, n - 1); x = x0 + (x1 - x0) * t; y = y0 + (y1 - y0) * t
        sc = .55 + .9 * t
        out.append((x + (wob if i % 2 else -wob) * sc + r.uniform(-4, 4), y, size[0] * sc, size[1] * sc, r.uniform(-8, 8)))
    return out

def snow_dress(p, cm, seed, sun_x=540, horizon=900, bottom=H, k=.3, drifts=9, shade=SNOW_SH, warm=SNOW_WARM, dents=(), backlit=True):
    """depthlight form on a perspective snow lawn already painted (cm: its mask): mottle, drifts growing toward the lens (cold-blue
    side toward the camera when backlit, a warm dawn line on each crest), long soft shadows toward the lens, old dents"""
    r = np.random.default_rng(seed)
    snow_mottle(p, cm, seed, k=k, shade=shade)
    for i in range(drifts):
        u = (i + r.uniform(.2, .8)) / drifts
        y = horizon + (bottom - horizon) * u ** 1.5
        sc = .25 + 1.6 * u
        cx, w, h = r.uniform(-100, W + 100), r.uniform(220, 480) * sc, r.uniform(16, 34) * sc
        crest = [(cx - w, y + h * .5), (cx - w * .5, y - h * .15), (cx, y - h * .4), (cx + w * .5, y - h * .1), (cx + w, y + h * .55)]
        p.multiply(ellipse(cx, y + h * .9, w * .9, h * 1.1), shade, alpha=.55 if backlit else .35, blur=h * .7, clip=cm)
        p.add(ellipse(cx, y - h * .35, w * .8, h * .5), "#ffffff", alpha=.3, blur=h * .5, clip=cm)
        p.stroke(crest, max(2, h * .12), max(1, h * .05), warm, alpha=.75, clip=cm, taper=(.4, .4), blur=1)
    for (dx, dy, rx, ry, rot) in dents:
        p.multiply(ellipse(dx, dy, rx, ry, rot=rot), shade, alpha=.32, blur=ry * .4, clip=cm)
        p.multiply(ellipse(dx, dy + ry * .3, rx * .85, ry * .55, rot=rot), shade, alpha=.35, blur=ry * .3, clip=cm)
        p.add(ellipse(dx, dy - ry * .45, rx * .8, ry * .35, rot=rot), warm, alpha=.35, blur=ry * .3, clip=cm)

def contact_of(p, a, dx=0.0, dy=8.0, k=1.0, cm=None):
    """the contact shadow of a body lying in snow taken from its own alpha: a tight dark core hugging the underside (a few px down-frame,
    away from the low sun) and a soft cold pool round it, so it sits IN the snow, never hovering"""
    M = np.float32([[1, 0, dx], [0, 1, dy]])
    a2 = cv2.warpAffine(np.clip(a, 0, 1).astype(np.float32), M, (W, H))
    core = cv2.GaussianBlur(cv2.dilate(a2, np.ones((11, 11), np.uint8)), (0, 0), 3)
    pool = cv2.GaussianBlur(cv2.dilate(a2, np.ones((25, 25), np.uint8)), (0, 0), 18)
    p.multiply(Mask(pool * .5 * k, 0, 0), "#6a84aa", clip=cm)
    p.multiply(Mask(core * .85 * k, 0, 0), "#34486a", clip=cm)

def contact(p, x, y, rx, ry, rot=0.0, k=1.0, cm=None):
    """the cold-blue contact shadow under something lying in the snow: a wide soft pool and a tight dark core"""
    p.multiply(ellipse(x, y, rx * 1.25, ry * 1.4, rot=rot), "#6a84aa", alpha=.55 * k, blur=ry * .7, clip=cm)
    p.multiply(ellipse(x, y, rx * .9, ry * .7, rot=rot), "#4c6488", alpha=.7 * k, blur=ry * .3, clip=cm)

def snow_mask_of(img, occl, horizon=0):
    """where a Yard render is snow (bright, little colour, not sky): for dressing it"""
    mx = img.max(axis=2); mn = img.min(axis=2)
    m = ((mx > .62) & (mx - mn < .14)).astype(np.float32) * np.clip(occl, 0, 1)
    m[:int(horizon)] = 0
    return cv2.GaussianBlur(m, (0, 0), 2)

def glitter(c, f, box, n=40, seed=7, k=1.0, size=(2.0, 5.0), col=(1, 1, 1)):
    """live frost glitter: tiny four-point stars twinkling (each its own phase)"""
    if k <= 0: return
    x0, y0, x1, y1 = box; r = np.random.default_rng(seed)
    pt = skia.Paint(AntiAlias=True, StrokeWidth=1.4, Style=skia.Paint.kStroke_Style)
    for i in range(n):
        x, y, s, ph, sp = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(*size), r.uniform(0, 6.28), r.uniform(.08, .2)
        a = max(0.0, math.sin(f * sp + ph)) ** 4 * k
        if a < .03: continue
        pt.setColor4f(skia.Color4f(col[0], col[1], col[2], min(1.0, a)))
        c.drawLine(x - s * 2, y, x + s * 2, y, pt); c.drawLine(x, y - s * 2, x, y + s * 2, pt)
        c.drawCircle(x, y, s * .45, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(col[0], col[1], col[2], min(1.0, a))))

def breath_fog(c, x, y, t, scale=1.0, dirx=1.0):
    """a breath cloud: t 0..1 (rises and spreads, then fades)"""
    if t <= 0 or t >= 1: return
    a = math.sin(math.pi * t) * .5
    for k in range(4):
        rr = (26 + 34 * t + k * 12) * scale
        cx = x + dirx * (30 + 110 * t + k * 22) * scale; cy = y - (10 + 40 * t + k * 8) * scale
        pt = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(.92, .95, 1.0, a * (1 - k * .18)))
        pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, rr * .45))
        c.drawCircle(cx, cy, rr, pt)

def icicles(p, cam, L, n=34, seed=31):
    """icicles along the gutter (the house eaves), projected from the yard's layout"""
    r = np.random.default_rng(seed)
    for x in np.linspace(CC.HOUSE_X[0] + .2, CC.HOUSE_X[1] - .2, n):
        a = cam.pt((x, CC.EAVES_Y - .02, CC.HOUSE_Z - .05))
        rad = cam.rad((x, CC.EAVES_Y, CC.HOUSE_Z), 1.0)
        ln = rad * r.uniform(.12, .45); w = rad * r.uniform(.02, .035)
        form(p, poly([(a[0] - w, a[1]), (a[0] + w, a[1]), (a[0] + r.uniform(-1, 1), a[1] + ln)]), "#e8f2ff", light=L, shade="#8aa0c0", core=.1,
             ink=1.2, R=w)

def post_cap_close(p, x, ytop, w, L, rd, rim, grooves=True, seed=35):
    """the crow's post seen close at cap height, a little from above: the cap's top face (a wide quad), its front edge, the post below;
    two curved dark grooves worn into the top where the toes held all winter; frost on the wood but never in the grooves"""
    r = np.random.default_rng(seed)
    WOOD, WOOD_SH = "#8a6a4e", "#3a2a24"
    hw = w / 2; depth = w * .36; lip = w * .1
    top = poly([(x - hw * .86, ytop), (x + hw * .86, ytop), (x + hw, ytop + depth), (x - hw, ytop + depth)])
    front = poly([(x - hw, ytop + depth), (x + hw, ytop + depth), (x + hw, ytop + depth + lip), (x - hw, ytop + depth + lip)])
    body = poly([(x - hw * .8, ytop + depth + lip), (x + hw * .8, ytop + depth + lip), (x + hw * .8, 2000), (x - hw * .8, 2000)])
    form(p, body, WOOD, light=L, shade=WOOD_SH, core=-.4, grad=.7, rim=rim, rim_dir=rd, rim_px=8, ink=12, R=w * .2)
    bm = rast(body).full()
    for k in range(9):      # grain
        gx = x - hw * .8 + r.uniform(.05, .95) * w * .8
        pts = [(gx + 6 * math.sin(t * 4 + k), ytop + depth + lip + (2000 - ytop) * t) for t in np.linspace(0, 1, 12)]
        p.stroke(pts, 3, 2, WOOD_SH, alpha=r.uniform(.25, .5), clip=bm, taper=(.1, .1))
    p.multiply(poly([(x - hw * .8, ytop + depth + lip), (x + hw * .8, ytop + depth + lip), (x + hw * .8, ytop + depth + lip + 80),
                     (x - hw * .8, ytop + depth + lip + 80)]), (.5, .42, .42), alpha=.6, blur=24, clip=bm)       # under the cap
    form(p, front, mix(WOOD, "#000000", .15), light=L, shade=WOOD_SH, core=.1, rim=rim, rim_dir=rd, rim_px=5, ink=10, R=10)
    tm = form(p, top, mix(WOOD, "#d8c0a0", .25), light=L, shade=WOOD_SH, core=.1, grad=.5, rim=rim, rim_dir=rd, rim_px=7, ink=11, R=w * .1)
    tmm = tm.full()
    for k in range(7):      # grain on the top
        yy = ytop + depth * r.uniform(.1, .9)
        p.stroke([(x - hw, yy), (x - hw * .3, yy + r.uniform(-4, 4)), (x + hw, yy + r.uniform(-6, 6))], 2.5, 2, WOOD_SH, alpha=.35, clip=tmm, taper=(0, 0))
    gm = np.zeros((H, W), np.float32)
    if grooves:     # two worn grooves (the two feet), long slots running front-to-back, both leaning the same way; dark and polished
        for gx in (x - w * .15, x + w * .11):
            pts = [(gx - w * .05 + w * .1 * t, ytop + depth * (.16 + .7 * t)) for t in np.linspace(0, 1, 7)]
            g = Plane(); g.stroke(pts, 24, 18, "#000000", taper=(.35, .35))
            gm = np.maximum(gm, g.a)
            p.stroke(pts, 24, 18, "#2a1810", alpha=.95, clip=tmm, taper=(.35, .35))
            p.stroke([(q[0] - 9, q[1]) for q in pts], 5, 4, "#d8b080", alpha=.55, clip=tmm, taper=(.5, .5))        # the polished lip
    # frost on the wood (never in the grooves), a little powder snow on the far edge
    keep = tmm * (1 - np.clip(cv2.GaussianBlur(gm, (0, 0), 6) * 2.2, 0, 1))
    for _ in range(900):
        fx, fy = r.uniform(x - hw, x + hw), r.uniform(ytop, ytop + depth + lip)
        p.flat(ellipse(fx, fy, r.uniform(1.2, 3.2), r.uniform(1.2, 3.2)), "#eef4ff", alpha=r.uniform(.4, .9), clip=keep)
    p.flat(spline([(x - hw * .86, ytop + 4), (x + hw * .86, ytop + 4), (x + hw * .7, ytop + 26), (x, ytop + 30), (x - hw * .7, ytop + 22)], t=.6),
           "#f2f6ff", alpha=.9)
    for _ in range(260):    # frost on the front lip and the post sides
        fx, fy = r.uniform(x - hw * .8, x + hw * .8), r.uniform(ytop + depth + lip, ytop + depth + lip + 900)
        p.flat(ellipse(fx, fy, r.uniform(1, 2.4), r.uniform(1, 2.4)), "#e8f0ff", alpha=r.uniform(.2, .6), clip=bm)
    return tmm


# ============================================================================================== SHOT 31
# high and wide over the frozen yard at dawn: hoarfrost on everything, icicles on the gutter, the crow a still black shape on its post;
# on 'frozen' the first weak sun reaches the fence top and the crow (a thin pale-gold rim)
S31_CAM = dict(eye=(-.2, 1.62, -2.2), target=(7.0, 2.6, 14.0), f=560, cy=900)     # level with the post top: the house small at the left
S31_CROW = dict(cx=700, cy=1196, ppu=112)        # the crow big at the right of the frame, its feet on the cap (anchor = its feet)
S31_POST = (710, 1160, 330)                      # cap centre x, cap top y, cap width

def _s31_cam():
    return CC.Yard.cam_at(S31_CAM["eye"], S31_CAM["target"], f=S31_CAM["f"], cy=S31_CAM["cy"])

def _s31_bg():
    cam = _s31_cam()
    bg, r = yard_plane(cam, "frozen_morning", blur=2.5, stone="under_snow", skip=("post", "fence", "oak"))
    sm = snow_mask_of(bg.rgb, r["occl"], horizon=960)
    snow_dress(bg, sm, 310, horizon=990, k=.3, drifts=10, dents=prints_trail(330, 1010, 250, 1900, 8, size=(26, 9), seed=31, wob=22))
    snow_mottle(bg, np.ones((H, W), np.float32), 311, k=.12)
    snow_mottle(bg, cv2.GaussianBlur(1 - np.clip(r["occl"], 0, 1).astype(np.float32), (0, 0), 6), 312, k=.32, shade="#7a90b4", lift="#ffe8d0")
    icicles(bg, cam, (-.2, -.5, .85))
    return bg, r

def s31_crow(sun):
    """the crow on the cap: thin, frosted, hunched against the cold, three-quarter front, its eye half shut; returns (plane, crow, cam)"""
    cr = CC.Crow(pose="hunch", cond="frost_thin", frost=.85, eyes="half", head_yaw=14, head_pitch=14, snow_cap=0.0, seed=31)
    cam = CC.crow_cam(32, 4, S31_CROW["cx"], S31_CROW["cy"], S31_CROW["ppu"], anchor=(0, 0, 0))
    p = Plane()
    rd = U_rd((S31_CROW["cx"], S31_CROW["cy"] - 300), (426, 787))
    cr.paint(p, cam, L=(-.25, -.5, .6), rd=(rd[0], rd[1], 0), ink=9, rim=CC.RIM_GOLD if sun > .5 else CC.RIM_SILVER, rim_k=.5 + .8 * sun)
    if sun > .5: D.silhouette_rim(p, rd, "#ffd890", width=10, k=.9)
    # hoarfrost on every upper edge (crown, nape, shoulders, the wing tops): a thin pale crust along the top of each form
    a = p.a
    top = np.clip(a - np.roll(a, 9, axis=0), 0, 1) * a
    top = cv2.GaussianBlur(top, (0, 0), 1.6)
    fr = Plane(); fr.rgb = np.ones((H, W, 3), np.float32) * np.array([.92, .95, 1.0], np.float32) * top[..., None] * .8; fr.a = top * .8
    over(p, fr)
    return p, cr, cam

def _s31_build(sun=0.0):
    bg, r = _memo("s31bg", _s31_bg)
    sx, sy = r["sun"]
    near = Plane()
    px, pyt, pw = S31_POST
    post_cap_close(near, px, pyt, pw, (.35, -.45, .65), U_rd((px, pyt), (sx, sy)), CC.RIM_GOLD, grooves=False, seed=31)
    contact(near, px + 10, pyt + 60, 120, 18, k=.6)
    fig, cr, cam = s31_crow(sun)
    km = fig.a.copy()
    over(near, fig)
    k = .3 + .5 * sun
    Lp = dict(sun=(sx, sy), glow=[(sx, sy, 520, (1, .84, .6), k, 1.3), (sx, sy, 140, (1, .94, .8), .2 + .5 * sun, 2.0)],
              haze=[(700, 1150, "#f6d8c0", .14 + .08 * sun)], bloom=(.8, .3 + .2 * sun, (1, .9, .74)), vig=.18, vig_col=(.12, .12, .16), sat=.92)
    return [(bg, {}), (near, {})], Lp, near.a.copy(), km

def U_rd(a, b):
    d = np.array(b, float) - np.array(a, float); d /= (np.linalg.norm(d) + 1e-9); return (float(d[0]), float(d[1]))

def _s31_states():
    return U.step_states("s31", _s31_build, {"dawn": dict(sun=0.0), "sun": dict(sun=1.0)},
                         deps=(_s31_build, _s31_bg, s31_crow, icicles, yard_plane, _s31_cam, post_cap_close) + SNOW_DEPS, v=3, keep=.85, median=72.0, ref="sun", extra=CC_SRC, fixed=(.03, 1.45))

def shot31(c, f, st):
    S = _s31_states()
    s = light(st, "sun", None)
    if s is None: s = U.prog(f, 2911, 30)
    gl = abs(light(st, "glitter", .08)) * 8
    with U.cam(c, st):
        C.put(c, S["dawn"])
        if s > .01: C.put(c, S["sun"], alpha=min(1.0, s))
        glitter(c, f, (0, 1000, W, 1920), n=50, seed=31, k=.5 + .5 * min(1, gl))
        glitter(c, f, (560, 1160, 880, 1290), n=14, seed=311, k=.6, size=(1.5, 3.5))          # the frost on the cap
        breath_fog(c, 492, 800, ((f - 2870) % 96) / 70.0, scale=.55, dirx=-1.0)             # a faint breath from the beak: still alive


# ============================================================================================== SHOT 32
# THE DEATH: the cut on 'fell' to a new drawing - straight down at the foot of the post, the crow lying on its side in the snow, diagonal,
# head to the upper left, eye closed, beak a little open, the feet curled; a shallow dent around it; the post and picket feet at the top
S32_L = (-.2, -.6, .78)

def _picket_tops(p, L, y_base=380, post_x=420, seed=32):
    """the fence from straight above at its foot: pickets lean out from the frame centre (wide lens), the post bigger, blue shadows down"""
    r = np.random.default_rng(seed)
    WOOD, WOOD_SH = "#9a7a5e", "#4a3428"
    xs = list(range(-40, 1160, 130))
    for x in xs:
        big = abs(x - post_x) < 46
        if big: x = post_x
        w = 64 if big else 36
        d = np.array([x - 540.0, y_base - 960.0]); d /= np.linalg.norm(d); ln = 240 if big else 170
        a0, a1 = (x - w / 2, y_base), (x + w / 2, y_base)
        b0 = (a0[0] + d[0] * ln * 1.0 - w * .1, a0[1] + d[1] * ln); b1 = (a1[0] + d[0] * ln + w * .1, a1[1] + d[1] * ln)
        p.flat(poly([(x - w * .4, y_base + 4), (x + w * .4, y_base + 4), (x + w * .7, y_base + 520), (x - w * .5, y_base + 520)]), "#8aa0c0",
               alpha=.3, blur=5)        # its shadow on the snow, down the frame (the low sun is beyond the fence)
        form(p, poly([a0, a1, b1, b0]), WOOD, light=L, shade=WOOD_SH, core=-.3, grad=.6, ink=6, R=8)
        p.flat(poly([(b0[0], b0[1]), (b1[0], b1[1]), (b1[0] + d[0] * 26, b1[1] + d[1] * 26), (b0[0] + d[0] * 26, b0[1] + d[1] * 26)]), "#f0f4fa", alpha=.95)
        p.flat(ellipse(x, y_base + 6, w * .75, 12), "#f4f8ff", alpha=.95, blur=3)      # the snow banked at its foot
    p.flat(poly([(-60, 180), (1140, 180), (1140, 214), (-60, 214)]), "#7a5c46", alpha=.9)     # the rail, above (cut by the edge)
    p.flat(poly([(-60, 176), (1140, 176), (1140, 186), (-60, 186)]), "#f4f8ff", alpha=.9)

def _s32_build():
    L = S32_L
    bg = Plane()
    cm = snow_top(bg, seed=32, ripples=16, k=.3, dents=prints_trail(900, 420, 860, 1850, 7, size=(36, 22), seed=32))
    _picket_tops(bg, L)
    body, info = dead_crow(92, 0, 89.9, (380, 640), rot=-15, flip=True, head=(0, 0, 0), rd_final=(0, -1), L=(-.3, -.6, .75), rim=CC.RIM_SILVER, rim_k=.8)
    # the shallow dent it made, lit on its lower wall (the sun is beyond the fence, up-frame), and the cold-blue contact shadow down-frame
    mid = ((380 + 720) / 2, (640 + 1020) / 2)
    contact_of(bg, body.a, dx=3, dy=12, k=1.0, cm=cm)
    over(bg, body)
    lipm = np.clip(cv2.GaussianBlur(cv2.dilate(body.a, np.ones((9, 9), np.uint8)), (0, 0), 3) - body.a, 0, 1)      # the snow lip pressed up round it
    lipm *= (np.roll(body.a, 14, axis=0) < .5)                                                                         # only on its up-frame (sun) side
    bg.add(Mask(lipm * .8, 0, 0), "#fff4e4")
    km = body.a.copy()
    pw = Plane()        # a little powder snow on its upper side
    r = np.random.default_rng(320)
    for _ in range(160):
        x, y = r.uniform(300, 760), r.uniform(560, 1060)
        pw.flat(ellipse(x, y, r.uniform(1.5, 3.5), r.uniform(1.5, 3.5)), "#f0f4ff", alpha=r.uniform(.4, .9))
    pw.a = pw.a * body.a; pw.rgb = pw.rgb * body.a[..., None]
    over(bg, pw)
    Lp = dict(sun=(540, -400), glow=[(540, -200, 1100, (1, .86, .7), .3, 1.6)], haze=[(0, 500, "#f6dcc4", .12)], bloom=(.92, .06, (1, .94, .86)),
              vig=.2, vig_col=(.1, .11, .16), sat=.95)
    return [(bg, {})], Lp, None, km

def _s32_states():
    return U.step_states("s32", _s32_build, {"body": dict()}, deps=(_s32_build, _picket_tops, dead_crow) + SNOW_DEPS, v=2, median=74.0, ref="body", extra=CC_SRC, fixed=(.03, 1.45))

def shot32(c, f, st):
    S = _s32_states()
    with U.cam(c, st):
        C.put(c, S["body"])
        U.snow_fall(c, f, (-40, -40, W + 40, H + 40), n=14, seed=32, size=(2.5, 5), speed=(.6, 1.2), col=(1, 1, 1, .7), drift=.3)


# ============================================================================================== SHOT 33
# at snow level: the body across the foreground (three-quarter from its head end, eye closed, a thin pale-gold rim on its back);
# far behind, soft, the fence posts and the house with the warm window and the shut green door. One flake lands on the wing.
S33_CAM = dict(eye=(-.05, .16, .55), target=(1.1, 1.4, 14.0), f=1100)
S33_HEAD = (300, 980)
S33_WING = (620, 905)

def _s33_bg():
    cam = CC.Yard.cam_at(S33_CAM["eye"], S33_CAM["target"], f=S33_CAM["f"])
    bg, r = yard_plane(cam, "frozen_morning", blur=5.0, stone=None, skip=("post",))
    snow_mottle(bg, np.ones((H, W), np.float32), 330, k=.17)
    return bg, r

def _s33_build():
    bg, r = _memo("s33bg", _s33_bg)
    sx, sy = r["sun"]
    near = Plane()
    # the snow it lies in (a soft drift rising toward the lens)
    nshape = spline([(-60, 1020), (200, 1000), (520, 1030), (860, 1000), (1140, 1020), (1140, 2000), (-60, 2000)], t=.5)
    near.grad(nshape, [(0, "#dfe4ee"), (1, "#f0eeec")], (0, 1000), (0, 1920))
    ncm = rast(nshape).full()
    snow_dress(near, ncm, 33, horizon=1000, k=.3, drifts=7, dents=prints_trail(900, 1030, 1000, 1500, 4, size=(40, 14), seed=33))
    body, info = dead_crow(72, 60, 22, S33_HEAD, rot=-4, rd_final=U_rd(S33_HEAD, (sx, sy)), L=(.1, -.5, .85), rim=CC.RIM_GOLD, rim_k=.7)
    contact(near, 600, 1048, 380, 34, k=1.0, cm=ncm)
    over(near, body)
    lip = Plane()       # the lip of snow in front, hiding the bottom of the body: its lit crest catches the dawn, its face toward us cold
    lshape = spline([(-60, 1100), (160, 1060), (420, 1090), (700, 1050), (1140, 1080), (1140, 2000), (-60, 2000)], t=.5)
    lip.grad(lshape, [(0, "#b8c8de"), (.12, "#d2dcea"), (.5, "#e4e8ee"), (1, "#efedea")], (0, 1060), (0, 1920))
    lm = rast(lshape).full()
    snow_mottle(lip, lm, 331, k=.26)
    ridges(lip, lm, (-100, 1160, W + 100, 1900), 8, np.random.default_rng(332), grow=1.6, h_rng=(20, 40), w_rng=(220, 420))
    rr = np.random.default_rng(333)
    for _ in range(120):
        x, y = rr.uniform(0, W), rr.uniform(1100, H); q = rr.uniform(1.5, 3.5) * (y - 1000) / 900
        lip.add(ellipse(x, y, q, q), "#ffffff", alpha=rr.uniform(.5, 1), clip=lm)
    lip.stroke([(-60, 1100), (160, 1060), (420, 1090), (700, 1050), (1140, 1080)], 7, 4, SNOW_WARM, alpha=.85, blur=1.5, taper=(0, 0))
    lip.stroke([(-60, 1104), (160, 1064), (420, 1094), (700, 1054), (1140, 1084)], 3, 2, "#ffffff", alpha=.8, taper=(0, 0))
    lip.rgb *= lm[..., None]; lip.a = lm
    km = body.a * (1 - lm)
    over(near, lip)
    Lp = dict(sun=(sx, sy), glow=[(sx, sy, 520, (1, .88, .72), .4, 1.5), (720, 520, 200, (1, .78, .45), .25, 1.6)],
              haze=[(600, 1050, "#f4dcc8", .12)], bloom=(.82, .3, (1, .9, .78)), vig=.18, vig_col=(.12, .12, .16), sat=.9)
    return [(bg, {}), (near, {})], Lp, near.a.copy(), km

def _s33_states():
    return U.step_states("s33", _s33_build, {"body": dict()}, deps=(_s33_build, _s33_bg, dead_crow, yard_plane) + SNOW_DEPS, v=2, median=70.0, ref="body", extra=CC_SRC, fixed=(.03, 1.45))

def shot33(c, f, st):
    S = _s33_states()
    fl = act(st, "crow").get("flake")
    if fl is None: fl = min(1.0, max(0.0, (f - 3089) / 20.0))
    with U.cam(c, st):
        C.put(c, S["body"])
        # the one flake: falling from above the frame, settling on the folded wing at 3109 (then still)
        x0, y0 = S33_WING[0] - 120, -40
        t = min(1.0, max(0.0, fl))
        x = x0 + (S33_WING[0] - x0) * t + 18 * math.sin(t * 9) * (1 - t); y = y0 + (S33_WING[1] - y0) * t
        pt = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(1, 1, 1, .95))
        c.drawCircle(x, y, 7, pt)
        pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6)); pt.setColor4f(skia.Color4f(1, 1, 1, .5))
        c.drawCircle(x, y, 11, pt)


# ============================================================================================== SHOT 34
# straight down, closer: the crow's head (eye closed) and the edge of its wing at the upper left; a hand's width away a low mound of
# snow; on 'never' a breath of wind brushes it off and the stone shows, clean and whole
S34_STONE = (680, 930)

def _s34_build(revealed=False):
    bg = Plane(); cm = snow_top(bg, seed=34, ripples=15, k=.3, dents=prints_trail(980, 1100, 900, 1900, 4, size=(40, 24), seed=34))
    body, info = dead_crow(96, 0, 89.9, (250, 600), flip=True, head=(0, 0, 0), rot=-59, rd_final=(0, -1), L=(-.3, -.6, .75), rim=CC.RIM_SILVER, rim_k=.6)
    yr = np.clip((np.arange(H, dtype=np.float32)[:, None] - 1000) / 500, 0, 1) * np.ones((1, W), np.float32)
    snow_mottle(bg, cm * yr, 344, k=.32, w=(.9, 1.0, .7))
    contact_of(bg, body.a, dx=3, dy=12, k=1.0, cm=cm)
    over(bg, body)
    lipm = np.clip(cv2.GaussianBlur(cv2.dilate(body.a, np.ones((9, 9), np.uint8)), (0, 0), 3) - body.a, 0, 1) * (np.roll(body.a, 14, axis=0) < .5)
    bg.add(Mask(lipm * .8, 0, 0), "#fff4e4")
    sx, sy = S34_STONE
    contact(bg, sx + 6, sy + 22, 135, 50, k=1.0, cm=cm)
    bg.add(ellipse(sx - 10, sy - 90, 150, 30), SNOW_WARM, alpha=.4, blur=14, clip=cm)        # the dawn catching the snow lip up-frame of it
    st_ = Plane()
    CC.stone(st_, sx, sy, 120, (-.2, -.6, .78), (0, -1), ink=7, rot=-18, view="top", rim=CC.RIM_GOLD)
    if not revealed:        # the low mound of snow over it
        st_.flat(ellipse(sx, sy - 6, 210, 150, rot=-10), "#eeeff0", blur=26)
        st_.flat(ellipse(sx, sy - 4, 172, 124, rot=-10), "#eeeff0", blur=8)
        mm = st_.a.copy()
        st_.multiply(ellipse(sx + 26, sy + 44, 170, 74, rot=-10), "#8ea6c8", alpha=.6, blur=30, clip=mm)
        st_.add(ellipse(sx - 20, sy - 50, 120, 46, rot=-10), "#fff6e8", alpha=.6, blur=20, clip=mm)
        st_.stroke([(sx - 140, sy - 60), (sx - 60, sy - 108), (sx + 40, sy - 118), (sx + 130, sy - 80)], 6, 3, SNOW_WARM, alpha=.8, blur=2, taper=(.4, .4))
        for k in range(40):
            r = np.random.default_rng(340 + k)
            st_.flat(ellipse(sx + r.uniform(-130, 130), sy + r.uniform(-90, 80), 2, 2), "#ffffff", alpha=.9)
    else:      # the swept snow lying in a fan down-wind (to the right) and a thin rim of it around the stone
        for k in range(16):
            r = np.random.default_rng(360 + k)
            a = math.radians(r.uniform(-30, 30)); d = r.uniform(140, 330)
            st_.flat(ellipse(sx + math.cos(a) * d, sy + math.sin(a) * d * .6, r.uniform(20, 60), r.uniform(8, 18), rot=math.degrees(a)), "#f4f8ff",
                     alpha=.8, blur=6)
        st_.flat(ellipse(sx, sy, 150, 110, rot=-18), "#f4f8ff", alpha=.55, blur=10)
        CC.stone(st_, sx, sy, 120, (-.2, -.6, .78), (0, -1), ink=7, rot=-18, view="top", rim=CC.RIM_GOLD)
    over(bg, st_)
    Lp = dict(sun=(540, -400), glow=[(540, -200, 1100, (1, .9, .78), .3, 1.6), (sx, sy, 300, (1, .9, .7), .12 if revealed else .0, 1.8)],
              haze=[], bloom=(.92, .06, (1, .94, .84)), vig=.2, vig_col=(.1, .11, .16), sat=.92)
    return [(bg, {})], Lp, None, info_km(body)

def _s34_states():
    return U.step_states("s34", _s34_build, {"mound": dict(), "clean": dict(revealed=True)}, deps=(_s34_build, dead_crow) + SNOW_DEPS, v=2,
                         median=74.0, ref="mound", extra=CC_SRC, fixed=(.03, 1.45))

def shot34(c, f, st):
    S = _s34_states()
    a = act(st, "stone")
    b = a.get("blend") if a.get("drawing_b") == "revealed_clean" else (1.0 if a.get("drawing") == "revealed_clean" else None)
    if b is None: b = U.prog(f, 3230, 20)
    with U.cam(c, st):
        C.put(c, S["mound"])
        if b > .01: C.put(c, S["clean"], alpha=min(1.0, b))
        # the grains blowing off down-wind 3230-3270
        g = (f - 3230) / 40.0
        if 0 <= g <= 1:
            r = np.random.default_rng(34)
            pt = skia.Paint(AntiAlias=True)
            for i in range(60):
                ox, oy, sp, ph = r.uniform(-130, 130), r.uniform(-90, 80), r.uniform(.6, 1.4), r.uniform(0, 1)
                t = min(1.0, max(0.0, g * sp * 1.6 - ph * .5))
                if t <= 0 or t >= 1: continue
                x = S34_STONE[0] + ox + 420 * t; y = S34_STONE[1] + oy + 40 * math.sin(t * 6 + ph * 6) - 30 * t
                pt.setColor4f(skia.Color4f(1, 1, 1, .9 * (1 - t))); c.drawCircle(x, y, 2.2 + 2 * (1 - t), pt)
        glitter(c, f, (0, 700, W, 1900), n=30, seed=34, k=.6)


# ============================================================================================== SHOT 35
# at the height of the post cap: the frosted cap close and EMPTY, two dark grooves worn where the toes held all winter; beyond, soft,
# the white lawn and the shut green door with the warm window. The crow's closed eye at the lower left (lead decision, from 34).
S35_CAM = dict(eye=(-.2, 2.25, -1.25), target=(3.6, 1.15, 14.0), f=1050)     # the door to the LEFT of the cap

def _s35_bg():
    cam = CC.Yard.cam_at(S35_CAM["eye"], S35_CAM["target"], f=S35_CAM["f"])
    bg, r = yard_plane(cam, "frozen_morning", blur=6.0, stone="under_snow", skip=("post",))
    sm = snow_mask_of(bg.rgb, r["occl"], horizon=700)
    snow_dress(bg, sm, 350, horizon=900, k=.25, drifts=8)
    snow_mottle(bg, np.ones((H, W), np.float32), 351, k=.12)
    return bg, r

def _s35_build():
    bg, r = _memo("s35bg", _s35_bg)
    sx, sy = r["sun"]
    rd = U_rd((720, 900), (sx, sy))
    near = Plane()
    post_cap_close(near, 730, 820, 560, (-.1, -.5, .86), rd, CC.RIM_GOLD)
    eye = Plane()       # the crow's head lying in the snow at the lower left, eye closed (the same drawing as 34, nearer)
    eshape = spline([(-60, 1540), (200, 1500), (400, 1540), (560, 1620), (640, 2000), (-60, 2000)], t=.5)
    eye.grad(eshape, [(0, "#d4dcea"), (1, "#eeeceb")], (0, 1500), (0, 1920))
    ecm = rast(eshape).full()
    snow_mottle(eye, ecm, 352, k=.25)
    ridges(eye, ecm, (-60, 1560, 420, 1900), 4, np.random.default_rng(353), h_rng=(20, 34), w_rng=(120, 200))
    eye.stroke([(-60, 1540), (200, 1500), (400, 1540), (560, 1620)], 6, 3, SNOW_WARM, alpha=.85, blur=1.5, taper=(0, .6))
    body, info = dead_crow(100, 0, 89.9, (250, 1660), flip=True, head=(0, 0, 0), rot=135, feet=False, rd_final=rd, L=(-.3, -.6, .75), rim=CC.RIM_GOLD, rim_k=.6)
    contact(eye, 260, 1720, 150, 50, rot=-40, k=.9, cm=ecm)
    over(eye, body)
    km = body.a.copy()
    em = eye.a.copy()
    Lp = dict(sun=(sx, sy), glow=[(sx, sy, 620, (1, .88, .72), .4, 1.5)], haze=[(300, 1000, "#f4dcc8", .16)], bloom=(.82, .3, (1, .9, .78)),
              vig=.2, vig_col=(.12, .12, .16), sat=.92)
    return [(bg, {}), (eye, dict(blur=2.0)), (near, {})], Lp, np.clip(near.a + em, 0, 1), km * (1 - near.a)

def _s35_states():
    return U.step_states("s35", _s35_build, {"cap": dict()}, deps=(_s35_build, _s35_bg, post_cap_close, dead_crow, yard_plane) + SNOW_DEPS, v=2,
                         median=58.0, ref="cap", extra=CC_SRC, fixed=(.03, 1.45))

def shot35(c, f, st):
    S = _s35_states()
    gl = abs(light(st, "glitter", .08)) * 8
    with U.cam(c, st):
        C.put(c, S["cap"])
        glitter(c, f, (220, 800, 860, 1100), n=36, seed=35, k=.6 + .4 * min(1, gl), size=(1.5, 4))



# ============================================================================================== the warm house and the night yard (43-47)
WARM = dict(wall="#c8945a", wall_sh="#5a3220", quilt=("#d8a24a", "#b8573a", "#5f8a86", "#e6c48a"), quilt_sh="#5a2a18", sheet="#f2e6d0",
            night0="#16223e", night1="#34507a")
H_RIM = "#ffd2a0"

def frosted_window(p, x0, y0, x1, y1, L, seed=43, fence=True):
    """a night window seen from inside: deep blue, the snowy yard and the fence faint below, frost feathering in from the corners"""
    win = poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]); wm = rast(win).full()
    p.grad(win, [(0, WARM["night0"]), (.7, WARM["night1"]), (1, "#6a80a8")], (0, y0), (0, y1))
    p.flat(poly([(x0, y0 + (y1 - y0) * .72), (x1, y0 + (y1 - y0) * .66), (x1, y1), (x0, y1)]), "#a8b8d4", clip=wm)       # the snowy yard
    if fence:
        for k in range(14):
            fx = x0 + 20 + k * (x1 - x0 - 40) / 13
            p.flat(poly([(fx - 6, y0 + (y1 - y0) * .64), (fx + 6, y0 + (y1 - y0) * .64), (fx + 6, y0 + (y1 - y0) * .8), (fx - 6, y0 + (y1 - y0) * .8)]),
                   "#4a5470", alpha=.8, clip=wm)
        p.flat(poly([(x0, y0 + (y1 - y0) * .68), (x1, y0 + (y1 - y0) * .68), (x1, y0 + (y1 - y0) * .7), (x0, y0 + (y1 - y0) * .7)]), "#4a5470", alpha=.8, clip=wm)
    r = np.random.default_rng(seed)
    for (cx, cy) in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):
        p.flat(ellipse(cx, cy, (x1 - x0) * .32, (y1 - y0) * .42), "#dce8f8", alpha=.55, blur=40, clip=wm)
        for _ in range(26):
            a = r.uniform(0, 2 * math.pi); ln = r.uniform(30, 110)
            bx, by = cx + r.uniform(-60, 60), cy + r.uniform(-60, 60)
            p.stroke([(bx, by), (bx + ln * math.cos(a), by + ln * math.sin(a))], 2.2, 1, "#f4f8ff", alpha=.6, clip=wm, taper=(0, .8))
    fr = Plane()
    for (a, b) in (((x0, y0), (x1, y0)), ((x0, y1), (x1, y1)), ((x0, y0), (x0, y1)), ((x1, y0), (x1, y1)), (((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1))):
        fr.stroke([a, b], 26, 26, "#e8dccb", taper=(0, 0))
    over(p, fr)

def warm_wall(p, L, seed=0):
    form(p, poly([(-60, -60), (1140, -60), (1140, 1980), (-60, 1980)]), WARM["wall"], light=L, shade=WARM["wall_sh"], core=-.7, grad=.6, ink=0, R=700)
    r = np.random.default_rng(seed)
    for x in range(-40, 1140, 70):     # a soft printed stripe
        p.stroke([(x, -60), (x, 1980)], 10, 10, "#d8a86a", alpha=.25, taper=(0, 0))

# ============================================================================================== SHOT 43
S43_L, S43_RD = (.35, -.45, .82), (.7, -.7)

def _s43_build(turn=False, mid=False):
    L, rd = S43_L, S43_RD
    bg = Plane(); warm_wall(bg, L, seed=43)
    frosted_window(bg, 170, 170, 910, 520, L)
    form(bg, poly([(-60, 520), (1140, 520), (1140, 600), (-60, 600)]), "#7a4a2a", light=L, shade="#3a1a0a", core=.1, grad=.6, ink=9, R=12)     # headboard rail
    form(bg, poly([(940, 380), (1010, 380), (1010, 1980), (940, 1980)]), "#8a5a34", light=L, shade="#3a1a0a", core=-.3, grad=.6, ink=9, R=20)  # bedpost
    form(bg, ellipse(975, 372, 52, 44), "#9a6a40", light=L, shade="#3a1a0a", spec=(.4, 10), ink=8, R=20)
    cap = Plane(); CC.bobble_cap(cap, 975, 470, 70, 15, 30, L, rd, ink=8, on_head=False); over(bg, cap)       # his red bobble cap hung on the post
    bed = Plane()
    form(bed, spline([(130, 560), (950, 560), (980, 900), (100, 900)], t=.4), "#f4ece0", light=L, shade="#9a8a78", core=-.2, grad=.6, ink=9, R=60)  # pillow
    bed.multiply(ellipse(540, 760, 300, 90), (.7, .62, .58), alpha=.5, blur=30)
    head = Plane()
    yaw = 0 if mid else (-28 if turn else 26)
    CC.boy_head(head, 540, 700, 175, yaw, -18, CC.BSPEC(eyes="closed", mouth="smile", brows="calm"), L, rd, ink=11, cap=False)
    Mr = cv2.getRotationMatrix2D((540, 700), 0 if mid else (12 if turn else -14), 1.0)
    head = warp_plane(head, Mr)
    over(bed, head)
    hring = np.clip(head.a - cv2.erode(head.a, np.ones((9, 9), np.uint8)), 0, 1)        # his whole outline, so the white face never melts into the pillow
    quilt = Plane(); qtop = 830 if turn else 900
    qs = spline([(-60, qtop + 40), (200, qtop), (480, qtop + 30), (760, qtop - 10), (1140, qtop + 30), (1140, 2000), (-60, 2000)], t=.5)
    qm = form(quilt, qs, WARM["quilt"][0], light=L, shade=WARM["quilt_sh"], core=-.3, grad=.6, ink=11, R=200).full()
    r = np.random.default_rng(431)
    for j in range(-1, 6):
        for i in range(-1, 5):
            x, y = i * 250 + (j % 2) * 60, qtop + 60 + j * 230
            quilt.flat(poly([(x, y), (x + 250, y + 12), (x + 240, y + 240), (x - 8, y + 228)]), WARM["quilt"][r.integers(0, 4)], alpha=.85, clip=qm)
            quilt.stroke([(x, y), (x + 250, y + 12)], 4, 4, "#7a3a1a", alpha=.5, clip=qm, taper=(0, 0))
            quilt.stroke([(x, y), (x - 8, y + 228)], 4, 4, "#7a3a1a", alpha=.5, clip=qm, taper=(0, 0))
    K.folds(quilt, qm, [[(200, qtop + 200), (420, qtop + 520)], [(700, qtop + 120), (900, qtop + 600)], [(400, qtop + 700), (560, qtop + 1000)]],
            w=60, dark="#3a1408", lit="#ffe0a0", a=.4, blur=18, light2=(1, -1))
    quilt.flat(spline([(-60, qtop + 40), (200, qtop), (480, qtop + 30), (760, qtop - 10), (1140, qtop + 30), (1140, qtop + 110), (760, qtop + 70),
                       (480, qtop + 100), (200, qtop + 70), (-60, qtop + 110)], t=.5), WARM["sheet"], alpha=.95)     # the turned-down sheet
    if turn:    # his ball hand pulling the quilt up under his chin
        C.ball_hand(quilt, 430, qtop + 30, 58, L, rd, H_RIM, ink=9)
    bed.rgb = bed.rgb * (1 - quilt.a[..., None]) + quilt.rgb; bed.a = np.maximum(bed.a, quilt.a)
    D.silhouette_rim(bed, rd, H_RIM, width=8, k=.6)
    hring = cv2.GaussianBlur(hring, (0, 0), .8) * (1 - quilt.a)
    bed.rgb = bed.rgb * (1 - hring[..., None] * .9) + np.array(INK, np.float32) * hring[..., None] * .9
    Lp = dict(sun=(1000, 1300), glow=[(1000, 1300, 700, (1, .72, .4), .5, 1.4), (540, 340, 380, (.6, .7, 1.0), .12, 1.6)],
              haze=[(900, 1920, "#ffb070", .06)], bloom=(.8, .35, (1, .8, .58)), vig=.24, vig_col=(.08, .05, .04))
    return [(bg, dict(blur=2.0)), (bed, {})], Lp, bed.a.copy()

def _s43_states():
    return U.step_states("s43", _s43_build, {"asleep": dict(), "mid": dict(mid=True), "turn": dict(turn=True)}, deps=(_s43_build, frosted_window, warm_wall), v=2,
                         median=40.0, ref="asleep", extra=CC_SRC)

def shot43(c, f, st):
    S = _s43_states()
    a = act(st, "boy")
    b = a.get("blend") if a.get("drawing_b") == "sleep_turn" else (1.0 if a.get("drawing") == "sleep_turn" else None)
    if b is None: b = U.prog(f, 4175, 12)
    dy = float(a.get("dy") or 0.0)
    with U.cam(c, st):      # a real in-between (head facing up), each drawing whole: no dissolve, so never two faces at once
        C.put(c, S["asleep" if b < .3 else ("mid" if b < .7 else "turn")], dy=dy)


# ============================================================================================== the window family (44, 46)
STAKE = CC.Yard.cam("STAKEOUT_CAM")

def window_quad(cam):
    x0, x1, y0, y1 = CC.WINDOW; z = CC.HOUSE_Z - .02
    return [cam.pt((x0, y1, z)), cam.pt((x1, y1, z)), cam.pt((x1, y0, z)), cam.pt((x0, y0, z))]

def window_family(p, cam, lean=0.0, laugh=True):
    """the boy, mum and dad at their table behind the lit window (tiny, warm): chest-up ball heads, laughing; lean 0..1 = all three lean back"""
    q = window_quad(cam); wm = rast(poly(q)).full()
    (ax, ay), (bx, by), (cx_, cy_), (dx, dy_) = q
    wdt = bx - ax; hgt = dy_ - ay
    p.grad(poly(q), [(0, "#ffd890"), (1, "#e08a40")], (0, ay), (0, dy_))
    p.flat(poly([(ax, ay + hgt * .78), (bx, by + hgt * .78), (cx_, cy_), (dx, dy_)]), "#8a4a24", clip=wm)            # their table edge
    for k, (u, who, col) in enumerate(((.22, "mum", "#7a9a6a"), (.5, "boy", "#d8a32a"), (.78, "dad", "#7a3a5a"))):
        r = hgt * (.12 if who == "boy" else .14)
        hx = ax + wdt * u - lean * r * .4 * (1 if u > .5 else -1); hy = ay + hgt * (.42 if who != "boy" else .5) - lean * r * .35
        p.flat(ellipse(hx, hy + r * 2.0, r * 1.5, r * 1.3), col, clip=wm)
        p.ink(ellipse(hx, hy + r * 2.0, r * 1.5, r * 1.3), 1.4, "#3a1a10", clip=wm)
        p.flat(ellipse(hx, hy, r, r), "#fff4e4", clip=wm); p.ink(ellipse(hx, hy, r, r), 1.4, "#3a1a10", clip=wm)
        hair = {"mum": "#6a3a1a", "dad": "#3a2a20", "boy": "#6a4128"}[who]
        p.flat(ellipse(hx, hy - r * .55, r * .95, r * .5), hair, clip=wm)
        for sg in (-1, 1):
            p.stroke([(hx + sg * r * .45 - r * .18, hy - r * .02), (hx + sg * r * .45, hy - r * .14), (hx + sg * r * .45 + r * .18, hy - r * .02)], 1.3, 1.3, "#2a1410",
                     clip=wm, taper=(0, 0))
        if laugh: p.flat(ellipse(hx, hy + r * .42, r * .34, r * .22 + lean * r * .08), "#5a1a14", clip=wm)
        else: p.stroke([(hx - r * .3, hy + r * .35), (hx, hy + r * .48), (hx + r * .3, hy + r * .35)], 1.3, 1.3, "#2a1410", clip=wm, taper=(0, 0))
    mx = (ax + bx) / 2
    p.stroke([(mx, ay), ((cx_ + dx) / 2, dy_)], 3, 3, "#e8dccb", clip=wm, taper=(0, 0))       # the window's middle bar over them
    p.flat(poly(q), "#ffffff", alpha=.08, clip=wm)                                              # the glass

# ============================================================================================== SHOT 44
# pushed in from the stake-out (same eye, a long lens): the lit window fills half the frame width, the family at their table inside it,
# laughing; the snowy sill and the dark snowy yard edge across the foreground
S44_CAM = dict(eye=(.62, 2.02, -.92), target=(3.5, 1.5, 14.0), f=4400, cy=760)
S44_INSET = .085                     # the window frame's width in world units (the glass inside it)

def _s44_cam():
    return CC.Yard.cam_at(S44_CAM["eye"], S44_CAM["target"], f=S44_CAM["f"], cy=S44_CAM["cy"])

def glass_quad(cam, inset=S44_INSET):
    x0, x1, y0, y1 = CC.WINDOW; z = CC.HOUSE_Z - .02
    return [cam.pt((x0 + inset, y1 - inset, z)), cam.pt((x1 - inset, y1 - inset, z)), cam.pt((x1 - inset, y0 + inset, z)), cam.pt((x0 + inset, y0 + inset, z))]

def interior(lean=0.0):
    """the room behind the window as its own little picture (1080 x 787, the glass's shape): warm wall and lamp, mum, the boy and dad
    chest-up round the table, laughing (lean 1: heads thrown back, mouths wide), the table edge with the cocoa mug"""
    IH = 787
    L, rd = (.5, -.45, .75), (.75, -.65)
    p = Plane()
    form(p, poly([(-60, -60), (1140, -60), (1140, IH + 60), (-60, IH + 60)]), "#d89a5a", light=L, shade="#6a3a20", core=-.6, grad=.6, ink=0, R=500)
    p.add(ellipse(900, 60, 360, 260), "#ffe0a0", alpha=.55, blur=120)                                   # the lamp's pool on the wall
    form(p, poly([(60, 120), (300, 120), (300, 300), (60, 300)]), "#8a5a3a", light=L, shade="#3a2010", core=.1, ink=6, R=10)   # a picture
    p.flat(poly([(80, 140), (280, 140), (280, 280), (80, 280)]), "#e8c890", alpha=.9)
    p.flat(spline([(90, 260), (150, 200), (200, 240), (270, 190), (270, 270), (90, 270)], t=.4), "#7a9a6a", alpha=.9)
    fig = Plane()
    sp = dict(eyes="happy", mouth="laugh" if lean > .5 else "smile", brows="up")
    tb = -12 if lean > .5 else 0
    C.person(fig, "mum", 225, 440 + tb, 200, 28, 4 + tb, dict(sp), L, rd, H_RIM, ink=11, bottom=6)
    C.person(fig, "dad", 830, 420 + tb, 215, -22, 4 + tb, dict(sp), L, rd, H_RIM, ink=11, bottom=6)
    D.silhouette_rim(fig, rd, H_RIM, width=6, k=.7)
    over(p, fig)
    boy = Plane()
    CC.boy(boy, 445, 505 + tb, 185, 10, 4 + tb, CC.BSPEC(eyes="happy", mouth="laugh" if lean > .5 else "smile", brows="up"), L, rd, ink=9, bottom=6,
           cap=False, jumper=True)
    D.silhouette_rim(boy, rd, H_RIM, width=6, k=.7)
    over(p, boy)
    form(p, poly([(-60, 680), (1140, 680), (1140, IH + 60), (-60, IH + 60)]), "#9a6238", light=L, shade="#4a2614", core=-.5, grad=.7, ink=8, R=200)
    form(p, poly([(560, 600), (650, 600), (645, 690), (565, 690)]), "#c84a3a", light=L, shade="#5a1a10", core=.1, grad=.6, ink=6, R=14)
    form(p, ellipse(605, 600, 45, 12), "#6a3a1a", light=L, shade="#2a1208", core=.1, ink=5, R=8)
    form(p, ellipse(860, 740, 150, 36), "#f4ece0", light=L, shade="#9a8a78", core=.1, ink=6, R=20)
    p.rgb = np.clip(p.rgb, 0, None)
    return p, IH

def warp_into(src, IH, quad):
    """perspective-warp a W x IH picture into a screen quad (tl, tr, br, bl), clipped to it"""
    M = cv2.getPerspectiveTransform(np.float32([(0, 0), (W, 0), (W, IH), (0, IH)]), np.float32(quad))
    q = Plane()
    q.rgb = cv2.warpPerspective(src.rgb[:IH], M, (W, H), flags=cv2.INTER_AREA, borderValue=0)
    q.a = cv2.warpPerspective(src.a[:IH], M, (W, H), flags=cv2.INTER_AREA, borderValue=0)
    m = rast(poly(quad)).full()
    q.rgb *= m[..., None]; q.a *= m
    return q

def _s44_bg():
    cam = _s44_cam()
    bg, r = yard_plane(cam, "winter_night", stone="under_snow", feeder=True)
    oc = np.clip(r["occl"], 0, 1)
    snow_mottle(bg, np.ones((H, W), np.float32), 440, k=.24, shade="#3a5a8a", lift="#5a7ab0")
    bg.rgb *= np.array([.86, 1.0, .98], np.float32)          # night slate-blue, never lavender: take red out of the wall and the snow
    return bg, r

def _s44_build(lean=False):
    cam = _s44_cam()
    bg, r = _memo("s44bg", _s44_bg)
    q = glass_quad(cam)
    room, IH = interior(1.0 if lean else 0.0)
    over(bg, warp_into(room, IH, q))
    (ax, ay), (bx, by), (cx_, cy_), (dx, dy_) = q
    win = Plane()
    # curtains drawn back to the sides (lit from behind: warm, translucent), the cross bars, the glass's cold sheen
    for sg in (-1, 1):
        xe = ax if sg < 0 else bx; xi = xe - sg * (bx - ax) * .17
        cur = poly([(xe, ay), (xi, ay), (xi + sg * 30, (ay + dy_) * .5), (xe - sg * (bx - ax) * .06, dy_), (xe, dy_)])
        win.flat(cur, "#f4d8a8", alpha=.6)
        for k in range(4):
            xx = xe - sg * (bx - ax) * (.03 + k * .035)
            win.stroke([(xx, ay), (xx + sg * 8, (ay + dy_) / 2), (xx + sg * 4, dy_)], 5, 3, "#b88a58", alpha=.45, clip=rast(cur).full(), taper=(0, 0))
    mx = (ax + bx) / 2; ym = ay + (dy_ - ay) * .17
    for a_, b_ in (((mx, ay), (mx, dy_)), ((ax, ym), (bx, ym))):
        win.stroke([a_, b_], 16, 16, "#e8dccb", taper=(0, 0)); win.stroke([a_, b_], 16, 16, "#3a2a24", alpha=.0, taper=(0, 0))
    win.ink(poly([(mx - 8, ay), (mx + 8, ay), (mx + 8, dy_), (mx - 8, dy_)]), 2.5, "#3a2a24", alpha=.7)
    win.ink(poly([(ax, ym - 8), (bx, ym - 8), (bx, ym + 8), (ax, ym + 8)]), 2.5, "#3a2a24", alpha=.7)
    win.flat(poly([(ax + 60, ay), (ax + 160, ay), (ax + 20, dy_), (ax - 80, dy_)]), "#c8d8ff", alpha=.07, clip=rast(poly(q)).full())
    over(bg, win)
    # the snowy sill: a deep soft pad along the ledge, lit warm from the room above, icicles under it
    sy = dy_ + 64
    sill = Plane()
    form(sill, poly([(ax - 70, sy - 30), (bx + 70, sy - 30), (bx + 82, sy + 14), (ax - 82, sy + 14)]), "#5a6488", light=(.2, -.8, .5), shade="#262c48",
         core=.1, ink=6, R=8)
    pad = spline([(ax - 84, sy - 26), (ax - 40, sy - 62), (ax + 200, sy - 70), (mx, sy - 76), (bx - 160, sy - 74), (bx + 40, sy - 60), (bx + 86, sy - 24),
                  (bx + 80, sy + 6), (ax - 80, sy + 6)], t=.45)
    pm = form(sill, pad, "#dfe6f6", light=(.1, -.9, .4), shade="#6a7aa8", core=.2, grad=.6, ink=3, R=26)
    sill.add(ellipse(mx, sy - 64, (bx - ax) * .5, 22), "#ffc070", alpha=.55, blur=16, clip=pm.full())         # the window's warm light on the snow
    rr = np.random.default_rng(44)
    for x in np.sort(rr.uniform(ax - 60, bx + 60, 13)):
        ln = rr.uniform(14, 80) ** 1.0; w_ = rr.uniform(4, 9)
        form(sill, poly([(x - w_, sy + 10), (x + w_, sy + 10), (x + rr.uniform(-2, 2), sy + 10 + ln)]), "#d8e4fa", light=(.2, -.8, .5), shade="#6a7aa8",
             core=.1, ink=2, R=w_)
    over(bg, sill)
    # the warm pool the window throws on the snow at the foot of the wall
    gx, gy = cam.pt((3.5, 0.02, CC.HOUSE_Z - 1.4))
    bg.add(ellipse(gx, gy, 420, 90), "#ffb060", alpha=.3, blur=60)
    # the dark night yard edge in front: the hedge top under snow, close and soft, across the bottom of the frame
    near = Plane()
    tops = [(-80, 1640), (120, 1590), (300, 1622), (520, 1570), (760, 1612), (960, 1560), (1160, 1600)]
    hed = spline(tops + [(1160, 2000), (-80, 2000)], t=.5)
    hm = form(near, hed, "#1e2a40", light=(.3, -.7, .6), shade="#0a0e18", core=.1, grad=.5, ink=0, R=80).full()
    snow_mottle(near, hm, 441, k=.35, shade="#05070c", lift="#3a4a6a")
    for k in range(26):        # leaf clumps under the snow, the window's warm light catching a few tops
        x = rr.uniform(-40, 1120); y = rr.uniform(1680, 1900)
        near.flat(ellipse(x, y, rr.uniform(40, 90), rr.uniform(26, 50)), "#0a0e16", alpha=.5, blur=8, clip=hm)
        near.add(ellipse(x - 10, y - 24, rr.uniform(20, 50), 10), "#5a4a40", alpha=.35, blur=6, clip=hm)
    capl = [(x, y - 26) for x, y in tops]; capb = [(x, y + 34 + 18 * math.sin(i * 1.7)) for i, (x, y) in enumerate(tops)][::-1]
    cap = spline(capl + capb, t=.5)
    cm_ = form(near, cap, "#c8d2ea", light=(.1, -.9, .4), shade="#4a5a88", core=.3, grad=.7, ink=0, R=40).full()
    snow_mottle(near, cm_, 442, k=.25)
    near.stroke(capl, 7, 4, "#ffc890", alpha=.6, blur=2, clip=cm_, taper=(.1, .1))           # the window's warm light along the top
    wx, wy = (ax + cx_) / 2, (ay + cy_) / 2
    Lp = dict(sun=(wx, wy), glow=[(wx, wy, 420, (1, .72, .38), .45, 1.4), (wx, wy, 760, (1, .66, .34), .06, 1.8)],
              haze=[(1100, 1500, "#3a5a8a", .1)], bloom=(.75, .4, (1, .8, .55)), vig=.24, vig_col=(.03, .05, .1), sat=1.1)
    return [(bg, {}), (near, dict(blur=5.0))], Lp, np.clip(near.a, 0, 1)

def _s44_states():
    return U.step_states("s44", _s44_build, {"table": dict(), "lean": dict(lean=True)},
                         deps=(_s44_build, _s44_bg, _s44_cam, glass_quad, interior, warp_into, yard_plane) + SNOW_DEPS, v=3, median=34.0, ref="table", extra=CC_SRC)

def shot44(c, f, st):
    S = _s44_states()
    a = act(st, "family")
    b = a.get("blend") if a.get("drawing_b") == "laugh_lean" else (1.0 if a.get("drawing") == "laugh_lean" else None)
    if b is None: b = U.prog(f, 4284, 12)
    fl = light(st, "window", 0.0)
    with U.cam(c, st):
        C.put(c, S["table"])
        if b > .01: C.put(c, S["lean"], alpha=min(1.0, b))
        wx, wy = _s44_cam().pt(((CC.WINDOW[0] + CC.WINDOW[1]) / 2, (CC.WINDOW[2] + CC.WINDOW[3]) / 2, CC.HOUSE_Z))
        pt = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(1, .75, .4, max(0.0, .06 + fl)))
        pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 120)); c.drawCircle(wx, wy, 320, pt)
        U.snow_fall(c, f, (-40, -40, W + 40, H + 40), n=40, seed=44, size=(2, 5), speed=(1.0, 2.2), col=(.85, .9, 1, .7), drift=.4)


# ============================================================================================== SHOT 45
S45_L, S45_RD = (.45, -.4, .8), (-.7, -.7)

def _s45_build(boy_open=True, fam_open=True):
    L, rd = S45_L, S45_RD
    bg = Plane(); warm_wall(bg, L, seed=45)
    xx_ = np.arange(W, dtype=np.float32)[None, :]; yy0 = np.arange(H, dtype=np.float32)[:, None]
    bg.multiply(Mask((np.clip((xx_ - 640) / 440, 0, 1) * .5 * np.clip((yy0 - 300) / 300, 0, 1)).astype(np.float32), 0, 0), (.55, .38, .26))  # away from the window light
    form(bg, poly([(860, 700), (1040, 700), (1040, 940), (860, 940)]), "#7a4a2a", light=L, shade="#3a1a0a", core=.1, ink=8, R=10)      # a framed drawing
    bg.flat(poly([(880, 720), (1020, 720), (1020, 920), (880, 920)]), "#f0e4cc", alpha=.95)
    bg.stroke([(900, 880), (940, 800), (980, 860), (1000, 760)], 6, 4, "#c84a3a", alpha=.9, taper=(.2, .2))                          # (the boy's)
    bg.flat(ellipse(960, 760, 26, 26), "#e8b030", alpha=.9)
    snow_mottle(bg, np.ones((H, W), np.float32), 451, k=.16, shade="#7a4a2a", lift="#ffd8a0")
    frosted_window(bg, 120, 180, 960, 600, L, fence=False)
    # the feeder outside with two sparrows
    form(bg, poly([(600, 300), (700, 300), (690, 380), (610, 380)]), "#c8a060", light=L, shade="#5a3a10", core=.1, ink=5, R=8)
    bg.stroke([(650, 180), (650, 300)], 3, 3, "#2a2a30", taper=(0, 0))
    for (sx, sy, fl) in ((590, 372, -1), (712, 370, 1)):
        form(bg, ellipse(sx, sy, 26, 20), "#8a6a48", light=L, shade="#3a2614", core=.1, ink=4, R=8)
        form(bg, ellipse(sx + fl * 18, sy - 18, 14, 13), "#9a7a58", light=L, shade="#3a2614", core=.1, ink=4, R=6)
        bg.flat(poly([(sx + fl * 30, sy - 20), (sx + fl * 40, sy - 17), (sx + fl * 30, sy - 14)]), "#3a3030")
    hanging = Plane()
    fig = Plane()
    sp_f = dict(eyes="happy", mouth="laugh" if fam_open else "open", brows="up")
    C.person(fig, "dad", 470, 520, 135, 24, 4, dict(sp_f), L, rd, H_RIM, ink=11, bottom=6)
    C.person(fig, "mum", 250, 640, 150, 30, 2, dict(sp_f), L, rd, H_RIM, ink=11, bottom=6)
    D.silhouette_rim(fig, rd, H_RIM, width=8, k=.7)
    boy = Plane()
    CC.boy(boy, 720, 760, 190, -24, 4, CC.BSPEC(eyes="happy", mouth="laugh" if boy_open else "smile", brows="up"), L, rd, ink=13, bottom=6, cap=False,
           jumper=True, arms=[dict(sh="left", hand=(620, 1140), bend=.2), dict(sh="right", hand=(800, 1150), bend=-.2)])
    tab = Plane()
    form(tab, poly([(-60, 1180), (1140, 1180), (1140, 1980), (-60, 1980)]), "#9a6238", light=L, shade="#4a2614", core=-.5, grad=.7, ink=10, R=400)
    for k in range(8):     # the planks running toward us, the lamp falling off toward the bottom of the frame
        y = 1200 + k * k * 12 + k * 20
        tab.stroke([(-60, y), (1140, y + 6)], 3 + k * .5, 3 + k * .5, "#4a2614", alpha=.4, taper=(0, 0))
    for x in (160, 420, 900):
        tab.stroke([(x, 1185), (x - 60 + (x - 540) * .3, 1990)], 3, 2, "#5a3018", alpha=.3, taper=(0, 0))
    yy_ = np.arange(H, dtype=np.float32)[:, None]
    tab.multiply(Mask((np.clip((yy_ - 1250) / 700, 0, 1) * .55 * tab.a).astype(np.float32), 0, 0), (.45, .3, .22))
    tab.add(ellipse(300, 1260, 420, 90), "#ffd8a0", alpha=.35, blur=60, clip=tab.a.copy())          # the lamp's pool on the near table
    # the family's things on the table: mum's and dad's mugs with steam, a plate of biscuits, crumbs, a spoon
    for (mx, my, col) in ((150, 1240, "#5f8a86"), (420, 1215, "#e6c48a")):
        tab.multiply(ellipse(mx + 10, my + 66, 80, 18), (.4, .26, .18), alpha=.6, blur=8)
        form(tab, poly([(mx - 62, my - 50), (mx + 62, my - 50), (mx + 56, my + 64), (mx - 56, my + 64)]), col, light=L, shade=mix(col, "#000000", .6),
             core=.1, grad=.6, ink=8, R=16)
        form(tab, ellipse(mx, my - 50, 62, 15), "#6a3a1a", light=L, shade="#2a1208", core=.1, ink=6, R=8)
        for j in range(2):
            tab.stroke([(mx - 14 + j * 26, my - 70), (mx - 24 + j * 26, my - 120), (mx - 8 + j * 26, my - 170)], 5, 2, "#fff0dc", alpha=.3, taper=(0, .8))
    tab.multiply(ellipse(290, 1690, 220, 50), (.4, .26, .18), alpha=.6, blur=12)
    form(tab, ellipse(280, 1660, 200, 60), "#f4ece0", light=L, shade="#9a8a78", core=.1, ink=7, R=30)          # a plate
    for (bx, by) in ((220, 1650), (300, 1640), (350, 1670), (250, 1680)):
        form(tab, ellipse(bx, by, 46, 18), "#d8a050", light=L, shade="#7a4a18", core=.1, ink=5, R=10)         # biscuits
    rr_ = np.random.default_rng(45)
    for _ in range(26):
        tab.flat(ellipse(rr_.uniform(80, 1000), rr_.uniform(1300, 1850), 4, 3), "#e8c080", alpha=.8)
    form(tab, poly([(600, 1500), (980, 1440), (986, 1458), (606, 1520)]), "#c8c4c0", light=L, shade="#6a6460", spec=(.6, 10), ink=5, R=6)     # a spoon
    form(tab, ellipse(1000, 1446, 40, 22, -8), "#d8d4d0", light=L, shade="#6a6460", spec=(.6, 10), ink=5, R=10)
    mug = Plane()
    form(mug, poly([(640, 1010), (780, 1010), (772, 1180), (648, 1180)]), "#c84a3a", light=L, shade="#5a1a10", core=.1, grad=.6, ink=9, R=20)
    form(mug, ellipse(710, 1010, 70, 18), "#6a3a1a", light=L, shade="#2a1208", core=.1, ink=7, R=10)              # the cocoa
    for k in range(3):
        mug.stroke([(690 + k * 20, 990), (680 + k * 20, 940), (700 + k * 20, 890)], 5, 2, "#fff0dc", alpha=.35, taper=(0, .8))   # steam
    C.ball_hand(mug, 630, 1110, 52, L, rd, H_RIM, ink=9); C.ball_hand(mug, 792, 1112, 52, L, rd, H_RIM, ink=9)
    D.silhouette_rim(boy, rd, H_RIM, width=10, k=.75)
    over(tab, mug)                  # the table in FRONT of him (he sits behind it), the mug and his hands on it
    occl = np.clip(fig.a + boy.a, 0, 1)
    Lp = dict(sun=(140, 200), glow=[(140, 200, 700, (1, .74, .44), .5, 1.4)], haze=[(0, 1200, "#ffb070", .06)], bloom=(.8, .35, (1, .8, .58)), vig=.22,
              vig_col=(.08, .05, .04))
    return [(bg, dict(blur=4.0)), (fig, dict(blur=1.0)), (boy, {}), (tab, {})], Lp, occl

def _s45_states():
    g = {"b%d_f%d" % (bo, fo): dict(boy_open=bool(bo), fam_open=bool(fo)) for bo in (0, 1) for fo in (0, 1)}
    return U.step_states("s45", _s45_build, g, deps=(_s45_build, frosted_window, warm_wall), v=2, median=40.0, ref="b1_f1", extra=CC_SRC)

def shot45(c, f, st):
    S = _s45_states()
    bm = act(st, "boy").get("mouth"); fm = act(st, "family").get("mouth")
    bo = 1 if (bm == "laugh_open" if bm else (f // 8) % 2 == 0) else 0
    fo = 1 if (fm == "laugh_open" if fm else ((f - 4) // 8) % 2 == 0) else 0
    with U.cam(c, st):
        C.put(c, S["b%d_f%d" % (bo, fo)], dy=float(act(st, "boy").get("bob") or 0.0) * .5)


# ============================================================================================== SHOT 46
# the moral's key picture: the holder BIG on the left, sat hunched on the fence post exactly like the crow on its stake-out (collar up,
# beanie frosted, arms wrapped round himself, breath fogging), three-quarter front so the face reads, his eyes on the warm window beyond
S46_CAM = dict(eye=(-1.2, 1.75, -2.6), target=(1.2, 1.7, 14.0), f=1700, cy=900)
S46_HEAD = (400, 600, 166)          # head centre and radius (px)
S46_POST = (404, 1236, 400)          # cap centre x, cap top y, cap width
S46_L, S46_RD = (.55, -.35, .75), (.8, -.6)       # the cold moon fill from the left-front; the window's warm rim from the right (rd)

def _s46_bg():
    cam = CC.Yard.cam_at(S46_CAM["eye"], S46_CAM["target"], f=S46_CAM["f"], cy=S46_CAM["cy"])
    bg, r = yard_plane(cam, "winter_night", blur=3.0, stone="under_snow", feeder=True, skip=("post", "fence"))
    snow_mottle(bg, np.ones((H, W), np.float32), 460, k=.24, shade="#3a5a8a", lift="#5a7ab0")
    snow_mottle(bg, cv2.GaussianBlur(1 - np.clip(r["occl"], 0, 1).astype(np.float32), (0, 0), 6), 461, k=.3, shade="#1a2a4a", lift="#4a6a9a")
    bg.rgb *= np.array([.86, 1.0, .98], np.float32)
    # the fence running off to the left from his post: the top rail under snow and the picket tops, soft (nearer than the house)
    fn = Plane()
    for k in range(5):
        x = 260 - k * 130
        fn.flat(poly([(x - 26, 1250), (x + 26, 1250), (x + 26, 1500), (x - 26, 1500)]), "#1a2034")
        fn.flat(poly([(x - 26, 1250), (x, 1226), (x + 26, 1250)]), "#1a2034")
        fn.flat(ellipse(x, 1238, 30, 12), "#b8c4e0", alpha=.9)
    fn.flat(poly([(-60, 1292), (300, 1292), (300, 1322), (-60, 1322)]), "#202842")
    fn.flat(poly([(-60, 1286), (300, 1286), (300, 1296), (-60, 1296)]), "#c0cce6", alpha=.9)
    fn.a *= np.clip((1520 - np.arange(H, dtype=np.float32)[:, None]) / 60, 0, 1)        # the pickets fade into the dark snow
    fn.rgb *= np.clip((1520 - np.arange(H, dtype=np.float32)[:, None]) / 60, 0, 1)[..., None]
    fn.rgb = cv2.GaussianBlur(fn.rgb, (0, 0), 2.0); fn.a = cv2.GaussianBlur(fn.a, (0, 0), 2.0)
    over(bg, fn)
    return bg, r

def seated_legs(p, cx, ytop, r, L, rd, rim, snow=False):
    """his legs as he sits on the cap: thighs coming forward over the front edge (foreshortened), knees, shins hanging down the front of
    the post, boots with snow on the toes"""
    TR, TR_SH = "#2a3040", "#0c0e16"
    for sg, dx in ((-1, -.55), (1, .55)):
        hx = cx + dx * r; ky = ytop + r * .55
        thigh = spline([(hx - r * .5, ytop - r * .25), (hx + r * .5, ytop - r * .25), (hx + r * .56, ky), (hx, ky + r * .3), (hx - r * .56, ky)], t=.6)
        form(p, thigh, TR, light=L, shade=TR_SH, core=.1, grad=.6, rim=rim, rim_dir=rd, rim_px=6, ink=10, R=r * .3)
        sx = hx + sg * r * .06
        shin = poly([(sx - r * .4, ky), (sx + r * .4, ky), (sx + r * .36, ky + r * 2.4), (sx - r * .36, ky + r * 2.4)])
        form(p, shin, TR, light=L, shade=TR_SH, core=-.2, grad=.6, rim=rim, rim_dir=rd, rim_px=6, ink=10, R=r * .2)
        form(p, ellipse(hx, ky, r * .5, r * .34), mix(TR, "#ffffff", .06), light=L, shade=TR_SH, core=.1, ink=8, R=r * .2)     # the knee
        by = ky + r * 2.45
        boot = spline([(sx - r * .44, by - r * .3), (sx + r * .44, by - r * .3), (sx + r * .52, by + r * .28), (sx + sg * r * .1, by + r * .4),
                       (sx - r * .52, by + r * .28)], t=.6)
        form(p, boot, "#4a3426", light=L, shade="#1a0e08", core=.1, grad=.6, rim=rim, rim_dir=rd, rim_px=5, ink=10, R=r * .15)
        p.flat(ellipse(sx, by - r * .12, r * .4, r * .1), "#e6eefc", alpha=.85 if snow else .55, blur=2)
        if snow:
            form(p, ellipse(hx, ytop - r * .1, r * .42, r * .1), "#eef4ff", light=(.2, -.8, .5), shade="#8a9ac0", core=.1, ink=3, R=6)

def _s46_build(snow=False, blink=False):
    bg, r = _memo("s46bg", _s46_bg)
    L, rd = S46_L, S46_RD
    hx, hy, rr = S46_HEAD
    px, pyt, pw = S46_POST
    near = Plane()
    post_cap_close(near, px, pyt, pw, L, rd, H_RIM, grooves=False, seed=46)
    contact(near, px, pyt + 50, pw * .4, 22, k=.7)
    legs = Plane(); seated_legs(legs, px, pyt + 40, rr * .6, L, rd, H_RIM, snow=snow)
    fig = Plane()
    sp = dict(eyes="closed" if blink else "open", lid=.35, brows="sad", mouth="flat", mouth_w=.45, look=(.85, -.05), mouth_lat=10, marks=("frost",))
    C.holder_fig(fig, hx, hy, rr, -28, 4, sp, L, rd, H_RIM, ink=12, bottom=3.9, hunch=1.0, roll=0, frost=.9 + (.1 if snow else 0), collar_up=True,
                 head_yaw=26)
    # his arms wrapped round himself against the cold: each sleeve crosses the chest, the ball hand tucked under the far arm
    for sg in (-1, 1):
        sh = (hx + sg * rr * 1.25, hy + rr * 1.55); hand = (hx - sg * rr * .7, hy + rr * 2.55)
        C.arm(fig, sh, hand, C.COAT, L, rd, H_RIM, rr * .3, ink=11, bend=.25 * sg)
        form(fig, ellipse(hand[0] - sg * rr * .05, hand[1], rr * .26, rr * .24), "#3e3a44", light=L, shade="#121016", core=.1, rim=H_RIM, rim_dir=rd,
             rim_px=4, ink=9, R=rr * .1)          # a dark woollen glove pushed under the other arm
    D.silhouette_rim(fig, rd, H_RIM, width=12, k=.85)
    if snow:    # fresh snow settled along every upward-facing top: the beanie crown, the shoulders, the folded arms
        a_ = fig.a
        top = np.clip(a_ - np.roll(a_, 16, axis=0), 0, 1) * a_
        yy = np.arange(H, dtype=np.float32)[:, None]
        top *= (yy < hy + rr * 2.2)
        top = cv2.GaussianBlur(top, (0, 0), 2.0)
        sn = Plane(); sn.rgb = (np.ones((H, W, 3), np.float32) * np.array([.92, .95, 1.0], np.float32)) * top[..., None]; sn.a = top
        over(fig, sn)
    D.silhouette_rim(legs, rd, H_RIM, width=8, k=.6)
    over(near, legs); over(near, fig)
    wx, wy = r["pts"]["window"]
    Lp = dict(sun=(wx, wy), glow=[(wx, wy, 300, (1, .72, .38), .55, 1.4), (wx, wy, 700, (1, .62, .32), .1, 1.8)],
              haze=[(900, 1300, "#3a5a8a", .1)], bloom=(.75, .4, (1, .8, .55)), vig=.24, vig_col=(.03, .05, .1), sat=1.05)
    return [(bg, {}), (near, {})], Lp, np.clip(near.a, 0, 1)

def _s46_states():
    return U.step_states("s46", _s46_build, {"a": dict(), "snow": dict(snow=True), "a_b": dict(blink=True), "snow_b": dict(snow=True, blink=True)},
                         deps=(_s46_build, _s46_bg, seated_legs, post_cap_close, yard_plane) + SNOW_DEPS, v=2, median=34.0, ref="a", extra=CC_SRC)

def shot46(c, f, st):
    S = _s46_states()
    a = act(st, "holder")
    sn = a.get("snowfall"); sn = U.prog(f, 4466, 20) if sn is None else float(sn)
    bl = U.blink(st, "holder", f, (4463,))
    k0, k1 = ("a_b", "snow_b") if bl else ("a", "snow")
    fog = a.get("fog")
    with U.cam(c, st):
        C.put(c, S[k0])
        if sn > .01: C.put(c, S[k1], alpha=min(1.0, sn))
        hx, hy, rr = S46_HEAD
        ft = float(fog) * .8 + .1 if fog and fog < 1 else (.5 if fog else ((f - 4417) % 110) / 80.0)
        breath_fog(c, hx + rr * .45, hy + rr * .5, ft, scale=.9)
        U.snow_fall(c, f, (-40, -40, W + 40, H + 40), n=50, seed=46, size=(2, 6), speed=(1.0, 2.4), col=(.85, .9, 1, .75), drift=.4)


# ============================================================================================== SHOT 47
S47_HEAD = (520, 700, 280)
S47_CAMY = dict(eye=(-.1, 1.9, .55), target=(1.4, 1.5, 14.0), f=1500)

def _s47_bg():
    cam = CC.Yard.cam_at(S47_CAMY["eye"], S47_CAMY["target"], f=S47_CAMY["f"])
    return yard_plane(cam, "winter_night", blur=12.0, stone="under_snow", skip=("post",))

def _s47_build():
    bg, r = _memo("s47bg", _s47_bg)
    hx, hy, rr = S47_HEAD
    fig = Plane()
    look = (.85, -.05)
    sp = dict(eyes="open", lid=.28, brows="sad", mouth="flat", mouth_w=.5, look=look, mouth_lat=-30)
    C.holder_fig(fig, hx, hy, rr, -30, -8, sp, (.4, -.3, .85), (.7, -.7), "#c8d8ff", ink=15, bottom=4.0, hunch=.9, frost=1.0, collar_up=True)
    import shots_C as SC
    SC.face_form(fig, hx, hy, rr, lit=(.75, -.6), warm="#ffb870")
    SC.coat_falloff(fig, hx, hy, rr, warm="#a07a58")
    # the warm window reflected small in each eye (the rhyme of the boy in the crow's eye)
    for sg in (-1, 1):
        ex, ey, ez = K.on_ball(hx, hy, rr, sg * 26, -2, -30, -8)
        if ez <= 0: continue
        ex += look[0] * rr * .06; ey += look[1] * rr * .06 - rr * .01
        fig.flat(poly([(ex - 9, ey - 7), (ex + 9, ey - 7), (ex + 9, ey + 7), (ex - 9, ey + 7)]), "#ffc870", alpha=.95)
        fig.stroke([(ex, ey - 7), (ex, ey + 7)], 1.6, 1.6, "#5a3010", taper=(0, 0))
        fig.flat(ellipse(ex - 14, ey - 14, 5, 5), "#ffffff", alpha=.9)
    D.silhouette_rim(fig, (.7, -.7), "#c8d8ff", width=14, k=.85)
    Lp = dict(sun=(980, 560), glow=[(980, 560, 380, (1, .7, .36), .35, 1.5)], haze=[(0, 600, "#6a7aa8", .06)], bloom=(.75, .4, (1, .8, .55)), vig=.26,
              vig_col=(.04, .05, .1))
    return [(bg, {}), (fig, {})], Lp, fig.a.copy()

def _s47_states():
    return U.step_states("s47", _s47_build, {"a": dict()}, deps=(_s47_build, _s47_bg, yard_plane), v=2, median=34.0, ref="a", extra=CC_SRC + "ff2")

def shot47(c, f, st):
    S = _s47_states()
    fog = act(st, "holder").get("fog")
    if fog is None: fog = min(1.0, max(0.0, (f - 4562) / 40.0))
    with U.cam(c, st):
        C.put(c, S["a"])
        hx, hy, rr = S47_HEAD
        if 0 < fog < 1: breath_fog(c, hx + rr * .55, hy + rr * .45, fog, scale=1.6)
        U.snow_fall(c, f, (-40, -40, W + 40, 700), n=40, seed=47, size=(2, 6), speed=(1.0, 2.4), col=(.85, .9, 1, .75), drift=.4)


SHOTS = {31: shot31, 32: shot32, 33: shot33, 34: shot34, 35: shot35, 43: shot43, 44: shot44, 45: shot45, 46: shot46, 47: shot47}

SNOW_DEPS = (contact_of, ridges, lee, _noise, _amask, snow_mottle, snow_top, prints_trail, snow_dress, contact, snow_mask_of)
