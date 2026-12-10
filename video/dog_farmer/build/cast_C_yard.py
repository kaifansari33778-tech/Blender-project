"""cast_C_yard.py - Artist C's STAND-INS for the farmyard shots 24-27, 35, 49-51 (the farmer, the dog, the yard pieces, the dinner set).

Why this file exists: dog_cast.CAST_READY / FARMYARD_READY were still False when C's kitchen shots were done (no cast_A, no answer in
requests_to_A.md). These pictures follow A's written brief (dog_cast.py docstring + PAL) to the letter, so they can be swapped for A's
figures by name when A delivers: farmer = faded flat cap, grey moustache, indigo work shirt, brown knitted vest, the red-and-white
checked scarf (torn: on the shoulder; bandage: round the right ball hand); dog = black-and-tan, white chest blaze, one white sock, the
dog's LEFT ear UP and the RIGHT ear FOLDED at the tip, amber eyes, tan pips, the torn-scarf strip as a collar, body fed15 (glossy).
Kept pictures go through cast_C.kept (keyed on this file's hash, passed in by shots_C_yard). No grain. No readable text."""
import sys, os, math
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cc_base_C as K
from cc_base_C import D, Plane, form, ellipse, spline, poly, rast, mix, INK, Mask
import dog_cast as DC
import cast_C as C

W, H = 1080, 1920
PAL = DC.PAL
SKIN, SKIN_SH = K.SKIN, K.SKIN_SH
SHIRT, SHIRT_SH = PAL["farmer_shirt"], PAL["farmer_shirt_sh"]
VEST, CAP, MOUS = PAL["farmer_vest"], PAL["farmer_cap"], PAL["farmer_moustache"]
RED, WHITE, RED_SH = PAL["scarf_red"], PAL["scarf_white"], PAL["scarf_sh"]
BLK, BLK_HI, TAN, TAN_SH, DWHITE, DEYE = (PAL["dog_black"], PAL["dog_black_hi"], PAL["dog_tan"], PAL["dog_tan_sh"], PAL["dog_white"],
                                          PAL["dog_eye"])
MOON, MOON_FILL, LAMP = PAL["night_moon"], PAL["night_fill"], PAL["yard_lamp"]
RIM_LAMP, RIM_MOON = "#ffc070", "#b8ccff"
FILE_HASH = DC._filehash(os.path.abspath(__file__))


def _pt(a): return (float(a[0]), float(a[1]))

# ====================================================================================== patterns
def check(p, m, box, step, ang, base=WHITE, col=RED, a=.8, w=None):
    """the red-and-white check (gingham) inside mask m: a white ground, red bands both ways; crossings come out deeper"""
    x0, y0, x1, y1 = box
    p.flat(poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), base, clip=m)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; R = math.hypot(x1 - x0, y1 - y0) / 2 + step
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang)); w = w or step * .45
    for d in ((ca, sa), (-sa, ca)):
        n = (-d[1], d[0])
        for k in range(-int(R / step) - 1, int(R / step) + 2):
            o = k * step
            P0 = (cx + n[0] * o - d[0] * R, cy + n[1] * o - d[1] * R); P1 = (cx + n[0] * o + d[0] * R, cy + n[1] * o + d[1] * R)
            p.stroke([P0, P1], w, w, col, alpha=a * .62, clip=m, taper=(0, 0))

def fray(p, pts, n, ln, col, w=3, seed=0, clip=None):
    """loose threads along a torn edge"""
    r_ = np.random.default_rng(seed)
    for i in range(n):
        t = r_.uniform(0, 1); k = min(len(pts) - 2, int(t * (len(pts) - 1)))
        a, b = np.array(pts[k], float), np.array(pts[k + 1], float); q = a + (b - a) * r_.uniform(0, 1)
        d = b - a; nrm = np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-6)
        e = q + nrm * ln * r_.uniform(.4, 1.0) + d / (np.linalg.norm(d) + 1e-6) * r_.uniform(-.3, .3) * ln
        p.stroke([_pt(q), _pt(e)], w, 1, col, alpha=.9, taper=(0, .7), clip=clip)


# ====================================================================================== THE FARMER (stand-in on A's brief)
def farmer_head(p, hx, hy, r, yaw, pitch, spec, L, rd, rimc=RIM_LAMP, ink=12):
    sp = dict(spec); sp.setdefault("mouth_lat", -42); sp.setdefault("brow_col", "#5a5250")
    K.head(p, hx, hy, r, yaw, pitch, light=L, rim=rimc, rim_dir=rd, ink=ink, spec=sp, face=False)
    # grey hair at the temples under the cap
    K.draw_face(p, hx, hy, r, yaw, pitch, sp, ink)
    K.short_beard(p, hx, hy, r, yaw, pitch, MOUS, L, rim=rimc, rim_dir=rd, ink=ink * .8, top=-100, moustache=True, mcol=MOUS)
    K.flat_cap(p, hx, hy, r, yaw, pitch, CAP, L, rim=rimc, rim_dir=rd, ink=ink)
    for lon, lat in ((-48, 18), (40, -22)):          # a few weather lines: crow's feet
        a = K.on_ball(hx, hy, r * 1.0, lon, lat, yaw, pitch)
        if a[2] > .2 and lon < 0:
            for k in (-1, 0, 1):
                b = K.on_ball(hx, hy, r, lon - 10, lat + k * 6, yaw, pitch)
                p.stroke([(a[0], a[1] + k * r * .03), b[:2]], max(2, r * .018), 1, "#a89890", alpha=.6, taper=(0, .8))

