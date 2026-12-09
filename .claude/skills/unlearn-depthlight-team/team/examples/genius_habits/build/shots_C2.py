"""shots_C2.py - Artist C: genius_habits shots 28, 29, 30, 33, 37-41 (the window, the cat, the sofa, the outro).
Same method as shots_C.py: every drawing painted once with depthlight Planes, light pass + ONE fixed grade per shot, kept in
build/cache_C/; per frame only kept images are placed inside the camera. The bedroom is painted in 2D here (A's ray-cast room
reads too plain at these sizes), matched to A's layout and colours: peach striped bed wall, the five-bulb string (green caps,
teardrop glass), mustard duvet, mauve sofa, cream window frame, the neighbour's brick across the alley."""
import sys, os, math
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_C as C
from cast_C import K, D, Plane, form, ellipse, spline, poly, rast, mix, INK
from shots_C import bv, chan, cam, after, drawing_of, prog, ease_io, ease_in, step_states, sprite_states, _memo, blur_plane
G = C.G

W, H = 1080, 1920
WALL, WALL_SH, WALL_ST = "#e7b99a", "#6a3a44", "#f2c8aa"
DUVET, DUVET_SH, DUVET_ST = "#d8a23c", "#6a4024", "#e8bc5c"
SOFA, SOFA_SH = "#8a4a5a", "#3a1a28"
FRAME, FRAME_SH = "#efe4d0", "#6a5a5a"
BRICK, BRICK_SH, MORTAR = "#7a3e34", "#2a1418", "#4a3438"
WARM = (1.0, .74, .44)

# ---------------------------------------------------------------------------------------------- bedroom pieces in 2D
def wall(p, box, base=WALL, shade=WALL_SH, stripe=WALL_ST, L=(-.3, -.5, .7), step=64, k=.35):
    x0, y0, x1, y1 = box
    shp = poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    m = form(p, shp, base, light=L, shade=shade, core=-.7, grad=.55, ink=0, R=600).full()
    for x in np.arange(x0 + step * .3, x1, step):
        p.stroke([(x, y0), (x, y1)], step * .3, step * .3, stripe, alpha=k, clip=m, taper=(0, 0))
        p.stroke([(x + step * .5, y0), (x + step * .5, y1)], 3, 3, shade, alpha=k * .35, clip=m, taper=(0, 0))
    return m

def bulb(p, x, y, rb, k=1.0, L=(-.4, -.5, .7), ink=6, charge=None, ang=0.0):
    """one fairy-light bulb hanging at (x, y) (the socket top): green cap, teardrop glass pointing down; k 1 lit, 0 dark;
    charge 0..1 fills it from the bottom like a battery. Returns the glow centre or None."""
    a = math.radians(ang); dv = (math.sin(a), math.cos(a)); nx, ny = -dv[1], dv[0]
    tp = (x, y); cap_c = (x + dv[0] * rb * .55, y + dv[1] * rb * .55)
    cap = D.taper_poly([tp, cap_c], rb * .95, rb * .8, taper=(0, 0))
    form(p, cap, "#2a3a2e", light=L, shade="#101812", core=.1, spec=(.4, 8), ink=ink * .7, R=rb * .3)
    b0 = (x + dv[0] * rb * 1.45, y + dv[1] * rb * 1.45)
    glass = spline([(cap_c[0] + nx * rb * .45, cap_c[1] + ny * rb * .45), (b0[0] + nx * rb, b0[1] + ny * rb), (b0[0] + dv[0] * rb * 1.05, b0[1] + dv[1] * rb * 1.05),
                    (b0[0] - nx * rb, b0[1] - ny * rb), (cap_c[0] - nx * rb * .45, cap_c[1] - ny * rb * .45)], t=.85)
    gm = rast(glass).full()
    if charge is not None and 0 < charge < 1:
        form(p, glass, "#c8d0d8", light=L, shade="#6a7480", core=.0, spec=(.7, 20), ink=0, R=rb * .8)
        lvl = b0[1] + rb * 1.05 - (rb * 2.25) * charge
        fillm = poly([(b0[0] - rb * 2, lvl), (b0[0] + rb * 2, lvl), (b0[0] + rb * 2, b0[1] + rb * 3), (b0[0] - rb * 2, b0[1] + rb * 3)])
        p.flat(fillm, "#ffad3c", clip=gm)
        p.flat(ellipse(b0[0], b0[1] + rb * .4, rb * .7, rb * .6), "#fff2c0", alpha=charge, clip=gm * rast(fillm).full(), blur=rb * .2)
        p.stroke([(b0[0] - rb * .7, lvl), (b0[0] + rb * .7, lvl)], max(1.5, rb * .1), max(1.5, rb * .1), "#fff6d8", alpha=.9, clip=gm, taper=(0, 0))
        p.ink(glass, ink * .7, (.22, .16, .17))
        return (b0[0], b0[1], charge)
    if (charge is not None and charge >= 1) or (charge is None and k > 0):
        p.flat(glass, "#ffad3c")
        p.flat(ellipse(b0[0], b0[1] + rb * .1, rb * .75, rb * .85), "#fff2c0", clip=gm, blur=rb * .25)
        p.flat(ellipse(b0[0], b0[1], rb * .35, rb * .45), "#ffffff", clip=gm, blur=rb * .15)
        p.ink(glass, ink * .6, mix("#ffad3c", "#3a1a08", .55))
        return (b0[0], b0[1], 1.0)
    form(p, glass, "#c4ccd2", light=L, shade="#5a6470", core=.0, grad=.6, spec=(.8, 24), ink=ink * .7, R=rb * .8)
    p.stroke([(b0[0] - rb * .25, b0[1] - rb * .1), (b0[0], b0[1] + rb * .2), (b0[0] + rb * .25, b0[1] - rb * .1)], max(1.2, rb * .08), max(1, rb * .06), "#7a6a5a", alpha=.8, clip=gm)
    return None

def bulb_string(p, pts, rb, lit=(0, 1, 2, 3, 4), charge5=None, L=(-.4, -.5, .7), ink=6, wire_w=3.0, ends=None, sag=.12):
    """the five-bulb string through 5 hanging points (screen), the wire sagging between them and on to `ends` (two points
    off the bulbs). charge5: fill of bulb index 4. Returns glows [(x, y, k)]."""
    ends = ends or (None, None)
    chain = ([ends[0]] if ends[0] else []) + list(pts) + ([ends[1]] if ends[1] else [])
    wire = []
    for a, b in zip(chain[:-1], chain[1:]):
        d = math.hypot(b[0] - a[0], b[1] - a[1])
        for t in np.linspace(0, 1, 12, endpoint=False):
            wire.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t + d * sag * math.sin(math.pi * t)))
    wire.append(chain[-1])
    p.stroke(wire, wire_w + 2.5, wire_w + 2.5, (.22, .16, .17), taper=(0, 0)); p.stroke(wire, wire_w, wire_w, "#3a4a3a", taper=(0, 0))
    glows = []
    for i, (x, y) in enumerate(pts):
        g = bulb(p, x, y, rb, 1.0 if i in lit else 0.0, L, ink, charge=charge5 if i == 4 else None)
        if g: glows.append(g)
    return glows

def glows_of(gl, r, k=.5, col=WARM, fo=1.6):
    return [(x, y, r, col, k * kk, fo) for (x, y, kk) in gl]

def bokeh(p, pts, r, cols=("#ffc070", "#ffe0a0"), k=.9):
    """soft bulb discs out of focus: a filled disc with a brighter rim, painted into its own plane (blur it after)"""
    for i, (x, y) in enumerate(pts):
        p.flat(ellipse(x, y, r, r), cols[0], alpha=k * .75)
        p.stroke([(x + r * .92 * math.cos(t), y + r * .92 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40)], r * .12, r * .12, cols[1], alpha=k * .6, taper=(0, 0))

def bricks(p, box, col=BRICK, shade=BRICK_SH, mortar=MORTAR, L=(-.3, -.5, .7), bw=86, bh=30, seed=0, k=1.0):
    x0, y0, x1, y1 = box
    shp = poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    m = form(p, shp, col, light=L, shade=shade, core=-.6, grad=.5, ink=0, R=700).full()
    r_ = np.random.default_rng(seed)
    for j, y in enumerate(np.arange(y0, y1, bh)):
        p.stroke([(x0, y), (x1, y)], 3, 3, mortar, alpha=.7 * k, clip=m, taper=(0, 0))
        off = (j % 2) * bw * .5
        for x in np.arange(x0 - off, x1, bw):
            p.stroke([(x, y), (x, y + bh)], 3, 3, mortar, alpha=.6 * k, clip=m, taper=(0, 0))
            v = r_.uniform(-.25, .25)
            if abs(v) > .1:
                p.flat(poly([(x + 3, y + 3), (x + bw - 3, y + 3), (x + bw - 3, y + bh - 3), (x + 3, y + bh - 3)]),
                       "#c8786a" if v > 0 else "#1a0a10", alpha=abs(v) * .45 * k, clip=m)
    return m

