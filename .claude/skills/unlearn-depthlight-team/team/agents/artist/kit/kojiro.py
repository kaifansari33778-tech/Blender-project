"""Kojiro and Ganryujima: the new drawings for shots 43-61 of the Musashi Short (Artist C, 2026-12-05).

Imports the story kit (musashi.py, musashi_fights_a.py, kyoto2.py) and never edits it. Everything here is a pure function of the canvas,
so the build (video/musashi/build/shots_full_c.py) keeps each drawing as a layer and only places it per frame.

  places : port_wall, sky_sea, beach_low, strait_low, island_top, planks_top, sand_top
  props  : poster, oar_sword, nodachi (blade_draw kind 'nodachi'), saya_prop, fan, boat_side (kit boat), boat_top, rope_line
  people : poses (kj_*, ms_*), EXPR additions, head_back_k (Kojiro's head from 3/4 behind), jaw_drop, steam, crack_skull, top_head,
           foot_top (a sandalled foot from above), swallow, gull
  UI     : loading_bar, rosette, ruler_bar, ghost_blade, place_tag, arrow
"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import skia
import musashi_fights_a as FA
from musashi_fights_a import *            # actor, wield, blade_draw, glow, rimmed, tinted, sil, tag, name_tag, title, font, F_IMPACT ...
import musashi as MS
import mithridates as M
import doodle
from doodle import inter
import kyoto2 as KY                        # spray, jet, pool, stump, sparks, flash_line, wail

RED_BAND = FA.RED_BAND
SAND, SAND_D, SAND_L, WET = "#ecd9ac", "#c9b083", "#fbf0d2", "#b8a27a"
SEA, SEA_D, SEA_L = "#3aa6c8", "#1f6f96", "#bfeef6"
SKY_T, SKY_B = "#4f9fd8", "#d6eef6"

# ------------------------------------------------------------ faces (every face acts)
M.EXPR.update({
    "kj_arrogant": dict(eyes="half", brows=("flat", "up"), mouth="smirk"),
    "kj_smug_shut": dict(eyes="closed", brows="up", mouth="smirk"),
    "kj_irritated": dict(eyes="angry", brows="angry", mouth="frown"),
    "kj_rage": dict(eyes="angry", brows="angry", mouth="shout", sweat=True),
    "kj_seethe": dict(eyes="angry", brows="angry", mouth="grit"),
    "kj_squint_scream": dict(eyes="squeeze", brows="angry", mouth="shout"),
    "kj_terror": dict(eyes="pin", brows="sad", mouth="shout", sweat=True),
    "kj_shock": dict(eyes="wide", brows="up", mouth="o", sweat=True),
    "kj_dead": dict(eyes="x", brows="sad", mouth="wavy"),
    "ms_peek": dict(eyes=("closed", "camera"), brows=("flat", "flat"), mouth="flat"),
    "ms_smug": dict(eyes="half", brows=("flat", "up"), mouth="smirk"),
    "kj_smug": dict(eyes="half", brows="up", mouth="smirk"),
    "bm_neutral": dict(eyes="dot", brows="flat", mouth="flat"),
    "ms_focus": dict(eyes="down", brows="angry", mouth="flat"),
    "ms_sleep": dict(eyes="closed", brows="flat", mouth="o"),
    "ms_wink": dict(eyes=("closed", "camera"), brows=("flat", "up"), mouth="smirk"),
    "ms_calm": dict(eyes="dot", brows="flat", mouth="flat"),
    "ms_smirk_brow": dict(eyes="half", brows=("flat", "up"), mouth="smirk"),
    "ms_focus_tongue": dict(eyes="down", brows="angry", mouth="smirk"),
    "ms_grit_up": dict(eyes="angry", brows="angry", mouth="grit"),
    "ms_cold": dict(eyes="half", brows="angry", mouth="flat"),
    "bm_worried": dict(eyes="up", brows="sad", mouth="wavy", sweat=True),
    "bm_exasp": dict(eyes="squeeze", brows="sad", mouth="frown", sweat=True),
    "bm_impressed": dict(eyes="sparkle", brows="up", mouth="o"),
    "tw_excited": dict(eyes="sparkle", brows="up", mouth="open"),
    "tw_gasp": dict(eyes="wide", brows="up", mouth="o"),
    "cr_bored": dict(eyes="lidded", brows="flat", mouth="flat"),
    "cr_yawn": dict(eyes="squeeze", brows="up", mouth="shout"),
    "cr_flinch": dict(eyes="squeeze", brows="sad", mouth="wavy", sweat=True),
    "cr_alarm": dict(eyes="wide", brows="sad", mouth="o", sweat=True),
    "cr_frozen": dict(eyes="pin", brows="up", mouth="flat"),
    "cr_shock": dict(eyes="wide", brows="up", mouth="o"),
})

# ------------------------------------------------------------ arm poses (elbow, wrist, hand) for a figure facing right; mirrored for face -1
def hb(o): return ((-o - 4, 86), (-o + 6, 168), "open")
_P = M._poses
def _poses_k(o):
    return {
        "kj_hilt": dict(a=((-80, -60), (-170, -200), "grip"), b=((60, 84), (40, 150), "fist"), head_rot=-6, rot=-2),       # hand back over the far shoulder on the hilt
        "kj_out": dict(a=((100, -10), (190, -40), "grip"), b=((-60, 84), (-40, 150), "open"), head_rot=-8, rot=-4),      # the sweep done: blade out high and forward
        "kj_flick": dict(a=((100, -60), (176, -150), "grip"), b=((-50, 84), (-30, 150), "fist"), head_rot=-6),              # flick up past the face
        "kj_sheathe": dict(a=((o + 40, 70), (o + 10, 110), "grip"), b=((-o + 30, 90), (o - 30, 150), "fist"), head_rot=8),  # sliding it home at the hip
        "kj_fold": dict(a=((o + 16, 90), (-10, 110), "fist"), b=((-o - 16, 90), (10, 100), "fist")),
        "kj_windup": dict(a=((-80, -30), (-150, -120), "fist"), b=((70, 70), (120, 20), "grip"), rot=-6, head_rot=4),      # the scabbard cocked back high
        "kj_release": dict(a=((100, -60), (190, -150), "open"), b=((70, 70), (120, 20), "grip"), rot=8, head_rot=-6),      # flung forward, hand open
        "kj_hold_up": dict(a=((80, 60), (150, 10), "grip"), b=((-o, 84), (-o - 6, 158), "fist")),                          # (back view) the drawn sword held up
        "kj_charge": dict(a=((90, -10), (150, -90), "grip"), b=((70, 20), (130, -70), "grip"), rot=6, head_rot=4),         # both hands, the blade rising
        "kj_top": dict(a=((50, -70), (30, -190), "grip"), b=((80, -40), (60, -176), "grip"), rot=-4, head_rot=-4),        # top of the swing, over the head
        "kj_cower": dict(a=((80, -20), (110, -130), "open"), b=((-80, -10), (-120, -110), "open"), head_rot=-10),         # both hands thrown up, looking up
        "kj_drop": dict(a=((100, 40), (170, 90), "open"), b=((-90, 40), (-160, 90), "open"), rot=4),                     # hands opening, the sword falling
        "ms_behind": dict(a=((o + 4, 90), (o - 40, 160), None), b=((-o - 4, 90), (-o + 40, 160), None)),                  # hands behind the back
        "ms_oar_up": dict(a=((90, 40), (160, 0), "grip"), b=((60, 70), (120, 40), "grip"), rot=2),                         # the oar-sword held up in front
        "ms_seat_up": dict(a=((70, -60), (40, -190), "grip"), b=((-60, -60), (-40, -190), "grip"), head_rot=-6),          # seated, both fists up over the head
        "ms_low_oar": dict(a=((o + 30, 70), (o + 60, 140), "grip"), b=hb(o)),                                             # the oar-sword in one hand, low
        "ms_leap_up": dict(a=((40, -70), (-10, -190), "grip"), b=((-30, -70), (-60, -180), "grip"), head_rot=-2),         # both hands overhead, the oar back
        "ms_sleep": dict(a=((110, -50), (40, -130), None), b=((-110, -50), (-40, -130), None)),                           # hands behind the head
        "ms_walk_loose": dict(a=((o + 20, 80), (o + 40, 150), "grip"), b=hb(o)),
        "bm_row": dict(a=((80, 0), (160, -30), "grip"), b=((70, 30), (150, 10), "grip"), rot=6),
        "bm_shade": dict(a=((90, -30), (40, -110), "flat"), b=((70, 30), (150, 10), "grip"), head_rot=-10),                 # a hand shading the eyes, glancing up at the sun
        "cr_fan": dict(a=((o + 30, 40), (60, -40), "grip"), b=hb(o)),
        "cr_mouth": dict(a=((60, 50), (14, -24), "open"), b=((-60, 50), (-14, -10), "open")),
        "cr_point": dict(a=((90, -20), (190, -70), "point"), b=hb(o)),
        "kj_dead_lie": dict(a=((o + 46, 86), (o + 90, 172), "open"), b=((-o - 40, 90), (-o - 70, 176), "open"), head_rot=18),    # lying flat, seen from above: arms at rest on the sand
        "cr_cheeks": dict(a=((60, 30), (36, -84), "open"), b=((-60, 30), (-36, -84), "open")),
    }
M._poses = lambda o: dict(_P(o), **_poses_k(o)); M.POSES = sorted(M._poses(70))

# Kojiro in line with the cast (Critic, full review v1: "stretched too tall"): the mid build and a slightly shorter robe, still a little taller than Musashi
def _kojiro_cast(view, d, sword="back"):
    sp = MS._kojiro(view, d, sword); sp["body"] = dict(sp["body"], build="mid", length=548); sp["scale"] = 1.03; return sp
M.CAST["kojiro"] = _kojiro_cast; MS.CAST["kojiro"] = _kojiro_cast

# ------------------------------------------------------------ small helpers
def _rr(seed): return random.Random(seed)
def lettering(c, s, x, y, size, fill="#ffffff", edge="#0c090b", rot=0.0, align="c", fnt=None, ew=None):
    f = font(fnt or F_IMPACT, size); w = f.measureText(s)
    x0 = x - w / 2 if align == "c" else (x - w if align == "r" else x)
    c.save(); c.translate(x, y); c.rotate(rot); c.translate(-x, -y)
    c.drawString(s, x0 + size * .06, y + size * .08, f, fillp(C("#000000", 110)))
    c.drawString(s, x0, y, f, strokep(C(edge), ew or size * .2)); c.drawString(s, x0, y, f, fillp(C(fill)))
    c.restore(); return w
def arrow(c, pts, col="#fbf3dc", w=14):
    p = smooth(pts, False); c.drawPath(p, strokep(INKB, w + 10)); c.drawPath(p, strokep(C(col), w))
    (x0, y0), (x1, y1) = pts[-2], pts[-1]; a = math.atan2(y1 - y0, x1 - x0)
    hd = poly([(x1 + math.cos(a) * 30, y1 + math.sin(a) * 30), (x1 + math.cos(a + 2.3) * 40, y1 + math.sin(a + 2.3) * 40), (x1 + math.cos(a - 2.3) * 40, y1 + math.sin(a - 2.3) * 40)])
    c.drawPath(hd, strokep(INKB, 9)); c.drawPath(hd, fillp(C(col)))
def place_tag(c, s, x, y, size=62, rot=-4): tag(c, s, x, y, size, rot)

# ============================================================ PLACES
def port_wall(c):
    """a port-town wall at noon: weathered vertical planks with grain and nails, a tiled eave at the top, old bills pasted about, a dirt street at the foot"""
    MS._light((0.5, -1.0)); r = _rr(43)
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), fillp(C("#9a7a58")))
    x = -20
    while x < W + 20:                                                   # planks
        w = r.uniform(96, 130); col = r.choice(["#a88660", "#9c7a56", "#b08e66", "#a07e5a"])
        box(c, rect(x, 120, x + w, 1600), col, False)
        for k in range(4):
            gx = x + r.uniform(12, w - 12); hand_line(c, gx, r.uniform(150, 600), gx + r.uniform(-6, 6), r.uniform(800, 1550), C(hexmix(col, "#3a2414", .35)), 3)
        for ny in (300, 1100): c.drawCircle(x + w / 2, ny, 6, fillp(C("#3a2a22")))
        c.drawRect(skia.Rect.MakeLTRB(x + w - 6, 120, x + w, 1600), fillp(C("#4a3220")))
        x += w
    box(c, rect(-20, 1560, W + 20, 1640), "#6a4a30", INKB, 7)                # sill beam
    vgrad(c, (0, 1640, W, H), "#c8a878", "#a88458")                            # the street
    for k in range(40):
        yy = 1660 + r.random() ** 1.3 * 260; xx = r.uniform(0, W); rr = 4 + (yy - 1640) / 30
        c.drawPath(oval(xx, yy, rr * 1.6, rr * .7), fillp(C("#8a6a44")))
    box(c, rect(-20, -20, W + 20, 120), "#3a3036", INKB, 8)                    # the eave's tiles
    for k in range(13): xx = -20 + k * 90; c.drawPath(smooth([(xx, 120), (xx + 45, 140), (xx + 90, 120)], False), strokep(INKB, 8))
    c.drawRect(skia.Rect.MakeLTRB(0, 140, W, 260), fillp(C("#1c1018", 90)))   # the eave's shadow on the wall
    for (bx, by, bw, bh, rot, cols) in ((40, 330, 200, 280, -4, 3), (800, 300, 230, 300, 5, 4), (60, 1120, 210, 240, 3, 2), (830, 1100, 200, 260, -3, 3)):
        c.save(); c.translate(bx + bw / 2, by + bh / 2); c.rotate(rot)
        p = poly([(-bw / 2, -bh / 2), (bw / 2, -bh / 2 + 4), (bw / 2 - 6, bh / 2), (-bw / 2 + 30, bh / 2 - 2), (-bw / 2 + 10, bh / 2 - 30)])
        c.drawPath(moved(p, 5, 6), fillp(C("#2a1a10", 80))); c.drawPath(p, fillp(C("#e8dcc0"))); c.drawPath(p, strokep(INKB, 4))
        for k in range(cols): xx = bw / 2 - 34 - k * 46; c.drawLine(xx, -bh / 2 + 30, xx + 4, bh / 2 - 40 - (k % 2) * 30, strokep(C("#3a3036"), 8))
        c.restore()
    vignette(c, 40, "#2a1408")

def poster(c, x0, y0, x1, y1, portrait=None, silhouette=None):
    """the fight bill: cream paper, a red border, THE BIG FIGHT; portrait(c) and silhouette(c) are drawn by the caller in screen units inside
    the paper (the silhouette's sword may run off the paper's edge: it is drawn after the paper, unclipped)"""
    p = poly([(x0, y0), (x1, y0 + 6), (x1 - 4, y1), (x0 + 6, y1 - 4)])
    c.drawPath(moved(p, 10, 14), fillp(C("#1a0c06", 110))); c.drawPath(p, fillp(C("#f3e6c4"))); c.drawPath(p, strokep(INKB, 8))
    q = poly([(x0 + 24, y0 + 26), (x1 - 24, y0 + 30), (x1 - 28, y1 - 24), (x0 + 30, y1 - 28)]); c.drawPath(q, strokep(C("#b8262a"), 12))
    c.save(); c.clipPath(q, doAntiAlias=True)
    lettering(c, "THE BIG FIGHT", (x0 + x1) / 2, y0 + 170, 112, "#c0282a", "#1a0c06")
    c.drawRect(skia.Rect.MakeLTRB(x0, y0 + 200, x1, y0 + 214), fillp(C("#1a0c06")))
    if portrait: portrait(c)
    c.restore()
    if silhouette: silhouette(c)
    for (px, py) in ((x0 + 30, y0 + 30), (x1 - 30, y0 + 34), (x0 + 36, y1 - 32), (x1 - 34, y1 - 30)):     # tacks
        c.drawCircle(px, py, 11, fillp(C("#6a6a72"))); c.drawCircle(px, py, 11, strokep(INKB, 4))

def sky_sea(c, HZ=1500, sun=None, gull=True, hills=True):
    """open sky over the strait seen from low: deep blue to pale at the horizon, flat clouds, far hills, the sea's band below"""
    MS._light((0.5, -1.0))
    vgrad(c, (0, 0, W, HZ), SKY_T, SKY_B)
    for (x_, y_, s_, sd) in ((200, 300, 1.3, 4), (820, 520, 1.0, 5), (420, 900, .8, 7), (900, 1150, .7, 2)): cloud(c, x_, y_, s_, "#ffffff", "#cfe3f2", sd)
    if sun: glow(c, sun[0], sun[1], 520, "#fffbe0", 190); c.drawCircle(sun[0], sun[1], 80, fillp(C("#fffdf0")))
    if hills: MS.mountains(c, HZ, "#8fb2c4", seed=11, hgt=90)
    vgrad(c, (0, HZ, W, H), "#7fcfe0", "#2a86ae"); hand_line(c, 0, HZ, W, HZ, C("#5a90a8"), 5)
    MS.waves(c, HZ + 12, H, "#2e8fb0", "#c8f0f6", n=50, seed=4)
    if gull:
        for (gx, gy, gs) in ((760, 380, 1.0), (300, 640, .7)): gull_m(c, gx, gy, gs)

