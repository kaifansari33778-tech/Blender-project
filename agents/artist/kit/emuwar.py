"""The Great Emu War: the cast, the emus, the props and the places.
Western Australian wheat belt (Campion district), November-December 1932; Parliament in Canberra. Nothing modern except deliberate overlays.

The story's colours: warm ochre wheat and red-brown soil under a pale hot sky; Australian Army khaki (greener and duller than the wheat, so the soldiers
never melt into the crop); the emus grey-brown with a blue-grey neck; Parliament's green leather; telegram buff. Shadows are warm-neutral, not violet.

How to use (see emuwar_demo.py for worked frames):
    P = wheat_farm(c)                       # a place draws itself, sets the light, returns anchors and sometimes P["front"]
    flock(c, [...]) / emu(c, x, y, s, view="side", pose="walk")
    actor(c, "meredith", 560, 700, .8, view="34", face=1, pose="point", expr="stern")    # mithridates.actor with this story's cast registered
    finish(c); caption(c, [...])
Big changes (prone, buried, airborne) are their own drawings: meredith_prone(), gunner_prone_back(), gunner_airborne(), minister_buried()."""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import skia
import doodle
from doodle import *
from places import *
import mithridates as M
from mithridates import actor, EXPR, S, front_only
import gags                                                             # reaction eyes and mouths (hooks draw_face; registers into M.EXPR)
import grade as GR

# ------------------------------------------------------------ colours
KHAKI, KHAKI_D, KHAKI_L = "#9a8a5c", "#6f6342", "#b9a978"               # 1932 Australian Army khaki serge: olive-brown, duller than the wheat
LEATHER, LEATHER_D, BRASS = "#7a4a2e", "#4e2e1e", "#d9b04a"
WHEAT, WHEAT_D, WHEAT_L, STUBBLE = "#e4b55a", "#b8853a", "#f3d68e", "#d7b77a"
SOIL, SOIL_D, RED_SOIL = "#c99662", "#9a6a44", "#b86a3e"
SKY_T, SKY_B = "#86bde2", "#f2e3c2"
SCRUB, SCRUB_D = "#7d8a64", "#55613f"                                   # mallee scrub: grey olive
STEEL, STEEL_D, WOOD, WOOD_D = "#4a4a50", "#2c2b31", "#8a5634", "#5c3722"
BUFF, BUFF_D, TELE_RED = "#ecd9a6", "#c4ab70", "#b0302c"
GREEN_LEATHER, GREEN_LEATHER_D, OAK, OAK_D = "#4f7a52", "#335a3a", "#b07a48", "#7c5230"
EMU = dict(body="#76695a", dark="#4b3c31", lite="#a89077", neck="#8fa7bb", neck_d="#5d7790", head="#3d342f", beak="#4d4644", beak_l="#8a817b",
           eye="#c8702c", leg="#8e8985", leg_d="#5f5a57", toe="#77726e")

def lit(): doodle.LIGHT[0] = M.doodle.LIGHT[0]
def _lit(light): doodle.LIGHT[0] = light
def hexmix(a, b, t):
    a, b = a.lstrip("#"), b.lstrip("#"); return "#" + "".join("%02x" % int(int(a[i:i + 2], 16) * (1 - t) + int(b[i:i + 2], 16) * t) for i in (0, 2, 4))

# ------------------------------------------------------------ face extra: a clipped 1930s moustache (a hook, like gags.py, so doodle.py stays untouched)
_PREV_FACE = doodle.draw_face
def _face(c, yaw, pitch, eyes, brows, mouth, sweat=False, blush=False, tear=False, stubble=False, marks=(), brow_w=1.0):
    _PREV_FACE(c, yaw, pitch, eyes, brows, mouth, sweat, blush, tear, stubble, tuple(m for m in marks if not m.startswith("tash")), brow_w)
    for m in marks:
        if not m.startswith("tash"): continue
        col = {"tash": "#5a3a2c", "tash_grey": "#9a95a4", "tash_white": "#d9d6dc"}.get(m, "#5a3a2c")
        q = lambda x, y: (R * math.sin(math.asin(max(-1, min(1, x / R))) + math.radians(yaw)) * math.cos(math.radians(y + pitch)), R * math.sin(math.radians(y + pitch)))
        for s in (-1, 1):
            if math.cos(math.asin(min(1, 34 / R)) + math.radians(yaw) * s) < .1: continue
            p = smooth([q(s * 3, 17), q(s * 18, 15), q(s * 33, 18), q(s * 36, 24), q(s * 22, 24), q(s * 4, 23)], k=.18)
            c.drawPath(p, fillp(C(col))); c.drawPath(p, strokep(INK, 3.6))
doodle.draw_face = _face

# ------------------------------------------------------------ hats (each adds parts to the head's group; the hat throws the kit's crisp shadow down the face)
def _sgn(v): return 1 if v >= 0 else -1
def peaked_cap(color=KHAKI, band=LEATHER_D, peak="#3a2a22", badge=BRASS):
    """an officer's 1930s service cap: a stiff crown wider than the head, a dark band, a leather peak that points the way the face turns. Sits above the brows."""
    def f(g, yaw=0, back=False):
        s = -yaw * .25; px = 100 * math.sin(math.radians(yaw)) * .9
        g.part(smooth([(-112 + s, -70), (-132 + s * .6, -122), (-96, -156), (0, -166), (96, -156), (132 + s * .6, -122), (112 + s, -70), (0 + s, -64)], k=.16), C(color), shade_of(color, .66), amount=18, soft=.8,
               after=lambda c: ink_line(c, [(-120 + s * .6, -124), (s * .3, -112), (120 + s * .6, -124)], 4, shade_of(color, .5)))
        g.part(smooth([(-108 + s, -92), (s, -80), (108 + s, -92), (106 + s, -60), (s, -50), (-106 + s, -60)], k=.14), C(band), shade_of(band, .6), amount=8, soft=.8)
        if not back:
            g.part(smooth([(px - 70, -58), (px, -50), (px + 70, -58), (px + 84 * (.4 + abs(math.sin(math.radians(yaw)))) * _sgn(yaw) * .9 + 4, -40), (px, -30), (px - 64, -38)], k=.18), C(peak), shade_of(peak, .6), amount=6, soft=.8, hi=C("#ffffff", 60))
            g.part(oval(px * 1.05, -98, 13, 15), C(badge), shade_of(badge, .65), amount=4)
    return f
def slouch_hat(color="#a39066", band="#7a6a48", badge=BRASS):
    """the Australian slouch hat: a wide khaki felt brim with one side (the wearer's left) turned up and pinned with the brass rising-sun badge, a pinched crown, a folded puggaree band"""
    def f(g, yaw=0, back=False):
        ya = math.radians(yaw if not back else 180); fx = 116 * math.cos(ya); fz = -math.sin(ya); fw = 30 + 58 * abs(fz); s = -yaw * .2; sg = _sgn(fx)
        flap = smooth([(fx - fw + sg * 30, -66), (fx - fw * .9 + sg * 10, -110), (fx - fw * .5, -154), (fx - sg * 6, -166), (fx + fw * .5, -152), (fx + fw * .9 + sg * 26, -104), (fx + fw + sg * 48, -64)], k=.18)
        def fl_det(c):
            if fz > .12 and not back: rising_sun(c, fx, -132, .55 + .45 * fz)
        if fz <= 0 or back: g.part(flap, C(color), shade_of(color, .62), amount=10, soft=.8, after=fl_det)
        bx = -fx * .08
        brim = smooth([(-176 + bx, -64), (-120 + bx, -84), (0 + bx, -90), (120 + bx, -84), (176 + bx, -64), (120 + bx, -40), (0 + bx, -34), (-120 + bx, -40)], k=.16)
        if fx > 0: brim = minus(brim, rect(fx - fw * .6, -200, 400, -50))
        else: brim = minus(brim, rect(-400, -200, fx + fw * .6, -50))
        g.part(brim, C(color), shade_of(color, .62), amount=12, soft=.8, after=lambda c: ink_line(c, [(-150 + bx, -66), (bx, -58), (150 + bx, -66)], 3.4, shade_of(color, .5)))
        crown = smooth([(-82 + s, -78), (-90 + s * .5, -130), (-66, -176), (-24, -170), (0, -150), (24, -170), (66, -176), (90 + s * .5, -130), (82 + s, -78)], k=.16)
        g.part(crown, C(color), shade_of(color, .62), amount=16, soft=.8, after=lambda c: (ink_line(c, [(s * .4, -152), (s * .5, -110)], 4.5, shade_of(color, .45)),
               c.drawPath(smooth([(-90 + s, -100), (s, -90), (90 + s, -100), (90 + s, -78), (s, -68), (-90 + s, -78)], k=.14), fillp(C(band))),
               ink_line(c, [(-88 + s, -89), (s, -80), (88 + s, -89)], 3, shade_of(band, .55))))
        if fz > 0 and not back: g.part(flap, C(color), shade_of(color, .62), amount=10, soft=.8, after=fl_det)
    return f
def rising_sun(c, x, y, k=1.0):
    """the brass rising-sun badge (the General Service badge): a half disc of rays over a crown-less band, drawn small and simple"""
    for i in range(9):
        a = math.radians(180 + i * 22.5); r1 = 30 * k; c.drawPath(poly([(x + math.cos(a - .1) * 9 * k, y + math.sin(a - .1) * 9 * k), (x + math.cos(a) * r1, y + math.sin(a) * r1), (x + math.cos(a + .1) * 9 * k, y + math.sin(a + .1) * 9 * k)]), fillp(C(BRASS)))
    c.drawPath(oval(x, y, 11 * k, 9 * k), fillp(C(BRASS))); c.drawRect(skia.Rect.MakeLTRB(x - 30 * k, y, x + 30 * k, y + 8 * k), fillp(C(BRASS))); c.drawPath(oval(x, y, 11 * k, 9 * k), strokep(INK, 2.4))
def bush_hat(color="#7d6248", band="#4e3a2c"):
    """a farmer's battered wide-brim felt hat: brim drooping at the sides, a dented crown, a sweat-dark band"""
    def f(g, yaw=0, back=False):
        s = -yaw * .25
        g.part(smooth([(-188 + s, -40), (-150 + s, -76), (0 + s, -92), (150 + s, -76), (188 + s, -40), (172 + s, -28), (120 + s, -48), (0 + s, -46), (-120 + s, -48), (-172 + s, -28)], k=.15), C(color), shade_of(color, .6), amount=12, soft=.8)
        g.part(smooth([(-84 + s, -74), (-92 + s * .4, -128), (-62, -170), (-10, -158), (10, -150), (62, -168), (92 + s * .4, -128), (84 + s, -74)], k=.16), C(color), shade_of(color, .6), amount=16, soft=.8,
               after=lambda c: (c.drawPath(smooth([(-92 + s, -104), (s, -94), (92 + s, -104), (92 + s, -82), (s, -72), (-92 + s, -82)], k=.14), fillp(C(band))), ink_line(c, [(s * .3, -150), (s * .5, -118)], 4, shade_of(color, .45))))
    return f
def flat_cap_back(color="#6d6a62"):
    """a 1930s newsreel cameraman's cloth cap worn back to front (so the peak does not hit the eyepiece)"""
    def f(g, yaw=0, back=False):
        s = -yaw * .25; px = -100 * math.sin(math.radians(yaw)) * .95
        g.part(smooth([(-118 + s, -56), (-112, -110), (-50, -146), (50, -146), (112, -110), (118 + s, -56), (0 + s, -46)], k=.16), C(color), shade_of(color, .6), amount=16, soft=.8,
               after=lambda c: (ink_line(c, [(-60 + s, -130), (s, -96)], 3.4, shade_of(color, .5)), ink_line(c, [(60 + s, -130), (s, -96)], 3.4, shade_of(color, .5))))
        if abs(yaw) > 20 or back: g.part(smooth([(px - 60, -64), (px, -58), (px + 60, -64), (px - 60 * _sgn(yaw) + 0, -52), (px - 90 * _sgn(yaw), -44)], k=.2), C(color), shade_of(color, .55), amount=5)
    return f
def homburg(color="#3e3a40", band="#24212a"):
    """a 1930s politician's homburg: a tall dented crown, a curled brim"""
    def f(g, yaw=0, back=False):
        s = -yaw * .25
        g.part(smooth([(-150 + s, -70), (-120 + s, -86), (0 + s, -92), (120 + s, -86), (150 + s, -70), (130 + s, -56), (0 + s, -58), (-130 + s, -56)], k=.15), C(color), shade_of(color, .6), amount=10)
        g.part(smooth([(-84 + s, -80), (-88 + s * .4, -150), (-40, -186), (0, -170), (40, -186), (88 + s * .4, -150), (84 + s, -80)], k=.16), C(color), shade_of(color, .6), amount=16,
               after=lambda c: c.drawRect(skia.Rect.MakeLTRB(-90 + s, -112, 90 + s, -84), fillp(C(band))))
    return f

# ------------------------------------------------------------ clothing pieces for 1932 uniforms and suits
def pockets(col=KHAKI, n=4, button=BRASS):
    """the four patch pockets of a 1930s service tunic, with pleats and buttoned flaps (front only)"""
    def f(c, i):
        if i["back"]: return
        x = i["cx"]; b = i["b"]; d = shade_of(col, .62)
        for (px, py, w, h) in (((-48, 140, 50, 64), (48, 140, 50, 64)) + (((-64, 300, 64, 80), (64, 300, 64, 80)) if n == 4 else ())):
            X = x + px * (1 - abs(i["yaw"]) / 120) + b(py); r_ = rect(X - w / 2, py, X + w / 2, py + h, 6); c.drawPath(moved(r_, 3, 5), fillp(SD, .8)); c.drawPath(r_, fillp(C(col))); c.drawPath(r_, strokep(INK, 3.4))
            fl = smooth([(X - w / 2 - 3, py - 4), (X + w / 2 + 3, py - 4), (X + w / 2 + 3, py + 14), (X, py + 22), (X - w / 2 - 3, py + 14)], k=.08); c.drawPath(fl, fillp(C(col))); c.drawPath(fl, strokep(INK, 3.4))
            ink_line(c, [(X, py + 26), (X, py + h - 6)], 3, d); c.drawCircle(X, py + 15, 5.5, fillp(C(button))); c.drawCircle(X, py + 15, 5.5, strokep(INK, 2.4))
    return f
def tunic_front(col=KHAKI, button=BRASS, collar=True):
    """a buttoned tunic front with a closed stand-and-fall collar"""
    def f(c, i):
        if i["back"]: return
        x = i["cx"]; b = i["b"]; L = i["L"]
        ink_line(c, [(x + 6, 64), (x + 8 + b(260), 260), (x + 10 + b(L), L + 10)], 4.5, shade_of(col, .5))
        for k in range(4): y = 120 + k * 78; c.drawCircle(x + 6 + b(y), y, 7, fillp(C(button))); c.drawCircle(x + 6 + b(y), y, 7, strokep(INK, 2.8))
        if collar:
            for s in (-1, 1): p = poly([(x, 92), (x + s * 54, 60), (x + s * 52, 98), (x + s * 14, 112)]); c.drawPath(p, fillp(C(col))); c.drawPath(minus(p, moved(p, 0, -6)), fillp(shade_of(col, .6))); c.drawPath(p, strokep(INK, 3.6))
    return f
def officer_front(col=KHAKI, shirt="#d8c9a0", tie_col="#7a6642", button=BRASS):
    """an officer's open-collared tunic: lapels, khaki shirt and tie, four buttons"""
    def f(c, i):
        if i["back"]: return
        x = i["cx"]; b = i["b"]
        v = poly([(x - 34, 58), (x + 34, 58), (x + 6, 170)]); c.drawPath(v, fillp(C(shirt)))
        t = poly([(x - 9, 72), (x + 9, 72), (x + 13, 160), (x + 2, 172), (x - 9, 160)]); c.drawPath(t, fillp(C(tie_col))); c.drawPath(t, strokep(INK, 3))
        for s in (-1, 1): l = poly([(x + s * 34, 58), (x + s * 68, 96), (x + s * 26, 186), (x + s * 8, 168)]); c.drawPath(l, fillp(C(col))); c.drawPath(minus(l, moved(l, -s * 7, -6)), fillp(shade_of(col, .6), 1)); c.drawPath(l, strokep(INK, 3.6))
        for k in range(3): y = 210 + k * 70; c.drawCircle(x + 4 + b(y), y, 7, fillp(C(button))); c.drawCircle(x + 4 + b(y), y, 7, strokep(INK, 2.8))
    return f
def sam_browne(col=LEATHER, buckle=BRASS, y=372):
    """the officer's Sam Browne: a wide leather belt and a cross strap over the right shoulder"""
    def f(c, i):
        s = -1 if i["back"] else 1; p = smooth([(s * 70, 56), (s * 6, 200), (-s * (i["be"] + 30), y + 10)], False); c.drawPath(moved(p, 0, 8), strokep(SD, 16)); c.drawPath(p, strokep(INK, 16 + INN * 2)); c.drawPath(p, strokep(C(col), 16))
        belt(col, None if i["back"] else buckle, y)(c, i)
    return f
def webbing(col="#b7a77c", y=372):
    """a soldier's pale webbing belt with a brass buckle and one pouch"""
    def f(c, i):
        belt(col, None if i["back"] else BRASS, y)(c, i)
        if not i["back"]: X = i["cx"] - 80 + i["b"](y); r_ = rect(X - 26, y - 14, X + 26, y + 34, 6); c.drawPath(r_, fillp(C(col))); c.drawPath(r_, strokep(INK, 3.4)); c.drawLine(X - 24, y + 2, X + 24, y + 2, strokep(INK, 2.6))
    return f
def braces(col="#6a4a3a"):
    """trouser braces over a shirt (the farmer)"""
    def f(c, i):
        for s in (-1, 1):
            x0 = s * 50 * (-1 if i["back"] else 1) + i["cx"] * .5; p = smooth([(x0, 56), (x0 + s * 6 + i["b"](250), 250), (x0 + s * 10 + i["b"](i["L"]), i["L"] + 10)], False)
            c.drawPath(p, strokep(INK, 14 + INN * 2)); c.drawPath(p, strokep(C(col), 14))
    return f
def waistcoat(col="#4a4440", button="#cfc6b0"):
    def f(c, i):
        x = i["cx"]; b = i["b"]; L = i["L"]
        p = poly([(x - 92, 90), (x - 30, 70), (x, 160), (x + 30, 70), (x + 92, 90), (x + 100 + b(L), L - 40), (x + b(L), L - 10), (x - 100 + b(L), L - 40)]) if not i["back"] else poly([(-110, 80), (110, 80), (110 + b(L), L - 30), (-110 + b(L), L - 30)])
        c.drawPath(p, fillp(C(col))); dx, dy = sh_off(20); c.drawPath(minus(p, moved(p, dx, dy)), fillp(shade_of(col, .6), 1)); c.drawPath(p, strokep(INK, 3.6))
        if not i["back"]:
            for k in range(4): y = 190 + k * 52; c.drawCircle(x + 2 + b(y), y, 5.5, fillp(C(button))); c.drawCircle(x + 2 + b(y), y, 5.5, strokep(INK, 2.4))
    return f
def lapel_suit(shirt="#f2efe6", tie_col="#7a2e34", lapel=None, pocket="#f2efe6"):
    """a 1930s double-breasted lounge suit front: wide peaked lapels, white shirt, tie, a pocket square"""
    def f(c, i):
        if i["back"]: return
        x = i["cx"]; b = i["b"]; L = i["L"]
        c.drawPath(poly([(x - 36, 56), (x + 36, 56), (x + 4, 200)]), fillp(C(shirt)))
        t = poly([(x - 9, 74), (x + 9, 74), (x + 14, 186), (x + 2, 198), (x - 10, 186)]); c.drawPath(t, fillp(C(tie_col))); c.drawPath(t, strokep(INK, 3))
        for s in (-1, 1): l = poly([(x + s * 36, 56), (x + s * 84, 84), (x + s * 62, 120), (x + s * 74, 132), (x + s * 18, 236), (x + s * 6, 196)]); c.drawPath(l, fillp(C(lapel) if lapel else shade_of(i.get("cloth", "#3e3a40"), .92))); c.drawPath(l, strokep(INK, 3.4))
        ink_line(c, [(x + 18, 236), (x + 30 + b(L), L)], 4, SD)
        for (bx, by) in ((-30, 270), (30, 270), (-30, 340), (30, 340)): c.drawCircle(x + bx + b(by), by, 6, fillp(C("#2a2630"))); c.drawCircle(x + bx + b(by), by, 6, strokep(INK, 2.4))
        X = x - 70 + b(150); c.drawPath(poly([(X - 18, 150), (X - 6, 136), (X + 2, 148), (X + 12, 138), (X + 20, 150)]), fillp(C(pocket)))
    return f
def puttees(col=KHAKI_D, w=4):
    """puttees: cloth bands wound round the lower leg (leg_fx)"""
    def f(c, x, y0, y1):
        ym = y0 + (y1 - y0) * .55; yy = ym
        while yy < y1: c.drawLine(x - 50, yy + 10, x + 50, yy - 12, strokep(shade_of(col, .5), w)); yy += 22
    return f