def win_frame(p, box, bar, L, rd, rimc, col=FRAME, shade=FRAME_SH, ink=10, mull=None, trans=None):
    """a painted wooden window frame: outer box (x0, y0, x1, y1) with bar width; mull: x of a vertical mullion; trans: y of a
    transom. Drawn as four forms so the glass stays open."""
    x0, y0, x1, y1 = box
    pieces = [(x0 - bar, y0 - bar, x1 + bar, y0), (x0 - bar, y1, x1 + bar, y1 + bar * 1.6), (x0 - bar, y0, x0, y1), (x1, y0, x1 + bar, y1)]
    if mull is not None: pieces.append((mull - bar * .4, y0, mull + bar * .4, y1))
    if trans is not None: pieces.append((x0, trans - bar * .4, x1, trans + bar * .4))
    for (a, b, c_, d) in pieces:
        form(p, poly([(a, b), (c_, b), (c_, d), (a, d)]), col, light=L, shade=shade, core=.1, grad=.5, rim=rimc, rim_dir=rd, rim_px=5, ink=ink, R=bar)

def duvet(p, pts, L, rd, rimc, col=DUVET, shade=DUVET_SH, stripe=DUVET_ST, ink=11, step=70, ang=-8, folds=()):
    shp = spline(pts, closed=True, t=.5)
    m = form(p, shp, col, light=L, shade=shade, core=.2, grad=.6, bounce="#a06a40", rim=rimc, rim_dir=rd, rim_px=8, ink=ink, R=120).full()
    b = rast(shp).box; t = math.tan(math.radians(ang))
    for x in np.arange(b[0] - 400, b[2] + 400, step):
        p.stroke([(x, b[1]), (x + (b[3] - b[1]) * t, b[3])], step * .32, step * .32, stripe, alpha=.5, clip=m, taper=(0, 0))
    for f_ in folds:
        p.stroke(f_, 9, 3, mix(shade, "#000000", .2), alpha=.55, clip=m, taper=(.3, .4), blur=1.5)
        p.stroke([(x + 6, y - 6) for x, y in f_], 4, 1, "#fff0c0", alpha=.35, clip=m, taper=(.3, .4))
    return m

def wood_grain(p, clip, box, base="#7a5038", seed=0, k=1.0):
    """long wavy grain lines and board-to-board tone changes over a wooden surface (breaks up the flat fill)"""
    x0, y0, x1, y1 = box; r_ = np.random.default_rng(seed)
    for y in np.arange(y0, y1, 9):
        xs = np.linspace(x0, x1, 40); ph = r_.uniform(0, 6); amp = r_.uniform(2, 6)
        p.stroke([(x, y + amp * math.sin(x * .012 + ph)) for x in xs], 2.2, 2.2, mix(base, "#1a0a04", r_.uniform(.25, .6)), alpha=.32 * k, clip=clip, taper=(0, 0))
    for y in np.arange(y0, y1, 110):
        p.flat(poly([(x0, y), (x1, y - 14), (x1, y + 50), (x0, y + 64)]), "#2a1408" if r_.random() < .5 else "#c08a60", alpha=.12 * k, clip=clip, blur=6)
    for _ in range(7):
        cx, cy = r_.uniform(x0, x1), r_.uniform(y0, y1)
        for j in range(3): p.ink(ellipse(cx, cy, 26 + j * 14, 7 + j * 5), 2, mix(base, "#1a0a04", .5), alpha=.35 * k, clip=clip)

