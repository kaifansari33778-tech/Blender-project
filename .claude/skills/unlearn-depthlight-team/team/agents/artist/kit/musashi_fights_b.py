"""Musashi fight frames, part B: the Ichijoji ambush (B1-B9). New drawings on top of kit/musashi.py (not edited).

Adds (2026-12-05, Artist B):
  - cast "student": every Yoshioka man in the school's one dark-brown dye (kenpo-zome), with a white headband or a lacquered helmet, build and hair varied;
  - cast "matashichiro": the boy leader in lacquered armour and a helmet too big for him, gold crest. Never hit, never a gag;
  - kabuto() helmet, headband+topknot combinations, crow() (asleep / one eye open / taking off), bloody katana hold, yoshioka banner (standing, cut);
  - top-down pieces: helmet-and-spear man from above, lone figure from above, pine crown from above;
  - light tools: rim() (a hard rim band INSIDE a figure's silhouette on the light side, after the ink line), layer()/put_layer(), blur_layer();
  - places: great_pine() (the hanging pine, painted pads with needle texture), ground painting helpers.
The frames themselves are in fight_frames_b.py."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from musashi import *
import musashi as MS
import mithridates as M
import doodle

RED_BAND = "#d42a2a"                       # Musashi's red headband: the one red accent until the blood
STU, STU_D, STU_H = "#55392a", "#3a271e", "#2e221c"      # the Yoshioka brown (kimono), its shadow, the hakama
LACQ = "#2a1f1c"                           # lacquered helmet
GOLDC = "#e8b83e"

# ============================================================ layers and light
def layer(draw):
    """draw into a transparent full-frame BGRA (premultiplied) numpy layer"""
    buf = np.zeros((H, W, 4), np.uint8)
    s = skia.Surface(buf, skia.ColorType.kBGRA_8888_ColorType, skia.AlphaType.kPremul_AlphaType); draw(s.getCanvas()); del s
    return buf
def put_layer(c, buf, alpha=1.0):
    img = skia.Image.fromarray(np.ascontiguousarray(buf), colorType=skia.ColorType.kBGRA_8888_ColorType, alphaType=skia.AlphaType.kPremul_AlphaType)
    p = skia.Paint(Alphaf=alpha) if alpha < 1 else None
    c.drawImage(img, 0, 0, skia.SamplingOptions(), p)
def _shift(a, dx, dy):
    """a(p + (dx, dy)) with zero fill"""
    dx, dy = int(round(dx)), int(round(dy)); out = np.zeros_like(a); h, w = a.shape
    ys0, ys1 = max(0, -dy), min(h, h - dy); xs0, xs1 = max(0, -dx), min(w, w - dx)
    if ys1 > ys0 and xs1 > xs0: out[ys0:ys1, xs0:xs1] = a[ys0 + dy:ys1 + dy, xs0 + dx:xs1 + dx]
    return out
def rim(buf, L, d1, d2, col, a=1.0, inside=True):
    """a hard rim light on a figure layer: a band just inside the silhouette on the side facing the light L (unit vector toward the light),
    starting d1 px in (past the ink line) and ending d2 px in. Painted over the figure in col."""
    A = buf[:, :, 3] > 140; lx, ly = L; n = math.hypot(lx, ly) or 1; lx, ly = lx / n, ly / n
    band = A & _shift(A, lx * d1, ly * d1) & ~_shift(A, lx * d2, ly * d2)
    # keep the band off the ink: only where the figure is not near-black already at d1 (the line) - the band sits on the fill
    r, g, b = (int(col.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
    al = band.astype(np.float32) * a
    for ch, v in ((0, b), (1, g), (2, r)): buf[:, :, ch] = (buf[:, :, ch] * (1 - al) + v * al).astype(np.uint8)
    return buf
def outer_rim(buf, L, d, col, a=1.0):
    """a thin glow edge OUTSIDE the silhouette toward the light (for silhouettes against a bright sky)"""
    A = buf[:, :, 3] > 140; lx, ly = L; n = math.hypot(lx, ly) or 1; lx, ly = lx / n, ly / n
    band = ~A & _shift(A, -lx * d, -ly * d)
    out = np.zeros_like(buf); r, g, b = (int(col.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
    al = (band * 255 * a).astype(np.uint8); out[:, :, 3] = al
    for ch, v in ((0, b), (1, g), (2, r)): out[:, :, ch] = (band * v * a).astype(np.uint8)
    return out
def darken(buf, k=.3, tint=(20, 16, 34)):
    """press a figure layer toward a dark tint (premultiplied: tint scaled by alpha)"""
    al = buf[:, :, 3:4].astype(np.float32) / 255; t = np.array(tint[::-1], np.float32)
    buf[:, :, :3] = np.clip(buf[:, :, :3] * k + t * al * (1 - k), 0, 255).astype(np.uint8); return buf
def blur_layer(buf, sx, sy=None, ang=None):
    """a motion blur (ang in degrees) or a plain gaussian on a layer"""
    if ang is None: return cv2.GaussianBlur(buf, (0, 0), sx, sigmaY=sy or sx)
    L = int(sx * 2) | 1; k = np.zeros((L, L), np.float32); c0 = L // 2; a = math.radians(ang)
    for t in np.linspace(-c0, c0, L * 2): k[int(round(c0 + t * math.sin(a))), int(round(c0 + t * math.cos(a)))] = 1
    k /= k.sum(); return cv2.filter2D(buf, -1, k)
def fig_layer(who, x, y, s, **kw):
    out = {}
    def d(c): out.update(actor(c, who, x, y, s, **kw))
    buf = layer(d); return buf, out

# ============================================================ hats
def hats(*fs):
    def f(g, yaw=0, back=False):
        for h in fs: h(g, yaw, back)
    return f
def kabuto(col=LACQ, big=1.0, crest=False, brow=-24, rivets=True):
    """a lacquered war helmet: a round bowl to the brow, a small visor, a flared neck guard (shikoro) in three lames.
    big > 1 for the boy's helmet that is too large for him (it comes down to the eyes and sticks out wide)."""
    lt = col
    def f(g, yaw=0, back=False):
        sy = math.sin(math.radians(yaw)); B = big
        # neck guard: a flared skirt behind the head, seen at both sides (more on the far side when turned)
        sk = smooth([(-110 * B, brow - 20), (-128 * B, brow + 56 * B), (-112 * B, brow + 72 * B), (0, brow + 60 * B), (112 * B, brow + 72 * B), (128 * B, brow + 56 * B), (110 * B, brow - 20)], k=.12)
        if not back: sk = minus(sk, oval(sy * 30, 30, 92, 104))
        def lames(c):
            for k_ in (1, 2):
                yy = brow + k_ * 22 * B; c.drawPath(smooth([(-124 * B, yy + 6), (0, yy + 24), (124 * B, yy + 6)], False), strokep(INKB, 4.5))
                c.drawPath(smooth([(-124 * B, yy), (0, yy + 18), (124 * B, yy)], False), strokep(C(GOLDC if crest else "#7a5a40"), 3))
        g.part(sk, C(lt), shade_of(lt, .55), amount=14, after=lames)
        bowl = inter(oval(0, brow - 4, 116 * B, 112 * B), rect(-300, -400, 300, brow + 2))
        def ribs(c):
            for k_ in (-2, -1, 0, 1, 2):
                xx = k_ * 34 * B - sy * 40; c.drawPath(smooth([(xx * .3, brow - 108 * B), (xx, brow - 50 * B), (xx * 1.08, brow)], False), strokep(shade_of(lt, .5), 4))
            c.drawPath(oval(-sy * 10 - 34 * B, brow - 70 * B, 26 * B, 12 * B), fillp(C("#ffffff", 70)))          # the lacquer's shine
        g.part(bowl, C(lt), shade_of(lt, .5), amount=12, after=ribs)
        vis = smooth([(-118 * B + sy * 20, brow - 4), (sy * 50, brow + 10), (118 * B + sy * 20, brow - 4), (110 * B + sy * 20, brow + 10), (sy * 50, brow + 24), (-110 * B + sy * 20, brow + 10)], k=.2)
        if not back: g.part(vis, C(hexmix(lt, "#000000", .3)), None, amount=4)
        if crest and not back:                                           # the gold crest: two horns from a disc on the brow (maedate)
            cx_ = sy * 60 * B; cy_ = brow - 20
            cr = union(oval(cx_, cy_, 20 * B, 20 * B), smooth([(cx_ - 10, cy_ - 8), (cx_ - 60 * B, cy_ - 70 * B), (cx_ - 76 * B, cy_ - 150 * B), (cx_ - 54 * B, cy_ - 90 * B), (cx_ - 6, cy_ - 22)], k=.2),
                       smooth([(cx_ + 10, cy_ - 8), (cx_ + 60 * B, cy_ - 70 * B), (cx_ + 76 * B, cy_ - 150 * B), (cx_ + 54 * B, cy_ - 90 * B), (cx_ + 6, cy_ - 22)], k=.2))
            g.part(cr, C(GOLDC), C("#a07818"), amount=5, after=lambda c: crest_mark(c, cx_, cy_, 12 * B, "diamond", col="#2a1f1c"))
    return f

