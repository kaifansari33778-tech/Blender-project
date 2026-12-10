"""shots_C.py - Artist C: fish_market shots 16-23 (the builders' workshop: arrival, the sketch, the double-take, the copies) and
25-29, 31 (the sincere close: the notebook, the pages, the soldering lesson, the newcomer). The end card stays the renderer default.

Every drawing of a shot is a full finished picture (cast_C light pass + ONE fixed grade per shot, measured on the shot's reference
drawing, painted colours mixed back inside the hoodie / notebook masks) kept in build/cache_C/. Per frame a shot only places kept
pictures inside cutil_C.cam (scenelib.camera + floor + drift) and draws live dust, smoke and write-ons; source tags are screen-fixed,
outside the camera. Swaps read the beats' drawing / drawing_b + blend (cutil_C.swapped / blend_of) and fall back to the shot list's
beat frames. The shared cast / workshop belong to Artist A (fish_cast.py, read only): until CAST_READY, C's own stand-ins in A's PAL."""
import copy
import sys, os, math
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_C as C
import cutil_C as U
from cast_C import K, D, Plane, form, ellipse, spline, poly, rast, mix, INK, Mask

W, H = 1080, 1920
_MEMO = {}
def _memo(k, fn):
    if k not in _MEMO: _MEMO[k] = fn()
    return copy.deepcopy(_MEMO[k])

RIMC = C.WS_RIM

def pool(pl, x, y, r, far=.35, col=(.55, .4, .3)):
    """the lamp's pool: the plane darkens toward a warm dark away from (x, y)"""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt((xx - x) ** 2 + (yy - y) ** 2) / r
    k = far + (1 - far) * np.exp(-d * d)
    pl.rgb *= np.minimum(1.0, k[..., None] + (1 - k[..., None]) * np.array(col, np.float32) * .25)

def cone_mask(x, y, w0, w1, y1, soft=40):
    """the lamp's beam below the shade (for the rays): a soft trapezoid"""
    m = rast(poly([(x - w0, y), (x + w0, y), (x + w1, y1), (x - w1, y1)])).full()
    m = cv2.GaussianBlur(m, (0, 0), soft)
    yy = np.arange(H, dtype=np.float32)[:, None]
    return (m * np.clip(1 - (yy - y) / (y1 - y + 1), 0, 1) * .6).astype(np.float32)

def ws_light(lamp, tod="afternoon", beam=None, haze=(200, 800), motes=None, k=1.0, extra_glow=()):
    lx, ly = lamp
    col = (1, .74, .46) if tod == "afternoon" else (1, .66, .4)
    L = dict(sun=lamp, glow=[(lx, ly, 560, col, .5 * k, 1.25), (lx, ly, 120, (1, .92, .75), .7 * k, 1.6)] + list(extra_glow),
             haze=[(haze[0], haze[1], "#ffcc90", .12 * k)], bloom=(.8, .36, (1, .82, .6)), vig=.2, vig_col=(.1, .06, .04), warm=.12)
    if beam is not None: L["rays"] = dict(src=lamp, mask=beam, k=.42 * k, length=.55, tint=(1, .8, .55))
    if motes: L["motes"] = dict(box=motes, n=70, seed=int(lx), col="#ffe6c0")
    return L

def smoke(c, f, x, y, s=1.0, seed=0, a=.35, h=220):
    """a live curl of solder smoke rising from (x, y): soft strokes that sway and fade"""
    pt = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeCap=skia.Paint.kRound_Cap)
    pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 4 * s))
    for k in range(3):
        ph = seed + k * 2.1; pa = skia.Path(); pa.moveTo(x, y)
        for i in range(1, 9):
            t = i / 8; yy = y - h * s * t
            xx = x + 26 * s * math.sin(f * .07 + ph + t * 4) * t + k * 8 * s * t
            pa.lineTo(xx, yy)
        pt.setStrokeWidth((6 + 6 * k) * s); pt.setColor4f(skia.Color4f(1, .96, .9, a * (1 - k * .25)))
        c.drawPath(pa, pt)