# ------------------------------------------------------------ the cast
def _meredith(view, d, cap=True, binos=True):
    """Major G. P. W. Meredith, Royal Australian Artillery: officer's peaked cap, a neat dark moustache, open-collared tunic, Sam Browne, riding breeches and brown boots.
    Binoculars hang on his chest (binos=False removes them)."""
    head = dict(hair="short", hair_col="brown", marks=("tash",), hat=peaked_cap() if cap else None, seed=2, brow_w=1.15)
    cl = [creases, pockets(), officer_front(), sam_browne()] + ([binocular_strap] if binos else [])
    return S(head, dict(build="mid", robe=False, skirt=True, length=462, cloth=KHAKI, legs=KHAKI_L, shoe="boot", shoes="#6a3e24", clothing=cl), {}, scale=1.0)
def binocular_strap(c, i):
    if i["back"]: return
    x = i["cx"] + i["b"](230); p = smooth([(x - 60, 60), (x - 30, 180), (x, 222)], False); c.drawPath(p, strokep(INK, 9)); c.drawPath(p, strokep(C(LEATHER_D), 5))
    for s in (-1, 1): r_ = rect(x + s * 22 - 17, 216, x + s * 22 + 17, 282, 8); c.drawPath(r_, fillp(C("#2e2a2e"))); c.drawPath(r_, strokep(INK, 3.4)); c.drawPath(oval(x + s * 22, 284, 15, 6), fillp(C("#6a6670")))
def _sergeant(view, d):
    """Sergeant S. McMurray: slouch hat, stout, a heavier ginger moustache, buttoned tunic, pale webbing, puttees"""
    return S(dict(hat=slouch_hat(), hair="short", hair_col="ginger", marks=("tash",), stubble=True), dict(build="stout", robe=False, skirt=True, length=456, cloth=KHAKI, legs=KHAKI, leg_fx=puttees(), shoe="boot", shoes="#4a3022",
             clothing=[creases, pockets(), tunic_front(), webbing()]), {}, scale=1.02)
def _gunner(view, d, hat=True):
    """Gunner J. O'Halloran: young, slim, slouch hat, clean-shaven, buttoned tunic, webbing, puttees"""
    return S(dict(hat=slouch_hat("#ad9a6e") if hat else None, hair="short", hair_col="tan", seed=6), dict(build="slim", robe=False, skirt=True, length=446, cloth=KHAKI, legs=KHAKI, leg_fx=puttees(), shoe="boot", shoes="#4a3022",
             clothing=[creases, pockets(), tunic_front(), webbing()]), {}, scale=.97)
def _cameraman(view, d):
    """the newsreel cameraman: cloth cap worn backwards, shirt sleeves rolled, dark waistcoat, grey trousers, a bow tie"""
    return S(dict(hat=flat_cap_back(), hair="short", hair_col="black", seed=3), dict(build="slim", robe=False, skirt=False, cloth="#e8e2d2", sleeve="#e8e2d2", legs="#6f6c72", shoe="shoe", shoes="#3d3438",
             clothing=[waistcoat(), front_only(tie("#7a2e34"))]), dict(bare=True, short=True), scale=.96)
def _farmer(view, d, age=0, hat=True, medals=False, young=False):
    """a soldier-settler farmer (a veteran): battered wide-brim hat, sun-browned... no: the kit face stays white. Blue work shirt, sleeves rolled, braces, moleskin trousers.
    age 0 / 1 / 2 = 1932, 1943, 1948: the hair under the hat greys (brown, grey, white) and the moustache with it."""
    hc = ("brown", "grey", "white")[age]; ts = ("tash", "tash_grey", "tash_white")[age]
    if young:                                                               # 1919: the same man at about 25, still in his AIF uniform and slouch hat, clean-shaven
        return S(dict(hat=slouch_hat() if hat else None, hair="short", hair_col="brown", seed=5), dict(build="mid", robe=False, skirt=True, length=450, cloth=KHAKI, legs=KHAKI, leg_fx=puttees(), shoe="boot", shoes="#4a3022",
                 clothing=[creases, pockets(), tunic_front(), webbing()]), {}, scale=1.0)
    return S(dict(hat=bush_hat() if hat else None, hair="short", hair_col=hc, marks=(ts,) + (("wrinkles",) if age else ()), stubble=age == 0), dict(build="mid", robe=False, skirt=False, cloth="#6f88a8", legs="#b8a888", shoe="boot", shoes="#5a3a26",
             clothing=[creases, braces(), belt("#5a3a26", "#a8a090", 430)] + ([medal_bar()] if medals else [])), dict(bare=True, short=True), scale=1.0)
def medal_bar(n=3):
    """war medals pinned on a work shirt (left breast): ribbons in their colours with bronze and silver discs hanging below (the 1914-15 Star, British War Medal, Victory Medal)"""
    def f(c, i):
        if i["back"]: return
        x = i["cx"] + 46 + i["b"](130); y = 120
        rib = (("#c8302c", "#1e3a8a", "#f2efe6"), ("#e0b020", "#2a5a9a", "#1e1a1a"), ("#7a4aa0", "#3a9a5a", "#d84a3a"))
        for k in range(n):
            rx = x - 40 + k * 34; r_ = rect(rx - 15, y, rx + 15, y + 26, 3)
            c.drawPath(r_, fillp(C(rib[k][0]))); c.drawRect(skia.Rect.MakeLTRB(rx - 5, y, rx + 5, y + 26), fillp(C(rib[k][1]))); c.drawPath(r_, strokep(INK, 3))
            col = ("#b07a3a", "#c9c6c0", "#c99a3a")[k]; m_ = oval(rx, y + 46, 14, 16) if k else poly([(rx, y + 26), (rx + 16, y + 44), (rx, y + 64), (rx - 16, y + 44)])
            c.drawPath(m_, fillp(C(col))); c.drawPath(m_, strokep(INK, 3)); c.drawCircle(rx - 4, y + 42, 3, fillp(C("#ffffff", 150)))
    return f
def _pearce(view, d, hat=False):
    """Sir George Pearce, Minister for Defence: balding with grey sides, a grey moustache, wire glasses, a dark double-breasted suit"""
    return S(dict(hair="bald_sides", hair_col="grey", marks=("tash_grey", "wrinkles"), glasses=True, hat=homburg() if hat else None),
             dict(build="stout", robe=False, skirt=True, length=470, cloth="#3e3a46", legs="#3e3a46", shoe="shoe", shoes="#1f1c22", clothing=[creases, lapel_suit(tie_col="#6a2e3a", lapel="#34303c")]), dict(cuff="#f2efe6"), scale=1.0)
def _mp(view, d, n=0):
    """Members of the House, 1932: n 0 a lean MP in a brown suit with dark hair (the one who asks), 1 a round MP in grey with white hair (the interjector), 2 a younger one in navy, 3 the Prime Minister's look (grey hair, dark suit)"""
    n %= 4
    hair, hc, cl, tie_c, build, mk = (("short", "black", "#7a5a40", "#2e4a6a", "slim", ()), ("bald_sides", "white", "#7c7a80", "#7a2e34", "wide", ("tash_white",)),
                                      ("short", "brown", "#34405e", "#a8823a", "mid", ()), ("curls", "grey", "#2e2b33", "#5a2e3a", "stout", ("wrinkles",)))[n]
    return S(dict(hair=hair, hair_col=hc, marks=mk, seed=n + 2), dict(build=build, robe=False, skirt=True, length=466, cloth=cl, legs=cl, shoe="shoe", shoes="#1f1c22", clothing=[creases, lapel_suit(tie_col=tie_c, lapel=hexmix(cl, "#000000", .18))]), dict(cuff="#f2efe6"), scale=(1.0, .96, .98, 1.0)[n])
def _clerk(view, d):
    """a Commonwealth clerk: centre-parted hair, sleeve garters on a white shirt, a waistcoat, eyeshade"""
    return S(dict(hair="short", hair_col="black", glasses=True), dict(build="slim", robe=False, skirt=False, cloth="#efe9da", legs="#4a4650", shoe="shoe", clothing=[waistcoat("#5a5048"), front_only(tie("#3a4a6a"))]), dict(bare=True, short=True), scale=.95)

CAST = {"farmer_young": lambda view, d, **k: _farmer(view, d, young=True, **k), "meredith": _meredith, "sergeant": _sergeant, "gunner": _gunner, "cameraman": _cameraman, "farmer": _farmer, "pearce": _pearce, "mp": _mp, "clerk": _clerk}
M.CAST.update(CAST)

# ============================================================ THE EMU (a real bird: two legs, no arms, no clothes)
def _taper(pts, w0, w1, n=24):
    """a smooth tube along pts, w0 wide at the start and w1 at the end"""
    path = smooth(pts, False) if len(pts) > 2 else poly(pts, False); m = skia.PathMeasure(path, False); L = m.getLength() or 1; a = []; b = []
    for i in range(n + 1):
        t = i / n; pos, tan = m.getPosTan(L * t); hw = (w0 + (w1 - w0) * t) / 2; a.append((pos.x() - tan.y() * hw, pos.y() + tan.x() * hw)); b.append((pos.x() + tan.y() * hw, pos.y() - tan.x() * hw))
    return union(poly(a + b[::-1]), oval(pts[0][0], pts[0][1], w0 / 2, w0 / 2), oval(pts[-1][0], pts[-1][1], w1 / 2, w1 / 2))
def _rot(pts, deg, cx, cy):
    a = math.radians(deg); ca, sa = math.cos(a), math.sin(a); return [(cx + (x - cx) * ca - (y - cy) * sa, cy + (x - cx) * sa + (y - cy) * ca) for x, y in pts]

def _shag(cx, cy, rx, ry, tilt, view, sweep, seed, n=38):
    """the body outline: smooth over the back, shaggy hanging locks round the belly and rump (side views) or all round the bottom (front, back)"""
    r = random.Random(seed); pts = []
    for i in range(n):
        a = i * 360 / n; ar = math.radians(a); x = math.cos(ar); y = math.sin(ar)
        if view in ("front", "back"): shag = 14 < a < 166; mid = 0 < a < 180
        else: shag = 12 < a < 232; mid = 0 < a < 250
        k = 1.0
        if shag:
            if i % 2: k = 1.07 + r.uniform(0, .06); dy = 14 + r.uniform(0, 14); dx = -sweep * (.5 + .5 * y) - (6 if view not in ("front", "back") else x * 4)
            else: k = .95; dy = 0; dx = 0
        else: k = 1.0 + (r.uniform(-.02, .03) if mid else r.uniform(-.015, .02)); dy = dx = 0
        pts.append((cx + rx * x * k + dx, cy + ry * y * k + dy))
    return smooth(_rot(pts, tilt, cx, cy), k=.19)

def _feathers(c, cx, cy, rx, ry, tilt, view, seed, dark, lite_, sweep=0):
    """the drooping feather texture: tapered strokes falling down and back from the parting along the back"""
    r = random.Random(seed + 11)
    for i in range(22):
        u = r.uniform(-.85, .85); x0 = cx + u * rx; top = cy - ry * math.sqrt(max(0, 1 - u * u)); y0 = top + r.uniform(.12, .9) * ry * 1.1
        back = -1 if view not in ("front", "back") else (1 if u > 0 else -1)
        ln = r.uniform(40, 82); dx = back * ln * (.35 if view not in ("front", "back") else .15) - sweep * .4
        pts = _rot([(x0, y0), (x0 + dx * .4, y0 + ln * .55), (x0 + dx, y0 + ln)], tilt, cx, cy)
        ink_line(c, pts, r.uniform(5, 8), C(dark if i % 3 else lite_, 230 if i % 3 else 150))

def _leg(g, hip, ank, foot, toes_dir, col, dark, s_line=1.0, front=False):
    """a scaly grey emu leg: the shin goes down and BACK to the ankle joint (the backward 'knee'), the shank down and forward to a three-toed foot"""
    lg = union(_taper([hip, ((hip[0] + ank[0]) / 2 - 4, (hip[1] + ank[1]) / 2), ank], 40, 24), oval(ank[0], ank[1], 16, 17), _taper([ank, foot], 22, 19))
    toes = []
    if front:
        for dx, ln in ((-24, 34), (0, 42), (24, 34)): toes.append(_taper([foot, (foot[0] + dx * 1.3, foot[1] + 10), (foot[0] + dx * 1.7, foot[1] + 10 + ln * .3)], 15, 11))
    else:
        d = toes_dir
        for (ex, ey, w) in ((60, 10, 15), (44, 4, 13), (40, 16, 13)): toes.append(_taper([foot, (foot[0] + d * ex * .55, foot[1] + ey * .7 + 4), (foot[0] + d * ex, foot[1] + ey)], w, w * .75))
    shape = union(lg, *toes)
    def det(c):
        m = skia.PathMeasure(poly([ank, foot], False), False); L = m.getLength()
        for k in range(1, 6):
            pos, tan = m.getPosTan(L * k / 6.5); nx, ny = -tan.y(), tan.x(); ink_line(c, [(pos.x() - nx * 8, pos.y() - ny * 8), (pos.x() + nx * 8, pos.y() + ny * 8)], 2.6, C(dark))
    g.part(shape, C(col), C(dark), amount=10, soft=.7, after=det)

def _head_paths(view):
    """head pieces in local units: centre (0, 0), beak toward +x. Returns skull, crown feathers, beak, eye position(s)"""
    if view == "front":
        sk = oval(0, 0, 32, 31); cr = inter(oval(0, -6, 34, 32), rect(-40, -40, 40, -6)); bk = smooth([(-17, 6), (0, 2), (17, 6), (12, 26), (0, 32), (-12, 26)], k=.2); return sk, cr, bk, [(-24, -4), (24, -4)]
    if view == "back":
        sk = oval(0, 0, 32, 30); return sk, oval(0, -2, 34, 32), None, []
    if view == "34":
        sk = oval(0, 0, 33, 29); cr = smooth([(-34, -4), (-28, -24), (-4, -32), (18, -26), (8, -14), (-14, -10)], k=.2)
        bk = smooth([(16, -6), (36, -4), (52, 4), (46, 12), (28, 16), (14, 12)], k=.2); return sk, cr, bk, [(2, -6)]
    sk = oval(0, 0, 35, 27); cr = smooth([(-36, 6), (-34, -18), (-12, -30), (14, -27), (10, -14), (-10, -10), (-24, 8)], k=.2)
    bk = smooth([(20, -10), (46, -8), (68, 2), (64, 10), (42, 14), (20, 12)], k=.2); return sk, cr, bk, [(4, -6)]

def _emu_cfg(view, pose, step):
    """the drawing as numbers (ground y = 0, looking toward +x): body (cx, cy, rx, ry, tilt), neck points, head (x, y, beak angle, roll), legs [(hip, ankle, foot)] far then near, sweep"""
    ph = 2 * math.pi * step; sn = math.sin(ph); cs = math.cos(ph)
    if view == "front":
        body = (0, -330, 122, 116, 0); neck = [(0, -400), (3, -480), (-2, -560), (0, -610)]; head = (0, -640, 90, 0)
        legs = [((-38, -238), (-44, -130), (-50, -16)), ((38, -238), (44, -130), (50, -16))]
        if pose == "tilt": neck = [(0, -400), (6, -480), (2, -560), (-4, -606)]; head = (-6, -636, 90, -26)
        if pose in ("walk", "run"):                                         # walking at us: one foot lifted and coming forward (lower, bigger), the body rocks over the planted leg
            u = max(0, sn); v = max(0, -sn); body = (8 * sn, -330 - 8 * abs(sn), 122, 116, 3 * sn)
            legs = [((-38, -238), (-40 - 6 * u, -136 - 26 * u), (-48, -16 - 46 * u)), ((38, -238), (40 + 6 * v, -136 - 26 * v), (48, -16 - 46 * v))]
            neck = [(8 * sn, -400), (10 * sn, -480), (4 * sn, -560), (6 * sn, -610)]; head = (6 * sn, -640, 90, 4 * sn)
        return dict(body=body, neck=neck, head=head, legs=legs, sweep=0)
    if view == "back":
        body = (0, -330, 126, 118, 0); neck = [(0, -400), (-2, -480), (3, -560), (0, -610)]; head = (0, -640, 90, 0)
        legs = [((-40, -236), (-34, -128), (-46, -16)), ((40, -236), (34, -128), (46, -16))]
        if pose == "walk": legs = [((-40, -236), (-34, -136 - 10 * max(0, sn)), (-44, -16 - 30 * max(0, sn))), ((40, -236), (34, -136 - 10 * max(0, -sn)), (44, -16 - 30 * max(0, -sn)))]
        return dict(body=body, neck=neck, head=head, legs=legs, sweep=0)
    q = .8 if view == "34" else 1.0
    body = (0, -330, 176 * q, 114, -8); neck = [(118 * q, -392), (146 * q, -470), (156 * q, -552), (148 * q, -614)]; head = (166 * q, -644, 6, 0)
    fa = (-24, -246); na = (12, -246)
    def leg(hx, hy, fx, lift=0):
        return ((hx, hy), ((hx + fx) / 2 - 38, -142 - lift * .5), (fx, -16 - lift))
    legs = [leg(*fa, -32 if view == "side" else -46), leg(*na, 8 if view == "side" else 24)]
    sweep = 0
    if pose == "walk":
        legs = [leg(*fa, -14 - 64 * sn, 34 * max(0, cs)), leg(*na, -4 + 64 * sn, 34 * max(0, -cs))]
        body = (0, -330 - 6 * abs(cs), 176 * q, 114, -8); neck = [(118 * q, -392), (152 * q, -468), (166 * q, -548), (160 * q, -608)]; head = (180 * q, -636, 8, 0)
    elif pose == "run":
        body = (0, -312, 182 * q, 100, 6); neck = [(138 * q, -362), (196 * q, -420), (240 * q, -492), (270 * q, -548)]; head = (296 * q, -572, 12, 0)
        legs = [((-20, -234), (-96, -132), (-176, -40)), ((14, -238), (92, -150), (178, -72))]; sweep = 34
        if step >= .5: legs = [((-20, -234), (40, -120), (16, -16)), ((14, -238), (-70, -128), (-150, -30))]
    elif pose == "peck":
        body = (0, -322, 176 * q, 112, 10); neck = [(128 * q, -356), (204 * q, -330), (240 * q, -230), (250 * q, -110)]; head = (262 * q, -72, 98, 0)
    elif pose == "drink":
        body = (0, -318, 176 * q, 112, 13); neck = [(128 * q, -350), (206 * q, -322), (246 * q, -200), (256 * q, -70)]; head = (268 * q, -34, 100, 0)
    elif pose == "eat":
        body = (0, -326, 176 * q, 112, 4); neck = [(126 * q, -372), (196 * q, -396), (240 * q, -360), (262 * q, -306)]; head = (284 * q, -280, 62, 0)
    elif pose == "tilt":
        neck = [(118 * q, -392), (150 * q, -468), (150 * q, -548), (138 * q, -610)]; head = (154 * q, -640, 2, -28)
    elif pose == "alert":
        neck = [(118 * q, -392), (136 * q, -480), (140 * q, -580), (134 * q, -660)]; head = (150 * q, -690, 4, 0)
    return dict(body=body, neck=neck, head=head, legs=legs, sweep=sweep)

def _emu_mix(view, pose, step, pose_b=None, blend=0.0):
    """the cfg of `pose`, or an in-between of `pose` and `pose_b` at blend 0..1 (every number mixed; the head angle and roll too)"""
    a = _emu_cfg(view, pose, step)
    if not pose_b or blend <= 0: return a
    b = _emu_cfg(view, pose_b, step)
    if blend >= 1: return b
    m = lambda u, v: u + (v - u) * blend
    tup = lambda A, B: tuple(m(u, v) for u, v in zip(A, B))
    return dict(body=tup(a["body"], b["body"]), neck=[tup(p, q) for p, q in zip(a["neck"], b["neck"])], head=tup(a["head"], b["head"]),
                legs=[tuple(tup(p, q) for p, q in zip(la, lb)) for la, lb in zip(a["legs"], b["legs"])], sweep=m(a["sweep"], b["sweep"]))

