"""Butterfly & Cockroach (UNLEARN, Historically look, 1080x1920): the cast, faces, poses, held props, the sneaker and the two insects.
Places and their light are in butterfly_b.py. Built on the Dead Life kit (deadlife.py: modern clothes, round ball hands "B", the cast system of
mithridates.actor) rendered the Dead Life close-up way (deadlife_cu.person: thin warm-brown line, muted colour, soft painted shade, rim light).

THE CAST (actor ids; all go through fig() / M.actor):
    "boy"      ~10, tufty chestnut hair, freckles, red-and-cream striped tee, navy joggers, THE SNEAKERS (white, red stripes, red sole)
    "sister"   ~7, chestnut pigtails with yellow ties, rose dress with a white round collar, navy tights, red shoes
    "mother"   auburn bob, lashes, sage top under a cream apron (teal trim, pocket), dark trousers
    "father"   short dark hair, glasses, stubble, blue-grey shirt with rolled sleeves feel, dark jeans
    "nietzsche" 1880s: hair brushed back, heavy brows, the huge walrus moustache, charcoal frock coat, wing collar, black cravat, waistcoat, watch chain
    "glam"     the good-looking office worker: golden quiff, blush, fitted navy blazer over an open white shirt, pocket square (sparkles from gags)
    "plain"    the plainer office worker: mousy tufty hair, glasses, stubble, oatmeal cardigan over a pale shirt, a lanyard (plain, never mocked)
    "office" n=0..1  onlookers: 0 a woman with a bun and glasses in a plum blouse; 1 a man in a teal shirt and lanyard
  views "front" "34" "side" "back"; face 1 / -1; pitch -25..25 tilts the face up/down (from below / from above); pose, stance, expr, mouth as in mithridates.
    fig(who, x, y, s, light=(lx, ly), rim=(dir, col), **actor kw) -> finished BGRA layer (the Historically rendering)

FACES (EXPR keys added): scream, panic, proud, cheer, cry, bawl, aghast, shocked, confused, guilty, sheepish, forgive, glam_smile, judge, sneer,
    smirk_knew, ponder, stern_n, talk; mouths for spoken lines: TALK = m a e o u  (mouth= one of those through talk_mouth())
POSES (added): clap_a / clap_b (hands apart / together), shoe_up (sneaker raised high), smack (arm down, with stance "crouch"), shoe_look (both hands hold
    the shoe at the chest), hand_mouth, both_mouth, point_down, rub_eye, cry_fists, arms_out_cry, cup (coffee held), spill (cup tipping), shrug_ok,
    point_at, arms_cross, chin (Nietzsche's hand at the moustache), pen (writing), present (an open hand toward someone)
PROPS (held):   sneaker_hold(view), coffee_hold(tip), report_hold()
PROPS (drawn):  sneaker(c, x, y, s, view="side"|"sole"|"top"|"heel", ang, face, persp=0..1, flat=False)
                coffee_cup(c, x, y, s, tip=0..90, spill=0..1), coffee_spill(c, x, y, s, p), report(c, x, y, s, ang, stain=0..1, title="Q3 REPORT")
INSECTS:        cockroach(c, x, y, s, view="side"|"top"|"front", face=1, ang=0, expr="neutral", legs=0..1 (gait), flat=False)
                butterfly(c, x, y, s, view="top"|"side"|"front"|"fly", ang=0, open=0..1, expr="neutral", flat=False)
                insect_layer(fn, *args, light=, rim=, **kw) -> finished BGRA layer
  real body plans: six legs from the thorax, antennae, cockroach pronotum shield, tegmina, cerci; butterfly forewing + hindwing pairs, veins,
  clubbed antennae, curled proboscis; cartoon eyes only. After the smack: flat=True (no gore).
"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
import skia
import doodle as D
import deadlife as DL
import deadlife_cu as K
import musashi as MS
import mithridates as M
import gags
from doodle import C, fillp, strokep, poly, smooth, oval, rect, moved, turned, minus, union, inter, ink_line, shade_of
from mithridates import S, EXPR
from musashi import INKB, hexmix, cel
from deadlife import _X, _rib, _folds, _Hold, layer, put

W, H = 1080, 1920
MS.HAND_STYLE = os.environ.get("HAND_STYLE", "B")          # round ball hands: the user's choice for the Historically team (Dead Life, Mouse Jar)

# ============================================================ colours (one accent each; the sneaker red and the butterfly blue are the film's two signals)
SNEAK_W, SNEAK_R, SNEAK_RD, SOLE = "#d23c32", "#f4f1ea", "#8a2622", "#a8322c"     # THE RED SNEAKER: red upper, white stripes / toe cap / heel tab, dark red outsole in a white rim
SNEAK_U = SNEAK_W
STRIPE_A, STRIPE_B = "#2f8a88", "#f2e6d0"                    # the boy's tee: teal stripes on cream
JOG = "#2e3a5c"
ROSE, ROSE_D = "#a88ac8", "#6e5494"                          # the sister's dress: lilac (name kept)
LILAC = ROSE; BOW = "#f2c43a"
CORAL = "#e0765e"; CHECK_A, CHECK_B = "#6f8fb8", "#d8e0ea"; BOSS_NAVY = "#24304e"
APRON, APRON_T = "#efe6d2", "#2f9a90"
SAGE = "#8aa68a"
DAD_SHIRT = "#7c94b4"
FROCK, WAIST = "#3a3438", "#5a4a44"
NAVY = "#2c3a5e"
OAT = "#b8a888"
ROACH, ROACH_D, ROACH_L, PRONO = "#8a4626", "#5a2a16", "#d99a68", "#d6ac6a"
WING_B, WING_BL, WING_BD, WING_UND = "#2f7fe0", "#8cd0ff", "#1a3f8a", "#7ab4ec"
EYESPOT = "#f0a030"

D.HAIRCOL.setdefault("chestnut", ("#6e4430", "#3e241e")); D.HAIRCOL.setdefault("auburn", ("#a2503a", "#62302a")); D.HAIRCOL.setdefault("dark", ("#3a3238", "#1e181e"))
D.HAIRCOL["gold"] = ("#e8b648", "#a8742a")
D.HAIRCOL["mousy"] = ("#9a8468", "#62523e")
D.HAIRCOL["fritz"] = ("#5a4436", "#2e221c")                   # Nietzsche: dark brown going grey-brown
D.HAIRCOL["walrus"] = ("#806450", "#4e3a2c")
D.HAIRCOL["dadbeard"] = ("#7a5640", "#4c3426")                # the father's beard and ring of hair

# ============================================================ hair: pigtails (hook on doodle.hair_path, chained after Dead Life's)
_HP_PREV = D.hair_path
R0 = D.R
def _tails(yaw, back=False):
    """two bunches tied at the sides, low behind the ears, hanging to the jaw"""
    out = []
    for s_ in (-1, 1):
        a = math.radians(s_ * 96 + (0 if back else yaw * .55))
        x = 120 * math.sin(a) * (1 if not back else -1); y = 30
        t = smooth([(x - s_ * 8, y - 30), (x + s_ * 30, y - 20), (x + s_ * 44, y + 30), (x + s_ * 34, y + 100), (x + s_ * 12, y + 128), (x + s_ * 4, y + 80), (x - s_ * 6, y + 20)], k=.14)
        out.append(t)
    return union(*out)
def _hair_path_bc(style, yaw=0, seed=1, back=False):
    if style.endswith("_m"):                                              # any kit style turned without the face-edge locks (they read as a blot on the cheek)
        base = style[:-2]
        if back: return _HP_PREV(base, yaw, seed, True)
        p, t = D._hair_front(base, yaw, seed); return MS._turn_mane(p, yaw, base), t
    if style == "bald_ring":                                              # the father: bald crown, a short horseshoe of hair round the back and over the ears
        if back: return minus(inter(oval(0, 0, 116, 110), rect(-140, -10, 140, 90)), oval(0, -34, 104, 92)), []
        p = union(*[smooth([(s_ * 88, -40), (s_ * 116, -24), (s_ * 122, 18), (s_ * 112, 56), (s_ * 96, 44), (s_ * 100, 0), (s_ * 92, -26)], k=.18) for s_ in (-1, 1)])
        if abs(yaw) >= 18:
            sd = 1 if yaw > 0 else -1
            ring = minus(inter(oval(0, 0, 116, 110), rect(-140, -10, 140, 90)), oval(0, -34, 104, 92))
            p = union(minus(p, rect(30, -200, 240, 240) if sd > 0 else rect(-240, -200, -30, 240)), inter(ring, rect(-240, -200, -R0 * .62, 70) if sd > 0 else rect(R0 * .62, -200, 240, 70)))
        return p, []
    if style == "cowlick":                                                # the boy: untidy short hair with one lock standing up off the crown (it makes the "horn" in the wall shadow)
        cap, extra = _hair_path_bc("tuft_m", yaw, seed, back)
        sx = (-yaw * .5) if not back else 0
        lock = smooth([(sx - 26, -92), (sx - 30, -128), (sx - 10, -168), (sx + 26, -190), (sx + 44, -176), (sx + 22, -168), (sx + 8, -146), (sx + 14, -112), (sx + 20, -96)], k=.16)
        return union(cap, lock), extra
    if style == "pigtails":
        cap, extra = _hair_path_bc("short_m", yaw, seed, back)
        return union(cap, _tails(yaw, back)), extra
    if style == "swept":                                                  # Nietzsche: brushed straight back off a high brow, full at the sides
        if back: return inter(oval(0, -4, 116, 112), rect(-140, -200, 140, 70)), []
        sx = -yaw * .3
        p = smooth([(-108, 30), (-112, -40), (-90, -96), (-40, -126), (20, -128), (76, -104), (110, -50), (110, 30), (98, 34), (94, -20), (70, -62), (30 + sx, -80), (-20 + sx, -84), (-70, -66), (-94, -20), (-98, 34)], k=.1)
        return (MS._turn_mane(p, yaw, "short") if abs(yaw) >= 18 else p), []
    return _HP_PREV(style, yaw, seed, back)
D.hair_path = _hair_path_bc
D.HAIR_LOW.setdefault("cowlick", 60); D.HAIR_LOW.setdefault("bald_ring", 66); D.HAIR_LOW.setdefault("pigtails", 46); D.HAIR_LOW.setdefault("swept", 60)
for _st in ("tuft", "short", "bun"): D.HAIR_LOW.setdefault(_st + "_m", D.HAIR_LOW.get(_st, 60))

# ============================================================ face marks (hook on doodle.draw_face, chained after gags'): walrus moustache, lashes, freckles
_FACE_PREV = D.draw_face
def _face_bc(c, yaw, pitch, eyes, brows, mouth, sweat=False, blush=False, tear=False, stubble=False, marks=(), brow_w=1.0):
    _FACE_PREV(c, yaw, pitch, eyes, brows, mouth, sweat, blush, tear, stubble, marks, brow_w)
    R = D.R; FACEW = getattr(D, "FACE", 5.0)
    if "lashes" in marks:
        for s_ in (-1, 1):
            x, y, k, vis = D.on_head(s_ * 30, 6, yaw, pitch)
            if vis and k > .35:
                xo = x + s_ * 11 * k
                ink_line(c, [(xo, y - 8), (xo + s_ * 9 * k, y - 15)], FACEW + .6); ink_line(c, [(xo + s_ * 2 * k, y - 1), (xo + s_ * 12 * k, y - 4)], FACEW + .6)
    if "freckles" in marks:
        for s_ in (-1, 1):
            for j, (ax, ay) in enumerate(((36, 26), (46, 22), (41, 32))):
                x, y, k, vis = D.on_head(s_ * ax, ay, yaw, pitch)
                if vis: c.drawCircle(x, y, 2.6 * max(k, .5), fillp(C("#c88a6a")))
    if "round_beard" in marks:                                            # the father: a short round beard along the jaw and chin, the mouth left clear
        mx, my, mk, mv = D.on_head(0, 24, yaw, pitch)
        bl, bd = [C(h) for h in D.HAIRCOL["dadbeard"]]                  # a warm brown, never near-black: a dark beard round an open mouth reads as one huge mouth
        def qb(x, y):
            a = math.asin(max(-1, min(1, x / R))) + math.radians(yaw)
            return R * math.sin(max(-1.5, min(1.5, a))) * math.cos(math.radians(14 + pitch)), my + y
        def fr(x): return math.cos(math.asin(max(-1, min(1, x / R))) + math.radians(yaw)) > -.05
        xs = [-96, -92, -80, -60, -34, 0, 34, 60, 80, 92, 96]
        outer = [(x, y) for x, y in zip(xs, [-40, -6, 24, 46, 60, 66, 60, 46, 24, -6, -40])]
        inner = [(x, y) for x, y in zip(reversed(xs), [-40, -14, 6, 16, 22, 28, 22, 16, 6, -14, -40])]
        pts = [qb(x, y) for x, y in outer if fr(x)] + [qb(x, y) for x, y in inner if fr(x)]
        if len(pts) >= 6:
            bp = smooth(pts, k=.14); c.drawPath(bp, fillp(bl)); dx, dy = D.sh_off(10); c.drawPath(minus(bp, moved(bp, dx, dy)), fillp(bd, .8))
            for x0 in (-60, -30, 0, 30, 60):
                if fr(x0): ink_line(c, [qb(x0 * .9, 34), qb(x0, 56)], 2.4, bd)
            c.drawPath(bp, strokep(D.INK, getattr(D, "INN", 5.0)))
    if "walrus" in marks:                                                 # Nietzsche's moustache: two heavy drooping lobes parted at the middle, over the mouth, past the mouth corners
        mx, my, mk, mv = D.on_head(0, 24, yaw, pitch)
        ml, md = [C(h) for h in D.HAIRCOL["walrus"]]
        def q(x, y):
            a = math.asin(max(-1, min(1, x / R))) + math.radians(yaw)
            return R * math.sin(max(-1.45, min(1.45, a))) * math.cos(math.radians(24 + pitch)), my + y
        def front(x): return math.cos(math.asin(max(-1, min(1, x / R))) + math.radians(yaw)) > .02
        for s_ in (-1, 1):
            pts = [(s_ * 3, -14), (s_ * 22, -20), (s_ * 44, -16), (s_ * 62, -2), (s_ * 72, 22), (s_ * 74, 50), (s_ * 64, 40), (s_ * 56, 52), (s_ * 46, 38), (s_ * 34, 46), (s_ * 24, 32), (s_ * 12, 38), (s_ * 2, 26)]
            vis = [q(x, y) for x, y in pts if front(x)]
            if len(vis) < 6: continue
            m = smooth(vis, k=.12)
            c.drawPath(m, fillp(ml)); dx, dy = D.sh_off(8); c.drawPath(minus(m, moved(m, dx, dy)), fillp(md, .8))
            for x0 in (14, 30, 46, 60):
                if front(s_ * x0): ink_line(c, [q(s_ * (x0 - 6), -8), q(s_ * x0, 16), q(s_ * (x0 + 3), 32)], 2.4, md)
            c.drawPath(m, strokep(D.INK, getattr(D, "INN", 5.0)))
_face_bc._orig = getattr(_FACE_PREV, "_orig", _FACE_PREV)
D.draw_face = _face_bc

# ============================================================ head extras (hook on doodle.draw_head): spectacles, hair bows, the pencil in the bun
SPECS = {"round_specs": ("round", "#2a2022", 7.0, ("#ffffff", 60)),      # Nietzsche: thick round dark spectacles
         "red_specs": ("cat", "#c8302e", 6.0, ("#ffffff", 60)),           # the boss: red frames
         "pink_specs": ("round", "#d86a8a", 6.0, ("#f49ab8", 120))}       # the mother's rose-tinted glasses (shots 47-50)
_HEAD_PREV = D.draw_head
def _tie_points(yaw, back):
    out = []
    for s_ in (-1, 1):
        a = math.radians(s_ * 96 + (0 if back else yaw * .55)); x = 120 * math.sin(a) * (1 if not back else -1)
        out.append((x + s_ * 10 * (1 if not back else -1), 6, s_))
    return out
def _bow(c, x, y, r, col):
    dk = C(hexmix(col, "#6a3a00", .35))
    for s_ in (-1, 1):
        lp = smooth([(x, y), (x + s_ * r * 1.3, y - r * .9), (x + s_ * r * 1.5, y + r * .7)], k=.2); c.drawPath(lp, fillp(C(col))); c.drawPath(minus(lp, moved(lp, -s_ * r * .3, -r * .3)), fillp(dk, 2)); c.drawPath(lp, strokep(INKB, 4))
        tl = poly([(x, y), (x + s_ * r * .6, y + r * 1.5), (x + s_ * r * .2, y + r * 1.4)]); c.drawPath(tl, fillp(C(col))); c.drawPath(tl, strokep(INKB, 3.5))
    c.drawCircle(x, y, r * .42, fillp(C(col))); c.drawCircle(x, y, r * .42, strokep(INKB, 3.5))
def _pencil(c, x, y, ang, L=150, gap=40):
    """a yellow pencil pushed through the bun: two ends showing, the middle hidden in the knot"""
    c.save(); c.translate(x, y); c.rotate(ang)
    body = rect(-L / 2, -7, L / 2, 7, 2)
    c.save(); cut = rect(-gap, -20, gap, 20); c.clipPath(minus(rect(-L, -30, L, 30), cut), doAntiAlias=True)
    c.drawPath(body, fillp(C("#f2c23a"))); c.drawLine(-L / 2, -2, L / 2, -2, strokep(C("#d89a20"), 3))
    tip = poly([(L / 2, -7), (L / 2 + 22, 0), (L / 2, 7)]); c.drawPath(tip, fillp(C("#f0d8b0"))); c.drawPath(poly([(L / 2 + 14, -2.5), (L / 2 + 22, 0), (L / 2 + 14, 2.5)]), fillp(C("#3a3036")))
    er = rect(-L / 2 - 16, -7, -L / 2 + 4, 7, 3); c.drawPath(er, fillp(C("#e88a9a"))); c.drawPath(rect(-L / 2 + 2, -8, -L / 2 + 10, 8), fillp(C("#b8b0a8")))
    c.drawPath(union(body, tip, er), strokep(INKB, 3.5)); c.restore(); c.restore()
def _specs(c, kind, yaw, pitch, back):
    shape, col, w, lens = SPECS[kind]
    if back:                                                              # from behind: only the arms over the ears show
        for s_ in (-1, 1): ink_line(c, [(s_ * 104, 4), (s_ * 92, 0), (s_ * 80, 2)], w * .8, C(col))
        return
    pts = []
    for s_ in (-1, 1):
        x, y, k, vis = D.on_head(s_ * 29, 6, yaw, pitch)
        if not vis: pts.append(None); continue
        rx, ry = 25 * max(k, .32), 23 * math.cos(math.radians(pitch)) ** .5
        p = oval(x, y, rx, ry) if shape == "round" else smooth([(x - rx, y - ry * .6), (x - rx * .2, y - ry * .9), (x + rx * 1.1, y - ry * 1.1), (x + rx, y + ry * .4), (x + rx * .2, y + ry * .9), (x - rx * .9, y + ry * .6)], k=.18) if s_ > 0 else             smooth([(x + rx, y - ry * .6), (x + rx * .2, y - ry * .9), (x - rx * 1.1, y - ry * 1.1), (x - rx, y + ry * .4), (x - rx * .2, y + ry * .9), (x + rx * .9, y + ry * .6)], k=.18)
        c.drawPath(p, fillp(C(*lens))); c.drawPath(smooth([(x - rx * .5, y - ry * .5), (x - rx * .1, y - ry * .7)], False), strokep(C("#ffffff", 200), 3))
        c.drawPath(p, strokep(INKB, w + 3)); c.drawPath(p, strokep(C(col), w - 1))
        pts.append((x, y, rx, s_))
        ex, ey, ek, ev = D.on_head(s_ * 84, 4, yaw, pitch)                 # the arm back to the ear, when that side of the head faces us
        if ev and k < .8: ink_line(c, [(x + s_ * rx, y - 4), (ex, ey - 2)], w, C(col))
    if pts[0] and pts[1]:
        a, b = pts
        br = smooth([(a[0] + a[2], a[1] - 4), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 10), (b[0] - b[2], b[1] - 4)], False); c.drawPath(br, strokep(INKB, w + 2)); c.drawPath(br, strokep(C(col), w - 2))
def _head_bc(c, yaw=0, pitch=0, **kw):
    _HEAD_PREV(c, yaw=yaw, pitch=pitch, **kw)
    marks = kw.get("marks") or (); back = kw.get("back", False); hair = kw.get("hair")
    if "pencil" in marks and hair and hair.startswith("bun"):
        bx, by = (0, -104) if back else (-yaw * 1.5, -116 + abs(yaw) * .35)
        _pencil(c, bx, by, -28 if not back else 28)
    if "bows" in marks:
        for (x, y, s_) in _tie_points(yaw, back):
            if back or abs(yaw) < 40 or (s_ > 0) == (yaw < 0): _bow(c, x, y, 24, BOW)
    for k in SPECS:
        if k in marks: _specs(c, k, yaw, pitch, back)
_head_bc._orig = _HEAD_PREV
D.draw_head = _head_bc

# ============================================================ clothes (clothing functions: drawn inside the body, body units)
def striped_tee(col=STRIPE_B, stripe=STRIPE_A, every=54):
    """a crew-neck tee with broad stripes that curve round the body (the roundness cue, 59)"""
    def f(c, i):
        L, back = i["L"], i["back"]; X = _X(i); c.drawPaint(fillp(C(col)))
        for y in range(96, int(L) + 40, every):
            c.drawPath(smooth([(-400, y - 4), (X(y, -60), y + 6), (X(y), y + 12), (X(y, 60), y + 6), (400, y - 4)], False), strokep(C(stripe), every * .46, cap="butt"))
        if not back:
            nk = smooth([(X(58, -48), 58), (X(100, 0), 100), (X(58, 48), 58)], False)
            c.drawPath(nk, strokep(INKB, 18)); c.drawPath(nk, strokep(C(hexmix(stripe, "#000000", .1)), 10))
        _folds(c, i, col, .7, hem=False)
        _rib(c, i, hexmix(stripe, "#3a1a10", .2), L - 26, L)
        cel(c, i, 58)
    return f
def apron(top=SAGE, col=APRON, trim=APRON_T):
    """a top under a bib apron: neck strap, trim band, a front pocket, the waist tie (a bow at the back)"""
    def f(c, i):
        L, back = i["L"], i["back"]; X = _X(i); c.drawPaint(fillp(C(top)))
        if back:
            c.drawPath(rect(-400, 300, 400, 322), fillp(C(col))); c.drawPath(rect(-400, 300, 400, 322), strokep(INKB, 4))
            for s_ in (-1, 1):
                lp = smooth([(X(311), 311), (X(290, s_ * 50), 280), (X(312, s_ * 60), 300), (X(311), 316)]); c.drawPath(lp, fillp(C(col))); c.drawPath(lp, strokep(INKB, 4))
                ink_line(c, [(X(318), 318), (X(400, s_ * 24), 400)], 14, INKB); ink_line(c, [(X(318), 318), (X(400, s_ * 24), 400)], 8, C(col))
            cel(c, i, 55); return
        bib = smooth([(X(120, -58), 120), (X(120, 58), 120), (X(300, 70), 300), (X(L, 110), L + 30), (X(L, -110), L + 30), (X(300, -70), 300)], k=.05)
        c.drawPath(bib, fillp(C(col)))
        c.save(); c.clipPath(bib, doAntiAlias=True)
        c.drawPath(skia.Path(bib), strokep(C(trim), 26)); c.restore(); c.drawPath(bib, strokep(INKB, 5))
        for s_ in (-1, 1): ink_line(c, [(X(122, s_ * 54), 122), (X(60, s_ * 44), 58)], 13, INKB), ink_line(c, [(X(122, s_ * 54), 122), (X(60, s_ * 44), 58)], 7, C(col))
        pk = rect(X(350) - 60, 340, X(350) + 60, 410, 10); c.drawPath(pk, fillp(C(hexmix(col, "#806040", .08)))); c.drawPath(pk, strokep(INKB, 4)); ink_line(c, [(X(350) - 50, 352), (X(350) + 50, 352)], 5, C(trim))
        c.drawPath(rect(-400, 296, 400, 312), fillp(C(hexmix(col, "#806040", .12))))
        nk = smooth([(X(58, -46), 58), (X(92, 0), 92), (X(58, 46), 58)], False); c.drawPath(nk, strokep(INKB, 6))
        _folds(c, i, col, .6, hem=False)
        cel(c, i, 55)
    return f
def girl_dress(col=ROSE, collar="#f6f2ea", trim="#f6d26a"):
    """a child's dress: round white collar, a gathered waist band with a bow, a flared skirt with a hem band"""
    def f(c, i):
        L, back = i["L"], i["back"]; X = _X(i); c.drawPaint(fillp(C(col)))
        c.drawPath(rect(-400, 228, 400, 250), fillp(shade_of(col, .8)))
        for k in range(-8, 9): ink_line(c, [(X(258, k * 22), 258), (X(L - 30, k * 30), L - 30)], 4, shade_of(col, .7))
        c.drawPath(rect(-400, L - 26, 400, L + 20), fillp(C(trim))); c.drawPath(smooth([(-400, L - 26), (X(L - 26), L - 22), (400, L - 26)], False), strokep(INKB, 4))
        if not back:
            for s_ in (-1, 1):
                cp = smooth([(X(58, s_ * 4), 60), (X(58, s_ * 60), 54), (X(96, s_ * 66), 92), (X(112, s_ * 30), 110), (X(96, s_ * 4), 96)], k=.1)
                c.drawPath(cp, fillp(C(collar))); c.drawPath(cp, strokep(INKB, 4))
            bw = smooth([(X(238), 238), (X(214, -30), 218), (X(262, -32), 260)]); bw2 = smooth([(X(238), 238), (X(214, 30), 218), (X(262, 32), 260)])
            for p in (bw, bw2): c.drawPath(p, fillp(C(trim))); c.drawPath(p, strokep(INKB, 4))
            c.drawCircle(X(238), 238, 9, fillp(C(trim))); c.drawCircle(X(238), 238, 9, strokep(INKB, 4))
        cel(c, i, 52)
    return f
