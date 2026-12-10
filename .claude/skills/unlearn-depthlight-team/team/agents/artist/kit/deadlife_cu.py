"""Dead Life v2: the seven sample stills staged as the reference stages its openings - big overlapping characters
(medium close-ups / close-ups, cut by the bottom edge), the place behind them softer, one warm light from behind,
rim light, soft vignette, warm brown line, soft painted shading over the hard shadow side, muted colours with one accent.
Run: python deadlife_cu.py [1..7 sheet compare]   (no argument = everything). Output: agents/artist/work/dead_life/samples/"""
import os, sys, math, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from deadlife import *
import deadlife as DL
import musashi as MS, mithridates as M, doodle as D

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "work", "dead_life", "samples"); os.makedirs(OUT, exist_ok=True)
REF = os.path.join(HERE, "..", "work", "dead_life", "ref")
_p = os.path.join(HERE, "..", "..", "..", "video", "emuwar", "build", "grade.py")
_s = importlib.util.spec_from_file_location("emuwar_grade_dl2", os.path.abspath(_p)); G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
HARD = dict(ao=.03)
G.SHOT.update({
    "c1": dict(G.BASE, gamma=1.0, sat=.92, con=.1, mood=(.01, 0, .0), vig=.3, **HARD),
    "c2": dict(G.MORNING, gamma=1.02, sat=.86, rays=.06, ray_side=1, mood=(.0, .004, .004), vig=.26, **HARD),
    "c3": dict(G.MORNING, gamma=1.02, sat=.88, rays=.05, ray_side=1, mood=(.01, .004, -.004), vig=.26, **HARD),
    "c4": dict(G.OFFICE, gamma=1.02, sat=.88, mood=(.008, .004, -.004), vig=.24, **HARD),
    "c5": dict(G.LAMP, gamma=1.0, sat=.9, mood=(.03, .008, -.03), vig=.3, **HARD),
    "c6": dict(G.BASE, gamma=1.0, sat=.88, mood=(.012, .002, -.006), vig=.3, **HARD),
    "c7": dict(G.DUSK, gamma=1.06, sat=.94, rays=.12, ray_side=1, vig=.24, **HARD),
})

# ------------------------------------------------------------ the reference's rendering on our rig
INKW = (74, 52, 44)                         # warm dark brown line (measured from the pope / chef frames), RGB
def thin_lines(k=.42, face=.62):
    """the reference's contour is about 2 % of the head width; ours is about 5 %. At close-up scale thin every kit line."""
    D.Group.__init__.__defaults__ = (MS.INKB, 10.5 * k, 5.4 * k); D.HAIR_SHINE = 0 if k < 1 else 70; D.ARM_JOIN = k >= 1
    for m in (D, MS, M, DL, gags):
        for nm, base in (("OUT", 8.5), ("INN", 5.0)):
            if hasattr(m, nm): setattr(m, nm, base * k)
        if hasattr(m, "FACE"): setattr(m, "FACE", 5.0 * face)

def warm_ink(buf, col=INKW, lo=40, hi=105):
    """recolour the near-black line to a warm dark brown (keeps the anti-aliased edge)"""
    px = buf[:, :, :3].astype(np.float32); a = buf[:, :, 3:4].astype(np.float32) / 255
    lum = px.max(axis=2, keepdims=True) / np.maximum(a, 1e-3)
    w = np.clip((hi - lum) / (hi - lo), 0, 1)
    tgt = np.array(col[::-1], np.float32) * a
    buf[:, :, :3] = np.clip(px * (1 - w) + tgt * w, 0, 255).astype(np.uint8); return buf

def paint_shade(buf, light=(0.4, -1.0), amt=.2, edge=.16, r=46, warm=(42, 28, 40)):
    """soft painted shading over the flat colour: darker away from the light across the figure, and round at the edges"""
    a = buf[:, :, 3].astype(np.float32) / 255
    ys, xs = np.where(a > .5)
    if not len(xs): return buf
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    lx, ly = light; n = math.hypot(lx, ly); lx, ly = lx / n, ly / n
    Y, X = np.mgrid[0:buf.shape[0], 0:buf.shape[1]].astype(np.float32)
    t = ((X - (x0 + x1) / 2) * lx + (Y - (y0 + y1) / 2) * ly) / (max(x1 - x0, y1 - y0) * .5 + 1)   # +1 toward the light
    g = np.clip(.5 - t * .5, 0, 1) * amt
    inner = cv2.GaussianBlur(a, (0, 0), r); ao = np.clip(1 - inner, 0, 1) * edge * 2
    k = np.clip(g + ao, 0, .45)[..., None] * a[..., None]
    tint = np.array(warm[::-1], np.float32)
    buf[:, :, :3] = np.clip(buf[:, :, :3] * (1 - k) + tint * k, 0, 255).astype(np.uint8); return buf

def mute(buf, sat=.82, warm=.04):
    """pull saturation down and warm it a touch (muted reference palette)"""
    a = buf[:, :, 3:4].astype(np.float32) / 255
    px = buf[:, :, :3].astype(np.float32); g = px.mean(axis=2, keepdims=True)
    px = g + (px - g) * sat; px += np.array([-6, 2, 8], np.float32) * warm * 10 * a
    buf[:, :, :3] = np.clip(np.minimum(px, buf[:, :, 3:4]), 0, 255).astype(np.uint8); return buf

def person(who, x, y, s, light=(0.4, -1.0), sat=.84, shade=.2, **kw):
    """a big cast member: drawn with thin lines, then warm ink, muted colour and soft painted shading"""
    thin_lines(.42 * 1.0)
    kw.setdefault("ground", False)
    buf = layer(lambda c: actor(c, who, x, y, s, **kw))
    warm_ink(buf); mute(buf, sat); paint_shade(buf, light, shade); return buf