# ============================================================ cast
def _student(view, d, n=0, helmet=False, band=True, young=None, swords=True, armour=False):
    """a Yoshioka student: one dark-brown dye for all (the school's kenpo-zome). Hair and build vary with n; a white headband (default) or a lacquered helmet."""
    n_ = n % 6; young = (n_ % 3 == 1) if young is None else young
    build = ("mid", "stout", "slim", "mid", "slim", "stout")[n_]; sc = (1.0, 1.03, .97, .99, 1.01, .96)[n_]
    hs = [topknot("black", "high" if young else "chonmage")]
    if helmet: hs = [kabuto(LACQ)]
    elif band: hs.append(hachimaki("#efe6d2"))
    head = dict(hair="short" if (young or helmet) else "bald_sides", hair_col="black", seed=n_ + 11, brow_w=1.3, hat=hats(*hs), marks=("stubble",) if n_ == 4 else ())
    kim = (STU, "#5a3c2c", "#50362a", STU, "#5a3c2c", "#50362a")[n_]
    cl = [dress(kim, STU_H, obi="#1e1814", under="#e2d6bc", collar="#2a1c16")]
    if armour: cl.append(_dou(LACQ, "#8a6a3a"))
    return M.S(head, dict(build=build, cloth=kim, clothing=cl, shoe="sandal", shoes="#3a2a22"), dict(w=66, reach=1.0, hand_scale=.9), scale=sc,
               behind=daisho_behind if swords else None, front=daisho_front if swords else None)
