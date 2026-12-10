"""Miyamoto Musashi, fight and hook sample frames, set A (Artist A, 2026-12-05): the new drawings, light treatments and places for
C1-C5 (the hook), M1-M2 (one win in the sixty) and A1-A6 (the Kyoto school). Imports musashi.py and never edits it: anything the kit needs
changed is overridden here.

Light treatments (fight_frames_artist_requests.md): key + rim on a face (key_glow, rimmed), pure silhouette with a hot rim (sil), the impact
frame as inverted line art and as black on flat red (inverted_lines, sil), a slit of light across the eyes (slit), the backlit near mass
(tinted), a flat cast shadow on a wall or floor (cast_shadow). Places: road_wall, sun_sky, field_dusk, yoshioka_gate, dojo_top, field_morning,
long_hall. Cast added: the Yoshioka students in the school's one dark-brown dye ("student"), a challenger with a high tail ("challenger"), and
bald variants for a cut topknot."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
import skia
from musashi import *
import musashi as MS
import mithridates as M

RED_BAND = "#c0282a"                                                    # Musashi's headband in every fight: the one red that marks him at phone size
BROWN = "#4a3426"; BROWN_H = "#3a2a22"                                   # kenpo-zome: the Yoshioka dye, one colour for every student
F_IMPACT = "C:/Windows/Fonts/impact.ttf"; F_INK = "C:/Windows/Fonts/Inkfree.ttf"; F_JP = "C:/Windows/Fonts/YuGothB.ttc"
_TF = {}
def font(path, size):
    if path not in _TF: _TF[path] = skia.Typeface.MakeFromFile(path)
    return skia.Font(_TF[path], size)

# ============================================================ cast additions
def _student(view, d, n=0, swords=True, helmet=False):
    """a Yoshioka student: shaved pate and chonmage (n odd: a young man's high tail), the school's dark-brown kimono and a darker hakama"""
    head = dict(hair="short" if n % 2 else "bald_sides", hair_col="black", seed=n + 3, brow_w=1.2, hat=topknot("black", "high" if n % 2 else "chonmage"))
    return S(head, dict(build=("mid", "stout", "slim")[n % 3], cloth=BROWN, clothing=[dress(BROWN, BROWN_H, crest="diamond" if n == 0 else None)], shoe="sandal", shoes="#3a2a22"),
             dict(w=66, reach=1.0, hand_scale=.9), scale=(1.0, 1.02, .97)[n % 3], behind=daisho_behind if swords else None, front=daisho_front if swords else None)
def _challenger(view, d, cut=False):
    """one of the sixty: a ronin with a high tail, all blue-grey; cut=True: the tail has been cut off (it flies on its own)"""
    head = dict(hair="short", hair_col="black", seed=11, brow_w=1.3, hat=None if cut else topknot("black", "high"))
    return S(head, dict(build="mid", cloth="#56687e", clothing=[dress("#56687e", "#3e4656")], shoe="sandal", shoes="#3a2a22"), dict(w=68, reach=1.0, hand_scale=.9), scale=1.0)
def _bald(who):
    base = M.CAST[who]
    def spec(view, d, *a, **k):
        sp = dict(base(view, d, *a, **k)); sp["head"] = dict(sp["head"], hat=None); return sp
    return spec
def _banded(view, d, *a, **k):
    """the adult Musashi with the red fight headband"""
    k["band"] = RED_BAND; return MS._musashi(view, d, *a, **k)
M.CAST.update({"student": _student, "challenger": _challenger, "arima_bald": _bald("arima"), "musashi_f": _banded})

_P0 = M._poses
def _poses_a(o):
    return {
        "tasuki": dict(a=((58, 96), (34, 40), "fist"), b=((-58, 96), (-30, 30), "fist"), head_rot=-4),                     # pulling the cord tight across the chest, fists up
        "leap_back": dict(a=((-20, -60), (-96, -130), "grip"), b=((-30, -20), (-110, -96), "grip"), rot=-14, head_rot=6),  # in the air, the stick cocked far back over the head
        "leap_hit": dict(a=((100, -20), (190, -40), "grip"), b=((80, 10), (176, -6), "grip"), rot=14, head_rot=-6),        # the follow-through: arms out, the stick down onto the crown
        "half_draw": dict(a=((o + 30, 70), (o + 70, 74), "grip"), b=((-o + 30, 80), (o + 10, 110), "grip"), head_rot=-22),  # looking up, the sword half drawn
        "head_back": dict(a=((70, 40), (120, 110), "open"), b=((-70, 40), (-120, 110), "open"), rot=-8, head_rot=-26),
        "shoulder_stick": dict(a=((o + 20, 50), (40, -10), "grip"), b=((-o, 84), (-o - 6, 158), "open"), head_rot=-3),      # the stick resting on his shoulder
        "fold": dict(a=((o + 16, 90), (-10, 110), "fist"), b=((-o - 16, 90), (10, 100), "fist")),                        # arms folded (the students on the steps)
        "swing_top": dict(a=((40, -60), (10, -170), "grip"), b=((70, -30), (40, -150), "grip"), head_rot=-6, rot=-3),
        "follow_low": dict(a=((100, 30), (200, 70), "grip"), b=((80, 50), (190, 96), "grip"), rot=12, head_rot=4),
        "uppercut": dict(a=((100, -40), (180, -120), "grip"), b=((80, -10), (170, -96), "grip"), rot=10, head_rot=-10),
        "empty_up": dict(a=((o + 40, 60), (o + 80, 10), "open"), b=((-o - 40, 60), (-o - 80, 14), "open"), head_rot=4),       # hands empty, lifted in shock
        "hilt_ready": dict(a=((o + 30, 80), (o + 26, 160), "grip"), b=((-o + 10, 84), (o - 10, 150), "grip")),
        "hilt_tuck": dict(a=((o - 6, 96), (o + 20, 176), "grip"), b=((-o + 6, 92), (-o + 4, 166), "fist"), head_rot=-6),     # the hand on the hilt, the elbow tucked in to the body
        "swing_low": dict(a=((90, 40), (180, 90), "grip"), b=((70, 60), (170, 110), "grip"), rot=4),
    }
M._poses = lambda o: dict(_P0(o), **_poses_a(o))
M.POSES = sorted(M._poses(70))
M.EXPR.update({
    "fierce": dict(eyes="angry", brows="angry", mouth="grin"), "narrow": dict(eyes="half", brows="angry", mouth="flat"),
    "stunned": dict(eyes="wide", brows="up", mouth="o"), "roar": dict(eyes="angry", brows="angry", mouth="shout"),
    "hit_x": dict(eyes="x", brows="up", mouth="shout"), "cool": dict(eyes="half", brows="flat", mouth="flat"),
})

# ============================================================ light treatments
def _mat(k, t):
    return skia.ColorFilters.Matrix([k, 0, 0, 0, t[0] / 255 * (1 - k), 0, k, 0, 0, t[1] / 255 * (1 - k), 0, 0, k, 0, t[2] / 255 * (1 - k), 0, 0, 0, 1, 0])
def _rgb(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def tinted(c, draw, k=.2, tint="#1a1010"):
    """everything draw() paints, pressed toward one dark tint (k = how much of the real colour stays): a backlit mass"""
    c.saveLayer(None, skia.Paint(ColorFilter=_mat(k, _rgb(tint)))); r = draw(c); c.restore(); return r
def sil(c, draw, col="#0c0608", rim=None, w=5, dirs=None):
    """a pure silhouette with a thin rim: the rim copies (offset round the shape, or along dirs) in the rim colour, then the shape flat on top"""
    if rim:
        dirs = dirs or [(math.cos(a) * w, math.sin(a) * w) for a in np.linspace(0, 2 * math.pi, 9)[:-1]]
        for dx, dy in dirs:
            c.save(); c.translate(dx, dy); tinted(c, draw, 0.0, rim); c.restore()
    return tinted(c, draw, 0.0, col)
def rimmed(c, draw, rim="#ffd27a", dx=-8, dy=-6, a=255):
    """a character with a rim of light on one side: a flat copy in the rim colour shifted toward the light, the drawing over it"""
    c.saveLayer(None, skia.Paint(Alphaf=a / 255)); c.translate(dx, dy); tinted(c, draw, 0.0, rim); c.restore()
    return draw(c)
def key_glow(c, x, y, r, col="#ffe2a8", a=120): glow(c, x, y, r, col, a)
def on_layer(draw, w=W, h=H):
    """draw into a transparent W x H layer; returns the RGBA array (straight from skia: BGRA on Windows) and the result of draw"""
    sf = skia.Surface(w, h); cc = sf.getCanvas(); cc.clear(0); r = draw(cc)
    return sf.makeImageSnapshot().toarray().copy(), r
def img_of(arr):
    return skia.Image.fromarray(np.ascontiguousarray(arr), colorType=skia.ColorType.kBGRA_8888_ColorType)
def inverted_lines(c, draw, line="#ffffff", fill=None, outline=14, inner=5):
    """the impact frame: the same drawing as thick white line art on whatever is under it: a heavy outer contour (outline px) round the whole shape and every ink line inside thickened (inner px)"""
    a, r = on_layer(draw)
    al = a[:, :, 3] > 100; lum = a[:, :, :3].astype(np.int32).sum(axis=2); ink = (al & (lum < 200)).astype(np.uint8)
    m = al.astype(np.uint8)
    ring = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (outline * 2 + 1,) * 2)) & (1 - cv2.erode(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))))
    ink = cv2.dilate(ink, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (inner * 2 + 1,) * 2))
    out = np.zeros_like(a)
    if fill is not None:
        fr = _rgb(fill); out[al] = (fr[2], fr[1], fr[0], 255)
    lr = _rgb(line); sel = (ring > 0) | (ink > 0); out[sel] = (lr[2], lr[1], lr[0], 255)
    out = cv2.GaussianBlur(out, (3, 3), 0)
    c.drawImage(img_of(out), 0, 0); return r
def cast_shadow(c, draw, m, col="#1e2a44", a=150):
    """a flat cast shadow: the silhouette of draw() through the matrix m (a skia.Matrix: skew/scale onto a wall or floor), one flat colour"""
    c.saveLayer(None, skia.Paint(Alphaf=a / 255)); c.concat(m); tinted(c, draw, 0.0, col); c.restore()
def slit(c, y0, y1, a=215, col="#07050a", soft=14):
    """darken everything outside a horizontal slit of light (y0..y1)"""
    for (ya, yb) in ((-10, y0), (y1, H + 10)):
        c.drawRect(skia.Rect.MakeLTRB(0, ya, W, yb), fillp(C(col, a)))
    for k in range(soft):
        c.drawRect(skia.Rect.MakeLTRB(0, y0 + k, W, y0 + k + 1), fillp(C(col, int(a * (1 - k / soft)))))
        c.drawRect(skia.Rect.MakeLTRB(0, y1 - k - 1, W, y1 - k), fillp(C(col, int(a * (1 - k / soft)))))

def tip_target(draw, tx, ty):
    """two passes: draw() once off-screen to find where the recorded tip lands (TIP[0], device px), then return the offset that puts it on (tx, ty)"""
    TIP.clear(); on_layer(draw)
    return (tx - TIP[0][0], ty - TIP[0][1]) if TIP else (0, 0)
TIP = []
def stick_hold(ang, L=440, kind="stick", bow=0.0):
    """a hold that draws the weapon and records the tip in device pixels (for placing a strike tip-on-target)"""
    class H_:
        def __call__(self, c, x, y, a, d):
            g = ang if d > 0 else 180 - ang
            if bow: bent_stick(c, x, y, g, L, bow)
            else: blade_draw(c, x, y, g, L, kind)
            r = math.radians(g); p = c.getTotalMatrix().mapXY(x + L * math.cos(r), y + L * math.sin(r)); TIP[:] = [(p.x(), p.y())]
        def __repr__(self): return "stick_hold(%s,%s,%s)" % (ang, L, kind)
    return H_()
def bent_stick(c, x, y, ang, L_, bow=0.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    off = lambda t: bow * math.sin(math.pi * t) if 0 < t < 1 else 0.0
    top = [(L_ * t, -10 + 2 * t + off(t)) for t in [i / 10 for i in range(-3, 11)]]
    bot = [(L_ * t, 10 - 2 * t + off(t)) for t in [i / 10 for i in range(10, -4, -1)]]
    g = doodle.Group(); g.part(smooth(top + [(L_ + 5, off(1))] + bot + [(-L_ * .33, 0)], k=.12), C("#9a7046"), C("#6a4a2c"), amount=6); g.draw(c); c.restore()

# ============================================================ props and effects
def board_face(c, x0, y0, x1, y1):
    """the challenge paper: FIGHT ME, ruled sign-up lines, line 1 the boy's crooked scrawl MUSASHI (13)"""
    pp = rect(x0, y0, x1, y1, 4); c.drawPath(moved(pp, 6, 8), fillp(C("#000000", 60))); c.drawPath(pp, fillp(C("#f6f0de"))); c.drawPath(pp, strokep(INKB, 5))
    w = x1 - x0; f = font(F_IMPACT, 100); tw = f.measureText("FIGHT ME"); sz = min(100, 100 * (w - 40) / tw); f = font(F_IMPACT, sz); tw = f.measureText("FIGHT ME")
    c.drawString("FIGHT ME", (x0 + x1) / 2 - tw / 2, y0 + sz * .86, f, fillp(C("#1a1418")))
    ly = [y0 + sz * 1.02 + k * (y1 - y0 - sz * 1.02) / 3.3 + 40 for k in range(1, 4)]
    for yy in ly: hand_line(c, x0 + 18, yy, x1 - 18, yy + 2, C("#8a7a6a"), 3)
    fi = font(F_INK, 92); tw = fi.measureText("MUSASHI (13)"); kx = min(.8, (w - 44) / tw)
    c.save(); c.translate(x0 + 20, ly[0] - 8); c.rotate(-4); c.scale(kx, 1.0)
    c.drawString("MUSASHI (13)", 0, 0, fi, strokep(C("#6a1e14"), 4)); c.drawString("MUSASHI (13)", 0, 0, fi, fillp(C("#8e2a1c"))); c.restore()
def board(c, x0, y0, x1, y1, lit="#ffd9a0"):
    """the public board on two posts under a little roof, the paper on it"""
    for px in (x0 + 40, x1 - 40): box(c, rect(px - 14, y0 - 50, px + 14, y1 + 260, 4), "#5a4434", INKB, 8)
    box(c, rect(x0, y0, x1, y1, 6), "#c9a06a", INKB, 8)
    for k in range(1, 5): hand_line(c, x0 + 4, y0 + k * (y1 - y0) / 5, x1 - 4, y0 + k * (y1 - y0) / 5, shade_of("#c9a06a", .6), 4)
    box(c, poly([(x0 - 30, y0), ((x0 + x1) / 2, y0 - 70), (x1 + 30, y0), (x1 + 20, y0 + 16), ((x0 + x1) / 2, y0 - 48), (x0 - 20, y0 + 16)]), "#5a4a44", INKB, 8)
    board_face(c, x0 + 18, y0 + 20, x1 - 18, y1 - 14)
def tag(c, s, x, y, size=60, rot=-4, fill="#f6f0de", ink="#1a1418"):
    """a paper tag with Impact lettering"""
    f = font(F_IMPACT, size); w = f.measureText(s)
    c.save(); c.translate(x, y); c.rotate(rot)
    pl = rect(-w / 2 - 22, -size * .62, w / 2 + 22, size * .62, 6); c.drawPath(moved(pl, 5, 7), fillp(C("#000000", 90))); c.drawPath(pl, fillp(C(fill))); c.drawPath(pl, strokep(INKB, 6))
    c.drawString(s, -w / 2, size * .36, f, fillp(C(ink))); c.restore()
def name_tag(c, name, sub, x, y):
    f = font(F_IMPACT, 64); w = f.measureText(name); fs = font(F_IMPACT, 34); ws = fs.measureText(sub); bw = max(w, ws) + 50
    c.save(); c.translate(x, y); c.rotate(-3)
    pl = rect(-bw / 2, -56, bw / 2, 66, 6); c.drawPath(moved(pl, 6, 8), fillp(C("#000000", 90))); c.drawPath(pl, fillp(C("#1c1a26"))); c.drawPath(pl, strokep(C("#fbf3dc"), 5))
    c.drawString(name, -w / 2, 8, f, fillp(C("#fbf3dc"))); c.drawString(sub, -ws / 2, 50, fs, fillp(C("#e2b84a"))); c.restore()
def title(c, s, cx, y, cap, fill="#ffffff"):
    """big title lettering: Impact, a thick black outline and a drop"""
    f = font(F_IMPACT, cap / .72); w = f.measureText(s)
    if w > 1000: f = font(F_IMPACT, cap / .72 * 1000 / w); w = f.measureText(s)
    x = cx - w / 2
    c.drawString(s, x + 8, y + 12, f, strokep(C("#000000", 140), cap * .3, blur=6))
    c.drawString(s, x, y, f, strokep(C("#0c090b"), cap * .26)); c.drawString(s, x, y, f, fillp(C(fill)))
def counter_plate(c, x, y, value, sc=1.0, flash=0.0, label="DUELS (TO THE DEATH)", foot=None):
    """the duel counter. No "SOURCE:" line by default: his book says "more than sixty contests" and nothing about deaths, so a source tag beside
    "(TO THE DEATH)" was a false attribution (Critic TEXT-01). The label is 76 px so it reads on a phone at the montage's scale .54 (MIN-06)."""
    c.save(); c.translate(x, y); c.scale(sc, sc)
    pl = rect(-430, -118, 430, 118, 30); c.drawPath(moved(pl, 8, 12), fillp(C("#000000", 120))); c.drawPath(pl, fillp(C("#1c1a26"))); c.drawPath(pl, strokep(C("#fbf3dc"), 6))
    f = font(F_IMPACT, 76); w = f.measureText(label); k = min(1.0, 800 / w)
    c.save(); c.scale(k, 1.0); c.drawString(label, -w / 2, -38, f, fillp(C("#e4dcef"))); c.restore()
    if flash: glow(c, 0, 40, 240, "#ffd34a", int(200 * flash))
    f = font(F_IMPACT, 120); s = str(value); w = f.measureText(s); c.drawString(s, -w / 2, 98, f, fillp(C(hexmix("#fbf3dc", "#ffcf3a", flash))))
    c.restore()
    if foot:
        f = font(F_IMPACT, 34); w = f.measureText(foot); c.drawString(foot, x - w / 2 + 2, y + 140 * sc + 2, f, fillp(C("#000000", 160))); c.drawString(foot, x - w / 2, y + 140 * sc, f, fillp(C("#fbf3dc")))
def tasuki(c, hx, hy, s, col="#f4efe6"):
    """the white cord tying back the sleeves: crossed over the chest from each shoulder to the other armpit (head centre hx, hy; s = head scale)"""
    k = s
    for sgn in (1, -1):
        p = smooth([(hx + sgn * 120 * k, hy + 170 * k), (hx + sgn * 30 * k, hy + 250 * k), (hx - sgn * 70 * k, hy + 330 * k), (hx - sgn * 110 * k, hy + 360 * k)], False)
        c.drawPath(p, strokep(INKB, 30 * k)); c.drawPath(p, strokep(C(col), 18 * k))
        c.drawPath(p, strokep(C("#c9c0b4"), 5 * k))
def smear(c, pts, w0=10, w1=160, col="#f4ecd8", edge="#9a7046", a=235):
    """a motion smear: a crescent swept along pts, thin at the start, wide at the end, a coloured edge on its leading side"""
    n = len(pts); left = []; right = []
    for i, (x, y) in enumerate(pts):
        x2, y2 = pts[min(n - 1, i + 1)]; x1, y1 = pts[max(0, i - 1)]; tx, ty = x2 - x1, y2 - y1; L = math.hypot(tx, ty) or 1; nx, ny = -ty / L, tx / L
        w = w0 + (w1 - w0) * (i / (n - 1)) ** 1.4
        left.append((x + nx * w / 2, y + ny * w / 2)); right.append((x - nx * w / 2, y - ny * w / 2))
    p = smooth(left + right[::-1], k=.15)
    c.drawPath(p, fillp(C(col, a))); c.drawPath(smooth(left, False), strokep(C(edge, a), 12))
    for j in range(5):
        q = [(x + (rx - x) * (j + 1) / 6, y + (ry - y) * (j + 1) / 6) for (x, y), (rx, ry) in zip(left, right)]
        c.drawPath(smooth(q[n // 3:], False), strokep(C("#ffffff", 120), 3))
def speed_corridor(c, cx, cy, n=60, r0=300, col="#ffffff", a=160, seed=3):
    r = random.Random(seed)
    for k in range(n):
        ang = r.uniform(0, 2 * math.pi); r1 = r0 + r.uniform(0, 300); r2 = 2200; w = r.uniform(4, 14)
        p = poly([(cx + math.cos(ang) * r1, cy + math.sin(ang) * r1), (cx + math.cos(ang + w / r2) * r2, cy + math.sin(ang + w / r2) * r2), (cx + math.cos(ang - w / r2) * r2, cy + math.sin(ang - w / r2) * r2)])
        c.drawPath(p, fillp(C(col, a)))
def dust(c, x0, y0, x1, y1, n=40, col="#e8d8b8", a=110, seed=5, ang=-4):
    """dust streaks blowing right to left"""
    r = random.Random(seed)
    for k in range(n):
        x = r.uniform(x0, x1); y = r.uniform(y0, y1); L = r.uniform(80, 260); t = r.uniform(3, 10)
        c.drawPath(capsule(x, y, x - L, y + L * math.sin(math.radians(ang)), t), fillp(C(col, int(a * r.uniform(.4, 1)))))
def dust_burst(c, x, y, s=1.0, col="#e6d2aa", seed=2):
    r = random.Random(seed)
    for k in range(9):
        a = math.radians(180 + k * 22 + r.uniform(-8, 8)); d = r.uniform(60, 150) * s; rr = r.uniform(30, 60) * s
        p = oval(x + math.cos(a) * d, y + math.sin(a) * d * .5, rr, rr * .8); c.drawPath(p, strokep(INKB, 6)); c.drawPath(p, fillp(C(col)))
def grass_band(c, y, col, n=60, hmin=80, hmax=220, seed=4, x0=-40, x1=W + 40, lean=50):
    r = random.Random(seed); x = x0
    while x < x1:
        hh = r.uniform(hmin, hmax); ln = r.uniform(-lean, lean)
        c.drawPath(smooth([(x - 20, y + 10), (x + ln * .4, y - hh * .6), (x + ln, y - hh), (x + ln * .5 + 10, y - hh * .5), (x + 20, y + 10)], k=.2), fillp(C(col))); x += r.uniform(20, 46)
def texture(c, x0, y0, x1, y1, cols, n=120, seed=1, sz=(6, 30), flat=.45):
    """painted texture: soft-edged flat dabs in a few close colours (plaster, dirt, wood), not noise"""
    r = random.Random(seed)
    for k in range(n):
        x = r.uniform(x0, x1); y = r.uniform(y0, y1); s = r.uniform(*sz); c.drawPath(oval(x, y, s * 1.6, s * flat), fillp(C(r.choice(cols))))
def boards(c, x0, y0, x1, y1, col, line, n=8, vertical=True, seed=2):
    """planks: a fill, the joints, a little grain"""
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), fillp(C(col))); r = random.Random(seed)
    for k in range(1, n):
        if vertical: x = x0 + (x1 - x0) * k / n; hand_line(c, x, y0, x + r.uniform(-4, 4), y1, C(line), 5)
        else: y = y0 + (y1 - y0) * k / n; hand_line(c, x0, y, x1, y + r.uniform(-4, 4), C(line), 5)
    for k in range(n * 6):
        x = r.uniform(x0, x1); y = r.uniform(y0, y1)
        if vertical: c.drawLine(x, y, x + r.uniform(-3, 3), y + r.uniform(40, 120), strokep(C(line, 90), 2))
        else: c.drawLine(x, y, x + r.uniform(40, 120), y + r.uniform(-3, 3), strokep(C(line, 90), 2))
def katana_spin(c, x, y, ang, L=360):
    """a katana tumbling in the air: the blade, the gold guard, a faint spin arc"""
    c.drawPath(smooth([(x + math.cos(math.radians(ang + a)) * L * .55, y + math.sin(math.radians(ang + a)) * L * .55) for a in range(20, 140, 10)], False), strokep(C("#ffffff", 110), 8))
    blade_draw(c, x - math.cos(math.radians(ang)) * L * .3, y - math.sin(math.radians(ang)) * L * .3, ang, L, "katana")

# ============================================================ places
def sky_gold(c, y1=1300, top="#e8945a", mid="#f6c47a", low="#fff0c4"):
    vgrad(c, (0, 0, W, y1 * .55), top, mid); vgrad(c, (0, y1 * .55, W, y1), mid, low)
def road_low(c, HZ=1240):
    """C1: the village road from knee height in the late afternoon: a big gold sky, the low sun front-left, roofs small on the horizon, the road rushing at us"""
    MS._light((-0.8, -0.6))
    sky_gold(c, HZ, "#d9784a", "#f4b86a", "#ffe6b0")
    for (x_, y_, s_, sd) in ((820, 300, 1.5, 3), (240, 180, 1.1, 5), (640, 520, .8, 2)): cloud(c, x_, y_, s_, "#fff2d8", "#f0b48a", sd)
    glow(c, 120, HZ - 260, 700, "#fff4cc", 230); glow(c, 120, HZ - 260, 260, "#ffffff", 200)
    mountains(c, HZ - 40, "#c48a6a", seed=4, hgt=150); mountains(c, HZ, "#9a6a58", seed=7, hgt=80)
    for (x_, s_, sd) in ((-30, .42, 1), (700, .38, 3), (880, .4, 2)): minka(c, x_, HZ + 6, 320, 170, s_, sd)
    vgrad(c, (0, HZ, W, H), "#c89058", "#8a5a34")
    c.drawPath(poly([(420, HZ), (660, HZ), (W + 900, H), (-900, H)]), fillp(C("#e0b47a")))
    texture(c, -40, HZ + 10, W + 40, H, ["#c99a62", "#eac48c", "#b8844e"], n=160, seed=3, sz=(4, 26))
def road_side(c, HZ=900):
    """C2: the same road side-on: gold sky, a far row of houses, the road a band; Arima small on it"""
    MS._light((-0.8, -0.6))
    sky_gold(c, HZ, "#e08a54", "#f6c27a", "#ffe8b8")
    glow(c, 80, HZ - 200, 600, "#fff4cc", 200)
    for (x_, y_, s_, sd) in ((760, 200, 1.3, 4), (300, 330, .9, 6)): cloud(c, x_, y_, s_, "#fff2d8", "#f0b48a", sd)
    mountains(c, HZ - 20, "#c48a6a", seed=9, hgt=160)
    for (x_, s_, sd) in ((380, .55, 1), (640, .5, 2), (880, .55, 3)): minka(c, x_, HZ + 10, 320, 170, s_, sd)
    vgrad(c, (0, HZ, W, H), "#d6a46a", "#9a6a3e"); hand_line(c, 0, HZ, W, HZ, C("#a87a4a"), 6)
    texture(c, -40, HZ + 10, W + 40, H, ["#c4925a", "#e8c48c", "#b0804c"], n=140, seed=8, sz=(4, 24))
def sun_sky(c, cx=470, cy=560, R=450, ground=1150):
    """C3: a gold-to-crimson sky, a sun disk 900 px across, lines radiating from it, a ground line with grass silhouettes"""
    MS._light((0.0, -1.0))
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((cx, cy), 1500, [C("#ffe9a0"), C("#f8a040"), C("#d8402a"), C("#6a0e1a")], [0, .3, .62, 1])))
    r = random.Random(7)
    for k in range(36):
        a = math.radians(k * 10 + r.uniform(-3, 3)); w = math.radians(r.uniform(1.2, 3.2))
        c.drawPath(poly([(cx + math.cos(a) * R * 1.05, cy + math.sin(a) * R * 1.05), (cx + math.cos(a - w) * 2400, cy + math.sin(a - w) * 2400), (cx + math.cos(a + w) * 2400, cy + math.sin(a + w) * 2400)]), fillp(C("#fff2c0", 70)))
    glow(c, cx, cy, R * 1.7, "#fff6cc", 200)
    c.drawCircle(cx, cy, R, fillp(C("#fff6d6"))); c.drawCircle(cx, cy, R, strokep(C("#ffe08a"), 14))
    c.drawPath(smooth([(-40, ground + 20), (300, ground - 10), (700, ground + 10), (1120, ground - 20), (1120, H), (-40, H)], k=.1), fillp(C("#1a0608")))
    grass_band(c, ground + 10, "#1a0608", hmin=50, hmax=170, seed=3)
