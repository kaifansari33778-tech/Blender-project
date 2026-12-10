"""Dead Life, batch B kit (shots 24-40): the props, places, poses and the two cast stand-ins batch B needs.
Artist B, 2026-12-05. Does not change deadlife.py / deadlife_cu.py / doodle.py / musashi.py; it only adds poses and faces to the shared tables
(the same way shots_15s.py does) and defines new drawing functions.

Shared models owned by batch A (YOU's room, the person, the cafe, the bus stop): batch B draws stand-ins here (room_*, reader, cafe_stage,
busstop_rev) and uses batch A's own when a kit file of theirs is found (see use_batch_a()). The street, YOU in the pink jacket, the hot-dog
cart and everything else here is batch B's own."""
import os, sys, math, random, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import numpy as np, cv2, skia
from deadlife import *
import deadlife as DL
import deadlife_cu as K
import musashi as MS, mithridates as M, doodle as D, gags
INKB = MS.INKB

# ============================================================ batch A's shared models, when they exist
BATCH_A = None
def use_batch_a():
    """batch A's kit module if it is there (deadlife_a.py), else None: B's stand-ins are used"""
    global BATCH_A
    if BATCH_A is None:
        try: BATCH_A = importlib.import_module("deadlife_a")
        except Exception: BATCH_A = False
    return BATCH_A or None

# ============================================================ cast: the person (stand-in), and the judges as the hook drew them
READER_TEAL = "#2f9a94"
def _reader(view, d):
    """the person YOU never talked to: long black hair in a braid down her back, a yellow hair clip, a teal cardigan (batch A owns her model)"""
    return S(dict(hair="long", hair_col="black", seed=6), dict(build="slim", robe=False, cloth=READER_TEAL, legs="#2a3048", shoes="#2a2630",
             clothing=[DL.cardigan(READER_TEAL, "#f2e6cc")]), dict(w=54, reach=1.0, hand_scale=.9), scale=.95)
if "reader" not in M.CAST: M.CAST["reader"] = _reader

def braid_back(c, cx, cy, R, clip="#ffcf3a", turn=0.0, hair="#24202a"):
    """the back of her head (head circle cx, cy, R): hair over it, a braid down from the nape, the yellow clip at the side; turn -1..1 shows a sliver of cheek"""
    hd = oval(cx, cy, R, R); c.drawPath(hd, strokep(INKB, 6)); c.drawPath(hd, fillp(C(hair)))
    c.save(); c.clipPath(hd, doAntiAlias=True)
    for k in range(-5, 6):
        ink_line(c, [(cx + k * R * .05, cy - R * .9), (cx + k * R * .16, cy - R * .1), (cx + k * R * .1, cy + R * .8)], 4, C("#4a4452", 200))
    c.drawPath(oval(cx - R * .25, cy - R * .55, R * .5, R * .28), fillp(C("#5a5462", 120)))
    if turn: c.drawPath(oval(cx + turn * R * 1.02, cy + R * .2, R * .26, R * .62), fillp(C("#f4f1ee")))           # the cheek turning into view
    c.restore()
    if turn: c.drawPath(smooth([(cx + turn * R * .82, cy - R * .2), (cx + turn * R * .98, cy + R * .3), (cx + turn * R * .84, cy + R * .7)], False), strokep(INKB, 4))
    for i in range(7):                                                   # the braid: overlapping lobes down from the nape
        by = cy + R * (.72 + i * .34); bw = R * (.3 - i * .018)
        for s_ in (-1, 1):
            lb = oval(cx + s_ * bw * .38, by, bw * .62, R * .22, s_ * 24); c.drawPath(lb, strokep(INKB, 5)); c.drawPath(lb, fillp(C(hair)))
            c.drawPath(oval(cx + s_ * bw * .38 - bw * .15, by - R * .05, bw * .22, R * .07, s_ * 24), fillp(C("#4a4452")))
    cl = rect(cx + R * .55, cy - R * .62, cx + R * .95, cy - R * .44, R * .08); cl = turned(cl, 28, cx + R * .75, cy - R * .53)
    c.drawPath(cl, strokep(INKB, 5)); c.drawPath(cl, fillp(C(clip))); c.drawPath(moved(cl, -2, 4), fillp(C("#d8a020", 140)))

def judge(who, x, y, s, face, expr, pose="hug_self", **kw):
    """the hook's judges as K.person args: n2 (glasses, side parting, blue-grey coat = crowd n2 recoloured by the shot), n3 (dark bun, plum = crowd n6)"""
    if who == "n2": return K.person("crowd", x, y, s, view="34", face=face, expr=expr, opt=dict(n=2), pose=pose, **kw)
    if who == "n3": return K.person("crowd", x, y, s, view="34", face=face, expr=expr, opt=dict(n=6), pose=pose, **kw)
    return K.person("uncle", x, y, s, view="34", face=face, expr=expr, pose=pose, **kw)

# ============================================================ poses and faces
def _poses_b(o):
    return {
        "chat_a": dict(a=((o + 30, 70), (o + 60, 10), "open"), b=((-o - 6, 80), (-10, 110), "open"), head_rot=4),               # chatting: one hand up, palm out
        "chat_b": dict(a=((o + 20, 80), (o + 20, 60), "open"), b=((-o - 6, 80), (-10, 110), "open"), head_rot=-3),
        "cup_chest": dict(a=((o + 20, 84), (o, 40), "grip"), b=((-o - 6, 80), (-10, 110), "open"), head_rot=2),                # a coffee at the chest
        "cup_sip": dict(a=((o + 30, 60), (40, -20), "grip"), b=((-o - 6, 80), (-10, 110), "open"), head_rot=-6),               # the cup at his mouth
        "wave_hi": dict(a=((80, 20), (106, -110), "open"), b=((-o + 6, 84), (-o + 34, 96), "open"), head_rot=-4, rot=-3),     # a small wave
        "point_fwd": dict(a=((86, 30), (170, -6), "point"), b=((-o + 6, 84), (-o + 30, 116), "open"), head_rot=0),             # profile: a finger-ball raised toward the cut-out
        "flick_fwd": dict(a=((96, 10), (196, -40), "point"), b=((-o + 6, 84), (-o + 30, 116), "open"), head_rot=-4),            # ... and the flick: arm out, past it
        "bag_low": dict(a=((o + 14, 90), (o + 30, 160), "grip"), b=((-o - 6, 80), (-o + 10, 150), "open"), head_rot=10),        # the bag hanging from one hand, looking down at it
        "bag_lift": dict(a=((o + 14, 80), (o + 34, 128), "grip"), b=((-o - 6, 80), (-o + 10, 150), "open"), head_rot=-2),
        "hide_back": dict(a=((o + 10, 76), (16, 84), "open"), b=((-o - 30, 86), (-o - 56, 150), "grip"), rot=4, head_rot=8),  # the hot dog behind his back, the free hand on his belly
        "hotdog_bite": dict(a=((o + 10, 76), (16, 86), "open"), b=((44, 30), (92, -60), "grip"), head_rot=-4),                # the hot dog at his mouth
        "hair_fix": dict(a=((70, -20), (80, -120), "open"), b=((-o - 6, 80), (-10, 110), "open"), head_rot=-8),                # fixing her hair
        "belly_pat": dict(a=((o + 10, 80), (20, 118), "open"), b=((-o - 6, 80), (-20, 118), "open"), head_rot=10),
        "strum_a": dict(a=((o + 30, 70), (40, 112), "grip"), b=((-74, 40), (-150, 60), "grip"), head_rot=-6),                    # seated with the guitar: strum hand at the sound hole, the other on the neck
        "strum_b": dict(a=((o + 30, 80), (50, 134), "grip"), b=((-74, 40), (-150, 60), "grip"), head_rot=-6),
        "run_a": dict(a=((46, 80), (100, 30), "fist"), b=((-56, 80), (-104, 150), "fist"), rot=4),                                # running: one fist forward-up, one back
        "run_b": dict(a=((56, 80), (104, 150), "fist"), b=((-46, 80), (-100, 30), "fist"), rot=-4),
        "arms_through": dict(a=((o + 36, 50), (o + 70, -30), "fist"), b=((-o - 36, 54), (-o - 70, -24), "fist"), rot=-3, head_rot=-6),   # just through the sleeves, fists up: the swing on
        "walk_tall": dict(a=((o + 20, 90), (o + 40, 150), "fist"), b=((-o - 20, 92), (-o - 30, 156), "fist"), rot=-2, head_rot=-4),       # s7 walking, ball fists by the sides
        "stand_loose": dict(a=((o + 6, 84), (o + 10, 160), "open"), b=((-o - 6, 84), (-o - 10, 160), "open")),
        "stand_loose_b": dict(a=((o + 6, 84), (o + 18, 156), "open"), b=((-o - 6, 84), (-o - 2, 162), "open"), head_rot=3),     # the other step of a loose walk
        "walk_b": dict(a=((-56, 88), (-112, 146), "fist"), b=((46, 92), (112, 150), "fist"), rot=-2),                          # stride_swing's other step: arms swapped
        "wave_hi_b": dict(a=((86, 20), (140, -96), "open"), b=((-o + 6, 84), (-o + 34, 96), "open"), head_rot=-4, rot=-3),    # the wave's other side
        "bag_look": dict(a=((o + 20, 64), (o + 44, 54), "grip"), b=((-o - 6, 80), (-o + 30, 96), "open"), head_rot=12),       # the bag lifted to the chest, looking down into it
        "breathe_in": dict(a=((o + 16, 76), (o + 30, 66), "open"), b=((-o - 16, 78), (-o - 22, 70), "open"), rot=3),         # 27: arms loose, about to open
        "breathe_out": dict(a=((o + 30, 62), (o + 46, 44), "open"), b=((-o - 24, 74), (-o - 22, 62), "open"), rot=4, head_rot=-8),   # ... arms opening as he breathes out, head lifting
        "sit_drop": dict(a=((o + 6, 84), (34, 120), "open"), b=((-o - 6, 86), (-20, 124), "open"), rot=6),                    # 24: on the bed edge, shoulders dropped, hands in the lap
        "read_low": dict(a=((o + 20, 84), (60, 96), "cup"), b=((-o - 20, 86), (20, 100), "cup"), head_rot=-6),              # 35: the book lowered to the lap, looking up
        "pocket_hunch": dict(a=((o + 10, 84), (34, 132), None), b=((-o - 10, 86), (-30, 134), None), rot=5, head_rot=8),       # hands deep in the hoodie pocket, shoulders up
        "neck_rub_a": dict(a=((o + 14, 86), (o + 36, 156), "open"), b=((-30, -20), (-10, -96), "open"), rot=4, head_rot=8),     # walking, one hand rubbing the back of the neck
        "neck_rub_b": dict(a=((o + 14, 86), (o + 54, 146), "open"), b=((-34, -24), (-2, -102), "open"), rot=4, head_rot=10),
        "collar_flex": dict(a=((o + 24, 96), (34, 28), "grip"), b=((-86, -30), (-112, -150), "fist"), rot=-6, head_rot=-6),   # one hand pops the collar, the other fist up: flexing the jacket
        "bag_low_n": dict(a=((o + 14, 90), (o + 30, 160), None), b=((-o - 6, 80), (-o + 10, 150), "open"), head_rot=10),       # bag_low with the bag hand left off (the bag layer draws it)
    }
