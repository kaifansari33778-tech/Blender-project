"""shots_C.py - Artist C: crow_resentment shots 31-42 (the frozen morning, the body in the snow, the stone, the empty post; the holder's
kitchen at night 36-42). Shots 43-49 are in shots_C2.py; the end card stays the renderer default (scenelib.end_card).

Every drawing of a shot is a full finished picture (cast_C light pass + ONE fixed grade per shot, measured on the shot's reference
drawing) kept in build/cache_C/. Per frame a shot only places kept pictures inside cutil_C.cam (scenelib.camera + floor + drift) and
draws live dust / snow; source tags are screen-fixed, outside the camera. Swaps read the beats' drawing / drawing_b + blend
(cutil_C.swapped) and fall back to the shot list's beat frames.
The crow, the boy, the stone and PAL come from crow_cast.py (Artist A, read only)."""
import copy
import sys, os, math
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_C as C
import cutil_C as U
from cast_C import K, D, Plane, form, ellipse, spline, poly, rast, mix, INK, Mask
import shots_C2 as S2

W, H = 1080, 1920
_MEMO = {}
def _memo(k, fn):
    if k not in _MEMO: _MEMO[k] = fn()
    return copy.deepcopy(_MEMO[k])          # a copy: builds paint over it (the lamp pool) and must not stack


# ============================================================================================== the holder's kitchen at night (36-42)
KIT = dict(wall="#a98a5e", wall_sh="#3e2a1a", stripe="#c4a676", tile="#d8d0bc", tile_sh="#6a6050", cab="#5e4632", cab_sh="#24160c",
           table="#8a6a48", table_sh="#3a2614", night0="#0e1630", night1="#22325e", lamp="#ffc878")
K_RIM = "#ffc888"

def pool(pl, x, y, r, far=.2, col=(.55, .4, .3)):
    """the lamp's pool: everything on this plane darkens toward a warm dark away from (x, y) (night: only the lamp lights the room)"""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt((xx - x) ** 2 + (yy - y) ** 2) / r
    k = far + (1 - far) * np.exp(-d * d)
    pl.rgb *= np.minimum(1.0, k[..., None] + (1 - k[..., None]) * np.array(col, np.float32) * .25)

def night_window(p, x0, y0, x1, y1, L, seed=0, reflect=True, frame_w=26):
    """the kitchen window at night: deep blue glass, the far roofs and one far lit window, the lamp's reflection, frost in the corners"""
    win = poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]); wm = rast(win).full()
    p.grad(win, [(0, KIT["night0"]), (.7, KIT["night1"]), (1, "#3a4a78")], (0, y0), (0, y1))
    r = np.random.default_rng(seed); x = x0 - 40
    while x < x1:
        w = r.uniform(90, 170); top = y0 + r.uniform(.45, .7) * (y1 - y0)
        p.flat(poly([(x, y1), (x, top), (x + w * .5, top - 40), (x + w, top), (x + w, y1)]), mix("#0a1022", "#141c38", r.uniform(0, 1)), clip=wm)
        p.flat(poly([(x - 2, top + 2), (x + w * .5, top - 38), (x + w + 2, top + 2), (x + w * .5, top - 30)]), "#9aaccc", alpha=.8, clip=wm)   # snow on the roof
        if r.random() < .5:
            wx, wy = x + w * .3, top + 30
            p.flat(poly([(wx, wy), (wx + 18, wy), (wx + 18, wy + 26), (wx, wy + 26)]), "#ffb860", clip=wm)
        x += w + r.uniform(10, 30)
    for _ in range(50):
        p.flat(ellipse(r.uniform(x0, x1), r.uniform(y0, y0 + (y1 - y0) * .5), 1.6, 1.6), "#dde6ff", alpha=r.uniform(.3, .8), clip=wm)    # stars
    if reflect:   # the lamp reflected in the glass (warm blob) and a faint cold sheen
        p.add(ellipse(x0 + (x1 - x0) * .62, y0 + (y1 - y0) * .16, 46, 30), "#ffc070", alpha=.55, blur=14, clip=wm)
        p.add(poly([(x0 + 30, y1), (x0 + 120, y0), (x0 + 180, y0), (x0 + 90, y1)]), "#8aa0d0", alpha=.08, blur=10, clip=wm)
    for (cx, cy) in ((x0, y1), (x1, y1), (x0, y0), (x1, y0)):          # frost creeping in from the corners
        p.add(ellipse(cx, cy, 90, 70), "#cfe0ff", alpha=.25, blur=30, clip=wm)
    fc = "#3a2a20"
    p.stroke([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], frame_w * .7, frame_w * .7, fc, taper=(0, 0))
    for (a, b) in (((x0, y0), (x1, y0)), ((x0, y1), (x1, y1)), ((x0, y0), (x0, y1)), ((x1, y0), (x1, y1))):
        p.stroke([a, b], frame_w, frame_w, fc, taper=(0, 0))
    return wm

def kitchen_wall(p, L, seed=36, x0=-60, y0=-60, x1=1140, y1=1980, tiles_y=None):
    """the kitchen's back wall: ochre stripe paper above, a band of cream tiles below (tiles_y = top of the tiles)"""
    C.wall_paper(p, x0, y0, x1, y1, KIT["wall"], KIT["wall_sh"], KIT["stripe"], L, step=80, dots=False, seed=seed)
    if tiles_y is not None:
        tl = poly([(x0, tiles_y), (x1, tiles_y), (x1, y1), (x0, y1)]); tm = form(p, tl, KIT["tile"], light=L, shade=KIT["tile_sh"], core=-.6, grad=.5, ink=6, R=300).full()
        for yy in np.arange(tiles_y + 50, y1, 50):
            p.stroke([(x0, yy), (x1, yy)], 3, 3, KIT["tile_sh"], alpha=.55, clip=tm, taper=(0, 0))
            off = 50 if int((yy - tiles_y) / 50) % 2 else 0
            for xx in np.arange(x0 + off, x1, 100):
                p.stroke([(xx, yy - 50), (xx, yy)], 3, 3, KIT["tile_sh"], alpha=.55, clip=tm, taper=(0, 0))

def hanging_lamp(p, x, y, L, s=1.0, cord_top=-60):
    """an enamel pendant lamp: cord, a wide shade (dark green outside, cream inside), the bright bulb under it"""
    p.stroke([(x, cord_top), (x, y - 40 * s)], 5 * s, 5 * s, "#1a1210", taper=(0, 0))
    shade = spline([(x - 30 * s, y - 44 * s), (x + 30 * s, y - 44 * s), (x + 110 * s, y + 30 * s), (x - 110 * s, y + 30 * s)], t=.4)
    form(p, shade, "#3e5a46", light=(0, -.6, .7), shade="#14221a", core=.1, grad=.7, ink=8 * s, R=40 * s)
    p.flat(ellipse(x, y + 30 * s, 110 * s, 18 * s), "#fff0c8")
    p.flat(ellipse(x, y + 34 * s, 40 * s, 22 * s), "#fffaf0")

