"""Kyoto duels, redrawn as real sword fights (Artist, 2026-12-05). Sample stills D1-D8 for shots 18-21
("He beat their master, then the master's brother"). Musashi now fights with a steel katana and CUTS.

  D1  Rendaiji field, wide: Seijuro and Musashi face off, full bodies, students watching far behind
  D2  the clash, close: both full blades and both grips, crossed, sparks
  D3  Musashi past him: Seijuro's sword arm cut off at the shoulder, the arm and katana flying, blood spray, the scream
  D4  Seijuro on his knees screaming (he lives, crippled); the arm and sword on the grass; students in horror
  D5  the temple (Sanjusangendo's long veranda), wide: Denshichiro raises the long wooden sword, Musashi waits
  D6  the long wooden sword sliced in two mid-swing; the top flies off
  D7  the diagonal cut, shoulder to hip: the upper half slides off; X eyes, blood, red cut faces with a pale bone line
  D8  aftermath: Musashi walks past toward us, the halves behind him, students in shock

Built for animation next: every picture is a sum of named drawing functions (place, each figure, each flying piece, blood, sparks),
each a pure function of the canvas, so the build can keep each one as a layer and move it. Imports the kit (musashi, musashi_fights_a/b,
fight_frames_a) and never edits it. Run: python kyoto2.py [D1 ... D8 sheet]  (no argument = all)."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2, skia
import fight_frames_a as FFA                       # frame() (grade + caption), wrap_grip, long_hall, field_morning via its star import
from fight_frames_a import *                       # actor, wield, blade_draw, rimmed, glow, impact_star, smear, katana_spin, grass_band, field_morning ...
import musashi_fights_b as FB                      # the Yoshioka student cast ("student", registered last), banners
import musashi as MS
import mithridates as M

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "work", "musashi", "kyoto2"); os.makedirs(OUT, exist_ok=True)
BLOOD = "#a0121a"; BLOOD_L = "#d2343a"; BLOOD_D = "#4a0408"; BONE = "#f2e6cc"

# ------------------------------------------------------------ faces (every character shows a feeling in every frame)
M.EXPR.update({
    "k_cold": dict(eyes="half", brows="angry", mouth="flat"),
    "k_cold_smirk": dict(eyes="half", brows="angry", mouth="smirk"),
    "k_grit": dict(eyes="angry", brows="angry", mouth="grit"),
    "k_tense": dict(eyes="angry", brows="angry", mouth="grit", sweat=True),
    "k_sneer": dict(eyes="half", brows=("flat", "angry"), mouth="smirk"),
    "k_scream": dict(eyes="wide", brows="sad", mouth="shout", sweat=True, tear=True),
    "k_pain": dict(eyes="angry", brows="sad", mouth="shout", sweat=True, tear=True),
    "k_horror": dict(eyes="wide", brows="up", mouth="shout"),
    "k_shock": dict(eyes="wide", brows="up", mouth="o", sweat=True),
    "k_fear": dict(eyes="wide", brows="sad", mouth="wavy", sweat=True),
    "k_rage": dict(eyes="angry", brows="angry", mouth="shout"),
    "k_dead": dict(eyes="x", brows="sad", mouth="shout"),
    "k_watch": dict(eyes="dot", brows="angry", mouth="frown"),
})
_PK = M._poses
STUB = ((34, 56), (44, 84), None)                  # what is left of the sword arm: a short stub of sleeve hanging from the shoulder
def _poses_k(o):
    return {
        "k_guard": dict(a=((96, 30), (176, 0), "grip"), b=((60, 60), (150, 30), "grip"), rot=3),                  # both hands forward at the chest, point up and out
        "k_clash": dict(a=((100, 0), (196, -36), "grip"), b=((66, 34), (176, -14), "grip"), rot=6, head_rot=2),   # pressing in: both hands forward and up
        "k_one_flail": dict(a=STUB, b=((-96, -10), (-150, -96), "open"), rot=-6, head_rot=-12),                 # the sword arm off below the shoulder; the other flung back
        "k_clutch": dict(a=STUB, b=((-30, 70), (90, 40), "open"), head_rot=-14, rot=-4),                        # the other hand reaching across for the stump
        "k_overhead2": dict(a=((70, -80), (96, -190), "grip"), b=((100, -50), (120, -176), "grip"), head_rot=-6, rot=-3),   # hands high and forward: the face reads beside them
        "k_cheeks": dict(a=((60, 30), (36, -84), "open"), b=((-60, 30), (-36, -84), "open")),                   # hands to the cheeks (horror)
        "k_mouth": dict(a=((70, 40), (14, -30), "open"), b=((-70, 60), (-40, 120), "open")),                    # a hand over the mouth
        "k_point": dict(a=((80, 0), (170, -30), "point"), b=((-70, 84), (-76, 158), "fist"), rot=2),
        "k_overhead": dict(a=((40, -66), (0, -176), "grip"), b=((70, -36), (30, -160), "grip"), head_rot=-8, rot=-4),
        "k_swing": dict(a=((110, -50), (190, -120), "grip"), b=((90, -20), (176, -100), "grip"), rot=4, head_rot=-6),
        "k_follow": dict(a=((100, 40), (190, 96), "grip"), b=((76, 60), (176, 120), "grip"), rot=12, head_rot=2),
        "k_walk_low": dict(a=((80, 86), (110, 166), "grip"), b=((-78, 84), (-92, 160), "open")),
    }
M._poses = lambda o: dict(_PK(o), **_poses_k(o)); M.POSES = sorted(M._poses(70))

HOLD = {}
def _canvas(c, x, y):
    m = c.getTotalMatrix(); p = m.mapXY(x, y); return (p.x(), p.y()), m
def aim(kind, tx, ty, over=60, key=None, L=None):
    """a hold that points the weapon from the hand at the canvas point (tx, ty) and on past it by `over` canvas px (both clash blades meet on
    one point). L: a fixed canvas length instead. Records the hand's canvas point, the angle and the length."""
    def h(c, x, y, a, d):
        (hx, hy), m = _canvas(c, x, y); inv = skia.Matrix(); m.invert(inv); q = inv.mapXY(tx, ty); lx, ly = q.x(), q.y()
        sc = math.hypot(m.getScaleX(), m.getSkewY()) or 1.0
        ang = math.degrees(math.atan2(ly - y, lx - x)); Ln = (L or (math.hypot(tx - hx, ty - hy) + over)) / sc
        blade_draw(c, x, y, ang, Ln, kind)
        if key: HOLD[key] = (hx, hy, math.degrees(math.atan2(ty - hy, tx - hx)), Ln * sc)
    return h
def rec(key, inner=None):
    """a hold that records the hand's canvas point (and draws inner in the figure's own units if given)"""
    def h(c, x, y, a, d):
        HOLD[key] = _canvas(c, x, y)[0]
        if inner: inner(c, x, y, a, d)
    return h
