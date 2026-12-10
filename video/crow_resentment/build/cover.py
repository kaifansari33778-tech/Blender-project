"""crow_resentment Shorts cover, 1080x1920. Winter night. Behind and BIGGER, filling the upper left: the warm lit window of the
house, the boy inside laughing in his red bobble cap with a mug, amber room, curtains, its light spilling onto the wall and the
snow. Front RIGHT and big: the crow on the frosted fence-post cap, thin, snow on its back, crest up, the lock-on glare with one
eye on the window, gold rim from the window on its near edge, the cold blue night on the rest. Title low, plain heavy capitals, no
strip: LET IT / GO (GO in yellow), right of centre, the bottom-left corner (view count) kept clear.
python3 build/cover.py  ->  cover.png  +  work/A/cover_small.png (270x480 check)"""
import os, sys, math
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import crow_cast as G
from crow_cast import D, Plane, form, ellipse, spline, poly, rast, mix, INK_W, W, H, Crow, crow_cam, RIM_GOLD, BSPEC
import shots_A as A
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "agents", "artist", "kit"))
import doodle

OUT = os.path.join(HERE, "..", "cover.png")
SMALL = os.path.join(HERE, "..", "work", "A", "cover_small.png")

WIN = (40, 170, 780, 1010)            # the window opening (x0, y0, x1, y1): the warm room
BOY = (330, 640, 165)                 # his head (x, y, r)
CROW = (775, 1450, 124)               # crow feet on the post cap (x, y), px per crow unit
POST_W = 250
WARM = "#ffb45a"
COLD_L = (.55, -.55, .62)             # the cold moonlit key from the upper right (in front of the crow)
RD_WIN = (-1.0, -.25)                 # the rim on the crow from the window, at its left
SNOW_CAP = 0.0                        # the kit's crown pad reads as a white beret at cover size: snow along the back instead

# ---------------------------------------------------------------- the place
def wall_and_snow():
    p = Plane(); p.ink_k = 1.0
    r_ = np.random.default_rng(5)
    # the clapboard wall in night blue (the house front), a warm wash near the window added in the light pass
    p.grad(poly([(0, 0), (W, 0), (W, 1180), (0, 1180)]), [(0, "#2c3452"), (1, "#3a4466")], (0, 0), (0, 1180))
    for k in range(26):
        y = 20 + k * 46
        p.stroke([(0, y), (W, y + 6)], 5, 5, "#1c2238", alpha=.55, taper=(0, 0))
        p.stroke([(0, y + 6), (W, y + 12)], 3, 3, "#4c5880", alpha=.35, taper=(0, 0))
    # the eave and the dark sky strip at the very top right
    p.flat(poly([(560, 0), (W, 0), (W, 60), (560, 30)]), "#121830")
    # the snow: lawn from 1180 down, three bands, wind ridges, the drift along the wall foot
    p.grad(poly([(0, 1150), (W, 1150), (W, H), (0, H)]), [(0, "#9aa8d4"), (.35, "#b8c4ea"), (1, "#7080b4")], (0, 1150), (0, H))
    p.flat(spline([(-40, 1185), (200, 1150), (500, 1170), (800, 1140), (1120, 1165), (1120, 1240), (-40, 1240)], t=.5), "#c4cfee", blur=6)
    p.stroke([(-20, 1180), (1100, 1150)], 10, 10, "#1c2238", alpha=.35, blur=6, taper=(0, 0))
    for k in range(9):
        y = 1300 + k * 70 + r_.uniform(-20, 20); x0 = r_.uniform(-200, 500)
        p.stroke([(x0, y), (x0 + 300, y - 14), (x0 + 700, y + 6)], 14, 6, "#dfe6fa", alpha=.35, blur=5, taper=(.3, .3))
        p.stroke([(x0, y + 16), (x0 + 300, y + 2), (x0 + 700, y + 22)], 12, 5, "#4a5684", alpha=.25, blur=6, taper=(.3, .3))
    x0, y0, x1, y1 = WIN
    p.flat(poly([(x0 + 10, 1175), (x1 - 10, 1175), (x1 + 300, 1760), (x0 - 160, 1760)]), "#ffb868", alpha=.55, blur=60)
    p.flat(poly([(x0 + 60, 1185), (x1 - 60, 1185), (x1 + 120, 1500), (x0 - 40, 1500)]), "#ffd8a0", alpha=.4, blur=40)
    # the glazing bars' shadows in the pool (the cross of the window laid on the snow)
    p.stroke([(600, 1185), (700, 1700)], 22, 40, "#4a4a80", alpha=.28, blur=14, taper=(0, 0))
    p.stroke([(x0 - 40, 1290), (x1 + 120, 1290)], 18, 22, "#4a4a80", alpha=.22, blur=14, taper=(0, 0))
    return p