def farmer(p, hx, hy, r, yaw, pitch, spec, L, rd, rimc=RIM_LAMP, ink=12, bottom=None, scarf="torn", hunch=0.0, lean=0.0, head=True,
           w=1.05, kneel=False):
    """the farmer chest-up: indigo work shirt, the brown knitted vest open over it, the torn red-check scarf over his LEFT shoulder
    (screen right when he faces us). Returns anchors: sh_l, sh_r (screen), fx (the front line), ny (neck y), bm (body mask)."""
    bottom = bottom or C.bot(hy, r)
    lat = 1 if yaw >= 0 else -1
    fx = hx + lat * r * min(.45, abs(yaw) / 90 * .45)
    if kneel:           # kneeling, seen from the front: the thighs come toward us as a dark lap, the two knees on the boards
        kb = hy + r * kneel
        lt = hy + r * (kneel - 1.2)
        lap = spline([(hx - r * 1.45, lt), (hx + r * 1.5, lt), (hx + r * 1.85, kb - r * .3), (hx + r * 1.2, kb + r * .15),
                      (hx, kb - r * .05), (hx - r * 1.2, kb + r * .15), (hx - r * 1.8, kb - r * .3)], t=.6)
        p.multiply(ellipse(hx, kb + r * .1, r * 2.3, r * .35), (.3, .3, .45), alpha=.8, blur=r * .2)
        lm = form(p, lap, "#4a4038", light=L, shade="#16121a", core=.1, grad=.8, rim=rimc, rim_dir=rd, rim_px=8, ink=ink, R=120).full()
        K.folds(p, lm, [[(hx - r * .7, lt + r * .4), (hx - r * .4, kb - r * .3)], [(hx + r * .8, lt + r * .4), (hx + r * .5, kb - r * .3)]],
                w=r * .2, dark="#000000", lit="#b8b0c8", a=.35, blur=8)
        p.stroke([(hx, lt + r * .2), (hx, kb - r * .1)], max(3, ink * .5), 1, INK, alpha=.7, clip=lm, taper=(0, .6))
        bottom = min(bottom, kneel - .4)
    bm, up = C._torso(p, hx, hy, r, SHIRT, SHIRT_SH, L, rd, rimc, ink, bottom, w, lat, hunch, lean)
    ny = hy + r * .86 - up * .5
    # the collar of the shirt
    for sg in (-1, 1):
        cl = poly([(fx, ny + r * .3), (fx + sg * r * .52, ny - r * .06), (fx + sg * r * .34, ny + r * .38)])
        form(p, cl, mix(SHIRT, "#ffffff", .12), light=L, shade=SHIRT_SH, core=.2, ink=6, R=10, clip=bm)
    nk = spline([(fx - r * .3, ny - r * .02), (fx, ny + r * .3), (fx + r * .3, ny - r * .02), (fx, ny + r * .08)], t=.6)
    form(p, nk, SKIN, light=L, shade=SKIN_SH, core=.2, ink=5, R=10, clip=bm)
    # the vest: two front panels, a V opening showing the shirt and its buttons
    for sg in (-1, 1):
        pn = poly([(fx + sg * r * .34, ny + r * .2), (hx + sg * r * 1.6, ny - r * .2), (hx + sg * r * 1.7, hy + r * bottom),
                   (fx + sg * r * .12, hy + r * bottom), (fx + sg * r * .1, ny + r * 1.4)])
        vm = form(p, pn, VEST, light=L, shade="#2e1e14", core=.1, grad=.8, rim=rimc, rim_dir=rd, rim_px=8, ink=ink * .8, R=60, clip=bm).full()
        K.knit(p, vm, (int(hx - 2 * r), int(ny), int(hx + 2 * r), H), "#2a1a10", step=max(10, int(r * .11)), a=.22)
        K.mottle(p, vm, (int(hx - 2 * r), int(ny), int(hx + 2 * r), H), "#3a2416", n=8, r=(30, 80), a=.2, seed=3 + sg)
    for k in range(3):
        y = ny + r * (1.6 + k * .55)
        form(p, ellipse(fx, y, r * .045, r * .045), "#d8d0c0", light=L, shade="#6a6056", ink=2, R=3, clip=bm)
    K.folds(p, bm, [[(hx - r * .9, hy + r * 2.3), (hx - r * .5, hy + r * 2.9)], [(hx + r * .8, hy + r * 2.5), (hx + r * .5, hy + r * 3.1)]],
            w=r * .2, dark="#000008", lit="#c8d0ff", a=.35, blur=10, light2=(1, -.3))
    if scarf in ("torn", "whole", "napkin"):
        # the torn scarf over his LEFT shoulder: a band from behind the neck over the shoulder, hanging down the chest; a torn end
        sg = 1 if yaw >= -20 else -1
        x0 = hx + sg * r * .3; sx = hx + sg * r * 1.15
        band = spline([(x0 - sg * r * .2, ny - r * .1), (sx, ny + r * .05), (sx + sg * r * .2, ny + r * .5), (sx - sg * r * .05, hy + r * 3.0),
                       (sx - sg * r * .55, hy + r * 3.05), (sx - sg * r * .55, ny + r * .9), (x0 + sg * r * .05, ny + r * .35)], t=.5)
        sm = form(p, band, WHITE, light=L, shade="#a89aa0", core=.1, grad=.7, rim=rimc, rim_dir=rd, rim_px=6, ink=0, R=30).full()
        check(p, sm, (int(hx - 2 * r), int(ny - r), int(hx + 2 * r), int(hy + r * 3.4)), r * .2, 8)
        p.multiply(Mask((sm * np.clip((np.mgrid[0:H, 0:W][1] - sx) * sg / (r * .6) + .5, 0, 1)).astype(np.float32), 0, 0), (.6, .55, .66), alpha=.35)
        p.ink(band, ink * .8)
        edge = [(sx - sg * r * .55, hy + r * 3.05), (sx - sg * r * .3, hy + r * 2.95), (sx - sg * r * .1, hy + r * 3.08), (sx - sg * r * .05, hy + r * 3.0)]
        fray(p, edge, 9, r * .14, RED, w=max(2, r * .02), seed=4)
        K.folds(p, sm, [[(sx - sg * r * .3, ny + r * .9), (sx - sg * r * .2, hy + r * 2.6)]], w=r * .16, dark=RED_SH, lit="#ffffff", a=.4, blur=6)
    p.multiply(ellipse(hx, hy + r * bottom, r * 1.7, r * 1.6), (.62, .6, .7), alpha=.5, blur=r * .5, clip=bm)
    if head: farmer_head(p, hx, hy, r, yaw, pitch, spec, L, rd, rimc, ink)
    sh_l = (hx - r * 1.1 + r * .06 * lat, hy + r * 1.35 - up * .8); sh_r = (hx + r * 1.15 + r * .06 * lat, hy + r * 1.35 - up * .8)
    return dict(bm=bm, fx=fx, sh_l=sh_l, sh_r=sh_r, ny=ny)

def farm_arm(p, sh, hand, L, rd, r, rimc=RIM_LAMP, ink=12, bend=.3, roll=.62, hr=None, hand_on=True):
    """the shirt sleeve rolled to the elbow, a bare forearm and the ball hand"""
    return K.arm(p, sh, hand, SHIRT, L, hr or r * .3, rim=rimc, rim_dir=rd, ink=ink, bend=bend, roll=roll)

