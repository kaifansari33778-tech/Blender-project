"""cast_story.py - well_thrown: the father, the son, the mother, the villagers, their props and the village.
Every shot uses these, so nobody changes. Old mountain village, timeless: plain wool, no buttons."""
from shotkit import *
on_ball = G.on_ball
_beard = G.short_beard
def _short_beard(*a, **k):      # a trimmed beard low on the jaw, no moustache: the mouth stays readable
    k["top"] = -62; k["moustache"] = False; return _beard(*a, **k)
G.short_beard = _short_beard

LOOKS = dict(
    father=dict(top="robe", col="#6b4a32", sh="#2e1c12", cuff="#4a3424", cuff_sh="#22160c", hair="short", hair_col="#1c1414", hair_sh="#080404",
                w=1.16, hem=False, brows="angry"),
    son=dict(top="robe", col="#5a7fa6", sh="#26405e", cuff="#4a6a8c", cuff_sh="#1e3048", hair="tousled", hair_col="#7a4a26", hair_sh="#3a200e", w=.92, hem=False),
    mother=dict(top="robe", col="#d6a23a", sh="#7a4e14", cuff="#c48e2c", cuff_sh="#6a420e", hair="bob", hair_col="#a32a2e", hair_sh="#4e0c14", w=1.0, hem=False),
    man1=dict(top="robe", col="#7a5a8a", sh="#352442", cuff="#5a3a2a", cuff_sh="#2a1810", hair="short", hair_col="#3a2618", hair_sh="#140a04", w=1.12, hem=False),
    man2=dict(top="robe", col="#4e7a5a", sh="#1e3a26", cuff="#6a4a2a", cuff_sh="#2e1e10", hair="bald", hair_col="#5a4030", hair_sh="#2a1a10", w=1.18, hem=False),
    man3=dict(top="robe", col="#a8583a", sh="#4e2014", cuff="#6a4a2a", cuff_sh="#2e1e10", hair="curly", hair_col="#2a1c14", hair_sh="#0e0806", w=1.08, hem=False),
    woman1=dict(top="robe", col="#4a6a8a", sh="#1e2e44", cuff="#4a6a8a", cuff_sh="#1e2e44", hair="bob", hair_col="#e6d8b8", hair_sh="#8a7a5a", w=1.0, hem=False),
)
SHEEP, SHEEP_SH = "#cbb594", "#6a5636"
APRON, APRON_SH = "#8a5a36", "#3e2414"
SCARF, SCARF_SH = "#a32a2e", "#4e0c14"


def robe(p, look, hx, hy, r, yaw, L, rd, bottom):
    """long cloth over the body: one hard shadow shape down the far side, a few folds, a belt"""
    m = np.clip(p.a, 0, 1).astype(np.float32); s = math.sin(math.radians(yaw)); w = look["w"]; ft = min(hy + r * bottom, H + 60)
    i = max(1, int(ink_for(r) * .8)); m = cv2.erode(m, np.ones((2 * i + 1, 2 * i + 1), np.uint8)); d = 1 if L[0] < 0 else -1
    p.flat(poly([(0, hy), (W, hy), (W, H), (0, H)]), look["col"], clip=m)
    p.flat(spline([(hx + d * r * .98 * w, hy + r * 1.0), (hx + d * r * .70 * w, hy + r * 2.0), (hx + d * r * .84 * w, hy + r * 3.3), (hx + d * r * .64 * w, hy + r * 4.8), (hx + d * r * .70 * w, ft),
                   (hx + d * r * 3, ft), (hx + d * r * 3, hy + r)], t=.7), mix(look["col"], look["sh"], .62), clip=m)
    p.flat(ellipse(hx - d * r * .05, hy + r * .98, r * 1.0, r * .34), mix(look["col"], look["sh"], .62), clip=m)
    for u, k in ((-.62, .5), (-.22, .9), (.2, .9), (.6, .5)):
        x = hx + u * r * w + s * r * .15; q = lambda t: (x + u * r * .24 * t, hy + r * (2.3 + k * .3) + (ft - hy - r * (2.3 + k * .3)) * t)
        p.stroke([q(0), q(.5), q(1)], r * .04, r * .10, mix(look["col"], look["sh"], .75), clip=m, taper=(.6, 0))
    y = hy + r * 3.55; band = [(hx - r * 1.6, y - r * .06), (hx, y + r * .12), (hx + r * 1.6, y - r * .06)]
    p.stroke(band, r * .30, r * .30, INK_W, clip=m, taper=(0, 0)); p.stroke(band, r * .20, r * .20, look["cuff"], clip=m, taper=(0, 0))
    return m