def _dou(col=LACQ, lace="#8a6a3a", top=150, bot=None):
    """a lacquered breastplate (do) over the kimono: horizontal plates laced together, from the chest to the obi"""
    def f(c, i):
        x, b, L = i["cx"], i["b"], i["L"]; X = lambda y, dx=0: x + dx + b(y); ob = bot or 336
        p = smooth([(X(top, -150), top + 10), (X(top - 30, 0), top - 22), (X(top, 150), top + 10), (X(ob, 170), ob), (X(ob, -170), ob)], k=.1)
        c.drawPath(p, fillp(C(col)));
        for k in range(1, 5):
            yy = top + (ob - top) * k / 5; c.drawPath(smooth([(X(yy, -200), yy), (X(yy, 0), yy + 10), (X(yy, 200), yy)], False), strokep(INKB, 5))
            for j in range(-4, 5): c.drawCircle(X(yy, j * 34), yy - 8 + 10 * (1 - (j / 4) ** 2), 4.5, fillp(C(lace)))
        c.drawPath(p, strokep(INKB, 6)); c.drawPath(oval(X(top + 60, -60), top + 60, 40, 16), fillp(C("#ffffff", 50)))
        for s_ in (-1, 1):                                               # the skirt plates (kusazuri) hanging under the obi
            for k in range(2):
                q = rect(X(ob, s_ * (40 + k * 110)) - 50, ob + 30, X(ob, s_ * (40 + k * 110)) + 50, ob + 150, 8)
                c.drawPath(q, fillp(C(col))); c.drawPath(q, strokep(INKB, 5)); c.drawLine(X(ob, s_ * (40 + k * 110)) - 46, ob + 90, X(ob, s_ * (40 + k * 110)) + 46, ob + 90, strokep(C(lace), 5))
    return f
def _boy_leader(view, d):
    """Yoshioka Matashichiro, the boy put at the head of the ambush: a child's body (short, like the young Musashi) in lacquered armour, and a helmet too big for him
    with a gold crest. Shown plainly: never a comic face, never hit."""
    head = dict(hair="short", hair_col="black", seed=21, brow_w=1.1, hat=kabuto("#3a2a22", big=1.32, crest=True, brow=-8))
    cl = [dress("#5a3c2c", obi="#1e1814", short=True, under="#e2d6bc", collar="#2a1c16"), _dou("#3a2a22", GOLDC, top=120)]
    return M.S(head, dict(build="slim", robe=False, skirt=True, length=392, foot=516, cloth="#5a3c2c", legs=None, shoe="sandal", shoes="#3a2a22", clothing=cl),
               dict(w=52, reach=1.0, hand_scale=.9), scale=.82)
def _musashi_red(view, d, swords=True, beard=True):
    return MS._musashi(view, d, band=RED_BAND, swords=swords, beard=beard)
M.CAST.update({"student": _student, "matashichiro": _boy_leader, "musashi_r": _musashi_red})

# extra arm poses (for a figure facing right)
def _poses_b(o):
    hb = ((-o, 84), (-o - 6, 158), "fist")
    return {
        "fold": dict(a=((o + 34, 92), (-34, 104), "fist"), b=((-o - 30, 96), (40, 92), "fist"), head_rot=-3),        # arms folded across the belly, fists tucked
        "sword_down": dict(a=((o + 20, 84), (o + 30, 170), "grip"), b=((-o - 4, 86), (-o - 2, 166), "open")),         # the drawn sword hanging point-down in the leading hand
        "spear_up": dict(a=((o + 10, 40), (o + 40, -40), "grip"), b=((o - 10, 90), (o + 30, 70), "grip"), rot=-2),     # spear raised in both hands
        "flail": dict(a=((80, -40), (100, -140), "open"), b=((-90, -20), (-140, -90), "open"), rot=0),                    # knocked: both arms thrown up and out
        "drop": dict(a=((o + 30, 60), (o + 80, 70), "open"), b=hb, rot=0),                                               # the hand that just let go, open, forward
        "bk_left": dict(a=None, b=hb),
        "fold2": dict(a=((o + 40, 78), (-104, 62), None), b=((-o - 40, 66), (100, 50), None), head_rot=-3),                # arms folded: forearms crossed over the chest, the hands tucked into the sleeves
        "two_sw": dict(a=((100, 30), (196, 20), "grip"), b=((-96, -40), (-110, -150), "grip"), rot=0, head_rot=2),       # two swords: the long sword swept out forward, the short one raised over the head
        "cut_two": dict(a=((110, 30), (230, 80), "grip"), b=((-70, 40), (-160, 10), "grip"), rot=10, head_rot=2),        # two swords: follow-through, long sword forward-down, short sword back
        "walk_sw": dict(a=((o + 24, 84), (o + 36, 168), "fist"), b=((-o - 8, 84), (-o - 22, 160), "open"), head_rot=0),     # walking: the sword hand a fist at his side, the other hand loose                                                                                   # back view: only the far arm from the rig (the sword arm drawn on its own)
        "guard": dict(a=((o + 24, 60), (o + 70, 40), "grip"), b=((o - 20, 80), (o + 50, 64), "grip"), rot=2),           # sword held two-handed in front, mid guard
    }