def drop_shadow(c, buf, dx=26, dy=18, r=18, a=.42, col=(30, 18, 26)):
    """the soft shadow a near figure throws on what is behind it"""
    al = cv2.GaussianBlur(buf[:, :, 3].astype(np.float32) / 255, (0, 0), r); al = DL._shift(al, dx, dy) * a
    out = np.zeros_like(buf); out[:, :, 3] = (al * 255).clip(0, 255)
    for ch, v in enumerate(col[::-1]): out[:, :, ch] = (al * v).clip(0, 255)
    put(c, out)

def backdrop(c, place, cx, cy, z=1.6, blur=2.2, sat=.72, dim=.92, extra=None, haze="#f2d8b8", hz=.24, con=.8):
    """the place behind the people: the full set drawn by the kit, zoomed into the part behind the heads, a little soft and muted"""
    thin_lines(1.0)
    buf = layer(lambda c2: place(c2))
    if extra: extra(buf)
    w_, h_ = W / z, H / z; x0 = int(np.clip(cx - w_ / 2, 0, W - w_)); y0 = int(np.clip(cy - h_ / 2, 0, H - h_))
    crop = buf[y0:y0 + int(h_), x0:x0 + int(w_)]
    big = cv2.resize(crop, (W, H), interpolation=cv2.INTER_CUBIC)
    if blur: big = cv2.GaussianBlur(big, (0, 0), blur)
    big[:, :, 3] = 255; warm_ink(big, col=(118, 96, 84), lo=30, hi=90); mute(big, sat)
    px = big[:, :, :3].astype(np.float32) * dim; m = px.mean(); px = m + (px - m) * con           # depth: lower contrast, no hard black lines,
    hc = np.array([int(haze.lstrip("#")[i:i + 2], 16) for i in (4, 2, 0)], np.float32)
    hv = np.linspace(hz * 1.25, hz * .7, H, dtype=np.float32)[:, None, None]                        # and a warm haze, thicker toward the top (far)
    px = px * (1 - hv) + hc * hv
    big[:, :, :3] = np.clip(px, 0, 255).astype(np.uint8)
    put(c, big)

def soft_glow(c, x, y, r, col, a=150): glow(c, x, y, r, col, a)

def light_behind(c, x, y, r=620, col="#ffd9a0", a=170, rays=0, ray_a=24):
    """the strong warm light behind the big figure (the pope's sunburst, the baby's glow)"""
    for k in range(rays):
        an = 2 * math.pi * k / rays; a2 = an + math.pi / rays * .55
        beam(c, [(x, y), (x + 2400 * math.cos(an), y + 2400 * math.sin(an)), (x + 2400 * math.cos(a2), y + 2400 * math.sin(a2))], "#fff0c8", ray_a, 6)
    glow(c, x, y, r, col, a); glow(c, x, y, r * .45, "#fff6e0", int(a * .8))

def big_rim(buf, L=(0, -1), col="#ffe2b0", w=(3, 9), a=.95):
    rim(buf, L, w[0], w[1], col, a); return buf

# ------------------------------------------------------------ mood: the reference's emotion shade, pale faces, colour washes
def find_head(buf, top_frac=.75):
    """the head on a figure layer: the biggest near-white round blob in its upper part -> (cx, cy, R)"""
    px = buf[:, :, :3].astype(np.int16); a = buf[:, :, 3]
    m = ((px.min(axis=2) > 175) & (px.max(axis=2) - px.min(axis=2) < 40) & (a > 200)).astype(np.uint8)
    ys = np.where(a.max(axis=1) > 128)[0]
    if not len(ys): return None
    m[int(ys[0] + (ys[-1] - ys[0]) * top_frac):] = 0
    n, lab, st, cen = cv2.connectedComponentsWithStats(m, 8)
    if n < 2: return None
    k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])); x, y, w, h = st[k, :4]
    R = max(w, h) / 2; return x + w / 2, y + h - R, R

def gloom(buf, a=.6, lines=7, pale=.3, col=(46, 34, 66), reach=.25, head=None):
    """dread / shame / grief: a dark shade comes down over the upper face to the eyes (strongest at the brow), thin gloom lines hang from the
    hairline, and the face goes pale grey-blue (the reference's Jackson, the priest, the poisoned kings)"""
    hd = head or find_head(buf)
    if hd is None: return buf
    cx, cy, R = hd; Hh, Ww = buf.shape[:2]
    Y, X = np.mgrid[0:Hh, 0:Ww].astype(np.float32)
    circ = (np.hypot(X - cx, Y - cy) < R * 1.04).astype(np.float32)
    circ = cv2.GaussianBlur(circ, (0, 0), 3)
    band = np.clip((cy + reach * R - Y) / (R * 1.0), 0, 1) ** 1.1
    ln = np.zeros((Hh, Ww), np.float32)
    for k in range(lines):
        lx = int(cx - R * .62 + k * R * 1.24 / max(1, lines - 1)); L0 = cy - R * (.95 - .25 * abs(k - (lines - 1) / 2) / lines); L1 = cy - R * .3 - (k % 2) * R * .12
        cv2.line(ln, (lx, int(L0)), (lx, int(L1)), 1.0, max(2, int(R * .03)), cv2.LINE_AA)
    al = buf[:, :, 3].astype(np.float32) / 255
    shade = np.clip(band * a + ln * .55 * np.clip(band * 1.6, 0, 1), 0, .85) * circ * al
    face = circ * al
    px = buf[:, :, :3].astype(np.float32)
    pc = np.array((214, 212, 230)[::-1], np.float32)
    px = px * (1 - (face * pale)[..., None]) + (pc * face[..., None]) * (face * pale)[..., None]
    tint = np.array(col[::-1], np.float32)
    px = px * (1 - shade[..., None]) + tint * shade[..., None] * al[..., None]
    buf[:, :, :3] = np.clip(px, 0, 255).astype(np.uint8); return buf

def blush(c, buf, col="#ff8a8a", a=110, head=None, dy=.32):
    hd = head or find_head(buf)
    if hd is None: return
    cx, cy, R = hd
    for s_ in (-1, 1): c.drawPath(oval(cx + s_ * R * .5, cy + R * dy, R * .2, R * .1), fillp(C(col, a), 6))

