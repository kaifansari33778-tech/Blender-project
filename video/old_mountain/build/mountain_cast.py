"""mountain_cast.py - THE SHARED CAST FILE of old_mountain (UNLEARN, 'The Three-Year Hill', a Korean folktale). OWNER: Artist A.
B and C import it READ-ONLY (import mountain_cast as MC) and ask A for changes in build/requests_to_A.md. Built on
agents/artist/kit/depthlight.py. The helpers in the first part are COPIED from video/dog_farmer/build/dog_cast.py by the Director on
2026-12-11 (unchanged): Cam, form_m, the ball head and face (draw_face), hair on the ball, beanie, short beard, flat cap, bean, arms,
folds, mottle, knit, fonts (doodle.face, no Windows paths), clouds, Keeper (kept-picture cache keyed on THIS file's hash + depthlight.py +
the caller's own files), sprite_of, put, grade_params / grade_fixed / finish / light_pass (one fixed grade per shot), the source-tag plate,
restore(), grade_clamp() (black point <= .05, gamma .45-2.6), keep_mix() (mix painted colours back inside a mask after the warm grade),
HSPEC and ball().

STATUS: Director stub. CAST_READY = False, PASS_READY = False, ROOM_READY = False. The helpers, PAL, SECTION_BG, the continuity
switches, the jupan bead states, the TOPDOWN lock and the camera / light-state names are real; every cast function and both layouts
raise NotImplementedError until A delivers. When A sets CAST_READY = True the API is FROZEN (dog_farmer lesson): additions only, every
change logged below, because each edit changes this file's hash and re-bakes B's and C's kept pictures.

CHANGES (newest last):
  Director 2026-12-11  stub: helpers (from dog_cast.py), PAL, SECTION_BG, switches (CHEEKS, HEALTH, AGE, CLOTHES, STAINS_MAX, QUILT,
                       BOY_AGE), the jupan (JUPAN_RODS, jupan_state()), TOPDOWN_LOCK, PASS_CAMS / PASS_TOD, ROOM_CAMS / ROOM_TOD.

API TO BUILD (A; names fixed by the shot list, ../shotlist_full.json + ../artist_requests.md):
  old_man(p, hx, hy, r, yaw, pitch, spec, L, rd, cheeks='pink', health='well', age='now', clothes='outdoor', stains=0,
          pose=..., arms=[...], stick=None, bundle=False, jupan=None, **hooks) -> anchors (head (hx, hy, r), eyes, chest, hands [(x, y, hr)],
          mask)
       about 70, small, thin, slightly stooped; white ball head, flat face; LONG DROOPING WHITE BROWS past the eye corners, thin white
       goatee and long thin moustache drawn on the face, heavy lids; TWO PINK CHEEK OVALS (fixed design marks, not a reaction tint):
       cheeks in CHEEKS = pink (to 'white' f553) | drained (from the drain on 'white' to the bolt upright) | returned (from 'wide' f3430 on).
       white topknot (sangtu) under a BLACK HORSEHAIR HEADBAND (manggeon): his one hat, never off.
       clothes in CLOTHES = outdoor (off-white hemp baji-jeogori, long ribbon tie, pale grey durumagi, straw sandals, bottari bundle on the
       back, the jupan tucked in the sash, wooden walking stick) | bed (white undergarments, the headband, barefoot) | later (clean white
       jeogori and a grey vest on the porch and at the stone, years later).
       health in HEALTH = well | shaken (walk home) | weak (in bed) | frail (from 'weaker': hollow cheeks, thin neck, sunken eyes, the quilt
       flatter) | strong (from 'wide': chin up, eyes bright). age in AGE = now | later (whiter beard, a little more stooped, same face).
       stains = 0..STAINS_MAX grass stains on the white bed clothes (0 at the trust fall, 1 after the first roll, 2, 3 = green-striped).
       White on white: every white garment gets a warm rim, a cool core shadow and 2-4 fold lines so it never merges with the ball head
       into one flat white (RULEBOOK lesson).
  boy(p, hx, hy, r, yaw, pitch, spec, L, rd, age='boy', pose=..., arms=[...], jupan=None, under_quilt=False) -> anchors
       about 9; ONE LONG BRAID down the back (daenggi-meori) with a small RED RIBBON at its end (his one accent, it flicks on head turns);
       oatmeal jeogori, soft brown vest, baji, straw sandals; big round eyes, one brow lifts higher (thinking). age in BOY_AGE = boy |
       grown (about 25, the braid now a topknot with a headband, same face, on the porch in 47).
  son(...), daughter_in_law(...), granddaughter(...)   straight and sincere, never comic: son about 45, topknot + headband, plain brown
       jeogori; daughter-in-law about 40, low bun (jjok) with a long binyeo pin, dark blue chima, pale apron; granddaughter about 5,
       two pigtails.
  villager(kind, ...)  kind in VILLAGERS = jige_farmer (tall, straw hat, A-frame with firewood) | grandma_a, grandma_b (white chima, buns,
       laundry bats, basket) | peddler (bobusang: wide straw hat with a white cotton tuft each side, pack frame) | child_a, child_b.
  modern(kind, ...)    kind in MODERN = diag_man (about 50, grey cardigan) | diag_woman (about 50, teal rain jacket, trainers) |
       layoff_woman (about 35; outfit 'blouse' | 'apron' = rust apron) | customer. Both diagnosis figures wear the SAME plain white
       hospital wristband and hold the SAME blank folded letter (no writing, no logo).
  jupan(p, x, y, w, ang, L, rd, state=jupan_state(...), second=False) -> anchors (rod ends, bead centres)
       the old man's wooden Korean abacus, NO characters on it. Two rods: the YEARS rod with 12 big dark beads, the MONTHS rod with 12 small
       light beads; a bead pushed UP (toward the top bar) is counted. Readability test FIRST (lead decision 9): the bed and boy frames at
       270x480; if the beads do not read, JUPAN_FALLBACK = True: one rod of 12 big beads at about 45 % of the frame width, months shown
       as the top counted bead slid part-way down (11/12, 10/12 of a step).
  quilt(...) the ibul in warm persimmon orange, padded, soft pattern-free; yo mattress (pale); begae pillow with embroidered round
       end-caps; soban with a porridge bowl (steam on|off); walking stick; bottari; straw sandals; laundry basket and bats; jige.
       the modern props: blank folded letter, cardboard box of desk things (a mug, a plant, a lamp: no logos), the box-as-stall-counter,
       a paper food tray.
  Pass()  ONE 3D layout: the village at the foot (choga houses with low stone walls, the stream with washing stones, onggi jars, the
       persimmon tree, a pair of jangseung at the village entrance), the long grassy slope with the footpath (NEVER a round mound: a pass
       with a path and pines at the ridge), THE ONE GREY STONE a third of the way down in the path, the seonangdang cairn and cloth-tied
       tree at the crest (drawn straight, never in a gag's foreground), layered ridges in haze. The old man's house (thatched, maru porch,
       paper doors, the daetdol step stone) is in it. Pass().cam(name) for name in PASS_CAMS; Pass().render(cam, tod) for tod in PASS_TOD.
  Room()  ONE 3D layout: his ondol room: yellow oiled-paper floor, the hanji sliding door with its lattice (it slides: door=0..1), the
       byeongpung with plain plum branches, the yo, the ibul, the begae, the soban. Room().cam(name) for ROOM_CAMS; render(cam, tod).
  TOPDOWN_LOCK: the one top-down composition shared by Pass FOOT_TOPDOWN (4, 45), Room BED_TOPDOWN (21-23, 58) and C's modern bed (53):
       same lens height, same body position and size, same jupan / letter position. Only the ground, the light and the face change.
No grain anywhere. No readable text in any picture (captions and the three source tags only). No numbers or calendars on screen."""
CAST_READY = False
PASS_READY = False
ROOM_READY = False
import sys, math, os
import numpy as np, cv2, skia

KIT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))), "agents", "artist", "kit")
if KIT not in sys.path: sys.path.insert(0, KIT)
import depthlight as D
from depthlight import Plane, form, ellipse, spline, poly, rast, mix, Mask

W, H = D.W, D.H
INK = (0.20, 0.15, 0.17)          # warm tinted ink: after the bucket tone curve it lands near the reference line (33,26,29)
PUPIL = D.INK
RIM = "#ffcf8a"


# ====================================================================== small helpers
def v3(*a): return np.array(a, np.float64)
def unit(v):
    v = np.asarray(v, np.float64); n = np.linalg.norm(v); return v / n if n > 1e-12 else v
def rotv(v, axis, deg):
    """rotate vector v about axis (Rodrigues)"""
    k = unit(axis); a = math.radians(deg); v = np.asarray(v, float)
    return v * math.cos(a) + np.cross(k, v) * math.sin(a) + k * (k @ v) * (1 - math.cos(a))

def hull(pts):
    pts = np.asarray(pts, np.float32)
    h = cv2.convexHull(pts.reshape(-1, 1, 2)).reshape(-1, 2)
    return poly([tuple(map(float, p)) for p in h])

def mask_path(a, x0=0, y0=0, thr=.5):
    """raster alpha -> skia path (outer contours + holes)"""
    m = (a > thr).astype(np.uint8)
    cs, _ = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
    for c in cs:
        c = c.reshape(-1, 2)
        if len(c) < 3: continue
        c = cv2.approxPolyDP(c.reshape(-1, 1, 2).astype(np.float32), .6, True).reshape(-1, 2)
        if len(c) < 3: continue
        p.moveTo(float(c[0][0] + x0 + .5), float(c[0][1] + y0 + .5))
        for q in c[1:]: p.lineTo(float(q[0] + x0 + .5), float(q[1] + y0 + .5))
        p.close()
    return p

def full_mask(a):
    """a full-frame alpha as a Mask"""
    return Mask(a.astype(np.float32), 0, 0)

