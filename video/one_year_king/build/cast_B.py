"""cast_B.py - Artist B's additions on top of A's approved cast (cast_king.py, imported read-only, never edited).

Everything here is REGISTERED at import under "b_" names (poses, expressions, builds, cast variants), so A's own entries are
untouched: the same rule two_frogs B used for its frog poses. Plus the props and hats B's shots need (the big crown as a loose
prop, the velvet cushion, the bundle, the rolled plan, the party hat, the adviser's tall hat, the pie, the food pile, plates...),
all in the house cel finish through K.cel (one crescent shadow, a sharp gloss, its own warm ink)."""
import math
import numpy as np
import skia
import cast_king as K

C, cel, oval, rrect, smooth, poly, taper, union, minus, inter = K.C, K.cel, K.oval, K.rrect, K.smooth, K.poly, K.taper, K.union, K.minus, K.inter
INK = "#2a1d1f"

# ------------------------------------------------------------------------------------------------ builds, expressions
K.BUILDS.setdefault("b_stretch", dict(K.BUILDS["skinny"], neck=96))            # K2's neck stretched up by the long gulp

EX = {
    "b_bliss":    dict(eyes="closed", brows="up", mouth="o", blush=True, blush_k=1.6, mood=1),
    "b_snore":    dict(eyes="closed", brows="drunk", mouth="o", blush=True, blush_k=1.4, mood=0),
    "b_asleep":   dict(eyes="closed", brows="flat", mouth="o", mood=0),
    "b_dance":    dict(eyes="lidded", brows="smug", mouth="grin", blush=True, mood=1),
    "b_beg":      dict(eyes="wet", brows="sad", mouth="wail_small", tears=True, mood=-1),
    "b_patient":  dict(eyes="kind", brows="sad", mouth="soft", mood=.4),
    "b_nod":      dict(eyes="kind", brows="flat", mouth="smile", mood=.8),
    "b_hidden":   dict(eyes="dot", brows="up", mouth="o", mood=0),
    "b_small_smile": dict(eyes="kind", brows="flat", mouth="smile", mood=.8),
    "b_watch":    dict(eyes="dot", brows="think", mouth="flat", mood=0, look=(-.8, -.2)),
    "b_watch_r":  dict(eyes="dot", brows="think", mouth="soft", mood=.2, look=(-.9, .1)),
    "b_polite":   dict(eyes="kind", brows="flat", mouth="smile", mood=.8),
    "b_proud":    dict(eyes="happy", brows="up", mouth="open_smile", mood=1),
    "b_baffled":  dict(eyes="side", brows="worried", mouth="wavy", mood=-.3),
    "b_firm":     dict(eyes="dot", brows="determined", mouth="smile", mood=.6),
    "b_weary":    dict(eyes="down", brows="sad", mouth="soft", mood=.2),
    "b_expect":   dict(eyes="dot", brows="sad", mouth="flat", mood=-.3),
    "b_sorry":    dict(eyes="dot", brows="sad", mouth="flat", mood=-.3),
    "b_sorry_pull": dict(eyes="down", brows="sad", mouth="firm", mood=-.2),
    "b_confused": dict(eyes="wide", brows="raise1", mouth="o", mood=0),
    "b_easy":     dict(eyes="kind", brows="flat", mouth="warm", mood=1),
    "b_puzzled":  dict(eyes="dot", brows="raise1", mouth="flat", mood=0),
    "b_ask":      dict(eyes="wide", brows="up", mouth="o", mood=0),
    "b_look_down": dict(eyes="down", brows="up", mouth="soft", mood=.4),
    "b_touched":  dict(eyes="wet", brows="up", mouth="soft", mood=.6),
    "b_squint":   dict(eyes="squint1", brows="squint", mouth="flat", mood=0),
    "b_tilt":     dict(eyes="dot", brows="raise1", mouth="flat", mood=0),
    "b_watch_c":  dict(eyes="dot", brows="flat", mouth="flat", mood=0),
    "b_brow1":    dict(eyes="heavy", brows="raise1", mouth="flat", mood=0),
    "b_sob":      dict(eyes="squeeze", brows="sad", mouth="wail", tears=True, mood=-1),
    "b_cheer_up": dict(eyes="happy", brows="up", mouth="open_smile", mood=1),
}
for k_, v_ in EX.items():
    K.EXPRESSIONS.setdefault(k_, v_)