CUR = {}
def wash(col, a=.3, mode="mul", keep=None):
    """a colour wash over the whole frame for the mood (blue-grey grief, red hunger, gold triumph); keep=(cx, cy, r) leaves a soft lit hole for the reacting character"""
    buf = CUR["buf"]; px = buf[:, :, :3].astype(np.float32); t = np.array([int(col.lstrip("#")[i:i + 2], 16) for i in (4, 2, 0)], np.float32)
    tgt = px * t / 255 if mode == "mul" else (px * .4 + t * .6)
    k = np.full(buf.shape[:2], a, np.float32)
    if keep:
        Y, X = np.mgrid[0:buf.shape[0], 0:buf.shape[1]].astype(np.float32); d = np.hypot(X - keep[0], Y - keep[1]) / keep[2]
        k = k * np.clip(d - .4, 0, 1) ** .8
    buf[:, :, :3] = np.clip(px * (1 - k[..., None]) + tgt * k[..., None], 0, 255).astype(np.uint8)

# ------------------------------------------------------------ separate layers for the animator (set, each character, overlays)
LAYERS = {}
def keep_layer(name, buf): LAYERS[name] = buf.copy()
def L(c, name, buf, alpha=1.0):
    keep_layer(name, buf); put(c, buf, alpha)
def mark_set(): keep_layer("00_set", CUR["buf"])
def save_layers(tag):
    d = os.path.join(HERE, "..", "work", "dead_life", "layers", tag); os.makedirs(d, exist_ok=True)
    for f in os.listdir(d): os.remove(os.path.join(d, f))
    for k, b in LAYERS.items():
        a = b[:, :, 3:4].astype(np.float32); rgb = np.where(a > 0, b[:, :, :3].astype(np.float32) * 255 / np.maximum(a, 1), 0)
        cv2.imwrite(os.path.join(d, k + ".png"), np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), b[:, :, 3]]))
    LAYERS.clear()

def _hood_rim_cu(c, i, col):
    """the rolled hood round the neck as one solid collar shape with its own contour (the kit's stroked version reads as see-through smudges in close-up)"""
    X = DL._X(i); p = smooth([(X(50, -112), 52), (X(116, -70), 116), (X(138, 0), 136), (X(116, 70), 116), (X(50, 112), 52)], False)
    band = skia.Path(); strokep(C("#000000"), 34).getFillPath(p, band)
    c.drawPath(band, fillp(shade_of(col, .8))); c.save(); c.clipPath(band, doAntiAlias=True); c.drawPath(moved(band, 0, -10), fillp(C(col))); c.restore()
    c.drawPath(band, strokep(MS.INKB, 5))
DL._hood_rim = lambda c, i, col: None                                 # in close-up the rolled hood read as see-through smudges: left out

def _poses_cu(o):
    return {
        "clutch_w": dict(a=((o + 50, 96), (30, 66), "fist"), b=((-o - 50, 98), (-26, 72), "fist"), rot=0),                 # fists at the chest, elbows out (the upper arm stays off the torso)
        "eat_hi": dict(a=((o + 6, 66), (o - 14, 14), "cup"), b=((44, 20), (92, -70), "grip"), head_rot=-4),                # plate held up at the chest, food to the mouth
        "tissue_hi": dict(a=((56, 30), (62, -46), "grip"), b=((-o - 30, 80), (-o + 10, 40), "fist"), head_rot=6),          # tissue at the eyes, the other fist at the chest
        "arms_up": dict(a=((86, -40), (110, -170), "open"), b=((-86, -40), (-110, -170), "open"), rot=0, head_rot=-6),       # both arms flung up (the spin, the cheer)
        "laugh_belly": dict(a=((o + 40, 90), (20, 110), "open"), b=((-o - 40, 92), (-16, 116), "open"), head_rot=-8),       # holding the belly laughing
        "point_laugh": dict(a=((80, 40), (170, 10), "point"), b=((-o - 40, 92), (-16, 112), "open"), head_rot=-6),
        "slap_table": dict(a=((o + 60, 60), (o + 110, 40), "open"), b=((-o - 30, 70), (-o + 6, -40), "open"), head_rot=-10),  # one hand slapping, one wiping a tear
        "collar": dict(a=((o + 24, 96), (34, 28), "grip"), b=((-o - 24, 98), (-30, 32), "grip"), rot=0, head_rot=-3),        # both hands on the jacket's collar: chest out
        "wipe_tear": dict(a=((58, 34), (60, -40), "open"), b=((-o - 40, 92), (-16, 116), "open"), head_rot=-8),
        "nail_bite": dict(a=((o + 30, 70), (26, -4), "fist"), b=((-o - 46, 98), (-24, 76), "fist"), rot=-4, head_rot=8),   # one fist at the mouth (biting), the other clutching the hoodie
        "cheer": dict(a=((90, -30), (120, -160), "open"), b=((-80, 50), (-170, 6), "open"), rot=-8, head_rot=-10),       # one arm thrown up, the other flung out: a spin
        "lean_laugh": dict(a=((o + 34, 86), (30, 104), "open"), b=((-70, 30), (-150, -20), "open"), rot=10, head_rot=-14),   # thrown back laughing, one hand flung out
        "double_over": dict(a=((o + 30, 96), (16, 116), "open"), b=((60, 20), (130, -10), "point"), rot=-12, head_rot=6),    # doubled over, pointing
        "flick": dict(a=((o + 20, 90), (30, 24), "grip"), b=((-o - 20, 100), (-o - 60, 196), "fist"), rot=-5, head_rot=-6),  # one hand flicks the collar, the other swings back: walking tall
        "hold_jacket": dict(a=((70, 50), (110, -10), "grip"), b=((-70, 50), (-110, -10), "grip"), rot=0),
        "fist_up": dict(a=((90, -10), (96, -150), "fist"), b=((-o - 40, 90), (-o + 4, 60), "fist"), rot=-2, head_rot=-4),  # a fist punched up beside the head
    }