def vest(p, m, hx, hy, r, yaw, L, rd):
    """the father's sheepskin vest: two fleecy panels down the front, open in the middle (no buttons)"""
    s = math.sin(math.radians(yaw)) if abs(yaw) < 100 else 0.0; cx = hx + s * r * .28
    if abs(yaw) > 120:   # from behind: one fleece back panel
        sh = poly([(hx - r * 1.05, hy + r * 1.2), (hx + r * 1.05, hy + r * 1.2), (hx + r * .95, hy + r * 3.4), (hx - r * .95, hy + r * 3.4)])
        form(p, sh, SHEEP, light=L, shade=SHEEP_SH, core=.12, ink=ink_for(r) * .7, rim=RIM, rim_dir=rd, rim_px=4, R=r * .3); return
    for side in (-1, 1):
        x0 = cx + side * r * .16; x1 = hx + side * r * 1.10
        sh = spline([(x0, hy + r * 1.02), (x1, hy + r * 1.18), (x1 - side * r * .05, hy + r * 2.4), (x1 - side * r * .12, hy + r * 3.45), (x0 + side * r * .05, hy + r * 3.45), (x0, hy + r * 2.2)], t=.6)
        form(p, sh, SHEEP, light=L, shade=SHEEP_SH, core=.12, ink=ink_for(r) * .75, rim=RIM, rim_dir=rd, rim_px=4, R=r * .3)
        for k in range(7):   # fleece tufts along the open edge
            yy = hy + r * (1.15 + k * .33); p.stroke([(x0 + side * r * .02, yy), (x0 + side * r * .10, yy + r * .08), (x0 + side * r * .02, yy + r * .16)], r * .028, r * .02, SHEEP_SH, alpha=.8, taper=(.2, .4))


def collar(p, hx, hy, r, yaw, L, rd):
    """the father's shaggy sheepskin collar lying on his shoulders"""
    s = math.sin(math.radians(yaw)) if abs(yaw) <= 90 else 0.0; y = hy + r * .98; x0 = hx + s * r * .16
    arc = lambda w, d, up: [(x0 + w * r * math.cos(t), y + r * up + d * r * math.sin(t)) for t in np.linspace(math.pi, 0, 19)]
    outer = arc(1.10, .78, .18); inner = arc(.60, .30, .02)[::-1]
    sh = []
    for k, (x, yy) in enumerate(outer): sh.append((x, yy + (r * .07 if k % 2 else 0)))       # shaggy lower edge
    form(p, poly(sh + inner), SHEEP, light=L, shade=SHEEP_SH, core=.12, rim=RIM, rim_dir=rd, rim_px=4, ink=ink_for(r) * .9, R=r * .3)
    for k in range(1, 18, 2):
        x, yy = outer[k]; p.stroke([(x, yy - r * .16), (x + r * .02, yy + r * .02)], r * .03, r * .015, SHEEP_SH, alpha=.7, taper=(.2, .5))


def ball_hand(p, x, y, hr, L, rd, cuff=None, cuff_sh=None, ang=90):
    """a round white mitt with a short cuff, for hands that come from behind another figure"""
    if cuff:
        a = math.radians(ang); d = np.array([math.cos(a), math.sin(a)]); n = np.array([-d[1], d[0]]); c = np.array([x, y]) + d * hr * .9
        q = [c + n * hr * .8, c + n * hr * .8 + d * hr * .9, c - n * hr * .8 + d * hr * .9, c - n * hr * .8]
        form(p, poly([tuple(v) for v in q]), cuff, light=L, shade=cuff_sh, ink=ink_for(hr * 3.3) * .8, R=hr * .3)
    form(p, ellipse(x, y, hr, hr), G.SKIN, light=L, shade=G.SKIN_SH, core=.15, rim=RIM, rim_dir=rd, rim_px=3, ink=ink_for(hr * 3.3) * .8, R=hr * .5)


def apron(p, m, hx, hy, r, yaw, L, rd):
    s = math.sin(math.radians(yaw)) if abs(yaw) < 100 else 0.0
    if abs(yaw) > 120: return
    cx = hx + s * r * .3
    sh = spline([(cx - r * .72, hy + r * 3.4), (cx + r * .72, hy + r * 3.4), (cx + r * .82, hy + r * 6.2), (cx - r * .82, hy + r * 6.2)], t=.2)
    form(p, sh, APRON, light=L, shade=APRON_SH, core=.12, ink=ink_for(r) * .75, rim=RIM, rim_dir=rd, rim_px=4, R=r * .3)
    p.stroke([(cx - r * .9, hy + r * 3.38), (cx + r * .9, hy + r * 3.38)], r * .09, r * .09, APRON_SH, taper=(0, 0))


def scarf_knot(p, hx, hy, r, yaw, pitch, L, rd):
    """the mother's headscarf: the red 'bob' is the cloth; this is the knot under the chin"""
    x, y, z = on_ball(hx, hy, r, 0, -86, yaw, pitch)
    if z < -.3: return
    for dx, rr in ((-.13, .13), (.13, .13), (0, .11)):
        form(p, ellipse(x + dx * r, y + r * .06, rr * r, rr * r * .8), SCARF, light=L, shade=SCARF_SH, core=.1, ink=ink_for(r) * .6, R=r * .08)
    for sg in (-1, 1): form(p, poly([(x + sg * r * .05, y + r * .1), (x + sg * r * .22, y + r * .46), (x + sg * r * .06, y + r * .42)]), SCARF, light=L, shade=SCARF_SH, ink=ink_for(r) * .6, R=r * .06)