def gull_m(c, x, y, s=1.0):
    p = smooth([(x - 60 * s, y + 6 * s), (x - 30 * s, y - 16 * s), (x, y), (x + 30 * s, y - 16 * s), (x + 60 * s, y + 6 * s)], False)
    c.drawPath(p, strokep(INKB, 12 * s)); c.drawPath(p, strokep(C("#ffffff"), 5 * s))

def beach_low(c, HZ=900, shore=1060, seed=7, pines=True, prints=True, boats=False):
    """Ganryujima's beach from a low eye: sky, the far shore across the strait, the sea, wet dark sand at the waterline, dry pale sand toward us with
    footprints, pebbles and dune grass. Light: noon sun high to the right."""
    MS._light((0.5, -1.0)); r = _rr(seed)
    vgrad(c, (0, 0, W, HZ), SKY_T, SKY_B)
    for (x_, y_, s_, sd) in ((180, 260, 1.2, 4), (820, 420, .9, 5), (520, 640, .6, 3)): cloud(c, x_, y_, s_, "#ffffff", "#cfe3f2", sd)
    MS.mountains(c, HZ, "#93b4c4", seed=13, hgt=110); MS.mountains(c, HZ + 4, "#7a9cae", seed=17, hgt=50)
    vgrad(c, (0, HZ, W, shore), "#86d2e2", "#3a9ec2"); hand_line(c, 0, HZ, W, HZ, C("#5a90a8"), 4)
    MS.waves(c, HZ + 10, shore - 10, "#2e8fb0", "#d0f4f8", n=36, seed=seed)
    if boats:
        for (bx, bs) in ((160, .12), (930, .1)): MS.boat(c, bx, HZ + 26, bs, 1)
    wet = smooth([(-40, shore - 8), (300, shore + 6), (700, shore - 4), (1120, shore + 8), (1120, shore + 70), (-40, shore + 60)], k=.2)
    vgrad(c, (0, shore - 10, W, H), WET, SAND)
    c.drawPath(wet, fillp(C("#a8926a")))
    c.drawPath(smooth([(-40, shore - 8), (300, shore + 6), (700, shore - 4), (1120, shore + 8)], False), strokep(C("#f4fbfb"), 8))   # foam line
    c.drawRect(skia.Rect.MakeLTRB(0, shore + 70, W, H), fillp(C(SAND)))
    vgrad(c, (0, shore + 60, W, shore + 220), "#cdb488", SAND)
    for k in range(70):                                                 # ripple marks and pebbles growing toward us
        t = r.random() ** 1.3; yy = shore + 90 + t * (H - shore - 90); s = .4 + 1.6 * t; xx = r.uniform(-40, W + 40)
        if k % 3: c.drawPath(smooth([(xx - 40 * s, yy), (xx, yy - 6 * s), (xx + 40 * s, yy)], False), strokep(C("#c9ad7e"), 3 + 2 * s))
        else: c.drawPath(oval(xx, yy, 7 * s, 4 * s), fillp(C("#8a7a64"))); c.drawPath(oval(xx - 2 * s, yy - 2 * s, 3 * s, 1.5 * s), fillp(C("#e8dcc8")))
    if prints:
        for k in range(9):
            t = k / 9; xx = 520 + 90 * math.sin(k * 1.3) + (k % 2) * 40; yy = shore + 110 + t ** 1.4 * 700; s = .5 + t * 1.3
            c.drawPath(oval(xx, yy, 16 * s, 7 * s), fillp(C("#b89a6a"))); c.drawPath(oval(xx, yy - 2 * s, 14 * s, 5 * s), strokep(C("#8a7048"), 2 * s))
    if pines:
        for (px, ps, fl) in ((40, .55, 1), (1060, .6, -1)): MS.jp_pine(c, px, shore + 40, ps, col="#3a6a52", trunk="#5a4434", seed=5 + fl, flip=fl)
    for k in range(14):                                                 # dune grass tufts
        xx = r.choice([r.uniform(-20, 260), r.uniform(820, 1100)]); yy = r.uniform(shore + 120, H - 40); s = .6 + (yy - shore) / 900
        for j in range(5): c.drawPath(poly([(xx + j * 7 * s - 4, yy), (xx + j * 7 * s + r.uniform(-14, 14) * s, yy - r.uniform(30, 70) * s), (xx + j * 7 * s + 4, yy)]), fillp(C(r.choice(["#7a8a4a", "#9aa05a", "#6a7a3e"]))))
    vignette(c, 26, "#14283a")