def real_y(who, y, s, view, face, pose, stance):
    """at="real": the y to pass with at="head" so the REAL head centre lands on y whatever the stance's drop (musashi.at_head's measure)"""
    off = MS._top(who, s, view=view, face=face, pose=pose, stance=stance, at="head") - MS._top(who, s, view=view, face=face, pose=pose, at="head")
    return y - off
def probe(who, x, y, s, view, face, stance="stand", at="feet", which="a", arm=((1, 0), (2, 0)), pose=None):
    """the canvas point of a hand placed by `arm` (elbow, wrist offsets; default: folded to nothing = the shoulder). which: "a" or "b"."""
    old = M._poses; z = (arm[0], arm[1], "grip"); base = old(70)[pose] if pose else dict(a=((70, 84), (76, 158), "fist"), b=((-70, 84), (-76, 158), "fist"))
    M._poses = lambda o: dict(old(o), _probe=dict(base, **{which: z}))
    sf = skia.Surface(8, 8); HOLD.pop("_p", None)
    if at == "real": y = real_y(who, y, s, view, face, pose or "stand", stance); at = "head"
    try:
        if which == "a": actor(sf.getCanvas(), who, x, y, s, at=at, view=view, face=face, pose="_probe", stance=stance, hold=rec("_p"))
        else: actor(sf.getCanvas(), who, x, y, s, at=at, view=view, face=face, pose="_probe", stance=stance, hold_b=rec("_p"))
    finally: M._poses = old
    return HOLD.pop("_p", None)

# ------------------------------------------------------------ blood and cuts (flat cartoon red; the pale bone line; no organs)
def spray(c, x, y, ang, L_=260, n=14, seed=1, w=1.0, spread=28):
    r = random.Random(seed)
    for k in range(n):
        a = math.radians(ang + r.uniform(-spread, spread)); d = r.uniform(.3, 1.0) * L_; rr = r.uniform(8, 22) * w
        ex, ey = x + math.cos(a) * d, y + math.sin(a) * d
        if k % 3 == 0: c.drawPath(capsule(x + math.cos(a) * d * .25, y + math.sin(a) * d * .25, ex, ey, rr * .8), fillp(C(BLOOD)))
        c.drawCircle(ex, ey, rr, fillp(C(BLOOD))); c.drawCircle(ex, ey, rr, strokep(C(BLOOD_D), 3))
        if k % 4 == 0: c.drawCircle(ex - rr * .3, ey - rr * .3, rr * .3, fillp(C(BLOOD_L)))
def jet(c, x, y, ang, L_=320, w=30, seed=2):
    """a thick arterial jet: a tapering curved ribbon with drops off its end"""
    a = math.radians(ang); ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux
    pts = [(x + ux * L_ * t + nx * 40 * math.sin(t * 2.6), y + uy * L_ * t + ny * 40 * math.sin(t * 2.6) + 90 * t * t) for t in (0, .25, .5, .75, 1.0)]
    for i in range(len(pts) - 1):
        ww = w * (1 - i / len(pts)) + 6; c.drawPath(capsule(*pts[i], *pts[i + 1], ww), fillp(C(BLOOD)))
    c.drawPath(smooth(pts[:4], False), strokep(C(BLOOD_L), w * .25))
    spray(c, *pts[-1], ang + 20, L_ * .45, n=8, seed=seed, w=.8)
def pool(c, x, y, rx, ry, seed=3):
    r = random.Random(seed); p = oval(x, y, rx, ry)
    for k in range(8):
        a = math.radians(k * 45 + r.uniform(-12, 12)); rr = r.uniform(.25, .45)
        p = union(p, oval(x + math.cos(a) * rx * .85, y + math.sin(a) * ry * .85, rx * rr, ry * rr))
    c.drawPath(p, strokep(C(BLOOD_D), 8)); c.drawPath(p, fillp(C(BLOOD))); c.drawPath(oval(x - rx * .3, y - ry * .3, rx * .25, ry * .16), fillp(C(BLOOD_L)))
def cut_face(c, p0, p1, side, w=30):
    """the inside of a cut, painted only where the body is (SrcATop): flat red, a dark edge, a pale bone line"""
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; Ln = math.hypot(dx, dy); nx, ny = -dy / Ln * side, dx / Ln * side
    P = lambda col: skia.Paint(AntiAlias=True, Color=C(col), BlendMode=skia.BlendMode.kSrcATop)
    c.drawPath(poly([p0, p1, (p1[0] + nx * w, p1[1] + ny * w), (p0[0] + nx * w, p0[1] + ny * w)]), P(BLOOD))
    c.drawPath(poly([p0, p1, (p1[0] + nx * 8, p1[1] + ny * 8), (p0[0] + nx * 8, p0[1] + ny * 8)]), P("#5a0408"))
    q = lambda t, o: (p0[0] + dx * t + nx * o, p0[1] + dy * t + ny * o)
    bp = P(BONE); bp.setStyle(skia.Paint.kStroke_Style); bp.setStrokeWidth(7)
    c.drawPath(smooth([q(.25, w * .55), q(.42, w * .5), q(.6, w * .58), q(.78, w * .5)], False), bp)
def half(draw, p0, p1, side, w=36):
    """draw(c) clipped to one side of the line p0 -> p1, with the red cut face and an ink edge along the cut"""
    def d(c):
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]; Ln = math.hypot(dx, dy); ux, uy = dx / Ln, dy / Ln; nx, ny = uy * side, -ux * side
        far = 4000; a0 = (p0[0] - ux * far, p0[1] - uy * far); a1 = (p1[0] + ux * far, p1[1] + uy * far)
        clip = poly([a0, a1, (a1[0] + nx * far, a1[1] + ny * far), (a0[0] + nx * far, a0[1] + ny * far)])
        c.save(); c.clipPath(clip, doAntiAlias=True); c.saveLayer(None, None); draw(c)
        cut_face(c, a0, a1, -side, w)
        c.drawPath(poly([a0, a1], False), skia.Paint(AntiAlias=True, Color=C("#0c090b"), Style=skia.Paint.kStroke_Style, StrokeWidth=16, BlendMode=skia.BlendMode.kSrcATop))
        c.restore(); c.restore()
    return d
def stump(c, x, y, ang, r=40):
    """the red cut end of a limb with the pale bone, facing ang"""
    c.drawPath(oval(x, y, r, r * .62, ang), fillp(C(BLOOD))); c.drawPath(oval(x, y, r, r * .62, ang), strokep(C("#3a0206"), 6))
    c.drawPath(oval(x, y, r * .34, r * .26, ang), fillp(C(BONE))); c.drawPath(oval(x, y, r * .34, r * .26, ang), strokep(C("#3a0206"), 3))