def emu(c, x, y, s=1.0, view="side", face=1, pose="stand", step=0.0, eye="dot", tone=0.0, seed=1, hold=None, shadow=True, line=1.0, pose_b=None, blend=0.0):
    """one emu. (x, y) = the ground under the middle of its body; s = 1 gives a bird about 650 px tall (a little shorter than a man at s = 1).
    view: "side", "34", "front", "back". face: 1 looks right, -1 left. pose: "stand", "walk" (step 0..1 = the stride), "run" (step <.5 / >=.5 two drawings),
    "peck" (beak to the ground), "drink" (beak in water), "eat" (beak holding a wheat head at crop height), "tilt" (head on one side, curious), "alert" (neck up).
    eye: "dot", "deadpan", "wide", "closed". tone: -1..1 darker / lighter plumage (flocks vary it). hold: "wheat" draws a wheat ear in the beak.
    line: >1 thickens the outline for small, far birds (keeps the background line weight). Lit by doodle.LIGHT whichever way it faces.
    pose_b, blend: an in-between of two poses (body, neck, head and legs mixed as numbers), e.g. stand -> eat over a neck move."""
    cfg = _emu_mix(view, pose, step, pose_b, blend); bx, by, rx, ry, tilt = cfg["body"]
    col = EMU["body"] if tone == 0 else hexmix(EMU["body"], "#000000" if tone < 0 else "#d9c8b0", abs(tone) * .45)
    dark = hexmix(col, "#1e1510", .42); lite_ = hexmix(col, "#efe2c8", .35)
    old = doodle.LIGHT[0]; doodle.LIGHT[0] = (old[0] * face, old[1])
    c.save(); c.translate(x, y); c.scale(s * face, s)
    if shadow: c.drawPath(oval(10, 4, 200 if view in ("side", "34") else 140, 22), fillp(C("#2a1a10", 70), 2))
    ol = OUT * line; gl = Group(out=ol * .9, inn=INN * line)
    legs = cfg["legs"]
    for i, (h, a, f) in enumerate(legs):
        lc = EMU["leg"] if i == 1 else hexmix(EMU["leg"], "#2a2428", .25)
        _leg(gl, h, a, f, 1, lc, EMU["leg_d"], front=view in ("front", "back"))
    gl.draw(c)
    g = Group(out=ol, inn=INN * line)
    body = _shag(bx, by, rx, ry, tilt, view, cfg["sweep"], seed)
    nk = cfg["neck"]; neck = _taper(nk, 54, 30)
    hx, hy, hang, roll = cfg["head"]; hv = view if view in ("front", "back") else ("34" if view == "34" else "side")
    sk, cr, bk, eyes = _head_paths(hv)
    m = skia.Matrix(); m.setTranslate(hx, hy); m.preRotate(hang if hv in ("side", "34") else roll)
    if hv in ("side", "34") and roll: m.preRotate(roll); m.preScale(1, 1)
    def T(p):
        if p is None: return None
        q = skia.Path(p); q.transform(m); return q
    sk, cr, bk = T(sk), T(cr), T(bk); eyes = [m.mapXY(ex, ey) for ex, ey in eyes]
    rr = random.Random(seed + 3); ra = nk[0]; rb = nk[1]
    rx_ = (ra[0] + rb[0] * .6) / 1.6; ry_ = (ra[1] + rb[1] * .6) / 1.6
    ruff_pts = []
    for i in range(18):
        a = math.radians(i * 20); tip = i % 2; rr_ = (46 if tip else 40) + rr.uniform(-3, 3)
        ruff_pts.append((rx_ + rr_ * math.cos(a) * .9, ry_ + 10 + rr_ * 1.3 * math.sin(a) + (12 if tip and math.sin(a) > -.3 else 0)))
    ruff = smooth(ruff_pts, k=.2)
    if view != "back": body = union(body, ruff)
    def body_det(cc):
        _feathers(cc, bx, by, rx, ry, tilt, view, seed, dark, lite_, cfg["sweep"])
        if view == "back": ink_line(cc, [(bx, by - ry * .95), (bx + 3, by - ry * .3), (bx - 2, by + ry * .4)], 6, C(dark))
    def neck_det(cc):
        r2 = random.Random(seed + 5); mm = skia.PathMeasure(smooth(nk, False), False); L = mm.getLength()
        for k in range(9):
            pos, tan = mm.getPosTan(L * r2.uniform(.25, .9)); o = r2.uniform(-14, 14); px, py = pos.x() - tan.y() * o, pos.y() + tan.x() * o
            ink_line(cc, [(px, py), (px - tan.x() * 12 + 3, py - tan.y() * 12 + 6)], 3.2, C(EMU["neck_d"]))
    def head_det(cc):
        for (ex, ey) in eyes:
            if eye == "closed": ink_line(cc, [(ex - 10, ey + 1), (ex, ey + 4), (ex + 10, ey + 1)], 4.2); continue
            r_ = 12 if eye == "wide" else 10.5; cc.drawCircle(ex, ey, r_ + 3, fillp(C(EMU["head"]))); cc.drawCircle(ex, ey, r_, fillp(C(EMU["eye"]))); cc.drawCircle(ex, ey, r_ * (.34 if eye == "wide" else .5), fillp(INK))
            cc.drawCircle(ex - r_ * .35, ey - r_ * .38, 2.6, fillp(C("#ffffff", 230))); cc.drawCircle(ex, ey, r_, strokep(INK, 2.6))
            if eye == "deadpan": cc.save(); cc.clipRect(skia.Rect.MakeLTRB(ex - 20, ey - 20, ex + 20, ey + 1)); cc.drawCircle(ex, ey, r_ + 1, fillp(C(EMU["head"]))); cc.restore(); ink_line(cc, [(ex - 14, ey + 1), (ex + 14, ey + 1)], 4.6)
    def beak_det(cc):
        if hv in ("side", "34"):
            p1 = m.mapXY(24, 3); p2 = m.mapXY(60, 5); ink_line(cc, [(p1.x(), p1.y()), (p2.x(), p2.y())], 3.4); n_ = m.mapXY(40, -2); cc.drawCircle(n_.x(), n_.y(), 2.8, fillp(INK))
        elif hv == "front":
            for sx in (-5, 5): p = m.mapXY(sx, 12); cc.drawCircle(p.x(), p.y(), 2.6, fillp(INK))
    behind_neck = view == "back"
    if behind_neck:
        g.part(neck, C(EMU["neck"]), C(EMU["neck_d"]), amount=12, soft=.7, after=neck_det); g.part(sk, C(EMU["neck"]), C(EMU["neck_d"]), amount=8, soft=.7)
        bt = smooth([(26, 4), (46, 10), (50, 18), (30, 22), (20, 14)], k=.2); g.part(T(bt), C(EMU["beak"]), C("#2a2426"), amount=4, soft=.6)   # beak tip past the right cheek (head turned a little)
        nape = [(0, -24)] + [(nk[-1 - i][0] - hx + (2 if i % 2 else -2), nk[-1 - i][1] - hy) for i in range(min(3, len(nk)))]
        crown_pts = [(-30, -14), (-22, -30), (-8, -36), (8, -34), (24, -28), (32, -12), (24, 2), (16, 6)]
        for i, (nx_, ny_) in enumerate(nape[1:]): w_ = 8 - i * 2.5; crown_pts.append((nx_ + w_ + (5 if i % 2 else 0), ny_)); 
        for i, (nx_, ny_) in enumerate(reversed(nape[1:])): w_ = 8 - (len(nape) - 2 - i) * 2.5; crown_pts.append((nx_ - w_ - (5 if i % 2 else 0), ny_))
        crown_pts += [(-16, 6), (-24, 2)]
        def crown_det(cc):
            for k in range(4): x_ = -15 + k * 10; ink_line(cc, [(hx + x_, hy - 24 + abs(x_) * .3), (hx + x_ * .8 + 2, hy - 6)], 2.4, C("#57493f"))   # a few hair-like feather lines, lighter than the cap
        g.part(T(smooth(crown_pts, k=.18)) if False else smooth([(hx + px_, hy + py_) for px_, py_ in crown_pts], k=.18), C(EMU["head"]), shade_of(EMU["head"], .6), amount=6, soft=.7, after=crown_det)
        er = T(oval(30, -6, 5, 9)); g.part(er, C(EMU["eye"]), None)                                                                       # the rim of the right eye just shows past the skull
    if not behind_neck: g.part(neck, C(EMU["neck"]), C(EMU["neck_d"]), amount=12, soft=.7, after=neck_det)        # the neck leaves from inside the chest ruff, so it is always drawn first
    g.part(body, C(col), C(dark), amount=48, soft=.8, grad=skia.Color(30, 16, 10, 60), after=body_det)
    if not behind_neck:
        g.part(sk, C(EMU["neck"]), C(EMU["neck_d"]), amount=9, soft=.7, after=head_det)
        g.part(cr, C(EMU["head"]), shade_of(EMU["head"], .6), amount=6, soft=.7)
        if bk is not None: g.part(bk, C(EMU["beak"]), C("#2a2426"), amount=6, soft=.6, hi=C(EMU["beak_l"], 160), after=beak_det)
    g.draw(c)
    if hold == "wheat" and bk is not None:
        p = m.mapXY(52, 8); wheat_pulled(c, p.x(), p.y())
    c.restore(); doodle.LIGHT[0] = old

def wheat_ear(c, x, y, s=1.0, ang=-90, stalk=200, col=WHEAT, dark=WHEAT_D):
    """one wheat stalk with its ear: the stalk runs from (x, y) at angle ang (degrees) for `stalk` units; the ear of plump grains with whiskers at its far end"""
    a = math.radians(ang); ex, ey = x + math.cos(a) * stalk * s, y + math.sin(a) * stalk * s
    c.drawLine(x, y, ex, ey, strokep(INK, 9 * s)); c.drawLine(x, y, ex, ey, strokep(C(col), 4.5 * s))
    c.save(); c.translate(ex, ey); c.rotate(ang + 90); c.scale(s, s)
    for k in range(6):
        for sd in (-1, 1):
            gy = -k * 13 - 6; p = oval(sd * 8, gy, 8, 12, sd * 22); c.drawPath(p, strokep(INK, 4)); c.drawPath(p, fillp(C(col))); ink_line(c, [(sd * 10, gy - 8), (sd * 22, gy - 40)], 2.2, C(dark))
    c.drawPath(oval(0, -84, 6, 10), fillp(C(col))); c.restore()

def wheat_pulled(c, x, y, s=1.0, col=WHEAT, dark=WHEAT_D):
    """a wheat ear held at its neck in a beak at (x, y): the ear hangs forward-down, the bent stalk runs from the beak down to the ground at y = 0 in the bird's frame"""
    c.drawPath(smooth([(x, y), (x + 20, -y * .0 + y + 90), (x + 26, 0)], False), strokep(INK, 9)); c.drawPath(smooth([(x, y), (x + 20, y + 90), (x + 26, 0)], False), strokep(C(col), 4.5))
    c.save(); c.translate(x + 4, y + 2); c.rotate(-60); c.scale(s, s)
    for k in range(6):
        for sd in (-1, 1):
            gy = -k * 13 - 6; pp = oval(sd * 8, gy, 8, 12, sd * 22); c.drawPath(pp, strokep(INK, 4)); c.drawPath(pp, fillp(C(col))); ink_line(c, [(sd * 10, gy - 8), (sd * 22, gy - 40)], 2.2, C(dark))
    c.restore()

def flock(c, birds, lw_far=True):
    """draw many emus back to front. birds: list of dicts with x, y (ground), s and any emu() keyword. Smaller (farther) birds get a thicker relative line so they keep the
    background weight (about 4-6 px)."""
    for b in sorted(birds, key=lambda b: b["y"]):
        b = dict(b); x, y, s = b.pop("x"), b.pop("y"), b.pop("s"); b.setdefault("line", max(1.0, min(3.2, .62 / s)) if lw_far else 1.0)
        emu(c, x, y, s, **b)

def flock_spec(x0, x1, y0, y1, n, s_near, s_far, seed=1, poses=("walk", "walk", "walk", "stand", "peck"), face=1, views=("side", "side", "34"), groups=4, spread=1.0):
    """a flock as overlapping groups: n birds clustered in `groups` clumps between x0-x1 and y0 (far) to y1 (near); size from s_far to s_near with depth"""
    r = random.Random(seed); out = []
    cents = [(r.uniform(x0, x1), r.uniform(0, 1)) for _ in range(groups)]
    for i in range(n):
        gx, gt = cents[i % groups]; t = max(0, min(1, gt + r.gauss(0, .14 * spread))); yy = y0 + (y1 - y0) * t ** 1.3; s = s_far + (s_near - s_far) * t ** 1.6
        xx = gx + r.gauss(0, 120 * spread) * (.4 + t)
        out.append(dict(x=xx, y=yy, s=s, view=r.choice(views), face=face if r.random() < .86 else -face, pose=r.choice(poses), step=r.random(), tone=r.uniform(-.5, .5), seed=r.randrange(999)))
    return out

def rabbit(c, x, y, s=1.0, face=1, pose="hop", col="#9c8a76"):
    """a real wild rabbit on four legs: long ears, round body, white scut. pose "hop" (stretched, front paws down) or "sit" """
    old = doodle.LIGHT[0]; doodle.LIGHT[0] = (old[0] * face, old[1]); c.save(); c.translate(x, y); c.scale(s * face, s)
    c.drawPath(oval(0, 4, 90, 12), fillp(C("#2a1a10", 70), 2)); g = Group(); d = hexmix(col, "#20140c", .4)
    if pose == "hop":
        g.part(_taper([(-70, -28), (-96, -6), (-74, -4)], 34, 22), C(hexmix(col, "#000000", .15)), None)
        g.part(smooth([(-90, -50), (-70, -96), (0, -104), (50, -78), (64, -46), (30, -30), (-50, -26)], k=.18), C(col), C(d), amount=16)
        g.part(_taper([(40, -50), (70, -20), (82, -2)], 22, 14), C(col), C(d), amount=6)
        hx, hy = 74, -96
    else:
        g.part(smooth([(-70, -4), (-80, -70), (-30, -112), (30, -96), (44, -40), (30, -4)], k=.2), C(col), C(d), amount=16); hx, hy = 40, -116
        g.part(_taper([(20, -40), (34, -4)], 20, 14), C(col), C(d), amount=6)
    g.part(smooth([(hx - 14, hy - 30), (hx - 34, hy - 96), (hx - 18, hy - 102), (hx + 2, hy - 30)], k=.2), C(col), C(d), amount=6, after=lambda cc: ink_line(cc, [(hx - 12, hy - 40), (hx - 22, hy - 88)], 5, C("#d8a8a0")))
    g.part(oval(hx, hy, 34, 28), C(col), C(d), amount=8)
    g.part(smooth([(hx + 4, hy - 26), (hx + 4, hy - 96), (hx + 22, hy - 98), (hx + 22, hy - 26)], k=.2), C(col), C(d), amount=6)
    g.draw(c); c.drawCircle(hx + 14, hy - 4, 6, fillp(INK)); c.drawCircle(hx + 12, hy - 6, 2, fillp(C("#ffffff"))); c.drawCircle(hx + 32, hy + 6, 4, fillp(C("#5a3a38")))
    tl = oval(-92 if pose == "hop" else -76, -62 if pose == "hop" else -40, 16, 14); c.drawPath(tl, strokep(INK, 6)); c.drawPath(tl, fillp(C("#f4efe4")))
    c.restore(); doodle.LIGHT[0] = old

# ============================================================ PROPS, 1932
def _flip(c, x, y, s, face):
    old = doodle.LIGHT[0]; doodle.LIGHT[0] = (old[0] * face, old[1]); c.save(); c.translate(x, y); c.scale(s * face, s); return old
def _unflip(c, old): c.restore(); doodle.LIGHT[0] = old

def lewis_gun(c, x, y, s=1.0, face=1, ang=0, bipod=True, top=.32, sparkle=False):
    """the Lewis light machine gun, side view: the flat pan (drum) magazine on top, the fat ribbed cooling shroud round the barrel, wooden butt and pistol grip,
    a folding bipod. (x, y) = the pistol grip's top; ang tilts it (negative = muzzle up). top: how much of the drum's upper face shows (0 = edge on)."""
    old = _flip(c, x, y, s, face); c.rotate(ang); g = Group(out=7.5, inn=4)
    if bipod:
        for dx, col in ((-14, "#3a393e"), (14, STEEL)): g.part(_taper([(380, 10), (380 + dx * 3, 120), (370 + dx * 6, 232)], 14, 11), C(col), C(STEEL_D), amount=4)
    g.part(smooth([(-300, -30), (-110, -26), (-60, -18), (-60, 26), (-120, 36), (-300, 74), (-318, 60), (-318, -14)], k=.08), C(WOOD), C(WOOD_D), amount=12, hi=C("#c08a5a", 120),
           after=lambda cc: ink_line(cc, [(-290, 6), (-130, 10)], 3, C(WOOD_D)))
    g.part(smooth([(-70, 18), (-30, 18), (-36, 100), (-60, 104), (-74, 60)], k=.12), C(WOOD), C(WOOD_D), amount=8)
    g.part(rect(-70, -36, 130, 34, 8), C(STEEL), C(STEEL_D), amount=10)
    def shroud_det(cc):
        for k in range(8): xx = 160 + k * 38; ink_line(cc, [(xx, -36), (xx, 40)], 3.2, C(STEEL_D))
        cc.drawRect(skia.Rect.MakeLTRB(130, -30, 470, -18), fillp(C("#8a8a94", 150)))
    g.part(union(rect(124, -46, 470, 48, 18), smooth([(466, -46), (520, -22), (520, 24), (466, 48)], k=.1)), C("#3b3d44"), C(STEEL_D), amount=12, after=shroud_det)
    g.part(rect(516, -10, 586, 10, 5), C(STEEL), C(STEEL_D), amount=4); g.part(rect(574, -18, 590, 18, 4), C(STEEL), None)
    g.part(rect(-6, -72, 16, -34, 3), C(STEEL), None)
    hgt = 30 + 40 * top
    def drum_det(cc):
        for k in range(14): a = math.radians(k * 360 / 14); cc.drawLine(40, -60 - hgt * .5, 40 + math.cos(a) * 112, -60 - hgt * .5 + math.sin(a) * hgt * .45, strokep(C(STEEL_D), 3))
        cc.drawPath(oval(40, -60 - hgt * .5, 30, hgt * .16), fillp(C("#6a6a72")))
    g.part(union(oval(40, -60 - hgt * .5, 124, hgt * .5), rect(-84, -60 - hgt * .5, 164, -46, 6)), C("#55565e"), C(STEEL_D), amount=10, after=drum_det)
    g.draw(c)
    if sparkle: c.drawPath(gags._star4(300, -60, 40, 9), fillp(C("#fffbe0"))); c.drawPath(gags._star4(300, -60, 40, 9), strokep(INK, 3))
    _unflip(c, old)

def ford_truck(c, x, y, s=1.0, face=1, tray=True, gun=False, wheel_turn=0, dust=False, gunner=None, driver=None):
    """a 1930-31 Ford Model AA truck, side view: round headlamps on the fenders, tall radiator shell, louvred bonnet, closed cab, flat drop-side tray, spoked wheels.
    (x, y) = the ground under the rear axle. gun=True: a post on the tray carrying the Lewis gun. gunner / driver: functions(c) drawn in place (in the truck's own units)."""
    old = _flip(c, x, y, s, face); body, bd = "#3e4c40", "#26302a"
    c.drawPath(oval(300, 4, 470, 24), fillp(C("#2a1a10", 80), 3))
    if dust:
        for k, (dx, dy, r) in enumerate(((-150, -40, 70), (-250, -80, 90), (-360, -60, 110), (-480, -110, 120))): c.drawPath(oval(dx, dy, r * 1.2, r * .8), fillp(C("#d9bf94", 170 - k * 30)))
    g = Group(out=8, inn=4.5)
    g.part(rect(-80, -88, 720, -60, 6), C("#2a2a2e"), None)
    if gun:
        g.part(rect(150, -330, 172, -110, 4), C(STEEL), C(STEEL_D), amount=5)
    g.part(smooth([(300, -100), (300, -370), (318, -392), (452, -392), (468, -372), (470, -100)], k=.05), C(body), C(bd), amount=14,
           after=lambda cc: (cc.drawPath(rect(326, -352, 446, -248, 10), fillp(C("#1e2622"))), cc.drawPath(rect(326, -352, 446, -248, 10), strokep(INK, 4)), ink_line(cc, [(318, -236), (318, -112)], 3.4), cc.drawCircle(436, -200, 6, fillp(C("#b9b0a0")))))
    g.part(smooth([(460, -270), (690, -270), (706, -250), (706, -118), (460, -118)], k=.05), C(body), C(bd), amount=12,
           after=lambda cc: [ink_line(cc, [(500 + k * 22, -236), (500 + k * 22, -170)], 4, C(bd)) for k in range(7)])
    g.part(smooth([(690, -292), (726, -292), (736, -270), (736, -104), (690, -104)], k=.08), C("#2c2c30"), None, after=lambda cc: [cc.drawLine(698, -270 + k * 14, 728, -270 + k * 14, strokep(C("#555558"), 3)) for k in range(12)])
    g.part(smooth([(520, -104), (560, -176), (650, -196), (740, -150), (760, -96), (710, -96), (690, -132), (650, -146), (602, -136), (580, -100), (300, -96), (300, -76), (520, -76)], k=.1), C(body), C(bd), amount=10)
    if tray:
        def slats(cc):
            for k in range(1, 3): ink_line(cc, [(-90, -170 + k * 30), (296, -170 + k * 30)], 3.4, C("#6a4a30"))
            for k in range(5): ink_line(cc, [(-60 + k * 80, -176), (-60 + k * 80, -92)], 3, C("#6a4a30"))
        g.part(rect(-100, -180, 300, -90, 4), C("#9a6a42"), C("#6a4a30"), amount=8, after=slats)
    g.part(oval(760, -170, 26, 26), C("#d9d2b8"), C("#8a8370"), amount=5); g.part(rect(740, -150, 752, -110), C("#2c2c30"), None)
    for wx, r in ((40, 80), (640, 76)):
        def wd(cc, wx=wx, r=r):
            cc.drawCircle(wx, -r, r * .62, fillp(C("#7a2e28")))
            for k in range(10): a = math.radians(k * 36 + wheel_turn); cc.drawLine(wx, -r, wx + math.cos(a) * r * .58, -r + math.sin(a) * r * .58, strokep(C("#d9c9a0"), 6))
            cc.drawCircle(wx, -r, r * .16, fillp(C("#d9c9a0"))); cc.drawCircle(wx, -r, r * .16, strokep(INK, 3)); cc.drawCircle(wx, -r, r * .62, strokep(INK, 3.4))
        g.part(oval(wx, -r, r, r), C("#25232a"), C("#111015"), amount=10, after=wd)
    g.part(smooth([(300, -392), (296, -402), (476, -402), (480, -392)], k=.1), C(bd), None)
    g.draw(c)
    if driver: driver(c)
    if gunner: gunner(c)
    if gun: lewis_gun(c, 162, -350, .58, 1, ang=-4, bipod=False)
    _unflip(c, old)