def tears(p, hx, hy, r, yaw, pitch, n=2, k=1.0):
    """blue tear streams running down from the eyes"""
    for sg in (-1, 1):
        x, y, z = on_ball(hx, hy, r, sg * 27 + yaw * 0, -14, yaw, pitch)
        if z < .15: continue
        pts = [(x, y + r * .06), (x + sg * r * .03, y + r * .30 * k), (x + sg * r * .01, y + r * .55 * k)]
        p.stroke(pts, r * .07, r * .10, "#7cc4f0", taper=(.2, 0)); p.stroke(pts, r * .02, r * .02, "#e8f6ff", alpha=.8, taper=(.4, .4))
        p.ink(ellipse(pts[-1][0], pts[-1][1] + r * .03, r * .05, r * .06), max(2, ink_for(r) * .3))
        p.flat(ellipse(pts[-1][0], pts[-1][1] + r * .03, r * .05, r * .06), "#7cc4f0")


def figure(who, hx, hy, r, yaw, pitch, spec, L, rd, arms=(), bottom=12.0, cry=0.0):
    """any of this story's people, dressed, as one layer"""
    look = LOOKS[who]; p = P(1.3); spec = dict(spec); spec.setdefault("ears", False)
    G.person(p, look, hx, hy, r, yaw, pitch, spec, L, rd, ink=ink_for(r), bottom=bottom, arms=[a for a in arms if a.get("front") is False], head=False)
    m = robe(p, look, hx, hy, r, yaw, L, rd, bottom)
    if who == "father": collar(p, hx, hy, r, yaw, L, rd)
    if who == "mother": apron(p, m, hx, hy, r, yaw, L, rd)
    q = P(1.3); G.head_full(q, look, hx, hy, r, yaw, pitch, spec, L, rd, ink=ink_for(r))
    if who == "mother": scarf_knot(q, hx, hy, r, yaw, pitch, L, rd)
    if cry: tears(q, hx, hy, r, yaw, pitch, k=cry)
    G.over(p, q)
    bm = G.body_mask(look, hx, hy, r, yaw)
    for a in arms:
        if a.get("front") is False: continue
        sx = hx + a.get("side", 1) * r * 1.02
        G.sleeve(p, a.get("sh", (sx, hy + r * 1.5)), a["hand"], look, L, rd, a.get("hr", r * .30), ink=ink_for(r), bend=a.get("bend", .2), torso=bm,
                 hold_under=a.get("hold_under"), hold_over=a.get("hold_over"))
    return silrim(p, rd, .28, 6)


# ------------------------------------------------------------------------------------------------ props
def rope(p, pts, w=14, col="#b08a52", sh="#5a4024"):
    p.stroke(pts, w + 9, w + 9, INK_W, taper=(0, 0)); p.stroke(pts, w, w, col, taper=(0, 0))
    a, b = np.array(pts[0], float), np.array(pts[-1], float); n = int(np.hypot(*(b - a)) / (w * 1.1))
    for k in range(1, n):   # twist marks along the rope
        t = k / n; c = a + (b - a) * t; d = (b - a) / (np.hypot(*(b - a)) + 1e-6); nr = np.array([-d[1], d[0]])
        p.stroke([tuple(c - nr * w * .45 - d * w * .2), tuple(c + nr * w * .45 + d * w * .2)], 3, 3, sh, alpha=.8, taper=(0, 0))


def lantern(p, x, y, s, L, rd):
    """an iron hand lantern hanging from the hand point (x, y)"""
    p.stroke([(x, y), (x, y + s * .35)], s * .06, s * .06, INK_W, taper=(0, 0))
    form(p, poly([(x - s * .30, y + s * .35), (x + s * .30, y + s * .35), (x + s * .22, y + s * .48), (x - s * .22, y + s * .48)]), "#3a3238", light=L, shade="#141014", ink=s * .05, R=s * .1)
    p.flat(poly([(x - s * .24, y + s * .48), (x + s * .24, y + s * .48), (x + s * .26, y + s * .95), (x - s * .26, y + s * .95)]), "#ffd36a")
    p.flat(ellipse(x, y + s * .74, s * .10, s * .16), "#fff6d0")
    for u in (-.26, 0, .26): p.stroke([(x + u * s * .9, y + s * .48), (x + u * s, y + s * .95)], s * .05, s * .05, "#2a2228", taper=(0, 0))
    p.ink(poly([(x - s * .24, y + s * .48), (x + s * .24, y + s * .48), (x + s * .26, y + s * .95), (x - s * .26, y + s * .95)]), s * .05)
    form(p, poly([(x - s * .32, y + s * .95), (x + s * .32, y + s * .95), (x + s * .32, y + s * 1.05), (x - s * .32, y + s * 1.05)]), "#3a3238", light=L, shade="#141014", ink=s * .05, R=s * .1)