def bandage(p, x, y, hr, L, rd, rimc=RIM_LAMP, ink=9, ang=-20, seed=0):
    """the red-check scarf wound round the ball hand: three overlapping turns, a tucked end, a fringe of threads"""
    form(p, ellipse(x, y, hr, hr * .97), SKIN, light=L, shade=SKIN_SH, core=.2, grad=.7, rim=rimc, rim_dir=rd, rim_px=4, ink=ink, R=hr)
    a = math.radians(ang); d = np.array([math.cos(a), math.sin(a)]); n = np.array([-d[1], d[0]])
    hm = rast(ellipse(x, y, hr * 1.04, hr)).full()
    for k, o in enumerate((-.42, .05, .5)):
        c0 = np.array([x, y]) + n * hr * o
        band = D.taper_poly([_pt(c0 - d * hr * 1.3), _pt(c0 + n * hr * .08), _pt(c0 + d * hr * 1.3)], hr * .62, hr * .62, taper=(0, 0))
        bmk = rast(band).full() * hm
        m = Mask(bmk.astype(np.float32), 0, 0)
        form(p, band, WHITE, light=L, shade="#a89aa0", core=.15, rim=rimc, rim_dir=rd, rim_px=4, ink=0, R=hr * .3, clip=hm)
        check(p, bmk, (int(x - hr * 1.5), int(y - hr * 1.5), int(x + hr * 1.5), int(y + hr * 1.5)), hr * .3, ang + 10 * k)
        p.multiply(Mask(cv2.GaussianBlur(bmk, (0, 0), 3).astype(np.float32), 0, 0), (.8, .74, .8), alpha=.3)
        p.stroke([_pt(c0 - d * hr * 1.1 - n * hr * .3), _pt(c0 - n * hr * .25), _pt(c0 + d * hr * 1.1 - n * hr * .3)], max(2, ink * .4), max(2, ink * .4),
                 RED_SH, alpha=.7, clip=hm, taper=(0, 0))
    p.ink(ellipse(x, y, hr, hr * .97), ink)
    tail = [_pt(np.array([x, y]) + d * hr * .7 + n * hr * .4), _pt(np.array([x, y]) + d * hr * 1.25 + n * hr * .9)]
    p.stroke(tail, hr * .28, hr * .2, RED, taper=(0, .3))
    fray(p, [tail[1], _pt(np.array(tail[1]) + d * hr * .2)], 5, hr * .25, RED, w=2, seed=seed)

def sleeve_in(p, x0, y0, x1, y1, w, L, rd, rimc=RIM_LAMP, ink=10):
    """the rolled shirt sleeve + bare forearm entering from the frame edge to the hand at (x1, y1)"""
    d = np.array([x1 - x0, y1 - y0], float); ln = np.linalg.norm(d); d /= ln
    k = np.array([x0, y0]) + d * ln * .55
    form(p, D.taper_poly([(x0, y0), _pt(k + d * w * .3), (x1, y1)], w * 1.3, w * 1.1, taper=(0, 0)), SKIN, light=L, shade=SKIN_SH, core=.2,
         rim=rimc, rim_dir=rd, rim_px=5, ink=ink, R=w)
    form(p, D.taper_poly([(x0 - d[0] * 40, y0 - d[1] * 40), _pt(k)], w * 1.75, w * 1.6, taper=(0, 0)), SHIRT, light=L, shade=SHIRT_SH, core=.12,
         rim=rimc, rim_dir=rd, rim_px=6, ink=ink, R=w)
    nn = np.array([-d[1], d[0]])
    form(p, D.taper_poly([_pt(k - nn * w * .9), _pt(k + d * 6), _pt(k + nn * w * .9)], w * .7, w * .7, taper=(.1, .1)), mix(SHIRT, "#ffffff", .12),
         light=L, shade=SHIRT_SH, core=.12, rim=rimc, rim_dir=rd, rim_px=4, ink=ink * .8, R=w * .3)


# ====================================================================================== THE DOG (stand-in on A's brief)
def _bp(hx, hy, r, lon, lat, k, yaw, pitch):
    x, y, z = K.on_ball(hx, hy, r * k, lon, lat, yaw, pitch); return x, y, z