def sparks(c, x, y, r=160, n=18, seed=4):
    """the hit of steel on steel: a white-gold star, long thin spark streaks flying out, a few hot dots"""
    rr = random.Random(seed); glow(c, x, y, r * 1.6, "#fff0b0", 200)
    for k in range(n):
        a = math.radians(rr.uniform(0, 360)); d0 = rr.uniform(.2, .5) * r; d1 = rr.uniform(1.0, 2.2) * r
        p0 = (x + math.cos(a) * d0, y + math.sin(a) * d0); p1 = (x + math.cos(a) * d1, y + math.sin(a) * d1 + .15 * d1 * d1 / r)
        c.drawPath(capsule(*p0, *p1, rr.uniform(3, 6)), fillp(C("#ffb43a"))); c.drawPath(capsule(*p0, *p1, rr.uniform(1.5, 2.5)), fillp(C("#fffbe0")))
    impact_star(c, x, y, r * .7, n=10, seed=seed)
def flash_line(c, pts, w=26, a=235):
    """the white trace of a cut through the air"""
    c.drawPath(smooth(pts, False), strokep(C("#ffffff", a), w)); c.drawPath(smooth(pts, False), strokep(C("#fffbe8", a), w * .4))

def wail(c, mouth, rot, sz, eyes=(), lines=None):
    """the howl of pain over a kit face: a big open wailing mouth (dark, upper teeth, tongue), tear streams running from the eyes, stress lines
    by the head (the kit's "shout" mouth alone read as laughing at phone size)"""
    mx, my = mouth
    for (ex, ey) in eyes:                                                   # tears: a wobbling blue stream from each eye, a drop at its end
        pts = [(ex + 4 * math.sin(t) * sz, ey + 10 * sz + t * 22 * sz) for t in range(5)]
        c.drawPath(smooth(pts, False), strokep(INKB, 17 * sz)); c.drawPath(smooth(pts, False), strokep(C("#8fd0ff"), 10 * sz))
        c.drawCircle(pts[-1][0], pts[-1][1] + 10 * sz, 9 * sz, fillp(C("#8fd0ff"))); c.drawCircle(pts[-1][0], pts[-1][1] + 10 * sz, 9 * sz, strokep(INKB, 4 * sz))
    c.save(); c.translate(mx, my); c.rotate(rot); c.scale(sz, sz)
    m = smooth([(-36, -20), (36, -20), (42, 10), (26, 40), (-26, 40), (-42, 10)], k=.25)
    c.drawPath(m, fillp(C("#3a0c14"))); c.save(); c.clipPath(m, doAntiAlias=True)
    c.drawPath(oval(0, 40, 30, 18), fillp(C("#e0506a"))); c.drawRect(skia.Rect.MakeLTRB(-44, -24, 44, -10), fillp(C("#ffffff"))); c.restore()
    c.drawPath(m, strokep(INKB, 6)); c.restore()
    if lines:
        x, y, a = lines
        for j in (-1, 0, 1):
            aa = math.radians(a + j * 22); c.drawLine(x + math.cos(aa) * 20 * sz, y + math.sin(aa) * 20 * sz, x + math.cos(aa) * 50 * sz, y + math.sin(aa) * 50 * sz, strokep(INKB, 6 * sz))

# ------------------------------------------------------------ figures (rim-lit from the scene's key light)
_FEET = {}
def feet_of(who, x, y, s, at, view, face, pose, stance, **kw):
    """where a figure really meets the ground: drawn once without its weapon, the lowest opaque row is the ground line and the opaque runs
    in the bottom 14 rows are the feet (or knees and shins for a kneeling body). Returns (ground_y, [foot x], spread)."""
    key = (who, x, round(y, 1), s, at, view, face, pose, stance, repr(sorted(kw.items())))
    if key in _FEET: return _FEET[key]
    sf = skia.Surface(W, H); cc = sf.getCanvas(); cc.clear(0)
    actor(cc, who, x, y, s, at=at, view=view, face=face, pose=pose, stance=stance, **{k: v for k, v in kw.items() if k not in ("hold", "hold_b")})
    al = np.frombuffer(sf.makeImageSnapshot().tobytes(), np.uint8).reshape(H, W, 4)[:, :, 3]
    rows = np.where(al.max(axis=1) > 160)[0]; yb = int(rows[-1]) if len(rows) else int(y)
    cols = np.where(al[max(0, yb - 14):yb + 1].max(axis=0) > 160)[0]; groups = []
    for cx in cols:
        if groups and cx - groups[-1][-1] <= 18: groups[-1].append(cx)
        else: groups.append([cx])
    fx = [float(np.mean(g)) for g in groups if len(g) > 4] or [float(x)]
    spread = max(60.0 * s, (max(fx) - min(fx)) + 90 * s)
    _FEET[key] = (yb - 4, fx, spread); return _FEET[key]
def _drawn(c, who, x, y, s, view, face, pose, expr, hold, rim, dx, dy, at, ground, kw):
    st = kw.pop("stance", "stand")
    if at == "real": y = real_y(who, y, s, view, face, pose, st); at = "head"
    r = {}
    def d(cc): r.update(actor(cc, who, x, y, s, at=at, view=view, face=face, pose=pose, stance=st, expr=expr, hold=hold, **kw) or {})
    if ground:
        surface, light = ground; gy, fx, sp = feet_of(who, x, y, s, at, view, face, pose, st, **kw)
        ground_contact(c, (min(fx) + max(fx)) / 2, gy, sp, light, surface, "under", feet=fx, seed=int(x))
    rimmed(c, d, rim=rim, dx=dx, dy=dy)
    if ground: ground_contact(c, (min(fx) + max(fx)) / 2, gy, sp, light, surface, "over", feet=fx, seed=int(x))
    return r
def ms(c, x, y, s, view, face, pose, expr, hold=None, rim="#ffffff", dx=-8, dy=-6, at="feet", ground=None, **kw):
    """Musashi: the red headband, the steel katana. ground=(surface, light_dir): stand him on it (contact + cast shadow, surface over the soles)"""
    return _drawn(c, "musashi_f", x, y, s, view, face, pose, expr, hold, rim, dx, dy, at, ground, kw)
def guy(c, who, x, y, s, view, face, pose, expr, hold=None, rim="#ffffff", dx=-8, dy=-6, at="feet", ground=None, **kw):
    return _drawn(c, who, x, y, s, view, face, pose, expr, hold, rim, dx, dy, at, ground, kw)
def students(c, items, rim="#fff4d8", ground=None):
    """a group of Yoshioka students: (x, feet y, scale, face, pose, expr, n)"""
    for (x, y, s, fc, pose, ex, n) in items:
        _drawn(c, "student", x, y, s, "front" if abs(fc) < 1 else "34", fc if fc else 1, pose, ex, None, rim, -4, -4, "feet", ground, dict(opt=dict(n=n, band=True, swords=True)))