def knife(p, x, y, s, ang, L, rd):
    """a short iron knife held at (x, y), blade pointing at angle ang (degrees, 0 = right)"""
    a = math.radians(ang); d = np.array([math.cos(a), math.sin(a)]); n = np.array([-d[1], d[0]]); c = np.array([x, y], float)
    hilt = [c - d * s * .5 + n * s * .07, c + d * s * .05 + n * s * .07, c + d * s * .05 - n * s * .07, c - d * s * .5 - n * s * .07]
    form(p, poly([tuple(v) for v in hilt]), "#5a3a22", light=L, shade="#24140a", ink=s * .05, R=s * .04)
    b0 = c + d * s * .08
    blade = [b0 + n * s * .09, b0 + d * s * .85 + n * s * .05, b0 + d * s * 1.05, b0 + d * s * .85 - n * s * .02, b0 - n * s * .07]
    form(p, poly([tuple(v) for v in blade]), "#d8dce4", light=L, shade="#6a7284", spec=(.8, 8), rim=RIM, rim_dir=rd, rim_px=3, ink=s * .05, R=s * .05)
    form(p, poly([tuple(v) for v in (b0 + n * s * .14, b0 + n * s * .14 + d * s * .05, b0 - n * s * .12 + d * s * .05, b0 - n * s * .12)]), "#8a6a3a", light=L, shade="#3a2810", ink=s * .04, R=s * .03)


def torch(p, x, y, s, L, rd):
    """a wooden torch held at (x, y), the head up; the flame itself is drawn live with flame()"""
    form(p, poly([(x - s * .06, y - s * .9), (x + s * .06, y - s * .9), (x + s * .05, y + s * .5), (x - s * .05, y + s * .5)]), "#7a5232", light=L, shade="#34200e", ink=s * .04, R=s * .03)
    form(p, poly([(x - s * .11, y - s * 1.15), (x + s * .11, y - s * 1.15), (x + s * .09, y - s * .85), (x - s * .09, y - s * .85)]), "#3a2a20", light=L, shade="#120a06", ink=s * .04, R=s * .03)


def flame(c, x, y, s, f, seed=0):
    """a live flame, drawn every frame"""
    for k, (col, w, h) in enumerate((("#ff7a1e", 1.0, 1.0), ("#ffb52e", .66, .74), ("#fff0b0", .36, .46))):
        t = f * .21 + seed + k; pa = skia.Path(); sway = math.sin(t) * s * .14; hh = s * 1.7 * h * (1 + .08 * math.sin(t * 1.7)); ww = s * .5 * w
        pa.moveTo(x - ww, y); pa.cubicTo(x - ww * 1.3, y - hh * .45, x - ww * .2 + sway * .4, y - hh * .6, x + sway, y - hh)
        pa.cubicTo(x + ww * .4 + sway * .4, y - hh * .55, x + ww * 1.3, y - hh * .4, x + ww, y); pa.cubicTo(x + ww * .6, y + s * .25, x - ww * .6, y + s * .25, x - ww, y)
        c.drawPath(pa, skia.Paint(AntiAlias=True, Color=skia.Color4f(*D.C(col), 1)))
        if k == 0: c.drawPath(pa, skia.Paint(AntiAlias=True, Color=skia.Color4f(.18, .06, .06, 1), Style=skia.Paint.kStroke_Style, StrokeWidth=max(3, s * .07)))


# ------------------------------------------------------------------------------------------------ places
def sky(top, mid, low, split=.45):
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]; a, b, d = (np.array(D.C(x), np.float32) for x in (top, mid, low))
    return np.where(y < split, a + (b - a) * (y / split), b + (d - b) * np.clip((y - split) / (1 - split), 0, 1)) * np.ones((1, W, 1), np.float32)


def stars(p, n=60, seed=1, ymax=900):
    rng = np.random.default_rng(seed)
    for _ in range(n):
        x, y, s = rng.uniform(0, W), rng.uniform(20, ymax), rng.uniform(2, 5)
        p.flat(ellipse(x, y, s, s), "#fff4d8", alpha=rng.uniform(.5, 1))


def box(t, x0, y0, z0, w, h, d, col, k=1.0, side_k=.6, top_k=1.15, ink=.05, cam_x=0.0):
    """an inked box in metres; front face at z0, drawn far-first by the caller"""
    lit = G.lit; x1, y1, z1 = x0 + w, y0 + h, z0 + d
    if cam_x > x1: t.quad([(x1, y0, z0), (x1, y0, z1), (x1, y1, z1), (x1, y1, z0)], lit(col, k * side_k))
    if cam_x < x0: t.quad([(x0, y0, z1), (x0, y0, z0), (x0, y1, z0), (x0, y1, z1)], lit(col, k * side_k))
    t.quad([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], lit(col, k * top_k))
    t.quad([(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)], lit(col, k))
    for a_, b_ in (((x0, y0, z0), (x1, y0, z0)), ((x0, y1, z0), (x1, y1, z0)), ((x0, y0, z0), (x0, y1, z0)), ((x1, y0, z0), (x1, y1, z0)), ((x0, y1, z1), (x1, y1, z1)),
                   ((x1 if cam_x > x1 else x0, y0, z1), (x1 if cam_x > x1 else x0, y1, z1)), ((x1 if cam_x > x1 else x0, y1, z0), (x1 if cam_x > x1 else x0, y1, z1))):
        t.wline(a_, b_, "#1a1018", ink)