# ------------------------------------------------------------------------------------------------ props (fn(c, X, hand))
def p_grape(dx=0, dy=-30):
    def fn(c, X, h):
        x, y = h[0] + dx, h[1] + dy
        cel(c, X, oval(x, y, 21, 23), "#8a4aaa", "#4a1e6a", amt=8, gloss=1.0)
        taper(c, [(x, y - 22), (x + 6, y - 38)], X.li * 1.3, C("#5a7a3a"))
    return dict(fn=fn, after_hand=fn)


def p_plan(ang=-24):
    """a rolled plan (paper) under the arm, tied with a slate-blue string"""
    def fn(c, X, h):
        c.save(); c.translate(h[0], h[1]); c.rotate(ang)
        body = rrect(-150, -26, 120, 22, 22)
        cel(c, X, body, "#f2e6c8", "#c8b48a", amt=10, gloss=.5,
            deco=lambda cc: [taper(cc, [(-150 + 40 * i, -20), (-150 + 40 * i, 18)], X.li * .6, C("#c8b48a")) for i in range(1, 6)])
        cel(c, X, oval(120, -2, 12, 24), "#e6d6b0", "#b8a070", amt=4,
            deco=lambda cc: [cc.drawPath(oval(120, -2, 6, 12), K.stroke(C("#b8a070"), X.li * .6))])
        cel(c, X, rrect(-40, -30, -26, 26, 3), "#5d7087", amt=3)
        c.restore()
    return dict(fn=fn, under=True)


def p_bundle():
    """a stick over the shoulder with a small cloth bundle hanging behind (drawn under the arm)"""
    def fn(c, X, h):
        a, b = (h[0] - 30, h[1] + 40), (h[0] + 160, h[1] - 150)
        cel(c, X, K.tube([a, b], 16, skia.Paint.kRound_Cap), "#a8784a", "#6a4430", amt=5)
        bx, by = b[0] + 6, b[1] + 70
        sack = smooth([(b[0] - 20, b[1] + 6), (b[0] + 24, b[1] + 4), (bx + 62, by + 10), (bx + 30, by + 74), (bx - 40, by + 70),
                       (bx - 56, by + 14)], k=.16)
        cel(c, X, sack, "#d8b878", "#9a7a48", amt=22, gloss=.4,
            deco=lambda cc: [cc.drawCircle(bx + dx, by + dy, 6, K.fill("#c8503a")) for dx, dy in ((-20, 20), (10, 40), (30, 10), (-6, 56))])
        cel(c, X, oval(b[0] + 2, b[1] + 8, 16, 10), "#c8a060", amt=4)
    return dict(fn=fn, under=True)


def p_cushion(cx=74, cy=-40, crown=True):
    """a crimson velvet cushion carried at the chest (under both hands) with the big party crown on it"""
    def fn(c, X, h):
        x, y = h[0] + cx, h[1] + cy
        cush = smooth([(x - 150, y + 10), (x - 120, y - 34), (x, y - 44), (x + 120, y - 34), (x + 150, y + 10), (x + 120, y + 48), (x, y + 56),
                       (x - 120, y + 48)], k=.16)
        cel(c, X, cush, "#a81c40", "#5e0e2a", amt=22, gloss=.8,
            deco=lambda cc: [taper(cc, [(x - 100, y + 4), (x + 100, y + 4)], X.li * .7, C("#7a1430"))])
        for sx in (-1, 1):
            cel(c, X, oval(x + sx * 150, y + 12, 12, 16), "#f3c13c", "#b8661c", amt=4)
        if crown:
            c.save(); c.translate(x, y - 38); c.scale(.7, .7)
            K.draw_crown(c, X, 10, "party", 0)
            c.restore()
    return dict(fn=fn, under=True)


def p_hanky_wave():
    """a white hanky held up by one corner, hanging and fluttering"""
    def fn(c, X, h):
        p = smooth([(h[0] - 6, h[1] - 20), (h[0] + 30, h[1] - 32), (h[0] + 62, h[1] + 10), (h[0] + 50, h[1] + 80), (h[0] + 14, h[1] + 96),
                    (h[0] - 6, h[1] + 40)], k=.16)
        cel(c, X, p, "#fbf9fc", "#c8c0d8", amt=12,
            deco=lambda cc: taper(cc, [(h[0] + 14, h[1] - 6), (h[0] + 30, h[1] + 70)], X.li * .8, C("#b0a8c8")))
    return dict(fn=fn, before_hand=True)