def fabric(p, clip, box, col, seed=0, step=16, k=1.0):
    """a soft woven nap: short diagonal hatch in a slightly lighter and darker shade"""
    x0, y0, x1, y1 = box; r_ = np.random.default_rng(seed)
    for y in np.arange(y0, y1, step):
        for x in np.arange(x0 + (y // step % 2) * step / 2, x1, step):
            p.stroke([(x, y), (x + step * .5, y + step * .35)], 2, 2, mix(col, "#ffffff" if r_.random() < .5 else "#000000", .18), alpha=.5 * k, clip=clip, taper=(0, 0))

def pencil_hold(dx=-.2, dy=1.6, ln=3.2, wf=.42):
    """hold= for harm: the pencil gripped in the ball hand, point down toward the page"""
    def fn(p, hand):
        hx, hy = hand; r = 40
        G.pencil_2d(p, (hx + dx * r, hy + dy * r * .55), (hx - .55 * r * ln * .3, hy - r * ln * .45), r * wf * .55, (-.4, -.5, .7))
    return fn

def pencil_at(p, hand, hr, tip, L, rd=None):
    """a pencil through the ball hand: point at tip (screen), eraser past the hand on the far side"""
    hx, hy = hand; tx, ty = tip
    d = np.array([hx - tx, hy - ty], float); d /= (np.linalg.norm(d) + 1e-9)
    G.pencil_2d(p, tip, (hx + d[0] * hr * 1.9, hy + d[1] * hr * 1.9), hr * .32, L, rd)

def notebook(p, box, L, rd, rimc, ink=9, lines=True, ang=0.0, written=1.0):
    x0, y0, x1, y1 = box; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def R(x, y): return (cx + (x - cx) * ca - (y - cy) * sa, cy + (x - cx) * sa + (y - cy) * ca)
    cover = poly([R(x0 - 8, y0 - 6), R(x1 + 8, y0 - 6), R(x1 + 8, y1 + 10), R(x0 - 8, y1 + 10)])
    form(p, cover, "#3a5a7a", light=L, shade="#141e30", core=.1, ink=ink, R=20)
    for (a, b) in ((x0, cx - 4), (cx + 4, x1)):
        pg = poly([R(a, y0), R(b, y0), R(b, y1), R(a, y1)])
        m = form(p, pg, "#f4ecd8", light=L, shade="#a89a88", core=.0, grad=.5, rim=rimc, rim_dir=rd, rim_px=4, ink=ink * .6, R=60).full()
        if lines:
            for k, y in enumerate(np.arange(y0 + 22, y1 - 10, 22)):
                p.stroke([R(a + 10, y), R(b - 10, y)], 1.6, 1.6, "#8aa8c8", alpha=.6, clip=m, taper=(0, 0))
                if (b - a) > 40 and k / max(1, (y1 - y0) / 22) < written:
                    ln = (b - a - 30) * (.55 + .4 * ((k * 37) % 7) / 7)
                    xs = np.linspace(a + 14, a + 14 + ln, 18)
                    p.stroke([R(x, y - 6 + 3 * math.sin(x * .35 + k)) for x in xs], 2.4, 2.4, "#2a2a3a", alpha=.75, clip=m, taper=(0, 0))
    p.stroke([R(cx, y0), R(cx, y1)], 4, 4, (.22, .16, .17), alpha=.6, taper=(0, 0))


# ============================================================================================== SHOT 28
# the quiet profile at the night window: sodium streetlamp outside upper left, the bulbs behind him, calm, one blink
S28_BLINK = 2858

def _s28_place():
    L, rd, rimc = (-.6, -.45, .65), (-1, -.2, 0), "#ffb060"
    bg = Plane("#1a1430")
    # outside: night sky, the neighbour's brick wall across the alley, a dark window, the sodium lamp on its bracket
    sky = poly([(0, 0), (470, 0), (470, 1400), (0, 1400)])
    bg.grad(sky, [(0, "#0c1230"), (.5, "#1e2450"), (1, "#2a2440")], (0, 0), (0, 700))
    bricks(bg, (0, 330, 470, 1400), col="#7a4034", shade="#24120e", L=(-.2, .6, .7), seed=28, k=1.4)
    bg.flat(poly([(150, 700), (400, 700), (400, 1060), (150, 1060)]), "#1a1830")
    bg.flat(poly([(160, 710), (390, 710), (390, 1050), (160, 1050)]), "#2a3050")
    bg.stroke([(275, 710), (275, 1050)], 10, 10, "#141224", taper=(0, 0)); bg.stroke([(160, 880), (390, 880)], 10, 10, "#141224", taper=(0, 0))
    form(bg, poly([(140, 1060), (410, 1060), (420, 1085), (130, 1085)]), "#6a5a6a", light=L, shade="#201828", ink=5, R=20)
    # the lamp: a bracket from the wall, a hood and the bulb
    bg.stroke([(40, 300), (150, 300), (215, 345)], 10, 10, "#1a1418", taper=(0, 0))
    form(bg, spline([(170, 340), (260, 340), (282, 378), (148, 378)], closed=True, t=.4), "#2a2228", light=(0, -1, .5), shade="#0a0608", ink=6, R=30)
    bg.flat(ellipse(215, 388, 38, 16), "#fff0b8"); bg.flat(ellipse(215, 386, 20, 8), "#ffffff")
    # inside: the bed wall to the right of the window (peach, in shadow, warm from the bulbs)
    wall(bg, (470, 0, 1080, 1920), base="#c88a7a", shade="#3a2034", stripe="#d89c88", L=(.5, -.3, .6), k=.3)
    win_frame(bg, (0, 120, 470, 1250), 46, L, (1, -.3, 0), "#ffc890", col="#d8ccc0", shade="#3a3040", ink=10, mull=None)
    # the string over him: four lit (bulb 5 off frame right), hanging from the top right
    gl = bulb_string(bg, [(560, 150), (700, 196), (850, 222), (1000, 228)], 26, lit=(0, 1, 2, 3), ends=((470, 120), (1120, 210)), sag=.1)
    return bg, gl

def _s28_build(eyes="open"):
    L, rd, rimc = (-.75, -.35, .55), (1, -.25, 0), "#ffc890"
    bg, gl = _memo("s28bg", _s28_place)
    fig = Plane(); hx, hy, r = 680, 690, 182
    sp = dict(eyes=eyes, lid=.3, brows="calm", mouth="smile", mouth_w=.5, look=(-.2, -.15), mouth_lat=-30)
    C.hero_fig(fig, hx, hy, r, -74, 2, sp, L, rd, rimc, ink=13, bottom=7.2, head=False,
               arms=[dict(sh=(hx + r * .05, hy + r * 1.55), hand=(hx - r * .62, hy + r * 2.5), bend=.25, hr=r * .28)])
    # the hood lies folded on his back: one smooth hunched back line, so the bunched hood never reads as a second arm
    back = spline([(hx + r * .15, hy + r * .62), (hx + r * .95, hy + r * .7), (hx + r * 1.42, hy + r * 1.15), (hx + r * 1.38, hy + r * 2.4),
                   (hx + r * 1.2, hy + r * 3.6), (hx + r * .5, hy + r * 3.4), (hx + r * .35, hy + r * 1.4)], closed=True, t=.55)
    bk = form(fig, back, G.TEAL, light=L, shade=G.TEAL_SH, core=.12, grad=.8, rim=rimc, rim_dir=rd, rim_px=9, ink=13, R=r * .6).full()
    fig.stroke([(hx + r * .45, hy + r * .95), (hx + r * .95, hy + r * 1.05), (hx + r * 1.3, hy + r * 1.45)], 7, 3, "#0e2a30", alpha=.8, clip=bk, taper=(.2, .4))
    fig.stroke([(hx + r * .6, hy + r * 1.25), (hx + r * 1.05, hy + r * 1.6)], 5, 2, "#0e2a30", alpha=.6, clip=bk, taper=(.2, .4))
    G.hero_head(fig, hx, hy, r, -74, 2, C.hero_spec(sp) if hasattr(C, "hero_spec") else dict(dict(eyes="open", iris="#4a3022", lid=.1, brows="calm", mouth="smile",
                look=(0, 0), eye_lon=27, eye_lat=-2, mouth_lat=-30), **sp), L, rd, ink=13, rim=rimc)
    D.silhouette_rim(fig, (1, -.4), rimc, width=12, k=.8)
    D.silhouette_rim(fig, (-1, -.1), "#ff9a40", width=8, k=.55)
    # the duvet / bed edge across the bottom, in front of his lap
    fr = Plane()
    duvet(fr, [(-40, 1240), (300, 1190), (700, 1215), (1120, 1180), (1120, 1960), (-40, 1960)], (-.5, -.6, .6), (0, -1, 0), "#ffc080",
          folds=[[(80, 1330), (300, 1300), (520, 1330)], [(600, 1420), (820, 1380), (1040, 1400)], [(120, 1620), (420, 1560), (700, 1600)]])
    Lp = dict(sun=(215, 388), glow=[(215, 388, 300, (1, .62, .26), .75, 1.4), (300, 700, 700, (1, .55, .25), .22, 1.2)] + glows_of(gl, 70, .45),
              haze=[(0, 1200, "#3a3a7a", .05)], motes=dict(box=(0, 150, 470, 1200), n=26, seed=28, col="#ffd090"),
              bloom=(.74, .45, (1, .78, .5)), vig=.26, warm=.07)
    return [(bg, {}), (fig, {}), (fr, {})], Lp, np.clip(fig.a + fr.a, 0, 1)

def _s28_states():
    return step_states("s28", _s28_build, {"open": dict(eyes="open"), "shut": dict(eyes="closed")}, deps=(_s28_build, _s28_place), v=1, median=30)

def shot28(c, f, st):
    S = _s28_states()
    ld = chan(st, "hero", "lids")
    k = ("shut" if ld >= .5 else "open") if ld is not None else ("shut" if S28_BLINK <= f < S28_BLINK + 3 else "open")
    with cam(c, st):
        C.put(c, S[k])


# ============================================================================================== SHOT 29
# insert: the dew drop on the spider thread outside the glass, his face big and soft beyond; the drop glints at f2947
S29_GLINT = 2947

def _s29_build(glint=0.0, thread=True, blink=False):
    L, rd, rimc = (.5, -.5, .6), (-1, -.3, 0), "#ffc890"
    def place(bl):
        bg = Plane("#2a1a1a")
        wall(bg, (0, 0, 1080, 1920), base="#a8766a", shade="#2a1814", stripe="#b8867a", L=(-.3, -.5, .6), k=.3)
        bk = Plane(); bokeh(bk, [(140, 900), (420, 330), (900, 300), (1010, 470)], 46)
        face = Plane(); hx, hy, r = 730, 1000, 300
        C.hero_fig(face, hx, hy, r, -30, -6, dict(eyes="closed" if bl else "open", lid=.2, brows="calm", mouth="smile", mouth_w=.45, look=(-.6, -.6),
                   mouth_lat=-30), L, rd, rimc, ink=16, bottom=4.2)
        D.silhouette_rim(face, (-1, -.3), rimc, width=14, k=.7)
        face.rgb *= np.array([.92, .84, .74], np.float32)
        return bg, blur_plane(bk, 9), blur_plane(face, 10.0)
    bg, bk, face = _memo("s29bg%d" % int(blink), lambda: place(blink))
    glass = Plane()
    # the glass: the night outside darkens its upper left (the drop hangs against it), the streetlamp's reflection upper right
    glass.multiply(poly([(95, 225), (760, 225), (470, 900), (95, 1000)]), (.42, .4, .5), alpha=.85, blur=90)
    glass.add(ellipse(900, 260, 170, 120, -20), "#ff9a40", alpha=.35, blur=40)
    glass.add(poly([(620, 0), (760, 0), (300, 1920), (160, 1920)]), "#8aa0d8", alpha=.06, blur=20)
    fr = Plane()
    win_frame(fr, (95, 225, 1200, 1060), 40, L, (0, -1, 0), "#ffc890", col="#d8ccc0", shade="#3a2a28", ink=14)
    th = Plane()
    if thread:      # the spider thread: from the frame corner, sagging to the drop, on to the right edge
        a, m_, b = (118, 248), (330, 540), (1080, 380)
        for p0, p1 in ((a, m_), (m_, b)):
            pts = [(p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t + 16 * math.sin(math.pi * t)) for t in np.linspace(0, 1, 30)]
            th.stroke(pts, 2.6, 2.6, "#fff2d8", alpha=.9, taper=(0, 0)); th.stroke(pts, 7, 7, "#ffd8a0", alpha=.2, taper=(0, 0), blur=3)
        th.stroke([(330, 540), (330, 548)], 2.4, 2.4, "#fff2d8", taper=(0, 0))
        C.dew_drop(th, 330, 610, 64, L, glint=glint, bg_col="#2a2438")
    Lp = dict(sun=(900, 260), glow=[(900, 260, 420, (1, .6, .28), .35, 1.3), (730, 1000, 520, (1, .72, .45), .3, 1.3)] +
              ([(330, 610, 150, (1, .85, .6), .25 + .5 * glint, 1.6)] if thread else []),
              haze=[(0, 900, "#8a6a6a", .05)], bloom=(.72, .5, (1, .82, .6)), vig=.3, warm=.07)
    return [(bg, {}), (bk, {}), (face, {}), (glass, {}), (fr, dict(blur=2.5)), (th, {})], Lp, None, dict(th=th)

def _s29_states():
    jobs = [(dict(thread=False), {"base": "full"}), (dict(thread=False, blink=True), {"blink": "full"}),
            (dict(glint=0.0), {"th0": "th"}), (dict(glint=1.0), {"th1": "th"})]
    return sprite_states("s29", _s29_build, jobs, deps=(_s29_build, bokeh, win_frame), v=2, median=30)

def motes(c, f, box, n=18, seed=0, col=(1.0, .9, .75), r=(2.0, 4.5), a=.55, speed=.25):
    """live dust in the light: soft dots drifting up slowly on their own sine paths (idle life in a held picture)"""
    import skia
    x0, y0, x1, y1 = box; r_ = np.random.default_rng(seed)
    for i in range(n):
        bx, by, ph, rr, sp = r_.uniform(x0, x1), r_.uniform(y0, y1), r_.uniform(0, 6.28), r_.uniform(*r), r_.uniform(.5, 1.5)
        y = y0 + (by - y0 - f * speed * sp) % (y1 - y0); x = bx + 14 * math.sin(f * .02 * sp + ph)
        al = a * (.55 + .45 * math.sin(f * .05 + ph))
        pt = skia.Paint(AntiAlias=True, Color=skia.Color4f(col[0], col[1], col[2], max(0.0, al)))
        pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, rr * .6))
        c.drawCircle(x, y, rr, pt)