_PB = M._poses
M._poses = lambda o: dict(_PB(o), **_poses_b(o))
M.EXPR.update({
    "chat_talk": dict(eyes="happy", brows="up", mouth="open"),
    "chat_laugh": dict(eyes="happy", brows="up", mouth="grin"),
    "chat_listen": dict(eyes="dot", brows="up", mouth="smile"),
    "low": dict(eyes="down", brows="sad", mouth="flat"),                       # 26: head down at the window
    "lift": dict(eyes="up", brows="flat", mouth="flat"),                       # ... eyes lift
    "calm_smile": dict(eyes="dot", brows="flat", mouth="smile"),               # 27: to the lens
    "calm_blink": dict(eyes="closed", brows="flat", mouth="smile"),
    "curious": dict(eyes="dot", brows="up", mouth="o"),                        # 28
    "amused": dict(eyes="happy", brows="up", mouth="grin"),
    "thoughtful": dict(eyes="down", brows=("flat", "sad"), mouth="flat"),       # 29
    "decided": dict(eyes="dot", brows=("angry", "flat"), mouth="smile"),
    "wary": dict(eyes="left", brows="sad", mouth="wavy"),                      # 30
    "side_eye_r": dict(eyes=("side_l", "side_l"), brows="sad", mouth="wavy", sweat=True),
    "bliss_bite": dict(eyes="closed", brows="up", mouth="flat"),               # 33: the uncle mid-bite
    "chew_a": dict(eyes="happy", brows="up", mouth="flat"),
    "chew_b2": dict(eyes="happy", brows="up", mouth="wobble"),
    "guilty": dict(eyes="left", brows="sad", mouth="wavy", sweat=True),
    "grin_conf": dict(eyes="dot", brows=("flat", "up"), mouth="grin"),         # 34
    "warm_smile": dict(eyes="happy", brows="up", mouth="smile"),               # 35
    "play_happy": dict(eyes="closed", brows="up", mouth="smile"),              # 38
    "ahead_grin": dict(eyes="dot", brows="flat", mouth="grin"),                # 39 base
    "wink": dict(eyes=("half", "dot"), brows=("flat", "up"), mouth="grin"),    # 39: s7's wink face
    "absorbed": dict(eyes="down", brows="flat", mouth="flat"),
    "worried_self": dict(eyes="down", brows="sad", mouth="wavy"),
    "stare_huge": dict(eyes="wide", brows="up", mouth="o"),
    "selfie": dict(eyes="half", brows="up", mouth="smirk"),
    "blank": dict(eyes="dot", brows="flat", mouth="line"),
    "smile_up": dict(eyes="happy", brows="up", mouth="smile"),
})

# ============================================================ small helpers
def lyr(draw, k=.6, sat=.84, light=(0.4, -1.0), shade=.14):
    """a prop/place piece drawn on its own layer with the close-up treatment (thin line, warm ink, muted, soft painted shade)"""
    K.thin_lines(k); b = layer(draw); K.warm_ink(b); K.mute(b, sat); K.paint_shade(b, light, shade, .06); return b
def hexrgb(h): return np.array([int(h.lstrip("#")[i:i + 2], 16) for i in (4, 2, 0)], np.float32)
def grey(buf, k=1.0):
    """desaturate a premultiplied layer by k (0 = unchanged)"""
    px = buf[:, :, :3].astype(np.float32); g = (px * np.array([.114, .587, .299], np.float32)).sum(axis=2, keepdims=True)
    buf[:, :, :3] = np.clip(px + (g - px) * k, 0, 255).astype(np.uint8); return buf
def over(a, b):
    al = b[:, :, 3:4].astype(np.float32) / 255; return np.clip(a.astype(np.float32) * (1 - al) + b.astype(np.float32), 0, 255).astype(np.uint8)
def boltp(x, y, s_, a=0):
    p = poly([(0, -30), (14, -30), (4, -6), (16, -6), (-8, 34), (-2, 6), (-14, 6)]); m = skia.Matrix(); m.setTranslate(x, y); m.preRotate(a); m.preScale(s_, s_); p.transform(m); return p

# ============================================================ props
def hot_dog(c, x, y, s=1.0, ang=0, bitten=False):
    """a hot dog in a bun, a yellow mustard zigzag; bitten = a bite out of the near end"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    bun = rect(-92, -18, 92, 34, 30)
    if bitten: bun = minus(bun, union(oval(96, 4, 34, 30), oval(80, -14, 22, 20)))
    sau = capsule(-104, -6, 104, -6, 26)
    if bitten: sau = minus(sau, union(oval(100, -6, 36, 30), oval(84, -20, 22, 20)))
    c.drawPath(sau, strokep(INKB, 8)); c.drawPath(sau, fillp(C("#c4553a"))); c.save(); c.clipPath(sau, doAntiAlias=True); c.drawPath(moved(sau, 0, 10), fillp(C("#9a3a2a"))); c.restore()
    c.drawPath(bun, strokep(INKB, 8)); c.drawPath(bun, fillp(C("#e8b86a"))); c.save(); c.clipPath(bun, doAntiAlias=True); c.drawPath(moved(bun, 0, 14), fillp(C("#c88a44"))); c.restore()
    mz = [(-80 + k * 20, -8 + (8 if k % 2 else -6)) for k in range(9) if -80 + k * 20 < (58 if bitten else 86)]
    if len(mz) > 1: c.drawPath(smooth(mz, False, .3), strokep(C("#ffd23a"), 9))
    if bitten:
        for (bx, by) in ((70, -2), (64, 16)): c.drawCircle(bx, by, 4, fillp(C("#f4e0b0")))
    c.restore()
def coffee_cup(c, x, y, s=1.0, ang=0):
    """a takeaway coffee: white lid, a brown sleeve, no brand"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    cup = poly([(-40, -54), (40, -54), (30, 60), (-30, 60)]); c.drawPath(cup, strokep(INKB, 8)); c.drawPath(cup, fillp(C("#f2eee6")))
    sl = poly([(-37, -10), (37, -10), (33, 28), (-33, 28)]); c.drawPath(sl, fillp(C("#a8784a"))); c.drawPath(sl, strokep(INKB, 5))
    lid = rect(-48, -72, 48, -50, 8); c.drawPath(lid, strokep(INKB, 7)); c.drawPath(lid, fillp(C("#ffffff"))); c.drawPath(rect(-26, -84, 26, -70, 6), fillp(C("#ffffff"))); c.drawPath(rect(-26, -84, 26, -70, 6), strokep(INKB, 5))
    c.restore()
