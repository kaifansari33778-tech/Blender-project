"""shots_C.py - Artist C: dog_farmer shots 24-27 (the one bone and the bite, in A's yard), 35 (the bowl, the outgoing half of the match
cut), 36-48 (THE LESSON KITCHEN: the tiffin, the mother and the son) and 49-51 (the moral's return to the yard). The end card stays the
renderer default; A keeps the last frame (52).

Every drawing of a shot is a full finished picture (the place, the figures, the light pass and ONE fixed grade per shot measured on the
reference drawing, the painted colours mixed back inside the key figures, the per-channel black level of the ref drawing) kept in
build/cache_C/ (key: dog_cast.py + cast_C.py + cc_base_C.py + depthlight.py + the builder's source). Per frame a shot only places kept
pictures inside cutil_C.cam (scenelib.camera + drift) and draws live steam; source tags are screen-fixed, outside the camera.
Drawings swap from the beats (drawing / drawing_b + blend >= .5), falling back to the shot list's beat frames."""
import sys, os, math
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_C as C
import cutil_C as U
import dog_cast as DC
from cast_C import D, Plane, form, ellipse, spline, poly, rast, mix, Mask, K
from placeholder import shots_for as _stubs

W, H = 1080, 1920
LF = C.LFILL
RIM_AM = "#ffd8a0"        # morning window rim
RIM_CO = "#c8d8ff"        # cool rim (pre-dawn, night, overcast windows)
RIM_ST = "#ffb060"        # stove / cabinet strip

def HS(**kw):
    d = dict(eyes="open", lid=.12, brows="calm", mouth="flat", look=(0, 0)); d.update(kw)
    if d["eyes"] == "half": d["eyes"] = "open"; d["lid"] = max(d.get("lid", 0), .5)
    return d

def lerp(a, b, t): return a + (b - a) * t
def lp(a, b, t): return tuple(lerp(x, y, t) for x, y in zip(a, b))

_KP = {}
def kitchen(cam, tod, **kw):
    """the lesson kitchen for a camera and light state: painted once per process, copied per use"""
    k = (cam, tod, tuple(sorted(kw.items())))
    if k not in _KP: _KP[k] = C.KITCHEN.paint(cam, tod, **kw)
    d = _KP[k]
    return dict(d, bg=d["bg"].copy(), counter=d["counter"].copy(), table=d["table"].copy())

def occl_of(*planes, k=None):
    a = np.zeros((H, W), np.float32)
    for i, p in enumerate(planes): a = np.maximum(a, p.a * (1 if k is None else k[i]))
    return np.clip(cv2.GaussianBlur(a, (0, 0), 6), 0, 1)

def soft_rim(pl, d, col, w=12, k=.7):
    D.silhouette_rim(pl, d, col, width=w, k=k)

BK_BOX = (60, 230, 1020, 1690)   # the black point measured where the push shows (the vignetted edges are cropped away), band rows left out
KGRADE = (.03, 1.15)    # fixed grade for the bright kitchen: the median fit lifts the black to .2-.3 there (murky)

def states(name, build, grid, deps, ref, median=40.0, keep=.5, v=2, fixed=KGRADE, bk_box=None):
    return U.step_states(name, build, grid, deps=tuple(deps) + (kitchen, C.KITCHEN.paint), v=v, median=median, ref=ref, keep=keep, deep=True, fixed=fixed,
                         bk_box=bk_box)

def steam(c, f, x, y, s=1.0, seed=0, a=.35, h=240, n=3, warm=(1, .97, .9)):
    """live curls of steam rising from (x, y)"""
    pt = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeCap=skia.Paint.kRound_Cap)
    pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6 * s))
    for k in range(n):
        ph = seed + k * 2.1; pa = skia.Path()
        rise = ((f * .9 * s + k * 37) % (h * .5))
        pa.moveTo(x + (k - (n - 1) / 2) * 18 * s, y - rise * .2)
        for i in range(1, 10):
            t = i / 9; yy = y - h * s * t - rise * .2
            xx = x + (k - (n - 1) / 2) * 18 * s + 30 * s * math.sin(f * .06 + ph + t * 4.5) * t
            pa.lineTo(xx, yy)
        pt.setStrokeWidth((10 + 6 * k) * s); pt.setColor4f(skia.Color4f(warm[0], warm[1], warm[2], a * (1 - k * .2)))
        c.drawPath(pa, pt)

def drawing_on(st, aid, names, frame, f):
    """latched: once the landing frame is reached the new drawing holds on every frame (an overshoot key dipping under .5 popped
    the old drawing back for one frame at 3995 and 4070 - critic MOT-01)"""
    return U.latched(st, aid, names, frame, f)

def tag(c, st, f):
    for ov in st["shot"].get("overlays", []) or []:
        if ov.get("kind") == "source_tag": U.source_tag(c, st, f, ov["id"])

def bl(st, aid, f, starts=()):
    return U.blink(st, aid, f, starts)


# ============================================================================================== THE LOCKED TABLE (37, 41, 42, 43)
# KT_TABLE: the son big at the table front-left (chest-up, three-quarter front-right), the mother smaller behind the counter right
# (three-quarter front-left), the window behind her; the tiffin crosses between them on the table (y 1000-1180).
SX, SY, SR = 330, 640, 190          # the son's head
MX, MY, MR = 812, 468, 102          # the mother's head

def _son_table(sp, pl, L, rd, look, pitch=6, yaw=26, hunch=0.0, hdx=0.0, hdy=0.0):
    return C.son(sp, SX, SY, SR, yaw, pitch, look, L, rd, rimc=RIM_AM, ink=12, hunch=hunch, head_dx=hdx, head_dy=hdy)

