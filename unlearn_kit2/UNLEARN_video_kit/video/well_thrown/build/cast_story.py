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


def house(t, x0, z0, w, d, h, wall="#6a5a6a", roof="#4a3038", lit_win=True, k=1.0):
    """a low stone house with a sloped roof and one lit window, in metres"""
    lit = G.lit
    t.quad([(x0, 0, z0), (x0 + w, 0, z0), (x0 + w, h, z0), (x0, h, z0)], lit(wall, k))
    t.quad([(x0 + w, 0, z0), (x0 + w, 0, z0 + d), (x0 + w, h, z0 + d), (x0 + w, h, z0)], lit(wall, k * .6))
    t.quad([(x0 - .3, h, z0 - .3), (x0 + w + .3, h, z0 - .3), (x0 + w + .3, h + 1.3, z0 + d / 2), (x0 - .3, h + 1.3, z0 + d / 2)], lit(roof, k))
    for a, b in (((x0, 0, z0), (x0, h, z0)), ((x0 + w, 0, z0), (x0 + w, h, z0)), ((x0, h, z0), (x0 + w, h, z0)), ((x0 - .3, h, z0 - .3), (x0 + w + .3, h, z0 - .3)),
                 ((x0 - .3, h, z0 - .3), (x0 - .3, h + 1.3, z0 + d / 2)), ((x0 + w + .3, h, z0 - .3), (x0 + w + .3, h + 1.3, z0 + d / 2)), ((x0 - .3, h + 1.3, z0 + d / 2), (x0 + w + .3, h + 1.3, z0 + d / 2))):
        t.wline(a, b, "#1a1018", .07)
    for yy in np.arange(.6, h, .55): t.wline((x0, yy, z0 - .01), (x0 + w, yy, z0 - .01), lit(wall, k * .7), .03)
    if lit_win:
        cx = x0 + w * .5; t.quad([(cx - .45, 1.0, z0 - .02), (cx + .45, 1.0, z0 - .02), (cx + .45, 1.8, z0 - .02), (cx - .45, 1.8, z0 - .02)], "#ffcc6a")
        for a, b in (((cx - .45, 1.0, z0 - .03), (cx + .45, 1.0, z0 - .03)), ((cx - .45, 1.8, z0 - .03), (cx + .45, 1.8, z0 - .03)), ((cx - .45, 1.0, z0 - .03), (cx - .45, 1.8, z0 - .03)),
                     ((cx + .45, 1.0, z0 - .03), (cx + .45, 1.8, z0 - .03)), ((cx, 1.0, z0 - .03), (cx, 1.8, z0 - .03))):
            t.wline(a, b, "#1a1018", .06)


def well3d(t, cx, cz, R=1.1, h=.9, k=1.0, stone="#8a7a7e", board=False):
    """the round stone well with a wooden pulley frame"""
    lit = G.lit; n = 20
    pts = [(cx + R * math.cos(2 * math.pi * i / n), cz + R * math.sin(2 * math.pi * i / n)) for i in range(n)]
    t.quad([(cx - R, h, cz - R), (cx + R, h, cz - R), (cx + R, h, cz + R), (cx - R, h, cz + R)], "#0a0608")   # the dark mouth (under the rim)
    order = sorted(range(n), key=lambda i: -(pts[i][1] + pts[(i + 1) % n][1]))
    for i in order:
        (x0, z0), (x1, z1) = pts[i], pts[(i + 1) % n]; sh = .55 + .45 * max(0, -math.cos(2 * math.pi * (i + .5) / n))
        t.quad([(x0, 0, z0), (x1, 0, z1), (x1, h, z1), (x0, h, z0)], lit(stone, k * sh))
        t.wline((x0, 0, z0), (x0, h, z0), "#1a1018", .04)
        for yy in (.3, .6): t.wline((x0, yy, z0), (x1, yy, z1), lit(stone, k * sh * .6), .03)
    for i in range(n):
        (x0, z0), (x1, z1) = pts[i], pts[(i + 1) % n]; t.wline((x0, h, z0), (x1, h, z1), "#1a1018", .06)
    if board: t.quad([(cx - R * 1.1, h + .05, cz - R * .9), (cx + R * 1.1, h + .05, cz - R * .9), (cx + R * 1.1, h + .05, cz + R * .9), (cx - R * 1.1, h + .05, cz + R * .9)], lit("#8a6038", k))
    for s in (-1, 1):
        t.quad([(cx + s * (R + .05), 0, cz - .08), (cx + s * (R + .25), 0, cz - .08), (cx + s * (R + .25), 2.4, cz - .08), (cx + s * (R + .05), 2.4, cz - .08)], lit("#7a5232", k))
        t.wline((cx + s * (R + .05), 0, cz - .08), (cx + s * (R + .05), 2.4, cz - .08), "#1a1018", .05); t.wline((cx + s * (R + .25), 0, cz - .08), (cx + s * (R + .25), 2.4, cz - .08), "#1a1018", .05)
    t.quad([(cx - R - .4, 2.25, cz - .1), (cx + R + .4, 2.25, cz - .1), (cx + R + .4, 2.45, cz - .1), (cx - R - .4, 2.45, cz - .1)], lit("#8a6038", k))
    t.wline((cx - R - .4, 2.25, cz - .1), (cx + R + .4, 2.25, cz - .1), "#1a1018", .05); t.wline((cx - R - .4, 2.45, cz - .1), (cx + R + .4, 2.45, cz - .1), "#1a1018", .05)
    t.wline((cx, 2.25, cz - .1), (cx, h + .1, cz), "#b08a52", .05)