def hotdog_cart(c, x, y, s=1.0, steam=True, umbrella=True):
    """a street hot-dog cart: steel box on two wheels, a red-and-cream striped umbrella, a hand-lettered HOT DOGS board, steam. (x, y) = ground under its middle"""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawPath(oval(0, 0, 260, 30), fillp(C("#1a1020", 90), 8))
    body = rect(-230, -380, 230, -90, 14); c.drawPath(body, strokep(INKB, 9)); c.drawPath(body, fillp(C("#c8ccd2")))
    c.drawPath(rect(-230, -380, 230, -340, 10), fillp(C("#e4e6ea"))); c.drawPath(rect(-210, -320, 210, -120, 8), fillp(C("#d84a3a"))); c.drawPath(rect(-210, -320, 210, -120, 8), strokep(INKB, 6))
    gags.letter(c, "HOT DOGS", 0, -196, 74, fill="#fff2d0", edge="#6a1a14", ew=8, fn=gags.F_BLACK, drop=False)
    for wx in (-150, 150): c.drawCircle(wx, -60, 56, strokep(INKB, 9)); c.drawCircle(wx, -60, 56, fillp(C("#3a3440"))); c.drawCircle(wx, -60, 20, fillp(C("#b8bcc4")))
    for k in range(3): ll = rect(-170 + k * 120, -420, -90 + k * 120, -380, 10); c.drawPath(ll, strokep(INKB, 6)); c.drawPath(ll, fillp(C("#9aa0a8")))
    if steam:
        for k in range(3): c.drawPath(smooth([(-110 + k * 110, -430), (-80 + k * 110, -500), (-120 + k * 110, -570), (-90 + k * 110, -640)], False), strokep(C("#ffffff", 120), 18))
    if umbrella:
        c.drawLine(200, -380, 200, -880, strokep(INKB, 16)); c.drawLine(200, -380, 200, -880, strokep(C("#b8bcc4"), 8))
        cx_, cy_ = 200, -880; n = 8
        for k in range(n):
            a0 = math.pi + k * math.pi / n; a1 = a0 + math.pi / n
            p = poly([(cx_, cy_ - 60), (cx_ + 380 * math.cos(a0), cy_ + 40 + 60 * math.sin(a0) * -1), (cx_ + 380 * math.cos(a1), cy_ + 40 + 60 * math.sin(a1) * -1)])
            c.drawPath(p, fillp(C("#d84a3a" if k % 2 else "#f2e6cc")))
        ed = smooth([(cx_ - 380, cy_ + 40)] + [(cx_ + 380 * math.cos(math.pi + k * math.pi / 16), cy_ + 40 + 30 * (k % 2)) for k in range(1, 16)] + [(cx_ + 380, cy_ + 40)], False)
        dome = poly([(cx_ - 380, cy_ + 40), (cx_, cy_ - 70), (cx_ + 380, cy_ + 40)]); c.drawPath(dome, strokep(INKB, 8))
        c.drawPath(ed, strokep(INKB, 8))
    c.restore()
def guitar(c, x, y, s=1.0, ang=0, col="#c8803a"):
    """an acoustic guitar centred on its body's waist (x, y), neck to the left at angle ang"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    neck = rect(-430, -18, -60, 18, 4); c.drawPath(neck, strokep(INKB, 8)); c.drawPath(neck, fillp(C("#5a3424")))
    for k in range(8): c.drawLine(-400 + k * 40, -18, -400 + k * 40, 18, strokep(C("#d8d0c0"), 3))
    hs = poly([(-430, -26), (-510, -34), (-516, 30), (-430, 26)]); c.drawPath(hs, strokep(INKB, 8)); c.drawPath(hs, fillp(C("#3a2218")))
    for k in range(3):
        for sy in (-36, 36): c.drawCircle(-450 - k * 22, sy, 7, fillp(C("#d8d0c0")))
    body = union(oval(40, 0, 150, 140), oval(-60, 0, 110, 108)); c.drawPath(body, strokep(INKB, 9)); c.drawPath(body, fillp(C(col)))
    c.save(); c.clipPath(body, doAntiAlias=True); c.drawPath(moved(body, 0, 26), fillp(shade_of(col, .78))); c.restore()
    c.drawPath(moved(body, 0, 0), strokep(C("#f2e6cc"), 4))
    c.drawCircle(-30, 0, 44, fillp(C("#24160e"))); c.drawCircle(-30, 0, 52, strokep(C("#8a5a2a"), 6))
    c.drawPath(rect(80, -46, 104, 46, 6), fillp(C("#3a2218")))
    for k in range(-2, 3): c.drawLine(-430, k * 6, 92, k * 6, strokep(C("#f4efe4", 200), 1.6))
    c.restore()
def guitar_case(c, x, y, s=1.0, ang=0, col="#2e2a34"):
    """the guitar case seen from behind on a back: a dark rounded case, two straps, a sticker"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    cs = union(oval(0, 120, 130, 140), oval(0, -20, 100, 100), rect(-40, -330, 40, -40, 30), rect(-56, -420, 56, -320, 26))
    c.drawPath(cs, strokep(INKB, 9)); c.drawPath(cs, fillp(C(col))); c.save(); c.clipPath(cs, doAntiAlias=True); c.drawPath(moved(cs, 22, 0), fillp(C(hexmix(col, "#ffffff", .12)))); c.drawPath(moved(cs, 40, 0), fillp(C(col))); c.restore()
    c.drawPath(cs, strokep(INKB, 6))
    c.drawPath(rect(-58, 140, 2, 190, 8), fillp(C(DL.PINK))); c.drawPath(boltp(-28, 164, .6), fillp(C(DL.BOLT)))
    c.restore()
def price_tag(c, x, y, s=1.0, rot=0, string=True):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    t = poly([(-50, -30), (40, -30), (66, 0), (40, 30), (-50, 30)]); c.drawPath(moved(t, 5, 7), fillp(C("#1a1020", 80))); c.drawPath(t, strokep(INKB, 7)); c.drawPath(t, fillp(C("#f4ead0")))
    c.drawCircle(42, 0, 8, fillp(C("#8a7a60"))); gags.letter(c, "49.99", -6, 13, 32, fill="#d8403a", edge="#f4ead0", ew=0, fn=gags.F_BLACK, drop=False)
    if string: c.drawPath(smooth([(50, 0), (90, -20), (120, 10), (150, -6)], False), strokep(C("#e8e2d0"), 4))
    c.restore()
def pigeon(c, x, y, s=1.0, k=0, face=1):
    """a real pigeon taking off: grey body, a green-purple neck sheen, wings up (0), level (1) or down (2); small orange feet tucked"""
    c.save(); c.translate(x, y); c.scale(s * face, s)
    wy = (-70, -10, 40)[k]
    wing_far = poly([(-10, -10), (-40, wy - 20), (40, wy - 10), (30, -6)]); c.drawPath(wing_far, strokep(INKB, 6)); c.drawPath(wing_far, fillp(C("#8a8e9a")))
    body = union(oval(0, 0, 46, 24, -12), oval(40, -20, 16, 16)); c.drawPath(body, strokep(INKB, 7)); c.drawPath(body, fillp(C("#a8acb8")))
    c.drawPath(oval(28, -12, 14, 12), fillp(C("#6a9a7a", 200))); c.drawPath(oval(24, -6, 10, 8), fillp(C("#8a6a9a", 160)))
    tail = poly([(-40, -6), (-78, -16), (-80, 10), (-40, 8)]); c.drawPath(tail, strokep(INKB, 6)); c.drawPath(tail, fillp(C("#7a7e8a")))
    c.drawPath(poly([(54, -22), (66, -18), (54, -14)]), fillp(C("#3a3034"))); c.drawCircle(44, -24, 3.5, fillp(C("#e86a2a")))
    wing = poly([(-16, -6), (-30, wy + (10 if k == 2 else -10)), (54, wy), (22, -2)]); c.drawPath(wing, strokep(INKB, 7)); c.drawPath(wing, fillp(C("#b8bcc8")))
    for j in range(3): ink_line(c, [(-10 + j * 16, wy + 8 if k != 2 else wy - 6), (2 + j * 16, -4)], 3, C("#7a7e8a"))
    c.restore()
def clipboard(c, x, y, w=820, h=1180, writes=0):
    """the sign-up sheet on a clipboard, seen from directly above: OPEN MIC - SIGN UP, lines 1-5; 'YOU' on line 1 in writes strokes (0-3)"""
    c.drawPath(rect(x - w / 2 + 16, y - h / 2 + 22, x + w / 2 + 16, y + h / 2 + 22, 30), fillp(C("#2a1810", 110), 14))
    bd = rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 30); c.drawPath(bd, strokep(INKB, 10)); c.drawPath(bd, fillp(C("#a8784a")))
    pp = rect(x - w / 2 + 50, y - h / 2 + 90, x + w / 2 - 50, y + h / 2 - 40, 6); c.drawPath(pp, strokep(INKB, 6)); c.drawPath(pp, fillp(C("#f6f0e2")))
    cl = rect(x - 150, y - h / 2 - 30, x + 150, y - h / 2 + 120, 22); c.drawPath(cl, strokep(INKB, 9)); c.drawPath(cl, fillp(C("#b8bcc4"))); c.drawPath(rect(x - 120, y - h / 2 + 10, x + 120, y - h / 2 + 40, 12), fillp(C("#e4e6ea")))
    gags.letter(c, "OPEN MIC", x, y - h / 2 + 240, 92, fill="#2a2a3a", edge="#f6f0e2", ew=0, fn=gags.F_BLACK, drop=False)
    gags.letter(c, "SIGN UP", x, y - h / 2 + 320, 58, fill="#d8403a", edge="#f6f0e2", ew=0, fn=gags.F_BLACK, drop=False)
    for i in range(5):
        ly = y - h / 2 + 470 + i * 140; c.drawLine(x - w / 2 + 170, ly, x + w / 2 - 90, ly, strokep(C("#8a9ab8"), 4))
        gags.letter(c, "%d." % (i + 1), x - w / 2 + 110, ly - 10, 54, fill="#2a2a3a", edge="#f6f0e2", ew=0, fn=gags.F_BLACK, drop=False)
    # 'YOU' in handwriting on line 1: Y, O, U as thick marker strokes
    ly = y - h / 2 + 470; x0 = x - w / 2 + 200; ink = strokep(C("#1a2a6a"), 15)
    strokes = [[smooth([(x0, ly - 110), (x0 + 40, ly - 60), (x0 + 80, ly - 112)], False), smooth([(x0 + 40, ly - 60), (x0 + 42, ly - 6)], False)],
               [oval(x0 + 150, ly - 56, 44, 52)],
               [smooth([(x0 + 230, ly - 112), (x0 + 236, ly - 30), (x0 + 270, ly - 4), (x0 + 306, ly - 30), (x0 + 312, ly - 112)], False)]]
    for k in range(min(writes, 3)):
        for p in strokes[k]: c.drawPath(p, ink)
    return (x0 + (40, 150, 312)[max(0, min(writes, 3) - 1)], ly - (6, 56, 110)[max(0, min(writes, 3) - 1)]) if writes else (x0, ly - 110)