def dog_head(p, hx, hy, r, yaw, pitch, L, rd, rimc=RIM_LAMP, ink=11, eyes="open", look=(0, 0), ears="normal", lip=0.0, whale=0.0,
             mouth_open=0.0, gloss=1.0, chin=None):
    """the dog's head: a black ball skull, tan cheeks + pips, a tan muzzle reaching forward to a glossy black nose, amber eyes.
    yaw + turns the muzzle to screen RIGHT. ears: normal | flat | pinned. eyes: open | hard | half | soft | closed.
    lip 0..1: the upper lip lifted off one canine (the side toward the viewer). Returns anchors (eyes, nose, jaw)."""
    out = {}
    # --- the ears (drawn first when they are behind the skull's silhouette top, which they always are at their roots)
    def ear(sg, front):
        b1 = _bp(hx, hy, r, sg * 28, 52, 1.0, yaw, pitch); b2 = _bp(hx, hy, r, sg * 72, 40, 1.0, yaw, pitch)
        if (min(b1[2], b2[2]) > -.1) != front: return
        b1, b2 = np.array(b1[:2]), np.array(b2[:2]); mid = (b1 + b2) / 2
        up_ = np.array([sg * .38, -1.0]); up_ /= np.linalg.norm(up_)
        if ears == "flat": up_ = np.array([sg * 1.0, -.25]); up_ /= np.linalg.norm(up_)
        if ears == "pinned": up_ = np.array([sg * 1.0, .2]); up_ /= np.linalg.norm(up_)
        ca = math.cos(math.radians(-yaw * .3)); sa = math.sin(math.radians(-yaw * .3))
        up_ = np.array([up_[0] * ca - up_[1] * sa, up_[0] * sa + up_[1] * ca])
        ln = r * (.95 if ears == "normal" else .8)
        folded = (sg < 0)            # the dog's RIGHT ear (lon -) is folded at the tip
        if folded and ears == "normal":
            knee = mid + up_ * ln * .55
            shp = spline([_pt(b1), _pt(knee + (b1 - mid) * .25), _pt(knee + (b2 - mid) * .3), _pt(b2)], t=.3)
            form(p, shp, BLK, light=L, shade="#060408", core=.1, rim=rimc, rim_dir=rd, rim_px=5, spec=(.18 * gloss, 14), ink=ink, R=r * .2)
            fl = np.array([sg * .9, .5]); fl /= np.linalg.norm(fl)
            flap = spline([_pt(knee + (b1 - mid) * .26), _pt(knee + fl * ln * .42), _pt(knee + (b2 - mid) * .3)], t=.5)
            form(p, flap, mix(BLK, BLK_HI, .5), light=L, shade=BLK, core=.1, rim=rimc, rim_dir=rd, rim_px=4, ink=ink * .85, R=r * .15)
        else:
            tip = mid + up_ * ln
            shp = spline([_pt(b1), _pt(mid + up_ * ln * .55 + (b1 - mid) * .5), _pt(tip), _pt(mid + up_ * ln * .5 + (b2 - mid) * .55), _pt(b2)], t=.55)
            form(p, shp, BLK, light=L, shade="#060408", core=.1, rim=rimc, rim_dir=rd, rim_px=6, spec=(.18 * gloss, 14), ink=ink, R=r * .2)
            if ears == "normal":
                inn = spline([_pt(mid + (b1 - mid) * .5 + up_ * r * .08), _pt(mid + up_ * ln * .7), _pt(mid + (b2 - mid) * .45 + up_ * r * .08)], t=.5)
                p.flat(inn, "#4a2a2e", alpha=.85)
    ear(-1, False); ear(1, False)
    # --- the muzzle behind the skull when it points away
    nose3 = _bp(hx, hy, r, 0, -16, 1.55, yaw, pitch)
    def muzzle():
        cs = []
        for t in np.linspace(0, 1, 9):
            k = .55 + t * .95; rr = r * (.5 - t * .2)
            x, y, z = _bp(hx, hy, r, 0, -24 + t * 6, k, yaw, pitch); cs.append((x, y, rr))
        pts = []
        for x, y, rr in cs:
            pts += [(x + rr * math.cos(a), y + rr * .92 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 18, endpoint=False)]
        shp = DC.hull(pts)
        form(p, shp, TAN, light=L, shade=TAN_SH, core=.12, grad=.75, rim=rimc, rim_dir=rd, rim_px=5, ink=ink * .75, R=r * .35)
        mm = rast(shp).full()
        # the top of the muzzle black (the bridge): a black band from the forehead along the top, the tan below
        tb = []
        for t in np.linspace(0, 1, 9):
            x, y, z = _bp(hx, hy, r, 0, -2 + t * 3, .7 + t * .78, yaw, pitch); tb.append((x, y))
        p.multiply(D.taper_poly(tb, r * .36, r * .14, taper=(0, .3)), (.25, .2, .25), alpha=.55, blur=r * .06, clip=mm)
        return shp, mm
    nose_front = nose3[2] > -.25
    if not nose_front: mshp, mm = muzzle()
    # --- the skull
    sm = form(p, ellipse(hx, hy, r, r * .97), BLK, light=L, shade="#050307", core=.15, grad=.8, bounce="#2a2a3a", rim=rimc, rim_dir=rd,
              rim_px=max(5, r * .07), ink=ink, R=r).full()
    g = K.sphere_grid(hx, hy, r, yaw, pitch, 1.0)
    cheek = K.region_mask(g, lambda lo, la: D.smoothstep(1.05, .9, np.sqrt(((np.abs(lo) - 36) / 30) ** 2 + ((la + 26) / 20) ** 2)).astype(np.float32))
    DC.form_m(p, cheek, TAN, light=L, shade=TAN_SH, core=.12, grad=.7, rim=rimc, rim_dir=rd, rim_px=5, ink=0, R=r * .5)
    for sg in (-1, 1):
        x, y, z = _bp(hx, hy, r, sg * 26, 36, 1.0, yaw, pitch)
        if z > .1:
            form(p, ellipse(x, y, r * .11 * max(.4, z), r * .08, sg * 10), TAN, light=L, shade=TAN_SH, core=.2, ink=0, R=r * .06)
    # sheen on the black coat (glossy, fed15)
    ear(-1, True); ear(1, True)
    # --- eyes
    eye_pts = []
    for sg in (-1, 1):
        x, y, z = _bp(hx, hy, r, sg * 34, 12, 1.0, yaw, pitch)
        if z < .12: continue
        rx, ry = r * .2 * max(.35, z), r * .21
        em = rast(ellipse(x, y, rx, ry)).full()
        p.flat(ellipse(x, y, rx, ry), DWHITE)
        lx, ly = look; ix = x + rx * (.25 * lx - whale * sg * .45); iy = y + ry * (.2 * ly)
        p.flat(ellipse(ix, iy, rx * .86, ry * .86), DEYE, clip=em)
        p.flat(ellipse(ix, iy, rx * .5, ry * .52), "#120c10", clip=em)
        p.flat(ellipse(ix - rx * .28, iy - ry * .32, rx * .2, ry * .2), "#ffffff", clip=em)
        lid = {"open": .08, "hard": .42, "half": .55, "soft": .3, "closed": 1.0}[eyes]
        if lid > 0:
            if eyes == "hard":          # a flat, level upper lid: hard look
                p.flat(poly([(x - rx * 1.3, y - ry * 1.3), (x + rx * 1.3, y - ry * 1.3), (x + rx * 1.3, y - ry * (1 - 2 * lid) + sg * ry * .2),
                             (x - rx * 1.3, y - ry * (1 - 2 * lid) - sg * ry * .2)]), BLK, clip=em)
            elif eyes == "closed":
                p.flat(ellipse(x, y, rx * 1.05, ry * 1.05), BLK, clip=em)
            else:
                p.flat(ellipse(x, y - ry * (1.0 + (1 - lid) * .8), rx * 1.4, ry * 1.2), BLK, clip=em)
        p.ink(ellipse(x, y, rx, ry), max(3, ink * .55))
        if eyes == "closed":
            p.stroke([(x - rx, y), (x, y + ry * .35), (x + rx, y)], max(3, ink * .5), None, "#c8b8a8", taper=(.2, .2))
        eye_pts.append((x, y))
    out["eyes"] = eye_pts
    if nose_front: mshp, mm = muzzle()
    # --- the nose and mouth
    nx, ny, nz = nose3
    nr = r * .2
    form(p, ellipse(nx, ny, nr * (1.1 if abs(yaw) < 50 else .9), nr * .72), "#141016", light=L, shade="#000000", core=.2, spec=(.6, 8), rim=rimc,
         rim_dir=rd, rim_px=3, ink=ink * .8, R=nr)
    out["nose"] = (nx, ny)
    # the mouth line under the nose, curving back along the muzzle's lower side
    sgv = 1 if yaw >= 0 else -1
    m0 = _bp(hx, hy, r, 0, -28, 1.48, yaw, pitch); m1 = _bp(hx, hy, r, sgv * 18, -36, 1.18, yaw, pitch)
    m2 = _bp(hx, hy, r, sgv * 30, -36, .92, yaw, pitch)
    p.stroke([(nx, ny + nr * .6), m0[:2]], max(3, ink * .5), None, INK, taper=(0, 0))
    p.stroke([m0[:2], m1[:2], m2[:2]], max(3, ink * .55), max(2, ink * .3), INK, taper=(0, .4))
    out["jaw"] = (m1[0], m1[1] + r * .1)
    if lip > 0:      # the warning: the upper lip lifts off ONE clean canine; wrinkles on the bridge
        cx_, cy_ = m1[0], m1[1]
        th = r * .22 * lip
        tooth = poly([(cx_ - r * .07, cy_ - r * .02), (cx_ + r * .07, cy_ - r * .02), (cx_ + r * .01, cy_ + th)])
        lift = ellipse(cx_, cy_ - r * .05, r * .2, r * .1 * lip)
        p.flat(lift, "#6a2a32", clip=mm)
        form(p, tooth, "#fbf6ec", light=L, shade="#c8bca8", core=.3, ink=max(2, ink * .35), R=4)
        p.stroke([(cx_ - r * .22, cy_ - r * .04 - r * .1 * lip), (cx_, cy_ - r * .12 * lip - r * .06), (cx_ + r * .2, cy_ - r * .02)],
                 max(3, ink * .55), None, INK, taper=(.1, .1))
        for k in range(3):
            a0 = _bp(hx, hy, r, sgv * 4, -2 - k * 4, 1.05 + k * .12, yaw, pitch); a1 = _bp(hx, hy, r, sgv * 14, -6 - k * 4, 1.0 + k * .12, yaw, pitch)
            p.stroke([a0[:2], a1[:2]], max(2, ink * .35), 1, "#4a4450", alpha=.9 * lip, taper=(0, .6))
    if mouth_open > 0:
        out["jaw"] = (m1[0], m1[1] + r * .15)
    return out