def table_top(p, L, y0, y1=1990, x0=-60, x1=1140, seed=0, cloth=False):
    """the worn pine kitchen table top seen from above: planks and grain, knots, a scuffed edge"""
    top = poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    m = form(p, top, KIT["table"], light=L, shade=KIT["table_sh"], core=-.6, grad=.7, ink=10, R=500).full()
    r = np.random.default_rng(seed)
    for xx in np.arange(x0 + 150, x1, 220):            # plank seams running toward the far edge
        p.stroke([(xx, y0), (xx + (xx - 540) * .25, y1)], 5, 7, "#2a1a0c", alpha=.7, clip=m, taper=(0, 0))
    for _ in range(40):
        xx = r.uniform(x0, x1); yy = r.uniform(y0, y1)
        p.stroke([(xx, yy), (xx + r.uniform(-20, 20), yy + r.uniform(60, 180))], 2.5, 2.5, mix(KIT["table"], "#1a0c04", .5), alpha=.4, clip=m, taper=(.3, .3))
    for _ in range(4):
        kx, ky = r.uniform(x0 + 100, x1 - 100), r.uniform(y0 + 60, y1 - 60)
        p.flat(ellipse(kx, ky, 14, 26), mix(KIT["table"], "#1a0c04", .45), clip=m); p.ink(ellipse(kx, ky, 22, 38), 2, "#3a2414", alpha=.5)
    p.stroke([(x0, y0 + 4), (x1, y0 + 4)], 8, 8, mix(KIT["table"], "#ffe0b0", .35), alpha=.7, taper=(0, 0))
    return m

def stone(p, x, y, s, L, rd, rimc=K_RIM, dust=0.0, view="side", rot=0.0):
    return S2.pebble(p, x, y, s, L, rd, rimc, dust=dust, view=view, rot=rot)

def kmug(p, x, y, s, L, rd, rimc=K_RIM, cold=True):
    """the cold mug of tea: an old cream mug with a chip, the tea gone dark with a skin and a dried ring"""
    m = C.mug(p, x, y, s, L, rd, rimc, col="#d8ccb4")
    p.flat(ellipse(x, y - s, s * .36, s * .065), "#5a3418")
    p.ink(ellipse(x, y - s + s * .02, s * .3, s * .05), 2, "#3a1e0c", alpha=.6)
    p.stroke([(x - s * .38, y - s * .78), (x + s * .36, y - s * .8)], s * .03, s * .03, "#8a5a30", alpha=.45)          # the tea line on the inside wall
    p.flat(poly([(x + s * .1, y - s * 1.0), (x + s * .2, y - s * .99), (x + s * .15, y - s * .92)]), "#8a7a6a")                # a chip on the rim
    return m


# ============================================================================================== SHOT 36
# high three-quarter from the lamp: the holder alone at the table at night, hunched over the stone; on 'rumination' he rolls it over
S36_TURN = 3511
S36_L, S36_RD = (.1, -.15, .98), (.05, -1, 0)
S36_HEAD = (600, 600, 222)

def _s36_place():
    bg = Plane(KIT["wall_sh"]); L = S36_L
    kitchen_wall(bg, L, seed=36, tiles_y=None)
    night_window(bg, -40, 180, 200, 860, L, seed=36)
    # a dark cabinet and a shelf with jars at the right, soft behind
    form(bg, poly([(860, 160), (1140, 160), (1140, 900), (860, 900)]), KIT["cab"], light=L, shade=KIT["cab_sh"], core=-.3, ink=8, R=60)
    bg.ink(poly([(890, 200), (1100, 200), (1100, 860), (890, 860)]), 5, "#1a0e08", alpha=.6)
    form(bg, ellipse(1060, 520, 12, 18), "#c8a050", light=L, shade="#6a4a18", ink=4, R=6)
    return bg

def _s36_build(state="still0", blink=False):
    L, rd, rimc = S36_L, S36_RD, K_RIM
    bg = _memo("s36bg", _s36_place)
    fig = Plane(); hx, hy, r = S36_HEAD
    sp = dict(eyes="closed" if blink else "open", lid=.42, brows="sad", mouth="flat", mouth_w=.7, look=(-.2, .85), mouth_lat=-30, tilt=-6)
    C.holder_fig(fig, hx, hy, r, 24, 16, sp, L, rd, rimc, ink=13, bottom=7, hunch=.75, collar_up=True)
    tab = Plane(); table_top(tab, L, 1010, seed=36)
    # things on the table: the cold mug, a folded newspaper, keys, a salt cellar (the lower frame)
    kmug(tab, 880, 1130, 150, L, rd)
    form(tab, poly([(80, 1500), (480, 1440), (540, 1780), (130, 1860)]), "#e4dcc8", light=L, shade="#9a9080", core=.1, ink=8, R=30)
    for k in range(7): tab.stroke([(130 + k * 8, 1540 + k * 38), (480 + k * 6, 1484 + k * 38)], 4, 4, "#8a8070", alpha=.6, taper=(0, 0))
    tab.flat(poly([(140, 1520), (300, 1494), (310, 1560), (150, 1586)]), "#9a9284")
    form(tab, ellipse(780, 1620, 46, 46), "#c8c0b0", light=L, shade="#6a645a", core=.1, spec=(.5, 10), ink=6, R=20)        # salt cellar
    form(tab, ellipse(780, 1600, 34, 14), "#e8e2d8", light=L, shade="#a8a090", ink=4, R=6)
    tab.stroke([(640, 1760), (700, 1720), (760, 1735)], 8, 8, "#b8a060", taper=(0, 0)); form(tab, ellipse(630, 1770, 26, 20), "#c8b070", light=L, shade="#6a5a20", spec=(.6, 8), ink=5, R=8)   # keys
    tab.multiply(ellipse(hx, 1030, 420, 90), (.55, .45, .45), alpha=.6, blur=40)          # his shadow on the table's far edge
    # the stone and the two ball hands either side of it (hunched shoulders, forearms on the table)
    sx, sy = 560, 1140
    hands = {"still0": ((330, 1200), (790, 1215)), "still1": ((330, 1200), (790, 1215)), "turn": ((540, 1110), (790, 1215))}[state]
    rot = {"still0": -8, "still1": 168, "turn": 60}[state]
    if state != "turn":
        stone(tab, sx, sy, 190, L, rd, rot=rot)
    else:
        stone(tab, sx + 10, sy + 6, 180, L, rd, rot=rot)
    for (bx, by), sg in zip(hands, (-1, 1)):
        sh = (hx + sg * r * 1.05, hy + r * 1.45)
        C.arm(tab, sh, (bx, by), C.COAT, L, rd, rimc, r * .3, ink=12, bend=.12 * sg)
        tab.multiply(ellipse(bx + 10, by + r * .26, r * .3, r * .09), (.45, .35, .35), alpha=.6, blur=8)
        C.ball_hand(tab, bx, by, r * .3, L, rd, rimc, ink=12)
    if state == "turn":     # the stone sinks into the ball: the band edge peeking under the hand
        tab.flat(ellipse(560, 1172, 70, 14), "#cfc6b6", alpha=.9)
    pool(bg, 600, 420, 760); pool(tab, 600, 1000, 900, far=.45)
    D.silhouette_rim(fig, (0, -1), rimc, width=12, k=.8)
    occl = np.clip(fig.a, 0, 1)
    Lp = dict(sun=(610, 300), glow=[(610, 300, 620, (1, .76, .48), .55, 1.2), (520, 990, 260, (1, .8, .55), .18, 1.6)],
              haze=[(0, 700, "#ffb070", .05)], bloom=(.78, .35, (1, .8, .58)), vig=.24, vig_col=(.1, .06, .04))
    return [(bg, dict(blur=3.0)), (fig, {}), (tab, {})], Lp, occl