def strait_low(c, HZ=640, seed=3):
    """the calm strait at water level: sky, a far coast, a wide flat sea with long glints"""
    MS._light((0.5, -1.0)); r = _rr(seed)
    vgrad(c, (0, 0, W, HZ), SKY_T, "#e2f2f4")
    for (x_, y_, s_, sd) in ((240, 200, 1.1, 4), (840, 360, .8, 5)): cloud(c, x_, y_, s_, "#ffffff", "#cfe3f2", sd)
    MS.mountains(c, HZ, "#9ab8c6", seed=21, hgt=120); MS.mountains(c, HZ + 2, "#86a6b6", seed=23, hgt=50)
    vgrad(c, (0, HZ, W, H), "#9adcea", "#2a80a6"); hand_line(c, 0, HZ, W, HZ, C("#6a9ab0"), 4)
    for k in range(60):
        t = r.random() ** 1.1; yy = HZ + 10 + t * (H - HZ - 10); L = 20 + 160 * t; xx = r.uniform(-40, W + 40)
        c.drawPath(capsule(xx - L / 2, yy, xx + L / 2, yy, 2 + 4 * t), fillp(C(r.choice(["#d6f6fa", "#b6e6f0", "#1f6a90"]), 220)))
    glow(c, 860, 120, 420, "#fffbe8", 140)