_P2 = M._poses
M._poses = lambda o: dict(_P2(o), **_poses_cu(o))

# ------------------------------------------------------------ reference-style lettering and gag graphics
WARM_EDGE = "#3a2620"
def tag_ref(c, txt, x, y, size=78, bar="#7fe0d0", col="#ffffff"):
    """a time card in the reference's lettering (the LONDON 1814 card): heavy white capitals, warm dark edge and drop, a thin coloured bar under it"""
    w = gags.letter(c, txt, x, y, size, fill=col, edge=WARM_EDGE, ew=size * .17, fn=gags.F_BLACK)
    c.drawPath(rect(x - w * .42, y + size * .32, x + w * .42, y + size * .32 + 10, 5), fillp(C(WARM_EDGE)))
    c.drawPath(rect(x - w * .42 + 3, y + size * .32 + 2, x + w * .42 - 3, y + size * .32 + 8, 3), fillp(C(bar)))

def mission(c, top, sub, x=540, y=330, size=92, col="#e8c25a", sub_col="#f2ece2"):
    """the 'MISSION PASSED! RESPECT +' game banner: gold heavy capitals, a lighter line under it"""
    gags.letter(c, top, x, y, size, fill=col, edge=WARM_EDGE, ew=size * .16, fn=gags.F_BLACK)
    if sub: gags.letter(c, sub, x, y + size * .9, size * .62, fill=sub_col, edge=WARM_EDGE, ew=size * .1, fn=gags.F_BLACK)

def hud_bar(c, x, y, name, lv, frac, w=420, col="#7ad66a", icon=None):
    """the 'DOODLIE LV.1 HP' pill: name, level and a thin bar on a dark translucent pill"""
    h = 120; p = rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 34)
    c.drawPath(p, fillp(C("#2a3440", 205))); c.drawPath(p, strokep(C("#e8eef2", 230), 5))
    gags.letter(c, name, x, y - 8, 50, fill="#ffffff", edge="#1a2028", ew=6, fn=gags.F_BLACK, drop=False)
    gags.letter(c, lv, x - w / 2 + 50, y + 40, 26, fill="#ffffff", edge="#1a2028", ew=3, fn=gags.F_BLACK, drop=False)
    bx0, bx1 = x - w / 2 + 88, x + w / 2 - 30
    c.drawPath(rect(bx0, y + 26, bx1, y + 42, 8), fillp(C("#10161c"))); c.drawPath(rect(bx0, y + 26, bx0 + (bx1 - bx0) * frac, y + 42, 8), fillp(C(col)))

def toast(c, x, y, title, sub, w=760, col="#5ad0ff", icon=None):
    """a game notification toast ('NEW PLAYER JOINED')"""
    h = 150; p = rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 26)
    c.drawPath(moved(p, 8, 10), fillp(C("#1a1418", 150))); c.drawPath(p, fillp(C("#24303c", 235))); c.drawPath(p, strokep(C(col), 6))
    c.drawPath(rect(x - w / 2 + 16, y - h / 2 + 16, x - w / 2 + 134, y + h / 2 - 16, 18), fillp(C(col)))
    if icon: icon(c, x - w / 2 + 75, y)
    gags.letter(c, title, x - w / 2 + 160, y - 4, 52, fill="#ffffff", edge="#10161c", ew=7, fn=gags.F_BLACK, align="l", drop=False)
    gags.letter(c, sub, x - w / 2 + 160, y + 46, 32, fill=col, edge="#10161c", ew=4, fn=gags.F_BLACK, align="l", drop=False)

def render(sid, draw):
    buf = np.zeros((H, W, 4), np.uint8); surf = skia.Surface(buf, skia.ColorType.kBGRA_8888_ColorType, skia.AlphaType.kPremul_AlphaType); c = surf.getCanvas()
    c.clear(C("#000000")); CUR["buf"] = buf; post = draw(c)
    G.apply(buf, sid)
    if post:
        ov = layer(post); L(c, "90_overlay", ov)
    thin_lines(1.0); save_layers("s" + sid[1:])
    return cv2.cvtColor(buf, cv2.COLOR_BGRA2BGR)

def hands_report(tag):
    bad = [(round(x), round(y), k) for (x, y, k) in MS.HAND_LOG if (x < 60 or x > 1020 or 1290 <= y <= 1440 or y < 30) and y < 1920]
    print(tag, "hands outside the safe box:", bad); MS.HAND_LOG.clear()

# ============================================================ helpers for the near edge
def near_phone(c, x, y, s=2.4, ang=0, sleeve="#3a3440", screen=True, flip=False):
    """a hand coming up from the bottom edge holding a phone toward the subject (the reference's hand / weapon in the very front edge)"""
    thin_lines(.42)
    def d(cc):
        cc.save(); cc.translate(x, y); cc.rotate(ang); cc.scale(-s if flip else s, s)
        sl = capsule(0, 70, 14, 760, 40) if hasattr(D, "capsule") else None
        sl = skia.Path(); sl.moveTo(-40, 60); sl.lineTo(40, 60); sl.lineTo(56, 800); sl.lineTo(-24, 800); sl.close()
        cc.drawPath(sl, strokep(MS.INKB, 10)); cc.drawPath(sl, fillp(C(sleeve))); cc.drawPath(rect(-44, 52, 44, 84, 10), fillp(C(hexmix(sleeve, "#ffffff", .12)))); cc.drawPath(rect(-44, 52, 44, 84, 10), strokep(MS.INKB, 5))
        phone_prop(cc, 0, -60, 1.0, 0, screen)
        MS.draw_hand(cc, 0, 50, 0, "fist", scale=1.15)
        cc.restore()
    b = layer(d); warm_ink(b); mute(b, .86); paint_shade(b, (0, -1), .22); L(c, "70_phone_%d" % x, b)

def shade_layer(buf, k=.55, tint=(40, 26, 40)): return darken(buf, k, tint)