def window_room():
    """the room seen through the glass: amber wallpaper, a lamp, the far curtain-lit wall (behind the boy)"""
    x0, y0, x1, y1 = WIN
    p = Plane()
    gm = rast(poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), pad=2).full()
    p.grad(poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), [(0, "#f0b060"), (.6, "#d88a40"), (1, "#a85a2c")], (x0, y0), (x0, y1))
    for k in range(12):
        x = x0 + 20 + k * 66
        p.stroke([(x, y0), (x, y1)], 18, 18, "#c8763a", alpha=.45, clip=gm, taper=(0, 0))
    # a standard lamp at the right of the room: shade and its glow
    lx, ly = 650, 470
    p.flat(ellipse(lx, ly, 160, 160), "#fff0c0", alpha=.55, blur=80, clip=gm)
    form(p, poly([(lx - 60, ly - 70), (lx + 60, ly - 70), (lx + 90, ly + 30), (lx - 90, ly + 30)]), "#ffe6a8", light=(0, .3, 1), shade="#e8a050",
         core=.05, ink=6, R=40)
    p.stroke([(lx, ly + 30), (lx, y1)], 9, 9, "#5a3420", clip=gm, taper=(0, 0))
    # a picture frame on the wall at the left (a home)
    form(p, poly([(x0 + 40, 250), (x0 + 170, 250), (x0 + 170, 400), (x0 + 40, 400)]), "#7a4a2a", light=(.3, -.5, .7), shade="#3a2012", core=.1, ink=5, R=20)
    p.flat(poly([(x0 + 58, 268), (x0 + 152, 268), (x0 + 152, 382), (x0 + 58, 382)]), "#e8c890")
    p.flat(ellipse(x0 + 105, 340, 34, 28), "#8aa060", alpha=.8)
    # a sofa back behind him
    form(p, spline([(x0 - 20, 980), (x0 + 30, 800), (x1 - 40, 790), (x1 + 20, 980)], t=.5), "#8a3a2e", light=(.3, -.6, .7), shade="#4a1a18", core=.1, ink=6, R=90)
    return p

def mug(p, hand):
    hx, hy = hand
    body = poly([(hx - 46, hy - 70), (hx + 46, hy - 70), (hx + 40, hy + 30), (hx - 40, hy + 30)])
    form(p, body, "#f0f0ea", light=(.3, -.5, .7), shade="#b8a8a0", core=.08, ink=7, R=30)
    p.flat(ellipse(hx, hy - 70, 46, 12), "#5a2e18")
    p.ink(ellipse(hx, hy - 70, 46, 12), 4, INK_W)
    p.stroke([(hx - 30, hy - 18), (hx + 30, hy - 18)], 14, 14, "#d83a2a", taper=(0, 0))
    for k in range(3):        # steam
        sx = hx - 20 + k * 20
        p.stroke([(sx, hy - 90), (sx + 10, hy - 120), (sx - 6, hy - 150), (sx + 6, hy - 180)], 6, 2, "#ffffff", alpha=.45, blur=3, taper=(.2, .6))

def boy_planes():
    p = Plane(); p.ink_k = 1.3
    hx, hy, r = BOY
    spec = BSPEC(eyes="happy", mouth="laugh", brows="up", look=(.3, 0))
    G.boy(p, hx, hy, r, 18, -6, spec, (.5, -.45, .7), (.9, -.6), ink=14, rim="#ffe0a0", jumper=True, bottom=4.0, bobble_dx=r * .12,
          arms=[dict(sh="right", hand=(hx + r * 1.2, hy + r * 2.05), bend=.15, hr=r * .3, hold=mug)])
    D.silhouette_rim(p, (1, -.5), "#ffe2a8", width=9, k=.65)
    x0, y0, x1, y1 = WIN                                     # he is INSIDE: cut to the glass
    gm = np.zeros((H, W), np.float32); gm[y0:y1, x0:x1] = 1
    p.rgb *= gm[..., None]; p.a *= gm
    return p