def dad_shirt(col=DAD_SHIRT):
    return DL.shirt(col, tie_col=None, lanyard=None, badge=False, pocket=True)
def checked_shirt(col=CHECK_A, check=CHECK_B, every=46):
    """the father's checked shirt: a soft two-colour check that follows the body's curve, collar points, a placket with buttons, a breast pocket"""
    def f(c, i):
        L, back = i["L"], i["back"]; X = _X(i); c.drawPaint(fillp(C(col)))
        ck = C(check, 120); dk = C(hexmix(col, "#1a2440", .3), 110)
        for y in range(60, int(L) + 40, every):
            c.drawPath(smooth([(-400, y - 4), (X(y, -60), y + 6), (X(y), y + 10), (X(y, 60), y + 6), (400, y - 4)], False), strokep(ck, every * .3, cap="butt"))
        for k in range(-8, 9):
            c.drawPath(smooth([(X(40, k * every), 40), (X(L * .5, k * every * 1.04), L * .5), (X(L, k * every), L)], False), strokep(ck, every * .3, cap="butt"))
            c.drawPath(smooth([(X(40, k * every + every / 2), 40), (X(L, k * every + every / 2), L)], False), strokep(dk, 3))
        if not back:
            ink_line(c, [(X(96), 96), (X(L), L)], 5, INKB)
            for y in (150, 214, 278): c.drawCircle(X(y, 8), y, 6, fillp(C("#f2f0ea"))); c.drawCircle(X(y, 8), y, 6, strokep(INKB, 2.5))
            for s_ in (-1, 1):
                cp = poly([(X(56, s_ * 6), 62), (X(52, s_ * 50), 50), (X(102, s_ * 34), 104)]); c.drawPath(cp, fillp(C(col))); c.drawPath(cp, strokep(INKB, 4.5))
            pk = rect(X(170, 50) - 34, 150, X(170, 50) + 30, 206, 6); c.drawPath(pk, strokep(INKB, 4))
            _folds(c, i, col, .7, hem=False)
        cel(c, i, 58)
    return f
def frock(coat=FROCK, waist=WAIST, collar="#f2ede0", cravat="#18141a", chain="#d8b04a"):
    """an 1880s frock coat: wing collar and a black cravat, a buttoned waistcoat with a watch chain, wide lapels, the coat falling past the hips"""
    def f(c, i):
        L, back = i["L"], i["back"]; X = _X(i); c.drawPaint(fillp(C(coat)))
        if back:
            ink_line(c, [(X(200), 200), (X(L), L + 10)], 5, INKB); c.drawPath(smooth([(-70, 60), (0, 74), (70, 60)], False), strokep(C(collar), 14)); cel(c, i, 64); return
        v = poly([(X(56, -46), 56), (X(56, 46), 56), (X(300, 40), 300), (X(300, -40), 300)]); c.drawPath(v, fillp(C(waist)))
        for y in (150, 196, 242, 288): c.drawCircle(X(y, 2), y, 6, fillp(C("#2a2224"))); c.drawCircle(X(y, 2), y, 6, strokep(INKB, 2.5))
        ch = smooth([(X(210, -30), 210), (X(236, -12), 238), (X(232, 18), 232)], False); c.drawPath(ch, strokep(C(chain), 4))
        sh = poly([(X(56, -34), 56), (X(56, 34), 56), (X(120, 0), 124)]); c.drawPath(sh, fillp(C(collar)))
        cv = smooth([(X(70, -24), 74), (X(70, 24), 74), (X(98, 16), 100), (X(118, 0), 116), (X(98, -16), 100)], k=.1); c.drawPath(cv, fillp(C(cravat)))
        for s_ in (-1, 1):
            wc = poly([(X(54, s_ * 4), 58), (X(52, s_ * 40), 50), (X(78, s_ * 34), 80)]); c.drawPath(wc, fillp(C(collar))); c.drawPath(wc, strokep(INKB, 3.5))
            lp = poly([(X(56, s_ * 46), 56), (X(62, s_ * 104), 66), (X(140, s_ * 92), 140), (X(166, s_ * 64), 164), (X(310, s_ * 42), 310)])
            c.drawPath(lp, fillp(C(hexmix(coat, "#ffffff", .1)))); c.drawPath(lp, strokep(INKB, 5))
        _folds(c, i, coat, .9)
        cel(c, i, 64)
    return f
def blazer(col=NAVY, shirt="#f6f6f2", square="#e8c25a"):
    """a fitted blazer over an open-collar white shirt (no tie), slim lapels, one button, a gold pocket square"""
    def f(c, i):
        L, back = i["L"], i["back"]; X = _X(i); c.drawPaint(fillp(C(col)))
        if back:
            ink_line(c, [(X(260), 260), (X(L), L + 10)], 5, INKB); c.drawPath(smooth([(-80, 64), (0, 80), (80, 64)], False), strokep(C(shirt), 14)); cel(c, i, 58); return
        v = poly([(X(56, -40), 56), (X(56, 40), 56), (X(250, 0), 250)]); c.drawPath(v, fillp(C(shirt)))
        for s_ in (-1, 1):
            cp = poly([(X(54, s_ * 6), 62), (X(52, s_ * 46), 52), (X(104, s_ * 34), 110)]); c.drawPath(cp, fillp(C(shirt))); c.drawPath(cp, strokep(INKB, 4))
            lp = poly([(X(56, s_ * 40), 56), (X(64, s_ * 90), 70), (X(118, s_ * 80), 118), (X(140, s_ * 60), 138), (X(250, s_ * 4), 252)])
            c.drawPath(lp, fillp(C(hexmix(col, "#ffffff", .12)))); c.drawPath(lp, strokep(INKB, 5))
        c.drawCircle(X(296, 6), 296, 8, fillp(C("#c8ccd8"))); c.drawCircle(X(296, 6), 296, 8, strokep(INKB, 3))
        if square: sq = poly([(X(170, 52), 172), (X(170, 92), 166), (X(152, 86), 148), (X(156, 64), 156)]); c.drawPath(sq, fillp(C(square))); c.drawPath(sq, strokep(INKB, 3))
        _folds(c, i, col, .7, hem=False)
        cel(c, i, 58)
    return f
def rumpled(col=OAT, top="#cfd8de", lanyard="#5a7a9a"):
    """an oatmeal cardigan over a pale shirt, a collar point sticking up, one button done up wrong, a lanyard"""
    base = DL.cardigan(col, top)
    def f(c, i):
        base(c, i)
        if i["back"]: return
        X = _X(i)
        cp = poly([(X(56, 8), 60), (X(46, 40), 40), (X(92, 30), 86)]); c.drawPath(cp, fillp(C(top))); c.drawPath(cp, strokep(INKB, 4))
        for s_ in (-1, 1): ink_line(c, [(X(64, s_ * 40), 64), (X(196, s_ * 16), 196), (X(244, s_ * 4), 244)], 7, C(lanyard))
        bd = rect(X(258) - 28, 244, X(258) + 28, 314, 5); c.drawPath(bd, fillp(C("#ffffff"))); c.drawPath(bd, strokep(INKB, 4))
        c.drawCircle(X(270), 268, 10, fillp(C("#9aa0b0"))); c.drawRect(skia.Rect.MakeLTRB(X(290) - 18, 290, X(290) + 18, 296), fillp(C("#9aa0b0")))
    return f
def blouse(col="#7a4a6a"):
    def f(c, i):
        X = _X(i); c.drawPaint(fillp(C(col)))
        if not i["back"]:
            c.drawPath(poly([(X(56, -30), 56), (X(56, 30), 56), (X(130, 0), 130)]), fillp(C(hexmix(col, "#ffffff", .7))))
            for s_ in (-1, 1): cp = poly([(X(56, s_ * 30), 56), (X(54, s_ * 70), 60), (X(130, s_ * 4), 132)]); c.drawPath(cp, fillp(C(hexmix(col, "#ffffff", .15)))); c.drawPath(cp, strokep(INKB, 4))
            _folds(c, i, col, .7, hem=False)
        cel(c, i, 56)
    return f