def form_m(pl, m, col, light=(-.5, -.6, .65), shade=None, core=.08, core_soft=1.2, grad=.55, bounce=None, bounce_k=.35,
           rim=None, rim_k=1.0, rim_dir=None, rim_px=10, spec=None, env=None, ink=12, ink_col=INK, ao=0.0, ao_r=18,
           ao_col=(.35, .28, .32), R=None, smooth=.22, normals=None, alpha=1.0):
    """depthlight.form() for a Mask (built per pixel). normals: optional (h,w,3) array in the mask's box."""
    if ao:
        o = cv2.GaussianBlur(m.a, (0, 0), ao_r * .5)
        pl.multiply(Mask(np.clip(o * 1.6, 0, 1) * ao, m.x0, m.y0), ao_col)
    n = normals if normals is not None else D.dome(m, R, smooth)
    L = D.norm3(light)
    ndl = n[..., 0] * L[0] + n[..., 1] * L[1] + n[..., 2] * L[2]
    base = np.array(D.C(col), np.float32)
    sh = np.array(D.C(shade) if shade is not None else D.mul(col, (.58, .52, .64)), np.float32)
    s = D.smoothstep(-0.7, 1.0, ndl)[..., None]
    lit = base * (1 - grad * 0.32 + grad * 0.5 * s)
    if env is not None:
        e = D.ramp(np.clip(n[..., 1] * .5 + .5, 0, 1), [(0, env[0]), (.55, env[1]), (1, env[2])])
        lit = lit * .45 + e * .55
    if core is not None:
        hard = D.smoothstep(core - core_soft * .02, core + core_soft * .02, ndl)[..., None]
        shadow = sh * (0.85 + 0.25 * s)
        if bounce is not None:
            bb = np.clip(-(n[..., 0] * L[0] + n[..., 1] * L[1]) / (np.hypot(L[0], L[1]) + 1e-6), 0, 1) * (1 - n[..., 2]) ** 1.5
            shadow = shadow + (np.array(D.C(bounce), np.float32) - shadow) * (bb[..., None] * bounce_k)
        out = shadow * (1 - hard) + lit * hard
    else:
        out = lit
    if spec is not None:
        k, p_ = spec if isinstance(spec, tuple) else (spec, 30)
        Hh = D.norm3(L + np.array([0, 0, 1.0]))
        sp = np.clip(n[..., 0] * Hh[0] + n[..., 1] * Hh[1] + n[..., 2] * Hh[2], 0, 1) ** p_
        out = out + D.smoothstep(.35, .55, sp)[..., None] * k
    if rim is not None:
        rd = D.norm3(rim_dir if rim_dir is not None else (-L[0], -L[1], 0))
        nl = np.hypot(n[..., 0], n[..., 1]) + 1e-6
        side = np.clip((n[..., 0] * rd[0] + n[..., 1] * rd[1]) / nl, 0, 1)
        dd = cv2.distanceTransform((m.a > .5).astype(np.uint8), cv2.DIST_L2, 5)
        band = np.exp(-(np.maximum(0, dd - (ink or 0) * .5) / max(1.0, rim_px)) ** 2)
        r = (D.smoothstep(.15, .75, side) * band)[..., None] * rim_k
        out = out + (np.array(D.C(rim), np.float32) - out) * np.clip(r, 0, 1)
    pl.over_box(m, np.clip(out, 0, 1), m.a * alpha)
    if ink: ink_mask(pl, m, ink, ink_col)
    return m

def ink_mask(pl, m, w, col=INK, alpha=1.0):
    p = mask_path(m.a, m.x0, m.y0)
    if not p.isEmpty(): pl.ink(p, w, col, alpha=alpha)

def path_mask(path):
    return rast(path)

def shadow_on(pl, shape, alpha=.6, blur=8, col=(.45, .36, .42)):
    """soft contact / cast shadow multiplied onto what is already painted"""
    pl.multiply(shape, col, alpha=alpha, blur=blur)


# ====================================================================== camera
class Cam:
    """pinhole camera. world: x right, y up, z forward. screen y down."""
    def __init__(self, eye, target, up=(0, 1, 0), f=1000.0, cx=540.0, cy=960.0, roll=0.0):
        self.e = v3(*eye); self.fwd = unit(v3(*target) - self.e)
        r = unit(np.cross(self.fwd, up)); u = np.cross(r, self.fwd)
        if roll: r, u = rotv(r, self.fwd, roll), rotv(u, self.fwd, roll)
        self.r, self.u, self.f, self.cx, self.cy = r, u, f, cx, cy
    def cam(self, P):
        d = np.asarray(P, float) - self.e
        return np.array([d @ self.r, d @ self.u, d @ self.fwd])
    def pt(self, P):
        c = self.cam(P); z = max(c[2], 1e-3)
        return (float(self.cx + self.f * c[0] / z), float(self.cy - self.f * c[1] / z))
    def depth(self, P): return float(self.cam(P)[2])
    def rad(self, P, r): return float(self.f * r / max(self.depth(P), 1e-3))
    def light(self, Lw):
        """world direction TO the light -> depthlight light (x right, y down, z toward the viewer)"""
        L = unit(Lw); return (float(L @ self.r), float(-(L @ self.u)), float(-(L @ self.fwd)))
    def sdir(self, P, Q):
        """screen direction from P to Q (both world)"""
        a, b = np.array(self.pt(P)), np.array(self.pt(Q)); d = b - a
        return tuple(d / (np.linalg.norm(d) + 1e-9))
    def facing(self, P, n):
        return float(unit(n) @ unit(self.e - np.asarray(P, float)))


# ====================================================================== the crab
def ik2(B, T, a, b, hint):
    B, T = np.asarray(B, float), np.asarray(T, float)
    d = T - B; L = np.linalg.norm(d); dirn = d / (L + 1e-9)
    L = min(max(L, abs(a - b) + 1e-4), a + b - 1e-4)
    T2 = B + dirn * L
    along = (a * a - b * b + L * L) / (2 * L); h = math.sqrt(max(0, a * a - along * along))
    hv = np.asarray(hint, float); perp = unit(hv - (hv @ dirn) * dirn)
    return B + dirn * along + perp * h, T2

