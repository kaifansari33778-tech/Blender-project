"""fish_market Shorts cover, 1080x1920: PICK YOUR ROOM.

The hero chest-up in the middle, big, three-quarter to the camera (turned a little toward the warm side), the kraft MY 5-YEAR PLAN
notebook held up at his chest, ball hands on its lower corners. Behind him the frame is split by a white zig-zag with a dark edge:
LEFT the fish-market stall gone blue-grey (cold tiles, the striped awning, the fishmonger holding up a fish, ice and fish on the
counter, green-grey smell lines and two flies), RIGHT the warm brick workshop (A's ray-cast room under the amber lamp, the tinkerer
beckoning with the little robot, the maker at the bench). He gets a warm key and rim from the workshop side and a cold rim from the
market side. One light pass and ONE fixed grade over the whole picture, painted colours mixed back inside the figures.
Title low, plain heavy capitals, no strip: PICK YOUR (white) / ROOM (yellow), black outline, ink above y 1600, the bottom-left
corner (view count) left as background.
python3 build/cover.py  ->  cover.png  +  work/cover_small.png (270x480 check)"""
import os, sys, math
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import fish_cast as G
from fish_cast import D, Plane, form, ellipse, spline, poly, rast, mix, INK_W, W, H, HSPEC, PAL
import shots_A as A
import cast_C as CC
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "agents", "artist", "kit"))
import doodle

OUT = os.path.join(HERE, "..", "cover.png")
SMALL = os.path.join(HERE, "..", "work", "cover_small.png")

HERO = (540, 612, 252)                # head x, y, r
NB = dict(x=545, y=1040, w=440, ang=-3.0)
LAMP = (905, 250)                     # the workshop pendant (screen), the warm source
SKY = (120, 60)                       # the market's cold skylight, top left
L_HERO = (.42, -.42, .8)              # warm key from the workshop side, in front of him
RD_WARM = (1.0, -.55)
L_MKT = (-.35, -.55, .76)             # the market's flat cold light from the upper left
L_WS = (.3, -.5, .8)                  # the workshop people: the lamp above, a warm fill
# the split: a zig-zag from the top (x 640) to the bottom (x 450), white with a dark edge; it shows above his head and at the bottom
SPLIT = [(668, -20), (612, 150), (662, 170), (600, 340), (640, 360), (560, 760), (600, 780), (520, 1200), (560, 1220), (470, 1940)]
MKT_COLD = dict(tile="#7f97a3", grout="#b9c6cc", wall="#62737f", aw=("#46606e", "#cdd5d9"), steel="#a9b6bd", ice="#b9c9d1",
                ice_lit="#e4ecf0", ice_sh="#6d8796", stink="#a9bd8c", stink_ink="#3e4a36")

def split_mask():
    left = poly(SPLIT + [(-40, 1940), (-40, -20)])
    return rast(left, pad=2).full()