# ============================================================ the cast
TOWEL = dict(color="#efe4cc", trim="#c84a3a", lining="#ddd0b2", length=330, spread=10)       # the tea-towel cape (shots 4, 6, 26): cream with a red stripe
def _boy(view, d, cape=False):
    return S(dict(hair="cowlick", hair_col="chestnut", seed=4, brow_w=1.3, marks=("freckles",)),
             dict(build="slim", robe=False, length=400, foot=528, cloth=STRIPE_B, legs=JOG, shoe="shoe", shoes=SNEAK_W, clothing=[striped_tee()]),
             dict(w=52, reach=1.0, hand_scale=.9, cuff=STRIPE_A), (dict(TOWEL, spread=70, length=380) if cape == 2 else dict(TOWEL)) if cape else None, scale=.8)       # cape=2: the big flap
def _sister(view, d):
    return S(dict(hair="pigtails", hair_col="chestnut", seed=6, brow_w=1.2, marks=("lashes", "bows")),
             dict(build="slim", robe=False, skirt=True, length=372, foot=500, cloth=LILAC, legs="#f2ecf4", shoe="shoe", shoes="#c8323c", clothing=[girl_dress()]),
             dict(w=48, reach=1.0, hand_scale=.88, cuff=LILAC), scale=.68)
def _mother(view, d, apron_on=False, pink=False):
    cl = [DL.cardigan(CORAL, "#f4ead6")] + ([apron(CORAL)] if apron_on else [])
    return S(dict(hair="bun_m", hair_col="auburn", seed=4, marks=("lashes", "pencil") + (("pink_specs",) if pink else ())),
             dict(build="mid", robe=False, cloth=CORAL, legs="#3a3440", shoe="shoe", shoes="#5a4038", clothing=cl),
             dict(w=56, reach=1.0, hand_scale=.9, cuff=CORAL), scale=.97)
def _father(view, d):
    return S(dict(hair="bald_ring", hair_col="dadbeard", seed=5, brow_w=1.4, marks=("round_beard",)),
             dict(build="stout", robe=False, cloth=CHECK_A, legs="#34405a", shoe="shoe", shoes="#3a2e2a", clothing=[checked_shirt()]),
             dict(w=62, reach=1.0, hand_scale=.92, cuff=CHECK_A), scale=1.04)
def _nietzsche(view, d):
    return S(dict(hair="swept", hair_col="fritz", seed=7, brow_w=1.9, marks=("walrus", "wrinkles_soft", "round_specs")),
             dict(build="mid", robe=False, length=480, cloth=FROCK, legs="#2a2428", shoe="shoe", shoes="#1e1a1c", clothing=[frock()]),
             dict(w=58, reach=1.0, hand_scale=.9, cuff="#f2ede0"), scale=1.0)
def _glam(view, d):
    return S(dict(hair="quiff", hair_col="gold", seed=3, brow_w=1.25, blush=True),
             dict(build="slim", robe=False, cloth=NAVY, legs="#262c44", shoe="shoe", shoes="#3a2a22", clothing=[blazer()]),
             dict(w=54, reach=1.0, hand_scale=.9, cuff="#f6f6f2"), scale=1.03)
def _plain(view, d):
    return S(dict(hair="tuft_m", hair_col="mousy", seed=9, glasses=True, stubble=True),
             dict(build="stout", robe=False, cloth=OAT, legs="#5a5248", shoe="shoe", shoes="#4a3e36", clothing=[rumpled()]),
             dict(w=62, reach=1.0, hand_scale=.92), scale=.98)
def _office(n=0):
    def spec(view, d):
        if n % 2 == 0: return S(dict(hair="bun_m", hair_col="dark", seed=2, glasses=True, marks=("lashes",)), dict(build="mid", robe=False, cloth="#7a4a6a", legs="#2e2a34", shoe="shoe", shoes="#2a2028", clothing=[blouse()]), dict(w=56, reach=1.0, hand_scale=.9), scale=.96)
        return S(dict(hair="short_m", hair_col="black", seed=8), dict(build="mid", robe=False, cloth="#3a8a86", legs="#34343e", shoe="shoe", shoes="#2a2630", clothing=[DL.shirt("#3a8a86", lanyard="#e8b040")]), dict(w=58, reach=1.0, hand_scale=.9), scale=1.0)
    return spec
def _boss(view, d):
    return S(dict(hair="bob", hair_col="grey", seed=5, brow_w=1.3, marks=("lashes", "red_specs")),
             dict(build="mid", robe=False, cloth=BOSS_NAVY, legs="#1e2438", shoe="shoe", shoes="#1a1a22", clothing=[blazer(BOSS_NAVY, "#ece8f0", None)]),
             dict(w=56, reach=1.0, hand_scale=.9, cuff="#ece8f0"), scale=1.0)
CAST = {"boss": _boss, "boy": _boy, "sister": _sister, "mother": _mother, "father": _father, "nietzsche": _nietzsche, "glam": _glam, "plain": _plain,
        "office": lambda view, d, n=0: _office(n)(view, d)}
M.CAST.update(CAST)

# ============================================================ faces
EXPR.update({
    "scream": dict(eyes="terror", brows="sad", mouth="scream", sweat=True),       # at the cockroach: ringed white eyes, tall scream
    "panic": dict(eyes="terror", brows="sad", mouth="scream", sweat=True),
    "proud": dict(eyes="happy", brows="up", mouth="grin", blush=True),            # the boy after the cockroach
    "cheer": dict(eyes="happy", brows="up", mouth="open"),                         # the family clapping ("Well done, good boy!")
    "cry": dict(eyes="closed", brows="sad", mouth="frown", tear=True),             # the sister, quiet
    "bawl": dict(eyes="closed", brows="sad", mouth="scream", tear=True),           # the sister, loud: tall scream mouth (never "shout": shut eyes + shout reads as laughing)
    "aghast": dict(eyes="wide", brows="sad", mouth="o"),                           # the mother: "How could you be so cruel?"
    "shocked": dict(eyes="wide", brows="up", mouth="o"),
    "confused": dict(eyes=("dot", "half"), brows=("up", "sad"), mouth="wavy"),     # the boy looking at his shoe
    "guilty": dict(eyes="down", brows="sad", mouth="wavy", sweat=True),
    "sheepish": dict(eyes="left", brows="sad", mouth="wavy"),
    "forgive": dict(eyes="happy", brows="up", mouth="smile"),                      # "Everyone deserves a second chance"
    "glam_smile": dict(eyes=("half", "dot"), brows=("flat", "up"), mouth="grin"),
    "judge": dict(eyes="half", brows=("angry", "flat"), mouth="frown"),
    "sneer": dict(eyes=("half", "dot"), brows=("flat", "angry"), mouth="smirk"),
    "smirk_knew": dict(eyes="half", brows=("angry", "up"), mouth="smirk"),         # "I knew it."
    "ponder": dict(eyes="half", brows=("angry", "flat"), mouth="flat"),            # Nietzsche thinking
    "stern_n": dict(eyes="dot", brows="angry", mouth="flat"),
    "talk": dict(eyes="dot", brows="up", mouth="open"),
    "neutral_kid": dict(eyes="dot", brows="up", mouth="smile"),
    "hurt": dict(eyes="wide", brows=("angry", "sad"), mouth="scream"),             # the mother scolding (shot 23): hurt and angry, never amused
    "worried": dict(eyes="dot", brows="sad", mouth="wavy"),                       # the mother the frame before the gasp (mo_34_before)
})
TALK = {"m": "flat", "a": "open", "e": "grin", "o": "o", "u": "o"}               # talk shapes for spoken lines: hold vowels, snap consonants, rest on "m"
def talk_mouth(shape): return TALK.get(shape, "flat")

# ============================================================ poses (each arm: elbow, wrist, hand from its shoulder, figure facing right; o = belly)
def _poses_bc(o):
    hb = ((-o, 84), (-o - 6, 158), "fist"); ha = ((o, 86), (o + 2, 164), "open")
    return {
        "clap_a": dict(a=((o + 24, 58), (o + 37, -9), "open"), b=((-o + 40, 64), (o + 52, 18), "open"), head_rot=-4),       # hands apart, about to clap
        "clap_b": dict(a=((o + 22, 60), (o + 5, 23), "flat"), b=((-o + 44, 64), (o + 78, 12), "flat"), head_rot=-6),        # hands together
        "shoe_up": dict(a=((70, -48), (64, -166), "grip"), b=((-o + 6, 64), (-o + 40, 120), "open"), rot=-4, head_rot=-6),  # the sneaker raised high, about to smack
        "shoe_up_level": dict(a=((70, -48), (64, -166), "grip"), b=((-o + 6, 64), (-o + 40, 120), "open")),      # shoe_up with no body or head turn (the head can be laid over the arm in profile)
        "smack": dict(a=((o + 40, 70), (o + 130, 170), "grip"), b=((-o + 10, 70), (-o + 30, 140), "open"), rot=8, head_rot=10),  # with stance crouch: the arm down, sole on the floor
        "shoe_look": dict(a=((o + 14, 64), (o + 64, 36), "grip"), b=((-o + 30, 64), (o + 40, 52), "cup"), head_rot=10),     # holds the shoe at the chest and looks at it
        "hand_mouth": dict(a=((60, 40), (18, -40), "open"), b=((-o + 10, 70), (-o + 40, 130), "open"), head_rot=-4),       # the mother's gasp
        "both_mouth": dict(a=((66, 40), (46, -38), "open"), b=((-56, 44), (22, -40), "open"), head_rot=-2),
        "point_down": dict(a=((70, 60), (110, 150), "point"), b=((-o + 10, 70), (-o + 40, 130), "open"), rot=4, head_rot=8),
        "point_at": dict(a=((80, 14), (166, -6), "point"), b=hb, rot=3),
        "rub_eye": dict(a=((60, 30), (26, -48), "fist"), b=((-o + 4, 80), (-o + 26, 150), "fist"), head_rot=8),            # the sister crying, one fist in the eye
        "cry_fists": dict(a=((56, 26), (24, -44), "fist"), b=((-52, 30), (-18, -40), "fist"), head_rot=6),                  # both fists at the eyes
        "arms_out_cry": dict(a=((o + 30, 70), (o + 80, 140), "open"), b=((-o - 30, 70), (-o - 80, 140), "open"), head_rot=-10),   # standing wailing, arms stiff down and out
        "cup": dict(a=((o + 6, 70), (o + 56, 30), "grip"), b=hb, head_rot=4),                                                 # coffee cup held at the chest
        "spill": dict(a=((o + 30, 40), (o + 70, 30), "grip"), b=((-o + 20, 50), (-o + 70, -10), "open"), rot=-6, head_rot=-8),   # the trip: the cup tips forward
        "shrug_ok": dict(a=((o + 20, 64), (o + 74, 40), "open"), b=((-o - 20, 64), (-o - 62, 44), "open"), head_rot=8),     # "no problem!"
        "arms_cross": dict(a=((o + 8, 84), (-6, 96), "fist"), b=((-o - 6, 82), (12, 104), "fist"), head_rot=-4),
        "chin": dict(a=((o + 10, 70), (30, -24), "fist"), b=((-o, 84), (-o + 40, 120), "fist"), head_rot=6),                 # Nietzsche: fist at the chin under the moustache
        "pen": dict(a=((o + 10, 70), (o + 70, 96), "pinch"), b=((-o + 20, 72), (o, 104), "open"), head_rot=12),             # writing at a desk
        "present": dict(a=((70, 50), (150, 40), "open"), b=hb, rot=2),
        "carry_plate": dict(a=((o + 20, 70), (o + 70, 60), "cup"), b=hb),
    }
_P0 = M._poses
M._poses = lambda o: dict(_P0(o), **_poses_bc(o))
M.POSES = sorted(M._poses(70))

# ============================================================ the sneaker (white, two red stripes, red heel tab and outsole; no brand)
def _sneaker_side(c, s, flat=False, ow=4.5):
    """side view, facing right, the ground under the sole at y 0, heel at x -150, toe at x +150 (units x s)"""
    def P(pts): return [(x * s, y * s) for x, y in pts]
    up = smooth(P([(-150, -20), (-160, -70), (-146, -114), (-112, -110), (-84, -104), (-58, -124), (-34, -124), (-8, -110), (40, -92), (92, -72), (132, -54), (156, -34), (156, -20)]), k=.12)
    mid = smooth(P([(-156, -30), (-150, -6), (-120, 0), (130, 0), (158, -8), (160, -30)]), k=.1)
    out = smooth(P([(-152, -10), (-146, 2), (-110, 6), (136, 6), (156, -2), (158, -10)]), k=.1)
    for p, col in ((up, SNEAK_W),):
        c.drawPath(p, fillp(C(col))); c.drawPath(p, strokep(INKB, ow * s))
    c.drawPath(out, fillp(C(SOLE))); c.drawPath(out, strokep(INKB, ow * s))
    c.drawPath(mid, fillp(C("#fbf8f0"))); c.drawPath(mid, strokep(INKB, ow * s))
    for k in range(-6, 8): c.drawLine(k * 20 * s, -6 * s, (k * 20 + 6) * s, -2 * s, strokep(C("#d8d2c4"), 2 * s))      # midsole texture ticks
    c.save(); c.clipPath(up, doAntiAlias=True)
    for j, dy in enumerate((0, 22)):                                    # two red stripes running from the laces down to the heel
        st = smooth(P([(-10 + dy, -94), (-40 + dy, -60), (-90 + dy, -36), (-130 + dy, -30)]), False); c.drawPath(st, strokep(INKB, 16 * s)); c.drawPath(st, strokep(C(SNEAK_R), 11 * s))
    toe = smooth(P([(70, -30), (110, -62), (150, -40), (160, -20), (120, -20)])); c.drawPath(toe, fillp(C("#f0ebe0")))
    c.drawPath(rect(-170 * s, -120 * s, -134 * s, -30 * s, 8 * s), fillp(C(SNEAK_R)))          # heel tab (white)
    c.drawPath(minus(up, moved(up, 0, 16 * s)), fillp(C(SNEAK_RD), 90))                         # the upper's top edge in shade
    c.restore()
    c.drawPath(toe, strokep(INKB, 2.4 * s))
    col_ = smooth(P([(-144, -110), (-112, -114), (-84, -106)]), False); c.drawPath(col_, strokep(INKB, 10 * s)); c.drawPath(col_, strokep(C(SNEAK_RD), 6 * s))   # padded collar
    tg = smooth(P([(-66, -112), (-58, -134), (-30, -136), (-20, -114)])); c.drawPath(tg, fillp(C("#ece6d8"))); c.drawPath(tg, strokep(INKB, ow * .8 * s))
    for k in range(4):                                                  # laces and eyelets
        x0 = (-20 + k * 28) * s; y0 = (-108 + k * 9) * s
        c.drawCircle(x0, y0, 4 * s, fillp(C("#7a7070"))); ink_line(c, [(x0 - 10 * s, y0 - 8 * s), (x0 + 14 * s, y0 + 4 * s)], 5 * s, INKB); ink_line(c, [(x0 - 10 * s, y0 - 8 * s), (x0 + 14 * s, y0 + 4 * s)], 2.6 * s, C("#ffffff"))
    hl = smooth(P([(-120, -94), (-80, -92), (-30, -86)]), False); c.drawPath(hl, strokep(C("#f6a08a"), 5 * s))
    sh = smooth(P([(-150, -30), (-100, -24), (40, -22), (150, -26), (154, -20), (-152, -14)])); c.drawPath(sh, fillp(C("#1c1030", 40)))
def _sole_shape(s):
    """the outsole seen flat, toe up (-y), heel down: a footprint (300 x 116 units), narrower at the arch"""
    pts = [(0, -150), (34, -144), (54, -120), (58, -70), (52, -20), (40, 20), (38, 60), (46, 100), (44, 132), (24, 150), (0, 154), (-24, 150), (-44, 132), (-46, 100), (-42, 60), (-46, 20), (-56, -20), (-62, -70), (-58, -120), (-36, -144)]
    return smooth([(x * s, y * s) for x, y in pts], k=.12)
def _star(cx, cy, r, ri=.45, rot=-90):
    pts = []
    for k in range(10):
        rr = r if k % 2 == 0 else r * ri; a = math.radians(rot + k * 36); pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return poly(pts)