# ============================================================ 1. the hook: YOU in close-up from slightly above, dread shade over his eyes, faces and phones pressing in
import deadlife_samples as DS
def s1(c):
    D.LIGHT[0] = (0.0, -1.0)
    def place(cc):
        cc.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [C("#4a3a4a"), C("#241a28")])))
        for k in range(14):                                                # a crowd of heads far behind, as soft shapes
            x = 40 + k * 80; y = 520 + (k % 3) * 40; cc.drawCircle(x, y, 60, fillp(C("#5a4a5c"))); cc.drawPath(rect(x - 70, y + 40, x + 70, y + 400, 50), fillp(C("#3e3040")))
    backdrop(c, place, 540, 900, z=1.0, blur=6, sat=.7, dim=1.0, haze="#8a7090", hz=.18)
    beam(c, [(380, -60), (700, -60), (980, 1500), (100, 1500)], "#ffe6b8", 40, 40)
    light_behind(c, 540, 560, 700, "#ffcf90", 130)
    mark_set()
    for k, (x, y, s, f, n, e) in enumerate(((150, 380, 1.15, 1, 2, "smug"), (930, 360, 1.15, -1, 0, "scoff"))):
        b = person("crowd", x, y, s, view="34", face=f, expr=e, opt=dict(n=n), pose="hug_self", stance="lean_in", rot=8 * f, head_rot=10 * f); shade_layer(b, .8); big_rim(b, (0, -1), "#ffd9a8", (3, 7), .8); L(c, "10_crowd_top%d" % k, b)
    for k, (x, y, s, f, n, e) in enumerate(((180, 960, 1.4, 1, 1, "judge"), (900, 930, 1.4, -1, 3, "smug"))):
        b = person("crowd", x, y, s, view="34", face=f, expr=e, opt=dict(n=n), pose="hug_self", stance="lean_in", rot=10 * f, head_rot=12 * f); shade_layer(b, .9)
        big_rim(b, (-f, -.4), "#9fd8ff", (3, 7), .8); L(c, "20_crowd_side%d" % k, b); glow(c, x + 150 * f, y - 30, 200, "#9fd8ff", 70)
    wash("#7a6aa8", .4, keep=(540, 760, 560))                              # the room sinks into a cold violet; he alone stays in the light
    MS.HAND_LOG.clear()
    you = person("you", 540, 730, 2.3, view="34", face=-1, pose="nail_bite", expr="dread", pitch=-8, head_rot=6, shade=.2)
    gloom(you, .78, 6, .3)
    big_rim(you, (0, -1), "#ffe8b8", (3, 9)); big_rim(you, (1, -.2), "#ffd9a0", (3, 7), .8)
    put(c, outer_glow(you, "#ffcf90", 36, .35)); drop_shadow(c, you, 0, 30, 26, .5); L(c, "50_you", you)
    fx = layer(lambda cc: gags.reaction_fx(cc, 540, 730, 2.3, "drops", side=1)); L(c, "55_you_sweat", fx)
    near_phone(c, 200, 1640, 1.9, 14, "#3a3046"); near_phone(c, 885, 1620, 1.9, -16, "#5a3a34", flip=True)
    def post(c):
        gags.letter(c, "JUDGED", 470, 170, 96, fill="#ffffff", edge=WARM_EDGE, ew=15, fn=gags.F_BLACK)
        gags.letter(c, "x47", 820, 178, 110, fill="#ff4a3a", edge=WARM_EDGE, ew=16, fn=gags.F_BLACK, rot=-6)
    return post

# ============================================================ 2. the funeral: the mourner wailing big in front, YOU's photo beside her, the coffin behind; grief wash
def s2(c):
    D.LIGHT[0] = (-0.6, -0.8)
    def place(cc):
        funeral_room(cc, "34"); DL.coffin(cc, 140, 560, 1050, h=120, top=36); DL.lily_spray(cc, 350, 880, .85, seed=5, w=1.3); DL.flower_stand(cc, 120, 1050, .75, seed=3)
    backdrop(c, place, 330, 760, z=1.55, blur=3.0, sat=.6, dim=.95, haze="#e8e4ec", hz=.3)
    light_behind(c, 180, 360, 760, "#fff0d8", 150)
    mark_set()
    thin_lines(.6)
    cf = layer(lambda cc: (DL.coffin(cc, 470, 1180, 1330, h=210, top=60, stand=260, col="#9a6a44", drape="#5a4a6a"), DL.lily_spray(cc, 900, 1080, 1.3, seed=9, w=1.4)))
    warm_ink(cf); mute(cf, .7); paint_shade(cf, (-.6, -.8), .16, .06); big_rim(cf, (-1, -.6), "#ffe8c0", (3, 8), .6); L(c, "10_coffin", cf)
    thin_lines(.6)
    pl = layer(lambda cc: (DL.easel(cc, 760, 1420, 1.45), DL.you_portrait(cc, 760, 620, 400, 510, tilt=3), DL.lily_spray(cc, 760, 960, 1.0, seed=7, w=1.1)))
    warm_ink(pl); mute(pl, .8); paint_shade(pl, (-.6, -.8), .14, .06); big_rim(pl, (-1, -.4), "#ffe8c0", (4, 10), .7); drop_shadow(c, pl, 24, 20, 20, .4); L(c, "20_portrait", pl)
    MS.HAND_LOG.clear()
    m = person("mourner", 330, 830, 2.25, view="34", face=1, expr="wail", opt=dict(n=0), pose="tissue_hi", hold=tissue(), pitch=6, rot=-6, head_rot=-10)
    gloom(m, .42, 0, .3)
    big_rim(m, (-1, -.6), "#ffe6c0", (3, 8)); drop_shadow(c, m, 30, 20, 24, .45); L(c, "50_mourner", m)
    fx = layer(lambda cc: gags.reaction_fx(cc, 330, 830, 2.25, "tear", side=1)); L(c, "55_tears", fx)
    wash("#9cb0d8", .32)                                                   # grief: the whole frame goes blue-grey