_PB0 = M._poses
M._poses = lambda o: dict(_PB0(o), **_poses_b(o))
M.POSES = sorted(M._poses(70))

# ============================================================ props
def katana_red(ang=100, L=440):
    """the drawn katana with a red edge (blood) for B8-B9"""
    class H:
        def __call__(self, c, x, y, a, d):
            aa = ang if d > 0 else 180 - ang; blade_draw(c, x, y, aa, L, "katana")
            c.save(); c.translate(x, y); c.rotate(aa)
            c.drawPath(smooth([(L * .42, 9), (L * .7, 6 - L * .03), (L * .97, -L * .045)], False), strokep(C(BLOOD), 9))
            for t in (.55, .8): c.drawCircle(L * t, 14 - t * 10, 6, fillp(C(BLOOD)))
            c.restore()
        def __repr__(self): return "katana_red(%s,%s)" % (ang, L)
    return H()
def spear_prop(c, x0, y0, x1, y1, w=16, col="#6a4a30", tip=True, tip_len=90):
    """a spear shaft from (x0, y0) (butt) to (x1, y1) (the socket), a steel leaf head beyond it"""
    c.drawLine(x0, y0, x1, y1, strokep(INKB, w + 9)); c.drawLine(x0, y0, x1, y1, strokep(C(col), w))
    if tip:
        a = math.atan2(y1 - y0, x1 - x0); ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux; hw = w * .9
        p = smooth([(x1 - nx * hw * .5, y1 - ny * hw * .5), (x1 + ux * tip_len * .35 - nx * hw, y1 + uy * tip_len * .35 - ny * hw), (x1 + ux * tip_len, y1 + uy * tip_len),
                    (x1 + ux * tip_len * .35 + nx * hw, y1 + uy * tip_len * .35 + ny * hw), (x1 + nx * hw * .5, y1 + ny * hw * .5)], k=.12)
        c.drawPath(p, strokep(INKB, 7)); c.drawPath(p, fillp(C(STEEL))); c.drawLine(x1, y1, x1 + ux * tip_len * .85, y1 + uy * tip_len * .85, strokep(C(STEEL_L), 3))
def bow_prop(c, x, y, h=420, ang=0, col="#3a2a22"):
    """a tall Japanese bow (yumi), held upright, gripped below the middle; the string a thin line"""
    c.save(); c.translate(x, y); c.rotate(ang)
    p = smooth([(0, -h * .66), (-34, -h * .3), (-40, 0), (-30, h * .34)], False)
    c.drawLine(0, -h * .66, -30, h * .34, strokep(C("#e8e0cc"), 3))
    c.drawPath(p, strokep(INKB, 17)); c.drawPath(p, strokep(C(col), 9))
    c.restore()