def tube_path(cam, A, B, ra, rb, n=20):
    pa, pb = np.array(cam.pt(A)), np.array(cam.pt(B))
    sa, sb = cam.rad(A, ra), cam.rad(B, rb)
    pts = [pa + sa * np.array([math.cos(t), math.sin(t)]) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    pts += [pb + sb * np.array([math.cos(t), math.sin(t)]) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    return hull(pts)

def ellipsoid_path(cam, C, axes, n=14):
    """axes: three world vectors (semi-axes)"""
    pts = []
    for th in np.linspace(0, math.pi, n):
        for ph in np.linspace(0, 2 * math.pi, 2 * n, endpoint=False):
            P = C + axes[0] * math.cos(th) + axes[1] * math.sin(th) * math.cos(ph) + axes[2] * math.sin(th) * math.sin(ph)
            pts.append(cam.pt(P))
    return hull(pts)



# ====================================================================== the house head on the ball
def sphere_grid(hx, hy, r, yaw=0.0, pitch=0.0, scale=1.0, pad=4):
    """per-pixel sphere of radius r*scale at (hx,hy). Returns (x0,y0, inside, lon, lat, n(camera, y down)) in a box.
    yaw + turns the face toward screen RIGHT; pitch + tips the face DOWN (we see the crown)."""
    R = r * scale
    x0, y0 = int(math.floor(hx - R - pad)), int(math.floor(hy - R - pad))
    x1, y1 = int(math.ceil(hx + R + pad)), int(math.ceil(hy + R + pad))
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    u = (xx + .5 - hx) / R; v = (yy + .5 - hy) / R
    rr = u * u + v * v
    ins = np.clip((1 - np.sqrt(rr)) * R + .5, 0, 1)
    z = np.sqrt(np.clip(1 - rr, 0, 1))
    X, Y, Z = u, -v, z
    p, a = math.radians(pitch), math.radians(yaw)
    # camera = Rx(p) Ry(a) head  (pitch + tips the face down); invert: pitch first, then yaw
    Yp = Y * math.cos(p) + Z * math.sin(p)
    Zp = -Y * math.sin(p) + Z * math.cos(p)
    Xh = X * math.cos(a) - Zp * math.sin(a)
    Zh = X * math.sin(a) + Zp * math.cos(a)
    lon = np.degrees(np.arctan2(Xh, Zh)); lat = np.degrees(np.arcsin(np.clip(Yp, -1, 1)))
    n = np.dstack([u, v, z]).astype(np.float32)
    return x0, y0, ins.astype(np.float32), lon.astype(np.float32), lat.astype(np.float32), n

def on_ball(hx, hy, r, lon, lat, yaw=0.0, pitch=0.0):
    """head-surface point (lon,lat deg; lon 0 = face centre, + toward the head's left = screen right at yaw 0)
    -> screen (x, y, facing z)"""
    la, lo = math.radians(lat), math.radians(lon)
    X, Y, Z = math.cos(la) * math.sin(lo), math.sin(la), math.cos(la) * math.cos(lo)
    a, p = math.radians(yaw), math.radians(pitch)
    Xc = X * math.cos(a) + Z * math.sin(a); Zc = -X * math.sin(a) + Z * math.cos(a)
    Yc = Y * math.cos(p) - Zc * math.sin(p); Zc2 = Y * math.sin(p) + Zc * math.cos(p)
    return hx + Xc * r, hy - Yc * r, Zc2

def _check_ball():
    # consistency: a face point projected by on_ball must come back with the same lon/lat from sphere_grid
    hx, hy, r = 200, 200, 100
    for yaw, pitch in [(0, 0), (30, 0), (-40, 15), (60, -20)]:
        x, y, z = on_ball(hx, hy, r, 20, 10, yaw, pitch)
        g = sphere_grid(hx, hy, r, yaw, pitch)
        j, i = int(x - g[0]), int(y - g[1])
        assert abs(g[3][i, j] - 20) < 3 and abs(g[4][i, j] - 10) < 3, (yaw, pitch, g[3][i, j], g[4][i, j])


SKIN, SKIN_SH = "#f4ede6", "#bba7a8"

def region_mask(g, fn, scale_from=None):
    x0, y0, ins, lon, lat, n = g
    a = ins * fn(lon, lat).astype(np.float32)
    return Mask(a, x0, y0)

def head(pl, hx, hy, r, yaw=0.0, pitch=0.0, light=(.5, -.6, .6), rim=RIM, rim_dir=None, ink=12.0, spec=None, skin=SKIN,
         shade=SKIN_SH, ao=.6, under=None, over=None, face=True):
    """the white ball head. spec: dict(eyes=..., brows=..., mouth=..., marks=...). under(pl, g) draws behind the ball
    (hat backs, hair volume behind), over(pl, g) draws on/over it (hair, hats, beards) before the face if face_first False.
    Returns a dict of useful points."""
    spec = spec or {}
    m = form(pl, ellipse(hx, hy, r, r * .985), skin, light=light, shade=shade, core=.2, grad=.75, bounce="#dcb49a",
             bounce_k=.5, rim=rim, rim_dir=rim_dir, rim_px=max(4, r * .06), ink=ink, ao=ao, ao_r=max(8, r * .13))
    out = dict(m=m, hx=hx, hy=hy, r=r, yaw=yaw, pitch=pitch)
    if face: draw_face(pl, hx, hy, r, yaw, pitch, spec, ink, skin)
    return out

def draw_face(pl, hx, hy, r, yaw, pitch, spec, ink, skin=SKIN):
    hm = rast(ellipse(hx, hy, r - ink * .3, r - ink * .3)).full()
    ex_lon, e_lat = spec.get("eye_lon", 26), spec.get("eye_lat", -2)
    mood = spec.get("eyes", "open")
    iris = spec.get("iris", "#5a3a26")
    look = spec.get("look", (0, 0))
    detailed = r >= 60 and mood not in ("closed", "happy", "squint")
    for sg in (-1, 1):
        x, y, z = on_ball(hx, hy, r, sg * ex_lon, e_lat, yaw, pitch)
        if z < .12: continue
        sq = max(.25, z)
        rx, ry = r * .115 * sq ** .8, r * .16
        if mood in ("closed", "happy", "squint"):
            bend = -1 if mood == "happy" else (1 if mood == "closed" else 0)
            pts = [(x - rx * 1.2, y + bend * ry * .25), (x, y - bend * ry * .35), (x + rx * 1.2, y + bend * ry * .25)]
            pl.stroke(pts, max(3, r * .045), max(3, r * .045), INK, clip=hm, taper=(.25, .25))
            continue
        lid = spec.get("lid", .12); tilt = spec.get("tilt", 0)
        # + tilt = inner end down (angry/determined); inner end is toward the face centre
        cxs, _, _ = on_ball(hx, hy, r, 0, e_lat, yaw, pitch)
        t_ = tilt * (1 if x < cxs else -1)
        if mood == "wide": rx, ry, lid = rx * 1.12, ry * 1.12, 0
        if detailed:
            D.eye(pl, x, y, rx, ry, iris=iris, look=look, lid=lid, lid_tilt=t_, skin=mix(skin, "#d8c8c4", .25), lw=max(3, r * .035))
        else:
            pl.flat(ellipse(x + look[0] * rx * .2, y, rx * .8, ry * .9), PUPIL, clip=hm)
    # brows
    bmood = spec.get("brows", "calm")
    for sg in ((-1, 1) if bmood != "none" else ()):
        x, y, z = on_ball(hx, hy, r, sg * ex_lon, e_lat + 20, yaw, pitch)
        if z < .1: continue
        cxs, _, _ = on_ball(hx, hy, r, 0, e_lat + 20, yaw, pitch)
        inner = 1 if x < cxs else -1        # +1: inner end is to the right
        w = r * .17 * max(.3, z)
        dy_in = {"calm": 0, "angry": r * .11, "sad": -r * .07, "up": -r * .05, "smug": r * .02, "raised": -r * .09}.get(bmood, 0)
        dy_out = {"raised": -r * .05, "smug": -r * .04}.get(bmood, 0)
        if bmood == "skeptic" and sg == 1: dy_in, dy_out = -r * .08, -r * .05
        if bmood == "skeptic" and sg == -1: dy_in, dy_out = r * .03, 0
        pts = [(x - inner * w, y + dy_out), (x, y - r * .025 + (dy_in + dy_out) * .5), (x + inner * w, y + dy_in)]
        bw = spec.get("brow_w", 1.0)
        pl.stroke(pts, max(3, r * .05) * bw, max(2.5, r * .035) * bw, spec.get("brow_col", INK), clip=hm, taper=(.3, .25))
    # mouth
    mt = spec.get("mouth", "smile")
    mx, my, mz = on_ball(hx, hy, r, spec.get("mouth_lon", 0), spec.get("mouth_lat", -32), yaw, pitch)
    if mz > .05:
        w = r * .2 * max(.35, mz) * spec.get("mouth_w", 1.0)
        lw = max(3, r * .04)
        if mt == "smile":
            pl.stroke([(mx - w, my - r * .03), (mx, my + r * .04), (mx + w, my - r * .03)], lw, lw, INK, clip=hm, taper=(.25, .25))
        elif mt == "smirk":   # knowing: one corner up, tick
            sgn = spec.get("smirk_side", 1)
            pl.stroke([(mx - w, my + r * .0 * sgn), (mx - w * .1, my + r * .035), (mx + w * .9, my - r * .05)][::sgn], lw, lw * .8, INK, clip=hm, taper=(.3, .3))
            tx = mx + sgn * w * .95
            pl.stroke([(tx - sgn * r * .01, my - r * .08), (tx + sgn * r * .02, my - r * .02)], lw * .7, lw * .4, INK, clip=hm, taper=(.1, .5))
        elif mt == "flat":
            pl.stroke([(mx - w * .8, my), (mx + w * .8, my + r * .01)], lw, lw, INK, clip=hm, taper=(.25, .25))
        elif mt == "purse":   # pursed to blow: a small tight round o with pucker ticks
            pe = ellipse(mx, my, w * .28, r * .05)
            pl.flat(pe, "#5a2a30", clip=hm); pl.ink(pe, lw * .9, INK)
            for sg2 in (-1, 1):
                pl.stroke([(mx + sg2 * w * .42, my - r * .02), (mx + sg2 * w * .58, my)], lw * .6, lw * .3, INK, alpha=.8, clip=hm, taper=(.1, .5))
        elif mt == "frown":
            pl.stroke([(mx - w * .8, my + r * .03), (mx, my - r * .02), (mx + w * .8, my + r * .03)], lw, lw, INK, clip=hm, taper=(.25, .25))
        elif mt in ("open", "talk", "laugh", "o", "grit"):
            hh = {"open": .12, "talk": .09, "laugh": .16, "o": .1, "grit": .085}[mt] * r
            ww = w * {"open": .85, "talk": .8, "laugh": 1.15, "o": .45, "grit": 1.35}[mt]
            if mt == "grit":   # clenched: a wide flat box with rounded ends
                shp = spline([(mx - ww, my - hh * .7), (mx + ww, my - hh * .9), (mx + ww * 1.05, my + hh * .6), (mx - ww * .95, my + hh * .8)], t=.35)
            elif mt == "laugh":
                shp = spline([(mx - ww, my - hh * .3), (mx + ww, my - hh * .3), (mx + ww * .6, my + hh * .55), (mx, my + hh * .8), (mx - ww * .6, my + hh * .55)], t=.7)
            else:
                shp = ellipse(mx, my, ww, hh)
            pl.flat(shp, "#5a2a30", clip=hm)
            sm = rast(shp).full() * hm
            if mt != "grit":
                pl.flat(ellipse(mx + ww * .1, my + hh * .55, ww * .6, hh * .45), "#d98a8a", clip=sm)
            if mt in ("laugh", "grit", "open"):
                pl.flat(poly([(mx - ww, my - hh * 1.2), (mx + ww, my - hh * 1.2), (mx + ww, my - hh * (.35 if mt != "grit" else -.2)), (mx - ww, my - hh * (.35 if mt != "grit" else -.2))]), "#fbf6ee", clip=sm)
            if mt == "grit":
                pl.flat(shp, "#fbf6ee", clip=hm)
                pl.stroke([(mx - ww * .95, my), (mx + ww, my - hh * .1)], lw * .6, lw * .6, INK, clip=sm, taper=(0, 0))
                for t in (-.5, 0, .5):
                    pl.stroke([(mx + ww * t, my - hh * .8), (mx + ww * t, my + hh * .7)], lw * .45, lw * .45, INK, alpha=.8, clip=sm, taper=(0, 0))
            pl.ink(shp, lw, INK)
    # ear on a turned head: shaded skin, an open C rim and an inner fold (never a closed oval: it reads as an eye)
    if spec.get("ears", True):
        for sg in (-1, 1):
            x, y, z = on_ball(hx, hy, r, sg * 96, -6, yaw, pitch)
            if -.05 < z < .995:
                cxs = on_ball(hx, hy, r, 0, -6, yaw, pitch)[0]; out = 1 if x > cxs else (-1 if x < cxs - 1e-6 else (1 if yaw > 0 else -1))
                ew, eh = r * .13 * (1 - z * .3), r * .2
                ex_ = x + out * ew * .2
                pl.flat(ellipse(ex_, y, ew, eh), mix(skin, "#c8b0ac", .35))
                pl.stroke([(ex_ - out * ew * .2, y - eh * .95), (ex_ + out * ew * 1.0, y - eh * .3), (ex_ + out * ew * .7, y + eh * .7), (ex_ - out * ew * .1, y + eh * .95)],
                          max(3, r * .035), max(2, r * .025), INK, taper=(.2, .3))
                pl.stroke([(ex_ + out * ew * .1, y - eh * .4), (ex_ + out * ew * .45, y), (ex_ + out * ew * .1, y + eh * .35)], max(2, r * .022), 1.5, "#8a6a6a", alpha=.8, taper=(.3, .3))
    # marks: blush, sweat, wrinkles, crow's feet
    marks = spec.get("marks", ())
    for sg in (-1, 1):
        x, y, z = on_ball(hx, hy, r, sg * 40, -20, yaw, pitch)
        if "blush" in marks and z > .2:
            pl.flat(ellipse(x, y, r * .1 * z, r * .055), "#e8a39a", alpha=.55, clip=hm, blur=r * .02)
        x, y, z = on_ball(hx, hy, r, sg * (ex_lon + 21), e_lat + 1, yaw, pitch)
        if "crow" in marks and z > .15:
            cxs = on_ball(hx, hy, r, 0, 0, yaw, pitch)[0]; out = 1 if x > cxs else -1
            for k in (-1, 0, 1):
                pl.stroke([(x, y + k * r * .045), (x + out * r * .07 * z, y + k * r * .07)], max(2, r * .022), 1, "#7a6670", alpha=.8, clip=hm, taper=(0, .6))
        x, y, z = on_ball(hx, hy, r, sg * 36, -12, yaw, pitch)
        if "cheekline" in marks and z > .2:
            pl.stroke([(x, y - r * .06), (x + sg * r * .015, y + r * .06)], max(2, r * .022), 1, "#8a7680", alpha=.6, clip=hm, taper=(.3, .5))
    if "sweat" in marks:
        x, y, z = on_ball(hx, hy, r, spec.get("sweat_lon", 55), 35, yaw, pitch)
        dr = r * .07
        drop = spline([(x, y - dr * 2.2), (x + dr, y), (x, y + dr), (x - dr, y)], t=.8)
        pl.flat(drop, "#bfe2f0"); pl.flat(ellipse(x - dr * .3, y - dr * .1, dr * .25, dr * .4), "#ffffff", alpha=.9); pl.ink(drop, max(2, r * .025), "#2a4a5a")
    if "forehead" in marks:
        for k in range(2):
            pts = [on_ball(hx, hy, r, l, 34 + k * 7, yaw, pitch)[:2] for l in (-22, 0, 22)]
            pl.stroke(pts, max(2, r * .022), max(2, r * .022), "#8a7680", alpha=.6, clip=hm, taper=(.3, .3))


# ---------------------------------------------------------------- hair, hats, beards on the ball
def hair_region(hl_front=34, hl_side=8, hl_back=-48, temple=12, part=None):
    """hairline latitude as a function of lon (deg). returns fn(lon, lat)->mask"""
    def fn(lon, lat):
        a = np.abs(lon)
        hl = np.where(a < 40, hl_front - (hl_front - temple) * (a / 40) ** 2,
             np.where(a < 100, temple + (hl_side - temple) * (a - 40) / 60, hl_side + (hl_back - hl_side) * np.clip((a - 100) / 60, 0, 1)))
        return D.smoothstep(-1.5, 1.5, lat - hl)
    return fn

def paint_hair(pl, hx, hy, r, yaw, pitch, col, fn, light, rim=RIM, rim_dir=None, ink=12, vol=1.07, quiff=None, locks=6,
               seed=0, shade=None):
    """hair as a volume over the ball: the region fn on a sphere of radius r*vol, with a soft dome, shadow shape,
    a light streak and tapered locks."""
    g = sphere_grid(hx, hy, r, yaw, pitch, vol)
    m = region_mask(g, fn)
    if quiff is not None:   # a lock rising above the brow, drawn as an extra shape unioned in
        qx, qy, qz = on_ball(hx, hy, r * vol, quiff[0], quiff[1], yaw, pitch)
        q = rast(spline([(qx - r * .35, qy + r * .12), (qx - r * .2, qy - r * .2), (qx + r * .15, qy - r * .28), (qx + r * .42, qy - r * .1), (qx + r * .25, qy + r * .12)], t=.8))
        a = m.a.copy(); qq = q.crop_of(np.zeros((H, W), np.float32)) * 0
        full = np.maximum(m.full(), q.full())
        ys, xs = np.nonzero(full > .01)
        x0, y0 = max(0, xs.min() - 4), max(0, ys.min() - 4)
        m = Mask(full[y0:ys.max() + 5, x0:xs.max() + 5].copy(), x0, y0)
    sh = shade or mix(col, "#1a1020", .5)
    form_m(pl, m, col, light=light, shade=sh, core=.15, grad=.8, rim=rim, rim_dir=rim_dir, rim_px=max(4, r * .05), spec=(.25, 18),
           ink=ink, R=r * .35, smooth=.3)
    mm = m.full(); r_ = np.random.default_rng(seed)
    for i in range(locks):
        lo = r_.uniform(-80, 80); la = r_.uniform(30, 70)
        p0 = on_ball(hx, hy, r * vol, lo, la + 12, yaw, pitch); p1 = on_ball(hx, hy, r * vol, lo + r_.uniform(-12, 12), la - 18, yaw, pitch)
        if p0[2] < .1: continue
        pl.stroke([p0[:2], ((p0[0] + p1[0]) / 2 + r * .03, (p0[1] + p1[1]) / 2), p1[:2]], r * .035, 1.2, mix(col, "#120a14", .55), alpha=.7, clip=mm, taper=(.2, .6))
    for i in range(max(2, locks // 3)):
        lo = r_.uniform(-50, 30); p0 = on_ball(hx, hy, r * vol, lo, 62, yaw, pitch); p1 = on_ball(hx, hy, r * vol, lo + 18, 44, yaw, pitch)
        if p0[2] > .2:
            pl.stroke([p0[:2], p1[:2]], r * .05, 1.5, mix(col, "#ffe6c8", .45), alpha=.55, clip=mm, taper=(.3, .6))
    return m

def beanie(pl, hx, hy, r, yaw, pitch, col, light, rim=RIM, rim_dir=None, ink=12, cuff_lo=26, cuff_hi=46, seed=0):
    """knitted watch cap: a ribbed folded cuff and a soft crown, sitting a little proud of the ball"""
    g = sphere_grid(hx, hy, r, yaw, pitch, 1.08)
    crown = region_mask(g, lambda lo, la: D.smoothstep(cuff_hi - 1.5, cuff_hi + 1.5, la + 2 * np.cos(np.radians(lo))))
    # crown bulge: a little higher than the ball
    form_m(pl, crown, mix(col, "#ffffff", .04), light=light, shade=mix(col, "#140c18", .5), core=.15, grad=.8, rim=rim,
           rim_dir=rim_dir, rim_px=max(4, r * .05), ink=ink, R=r * .45, smooth=.35)
    cm = crown.full()
    for lo in range(-170, 180, 14):   # knit ribs on the crown converge to the top
        pts = [on_ball(hx, hy, r * 1.08, lo, la, yaw, pitch) for la in (cuff_hi + 2, 70, 86)]
        if pts[0][2] < .05: continue
        pl.stroke([p[:2] for p in pts], max(2, r * .03), 1, mix(col, "#0a0610", .55), alpha=.45, clip=cm, taper=(0, .7))
    g2 = sphere_grid(hx, hy, r, yaw, pitch, 1.12)
    cuff = region_mask(g2, lambda lo, la: D.smoothstep(cuff_lo - 1.5, cuff_lo + 1.5, la + 1.5 * np.cos(np.radians(lo))) *
                       (1 - D.smoothstep(cuff_hi - 1.5, cuff_hi + 1.5, la + 2 * np.cos(np.radians(lo)))))
    form_m(pl, cuff, col, light=light, shade=mix(col, "#140c18", .5), core=.1, grad=.8, rim=rim, rim_dir=rim_dir,
           rim_px=max(4, r * .05), ink=ink, R=r * .12, smooth=.3)
    km = cuff.full()
    for lo in range(-176, 180, 8):    # vertical ribs on the cuff
        a = on_ball(hx, hy, r * 1.12, lo, cuff_lo + 1, yaw, pitch); b = on_ball(hx, hy, r * 1.12, lo, cuff_hi - 1, yaw, pitch)
        if a[2] < .05: continue
        pl.stroke([a[:2], b[:2]], max(2, r * .022), max(2, r * .022), mix(col, "#0a0610", .55), alpha=.55, clip=km, taper=(0, 0))
        a = on_ball(hx, hy, r * 1.12, lo + 4, cuff_lo + 1, yaw, pitch); b = on_ball(hx, hy, r * 1.12, lo + 4, cuff_hi - 1, yaw, pitch)
        pl.stroke([a[:2], b[:2]], max(1.5, r * .015), 1, mix(col, "#fff0d8", .35), alpha=.35, clip=km, taper=(0, 0))
    # brim shadow on the brow
    sh = region_mask(sphere_grid(hx, hy, r, yaw, pitch, 1.0), lambda lo, la: D.smoothstep(cuff_lo - 9, cuff_lo - 3, la) * (np.abs(lo) < 100))
    pl.multiply(sh, (.62, .55, .62), alpha=.7, blur=2)
    return cuff

def short_beard(pl, hx, hy, r, yaw, pitch, col, light, rim=RIM, rim_dir=None, ink=10, top=-40, moustache=True, seed=0, mcol=None):
    """trimmed beard on the jaw and chin, rising to sideburns at the ears; the mouth stays on bare skin above it.
    White beards on a white head need a grey body, ink and strands (army lesson)."""
    g = sphere_grid(hx, hy, r, yaw, pitch, 1.035)
    def fn(lo, la):
        a = np.abs(lo)
        lim = np.minimum(top + 30 * (a / 72) ** 2, -8)
        lim = np.where(a > 78, -8 - (a - 78) * 2.6, lim)      # the jaw line curves back down under the ear
        # scalloped lower edge is the ball's own edge; small wavy top
        lim = lim + 1.8 * np.sin(np.radians(lo) * 9)
        return (D.smoothstep(lim + 1.5, lim - 1.5, la) * D.smoothstep(104, 96, a)).astype(np.float32)
    m = region_mask(g, fn) if top > -90 else None          # top <= -90: moustache only
    if m is not None and m.a.max() < .1: m = None
    if m is None:
        top = -200
    else:
      form_m(pl, m, col, light=light, shade=mix(col, "#3a3040", .42), core=.12, grad=.8, rim=rim, rim_dir=rim_dir, rim_px=max(3, r * .04),
           ink=ink, R=r * .18)
    mm = m.full() if m is not None else None; r_ = np.random.default_rng(seed)
    for i in range(26 if m is not None else 0):
        lo = r_.uniform(-88, 88); la = r_.uniform(-80, top + 30 * (abs(lo) / 72) ** 2 - 4)
        p0 = on_ball(hx, hy, r * 1.035, lo, la + 7, yaw, pitch); p1 = on_ball(hx, hy, r * 1.035, lo * .93, la - 9, yaw, pitch)
        if p0[2] < .1: continue
        pl.stroke([p0[:2], p1[:2]], max(2, r * .022), 1, mix(col, "#3a3040", .6), alpha=.6, clip=mm, taper=(.2, .6))
    if moustache:
        mc = mcol or mix(col, "#ffffff", .08)
        for sg in (-1, 1):
            pts = [on_ball(hx, hy, r * 1.04, sg * l, la, yaw, pitch) for l, la in ((1, -22), (12, -21), (24, -25), (32, -32), (26, -33), (13, -28), (1, -27))]
            if min(p[2] for p in pts) < .05: continue
            shp = spline([p[:2] for p in pts], t=.8)
            form(pl, shp, mc, light=light, shade=mix(col, "#3a3040", .42), core=.15, rim=rim, rim_dir=rim_dir, rim_px=3, ink=ink * .8, R=r * .05)
    return m

def flat_cap(pl, hx, hy, r, yaw, pitch, col, light, rim=RIM, rim_dir=None, ink=12):
    """newsboy cap: crown on the top of the ball + a short peak toward the face"""
    g = sphere_grid(hx, hy, r, yaw, pitch, 1.06)
    crown = region_mask(g, lambda lo, la: D.smoothstep(26, 30, la + 10 * np.cos(np.radians(lo))))
    form_m(pl, crown, col, light=light, shade=mix(col, "#140c18", .5), core=.15, grad=.8, rim=rim, rim_dir=rim_dir, rim_px=max(4, r * .05),
           ink=ink, R=r * .35)
    cm = crown.full()
    for lo in (-60, -20, 20, 60):
        pts = [on_ball(hx, hy, r * 1.06, lo, la, yaw, pitch) for la in (40, 60, 80)]
        if pts[0][2] > .05: pl.stroke([p[:2] for p in pts], max(2, r * .025), 1, mix(col, "#0a0610", .5), alpha=.5, clip=cm, taper=(0, .5))
    # peak
    pts = [on_ball(hx, hy, r * 1.08, l, 36, yaw, pitch) for l in range(-55, 56, 10)]
    tip = [on_ball(hx, hy, r * 1.36, l * .82, 19, yaw, pitch) for l in range(55, -56, -10)]
    if np.mean([p[2] for p in pts]) > -.2:
        shp = poly([p[:2] for p in pts] + [p[:2] for p in tip])
        form(pl, shp, mix(col, "#000000", .08), light=light, shade=mix(col, "#0a0610", .45), core=.2, rim=rim, rim_dir=rim_dir, rim_px=3, ink=ink * .6, R=r * .08)
        sh = region_mask(sphere_grid(hx, hy, r, yaw, pitch, 1.0), lambda lo, la: D.smoothstep(22, 30, la) * (np.abs(lo) < 70))
        pl.multiply(sh, (.6, .52, .6), alpha=.65, blur=3)

def cap_backwards(pl, hx, hy, r, yaw, pitch, col, light, rim=RIM, rim_dir=None, ink=12):
    g = sphere_grid(hx, hy, r, yaw, pitch, 1.06)
    crown = region_mask(g, lambda lo, la: D.smoothstep(30, 34, la + 6 * np.cos(np.radians(lo))))
    form_m(pl, crown, col, light=light, shade=mix(col, "#140c18", .5), core=.15, grad=.8, rim=rim, rim_dir=rim_dir, rim_px=max(4, r * .05),
           ink=ink, R=r * .35)
    b = on_ball(hx, hy, r * 1.06, 0, 92, yaw, pitch)
    pl.flat(ellipse(b[0], b[1], r * .06, r * .04), mix(col, "#000000", .3))
    # strap opening at the front (cap turned back): small arch
    a = on_ball(hx, hy, r * 1.06, 0, 36, yaw, pitch)
    if a[2] > .1:
        pl.flat(spline([(a[0] - r * .12, a[1] + 2), (a[0], a[1] - r * .1), (a[0] + r * .12, a[1] + 2)], t=.8), mix(SKIN, "#c8b0a8", .3))


# ====================================================================== bodies
def bean(pl, cx, top, w, h, yaw, col, light, rim=RIM, rim_dir=None, ink=12, belly=1.0, shoulder=.72, depth=.8, R=None):
    """the house pear/bean torso seen at a yaw. top = shoulder line y, h = height to the hem, w = belly half-width.
    returns (path, dict of anchor points)"""
    a = math.radians(yaw)
    pts_l, pts_r = [], []
    for t in np.linspace(0, 1, 14):
        # front half-width and depth along the height: narrow shoulders, belly widest at .7
        wf = w * (shoulder + (belly - shoulder) * math.sin(min(1, t / .72) * math.pi / 2)) * (1 - .06 * max(0, t - .85) / .15)
        wd = wf * depth
        hw = math.sqrt((wf * math.cos(a)) ** 2 + (wd * math.sin(a)) ** 2)
        bulge = (wd * .18 * math.sin(t * math.pi) ** 2) * math.sin(a)
        y = top + h * t
        pts_l.append((cx + bulge - hw, y)); pts_r.append((cx + bulge + hw, y))
    tp = top - w * .12
    shp = spline([(cx, tp)] + pts_r + [(cx + (pts_r[-1][0] - cx) * .6, top + h + w * .05)] + [(cx + (pts_l[-1][0] - cx) * .6, top + h + w * .05)] + pts_l[::-1], t=.85)
    return shp, dict(sh_l=pts_l[1], sh_r=pts_r[1], hip_l=pts_l[-1], hip_r=pts_r[-1], mid=(cx + w * math.sin(a) * depth, top + h * .5))

def arm(pl, sh, hand, col, light, hr, rim=RIM, rim_dir=None, ink=12, w=None, bend=.18, roll=None, skin=SKIN, cuff=None,
        sleeve_end=1.0, hand_col=None):
    """the arm as ONE silhouette: sleeve tube from the shoulder, bending smoothly, and the ball hand.
    roll: fraction along the arm where a rolled sleeve ends (bare white forearm after it). hr: hand radius."""
    sh, hand = np.array(sh, float), np.array(hand, float)
    d = hand - sh; L = np.linalg.norm(d); nrm = np.array([-d[1], d[0]]) / (L + 1e-9)
    el = sh + d * .5 + nrm * L * bend
    w = w or hr * 1.25
    pts = [tuple(sh), tuple(el), tuple(hand)]
    sp = D.sample_spline(pts, 30)
    cloth_to = roll if roll is not None else sleeve_end
    k = max(2, int(len(sp) * cloth_to))
    cp = [(x, y) for x, y, _, _ in sp[:k]]
    sleeve = D.taper_poly(cp if len(cp) > 2 else pts[:2], w * 2, w * 1.7, taper=(0, 0))
    ball = ellipse(hand[0], hand[1], hr, hr * .97)
    if roll is not None:
        fp = [(x, y) for x, y, _, _ in sp[k - 2:]]
        forearm = D.taper_poly(fp, w * 1.45, w * 1.2, taper=(0, 0))
        skin_shape = D.path_union(forearm, ball)
        form(pl, skin_shape, hand_col or skin, light=light, shade=SKIN_SH, core=.2, grad=.7, rim=rim, rim_dir=rim_dir, rim_px=4, ink=ink, R=hr)
        m = form(pl, sleeve, col, light=light, shade=mix(col, "#140c18", .5), core=.12, grad=.75, rim=rim, rim_dir=rim_dir, rim_px=6, ink=ink, R=w)
        # the roll: a fat band
        x, y, tx, ty = sp[k - 1]
        nx, ny = -ty, tx
        band = D.taper_poly([(x - nx * w * 1.1 - tx * 4, y - ny * w * 1.1 - ty * 4), (x + tx * 3, y + ty * 3), (x + nx * w * 1.1 - tx * 4, y + ny * w * 1.1 - ty * 4)], w * .75, w * .75, taper=(.1, .1))
        form(pl, band, mix(col, "#ffffff", .1), light=light, shade=mix(col, "#140c18", .45), core=.12, rim=rim, rim_dir=rim_dir, rim_px=4, ink=ink * .8, R=w * .3)
    else:
        shp = D.path_union(sleeve, ball)
        m = form(pl, sleeve, col, light=light, shade=mix(col, "#140c18", .5), core=.12, grad=.75, rim=rim, rim_dir=rim_dir, rim_px=6, ink=0, R=w)
        form(pl, ball, hand_col or skin, light=light, shade=SKIN_SH, core=.2, grad=.7, rim=rim, rim_dir=rim_dir, rim_px=4, ink=0, R=hr)
        pl.ink(shp, ink)
        # sleeve mouth line where the hand comes out
        x, y, tx, ty = sp[k - 1]; nx, ny = -ty, tx
        pl.stroke([(x - nx * w * .95, y - ny * w * .95), (x + tx * w * .15, y + ty * w * .15), (x + nx * w * .95, y + ny * w * .95)], ink * .5, ink * .5, INK, taper=(.1, .1))
    # elbow crease on the inside of the bend
    if bend and abs(bend) > .05:
        x, y, tx, ty = sp[len(sp) // 2]; nx, ny = -ty, tx
        sgn = 1 if bend > 0 else -1
        bx, by = x + nx * w * .9 * sgn, y + ny * w * .9 * sgn
        pl.stroke([(bx, by), (bx - nx * sgn * w * .5 - tx * w * .3, by - ny * sgn * w * .5 - ty * w * .3)], ink * .55, 1, INK, alpha=.85, taper=(0, .6))
    return el

def folds(pl, clip, lines, w=30, dark="#000000", lit="#ffffff", a=.5, blur=8, light2=(1, -1)):
    """cloth folds: a dark multiply trough plus a lit ridge offset toward the light"""
    for pts in lines:
        pl.stroke(pts, w * .25, w, dark, alpha=a, blur=blur, clip=clip, taper=(.4, .3))
        lx, ly = light2; n = math.hypot(lx, ly)
        pl.stroke([(x + lx / n * w * .45, y + ly / n * w * .45) for x, y in pts], w * .12, w * .45, lit, alpha=a * .6, blur=blur * .8, clip=clip, taper=(.4, .4))

def mottle(pl, clip, box, col, n=10, r=(30, 90), a=.18, seed=0):
    r_ = np.random.default_rng(seed); x0, y0, x1, y1 = box
    for _ in range(n):
        x, y, rr = r_.uniform(x0, x1), r_.uniform(y0, y1), r_.uniform(*r)
        pl.multiply(ellipse(x, y, rr, rr * r_.uniform(.5, 1)), D.C(col), alpha=a, blur=rr * .5, clip=clip)

def knit(pl, clip, box, col, step=26, a=.22):
    """cable-knit sweater texture: soft vertical cable chevrons"""
    x0, y0, x1, y1 = box
    for x in np.arange(x0, x1, step * 2):
        for y in np.arange(y0, y1, step):
            pl.stroke([(x - step * .4, y), (x, y + step * .55), (x + step * .4, y)], step * .22, step * .22, col, alpha=a, clip=clip, taper=(.2, .2))



# ====================================================================== lettering
_FONTS = {}
def font(size, name="ARLRDBD.TTF"):
    k = (name, size)
    if k not in _FONTS:
        if name.lower().endswith((".ttf", ".otf")):        # a font file from the kit's font folder (the caption font)
            import doodle; tf = doodle.face(name)
        else:
            tf = skia.Typeface(name) or skia.Typeface("Segoe UI")
        _FONTS[k] = skia.Font(tf, size)
    return _FONTS[k]

CAPTION_FONT = "ARLRDBD.TTF"      # the caption font of the army build (doodle.CAPTION_FONT)
def speech_line(img, text, x, y, size=58, col=(1, 1, 1), edge=9, anchor="center", name=CAPTION_FONT):
    """the spoken line beside the speaker: heavy caps, solid dark edge, soft glow. Drawn on the finished frame (RGB float)."""
    surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    f = font(size, name)
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        wdt = f.measureText(ln)
        xx = x - wdt / 2 if anchor == "center" else (x if anchor == "left" else x - wdt)
        yy = y + i * size * 1.08
        blob = skia.TextBlob(ln, f)
        p = skia.Paint(AntiAlias=True, Color=skia.Color4f(0, 0, 0, .45)); p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
        c.drawTextBlob(blob, xx, yy + 6, p)
        p = skia.Paint(AntiAlias=True, Color=skia.Color4f(.06, .05, .07, 1), Style=skia.Paint.kStroke_Style, StrokeWidth=edge * 2,
                       StrokeJoin=skia.Paint.kRound_Join)
        c.drawTextBlob(blob, xx, yy, p)
        p = skia.Paint(AntiAlias=True, Color=skia.Color4f(*col, 1))
        c.drawTextBlob(blob, xx, yy, p)
    a = surf.toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32) / 255
    al = a[..., 3:4]; rgb = a[..., :3]
    return rgb + img * (1 - al)


# ====================================================================== the bucket from inside (ray cast)


def Lstar(img):
    lab = cv2.cvtColor((np.clip(img, 0, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2LAB)
    return lab[..., 0].astype(np.float32) * 100 / 255

def grade18(img, median=34.0, p5=3.0, keep_white=.985):
    """measured on lookdev shot 18: L p5 ~2.4, median ~32, p95 ~94. Black point first, then one gamma that puts the median
    at the target; pure highlights stay (sun, glints)."""
    L = Lstar(img)
    b = np.percentile(img.max(axis=2), 1.0) * .9
    x = np.clip((img - b) / (1 - b), 0, 1)
    for _ in range(3):
        m = np.median(Lstar(x)) / 100
        g = math.log(median / 100) / math.log(max(m, 1e-3))
        g = min(max(g, .6), 2.2)
        lum = D.lum(x)[..., None]
        y = np.power(np.clip(lum, 1e-5, 1), g)
        x = np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1)
        if abs(np.median(Lstar(x)) - median) < 1.5: break
    return x


# ------------------------------------------------------------------ clouds (shot-18 recipe, better)
def _c3(c): return np.array(D.C(c) if hasattr(D, "C") else D.hex2rgb(c), np.float32)

def cloud2(pl, cx, cy, w, h, sun, base="#a87088", lit="#ffd6a2", shade="#7e5a78", rim="#fff0cc", seed=0, n=16,
           soft=5.0, alpha=1.0, rim_k=1.0, flat_base=True):
    """a cloud bank shaded as ONE form (shot-18 recipe): union of lumps -> soft height field (distance, blurred) ->
    normals; diffuse toward the sun as a soft gradient over a firmer core, a back-light rim on the edge facing the sun,
    muted toward the base colour, soft feathered edge, flat feathered base, no ink. sun = (x, y) on screen."""
    rng = np.random.default_rng(seed)
    x0, x1 = int(max(0, cx - w / 2 - h)), int(min(W, cx + w / 2 + h))
    y0, y1 = int(max(0, cy - h * 1.6)), int(min(H, cy + h * .5))
    if x1 - x0 < 8 or y1 - y0 < 8: return
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    m = np.zeros((y1 - y0, x1 - x0), np.float32)
    for i in range(n):
        u = rng.random()
        r = h * (.3 + .6 * math.sin(u * math.pi)) * rng.uniform(.6, 1.1)
        x = cx - w / 2 + w * (.04 + .92 * u); y = cy - r * rng.uniform(.15, .45)
        m = np.maximum(m, (((xx - x) / (r * 1.25)) ** 2 + ((yy - y) / (r * .8)) ** 2 < 1).astype(np.float32))
    m8 = (m > .5).astype(np.uint8)
    dist = cv2.distanceTransform(m8, cv2.DIST_L2, 5).astype(np.float32)
    hgt = np.sqrt(np.clip(dist / (h * .55), 0, 1))
    hgt = cv2.GaussianBlur(hgt, (0, 0), max(2, h * .12))
    gy, gx = np.gradient(hgt)
    k = h * .5
    nx, ny, nz = -gx * k, -gy * k, np.ones_like(gx)
    nn = np.sqrt(nx * nx + ny * ny + nz * nz); nx, ny, nz = nx / nn, ny / nn, nz / nn
    sx, sy = sun[0] - cx, sun[1] - (cy - h * .3); sl = math.hypot(sx, sy) + 1e-6; sx, sy = sx / sl, sy / sl
    ndl = nx * sx * .9 + ny * sy * .9 + nz * .25
    t = D.smoothstep(-.1, .55, ndl) * .75 + D.smoothstep(.08, .16, ndl) * .25
    # the side toward the sun also gets lighter overall (the bank's own gradient)
    side = np.clip(((xx - cx) * sx + (yy - cy) * sy) / (w * .5 + 1) * .5 + .5, 0, 1)
    t = np.clip(t * .8 + side * .3, 0, 1)
    cb, cl, cs, cr = _c3(base), _c3(lit), _c3(shade), _c3(rim)
    col = cs * (1 - t[..., None]) + cl * t[..., None]
    col = col * .72 + cb * .28
    a = cv2.GaussianBlur(m, (0, 0), soft)
    edge = np.clip(a * (1 - cv2.GaussianBlur(m, (0, 0), soft * .5) ** 4) * 2.5, 0, 1)    # thin band at the silhouette
    face = np.clip(-(gx * sx + gy * sy) * h * .8, 0, 1)                                     # ...on the sun side
    if flat_base:
        fb = D.smoothstep(cy + h * .3, cy - h * .1, yy); a = a * fb
        edge = edge * D.smoothstep(cy + h * .05, cy - h * .25, yy)
    col = col + cr * (edge * face * .55 * rim_k)[..., None]
    a = a * alpha
    pl.rgb[y0:y1, x0:x1] = col * a[..., None] + pl.rgb[y0:y1, x0:x1] * (1 - a[..., None])
    pl.a[y0:y1, x0:x1] = a + pl.a[y0:y1, x0:x1] * (1 - a)


def cloud_sky(pl, sun, bands, seed=0, tint=1.0):
    """a sky of layered banks like shot 18: bands = [(cy, h, count, base, lit, shade)] far (high, small) to near."""
    rng = np.random.default_rng(seed)
    for bi, (cy, h, count, base, lit, shade) in enumerate(bands):
        for k in range(count):
            w = rng.uniform(4, 9) * h
            cx = rng.uniform(-60, W + 60)
            if abs(cx - sun[0]) < h * 1.2 and abs(cy - sun[1]) < h * 2: cx += h * 3     # keep the sun disc clear
            cloud2(pl, cx, cy + rng.uniform(-h * .4, h * .4), w, h * rng.uniform(.75, 1.2), sun, base, lit, shade,
                   seed=seed * 100 + bi * 10 + k, n=int(10 + w / h * 2))

# ============================================================================================================================
# ====================================================================== GENIUS CAST (Artist A)
# ============================================================================================================================
import hashlib, inspect, glob, json

LIN = skia.SamplingOptions(skia.FilterMode.kLinear)
INK_W = (0.22, 0.16, 0.17)           # warm ink for characters (crab lesson: never near-black after the grade)




# ====================================================================== kept pictures (each artist passes its own folder)
def _deep_src(fn, seen=None):
    seen = set() if seen is None else seen
    if fn in seen: return ""
    seen.add(fn)
    try: src = inspect.getsource(fn)
    except Exception: return getattr(fn, "__name__", "")
    g = getattr(fn, "__globals__", {}); mod = getattr(fn, "__module__", None)
    names = list(fn.__code__.co_names)
    stack = list(fn.__code__.co_consts)
    while stack:
        k = stack.pop()
        if inspect.iscode(k): names += list(k.co_names); stack += list(k.co_consts)
    for n in names:
        o = g.get(n)
        if inspect.isfunction(o) and o.__module__ == mod: src += _deep_src(o, seen)
        elif inspect.isclass(o) and o.__module__ == mod and o not in seen:
            seen.add(o)
            try: src += inspect.getsource(o)
            except Exception: pass
    return src

def _filehash(*paths):
    h = hashlib.sha1()
    for f in paths:
        if os.path.exists(f): h.update(open(f, "rb").read())
    return h.hexdigest()[:10]

def to_skia(rgb, a=None):
    h, w = rgb.shape[:2]
    if a is None: a = np.ones((h, w), np.float32)
    pm = np.clip(rgb, 0, 1) * a[..., None]
    out = np.empty((h, w, 4), np.uint8)
    out[..., :3] = (pm[..., ::-1] * 255 + .5).astype(np.uint8)
    out[..., 3] = (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)
    im = skia.Image.fromarray(np.ascontiguousarray(out), colorType=skia.ColorType.kBGRA_8888_ColorType, alphaType=skia.AlphaType.kPremul_AlphaType)
    return im.makeRasterImage() if hasattr(im, "makeRasterImage") else im

class Keeper:
    """kept(name, fn, *extra): fn() -> rgb (H,W,3) or (rgb, alpha) [or a smaller array: (rgb, alpha, (x0, y0))];
    kept as a premultiplied skia image in memory and as PNG in `folder`, keyed on fn's source (deep, same module),
    mountain_cast.py, depthlight.py, any `files` and `extra`. Returns (image, (x0, y0)).
    THE CAST-HASH BAKE KEY (fish lesson): the key holds the hash of THIS shared cast file (and depthlight.py), so every edit A makes to
    mountain_cast.py re-bakes every kept picture of every artist. B and C pass files=[their own cast/helper files] so their own edits re-bake
    too. Never key on modification times (a copy keeps stale bakes)."""
    def __init__(self, folder, version="1", files=()):
        self.folder = folder; os.makedirs(folder, exist_ok=True); self.mem = {}
        self.lib = _filehash(__file__, D.__file__, *files) + version
    def kept(self, name, fn, *extra):
        key = hashlib.sha1((name + _deep_src(fn) + self.lib + repr(extra)).encode()).hexdigest()[:14]
        if key in self.mem: return self.mem[key]
        path = os.path.join(self.folder, "%s__%s.png" % (name, key)); meta = path[:-4] + ".json"
        item = None
        if os.path.exists(path):
            try:
                img = skia.Image.open(path); img = img.makeRasterImage() if hasattr(img, "makeRasterImage") else img
                xy = tuple(json.load(open(meta))) if os.path.exists(meta) else (0, 0)
                item = (img, xy)
            except Exception: item = None
        if item is None:
            r = fn()
            if isinstance(r, tuple):
                rgb, a = r[0], r[1]; xy = tuple(int(v) for v in r[2]) if len(r) > 2 else (0, 0)
            else: rgb, a, xy = r, None, (0, 0)
            img = to_skia(rgb, a)
            for old in glob.glob(os.path.join(self.folder, "%s__*.png" % name)) + glob.glob(os.path.join(self.folder, "%s__*.json" % name)):
                try: os.remove(old)
                except OSError: pass
            tmp = path + ".%d.tmp.png" % os.getpid(); img.save(tmp, skia.kPNG); os.replace(tmp, path)
            json.dump(list(xy), open(meta, "w"))
            item = (img, xy)
        self.mem[key] = item
        return item
    def json(self, name, fn, *extra):
        key = hashlib.sha1((name + _deep_src(fn) + self.lib + repr(extra)).encode()).hexdigest()[:14]
        k2 = ("json", key)
        if k2 in self.mem: return self.mem[k2]
        path = os.path.join(self.folder, "%s__%s.json" % (name, key))
        if os.path.exists(path): v = json.load(open(path))
        else:
            v = fn()
            for old in glob.glob(os.path.join(self.folder, "%s__*.json" % name)):
                try: os.remove(old)
                except OSError: pass
            tmp = path + ".%d.tmp" % os.getpid(); json.dump(v, open(tmp, "w")); os.replace(tmp, path)
        self.mem[k2] = v; return v


def sprite_of(rgb, a, pad=4):
    """trim a full-frame picture to its alpha box -> (rgb, a, (x0, y0)) for Keeper.kept"""
    ys, xs = np.nonzero(a > .003)
    if not len(xs): return np.zeros((2, 2, 3), np.float32), np.zeros((2, 2), np.float32), (0, 0)
    x0, y0 = max(0, xs.min() - pad), max(0, ys.min() - pad); x1, y1 = min(W, xs.max() + pad + 1), min(H, ys.max() + pad + 1)
    return rgb[y0:y1, x0:x1], a[y0:y1, x0:x1], (x0, y0)

def put(c, item, dx=0.0, dy=0.0, alpha=1.0, scale=1.0, about=None, rot=0.0):
    """draw a kept item at its offset (+dx, dy), optionally scaled / turned about a screen point"""
    img, (x0, y0) = item
    if alpha <= .002: return
    c.save()
    if scale != 1.0 or rot:
        ax, ay = about or (x0 + img.width() / 2, y0 + img.height() / 2)
        c.translate(ax + dx, ay + dy); c.rotate(rot); c.scale(scale, scale); c.translate(-ax - dx, -ay - dy)
    c.drawImage(img, x0 + dx, y0 + dy, LIN, skia.Paint(Alphaf=alpha) if alpha < .999 else None)
    c.restore()


# ====================================================================== the finish: the shot-18 light pass + one fixed grade
def grade_params(img, median=36.0):
    b = float(np.percentile(img.max(axis=2), 1.0) * .9)
    x = np.clip((img - b) / (1 - b), 0, 1); g_tot = 1.0
    for _ in range(4):
        m = np.median(Lstar(x)) / 100
        g = math.log(median / 100) / math.log(max(m, 1e-3)); g = min(max(g, .6), 2.2)
        lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
        x = np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1); g_tot *= g
        if abs(np.median(Lstar(x)) - median) < 1.0: break
    return [min(b, .05), float(min(max(g_tot, .75), 1.8))]     # never crush: a tone fit, not a re-light

def grade_fixed(img, prm):
    b, g = prm
    x = np.clip((img - b) / (1 - b), 0, 1)
    lum = D.lum(x)[..., None]; y = np.power(np.clip(lum, 1e-5, 1), g)
    return np.clip(x * (y / np.clip(lum, 1e-5, None)), 0, 1)

def warm_darks(img, k=.06):
    """after the tone fit: pull the shadows warm (crab lesson: the fit alone leaves them blue-violet)"""
    l = D.lum(img)[..., None]; t = np.clip(1 - l / .35, 0, 1) * k
    return np.clip(img + t * np.array([.55, .25, -.15], np.float32) * .5, 0, 1)

def light_pass(img, L, occl=None):
    """L: dict(glow=[(x, y, r, col, k[, falloff])], core=[(x, y, r, col, k)] (masked by occl), rays=dict(src, mask, k, length, tint),
    haze=[(y0, y1, col, k)], motes=dict(box, n, seed, col), bloom=(thr, k, tint), vig=k, sat=s, pools=[(x, y, rx, ry, col, k)])"""
    occl = np.zeros((H, W), np.float32) if occl is None else np.clip(occl, 0, 1)
    for g in L.get("core", ()):
        x, y, r, col, k = g[:5]
        cg = D.glow(np.zeros_like(img), x, y, r, col, k=k, falloff=1.5)
        img = img + cg * (1 - .85 * occl[..., None])
    for g in L.get("glow", ()):
        x, y, r, col, k = g[:5]; fo = g[5] if len(g) > 5 else 2.0
        img = D.glow(img, x, y, r, col, k=k, falloff=fo)
    rs = L.get("rays")
    if rs is not None:
        m = rs["mask"].astype(np.float32) * (1 - occl)
        img = D.rays(img, rs["src"], m, k=rs.get("k", .45), length=rs.get("length", .7), tint=rs.get("tint", (1, .82, .58)))
    for (y0, y1, col, k) in L.get("haze", ()):
        img = D.haze_band(img, y0, y1, col, k=k)
    mo = L.get("motes")
    if mo:
        r_ = np.random.default_rng(mo.get("seed", 5)); mot = Plane(); x0, y0, x1, y1 = mo["box"]
        for _ in range(mo.get("n", 50)):
            x, y = r_.uniform(x0, x1), r_.uniform(y0, y1); rr = r_.uniform(1.6, 3.4)
            mot.add(ellipse(x, y, rr, rr), mo.get("col", "#fff0d0"), alpha=r_.uniform(.35, .85), blur=1)
        img = img + mot.rgb * mo.get("k", .7)
    bl = L.get("bloom", (.8, .35, (1, .84, .62)))
    if bl: img = D.bloom(img, thr=bl[0], k=bl[1], tint=bl[2])
    img = D.vignette(img, k=L.get("vig", .16), col=L.get("vig_col", (.12, .07, .12)))
    img = D.tone(img, black=.03, contrast=1.05, sat=L.get("sat", .97))
    return np.clip(img, 0, 1)

def finish(img, L, prm, occl=None, chroma=.9):
    """light pass, the shot's FIXED grade prm (grade_params of its reference state), warm darks, less chroma, soften"""
    img = light_pass(img, L, occl)
    img = grade_fixed(img, prm)
    img = warm_darks(img)
    lum = D.lum(img)[..., None]; img = np.clip(lum + (img - lum) * chroma, 0, 1)
    return D.soften(img, .3, 1.0)


# ====================================================================== shading helpers
def form_alb(pl, m, alb, light=(-.5, -.6, .65), shade_mul=(.56, .5, .66), core=.08, core_soft=1.2, grad=.6, rim=None, rim_k=1.0,
             rim_dir=None, rim_px=10, ink=12, ink_col=INK_W, R=None, smooth=.22, normals=None, bounce=None, bounce_k=.3, spec=None):
    """form_m with a PER-PIXEL albedo (alb: (h, w, 3) in the mask's box): markings, stripes and patches shade with the form"""
    n = normals if normals is not None else D.dome(m, R, smooth)
    Lv = D.norm3(light)
    ndl = n[..., 0] * Lv[0] + n[..., 1] * Lv[1] + n[..., 2] * Lv[2]
    s = D.smoothstep(-0.7, 1.0, ndl)[..., None]
    lit = alb * (1 - grad * 0.32 + grad * 0.5 * s)
    hard = D.smoothstep(core - core_soft * .02, core + core_soft * .02, ndl)[..., None]
    shadow = alb * np.array(shade_mul, np.float32) * (0.85 + 0.25 * s)
    if bounce is not None:
        bb = np.clip(-(n[..., 0] * Lv[0] + n[..., 1] * Lv[1]) / (np.hypot(Lv[0], Lv[1]) + 1e-6), 0, 1) * (1 - n[..., 2]) ** 1.5
        shadow = shadow + (np.array(D.C(bounce), np.float32) - shadow) * (bb[..., None] * bounce_k)
    out = shadow * (1 - hard) + lit * hard
    if spec is not None:
        k, p_ = spec
        Hh = D.norm3(Lv + np.array([0, 0, 1.0]))
        sp = np.clip(n[..., 0] * Hh[0] + n[..., 1] * Hh[1] + n[..., 2] * Hh[2], 0, 1) ** p_
        out = out + D.smoothstep(.35, .55, sp)[..., None] * k
    if rim is not None:
        rd = D.norm3(rim_dir if rim_dir is not None else (-Lv[0], -Lv[1], 0))
        nl = np.hypot(n[..., 0], n[..., 1]) + 1e-6
        side = np.clip((n[..., 0] * rd[0] + n[..., 1] * rd[1]) / nl, 0, 1)
        dd = cv2.distanceTransform((m.a > .5).astype(np.uint8), cv2.DIST_L2, 5)
        band = np.exp(-(np.maximum(0, dd - (ink or 0) * .5) / max(1.0, rim_px)) ** 2)
        r = (D.smoothstep(.15, .75, side) * band)[..., None] * rim_k
        out = out + (np.array(D.C(rim), np.float32) - out) * np.clip(r, 0, 1)
    pl.over_box(m, np.clip(out, 0, 1), m.a)
    if ink: ink_mask(pl, m, ink, ink_col)
    return m

def mask_of(shape, pad=8):
    return rast(shape, pad=pad)

def union_mask(shapes, pad=8):
    return rast(D.path_union(*shapes), pad=pad)

def alb_of(m, base):
    """an albedo canvas (Plane) for a mask: filled with base; paint markings on it, then form_alb(pl, m, alb_crop(m, plane))"""
    a = Plane(); a.rgb[:] = D.C(base); a.a[:] = 1; return a

def alb_crop(m, aplane):
    return m.crop_of(aplane.rgb)

def roll_plane(pl, ang, cx, cy):
    """turn a whole Plane's raster about (cx, cy) by ang degrees (clockwise on screen)"""
    if abs(ang) < .01: return pl
    M = cv2.getRotationMatrix2D((cx, cy), -ang, 1.0)
    q = Plane()
    q.rgb = cv2.warpAffine(pl.rgb, M, (W, H), flags=cv2.INTER_CUBIC, borderValue=0)
    q.a = np.clip(cv2.warpAffine(pl.a, M, (W, H), flags=cv2.INTER_CUBIC, borderValue=0), 0, 1)
    q.rgb = np.clip(q.rgb, 0, q.a[..., None]); q.ink_k = pl.ink_k; return q

def unroll_light(L, ang):
    a = math.radians(-ang); x, y = L[0] * math.cos(a) - L[1] * math.sin(a), L[0] * math.sin(a) + L[1] * math.cos(a)
    return (x, y, L[2])

def over(dst, src):
    """composite Plane src over Plane dst (premultiplied)"""
    a = src.a[..., None]
    dst.rgb[:] = src.rgb + dst.rgb * (1 - a); dst.a[:] = src.a + dst.a * (1 - src.a)
    return dst

def contact(pl, x, y, rx, ry, alpha=.75, blur=10, col=(.38, .28, .32)):
    """a soft contact shadow multiplied into what is already painted in this plane"""
    pl.multiply(ellipse(x, y, rx, ry), col, alpha=alpha, blur=blur)

def _rx(v, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); return np.array([v[0], v[1] * c - v[2] * s, v[1] * s + v[2] * c])
def _ry(v, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); return np.array([v[0] * c + v[2] * s, v[1], -v[0] * s + v[2] * c])
def _rz(v, deg):
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); return np.array([v[0] * c - v[1] * s, v[0] * s + v[1] * c, v[2]])

def head_pt(hx, hy, r, X, Y, Z, yaw, pitch):
    """a head-local point (X toward the head's LEFT = screen right at yaw 0, Y up, Z out of the face; units of r) -> screen x, y, z"""
    a, p = math.radians(yaw), math.radians(pitch)
    Xc = X * math.cos(a) + Z * math.sin(a); Zc = -X * math.sin(a) + Z * math.cos(a)
    Yc = Y * math.cos(p) - Zc * math.sin(p); Zc2 = Y * math.sin(p) + Zc * math.cos(p)
    return hx + Xc * r, hy - Yc * r, Zc2


# ============================================================================================================================

# ====================================================================== the source-tag plate (screen-fixed)
_TAGS = {}
def _tag_img(text, cap=38):
    k = (text, cap)
    if k in _TAGS: return _TAGS[k]
    f = font(cap / .72)
    tw = f.measureText(text)
    w, h = int(tw + 64), int(cap * 1.7)
    sf = skia.Surface(w + 16, h + 16); c = sf.getCanvas(); c.clear(0)
    sh = skia.Paint(AntiAlias=True, Color=skia.Color4f(0, 0, 0, .35)); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 5))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(8, 11, w, h), 16, 16), sh)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(8, 8, w, h), 16, 16), skia.Paint(AntiAlias=True, Color=skia.Color4f(.11, .09, .12, .88)))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(9.5, 9.5, w - 3, h - 3), 14.5, 14.5),
                skia.Paint(AntiAlias=True, Color=skia.Color4f(.96, .9, .78, .35), Style=skia.Paint.kStroke_Style, StrokeWidth=2))
    c.drawString(text, 8 + 32, 8 + h / 2 + cap / 2, f, skia.Paint(AntiAlias=True, Color=skia.Color4f(.96, .92, .84, 1)))
    _TAGS[k] = sf.makeImageSnapshot()
    return _TAGS[k]