def house(t, x0, z0, w, d, h, wall="#6a5a6a", roof="#4a3038", lit_win=True, k=1.0, cam_x=0.0, seed=0, broken=False, smoke=None):
    """a stone cottage: stone courses, a plank door, shuttered lit windows, a thatch/tile roof with eaves, a chimney"""
    lit = G.lit; rng = np.random.default_rng(seed)
    x1 = x0 + w
    if cam_x > x1: t.quad([(x1, 0, z0), (x1, 0, z0 + d), (x1, h, z0 + d), (x1, h, z0)], lit(wall, k * .55))
    if cam_x < x0: t.quad([(x0, 0, z0 + d), (x0, 0, z0), (x0, h, z0), (x0, h, z0 + d)], lit(wall, k * .55))
    t.quad([(x0, 0, z0), (x1, 0, z0), (x1, h, z0), (x0, h, z0)], lit(wall, k))
    for yy in np.arange(.45, h, .45):                                         # stone courses with staggered joints
        t.wline((x0, yy, z0 - .01), (x1, yy, z0 - .01), lit(wall, k * .62), .035)
        for xx in np.arange(x0 + (.3 if int(yy / .45) % 2 else .6), x1, .6 + rng.uniform(0, .2)): t.wline((xx, yy - .45, z0 - .01), (xx, yy, z0 - .01), lit(wall, k * .62), .03)
    for xx in (x0, x1): t.wline((xx, 0, z0), (xx, h, z0), "#1a1018", .07)
    cx = x0 + w * .28                                                          # the door
    t.quad([(cx - .45, 0, z0 - .02), (cx + .45, 0, z0 - .02), (cx + .45, 1.9, z0 - .02), (cx - .45, 1.9, z0 - .02)], lit("#5a3a22", k) if not broken else "#0e0a0c")
    if not broken:
        for xx in (-.22, 0, .22): t.wline((cx + xx, 0, z0 - .03), (cx + xx, 1.9, z0 - .03), lit("#3a2414", k), .03)
    else:
        t.quad([(cx - .5, 0, z0 - .6), (cx + .4, 0, z0 - .05), (cx + .3, .25, z0 - .05), (cx - .6, .25, z0 - .6)], lit("#5a3a22", k))
    for a_, b_ in (((cx - .45, 0, z0 - .03), (cx - .45, 1.9, z0 - .03)), ((cx + .45, 0, z0 - .03), (cx + .45, 1.9, z0 - .03)), ((cx - .45, 1.9, z0 - .03), (cx + .45, 1.9, z0 - .03))):
        t.wline(a_, b_, "#1a1018", .05)
    wx = x0 + w * .68                                                          # the window with shutters
    win = "#ffcc6a" if lit_win else lit("#2a1e22", k)
    t.quad([(wx - .4, 1.0, z0 - .02), (wx + .4, 1.0, z0 - .02), (wx + .4, 1.75, z0 - .02), (wx - .4, 1.75, z0 - .02)], win)
    for s_ in (-1, 1):
        t.quad([(wx + s_ * .4, 1.0, z0 - .03), (wx + s_ * .78, 1.0, z0 - .03), (wx + s_ * .78, 1.75, z0 - .03), (wx + s_ * .4, 1.75, z0 - .03)], lit("#4a5a6a" if seed % 2 else "#6a3a2a", k))
        t.wline((wx + s_ * .78, 1.0, z0 - .04), (wx + s_ * .78, 1.75, z0 - .04), "#1a1018", .04)
    for a_, b_ in (((wx - .4, 1.0, z0 - .04), (wx + .4, 1.0, z0 - .04)), ((wx - .4, 1.75, z0 - .04), (wx + .4, 1.75, z0 - .04)), ((wx, 1.0, z0 - .04), (wx, 1.75, z0 - .04)),
                   ((wx - .4, 1.375, z0 - .04), (wx + .4, 1.375, z0 - .04)), ((wx - .4, 1.0, z0 - .04), (wx - .4, 1.75, z0 - .04)), ((wx + .4, 1.0, z0 - .04), (wx + .4, 1.75, z0 - .04))):
        t.wline(a_, b_, "#1a1018", .04)
    ch = x0 + w * .78; cz = z0 + d * .5                                         # chimney (behind the ridge)
    box(t, ch - .3, h, cz - .3, .6, 2.2, .6, wall, k * .9, cam_x=cam_x)
    rh = h + 1.5                                                               # roof: front slope, eave line, ridge
    t.quad([(x0 - .35, h - .1, z0 - .45), (x1 + .35, h - .1, z0 - .45), (x1 + .35, rh, z0 + d / 2), (x0 - .35, rh, z0 + d / 2)], lit(roof, k))
    for i in range(1, 6):
        u = i / 6; t.wline((x0 - .35, h - .1 + (rh - h + .1) * u, z0 - .45 + (d / 2 + .45) * u), (x1 + .35, h - .1 + (rh - h + .1) * u, z0 - .45 + (d / 2 + .45) * u), lit(roof, k * .7), .035)
    for a_, b_ in (((x0 - .35, h - .1, z0 - .45), (x1 + .35, h - .1, z0 - .45)), ((x0 - .35, rh, z0 + d / 2), (x1 + .35, rh, z0 + d / 2)),
                   ((x0 - .35, h - .1, z0 - .45), (x0 - .35, rh, z0 + d / 2)), ((x1 + .35, h - .1, z0 - .45), (x1 + .35, rh, z0 + d / 2))):
        t.wline(a_, b_, "#1a1018", .07)
    if smoke is not None: smoke.append((ch, h + 2.3, cz))