# ------------------------------------------------------------ grounding (the user: "characters look like they are in the air; they should be on solid ground")
def _local_ground_contact(c, x, y, w, light_dir=(-0.6, -0.8), surface="grass", part="under", feet=None, seed=1):
    """a figure standing at ground point (x, y), feet spread about w px. part "under" (before the figure): the oval cast shadow thrown away
    from the light, flattened by the ground's perspective, and a dark hard contact shadow under each foot. part "over" (after the figure):
    the surface lapping over the soles (grass blades, a dirt lip, a board seam line). feet: explicit foot x's, else x -/+ w * .28."""
    lx, ly = light_dir; n = math.hypot(lx, ly) or 1; lx, ly = lx / n, ly / n
    fs = feet or (x - w * .28, x + w * .28)
    if part == "under":
        L_ = w * (.9 + .6 * abs(ly)); cx = x - lx * L_ * .55
        dark = 150 if surface == "boards" else 105
        c.drawPath(oval(cx, y + 4, w * .55 + L_ * .45 * abs(lx), w * .11), fillp(C("#1a1020", dark)))
        for fx in fs:
            c.drawPath(oval(fx, y + 2, w * .2, w * .045 + 3), fillp(C("#0c0810", 225)))
    else:
        r = random.Random(seed); fill = {"grass": "#8a7a4a", "dirt": "#7a6444", "boards": "#3a1a0e"}.get(surface, "#6a5a3a")
        for fx in fs:
            if surface == "grass":
                for k in range(7):
                    bx = fx + r.uniform(-w * .2, w * .2); hh = r.uniform(.06, .14) * w + 6; ln = r.uniform(-.4, .4) * hh
                    c.drawPath(poly([(bx - 4, y + 6), (bx + ln, y + 6 - hh), (bx + 4, y + 6)]), fillp(C(r.choice(["#9a8a58", "#b8a674", "#7e7044"]))))
            elif surface == "dirt":
                for k in range(4):                                          # a few flat clods and grit in front of the sole (an arc read as an eyebrow)
                    bx = fx + r.uniform(-w * .22, w * .22); rr = r.uniform(.012, .03) * w + 2
                    c.drawPath(oval(bx, y + 4 + r.uniform(0, 4), rr * 1.8, rr * .7), fillp(C(r.choice(["#3a3448", "#4a4458", "#2a2636"]) if True else fill)))
            else:
                c.drawLine(fx - w * .24, y + 3, fx + w * .24, y + 3, strokep(C(fill, 200), 3))
try:
    from grounding import ground_contact as _shared_gc                      # the shared helper, when the other Artist's file exists
except Exception:
    _shared_gc = None
def ground_contact(c, x, y, w, light_dir=(-0.6, -0.8), surface="grass", part="under", feet=None, seed=1):
    if _shared_gc is not None and part == "under":
        try: return _shared_gc(c, x, y, w, light_dir, surface)
        except TypeError: pass
    return _local_ground_contact(c, x, y, w, light_dir, surface, part, feet, seed)
def grounded(c, draw, x, y, w, light_dir, surface, seed=1, feet=None):
    """shadows under, the figure, the surface over its soles"""
    ground_contact(c, x, y, w, light_dir, surface, "under", feet, seed); r = draw(c); ground_contact(c, x, y, w, light_dir, surface, "over", feet, seed); return r
LIGHT_FIELD = (-0.6, -0.8); LIGHT_TEMPLE = (0.6, -0.8)
GF = ("grass", LIGHT_FIELD); GT = ("boards", LIGHT_TEMPLE)

def field_ground(c, HZ=1010, path=True, seed=3, near="draw"):
    """the field's floor all the way down: a worn dirt path in perspective, stones growing toward us, grass tufts by depth, tall dark grass at the bottom edge.
    near: "draw" (all), "skip" (all but the near grass), "only" (just the near grass, the same blades: a layer of its own that can sway)"""
    r = random.Random(seed); real = c
    if near == "only": c = skia.Surface(8, 8).getCanvas()
    if path:
        p = smooth([(500, HZ + 6), (580, HZ + 6), (760, HZ + 300), (1180, H + 40), (-140, H + 40), (330, HZ + 300)], k=.12)
        c.drawPath(p, fillp(C("#c9b48a"))); c.drawPath(p, strokep(C("#8a7650"), 5))
        for k in range(40):
            y = HZ + 20 + (H - HZ) * r.random() ** 1.4; t = (y - HZ) / (H - HZ); hw = 40 + 660 * t; xx = 540 + r.uniform(-hw, hw) * .8
            c.drawLine(xx - 14 * (.4 + t), y, xx + 14 * (.4 + t), y, strokep(C("#a8946a"), 3 + 3 * t))
    for k in range(26):                                                   # stones: bigger as they come toward us, each with its dark underside
        y = HZ + 40 + (H - HZ - 40) * r.random() ** 1.3; t = (y - HZ) / (H - HZ); x = r.uniform(-20, W + 20); rx = 8 + 46 * t
        c.drawPath(oval(x + rx * .2, y + rx * .25, rx * 1.05, rx * .35), fillp(C("#3a3020", 110)))
        st = smooth([(x - rx, y), (x - rx * .6, y - rx * .5), (x + rx * .4, y - rx * .55), (x + rx, y - rx * .1), (x + rx * .7, y + rx * .2), (x - rx * .8, y + rx * .2)], k=.2)
        c.drawPath(st, fillp(C("#a09a8a"))); c.drawPath(oval(x - rx * .2, y - rx * .3, rx * .45, rx * .15), fillp(C("#cfcabc"))); c.drawPath(st, strokep(INKB, 2 + 3 * t))
    for (y0, y1, hh, n, col) in ((HZ + 30, HZ + 200, (14, 30), 40, "#a8966a"), (HZ + 200, 1500, (30, 70), 40, "#9a8a58"), (1500, 1760, (60, 120), 34, "#8a7a4a")):
        FB.grass_tufts(c, y0, y1, col, n=n, seed=r.randint(1, 99), h=hh)
    ns = r.randint(1, 99)
    if near != "skip": grass_band(real, H + 20, "#6a5c34", hmin=150, hmax=280, seed=ns)       # the near grass at the bottom edge