def p_hanky_big():
    """critic B-2: a big, pure-white handkerchief held by one corner, hanging square, thick ink edge: the brightest shape in a crowd"""
    def fn(c, X, h):
        x, y = h[0], h[1]
        p = smooth([(x - 10, y - 14), (x + 60, y - 30), (x + 130, y - 8), (x + 150, y + 90), (x + 128, y + 170), (x + 60, y + 182),
                    (x + 4, y + 150), (x - 12, y + 60)], k=.12)
        cel(c, X, p, "#ffffff", "#d8d4e4", amt=16, lw=X.li * 1.25,
            deco=lambda cc: [taper(cc, [(x + 40, y + 10), (x + 54, y + 150)], X.li * .7, C("#c0b8d4")),
                             taper(cc, [(x + 96, y + 4), (x + 104, y + 140)], X.li * .6, C("#c0b8d4"))])
    return dict(fn=fn, before_hand=True)


def p_rope(to=(-400, 120)):
    def fn(c, X, h):
        pts = [(h[0], h[1]), ((h[0] + to[0]) / 2, (h[1] + to[1]) / 2 + 60), to]
        c.drawPath(smooth(pts, False), K.stroke(K.INKC, 30)); c.drawPath(smooth(pts, False), K.stroke(C("#d8b880"), 18))
        for i in range(1, 9):
            t = i / 9.0
            x = (1 - t) ** 2 * pts[0][0] + 2 * t * (1 - t) * pts[1][0] + t * t * pts[2][0]
            y = (1 - t) ** 2 * pts[0][1] + 2 * t * (1 - t) * pts[1][1] + t * t * pts[2][1]
            taper(c, [(x - 6, y - 7), (x + 6, y + 7)], X.li * .6, C("#9a7a48"))
    return dict(fn=fn, under=True)


def p_fork():
    def fn(c, X, h):
        c.save(); c.translate(h[0], h[1]); c.rotate(-30)
        cel(c, X, rrect(-7, -10, 7, 120, 6), "#c8ccd8", "#7a8090", amt=4)
        head = union(rrect(-22, -70, 22, -40, 6), *[rrect(-22 + i * 15, -120, -14 + i * 15, -50, 3) for i in range(4)])
        cel(c, X, head, "#d8dce6", "#7a8090", amt=5, gloss=.6)
        c.restore()
    return dict(fn=fn, before_hand=True)


K.PROPS.setdefault("b_fork", p_fork)
K.PROPS.setdefault("b_grape", p_grape); K.PROPS.setdefault("b_plan", p_plan); K.PROPS.setdefault("b_bundle", p_bundle)
K.PROPS.setdefault("b_hanky_big", p_hanky_big); K.PROPS.setdefault("b_cushion", p_cushion); K.PROPS.setdefault("b_hanky_wave", p_hanky_wave); K.PROPS.setdefault("b_rope", p_rope)