def matchlock(c, x, y, ang=-70, L=420, s=1.0):
    """a matchlock gun (teppo): a long octagonal barrel on a slim wooden stock; the glowing match cord in its serpentine"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    box(c, smooth([(-90, -10), (60, -16), (90, -12), (90, 14), (-60, 16), (-110, 30), (-120, 12)], k=.1), "#6a4428", INKB, 7)
    box(c, rect(40, -11, L, 3, 3), "#3a3640", INKB, 6); c.drawLine(50, -6, L - 10, -6, strokep(C("#7a7680"), 2.5))
    c.drawCircle(L, -4, 6, fillp(C("#111111")))
    c.drawPath(smooth([(20, -12), (10, -40), (-4, -46)], False), strokep(INKB, 6)); c.drawCircle(-6, -46, 6, fillp(C("#ff8a3a"))); c.drawCircle(-6, -46, 3, fillp(C("#fff0b0")))
    c.restore()
def yoshioka_banner(c, x, y, s=1.0, cut=None, lean=0, fall=0.0, col="#efe6d2"):
    """the school's banner (nobori) on its pole, with the crest at the top and 吉岡 down the cloth. (x, y) = the pole's foot.
    cut: y (in banner units above the foot, positive) where the pole has been cut; the top part (cloth and all) is drawn turned by `lean` degrees about
    the cut and pitched toward the lens by `fall` (0..1: grows and foreshortens)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    def pole(y0, y1):
        c.drawLine(0, y0, 0, y1, strokep(INKB, 22)); c.drawLine(0, y0, 0, y1, strokep(C(WOOD_D), 12))
    def top_part():
        c.drawLine(0, -760, 170, -760, strokep(INKB, 18)); c.drawLine(0, -760, 170, -760, strokep(C(WOOD_D), 9))
        cl = smooth([(8, -754), (170, -754), (176, -560), (166, -330), (172, -300), (8, -312)], k=.05)
        c.drawPath(cl, strokep(INKB, 9)); c.drawPath(cl, fillp(C(col)))
        c.save(); c.clipPath(cl, doAntiAlias=True); c.drawPath(moved(cl, 26, 0), fillp(C("#1c1030", 40)))
        for k in range(3): c.drawPath(smooth([(30 + k * 52, -754), (36 + k * 52, -520), (28 + k * 52, -300)], False), strokep(C("#1c1030", 26), 7))
        c.restore()
        c.drawRect(skia.Rect.MakeLTRB(8, -754, 170, -706), fillp(C("#1a1418")))
        c.drawCircle(89, -650, 40, fillp(C("#1a1418"))); crest_mark(c, 89, -650, 28, "diamond", col=col)
        f = skia.Font(skia.Typeface.MakeFromFile(r"C:\Windows\Fonts\YuGothB.ttc"), 104)
        for k, ch in enumerate("吉岡"): c.drawString(ch, 37, -486 + k * 128, f, fillp(C("#1a1418")))
        for k in range(5): c.drawCircle(8, -740 + k * 100, 7, fillp(C(INKB if False else "#1a1418")))          # the cloth's ties to the pole
    if cut is None:
        pole(0, -760); top_part()
    else:
        pole(0, -cut)                                                    # the stump, with a clean slanted cut face
        c.drawPath(poly([(-11, -cut + 8), (11, -cut - 8), (11, -cut + 2), (-11, -cut + 16)]), fillp(C("#efd29a")))
        c.save(); c.translate(0, -cut); c.rotate(lean); sc_ = 1 + .55 * fall; c.scale(sc_, sc_ * (1 - .25 * fall)); c.translate(0, cut)
        pole(-cut - 30, -760); c.drawPath(poly([(-11, -cut - 30 + 8), (11, -cut - 30 - 8), (11, -cut - 30 + 4), (-11, -cut - 30 + 18)]), fillp(C("#efd29a")))
        top_part(); c.restore()
    c.restore()
def lantern(c, x, y, s=1.0, lit=True, pole=None):
    """a paper lantern (chochin) hanging from a short bar or a pole: ribbed white paper, black top and bottom rims, a crest; lit it glows orange"""
    c.save(); c.translate(x, y); c.scale(s, s)
    if pole: c.drawLine(0, -70, pole[0], pole[1], strokep(INKB, 14)); c.drawLine(0, -70, pole[0], pole[1], strokep(C(WOOD_D), 7))
    body = oval(0, 0, 54, 66)
    if lit: glow(c, 0, 0, 220, "#ff9a3a", 150)
    c.drawPath(body, strokep(INKB, 9)); c.drawPath(body, fillp(C("#ffc46a" if lit else "#e8dcc2")))
    c.save(); c.clipPath(body, doAntiAlias=True); c.drawPath(moved(body, 18, 0), fillp(C("#c0401a" if lit else "#b8a888", 120)))
    for k in range(-3, 4): c.drawPath(smooth([(-60, k * 18), (0, k * 18 + 4), (60, k * 18)], False), strokep(C("#a0501a" if lit else "#8a7a66"), 3))
    c.restore(); crest_mark(c, 0, 4, 18, "diamond", col="#2a1f1c")
    for yy in (-66, 66): c.drawPath(rect(-34, yy - 9, 34, yy + 9, 4), fillp(C("#1a1418")))
    c.restore()