def _s36_states():
    g = {k: dict(state=k) for k in ("still0", "turn", "still1")}
    g.update({k + "_b": dict(state=k, blink=True) for k in ("still0", "still1")})
    return U.step_states("s36", _s36_build, g, deps=(_s36_build, _s36_place, kitchen_wall, night_window, table_top, kmug, pool, _memo), v=3, median=33.0, ref="still0")

def shot36(c, f, st):
    S = _s36_states()
    # the turn LERPED by the beats' blend (no switch at .5): still0 -> turn (first half) -> still1 (second half), so the settle shows
    b = U.blend_of(st, "holder", "turn_stone")
    if b is None: b = 0.0 if st.get("beats") else U.prog(f, S36_TURN - 8, 16)
    p = min(1.0, max(0.0, float(b)))
    bl = "_b" if U.blink(st, "holder", f, (3487,)) else ""
    with U.cam(c, st, drift=(0, 10)):
        C.put(c, S[("still0" if p < 1 else "still1") + (bl if p in (0.0, 1.0) else "")])
        if 0 < p < 1:
            C.put(c, S["turn"], alpha=min(1.0, 2 * p))
            if p > .5: C.put(c, S["still1"], alpha=2 * p - 1)
    U.motes(c, f, (300, 200, 900, 900), n=26, seed=36)
    U.source_tag(c, st, f, "tag_nolen")


# ============================================================================================== SHOT 37
# over his right shoulder to the black window: in the glass, a cold grey replay of a stone being thrown at him, again
S37_SNAP = 3631
S37_L, S37_RD = (-.35, -.2, .9), (.6, -.8, 0)

def replay_figure(p, x, y, s, phase):
    """the faceless grey thrower (the composition of shot 1, cold and grey): ball head, bean body, the throwing arm.
    phase 'follow' (arm through, leaning in) | 'windup' (arm back over the shoulder, leaning back)"""
    Lg = (-.3, -.5, .8); g0, g1 = "#b8c4d6", "#5a6680"
    lean = 14 if phase == "follow" else -10
    hx, hy, r = x + lean * s * .02, y, 46 * s
    form(p, spline([(hx - r * .6, hy + r * .8), (hx + r * .6, hy + r * .8), (hx + r * 1.1, hy + r * 3.4), (hx - r * 1.1, hy + r * 3.4)], t=.8), g0,
         light=Lg, shade=g1, core=.1, ink=4, R=40)
    for sg in (-1, 1):
        p.stroke([(hx + sg * r * .4, hy + r * 3.3), (hx + sg * r * .5, hy + r * 4.6)], r * .42, r * .36, g1, taper=(0, 0))
    if phase == "follow":
        arm = [(hx + r * .8, hy + r * 1.2), (hx + r * 1.3, hy + r * 1.9), (hx + r * 1.0, hy + r * 2.7)]
        other = [(hx - r * .8, hy + r * 1.3), (hx - r * 1.4, hy + r * .9)]
    else:
        arm = [(hx + r * .8, hy + r * 1.1), (hx + r * 1.3, hy + r * .2), (hx + r * .8, hy - r * .8)]
        other = [(hx - r * .8, hy + r * 1.3), (hx - r * 1.6, hy + r * 1.6)]
    p.stroke(arm, r * .38, r * .34, g0, taper=(0, 0)); p.stroke(other, r * .36, r * .32, g0, taper=(0, 0))
    form(p, ellipse(*arm[-1], r * .3, r * .3), "#d8e0ec", light=Lg, shade=g1, ink=3, R=10)
    form(p, ellipse(*other[-1], r * .28, r * .28), "#d8e0ec", light=Lg, shade=g1, ink=3, R=10)
    form(p, ellipse(hx, hy, r, r), "#dfe6f0", light=Lg, shade="#7a869e", core=.1, ink=4, R=r * .6)         # faceless head
    if phase == "follow":     # the stone streaking toward the lens
        p.stroke([(hx + r * 1.0, hy + r * 2.5), (x + 180 * s, y + 120 * s)], 4, 26 * s, "#e8eef8", alpha=.7, taper=(.95, 0), blur=2)
        form(p, ellipse(x + 190 * s, y + 126 * s, 30 * s, 20 * s), "#c8d0dc", light=Lg, shade="#6a7488", ink=3, R=8)
    else:
        form(p, ellipse(*arm[-1], r * .22, r * .15), "#c8d0dc", light=Lg, shade="#6a7488", ink=3, R=6)

def _s37_place():
    bg = Plane(KIT["wall_sh"]); L = S37_L
    kitchen_wall(bg, L, seed=37)
    night_window(bg, 40, 170, 760, 1080, L, seed=37, reflect=True)
    form(bg, poly([(0, 1080), (820, 1080), (840, 1130), (-20, 1130)]), "#6a5038", light=L, shade="#2a1a0e", core=.1, ink=8, R=10)     # sill
    low = rast(poly([(-60, 1130), (1140, 1130), (1140, 1990), (-60, 1990)])).full()
    bg.multiply(ellipse(380, 1140, 520, 90), (.45, .36, .3), alpha=.75, blur=40, clip=low)                    # the sill's shadow on the wall
    yy = np.arange(H, dtype=np.float32)[:, None]
    bg.multiply(Mask((np.clip((yy - 1130) / 800, 0, 1) * .5 * low).astype(np.float32), 0, 0), (.5, .4, .34))   # the lamp falling off downward
    import shots_C3 as S3
    S3.snow_mottle(bg, low, 371, k=.18, shade="#5a3a24", lift="#c8945a")
    return bg

