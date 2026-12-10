"""The Great Emu War, Artist B's drawings (shots 25-49): the new full drawings, props and places of half B of artist_requests.md.
Imports the story kit (emuwar.py, Artist A's) and never edits it. Everything here is drawn in the kit's line, colour and light.

Big changes are their own drawings (never the rig bent): gunner_airborne(), pm_paper(), interjector(), prone_toss(), pearce_high(), meredith_desk().
Places (views of the story's places, drawn tall for 9:16): sunset_stubble(), chamber_gallery(), chamber_floor(), chamber_bench(), chamber_board(),
office_1950s(), office_window(), desk_top(), office_red(), defence_wall(), counter_across(), counter_door()."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import skia
import doodle
from doodle import *
from places import *
import mithridates as M
import emuwar as E
from emuwar import (KHAKI, KHAKI_D, KHAKI_L, LEATHER, LEATHER_D, BRASS, WHEAT, WHEAT_D, STUBBLE, SOIL, SKY_T, SKY_B, SCRUB, STEEL, STEEL_D, WOOD, WOOD_D,
                    BUFF, BUFF_D, TELE_RED, GREEN_LEATHER, GREEN_LEATHER_D, OAK, OAK_D, EMU, hexmix, _taper, _flip, _unflip)
import gags

# ------------------------------------------------------------ extra arm poses and faces (added to the kit's tables at run time; mithridates.py is not edited)
def _extra_poses(o):
    return {
        "eb_big": dict(a=((o + 26, 56), (o + 54, 30), "open"), b=((-o - 26, 56), (-o - 54, 30), "open"), head_rot=4),          # "it was THIS big": hands wide, palms in
        "eb_spread0": dict(a=((o + 6, 70), (o - 40, 92), "open"), b=((-o - 6, 72), (-o + 40, 94), "open")),                      # hands loose at the belly, about to spread
        "eb_hang": dict(a=((o + 40, -40), (o + 34, -210), "grip"), b=((-o - 40, -40), (-o - 34, -208), "grip")),                   # both hands up holding a board's lower corners
        "eb_cup": dict(a=((o + 34, 24), (40, -46), "open"), b=((-o + 10, 70), (30, 120), "open"), head_rot=-4),                    # a hand cupped at the mouth, calling out
        "eb_hug": dict(a=((o + 34, 50), (o - 26, 96), "open"), b=((-o - 34, 52), (-o + 26, 98), "open")),                         # both arms round a load held in front (the drum stack)
        "eb_desk": dict(a=((o + 10, 110), (o + 70, 190), "open"), b=((-o - 6, 112), (-o + 30, 196), "fist")),                     # seated, both hands resting on the desk top
        "eb_under": dict(a=((o + 4, 90), (o + 10, 168), "fist"), b=((-o - 6, 70), (-o + 20, 120), "grip")),                       # back view: a report clamped under the arm
        "eb_take": dict(a=((o + 20, 96), (o + 110, 196), "grip"), b=((-o, 84), (-o - 6, 158), "fist")),                           # the clerk reaches down to the letter on the counter
        "eb_spike": dict(a=((o + 30, 80), (o + 60, 186), "grip"), b=((-o, 84), (-o - 6, 158), "fist")),                           # and pushes it down onto the spike
        "eb_fling": dict(a=((96, -6), (176, -96), "open"), b=((-104, -2), (-186, -84), "open"), head_rot=-6),                    # thrown in the air: both arms up and open
        "eb_paper": dict(a=((o, 60), (40, 40), "grip"), b=((-o, 60), (-40, 40), "grip"), head_rot=4),                              # a newspaper held up at the chest
        "eb_face": dict(a=((o + 10, 40), (40, -20), "grip"), b=((-o - 10, 40), (-40, -20), "grip")),                                # the paper lifted over the face
        "eb_cup2": dict(a=((o + 30, 8), (34, -60), "open"), b=((-o + 10, 70), (30, 120), "open"), head_rot=-8),                   # calling louder: the cupped hand higher, head back
        # the Choreographer's pose names (beats.json) for half B
        "spread": dict(a=((o + 26, 56), (o + 54, 30), "open"), b=((-o - 26, 56), (-o - 54, 30), "open"), head_rot=4),
        "read_low": dict(a=((o, 96), (44, 150), "grip"), b=((-o, 96), (-44, 150), "grip"), head_rot=2),
        "point_jab": dict(a=((o + 26, 6), (o + 112, -26), "point"), b=((-o, 84), (-o - 6, 158), "fist"), rot=4),
        "up2": dict(a=((o + 30, 8), (34, -60), "open"), b=((-o + 10, 70), (30, 120), "open"), head_rot=-8),
        "spike": dict(a=((o + 30, 80), (o + 60, 160), "grip"), b=((-o, 84), (-o - 6, 158), "fist")),
        "read_spike": dict(a=((o + 30, 80), (o + 60, 160), "grip"), b=((-o, 60), (-40, 30), "grip"), head_rot=4),
        "read1": dict(a=((o + 20, 96), (o + 40, 150), "open"), b=((-o, 60), (-40, 30), "grip"), head_rot=4),     # the clerk reading: paper up in one hand, the other on the counter
    }
if not getattr(M, "_eb_added", False):
    _kp = M._poses
    def _poses_eb(o, _k=_kp):
        P = _k(o); P.update(_extra_poses(o)); return P
    M._poses = _poses_eb; M._eb_added = True
    M.EXPR.setdefault("eb_wince", dict(eyes="closed", brows="sad", mouth="grit"))
    M.EXPR.setdefault("eb_flat", dict(eyes="half", brows="flat", mouth="flat"))
    M.EXPR.setdefault("eb_call", dict(eyes="half", brows="up", mouth="shout"))
    M.EXPR.setdefault("eb_pleased", dict(eyes="happy", brows="up", mouth="smirk"))
    M.EXPR.setdefault("eb_look_up", dict(eyes="up", brows="sad", mouth="flat"))
    for k_, v_ in (("unimpressed", dict(eyes="half", brows="flat", mouth="flat")), ("flat", dict(eyes="half", brows="flat", mouth="flat")),
                   ("bored", dict(eyes="half", brows="sad", mouth="flat")), ("wince", dict(eyes="closed", brows="sad", mouth="grit")),
                   ("laugh", dict(eyes="happy", brows="up", mouth="grin"))):
        M.EXPR.setdefault(k_, v_)

# ------------------------------------------------------------ cast added for half B
def _meredith_old(view, d):
    """Meredith in the 1950s: a civilian three-piece in brown tweed, the clipped moustache gone grey, the hair grey and receding, no cap"""
    return M.S(dict(hair="bald_sides", hair_col="grey", marks=("tash_grey", "wrinkles"), seed=2, brow_w=1.15),
               dict(build="mid", robe=False, skirt=True, length=462, cloth="#7a5e44", legs="#7a5e44", shoe="shoe", shoes="#3a2a20",
                    clothing=[creases, E.lapel_suit(tie_col="#5a3a2e", lapel="#6a503a")]), dict(cuff="#f2efe6"), scale=1.0)
def _trilby(color="#a88a62", band="#4a3a2a"):
    """a 1950s reporter's trilby: a pinched, creased crown and a short snap brim"""
    def f(g, yaw=0, back=False):
        s = -yaw * .25
        g.part(smooth([(-150 + s, -62), (-110 + s, -82), (0 + s, -88), (110 + s, -82), (150 + s, -62), (120 + s, -50), (0 + s, -52), (-120 + s, -50)], k=.15), C(color), shade_of(color, .6), amount=10)
        g.part(smooth([(-84 + s, -76), (-90 + s * .4, -136), (-50, -168), (0, -150), (50, -168), (90 + s * .4, -136), (84 + s, -76)], k=.16), C(color), shade_of(color, .6), amount=16,
               after=lambda c: (c.drawRect(skia.Rect.MakeLTRB(-90 + s, -104, 90 + s, -80), fillp(C(band))), ink_line(c, [(s * .3, -150), (s * .5, -116)], 4, shade_of(color, .45))))
    return f
def _reporter(view, d):
    return M.S(dict(hat=_trilby(), hair="short", hair_col="brown", seed=5), dict(build="mid", robe=False, skirt=True, length=450, cloth="#b39a74", legs="#6a5a48", shoe="shoe",
               clothing=[creases]), {}, scale=1.0)
M.CAST.update({"meredith_old": _meredith_old, "reporter": _reporter}); E.CAST.update({"meredith_old": _meredith_old, "reporter": _reporter})

def lit_from(lx, ly): doodle.LIGHT[0] = (lx, ly)

# ------------------------------------------------------------ small things
def font(name, size): return skia.Font(face(name), size)
def chalk_text(c, s, x, y, size, col="#f4efe2", fname="ROCKEB.TTF", align="c", seed=1, alpha=255):
    """chalk lettering on a board: the letters drawn three times with a small jitter and a dusty edge (period hand lettering, not a font look)"""
    f = font(fname, size); w = f.measureText(s); x0 = x - w / 2 if align == "c" else x
    r = random.Random(seed)
    for k in range(3): c.drawString(s, x0 + r.uniform(-1.6, 1.6), y + r.uniform(-1.6, 1.6), f, fillp(C(col, int(alpha * (.45 if k else .9)))))
    return w

def tank_path(s=1.0):
    """a 1930s Vickers Medium tank in side view, as one silhouette (local units: ground y = 0, gun pointing to -x): long track run with mud chutes,
    a tall box hull, sloped front plate, a round-backed turret with the gun forward and a bevelled cupola"""
    trk = smooth([(-300, -26), (-326, -72), (-300, -128), (300, -128), (330, -74), (306, -22), (260, 0), (-262, 0)], k=.12)
    hull = poly([(-250, -128), (-292, -168), (-250, -262), (230, -262), (296, -214), (300, -128)])
    tur = smooth([(-120, -258), (-112, -330), (-60, -360), (60, -360), (110, -330), (120, -258)], k=.12)
    cup = smooth([(-10, -356), (-4, -390), (40, -398), (70, -386), (74, -356)], k=.12)
    gun = union(rect(-330, -330, -100, -314, 6), rect(-344, -334, -324, -310, 3))
    p = union(trk, hull, tur, cup, gun, rect(-300, -150, 302, -120))
    m = skia.Matrix(); m.setScale(s, s); p.transform(m); return p