# ============================================================ the crow (a real crow: two legs, wings; animal reactions only)
CROW, CROW_L, CROW_SH = "#1c1a24", "#3a3c58", "#0c0b12"
def crow(c, x, y, s=1.0, state="sleep", face=-1, light="#8aa0d0"):
    """a jungle crow perched with its feet at (x, y). state: "sleep" (head sunk, eye shut), "open" (one eye open, the head a little up),
    "fly" (wings up, lifting off, legs dangling). face: which way the beak points."""
    c.save(); c.translate(x, y); c.scale(s * face, s)
    g = Group(out=8, inn=4, )
    if state == "fly":                                                   # lifting off: body tipped up, wings raised in a V with finger primaries, legs dangling
        wf = smooth([(-10, -120), (-40, -260), (10, -400), (30, -320), (60, -390), (70, -300), (100, -350), (90, -230), (40, -130)], k=.12)
        g.part(wf, C(CROW_SH), None, amount=0)
        c.save(); c.rotate(-22)
        body = smooth([(-150, -40), (-60, -150), (40, -170), (100, -120), (90, -40), (30, 0), (-60, 4), (-220, 40), (-250, 30), (-200, 0)], k=.18)
        g2 = Group(out=8, inn=4); g2.part(union(body, oval(78, -168, 56, 52)), C(CROW), C(CROW_SH), amount=16)
        g2.part(smooth([(116, -186), (200, -160), (120, -146)], k=.1), C("#2a2830"), None)
        c.restore()
        wn = smooth([(-60, -100), (-210, -250), (-200, -380), (-150, -300), (-140, -410), (-100, -310), (-70, -400), (-50, -280), (0, -130)], k=.12)
        g.draw(c); c.save(); c.rotate(-22); g2.draw(c)
        c.drawCircle(96, -176, 15, fillp(C("#f2efe6"))); c.drawCircle(96, -176, 15, strokep(INKB, 4)); c.drawCircle(100, -176, 7.5, fillp(C("#111111"))); c.restore()
        g3 = Group(out=8, inn=4); g3.part(wn, C(CROW), C(CROW_SH), amount=12, after=lambda c: [c.drawLine(-60 - k * 30, -140 - k * 10, -140 - k * 20, -260 - k * 30, strokep(C(CROW_L), 4)) for k in range(3)]); g3.draw(c)
        for lx in (-30, 0): c.drawLine(lx, -20, lx - 24, 50, strokep(INKB, 10)); c.drawLine(lx, -20, lx - 24, 50, strokep(C("#4a4650"), 5))
        c.restore(); return
    up = 30 if state == "open" else 0
    body = smooth([(-150, -40), (-60, -150), (40, -170), (100, -120), (90, -40), (30, 0), (-60, 4), (-220, 40), (-250, 30), (-200, 0)], k=.18)
    head = oval(78, -168 - up, 56, 52)
    g.part(union(body, head), C(CROW), C(CROW_SH), amount=16, after=lambda c: (
        c.drawPath(smooth([(-120, -60), (-40, -120), (40, -120)], False), strokep(C(light, 140), 6)),
        c.drawPath(smooth([(-100, -30), (-20, -64), (50, -60)], False), strokep(C(CROW_L), 4))))
    beak = smooth([(116, -186 - up), (200, -158 - up), (120, -146 - up)], k=.1) if state == "open" else smooth([(108, -150), (176, -120), (104, -118)], k=.1)
    g.part(beak, C("#2a2830"), None)
    g.draw(c)
    ex, ey = 96, -176 - up
    if state == "sleep":
        ink_line(c, [(ex - 16, ey + 2), (ex, ey + 9), (ex + 14, ey + 1)], 5, C("#8a8aa0"))
    else:
        c.drawCircle(ex, ey, 15, fillp(C("#f2efe6"))); c.drawCircle(ex, ey, 15, strokep(INKB, 4)); c.drawCircle(ex + 4, ey, 7.5, fillp(C("#111111")))
        ink_line(c, [(ex - 18, ey - 18), (ex + 16, ey - 12)], 5, C("#8a8aa0"))
    for lx in (-10, 30):                                                 # feet round the branch
        c.drawLine(lx, -6, lx - 4, 20, strokep(INKB, 11)); c.drawLine(lx, -6, lx - 4, 20, strokep(C("#4a4650"), 5))
        for tx in (-14, 0, 14): c.drawLine(lx - 4, 20, lx - 4 + tx, 32, strokep(INKB, 7))
    c.restore()

# ============================================================ the hanging pine (Ichijoji sagari-matsu), painted
def needle_pad(c, x, y, w, h, col, dark, lite_, seed=1, line=True, rimc=None, rim_side=1):
    """one cloud-shaped pad of needles: lobed top edge, flat dark underside, short needle strokes on the lit top; optional rim light on one side"""
    r = random.Random(seed); p = oval(x, y, w, h)
    for k in range(6): p = union(p, oval(x + (k - 2.5) * w * .34, y - h * .4 + r.uniform(-10, 10), w * .3, h * .66))
    if line: c.drawPath(p, strokep(INKB, 10))
    c.drawPath(p, fillp(C(col)))
    c.save(); c.clipPath(p, doAntiAlias=True)
    c.drawPath(minus(p, moved(p, 0, -h * .42)), fillp(C(dark)))
    for k in range(int(w * .5)):                                         # needle tufts: short fans of strokes on the top half
        px, py = x + r.uniform(-w * 1.1, w * 1.1), y - h * r.uniform(-.1, .9)
        for a in (-30, 0, 30):
            aa = math.radians(-90 + a + r.uniform(-10, 10)); L_ = r.uniform(10, 20)
            c.drawLine(px, py, px + L_ * math.cos(aa), py + L_ * math.sin(aa), strokep(C(lite_), 2.6))
    if rimc: c.drawPath(minus(p, moved(p, -rim_side * 16, 8)), fillp(C(rimc)))
    c.restore()
    return p