# ---------------------------------------------------------------- the market (left), blue-grey
def market_back():
    p = Plane(); c = MKT_COLD
    p.grad(poly([(0, 0), (W, 0), (W, H), (0, H)]), [(0, "#8a9aa6"), (.5, c["wall"]), (1, "#4c5a66")], (0, 0), (0, H))
    A.tiles(p, (-10, 150, 700, 1220), 62, c["tile"], grout=c["grout"], seed=5, gloss=.22, light_top=.08)
    # far aisle through a gap in the tiles: shuttered stalls and a few soft shoppers in the grey
    q = Plane(); r_ = np.random.default_rng(12)
    q.flat(poly([(250, 330), (700, 330), (700, 980), (250, 980)]), "#9aa8b0")
    for k in range(6):
        x = 280 + k * 80 + r_.uniform(-8, 8)
        q.flat(poly([(x - 36, 420), (x + 36, 420), (x + 36, 600), (x - 36, 600)]), mix("#6a7c88", "#9aa8b0", r_.uniform(0, .5)))
        for j in range(5): q.flat(poly([(x - 36, 430 + j * 32), (x + 36, 430 + j * 32), (x + 36, 436 + j * 32), (x - 36, 436 + j * 32)]), "#53636e", alpha=.6)
        q.flat(ellipse(x + r_.uniform(-20, 20), 650, 22, 22), "#d8dde0", alpha=.85)
        q.flat(poly([(x - 26, 670), (x + 26, 670), (x + 34, 800), (x - 34, 800)]), ("#5a6a7a", "#6a7266", "#7a6a6a")[k % 3])
    q.flat(poly([(250, 800), (700, 800), (700, 980), (250, 980)]), "#7a8890")
    q.rgb = cv2.GaussianBlur(q.rgb, (0, 0), 8); q.a = cv2.GaussianBlur(q.a, (0, 0), 8)
    p = G.over(p, q)
    p.stroke([(250, 330), (250, 980)], 12, 12, "#4a5c68", taper=(0, 0))
    # the striped awning across the top, its hem at y 190
    A.awning(p, 190, stripes=c["aw"], n=8, vanish=(300, -900), L=L_MKT)
    # a bare fluorescent tube hanging on chains
    for x in (90, 330): p.stroke([(x, 230), (x, 300)], 3, 3, "#3a4048", taper=(0, 0))
    form(p, poly([(60, 296), (360, 296), (360, 322), (60, 322)]), "#e8f0f4", light=(0, 0, 1), shade="#a8b8c4", core=None, ink=5, R=10)
    # a price board with blank chalk lines (no words: the notebook keeps the only prop text)
    bd = poly([(70, 420), (220, 410), (226, 600), (76, 606)])
    form(p, bd, "#2e3a3e", light=L_MKT, shade="#1a2226", core=.08, ink=6, R=10)
    for k in range(4): p.stroke([(92, 450 + k * 38), (200 - (k % 2) * 30, 446 + k * 38)], 5, 4, "#d8e0e0", alpha=.7, taper=(.2, .3))
    # mottles so the cold wall never reads as one flat colour
    G.mottle(p, rast(poly([(0, 0), (700, 0), (700, 1300), (0, 1300)])).full(), (0, 150, 700, 1220), "#3c4a56", n=16, r=(60, 180), a=.14, seed=7)
    return p

def smell(p, x, y, h, seed=0, n=3, spread=34, w=11):
    """green-grey smell lines rising off a fish: wavy strokes with a dark edge, fading at the top"""
    c = MKT_COLD; r_ = np.random.default_rng(seed)
    for k in range(n):
        x0 = x + (k - (n - 1) / 2) * spread + r_.uniform(-6, 6); amp = 14 + r_.uniform(0, 8); ph = r_.uniform(0, 6.28)
        pts = [(x0 + amp * math.sin(ph + t * 3.2 * math.pi), y - t * h) for t in np.linspace(0, 1, 18)]
        p.stroke(pts, w + 6, 3, c["stink_ink"], alpha=.8, taper=(.15, .7))
        p.stroke(pts, w, 1.5, c["stink"], alpha=.95, taper=(.15, .7))

def fly(p, x, y, s=1.0):
    p.flat(ellipse(x - 9 * s, y - 9 * s, 10 * s, 6 * s), "#e8f0f8", alpha=.75)
    p.flat(ellipse(x + 9 * s, y - 10 * s, 10 * s, 6 * s), "#e8f0f8", alpha=.75)
    form(p, ellipse(x, y, 8 * s, 7 * s), "#1e1c22", light=L_MKT, shade="#08080a", core=None, ink=2, R=4)
    for k in range(1, 4): p.flat(ellipse(x - 14 * k * s, y + 6 * k * s, 2, 2), "#1e1c22", alpha=.35 / k)

def monger():
    """the fishmonger behind his counter at the left, cut by the edge, grinning toward the hero under a hung fish"""
    p = Plane()
    hx, hy, r = 92, 772, 90
    rd = (-.4, -1.0)
    spec = HSPEC(eyes="happy", brows="up", mouth="laugh", mouth_w=.8, look=(.4, 0))
    G.fishmonger(p, hx, hy, r, 32, 2, spec, L_MKT, rd, ink=9, bottom=(1990 - hy) / r + .3, arms=[])
    # a fish hung by the tail from the tube rail on a string and hook (no floating hand), the smell rising off it over the dark board
    p.stroke([(178, 322), (178, 438)], 3, 3, "#2a2e34", taper=(0, 0))
    p.stroke([(178, 436), (186, 452), (176, 462), (168, 452)], 4, 4, "#8a949c", taper=(0, 0))
    A.fish(p, 176, 572, 236, -80, L_MKT, rd, ink=7, tail=.2, eye_k=1.2, sheen=.6)
    smell(p, 96, 640, 210, seed=3, n=3, spread=34)
    fly(p, 300, 330, 1.1); fly(p, 70, 300, .9)
    return p

