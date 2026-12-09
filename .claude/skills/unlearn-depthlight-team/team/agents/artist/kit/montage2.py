"""Musashi montage v2 (frames 507-671, "he fought over sixty duels to the death"): a rapid-fire kill sequence, 9 kills of about 18 frames.

Every kill is a function k(c, t) that draws the whole picture (place, figures, the cut pieces parted by t 0..1, blood, the counter)
without captions. t = how far the pieces have parted (0 = the instant of the cut, 1 = the end of the kill). For the build: each kill is a shot;
draw its pieces as kept layers and move them with t (the pieces are separate draw functions: piece()/half() below).

Cuts: a body is drawn whole by the kit, then clipped into pieces along cut lines; each piece gets its own ink outline along the cut,
a solid flat red cut face and a pale bone line (shots_school_a.cut_face). Pieces only slide and tip: big changes are new drawings.
"""
import os, sys, math, random
_HERE = os.path.dirname(os.path.abspath(__file__))
_BUILD = os.path.join(os.path.dirname(os.path.dirname(_HERE)), "video", "musashi", "build")
for p in (_BUILD, _HERE):
    if p not in sys.path: sys.path.insert(0, p)
import skia
import shots_school_a as SA
from shots_school_a import (BLOOD, BLOOD_L, BONE, spray, pool, fountain, cut_face, crack)
from musashi_fights_a import *          # actor, wield, blade_draw, smear, sil, rimmed, glow, vgrad, mountains, dust, impact_star ...
import musashi_fights_a as MF
import musashi as MS
import shots_15s as S15
import grounding as G                                              # every standing figure and piece stands ON the floor

INK_ = "#0c090b"
# kills: (frame shown, counter value, caption word arriving near it)
KILLS = {1: (513, "04"), 2: (531, "11"), 3: (549, "19"), 4: (567, "26"), 5: (585, "33"), 6: (603, "40"), 7: (621, "48"), 8: (639, "59"), 9: (657, "60+")}
T_STILL = .62                                                     # the moment the stills show: pieces clearly parted

def counter(c, v, flash=0.0):
    MF.counter_plate(c, 540, 92, v, sc=.54, flash=flash)

# ------------------------------------------------------------------ pieces
def piece(draw, region, cuts, inside=True, w=46):
    """draw(c) clipped to region (a skia.Path; inside or outside it), with a cut face and an ink outline along each cut segment (p0, p1, side)"""
    def d(c):
        c.save(); c.clipPath(region, skia.ClipOp.kIntersect if inside else skia.ClipOp.kDifference, True)
        c.saveLayer(None, None); draw(c)
        for p0, p1, side in cuts:
            cut_face(c, p0, p1, side, w)
            c.drawPath(poly([p0, p1], False), skia.Paint(AntiAlias=True, Color=C(INK_), Style=skia.Paint.kStroke_Style, StrokeWidth=18, BlendMode=skia.BlendMode.kSrcATop))
        c.restore(); c.restore()
    return d
def side_of(p0, p1, far=4000):
    """the half-plane left of p0 -> p1 (as a path) and the line extended both ways"""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = uy, -ux
    a0 = (p0[0] - ux * far, p0[1] - uy * far); a1 = (p1[0] + ux * far, p1[1] + uy * far)
    return poly([a0, a1, (a1[0] + nx * far, a1[1] + ny * far), (a0[0] + nx * far, a0[1] + ny * far)]), a0, a1
def halves(draw, p0, p1, w=46):
    """two pieces along the infinite line p0 -> p1: (the piece on the (-uy, ux) side, the other). Going down that is (left, right);
    going left (or down-left) it is (upper, lower)."""
    reg, a0, a1 = side_of(p0, p1)
    return piece(draw, reg, [(a0, a1, 1)], False, w), piece(draw, reg, [(a0, a1, -1)], True, w)
def moved_draw(c, fn, dx=0.0, dy=0.0, rot=0.0, px=0.0, py=0.0):
    c.save(); c.translate(dx, dy); c.translate(px, py); c.rotate(rot); c.translate(-px, -py); fn(c); c.restore()
