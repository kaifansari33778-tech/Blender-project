"""shots_C.py - Artist C: fish_market shots 16-23 (the builders' workshop: arrival, the sketch, the double-take, the copies) and
25-29, 31 (the sincere close: the notebook, the pages, the soldering lesson, the newcomer). The end card stays the renderer default.

The ROOM is Artist A's workshop (fish_cast.Workshop, read only), ray-cast once per shot camera and kept (cache_C/ws_*.npz, keyed on
fish_cast.py's source); the PEOPLE are A's cast (fish_cast.hero / person / notebook), painted per shot in screen space over that plate.
What of the room stands nearer than a figure (the bench top in front of a seated builder) is cut from the plate by its depth and laid
over the figure (front_of). Props A does not own (glue gun, soldering iron, the opened pages of 28) come from cast_C.

Every drawing of a shot is a full finished picture (light pass + ONE fixed grade per shot, measured on the reference drawing, painted
colours mixed back inside the figures' masks) kept in build/cache_C/. Per frame a shot only places kept pictures inside cutil_C.cam
(scenelib.camera + floor + drift) and draws live smoke, sparks, dust and write-ons; source tags are screen-fixed, outside the camera.
Eased moves (the quiet zone 2441-3188) are lerped by the beats' blend in quantised kept steps, never past 1 (no overshoot)."""
import copy, hashlib
import sys, os, math
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_C as C
import cutil_C as U
import fish_cast as FC
from cast_C import D, Plane, form, ellipse, spline, poly, rast, mix, Mask

W, H = 1080, 1920
HS = FC.HSPEC
RIMC = "#ffc888"
CACHE = os.path.join(HERE, "cache_C")
os.makedirs(CACHE, exist_ok=True)

# ============================================================================================== the room plate
_FCSRC = []
def _fc_hash():
    if not _FCSRC: _FCSRC.append(hashlib.sha1(open(os.path.join(HERE, "fish_cast.py"), "rb").read()).hexdigest()[:12])
    return _FCSRC[0]

_PL = {}
def plate(eye, target, f, tod="afternoon", board="lines", hide=None, clean=False, up=(0, 1, 0), lamp=None, cy=960.0):
    """A's workshop seen from (eye -> target, focal f): dict(img, depth, cam). Ray-cast once, kept as npz."""
    key = hashlib.sha1(repr((_fc_hash(), eye, target, f, tod, board, hide, clean, up, lamp) + ((cy,) if cy != 960.0 else ())).encode()).hexdigest()[:14]
    if key in _PL: return _PL[key]
    path = os.path.join(CACHE, "ws_" + key + ".npz")
    cam = FC.WSCam("C", eye, target, f, up=up, cy=cy)
    if os.path.exists(path):
        z = np.load(path); out = dict(img=z["img"].astype(np.float32), depth=z["depth"].astype(np.float32))
    else:
        ws = FC.Workshop(clean=clean)
        r = ws.render(cam, tod, board=board, hide=(() if hide is None else hide), lamp=lamp)
        out = dict(img=r["img"].astype(np.float32), depth=np.minimum(r["depth"], 100).astype(np.float32))
        np.savez_compressed(path, img=out["img"].astype(np.float16), depth=out["depth"].astype(np.float16))
    out["cam"] = cam
    _PL[key] = out
    return out

def plane_of(img, a=None):
    p = Plane(); p.a = np.ones((H, W), np.float32) if a is None else a.astype(np.float32)
    p.rgb = (img * p.a[..., None]).astype(np.float32); return p

def front_of(pt, t, soft=1.2):
    """the part of the room plate nearer than distance t (the bench top in front of a figure), as a plane to lay over that figure"""
    a = (pt["depth"] < t).astype(np.float32)
    if soft: a = cv2.GaussianBlur(a, (0, 0), soft)
    return plane_of(pt["img"], a)

def wsL(pt, tod="afternoon", k=1.0, haze=(150, 900), motes=None, beam=True, extra_glow=(), win=0.0, warm=.12, face=None):
    """the depthlight pass for a workshop plate: glows on the lamps that are in frame (A's WS_LAMPS projected), the beam under the
    nearest one, haze, and for dusk a soft glow on the window"""
    cam = pt["cam"]; pts = []
    for P in FC.WS_LAMPS:
        if cam.depth(P) > .15:
            x, y = cam.pt(P)
            if -300 < x < W + 300 and -400 < y < H: pts.append((x, y, cam.depth(P)))
    pts.sort(key=lambda q: q[2])
    col = (1, .74, .46) if tod in ("afternoon", "later") else (1, .64, .38)
    glow = []
    for i, (x, y, dd) in enumerate(pts):
        kk = k * (1.0 if i == 0 else .6)
        if face is not None and abs(x - face[0]) < face[2] * 1.6 and y > face[1] - face[2] * 2.2:
            y = min(y, face[1] - face[2] * 2.2); glow += [(x, y, 380, col, .3 * kk, 1.25)]
        else:
            glow += [(x, y, 520, col, .42 * kk, 1.25), (x, y, 110, (1, .92, .75), .6 * kk, 1.6)]
    if win:
        x0, x1, y0, y1 = FC.WS_WIN; Pw = ((x0 + x1) / 2, (y0 + y1) / 2, FC.WZ)
        if cam.depth(Pw) > .2:
            wx, wy = cam.pt(Pw); glow.append((wx, wy, 620, (1, .58, .4), .3 * win, 1.2))
    glow += list(extra_glow)
    src = (pts[0][0], pts[0][1]) if pts else (540, -300)
    L = dict(sun=src, glow=glow, haze=[(haze[0], haze[1], "#ffc890", .1 * k)], bloom=(.8, .34, (1, .8, .58)), vig=.22,
             vig_col=(.1, .06, .04), warm=warm)
    if beam and pts:
        x, y = src
        m = rast(poly([(x - 70, y + 30), (x + 70, y + 30), (x + 520, y + 1300), (x - 520, y + 1300)])).full()
        m = cv2.GaussianBlur(m, (0, 0), 50)
        yy = np.arange(H, dtype=np.float32)[:, None]
        m = (m * np.clip(1 - (yy - y) / 1300.0, 0, 1) * .55).astype(np.float32)
        L["rays"] = dict(src=src, mask=m, k=.35 * k, length=.5, tint=(1, .8, .55))
    if motes: L["motes"] = dict(box=motes, n=60, seed=7, col="#ffe6c0")
    return L

def hero_sh(hx, hy, r, yaw, which="near", shrug=0.0):
    return FC._anchors(hx, hy, r, yaw, shrug)[which]

def bot(hy, r): return (1990.0 - hy) / r + .3

def rim_dir(hx, hy, src):
    v = np.array([src[0] - hx, src[1] - hy], float); v /= (np.linalg.norm(v) + 1e-6)
    return (float(v[0]), float(v[1]), 0.0)

# figure light: the room light is behind (rim); a warm front fill from the camera side, a little from the left
LF = (-.3, -.35, .88)
LD = (-.25, -.3, .9)

def keep_of(*planes):
    a = np.zeros((H, W), np.float32)
    for p in planes: a = np.maximum(a, p if isinstance(p, np.ndarray) else p.a)
    return a

def occl_of(*planes, k=None):
    a = np.zeros((H, W), np.float32)
    for i, p in enumerate(planes): a = np.maximum(a, p.a * (1 if k is None else k[i]))
    return np.clip(cv2.GaussianBlur(a, (0, 0), 6), 0, 1)

def soft_rim(pl, d=(-.2, -1), w=12, k=.7):
    D.silhouette_rim(pl, d, RIMC, width=w, k=k)

def q(x, n=4): return round(max(0.0, min(1.0, float(x))) * n) / n
def lerp(a, b, t): return a + (b - a) * t
def lp(a, b, t): return tuple(lerp(x, y, t) for x, y in zip(a, b))

def act(st, aid): return (st.get("actors") or {}).get(aid) or {}
def chv(st, aid, name, default=0.0):
    v = act(st, aid).get(name)
    return default if v is None else float(v)
def toward(st, aid, name, frame=None, f=None):
    """how far `aid` has gone to drawing `name`: the beats' blend (0..1, clamped: no overshoot), 1 once it is the drawing"""
    b = U.blend_of(st, aid, name)
    if b is not None: return b
    a = act(st, aid)
    if a.get("drawing") or a.get("drawing_b"): return 0.0
    return 1.0 if (frame is not None and f is not None and f >= frame) else 0.0
def dy_of(st, aid): return chv(st, aid, "dy", 0.0)

def smoke(c, f, x, y, s=1.0, seed=0, a=.35, h=220):
    """a live curl of solder smoke rising from (x, y)"""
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

def add_glow(c, x, y, r, col=(1, .7, .35), a=.5):
    pt = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kPlus)
    pt.setShader(skia.GradientShader.MakeRadial((x, y), r, [skia.Color4f(col[0], col[1], col[2], a), skia.Color4f(col[0], col[1], col[2], 0)]))
    c.drawCircle(x, y, r, pt)

def spark(c, x, y, k):
    if k <= 0: return
    pt = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeCap=skia.Paint.kRound_Cap, StrokeWidth=4)
    for a in range(8):
        ang = a / 8 * 6.283 + .3; L_ = 22 + 26 * k
        pt.setColor4f(skia.Color4f(1, .95, .7, .9 * k))
        c.drawLine(x + math.cos(ang) * 8, y + math.sin(ang) * 8, x + math.cos(ang) * L_, y + math.sin(ang) * L_, pt)
    add_glow(c, x, y, 70, (1, .8, .45), .6 * k)

def put(c, S, key):
    C.put(c, S[key])

def states(name, build, grid, deps, ref, median=40.0, keep=.55, v=1):
    return U.step_states(name, build, grid, deps=tuple(deps) + (plate, front_of, wsL, plane_of), v=v, median=median, ref=ref, keep=keep,
                         extra=_fc_hash(), deep=True)

