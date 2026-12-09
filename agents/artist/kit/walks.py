"""Walks: real stepping drawings for any of the cast, in back, front, 3/4 and side views (2026-12-05).

A full cycle is 8 drawings (two steps of four: CONTACT, DOWN, PASSING, UP), swapped on threes (24 frames a cycle at 60 fps,
a step every 12 frames). Each drawing has its own legs, a vertical bob (DOWN lowest, UP highest), a shoulder/head sway and a
small lean; the planted foot gets a hard contact shadow, the lifted one a soft shadow under it.

    walk_phase(lf, on=3, offset=0)                -> the drawing index 0..7 for a local frame
    walk_draw(c, who, x, y_feet, s, i, view, face, pose="stand", expr="neutral", light=-1, surface="dirt", **actor_kw)
                                                  -> draws drawing i standing at (x, y_feet) (feet on the ground line), with its shadows
    walk_fn(who, x, y_feet, s, i, view, face, ...) -> the same as a draw function (for kept layers: key it by i)
    walk_args(who, i, view)                       -> the actor() arguments of drawing i (who, legs, drop, lean, stance) for a caller's own sprite
    WALK_BOB[i], WALK_SWAY[i]                     -> the bob (px at s=1) and sway (degrees) of drawing i, if the caller places a sprite itself
    hair_trail(i)                                 -> how far (degrees) a hair tail / headband tails trail behind on drawing i

Legs are the kit's leg dicts (fractions of the leg: K knee, A ankle; y 1.0 = the ground), given as (front, back) for side and 3/4 views.
In back and front views the stride runs into the picture, so the legs alternate a lift (the sole shows) with a small sideways swing.
"""
import math
import mithridates as M
import musashi_fights_a as MF
import grounding as G

# CONTACT, DOWN, PASSING, UP for the step on the front leg; the next four mirror it on the other leg
_SIDE = [
    (dict(K=(.30, .50), A=(.46, .98)), dict(K=(-.18, .52), A=(-.40, .94))),     # contact: heel down in front, back toe pushing
    (dict(K=(.22, .56), A=(.28, 1.0)), dict(K=(-.10, .50), A=(-.34, .86))),     # down: weight on the front foot, the back foot peels up
    (dict(K=(.06, .50), A=(.02, 1.0)), dict(K=(.14, .44), A=(-.02, .84))),      # passing: the back leg swings through, foot lifted
    (dict(K=(-.06, .50), A=(-.16, .99)), dict(K=(.30, .44), A=(.30, .88))),     # up: rising on the standing leg, the swing leg reaching forward
]
_BACK = [
    (dict(K=(.16, .52), A=(.20, 1.0)), dict(K=(-.16, .50), A=(-.18, .93))),     # contact: both down, one heel just lifting
    (dict(K=(.16, .54), A=(.20, 1.0)), dict(K=(-.14, .44), A=(-.14, .80))),     # down: the back foot lifts, sole showing
    (dict(K=(.14, .52), A=(.18, 1.0)), dict(K=(-.08, .38), A=(-.06, .72))),     # passing: lifted highest, swinging under the body
    (dict(K=(.12, .50), A=(.16, .99)), dict(K=(-.12, .44), A=(-.16, .86))),     # up: coming down to plant
]
WALK_BOB = [0, 6, 2, -3, 0, 6, 2, -3]                                        # body units (= px at s = 1): down is lowest, up is highest; 9 px top to bottom
WALK_SWAY = [-2.0, -2.5, -1.0, 0.5, 2.0, 2.5, 1.0, -0.5]                     # the body rolls over the standing leg
WALK_LEAN = [3, 4, 3, 2, 3, 4, 3, 2]

def walk_phase(lf, on=3, offset=0):
    return int((lf + offset) // on) % 8

def _mirror(q, back):
    if back:
        return dict(K=(-q["K"][0], q["K"][1]), A=(-q["A"][0], q["A"][1]))
    return q

def walk_legs(i, view):
    """(front, back) legs for drawing i in the view"""
    back = view in ("back", "front")
    base = (_BACK if back else _SIDE)[i % 4]
    if i < 4: return base
    a, b = base                                                               # the other step: the legs swap roles
    if back: return (_mirror(b, True), _mirror(a, True))
    return (b, a)

def hair_trail(i):
    """degrees a hair tail or headband tails trail behind (larger on the down beat, settling on the up)"""
    return (6, 9, 5, 2, 6, 9, 5, 2)[i % 8]

_LL = 160.0                                                               # a standing leg's length in body units (drop is given in leg lengths)
TROUSER = {"musashi": "#6c6a73", "musashi9": "#6c6a73"}                     # the hakama colour of the cast who walk in one (split trousers: each leg is seen)
HEM_UP = 120                                                              # a walking hakama: the robe's hem lifts this far (body units) so the two trouser legs show under it

def _walker(who, col, kimono):
    """a cast entry that is `who` in a walking hakama: the robe ends at mid-shin and each leg below it is a wide slate trouser leg"""
    key = "walk:%s:%s" % (who, col)
    if key not in M.CAST:
        base = M.CAST[who]
        def spec(view, d, **o):
            sp = dict(base(view, d, **o)); b = dict(sp["body"]); L0 = b.get("length") or 578
            b.update(length=L0 - HEM_UP, sleeve=b.get("sleeve", b.get("cloth", kimono)), cloth=col); sp["body"] = b; return sp
        M.CAST[key] = spec
    return key

def walk_args(who, i, view="back", trouser=None):
    """the actor() arguments of walk drawing i (for callers that keep their own sprites): dict(who, legs, drop, lean, stance)"""
    legs = walk_legs(i, view); tc = trouser or TROUSER.get(who)
    if tc: who = _walker(who, tc, "#3a4a6a"); legs = tuple(dict(q, cloth=True) for q in legs)
    return dict(who=who, legs=legs, drop=WALK_BOB[i % 8] / _LL, lean=WALK_LEAN[i % 8] if view in ("side", "34") else 0, stance="stand")

def walk_fn(who, x, y_feet, s, i, view="back", face=1, pose="stand", expr="neutral", light=-1.0, surface="dirt", shadows=True, rim=None, trouser=None, **kw):
    """a draw function for drawing i of the walk: feet on the ground line y_feet, the body bobbing and rolling above them.
    trouser: the hakama colour (default TROUSER[who]); a robed figure with one walks on two visible trouser legs, otherwise only the feet show under the robe"""
    a = walk_args(who, i, view, trouser)
    bob = WALK_BOB[i % 8] * s; sway = WALK_SWAY[i % 8]
    def body(c):
        c.save(); c.translate(x, y_feet); c.rotate(sway * (1 if view in ("back", "front") else .4)); c.translate(-x, -y_feet)
        M.actor(c, a["who"], x, y_feet, s, at="feet", view=view, face=face, pose=pose, expr=expr, ground=False,
                **{k: v for k, v in a.items() if k != "who"}, **kw)
        c.restore()
    fig = (lambda c: MF.rimmed(c, body, rim=rim, dx=-8, dy=-6)) if rim else body
    def d(c):
        if shadows:
            planted_x = x + (-1 if (i % 8) < 4 else 1) * 16 * s * (1 if view in ("back", "front") else 0)
            G.ground_contact(c, planted_x, y_feet, 150 * s, light, surface, "under", seed=i)
        fig(c)
        if shadows: G.ground_contact(c, x, y_feet, 150 * s, light, surface, "over", seed=i)
    return d

def walk_draw(c, who, x, y_feet, s, i, view="back", face=1, **kw):
    walk_fn(who, x, y_feet, s, i, view, face, **kw)(c)
