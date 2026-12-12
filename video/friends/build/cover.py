"""friends Shorts cover, 1080x1920: FIND THE ONE.

One moment: the catch. Low over the pond, looking along the bank at golden hour. THEO is huge in front on the bank top, chest-up,
three-quarter toward Max, leaning back against the load with gritted teeth and set brows, both glove hands clamped on the rope, which runs
over his far shoulder (the belay of shots 47 and 50). The rope runs TAUT and straight down-left from his shoulder through both hands to
MAX, smaller, farther along the bank, hanging from it over the water with his legs dangling (the shot-1 drawing: knees bent, trainers
toes-down, a hand's gap and a reflection), looking up at Theo with hope. Far off on the field, the six walk away into the sun, faint.
Place: RopeWorld at golden hour through my own lens (cam_at: low over the water, the bank on the right). The willow is left out of this
lens: its dark crown sat behind Theo's beanie. The low sun is set in the sky between the two (upper left), so both get a warm rim from
behind, and the glow sits between them. The near bank face in the bank's cool shade cuts Theo at the waist; with the shaded water it is the
dark, cool field the title sits on.
One light pass and ONE grade over the whole picture (measured, clamped), the painted colours of the figures mixed back (keep_mix), a mild
toe for deep neutral blacks (dog_farmer cover lesson). The frame's true blacks: back-lit reeds at the lens in the bottom-right corner and the
wet mud at the waterline (old_mountain lesson: the picture must pass the dark gates without the title's outline).
Title low, no strip: FIND THE (white) / ONE (yellow), heavy dark outline, ink above y 1600, set right of Max's dangling feet; the bottom-left
corner is left as open water.
Cast: friends_cast.py, READ-ONLY. shots_A is imported read-only for dangle_legs, reflect_R, bank_shade and toe_curve.
python3 build/cover.py  ->  cover.png  +  build/work/cover_small.png (the 270x480 check)"""
import os, sys, math, hashlib
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import friends_cast as FC
from friends_cast import D, Plane, ellipse, spline, poly, mix, INK_W, W, H, HSPEC, PAL
import shots_A as A
import shotutil as U
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "agents", "artist", "kit"))
import doodle

OUT = os.path.join(HERE, "..", "cover.png")
SMALL = os.path.join(HERE, "work", "cover_small.png")
CACHE = os.path.join(HERE, "cache_cover")             # gitignored (video/*/build/cache*/)
RW = FC.RopeWorld()
ze = lambda x: float(FC._zedge(x))

EYE, TARGET, FOCAL = (0.0, 1.6, ze(0.0) - 1.0), (4.0, .7, ze(4.0) + 1.2), 900.0   # low over the water, the bank receding on the right
SUN = (400, 640)                                      # the sun on screen: upper left, between the two figures, above the far shore
THEO_F = (700, 385, 170)                              # Theo's head x, y, r
THEO_LEAN = -150                                      # px the body's foot runs toward the load: he leans back against it
MAX_F = (245, 1037, 70)                               # Max's head, hanging on the far bank face over the water
SHOULDER = (915, 615)                                 # where the rope goes over Theo's far shoulder (its anchor is (910, 642))
M_HANDS = ((350, 925, 22), (287, 960, 21))            # Max's two grips under the bank lip, up and out to the rope side (the arms must
                                                      # show beside the head: straight over it they hid behind it, as in shot 1)
def _on_rope(x): return M_HANDS[0][1] + (SHOULDER[1] - M_HANDS[0][1]) * (x - M_HANDS[0][0]) / (SHOULDER[0] - M_HANDS[0][0])
T_HANDS = ((448, _on_rope(448), 54), (612, _on_rope(612), 52))   # Theo's two grips ON the straight line (near hand forward, far at the chest)
WALKERS = ((240, 846, 13, "gym"), (201, 831, 11.5, "selfie"), (166, 819, 10, "suit"), (135, 810, 9, "boba"), (109, 804, 8, "gamer"),
           (87, 800, 7, "beats"))                     # the six walking away along the far bank top, a receding file (x, feet y, r, who)