def market_counter():
    """the stall front at the lower left: the steel lip, ice, fish in a row (heads all one way), smell lines; the corner stays calm"""
    p = Plane(); c = MKT_COLD
    lip = poly([(-10, 1046), (720, 1040), (720, 1094), (-10, 1100)])
    form(p, lip, c["steel"], light=L_MKT, shade="#5a6872", core=.1, grad=.9, ink=7, R=24, spec=(.3, 10))
    p.stroke([(-10, 1052), (720, 1046)], 5, 5, "#e8eef2", alpha=.7, taper=(0, 0))
    A.ice(p, (-10, 1096, 720, H + 10), L_MKT, seed=8, s0=12, s1=58, n=900, base=c["ice"], lit=c["ice_lit"], sh=c["ice_sh"], ink=2)
    for k, (x, y, ln, a) in enumerate(((150, 1190, 330, -4), (200, 1330, 360, 3), (130, 1470, 340, -2))):
        A.fish(p, x, y, ln, a, L_MKT, (-.4, -1), ink=7, tail=.2 * (-1) ** k, sheen=.5)
    smell(p, 120, 1150, 150, seed=5, n=2, spread=46, w=10)
    smell(p, 300, 1290, 140, seed=6, n=2, spread=46, w=10)
    # the near ice falls into a cold shadow toward the bottom-left corner (calm, for the view count)
    p.multiply(poly([(-10, 1560), (720, 1560), (720, H + 10), (-10, H + 10)]), (.62, .68, .78), alpha=.6, blur=80)
    return p

# ---------------------------------------------------------------- the workshop (right), warm
def workshop_back():
    cam = G.WSCam("cover", (3.3, 1.5, 0.3), (2.7, 1.3, 3.5), 700, cx=830, cy=600)
    r = G.Workshop().render(cam, "lamp", scale=2)
    img = np.clip(np.asarray(r["img"], np.float32), 0, 1)
    img = cv2.GaussianBlur(img, (0, 0), 3.0)
    p = Plane(); p.rgb = img.copy(); p.a = np.ones((H, W), np.float32)
    lx, ly = cam.pt(G.WS_LAMPS[0])
    return p, (lx, ly)

def builders():
    """the tinkerer beckoning with the little robot (goggles up, a grin), the maker at the bench below her soldering"""
    p = Plane()
    tx, ty, tr = 950, 600, 104
    rd = (.3, -1.0)
    G.builder(p, tx, ty, tr, -34, 4, HSPEC(eyes="happy", brows="up", mouth="smile", mouth_w=.9), L_WS, rd, which="tinkerer", ink=9,
              bottom=4.5, arms=[dict(sh="near", hand=(838, 835), bend=-.35, hr=30)])
    CC.robot(p, 838, 830, 118, L_WS, rd, eyes_on=True, yaw=.35)
    G.ball(p, 838, 843, 30, L_WS, rd)
    mx, my, mr = 1015, 905, 96
    G.builder(p, mx, my, mr, -48, 30, HSPEC(eyes="open", lid=.35, look=(-.4, .8), brows="calm", mouth="smile", mouth_w=.5), L_WS, rd,
              which="maker", ink=9, bottom=(1990 - my) / mr + .3)
    return p

def bench_front():
    """the near bench top at the right: warm wood under the lamp, the cardboard prototype, the soldering iron with a wisp, shavings"""
    p = Plane()
    top = poly([(560, 1060), (W + 20, 1040), (W + 20, H + 20), (470, H + 20)])
    p.grad(top, [(0, "#d89a5a"), (.3, "#b8743e"), (1, "#6a3c22")], (800, 1040), (800, H))
    tm = rast(top).full()
    vp = (840, 500)
    for k in range(-6, 20):
        xb = 300 + k * 70
        p.stroke([vp, (xb, H + 40)], 2.4, 2.4, "#6a3a1e", alpha=.45, clip=tm, taper=(0, 0))
    r_ = np.random.default_rng(31)
    for k in range(120):
        x = r_.uniform(500, W); y = r_.uniform(1060, H); ln = r_.uniform(20, 80) * (1 + (y - 1060) / 700)
        dx = (x - vp[0]) / (y - vp[1])
        p.stroke([(x, y), (x + dx * ln, y + ln)], 1.6, 1.6, "#5a3018", alpha=.3, clip=tm, taper=(.3, .3))
    p.stroke([(560, 1060), (W + 20, 1040)], 7, 7, "#f2c890", alpha=.9, taper=(0, 0))
    p.add(ellipse(900, 1140, 300, 110), (.5, .32, .14), alpha=.45, blur=60, clip=tm)
    CC.cardboard(p, 965, 1180, 150, L_WS, (.3, -1), seed=4)
    CC.soldering_iron(p, 870, 1225, 120, -160, L_WS, (.3, -1), hot=True)
    return p