def table_build(morning=1, son="base", mom="slide", tif=("tiers1", (700, 1235)), empty=None, blink=False, mblink=False, cool_band=False):
    """one drawing of the locked table. son: base | reach | phone_up | nod | take | palm_out | palm_full | slide1..3;
    mom: slide | smile | watch | fade | hold | place | flat; tif: (kind, (x, ybase)); empty: (x, ybase) of yesterday's empty tiffin"""
    cool = {1: 0.0, 2: .35, 3: .7, 4: 1.0}[morning]
    kp = kitchen("KT_TABLE", "morning", cool=cool)
    bg, cnt, tab = kp["bg"], kp["counter"], kp["table"]
    src = kp["src"]
    mid = Plane(); sonp = Plane(); fr = Plane(); mfr = Plane()
    # --- the mother behind the counter
    rdm = C.rim_dir(MX, MY, src)
    msp = {"slide": HS(eyes="happy", mouth="smile", brows="up"), "smile": HS(eyes="happy", mouth="smile", brows="up"),
           "watch": HS(lid=.2, mouth="smile", look=(-.6, .3)), "fade": HS(lid=.4, mouth="flat", brows="sad", look=(-.6, .4)),
           "hold": HS(lid=.15, mouth="smile", look=(-.7, .2)), "place": HS(lid=.25, mouth="smile", look=(-.6, .6)),
           "flat": HS(lid=.55, mouth="flat", brows="calm", look=(-.5, .9))}[mom]
    if mblink: msp = dict(msp, eyes="closed")
    mpitch = {"flat": 14, "place": 10, "fade": 8}.get(mom, 2)
    mo = C.mother(mid, MX, MY, MR, -28, mpitch, msp, LF, rdm, rimc=RIM_AM, ink=10, bottom=4.2)
    # her near arm (screen left) reaches toward the son's side of the table, or rests on the counter
    hrm = MR * .3
    if mom in ("slide",):
        C.arm(mfr, "mother", mo["sh_l"], (tif[1][0] + 70, tif[1][1] - 150), LF, rdm, MR, rimc=RIM_AM, ink=10, bend=-.3, roll=.55)
    elif mom == "hold":          # the full tiffin held at her chest, over the counter
        C.arm(mid, "mother", mo["sh_l"], (MX - 82, MY + 300), LF, rdm, MR, rimc=RIM_AM, ink=10, bend=-.4, roll=.55)
        C.arm(mid, "mother", mo["sh_r"], (MX + 52, MY + 305), LF, rdm, MR, rimc=RIM_AM, ink=10, bend=.4, roll=.55)
        C.tiffin(mid, MX - 15, MY + 372, 104, 4, LF, rdm, rimc=RIM_AM, ink=6)
        C.ball(mid, MX - 82, MY + 300, MR * .3, LF, rdm); C.ball(mid, MX + 52, MY + 305, MR * .3, LF, rdm)
    elif mom == "place":
        C.arm(mfr, "mother", mo["sh_l"], (tif[1][0] + 50, tif[1][1] - 150), LF, rdm, MR, rimc=RIM_AM, ink=10, bend=-.25, roll=.55)
    else:
        C.arm(mid, "mother", mo["sh_l"], (MX - 120, MY + 340), LF, rdm, MR, rimc=RIM_AM, ink=10, bend=-.35, roll=.55)
    soft_rim(mid, (.3, -1), RIM_AM, 9, .6)
    # --- the son
    rds = C.rim_dir(SX, SY, src)
    hr = SR * .3
    ssp = {"base": HS(lid=.1, brows="up", mouth="smile", look=(.6, .5)), "reach": HS(eyes="wide", brows="raised", mouth="open", look=(.5, .8)),
           "phone_up": HS(lid=.3, mouth="flat", look=(-.4, .5)), "nod": HS(eyes="happy", mouth="smile", brows="up"),
           "take": HS(lid=.45, mouth="flat", look=(-.4, .7)), "palm_out": HS(lid=.45, mouth="flat", look=(-.4, .7)),
           "palm_full": HS(lid=.45, mouth="flat", look=(-.4, .7)), "slide1": HS(lid=.45, mouth="flat", look=(-.4, .7)),
           "slide2": HS(lid=.45, mouth="flat", look=(-.4, .7)), "slide3": HS(lid=.45, mouth="flat", look=(-.4, .7))}[son]
    if blink: ssp = dict(ssp, eyes="closed")
    pitch = {"nod": 12, "base": 4, "reach": 8}.get(son, 14)
    so = C.son(sonp, SX, SY, SR, 26, pitch, ssp, LF, rds, rimc=RIM_AM, ink=12)
    phone_at = None
    if son == "base":        # the phone held low in his near hand, eyes on the tiffin coming
        C.arm(fr, "son", so["sh_l"], (SX - 40, 1130), LF, rds, SR, rimc=RIM_AM, bend=.3)
        phone_at = (SX - 40, 1075, 70, -8, False)
        C.arm(fr, "son", so["sh_r"], (SX + 200, 1180), LF, rds, SR, rimc=RIM_AM, bend=-.3)
    elif son == "reach":     # phone face down, both hands to the tiffin
        phone_at = (150, 1215, 80, 70, True)
        tx, ty = tif[1]
        C.arm(fr, "son", so["sh_l"], (tx - 85, ty - 70), LF, rds, SR, rimc=RIM_AM, bend=.25)
        C.arm(fr, "son", so["sh_r"], (tx + 80, ty - 80), LF, rds, SR, rimc=RIM_AM, bend=-.2)
    elif son in ("phone_up", "nod", "take", "palm_out", "palm_full", "slide1", "slide2", "slide3"):
        ph = (SX - 70, 1060)
        C.arm(fr, "son", so["sh_l"], (ph[0], ph[1] + 60), LF, rds, SR, rimc=RIM_AM, bend=.45)
        phone_at = (ph[0], ph[1], 82, -14, False)
        if son in ("phone_up", "nod"):
            C.arm(fr, "son", so["sh_r"], (SX + 190, 1180), LF, rds, SR, rimc=RIM_AM, bend=-.3)
        elif son == "take":
            C.arm(fr, "son", so["sh_r"], (tif[1][0] - 5, tif[1][1] - 300), LF, rds, SR, rimc=RIM_AM, bend=-.25)
        elif son in ("palm_out", "palm_full"):
            C.arm(fr, "son", so["sh_r"], (700, 935), LF, rds, SR, rimc=RIM_AM, bend=-.12)
        else:                    # the free hand pushes yesterday's empty tiffin back toward her, eyes on the phone
            C.arm(fr, "son", so["sh_r"], (empty[0] - 66, empty[1] - 70), LF, rds, SR, rimc=RIM_AM, bend=-.25)
    soft_rim(sonp, (.6, -1), RIM_AM, 12, .7)
    # --- props on the table / in hands
    pr = Plane()
    if empty is not None:
        C.tiffin(pr, empty[0], empty[1], 118, 3, LF, C.rim_dir(empty[0], empty[1], src), rimc=RIM_AM, ink=5, dark=.1)
    kind, (tx, ty) = tif
    if kind:
        n = int(kind[-1])
        w = 160 if n == 1 else 120
        C.tiffin(pr, tx, ty, w, n, LF, C.rim_dir(tx, ty, src), rimc=RIM_AM, ink=6)
    if phone_at:
        x, y, w, a, down = phone_at
        C.phone(pr, x, y, w, a, LF, rds, face_down=down)
    # the hands go over the tiffin and the phone (a hand holds, the prop sinks into the ball)
    hands = Plane()
    if son in ("base",):
        C.ball(hands, SX - 40, 1130, hr, LF, rds); C.ball(hands, SX + 200, 1180, hr, LF, rds)
    elif son == "reach":
        C.ball(hands, tif[1][0] - 85, tif[1][1] - 70, hr, LF, rds); C.ball(hands, tif[1][0] + 80, tif[1][1] - 80, hr, LF, rds)
    elif son in ("phone_up", "nod", "take", "palm_out", "palm_full") or son.startswith("slide"):
        C.ball(hands, SX - 70, 1120, hr, LF, rds)
    if mom == "slide": C.ball(hands, tif[1][0] + 70, tif[1][1] - 150, MR * .3, LF, rdm)
    if mom == "place": C.ball(hands, tif[1][0] + 50, tif[1][1] - 150, MR * .3, LF, rdm)
    if mom == "hold":
        pass
    if cool_band:           # 43's red EXPECTED: a cool dark field on the table under the caption (critic MIN-02: luma < 60, B >= R)
        tab = tab.copy(); tab.multiply(poly([(-40, 1110), (1120, 1110), (1120, 1580), (-40, 1580)]), (.24, .32, 1.0), alpha=.9, blur=40)
    layers = [(bg, dict(blur=1.6)), (mid, dict(blur=.9)), (cnt, dict(blur=1.0)), (mfr, dict(blur=.6)), (sonp, {}), (tab, {}), (fr, {}), (pr, {}), (hands, {})]
    L = kp["L"]
    return layers, L, occl_of(sonp, mid, fr, k=(1, .7, 1)), np.maximum(np.maximum(sonp.a, mid.a), fr.a)