def source_tag(c, text, p=1.0, x=80, y=236, cap=38):
    """the source plate: cream text (cap 38 px) on a dark rounded plate; its left edge at x, its middle at y. p: 0..1 slide-in
    progress from the left edge (eased here), >= 1 resting. Draw it OUTSIDE scenelib.camera (screen-fixed)."""
    if p <= 0: return
    img = _tag_img(text, cap)
    t = min(1.0, p); t = 1 - (1 - t) ** 3
    dx = -(img.width() + x) * (1 - t)
    c.drawImage(img, x - 8 + dx, y - img.height() / 2, LIN)


# ====================================================================== restore saturation inside a character after the grade
def restore(img, mask, sat=1.6, val=1.0):
    """give a region (alpha mask, full frame) its saturation back after the grade (the crow's blue-violet sheen, the boy's red cap)"""
    hsv = cv2.cvtColor(np.clip(img, 0, 1).astype(np.float32), cv2.COLOR_RGB2HSV)
    m = np.clip(mask, 0, 1).astype(np.float32)
    hsv[..., 1] = np.clip(hsv[..., 1] * (1 + (sat - 1) * m), 0, 1)
    if val != 1.0: hsv[..., 2] = np.clip(hsv[..., 2] * (1 + (val - 1) * m), 0, 1)
    return cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)