def pen(c, x, y, ang=-35, s=1.0):
    """a marker pen, tip at (x, y), body up and to the right"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    b = rect(14, -14, 230, 14, 12); c.drawPath(b, strokep(INKB, 8)); c.drawPath(b, fillp(C("#2a3a7a"))); c.drawPath(rect(150, -14, 230, 14, 10), fillp(C("#1a2a5a")))
    t = poly([(0, 0), (16, -11), (16, 11)]); c.drawPath(t, fillp(C("#1a2a6a"))); c.drawPath(t, strokep(INKB, 5)); c.restore()
def paused_plate(c, x=540, y=360):
    """the game's pause card: a dark translucent plate, the two-bar pause icon, PAUSED, and a greyed RESUME under it"""
    p = rect(x - 340, y - 140, x + 340, y + 150, 40); c.drawPath(moved(p, 10, 12), fillp(C("#0a0c10", 120))); c.drawPath(p, fillp(C("#1c2028", 215))); c.drawPath(p, strokep(C("#e8eef2", 230), 6))
    for dx in (-250, -186): c.drawPath(rect(x + dx, y - 70, x + dx + 44, y + 70, 10), fillp(C("#f2f2f2")))
    gags.letter(c, "PAUSED", x + 70, y + 40, 112, fill="#ffffff", edge="#10161c", ew=10, fn=gags.F_BLACK, drop=False)
    gags.letter(c, "RESUME", x, y + 230, 50, fill="#9aa0a8", edge="#10161c", ew=7, fn=gags.F_BLACK, drop=False)
    c.drawPath(poly([(x - 140, y + 196), (x - 140, y + 232), (x - 112, y + 214)]), fillp(C("#9aa0a8")))
def hud_wide(c, x, y, name, frac, col="#e8403a", w=800):
    """the stat plate (shot 6's look) sized for a long name: name, a fat bar, the percent"""
    h = 160; p = rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 40)
    c.drawPath(moved(p, 6, 8), fillp(C("#0a0c10", 120))); c.drawPath(p, fillp(C("#24303c", 228))); c.drawPath(p, strokep(C("#e8eef2", 235), 6))
    gags.letter(c, name, x, y - 14, 60, fill="#ffffff", edge="#10161c", ew=7, fn=gags.F_BLACK, drop=False)
    bx0, bx1, by0, by1 = x - w / 2 + 36, x + w / 2 - 150, y + 16, y + 54
    c.drawPath(rect(bx0, by0, bx1, by1, 18), fillp(C("#10161c")))
    if frac > 0: c.drawPath(rect(bx0, by0, bx0 + max(28, (bx1 - bx0) * frac), by1, 18), fillp(C(col)))
    c.drawPath(rect(bx0, by0, bx1, by1, 18), strokep(C("#e8eef2", 160), 3))
    gags.letter(c, "%d%%" % round(frac * 100), x + w / 2 - 30, by1 - 2, 46, fill="#ffffff", edge="#10161c", ew=5, fn=gags.F_BLACK, align="r", drop=False)

# --- worry icons (each centred at x, y in a ~120 px bubble)
def icon_comb(c, x, y):
    b = rect(x - 50, y - 16, x + 50, y + 4, 6); c.drawPath(b, strokep(INKB, 6)); c.drawPath(b, fillp(C("#e86a8a")))
    for k in range(9): c.drawPath(rect(x - 46 + k * 11, y + 2, x - 40 + k * 11, y + 30, 2), fillp(C("#e86a8a")))
def icon_belly(c, x, y):
    b = oval(x, y + 4, 42, 34); c.drawPath(b, strokep(INKB, 6)); c.drawPath(b, fillp(C("#f4e0c8"))); c.drawCircle(x + 2, y + 8, 4, fillp(C("#8a5a4a")))
    for s_ in (-1, 1): ink_line(c, [(x + s_ * 54, y - 6), (x + s_ * 66, y + 4)], 4, C("#d8403a"))
def icon_spot(c, x, y):
    c.drawPath(oval(x, y, 42, 42), strokep(INKB, 6)); c.drawPath(oval(x, y, 42, 42), fillp(C("#f8f5f0"))); c.drawCircle(x + 14, y + 8, 10, fillp(C("#e8403a")))
    for a in (-40, 0, 40): ar = math.radians(a - 90); ink_line(c, [(x + 14 + 18 * math.cos(ar), y + 8 + 18 * math.sin(ar)), (x + 14 + 28 * math.cos(ar), y + 8 + 28 * math.sin(ar))], 3, C("#e8403a"))
def icon_battery(c, x, y):
    b = rect(x - 48, y - 24, x + 40, y + 24, 6); c.drawPath(b, strokep(INKB, 7)); c.drawPath(b, fillp(C("#f8f5f0"))); c.drawPath(rect(x + 40, y - 10, x + 50, y + 10, 3), fillp(C("#2a2a30")))
    c.drawPath(rect(x - 42, y - 18, x - 34, y + 18, 3), fillp(C("#e8403a"))); gags.letter(c, "1%", x + 2, y + 12, 30, fill="#e8403a", edge="#f8f5f0", ew=0, fn=gags.F_BLACK, drop=False)
def icon_clock(c, x, y):
    c.drawCircle(x, y, 40, strokep(INKB, 7)); c.drawCircle(x, y, 40, fillp(C("#f8f5f0"))); ink_line(c, [(x, y), (x, y - 26)], 6, INKB); ink_line(c, [(x, y), (x + 20, y + 6)], 6, INKB)
    gags.letter(c, "!", x + 54, y + 16, 44, fill="#e8403a", edge="#f8f5f0", ew=0, fn=gags.F_BLACK, drop=False)
def icon_mirror(c, x, y):
    m = oval(x, y - 6, 30, 38); c.drawPath(m, strokep(INKB, 7)); c.drawPath(m, fillp(C("#cfe6f2"))); c.drawPath(capsule(x, y + 30, x, y + 52, 10), fillp(C("#a8784a")))
    ink_line(c, [(x - 12, y - 22), (x - 2, y - 30)], 4, C("#ffffff"))
WORRY = dict(comb=icon_comb, belly=icon_belly, spot=icon_spot, battery=icon_battery, clock=icon_clock, mirror=icon_mirror)

def mini_you(c, x, y, r, expr="smile"):
    """YOUR face as a round portrait crop (the funeral photo's look), centred x, y, radius r"""
    cl = oval(x, y, r, r); c.save(); c.clipPath(cl, doAntiAlias=True); c.drawPath(cl, fillp(C("#9fc4e0")))
    old = D.LIGHT[0]; D.LIGHT[0] = (-.6, -1.0); M.actor(c, "you", x, y + r * .05, r / 150, view="front", face=1, expr=expr, ground=False); D.LIGHT[0] = old
    c.restore(); c.drawPath(cl, strokep(INKB, 6))

def cutout(fig, face=1, depth=16, col="#b48a5a", fade=.35, squash=1.0, pivot_x=None):
    """a figure layer turned into a cardboard stand-up: the print faded (it reads as print, not a person), the silhouette's cut edge in brown
    cardboard showing `depth` px on the far side, a thin light top edge, and the stand's brace behind it. squash < 1 narrows it (seen turned)."""
    out = fig.copy()
    if squash != 1.0:
        a = out[:, :, 3]; xs = np.where(a.max(axis=0) > 0)[0]
        px_ = pivot_x if pivot_x is not None else (xs.min() + xs.max()) / 2 if len(xs) else 540
        M_ = np.float32([[squash, 0, px_ * (1 - squash)], [0, 1, 0]]); out = cv2.warpAffine(out, M_, (out.shape[1], out.shape[0]), flags=cv2.INTER_AREA)
    a = out[:, :, 3].astype(np.float32) / 255
    px = out[:, :, :3].astype(np.float32); g = px.mean(axis=2, keepdims=True)                   # faded print: less contrast, a warm paper cast
    paper = hexrgb("#e8dcc4") * a[..., None]
    px = px * (1 - fade) + (g * .3 + paper * .7) * fade
    out[:, :, :3] = np.clip(px, 0, 255).astype(np.uint8)
    edge = np.zeros_like(out); al = (a > .4).astype(np.uint8)
    cc = hexrgb(col)
    for k in range(depth, 0, -1):                                          # the cut edge: the silhouette stacked behind, offset toward the far side
        sh = DL._shift(al.astype(np.float32), -face * k, 0) > 0
        edge[sh, :3] = (cc * (.75 + .25 * (k / depth))).astype(np.uint8); edge[sh, 3] = 255
    ol = cv2.dilate(edge[:, :, 3], np.ones((5, 5), np.uint8)) > 0                    # a dark outline round the edge
    ink = np.zeros_like(out); ink[ol] = (54, 40, 46, 255); ink = over(ink, edge)
    res = over(ink, out)
    return res