# ============================================================================================== 36: THE MATCH CUT (KT_SIDE)
def s36_build(son="phone", sharp=False, blink=False):
    """side-on at table height: the mother's ball hand (teal sleeve pushed up) from the right setting the 1-tier tiffin down at the
    match spot (x 420, base y 1040), the window at the LEFT; her face high at the right edge; the son soft at the far end"""
    kp = kitchen("KT_SIDE", "morning"); src = kp["src"]
    bg, cnt, tab = kp["bg"], kp["counter"], kp["table"]
    far = Plane(); mid = Plane(); fr = Plane()
    # the son, far, soft: three-quarter front-right, the phone in his hands
    sx, sy, sr = 200, 630, 120           # larger and near-sharp: a readable second face (critic STAGE-01)
    rds = C.rim_dir(sx, sy, src)
    sp = HS(lid=.45, look=(-.2, .9), mouth="flat") if son == "phone" else HS(brows="raised", look=(.6, -.1), mouth="o", lid=.05)
    if blink: sp = dict(sp, eyes="closed")
    so = C.son(far, sx, sy, sr, 30, 16 if son == "phone" else 2, sp, LF, rds, rimc=RIM_AM, ink=9, bottom=3.4)
    C.arm(far, "son", so["sh_l"], (sx + 20, sy + 250), LF, rds, sr, rimc=RIM_AM, ink=9, bend=.3)
    C.phone(far, sx + 45, sy + 235, 48, 20, LF, rds)
    C.ball(far, sx + 20, sy + 255, sr * .3, LF, rds, ink=8)
    # the mother: face high at the right edge, three-quarter front-left, her arm out to the tiffin
    mx, my, mr = 700, 590, 165           # her whole face inside x 60-960 and clear of the tag row through the 1.07-1.17 push about (420, 900)
    rdm = C.rim_dir(mx, my, src)
    mo = C.mother(mid, mx, my, mr, -38, 10, HS(eyes="happy", mouth="smile", brows="up", look=(-.6, .5)), LF, rdm, rimc=RIM_AM, ink=12, bottom=4.0)
    soft_rim(mid, (-1, -.3), RIM_AM, 12, .8)
    tx, tb, tw = 420, 1060, 250
    top = C.tiffin(fr, tx, tb, tw, 1, LF, C.rim_dir(tx, tb, src), rimc=RIM_AM, ink=8)
    C.arm(fr, "mother", mo["sh_l"], (top[0] + 6, top[1] + 4), LF, rdm, mr, rimc=RIM_AM, ink=12, bend=-.22, roll=.5)
    C.ball(fr, top[0] + 6, top[1] + 4, mr * .3, LF, rdm, ink=10)
    soft_rim(fr, (-1, -.4), RIM_AM, 10, .8)
    flo = Plane()                        # the maroon floor under the table was the frame's darkest red (critic GRADE-01): a neutral shadow over it
    flo.flat(poly([(-40, 1470), (1120, 1470), (1120, 1980), (-40, 1980)]), "#1e2024", alpha=.62, blur=50)
    fb = .8 if sharp else 0.0
    layers = [(bg, dict(blur=3.0 if not sharp else 1.6)), (far, dict(blur=1.6 if not sharp else .5)), (tab, dict(blur=fb)), (flo, {}), (mid, {}),
              (fr, dict(blur=fb))]
    return layers, kp["L"], occl_of(mid, fr, far), np.maximum(mid.a, fr.a)

def _s36():
    g = {"base": dict(), "sharp": dict(sharp=True), "look": dict(son="look", sharp=True)}
    return states("s36", s36_build, g, (s36_build,), "base", keep=.5, v=3, bk_box=BK_BOX)

def shot36(c, f, st):
    S = _s36()
    look = drawing_on(st, "son", ("look_up_curious",), 3750, f)
    t = min(1.0, max(0.0, (f - 3744) / 12.0))
    with U.cam(c, st, drift=(0, -6)):
        if look and f >= 3756: C.put(c, S["look"])
        else:
            C.put(c, S["base"])
            if t > 0: C.put(c, S["sharp"], alpha=U.ease_io(t))
    tag(c, st, f)


# ============================================================================================== 37, 41-43: THE LOCKED TABLE
def _s37():
    g = {"base": dict(morning=1, son="base", mom="slide", tif=("tiers1", (700, 1235))),
         "mid": dict(morning=1, son="base", mom="slide", tif=("tiers1", (610, 1235))),
         "reach": dict(morning=1, son="reach", mom="smile", tif=("tiers1", (520, 1235))),
         "reach_bl": dict(morning=1, son="reach", mom="smile", tif=("tiers1", (520, 1235)), mblink=True)}
    return states("s37", table_build, g, (table_build, _son_table), "base", keep=.5)

def shot37(c, f, st):
    S = _s37()
    reach = drawing_on(st, "son", ("phone_down_reach",), 3885, f)
    key = "reach" if reach else ("mid" if f >= 3862 else "base")
    if key == "reach" and 3905 <= f < 3908: key = "reach_bl"
    with U.cam(c, st, drift=(0, -8)):
        C.put(c, S[key])
    tag(c, st, f)

def _s41():
    g = {"base": dict(morning=2, son="phone_up", mom="slide", tif=("tiers4", (640, 1235))),
         "mid": dict(morning=2, son="phone_up", mom="slide", tif=("tiers4", (560, 1235))),
         "nod": dict(morning=2, son="nod", mom="smile", tif=("tiers4", (560, 1235)))}
    return states("s41", table_build, g, (table_build, _son_table), "base", keep=.5)