def window_front():
    """the frame, the glazing bars, the curtains, the glass sheen, the snowy sill and the icicles (drawn over the room and the boy)"""
    x0, y0, x1, y1 = WIN
    p = Plane()
    L = (.4, -.5, .7)
    fr = 34
    outer = poly([(x0 - fr, y0 - fr), (x1 + fr, y0 - fr), (x1 + fr, y1 + fr), (x0 - fr, y1 + fr)])
    inner = poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    m_out = rast(outer, pad=2).full(); m_in = rast(inner, pad=2).full()
    ring = np.clip(m_out - m_in, 0, 1)
    p.flat(outer, "#d8d0c4", clip=ring); p.ink(outer, 9, INK_W); p.ink(inner, 6, INK_W)
    p.multiply(outer, (.6, .62, .8), alpha=.6, clip=ring)          # the frame's outer face is in the cold night
    # glazing: the mullion right of the boy, the transom above his cap
    mx, ty = 600, 330
    for a, b in (((mx, y0), (mx, y1)), ((x0, ty), (x1, ty))):
        p.stroke([a, b], 20, 20, "#f0e2c8", clip=m_in, taper=(0, 0))
        p.stroke([a, b], 4, 4, "#6a4a30", alpha=.5, clip=m_in, taper=(0, 0))
    # the curtains, drawn back at both sides, lit through from the room
    for side in (0, 1):
        if side == 0: pts = [(x0, y0), (x0 + 120, y0), (x0 + 70, y0 + 400), (x0 + 110, y1), (x0, y1)]
        else: pts = [(x1 - 110, y0), (x1, y0), (x1, y1), (x1 - 80, y1), (x1 - 50, y0 + 420)]
        sh = spline(pts, t=.35)
        form(p, sh, "#f4dcae", light=(.2, -.3, .9), shade="#c08850", core=.05, ink=7, R=50)
        for k in range(1, 4):
            t = k / 4.0
            xa = pts[0][0] * (1 - t) + pts[1][0] * t; xb = pts[-1][0] * (1 - t) + pts[-2][0] * t
            p.stroke([(xa, y0), ((xa + xb) / 2 - 10, (y0 + y1) / 2), (xb, y1)], 4, 3, "#b07a48", alpha=.55, clip=rast(sh, pad=2).full(), taper=(0, 0))
    # the glass: a cold sheen of the night sky on the pane, two diagonal streaks away from the face
    p.flat(poly([(x0 + 420, y0), (x0 + 520, y0), (x0 + 380, y1), (x0 + 300, y1)]), "#cfe0ff", alpha=.08, clip=m_in)
    p.flat(poly([(x0 + 560, y0), (x0 + 600, y0), (x0 + 470, y1), (x0 + 440, y1)]), "#cfe0ff", alpha=.06, clip=m_in)
    # frost in the corners of the glass
    for (cx, cy) in ((x0, y1), (x1, y1), (x0, y0)):
        p.flat(ellipse(cx, cy, 150, 110), "#e8f0ff", alpha=.35, blur=40, clip=m_in)
    # the sill with a soft pad of snow and the icicles under the head of the frame
    sill = poly([(x0 - 70, y1 + fr), (x1 + 70, y1 + fr), (x1 + 90, y1 + fr + 44), (x0 - 90, y1 + fr + 44)])
    form(p, sill, "#d8d0c4", light=L, shade="#5a6284", core=.1, ink=8, R=20)
    snow = spline([(x0 - 90, y1 + fr + 8), (x0 + 60, y1 + fr - 26), (x0 + 300, y1 + fr - 34), (x0 + 560, y1 + fr - 24), (x1 + 90, y1 + fr + 6),
                   (x1 + 80, y1 + fr + 22), (x0 - 80, y1 + fr + 24)], t=.5)
    form(p, snow, "#eef2fc", light=(-.3, -.8, .5), shade="#8a96c0", core=.06, ink=6, R=30, rim="#ffd8a0", rim_dir=(0, -1), rim_px=6)
    head = spline([(x0 - 60, y0 - fr - 4), (x0 + 200, y0 - fr - 30), (x1 - 100, y0 - fr - 34), (x1 + 60, y0 - fr - 6), (x1 + 50, y0 - fr + 6), (x0 - 50, y0 - fr + 6)], t=.5)
    form(p, head, "#eef2fc", light=(.3, -.8, .5), shade="#8a96c0", core=.06, ink=6, R=24)
    r_ = np.random.default_rng(9)
    for k in range(13):
        ix = x0 - 20 + k * (x1 - x0 + 40) / 12 + r_.uniform(-12, 12); il = r_.uniform(30, 95)
        form(p, poly([(ix - 9, y0 - fr + 2), (ix + 9, y0 - fr + 2), (ix + 1, y0 - fr + il)]), "#dfeaff", light=(.4, -.3, .8), shade="#7a8ab8",
             core=.05, ink=3, R=6)
    return p