def dust(c, f, box, n=34, seed=3, col=(1, .9, .72, .6)):
    """sawdust drifting in the lamp's beam (live)"""
    U.motes(c, f, box, n=n, seed=seed, col=col)

def blink_on(st, actor, f, starts):
    return U.blink(st, actor, f, starts)

def keep_of(*planes):
    a = np.zeros((H, W), np.float32)
    for p in planes: a = np.maximum(a, p if isinstance(p, np.ndarray) else p.a)
    return a


# ============================================================================================== SHOT 16
# bench level at the near end: the hero stiff at the bench end clutching the notebook, three builders leaning in to their work
S16_L, S16_RD = (-.35, -.5, .78), (-.4, -.92, 0)
S16_LAMP = (560, 250)
S16_HERO = (735, 640, 160)

def _s16_place(tod="afternoon", seed=16):
    L, rd = S16_L, S16_RD
    bg = Plane(C.WS_WALL); C.ws_wall(bg, seed=seed, dusk=(.25 if tod == "later" else (.5 if tod == "dusk" else 0)))
    C.pegboard(bg, 20, 230, 560, 840, L, rd, seed=seed)
    C.ws_window(bg, 700, 220, 1060, 760, L, tod="dusk" if tod == "dusk" else "afternoon", seed=seed)
    C.shelf(bg, 600, 1100, 860, L, rd, seed=seed + 1)
    C.hanging_lamp(bg, S16_LAMP[0], S16_LAMP[1], 150, L, rd)
    pool(bg, S16_LAMP[0], S16_LAMP[1] + 200, 900, far=.5 if tod == "afternoon" else .4)
    return bg