# ------------------------------------------------------------------------------------------------ poses
POSES = {
    # K2 the skinny one (17)
    "b_gob_raise": dict(arms=[(1, (150, 70), 1, "front", "goblet", dict(tilt=-8)), (-1, (-70, 330), 1, "front", None, {})]),
    "b_gulp":      dict(arms=[(1, (128, -6), 1, "front", "goblet", dict(tilt=-112, wine=False)), (-1, (-70, 330), 1, "front", None, {})]),
    # K4 (19, 23)
    "b_dance_a":   dict(arms=[(1, (210, -150), 1, "back", "goblet", dict(tilt=-12, spill=True)), (-1, (-230, 140), -1, "back", None, {})]),
    "b_dance_b":   dict(arms=[(1, (190, -190), 1, "back", "goblet", dict(tilt=8, spill=True)), (-1, (-250, 60), -1, "back", None, {})]),
    "b_beg_gob":   dict(arms=[(-1, (60, 250), 1, "front", None, {}), (1, (120, 240), -1, "front", "goblet", dict(tilt=6, wine=False))]),
    # the boatman (23, 35, 42, 43)
    "b_hanky_out": dict(arms=[(-1, (-235, 250), -1, "front", "hanky_folded", {}), (1, (70, 370), -1, "front", None, {})]),
    "b_hanky_near": dict(arms=[(-1, (-265, 200), -1, "front", "hanky_folded", {}), (1, (70, 370), -1, "front", None, {})]),
    "b_tie":       dict(arms=[(-1, (-190, 300), 1, "front", "b_rope", dict(to=(-560, 150))), (1, (-90, 330), -1, "front", None, {})]),
    "b_tie2":      dict(arms=[(-1, (-170, 320), 1, "front", "b_rope", dict(to=(-540, 130))), (1, (-110, 300), -1, "front", None, {})]),
    "b_offer_r":   dict(arms=[(1, (240, 250), -1, "front", "hanky_folded", {}), (-1, (-60, 360), 1, "front", None, {})]),
    "b_low_hands": dict(arms=[(1, (120, 360), -1, "front", None, {}), (-1, (-60, 360), 1, "front", None, {})]),
    "b_hold_hanky": dict(arms=[(1, (110, 290), -1, "front", "hanky_folded", {}), (-1, (-60, 380), 1, "front", None, {})]),
    "b_hold_down": dict(arms=[(1, (90, 330), -1, "front", None, {}), (-1, (-60, 380), 1, "front", None, {})]),
    "b_row":       dict(arms=[(1, (150, 250), -1, "front", None, {}), (-1, (-150, 250), 1, "front", None, {})]),
    # the young king
    "b_cushion":   dict(arms=[(-1, (-80, 330), 1, "front", "b_cushion", dict(cx=80, cy=-46)), (1, (80, 330), -1, "front", None, {})]),
    "b_cushion_hi": dict(arms=[(-1, (-90, 300), 1, "front", "b_cushion", dict(cx=90, cy=-40)), (1, (90, 300), -1, "front", None, {})]),
    "b_hands_low": dict(arms=[(-1, (-40, 330), 1, "front", None, {}), (1, (40, 334), -1, "front", None, {})]),
    "b_goblet_hold": dict(arms=[(1, (170, 290), -1, "front", "goblet", dict(tilt=4)), (-1, (-70, 330), 1, "front", None, {})]),
    "b_goblet_rest": dict(arms=[(1, (250, 390), -1, "front", None, {}), (-1, (-70, 330), 1, "front", None, {})]),
    "b_grape_reach": dict(arms=[(-1, (-220, 120), -1, "back", "b_grape", {}), (1, (80, 380), -1, "front", None, {})]),
    "b_grape_up":  dict(arms=[(-1, (-185, 50), -1, "front", "b_grape", {}), (1, (80, 380), -1, "front", None, {})]),
    "b_plan":      dict(arms=[(1, (110, 300), -1, "front", "b_plan", dict(ang=-20)), (-1, (-240, 170), -1, "back", None, {})]),
    "b_plan_nod":  dict(arms=[(1, (110, 300), -1, "front", "b_plan", dict(ang=-20)), (-1, (-200, 250), -1, "front", None, {})]),
    "b_walk_a":    dict(arms=[(1, (70, 60), -1, "back", "b_bundle", {}), (-1, (-170, 380), 1, "front", None, {})]),
    "b_walk_b":    dict(arms=[(1, (70, 50), -1, "back", "b_bundle", {}), (-1, (-110, 400), 1, "front", None, {})]),
    "b_wave_up":   dict(arms=[(1, (230, -120), 1, "back", None, {}), (-1, (-130, 400), 1, "front", None, {})]),
    # crowds, guards, workers
    "b_hanky_ready":   dict(arms=[(1, (150, 40), 1, "front", "b_hanky_big", {}), (-1, (-110, 380), 1, "front", None, {})]),
    "b_hanky_ready_l": dict(arms=[(-1, (-150, 40), -1, "front", "b_hanky_big", {}), (1, (110, 380), -1, "front", None, {})]),
    "b_hanky_low":     dict(arms=[(1, (120, 300), -1, "front", "b_hanky_big", {}), (-1, (-110, 380), 1, "front", None, {})]),
    "b_hanky_up":  dict(arms=[(1, (200, -120), 1, "back", "b_hanky_wave", {}), (-1, (-120, 400), 1, "front", None, {})]),
    "b_hanky_up_l": dict(arms=[(-1, (-200, -120), -1, "back", "b_hanky_wave", {}), (1, (120, 400), -1, "front", None, {})]),
    "b_hanky_dn":  dict(arms=[(1, (130, 340), -1, "front", "hanky", {}), (-1, (-120, 400), 1, "front", None, {})]),
    "b_sob":       dict(arms=[(1, (50, 150), -1, "front", "hanky", {}), (-1, (-40, 300), 1, "front", None, {})]),
    "b_stretch":   dict(arms=[(-1, (-150, -200), -1, "back", None, {}), (1, (150, -210), 1, "back", None, {})]),
    "b_roll":      dict(arms=[(-1, (-60, 160), 1, "front", None, {}), (1, (70, 150), -1, "front", None, {})]),
    "b_pull":      dict(arms=[(-1, (-240, 230), -1, "back", None, {}), (1, (-150, 240), -1, "front", None, {})]),
    "b_reach_l":   dict(arms=[(-1, (-260, 150), -1, "back", None, {}), (1, (-140, 260), -1, "front", None, {})]),
    "b_drop":      dict(arms=[(-1, (-120, 420), 1, "front", None, {}), (1, (120, 420), -1, "front", None, {})]),
    "b_present":   dict(arms=[(-1, (-110, -150), -1, "back", None, {}), (1, (110, -160), 1, "back", None, {})]),
    "b_hammer_nod": dict(arms=[(1, (150, 112), -1, "back", "hammer", {}), (-1, (-170, 340), 1, "front", None, {})]),
    "b_hoe_tip":   dict(arms=[(1, (176, 190), -1, "front", "hoe", {}), (-1, (-40, -130), 1, "front", None, {})]),
    "b_rail":      dict(arms=[(-1, (-170, 420), 1, "front", None, {}), (1, (170, 420), -1, "front", None, {})]),
    "b_lean":      dict(arms=[(-1, (-150, 440), 1, "front", None, {}), (1, (190, 430), -1, "front", None, {})]),
    "b_fork":      dict(arms=[(1, (250, 170), -1, "front", "b_fork", {}), (-1, (-200, 300), 1, "front", None, {})]),
    "b_cup_chest": dict(arms=[(1, (60, 240), -1, "front", "goblet", dict(tilt=70, wine=False)), (-1, (-120, 380), 1, "front", None, {})]),
}
for k_, v_ in POSES.items():
    K.POSES.setdefault(k_, v_)

