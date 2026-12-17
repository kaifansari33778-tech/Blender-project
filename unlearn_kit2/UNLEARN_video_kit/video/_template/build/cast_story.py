"""cast_story.py - THIS story's people, costumes, props and places. Draw each once here, use it in every shot, so nobody changes.
A person = a look (clothes, hair, colours) given to G.person(), plus costume parts drawn on top with form(). Worked example: an ancient king."""
from shotkit import *
on_ball = G.on_ball
GOLD, GOLD_SH = "#f0b63a", "#7a4312"

LOOKS = dict(
    king=dict(top="robe", col="#a3263a", sh="#4a0d22", cuff=GOLD, cuff_sh=GOLD_SH, hair="short", hair_col="#2e1c14", hair_sh="#120806", beard="#2e1c14", w=1.22, hem=False),
    guard=dict(top="robe", col="#3d5a78", sh="#1a2a40", cuff="#8a5a30", cuff_sh="#43240f", hair="short", hair_col="#1e1612", hair_sh="#080404", w=1.12, hem=False),
    messenger=dict(top="robe", col="#c99a5c", sh="#6a4424", cuff="#c99a5c", cuff_sh="#6a4424", hair="tousled", hair_col="#7a4a2a", hair_sh="#3a1e10", w=.96, hem=False),
)


def crown(p, hx, hy, r, yaw, pitch, L, rd):
    """a gold band with five points sitting on the ball head; slides with the turn and tips with the nod"""
    s = math.sin(math.radians(yaw)) if abs(yaw) <= 90 else math.copysign(1, yaw) * (2 - abs(math.sin(math.radians(yaw))))
    cx, cy = hx + s * r * .06, hy - r * (.60 + .10 * math.sin(math.radians(-pitch))); w, dip = r * .80, r * (.15 - .25 * math.sin(math.radians(-pitch)))
    edge = lambda u, up=0.0: (cx + u * w * (1 + .10 * up), cy + dip * (1 - u * u) - up * r * .62)
    top = []
    for k in range(5):
        u = -1 + k * .5
        if k: top.append(edge(u - .25, .42))
        top.append(edge(u, 1.0 if k % 2 == 0 else .86))
    low = [edge(u) for u in np.linspace(1, -1, 13)]
    form(p, poly(top + low), GOLD, light=L, shade=GOLD_SH, core=.1, spec=(.45, 18), rim=RIM, rim_dir=rd, rim_px=5, ink=ink_for(r) * .95, R=r * .3)
    p.stroke([edge(u, .10) for u in np.linspace(-.95, .95, 9)], r * .035, r * .035, GOLD_SH, taper=(0, 0))
    for k in range(5):
        x, y = top[k * 2]; form(p, ellipse(x, y, r * .065, r * .065), "#ffe08a", light=L, ink=ink_for(r) * .6, R=r * .05)
    for u, col in ((-.5, "#3f7fb0"), (s * .35, "#c62f35"), (.5 + s * .1, "#3f7fb0")):
        x, y = edge(u, .26); p.flat(ellipse(x, y, r * .07, r * .085), col); p.flat(ellipse(x - r * .02, y - r * .03, r * .02, r * .025), "#ffffff", alpha=.8); p.ink(ellipse(x, y, r * .07, r * .085), ink_for(r) * .5)


def helmet(p, hx, hy, r, yaw, pitch, L, rd):
    """a bronze cap with a brow band and a red crest"""
    top = [on_ball(hx, hy, r * 1.08, l, 24, yaw, pitch)[:2] for l in range(-90, 91, 10)]
    s = math.sin(math.radians(yaw))
    crest = spline([(hx - r * .30 - s * r * .3, hy - r * 1.02), (hx - r * .30 - s * r * .2, hy - r * 1.42), (hx + r * .02, hy - r * 1.62), (hx + r * .34 + s * r * .2, hy - r * 1.40),
                    (hx + r * .30 + s * r * .3, hy - r * 1.02)], t=.8)
    form(p, crest, "#b8322e", light=L, shade="#5a1016", core=.1, rim=RIM, rim_dir=rd, rim_px=5, ink=ink_for(r) * .9, R=r * .3)
    dome = [(hx + r * 1.08 * math.cos(math.radians(a)), hy - r * 1.10 * math.sin(math.radians(a))) for a in range(12, 169, 6)]
    form(p, poly(dome + top), "#c08a45", light=L, shade="#5a3416", core=.1, spec=(.5, 22), rim=RIM, rim_dir=rd, rim_px=5, ink=ink_for(r), R=r * .6)
    p.stroke(top, r * .12, r * .12, "#7a4a20", taper=(0, 0)); p.stroke(top, r * .04, r * .04, "#e8b866", taper=(0, 0))