def shot41(c, f, st):
    S = _s41()
    nod = drawing_on(st, "son", ("nod_glance_phone",), 4324, f)
    key = "nod" if nod else ("mid" if f >= 4290 else "base")
    with U.cam(c, st, drift=(0, -8)):
        C.put(c, S[key])
    tag(c, st, f)

def _s42():
    g = {"base": dict(morning=3, son="take", mom="watch", tif=("tiers4", (560, 1235))),
         "fade": dict(morning=3, son="take", mom="fade", tif=("tiers4", (560, 1235)))}
    return states("s42", table_build, g, (table_build, _son_table), "base", keep=.5)

def shot42(c, f, st):
    S = _s42()
    fade = drawing_on(st, "mother", ("smile_fade",), 4430, f)
    with U.cam(c, st, drift=(0, -8)):
        C.put(c, S["fade" if fade else "base"])
    tag(c, st, f)

def _s43():
    E0 = (650, 1250); T0 = ("tiers4", (430, 1235))
    g = {"base": dict(morning=4, son="palm_out", mom="hold", tif=("", (0, 0)), empty=E0),
         "place": dict(morning=4, son="palm_full", mom="place", tif=("tiers4", (705, 930)), empty=E0),
         "slide1": dict(morning=4, son="slide1", mom="smile", tif=T0, empty=(E0[0] + 12, E0[1])),
         "slide2": dict(morning=4, son="slide2", mom="smile", tif=T0, empty=(E0[0] + 24, E0[1])),
         "slide3": dict(morning=4, son="slide3", mom="smile", tif=T0, empty=(E0[0] + 34, E0[1])),
         "flat": dict(morning=4, son="slide3", mom="flat", tif=T0, empty=(E0[0] + 34, E0[1]))}
    for k in g: g[k]["cool_band"] = True
    return states("s43", table_build, g, (table_build, _son_table), "base", keep=.5, v=3)

def shot43(c, f, st):
    S = _s43()
    key = "base"
    if drawing_on(st, "mother", ("place_in_palm",), 4493, f): key = "place"
    if drawing_on(st, "son", ("slide_back_no_look",), 4530, f):
        k = f - 4530; key = "slide1" if k < 3 else ("slide2" if k < 6 else "slide3")
    if drawing_on(st, "mother", ("flat_look_down",), 4560, f): key = "flat"
    with U.cam(c, st, drift=(0, -6)):
        C.put(c, S[key])
    tag(c, st, f)


# ============================================================================================== 38: the gift (KT_SON_CLOSE)
def s38_build(pose="open", blink=False):
    """close, slightly low: the son three-quarter front-left, the open tiffin under his chin; 'gift': both ball hands to his cheeks,
    eyes shut in bliss, shoulders up; the mother soft behind at the counter, a small proud smile"""
    kp = kitchen("KT_SON_CLOSE", "morning"); src = kp["src"]
    bg, cnt, tab = kp["bg"], kp["counter"], kp["table"]
    far = Plane(); sonp = Plane(); fr = Plane()
    rdm = C.rim_dir(830, 560, src)
    C.mother(far, 830, 560, 92, -30, 6, HS(eyes="happy", mouth="smile", brows="up"), LF, rdm, rimc=RIM_AM, ink=8, bottom=6)
    hx, hy, r = 500, 690, 205
    rd = C.rim_dir(hx, hy, src)
    if pose == "open":
        sp = HS(eyes="wide", brows="raised", mouth="o", look=(.1, .85), lid=0)
        so = C.son(sonp, hx, hy, r, -22, 10, sp, LF, rd, rimc=RIM_AM, ink=13)
    else:
        sp = HS(eyes="happy", brows="up", mouth="smile", mouth_w=1.3, marks=("blush",))
        so = C.son(sonp, hx, hy, r, -18, -4, sp, LF, rd, rimc=RIM_AM, ink=13, hunch=.7)
    if blink and pose == "open": pass
    soft_rim(sonp, (.5, -1), RIM_AM, 14, .8)
    tx, tb, tw = 470, 1240, 270
    C.tiffin(fr, tx, tb, tw, 1, LF, C.rim_dir(tx, tb, src), rimc=RIM_AM, ink=8, top_open="rice")
    hr = r * .3
    if pose == "open":       # the lid lifted off in his near hand, the far hand steadying the tier
        C.arm(fr, "son", so["sh_r"], (tx + 250, 1010), LF, rd, r, rimc=RIM_AM, bend=-.25)
        lid = spline([(tx + 250 - 120, 990), (tx + 250 - 70, 950), (tx + 250, 940), (tx + 250 + 70, 950), (tx + 250 + 120, 990), (tx + 250, 1010)], t=.8)
        form(fr, lid, C.STEEL, light=LF, shade=C.STEEL_SH, core=.1, grad=.7, spec=(.8, 12), rim=RIM_AM, rim_dir=rd, rim_px=4, ink=8, R=40)
        C.ball(fr, tx + 250, 1010, hr, LF, rd)
        C.arm(fr, "son", so["sh_l"], (tx - 150, 1120), LF, rd, r, rimc=RIM_AM, bend=.25)
    else:                    # both hands fly to his cheeks
        C.arm(fr, "son", so["sh_l"], (hx - r * 1.02, hy + r * .45), LF, rd, r, rimc=RIM_AM, bend=.55)
        C.arm(fr, "son", so["sh_r"], (hx + r * .95, hy + r * .5), LF, rd, r, rimc=RIM_AM, bend=-.55)
    layers = [(bg, dict(blur=3.5)), (far, dict(blur=3.5)), (cnt, dict(blur=2.5)), (sonp, {}), (tab, {}), (fr, {})]
    return layers, kp["L"], occl_of(sonp, fr), np.maximum(sonp.a, fr.a)

def _s38():
    return states("s38", s38_build, {"open": dict(), "bliss": dict(pose="bliss")}, (s38_build,), "bliss", keep=.5, v=3)   # black point measured on bliss (open is the darker drawing)

def shot38(c, f, st):
    S = _s38()
    b = drawing_on(st, "son", ("cheek_hands_bliss",), 3992, f)
    with U.cam(c, st, drift=(0, -10)):
        C.put(c, S["bliss" if b else "open"])
        steam(c, f, 470, 1010, 1.1, seed=3, a=.32, h=420 if b else 300)
    tag(c, st, f)