def bench_front(pl, L, rd, y_top=1060, y_edge=1330, seed=16, vp=(420, 700), drawers=True, rimc=RIMC):
    """the bench seen from bench level along its long side: the top as a wedge (planks toward vp), the thick front lip, a row of
    drawers with metal pulls and blank label cards, then a lower shelf of crates; the lamp's pool on the top, falling off downward"""
    top = poly([(-80, y_top), (1160, y_top), (1160, y_edge), (-80, y_edge)])
    C.wood_planks(pl, top, vp, -900, 1900, y_edge + 500, n=12, seed=seed, L=L)
    m = rast(top).full()
    pl.add(ellipse(540, y_top + 60, 640, 110), "#ffd8a0", alpha=.35, blur=50, clip=m)
    pl.multiply(poly([(-80, y_top), (1160, y_top), (1160, y_top + 10), (-80, y_top + 10)]), (.45, .32, .26), alpha=.7, blur=3, clip=m)
    r_ = np.random.default_rng(seed)
    for _ in range(70):
        x, y = r_.uniform(-40, 1120), r_.uniform(y_top + 10, y_edge - 6)
        pl.flat(ellipse(x, y, r_.uniform(2, 4.5), r_.uniform(1, 2), r_.uniform(0, 180)), "#f2d8a6", alpha=r_.uniform(.5, .9), clip=m)
    lip = poly([(-80, y_edge), (1160, y_edge), (1160, y_edge + 56), (-80, y_edge + 56)])
    form(pl, lip, "#9a6a3e", light=L, shade="#4a2a14", core=None, grad=.4, rim=rimc, rim_dir=(0, -1, 0), rim_px=5, ink=8, R=20)
    lm = rast(lip).full()
    for _ in range(14):
        x = r_.uniform(-40, 1100); pl.stroke([(x, y_edge + 10 + r_.uniform(0, 30)), (x + r_.uniform(60, 200), y_edge + 10 + r_.uniform(0, 36))], 2, 1, "#4a2a14", alpha=.4, clip=lm)
    pl.stroke([(-80, y_edge + 3), (1160, y_edge + 3)], 3, 3, "#ffd8a0", alpha=.7, taper=(0, 0))      # the lit top edge
    y0 = y_edge + 56
    body = poly([(-80, y0), (1160, y0), (1160, 1990), (-80, 1990)])
    pl.flat(body, "#5a3820")
    bm_ = rast(body).full()
    if drawers:
        xs = [-40, 330, 700, 1080]; ys = [y0 + 14, y0 + 200, y0 + 380]
        for i in range(3):
            for j in range(2):
                dx0, dx1, dy0, dy1 = xs[i] + 10, xs[i + 1] - 10, ys[j], ys[j + 1] - 14
                dr = poly([(dx0, dy0), (dx1, dy0), (dx1, dy1), (dx0, dy1)])
                form(pl, dr, mix("#8a5a34", "#a06a3e", r_.uniform(0, 1)), light=L, shade="#3a2010", core=None, grad=.6, ink=7, R=30)
                C.wood_planks(pl, dr, ((dx0 + dx1) / 2 + 4000, (dy0 + dy1) / 2), dx0, dx1, dy1, n=1, seed=i * 3 + j, L=L) if False else None
                for _ in range(4):
                    gy = r_.uniform(dy0 + 14, dy1 - 14); pl.stroke([(dx0 + 20, gy), (dx1 - 20, gy + r_.uniform(-4, 4))], 2, 1, "#3a2010", alpha=.3, taper=(.3, .3))
                hx_ = (dx0 + dx1) / 2
                form(pl, poly([(hx_ - 60, dy0 + 40), (hx_ + 60, dy0 + 40), (hx_ + 56, dy0 + 62), (hx_ - 56, dy0 + 62)]), "#c8ccd4", light=L, shade="#4a4e58",
                     core=.1, spec=(.5, 10), ink=5, R=6)
                pl.multiply(poly([(hx_ - 60, dy0 + 62), (hx_ + 60, dy0 + 62), (hx_ + 56, dy0 + 74), (hx_ - 56, dy0 + 74)]), (.4, .3, .25), alpha=.6, blur=4)
                card = poly([(hx_ - 40, dy0 + 90), (hx_ + 40, dy0 + 90), (hx_ + 40, dy0 + 130), (hx_ - 40, dy0 + 130)])
                form(pl, card, "#ece2cc", light=L, shade="#9a8a70", core=None, ink=4, R=4)
                pl.stroke([(hx_ - 26, dy0 + 110), (hx_ + 18, dy0 + 110)], 3, 3, "#6a5a4a", alpha=.5, taper=(.2, .2))
        yb = ys[-1]
        pl.flat(poly([(-80, yb), (1160, yb), (1160, 1990), (-80, 1990)]), "#3a2414")
        for k, x in enumerate((40, 360, 690)):        # crates of offcuts on the low shelf
            cr = poly([(x, yb + 40), (x + 260, yb + 40), (x + 260, 1990), (x, 1990)])
            form(pl, cr, "#a87a48", light=L, shade="#4a3018", core=None, grad=.5, ink=7, R=20)
            for t in (.3, .6): pl.stroke([(x, yb + 40 + (1990 - yb) * t), (x + 260, yb + 40 + (1990 - yb) * t)], 6, 6, "#5a3a1a", alpha=.6, taper=(0, 0))
            for q in range(4):
                ox = x + 30 + q * 55
                form(pl, poly([(ox, yb + 44), (ox + 26, yb + 44), (ox + 22, yb - 60 - q * 14), (ox + 4, yb - 54 - q * 14)]), mix("#c89a5e", "#e0b880", q / 4),
                     light=L, shade="#6a4a26", core=.1, ink=5, R=6)
    yy = np.arange(H, dtype=np.float32)[:, None]
    pl.multiply(Mask((np.clip((yy - y0) / 560, 0, 1) * .5 * np.ones((1, W), np.float32) * bm_).astype(np.float32), 0, 0), (.42, .3, .24))
    K.mottle(pl, bm_, (-80, y0, 1160, 1990), "#2a1408", n=16, r=(60, 200), a=.2, seed=seed + 5)
    return m