# ============================================================ 3. 1 HOUR LATER: the uncle chest-up stuffing his face, a mourner behind side-eyeing him
def s3(c):
    D.LIGHT[0] = (0.6, -0.8)
    def place(cc):
        funeral_room(cc, "side"); DL.coffin(cc, 700, 1060, 1090, h=80, top=24, stand=120); DL.lily_spray(cc, 880, 865, .5, seed=8, w=1.2); DL.easel(cc, 730, 1090, .55); DL.you_portrait(cc, 730, 860, 150, 190)
    backdrop(c, place, 800, 820, z=1.5, blur=3.0, sat=.62, dim=.95, haze="#f0dcc4", hz=.28)
    light_behind(c, 860, 380, 700, "#ffe0b0", 140)
    mark_set()
    b = person("mourner", 830, 640, 1.5, view="34", face=-1, expr="smug", opt=dict(n=1), pose="hug_self", eyes="left", rot=-6, head_rot=-8); big_rim(b, (1, -.5), "#ffe6c0", (3, 8), .8); L(c, "10_mourner", b)
    wash("#f0a890", .16)                                                   # a warm hungry glow on the room
    MS.HAND_LOG.clear()
    u = person("uncle", 350, 830, 2.25, view="34", face=1, expr="stuffed", pose="eat_hi", hold=plate_hold(.62), hold_b=sandwich(dx=10, dy=-30, ang=-50), rot=-6, head_rot=-6)
    big_rim(u, (1, -.6), "#ffe6c0", (3, 9)); drop_shadow(c, u, 30, 20, 26, .45); L(c, "50_uncle", u)
    blush(c, u, "#ff9a8a", 90)
    fx = layer(lambda cc: DS.crumbs(cc, 610, 780, 2.0)); L(c, "55_crumbs", fx)
    def post(c):
        tag_ref(c, "1 HOUR LATER", 540, 190, 84, bar="#ffcf5a")
        mission(c, "+1 SANDWICH", None, 740, 350, 62, col="#9be07a")
        hud_bar(c, 250, 345, "UNCLE", "LV.58", .2, w=360, col="#ff9a3a")
    return post

# ============================================================ 4. 1 WEEK LATER: the new hire chest-up, spinning and grinning, low camera, YOU's box in the bin in front
def s4(c):
    D.LIGHT[0] = (0.0, -1.0)
    backdrop(c, office, 600, 520, z=1.45, blur=2.8, sat=.66, dim=1.0, haze="#f4ecdc", hz=.26)
    light_behind(c, 560, 420, 720, "#fff0d0", 120)
    mark_set()
    thin_lines(.5)
    ch = layer(lambda cc: (cc.save(), cc.translate(560, 1020), cc.scale(2.3, 2.3), cc.rotate(-6), cc.drawPath(rect(-150, -230, 150, 80, 60), strokep(MS.INKB, 10)), cc.drawPath(rect(-150, -230, 150, 80, 60), fillp(C("#3a3e46"))), cc.drawPath(rect(-120, -200, 120, 50, 46), fillp(C("#464c56"))), cc.restore()))
    warm_ink(ch); paint_shade(ch, (0, -1), .2); L(c, "10_chair", ch)
    MS.HAND_LOG.clear()
    n = person("newbie", 560, 780, 2.15, view="front", face=1, expr="beaming", pose="cheer", rot=-8, head_rot=-8)
    big_rim(n, (0, -1), "#fff2d0", (3, 9)); big_rim(n, (-1, -.2), "#ffe6c0", (3, 7), .8); drop_shadow(c, n, 20, 26, 26, .45); L(c, "50_newbie", n)
    blush(c, n, "#ff9a8a", 80)
    def fxd(cc):
        for k in range(3): cc.drawPath(skia.Path().addArc(skia.Rect.MakeLTRB(160 - k * 40, 420 - k * 30, 960 + k * 40, 1260 + k * 30), 200 + k * 8, 50), strokep(C("#ffffff", 200), 10 - k * 2))
        gags.reaction_fx(cc, 580, 760, 2.2, "sparkles", side=1)
    L(c, "55_spin_fx", layer(fxd))
    thin_lines(.5)
    bb = layer(lambda cc: DS.bin_box(cc, 250, 1920, 2.0)); warm_ink(bb); mute(bb, .86); paint_shade(bb, (0, -1), .18); big_rim(bb, (0, -1), "#fff2d0", (3, 9), .8); L(c, "60_bin", bb)
    def post(c):
        tag_ref(c, "1 WEEK LATER", 540, 170, 84, bar="#7fd0ff")
        toast(c, 560, 330, "NEW PLAYER JOINED", "your desk: claimed", w=780, col="#7fd0ff", icon=_newbie_icon)
    return post

def _newbie_icon(c, x, y):
    c.drawCircle(x, y - 10, 30, fillp(C("#ffffff"))); c.drawCircle(x, y - 10, 30, strokep(C("#10161c"), 5))
    gags.letter(c, "+", x + 34, y + 44, 44, fill="#ffffff", edge="#10161c", ew=6, fn=gags.F_BLACK, drop=False)