def great_pine(c, x, y, s=1.0, tw=1.0, col="#2c4a40", dark="#16241f", lite_="#4f7a62", trunk="#4a3a30", trunk_d="#2a201c", seed=7, rimc=None, rim_side=1, pads=None, flip=1, line=True):
    """the great hanging pine: a thick leaning, twisting trunk, long branches reaching out sideways and DOWN (the 'hanging' pine), layered pads.
    (x, y) = the trunk's foot. Returns the branch points where something can perch."""
    r = random.Random(seed); c.save(); c.translate(x, y); c.scale(s * flip, s)
    tr = smooth([(x_ * (tw if y_ > -560 else 1 + (tw - 1) * .4), y_) for x_, y_ in [(-70, 0), (-50, -160), (-10, -330), (-40, -480), (10, -620), (40, -640), (40, -480), (70, -330), (40, -160), (70, 0), (120, 30), (-120, 30)]], k=.14)
    c.drawPath(tr, strokep(INKB, 14) if line else fillp(C(trunk))); c.drawPath(tr, fillp(C(trunk)))
    c.save(); c.clipPath(tr, doAntiAlias=True); c.drawPath(moved(tr, 40, 0), fillp(C(trunk_d)))
    for k in range(14): yy = -k * 46 - r.uniform(0, 20); c.drawPath(smooth([(-80, yy), (-20, yy - 12), (20, yy - 4), (80, yy - 14)], False), strokep(C(trunk_d), 5))   # bark plates
    if rimc: c.drawPath(minus(tr, moved(tr, -rim_side * 14, 0)), fillp(C(rimc)))
    c.restore()
    BR = pads or [((-40, -460), (-330, -560), (-520, -430), 250, 70), ((20, -560), (300, -700), (480, -600), 230, 66), ((10, -620), (-120, -800), (-260, -820), 220, 70),
                  ((30, -620), (150, -860), (60, -960), 180, 66), ((-20, -330), (-260, -330), (-460, -200), 210, 56), ((40, -380), (280, -400), (440, -300), 200, 56)]
    perch = []
    for (a, b, e, w, h) in BR:                                           # branch: a thick tapering limb that arcs out and droops
        br = smooth([a, b, e], False)
        if line: c.drawPath(br, strokep(INKB, 40))
        c.drawPath(br, strokep(C(trunk), 28)); perch.append(b)
        for sub in (-1, 1):
            q = smooth([e, (e[0] + sub * w * .5, e[1] + h * .4), (e[0] + sub * w * .8, e[1] + h * 1.2)], False)
            if line: c.drawPath(q, strokep(INKB, 18))
            c.drawPath(q, strokep(C(trunk), 10))
    for k, (a, b, e, w, h) in enumerate(BR):
        needle_pad(c, e[0], e[1], w, h, col, dark, lite_, seed + k, line, rimc, rim_side)
        needle_pad(c, (b[0] + e[0]) / 2, (b[1] + e[1]) / 2 - 40, w * .6, h * .8, col, dark, lite_, seed + 20 + k, line, rimc, rim_side)
        for sub in (-1, 1):                                              # the hanging tips
            needle_pad(c, e[0] + sub * w * .8, e[1] + h * 1.4, w * .34, h * .6, col, dark, lite_, seed + 40 + k * 2 + sub, line, rimc, rim_side)
    c.restore()
    return [(x + px * s * flip, y + py * s) for px, py in perch]

# ============================================================ painted ground and sky helpers (texture without grain: shapes and strokes)
def ground_strokes(c, y0, y1, col, n=140, seed=3, x0=-40, x1=W + 40, wmin=30, wmax=140, th=(3, 7), alpha=255):
    r = random.Random(seed)
    for k in range(n):
        y = y0 + (y1 - y0) * r.random() ** .7; t = (y - y0) / max(1, (y1 - y0)); x = r.uniform(x0, x1); w = r.uniform(wmin, wmax) * (.4 + t)
        c.drawPath(smooth([(x - w, y), (x, y - r.uniform(0, 4)), (x + w, y + r.uniform(-3, 3))], False), strokep(C(col, alpha), r.uniform(*th) * (.6 + t)))
def grass_tufts(c, y0, y1, col, n=60, seed=5, x0=-40, x1=W + 40, h=(30, 90), alpha=255):
    r = random.Random(seed)
    for k in range(n):
        y = y0 + (y1 - y0) * r.random() ** .8; t = (y - y0) / max(1, y1 - y0); x = r.uniform(x0, x1); hh = r.uniform(*h) * (.5 + t)
        for j in range(r.randint(3, 6)):
            dx = r.uniform(-14, 14) * (.5 + t); lean = r.uniform(-.5, .5)
            c.drawPath(poly([(x + dx - 4 * (.5 + t), y), (x + dx + lean * hh, y - hh * r.uniform(.6, 1.0)), (x + dx + 4 * (.5 + t), y)]), fillp(C(col, alpha)))
def sky_bands(c, y0, y1, cols, seed=1, n=6, alpha=90):
    """long thin painted cloud streaks across a dawn sky"""
    r = random.Random(seed)
    for k in range(n):
        y = r.uniform(y0, y1); x = r.uniform(-200, W); w = r.uniform(300, 700); h = r.uniform(10, 26); col = r.choice(cols)
        c.drawPath(smooth([(x, y), (x + w * .3, y - h), (x + w * .8, y - h * .6), (x + w, y), (x + w * .7, y + h * .5), (x + w * .2, y + h * .4)], k=.2), fillp(C(col, alpha)))
def hills(c, y, col, seed=1, hgt=120, step=(200, 380)):
    r = random.Random(seed); pts = [(-80, y + 300), (-80, y)]; x = -80
    while x < W + 80: x += r.uniform(*step); pts.append((x, y - hgt * r.uniform(.3, 1.0)))
    pts += [(W + 120, y), (W + 120, y + 300)]; c.drawPath(smooth(pts, k=.18), fillp(C(col)))