def _s37_build(phase="follow"):
    L, rd, rimc = S37_L, S37_RD, K_RIM
    bg = _memo("s37bg", _s37_place)
    glass = Plane()
    # his own faint reflection in the glass (front three-quarter, the lamp behind him), and the replay inside it
    refl = Plane()
    C.holder_fig(refl, 470, 690, 170, 20, 0, dict(eyes="open", lid=.4, brows="sad", mouth="flat", look=(.3, 0), mouth_lat=-30), L, rd, rimc, ink=8, bottom=5, hunch=.6)
    rep = Plane(); replay_figure(rep, 360, 560, 1.6, phase)
    win_m = rast(poly([(40, 170), (760, 170), (760, 1080), (40, 1080)])).full()
    near = Plane()
    # his right shoulder and the back of his head at the near right: beanie, ear sticking out past the ball, the cheek line, collar up
    hx, hy, r = 900, 800, 250
    C.holder_fig(near, hx, hy, r, -104, 4, dict(eyes="open", lid=.35, brows="sad", mouth="flat", look=(-.6, 0)), (.3, -.3, .9), (-.6, -.8, 0), rimc,
                 ink=14, bottom=6, hunch=.7, collar_up=True)
    D.silhouette_rim(near, (-.6, -.8), rimc, width=14, k=.9)
    pool(bg, 820, 300, 820)
    layers = [(bg, dict(blur=1.0))]
    rp = Plane(); rp.rgb = refl.rgb * .28 * win_m[..., None]; rp.a = refl.a * .28 * win_m
    gp = Plane(); gp.rgb = rep.rgb * win_m[..., None] * .85; gp.a = rep.a * win_m * .85
    occl = np.clip(near.a, 0, 1)
    Lp = dict(sun=(980, 300), glow=[(980, 280, 520, (1, .76, .48), .45, 1.3), (380, 640, 380, (.7, .8, 1.0), .35, 1.4)],
              haze=[(0, 900, "#ffb070", .04)], bloom=(.8, .35, (1, .8, .58)), vig=.22, vig_col=(.08, .06, .05))
    return layers + [(rp, dict(blur=2.0)), (gp, dict(blur=1.2)), (near, dict(blur=2.4))], Lp, occl

def _s37_states():  # place v2
    return U.step_states("s37", _s37_build, {k: dict(phase=k) for k in ("follow", "windup")}, deps=(_s37_build, _s37_place, replay_figure, night_window, pool, _memo),
                         v=3, median=32.0, ref="follow")

def shot37(c, f, st):
    S = _s37_states()
    rp = (st.get("actors") or {}).get("replay") or {}
    cyc = rp.get("cyc")
    if cyc is not None and U.swapped(st, "replay", ("throw_cycle",), S37_SNAP, f):
        k = ("windup", "follow")[int(math.floor(float(cyc) * 2)) % 2]           # the beats' cycle: drawing = floor(cyc * 2)
    elif U.swapped(st, "replay", ("throw_cycle",), S37_SNAP, f):
        k = "windup" if ((f - S37_SNAP) % 24) < 9 else "follow"
    else:
        k = "follow"
    with U.cam(c, st, drift=(-8, 0)):
        C.put(c, S[k])
    U.source_tag(c, st, f, "tag_nolen")


# ============================================================================================== SHOT 38
# low close on his face by the glass: a cold grey band of light crosses his eyes each time the replay throws; his eyes follow the arc
S38_PASSES = (3684, 3706, 3728)     # band crossings (the third on the beat at 3728)
S38_N = 8
S38_L, S38_RD = (.25, -.25, .93), (.35, -.95, 0)

def _s38_place():
    bg = Plane(KIT["wall_sh"]); L = S38_L
    kitchen_wall(bg, L, seed=38)
    hanging_lamp(bg, 760, 230, L, s=1.2, cord_top=-60)
    night_window(bg, -60, 300, 300, 1200, L, seed=38)
    return bg

def _s38_build(k=-1, blink=False):
    """k = -1: no band; 0..S38_N-1: the cold band at step k of its sweep (right to left), the eyes following it"""
    L, rd, rimc = S38_L, S38_RD, K_RIM
    bg = _memo("s38bg", _s38_place)
    fig = Plane(); hx, hy, r = 560, 700, 262
    t = (k + .5) / S38_N if k >= 0 else .15
    look = (.6 - 1.5 * t, -.25 + .3 * math.sin(t * math.pi))
    sp = dict(eyes="closed" if blink else "open", lid=.3, brows="sad", mouth="flat", mouth_w=.6, look=look, mouth_lat=-30, tilt=-8)
    C.holder_fig(fig, hx, hy, r, -26, -8, sp, L, rd, rimc, ink=14, bottom=6.5, hunch=.5, collar_up=True)
    face_form(fig, hx, hy, r, lit=(.55, -.83))
    coat_falloff(fig, hx, hy, r)
    D.silhouette_rim(fig, (.35, -.95), rimc, width=14, k=.85)
    if k >= 0:      # the cold light band across the face (screen-space), only on the figure
        bx = 1050 - 1100 * t
        band = Plane(); band.flat(poly([(bx - 150, 0), (bx + 60, 0), (bx - 40, 1920), (bx - 250, 1920)]), "#ffffff", alpha=1.0, blur=36)
        b = band.a[..., None]
        fig.rgb = fig.rgb * (1 - b) + fig.rgb * np.array([.72, .82, 1.0], np.float32) * b + b * fig.a[..., None] * np.array([.02, .05, .12], np.float32)
    fig.rgb = fig.rgb * np.array([1.0, .95, .86], np.float32)          # the warm lamp on the rest of him
    Lp = dict(sun=(760, 300), glow=[(760, 290, 520, (1, .76, .48), .5, 1.3)] + ([(1050 - 1100 * t, 700, 300, (.7, .8, 1.0), .25, 1.5)] if k >= 0 else []),
              haze=[(0, 800, "#ffb070", .05)], bloom=(.8, .35, (1, .8, .58)), vig=.22, vig_col=(.08, .06, .05))
    pool(bg, 760, 300, 700)
    return [(bg, dict(blur=6.0)), (fig, {})], Lp, fig.a.copy()

def _s38_states():
    g = {"none": dict(k=-1), "none_b": dict(k=-1, blink=True)}; g.update({"b%d" % k: dict(k=k) for k in range(S38_N)})
    return U.step_states("s38", _s38_build, g, deps=(_s38_build, _s38_place, hanging_lamp, pool, _memo, face_form, coat_falloff), v=4, median=33.0, ref="none")