def robe_trim(p, hx, hy, r, yaw, L, rd, col=GOLD, sh=GOLD_SH, gem=True):
    """a broad collar ring lying on the shoulders, with a brooch at the front; slides with the turn"""
    s = math.sin(math.radians(yaw)); y = hy + r * .98; x0 = hx + s * r * .16
    arc = lambda w, d, up: [(x0 + w * r * math.cos(t), y + r * up + d * r * math.sin(t)) for t in np.linspace(math.pi, 0, 15)]
    form(p, poly(arc(1.06, .92, .16) + arc(.62, .36, .02)[::-1]), col, light=L, shade=sh, core=.1, spec=(.25, 24), rim=RIM, rim_dir=rd, rim_px=4, ink=ink_for(r) * .95, R=r * .3)
    p.stroke(arc(.96, .80, .15), r * .03, r * .03, sh, alpha=.8, taper=(.05, .05))
    if gem and abs(yaw) < 80:
        gx, gy = x0, y + r * .78; form(p, ellipse(gx, gy, r * .15, r * .15), "#b3202c", light=L, shade="#4a0810", ink=ink_for(r) * .7, R=r * .12); p.flat(ellipse(gx - r * .05, gy - r * .06, r * .035, r * .03), "#ffffff", alpha=.85)


def robe(p, look, hx, hy, r, yaw, L, rd, bottom):
    """long cloth: deep folds falling from the shoulders and a belt, over the plain body"""
    m = np.clip(p.a, 0, 1).astype(np.float32); s = math.sin(math.radians(yaw)); w = look["w"]; ft = min(hy + r * bottom, H + 60)
    i = max(1, int(ink_for(r) * .8)); m = cv2.erode(m, np.ones((2 * i + 1, 2 * i + 1), np.uint8)); d = 1 if L[0] < 0 else -1       # inside the ink; d = the dark side
    p.flat(poly([(0, hy), (W, hy), (W, H), (0, H)]), look["col"], clip=m)
    p.flat(spline([(hx + d * r * .98 * w, hy + r * 1.0), (hx + d * r * .70 * w, hy + r * 2.0), (hx + d * r * .84 * w, hy + r * 3.3), (hx + d * r * .64 * w, hy + r * 4.8), (hx + d * r * .70 * w, ft),
                   (hx + d * r * 3, ft), (hx + d * r * 3, hy + r)], t=.7), mix(look["col"], look["sh"], .62), clip=m)                  # one hard shadow shape down the far side
    p.flat(ellipse(hx - d * r * .05, hy + r * .98, r * 1.0, r * .34), mix(look["col"], look["sh"], .62), clip=m)                       # the head's shadow on the neck
    for u, k in ((-.62, .5), (-.22, .9), (.2, .9), (.6, .5)):
        x = hx + u * r * w + s * r * .15; q = lambda t: (x + u * r * .24 * t, hy + r * (2.3 + k * .3) + (ft - hy - r * (2.3 + k * .3)) * t)
        p.stroke([q(0), q(.5), q(1)], r * .04, r * .10, mix(look["col"], look["sh"], .75), clip=m, taper=(.6, 0))
    y = hy + r * 3.55; p.stroke([(hx - r * 1.6, y - r * .06), (hx, y + r * .12), (hx + r * 1.6, y - r * .06)], r * .34, r * .34, INK_W, clip=m, taper=(0, 0))
    p.stroke([(hx - r * 1.6, y - r * .06), (hx, y + r * .12), (hx + r * 1.6, y - r * .06)], r * .24, r * .24, look["cuff"] if look["cuff"] != look["col"] else "#6a4428", clip=m, taper=(0, 0))


def spear(p, x, y0, y1, r, L, rd):
    form(p, poly([(x - r * .07, y0), (x + r * .07, y0), (x + r * .07, y1), (x - r * .07, y1)]), "#8a5a34", light=L, shade="#3e2412", ink=ink_for(r) * .7, R=r * .06)
    form(p, poly([(x, y0 - r * 1.0), (x + r * .22, y0 - r * .25), (x + r * .08, y0 + r * .1), (x - r * .08, y0 + r * .1), (x - r * .22, y0 - r * .25)]), "#c8ccd4", light=L, shade="#5a6274",
         spec=(.7, 10), rim=RIM, rim_dir=rd, rim_px=3, ink=ink_for(r) * .8, R=r * .12)


def figure(who, hx, hy, r, yaw, pitch, spec, L, rd, arms=(), bottom=12.0, stride=None):
    """any of this story's people, dressed, as one layer. Use it in every shot."""
    look = LOOKS[who]; p = P(1.3)
    G.person(p, look, hx, hy, r, yaw, pitch, spec, L, rd, ink=ink_for(r), bottom=bottom, arms=[a for a in arms if a.get("front") is False], stride=stride, head=False)
    robe(p, look, hx, hy, r, yaw, L, rd, bottom)                      # arms behind the body must be on their own layer
    if who == "king": robe_trim(p, hx, hy, r, yaw, L, rd)
    if who == "guard": robe_trim(p, hx, hy, r, yaw, L, rd, "#a87440", "#4a2a12", gem=False)
    q = P(1.3); G.head_full(q, look, hx, hy, r, yaw, pitch, spec, L, rd, ink=ink_for(r))
    if who == "king": crown(q, hx, hy, r, yaw, pitch, L, rd)
    if who == "guard": helmet(q, hx, hy, r, yaw, pitch, L, rd)
    G.over(p, q)
    bm = G.body_mask(look, hx, hy, r, yaw)
    for a in arms:
        if a.get("front") is False: continue
        sx = hx + a.get("side", 1) * r * 1.02
        G.sleeve(p, (sx, hy + r * 1.5), a["hand"], look, L, rd, a.get("hr", r * .30), ink=ink_for(r), bend=a.get("bend", .2), torso=bm, hold_under=a.get("hold_under"), hold_over=a.get("hold_over"))
    return silrim(p, rd, .28, 6)