def cutout_back(c, x0, y0, x1, y1, face=1, arrow=True):
    """the plain cardboard back of a stand-up, close in the left third: brown board with its corrugated edge, the folding strut, THIS SIDE UP"""
    sil = smooth([(x0 + 40, y0 + 260), (x0 + 60, y0 + 80), (x0 + 200, y0 - 10), (x1 - 60, y0 + 40), (x1 - 10, y0 + 240), (x1 - 30, y0 + 520), (x1 + 40, y0 + 700), (x1 + 60, y1 + 40), (x0 - 40, y1 + 40), (x0 - 30, y0 + 700), (x0 + 10, y0 + 520)], k=.18)
    c.drawPath(sil, strokep(INKB, 12)); c.drawPath(sil, fillp(C("#9a7a54")))
    c.save(); c.clipPath(sil, doAntiAlias=True)
    for k in range(40): c.drawLine(x0 - 60 + k * 18, y0 - 40, x0 - 60 + k * 18, y1 + 60, strokep(C("#8a6c48", 150), 3))
    c.drawPath(moved(sil, 40, 0), fillp(C("#7a5e3e", 120)))
    c.restore()
    c.drawPath(sil, strokep(C("#c8a878"), 5))
    st = poly([((x0 + x1) / 2 - 40, y0 + 620), ((x0 + x1) / 2 + 40, y0 + 620), ((x0 + x1) / 2 + 90, y1 + 40), ((x0 + x1) / 2 - 10, y1 + 40)])
    c.drawPath(st, strokep(INKB, 9)); c.drawPath(st, fillp(C("#b09068"))); ink_line(c, [((x0 + x1) / 2, y0 + 640), ((x0 + x1) / 2 + 40, y1)], 4, C("#8a6c48"))
    c.drawPath(rect((x0 + x1) / 2 - 70, y0 + 600, (x0 + x1) / 2 + 70, y0 + 640, 8), fillp(C("#d8c8a0", 200)))                  # the tape over the strut's hinge
    if arrow:
        ax, ay = x0 + (x1 - x0) * .44, y0 + 330
        c.drawPath(poly([(ax, ay - 70), (ax + 46, ay - 14), (ax + 16, ay - 14), (ax + 16, ay + 50), (ax - 16, ay + 50), (ax - 16, ay - 14), (ax - 46, ay - 14)]), fillp(C("#3a2a22")))
        gags.letter(c, "THIS SIDE UP", ax, ay + 84, 22, fill="#3a2a22", edge="#9a7a54", ew=0, fn=gags.F_BLACK, drop=False)

def you_face_bubble(c, x, y, w, h, tail_to, wipe=0.0, question=0.0):
    """the shot-2 thought bubble holding YOUR face; wipe 0..1 rubs the face out left to right (an eraser wipe), question 0..1.1 pops a grey '?'"""
    import shots_15s as S15
    S15.thought_bubble(c, x, y, w, h, tail_to)
    r = min(w, h) * .3
    if wipe < 1:
        c.save(); c.clipRect(skia.Rect.MakeLTRB(x - r - 4 + (2 * r + 8) * wipe, y - r - 6, x + r + 8, y + r + 8)); mini_you(c, x, y, r); c.restore()
        if 0 < wipe < 1:
            ex = x - r + 2 * r * wipe                                      # the eraser's smudge at the wipe edge
            c.drawPath(rect(ex - 18, y - r * .9, ex + 18, y + r * .9, 14), fillp(C("#f6f2ea")))
            for k in range(4): ink_line(c, [(ex - 30 - k * 10, y - r * .6 + k * 22), (ex - 10 - k * 10, y - r * .5 + k * 22)], 3, C("#c8c0b4"))
    if question > 0:
        c.save(); c.translate(x, y + 20); c.scale(question, question); gags.letter(c, "?", 0, r * .5, r * 1.7, fill="#9aa0a8", edge="#4a4650", ew=r * .14, fn=gags.F_BLACK, drop=False); c.restore()

# ============================================================ places (full 1080 x 1920 sets, drawn sharp; the shots put them through K.backdrop)
PLUM, PLUM_D = "#7a5a76", "#5a3e58"
def room_high(c):
    """YOU's room from the ceiling corner, daylight: plum walls up top, floorboards, a rug, the bed corner bottom right, the wardrobe on the left wall
    (the pink sleeve caught in its door), the full-length mirror, the window with the lamp, the open-mic flyer, the guitar case leaning, the shopping bag"""
    D.LIGHT[0] = (0.6, -0.8)
    vgrad(c, (0, 0, W, H), "#c49a6a", "#a87a50")                                         # the floor: warm boards in perspective
    for k in range(-6, 16): hand_line(c, 540 + k * 150 - 900, H + 40, 540 + (k - 4) * 60, -40, C("#8e6440"), 5)
    for k in range(14): hand_line(c, -20, 140 + k * k * 9 + k * 40, W + 20, 120 + k * k * 9 + k * 40, C("#9e7048", 160), 3)
    back = poly([(0, 0), (W, 0), (W, 470), (220, 560), (0, 520)]); c.drawPath(back, fillp(C(PLUM)))                 # the back wall (top) and the left wall
    left = poly([(0, 0), (220, 0), (220, 560), (0, 1240)]); c.drawPath(left, fillp(C(PLUM_D)))
    hand_line(c, 220, 0, 220, 560, INKB, 8); hand_line(c, 220, 560, W + 10, 470, INKB, 8); hand_line(c, 220, 560, -10, 1250, INKB, 8)
    c.drawPath(poly([(220, 540), (W, 452), (W, 470), (220, 560)]), fillp(C("#f2e6d2")))                            # skirting
    c.drawPath(poly([(0, 1210), (220, 540), (220, 560), (0, 1244)]), fillp(C("#e8dcc8")))
    # the window with the lamp on the back wall
    win = rect(560, 70, 830, 380, 6); box(c, win, "#cfe0ea", INKB, 8); vgrad(c, (574, 84, 816, 366), "#aac6dc", "#e6eef2")
    c.drawLine(695, 70, 695, 380, strokep(C("#f2ece2"), 12)); c.drawLine(560, 225, 830, 225, strokep(C("#f2ece2"), 12)); c.drawPath(win, strokep(C("#f2ece2"), 12)); c.drawPath(win, strokep(INKB, 4))
    box(c, rect(870, 300, 950, 470, 4), "#6a4a34", INKB, 6); box(c, poly([(860, 230), (960, 230), (980, 300), (840, 300)]), "#ffe8b0", INKB, 6)
    # the flyer
    fl = turned(rect(400, 130, 500, 270, 3), 4, 450, 200); box(c, fl, "#f2e6cc", INKB, 5)
    gags.letter(c, "OPEN", 450, 178, 26, fill="#d8403a", edge="#f2e6cc", ew=0, fn=gags.F_BLACK, drop=False); gags.letter(c, "MIC", 450, 212, 26, fill="#2a2a3a", edge="#f2e6cc", ew=0, fn=gags.F_BLACK, drop=False)
    c.drawCircle(450, 245, 14, fillp(C("#e8c25a")))
    # the wardrobe on the left wall (in perspective), a pink sleeve caught in its door
    wd = poly([(30, 140), (200, 90), (200, 620), (30, 860)]); box(c, wd, "#8a5a3a", INKB, 8); ink_line(c, [(115, 115), (115, 740)], 6, INKB)
    c.drawCircle(100, 420, 9, fillp(C("#e8c25a"))); c.drawCircle(130, 410, 9, fillp(C("#e8c25a")))
    sl = smooth([(112, 470), (150, 500), (160, 600), (130, 640), (114, 560)], k=.2); c.drawPath(sl, strokep(INKB, 6)); c.drawPath(sl, fillp(C(DL.PINK)))
    # the mirror on the back wall
    mr = rect(300, 230, 400, 560, 40); box(c, mr, "#cfe2ea", INKB, 8); c.drawPath(rect(300, 230, 400, 560, 40), strokep(C("#c8a060"), 10)); ink_line(c, [(320, 300), (350, 260)], 5, C("#ffffff"))
    # the rug, round, in the middle of the floor
    rg = oval(560, 1080, 380, 230); c.drawPath(rg, strokep(INKB, 8)); c.drawPath(rg, fillp(C("#c8604a")))
    for rr in (300, 220): c.drawPath(oval(560, 1080, rr, rr * .6), strokep(C("#f2c87a"), 10))
    # the guitar case leaning on the back wall
    c.save(); c.translate(960, 640); c.rotate(-8); c.scale(.6, .55); guitar_case(c, 0, 0, 1.0); c.restore()
    # the shopping bag on the floor by the wardrobe
    bg = poly([(240, 820), (360, 800), (370, 960), (250, 980)]); box(c, bg, "#5f8e98", INKB, 7)
    c.drawPath(smooth([(260, 800), (300, 760), (350, 790)], False), strokep(C(DL.PINK), 16)); c.drawPath(smooth([(270, 824), (300, 770), (340, 812)], False), strokep(INKB, 5))
    # the bed corner bottom right: frame, duvet, pillow
    bed = poly([(560, 1500), (W + 40, 1360), (W + 40, H + 40), (640, H + 40)]); box(c, bed, "#6a4a34", INKB, 8)
    dv = smooth([(600, 1530), (W + 40, 1400), (W + 40, H + 40), (700, H + 40)], k=.1); box(c, dv, "#d8cce4", INKB, 7)
    for k in range(4): c.drawPath(smooth([(680 + k * 90, 1580 - k * 20), (720 + k * 90, 1700), (700 + k * 90, 1880)], False), strokep(C("#b8a8c8"), 8))
    # daylight: a window patch on the floor
    c.drawPath(poly([(600, 640), (900, 600), (980, 860), (640, 920)]), fillp(C("#fff0d0", 60), 10))
    vignette(c, 60, "#2a1a2a")