def shot38(c, f, st):
    S = _s38_states(); key = "none"
    band = (st.get("light") or {}).get("band")
    if band is not None and st.get("beats"):
        if .02 < band < .98: key = "b%d" % min(S38_N - 1, int(band * S38_N))
    else:
        for p0 in S38_PASSES:
            if p0 <= f < p0 + 2 * S38_N:
                key = "b%d" % ((f - p0) // 2)
    if key == "none" and U.blink(st, "holder", f, (3764,)): key = "none_b"
    with U.cam(c, st, drift=(0, -8)):
        C.put(c, S[key])
    U.source_tag(c, st, f, "tag_nolen")


# ============================================================================================== SHOT 39
# close on the sill: the stone grey with dust, a cobweb from it to the cold mug, a dead leaf; his face soft behind under the lamp
S39_L, S39_RD = (.1, -.4, .9), (0, -1, 0)

def _s39_build(blink=False):
    """at sill height: the dusty stone big in front on the sill, the cold mug, the cobweb between; HE leads the frame behind it, chest-up
    and big against the black window, looking down at the stone. No radiator: under the sill is the dark front edge and shadow."""
    L, rd, rimc = S39_L, S39_RD, K_RIM
    bg = Plane(KIT["wall_sh"]); kitchen_wall(bg, L, seed=39)
    night_window(bg, -60, 60, 1140, 1100, L, seed=39, reflect=False)
    hanging_lamp(bg, 820, 150, L, s=.9, cord_top=-60)
    fig = Plane()
    C.holder_fig(fig, 600, 560, 235, 12, 10, dict(eyes="closed" if blink else "open", lid=.45, brows="sad", mouth="flat", look=(-.25, .7),
                 mouth_lat=-30), L, rd, rimc, ink=13, bottom=5, hunch=.7)
    face_form(fig, 600, 560, 235, lit=(.55, -.83))
    D.silhouette_rim(fig, (.5, -.85), rimc, width=14, k=.85)
    fig.multiply(ellipse(600, 1060, 700, 120), (.45, .36, .32), alpha=.6, blur=50)        # the sill's shadow up his coat front
    sill = Plane()
    form(sill, poly([(-60, 1040), (1140, 1040), (1140, 1250), (-60, 1250)]), "#a88a62", light=L, shade="#4a3620", core=-.5, grad=.6, ink=10, R=80)
    for k in range(6): sill.stroke([(-60, 1066 + k * 32), (1140, 1062 + k * 34)], 2.5, 2.5, "#5a4028", alpha=.45, taper=(0, 0))
    sill.stroke([(-60, 1052), (1140, 1052)], 4, 4, "#a89878", alpha=.6, taper=(0, 0))
    form(sill, poly([(-60, 1250), (1140, 1250), (1140, 1320), (-60, 1320)]), "#8a6a48", light=L, shade="#5a4a36", core=.1, ink=10, R=20)
    under = Plane(); kitchen_wall(under, L, seed=40, y0=1320)
    under.multiply(poly([(-60, 1320), (1140, 1320), (1140, 1990), (-60, 1990)]), (.42, .34, .3), alpha=.75)
    under.multiply(ellipse(540, 1330, 800, 120), (.4, .3, .26), alpha=.8, blur=40)            # the sill's own shadow on the wall
    import shots_C3 as S3
    for (x0, x1) in ((-40, 530), (550, 1120)):        # the cupboard doors under the sill: a sunk panel each, a brass knob, the lamp falling off
        form(under, poly([(x0, 1330), (x1, 1330), (x1, 1990), (x0, 1990)]), "#7a5436", light=L, shade="#2a160c", core=-.5, grad=.7, ink=9, R=60)
        form(under, poly([(x0 + 60, 1400), (x1 - 60, 1400), (x1 - 60, 1940), (x0 + 60, 1940)]), "#6a4630", light=(-L[0], -L[1], L[2]), shade="#2a160c",
             core=-.3, grad=.6, ink=6, R=30)
        kx = x1 - 40 if x0 < 0 else x0 + 40
        form(under, ellipse(kx, 1520, 16, 16), "#c8a050", light=L, shade="#5a4010", spec=(.5, 8), ink=4, R=8)
    under.multiply(poly([(-60, 1320), (1140, 1320), (1140, 1990), (-60, 1990)]), (.6, .5, .45), alpha=.5)
    under.multiply(ellipse(540, 1340, 800, 110), (.35, .28, .24), alpha=.8, blur=36)
    # the dusty stone big in front, the old mug, an old tea ring, the dead leaf, the cobweb strung between stone and mug
    stone(sill, 340, 1090, 360, L, rd, dust=1.0, rot=-6)
    sill.multiply(ellipse(360, 1200, 230, 34), (.45, .35, .3), alpha=.7, blur=14)
    kmug(sill, 900, 1110, 170, L, rd)
    sill.flat(ellipse(660, 1170, 66, 14), "#8a6a4a", alpha=.25); sill.ink(ellipse(660, 1170, 62, 12), 3, "#7a5634", alpha=.5)
    form(sill, spline([(600, 1215), (640, 1180), (700, 1185), (680, 1225), (630, 1232)], t=.7), "#8a5a2a", light=L, shade="#3a2410", core=.1, ink=5, R=12)
    web = Plane()
    for k in range(6):      # strung from the stone's top to the mug's rim, low over the sill
        y0 = 1000 + k * 8; sag = 16 + k * 4
        web.stroke([(500, y0), (660, y0 + sag), (820, 1030 + k * 6)], 2.2, 2.2, "#f4f4ff", alpha=.75, taper=(0, 0))
    for t in (.2, .45, .7):
        x = 500 + 320 * t; web.stroke([(x, 1000 + 30 * t), (x + 4, 1150)], 1.3, 1.3, "#f0f0ff", alpha=.5, taper=(0, 0))
    pool(bg, 820, 260, 800); pool(under, 540, 900, 700, far=.5)
    occl = np.clip(sill.a + fig.a, 0, 1)
    bg.rgb *= np.array([.8, .9, 1.0], np.float32)            # the night glass and wall cooler, so the window reads black-blue, not lavender
    Lp = dict(sun=(820, 260), glow=[(820, 260, 440, (1, .76, .48), .35, 1.3), (340, 1060, 260, (1, .82, .58), .15, 1.6)],
              haze=[], bloom=(.85, .18, (1, .8, .58)), vig=.28, vig_col=(.06, .05, .05))
    return [(bg, dict(blur=6.0)), (fig, {}), (under, {}), (sill, {}), (web, {})], Lp, occl

def _s39_states():
    return U.step_states("s39", _s39_build, {"a": dict(), "b": dict(blink=True)}, deps=(_s39_build, kitchen_wall, night_window, hanging_lamp, kmug, pool, face_form),
                         v=3, median=33.0, ref="a")

def shot39(c, f, st):
    S = _s39_states()
    k = "b" if U.blink(st, "holder", f, (3830,)) else "a"
    with U.cam(c, st, drift=(-6, 0)):
        C.put(c, S[k])
    U.motes(c, f, (200, 700, 900, 1250), n=30, seed=39, col=(1, .92, .8, .6))
    U.source_tag(c, st, f, "tag_witvliet")


# ============================================================================================== SHOT 40
# extreme close on his eyes from just below: the replay reflected in both; on 'brand' it flares warm and he flinches
S40_FLARE = 3925
S40_L, S40_RD = (.2, -.2, .95), (.3, -.95, 0)

def coat_falloff(fig, hx, hy, r, side=-1, warm="#8a6a50"):
    """light falling off down and across a big coat: a core shadow on the side away from the light, darker toward the frame bottom,
    a warm lift high on the lit shoulder (only on the dark coat pixels)"""
    rgb = fig.rgb / np.clip(fig.a, 1e-4, None)[..., None]
    yy = np.arange(H, dtype=np.float32)[:, None]
    coat = (np.clip(fig.a, 0, 1) * (rgb.max(axis=2) < .55) * (rgb.min(axis=2) < .3) * np.clip((yy - hy - r * .8) / 60, 0, 1)).astype(np.float32)
    fig.multiply(ellipse(hx + side * r * 1.0, hy + r * 3.2, r * 1.1, r * 2.6), (.5, .5, .56), alpha=.6, blur=r * .5, clip=coat)
    fig.multiply(Mask((np.clip((yy - hy - r * 2.5) / (r * 4), 0, 1) * .45 * np.ones((1, W), np.float32)), 0, 0), (.45, .42, .45), clip=coat)
    fig.add(ellipse(hx - side * r * .9, hy + r * 1.7, r * .8, r * .9), warm, alpha=.35, blur=r * .4, clip=coat)

def face_form(fig, hx, hy, r, lit=(.62, -.78), warm="#ffb060"):
    """form on a big close ball face: a soft ambient tone so it is never paper white, the core shadow on the side away from the window
    (lower left), a warm lift where the window light lands, and the window's warm rim along the lit edge (inside the head only)"""
    disc = rast(ellipse(hx, hy, r, r)).full()
    rgb = fig.rgb / np.clip(fig.a, 1e-4, None)[..., None]
    skin = ((rgb.min(axis=2) > .62) & (fig.a > .9)).astype(np.uint8) * (disc > .5)
    skin = cv2.morphologyEx(skin.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61)))
    cs, _ = cv2.findContours(skin, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    skin = np.zeros_like(skin); cv2.drawContours(skin, cs, -1, 1, -1)          # the eyes and brows inside the face count as face
    head = cv2.GaussianBlur(skin.astype(np.float32), (0, 0), 1.5) * np.clip(fig.a, 0, 1)
    lx, ly = lit
    fig.multiply(ellipse(hx, hy, r * 1.1, r * 1.1), "#e2d8d0", alpha=.55, clip=head)
    fig.multiply(ellipse(hx - lx * r * .7, hy - ly * r * .62, r * 1.0, r * .95), "#8e8078", alpha=.62, blur=r * .3, clip=head)
    fig.multiply(ellipse(hx - lx * r * .95, hy - ly * r * .85, r * .8, r * .7), "#7a6a64", alpha=.45, blur=r * .2, clip=head)
    fig.add(ellipse(hx + lx * r * .45, hy + ly * r * .42, r * .55, r * .45), "#ffdcb0", alpha=.35, blur=r * .25, clip=head)
    sk = head.astype(np.float32)
    M = np.float32([[1, 0, -lx * 30], [0, 1, -ly * 30]])
    ring = np.clip(sk - cv2.warpAffine(sk, M, (W, H)), 0, 1)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    rad = np.clip((np.hypot(xx - hx, yy - hy) / r - .78) / .12, 0, 1)       # only the outer edge of the ball (not under the hat brim)
    ring = cv2.GaussianBlur(ring, (0, 0), 5) * head * rad
    fig.add(Mask(ring, 0, 0), warm, alpha=.95)

def _s40_build(flare=0):
    L, rd, rimc = S40_L, S40_RD, K_RIM
    bg = Plane(KIT["wall_sh"]); kitchen_wall(bg, L, seed=40)
    fig = Plane(); hx, hy, r = 540, 800, 610
    if flare:
        sp = dict(eyes="open", lid=.42, brows="sad", mouth="frown", look=(-.15, -.1), mouth_lat=-30, tilt=-14, marks=("forehead",))
    else:
        sp = dict(eyes="open", lid=.24, brows="sad", mouth="flat", look=(-.15, -.1), mouth_lat=-30, tilt=-6)
    C.holder_fig(fig, hx, hy, r, -18, -10, sp, L, rd, rimc, ink=20, bottom=3.5, hunch=.4, collar_up=True)
    face_form(fig, hx, hy, r, warm="#ffa048")
    yy = np.arange(H, dtype=np.float32)[:, None]; xx = np.arange(W, dtype=np.float32)[None, :]
    rgb_ = fig.rgb / np.clip(fig.a, 1e-4, None)[..., None]
    scarf = cv2.GaussianBlur((rgb_.min(axis=2) > .35).astype(np.float32), (0, 0), 1.2) * np.clip(fig.a, 0, 1) * np.clip((yy - 1480) / 80, 0, 1)
    ramp = (np.clip((yy - 1480) / 440, 0, 1) * .55 + np.clip((xx - 380) / 240, 0, 1) * .3) * np.ones((1, W), np.float32)
    fig.multiply(Mask((ramp * scarf).astype(np.float32), 0, 0), "#6e6a74")      # the scarf end turning away into shadow
    coat = np.clip(fig.a, 0, 1) * (rgb_.max(axis=2) < .55) * (rgb_.min(axis=2) < .3) * np.clip((yy - 1400) / 60, 0, 1)
    fig.add(ellipse(900, 1600, 220, 320, rot=-20), "#8a6a50", alpha=.45, blur=90, clip=coat)           # the window light on the coat front
    fig.stroke([(700, 1560), (780, 1700), (820, 1940)], 14, 6, "#05060a", alpha=.5, clip=coat, taper=(.6, .2), blur=6)    # a fold
    D.silhouette_rim(fig, (.3, -.95), rimc, width=20, k=.85)
    # the replay reflected small in both eyes (a tiny grey thrower, or a warm flash on the flare)
    for sg in (-1, 1):
        x, y, z = K.on_ball(hx, hy, r, sg * 26, -2, -18, -10)
        if z < .2: continue
        if flare:
            fig.add(ellipse(x + 8, y - 10, 46, 54), "#ffd890", alpha=.95, blur=10)
            fig.add(ellipse(x + 8, y - 10, 16, 18), "#ffffff", alpha=1.0)
        else:       # the replay small INSIDE the iris (clipped to it below the lid line, like shot 4): a reflection, not a man on the eye
            rgb_ = fig.rgb / np.clip(fig.a, 1e-4, None)[..., None]
            yy_, xx_ = np.mgrid[0:H, 0:W]
            dark = ((rgb_.max(axis=2) < .42) & (np.hypot(xx_ - x, yy_ - y) < 140) & (fig.a > .9)).astype(np.uint8)
            n_, lab_, st_, _ = cv2.connectedComponentsWithStats(dark, 8)
            if n_ > 1:
                i_ = 1 + st_[1:, cv2.CC_STAT_AREA].argmax(); iris = (lab_ == i_).astype(np.uint8)
                cs_, _ = cv2.findContours(iris, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
                iris = np.zeros_like(iris); cv2.drawContours(iris, cs_, -1, 1, -1)
                ys_, xs_ = np.nonzero(iris); top_, bot_ = ys_.min(), ys_.max()
                iris[:int(top_ + (bot_ - top_) * .3)] = 0                       # below the lid line only
                iris = cv2.GaussianBlur(cv2.erode(iris, np.ones((9, 9), np.uint8)).astype(np.float32), (0, 0), 1.5)
                ys_, xs_ = np.nonzero(iris > .5)
                cx_, cy_ = float(xs_.mean()), float(ys_.mean()); hgt = float(ys_.max() - ys_.min())
                sc = hgt * .8 / (4.4 * 46)
                ref = Plane(); replay_figure(ref, cx_ - 6, cy_ - hgt * .22, sc, "follow")
                ra = ref.a * iris
                fig.rgb = fig.rgb * (1 - ra[..., None] * .8) + ref.rgb * iris[..., None] * .8
    Lp = dict(sun=(900, 160), glow=[(900, 160, 520, (1, .76, .48), .45, 1.3)] + ([(560, 700, 520, (1, .8, .55), .3, 1.4)] if flare else []),
              bloom=(.8, .35, (1, .8, .58)), vig=.22, vig_col=(.08, .06, .05))
    pool(bg, 900, 160, 700)
    return [(bg, dict(blur=8.0)), (fig, {})], Lp, fig.a.copy()

def _s40_states():
    return U.step_states("s40", _s40_build, {"still": dict(flare=0), "flare": dict(flare=1)}, deps=(_s40_build, replay_figure, pool, face_form), v=4, median=36.0, ref="still")

def shot40(c, f, st):
    S = _s40_states()
    b = U.blend_of(st, "holder", "eyes_flinch_flare")
    fl = (st.get("light") or {}).get("flare")
    if b is None: t = 1.0 if f >= S40_FLARE else 0.0
    else: t = max(min(1.0, b), min(1.0, fl or 0.0))       # the flare and the flinch ease in together (lerped, no switch)
    with U.cam(c, st, drift=(0, 6)):
        C.put(c, S["still"])
        if t > .01: C.put(c, S["flare"], alpha=t)
    U.source_tag(c, st, f, "tag_witvliet")


# ============================================================================================== SHOT 41
# from outside his window, the time-lapse: day and night swing across the brick while he sits in the same hunch (the rhyme of 15)
S41_T0 = 4000
S41_L = (.1, -.3, .95)

def _s41_build(tod="night"):
    L, rd, rimc = S41_L, (0, -1, 0), K_RIM
    day = tod == "day"
    wall = Plane("#5a3424")
    brick0, brick1 = ("#9a6a54", "#5a3428") if day else ("#383a40", "#141518")      # night: grey-brown brick under a blue sky light, never violet
    form(wall, poly([(-60, -60), (1140, -60), (1140, 1980), (-60, 1980)]), brick0, light=L, shade=brick1, core=-.7, grad=.5, ink=0, R=600)
    rr = np.random.default_rng(41)
    for row, y in enumerate(range(-40, 1980, 64)):
        wall.stroke([(-60, y), (1140, y)], 6, 6, mix(brick1, "#000000", .3), alpha=.7, taper=(0, 0))
        for x in range(-60 + (row % 2) * 70, 1140, 140):
            wall.stroke([(x, y), (x, y + 64)], 6, 6, mix(brick1, "#000000", .3), alpha=.7, taper=(0, 0))
            wall.flat(poly([(x + 6, y + 6), (x + 134, y + 6), (x + 134, y + 58), (x + 6, y + 58)]), mix(brick0, "#ffffff" if day else "#000000", rr.uniform(0, .12)), alpha=.5)
    # the gutter at the top, a snowy ledge under the window
    form(wall, poly([(-60, 200), (1140, 200), (1140, 250), (-60, 250)]), "#3a3a42" if not day else "#6a6a72", light=L, shade="#1a1a20", core=.1, ink=8, R=10)
    room = Plane(KIT["wall_sh"]); kitchen_wall(room, (.1, -.2, .95), seed=41)
    hanging_lamp(room, 560, 420, (.1, -.2, .95), s=.8, cord_top=300)
    fig = Plane()
    C.holder_fig(fig, 560, 690, 190, -22, 12, dict(eyes="open", lid=.45, brows="sad", mouth="flat", look=(.1, .8), mouth_lat=-30), (.1, -.2, .95), (0, -1, 0), rimc,
                 ink=10, bottom=4, hunch=.8)
    table_top(fig, (.1, -.2, .95), 1010, y1=1180, x0=150, x1=970, seed=41)
    stone(fig, 540, 1080, 100, (.1, -.2, .95), (0, -1, 0))
    for sg in (-1, 1):
        C.ball_hand(fig, 560 + sg * 180, 1100, 50, (.1, -.2, .95), (0, -1, 0), rimc, ink=8)
    face_form(fig, 560, 690, 190, lit=(0, -1))
    pool(room, 560, 440, 560, far=.35)                 # the room dark away from the lamp
    win = poly([(170, 380), (910, 380), (910, 1180), (170, 1180)]); wm = rast(win).full()
    inside = Plane(); inside.rgb = (room.rgb * (1 - fig.a[..., None]) + fig.rgb) * wm[..., None]; inside.a = wm.copy()
    if day:
        inside.rgb *= .55
        inside.add(win, "#c8d4e4", alpha=.35, clip=wm)     # grey sky reflected in the glass
    for (gx, gw, ga) in ((260, 90, .07), (420, 40, .05), (760, 130, .06)):      # the glass: soft diagonal sheens of the sky
        inside.add(poly([(gx, 380), (gx + gw, 380), (gx + gw - 260, 1180), (gx - 260, 1180)]), "#b8c8e4", alpha=ga * (2 if day else 1), blur=18, clip=wm)
    frame = Plane()
    for (a, b) in (((170, 380), (910, 380)), ((170, 1180), (910, 1180)), ((170, 380), (170, 1180)), ((910, 380), (910, 1180)), ((170, 450), (910, 450))):       # a transom above his head, no bar through his face
        frame.stroke([a, b], 28, 28, "#e8e0d0" if day else "#5e5a56", taper=(0, 0))
    form(frame, poly([(130, 1180), (950, 1180), (970, 1240), (110, 1240)]), "#c8c0b0" if day else "#54504c", light=L, shade="#24221e", core=.1, ink=8, R=10)
    form(frame, spline([(120, 1184), (960, 1184), (940, 1150), (600, 1140), (300, 1146)], t=.6), "#f0f4ff" if day else "#a8b4c8", light=L, shade="#6a7890", core=.1, ink=6, R=12)  # snow on the ledge
    # a drainpipe and a bare climbing stem (the lower frame), a snowy bush at the foot
    form(frame, poly([(960, 250), (1000, 250), (1000, 1990), (960, 1990)]), "#4a4a52" if not day else "#7a7a82", light=L, shade="#1a1a22", core=.1, ink=8, R=10)
    # the lower frame: a low garden wall of the same brick with a snow cap and a bare stem against it
    lw0, lw1 = ("#7a5444", "#3a2218") if day else ("#34302c", "#141210")
    form(frame, poly([(-60, 1600), (1140, 1580), (1140, 1990), (-60, 1990)]), lw0, light=L, shade=lw1, core=-.6, grad=.5, ink=10, R=60)
    for y in (1660, 1740, 1820, 1900):
        frame.stroke([(-60, y), (1140, y - 18)], 5, 5, lw1, alpha=.7, taper=(0, 0))
    form(frame, spline([(-60, 1610), (200, 1570), (420, 1596), (700, 1566), (1140, 1590), (1140, 1630), (-60, 1650)], t=.5), "#f0f4ff" if day else "#9aa6bc",
         light=L, shade="#5e6c84", core=.1, ink=8, R=20)
    for k in range(3):
        frame.stroke([(80 + 40 * k, 1600), (110 + 50 * k, 1420), (70 + 60 * k, 1300)], 6, 2.5, "#2a1a14", taper=(0, .7))
    glow_ = [(560, 760, 520, (1, .76, .48), .55 if not day else .15, 1.3)]
    Lp = dict(sun=(560, 760), glow=glow_, haze=[], bloom=(.8, .3, (1, .8, .58)), vig=.2, vig_col=(.08, .06, .05))
    return [(wall, dict(blur=.6)), (inside, {}), (frame, {})], Lp, None

def _s41_states():
    return U.step_states("s41", _s41_build, {"night": dict(tod="night"), "day": dict(tod="day")}, deps=(_s41_build, kitchen_wall, table_top, hanging_lamp, face_form, pool),
                         v=3, median=30.0, ref="night")

def shot41(c, f, st):
    S = _s41_states()
    days = (st.get("light") or {}).get("days")
    if days is None: days = 0.0 if f < S41_T0 else min(2.0, (f - S41_T0) / 20.0)
    mix_ = .5 + .5 * math.cos(2 * math.pi * days)          # days 0 = noon, .5 = midnight: two whole days swing past
    with U.cam(c, st, drift=(4, 0), min_scale=1.01):
        C.put(c, S["night"])
        if mix_ > .01: C.put(c, S["day"], alpha=mix_)
    U.source_tag(c, st, f, "tag_witvliet")


# ============================================================================================== SHOT 42
# table-level insert: his ball hand pressed down over the stone (only the pale band shows), his face beyond, soft, staring at it
S42_L, S42_RD = (.15, -.35, .92), (0, -1, 0)

def _s42_build(blink=False):
    """close at table height: he leans in, his own near arm runs from the shoulder down to the big ball hand pressed flat over the stone
    (only the pale band edge shows under it); his eyes on it, brows down"""
    L, rd, rimc = S42_L, S42_RD, K_RIM
    bg = Plane(KIT["wall_sh"]); kitchen_wall(bg, L, seed=42)
    hanging_lamp(bg, 610, 150, L, s=.8, cord_top=-60)
    night_window(bg, -60, 260, 230, 900, L, seed=42)
    pool(bg, 610, 200, 760)
    fig = Plane(); hx, hy, r = 500, 560, 230
    C.holder_fig(fig, hx, hy, r, 14, 24, dict(eyes="closed" if blink else "open", lid=.3, brows="angry", mouth="flat", look=(.2, .9), mouth_lat=-30), L, rd, rimc,
                 ink=13, bottom=4.2, hunch=.9, collar_up=True)
    D.silhouette_rim(fig, (0, -1), rimc, width=12, k=.8)
    near = Plane()
    form(near, poly([(-60, 1060), (1140, 1060), (1140, 1990), (-60, 1990)]), KIT["table"], light=L, shade=KIT["table_sh"], core=-.6, grad=.7, ink=12, R=500)
    for k in range(7):
        y = 1080 + k * k * 16 + k * 12
        near.stroke([(-60, y), (1140, y + 4)], 3 + k * .6, 3 + k * .6, mix(KIT["table"], "#1a0c04", .5), alpha=.4, taper=(0, 0))
    near.multiply(ellipse(hx, 1080, 460, 70), (.5, .4, .4), alpha=.6, blur=30)          # his shadow along the far edge
    kmug(near, 900, 1160, 140, L, rd)
    stone(near, 590, 1290, 220, L, rd, rot=-4)
    near.multiply(ellipse(590, 1330, 250, 46), (.4, .3, .3), alpha=.7, blur=18)
    # his far hand resting, his near arm from his own shoulder down onto the stone
    C.arm(near, (hx - 175, hy + 280), (236, 1160), C.COAT, L, rd, rimc, 80, ink=12, w=100, bend=-.12)       # his far arm, shoulder to hand
    C.ball_hand(near, 230, 1170, 80, L, rd, rimc, ink=12)
    C.arm(near, (hx + 185, hy + 270), (660, 1200), C.COAT, L, rd, rimc, 120, ink=13, w=118, bend=.1)
    C.ball_hand(near, 660, 1200, 120, L, rd, rimc, ink=13, knuckles=0)
    near.multiply(ellipse(660, 1265, 130, 30), (.55, .45, .45), alpha=.5, blur=10, clip=rast(ellipse(660, 1200, 120, 114)).full())
    # crumbs and a spoon low on the near table
    form(near, poly([(140, 1700), (620, 1640), (626, 1660), (146, 1722)]), "#c8c4c0", light=L, shade="#6a6460", spec=(.6, 10), ink=6, R=8)
    form(near, ellipse(120, 1720, 60, 34, -8), "#d8d4d0", light=L, shade="#6a6460", spec=(.6, 10), ink=6, R=12)
    pool(near, 600, 1000, 900, far=.4)
    occl = np.clip(fig.a, 0, 1)
    Lp = dict(sun=(610, 200), glow=[(610, 200, 520, (1, .76, .48), .5, 1.3)], haze=[(0, 900, "#ffb070", .05)], bloom=(.8, .35, (1, .8, .58)), vig=.22,
              vig_col=(.08, .06, .05))
    return [(bg, dict(blur=6.0)), (fig, {}), (near, {})], Lp, occl

def _s42_states():
    return U.step_states("s42", _s42_build, {"a": dict(), "b": dict(blink=True)}, deps=(_s42_build, kitchen_wall, hanging_lamp, kmug, pool), v=3, median=33.0, ref="a")

def shot42(c, f, st):
    S = _s42_states()
    k = "b" if U.blink(st, "holder", f, (4100,)) else "a"
    with U.cam(c, st, drift=(0, 8)):
        C.put(c, S[k])
    U.motes(c, f, (300, 200, 900, 800), n=22, seed=42)


# ============================================================================================== the shot table
import placeholder
SHOTS = {k: v for k, v in placeholder.shots_for("C").items()}
SHOTS.update({36: shot36, 37: shot37, 38: shot38, 39: shot39, 40: shot40, 41: shot41, 42: shot42})
SHOTS.update(S2.SHOTS_C2)