# ============================================================ 5. 1 MONTH LATER: three friends chest-up laughing; YOU's untouched mug and his empty chair in the near edge
def s5(c):
    D.LIGHT[0] = (0.0, -1.0)
    backdrop(c, cafe, 540, 520, z=1.5, blur=3.0, sat=.7, dim=1.0, haze="#f4d8a8", hz=.26)
    light_behind(c, 540, 300, 760, "#ffd890", 150)
    mark_set()
    MS.HAND_LOG.clear()
    for k, (x, y, s_, f, e, pose, n, r_) in enumerate(((210, 790, 1.7, 1, "giggle", "double_over", 1, -10), (880, 770, 1.7, -1, "howl", "wipe_tear", 2, 6))):
        b = person("friend", x, y, s_, view="34", face=f, expr=e, opt=dict(n=n), pose=pose, rot=r_, head_rot=-8 * f); big_rim(b, (0, -1), "#ffe0a8", (3, 7)); L(c, "%d_friend%d" % (10 + k * 10, k), b)
        blush(c, b, "#ff8a7a", 80)
        L(c, "%d_tears%d" % (15 + k * 10, k), layer(lambda cc, x=x, y=y, s_=s_, f=f: gags.reaction_fx(cc, x, y, s_, "tear", side=f)))
    b = person("friend", 560, 700, 2.0, view="34", face=1, expr="howl", opt=dict(n=0), pose="lean_laugh", pitch=-10, rot=8, head_rot=-14); big_rim(b, (0, -1), "#ffe0a8", (3, 8)); drop_shadow(c, b, 0, 26, 26, .4); L(c, "50_friend_centre", b)
    blush(c, b, "#ff8a7a", 80)
    thin_lines(.55)
    def near(cc):
        top = rect(-100, 1330, 1180, 1980, 0); cc.drawPath(top, fillp(C("#8a5a34"))); cc.drawPath(smooth([(-100, 1330), (1180, 1330)], False), strokep(MS.INKB, 10)); cc.drawRect(skia.Rect.MakeLTRB(-100, 1340, 1180, 1370), fillp(C("#b07a48")))
        for k in range(5): cc.drawLine(-100, 1420 + k * 110 + k * k * 12, 1180, 1400 + k * 118 + k * k * 12, strokep(C("#6e4428"), 5))
        cc.drawPath(oval(330, 1590, 170, 34), fillp(C("#2a160e", 120)))
        DL.mug_prop(cc, 330, 1460, 2.0, col="#f4f1ea", band=MUSTARD)
        cc.drawPath(oval(740, 1420, 170, 40), fillp(C("#2a160e", 110))); cc.drawPath(oval(740, 1405, 160, 38), fillp(C("#f4f1ea"))); cc.drawPath(oval(740, 1405, 160, 38), strokep(MS.INKB, 6))
        cr = smooth([(640, 1400), (680, 1350), (740, 1335), (800, 1350), (840, 1400), (740, 1412)], k=.2); cc.drawPath(cr, fillp(C("#d99a4a"))); cc.drawPath(cr, strokep(MS.INKB, 6))
        for xx in (700, 740, 780): cc.drawLine(xx, 1345, xx + 10, 1405, strokep(C("#a8642a"), 5))
        cc.save(); cc.translate(420, 260); DS_chair(cc); cc.restore()
    nb = layer(near); warm_ink(nb); mute(nb, .84); paint_shade(nb, (0, -1), .2); L(c, "60_table_mug_chair", nb)
    def post(c): tag_ref(c, "1 MONTH LATER", 540, 170, 84, bar="#ff8ac0")
    return post

def DS_chair(c):
    """the empty bentwood chair back, big, in the near right edge"""
    ch = smooth([(150, 1960), (130, 1560), (200, 1470), (540, 1450), (860, 1480), (920, 1560), (900, 1960)], k=.12)
    inner = smooth([(230, 1960), (220, 1600), (270, 1540), (540, 1525), (790, 1550), (830, 1610), (820, 1960)], k=.12)
    rail = minus(ch, inner); wd, wdd = "#8a5a36", "#5e3a22"
    c.drawPath(rail, strokep(MS.INKB, 12)); c.drawPath(rail, fillp(C(wd))); c.save(); c.clipPath(rail, doAntiAlias=True); c.drawPath(moved(rail, 0, 22), fillp(C(wdd))); c.restore()
    for xx in (380, 540, 700): sp = rect(xx - 18, 1520, xx + 18, 1960, 8); c.drawPath(sp, strokep(MS.INKB, 10)); c.drawPath(sp, fillp(C(wd))); c.drawRect(skia.Rect.MakeLTRB(xx + 4, 1520, xx + 18, 1960), fillp(C(wdd)))
    c.drawPath(rail, strokep(MS.INKB, 7)); c.drawPath(smooth([(200, 1478), (540, 1458), (860, 1488)], False), strokep(C("#ffd890", 230), 7))

# ============================================================ 6. over his shoulder at the mirror: his face in the glass under the dread shade, the jacket held up, staring faces around it
def s6(c):
    D.LIGHT[0] = (0.8, -0.6)
    backdrop(c, bedroom, 700, 700, z=1.5, blur=3.2, sat=.62, dim=.95, haze="#d8dce4", hz=.24)
    mark_set()
    MX0, MY0, MX1, MY1 = 300, 130, 1050, 1500
    def mirror(cc):
        fr = rect(MX0, MY0, MX1, MY1, 40); cc.drawPath(fr, strokep(MS.INKB, 46)); cc.drawPath(fr, strokep(C("#b88a58"), 30))
        cc.drawRect(skia.Rect.MakeLTRB(MX0 + 18, MY0 + 18, MX1 - 18, MY1 - 18), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, MY0), (0, MY1)], [C("#6a7880"), C("#6e5446")])))
        glow(cc, 900, 500, 500, "#ffd9a0", 110)
    L(c, "10_mirror", layer(mirror))
    gl = rect(MX0 + 18, MY0 + 18, MX1 - 18, MY1 - 18, 26)
    for k, (gx, gy, gs, e) in enumerate(((430, 330, 1.0, "smug"), (960, 300, .95, "scoff"), (420, 980, .95, "judge"), (980, 1000, 1.0, "smug"))):
        gh = person("crowd", gx, gy, gs, view="34", face=1 if gx < 700 else -1, expr=e, opt=dict(n=k + 2), pose="hug_self", rot=6 * (1 if gx < 700 else -1)); darken(gh, .8, (70, 90, 120))
        gh = layer(lambda cc, gh=gh: (cc.clipPath(gl, doAntiAlias=True), put(cc, gh, .42))); L(c, "20_ghost%d" % k, gh)
    MS.HAND_LOG.clear()
    r = person("you", 690, 560, 1.85, view="34", face=-1, expr="dread", pose="hold_jacket", head_rot=6, pitch=4)
    gloom(r, .6, 7, .3); MS.HAND_LOG.clear()
    thin_lines(.5)
    jk = layer(lambda cc: DS.jacket_prop(cc, 690, 745, 1.6, hanger=False)); warm_ink(jk); mute(jk, .92); paint_shade(jk, (.8, -.6), .14)
    hl = layer(lambda cc: [MS.draw_hand(cc, 690 + sx * 190, 850, sx * 20, "grip", flip=sx < 0, scale=1.35) for sx in (-1, 1)]); warm_ink(hl)
    refl = layer(lambda cc: (cc.clipPath(gl, doAntiAlias=True), put(cc, r), put(cc, jk), put(cc, hl), gags.reaction_fx(cc, 690, 560, 1.85, "drops", side=-1), cc.drawPath(poly([(MX0, MY0 + 320), (MX0 + 260, MY0), (MX0 + 360, MY0), (MX0, MY0 + 480)]), fillp(C("#ffffff", 34)))))
    L(c, "30_reflection", refl); c.drawPath(gl, strokep(MS.INKB, 6))
    wash("#8a9cc0", .3, keep=(690, 600, 420))                              # cold, doubtful blue-grey; his reflected face stays the brightest thing
    me = person("you", 250, 1380, 2.45, view="back", face=1, expr="hesitant", pose="stand", shade=.26); darken(me, .78, (40, 26, 30)); big_rim(me, (1, -.4), "#ffd9a0", (3, 9)); drop_shadow(c, me, 30, 10, 30, .4); L(c, "50_you_back", me)
    MS.HAND_LOG.clear()