def well3d(t, cx, cz, R=1.1, h=.95, k=1.0, stone="#8a7a7e", board=False, cam_x=0.0, roof=True):
    """the village well: a ring of rough stone blocks, a dark mouth, two posts with a little pitched roof, a windlass with rope and bucket"""
    lit = G.lit; n = 22; rng = np.random.default_rng(7)
    pts = [(cx + R * math.cos(2 * math.pi * i / n), cz + R * math.sin(2 * math.pi * i / n)) for i in range(n)]
    # far wall first, then the mouth, then the near wall
    far = [i for i in range(n) if pts[i][1] + pts[(i + 1) % n][1] > 2 * cz]
    near = [i for i in range(n) if i not in far]
    def seg(i, inner=False):
        (x0, z0), (x1, z1) = pts[i], pts[(i + 1) % n]; sh = .5 + .5 * max(0, -math.cos(2 * math.pi * (i + .5) / n - .6))
        for j, (ya, yb) in enumerate(((0, .32), (.32, .64), (.64, h))):
            c = lit(stone, k * sh * rng.uniform(.85, 1.1))
            t.quad([(x0, ya, z0), (x1, ya, z1), (x1, yb, z1), (x0, yb, z0)], c)
            t.wline((x0, ya, z0), (x1, ya, z1), "#1a1018", .025)
            if (i + j) % 2: t.wline(((x0 + x1) / 2, ya, (z0 + z1) / 2), ((x0 + x1) / 2, yb, (z0 + z1) / 2), "#1a1018", .025)
    for i in far: seg(i)
    t.quad([(cx - R * .9, h, cz - R * .9), (cx + R * .9, h, cz - R * .9), (cx + R * .9, h, cz + R * .9), (cx - R * .9, h, cz + R * .9)], "#050307")
    for i in range(n):   # capstones on the rim
        (x0, z0), (x1, z1) = pts[i], pts[(i + 1) % n]
        t.quad([(x0 * 1.0, h, z0), (x1, h, z1), (cx + (x1 - cx) * .8, h + .02, cz + (z1 - cz) * .8), (cx + (x0 - cx) * .8, h + .02, cz + (z0 - cz) * .8)], lit("#9a8a8a", k * 1.1))
        t.wline((x0, h, z0), (cx + (x0 - cx) * .8, h + .02, cz + (z0 - cz) * .8), "#1a1018", .03)
    for i in near: seg(i)
    for i in range(n): t.wline((pts[i][0], h, pts[i][1]), (pts[(i + 1) % n][0], h, pts[(i + 1) % n][1]), "#1a1018", .06)
    if board: t.quad([(cx - R * 1.15, h + .06, cz - R * .95), (cx + R * 1.15, h + .06, cz - R * .95), (cx + R * 1.15, h + .06, cz + R * .95), (cx - R * 1.15, h + .06, cz + R * .95)], lit("#8a6038", k))
    if roof:
        for s_ in (-1, 1): box(t, cx + s_ * (R + .05) - .1, 0, cz - .1, .2, 2.5, .2, "#7a5232", k, cam_x=cam_x)
        box(t, cx - R - .25, 1.65, cz - .04, 2 * R + .5, .14, .08, "#8a6038", k, cam_x=cam_x)          # the windlass axle
        t.wline((cx + R + .3, 1.72, cz - .05), (cx + R + .65, 1.72, cz - .05), "#5a3a22", .06); t.wline((cx + R + .65, 1.72, cz - .05), (cx + R + .65, 1.35, cz - .05), "#5a3a22", .06)   # crank
        t.wline((cx, 1.66, cz - .05), (cx, h + .35, cz - .05), "#b08a52", .04)
        box(t, cx - .22, h + .05, cz - .2, .44, .34, .3, "#7a5232", k, cam_x=cam_x)                     # the bucket on the rim
        rr = R + .7
        t.quad([(cx - rr, 2.35, cz + .95), (cx + rr, 2.35, cz + .95), (cx + rr, 3.3, cz), (cx - rr, 3.3, cz)], lit("#5a2e22", k * .8))   # back roof slope
        t.quad([(cx - rr, 2.35, cz - .95), (cx + rr, 2.35, cz - .95), (cx + rr, 3.3, cz), (cx - rr, 3.3, cz)], lit("#8a4a32", k))   # front roof slope
        for i in range(1, 5):
            u = i / 5; t.wline((cx - rr, 2.35 + .95 * u, cz - .95 + .95 * u), (cx + rr, 2.35 + .95 * u, cz - .95 + .95 * u), lit("#8a4a32", k * .65), .03)
        for a_, b_ in (((cx - rr, 2.35, cz - .95), (cx + rr, 2.35, cz - .95)), ((cx - rr, 3.3, cz), (cx + rr, 3.3, cz)), ((cx - rr, 2.35, cz - .95), (cx - rr, 3.3, cz)), ((cx + rr, 2.35, cz - .95), (cx + rr, 3.3, cz))):
            t.wline(a_, b_, "#1a1018", .06)


