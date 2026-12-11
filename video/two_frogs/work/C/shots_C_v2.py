"""shots_C.py - Artist C: two_frogs shots 1-3 (the fall in the forest), 30-38 (the rim after the escape, the reveal, the memory),
42-47 (the moral with people at dawn). The end card is the renderer default (scenelib.end_card).

Every drawing (state) of a shot is painted once with depthlight Planes (cast_C; the frogs from frogs_cast, Artist A, read only),
finished with the light pass and the shot's ONE fixed grade (measured on its first job), kept in build/cache_C/. Per frame a shot
only places kept images inside the camera (scenelib.camera). Swaps follow beats_full.json: drawing -> drawing_b with blend
(blend >= .5: drawing_b is on screen); without a beats entry, the shot list's beat frames.
Order per shot: plate -> moving sprites -> near figures."""
import sys, os, math, json
import numpy as np, cv2, skia
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_C as C
from cast_C import K, D, Plane, form, ellipse, spline, poly, rast, mix, INK, Mask

W, H = 1080, 1920

# ---------------------------------------------------------------------------------------------- helpers
import contextlib
DRIFT_R, DRIFT_P = 12.0, 120.0      # a slow circular drift (0.63 px a frame, constant): held states must not read as still frames

@contextlib.contextmanager
def cam(c, st, drift=True, r=DRIFT_R):
    """scenelib.camera plus the drift: the picture over-scanned 3 % and moved on a 12 px circle (lesson MOT-B1)"""
    import scenelib as L
    with L.camera(c, st):
        if drift:
            lf = float(st.get("lf", 0) or 0); a = 2 * math.pi * lf / DRIFT_P + int(st.get("f0", 0) or 0) * .7
            k = 1 + 2.6 * r / W
            c.save(); c.translate(W / 2 + r * math.cos(a), H / 2 + r * math.sin(a)); c.scale(k, k); c.translate(-W / 2, -H / 2)
        try:
            yield
        finally:
            if drift: c.restore()

def beat_frame(st, n, default):
    try:
        b = st["shot"].get("beats", [])
        return int(b[n]["frame"]) if n < len(b) else default
    except Exception:
        return default

def cur(st, actor):
    """the drawing on screen for an actor: drawing_b once blend >= .5 (genius lesson), else drawing"""
    a = (st.get("actors") or {}).get(actor) or {}
    d, db = a.get("drawing"), a.get("drawing_b")
    if db and float(a.get("blend") or 0.0) >= .5: return str(db)
    return None if d is None else str(d)

def blend_to(st, actor, name):
    """0..1: how far the actor has blended to drawing `name` (1 once it is the current drawing); None when not named"""
    a = (st.get("actors") or {}).get(actor) or {}
    d, db = str(a.get("drawing") or ""), str(a.get("drawing_b") or "")
    bl = max(0.0, min(1.0, float(a.get("blend") or 0.0)))
    if d == name and (not db or db == name): return 1.0
    if db == name: return bl
    if d == name: return 1.0 if not db or db == name else 1.0 - bl
    return None

def swapped(st, actor, name, frame, f, others=()):
    """True while `name` (or a drawing in `others`) is the drawing on screen (beats: drawing_b once blend >= .5);
    the shot-list frame when the beats do not cover this actor"""
    d = cur(st, actor)
    if st.get("beats") and d is not None: return d == name or d in others
    return f >= frame

def chan(st, actor, ch, default=None):
    a = (st.get("actors") or {}).get(actor) or {}
    v = a.get(ch); return default if v is None else float(v)

def blink_on(st, actor):
    a = (st.get("actors") or {}).get(actor) or {}
    return bool(a.get("blink"))

def ease_io(t):
    t = min(1.0, max(0.0, t)); return t * t * (3 - 2 * t)
def ease_out(t):
    t = min(1.0, max(0.0, t)); return 1 - (1 - t) ** 3
def ease_in(t):
    t = min(1.0, max(0.0, t)); return t * t
def prog(f, start, n, fn=ease_io):
    return fn((f - start) / float(n))
def breath(f, amp=3.0, period=90.0, ph=0.0):
    return amp * math.sin(2 * math.pi * (f / period) + ph)
def blink_at(f, starts, n=3):
    return any(s <= f < s + n for s in starts)

def sprite_states(name, builder, jobs, deps, v=1, median=34.0):
    """jobs: [(kwargs, {name: 'full' | plane_tag})]: one finished picture per job; sprites cut from it by the plane's alpha.
    The grade is measured on the FIRST job and fixed for the rest (one grade per shot). builder returns
    (layers, light, occl, planes[, sat_alpha])."""
    def make():
        out = {}; prm = None
        for kw, ex in jobs:
            res = builder(**kw); ly, Lp, oc, planes = res[:4]; sa = res[4] if len(res) > 4 else None
            img, p2 = C.finish2(ly, Lp, prm, median=median, occl=oc, sat_a=sa)
            if prm is None: prm = p2
            for nm, spec in ex.items():
                if spec == "full": out[nm] = C.rgba8(img)
                else: out[nm] = C.sprite_of(img, planes[spec].a, pad=3)
        return out
    return C.kept(name, make, deps=deps, v=v)

_MEMO = {}
def _memo(k, fn):
    if k not in _MEMO: _MEMO[k] = fn()
    return _MEMO[k]

def motes(c, f, box, n=26, seed=0, col=(1, .93, .8), r=2.6, speed=.35, alpha=.55):
    """dust drifting in the light, drawn live per frame (holds must live)"""
    r_ = np.random.default_rng(seed); x0, y0, x1, y1 = box
    p = skia.Paint(AntiAlias=True, Color=skia.Color4f(col[0], col[1], col[2], alpha), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 1.2))
    for _ in range(n):
        x, y = r_.uniform(x0, x1), r_.uniform(y0, y1); ph = r_.uniform(0, 6.28); sp = r_.uniform(.5, 1.5) * speed
        xx = x + math.sin(f * .02 * sp + ph) * 30 + f * sp * .3; yy = y - f * sp * .5 + math.cos(f * .017 + ph) * 12
        xx = x0 + (xx - x0) % (x1 - x0); yy = y0 + (yy - y0) % (y1 - y0)
        c.drawCircle(xx, yy, r * r_.uniform(.6, 1.3), p)


def cool_tint(p, y0, col, k=1.0):
    """the dawn's blue-violet ambient on clothes below y0 (faces stay white): multiply, ramping in over 200 px"""
    ramp = np.clip((np.arange(H, dtype=np.float32) - y0) / 200.0, 0, 1)[:, None, None] * k
    c = np.array(col, np.float32)
    p.rgb = p.rgb * (1 - ramp + ramp * c)

# ============================================================================================== SHOT 42
# worm's-eye from the pit floor beside the climber: three faces lean over the rim of her pit at dawn
S42_RIM = (540, 500, 420, 340)
S42_L, S42_RD, S42_RIM_C = (0, -.55, .8), (0, -1, 0), "#e8ecff"
# who: (head x, y, r, roll, yaw, pitch, entering-from vector)
S42_POS = dict(man=(556, 330, 140, 0, 4, -14), woman=(300, 440, 124, -42, 18, -12), grey=(800, 452, 122, 44, -16, -12))
S42_MAN, S42_PAIR = 4157, 4195

def _s42_person(p, who, face="certain"):
    x, y, r, roll, yaw, pitch = S42_POS[who]
    L, rd, rimc = S42_L, S42_RD, S42_RIM_C
    q = Plane()
    sp = dict(man=dict(eyes="open", lid=.42, brows="calm", mouth="flat", look=(0, .55), mouth_lat=-32),
              woman=dict(eyes="open", lid=.25, brows="sad", mouth="flat", look=(.1, .6), mouth_lat=-32),
              grey=dict(eyes="open", lid=.45, brows="calm", mouth="flat", look=(-.1, .6), mouth_lat=-32))[who]
    # shoulders behind the head (the body lies on the grass beyond the rim: only the shoulder line shows past the lip)
    col, shd = C.CLOTH[who]
    form(q, ellipse(x, y - r * 1.05, r * 1.55, r * .75), col, light=L, shade=shd, core=.1, grad=.8, rim=rimc, rim_dir=rd, rim_px=10, ink=11, R=120)
    if who == "grey":
        form(q, spline([(x - r * .8, y - r * .5), (x, y - r * .2), (x + r * .8, y - r * .5), (x + r * .6, y - r * .9), (x - r * .6, y - r * .9)], t=.7),
             C.SCARF, light=L, shade=C.SCARF_SH, core=.1, ink=8, R=30)
    C.HEADS[who](q, x, y, r, yaw, pitch, sp, L, rd, ink=12, rimc=rimc)
    # both ball hands on the lip beside the head, the sleeves running back over the edge
    for sg in (-1, 1):
        hx_, hy_ = x + sg * r * 1.32, y - r * .05
        K.arm(q, (x + sg * r * 1.55, y - r * 1.25), (hx_, hy_), col, L, r * .3, rim=rimc, rim_dir=rd, ink=11, bend=.1 * sg)
    D.silhouette_rim(q, (0, -1), rimc, width=9, k=.6)
    C.rolled(q, x, y, roll)
    p.rgb = q.rgb + p.rgb * (1 - q.a[..., None]); p.a = q.a + p.a * (1 - q.a)
    return q

def _s42_climber(p, eyes="open"):
    L, rd, rimc = (.35, -.7, .6), (0, -1, 0), "#dfe6ff"
    x, y, r = 770, 1050, 196
    sp = dict(eyes=eyes, lid=.34, brows="sad", mouth="flat", look=(-.25, -.85), mouth_lat=-30, mouth_w=.8)
    C.dressed(p, "climber", x, y, r, -32, -16, sp, L, rd, rimc, ink=13, bottom=6.5)
    D.silhouette_rim(p, (0, -1), rimc, width=12, k=.55)
    cool_tint(p, y + r * .8, (.5, .56, .82))

def _s42_build(who=("man", "woman", "grey"), wall_on=True, climber=True, eyes="open"):
    sky, ppl, wall, cl = Plane(), Plane(), Plane(), Plane()
    cx, cy, rx, ry = S42_RIM
    planes = {}
    out = C.pit_from_floor(sky, wall, cx, cy, rx, ry, S42_L, S42_RD, S42_RIM_C, seed=42)
    for w in who: planes[w] = _s42_person(ppl, w)
    if climber: _s42_climber(cl, eyes)
    planes.update(wall=wall, cl=cl, ppl=ppl)
    layers = [(sky, {})]
    layers.append((ppl, dict(blur=.6)))
    if wall_on: layers.append((wall, {}))
    if climber: layers.append((cl, {}))
    occl = np.clip(ppl.a + wall.a, 0, 1)
    Lp = dict(sun=(cx, cy - 200), glow=[(cx, cy - 160, 420, (1, .88, .8), .22, 1.6)],
              rays=dict(mask=(1 - wall.a) * (1 - ppl.a), k=.25, length=.5, src=(cx, cy - 120), tint=(1, .92, .86)),
              haze=[(150, 900, "#d8d0e8", .07)], bloom=(.8, .3, (1, .92, .9)), vig=.16, vig_col=(.1, .09, .14), sat=.9)
    return layers, Lp, occl, planes, ppl.a

def _s42_states():
    jobs = [(dict(), {"full": "full"}),
            (dict(who=(), climber=False, wall_on=False), {"sky": "full"}),
            (dict(climber=False, wall_on=False), {"man": "man", "woman": "woman", "grey": "grey"}),
            (dict(who=(), climber=False), {"wall": "wall"}),
            (dict(who=()), {"cl": "cl"}),
            (dict(who=(), eyes="closed"), {"cl_blink": "cl"})]
    return sprite_states("s42", _s42_build, jobs, deps=(_s42_build, _s42_person, _s42_climber, C.pit_from_floor, C.dressed, C.climber_head), v=1)

S42_LEAN = dict(man=4149, woman=4184, grey=4188)      # beats.md: the lean-overs (the timeline holds 'lean' stepped: eased here)

def _enter(st, f, actor, frame, n=12):
    """0..1 lean-over progress over the beats' window (12 f), eased"""
    return prog(f, S42_LEAN.get(actor, frame) if st.get("beats") else frame, n)

def shot42(c, f, st):
    S = _s42_states(); cx, cy = S42_RIM[:2]
    with cam(c, st):
        C.put(c, S["sky"])
        for who, fr in (("man", S42_MAN), ("woman", S42_PAIR), ("grey", S42_PAIR)):
            t = _enter(st, f, who, fr)
            if t <= 0: continue
            x, y = S42_POS[who][:2]; d = math.hypot(x - cx, y - cy) or 1
            k = (1 - t) * S42_POS[who][2] * 2.6
            C.put(c, S[who], dx=(x - cx) / d * k, dy=(y - cy) / d * k + (0 if who != "man" else 0))
        C.put(c, S["wall"])
        bl = blink_on(st, "climber") or (not st.get("beats") and blink_at(f, (4130, 4228)))
        C.put(c, S["cl_blink" if bl else "cl"], dy=breath(f, 2.5, 110))
    motes(c, f, (200, 200, 880, 800), n=18, seed=42, col=(1, .97, .95), alpha=.4)


# ============================================================================================== SHOT 43
# low close from just below the rim: the big man lies at the edge, chin on his crossed forearms; 'too deep', slowly
S43_SAY = 4314
S43_L, S43_RD, S43_RIMC = (.2, -.45, .85), (0, -1, 0), "#eef0ff"