# ------------------------------------------------------------------------------------------------ cast variants
K.CAST.setdefault("b_k2_stretch", dict(K.CAST["king_skinny"], build="b_stretch"))
K.CAST.setdefault("b_yk_work", dict(K.CAST["young_king"], rolled=True, sleeve="#5d7087"))
K.CAST.setdefault("b_adviser", dict(outfit="crowd", build="slim", cloth="#2f8a86", sleeve="#2f8a86", hair="short", hair_col="#2a2228",
                                     beard="droop", beard_col="#2a2228", brow_col="#2a2228", pose="b_rail", expression="b_squint",
                                     label="THE ADVISER"))
K.CAST.setdefault("b_courtier1", dict(outfit="crowd", build="mid", cloth="#b8487a", sleeve="#b8487a", hair="swept", hair_col="#6a3a26",
                                       pose="idle", expression="neutral", seed=11, label="COURTIER"))
K.CAST.setdefault("b_courtier2", dict(outfit="crowd", build="fat", cloth="#d89a2e", sleeve="#d89a2e", hair="tufts", hair_col="#3a2a26",
                                       ruddy=True, pose="idle", expression="neutral", seed=12, label="COURTIER"))
K.CAST.setdefault("b_oldwoman", dict(outfit="crowd", build="old", cloth="#4f8a7a", sleeve="#4f8a7a", hat="scarf", hat_col="#d8c8e8",
                                      shawl="#9a7ab8", wrinkles=True, pose="b_sob", expression="b_sob", label="OLD WOMAN"))