# ====================================================================== Director additions (crow_resentment lessons)
def grade_clamp(prm):
    """one fixed grade per shot, clamped (crow lesson): black point <= .05, gamma .45-2.6. Use on grade_params() before grade_fixed()."""
    b, g = prm[0], prm[1]
    return [min(float(b), .05), float(min(max(g, .45), 2.6))]

def keep_mix(img, painted, mask, keep=.8, blur=1.5, prm=None):
    """after the warm light pass and grade: mix the character's PAINTED colours (the raw composed layers, under the same fixed grade prm,
    WITHOUT the warm light pass / warm darks) back in inside its mask, so dark or warm objects (the assistants' black uniforms, the dog,
    the mustard hoodie, the kraft notebook, the black elastic) never go brown. keep .7-.85; only where nothing covers the character."""
    true = painted if prm is None else D.soften(grade_fixed(np.clip(painted, 0, 1), prm), .3, 1.0)
    am = cv2.GaussianBlur(np.clip(mask, 0, 1).astype(np.float32), (0, 0), blur)[..., None] * keep
    return np.clip(img * (1 - am) + true * am, 0, 1)



# ====================================================================== the shared palette (Director; A refines the values, never by eye per shot)
# ONE palette per shared place across all artists. Everyone imports PAL; nobody picks these colours by eye.
PAL = dict(
    # the old man
    hanbok_white="#f1ece2", hanbok_shade="#b9b4b8", hanbok_fold="#8f8a96", durumagi="#c9c8c4", headband="#1d1a1f", topknot="#eeeae6",
    brow_white="#f6f3ee", beard_white="#efebe6", cheek_pink="#f2a6a6", stick="#7a5634", sandal="#c9a96a", bottari="#6e7f9a",
    grass_stain="#6f8f3e",
    # the boy
    boy_jacket="#d9c9a8", boy_vest="#8a6646", boy_pants="#cfc3ac", braid="#2a2226", ribbon_red="#c23a32",
    # family
    son_jacket="#7a5a3e", dil_skirt="#2e3f66", dil_apron="#e6dcc8", girl_jacket="#e8c8c0",
    # villagers
    straw_hat="#c8a860", jige_wood="#7a5a38", tuft_white="#f6f4ee", laundry_white="#eceae4",
    # the jupan and the room props
    jupan_wood="#6a4626", jupan_frame="#4a2e1a", bead_year="#2e211b", bead_month="#d8c29a", bead_hi="#f2e2c4",
    quilt="#d9773a", quilt_sh="#8e4320", yo="#ece2cc", begae="#c8b48a", begae_cap="#a8402e", soban="#7a5232", porridge="#efe6d2",
    # the modern lesson
    cardigan="#8a8c90", rain_jacket="#2f7f86", wristband="#f4f4f2", letter="#f6f3ea", blouse="#cfd8e6", apron_rust="#b4522e",
    box_kraft="#b8925e", stall_awning="#d8b878",
    # places (each built once by its owner A; others use these values)
    grass_lit="#8fae52", grass_mid="#6c8e40", grass_shadow="#3f5a3a", path_earth="#b99a6c", stone_grey="#8a8a86", stone_dark="#4e4e50",
    pine_trunk="#8a4a32", pine_needle="#355a3a", ridge_near="#6a7a7e", ridge_far="#9aa6b0", haze="#d8dcd6",
    thatch="#c9a868", mud_wall="#b08a62", stone_wall="#8c8478", onggi="#5a3a2a", stream="#7f9eb0", cloth_strips="#efe8dc",
    cairn="#8e8a80", jangseung="#7a6450",
    ondol_floor="#c99a52", ondol_floor_sh="#7a5a30", hanji="#efe4c8", lattice="#6a4a2e", screen_plum="#e6d8bc",
    sky_afternoon="#a8c8e0", sky_dusk_blue="#4e6290", sky_morning="#bcd8ec", sky_sunset="#e8a868", sky_sunrise="#f0b888",
    light_warm="#ffd290", light_gold="#ffcc70", light_cool="#a8b8d8", room_grey="#7c8494", room_night="#2c3448", lamp_oil="#ffb050",
    modern_bed="#9aa0aa", park_dawn="#e8b8a8", shelter="#5a6470", street_evening="#e8a060",
)
# section backdrops for the Director's placeholder cards only (placeholder.py)
SECTION_BG = {
    "Hook": ("sky_afternoon", "grass_mid"), "He gives up": ("sky_dusk_blue", "room_grey"), "The countdown": ("room_grey", "ondol_floor_sh"),
    "The boy's question": ("light_warm", "ondol_floor"), "He falls again": ("sky_morning", "grass_lit"),
    "The happy end": ("sky_sunset", "thatch"), "The lesson": ("light_cool", "shelter"), "The moral": ("sky_sunrise", "grass_shadow"),
}