def fence(t, x0, x1, z, k=1.0, col="#6a4a30"):
    lit = G.lit
    for xx in np.arange(x0, x1 + .01, .9): t.wline((xx, 0, z), (xx, 1.1, z), lit(col, k), .1); t.wline((xx, 1.1, z), (xx, 1.2, z), "#1a1018", .1)
    for yy in (.45, .9): t.wline((x0, yy, z), (x1, yy, z), lit(col, k * 1.1), .08)


def pines(p, base, n, seed, col, rim, x0=-40, x1=1120, hmin=60, hmax=150):
    rng = np.random.default_rng(seed)
    for x in np.sort(rng.uniform(x0, x1, n)):
        hgt = rng.uniform(hmin, hmax); y = base(x) + 8; w = hgt * .42
        tri = []
        for k in range(3):   # three stacked tiers
            yb = y - hgt * k * .3; yt = yb - hgt * .55
            tri = poly([(x - w * (1 - k * .22), yb), (x, yt), (x + w * (1 - k * .22), yb)])
            form(p, tri, col, light=(.3, -.6, .7), grad=.3, ink=3, rim=rim, rim_dir=(.4, -1, 0), rim_px=2, R=20)


def village(cam, mood="night", well_at=(0, 8), board=False, damage=False, roof=True):
    """the mountain village square: cobbles, stone cottages with chimneys and lit windows, fences, hay, the roofed well,
    pine ridges and snow peaks behind. mood: night | dawn"""
    night = mood == "night"
    base = sky("#0e1230", "#283060", "#5a4a78", .55) if night else sky("#5a5a9a", "#f09a6a", "#ffe2a0", .45)
    t = G.Painter(cam, "#000000"); cam_x = cam.e[0]
    k = .55 if night else 1.0
    g = "#3a3040" if night else "#8a6a5a"
    t.quad([(-60, 0, -8), (60, 0, -8), (60, 0, 90), (-60, 0, 90)], g)
    rng = np.random.default_rng(3)
    for i in range(-30, 30):                                                   # cobbles of the square, staggered, each its own tint
        for j in range(-8, 56):
            x0 = i * .62 + (j % 2) * .31; z0 = j * .5
            t.quad([(x0 + .04, .001, z0 + .04), (x0 + .58, .001, z0 + .04), (x0 + .58, .001, z0 + .46), (x0 + .04, .001, z0 + .46)], G.lit(g, rng.uniform(1.0, 1.3)))
    smoke = []
    objs = []
    for x0, z0, w, d, h, wall, roof_c, sd in ((-13, 24, 5, 4, 3.0, "#6a5a6a", "#4a2a30", 1), (-6.5, 27, 4.5, 4, 3.4, "#7a6a64", "#5a3028", 2), (0.5, 26, 5, 4, 3.0, "#6a6070", "#3e2a3a", 3),
                                               (7, 23, 5, 4, 3.2, "#76645a", "#4e2a26", 4), (-18, 14, 4.5, 4, 2.8, "#5e5262", "#3a2430", 5), (12, 14, 4.5, 4, 3.0, "#6a5a5a", "#40262a", 6),
                                               (-21, 30, 5, 4, 3.0, "#6a5a6a", "#4a2a30", 7), (14, 31, 5, 4, 3.2, "#76645a", "#5a3028", 8)):
        objs.append((z0, lambda x0=x0, z0=z0, w=w, d=d, h=h, wall=wall, roof_c=roof_c, sd=sd: house(t, x0, z0, w, d, h, wall, roof_c, lit_win=night and sd % 3 != 0, k=k * 1.3, cam_x=cam_x, seed=sd, broken=damage and sd % 2 == 0, smoke=smoke)))
    objs.append((19.5, lambda: fence(t, -12, -3, 19.5, k * 1.2)))
    objs.append((19.0, lambda: fence(t, 5, 13, 19.0, k * 1.2)))
    for (hx_, hz_) in ((-9, 17), (9.5, 16.5)):
        objs.append((hz_, lambda hx_=hx_, hz_=hz_: box(t, hx_, 0, hz_, 1.6, 1.0, 1.2, "#b89a52", k * 1.2, cam_x=cam_x)))     # hay bales
    for (bx_, bz_) in ((-4.5, 12), (6.5, 11)):
        objs.append((bz_, lambda bx_=bx_, bz_=bz_: box(t, bx_, 0, bz_, .7, .9, .7, "#6a4428", k * 1.2, cam_x=cam_x)))          # barrels/crates
    if damage: objs.append((9.0, lambda: box(t, -3, 0, 9, 2.2, .7, 1.2, "#6a4428", k, cam_x=cam_x)))                          # an overturned cart
    objs.append((well_at[1], lambda: well3d(t, *well_at, k=k * 1.5, board=board, cam_x=cam_x, roof=roof)))
    for _, fn in sorted(objs, key=lambda o: -o[0]): fn()
    img = t.img(); a = (img.sum(2) > 0).astype(np.float32)[..., None]
    p = Plane()
    if night:
        stars(p, 90)
        p.flat(ellipse(820, 260, 150, 150), "#c8c8ff", alpha=.12, blur=30); p.flat(ellipse(820, 260, 80, 80), "#fff6dc"); p.ink(ellipse(820, 260, 80, 80), 6)
        for i, (x, yy, w_, hh) in enumerate(((300, 330, 360, 60), (900, 430, 300, 50))): D.cloud(p, x, yy, w_, hh, "#3a4478", "#8a90c8", "#1a1c40", seed=i + 4, ink=4)
    else:
        p.flat(ellipse(330, 700, 130, 130), "#fff3c4")
        for i, (x, yy, w_, hh) in enumerate(((760, 300, 380, 90), (260, 420, 320, 70))): D.cloud(p, x, yy, w_, hh, "#f0a0a0", "#ffe0c0", "#8a5a80", seed=i, ink=5)
    # snow peaks, then two pine ridges
    pk = [(-40, 760), (120, 600), (260, 700), (430, 520), (600, 680), (760, 560), (900, 690), (1120, 600), (1120, 900), (-40, 900)]
    form(p, poly(pk), "#4a4a7a" if night else "#8a6a9a", light=(.3, -.6, .7), grad=.3, ink=6, rim="#c8c8ff" if night else "#ffd8a0", rim_dir=(.4, -1, 0), rim_px=3, R=120)
    for (x, y) in pk[1:8:2]:
        p.flat(poly([(x - 70, y + 70), (x, y), (x + 70, y + 70), (x + 35, y + 55), (x, y + 80), (x - 35, y + 58)]), "#e8ecff" if night else "#fff0e0"); p.ink(poly([(x - 70, y + 70), (x, y), (x + 70, y + 70)]), 4)
    for kk, (bse, amp, col) in enumerate(((760, 70, "#2e2a54" if night else "#8a5a7a"), (830, 50, "#221e40" if night else "#6a4a62"))):
        fn = lambda x, bse=bse, amp=amp, kk=kk: bse - amp * (math.sin(x * .005 + kk * 2) + .4 * math.sin(x * .013 + kk))
        form(p, poly([(x, fn(x)) for x in range(-40, 1140, 40)] + [(1140, 1960), (-40, 1960)]), col, light=(.3, -.6, .7), grad=.3, ink=5 + kk * 2, rim="#c8c8ff" if night else "#ffd8a0", rim_dir=(.4, -1, 0), rim_px=3, R=120)
        pines(p, fn, 26 - kk * 6, 11 + kk, mix(col, "#000000", .25), "#9aa0e0" if night else "#ffc890", hmin=50 + kk * 30, hmax=110 + kk * 50)
    back = D.compose([(p, {})], base=base)
    out = back * (1 - a) + img * a
    sm = Plane()                                                               # chimney smoke
    for (x, y, z) in smoke:
        q = G.proj(cam, [(x, y, z)])
        if not q: continue
        sx, sy = q[0]; sc = cam.f / max(1.0, cam.depth((x, y, z))) * .5
        for i in range(4): sm.flat(ellipse(sx + i * sc * .3, sy - i * sc * .9, sc * (.5 + i * .2), sc * (.4 + i * .15)), "#8a8aa8" if night else "#6a5a6a", alpha=.45 - i * .08)
    if damage:
        for i in range(5): sm.flat(ellipse(720 + i * 30, 520 - i * 80, 60 + i * 20, 50 + i * 16), "#4a3a4a", alpha=.55 - i * .08)
    return D.compose([(sm, {})], base=out)