def plain_book(p, quad, L, rd, ink=8):
    """her own notebook: plain kraft, no words, a black elastic band, the page block edge under it"""
    qq = np.array(quad, float)
    form(p, poly([tuple(v + np.array([8, 12])) for v in qq]), "#efe4cc", light=L, shade="#a89a7a", core=None, ink=ink * .8, R=8)
    form(p, poly([tuple(v) for v in qq]), FC.PAL["notebook"], light=L, shade=FC.PAL["notebook_sh"], core=None, grad=.5, rim=RIMC, rim_dir=rd,
         rim_px=4, ink=ink, R=10)
    m = rast(poly([tuple(v) for v in qq])).full()
    K_ = qq[1] + (qq[2] - qq[1]) * 0; e0 = qq[0] + (qq[1] - qq[0]) * .82; e1 = qq[3] + (qq[2] - qq[3]) * .82
    p.stroke([tuple(e0), tuple(e1)], 14, 14, FC.PAL["elastic"], taper=(0, 0), clip=m)
    C.K.mottle(p, m, tuple(int(v) for v in (qq[:, 0].min(), qq[:, 1].min(), qq[:, 0].max(), qq[:, 1].max())), "#5a3a1a", n=6, r=(20, 60), a=.12, seed=3)

def clutch(p, who, hx, hy, r, yaw, spec, L, rd, nb_state="ring", view="cover", mirror=False, reach=0.0, reach_to=None, look="plain",
           bottom=7.5, nb_w=None):
    """the stiff statue clutch (A's frame-1 pose, scaled): shoulders up, elbows locked, both ball hands pressing the notebook flat to
    the chest. reach 0..1 eases the NEAR hand (screen right for the newcomer's mirrored pose) off the book toward reach_to."""
    k = r / 180.0; sg = -1 if mirror else 1
    def P(x, y): return (hx + sg * (x - 600) * k, hy + (y - 560) * k)
    shL, hL = P(408, 712), P(418, 1020); shR, hR = P(792, 705), P(768, 1008)
    hr = 50 * k
    if mirror: shL, shR, hL, hR = shR, shL, hR, hL      # keep L = screen-left
    hand_R = hR
    if reach > 0 and reach_to is not None:
        hand_R = lp(hR, reach_to, reach)
    arms = [dict(sh=shL, hand=hL, bend=.1 * sg, hr=hr), dict(sh=shR, hand=hand_R, bend=-.1 * sg - .12 * reach, hr=hr)]
    nbq = FC.nb_quad(*P(592, 905), (nb_w or 380) * k, -2.0 * sg, persp=(.02 * sg, 0))
    def prop(pp):
        if view == "plain": plain_book(pp, nbq, L, rd)
        else: FC.notebook(pp, nbq, L, rd, nb_state, view=view)
    fn = FC.hero if who == "hero" else (lambda *a, **kw: FC.person(a[0], who, *a[1:], **kw))
    kw = dict(look=look) if who == "hero" else {}
    out = fn(p, hx, hy, r, yaw, 4, spec, L, rd, ink=12, bottom=max(bottom, bot(hy, r)), shrug=.75 * (1 - .4 * reach), w=1.18,
             arms=[dict(a, front=False) for a in arms], prop=prop, **kw)
    # the ball hands over the book (sunk on its lower corners); the reaching one leaves it
    FC.ball(p, hL[0], hL[1] + 2, hr, L, rd)
    if reach < .5: FC.ball(p, hand_R[0], hand_R[1] + 2, hr, L, rd)
    else:
        FC.ball(p, hand_R[0], hand_R[1], hr, L, rd)
    return out, nbq


# ============================================================================================== SHOT 16
# bench level at the near end: the hero stiff at the end of the bench clutching the notebook, three builders leaning in to their work
CAM16 = ((2.8, 1.22, 0.0), (2.95, 1.1, 3.5), 860)
T_BUILD = 2.3          # builders' distance: the bench top nearer than this lies over their bodies

def builders_low(mid, front, L, pt, work=False, blink=False, tod="afternoon", soft=False):
    """the three builders behind the bench, leaning in (tinkerer soldering the robot, planner, maker measuring the cardboard).
    Bodies on mid (cut by the bench top), forearms, hands and work on front (over the bench top)."""
    src = wsL(pt, tod)["sun"]
    eye = lambda **kw: HS(**dict(dict(eyes="closed" if blink else "open"), **kw))
    tx, ty, tr = 175, 800, 100
    rd = rim_dir(tx, ty, src)
    FC.person(mid, "tinkerer", tx, ty, tr, 30, 24, eye(lid=.3, look=(.3, .8), mouth="flat"), L, rd, ink=10, bottom=6, lean=10)
    px, py, pr = 455, 760, 96
    rd = rim_dir(px, py, src)
    FC.person(mid, "planner", px, py, pr, -55 if work else -18, 4 if work else 18,
              eye(lid=.2, look=(-.7, -.1) if work else (.1, .8), brows="raised" if work else "calm", mouth="talk" if work else "flat"),
              L, rd, ink=10, bottom=6, lean=-6)
    mx, my, mr = 330, 860, 84
    rd = rim_dir(mx, my, src)
    FC.person(mid, "maker", mx, my, mr, -12, 26, eye(lid=.35, look=(.1, .9), mouth="flat"), L, rd, ink=9, bottom=5, lean=6)
    # on the bench top: the robot, the cardboard prototype, their forearms and hands
    yb = 1080
    C.robot(front, 250, yb + 10, 110, L, rd, eyes_on=True, yaw=.3)
    C.cardboard(front, 440, yb + 20, 100, L, rd, seed=3)
    tip = C.soldering_iron(front, 205, yb - 40, 95, -25, L, rd, hot=True)
    FC.sleeve(front, (tx + tr * 1.0, ty + tr * 1.4), (205, yb - 40), L, rd, tr * .3, ink=10, col=FC.PAL["tinkerer_shirt"], shade="#7a3018", roll=.5, bend=.38)
    FC.sleeve(front, (tx - tr * .9, ty + tr * 1.4), (110, yb + 40), L, rd, tr * .3, ink=10, col=FC.PAL["tinkerer_shirt"], shade="#7a3018", roll=.5, bend=-.35)
    FC.sleeve(front, (mx + mr * .9, my + mr * 1.4), (400, yb - 8), L, rd, mr * .3, ink=9, col="#8a8e94", shade="#4a4e58", bend=-.38)
    front.stroke([(330, yb - 6), (430, yb - 14)], 9, 9, "#e8c43a", taper=(0, 0))      # the maker's tape measure along the box
    hand = (560, yb - 30) if not work else (640, 700)
    FC.sleeve(front if not work else mid, (px + pr * 1.0, py + pr * 1.4), hand, L, rd, pr * .3, ink=10, col=FC.PAL["planner_denim"],
              shade="#2a3a5a", roll=.62, bend=-.4 if not work else .4)
    if not work:
        FC.marker_2d(front, (hand[0] - 10, hand[1] + 6), (hand[0] + 40, hand[1] + 22), 14, L, rd)
    return tip

def _s16_build(work=False, blink=False, hero_blink=False):
    pt = plate(*CAM16, tod="afternoon")
    bg = plane_of(pt["img"]); mid = Plane(); front = Plane(); hero = Plane()
    tip = builders_low(mid, front, LF, pt, work=work, blink=blink)
    near = front_of(pt, T_BUILD)
    hx, hy, r = 775, 630, 215
    src = wsL(pt)["sun"]; rd = rim_dir(hx, hy, src)
    sp = HS(eyes="closed" if hero_blink else "open", lid=.06, brows="up", mouth="flat", mouth_w=.6, look=(-.25, 0), tilt=-3)
    clutch(hero, "hero", hx, hy, r, -24, sp, LF, rd, nb_state="ring")
    soft_rim(hero, (-.3, -1), 12, .7); soft_rim(mid, (.2, -1), 8, .55)
    Lp = wsL(pt, motes=(120, 300, 700, 1000))
    return [(bg, dict(blur=2.0)), (mid, dict(blur=1.0)), (near, dict(blur=.6)), (front, dict(blur=.6)), (hero, {})], Lp, occl_of(hero, mid, k=(1, .6)), hero.a

def _s16():
    g = {"base": dict(), "work": dict(work=True), "blink": dict(hero_blink=True), "work_blink": dict(work=True, hero_blink=True)}
    return states("s16", _s16_build, g, (_s16_build, builders_low, clutch), "base", median=40)

def shot16(c, f, st):
    S = _s16()
    work = U.swapped(st, "builders", ("work_beat",), 1616, f)
    bl = U.blink(st, "hero", f, (1640,))
    key = ("work_blink" if bl else "work") if work else ("blink" if bl else "base")
    sp = float((st.get("light") or {}).get("spark", 1.0 if 1616 <= f < 1620 else 0.0) or 0.0)
    with U.cam(c, st):
        C.put(c, S[key])
        if work:
            smoke(c, f, 205 - 40, 1040, .7, seed=1, a=.3 * min(1, (f - 1612) / 12), h=200)
        spark(c, 165, 1045, sp)


# ============================================================================================== SHOT 17
# high over the bench: the hero's open notebook, the planner's ball hand with the marker drawing a diagram in it, both faces looking down
CAM17 = ((2.55, 2.55, 1.0), (2.9, .92, 2.35), 1150)

def high_face(p, who, hx, hy, r, spec, L, rd, flip=False, look="builder", bottom=3.2, yaw=0, pitch=38, arms=()):
    """a face seen from above, leaning in over the work from the far side of the bench (the top of the frame): the shoulders lie
    BEHIND the head (higher in the frame, partly hidden by it), the face upright and tipped down into the work (crown, brows, nose,
    mouth, foreshortened). flip is ignored (kept for the call sites)."""
    kw = dict(look=look) if who == "hero" else {}
    fn = FC.hero if who == "hero" else (lambda *a, **k: FC.person(a[0], who, *a[1:], **k))
    fn(p, hx - yaw * .4, hy - r * 1.55, r * 1.02, yaw, 0, spec, L, rd, ink=11, bottom=2.4, head=False, arms=arms, hunch=.6, **kw)
    tmp = Plane()
    fn(tmp, hx, hy, r, yaw, pitch, spec, L, rd, ink=11, bottom=1.6, hunch=.6, **kw)
    m = rast(ellipse(hx, hy - r * .05, r * 1.32, r * 1.2), pad=4).full()
    m = cv2.GaussianBlur(m, (0, 0), 1.5)
    t2 = Plane(); t2.rgb = tmp.rgb * m[..., None]; t2.a = tmp.a * m
    al = t2.a[..., None]; p.rgb = p.rgb * (1 - al) + t2.rgb; p.a = p.a + t2.a * (1 - p.a)