def newsreel_camera(c, x, y, s=1.0, face=1, tripod=True, crank=0):
    """a 1930s hand-crank newsreel camera on a wooden tripod: a wooden box body, a double film magazine on top, a lens turret, a side crank, a viewfinder.
    (x, y) = the ground under the tripod's middle; the camera box sits about 620 units up."""
    old = _flip(c, x, y, s, face); g = Group(out=8, inn=4.5)
    if tripod:
        for (fx, col) in ((-150, "#8a5c3a"), (160, WOOD), (20, "#6a4426")): g.part(_taper([(0, -520), (fx * .5, -260), (fx, 0)], 28, 18), C(col), C(WOOD_D), amount=6)
        g.part(rect(-80, -560, 80, -510, 10), C("#3a3236"), None)
    g.part(union(oval(-60, -790, 86, 86), oval(80, -790, 86, 86), rect(-60, -800, 80, -704)), C("#2e2a2e"), C("#121014"), amount=12, hi=C("#8a8590", 90),
           after=lambda cc: [cc.drawCircle(cx_, -790, 20, fillp(C("#6a6670"))) for cx_ in (-60, 80)])
    def box_det(cc):
        cc.drawPath(rect(-110, -690, 120, -580, 8), strokep(C(WOOD_D), 4)); cc.drawCircle(-20, -634, 8, fillp(C(BRASS))); cc.drawCircle(60, -634, 8, fillp(C(BRASS)))
    g.part(rect(-140, -710, 150, -560, 12), C("#9a6438"), C(WOOD_D), amount=14, hi=C("#d39a62", 110), after=box_det)
    g.part(rect(150, -680, 196, -590, 6), C("#2e2a2e"), None); g.part(oval(214, -650, 22, 36), C("#2e2a2e"), None, after=lambda cc: cc.drawPath(oval(220, -650, 12, 22), fillp(C("#6fa0c8"))))
    g.part(rect(196, -584, 222, -560, 4), C("#2e2a2e"), None); g.part(oval(232, -572, 14, 18), C("#2e2a2e"), None)
    g.part(rect(-100, -740, -30, -710, 4), C("#2e2a2e"), None)
    a = math.radians(crank); ex, ey = 30 + math.cos(a) * 60, -630 + math.sin(a) * 60
    g.part(_taper([(30, -630), (ex, ey)], 12, 10), C("#2e2a2e"), None); g.part(_taper([(ex, ey), (ex - 34, ey + 8)], 18, 16), C(WOOD), None)
    g.draw(c); _unflip(c, old)

def tally_counter(c, x, y, s=1.0, digits="0999", badge=None, rot=0):
    """a brass hand tally counter: a round body, a four-figure window, a thumb plunger on top, a finger ring below. badge: red overlay text ("999+") in the kit's flat UI look."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); g = Group(out=7, inn=4)
    g.part(rect(-16, -112, 16, -70, 6), C("#c9c3b8"), C("#8a8478"), amount=5); g.part(oval(0, -118, 26, 12), C("#c9c3b8"), C("#8a8478"), amount=4)
    g.part(oval(0, 82, 34, 36), C("#b0aaa0"), C("#7a7468"), amount=6)
    def det(cc):
        cc.drawPath(rect(-58, -24, 58, 24, 6), fillp(C("#f6f1e2"))); cc.drawPath(rect(-58, -24, 58, 24, 6), strokep(INK, 4)); f = skia.Font(face("courbd.ttf"), 36)
        for i_, ch in enumerate(digits[-4:]): cc.drawString(ch, -54 + i_ * 28, 13, f, fillp(INK))
        cc.drawPath(oval(-30, -50, 22, 10), fillp(C("#fff3c0", 140)))
    g.part(union(oval(0, 0, 80, 80), oval(0, 70, 22, 22)), C(BRASS), C("#a07a2a"), amount=14, hi=C("#fff0b0", 120), after=det)
    g.part(minus(oval(0, 82, 34, 36), oval(0, 84, 20, 22)), C("#b0aaa0"), C("#7a7468"), amount=6)
    g.draw(c)
    if badge:
        f = skia.Font(face(gags.F_HEAVY), 58); w = f.measureText(badge); p = rect(40, -150, 40 + w + 44, -66, 42); c.drawPath(moved(p, 4, 6), fillp(C("#000000", 90), 3))
        c.drawPath(p, fillp(C("#e2332e"))); c.drawPath(p, strokep(C("#ffffff"), 7)); c.drawString(badge, 62, -88, f, fillp(C("#ffffff")))
    c.restore()

def telegram(c, x, y, s=1.0, rot=0, word=True, seed=1):
    """a 1930s buff telegram envelope: a flap, a red printed 'TELEGRAM' and a small window"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); r = random.Random(seed)
    col = hexmix(BUFF, "#ffffff" if r.random() < .5 else "#c9a868", r.uniform(0, .25)); p = rect(-130, -70, 130, 70, 5)
    c.drawPath(p, strokep(INK, 11)); c.drawPath(p, fillp(C(col)))
    c.drawPath(poly([(-130, -70), (0, 6), (130, -70)], False), strokep(C(BUFF_D), 4)); c.drawPath(minus(p, moved(p, -6, -7)), fillp(C(BUFF_D)))
    if word:
        f = skia.Font(face("ROCKEB.TTF"), 30); w = f.measureText("TELEGRAM"); c.drawString("TELEGRAM", -w / 2, 46, f, fillp(C(TELE_RED)))
    c.drawPath(p, strokep(INK, 4)); c.restore()

# ============================================================ PLACES (drawn tall for 9:16; warm-neutral shadows, light vignettes)
def outback_sky(c, horizon=860, top=SKY_T, bottom=SKY_B, clouds=((240, 300, 1.3, 1), (820, 470, 1.0, 2), (560, 170, .8, 3)), sun=None):
    sky(c, top, bottom, horizon + 40)
    for (x, y, k, sd) in clouds: cloud(c, x, y, k, col="#fffaf0", under="#e8dcc8", seed=sd)
    if sun: glow(c, sun[0], sun[1], 520, "#fff2c8", 150); c.drawCircle(sun[0], sun[1], 54, fillp(C("#fff8e0")))
def scrub_line(c, y, x0=-60, x1=W + 60, h=70, col=SCRUB, seed=3, step=70):
    """far mallee scrub on the horizon: a band of rounded grey-olive clumps with thin pale trunks, darker underneath"""
    r = random.Random(seed); p = rect(x0, y - 6, x1, y + 8)
    x = x0
    while x < x1: hh = h * r.uniform(.5, 1.2); p = union(p, oval(x, y - hh * .55, step * r.uniform(.5, .9), hh * .55)); x += step * r.uniform(.6, 1.0)
    c.drawPath(p, fillp(C(col))); c.save(); c.clipPath(p, doAntiAlias=True); c.drawRect(skia.Rect.MakeLTRB(x0, y - h * .25, x1, y + 10), fillp(dark(col, .8))); c.restore()
    c.drawPath(p, strokep(dark(col, .5), BG * .7))
def mallee(c, x, y, s=1.0, col=SCRUB, seed=1):
    """one mallee gum: several pale, crooked stems from one base, a thin open crown in clumps"""
    r = random.Random(seed); stems = []
    for i in range(4): a = math.radians(-90 + r.uniform(-28, 28)); L = 260 * r.uniform(.8, 1.15) * s; stems.append([(x + r.uniform(-8, 8) * s, y), (x + math.cos(a) * L * .5 + r.uniform(-14, 14) * s, y + math.sin(a) * L * .5), (x + math.cos(a) * L, y + math.sin(a) * L)])
    for st in stems: box(c, _taper(st, 16 * s, 8 * s), "#d8cfc0", dark("#d8cfc0", .5), BG * .7)
    for st in stems:
        ex, ey = st[-1]
        for k in range(3): cl = oval(ex + r.uniform(-50, 50) * s, ey + r.uniform(-40, 10) * s, r.uniform(44, 70) * s, r.uniform(30, 46) * s); box(c, cl, col, dark(col, .5), BG * .7); c.save(); c.clipPath(cl, doAntiAlias=True); c.drawPath(moved(cl, -10 * s, -16 * s), fillp(lite(col, .12))); c.restore()
def paddock(c, y0, y1, col, vp=(540, 700), rows=24, line=None, seed=2, marks=True):
    """a crop or stubble paddock from y0 (far edge) to y1, rows running to the vanishing point, small seed-head marks bigger toward us"""
    vgrad(c, (0, y0, W, y1), hexmix(col, "#f6e8c8", .25), col); ln = line or dark(col, .7); r = random.Random(seed)
    vx, vy = vp
    for i in range(-rows, rows + 1):
        xb = 540 + i * 140; t0 = (y0 - vy) / (y1 - vy) if y1 != vy else 0; x0_ = vx + (xb - vx) * t0
        hand_line(c, x0_, y0, xb, y1, ln, BG * .55, seed=i + seed * 100, wob=.6)
    if marks:
        for k in range(260):
            yy = y0 + (y1 - y0) * r.random() ** .7; t = (yy - y0) / max(1, y1 - y0); xx = r.uniform(-20, W + 20); sz = 4 + 16 * t
            ink_line(c, [(xx - sz * .6, yy), (xx, yy - sz), (xx + sz * .6, yy)], 2 + 3.5 * t, C(dark(col, .74) if k % 3 else lite(col, .25)) if False else (dark(col, .74) if k % 3 else lite(col, .25)))
def wheat_band(c, y, x0=-40, x1=W + 40, h=120, col=WHEAT, seed=4, dens=1.0):
    """a row of standing wheat seen side-on at y (the ground): stalks and ears, a back tone and a front tone"""
    r = random.Random(seed); x = x0; back = dark(col, .82); n = 0
    p = skia.Path(); p.moveTo(x0, y)
    while x < x1: p.lineTo(x, y - h * r.uniform(.8, 1.1)); x += 14 / dens; p.lineTo(x, y - h * r.uniform(.55, .75)); x += 14 / dens
    p.lineTo(x1, y); p.close(); c.drawPath(p, fillp(back)); c.drawPath(p, strokep(dark(col, .5), BG * .6))
    x = x0
    while x < x1:
        hh = h * r.uniform(.6, 1.0); top = y - hh; lean = r.uniform(-12, 12)
        c.drawLine(x, y, x + lean, top, strokep(dark(col, .55), 3)); e = oval(x + lean, top - 10, 7 * h / 120, 18 * h / 120, lean); c.drawPath(e, fillp(C(col))); c.drawPath(e, strokep(dark(col, .5), 2.6))
        x += r.uniform(10, 22) / dens
def fence(c, a, b, n=6, ha=200, hb=60, mesh=True, wires=3, broken=None, post=("#8a6a48", "#5a3e2a"), seed=1):
    """a rabbit-proof fence from a (near, x y of the ground at the first post) to b (far): split timber posts, wire netting on the lower half, plain wires above.
    ha / hb: post height at each end (perspective). broken = (i, sag): the netting between posts i and i+1 is torn and pressed down by `sag` (0..1), post i+1 leans."""
    r = random.Random(seed); pts = []
    for i in range(n + 1):
        t = i / n; tt = t ** 1.0; x = a[0] + (b[0] - a[0]) * tt; y = a[1] + (b[1] - a[1]) * tt; h = ha + (hb - ha) * tt
        lean = 0
        if broken and i == broken[0] + 1: lean = 18 * broken[1]
        pts.append((x, y, h, lean))
    mcol = C("#7d7a76", 210); wcol = "#5d5a58"
    for i in range(n):
        x0, y0, h0, l0 = pts[i]; x1, y1, h1, l1 = pts[i + 1]
        tops = lambda u, f: (x0 + (x1 - x0) * u + (l0 + (l1 - l0) * u) * f, y0 + (y1 - y0) * u - (h0 + (h1 - h0) * u) * f)
        sag = broken[1] if broken and i == broken[0] else 0
        if mesh:
            mh = .5
            q = poly([tops(0, 0), tops(1, 0), tops(1, mh), tops(0, mh)])
            if sag:
                q = poly([tops(0, 0), tops(1, 0), tops(1, mh * .8), (x0 + (x1 - x0) * .65, y0 + (y1 - y0) * .65 - 8), (x0 + (x1 - x0) * .3, y0 + (y1 - y0) * .3 - 12), tops(0, mh * .9)])
            c.save(); c.clipPath(q, doAntiAlias=True); L = math.hypot(x1 - x0, y1 - y0) + h0; st = max(10, h0 * .09)
            k = -L
            while k < L * 2:
                c.drawLine(x0 + k, y0 + 40, x0 + k + h0, y0 - h0, strokep(mcol, max(1.6, h0 / 90))); c.drawLine(x0 + k, y0 - h0, x0 + k + h0, y0 + 40, strokep(mcol, max(1.6, h0 / 90))); k += st
            c.restore()
            if sag:
                for (u, f) in ((.35, 1.0), (.62, .8)): fx, fy = tops(u, mh * f); ink_line(c, [(fx, fy), (fx + r.uniform(-20, 20), fy - h0 * .14), (fx + 10, fy - h0 * .2)], 2.4, C(wcol))
        for w in range(wires):
            f = .62 + w * .14
            if sag and w == 0: c.drawPath(smooth([tops(0, f), ((x0 + x1) / 2, (y0 + y1) / 2 - h0 * .2), tops(1, f * .9)], False), strokep(C(wcol), max(2, h0 / 70))); continue
            c.drawLine(*tops(0, f), *tops(1, f), strokep(C(wcol), max(2, h0 / 70)))
    for (x, y, h, lean) in pts[::-1]:
        w = max(8, h * .09); p = poly([(x - w, y + 3), (x + w, y + 3), (x + w * .8 + lean, y - h), (x - w * .8 + lean, y - h - 4)]); box(c, p, post[0], dark(post[0], .45), max(3, BG * h / 260))
        c.save(); c.clipPath(p, doAntiAlias=True); c.drawRect(skia.Rect.MakeLTRB(x + w * .2 + lean * .5, y - h - 10, x + w * 2, y + 6), fillp(dark(post[0], .75))); c.restore()
    return pts
def windmill(c, x, y, s=1.0):
    """a farm windmill (a Southern Cross style water pump): a lattice tower and a wheel of blades with a tail vane"""
    col = "#6d6a66"
    for sd in (-1, 1): c.drawLine(x + sd * 40 * s, y, x + sd * 6 * s, y - 300 * s, strokep(C(col), 6 * s))
    for k in range(5): yy = y - k * 60 * s; ww = 40 * s * (1 - k / 5.5); c.drawLine(x - ww, yy, x + ww, yy - 60 * s, strokep(C(col), 3 * s)); c.drawLine(x + ww, yy, x - ww, yy - 60 * s, strokep(C(col), 3 * s))
    for k in range(14): a = math.radians(k * 360 / 14); c.drawLine(x, y - 320 * s, x + math.cos(a) * 70 * s, y - 320 * s + math.sin(a) * 70 * s, strokep(C("#8d8a86"), 9 * s))
    c.drawCircle(x, y - 320 * s, 70 * s, strokep(C(col), 3 * s)); c.drawPath(poly([(x + 10 * s, y - 326 * s), (x + 110 * s, y - 350 * s), (x + 110 * s, y - 300 * s)]), fillp(C(col)))
def homestead(c, x, y, s=1.0):
    """a small weatherboard farmhouse with a corrugated iron roof and a verandah"""
    box(c, rect(x, y - 110 * s, x + 220 * s, y), "#e8dcc4", dark("#e8dcc4", .5), BG * .6 * max(s, .6))
    rf = poly([(x - 20 * s, y - 100 * s), (x + 30 * s, y - 170 * s), (x + 190 * s, y - 170 * s), (x + 240 * s, y - 100 * s)]); box(c, rf, "#a8a49c", dark("#a8a49c", .5), BG * .6 * max(s, .6))
    c.save(); c.clipPath(rf, doAntiAlias=True)
    for k in range(20): c.drawLine(x - 20 * s + k * 14 * s, y - 180 * s, x - 20 * s + k * 14 * s, y - 90 * s, strokep(dark("#a8a49c", .8), 2.5 * s))
    c.restore(); c.drawRect(skia.Rect.MakeLTRB(x + 30 * s, y - 70 * s, x + 70 * s, y - 30 * s), fillp(C("#3a3a48"))); c.drawRect(skia.Rect.MakeLTRB(x + 150 * s, y - 70 * s, x + 190 * s, y - 30 * s), fillp(C("#3a3a48")))
    box(c, rect(x + 6 * s, y - 116 * s, x + 214 * s, y - 104 * s), "#8a8680", False)
def stubble_ground(c, y0, y1=H, col=STUBBLE, seed=5, vp=(540, 600)):
    paddock(c, y0, y1, col, vp=vp, rows=18, seed=seed)

def wheat_farm(c, light=(-0.6, -1.0), horizon=800, broken=True):
    """the dry wheat-belt farm, low camera: pale hot sky, far scrub, a windmill and homestead, the crop, and a rabbit-proof fence coming toward us diagonally
    with a torn, flattened gap. Returns anchors: fence posts, the gap, ground lines."""
    _lit(light); outback_sky(c, horizon)
    scrub_line(c, horizon, h=60, seed=7); homestead(c, 700, horizon + 6, .55); windmill(c, 880, horizon + 4, .55)
    paddock(c, horizon, H, WHEAT, vp=(540, horizon - 300), rows=18, seed=3)
    wheat_band(c, horizon + 120, h=70, seed=2)
    wheat_band(c, horizon + 260, h=130, seed=9, dens=.8)
    pts = fence(c, (1200, 1250), (-100, horizon + 70), n=7, ha=380, hb=60, broken=(1, .9) if broken else None)
    def front(cc):
        wheat_band(cc, H + 30, h=300, seed=11, dens=.55)
    return dict(posts=pts, horizon=horizon, front=front, light=light)

def farm_dam(c, light=(0.5, -1.0), horizon=860, water=(540, 1040, 520, 90)):
    """a farm dam in a stubble paddock: an earth dam of red-brown spoil banks, muddy green-brown water with the sky in it, a dead tree, scrub beyond"""
    _lit(light); outback_sky(c, horizon, top="#8fc4e4", bottom="#f6e2bc")
    scrub_line(c, horizon, h=90, seed=4, step=90)
    paddock(c, horizon, H, STUBBLE, vp=(540, horizon - 400), rows=16, seed=6)
    wx, wy, wr, wh = water
    bank = oval(wx, wy, wr + 90, wh + 40); box(c, bank, RED_SOIL, dark(RED_SOIL, .5)); c.save(); c.clipPath(bank, doAntiAlias=True); c.drawRect(skia.Rect.MakeLTRB(0, wy, W, wy + 200), fillp(dark(RED_SOIL, .82))); c.restore()
    wt = oval(wx, wy + 6, wr, wh); c.drawPath(wt, fillp(C("#8b8a6a"))); c.save(); c.clipPath(wt, doAntiAlias=True)
    vgrad(c, (0, wy - wh, W, wy + wh), "#c9d8d2", "#7f7f60")
    for k in range(6): yy = wy - wh * .5 + k * wh * .2; ink_line(c, [(wx - wr * .6 + k * 20, yy), (wx + wr * .5 - k * 30, yy)], 3, C("#e8efe8", 150))
    c.restore(); c.drawPath(wt, strokep(dark(RED_SOIL, .45), BG))
    tx = wx + wr + 20; ty = wy - 10
    box(c, union(_taper([(tx, ty), (tx + 10, ty - 180), (tx - 30, ty - 320)], 40, 14), _taper([(tx + 6, ty - 160), (tx + 90, ty - 260), (tx + 120, ty - 300)], 16, 6), _taper([(tx - 20, ty - 260), (tx - 100, ty - 330)], 12, 5)), "#cfc6b8", dark("#cfc6b8", .45), BG)
    return dict(water=water, horizon=horizon, light=light)