# ============================================================================================== 39: effort and love (KT_COUNTER)
def s39_build(pose="base", tiers=1, blink=False):
    """the mother chest-up at the counter (teal top, the oatmeal apron, low bun and loose strand); the steel stack in front of her
    grows 1 -> 2 (carrot flowers, a knife squint, tongue at the corner) -> 3 (the heart paratha, set in with both hands, a soft smile)"""
    kp = kitchen("KT_COUNTER", "bright"); src = kp["src"]
    bg, cnt = kp["bg"], kp["counter"]
    mp = Plane(); fr = Plane()
    hx, hy, r = 620, 590, 178
    rd = C.rim_dir(hx, hy, src)
    sp = {"base": HS(eyes="happy", mouth="smile", brows="up"), "squint": HS(eyes="squint", brows="angry", mouth="flat", mouth_w=.6, look=(.3, .8)),
          "heart": HS(eyes="happy", mouth="smile", brows="up", marks=("blush",))}[pose]
    if blink: sp = dict(sp, eyes="closed")
    pitch = {"squint": 16, "heart": 10}.get(pose, 4)
    mo = C.mother(mp, hx, hy, r, -16, pitch, sp, LF, rd, rimc=RIM_AM, ink=13, apron=True)
    if pose == "squint":      # the tongue at the corner of her mouth
        mx, my, mz = K.on_ball(hx, hy, r, -22, -33, -16, pitch)
        form(mp, ellipse(mx - r * .05, my + r * .04, r * .06, r * .045), "#e87a8a", light=LF, shade="#9a3a4a", ink=4, R=5)
    soft_rim(mp, (-.3, -1), RIM_AM, 14, .8)
    # the stack on the worktop (front plane: over her body below the counter top)
    tx, tb, tw = 400, 1065, 210
    n = tiers
    C.tiffin(fr, tx, tb, tw, n, LF, C.rim_dir(tx, tb, src), rimc=RIM_AM, ink=8,
             top_open={1: "rice", 2: "carrot", 3: "heart"}[n], th=tw * .36)
    hr = r * .3
    if pose == "base":
        C.arm(fr, "mother", mo["sh_l"], (tx + 150, 1030), LF, rd, r, rimc=RIM_AM, bend=-.3, roll=.5)
        C.arm(fr, "mother", mo["sh_r"], (hx + 230, 1040), LF, rd, r, rimc=RIM_AM, bend=.3, roll=.5)
    elif pose == "squint":    # the knife over the board with a carrot, her eyes squinting
        bx = 820
        form(fr, poly([(bx - 160, 1010), (bx + 170, 1000), (bx + 190, 1060), (bx - 150, 1072)]), "#c89a5a", light=LF, shade="#6a4a2a", core=None, ink=7, R=10)
        form(fr, spline([(bx - 90, 1005), (bx + 60, 990), (bx + 70, 1010), (bx - 90, 1022)], t=.6), "#f07a22", light=LF, shade="#a8400a", core=.1, ink=5, R=10)
        for k in range(5):
            form(fr, ellipse(bx + 100 + k * 16, 1022 - k * 2, 14, 9), "#f07a22", light=LF, shade="#a8400a", ink=3, R=4)
        C.arm(fr, "mother", mo["sh_r"], (bx + 30, 960), LF, rd, r, rimc=RIM_AM, bend=.35, roll=.5)
        fr.stroke([(bx + 30, 965), (bx + 70, 1000)], 16, 16, "#2a2224", taper=(0, 0))
        fr.flat(poly([(bx + 66, 990), (bx + 190, 990), (bx + 180, 1004), (bx + 70, 1010)]), "#d8dce0"); fr.ink(poly([(bx + 66, 990), (bx + 190, 990), (bx + 180, 1004), (bx + 70, 1010)]), 4)
        C.ball(fr, bx + 30, 960, hr, LF, rd)
        C.arm(fr, "mother", mo["sh_l"], (bx - 100, 1000), LF, rd, r, rimc=RIM_AM, bend=-.3, roll=.5)
    else:                     # both ball hands setting the heart tier on top
        top = tb - tw * .16 - tw * .36 * n
        C.arm(fr, "mother", mo["sh_l"], (tx - tw / 2 - 10, top + 30), LF, rd, r, rimc=RIM_AM, bend=.3, roll=.5)
        C.arm(fr, "mother", mo["sh_r"], (tx + tw / 2 + 10, top + 30), LF, rd, r, rimc=RIM_AM, bend=-.25, roll=.5)
    layers = [(bg, dict(blur=2.0)), (mp, {}), (cnt, {}), (fr, {})]
    return layers, kp["L"], occl_of(mp, fr), mp.a

def _s39():
    g = {"base": dict(), "squint": dict(pose="squint", tiers=2), "heart": dict(pose="heart", tiers=3), "base_bl": dict(blink=True)}
    return states("s39", s39_build, g, (s39_build,), "base", keep=.5)

def shot39(c, f, st):
    S = _s39()
    key = "base"
    if drawing_on(st, "mother", ("knife_squint",), 4068, f): key = "squint"
    if drawing_on(st, "mother", ("heart_soft_smile",), 4122, f): key = "heart"
    if key == "base" and 4052 <= f < 4055: key = "base_bl"
    with U.cam(c, st, drift=(0, -8)):
        C.put(c, S[key])
        steam(c, f, 400, 900 - (36 * 210 / 100) * ({"squint": 1, "heart": 2}.get(key, 0)) * .76, .9, seed=5, a=.28, h=260)
    tag(c, st, f)


# ============================================================================================== 40: asleep at the stove (KT_STOVE)
def s40_build(pose="a"):
    """pre-dawn: the mother at the stove, head drooped, eyes shut, mouth open, one ball hand still stirring (a / b), then jolted awake;
    the clock (ticks only) at about five, the dark blue window; the four-tier tiffin waiting on the counter"""
    kp = kitchen("KT_STOVE", "predawn"); src = kp["src"]
    bg, cnt = kp["bg"], kp["counter"]
    mp = Plane(); fr = Plane()
    hx, hy, r = 560, 610, 182
    rd = C.rim_dir(hx, hy, src)
    awake = pose == "jolt"
    sp = HS(eyes="wide", brows="raised", mouth="o", lid=0) if awake else HS(eyes="closed", mouth="open", brows="sad")
    mo = C.mother(mp, hx, hy, r, -18, -4 if awake else 30, sp, LF, rd, rimc=RIM_CO, ink=13, apron=True, head_dy=0 if awake else 26,
                  head_dx=0 if awake else -14, hunch=0 if awake else .3)
    soft_rim(mp, (.5, -1), RIM_CO, 12, .7)
    # the stove and pot on the worktop in front; her hand stirring with the ladle
    px, pt = 520, 980
    C.stove_pot(fr, px, pt, 260, LF, rd, rimc=RIM_ST, flame=1.0)
    C.tiffin(fr, 900, 1135, 120, 4, LF, C.rim_dir(900, 1135, src), rimc=RIM_CO, ink=6, dark=.2)
    hand = {"a": (px - 40, 900), "b": (px + 60, 910), "jolt": (px + 10, 880)}[pose]
    C.spoon(fr, hand[0], hand[1], px + (hand[0] - px) * .3, pt + 20, LF, rd, w=16)
    C.arm(fr, "mother", mo["sh_r"], hand, LF, rd, r, rimc=RIM_CO, bend=.35 if pose != "b" else .25, roll=.5)
    C.arm(fr, "mother", mo["sh_l"], (hx - 280, 1060), LF, rd, r, rimc=RIM_CO, bend=-.25, roll=.5)
    # the stove's warm light on her front from below
    for pl in (mp, fr):
        pl.add(ellipse(px, pt - 60, 420, 300), "#ff9a50", alpha=.28, blur=90)
    layers = [(bg, dict(blur=1.6)), (mp, {}), (cnt, {}), (fr, {})]
    return layers, kp["L"], occl_of(mp, fr), mp.a