def fence():
    """the garden fence running back from the crow's post to the left (it recedes: its lines lead to the crow), snow on the rails"""
    p = Plane(); p.ink_k = .8
    L = (.3, -.5, .7)
    x_p = CROW[0] - 10 - POST_W / 2
    def top(x): return 1290 + (1470 - 1290) * (x / x_p)        # picket tops
    def bot(x): return 1560 + (2000 - 1560) * (x / x_p)
    for rail in (.25, .7):
        pts = [(-20, top(-20) + (bot(-20) - top(-20)) * rail), (x_p, top(x_p) + (bot(x_p) - top(x_p)) * rail)]
        th0, th1 = 16, 30
        p.stroke(pts, th0, th1, "#5a4a52", taper=(0, 0))
    x = x_p - 40; k = 0
    while x > -60:
        w = 22 + 48 * (x / x_p)
        t, b = top(x), bot(x)
        sh = poly([(x - w / 2, t + w * .4), (x, t), (x + w / 2, t + w * .4), (x + w / 2, b), (x - w / 2, b)])
        form(p, sh, "#6a5a5e", light=L, shade="#2a2438", core=.1, grad=.6, rim=RIM_GOLD, rim_dir=(-.4, -1), rim_px=3, ink=4 + 4 * x / x_p, R=w * .4)
        p.flat(ellipse(x, t + w * .2, w * .62, w * .32), "#eef2fc", alpha=.95)
        x -= w * 1.7; k += 1
    return p

# ---------------------------------------------------------------- the crow and its post
def post_planes():
    x, y, ppu = CROW
    p = Plane(); p.ink_k = 1.25
    A.post2d(p, x - 10, y + 20, H + 60, POST_W, COLD_L, RD_WIN, ink=12, cap=True, seed=3, rim=RIM_GOLD, persp=.12)
    # frost on the cap and down the post's lit edge, a snow pad on the cap round the feet
    cap = spline([(x - 10 - POST_W * .66, y + 6), (x - 80, y - 14), (x + 90, y - 18), (x - 10 + POST_W * .66 + 80, y - 10), (x - 10 + POST_W * .66 + 85, y + 4),
                  (x - 10 - POST_W * .64, y + 14)], t=.5)
    form(p, cap, "#eef2fc", light=(.3, -.8, .5), shade="#8a96c0", core=.06, ink=7, R=20, rim="#ffd8a0", rim_dir=(-1, -.3), rim_px=6)
    return p

def cap_snow():
    """the drift on the post cap, in FRONT of the crow's toes (they sink into it)"""
    x, y, ppu = CROW
    p = Plane(); p.ink_k = 1.2
    pad = spline([(x - 10 - POST_W * .7, y + 22), (x - 150, y - 20), (x - 70, y - 52), (x + 10, y - 44), (x + 90, y - 50), (x + 160, y - 14), (x - 10 + POST_W * .66 + 85, y + 8),
                  (x - 10 + POST_W * .66 + 90, y + 30), (x - 10 - POST_W * .7, y + 34)], t=.5)
    form(p, pad, "#eef2fc", light=(.3, -.8, .5), shade="#8a96c0", core=.06, ink=7, R=24, rim="#ffd8a0", rim_dir=(-1, -.3), rim_px=7)
    r_ = np.random.default_rng(4)
    for k in range(60):
        fx = x - 10 - POST_W / 2 + r_.uniform(0, 1) * POST_W; fy = y + 60 + r_.uniform(0, 1) ** 1.6 * 500
        p.flat(ellipse(fx, fy, r_.uniform(2, 5), r_.uniform(2, 4)), "#e8f0ff", alpha=r_.uniform(.4, .9))
    return p