def dog_body(p, x, y, r, yaw, L, rd, rimc=RIM_LAMP, ink=11, pose="sit", collar=True, gloss=1.0, sock=True, paws_at=None, low=None, front=True):
    """the body below the head (x, y = head centre, r = head radius). pose: sit (chest-up sitting, front legs down) | lie (lying,
    front paws forward under the chin) | chest (just the chest/neck running off the bottom). Returns the body mask."""
    sg = 1 if yaw >= 0 else -1
    low = low or (H + 80)
    if pose == "lie":
        body = spline([(x - r * 1.5, y + r * .3), (x + r * 1.3, y + r * .2), (x + r * 2.6, y + r * .9), (x + r * 2.4, low), (x - r * 2.2, low),
                       (x - r * 1.9, y + r * 1.0)], t=.6)
    elif pose == "sit_legs":
        body = spline([(x - r * .75, y + r * .3), (x + r * .75, y + r * .3), (x + r * 1.35, y + r * 1.4), (x + r * 1.75, low - r * .9),
                       (x + r * 1.6, low - r * .1), (x - r * 1.6, low - r * .1), (x - r * 1.75, low - r * .9), (x - r * 1.35, y + r * 1.4)], t=.6)
        p.multiply(ellipse(x, low, r * 2.1, r * .3), (.3, .3, .45), alpha=.8, blur=r * .15)
    else:
        body = spline([(x - r * .75, y + r * .3), (x + r * .75, y + r * .3), (x + r * 1.45, y + r * 1.4), (x + r * 1.6, y + r * 2.6),
                       (x + r * 1.5, low), (x - r * 1.5, low), (x - r * 1.6, y + r * 2.6), (x - r * 1.45, y + r * 1.4)], t=.6)
    bm = form(p, body, BLK, light=L, shade="#050307", core=.12, grad=.8, bounce="#2a2a3a", rim=rimc, rim_dir=rd, rim_px=10, ink=ink, R=200).full()
    C.mottle(p, bm, (int(x - r * 2.6), int(y), int(x + r * 2.6), int(min(H, low))), "#3a3a4a", n=14, r=(r * .3, r * .9), a=.35, seed=int(x) % 31)
    p.add(ellipse(x + r * .4, y + r * 3.2, r * 1.6, r * 1.4), "#33406a", alpha=.4, blur=r * .5, clip=bm)      # the moon's cool bounce low
    C.mottle(p, bm, (int(x - r * 2.6), int(y + r), int(x + r * 2.6), int(min(H, low))), "#4a5070", n=10, r=(r * .2, r * .5), a=.3, seed=int(y) % 29)
    r_ = np.random.default_rng(int(x + y) % 97)
    ylo = min(low, y + r * 6.0)
    for _ in range(int(60 + 25 * (ylo - y) / r)):          # the coat's lay: short glossy strokes, two tones
        fx_, fy_ = x + r_.uniform(-1.7, 1.7) * r, r_.uniform(y + r * .6, ylo)
        col = BLK_HI if r_.uniform() < .6 else "#5a6488"
        p.stroke([(fx_, fy_), (fx_ + r * r_.uniform(-.06, .08), fy_ + r * r_.uniform(.2, .5))], r * r_.uniform(.025, .05), 1, col,
                 alpha=r_.uniform(.3, .6) * max(.5, gloss), clip=bm, taper=(.2, .7))
    cx = x + sg * r * min(.4, abs(yaw) / 90 * .5)
    chest = spline([(cx - r * .6, y + r * .8), (cx + r * .6, y + r * .8), (cx + r * .75, y + r * 2.3), (cx, y + r * 2.8), (cx - r * .75, y + r * 2.3)], t=.6)
    if front: form(p, chest, TAN, light=L, shade=TAN_SH, core=.12, grad=.75, ink=0, R=80, clip=bm)
    if front: blaze = spline([(cx - r * .22, y + r * 1.25), (cx + r * .22, y + r * 1.25), (cx + r * .12, y + r * 2.1), (cx, y + r * 2.4), (cx - r * .14, y + r * 2.0)], t=.6)
    if front: form(p, blaze, DWHITE, light=L, shade="#b8aaa8", core=.15, ink=0, R=30, clip=bm)
    for k in range(7):          # a few glossy fur strokes catching the light
        a_ = (k - 3) * .16
        p.stroke([(x - r * (.9 - k * .25), y + r * (.9 + .1 * k)), (x - r * (1.0 - k * .25) + r * a_, y + r * (1.8 + .1 * k))], r * .06, 1, BLK_HI,
                 alpha=.35 * gloss, clip=bm, taper=(.3, .6))
    if collar:      # the torn scarf strip tied as a collar, a short knot end
        cy = y + r * .78
        cb = spline([(x - r * .95, cy - r * .1), (x, cy + r * .18), (x + r * .95, cy - r * .1), (x + r * .95, cy + r * .12), (x, cy + r * .42),
                     (x - r * .95, cy + r * .12)], t=.6)
        cm = form(p, cb, WHITE, light=L, shade="#a89aa0", core=.12, rim=rimc, rim_dir=rd, rim_px=4, ink=0, R=20).full()
        check(p, cm, (int(x - r * 1.2), int(cy - r * .4), int(x + r * 1.2), int(cy + r * .6)), r * .13, 4)
        p.ink(cb, ink * .7)
        kx = x - sg * r * .5
        knot = [(kx, cy + r * .25), (kx - sg * r * .15, cy + r * .75), (kx - sg * r * .05, cy + r * .95)]
        p.stroke(knot, r * .16, r * .1, RED, taper=(0, .2)); fray(p, knot[-2:], 4, r * .12, RED, w=2, seed=7)
    if pose == "sit_legs":      # the front legs straight down to the paws on the ground at y = low (one white sock)
        for k, lx in enumerate((cx - r * .55, cx + r * .55)):
            leg = D.taper_poly([(lx, y + r * 2.2), (lx + (lx - cx) * .08, low - r * .2)], r * .46, r * .4, taper=(0, 0))
            form(p, leg, BLK, light=L, shade="#050307", core=.12, rim=rimc, rim_dir=rd, rim_px=6, spec=(.15, 10), ink=ink, R=40)
            lm_ = rast(leg).full()
            p.flat(D.taper_poly([(lx, low - r * 1.2), (lx + (lx - cx) * .08, low)], r * .5, r * .5, taper=(0, 0)), TAN, alpha=.95, clip=lm_)
            p.ink(leg, ink)
            px_ = lx + (lx - cx) * .08
            col = DWHITE if (k == 0 and sock) else TAN
            form(p, ellipse(px_, low - r * .12, r * .3, r * .17), col, light=L, shade=TAN_SH if col == TAN else "#b8aaa8", core=.15, rim=rimc,
                 rim_dir=rd, rim_px=4, ink=ink, R=20)
            for t in (-.1, .05):
                p.stroke([(px_ + r * t * 1.5, low - r * .2), (px_ + r * t * 1.5, low - r * .02)], max(2, ink * .35), 1, INK, alpha=.7, taper=(0, .5))
    return bm