def plant(c, fn, part, light=0, surf="stone", key=None, dx=0.0):
    """the ground contact of a piece (or figure) whose soles were measured unmoved, slid by dx: part "under" before it, "over" after it"""
    m = G.soles_of(fn, key)
    if m: G.ground_contact(c, m[2] + dx, m[0] - 4, m[3], light, surf, part, feet=[(a + dx, b + dx) for a, b in m[1]])
def planted(c, fn, light=0, surf="stone", key=None, dx=0.0, draw=None):
    plant(c, fn, "under", light, surf, key, dx); (draw or fn)(c); plant(c, fn, "over", light, surf, key, dx)
def ease(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3

# ------------------------------------------------------------------ places
def place_field(c):
    MF.field_dusk(c)
def place_bridge(c):
    """a wooden bridge at night over dark water: the deck runs away from us, railings both sides"""
    vgrad(c, (0, 0, W, 1000), "#141a36", "#3a3a66"); moon(c, 820, 330, 90)
    glow(c, 820, 330, 260, "#c8d0ff", 70)
    mountains(c, 900, "#1e2240", seed=5, hgt=160)
    vgrad(c, (0, 880, W, H), "#1a2440", "#0c1222")
    for k in range(14):
        y = 920 + k * k * 6; c.drawLine(40 + k * 30, y, 1040 - k * 20, y, strokep(C("#3a4a78", 90), 3))
    deck = poly([(380, 930), (700, 930), (1300, H), (-220, H)])
    c.drawPath(deck, fillp(C("#6a4a2e"))); c.drawPath(deck, strokep(INKB, 8))
    for k in range(1, 18):
        t = (k / 18) ** 1.8; y = 930 + (H - 930) * t; xl = 380 + (-220 - 380) * t; xr = 700 + (1300 - 700) * t
        c.drawLine(xl, y, xr, y, strokep(C("#3e2a18"), 3 + 5 * t))
    for sgn in (-1, 1):                                              # railings: a top rail and posts, in perspective
        x0 = 540 + sgn * 160; x1 = 540 + sgn * 900
        c.drawPath(poly([(x0, 860), (x1, 1240), (x1, 1280), (x0, 876)]), fillp(C("#4a321e"))); c.drawPath(poly([(x0, 860), (x1, 1240), (x1, 1280), (x0, 876)]), strokep(INKB, 6))
        for k in range(6):
            t = (k / 5) ** 1.5; x = x0 + (x1 - x0) * t; y = 868 + (1260 - 868) * t; h = 70 + 240 * t
            c.drawPath(rect(x - 6 - 10 * t, y, x + 6 + 10 * t, y + h, 3), fillp(C("#3e2a18"))); c.drawPath(rect(x - 6 - 10 * t, y, x + 6 + 10 * t, y + h, 3), strokep(INKB, 5))
def place_forest(c):
    """a dark cedar forest, shafts of green light"""
    vgrad(c, (0, 0, W, H), "#233a30", "#101a16")
    r = random.Random(4)
    for layer_, (col, n, wmin, wmax) in enumerate((("#2c4a3c", 9, 40, 70), ("#1c3229", 7, 70, 120), ("#11211b", 4, 140, 220))):
        for k in range(n):
            x = r.uniform(-60, W + 60); w_ = r.uniform(wmin, wmax)
            c.drawPath(poly([(x - w_ * .4, -20), (x + w_ * .4, -20), (x + w_ * .55, 1250 + layer_ * 60), (x - w_ * .55, 1250 + layer_ * 60)]), fillp(C(col)))
        if layer_ == 0:
            for k in range(3):
                x = 160 + k * 330; c.drawPath(poly([(x, -20), (x + 120, -20), (x + 300, 1300), (x + 120, 1300)]), fillp(C("#9ad0a0", 26)))
    vgrad(c, (0, 1180, W, H), "#2a3a24", "#141c12")
    grass_band(c, 1240, "#1c2a18", hmin=30, hmax=70, seed=6)
    G.floor_fill(c, 1250, H, "grass", seed=6, n=70)
def place_rain(c):
    """a muddy yard in heavy rain under a slate sky"""
    vgrad(c, (0, 0, W, 1100), "#3a4250", "#5a6270"); mountains(c, 1000, "#2e3440", seed=3, hgt=200)
    vgrad(c, (0, 1000, W, H), "#3a3a3e", "#1e1e22")
    r = random.Random(9)
    for k in range(40):
        x = r.uniform(0, W); y = r.uniform(1060, H); c.drawPath(oval(x, y, r.uniform(40, 120), r.uniform(6, 14)), fillp(C("#6a7480", 120)))
def rain(c, seed=1, a=150):
    r = random.Random(seed)
    for k in range(150):
        x = r.uniform(-200, W + 100); y = r.uniform(-100, H); L = r.uniform(60, 140)
        c.drawLine(x, y, x + L * .28, y + L, strokep(C("#d8e4f0", int(a * r.uniform(.4, 1))), r.uniform(2, 4)))
def place_night(c):
    """a moonlit temple yard: deep blue, a big moon, a torii and pines in silhouette"""
    vgrad(c, (0, 0, W, 1150), "#0a1030", "#24305a"); moon(c, 300, 420, 150); glow(c, 300, 420, 420, "#b8c8ff", 80)
    c.drawPath(rect(640, 560, 680, 1180, 4), fillp(C("#0a0c18"))); c.drawPath(rect(940, 560, 980, 1180, 4), fillp(C("#0a0c18")))
    c.drawPath(smooth([(560, 540), (810, 520), (1060, 540), (1060, 580), (560, 580)], k=.1), fillp(C("#0a0c18"))); c.drawPath(rect(600, 620, 1020, 650, 3), fillp(C("#0a0c18")))
    jp_pine(c, 120, 1180, 1.3, col="#0e1424", dark_="#080a14", trunk="#080a14", seed=3, line=False)
    vgrad(c, (0, 1150, W, H), "#1a2038", "#0a0e1c")
    G.floor_fill(c, 1160, H, "stone", seed=5, n=70)
def place_morning_high(c):
    """seen from high above: the beaten dirt of a field, long morning shadows"""
    S15.dust_s4(c)
    c.drawPaint(skia.Paint(Color=C("#c8b48a", 60), BlendMode=skia.BlendMode.kMultiply))
def place_red(c):
    """a blood-red sky with a huge sun, black ground"""
    vgrad(c, (0, 0, W, 1250), "#5a0408", "#e0301a"); c.drawCircle(540, 900, 420, fillp(C("#ff9a3a"))); glow(c, 540, 900, 600, "#ffd070", 160)
    c.drawPath(smooth([(-40, 1150), (300, 1120), (760, 1140), (1120, 1110), (1120, H), (-40, H)], k=.1), fillp(C("#0c0406")))

# ------------------------------------------------------------------ figures
def victim(who, x, y, s, pose="stand", expr="fear", face=1, view="front", hold=None, **kw):
    return lambda c: actor(c, who, x, y, s, view=view, face=face, pose=pose, stance="stand", expr=expr, ground=False, hold=hold, **kw)
def musashi(x, y, s, pose, expr="cold", view="34", face=1, hold=None, hold_b=None, rim="#ffd890", **kw):
    return lambda c: rimmed(c, lambda cc: actor(cc, "musashi_f", x, y, s, view=view, face=face, pose=pose, stance="stand", expr=expr, hold=hold, hold_b=hold_b, ground=False, **kw), rim=rim, dx=-8, dy=-6)

# ------------------------------------------------------------------ kept layers (memory), so a frame is only placing images
_CACHE = {}; _KILL = [None]
def _use(n):
    if _KILL[0] != n: _CACHE.clear(); _KILL[0] = n
import numpy as _np
def _img(key, fn):
    """fn drawn once; kept cropped to what it drew (a small image draws far faster than a full transparent frame)"""
    if key not in _CACHE:
        s = skia.Surface(W, H); fn(s.getCanvas()); im = s.makeImageSnapshot()
        a = _np.frombuffer(im.tobytes(), _np.uint8).reshape(H, W, 4)[:, :, 3]
        ys = _np.where(a.max(axis=1) > 0)[0]; xs = _np.where(a.max(axis=0) > 0)[0]
        if not len(ys): _CACHE[key] = (None, 0, 0)
        else:
            x0, x1, y0, y1 = max(0, xs[0] - 2), min(W, xs[-1] + 3), max(0, ys[0] - 2), min(H, ys[-1] + 3)
            _CACHE[key] = (im.makeSubset(skia.IRect.MakeLTRB(int(x0), int(y0), int(x1), int(y1))).makeRasterImage(), int(x0), int(y0))
    return _CACHE[key]
_LIN = skia.SamplingOptions(skia.FilterMode.kLinear)
def Lc(c, key, fn, dx=0.0, dy=0.0, rot=0.0, px=0.0, py=0.0, sc=1.0, alpha=1.0):
    """fn drawn once into a kept image, then placed (moved, turned about px, py, scaled)"""
    if alpha <= 0: return
    img, x0, y0 = _img(key, fn)
    if img is None: return
    pt = skia.Paint(Alphaf=min(1.0, alpha)) if alpha < 1 else None
    if not (rot or sc != 1.0 or dx or dy): c.drawImage(img, x0, y0, skia.SamplingOptions(), pt); return
    c.save(); c.translate(dx, dy)
    if rot or sc != 1.0: c.translate(px, py); c.rotate(rot); c.scale(sc, sc); c.translate(-px, -py)
    c.drawImage(img, x0, y0, _LIN, pt); c.restore()
def kpiece(c, key, fn, light, surf, dx=0.0, dy=0.0, rot=0.0, px=0.0, py=0.0):
    """a cut piece on the ground: its contact shadows slid by dx, the kept piece image moved"""
    fk = "k%s_%s" % (_KILL[0], key)
    plant(c, fn, "under", light, surf, fk, dx); Lc(c, key, fn, dx, dy, rot, px, py); plant(c, fn, "over", light, surf, fk, dx)
def stood(fn, light, surf, key, dust=False):
    return lambda cc: G.stand(cc, fn, light, surf, key=key, dust=dust)
def ms_ready(x, y, s, view="34", face=1, rim="#ffd890"):
    """Musashi a beat before the cut: hand on the hilt, cold"""
    return musashi(x, y, s, "_hilt", "cold", view=view, face=face, hold=hilt_hold(), rim=rim)
def _end(c, n, counter_on):
    if counter_on: counter(c, KILLS[n][1], flash=.6 if n == 9 else 0.0)

# ================================================================== K1 vertical split, field at dusk, low and wide
def k1(c, t=T_STILL, terror=False, counter_on=True, **kw):
    _use(1); Lc(c, "bg", place_field)
    body = lambda d: victim("challenger", 540, 600, 1.4, "stand", "dead_x" if d else "horrified")
    if terror:
        Lc(c, "ms_t", stood(ms_ready(540, 760, .55, view="back"), 0, "stone", "k1mst"))
        Lc(c, "vic_t", stood(body(False), 0, "stone", "k1vt")); return _end(c, 1, counter_on)
    Lc(c, "ms", stood(musashi(540, 760, .55, "strike", view="back", hold=wield("katana", 20, 420)), 0, "stone", "k1ms"))
    d = t > .2; L, R = halves(body(d), (540, 0), (540, H), w=58)
    e = ease(t); sl = 70 * e; rt = 10 * e
    Lc(c, "pool", lambda cc: pool(cc, 540, 1360, 280, 70, seed=4), sc=.35 + .65 * e, px=540, py=1360)
    kpiece(c, "L%d" % d, L, 0, "stone", -sl, 0, -rt, 420, 1420); kpiece(c, "R%d" % d, R, 0, "stone", sl, 0, rt, 660, 1420)
    Lc(c, "blood", lambda cc: (fountain(cc, 540, 470, 0), [spray(cc, 540, 720 + k * 200, (-160, -20)[k % 2], 200, n=8, seed=20 + k, w=.8) for k in range(3)]))
    _end(c, 1, counter_on)

# ================================================================== K2 diagonal shoulder to hip, on the bridge at night, medium
# (2026-12-05, Critic PAT-01) Musashi raised in K2, K4, K6 so no hand or blade crosses the caption band y 1290-1450
def k2(c, t=T_STILL, terror=False, counter_on=True, **kw):
    _use(2); Lc(c, "bg", place_bridge)
    body = lambda d: victim("yoshioka", 700, 640, 1.5, "head_back", "dying_agape" if d else "fear", face=-1, view="34")
    if terror:
        Lc(c, "vic_t", stood(body(False), 1, "wood", "k2vt"))
        Lc(c, "ms_t", stood(ms_ready(190, 760, 1.05, view="side", rim="#c8d0ff"), 1, "wood", "k2mst")); return _end(c, 2, counter_on)
    d = t > .15; up, lo = halves(body(d), (1000, 760), (450, 1180), w=50)
    e = ease(t)
    kpiece(c, "lo%d" % d, lo, 1, "wood")
    Lc(c, "up%d" % d, up, -170 * e, 150 * e, -12 * e, 700, 900)
    Lc(c, "blood", lambda cc: (spray(cc, 760, 960, -40, 300, n=16, seed=7), spray(cc, 640, 1060, -150, 220, n=10, seed=8)))
    Lc(c, "ms", stood(musashi(190, 760, 1.05, "follow_low", "cold_smirk", view="side", hold=wield("katana", 6, 520), rim="#c8d0ff"), 1, "wood", "k2ms"))
    Lc(c, "smear", lambda cc: smear(cc, [(100, 560), (380, 620), (700, 820), (1000, 1100)], w0=8, w1=120, col="#e8f0ff", edge="#7080b0", a=200), alpha=1 - e)
    _end(c, 2, counter_on)

# ================================================================== K3 horizontal waist cut, forest, wide
def k3(c, t=T_STILL, terror=False, counter_on=True, **kw):
    _use(3); Lc(c, "bg", place_forest)
    hx, hy, s = 600, 640, 1.05; wy = hy + 330 * s
    body = lambda d: victim("challenger", hx, hy, s, "fists_up", "dead_x" if d else "fear")
    if terror:
        Lc(c, "vic_t", stood(body(False), 0, "grass", "k3vt"))
        Lc(c, "ms_t", stood(ms_ready(850, 900, .9, view="side", face=-1, rim="#b8f0c0"), 0, "grass", "k3mst")); return _end(c, 3, counter_on)
    d = t > .2; top, legs = halves(body(d), (1200, wy - 20), (-100, wy + 20), w=44)
    e = ease(t)
    kpiece(c, "legs%d" % d, legs, 0, "grass")
    Lc(c, "top%d" % d, top, -150 * e, 40 * e * e, -24 * e, hx, wy)
    Lc(c, "blood", lambda cc: (spray(cc, hx, wy - 10, -90, 260, n=14, seed=12), spray(cc, hx - 120, wy, -150, 200, n=8, seed=13)))
    Lc(c, "ms", stood(musashi(850, 900, .9, "follow_low", "cold", view="side", face=-1, hold=wield("katana", 172, 480), rim="#b8f0c0"), 0, "grass", "k3ms", dust=True))
    Lc(c, "smear", lambda cc: smear(cc, [(1100, wy - 30), (800, wy - 10), (400, wy + 10), (60, wy + 30)], w0=6, w1=90, col="#eaffea", edge="#5a8a6a", a=220), alpha=1 - e)
    _end(c, 3, counter_on)

# ================================================================== K4 decapitation, rain, medium close
def k4(c, t=T_STILL, terror=False, counter_on=True, **kw):
    _use(4); Lc(c, "bg", place_rain)
    hx, hy, s = 700, 620, 1.6; ny = hy + 112 * s          # raised 100 (PAT-01): his half-drawn hilt sat in the caption band
    body = lambda d: victim("arima_bald", hx, hy, s, "half_draw", "dead_x" if d else "horrified", face=-1, view="34")
    if terror:
        Lc(c, "vic_t", stood(body(False), -1, "wet", "k4vt"))
        Lc(c, "ms_t", stood(ms_ready(150, 840, 1.1, view="side", rim="#e0ecff"), -1, "wet", "k4mst"))
        Lc(c, "rain", lambda cc: rain(cc, 3)); return _end(c, 4, counter_on)
    neck = ((W + 200, ny - 30), (-200, ny + 30)); d = t > .2
    headpc, _ = halves(body(d), neck[0], neck[1], w=40)
    _, torso = halves(body(False), neck[0], neck[1], w=40)
    e = ease(t)
    kpiece(c, "torso", torso, -1, "wet")
    Lc(c, "fount", lambda cc: fountain(cc, hx + 10, ny - 10, 1))
    Lc(c, "head%d" % d, headpc, -120 * e, -210 * e, -140 * e, hx, hy)    # the head spins up and away
    for k in range(5): c.drawCircle(hx - 120 * e * k / 5 + 30, hy - 210 * e * k / 5 + 160, 16 - 2 * k, fillp(C(BLOOD)))
    Lc(c, "ms", stood(musashi(150, 840, 1.1, "strike", "cold", view="side", face=1, hold=wield("katana", -10, 540), rim="#e0ecff"), -1, "wet", "k4ms"))
    Lc(c, "rain", lambda cc: rain(cc, 3))
    _end(c, 4, counter_on)

# ================================================================== K5 arm off at the shoulder, night, medium
def k5(c, t=T_STILL, terror=False, counter_on=True, **kw):
    _use(5); Lc(c, "bg", place_night)
    hx, hy, s = 380, 640, 1.4
    body = victim("challenger", hx, hy, s, "point", "scream" if not terror else "fear", face=1, view="front", hold=wield("katana", -30, 460))
    if terror:
        Lc(c, "vic_t", stood(body, -1, "stone", "k5vt"))
        Lc(c, "ms_t", stood(ms_ready(860, 900, .85, face=-1, rim="#b8c8ff"), -1, "stone", "k5mst")); return _end(c, 5, counter_on)
    sx = hx + 150 * s
    p0, p1 = (sx, hy + 60 * s), (sx + 60 * s, hy + 330 * s)
    armreg = side_of(p1, p0)[0]
    arm = piece(body, armreg, [(p0, p1, -1)], False, 36); rest = piece(body, armreg, [(p0, p1, 1)], True, 36)
    e = ease(t)
    kpiece(c, "rest", rest, -1, "stone")
    Lc(c, "blood", lambda cc: spray(cc, sx - 10, hy + 160 * s, -10, 260, n=14, seed=31))
    Lc(c, "arm", arm, 40 * e, -170 * e, 40 * e, sx + 100, hy + 180 * s)
    Lc(c, "ms", stood(musashi(860, 900, .85, "follow", "cold_smirk", view="34", face=-1, hold=wield("katana", 200, 460), rim="#b8c8ff"), -1, "stone", "k5ms"))
    _end(c, 5, counter_on)

# ================================================================== K6 X cut with two swords, from high above: four pieces
def k6(c, t=T_STILL, terror=False, counter_on=True, **kw):
    _use(6); Lc(c, "bg", place_morning_high)
    hx, hy, s = 540, 560, 1.45
    body = lambda d: victim("yoshioka", hx, hy, s, "cower", "dead_x" if d else "fear")
    msd = musashi(200, 960, .75, "two_up", "cold_smirk", view="back", hold=wield("katana", -150, 520), hold_b=wield("katana", -30, 520))
    if terror:
        Lc(c, "vic_t", stood(body(False), -1, "dirt", "k6vt"))
        Lc(c, "ms", stood(msd, -1, "dirt", "k6ms")); return _end(c, 6, counter_on)
    d = t > .2; bd = body(d)
    cx, cy = hx, hy + 260 * s
    a = ((cx - 600, cy - 600), (cx + 600, cy + 600)); b = ((cx + 600, cy - 600), (cx - 600, cy + 600))
    ra, a0, a1 = side_of(*a); rb, b0, b1 = side_of(*b)
    e = ease(t); dd = 150 * e
    plant(c, bd, "under", -1, "dirt", "k6body")
    Lc(c, "pool", lambda cc: pool(cc, cx, cy + 40, 220, 160, seed=9), sc=.35 + .65 * e, px=cx, py=cy + 40)
    for q, (ina, inb, (vx, vy), rot) in enumerate(((True, True, (1, 0), 8), (True, False, (0, -1), -6), (False, True, (0, 1), 6), (False, False, (-1, 0), -8))):
        def both(cc, ina=ina, inb=inb):
            cc.saveLayer(None, None)
            cc.save(); cc.clipPath(rb, skia.ClipOp.kIntersect if inb else skia.ClipOp.kDifference, True)
            piece(bd, ra, [(a0, a1, -1 if ina else 1)], ina, 40)(cc); cc.restore()
            cut_face(cc, b0, b1, -1 if inb else 1, 40)
            cc.drawPath(poly([b0, b1], False), skia.Paint(AntiAlias=True, Color=C(INK_), Style=skia.Paint.kStroke_Style, StrokeWidth=18, BlendMode=skia.BlendMode.kSrcATop))
            cc.restore()
        Lc(c, "q%d_%d" % (q, d), both, vx * dd * 1.2, vy * dd, rot * e, cx, cy)
    Lc(c, "blood", lambda cc: [spray(cc, cx, cy, ang, 220, n=9, seed=40 + k, w=.8) for k, ang in enumerate((-135, -45, 45, 135))])
    Lc(c, "ms", stood(msd, -1, "dirt", "k6ms"))
    _end(c, 6, counter_on)

# ================================================================== K7 one stroke through two men, field, wide
def k7(c, t=T_STILL, terror=False, counter_on=True, **kw):
    _use(7); Lc(c, "bg", lambda cc: (MF.field_morning(cc), G.floor_fill(cc, 1150, H, "sand", seed=7, n=60)))
    e = ease(t); d = t > .2
    p0, p1 = (1200, 820), (-120, 960)
    for (x, who, expr, f_) in ((330, "challenger", "horrified", 1), (690, "yoshioka", "fear", -1)):
        body = victim(who, x, 640, 1.05, "hands_up", "dead_x" if (d and not terror) else expr, face=f_, view="34")
        if terror: Lc(c, "vic_t%d" % x, stood(body, -1, "sand", "k7vt%d" % x)); continue
        top, low = halves(body, p0, p1, w=36)
        kpiece(c, "low%d" % x, low, -1, "sand")
        Lc(c, "top%d_%d" % (x, d), top, (-60 if x < 540 else 60) * e, 70 * e, (-14 if x < 540 else 14) * e, x, 900)
        Lc(c, "blood%d" % x, lambda cc, x=x: spray(cc, x, 890, -90 + (-30 if x < 540 else 30), 220, n=10, seed=x))
    if terror:
        Lc(c, "ms_t", stood(ms_ready(940, 1100, .8, view="side"), -1, "sand", "k7mst")); return _end(c, 7, counter_on)
    Lc(c, "ms", stood(musashi(940, 1100, .8, "follow_low", "cold", view="side", face=1, hold=wield("katana", 0, 480)), -1, "sand", "k7ms", dust=True))
    Lc(c, "smear", lambda cc: smear(cc, [(-80, 960), (300, 920), (700, 880), (1000, 860)], w0=10, w1=110, col="#fffaf0", edge="#b09060", a=230), alpha=1 - e)
    _end(c, 7, counter_on)

# ================================================================== K8 the next victim's terrified eye, in the blade (close-up)
K8_BLADE = [(-80, 900), (400, 700), (900, 460), (1180, 340), (1180, 640), (920, 760), (420, 980), (-80, 1160)]
def k8(c, t=T_STILL, terror=False, counter_on=True, pupil=0.0, **kw):
    """t moves the shine along the ridge; pupil (px) trembles the reflected face"""
    _use(8)
    bl = smooth(K8_BLADE, k=.05)
    Lc(c, "bg", lambda cc: (vgrad(cc, (0, 0, W, H), "#0e1222", "#1c2236"), rain(cc, 7, 80), cc.drawPath(moved(bl, 10, 16), fillp(C("#000000", 120))), cc.drawPath(bl, fillp(C("#c6d0dc")))))
    def face(cc):
        cc.save(); cc.clipPath(bl, doAntiAlias=True)
        cc.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Matrix([.55, .25, .2, 0, .04, .25, .6, .2, 0, .05, .25, .3, .7, 0, .12, 0, 0, 0, 1, 0])))
        actor(cc, "challenger", 600, 640, 4.0, view="front", face=1, pose="stand", stance="stand", expr="fear", ground=False)
        cc.restore(); cc.restore()
    c.save(); c.clipPath(bl, doAntiAlias=True)
    Lc(c, "face", face, dx=pupil, dy=pupil * .3)
    sh = -200 + 500 * t                                                 # the shine runs along the ridge
    c.drawPath(smooth([(-80 + sh, 940 - sh * .45), (220 + sh, 820 - sh * .45)], False), strokep(C("#ffffff", 170), 16))
    c.restore()
    Lc(c, "fg", lambda cc: (cc.drawPath(bl, strokep(INKB, 9)), cc.drawPath(smooth([(-80, 1160), (420, 980), (920, 760), (1180, 640)], False), strokep(C("#ffffff"), 6)),
                            rimmed(cc, lambda c2: actor(c2, "musashi_f", 210, 1180, 1.5, view="34", face=1, pose="stand", stance="stand", expr="cold", ground=False, opt=dict(swords=False)), rim="#c8d0ff")))
    _end(c, 8, counter_on)