def bush(c, x, y, w, h, col, dark, lite_, seed=1, line=True):
    """a low rounded shrub (azalea / box) clump with leaf texture"""
    return needle_pad(c, x, y, w, h, col, dark, lite_, seed, line)

def needle_cluster(c, x, y, ang, L=300, s=1.0, col="#060a08", rimc="#2e4a3a", seed=1, nodes=5):
    """a real pine twig in silhouette: a woody twig with bunches of long needles fanning out from each node, longest at the tip"""
    r = random.Random(seed); a = math.radians(ang); ux, uy = math.cos(a), math.sin(a)
    c.drawLine(x, y, x + ux * L * s, y + uy * L * s, strokep(C(col), 16 * s))
    for k in range(nodes):
        t = .3 + .7 * k / (nodes - 1); nx_, ny_ = x + ux * L * t * s, y + uy * L * t * s
        for j in range(16):
            b = a + math.radians(r.uniform(-75, 75) * (1.1 - t * .4)); ln = r.uniform(90, 170) * s * (.7 + .5 * t)
            ex, ey = nx_ + math.cos(b) * ln, ny_ + math.sin(b) * ln
            c.drawLine(nx_, ny_, ex, ey, strokep(C(col), 5.5 * s))
            if rimc and j % 3 == 0: c.drawLine(nx_ + (ex - nx_) * .55, ny_ + (ey - ny_) * .55 - 2, ex, ey - 2, strokep(C(rimc), 2.2 * s))
def top_musashi(c, x, y, s=1.0, ang=-110, swords="hip", rimc="#ffd9a0"):
    """Musashi from straight above: indigo shoulders and sleeves, the top of the spiky mane, the red headband ring with its knot and two tails at the back,
    and the two swords (at the hip in their scabbards, or "drawn": the long one forward, the short one back). ang = the way he faces."""
    a = math.radians(ang); fx, fy = math.cos(a), math.sin(a); rx, ry = -fy, fx
    P = lambda f, r_: (x + (fx * f + rx * r_) * s, y + (fy * f + ry * r_) * s)
    sh = smooth([P(-30, -110), P(30, -100), P(46, 0), P(30, 100), P(-30, 110), P(-60, 0)], k=.25)
    c.drawPath(moved(sh, 18 * s, 26 * s), fillp(C("#0a1418", 130)))
    if swords == "hip":
        for (o, L_) in ((0, 170), (20, 120)):
            b0, b1 = P(10, -96 + o), P(-150 + o, -60 - L_ * .1 + o); c.drawLine(*b0, *b1, strokep(INKB, 22 * s)); c.drawLine(*b0, *b1, strokep(C("#1f1a20"), 13 * s))
            h1 = P(60, -110 + o); c.drawLine(*b0, *h1, strokep(INKB, 20 * s)); c.drawLine(*b0, *h1, strokep(C("#2b2630"), 12 * s)); c.drawCircle(*b0, 9 * s, fillp(C(GOLDY)))
    for sd in (-1, 1):                                                   # sleeves (arms) down the sides, seen from above
        sl = smooth([P(10, sd * 90), P(30, sd * 130), P(70, sd * 140), P(80, sd * 110), P(40, sd * 80)], k=.25); box(c, sl, INDIGO, INKB, 7 * s)
    box(c, sh, INDIGO, INKB, 7 * s); c.save(); c.clipPath(sh, doAntiAlias=True); c.drawPath(moved(sh, -20 * s, 22 * s), fillp(C(INDIGO_D))); c.restore()
    hx, hy = P(6, 0); r_ = random.Random(4); pts = []
    for k in range(22):
        t = k / 22 * 2 * math.pi; rr = (56 if k % 2 else 38) * s * r_.uniform(.9, 1.1); pts.append((hx + rr * math.cos(t), hy + rr * math.sin(t)))
    mane = smooth(pts, k=.1); box(c, mane, "#2e2830", INKB, 7 * s)
    c.drawPath(oval(hx + 8 * s, hy - 10 * s, 18 * s, 10 * s), fillp(C("#6a6274")))
    c.drawPath(oval(hx, hy, 36 * s, 36 * s), strokep(INKB, 15 * s)); c.drawPath(oval(hx, hy, 36 * s, 36 * s), strokep(C(RED_BAND), 9 * s))
    kx, ky = P(-30, 0)
    for sd in (-1, 1):
        t1 = P(-74, sd * 22); t0 = P(-48, sd * 8)
        p = smooth([(kx, ky), t0, t1], False); c.drawPath(p, strokep(INKB, 16 * s)); c.drawPath(p, strokep(C(RED_BAND), 9 * s))
    c.drawCircle(kx, ky, 11 * s, fillp(C(RED_BAND))); c.drawCircle(kx, ky, 11 * s, strokep(INKB, 4 * s))
    if rimc: c.drawPath(smooth([P(40, -60), P(48, 0), P(40, 60)], False), strokep(C(rimc), 5 * s))