def _builders_low(fg, front, L, rd, tod="afternoon", work=False, blink=False, y_top=1060):
    """the three builders behind the bench, leaning in (tinkerer soldering the robot, planner half turned to the board, maker measuring).
    Bodies on fg (behind the bench), forearms, hands and their work on front (on the bench top)."""
    sp_ = lambda **k: dict(dict(eyes="closed" if blink else "open"), **k)
    mx, my, mr = 545, 650, 88
    C.fm_body(fg, "maker", mx, my, mr, 18, 18, sp_(lid=.35, look=(.2, .6), brows="calm", mouth="flat"), L, rd, ink=9, bottom=6, lean=10)
    px, py, pr = 345, 590, 94
    work_yaw = -62 if work else -24
    C.fm_body(fg, "planner", px, py, pr, work_yaw, 14 if not work else 4,
              sp_(lid=.2, look=(-.6, .1) if work else (.1, .7), brows="raised" if work else "calm", mouth="talk" if work else "flat"), L, rd, ink=9, bottom=6, lean=-10)
    tx, ty, tr = 150, 660, 98
    C.fm_body(fg, "tinkerer", tx, ty, tr, 24, 20, sp_(lid=.3, look=(.3, .8), brows="calm", mouth="flat", tilt=4), L, rd, ink=10, bottom=6, lean=14)
    # on the bench: the robot, the prototype; arms reaching over the bench edge
    C.robot(front, 250, y_top + 120, 130, L, rd, eyes_on=True, yaw=.3)
    C.cardboard(front, 520, y_top + 130, 130, L, rd, seed=3)
    for x_, y_ in ((80, y_top + 60), (700, y_top + 40)):
        front.multiply(ellipse(x_ + 20, y_ + 40, 90, 18), (.45, .32, .26), alpha=.5, blur=8)
    C.fm_arm(front, "maker", (mx - mr * 1.0, my + mr * 1.45), (455, y_top + 40), L, rd, r=mr, ink=9, bend=-.15, roll=.55)
    C.fm_arm(front, "maker", (mx + mr * .95, my + mr * 1.45), (610, y_top + 30), L, rd, r=mr, ink=9, bend=.15, roll=.55)
    front.stroke([(462, y_top + 40), (600, y_top + 32)], 10, 10, "#e8c43a", taper=(0, 0))
    for k in range(7): front.stroke([(472 + k * 19, y_top + 34), (472 + k * 19, y_top + 44)], 2, 2, "#3a2a10", taper=(0, 0))
    hand = (395, y_top + 20) if not work else (250, 870)
    C.fm_arm(front if not work else fg, "planner", (px - pr * 1.0, py + pr * 1.45), hand, L, rd, r=pr, ink=9, bend=-.2 if not work else -.45)
    if work:     # pointing up at the board off the left edge (behind the tinkerer's head)
        pass
    tip = C.soldering_iron(front, 215, y_top + 30, 120, -20, L, rd, hot=True)
    C.fm_arm(front, "tinkerer", (tx + tr * .95, ty + tr * 1.45), (215, y_top + 30), L, rd, r=tr, ink=10, bend=.2, roll=.5)
    C.fm_arm(front, "tinkerer", (tx - tr * .9, ty + tr * 1.45), (110, y_top + 80), L, rd, r=tr, ink=10, bend=-.15, roll=.5)
    if work:
        for a in range(8):
            ang = a / 8 * 6.283; front.stroke([tip, (tip[0] + math.cos(ang) * 38, tip[1] + math.sin(ang) * 38)], 5, 1, "#fff0b0", taper=(0, .8))
        front.add(ellipse(tip[0], tip[1], 30, 30), "#ffe0a0", alpha=.9, blur=6)
    return tip