K.CAST.setdefault("b_servant2", dict(K.CAST["servant"], hair="tufts", hair_col="#8a5a3a", build="mid", seed=21))
K.CAST.setdefault("b_servant3", dict(K.CAST["servant"], hair="bun", hair_col="#2a2228", build="small", seed=22))


# ------------------------------------------------------------------------------------------------ drawn extras (screen space)
def crown_at(c, x, y, s, yaw=0, rot=0.0, dy=0.0, k=1.0, kind="party"):
    """the party crown as a loose prop on a head at (x, y) (head centre, cast scale s): rot degrees, dy local units down, k size"""
    X = K.Ctx(s * k)
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(rot); c.translate(0, dy); c.scale(k, k)
    K.draw_crown(c, X, yaw, kind, 0)
    c.restore()


def tall_hat(c, x, y, s, yaw=0, rot=0.0, col="#1f5a5a"):
    """the adviser's tall cylindrical hat with a gold band"""
    X = K.Ctx(s)
    dx = math.sin(math.radians(yaw)) * 12
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(rot)
    body = smooth([(-74 + dx, -60), (-70 + dx, -250), (70 + dx, -250), (74 + dx, -60)], k=.04)
    cel(c, X, oval(dx, -62, 104, 24), col, amt=8)
    cel(c, X, body, col, amt=26, gloss=.6)
    cel(c, X, oval(dx, -250, 70, 16), K.mix(col, "#ffffff", .15), amt=5)
    cel(c, X, inter(body, rrect(-90 + dx, -112, 90 + dx, -86, 0)), "#e2b03a", "#9a6a1e", amt=6)
    c.restore()


def party_hat(c, x, y, s, rot=-30.0, col="#e85a8a"):
    X = K.Ctx(s)
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(rot)
    cone = poly([(-70, -40), (70, -40), (10, -230)])
    cel(c, X, cone, col, amt=20, gloss=.6, deco=lambda cc: [cc.drawCircle(-30 + i * 22, -70 - i * 38, 10, K.fill("#f3c13c")) for i in range(4)])
    cel(c, X, oval(10, -236, 18, 18), "#f6efe0", amt=5)
    c.restore()


def goblet_at(c, x, y, s, tilt=0, wine=True, spill=False):
    X = K.Ctx(s)
    c.save(); c.translate(x, y); c.scale(s, s)
    K.p_goblet(tilt, wine, spill)["fn"](c, X, (0, 0))
    c.restore()


def plate_dish(c, x, y, rx, ry, X, col="#eef2f6"):
    cel(c, X, oval(x, y, rx, ry), col, "#9aa4bc", amt=ry * .35, gloss=.6)
    c.drawPath(oval(x, y, rx * .72, ry * .7), K.stroke(C("#b8c0d0"), X.li * 1.2))


def roast(c, x, y, w, X):
    body = smooth([(x - w, y), (x - w * .9, y - w * .62), (x - w * .1, y - w * .86), (x + w * .8, y - w * .6), (x + w, y)], k=.18)
    cel(c, X, body, "#c8742c", "#7e3a1a", amt=w * .3, gloss=1.1,
        deco=lambda cc: [taper(cc, [(x - w * .5 + i * w * .35, y - w * .7), (x - w * .45 + i * w * .35, y - w * .15)], X.li, C("#9a4a1e")) for i in range(4)])
    for sx in (-1, 1):
        cel(c, X, union(rrect(x + sx * w * .95 - 10, y - w * .5, x + sx * w * .95 + 10, y - w * .1, 7), oval(x + sx * w * 1.0, y - w * .55, 16, 16)),
            "#f6efe0", "#cfc3b8", amt=6)


def grapes(c, x, y, r, X, n=10):
    for j in range(n):
        row = 0 if j < 4 else (1 if j < 7 else (2 if j < 9 else 3))
        idx = j - [0, 4, 7, 9][row]
        gx = x + (idx - ([4, 3, 2, 1][row] - 1) / 2) * r * 1.7; gy = y + row * r * 1.45
        cel(c, X, oval(gx, gy, r, r), "#8a4aaa", "#4a1e6a", amt=r * .4, gloss=.9)
    cel(c, X, oval(x + r * .4, y - r * 1.2, r * .9, r * .45, -20), "#6aa84a", "#2e6a3a", amt=4)