LF = (-.3, -.45, .84)                                 # the figures' soft warm front fill (the sun behind gives the rim), as in the shots


def rd_to(a, b):
    v = np.array([b[0] - a[0], b[1] - a[1]], float); v /= (np.linalg.norm(v) + 1e-6); return (float(v[0]), float(v[1]))

# ---------------------------------------------------------------- the place
def cam():
    return RW.cam_at(EYE, TARGET, f=FOCAL)

def sun_dir(c, sx, sy):
    d = c.fwd + c.r * ((sx - c.cx) / c.f) + c.u * ((c.cy - sy) / c.f); return tuple(d / np.linalg.norm(d))

def pond_render():
    """the pond and the bank at golden hour through my lens, kept on disk"""
    os.makedirs(CACHE, exist_ok=True)
    c = cam()
    key = "pond_" + hashlib.sha1(repr((FC._filehash(FC.__file__), SUN, EYE, TARGET, FOCAL, "nowillow")).encode()).hexdigest()[:12]
    path = os.path.join(CACHE, key + ".npz")
    if os.path.exists(path):
        z = np.load(path, allow_pickle=True)
        return dict(img=z["img"], occl=z["occl"], mat=z["mat"], sun_xy=tuple(z["sun"]))
    r = RW.render(c, "golden", sun=sun_dir(c, *SUN), willow=False)
    np.savez(path, img=r["img"].astype(np.float32), occl=r["occl"].astype(np.float32), mat=r["mat"], sun=np.array(r["sun_xy"]))
    return dict(img=r["img"], occl=r["occl"], mat=r["mat"], sun_xy=tuple(r["sun_xy"]))