def temple_ground(c):
    """the veranda boards all the way down: plank joints staggered in perspective, worn patches, the front edge with gravel below"""
    vp = (980, 1060); r = random.Random(4)
    rows = [1120 + 40 * (1.32 ** k) - 40 for k in range(12)]
    for i, y in enumerate(rows):
        if y > H: break
        for k in range(18):
            x0 = -40 + k * 160 - 600 + (80 if i % 2 else 0)
            t = (y - vp[1]) / (H - vp[1]); xa = vp[0] + (x0 - vp[0]) * t; xb = vp[0] + (x0 + 160 - vp[0]) * t
            if r.random() < .5: c.drawLine(xa, y, xa + (xb - xa) * .02, y + 3, strokep(C("#3a1a0e"), 3))
            c.drawLine(xa, y, xb, y, strokep(C("#4a2414", 160), 2 + 2 * t))
    for k in range(10):
        y = r.uniform(1150, H); t = (y - vp[1]) / (H - vp[1]); x = r.uniform(0, W)
        c.drawPath(oval(x, y, 60 + 120 * t, 8 + 18 * t), fillp(C("#7a4a2c", 70)))
    c.drawRect(skia.Rect.MakeLTRB(0, 1780, W, H), fillp(C("#3a1a10"))); c.drawLine(0, 1780, W, 1780, strokep(INKB, 8))      # the veranda's front beam
    for k in range(60):
        x = r.uniform(0, W); y = r.uniform(1800, H); c.drawPath(oval(x, y, r.uniform(6, 14), r.uniform(4, 8)), fillp(C(r.choice(["#5a3a2a", "#6a4a34", "#4a2a1a"]))))

# ------------------------------------------------------------ places
def rendaiji(c, HZ=1010, near="draw"):
    """Rendaiji field outside Kyoto, cold early morning: the kit's morning field, far pines, the school's banners"""
    MS._light((-0.6, -0.8)); field_morning(c, HZ)
    for (x, s, fl) in ((70, .8, 1), (1010, .9, -1)): MS.jp_pine(c, x, HZ + 30, s, col="#4a6a5a", trunk="#4a3a30", seed=3 + fl, flip=fl)
    field_ground(c, HZ, near=near)
def temple(c):
    """Sanjusangendo's long veranda at dusk: the kit's red-pillared long hall"""
    FFA.long_hall(c); temple_ground(c)
def grass_front(c, y=1250):
    grass_band(c, y, "#b8a070", hmin=90, hmax=200, seed=5); grass_band(c, y + 40, "#9a8458", hmin=70, hmax=160, seed=9)

# ============================================================ D1-D8 as PARTS: every picture is an ordered list of named layers, so the build can keep
# each one and move it by the Choreographer's channels (offsets from the approved still: (0, 0, 0) is the still).
# PARTS[name] = [(part_id, draw(c, **variant), pivot)], drawn in order. PIVOT = the point rot / scale turn about (a figure's ground point,
# a flying piece's cut end). D1(c) ... D8(c) draw every part with its default variant = the approved still.
M.EXPR.update({"k_blink_smirk": dict(eyes="closed", brows="angry", mouth="smirk")})
def draw_parts(c, name, **var):
    for pid, fn, pv in PARTS[name]:
        fn(c, **var.get(pid, {}))

# ---------------------------------------------------------------- THE MASTER (Seijuro), Rendaiji field
STU1 = [(380 + k * 64, 1040, .26, 0, ("fold", "fists_up", "fold", "k_point", "fold", "fists_up")[k], ("k_watch", "k_sneer", "k_watch", "k_tense", "k_sneer", "k_watch")[k], k) for k in range(6)]
def p1_bg(c): rendaiji(c, near="skip")
def p1_banner(i):
    def f(c): (FB.yoshioka_banner(c, 330, 1040, .5) if i == 0 else FB.yoshioka_banner(c, 760, 1040, .5, lean=4))
    return f
def p1_students(c): students(c, STU1, ground=GF)
def p1_sei(c): guy(c, "seijuro", 170, 1200, .62, "side", 1, "k_guard", "k_tense", hold=aim("katana", 540, 880, L=300), ground=GF)
def p1_ms(c): ms(c, 910, 1200, .62, "side", -1, "k_guard", "k_cold", hold=aim("katana", 540, 880, L=300), ground=GF)
def p1_grass(c): field_ground(c, 1010, near="only")

CLASH = (540, 300)
def p2_bg(c):
    MS._light((-0.6, -0.8))
    vgrad(c, (0, 0, W, 1100), "#a8c0d4", "#e8eee6"); vgrad(c, (0, 1100, W, H), "#c8b88a", "#9a8a5a"); field_ground(c, 1100, path=False, seed=8)
    c.drawPath(smooth([(-60, 1110), (220, 1060), (460, 1090), (720, 1050), (1140, 1090), (1140, 1150), (-60, 1150)], k=.2), fillp(C("#8ea0b2"), blur=18))
    MS.speed_lines(c, *CLASH, r0=300, n=40, col="#ffffff", a=110)
def p2_sei(c): guy(c, "seijuro", 160, 1250, 1.08, "side", 1, "k_clash", "k_tense", hold=aim("katana", CLASH[0] + 4, CLASH[1], 140, key="sei"), ground=GF)
def p2_ms(c): ms(c, 920, 1250, 1.08, "side", -1, "k_clash", "k_grit", hold=aim("katana", CLASH[0] - 4, CLASH[1] + 2, 140, key="ms"), ground=GF)
def p2_sparks(c, v=0): sparks(c, *CLASH, r=120, seed=4 + v)

def sword_arm(c, k=1.0, sleeve="#2a2630"):
    """Seijuro's severed sword arm about its cut end at (0, 0), pointing +x: sleeve, the glove locked on the katana, the red end with bone"""
    MS.draw_arm(c, [(0, 0), (120 * k, 10 * k), (220 * k, -30 * k)], sleeve=sleeve, hand="fist", w=56 * k, hand_scale=.9 * k, hand_ang=-20)
    blade_draw(c, 236 * k, -34 * k, -70, 380 * k, "katana", s=1.0)
    FFA.wrap_grip(c, 236 * k, -34 * k, -70, .6 * k)
    stump(c, 0, 0, 0, 34 * k)
SEI3 = (830, 560, 1.1); ARM3 = (340, 250)
def _ex3():
    x, y, s = SEI3; return probe("seijuro", x, y, s, "34", -1, stance="recoil", at="head", arm=STUB[:2], pose="k_one_flail")
def p3_bg(c): rendaiji(c, HZ=1060)
def p3_students(c, face="k_horror"):
    students(c, [(430, 1100, .26, 0, "k_cheeks", face, 1), (490, 1100, .26, 0, "flail", face, 3), (560, 1100, .26, 0, "k_cheeks", face, 5)], ground=GF)
def p3_sei(c):
    x, y, s = SEI3
    guy(c, "seijuro", x, y, s, "34", -1, "k_one_flail", "k_scream", at="head", stance="recoil", ground=GF)
    ex, ey = _ex3()
    wail(c, (918, 622), -30, 1.05, eyes=((928, 548), (986, 598)), lines=(1010, 470, -60))
    stump(c, ex, ey, 60, 40 * s)
def p3_jet(c, v=0):
    ex, ey = _ex3(); jet(c, ex - 4, ey, -125 - 8 * v, 280 + 20 * v, 26, seed=3 + v)