def dirt_track(c, light=(-0.6, -1.0), horizon=900, vp=(860, 900)):
    """a rutted dirt track across the wheat belt: two red-brown wheel ruts that run off toward the horizon on the right, stubble each side, a fence line far off"""
    _lit(light); outback_sky(c, horizon, clouds=((300, 340, 1.4, 5), (840, 560, 1.0, 6)))
    scrub_line(c, horizon, h=56, seed=12)
    paddock(c, horizon, H, STUBBLE, vp=(vp[0], horizon - 400), rows=16, seed=8)
    tr = poly([(vp[0] - 30, horizon), (vp[0] + 30, horizon), (W + 300, 1500), (-300, 1500)]) if False else smooth([(vp[0] - 10, horizon + 2), (vp[0] + 26, horizon + 2), (760, 1120), (380, 1420), (-200, 1760), (-200, 1300), (200, 1170), (600, 1000)], k=.12)
    box(c, tr, SOIL, dark(SOIL, .5)); c.save(); c.clipPath(tr, doAntiAlias=True)
    for off in (-.25, .25):
        c.drawPath(smooth([(vp[0] + 8 + off * 10, horizon + 2), (660 + off * 90, 1080), (300 + off * 200, 1300), (-200, 1520 + off * 300)], False), strokep(dark(SOIL, .72), 30))
    r = random.Random(4)
    for k in range(60): xx = r.uniform(-50, 900); yy = r.uniform(horizon, 1400); c.drawPath(oval(xx, yy, 6 + (yy - horizon) * .02, 3 + (yy - horizon) * .01), fillp(dark(SOIL, .8)))
    c.restore()
    fence(c, (1150, horizon + 150), (vp[0] - 40, horizon + 4), n=8, ha=110, hb=22, mesh=True)
    return dict(horizon=horizon, light=light)

def parliament(c, light=(-0.4, -1.0)):
    """the House of Representatives in the provisional Parliament House, Canberra (1927-88): light silky-oak panelling, a high clerestory, green leather benches
    rising in tiers. Seen from the floor across the chamber, slightly off-centre. Returns the bench rows (y of each seat line, x range) for placing Members."""
    _lit(light); c.drawRect(skia.Rect.MakeWH(W, H), fillp(C(OAK)))
    vgrad(c, (0, 0, W, 520), "#f0e6cf", "#d8c49e")
    for k in range(5): x = 60 + k * 210; box(c, rect(x, 70, x + 150, 380, 6), "#cfe2ea", dark(OAK, .5)); c.drawLine(x + 75, 70, x + 75, 380, strokep(dark(OAK, .5), 6)); c.drawLine(x, 225, x + 150, 225, strokep(dark(OAK, .5), 6)); beam(c, [(x, 380), (x + 150, 380), (x + 260, 1100), (x + 60, 1100)], "#fff4d8", 34, 26)
    c.drawRect(skia.Rect.MakeLTRB(0, 420, W, 1920), fillp(C(OAK)))
    for k in range(12): x = k * 96 + 20; box(c, rect(x, 460, x + 76, 720, 4), lite(OAK, .08), dark(OAK, .5), BG * .7)
    hand_line(c, 0, 440, W, 440, dark(OAK, .45), BG * 1.4)
    rows = []
    for i in range(6):
        y = 760 + i * 150; rows.append(y)
        back = rect(-20, y - 60, W + 20, y + 30, 10); box(c, back, GREEN_LEATHER_D, dark(GREEN_LEATHER_D, .5))
        seat = rect(-20, y + 30, W + 20, y + 80, 10); box(c, seat, GREEN_LEATHER, dark(GREEN_LEATHER, .5))
        for k in range(14): bx = k * 84 - 10 + (i % 2) * 40; ink_line(c, [(bx, y - 50), (bx, y + 26)], 4, dark(GREEN_LEATHER_D, .7))
        box(c, rect(-20, y + 80, W + 20, y + 112), OAK_D, dark(OAK_D, .5))
    return dict(rows=rows, light=light)

def minister_office(c, light=(0.6, -1.0), desk_y=1120):
    """the Minister for Defence's office, seen from a little above: oak panelling, a tall window with the Canberra light, a heavy desk with a green leather top,
    a candlestick telephone, an inkstand, a blotter. Returns the desk top anchors and front()."""
    _lit(light); c.drawRect(skia.Rect.MakeWH(W, H), fillp(C("#8a5c3a")))
    for k in range(6): x = -40 + k * 200; box(c, rect(x, 80, x + 170, 700, 6), "#9a6a44", dark("#8a5c3a", .5), BG * .8)
    window(c, 680, 120, 300, 620, arch=False, frame="#5a3a24", top="#a8d0ea", bottom="#f2ead2")
    beam(c, [(680, 740), (980, 740), (1100, 1500), (520, 1500)], "#fff0cc", 40, 30)
    c.drawRect(skia.Rect.MakeLTRB(0, 760, W, H), fillp(C("#7a3a30")))
    for k in range(10): ink_line(c, [(-40 + k * 130, 760), (-200 + k * 160, H)], 4, C("#6a3028"))
    top = poly([(120, desk_y - 360), (960, desk_y - 360), (1080, desk_y + 120), (0, desk_y + 120)]); box(c, top, "#6a4228", dark("#6a4228", .45), BG * 1.2)
    inset = poly([(190, desk_y - 320), (890, desk_y - 320), (990, desk_y + 80), (90, desk_y + 80)]); box(c, inset, "#4f6e4a", dark("#4f6e4a", .5))
    box(c, rect(0, desk_y + 120, W, desk_y + 230), "#5a361f", dark("#5a361f", .45), BG * 1.2)
    return dict(desk=(120, desk_y - 360, 960, desk_y + 120), light=light)
def candlestick_phone(c, x, y, s=1.0):
    g = Group(out=6.5, inn=3.5); g.part(oval(x, y, 50 * s, 16 * s), C("#2a262c"), None); g.part(rect(x - 10 * s, y - 220 * s, x + 10 * s, y), C("#2a262c"), None)
    g.part(union(oval(x, y - 230 * s, 34 * s, 24 * s), rect(x - 22 * s, y - 236 * s, x + 22 * s, y - 214 * s)), C("#2a262c"), None, hi=C("#ffffff", 70))
    g.part(_taper([(x + 40 * s, y - 120 * s), (x + 48 * s, y - 40 * s)], 22 * s, 30 * s), C("#2a262c"), None); g.draw(c)
    c.drawPath(smooth([(x + 44 * s, y - 30 * s), (x + 90 * s, y + 20 * s), (x + 40 * s, y + 40 * s)], False), strokep(C("#2a262c"), 5 * s))

# ============================================================ BIG CHANGES: each its own full drawing (never the rig bent into it)
def head_of(c, who, x, y, s=1.0, yaw=0, expr="neutral", back=False, rot=0, opt=None, pitch=0, **over):
    """the character's own head (hat, hair, marks) alone, for the drawn poses"""
    hd = dict(CAST[who]("34", 1, **(opt or {}))["head"]); hd.update(EXPR[expr]); hd.update(over); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    draw_head(c, yaw=yaw, pitch=pitch, back=back, **hd); c.restore()
def binoculars(c, x, y, s=1.0, ang=0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); g = Group(out=6.5, inn=3.5)
    for dy in (-20, 20): g.part(union(rect(-50, dy - 17, 30, dy + 17, 8), rect(20, dy - 21, 54, dy + 21, 6)), C("#2e2a2e"), C("#121014"), amount=6, hi=C("#8a8590", 90))
    g.part(rect(-18, -8, 2, 8, 3), C("#4a4650"), None); g.draw(c); c.restore()

def meredith_prone(c, x, y, s=1.0, face=1, look="binoculars", expr="stern"):
    """Major Meredith lying on his stomach in the stubble, propped on his elbows, seen from the side: belly and hips flat on the ground, legs out straight behind,
    boot toes dug in. look "binoculars" (glasses to his eyes) or "counter" (the tally counter held up in the front hand, binoculars on the ground). (x, y) = the ground under his chest."""
    old = _flip(c, x, y, s, face); k = 1.0
    c.drawPath(oval(-380, 6, 620, 30), fillp(C("#2a1a10", 80), 3))
    g = Group()
    g.part(leg_shape((-470, -96), (-700, -64), (-900, -50), 30, False, 1), C(hexmix(KHAKI_L, "#000000", .12)), shade_of(KHAKI_L, .6), amount=10)
    g.part(leg_shape((-470, -110), (-690, -84), (-890, -70), 30, False, 1), C(KHAKI_L), shade_of(KHAKI_L, .6), amount=10)
    for (fx, fy) in ((-930, -60), (-922, -84)): g.part(smooth([(fx + 30, fy + 20), (fx - 10, fy + 30), (fx - 70, fy + 20), (fx - 80, fy - 20), (fx - 40, fy - 36), (fx + 20, fy - 26)], k=.2), C("#6a3e24"), shade_of("#6a3e24", .6), amount=6)
    torso = smooth([(-40, -230), (60, -200), (70, -120), (20, -20), (-200, -6), (-420, -10), (-530, -40), (-560, -110), (-520, -170), (-380, -200), (-180, -226)], k=.16)
    def tdet(cc):
        p = smooth([(-120, -222), (-140, -110), (-180, -14)], False); cc.drawPath(p, strokep(INK, 22)); cc.drawPath(p, strokep(C(LEATHER), 16))
        bl = smooth([(-430, -190), (-440, -100), (-430, -14)], False); cc.drawPath(bl, strokep(INK, 34)); cc.drawPath(bl, strokep(C(LEATHER), 28)); cc.drawPath(rect(-452, -120, -420, -84, 3), fillp(C(BRASS)))
        for xx in (-300, -230): cc.drawPath(rect(xx - 30, -190, xx + 30, -140, 6), strokep(INK, 3.4))
        ink_line(cc, [(-500, -60), (-330, -30), (-140, -30)], 6, SD)
    g.part(torso, C(KHAKI), shade_of(KHAKI, .6), amount=40, soft=.8, after=tdet)
    g.draw(c)
    draw_arm(c, [(-30, -170), (60, -24), (170, -150)], sleeve=hexmix(KHAKI, "#000000", .12), hand="grip", w=58, reach=1.0)
    hd = dict(_meredith("side", 1)["head"]); hd.update(EXPR[expr])
    c.save(); c.translate(110, -250); c.rotate(4); c.scale(.92, .92); draw_head(c, yaw=62, **hd); c.restore()
    if look == "binoculars":
        binoculars(c, 236, -236, 1.0, 4)
        draw_arm(c, [(30, -150), (120, -20), (196, -190)], sleeve=KHAKI, hand="grip", w=58, reach=1.0)
    else:
        binoculars(c, 230, -20, .9, 6); draw_arm(c, [(40, -170), (150, -30), (250, -200)], sleeve=KHAKI, hand=None, w=58, reach=1.0); tally_counter(c, 268, -270, .6, badge=None)
    _unflip(c, old)

def gunner_prone_back(c, x, y, s=1.0, gun=True, hat=True):
    """the gunner lying behind the Lewis gun, seen from behind at ground level: boot soles nearest us at the bottom, legs splayed in a V, a short foreshortened back,
    shoulders hunched with the head sunk between them, both elbows planted out on the ground at head height and the forearms running forward (up the frame) to the gun,
    whose butt is in his right shoulder and whose barrel points up-right into the distance. (x, y) = the centre of his head. Reaches about 1150 px below the head at s = 1."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawPath(smooth([(-560, 1150), (-200, 1000), (420, 1180), (480, 900), (340, 200), (-340, 180), (-480, 700)], k=.2), fillp(C("#2a1a10", 60), 10))
    if gun: lewis_gun(c, 120, -40, .95, 1, ang=-20, top=.8)
    g = Group()
    def legd(cc):
        for k in range(7): yy = 720 + k * 52; cc.drawLine(-700, yy + 40, 700, yy - 40, strokep(shade_of(KHAKI, .5), 7))
    g.part(_taper([(-140, 380), (-280, 700), (-400, 1000)], 190, 170), C(hexmix(KHAKI, "#000000", .1)), shade_of(KHAKI, .6), amount=24, after=legd)
    g.part(_taper([(110, 390), (200, 720), (270, 1020)], 196, 178), C(KHAKI), shade_of(KHAKI, .6), amount=24, after=legd)
    for (bx, by, r) in ((-420, 1060, 1.0), (290, 1080, 1.06)):
        sole = smooth([(bx - 72 * r, by - 74 * r), (bx + 72 * r, by - 80 * r), (bx + 82 * r, by + 40 * r), (bx + 40 * r, by + 112 * r), (bx - 50 * r, by + 112 * r), (bx - 86 * r, by + 30 * r)], k=.2)
        def sdet(cc, bx=bx, by=by, r=r):
            cc.drawPath(rect(bx - 62 * r, by - 62 * r, bx + 64 * r, by - 10 * r, 14 * r), fillp(C("#2a1a14")))
            for i in range(6): cc.drawCircle(bx + (i % 3 - 1) * 36 * r, by + 34 * r + (i // 3) * 34 * r, 8 * r, fillp(C("#6a5a4a")))
        g.part(sole, C("#4a3022"), C("#2a1a14"), amount=12, after=sdet)
    def back_det(cc):
        b_ = smooth([(-250, 330), (-20, 372), (230, 330)], False); cc.drawPath(b_, strokep(INK, 60)); cc.drawPath(b_, strokep(C("#b7a77c"), 48))
        ink_line(cc, [(-10, 110), (-16, 230), (-20, 320)], 6, SD); ink_line(cc, [(-200, 120), (-150, 240)], 6, SD); ink_line(cc, [(190, 110), (140, 230)], 6, SD)
    torso = smooth([(-230, 50), (-60, 30), (90, 30), (250, 60), (270, 200), (230, 400), (-20, 440), (-270, 400), (-300, 210)], k=.16)
    g.part(torso, C(KHAKI), shade_of(KHAKI, .58), amount=60, soft=.8, grad=skia.Color(30, 16, 10, 50), after=back_det)
    g.draw(c)
    g2 = Group()
    for (pts, w) in (([(-220, 90), (-380, 70), (-160, -60)], 92), ([(230, 90), (380, 80), (190, -30)], 92)):
        g2.part(_taper(pts, w, w * .8), C(KHAKI), shade_of(KHAKI, .6), amount=16)
    g2.draw(c)
    for ex in (-380, 380): c.drawPath(oval(ex, 112, 70, 20), fillp(C("#2a1a10", 60), 4))
    draw_hand(c, -150, -70, 70, "grip", False, 1.2); draw_hand(c, 180, -40, -60, "fist", True, 1.2)
    hd = dict(_gunner("back", 1, hat=hat)["head"]); c.save(); c.translate(0, 10); c.rotate(-6); c.scale(1.1, 1.1); draw_head(c, yaw=0, back=True, **hd); c.restore()
    c.restore()

def minister_buried(c, x, y, s=1.0, n=70, seed=3, expr="deadpan", sign=None):
    """Sir George Pearce under a mountain of telegrams at his desk: the pile rises from the desk top far up the frame and tips over him; only the top of his bald
    head and his deadpan eyes show over a ridge of envelopes, and one arm comes out of the pile signing with a pen. (x, y) = the centre of his head."""
    r = random.Random(seed)
    for i in range(n):
        t = i / n; py = y + 340 - t * 1300 + r.uniform(-30, 30); spread = 340 * (1 - t * .55)
        px = x + r.uniform(-spread, spread) + t * t * 260; telegram(c, px, py, s * r.uniform(.8, 1.05), rot=r.uniform(-40, 40) + t * 30, word=r.random() < .6, seed=i)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x - 300, y - 400, x + 300, y + 52 * s)); head_of(c, "pearce", x, y, s, yaw=10, expr=expr); c.restore()
    for i in range(9): telegram(c, x - 300 + i * 75 + r.uniform(-14, 14), y + 100 * s + r.uniform(-14, 14), s * .95, rot=r.uniform(-25, 25), word=i % 2 == 0, seed=100 + i)
    if sign:                                                                # the one arm out of the pile, signing the form on the desk
        hx, hy = sign
        g = Group(); g.part(_taper([(x + 150 * s, y + 120 * s), (hx - 40 * s, hy - 10 * s)], 70 * s, 58 * s), C("#3e3a46"), shade_of("#3e3a46", .6), amount=12); g.draw(c)
        c.drawPath(oval(hx - 30 * s, hy - 6 * s, 30 * s, 34 * s, 70), fillp(C("#f2efe6"))); c.drawPath(oval(hx - 30 * s, hy - 6 * s, 30 * s, 34 * s, 70), strokep(INK, 5 * s))
        c.drawLine(hx + 30 * s, hy - 70 * s, hx + 60 * s, hy + 40 * s, strokep(INK, 16 * s)); c.drawLine(hx + 30 * s, hy - 70 * s, hx + 60 * s, hy + 40 * s, strokep(C("#2a3a5a"), 9 * s))
        draw_hand(c, hx + 10 * s, hy + 30 * s, 160, "grip", False, 1.0 * s)

def prone_side(c, who, x, y, s=1.0, face=1, look="gun", expr="stern", opt=None, eyes=None):
    """any of the uniformed cast lying on his stomach, seen from the side and a little behind: chest and hips flat on the ground, legs straight out behind,
    boot toes dug in, propped on the elbows. look "gun": cheek down on the Lewis gun's butt, both hands on it, the gun on its bipod in front;
    "binoculars": glasses up to the eyes. (x, y) = the ground under his chest. Uses the character's own head, colours and puttees."""
    spec = CAST[who]("side", 1, **(opt or {})); bd = spec["body"]; cl = bd["cloth"]; lg = bd.get("legs") or cl; boots = bd.get("shoes", "#4a3022")   # eyes: "half"/"closed" for a blink
    old = _flip(c, x, y, s, face); c.drawPath(oval(-380, 6, 640, 30), fillp(C("#2a1a10", 80), 3))
    g = Group()
    for (yy, col) in ((-84, hexmix(lg, "#000000", .14)), (-104, lg)):
        g.part(leg_shape((-470, yy - 8), (-700, yy + 22), (-900, yy + 36), 30, False, 1), C(col), shade_of(lg, .6), amount=10,
               after=(lambda cc: [cc.drawLine(-900 + k * 26, 0, -860 + k * 26, -150, strokep(shade_of(lg, .5), 5)) for k in range(7)]) if bd.get("leg_fx") else None)
    for (fx, fy) in ((-930, -48), (-922, -72)): g.part(smooth([(fx + 30, fy + 20), (fx - 10, fy + 30), (fx - 70, fy + 20), (fx - 80, fy - 20), (fx - 40, fy - 36), (fx + 20, fy - 26)], k=.2), C(boots), shade_of(boots, .6), amount=6)
    torso = smooth([(-40, -220), (60, -196), (70, -120), (20, -20), (-200, -6), (-420, -10), (-530, -40), (-560, -110), (-520, -170), (-380, -196), (-180, -220)], k=.16)
    def tdet(cc):
        bl = smooth([(-430, -190), (-440, -100), (-430, -14)], False); cc.drawPath(bl, strokep(INK, 34)); cc.drawPath(bl, strokep(C(LEATHER if who == "meredith" else "#b7a77c"), 28)); cc.drawPath(rect(-452, -120, -420, -84, 3), fillp(C(BRASS)))
        if who == "meredith": p = smooth([(-120, -214), (-140, -110), (-180, -14)], False); cc.drawPath(p, strokep(INK, 22)); cc.drawPath(p, strokep(C(LEATHER), 16))
        for xx in (-300, -230): cc.drawPath(rect(xx - 30, -186, xx + 30, -136, 6), strokep(INK, 3.4))
        ink_line(cc, [(-500, -60), (-330, -30), (-140, -30)], 6, SD)
    g.part(torso, C(cl), shade_of(cl, .6), amount=40, soft=.8, after=tdet); g.draw(c)
    hd = dict(spec["head"]); hd.update(EXPR[expr])
    if eyes: hd["eyes"] = eyes
    if look == "gun":
        draw_arm(c, [(-30, -170), (90, -30), (200, -120)], sleeve=hexmix(cl, "#000000", .12), hand="grip", w=58, reach=1.0)
        lewis_gun(c, 160, -170, 1.0, 1, ang=-5, top=.5)
        c.save(); c.translate(40, -262); c.rotate(10); c.scale(.92, .92); draw_head(c, yaw=58, **hd); c.restore()
        draw_arm(c, [(20, -150), (60, -10), (130, -120)], sleeve=cl, hand="fist", w=58, reach=1.0)
    elif look == "slap":                                                    # the jam: the near hand comes off the grip and slaps the top of the drum, palm flat
        draw_arm(c, [(-30, -170), (90, -30), (200, -120)], sleeve=hexmix(cl, "#000000", .12), hand="grip", w=58, reach=1.0)
        lewis_gun(c, 160, -170, 1.0, 1, ang=-5, top=.5)
        c.save(); c.translate(40, -262); c.rotate(10); c.scale(.92, .92); draw_head(c, yaw=58, **hd); c.restore()
        draw_arm(c, [(20, -150), (120, -150), (196, -268)], sleeve=cl, hand="flat", w=58, reach=1.0, hand_ang=-80)
    elif look == "lowered":                                                 # binoculars lowered to the chin, both hands still on them, looking over the top
        draw_arm(c, [(-30, -170), (60, -24), (150, -90)], sleeve=hexmix(cl, "#000000", .12), hand="grip", w=58, reach=1.0)
        c.save(); c.translate(110, -250); c.rotate(4); c.scale(.92, .92); draw_head(c, yaw=62, **hd); c.restore()
        binoculars(c, 206, -110, 1.0, 30); draw_arm(c, [(30, -150), (110, -10), (176, -80)], sleeve=cl, hand="grip", w=58, reach=1.0)
    else:
        draw_arm(c, [(-30, -170), (60, -24), (170, -150)], sleeve=hexmix(cl, "#000000", .12), hand="grip", w=58, reach=1.0)
        c.save(); c.translate(110, -250); c.rotate(4); c.scale(.92, .92); draw_head(c, yaw=62, **hd); c.restore()
        binoculars(c, 236, -236, 1.0, 4); draw_arm(c, [(30, -150), (120, -20), (196, -190)], sleeve=cl, hand="grip", w=58, reach=1.0)
    _unflip(c, old)