# ====================================================================== continuity switches (only through these arguments; never improvised)
CHEEKS = ("pink", "drained", "returned")                   # pink to 'white' (6); drained 6-35; returned from 'wide' (36) on
HEALTH = ("well", "shaken", "weak", "frail", "strong")      # story order; 'later' age re-uses strong
AGE = ("now", "later")                                      # later = years later: porch (47) and the lesson/moral shots of him (48-50, 57, 59-60)
CLOTHES = ("outdoor", "bed", "later")
STAINS_MAX = 3                                              # grass stains on the bed clothes during the montage (39-46)
QUILT = ("on", "thrown")
BOY_AGE = ("boy", "grown")
VILLAGERS = ("jige_farmer", "grandma_a", "grandma_b", "peddler", "child_a", "child_b")
MODERN = ("diag_man", "diag_woman", "layoff_woman", "customer")

# ====================================================================== the jupan (running device): bead states, set by the shot list
JUPAN_RODS = 12                                             # beads per rod: YEARS rod (big, dark) and MONTHS rod (small, light)
JUPAN_FALLBACK = False                                      # A sets True if the 270x480 test fails (lead decision 9)
def jupan_state(years=3, months=0, second=0):
    """beads counted UP: years 0..12 on the years rod, months 0..12 on the months rod, second = beads up on the SECOND jupan (montage)"""
    assert 0 <= years <= JUPAN_RODS and 0 <= months <= JUPAN_RODS and 0 <= second <= JUPAN_RODS
    return dict(years=years, months=months, second=second)