def p3_arm(c):
    c.save(); c.translate(*ARM3); c.rotate(-160); sword_arm(c, 1.0); c.restore()                    # the arm in the air
def p3_drops(c):
    for j in range(5): c.drawCircle(380 + j * 50, 300 + j * 30 + j * j * 6, 15 - j * 2, fillp(C(BLOOD)))   # the blood trailing off the cut end (follows the arm, never turns with it)
def p3_ms(c):
    ex, ey = _ex3()
    flash_line(c, [(ex + 80, ey - 140), (ex - 10, ey + 10), (480, 860), (300, 960)], 22, 210)
    ms(c, 250, 1270, .85, "34", -1, "k_follow", "k_cold", hold=aim("katana", 40, 1200, L=260, key="ms3"), ground=GF)
    hx, hy, a, Ln = HOLD["ms3"]; a = math.radians(a)
    c.drawPath(capsule(hx + math.cos(a) * Ln * .55, hy + math.sin(a) * Ln * .55 - 4, hx + math.cos(a) * Ln * .95, hy + math.sin(a) * Ln * .95 - 4, 6), fillp(C(BLOOD)))
    c.drawCircle(hx + math.cos(a) * Ln * .8, hy + math.sin(a) * Ln * .8 + 30, 8, fillp(C(BLOOD)))

SEI4 = (560, 640, 1.2); ARM4 = (150, 1205)
def p4_bg(c): rendaiji(c, HZ=1000)
def p4_ms(c): ms(c, 960, 1020, .3, "back", 1, "walk_sw", "k_cold", rim="#ffffff", dx=-3, dy=-3, ground=GF)
def p4_students(c):
    students(c, [(100, 1150, .55, 1, "k_cheeks", "k_horror", 1), (230, 1090, .44, 1, "k_mouth", "k_fear", 2),
                 (850, 1090, .46, -1, "k_cheeks", "k_shock", 4), (990, 1150, .55, -1, "k_point", "k_horror", 6)], ground=GF)
def p4_sei(c):
    pool(c, 600, 1200, 230, 36, seed=6)
    x, y, s = SEI4
    guy(c, "seijuro", x, y, s, "front", 1, "k_clutch", "k_pain", at="real", stance="kneel2", ground=GF)
    ex, ey = probe("seijuro", x, y, s, "front", 1, stance="kneel2", at="real", arm=STUB[:2], pose="k_clutch")
    wail(c, (606, 686), -10, 1.15, eyes=((592, 622), (700, 604)), lines=(520, 560, 210))
    stump(c, ex, ey, 80, 32 * s); spray(c, ex + 10, ey, 20, 150, n=9, seed=4, w=.8)
    for j in range(3): c.drawPath(capsule(ex + 4, ey + 30 + j * 60, ex + 2, ey + 66 + j * 60, 10 - j * 2), fillp(C(BLOOD)))
def p4_arm(c):
    c.save(); c.translate(*ARM4); c.rotate(-14); sword_arm(c, .8); c.restore()

# ---------------------------------------------------------------- THE BROTHER (Denshichiro), the temple
LONG = 820                                                        # his long wooden sword (5 shaku), local units
def p5_bg(c): temple(c)
def p5_students(c): students(c, [(890, 1090, .26, -1, "fists_up", "k_sneer", 2), (945, 1090, .26, -1, "fold", "k_watch", 4)], rim="#ffb070", ground=GT)
def p5_den(c): guy(c, "denshichiro", 280, 1220, .72, "34", 1, "k_overhead", "k_rage", hold=wield("bokken", -98, LONG), rim="#ffb070", dx=8, dy=-6, ground=GT)
def p5_ms(c, face="k_cold_smirk"): ms(c, 830, 1220, .6, "34", -1, "sword_low", face, hold=wield("katana", 30, 420), rim="#ffb070", dx=-8, dy=-6, ground=GT)

def wood_piece(c, L_, w=24):
    """a length of the oak sword from 0 to L_ along +x: the pale cut face at 0, the rounded point at L_"""
    bl = smooth([(0, -w / 2), (L_ * .5, -w / 2 - 3), (L_ * .97, -w * .3), (L_, 0), (L_ * .95, w * .25), (L_ * .5, w / 2), (0, w / 2)], k=.07)
    c.drawPath(moved(bl, 4, 6), fillp(C("#000000", 60))); c.drawPath(bl, fillp(C(MS.WOOD))); c.drawPath(bl, strokep(INKB, 7))
    for k_, o in ((.2, -5), (.5, 4), (.75, -3)): c.drawLine(L_ * k_, o, L_ * (k_ + .15), o - 3, strokep(C(MS.WOOD_D), 3))
    c.drawPath(oval(0, 0, 9, w / 2 + 2), fillp(C("#f4e0b4"))); c.drawPath(oval(0, 0, 9, w / 2 + 2), strokep(INKB, 5))
DEN6 = (800, 1250, 1.0); CUTPT6 = (520, 300); WOOD6 = (130, 230)
def p6_bg(c): temple(c); MS.speed_lines(c, *CUTPT6, r0=240, n=44, col="#ffe0b0", a=140)
def p6_den(c, face="k_shock"):
    x, y, s = DEN6
    guy(c, "denshichiro", x, y, s, "34", -1, "k_overhead2", face, hold=aim("bokken", *CUTPT6, 0, key="den6"), rim="#ffb070", dx=8, dy=-6, ground=GT)
    hx, hy, a, Ln = HOLD["den6"]; ar = math.radians(a); ex, ey = hx + math.cos(ar) * Ln, hy + math.sin(ar) * Ln
    c.save(); c.translate(ex, ey); c.rotate(a); c.drawPath(oval(0, 0, 9, 14), fillp(C("#f4e0b4"))); c.drawPath(oval(0, 0, 9, 14), strokep(INKB, 5)); c.restore()
def p6_splinters(c):
    ex, ey = CUTPT6
    for j in range(7): c.drawCircle(ex - 70 + j * 18, ey - 24 - j * 9, 5, fillp(C("#c89a5a")))
def p6_wood(c): c.save(); c.translate(*WOOD6); c.rotate(-28); wood_piece(c, 380, 24); c.restore()   # the top half flying off, turning
def p6_trace(c): flash_line(c, [(180, 760), (330, 470), (520, 300), (820, 170)], 28, 230)
def p6_sparks(c, v=0): sparks(c, *CUTPT6, r=70, n=10, seed=7 + v)
def p6_ms(c): ms(c, 250, 1260, .95, "34", 1, "k_swing", "k_grit", hold=aim("katana", 700, 160, L=520), rim="#ffb070", dx=-8, dy=-6, ground=GT)