def steam(c, f, x, y, h=120, w=18, a=.28):
    """three soft wisps rising off a hot drink, each on its own loop"""
    import skia
    for k in range(3):
        t = ((f + k * 23) % 70) / 70.0
        path = skia.Path(); yy = y - t * h; xx = x + (k - 1) * w * .8
        path.moveTo(xx, yy + 30)
        path.cubicTo(xx + w * math.sin(f * .05 + k), yy + 10, xx - w * math.sin(f * .05 + k + 1), yy - 10, xx + w * .5 * math.sin(f * .04 + k), yy - 30)
        pt = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=7, StrokeCap=skia.Paint.kRound_Cap,
                        Color=skia.Color4f(1, .96, .9, a * math.sin(math.pi * t)))
        pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 4)); c.drawPath(path, pt)

def shot29(c, f, st):
    S = _s29_states()
    g = (st.get("light") or {}).get("glint")
    if g is not None: k = max(0.0, min(1.0, float(g)))
    else:
        d = f - S29_GLINT
        k = 0.0 if d < 0 else (ease_io(d / 4) if d < 4 else 1 - ease_io((d - 4) / 8))
    shut = ((st.get("actors") or {}).get("hero") or {}).get("eyes") == "closed" or (st["f0"] + 30 <= f < st["f0"] + 33) or (st["f0"] + 88 <= f < st["f0"] + 91)
    sx, sy = 3.0 * math.sin(f * 2 * math.pi / 160), 1.5 * math.sin(f * 2 * math.pi / 110)
    with cam(c, st):
        C.put(c, S["blink" if shut else "base"])
        C.put(c, S["th0"], dx=sx, dy=sy)
        if k > 0: C.put(c, S["th1"], dx=sx, dy=sy, alpha=k)
        motes(c, f, (100, 240, 1060, 1050), n=16, seed=29, col=(1, .85, .65))


# ============================================================================================== SHOT 30
# low behind the cat on the empty bed at dusk: bulbs 1-4 lit, bulb 5 dark; on 'one' the cat's head tilts the other way
S30_TILT = 3029

def _s30_place():
    L = (-.5, -.4, .7)
    bg = Plane("#4a2a3a")
    wall(bg, (0, 0, 1080, 1920), base="#e0a492", shade="#4a2638", stripe="#eab4a0", L=(-.6, -.3, .6), k=.32)
    # the dusk window light on the wall upper left (the source behind)
    bg.add(poly([(0, 120), (300, 60), (380, 760), (0, 860)]), "#ffb48a", alpha=.35, blur=40)
    gl = bulb_string(bg, [(120, 268), (300, 300), (480, 322), (660, 330), (850, 318)], 30, lit=(0, 1, 2, 3), ends=((-40, 230), (1120, 280)), sag=.12)
    # the headboard and the pillows, the duvet coming toward the lens
    form(bg, spline([(-20, 900), (700, 860), (1100, 880), (1100, 1220), (-20, 1240)], closed=True, t=.25), "#9a6448", light=L,
         shade="#4a2a20", core=.1, grad=.6, rim="#ffc0a0", rim_dir=(0, -1, 0), rim_px=8, ink=10, R=100)
    for x0, x1 in ((40, 470), (560, 1040)):
        form(bg, spline([(x0, 1150), ((x0 + x1) / 2, 1100), (x1, 1150), (x1 + 10, 1260), ((x0 + x1) / 2, 1290), (x0 - 10, 1260)], closed=True, t=.6),
             "#f0e4da", light=L, shade="#9a8090", core=.1, grad=.7, rim="#ffd8c0", rim_dir=(0, -1, 0), rim_px=6, ink=9, R=80)
    duvet(bg, [(-60, 1240), (500, 1200), (1140, 1230), (1140, 1980), (-60, 1980)], L, (0, -1, 0), "#ffc0a0", step=90, ang=30,
          folds=[[(60, 1460), (300, 1400), (520, 1450)], [(640, 1560), (860, 1500), (1060, 1540)], [(80, 1760), (380, 1700), (640, 1760)]])
    return bg, gl

def _s30_build(tilt=0):
    L, rd = (-.15, -.5, .85), (-1, -.5, 0)
    bg, gl = _memo("s30bg", _s30_place)
    cat = Plane(); cat.ink_k = 1.2
    cm = G.cat_cam(-142, -10, 560, 1120, 126, anchor=(0, 2.0, 0))
    kw = dict(head_pitch=-34, head_yaw=24, head_roll=-14) if tilt == 0 else dict(head_pitch=-34, head_yaw=-6, head_roll=24)
    G.Cat("sit", eyes="open", **kw).paint(cat, cm, L=L, rd=rd, ink=12)
    # the grade darkens the whole dusk picture; lift the cat's own paint so it lands on A's ginger (cast sheet), not brown
    cat.rgb = np.minimum(cat.rgb * np.array([1.25, 1.1, .9], np.float32), cat.a[..., None])
    D.silhouette_rim(cat, (-.6, -1), "#ffc8a0", width=12, k=.85)
    sh = Plane(); sh.multiply(ellipse(575, 1365, 290, 50), (.45, .3, .32), alpha=.8, blur=18)
    Lp = dict(sun=(120, 200), glow=glows_of(gl, 80, .55) + [(80, 300, 700, (1, .66, .5), .3, 1.2), (580, 900, 380, (1, .7, .45), .22, 1.5)],
              haze=[(0, 900, "#ffb890", .05)], motes=dict(box=(60, 120, 1020, 1100), n=30, seed=30, col="#ffe0c0"),
              bloom=(.74, .45, (1, .8, .55)), vig=.24, warm=.06)
    return [(bg, {}), (sh, {}), (cat, {})], Lp, cat.a.copy()

def _s30_states():
    """the dusk room is bright and low in contrast: the standard fit put its black point at .28 and cut the blue out of the
    ginger (brown cat). Here the black point is held at .05 and only the gamma is fitted (median L* 44)."""
    def make():
        out = {}; prm = None
        for k, kw in (("t0", dict(tilt=0)), ("t1", dict(tilt=1))):
            ly, Lp, oc = _s30_build(**kw)
            if prm is None:
                im = C.light_pass(D.compose(ly), Lp, oc)
                best = None
                for g in np.linspace(.7, 2.2, 31):
                    m = float(np.median(K.Lstar(C.grade_fixed(im[::4, ::4], (.05, g)))))
                    if best is None or abs(m - 44) < best[0]: best = (abs(m - 44), g)
                prm = (.05, float(best[1]))
            img, _ = C.finish(ly, Lp, prm, occl=oc)
            # the cat back to A's saturated ginger (the dusk haze and grade wash it): saturation and value up inside its alpha
            m = cv2.GaussianBlur(oc.astype(np.float32), (0, 0), 1.5)[..., None]
            hsv = cv2.cvtColor(np.clip(img, 0, 1).astype(np.float32), cv2.COLOR_RGB2HSV)
            hsv[..., 1] = np.clip(hsv[..., 1] * 1.75, 0, 1); hsv[..., 2] = np.clip(hsv[..., 2] * 1.12, 0, .985)
            img = img * (1 - m) + cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB) * m
            out[k] = C.rgba8(img)
        return out
    return C.kept("s30", make, deps=(_s30_build, _s30_place), v=3)