def _sneaker_sole(c, s, wear=.5, ow=4.5, seed=3, dust=0.0):
    """THE SOLE from below (the film's signature picture): a thick white rim, a dark red outsole covered in a STAR TREAD (rows of raised
    five-point stars, a big star in a ring under the ball of the foot, a star in a ring under the heel), flex grooves at the arch,
    worn shiny patches, grit in the grooves. dust 0..1: blue-orange wing scales on the forefoot (after the butterfly, shot 24)"""
    rnd = random.Random(seed)
    rim_ = _sole_shape(s * 1.09); c.drawPath(rim_, fillp(C("#f4efe4"))); c.drawPath(rim_, strokep(INKB, ow * s))
    for k in range(40):                                                    # rim texture: short vertical ticks round the white rim
        pm = skia.PathMeasure(rim_, True); L = pm.getLength(); pos, tan = pm.getPosTan(L * k / 40)
        ix, iy = -tan.y(), tan.x(); c.drawLine(pos.x() + ix * 3 * s, pos.y() + iy * 3 * s, pos.x() + ix * 9 * s, pos.y() + iy * 9 * s, strokep(C("#cfc6b4"), 2 * s))
    sole = _sole_shape(s); c.drawPath(sole, fillp(C(SOLE)))
    c.save(); c.clipPath(sole, doAntiAlias=True)
    dk, lt = C("#6a1a18"), C("#c84a40")
    for j in range(-12, 13):                                               # rows of small raised stars, offset every other row
        for i in range(-4, 5):
            x = (i * 26 + (13 if j % 2 else 0)) * s; y = j * 24 * s
            if (-30 < y / s < 92): continue                               # the arch: grooves instead
            st = _star(x, y, 10 * s); c.drawPath(moved(st, 1.6 * s, 2 * s), fillp(dk)); c.drawPath(st, fillp(lt))
    for cy_, r_ in ((-92, 40), (124, 30)):                                 # ringed pads: forefoot pivot and heel
        c.drawCircle(-4 * s, cy_ * s, r_ * s, fillp(C(SOLE))); c.drawCircle(-4 * s, cy_ * s, r_ * s, strokep(dk, 5 * s)); c.drawCircle(-4 * s, cy_ * s, (r_ - 9) * s, strokep(dk, 2.4 * s))
        st = _star(-4 * s, cy_ * s, (r_ - 12) * s, .42); c.drawPath(moved(st, 2 * s, 2.4 * s), fillp(dk)); c.drawPath(st, fillp(lt)); c.drawPath(st, strokep(dk, 2 * s))
    for j in range(5): y = (-22 + j * 22) * s; c.drawLine(-80 * s, y, 80 * s, y + 4 * s, strokep(dk, 7 * s)); c.drawLine(-80 * s, y + 5 * s, 80 * s, y + 9 * s, strokep(lt, 2 * s))   # flex grooves across the arch
    c.drawPath(oval(-12 * s, -100 * s, 44 * s, 36 * s), fillp(C("#ffffff", int(46 * wear))))      # worn shiny patches
    c.drawPath(oval(2 * s, 128 * s, 34 * s, 20 * s), fillp(C("#ffffff", int(40 * wear))))
    for _ in range(18):                                                    # grit
        x = rnd.uniform(-48, 48) * s; y = rnd.uniform(-130, 140) * s; c.drawCircle(x, y, rnd.uniform(1.5, 3.4) * s, fillp(C(rnd.choice(("#6a5a4a", "#8a7a64", "#3a3030")))))
    for _ in range(int(60 * dust)):                                        # wing dust: a scatter of tiny scales, rust and blue, on the forefoot
        x = rnd.gauss(0, 22) * s; y = rnd.gauss(-80, 30) * s; c.drawCircle(x, y, rnd.uniform(1.6, 3.6) * s, fillp(C(rnd.choice(("#c8603a", "#e09a4a", "#5a7ad0", "#2a2028")), 220)))
    c.drawPath(smooth([(-40 * s, -140 * s), (-56 * s, -90 * s), (-58 * s, -40 * s)], False), strokep(C("#d86a5a"), 5 * s))
    c.restore(); c.drawPath(sole, strokep(INKB, ow * .8 * s))
def _sneaker_top(c, s, ow=4.5):
    """looking straight down on a worn sneaker: the toe up, laces, tongue, the opening at the heel"""
    sh = _sole_shape(s * 1.04); c.drawPath(sh, fillp(C("#f4efe4"))); c.drawPath(sh, strokep(INKB, ow * s))
    up = _sole_shape(s * .94); c.drawPath(up, fillp(C(SNEAK_W)))
    opn = oval(0, 96 * s, 34 * s, 46 * s); c.drawPath(opn, fillp(C("#4a3a3a"))); c.drawPath(opn, strokep(INKB, ow * s))
    c.drawPath(rect(-14 * s, 136 * s, 14 * s, 160 * s, 6 * s), fillp(C(SNEAK_R)))
    tg = smooth([(-26 * s, 56 * s), (-30 * s, -40 * s), (0, -60 * s), (30 * s, -40 * s), (26 * s, 56 * s)]); c.drawPath(tg, fillp(C("#ece6d8"))); c.drawPath(tg, strokep(INKB, ow * .7 * s))
    for k in range(5):
        y = (-34 + k * 20) * s; ink_line(c, [(-30 * s, y), (30 * s, y + 10 * s)], 6 * s, INKB); ink_line(c, [(-30 * s, y), (30 * s, y + 10 * s)], 3 * s, C("#ffffff"))
    for s_ in (-1, 1):
        st = smooth([(s_ * 34 * s, -30 * s), (s_ * 46 * s, 20 * s), (s_ * 44 * s, 90 * s)], False); c.drawPath(st, strokep(INKB, 13 * s)); c.drawPath(st, strokep(C(SNEAK_R), 8 * s))
    c.drawPath(_sole_shape(s * .94), strokep(INKB, ow * .7 * s))
def sneaker(c, x, y, s=1.0, view="side", ang=0, face=1, persp=0.0, wear=.5, shadow=True, dust=0.0):
    """THE SHOE. view "side" ((x, y) = ground under the middle of the sole), "sole" (from below, (x, y) the sole's centre), "top" (from above),
    "heel" (from behind: the heel tab and the sole edge). s = 1: 300 units long. persp 0..1 (sole/top): the far (toe) end shrinks, as seen from the
    floor while it comes down; ang turns it."""
    c.save(); c.translate(x, y); c.rotate(ang)
    if view in ("sole", "top") and persp:
        src = [skia.Point(-170 * s, -170 * s), skia.Point(170 * s, -170 * s), skia.Point(170 * s, 170 * s), skia.Point(-170 * s, 170 * s)]
        k = 1 - .55 * persp; sq = 1 - .3 * persp
        dst = [skia.Point(-170 * s * k, -170 * s * sq), skia.Point(170 * s * k, -170 * s * sq), skia.Point(170 * s, 170 * s), skia.Point(-170 * s, 170 * s)]
        m = skia.Matrix(); m.setPolyToPoly(src, dst); c.concat(m)
    if view == "side":
        if face < 0: c.scale(-1, 1)
        if shadow: c.drawPath(oval(0, 4 * s, 170 * s, 14 * s), fillp(C("#1a1020", 90), 4))
        _sneaker_side(c, s)
    elif view == "sole": _sneaker_sole(c, s, wear, dust=dust)
    elif view == "top": _sneaker_top(c, s)
    elif view == "heel":
        b = smooth([(-56 * s, 0), (-62 * s, -70 * s), (-44 * s, -118 * s), (44 * s, -118 * s), (62 * s, -70 * s), (56 * s, 0)]); c.drawPath(b, fillp(C(SNEAK_W))); c.drawPath(b, strokep(INKB, 4.5 * s))
        c.drawPath(rect(-58 * s, -16 * s, 58 * s, 6 * s, 6 * s), fillp(C(SOLE))); c.drawPath(rect(-58 * s, -16 * s, 58 * s, 6 * s, 6 * s), strokep(INKB, 4 * s))
        c.drawPath(rect(-14 * s, -124 * s, 14 * s, -40 * s, 6 * s), fillp(C(SNEAK_R))); c.drawPath(rect(-14 * s, -124 * s, 14 * s, -40 * s, 6 * s), strokep(INKB, 3 * s))
    c.restore()
def sneaker_hold(view="side", ang=-20, s=.8, dx=0, dy=0, dust=0.0):
    """the boy's sneaker held by the heel in his hand (a _Hold for actor(hold=)): the heel counter sits in the ball hand, the shoe runs out from it
    along ang (0 = toe pointing the way he faces, sole down; -90 = toe straight up; 90 = toe down)"""
    def f(c, x, y, a, d):
        c.save(); c.translate(x + dx * d, y + dy); c.rotate(ang * d)
        if view == "side": sneaker(c, 150 * s * d, 70 * s, s, "side", 0, d, shadow=False)
        else: c.rotate(-90 * d); sneaker(c, 0, -130 * s, s, view, 0, d, shadow=False, dust=dust)        # sole / top: the heel in the hand, the toe out along ang
        c.restore()
    return _Hold(f, "sneaker(%s,%s,%s,%s,%s)" % (view, ang, s, dx, dy))

# ============================================================ office props: coffee, the report
def coffee_cup(c, x, y, s=1.0, tip=0, spill=0.0, col="#f4f1ea", band="#2f9a90", lid=False):
    """a white mug with a teal band; (x, y) = the middle of its base. tip: degrees forward (the trip); spill 0..1: coffee pouring from the rim"""
    c.save(); c.translate(x, y); c.rotate(tip)
    body = rect(-50 * s, -120 * s, 50 * s, 0, 14 * s); hnd = smooth([(48 * s, -96 * s), (86 * s, -94 * s), (90 * s, -50 * s), (48 * s, -30 * s)], False)
    c.drawPath(hnd, strokep(INKB, 24 * s)); c.drawPath(hnd, strokep(C(col), 14 * s))
    c.drawPath(body, fillp(C(col))); c.drawPath(rect(-50 * s, -78 * s, 50 * s, -58 * s), fillp(C(band)))
    c.drawPath(minus(body, moved(body, -18 * s, 0)), fillp(C("#1c1030", 40))); c.drawPath(body, strokep(INKB, 4.5 * s))
    top = oval(0, -120 * s, 50 * s, 12 * s); c.drawPath(top, fillp(C("#5a3420"))); c.drawPath(top, strokep(INKB, 4 * s))
    c.restore()
    if spill > 0:
        a = math.radians(tip); lx = x + (50 * s) * math.cos(a) + 120 * s * math.sin(a); ly = y - 120 * s * math.cos(a) + 50 * s * math.sin(a)
        coffee_spill(c, lx, ly, s, spill, fall=True)
def coffee_spill(c, x, y, s=1.0, p=1.0, fall=False, seed=2):
    """coffee: a pouring tongue (fall=True) or a spreading puddle with droplets ((x, y) its centre), p 0..1"""
    rnd = random.Random(seed); col, hl = C("#6a3a1e"), C("#c8885a")
    if fall:
        L = 220 * s * p; st = smooth([(x, y), (x + 40 * s, y + L * .4), (x + 50 * s, y + L)], False)
        c.drawPath(st, strokep(INKB, 30 * s)); c.drawPath(st, strokep(col, 22 * s)); c.drawPath(moved(st, -4 * s, 0), strokep(hl, 4 * s))
        for k in range(int(6 * p)):
            dx_, dy_ = rnd.uniform(-60, 90) * s, rnd.uniform(.2, 1) * L; r = rnd.uniform(6, 12) * s; c.drawCircle(x + dx_, y + dy_, r + 3 * s, fillp(INKB)); c.drawCircle(x + dx_, y + dy_, r, fillp(col))
        return
    pts = []
    for k in range(18):
        a = k / 18 * 2 * math.pi; r = (150 + 40 * math.sin(k * 2.3 + seed) + 30 * math.cos(k * 1.7)) * s * p; pts.append((x + r * math.cos(a), y + r * .55 * math.sin(a)))
    pd = smooth(pts, k=.14); c.drawPath(pd, fillp(col)); c.drawPath(pd, strokep(INKB, 4 * s))
    c.drawPath(oval(x - 40 * s * p, y - 20 * s * p, 40 * s * p, 10 * s * p), fillp(hl))
    for k in range(int(8 * p)):
        a = rnd.uniform(0, 6.28); r = rnd.uniform(1.1, 1.5) * 170 * s * p; rr = rnd.uniform(7, 14) * s
        c.drawCircle(x + r * math.cos(a), y + r * .55 * math.sin(a), rr + 3 * s, fillp(INKB)); c.drawCircle(x + r * math.cos(a), y + r * .55 * math.sin(a), rr, fillp(col))
def coffee_hold(tip=0, spill=0.0, s=.62):
    def f(c, x, y, a, d): coffee_cup(c, x + 6 * d, y + 60 * s, s, tip * d, spill)
    return _Hold(f, "coffee(%s,%s,%s)" % (tip, spill, s))
def report(c, x, y, s=1.0, ang=0, stain=0.0, title="Q3 REPORT", seed=4):
    """a stapled report: a title, a bar chart, scribble lines; stain 0..1 = a coffee ring and a brown flood across the page"""
    c.save(); c.translate(x, y); c.rotate(ang)
    w, h = 300 * s, 400 * s
    for k in (2, 1):
        pg = rect(-w / 2 + k * 8 * s, -h / 2 + k * 8 * s, w / 2 + k * 8 * s, h / 2 + k * 8 * s, 6 * s); c.drawPath(pg, fillp(C("#e8e4da"))); c.drawPath(pg, strokep(INKB, 3.5 * s))
    pg = rect(-w / 2, -h / 2, w / 2, h / 2, 6 * s); c.drawPath(pg, fillp(C("#fbfaf6"))); c.drawPath(pg, strokep(INKB, 4 * s))
    gags.letter(c, title, 0, -h / 2 + 70 * s, 40 * s, fill="#2a2a3a", edge="#fbfaf6", ew=1, fn=gags.F_BLACK, drop=False)
    for k, hh in enumerate((60, 90, 70, 120, 150)):
        x0 = -w / 2 + 50 * s + k * 44 * s; c.drawPath(rect(x0, 40 * s - hh * s, x0 + 30 * s, 40 * s), fillp(C(("#5a8ad0", "#5a8ad0", "#e0a040", "#5a8ad0", "#3aaa70")[k])))
    c.drawLine(-w / 2 + 40 * s, 40 * s, w / 2 - 30 * s, 40 * s, strokep(INKB, 3 * s))
    for k in range(5): c.drawLine(-w / 2 + 40 * s, (80 + k * 22) * s, w / 2 - (40 + (k * 37) % 70) * s, (80 + k * 22) * s, strokep(C("#9a9aa8"), 6 * s))
    c.drawLine(-w / 2 + 16 * s, -h / 2 + 10 * s, -w / 2 + 40 * s, -h / 2 + 22 * s, strokep(C("#8a8a98"), 5 * s))
    if stain > 0:
        c.save(); c.clipPath(pg, doAntiAlias=True)
        rnd = random.Random(seed); pts = []
        for k in range(16):
            a = k / 16 * 2 * math.pi; r = (110 + rnd.uniform(-30, 40)) * s * stain; pts.append((30 * s + r * math.cos(a), 30 * s + r * 1.2 * math.sin(a)))
        st = smooth(pts, k=.14); c.drawPath(st, fillp(C("#8a5a30", 190))); c.drawPath(st, strokep(C("#5a3418", 200), 5 * s))
        c.drawCircle(-60 * s, -90 * s, 50 * s, strokep(C("#7a4a24", 170), 7 * s))
        c.restore()
    c.restore()
def report_hold(stain=0.0, s=.5):
    def f(c, x, y, a, d): report(c, x + 40 * d, y - 60, s, -8 * d, stain)
    return _Hold(f, "report(%s,%s)" % (stain, s))

# ============================================================ the insects
def _tube(c, pts, w0, w1, col, ow):
    """a leg segment chain: ink tube then colour tube (so joints read as one limb)"""
    from mousejar import taper
    c.drawPath(taper(pts, w0 + ow * 2, w1 + ow * 2), fillp(INKB)); c.drawPath(taper(pts, w0, w1), fillp(C(col)))
def _spines(c, a, b, n, side, col, s):
    for k in range(1, n + 1):
        t = k / (n + 1); x = a[0] + (b[0] - a[0]) * t; y = a[1] + (b[1] - a[1]) * t; dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L * side, dx / L * side; c.drawLine(x, y, x + nx * 9 * s + dx / L * 6 * s, y + ny * 9 * s + dy / L * 6 * s, strokep(INKB, 2.4 * s))
def _ceyes(c, pts, s, expr, look=(0, 0)):
    """the cartoon eyes on an insect: the cast's upright black ovals; expr changes them (scared = ringed white, dead = X, shut = lines)"""
    for (x, y) in pts:
        if expr == "dead": ink_line(c, [(x - 6 * s, y - 6 * s), (x + 6 * s, y + 6 * s)], 3 * s, INKB); ink_line(c, [(x - 6 * s, y + 6 * s), (x + 6 * s, y - 6 * s)], 3 * s, INKB)
        elif expr == "shut": ink_line(c, [(x - 7 * s, y), (x + 7 * s, y + 1 * s)], 3 * s, INKB)
        elif expr == "happy": c.drawPath(smooth([(x - 7 * s, y + 2 * s), (x, y - 5 * s), (x + 7 * s, y + 2 * s)], False), strokep(INKB, 3 * s))      # smug / content: closed arcs
        elif expr == "scared":
            c.drawPath(oval(x, y, 9 * s, 11 * s), fillp(C("#ffffff"))); c.drawPath(oval(x, y, 9 * s, 11 * s), strokep(INKB, 2.4 * s)); c.drawCircle(x + look[0] * s, y + look[1] * s, 2.8 * s, fillp(INKB))
        else:
            c.drawPath(oval(x - 1 * s, y - 1 * s, 8.6 * s, 10.6 * s), fillp(C("#ffffff"))); c.drawPath(oval(x + look[0] * s, y + look[1] * s, 5 * s, 7 * s), fillp(INKB))
            c.drawCircle(x + look[0] * s - 1.6 * s, y + look[1] * s - 3 * s, 1.6 * s, fillp(C("#ffffff")))