# ---------------------------------------------------------------- the hero
def hero():
    p = Plane()
    hx, hy, r = HERO
    spec = HSPEC(eyes="open", lid=.1, brows="skeptic", mouth="smirk", mouth_w=.75, look=(.42, .02))
    q = G.nb_quad(NB["x"], NB["y"], NB["w"], NB["ang"], persp=(-.02, .02))
    bl, br = np.array(q[3]), np.array(q[2])
    hL = tuple(bl + np.array([46, -40])); hR = tuple(br + np.array([-44, -40]))
    hr = 52
    arms = [dict(sh="left", hand=hL, bend=-.3, hr=hr), dict(sh="right", hand=hR, bend=.3, hr=hr)]
    out = G.hero(p, hx, hy, r, 18, 4, spec, L_HERO, RD_WARM, ink=13, bottom=(1990 - hy) / r + .3, arms=arms, shrug=.15, w=1.02)
    G.notebook(p, q, L_HERO, RD_WARM, "drop", thick=(9, 13), gloss=.12)
    G.ball(p, hL[0], hL[1], hr, L_HERO, RD_WARM); G.ball(p, hR[0], hR[1], hr, L_HERO, RD_WARM)
    # the warm rim from the workshop on his right edge, a cold one from the market on his left
    D.silhouette_rim(p, (1, -.45), "#ffc888", width=11, k=.75)
    D.silhouette_rim(p, (-1, -.35), "#b4cce4", width=10, k=.65)
    return p, out, q

def foreground():
    """the near edge across the bottom, split like the back: the stall's steel lip and cold tiles at the left (the corner stays calm
    for the view count), the bench's thick plank edge and its shadow at the right. It cuts him at the chest, so he is chest-up."""
    p = Plane(); c = MKT_COLD
    y0 = 1622
    lm = split_mask()
    q = Plane()
    A.tiles(q, (-10, y0 + 50, W + 10, H + 10), 70, "#6f8794", grout="#9fb0b8", seed=9, gloss=.15, light_top=.05)
    q.multiply(poly([(-10, y0 + 50), (W, y0 + 50), (W, H + 10), (-10, H + 10)]), (.62, .68, .8), alpha=.55, blur=70)
    lip = poly([(-10, y0), (W + 10, y0), (W + 10, y0 + 56), (-10, y0 + 56)])
    form(q, lip, c["steel"], light=L_MKT, shade="#5a6872", core=.1, grad=.9, ink=7, R=24, spec=(.3, 10))
    q.stroke([(-10, y0 + 7), (W + 10, y0 + 7)], 5, 5, "#e8eef2", alpha=.7, taper=(0, 0))
    q.rgb *= lm[..., None]; q.a *= lm
    b = Plane()
    plank = poly([(-10, y0 - 6), (W + 10, y0 - 10), (W + 10, y0 + 70), (-10, y0 + 74)])
    form(b, plank, "#c8864a", light=L_WS, shade="#6a3a1e", core=.1, grad=.8, rim="#ffd8a0", rim_dir=(0, -1), rim_px=5, ink=7, R=20)
    pm = rast(plank).full()
    for k in range(5): b.stroke([(-10, y0 + 10 + k * 13), (W + 10, y0 + 6 + k * 13 + (k % 2) * 3)], 2, 2, "#7a4424", alpha=.4, clip=pm, taper=(0, 0))
    under = poly([(-10, y0 + 72), (W + 10, y0 + 68), (W + 10, H + 10), (-10, H + 10)])
    b.grad(under, [(0, "#3a2016"), (1, "#24140e")], (0, y0 + 70), (0, H))
    um = rast(under).full()
    G.mottle(b, um, (0, int(y0 + 70), W, H), "#6a3a22", n=10, r=(60, 160), a=.25, seed=4)
    for x in (700, 1010):                       # bench legs and a crate in the shadow
        form(b, poly([(x - 30, y0 + 72), (x + 30, y0 + 72), (x + 30, H + 10), (x - 30, H + 10)]), "#8a5430", light=L_WS, shade="#3a1e10", core=.1, ink=6, R=10)
    form(b, poly([(780, 1800), (960, 1790), (960, H + 10), (780, H + 10)]), "#a8743e", light=L_WS, shade="#4a2a14", core=.1, ink=6, R=10)
    b.rgb *= (1 - lm)[..., None]; b.a *= (1 - lm)
    p = G.over(q, b)
    split_line(p, lo=y0 - 30)
    return p