def _s40():
    return states("s40", s40_build, {"a": dict(), "b": dict(pose="b"), "jolt": dict(pose="jolt")}, (s40_build,), "a", median=34, keep=.5)

def shot40(c, f, st):
    S = _s40()
    key = "jolt" if drawing_on(st, "mother", ("jolt_awake_stir",), 4225, f) else ("a" if ((f - 4188) // 12) % 2 == 0 else "b")
    if key == "jolt" and f >= 4240: key = "a" if ((f - 4240) // 14) % 2 == 0 else "b"    # and she stirs on
    if key in ("a", "b") and f >= 4240:
        key = key   # (eyes stay closed again in a/b: she drifts back; the jolt holds 15 f)
    with U.cam(c, st, drift=(0, -6)):
        C.put(c, S[key])
        steam(c, f, 520, 990, 1.0, seed=7, a=.3, h=330, warm=(1, .8, .6))
    tag(c, st, f)


# ============================================================================================== 44: the empty fifth tier (KT_NIGHT_COUNTER)
def s44_build(pose="hold"):
    kp = kitchen("KT_NIGHT_COUNTER", "night"); src = kp["src"]
    bg, cnt = kp["bg"], kp["counter"]
    mp = Plane(); fr = Plane()
    hx, hy, r = 600, 520, 182
    rd = C.rim_dir(hx, hy, src)
    sp = HS(lid=.55, brows="sad", mouth="flat", look=(-.1, .9)) if pose == "hold" else HS(lid=.6, brows="sad", mouth="flat", look=(-.4, .9))
    mo = C.mother(mp, hx, hy, r, -16, 18, sp, LF, rd, rimc=RIM_ST, ink=13, apron=True, hunch=.25)
    soft_rim(mp, (.6, -.6), RIM_ST, 12, .7)
    sx, sb, sw = 330, 1215, 175
    n = 4 if pose == "hold" else 5
    C.tiffin(fr, sx, sb, sw, n, LF, C.rim_dir(sx, sb, src), rimc=RIM_ST, ink=7, top_open="empty" if n == 5 else "dal", th=sw * .34)
    if pose == "hold":       # the empty tier at her chest in both hands, looking into it
        ex, ey, ew = hx - 10, 860, 230
        C.steel_cyl(fr, ex, ey, ew, ew * .34, LF, rd, RIM_ST, ink=7, ry=ew * .2)
        C.inner(fr, ex, ey, ew / 2, ew * .2, "empty", LF, rd)
        C.arm(fr, "mother", mo["sh_l"], (ex - ew / 2 - 14, ey + 50), LF, rd, r, rimc=RIM_ST, bend=.35, roll=.5)
        C.arm(fr, "mother", mo["sh_r"], (ex + ew / 2 + 14, ey + 50), LF, rd, r, rimc=RIM_ST, bend=-.35, roll=.5)
    else:                    # set on the stack; her hands lowering away from it
        top = sb - sw * .16 - sw * .34 * n
        C.arm(fr, "mother", mo["sh_l"], (sx - sw / 2 - 12, top + 60), LF, rd, r, rimc=RIM_ST, bend=.3, roll=.5)
        C.arm(fr, "mother", mo["sh_r"], (sx + sw / 2 + 16, top + 70), LF, rd, r, rimc=RIM_ST, bend=-.2, roll=.5)
    for pl in (mp,):
        pl.add(ellipse(hx - 80, hy + 40, 260, 260), "#ffc890", alpha=.15, blur=60)     # a soft warm fill on her face
    cm = Plane(); bx = (-20, 1240, 460, 1940); cf = rast(poly([(bx[0], bx[1]), (bx[2], bx[1]), (bx[2], bx[3]), (bx[0], bx[3])])).full()
    C.mottle(cm, cf, bx, "#3a5a66", n=22, r=(50, 140), a=.55, seed=44)                 # the cabinet front was one flat dark slab
    pn = poly([(40, 1330), (400, 1330), (400, 1900), (40, 1900)])                        # its door panel: a lit top edge falling to dark, an inset, a knob
    cm.grad(pn, [(0, "#4a6e78"), (.5, "#2c4650"), (1, "#16242c")], (40, 1330), (400, 1900), alpha=.85)
    cm.ink(pn, 5); cm.ink(poly([(80, 1380), (360, 1380), (360, 1850), (80, 1850)]), 3, alpha=.7)
    cm.flat(ellipse(370, 1420, 14, 14), "#b8a888"); cm.ink(ellipse(370, 1420, 14, 14), 3)
    layers = [(bg, dict(blur=1.8)), (mp, {}), (cnt, {}), (cm, dict(blur=3)), (fr, {})]
    return layers, kp["L"], occl_of(mp, fr), mp.a

def _s44():
    return states("s44", s44_build, {"hold": dict(), "set": dict(pose="set")}, (s44_build,), "hold", median=32, keep=.5)

def shot44(c, f, st):
    S = _s44()
    s_ = drawing_on(st, "mother", ("set_empty_on_top",), 4646, f)
    with U.cam(c, st, drift=(0, -6)):
        C.put(c, S["set" if s_ else "hold"])
    tag(c, st, f)


# ============================================================================================== 45: the 80 and the 20 (KT_TIERS_HIGH)
TIERS_ROW = [(150, 900, "rice"), (355, 935, "dal"), (560, 945, "carrot"), (765, 935, "heart"), (965, 900, "empty")]
def s45_build(blink=False):
    kp = kitchen("KT_TIERS_HIGH", "overcast"); src = kp["src"]
    bg, tab = kp["bg"], kp["table"]
    sonp = Plane(); fr = Plane(); hp = Plane()
    hx, hy, r = 540, 420, 124
    rd = C.rim_dir(hx, hy, src)
    sp = HS(eyes="closed" if blink else "open", lid=.55, look=(0, 1), mouth="flat")
    so = C.son(sonp, hx, hy, r, 8, 34, sp, LF, rd, rimc=RIM_CO, ink=10, bottom=3.4)
    soft_rim(sonp, (.4, -1), RIM_CO, 10, .6)
    C.arm(hp, "son", so["sh_l"], (hx - 44, hy + 225), LF, rd, r, rimc=RIM_CO, ink=9, bend=.3)
    C.arm(hp, "son", so["sh_r"], (hx + 54, hy + 230), LF, rd, r, rimc=RIM_CO, ink=9, bend=-.3)
    C.phone(hp, hx + 5, hy + 212, 66, 88, LF, rd)
    C.ball(hp, hx - 44, hy + 225, r * .3, LF, rd, ink=8); C.ball(hp, hx + 54, hy + 230, r * .3, LF, rd, ink=8)
    hp.add(ellipse(hx, hy + 60, 160, 120), "#bcd8f0", alpha=.25, blur=30)
    for k, (x, y, kind) in enumerate(TIERS_ROW):
        C.tier_open(fr, x, y, 190, kind, LF, C.rim_dir(x, y, src), seed=k, rimc=RIM_CO)
    near = Plane()          # the opened tiffin's lids and its carry frame lying on the near table, soft
    rdn = C.rim_dir(540, 1600, src)
    for k in range(5):
        x, y = 250 + k * 14, 1790 - k * 24
        form(near, ellipse(x, y, 150, 56), C.STEEL, light=LF, shade=C.STEEL_SH, core=None, grad=.6, spec=(.7, 10), rim=RIM_CO, rim_dir=rdn, rim_px=4, ink=7, R=30)
        near.ink(ellipse(x, y - 4, 128, 46), 3, alpha=.5)
    layers = [(bg, dict(blur=2.2)), (sonp, dict(blur=.8)), (tab, {}), (hp, dict(blur=.6)), (fr, {}), (near, dict(blur=3.0))]
    L = dict(kp["L"]); L["glow"] = list(L["glow"]) + [(hx, hy + 120, 220, (.7, .85, 1), .25, 1.5)]
    return layers, L, occl_of(sonp, fr), np.maximum(sonp.a, fr.a)

def _s45():
    return states("s45", s45_build, {"base": dict(), "bl": dict(blink=True)}, (s45_build,), "base", median=40, keep=.5)

def shot45(c, f, st):
    S = _s45()
    with U.cam(c, st, drift=(0, -10)):
        C.put(c, S["bl" if bl(st, "son", f, (4740,)) else "base"])
        sw = drawing_on(st, "steam", ("swell",), 4720, f)
        for k, (x, y, kind) in enumerate(TIERS_ROW[:4]):
            steam(c, f, x, y + 30, 1.0 + (.25 if sw else 0), seed=k * 3, a=.3 if not sw else .4, h=260 if not sw else 360, warm=(1, .93, .82))
    tag(c, st, f)


# ============================================================================================== 46: they don't see it (KT_SON_PHONE)
ROW46, W46 = [(110, 1700, "rice"), (360, 1745, "dal"), (760, 1745, "carrot"), (1000, 1690, "heart")], 260
def s46_build(blink=False):
    kp = kitchen("KT_SON_PHONE", "overcast"); src = kp["src"]
    bg, cnt, tab = kp["bg"], kp["counter"], kp["table"]
    sonp = Plane(); fr = Plane(); soft = Plane()
    hx, hy, r = 560, 690, 205
    rd = C.rim_dir(hx, hy, src)
    sp = HS(eyes="closed" if blink else "open", lid=.55, look=(-.1, 1), mouth="flat")
    so = C.son(sonp, hx, hy, r, 22, 20, sp, LF, rd, rimc=RIM_CO, ink=13)
    soft_rim(sonp, (.2, -1), RIM_CO, 14, .7)
    # the phone in both hands low under his face, its blank glow on him
    C.arm(fr, "son", so["sh_l"], (hx - 90, 1080), LF, rd, r, rimc=RIM_CO, bend=.4)
    C.arm(fr, "son", so["sh_r"], (hx + 80, 1095), LF, rd, r, rimc=RIM_CO, bend=-.4)
    C.phone(fr, hx - 5, 1050, 110, -78, LF, rd)
    C.ball(fr, hx - 90, 1080, r * .3, LF, rd); C.ball(fr, hx + 80, 1095, r * .3, LF, rd)
    sonp.add(ellipse(hx, hy + r * .45, r * .9, r * .6), "#bcd8f0", alpha=.3, blur=40)
    # the four full tiers soft in the foreground
    for k, (x, y, kind) in enumerate(ROW46):          # near the lens, BELOW the caption band (was across it at y 1130-1170)
        C.tier_open(soft, x, y, W46, kind, LF, C.rim_dir(x, y, src), seed=k, rimc=RIM_CO)
    layers = [(bg, dict(blur=3.0)), (cnt, dict(blur=2.0)), (sonp, {}), (tab, dict(blur=1.0)), (fr, {}), (soft, dict(blur=7.0))]
    L = dict(kp["L"]); L["glow"] = list(L["glow"]) + [(hx - 5, 1050, 260, (.7, .85, 1), .35, 1.5)]
    return layers, L, occl_of(sonp, fr), np.maximum(sonp.a, fr.a)

def _s46():
    return states("s46", s46_build, {"base": dict(), "bl": dict(blink=True)}, (s46_build,), "base", median=40, keep=.5, v=3, bk_box=(60, 100, 1020, 1600))

def shot46(c, f, st):
    S = _s46()
    with U.cam(c, st, drift=(0, -10)):
        C.put(c, S["bl" if bl(st, "son", f, (4870,)) else "base"])
        cp = drawing_on(st, "steam", ("curl_past",), 4822, f)
        for k, (x, y) in enumerate([(ROW46[1][0], ROW46[1][1] - 20), (ROW46[2][0], ROW46[2][1] - 20)]):
            steam(c, f, x, y, 1.6, seed=k * 5, a=.3, h=700 if cp else 380, warm=(1, .93, .82))
    tag(c, st, f)


# ============================================================================================== 47: his eyes leave the phone (KT_EYES)
def s47_build(look="down"):
    kp = kitchen("KT_EYES", "overcast"); src = kp["src"]
    bg = kp["bg"]
    sonp = Plane()
    hx, hy, r = 540, 990, 260         # was r 600: a face wider than the frame is one flat white field (16 % flat) and breaks 35-60 %
    rd = C.rim_dir(hx, hy, src)
    sp = (HS(lid=.5, look=(-.1, .9), mouth="flat") if look == "down" else
          HS(lid=.25, look=(.85, -.55), mouth="flat", brows="angry", tilt=.25))
    C.son(sonp, hx, hy, r, 18, 4, sp, LF, rd, rimc=RIM_CO, ink=16, bottom=5)
    soft_rim(sonp, (.5, -1), RIM_CO, 20, .7)
    sonp.add(ellipse(hx, hy + r * .7, r * .9, r * .5), "#bcd8f0", alpha=.25, blur=60)
    hm = (sonp.a > .5).astype(np.float32); hm[:int(hy + r * .95)] = 0                    # the hoodie: soft folds, not one flat grey
    for k_, (x0_, y0_, x1_, y1_) in enumerate([(300, 1380, 420, 1640), (760, 1360, 660, 1620), (480, 1700, 640, 1760), (240, 1760, 380, 1900), (820, 1720, 900, 1900)]):
        sonp.stroke([(x0_, y0_), ((x0_ + x1_) / 2 + 20, (y0_ + y1_) / 2), (x1_, y1_)], 34, 10, "#3a4250", alpha=.35, clip=hm, blur=12)
    sonp.multiply(ellipse(hx + 330, hy + 700, 300, 520), "#7a8498", alpha=.5, blur=90, clip=hm)
    sonp.add(ellipse(hx - 260, hy + 560, 200, 360), "#c8d4e8", alpha=.22, blur=90, clip=hm)
    wp = Plane(); wb = (-20, -20, 500, 1940)                             # the wall behind him: a plaster mottle, not one flat tan field
    C.plaster(wp, (-20, -20, 488, 1940), seed=47, dark=.08)
    fr_ = poly([(70, 170), (300, 170), (300, 440), (70, 440)]); in_ = poly([(96, 196), (274, 196), (274, 414), (96, 414)])
    wp.flat(fr_, "#6a4a32"); wp.flat(in_, "#c8b49a"); wp.grad(in_, [(0, "#d8c8b0"), (1, "#8a9aa8")], (96, 196), (274, 414), alpha=.8)
    wp.ink(fr_, 6); wp.ink(in_, 3)                                       # a small framed photo on the wall (no readable content), soft behind him
    layers = [(bg, dict(blur=6.0)), (wp, dict(blur=5)), (sonp, {})]
    return layers, kp["L"], occl_of(sonp), sonp.a

def _s47():
    return states("s47", s47_build, {"down": dict(), "up": dict(look="up")}, (s47_build,), "down", median=42, keep=.5)

def shot47(c, f, st):
    S = _s47()
    with U.cam(c, st, drift=(0, -6)):
        C.put(c, S["up" if f >= 4929 else "down"])
    tag(c, st, f)


# ============================================================================================== 48: he lifts only the empty tier (KT_SON_FRONT)
ROW48, W48 = [(150, 1650, "rice"), (400, 1690, "dal"), (690, 1690, "carrot"), (940, 1650, "heart")], 230
def s48_build(pose="lift", blink=False):
    kp = kitchen("KT_SON_FRONT", "overcast"); src = kp["src"]
    bg, tab = kp["bg"], kp["table"]
    far = Plane(); sonp = Plane(); fr = Plane(); pr = Plane()
    rdm = C.rim_dir(770, 470, src)
    C.mother(far, 770, 470, 86, -6, 4, HS(lid=.35, mouth="flat", brows="sad", look=(-.3, .3)), LF, rdm, rimc=RIM_CO, ink=8, bottom=6, apron=True)
    hx, hy, r = 480, 600, 188
    rd = C.rim_dir(hx, hy, src)
    tilt = pose == "tilt"
    sp = HS(lid=.3, look=(.05, .9), mouth="flat", brows="calm") if not tilt else HS(lid=.2, look=(.1, 1), mouth="flat", brows="sad")
    if blink: sp = dict(sp, eyes="closed")
    so = C.son(sonp, hx, hy, r, -20, 20 if not tilt else 28, sp, LF, rd, rimc=RIM_CO, ink=13)
    soft_rim(sonp, (.6, -1), RIM_CO, 13, .7)
    # the empty tier held up at his chest in both hands (tilted toward him on 'tilt')
    tp_ = Plane()
    ex, ey, ew = hx + 20, 880, 250
    C.steel_cyl(tp_, ex, ey, ew, ew * .34, LF, rd, RIM_CO, ink=8, ry=ew * .22)
    C.inner(tp_, ex, ey, ew / 2, ew * .22, "empty", LF, rd)
    if tilt: tp_ = DC.roll_plane(tp_, -12, ex, ey + 40)
    fr.rgb = tp_.rgb; fr.a = tp_.a
    C.arm(fr, "son", so["sh_l"], (ex - ew / 2 - 10, ey + 60), LF, rd, r, rimc=RIM_CO, bend=.4)
    C.arm(fr, "son", so["sh_r"], (ex + ew / 2 + 10, ey + 55), LF, rd, r, rimc=RIM_CO, bend=-.4)
    for k, (x, y, kind) in enumerate(ROW48):          # the four full tiers on the near table, BELOW the caption band
        C.tier_open(pr, x, y, W48, kind, LF, C.rim_dir(x, y, src), seed=k, rimc=RIM_CO)
    layers = [(bg, dict(blur=2.5)), (far, dict(blur=2.5)), (sonp, {}), (tab, {}), (pr, {}), (fr, {})]
    return layers, kp["L"], occl_of(sonp, fr), np.maximum(sonp.a, fr.a)

def _s48():
    return states("s48", s48_build, {"lift": dict(), "tilt": dict(pose="tilt"), "lift_bl": dict(blink=True)}, (s48_build,), "lift", median=40, keep=.5)

def shot48(c, f, st):
    S = _s48()
    t = drawing_on(st, "son", ("tilt_empty_look",), 5027, f)
    key = "tilt" if t else ("lift_bl" if 5000 <= f < 5003 else "lift")
    with U.cam(c, st, drift=(0, -10)):
        C.put(c, S[key])
        for k, (x, y, _) in enumerate(ROW48):
            steam(c, f, x, y + 10, .9, seed=k * 4, a=.22, h=240, warm=(1, .93, .82))



# ============================================================================================== the table of shots
SHOTS = dict(_stubs("C"))          # the yard shots stay Director stubs until A's Farmyard, farmer and dog land (CAST_READY)
SHOTS.update({36: shot36, 37: shot37, 38: shot38, 39: shot39, 40: shot40, 41: shot41, 42: shot42, 43: shot43, 44: shot44, 45: shot45,
              46: shot46, 47: shot47, 48: shot48})

# the yard shots: A's farmer, dog and props (dog_cast CAST v1.1) in shots_C_yard.py
import shots_C_yard as _YARD
SHOTS.update(_YARD.SHOTS)