def _cockroach(c, x, y, s=1.0, view="top", face=1, ang=0, expr="neutral", legs=0.0, flat=False, look=(0, 0), seed=1, _ant=True):
    """A real cockroach (American: reddish brown, pale-ringed pronotum), cartoon eyes only.
    view "top": (x, y) = body centre, head toward -y before ang. "side": (x, y) = ground under the middle, facing face. "front": (x, y) = ground
    under the head, facing the camera at floor level. s = 1: about 190 units head to wing tip (plus antennae). legs 0..1 = gait phase (alternating
    tripods). flat=True (top view only): the body after the smack (squashed wider, legs splayed straight, antennae bent, X eyes) - no gore."""
    ow = 3.6 * s; g = legs * 2 * math.pi
    c.save(); c.translate(x, y)
    if view == "top":
        c.rotate(ang)
        if flat: c.scale(1.18, .96)
        # legs: three per side, from the thorax; tripod gait swings them
        LEGS = [((20, -34), (46, -54), (56, -86), (62, -104)), ((24, -14), (62, -16), (86, -40), (96, -54)), ((22, 4), (60, 30), (74, 92), (80, 118))]
        for s_ in (-1, 1):
            for j, pts in enumerate(LEGS):
                sw = (math.sin(g + (j % 2) * math.pi + (0 if s_ > 0 else math.pi)) * 10) if not flat else 0
                P = [(s_ * px * s, (py + (sw if k > 0 else 0) * (k / 3)) * s) for k, (px, py) in enumerate(pts)]
                if flat: P = [(s_ * (px * 1.25) * s, (py * .8) * s) for px, py in pts]
                _tube(c, P[:3], 9 * s, 6 * s, ROACH_D, ow * .6); _tube(c, P[2:], 5 * s, 2.5 * s, ROACH_D, ow * .5)
                _spines(c, P[1], P[2], 3, s_, ROACH_D, s)
        # antennae
        for s_ in ((-1, 1) if _ant else ()):
            if flat: pts = [(s_ * 6 * s, -60 * s), (s_ * 40 * s, -110 * s), (s_ * 20 * s, -150 * s), (s_ * 60 * s, -190 * s)]
            else: pts = [(s_ * 6 * s, -60 * s), (s_ * 20 * s, -120 * s), (s_ * (50 + 6 * math.sin(g * 2)) * s, -180 * s), (s_ * 90 * s, -230 * s)]
            ink_line(c, pts, 4.6 * s, INKB); ink_line(c, pts, 2.2 * s, C(ROACH_D))
        # cerci
        for s_ in (-1, 1): ink_line(c, [(s_ * 8 * s, 82 * s), (s_ * 18 * s, 102 * s)], 6 * s, INKB), ink_line(c, [(s_ * 8 * s, 82 * s), (s_ * 18 * s, 102 * s)], 3 * s, C(ROACH_D))
        # wings (tegmina): two long ovals overlapping at the midline, the right over the left
        lw = smooth([(-2 * s, -20 * s), (-30 * s, -6 * s), (-38 * s, 30 * s), (-28 * s, 74 * s), (-6 * s, 92 * s), (4 * s, 60 * s)], k=.14)
        rw = smooth([(2 * s, -20 * s), (30 * s, -6 * s), (38 * s, 30 * s), (28 * s, 74 * s), (8 * s, 94 * s), (-6 * s, 70 * s), (-4 * s, 10 * s)], k=.14)
        for p in (lw, rw): c.drawPath(p, fillp(C(ROACH))); c.drawPath(p, strokep(INKB, ow))
        c.drawPath(minus(union(lw, rw), moved(union(lw, rw), -12 * s, -10 * s)), fillp(C(ROACH_D)))
        for p in (lw, rw):                                                  # veins
            for k in (-1, 0, 1): ink_line(c, [(k * 10 * s + (8 if p is rw else -8) * s, 0), (k * 14 * s + (12 if p is rw else -12) * s, 60 * s)], 1.8 * s, C(ROACH_D))
        c.drawPath(smooth([(-18 * s, -4 * s), (-26 * s, 30 * s), (-20 * s, 60 * s)], False), strokep(C(ROACH_L), 5 * s))         # gloss
        # pronotum shield with the pale ring and the dark two-lobed blotch
        pr = oval(0, -32 * s, 32 * s, 24 * s); c.drawPath(pr, fillp(C(PRONO))); c.drawPath(pr, strokep(INKB, ow))
        bl = oval(0, -30 * s, 20 * s, 14 * s)                              # the darker disc of the pronotum inside its pale ring (soft, not a second "face")
        c.drawPath(bl, fillp(C("#a8703c")))
        hd = oval(0, -58 * s, 14 * s, 10 * s); c.drawPath(hd, fillp(C(ROACH_D))); c.drawPath(hd, strokep(INKB, ow * .8))
        _ceyes(c, [(-8 * s, -60 * s), (8 * s, -60 * s)], s * .75, "dead" if flat else expr, look)
        if flat:                                                          # the smack: a few dust puffs and short speed ticks round the body, no splatter
            for k in range(8):
                a = k / 8 * 2 * math.pi + .3; r0, r1 = 120 * s, 150 * s
                ink_line(c, [(r0 * math.cos(a), r0 * .9 * math.sin(a)), (r1 * math.cos(a), r1 * .9 * math.sin(a))], 4 * s, C("#5a4a44"))
    elif view == "side":
        if face < 0: c.scale(-1, 1)
        far = C(hexmix(ROACH_D, "#000000", .3))
        LEGS = [((34, -22), (62, -58), (86, 0)), ((6, -22), (22, -62), (44, 0)), ((-16, -22), (-56, -66), (-96, 0))]
        for j, (h_, k_, f_) in enumerate(LEGS):                           # far legs first, darker, a little behind
            sw = math.sin(g + j * math.pi) * 10
            P = [(h_[0] * s + 6 * s, h_[1] * s), ((k_[0] + 8 + sw * .5) * s, k_[1] * s), ((f_[0] + 10 + sw) * s, f_[1] * s)]
            _tube(c, P, 6 * s, 3 * s, hexmix(ROACH_D, "#000000", .3), ow * .5)
        for s_ in (1,):                                                    # far antenna
            ink_line(c, [(80 * s, -30 * s), (130 * s, -80 * s), (210 * s, -100 * s), (260 * s, -70 * s)], 3.4 * s, INKB)
        body = smooth([(-76 * s, -20 * s), (-64 * s, -42 * s), (-20 * s, -54 * s), (40 * s, -52 * s), (66 * s, -40 * s), (60 * s, -20 * s), (0, -14 * s)], k=.14)
        c.drawPath(body, fillp(C(ROACH))); c.drawPath(body, strokep(INKB, ow))
        c.drawPath(smooth([(-54 * s, -44 * s), (0, -52 * s), (40 * s, -48 * s)], False), strokep(C(ROACH_L), 5 * s))
        ink_line(c, [(-66 * s, -24 * s), (-4 * s, -20 * s), (52 * s, -22 * s)], 2 * s, C(ROACH_D))
        pr = smooth([(34 * s, -54 * s), (62 * s, -54 * s), (80 * s, -40 * s), (76 * s, -26 * s), (38 * s, -30 * s)], k=.2); c.drawPath(pr, fillp(C(PRONO))); c.drawPath(pr, strokep(INKB, ow))
        c.drawPath(smooth([(46 * s, -50 * s), (64 * s, -50 * s), (68 * s, -38 * s), (48 * s, -38 * s)], k=.2), fillp(C("#7a4020")))
        hd = oval(82 * s, -22 * s, 13 * s, 12 * s); c.drawPath(hd, fillp(C(ROACH_D))); c.drawPath(hd, strokep(INKB, ow * .8))
        ink_line(c, [(86 * s, -12 * s), (94 * s, -2 * s)], 3 * s, INKB)                    # palps
        _ceyes(c, [(86 * s, -26 * s)], s * .8, expr, look)
        ant = [(86 * s, -32 * s), (140 * s, -90 * s), (220 * s, -120 * s), (280 * s, -96 * s)]; ink_line(c, ant, 4.4 * s, INKB); ink_line(c, ant, 2 * s, C(ROACH_D))
        ink_line(c, [(-72 * s, -26 * s), (-92 * s, -34 * s)], 5 * s, INKB)                 # cercus
        for j, (h_, k_, f_) in enumerate(LEGS):                           # near legs
            sw = math.sin(g + j * math.pi + math.pi) * 10
            P = [(h_[0] * s, h_[1] * s), ((k_[0] + sw * .5) * s, k_[1] * s), ((f_[0] + sw) * s, f_[1] * s)]
            _tube(c, P, 8 * s, 3.4 * s, ROACH_D, ow * .55); _spines(c, P[1], P[2], 3, 1, ROACH_D, s)
        c.drawPath(oval(0, 2 * s, 90 * s, 6 * s), fillp(C("#1a1020", 70), 3))
    elif view == "front":
        c.drawPath(oval(0, 2 * s, 130 * s, 12 * s), fillp(C("#1a1020", 80), 4))
        for s_ in (-1, 1):                                                 # hind and mid legs (behind), then the front pair
            for j, (h_, k_, f_) in enumerate((((36, -22), (100, -40), (136, 0)), ((30, -20), (76, -44), (98, 0)))):
                sw = math.sin(g + j * math.pi + (s_ > 0) * math.pi) * 6
                P = [(s_ * h_[0] * s, h_[1] * s), (s_ * k_[0] * s, (k_[1] + sw) * s), (s_ * f_[0] * s, f_[1] * s)]
                _tube(c, P, 7 * s, 3 * s, hexmix(ROACH_D, "#000000", .2 * (1 - j)), ow * .5)
        back = oval(0, -56 * s, 44 * s, 22 * s); c.drawPath(back, fillp(C(ROACH))); c.drawPath(back, strokep(INKB, ow))
        pr = smooth([(-46 * s, -36 * s), (-40 * s, -62 * s), (0, -74 * s), (40 * s, -62 * s), (46 * s, -36 * s), (0, -30 * s)], k=.18); c.drawPath(pr, fillp(C(PRONO))); c.drawPath(pr, strokep(INKB, ow))
        c.drawPath(smooth([(-22 * s, -40 * s), (-18 * s, -64 * s), (0, -68 * s), (18 * s, -64 * s), (22 * s, -40 * s), (0, -44 * s)], k=.18), fillp(C("#4a2412")))
        for s_ in (-1, 1):
            P = [(s_ * 22 * s, -18 * s), (s_ * 52 * s, -38 * s), (s_ * 62 * s, 0)]; _tube(c, P, 8 * s, 3.4 * s, ROACH_D, ow * .55); _spines(c, P[1], P[2], 2, -s_, ROACH_D, s)
            ant = [(s_ * 10 * s, -36 * s), (s_ * 40 * s, -110 * s), (s_ * (90 + 6 * math.sin(g * 2)) * s, -150 * s), (s_ * 150 * s, -140 * s)]; ink_line(c, ant, 4.4 * s, INKB); ink_line(c, ant, 2 * s, C(ROACH_D))
        hd = oval(0, -22 * s, 24 * s, 20 * s); c.drawPath(hd, fillp(C(ROACH_D))); c.drawPath(hd, strokep(INKB, ow))
        for s_ in (-1, 1): ink_line(c, [(s_ * 6 * s, -6 * s), (s_ * 12 * s, 6 * s)], 3 * s, INKB)
        _ceyes(c, [(-10 * s, -26 * s), (10 * s, -26 * s)], s * .9, expr, look)
    c.restore()

def _roach_ant(c, hx, hy, s, mode, side_k=(1, 1), g=0.0):
    """the two antennae drawn in screen space from the head: "up" (raised, alert: long arcs up and out), "droop" (hanging down and out), "fwd" """
    for s_, kk in zip((-1, 1), side_k):
        if mode == "up": pts = [(hx + s_ * 4 * s, hy - 6 * s), (hx + s_ * 24 * s * kk, hy - 90 * s), (hx + s_ * (60 + 4 * math.sin(g)) * s * kk, hy - 170 * s), (hx + s_ * 120 * s * kk, hy - 210 * s)]
        elif mode == "droop": pts = [(hx + s_ * 4 * s, hy - 6 * s), (hx + s_ * 40 * s * kk, hy - 40 * s), (hx + s_ * 90 * s * kk, hy - 10 * s), (hx + s_ * 120 * s * kk, hy + 50 * s)]
        else: pts = [(hx + s_ * 4 * s, hy), (hx + s_ * 40 * s * kk, hy - 50 * s), (hx + s_ * 100 * s * kk, hy - 80 * s), (hx + s_ * 170 * s * kk, hy - 70 * s)]
        ink_line(c, pts, 4.6 * s, INKB); ink_line(c, pts, 2.2 * s, C(ROACH_D))
def _roach_mouth(c, x, y, s, mouth):
    if not mouth: return
    if mouth == "smile": c.drawPath(smooth([(x - 9 * s, y), (x, y + 6 * s), (x + 9 * s, y)], False), strokep(INKB, 3 * s))
    elif mouth == "grin":
        m = smooth([(x - 11 * s, y - 1 * s), (x + 11 * s, y - 1 * s), (x + 6 * s, y + 8 * s), (x - 6 * s, y + 8 * s)], k=.3); c.drawPath(m, fillp(C("#5a1a1a"))); c.drawPath(m, strokep(INKB, 2.6 * s))
        c.drawRect(skia.Rect.MakeLTRB(x - 8 * s, y - 1 * s, x + 8 * s, y + 2.4 * s), fillp(C("#ffffff")))
    elif mouth == "o": c.drawPath(oval(x, y + 3 * s, 4 * s, 5 * s), fillp(INKB))
    elif mouth == "frown": c.drawPath(smooth([(x - 8 * s, y + 5 * s), (x, y), (x + 8 * s, y + 5 * s)], False), strokep(INKB, 3 * s))
GOO, GOO_L, GOO_INK = "#ecdc96", "#fbf3c8", "#8a7a3a"                    # cartoon insect guts: creamy yellow-white
def goo(c, x, y, s=1.0, seed=1, col=GOO, light=GOO_L, ink=GOO_INK, drops=10, spread=1.0, glossy=True):
    """a splat puddle of insect goo, seen from above: a lobed blob, a gloss, droplets thrown out round it (some with tails). s = 1: about 180 wide"""
    rr = random.Random(seed); pts = []
    for k in range(16):
        a = k / 16 * 2 * math.pi; r = 90 * s * rr.uniform(.7, 1.15) * (1.45 if rr.random() < .3 else 1.0)
        pts.append((x + math.cos(a) * r, y + math.sin(a) * r * .85))
    b = smooth(pts, k=.3); c.drawPath(b, fillp(C(col))); c.drawPath(b, strokep(C(ink), 3 * s))
    if glossy: c.drawPath(oval(x - 22 * s, y - 18 * s, 34 * s, 16 * s), fillp(C(light))); c.drawCircle(x + 30 * s, y + 20 * s, 7 * s, fillp(C(light)))
    for k in range(drops):
        a = rr.uniform(0, 2 * math.pi); d = rr.uniform(120, 230) * s * spread; r = rr.uniform(5, 15) * s
        px, py = x + math.cos(a) * d, y + math.sin(a) * d * .85
        if rr.random() < .5:                                               # a tail pointing back to the puddle
            q = smooth([(px + math.cos(a + 1.57) * r * .8, py + math.sin(a + 1.57) * r * .8), (px - math.cos(a) * r * 3, py - math.sin(a) * r * 2.6), (px - math.cos(a + 1.57) * r * .8, py - math.sin(a + 1.57) * r * .8), (px + math.cos(a) * r, py + math.sin(a) * r)], k=.3)
            c.drawPath(q, fillp(C(col))); c.drawPath(q, strokep(C(ink), 2 * s))
        else: c.drawCircle(px, py, r, fillp(C(col))); c.drawCircle(px, py, r, strokep(C(ink), 2 * s))