def village(cam, mood="night", well_at=(0, 8), board=False, damage=False):
    """the mountain village square: cobbles, stone houses, the well, hills behind. mood: night | dawn"""
    night = mood == "night"
    base = sky("#141838", "#2a2c5a", "#4a3a6a", .5) if night else sky("#6a5a9a", "#f0a070", "#ffe0a0", .42)
    t = G.Painter(cam, "#000000")
    k = .55 if night else 1.0
    g = "#3a3040" if night else "#8a6a5a"
    t.quad([(-40, 0, -5), (40, 0, -5), (40, 0, 80), (-40, 0, 80)], g)
    for i in range(-14, 14):
        for j in range(-2, 26):
            if (i + j) % 2: t.quad([(i * 1.2, .001, j * 1.2), (i * 1.2 + 1.2, .001, j * 1.2), (i * 1.2 + 1.2, .001, j * 1.2 + 1.2), (i * 1.2, .001, j * 1.2 + 1.2)], G.lit(g, 1.12))
    for x0, z0, w, d, h, wall, roof in ((-12, 22, 5, 4, 3.0, "#6a5a6a", "#4a2a30"), (-5.5, 26, 4.5, 4, 3.4, "#7a6a64", "#5a3028"), (1.5, 25, 5, 4, 3.0, "#6a6070", "#3e2a3a"),
                                        (8, 21, 5, 4, 3.2, "#76645a", "#4e2a26"), (-16, 12, 4, 4, 2.8, "#5e5262", "#3a2430"), (11, 12, 4, 4, 3.0, "#6a5a5a", "#40262a")):
        house(t, x0, z0, w, d, h, wall, roof, lit_win=night, k=k * 1.3)
    well3d(t, *well_at, k=k * 1.5, board=board)
    img = t.img(); a = (img.sum(2) > 0).astype(np.float32)[..., None]
    p = Plane()
    if night:
        stars(p); p.flat(ellipse(820, 260, 80, 80), "#fff6dc"); p.ink(ellipse(820, 260, 80, 80), 6)
    else:
        p.flat(ellipse(330, 700, 130, 130), "#fff3c4")
        for i, (x, yy, w, hh) in enumerate(((760, 300, 380, 90), (260, 420, 320, 70))): D.cloud(p, x, yy, w, hh, "#f0a0a0", "#ffe0c0", "#8a5a80", seed=i, ink=5)
    for kk, (bse, amp, col) in enumerate(((700, 90, "#3a3260" if night else "#9a6a8a"), (780, 60, "#2a2448" if night else "#7a4a6a"))):
        pts = [(x, bse - amp * (math.sin(x * .005 + kk * 2) + .4 * math.sin(x * .013 + kk))) for x in range(-40, 1140, 40)]
        form(p, poly(pts + [(1140, 1960), (-40, 1960)]), col, light=(.3, -.6, .7), grad=.3, ink=5 + kk * 2, rim="#c8c8ff" if night else "#ffd8a0", rim_dir=(.4, -1, 0), rim_px=3, R=120)
    back = D.compose([(p, {})], base=base)
    out = back * (1 - a) + img * a
    if damage:
        sm = Plane()
        for i in range(5): sm.flat(ellipse(720 + i * 30, 520 - i * 80, 60 + i * 20, 50 + i * 16), "#5a4a5a", alpha=.55 - i * .08)
        out = D.compose([(sm, {})], base=out)
    return out