def island_top(c, seed=9):
    """Ganryujima straight down from high: a deep sea, wave marks, the small island (sand, scrub, pines), a roped square of sand, a few boats
    off the far shore. Returns the anchors (rope square, crowd row, the red dot's spot)."""
    MS._light((0.4, -0.9)); r = _rr(seed)
    vgrad(c, (0, 0, W, H), "#1f78a8", "#155a86")
    for k in range(140):
        xx, yy = r.uniform(-40, W + 40), r.uniform(-40, H + 40); L = r.uniform(30, 70)
        c.drawPath(smooth([(xx - L, yy), (xx - L * .3, yy - 8), (xx + L * .3, yy - 2), (xx + L, yy - 9)], False), strokep(C("#5ab6d8", 170), 4))
    isl = smooth([(300, 520), (520, 430), (760, 470), (880, 640), (860, 900), (760, 1080), (560, 1120), (360, 1060), (230, 880), (220, 680)], k=.18)
    c.drawPath(moved(isl, 0, 0), strokep(C("#7fd8e6"), 70))                         # shallows
    c.drawPath(isl, strokep(C("#e8f8f8"), 18))                                       # surf
    c.drawPath(isl, fillp(C(SAND))); c.drawPath(isl, strokep(INKB, 7))
    scrub = smooth([(330, 560), (520, 480), (720, 520), (800, 620), (640, 640), (480, 610), (360, 680)], k=.2)
    c.drawPath(scrub, fillp(C("#7a9a5a"))); c.drawPath(scrub, strokep(C("#4a6a3a"), 5))
    for (px, py, pr) in ((380, 600, 70), (520, 540, 60), (690, 560, 74), (780, 660, 56), (300, 760, 50)):   # pines from above: round pads, a dark side
        c.drawPath(oval(px + 22, py + 26, pr, pr * .85), fillp(C("#1a2a20", 120)))
        p = oval(px, py, pr, pr * .9)
        for k in range(6): a = k * 1.05; p = union(p, oval(px + math.cos(a) * pr * .7, py + math.sin(a) * pr * .6, pr * .45, pr * .4))
        c.drawPath(p, fillp(C("#2f5a46"))); c.drawPath(minus(p, moved(p, -18, -18)), fillp(C("#1e3e30"))); c.drawPath(p, strokep(INKB, 5))
    sq = poly([(420, 760), (700, 744), (720, 960), (440, 980)])                    # the roped duel ground: raked lighter sand, stakes, rope
    c.drawPath(sq, fillp(C("#f6ead0")))
    for k in range(6): c.drawLine(430 + k * 6, 790 + k * 34, 700 + k * 4, 776 + k * 34, strokep(C("#e0cfa6"), 3))
    for (x0, y0), (x1, y1) in zip([(420, 760), (700, 744), (720, 960), (440, 980)], [(700, 744), (720, 960), (440, 980), (420, 760)]):
        c.drawLine(x0, y0, x1, y1, strokep(C("#c9a060"), 5))
    for (sx, sy) in ((420, 760), (700, 744), (720, 960), (440, 980), (560, 752), (710, 852), (580, 970), (430, 870)):
        c.drawCircle(sx + 4, sy + 5, 8, fillp(C("#2a1a10", 120))); c.drawCircle(sx, sy, 8, fillp(C("#6a4a2c"))); c.drawCircle(sx, sy, 8, strokep(INKB, 3))
    for (bx, by, ang) in ((140, 160, 20), (930, 230, -30), (860, 1500, 60), (120, 1580, -10)):
        boat_top_small(c, bx, by, ang)
    return dict(square=(570, 860), crowd=[(470 + k * 46 + r.uniform(-8, 8), 1040 + r.uniform(-10, 12)) for k in range(7)] + [(780 + r.uniform(-6, 6), 760 + k * 50) for k in range(4)],
                red=(570, 862))