def road_wall(c, HZ=1120):
    """C5: the road at ground level in front of a white plaster storehouse wall (kura): dark tiled eave at the top, plaster with soft stains, a stone base, the road in front"""
    MS._light((-0.9, -0.4))
    vgrad(c, (0, 0, W, 300), "#c88a52", "#e8b878")
    c.drawRect(skia.Rect.MakeLTRB(0, 120, W, HZ - 120), fillp(C("#efe2c6")))
    texture(c, 0, 160, W, HZ - 140, ["#e6d6b6", "#f4eacc", "#dccaa6", "#ead9b8"], n=220, seed=11, sz=(10, 46), flat=.5)
    for k in range(6): c.drawLine(0, 340 + k * 150, W, 340 + k * 150 + 4, strokep(C("#d6c29c", 90), 3))
    c.drawPath(poly([(-20, 60), (W + 20, 60), (W + 20, 190), (-20, 190)]), fillp(C("#2a2630")))       # the tiled eave
    for x in range(-20, W + 40, 58): c.drawPath(rect(x, 150, x + 50, 196, 18), fillp(C("#3c3844"))); c.drawLine(x + 25, 66, x + 25, 150, strokep(C("#1a1820"), 6))
    c.drawRect(skia.Rect.MakeLTRB(0, 196, W, 230), fillp(C("#1a1418", 70)))                         # the eave's shadow on the plaster
    c.drawRect(skia.Rect.MakeLTRB(0, HZ - 140, W, HZ), fillp(C("#7a6c62")))                          # stone base
    for x in range(-40, W + 60, 130):
        for row, yy in enumerate((HZ - 140, HZ - 70)): c.drawPath(rect(x + 65 * row, yy + 4, x + 65 * row + 124, yy + 66, 10), fillp(C("#8a7c70"))); c.drawPath(rect(x + 65 * row, yy + 4, x + 65 * row + 124, yy + 66, 10), strokep(C("#4a3e38"), 5))
    vgrad(c, (0, HZ, W, H), "#c49660", "#8e643c"); hand_line(c, 0, HZ, W, HZ, C("#3a2a22"), 7)
    texture(c, -40, HZ + 10, W + 40, H, ["#b8884e", "#d8ac74", "#a07444"], n=150, seed=4, sz=(4, 26))