def _s43_build(mouth="flat", lid=.55, eyes="open", brows="calm"):
    L, rd, rimc = S43_L, S43_RD, S43_RIMC
    sky, fig, wall = Plane(), Plane(), Plane()
    C.dawn_sky(sky, poly([(-60, -60), (1140, -60), (1140, 1200), (-60, 1200)]), (0, 0), (0, 1100), seed=43)
    sky.flat(ellipse(540, 980, 700, 260), "#fff0e0", alpha=.35, blur=90)
    # far rim of the pit across, soft, behind him (grass bank + far trees as a low violet band)
    sky.flat(poly([(-60, 930), (1140, 900), (1140, 1200), (-60, 1200)]), "#7a7890", alpha=.9, blur=6)
    for k in range(9):
        x = -40 + k * 140
        sky.flat(ellipse(x, 900 - (k % 3) * 18, 110, 70), "#8a86a0", alpha=.85, blur=5)
    hx, hy, r = 520, 680, 272
    # the shoulders: a wide hump behind the head (his body lies on the grass, going away from us)
    form(fig, spline([(hx - r * 1.75, hy + r * 1.1), (hx - r * 1.5, hy + r * .2), (hx - r * .8, hy - r * .25), (hx + r * .8, hy - r * .25),
                      (hx + r * 1.55, hy + r * .2), (hx + r * 1.8, hy + r * 1.1)], t=.8), C.MAN_KNIT, light=L, shade=C.MAN_KNIT_SH, core=.08, grad=.8,
         rim=rimc, rim_dir=rd, rim_px=12, ink=13, R=200)
    hm = rast(spline([(hx - r * 1.75, hy + r * 1.1), (hx - r * 1.5, hy + r * .2), (hx - r * .8, hy - r * .25), (hx + r * .8, hy - r * .25),
                      (hx + r * 1.55, hy + r * .2), (hx + r * 1.8, hy + r * 1.1)], t=.8)).full()
    K.knit(fig, hm, (int(hx - 2 * r), int(hy - r * .3), int(hx + 2 * r), int(hy + r * 1.2)), C.MAN_KNIT_SH, step=40, a=.35)
    sp = dict(eyes=eyes, lid=lid, brows=brows, mouth=mouth, look=(-.15, .75), mouth_lat=-34, mouth_w=1.0)
    C.man_head(fig, hx, hy, r, 22, -6, sp, L, rd, ink=14, rimc=rimc, jowls=False, cap=True)
    # crossed forearms under the chin, IN FRONT of it: two fat sleeve tubes in a shallow X, a ball hand resting on each
    ay = hy + r * .98
    fig.multiply(ellipse(hx + 10, ay - 30, r * .85, r * .22), (.62, .56, .62), alpha=.7, blur=16)
    arms = [((hx - r * 1.7, ay + 80), (hx + r * 1.05, ay + 10)), ((hx + r * 1.7, ay + 70), (hx - r * 1.05, ay + 20))]
    for (a0, a1) in arms:
        tube = D.taper_poly([a0, ((a0[0] + a1[0]) / 2, (a0[1] + a1[1]) / 2 - 10), a1], r * .55, r * .46, taper=(0, .3))
        m_ = form(fig, tube, C.MAN_KNIT, light=L, shade=C.MAN_KNIT_SH, core=.1, grad=.8, rim=rimc, rim_dir=rd, rim_px=8, ink=13, R=60).full()
        K.knit(fig, m_, (int(min(a0[0], a1[0])), int(ay - 60), int(max(a0[0], a1[0])), int(ay + 140)), C.MAN_KNIT_SH, step=34, a=.3)
        C.ball_hand(fig, a1[0] + (22 if a1[0] > hx else -22), a1[1] - 8, r * .26, L, rd, rimc, ink=12)
    D.silhouette_rim(fig, (0, -1), rimc, width=12, k=.6)
    # the rim: grass lip and the earth wall falling below
    lip = [(x, 1015 + 18 * math.sin(x / 90) + 10 * math.sin(x / 37)) for x in np.linspace(-60, 1140, 30)]
    wm = C.earth_wall(wall, (-60, 1000, 1140, 1980), seed=43, scale=1.1, top_col="#8a7a60", bot_col="#3a3c58")
    lipm = rast(poly(lip + [(1140, 1980), (-60, 1980)])).full()
    wall.a *= lipm; wall.rgb *= lipm[..., None]
    wall.stroke(lip, 34, 34, "#4e6640", taper=(0, 0))
    C.grass_fringe(wall, lip, L, rd, rimc, h=50, n=110, seed=43, col="#5a7048")
    wall.ink(poly(lip + [(1140, 1980), (-60, 1980)]), 6, (.16, .14, .2), alpha=.6)
    occl = np.clip(fig.a + wall.a, 0, 1)
    Lp = dict(sun=(540, 900), glow=[(540, 940, 520, (1, .88, .8), .3, 1.5)],
              rays=dict(mask=(1 - occl), k=.2, length=.4, src=(540, 940), tint=(1, .9, .82)),
              haze=[(700, 1100, "#e0d4e4", .08)], bloom=(.8, .3, (1, .92, .9)), vig=.18, vig_col=(.1, .09, .14), sat=.9, gmax=1.25)
    return [(sky, dict(blur=2)), (fig, {}), (wall, {})], Lp, occl, dict(fig=fig), fig.a

def _s43_states():
    jobs = [(dict(), {"rest": "full"}), (dict(eyes="closed"), {"blink": "full"}), (dict(mouth="o", lid=.6), {"say_o": "full"}),
            (dict(mouth="talk", lid=.62), {"say_t": "full"}), (dict(mouth="smirk", lid=.68, brows="smug"), {"after": "full"})]
    return sprite_states("s43", _s43_build, jobs, deps=(_s43_build, C.man_head, C.flat_cap, C.earth_wall), v=4, median=40)

S43_DEEP = 4322         # 'DEEP': the head heavier, the smug, bored smirk from here on