DEN7 = (700, 1240, 1.0)
CUT7 = ((520, 640), (980, 1000))                                  # from his shoulder (screen left) down to the other hip: the top slides away from Musashi
SLIDE7 = (170.9, 77.5, 16.0)                                      # the upper half's place in the still: slid along the cut (and off it) and turned
UP7_PIVOT = (CUT7[0][0] + SLIDE7[0], CUT7[0][1] + SLIDE7[1])     # the beats' den_upper dx, dy, rot turn about this point (joined = -SLIDE7)
WOOD7 = ((980, 150), (560, 140))
def den7(c, dead=True, **kw):
    x, y, s = DEN7; actor(c, "denshichiro", x, y, s, at="feet", view="34", face=-1, pose="head_back", stance="stand", expr="k_dead" if dead else "k_shock", **kw)
def _g7(**kw):
    gy, fx, sp = feet_of("denshichiro", DEN7[0], DEN7[1], DEN7[2], "feet", "34", -1, "head_back", "stand", **kw); return (min(fx) + max(fx)) / 2, gy, fx, sp
# animation drawings for shot 29 (the heavy fall): the legs buckle in 4 in-betweens, the upper half's arms go slack in 3
BUCKLE7 = (0.0, .35, .7, 1.0)                                       # den_lower b=0..3: blend from standing to the "_buckle" stance (knees give, hips drop)
SLACK7 = ({}, dict(pose_b="flail", blend=.45), dict(pose_b="limp", blend=.75))   # den_upper a=0 still / 1 arms lag up as it drops / 2 arms flop down on the boards
def _bk7(b):
    return dict(stance_b="_buckle", blend=BUCKLE7[b]) if b else {}
_DROP7 = {}
def drop7(b):
    """how far the hips sink in buckle drawing b (the cut line on the legs sinks with them, so the cut stays on the same place of the body)"""
    if b not in _DROP7:
        sf = skia.Surface(8, 8); cc = sf.getCanvas()
        y0 = actor(cc, "denshichiro", DEN7[0], DEN7[1], DEN7[2], at="feet", view="34", face=-1, pose="head_back", stance="stand", expr="k_dead")["y"]
        r = actor(cc, "denshichiro", DEN7[0], DEN7[1], DEN7[2], at="feet", view="34", face=-1, pose="head_back", stance="stand", expr="k_dead", **_bk7(b))
        _DROP7[b] = (r["y"] - y0) - 8 * r["k"] * BUCKLE7[b]           # minus the head's own dip
    return _DROP7[b]
def p7_bg(c): temple(c)
def p7_lower(c, b=0):
    kw = _bk7(b); gx, gy, fx, sp = _g7(**kw); dd = drop7(b)
    ground_contact(c, gx, gy, sp, LIGHT_TEMPLE, "boards", "under", feet=fx)
    pool(c, gx + 20, gy + 6, 230, 34, seed=2)                                                          # the pool spreads round his feet on the boards
    (x0, y0), (x1, y1) = CUT7
    rimmed(c, half(lambda cc: den7(cc, **kw), (x0, y0 + dd), (x1, y1 + dd), -1), rim="#ffb070", dx=8, dy=-6)   # the lower half, standing (b=0) or buckling
    ground_contact(c, gx, gy, sp, LIGHT_TEMPLE, "boards", "over", feet=fx)
def p7_jet(c, v=0):
    (x0, y0), (x1, y1) = CUT7
    jet(c, (x0 + x1) / 2 - 40, (y0 + y1) / 2 - 30, -110 - 8 * v, 260 + 20 * v, 28, seed=6 + v)
    for t in (.2, .45, .7): spray(c, x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, -100 - 20 * t, 220, n=7, seed=int(t * 20) + 3 * v, w=.85)
def p7_upper(c, a=0):
    (x0, y0), _ = CUT7
    c.save(); c.translate(SLIDE7[0], SLIDE7[1]); c.translate(x0, y0); c.rotate(SLIDE7[2]); c.translate(-x0, -y0)
    rimmed(c, half(lambda cc: den7(cc, **SLACK7[a]), *CUT7, 1), rim="#ffb070", dx=8, dy=-6); c.restore()   # the upper half, slid along the cut
IMP7 = (850, 1248)                                                  # where the upper half's shoulder meets the boards in shot 29
def p7_impact(c, v=0):
    """the upper half hits the boards: a flat dust puff skidding out both ways, a low blood splash, a few clods; v = 0 hit, 1 spread, 2 settling"""
    x, y = IMP7; r = random.Random(40 + v); g = (1.0, 1.45, 1.8)[v]
    for k in range(9):                                              # dust: flat lobes low on the boards, pale warm grey picked up by the hall light
        sx = (-1 if k % 2 else 1) * r.uniform(40, 170) * g; rx = r.uniform(46, 80) * (0.8 + .25 * v); ry = rx * r.uniform(.38, .5)
        cy = y - ry * .55 - r.uniform(0, 26) * g
        c.drawPath(oval(x + sx, cy, rx, ry), fillp(C("#c9a48a", (190, 150, 95)[v])))
        c.drawPath(oval(x + sx - rx * .2, cy - ry * .3, rx * .5, ry * .4), fillp(C("#ecd2bc", (150, 110, 60)[v])))
    if v < 2: spray(c, x - 10, y - 20, -90, (150, 210)[v], n=(10, 8)[v], seed=12 + v, w=(.8, .65)[v], spread=70)   # the splash, thrown up and out
    for k in range(5):                                              # clods of grit kicked along the boards
        cx = x + (-1 if k % 2 else 1) * r.uniform(90, 230) * g; cy = y + r.uniform(-6, 10)
        c.drawPath(oval(cx, cy, 9, 4.5), fillp(C("#3a1a10")))
def p7_wood(i):
    def f(c):
        (x, y), (a, L_) = WOOD7[i], ((-120, 260), (160, 200))[i]
        c.save(); c.translate(x, y); c.rotate(a); wood_piece(c, L_); c.restore()
    return f
def p7_ms(c): ms(c, 200, 1270, .9, "34", 1, "k_follow", "k_grit", hold=aim("katana", 520, 1200, L=380), rim="#ffb070", dx=-8, dy=-6, ground=GT)

def p8_bg(c): temple(c)
def p8_students(c):
    students(c, [(80, 1080, .46, 1, "k_cheeks", "k_horror", 1), (190, 1050, .38, 1, "k_mouth", "k_fear", 3),
                 (940, 1090, .46, -1, "k_cheeks", "k_shock", 5), (1030, 1060, .38, -1, "flail", "k_horror", 2)], rim="#ffb070", ground=GT)