def boat_top_small(c, x, y, ang, s=1.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    h = smooth([(-70, 0), (-50, -18), (60, -16), (90, 0), (60, 16), (-50, 18)], k=.2); c.drawPath(moved(h, 6, 8), fillp(C("#0a2a40", 120)))
    c.drawPath(h, fillp(C("#a07a4e"))); c.drawPath(h, strokep(INKB, 4)); c.drawPath(oval(10, 0, 40, 8), fillp(C("#6a4a2c")))
    c.drawPath(smooth([(-90, -4), (-140, -10), (-190, -4)], False), strokep(C("#bfeef6", 160), 4)); c.restore()

def top_person(c, x, y, s=1.0, cloth="#6a7a5a", hair="black", face=None, ang=0, arms=None, hat=None, seed=1):
    """a small person seen from straight above: shoulders (cloth), the head; face=(eyes, mouth) turns the face up to us; else the top of the head"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.drawPath(oval(16, 22, 46, 26), fillp(C("#0a2030", 90)))
    sh = oval(0, 8, 44, 24); c.drawPath(sh, fillp(C(cloth))); c.drawPath(minus(sh, moved(sh, -8, -8)), fillp(C(hexmix(cloth, "#10081a", .4)))); c.drawPath(sh, strokep(INKB, 5))
    if arms:
        for (ax, ay) in arms: c.drawPath(capsule(0, 8, ax, ay, 10), fillp(C(cloth))); c.drawPath(capsule(0, 8, ax, ay, 10), strokep(INKB, 4)); c.drawCircle(ax, ay, 9, fillp(C("#ffffff"))); c.drawCircle(ax, ay, 9, strokep(INKB, 3))
    hc = doodle.HAIRCOL.get(hair, ("#2a2226", "#141014"))[0] if isinstance(hair, str) and hair in doodle.HAIRCOL else hair
    c.drawCircle(0, 0, 24, fillp(C("#ffffff")))
    if face:
        c.drawPath(inter(oval(0, -10, 26, 18), oval(0, 0, 24, 24)), fillp(C(hc)))
        e, m = face
        if e == "dot": [c.drawPath(oval(k * 8, 2, 2.6, 3.6), fillp(INKB)) for k in (-1, 1)]
        elif e == "wide": [c.drawPath(oval(k * 8, 2, 3.4, 5), fillp(INKB)) for k in (-1, 1)]
        elif e == "x":
            for k in (-1, 1): c.drawLine(k * 8 - 3, -1, k * 8 + 3, 5, strokep(INKB, 2)); c.drawLine(k * 8 + 3, -1, k * 8 - 3, 5, strokep(INKB, 2))
        if m == "o": c.drawPath(oval(0, 13, 3.5, 4), fillp(C("#5a1a20")))
        elif m == "flat": c.drawLine(-5, 12, 5, 12, strokep(INKB, 2))
    else:
        c.drawPath(oval(0, -2, 24, 24), fillp(C(hc)))
        c.drawPath(oval(-6, -8, 8, 5), fillp(C("#ffffff", 60)))
    if hat == "tail": c.drawPath(capsule(0, -6, 0, -40, 6), fillp(C(hc)))
    c.drawCircle(0, 0, 24, strokep(INKB, 4)); c.restore()

def planks_top(c, x0=0, x1=W, col="#a07a4e", n=6, y0=0, y1=H, warm=False):
    """the boat's floor seen from above: long boards with seams and nail heads"""
    w = (x1 - x0) / n; r = _rr(5)
    for k in range(n):
        cc = hexmix(col, "#ffffff" if k % 2 else "#2a1a10", .08)
        c.drawRect(skia.Rect.MakeLTRB(x0 + k * w, y0, x0 + (k + 1) * w, y1), fillp(C(cc)))
        for j in range(4): gx = x0 + k * w + r.uniform(10, w - 10); hand_line(c, gx, y0 + r.uniform(0, 400), gx + r.uniform(-8, 8), y1 - r.uniform(0, 300), C(hexmix(cc, "#2a1a10", .3)), 3)
        c.drawLine(x0 + k * w, y0, x0 + k * w, y1, strokep(C("#3a2414"), 6))
        for ny in range(int(y0) + 160, int(y1), 520): c.drawCircle(x0 + k * w + w / 2, ny, 5, fillp(C("#3a2a22")))

def sand_top(c, seed=21):
    """the duel ground straight down: raked pale sand, grains, a few shells"""
    r = _rr(seed); vgrad(c, (0, 0, W, H), "#f2e2b8", "#e2cc98")
    for k in range(26): yy = 60 + k * 74 + r.uniform(-6, 6); c.drawPath(smooth([(-40, yy), (300, yy + 10), (700, yy - 6), (1120, yy + 8)], False), strokep(C("#d6be8e"), 5))
    for k in range(300):
        xx, yy = r.uniform(0, W), r.uniform(0, H); c.drawCircle(xx, yy, r.uniform(1.5, 3.5), fillp(C(r.choice(["#c9ad7e", "#fbf0d2", "#b89a6a"]))))
    for k in range(5):
        xx, yy = r.uniform(80, 1000), r.uniform(100, 1800); c.drawPath(oval(xx, yy, 14, 10), fillp(C("#f8f0e6"))); c.drawPath(oval(xx, yy, 14, 10), strokep(C("#9a8a74"), 3))

# ============================================================ PROPS
def oar_sword(c, x, y, ang, L=760, s=1.0, wrap=True, rough=1.0):
    """Musashi's sword carved from a spare oar: thick raw pale wood, knife facets, a flat cut point, the old rowlock rope wrap near the grip.
    (x, y): the middle of the grip; ang: where the point goes (degrees); L: its length"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    g = Group(out=8, inn=4); w = 40
    bl = smooth([(-110, -w * .42), (L * .45, -w / 2 - 4), (L * .9, -w * .48), (L + 6, -w * .2), (L + 10, w * .1), (L * .95, w * .42), (L * .45, w / 2 + 2), (-110, w * .45), (-124, 0)], k=.05)
    def det(c):
        r = _rr(8)
        for k_ in (.18, .36, .55, .72, .86):                              # knife facets: flat pale planes
            c.drawPath(poly([(L * k_, -w / 2 - 2), (L * (k_ + .1), -w / 2 - 3), (L * (k_ + .08), -2), (L * (k_ - .01), -1)]), fillp(C("#e6c792")))
        for k_ in range(6): xx = r.uniform(-.05, .95) * L; c.drawLine(xx, r.uniform(-10, 10), xx + r.uniform(40, 120), r.uniform(-10, 10), strokep(C(MS.OAR_D), 3))
        c.drawPath(oval(L * .3, 4, 9, 5), fillp(C("#6a4a2c"))); c.drawPath(oval(L * .3, 4, 5, 3), fillp(C("#3a2414")))   # a knot
        if wrap:                                                         # the rowlock's rope wrap, kept on the grip
            for k_ in range(5):
                xx = -20 + k_ * 16; c.drawPath(smooth([(xx, -w / 2 - 3), (xx + 8, 0), (xx + 2, w / 2 + 3)], False), strokep(INKB, 11)); c.drawPath(smooth([(xx, -w / 2 - 3), (xx + 8, 0), (xx + 2, w / 2 + 3)], False), strokep(C("#d8c49a"), 6))
    g.part(bl, C(MS.OAR), C(MS.OAR_D), amount=8, after=det); g.draw(c)
    c.restore()
def oar_hold(ang, L=760, wrap=True, rec=None):
    class H:
        def __call__(self, c, x, y, a, d):
            aa = ang if d > 0 else 180 - ang; oar_sword(c, x, y, aa, L, 1.0, wrap)
            if rec is not None:
                m = c.getTotalMatrix(); p = m.mapXY(x, y); sc = math.hypot(m.getScaleX(), m.getSkewY())
                a2 = math.degrees(math.atan2(math.sin(math.radians(aa)) * m.getScaleY(), math.cos(math.radians(aa)) * m.getScaleX()))
                rec.update(hx=p.x(), hy=p.y(), ang=a2, L=L * sc)
        def __repr__(self): return "oar_hold(%s,%s,%s)" % (ang, L, wrap)
    return H()
def nodachi_hold(ang, L=520, rec=None):
    """the Drying Pole in the hand at a fixed screen angle (blade_draw's nodachi is L * 1.55 long)"""
    class H:
        def __call__(self, c, x, y, a, d):
            aa = ang if d > 0 else 180 - ang; blade_draw(c, x, y, aa, L, "nodachi")
            if rec is not None:
                m = c.getTotalMatrix(); p = m.mapXY(x, y); sc = math.hypot(m.getScaleX(), m.getSkewY())
                rec.update(hx=p.x(), hy=p.y(), ang=aa, L=L * 1.55 * sc)
        def __repr__(self): return "nodachi_hold(%s,%s)" % (ang, L)
    return H()
def saya_hold(ang, L=600):
    class H:
        def __call__(self, c, x, y, a, d): MS._saya(c, x - 60 * math.cos(math.radians(ang if d > 0 else 180 - ang)), y - 60 * math.sin(math.radians(ang if d > 0 else 180 - ang)), ang if d > 0 else 180 - ang, L, 28, "#2a1e34")
        def __repr__(self): return "saya_hold(%s,%s)" % (ang, L)
    return H()
def fan_hold(open_=1.0):
    class H:
        def __call__(self, c, x, y, a, d):
            c.save(); c.translate(x, y - 10); c.rotate(-20 * d + (1 - open_) * 30)
            p = skia.Path(); p.moveTo(0, 0); p.arcTo(skia.Rect.MakeLTRB(-110, -110, 110, 110), -150, 120, False); p.close()
            c.drawPath(p, fillp(C("#f0e4c8"))); c.drawPath(p, strokep(INKB, 5))
            for k in range(7): a_ = math.radians(-150 + k * 20); c.drawLine(0, 0, math.cos(a_) * 105, math.sin(a_) * 105, strokep(C("#8a6a4a"), 3))
            c.drawPath(oval(0, 0, 10, 10), fillp(C("#3a2a22"))); c.restore()
        def __repr__(self): return "fan_hold(%s)" % open_
    return H()

def ghost_blade(c, x, y, L, w=34, col="#ffffff"):
    """a white dashed outline of Kojiro's sword lying along +x from (x, y), for the measure gag"""
    p = smooth([(x, y - w / 2), (x + L * .6, y - w / 2 - 6), (x + L * .97, y - w * .3 - 12), (x + L, y - 16), (x + L * .93, y + 2), (x + L * .5, y + w / 2), (x, y + w / 2)], k=.06)
    c.drawPath(p, fillp(C(col, 60)))
    pt = strokep(C(col), 6); pt.setPathEffect(skia.DashPathEffect.Make([22, 14], 0)); c.drawPath(p, pt)
    gp = rect(x - 170, y - 13, x - 8, y + 13, 8); pg = strokep(C(col), 5); pg.setPathEffect(skia.DashPathEffect.Make([14, 10], 0)); c.drawPath(gp, pg)
    c.drawPath(oval(x - 4, y, 8, 30), pg)

def ruler_bar(c, x0, x1, y, mark_a, mark_b, p=1.0):
    """a wooden ruler across the top with two marks: mark_a (Kojiro's sword end) and mark_b (the oar's end); the gap between them bracketed red"""
    box(c, rect(x0, y - 34, x1, y + 34, 8), "#e8c25a", INKB, 7)
    for k in range(int((x1 - x0) / 24) + 1):
        xx = x0 + 12 + k * 24; hh = 26 if k % 5 == 0 else 14; c.drawLine(xx, y - 34, xx, y - 34 + hh, strokep(C("#3a2a14"), 3))
    for (mx, col) in ((mark_a, "#ffffff"), (mark_b, "#c0282a")):
        c.drawPath(poly([(mx, y + 34), (mx - 16, y + 62), (mx + 16, y + 62)]), fillp(C(col))); c.drawPath(poly([(mx, y + 34), (mx - 16, y + 62), (mx + 16, y + 62)]), strokep(INKB, 4))
    if p > 0:
        xe = mark_a + (mark_b - mark_a) * min(1, p)
        c.drawPath(rect(mark_a, y - 12, xe, y + 12, 4), fillp(C("#c0282a")))

def loading_bar(c, x, y, w, frac, dots=3, label="MUSASHI: ARRIVING"):
    """a flat modern progress bar over the picture: dark rounded panel, white lettering, a striped bar stuck near the end"""
    h = 150; pl = rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 26)
    c.drawPath(moved(pl, 6, 10), fillp(C("#000000", 80))); c.drawPath(pl, fillp(C("#1e2230", 235))); c.drawPath(pl, strokep(C("#f4f4f4"), 5))
    f = font(F_IMPACT, 50); c.drawString(label + "." * dots, x - w / 2 + 34, y - 10, f, fillp(C("#ffffff")))
    bx0, bx1, by = x - w / 2 + 34, x + w / 2 - 34, y + 40
    c.drawPath(rect(bx0, by - 16, bx1, by + 16, 16), fillp(C("#3a4052")))
    fx = bx0 + (bx1 - bx0) * frac; bar = rect(bx0, by - 16, fx, by + 16, 16)
    c.drawPath(bar, fillp(C("#4ad07a"))); c.save(); c.clipPath(bar, doAntiAlias=True)
    for k in range(int((fx - bx0) / 30) + 2): xx = bx0 + k * 30; c.drawPath(poly([(xx, by + 16), (xx + 14, by + 16), (xx + 30, by - 16), (xx + 16, by - 16)]), fillp(C("#7ae49c")))
    c.restore(); pc = font(F_IMPACT, 36); c.drawString("%d%%" % int(frac * 100), x + w / 2 - 110, y - 12, pc, fillp(C("#9adcae")))

def rosette(c, x, y, s=1.0, alleged=True):
    """a prize rosette: pleated gold ring, a blue centre, two tails, BEST IN JAPAN; a small paper tag (allegedly) under it"""
    c.save(); c.translate(x, y); c.scale(s, s)
    for (ang, col) in ((-110, "#2a4a9a"), (-70, "#c0282a")):
        a = math.radians(ang); t = poly([(0, 0), (math.cos(a + .25) * 220, -math.sin(a + .25) * 220 * -1), (math.cos(a) * 200, -math.sin(a) * -200 + 20), (math.cos(a - .25) * 220, -math.sin(a - .25) * -220)])
    for (dx, col) in ((-50, "#2a4a9a"), (50, "#c0282a")):
        t = poly([(dx * .4, 40), (dx * 1.6, 230), (dx * 1.1, 205), (dx * .9, 240), (dx * .2, 60)]); c.drawPath(t, fillp(C(col))); c.drawPath(t, strokep(INKB, 6))
    pts = []
    for k in range(40): a = k * math.pi * 2 / 40; rr = 150 if k % 2 == 0 else 128; pts.append((math.cos(a) * rr, math.sin(a) * rr))
    ring = poly(pts); c.drawPath(moved(ring, 6, 8), fillp(C("#000000", 80))); c.drawPath(ring, fillp(C("#e8b83e"))); c.drawPath(ring, strokep(INKB, 7))
    c.drawCircle(0, 0, 104, fillp(C("#f6e2a0"))); c.drawCircle(0, 0, 104, strokep(INKB, 6))
    c.drawCircle(0, 0, 88, fillp(C("#2a4a9a"))); c.drawCircle(0, 0, 88, strokep(C("#f6e2a0"), 4))
    f = font(F_IMPACT, 44); f2 = font(F_IMPACT, 50)
    for (s_, yy, ff) in (("BEST", -18, f), ("IN JAPAN", 34, f)):
        w = ff.measureText(s_); c.drawString(s_, -w / 2, yy, ff, fillp(C("#ffffff")))
    if alleged:
        c.save(); c.translate(70, 290); c.rotate(6)
        pl = rect(-120, -34, 120, 34, 6); c.drawPath(pl, fillp(C("#fbf6e8"))); c.drawPath(pl, strokep(INKB, 5))
        fs = font(F_IMPACT, 40); w = fs.measureText("(allegedly)"); c.drawString("(allegedly)", -w / 2, 14, fs, fillp(C("#2a2226")))
        c.drawLine(-60, -34, -10, -150, strokep(INKB, 4))                  # its string up to the rosette
        c.restore()
    c.restore()

# ============================================================ PEOPLE: drawings the rig does not give
def head_back_k(c, x, y, k, eye="angry", rot=0.0, mark=True):
    """Kojiro's head from three-quarters behind: black hair over most of the ball, the high tail on the crown, the ear, a crescent of cheek
    on the right with one angry eye and a hard brow, an anger vein mark"""
    HL, HD = doodle.HAIRCOL["black"]
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, k)
    g = doodle.Group(); head = oval(0, 0, 102, 99)
    hair = union(smooth([(40, -98), (-40, -100), (-96, -40), (-100, 30), (-70, 84), (-20, 98), (10, 60), (4, 10), (14, -40), (46, -80)], k=.2), oval(-30, -20, 70, 80))
    g.part(head, C("#ffffff"), C("#cbc7d5"), amount=22)
    g.part(hair, C(HL), C(HD), amount=20)
    tail = smooth([(-20, -110), (-6, -150), (40, -170), (-40, -150), (-100, -120), (-150, -40), (-160, 60), (-130, 140), (-120, 40), (-90, -60), (-50, -100)], k=.18)
    g.part(tail, C(HL), C(HD), amount=10)
    g.part(union(oval(-24, -114, 24, 18), rect(-44, -124, -4, -108, 5)), C(HL), C(HD), amount=5)
    g.part(smooth([(4, -2), (22, -10), (28, 10), (20, 28), (6, 24)], k=.3), C("#e4e0ea"), None)        # the ear
    g.draw(c)
    c.drawRect(skia.Rect.MakeLTRB(-46, -128, -6, -116), fillp(C("#f2efe6"))); c.drawRect(skia.Rect.MakeLTRB(-46, -128, -6, -116), strokep(INKB, 3))
    if eye == "angry":
        c.save(); c.clipRect(skia.Rect.MakeLTRB(40, -6, 100, 26)); c.drawPath(oval(70, 4, 8, 12), fillp(INKB)); c.restore()
        c.drawLine(50, -28, 88, -12, strokep(INKB, 10))
    else: c.drawPath(oval(70, 0, 7, 11), fillp(INKB))
    c.drawPath(smooth([(100, 4), (110, 18), (99, 26)], False), strokep(INKB, 7))
    c.drawLine(60, 52, 92, 46, strokep(INKB, 6))                                                   # the set mouth corner
    if mark: MS.anger_mark(c, 60, -70, .9)
    c.restore()