def shot30(c, f, st):
    S = _s30_states()
    b = bv(st, "cat", "tilt_confused")
    k = "t1" if ((b >= .5) if b is not None else f >= S30_TILT) else "t0"
    with cam(c, st):
        C.put(c, S[k])


# ============================================================================================== SHOT 33
# high three-quarter over the sofa: hero reclined under the blanket at left, the cat curled on its own cushion right;
# bulb 5 fills like a battery from f3317 over 40 f (ease in); the shared slow blink at f3349 (cat; hero 4 f behind)
S33_CHARGE, S33_N, S33_BLINK = 3317, 40, 3349
S33_LEVELS = (0.0, .2, .4, .6, .8, 1.0)
S33_HERO_EYES = (300, 700, 470, 820)          # patch boxes for the blink
S33_CAT_EYES = (575, 800, 1010, 1110)

def _s33_place():
    L, rd, rimc = (-.45, -.6, .6), (-.6, -1, 0), "#ffc890"
    bg = Plane("#3a2030")
    wall(bg, (0, 0, 1080, 760), base="#d49a86", shade="#3a2030", stripe="#dfac96", L=(-.6, -.4, .6), k=.3)
    # the floor lamp behind the sofa's left end (the warm source behind)
    bg.stroke([(120, 420), (130, 760)], 9, 9, "#2a2026", taper=(0, 0))
    form(bg, spline([(60, 340), (190, 340), (215, 440), (40, 440)], closed=True, t=.3), "#f4d8a0", light=(0, -1, .6), shade="#c08850", ink=7, R=40)
    # the sofa from above: back, arms, two seat cushions
    form(bg, spline([(-30, 610), (540, 570), (1110, 600), (1110, 820), (-30, 830)], closed=True, t=.35), SOFA, light=L, shade=SOFA_SH,
         core=.15, grad=.7, rim=rimc, rim_dir=(0, -1, 0), rim_px=9, ink=11, R=120)
    form(bg, spline([(-30, 800), (540, 780), (1110, 800), (1110, 1960), (-30, 1960)], closed=True, t=.2), "#7a3e50", light=L, shade=SOFA_SH,
         core=.1, grad=.6, ink=11, R=200)
    for (x0, x1) in ((20, 560), (580, 1060)):
        form(bg, spline([(x0, 830), ((x0 + x1) / 2, 812), (x1, 830), (x1 + 10, 1180), ((x0 + x1) / 2, 1200), (x0 - 10, 1180)], closed=True, t=.5),
             "#9a5868", light=L, shade=SOFA_SH, core=.1, grad=.7, rim=rimc, rim_dir=(0, -1, 0), rim_px=6, ink=10, R=120)
    form(bg, spline([(1000, 620), (1120, 640), (1120, 1960), (980, 1960), (960, 900)], closed=True, t=.4), "#7a3e50", light=L, shade=SOFA_SH,
         core=.15, grad=.7, rim=rimc, rim_dir=(-1, -.5, 0), rim_px=8, ink=11, R=90)
    sm = rast(spline([(-30, 800), (540, 780), (1110, 800), (1110, 1960), (-30, 1960)], closed=True, t=.2)).full()
    fabric(bg, sm, (-30, 780, 1110, 1960), "#7a3e50", seed=33)
    for x in (600, 860): bg.stroke([(x, 1200), (x + 10, 1960)], 6, 6, SOFA_SH, alpha=.6, taper=(0, 0))
    am = rast(spline([(1000, 620), (1120, 640), (1120, 1960), (980, 1960), (960, 900)], closed=True, t=.4)).full()
    fabric(bg, am, (950, 620, 1120, 1960), "#7a3e50", seed=34)
    bg.stroke([(990, 700), (1000, 1300), (1005, 1960)], 5, 3, "#c8889a", alpha=.5, clip=am, taper=(0, 0))
    # the cat's own cushion
    form(bg, ellipse(775, 975, 250, 135), "#e8c870", light=L, shade="#8a6a30", core=.1, grad=.7, rim=rimc, rim_dir=(0, -1, 0), rim_px=6, ink=10, R=100)
    return bg

def _s33_build(charge=0.0, hero_eyes="half", cat_eyes="half"):
    L, rd, rimc = (-.45, -.6, .6), (-.6, -1, 0), "#ffc890"
    bg = _memo("s33bg", _s33_place)
    top = Plane()
    gl = bulb_string(top, [(380, 250), (760, 300)], 34, lit=(0,), ends=((-40, 180), (1120, 230)), sag=.12)
    g5 = bulb(top, 760, 300, 34, 0.0, (-.4, -.5, .7), 6, charge=charge if charge < 1 else 1.0) if charge > 0 else None
    fig = Plane(); hx, hy, r = 380, 760, 168
    hl = {"half": .55, "slit": .85}.get(hero_eyes, .55)
    sp = dict(eyes="closed" if hero_eyes == "closed" else "open", lid=hl, brows="calm", mouth="smile", mouth_w=.55, look=(.3, .1), mouth_lat=-30)
    C.hero_fig(fig, hx, hy, r, 24, 22, sp, L, rd, rimc, ink=12, bottom=5.5, lean=-.12)
    D.silhouette_rim(fig, (-.6, -1), rimc, width=11, k=.75)
    # the blanket over him to the chest, folded at the top edge
    bl = Plane()
    C.blanket(bl, spline([(40, 1010), (300, 960), (620, 1000), (720, 1200), (700, 1960), (0, 1960), (-20, 1200)], closed=True, t=.5), L, rd, rimc, ink=11, checks=70)
    form(bl, spline([(30, 1000), (300, 950), (630, 992), (610, 1050), (300, 1020), (40, 1060)], closed=True, t=.5), "#d87058", light=L, shade="#5a1a14",
         core=.0, grad=.6, rim=rimc, rim_dir=(0, -1, 0), rim_px=6, ink=10, R=40)
    cat = Plane(); cat.ink_k = 1.2
    ce = {"half": dict(eyes="open", lid=.5), "slit": dict(eyes="half", lid=.4), "closed": dict(eyes="closed")}[cat_eyes]
    G.Cat("curl", **ce).paint(cat, G.cat_cam(2, 30, 775, 935, 78, anchor=(0, 1.0, 0)), L=L, rd=rd, ink=11)
    D.silhouette_rim(cat, (-.5, -1), rimc, width=8, k=.7)
    glows = glows_of(gl, 80, .5) + ([(g5[0], g5[1], 80 + 30 * charge, WARM, .55 * charge, 1.6)] if g5 else [])
    Lp = dict(sun=(130, 390), glow=[(130, 390, 420, (1, .72, .42), .5, 1.3)] + glows,
              haze=[(0, 800, "#ffb890", .05)], motes=dict(box=(60, 120, 1020, 900), n=24, seed=33, col="#ffe0c0"),
              bloom=(.74, .42, (1, .8, .55)), vig=.24, warm=.06)
    return [(bg, {}), (top, {}), (cat, {}), (fig, {}), (bl, {})], Lp, np.clip(fig.a + cat.a + bl.a, 0, 1)

def _s33_states():
    def make():
        out = {}; prm = None
        for k in S33_LEVELS:
            ly, Lp, oc = _s33_build(charge=k); img, p2 = C.finish(ly, Lp, prm, median=32, occl=oc)
            if prm is None: prm = p2
            out["c%d" % int(k * 100)] = C.rgba8(img)
            if k == 1.0:
                for nm, kw in (("h_slit", dict(hero_eyes="slit")), ("h_closed", dict(hero_eyes="closed")),
                               ("c_slit", dict(cat_eyes="slit")), ("c_closed", dict(cat_eyes="closed"))):
                    ly, Lp, oc = _s33_build(charge=1.0, **kw); img2, _ = C.finish(ly, Lp, prm, median=32, occl=oc)
                    out[nm] = C.patch_of(img2, S33_HERO_EYES if nm[0] == "h" else S33_CAT_EYES, feather=14)
        return out
    return C.kept("s33", make, deps=(_s33_build, _s33_place, bulb, bulb_string), v=1)