# ====================================================================== the one top-down composition (meme plan 4.2: the backbone)
# Screen placement for every top-down body shot (4, 21-23, 45, 53, 58): head centre, head radius, body axis, the jupan / letter centre.
TOPDOWN_LOCK = dict(head=(540, 430), head_r=120, axis_deg=0, chest_prop=(540, 800), prop_w=0.40, lens="straight down, 3.2 m up")

# ====================================================================== the two shared layouts: camera and light-state names (A builds them)
PASS_CAMS = ("PATH_WALK", "STONE_GROUND", "SLOPE_HIGH", "FOOT_TOPDOWN", "FOOT_SIT", "FACE_CLOSE", "VILLAGE_STREAM", "CAIRN_LOW",
             "STONE_REVERSE", "SHADOW_CLOSE", "FOOT_HIGH", "LANE_TRACK", "YARD_GATE", "LANE_LOW", "CREST_TRUST", "CLIMB_LOW",
             "MONTAGE_LOCK", "FOOT_CROWD", "PORCH_DUSK", "SEASONS_LOCK", "STONE_STAND", "SUNRISE_PATH")
PASS_TOD = ("afternoon_warm", "afternoon_shadow", "dusk_blue", "day_soft", "morning_gold", "morning_high", "sunset_amber", "dusk_years",
            "summer", "autumn", "winter", "spring", "sunrise")