def room_window(c, sun=False):
    """the window wall behind YOU's head, close: the window frame (four panes), curtains, the sill; rain outside (blue-grey), or morning sun"""
    D.LIGHT[0] = (0.0, -1.0)
    vgrad(c, (0, 0, W, H), "#5a4a5e" if not sun else "#c8a88a", "#3a2e40" if not sun else "#a8806a")
    win = rect(140, 80, 940, 1180, 10)
    c.save(); c.clipPath(win, doAntiAlias=True)
    if sun:
        vgrad(c, (140, 80, 940, 1180), "#7ab8e8", "#e8f2f6")
        for (x_, y_, s_, sd) in ((300, 360, 1.0, 2), (820, 520, .7, 4)): cloud(c, x_, y_, s_, "#ffffff", "#d8e6f2", sd)
        for k in range(4): c.drawRect(skia.Rect.MakeLTRB(140 + k * 210, 900 - k * 40, 300 + k * 210, 1180), fillp(C(("#a8b8c8", "#b8c4d0", "#9aacbc")[k % 3])))
    else:
        vgrad(c, (140, 80, 940, 1180), "#5a6a80", "#8a98a8")
        for k in range(5): c.drawRect(skia.Rect.MakeLTRB(140 + k * 170, 860 - k * 30 * (k % 2), 290 + k * 170, 1180), fillp(C(("#4a5668", "#566274")[k % 2])))
    c.restore()
    for xx in (540,): c.drawLine(xx, 80, xx, 1180, strokep(C("#efe6da"), 26)); c.drawLine(xx, 80, xx, 1180, strokep(INKB, 4))
    c.drawLine(140, 630, 940, 630, strokep(C("#efe6da"), 26)); c.drawPath(win, strokep(C("#efe6da"), 34)); c.drawPath(win, strokep(INKB, 5))
    for s_ in (-1, 1):                                                       # the curtains
        cx_ = 540 + s_ * 470; cu = smooth([(cx_ - 120, 0), (cx_ + 120, 0), (cx_ + 90 * s_ + 30, 1260), (cx_ - 60 * s_ - 30, 1280)], k=.14)
        box(c, cu, "#c88a6a" if sun else "#6a5a7a", INKB, 7)
        for k in range(3): c.drawPath(smooth([(cx_ - 70 + k * 60, 20), (cx_ - 60 + k * 60, 700), (cx_ - 74 + k * 60, 1250)], False), strokep(C("#8a5a4a" if sun else "#4a3e5a"), 8))
    c.drawPath(rect(80, 1180, 1000, 1240, 8), fillp(C("#efe6da"))); c.drawPath(rect(80, 1180, 1000, 1240, 8), strokep(INKB, 6))
    if not sun: vignette(c, 90, "#141020")
def rain_streaks(c, lf, x0=150, y0=90, x1=930, y1=1170, seed=3):
    """rain sliding down the glass (drawn each frame, behind YOU): thin streaks and beads"""
    r = random.Random(seed); c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, y0, x1, y1))
    for k in range(46):
        x = r.uniform(x0, x1); sp = r.uniform(5, 11); ln = r.uniform(40, 120); y = (r.uniform(0, y1 - y0 + 200) + lf * sp) % (y1 - y0 + 200) + y0 - 100
        c.drawLine(x, y, x - 2, y + ln, strokep(C("#d8e4f0", 110), 3))
        c.drawCircle(x - 2, y + ln, 4.5, fillp(C("#e8f0f8", 140)))
    for k in range(30): c.drawCircle(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(3, 7), fillp(C("#dfe8f2", 90)))
    c.restore()
def room_side(c):
    """the room seen side on, sunlit: cream wall with sun stripes from the window off-left, the flyer, floorboards, a bed edge at the right"""
    D.LIGHT[0] = (-0.8, -0.6)
    vgrad(c, (0, 0, W, 1500), "#e8d6bc", "#d8c0a0")
    for k in range(5): c.drawPath(poly([(60 + k * 190, 120), (150 + k * 190, 120), (260 + k * 190, 1500), (170 + k * 190, 1500)]), fillp(C("#fff2d6", 150), 6))   # sun stripes
    c.drawPath(rect(0, 1440, W, 1500, 0), fillp(C("#f2e6d2"))); hand_line(c, -10, 1500, W + 10, 1500, INKB, 7)
    vgrad(c, (0, 1500, W, H), "#b88a5a", "#8e6440")
    for k in range(6): hand_line(c, -10, 1540 + k * k * 12 + k * 30, W + 10, 1540 + k * k * 12 + k * 30, C("#7a5434"), 4)
    fl = turned(rect(760, 260, 920, 480, 3), 4, 840, 370); box(c, fl, "#f2e6cc", INKB, 6)
    gags.letter(c, "OPEN", 840, 330, 40, fill="#d8403a", edge="#f2e6cc", ew=0, fn=gags.F_BLACK, drop=False); gags.letter(c, "MIC", 840, 380, 40, fill="#2a2a3a", edge="#f2e6cc", ew=0, fn=gags.F_BLACK, drop=False)
    c.drawCircle(840, 430, 20, fillp(C("#e8c25a")))
    box(c, rect(-40, 380, 160, 760, 6), "#f2ead8", INKB, 6); box(c, rect(-20, 400, 140, 740, 3), "#b8d4e6", INKB, 4)      # a picture frame / window edge at the left
def room_mirror(c):
    """34: the mirror wall from the front: cream wall in morning light, the mirror's gilt frame edge at the right, the window light from the left"""
    D.LIGHT[0] = (-0.8, -0.6)
    vgrad(c, (0, 0, W, H), "#f0dcc0", "#d8b894")
    for k in range(3): c.drawPath(poly([(-100 + k * 260, 0), (40 + k * 260, 0), (360 + k * 260, H), (220 + k * 260, H)]), fillp(C("#fff4dc", 130), 10))
    fr = rect(860, -40, 1140, 1500, 30); c.drawPath(fr, strokep(INKB, 10)); c.drawPath(fr, fillp(C("#c8a060"))); c.drawPath(rect(900, 0, 1140, 1460, 20), fillp(C("#cfe2ea")))
    c.drawPath(rect(900, 0, 1140, 1460, 20), strokep(INKB, 6)); ink_line(c, [(930, 300), (990, 200)], 8, C("#ffffff")); ink_line(c, [(940, 380), (1010, 260)], 5, C("#ffffff"))
    box(c, rect(-60, 200, 220, 700, 6), "#f2ead8", INKB, 6); vgrad(c, (-40, 220, 200, 680), "#bfe0f4", "#f4f8f8")             # the window at the left edge
def street_pavement(c, grey=False):
    """the street at eye level along the pavement: shop fronts with awnings and windows, a door, a lamp post, a bin, the kerb"""
    D.LIGHT[0] = (0.6, -0.8)
    vgrad(c, (0, 0, W, 500), "#a8c8e0" if not grey else "#a8b0b8", "#e8eef0" if not grey else "#c8ccd0")
    cols = ("#c8785a", "#5a8a7a", "#d8b46a", "#7a6a9a") if not grey else ("#8a8a8e", "#7a7e82", "#9a9a9a", "#86868a")
    for k, x0 in enumerate((-40, 300, 620, 900)):
        x1 = x0 + 330; col = cols[k % 4]
        box(c, rect(x0, 160, x1, 1400), shade_of(col, .9) if k % 2 else col, INKB, 8)
        aw = poly([(x0 + 10, 520), (x1 - 10, 520), (x1 + 20, 640), (x0 - 20, 640)])
        c.drawPath(aw, fillp(C("#f2e6cc"))); c.save(); c.clipPath(aw, doAntiAlias=True)
        for j in range(8): c.drawRect(skia.Rect.MakeLTRB(x0 - 20 + j * 46, 500, x0 + j * 46, 660), fillp(C(col)))
        c.restore(); c.drawPath(aw, strokep(INKB, 7))
        box(c, rect(x0 + 30, 680, x1 - 30, 1220, 6), "#c8dce6" if not grey else "#b8bec4", INKB, 7)
        c.drawPath(poly([(x0 + 40, 700), (x0 + 140, 700), (x0 + 60, 1200), (x0 + 40, 1200)]), fillp(C("#ffffff", 70)))
        for j in range(2): box(c, rect(x0 + 40 + j * 140, 250, x0 + 150 + j * 140, 430, 4), "#e8eef0" if not grey else "#c8ccd0", INKB, 6)
    vgrad(c, (0, 1400, W, H), "#c8b8a4" if not grey else "#a8a8a8", "#a89480" if not grey else "#8e8e90")
    for k in range(8): hand_line(c, -10, 1440 + k * 70, W + 10, 1440 + k * 70, C("#9a8a78" if not grey else "#8a8a8a"), 4)
    for k in range(9): hand_line(c, k * 140, 1400, k * 160 - 100, H, C("#9a8a78" if not grey else "#8a8a8a"), 4)
    hand_line(c, -10, 1400, W + 10, 1400, INKB, 8)