def shot43(c, f, st):
    S = _s43_states()
    m = ((st.get("actors") or {}).get("man") or {}).get("mouth")
    if not st.get("beats"): m = "talk" if (4265 <= f < 4330 and (f // 8) % 2 == 0) else None
    late = f >= S43_DEEP
    if m in ("talk", "open"): key = "say_t"
    elif m == "o": key = "say_o"
    else: key = "after" if late else "rest"
    if blink_on(st, "man") and key == "rest": key = "blink"
    with cam(c, st):
        C.put(c, S[key])
    motes(c, f, (80, 200, 1000, 900), n=16, seed=43, col=(1, .97, .95), alpha=.35)


# ============================================================================================== SHOT 44
# eye level along the rim in depth: the woman near (pity tilt), the grey man further along (eyes shut, the slow shake)
S44_SHAKE = 4422
S44_L, S44_RD, S44_RIMC = (.25, -.45, .85), (.2, -1, 0), "#eef0ff"

def _s44_place():
    bg = Plane()
    C.dawn_sky(bg, poly([(-60, -60), (1140, -60), (1140, 1100), (-60, 1100)]), (0, 0), (0, 960), seed=44)
    bg.flat(ellipse(760, 880, 640, 200), "#fff0e0", alpha=.4, blur=80)
    for k in range(12):        # the far tree line, low and violet
        x = -60 + k * 105
        bg.flat(ellipse(x, 860 - (k * 37 % 3) * 22, 95, 110), "#8e88a6", alpha=.9, blur=4)
    gr = poly([(-60, 900), (1140, 880), (1140, 1980), (-60, 1980)])
    gm = bg.grad(gr, [(0, "#8a9478"), (.3, "#6a7a58"), (1, "#3a4a38")], (0, 880), (0, 1900)).full()
    r_ = np.random.default_rng(44)
    for _ in range(500):
        x, y = r_.uniform(-40, 1120), r_.uniform(900, 1950); h = 6 + (y - 880) * .06
        bg.stroke([(x, y), (x + r_.uniform(-4, 4), y - h)], 2 + h * .08, 1, mix("#3a4a30", "#a8b888", r_.uniform(0, .7)), alpha=.8, clip=gm, taper=(0, .9))
    # the pit's mouth: a dark opening in the grass, lower right, its far wall lit pale at the top
    mouth = spline([(380, 1120), (700, 1040), (1100, 1050), (1200, 1250), (1200, 1700), (900, 1750), (560, 1560), (360, 1300)], t=.8)
    bg.grad(mouth, [(0, "#7a7088"), (.25, "#4e4c68"), (1, "#2e3048")], (0, 1040), (0, 1700))
    mm = rast(mouth).full()
    C.earth_tex(bg, mm, (360, 1040, 1200, 1300), seed=44, scale=.8, strata=[[(380, 1100 + k * 40), (1150, 1070 + k * 40)] for k in range(5)], roots=6, stones=20, cool=.5)
    bg.multiply(poly([(300, 1250), (1200, 1250), (1200, 1800), (300, 1800)]), (.6, .6, .75), alpha=.8, blur=60, clip=mm)
    C.grass_fringe(bg, [(380, 1120), (700, 1040), (1100, 1050)], None, None, None, h=40, n=60, seed=45, col="#4e6640")
    bg.ink(mouth, 6, (.16, .14, .2), alpha=.7)
    return bg

def _s44_build(grey_yaw=-26, grey_eyes="closed"):
    L, rd, rimc = S44_L, S44_RD, S44_RIMC
    bg = _memo("s44bg", _s44_place)
    far, near = Plane(), Plane()
    # the grey man further along the rim (right), standing at the far edge of the mouth: chest-up above the grass bank
    gx, gy, gr = 790, 650, 126
    C.dressed(far, "grey", gx, gy, gr, grey_yaw, 4, dict(eyes=grey_eyes, lid=.5, brows="sad", mouth="flat", mouth_lat=-32), L, rd, rimc, ink=10, bottom=3.4)
    D.silhouette_rim(far, (.2, -1), rimc, width=8, k=.55)
    bank = poly([(560, 1060), (1140, 1040), (1140, 1200), (560, 1200)])
    far.a *= (1 - rast(spline([(540, 1180), (700, 1032), (1100, 1044), (1180, 1180)], closed=True, t=.6)).full() * 0)
    # the woman near left, kneeling at the edge: head tilted in pity, looking down into the pit, one ball hand at her chest
    wx, wy, wr = 330, 760, 200
    q = Plane()
    C.dressed(q, "woman", wx, wy, wr, 26, 10, dict(eyes="open", lid=.3, brows="sad", mouth="frown", look=(.35, .7), mouth_lat=-32, mouth_w=.7), L, rd, rimc, ink=13, bottom=6.5, head=False)
    hq = Plane()
    C.woman_head(hq, wx, wy, wr, 26, 10, dict(eyes="open", lid=.3, brows="sad", mouth="frown", look=(.35, .7), mouth_lat=-32, mouth_w=.7), L, rd, ink=13, rimc=rimc)
    C.rolled(hq, wx, wy + wr * .8, 16)
    q.rgb = hq.rgb + q.rgb * (1 - hq.a[..., None]); q.a = hq.a + q.a * (1 - hq.a)
    cool_tint(q, wy + wr * 1.6, (.72, .74, .9))
    D.silhouette_rim(q, (.2, -1), rimc, width=11, k=.6)
    near.rgb, near.a = q.rgb, q.a
    occl = np.clip(far.a + near.a, 0, 1)
    Lp = dict(sun=(760, 860), glow=[(760, 860, 520, (1, .86, .76), .32, 1.5)],
              rays=dict(mask=(1 - occl) * (np.arange(H)[:, None] < 900), k=.22, length=.45, src=(760, 860), tint=(1, .9, .8)),
              haze=[(700, 1000, "#e8d8e4", .1)], bloom=(.8, .3, (1, .92, .9)), vig=.18, vig_col=(.1, .09, .14), sat=.9, gmax=1.3)
    return [(bg, dict(blur=1.5)), (far, dict(blur=1.2)), (near, {})], Lp, occl, dict(far=far, near=near), np.clip(near.a + far.a, 0, 1)

def _s44_states():
    jobs = [(dict(), {"full": "full"}), (dict(grey_yaw=-46), {"gl": "far"}), (dict(grey_yaw=-6), {"gr": "far"}), (dict(grey_yaw=-26), {"gm": "far"}),
            (dict(grey_eyes="open"), {"go": "far"})]
    return sprite_states("s44", _s44_build, jobs, deps=(_s44_build, _s44_place, C.dressed, C.woman_head, C.grey_head), v=1, median=46)

def shot44(c, f, st):
    S = _s44_states()
    shake = swapped(st, "grey", "shake_head", S44_SHAKE, f)
    with cam(c, st):
        C.put(c, S["full"])
        if shake:
            yw = chan(st, "grey", "head.yaw", None)
            if yw is None:
                k = (f - S44_SHAKE) // 12; yw = (-1, 1, -1, 0)[k] if 0 <= k < 4 else 0
            C.put(c, S["gl" if yw < -.4 else "gr" if yw > .4 else "gm"])
    motes(c, f, (500, 300, 1040, 950), n=14, seed=44, col=(1, .97, .95), alpha=.35)


# ============================================================================================== SHOT 45
# low profile close at the wall: she looks away from the voices at the rim, down to the wall, and puts both hands on it
S45_EYES, S45_HANDS = 4512, 4579
S45_L, S45_RD, S45_RIMC = (-.35, -.5, .75), (.1, -1, 0), "#ffd8a8"

def _s45_place(mouths=0):
    bg = Plane()
    C.dawn_sky(bg, poly([(-60, -60), (1140, -60), (1140, 420), (-60, 420)]), (0, 0), (0, 400), seed=45, warm=.6)
    bg.flat(ellipse(200, 380, 500, 120), "#ffe0b0", alpha=.55, blur=60)
    # the three at the rim, soft shapes against the sky (mouths moving), over the far lip
    C.soft_heads(bg, [("man", 470, 270, 74, ("talk", "flat")[mouths]), ("woman", 640, 300, 64, ("flat", "talk")[mouths]), ("grey", 800, 290, 62, ("talk", "flat")[mouths])],
                 (0, -.3, .9), (0, -1, 0), "#ffe8c8")
    # the far wall behind her (across the pit), cool, receding
    far = poly([(-60, 360), (1140, 330), (1140, 1980), (-60, 1980)])
    wm = C.earth_wall(bg, (-60, 340, 1140, 1980), seed=451, scale=1.0, top_col="#8a7a66", bot_col="#2e3050")
    lip = [(x, 360 - 30 * (x / 1080) + 8 * math.sin(x / 45)) for x in np.linspace(-60, 1140, 26)]
    bg.stroke(lip, 22, 22, "#4e6640", taper=(0, 0))
    C.grass_fringe(bg, lip, None, None, None, h=30, n=80, seed=452, col="#4e6640")
    # the first line of sunrise along the top of the far wall
    bg.add(poly([(-60, 380), (1140, 350), (1140, 470), (-60, 520)]), "#ffb860", alpha=.55, blur=30)
    return bg

def _s45_build(pose="up", mouths=0):
    L, rd, rimc = S45_L, S45_RD, S45_RIMC
    bg = _place_cache("s45bg%d" % mouths, lambda: _s45_place(mouths))
    wall, fig = Plane(), Plane()
    # the near wall she faces, on the left: a big earth face running toward the lens, its edge a soft diagonal
    edge = [(440, -60), (470, 600), (450, 1200), (400, 1980)]
    C.earth_wall(wall, (-60, -60, 520, 1980), seed=453, scale=1.7, top_col="#a08660", bot_col="#3a3650", n=7)
    em = rast(poly(edge + [(-60, 1980), (-60, -60)])).full()
    wall.a *= em; wall.rgb *= em[..., None]
    wall.add(poly([(-60, -60), (400, -60), (380, 300), (-60, 360)]), "#ffb060", alpha=.5, blur=40)       # sunrise line on its top
    wall.stroke(edge, 14, 10, "#ffc888", alpha=.8, taper=(0, 0))
    wall.ink(spline(edge, closed=False), 8, (.16, .14, .2), alpha=.8)
    bg.multiply(poly([(e[0], e[1]) for e in edge] + [(e[0] + 160, e[1]) for e in edge[::-1]]), (.55, .52, .62), alpha=.7, blur=40) if False else None
    # a CLEAR PROFILE facing the wall: one eye, and the mouth drawn on the face's front edge (it reads at phone size); chest-up,
    # the coat broken into shapes by her arms and the pack strap; in the hands pose both palms press on the wall's edge
    hx, hy, r = 740, 720, 228
    if pose == "up":
        yaw, pitch, look, brows, mouth = -66, -22, (-.2, -.9), "sad", "flat"
    else:
        yaw, pitch, look, brows, mouth = -70, 4, (-.9, .1), "calm", "flat"
    sp = dict(eyes="open", lid=.28 if pose == "up" else .32, brows=brows, mouth=mouth, look=look, mouth_lat=-26, mouth_lon=12, mouth_w=1.5,
              tilt=6 if pose != "up" else 0)
    hands = ((408, 860), (392, 1040))
    if pose == "hands":     # the far arm (behind her chest) to the upper palm
        K.arm(fig, (hx - r * .35, hy + r * 1.25), hands[0], C.JACKET, L, r * .26, rim=rimc, rim_dir=rd, ink=12, bend=.1)
        C.ball_hand(fig, hands[0][0], hands[0][1], r * .27, L, rd, rimc, ink=12)
    C.dressed(fig, "climber", hx, hy, r, yaw, pitch, sp, L, rd, rimc, ink=14, bottom=6.5)
    # the pack strap over the near shoulder, diagonal across the coat
    fig.stroke([(hx + r * .55, hy + r * 1.05), (hx + r * .2, hy + r * 1.9), (hx - r * .15, hy + r * 3.2), (hx - r * .25, hy + r * 4.6)],
               r * .17, r * .15, "#3a3030", alpha=1.0, taper=(0, 0))
    fig.stroke([(hx + r * .55, hy + r * 1.05), (hx + r * .2, hy + r * 1.9), (hx - r * .15, hy + r * 3.2), (hx - r * .25, hy + r * 4.6)],
               r * .03, r * .03, "#ffc890", alpha=.6, taper=(0, 0))
    if pose == "hands":     # the near arm across the coat to the lower palm
        K.arm(fig, (hx - r * .2, hy + r * 1.6), hands[1], C.JACKET, L, r * .28, rim=rimc, rim_dir=rd, ink=12, bend=-.15)
        C.ball_hand(fig, hands[1][0], hands[1][1], r * .29, L, rd, rimc, ink=12)
        for (x, y) in hands:          # where the palms press: the earth darkens round them, crumbs fall
            wall.multiply(ellipse(x - 20, y + 14, 80, 84), (.45, .4, .5), alpha=.65, blur=14)
            for k_ in range(4):
                wall.flat(ellipse(x - 30 + 18 * k_, y + 90 + 22 * (k_ % 2), 6, 5), "#6a5440", alpha=.9)
    else:                   # the near arm bent across the coat, the hand at the strap
        K.arm(fig, (hx - r * .25, hy + r * 1.5), (hx - r * .1, hy + r * 3.0), C.JACKET, L, r * .28, rim=rimc, rim_dir=rd, ink=12, bend=.35)
        C.ball_hand(fig, hx - r * .1, hy + r * 3.0, r * .29, L, rd, rimc, ink=12)
    D.silhouette_rim(fig, (-.2, -1), rimc, width=12, k=.7)
    cool_tint(fig, hy + r * 1.0, (.62, .66, .86), k=.8)
    occl = np.clip(fig.a + wall.a, 0, 1)
    Lp = dict(sun=(150, 380), glow=[(180, 380, 520, (1, .78, .5), .4, 1.5)],
              rays=dict(mask=(1 - occl) * (np.arange(H)[:, None] < 420), k=.3, length=.5, src=(150, 380), tint=(1, .82, .6)),
              haze=[(300, 700, "#e8d0d0", .08)], bloom=(.8, .3, (1, .9, .8)), vig=.18, vig_col=(.1, .09, .14), sat=.9, gmax=1.4)
    return [(bg, dict(blur=2.5)), (wall, {}), (fig, {})], Lp, occl, dict(fig=fig, wall=wall), None

_PL = {}
def _place_cache(k, fn):
    if k not in _PL: _PL[k] = fn()
    return _PL[k]

def _s45_states():
    jobs = [(dict(pose="up"), {"up": "full"}), (dict(pose="up", mouths=1), {"up_m": "full"}), (dict(pose="wall"), {"wall": "full"}),
            (dict(pose="wall", mouths=1), {"wall_m": "full"}), (dict(pose="hands"), {"hands": "full"}), (dict(pose="hands", mouths=1), {"hands_m": "full"})]
    return sprite_states("s45", _s45_build, jobs, deps=(_s45_build, _s45_place, C.dressed, C.climber_head, C.soft_heads, C.earth_wall), v=2, median=38)

def shot45(c, f, st):
    S = _s45_states()
    key = "up"
    if swapped(st, "climber", "eyes_to_wall", S45_EYES, f, others=("hands_on_wall",)): key = "wall"
    if swapped(st, "climber", "hands_on_wall", S45_HANDS, f): key = "hands"
    if (f // 8) % 2 and key != "hands": key += "_m"
    elif key == "hands" and (f // 8) % 2 and f < S45_HANDS + 24: key += "_m"
    with cam(c, st):
        C.put(c, S[key])
    motes(c, f, (380, 200, 1040, 900), n=20, seed=45, col=(1, .9, .75), alpha=.45)


# ============================================================================================== SHOT 46
# high from the rim, down the wall: she climbs toward us; the sunrise line slides down the wall onto her face
S46_CLIMB, S46_LINE = 4665, 4723
S46_L, S46_RD, S46_RIMC = (0, -.6, .8), (0, -1, 0), "#ffd8a8"

def _root(p, pts, w, L, col="#6a4426", ink=(.16, .1, .08)):
    """a root running across the wall: a tapered woody band with a light top edge and an ink outline"""
    shp = D.taper_poly(D_pts(pts), w * 1.0, w * .55, taper=(0, .3))
    form(p, shp, col, light=L, shade=mix(col, "#1a0e08", .55), core=.15, grad=.7, ink=5, R=w * .5)
    p.stroke(pts, max(2, w * .16), max(1, w * .08), mix(col, "#ffd8a8", .45), alpha=.7)

def D_pts(pts): return [(x, y) for x, y, _, _ in D.sample_spline(pts, 24)]

# the two climbing holds: (gripping hand, reaching hand, raised knee foot, low foot) -- she moves up one step between them
S46_POSE = {1: dict(dy=0, grip=(240, 760), reach=(830, 300), knee=(930, 1090), kfoot=(860, 1330), low=(470, 1640)),
            2: dict(dy=-60, grip=(850, 680), reach=(250, 270), knee=(160, 1030), kfoot=(250, 1280), low=(640, 1600))}

def _s46_build(hold=1, lit=False):
    """high from the rim, looking straight down the wall: she climbs TOWARD us -- head and hands big (near the lens), the body
    foreshortened below, one hand gripping a root (the root passes over its fingers), the other reaching for the next hold, one
    knee up on a stone, the other leg stretched down; her body flat to the wall (its shadow on the earth beside her)"""
    L, rd, rimc = S46_L, S46_RD, S46_RIMC
    wall, fig, top, holds = Plane(), Plane(), Plane(), Plane()
    C.earth_wall(wall, (-60, -60, 1140, 1980), seed=46, scale=1.3, top_col="#a08a66", bot_col="#4a4a62", n=12)
    # looking down: the wall falls away to the floor (strata compress, the floor a soft cool pool), lit warm near the rim
    wall.multiply(poly([(-60, 1620), (1140, 1620), (1140, 1980), (-60, 1980)]), (.72, .72, .84), alpha=.45, blur=120)
    P = S46_POSE[hold]
    dy = P["dy"]
    hx, hy, r = 560, 800 + dy, 172
    gx, gy = P["grip"]; rx, ry = P["reach"]
    # roots and stones: the grip root, the next hold above the reaching hand, the knee's stone, the low foot's root
    _root(wall, [(gx - 230, gy + 60), (gx - 60, gy + 12), (gx + 80, gy - 6), (gx + 220, gy + 30)], 30, L)
    nx_ = rx + (40 if rx > 540 else -40)
    _root(wall, [(nx_ - 200, ry - 120), (nx_ - 40, ry - 80), (nx_ + 120, ry - 96), (nx_ + 260, ry - 60)], 28, L)
    for (x, y, rr) in ((P["kfoot"][0], P["kfoot"][1] + 40, 60), (P["low"][0], P["low"][1] + 30, 52), (150, 980, 40), (930, 860, 34)):
        wall.flat(ellipse(x + 6, y + 14, rr, rr * .5), "#1e1a20", alpha=.55, blur=6)
        form(wall, ellipse(x, y, rr, rr * .55), "#b0a080", light=L, shade="#4a4450", core=.12, ink=4, R=rr * .5)
    jeans = C.D.C("#3e4462")
    sp = dict(eyes="open", lid=.16, brows="angry" if hold == 2 else "calm", mouth="grit" if hold == 2 else "flat", look=(0, -.75),
              mouth_lat=-20, tilt=6 if hold == 1 else -6)
    hip = (hx + (20 if hold == 1 else -20), hy + r * 2.55)
    # legs first (furthest from the lens): small and narrow, the knee leg folded up beside the body, the other stretched down
    kx, ky = P["knee"]; fx, fy = P["kfoot"]; lx, ly = P["low"]
    ks = 1 if kx > hx else -1
    K.arm(fig, (hip[0] + ks * r * .45, hip[1] - r * .1), (kx, ky), jeans, L, r * .3, rim=rimc, rim_dir=rd, ink=10, bend=.12 * ks, hand_col="#3e4462")
    K.arm(fig, (kx, ky), (fx, fy), jeans, L, r * .26, rim=rimc, rim_dir=rd, ink=10, bend=-.1 * ks, hand_col="#3e4462")
    C.shoe(fig, fx, fy + r * .1, r * .62, 70 * ks, L, rd, rimc, ink=9)
    K.arm(fig, (hip[0] - ks * r * .4, hip[1]), (lx, ly), jeans, L, r * .28, rim=rimc, rim_dir=rd, ink=10, bend=.06 * ks, hand_col="#3e4462")
    C.shoe(fig, lx, ly + r * .12, r * .58, -10 * ks, L, rd, rimc, ink=9)
    # the body: seen from above, short (foreshortened) under the big head
    C.dressed(fig, "climber", hx, hy, r, 8 * ks, 26, sp, L, rd, rimc, ink=13, bottom=2.7, head=False)
    # arms: the gripping arm bent hard at the elbow (pulling), the reaching arm long and diagonal toward the next root
    gs = -1 if gx < hx else 1
    K.arm(fig, (hx + gs * r * .95, hy + r * 1.3), (gx, gy), C.JACKET, L, r * .33, rim=rimc, rim_dir=rd, ink=12, bend=-.3 * gs)
    C.ball_hand(fig, gx, gy, r * .36, L, rd, rimc, ink=12)
    K.arm(fig, (hx - gs * r * .95, hy + r * 1.25), (rx, ry), C.JACKET, L, r * .34, rim=rimc, rim_dir=rd, ink=12, bend=-.08 * gs)
    C.ball_hand(fig, rx, ry, r * .38, L, rd, rimc, ink=12)
    C.climber_head(fig, hx, hy, r, 8 * ks, 26, sp, L, rd, ink=13, rimc=rimc)
    D.silhouette_rim(fig, (0, -1), rimc, width=10, k=.5)
    # the grip: the root passes OVER the fingers (a short band across the top of the ball), finger creases under it
    _root(holds, [(gx - 70, gy - 4), (gx, gy - 18), (gx + 70, gy - 10)], 26, L)
    for k_ in (-1, 0, 1):
        holds.stroke([(gx + k_ * r * .13, gy + r * .02), (gx + k_ * r * .13 + 2, gy + r * .2)], 4, 2, (.25, .2, .2), alpha=.8)
    # body flat to the wall: its shadow on the earth, thrown down and a little right by the high light
    shm = cv2.GaussianBlur(np.roll(np.roll(fig.a, 26, 0), 16, 1), (0, 0), 14)
    wall.rgb *= (1 - shm[..., None] * .5 * (1 - np.array([.42, .42, .62], np.float32)))
    # the grass lip at the top (near the lens) and the long dawn shadows of the three across the top of the wall
    lip = [(x, 120 + 12 * math.sin(x / 70)) for x in np.linspace(-60, 1140, 28)]
    top.flat(poly(lip[::-1] + [(-60, -60), (1140, -60)]), "#5a6e48")
    C.grass_fringe(top, lip, None, None, None, h=70, n=110, seed=461, col="#4e6640", out=(0, 1))
    for (x, w_) in ((200, 110), (540, 130), (880, 100)):
        wall.multiply(spline([(x - w_ * .5, 110), (x + w_ * .5, 110), (x + w_ * .45, 230), (x + w_ * .7, 300), (x, 380), (x - w_ * .7, 300), (x - w_ * .45, 230)], t=.8),
                      (.5, .5, .68), alpha=.7, blur=10)
    cool_tint(fig, hy + r * 2.0, (.72, .74, .9), k=.6)
    yy = np.arange(H, dtype=np.float32)[:, None]
    edge = 1000 if lit else 330
    t = np.clip((edge - yy) / (160.0 if lit else 120.0), 0, 1)[..., None]
    for pl in (wall, fig, holds):
        pl.rgb = pl.rgb * (1 + t * np.array([.35, .12, -.12], np.float32))
    occl = np.clip(fig.a + wall.a, 0, 1)
    Lp = dict(sun=(540, -200), glow=[(540, 0, 700, (1, .78, .5), .3 if lit else .18, 1.5)],
              haze=[(1500, 1980, "#4a4c6a", .12)], bloom=(.8, .3, (1, .9, .8)), vig=.18, vig_col=(.1, .09, .14), sat=.9, gmax=1.4, cap=.97)
    return [(wall, {}), (fig, {}), (holds, {}), (top, dict(blur=5))], Lp, occl, dict(fig=fig), None

def _s46_states():
    jobs = [(dict(hold=1), {"h1": "full"}), (dict(hold=2), {"h2": "full"}), (dict(hold=2, lit=True), {"h2_lit": "full"})]
    return sprite_states("s46", _s46_build, jobs, deps=(_s46_build, _root, C.dressed, C.climber_head, C.earth_wall, C.shoe), v=2, median=38)

def shot46(c, f, st):
    S = _s46_states()
    up = swapped(st, "climber", "climb_2", S46_CLIMB, f)
    base = S["h2" if up else "h1"]
    li = (st.get("light") or {}).get("sunline")
    t = float(li) if (li is not None and st.get("beats")) else prog(f, S46_LINE, 16)
    with cam(c, st):
        C.put(c, base)
        if t > 0 and up:
            y = -60 + t * 1060           # the warm line slides down: the lit picture shows above it, feathered
            c.save(); c.clipRect(skia.Rect(0, -100, W, y)); C.put(c, S["h2_lit"]); c.restore()
            for k in range(8):
                c.save(); c.clipRect(skia.Rect(0, y + k * 10, W, y + k * 10 + 10)); C.put(c, S["h2_lit"], alpha=1 - (k + 1) / 9.0); c.restore()
    motes(c, f, (80, 200, 1000, 1000), n=18, seed=46, col=(1, .9, .75), alpha=.4)


# ============================================================================================== frogs (Artist A's model, read only)
try:
    import frogs_cast as A
except Exception as e:      # the shots that need frogs fail loudly at bake time, not at import
    A = None

def frog(kind, pose="sit", face="calm", vy=0, vp=0, cx=540, cy=960, ppu=150, head=(0, 0, 0), sac=0.0, sac_empty=False, joints=None,
         Lw=(-.3, .5, -.8), fill=(0, .25, 1.0), fill_k=.75, rim=None, tint=None, face_kw=None, glow=None, seed=0, info_out=None, cm=None, M=None, fr_out=None):
    """one frog painted through A's model for this shot's camera; returns its Plane"""
    fr = A.Frog(kind, pose=pose, head=head, face=A.FACE(face, **(face_kw or {})), sac=sac, sac_empty=sac_empty, joints=joints, seed=seed)
    cm = cm or A.frog_cam(vy, vp, cx, cy, ppu)
    kw = dict(Lw=Lw, fill=fill, fill_k=fill_k)
    if rim: kw["rim"] = rim
    if tint: kw["tint"] = tint
    if glow: kw["glow"] = glow
    pl, info = A.frog_plane(fr, cm, M=M, **kw)
    if info_out is not None: info_out.update(info or {})
    if fr_out is not None: fr_out.extend([fr, cm])
    return pl

def flat_drum(pl, fr, cm, ring=.32, keep_toe=True):
    """repaint the near tympanum as what a frog's eardrum really is: a FLAT round disc flush with the skin, the skin's own colour
    (the lit skin around it), a faint thin ring, no highlight, no inner ring, no dark mask -- A draws it as a ringed shiny drum,
    which in a big close-up reads as a snail shell. If the head's outline would cut the disc, the disc slides toward the eye until
    it sits whole on the skin (a cartoon liberty: a half disc on the silhouette reads as a lens or a leaf). Orange toe pixels stay
    on top, so the toe touches it."""
    best = None
    for s_, c, nrm in fr.tymp:
        cw = fr.Wp(c); nw = fr.Rw @ nrm
        d = float(A.unit(nw) @ A.unit(cm.e - cw))
        if best is None or d > best[0]: best = (d, s_, c, nrm)
    _, s_, c, nrm = best
    r = .27 * fr.P["tymp"]; u1, u2 = A._perp(A.unit(nrm))
    pts0 = np.array([cm.pt(fr.Wp(c + (u1 * math.cos(t) + u2 * math.sin(t)) * r)) for t in np.linspace(0, 2 * math.pi, 48, endpoint=False)])
    ctr0 = np.array(cm.pt(fr.Wp(c))); rr = float(np.mean(np.hypot(*(pts0 - ctr0).T)))
    eye = [cm.pt(fr.Wp(ec)) for ss, ec in fr.eyes if ss == s_]
    tow = A.unit(np.array(eye[0]) - ctr0) if eye else np.array([0.0, 1.0])
    rgb = pl.rgb / np.maximum(pl.a, 1e-4)[..., None]
    orange = (rgb[..., 0] > .55) & (rgb[..., 0] - rgb[..., 2] > .3) & (rgb[..., 1] < rgb[..., 0] * .85)
    body = (pl.a > .9) | orange
    body = cv2.erode(body.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool) | orange
    sh = 0.0
    for sh in np.linspace(0, 1.4 * rr, 15):
        d_ = rast(poly([tuple(p) for p in pts0 + tow * sh])).full() > .5
        if (d_ & ~body).sum() <= .01 * d_.sum(): break
    pts = pts0 + tow * sh
    # the skin colour: lit skin in a ring around the (moved) disc
    ann = np.clip(rast(poly([tuple(p) for p in ctr0 + tow * sh + (pts0 - ctr0) * 1.6])).full()
                  - rast(poly([tuple(p) for p in ctr0 + tow * sh + (pts0 - ctr0) * 1.15])).full(), 0, 1)
    sel = (ann > .5) & (pl.a > .95) & ~orange & (rgb.max(-1) > .2)
    if sel.sum() > 20:
        px = rgb[sel]; lum = px.mean(-1); skin = np.median(px[lum >= np.percentile(lum, 55)], 0)
    else: skin = np.array(D.C(fr.P["back"]), np.float32)
    # cover A's drum (and its brown mask ring) and the moved disc with the skin colour
    cover = np.maximum(rast(poly([tuple(p) for p in ctr0 + (pts0 - ctr0) * 1.18])).full(), rast(poly([tuple(p) for p in pts])).full())
    m = cover * body            # never over the silhouette's own ink outline
    if keep_toe: m = m * ~cv2.dilate(orange.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
    m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.2)
    pl.rgb = pl.rgb * (1 - m[..., None]) + (skin * pl.a[..., None]) * m[..., None]
    # a faint thin ring, and the faintest shade on its lower edge (flush, not raised: no highlight)
    rim = np.zeros((H, W), np.float32)
    cv2.polylines(rim, [np.round(pts * 4).astype(np.int32)], True, 1.0, max(2, int(rr * .06)), cv2.LINE_AA, shift=2)
    rim = rim * body
    if keep_toe: rim = rim * ~orange
    dark = (skin * .62).astype(np.float32)
    pl.rgb = pl.rgb * (1 - rim[..., None] * ring) + dark * pl.a[..., None] * rim[..., None] * ring
    return tuple(ctr0 + tow * sh), rr

def over(dst, src):
    dst.rgb = src.rgb + dst.rgb * (1 - src.a[..., None]); dst.a = src.a + dst.a * (1 - src.a); return dst

def contact(p, x, y, rx, ry, a=.6):
    p.multiply(ellipse(x, y, rx, ry), (.32, .26, .3), alpha=a, blur=ry * .8)

def grounded(bg, planes, a=.62, col=(.3, .24, .3), min_area=400):
    """a COPY of the cached place with a contact shadow tucked under the lowest opaque pixels (the feet) of every figure blob in
    `planes` -- never multiply into the cached bg itself (that piles up across jobs), and never guess the feet position by hand"""
    g = bg.copy()
    for pl in planes:
        m = (pl.a > .5).astype(np.uint8)
        n, lab, stats, _ = cv2.connectedComponentsWithStats(m, 8)
        for i in range(1, n):
            x, y, w, h, area = stats[i]
            if area < min_area or y + h >= H - 2: continue
            yb = y + h - 1
            band = lab[max(y, yb - max(4, int(h * .1))):yb + 1] == i
            xs = np.where(band.any(0))[0]
            x0, x1 = xs.min(), xs.max()
            cx, rx = (x0 + x1) / 2, (x1 - x0) / 2 * 1.2 + 8
            ry = max(5.0, rx * .16)
            g.multiply(ellipse(cx, yb - ry * .35, rx, ry), col, alpha=a * .75, blur=ry * .7)
            g.multiply(ellipse(cx, yb - ry * .2, rx * .7, ry * .45), col, alpha=a * .8, blur=ry * .3)
    return g

def frog_shadow(g, fo, a=.85, col=(.22, .17, .22), body=1.0, foot_tol=.25):
    """contact shadows for one painted frog (fo = [Frog, cam] from frog(fr_out=...)) cast straight down onto ITS ground plane:
    a soft footprint under the body and a tighter dark pad under every foot AND hand whose toe pads rest on the ground (A's toe
    'pad' prims, grouped by limb), each projected through the same camera -- so every foot touches its shadow, near feet low on
    the screen and far feet higher. A lifted hand casts none. The back light throws them a little toward us (down-screen)."""
    fr, cm = fo
    pads = [(q["grp"], np.asarray(q["c"], float)) for q in fr.prims if q.get("part") == "pad"]
    if not pads: return g
    gy = min(c[1] for _, c in pads)
    P = lambda x, z: cm.pt(fr.Wp((x, gy, z)))
    if body:
        xs = [c[0] for _, c in pads]; zs = [c[2] for _, c in pads]
        cx_, cz_ = (max(xs) + min(xs)) / 2, (max(zs) + min(zs)) / 2
        rx_, rz_ = (max(xs) - min(xs)) / 2 * .75 + .2, (max(zs) - min(zs)) / 2 * .75 + .2
        pts = [P(cx_ + rx_ * math.cos(t), cz_ + rz_ * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 32, endpoint=False)]
        ry = max(6.0, (max(p[1] for p in pts) - min(p[1] for p in pts)) * .25)
        g.multiply(poly([(x, y + ry * .8) for x, y in pts]), col, alpha=a * .7 * body, blur=ry)
    for grp in dict.fromkeys(gp for gp, _ in pads):
        cs = [c for gp, c in pads if gp == grp]
        if min(c[1] for c in cs) > gy + foot_tol: continue          # lifted: no contact
        pts = [P(c[0], c[2]) for c in cs]
        hull = cv2.convexHull(np.float32(pts)).reshape(-1, 2)
        ctr = hull.mean(0); hull = ctr + (hull - ctr) * 1.55
        sz = max(7.0, float(np.ptp(hull[:, 1])) * .3 + 4)
        g.multiply(poly([(x, y + sz * .9) for x, y in hull]), col, alpha=min(1.0, a * 1.1), blur=sz * 1.2)
        g.multiply(poly([tuple(p) for p in ctr + (hull - ctr) * .8]), col, alpha=min(1.0, a * 1.2), blur=sz * .5)
    return g

def afterglow_place(seed=30, horizon=760, sun_x=760, ground=None, warm=1.0):
    """the rim at afterglow (30-36): peach-lilac sky, the far forest edge violet, the mossy ledge in front"""
    bg = Plane()
    bg.grad(poly([(-60, -60), (1140, -60), (1140, 1300), (-60, 1300)]), C.AFTER_SKY, (0, 0), (0, horizon + 80))
    bg.flat(ellipse(sun_x, horizon - 20, 420, 200), "#ffe2b8", alpha=.6 * warm, blur=80)
    C.tree_line(bg, horizon, seed=seed, col="#86749a", h=(140, 300), alpha=.9, blur=4)
    C.tree_line(bg, horizon + 40, seed=seed + 1, col="#6a5a7e", h=(90, 200), alpha=.95, blur=2)
    top = ground or [(x, horizon + 70 + 16 * math.sin(x / 120 + seed)) for x in np.linspace(-60, 1140, 20)]
    # D3: the ground in the lower third is LIT (the warm afterglow pooling on the moss), not a dark brown field of litter
    m = C.moss_ground(bg, top, seed=seed, base=("#a8a46c", "#7e8a58", "#5e6a4c"), litter=12)
    bg.add(ellipse(sun_x * .6 + 220, horizon + 520, 760, 300), "#ffd8b0", alpha=.32 * warm, blur=120, clip=m)
    bg.add(ellipse(540, 1700, 900, 260), "#f0c8a8", alpha=.16 * warm, blur=110, clip=m)
    return bg


# ============================================================================================== SHOTS 34-36: the reveal (sincere, warm)
S34_SMILE, S35_FOOT, S36_SHAKE = 3400, 3497, 3597
ROSE_LW = (.25, .45, -.85)          # the rose-gold glow behind him (world dir TO the light: behind the frog, a little left)
ROSE_RIM = "#ffc8a0"

def _rose_light(cx, cy, r=560, k=.5, occl=None):
    return dict(sun=(cx, cy), glow=[(cx, cy, r, (1, .78, .62), k, 1.4)], haze=[(500, 1000, "#f0c0b0", .07)],
                bloom=(.78, .35, (1, .84, .72)), vig=.18, vig_col=(.12, .08, .08), sat=.92, gmax=1.5)

WARM_KW = dict(lid=.2, corners=2.2, grin=.2, brow=-12, brow_dy=.06, look=(0, -.1))

def happy_eyes(pl, info, r, k=1.0, ink=INK, lift=.38):
    """the soft eyes of a sincere smile: the cheek pushes UP into each eye from below (a skin-coloured crescent covering the lower
    part of the eye, its top edge inked as an upward curve), so each eye becomes a smiling crescent at phone size, plus a faint
    warm flush. r = the eye's radius in px."""
    a8 = pl.a > .9
    for (ex, ey) in info.get("eyes", []):
        sx, sy = int(np.clip(ex, 0, W - 1)), int(np.clip(ey + r * .95, 0, H - 1))
        win = (pl.rgb / np.maximum(pl.a, 1e-4)[..., None])[sy - 6:sy + 7, sx - 6:sx + 7].reshape(-1, 3)
        skin = tuple(float(v) for v in np.median(win, 0))
        cy = ey - r * (lift - .23) + r * .62        # info's eye point sits low in the eye: the cheek's top edge lands just under the pupil
        cheek = ellipse(ex, cy, r * 1.25, r * .62)
        # only cover the EYE itself (gold iris, dark pupil, white catch-light) near this eye: the skin around it keeps its shading
        rgb = pl.rgb / np.maximum(pl.a, 1e-4)[..., None]
        yy, xx = np.mgrid[0:H, 0:W]
        near = (xx - ex) ** 2 + ((yy - ey) * 1.2) ** 2 < (r * 1.35) ** 2
        gold = (rgb[..., 0] > .55) & (rgb[..., 1] > .38) & (rgb[..., 2] < .4) & (rgb[..., 0] - rgb[..., 2] > .35)
        dark = rgb.max(-1) < .12
        white = rgb.min(-1) > .85
        eye = ((gold | dark | white) & near & a8).astype(np.uint8)
        eye = cv2.dilate(eye, np.ones((7, 7), np.uint8)).astype(np.float32)
        pl.flat(cheek, skin, clip=cv2.GaussianBlur(eye, (0, 0), 1.2))
        top = [(ex + r * 1.2 * math.cos(t), cy - r * .62 * math.sin(t)) for t in np.linspace(math.radians(15), math.radians(165), 16)]
        pl.stroke(top, max(3.0, r * .1) * k, max(2.0, r * .05), ink, alpha=.9, taper=(.35, .35))
        pl.flat(ellipse(ex, cy + r * .75, r * .75, r * .3), "#ff9a7a", alpha=.2 * k, blur=r * .3)

def _s34_build(face="calm", blink=False):
    bg = _place_cache("s34bg", lambda: afterglow_place(34, horizon=820, sun_x=470))
    fc = "closed" if blink else face
    info, fo = {}, []
    f2 = frog("frog2", "sit", fc, vy=-12, vp=6, cx=540, cy=1080, ppu=262, Lw=ROSE_LW, rim=ROSE_RIM, fill_k=.8,
              face_kw=WARM_KW if face == "warm" and not blink else None, info_out=info, fr_out=fo)
    if face == "warm" and not blink: happy_eyes(f2, info, 120)
    g = frog_shadow(bg.copy(), fo)
    occl = f2.a
    Lp = _rose_light(430, 600)
    Lp["rays"] = dict(mask=(1 - occl) * (np.arange(H)[:, None] < 900), k=.25, length=.45, src=(430, 600), tint=(1, .8, .66))
    return [(g, dict(blur=4)), (f2, {})], Lp, occl, dict(f2=f2), f2.a

def _s34_states():
    jobs = [(dict(face="calm"), {"calm": "full"}), (dict(face="warm"), {"warm": "full"}), (dict(face="calm", blink=True), {"blink": "full"})]
    return sprite_states("s34", _s34_build, jobs, deps=(_s34_build, afterglow_place, frog, frog_shadow, happy_eyes), v=2, median=40)

def shot34(c, f, st):
    S = _s34_states()
    key = "warm" if swapped(st, "frog2", "smile_warm", S34_SMILE, f) else "calm"
    if key == "calm" and (blink_on(st, "frog2") or (not st.get("beats") and blink_at(f, (3375,)))): key = "blink"
    with cam(c, st, r=20):
        C.put(c, S[key], dy=breath(f, 2.0, 80))
    motes(c, f, (80, 250, 1000, 1000), n=22, seed=34, col=(1, .88, .76), alpha=.5)

def _s35_build(foot="lift", eye_kw=None):
    bg = _place_cache("s35bg", lambda: afterglow_place(35, horizon=900, sun_x=760))
    # near profile facing left, turned a little to us; the front toe rising to the flat round eardrum behind the eye
    j = {"lift": {"armL": dict(el=(1.45, .9, .9), wr=(1.2, 1.2, .35), hdir=(-.05, 1.0, .1))},
         "touch": {"armL": dict(el=(1.5, .95, .7), wr=(1.22, 1.45, .0), hdir=(-.05, 1.0, .3))}}[foot]
    face = "smile" if foot == "lift" else "warm"
    fo = []
    fkw = dict(lid=.18, look=(.3, .1), corners=2.2, grin=.16) if foot == "touch" else dict(lid=.1, look=(.3, .15), corners=1.4)
    f2 = frog("frog2", "sit", face, vy=68, vp=16, cx=480, cy=940, ppu=212, head=(0, -16, 0), joints=j, Lw=ROSE_LW, rim=ROSE_RIM, fill_k=.8,
              face_kw=eye_kw or fkw, fr_out=fo)
    flat_drum(f2, fo[0], fo[1])
    g = frog_shadow(bg.copy(), fo)
    Lp = _rose_light(860, 520)
    Lp["rays"] = dict(mask=(1 - f2.a) * (np.arange(H)[:, None] < 980), k=.25, length=.45, src=(860, 520), tint=(1, .8, .66))
    return [(g, dict(blur=5)), (f2, {})], Lp, f2.a, dict(f2=f2), f2.a

def _s35_states():
    jobs = [(dict(foot="lift"), {"lift": "full"}), (dict(foot="touch"), {"touch": "full"})]
    return sprite_states("s35", _s35_build, jobs, deps=(_s35_build, afterglow_place, frog, flat_drum, frog_shadow), v=2, median=40)

def shot35(c, f, st):
    S = _s35_states()
    key = "touch" if swapped(st, "frog2", "foot_to_tympanum", S35_FOOT, f) else "lift"
    with cam(c, st):
        C.put(c, S[key], dy=breath(f, 2.0, 84))
    motes(c, f, (80, 250, 1000, 1000), n=22, seed=35, col=(1, .88, .76), alpha=.5)

def _s36_bank():
    """a grassy bank rising behind frog 2 on the right: the ground C3 stands on (top near y 660 at x 820), its lip caught by the glow"""
    p = Plane()
    top = [(x, 700 - 62 * math.exp(-((x - 840) / 260.0) ** 2) + 7 * math.sin(x / 41.0)) for x in np.linspace(-60, 1140, 40)]
    m = p.grad(poly(top + [(1140, 900), (-60, 900)]), [(0, "#a0a062"), (.35, "#727a4a"), (1, "#68704a")], (0, 630), (0, 900)).full()
    r_ = np.random.default_rng(36)
    for _ in range(50):
        x, y = r_.uniform(-40, 1120), r_.uniform(650, 860)
        p.flat(ellipse(x, y, r_.uniform(30, 70), r_.uniform(8, 18)), mix("#5a6a3a", "#c8c080", r_.uniform(0, .6)), alpha=.45, blur=4, clip=m)
    p.stroke(top, 5, 5, "#ffd0b0", alpha=.55)
    C.grass_fringe(p, top, (-.3, -.6, .7), (0, -1, 0), "#ffd0b0", h=30, n=150, col="#5a6a34", seed=361)
    p.rgb = cv2.GaussianBlur(p.rgb, (0, 0), 1.0); p.a = cv2.GaussianBlur(p.a, (0, 0), 1.0)
    fade = np.clip((900 - np.arange(H, dtype=np.float32)) / 140.0, 0, 1)[:, None]
    p.a *= fade; p.rgb *= fade[..., None]
    return p

def _s36_build(hy=0, c3="pity", only=None):
    bg = _place_cache("s36bg", lambda: afterglow_place(36, horizon=700, sun_x=620))
    bank = _place_cache("s36bank", _s36_bank)
    sh = Plane()
    fo3 = []
    back = frog("c3", "sit", c3, vy=24, vp=8, cx=820, cy=566, ppu=72, Lw=ROSE_LW, rim="#fff0c0", head=(0, 0, 16 if c3 == "pity" else 0),
                face_kw=dict(look=(-.3, -.3)), fr_out=fo3)
    sh.rgb[:] = 1; sh.a[:] = 0
    m = Plane(); m.rgb[:] = 1; m.a[:] = 1
    frog_shadow(m, fo3)                              # his shadow on the bank: a multiply plane over the bank, alpha = darkening
    dk = 1 - m.rgb.mean(-1)
    sh.rgb = np.zeros((H, W, 3), np.float32) + np.array([.22, .17, .22], np.float32)[None, None] * dk[..., None]
    sh.a = dk * (bank.a > .5)
    sh.rgb *= (bank.a > .5)[..., None]
    fo2 = []
    f2 = frog("frog2", "lookup", "warm", vy=30, vp=24, cx=470, cy=860, ppu=170, head=(hy, -14, 0), Lw=ROSE_LW, rim=ROSE_RIM, fill_k=.85,
              face_kw=dict(look=(0, .4), lid=.2, corners=1.8, grin=.1), fr_out=fo2)
    g = frog_shadow(bg.copy(), fo2)
    occl = np.clip(f2.a + back.a, 0, 1)
    Lp = _rose_light(600, 520)
    Lp["haze"] = [(500, 1000, "#f0c0b0", .03)]
    return [(g, dict(blur=5)), (bank, {}), (sh, {}), (back, {}), (f2, {})], Lp, occl, dict(f2=f2, back=back), f2.a

def _s36_states():
    jobs = [(dict(), {"rest": "full"}),
            (dict(c3="curious"), {"won": "full"}), (dict(hy=-14, c3="curious"), {"won_sl": "full"}), (dict(hy=14, c3="curious"), {"won_sr": "full"}),
            (dict(hy=-14), {"rest_sl": "full"}), (dict(hy=14), {"rest_sr": "full"})]
    return sprite_states("s36", _s36_build, jobs, deps=(_s36_build, _s36_bank, afterglow_place, frog, frog_shadow), v=3, median=40)

def shot36(c, f, st):
    S = _s36_states()
    on = swapped(st, "frog2", "head_shake_warm", S36_SHAKE, f)
    yw = chan(st, "frog2", "head.yaw", None)
    if yw is None:
        k = (f - S36_SHAKE) // 10; yw = {0: -1, 1: 1, 2: -1}.get(k, 0) if on else 0
    won = swapped(st, "c3", "wonder", S36_SHAKE + 20, f)
    key = ("won" if won else "rest") + ("_sl" if yw < -.4 else "_sr" if yw > .4 else "")
    with cam(c, st):
        C.put(c, S[key], dy=breath(f, 2.0, 84))
    motes(c, f, (80, 250, 1000, 1000), n=22, seed=36, col=(1, .88, .76), alpha=.5)


# ============================================================================================== SHOTS 30-33: the rim after the escape (afterglow)
S30_DEF, S31_FLAG, S31_C6, S32_LEAN, S33_LEAN = 3020, 3123, 3151, 3233, 3294
AFTER_LW = (.4, .4, -.85)           # the afterglow behind the row (west, low)
AFTER_RIM = "#ffd0b0"

def _soft(pl, sig):
    pl.rgb = cv2.GaussianBlur(pl.rgb, (0, 0), sig); pl.a = cv2.GaussianBlur(pl.a, (0, 0), sig); return pl

def _s30_build(deflated=False):
    bg = _place_cache("s30bg2", lambda: afterglow_place(30, horizon=520, sun_x=820))     # low horizon: the ledge runs up behind them
    g = bg.copy()
    row = Plane()
    # the row recedes up-left along the ledge behind C1, all in profile facing right, every sac ballooned (then limp): opaque and
    # sharp (a soft, see-through back row reads as ghosts), each one standing on its own shadow
    for kind, x, y, ppu, sc in (("c5", 160, 600, 34, .2), ("c3", 300, 615, 40, .25), ("c4", 430, 640, 50, 1.9 if not deflated else 0.0)):
        lift = 30 if (kind == "c4" and not deflated) else 0
        fo = []
        q = frog(kind, "sit", "deflated" if deflated else "blank", vy=-80, vp=4, cx=x, cy=y - lift, ppu=ppu, sac=sc if not deflated else 0.0,
                 Lw=AFTER_LW, rim=AFTER_RIM, head=(-18, 0, 0), fr_out=fo)
        frog_shadow(g, [fo[0], A.frog_cam(-80, 4, x, y, ppu)], a=.75 if not lift else .45)
        over(row, q)
    fo1, fo2 = [], []
    c1 = frog("c1", "lounge", "deflated" if deflated else "blank", vy=-34, vp=4, cx=560, cy=830, ppu=112, sac=0.0 if deflated else 1.0,
              sac_empty=deflated, Lw=AFTER_LW, rim=AFTER_RIM, head=(-20, 0, 0), fr_out=fo1)
    c2 = frog("c2", "sit", "speak" if deflated else "blank", vy=-30, vp=4, cx=330, cy=600, ppu=90, Lw=AFTER_LW, rim=AFTER_RIM,
              face_kw=dict(open=.5) if deflated else None, head=(-15, 0, 0), fr_out=fo2)
    frog_shadow(g, fo2); frog_shadow(g, fo1)
    over(c1, c2)
    occl = np.clip(row.a + c1.a, 0, 1)
    Lp = dict(sun=(820, 480), glow=[(820, 480, 560, (1, .8, .68), .4, 1.4)], haze=[(380, 620, "#f0c8c0", .04)],
              rays=dict(mask=(1 - occl) * (np.arange(H)[:, None] < 600), k=.22, length=.45, src=(820, 480), tint=(1, .82, .7)),
              bloom=(.8, .3, (1, .86, .76)), vig=.18, vig_col=(.12, .08, .1), sat=.9, gmax=1.5)
    return [(g, dict(blur=4)), (row, {}), (c1, {})], Lp, occl, dict(c1=c1, row=row), np.clip(row.a + c1.a, 0, 1)

def _s30_states():
    return sprite_states("s30", _s30_build, [(dict(), {"ball": "full"}), (dict(deflated=True), {"def": "full"})],
                         deps=(_s30_build, afterglow_place, frog, frog_shadow), v=2, median=40)

def shot30(c, f, st):
    S = _s30_states()
    d = swapped(st, "crowd", "deflate", S30_DEF, f) or swapped(st, "c1", "empty_bag", S30_DEF, f)
    with cam(c, st, r=20):
        C.put(c, S["def" if d else "ball"], dy=0 if d else breath(f, 1.5, 70))
    motes(c, f, (80, 250, 1000, 950), n=20, seed=30, col=(1, .88, .76), alpha=.45)

def _s31_build(c6=None):
    """frog 2 sits there, content (no wave: D1); C1 behind him gasping, opaque; the latecomer C6 lands on the ledge and does a
    double take (into the pit, then at frog 2) -- big enough and sharp enough to read as a frog"""
    bg = _place_cache("s31bg2", lambda: afterglow_place(131, horizon=560, sun_x=300))
    g = bg.copy()
    back, near, c6p = Plane(), Plane(), Plane()
    fo1 = []
    c1 = frog("c1", "lounge", "gasp", vy=-35, vp=6, cx=290, cy=790, ppu=66, sac_empty=True, Lw=AFTER_LW, rim=AFTER_RIM, face_kw=dict(open=.4),
              fr_out=fo1)
    frog_shadow(g, fo1)
    if c6 is not None:
        fo6 = []
        if c6 == "hop":
            q = frog("c6", "leap", "wide", vy=-60, vp=6, cx=870, cy=590, ppu=84, Lw=AFTER_LW, rim=AFTER_RIM)
        else:
            hy, fc, kw = {"pit": ((-14, 28, 0), "wide", dict(look=(0, -.8))), "frog": ((44, 4, 0), "wide", dict(look=(.7, 0), open=.35))}[c6]
            q = frog("c6", "sit", fc, vy=-20, vp=6, cx=870, cy=590, ppu=84, Lw=AFTER_LW, rim=AFTER_RIM, head=hy, face_kw=kw, fr_out=fo6)
            frog_shadow(g, fo6)
        over(c6p, q)
        if c6 != "hop": over(back, c6p)
    over(back, c1)
    fo2 = []
    f2 = frog("frog2", "sit", "smile", vy=30, vp=-6, cx=540, cy=1000, ppu=150, Lw=AFTER_LW, rim=AFTER_RIM,
              fill_k=.85, head=(-22, 0, 0), face_kw=dict(lid=.25, corners=1.8, grin=.1), fr_out=fo2)
    frog_shadow(g, fo2)
    over(near, f2)
    occl = np.clip(back.a + near.a + c6p.a, 0, 1)
    Lp = dict(sun=(300, 500), glow=[(300, 500, 520, (1, .8, .68), .38, 1.4)], haze=[(400, 700, "#f0c8c0", .03)],
              bloom=(.8, .3, (1, .86, .76)), vig=.18, vig_col=(.12, .08, .1), sat=.9, gmax=1.5)
    layers = [(g, dict(blur=4)), (back, {}), (near, {})]
    if c6 == "hop": layers.append((c6p, {}))
    return layers, Lp, occl, dict(near=near, back=back, c6p=c6p), near.a

def _s31_states():
    jobs = [(dict(), {"rest": "full"}), (dict(c6="hop"), {"c6hop": "c6p"}),
            (dict(c6="pit"), {"rest_pit": "full"}), (dict(c6="frog"), {"rest_frog": "full"})]
    return sprite_states("s31", _s31_build, jobs, deps=(_s31_build, afterglow_place, frog, frog_shadow), v=4, median=40)

def shot31(c, f, st):
    S = _s31_states()
    d6 = cur(st, "c6") or ("hop_in" if f < 3107 else "double_take_f2" if 3151 <= f < 3161 else "double_take")
    a6 = (st.get("actors") or {}).get("c6") or {}
    with cam(c, st, r=20):
        if d6 == "hop_in":
            C.put(c, S["rest"], dy=breath(f, 1.5, 80))
            C.put(c, S["c6hop"], dx=float(a6.get("dx") or -320), dy=float(a6.get("dy") or -80))
        else:
            C.put(c, S["rest_frog" if d6 == "double_take_f2" else "rest_pit"], dy=breath(f, 1.5, 80))
    motes(c, f, (80, 250, 1000, 950), n=20, seed=31, col=(1, .88, .76), alpha=.45)

def _s32_build(lean=False, blink=False):
    bg = _place_cache("s32bg", lambda: afterglow_place(32, horizon=640, sun_x=260))
    face = "closed" if blink else ("curious" if lean else "blank")
    fo = []
    c1 = frog("c1", "lounge", face, vy=-30, vp=18, cx=490 + (30 if lean else 0), cy=820 + (10 if lean else 0), ppu=100, sac_empty=True,
              Lw=AFTER_LW, rim=AFTER_RIM, head=(-12, 8 if lean else 0, 0), face_kw=dict(lid=0.0, open=.2) if not blink else None, fr_out=fo)
    bg = frog_shadow(bg.copy(), fo)
    Lp = dict(sun=(260, 560), glow=[(260, 560, 560, (1, .78, .7), .38, 1.4)], haze=[(450, 760, "#e8c0d0", .1)],
              rays=dict(mask=(1 - c1.a) * (np.arange(H)[:, None] < 720), k=.22, length=.45, src=(260, 560), tint=(1, .82, .76)),
              bloom=(.8, .3, (1, .86, .8)), vig=.18, vig_col=(.12, .08, .1), sat=.9, gmax=1.5)
    return [(bg, dict(blur=4)), (c1, {})], Lp, c1.a, dict(c1=c1), c1.a

def _s32_states():
    return sprite_states("s32", _s32_build, [(dict(), {"rest": "full"}), (dict(lean=True), {"lean": "full"}), (dict(blink=True), {"blink": "full"})],
                         deps=(_s32_build, afterglow_place, frog, frog_shadow), v=2, median=40)

def shot32(c, f, st):
    S = _s32_states()
    key = "lean" if swapped(st, "c1", "lean_curious", S32_LEAN, f) else "rest"
    if key == "rest" and (blink_on(st, "c1") or (not st.get("beats") and blink_at(f, (3205,)))): key = "blink"
    with cam(c, st, r=20):
        C.put(c, S[key], dy=breath(f, 1.5, 90))
    motes(c, f, (80, 250, 1000, 950), n=20, seed=32, col=(1, .88, .76), alpha=.45)

S33_BANK = 470          # the top of the mossy bank behind him: the crowd sits on it and leans over its edge

def _s33_bank():
    p = Plane()
    top = [(x, S33_BANK + 26 * math.sin(x / 150.0 + .6) + 10 * math.sin(x / 47.0)) for x in np.linspace(-60, 1140, 34)]
    m = p.grad(poly(top + [(1140, 760), (-60, 760)]), [(0, "#9a9a5a"), (.3, "#6a7244"), (1, "#56603e")], (0, S33_BANK), (0, 760)).full()
    r_ = np.random.default_rng(33)
    for _ in range(60):
        x, y = r_.uniform(-40, 1120), r_.uniform(S33_BANK + 10, 690)
        p.flat(ellipse(x, y, r_.uniform(30, 70), r_.uniform(10, 20)), mix("#5a6a3a", "#c8c080", r_.uniform(0, .6)), alpha=.5, blur=4, clip=m)
    p.stroke(top, 5, 5, "#ffd0b0", alpha=.55)
    C.grass_fringe(p, top, (-.3, -.6, .7), (0, -1, 0), "#ffd0b0", h=34, n=170, col="#5a6a34", seed=331)
    p.rgb = cv2.GaussianBlur(p.rgb, (0, 0), 1.2); p.a = cv2.GaussianBlur(p.a, (0, 0), 1.2)
    fade = np.clip((760 - np.arange(H, dtype=np.float32)) / 140.0, 0, 1)[:, None]          # the bank melts into the near ground
    p.a *= fade; p.rgb *= fade[..., None]
    return p

def _s33_build(crowd=True, part="all", blink=False):
    bg = _place_cache("s33bg", lambda: afterglow_place(33, horizon=560, sun_x=540))
    bank = _place_cache("s33bank", _s33_bank)
    top = Plane()
    if crowd:      # on the bank behind him, leaning over its edge, seen from below, curious; their contact shadows on the moss
        for kind, x, y, ppu, vy in (("c3", 220, 410, 84, 24), ("c1", 560, 395, 74, 0), ("c4", 880, 345, 160, -24)):
            q = frog(kind, "lean" if kind != "c1" else "lounge", "curious", vy=vy, vp=-12, cx=x, cy=y, ppu=ppu, Lw=AFTER_LW, rim=AFTER_RIM,
                     head=(0, 18, 0), sac_empty=(kind == "c1"))
            over(top, _soft(q, .8))
        q = frog("c2", "sit", "curious", vy=0, vp=-12, cx=600, cy=228, ppu=74, Lw=AFTER_LW, rim=AFTER_RIM, head=(0, 18, 0))
        over(top, _soft(q, .8))
    fo = []
    f2 = frog("frog2", "sit", "closed" if blink else "calm_up", vy=24, vp=2, cx=500, cy=850, ppu=165, Lw=AFTER_LW, rim=AFTER_RIM, fill_k=.85,
              head=(0, -6, 0), fr_out=fo)
    bg = frog_shadow(bg.copy(), fo)
    sh = Plane()                     # the crowd's contact shadows on the bank (only with the crowd)
    if crowd:
        for x, w in ((235, 130), (560, 180), (860, 95)): contact(sh, x, S33_BANK + 48, w, 20, a=.7)
    occl = np.clip(top.a + f2.a, 0, 1)
    Lp = dict(sun=(540, 300), glow=[(540, 300, 560, (1, .8, .72), .3, 1.4)], haze=[(250, 560, "#e8c0d0", .08)],
              bloom=(.8, .3, (1, .86, .8)), vig=.18, vig_col=(.12, .08, .1), sat=.9, gmax=1.5)
    if part == "f2":
        return [(bg, dict(blur=4)), (bank, {}), (f2, {})], Lp, occl, dict(f2=f2), f2.a
    return [(bg, dict(blur=4)), (top, {}), (bank, {}), (sh, {}), (f2, {})], Lp, occl, dict(top=top, f2=f2, bank=bank), np.clip(f2.a + top.a, 0, 1)

def _s33_states():
    return sprite_states("s33", _s33_build, [(dict(), {"full": "full"}), (dict(crowd=False), {"plate": "full", "bank": "bank", "f2": "f2"}),
                                             (dict(), {"top": "top", "bankc": "bank"}), (dict(crowd=False, blink=True), {"f2b": "f2"})],
                         deps=(_s33_build, _s33_bank, afterglow_place, frog, frog_shadow), v=3, median=40)

def shot33(c, f, st):
    S = _s33_states()
    t = prog(f, 3290 if st.get("beats") else S33_LEAN, 12)          # beats: the faces lean in 3290-3302 (rise over the bank's edge)
    shut = blink_on(st, "frog2") or (not st.get("beats") and blink_at(f, (3306,)))
    with cam(c, st):
        C.put(c, S["plate"])
        if t > 0:
            C.put(c, S["top"], dy=(1 - t) * 300)
            C.put(c, S["bankc"] if t > .95 else S["bank"])
        if shut or t > 0: C.put(c, S["f2b" if shut else "f2"])
    motes(c, f, (80, 400, 1000, 950), n=18, seed=33, col=(1, .88, .76), alpha=.45)


# ============================================================================================== SHOTS 37-38: the memory (gold, quiet)
S37_BLINK, S38_SMILE = 3698, 3769
MEM_SUN = 13                                  # the gold of the memory (A's story clock: 14 = full gold)

def _pit():
    return _memo("pit", lambda: A.Pit())

def _aim(eye, P, sx, sy, f, up=(0, 1, 0)):
    """the A.Cam at eye that puts world point P at screen (sx, sy)"""
    tgt = np.array(P, float)
    for _ in range(60):
        cm = A.Cam(eye, tuple(tgt), f=f, up=up)
        x, y = cm.pt(P); dd = cm.depth(tgt)
        if abs(x - sx) < .1 and abs(y - sy) < .1: break
        tgt = tgt + cm.r * (x - sx) / f * dd - cm.u * (y - sy) / f * dd
    return cm

def _s37_cam():
    return _aim((5.0, -44.5, 0.0), _pit().rim_pt(180, 1.0, 1.0), 540, 360, 2750.0)

def _s37_place():
    cm = _s37_cam(); P = _pit()
    r = P.render(cm, MEM_SUN)
    bg = Plane(); bg.rgb[:] = r["img"]; bg.a[:] = 1
    P.lip(bg, cm, MEM_SUN, 110, 250, n=900)
    return bg

def _s37_row(jaw=.75):
    """the row on the west rim as he saw it: mouths wide, sacs up, back-lit (silent: only the jaws move)"""
    cm = _s37_cam(); P = _pit(); row = Plane(); row.frog = True
    Lw = A.sun_dir(MEM_SUN); rim = A.sky_pal(MEM_SUN)["rim"]; glow = (A.sky_pal(MEM_SUN)["near"], .6)
    spec = [("c3", 0, .78), ("c5", 1, .8), ("c1", 2, .72), ("c4", 3, 1.0), ("c6", 4, .95)]
    for kind, i, sc in sorted(spec, key=lambda s_: -abs(s_[1] - 2)):
        phi = A.crowd_phi(i, step=14.0)
        kw = {"open": jaw}
        if kind == "c5": kw["lid"] = 1.0
        fr = A.Frog(kind, "lounge" if kind == "c1" else "lean", head=(0, 30, 0), face=A.FACE("shout", look=(0, -.8), **kw),
                    sac=.55 if kind != "c4" else 1.0, seed=i)
        M = _pit().crowd_spot(phi, .9 * A.SPECIES[kind]["scale"] * sc, 58, sc)
        fr.paint(row, cm, (M[0], M[1], A.SPECIES[kind]["scale"] * sc), Lw=Lw, fill_k=.9, rim=rim, glow=glow)
        if kind == "c1":       # C2 rides on C1's head
            O, Rm, s_ = M[0], M[1], A.SPECIES["c1"]["scale"] * sc
            fr2 = A.Frog("c2", "sit", head=(0, 22, 0), face=A.FACE("shout", open=jaw, look=(0, -.8)), sac=.5)
            top = np.array(O) + Rm @ (fr.hp((0, 2.42, .85)) * s_)
            fr2.paint(row, cm, (tuple(top), Rm, A.SPECIES["c2"]["scale"]), Lw=Lw, fill_k=.9, rim=rim, glow=glow)
    return row

def _s37_build(frog_on=True, jaw=.75, blink=False):
    bg = _place_cache("s37bg", _s37_place)
    row = _s37_row(jaw)
    layers = [(bg, {}), (row, {})]
    f2 = Plane()
    if frog_on:
        f2 = frog("frog2", "sit", "closed" if blink else "smile", vy=18, vp=-3, cx=560, cy=1010, ppu=170, head=(0, -6, 0),
                  Lw=(.5, .6, -.6), rim="#ffe0a0", fill_k=.9, face_kw=None if blink else dict(lid=.18, corners=.9, look=(0, .35)))
        layers.append((f2, {}))
    occl = np.clip(row.a + f2.a, 0, 1)
    Lp = dict(sun=(540, 120), glow=[(540, 40, 460, (1, .86, .58), .3, 1.5), (540, 0, 140, (1, .96, .82), .4, 2.0)],
              haze=[(420, 900, "#f4d6a0", .1)], bloom=(.82, .26, (1, .86, .6)), vig=.2, vig_col=(.12, .09, .06), sat=1.0, gmax=1.6)
    Lp["rays"] = dict(mask=(1 - occl) * (np.arange(H)[:, None] < 360), k=.2, length=.5, src=(540, 120), tint=(1, .86, .6))
    return layers, Lp, occl, dict(f2=f2, row=row), np.clip(f2.a + row.a, 0, 1)

def _s37_states():
    jobs = [(dict(), {"full": "full", "f2": "f2"}), (dict(frog_on=False), {"plate": "full"}), (dict(jaw=.4), {"rowB": "row"}),
            (dict(blink=True), {"f2b": "f2"})]
    return sprite_states("s37", _s37_build, jobs, deps=(_s37_build, _s37_row, _s37_place, _s37_cam, frog), v=3, median=40)

def _shaft(c, t, f):
    """the gold shaft sliding across the wall behind him (live: st['light']['shaft'] 0..1)"""
    if t <= 0: return
    x = -260 + 1300 * t
    path = skia.Path(); path.moveTo(x - 90, -40); path.lineTo(x + 140, -40); path.lineTo(x - 80, H * .78); path.lineTo(x - 420, H * .78); path.close()
    a = .32 * math.sin(math.pi * min(1, max(0, t))) ** .6
    p = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kScreen, Color=skia.Color4f(1, .84, .5, a),
                   MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 60))
    c.drawPath(path, p)

def shot37(c, f, st):
    S = _s37_states()
    jaw_b = (f // 16) % 2 == 1
    li = (st.get("light") or {}).get("shaft")
    t = float(li) if li is not None else prog(f, 3695, 40)
    shut = blink_on(st, "frog2") or (not st.get("beats") and blink_at(f, (S37_BLINK,)))
    with cam(c, st):
        C.put(c, S["plate"])
        if jaw_b: C.put(c, S["rowB"])
        _shaft(c, t, f)
        C.put(c, S["f2b" if shut else "f2"], dy=breath(f, 1.5, 100))
    motes(c, f, (80, 120, 1000, 1000), n=26, seed=37, col=(1, .9, .66), alpha=.5)

# ---------------------------------------------------------------- 38: high from the rim, his face shining up
def _s38_place():
    P = _pit()
    cm = _aim((1.5, -33.0, 3.0), (0.0, -46.0, 0.0), 540, 1000, 1500.0, up=(0, 0, -1))
    r = P.render(cm, MEM_SUN)
    bg = Plane(); bg.rgb[:] = r["img"]; bg.a[:] = 1
    bg.flat(ellipse(560, 880, 520, 620), "#ffd890", alpha=.35, blur=160)       # the gold pool he sits in
    return bg

def _s38_build(face="smile", shine=0.0, blink=False):
    bg = _place_cache("s38bg", _s38_place)
    info, fo = {}, []
    fkw = dict(look=(0, .35), lid=.2 if face == "smile" else .12, corners=.9 if face == "smile" else 1.0)
    if face == "bright": fkw.update(open=.18, brow=-10)
    f2 = frog("frog2", "lookup", "closed" if blink else face, vy=-24, vp=36, cx=540, cy=860, ppu=200, head=(0, -26, 0),
              Lw=(.3, .8, .2), rim="#ffe6a8", fill_k=.95, face_kw=None if blink else fkw, info_out=info, fr_out=fo)
    bg = frog_shadow(bg.copy(), fo, a=.8)
    if shine > 0 and not blink:            # the catch-lights growing (the beats' shine)
        for (ex, ey) in info.get("eyes", []):
            f2.flat(ellipse(ex - 14, ey - 16, 7 + 9 * shine, 7 + 9 * shine), "#ffffff", alpha=.95)
            f2.flat(ellipse(ex + 10, ey + 8, 3 + 4 * shine, 3 + 4 * shine), "#fff6e0", alpha=.8)
    Lp = dict(sun=(540, 300), glow=[(540, 700, 640, (1, .86, .58), .45, 1.5)], haze=[(200, 600, "#f4d6a0", .08)],
              bloom=(.74, .38, (1, .86, .6)), vig=.24, vig_col=(.1, .08, .06), sat=.96, gmax=1.6)
    return [(bg, dict(blur=3)), (f2, {})], Lp, f2.a, dict(f2=f2), f2.a

def _s38_states():
    jobs = [(dict(), {"rest": "full"}), (dict(face="bright", shine=.5), {"s1": "full"}), (dict(face="bright", shine=1.0), {"s2": "full"}),
            (dict(face="bright", shine=1.0, blink=True), {"blink": "full"})]
    return sprite_states("s38", _s38_build, jobs, deps=(_s38_build, _s38_place, frog, frog_shadow), v=2, median=40)

def shot38(c, f, st):
    S = _s38_states()
    b = blend_to(st, "frog2", "smile_shine")
    sm = (b if b is not None and st.get("beats") else prog(f, S38_SMILE, 12))
    sh = chan(st, "frog2", "shine", None)
    sh = sh if sh is not None else prog(f, 3777, 10)
    key = "rest" if sm < .5 else ("s1" if sh < .6 else "s2")
    if blink_on(st, "frog2") or (not st.get("beats") and blink_at(f, (3794,))): key = "blink"
    with cam(c, st):
        C.put(c, S[key], dy=breath(f, 1.5, 96))
    motes(c, f, (80, 300, 1000, 1500), n=24, seed=38, col=(1, .9, .66), alpha=.5)


# ============================================================================================== SHOT 1: low tracking at fern height, golden hour
S1_SUN = (260, 330)
S1_HOR = 850
S1_HOLE = (1000, 1760, 935, 1165)          # the pit's mouth in WORLD x: its near lip reaches the frogs as the camera tracks
S1_LW = (-.55, .55, -.62)                   # the low sun behind them, upper left
S1_RIM = "#ffd890"
S1_POS = dict(frog2=(665, 830, 150), frog1=(335, 715, 96))

def _s1_light(glow=True):
    L = dict(sun=S1_SUN, haze=[(300, 1000, "#ffd8a0", .12)], bloom=(.78, .32, (1, .86, .6)), vig=.16, vig_col=(.12, .08, .06), sat=.98, gmax=1.6)
    if glow: L["glow"] = [(S1_SUN[0], S1_SUN[1], 560, (1, .84, .56), .5, 1.5), (S1_SUN[0], S1_SUN[1], 170, (1, .97, .85), .7, 2.2)]
    else: L["vig"] = 0.0
    return L

def _s1_frog(kind, pose, blink=False, fall=False):
    x, y, ppu = S1_POS[kind]
    if kind == "frog2": face, fkw = "bright", dict(lid=.25, corners=.8)
    else: face, fkw = "smile", dict(lid=.55, corners=.5)
    if blink: face, fkw = "closed", None
    vy = -26 if pose == "leap" else -40
    return frog(kind, pose, face, vy=vy, vp=-4, cx=x, cy=y, ppu=ppu, Lw=S1_LW, rim="#ffe6b0" if kind == "frog1" else S1_RIM,
                fill_k=1.0 if kind == "frog1" else .85, face_kw=fkw,
                head=(0, -4, 0) if pose == "leap" else (0, 0, 0))

def _s1_build(part="full", pose="leap", blink=None, ox=0.0):
    back = _place_cache("s1back", lambda: _s1_back())
    if part == "plate":
        g = _place_cache("s1g", lambda: _s1_tile(0.0))
        Lp = _s1_light(True)
        Lp["rays"] = dict(mask=(np.arange(H)[:, None] < 860).astype(np.float32) * np.ones((1, W), np.float32), k=.35, length=.55, src=S1_SUN, tint=(1, .86, .6))
        return [(back, {}), (g, {})], Lp, None, {}
    if part in ("tileA", "tileB"):
        g = Plane(); C.forest_floor(g, ox=0.0 if part == "tileA" else 1080.0, horizon=S1_HOR, hole=S1_HOLE)
        return [(g, {})], _s1_light(False), g.a, dict(g=g)
    if part in ("fernA", "fernB"):
        fp = Plane(); off = 0 if part == "fernA" else 1080
        for i, (wx, h, s_) in enumerate(((-30, 360, 1), (130, 260, 2), (1240, 320, 3), (1420, 380, 4), (1900, 300, 5), (2120, 340, 6))):
            sx = wx - off
            if -300 < sx < 1380:
                C.fern(fp, (sx, 1990), (sx + (60 if wx < 600 else -60), 1990 - h - 300), w=120, col="#3e5424", seed=s_, alpha=1.0, blur=6)
        return [(fp, {})], _s1_light(False), fp.a, dict(fp=fp)
    g = _place_cache("s1g", lambda: _s1_tile(0.0))
    layers = [(back, {}), (g, {})]
    planes = {}
    f1 = _s1_frog("frog1", pose, blink == "frog1"); f2 = _s1_frog("frog2", pose, blink == "frog2")
    layers += [(f1, {}), (f2, {})]; planes.update(f1=f1, f2=f2)
    occl = np.clip(f1.a + f2.a, 0, 1)
    Lp = _s1_light(True)
    Lp["rays"] = dict(mask=(1 - occl) * (np.arange(H)[:, None] < 860), k=.35, length=.55, src=S1_SUN, tint=(1, .86, .6))
    if part == "frogs":          # the frogs' own pictures: the sun's haze and glow stay BEHIND them (no ghost, frog 1 opaque)
        Lp = dict(_s1_light(False), haze=[], bloom=(.86, .2, (1, .86, .6)), vig=0.0)
    return layers, Lp, occl, planes, occl

def _s1_back():
    p = Plane(); C.forest_back(p, horizon=S1_HOR, sun=S1_SUN); return p

def _s1_tile(ox):
    g = Plane(); C.forest_floor(g, ox=ox, horizon=S1_HOR, hole=S1_HOLE); return g

def _s1_states():
    jobs = [(dict(), {"full": "full"}), (dict(part="plate"), {"plate": "full"}), (dict(part="frogs"), {"f2_hop": "f2", "f1_hop": "f1"}),
            (dict(part="frogs", pose="sit"), {"f2_land": "f2", "f1_land": "f1"}),
            (dict(part="frogs", pose="sit", blink="frog2"), {"f2_blink": "f2"}), (dict(part="frogs", pose="sit", blink="frog1"), {"f1_blink": "f1"}),
            (dict(part="tileA"), {"tileA": "g"}), (dict(part="tileB"), {"tileB": "g"}),
            (dict(part="fernA"), {"fernA": "fp"}), (dict(part="fernB"), {"fernB": "fp"})]
    return sprite_states("s1", _s1_build, jobs, deps=(_s1_build, _s1_frog, _s1_back, _s1_tile, _s1_light, C.forest_floor, C.forest_back, frog),
                         v=2, median=40)

def _shadow_sprite(rx, ry, a=.5):
    def mk():
        q = Plane(); q.flat(ellipse(540, 960, rx, ry), (.22, .16, .12), alpha=a, blur=ry * .7)
        return {"sh": C.sprite_of(np.clip(q.rgb, 0, 1), q.a, pad=3)}
    return C.kept("shadow_%d_%d_%d" % (rx, ry, int(a * 100)), mk, v=1)["sh"]

def _nocam_pan(st):
    """the camera without pan_x (shot 1 tracks by sliding its own layers)"""
    s2 = dict(st); cm = dict(st.get("camera") or {}); px = float(cm.pop("pan_x", 0.0) or 0.0); s2["camera"] = cm
    return s2, px

def shot1(c, f, st):
    S = _s1_states()
    s2, px = _nocam_pan(st)
    if not st.get("beats"): px = 0.0
    with cam(c, s2):
        C.put(c, S["plate"])                                       # back + the floor at pan 0, no frogs (the tiles cover the floor)
        C.put(c, S["tileA"], dx=-px); C.put(c, S["tileB"], dx=1080 - px)
        for kind, sk, ox in (("frog1", "f1", 335), ("frog2", "f2", 665)):
            a = (st.get("actors") or {}).get(kind) or {}
            d = cur(st, kind) or ("land_34R" if 58 <= f < 104 else "hop_34R")
            dy = float(a.get("dy") or 0.0)
            land = d.startswith("land")
            key = sk + ("_land" if land else "_hop")
            if land and blink_on(st, kind): key = sk + "_blink"
            gy = 1085 if kind == "frog2" else 885; w = 210 if kind == "frog2" else 140
            shs = _shadow_sprite(w, int(w * .16), .55)
            k_ = max(.25, 1 - abs(dy) / 220.0)
            C.put(c, shs, dx=ox - 540, dy=gy - 960, alpha=k_)
            C.put(c, S[key], dy=dy)
        C.put(c, S["fernA"], dx=-1.6 * px); C.put(c, S["fernB"], dx=1080 - 1.6 * px)
    motes(c, f, (60, 200, 1020, 900), n=26, seed=1, col=(1, .9, .66), alpha=.5)


# ============================================================================================== SHOT 2: hang-time over the black (side view at the lip)
S2_SUN = (230, 380)
S2_LW = (-.6, .5, -.6)
S2_LEAF = (880, 470)

def _s2_place():
    p = Plane(); C.forest_back(p, horizon=660, sun=S2_SUN, seed=2)
    # the far rim of the pit: a moss band, then the mouth falls away into black-umber
    p.flat(poly([(-60, 650), (1140, 650), (1140, 700), (-60, 700)]), "#8a8a44", blur=3)
    C.grass_fringe(p, [(-60, 664), (540, 656), (1140, 664)], (-.4, -.6, .7), (0, -1, 0), "#ffd890", h=24, n=170, col="#6a7a34", seed=2)
    p.grad(poly([(-60, 694), (1140, 694), (1140, 2000), (-60, 2000)]), [(0, "#7a5630"), (.08, "#2a1c12"), (.3, "#0c0806"), (1, "#050304")], (0, 694), (0, 1500))
    r_ = np.random.default_rng(2)
    for k in range(16):        # roots and strata on the far wall, barely lit
        y = 710 + r_.uniform(0, 200); x = r_.uniform(0, 1080)
        p.stroke([(x, y), (x + r_.uniform(-80, 80), y + r_.uniform(40, 160))], 5, 1, "#4a3420", alpha=.5)
    # the far wall below them: damp strata catching a little light, roots hanging in tendrils, the cool depth at the bottom
    for k in range(12):
        y = 760 + k * 95 + r_.uniform(-20, 20); a_ = max(.08, .35 - k * .025)
        pts = [(x, y + 14 * math.sin(x / 130.0 + k) + 6 * math.sin(x / 41.0)) for x in np.linspace(330, 1140, 18)]
        p.stroke(pts, 10 - k * .4, 6, "#5a4028", alpha=a_)
        p.stroke([(x, y_ - 5) for x, y_ in pts], 2, 2, "#c89a68", alpha=a_ * .7)
    for k in range(18):
        x = r_.uniform(380, 1080); y0 = r_.uniform(700, 1100); ln = r_.uniform(160, 460); sw = r_.uniform(10, 30)
        pts = [(x + sw * math.sin(t * 5 + k), y0 + t * ln) for t in np.linspace(0, 1, 10)]
        p.stroke(pts, r_.uniform(6, 12), 2, "#4a3220", alpha=.9, taper=(0, .9))
        p.stroke([(x_ - 2, y_) for x_, y_ in pts[:6]], 1.6, 1, "#d8a870", alpha=.45, taper=(0, .9))
    for k in range(40):
        x, y = r_.uniform(360, 1080), r_.uniform(760, 1600); rr = r_.uniform(5, 14)
        form(p, ellipse(x, y, rr, rr * .7), "#4a3c30", light=(-.4, -.6, .7), shade="#1e1610", core=.1, ink=2, R=rr * .4)
        if r_.random() < .25: p.flat(ellipse(x - rr * .3, y - rr * .3, rr * .2, rr * .14), "#ffe0b0", alpha=.35)        # a damp glint
    p.flat(poly([(-60, 1500), (1140, 1500), (1140, 2000), (-60, 2000)]), "#26305a", alpha=.32, blur=160)                 # the cool depth
    # the near lip at the left: the moss top and the cut earth face, falling away
    lip = [(-60, 1010), (200, 1005), (300, 1015), (342, 1050), (350, 1300), (330, 1700), (310, 2000), (-60, 2000)]
    p.grad(poly(lip), [(0, "#7a5a34"), (.15, "#3a2a1a"), (1, "#120c08")], (0, 1010), (0, 1600))
    p.grad(poly([(-60, 980), (200, 972), (320, 990), (350, 1030), (342, 1060), (-60, 1050)]), [(0, "#b8a858"), (1, "#5a6a2c")], (0, 970), (0, 1060))
    C.grass_fringe(p, [(-60, 985), (200, 978), (310, 992), (345, 1025)], (-.4, -.6, .7), (0, -1, 0), "#ffd890", h=46, n=90, col="#5a6a2c", seed=5)
    p.stroke([(342, 1050), (350, 1300), (330, 1700)], 3, 2, "#ffcf8a", alpha=.35)
    return p

def _leap_legs():
    """hang-time legs that read as FROG legs: hips back, knees bent out to the sides, the webbed feet trailing"""
    j = {}
    for k, sg, dy in (("L", 1, .9), ("R", -1, -.7)):          # one leg trailing high, the other low: two legs, not one cone
        j[k] = dict(knee=(sg * 1.7, 1.3 + dy * .5, -2.1), ankle=(sg * 1.3, 1.1 + dy, -3.1), foot=(sg * 1.7, 1.0 + dy * 1.3, -4.0),
                    fdir=(sg * .5, dy * .3, -1.0), spread=1.4)
    return j

def _s2_frog(kind, st_):
    """st_: rest / down / turn (frog 2's shrug-smile, frog 1's wide eyes at him). Opaque, front-filled, pupils always showing."""
    if kind == "frog2":
        face, fkw, head = {"rest": ("calm", dict(lid=.2), (0, 0, 0)), "down": ("wide", dict(lid=0, look=(0, -.55), open=0), (0, 10, 0)),
                           "turn": ("smile", dict(lid=.2, corners=.9, look=(-.55, .35)), (-10, -4, 4))}[st_]
        return frog("frog2", "leap", face, vy=-40, vp=8, cx=650, cy=800, ppu=112, head=head, joints=_leap_legs(), Lw=(-.2, .6, .75),
                    rim="#ffd890", fill_k=1.0, face_kw=fkw)
    face, fkw, head = {"rest": ("calm", dict(lid=.4), (0, 0, 0)), "down": ("wide", dict(lid=0, look=(0, -.55), open=0), (0, 10, 0)),
                       "turn": ("wide", dict(look=(.6, -.3)), (10, 6, 0))}[st_]
    return frog("frog1", "leap", face, vy=-36, vp=8, cx=420, cy=600, ppu=90, head=head, joints=_leap_legs(), Lw=(-.2, .6, .75),
                rim="#ffe6b0", fill_k=1.0, face_kw=fkw)

def _s2_build(f2="rest", f1="rest", leaf=False, part="full"):
    bg = _place_cache("s2bg", _s2_place)
    if leaf:
        lp = Plane(); C.oak_leaf(lp, 590, 960, 1.5, -30)
        return [(lp, {})], dict(sun=S2_SUN, haze=[], vig=0.0, sat=1.0), lp.a, dict(lp=lp)
    b1 = _s2_frog("frog1", f1); b2 = _s2_frog("frog2", f2)
    occl = np.clip(b1.a + b2.a, 0, 1)
    Lp = dict(sun=S2_SUN, glow=[(S2_SUN[0], S2_SUN[1], 520, (1, .84, .56), .32, 1.5), (S2_SUN[0], S2_SUN[1], 160, (1, .97, .85), .5, 2.2)],
              haze=[(300, 700, "#ffd8a0", .06)], bloom=(.82, .28, (1, .86, .6)), vig=.18, vig_col=(.1, .07, .05), sat=1.0, gmin=.8, gmax=1.0)
    Lp["rays"] = dict(mask=(1 - occl) * (np.arange(H)[:, None] < 900), k=.3, length=.5, src=S2_SUN, tint=(1, .86, .6))
    if part == "plate":
        Lp["rays"] = dict(Lp["rays"], mask=(np.arange(H)[:, None] < 900) * np.ones((1, W), np.float32))
        return [(bg, {})], Lp, None, {}
    if part == "frogs":          # the frogs' own pictures: no haze or glow over them (frog 1 opaque, not a ghost)
        Lp = dict(sun=S2_SUN, haze=[], bloom=(.86, .2, (1, .86, .6)), vig=0.0, sat=1.0)
    return [(bg, {}), (b1, {}), (b2, {})], Lp, occl, dict(f1=b1, f2=b2), occl

def _s2_states():
    jobs = [(dict(), {"full": "full"}), (dict(part="plate"), {"plate": "full"}), (dict(part="frogs"), {"f2_rest": "f2", "f1_rest": "f1"}),
            (dict(f2="down", f1="down", part="frogs"), {"f2_down": "f2", "f1_down": "f1"}),
            (dict(f2="turn", f1="turn", part="frogs"), {"f2_turn": "f2", "f1_turn": "f1"}), (dict(leaf=True), {"leaf": "lp"})]
    return sprite_states("s2", _s2_build, jobs, deps=(_s2_build, _s2_frog, _leap_legs, _s2_place, C.oak_leaf, C.forest_back, frog), v=3, median=38)

def _leaf_put(c, item, x, y, rot, s=1.0):
    img, (x0, y0) = item
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); c.translate(-590, -960); C.put(c, item); c.restore()

def shot2(c, f, st):
    S = _s2_states()
    def key(kind, sk):
        d = cur(st, kind) or ""
        if "shrug" in d or "wide" in d: return sk + "_turn"
        if "lookdown" in d: return sk + "_down"
        if not st.get("beats"): return sk + ("_turn" if f >= 228 else "_down" if f >= 188 else "_rest")
        return sk + "_rest"
    with cam(c, st):
        C.put(c, S["plate"])
        C.put(c, S[key("frog1", "f1")]); C.put(c, S[key("frog2", "f2")])
        t = f - 155
        _leaf_put(c, S["leaf"], S2_LEAF[0] + 14 * math.sin(t * .06), S2_LEAF[1] + t * .45, -30 + 16 * math.sin(t * .05))
    motes(c, f, (60, 200, 1020, 900), n=22, seed=2, col=(1, .9, .66), alpha=.5)


# ============================================================================================== SHOT 3: top-down into the pit mouth
S3_C = (540, 900)            # the ring's centre on screen (the vanishing point of the fall)

def _s3_place():
    P = _pit()
    cm = A.Cam((0.4, 30.0, 0.6), (0.0, -46.0, 0.0), up=(0, 0, -1), f=1500.0, cx=540, cy=900)
    r = P.render(cm, 12)
    bg = Plane(); bg.rgb[:] = r["img"]; bg.a[:] = 1
    P.lip(bg, cm, 12, 0, 360, n=1400)
    bg.flat(ellipse(540, 900, 300, 300), "#080606", alpha=.8, blur=110)          # the well goes dark: the floor is not seen yet
    r_ = np.random.default_rng(3)
    for k in range(16):       # fern tips leaning in over the rim
        a = r_.uniform(0, 2 * math.pi); R0 = 760
        bx, by = 540 + R0 * math.cos(a), 900 + R0 * math.sin(a) * 1.05
        tx, ty = 540 + 520 * math.cos(a + r_.uniform(-.2, .2)), 900 + 520 * math.sin(a) * 1.05
        C.fern(bg, (bx, by), (tx, ty), w=70, col=mix("#5a7a30", "#c0b060", r_.uniform(0, .5)), seed=k, alpha=.95, blur=1.5)
    return bg

def _s3_build(part="all"):
    bg = _place_cache("s3bg", _s3_place)
    if part == "plate":
        return [(bg, {})], _s3_L(), None, {}
    Lw = (-.6, .7, -.3)
    f2 = frog("frog2", "splat", "wide", vy=0, vp=62, cx=670, cy=690, ppu=118, head=(0, -30, 0), Lw=Lw, rim="#ffd890", fill_k=.95,
              face_kw=dict(look=(0, .5), corners=.4, open=.25))
    f1 = frog("frog1", "splat", "gasp", vy=18, vp=62, cx=360, cy=960, ppu=104, head=(0, -30, 0), Lw=Lw, rim="#ffd890", fill_k=.95,
              face_kw=dict(look=(0, .5)))
    lp = Plane(); C.oak_leaf(lp, 590, 960, 1.1, -20, light=(-.4, -.6, .7))
    occl = np.clip(f1.a + f2.a, 0, 1)
    return [(bg, {}), (f1, {}), (f2, {}), (lp, {})], _s3_L(), occl, dict(f1=f1, f2=f2, lp=lp), occl

def _s3_L():
    return dict(sun=(200, -100), glow=[(300, 120, 700, (1, .86, .58), .35, 1.5)], haze=[(0, 500, "#ffd8a0", .06)],
                bloom=(.82, .28, (1, .86, .6)), vig=.22, vig_col=(.06, .05, .08), sat=1.0, gmin=.8, gmax=1.2)

def _s3_states():
    return sprite_states("s3", _s3_build, [(dict(), {"full": "full", "f1": "f1", "f2": "f2", "leaf": "lp"}), (dict(part="plate"), {"plate": "full"})],
                         deps=(_s3_build, _s3_place, _s3_L, C.oak_leaf, frog), v=2, median=34)

def _s3_plate():
    """the plate without the frogs and the leaf: the full picture with their pixels covered by the pit around them is not
    needed: they are inside the dark well, so the plate is the full picture under the sprites drawn at depth 0 (they cover it)"""
    return None

def shot3(c, f, st):
    S = _s3_states()
    with cam(c, st, drift=False):
        C.put(c, S["plate"])
        for kind, sk, x0, y0, x1, y1, lag in (("frog1", "f1", 360, 960, 480, 940, 6), ("frog2", "f2", 670, 690, 590, 850, 0)):
            d = chan(st, kind, "depth", None)
            if d is None: d = ease_in((f - 252 - lag) / 70.0)
            d = max(0.0, min(1.0, d))
            s_ = 1.0 - .4 * d
            C.put_scaled(c, S[sk], s_, x0, y0, dx=(x1 - x0) * d, dy=(y1 - y0) * d)
        t = f - 252; dl = ease_in(t / 90.0)
        ang = t * 6.0; rr = 110 * (1 - .5 * dl)
        lx, ly = 830 - 200 * dl + rr * math.cos(math.radians(ang)), 400 + 380 * dl + rr * .6 * math.sin(math.radians(ang))
        c.save(); c.translate(lx, ly); c.rotate(ang * 1.2); c.scale(1 - .35 * dl, 1 - .35 * dl); c.translate(-590, -960); C.put(c, S["leaf"]); c.restore()


# ============================================================================================== SHOT 47: she climbs out into the sunrise (frame 1's camera)
S47_SUN = (260, 330)
S47_LIP = 1170
S47_L, S47_RD, S47_RIMC = (-.5, -.45, .75), (-.6, -.8, 0), "#ffd8a0"

def _s47_back():
    p = Plane(); C.forest_back(p, horizon=820, sun=S47_SUN, sky=C.SUNRISE_SKY, seed=47, trunk_col="#6a5a7a", far_col="#c8a0a0")
    # the far rim's moss, then the pit's mouth falling dark behind her (blue-violet below, the sunrise on its far lip)
    g = Plane(); C.forest_floor(g, ox=300, horizon=820, near=1200, palette=("#d0b878", "#8a8a48", "#4a5030"), litter=10)
    p.rgb = g.rgb + p.rgb * (1 - g.a[..., None]); p.a = np.maximum(p.a, g.a)
    p.grad(spline([(-60, 965), (300, 935), (780, 935), (1140, 965), (1140, 1240), (-60, 1240)], t=.5),
           [(0, "#a07858"), (.18, "#3a3048"), (1, "#141224")], (0, 935), (0, 1180))
    p.stroke([(-60, 965), (300, 935), (780, 935), (1140, 965)], 4, 4, "#ffd8a0", alpha=.6)
    return p

def _s47_front():
    """the near rim at the lens: moss from the lip to the bottom of the frame, grass along the lip"""
    p = Plane()
    lip = [(x, S47_LIP + 10 * math.sin(x / 90.0)) for x in np.linspace(-60, 1140, 30)]
    m = p.grad(poly(lip + [(1140, 2000), (-60, 2000)]), [(0, "#a8a058"), (.2, "#6a7a38"), (1, "#2a3420")], (0, S47_LIP), (0, 1900)).full()
    r_ = np.random.default_rng(47)
    for _ in range(140):
        x, y = r_.uniform(-40, 1120), S47_LIP + (1900 - S47_LIP) * r_.uniform(0, 1) ** 1.3; s_ = .4 + (y - S47_LIP) / 700
        p.flat(ellipse(x, y, 60 * s_, 18 * s_), mix("#6a7a38", "#d8d088", r_.uniform(0, .6)), alpha=.5, blur=4 * s_, clip=m)
    for _ in range(8):
        x, y = r_.uniform(-40, 1120), S47_LIP + 30 + (1900 - S47_LIP) * r_.uniform(0, 1) ** 1.2; s_ = .5 + (y - S47_LIP) / 600
        col = mix("#b8743a", "#e8b050", r_.uniform(0, 1))
        form(p, ellipse(x, y, 22 * s_, 8 * s_, r_.uniform(0, 180)), col, light=(-.4, -.6, .7), shade=mix(col, "#3a2010", .55), core=.1, ink=1.6 * s_, R=5 * s_, clip=m)
    C.grass_fringe(p, lip, (-.4, -.6, .7), (0, -1, 0), "#ffd890", h=30, n=150, col="#6a7a34", seed=471)
    for k, (x, h) in enumerate(((-20, 520), (1110, 480))):          # soft fern fronds at the edges (frame 1's)
        C.fern(p, (x, 1990), (x + (90 if x < 500 else -90), 1990 - h), w=120, col="#3e5424", seed=k + 40, blur=6)
    return p

def _s47_climber(p, up=False, fore=None):
    """p: the body behind the near lip; fore: the forearms and ball hands resting ON the lip (drawn over the near moss)"""
    fore = fore if fore is not None else p
    L, rd, rimc = S47_L, S47_RD, S47_RIMC
    hx, hy, r = (470, 700, 172) if up else (470, 930, 172)
    sp = (dict(eyes="open", lid=.3, brows="up", mouth="smile", look=(-.15, -.2), mouth_lat=-30, tilt=-4) if up else
          dict(eyes="open", lid=.12, brows="up", mouth="o", look=(-.3, -.45), mouth_lat=-30, mouth_w=.6))
    C.dressed(p, "climber", hx, hy, r, 14, 4 if up else -6, sp, L, rd, rimc, ink=13, bottom=4.2 if up else 3.0, head=False)
    hands = ((170, S47_LIP + 20), (760, S47_LIP + 26)) if up else ((250, S47_LIP + 40), (700, S47_LIP + 46))
    for sg, (hxx, hyy) in zip((-1, 1), hands):
        sh = (hx + sg * r * 1.05, hy + r * 1.35)
        el = (hx + sg * r * 1.45, S47_LIP + 10) if not up else None
        if el is not None:      # elbows on the rim: forearm flat along the lip
            K.arm(fore, el, (hxx, hyy), C.JACKET, L, r * .3, rim=rimc, rim_dir=rd, ink=12, bend=0)
        else:
            K.arm(fore, sh, (hxx, hyy), C.JACKET, L, r * .27, rim=rimc, rim_dir=rd, ink=12, bend=-.12 * sg)
        C.ball_hand(fore, hxx, hyy - r * .12, r * .3, L, rd, rimc, ink=12)
    C.climber_head(p, hx, hy, r, 14, 4 if up else -6, sp, L, rd, ink=13, rimc=rimc)
    D.silhouette_rim(p, (-.6, -.8), rimc, width=12, k=.7)

def _s47_build(up=False, lids=None):
    back = _place_cache("s47back", _s47_back)
    front = _place_cache("s47front", _s47_front)
    fig, fore = Plane(), Plane(); _s47_climber(fig, up, fore)
    fkw = dict(lid=.3 if lids is None else lids, corners=.5, look=(.3, .2))
    f2 = frog("frog2", "sit", "watch" if (lids is None or lids < .9) else "closed", vy=34, vp=-2, cx=915, cy=S47_LIP - 50, ppu=50,
              Lw=(-.6, .5, -.6), rim="#ffd890", fill_k=.85, face_kw=fkw if (lids is None or lids < .9) else None)
    contact(front, 920, S47_LIP + 22, 80, 12, a=.5)
    occl = np.clip(fig.a + f2.a + fore.a, 0, 1)
    Lp = dict(sun=S47_SUN, glow=[(S47_SUN[0], S47_SUN[1], 600, (1, .82, .56), .5, 1.5), (S47_SUN[0], S47_SUN[1], 170, (1, .97, .86), .7, 2.2)],
              haze=[(300, 1000, "#ffd8a8", .1)], bloom=(.78, .32, (1, .86, .62)), vig=.16, vig_col=(.12, .08, .08), sat=1.0, gmax=1.5)
    Lp["rays"] = dict(mask=(1 - occl) * (np.arange(H)[:, None] < 900), k=.35, length=.55, src=S47_SUN, tint=(1, .86, .62))
    return [(back, {}), (fig, {}), (front, {}), (fore, {}), (f2, {})], Lp, occl, dict(fig=fig, f2=f2), f2.a

def _s47_states():
    jobs = [(dict(), {"elbows": "full"}), (dict(up=True), {"rise": "full"}), (dict(up=True, lids=.65), {"rise_half": "f2"}),
            (dict(up=True, lids=1.0), {"rise_shut": "f2"})]
    return sprite_states("s47", _s47_build, jobs, deps=(_s47_build, _s47_back, _s47_front, _s47_climber, C.dressed, C.climber_head,
                         C.forest_back, C.forest_floor, frog), v=1, median=40)

def shot47(c, f, st):
    S = _s47_states()
    up = swapped(st, "climber", "rise_out", 4841, f)
    a = (st.get("actors") or {}).get("climber") or {}
    dy = float(a.get("dy") or 0.0) if up else 0.0
    lids = chan(st, "frog2", "lids", None)
    if lids is None: lids = math.sin(math.pi * min(1, max(0, (f - 4861) / 14.0))) if 4861 <= f < 4875 else 0.0
    with cam(c, st):
        if not up: C.put(c, S["elbows"])
        else:
            C.put(c, S["rise"], dy=0)                  # the rise settles by sliding the whole kept frame would move the set: so dy only
            if lids > .8: C.put(c, S["rise_shut"])
            elif lids > .35: C.put(c, S["rise_half"])
    motes(c, f, (60, 200, 1020, 1000), n=26, seed=47, col=(1, .9, .68), alpha=.5)


SHOTS = {1: shot1, 2: shot2, 3: shot3, 30: shot30, 31: shot31, 32: shot32, 33: shot33, 34: shot34, 35: shot35, 36: shot36, 37: shot37, 38: shot38,
         42: shot42, 43: shot43, 44: shot44, 45: shot45, 46: shot46, 47: shot47}