def tank_holes(s=1.0):
    """light through the tank's silhouette: the gaps between the road wheels under the mud chutes (so the shadow reads as tracks, not a box)"""
    hs = [oval(x, -64, 22, 20) for x in range(-230, 260, 64)]
    p = union(*hs); m = skia.Matrix(); m.setScale(s, s); p.transform(m); return p

# ============================================================ PLACES (views of the story's places)
def sunset_stubble(c, horizon=900, sun=(930, 872)):
    """the wheat farm's stubble at sunset, camera on the ground: an amber sky going to gold at the horizon, the sun low behind the bird,
    dark mallee against it, stubble rows running at us with long warm (never violet) tuft shadows"""
    lit_from(.9, -.25)
    vgrad(c, (0, 0, W, horizon + 20), "#c9784a", "#ffd98e")
    for (x, y, k, sd) in ((220, 330, 1.5, 3), (760, 520, 1.1, 4), (420, 650, .8, 7)): cloud(c, x, y, k, col="#ffd0a0", under="#d98a5e", seed=sd)
    glow(c, sun[0], sun[1], 700, "#fff0b0", 170); glow(c, sun[0], sun[1], 260, "#ffffff", 120)
    c.drawCircle(sun[0], sun[1], 70, fillp(C("#fff6d8")))
    E.scrub_line(c, horizon, h=54, col="#5a4a36", seed=12, step=80)
    vgrad(c, (0, horizon, W, H), "#d9a060", "#a8683c")
    vx, vy = sun[0] - 60, horizon - 260; r = random.Random(5)
    for i in range(-22, 23):
        xb = 540 + i * 120; t0 = (horizon - vy) / (H - vy); x0_ = vx + (xb - vx) * t0
        hand_line(c, x0_, horizon, xb, H, C("#8a5530"), BG * .5, seed=i + 40, wob=.6)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, horizon - 4, W, horizon + 6)); c.drawPaint(fillp(C("#ffe6a8", 200))); c.restore()
    for k in range(420):                                                    # stubble tufts, each with a long shadow running toward us (away from the sun)
        yy = horizon + 4 + (H - horizon) * r.random() ** 1.6; t = (yy - horizon) / (H - horizon); xx = r.uniform(-40, W + 40); sz = 3 + 22 * t
        dx = (xx - sun[0]) / max(40, (sun[1] - horizon + 30)) * .0 + (xx - sun[0]) * .05 * t; c.drawLine(xx, yy, xx + dx * .4 - 4 * t, yy + sz * 1.8, strokep(C("#7a4424", 120), 1 + 4 * t))
        ink_line(c, [(xx - sz * .5, yy), (xx, yy - sz), (xx + sz * .5, yy)], 1.4 + 3 * t, C("#f2c47a") if k % 3 else C("#9a5e34"))
    return dict(horizon=horizon, sun=sun)

def emu_silhouette(c, x, y, s, face=-1, pose="stand", view="side", seed=3):
    """the emu as one black shape (for its cast shadow)"""
    sf = skia.Surface(W, H); cc = sf.getCanvas(); cc.clear(0); E.emu(cc, x, y, s, view=view, face=face, pose=pose, seed=seed, shadow=False)
    c.drawImage(sf.makeImageSnapshot(), 0, 0, skia.SamplingOptions(), skia.Paint(ColorFilter=skia.ColorFilters.Blend(C("#000000"), skia.BlendMode.kSrcIn)))

# ============================================================ THE GUNNER THROWN OFF HIS SEAT (shot 26): its own drawing
def hat_alone(c, x, y, s=1.0, rot=0, yaw=30, hat=None):
    """a hat with no head under it (flying off, lying on a desk): the hat's own parts, drawn in the kit's group so it keeps its line and shading"""
    g = Group(); (hat or E.slouch_hat("#ad9a6e"))(g, yaw=yaw); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.translate(0, 110); g.draw(c); c.restore()

def gunner_airborne(c, x, y, s=1.0, expr="shocked"):
    """Gunner O'Halloran thrown clean off the truck's seat by a rut, seen from the side: the body in the air leaning back, knees up and forward, boots dangling,
    both arms flung up and open (hands off the gun), mouth open; his hat is drawn apart (hat_alone) because it flies off behind. (x, y) = the head centre."""
    legs = (dict(K=(.80, .02), A=(1.04, .50), toe=1), dict(K=(.66, .14), A=(.80, .66), toe=1))
    M.actor(c, "gunner", x, y, s, face=1, pose="eb_fling", expr=expr, opt=dict(hat=False), legs=legs, rot=-16, head_rot=-12, ground=False, view="34")

# ============================================================ THE DEFENCE OFFICES IN THE 1950s (shot 27): a tighter, browner corner
def lewis_crew_photo(c, x0, y0, x1, y1):
    """a framed sepia photograph of a 1932 Lewis gun crew: three small figures in slouch hats round the gun on its bipod, a white mount, a black frame"""
    box(c, rect(x0, y0, x1, y1, 3), "#2a1e18", INK, 6); m = 22
    box(c, rect(x0 + m, y0 + m, x1 - m, y1 - m), "#efe6d2", None)
    px0, py0, px1, py1 = x0 + m + 26, y0 + m + 26, x1 - m - 26, y1 - m - 26
    vgrad(c, (px0, py0, px1, py1), "#c9b08a", "#8a6e4c"); c.save(); c.clipRect(skia.Rect.MakeLTRB(px0, py0, px1, py1))
    w, h = px1 - px0, py1 - py0; gy = py0 + h * .78; c.drawRect(skia.Rect.MakeLTRB(px0, gy, px1, py1), fillp(C("#6e5438")))
    sep = C("#3a2a1e")
    for (u, sc) in ((.22, 1.0), (.5, 1.1), (.78, .95)):
        cx = px0 + w * u; hh = h * .42 * sc
        c.drawPath(smooth([(cx - hh * .22, gy), (cx - hh * .26, gy - hh * .55), (cx - hh * .12, gy - hh * .78), (cx + hh * .12, gy - hh * .78), (cx + hh * .26, gy - hh * .55), (cx + hh * .22, gy)], k=.2), fillp(sep))
        c.drawCircle(cx, gy - hh * .9, hh * .16, fillp(C("#e8dcc4"))); c.drawPath(oval(cx, gy - hh * 1.02, hh * .34, hh * .07), fillp(sep)); c.drawPath(oval(cx, gy - hh * 1.08, hh * .16, hh * .08), fillp(sep))
    gx = px0 + w * .5; c.drawRect(skia.Rect.MakeLTRB(gx - w * .3, gy - h * .1, gx + w * .34, gy - h * .05), fillp(C("#1e1610"))); c.drawPath(oval(gx - w * .05, gy - h * .13, w * .1, h * .035), fillp(C("#1e1610")))
    c.restore(); c.drawRect(skia.Rect.MakeLTRB(x0 + 6, y0 + 6, x1 - 6, y0 + 14), fillp(C("#ffffff", 40)))

def office_1950s(c, light=(-0.7, -0.8)):
    """the Defence offices twenty years on, a corner: dark brown walnut panelling with raised panels, a picture rail, the framed photo of a Lewis gun crew,
    a green-shaded standard lamp throwing a warm pool, a leather club chair back. Warmer and browner than any 1932 room."""
    lit_from(*light); c.drawRect(skia.Rect.MakeWH(W, H), fillp(C("#5a3a26")))
    vgrad(c, (0, 0, W, H), "#6a4430", "#3e2818")
    for k in range(5):
        x = -60 + k * 250
        for (y0, y1) in ((120, 820), (900, 1500)):
            box(c, rect(x + 24, y0, x + 226, y1, 6), "#6e4630", dark("#5a3a26", .45), BG * .8)
            c.drawPath(rect(x + 44, y0 + 20, x + 206, y1 - 20, 4), strokep(C("#7e5438"), 5)); c.drawPath(minus(rect(x + 44, y0 + 20, x + 206, y1 - 20, 4), moved(rect(x + 44, y0 + 20, x + 206, y1 - 20, 4), 6, 8)), fillp(C("#3a2414", 120)))
    box(c, rect(-20, 850, W + 20, 890), "#4a2e1c", dark("#4a2e1c", .45), BG)
    box(c, rect(-20, 80, W + 20, 104), "#4a2e1c", dark("#4a2e1c", .45), BG * .8)
    lewis_crew_photo(c, 640, 190, 980, 470)
    c.drawLine(810, 96, 700, 190, strokep(C("#2a1a10"), 3)); c.drawLine(810, 96, 920, 190, strokep(C("#2a1a10"), 3))
    glow(c, 170, 520, 760, "#ffcf80", 150); glow(c, 170, 470, 220, "#fff0c0", 120)
    sh = poly([(80, 400), (260, 400), (300, 520), (40, 520)]); box(c, sh, "#3e6a48", INK, 7); c.save(); c.clipPath(sh, doAntiAlias=True); c.drawRect(skia.Rect.MakeLTRB(0, 470, 400, 530), fillp(C("#fff0b8", 170))); c.restore()
    E.box(c, rect(162, 520, 178, 1500), "#b08a40", INK, 5)
    return dict(light=light)

def notebook_hand(c, x, y, s=1.0):
    """a reporter's spiral notebook held up in a gloved hand, a pencil on it (foreground, seen from behind his shoulder)"""
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-8)
    pg = rect(-70, -100, 70, 80, 6); c.drawPath(moved(pg, 6, 8), fillp(C("#000000", 70), 3)); c.drawPath(pg, fillp(C("#f4efdf"))); c.drawPath(pg, strokep(INK, 5))
    for k in range(6): c.drawLine(-52, -56 + k * 22, 44 - (k % 3) * 14, -56 + k * 22, strokep(C("#8a8478"), 3))
    for k in range(6): c.drawCircle(-50 + k * 20, -100, 7, strokep(INK, 3))
    c.drawLine(10, 0, 90, -120, strokep(INK, 16)); c.drawLine(10, 0, 90, -120, strokep(C("#d9a840"), 9))
    c.restore(); draw_hand(c, x - 40 * s, y + 70 * s, 20, "grip", False, s * 1.1)