# ================================================================== K9 silhouette kill against the red sky, wide: 60+
def k9(c, t=T_STILL, terror=False, counter_on=True, glow_k=0.0, **kw):
    _use(9); Lc(c, "bg", place_red)
    if glow_k: glow(c, 540, 900, 520, "#ffd070", int(max(0, min(255, 60 * glow_k))))
    e = ease(t)
    body = victim("challenger", 660, 660, 1.2, "head_back" if not terror else "hands_up", "dead_x" if not terror else "fear", face=-1, view="side")
    sbody = lambda cc: sil(cc, body, "#0c0406")
    msd = (lambda cc: sil(cc, ms_ready(230, 700, 1.05, view="side"), "#0c0406", rim="#ffb04a", w=6)) if terror else \
          (lambda cc: sil(cc, musashi(230, 700, 1.05, "follow_low", "cold_smirk", view="side", face=1, hold=wield("katana", 10, 520)), "#0c0406", rim="#ffb04a", w=6))
    if terror:
        Lc(c, "vic_t", stood(sbody, 0, "dark", "k9vt")); Lc(c, "ms_t", stood(msd, 0, "dark", "k9mst")); return _end(c, 9, counter_on)
    up, lo = halves(sbody, (1100, 720), (480, 1080), w=0.01)
    kpiece(c, "lo", lo, 0, "dark"); Lc(c, "up", up, -10 * e, -120 * e, 14 * e, 720, 900)
    Lc(c, "ms", stood(msd, 0, "dark", "k9ms"))
    def drops(cc):
        for k in range(14):
            r = random.Random(60 + k); cc.drawCircle(640 + r.uniform(-260, 200), 860 + r.uniform(-260, 120), r.uniform(8, 18), fillp(C("#2a0004")))
    Lc(c, "drops", drops)
    _end(c, 9, counter_on)

KILLFN = {1: k1, 2: k2, 3: k3, 4: k4, 5: k5, 6: k6, 7: k7, 8: k8, 9: k9}
MOOD = {1: "sea", 2: "sea", 3: "neutral", 4: "neutral", 5: "sea", 6: "village", 7: "village", 8: "sea", 9: "strike"}