def pie(c, x, y, rx, ry, X, cut=False):
    cel(c, X, oval(x, y + ry * .25, rx * 1.12, ry * 1.12), "#eef2f6", "#9aa4bc", amt=ry * .2)
    rim = oval(x, y, rx, ry)
    cel(c, X, rim, "#e0a25a", "#9a5a2a", amt=ry * .18, gloss=.5)
    inner = oval(x, y, rx * .8, ry * .78)
    cel(c, X, inner, "#b8344a", "#7a1a30", amt=ry * .2, gloss=.7)
    for i in range(7):                                     # lattice strips
        t = (i - 3) / 3.6
        c.save(); c.clipPath(inner, doAntiAlias=True)
        a = skia.Path(); a.addRect(skia.Rect.MakeXYWH(x + t * rx * .8 - rx * .05, y - ry, rx * .1, ry * 2))
        cel(c, X, a, "#e8b46a", "#a86a32", amt=4)
        c.restore()
    for i in range(16):                                    # crimped rim
        a = 2 * math.pi * i / 16
        c.drawCircle(x + math.cos(a) * rx * .9, y + math.sin(a) * ry * .9, max(3, rx * .05), K.fill("#c88848"))


def candle(c, x, y, h, X, lit=True):
    cel(c, X, rrect(x - h * .09, y - h, x + h * .09, y, 4), "#f6efe0", "#c8bcc0", amt=h * .04)
    if lit:
        f_ = smooth([(x, y - h * 1.42), (x + h * .1, y - h * 1.15), (x, y - h * 1.02), (x - h * .1, y - h * 1.15)], k=.2)
        c.drawPath(f_, K.fill("#ffd25a")); c.drawPath(f_, K.stroke(K.INKC, X.li * .8))
        c.drawPath(oval(x, y - h * 1.15, h * .035, h * .07), K.fill("#fff6d8"))
    cel(c, X, oval(x, y, h * .22, h * .07), "#f3c13c", "#b8661c", amt=3)


# ================================================================================================ the slate armbands (lead decision 4)
# the young king's workers wear a slate-blue band, ink-outlined, on each upper arm. A runtime wrapper around cast_king.draw_arm
# that acts ONLY on CAST entries carrying armband=True (the "b_*_ab" copies below); A's file and everyone else's figures are untouched.
ARMBAND = "#5d7087"
_orig_draw_arm = K.draw_arm


def _draw_arm_band(c, X, spec, sh, hand, bend, sleeve, w=50, bell=False, cuff=None, hold=None):
    el = _orig_draw_arm(c, X, spec, sh, hand, bend, sleeve, w=w, bell=bell, cuff=cuff, hold=hold)
    if spec.get("armband") and el is not None:
        dx, dy = el[0] - sh[0], el[1] - sh[1]; d = math.hypot(dx, dy) or 1; ux, uy = dx / d, dy / d
        m = (sh[0] + dx * .5, sh[1] + dy * .5)
        a = (m[0] - ux * 13, m[1] - uy * 13); b = (m[0] + ux * 13, m[1] + uy * 13)
        band = K.inter(K.tube([sh, el], w * 1.08), K.tube([a, b], w * 1.3, skia.Paint.kButt_Cap))
        K.cel(c, X, band, ARMBAND, amt=6)
    return el


if getattr(K.draw_arm, "__name__", "") != "_draw_arm_band":
    K.draw_arm = _draw_arm_band
for _n in ("worker", "builder", "farmer", "mason", "crowd_e"):
    if _n in K.CAST:
        K.CAST.setdefault("b_%s_ab" % _n, dict(K.CAST[_n], armband=True))


# critic B-2 (shot 40): the guards hold big white hankies ready for his breakdown; hands_drop lowers them to their sides
POSES_B_HK = {
    "b_reach_hk": dict(arms=[(-1, (-270, 40), -1, "back", "b_hanky_big", {}), (1, (200, 230), 1, "back", None, {})]),
    "b_drop_hk":  dict(arms=[(-1, (-130, 400), 1, "front", "b_hanky_big", {}), (1, (120, 420), -1, "front", None, {})]),
}
for _k, _v in POSES_B_HK.items():
    K.POSES.setdefault(_k, _v)