def butterfly_crushed(c, x, y, s=1.0, ang=0, seed=2):
    """the butterfly after the shoe, seen from above: a smear of wing-scale dust (soft orange-brown streaks), a small dark fluid splat, the wings
    flattened, dulled and torn (notches and a ripped edge), eyes shut. No guts: the dust and the dark splat carry it."""
    rr = random.Random(seed)
    c.save(); c.translate(x, y); c.rotate(ang)
    for k in range(9):                                                     # the scale dust smeared out across the floor
        a = rr.uniform(-.5, .5) + (math.pi if k % 2 else 0); d0, d1 = 60 * s, rr.uniform(220, 320) * s
        col = ("#c8603a", "#a8783c", "#d89a5a", "#7a4a3a")[k % 4]
        c.drawPath(smooth([(math.cos(a) * d0, math.sin(a) * d0 - 14 * s), (math.cos(a) * d1, math.sin(a) * d1 + rr.uniform(-30, 30) * s), (math.cos(a) * d0, math.sin(a) * d0 + 14 * s)], k=.3), fillp(C(col, 110), 14 * s))
    goo(c, 10 * s, 30 * s, .55 * s, seed=seed, col="#3a2c22", light="#6a5a4a", ink="#1a1210", drops=7, spread=1.6)      # the small dark splat
    c.saveLayer(None, None)
    butterfly(c, 0, 0, s, view="top", open=1.0, flat=True, dull=1.0, ang=rr.uniform(-6, 6))
    clear = skia.Paint(BlendMode=skia.BlendMode.kClear, AntiAlias=True)
    for (cx_, cy_, r) in ((-150, -40, 34), (120, -80, 28), (170, 30, 40), (-120, 70, 30), (60, 110, 22)):   # the tears: bites out of the wing edges
        cx_, cy_ = cx_ * s, cy_ * s; r *= s
        c.drawPath(poly([(cx_ + r * math.cos(a) * rr.uniform(.6, 1.3), cy_ + r * math.sin(a) * rr.uniform(.6, 1.3)) for a in [i * math.pi / 3.5 for i in range(7)]]), clear)
    c.drawPath(poly([(40 * s, -20 * s), (200 * s, -60 * s), (210 * s, -40 * s), (50 * s, 0)]), clear)            # a rip across one forewing
    c.restore()
    c.drawPath(smooth([(-30 * s, -20 * s), (0, 10 * s), (30 * s, -14 * s)], False), strokep(C("#1a1210"), 4 * s))  # the body pressed flat into the splat
    for k in range(5): c.drawCircle(rr.uniform(-60, 60) * s, rr.uniform(-40, 80) * s, rr.uniform(4, 9) * s, fillp(C("#2a1e18")))
    c.restore()

def cockroach_dead(c, x, y, s=1.0, ang=0, twitch=0.0, burst=False, seed=3):
    """the killed cockroach seen from above lying ON ITS BACK: pale segmented belly, six legs folded up and curled in, X eyes, antennae limp
    and flopped to the sides, no motion lines, no gore. (x, y) = body centre; s = 1 the same size as cockroach(view="top")."""
    ow = 3.6 * s; BEL = "#d0a46c"; BEL_D = "#9a6a3a"
    c.save(); c.translate(x, y); c.rotate(ang)
    if burst: goo(c, 0, 20 * s, 1.05 * s, seed=seed, drops=12, spread=1.0)          # squashed: the puddle it burst into
    for s_ in (-1, 1):                                                     # limp antennae, flopped out to the sides
        pts = [(s_ * 6 * s, -66 * s), (s_ * 40 * s, -92 * s), (s_ * 90 * s, -96 * s), (s_ * 120 * s, -70 * s)]
        ink_line(c, pts, 4.6 * s, INKB); ink_line(c, pts, 2.2 * s, C(ROACH_D))
    ab = smooth([(0, -24 * s), (-34 * s, -10 * s), (-40 * s, 30 * s), (-28 * s, 76 * s), (0, 92 * s), (28 * s, 76 * s), (40 * s, 30 * s), (34 * s, -10 * s)], k=.16)
    c.drawPath(moved(ab, 8 * s, 10 * s), fillp(C("#1a1010", 70), 8 * s))
    c.drawPath(ab, fillp(C(BEL))); c.drawPath(ab, strokep(INKB, ow))
    c.save(); c.clipPath(ab, doAntiAlias=True)
    for k in range(6):                                                     # the belly plates
        yy = (2 + k * 15) * s; c.drawPath(smooth([(-44 * s, yy - 6 * s), (0, yy + 4 * s), (44 * s, yy - 6 * s)], False), strokep(C(BEL_D), 3 * s))
    c.drawPath(minus(ab, moved(ab, 10 * s, -8 * s)), fillp(C(BEL_D, 150))); c.restore()
    th = oval(0, -36 * s, 28 * s, 18 * s); c.drawPath(th, fillp(C(hexmix(BEL, ROACH_D, .35)))); c.drawPath(th, strokep(INKB, ow))
    hd = oval(0, -64 * s, 20 * s, 15 * s); c.drawPath(hd, fillp(C(hexmix(BEL, "#ffffff", .25)))); c.drawPath(hd, strokep(INKB, ow * .8))
    _ceyes(c, [(-8 * s, -64 * s), (8 * s, -64 * s)], s * 1.25, "dead")
    LEGS = [(-44, (50, -64), (22, -84), (10, -70)), (-30, (62, -22), (30, -44), (16, -30)), (-16, (60, 24), (28, 10), (14, 22))]
    for s_ in (-1, 1):                                                     # legs folded up over the belly: out to the knee, then hooked back in (a dead insect's curl)
        for (hy, knee, foot, tip) in LEGS:
            tw = twitch * (1 if (hy + (s_ > 0) * 7) % 2 else .6)              # a twitch: the folded legs kick out a little
            P = [(s_ * 18 * s, hy * s), (s_ * (knee[0] + 22 * tw) * s, (knee[1] - 6 * tw) * s), (s_ * (foot[0] + 50 * tw) * s, (foot[1] - 14 * tw) * s), (s_ * (tip[0] + 64 * tw) * s, (tip[1] - 10 * tw) * s)]
            _tube(c, P[:2], 10 * s, 8 * s, ROACH_D, ow * .6); _tube(c, P[1:], 7 * s, 3 * s, ROACH_D, ow * .5)
    for s_ in (-1, 1): ink_line(c, [(s_ * 8 * s, 88 * s), (s_ * 14 * s, 104 * s)], 6 * s, INKB), ink_line(c, [(s_ * 8 * s, 88 * s), (s_ * 14 * s, 104 * s)], 3 * s, C(ROACH_D))
    if burst:                                                              # burst open: a split down the belly with goo oozing out of it and its sides
        c.drawPath(smooth([(-6 * s, 0), (4 * s, 24 * s), (-4 * s, 50 * s), (6 * s, 74 * s)], False), strokep(INKB, 5 * s))
        for (gx, gy, r) in ((0, 30, 16), (-30, 40, 13), (32, 18, 12), (0, 64, 11), (-36, -10, 9)):
            g = smooth([(gx * s + r * s * math.cos(a) * (1.25 if k % 2 else .8), gy * s + r * s * math.sin(a) * (1.25 if k % 2 else .8)) for k, a in enumerate([i * math.pi / 4 for i in range(8)])], k=.3)
            c.drawPath(g, fillp(C(GOO))); c.drawPath(g, strokep(C(GOO_INK), 2.5 * s)); c.drawCircle((gx - r * .3) * s, (gy - r * .35) * s, r * .3 * s, fillp(C("#fffbe8")))
    c.restore()

def cockroach(c, x, y, s=1.0, view="top", face=1, ang=0, expr="neutral", legs=0.0, flat=False, look=(0, 0), seed=1, ant=None, mouth=None, tilt=.55):
    """A real cockroach (American: reddish brown, pale-ringed pronotum), cartoon eyes only.
    view "top": (x, y) = body centre, head toward -y before ang. "side": (x, y) = ground under the middle, facing face. "front": (x, y) = ground
    under the head, facing the camera at floor level. s = 1: about 190 units head to wing tip (plus antennae). legs 0..1 = gait phase (alternating
    tripods). flat=True (top view only): the body after the smack (squashed wider, legs splayed straight, antennae bent, X eyes) - no gore.
    Added views (made for their cameras, not a turned front):
      "34back"  from behind and a little above, head away up the screen, turned by ang (+-30); the antennae drawn up into the air (ant "up" default)
      "34front" from in front and above, sitting, head toward us, eyes up at the camera; ant "up" or "droop"; mouth "smile" / "grin" / "o" / "frown"
      "ecu"     the front view big from below (the horror low angle, shot 35): head, palps, mouthparts, the pronotum looming above; mouth as above
    tilt: the squash of the 3/4 views (lower = seen flatter, from lower)."""
    if view in ("34back", "34front"):
        back = view == "34back"; g = legs * 2 * math.pi
        c.save(); c.translate(x, y); c.rotate(ang)
        c.drawPath(oval(0, 10 * s, 120 * s, 120 * s * tilt * .7), fillp(C("#1a1020", 80), 6))
        c.save(); c.scale(1, tilt)
        if back: c.rotate(0)
        else: c.rotate(180)
        _cockroach(c, 0, 0, s, "top", 1, 0, expr, legs, False, look, seed, _ant=False)
        c.restore()
        hy = (-58 if back else 58) * s * tilt
        if back:                                                          # the antennae rise from the hidden head, over the shield
            _roach_ant(c, 0, hy, s, ant or "up", g=g)
        else:                                                             # facing us: the head re-drawn bigger, eyes up to camera, antennae up or drooping
            c.drawPath(oval(0, hy - 4 * s, 26 * s, 20 * s), fillp(C(ROACH_D))); c.drawPath(oval(0, hy - 4 * s, 26 * s, 20 * s), strokep(INKB, 3.2 * s))
            for s_ in (-1, 1): ink_line(c, [(s_ * 8 * s, hy + 12 * s), (s_ * 14 * s, hy + 24 * s)], 3 * s, INKB)
            _roach_ant(c, 0, hy - 14 * s, s, ant or "up", g=g)
            _ceyes(c, [(-11 * s, hy - 8 * s), (11 * s, hy - 8 * s)], s * .95, expr, look or (0, -2))
            _roach_mouth(c, 0, hy + 8 * s, s, mouth)
        c.restore(); return
    if view == "ecu":
        c.save(); c.translate(x, y)
        _cockroach(c, 0, 0, s, "front", 1, 0, expr, legs, False, look, seed)
        _roach_mouth(c, 0, -10 * s, s * .9, mouth or "smile")
        c.restore(); return
    _cockroach(c, x, y, s, view, face, ang, expr, legs, flat, look, seed)
    if ant and view == "front":
        pass

def _wing_paths(s, open_=1.0):
    """the right-hand forewing and hindwing of the top view (wing root at the thorax), open_ squeezes them in x (the wing stroke)"""
    fw = [(4, -34), (40, -64), (86, -86), (110, -82), (118, -60), (104, -24), (76, -4), (40, -6), (8, -14)]
    hw = [(6, -16), (44, -6), (84, 4), (96, 30), (88, 60), (70, 78), (62, 102), (52, 80), (30, 66), (10, 30)]
    k = max(.06, open_); P = lambda pts: smooth([(x * s * k, y * s) for x, y in pts], k=.13)
    return P(fw), P(hw)
PEA_R, PEA_M, PEA_U = "#bc4226", "#2c1e1c", "#2e2422"                    # the PEACOCK butterfly: rust red, a dark smoky margin, a near-black underside
_WDULL = [0.0]                                                            # set by butterfly(dull=): the dead butterfly's faded colour
def _wc(h):
    d = _WDULL[0]; return C(hexmix(h, "#8a8078", .55 * d) if d else h)
def _eyespot(c, x, y, r, kind):
    """the peacock's four eyes. forewing: a yellow-cream crescent round a red-brown centre with violet-blue patches and white flecks;
    hindwing: a black centre full of blue flecks inside a grey-white ring and a dark outer ring"""
    if kind == "f":
        c.drawPath(oval(x, y, r * 1.15, r), fillp(_wc("#e6c87a"))); c.drawPath(oval(x + r * .1, y + r * .12, r * .82, r * .74), fillp(_wc("#7a2c24")))
        c.drawPath(oval(x + r * .25, y + r * .2, r * .46, r * .4), fillp(_wc("#6a6ad0"))); c.drawPath(oval(x - r * .3, y - r * .1, r * .3, r * .24), fillp(_wc("#4a5ac0")))
        for dx, dy in ((-.2, .3), (.4, -.2), (.1, .5)): c.drawCircle(x + dx * r, y + dy * r, r * .09, fillp(_wc("#f4f0e8")))
        c.drawPath(oval(x, y, r * 1.15, r), strokep(_wc("#3a2018"), r * .1))
    else:
        c.drawPath(oval(x, y, r * 1.1, r * 1.1), fillp(_wc("#2a2020"))); c.drawPath(oval(x, y, r * .9, r * .9), fillp(_wc("#c8c4c8")))
        c.drawPath(oval(x, y, r * .72, r * .72), fillp(_wc("#141014")))
        for dx, dy, rr in ((-.3, -.2, .2), (.2, .1, .24), (-.05, .35, .16), (.35, -.3, .13)): c.drawCircle(x + dx * r, y + dy * r, rr * r, fillp(_wc("#4a8ae8")))
def _wing_paint(c, path, s, kind, k=1.0, under=False, side=1):
    """pattern inside a wing (a peacock butterfly): rust red with a dark smoky margin and dark base hairs, a big eyespot (forewing near the tip,
    hindwing in the middle), cream bars on the forewing's leading edge; the underside (closed wings) near-black with fine wavy lines.
    The eyespot is placed from the wing's own bounds, so every view (top, front, fly, 3/4) shows it in the right place."""
    b = path.computeTightBounds(); far_x = b.right() if abs(b.right()) > abs(b.left()) else b.left(); w_, h_ = b.width(), b.height()
    c.save(); c.clipPath(path, doAntiAlias=True)
    if under:
        c.drawPath(path, fillp(_wc(PEA_U)))
        for j in range(9):                                                 # fine wavy bark lines
            y0 = b.top() + h_ * (j + .5) / 9; ink_line(c, [(b.left() + w_ * t / 6, y0 + math.sin(t * 1.7 + j) * 6 * s) for t in range(7)], 2 * s, _wc("#4a3a34"))
        c.drawPath(oval(b.centerX(), b.centerY(), w_ * .35, h_ * .2), fillp(_wc("#4a3a32"), 6))
    else:
        c.drawPath(path, fillp(_wc(PEA_R)))
        c.drawPath(oval(0, b.centerY(), w_ * .42, h_ * .5), fillp(_wc("#6a2a1e"), 18 * s))        # dark furry base by the body
        for a in range(-80, 100, 22):                                     # veins radiate from the root
            r = math.radians(a); c.drawLine(0, b.centerY(), side * 200 * s * k * math.cos(r), b.centerY() + 200 * s * math.sin(r), strokep(_wc("#7a2a1a"), 2.2 * s))
        c.drawPath(skia.Path(path), strokep(_wc(PEA_M), 30 * s))           # the smoky margin (half of it inside the clip)
        if kind == "f":
            ex, ey = b.left() + (far_x - b.left()) * .7 if far_x > 0 else b.right() + (far_x - b.right()) * .7, b.top() + h_ * .3
            for j in range(3):                                            # cream and black bars on the leading edge, before the eye
                bx = ex - (far_x - 0) * (.16 + j * .16); c.drawPath(oval(bx, b.top() + h_ * .08, w_ * .05, h_ * .1), fillp(_wc("#1e1616" if j % 2 else "#e8d8a8")))
            _eyespot(c, ex, ey, min(w_, h_) * .26, "f")
        else:
            ex, ey = b.left() + (far_x - b.left()) * .66 if far_x > 0 else b.right() + (far_x - b.right()) * .66, b.top() + h_ * .5
            _eyespot(c, ex, ey, min(w_, h_) * .24, "h")
    c.restore()
    c.drawPath(path, strokep(INKB, 3.4 * s))
def _bfly_body(c, s, ow, expr, look, prob=True, flat=False):
    ab = oval(0, 14 * s, 6 * s, 32 * s); c.drawPath(ab, fillp(C("#2a2430"))); c.drawPath(ab, strokep(INKB, ow * .7))
    for k in range(4): c.drawLine(-5 * s, (0 + k * 9) * s, 5 * s, (2 + k * 9) * s, strokep(C("#5a5060"), 1.8 * s))
    th = oval(0, -26 * s, 9 * s, 15 * s); c.drawPath(th, fillp(C("#3a3440"))); c.drawPath(th, strokep(INKB, ow * .7))
    c.drawPath(oval(-3 * s, -30 * s, 3 * s, 7 * s), fillp(C("#6a6074")))      # fuzz highlight
    hd = oval(0, -46 * s, 8.5 * s, 8 * s); c.drawPath(hd, fillp(C("#2a2430"))); c.drawPath(hd, strokep(INKB, ow * .7))
    for s_ in (-1, 1):
        ant = [(s_ * 3 * s, -52 * s), (s_ * 12 * s, -80 * s), (s_ * (30 if not flat else 22) * s, -104 * s)]; ink_line(c, ant, 3 * s, INKB)
        c.drawPath(oval(ant[-1][0], ant[-1][1], 4 * s, 5.4 * s), fillp(INKB))
    _ceyes(c, [(-5.5 * s, -48 * s), (5.5 * s, -48 * s)], s * .55, "shut" if flat else expr, look)