def _blink_key(f, start):
    """slow blink: lids down over 6 frames, 2 held, up over 6 -> None | 'slit' | 'closed'"""
    d = f - start
    if d < 0 or d >= 14: return None
    return "slit" if (d < 4 or d >= 10) else "closed"

def shot33(c, f, st):
    S = _s33_states()
    b = bv(st, "bulbs", "charge_5")
    t = b if b is not None else prog(f, S33_CHARGE, S33_N, ease_in)
    pos = t * (len(S33_LEVELS) - 1); i = int(min(len(S33_LEVELS) - 2, math.floor(pos))); fr = pos - i
    with cam(c, st):
        C.put(c, S["c%d" % int(S33_LEVELS[i] * 100)])
        if fr > 0: C.put(c, S["c%d" % int(S33_LEVELS[i + 1] * 100)], alpha=fr)
        lc, lh = chan(st, "cat", "lids"), chan(st, "hero", "lids")
        if lc is not None or lh is not None:
            lv = lambda v: None if (v is None or v < .25) else ("slit" if v < .75 else "closed")
            kc, kh = lv(lc), lv(lh)
        else:
            kc = _blink_key(f, S33_BLINK); kh = _blink_key(f, S33_BLINK + 4)
        if kc: C.put(c, S["c_" + kc])
        motes(c, f, (40, 330, 700, 1000), n=18, seed=33, col=(1, .88, .62))
        if kh: C.put(c, S["h_" + kh])


# ============================================================================================== SHOT 37
# from the neighbour's side at blue hour: his warm window in the brick, him writing at the desk, the cat asleep on the sill,
# the five bulbs behind him; the writing loops on threes
S37_WIN = (250, 470, 830, 1100)

def _s37_place():
    L, rd = (-.3, -.5, .7), (0, -1, 0)
    bg = Plane("#141a34")
    sky = poly([(0, 0), (1080, 0), (1080, 330), (0, 330)])
    bg.grad(sky, [(0, "#3a3c58"), (1, "#8a7e92")], (0, 0), (0, 330))
    bricks(bg, (0, 260, 1080, 1920), col="#5e3e36", shade="#1a1214", mortar="#2a2022", L=(.2, -.6, .6), seed=37, k=.75)
    form(bg, poly([(0, 230), (1080, 230), (1080, 280), (0, 280)]), "#4a4a6a", light=L, shade="#141828", ink=6, R=20)
    # the interior: peach wall warm, the string with five lit bulbs, the desk with a lamp, a shelf
    x0, y0, x1, y1 = S37_WIN
    inn = Plane("#3a2030")
    wall(inn, (x0, y0, x1, y1), base="#f0b490", shade="#8a4a4a", stripe="#f8c4a0", L=(.2, -.5, .7), step=48, k=.3)
    gl = bulb_string(inn, [(300, 560), (420, 584), (540, 596), (660, 592), (780, 578)], 15, ends=((240, 530), (840, 560)), sag=.1)
    form(inn, poly([(x0, 960), (x1, 960), (x1, 1000), (x0, 1000)]), "#8a5a3a", light=L, shade="#3a2018", ink=6, R=20)
    inn.flat(poly([(x0, 1000), (x1, 1000), (x1, y1), (x0, y1)]), "#4a2a2a")
    form(inn, spline([(720, 860), (790, 860), (800, 900), (710, 900)], closed=True, t=.3), "#3a6a7a", light=(0, -1, .6), shade="#14242a", ink=5, R=20)
    inn.stroke([(755, 900), (755, 960)], 6, 6, "#2a2028", taper=(0, 0))
    return bg, inn, gl

def _s37_build(phase=0):
    L, rd, rimc = (-.2, -.5, .7), (-.5, -1, 0), "#ffd8a8"
    bg, inn, gl = _memo("s37bg", _s37_place)
    x0, y0, x1, y1 = S37_WIN
    fig = Plane(); hx, hy, r = 545, 735, 108
    sp = dict(eyes="open", lid=.45, brows="calm", mouth="smile", mouth_w=.45, look=(.3, .6), mouth_lat=-30)
    hand = [(600, 958), (628, 952), (652, 962)][phase]
    def hold(p, hd): pencil_at(p, hd, r * .26, (hd[0] - 14, hd[1] + 30), L, rd)
    an = C.hero_fig(fig, hx, hy, r, 30, 16, sp, L, rd, rimc, ink=9, bottom=4.0,
                    arms=[dict(sh="far", hand=(470, 975), bend=.2, hr=r * .26, front=False)])
    notebook(fig, (480, 958, 680, 1000), L, rd, rimc, ink=5, lines=False)
    G.harm(fig, an["near"], hand, L, rd, r * .26, ink=9, bend=-.25, rim=rimc, hold=hold)
    D.silhouette_rim(fig, (-.4, -1), rimc, width=7, k=.7)
    room = Plane(); room.rgb[:] = inn.rgb; room.a[:] = inn.a
    D.compose  # noqa
    inside = Plane()
    for pl_ in (inn, fig):
        a = pl_.a[..., None]; inside.rgb = pl_.rgb + inside.rgb * (1 - a); inside.a = pl_.a + inside.a * (1 - pl_.a)
    clipm = np.zeros((H, W), np.float32); clipm[y0:y1, x0:x1] = 1
    inside.rgb *= clipm[..., None]; inside.a *= clipm
    # the cat asleep in a curl on the inside sill against the glass
    cat = Plane(); cat.ink_k = 1.0
    G.Cat("curl", eyes="closed").paint(cat, G.cat_cam(80, 6, 700, 1080, 42, anchor=(0, .8, 0)), L=L, rd=rd, ink=7)
    D.silhouette_rim(cat, (0, -1), rimc, width=6, k=.7)
    fr = Plane()
    win_frame(fr, S37_WIN, 34, L, rd, "#a8b8ff", col="#e0d4c4", shade="#3a3a5a", ink=8, mull=370)
    # the glass: a faint cool sheen over the inside
    fr.add(poly([(560, y0), (640, y0), (400, y1), (320, y1)]), "#a0b8ff", alpha=.06, blur=12)
    # the neighbour's own curtain edge, soft in the near left
    cur = Plane()
    form(cur, spline([(-40, -20), (150, -20), (120, 600), (170, 1300), (110, 1960), (-40, 1960)], closed=True, t=.4), "#4a4448", light=(.6, -.3, .6),
         shade="#14100e", core=.2, grad=.7, ink=8, R=120)
    for x in (40, 95): cur.stroke([(x, -20), (x - 10, 900), (x + 5, 1960)], 10, 6, "#100c0a", alpha=.5, taper=(0, 0))
    Lp = dict(sun=(540, 590), glow=glows_of(gl, 40, .6) + [(540, 760, 520, (1, .72, .45), .5, 1.2)],
              haze=[(0, 400, "#6a7ac8", .06)], bloom=(.74, .45, (1, .8, .55)), vig=.28, warm=.05)
    return [(bg, {}), (inside, {}), (cat, {}), (fr, {}), (cur, dict(blur=8.0))], Lp, np.clip(fig.a + fr.a, 0, 1)

def _s37_states():
    return step_states("s37", _s37_build, {"w%d" % k: dict(phase=k) for k in range(3)}, deps=(_s37_build, _s37_place, notebook, pencil_at), v=1, median=30)