ROOM_CAMS = ("FLOOR_SIDE", "DOORSILL_LOW", "SOBAN_LOW", "OTS_SON", "FAMILY_HIGH", "MAT_LOW_FACE", "HANDS_HIGH", "BED_TOPDOWN",
             "FACE_HIGH", "DOOR_IN", "BOY_CLOSE", "BOY_SIT_HIGH", "TWO_SHOT", "BOY_TIER", "TIER4_LOW", "PILLOW_CLOSE", "UPRIGHT_LOW",
             "QUILT_THROW", "DOOR_HALF", "DOORWAY_OTS")
ROOM_TOD = ("day_grey", "night_lamp", "dim_grey", "cycle", "boy_day", "tier1", "tier2", "tier3", "tier4", "dark_cool", "door_bright")


# ============================================================================================================================
# ====================================================================== THE CAST (Artist A builds from here)
# ============================================================================================================================
# ====================================================================== THE DOG CAST (Artist A builds from here)
# ============================================================================================================================
ball_head = head

def HSPEC(**kw):
    """a face spec for the ball heads (draw_face): eyes open|half|closed|happy|squint|wide, lid, brows calm|angry|sad|up|raised|smug|
    skeptic|none, brow_w (x thickness), brow_col, mouth smile|smirk|flat|frown|open|talk|laugh|o|grit|purse, look (x, y), marks"""
    s = dict(eyes="open", iris="#4a3022", lid=.1, brows="calm", mouth="smile", look=(0, 0), eye_lon=27, eye_lat=-2)
    s.update(kw); return s

def _sh(col, k=.5): return mix(col, "#140c18", k)

def ball(p, x, y, hr, L, rd=None, ink=12, rim=RIM, col=None):
    """a lone round ball hand (no digits): for a hand drawn OVER a prop whose sleeve was drawn under it"""
    form(p, ellipse(x, y, hr, hr * .97), col or SKIN, light=L, shade=SKIN_SH, core=.2, grad=.7, bounce="#dcb49a", bounce_k=.4, rim=rim,
         rim_dir=rd, rim_px=4, ink=ink * .9, R=hr)




def _todo(name):
    raise NotImplementedError("mountain_cast.%s: Artist A has not delivered it yet (CAST_READY = False)" % name)

def old_man(p, hx, hy, r, yaw=0.0, pitch=0.0, spec=None, L=(-.4, -.5, .75), rd=(1, -.3), cheeks="pink", health="well", age="now",
            clothes="outdoor", stains=0, pose="stand", arms=(), stick=None, bundle=False, jupan=None, **hooks): _todo("old_man")
def boy(p, hx, hy, r, yaw=0.0, pitch=0.0, spec=None, L=(-.4, -.5, .75), rd=(1, -.3), age="boy", pose="stand", arms=(), jupan=None,
        under_quilt=False, **hooks): _todo("boy")
def son(p, hx, hy, r, yaw=0.0, pitch=0.0, spec=None, L=(-.4, -.5, .75), rd=(1, -.3), pose="kneel", arms=(), **hooks): _todo("son")
def daughter_in_law(p, hx, hy, r, yaw=0.0, pitch=0.0, spec=None, L=(-.4, -.5, .75), rd=(1, -.3), pose="kneel", arms=(), **hooks): _todo("daughter_in_law")
def granddaughter(p, hx, hy, r, yaw=0.0, pitch=0.0, spec=None, L=(-.4, -.5, .75), rd=(1, -.3), pose="kneel", arms=(), **hooks): _todo("granddaughter")
def villager(kind, p, hx, hy, r, yaw=0.0, pitch=0.0, spec=None, L=(-.4, -.5, .75), rd=(1, -.3), pose="stand", **hooks): _todo("villager")
def modern(kind, p, hx, hy, r, yaw=0.0, pitch=0.0, spec=None, L=(-.4, -.5, .75), rd=(1, -.3), pose="stand", outfit=None, **hooks): _todo("modern")
def jupan(p, x, y, w, ang=0.0, L=(-.4, -.5, .75), rd=(1, -.3), state=None, second=False, **hooks): _todo("jupan")
def quilt(p, *a, **k): _todo("quilt")
def mat(p, *a, **k): _todo("mat (yo + begae)")
def soban(p, *a, **k): _todo("soban")
def prop(name, p, *a, **k): _todo("prop %s" % name)

class Pass:
    """the village, the slope, the stone, the cairn, the house and porch: ONE 3D layout (A). cam(name) / render(cam, tod, **opts)"""
    def cam(self, name): _todo("Pass.cam")
    def render(self, cam, tod, **opts): _todo("Pass.render")

class Room:
    """his ondol room: ONE 3D layout (A). cam(name) / render(cam, tod, door=0..1, quilt='on'|'thrown', **opts)"""
    def cam(self, name): _todo("Room.cam")
    def render(self, cam, tod, **opts): _todo("Room.render")

def cast_hash():
    """the hash B and C put in their bake keys (Keeper already includes it)"""
    return _filehash(__file__, D.__file__)