def butterfly(c, x, y, s=1.0, view="top", ang=0, open=1.0, expr="neutral", flat=False, face=1, look=(0, 0), seed=1, dull=None, turn=0.0, tilt=.62):
    """dull 0..1 fades the colours (default: 1 when flat, the dead butterfly). view "34": the front view turned (turn -1..1, the far wings
    foreshortened). view "top34": the top view seen from a high three-quarter (tilt = the squash, .5..1). Other views as below."""
    _WDULL[0] = (1.0 if flat else 0.0) if dull is None else dull
    if view == "top34":
        c.save(); c.translate(x, y); c.scale(1, tilt); butterfly(c, 0, 0, s, "top", ang, open, expr, flat, face, look, seed, _WDULL[0]); c.restore(); return
    if view == "34":
        c.save(); c.translate(x, y); butterfly(c, 0, 0, s, "front", 0, open, expr, flat, face, look, seed, _WDULL[0], turn=turn if turn else .5 * face); c.restore(); return
    _butterfly(c, x, y, s, view, ang, open, expr, flat, face, look, seed, turn)
    _WDULL[0] = 0.0
def _butterfly(c, x, y, s=1.0, view="top", ang=0, open=1.0, expr="neutral", flat=False, face=1, look=(0, 0), seed=1, turn=0.0):
    """A real PEACOCK butterfly (rust red, four eyespots, smoky margins; the underside near-black, so closed wings read dark),
    cartoon eyes only. view "top": wings open from above ((x, y) = thorax; open 0..1 folds them toward the body as in a wing beat).
    "side": resting on the floor with the wings closed upright (shows the underside), (x, y) = ground under the body, facing face.
    "front": at floor level facing us, wings up in a V. "fly": side-on in flight, wings up (open 1) or down (open 0).
    flat=True (top view): after the smack - wings flat and a little crumpled at one tip, eyes shut, antennae limp, a few blue scales; no gore."""
    ow = 3.4 * s
    c.save(); c.translate(x, y); c.rotate(ang)
    if view == "top":
        if not flat:
            for s_ in (-1, 1):                                            # six thin leg tips peeking out from under the thorax
                for j, (px, py) in enumerate(((14, -34), (16, -24), (14, -12))):
                    ink_line(c, [(s_ * 6 * s, py * s), (s_ * (px + 8) * s, (py - 6 + j * 6) * s)], 2.6 * s, INKB)
        for s_ in (-1, 1):
            c.save(); c.scale(s_, 1)
            fw, hw = _wing_paths(s, open)
            if flat and s_ > 0: fw = turned(fw, 6, 0, -20 * s)
            _wing_paint(c, hw, s, "h", max(.06, open)); _wing_paint(c, fw, s, "f", max(.06, open))
            c.restore()
        _bfly_body(c, s, ow, expr, look, flat=flat)
        if flat:
            rnd = random.Random(seed)
            for k in range(14):
                a = rnd.uniform(0, 6.28); r = rnd.uniform(130, 175) * s; c.drawCircle(r * math.cos(a), r * .8 * math.sin(a), rnd.uniform(2, 4) * s, fillp(C(rnd.choice(("#b8603a", "#8a7a70", "#5a6aa0")), 200)))
    elif view == "side":
        if face < 0: c.scale(-1, 1)
        c.drawPath(oval(0, 2 * s, 60 * s, 5 * s), fillp(C("#1a1020", 70), 3))
        for j, (hx, kx, fx) in enumerate(((10, 26, 34), (0, 4, 10), (-10, -24, -30))):     # far legs
            ink_line(c, [((hx + 4) * s, -36 * s), ((kx + 4) * s, -24 * s), ((fx + 6) * s, 0)], 2.4 * s, C("#4a4250"))
        # the closed wings stand up over the back: hindwing behind, forewing in front (underside colours)
        hw = smooth([(-4 * s, -40 * s), (-40 * s, -70 * s), (-62 * s, -110 * s), (-50 * s, -140 * s), (-10 * s, -126 * s), (10 * s, -70 * s)], k=.14)
        fw = smooth([(2 * s, -42 * s), (-20 * s, -90 * s), (-14 * s, -160 * s), (10 * s, -176 * s), (36 * s, -150 * s), (24 * s, -70 * s)], k=.14)
        c.save(); c.translate(0, 0)
        _wing_paint(c, hw, s * .9, "h", 1, under=True, side=-1); _wing_paint(c, fw, s * .9, "f", 1, under=True, side=1)
        c.restore()
        c.drawPath(minus(fw, moved(fw, -8 * s, 6 * s)), fillp(C("#1c1030", 40)))
        body = smooth([(-46 * s, -30 * s), (-20 * s, -38 * s), (20 * s, -42 * s), (34 * s, -40 * s), (30 * s, -30 * s), (-20 * s, -26 * s)], k=.2)
        c.drawPath(body, fillp(C("#2a2430"))); c.drawPath(body, strokep(INKB, ow * .7))
        hd = oval(40 * s, -40 * s, 9 * s, 9 * s); c.drawPath(hd, fillp(C("#2a2430"))); c.drawPath(hd, strokep(INKB, ow * .7))
        _ceyes(c, [(43 * s, -42 * s)], s * .6, expr, look)
        pb = smooth([(46 * s, -34 * s), (54 * s, -24 * s), (50 * s, -16 * s), (44 * s, -20 * s), (48 * s, -24 * s)], False); c.drawPath(pb, strokep(INKB, 2.4 * s))      # proboscis curl
        for s2 in (0, 1):
            ant = [(42 * s, -48 * s), (60 * s + s2 * 8 * s, -84 * s), (74 * s + s2 * 14 * s, -110 * s)]; ink_line(c, ant, 2.8 * s, INKB if s2 == 0 else C("#4a4250"))
            c.drawPath(oval(ant[-1][0], ant[-1][1], 3.8 * s, 5 * s), fillp(INKB))
        for j, (hx, kx, fx) in enumerate(((10, 26, 34), (0, 4, 10), (-10, -24, -30))):     # near legs
            ink_line(c, [(hx * s, -32 * s), (kx * s, -22 * s), (fx * s, 0)], 3 * s, INKB)
    elif view == "front":
        c.drawPath(oval(0, 2 * s, 70 * s, 6 * s), fillp(C("#1a1020", 70), 3))
        if open < .35:                                                    # wings closed upright over the back: a dark edge-on pair (the underside)
            for s_ in (-1, 1):
                cw = smooth([(s_ * 2 * s, -40 * s), (s_ * (14 + 30 * open) * s, -120 * s), (s_ * (10 + 30 * open) * s, -176 * s), (s_ * 2 * s, -160 * s)], k=.16)
                _wing_paint(c, cw, s * .7, "f", 1, under=True, side=s_)
        order = (-1, 1) if turn >= 0 else (1, -1)                          # the far side first
        for s_ in (order if open >= .35 else ()):
            far = (s_ < 0) == (turn >= 0) and turn != 0
            c.save(); c.translate(-turn * 14 * s, 0); c.scale(s_ * ((1 - .5 * abs(turn)) if far else (1 + .08 * abs(turn))) * (.4 + .6 * open), 1)
            fw = smooth([(4 * s, -40 * s), (30 * s, -100 * s), (60 * s, -160 * s), (110 * s, -168 * s), (112 * s, -120 * s), (60 * s, -50 * s)], k=.14)
            hw = smooth([(4 * s, -34 * s), (60 * s, -64 * s), (120 * s, -80 * s), (124 * s, -46 * s), (90 * s, -30 * s), (40 * s, -22 * s)], k=.14)
            _wing_paint(c, hw, s * .7, "h", 1); _wing_paint(c, fw, s * .7, "f", 1)
            for j, (kx, fx) in enumerate(((14, 26), (22, 40), (16, 50))):
                ink_line(c, [(4 * s, (-30 + j * 4) * s), (kx * s, -20 * s), (fx * s, 0)], 2.6 * s, INKB)
            c.restore()
        th = oval(0, -40 * s, 9 * s, 14 * s); c.drawPath(th, fillp(C("#3a3440"))); c.drawPath(th, strokep(INKB, ow * .7))
        hd = oval(0, -60 * s, 12 * s, 11 * s); c.drawPath(hd, fillp(C("#2a2430"))); c.drawPath(hd, strokep(INKB, ow * .7))
        for s_ in (-1, 1):
            ant = [(s_ * 5 * s, -68 * s), (s_ * 18 * s, -100 * s), (s_ * 34 * s, -126 * s)]; ink_line(c, ant, 3 * s, INKB); c.drawPath(oval(ant[-1][0], ant[-1][1], 4.4 * s, 5.4 * s), fillp(INKB))
        pb = smooth([(0, -52 * s), (2 * s, -42 * s), (6 * s, -40 * s), (6 * s, -46 * s)], False); c.drawPath(pb, strokep(INKB, 2.4 * s))
        _ceyes(c, [(-6 * s, -62 * s), (6 * s, -62 * s)], s * .66, expr, look)
    elif view == "fly":
        if face < 0: c.scale(-1, 1)
        up = open
        for far, sh_ in ((True, .78), (False, 1.0)):
            c.save()
            c.scale(1, (1 if up > .5 else -1) * (abs(up - .5) * 2 * .8 + .2) * sh_)
            fw = smooth([(4 * s, -6 * s), (-10 * s, -60 * s), (10 * s, -110 * s), (50 * s, -100 * s), (40 * s, -40 * s), (20 * s, -6 * s)], k=.14)
            hw = smooth([(-4 * s, -4 * s), (-40 * s, -40 * s), (-60 * s, -80 * s), (-30 * s, -86 * s), (0, -40 * s)], k=.14)
            if far: c.translate(10 * s, 0)
            _wing_paint(c, hw, s * .8, "h", 1, side=-1); _wing_paint(c, fw, s * .8, "f", 1, side=1)
            if far: c.drawPath(union(fw, hw), fillp(C("#1c1030", 60)))
            c.restore()
            if far:
                body = smooth([(-40 * s, 4 * s), (0, -4 * s), (30 * s, -2 * s), (26 * s, 8 * s), (-20 * s, 10 * s)], k=.2); c.drawPath(body, fillp(C("#2a2430"))); c.drawPath(body, strokep(INKB, ow * .7))
                hd = oval(38 * s, -2 * s, 8 * s, 8 * s); c.drawPath(hd, fillp(C("#2a2430"))); c.drawPath(hd, strokep(INKB, ow * .7))
                _ceyes(c, [(41 * s, -4 * s)], s * .55, expr, look)
                ant = [(40 * s, -8 * s), (60 * s, -40 * s), (74 * s, -56 * s)]; ink_line(c, ant, 2.6 * s, INKB); c.drawPath(oval(74 * s, -56 * s, 3.6 * s, 4.8 * s), fillp(INKB))
                for j in range(3): ink_line(c, [((10 - j * 10) * s, 6 * s), ((14 - j * 12) * s, 22 * s), ((8 - j * 14) * s, 30 * s)], 2.2 * s, INKB)
    c.restore()

def finish(buf, light=(0.4, -1.0), rim_dir=None, rim_col="#ffe2b0", sat=.86, shade=.16, rim_w=(2, 6)):
    """the Historically rendering on any layer: warm brown line, muted colour, soft painted shade, a thin hard rim toward the light"""
    K.warm_ink(buf); K.mute(buf, sat); K.paint_shade(buf, light, shade, r=30)
    if rim_dir is not None: K.big_rim(buf, rim_dir, rim_col, rim_w, .9)
    return buf
def insect_layer(fn, *a, light=(0.4, -1.0), rim_dir=(0.4, 1), rim_col="#ffe6c0", w=W, h=H, **kw):
    """an insect (or the sneaker) drawn on its own layer and finished"""
    buf = layer(lambda c: fn(c, *a, **kw), w, h); return finish(buf, light, rim_dir, rim_col, rim_w=(2, 5))
def fig(who, x, y, s, light=(0.4, -1.0), rim_dir=None, rim_col="#ffe2b0", sat=.84, shade=.2, w=None, h=None, **kw):
    """a cast member finished in the Historically look (thin warm line, muted, soft shade) with an optional thin rim on the light side.
    rim_dir: the vector toward the rim light (deadlife.rim convention: the band goes on the side AWAY from it; pass the light's opposite)."""
    K.thin_lines(.42)
    kw.setdefault("ground", False)
    if w or h:
        buf = layer(lambda c: M.actor(c, who, x, y, s, **kw), w or W, h or H)
    else:
        buf = layer(lambda c: M.actor(c, who, x, y, s, **kw))
    K.warm_ink(buf); K.mute(buf, sat); K.paint_shade(buf, light, shade)
    if rim_dir is not None: K.big_rim(buf, rim_dir, rim_col, (3, 8), .95)
    return buf

# ============================================================ the dog (a real terrier on four legs; never upright with arms)
DOG_W, DOG_T, DOG_TD, DOG_N = "#f2ece0", "#c8864a", "#8a5430", "#2a2224"
def _dleg(c, pts, w, col=DOG_W, ow=3.6, s=1.0, paw=True):
    _tube(c, pts, w * s, w * .8 * s, col, ow * .6 * s)
    if paw:
        x, y = pts[-1]; p = oval(x + 6 * s, y - 8 * s, w * .8 * s, 9 * s); c.drawPath(p, fillp(C(col))); c.drawPath(p, strokep(INKB, ow * .8 * s))
        for k in (-1, 1): ink_line(c, [(x + 6 * s + k * 5 * s, y - 10 * s), (x + 6 * s + k * 5 * s, y - 2 * s)], 2 * s, INKB)
def _dog_eyes(c, pts, s, expr, look=(0, 0)):
    for (x, y) in pts:
        if expr in ("shut", "sad_shut", "happy"):
            ink_line(c, ([(x - 8 * s, y + 2 * s), (x, y - 5 * s), (x + 8 * s, y + 2 * s)] if expr == "happy" else [(x - 8 * s, y), (x + 8 * s, y + 2 * s)]), 3.4 * s, INKB)
        else:
            c.drawPath(oval(x + look[0] * s, y + look[1] * s, 6.5 * s, 9 * s), fillp(INKB)); c.drawCircle(x + look[0] * s - 2 * s, y + look[1] * s - 4 * s, 2.2 * s, fillp(C("#ffffff")))
def _dog_head_side(c, hx, hy, s, expr, ears, tilt=0, look=(0, 0)):
    """the head in profile facing right: a round skull, a squared muzzle with a wiry beard, a black nose, one ear up (the far one) and one
    floppy (the near one); ears "flat" lays both back along the skull (sad / scared)"""
    ow = 3.6 * s
    c.save(); c.translate(hx, hy); c.rotate(tilt)
    if ears == "flat": fe = smooth([(-10 * s, -38 * s), (-60 * s, -30 * s), (-74 * s, -14 * s), (-30 * s, -20 * s)], k=.2)
    else: fe = smooth([(-14 * s, -36 * s), (-20 * s, -86 * s), (6 * s, -60 * s), (12 * s, -38 * s)], k=.15)
    c.drawPath(fe, fillp(C(DOG_TD))); c.drawPath(fe, strokep(INKB, ow))
    sk = oval(0, 0, 46 * s, 42 * s); mz = smooth([(10 * s, -16 * s), (70 * s, -12 * s), (80 * s, 6 * s), (72 * s, 26 * s), (24 * s, 30 * s)], k=.18)
    hd = union(sk, mz); c.drawPath(hd, fillp(C(DOG_W)))
    c.save(); c.clipPath(hd, doAntiAlias=True)
    c.drawPath(oval(-12 * s, -14 * s, 40 * s, 34 * s), fillp(C(DOG_T)))     # the tan patch over the eye and ear
    c.drawPath(minus(hd, moved(hd, 10 * s, -10 * s)), fillp(C("#1c1030", 40)))
    c.restore(); c.drawPath(hd, strokep(INKB, ow))
    bd = smooth([(30 * s, 22 * s), (50 * s, 44 * s), (60 * s, 34 * s), (72 * s, 42 * s), (76 * s, 22 * s)], k=.2); c.drawPath(bd, fillp(C(DOG_W))); c.drawPath(bd, strokep(INKB, ow * .8))   # the wiry beard
    c.drawPath(oval(80 * s, -2 * s, 10 * s, 9 * s), fillp(C(DOG_N))); c.drawCircle(78 * s, -5 * s, 2.6 * s, fillp(C("#ffffff")))
    if expr in ("happy", "pant"):
        tg = smooth([(58 * s, 26 * s), (66 * s, 52 * s), (76 * s, 50 * s), (74 * s, 26 * s)], k=.3); c.drawPath(tg, fillp(C("#e07a86"))); c.drawPath(tg, strokep(INKB, 2.6 * s))
    ink_line(c, [(52 * s, 24 * s), (72 * s, 22 * s)], 2.6 * s, INKB)
    _dog_eyes(c, [(22 * s, -10 * s)], s, "happy" if expr == "happy" else ("shut" if expr in ("sad", "shut") else "open"), look)
    br = [(10 * s, -24 * s), (22 * s, -30 * s), (34 * s, -26 * s)] if expr != "confused" else [(10 * s, -30 * s), (22 * s, -38 * s), (34 * s, -36 * s)]
    if expr in ("sad", "scared"): br = [(10 * s, -30 * s), (22 * s, -26 * s), (34 * s, -20 * s)]
    ink_line(c, br, 5 * s, C("#e8e0d0")); ink_line(c, br, 2 * s, INKB)                 # the wiry brow tuft
    if ears != "flat":
        ne = smooth([(-6 * s, -36 * s), (20 * s, -48 * s), (34 * s, -36 * s), (26 * s, -16 * s), (14 * s, -28 * s)], k=.2)       # the floppy ear folds forward
    else: ne = smooth([(-4 * s, -34 * s), (-50 * s, -26 * s), (-62 * s, -10 * s), (-20 * s, -14 * s)], k=.2)
    c.drawPath(ne, fillp(C(DOG_T))); c.drawPath(minus(ne, moved(ne, -4 * s, -6 * s)), fillp(C(DOG_TD))); c.drawPath(ne, strokep(INKB, ow))
    c.restore()