def street_high(c):
    """30: the street seen from a first-floor window: the pavement in a diagonal band, paving stones, the kerb and a strip of road at the right,
    the shop fronts' bases at the left, a bin, a bike rack, a tree pit; clear morning, long soft shadows"""
    D.LIGHT[0] = (0.6, -0.8)
    vgrad(c, (0, 0, W, H), "#d8c8b0", "#c8b496")
    road = poly([(780, -40), (W + 40, -40), (W + 40, H + 40), (980, H + 40)]); c.drawPath(road, fillp(C("#6a6670")))
    for k in range(6): c.drawPath(rect(W - 60, 80 + k * 340, W - 40, 260 + k * 340, 4), fillp(C("#f2ead8")))
    c.drawPath(poly([(760, -40), (800, -40), (1000, H + 40), (960, H + 40)]), fillp(C("#e8dcc8"))); hand_line(c, 800, -40, 1000, H + 40, INKB, 7); hand_line(c, 760, -40, 960, H + 40, INKB, 6)
    for j in range(-2, 14):
        hand_line(c, -10, j * 160 + 40, 900, j * 160 - 40, C("#b09c80"), 4)
    for j in range(8): hand_line(c, 60 + j * 120, -40, 200 + j * 120, H + 40, C("#b09c80"), 4)
    sf = poly([(-40, -40), (130, -40), (60, H + 40), (-40, H + 40)]); c.drawPath(sf, fillp(C("#7a5a6a"))); hand_line(c, 130, -40, 60, H + 40, INKB, 8)   # the shop fronts' walls below us
    for k in range(4): box(c, poly([(120 - k * 14, 200 + k * 440), (190 - k * 14, 200 + k * 440), (180 - k * 14, 420 + k * 440), (110 - k * 14, 420 + k * 440)]), "#d8a64a", INKB, 6)   # awning tops
    bn = oval(860, 520, 48, 40); c.drawPath(bn, strokep(INKB, 7)); c.drawPath(bn, fillp(C("#3a4a3a"))); c.drawPath(oval(860, 520, 34, 28), fillp(C("#1e2820")))
    for k in range(4): c.drawPath(smooth([(830 + k * 18, 1580), (830 + k * 18, 1520), (850 + k * 18, 1500), (870 + k * 18, 1520)], False), strokep(C("#3a3a44"), 8))
    c.drawPath(oval(880, 1140, 70, 50), fillp(C("#5a4a34"))); c.drawPath(oval(880, 1140, 70, 50), strokep(INKB, 6)); c.drawPath(oval(880, 1120, 90, 70), fillp(C("#4a7a4a", 200)))
    for k in range(3): c.drawPath(poly([(200 + k * 260, 300 + k * 520), (760, 160 + k * 520), (760, 220 + k * 520), (200 + k * 260, 360 + k * 520)]), fillp(C("#ffffff", 30), 8))
def crossing_eye(c):
    """32: a busy crossing at eye level: zebra stripes across the road toward us, the far pavement and shop fronts, the hot-dog cart at the right corner"""
    D.LIGHT[0] = (0.6, -0.8); HZ = 760
    vgrad(c, (0, 0, W, HZ), "#9ac4e4", "#e6eef2")
    for (x_, y_, s_, sd) in ((220, 160, 1.0, 3), (820, 260, .8, 5)): cloud(c, x_, y_, s_, "#ffffff", "#dde8f2", sd)
    cols = ("#c8785a", "#6a8aa0", "#d8b46a", "#8a6a8a", "#7a9a6a")
    for k in range(6):
        x0 = -60 + k * 200; t = 260 + (k % 3) * 70; col = cols[k % 5]
        box(c, rect(x0, t, x0 + 210, 900), col, INKB, 7)
        for j in range(3):
            for i in range(2): box(c, rect(x0 + 30 + i * 90, t + 40 + j * 130, x0 + 100 + i * 90, t + 120 + j * 130, 3), "#e8eef0", INKB, 5)
        box(c, rect(x0 + 20, 760, x0 + 190, 900, 3), "#c8dce6", INKB, 5)
    vgrad(c, (0, 880, W, 960), "#c8b8a4", "#b8a690"); hand_line(c, -10, 960, W + 10, 960, INKB, 7)
    vgrad(c, (0, 960, W, H), "#6a6670", "#5a5662")
    for k in range(8):                                                       # the zebra stripes coming toward us
        y0 = 980 + (k ** 1.55) * 26; y1 = y0 + 16 + k * 9
        c.drawPath(poly([(-40, y0), (W + 40, y0 - 6), (W + 40, y1 - 6), (-40, y1)]), fillp(C("#f2eee6")))
    c.drawLine(840, 700, 840, 980, strokep(INKB, 14)); c.drawLine(840, 700, 840, 980, strokep(C("#3a3a40"), 8))
    box(c, rect(810, 620, 870, 720, 10), "#2a2a30", INKB, 6); c.drawCircle(840, 650, 14, fillp(C("#e84a3a"))); c.drawCircle(840, 690, 14, fillp(C("#4a3a30")))
def cart_corner(c):
    """33: the street corner behind the cart, morning: shop fronts with an awning, a lamp post, the far road, sun from the right"""
    street_pavement(c)
    glow(c, 900, 200, 600, "#fff2d0", 120)
def busstop_rev(c):
    """35: the bus stop from behind the bench, peach late-afternoon light: the shelter's glass and frame, the timetable, the street beyond"""
    D.LIGHT[0] = (-0.6, -0.8)
    vgrad(c, (0, 0, W, H), "#f2c8a8", "#d89a80")
    for k, x0 in enumerate((-60, 280, 600, 880)): box(c, rect(x0, 300 - (k % 2) * 80, x0 + 300, 1300), ("#c88a7a", "#b8a08a", "#d0a88a", "#a88a8a")[k], INKB, 6)
    vgrad(c, (0, 1180, W, H), "#a88a7a", "#8a6a62")
    sh = rect(40, 120, 1040, 1300, 0)
    c.drawPath(sh, fillp(C("#e8f0f4", 60))); c.drawLine(60, 120, 60, 1320, strokep(INKB, 18)); c.drawLine(60, 120, 60, 1320, strokep(C("#8a8a98"), 10))
    c.drawLine(1020, 120, 1020, 1320, strokep(INKB, 18)); c.drawLine(1020, 120, 1020, 1320, strokep(C("#8a8a98"), 10))
    box(c, rect(20, 80, 1060, 140, 8), "#8a8a98", INKB, 7)
    tt = rect(760, 380, 960, 700, 6); box(c, tt, "#f4f2ea", INKB, 6)
    for k in range(7): c.drawLine(780, 420 + k * 38, 940, 420 + k * 38, strokep(C("#9aa0b0"), 5))
    gags.letter(c, "BUS", 860, 410, 30, fill="#2a5aa0", edge="#f4f2ea", ew=0, fn=gags.F_BLACK, drop=False)
    for k in range(5): c.drawPath(poly([(100 + k * 200, 140), (160 + k * 200, 140), (60 + k * 200, 1300), (0 + k * 200, 1300)]), fillp(C("#ffffff", 26)))
    glow(c, 200, 300, 700, "#ffd8b0", 120)
def counter_top(c):
    """36: the cafe counter from directly above: honey wood planks, a coffee ring, a saucer edge, amber lamp light"""
    vgrad(c, (0, 0, W, H), "#b8844e", "#9a6a3e")
    for k in range(9): hand_line(c, k * 130 - 20, -40, k * 130 + 10, H + 40, C("#8a5a32"), 5)
    r = random.Random(5)
    for k in range(40): x = r.uniform(0, W); y = r.uniform(0, H); c.drawPath(smooth([(x, y), (x + 6, y + 60), (x, y + 120)], False), strokep(C("#a87240", 160), 3))
    c.drawPath(oval(170, 1560, 110, 108), strokep(C("#6a3e1e", 120), 10)); c.drawPath(oval(176, 1566, 100, 98), strokep(C("#7a4a26", 80), 4))
    sc = oval(960, 1680, 190, 190); c.drawPath(sc, strokep(INKB, 8)); c.drawPath(sc, fillp(C("#f2ece2"))); c.drawPath(oval(960, 1680, 120, 120), fillp(C("#5a3420"))); c.drawPath(oval(960, 1680, 120, 120), strokep(INKB, 6))
    c.drawPath(oval(940, 1660, 50, 30), fillp(C("#c89a6a", 160)))
    glow(c, 500, 500, 900, "#ffc870", 120)