def lewis_drum(c, x, y, s=1.0, rot=0):
    """a spare Lewis pan magazine lying flat: a wide shallow disc with radial ribs and a centre hub"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); g = Group(out=7, inn=4)
    def det(cc):
        for k in range(14): a = math.radians(k * 360 / 14); cc.drawLine(0, -10, math.cos(a) * 118, -10 + math.sin(a) * 34, strokep(C(STEEL_D), 3))
        cc.drawPath(oval(0, -10, 28, 9), fillp(C("#6a6a72")))
    g.part(union(oval(0, 10, 124, 38), oval(0, -10, 124, 38), rect(-124, -10, 124, 10)), C("#55565e"), C(STEEL_D), amount=10, after=det); g.draw(c); c.restore()
def ammo_box(c, x, y, s=1.0):
    """a wooden .303 ammunition box with rope handles, lid open"""
    c.save(); c.translate(x, y); c.scale(s, s); g = Group(out=7, inn=4)
    g.part(poly([(-150, -120), (150, -120), (180, -230), (-120, -230)]), C("#a8784a"), C("#6a4a2a"), amount=8)
    g.part(rect(-160, -120, 160, 40, 6), C("#9a6a3e"), C("#6a4a2a"), amount=14, after=lambda cc: (ink_line(cc, [(-150, -60), (150, -60)], 4, C("#6a4a2a")), cc.drawString(".303", -60, 20, skia.Font(face("STENCIL.TTF"), 54), fillp(C("#3a2a1c")))))
    g.draw(c); c.restore()

def gunner_prone_rear(c, x, y, s=1.0, who="gunner", expr="stern", vp=(220, -360)):
    """THE GUNNER LYING BEHIND THE LEWIS GUN, SEEN FROM LOW BEHIND HIM (camera on the ground between his boots). Its own drawing, not the rig.
    Read order, nearest first: two huge hobnailed boot soles at the bottom (toes dug into the ground, heels up), puttee-wrapped calves running
    up and IN toward the gun (legs converge like the stubble rows), a low hump of seat and webbing belt, a short wide back lying nearly flat,
    elbows planted out on the ground either side, the back of his slouch hat tilted onto the gun, and the gun itself pointing straight into
    the picture: butt in his right shoulder, the round pan magazine on top seen from just above, the ribbed shroud shrinking toward vp,
    bipod legs splayed on the ground ahead. (x, y) = the ground under the middle of his back; vp = where the muzzle points, relative to (x, y)."""
    spec = CAST[who]("back", 1); bd = spec["body"]; cl = bd["cloth"]; lg = bd.get("legs") or cl; boots = bd.get("shoes", "#4a3022")
    c.save(); c.translate(x, y); c.scale(s, s)
    shd = C("#2a1a10", 80)
    c.drawPath(smooth([(-330, 100), (-200, -40), (200, -40), (330, 100), (400, 560), (220, 640), (0, 330), (-240, 640), (-420, 560)], k=.2), fillp(shd, 14))   # his shadow on the ground
    # --- the gun, farthest: bipod, shroud receding to vp, drum on top, butt into the shoulder
    mx, my = vp; bx0, by0 = 120, -130                                                  # receiver (rear of the drum)
    def lerp(t): return (bx0 + (mx - bx0) * t, by0 + (my - by0) * t)
    g = Group(out=7, inn=4)
    for sx in (-1, 1):
        f = lerp(.78); g.part(_taper([(f[0], f[1] + 6), (f[0] + sx * 64, f[1] + 84)], 13, 10), C("#3a393e" if sx < 0 else STEEL), C(STEEL_D), amount=4)
    sh = _taper([lerp(.18), lerp(.92)], 86, 34)
    def sh_det(cc):
        for k in range(7):
            t = .24 + k * .09; p_ = lerp(t); w_ = 43 - 30 * t; cc.drawPath(smooth([(p_[0] - w_, p_[1] - 3), (p_[0], p_[1] + 6), (p_[0] + w_, p_[1] - 3)], False), strokep(C(STEEL_D), 3.4))
        a_, b_ = lerp(.2), lerp(.9); cc.drawLine(a_[0] - 24, a_[1], b_[0] - 10, b_[1], strokep(C("#b8bcc8", 200), 8))
    g.part(sh, C("#3b3d44"), C(STEEL_D), amount=10, after=sh_det)
    m_ = lerp(.96); g.part(oval(m_[0], m_[1], 15, 10), C(STEEL), C(STEEL_D), amount=3, after=lambda cc: cc.drawPath(oval(m_[0], m_[1], 9, 6), fillp(INK)))
    def drum_det(cc):
        for k in range(16): a = math.radians(k * 360 / 16); cc.drawLine(bx0 + 4, by0 - 34, bx0 + 4 + math.cos(a) * 118, by0 - 34 + math.sin(a) * 40, strokep(C(STEEL_D), 3))
        cc.drawPath(oval(bx0 + 4, by0 - 34, 30, 10), fillp(C("#6a6a72"))); cc.drawPath(oval(bx0 + 4, by0 - 34, 30, 10), strokep(INK, 3))
    g.part(union(oval(bx0 + 4, by0 - 34, 124, 44), oval(bx0 + 4, by0 - 14, 124, 44), rect(bx0 - 120, by0 - 34, bx0 + 128, by0 - 14)), C("#55565e"), C(STEEL_D), amount=12, after=drum_det)
    g.part(rect(bx0 - 46, by0 - 6, bx0 + 52, by0 + 70, 12), C(STEEL), C(STEEL_D), amount=8)                          # receiver seen end-on
    g.part(smooth([(bx0 - 44, by0 + 52), (bx0 + 44, by0 + 50), (bx0 + 60, by0 + 150), (bx0 - 30, by0 + 162)], k=.15), C(WOOD), C(WOOD_D), amount=10, hi=C("#c08a5a", 110))  # wooden butt
    g.draw(c)
    # --- forearms running forward to the gun, from the planted elbows
    ga = Group()
    slv = hexmix(cl, "#000000", .1)
    for (e, h) in (((-300, 40), (60, -60)), ((300, 46), (190, -40))): ga.part(_taper([e, ((e[0] + h[0]) / 2, (e[1] + h[1]) / 2 - 14), h], 92, 70), C(slv), shade_of(cl, .6), amount=16)
    ga.draw(c)
    draw_hand(c, 196, -40, -30, "grip", True, 1.0)                                     # right hand on the pistol grip
    # --- the head, from behind, tipped onto the stock
    hd = dict(spec["head"]); hd.update(EXPR[expr]); c.save(); c.translate(-40, -100); c.rotate(14); c.scale(.8, .8); draw_head(c, yaw=-20, back=True, **hd); c.restore()
    # --- upper arms + elbows on the ground, then the back lying nearly flat
    gb = Group()
    for sx in (-1, 1): gb.part(smooth([(sx * 150, -40), (sx * 300, -10), (sx * 352, 50), (sx * 300, 92), (sx * 200, 70), (sx * 120, 20)], k=.2), C(cl), shade_of(cl, .6), amount=18)
    back = smooth([(-250, 10), (-150, -46), (0, -60), (150, -46), (250, 10), (250, 120), (220, 210), (0, 236), (-220, 210), (-250, 120)], k=.2)
    def bdet(cc):
        ink_line(cc, [(0, -50), (4, 60), (0, 170)], 6, SD)                                     # the tunic's back seam
        ink_line(cc, [(-180, -10), (-120, 70)], 6, SD); ink_line(cc, [(180, -10), (120, 70)], 6, SD)
        for sx in (-1, 1): p_ = smooth([(sx * 210, -26), (sx * 80, 80), (sx * 40, 190)], False); cc.drawPath(p_, strokep(INK, 30)); cc.drawPath(p_, strokep(C("#b7a77c"), 22))   # webbing braces
    gb.part(back, C(cl), shade_of(cl, .58), amount=70, soft=.8, grad=skia.Color(30, 16, 10, 50), after=bdet)
    gb.draw(c)
    # --- seat, belt and pouches
    gs = Group()
    seat = smooth([(-230, 180), (0, 200), (230, 180), (250, 280), (180, 350), (0, 330), (-180, 350), (-250, 280)], k=.25)
    def sdet(cc):
        p_ = smooth([(-240, 196), (0, 220), (240, 196)], False); cc.drawPath(p_, strokep(INK, 54)); cc.drawPath(p_, strokep(C("#b7a77c"), 42))
        for xx in (-150, 150): r_ = rect(xx - 44, 186, xx + 44, 262, 10); cc.drawPath(r_, fillp(C("#a8976c"))); cc.drawPath(r_, strokep(INK, 4)); cc.drawLine(xx - 42, 210, xx + 42, 210, strokep(INK, 3))
        ink_line(cc, [(0, 230), (0, 330)], 5, SD)
    gs.part(seat, C(lg), shade_of(lg, .58), amount=40, soft=.8, after=sdet)
    gs.draw(c)
    # --- legs: wide at the boots (near) and narrow at the hips (far), puttees on the calves
    gl = Group()
    for sx in (-1, 1):
        L = [(sx * 140, 310), (sx * 230, 500), (sx * 330, 690)]
        def pdet(cc, sx=sx):
            for k in range(8): yy = 500 + k * 26; xx = sx * (230 + (yy - 500) * .52); w_ = 78 + (yy - 500) * .12; cc.drawLine(xx - w_, yy + 14 * sx, xx + w_, yy - 14 * sx, strokep(shade_of(lg, .5), 6))
        gl.part(_taper(L, 150, 200), C(lg if sx > 0 else hexmix(lg, "#000000", .1)), shade_of(lg, .6), amount=26, after=pdet if bd.get("leg_fx") else None)
    gl.draw(c)
    # --- boot soles toward us: heel up, toe dug into the ground, hobnails
    gt = Group(out=8)
    for sx, rr in ((-1, 1.0), (1, 1.06)):
        bx, by = sx * 340, 760
        sole = smooth([(bx - 80 * rr, by - 90 * rr), (bx + 80 * rr, by - 94 * rr), (bx + 96 * rr, by + 30 * rr), (bx + 70 * rr, by + 130 * rr), (bx - 64 * rr, by + 134 * rr), (bx - 96 * rr, by + 34 * rr)], k=.2)
        def bdt(cc, bx=bx, by=by, rr=rr):
            cc.drawPath(rect(bx - 70 * rr, by - 84 * rr, bx + 70 * rr, by - 14 * rr, 16 * rr), fillp(C("#2a1a14")))
            cc.drawPath(rect(bx - 70 * rr, by - 84 * rr, bx + 70 * rr, by - 14 * rr, 16 * rr), strokep(INK, 4))
            for i in range(9): cc.drawCircle(bx + (i % 3 - 1) * 40 * rr, by + 24 * rr + (i // 3) * 34 * rr, 8 * rr, fillp(C("#8a7a68")))
            for i in range(4): cc.drawCircle(bx + (i % 2 - .5) * 70 * rr, by - 66 * rr + (i // 2) * 34 * rr, 6.5 * rr, fillp(C("#7a6a58")))
        gt.part(sole, C(boots), C("#2a1a14"), amount=12, hi=C("#a07050", 90), after=bdt)
    gt.draw(c)
    c.restore()

# ============================================================ SHOT KIT (2026-12-04, Artist A, for shotlist v2). [A+B] = used by both halves.
CURIOUS = .5                                                            # [A+B] the curious emu's plumage tone, every time it appears: emu(..., tone=CURIOUS)
def curious_emu(c, x, y, s=1.0, **kw):
    """[A+B] the curious emu: the same bird with the lighter plumage (tone +0.5) so it is known in every shot"""
    kw.setdefault("tone", CURIOUS); emu(c, x, y, s, **kw)

CHALK = "#efeadc"
def _chalk_text(c, s, x, y, size, p=1.0, alpha=1.0, seed=1, font="ARLRDBD.TTF", align="l"):
    """chalk lettering: off-white, a little uneven, with the board showing through in specks. p 0..1 writes it left to right (the hand moves across)."""
    if p <= 0 or alpha <= 0: return 0
    f = skia.Font(face(font), size); w = f.measureText(s); x0 = x - w / 2 if align == "c" else x
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x0 - 10, y - size * 1.2, x0 + w * min(1, p) + 4, y + size * .4))
    c.drawString(s, x0 + 2, y + 2, f, fillp(C("#000000", int(60 * alpha))))
    c.drawString(s, x0, y, f, fillp(C(CHALK, int(235 * alpha))))
    r = random.Random(seed); sp = fillp(C("#22302a", int(150 * alpha)))
    for _ in range(int(w * size / 90)): c.drawCircle(x0 + r.uniform(0, w), y - r.uniform(0, size * .8), r.uniform(.8, 2.2) * size / 60, sp)
    c.restore(); return w

def round_board(c, x, y, s=1.0, n="1", line2="- EMUS", wipe_from=None, wipe=1.0, write=1.0, swing=0.0, nail=True):
    """[A+B] the tent-boxing round board of a 1930s country show: a plank board painted dark green-black with a cream painted border, "ROUND" signwritten
    in cream, the round number and the line below in chalk. It hangs from a nail on a loop of cord.
    (x, y) = the nail; in its own units the board is 260 x 160 below a 30 px cord. RR-11 (Critic review 2): "ROUND" must stand 56 px tall on screen, so
    the board is never drawn under 1.6x (s < 1.6 is raised to 1.6: 416 x 256 px, the nail 48 px above it) and "ROUND" fills the top line alone
    (Rockwell 52, cap 36 units = 58 px at 1.6); the chalked number and "- EMUS" share the second line. Keep the nail at least 210 px in from the right edge.
    Text "ROUND 1 - EMUS". wipe_from: the old number being wiped (wipe 0..1 rubs it out with a smear), write 0..1 chalks the new number in.
    swing: degrees the board hangs off true about the nail (the swing in; the kit draws it turned, as vectors)."""
    s = max(s, 1.6)
    c.save(); c.translate(x, y); c.rotate(swing); c.scale(s, s)
    if nail: c.drawPath(oval(0, 0, 8, 8), fillp(C("#3a3430"))); c.drawCircle(-2, -2, 3, fillp(C("#a8a29a")))
    for sx in (-1, 1): ink_line(c, [(0, 2), (sx * 70, 34)], 3.2, C("#6a5a44"))
    bd = rect(-130, 30, 130, 190, 8); c.drawPath(moved(bd, 6, 9), fillp(C("#000000", 70), 3))
    c.drawPath(bd, fillp(C("#cdbf9a"))); inner = rect(-118, 42, 118, 178, 5); c.drawPath(inner, fillp(C("#24302a")))
    for k in range(4): c.drawLine(-118, 70 + k * 34, 118, 70 + k * 34, strokep(C("#1a2420"), 2))           # the planks under the paint
    r = random.Random(3)
    for _ in range(14): yy = r.uniform(48, 172); c.drawLine(-110 + r.uniform(0, 60), yy, -20 + r.uniform(0, 120), yy + r.uniform(-6, 6), strokep(C("#ffffff", 22), r.uniform(6, 14)))   # old chalk ghosts
    c.drawPath(bd, strokep(INK, 4.5)); c.drawPath(inner, strokep(C("#6a5a3a"), 2.5))
    for (px, py) in ((-122, 36), (122, 36), (-122, 184), (122, 184)): c.drawCircle(px, py, 3.2, fillp(C("#6a6058")))
    f = skia.Font(face("ROCKEB.TTF"), 52); rw = f.measureText("ROUND"); rx = -rw / 2
    c.drawString("ROUND", rx + 2.5, 94 + 3, f, fillp(C("#000000", 90))); c.drawString("ROUND", rx, 94, f, fillp(C("#e9d7a4"))); c.drawString("ROUND", rx, 94, f, strokep(C("#8a3a2a"), 1.4))
    nx = -110; ny = 166
    if wipe_from is not None and wipe < 1:
        _chalk_text(c, wipe_from, nx, ny, 66, 1.0, 1 - wipe, seed=7)
        if wipe > 0: c.drawPath(oval(nx + 20, ny - 22, 36 * min(1, wipe * 2), 30), fillp(C("#c9c4b4", int(90 * math.sin(math.pi * wipe)))))    # the smear while the cloth rubs
    if wipe_from is not None and wipe >= 1 and write <= 0: c.drawPath(oval(nx + 20, ny - 22, 30, 24), fillp(C("#c9c4b4", 40)))   # the rubbed patch before the new number
    if wipe_from is None or wipe >= 1: _chalk_text(c, n, nx, ny, 66, write, seed=11)
    _chalk_text(c, line2, nx + 58, ny - 4, 46, 1.0, seed=5)
    c.restore()

# ------------------------------------------------------------ the requisition form [A+B]
FORM_W, FORM_H = 760, 980
FORM_LINES = ("FENCES", "BOUNTY", "MACHINE GUNS")
def form_box(i):
    """[A+B] the tick box of line i on the requisition form, in form units (top-left of the form = 0, 0): (x0, y0, x1, y1)"""
    y = 520 + i * 150; return (70, y - 58, 138, y + 10)
def requisition_form(c, x, y, s=1.0, rot=0.0, ticks=(), stab=0.0, rub=0.0, bounty_tick=0.0, seed=4):
    """[A+B] a 1930s typed government requisition form, cream paper with a printed border: heading REQUISITION, a typed department line,
    three typed lines with tick boxes FENCES / BOUNTY / MACHINE GUNS (cap height 60 px at s = 1).
    (x, y) = the top-left corner; rot degrees. ticks: line indexes ticked in ink.
    stab 0..1: the pen nib has gone through the MACHINE GUNS box and the paper tears open round it (0 = clean, .5 = a split, 1 = a torn flap).
    rub 0..1: the MACHINE GUNS tick (if ticked) rubbed out (an eraser smudge). bounty_tick 0..1: the BOUNTY tick drawn in (the stroke grows)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    pg = rect(0, 0, FORM_W, FORM_H, 6); c.drawPath(moved(pg, 10, 16), fillp(C("#000000", 70), 6)); c.drawPath(pg, fillp(C("#f3ead2")))
    c.save(); c.clipPath(pg); vgrad(c, (0, FORM_H * .6, FORM_W, FORM_H), "#f3ead2", "#e6d9b8"); c.restore()
    c.drawPath(rect(26, 26, FORM_W - 26, FORM_H - 26, 2), strokep(C("#3a4a6a"), 3)); c.drawPath(rect(36, 36, FORM_W - 36, FORM_H - 36, 2), strokep(C("#3a4a6a"), 1.5))
    fh = skia.Font(face("ROCKEB.TTF"), 64); w = fh.measureText("REQUISITION"); c.drawString("REQUISITION", FORM_W / 2 - w / 2, 150, fh, fillp(C("#1e2433")))
    ft = skia.Font(face("courbd.ttf"), 26)
    for i, line in enumerate(("COMMONWEALTH OF AUSTRALIA", "FORM 14B.  STORES REQUIRED:")):
        w = ft.measureText(line); c.drawString(line, FORM_W / 2 - w / 2, 210 + i * 40, ft, fillp(C("#2a2a30")))
    c.drawLine(60, 300, FORM_W - 60, 300, strokep(C("#3a4a6a"), 2.5))
    ft2 = skia.Font(face("courbd.ttf"), 76)                                  # Courier caps: cap height about 0.7 of the size -> 60 px
    for i, line in enumerate(FORM_LINES):
        x0, y0, x1, y1 = form_box(i); c.drawPath(rect(x0, y0, x1, y1, 2), strokep(C("#1e2433"), 5)); c.drawString(line, 170, y1 - 4, ft2, fillp(C("#1e2433")))
        c.drawLine(170, y1 + 14, FORM_W - 60, y1 + 14, strokep(C("#9aa0b0"), 1.5))
    for i in ticks:
        if i == 2 and rub >= 1: continue
        x0, y0, x1, y1 = form_box(i); a = 1 - (rub if i == 2 else 0)
        ink_line(c, [(x0 + 8, y0 + 34), (x0 + 28, y1 - 4), (x1 + 20, y0 - 30)], 9, C("#20304e", int(255 * a)))
    if rub > 0: x0, y0, x1, y1 = form_box(2); c.drawPath(oval((x0 + x1) / 2 + 10, (y0 + y1) / 2 - 8, 70, 50), fillp(C("#d8ccb0", int(170 * min(1, rub * 1.4)))))
    if bounty_tick > 0:
        x0, y0, x1, y1 = form_box(1); pts = [(x0 + 8, y0 + 34), (x0 + 28, y1 - 4), (x1 + 20, y0 - 30)]
        m = skia.PathMeasure(poly(pts, False), False); L = m.getLength(); q = []
        for k in range(21):
            pos, _ = m.getPosTan(L * min(1, bounty_tick) * k / 20); q.append((pos.x(), pos.y()))
        ink_line(c, q, 10, C("#20304e"))
    if stab > 0:                                                            # the tear through the MACHINE GUNS box
        x0, y0, x1, y1 = form_box(2); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; r = random.Random(seed); t = min(1, stab)
        pts = []
        for k in range(14):
            a = math.radians(k * 360 / 14); rr = (14 + 50 * t) * (1 if k % 2 else .55 + r.uniform(0, .2)); pts.append((cx + math.cos(a) * rr * 1.25, cy + math.sin(a) * rr))
        hole = poly(pts); c.drawPath(hole, fillp(C("#5a3e26"))); c.save(); c.clipPath(hole, doAntiAlias=True); c.drawRect(skia.Rect.MakeLTRB(cx - 100, cy - 80, cx + 100, cy), fillp(C("#3e2a1a"))); c.restore()
        c.drawPath(hole, strokep(C("#b8a888"), 3))
        for k in range(0, 14, 2):                                           # torn paper flaps curling up round the hole, lit edge on top
            a = math.radians(k * 360 / 14 + 12); ex, ey = cx + math.cos(a) * (40 + 60 * t), cy + math.sin(a) * (34 + 48 * t)
            fl = poly([(cx + math.cos(a - .25) * 18, cy + math.sin(a - .25) * 16), (ex, ey), (cx + math.cos(a + .25) * 18, cy + math.sin(a + .25) * 16)])
            c.drawPath(moved(fl, 3, 5), fillp(C("#000000", 60))); c.drawPath(fl, fillp(C("#fbf5e4"))); c.drawPath(fl, strokep(C("#8a7a5a"), 2.2))
        for k in range(5):                                                  # the split running out of the hole
            a = math.radians(r.uniform(0, 360)); L_ = (30 + 120 * t) * r.uniform(.5, 1); ink_line(c, [(cx + math.cos(a) * 30, cy + math.sin(a) * 26), (cx + math.cos(a + .2) * L_, cy + math.sin(a + .2) * L_ * .8)], 2.4, C("#5a4a3a"))
    c.drawPath(pg, strokep(C("#8a7a5a"), 3)); c.restore()