def open_spread(p, quad, L, rd, img, thick=10):
    """an open notebook lying on the bench: page block + the spread image in the quad"""
    qq = np.array(quad, float); cx, cy = qq.mean(0)
    p.multiply(ellipse(cx + 14, cy + 22, np.ptp(qq[:, 0]) * .56, np.ptp(qq[:, 1]) * .6), (.42, .3, .24), alpha=.6, blur=18)
    form(p, poly([tuple(v + np.array([0, thick])) for v in qq]), "#e8dcc4", light=L, shade="#9a8a6a", core=None, ink=6, R=8)
    form(p, poly([tuple(v + np.array([0, thick * 1.5])) for v in qq]), FC.PAL["notebook"], light=L, shade=FC.PAL["notebook_sh"], core=None, ink=6, R=8)
    C.place_img(p, img, [tuple(v) for v in qq])
    p.ink(poly([tuple(map(float, v)) for v in qq]), 5)

def bench_clutter(p, L, rd, seed=17, y0=1180):
    """the bench top below the notebook: a steel rule, pencils, a screwdriver, the glue gun, a coil of solder, wood shavings"""
    rr = np.random.default_rng(seed)
    p.multiply(ellipse(560, 1500, 700, 380), (.82, .72, .66), alpha=.45, blur=90)
    y0 = y0 + 300
    rule = poly([(120, y0 + 140), (700, y0 + 60), (706, y0 + 100), (126, y0 + 180)])
    form(p, rule, "#c8ccd4", light=L, shade="#5a5e68", core=.1, spec=(.5, 10), ink=6, R=4)
    for k in range(24):
        t = k / 24; x = 126 + t * 575; y = y0 + 178 - t * 80
        p.stroke([(x, y), (x, y - (14 if k % 4 == 0 else 8))], 2, 2, "#2a2a30", alpha=.8, taper=(0, 0))
    C.pencil(p, 640, y0 + 250, 900, y0 + 210, 14, L, rd)
    C.pencil(p, 180, y0 + 300, 420, y0 + 330, 14, L, rd, col="#2a8a5a")
    C.mug(p, 930, y0 - 240, 70, L, rd)
    form(p, poly([(760, y0 + 330), (980, y0 + 400), (970, y0 + 424), (750, y0 + 354)]), "#c8ccd4", light=L, shade="#4a4e58", core=.1, spec=(.5, 8), ink=6, R=4)
    form(p, poly([(640, y0 + 290), (770, y0 + 340), (750, y0 + 390), (620, y0 + 340)]), "#d8a020", light=L, shade="#7a5010", core=.1, ink=7, R=14)
    C.glue_gun(p, 300, y0 + 440, 150, 160, L, rd, glow=False)
    for k in range(3):
        p.stroke([(860 + 44 * math.cos(t) * (1 - k * .2), y0 + 480 + 30 * math.sin(t) * (1 - k * .2)) for t in np.linspace(0, 6.1, 30)], 5, 5, "#9aa0a8", alpha=.9, taper=(0, 0))
    for _ in range(26):      # pale wood shavings: small open curls
        x, y = rr.uniform(60, 1020), rr.choice([rr.uniform(1110, 1270), rr.uniform(1460, 1890)]); s_ = rr.uniform(10, 24); a0 = rr.uniform(0, 6.28)
        p.stroke([(x + s_ * math.cos(a0 + t) * (1 - t / 9), y + s_ * .6 * math.sin(a0 + t) * (1 - t / 9)) for t in np.linspace(0, 4.6, 14)],
                 6, 3, "#f0d098", alpha=.9, taper=(.2, .5))
        p.stroke([(x + s_ * math.cos(a0 + t) * (1 - t / 9), y + s_ * .6 * math.sin(a0 + t) * (1 - t / 9)) for t in np.linspace(0, 4.6, 14)],
                 1.5, 1, "#8a5a2a", alpha=.6, taper=(.2, .5))

def _s17_build(write=1.0, slide=0.0, brows=False, blink=False):
    pt = plate(*CAM17, tod="later", hide=("lampshade", "cord", "bulb"))
    bg = plane_of(pt["img"]); fg = Plane(); faces = Plane(); props = Plane()
    bench_clutter(props, LD, (0, -1, 0))
    # the open notebook; on the slide (eased) it travels back across the bench to the hero (right and down, a small turn)
    base = np.array([(220, 700), (830, 690), (880, 1060), (170, 1075)], float)
    a = math.radians(8 * slide); Rm = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
    cen = base.mean(0); quad = [tuple(Rm @ (v - cen) + cen + np.array([150, 70]) * slide) for v in base]
    open_spread(fg, quad, LD, (0, -1, 0), C.spread_img("sketching", 900, 620, k=write))
    if slide <= 0:
        # the planner's ball hand with the marker on the right page
        hand = (560 + 200 * write, 820 + 90 * math.sin(write * 5))
        FC.sleeve(fg, (360, 560), hand, LD, (0, -1, 0), 46, ink=10, col=FC.PAL["planner_denim"], shade="#2a3a5a", roll=.62, bend=-.3)
        FC.marker_2d(fg, (hand[0] + 8, hand[1] + 20), (hand[0] + 40, hand[1] - 50), 16, LD, (0, -1, 0))
        FC.ball(fg, hand[0], hand[1], 46, LD, (0, -1, 0))
    else:
        # both his ball hands push the book across by its near edge
        q = np.array(quad)
        for t_ in (.35, .7):
            h = tuple(q[0] + (q[3] - q[0]) * t_ + np.array([-10, 0]))
            FC.sleeve(fg, (330 - 60 * (t_ > .5), 560), h, LD, (0, -1, 0), 46, ink=10, col=FC.PAL["planner_denim"], shade="#2a3a5a", roll=.62,
                      bend=-.3 if t_ < .5 else .3)
            FC.ball(fg, h[0], h[1], 46, LD, (0, -1, 0))
    if brows:
        # his hand comes in to take it
        q = np.array(quad); h = tuple(q[1] + (q[2] - q[1]) * .3 + np.array([10, 0]))
        FC.sleeve(fg, (860, 560), h, LD, (0, -1, 0), 46, ink=10, col=FC.PAL["hoodie"], shade=FC.PAL["hoodie_sh"], bend=.3)
        FC.ball(fg, h[0], h[1], 46, LD, (0, -1, 0))
    eye = "closed" if blink else "open"
    high_face(faces, "planner", 290, 400, 180, HS(eyes=eye, lid=.45, look=(.3, .7) if slide <= 0 else (.6, .3), brows="calm",
                                                  mouth="flat" if slide <= 0 else "smile", mouth_w=.5), LD, (0, 1, 0))
    if brows:     # the reaction: the head lifts, round eyes, brows high, a small o
        high_face(faces, "hero", 790, 360, 190, HS(eyes="closed" if blink else "wide", lid=0, look=(-.2, .2), brows="up", mouth="o"), LD,
                  (0, 1, 0), look="plain", pitch=12)
    else:
        high_face(faces, "hero", 790, 380, 180, HS(eyes=eye, lid=.4, look=(-.3, .8), brows="calm", mouth="flat"), LD, (0, 1, 0), look="plain")
    soft_rim(faces, (0, -1), 10, .5)
    Lp = wsL(pt, "later", beam=False, extra_glow=[(540, 100, 700, (1, .75, .5), .35, 1.2)])
    return [(bg, dict(blur=1.5)), (props, {}), (fg, {}), (faces, {})], Lp, occl_of(faces, fg, k=(1, .5)), faces.a

def _s17():
    g = {}
    for w in (.3, .5, .7, .85, 1.0):
        g["w%.2f" % w] = dict(write=w)
    for sl in (.33, .66, 1.0):
        g["s%.2f" % sl] = dict(slide=sl)
    g["brows"] = dict(slide=1.0, brows=True); g["brows_blink"] = dict(slide=1.0, brows=True, blink=True); g["blink"] = dict(write=.5, blink=True)
    return states("s17", _s17_build, g, (_s17_build, high_face, open_spread, bench_clutter), "w1.00", median=40)

def shot17(c, f, st):
    S = _s17()
    w = chv(st, "notebook", "write", min(1.0, .3 + .7 * max(0, f - 1658) / 25.0))
    sl = chv(st, "notebook", "slide", U.prog(f, 1683, 12))
    if U.swapped(st, "hero", ("brows_up",), 1698, f):
        key = "brows_blink" if U.blink(st, "hero", f) else "brows"
    elif sl > .05:
        key = "s%.2f" % min((.33, .66, 1.0), key=lambda v: abs(v - sl))
    elif U.blink(st, "hero", f, (1674,)): key = "blink"
    else:
        key = "w%.2f" % min((.3, .5, .7, .85, 1.0), key=lambda v: abs(v - w))
    with U.cam(c, st):
        C.put(c, S[key])