def _dog_head_front(c, hx, hy, s, expr, ears, tilt=0, look=(0, 0), turn=0.0):
    """the head facing us: round skull with the tan patches over both ears, a white blaze, a muzzle with a beard, the nose; the LEFT ear (our
    right) flops, the other stands; turn -1..1 slides the face toward one side (a three-quarter)"""
    ow = 3.6 * s; fx = turn * 22 * s
    c.save(); c.translate(hx, hy); c.rotate(tilt)
    for s_ in (-1, 1):
        flop = s_ > 0
        if ears == "flat": e = smooth([(s_ * 30 * s, -34 * s), (s_ * 74 * s, -24 * s), (s_ * 80 * s, -4 * s), (s_ * 40 * s, -16 * s)], k=.2)
        elif flop: e = smooth([(s_ * 22 * s, -40 * s), (s_ * 54 * s, -52 * s), (s_ * 66 * s, -30 * s), (s_ * 58 * s, -8 * s), (s_ * 40 * s, -24 * s)], k=.2)
        else: e = smooth([(s_ * 18 * s, -38 * s), (s_ * 36 * s, -96 * s), (s_ * 58 * s, -40 * s)], k=.12)
        c.drawPath(e, fillp(C(DOG_T))); c.drawPath(minus(e, moved(e, -s_ * 4 * s, -6 * s)), fillp(C(DOG_TD))); c.drawPath(e, strokep(INKB, ow))
    sk = oval(0, 0, 54 * s, 48 * s); c.drawPath(sk, fillp(C(DOG_W)))
    c.save(); c.clipPath(sk, doAntiAlias=True)
    for s_ in (-1, 1): c.drawPath(oval(s_ * 36 * s + fx * .5, -20 * s, 34 * s, 34 * s), fillp(C(DOG_T)))
    c.drawPath(minus(sk, moved(sk, 10 * s, -10 * s)), fillp(C("#1c1030", 40)))
    c.restore(); c.drawPath(sk, strokep(INKB, ow))
    mz = oval(fx, 22 * s, 30 * s, 22 * s); c.drawPath(mz, fillp(C(DOG_W))); c.drawPath(mz, strokep(INKB, ow * .8))
    bd = smooth([(fx - 26 * s, 30 * s), (fx - 18 * s, 56 * s), (fx, 62 * s), (fx + 18 * s, 56 * s), (fx + 26 * s, 30 * s)], k=.2); c.drawPath(bd, fillp(C(DOG_W))); c.drawPath(bd, strokep(INKB, ow * .8))
    c.drawPath(oval(fx, 10 * s, 12 * s, 9 * s), fillp(C(DOG_N))); c.drawCircle(fx - 3 * s, 7 * s, 2.6 * s, fillp(C("#ffffff")))
    ink_line(c, [(fx, 18 * s), (fx, 28 * s)], 2.6 * s, INKB); c.drawPath(smooth([(fx - 12 * s, 30 * s), (fx, 28 * s), (fx + 12 * s, 30 * s)], False), strokep(INKB, 2.6 * s))
    if expr in ("happy", "pant"):
        tg = smooth([(fx - 8 * s, 32 * s), (fx - 8 * s, 52 * s), (fx + 8 * s, 52 * s), (fx + 8 * s, 32 * s)], k=.3); c.drawPath(tg, fillp(C("#e07a86"))); c.drawPath(tg, strokep(INKB, 2.6 * s))
    ex = (-20 * s + fx, 20 * s + fx)
    _dog_eyes(c, [(ex[0], -10 * s), (ex[1], -10 * s)], s, "happy" if expr == "happy" else ("shut" if expr in ("sad", "shut") else "open"), look)
    for k, s_ in enumerate((-1, 1)):
        if expr == "confused": br = [(ex[k] - 10 * s, -26 * s - (8 * s if s_ > 0 else 0)), (ex[k] + 10 * s, -28 * s - (10 * s if s_ > 0 else -4 * s))]
        elif expr in ("sad", "scared"): br = [(ex[k] - s_ * 10 * s, -22 * s), (ex[k] + s_ * 10 * s, -30 * s)]
        else: br = [(ex[k] - 10 * s, -26 * s), (ex[k] + 10 * s, -26 * s)]
        ink_line(c, br, 6 * s, C("#e8e0d0")); ink_line(c, br, 2.2 * s, INKB)
    c.restore()
def dog(c, x, y, s=1.0, view="side", pose="stand", face=1, expr="neutral", ears=None, tail=0.0, tilt=0, look=(0, 0), turn=0.0, shadow=True):
    """THE FAMILY DOG: a small wire-haired terrier, white with tan patches over the ears and one on the back, ONE FLOPPY EAR, a beard, a stubby tail.
    A real dog: four legs, paws, no hands. (x, y) = the ground under the middle of the dog (held: the middle of its chest).
    view "side" (profile facing face) with pose "stand" | "sit" | "lie" (lying flat, chin on the paws) | "walk";
         "front" (facing us) with pose "sit" | "stand" | "held" (carried in someone's arms: front legs over the arm, hind legs dangling);
         "34" = front with turn (default .5 * face); "top" (from directly above, standing; for the top-down family shot).
    expr "neutral" | "happy" (eyes shut in a smile, tongue) | "pant" | "confused" (one brow up; pair with tilt=12) | "sad" | "scared" | "shut";
    ears None (by mood) | "up" | "flat"; tail 0..1 = the wag phase (two drawings: 0 and .5). s = 1: about 250 units to the top of the head."""
    ow = 3.6 * s; ears = ears or ("flat" if expr in ("sad", "scared") or pose == "lie" else "up")
    wag = math.sin(tail * 2 * math.pi) * 26
    c.save(); c.translate(x, y)
    if view == "34": view, turn = "front", (turn or .5 * face)
    if view == "side":
        if face < 0: c.scale(-1, 1)
        if shadow: c.drawPath(oval(0, 2 * s, 150 * s, 12 * s), fillp(C("#1a1020", 90), 4))
        far = hexmix(DOG_W, "#8a8094", .35)
        if pose in ("stand", "walk"):
            ph = .4 if pose == "walk" else 0
            _dleg(c, [(70 * s, -96 * s), (84 * s + ph * 20 * s, -50 * s), (84 * s + ph * 30 * s, 0)], 20, far, s=s); _dleg(c, [(-76 * s, -100 * s), (-104 * s, -60 * s), (-88 * s - ph * 20 * s, 0)], 22, far, s=s)
            tl = [(-108 * s, -150 * s), (-126 * s - wag * .3 * s, -190 * s), (-122 * s - wag * s, -226 * s)]; _tube(c, tl, 14 * s, 8 * s, DOG_W, ow * .6)
            body = smooth([(-120 * s, -150 * s), (-100 * s, -170 * s), (40 * s, -170 * s), (96 * s, -190 * s), (110 * s, -140 * s), (90 * s, -96 * s), (40 * s, -86 * s), (-60 * s, -86 * s), (-116 * s, -104 * s)], k=.16)
            c.drawPath(body, fillp(C(DOG_W))); c.save(); c.clipPath(body, doAntiAlias=True); c.drawPath(oval(-30 * s, -170 * s, 50 * s, 26 * s), fillp(C(DOG_T))); c.drawPath(minus(body, moved(body, 0, -14 * s)), fillp(C("#1c1030", 40))); c.restore(); c.drawPath(body, strokep(INKB, ow))
            for k in range(5): ink_line(c, [((-80 + k * 30) * s, -96 * s), ((-76 + k * 30) * s, -84 * s)], 2.6 * s, INKB)      # wiry belly fringe
            _dleg(c, [(66 * s, -110 * s), (70 * s - ph * 20 * s, -50 * s), (72 * s - ph * 26 * s, 0)], 22, s=s); _dleg(c, [(-70 * s, -110 * s), (-60 * s, -56 * s), (-80 * s + ph * 20 * s, 0)], 24, s=s)
            _dog_head_side(c, 120 * s, -214 * s, s, expr, ears, tilt, look)
        elif pose == "sit":
            _dleg(c, [(46 * s, -120 * s), (54 * s, -60 * s), (56 * s, 0)], 20, far, s=s)
            tl = [(-62 * s, -20 * s), (-100 * s - wag * .4 * s, -14 * s), (-126 * s - wag * .6 * s, -30 * s)]; _tube(c, tl, 14 * s, 8 * s, DOG_W, ow * .6)
            body = smooth([(-70 * s, -10 * s), (-76 * s, -70 * s), (-30 * s, -160 * s), (30 * s, -210 * s), (80 * s, -196 * s), (76 * s, -130 * s), (50 * s, -60 * s), (20 * s, -6 * s)], k=.18)
            c.drawPath(body, fillp(C(DOG_W))); c.save(); c.clipPath(body, doAntiAlias=True); c.drawPath(oval(-40 * s, -110 * s, 40 * s, 30 * s), fillp(C(DOG_T))); c.drawPath(minus(body, moved(body, 12 * s, -6 * s)), fillp(C("#1c1030", 40))); c.restore(); c.drawPath(body, strokep(INKB, ow))
            th = oval(-30 * s, -44 * s, 50 * s, 40 * s); c.drawPath(th, fillp(C(DOG_W))); c.drawPath(th, strokep(INKB, ow))                       # the haunch
            _dleg(c, [(-10 * s, -20 * s), (24 * s, -6 * s)], 18, s=s)
            _dleg(c, [(60 * s, -130 * s), (64 * s, -64 * s), (66 * s, 0)], 22, s=s)
            _dog_head_side(c, 86 * s, -240 * s, s, expr, ears, tilt, look)
        else:                                                             # lie: flat on the floor, chin on the front paws
            tl = [(-120 * s, -30 * s), (-150 * s, -24 * s - wag * .2 * s), (-176 * s, -20 * s)]; _tube(c, tl, 14 * s, 8 * s, DOG_W, ow * .6)
            body = smooth([(-130 * s, -10 * s), (-126 * s, -60 * s), (-60 * s, -84 * s), (40 * s, -84 * s), (80 * s, -60 * s), (80 * s, -10 * s)], k=.18)
            c.drawPath(body, fillp(C(DOG_W))); c.save(); c.clipPath(body, doAntiAlias=True); c.drawPath(oval(-40 * s, -84 * s, 50 * s, 24 * s), fillp(C(DOG_T))); c.drawPath(minus(body, moved(body, 0, -12 * s)), fillp(C("#1c1030", 40))); c.restore(); c.drawPath(body, strokep(INKB, ow))
            th = oval(-90 * s, -36 * s, 42 * s, 30 * s); c.drawPath(th, fillp(C(DOG_W))); c.drawPath(th, strokep(INKB, ow))
            _dleg(c, [(-80 * s, -8 * s), (-40 * s, -4 * s)], 16, s=s)
            _dleg(c, [(50 * s, -20 * s), (150 * s, -8 * s)], 18, s=s)
            _dog_head_side(c, 120 * s, -54 * s, s, expr, "flat" if ears == "flat" else ears, tilt + 6, look)
    elif view == "front":
        if pose == "held":                                                # carried: chest up, front paws over the arm, the hind legs and tail hanging
            for s_ in (-1, 1): _dleg(c, [(s_ * 30 * s, 60 * s), (s_ * 34 * s, 130 * s), (s_ * 30 * s, 170 * s)], 20, s=s)
            tl = [(0, 120 * s), (wag * .5 * s, 170 * s), (wag * s, 200 * s)]; _tube(c, tl, 12 * s, 7 * s, DOG_W, ow * .6)
            body = smooth([(-56 * s, -30 * s), (-60 * s, 60 * s), (-34 * s, 130 * s), (34 * s, 130 * s), (60 * s, 60 * s), (56 * s, -30 * s)], k=.18)
            c.drawPath(body, fillp(C(DOG_W))); c.drawPath(minus(body, moved(body, 10 * s, -8 * s)), fillp(C("#1c1030", 40))); c.drawPath(body, strokep(INKB, ow))
            for s_ in (-1, 1): _dleg(c, [(s_ * 40 * s, -10 * s), (s_ * 60 * s, 30 * s), (s_ * 64 * s, 60 * s)], 18, s=s)
            _dog_head_front(c, 0, -70 * s, s, expr, ears, tilt, look, turn)
        else:
            if shadow: c.drawPath(oval(0, 2 * s, 90 * s, 12 * s), fillp(C("#1a1020", 90), 4))
            sit = pose == "sit"
            if sit:
                for s_ in (-1, 1):
                    th = oval(s_ * 46 * s, -36 * s, 34 * s, 36 * s); c.drawPath(th, fillp(C(DOG_W))); c.drawPath(th, strokep(INKB, ow))
                    hp = oval(s_ * 70 * s, -8 * s, 22 * s, 10 * s); c.drawPath(hp, fillp(C(DOG_W))); c.drawPath(hp, strokep(INKB, ow * .8))
                tl = [(30 * s, -20 * s), (90 * s + wag * s, -40 * s), (110 * s + wag * 1.4 * s, -70 * s)]; _tube(c, tl, 12 * s, 7 * s, DOG_W, ow * .6)
            else:
                for s_ in (-1, 1): _dleg(c, [(s_ * 40 * s, -90 * s), (s_ * 42 * s, -40 * s), (s_ * 40 * s, 0)], 20, hexmix(DOG_W, "#8a8094", .35), s=s)
            body = smooth([(-50 * s, -40 * s), (-56 * s, -130 * s), (-30 * s, -180 * s), (30 * s, -180 * s), (56 * s, -130 * s), (50 * s, -40 * s)], k=.2) if sit else oval(0, -120 * s, 56 * s, 50 * s)
            c.drawPath(body, fillp(C(DOG_W))); c.drawPath(minus(body, moved(body, 10 * s, -8 * s)), fillp(C("#1c1030", 40))); c.drawPath(body, strokep(INKB, ow))
            c.drawPath(smooth([(-20 * s, -150 * s), (0, -110 * s), (20 * s, -150 * s)], False), strokep(C("#e0d8c8"), 6 * s))      # chest tuft
            for s_ in (-1, 1): _dleg(c, [(s_ * 22 * s, -120 * s), (s_ * 22 * s, -60 * s), (s_ * 20 * s, 0)], 20, s=s)
            _dog_head_front(c, turn * 10 * s, (-218 if sit else -190) * s, s, expr, ears, tilt, look, turn)
    elif view == "top":
        if shadow: c.drawPath(oval(10 * s, 10 * s, 70 * s, 140 * s), fillp(C("#1a1020", 80), 6))
        for (lx, ly) in ((-44, -60), (44, -60), (-44, 70), (44, 70)): p = oval(lx * s, ly * s, 14 * s, 18 * s); c.drawPath(p, fillp(C(DOG_W))); c.drawPath(p, strokep(INKB, ow * .8))
        tl = [(0, 110 * s), (wag * .4 * s, 140 * s), (wag * s, 160 * s)]; _tube(c, tl, 12 * s, 7 * s, DOG_W, ow * .6)
        body = oval(0, 10 * s, 50 * s, 110 * s); c.drawPath(body, fillp(C(DOG_W))); c.drawPath(oval(0, 30 * s, 30 * s, 34 * s), fillp(C(DOG_T))); c.drawPath(body, strokep(INKB, ow))
        hd = oval(0, -112 * s, 38 * s, 40 * s); c.drawPath(hd, fillp(C(DOG_W))); c.drawPath(hd, strokep(INKB, ow))
        mz = oval(0, -150 * s, 18 * s, 22 * s); c.drawPath(mz, fillp(C(DOG_W))); c.drawPath(mz, strokep(INKB, ow * .8)); c.drawPath(oval(0, -166 * s, 8 * s, 6 * s), fillp(C(DOG_N)))
        for s_ in (-1, 1):
            e = oval(s_ * 36 * s, -116 * s, 14 * s, 22 * s) if s_ > 0 else poly([(-20 * s, -126 * s), (-50 * s, -140 * s), (-36 * s, -104 * s)])
            c.drawPath(e, fillp(C(DOG_T))); c.drawPath(e, strokep(INKB, ow * .8))
    c.restore()