# ============================================================ THE PAPERS (shots 29-30): the newspaper with the laughing-emu cartoon
NEWS = "#ece4cf"
def newspaper(c, x0, y0, x1, y1, cartoon=True, fold=True, seed=2, head_h=150):
    """a broadsheet held open: cream newsprint, the centre fold, columns of grey type, a boxed cartoon of a laughing emu (eyes squeezed, 'HA HA').
    The headline is left blank (head_h px at the top): the shot letters it in the narrator's lettering. No masthead."""
    pg = rect(x0, y0, x1, y1, 4); c.drawPath(moved(pg, 10, 16), fillp(C("#000000", 70), 6)); c.drawPath(pg, fillp(C(NEWS)))
    c.save(); c.clipPath(pg); vgrad(c, (x0, y0 + (y1 - y0) * .5, x1, y1), NEWS, "#ddd2b6"); c.restore()
    w = x1 - x0; r = random.Random(seed); ty = y0 + head_h + 20
    c.drawLine(x0 + 24, ty - 8, x1 - 24, ty - 8, strokep(C("#2a2420"), 3))
    cx0, cy0, cx1, cy1 = x0 + 26, ty + 12, x0 + 26 + w * .36, ty + 12 + w * .34
    cols = []
    for k in range(4):
        a = x0 + 26 + k * (w - 52) / 4; b = a + (w - 52) / 4 - 16; cols.append((a, b))
    for (a, b) in cols:
        yy = ty + 16
        while yy < y1 - 22:
            if not (cartoon and a < cx1 + 4 and yy < cy1 + 14): c.drawLine(a, yy, b - r.uniform(0, 30) * (r.random() < .2), yy, strokep(C("#8a8478"), 4))
            yy += 13
    if cartoon:
        box(c, rect(cx0, cy0, cx1, cy1), "#f6f0e0", INK, 4)
        c.save(); c.clipRect(skia.Rect.MakeLTRB(cx0 + 3, cy0 + 3, cx1 - 3, cy1 - 3))
        c.drawRect(skia.Rect.MakeLTRB(cx0, cy0 + (cy1 - cy0) * .82, cx1, cy1), fillp(C("#d8cfb8")))
        s = (cy1 - cy0) / 760; E.emu(c, cx0 + (cx1 - cx0) * .36, cy1 - 6, s, view="side", face=1, pose="alert", eye="closed", shadow=False, line=1.6)
        f = font("ARLRDBD.TTF", (cy1 - cy0) * .17)
        for i, (u, v, rr) in enumerate(((.62, .2, -12), (.7, .42, 10))):
            c.save(); c.translate(cx0 + (cx1 - cx0) * u, cy0 + (cy1 - cy0) * v); c.rotate(rr); c.drawString("HA", 0, 0, f, fillp(INK)); c.restore()
        c.restore()
    if fold: c.drawLine((x0 + x1) / 2, y0 + 4, (x0 + x1) / 2, y1 - 4, strokep(C("#b8ad92"), 3))
    c.drawPath(pg, strokep(C("#8a7e66"), 3))

def sleeve_hand(c, edge, hand, ang, sleeve="#3a3a44", w=70, kind="grip", flip=False, scale=1.0, cuff="#f2efe6"):
    """a hand from off frame: a suit sleeve from `edge` to the wrist, a white shirt cuff, the glove hand at `hand` turned `ang` degrees"""
    ex, ey = edge; hx, hy = hand; d = math.hypot(hx - ex, hy - ey) or 1; ux, uy = (hx - ex) / d, (hy - ey) / d
    wx, wy = hx - ux * 52 * scale, hy - uy * 52 * scale
    g = Group(); g.part(_taper([(ex, ey), (wx - ux * 18 * scale, wy - uy * 18 * scale)], w * scale, w * .9 * scale), C(sleeve), shade_of(sleeve, .6), amount=12)
    g.part(_taper([(wx - ux * 22 * scale, wy - uy * 22 * scale), (wx + ux * 4 * scale, wy + uy * 4 * scale)], w * .82 * scale, w * .8 * scale), C(cuff), C("#cbc7d5"), amount=4)
    g.draw(c); draw_hand(c, hx, hy, ang, kind, flip, scale)

def office_window(c, light=(0.9, -0.5)):
    """the minister's office close at the window (29): oak panelling on the left, a tall sash window filling the right with Canberra's pale sky
    and the brown hills, a broad beam of window light falling left across the room"""
    lit_from(*light); c.drawRect(skia.Rect.MakeWH(W, H), fillp(C("#8a5c3a")))
    for k in range(3): x = -40 + k * 220; box(c, rect(x, 60, x + 190, 900, 6), "#9a6a44", dark("#8a5c3a", .5), BG * .8); box(c, rect(x, 960, x + 190, 1700, 6), "#94643f", dark("#8a5c3a", .5), BG * .8)
    box(c, rect(-20, 910, 640, 944), "#6a4428", dark("#6a4428", .45), BG)
    box(c, rect(600, -20, 1100, 1500), "#5a3a24", dark("#5a3a24", .5), BG)
    vgrad(c, (640, 20, 1080, 1440), "#bcd8ea", "#f4ecd6")
    c.save(); c.clipRect(skia.Rect.MakeLTRB(640, 20, 1080, 1440)); hills(c, 1180, "#a8946e", amp=60, seed=4, line=False); c.drawRect(skia.Rect.MakeLTRB(640, 1200, 1080, 1440), fillp(C("#9a8662"))); c.restore()
    for x in (640, 860, 1080): box(c, rect(x - 14, 20, x + 14, 1440), "#5a3a24", INK, 5)
    for y in (20, 720, 1440): box(c, rect(620, y - 16, 1100, y + 16), "#5a3a24", INK, 5)
    box(c, rect(600, 1440, 1100, 1500), "#6a4428", INK, 6)
    beam(c, [(640, 200), (1080, 200), (560, 1920), (-200, 1920)], "#fff4d8", 46, 34)
    return dict(light=light)

def desk_top(c, x0=0, y0=0, x1=W, y1=H):
    """the minister's desk from straight above (30): a green leather top with a gold-tooled border, the oak rim at the edges"""
    c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y1), fillp(C("#6a4228")))
    for k in range(9): ink_line(c, [(x0, y0 + k * 220 + 40), (x1, y0 + k * 220 + 70)], 3, C("#5a361f"))
    lt = rect(x0 + 60, y0 - 40, x1 - 60, y1 - 120, 6); box(c, lt, "#4f6e4a", dark("#4f6e4a", .5))
    c.drawPath(rect(x0 + 84, y0 - 20, x1 - 84, y1 - 144, 4), strokep(C("#b89a4a"), 3))
    r = random.Random(4); c.save(); c.clipPath(lt)
    for _ in range(60): xx, yy = r.uniform(x0, x1), r.uniform(y0, y1); c.drawPath(oval(xx, yy, r.uniform(20, 70), r.uniform(6, 16), r.uniform(0, 180)), fillp(C("#41603e", 70)))
    c.restore()

# ============================================================ THE HOUSE (shots 31-34)
def bench_back(c, y0, y1=None, x0=-20, x1=W + 20, col=GREEN_LEATHER_D):
    """the near green leather bench back, buttoned, with its oak rail on top (a foreground piece cut by the frame)"""
    y1 = y1 or H + 40
    box(c, rect(x0, y0 - 26, x1, y0 + 8, 8), OAK, dark(OAK, .45), BG)
    box(c, rect(x0, y0 + 8, x1, y1), col, dark(col, .5), BG)
    for k in range(int((x1 - x0) / 120) + 1):
        for j in range(3): c.drawCircle(x0 + 40 + k * 120 + (j % 2) * 60, y0 + 70 + j * 70, 6, fillp(dark(col, .55)))
    for k in range(int((x1 - x0) / 120) + 1): ink_line(c, [(x0 + 40 + k * 120, y0 + 70), (x0 + 100 + k * 120, y0 + 140), (x0 + 40 + k * 120, y0 + 210)], 3, dark(col, .7))

def order_paper(c, x0, y0, x1, y1, rot=0, seed=3):
    """the day's order paper: a folded white sheet with a printed heading rule and lines of type"""
    c.save(); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; c.translate(cx, cy); c.rotate(rot); c.translate(-cx, -cy)
    pg = rect(x0, y0, x1, y1, 3); c.drawPath(moved(pg, 8, 12), fillp(C("#000000", 60), 4)); c.drawPath(pg, fillp(C("#f6f2e6")))
    w, h = x1 - x0, y1 - y0; r = random.Random(seed)
    c.drawRect(skia.Rect.MakeLTRB(x0 + w * .2, y0 + h * .07, x1 - w * .2, y0 + h * .07 + max(6, h * .035)), fillp(C("#2a2a30")))
    c.drawLine(x0 + w * .08, y0 + h * .16, x1 - w * .08, y0 + h * .16, strokep(C("#2a2a30"), max(1.5, h * .006)))
    yy = y0 + h * .22
    while yy < y1 - h * .05:
        c.drawLine(x0 + w * .08, yy, x1 - w * .08 - r.uniform(0, w * .3), yy, strokep(C("#9a968c"), max(1.5, h * .012))); yy += h * .045
    c.drawLine(x0 + 3, (y0 + y1) / 2, x1 - 3, (y0 + y1) / 2, strokep(C("#cfc8b4"), max(1.5, h * .008)))
    c.drawPath(pg, strokep(INK, max(2.5, w * .012))); c.restore()