def jaw_drop(c, mx, my, k=1.0, length=150):
    """the jaw-on-the-floor gag: a long dark open mouth hanging from the face, the tongue at its bottom, a white chin round it"""
    p = smooth([(mx - 26 * k, my), (mx + 26 * k, my), (mx + 30 * k, my + length * k * .6), (mx + 22 * k, my + length * k), (mx - 22 * k, my + length * k), (mx - 30 * k, my + length * k * .6)], k=.2)
    chin = smooth([(mx - 48 * k, my - 6 * k), (mx + 48 * k, my - 6 * k), (mx + 50 * k, my + length * k + 14 * k), (mx - 50 * k, my + length * k + 14 * k)], k=.3)
    c.drawPath(chin, fillp(C("#ffffff"))); c.drawPath(chin, strokep(INKB, 7 * k))
    c.drawPath(p, fillp(C("#3a0c14"))); c.save(); c.clipPath(p, doAntiAlias=True); c.drawPath(oval(mx, my + length * k, 26 * k, 22 * k), fillp(C("#e0506a"))); c.restore()
    c.drawPath(p, strokep(INKB, 5 * k))

def steam(c, x, y, t, side=1, k=1.0, seed=1):
    """steam puffs rising and drifting out from beside the head (side +1 right, -1 left); t 0..1 the life of the puffs"""
    r = _rr(seed)
    for j in range(3):
        tt = (t + j * .33) % 1.0; a = int(230 * (1 - tt) ** 1.2)
        if a <= 0: continue
        px = x + side * (20 + tt * 90) * k + r.uniform(-6, 6); py = y - (tt * 170) * k; rr = (24 + tt * 40) * k
        p = union(oval(px, py, rr, rr * .8), oval(px + side * rr * .6, py - rr * .3, rr * .7, rr * .6), oval(px - side * rr * .5, py - rr * .4, rr * .6, rr * .55))
        c.drawPath(p, strokep(C("#7a8aa0", a), 5 * k)); c.drawPath(p, fillp(C("#ffffff", a)))