def dip_pen(c, x, y, s=1.0, ang=-60, ln=330):
    """[A+B] a black dip pen with a steel nib; (x, y) = the nib tip, ang = the direction from the tip up the holder (degrees)"""
    a = math.radians(ang); ux, uy = math.cos(a), math.sin(a); c.save(); c.translate(x, y); c.scale(s, s)
    nib = poly([(0, 0), (26 * ux - 9 * uy, 26 * uy + 9 * ux), (40 * ux, 40 * uy), (26 * ux + 9 * uy, 26 * uy - 9 * ux)]); c.drawPath(nib, fillp(C("#b8bcc4"))); c.drawPath(nib, strokep(INK, 3))
    ink_line(c, [(4 * ux, 4 * uy), (30 * ux, 30 * uy)], 2, C("#3a3a40"))
    h = _taper([(40 * ux, 40 * uy), (ln * ux, ln * uy)], 18, 22); c.drawPath(h, fillp(C("#1e1c22"))); c.drawPath(h, strokep(INK, 4))
    ink_line(c, [(70 * ux - 5 * uy, 70 * uy + 5 * ux), (ln * .9 * ux - 5 * uy, ln * .9 * uy + 5 * ux)], 3, C("#6a6670"))
    c.restore()

def hand_pen(c, x, y, s=1.0, ang=-60, edge=(1200, 1400), sleeve="#6f88a8", bare=True, layer="all"):
    """[A+B] the farmer's writing hand: forearm in from the frame edge (blue work shirt rolled to the elbow, a brown, bare forearm is NOT used:
    the kit's arms are white like the hands), the hand gripping a dip pen whose nib is at (x, y). ang = the pen's angle up from the nib.
    edge = where the arm comes in (off the frame). Seen from a little above. Returns the wrist point."""
    a = math.radians(ang); ux, uy = math.cos(a), math.sin(a)
    hx, hy = x + ux * 100 * s, y + uy * 100 * s                            # the grip, 120 up the pen
    wx, wy = hx + (ux * 40 - uy * 26) * s, hy + (uy * 40 + ux * 26) * s     # the wrist, behind the grip
    ex, ey = edge; mx, my = (wx * .6 + ex * .4), (wy * .6 + ey * .4)
    g = Group(); g.part(_taper([(ex, ey), (mx, my)], 92 * s, 84 * s), C(sleeve), shade_of(sleeve, .6), amount=18,
                         after=lambda cc: ink_line(cc, [(mx + (ex - mx) * .12 - 50 * s, my + (ey - my) * .12 + 30 * s), (mx + (ex - mx) * .12 + 50 * s, my + (ey - my) * .12 - 30 * s)], 6 * s, shade_of(sleeve, .5)))
    g.part(_taper([(mx, my), (wx, wy)], 64 * s, 54 * s), SKIN, C("#cbc7d5"), amount=12)       # the forearm out of the rolled sleeve, as white as the hands
    g.draw(c)
    c.drawPath(_taper([(mx + (ex - mx) * .02, my + (ey - my) * .02), (mx + (ex - mx) * .14, my + (ey - my) * .14)], 100 * s, 98 * s), fillp(shade_of(sleeve, .8)))   # the roll of the cuff
    c.drawPath(_taper([(mx + (ex - mx) * .02, my + (ey - my) * .02), (mx + (ex - mx) * .14, my + (ey - my) * .14)], 100 * s, 98 * s), strokep(INK, 5 * s))
    hang = math.degrees(math.atan2(y - hy, x - hx)) + 90
    draw_hand(c, hx, hy, hang, "grip", False, 1.0 * s, layer="back")
    dip_pen(c, x, y, s, ang)
    draw_hand(c, hx, hy, hang, "grip", False, 1.0 * s, layer="front")
    return (wx, wy)

# ------------------------------------------------------------ desk map and toy truck [A+B]
def desk_map(c, x0, y0, x1, y1, belt=1.0, seed=2):
    """[A+B] a paper map of south-west Western Australia lying on the minister's desk (in a rectangle; the shot puts it in perspective with c.concat):
    the coast on the left, the sea pale blue, the land buff, the wheat belt a gold crescent inland, a few town dots and railway lines, no words."""
    w, h = x1 - x0, y1 - y0; P = lambda u, v: (x0 + u * w, y0 + v * h)
    pg = rect(x0, y0, x1, y1, 4); c.drawPath(moved(pg, 8, 12), fillp(C("#000000", 70), 5)); c.drawPath(pg, fillp(C("#cfe0e4")))
    c.save(); c.clipPath(pg)
    land = smooth([P(.30, -.1), P(.26, .1), P(.22, .3), P(.18, .5), P(.2, .68), P(.16, .8), P(.24, .9), P(.36, .96), P(.5, 1.1), P(1.1, 1.1), P(1.1, -.1)], k=.16)
    c.drawPath(land, fillp(C("#e8dcbc"))); c.drawPath(land, strokep(C("#6a7a8a"), 3))
    bl = smooth([P(.40, .08), P(.62, .14), P(.74, .4), P(.70, .72), P(.52, .86), P(.40, .76), P(.46, .5), P(.38, .26)], k=.2)
    c.drawPath(bl, fillp(C("#e4b55a", int(140 + 115 * belt)))); c.drawPath(bl, strokep(C("#b8853a"), 2.5))
    r = random.Random(seed)
    for k in range(5): ink_line(c, [P(.24, .2 + k * .14), P(.5 + r.uniform(0, .3), .1 + k * .17)], 2.4, C("#5a4a3a"))
    for k in range(12): u, v = r.uniform(.3, .85), r.uniform(.1, .9); c.drawCircle(*P(u, v), 5, fillp(C("#3a3030")))
    for k in range(6): c.drawLine(*P(0, k / 5), *P(1, k / 5), strokep(C("#8aa0b0", 70), 1.5)); c.drawLine(*P(k / 5, 0), *P(k / 5, 1), strokep(C("#8aa0b0", 70), 1.5))
    c.restore(); c.drawPath(pg, strokep(C("#8a7a5a"), 3))

def toy_truck(c, x, y, s=1.0, face=1):
    """[A+B] a painted tin toy of the Ford truck (red and green, a wind-up key on the side). (x, y) = the ground under its rear wheel; about 330 x 160 at s = 1."""
    old = _flip(c, x, y, s, face); c.drawPath(oval(150, 4, 190, 12), fillp(C("#000000", 80), 3)); g = Group(out=7, inn=4)
    g.part(rect(-30, -80, 120, -38, 6), C("#c8402e"), C("#8a2a20"), amount=6)
    g.part(smooth([(110, -40), (110, -140), (120, -150), (190, -150), (200, -140), (200, -40)], k=.06), C("#3e7a4a"), C("#24502e"), amount=8,
           after=lambda cc: cc.drawPath(rect(126, -132, 182, -96, 5), fillp(C("#cfe0ea"))))
    g.part(smooth([(196, -100), (290, -100), (300, -86), (300, -44), (196, -44)], k=.06), C("#3e7a4a"), C("#24502e"), amount=6)
    for wx in (10, 250): g.part(oval(wx, -24, 26, 26), C("#2a262c"), None, after=lambda cc, wx=wx: cc.drawCircle(wx, -24, 10, fillp(C("#d9c070"))))
    g.part(rect(30, -96, 40, -78, 2), C("#d9c070"), None); g.draw(c)
    c.drawPath(union(oval(35, -104, 14, 8), oval(35, -88, 14, 8)), fillp(C("#d9c070"))); c.drawPath(union(oval(35, -104, 14, 8), oval(35, -88, 14, 8)), strokep(INK, 2.5))
    _unflip(c, old)

# ------------------------------------------------------------ coins and the wheat sack [A+B]
def coin(c, x, y, s=1.0, kind="penny", tilt=1.0, rot=0):
    """[A+B] one 1930s Australian coin seen from above: "penny" (copper, large) or "shilling" (silver, small). tilt < 1 squashes it (seen at an angle)."""
    col, r = (("#b8693a", 42) if kind == "penny" else ("#cfcdc6", 32)); c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s * tilt)
    c.drawPath(oval(4, 7, r, r), fillp(C("#000000", 70))); c.drawPath(oval(0, 0, r, r), fillp(C(col))); c.drawPath(oval(0, 0, r * .78, r * .78), strokep(dark(col, .7), 3))
    c.drawPath(oval(-r * .3, -r * .32, r * .34, r * .2), fillp(C("#ffffff", 90))); c.drawPath(oval(0, 0, r, r), strokep(INK, 4)); c.restore()
def wheat_sack(c, x, y, s=1.0, top=True, open_=True):
    """[A+B] a hessian wheat sack. top=True: seen from above, open, the grain inside. (x, y) = its middle."""
    c.save(); c.translate(x, y); c.scale(s, s); r = random.Random(5)
    if top:
        b = smooth([(-260, -170), (0, -210), (260, -170), (300, 60), (240, 230), (0, 260), (-240, 230), (-300, 60)], k=.2); box(c, b, "#b89a68", dark("#b89a68", .45), 9)
        c.save(); c.clipPath(b, doAntiAlias=True)
        for k in range(-14, 15): c.drawLine(k * 22, -300, k * 22 + 30, 300, strokep(C("#9a7e52", 130), 3)); c.drawLine(-320, k * 22, 320, k * 22 - 20, strokep(C("#9a7e52", 110), 3))
        c.drawPath(moved(b, -30, -40), fillp(C("#d8bf8a", 70))); c.restore()
        if open_:
            m_ = oval(0, 10, 190, 130); box(c, m_, "#6a5030", dark("#6a5030", .5), 6); g_ = oval(0, 22, 172, 112); c.drawPath(g_, fillp(C(WHEAT)))
            c.save(); c.clipPath(g_, doAntiAlias=True)
            for k in range(160): gx, gy = r.uniform(-180, 180), r.uniform(-90, 130); c.drawPath(oval(gx, gy, 7, 4, r.uniform(0, 180)), fillp(C(WHEAT_D if k % 3 else WHEAT_L)))
            c.restore(); c.drawPath(g_, strokep(dark("#6a5030", .5), 4))
    else:
        b = smooth([(-150, 0), (-170, -200), (-120, -330), (-40, -360), (60, -350), (130, -320), (170, -200), (150, 0)], k=.2); box(c, b, "#b89a68", dark("#b89a68", .45), 9)
    c.restore()

# ------------------------------------------------------------ the WHEAT LANDS poster [A+B]
WA_COAST = [(.30, .04), (.62, .02), (.98, .02), (.98, .98), (.62, .98), (.44, .88), (.26, .9), (.14, .84), (.10, .70), (.06, .56), (.12, .44), (.08, .32), (.14, .22), (.22, .12)]
def wheat_poster(c, x0, y0, x1, y1, glow_=0.0):
    """[A+B] the 1919 settlement poster: a painted Western Australia (its outline fills the middle) in lush green and gold, the sun rising behind it,
    WHEAT LANDS lettered across the top, 'FOR RETURNED SOLDIERS' below. glow_ 0..1 brightens the land gold."""
    w, h = x1 - x0, y1 - y0; P = lambda u, v: (x0 + u * w, y0 + v * h)
    pg = rect(x0, y0, x1, y1, 4); c.drawPath(moved(pg, 10, 14), fillp(C("#000000", 80), 5)); box(c, pg, "#f0e2b8", INK, 6)
    c.save(); c.clipPath(rect(x0 + 18, y0 + 18, x1 - 18, y1 - 18)); vgrad(c, (x0, y0, x1, y1), "#7fb4d8", "#f6d890")
    for k in range(12): a = math.radians(-180 + k * 15); c.drawPath(poly([P(.5, .62), (P(.5, .62)[0] + math.cos(a - .05) * w, P(.5, .62)[1] + math.sin(a - .05) * w), (P(.5, .62)[0] + math.cos(a + .05) * w, P(.5, .62)[1] + math.sin(a + .05) * w)]), fillp(C("#fff2c0", 90)))
    c.restore()
    mx0, my0, mx1, my1 = x0 + w * .16, y0 + h * .26, x0 + w * .86, y0 + h * .84
    wa = smooth([(mx0 + u * (mx1 - mx0), my0 + v * (my1 - my0)) for u, v in WA_COAST], k=.12)
    land = hexmix("#6a9a4a", "#f0c040", .35 + .5 * glow_); box(c, wa, land, dark("#6a9a4a", .4), 6)
    c.save(); c.clipPath(wa, doAntiAlias=True)
    bl = smooth([(mx0 + u * (mx1 - mx0), my0 + v * (my1 - my0)) for u, v in ((.2, .45), (.5, .4), (.7, .6), (.6, .9), (.3, .95), (.15, .8))], k=.2)
    c.drawPath(bl, fillp(C(hexmix("#e8b840", "#fff0a0", glow_ * .6)))); r = random.Random(3)
    for k in range(40): u, v = r.uniform(.1, .7), r.uniform(.45, .95); xx, yy = mx0 + u * (mx1 - mx0), my0 + v * (my1 - my0); ink_line(c, [(xx, yy), (xx + 4, yy - 22)], 3, C("#b8853a"))
    c.restore()
    if glow_ > 0: c.drawPath(wa, strokep(C("#fff3b0", int(200 * glow_)), 10))
    s_ = "WHEAT LANDS"; ft = skia.Font(face("ROCKEB.TTF"), 100); ft.setSize(100 * w * .84 / ft.measureText(s_)); tw = ft.measureText(s_); tx = x0 + w / 2 - tw / 2; ty = y0 + h * .2
    c.drawString(s_, tx + 4, ty + 5, ft, fillp(C("#3a1a10"))); c.drawString(s_, tx, ty, ft, fillp(C("#c8302c"))); c.drawString(s_, tx, ty, ft, strokep(C("#fff2d0"), 2))
    fs = skia.Font(face("ROCKB.TTF"), w * .062); s_ = "FOR RETURNED SOLDIERS"; tw = fs.measureText(s_); c.drawString(s_, x0 + w / 2 - tw / 2, y1 - h * .05, fs, fillp(C("#2a2a40")))

def wall_clock(c, x, y, s=1.0, t=10.1):
    """[A+B] a round office wall clock in a dark wooden case; t = the time in hours"""
    c.save(); c.translate(x, y); c.scale(s, s); box(c, oval(0, 0, 80, 80), "#5a3a24", INK, 7); box(c, oval(0, 0, 64, 64), "#f4efe2", INK, 4)
    for k in range(12): a = math.radians(k * 30); c.drawLine(math.cos(a) * 52, math.sin(a) * 52, math.cos(a) * 60, math.sin(a) * 60, strokep(INK, 4))
    for (ang, ln, wd) in ((t / 12 * 360 - 90, 34, 7), ((t % 1) * 360 - 90, 50, 4)): a = math.radians(ang); c.drawLine(0, 0, math.cos(a) * ln, math.sin(a) * ln, strokep(INK, wd))
    c.drawCircle(0, 0, 6, fillp(INK)); c.restore()

# ------------------------------------------------------------ the government counter [A+B] (the only new place)
def govt_counter(c, view="office", era=1919, light=(0.5, -1.0), poster=True):
    """[A+B] a government counter: an oak counter with a raised lip and a brass grille end, a painted office wall behind (1919: sepia-green; 1934 on: dull green-grey),
    a dado rail, a wall clock, a pigeonhole cabinet, and (1919) the WHEAT LANDS poster.
    view "office": three-quarter from the public side (the counter top runs from lower left up to the right); "across": straight across the counter, locked;
    "top": the counter top seen from a little above (oak boards, the grain, the front edge at the bottom); "down": the counter top straight down.
    Returns anchors: counter_y (the near edge of the top on screen), poster (x0, y0, x1, y1), clock, light."""
    _lit(light); wall = "#9aa58a" if era < 1930 else "#8e968a"; wall_d = dark(wall, .55)
    if view in ("top", "down"):
        c.drawRect(skia.Rect.MakeWH(W, H), fillp(C(OAK)))
        r = random.Random(7); n = 6 if view == "top" else 5; bw = W / n
        for k in range(n + 1):
            x = k * bw + (40 if view == "top" else 0); c.drawLine(x, 0, x + (120 if view == "top" else 0), H, strokep(C(OAK_D), 5))
            for j in range(9):
                yy = r.uniform(0, H); xx = x + bw * r.uniform(.2, .8); ink_line(c, [(xx, yy), (xx + 10, yy + 140), (xx - 6, yy + 300)], 3, dark(OAK, .8))
        vgrad(c, (0, 0, W, 300), "#00000000" if False else OAK, OAK) if False else None
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [C("#000000", 60), C("#000000", 0), C("#000000", 50)], [0, .5, 1])))
        return dict(counter_y=H, light=light)
    c.drawRect(skia.Rect.MakeWH(W, H), fillp(C(wall)))
    for k in range(-2, 14): hand_line(c, k * 96, 0, k * 96 + 6, 1000, dark(wall, .82), BG * .45, seed=k)
    c.drawRect(skia.Rect.MakeLTRB(0, 980, W, H), fillp(C("#7a5634"))); hand_line(c, 0, 980, W, 980, wall_d, BG * 1.2)
    box(c, rect(-20, 962, W + 20, 990), "#6a4428", dark("#6a4428", .45), BG * .8)
    for k in range(9): box(c, rect(-30 + k * 130, 1010, 70 + k * 130, 1500), "#83603c", dark("#7a5634", .5), BG * .6)
    out = dict(light=light)
    if poster and era < 1930: out["poster"] = (110, 150, 560, 760)
    cab = (700, 160, 1040, 820) if view == "office" else (720, 180, 1060, 820)
    box(c, rect(*cab, 6), "#7a5634", dark("#7a5634", .45), BG)
    for i in range(5):
        for j in range(4): x0_ = cab[0] + 20 + j * 78; y0_ = cab[1] + 22 + i * 124; box(c, rect(x0_, y0_, x0_ + 64, y0_ + 106, 3), "#3e2818", dark("#3e2818", .5), BG * .5); c.drawRect(skia.Rect.MakeLTRB(x0_ + 6, y0_ + 60, x0_ + 58, y0_ + 104), fillp(C("#efe4c8")))
    wall_clock(c, 610 if view == "office" else 560, 150, .9); out["clock"] = (610, 150)
    if view == "office":
        cy = 1200; top = poly([(-20, cy + 40), (W + 20, cy - 120), (W + 20, cy - 40), (-20, cy + 140)]); box(c, top, OAK, dark(OAK, .45), BG * 1.2)
        c.save(); c.clipPath(top, doAntiAlias=True); [ink_line(c, [(-20, cy + 70 + k * 18), (W + 20, cy - 90 + k * 18)], 3, dark(OAK, .8)) for k in range(4)]; c.restore()
        fr = poly([(-20, cy + 140), (W + 20, cy - 40), (W + 20, H), (-20, H)]); box(c, fr, OAK_D, dark(OAK_D, .45), BG * 1.2)
        for k in range(6): x = 40 + k * 190; hand_line(c, x, cy + 130 - x * .17, x, H, dark(OAK_D, .6), BG * .7, seed=40 + k)
        out["counter_y"] = cy
    else:
        cy = 1160; box(c, rect(-20, cy - 40, W + 20, cy + 30), OAK, dark(OAK, .45), BG * 1.2); box(c, rect(-20, cy + 30, W + 20, H), OAK_D, dark(OAK_D, .45), BG * 1.2)
        for k in range(7): hand_line(c, 20 + k * 170, cy + 40, 20 + k * 170, H, dark(OAK_D, .6), BG * .7, seed=60 + k)
        for x in (60, 1020):                                                    # the brass grille posts
            box(c, rect(x - 12, 560, x + 12, cy - 40), BRASS, dark(BRASS, .45), BG * .7)
        out["counter_y"] = cy
    if out.get("poster"): wheat_poster(c, *out["poster"])
    return out