def paws(p, pts, r, L, rd, rimc=RIM_LAMP, ink=10, sock=1):
    """front paws lying forward (for chin-on-paws): tan feet, one white sock"""
    for k, (x0, y0, x1, y1) in enumerate(pts):
        leg = D.taper_poly([(x0, y0), (x1, y1)], r * .5, r * .44, taper=(0, 0))
        form(p, leg, BLK, light=L, shade="#050307", core=.12, rim=rimc, rim_dir=rd, rim_px=6, spec=(.15, 10), ink=ink, R=40)
        col = DWHITE if k == sock else TAN
        foot = ellipse(x1, y1, r * .34, r * .24)
        form(p, foot, col, light=L, shade=TAN_SH if col == TAN else "#b8aaa8", core=.15, rim=rimc, rim_dir=rd, rim_px=4, ink=ink, R=20)
        for t in (-.12, .04, .2):
            p.stroke([(x1 + r * t * 1.3, y1 - r * .05), (x1 + r * t * 1.3, y1 + r * .2)], max(2, ink * .35), 1, INK, alpha=.7, taper=(0, .5))


# ====================================================================================== THE YARD pieces (night_moon, dusk_cool)
def sky(p, box, tod, moon=None, seed=0, stars=40):
    x0, y0, x1, y1 = box; shp = poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    if tod == "night_moon": stops = [(0, "#0e1430"), (.6, "#1c2850"), (1, "#3a4a78")]
    else: stops = [(0, "#2a2a5a"), (.55, "#5a5a96"), (1, "#a88aa8")]
    p.grad(shp, stops, (0, y0), (0, y1))
    r_ = np.random.default_rng(seed); m = rast(shp).full()
    for _ in range(stars if tod == "night_moon" else stars // 3):
        x, y = r_.uniform(x0, x1), r_.uniform(y0, y0 + (y1 - y0) * .7)
        p.add(ellipse(x, y, r_.uniform(1.5, 3.2), r_.uniform(1.5, 3.2)), "#e8f0ff", alpha=r_.uniform(.3, .8), clip=m)
    if moon is not None:
        mx, my, mr = moon
        p.add(ellipse(mx, my, mr * 4, mr * 4), "#6a80c0", alpha=.35, blur=mr * 2, clip=m)
        form(p, ellipse(mx, my, mr, mr), "#f4f2e4", light=(-.5, -.3, .8), shade="#b8bcc8", core=None, grad=.4, ink=0, R=mr, clip=m)
        p.multiply(ellipse(mx + mr * .3, my - mr * .2, mr * .25, mr * .2), (.85, .85, .9), alpha=.6, clip=m)
    return m

def far_trees(p, y, col="#1a2038", seed=0, x0=-40, x1=1120, h=180):
    r_ = np.random.default_rng(seed); pts = [(x0, y + 400)]
    x = x0
    while x < x1:
        pts.append((x, y - r_.uniform(.3, 1.0) * h)); x += r_.uniform(40, 90)
    pts += [(x1, y - h * .5), (x1, y + 400)]
    p.flat(spline(pts, t=.5), col)

def boards(p, quad, vp, n, col=PAL["yard_boards"], seed=0, dark=.0):
    """the yard boards in perspective (cast_C.planks), darkened for night"""
    xs = [q[0] for q in quad]; ys = [q[1] for q in quad]
    m = C.planks(p, poly(quad), vp, min(xs) - 600, max(xs) + 600, max(ys), n=n, col=col, seed=seed)
    if dark: p.multiply(poly(quad), (.4, .42, .6), alpha=dark)
    return m

def straw(p, box, n, seed=0, col=PAL["yard_straw"], clip=None, alpha=.85, s=1.0, dark=0.0):
    x0, y0, x1, y1 = box; r_ = np.random.default_rng(seed)
    for _ in range(n):
        x, y = r_.uniform(x0, x1), r_.uniform(y0, y1); a = r_.uniform(-.6, .6) + (math.pi if r_.uniform() < .5 else 0)
        ln = r_.uniform(30, 90) * s * (.5 + (y - y0) / max(1, y1 - y0))
        c = mix(col, "#3a2a10", r_.uniform(0, .5) + dark)
        p.stroke([(x, y), (x + math.cos(a) * ln, y + math.sin(a) * ln * .35)], r_.uniform(2.5, 5) * s, 1.5, c, alpha=alpha, clip=clip, taper=(.1, .4))

def mesh(p, box, step, col=PAL["yard_mesh"], w=3.0, alpha=.9, clip=None, hi="#9aa4b8", persp=None):
    """the chain-link mesh of the run: two diagonal wire families with a light glint"""
    x0, y0, x1, y1 = box; H_ = y1 - y0
    for sgn in (-1, 1):
        for k in range(int((x1 - x0 + H_) / step) + 2):
            a = x0 - H_ + k * step
            P0 = (a, y0) if sgn > 0 else (a + H_, y0); P1 = (a + H_, y1) if sgn > 0 else (a, y1)
            p.stroke([P0, P1], w, w, col, alpha=alpha, clip=clip, taper=(0, 0))
            p.stroke([(P0[0] + 1, P0[1]), (P1[0] + 1, P1[1])], w * .35, w * .35, hi, alpha=alpha * .5, clip=clip, taper=(0, 0))

def post(p, x, y0, y1, w, L, rd, rimc=RIM_LAMP, col="#5a4a3a", ink=8):
    form(p, poly([(x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y1), (x - w / 2, y1)]), col, light=L, shade="#1a120e", core=.1, grad=.8, rim=rimc,
         rim_dir=rd, rim_px=6, ink=ink, R=w)

def lamp(p, x, y, s, L, on=True):
    """the house lamp: a small iron bracket lamp with a warm bulb (the glow is added by the light pass)"""
    p.stroke([(x - s * .9, y - s * 1.2), (x - s * .9, y - s * .2), (x, y - s * .2)], s * .14, s * .14, "#2a2026", taper=(0, 0))
    form(p, poly([(x - s * .5, y - s * .3), (x + s * .5, y - s * .3), (x + s * .35, y + s * .15), (x - s * .35, y + s * .15)]), "#3a3236",
         light=L, shade="#141012", ink=4, R=8)
    form(p, ellipse(x, y + s * .35, s * .3, s * .32), "#fff4c8" if on else "#8a8478", light=(0, 0, 1), core=None, grad=.2, ink=3, R=10)

def house_wall(p, box, seed=0, col=PAL["yard_wall"], dark=.55, door=None, L=(-.3, -.5, .8)):
    x0, y0, x1, y1 = box; shp = poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    p.flat(shp, col); m = rast(shp).full()
    C.mottle(p, m, box, mix(col, "#3a2a20", .5), n=14, r=(40, 140), a=.25, seed=seed)
    for k in range(int((y1 - y0) / 70)):      # horizontal weatherboards
        yy = y0 + k * 70; p.stroke([(x0, yy), (x1, yy)], 4, 4, mix(col, "#2a1a10", .6), alpha=.6, clip=m, taper=(0, 0))
    if door:
        dx0, dy0, dx1, dy1 = door
        form(p, poly([(dx0, dy0), (dx1, dy0), (dx1, dy1), (dx0, dy1)]), "#5a3a2a", light=L, shade="#1a0e0a", core=None, grad=.6, ink=8, R=20)
        p.flat(poly([(dx0 + 18, dy0 + 18), (dx1 - 18, dy0 + 18), (dx1 - 18, dy1), (dx0 + 18, dy1)]), "#ffb870", alpha=.35)
    p.multiply(shp, (.42, .44, .62), alpha=dark)
    return m

def kennel(p, box, L, rd, rimc=RIM_LAMP, seed=0, mouth=True, ink=9):
    """the wooden kennel: a pitched roof, plank walls, a dark arched mouth"""
    x0, y0, x1, y1 = box; w = x1 - x0; hgt = y1 - y0
    wall = poly([(x0, y0 + hgt * .3), (x1, y0 + hgt * .3), (x1, y1), (x0, y1)])
    wm = form(p, wall, "#8a6a48", light=L, shade="#2a1a12", core=None, grad=.6, rim=rimc, rim_dir=rd, rim_px=6, ink=ink, R=40).full()
    for k in range(1, 7):
        yy = y0 + hgt * .3 + (hgt * .7) * k / 7; p.stroke([(x0, yy), (x1, yy)], 3, 3, "#2a1a10", alpha=.6, clip=wm, taper=(0, 0))
    roof = poly([(x0 - w * .08, y0 + hgt * .34), (x0 + w * .5, y0), (x1 + w * .08, y0 + hgt * .34), (x1 + w * .08, y0 + hgt * .42),
                 (x0 + w * .5, y0 + hgt * .08), (x0 - w * .08, y0 + hgt * .42)])
    form(p, roof, "#5a3e2e", light=L, shade="#1a0e0a", core=.1, rim=rimc, rim_dir=rd, rim_px=7, ink=ink, R=20)
    if mouth:
        mo = spline([(x0 + w * .28, y1), (x0 + w * .28, y0 + hgt * .55), (x0 + w * .5, y0 + hgt * .42), (x0 + w * .72, y0 + hgt * .55), (x0 + w * .72, y1)], t=.5)
        p.flat(mo, "#0a080c"); p.ink(mo, ink * .8)
    return wm

def crate(p, x, ytop, w, h, L, rd, rimc=RIM_LAMP, ink=8, seed=0, top_d=None):
    """the upturned wooden crate: slats with gaps, a top seen from slightly above"""
    td = top_d if top_d is not None else w * .18
    top = poly([(x - w / 2, ytop + td), (x - w / 2 + w * .06, ytop), (x + w / 2 - w * .06, ytop), (x + w / 2, ytop + td)])
    form(p, top, mix(PAL["crate"], "#ffffff", .1), light=L, shade=PAL["crate_sh"], core=None, grad=.6, rim=rimc, rim_dir=rd, rim_px=5, ink=ink, R=20)
    front = poly([(x - w / 2, ytop + td), (x + w / 2, ytop + td), (x + w / 2, ytop + td + h), (x - w / 2, ytop + td + h)])
    fm = form(p, front, PAL["crate"], light=L, shade=PAL["crate_sh"], core=None, grad=.7, rim=rimc, rim_dir=rd, rim_px=6, ink=ink, R=30).full()
    for k in range(1, 4):
        yy = ytop + td + h * k / 4
        p.flat(poly([(x - w / 2, yy - h * .035), (x + w / 2, yy - h * .035), (x + w / 2, yy + h * .035), (x - w / 2, yy + h * .035)]), "#1a100c",
               alpha=.9, clip=fm)
    C.mottle(p, fm, (int(x - w / 2), int(ytop), int(x + w / 2), int(ytop + td + h)), "#3a2414", n=8, r=(20, 60), a=.25, seed=seed)
    r_ = np.random.default_rng(seed)
    for _ in range(int(w * h / 4000)):      # wood grain
        gx, gy = r_.uniform(x - w / 2, x + w / 2), r_.uniform(ytop + td, ytop + td + h); ln = r_.uniform(.1, .3) * w
        p.stroke([(gx, gy), (gx + ln, gy + r_.uniform(-3, 3))], r_.uniform(1.5, 3), 1, "#4a2e18", alpha=r_.uniform(.25, .5), clip=fm, taper=(.3, .3))
    for sx in (-1, 1):
        p.stroke([(x + sx * w * .45, ytop + td + 6), (x + sx * w * .45, ytop + td + h - 6)], w * .05, w * .05, mix(PAL["crate"], "#000000", .2),
                 clip=fm, taper=(0, 0))
    return fm

def cloth(p, x, y, w, L, rd, rimc=RIM_LAMP, ink=7, folded=True, d=None):
    """the folded blue-check cloth lying on the crate: a soft slab (x, y = centre of its top)"""
    d = d or w * .2
    top = spline([(x - w / 2, y + d * .1), (x - w * .1, y - d * .5), (x + w / 2, y - d * .2), (x + w * .48, y + d * .7), (x - w * .45, y + d * .9)], t=.4)
    m = form(p, top, PAL["cloth_white"], light=L, shade="#8a94a8", core=.1, rim=rimc, rim_dir=rd, rim_px=4, ink=0, R=30).full()
    check(p, m, (int(x - w), int(y - w), int(x + w), int(y + w)), w * .1, 12, base=PAL["cloth_white"], col=PAL["cloth_blue"], a=.85)
    p.ink(top, ink)
    edge = poly([(x - w * .45, y + d * .9), (x + w * .48, y + d * .7), (x + w * .47, y + d * 1.15), (x - w * .45, y + d * 1.35)])
    em = form(p, edge, PAL["cloth_blue"], light=L, shade="#1a2a4a", core=None, grad=.5, ink=ink, R=6).full()
    return m

def chipped_bowl(p, cx, cy, w, L, rd, rimc=RIM_LAMP, ink=8, content="bone", seed=0):
    """the chipped white enamel bowl with a blue rim; content 'bone' (one big raw knuckle bone) | 'empty'. (cx, cy) the rim centre"""
    ry = w * .2; h = w * .36
    body = spline([(cx - w / 2, cy), (cx - w * .42, cy + h * .7), (cx - w * .3, cy + h), (cx + w * .3, cy + h), (cx + w * .42, cy + h * .7),
                   (cx + w / 2, cy)], t=.5)
    form(p, body, PAL["bowl_enamel"], light=L, shade="#8a8494", core=.12, grad=.75, rim=rimc, rim_dir=rd, rim_px=6, spec=(.4, 10), ink=ink, R=w * .2)
    p.flat(ellipse(cx + w * .25, cy + h * .55, w * .06, h * .16, 10), PAL["bowl_chip"])              # chips in the enamel
    p.flat(ellipse(cx - w * .32, cy + h * .4, w * .04, h * .1), PAL["bowl_chip"])
    form(p, ellipse(cx, cy, w / 2, ry), PAL["bowl_rim"], light=L, shade="#10203a", core=.2, spec=(.4, 10), ink=ink, R=10)
    inn = ellipse(cx, cy + ry * .08, w / 2 - w * .045, ry - w * .04)
    form(p, inn, mix(PAL["bowl_enamel"], "#6a6a7a", .3), light=(.4, .6, .7), shade="#5a5462", core=None, grad=.8, ink=0, R=w * .2)
    p.flat(ellipse(cx - w * .36, cy - ry * .55, w * .05, ry * .18), PAL["bowl_chip"])                # a chip in the rim
    if content == "bone":
        bone(p, cx + w * .02, cy - w * .02, w * .62, -12, L, rd, rimc=rimc, ink=ink * .9, clip_bowl=None)
    return dict(top=(cx, cy - w * .1))

def bone(p, x, y, ln, ang, L, rd, rimc=RIM_LAMP, ink=8, clip_bowl=None, raw=True):
    """ONE big raw knuckle bone: a thick shaft with two knobbly ends, raw red meat traces at the knuckles (never cooked)"""
    a = math.radians(ang); d = np.array([math.cos(a), math.sin(a)]); n = np.array([-d[1], d[0]]); c = np.array([x, y])
    e0, e1 = c - d * ln * .4, c + d * ln * .4
    shaft = D.taper_poly([_pt(e0), _pt(c + n * ln * .02), _pt(e1)], ln * .16, ln * .16, taper=(0, 0))
    knobs = []
    for e, s in ((e0, -1), (e1, 1)):
        for o in (-1, 1):
            knobs.append(ellipse(e[0] + n[0] * o * ln * .09 + d[0] * s * ln * .04, e[1] + n[1] * o * ln * .09 + d[1] * s * ln * .04, ln * .12, ln * .11))
    shp = shaft
    for k in knobs: shp = D.path_union(shp, k)
    m = form(p, shp, PAL["bone"], light=L, shade=PAL["bone_sh"], core=.15, grad=.75, rim=rimc, rim_dir=rd, rim_px=5, spec=(.2, 12), ink=ink, R=ln * .1).full()
    if raw:
        for e in (e0, e1):
            p.flat(ellipse(e[0], e[1], ln * .1, ln * .07), PAL["bone_raw"], alpha=.85, clip=m)
            p.flat(ellipse(e[0] + n[0] * ln * .05, e[1] + n[1] * ln * .05, ln * .04, ln * .03), "#f0c8c0", alpha=.8, clip=m)
        p.flat(ellipse(c[0], c[1] + ln * .03, ln * .12, ln * .035, ang), PAL["bone_raw"], alpha=.5, clip=m)
    return m

def basin(p, cx, cy, w, L, rd, rimc=RIM_LAMP, ink=8, up=True, dent=True):
    """the dented tin basin held / lying upside down (a dome) : cx, cy its rim centre; up=True upside down (dome up)"""
    h = w * .34; ry = w * .14
    if up:
        dome = spline([(cx - w / 2, cy), (cx - w * .4, cy - h * .8), (cx, cy - h), (cx + w * .4, cy - h * .8), (cx + w / 2, cy), (cx, cy + ry)], t=.5)
    else:
        dome = spline([(cx - w / 2, cy), (cx - w * .4, cy + h * .8), (cx, cy + h), (cx + w * .4, cy + h * .8), (cx + w / 2, cy)], t=.5)
    m = form(p, dome, PAL["basin"], light=L, shade=PAL["basin_sh"], core=.15, grad=.8, rim=rimc, rim_dir=rd, rim_px=6, spec=(.55, 9), ink=ink, R=w * .3).full()
    if dent:
        p.multiply(ellipse(cx + w * .18, cy - h * .45 if up else cy + h * .45, w * .1, h * .18, 20), (.55, .55, .62), alpha=.7, blur=4, clip=m)
        p.add(ellipse(cx + w * .14, cy - h * .52 if up else cy + h * .4, w * .05, h * .08, 20), PAL["basin_hi"], alpha=.6, blur=2, clip=m)
    form(p, ellipse(cx, cy, w / 2 + 4, ry * .45), mix(PAL["basin"], "#ffffff", .2), light=L, shade=PAL["basin_sh"], core=None, spec=(.5, 8), ink=ink * .8, R=6)
    return m