def crow_planes():
    x, y, ppu = CROW
    p = Plane(); p.ink_k = 1.3
    cam = crow_cam(62, 6, x, y, ppu, anchor=(0, 0, 0))
    cr = Crow(pose="lockon", cond="frost_thin", head_yaw=4, head_pitch=6, head_roll=-14, crest=.95, brow="glare", snow_cap=SNOW_CAP, seed=21)
    cr.frost = .28                    # a few specks, and the rim stays GOLD (frost > .3 turns it silver: a white halo on the cover)
    cr.paint(p, cam, L=COLD_L, rd=RD_WIN, ink=13, rim=RIM_GOLD, rim_k=1.25, detail=1.0)
    cr.cam_ = cam
    # the eye: the window's light caught in it (a warm ring, a hard catchlight), so the glare reads at thumb size
    if cr.eye_xy is not None:
        ex, ey = cr.eye_xy; er = cr.eye_r
        q = Plane()
        q.flat(ellipse(ex, ey, er * 1.5, er * 1.5), (1.0, .78, .42), alpha=.5, blur=er * .5)
        q.stroke([(ex - er * 1.08 * math.cos(t), ey - er * 1.08 * math.sin(t)) for t in np.linspace(-.6, 1.9, 9)], er * .26, er * .14, RIM_GOLD,
                 alpha=.95, taper=(.3, .3))
        q.flat(ellipse(ex - er * .3, ey - er * .12, er * .26, er * .2), "#ffffff", alpha=1.0)
        lid = spline([(ex - er * 1.8, ey - er * .02), (ex - er * 1.2, ey - er * 1.5), (ex + er * .6, ey - er * 1.9), (ex + er * 2.2, ey - er * 1.5),
                      (ex + er * 1.2, ey - er * .8), (ex, ey - er * .42)], t=.4)
        q.flat(lid, "#121219", blur=er * .12)
        q.stroke([(ex - er * 1.7, ey - er * .02), (ex + er * 1.45, ey - er * .78)], er * .32, er * .2, "#08080c", taper=(.1, .4))
        q.stroke([(ex - er * 1.5, ey - er * .3), (ex + er * 1.1, ey - er * 1.0)], er * .1, er * .06, RIM_GOLD, alpha=.6, taper=(.3, .3))
        q.flat(ellipse(ex + er * .3, ey + er * .32, er * .1, er * .08), "#ffe6b0", alpha=.8)
        p = G.over(p, q)
    # snow settled along the top of the back and wing (found from the crow's own outline), the crown left black
    q = Plane(); al = p.a > .5
    pts = []
    for xx in range(int(x - 40), min(W - 1, int(x + 330)), 6):
        ys = np.nonzero(al[int(y - 620):int(y - 60), xx])[0]
        if len(ys): pts.append((xx, y - 620 + ys[0]))
    pts = [pt for pt in pts if pt[1] > cr.eye_xy[1] + 140]          # only the back, not the head and crest
    if len(pts) > 3:
        r_ = np.random.default_rng(8)
        top = [(px_, py_ - 10 - 6 * math.sin(i * .9)) for i, (px_, py_) in enumerate(pts)]
        bot = [(px_, py_ + 14 + r_.uniform(0, 8)) for (px_, py_) in pts[::-1]]
        form(q, spline(top + bot, t=.4), "#eef2fc", light=(.3, -.8, .5), shade="#8a96c0", core=.06, ink=5, R=10, rim="#ffd8a0", rim_dir=(-1, -.4), rim_px=4)
        p = G.over(p, q)
    return p, cr

# ---------------------------------------------------------------- the picture
def light():
    x0, y0, x1, y1 = WIN
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    return dict(core=[(BOY[0] + 280, 470, 420, (1, .82, .5), .35)],
                glow=[(cx, cy, 1100, (1, .66, .32), .34, 1.6), (cx + 60, y1 + 260, 760, (1, .62, .3), .22, 1.8),
                      (1000, 140, 900, (.55, .66, 1.0), .14, 2.0)],
                pools=[(cx + 40, 1330, 520, 150, (1, .7, .38), .32)],
                haze=[(1150, 1500, (.6, .7, 1.0), .08)],
                motes=dict(box=(0, 0, 600, 1300), n=90, seed=17, col="#f4f8ff", k=.75),
                bloom=(.8, .36, (1, .82, .56)), vig=.32, sat=1.04, vig_col=(.04, .05, .14))