# ------------------------------------------------------------ a person seen from straight above, shoulders and hat [A] (so a writing hand reads as part of someone)
def top_person(c, x, y, s=1.0, phi=-90.0, shirt="#6f88a8", hat="#7d6248", hair=None):
    """[A] the farmer seen from straight above (over-the-shoulder top-down shots): the slouch hat's brim and crown hiding the head, the shoulders
    in the work shirt under it, a soft shadow. (x, y) = the middle of the shoulders, phi = the way he faces (screen degrees, -90 = up the frame).
    Returns (right_shoulder, left_shoulder) points: start the writing arm (hand_pen edge=...) at the right one."""
    f = math.radians(phi); fx, fy = math.cos(f), math.sin(f); rx, ry = math.cos(f + math.pi / 2), math.sin(f + math.pi / 2)
    P = lambda a, b: (x + (fx * a + rx * b) * s, y + (fy * a + ry * b) * s)       # a = forward, b = to his right
    c.drawPath(smooth([P(-40 + 30, -300 + 40), P(60 + 30, -250 + 40), P(90 + 30, 0 + 40), P(60 + 30, 250 + 40), P(-40 + 30, 300 + 40), P(-130 + 30, 0 + 40)], k=.25), fillp(C("#000000", 60), 10))
    g = Group()
    sh = smooth([P(-30, -270), P(50, -240), P(80, -120), P(80, 120), P(50, 240), P(-30, 270), P(-120, 160), P(-140, 0), P(-120, -160)], k=.25)
    g.part(sh, C(shirt), shade_of(shirt, .6), amount=40, soft=.8,
           after=lambda cc: ink_line(cc, [P(-120, 0), P(-30, 0)], 5 * s, shade_of(shirt, .5)))        # the back seam
    g.draw(c)
    hx, hy = P(30, 0)
    g = Group(); g.part(oval(hx, hy, 190 * s, 180 * s), C(hat), shade_of(hat, .6), amount=26, soft=.8)    # the brim (round from above)
    g.part(oval(hx + fx * 10 * s, hy + fy * 10 * s, 108 * s, 96 * s), C(dark(hat, .2) if False else hat), shade_of(hat, .55), amount=30,
           after=lambda cc: (cc.drawPath(oval(hx + fx * 10 * s, hy + fy * 10 * s, 108 * s, 96 * s), strokep(shade_of(hat, .45), 14 * s)),
                             ink_line(cc, [(hx + fx * 10 * s - fx * 70 * s, hy + fy * 10 * s - fy * 70 * s), (hx + fx * 10 * s + fx * 70 * s, hy + fy * 10 * s + fy * 70 * s)], 5 * s, shade_of(hat, .4))))
    g.draw(c)
    return P(0, 230), P(0, -230)

# ------------------------------------------------------------ the Lewis gun firing [A+B]: muzzle flash, sparks, smoke puffs, spent brass, recoil
LEWIS_MUZZLE = (590, 0)          # in lewis_gun's own units, from (x, y) = the pistol grip's top, before ang/face/s
LEWIS_PORT = (150, -30)          # the ejection opening on the receiver side
def lewis_point(x, y, s, face, ang, p):
    """a point p of the Lewis gun (its own units) on the picture, for a gun drawn with lewis_gun(c, x, y, s, face, ang)"""
    a = math.radians(ang); px, py = p[0] * math.cos(a) - p[1] * math.sin(a), p[0] * math.sin(a) + p[1] * math.cos(a)
    return x + face * px * s, y + py * s
def fire_frames(bursts, every=3):
    """the frames a round goes off: bursts = [(f0, f1), ...], one round every `every` frames inside each burst"""
    return [f for (a, b) in bursts for f in range(a, b, every)]
def recoil(f, shots, px=3.0):
    """the gun's nudge back (0..px, eased out over 3 frames after each round); the caller moves the gun against its muzzle direction"""
    past = [f - k for k in shots if 0 <= f - k < 3]
    return px * (1 - min(past) / 3.0) ** 2 if past else 0.0
def _flash_shape(k, r, stretch):
    n = (7, 9, 6)[k % 3]; inner = (.38, .3, .45)[k % 3]; rot = (0, 17, 31)[k % 3]; pts = []
    for i in range(n * 2):
        a = math.radians(rot + i * 180 / n); rr = r if i % 2 == 0 else r * inner
        if i % 2 == 0 and i % 4 == 0: rr *= 1.25
        pts.append((math.cos(a) * rr * (stretch if math.cos(a) > 0 else 1.0), math.sin(a) * rr))
    return poly(pts)
_FL = {}
def flash_light(c, x, y, r, col="#ffcf70", a=150):
    """[A+B] the light of a muzzle flash falling on what is near it: a warm radial pool (a kept 256 px gradient image drawn scaled, plain
    source-over: a screen-blend shader cost about 10 ms a call on the CPU)"""
    key = (col, int(a))
    if key not in _FL:
        cc = C(col); sf = skia.Surface(256, 256); cv = sf.getCanvas(); cv.clear(skia.Color(0, 0, 0, 0))
        sh = skia.GradientShader.MakeRadial((128, 128), 128, [skia.ColorSetA(cc, int(a)), skia.ColorSetA(cc, int(a * .4)), skia.ColorSetA(cc, 0)], [0, .45, 1])
        cv.drawCircle(128, 128, 128, skia.Paint(Shader=sh, AntiAlias=True)); _FL[key] = sf.makeImageSnapshot()
    c.drawImageRect(_FL[key], skia.Rect(x - r, y - r, x + r, y + r), skia.SamplingOptions(skia.FilterMode.kLinear))
def _big_flash(c, k, sub):
    """a big cartoon muzzle flash in flash units (muzzle at 0, 0, pointing +x): a 3- or 4-point starburst, orange outer flame with ink line,
    yellow middle, hot white core; k = the round (the shape changes each round), sub = 0 on the round's frame, 1 on the next (smaller)"""
    r = random.Random(k * 17 + 5); fw = r.uniform(150, 180) * (1 if sub == 0 else .78)
    if k % 2 == 0: tips = [(0, fw), (84, fw * .6), (180, fw * .3), (276, fw * .6)]            # four points: forward, up, back, down
    else: tips = [(0, fw * 1.05), (58, fw * .62), (180, fw * .28), (302, fw * .62)]                                  # three points: forward and two forward diagonals
    tw = r.uniform(-8, 8)
    def star(sc, waist):
        pts = []
        for i, (a, l) in enumerate(tips):
            a2 = tips[(i + 1) % len(tips)][0]; a2 = a2 + 360 if a2 <= a else a2
            pts.append((math.cos(math.radians(a + tw)) * l * sc, math.sin(math.radians(a + tw)) * l * sc))
            am = math.radians((a + a2) / 2 + tw); pts.append((math.cos(am) * waist * sc, math.sin(am) * waist * sc))
        return poly(pts)
    def ball(sc):                                                          # the fireball body: a jagged lobed blob round the muzzle
        pts = []
        for i in range(22):
            an = i / 22 * 2 * math.pi; rr_ = (74 if i % 2 == 0 else 54) * sc * (1 + .14 * math.sin(i * 2.3 + k))
            pts.append((40 * sc + math.cos(an) * rr_ * 1.15, math.sin(an) * rr_))
        return poly(pts)
    flash_light(c, 40, 0, 210, "#ffe3a0", 200)                             # a shader pool (glow() costs 16 ms a call)
    for sc, col in ((1.0, "#ff7a1a"), (.72, "#ffc226"), (.44, "#fff3b0")):
        o = union(star(sc, 34), ball(sc)); c.drawPath(o, fillp(C(col)))
        if sc == 1.0: c.drawPath(o, strokep(INK, 5))
    c.drawPath(oval(30, 0, 24, 18), fillp(C("#fffef6")))
def gunfire(c, f, shots, mx, my, s=1.0, ang=0.0, face=1, port=None, smoke=True, brass=True, seed=3, big=False):
    """big=True (the lead's note: the firing must read as gunshots): the starburst flash (about 230 px across at s 1.25), a warm light pool of
    radius 300*s round the muzzle, thick spark streaks flying forward for 6 frames after each round, big grey smoke drifting back over the gun,
    larger brass. Without big: the small star below."""
    if big: return _gunfire_big(c, f, shots, mx, my, s, ang, face, port, smoke, brass, seed)
    """[A+B] everything a firing gun shows, drawn round its muzzle (mx, my) pointing ang degrees (face -1 = to the left):
    on a round's frame and the next one a muzzle flash star (three drawn shapes, changing each round: never a full-screen flash, it stays a small
    local shape), short sparks forward, then smoke puffs that drift up and away and fade over 40 frames, and the spent brass cases flying out of
    the side opening `port` in an arc and turning. shots = fire_frames(...). No flash after the last round."""
    a = math.radians(ang); dx, dy = math.cos(a) * face, math.sin(a)
    r = random.Random(seed)
    if smoke:
        for k in shots:
            age = f - k
            if not 0 <= age < 40: continue
            rr = random.Random(k * 7 + seed); t = age / 40.0
            px = mx + dx * (30 + age * 2.2) * s + rr.uniform(-12, 12) * s; py = my + dy * (30 + age * 2.2) * s - age * 1.6 * s + rr.uniform(-8, 8) * s
            rad = (22 + age * 2.0) * s; al = int(150 * (1 - t) ** 1.5)
            c.drawPath(oval(px, py, rad, rad * .85), fillp(C("#efe8dc", al)))
            c.drawPath(oval(px - rad * .25, py - rad * .2, rad * .55, rad * .45), fillp(C("#ffffff", int(al * .6))))
    if brass and port is not None:
        for k in shots:
            age = f - k
            if not 0 <= age < 22: continue
            rr = random.Random(k * 13 + seed); vx = (-3.2 - rr.uniform(0, 2.5)) * face; vy = -9 - rr.uniform(0, 4)
            bx = port[0] + vx * age * s; by = port[1] + (vy * age + .75 * age * age) * s
            c.save(); c.translate(bx, by); c.rotate(age * 37 + rr.uniform(0, 90))
            cs = rect(-12 * s, -4.5 * s, 12 * s, 4.5 * s, 2 * s); c.drawPath(cs, fillp(C("#d9a43a"))); c.drawPath(cs, strokep(C("#6a4a14"), 2.2 * s))
            c.drawPath(rect(-12 * s, -4.5 * s, -6 * s, 4.5 * s, 1.5 * s), fillp(C("#f4d27a"))); c.restore()
    on = [k for k in shots if 0 <= f - k < 2]
    if on:
        k = on[-1]; idx = shots.index(k); st_ = 1.0 if f == k else .7
        c.save(); c.translate(mx, my); c.rotate(math.degrees(math.atan2(dy, dx))); c.scale(s * st_, s * st_)
        outer = _flash_shape(idx, 70, 1.9); inner = _flash_shape(idx + 1, 34, 1.7)
        glow(c, 30, 0, 110, "#ffd98a", 120)
        c.drawPath(outer, fillp(C("#ffb43a"))); c.drawPath(outer, strokep(INK, 4)); c.drawPath(inner, fillp(C("#fff6cc")))
        rr = random.Random(k)
        for j in range(5):                                                  # sparks
            aa = math.radians(rr.uniform(-35, 35)); l0, l1 = rr.uniform(70, 110), rr.uniform(130, 190)
            c.drawLine(math.cos(aa) * l0, math.sin(aa) * l0, math.cos(aa) * l1, math.sin(aa) * l1, strokep(C("#ffe9a0"), 4))
        c.restore()

def _gunfire_big(c, f, shots, mx, my, s, ang, face, port, smoke, brass, seed):
    a = math.radians(ang); dx, dy = math.cos(a) * face, math.sin(a)
    if smoke:                                                               # smoke: drifts back over the gun and up, swelling, for 32 frames; the 5 newest puffs only
        live = [k for k in shots if 0 <= f - k < 32][-5:]                   # (translucent fill is about 100 ns a pixel here: big old puffs cost tens of ms)
        for k in live:
            age = f - k; rr = random.Random(k * 7 + seed); t = age / 32.0
            px = mx + dx * (40 - age * 3.2) * s + rr.uniform(-20, 20) * s; py = my + dy * 40 * s - age * 2.0 * s + rr.uniform(-10, 10) * s
            rad = (36 + age * 2.6) * s; al = int(185 * (1 - t) ** 1.3)
            c.drawOval(skia.Rect(px - rad, py - rad * .8, px + rad, py + rad * .8), fillp(C("#cfc8bc", al)))
            if age < 16: c.drawOval(skia.Rect(px - rad * .75, py - rad * .6, px + rad * .15, py + rad * .1), fillp(C("#ffffff", int(al * .5))))
    if brass and port is not None:                                          # brass: big bright cases arcing up and back, turning
        for k in shots:
            age = f - k
            if not 0 <= age < 24: continue
            rr = random.Random(k * 13 + seed); vx = (-4 - rr.uniform(0, 3)) * face; vy = -13 - rr.uniform(0, 5)
            bx = port[0] + vx * age * s; by = port[1] + (vy * age + 1.0 * age * age) * s
            c.save(); c.translate(bx, by); c.rotate(age * 41 + rr.uniform(0, 90)); q = 1.7 * s
            cs = rect(-12 * q, -4.8 * q, 12 * q, 4.8 * q, 2 * q); c.drawPath(cs, fillp(C("#e2ac3c"))); c.drawPath(cs, strokep(C("#5a3c0e"), 2.6 * q))
            c.drawPath(rect(-12 * q, -4.8 * q, -6 * q, 4.8 * q, 1.5 * q), fillp(C("#ffe08a"))); c.drawLine(-4 * q, -2 * q, 9 * q, -2 * q, strokep(C("#fff4c8"), 1.6 * q)); c.restore()
    on = [k for k in shots if 0 <= f - k < 2]
    if on:                                                                  # the light the flash throws, under the flame
        flash_light(c, mx + dx * 60 * s, my + dy * 60 * s, 300 * s * (1 if f == on[-1] else .8), "#ffc860", 170 if f == on[-1] else 120)
    for k in shots:                                                         # sparks: thick streaks shot forward, flying for 6 frames
        age = f - k
        if not 0 <= age < 6: continue
        rr = random.Random(k * 29 + seed)
        for j in range(8):
            aa = a + math.radians(rr.uniform(-24, 24)); ux, uy = math.cos(aa) * face, math.sin(aa); v = rr.uniform(55, 85)
            d0 = (70 + v * age) * s; d1 = d0 + rr.uniform(40, 80) * s * (1 - age / 8)
            al = int(255 * (1 - age / 6)); w_ = rr.uniform(5, 9) * s * (1 - age / 9)
            c.drawLine(mx + ux * d0, my + uy * d0 + 1.5 * age * age * s, mx + ux * d1, my + uy * d1 + 1.5 * age * age * s, strokep(C("#ff9a2a", al), w_ + 4 * s))
            c.drawLine(mx + ux * d0, my + uy * d0 + 1.5 * age * age * s, mx + ux * d1, my + uy * d1 + 1.5 * age * age * s, strokep(C("#fff2b0", al), w_))
    if on:
        k = on[-1]; idx = shots.index(k)
        c.save(); c.translate(mx, my); c.rotate(math.degrees(math.atan2(dy, dx))); c.scale(s, s); _big_flash(c, idx, 0 if f == k else 1); c.restore()

# ------------------------------------------------------------ a bird hit [A+B]: cartoon feather burst and red blood puff (house style, flat shapes, ink line)
BLOOD, BLOOD_D = "#d1222c", "#7a0e16"
def hit_burst(c, f, f_hit, x, y, s=1.0, seed=1, dir_=1):
    """a bird struck at (x, y) on frame f_hit: for 30 frames a red cartoon puff (three round blobs that swell then shrink), red droplets flying out
    and falling, and brown feathers spinning out and drifting down. dir_ = the side the shot came from (the burst leans away from it)."""
    age = f - f_hit
    if not 0 <= age < 30: return
    r = random.Random(seed * 31 + f_hit); t = age / 30.0
    sw = .6 + .4 * math.sin(math.pi * min(1.0, age / 14.0)) if age < 14 else max(0.0, 1 - (age - 14) / 16.0) * .6     # big on the hit frame itself
    for k in range(3):
        ox, oy = (r.uniform(-30, 30) + 26 * dir_) * s, r.uniform(-24, 10) * s; rr = (34 + k * 10) * s * sw
        if rr > 1:                                                          # a splat: a lobed blob with pointed splashes round it, not a ball
            pts = []; nsp = 9 + k
            for i in range(nsp * 2):
                an = (i / (nsp * 2)) * 2 * math.pi + k; q = (1.0 + r.uniform(.2, .7) * (1 + .6 * dir_ * math.cos(an))) if i % 2 == 0 else r.uniform(.55, .75)
                pts.append((x + ox + math.cos(an) * rr * q, y + oy + math.sin(an) * rr * q * .9))
            sp_ = poly(pts); al = int(255 * (1 - t * .6))
            c.drawPath(sp_, fillp(C(BLOOD, al))); c.drawPath(sp_, strokep(C(BLOOD_D, al), 3 * s))
            c.drawPath(oval(x + ox - rr * .25, y + oy - rr * .25, rr * .22, rr * .16), fillp(C("#ff8a8a", int(200 * (1 - t)))))
    for k in range(12):                                                     # droplets
        vx = (r.uniform(2, 9) * dir_ + r.uniform(-3, 3)) * s; vy = r.uniform(-10, -3) * s
        dx, dy = vx * age, vy * age + .55 * age * age * s
        if age > 2: c.drawPath(oval(x + dx, y + dy, 7 * s, 8 * s), fillp(C(BLOOD))); c.drawPath(oval(x + dx, y + dy, 7 * s, 8 * s), strokep(C(BLOOD_D), 2 * s))
    for k in range(14):                                                     # feathers
        vx = (r.uniform(-6, 6) + 3 * dir_) * s; vy = r.uniform(-9, -4) * s; sp = r.uniform(-25, 25)
        dx, dy = vx * age * (1 - t * .4) + vx * 6, vy * age + .25 * age * age * s + vy * 4      # they start already flung out of the puff
        c.save(); c.translate(x + dx, y + dy); c.rotate(sp * age + k * 60)
        fe = smooth([(-18 * s, 0), (0, -6 * s), (18 * s, 0), (0, 6 * s)], k=.3); c.drawPath(fe, fillp(C(r.choice(("#6b5638", "#4a3a26", "#8a7250"))))); c.drawPath(fe, strokep(INK, 2 * s))
        c.restore()
def blood_pool(c, x, y, s=1.0, seed=1):
    """a cartoon pool of blood on the ground under a dead bird: a flat red blob with a darker rim and one highlight, a few splashes"""
    r = random.Random(seed); pts = []
    for i in range(14):
        a = i / 14 * 2 * math.pi; rr = r.uniform(.75, 1.15); pts.append((x + math.cos(a) * 150 * s * rr, y + math.sin(a) * 50 * s * rr))
    pl = smooth(pts, k=.3); c.drawPath(pl, fillp(C(BLOOD))); c.drawPath(pl, strokep(C(BLOOD_D), 4 * s))
    c.drawPath(oval(x - 50 * s, y - 14 * s, 40 * s, 10 * s), fillp(C("#ff9a9a", 170)))
    for k in range(4): c.drawPath(oval(x + r.uniform(-220, 220) * s, y + r.uniform(-40, 50) * s, 12 * s, 6 * s), fillp(C(BLOOD)))