def split_line(p, lo=None):
    pts = SPLIT
    if lo is not None:     # only the stretch over the foreground: from lo down
        xa = np.interp(lo, [q[1] for q in SPLIT], [q[0] for q in SPLIT])
        pts = [(xa, lo)] + [q for q in SPLIT if q[1] > lo]
    p.stroke(pts, 34, 34, (.16, .13, .16), taper=(0, 0))
    p.stroke(pts, 18, 18, "#fbf7ef", taper=(0, 0))

# ---------------------------------------------------------------- the picture
def light(lamp):
    lx, ly = lamp
    return dict(core=[(lx, ly + 20, 150, (1, .86, .58), .7)],
                glow=[(lx, ly, 900, (1, .68, .38), .55, 1.5), (900, 1150, 600, (1, .72, .42), .2, 2.0),
                      (SKY[0], SKY[1], 900, (.78, .88, 1.0), .22, 1.8)],
                haze=[(150, 1000, (.85, .9, 1.0), .05)],
                motes=dict(box=(720, 300, 1080, 1000), n=40, seed=24, col="#ffe8c0", k=.45),
                bloom=(.8, .3, (1, .82, .56)), vig=.26, vig_col=(.05, .05, .09), sat=1.02)

def picture():
    lm = split_mask()
    mk = D.compose([(market_back(), {}), (monger(), {}), (market_counter(), {})], base=np.zeros((H, W, 3), np.float32))
    wsp, lamp = workshop_back()
    ws = D.compose([(wsp, {}), (builders(), {}), (bench_front(), {})], base=np.zeros((H, W, 3), np.float32))
    soft = cv2.GaussianBlur(lm, (0, 0), 1.0)[..., None]
    bg = mk * soft + ws * (1 - soft)
    bg = cv2.GaussianBlur(bg, (0, 0), 1.2)                   # a touch soft behind the hero
    sp = Plane(); split_line(sp)
    hp, out, q = hero()
    fg = foreground()
    img = D.compose([(sp, {}), (hp, {}), (fg, {})], base=bg)
    hp.a = hp.a * (1 - np.clip(fg.a, 0, 1))
    occl = cv2.GaussianBlur(np.clip(hp.a, 0, 1), (0, 0), 6)
    L = light(lamp)
    prm = G.grade_clamp(G.grade_params(G.light_pass(img, L, occl), 52.0))
    print("grade (black, gamma)", prm)
    fin = G.finish(img, L, prm, occl, .92)
    fin = G.keep_mix(fin, img, hp.a, keep=.7, prm=prm)        # the mustard hoodie and the kraft cover keep their painted colours
    return fin, out, lamp

def title(img):
    surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    tf = doodle.face("ariblk.ttf")
    lines = [[("PICK YOUR", 128, "#ffffff")], [("ROOM", 256, "#ffd21a")]]
    xc = 560; y = 1238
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
                           StrokeWidth=s * .13, StrokeJoin=skia.Paint.kRound_Join))
            c.drawTextBlob(blob, x, y, skia.Paint(AntiAlias=True, Color=skia.Color(*[int(col[i:i + 2], 16) for i in (1, 3, 5)])))
            boxes.append((txt, int(x), int(y - size * .72), int(x + w), int(y)))
            x += w
        y += size * .14
    t = surf.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType).astype(np.float32) / 255.0     # BGRA premultiplied
    ys, xs = np.nonzero(t[..., 3] > .1)
    print("title boxes", boxes, "ink y %d..%d x %d..%d" % (ys.min(), ys.max(), xs.min(), xs.max()))
    return img * (1 - t[..., 3:4]) + t[..., [2, 1, 0]]

if __name__ == "__main__":
    pic, out, lamp = picture()
    print("hero nose", out.get("nose"), "lamp", lamp)
    img = title(np.clip(pic, 0, 1))
    o8 = (np.clip(img, 0, 1) * 255 + .5).astype(np.uint8)[..., ::-1]
    cv2.imwrite(OUT, o8)
    os.makedirs(os.path.dirname(SMALL), exist_ok=True)
    cv2.imwrite(SMALL, cv2.resize(o8, (270, 480), interpolation=cv2.INTER_AREA))
    sys.path.insert(0, os.path.join(HERE, "..", "work", "C"))
    import gate
    g, _ = gate.flat_gate(o8[..., ::-1].copy())
    print("flat gate %.2f%%" % g, "PASS" if g < 4 else "FAIL")
    print("ok", os.path.abspath(OUT))