# ============================================================ 7. the payoff: low angle, waist-up, walking tall in the jacket, the sun bursting behind his head
def s7(c):
    D.LIGHT[0] = (0.0, -1.0)
    backdrop(c, street, 540, 640, z=1.35, blur=2.6, sat=.74, dim=1.0, haze="#ffe2c0", hz=.26)
    light_behind(c, 560, 520, 820, "#ffd890", 200, rays=18, ray_a=30)
    c.drawCircle(560, 560, 330, fillp(C("#fff2cc"))); glow(c, 560, 520, 360, "#ffffff", 160)
    mark_set()
    for k, (x, y, s_, f, n) in enumerate(((150, 1080, .8, 1, 0), (950, 1060, .8, -1, 1))):
        w = person("walker", x, y, s_, view="34", face=f, opt=dict(n=n), pose="phone_look", hold=phone(dy=-40), expr="bored", eyes="down"); darken(w, .8, (60, 40, 60)); big_rim(w, (-f, -.4), "#ffd9a0", (3, 8)); L(c, "10_walker%d" % k, w)
    MS.HAND_LOG.clear()
    h = person("you", 540, 760, 2.45, view="34", face=1, expr="cocky", pose="flick", opt=dict(jacket=True), pitch=6, rot=-5, head_rot=-6, sat=.9)
    big_rim(h, (1, -.4), "#ffe8b0", (3, 10)); big_rim(h, (-1, -.4), "#ffd08a", (3, 9)); big_rim(h, (0, -1), "#fff4d8", (3, 9))
    put(c, outer_glow(h, "#ffd890", 40, .45)); L(c, "50_you", h)
    L(c, "55_sparkles", layer(lambda cc: gags.reaction_fx(cc, 540, 760, 2.45, "sparkles", side=1)))
    wash("#ffd8a0", .12)

FRAMES = {1: ("c1", s1), 2: ("c2", s2), 3: ("c3", s3), 4: ("c4", s4), 5: ("c5", s5), 6: ("c6", s6), 7: ("c7", s7)}
def contact_sheet():
    ims = [cv2.imread(os.path.join(OUT, "s%d.png" % k)) for k in range(1, 8)]
    g, w, h = 20, 360, 640; S_ = np.full((2 * h + 3 * g, 4 * w + 5 * g, 3), 28, np.uint8)
    for k, im in enumerate(ims):
        r_, c_ = (0, k) if k < 4 else (1, k - 4); x = g + c_ * (w + g) + (0 if k < 4 else (w + g) // 2); y = g + r_ * (h + g)
        S_[y:y + h, x:x + w] = cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)
        cv2.putText(S_, "s%d" % (k + 1), (x + 10, y + 36), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 255, 255), 2, cv2.LINE_AA)
    cv2.imwrite(os.path.join(OUT, "sheet.jpg"), S_, [cv2.IMWRITE_JPEG_QUALITY, 92])

COMPARE = ((3, "IQSpWEA1BL4_4.png"), (1, "2IoM5KZNTvQ_2.png"), (7, "gnhlnzT18s8_1.png"))
def compare():
    """ours beside a reference frame, three pairs, at phone size"""
    g, w, h = 20, 420, 746; S_ = np.full((h + 2 * g + 40, 6 * w + 7 * g, 3), 28, np.uint8)
    for k, (ours, ref) in enumerate(COMPARE):
        for j, (im, lab) in enumerate(((cv2.imread(os.path.join(OUT, "s%d.png" % ours)), "ours s%d" % ours), (cv2.imread(os.path.join(REF, ref)), "reference"))):
            x = g + (2 * k + j) * (w + g); S_[g + 40:g + 40 + h, x:x + w] = cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)
            cv2.putText(S_, lab, (x + 6, g + 30), cv2.FONT_HERSHEY_SIMPLEX, .9, (255, 255, 255), 2, cv2.LINE_AA)
    cv2.imwrite(os.path.join(OUT, "compare.jpg"), S_, [cv2.IMWRITE_JPEG_QUALITY, 92])

if __name__ == "__main__":
    args = sys.argv[1:] or [str(k) for k in sorted(FRAMES) if k] + ["sheet", "compare"]
    for a in args:
        if a == "sheet": contact_sheet(); print("sheet"); continue
        if a == "compare": compare(); print("compare"); continue
        sid, fn = FRAMES[int(a)]; MS.HAND_LOG.clear(); img = render(sid, fn); hands_report("s" + a); cv2.imwrite(os.path.join(OUT, "s%s.png" % a), img); print("s" + a)