def street_up_sunset(c):
    """37: looking up the street at sunset toward the cafe at the far end: one-point perspective, its lit OPEN MIC sign, long blue shadows"""
    D.LIGHT[0] = (0.0, -1.0); VX, HZ = 540, 880
    vgrad(c, (0, 0, W, 600), "#5a4a8a", "#e8786a"); vgrad(c, (0, 600, W, HZ), "#e8786a", "#ffc070")
    for (x_, y_, s_, sd) in ((180, 220, 1.2, 1), (860, 330, .9, 2)): cloud(c, x_, y_, s_, "#ffb8a0", "#c86a7a", sd)
    glow(c, VX, HZ - 60, 700, "#ffc070", 200); c.drawCircle(VX + 150, HZ - 70, 80, fillp(C("#fff0c8")))
    def side(sgn, col, wcol):
        xn = -60 if sgn < 0 else W + 60; xf = VX - 110 if sgn < 0 else VX + 110
        tn, tf = -260, HZ - 330
        q = poly([(xn, tn), (xf, tf), (xf, HZ + 30), (xn, H)]); box(c, q, col, INKB, 7)
        for k in range(7):
            t = (k + .5) / 7; X = xn + (xf - xn) * (1 - (1 - t) ** 1.8)
            yt = tn + (tf - tn) * (X - xn) / (xf - xn); yb = H + (HZ + 30 - H) * (X - xn) / (xf - xn)
            for fy in (.15, .35, .55):
                y0 = yt + (yb - yt) * fy; c.drawPath(rect(X - 14 * (1 - t) - 6, y0, X + 14 * (1 - t) + 6, y0 + (yb - yt) * .1, 3), fillp(C(wcol)))
    side(-1, "#6a4a6a", "#ffcf8a"); side(1, "#7a4a5a", "#ffcf8a")
    cf = rect(VX - 110, HZ - 300, VX + 110, HZ + 30); box(c, cf, "#3a5a4a", INKB, 6)                         # the cafe at the end, its window lit
    box(c, rect(VX - 90, HZ - 160, VX + 90, HZ + 20, 3), "#ffd88a", INKB, 4); glow(c, VX, HZ - 70, 220, "#ffd88a", 170)
    sg = rect(VX - 100, HZ - 290, VX + 100, HZ - 200, 10); c.drawPath(sg, fillp(C("#2a1a2a"))); c.drawPath(sg, strokep(C("#ffe08a"), 5))
    gags.letter(c, "OPEN MIC", VX, HZ - 228, 40, fill="#ffe8a0", edge="#d86a3a", ew=4, fn=gags.F_BLACK, drop=False); glow(c, VX, HZ - 245, 180, "#ffd070", 150)
    road = poly([(VX - 70, HZ + 30), (VX + 70, HZ + 30), (W + 400, H), (-400, H)]); c.drawPath(road, fillp(C("#a8786a")))
    for k in range(10):
        t0 = (k / 10) ** 2; y0 = HZ + 30 + (H - HZ - 30) * t0; hand_line(c, VX - 70 - (470 + 70) * t0, y0, VX + 70 + (470 + 70) * t0, y0, C("#8a5a5a"), 3)
    for k in range(-5, 6): hand_line(c, VX + k * 12, HZ + 30, VX + k * 220, H, C("#8a5a5a"), 3)
    for k in range(5): c.drawPath(poly([(VX + 300 - k * 120, HZ + 60), (VX + 330 - k * 120, HZ + 60), (-400 + k * 400, H), (-300 + k * 400, H)]), fillp(C("#3a3a7a", 70), 6))   # long blue shadows
    beam(c, [(VX - 60, HZ - 100), (VX + 60, HZ - 100), (W + 200, H), (-200, H)], "#ffd8a0", 34, 40)
    vignette(c, 70, "#1a0e20")
def cafe_stage(c):
    """38: the cafe's stage corner from the audience: brick wall, a sunset window behind the stage, the OPEN MIC chalkboard, a low wooden platform,
    a mic stand, a string of bulbs; a side table with a lamp at the left"""
    D.LIGHT[0] = (-0.6, -0.8)
    c.drawRect(skia.Rect.MakeWH(W, H), fillp(C("#6a3a2c")))
    for row in range(44):
        y0 = row * 44; off = 60 if row % 2 else 0
        for k in range(-1, 10): x0 = k * 120 + off; c.drawPath(rect(x0 + 4, y0 + 4, x0 + 116, y0 + 40, 4), fillp(C(("#8a4a36", "#7e4432", "#925040")[(k + row) % 3])))
    win = rect(480, 120, 1000, 760, 10); c.drawPath(win, strokep(C("#2a1a14"), 40)); c.save(); c.clipPath(win, doAntiAlias=True)
    vgrad(c, (480, 120, 1000, 760), "#6a4a8a", "#ff9a5a"); c.drawCircle(820, 640, 90, fillp(C("#ffe0a0"))); glow(c, 820, 640, 300, "#ffc070", 200)
    for k in range(6): c.drawRect(skia.Rect.MakeLTRB(480 + k * 90, 600 - (k % 3) * 60, 560 + k * 90, 760), fillp(C("#3a2a4a")))
    c.restore(); c.drawLine(740, 120, 740, 760, strokep(C("#2a1a14"), 18)); c.drawPath(win, strokep(INKB, 6))
    cb = rect(70, 260, 400, 720, 8); box(c, cb, "#2a3430", INKB, 8); c.drawPath(rect(70, 260, 400, 720, 8), strokep(C("#a8784a"), 16))
    gags.letter(c, "OPEN", 235, 380, 70, fill="#f2ece2", edge="#2a3430", ew=0, fn=gags.F_BLACK, drop=False); gags.letter(c, "MIC", 235, 470, 76, fill="#ffcf5a", edge="#2a3430", ew=0, fn=gags.F_BLACK, drop=False)
    gags.letter(c, "THURSDAY", 235, 560, 40, fill="#f2ece2", edge="#2a3430", ew=0, fn=gags.F_BLACK, drop=False)
    for k in range(3): c.drawPath(smooth([(130 + k * 90, 620), (160 + k * 90, 600), (190 + k * 90, 640)], False), strokep(C("#ff8aaa"), 5))
    c.drawPath(smooth([(-20, 90), (300, 150), (600, 100), (900, 160), (1100, 110)], False), strokep(INKB, 4))
    for k in range(10):
        bx = -10 + k * 120; by = 100 + 30 * math.sin(k * 1.3) + 10; c.drawCircle(bx, by + 18, 14, fillp(C("#ffe8a0"))); glow(c, bx, by + 18, 60, "#ffd070", 130)
    st = poly([(300, 1180), (W + 40, 1120), (W + 40, 1260), (260, 1320)]); box(c, st, "#8a5a3a", INKB, 8)                  # the low stage
    c.drawPath(poly([(260, 1320), (W + 40, 1260), (W + 40, 1300), (260, 1360)]), fillp(C("#5a3a24")))
    c.drawRect(skia.Rect.MakeLTRB(0, 1340, W, H), fillp(C("#3a2218")))
    for k in range(8): hand_line(c, -10, 1380 + k ** 1.6 * 28, W + 10, 1380 + k ** 1.6 * 28, C("#2a160e"), 5)
    vignette(c, 80, "#140a10")

def flat_board(c, x0, x1, y, depth=70, col="#c8a878", edge="#9a7a54"):
    """a cardboard stand-up lying flat on the floor, seen from a little above: the light plain back on top (corrugation, THIS SIDE UP arrow
    pointing away), the cut edge as a darker strip in front, an ink outline and a soft contact shadow"""
    top = poly([(x0, y), (x1, y), (x1 - 30, y - depth), (x0 + 40, y - depth)])
    c.drawPath(oval((x0 + x1) / 2, y + 14, (x1 - x0) * .56, 22), fillp(C("#1a1020", 110), 10))
    ed = poly([(x0, y), (x1, y), (x1, y + 16), (x0, y + 16)]); c.drawPath(ed, strokep(INKB, 8)); c.drawPath(ed, fillp(C(edge)))
    c.drawPath(top, strokep(INKB, 8)); c.drawPath(top, fillp(C(col)))
    c.save(); c.clipPath(top, doAntiAlias=True)
    for k in range(int((x1 - x0) / 22) + 4): c.drawLine(x0 + k * 22, y, x0 + 20 + k * 22, y - depth, strokep(C("#a88a60", 140), 3))
    c.restore(); c.drawPath(top, strokep(C("#ecd8b0"), 3))
    ax, ay = (x0 + x1) / 2, y - depth / 2
    c.drawPath(poly([(ax + 60, ay), (ax + 20, ay - 18), (ax + 20, ay - 7), (ax - 40, ay - 7), (ax - 40, ay + 7), (ax + 20, ay + 7), (ax + 20, ay + 18)]), fillp(C("#3a2a22")))