# ============================================================================================== SHOT 18
# WS_BENCH_LOW again, later: he is one of them now, hunched over the near end of the bench in goggles, gluing a cardboard part
def _s18_build(dab=0, blink=False):
    pt = plate(*CAM16, tod="later")
    bg = plane_of(pt["img"]); mid = Plane(); front = Plane(); hero = Plane(); work = Plane()
    builders_low(mid, front, LF, pt, tod="later")
    near = front_of(pt, T_BUILD)
    hx, hy, r = 770, 760, 215
    src = wsL(pt, "later")["sun"]; rd = rim_dir(hx, hy, src)
    sp = HS(eyes="closed" if blink else "open", lid=.4, brows="calm", mouth="smirk", smirk_side=1, look=(-.3, .9), mouth_w=.7, tilt=3)
    part = (680, 1150); gun = (930, 1075 + 6 * dab)
    def hold_part(p, h): C.cardboard(p, h[0] - 10, h[1] - 50, 150, LF, rd, seed=8)
    def hold_gun(p, h):
        tip = C.glue_gun(p, h[0] - 8, h[1] - 8, 120, 200, LF, rd, glow=True)
        p.stroke([tip, (tip[0] - 4, tip[1] + 22), (tip[0] + 2, tip[1] + 40)], 5, 2, "#fff8e8", alpha=.85, taper=(0, .6))
    arms = [dict(sh="left", hand=part, bend=.35, hr=r * .3, hand_under=hold_part, roll=.42), dict(sh="right", hand=gun, bend=-.35, hr=r * .3, hand_under=hold_gun, roll=.42)]
    a = FC.hero(hero, hx, hy, r, -16, 34, sp, LF, rd, ink=12, bottom=bot(hy, r), hunch=.7, w=1.12, look="builder", arms=arms, head_dy=22)
    # tongue at the corner of the mouth (absorbed)
    mx, my = a["mouth"]; form(hero, ellipse(mx - r * .12, my + r * .03, r * .05, r * .045), "#e86a78", light=LF, shade="#9a2a3a", core=.2, ink=3, R=4)
    # his open notebook on the near bench corner beside him
    open_spread(work, [(40, 1175), (370, 1160), (405, 1290), (10, 1310)], LF, rd, C.spread_img("sketching", 900, 620, k=1.0), thick=8)
    soft_rim(hero, (-.3, -1), 12, .75); soft_rim(mid, (.2, -1), 8, .55)
    Lp = wsL(pt, "later", k=1.1, motes=(120, 300, 700, 1000))
    return [(bg, dict(blur=2.0)), (mid, dict(blur=1.0)), (near, dict(blur=.6)), (front, dict(blur=.6)), (hero, {}), (work, {})], Lp, \
        occl_of(hero, work, mid, k=(1, 1, .6)), np.maximum(hero.a, work.a * .5)

def _s18():
    g = {"base": dict(), "dab": dict(dab=1), "blink": dict(blink=True)}
    return states("s18", _s18_build, g, (_s18_build, builders_low, open_spread), "base", median=38)

def shot18(c, f, st):
    S = _s18()
    cyc = chv(st, "hero", "cyc", ((f - 1734) % 30) / 30.0)
    key = "blink" if U.blink(st, "hero", f, (1762,)) else ("dab" if cyc >= .5 else "base")
    with U.cam(c, st):
        C.put(c, S[key])
        smoke(c, f, 165, 1040, .7, seed=2, a=.3, h=190)


# ============================================================================================== SHOT 19
# close at his eye level from the tinkerer's side: eyes down to the glue gun, up to the goggles, the DOUBLE-TAKE to the lens, the shrug
CAM19 = ((2.2, 1.3, 0.5), (3.3, 1.75, 3.6), 760)

def _s19_build(look=(0, 0), turn=0.0, shrug=0.0, blink=False):
    pt = plate(*CAM19, tod="later")
    bg = plane_of(pt["img"]); hero = Plane(); near = Plane()
    hx, hy, r = 545, 700, 265
    src = wsL(pt, "later")["sun"]; rd = rim_dir(hx, hy, src)
    yaw = lerp(32, 3, turn) - 6 * shrug
    if turn > .5:
        sp = HS(eyes="closed" if blink else "wide", lid=0, brows="up", mouth="o", look=(0, 0))
    elif shrug > 0:
        sp = HS(eyes="closed" if blink else "happy", brows="calm", mouth="smile", look=(.3, .6), mouth_w=.7)
    else:
        sp = HS(eyes="closed" if blink else "open", lid=.12, brows="raised" if look[1] < -.3 else "calm", mouth="flat", look=look, mouth_w=.6)
    gun = (790, 1170 - 30 * shrug)
    def hold(p, h): C.glue_gun(p, h[0] - 10, h[1] - 10, 130, 30, LF, rd, glow=True)
    arms = [dict(sh="left", hand=gun, bend=-.3, hr=r * .3, hand_under=hold, roll=.42)]
    FC.hero(hero, hx, hy, r, yaw, 2 - 4 * turn, sp, LF, rd, ink=14, bottom=bot(hy, r), w=1.1, look="builder", arms=arms, shrug=.6 * shrug)
    # the tinkerer's shoulder soft at the near left edge (rust boiler shirt, her ponytail tip)
    # the bench's shadow and the lamp's falloff across the hoodie's lower half (the pocket read as one flat block)
    hm = hero.a.copy()
    hero.multiply(ellipse(hx - r * .5, hy + r * 4.4, r * 1.5, r * .9), (.74, .64, .56), alpha=.7, blur=70, clip=hm)
    FC.person(near, "tinkerer", -230, 700, 250, 70, 6, HS(), LF, (1, -.5, 0), ink=10, bottom=bot(700, 250), head=False)
    soft_rim(hero, (.3, -1), 14, .8)
    Lp = wsL(pt, "later", k=.4, haze=(150, 600), face=(hx, hy, r))
    return [(bg, dict(blur=6.0)), (hero, {}), (near, dict(blur=10.0))], Lp, occl_of(hero), hero.a

S19_KEYS = {"ahead": dict(), "down": dict(look=(.35, .95)), "up": dict(look=(.05, -.95)), "up_blink": dict(look=(.05, -.95), blink=True),
            "dt5": dict(turn=.5, look=(0, -.3)), "dt": dict(turn=1.0), "shrug": dict(shrug=1.0), "shrug_blink": dict(shrug=1.0, blink=True)}

def _s19():
    return states("s19", _s19_build, S19_KEYS, (_s19_build,), "ahead", median=40)

def shot19(c, f, st):
    S = _s19()
    a = act(st, "hero"); d, db, bl = str(a.get("drawing") or ""), str(a.get("drawing_b") or ""), float(a.get("blend") or 0.0)
    pupil = chv(st, "hero", "pupil", 0.0)
    if "shrug" in db and bl > 0 or "shrug" in d:
        key = "shrug_blink" if U.blink(st, "hero", f, (1905,)) else "shrug"
    elif "doubletake" in db and bl > 0 or "doubletake" in d:
        b = 1.0 if "doubletake" in d else bl
        key = "dt" if b >= .7 else ("dt5" if b >= .25 else "up")
    else:
        key = "down" if pupil < -.4 else ("up" if pupil > .4 else "ahead")
    dy = dy_of(st, "hero")
    with U.cam(c, st):
        C.put(c, S[key], dy=dy * .5)
    U.source_tag(c, st, f, "tag_nanda")


# ============================================================================================== SHOT 20
# eye level, two in depth: he explains to the maker with the planner's exact gesture; behind him the planner makes the same one
CAM20 = ((3.0, 1.3, 2.45), (6.0, 1.62, 2.6), 760)

def palm(p, h):
    """the open explaining hand: two short lines on the ball read as the palm turned up"""
    p.stroke([(h[0] - 18, h[1] - 6), (h[0] + 14, h[1] - 12)], 4, 2, FC.INK_W, alpha=.7, taper=(.3, .3))

def _s20_build(gest=False, mouth="talk", pmouth="talk", blink=False):
    pt = plate(*CAM20, tod="later", cy=470)
    bg = plane_of(pt["img"]); back = Plane(); hero = Plane(); edge = Plane()
    src = (540, -100)
    # the planner at the board, behind-right, smaller
    px, py, pr = 790, 540, 108; rd = rim_dir(px, py, src)
    ph = (px - pr * 1.45, py - pr * .05) if gest else (px - pr * .9, py + pr * 3.0)
    FC.person(back, "planner", px, py, pr, -32, 0, HS(lid=.15, brows="raised", mouth=pmouth, look=(-.4, 0)), LF, rd, ink=10, bottom=bot(py, pr),
              arms=[dict(sh="left", hand=ph, bend=.45 if gest else -.25, hr=pr * .32, hold=palm if gest else None)])
    # the hero near-left, explaining toward the maker at the right edge
    hx, hy, r = 360, 720, 205; rd = rim_dir(hx, hy, src)
    hh = (hx + r * 1.35, hy - r * .05) if gest else (hx + r * 1.05, hy + r * 2.35)
    sp = HS(eyes="closed" if blink else "open", lid=.12, brows="raised", mouth=mouth, look=(.5, 0), mouth_w=.75)
    FC.hero(hero, hx, hy, r, 30, 0, sp, LF, rd, ink=13, bottom=bot(hy, r), w=1.1, look="builder", arms=[dict(sh="right", hand=hh, bend=-.45 if gest else .3, hr=r * .3, hold=palm if gest else None)])
    # the maker at the right edge, listening: orange beanie, cheek, ear (never the bare back of the head)
    FC.person(edge, "maker", 1040, 820, 185, -66, 4, HS(lid=.2, look=(-.6, 0), mouth="flat"), LF, (-.4, -1, 0), ink=11, bottom=bot(820, 185))
    soft_rim(hero, (.2, -1), 13, .8); soft_rim(back, (.2, -1), 9, .55)
    Lp = wsL(pt, "later", k=1.0, haze=(150, 800))
    return [(bg, dict(blur=3.0)), (back, dict(blur=1.6)), (hero, {}), (edge, dict(blur=5.0))], Lp, occl_of(hero, back, edge, k=(1, .6, .8)), np.maximum(hero.a, edge.a)

def _s20():
    g = {}
    for gs in (0, 1):
        for m in ("talk", "flat", "open"):
            g["%s_%d" % (m, gs)] = dict(gest=bool(gs), mouth=m, pmouth="talk" if m != "flat" else "open")
    g["blink_1"] = dict(gest=True, mouth="flat", blink=True)
    return states("s20", _s20_build, g, (_s20_build,), "talk_0", median=40)