def sky_breakup(img, occl):
    """a big smooth sky fails the flat gate after the grade (A's lesson): a soft value-noise light breakup and a diagonal ramp, sky only"""
    r_ = np.random.default_rng(59)
    n = np.zeros((H, W), np.float32)
    for s, k in ((24, .5), (60, .35), (140, .25)):
        sm = r_.uniform(-1, 1, (H // s + 2, W // s + 2)).astype(np.float32)
        n += cv2.resize(sm, (W + 2 * s, H + 2 * s), interpolation=cv2.INTER_CUBIC)[s:s + H, s:s + W] * k
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    ramp = (xx - yy * .6) / 1600.0
    sky = (1 - np.clip(occl, 0, 1))[..., None]
    return img * (1 + sky * (n[..., None] * .025 + ramp[..., None] * .06))

def lip_y(mat):
    """per column, the top of the bank face (the lip) on screen; H where there is none"""
    face = (mat == 3)
    has = face.any(axis=0)
    top = np.where(has, face.argmax(axis=0), H).astype(np.float32)
    return top

def lip_grass(lip):
    """the grass overhang along the near lip, drawn OVER Theo (he stands back from the edge: the lip crosses his waist)"""
    p = Plane(); r_ = np.random.default_rng(71)
    for _ in range(260):
        x = r_.uniform(380, W + 30); yl = float(lip[int(min(W - 1, max(0, x)))])
        if yl >= H - 5: continue
        L_ = r_.uniform(28, 70) * (.7 + .6 * (x - 380) / 700); an = -math.pi / 2 + r_.uniform(-.55, .55)
        yb = yl + r_.uniform(4, 22)
        col = mix("#4e6034", "#2e3a24", r_.uniform(0, .7))
        p.stroke([(x, yb), (x + L_ * .3 * math.cos(an), yb - L_ * .5), (x + L_ * .55 * math.cos(an), yb - L_)], r_.uniform(5, 10), 1.2, col,
                 taper=(0, .8))
        if r_.uniform() < .45:
            p.stroke([(x + L_ * .3 * math.cos(an) + 2, yb - L_ * .5), (x + L_ * .55 * math.cos(an) + 2, yb - L_)], 3, 1, "#ffcf8a", alpha=.7,
                     taper=(.1, .8))
    return p


# ---------------------------------------------------------------- the six walking away (faint, far)
def walkers_layer(sun):
    p = Plane()
    for k, (x, gy, r, who) in enumerate(WALKERS):
        y = gy - 6.6 * r
        FC.friend(who, p, x, y, r, yaw=-75, pitch=0, spec=HSPEC(eyes="open", mouth="smile"), L=LF, rd=rd_to((x, y), sun), pose="stand",
                  legs="walk", step=(-1) ** k * .9, ground=gy, ink=max(2.0, r * .22))
    return p


# ---------------------------------------------------------------- Max, hanging over the water
def max_layers(sun):
    hx, hy, r = MAX_F
    rd = rd_to((hx, hy), sun)
    p = Plane(); q = Plane(); sh = Plane()
    feet = A.dangle_legs(q, hx, hy, r, 26, rd, hy + 5.7 * r, swing=.2, shoes=sh)
    arms = [dict(sh="near", hand=M_HANDS[0][:2], hr=M_HANDS[0][2], bend=-.15), dict(sh="far", hand=M_HANDS[1][:2], hr=M_HANDS[1][2], bend=-.1, front=False)]
    FC.max_hero(p, hx, hy, r, yaw=26, pitch=-16, spec=HSPEC(mouth="smile", eyes="open", brows="up", look=(.55, -.75), eye_k=1.12), L=LF, rd=rd,
                look="warm", arms=arms, bottom=4.0, ink=7)
    for pl_ in (q, p):
        A.bank_shade(pl_, hy + r * 1.2, hy + r * 5.5, .5)            # he hangs on the bank face, in its cool shade below the chest
    sh.rgb *= np.array((.88, .9, .94), np.float32)
    D.silhouette_rim(p, rd, "#ffd49a", width=6, k=1.0)
    return A.reflect_R(feet, water_gap=40), q, sh, p, feet


# ---------------------------------------------------------------- the rope
def rope_back(sun):
    """the rope's run behind Theo: from his far shoulder down his back (only a stub shows past the shoulder)"""
    p = Plane()
    FC.rope(p, [(SHOULDER[0] - 20, SHOULDER[1] + 10), SHOULDER, (SHOULDER[0] + 30, SHOULDER[1] + 13), (SHOULDER[0] + 50, SHOULDER[1] + 75)], 42, LF, rd_to(SHOULDER, sun),
            state=FC.rope_state(0), seed=52)
    return p

def rope_front(sun):
    """the taut run: over Theo's far shoulder -> his two grips -> Max's two grips (straight: it is taut)"""
    p = Plane()
    pts = [SHOULDER, T_HANDS[1][:2], T_HANDS[0][:2], M_HANDS[0][:2], M_HANDS[1][:2]]
    FC.rope(p, pts, 44, LF, rd_to((560, 760), sun), state=FC.rope_state(0), w1=28, seed=47,
            held=[h[:2] for h in T_HANDS] + [h[:2] for h in M_HANDS])
    return p

def rope_tail(sun):
    """the rope's own end below Max's far grip, hanging BEHIND him (drawn before him: over his curls it read as a green stripe)"""
    p = Plane()
    x0, y0 = M_HANDS[1][:2]
    FC.rope(p, [(x0, y0), (x0 - 18, y0 + 30), (x0 - 24, y0 + 70)], 27, LF, rd_to((x0, y0), sun), state=FC.rope_state(0), seed=48, end="fray")
    return p

def grips(sun, hands, ink):
    p = Plane()
    for x, y, hr in hands:
        D.ball_hand(p, x, y, hr, light=LF, rim=FC.RIM, rim_dir=rd_to((x, y), sun), ink=ink, knuckles=3, k_ang=-30)
    return p


# ---------------------------------------------------------------- Theo, straining
def theo_layer(sun, cut):
    hx, hy, r = THEO_F
    rd = rd_to((hx, hy), sun)
    p = Plane()
    spec = HSPEC(eyes="open", lid=.38, tilt=1, brows="angry", brow_w=1.35, mouth="grit", look=(-.45, .3))
    arms = [dict(sh="near", hand=T_HANDS[0][:2], hr=T_HANDS[0][2], bend=-.3, front=True),
            dict(sh="far", hand=T_HANDS[1][:2], hr=T_HANDS[1][2], bend=-.3, front=True)]
    A.THEO(p, hx, hy, r, yaw=-24, pitch=2, spec=spec, L=LF, rd=rd, lean=THEO_LEAN, bottom=U.chest_up(hy, r), arms=arms)
    # one sweat drop at the temple on the near side (the cast's sweat mark sits up on the beanie cuff)
    x, y, dr = hx - r * .86, hy - r * .02, r * .075
    drop = spline([(x, y - dr * 2.3), (x + dr, y), (x, y + dr), (x - dr, y)], t=.8)
    p.flat(drop, "#bfe2f0"); p.flat(ellipse(x - dr * .3, y - dr * .1, dr * .25, dr * .4), "#ffffff", alpha=.9); p.ink(drop, 3.5, "#2a4a5a")
    # strain ticks beside the head (effort lines), on the side away from the load
    for k, (a0, ln) in enumerate(((-28, .32), (-8, .4), (12, .3))):
        a = math.radians(a0); c0 = (hx + math.cos(a) * r * 1.2, hy + math.sin(a) * r * 1.2)
        c1 = (c0[0] + math.cos(a) * r * ln, c0[1] + math.sin(a) * r * ln)
        p.stroke([c0, c1], 9, 3, INK_W, taper=(0, .6))
    D.silhouette_rim(p, rd, "#ffd49a", width=14, k=1.0)
    D.silhouette_rim(p, (1, .1), "#9fb2e0", width=8, k=.45)        # a cool sky rim on the shade side
    k = np.clip(1 - cut, 0, 1); p.rgb *= k[..., None]; p.a *= k
    return p


# ---------------------------------------------------------------- the lens foreground (the frame's true blacks)
def lens_reeds():
    """back-lit reeds right at the lens in the bottom-right corner: near-black, each blade its own dark, a thin gold rim on the sun side"""
    p = Plane(); r_ = np.random.default_rng(31)
    for k in range(40):
        u = r_.random() ** 1.3; x0 = W + 30 - u * 330
        tp = r_.uniform(1560, 1760) + u * 120; lean = -r_.uniform(-30, 110)
        pts = [(x0, H + 40), (x0 + lean * .4, (tp + H) / 2), (x0 + lean, tp)]
        w = r_.uniform(24, 46) * (1.15 - .5 * u)
        g = r_.uniform(.018, .075); p.stroke(pts, w, w * .3, (g, g * .95, g * .9), taper=(0, .5))
        p.stroke([(x - w * .22, y) for x, y in pts], w * .16, 0, "#b08a50", alpha=.4, taper=(.3, .9))
    for k in range(14):
        bx = W - 90 + r_.uniform(-170, 170); tp = H - r_.uniform(170, 330) + abs(bx - (W - 90)) * .4; ln = r_.uniform(-80, 60)
        g = r_.uniform(.015, .07)
        p.stroke([(bx, H + 40), (bx + ln * .3, (tp + H) / 2), (bx + ln, tp)], r_.uniform(60, 100), 6, (g, g * .95, g * .9), taper=(0, .6))
    return p


# ---------------------------------------------------------------- the picture
def dark_paint(img, keys):
    """the near water and the bank's foot came out as two big flat near-black fields (3 % each). A fixed low-frequency paint (blobs of
    50-140 px, a few levels, screen-like lift weighted to the darks), never on the figures and the rope (friends B lesson)"""
    r_ = np.random.default_rng(83)
    n = np.zeros((H, W), np.float32)
    for s, k in ((50, .45), (90, .35), (140, .3)):
        sm = r_.uniform(0, 1, (H // s + 2, W // s + 2)).astype(np.float32)
        n += cv2.resize(sm, (W + 2 * s, H + 2 * s), interpolation=cv2.INTER_CUBIC)[s:s + H, s:s + W] * k
    n = np.clip(n / 1.1, 0, 1)
    l = D.lum(img)
    w = np.clip(1 - l / .22, 0, 1) * (1 - np.clip(cv2.dilate(keys, np.ones((9, 9), np.uint8)), 0, 1))
    lift = (n * .065 * w)[..., None] * np.array((.9, 1.0, 1.05), np.float32)
    return np.clip(img + lift, 0, 1)

def light(sun):
    sx, sy = sun
    return dict(core=[(sx, sy, 80, (1, .9, .66), .55)],
                glow=[(sx, sy, 700, (1, .62, .32), .42, 1.5), (sx + 120, sy + 220, 520, (1, .58, .34), .16, 2.0)],
                haze=[(640, 900, (.98, .8, .6), .12)],
                motes=dict(box=(sx - 300, sy - 200, sx + 420, sy + 360), n=34, seed=17, col="#ffe8c0", k=.45),
                bloom=(.88, .2, (1, .82, .56)), vig=.16, vig_col=(.03, .03, .07), sat=1.02)


def picture():
    r = pond_render()
    sun = SUN
    img = np.clip(r["img"], 0, 1).astype(np.float32)
    img = cv2.GaussianBlur(img, (0, 0), 1.4)                              # the place a little soft behind close figures
    img = sky_breakup(img, r["occl"])
    mat = r["mat"]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    land = np.clip(r["occl"], 0, 1)[..., None]
    d = np.hypot(xx - sun[0], yy - sun[1])
    img = img * (1 - (1 - land) * (.3 * np.exp(-(d / 420) ** 2))[..., None])   # no clipped white disc: a small hot core, a wide glow
    # golden hour: the low sky warms to peach toward the far shore and round the sun (a tint toward the sky's own value, no added light:
    # the glow's orange over the plain blue read green-grey)
    sky = 1 - land
    warm = np.clip((yy - 200) / 600, 0, 1) ** 1.2 * .5 + .5 * np.exp(-(d / 560) ** 2)
    lum = img.mean(axis=2, keepdims=True)
    img = img * (1 - sky * warm[..., None] * .65) + sky * warm[..., None] * .65 * (lum * np.array((1.3, 1.0, .74), np.float32))
    # the bank face and the water near the lens: the bank's cool shade, deeper toward the lens; the wet mud at the waterline near-black
    face = (mat == 3).astype(np.float32); water = (mat == 1).astype(np.float32)
    near = np.clip((yy - 1050) / 700, 0, 1)
    cool = np.array((.36, .44, .6), np.float32)
    img = img * (1 - (face * .18 * near)[..., None] * (1 - cool)) * (1 + (face * .25 * near)[..., None])
    # the mud strata and root streaks kept readable in the shade (they went to one smooth dark: the flat gate's biggest field)
    det = img - cv2.GaussianBlur(img, (0, 0), 18)
    img = np.clip(img + det * (.7 * face * (.4 + near))[..., None], 0, None)
    img = img * (1 - (water * .55 * np.clip((yy - 1250) / 600, 0, 1) ** 1.2)[..., None] * (1 - np.array((.3, .4, .5), np.float32)))
    wl = np.zeros((H, W), np.float32)                                    # the waterline: a band of wet mud a little above it
    top_w = np.where((mat == 1).any(axis=0), (mat == 1).argmax(axis=0), H)
    for x in range(W):
        y0 = int(top_w[x])
        if y0 < H: wl[max(0, y0 - int(18 + (y0 - 800) * .09)):y0, x] = 1
    wl = cv2.GaussianBlur(wl, (0, 0), 3) * face
    img = img * (1 - .75 * wl[..., None])
    bg = img
    lip = lip_y(mat)
    cut = cv2.GaussianBlur(((mat == 3) | (mat == 1)).astype(np.float32), (0, 0), 1.2)
    wk = walkers_layer(sun)
    refl, mlegs, mshoes, mx, feet = max_layers(sun)
    rb = rope_back(sun); rt = rope_tail(sun)
    th = theo_layer(sun, cut)
    lg = lip_grass(lip)
    rf = rope_front(sun)
    tg = grips(sun, T_HANDS, 8); mg = grips(sun, M_HANDS, 4)
    fg = lens_reeds()
    planes = [(wk, dict(haze=.5, haze_col=(1, .86, .66), blur=1.2)), (rt, {}), (refl, {}), (mlegs, {}), (mshoes, {}), (mx, {}), (rb, {}), (th, {}),
              (lg, {}), (rf, {}), (tg, {}), (mg, {})]
    pic = D.compose(planes, base=bg)
    occl = cv2.GaussianBlur(np.clip(np.maximum.reduce([p.a for p, _ in planes]), 0, 1), (0, 0), 6)
    L = light(sun)
    prm = FC.grade_clamp(FC.grade_params(FC.light_pass(pic, L, occl), 40.0))
    print("grade (black, gamma)", prm)
    fin = FC.finish(pic, L, prm, occl, .92)
    vis = lambda a, *over: a * np.prod([1 - o for o in over], axis=0) if over else a
    fin = FC.keep_mix(fin, pic, vis(th.a, lg.a, rf.a, tg.a), keep=.55, prm=prm)
    fin = FC.keep_mix(fin, pic, vis(np.maximum.reduce([mx.a, mlegs.a, mshoes.a]), rf.a, mg.a), keep=.45, prm=prm)
    fin = FC.keep_mix(fin, pic, np.maximum(rf.a, np.maximum(tg.a, mg.a)), keep=.5, prm=prm)
    fin = A.toe_curve(fin, (.2, 1.5, .02))
    fin = dark_paint(fin, np.maximum.reduce([th.a, mx.a, mlegs.a, mshoes.a, rf.a, tg.a, mg.a, wk.a]))
    # the lens reeds in FRONT of the light pass and the grade (true near-black, the frame's blacks)
    fa = fg.a[..., None]
    fin = fin * (1 - fa) + np.clip(fg.rgb / np.clip(fg.a, 1e-3, None)[..., None], 0, 1) * fa
    fin = U.neutral_darks(fin, .2, .85)
    xs = np.nonzero((th.a > .5).any(axis=0))[0]
    return fin, dict(feet=feet, theo_x=(int(xs.min()), int(xs.max())))


def title(img):
    surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    tf = doodle.face("ariblk.ttf")
    lines = [[("FIND THE", 100, "#ffffff")], [("ONE", 222, "#ffd21a")]]
    xc = 668; y = 1300
    boxes = []
    for line in lines:
        size = line[0][1]
        widths = [skia.Font(tf, s).measureText(t) for t, s, _ in line]
        x = xc - sum(widths) / 2; y += size * .78
        for (txt, s, col), w in zip(line, widths):
            f = skia.Font(tf, s); blob = skia.TextBlob.MakeFromString(txt, f)
            c.drawTextBlob(blob, x + 8, y + 11, skia.Paint(AntiAlias=True, Color=skia.Color(6, 6, 12, 170),
                           MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 12)))
            c.drawTextBlob(blob, x, y, skia.Paint(AntiAlias=True, Color=skia.Color(10, 8, 12), Style=skia.Paint.kStroke_Style,
                           StrokeWidth=s * .15, StrokeJoin=skia.Paint.kRound_Join))
            c.drawTextBlob(blob, x, y, skia.Paint(AntiAlias=True, Color=skia.Color(*[int(col[i:i + 2], 16) for i in (1, 3, 5)])))
            boxes.append((txt, int(x), int(y - size * .72), int(x + w), int(y)))
            x += w
        y += size * .1
    t = surf.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType).astype(np.float32) / 255.0     # BGRA premultiplied
    ys, xs = np.nonzero(t[..., 3] > .1)
    print("title boxes", boxes, "ink y %d..%d x %d..%d" % (ys.min(), ys.max(), xs.min(), xs.max()))
    return img * (1 - t[..., 3:4]) + t[..., [2, 1, 0]], (ys.min(), ys.max(), xs.min(), xs.max())


# ---------------------------------------------------------------- the checks (the lead gate's own measures, as in the old_mountain cover)
def flat_gate(rgb8):
    lab = cv2.cvtColor(cv2.GaussianBlur(rgb8, (0, 0), 1), cv2.COLOR_RGB2LAB).astype(np.int32)
    q = (lab[..., 0] // 6) * 10000 + (lab[..., 1] // 5) * 100 + (lab[..., 2] // 5)
    best = 0
    vals, cnt = np.unique(q, return_counts=True)
    for v in vals[np.argsort(-cnt)]:
        m = (q == v).astype(np.uint8)
        if m.sum() < best: break
        n, _, st, _ = cv2.connectedComponentsWithStats(m, connectivity=4)
        if n > 1: best = max(best, int(st[1:, cv2.CC_STAT_AREA].max()))
    return best / q.size * 100

def darks(rgb8):
    y = rgb8.reshape(-1, 3) @ np.array([.299, .587, .114])
    return float(np.percentile(y, .5)), [float(np.percentile(rgb8[..., k], 2)) for k in range(3)]

def field(rgb8, box):
    x0, y0, x1, y1 = box
    y = rgb8[y0:y1, x0:x1].reshape(-1, 3).astype(np.float32)
    return float((y @ np.array([.299, .587, .114])).mean()), [round(float(v)) for v in y.mean(0)]


if __name__ == "__main__":
    pic, info = picture()
    p8 = (np.clip(pic, 0, 1) * 255 + .5).astype(np.uint8)
    img, ink = title(np.clip(pic, 0, 1))
    o8 = (np.clip(img, 0, 1) * 255 + .5).astype(np.uint8)
    cv2.imwrite(OUT, o8[..., ::-1])
    os.makedirs(os.path.dirname(SMALL), exist_ok=True)
    cv2.imwrite(SMALL, cv2.resize(o8[..., ::-1], (270, 480), interpolation=cv2.INTER_AREA))
    l05, c2 = darks(o8); g = flat_gate(o8); g2 = U.flat_gate(o8) * 100
    l05p, c2p = darks(p8)
    print("luma p0.5 %.1f (<= 13 %s) | darkest 2%% per channel %s (< 20 %s, spread %d) | flat gate %.2f%% (< 4 %s), contract gate %.2f%%" % (
        l05, "PASS" if l05 <= 13 else "FAIL", [round(v, 1) for v in c2], "PASS" if max(c2) < 20 else "FAIL", max(c2) - min(c2), g,
        "PASS" if g < 4 else "FAIL", g2))
    print("picture alone (no title): luma p0.5 %.1f, darkest 2%% %s, flat gate %.2f%%, contract gate %.2f%%" % (
        l05p, [round(v, 1) for v in c2p], flat_gate(p8), U.flat_gate(p8) * 100))
    print("title field (no title, y %d..%d): mean luma %.0f, rgb %s" % ((ink[0], ink[1]) + field(p8, (int(ink[2]), int(ink[0]), int(ink[3]), int(ink[1])))))
    print("title ink bottom y %d (< 1600 %s), left x %d" % (ink[1], "PASS" if ink[1] < 1600 else "FAIL", ink[2]))
    print("Max's feet", [tuple(round(v) for v in f) for f in info["feet"]], "| Theo spans x %d..%d = %.0f %% of the width" % (
        info["theo_x"] + ((info["theo_x"][1] - info["theo_x"][0]) / W * 100,)))
    print("ok", os.path.abspath(OUT))