def field_dusk(c, HZ=1060):
    """the duel field at dusk, slate blue: a cold sky with one warm band low, far hills, flat dry ground"""
    MS._light((0.8, -0.5))
    vgrad(c, (0, 0, W, HZ * .6), "#2c3a5a", "#5a6a8a"); vgrad(c, (0, HZ * .6, W, HZ), "#5a6a8a", "#c8907a")
    glow(c, 860, HZ - 60, 500, "#ffb88a", 120)
    mountains(c, HZ - 30, "#47506a", seed=5, hgt=190); mountains(c, HZ, "#363c52", seed=8, hgt=90)
    vgrad(c, (0, HZ, W, H), "#6a6a72", "#3c3a44"); hand_line(c, 0, HZ, W, HZ, C("#24222c"), 6)
    texture(c, -40, HZ + 10, W + 40, H, ["#5c5c66", "#76767e", "#4c4a56"], n=140, seed=6, sz=(4, 24))
def field_morning(c, HZ=1020):
    """the field outside Kyoto, pale cold morning: white-blue sky, far blue hills, straw grass"""
    MS._light((-0.7, -0.6))
    vgrad(c, (0, 0, W, HZ), "#a8c2d6", "#eef2ee"); glow(c, 160, 420, 520, "#ffffff", 140)
    mountains(c, HZ - 50, "#9cb0c4", seed=12, hgt=200); mountains(c, HZ - 10, "#7e94aa", seed=3, hgt=110)
    vgrad(c, (0, HZ, W, H), "#c8b88a", "#9a8a5a")
    grass_band(c, HZ + 30, "#b8a674", hmin=30, hmax=70, seed=2, lean=20)
    texture(c, -40, HZ + 40, W + 40, H, ["#b8a676", "#d4c494", "#a49262"], n=140, seed=9, sz=(4, 22), flat=.3)