def p8_halves(c):
    def lying(cc): actor(cc, "denshichiro", 700, 1110, .72, at="feet", view="side", face=1, pose="limp", stance="lie_back", expr="k_dead")
    gy, fx, sp = feet_of("denshichiro", 700, 1110, .72, "feet", "side", 1, "limp", "lie_back")
    x0b, x1b = min(fx) - 40, max(fx) + 130                                                             # the body lies ON the boards: its shadow, then the pool
    c.drawPath(oval((x0b + x1b) / 2 + 20, gy + 2, (x1b - x0b) / 2 + 30, 22), fillp(C("#1a0a08", 150)))
    pool(c, (x0b + x1b) / 2 + 30, gy + 4, 270, 40, seed=9)
    lp0, lp1 = (720, 900), (820, 1180)
    rimmed(c, half(lying, lp0, lp1, 1), rim="#ffb070", dx=4, dy=-4)
    c.save(); c.translate(90, 18); rimmed(c, half(lying, lp0, lp1, -1), rim="#ffb070", dx=4, dy=-4); c.restore()
def _tip8():
    HOLD.pop("ms8", None); sf = skia.Surface(8, 8)
    _ms8(sf.getCanvas()); hx, hy, a, Ln = HOLD["ms8"]; ar = math.radians(a); return hx, hy, ar, Ln
def _ms8(c): ms(c, 300, 1260, .95, "front", 1, "k_walk_low", "k_cold", hold=aim("katana", 440, 1260, L=360, key="ms8"), rim="#ffb070", dx=0, dy=-8, ground=GT)
def p8_ms(c):
    _ms8(c); hx, hy, ar, Ln = _tip8(); tx, ty = hx + math.cos(ar) * Ln, hy + math.sin(ar) * Ln
    c.drawPath(capsule(hx + math.cos(ar) * Ln * .6, hy + math.sin(ar) * Ln * .6, tx - 4, ty - 4, 6), fillp(C(BLOOD)))
def p8_drip(c):
    hx, hy, ar, Ln = _tip8(); tx, ty = hx + math.cos(ar) * Ln, hy + math.sin(ar) * Ln
    c.drawCircle(tx, ty + 24, 8, fillp(C(BLOOD)))

PARTS = {
    "D1": [("bg", p1_bg, None), ("banner_l", p1_banner(0), (330, 1040)), ("banner_r", p1_banner(1), (760, 1040)), ("students", p1_students, None),
           ("seijuro", p1_sei, (170, 1200)), ("musashi", p1_ms, (910, 1200)), ("grass", p1_grass, None)],
    "D2": [("bg", p2_bg, None), ("seijuro", p2_sei, (160, 1250)), ("musashi", p2_ms, (920, 1250)), ("sparks", p2_sparks, CLASH)],
    "D3": [("bg", p3_bg, None), ("students", p3_students, None), ("seijuro", p3_sei, (SEI3[0], 1220)), ("jet", p3_jet, None),
           ("drops", p3_drops, ARM3), ("arm", p3_arm, ARM3), ("musashi", p3_ms, (250, 1270))],
    "D4": [("bg", p4_bg, None), ("musashi", p4_ms, (960, 1020)), ("students", p4_students, None), ("seijuro", p4_sei, (560, 1200)), ("arm", p4_arm, ARM4)],
    "D5": [("bg", p5_bg, None), ("students", p5_students, None), ("denshichiro", p5_den, (280, 1220)), ("musashi", p5_ms, (830, 1220))],
    "D6": [("bg", p6_bg, None), ("denshichiro", p6_den, (DEN6[0], DEN6[1])), ("splinters", p6_splinters, CUTPT6), ("wood_top", p6_wood, WOOD6),
           ("trace", p6_trace, None), ("sparks", p6_sparks, CUTPT6), ("musashi", p6_ms, (250, 1260))],
    "D7": [("bg", p7_bg, None), ("den_lower", p7_lower, (DEN7[0], DEN7[1])), ("jet", p7_jet, None), ("den_upper", p7_upper, UP7_PIVOT),
           ("wood_a", p7_wood(0), WOOD7[0]), ("wood_b", p7_wood(1), WOOD7[1]), ("musashi", p7_ms, (200, 1270))],
    # shot-only parts (not in the still; draw_parts skips them): the impact on the boards
    "D7_anim": [("impact", p7_impact, IMP7)],
    "D8": [("bg", p8_bg, None), ("students", p8_students, None), ("halves", p8_halves, None), ("musashi", p8_ms, (300, 1260)), ("drip", p8_drip, (300, 1260))],
}
def D1(c): draw_parts(c, "D1")
def D2(c): draw_parts(c, "D2")
def D3(c): draw_parts(c, "D3")
def D4(c): draw_parts(c, "D4")
def D5(c): draw_parts(c, "D5")
def D6(c): draw_parts(c, "D6")
def D7(c): draw_parts(c, "D7")
def D8(c): draw_parts(c, "D8")

FR = {"D1": (D1, "cold", ["HE", "BEAT", "THEIR", "MASTER"], ["MASTER"]),
      "D2": (D2, "cold", ["HE", "BEAT"], ["BEAT"]),
      "D3": (D3, "cold", ["THEIR", "MASTER"], ["MASTER"]),
      "D4": (D4, "cold", ["THEIR", "MASTER"], ["MASTER"]),
      "D5": (D5, "hot", ["THEN", "THE", "MASTER'S"], []),
      "D6": (D6, "hot", ["THEN", "THE", "MASTER'S"], []),
      "D7": (D7, "hot", ["BROTHER"], ["BROTHER"]),
      "D8": (D8, "hot", ["THE", "MASTER'S", "BROTHER"], ["BROTHER"])}
def sheet(names):
    ims = [cv2.imread(os.path.join(OUT, n + ".jpg")) for n in names]; ims = [i for i in ims if i is not None]
    tw, th = 360, 640; cols = 4; rows = (len(ims) + cols - 1) // cols
    S_ = np.full((rows * (th + 50) + 20, cols * (tw + 16) + 16, 3), 24, np.uint8)
    for k, (n, im) in enumerate(zip(names, ims)):
        x = 16 + (k % cols) * (tw + 16); y = 20 + (k // cols) * (th + 50); S_[y + 30:y + 30 + th, x:x + tw] = cv2.resize(im, (tw, th), interpolation=cv2.INTER_AREA)
        cv2.putText(S_, n, (x, y + 22), cv2.FONT_HERSHEY_SIMPLEX, .8, (255, 255, 255), 2, cv2.LINE_AA)
    cv2.imwrite(os.path.join(OUT, "sheet_kyoto2.jpg"), S_, [cv2.IMWRITE_JPEG_QUALITY, 92])
if __name__ == "__main__":
    args = sys.argv[1:] or list(FR) + ["sheet"]
    for a in args:
        if a == "sheet": sheet(list(FR)); print("sheet"); continue
        fn, sid, cap, hot = FR[a]; HOLD.clear()
        cv2.imwrite(os.path.join(OUT, a + ".jpg"), FFA.frame(fn, sid, cap, hot), [cv2.IMWRITE_JPEG_QUALITY, 93]); print(a)