def shot37(c, f, st):
    S = _s37_states()
    d = drawing_of(st, "hero")
    if d in ("desk_write_34R_window", "desk_write_b"): k = "w0" if d == "desk_write_34R_window" else "w2"
    else: k = "w%d" % (((f - st["f0"]) // 3) % 3)
    with cam(c, st):
        C.put(c, S[k])


# ============================================================================================== SHOT 38
# close right profile writing, the five bulbs as soft discs behind; on 'silence' the pencil stops and a small smile comes
S38_STOP = 3813

def _s38_place():
    bg = Plane("#2a1c1a")
    wall(bg, (0, 0, 1080, 1920), base="#b08e80", shade="#3a2420", stripe="#bc9a8c", L=(.6, -.4, .6), k=.28)
    bg.add(poly([(700, 0), (1080, 0), (1080, 1300), (800, 1300)]), "#8aa0d0", alpha=.16, blur=60)
    bk = Plane(); bokeh(bk, [(90, 300), (290, 352), (500, 380), (720, 368), (930, 330)], 62)
    return bg, blur_plane(bk, 10)

def _s38_build(phase=0, smile=False):
    L, rd, rimc = (.6, -.4, .6), (1, -.2, 0), "#a8c0ff"
    bg, bk = _memo("s38bg", _s38_place)
    fig = Plane(); hx, hy, r = 500, 690, 215
    sp = dict(eyes="open", lid=.5, brows="calm", mouth="smile" if smile else "flat", mouth_w=.5 if smile else .35, look=(.2, .7), mouth_lat=-30)
    hand = [(720, 1050), (752, 1042), (780, 1056)][phase] if not smile else (735, 1030)
    tip = (hand[0] - 10, hand[1] + 70) if not smile else (hand[0] - 30, hand[1] + 56)
    def hold(p, hd): pencil_at(p, hd, r * .27, tip, L, rd)
    desk = Plane()
    form(desk, poly([(-20, 1090), (1100, 1070), (1100, 1960), (-20, 1960)]), "#946446", light=(.3, -.7, .6), shade="#2a1410", core=.1, grad=.6,
         rim="#a8c0ff", rim_dir=(0, -1, 0), rim_px=6, ink=10, R=200)
    dm = rast(poly([(-20, 1090), (1100, 1070), (1100, 1960), (-20, 1960)])).full()
    wood_grain(desk, dm, (-20, 1070, 1100, 1960), base="#946446", seed=38, k=1.8)
    for y in (1180, 1300, 1460, 1650): desk.stroke([(-20, y), (1100, y - 18)], 3, 3, "#3a2018", alpha=.4, taper=(0, 0))
    C.mug(desk, 170, 1150, 120, L, rd, rimc, col="#e8b84a")
    form(desk, poly([(990, 990), (1070, 990), (1080, 1140), (980, 1140)]), "#3a6a7a", light=L, shade="#14242a", core=.1, ink=8, R=30)
    for k_, (dx_, cl) in enumerate(((0, "#f4c52e"), (22, "#c84a3a"), (44, "#3a6a8a"))):
        desk.stroke([(1000 + dx_, 995), (995 + dx_ * 1.2, 900 - k_ * 14)], 12, 12, cl, taper=(0, 0)); desk.stroke([(1000 + dx_, 995), (995 + dx_ * 1.2, 900 - k_ * 14)], 16, 16, INK, alpha=.0)
    notebook(desk, (430, 1085, 960, 1260), L, rd, rimc, ink=8, ang=-3, written=.7)
    an = C.hero_fig(fig, hx, hy, r, 80, 20, sp, L, rd, rimc, ink=14, bottom=7.0, pencil=False)
    D.silhouette_rim(fig, (1, -.3), rimc, width=13, k=.85)
    D.silhouette_rim(fig, (-.7, -1), "#ffc070", width=10, k=.6)
    arm = Plane()
    G.harm(arm, an["near"], hand, L, rd, r * .27, ink=14, bend=-.3, rim=rimc, hold=hold)
    D.silhouette_rim(arm, (1, -.3), rimc, width=9, k=.7)
    Lp = dict(sun=(500, 360), glow=[(500, 360, 600, WARM, .3, 1.2), (950, 500, 500, (.55, .65, 1.0), .25, 1.3)],
              haze=[(0, 700, "#8a7ad8", .05)], bloom=(.74, .45, (1, .8, .55)), vig=.28, warm=.05)
    return [(bg, {}), (bk, {}), (fig, {}), (desk, {}), (arm, {})], Lp, np.clip(fig.a + arm.a, 0, 1)

def _s38_states():
    g = {"w%d" % k: dict(phase=k) for k in range(3)}; g["smile"] = dict(smile=True)
    return step_states("s38", _s38_build, g, deps=(_s38_build, _s38_place, notebook, pencil_at), v=1, median=30)

def shot38(c, f, st):
    S = _s38_states()
    b = bv(st, "hero", "smile_small")
    stop = (b >= .5) if b is not None else f >= S38_STOP
    d = drawing_of(st, "hero")
    if stop: k = "smile"
    elif d in ("write_profile_R", "write_profile_R_b"): k = "w0" if d == "write_profile_R" else "w2"
    else: k = "w%d" % (((f - st["f0"]) // 3) % 3)
    with cam(c, st):
        C.put(c, S[k])
        steam(c, f, 170, 1080, h=140, w=16, a=.3)
        motes(c, f, (640, 120, 1060, 1050), n=16, seed=38, col=(.85, .9, 1.0))


# ============================================================================================== SHOTS 39-41 (the outro at the desk chair)
S39_UP, S40_DOWN, S41_EYES, S41_TURN = 3910, 4025, 4118, 4121

def _blue_room(seed, bulbs_y, bulb_xs, rb, blur=0.0, window=None):
    bg = Plane("#2a1c1a")
    wall(bg, (0, 0, 1080, 1920), base="#c09a8a", shade="#3e2622", stripe="#cca898", L=(-.4, -.5, .6), k=.28)
    if window:
        x0, y0, x1, y1 = window
        bg.grad(poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), [(0, "#3a5aa8"), (1, "#8a9ad8")], (0, y0), (0, y1))
        win_frame(bg, window, 34, (-.3, -.5, .7), (0, -1, 0), "#c8d4ff", col="#cfc4c8", shade="#2a2a4a", ink=8, mull=(x0 + x1) / 2)
    C.shelf_books(bg, 30, 330, 980, (-.4, -.5, .7), seed=seed, hmin=90, hmax=150)
    bg.multiply(poly([(20, 1004), (340, 1004), (340, 1040), (20, 1040)]), (.5, .45, .6), alpha=.6, blur=10)
    if not window:
        pm = form(bg, poly([(760, 640), (1010, 620), (1020, 960), (770, 975)]), "#e0b040", light=(-.4, -.5, .7), shade="#6a4a20", core=.1, grad=.5, ink=8, R=60).full()
        bg.flat(ellipse(890, 760, 80, 80), "#c84a3a", clip=pm); bg.flat(poly([(790, 880), (990, 866), (992, 900), (792, 914)]), "#2a2a3a", clip=pm)
        bg.flat(ellipse(780, 650, 8, 8), "#d8d0c8"); bg.flat(ellipse(1000, 632, 8, 8), "#d8d0c8")
    top = Plane()
    gl = bulb_string(top, [(x, y) for x, y in zip(bulb_xs, bulbs_y)], rb, ends=((-40, bulbs_y[0] - 50), (1120, bulbs_y[-1] - 40)), sag=.1)
    if blur: top = blur_plane(top, blur)
    return bg, top, gl

def _s39_build(up=False, blink=False):
    L, rd, rimc = (-.3, -.5, .7), (-.6, -1, 0), "#ffd0a0"
    bg, top, gl = _memo("s39bg", lambda: _blue_room(39, (258, 290, 306, 300, 280), (130, 330, 530, 730, 930), 26, window=(780, 520, 1150, 1080)))
    chair = Plane()
    form(chair, spline([(330, 760), (900, 740), (930, 1300), (300, 1320)], closed=True, t=.35), "#2a2a3a", light=L, shade="#0a0a14", core=.1, grad=.6,
         rim="#9ab0ff", rim_dir=(1, -.4, 0), rim_px=8, ink=11, R=120)
    fig = Plane(); hx, hy, r = 600, 690, 190
    sp = dict(eyes="closed" if blink else "open", lid=.05, brows="up", mouth="laugh" if up else "smile", mouth_w=.7, look=(-.08, 0), mouth_lat=-28)
    arms = [dict(sh="far", hand=(hx + r * .45, hy + r * 2.6), bend=.2, hr=r * .28)]
    if up: arms = [dict(sh="near", hand=(390, 430), bend=-.35, hr=r * .3, before_head=False)] + arms
    else: arms = [dict(sh="near", hand=(hx - r * .7, hy + r * 2.65), bend=-.2, hr=r * .3)] + arms
    C.hero_fig(fig, hx, hy, r, 28, -8, sp, L, rd, rimc, ink=13, bottom=7.6, arms=arms)
    D.silhouette_rim(fig, (-.6, -1), rimc, width=12, k=.8)
    D.silhouette_rim(fig, (1, -.2), "#9ab0ff", width=9, k=.6)
    Lp = dict(sun=(530, 300), glow=glows_of(gl, 80, .55) + [(530, 380, 600, WARM, .3, 1.2), (960, 800, 450, (.55, .65, 1), .25, 1.3)],
              haze=[(0, 700, "#8a7ad8", .05)], motes=dict(box=(60, 120, 1020, 1100), n=24, seed=39, col="#ffe0c0"),
              bloom=(.74, .45, (1, .8, .55)), vig=.24, warm=.05)
    return [(bg, {}), (top, {}), (chair, {}), (fig, {})], Lp, np.clip(fig.a + chair.a, 0, 1)

def _s39_states():
    return step_states("s39", _s39_build, {"down": dict(up=False), "up": dict(up=True), "blink": dict(up=False, blink=True)}, deps=(_s39_build, _blue_room, bulb_string), v=1, median=32)

def shot39(c, f, st):
    S = _s39_states()
    b = bv(st, "hero", "address_bulbs")
    up = (b >= .5) if b is not None else f >= S39_UP
    shut = ((st.get("actors") or {}).get("hero") or {}).get("eyes") == "closed"
    k = "up" if up else ("blink" if shut or (not st.get("beats") and st["f0"] + 14 <= f < st["f0"] + 17) else "down")
    with cam(c, st):
        C.put(c, S[k])
        motes(c, f, (40, 360, 1040, 1250), n=14, seed=39, col=(1, .88, .65))

def _s40_build(point=False):
    L, rd, rimc = (-.2, -.6, .7), (0, -1, 0), "#a8c0ff"
    def place():
        bg = Plane("#2a1a24")
        # the floor boards from above, the desk corner at the right, a rug edge
        form(bg, poly([(0, 0), (1080, 0), (1080, 1920), (0, 1920)]), "#8a6044", light=(-.2, -.6, .7), shade="#2a1410", core=-.5, grad=.6, ink=0, R=800)
        for k_, x in enumerate(np.arange(-300, 1400, 120)):
            bg.stroke([(x, 0), (x + 260, 1920)], 4, 4, "#3a2018", alpha=.6, taper=(0, 0))
            for y in np.arange((k_ * 311) % 500, 1920, 520): bg.stroke([(x + y * .135, y), (x + y * .135 + 120, y + 6)], 3, 3, "#3a2018", alpha=.5, taper=(0, 0))
        form(bg, spline([(-40, 1250), (500, 1180), (1120, 1300), (1120, 1960), (-40, 1960)], closed=True, t=.4), "#3e5a6a", light=L, shade="#141e28",
             core=.0, grad=.6, ink=8, R=200)
        form(bg, poly([(820, -20), (1100, -20), (1100, 760), (870, 700)]), "#6a4430", light=L, shade="#1a0c08", core=.1, grad=.5,
             rim="#a8c0ff", rim_dir=(-1, -.2, 0), rim_px=8, ink=10, R=100)
        notebook(bg, (870, 120, 1060, 300), L, rd, rimc, ink=6, ang=12, written=.8)
        # the chair seat and back seen from above around him
        form(bg, ellipse(520, 1000, 330, 250), "#2a2a3a", light=L, shade="#0a0a14", core=.1, grad=.6, rim="#9ab0ff", rim_dir=(0, -1, 0), rim_px=8, ink=11, R=150)
        bg.multiply(ellipse(520, 1080, 360, 200), (.4, .35, .45), alpha=.7, blur=30)
        return bg
    bg = _memo("s40bg", place)
    fig = Plane(); hx, hy, r = 520, 640, 200
    sp = dict(eyes="open", lid=.0, brows="up", mouth="talk" if point else "smile", mouth_w=.6, look=(.05, -.25), mouth_lat=-28)
    if point:   # the arm straight out and down past his side: a new silhouette, the ball hand aimed at the comments below
        arms = [dict(sh="far", hand=(940, 1105), bend=-.08, hr=r * .3), dict(sh="near", hand=(hx - r * .1, hy + r * 2.5), bend=.2, hr=r * .28)]
    else:       # rest: both hands together in his lap
        arms = [dict(sh="far", hand=(hx + r * .3, hy + r * 2.55), bend=-.2, hr=r * .3), dict(sh="near", hand=(hx - r * .25, hy + r * 2.6), bend=.2, hr=r * .28)]
    C.hero_fig(fig, hx, hy, r, -26, 6, sp, L, rd, rimc, ink=13, bottom=7.0, arms=arms, w=1.08)
    if point:   # two small down chevrons under the hand (above the caption band)
        for k_ in range(2):
            y_ = 1172 + k_ * 36
            fig.stroke([(912, y_), (940, y_ + 24), (968, y_)], 9, 9, "#ffffff", alpha=.9 - k_ * .3, taper=(0, 0))
    D.silhouette_rim(fig, (0, -1), rimc, width=12, k=.85)
    Lp = dict(sun=(540, -100), glow=[(540, -100, 900, (.6, .7, 1.0), .35, 1.2), (300, -80, 500, WARM, .35, 1.3)],
              haze=[(0, 600, "#8a9ae0", .05)], motes=dict(box=(60, 80, 1020, 900), n=22, seed=40, col="#e0e8ff"),
              bloom=(.74, .45, (.9, .9, 1)), vig=.26, warm=.05)
    return [(bg, {}), (fig, {})], Lp, fig.a.copy()

def _s40_states():
    return step_states("s40", _s40_build, {"rest": dict(point=False), "point": dict(point=True)}, deps=(_s40_build, notebook), v=1, median=32)

def shot40(c, f, st):
    S = _s40_states()
    b = bv(st, "hero", "gesture_down")
    k = "point" if ((b >= .5) if b is not None else f >= S40_DOWN) else "rest"
    with cam(c, st):
        C.put(c, S[k])

S41_YAWS = (30, 14, -2, -18, -32)

def _s41_build(yaw=30, look=0.0, blink=False):
    L, rd, rimc = (-.3, -.5, .7), (-.6, -1, 0), "#ffd0a0"
    def place():
        bg, top, gl = _blue_room(41, (230, 268, 290, 286, 262), (110, 320, 540, 760, 980), 30)
        return bg, blur_plane(top, 9), gl
    bg, top, gl = _memo("s41bg", place)
    fig = Plane(); hx, hy, r = 600, 720, 238
    lk = (-.75 * look + (yaw - 30) / 100.0 * 0, 0)
    sp = dict(eyes="closed" if blink else "open", lid=.25, brows="raised" if look > .5 else "calm", mouth="smirk", mouth_w=.5, look=(-.8 * look, 0), mouth_lat=-30)
    C.hero_fig(fig, hx, hy, r, yaw, -2, sp, L, rd, rimc, ink=15, bottom=6.0, pencil=False)
    D.silhouette_rim(fig, (-.6, -1), rimc, width=13, k=.8)
    D.silhouette_rim(fig, (1, -.2), "#9ab0ff", width=9, k=.55)
    Lp = dict(sun=(540, 270), glow=glows_of(gl, 90, .45) + [(540, 330, 600, WARM, .3, 1.2)],
              haze=[(0, 600, "#8a7ad8", .05)], bloom=(.74, .45, (1, .8, .55)), vig=.26, warm=.05)
    return [(bg, {}), (top, {}), (fig, {})], Lp, fig.a.copy()

def _s41_states():
    g = {"y30": dict(yaw=30), "y30L": dict(yaw=30, look=1.0), "blink": dict(yaw=30, blink=True)}
    for y in S41_YAWS[1:]: g["y%d" % y] = dict(yaw=y, look=1.0)
    return step_states("s41", _s41_build, g, deps=(_s41_build, _blue_room, bulb_string), v=1, median=32)

def shot41(c, f, st):
    S = _s41_states()
    a = (st.get("actors") or {}).get("hero") or {}
    eb = float(a.get("eyes.blend") or 0) if a.get("eyes.drawing_b") == "eyes_screen_left" else None
    hb = bv(st, "hero", "turn_left")
    if eb is None and hb is None:          # no beats: the shot-list frames
        eb = 1.0 if f >= S41_EYES else 0.0
        hb = prog(f, S41_TURN, 10) if f >= S41_TURN else 0.0
    hb = hb or 0.0; eb = eb or 0.0
    if hb > .02:
        i = int(round(min(1.0, hb) * (len(S41_YAWS) - 1)))
        k = "y%d" % S41_YAWS[i] if i > 0 else "y30L"
    elif eb >= .5: k = "y30L"
    else: k = "blink" if a.get("eyes") == "closed" else "y30"
    with cam(c, st):
        C.put(c, S[k])
        motes(c, f, (40, 300, 1040, 1250), n=14, seed=41, col=(1, .88, .65))


SHOTS = {28: shot28, 29: shot29, 30: shot30, 33: shot33, 37: shot37, 38: shot38, 39: shot39, 40: shot40, 41: shot41}