def shot20(c, f, st):
    S = _s20()
    g = 1 if f >= 1983 else 0          # 'talk' vowel ~f1982 (words.json f1980 + the onset): land S+1
    m = str(act(st, "hero").get("mouth") or "")
    m = {"open": "open", "mid": "talk", "shut": "flat"}.get(m, ("talk", "open", "talk", "flat")[(f // 4) % 4] if f < 2010 else "flat")
    key = "%s_%d" % (m, g)
    if g and U.blink(st, "hero", f): key = "blink_1"
    with U.cam(c, st):
        C.put(c, S[key], dy=dy_of(st, "hero") * .5)
    U.source_tag(c, st, f, "tag_mas")


# ============================================================================================== SHOT 21
# high over the bench: he rolls his second sleeve exactly the way the tinkerer rolls hers (two neat folds), at the same moment
CAM21 = ((2.4, 2.3, 0.9), (2.85, .92, 2.5), 1000)

def _s21_build(fold=1, blink=False):
    pt = plate(*CAM21, tod="later", hide=("lampshade", "cord", "bulb"))
    bg = plane_of(pt["img"]); back = Plane(); hero = Plane()
    roll = .62 if fold == 1 else .46
    def roll_arms(hx, hy, r, sg, ax):
        sh = hero_sh(hx, hy, r, 0, "left" if sg > 0 else "right")
        hand = (hx + sg * r * 1.35, hy + r * 2.8)
        rp = (sh[0] + (hand[0] - sh[0]) * roll, sh[1] + (hand[1] - sh[1]) * roll)
        return [dict(sh="left" if sg > 0 else "right", hand=hand, bend=.42 * sg, hr=r * .3, roll=roll),
                dict(sh="right" if sg > 0 else "left", hand=(rp[0] + sg * r * .05, rp[1] - r * .12), bend=-.45 * sg, hr=r * .3, roll=.5)]
    # the tinkerer behind-left, the same roll on her sleeve
    tx, ty, tr = 300, 430, 130
    FC.person(back, "tinkerer", tx, ty, tr, 18, 34, HS(eyes="closed" if blink else "open", lid=.4, look=(.3, .9)), LD, (0, -1, 0), ink=10,
              bottom=bot(ty, tr), arms=roll_arms(tx, ty, tr, 1, 0))
    C.robot(back, 150, 980, 120, LD, (0, -1, 0), eyes_on=True, yaw=.4)
    C.soldering_iron(back, 120, 1130, 90, 10, LD, (0, -1, 0), hot=True)
    # the hero near-right, looking down at his forearm while rolling the second sleeve
    hx, hy, r = 700, 640, 200
    FC.hero(hero, hx, hy, r, -22, 36, HS(lid=.4, look=(-.1, .95), brows="calm", mouth="flat", mouth_w=.6), LD, (0, -1, 0), ink=12, bottom=bot(hy, r), w=1.08, look="builder",
            arms=roll_arms(hx, hy, r, 1, 0))
    soft_rim(hero, (0, -1), 12, .6); soft_rim(back, (0, -1), 9, .5)
    Lp = wsL(pt, "later", beam=False, extra_glow=[(540, 60, 700, (1, .75, .5), .35, 1.2)])
    return [(bg, dict(blur=2.0)), (back, dict(blur=1.2)), (hero, {})], Lp, occl_of(hero, back, k=(1, .6)), np.maximum(hero.a, back.a * .6)

def _s21():
    g = {"f1": dict(fold=1), "f2": dict(fold=2), "f2_blink": dict(fold=2, blink=True)}
    return states("s21", _s21_build, g, (_s21_build,), "f1", median=40)

def shot21(c, f, st):
    S = _s21()
    two = U.swapped(st, "hero", ("sleeve_fold2",), 2046, f)
    key = ("f2_blink" if U.blink(st, "tinkerer", f, (2068,)) else "f2") if two else "f1"
    with U.cam(c, st):
        C.put(c, S[key], dy=dy_of(st, "hero") * .5)
    U.source_tag(c, st, f, "tag_mas")


# ============================================================================================== SHOT 22
# low at the whiteboard: he looks up at the board, raises the marker, the big circle draws on round his own box; his eyes widen
CAM22 = ((4.0, .95, 1.5), (6.0, 1.62, 2.6), 760)
_BOX = (.53, .27)                   # A's own box on the board (u along z, v up), the one the circle goes round

def board_pt(cam, u, v):
    z0b, z1b, y0b, y1b = FC.WS_BOARD
    return cam.pt((FC.WX - .05, y0b + v * (y1b - y0b), z0b + u * (z1b - z0b)))

def _s22_build(up=False, wide=0.0, blink=False):
    pt = plate(*CAM22, tod="later", cy=430)
    bg = plane_of(pt["img"]); hero = Plane(); edge = Plane()
    hx, hy, r = 360, 860, 205
    src = wsL(pt, "later")["sun"]; rd = rim_dir(hx, hy, src)
    cx, cy = board_pt(pt["cam"], *_BOX)
    sp = HS(eyes="closed" if blink else ("wide" if wide > .5 else "open"), lid=lerp(.15, 0, wide), brows="up" if wide > .5 else "raised",
            mouth="o" if wide > .5 else ("smile" if up else "flat"), look=(.55, -.85), mouth_w=.55)
    hand = (max(cx + 110, hx + r * 1.55), cy + 140) if up else (hx + r * 1.2, hy + r * 3.5)
    def mk(p, h):
        if up: FC.marker_2d(p, (h[0] - 10, h[1] + 30), (h[0] + 20, h[1] - 50), 18, LF, rd)
    FC.hero(hero, hx, hy, r, -18, -16, sp, LF, rd, ink=13, bottom=bot(hy, r), w=1.1, look="builder",
            arms=[dict(sh="right", hand=hand, bend=.3 if up else .25, hr=r * .3, hold=mk if up else None, roll=.55)])
    FC.person(edge, "planner", 1130, 960, 210, -60, 10, HS(), LF, (-1, -.5, 0), ink=10, bottom=bot(960, 210), head=False)
    soft_rim(hero, (.3, -1), 13, .8)
    Lp = wsL(pt, "later", haze=(200, 900))
    return [(bg, dict(blur=1.6)), (hero, {}), (edge, dict(blur=9.0))], Lp, occl_of(hero), hero.a

def _s22():
    g = {"look": dict(), "up": dict(up=True), "up_blink": dict(up=True, blink=True), "w5": dict(up=True, wide=.45), "wide": dict(up=True, wide=1.0)}
    return states("s22", _s22_build, g, (_s22_build, board_pt), "look", median=40)

def shot22(c, f, st):
    S = _s22()
    pt = plate(*CAM22, tod="later", cy=430)
    up = U.swapped(st, "hero", ("marker_up", "eyes_widen"), 2109, f)
    wb = toward(st, "hero", "eyes_widen", 2170, f)
    if not up: key = "look"
    elif wb >= .75: key = "wide"
    elif wb >= .25: key = "w5"
    else: key = "up_blink" if U.blink(st, "hero", f, (2149,)) else "up"
    circ = chv(st, "hero", "circle", U.prog(f, 2152, 14))
    cx, cy = board_pt(pt["cam"], *_BOX)
    with U.cam(c, st):
        C.put(c, S[key], dy=dy_of(st, "hero") * .5)
        if up and circ > 0:     # the big circle, write-on round his box, in his marker red
            pa = skia.Path(); n = max(2, int(48 * circ))
            for i in range(n + 1):
                t = i / 48.0 * 2 * math.pi * 1.06 - 2.2
                rr = 1 + .04 * math.sin(t * 3)
                x = cx + 150 * rr * math.cos(t); y = cy + 105 * rr * math.sin(t)
                (pa.moveTo if i == 0 else pa.lineTo)(x, y)
            pnt = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join,
                             StrokeWidth=11, Color4f=skia.Color4f(.72, .2, .14, .95))
            c.drawPath(pa, pnt)
    U.source_tag(c, st, f, "tag_mas")


# ============================================================================================== SHOT 23
# top-down over the bench: four heads at work, nobody looking at him; the planner rubs his chin, and a beat later so does he
CAM23 = ((2.9, 3.05, 2.55), (2.9, .9, 2.5501), 700)

def top_person(p, who, hx, hy, r, L, rd, ang, spec, chin=False, arms_to=(), roll=None):
    """a worker from straight above, face tipped down to the bench: drawn upright (face high on the ball, short torso = the
    shoulders seen from above), then turned by ang so the head points at the work"""
    tmp = Plane()
    arms = [dict(sh=s, hand=h, bend=b, hr=r * .3, roll=roll) for s, h, b in arms_to]
    nose = []
    def chin_hand(pp):
        if chin: FC.ball(pp, hx + r * .15, hy + r * .2, r * .3, L, rd)
    if who == "hero":
        a = FC.hero(tmp, hx, hy, r, 0, -62, spec, L, rd, ink=11, bottom=2.6, look="builder", arms=arms, hunch=.6, face=chin_hand)
    else:
        a = FC.person(tmp, who, hx, hy, r, 0, -62, spec, L, rd, ink=11, bottom=2.6, arms=arms, hunch=.6, face=chin_hand)
    t2 = FC.roll_plane(tmp, ang, hx, hy)
    al = t2.a[..., None]; p.rgb = p.rgb * (1 - al) + t2.rgb; p.a = p.a + t2.a * (1 - p.a)

CAM23B = ((2.9, 2.45, -.2), (2.9, .95, 2.6), 900)

def _s23_build(prub=False, hrub=False, cyc=0):
    """high three-quarter from the near end, over the bench: the tinkerer and the maker across it (faces tipped down, readable), the
    planner near-left and the hero near-right in three-quarter, each at their work; nobody looks at him"""
    pt = plate(*CAM23B, tod="later", hide=("lampshade", "cord", "bulb"))
    bg = plane_of(pt["img"]); far = Plane(); near = Plane(); work = Plane()
    src = (540, -200); L = (-.25, -.35, .9)
    for (who, x, y, r, yw, hands) in (("tinkerer", 330, 400, 135, 20, ((250, 760 - 20 * cyc), (430, 790))),
                                       ("maker", 760, 385, 132, -20, ((660, 780), (850, 760 + 20 * cyc)))):
        rd = rim_dir(x, y, src)
        arms = [dict(sh="left", hand=hands[0], bend=.4, hr=r * .3, roll=.5), dict(sh="right", hand=hands[1], bend=-.4, hr=r * .3, roll=.5)]
        FC.person(far, who, x, y, r, yw, 30, HS(lid=.45, look=(0, .9), mouth="flat"), L, rd, ink=10, bottom=bot(y, r), arms=arms)
    C.robot(work, 340, 830, 110, L, (0, -1, 0), eyes_on=True, yaw=.3)
    C.cardboard(work, 760, 830, 110, L, (0, -1, 0), seed=4)
    near_b = front_of(pt, 2.2)
    for (who, x, y, r, yw, rub) in (("planner", 235, 860, 175, 38, prub), ("hero", 845, 870, 180, -38, hrub)):
        rd = rim_dir(x, y, src); sg = 1 if yw > 0 else -1
        sp = HS(lid=.45 if not rub else .3, look=(.3 * sg, .8) if not rub else (.4 * sg, .5), brows="raised" if rub else "calm", mouth="flat")
        work_h = (x + sg * r * 1.45, y + r * 1.75)
        if rub:
            cxb, cyb, _ = FC.on_ball(x, y, r, 0, -72, yw, 24)
            arms = [dict(sh="near", hand=work_h, bend=-.35 * sg, hr=r * .3, roll=.55),
                    dict(sh="far", hand=(cxb - sg * r * .25, cyb + r * .2), bend=.5 * sg, hr=r * .3, roll=.55, before_head=False)]
        else:
            arms = [dict(sh="near", hand=work_h, bend=-.35 * sg, hr=r * .3, roll=.55),
                    dict(sh="far", hand=(x - sg * r * .45, y + r * 1.9), bend=.4 * sg, hr=r * .3, roll=.55)]
        kw = dict(look="builder") if who == "hero" else {}
        fn = FC.hero if who == "hero" else (lambda *a, **k: FC.person(a[0], "planner", *a[1:], **k))
        fn(near, x, y, r, yw, 24, sp, L, rd, ink=12, bottom=bot(y, r), w=1.05, arms=arms, **kw)
    soft_rim(far, (0, -1), 8, .5); soft_rim(near, (0, -1), 11, .6)
    Lp = wsL(pt, "later", beam=False, extra_glow=[(540, 700, 560, (1, .78, .5), .3, 1.3)])
    return [(bg, dict(blur=1.6)), (far, dict(blur=.8)), (near_b, dict(blur=1.0)), (work, {}), (near, {})], Lp, occl_of(near, far, k=(1, .7)), \
        np.maximum(near.a, far.a * .7)

def _s23():
    g = {"base": dict(), "base_c": dict(cyc=1), "prub": dict(prub=True), "both": dict(prub=True, hrub=True)}
    return states("s23", _s23_build, g, (_s23_build, high_face), "base", median=40)

def shot23(c, f, st):
    S = _s23()
    pr = U.swapped(st, "planner", ("chin_rub",), 2244, f); hr = U.swapped(st, "hero", ("chin_rub_copy",), 2261, f)
    key = "both" if hr else ("prub" if pr else ("base_c" if ((f - 2220) // 24) % 2 else "base"))
    with U.cam(c, st):
        C.put(c, S[key])
    U.source_tag(c, st, f, "tag_chartrand")


# ============================================================================================== SHOT 25 (quiet)
# profile at the bench against the dusk window: he holds the closed notebook and looks at it, then lays it down flat (eased 12 f)
CAM25 = ((3.05, 1.32, 2.2), (2.95, 1.5, 5.6), 900)

def _s25_build(k=0.0, blink=False):
    pt = plate(*CAM25, tod="dusk")
    bg = plane_of(pt["img"]); hero = Plane(); far = Plane()
    hx, hy, r = 440, 680, 200
    src = wsL(pt, "dusk")["sun"]; rd = rim_dir(hx, hy, src)
    # two builders small at the far end, soft, still working
    for (x, y, rr, who, yw) in ((850, 840, 58, "planner", -40), (960, 860, 54, "tinkerer", -60)):
        FC.person(far, who, x, y, rr, yw, 22, HS(lid=.4, look=(-.4, .8)), LF, rim_dir(x, y, src), ink=7, bottom=4)
    # the notebook from his chest to the bench: lerped by k (no overshoot)
    nb_c = lp((735, 880), (745, 1135), k); ang = lerp(-58, -6, k); w = 300
    persp = (lerp(.34, .02, k), lerp(0, .42, k))
    quad = FC.nb_quad(nb_c[0], nb_c[1], w, ang if k < .5 else 0, persp=persp if k < .5 else (0, .42))
    view = "back"
    h1 = lp((700, 990), (650, 1150), k); h2 = lp((790, 790), (840, 1120), k)
    def prop(p):
        if k < .5: FC.notebook(p, quad, LF, rd, "sketched", view=view)
    sp = HS(eyes="closed" if blink else "open", lid=.3, brows="calm", mouth="flat" if k < .5 else "smile", look=(.6, lerp(.55, .9, k)), mouth_w=.5)
    FC.hero(hero, hx, hy, r, 38, lerp(10, 26, k), sp, LF, rd, ink=12, bottom=bot(hy, r), w=1.08, look="builder", hunch=.3 + .2 * k,
            arms=[dict(sh="far", hand=h2, bend=-.3, hr=r * .3, front=False, roll=.42), dict(sh="near", hand=h1, bend=.35, hr=r * .3, roll=.42)], prop=prop)
    soft_rim(hero, (.6, -.8), 16, .9)
    near = front_of(pt, 2.15)
    lay = Plane()
    if k >= .5:      # laid on the bench: drawn over the bench top, his hands on it
        FC.notebook(lay, FC.nb_quad(720, 1150, 330, -4, persp=(0, .45)), LF, rd, "sketched", view="cover")
        for hp in (h1, h2): FC.ball(lay, hp[0], hp[1], r * .3, LF, rd)
    Lp = wsL(pt, "dusk", k=1.15, win=1.0, haze=(150, 900))
    return [(bg, dict(blur=2.6)), (far, dict(blur=2.5)), (hero, {}), (near, dict(blur=.8)), (lay, {})], Lp, occl_of(hero, far, k=(1, .5)), np.maximum(hero.a, lay.a)

def _s25():
    g = {"k%.2f" % k: dict(k=k) for k in (0, .25, .5, .75, 1.0)}
    g["blink"] = dict(k=0.0, blink=True)
    return states("s25", _s25_build, g, (_s25_build,), "k0.00", median=30)

def shot25(c, f, st):
    S = _s25()
    k = toward(st, "hero", "lay_down", 2479, f)
    key = "k%.2f" % q(k, 4)
    if key == "k0.00" and U.blink(st, "hero", f, (2459,)): key = "blink"
    with U.cam(c, st):
        C.put(c, S[key], dy=dy_of(st, "hero"))


# ============================================================================================== SHOT 26 (quiet)
# top-down on the cover: MY 5-YEAR PLAN under his ball hands, his face above it looking down
CAM26 = ((2.9, 1.78, 2.3), (2.9, .9, 2.3001), 720)

def _s26_build(blink=False):
    pt = plate(*CAM26, tod="dusk", hide=("lampshade", "cord", "bulb"), up=(0, 0, -1))
    bg = plane_of(pt["img"]); fg = Plane(); face = Plane()
    L = (-.45, -.2, .87); rd = (-1, -.2, 0)
    quad = FC.nb_quad(540, 900, 720, -3, persp=(0, 0))
    fg.multiply(ellipse(560, 930, 400, 330), (.42, .3, .26), alpha=.6, blur=24)
    FC.notebook(fg, quad, L, rd, "sketched", view="cover", thick=(10, 14))
    # his face from above at the top edge, turned 180: shoulders off the top of the frame, hands on the near corners
    # from above: the hood and both shoulders are one mustard shape round the head (shoulder line level with the head's sides);
    # the arms come forward from it, short and foreshortened, to the ball hands on the cover's near corners
    hx, hy, r = 540, 300, 150
    sh = poly([(hx - r * 2.0, hy + r * .1), (hx - r * 1.7, hy - r * .9), (hx - r * .6, hy - r * 1.3), (hx + r * .6, hy - r * 1.3),
               (hx + r * 1.7, hy - r * .9), (hx + r * 2.0, hy + r * .1), (hx + r * 1.4, hy + r * .55), (hx - r * 1.4, hy + r * .55)])
    form(face, sh, FC.PAL["hoodie"], light=L, shade=FC.PAL["hoodie_sh"], core=.1, grad=.6, rim=RIMC, rim_dir=rd, rim_px=8, ink=11, R=r * .8)
    face.multiply(ellipse(hx, hy + r * .3, r * 1.2, r * .5), (.55, .45, .4), alpha=.5, blur=r * .2)
    for sg, (x, y) in ((-1, (quad[0][0] + 70, quad[0][1] + 50)), (1, (quad[1][0] - 70, quad[1][1] + 50))):
        FC.sleeve(face, (hx + sg * r * 1.55, hy + r * .1), (x, y), L, rd, 52, ink=11, roll=.5, bend=-.18 * sg)
        FC.ball(face, x, y, 52, L, rd)
    tmp = Plane()
    FC.hero(tmp, hx, hy, r, 0, 26, HS(eyes="closed" if blink else "open", lid=.4, look=(0, .9), brows="calm", mouth="smile", mouth_w=.45), L, rd,
            ink=11, bottom=1.6, look="builder")
    m = cv2.GaussianBlur(rast(ellipse(hx, hy - r * .05, r * 1.32, r * 1.2), pad=4).full(), (0, 0), 1.5)
    al = (tmp.a * m)[..., None]; face.rgb = face.rgb * (1 - al) + tmp.rgb * m[..., None]; face.a = face.a + tmp.a * m * (1 - face.a)
    soft_rim(face, (-1, 0), 10, .5)
    Lp = wsL(pt, "dusk", beam=False, extra_glow=[(-100, 800, 800, (1, .6, .38), .4, 1.2)])
    return [(bg, dict(blur=1.6)), (fg, {}), (face, {})], Lp, occl_of(face, fg, k=(1, .5)), np.maximum(face.a, fg.a)

def _s26():
    return states("s26", _s26_build, {"base": dict(), "blink": dict(blink=True)}, (_s26_build, high_face), "base", median=32)

def shot26(c, f, st):
    S = _s26()
    key = "blink" if U.blink(st, "hero", f, (2551,)) else "base"
    with U.cam(c, st):
        C.put(c, S[key], dy=dy_of(st, "hero") * .5)


# ============================================================================================== SHOT 27 (quiet)
# eye level along the bench at dusk: he looks up from the notebook and turns his head to the two working beside him
CAM27 = ((1.6, 1.25, 0.7), (3.3, 1.35, 4.2), 820)

def _s27_build(turn=0.0, blink=False, pupil=0.0):
    pt = plate(*CAM27, tod="dusk")
    bg = plane_of(pt["img"]); back = Plane(); hero = Plane(); near = None
    src = wsL(pt, "dusk")["sun"]
    for (who, x, y, rr, yw, prop) in (("tinkerer", 900, 650, 96, -36, "iron"), ("planner", 680, 610, 100, -28, "pen")):
        rd = rim_dir(x, y, src)
        hand = (x - rr * 1.2, y + rr * 3.6)
        FC.person(back, who, x, y, rr, yw, 26, HS(lid=.4, look=(-.3, .9), mouth="smile" if who == "planner" else "flat", mouth_w=.5), LF, rd,
                  ink=10, bottom=bot(y, rr), arms=[dict(sh="left", hand=hand, bend=.4, hr=rr * .3, roll=.5)])
        if prop == "iron": C.soldering_iron(back, hand[0] - 10, hand[1] + 10, 80, -20, LF, rd, hot=True)
        else: FC.pencil_2d(back, (hand[0] - 30, hand[1] + 10), (hand[0] + 20, hand[1] - 30), 10, LF, rd)
    hx, hy, r = 320, 720, 205; rd = rim_dir(hx, hy, src)
    yaw = lerp(-6, 42, turn)
    sp = HS(eyes="closed" if blink else "open", lid=.15, brows="calm", mouth="flat" if turn < .5 else "smile", mouth_w=.5,
            look=(lerp(.0, .6, max(turn, pupil)), lerp(.1, 0, turn)))
    FC.hero(hero, hx, hy, r, yaw, lerp(10, 2, turn), sp, LF, rd, ink=12, bottom=bot(hy, r), w=1.08, look="builder",
            arms=[dict(sh="right", hand=(hx + r * 1.3, hy + r * 2.4), bend=.35, hr=r * .3, roll=.55)])
    soft_rim(hero, (.4, -1), 14, .85); soft_rim(back, (.2, -1), 9, .6)
    Lp = wsL(pt, "dusk", k=1.1, win=1.0)
    return [(bg, dict(blur=2.4)), (back, dict(blur=1.4)), (hero, {})], Lp, occl_of(hero, back, k=(1, .6)), np.maximum(hero.a, back.a * .6)

def _s27():
    g = {"k%.2f" % k: dict(turn=k) for k in (0, .25, .5, .75, 1.0)}
    g["eyes"] = dict(turn=0.0, pupil=1.0); g["blink"] = dict(turn=1.0, blink=True)
    return states("s27", _s27_build, g, (_s27_build,), "k0.00", median=31)

def shot27(c, f, st):
    S = _s27()
    k = toward(st, "hero", "turn_to_them", 2606, f)
    key = "k%.2f" % q(k, 4)
    if key == "k0.00" and chv(st, "hero", "pupil", 1.0 if f >= 2600 else 0.0) > .5: key = "eyes"
    if key == "k1.00" and U.blink(st, "hero", f, (2641,)): key = "blink"
    with U.cam(c, st):
        C.put(c, S[key], dy=dy_of(st, "hero") * .5)


# ============================================================================================== SHOT 28 (quiet; THE MAIN TURN)
# high over the open notebook, big from the first frame: every room in its pages (fanned), three hands adding to the newest page
CAM28 = ((2.6, 2.35, 1.25), (2.9, .92, 2.4), 1100)
SPREAD28 = [(80, 660), (1000, 650), (1040, 1180), (40, 1195)]

def _page(kind, side, seed=0):
    rgb, al = C.spread_img(kind, 900, 620, k=1.0, seed=seed)
    hw = al.shape[1] // 2; sl = slice(0, hw) if side == 0 else slice(hw, 2 * hw)
    return (np.ascontiguousarray(rgb[:, sl]), np.ascontiguousarray(al[:, sl]))

def fan_pages(p, L, rd, quad=None):
    """every room he has sat in, in order: the earlier pages fanned out from under the left page (their edges and marks peeking out:
    the fish-water blot, the pink perfume bloom, the mug ring), and on the open left page the planner's diagram page with the blot and
    the bloom ghosting through, a brown mug ring and the blotter strip tucked in the gutter"""
    q_ = np.array(quad or SPREAD28, float)
    top_g = q_[0] + (q_[1] - q_[0]) * .5; foot = q_[3] + (q_[2] - q_[3]) * .5
    page = [q_[0], top_g, foot, q_[3]]
    piv = top_g
    for i, (kd, side, ang) in enumerate((("fish", 0, 13), ("perfume", 0, 8.5), ("ring", 0, 4))):
        a = math.radians(ang); R = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
        qq = [tuple(R @ (np.array(v) - foot) + foot) for v in page]
        qq = [(x - 26 * (3 - i), y) for x, y in qq[:1]] + qq[1:3] + [(qq[3][0] - 26 * (3 - i), qq[3][1])]
        p.multiply(poly([(x + 8, y + 12) for x, y in qq]), (.5, .38, .3), alpha=.3, blur=12)
        C.place_img(p, _page(kd, side, seed=i), qq)
        p.ink(poly(qq), 4)
    C.place_img(p, _page("diagram", 0), page)
    p.ink(poly(page), 4)
    # the mug ring and the blotter strip on the open left page
    cx, cy = (q_[0] + foot) / 2 + np.array([40, 120])
    p.stroke([(cx + 70 * math.cos(t), cy + 50 * math.sin(t)) for t in np.linspace(.3, 5.9, 40)], 7, 7, FC.PAL["mug_ring"], alpha=.55, taper=(.2, .2))
    bl = [tuple(top_g + np.array([-50, 20])), tuple(top_g + np.array([-10, 20])), tuple(top_g + np.array([20, 300])), tuple(top_g + np.array([-20, 300]))]
    form(p, poly(bl), FC.PAL["blotter"], light=L, shade="#c8b8a8", core=None, ink=4, R=4)
    p.add(ellipse(top_g[0] - 25, top_g[1] + 70, 16, 22), "#e89ab0", alpha=.6, blur=6)

def _s28_build(hands=0.0, blink_h=False, blink_p=False):
    pt = plate(*CAM28, tod="dusk", hide=("lampshade", "cord", "bulb"))
    bg = plane_of(pt["img"]); book = Plane(); hands_p = Plane(); faces = Plane()
    L = (-.25, -.35, .9); rd = (0, -1, 0)
    open_spread(book, SPREAD28, L, rd, C.spread_img("newest", 900, 620, k=.35), thick=14)
    fan_pages(book, L, rd)
    # the lamp falls off across the pages toward the near right corner, and the three hands throw soft shadows on the newest page
    pg = rast(poly(SPREAD28)).full()
    book.multiply(ellipse(1000, 1180, 420, 330), (.74, .62, .54), alpha=.75, blur=90, clip=pg)
    book.multiply(ellipse(820, 960, 160, 90, 20), (.8, .7, .64), alpha=.4 * hands, blur=40, clip=pg)
    # three ball hands with pencils come in to the newest (right) page: the planner's (denim) from the top right, the tinkerer's (rust,
    # rolled) from the right edge, his (mustard, rolled) from the bottom; lerped by `hands` (eased, no overshoot)
    for (sh, h0, h1, col, shd, roll) in (((860, 420), (900, 560), (720, 760), FC.PAL["planner_denim"], "#2a3a5a", .62),
                                          ((1180, 760), (1150, 900), (900, 900), FC.PAL["tinkerer_shirt"], "#7a3018", .5),
                                          ((420, 430), (480, 560), (650, 1000), FC.PAL["hoodie"], FC.PAL["hoodie_sh"], .55)):
        hp = lp(h0, h1, hands)
        FC.sleeve(hands_p, sh, hp, L, rd, 42, ink=10, col=col, shade=shd, roll=roll, bend=.12)
        FC.pencil_2d(hands_p, (hp[0] - 16, hp[1] + 26), (hp[0] + 30, hp[1] - 50), 11, L, rd)
        FC.ball(hands_p, hp[0], hp[1], 42, L, rd)
    high_face(faces, "hero", 300, 330, 192, HS(eyes="closed" if blink_h else "open", lid=.4, look=(.2, .9), brows="sad", mouth="smile", mouth_w=.45),
              L, rd, flip=True)
    high_face(faces, "planner", 770, 320, 186, HS(eyes="closed" if blink_p else "open", lid=.45, look=(-.2, .9), mouth="flat"), L, rd, flip=True)
    soft_rim(faces, (0, -1), 10, .5)
    Lp = wsL(pt, "dusk", beam=False, extra_glow=[(540, 120, 760, (1, .7, .45), .4, 1.2), (540, 900, 700, (1, .85, .6), .18, 1.4)])
    return [(bg, dict(blur=2.0)), (book, {}), (hands_p, {}), (faces, {})], Lp, occl_of(faces, hands_p, book, k=(1, .8, .3)), \
        np.maximum(np.maximum(faces.a, hands_p.a), book.a * .7)

def _s28():
    g = {"h%.2f" % k: dict(hands=k) for k in (0, .25, .5, .75, 1.0)}
    g["blink_h"] = dict(hands=0.0, blink_h=True); g["blink_p"] = dict(hands=1.0, blink_p=True)
    return states("s28", _s28_build, g, (_s28_build, fan_pages, open_spread, high_face), "h0.00", median=34)

def shot28(c, f, st):
    S = _s28()
    k = toward(st, "notebook", "spread_writing", 2730, f)
    key = "h%.2f" % q(k, 4)
    if key == "h0.00" and U.blink(st, "hero", f, (2713,)): key = "blink_h"
    if key == "h1.00" and U.blink(st, "planner", f, (2773,)): key = "blink_p"
    w = chv(st, "notebook", "write", max(0.0, min(1.0, (f - 2736) / 36.0)))
    with U.cam(c, st):
        C.put(c, S[key])
        if key.startswith("h1") or key == "blink_p":     # the new lines under the three pencils (write-on, quiet)
            pnt = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeCap=skia.Paint.kRound_Cap, StrokeWidth=8.5)
            for (x0, y0, ln, col) in ((610, 790, 150, (.2, .26, .5)), (690, 900, 160, (.6, .22, .14)), (600, 1000, 150, (.25, .2, .18))):
                pa = skia.Path(); n = max(1, int(24 * w))
                for i in range(n + 1):
                    t = i / 24.0; (pa.moveTo if i == 0 else pa.lineTo)(x0 + ln * t, y0 + 5 * math.sin(t * 19))
                pnt.setColor4f(skia.Color4f(col[0], col[1], col[2], .9 * min(1, w * 4))); c.drawPath(pa, pnt)


# ============================================================================================== SHOT 29 (quiet)
# over the tinkerer's shoulder, close: she guides his ball hand on the soldering iron; the glow lights his face as he gets it
CAM29 = ((1.9, 1.3, 1.2), (3.6, 1.55, 4.4), 760)
TIP29 = (585, 1040)

def _s29_build(smile=0.0, blink=False):
    pt = plate(*CAM29, tod="dusk")
    bg = plane_of(pt["img"]); hero = Plane(); her = Plane(); work = Plane()
    hx, hy, r = 660, 700, 205
    src = wsL(pt, "dusk")["sun"]; rd = rim_dir(hx, hy, src)
    sp = HS(eyes="closed" if blink else ("happy" if smile > .6 else "open"), lid=lerp(.4, .3, smile), look=(-.3, .9), brows="calm",
            mouth="smile" if smile > .3 else "flat", mouth_w=lerp(.5, .65, smile))
    FC.hero(hero, hx, hy, r, -30, 30, sp, LF, rd, ink=12, bottom=bot(hy, r), w=1.08, look="builder", hunch=.35,
            arms=[dict(sh="left", hand=(TIP29[0] + 40, TIP29[1] - 40), bend=-.35, hr=r * .3, roll=.4),
                  dict(sh="right", hand=(hx + r * 1.0, hy + r * 2.5), bend=.35, hr=r * .3, roll=.4)])
    # the iron in his hand, her ball hand over his
    C.soldering_iron(work, TIP29[0] + 40, TIP29[1] - 40, 120, -150, LF, rd, hot=True)
    # her near shoulder, cheek, ear, goggles strap and ponytail at the left edge (never an egg), then her hand over his
    FC.person(her, "tinkerer", 150, 680, 215, 72, 22, HS(lid=.4, look=(.6, .9), mouth="smile", mouth_w=.4), LF, (.6, -1, 0), ink=11, bottom=bot(680, 215))
    FC.sleeve(her, (300, 1000), (TIP29[0] + 60, TIP29[1] - 70), LF, (1, -.3, 0), 52, ink=11, col=FC.PAL["tinkerer_shirt"], shade="#7a3018", roll=.7, bend=-.12)
    FC.ball(her, TIP29[0] + 60, TIP29[1] - 70, 52, LF, (1, -.3, 0))
    # (her body was drawn first, below)
    soft_rim(hero, (.2, -1), 14, .8); soft_rim(her, (.6, -1), 14, .7)
    gl = (TIP29[0], TIP29[1], 260, (1, .62, .3), .45 + .25 * smile, 1.3)
    Lp = wsL(pt, "dusk", k=1.0, win=.8, extra_glow=[gl, (hx, hy + 60, 300, (1, .64, .34), .12 + .14 * smile, 1.2)])
    return [(bg, dict(blur=5.0)), (hero, {}), (work, {}), (her, dict(blur=7.0))], Lp, occl_of(hero, her, k=(1, .8)), np.maximum(hero.a, her.a)

def _s29():
    g = {"s%.2f" % k: dict(smile=k) for k in (0, .25, .5, .75, 1.0)}
    g["blink0"] = dict(smile=0.0, blink=True); g["blink1"] = dict(smile=1.0, blink=True)
    return states("s29", _s29_build, g, (_s29_build,), "s0.00", median=30)

def shot29(c, f, st):
    S = _s29()
    k = toward(st, "hero", "gets_it_smile", 2853, f)
    key = "s%.2f" % q(k, 4)
    if U.blink(st, "hero", f, (2815, 2893)): key = "blink1" if k > .5 else "blink0"
    g = float((st.get("light") or {}).get("glow", U.prog(f, 2841, 12)) or 0.0)
    with U.cam(c, st):
        C.put(c, S[key], dy=dy_of(st, "hero") * .5)
        add_glow(c, TIP29[0], TIP29[1], 90 + 40 * g, (1, .7, .35), .35 + .35 * g)
        smoke(c, f, TIP29[0], TIP29[1] - 10, .8, seed=5, a=.28, h=230)


# ============================================================================================== SHOT 31 (quiet; THE LAST FRAME)
# bench level at the near end, answering frame 1: the newcomer clutches her notebook as he once did; he slides her a pencil; on 'turn'
# one of her ball hands leaves the notebook toward it (eased 12 f)
CAM31 = ((2.65, 1.2, 0.05), (2.9, 1.08, 3.5), 860)
PEN31 = (735, 1185)

def _s31_build(reach=0.0, blink=False, hblink=False):
    pt = plate(*CAM31, tod="dusk")
    bg = plane_of(pt["img"]); mid = Plane(); front = Plane(); hero = Plane(); her = Plane()
    src = wsL(pt, "dusk")["sun"]
    # the builders soft in the background
    for (who, x, y, rr, yw) in (("planner", 520, 820, 64, -20), ("maker", 660, 850, 58, 20)):
        FC.person(mid, who, x, y, rr, yw, 24, HS(lid=.4, look=(0, .9)), LF, rim_dir(x, y, src), ink=8, bottom=5)
    # the hero behind-right, across the bench corner, leaning on it, sliding the pencil across the wood toward her, smiling
    hx, hy, r = 810, 620, 150; rd = rim_dir(hx, hy, src)
    FC.hero(hero, hx, hy, r, -30, 14, HS(lid=.2, look=(-.6, .5), brows="calm", mouth="smile", mouth_w=.65, eyes="closed" if hblink else ("happy" if reach > .5 else "open")),
            LF, rd, ink=12, bottom=bot(hy, r), look="builder", lean=-14, w=1.1)
    FC.sleeve(front, hero_sh(hx, hy, r, -30, "left"), (PEN31[0] + 70, PEN31[1] - 10), LF, rd, r * .3, ink=12, roll=.55, bend=-.2)
    near = front_of(pt, 1.75)
    FC.pencil_2d(front, (PEN31[0] - 70, PEN31[1] + 8), (PEN31[0] + 60, PEN31[1] - 6), 14, LF, rd)
    FC.ball(front, PEN31[0] + 70, PEN31[1] - 12, r * .3, LF, rd)
    # the newcomer near-left: the frame-1 statue mirrored, her own plain notebook (the back cover: no words)
    nx, ny, nr = 320, 690, 200; rdn = rim_dir(nx, ny, src)
    sp = HS(eyes="closed" if blink else "open", lid=.05, brows="up" if reach < .5 else "raised", mouth="flat" if reach < .5 else "smile",
            mouth_w=.5, look=(.3, .1) if reach < .3 else (.5, .7))
    clutch(her, "newcomer", nx, ny, nr, 22, sp, LF, rdn, nb_state="clean", view="plain", mirror=True, reach=reach,
           reach_to=(PEN31[0] - 95, PEN31[1] - 25))
    soft_rim(her, (.2, -1), 13, .75); soft_rim(hero, (-.2, -1), 12, .75)
    Lp = wsL(pt, "dusk", k=.8, win=1.0, motes=(150, 300, 900, 1000), face=(nx, ny, nr))
    return [(bg, dict(blur=2.2)), (mid, dict(blur=2.5)), (hero, dict(blur=.5)), (near, dict(blur=.8)), (front, dict(blur=.4)), (her, {})], Lp, \
        occl_of(her, hero, mid, k=(1, 1, .5)), np.maximum(her.a, hero.a)

def _s31():
    g = {"r%.2f" % k: dict(reach=k) for k in (0, .25, .5, .75, 1.0)}
    g["blink"] = dict(reach=0.0, blink=True); g["hblink"] = dict(reach=0.0, hblink=True); g["hblink1"] = dict(reach=1.0, hblink=True)
    return states("s31", _s31_build, g, (_s31_build, clutch), "r0.00", median=32)

def shot31(c, f, st):
    S = _s31()
    k = toward(st, "newcomer", "reach_pencil", 3112, f)
    key = "r%.2f" % q(k, 4)
    if key == "r0.00" and U.blink(st, "newcomer", f): key = "blink"
    if U.blink(st, "hero", f, (3075, 3159)) or 3075 <= f < 3078 or 3159 <= f < 3162:
        key = "hblink1" if k >= .5 else "hblink"
    with U.cam(c, st):
        C.put(c, S[key], dy=dy_of(st, "newcomer") * .5)


# ============================================================================================== the shot table
import placeholder as PH
SHOTS = PH.shots_for("C")
SHOTS.update({16: shot16, 17: shot17, 18: shot18, 19: shot19, 20: shot20, 21: shot21, 22: shot22, 23: shot23,
              25: shot25, 26: shot26, 27: shot27, 28: shot28, 29: shot29, 31: shot31})
BUILDS = {16: _s16, 17: _s17, 18: _s18, 19: _s19, 20: _s20, 21: _s21, 22: _s22, 23: _s23, 25: _s25, 26: _s26, 27: _s27, 28: _s28, 29: _s29, 31: _s31}