def big_board(c, x, y, s=1.0, rows=(("ROUND", "1", "EMUS"),), title=None, cap=72, write=None, seed=4):
    """the round board's big brother, the same make (dark green-black boards in a cream painted frame, signwritten cream capitals with a red edge,
    chalk for the numbers and words): several lines. (x, y) = top middle; width 760 x s. rows: (signwritten, chalk, chalk) per line.
    title: a signwritten line on top instead (e.g. 'BULLETS PER EMU'). write: {row: 0..1} chalks the chalk words in. Returns the board rect."""
    rw = 760 * s; lh = cap * 1.9 * s; n = len(rows) + (1 if title else 0); bh = lh * n + 70 * s
    x0, y0, x1, y1 = x - rw / 2, y, x + rw / 2, y + bh
    bd = rect(x0, y0, x1, y1, 10 * s); c.drawPath(moved(bd, 10 * s, 14 * s), fillp(C("#000000", 80), 5)); c.drawPath(bd, fillp(C("#cdbf9a")))
    m = 20 * s; inner = rect(x0 + m, y0 + m, x1 - m, y1 - m, 6 * s); c.drawPath(inner, fillp(C("#24302a")))
    k = 0; yy = y0 + m + 40 * s
    while yy < y1 - m: c.drawLine(x0 + m, yy, x1 - m, yy, strokep(C("#1a2420"), 2.5 * s)); yy += 56 * s
    r = random.Random(seed)
    for _ in range(30): yy = r.uniform(y0 + m + 10, y1 - m - 10); c.drawLine(x0 + m + r.uniform(0, rw * .4), yy, x0 + m + r.uniform(rw * .3, rw * .9), yy + r.uniform(-8, 8), strokep(C("#ffffff", 20), r.uniform(8, 20) * s))
    c.drawPath(bd, strokep(INK, 6 * s)); c.drawPath(inner, strokep(C("#6a5a3a"), 3 * s))
    for (px, py) in ((x0 + 12 * s, y0 + 12 * s), (x1 - 12 * s, y0 + 12 * s), (x0 + 12 * s, y1 - 12 * s), (x1 - 12 * s, y1 - 12 * s)): c.drawCircle(px, py, 4.5 * s, fillp(C("#6a6058")))
    fsz = cap / .72 * s; f = font("ROCKEB.TTF", fsz); out = dict(rect=(x0, y0, x1, y1), lines=[])
    avail = rw - 2 * m - 60 * s                                              # every line must sit inside the painted frame: shrink the lettering to the longest line
    fc = font("ARLRDBD.TTF", fsz)
    need = max([(f.measureText(sw) + 30 * s if sw else 0) + fc.measureText(a or "") * 1.08 + (34 * s + fc.measureText(b) if b else 0) for (sw, a, b) in rows] + [1])
    if need > avail: fsz *= avail / need; f = font("ROCKEB.TTF", fsz)
    ly = y0 + m + 30 * s + lh * .62
    if title:
        tw = f.measureText(title); f2 = f
        if tw > rw - 2 * m - 30 * s: f2 = font("ROCKEB.TTF", fsz * (rw - 2 * m - 30 * s) / tw); tw = f2.measureText(title)
        c.drawString(title, x - tw / 2, ly, f2, fillp(C("#e9d7a4"))); c.drawString(title, x - tw / 2, ly, f2, strokep(C("#8a3a2a"), 1.6 * s)); ly += lh
    for i, (sw, a, b) in enumerate(rows):
        lx = x0 + m + 30 * s
        if sw:
            c.drawString(sw, lx, ly, f, fillp(C("#e9d7a4"))); c.drawString(sw, lx, ly, f, strokep(C("#8a3a2a"), 1.6 * s)); lx += f.measureText(sw) + 30 * s
        p = 1.0 if write is None else write.get(i, 1.0)
        wa = E._chalk_text(c, a, lx, ly, fsz * 1.08, p, seed=7 + i) if a else 0
        out["lines"].append((lx, ly, wa))
        if b: E._chalk_text(c, b, lx + wa + 34 * s, ly, fsz * 1.0, p, seed=17 + i)
        ly += lh
    return out

def easel(c, x, y_top, y_foot, s=1.0):
    """a plain wooden easel: two front legs splayed, a back leg, a ledge the board stands on. Drawn behind the board (legs) and returns the ledge y."""
    for (a, b) in (((x - 260 * s, y_top), (x - 360 * s, y_foot)), ((x + 260 * s, y_top), (x + 360 * s, y_foot))):
        c.drawPath(_taper([a, b], 34 * s, 30 * s), fillp(C(WOOD))); c.drawPath(_taper([a, b], 34 * s, 30 * s), strokep(INK, 6 * s))
    c.drawPath(_taper([(x, y_top - 40 * s), (x + 60 * s, y_foot - 60 * s)], 28 * s, 24 * s), fillp(C(WOOD_D))); c.drawPath(_taper([(x, y_top - 40 * s), (x + 60 * s, y_foot - 60 * s)], 28 * s, 24 * s), strokep(INK, 6 * s))

def easel_ledge(c, x, y, s=1.0):
    box(c, rect(x - 400 * s, y, x + 400 * s, y + 34 * s, 4), WOOD, INK, 6 * s)


def bust(c, who, x, y, s=1.0, yaw=0, back=False, expr="neutral", eyes=None, opt=None, suit="#2a2a34", shirt="#f2efe6", tie="#7a2e34", pitch=0, wk=1.0):
    """a near figure cut by the frame: shoulders and chest of a suit running off the bottom edge, and the character's own head at (x, y).
    Used for foreground people in the House (heads and shoulders only, no legs in the picture)."""
    w = 250 * s * wk; top = y + 120 * s
    sh = smooth([(x - w, H + 60), (x - w * 1.02, top + 120 * s), (x - w * .7, top + 20 * s), (x - 60 * s, top - 10 * s), (x + 60 * s, top - 10 * s), (x + w * .7, top + 20 * s), (x + w * 1.02, top + 120 * s), (x + w, H + 60)], k=.14)
    def det(cc):
        if not back:
            v = poly([(x - 56 * s + yaw * .6 * s, top - 6 * s), (x + 56 * s + yaw * .6 * s, top - 6 * s), (x + yaw * .6 * s, top + 150 * s)]); cc.drawPath(v, fillp(C(shirt))); cc.drawPath(v, strokep(INK, 4 * s))
            t_ = poly([(x - 12 * s + yaw * .6 * s, top + 10 * s), (x + 12 * s + yaw * .6 * s, top + 10 * s), (x + 18 * s + yaw * .6 * s, top + 120 * s), (x + yaw * .6 * s, top + 140 * s), (x - 18 * s + yaw * .6 * s, top + 120 * s)]); cc.drawPath(t_, fillp(C(tie))); cc.drawPath(t_, strokep(INK, 3 * s))
            for sx in (-1, 1): ink_line(cc, [(x + sx * 56 * s + yaw * .6 * s, top - 6 * s), (x + sx * 90 * s, top + 160 * s), (x + sx * 70 * s, top + 330 * s)], 5 * s, shade_of(suit, .5))
        else: ink_line(cc, [(x, top + 40 * s), (x, top + 400 * s)], 5 * s, shade_of(suit, .6))
    g = Group(); g.part(sh, C(suit), shade_of(suit, .55), amount=60 * s, soft=.8, after=det); g.draw(c)
    E.head_of(c, who, x, y, s, yaw=yaw, back=back, expr=expr, opt=opt, pitch=pitch, **({"eyes": eyes} if eyes else {}))

# ============================================================ THE BULLETS NOBODY PAID FOR (35-36): the gunner tossing drums; the farmer holding them
def prone_toss(c, who, x, y, s=1.0, part="body", expr="bored", drum=True, feet_up=False, gun_ang=-5):
    """the gunner lying on his stomach behind the Lewis gun, side view (the kit's prone_side, 'gun' look, redrawn here so the near arm is its own layer):
    part "body": legs, torso, head on the butt, the far arm on the grip; part "arm": the near arm alone, lying back along his side with an empty drum
    in the hand (the shot turns it about the shoulder, arm_pivot(), to flick the drum over his shoulder). (x, y) = the ground under his chest; face 1."""
    spec = E.CAST[who]("side", 1); bd = spec["body"]; cl = bd["cloth"]; lg = bd.get("legs") or cl; boots = bd.get("shoes", "#4a3022")
    old = _flip(c, x, y, s, 1)
    if part == "body":
        g = Group()
        if feet_up:                                                        # bored: knees down, lower legs up in the air, crossed at the ankle (shorter figure, so the camera can come closer)
            c.drawPath(oval(-260, 6, 520, 30), fillp(C("#2a1a10", 80), 3))
            for (yy, col, ax) in ((-84, hexmix(lg, "#000000", .14), -560), (-104, lg, -640)):
                g.part(leg_shape((-470, yy - 8), (-680, yy + 40), (ax + 30, yy - 250), 30, False, 1), C(col), shade_of(lg, .6), amount=10)
            for (fx, fy, rot) in ((-530, -350, -60), (-620, -370, -110)):
                c2 = smooth([(30, 20), (-10, 30), (-70, 20), (-80, -20), (-40, -36), (20, -26)], k=.2); m = skia.Matrix(); m.setRotate(rot); m.postTranslate(fx, fy)
                c2.transform(m); g.part(c2, C(boots), shade_of(boots, .6), amount=6)
        else:
          c.drawPath(oval(-380, 6, 640, 30), fillp(C("#2a1a10", 80), 3))
          for (yy, col) in ((-84, hexmix(lg, "#000000", .14)), (-104, lg)):
            g.part(leg_shape((-470, yy - 8), (-700, yy + 22), (-900, yy + 36), 30, False, 1), C(col), shade_of(lg, .6), amount=10,
                   after=(lambda cc: [cc.drawLine(-900 + k * 26, 0, -860 + k * 26, -150, strokep(shade_of(lg, .5), 5)) for k in range(7)]) if bd.get("leg_fx") else None)
          for (fx, fy) in ((-930, -48), (-922, -72)): g.part(smooth([(fx + 30, fy + 20), (fx - 10, fy + 30), (fx - 70, fy + 20), (fx - 80, fy - 20), (fx - 40, fy - 36), (fx + 20, fy - 26)], k=.2), C(boots), shade_of(boots, .6), amount=6)
        torso = smooth([(-40, -220), (60, -196), (70, -120), (20, -20), (-200, -6), (-420, -10), (-530, -40), (-560, -110), (-520, -170), (-380, -196), (-180, -220)], k=.16)
        def tdet(cc):
            bl = smooth([(-430, -190), (-440, -100), (-430, -14)], False); cc.drawPath(bl, strokep(INK, 34)); cc.drawPath(bl, strokep(C("#b7a77c"), 28)); cc.drawPath(rect(-452, -120, -420, -84, 3), fillp(C(BRASS)))
            for xx in (-300, -230): cc.drawPath(rect(xx - 30, -186, xx + 30, -136, 6), strokep(INK, 3.4))
            ink_line(cc, [(-500, -60), (-330, -30), (-140, -30)], 6, SD)
        g.part(torso, C(cl), shade_of(cl, .6), amount=40, soft=.8, after=tdet); g.draw(c)
        hd = dict(spec["head"]); hd.update(M.EXPR.get(expr, M.EXPR["tired"]))
        draw_arm(c, [(-30, -170), (90, -30), (200, -120)], sleeve=hexmix(cl, "#000000", .12), hand="grip", w=58, reach=1.0)
        E.lewis_gun(c, 160, -170, 1.0, 1, ang=gun_ang, top=.5)
        c.save(); c.translate(40, -262); c.rotate(10); c.scale(.92, .92); E.draw_head(c, yaw=58, **hd); c.restore()
    else:
        draw_arm(c, [(-10, -160), (-150, -60), (-290, -96)], sleeve=cl, hand="grip", w=58, reach=1.0)
        if drum: E.lewis_drum(c, -330, -110, .62, rot=-20)
    _unflip(c, old)