def snowfall(img):
    """big soft flakes near the lens (a few, blurred) over everything but the title"""
    p = Plane(); r_ = np.random.default_rng(23)
    for k in range(26):
        x, y = r_.uniform(0, W), r_.uniform(0, 1500); rr = r_.uniform(6, 16)
        if abs(x - CROW[0]) < 200 and 700 < y < 1100: continue        # never on the crow's face
        p.flat(ellipse(x, y, rr, rr), "#f4f8ff", alpha=r_.uniform(.35, .7), blur=rr * .6)
    return D.compose([(p, {})], base=img)

def picture():
    base = np.zeros((H, W, 3), np.float32)
    bgp = [wall_and_snow(), window_room(), boy_planes(), window_front()]
    bg = D.compose([(q, {}) for q in bgp], base=base)
    bg = cv2.GaussianBlur(bg, (0, 0), 1.4)                  # a touch soft behind the crow
    post = post_planes()
    cp, cr = crow_planes()
    fp = fence()
    bg = D.compose([(fp, {})], base=bg)
    img = D.compose([(post, {}), (cp, {}), (cap_snow(), {})], base=bg)
    L = light()
    prm = G.grade_params(G.light_pass(img, L), 30.0)
    fin = G.finish(img, L, prm, None, .92)
    # the crow keeps its own blue-black (no warm wash on the plumage), the boy's cap keeps its red
    a = np.clip(cp.a, 0, 1)
    true = D.soften(G.grade_fixed(np.clip(img, 0, 1), prm), .3, 1.0)
    am = cv2.GaussianBlur(a, (0, 0), 1.5)[..., None] * .7
    fin = fin * (1 - am) + true * am
    fin = G.restore(fin, a, 1.3)
    return snowfall(fin), cr

def title(img):
    surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    tf = doodle.face("ariblk.ttf")
    lines = [[("LET IT", 150, "#ffffff")], [("GO", 250, "#ffd21a")]]
    xc = 640; y = 1430
    boxes = []
    for line in lines:
        size = line[0][1]
        widths = [skia.Font(tf, s).measureText(t) for t, s, _ in line]
        x = xc - sum(widths) / 2; y += size * .78
        for (txt, s, col), w in zip(line, widths):
            f = skia.Font(tf, s); blob = skia.TextBlob.MakeFromString(txt, f)
            c.drawTextBlob(blob, x + 9, y + 13, skia.Paint(AntiAlias=True, Color=skia.Color(6, 8, 24, 180),
                           MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16)))
            c.drawTextBlob(blob, x, y, skia.Paint(AntiAlias=True, Color=skia.Color(16, 14, 30), Style=skia.Paint.kStroke_Style,
                           StrokeWidth=s * .13, StrokeJoin=skia.Paint.kRound_Join))
            c.drawTextBlob(blob, x, y, skia.Paint(AntiAlias=True, Color=skia.Color(*[int(col[i:i + 2], 16) for i in (1, 3, 5)])))
            boxes.append((txt, int(x), int(y - size * .72), int(x + w), int(y)))
            x += w
        y += size * .16
    print("title boxes", boxes)
    t = surf.makeImageSnapshot().toarray().astype(np.float32) / 255.0     # BGRA premultiplied
    return img * (1 - t[..., 3:4]) + t[..., [2, 1, 0]]

if __name__ == "__main__":
    pic, cr = picture()
    print("crow eye", cr.eye_xy, "r", cr.eye_r, "beak", cr.beak_tip)
    img = title(np.clip(pic, 0, 1))
    out = (np.clip(img, 0, 1) * 255 + .5).astype(np.uint8)[..., ::-1]
    cv2.imwrite(OUT, out)
    os.makedirs(os.path.dirname(SMALL), exist_ok=True)
    cv2.imwrite(SMALL, cv2.resize(out, (270, 480), interpolation=cv2.INTER_AREA))
    print("ok", os.path.abspath(OUT))
