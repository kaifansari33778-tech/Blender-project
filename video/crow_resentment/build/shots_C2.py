"""shots_C2.py - Artist C: crow_resentment shots 43-49 (the boy's warm house, the holder on the fence, the cafe payoff G12).
Every drawing of a shot is a full finished picture (cast_C light pass + ONE fixed grade per shot) kept in build/cache_C/; per frame a
shot only places kept pictures inside the camera (cutil_C.cam) and draws live snow / motes."""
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
    return _MEMO[k]


# ============================================================================================== the cafe set (48, 49)
CAFE = dict(wall="#c9885a", wall_sh="#6a3420", wains="#6a3a24", wains_sh="#2e160c", table="#9a6238", table_sh="#4a2614",
            frame="#3a2218", night0="#24345a", night1="#4a6a94", snowlit="#c8d8f0")

def cafe_window(p, x0, y0, x1, y1, L, seed=0, soft=False):
    """the snowy evening street through the cafe window: blue dusk, the far shopfronts glowing, snow on the sill, mullions"""
    win = poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]); wm = rast(win).full()
    p.grad(win, [(0, CAFE["night0"]), (.6, CAFE["night1"]), (1, "#7a8ab0")], (0, y0), (0, y1))
    r = np.random.default_rng(seed); x = x0 - 30
    while x < x1:      # far buildings across the street with warm windows
        w = r.uniform(110, 190); top = y0 + r.uniform(.1, .35) * (y1 - y0)
        p.flat(poly([(x, y1), (x, top), (x + w, top), (x + w, y1)]), mix("#2a3456", "#3a4466", r.uniform(0, 1)), clip=wm)
        for j in range(int(w // 40)):
            for k in range(int((y1 - top) // 70)):
                if r.random() < .55:
                    wx, wy = x + 12 + j * 40, top + 20 + k * 70
                    p.flat(poly([(wx, wy), (wx + 20, wy), (wx + 20, wy + 34), (wx, wy + 34)]), "#ffc070" if r.random() < .8 else "#ff9a5a", clip=wm)
        p.flat(poly([(x - 4, top - 12), (x + w + 4, top - 12), (x + w + 4, top + 4), (x - 4, top + 4)]), CAFE["snowlit"], clip=wm)      # snow on the roofs
        x += w + r.uniform(6, 20)
    p.flat(poly([(x0, y1 - 70), (x1, y1 - 90), (x1, y1), (x0, y1)]), "#a8b8d8", clip=wm)         # snowy pavement
    for _ in range(140):          # falling snow (still, baked; live flakes are added per frame)
        fx, fy, fr = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(2, 5)
        p.flat(ellipse(fx, fy, fr, fr), "#eef4ff", alpha=r.uniform(.4, .9), clip=wm)
    fc = CAFE["frame"]
    for xm in np.linspace(x0, x1, 4)[1:-1]: p.stroke([(xm, y0), (xm, y1)], 18, 18, fc, taper=(0, 0))
    for (a, b) in (((x0, y0), (x1, y0)), ((x0, y1), (x1, y1)), ((x0, y0), (x0, y1)), ((x1, y0), (x1, y1))):
        p.stroke([a, b], 28, 28, fc, taper=(0, 0))
    # snow banked in the corners of the panes
    for xm in np.linspace(x0, x1, 4)[:-1]:
        p.flat(spline([(xm + 10, y1 - 12), (xm + 70, y1 - 14), (xm + 20, y1 - 40)], t=.6), "#e8f0ff", alpha=.9)
    form(p, poly([(x0 - 40, y1), (x1 + 40, y1), (x1 + 40, y1 + 34), (x0 - 40, y1 + 34)]), "#5a3422", light=L, shade="#24100a", core=.1, ink=6, R=6)
    return wm

def cafe_door(p, x0, y0, x1, y1, L, open_=0.0):
    """the cafe door at the far left: dark green-painted wood with a glass pane (the snowy street), a brass handle"""
    form(p, poly([(x0 - 26, y0 - 26), (x1 + 26, y0 - 26), (x1 + 26, y1), (x0 - 26, y1)]), "#4a2a1a", light=L, shade="#1a0a06", core=.1, ink=9, R=10)
    dr = poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    form(p, dr, "#2f5a48", light=L, shade="#10241c", core=-.2, grad=.6, ink=9, R=40)
    gx0, gy0, gx1, gy1 = x0 + 34, y0 + 40, x1 - 34, y0 + (y1 - y0) * .5
    gp = poly([(gx0, gy0), (gx1, gy0), (gx1, gy1), (gx0, gy1)])
    p.grad(gp, [(0, CAFE["night0"]), (1, CAFE["night1"])], (0, gy0), (0, gy1))
    gm = rast(gp).full()
    r = np.random.default_rng(4)
    for _ in range(40):
        p.flat(ellipse(r.uniform(gx0, gx1), r.uniform(gy0, gy1), 3, 3), "#eef4ff", alpha=.8, clip=gm)
    p.ink(gp, 8, "#1a0e08")
    for yy in (gy1 + 60, gy1 + 220):
        p.ink(poly([(gx0, yy), (gx1, yy), (gx1, yy + 120), (gx0, yy + 120)]), 6, "#173228")
    form(p, ellipse(x1 - 30, (y0 + y1) * .55, 14, 22), "#d8a840", light=L, shade="#6a4a10", spec=(.6, 10), ink=5, R=6)
    if open_ > 0:   # a crack of cold blue light down the hinge edge
        p.add(poly([(x1 - 4, y0), (x1 + 4 + 18 * open_, y0), (x1 + 4 + 18 * open_, y1), (x1 - 4, y1)]), "#9ab8e8", alpha=.8 * open_, blur=6)

def bell(p, bx, by, L, rd, rimc, swing=0.0, s=1.0):
    """the brass shop bell on a curled iron bracket; swing in degrees (+ = toward screen right), motion ticks when swinging"""
    p.stroke([(bx - 70 * s, by - 60 * s), (bx - 20 * s, by - 62 * s), (bx, by - 50 * s)], 8 * s, 8 * s, "#2a1a14", taper=(0, 0))
    p.stroke([(bx - 70 * s, by - 60 * s), (bx - 86 * s, by - 76 * s), (bx - 72 * s, by - 92 * s), (bx - 58 * s, by - 80 * s)], 7 * s, 5 * s, "#2a1a14", taper=(0, .3))
    a = math.radians(swing); px, py = bx, by - 50 * s
    def R(u, v): return (px + u * math.cos(a) - v * math.sin(a), py + u * math.sin(a) + v * math.cos(a))
    p.stroke([R(0, 0), R(0, 22 * s)], 5 * s, 5 * s, "#2a1a14", taper=(0, 0))
    body = spline([R(-12 * s, 22 * s), R(12 * s, 22 * s), R(26 * s, 62 * s), R(40 * s, 86 * s), R(-40 * s, 86 * s), R(-26 * s, 62 * s)], t=.5)
    form(p, body, "#d8a840", light=L, shade="#6a4410", core=.05, grad=.85, rim=rimc, rim_dir=rd, rim_px=6, spec=(.7, 12), ink=7 * s, R=20 * s)
    form(p, ellipse(*R(0, 92 * s), 12 * s, 11 * s), "#8a6020", light=L, shade="#3a2408", spec=(.5, 8), ink=4, R=6)
    if abs(swing) > 4:      # swing ticks on the side it moves from
        sg = -1 if swing > 0 else 1
        for k, ln in ((0, 1.0), (1, .7)):
            q = R(sg * (52 + 14 * k) * s, (40 + 22 * k) * s)
            p.stroke([q, (q[0] + sg * 18 * s * ln, q[1] - 10 * s * ln)], 5 * s, 2 * s, "#2a1a14", taper=(.1, .6))

def string_lights_c(p, x0, x1, y, sag, n, seed=0):
    return C.string_lights(p, ((x0, y), (x1, y + 6)), n=n, sag=sag, col="#ffd890", seed=seed, size=1.2)

def cafe_back(p, L, door=True, door_open=0.0, win=(330, 250, 1110, 930), lights_y=(230, 300), seed=48):
    """the far wall of the cafe at eye level: warm plaster, the big window on the snowy street, the door at the left, string lights,
    a shelf of jars and a chalk menu. Returns the bulb positions for the glows."""
    C.wall_paper(p, -60, -60, 1140, 1980, CAFE["wall"], CAFE["wall_sh"], mix(CAFE["wall"], "#f0c890", .35), L, step=90, dots=False, seed=seed)
    form(p, poly([(-60, 1000), (1140, 1000), (1140, 1980), (-60, 1980)]), CAFE["wains"], light=L, shade=CAFE["wains_sh"], core=-.5, grad=.5, ink=6, R=200)
    for x in range(-40, 1140, 120): p.stroke([(x, 1010), (x, 1980)], 5, 5, CAFE["wains_sh"], alpha=.7, taper=(0, 0))
    if win: cafe_window(p, *win, L, seed=seed)
    if door: cafe_door(p, 30, 150, 290, 1000, L, open_=door_open)
    # a chalkboard menu between door and window
    bulbs = []
    bulbs += string_lights_c(p, -40, 560, lights_y[0], lights_y[1] - lights_y[0], 8, seed)
    bulbs += string_lights_c(p, 520, 1120, lights_y[0] + 6, lights_y[1] - lights_y[0] - 10, 8, seed + 1)
    return bulbs

def cafe_table(p, L, rd, rimc, y0=1180, pebble=True, mugs=((150, 1260, "#e8dcc8"), (330, 1250, "#c86a4a")), plate=(470, 1560)):
    """the table top across the frame, seen a little from above: wood grain, mugs, a plate with a pastry and the pebble"""
    top = poly([(-40, y0), (1120, y0), (1120, 1990), (-40, 1990)])
    m = form(p, top, CAFE["table"], light=L, shade=CAFE["table_sh"], core=-.6, grad=.7, ink=10, R=400).full()
    r = np.random.default_rng(7)
    for k in range(int((1920 - y0) / 34)):
        y = y0 + 24 + k * (30 + k * 1.6) + r.uniform(-6, 6)
        p.stroke([(-40, y), (300, y + r.uniform(-5, 5)), (700, y + r.uniform(-6, 6)), (1120, y + r.uniform(-4, 4))], 3, 3, mix(CAFE["table"], "#2a1006", .5), alpha=.45, clip=m, taper=(0, 0))
    p.stroke([(-40, y0 + 4), (1120, y0 + 4)], 8, 8, mix(CAFE["table"], "#ffd8a8", .35), alpha=.8, taper=(0, 0))
    # near things on the table (lower frame): a folded napkin with a spoon, a sugar bowl, scattered crumbs
    form(p, poly([(640, 1700), (900, 1660), (960, 1800), (690, 1850)]), "#efe6d6", light=L, shade="#a89a88", core=.1, ink=8, R=20)
    p.stroke([(700, 1760), (900, 1720)], 16, 10, "#c8c4c0", taper=(0, .2)); form(p, ellipse(910, 1716, 34, 22, -10), "#d8d4d0", light=L, shade="#7a7470", spec=(.6, 10), ink=6, R=10)
    form(p, ellipse(170, 1720, 110, 50), "#c86a4a", light=L, shade="#5a2010", core=.1, ink=8, R=30)
    form(p, ellipse(170, 1690, 96, 28), "#f2ece0", light=L, shade="#b8a890", ink=6, R=10)
    for _ in range(30): p.flat(ellipse(r.uniform(300, 640), r.uniform(1620, 1800), 4, 3), "#e0a860", alpha=.8)
    if plate:
        px_, py_ = plate
        form(p, ellipse(px_, py_, 120, 40), "#f2ead8", light=L, shade="#a89880", core=.1, ink=7, R=30)
        p.ink(ellipse(px_, py_ - 4, 84, 26), 3, "#c8bca8")
        form(p, spline([(px_ - 60, py_ - 4), (px_ - 30, py_ - 46), (px_ + 30, py_ - 50), (px_ + 66, py_ - 8), (px_ + 10, py_ + 10)], t=.7), "#d89a4a",
             light=L, shade="#7a4a1a", core=.1, spec=(.3, 12), ink=7, R=24)       # a croissant-ish pastry
        for t in (-.3, 0, .3): p.stroke([(px_ + t * 90, py_ - 44), (px_ + t * 90 + 10, py_ - 6)], 3, 3, "#8a5a24", alpha=.7)
    for (x, y, col) in mugs:
        p.multiply(ellipse(x + 10, y + 6, 70, 18), (.6, .5, .5), alpha=.6, blur=6)
        C.mug(p, x, y, 120, L, rd, rimc, col=col)
        p.add(ellipse(x, y - 160, 22, 40), "#ffffff", alpha=.12, blur=14)
    return m

def pebble(p, x, y, s, L, rd, rimc, dust=0.0, view="side", rot=0.0):
    """the stone (A's crow_cast.stone, read only) at width s"""
    import crow_cast as CC
    p.multiply(ellipse(x + s * .08, y + s * .22, s * .58, s * .14), (.45, .38, .4), alpha=.65, blur=s * .06)
    return CC.stone(p, x, y, s * .5, L, rd, ink=max(3, s * .05), rot=rot, rim=rimc, dust=dust, view=view)


# ============================================================================================== SHOT 48
S48_BELL, S48_SNAP = 4636, 4657
S48_L, S48_RD, S48_RIM = (.12, -.32, .94), (-.1, -1, 0), "#ffcf90"
S48_HOLD = (720, 650, 205)
LOCK_ROLL, LOCK_YAW = 35, -50      # the human lock-on = A's crow lockon (head turned ~70-80 deg so ONE eye faces the door, crown tipped away,
                                    # crest up = shoulders up to the ears, glare brow); the near eye wide, the far one narrowed at the rim
LOCK_SPEC = dict(eyes="open", lids=(.62, .16), eye_k=(.9, 1.55), brow_lr=("angry", "angry"), mouth="flat", mouth_w=.6, look=(-.8, -.4),
                 mouth_lat=-30, tilt=18)

def _s48_place():
    bg = Plane("#6a3420")
    bulbs = cafe_back(bg, S48_L)
    return bg, bulbs

def _friends48(pl, L, rd, rimc, chat=0, nudge=0.0, sc=1.0, dx=0.0):
    """the three friends behind at the left: tealf at the back, lilac (friend3) middle, coral (friend1) front, laughing"""
    lau = [dict(eyes="happy", brows="up", mouth="laugh", mouth_lat=-30, marks=("blush",)), dict(eyes="happy", brows="up", mouth="open", mouth_lat=-30, marks=("blush",))]
    pos = [("tealf", 150, 540, 128, 28), ("friend3", 420, 480, 120, -18), ("friend1", 300, 650, 145, 34)]
    for i, (who, x, y, r, yaw) in enumerate(pos):
        x, y, r = x * sc + dx, y * sc, r * sc
        sp = dict(lau[(chat + i) % 2])
        if who == "friend1" and nudge: sp = dict(eyes="happy", brows="up", mouth="laugh", mouth_lat=-30, marks=("blush",))
        C.person(pl, who, x, y, r, yaw, 0, sp, L, rd, rimc, ink=10, bottom=7)
    return pos

def _s48_build(lock=0, bell_sw=0.0, chat=0, door=0.0):
    L, rd, rimc = S48_L, S48_RD, S48_RIM
    if door: bg = Plane("#6a3420"); bulbs = cafe_back(bg, L, door_open=door)
    else: bg, bulbs = _memo("s48bg", _s48_place)
    belp = Plane(); bell(belp, 300, 230, L, rd, rimc, swing=bell_sw, s=1.15)
    back = Plane(); _friends48(back, L, rd, rimc, chat=chat)
    # friends' arms and mugs on the table edge
    C.arm(back, (300 + 125, 650 + 145 * 1.5), (440, 1200), C.CORAL, L, rd, rimc, 38, ink=10, bend=-.2)
    C.ball_hand(back, 440, 1200, 38, L, rd, rimc, ink=10)
    fig = Plane(); hx, hy, r = S48_HOLD
    if lock:
        sp = dict(LOCK_SPEC)
        C.holder_fig(fig, hx, hy, r, -30, 0, sp, L, rd, rimc, ink=13, bottom=7, hunch=1.0, roll=LOCK_ROLL, collar_up=True, head_yaw=LOCK_YAW, head_pitch=-4)
    else:
        sp = dict(eyes="happy" if chat % 2 else "open", lid=.2, brows="up", mouth="smile" if chat % 2 == 0 else "open", mouth_w=1.0, look=(-.6, 0), mouth_lat=-30)
        C.holder_fig(fig, hx, hy, r, -30, 0, sp, L, rd, rimc, ink=13, bottom=7, hunch=0.0, collar_up=False)
    D.silhouette_rim(fig, (0, -1), rimc, width=12, k=.75)
    D.silhouette_rim(back, (0, -1), rimc, width=9, k=.65)
    tab = Plane()
    cafe_table(tab, L, rd, rimc, mugs=((170, 1120, "#e8dcc8"), (330, 1090, "#c86a4a")))
    # his mug in his ball hand (near the screen-left side of him), the pebble beside it (low contrast)
    mx, my = hx - r * .75, 1270
    C.arm(tab, (hx - r * 1.05, hy + r * (1.45 - .4 * lock)), (mx + 10, my - 70), C.COAT, L, rd, rimc, r * .27, ink=12, bend=.2)
    C.mug(tab, mx, my, 130, L, rd, rimc, col="#3a4a6a")
    C.ball_hand(tab, mx + 18, my - 70, r * .27, L, rd, rimc, ink=11)
    pebble(tab, mx + 160, 1238, 70, L, rd, rimc)
    C.arm(tab, (hx + r * 1.2, hy + r * (1.5 - .4 * lock)), (hx + r * 1.05, 1230), C.COAT, L, rd, rimc, r * .27, ink=12, bend=-.15)
    C.ball_hand(tab, hx + r * 1.05, 1230, r * .27, L, rd, rimc, ink=11)
    occl = np.clip(back.a + fig.a, 0, 1)
    Lp = dict(sun=(640, 260), glow=C.bulb_glows(bulbs, 70, .3) + [(700, 420, 560, (1, .74, .5), .38, 1.3), (300, 240, 160, (1, .85, .55), .3, 1.6)],
              haze=[(0, 1000, "#ffb880", .07)], bloom=(.8, .35, (1, .8, .6)), vig=.18)
    return [(bg, dict(blur=3.0)), (belp, dict(blur=1.0)), (back, dict(blur=1.4)), (fig, {}), (tab, {})], Lp, occl

def _s48_states():
    g = {}
    for lock in (0, 1):
        for b, sw in (("still", 0.0), ("swl", -26.0), ("swr", 22.0), ("sws", -10.0)):
            for ch in (0, 1):
                g["l%d_%s_c%d" % (lock, b, ch)] = dict(lock=lock, bell_sw=sw, chat=ch, door=.6 if b != "still" else 0.0)
    return U.step_states("s48", _s48_build, g, deps=(_s48_build, _s48_place, cafe_back, cafe_table, _friends48, bell, pebble), v=1, median=40.0,
                         ref="l0_still_c0", split=True)

def shot48(c, f, st):
    S = _s48_states()
    lock = 1 if U.swapped(st, "holder", ("lockon",), S48_SNAP, f) else 0
    ring = U.swapped(st, "bell", ("swing",), S48_BELL, f)
    bell = (st.get("actors") or {}).get("bell") or {}
    cyc = bell.get("cyc")
    if ring and cyc is not None:
        b = ("swl", "sws", "swr")[int(math.floor(float(cyc) * 3)) % 3]        # the beats' cycle: 3 drawings
    elif ring:
        k = (f - S48_BELL) // 2
        b = ("swl", "swr", "swl", "swr", "sws", "swr", "sws")[k] if k < 7 else "still"
    else:
        b = "still"
    fm = ((st.get("actors") or {}).get("friends") or {}).get("mouth")
    ch = (0 if fm == "laugh_open" else 1) if fm else (f // 8) % 2
    with U.cam(c, st, drift=(6, 0)):
        k = "l%d_%s_c%d" % (lock, b, ch)
        C.put(c, S[k])
        c.save(); c.clipRect(skia.Rect(340, 260, 1100, 920))
        U.snow_fall(c, f, (340, 260, 1100, 920), n=46, seed=48, size=(2, 4.5), col=(.92, .95, 1, .7))
        c.restore()
        C.put(c, S[k + "__front"])



# ============================================================================================== SHOT 49
# close on the locked-on friend: one eye on the door off-frame left; behind him, soft, the friends laugh on; one nudges him, he doesn't move
S49_NUDGE = 4732
S49_L, S49_RD = (.12, -.3, .95), (-.1, -1, 0)

def _s49_place():
    bg = Plane("#6a3420"); L = S49_L
    C.wall_paper(bg, -60, -60, 1140, 1980, CAFE["wall"], CAFE["wall_sh"], mix(CAFE["wall"], "#f0c890", .35), L, step=90, dots=False, seed=49)
    cafe_window(bg, -60, 180, 1140, 1000, L, seed=49)
    bulbs = string_lights_c(bg, -60, 560, 200, 60, 7, 49) + string_lights_c(bg, 520, 1140, 206, 50, 7, 50)
    return bg, bulbs

def _s49_build(nudge=0, chat=0):
    L, rd, rimc = S49_L, S49_RD, S48_RIM
    bg, bulbs = _memo("s49bg", _s49_place)
    back = Plane()
    lau = [dict(eyes="happy", brows="up", mouth="laugh", mouth_lat=-30, marks=("blush",)), dict(eyes="happy", brows="up", mouth="open", mouth_lat=-30, marks=("blush",))]
    C.person(back, "friend3", 900, 520, 150, -30, 0, lau[chat % 2], L, rd, rimc, ink=10, bottom=7)
    C.person(back, "tealf", 150, 560, 160, 30, 0, lau[(chat + 1) % 2], L, rd, rimc, ink=10, bottom=7)
    D.silhouette_rim(back, (0, -1), rimc, width=9, k=.65)
    nb = Plane()        # friend 1 (coral) leaning in from the left, nearer, laughing; on the nudge her ball hand on his arm
    fx, fy = (150, 760) if not nudge else (215, 735)
    C.person(nb, "friend1", fx, fy, 190, 40, 0, dict(eyes="happy", brows="up", mouth="laugh", mouth_lat=-30, marks=("blush",)), L, rd, rimc, ink=11, bottom=7)
    D.silhouette_rim(nb, (0, -1), rimc, width=10, k=.65)
    fig = Plane(); hx, hy, r = 600, 690, 245
    sp = dict(LOCK_SPEC)
    if nudge: sp.update(lids=(.66, .3), eye_k=(.9, 1.45))       # lockon_narrow: the wide eye narrows a little; he does not move
    C.holder_fig(fig, hx, hy, r, -30, 0, sp, L, rd, rimc, ink=14, bottom=7, hunch=1.0, roll=LOCK_ROLL, collar_up=True, head_yaw=LOCK_YAW, head_pitch=-4)
    D.silhouette_rim(fig, (0, -1), rimc, width=14, k=.8)
    tab = Plane(); cafe_table(tab, L, rd, rimc, y0=1250, mugs=(), plate=None)
    C.arm(tab, (hx - r * 1.05, hy + r * 1.05), (380, 1560), C.COAT, L, rd, rimc, r * .27, ink=13, bend=.15)
    C.mug(tab, 360, 1640, 150, L, rd, rimc, col="#3a4a6a")
    C.ball_hand(tab, 384, 1560, r * .27, L, rd, rimc, ink=12)
    pebble(tab, 560, 1610, 80, L, rd, rimc)
    if nudge:
        C.arm(tab, (40, 1300), (330, 1170), C.CORAL, L, rd, rimc, 52, ink=12, bend=-.15)
        C.ball_hand(tab, 335, 1165, 52, L, rd, rimc, ink=12)
    occl = np.clip(back.a + nb.a + fig.a, 0, 1)
    Lp = dict(sun=(600, 240), glow=C.bulb_glows(bulbs, 70, .3) + [(640, 380, 600, (1, .74, .5), .4, 1.3)], haze=[(0, 1000, "#ffb880", .07)],
              bloom=(.8, .35, (1, .8, .6)), vig=.18)
    return [(bg, dict(blur=7.0)), (back, dict(blur=5.0)), (nb, dict(blur=3.0)), (fig, {}), (tab, {})], Lp, occl

def _s49_states():
    g = {"h_c%d" % ch: dict(nudge=0, chat=ch) for ch in (0, 1)}
    g.update({"n_c%d" % ch: dict(nudge=1, chat=ch) for ch in (0, 1)})
    return U.step_states("s49", _s49_build, g, deps=(_s49_build, _s49_place, cafe_window, cafe_table, pebble), v=1, median=40.0, ref="h_c0", split=True)

def shot49(c, f, st):
    S = _s49_states()
    n = U.swapped(st, "friends", ("nudge",), S49_NUDGE, f) or U.swapped(st, "holder", ("narrow",), S49_NUDGE, f)
    ch = (f // 8) % 2
    with U.cam(c, st, drift=(0, 8)):
        k = "%s_c%d" % ("n" if n else "h", ch)
        C.put(c, S[k])
        c.save(); c.clipRect(skia.Rect(0, 190, 1080, 990))
        U.snow_fall(c, f, (0, 190, 1080, 990), n=60, seed=49, size=(2, 5), col=(.92, .95, 1, .6))
        c.restore()
        C.put(c, S[k + "__front"])


SHOTS_C2 = {48: shot48, 49: shot49}