def arm_pivot(x, y, s=1.0): return (x - 10 * s, y - 160 * s)
def prone_muzzle(x, y, s=1.0, gun_ang=-5):
    a = math.radians(gun_ang); return (x + (160 + 618 * math.cos(a)) * s, y + (-170 + 618 * math.sin(a) - 3) * s)
def arm_hand(x, y, s=1.0): return (x - 330 * s, y - 110 * s)

def drum_pile(c, x, y, n, s=1.0, seed=6):
    """empty Lewis drums thrown on a heap: n drums, the heap grows up and out"""
    r = random.Random(seed)
    for i in range(n):
        row = int((math.sqrt(8 * i + 1) - 1) / 2); k = i - row * (row + 1) // 2
        px = x + (k - row / 2) * 190 * s * .9 + r.uniform(-20, 20) * s; py = y - (3 - row) * 0 - row * -1 * 0 - (i // 4) * 40 * s * 0
        py = y - row * 0
        E.lewis_drum(c, x + r.uniform(-1, 1) * (60 + 30 * i) * s, y - (i % 4) * 44 * s - (i // 4) * 10 * s, s * r.uniform(.85, 1), rot=r.uniform(-18, 18))

def noon_rise(c, light=(-0.3, -1.0), horizon=860, reverse=False):
    """open stubble with a low rise at pale noon (35), and its reverse (36): a washed-out sky, the scrub line far off, the paddock rising toward the camera"""
    lit_from(*light); vgrad(c, (0, 0, W, horizon), "#bcd6e6", "#f2ead0")
    for (x_, y_, k_, sd) in ((260, 260, 1.2, 2), (820, 420, .9, 5)): cloud(c, x_ if not reverse else W - x_, y_, k_, col="#ffffff", under="#d8e4ea", seed=sd)
    E.scrub_line(c, horizon, h=46, col="#8a8a6a", seed=4 if not reverse else 9, step=90)
    vgrad(c, (0, horizon, W, H), "#e0c890", "#c9a46a")
    rise = smooth([(-60, horizon + 120), (300, horizon + 70), (700, horizon + 90), (1140, horizon + 150), (1140, H + 40), (-60, H + 40)], k=.2)
    c.drawPath(rise, fillp(C("#d8b87c"))); c.drawPath(smooth([(-60, horizon + 120), (300, horizon + 70), (700, horizon + 90), (1140, horizon + 150)], False), strokep(C("#a8844e"), 5))
    r = random.Random(3 if not reverse else 8)
    for k in range(360):
        yy = horizon + 80 + (H - horizon - 80) * r.random() ** 1.5; t = (yy - horizon) / (H - horizon); xx = r.uniform(-40, W + 40); sz = 3 + 20 * t
        ink_line(c, [(xx - sz * .5, yy), (xx, yy - sz), (xx + sz * .5, yy)], 1.3 + 3 * t, C("#f4dca0") if k % 3 else C("#a8844e"))
    return dict(horizon=horizon)

def drum_stack(c, x, y_bottom, n, s=1.0, seed=2):
    """empty drums stacked flat, one on another, from y_bottom upward (each 46 px at s = 1); a little crooked"""
    r = random.Random(seed); tops = []
    for i in range(n):
        yy = y_bottom - i * 46 * s; E.lewis_drum(c, x + r.uniform(-12, 12) * s, yy, s, rot=r.uniform(-4, 4)); tops.append(yy)
    return y_bottom - n * 46 * s

# ============================================================ THE MINISTER'S OFFICE, DEEP RED (37-38)
def office_red(c, margin=(60, 80)):
    """the minister's office again, its warmest look, from high over the desk: oxblood walls, a dark mahogany desk with a red leather top,
    the window light gone amber. Drawn with a margin all round for the camera's pull."""
    mx, my = margin; c.save(); c.translate(-mx, -my); w, h = W + 2 * mx, H + 2 * my
    c.drawRect(skia.Rect.MakeWH(w, h), fillp(C("#6a2a22"))); vgrad(c, (0, 0, w, 900), "#7a3328", "#5a2219")
    for k in range(7): x = k * 190 - 20; box(c, rect(x, 40, x + 160, 700, 6), "#7e382c", dark("#6a2a22", .5), BG * .8)
    glow(c, 900, 200, 600, "#ffc880", 90)
    top = poly([(-40, 980), (w + 40, 980), (w + 40, h), (-40, h)]); box(c, top, "#4a2218", dark("#4a2218", .5), BG)
    ins = poly([(60, 1040), (w - 60, 1040), (w - 60, h + 20), (60, h + 20)]); box(c, ins, "#8a3a2e", dark("#8a3a2e", .5))
    c.drawPath(rect(80, 1060, w - 80, h + 10, 4), strokep(C("#c8a050"), 3))
    c.restore()

def sign_arm(c, x, y, s=1.0, hx=None, hy=None, pen_dx=0.0):
    """Pearce's arm out of the telegram pile, signing: the dark suit sleeve from inside the pile at (x + 150, y + 120) down to the hand on the form"""
    hx = x + 120 * s if hx is None else hx; hy = y + 360 * s if hy is None else hy
    g = Group(); g.part(_taper([(x + 170 * s, y + 140 * s), (hx - 40 * s, hy - 10 * s)], 74 * s, 62 * s), C("#3e3a46"), shade_of("#3e3a46", .6), amount=12); g.draw(c)
    c.drawPath(oval(hx - 30 * s, hy - 6 * s, 30 * s, 34 * s, 70), fillp(C("#f2efe6"))); c.drawPath(oval(hx - 30 * s, hy - 6 * s, 30 * s, 34 * s, 70), strokep(INK, 5 * s))
    px = hx + pen_dx
    c.drawLine(px + 30 * s, hy - 70 * s, px + 50 * s, hy + 40 * s, strokep(INK, 16 * s)); c.drawLine(px + 30 * s, hy - 70 * s, px + 50 * s, hy + 40 * s, strokep(C("#2a3a5a"), 9 * s))
    draw_hand(c, px + 6 * s, hy + 26 * s, 160, "grip", False, 1.0 * s)

# ============================================================ MEREDITH'S END OF THE DEFENCE OFFICES (39-41, 48): cool olive, a lamp, the board wall
def defence_wall(c, light=(-0.6, -0.9), lamp=(160, 980), tone="cool"):
    """Meredith's wall in the Defence offices: olive-painted boards above a dark dado, a cork board with a pinned map of the wheat belt (left),
    a grey filing cabinet (right), a green-shaded desk lamp's warm pool. tone 'cool' (39-41) or 'warm' (48: the lamp turned up, the wall darker)."""
    lit_from(*light); wall = "#6e7458" if tone == "cool" else "#4e5240"
    c.drawRect(skia.Rect.MakeWH(W, H), fillp(C(wall))); vgrad(c, (0, 0, W, 1100), hexmix(wall, "#ffffff", .08), hexmix(wall, "#000000", .1))
    for k in range(-1, 13): hand_line(c, k * 92, 0, k * 92 + 4, 1100, dark(wall, .8), BG * .4, seed=k + 3)
    box(c, rect(-20, 1100, W + 20, 1134), "#4a3a2a", dark("#4a3a2a", .5), BG); c.drawRect(skia.Rect.MakeLTRB(0, 1134, W, H), fillp(C("#3e3224")))
    for k in range(8): box(c, rect(-40 + k * 150, 1170, 80 + k * 150, 1700), "#463828", dark("#3e3224", .5), BG * .6)
    box(c, rect(-20, 60, W + 20, 84), "#4a3a2a", dark("#4a3a2a", .5), BG * .8)
    glow(c, lamp[0], lamp[1] - 300, 700, "#ffd890", 110 if tone == "cool" else 160)
    return dict(light=light)

def report_pinned(c, x, y, s=1.0, rot=3):
    """Meredith's final report pinned to the wall: a typed cover page, two figures picked out small: 986 (emus killed) and 9,860 (rounds)"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    pg = rect(-110, 0, 110, 290, 3); c.drawPath(moved(pg, 6, 10), fillp(C("#000000", 70), 4)); c.drawPath(pg, fillp(C("#f2ead6"))); c.drawPath(pg, strokep(INK, 4))
    c.drawRect(skia.Rect.MakeLTRB(-70, 26, 70, 40), fillp(C("#2a2a30"))); r = random.Random(4)
    for k in range(10):
        yy = 66 + k * 20
        if k in (3, 6): continue
        c.drawLine(-86, yy, 86 - r.uniform(0, 70), yy, strokep(C("#9a968c"), 4))
    f = font("courbd.ttf", 34)
    for (k, t) in ((3, "986"), (6, "9,860")):
        c.drawString(t, -86, 66 + k * 20 + 12, f, fillp(C("#1e2433")))
    c.drawCircle(0, 10, 9, fillp(C("#b8302c"))); c.drawCircle(-3, 7, 3, fillp(C("#ffffff", 120))); c.restore()

QMARK = [(0, -70), (34, -90), (66, -70), (64, -30), (30, -6), (22, 30)]
def qmark_path(x, y, k=1.0):
    return smooth([(x + px * k, y + py * k) for (px, py) in QMARK], False)

def chalk_q(c, x, y, k=1.0, p=1.0, col="#d8403a"):
    """the red chalk question mark drawn up to p (0..1): the hook as one stroke, then the dot. Returns the chalk tip (where the hand holds it)."""
    path = qmark_path(x, y, k); m = skia.PathMeasure(path, False); Ln = m.getLength(); tip = (x, y - 70 * k)
    hook = min(1.0, p / .85)
    if hook > 0:
        seg = skia.Path(); m.getSegment(0, Ln * hook, seg, True)
        c.drawPath(seg, strokep(C("#000000", 60), 18 * k)); c.drawPath(seg, strokep(C(col, 235), 14 * k))
        r = random.Random(3)
        for i in range(int(30 * hook)): pos, _ = m.getPosTan(Ln * hook * r.random()); c.drawCircle(pos.x() + r.uniform(-6, 6) * k, pos.y() + r.uniform(-6, 6) * k, 1.6 * k, fillp(C("#24302a", 140)))
        pos, _ = m.getPosTan(Ln * hook); tip = (pos.x(), pos.y())
    if p > .9:
        c.drawCircle(x + 22 * k, y + 62 * k, 9 * k * min(1, (p - .9) / .1), fillp(C(col, 235))); tip = (x + 22 * k, y + 62 * k)
    return tip

def chalk_hand(c, tip, s=1.0, sleeve="#4a5a7a"):
    """a hand from the right edge holding a stick of red chalk whose end is at tip (a modern sweater sleeve: the historian, today)"""
    tx, ty = tip; hx, hy = tx + 70 * s, ty + 40 * s
    sleeve_hand(c, (W + 260, ty + 380 * s), (hx, hy), -60, sleeve=sleeve, kind="grip", w=96, scale=1.15 * s, cuff=sleeve)
    c.drawLine(tx, ty, hx - 20 * s, hy - 14 * s, strokep(INK, 18 * s)); c.drawLine(tx, ty, hx - 20 * s, hy - 14 * s, strokep(C("#e0524a"), 12 * s))
    draw_hand(c, hx, hy, -60, "grip", False, 1.15 * s)


# ============================================================ THE COMMONWEALTH COUNTER (42-47)
def counter_strip(c, cy=1160, era=1934):
    """the near counter of govt_counter(view='across') redrawn as a front layer (the clerk stands behind it): the oak top and the dark front panel"""
    box(c, rect(-20, cy - 40, W + 20, cy + 30), OAK, dark(OAK, .45), BG * 1.2); box(c, rect(-20, cy + 30, W + 20, H + 20), OAK_D, dark(OAK_D, .45), BG * 1.2)
    for k in range(7): hand_line(c, 20 + k * 170, cy + 40, 20 + k * 170, H, dark(OAK_D, .6), BG * .7, seed=60 + k)

def wall_calendar(c, x0, y0, x1, y1, year="1934", month="JULY", seed=1):
    """a printed wall calendar: a hanging nail, a coloured header with the big year, the month name and a grid of days"""
    c.drawLine((x0 + x1) / 2, y0 - 30, (x0 + x1) / 2, y0, strokep(C("#3a3430"), 3)); c.drawCircle((x0 + x1) / 2, y0 - 32, 6, fillp(C("#3a3430")))
    pg = rect(x0, y0, x1, y1, 4); c.drawPath(moved(pg, 6, 10), fillp(C("#000000", 60), 4)); c.drawPath(pg, fillp(C("#f4eedc")))
    hh = (y1 - y0) * .42; c.drawRect(skia.Rect.MakeLTRB(x0, y0, x1, y0 + hh), fillp(C("#9a3a2e")))
    f = font("ROCKEB.TTF", hh * .62); w = f.measureText(year)
    if w > (x1 - x0) * .9: f = font("ROCKEB.TTF", hh * .62 * (x1 - x0) * .9 / w); w = f.measureText(year)
    c.drawString(year, (x0 + x1) / 2 - w / 2, y0 + hh * .78, f, fillp(C("#f4eedc")))
    fm = font("ARLRDBD.TTF", hh * .2); wm = fm.measureText(month); c.drawString(month, (x0 + x1) / 2 - wm / 2, y0 + hh + hh * .26, fm, fillp(C("#2a2420")))
    gx0, gy0 = x0 + 12, y0 + hh + hh * .38; cw_, chh = (x1 - x0 - 24) / 7, (y1 - gy0 - 10) / 5
    for i in range(5):
        for j in range(7): c.drawPath(rect(gx0 + j * cw_ + 2, gy0 + i * chh + 2, gx0 + (j + 1) * cw_ - 2, gy0 + (i + 1) * chh - 2), strokep(C("#b8ae98"), 1.5))
    c.drawPath(pg, strokep(INK, 4))

def tear_calendar(c, x0, y0, x1, y1, t=(0,) * 6, year="1934", months=("JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL")):
    """a tear-off month calendar on the door frame: the pad, the top page with the month; t[i] 0..1 = page i torn off and flipping away up-right"""
    c.drawPath(moved(rect(x0, y0, x1, y1, 3), 6, 8), fillp(C("#000000", 60), 4))
    box(c, rect(x0 - 6, y0 - 26, x1 + 6, y0 + 6, 3), "#9a3a2e", INK, 4)
    fy = font("ROCKEB.TTF", 22); wy = fy.measureText(year); c.drawString(year, (x0 + x1) / 2 - wy / 2, y0 - 4, fy, fillp(C("#f4eedc")))
    top = next((i for i, v in enumerate(t) if v < 1), len(t))
    def page(i, cc):
        cc.drawPath(rect(x0, y0, x1, y1, 2), fillp(C("#f8f2e2"))); cc.drawPath(rect(x0, y0, x1, y1, 2), strokep(INK, 3.5))
        fm = font("ROCKEB.TTF", (x1 - x0) * .3); m = months[min(i, len(months) - 1)]; wm = fm.measureText(m)
        cc.drawString(m, (x0 + x1) / 2 - wm / 2, y0 + (y1 - y0) * .42, fm, fillp(C("#9a3a2e")))
        for k in range(4): cc.drawLine(x0 + 12, y0 + (y1 - y0) * (.56 + k * .1), x1 - 12, y0 + (y1 - y0) * (.56 + k * .1), strokep(C("#c8bea8"), 2))
    page(min(top + 1, len(months) - 1) if top < len(t) and t[top] > 0 else top, c)
    for i, v in enumerate(t):
        if 0 < v < 1:
            c.save(); c.translate(x1, y0); c.rotate(-120 * v); c.translate(60 * v * (x1 - x0) / 100, -80 * v); c.translate(-x1, -y0)
            page(i, c); c.restore()

def envelope(c, x, y, s=1.0, rot=0, col="#f2ead6"):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    e = rect(-80, -44, 80, 44, 3); c.drawPath(moved(e, 4, 6), fillp(C("#000000", 60), 3)); c.drawPath(e, fillp(C(col))); c.drawPath(e, strokep(INK, 3.5))
    ink_line(c, [(-80, -44), (0, 6), (80, -44)], 2.5, C("#9a8e76")); c.drawLine(-40, 16, 30, 16, strokep(C("#6a6458"), 3)); c.drawLine(-40, 28, 14, 28, strokep(C("#6a6458"), 3)); c.restore()

def letter_spike(c, x, y, s=1.0, n=0):
    """a desk letter spike: a round wooden base, a steel spike, n letters impaled on it (each a little crooked, pushed down the spike)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    box(c, oval(0, 0, 54, 16), "#5a3a24", INK, 4); c.drawLine(0, -4, 0, -150, strokep(INK, 9)); c.drawLine(0, -4, 0, -150, strokep(C("#b8bcc4"), 5))
    for i in range(int(n)):
        yy = -18 - i * 14; c.save(); c.translate(0, yy); c.rotate((-8, 6, -4, 9)[i % 4]); envelope(c, 0, 0, .7); c.restore(); c.drawCircle(0, yy, 4, fillp(INK))
    c.restore()

# ============================================================ THE LEDGER (48)
def ledger(c, x0, y_bottom, w=330, h=1400, spine=("57,034", "6 MONTHS"), cap=64):
    """the 1934 bounty ledger lying flat, so many pages thick that it rises out of the frame: we see its spine face (dark green cloth, gold bands,
    a leather label lettered in gold) with the cream page block showing at the right edge. (x0, y_bottom) = the near bottom left corner."""
    x1 = x0 + w; y0 = y_bottom - h; bk = rect(x0, y0, x1, y_bottom, 6)
    c.drawPath(moved(bk, 14, 10), fillp(C("#000000", 80), 6))
    pages = poly([(x1 - 10, y0), (x1 + 34, y0 - 26), (x1 + 34, y_bottom - 26), (x1 - 10, y_bottom)]); box(c, pages, "#efe4c6", INK, 5)
    c.save(); c.clipPath(pages, doAntiAlias=True)
    for k in range(int(h / 7)): c.drawLine(x1 - 10, y0 + k * 7, x1 + 34, y0 + k * 7 - 26, strokep(C("#c8b994"), 1.5))
    c.restore()
    box(c, bk, "#2e4a3a", INK, 7)
    for yy in range(int(y0) + 40, int(y_bottom) - 20, 220):                    # the gold bands across the spine
        c.drawRect(skia.Rect.MakeLTRB(x0 + 8, yy, x1 - 8, yy + 10), fillp(C("#c8a04a"))); c.drawRect(skia.Rect.MakeLTRB(x0 + 8, yy + 18, x1 - 8, yy + 22), fillp(C("#c8a04a")))
    return bk

def ledger_label(c, x0, y_mid, w, lines, cap=64):
    lh = cap * 1.6; ly0 = y_mid - lh * len(lines) / 2 - 20; lab = rect(x0 + 26, ly0, x0 + w - 26, ly0 + lh * len(lines) + 40, 6)
    box(c, lab, "#7a2a22", INK, 5); c.drawPath(rect(x0 + 36, ly0 + 10, x0 + w - 36, ly0 + lh * len(lines) + 30, 4), strokep(C("#c8a04a"), 3))
    for i, t in enumerate(lines):
        f = font("ROCKEB.TTF", cap / .72); tw = f.measureText(t)
        if tw > w - 80: f = font("ROCKEB.TTF", cap / .72 * (w - 80) / tw); tw = f.measureText(t)
        c.drawString(t, x0 + w / 2 - tw / 2, ly0 + 20 + lh * (i + .78), f, fillp(C("#e8c870")))

def clerk_hand(c, edge, hand, ang, kind="grip", flip=False, scale=1.2):
    """a Commonwealth clerk's hand from the edge: white shirt sleeve with a dark sleeve garter"""
    sleeve_hand(c, edge, hand, ang, sleeve="#ece8dc", kind=kind, flip=flip, w=92, scale=scale, cuff="#f8f6ee")
    ex, ey = edge; hx, hy = hand; mx, my = ex + (hx - ex) * .45, ey + (hy - ey) * .45; d = math.hypot(hx - ex, hy - ey) or 1; nx, ny = -(hy - ey) / d, (hx - ex) / d
    ink_line(c, [(mx + nx * 52 * scale, my + ny * 52 * scale), (mx - nx * 52 * scale, my - ny * 52 * scale)], 14 * scale, C("#3a3040"))

def eraser(c, x, y, s=1.0, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); box(c, rect(-46, -24, 46, 24, 8), "#e88a8a", INK, 4); c.drawRect(skia.Rect.MakeLTRB(-46, -24, -10, 24), fillp(C("#7a8aa8"))); c.drawPath(rect(-46, -24, 46, 24, 8), strokep(INK, 4)); c.restore()


# ============================================================ ROUND 2 FIXES (user, rough cut): no hand cut off from its person; the gun firing
def ik_elbow(sx, sy, hx, hy, l1, l2, bend=1):
    """the elbow of a two-bone arm from the shoulder (sx, sy) to the hand (hx, hy); bend +1 / -1 picks the side it bends to"""
    d = math.hypot(hx - sx, hy - sy) or 1e-6
    if d >= l1 + l2 - 1e-3:
        k = l1 / (l1 + l2); return sx + (hx - sx) * k, sy + (hy - sy) * k
    a = (l1 * l1 - l2 * l2 + d * d) / (2 * d); h = math.sqrt(max(0.0, l1 * l1 - a * a)); ux, uy = (hx - sx) / d, (hy - sy) / d
    return sx + ux * a - uy * h * bend, sy + uy * a + ux * h * bend

def reach_arm(c, sh, hand, s=1.0, sleeve="#2e2c36", cuff=None, kind="grip", bend=1, l1=150, l2=140, w=58, hand_ang=None, flip_hand=False, hold=None):
    """a whole arm from a shoulder that is IN the picture to the hand (kit draw_arm, kit units scaled by s): the elbow found by IK, so the hand can
    go anywhere and stays joined to its person. If the hand is further than the arm's length the arm is stretched a little rather than broken."""
    sx, sy = sh; hx, hy = hand; L1, L2 = l1 * s, l2 * s; d = math.hypot(hx - sx, hy - sy)
    if d > L1 + L2: k = d / (L1 + L2); L1 *= k; L2 *= k
    ex, ey = ik_elbow(sx, sy, hx, hy, L1, L2, bend)
    c.save(); c.translate(sx, sy); c.scale(s, s)
    draw_arm(c, [(0, 0), ((ex - sx) / s, (ey - sy) / s), ((hx - sx) / s, (hy - sy) / s)], sleeve=sleeve, hand=kind, w=w, cuff=cuff, hand_ang=hand_ang,
             flip_hand=flip_hand, hold=hold, reach=1.0)
    c.restore()

def top_person(c, who, x, y, s=1.0, rot=0, suit="#2e2c36", opt=None):
    """a person seen from above and behind at the near edge of a desk shot (over his shoulder, looking down at what his hand does):
    the jacket's shoulders as a wide rounded slab and the back and crown of his own head. rot turns him (0 = facing up the screen).
    Returns the screen points of his left and right shoulder joints, for reach_arm()."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    sh = smooth([(-250, 60), (-240, -30), (-185, -78), (-70, -96), (70, -96), (185, -78), (240, -30), (250, 60), (240, 300), (-240, 300)], k=.2)
    g = Group(); g.part(sh, C(suit), shade_of(suit, .55), amount=50, soft=.8,
                        after=lambda cc: (ink_line(cc, [(0, 20), (0, 280)], 5, shade_of(suit, .5)), ink_line(cc, [(-90, -70), (-40, 40)], 4, shade_of(suit, .55)), ink_line(cc, [(90, -70), (40, 40)], 4, shade_of(suit, .55))))
    g.draw(c)
    E.head_of(c, who, 0, -30, 1.0, back=True, opt=opt)
    c.restore()
    a = math.radians(rot); co, si = math.cos(a), math.sin(a)
    return [(x + (px * co - py * si) * s, y + (px * si + py * co) * s) for (px, py) in ((-205, -40), (205, -40))]

def _star(r_out, r_in, n, rot, seed, jag=.28):
    r = random.Random(seed); pts = []
    for i in range(n * 2):
        a = math.radians(rot + i * 180.0 / n); rr = r_out * (1 + r.uniform(-jag, jag)) if i % 2 == 0 else r_in * (1 + r.uniform(-.15, .15))
        pts.append((math.cos(a) * rr, math.sin(a) * rr))
    return poly(pts)

def muzzle_flash(c, x, y, s=1.0, ang=0.0, shape=0):
    """the drawn flash at a muzzle (x, y) pointing ang degrees (0 = right): a jagged star pushed forward of the muzzle, orange rim, pale yellow
    heart, ink line, and a white-hot core. Three shapes (0, 1, 2), swapped every shot so it flickers like the reference's drawn gun fire."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.save(); c.translate(46 + 10 * shape, 0); c.scale(1.75 - .2 * shape, 1.0)
    out = _star(74 - 8 * shape, 28, 7 + shape, shape * 23 + 4, shape + 1); c.drawPath(out, fillp(C("#ff9a2e"))); c.drawPath(out, strokep(INK, 4.5))
    inn = _star(44 - 4 * shape, 17, 6, shape * 31 + 14, shape + 11); c.drawPath(inn, fillp(C("#fff1a8")))
    c.restore()
    for k in range(3):                                                    # two short side spikes, the gas leaving the flash hider
        a = math.radians((-1) ** k * (38 + 14 * ((shape + k) % 3))); L_ = 50 + 12 * ((shape * 2 + k) % 3)
        p = poly([(0, -6), (math.cos(a) * L_, math.sin(a) * L_), (0, 6)]); c.drawPath(p, fillp(C("#ffc65a"))); c.drawPath(p, strokep(INK, 3))
    c.drawCircle(4, 0, 15, fillp(C("#fffbe8")))
    c.restore()

def fire_light(c, x, y, r, a):
    """the flash lighting its surroundings: a warm pool of light added over everything round the muzzle (screen blend), r px across"""
    sh = skia.GradientShader.MakeRadial(skia.Point(x, y), r, [C("#fff0b8", int(a)), C("#ffb060", int(a * .45)), C("#ff9040", 0)], [0, .45, 1])
    c.drawCircle(x, y, r, skia.Paint(Shader=sh, BlendMode=skia.BlendMode.kScreen, AntiAlias=True))

def dirt_kick(c, x, y, s=1.0, age=0, seed=0):
    """a bullet striking the ground: clods thrown up and a dust puff that spreads and fades (age 0..16 frames)"""
    if age < 0 or age > 16: return
    r = random.Random(seed); u = age / 16.0
    rad = (14 + 46 * u) * s; al = int(190 * (1 - u))
    blob = union(oval(x, y - rad * .6, rad * .8, rad * .7), union(oval(x - rad * .6, y - rad * .2, rad * .6, rad * .45), oval(x + rad * .6, y - rad * .25, rad * .6, rad * .45)))
    c.drawPath(blob, fillp(C("#c8a878", al))); c.drawPath(blob, strokep(C("#6a4e30", int(al * .8)), 2.5 * s))
    for i in range(6):
        vx = r.uniform(-5, 5) * s; vy = -r.uniform(7, 13) * s; px = x + vx * age; py = y + vy * age + .95 * s * age * age
        if py > y + 4: continue
        c.drawCircle(px, py, r.uniform(3, 6) * s, fillp(C("#5a3e24")))

def gun_fire(c, lf, mx, my, ex, ey, s=1.0, ang=0.0, cycle=24, burst=10, every=3, seed=0, side=1, smoke_up=-1.0, on=True, light_r=520, big=True):
    """everything a Lewis gun firing a burst shows, for frame lf of the shot: the muzzle flash at (mx, my) on each shot frame and the one after
    (three drawn shapes in turn), small sparks, puffs of smoke that drift up and back and fade, brass cases thrown from the receiver at (ex, ey)
    that arc and fall. Bursts: `burst` frames of every `cycle` fire one round every `every` frames. All local to the gun: no screen flash.
    Returns the recoil (px, along the barrel, backwards) for this frame: 3 on a shot frame, easing to 0 in 2 frames."""
    shots = [t for t in range(0, lf + 1) if (t % cycle) < burst and (t % cycle) % every == 0] if on else []
    a = math.radians(ang); ux, uy = math.cos(a), math.sin(a)
    if big:                                                               # lead's note: the kit's BIG gunshot (same size and style as A's shots 3/21)
        last = max(shots, default=-99); k = lf - last
        if k <= 1: fire_light(c, mx - ux * 120 * s, my - uy * 120 * s, light_r * (1.0 if k == 0 else .75), 170 if k == 0 else 90)   # lights gunner, gun, ground
        E._gunfire_big(c, lf, shots, mx, my, s, ang, 1, (ex, ey), True, True, seed)
        return {0: 3.0, 1: 1.6, 2: .6}.get(k, 0.0)
    for t in shots:                                                       # smoke, oldest first (under the newer puffs)
        age = lf - t
        if age < 1 or age > 34: continue
        r = random.Random(seed * 997 + t); u = age / 34.0
        px = mx + ux * (40 + 50 * u) * s - side * 70 * u * s + r.uniform(-12, 12) * s; py = my + uy * 40 * s + smoke_up * 90 * u * s + r.uniform(-8, 8) * s
        rad = (16 + 40 * u) * s; al = int(150 * (1 - u) ** 1.4)
        if al <= 4: continue
        c.drawOval(skia.Rect.MakeLTRB(px - rad, py - rad * .8, px + rad, py + rad * .8), skia.Paint(Color=C("#efeadf", al), AntiAlias=True))   # cheap puffs: plain ovals
        c.drawOval(skia.Rect.MakeLTRB(px - rad, py - rad * .8, px + rad, py + rad * .8), skia.Paint(Color=C("#8a8478", int(al * .6)), AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=2.5 * s))
        c.drawOval(skia.Rect.MakeLTRB(px + rad * .1, py - rad * .3, px + rad * 1.3, py + rad * .7), skia.Paint(Color=C("#efeadf", int(al * .8)), AntiAlias=True))
    for t in shots:                                                       # brass cases: out of the side, up, then falling and turning
        age = lf - t
        if age < 0 or age > 18: continue
        r = random.Random(seed * 131 + t); vx = side * r.uniform(5, 9) * s; vy = -r.uniform(9, 14) * s
        x = ex + vx * age; y = ey + vy * age + .9 * s * age * age
        c.save(); c.translate(x, y); c.rotate(r.uniform(0, 360) + 40 * age); c.scale(s, s)
        c.drawPath(rect(-9, -4, 9, 4, 2), fillp(C(BRASS))); c.drawPath(rect(-9, -4, 9, 4, 2), strokep(INK, 2.2)); c.drawRect(skia.Rect.MakeLTRB(5, -4, 9, 4), fillp(C("#a8822e")))
        c.restore()
    last = max([t for t in shots if t <= lf], default=-99); k = lf - last
    if k <= 1:                                                            # the flash, its sparks and a small warm glow round the muzzle
        n = shots.index(last); shape = n % 3
        fire_light(c, mx + ux * 40 * s, my + uy * 40 * s, light_r * (1.0 if k == 0 else .8), 150 if k == 0 else 80)
        muzzle_flash(c, mx, my, s * (1.25 if k == 0 else .85), ang, shape)
        r = random.Random(seed * 53 + last)
        for i in range(5):
            b = a + r.uniform(-.7, .7); d0 = r.uniform(70, 120) * s; d1 = d0 + r.uniform(20, 46) * s
            c.drawLine(mx + math.cos(b) * d0, my + math.sin(b) * d0, mx + math.cos(b) * d1, my + math.sin(b) * d1, strokep(C("#ffe27a"), 4 * s))
    return {0: 3.0, 1: 1.6, 2: .6}.get(k, 0.0)

def fire_shots(lf, cycle=24, burst=10, every=3, back=40):
    """the frames (relative to the shot) on which a round was fired, up to lf, for the same burst pattern as gun_fire (for hits and dirt kicks)"""
    return [t for t in range(max(0, lf - back), lf + 1) if (t % cycle) < burst and (t % cycle) % every == 0]

def fire_shake(lf, cycle=24, burst=10, every=3, amp=4.0, seed=0, decay=7):
    """a small camera shake from a burst (user: 'a little bit, not too much'): each round kicks the frame amp px in its own direction,
    decaying smoothly over `decay` frames; gone a few frames after the burst. Returns (dx, dy) to add to st['shake']."""
    dx = dy = 0.0
    for t in fire_shots(lf, cycle, burst, every, decay + 1):
        age = lf - t
        if age > decay: continue
        r = random.Random(seed * 71 + t); th = r.uniform(0, 2 * math.pi); k = amp * (1 - age / float(decay)) ** 2 * (1 if age else .7)
        dx += math.cos(th) * k; dy += math.sin(th) * k * .8
    m = math.hypot(dx, dy); lim = amp * 1.5
    if m > lim: dx, dy = dx * lim / m, dy * lim / m
    return dx, dy

def sign_arm2(c, sh, hx, hy, s=1.0, pen_dx=0.0, sleeve="#3e3a46"):
    """Pearce's arm out of the telegram pile, signing, joined to him: the sleeve from his shoulder (sh, inside the pile) with an elbow down to the
    hand on the form; the shirt cuff, the dip pen, the glove hand gripping it. Two telegrams lie over the shoulder so the arm comes OUT of the pile."""
    px = hx + pen_dx
    reach_arm(c, sh, (px - 30 * s, hy - 4 * s), s, sleeve=sleeve, cuff="#f2efe6", kind=None, bend=-1, w=60)
    draw_hand(c, px + 6 * s, hy + 26 * s, 160, "grip", False, 1.0 * s, layer="back")
    c.drawLine(px + 30 * s, hy - 70 * s, px + 50 * s, hy + 40 * s, strokep(INK, 16 * s)); c.drawLine(px + 30 * s, hy - 70 * s, px + 50 * s, hy + 40 * s, strokep(C("#2a3a5a"), 9 * s))
    draw_hand(c, px + 6 * s, hy + 26 * s, 160, "grip", False, 1.0 * s, layer="front")
    E.telegram(c, sh[0] - 10, sh[1] - 10, s * .9, rot=-18, word=True, seed=91); E.telegram(c, sh[0] + 50, sh[1] + 30, s * .8, rot=24, word=False, seed=92)

LEDGER_COLS = ("#2e4a3a", "#5a2a26", "#3a3a52", "#2e4a3a", "#6a4a2a", "#34503e", "#4a2a3a", "#2e4a3a", "#5a2a26")
def ledger_stack(c, x0, y_bottom, w=400, n=9, bh=150, labels=(("57,034",), ("6 MONTHS",)), label_at=(1, 2), seed=5):
    """RR-04: the bounty ledgers as a STACK of thick bound books lying flat, rising out of the frame, so it reads as books at a glance:
    each its own cloth colour, a spine facing us with rounded ends and two gold bands, the cream page block on its right side with page lines,
    each book a few px off the one under it. labels go on the spines of the books in label_at (a leather label lettered in gold).
    (x0, y_bottom) = the near bottom left of the lowest book. Returns the right edge points of each book (for the hands)."""
    r = random.Random(seed); edges = []; y = y_bottom
    for i in range(n):
        off = r.uniform(-12, 12); bx0 = x0 + off; bx1 = bx0 + w - r.uniform(0, 16); yt = y - bh + r.uniform(-6, 6)
        pages = poly([(bx1 - 8, yt + 6), (bx1 + 30, yt - 18), (bx1 + 30, y - 24), (bx1 - 8, y)]); box(c, pages, "#efe4c6", INK, 5)
        c.save(); c.clipPath(pages, doAntiAlias=True)
        for k in range(int((y - yt) / 6)): c.drawLine(bx1 - 8, yt + 6 + k * 6, bx1 + 30, yt - 18 + k * 6, strokep(C("#c8b994"), 1.4))
        c.restore()
        top = poly([(bx0 + 10, yt + 4), (bx0 + 44, yt - 20), (bx1 + 30, yt - 18), (bx1 - 8, yt + 6)]); box(c, top, "#efe4c6", INK, 4)
        sp = rect(bx0, yt, bx1, y, 22); col = LEDGER_COLS[i % len(LEDGER_COLS)]
        c.drawPath(moved(sp, 10, 8), fillp(C("#000000", 60), 5))
        g = Group(); g.part(sp, C(col), shade_of(col, .55), amount=12, hi=C("#ffffff", 40)); g.draw(c)
        for xx in (bx0 + 36, bx1 - 50):                                      # the raised bands, gold tooled
            c.drawRect(skia.Rect.MakeLTRB(xx, yt + 10, xx + 10, y - 10), fillp(C("#c8a04a"))); c.drawRect(skia.Rect.MakeLTRB(xx + 18, yt + 10, xx + 22, y - 10), fillp(C("#c8a04a")))
        if i in label_at:
            t = labels[label_at.index(i)][0]; lab = rect(bx0 + 70, yt + 22, bx1 - 80, y - 22, 6); box(c, lab, "#7a2a22", INK, 4)
            c.drawPath(rect(bx0 + 78, yt + 30, bx1 - 88, y - 30, 4), strokep(C("#c8a04a"), 3))
            f = font("ROCKEB.TTF", (y - yt - 60) / .72 * .62); tw = f.measureText(t); mw = (bx1 - 80) - (bx0 + 70) - 30
            if tw > mw: f = font("ROCKEB.TTF", f.getSize() * mw / tw); tw = f.measureText(t)
            c.drawString(t, (bx0 + 70 + bx1 - 80) / 2 - tw / 2, (yt + y) / 2 + f.getSize() * .36, f, fillp(C("#e8c870")))
        edges.append((bx1 + 30, (yt + y) / 2)); y = yt
    return edges

# ------------------------------------------------------------ eyes that slide (RR-04): one pair of eyes, the oval moved inside the eye
_draw_face_kit = doodle.draw_face
def _draw_face_look(c, yaw, pitch, eyes, brows, mouth, *a, **k):
    """kit draw_face plus eyes "look:gx,gy": the same solid oval as the kit's looking eyes, at any offset (so a glance is a slide, not a dissolve)"""
    if isinstance(eyes, str) and eyes.startswith("look:"):
        gx, gy = (float(v) for v in eyes[5:].split(","))
        _draw_face_kit(c, yaw, pitch, "none", brows, mouth, *a, **k)
        for s_ in (-1, 1):
            x, y, kk, vis = doodle.on_head(s_ * 30, 6, yaw, pitch)
            if vis: rx, ry = 10 * max(kk, .4), 14; c.drawPath(oval(x + gx, y + gy, rx * (1 - .08 * min(1, abs(gx) / 13)), ry), fillp(INK))
        return
    return _draw_face_kit(c, yaw, pitch, eyes, brows, mouth, *a, **k)
if not getattr(doodle, "_eb_look", False):
    doodle.draw_face = _draw_face_look; doodle._eb_look = True