def crack_skull(c, x, y, k=1.0, ang=0.0, seed=3, blood=True, dent=True):
    """a blunt hit on the crown at (x, y) (k ~ the head's px per unit): a zigzag crack down the top of the skull (never past the brows),
    a dent notch, blood beads along the crack and a run down from it"""
    r = _rr(seed); c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    if dent: c.drawPath(smooth([(-46, -6), (-20, 16), (20, 16), (46, -6)], False), strokep(INKB, 9))
    pts = [(0, 14)]; yy = 14
    for i in range(5): yy += r.uniform(10, 15); pts.append(((-1) ** i * r.uniform(8, 16), yy))
    c.drawPath(poly(pts, False), strokep(INKB, 8)); c.drawPath(poly([pts[2], (pts[2][0] + 22, pts[2][1] + 10)], False), strokep(INKB, 6))
    if blood:
        for (px, py) in pts[1:4]: c.drawCircle(px + 5, py + 4, 7, fillp(C(KY.BLOOD))); c.drawCircle(px + 5, py + 4, 7, strokep(C("#4a0408"), 2))
        run = capsule(pts[-1][0] + 4, pts[-1][1], pts[-1][0] - 4, pts[-1][1] + 34, 7); c.drawPath(run, fillp(C(KY.BLOOD)))
        c.drawCircle(pts[-1][0] - 4, pts[-1][1] + 44, 8, fillp(C(KY.BLOOD)))
    c.restore()

def crack_bold(c, x, y, k=1.0, ang=0.0, seed=4, L=1.0):
    """the kill crack that reads on a phone (Critic DRAW-01, after Arima's at f330): a black V notch cut into the crown so the head outline breaks,
    a bold black zigzag (14 px at k=1, a white halo under it so it reads on black hair too) running down from the notch, a side branch,
    a dent line across the crown, blood beads along it and two runs. (x, y) = the crown edge; down = into the head"""
    r = _rr(seed); c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    notch = poly([(-34, -14), (0, 46), (34, -14)]); c.drawPath(notch, strokep(C("#ffffff"), 12)); c.drawPath(notch, fillp(C("#7a0a10"))); c.drawPath(notch, strokep(INKB, 6))
    c.drawPath(smooth([(-90, 18), (-40, 40), (40, 40), (90, 18)], False), strokep(C("#ffffff"), 18)); c.drawPath(smooth([(-90, 18), (-40, 40), (40, 40), (90, 18)], False), strokep(INKB, 10))
    pts = [(0, 40)]; yy = 40
    for i in range(6): yy += r.uniform(22, 30) * L; pts.append(((-1) ** i * r.uniform(16, 26), yy))
    br = [pts[3], (pts[3][0] + 44, pts[3][1] + 22), (pts[3][0] + 60, pts[3][1] + 50)]
    for pp, w in ((pts, 14), (br, 10)):
        c.drawPath(poly(pp, False), strokep(C("#ffffff"), w + 10)); c.drawPath(poly(pp, False), strokep(INKB, w))
    for (px, py) in pts[1:5]: c.drawCircle(px + 10, py + 6, 11, fillp(C(KY.BLOOD))); c.drawCircle(px + 10, py + 6, 11, strokep(C("#4a0408"), 3))
    for j, (px, py) in enumerate((pts[-1], br[-1])):
        run = capsule(px + 4, py, px - 2, py + 60 + 20 * j, 10); c.drawPath(run, fillp(C(KY.BLOOD))); c.drawPath(run, strokep(C("#4a0408"), 3))
        c.drawCircle(px - 2, py + 72 + 20 * j, 12, fillp(C(KY.BLOOD)))
    c.restore()

def bump_egg(c, x, y, k=1.0):
    """the swelling lump rising from a crown hit (cartoon): a pale dome with its outline and a red shine"""
    p = oval(x, y - 18 * k, 34 * k, 26 * k); c.drawPath(p, fillp(C("#ffe6e6"))); c.drawPath(p, strokep(INKB, 6 * k)); c.drawPath(oval(x - 8 * k, y - 26 * k, 8 * k, 5 * k), fillp(C("#ffffff")))