# ---------------------------------------------------------------------------------------------------- places (painted in real 3D through a camera)
def hall(cam, torch=True):
    """a pillared stone throne hall: x right, y up, z away from us, in metres"""
    t = G.Painter(cam, "#1c1420"); lit = G.lit
    t.quad([(-9, 0, -2), (9, 0, -2), (9, 0, 22), (-9, 0, 22)], "#5a4038")
    for i in range(-9, 9, 2):
        for k in range(0, 22, 2):
            if (i + k) // 2 % 2: t.quad([(i, 0, k), (i + 2, 0, k), (i + 2, 0, k + 2), (i, 0, k + 2)], lit("#785444", 1 - k * .022))
    t.quad([(-9, 0, 22), (9, 0, 22), (9, 12, 22), (-9, 12, 22)], "#4a2f3a")
    for s in (-1, 1): t.quad([(s * 9, 0, -2), (s * 9, 0, 22), (s * 9, 12, 22), (s * 9, 12, -2)], "#3a2632")
    for y in range(1, 12): t.line((-9, y, 21.9), (9, y, 21.9), "#2c1a24", 4, .6)
    for x, col in ((-3.4, "#8a2436"), (3.4, "#8a2436")):                  # long banners on the back wall
        t.quad([(x - 1, 3, 21.8), (x + 1, 3, 21.8), (x + 1, 11, 21.8), (x - 1, 11, 21.8)], col); t.quad([(x - .7, 3.4, 21.7), (x + .7, 3.4, 21.7), (x + .7, 3.7, 21.7), (x - .7, 3.7, 21.7)], GOLD)
        t.line((x - 1, 3, 21.7), (x - 1, 11, 21.7), "#1c0c14", 7); t.line((x + 1, 3, 21.7), (x + 1, 11, 21.7), "#1c0c14", 7)
    for z in (17, 12, 7.5):                                              # columns, far to near, each with a lit side and an ink edge
        for s in (-1, 1):
            x = s * 5.6; w = .75; k = 1.0 - z * .022
            t.quad([(x - w, 0, z), (x + w, 0, z), (x + w, 12, z), (x - w, 12, z)], lit("#a8745a", k))
            t.quad([(x + s * w, 0, z), (x + s * w * .1, 0, z), (x + s * w * .1, 12, z), (x + s * w, 12, z)], lit("#5e3a3c", k))
            for e in (-w, w): t.line((x + e, 0, z), (x + e, 12, z), "#1c1018", max(4, 60 / z))
            for y0, y1, ww in ((0, .7, 1.05), (8.6, 9.2, 1.1)):
                t.quad([(x - ww, y0, z - .1), (x + ww, y0, z - .1), (x + ww, y1, z - .1), (x - ww, y1, z - .1)], lit("#c08a62", k))
                for yy in (y0, y1): t.line((x - ww, yy, z - .1), (x + ww, yy, z - .1), "#1c1018", max(3, 44 / z))
    return t.img()


def flame(c, x, y, s, f, seed=0):
    """a live torch flame, drawn every frame"""
    for k, (col, w, h) in enumerate((("#ff7a1e", 1.0, 1.0), ("#ffb52e", .66, .74), ("#fff0b0", .36, .46))):
        t = f * .21 + seed + k; pa = skia.Path(); sway = math.sin(t) * s * .14; hh = s * 1.7 * h * (1 + .08 * math.sin(t * 1.7)); ww = s * .5 * w
        pa.moveTo(x - ww, y); pa.cubicTo(x - ww * 1.3, y - hh * .45, x - ww * .2 + sway * .4, y - hh * .6, x + sway, y - hh)
        pa.cubicTo(x + ww * .4 + sway * .4, y - hh * .55, x + ww * 1.3, y - hh * .4, x + ww, y); pa.cubicTo(x + ww * .6, y + s * .25, x - ww * .6, y + s * .25, x - ww, y)
        c.drawPath(pa, skia.Paint(AntiAlias=True, Color=skia.Color4f(*D.C(col), 1)))
        if k == 0: c.drawPath(pa, skia.Paint(AntiAlias=True, Color=skia.Color4f(.18, .06, .06, 1), Style=skia.Paint.kStroke_Style, StrokeWidth=max(3, s * .07)))