def _hero_clutch(fg, L, rd, hx, hy, r, yaw=-32, state="ring", blink=False, spec=None, builder=False, newcomer=False):
    """the stiff clutch: shoulders up, elbows locked to the sides, both ball hands pressing the notebook flat to his chest.
    Arms first, then the notebook over the forearms, then the ball hands on its edges (held props sink into the ball)."""
    who = "newcomer" if newcomer else "hero"
    sp = dict(eyes="closed" if blink else "open", lid=.05, brows="up", mouth="flat", mouth_w=.6, look=(-.15, 0) if yaw < 0 else (.15, 0), tilt=-4)
    if spec: sp.update(spec)
    out = C.fm_body(fg, who, hx, hy, r, yaw, -2, sp, L, rd, ink=13, bottom=7.5, hunch=.55, builder=builder)
    lat = 1 if yaw >= 0 else -1
    cx, cy, w, h = hx + lat * r * .28, hy + r * 1.62, r * 1.25, r * 1.62
    quad = [(cx - w / 2 + 8, cy - h / 2), (cx + w / 2 + 6, cy - h / 2 + 8), (cx + w / 2 - 4, cy + h / 2 + 6), (cx - w / 2, cy + h / 2)]
    hr = r * .3
    hands = [(cx - w * .5 - hr * .15, cy + h * .12), (cx + w * .5 + hr * .15, cy + h * .02)]
    for sg, sh, hd in ((-1, out["sh_l"], hands[0]), (1, out["sh_r"], hands[1])):
        C.fm_arm(fg, who, (sh[0] + sg * r * .05, sh[1]), (hd[0], hd[1] + r * .2), L, rd, r=r, hr=hr, ink=12, bend=-.12 * sg)
    img = C.nb_cover_img(state, 480, 620) if not newcomer else C.nb_cover_img("clean", 480, 620, title=False)
    nbm = C.notebook_block(fg, quad, 12, L, rd, img=img, down=(.6 * lat, .6))
    for hd in hands:
        C.hand_only(fg, hd[0], hd[1], hr, L, rd, ink=12)
    return out, nbm, quad

def _s16_build(work=False, blink=False):
    L, rd = S16_L, S16_RD
    bg = _memo("s16bg", _s16_place)
    mid = Plane(); front = Plane()
    _builders_low(mid, front, L, rd, work=work, blink=blink)
    hero = Plane(); hx, hy, r = S16_HERO
    out, nbm, _ = _hero_clutch(hero, L, rd, hx, hy, r, blink=blink)
    bench = Plane(); bench_front(bench, L, rd)
    C.mug(front, 960, 1250, 80, L, rd); C.pencil(front, 700, 1240, 860, 1290, 9, L, rd)
    for x_ in (40, 700):
        C.pencil(front, x_, 1300, x_ + 120, 1280, 8, L, rd, col="#2a8a5a")
    D.silhouette_rim(hero, (-.2, -1), RIMC, width=12, k=.7)
    D.silhouette_rim(mid, (.3, -1), RIMC, width=8, k=.6)
    hero.multiply(poly([(300, 980), (1100, 980), (1100, 1070), (300, 1070)]), (.55, .42, .36), alpha=.5, blur=18)
    beam = cone_mask(S16_LAMP[0], S16_LAMP[1] + 30, 80, 460, 1300)
    occl = np.clip(cv2.GaussianBlur(np.maximum(hero.a, mid.a * .6), (0, 0), 6), 0, 1)
    Lp = ws_light(S16_LAMP, beam=beam, haze=(150, 800), motes=(250, 300, 900, 950))
    keep = hero.a * (1 - bench.a) * (1 - front.a)
    return [(bg, dict(blur=3.0)), (mid, dict(blur=1.0)), (hero, {}), (bench, {}), (front, {})], Lp, occl, keep

def _s16_states():
    g = {"base": dict(), "work": dict(work=True), "blink": dict(blink=True)}
    return U.step_states("s16", _s16_build, g, deps=(_s16_build, _s16_place, bench_front, _builders_low, _hero_clutch, pool, cone_mask, ws_light),
                         v=1, median=40.0, ref="base", keep=.55)

def shot16(c, f, st):
    S = _s16_states()
    work = U.swapped(st, "builders", ("work_beat",), 1607, f)
    key = "work" if work else ("blink" if U.blink(st, "hero", f, (1630,)) else "base")
    with U.cam(c, st, drift=(0, 8)):
        C.put(c, S[key])
        smoke(c, f, 175, 975, .8, seed=1, a=.3 if not work else .45, h=200)
    dust(c, f, (250, 300, 900, 950))


# ============================================================================================== the shot table
import placeholder as PH
SHOTS = PH.shots_for("C")
SHOTS.update({16: shot16})