def swallow(c, x, y, s=1.0, tail=True, wing=0, look_back=False, face=-1):
    """a barn swallow, a real bird: blue-black back and wings, a rust throat, white belly, the long forked tail (or none: tail=False with a bare stub).
    wing 0 up, 1 down. look_back: the head turned back over the shoulder, eyes wide (shock). face -1 flies to the left."""
    c.save(); c.translate(x, y); c.scale(s * -face, s)        # drawn flying right (+x), mirrored for face -1
    BK, BKD = "#1e2a4a", "#10162a"
    if tail:
        t = poly([(-40, -6), (-150, -40), (-120, -10), (-170, 26), (-40, 10)]); c.drawPath(t, fillp(C(BK))); c.drawPath(t, strokep(INKB, 5))
    else:
        t = poly([(-40, -6), (-62, -4), (-58, 8), (-40, 10)]); c.drawPath(t, fillp(C(BK))); c.drawPath(t, strokep(INKB, 5))
        for k in range(3): c.drawLine(-66, -2 + k * 5, -72, -4 + k * 6, strokep(INKB, 2))
    wa = -1 if wing == 0 else 1
    far = smooth([(-10, -4), (10, -30 * wa - 14), (60, -70 * wa - 20), (30, -20 * wa - 6)], k=.2) if wing == 0 else smooth([(-10, 4), (10, 30), (50, 70), (30, 16)], k=.2)
    c.drawPath(far, fillp(C(BKD))); c.drawPath(far, strokep(INKB, 4))
    body = smooth([(-46, -2), (-10, -18), (30, -16), (52, -6), (54, 6), (30, 16), (-10, 14)], k=.25)
    c.drawPath(body, fillp(C(BK))); c.drawPath(inter(body, rect(-60, 2, 60, 30)), fillp(C("#f4f0ea"))); c.drawPath(body, strokep(INKB, 5))
    hx, hy = (46, -14)
    head = oval(hx, hy, 20, 18); c.drawPath(head, fillp(C(BK))); c.drawPath(inter(head, oval(hx + 10, hy + 12, 14, 9)), fillp(C("#b8482e"))); c.drawPath(head, strokep(INKB, 5))
    if look_back:
        c.drawPath(poly([(hx - 16, hy - 2), (hx - 32, hy + 2), (hx - 16, hy + 6)]), fillp(C("#2a2226")))
        c.drawCircle(hx - 6, hy - 4, 8, fillp(C("#ffffff"))); c.drawCircle(hx - 6, hy - 4, 8, strokep(INKB, 2.5)); c.drawCircle(hx - 8, hy - 4, 3.4, fillp(INKB))
        for j in range(3): a = math.radians(200 + j * 30); c.drawLine(hx + 24 * math.cos(a), hy - 30 + 24 * math.sin(a), hx + 38 * math.cos(a), hy - 30 + 38 * math.sin(a), strokep(INKB, 3))
        c.drawPath(smooth([(hx + 8, hy - 26), (hx + 12, hy - 16), (hx + 6, hy - 12)], False), strokep(C("#8fd0ff"), 4))
    else:
        c.drawPath(poly([(hx + 16, hy - 2), (hx + 32, hy + 2), (hx + 16, hy + 6)]), fillp(C("#2a2226"))); c.drawCircle(hx + 6, hy - 4, 4, fillp(C("#ffffff"))); c.drawCircle(hx + 7, hy - 4, 2.4, fillp(INKB))
    near = smooth([(-6, -6), (14, -40 * -wa - 20 if wing else -40), (70, -96 if wing == 0 else 90), (34, -18 if wing == 0 else 22)], k=.2) if True else None
    if wing == 0: near = smooth([(-6, -6), (14, -46), (74, -100), (34, -18)], k=.2)
    else: near = smooth([(-6, 4), (16, 44), (66, 92), (34, 18)], k=.2)
    c.drawPath(near, fillp(C(BK))); c.drawPath(near, strokep(INKB, 5))
    c.restore()
def feather(c, x, y, ang, s=1.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    p = smooth([(-40, 0), (-10, -8), (40, -2), (44, 2), (-10, 8)], k=.3); c.drawPath(p, fillp(C("#1e2a4a"))); c.drawPath(p, strokep(INKB, 3)); c.drawLine(-44, 0, 40, 0, strokep(C("#5a6a8a"), 2)); c.restore()

def foot_top(c, x, y, s=1.0, ang=0.0, curl=0.0, hem="#5a4a7a"):
    """a sandalled foot seen from straight above, toes pointing along ang (0 = up the screen): a straw sole, a white tabi sock with the big toe split,
    the thong, the hakama hem over the heel. curl 0..1: the toes lift and curl back (fear)"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.drawPath(oval(10, 14, 56, 120), fillp(C("#3a2a10", 90)))
    sole = smooth([(-46, 100), (-52, -20), (-40, -110), (0, -130), (40, -110), (52, -20), (46, 100), (0, 120)], k=.2); c.drawPath(sole, fillp(C("#c9a868"))); c.drawPath(sole, strokep(INKB, 6))
    for k in range(6): c.drawLine(-40, -90 + k * 34, 40, -90 + k * 34, strokep(C("#a8884a"), 3))
    tl = 30 * (1 - curl * .6)
    foot = smooth([(-36, 120), (-40, -10), (-30, -80 + curl * 30), (-4, -84 - tl + curl * 40), (8, -80 + curl * 30), (14, -96 - tl * .6 + curl * 46), (34, -76 + curl * 30), (40, -10), (36, 120)], k=.2)
    c.drawPath(foot, fillp(C("#f4f2ee"))); c.drawPath(minus(foot, moved(foot, -12, -10)), fillp(C("#cbc7d5"))); c.drawPath(foot, strokep(INKB, 6))
    c.drawLine(8, -78 + curl * 30, 4, -40, strokep(INKB, 4))
    if curl > .3:
        for j in range(3): c.drawLine(-40 + j * 36, -110 - j % 2 * 8, -46 + j * 36, -130 - j % 2 * 8, strokep(INKB, 3))
    c.drawPath(smooth([(-38, -20), (0, -50), (38, -20)], False), strokep(C("#3a2a22"), 9))
    hm = smooth([(-70, 160), (-64, 50), (0, 30), (64, 50), (70, 160)], k=.2); c.drawPath(hm, fillp(C(hem))); c.drawPath(minus(hm, moved(hm, -10, 0)), fillp(C(hexmix(hem, "#000000", .3)))); c.drawPath(hm, strokep(INKB, 6))
    c.restore()

def band_piece(c, x, y, ang, L=170, s=1.0, wave=0.0, col=None):
    """a cut piece of the red headband: a cloth strip with a frayed cut end, waving"""
    col = col or RED_BAND; c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    pts_t = [(-L / 2 + i * L / 6, -14 + 14 * math.sin(i * 1.2 + wave)) for i in range(7)]; pts_b = [(px, py + 30) for (px, py) in pts_t[::-1]]
    p = smooth(pts_t + pts_b, k=.12); c.drawPath(p, fillp(C(col))); c.drawPath(minus(p, moved(p, 0, -10)), fillp(C(hexmix(col, "#2a0006", .4)))); c.drawPath(p, strokep(INKB, 6))
    ex, ey = pts_t[-1]
    for j in range(4): c.drawLine(ex, ey + 4 + j * 7, ex + 14, ey + 2 + j * 8, strokep(INKB, 3))
    c.restore()

def rope_line(c, pts, sag=14):
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        p = smooth([(x0, y0), ((x0 + x1) / 2, (y0 + y1) / 2 + sag), (x1, y1)], False); c.drawPath(p, strokep(INKB, 9)); c.drawPath(p, strokep(C("#d8c49a"), 5))
    for (x, y) in pts:
        box(c, rect(x - 9, y - 10, x + 9, y + 70, 4), "#6a4a2c", INKB, 5)
