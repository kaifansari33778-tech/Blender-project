"""lizard_cast.py - THE SHARED CAST FILE of lizard_chicken (UNLEARN, the lizard who rescued chickens). OWNER: Artist A.
B and C import it READ-ONLY (import lizard_cast as LC) and ask A for changes in build/requests_to_A.md. Built on
agents/artist/kit/depthlight.py. The helpers in the first part are COPIED from video/friends/build/friends_cast.py by the Director
on 2026-12-13 (unchanged; they came from old_mountain and dog_farmer): Cam, form_m, the ball head and face (draw_face), hair, beanie,
bean, arms, folds, mottle (NEVER as surface noise on a flat gate: drawn detail only), knit, fonts (doodle.face, no Windows paths),
clouds, Keeper (kept-picture cache keyed on THIS file's hash + depthlight.py + the caller's own files = THE CAST-HASH BAKE KEY),
sprite_of, put, grade_params / grade_fixed / finish / light_pass (one fixed grade per shot), the source-tag plate, restore(),
grade_clamp() (black point <= .05, gamma .45-2.6), keep_mix() (mix painted colours back inside a mask after the grade), HSPEC and ball().

STATUS: DELIVERED by Artist A 2026-12-13 (CAST_READY). Read 'AS BUILT' below the API notes for the real call shapes.
(The Director's stub text follows for the record.) When A delivers, set the three flags True, log the change below, and FREEZE the API
(dog_farmer lesson): additions only, because each edit changes this file's hash and re-bakes B's and C's kept pictures.

CHANGES (newest last; after CAST_READY additions only, each logged here):
  Director 2026-12-13  stub: helpers (from lizard_cast.py), PAL, SECTION_BG, the continuity switches (LIZ_FACES, LIZ_POSES, BELLY,
                       TONGUE, GARLAND_STATES, LETTER_STATES, FLOCK_SIZES, PILE_MAX / NEW_PILE_MAX, HENS, HEN_MARKS), the RiverWorld
                       camera and light-state names (RIVER_CAMS, RIVER_TOD), the people-world names (STREET_CAMS, STREET_TOD).

  Artist A 2026-12-13  DELIVERED (CAST_READY = RIVER_READY = SETS_READY = True). The cast below is real; StreetWorld stays C's (cast_C.py).
                       FROZEN LENSES (others render them): RESCUE_LOW (2, 19-21; the rescue drawing = RESCUE_POSE below), R_CAM (B: 22-23),
                       NR_CAM (C: 47, 50). Their eye/target/f in RiverWorld.CAMS and their designed back row (DESIGN) never change.
  Artist A 2026-12-13  CORRECTION (C's request, person() only; changes person() output, nothing else): the bean's hard core
                       (core .1 on a near-flat dome) left a dark brown blot at the bean's lower corner and on the sleeves, read as a
                       stain. person() now forms the bean with no hard core (grad .8, R = 2.2 r: a soft roll-off) and calls arm() with
                       the new arg sleeve_core=None. arm(..., sleeve_core=.12) is a pure addition: default output unchanged.
  Artist A 2026-12-13  B's requests: lizard(..., stride=1.0) via hooks (crawl legs only; stride=-1 = the other stride; default output
                       unchanged). falling_feather(): P[i][:2] (it raised before, so no existing output changes).
API TO BUILD (A; names fixed by ../shotlist_full.json + ../artist_requests.md; every continuity state ONLY through these arguments):
  lizard(p, x, y, s, yaw, pitch, L, rd, pose='sit', face='public', belly=0, tongue=0, garland='none', wet=0.0, jaw=0.0,
         holds=None, **hooks) -> anchors (head (x, y, r), eyes, snout tip, jaw hinge, chest, forefeet, tail tip, mask)
       THE LIZARD: an Asian water monitor drawn as an ANIMAL (four clawed feet, long tail, NO hands, NO arms, NO standing upright):
       olive-black body with rows of PALE YELLOW RING SPOTS, a long snout, a forked tongue, small round eyes with a catchlight. Head and
       chest 35-60 % of the frame width in his close shots. His colour is OLIVE-BLACK + YELLOW RINGS; nobody else wears yellow rings.
       pose in LIZ_POSES; face in LIZ_FACES: 'public' (eyes soft, a slight smile line, chin up: THE RESCUE POSE face) | 'private' (eyes
       half-lidded, flat, still: on the rock at night) | 'scan' (eyes sliding sideways, G1/G6b) | 'lens' (55: head turned to camera).
       belly 0..2 (fuller after each night, never shrinking inside a section); tongue 0..3 (G3 flick frames); garland in GARLAND_STATES
       (the daisy chain the hens crown him with; wilts by section); wet 0..1 (dripping from the river).
  hen(kind, p, x, y, s, yaw, pitch, L, rd, pose='stand', face='calm', wet=0.0, **hooks) -> anchors (head, eyes, beak, feet, mask)
       a hen drawn as an animal: round body, small head, comb and wattle, two legs, readable at 270x480 (body at least 120 px at 1080 in
       any shot where she must read). kind in HENS; each has ONE mark (HEN_MARKS), the same in every shot.
  goldie(p, x, y, s, yaw, pitch, L, rd, pose=..., face=..., wet=0.0, **hooks)   THE GOLDEN-RUFFED HEN (the one he rescued in shot 1 = the
       LAST chicken): warm brown body, a bright GOLDEN NECK RUFF (always visible, her identifier), wet=1 in shots 1-4 (ruff dripping, flat).
  flock(p, n, region, L, rd, seed=0, golden=True, **hooks)   n in FLOCK_SIZES; the golden hen placed by name when golden=True.
  frog(p, x, y, s, L, rd, face='side_eye')   the one witness (G4b, shot 15): small green frog on a lily pad.
  rock(p, which='old', L=..., rd=..., letters='none', daisies=True, pile=0, feathers=None, **hooks)   THE ROCK (running device): one
       flat-topped grey river boulder with a moss cap; FRONT (flock side): letters in LETTER_STATES, 'HERO' scratched in the mud (6 on,
       fading; thick 60 px+ strokes, the only story text) and daisies along the top edge; BACK (river side, R_CAM): the hollow with the
       feather pile (pile 0..PILE_MAX, feathers = the hens' colours in order, PILE_COLOURS). which='new': THE NEW ROCK (new_pile 0..3).
  pile(p, x, y, h, L, rd, golden=False, new=False)   the FEATHER PILE behind the rock: h 0..PILE_MAX (old) / 0..NEW_PILE_MAX (new),
       readable at 270x480, grows, NEVER counted; golden=True adds the one golden feather on top (30 onward).
  feather_burst(p, x, y, t, L, rd, gold=True)   the kill burst (29): golden and brown feathers flying out, frame t of 0..1.
  blood(p, shape, L)   FLAT CARTOON RED on the moonlit rock (29-30), no gloss, no drips beyond the rock top (user standing rule).
  person(p, x, y, s, yaw, L, rd, pose='walk', role='plain', umbrella=False, **hooks)   a white ball-head figure seen at DISTANCE (35-43):
       role in ROLES, one colour each (ROLE_COLOURS), round ball hands, a face always readable; 'you' = golden-buff sweater with a black
       collar (Goldie's colours), 'protector' = olive cardigan with small pale-yellow rings (the monitor's bands), kind face, never a
       monster or a likeness; his shadow is lizard_shadow().
  gate(p, x, y, s, t, L, rd)   the bamboo hen-house gate at the new bend swinging shut (48), t 0..1 as latched drawings.
  lizard_shadow(p, from_xy, wall_pts, L)   the protector's shadow on the wall drawn as THE LIZARD'S SILHOUETTE (36, 39, 40).
  RiverWorld()   ONE 3D layout: a slow brown tropical river with water hyacinth and reeds, a sand strip, bamboo, THE ROCK on the bank
       (front faces the flock, back faces the river and the pile), the roost log, the bamboo-and-thatch chicken house on stilts, the forest
       edge; site 'old' (P1), the forest between (P2), site 'new' (P3: the second bend, THE NEW ROCK, the new hen house with a GATE).
       cam(name) for RIVER_CAMS; render(cam, tod, site=..., flock=..., pile=..., new_pile=..., garland=..., letters=...) for RIVER_TOD.
  StreetWorld()   C's people layout (P4-P7): the street wall and lamp, the rain street, the home window, the office door, the plain
       columned building (NO flag, emblem, words or real country). C may build it in cast_C.py instead; A only supplies person() and
       lizard_shadow().
No grain anywhere. Readable text in pictures: only HERO in the mud (6 onward) and the four source tags; no logos, brands, signs,
numerals, flags or emblems anywhere else. Nights are never flat black: moon rims, a blue-violet palette, darks neutral.
AS BUILT (Artist A, 2026-12-13; the real signatures, all screen-space px unless named):
  lizard(p, x, y, s, yaw=-35, pitch=8, L, rd, pose='rock_sit', face='public', belly=0, tongue=0, garland='none', wet=0, jaw=None,
         holds=None, persp=9, head_yaw=0, head_pitch=0, lid/look/catch/smile overrides, raise_k=1, tail_k=1, after=None,
         silhouette=None) -> anchors {head, eye, eyes, snout, hinge, jaw_hold, chest, feet{fl,fr,hl,hr}, tail, box, neck_ring,
         tongue_tip}. (x, y) = the HEAD centre, s = HEAD LENGTH px. yaw 0 = facing the lens, -90 profile facing left, +90 right,
         180 away. Poses: LIZ_POSES (LIZ_POSE_DEF adds 'loom', 'climb', 'swim'). Faces: LIZ_FACES + 'shut'. holds(p, anchors) is
         called before the head and jaws: put a held hen's anchors['back'] on anchors['jaw_hold'].
  RESCUE_POSE: the frozen rescue drawing on RESCUE_LOW: lizard(p, **RESCUE_POSE, L=..., rd=..., holds=...) (2, 19, 20, 21).
  hen(kind, p, x, y, s, yaw, pitch, L, rd, pose in HEN_POSES, face in HEN_FACES, wet, look=(dx, dy), beak=None, head_dx/head_dy,
      simple=None, silhouette=None) -> {head, eye, eyes, beak, back, feet, body, box}; (x, y) = body centre, s = body length.
      kind in HENS + HEN_KINDS (brown gold black red white speckle rooster). goldie(p, x, y, s, ...) = hen('goldie', ...).
  flock(p, n, region=(x0, y_far, x1, y_near), L, rd, seed, golden=True, pose 'peck'|'awed'|'cheer'|'sleep'|'stand', s_far, s_near,
        look_at=(x, y)) -> hen anchors; the same slots per (region, seed), a smaller n keeps a fixed subset (only shrinks).
  log_row(p, a, b, r, slots (ROW_SLOTS kinds or None), pose 'look'|'asleep', L, rd, hen_s): the roost log with its row (screen space).
  frog(p, x, y, s, L, rd, face='side_eye'|'calm').
  rock(p, which='old'|'new', L, rd, letters, daisies, pile, x, y, w, view 'back'|'front', golden, new_pile, glint, blood_spots)
      -> {top, top_y, top_rect, hollow, pile_top, box}; (x, y) = the middle of its base line, w = its width px.
  pile(p, x, y, h, L, rd, golden, new, w=300, glint, view 'side'|'top') -> {top, box}; feather(p, x, y, ln, ang, col, ...);
  falling_feather(p, path, t, ln, ...); feather_burst(p, x, y, t, L, rd, gold, n, size, seed); blood(p, [(x, y, r)], L, k);
  gate(p, x, y, s, t, L, rd); person(p, x, y, s(head r), yaw, L, rd, pose, role, umbrella) -> {head, hands, feet, shoulder, box};
  lizard_shadow(p, from_xy, wall_pts=[tl, tr, br, bl], L, col, alpha, head_down) (flat dark lizard silhouette warped to the quad).
  RiverWorld().render(cam, tod, row=None, row_pose='look', pile, new_pile, golden, letters, daisies, blood_spots, glint, rock_view,
      rock, house, log, props, reeds, front_depth, extra) -> dict(img, occl, depth, mat, pts, L, light, rim_dir, tint, rock, ...).
      RiverWorld.cam(name, cx, cy, zoom), cam_at(eye, target, f, ...), tint(tod) (multiply figures by it: nights blue, never black).
      World points ROCK_OLD/ROCK_TOP/ROCK_NEW/NEW_TOP/LOG_OLD/LOG_NEW/HOUSE_OLD/HOUSE_NEW; rock width ROCK_W m.
"""
CAST_READY = True
RIVER_READY = True
SETS_READY = True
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
        if z < .12 or mood in ("none", "swirl"): continue
        sq = max(.25, z)
        ek = spec.get("eye_k", 1.0)
        rx, ry = r * .115 * sq ** .8 * ek, r * .16 * ek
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
        elif mt == "hum":   # a small content hum: a little round o
            pe = ellipse(mx, my, w * .22, r * .045)
            pl.flat(pe, "#5a2a30", clip=hm); pl.ink(pe, lw * .8, INK)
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
        sleeve_end=1.0, hand_col=None, sleeve_core=.12):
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
        m = form(pl, sleeve, col, light=light, shade=mix(col, "#140c18", .5), core=sleeve_core, grad=.75, rim=rim, rim_dir=rim_dir, rim_px=6, ink=0, R=w)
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
    lizard_cast.py, depthlight.py, any `files` and `extra`. Returns (image, (x0, y0)).
    THE CAST-HASH BAKE KEY (fish lesson): the key holds the hash of THIS shared cast file (and depthlight.py), so every edit A makes to
    lizard_cast.py re-bakes every kept picture of every artist. B and C pass files=[their own cast/helper files] so their own edits re-bake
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


# ====================================================================== the shared palette (Director; A refines the values once, then frozen)
# ONE palette per shared place across all artists. Everyone imports PAL; nobody picks these colours by eye.


# ====================================================================== palette (one palette per shared place; A may tune values, never names)
PAL = dict(
    # the lizard (olive-black + pale yellow rings are his alone)
    liz_body="#46423a", liz_body_sh="#1e1c1a", liz_ring="#e6d68a", liz_throat="#e9dca0", liz_tongue="#b86aa8", liz_eye="#c8a040",
    liz_claw="#2a2620",
    # the hens (one mark each; Goldie's golden-buff and black-laced ruff are never reused by a hen)
    goldie_body="#d8a24a", goldie_ruff="#f2c440", goldie_lace="#2a2018", pearl_white="#f2efe6", comb_red="#d8383a", wattle_red="#c83034",
    dot_black="#2e2c30", dot_bar="#e8e4dc", rusty_red="#a24a2a", blackhen="#2a2830", speckled_grey="#9aa0a4", speckled_crest="#f4f2ec",
    flock_brown="#8a5a34", flock_gold="#c89a52", flock_black="#34303a", rooster_sickle="#1e4a3a", beak="#e8b84a", hen_leg="#e0b050",
    wet_dark="#5a4a3a", frog_green="#5ab83a", lily_pad="#4a8a3a",
    # THE ROCK, the pile, the garland, the kill
    rock_grey="#8a8a86", rock_sh="#4a4c52", moss="#6a7a3a", mud="#5a4630", mud_letters="#2e2418", daisy_white="#f6f2e8", daisy_eye="#f0c030",
    garland_wilt="#c8c090", garland_brown="#8a6a40", garland_dead="#5a4a36", blood_red="#c81e24", feather_white="#f4f0e8",
    # the old bank (golden afternoon, the river always cool brown-green under the bank)
    river_brown="#6a5638", river_shade="#2e3a34", river_lit="#a88a5a", hyacinth="#5a8a4a", hyacinth_flower="#b8a0d8", reeds="#7a8a40",
    sand="#c8a878", bamboo="#8aa04a", bamboo_sh="#4a5a2a", thatch="#a88a50", stilt_wood="#6a4a2e", sky_gold="#f2c27a", sky_low="#f6dca8",
    # nights (never flat black: blue-violet with silver moon rims)
    night_blue="#1e2a44", night_violet="#2e2a4a", moon_rim="#d8e4f4", moon="#f0f2e8", night_water="#24344a",
    # dawn, overcast, dusk
    dawn_grey="#9aa4b4", dawn_pink="#e8b0a0", overcast="#b8bcb8", dusk_orange="#e8884a", dusk_violet="#6a4a7a",
    # the forest
    forest_green="#2e4a2e", fern="#4a7a3a", fig_root="#6a5a44", shaft_cold="#c8d8e0",
    # the new bend (blue hour; never a warm sunset under ROCK)
    bluehour="#2a3a5a", bluehour_band="#a8b8cc", new_gate="#9a8a50",
    # the people (35-43)
    you_buff="#d8a24a", you_collar="#2a2018", protector_olive="#4a5030", protector_ring="#e6d68a", plain_coat="#5a6478",
    street_blue="#1e2a40", lamp_warm="#ffb860", wall_plaster="#8a8478", rain="#a8b8cc", window_warm="#f2c070", curtain="#c89a6a",
    office_cool="#8a96a6", frosted="#c8d4dc", lanyard="#3a4a6a", card_blank="#d9dde2", column_stone="#b8b0a0",
)
# section backdrops for the Director's placeholder cards only (placeholder.py; keys are the start of the shot list's section names)
SECTION_BG = {
    "Hook": ("sky_gold", "river_shade"), "The first night": ("night_violet", "night_blue"), "Missing": ("dawn_grey", "night_blue"),
    "The rescues": ("overcast", "dusk_violet"), "Night after night": ("night_violet", "night_blue"), "The lizard moves on": ("fern", "forest_green"),
    "The lesson": ("lamp_warm", "street_blue"), "The new flock": ("dusk_violet", "bluehour"),
}

# ====================================================================== continuity switches (only through these arguments; never improvised)
LIZ_FACES = ("public", "private", "scan", "lens")
LIZ_POSES = ("jaws_carry", "rescue_pose", "set_down", "crowd_surf", "rock_sit", "rock_settle", "rock_bask", "crawl", "scan", "strike",
             "chin_tuck", "lens_turn")
BELLY = (0, 1, 2)                       # rounder after nights; never shrinks inside a section
TONGUE = (0, 1, 2, 3)                   # G3 tongue flick frames (10)
GARLAND_STATES = ("none", "fresh", "wilting", "brown", "dead", "fresh2")       # story order; fresh2 = the new flock's chain (44 on)
LETTER_STATES = ("none", "fresh", "faint", "washed")                           # HERO in the mud on THE ROCK's front
FLOCK_SIZES = (200, 199, 150, 120, 80, 25, 12, 4, 1, 0)                        # the old flock, never grows
PILE_MAX = 13                           # the old pile stages 0..13, never counted on screen
NEW_PILE_MAX = 3                        # the new rock's pile 0..3
PILE_COLOURS = ("feather_white", "dot_black", "rusty_red", "flock_brown", "flock_gold", "flock_black", "goldie_ruff")   # white first, golden last on top
HENS = ("goldie", "pearl", "dot", "rusty", "blackhen", "speckled")
HEN_MARKS = dict(goldie="black-laced golden neck ruff", pearl="tall red comb flopped to one side", dot="crooked comb over one eye",
                 rusty="always mid-peck, head low", blackhen="black, half size when wet (20)", speckled="speckled grey, white crest (new flock)")
ROLES = ("plain", "you", "protector")
ROLE_COLOURS = dict(plain="plain_coat", you="you_buff", protector="protector_olive")
SITES = ("old", "forest", "new")
RIVER_CAMS = ("WATERLINE", "RESCUE_LOW", "EYE_CLOSE", "SETDOWN", "SURF_LOW", "HERO_MUD", "LOG_SIDE", "R_CAM", "LOG_OTS", "ROCK_CLOSE",
              "LOG_HIGH", "LOG_END", "FROG_EDGE", "DOT_TURN", "FLOCK_HIGH", "SPLASH_OTS", "LAST_LOG", "GOLDIE_LOW", "GOLDIE_OTS",
              "GOLDIE_CLOSE", "KILL_LOW", "PILE_CLOSE",                                          # site 'old' (P1)
              "FERN_LOW", "ROOTS_HIGH",                                                          # the forest (P2)
              "NEW_ARRIVE", "SCAN", "STILL_LOW", "ROOST_FOOT", "MOON_GUARD", "NR_CAM", "GATE", "REFLECT", "REEDS_RUN", "CHIN_TUCK",
              "NR_CAM_WIDE", "NR_CAM_PUSH", "LENS_TURN")                                         # site 'new' (P3)
RIVER_TOD = ("golden", "golden_shade", "night", "dawn", "dawn_warm", "overcast", "dusk", "moon", "timelapse", "forest", "morning",
             "late_dusk", "bluehour")
STREET_CAMS = ("WALL_TWO", "WALL_SHADOW", "STREET_WALK", "UMBRELLA", "FACE_UMBRELLA", "STREET_SHADOW", "HOME_WINDOW", "OFFICE_DOOR",
               "BUILDING_LOW")                                                                    # P4-P7 (C)
STREET_TOD = ("dusk_lamp", "night_lamp", "night_rain", "night_window", "office_cool", "dusk_flood")


# ============================================================================================================================
# ====================================================================== THE CAST (Artist A builds from here)
# ============================================================================================================================
ball_head = head

def HSPEC(**kw):
    """a face spec for the ball heads (draw_face): eyes open|half|closed|happy|squint|wide|swirl|none, lid, brows calm|angry|sad|up|raised|
    smug|skeptic|none, brow_w (x thickness), brow_col, mouth smile|smirk|flat|frown|open|talk|laugh|o|grit|purse|hum, look (x, y), marks"""
    s = dict(eyes="open", iris="#4a3022", lid=.1, brows="calm", mouth="smile", look=(0, 0), eye_lon=27, eye_lat=-2)
    s.update(kw); return s

def _sh(col, k=.5): return mix(col, "#140c18", k)

def ball(p, x, y, hr, L, rd=None, ink=12, rim=RIM, col=None):
    """a lone round ball hand (no digits): for a hand drawn OVER a prop whose sleeve was drawn under it"""
    form(p, ellipse(x, y, hr, hr * .97), col or SKIN, light=L, shade=SKIN_SH, core=.2, grad=.7, bounce="#dcb49a", bounce_k=.4, rim=rim,
         rim_dir=rd, rim_px=4, ink=ink * .9, R=hr)


def _todo(name):
    raise NotImplementedError("lizard_cast.%s: Artist A has not delivered it yet" % name)

class _Layout:
    CAMS = (); TOD = ()
    def cam(self, name): _todo("%s.cam" % type(self).__name__)
    def render(self, cam, tod, **opts): _todo("%s.render" % type(self).__name__)

class StreetWorld(_Layout):
    """the people places P4-P7 (C may build these in cast_C.py instead)."""
    CAMS = STREET_CAMS; TOD = STREET_TOD


# ============================================================================================================================
# ====================================================================== THE LIZARD (Artist A, 2026-12-13)
# A small 3D rig of spheres and ellipsoids (units = one HEAD LENGTH), posed per drawing, projected with a mild perspective and painted
# as a few big forms (torso+tail, neck, head, lower jaw, four legs) in depth order, each with ONE form shading, a warm rim from the back
# light and a warm ink line. The pale yellow rings are drawn ON the surface (rows across the back, foreshortened), never noise.
_LIZ_INK = (0.17, 0.13, 0.12)
def _ry3(P, deg):
    a = math.radians(deg); c, s_ = math.cos(a), math.sin(a); P = np.asarray(P, float)
    return np.stack([P[..., 0] * c + P[..., 2] * s_, P[..., 1], -P[..., 0] * s_ + P[..., 2] * c], -1)
def _rx3(P, deg):
    """rotate about x: positive turns +z (forward) toward +y (up)"""
    a = math.radians(deg); c, s_ = math.cos(a), math.sin(a); P = np.asarray(P, float)
    return np.stack([P[..., 0], P[..., 1] * c + P[..., 2] * s_, -P[..., 1] * s_ + P[..., 2] * c], -1)

class _Proj:
    """body frame (x right, y up, z forward, head lengths) -> screen px: yaw (0 = facing the lens, +90 = profile facing screen right),
    pitch (+ = seen from above), a mild perspective (persp head lengths to the lens), scale s, the head centre on (x, y)"""
    def __init__(self, x, y, s, yaw, pitch, persp, origin):
        self.x, self.y, self.s, self.yaw, self.pitch, self.persp = x, y, s, yaw, pitch, persp
        self.o = self.view(np.asarray(origin, float))
    def view(self, P):
        P = _ry3(P, self.yaw)
        a = math.radians(self.pitch); c, s_ = math.cos(a), math.sin(a)
        return np.stack([P[..., 0], P[..., 1] * c - P[..., 2] * s_, P[..., 1] * s_ + P[..., 2] * c], -1)
    def k(self, V): return self.persp / np.maximum(self.persp - (V[..., 2] - self.o[..., 2]), .25)
    def pt(self, P):
        V = self.view(np.asarray(P, float)); k = self.k(V)
        return np.stack([self.x + (V[..., 0] - self.o[0]) * k * self.s, self.y - (V[..., 1] - self.o[1]) * k * self.s], -1)
    def r(self, P, r): return r * self.k(self.view(np.asarray(P, float))) * self.s
    def z(self, P): return self.view(np.asarray(P, float))[..., 2]

def _circ(cx, cy, r, n=20):
    t = np.linspace(0, 2 * math.pi, n, endpoint=False); return np.stack([cx + r * np.cos(t), cy + r * np.sin(t)], -1)

def _chain_path(pr, pts, rads):
    """silhouette of a chain of spheres (union of the hulls of consecutive pairs)"""
    xy = pr.pt(pts); rr = [pr.r(P, r) for P, r in zip(pts, rads)]
    paths = []
    for i in range(len(pts) - 1):
        q = np.concatenate([_circ(xy[i][0], xy[i][1], rr[i]), _circ(xy[i + 1][0], xy[i + 1][1], rr[i + 1])])
        paths.append(hull(q))
    return D.path_union(*paths) if len(paths) > 1 else paths[0]

def _ell_pts(C, ax, n=10, R=None):
    u, v = np.meshgrid(np.linspace(0, 2 * math.pi, n, endpoint=False), np.linspace(-1.3, 1.3, max(5, n // 2)))
    P = np.stack([np.cos(v) * np.cos(u) * ax[0], np.sin(v) * ax[1], np.cos(v) * np.sin(u) * ax[2]], -1).reshape(-1, 3)
    if R is not None: P = R(P)
    return P + np.asarray(C, float)

def _bez(a, b, c, n):
    t = np.linspace(0, 1, n)[:, None]; a, b, c = (np.asarray(v, float) for v in (a, b, c))
    return (1 - t) ** 2 * a + 2 * (1 - t) * t * b + t * t * c

# pose table: neck rise / length (head centre from the shoulders), head pitch (+ chin up), head turn (about the neck), body clearance
# above the ground (high walk .5, belly down ~0), leg set, tail sway, jaw opening (0..1), body pitch (+ front up)
LIZ_POSE_DEF = dict(
    jaws_carry=dict(rise=.55, nlen=1.05, hp=14, turn=0, clear=.42, legs="walk", sway=.6, jaw=.10, bp=6),
    rescue_pose=dict(rise=.72, nlen=1.0, hp=22, turn=0, clear=.55, legs="raise", sway=.8, jaw=.10, bp=10),
    set_down=dict(rise=-.05, nlen=1.15, hp=-38, turn=0, clear=.4, legs="walk", sway=.5, jaw=.35, bp=-4),
    crowd_surf=dict(rise=.5, nlen=1.0, hp=24, turn=0, clear=.2, legs="splay", sway=.3, jaw=0, bp=4),
    rock_sit=dict(rise=.5, nlen=.95, hp=16, turn=0, clear=.06, legs="prop", sway=1.0, jaw=0, bp=8),
    rock_settle=dict(rise=.25, nlen=1.0, hp=6, turn=0, clear=0.0, legs="flat", sway=1.0, jaw=0, bp=2),
    rock_bask=dict(rise=.02, nlen=1.05, hp=-4, turn=0, clear=-.02, legs="flat", sway=1.1, jaw=0, bp=0),
    crawl=dict(rise=.12, nlen=1.05, hp=-6, turn=0, clear=.04, legs="crawl", sway=1.3, jaw=0, bp=0),
    scan=dict(rise=.55, nlen=.95, hp=10, turn=0, clear=.06, legs="prop", sway=1.0, jaw=0, bp=8),
    strike=dict(rise=-.5, nlen=1.35, hp=-42, turn=0, clear=.1, legs="prop", sway=1.0, jaw=.12, bp=-6),
    chin_tuck=dict(rise=.62, nlen=.95, hp=26, turn=0, clear=.06, legs="prop", sway=1.0, jaw=0, bp=10),
    lens_turn=dict(rise=.5, nlen=.95, hp=12, turn=0, clear=.06, legs="prop", sway=1.0, jaw=0, bp=8),
    loom=dict(rise=.78, nlen=1.15, hp=-30, turn=0, clear=.1, legs="prop", sway=1.0, jaw=.85, bp=12),
    climb=dict(rise=.5, nlen=1.0, hp=8, turn=0, clear=.2, legs="climb", sway=.7, jaw=0, bp=18),
    swim=dict(rise=.35, nlen=1.05, hp=18, turn=0, clear=.0, legs="tuck", sway=.6, jaw=.10, bp=20),
)
LIZ_POSES = tuple(LIZ_POSES) + tuple(k for k in LIZ_POSE_DEF if k not in LIZ_POSES)
LIZ_FACE_DEF = dict(
    public=dict(lid=.42, low=.06, catch=True, smile=1.0, brow=-.2, look=(.0, .0)),
    private=dict(lid=.62, low=.22, catch=False, smile=-.6, brow=.6, look=(.0, .0)),
    scan=dict(lid=.3, low=.08, catch=True, smile=.35, brow=.25, look=(-.55, 0)),
    lens=dict(lid=.26, low=.05, catch=True, smile=.45, brow=0, look=(0, 0)),
    shut=dict(lid=1.0, low=0, catch=False, smile=.6, brow=-.1, look=(0, 0)),
)

def _legs(kind, y_g, raise_k=1.0, stride=1.0):
    """(shoulder, elbow, foot) per leg in the body frame: fl, fr, hl, hr (l = the lizard's left = -x)"""
    L = {}
    for side, sx in (("l", -1), ("r", 1)):
        if kind in ("walk", "raise"):
            step = .18 if side == "l" else -.12
            L["f" + side] = ((sx * .28, -.12, -.05), (sx * .78, -.1, .02 + step * .3), (sx * .86, y_g, .38 + step))
            L["h" + side] = ((sx * .28, -.1, -1.9), (sx * .82, -.02, -2.05 - step * .3), (sx * .92, y_g, -1.95 - step))
        elif kind == "splay":
            L["f" + side] = ((sx * .28, -.12, -.05), (sx * .9, .05, .1), (sx * 1.25, .1, .35))
            L["h" + side] = ((sx * .28, -.1, -1.9), (sx * .95, .08, -2.0), (sx * 1.3, .12, -2.3))
        elif kind in ("prop",):
            L["f" + side] = ((sx * .3, -.12, -.05), (sx * .78, -.05, .0), (sx * .82, y_g, .4))
            L["h" + side] = ((sx * .3, -.1, -1.9), (sx * .85, -.02, -2.0), (sx * .95, y_g, -1.75))
        elif kind == "flat":
            L["f" + side] = ((sx * .3, -.15, -.05), (sx * .75, y_g + .12, .05), (sx * .85, y_g, .5))
            L["h" + side] = ((sx * .3, -.12, -1.9), (sx * .8, y_g + .12, -2.0), (sx * .9, y_g, -1.7))
        elif kind == "crawl":
            step = (.35 if side == "l" else -.35) * stride
            L["f" + side] = ((sx * .3, -.15, -.05), (sx * .9, -.05, .1 + step * .4), (sx * .95, y_g, .5 + step))
            L["h" + side] = ((sx * .3, -.12, -1.9), (sx * .95, -.02, -2.0 - step * .4), (sx * 1.0, y_g, -1.9 - step))
        elif kind == "climb":
            L["f" + side] = ((sx * .3, -.12, -.05), (sx * .75, -.05, .25), (sx * .8, y_g + .35, .55))
            L["h" + side] = ((sx * .3, -.1, -1.9), (sx * .85, -.02, -2.0), (sx * .95, y_g - .1, -1.85))
        else:   # tuck (swimming): legs folded back along the body
            L["f" + side] = ((sx * .28, -.12, -.05), (sx * .55, -.2, -.3), (sx * .6, -.3, -.6))
            L["h" + side] = ((sx * .28, -.1, -1.9), (sx * .55, -.2, -2.2), (sx * .5, -.25, -2.6))
    if kind == "raise":     # THE RESCUE POSE: the near (screen-left) front foot lifted mid-stride, claws curled toward the lens
        s0, e0, f0 = L["fl"]
        L["fl"] = (s0, (e0[0] - .05, e0[1] + .25 * raise_k, e0[2] + .25), (f0[0] + .02, y_g + .5 * raise_k, f0[2] + .38))
    return L

def _foot(pr, P, fwd_xz, side, s_col, L, rd, ink, R, raised=False):
    """a clawed foot: a flat palm and five long curved pale claws (the rescue pose reads from them)"""
    fx, fz = fwd_xz; n = math.hypot(fx, fz) or 1; fx, fz = fx / n, fz / n
    palm = _ell_pts(P, (.13, .05, .13), 10)
    path = hull(pr.pt(palm))
    claws = []
    for j, a in enumerate((-50, -25, 0, 22, 44)):
        ang = math.radians(a * (1 if side > 0 else -1))
        dx, dz = fx * math.cos(ang) - fz * math.sin(ang), fx * math.sin(ang) + fz * math.cos(ang)
        ln = (.16, .22, .26, .23, .15)[j]
        base = np.array(P) + np.array([dx * .1, 0, dz * .1])
        tip = base + np.array([dx * ln, -.06 if not raised else -.12, dz * ln])
        mid = (base + tip) / 2 + np.array([0, .05, 0])
        claws.append((base, mid, tip))
    return path, claws

def lizard(p, x, y, s, yaw=-35.0, pitch=8.0, L=(-.4, -.5, .75), rd=(1, -.3), pose="rock_sit", face="public", belly=0, tongue=0,
           garland="none", wet=0.0, jaw=None, holds=None, persp=9.0, head_yaw=0.0, head_pitch=0.0, rim=RIM, ink=None, lid=None, look=None,
           catch=None, smile=None, raise_k=1.0, draw=("far", "body", "near", "head"), tail_k=1.0, after=None, silhouette=None, **hooks):
    """THE LIZARD (an Asian water monitor) on four sprawled legs. (x, y) = the centre of his HEAD on screen, s = his head length in px.
    yaw: 0 = facing the lens, -90 = profile facing screen left, +90 = profile facing right, 180 = walking away; pitch + = seen from
    above. pose in LIZ_POSES (LIZ_POSE_DEF); face in LIZ_FACES ('shut' adds closed eyes). head_yaw / head_pitch turn the head on the
    neck (R_CAM: the body three-quarter back, the head in profile). belly 0-2, tongue 0-3 (latched flick lengths), garland in
    GARLAND_STATES, wet 0..1, jaw 0..1 (None: the pose's), holds: fn(p, anchors) drawn just before the jaws (a hen held by her back
    feathers: put her back at anchors['jaw_hold']). lid / look / catch / smile override the face. silhouette=(col, alpha): one flat
    dark shape (the moon-behind silhouette and lizard_shadow). Returns anchors: head, eye (near eye), eyes, snout, hinge, jaw_hold,
    chest, feet {fl, fr, hl, hr}, tail, box, neck_ring."""
    P_ = dict(LIZ_POSE_DEF[pose]); F = dict(LIZ_FACE_DEF.get(face, LIZ_FACE_DEF["public"]))
    for k_, v_ in (("lid", lid), ("look", look), ("catch", catch), ("smile", smile)):
        if v_ is not None: F[k_] = v_
    jaw = P_["jaw"] if jaw is None else jaw
    ink = ink if ink is not None else max(2.5, s * .022)
    body_c, body_sh = PAL["liz_body"], PAL["liz_body_sh"]
    if wet: body_c, body_sh = mix(body_c, "#202428", .35 * wet), mix(body_sh, "#0c0e12", .3 * wet)
    sil = silhouette is not None
    clear = P_["clear"]; rt = .36; y_g = -(rt + clear)
    bp = P_["bp"]
    # ---- the skeleton in the body frame (shoulders at the origin)
    Hc = np.array([0.0, P_["rise"], P_["nlen"]])
    def headT(Q):        # head-local -> body frame
        Q = _rx3(np.asarray(Q, float), P_["hp"] + head_pitch)
        Q = _ry3(Q, P_["turn"] + head_yaw)
        return Q + Hc
    def bodyT(Q): return _rx3(np.asarray(Q, float), bp)
    Hc_b = headT(np.zeros(3))
    pr = _Proj(x, y, s, yaw, pitch, persp, Hc_b)
    # torso + tail chain
    sway = P_["sway"] * tail_k
    bl = .18 * belly
    tz = np.linspace(0, -1.95, 6)
    torso = [bodyT((0, -.02 - (.06 if 0 < i < 5 else 0) * belly, z)) for i, z in enumerate(tz)]
    trad = [.3, .37 + bl * .5, .4 + bl, .4 + bl, .36 + bl * .5, .3]
    tail_pts, tail_r = [], []
    for i in range(1, 13):
        t = i / 12.0
        tail_pts.append(bodyT((sway * .9 * math.sin(t * 2.2) * t, -.04 - (rt * .6) * t + (y_g + .05 + rt * .6 - (-.04)) * 0 * t, -1.95 - 4.0 * t)))
        tail_r.append(.3 * (1 - t) ** 1.15 + .035)
    # keep the tail on the ground: drop it toward the ground line as it goes back
    for i, Q in enumerate(tail_pts):
        t = (i + 1) / 12.0
        gy = y_g + tail_r[i]
        Q[1] = Q[1] * (1 - min(1, t * 2.5)) + gy * min(1, t * 2.5) if clear < .3 else Q[1] * (1 - t * .6) + gy * t * .6
    body_pts = torso + tail_pts; body_r = trad + tail_r
    neck_pts = [bodyT((0, .02, .1)), (bodyT((0, .02, .1)) + headT((0, -.04, -.42))) / 2 + np.array([0, .06, 0]), headT((0, -.02, -.3))]
    neck_r = [.31, .25, .19]
    legs = {k_: tuple(bodyT(v) for v in v3s) for k_, v3s in _legs(P_["legs"], y_g, raise_k, hooks.get("stride", 1.0)).items()}
    # ---- head geometry (head-local: +z toward the snout tip)
    cran = _ell_pts((0, .03, -.16), (.23, .17, .27), 14)
    snout = _ell_pts((0, .0, .24), (.135, .095, .34), 14)
    hinge = np.array([0, -.05, -.22])
    seam = lambda z: -.055 + .02 * np.clip(z, -.3, .6)
    up_pts = np.concatenate([cran, snout]); up_pts = up_pts[up_pts[:, 1] >= seam(up_pts[:, 2]) - .02]
    up_pts = np.concatenate([up_pts, np.array([[sx_ * .2, -.06, -.3] for sx_ in (-1, 1)] + [[0, -.05, .56]])])
    lj = np.concatenate([_ell_pts((0, -.07, .12), (.15, .075, .42), 12), _ell_pts((0, -.1, -.14), (.2, .1, .18), 10)])
    lj = lj[lj[:, 1] <= seam(lj[:, 2]) + .01]
    ja = -28 * jaw
    lj_b = headT(_rx3(lj - hinge, ja) + hinge)
    up_b = headT(up_pts)
    # throat (pale yellow under the jaw and neck)
    anch = {}
    snout_tip = headT((0, -.02, .58)); anch["snout"] = tuple(pr.pt(snout_tip))
    anch["hinge"] = tuple(pr.pt(headT(hinge)))
    jh = headT(_rx3(np.array([.0, -.13, .12]) - hinge, ja * .5) + hinge)
    anch["jaw_hold"] = tuple(pr.pt(jh)); anch["head"] = (x, y, s * .5)
    anch["chest"] = tuple(pr.pt(bodyT((0, -.1, 0)))); anch["tail"] = tuple(pr.pt(tail_pts[-1]))
    anch["feet"] = {k_: tuple(pr.pt(v[2])) for k_, v in legs.items()}
    # ---- paint helpers
    Lf = L
    def paint(shape, col, sh, R, ink_k=1.0, rim_k=1.0, spec=None):
        if sil:
            p.flat(shape, silhouette[0], alpha=silhouette[1]); return rast(shape).full()
        return form(p, shape, col, light=Lf, shade=sh, core=.12, core_soft=1.4, grad=.62, bounce="#6a7a72", bounce_k=.25, rim=rim,
                    rim_dir=rd, rim_px=max(2, s * .03 * rim_k), ink=ink * ink_k, ink_col=_LIZ_INK, R=R, spec=spec).full()
    def rings(path_m, pts, rads, every=1, rows=(-.5, 0, .5), szk=1.0, start=0):
        """the pale yellow ring spots across the back: drawn on the surface, foreshortened, clipped to the part"""
        if sil: return
        for i in range(start, len(pts) - 1, every):
            A, B = np.asarray(pts[i]), np.asarray(pts[i + 1]); C = (A + B) / 2; T = unit(B - A)
            side = unit(np.cross(np.array([0, 1.0, 0]), T)) if abs(T[1]) < .95 else np.array([1.0, 0, 0])
            upv = unit(np.cross(T, side)); r_ = (rads[i] + rads[i + 1]) / 2
            for j, th in enumerate(rows):
                th2 = th + (.18 if i % 2 else 0)
                n = upv * math.cos(th2 * 1.6) + side * math.sin(th2 * 1.6)
                Q = C + n * r_
                nv = pr.view(n[None])[0] - pr.view(np.zeros((1, 3)))[0]
                if nv[2] < .2: continue
                cx_, cy_ = pr.pt(Q)
                rr = pr.r(Q, r_ * .26 * szk)
                ang = math.degrees(math.atan2(-nv[1], nv[0])) if abs(nv[0]) + abs(nv[1]) > 1e-3 else 0
                e = ellipse(cx_, cy_, rr * max(.3, nv[2]), rr, rot=ang)
                p.ink(e, max(1.5, rr * .42), PAL["liz_ring"], alpha=.92, clip=path_m)
                p.flat(ellipse(cx_, cy_, rr * max(.3, nv[2]) * .32, rr * .32, rot=ang), mix(PAL["liz_ring"], body_c, .35), alpha=.75, clip=path_m)
    # ---- depth-sorted parts
    def zmean(Ps): return float(np.mean(pr.z(np.asarray(Ps))))
    parts = []
    body_path = _chain_path(pr, body_pts, body_r)
    parts.append((zmean(torso), "body"))
    parts.append((zmean(neck_pts) + .05, "neck"))
    head_z = float(pr.z(Hc_b))
    parts.append((head_z + .2, "head"))
    for k_, (S0, E0, F0) in legs.items():
        parts.append((zmean([S0, E0, F0]) + (.0 if pr.z(F0) < pr.z(torso[2]) else .12), "leg_" + k_))
    if garland != "none": parts.append((zmean(neck_pts) + .06, "garland"))
    parts.sort(key=lambda t: t[0])
    torso_m = None
    for zz, nm in parts:
        if nm == "body":
            torso_m = paint(body_path, body_c, body_sh, s * .5)
            if not sil:
                # belly / throat underside in pale olive-yellow, tail-bands and the dorsal rings
                rings(torso_m, body_pts, body_r, rows=(-.9, -.45, 0, .45, .9), start=0, szk=.62)
                if wet: p.add(body_path, "#ffffff", alpha=.0)
        elif nm == "neck":
            npth = _chain_path(pr, neck_pts, neck_r)
            nm_ = paint(npth, body_c, body_sh, s * .3)
            rings(nm_, neck_pts, neck_r, rows=(-.7, 0, .7), szk=.6)
            gN = neck_pts
        elif nm.startswith("leg_"):
            k_ = nm[4:]; S0, E0, F0 = legs[k_]; side = -1 if k_[1] == "l" else 1
            fwd = (0.25 * side, 1.0) if k_[0] == "f" else (.4 * side, .6)
            fw = _ry3(np.array([fwd[0], 0, fwd[1]]), bp * 0)
            lp = D.path_union(_chain_path(pr, [S0, E0], [.17, .12]), _chain_path(pr, [E0, F0 + np.array([0, .05, 0])], [.12, .085]))
            fpath, claws = _foot(pr, F0, (fw[0], fw[2]), side, body_c, L, rd, ink, s * .1, raised=(P_["legs"] == "raise" and k_ == "fl"))
            lm = paint(D.path_union(lp, fpath), body_c, body_sh, s * .14)
            if not sil:
                rings(lm, [S0, E0], [.17, .12], rows=(0,), szk=.9)
                for (b0, m0, t0) in claws:
                    pts2 = [tuple(v) for v in pr.pt(np.array([b0, m0, t0]))]
                    w0 = pr.r(b0, .045)
                    p.stroke(pts2, w0 * 1.5, w0 * .3, _LIZ_INK, taper=(0, .9))
                    p.stroke(pts2, w0, w0 * .15, "#e2d6b8", taper=(0, .9))
            else:
                for (b0, m0, t0) in claws:
                    pts2 = [tuple(v) for v in pr.pt(np.array([b0, m0, t0]))]
                    p.stroke(pts2, pr.r(b0, .05), pr.r(b0, .01), silhouette[0], alpha=silhouette[1], taper=(0, .9))
        elif nm == "garland":
            pass   # drawn after the head (see below) so the near daisies sit over the throat
        elif nm == "head":
            if holds is not None: holds(p, anch)
            _liz_head(p, pr, headT, up_b, lj_b, hinge, ja, jaw, F, s, ink, body_c, body_sh, paint, L, rd, rim, tongue, wet, sil, anch, silhouette)
    if garland != "none":
        _garland(p, pr, neck_pts, neck_r, garland, s, ink, L, rd, sil, silhouette, anch)
    if wet and not sil:
        # drips off the chin and the jaw line (fat teardrops, bright)
        hx_, hy_ = anch["jaw_hold"]
        for j in range(4):
            dx_ = (j - 1.5) * s * .09; dy_ = s * (.12 + .07 * (j % 2)) * wet
            tear = spline([(hx_ + dx_, hy_ + dy_ - s * .05), (hx_ + dx_ + s * .022, hy_ + dy_ + s * .01), (hx_ + dx_, hy_ + dy_ + s * .035),
                           (hx_ + dx_ - s * .022, hy_ + dy_ + s * .01)], t=.8)
            p.flat(tear, "#cfe6ee", alpha=.9 * wet); p.ink(tear, max(1.5, s * .006), "#3a5a6a", alpha=.6 * wet)
    xs = np.concatenate([pr.pt(np.asarray(body_pts))[:, 0], pr.pt(np.asarray(up_b))[:, 0]]); ys = np.concatenate([pr.pt(np.asarray(body_pts))[:, 1], pr.pt(np.asarray(up_b))[:, 1]])
    anch["box"] = (float(xs.min()), float(ys.min()), float(xs.max()), float(ys.max()))
    if after is not None: after(p, anch)
    return anch

def _liz_head(p, pr, headT, up_b, lj_b, hinge, ja, jaw, F, s, ink, body_c, body_sh, paint, L, rd, rim, tongue, wet, sil, anch, silhouette):
    up_path = hull(pr.pt(up_b)); lj_path = hull(pr.pt(lj_b))
    # mouth interior when open (behind both jaws)
    if jaw > .15 and not sil:
        inner = hull(np.concatenate([pr.pt(headT(np.array([[sx, -.05, z] for sx in (-.1, .1) for z in (-.2, .1, .45)]))),
                                     pr.pt(lj_b[lj_b[:, 1] > np.percentile(lj_b[:, 1], 55)])]))
        p.flat(inner, "#7a2a3c"); p.flat(inner, "#c45a72", alpha=.0)
    hz = float(pr.z(headT(np.zeros(3))))
    lj_z = float(np.mean(pr.z(lj_b)))
    # lower jaw first (it is under the head), pale throat
    ljm = paint(lj_path, body_c, body_sh, s * .2, ink_k=.9)
    if not sil:
        p.flat(lj_path, PAL["liz_throat"], alpha=.0)
        # the pale yellow throat on the underside of the lower jaw
        lo = lj_b[lj_b[:, 1] < np.percentile(lj_b[:, 1], 45)]
        if len(lo) > 4: p.flat(hull(pr.pt(lo)), PAL["liz_throat"], alpha=.55, clip=ljm, blur=s * .01)
        if jaw > .15:   # the pink tongue bed inside the lower jaw
            inn = lj_b[lj_b[:, 1] > np.percentile(lj_b[:, 1], 70)]
            p.flat(hull(pr.pt(inn)), "#c25a70", alpha=.9, clip=ljm)
    hm = paint(up_path, body_c, body_sh, s * .26, spec=(.25, 14) if wet else None)
    if sil:
        return
    # head scales: a few drawn ring spots on the crown and pale freckles along the snout
    for (hxl, hyl, hzl, rr) in ((-.1, .17, -.2, .045), (.1, .17, -.2, .045), (0, .19, -.05, .04), (-.07, .12, .12, .03), (.07, .12, .12, .03)):
        Q = headT((hxl, hyl, hzl))
        nv = pr.view(headT((hxl * 3, .6, hzl))[None])[0] - pr.view(headT((0, 0, hzl))[None])[0]
        if nv[2] > -.2:
            cx_, cy_ = pr.pt(Q); r_ = pr.r(Q, rr)
            p.ink(ellipse(cx_, cy_, r_, r_ * .75), max(1.2, r_ * .4), PAL["liz_ring"], alpha=.8, clip=hm)
    # the mouth line (seam) on each visible side, with the face's curl at the corner
    for sx in (-1, 1):
        nrm = pr.view(headT(np.array([[sx * 1.0, .1, .1]]))) - pr.view(headT(np.zeros((1, 3))))
        vis = float(nrm[0][2])
        if vis < -.05: continue
        zs = np.linspace(.53, -.2, 9)
        line = np.array([[sx * (.105 + .09 * (.53 - z) / .73), -.055 + .02 * z, z] for z in zs])
        sm = F["smile"]
        corner = np.array([[sx * .205, -.05 + .07 * sm, -.27], [sx * .2, -.03 + .11 * sm, -.31 - .02 * abs(sm)]])
        pts = pr.pt(headT(np.concatenate([line, corner])))
        w_ = max(2.5, s * .018)
        p.stroke([tuple(v) for v in pts], w_, w_ * .8, _LIZ_INK, taper=(.15, .3), alpha=.95)
        if sm > .3 and vis > .2:     # a cheek crease that lifts with the kind smile
            ck = pr.pt(headT(np.array([[sx * .205, .0 + .05 * sm, -.24], [sx * .2, .05 + .06 * sm, -.2]])))
            p.stroke([tuple(v) for v in ck], w_ * .7, w_ * .3, _LIZ_INK, alpha=.7)
    # nostrils near the snout tip
    for sx in (-1, 1):
        Q = headT((sx * .07, .045, .47)); nv = pr.view(headT(np.array([[sx * .6, .8, .4]])))[0] - pr.view(headT(np.zeros((1, 3))))[0]
        if nv[2] > -.1:
            cx_, cy_ = pr.pt(Q); r_ = pr.r(Q, .022)
            p.flat(ellipse(cx_, cy_, r_ * 1.2, r_ * .8), "#141010")
    # eyes (amber, round black pupil, heavy brow; lids carry the face)
    eyes = []
    for sx in (-1, 1):
        nrm = pr.view(headT(np.array([[sx * 1.0, .35, .15]]))) - pr.view(headT(np.zeros((1, 3))))
        nz = float(unit(nrm[0])[2])
        if nz < .05: continue
        Q = headT((sx * .185, .075, -.1)); cx_, cy_ = pr.pt(Q); re = pr.r(Q, .088)
        fz = max(.42, min(1.0, nz * 1.15))
        eyes.append((nz, cx_, cy_, re, fz, sx))
    eyes.sort()
    for (nz, cx_, cy_, re, fz, sx) in eyes:
        rx_, ry_ = re * fz, re
        sock = ellipse(cx_, cy_, rx_ * 1.28, ry_ * 1.22)
        p.flat(sock, mix(body_sh, "#000000", .3), alpha=.85)
        ball_ = ellipse(cx_, cy_, rx_, ry_)
        p.flat(ball_, PAL["liz_eye"])
        p.grad(ball_, [(0, "#f2c860"), (1, "#8a5a1a")], (cx_, cy_ - ry_), (cx_, cy_ + ry_), alpha=.8)
        lx, ly = F["look"]
        px_, py_ = cx_ + lx * rx_ * .55, cy_ + ly * ry_ * .5
        p.flat(ellipse(px_, py_, rx_ * .5, ry_ * .5), "#120c0c")
        if F["catch"]: p.flat(ellipse(px_ - rx_ * .28, py_ - ry_ * .3, rx_ * .22, ry_ * .2), "#ffffff")
        # lids: the upper lid comes down over the eye, the lower lid up (body colour, inked edge)
        lid, low = F["lid"], F["low"]
        if lid > .01:
            ytop = cy_ - ry_ * 1.25; ycut = cy_ - ry_ + 2 * ry_ * lid
            tilt = F["brow"] * ry_ * .35 * (-sx if pr.yaw < 0 else sx)
            lidp = poly([(cx_ - rx_ * 1.35, ytop), (cx_ + rx_ * 1.35, ytop), (cx_ + rx_ * 1.35, ycut - tilt), (cx_ - rx_ * 1.35, ycut + tilt)])
            lm = D.path_and(lidp, ellipse(cx_, cy_, rx_ * 1.08, ry_ * 1.08))
            p.flat(lm, mix(body_c, "#5a5a48", .25))
            if lid < .99: p.stroke([(cx_ - rx_ * 1.0, ycut + tilt * .9), (cx_, ycut + ry_ * .06), (cx_ + rx_ * 1.0, ycut - tilt * .9)], re * .2, re * .16, _LIZ_INK)
            else: p.stroke([(cx_ - rx_ * 1.0, cy_), (cx_, cy_ + ry_ * .25), (cx_ + rx_ * 1.0, cy_)], re * .2, re * .16, _LIZ_INK)
        if low > .01:
            ylo = cy_ + ry_ - 2 * ry_ * low
            lowp = poly([(cx_ - rx_ * 1.3, cy_ + ry_ * 1.3), (cx_ + rx_ * 1.3, cy_ + ry_ * 1.3), (cx_ + rx_ * 1.3, ylo), (cx_ - rx_ * 1.3, ylo)])
            p.flat(D.path_and(lowp, ellipse(cx_, cy_, rx_ * 1.08, ry_ * 1.08)), mix(body_c, "#5a5a48", .25))
        p.ink(ball_, max(2, re * .14), _LIZ_INK)
        # the heavy brow ridge over the eye
        b = F["brow"]
        p.stroke([(cx_ - rx_ * 1.25, cy_ - ry_ * (1.05 - .25 * b * (sx if pr.yaw < 0 else -sx))), (cx_, cy_ - ry_ * (1.35 - .1 * b)),
                  (cx_ + rx_ * 1.25, cy_ - ry_ * (1.05 + .25 * b * (sx if pr.yaw < 0 else -sx)))], re * .32, re * .2, _LIZ_INK)
        anch.setdefault("eyes", []).append((cx_, cy_, re))
        anch["eye"] = (cx_, cy_, re)
    # the forked tongue (latched flick lengths 1..3): long, thick, pink-violet, rim lit
    if tongue:
        ln = (0, .45, .9, 1.35)[int(tongue)]
        base = headT((0, -.06, .5)); d = unit(headT((0, -.12, 1.5)) - base)
        tip = base + d * ln
        mid = (base + tip) / 2 + np.array([0, -.05, 0])
        fl, fr_ = tip + d * .2 + headT((.12, 0, 0)) - headT((0, 0, 0)), tip + d * .2 - headT((.12, 0, 0)) + headT((0, 0, 0))
        pts = [tuple(v) for v in pr.pt(np.array([base, mid, tip]))]
        w_ = max(6, s * .05)
        for path_ in (pts, [pts[-1], tuple(pr.pt(fl))], [pts[-1], tuple(pr.pt(fr_))]):
            p.stroke(path_, w_ * 1.6, w_ * .9, _LIZ_INK, taper=(0, .6))
        for path_ in (pts, [pts[-1], tuple(pr.pt(fl))], [pts[-1], tuple(pr.pt(fr_))]):
            p.stroke(path_, w_, w_ * .45, PAL["liz_tongue"], taper=(0, .6))
        p.stroke(pts, w_ * .35, w_ * .15, "#f2b8e2", taper=(0, .6), alpha=.8)
        anch["tongue_tip"] = pts[-1]
    if wet:   # wet sheen streaks along the crown and the snout
        a_ = pr.pt(headT(np.array([[0, .16, -.25], [0, .14, .05], [0, .09, .35]])))
        p.stroke([tuple(v) for v in a_], s * .025, s * .01, "#eef6ff", alpha=.55 * wet, clip=hm)

GARLAND_COL = dict(fresh=("#fbf8ee", "#f6c42a", "#5aa040", 1.0), wilting=("#e8dca0", "#c8a038", "#7a9040", .9),
                   brown=("#b08a50", "#8a6a2a", "#6a6a3a", .8), dead=("#6e5a40", "#4a3a26", "#4a4a30", .62),
                   fresh2=("#ffffff", "#ffd040", "#4aa848", 1.0))

def _daisy(p, x, y, r, state, ang=0.0, ink=3.0, seed=0, silhouette=None):
    pc, ec, gc, sz = GARLAND_COL[state]; r *= sz
    if silhouette is not None:
        p.flat(ellipse(x, y, r, r), silhouette[0], alpha=silhouette[1]); return
    n = 9 if state in ("fresh", "fresh2") else 7
    droop = dict(fresh=0, fresh2=0, wilting=.35, brown=.6, dead=.9)[state]
    pet = []
    for i in range(n):
        a = ang + i * 2 * math.pi / n
        dx, dy = math.cos(a), math.sin(a)
        dy2 = dy + droop * .8
        L_ = r * (1.0 - .25 * droop * (1 if (i + seed) % 2 else .3))
        pet.append(ellipse(x + dx * L_ * .55, y + dy2 * L_ * .55, L_ * .5, r * .2 * (1 - .4 * droop), rot=math.degrees(math.atan2(dy2, dx))))
    pp = D.path_union(*pet)
    p.flat(pp, pc); p.ink(pp, ink, _LIZ_INK)
    p.flat(ellipse(x, y + r * .1 * droop, r * .3, r * .3), ec); p.ink(ellipse(x, y + r * .1 * droop, r * .3, r * .3), ink * .8, _LIZ_INK)
    if state == "fresh2" and seed % 3 == 0:
        p.flat(ellipse(x, y, r * .3, r * .3), "#e8682a")

def _garland(p, pr, neck_pts, neck_r, state, s, ink, L, rd, sil, silhouette, anch):
    """the daisy chain round his neck: a green stem cord and big bright daisies; the far half hidden behind the neck"""
    A, B = np.asarray(neck_pts[0]), np.asarray(neck_pts[1]); C = A * .55 + B * .45; T = unit(B - A)
    side = unit(np.cross(np.array([0, 1.0, 0]), T)); upv = unit(np.cross(T, side)); R = (neck_r[0] * .55 + neck_r[1] * .45) * 1.12
    n = 11; pts = []
    for i in range(n + 1):
        th = i / n * 2 * math.pi
        Q = C + R * (math.cos(th) * side + math.sin(th) * upv) - upv * R * .25 * (1 + math.sin(th)) * .5
        pts.append(Q)
    zc = float(pr.z(C))
    xy = pr.pt(np.array(pts)); zz = pr.z(np.array(pts))
    gc = GARLAND_COL[state][2]
    cord_w = max(3, s * .018)
    # cord: only the front arc
    front = [i for i in range(n + 1) if zz[i] > zc - .02]
    for i in range(n):
        if zz[i] > zc - .05 and zz[i + 1] > zc - .05:
            seg = [tuple(xy[i]), tuple(xy[i + 1])]
            if sil: p.stroke(seg, cord_w, cord_w, silhouette[0], alpha=silhouette[1], taper=(0, 0))
            else:
                p.stroke(seg, cord_w * 1.8, cord_w * 1.8, _LIZ_INK, taper=(0, 0)); p.stroke(seg, cord_w, cord_w, gc, taper=(0, 0))
    order = sorted(range(n), key=lambda i: zz[i])
    for i in order:
        if zz[i] < zc - .03: continue
        r_ = pr.r(pts[i], .11)
        _daisy(p, xy[i][0], xy[i][1], r_, state, ang=i * .7, ink=max(2, r_ * .12), seed=i, silhouette=silhouette if sil else None)
    anch["neck_ring"] = [tuple(v) for v in xy]

# ====================================================================== THE HENS (Artist A, 2026-12-13)
# A hen is drawn as an animal: an egg body, a tail fan, a small round head with a red comb and wattles, a yellow beak, a BIG readable
# eye (white, dark pupil, catchlight), one folded wing (or two flapping), two yellow legs with three toes forward. Profile and front
# shapes are blended by the yaw, so one drawing turns. Every kind has ONE mark (HEN_MARKS), the same in every shot.
HEN_KINDS = dict(   # body, shade, wing, tail, extra
    goldie=("#d8a24a", "#8a5a24", "#b8803a", "#3a2a1e"), pearl=("#f2efe6", "#a8a4b0", "#e0dcd2", "#dcd8cc"),
    dot=("#2e2c30", "#121014", "#3a383e", "#1a181c"), rusty=("#a24a2a", "#5a2414", "#7e3418", "#241818"),
    blackhen=("#2a2830", "#0e0c12", "#34323e", "#141a1c"), speckled=("#9aa0a4", "#565c66", "#7e848c", "#4a5058"),
    brown=("#8a5a34", "#4a2e1a", "#6e4426", "#2a1c14"), gold=("#c89a52", "#7a5426", "#a87a3a", "#3a2a1a"),
    black=("#34303a", "#141218", "#3e3a46", "#18201e"), red=("#a85a34", "#5a2a16", "#8a4222", "#2a1a16"),
    white=("#eeeae0", "#a09ca8", "#dcd6ca", "#d8d2c6"), speckle=("#8a8a86", "#4a4c52", "#70706c", "#3a3c40"),
    rooster=("#b8642a", "#5a2a14", "#1e4a3a", "#1e4a3a"),
)
FLOCK_KINDS = ("brown", "gold", "black", "red", "white", "speckle", "brown", "gold", "red", "rooster")
HEN_POSES = ("stand", "peck", "hang", "flap_up", "flap_down", "roost", "run", "cheer", "sit")
HEN_FACES = ("calm", "panic", "relief", "awed", "cheer", "sleep", "one_eye", "furious", "dazed", "look_up", "glare", "trust", "happy", "side")
_HEN_INK = (0.18, 0.12, 0.11)

def _blend_shape(prof, front, k):
    """blend two closed point lists sampled the same way (k = 1 profile, 0 front)"""
    return [(a[0] * k + b[0] * (1 - k), a[1] * k + b[1] * (1 - k)) for a, b in zip(prof, front)]

def _by_angle(pts, cx, cy, n=36):
    """resample a closed spline outline by angle about (cx, cy)"""
    P = np.asarray(D.sample_spline(pts, 240, closed=True), float)
    ang = np.arctan2(P[:, 1] - cy, P[:, 0] - cx)
    out = []
    for a in np.linspace(-math.pi, math.pi, n, endpoint=False):
        i = int(np.argmin(np.abs(np.angle(np.exp(1j * (ang - a))))))
        out.append(tuple(P[i]))
    return out

def hen(kind, p, x, y, s, yaw=-60.0, pitch=0.0, L=(-.4, -.5, .75), rd=(1, -.3), pose="stand", face="calm", wet=0.0, ink=None,
        rim=RIM, look=None, beak=None, head_dy=0.0, head_dx=0.0, ruff=None, simple=None, silhouette=None, comb_k=1.0, **hooks):
    """A HEN. kind in HENS or HEN_KINDS (flock colours); (x, y) = her body centre, s = her body length in px (the body at least 120 px
    wherever she must read); yaw -90 = profile facing screen left, +90 right, 0 = facing the lens. pose in HEN_POSES, face in
    HEN_FACES; wet 0..1 (flat dark feathers, drooping comb, drips; a wet hen draws at about .7 of her size: pass the smaller s).
    look=(dx, dy) moves the pupils; head_dx / head_dy move the head (px / s). simple=True: the crowd drawing (no wing detail).
    Returns anchors: head (x, y, r), eye, beak, back (the top of her back: the pinch point when hanging from his jaws), feet, box."""
    body, shade, wingc, tailc = HEN_KINDS[kind]
    if wet: body, shade, wingc = mix(body, "#2a2a30", .3 * wet), mix(shade, "#101014", .3 * wet), mix(wingc, "#2a2a30", .3 * wet)
    ink = ink if ink is not None else max(1.6, s * .03)
    simple = (s < 70) if simple is None else simple
    f = 1 if yaw >= 0 else -1
    k = min(1.0, abs(math.sin(math.radians(yaw))))            # 1 profile, 0 front
    sil = silhouette is not None
    def paint(shape, col, sh, R, ink_k=1.0, spec=None):
        if sil:
            p.flat(shape, silhouette[0], alpha=silhouette[1]); return rast(shape).full()
        return form(p, shape, col, light=L, shade=sh, core=.1, core_soft=1.3, grad=.7, bounce="#8a8a9a", bounce_k=.22, rim=rim, rim_dir=rd,
                    rim_px=max(1.5, s * .03), ink=ink, ink_col=_HEN_INK, R=R, spec=spec).full()
    u = s
    hang = pose == "hang"; roost = pose in ("roost", "sit"); peck = pose == "peck"
    flat_wet = .12 * wet
    # ---- body outline (profile, facing +x) and front; then blend
    prof = [(.46, -.02), (.4, -.22), (.22, -.32), (0, -.3 + flat_wet), (-.28, -.26 + flat_wet), (-.46, -.22), (-.52, .0), (-.36, .24),
            (0, .32 - flat_wet), (.3, .22)]
    if hang: prof = [(px_ * .92, py_ * 1.08 + .02 * px_) for px_, py_ in prof]
    front = [(.0 + .34 * math.cos(a), .02 + .33 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 10, endpoint=False)]
    cx_, cy_ = x, y
    P1 = _by_angle([(cx_ + f * a * u, cy_ + b * u) for a, b in prof], cx_, cy_)
    P0 = _by_angle([(cx_ + a * u, cy_ + b * u) for a, b in front], cx_, cy_)
    bpts = _blend_shape(P1, P0, k)
    if wet:   # flat, clumped, dripping feathers: a jagged hem
        bp2 = []
        for i, (bx, by) in enumerate(bpts):
            if by > cy_ + u * .05 and i % 2 == 0: by += u * .05 * wet
            bp2.append((bx, by))
        bpts = bp2
    body_path = spline(bpts, t=.8 if not wet else .55)
    # ---- head position
    if peck: hx, hy = x + f * u * .5 * k, y + u * .18
    elif roost: hx, hy = x + f * u * .3 * k, y - u * .36
    elif hang: hx, hy = x + f * u * .4 * k, y - u * .12
    else: hx, hy = x + f * u * .36 * k, y - u * .46
    hx += head_dx * u; hy += head_dy * u
    hr = u * .17
    anch = dict(head=(hx, hy, hr), back=(x - f * u * .05 * k, y - u * .3), body=(x, y, u))
    # ---- legs (behind the body)
    feet = []
    if not roost:
        for j, dxl in enumerate((-.1, .12)):
            lx = x + (dxl * u * (k * .8 + .7 * (1 - k)) * (1 if k > .3 else (1 if j else -1)) * (f if k > .3 else 1))
            if k <= .3: lx = x + (-.12 if j == 0 else .12) * u
            top = y + u * .22
            if hang: ft = (lx + f * u * (.02 + .06 * j), y + u * (.58 + .05 * j))
            elif pose == "run": ft = (lx + f * u * (.22 if j else -.18), y + u * (.52 if j else .46))
            else: ft = (lx + f * u * .03, y + u * .56)
            if not sil:
                p.stroke([(lx, top), ((lx + ft[0]) / 2, (top + ft[1]) / 2), ft], u * .06, u * .05, _HEN_INK, taper=(0, 0))
                p.stroke([(lx, top), ((lx + ft[0]) / 2, (top + ft[1]) / 2), ft], u * .035, u * .03, PAL["hen_leg"], taper=(0, 0))
            for t_ in ((-.6, .05), (0, .1), (.6, .05)) if not hang else ((-.3, .09), (.2, .1), (.6, .07)):
                if k > .3:
                    tx = ft[0] + f * u * .14 * (t_[0] + .5); ty = ft[1] + u * (.01 if not hang else .08)
                else:
                    tx = ft[0] + u * .12 * t_[0]; ty = ft[1] + u * t_[1] * .4
                col = silhouette[0] if sil else PAL["hen_leg"]
                if not sil: p.stroke([ft, (tx, ty)], u * .045, u * .025, _HEN_INK, taper=(0, .6))
                p.stroke([ft, (tx, ty)], u * .025, u * .015, col, taper=(0, .6))
            feet.append(ft)
    anch["feet"] = feet
    # ---- tail fan (behind the body), the rooster's sickles
    tb = (x - f * u * .4 * k, y - u * .2)
    nt = 4 if kind != "rooster" else 6
    tails = []
    for j in range(nt):
        a = math.radians(-100 - j * 12 + (0 if k > .3 else 0)) if k > .3 else math.radians(-90 + (j - (nt - 1) / 2) * 22)
        ln = u * (.32 + .05 * j) * (1.6 if kind == "rooster" else 1.0) * (1 - .3 * wet)
        dx_, dy_ = math.cos(a) * (-f if k > .3 else 1), math.sin(a)
        if k > .3: dx_ = -f * abs(math.cos(math.radians(-100 - j * 12 + 90))) - .2 * f
        tip = (tb[0] + dx_ * ln * .6, tb[1] + dy_ * ln * (1 - .4 * wet) + (ln * .5 * wet))
        mid = ((tb[0] + tip[0]) / 2 - (f * u * .05 if kind == "rooster" else 0), (tb[1] + tip[1]) / 2 - u * .05)
        tails.append([tb, mid, tip])
    if not roost or True:
        for tp in tails:
            w0 = u * (.13 if kind != "rooster" else .09)
            path_ = D.taper_poly(tp, w0, w0 * .3, (0, .7))
            if sil: p.flat(path_, silhouette[0], alpha=silhouette[1])
            else: form(p, path_, tailc, light=L, shade=mix(tailc, "#000000", .5), core=.1, rim=rim, rim_dir=rd, rim_px=max(1.5, s * .025),
                       ink=ink * .8, ink_col=_HEN_INK, R=u * .06)
    # far flapping wing (behind)
    if pose in ("flap_up", "flap_down", "cheer"):
        _wing_open(p, x, y, u, f, k, pose, wingc, shade, L, rd, rim, ink, far=True, sil=silhouette, wet=wet)
    bm = paint(body_path, body, shade, u * .3)
    if not sil and not simple:
        _hen_marks_body(p, kind, x, y, u, f, k, bm, wet)
    # ---- folded wing (near side) or flapping near wing
    if pose in ("flap_up", "flap_down", "cheer"):
        _wing_open(p, x, y, u, f, k, pose, wingc, shade, L, rd, rim, ink, far=False, sil=silhouette, wet=wet)
    elif k > .25:
        wpts = [(x + f * u * .22, y - u * .14), (x - f * u * .05, y - u * .2), (x - f * u * .36, y - u * .1), (x - f * u * .42, y + .04 * u),
                (x - f * u * .1, y + u * .12), (x + f * u * .18, y + u * .04)]
        wpth = spline(wpts, t=.8)
        if sil: p.flat(wpth, silhouette[0], alpha=silhouette[1])
        else:
            wm = form(p, wpth, wingc, light=L, shade=shade, core=.1, rim=rim, rim_dir=rd, rim_px=max(1.5, s * .02), ink=ink * .8,
                      ink_col=_HEN_INK, R=u * .12).full()
            if not simple:
                for j in range(3):
                    yy_ = y - u * .02 + j * u * .045
                    p.stroke([(x + f * u * .05, yy_), (x - f * u * .14, yy_ + u * .03), (x - f * u * .33, yy_ + u * .01)], ink * .7, ink * .4,
                             mix(shade, "#000000", .3), alpha=.7, clip=wm)
    # ---- neck + head
    nb = (x + f * u * .22 * k, y - u * .22)
    neck = hull(np.concatenate([_circ(nb[0], nb[1], u * .17), _circ(hx, hy + hr * .2, hr * .85)]))
    if not sil: paint(D.path_union(neck, ellipse(hx, hy, hr, hr * .98)), body, shade, u * .14)
    else: p.flat(D.path_union(neck, ellipse(hx, hy, hr, hr * .98)), silhouette[0], alpha=silhouette[1])
    if (kind == "goldie" or ruff) and not sil:
        _ruff(p, nb, hx, hy, hr, u, f, k, L, rd, rim, ink, wet)
    if kind == "speckled" and not sil:       # the white crest pom
        for j in range(5):
            a = math.radians(-90 + (j - 2) * 28)
            cr = (hx + math.cos(a) * hr * .9 - f * hr * .2 * k, hy + math.sin(a) * hr * .95)
            p.flat(ellipse(cr[0], cr[1], hr * .32, hr * .32), PAL["speckled_crest"]); p.ink(ellipse(cr[0], cr[1], hr * .32, hr * .32), ink * .6, _HEN_INK)
    # comb (red lobes over the crown): pearl's tall flop, dot's crooked one over her eye
    ccol = PAL["comb_red"] if not wet else mix(PAL["comb_red"], "#6a2a2a", .35)
    droop = .5 * wet
    if not sil:
        lobes = 3 if kind not in ("rooster", "pearl") else 5
        big = (1.6 if kind == "pearl" else 1.35 if kind == "rooster" else 1.0) * comb_k
        for j in range(lobes):
            t = (j - (lobes - 1) / 2) / max(1, lobes - 1)
            if kind == "dot":
                lx_, ly_ = hx + f * hr * (.45 + .25 * t) * max(k, .4), hy - hr * (.75 - .3 * (t + .5)) + hr * .3
            else:
                lx_ = hx + (f * hr * .9 * t * max(k, .35)) - f * hr * .1 * k
                ly_ = hy - hr * (1.0 + .25 * big * (1 - abs(t) * 1.2)) + hr * droop * (t + .5)
            if kind == "pearl": lx_ += f * hr * .25 * (t + .5) ** 2; ly_ += hr * .3 * (t + .5) ** 2
            rr = hr * (.32 + .12 * big) * (1 - .3 * abs(t))
            p.flat(ellipse(lx_, ly_, rr * (.8 + .2 * k), rr), ccol); p.ink(ellipse(lx_, ly_, rr * (.8 + .2 * k), rr), max(1.2, ink * .7), _HEN_INK)
    # beak and wattles
    bo = beak if beak is not None else (.55 if face in ("panic", "awed", "cheer", "furious") else 0.0)
    eyesx = []
    if k > .3:
        bx0, by0 = hx + f * hr * .8, hy + hr * .05
        tipb = (bx0 + f * hr * .62, by0 + hr * .2)
        up_ = poly([(bx0, by0 - hr * .22), tipb, (bx0, by0 + hr * .06)])
        lo_ = poly([(bx0, by0 + hr * .06 + bo * hr * .12), (tipb[0] - f * hr * .08, tipb[1] + bo * hr * .5), (bx0, by0 + hr * .25 + bo * hr * .1)])
        wat = ellipse(bx0 - f * hr * .05, by0 + hr * .55 + droop * hr * .3, hr * .2, hr * .32)
        eyesx = [(hx + f * hr * .22, hy - hr * .18, 1.0)]
        if k < .9: eyesx.append((hx - f * hr * .48, hy - hr * .18, .45))
    else:
        bx0, by0 = hx + head_dx * 0, hy + hr * .18
        up_ = poly([(bx0 - hr * .22, by0 - hr * .05), (bx0 + hr * .22, by0 - hr * .05), (bx0, by0 + hr * .38)])
        lo_ = poly([(bx0 - hr * .16, by0 + hr * .1 + bo * hr * .2), (bx0 + hr * .16, by0 + hr * .1 + bo * hr * .2), (bx0, by0 + hr * .3 + bo * hr * .5)])
        wat = D.path_union(ellipse(bx0 - hr * .14, by0 + hr * .62 + droop * hr * .3, hr * .15, hr * .26), ellipse(bx0 + hr * .14, by0 + hr * .62, hr * .15, hr * .26))
        eyesx = [(hx - hr * .42, hy - hr * .2, .9), (hx + hr * .42, hy - hr * .2, .9)]
    if sil:
        p.flat(up_, silhouette[0], alpha=silhouette[1]); anch["beak"] = (bx0, by0); anch["box"] = (x - u * .6, hy - hr * 1.6, x + u * .6, y + u * .6); return anch
    p.flat(wat, PAL["wattle_red"] if not wet else mix(PAL["wattle_red"], "#6a2a2a", .3)); p.ink(wat, max(1.2, ink * .6), _HEN_INK)
    if bo > .05: p.flat(lo_, PAL["beak"]); p.ink(lo_, max(1.2, ink * .6), _HEN_INK)
    p.flat(up_, PAL["beak"]); p.ink(up_, max(1.2, ink * .6), _HEN_INK)
    anch["beak"] = (bx0, by0)
    # eyes: big and white so the face reads at 270x480
    lk = look or ((0, -.5) if face in ("look_up", "trust", "awed") else (.35 * f, 0) if face == "side" else (0, 0))
    for (ex, ey, sc) in eyesx:
        er = hr * .36 * sc ** .5; erx = er * (sc if sc < .9 else 1)
        _hen_eye(p, ex, ey, erx, er, face, lk, f, ink, wet, idx=len(anch.get("eyes", [])))
        anch.setdefault("eyes", []).append((ex, ey, er))
    anch["eye"] = anch["eyes"][0] if anch.get("eyes") else (hx, hy, hr * .3)
    if wet:    # drips
        for j in range(5):
            dx_ = (j - 2) * u * .14; dy_ = u * (.38 + .06 * (j % 2))
            tear = spline([(x + dx_, y + dy_ - u * .05), (x + dx_ + u * .025, y + dy_ + u * .01), (x + dx_, y + dy_ + u * .04), (x + dx_ - u * .025, y + dy_ + u * .01)], t=.8)
            p.flat(tear, "#d8eef4", alpha=.9 * wet); p.ink(tear, max(1, u * .006), "#3a5a6a", alpha=.6 * wet)
    anch["box"] = (x - u * .65, hy - hr * 1.8, x + u * .65, y + u * .62)
    return anch

def _hen_eye(p, ex, ey, erx, er, face, lk, f, ink, wet, idx=0):
    lw = max(1.5, er * .22)
    if face in ("sleep",) or (face == "one_eye" and idx == 1) or face == "relief" or face == "happy":
        if face in ("relief", "happy"):
            p.stroke([(ex - erx, ey + er * .2), (ex, ey - er * .55), (ex + erx, ey + er * .2)], lw * 1.2, lw, _HEN_INK)
        else:
            p.stroke([(ex - erx, ey), (ex, ey + er * .35), (ex + erx, ey)], lw * 1.2, lw, _HEN_INK)
        return
    wide = 1.18 if face in ("panic", "awed") else 1.0
    e = ellipse(ex, ey, erx * wide, er * wide)
    p.flat(e, "#fbf8f0");
    pr_ = er * (.42 if face != "panic" else .3)
    px_, py_ = ex + lk[0] * erx * .45, ey + lk[1] * er * .45
    p.flat(ellipse(px_, py_, pr_ * min(1, erx / er + .2), pr_), "#1a1210")
    p.flat(ellipse(px_ - pr_ * .35, py_ - pr_ * .4, pr_ * .38, pr_ * .38), "#ffffff")
    if face in ("dazed", "glare", "furious", "trust") or wet > .5:
        cut = {"dazed": .45, "glare": .4, "furious": .3, "trust": .15}.get(face, .3)
        lidp = D.path_and(poly([(ex - erx * 1.3, ey - er * 1.4), (ex + erx * 1.3, ey - er * 1.4), (ex + erx * 1.3, ey - er + 2 * er * cut + (er * .3 * f if face in ("furious", "glare") else 0)),
                                (ex - erx * 1.3, ey - er + 2 * er * cut - (er * .3 * f if face in ("furious", "glare") else 0))]), e)
        p.flat(lidp, "#c8b8a0")
    p.ink(e, lw, _HEN_INK)
    if face in ("furious", "glare"):
        p.stroke([(ex - erx * 1.1, ey - er * (1.0 + .45 * f)), (ex + erx * 1.1, ey - er * (1.0 - .45 * f))], lw * 1.6, lw * 1.2, _HEN_INK)
    elif face in ("panic", "awed", "look_up", "trust"):
        p.stroke([(ex - erx * .9, ey - er * 1.35), (ex, ey - er * 1.6), (ex + erx * .9, ey - er * 1.35)], lw * 1.1, lw * .8, _HEN_INK)

def _hen_marks_body(p, kind, x, y, u, f, k, bm, wet):
    """drawn marks (never noise): dot's white bars, the speckled hens' white flecks, a soft breast patch"""
    if kind in ("dot",):
        for j in range(6):
            yy_ = y - u * .2 + j * u * .085
            p.stroke([(x - u * .4, yy_), (x - u * .1, yy_ + u * .02), (x + u * .3, yy_ - u * .01)], u * .028, u * .02, PAL["dot_bar"], alpha=.85, clip=bm)
    if kind in ("speckled", "speckle"):
        rr = np.random.default_rng(7)
        for j in range(26):
            a, r_ = rr.uniform(0, 2 * math.pi), rr.uniform(0, .3)
            p.flat(ellipse(x + math.cos(a) * r_ * u * 1.2, y + math.sin(a) * r_ * u, u * .022, u * .02), "#f4f2ec", alpha=.9, clip=bm)
    if kind in ("brown", "red", "rusty", "gold", "goldie"):
        p.flat(ellipse(x + f * u * .25 * k, y + u * .05, u * .2, u * .2), "#ffe0a0", alpha=.12 * (1 - wet), clip=bm, blur=u * .05)

def _ruff(p, nb, hx, hy, hr, u, f, k, L, rd, rim, ink, wet):
    """GOLDIE'S MARK: a big collar of golden feathers, each laced with black, from under her head round her neck to the shoulders"""
    gold = PAL["goldie_ruff"] if not wet else mix(PAL["goldie_ruff"], "#6a4a1a", .3)
    lace = PAL["goldie_lace"]
    rows = ((.0, .95, 7), (.35, 1.15, 8), (.7, 1.3, 8))
    for ri, (t, wk, n) in enumerate(rows[::-1]):
        cy = hy + hr * .5 + (nb[1] - hy) * (.25 + t * .55)
        cx = hx + (nb[0] - hx) * (.25 + t * .55)
        span = hr * wk * (1.15 - .25 * k)
        for j in range(n):
            tt = (j - (n - 1) / 2) / ((n - 1) / 2)
            fx = cx + tt * span - f * hr * .25 * k * (1 + tt)
            fy = cy + abs(tt) ** 2 * hr * .25 + (hr * .35 * wet)
            ln = hr * (.62 - .12 * abs(tt)) * (1 - .25 * wet)
            fea = spline([(fx - ln * .3, fy - ln * .2), (fx + ln * .3, fy - ln * .2), (fx + ln * .22, fy + ln * .5), (fx, fy + ln * (.85 + .3 * wet)),
                          (fx - ln * .22, fy + ln * .5)], t=.8)
            p.flat(fea, gold)
            p.ink(fea, max(1.4, hr * .07), lace)
            p.stroke([(fx - ln * .18, fy + ln * .45), (fx, fy + ln * .78), (fx + ln * .18, fy + ln * .45)], max(1.4, hr * .08), max(1, hr * .05), lace, alpha=.9)

def _wing_open(p, x, y, u, f, k, pose, col, shade, L, rd, rim, ink, far=False, sil=None, wet=0.0):
    up = pose in ("flap_up", "cheer")
    sx = -1 if far else 1
    if k > .3:
        sh = (x + f * u * .05 + (-f * u * .08 if far else 0), y - u * .18)
        ang = (-60 if up else 20) + (-15 if far else 0)
        dirx = -f * .3 * (1 if far else -1)
    else:
        sh = (x + sx * u * .28, y - u * .12)
        ang = (-55 if up else 15)
        dirx = sx
    pts = []
    for j in range(5):
        a = math.radians(ang + j * 14 * (1 if up else -1))
        ln = u * (.42 + .05 * j) * (1 - .2 * wet)
        dx_ = math.cos(a) * (dirx if abs(dirx) > .5 else (1 if not far else -1) * f)
        pts.append((sh[0] + dx_ * ln, sh[1] + math.sin(a) * ln))
    shape = spline([sh] + pts + [(sh[0], sh[1] + u * .12)], t=.6)
    if sil: p.flat(shape, sil[0], alpha=sil[1]); return
    form(p, shape, mix(col, "#000000", .2 if far else 0), light=L, shade=shade, core=.1, rim=rim, rim_dir=rd, rim_px=max(1.5, u * .02),
         ink=ink * .8, ink_col=_HEN_INK, R=u * .12)
    for q in pts[1:]:
        p.stroke([((sh[0] * 2 + q[0]) / 3, (sh[1] * 2 + q[1]) / 3), q], ink * .6, ink * .3, mix(shade, "#000000", .3), alpha=.7)

def goldie(p, x, y, s, yaw=-60.0, pitch=0.0, L=(-.4, -.5, .75), rd=(1, -.3), pose="stand", face="calm", wet=0.0, **hooks):
    """GOLDIE: golden-buff body, the black-laced GOLDEN RUFF always visible (her mark); wet=1 in shots 1-4"""
    return hen("goldie", p, x, y, s, yaw, pitch, L, rd, pose=pose, face=face, wet=wet, **hooks)

_FLOCK_SLOTS = {}
def flock_slots(region, n_max=200, seed=0, s_far=40.0, s_near=120.0, rows=None, golden_at=(.55, .92)):
    """fixed slots for a crowd in a screen region (x0, y0 far row, x1, y1 near row): rows of hens, far rows small. The slots are fixed
    for a (region, seed): a smaller count keeps a SUBSET (a fixed removal order), so the crowd only shrinks. Returns
    [(x, y, s, kind, yaw, prio)] far to near."""
    key = (tuple(region), n_max, seed, s_far, s_near, rows)
    if key in _FLOCK_SLOTS: return _FLOCK_SLOTS[key]
    x0, y0, x1, y1 = region; rr = np.random.default_rng(seed)
    out = []; y_ = y0; tot = 0
    while y_ <= y1 + 1 and tot < n_max * 3:
        t = (y_ - y0) / max(1, y1 - y0); s_ = s_far + (s_near - s_far) * t
        step = s_ * .78
        xs = np.arange(x0 + rr.uniform(0, step), x1, step)
        for xx in xs:
            out.append([float(xx + rr.uniform(-.2, .2) * step), float(y_ + rr.uniform(-.15, .15) * s_ * .5), float(s_ * rr.uniform(.92, 1.08)),
                        FLOCK_KINDS[int(rr.integers(len(FLOCK_KINDS)))], float(rr.choice([-1, 1]) * rr.uniform(25, 80)), float(rr.uniform())])
            tot += 1
        y_ += s_ * (.42 if rows is None else rows)
    # keep the n_max nearest-to-centre slots, drawn far to near
    out.sort(key=lambda o: o[5]); out = out[:n_max]
    gx, gy = x0 + (x1 - x0) * golden_at[0], y0 + (y1 - y0) * golden_at[1]
    if out:
        j = int(np.argmin([(o[0] - gx) ** 2 + (o[1] - gy) ** 2 for o in out])); out[j][3] = "goldie"; out[j][5] = 2.0
    out.sort(key=lambda o: o[1])
    _FLOCK_SLOTS[key] = out
    return out

def flock(p, n, region, L=(-.4, -.5, .75), rd=(1, -.3), seed=0, golden=True, pose="peck", face="calm", s_far=40.0, s_near=120.0,
          look_at=None, n_max=200, mix_poses=True, skip=None, kinds=None, silhouette=None, **hooks):
    """A CROWD of n hens in a screen region (x0, y0 = the far row's top-left, x1, y1 = the near row): far rows small and soft, near rows
    big with faces. n in FLOCK_SIZES (any n <= n_max works); the SAME slots for the same region and seed, a smaller n keeps a fixed
    subset (the crowd only shrinks). golden=True keeps GOLDIE in her slot (front middle). pose: 'peck' (heads down, milling) | 'awed'
    (every head up, turned to look_at) | 'cheer' (some wings up) | 'sleep' | 'stand'. Returns the anchors of the drawn hens (far to near)."""
    slots = flock_slots(region, n_max, seed, s_far, s_near)
    keep = sorted(slots, key=lambda o: -o[5])[:n]       # the highest priority stays longest (Goldie = 2.0)
    keep_ids = set(id(o) for o in keep)
    out = []
    for i, (xx, yy, ss, kind, yw, pr_) in enumerate(slots):
        if id(slots[i]) not in keep_ids: continue
        if kind == "goldie" and not golden: kind = "gold"
        if skip and i in skip: continue
        if kinds: kind = kinds.get(i, kind)
        rr = (i * 7919) % 97 / 97.0
        ps, fc, lk, yw2 = pose, face, None, yw
        if look_at is not None:
            yw2 = 55 if look_at[0] > xx else -55
            if abs(look_at[0] - xx) < ss * 1.2: yw2 = 20 * (1 if look_at[0] > xx else -1)
            lk = (float(np.clip((look_at[0] - xx) / 300, -1, 1)), float(np.clip((look_at[1] - yy) / 300, -1, 1)))
        if pose == "peck" and mix_poses: ps = "peck" if rr < .55 else "stand"
        if pose == "cheer" and mix_poses: ps = "cheer" if rr < .4 else "stand"
        if pose == "awed": ps = "stand"
        if pose == "sleep": ps, fc = "roost", "sleep"
        a = hen(kind, p, xx, yy, ss, yw2, 0, L, rd, pose=ps, face=fc, look=lk, simple=ss < 70, silhouette=silhouette,
                beak=(.4 if pose in ("awed", "cheer") and rr < .5 else None))
        a["slot"] = i; a["kind"] = kind; out.append(a)
    return out

def frog(p, x, y, s, L=(-.4, -.5, .75), rd=(1, -.3), face="side_eye", ink=None, rim=RIM, pad=True, **hooks):
    """THE FROG (G4b): small, bright green, on a lily pad, big eyes; face 'side_eye' (pupils slid sideways, flat mouth) | 'calm'"""
    ink = ink if ink is not None else max(2, s * .03)
    if pad:
        lp = D.path_diff(ellipse(x, y + s * .28, s * .85, s * .25), poly([(x, y + s * .28), (x + s * .9, y + s * .1), (x + s * .9, y + s * .32)]))
        form(p, lp, PAL["lily_pad"], light=L, shade="#24502a", core=.1, rim=rim, rim_dir=rd, rim_px=2, ink=ink, ink_col=_HEN_INK, R=s * .3)
        for j in range(5):
            a = math.radians(170 + j * 38)
            p.stroke([(x, y + s * .28), (x + math.cos(a) * s * .7, y + s * .28 + math.sin(a) * s * .2)], ink * .5, ink * .3, "#2a5a2a", alpha=.6)
    bd = spline([(x - s * .45, y + s * .2), (x - s * .4, y - s * .15), (x, y - s * .32), (x + s * .4, y - s * .15), (x + s * .45, y + s * .2), (x, y + s * .26)], t=.8)
    for sx in (-1, 1):
        lg = spline([(x + sx * s * .3, y + s * .05), (x + sx * s * .62, y + s * .12), (x + sx * s * .55, y + s * .25), (x + sx * s * .3, y + s * .24)], t=.8)
        form(p, lg, PAL["frog_green"], light=L, shade="#2a6a1a", core=.1, rim=rim, rim_dir=rd, rim_px=2, ink=ink, ink_col=_HEN_INK, R=s * .1)
    form(p, bd, PAL["frog_green"], light=L, shade="#2a6a1a", core=.1, grad=.7, rim=rim, rim_dir=rd, rim_px=3, ink=ink, ink_col=_HEN_INK, R=s * .3)
    p.flat(ellipse(x, y + s * .1, s * .25, s * .12), "#d8e8a0", alpha=.7)
    side = face == "side_eye"
    for sx in (-1, 1):
        ex, ey = x + sx * s * .22, y - s * .3
        form(p, ellipse(ex, ey, s * .15, s * .15), PAL["frog_green"], light=L, shade="#2a6a1a", core=.1, rim=rim, rim_dir=rd, rim_px=2, ink=ink, ink_col=_HEN_INK, R=s * .1)
        p.flat(ellipse(ex, ey, s * .11, s * .11), "#fbf8e8"); p.ink(ellipse(ex, ey, s * .11, s * .11), ink * .7, _HEN_INK)
        px_ = ex + (s * .05 if side else 0)
        p.flat(ellipse(px_, ey + s * .01, s * .055, s * .07), "#141010"); p.flat(ellipse(px_ - s * .02, ey - s * .02, s * .02, s * .02), "#ffffff")
        if side: p.flat(D.path_and(ellipse(ex, ey, s * .12, s * .12), poly([(ex - s * .2, ey - s * .2), (ex + s * .2, ey - s * .2), (ex + s * .2, ey - s * .03), (ex - s * .2, ey - s * .03)])), PAL["frog_green"])
    p.stroke([(x - s * .2, y - s * .05), (x, y - s * .03), (x + s * .2, y - s * .06)], ink * 1.1, ink * .9, _HEN_INK)
    return dict(head=(x, y - s * .2, s * .35))

# ====================================================================== feathers, THE PILE, THE ROCK, the kill (Artist A, 2026-12-13)
FEATHER_COLS = dict(feather_white=("#f6f2ea", "#a8a4b4"), dot_black=("#34323a", "#121016"), rusty_red=("#b0542e", "#5a2414"),
                    flock_brown=("#8a5a34", "#4a2e1a"), flock_gold=("#d0a050", "#7a5426"), flock_black=("#2e2c36", "#101016"),
                    goldie_ruff=("#f6c840", "#9a6a1a"), speckled_grey=("#a4aab0", "#5a6068"))

def feather(p, x, y, ln, ang=0.0, col="feather_white", L=(-.4, -.5, .75), rd=(1, -.3), ink=None, curl=.15, lace=False, rim=RIM, rim_k=1.0,
            alpha=1.0, silhouette=None):
    """one FEATHER: a curved vane with a quill line, thick warm ink and a bright rim (readable at 270x480 from ln ~ 60 px).
    (x, y) = its middle, ln = its length in px, ang = degrees (0 = quill pointing screen right). lace=True: Goldie's black edge."""
    c0, c1 = FEATHER_COLS[col] if col in FEATHER_COLS else (col, mix(col, "#000000", .45))
    ink = ink if ink is not None else max(1.6, ln * .05)
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
    def T(u, v): return (x + ca * u * ln - sa * v * ln, y + sa * u * ln + ca * v * ln)
    vane = spline([T(-.5, 0), T(-.25, -.17 - curl * .1), T(.15, -.16 - curl * .15), T(.46, -.02 - curl * .2), T(.2, .12 - curl * .05),
                   T(-.2, .16), T(-.45, .06)], t=.75)
    if silhouette is not None:
        p.flat(vane, silhouette[0], alpha=silhouette[1] * alpha); return
    form(p, vane, c0, light=L, shade=c1, core=.12, grad=.7, rim=rim, rim_dir=rd, rim_px=max(1.5, ln * .04 * rim_k), ink=ink,
         ink_col=_HEN_INK if not lace else PAL["goldie_lace"], R=ln * .15, alpha=alpha)
    p.stroke([T(-.62, .03), T(-.1, -.01 - curl * .08), T(.42, -.05 - curl * .18)], max(1.2, ln * .03), max(.8, ln * .015),
             mix(c0, "#ffffff", .5) if c0 not in ("#f6f2ea",) else "#c8c0b0", taper=(0, .8), alpha=alpha)
    for j in (-.15, .1, .3):   # two or three barb notches: drawn detail, not noise
        p.stroke([T(j, -.15 - curl * .1), T(j + .08, -.02)], max(1, ln * .02), max(.8, ln * .012), c1, alpha=.55 * alpha)

def _pile_items(h, golden=False, new=False, seed=0):
    """the pile as a FIXED list of feathers (u, v, length k, angle, colour, lace): stage h keeps the first items, so it only grows;
    stage 1 = ONE white feather lying flat; each later stage adds a layer in the next hen colour; golden adds her feather on top"""
    rr = np.random.default_rng(1234 + (77 if new else 0) + seed)
    order = list(PILE_COLOURS[:-1]) if not new else ["speckled_grey", "flock_brown", "feather_white"]
    items = [(0.0, 0.0, 1.0, -8.0, "feather_white" if not new else "speckled_grey", False)]
    top = PILE_MAX if not new else NEW_PILE_MAX
    for st in range(2, top + 1):
        col = order[(st - 1) % len(order)] if not new else order[(st - 1) % len(order)]
        lay = (st - 1) / max(1, top - 1)                       # 0..1 how high this layer sits
        n = 7 if not new else 3
        for j in range(n):
            u = rr.uniform(-1, 1) * (1 - .55 * lay)
            v = -lay * .95 + rr.uniform(-.12, .1) + abs(u) * .25 * lay
            items.append((float(u), float(v), float(rr.uniform(.75, 1.1)), float(rr.uniform(-70, 70) + (180 if rr.uniform() < .5 else 0)),
                          col, False))
    return items, top

def pile(p, x, y, h, L=(-.4, -.5, .75), rd=(1, -.3), golden=False, new=False, w=300.0, glint=0.0, view="side", ink=None, seed=0, rim=RIM, **hooks):
    """THE FEATHER PILE in the hollow behind the rock: (x, y) = its base centre on screen, w = its width in px at full size.
    h 0..PILE_MAX (old) / 0..NEW_PILE_MAX (new=True); NEVER counted on screen; it only grows (a fixed list, stage h keeps the
    first items). golden=True: Goldie's golden-buff feather (black lace) on the very top (30 onward). view 'side' | 'top' (30's insert).
    glint 0..1: the cold pale glint along the feather edges (54). Returns dict(top=(x, y) where the golden feather lands, box)."""
    items, top = _pile_items(h, golden, new, seed)
    n_keep = 0 if h <= 0 else 1 + (h - 1) * (7 if not new else 3)
    fl = w * (.42 if not new else .5)                      # one feather's length
    hgt = w * .55 * (1.0 if view == "side" else .35)
    ysq = 1.0 if view == "side" else .55
    # the mound: a soft shadowed hump under the feathers once there are more than a few
    lay_top = (h - 1) / max(1, top - 1) if h > 1 else 0
    if h >= 3:
        mound = spline([(x - w * .52, y), (x - w * .3, y - hgt * lay_top * .7), (x, y - hgt * lay_top * .95), (x + w * .3, y - hgt * lay_top * .7), (x + w * .52, y)], t=.7)
        p.flat(mound, mix(FEATHER_COLS[PILE_COLOURS[min(len(PILE_COLOURS) - 2, h // 2)]][1], "#000000", .3))
    rimk = 1.0 + 1.5 * glint
    for i, (u, v, lk, ang, col, lace) in enumerate(items[:n_keep]):
        px_, py_ = x + u * w * .46, y - fl * .12 + v * hgt * ysq
        feather(p, px_, py_, fl * lk, ang, col, L, rd, ink=ink, curl=.15 + .1 * ((i * 37) % 5) / 5, rim=(rim if not glint else "#e8f4ff"), rim_k=rimk)
        if glint and i % 3 == 0:
            p.stroke([(px_ - fl * .3, py_ - fl * .06), (px_ + fl * .3, py_ - fl * .1)], max(2, fl * .04), max(1, fl * .01), "#eaf6ff", alpha=.8 * glint)
    ty = y - fl * .12 - hgt * ysq * lay_top - fl * .2
    if golden:
        feather(p, x + w * .02, ty, fl * 1.25, -14, "goldie_ruff", L, rd, ink=ink, curl=.25, lace=True, rim=rim)
    return dict(top=(x + w * .02, ty), box=(x - w * .55, ty - fl * .4, x + w * .55, y + fl * .2))

def falling_feather(p, path, t, ln, col="goldie_ruff", L=(-.4, -.5, .75), rd=(1, -.3), lace=True, sway=24.0):
    """a feather drifting down a drawn path (list of screen points), t 0..1: rocking side to side, settling flat at t = 1"""
    P = np.asarray(D.sample_spline(path, 200, closed=False), float); i = min(len(P) - 1, int(t * (len(P) - 1)))
    x, y = P[i][:2]
    ang = -14 + (1 - t) * sway * math.sin(t * 9.0)
    feather(p, x, y, ln, ang, col, L, rd, curl=.25, lace=lace)
    return (float(x), float(y))

def feather_burst(p, x, y, t, L=(-.4, -.5, .75), rd=(1, -.3), gold=True, n=16, size=90.0, seed=3, spread=1.0, **hooks):
    """the kill burst (29): golden and brown feathers flying out from (x, y) on drawn curved paths, turning and slowing; t 0..1
    (0 = the strike frame: the burst already open), plus down puffs. Big, bright, thick-stroked."""
    rr = np.random.default_rng(seed)
    cols = ["goldie_ruff", "flock_gold", "goldie_ruff", "flock_brown", "feather_white"] if gold else ["flock_brown", "feather_white"]
    e = 1 - (1 - min(1.0, .35 + t * .65)) ** 2.2
    for j in range(n):
        a = rr.uniform(-math.pi, math.pi * .15) if j % 3 else rr.uniform(-math.pi * 1.0, 0)
        d = size * rr.uniform(1.3, 3.6) * spread
        fx = x + math.cos(a) * d * e + rr.uniform(-.2, .2) * size
        fy = y + math.sin(a) * d * e + (t ** 1.6) * size * rr.uniform(.4, 1.4)
        ang = rr.uniform(0, 360) + t * rr.uniform(-160, 160)
        feather(p, fx, fy, size * rr.uniform(.6, 1.05), ang, cols[j % len(cols)], L, rd, curl=rr.uniform(.1, .4), lace=(cols[j % len(cols)] == "goldie_ruff"))
    for j in range(10):     # down puffs
        a = rr.uniform(0, 2 * math.pi); d = size * rr.uniform(.4, 2.0) * e * spread
        cx_, cy_ = x + math.cos(a) * d, y + math.sin(a) * d * .8
        r_ = size * rr.uniform(.1, .2) * (1 + .5 * t)
        p.flat(ellipse(cx_, cy_, r_, r_ * .85), "#fff4d8", alpha=.85 * (1 - .5 * t)); p.ink(ellipse(cx_, cy_, r_, r_ * .85), max(1.2, r_ * .12), _HEN_INK, alpha=.5)

def blood(p, shape, L=(-.4, -.5, .75), seed=5, ink=None, k=1.0, **hooks):
    """FLAT CARTOON RED (29-30): shape = list of (x, y, r) splashes on screen; each a lobed blob with satellite drops and a darker
    edge, no gloss, no drips beyond the rock top. k 0..1 scales the splashes (latched growth only)."""
    rr = np.random.default_rng(seed)
    red, dark = PAL["blood_red"], mix(PAL["blood_red"], "#3a0408", .45)
    for (x, y, r) in shape:
        r *= k
        if r < 1: continue
        lobes = []
        for j in range(9):
            a = j / 9 * 2 * math.pi + rr.uniform(-.2, .2); d = r * rr.uniform(.55, 1.0)
            lobes.append((x + math.cos(a) * d * 1.3, y + math.sin(a) * d * .55))
        blob = spline(lobes, t=.9)
        p.flat(blob, red); p.ink(blob, max(1.5, r * .06), dark)
        for j in range(6):
            a = rr.uniform(0, 2 * math.pi); d = r * rr.uniform(1.2, 2.1); rd_ = r * rr.uniform(.07, .16)
            dd = ellipse(x + math.cos(a) * d * 1.3, y + math.sin(a) * d * .55, rd_ * 1.3, rd_ * .7)
            p.flat(dd, red); p.ink(dd, max(1, rd_ * .2), dark)

def _hero_letters(p, x, y, w, state, rim=RIM):
    """HERO scratched in the mud on the rock's front (the only story text): thick carved strokes, a dark groove and a pale lip"""
    if state == "none": return
    a = dict(fresh=1.0, faint=.55, washed=.28)[state]
    tf = doodle_face("ARLRDBD.TTF")
    size = w * .34
    fnt = skia.Font(tf, size)
    blob = skia.TextBlob.MakeFromString("HERO", fnt)
    tw = fnt.measureText("HERO")
    surf = skia.Surface(W, H); c = surf.getCanvas(); c.clear(skia.ColorTRANSPARENT)
    pt = skia.Paint(AntiAlias=True, Color=skia.ColorWHITE, Style=skia.Paint.kStroke_Style, StrokeWidth=max(6, size * .12), StrokeCap=skia.Paint.kRound_Cap)
    c.save(); c.translate(x - tw / 2, y + size * .35); c.skew(-.12, 0); c.drawTextBlob(blob, 0, 0, pt); c.restore()
    m = surf.makeImageSnapshot().toarray()[..., 3].astype(np.float32) / 255.0
    lip = np.roll(np.roll(m, -3, 0), -2, 1)
    p.rgb[:] = p.rgb * (1 - lip[..., None] * .7 * a) + np.array(D.C("#c8b08a"), np.float32) * lip[..., None] * .7 * a
    p.a[:] = np.maximum(p.a, lip * .7 * a)
    gro = m * a
    p.rgb[:] = p.rgb * (1 - gro[..., None]) + np.array(D.C(PAL["mud_letters"]), np.float32) * gro[..., None]
    p.a[:] = np.maximum(p.a, gro)

def doodle_face(name):
    import doodle
    return doodle.face(name) if hasattr(doodle, "face") else None

def rock(p, which="old", L=(-.4, -.5, .75), rd=(1, -.3), letters="none", daisies=True, pile=0, feathers=None, x=540.0, y=1000.0, w=700.0,
         view="back", golden=False, new_pile=None, glint=0.0, moss=True, ink=None, rim=RIM, hollow=True, top_only=False, blood_spots=None,
         wet_k=0.0, **hooks):
    """THE ROCK: one big flat-topped grey river boulder with a moss cap, drawn at (x, y) = the middle of its base line, w = its width in
    px. view 'back' (river side: the HOLLOW at its foot on our side with THE PILE, pile 0..PILE_MAX) | 'front' (flock side: the mud
    apron with HERO (letters in LETTER_STATES) and the daisies along its top edge) | 'side'. which='new': THE NEW ROCK (rounder, a
    darker grey, the new pile new_pile 0..NEW_PILE_MAX). blood_spots: [(x, y, r)] flat cartoon red on the top (29, 30). Returns
    anchors: top (x, y) where the lizard sits, top_y, top_rect, hollow (x, y), pile_top, box."""
    _pile = globals()["pile"]
    ink = ink if ink is not None else max(3, w * .008)
    new = which == "new"
    hw = w / 2; ht = w * (.52 if not new else .5)
    top_y = y - ht
    g0 = PAL["rock_grey"] if not new else "#7a7e86"; g1 = PAL["rock_sh"] if not new else "#3e424e"
    outline = [(x - hw, y), (x - hw * 1.02, y - ht * .35), (x - hw * .92, y - ht * .8), (x - hw * .7, y - ht * .98), (x - hw * .2, y - ht * 1.03),
               (x + hw * .35, y - ht * 1.0), (x + hw * .78, y - ht * .95), (x + hw * .97, y - ht * .7), (x + hw * 1.03, y - ht * .3), (x + hw * .96, y)]
    if new: outline = [(px_, py_ + (ht * .06 * math.sin((px_ - x) / hw * 2.0))) for px_, py_ in outline]
    body = spline(outline, t=.6)
    anch = dict(top=(x - hw * .05, top_y + ht * .02), top_y=top_y, top_rect=(x - hw * .75, top_y - ht * .02, x + hw * .75, top_y + ht * .2))
    # ground contact shadow
    p.flat(ellipse(x, y + w * .01, hw * 1.15, w * .06), "#1a1818", alpha=.55, blur=w * .02)
    bm = form(p, body, g0, light=L, shade=g1, core=.14, core_soft=1.3, grad=.6, bounce="#6a7a8a", bounce_k=.25, rim=rim, rim_dir=rd,
              rim_px=max(3, w * .012), ink=ink, ink_col=_HEN_INK, R=w * .3).full()
    # the flat top face: a lighter ellipse catching the sky
    topf = spline([(x - hw * .8, top_y + ht * .08), (x - hw * .3, top_y - ht * .03), (x + hw * .4, top_y - ht * .01), (x + hw * .82, top_y + ht * .07),
                   (x + hw * .4, top_y + ht * .17), (x - hw * .4, top_y + ht * .18)], t=.8)
    p.flat(topf, mix(g0, "#d8dce4", .25), alpha=.7, clip=bm, blur=w * .006)
    # drawn detail: strata lines and cracks, lichen dots (never noise)
    rr = np.random.default_rng(11 if not new else 23)
    for j in range(5):
        yy = top_y + ht * (.3 + .13 * j)
        x0, x1 = x - hw * rr.uniform(.6, .95), x + hw * rr.uniform(.4, .9)
        p.stroke([(x0, yy + rr.uniform(-8, 8)), ((x0 + x1) / 2, yy + rr.uniform(-12, 12)), (x1, yy + rr.uniform(-8, 8))], ink * .9, ink * .5, g1, alpha=.55, clip=bm)
    for j in range(3):
        cx0 = x + hw * rr.uniform(-.7, .7); cy0 = top_y + ht * rr.uniform(.2, .5)
        p.stroke([(cx0, cy0), (cx0 + rr.uniform(-30, 30), cy0 + ht * .15), (cx0 + rr.uniform(-40, 40), cy0 + ht * .3)], ink * 1.1, ink * .4, mix(g1, "#000000", .3), alpha=.8, clip=bm)
    for j in range(14):
        lx_ = x + hw * rr.uniform(-.85, .85); ly_ = top_y + ht * rr.uniform(.15, .85); r_ = w * rr.uniform(.005, .011)
        p.flat(ellipse(lx_, ly_, r_ * 1.4, r_), "#a8a888" if j % 2 else "#8a9070", alpha=.45, clip=bm)
    if moss:
        mo = spline([(x - hw * .75, top_y + ht * .06), (x - hw * .45, top_y - ht * .04), (x - hw * .1, top_y + ht * .0), (x - hw * .1, top_y + ht * .12),
                     (x - hw * .4, top_y + ht * .2), (x - hw * .7, top_y + ht * .17)], t=.8)
        mm = form(p, D.path_and(mo, body), PAL["moss"], light=L, shade="#3a4a22", core=.1, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .6, ink_col=_HEN_INK, R=w * .06).full()
        for j in range(8):
            mx_ = x - hw * rr.uniform(.2, .7); my_ = top_y + ht * rr.uniform(.0, .17)
            p.stroke([(mx_, my_ + 8), (mx_ + rr.uniform(-6, 6), my_ - 6)], ink * .8, ink * .3, "#9ab050", alpha=.8)
    if blood_spots: blood(p, blood_spots, L)
    if view == "front":
        # the mud apron at its foot and the scratched HERO, the daisies along the top edge
        apron = spline([(x - hw * 1.1, y + w * .02), (x - hw * .8, y - ht * .32), (x + hw * .8, y - ht * .34), (x + hw * 1.1, y + w * .02), (x, y + w * .06)], t=.7)
        am = form(p, apron, PAL["mud"], light=L, shade="#2e2418", core=.1, rim=rim, rim_dir=rd, rim_px=3, ink=ink * .7, ink_col=_HEN_INK, R=w * .2).full()
        for j in range(9):
            yy = y - ht * rr.uniform(.0, .3)
            xx0 = x + hw * rr.uniform(-.9, .6)
            p.stroke([(xx0, yy), (xx0 + w * .1, yy + rr.uniform(-4, 4))], ink * .7, ink * .3, "#3a2c1c", alpha=.5, clip=am)
        _hero_letters(p, x, y - ht * .17, w * .9, letters)
        if daisies:
            for j in range(7):
                dx_ = x + hw * (-.7 + j * .23); dy_ = top_y + ht * (.03 + .03 * math.sin(j * 1.7))
                p.stroke([(dx_, dy_ + w * .03), (dx_ + 3, dy_)], ink * .8, ink * .5, "#4a8a3a")
                _daisy(p, dx_, dy_, w * .028, "fresh", ang=j * .6, ink=max(2, w * .003), seed=j)
    if view == "back" and hollow:
        hx_, hy_ = x - hw * .38, y - w * .045
        hol = ellipse(hx_, hy_, hw * .52, w * .085)
        p.flat(hol, "#2a221c", alpha=.9, blur=w * .006)
        p.flat(ellipse(hx_, hy_ - w * .015, hw * .45, w * .06), "#4a3c2c", alpha=.9, blur=w * .004)
        p.ink(D.path_diff(hol, ellipse(hx_, hy_ + w * .03, hw * .52, w * .085)), ink * .7, _HEN_INK, alpha=.6)
        anch["hollow"] = (hx_, hy_)
        h_ = pile if not new else (new_pile if new_pile is not None else pile)
        if h_ and h_ > 0:
            pr_ = _pile(p, hx_, hy_ + w * .02, h_, L, rd, golden=golden, new=new, w=hw * .9, glint=glint)
            anch["pile_top"] = pr_["top"]
        else:
            # bare sand and one pale pebble
            p.flat(ellipse(hx_ + hw * .1, hy_ - w * .005, w * .025, w * .016), "#c8c4b8"); p.ink(ellipse(hx_ + hw * .1, hy_ - w * .005, w * .025, w * .016), ink * .5, _HEN_INK)
    anch["box"] = (x - hw * 1.05, top_y - ht * .05, x + hw * 1.05, y + w * .06)
    return anch

def gate(p, x, y, s, t, L=(-.4, -.5, .75), rd=(1, -.3), ink=None, rim=RIM, **hooks):
    """the bamboo hen-house gate at the new bend (48): (x, y) = the hinge foot, s = its height in px, t 0..1 (0 ajar, 1 shut) as
    latched drawings: the woven panel narrows as it swings open; the latch peg drops at t = 1"""
    ink = ink if ink is not None else max(2, s * .012)
    open_ = 1 - t; w = s * .6 * (.35 + .65 * (1 - open_ * .85))
    for j, (cx_, wd) in enumerate(((x - s * .04, s * .07), (x + w, s * .06))):
        post = poly([(cx_ - wd / 2, y - s * 1.05), (cx_ + wd / 2, y - s * 1.05), (cx_ + wd / 2, y), (cx_ - wd / 2, y)])
        form(p, post, PAL["bamboo"], light=L, shade=PAL["bamboo_sh"], core=.1, rim=rim, rim_dir=rd, rim_px=2, ink=ink, ink_col=_HEN_INK, R=wd)
    pan = poly([(x, y - s * .95), (x + w, y - s * .92 + open_ * s * .05), (x + w, y - s * .05), (x, y - s * .02)])
    pm = form(p, pan, PAL["new_gate"], light=L, shade="#5a4a2a", core=.1, rim=rim, rim_dir=rd, rim_px=2, ink=ink, ink_col=_HEN_INK, R=s * .2).full()
    for j in range(9):
        yy = y - s * (.08 + .1 * j)
        p.stroke([(x, yy), (x + w, yy + open_ * s * .005 * j)], ink * 1.4, ink * 1.4, "#c8b070" if j % 2 else "#7a6a3a", alpha=.85, clip=pm, taper=(0, 0))
    for j in range(5):
        xx = x + w * (.1 + .2 * j)
        p.stroke([(xx, y - s * .95), (xx, y - s * .05)], ink * .9, ink * .9, "#5a4a2a", alpha=.6, clip=pm, taper=(0, 0))
    lx_ = x + w + s * .02
    ly_ = y - s * (.5 if t >= .999 else .62)
    p.stroke([(lx_ - s * .1, ly_), (lx_ + s * .06, ly_)], s * .035, s * .035, "#c8a860", taper=(0, 0)); p.ink(poly([(lx_ - s * .1, ly_ - s * .018), (lx_ + s * .06, ly_ - s * .018), (lx_ + s * .06, ly_ + s * .018), (lx_ - s * .1, ly_ + s * .018)]), ink * .7, _HEN_INK)
    return dict(edge=(x + w, y - s * .5), box=(x - s * .1, y - s * 1.1, x + w + s * .1, y))

# ====================================================================== THE PEOPLE (35-43, C) and the lizard shadow
def person(p, x, y, s, yaw=0.0, L=(-.4, -.5, .75), rd=(1, -.3), pose="walk", role="plain", umbrella=False, spec=None, pitch=0.0,
           ink=None, rim=RIM, hold=None, step=0.0, **hooks):
    """a white ball-head figure seen at DISTANCE: (x, y) = the head centre, s = the head radius in px. role in ROLES, one colour each
    (ROLE_COLOURS): 'you' = golden-buff sweater with a black collar, 'protector' = olive cardigan with small pale-yellow rings. pose
    'walk' | 'stand' | 'sit' | 'look_up' | 'hold_sleeve'. Round ball hands; a kind face always readable. umbrella=True: he holds a dark
    umbrella over the pair. Returns anchors: head, hands, feet, shoulder, box."""
    ink = ink if ink is not None else max(2, s * .1)
    r = s; col = PAL[ROLE_COLOURS[role]]; sh = mix(col, "#140c18", .45)
    sitting = pose == "sit"
    body_h = r * (3.2 if not sitting else 2.2)
    top = y + r * .8
    # legs
    legc = "#2e3038" if role != "you" else "#4a3a30"
    gy = y + r * (6.2 if not sitting else 4.4)
    for j, sx in enumerate((-1, 1)):
        hip = (x + sx * r * .35, top + body_h * .9)
        if sitting: ft = (x + sx * r * .5 + r * .9, gy)
        else: ft = (x + sx * r * .45 + (step * r * .6 * (1 if j else -1)), gy)
        p.stroke([hip, ((hip[0] + ft[0]) / 2, (hip[1] + ft[1]) / 2), ft], r * .5, r * .42, D.INK, taper=(0, 0))
        p.stroke([hip, ((hip[0] + ft[0]) / 2, (hip[1] + ft[1]) / 2), ft], r * .38, r * .32, legc, taper=(0, 0))
        p.flat(ellipse(ft[0] + r * .15, ft[1], r * .32, r * .17), "#1e1a1c")
    bshp, _ = bean(p, x, top, r * 1.15, body_h, yaw, col, L, rim=rim, rim_dir=rd, ink=ink)
    form(p, bshp, col, light=L, shade=sh, core=None, grad=.8, rim=rim, rim_dir=rd, rim_px=max(2, r * .08), ink=ink, R=r * 2.2)
    if role == "you":
        p.flat(ellipse(x, top + r * .1, r * .7, r * .28), PAL["you_collar"])
    if role == "protector":
        rr = np.random.default_rng(4)
        for j in range(10):
            p.ink(ellipse(x + rr.uniform(-.8, .8) * r, top + body_h * rr.uniform(.2, .85), r * .1, r * .1), max(1.5, r * .05), PAL["protector_ring"])
    hd = head(p, x, y, r, yaw, pitch, light=L, rim=rim, rim_dir=rd, ink=ink, spec=spec or HSPEC(mouth="smile" if role == "protector" else "flat",
              look=(0, -.4) if pose in ("look_up", "hold_sleeve") else (0, 0)))
    hands = []
    for j, sx in enumerate((-1, 1)):
        shp = (x + sx * r * 1.0, top + r * .5)
        if umbrella and sx == 1: hnd = (x + r * 1.0, top + r * .2)
        elif pose == "hold_sleeve" and sx == (1 if yaw >= 0 else -1): hnd = (x + sx * r * 1.8, top + r * 1.4)
        else: hnd = (x + sx * r * 1.25, top + body_h * .62)
        arm(p, shp, hnd, col, L, r * .36, rim=rim, rim_dir=rd, ink=ink, sleeve_core=None)
        hands.append(hnd)
    if umbrella:
        hx_, hy_ = hands[1]
        p.stroke([(hx_, hy_), (hx_ - r * .2, y - r * 2.6)], r * .12, r * .12, "#2a2228", taper=(0, 0))
        can = spline([(hx_ - r * 3.8, y - r * 1.6), (hx_ - r * 2.2, y - r * 3.0), (hx_ - r * .2, y - r * 3.4), (hx_ + r * 1.9, y - r * 3.0), (hx_ + r * 3.4, y - r * 1.6),
                      (hx_ - r * .2, y - r * 2.1)], t=.7)
        form(p, can, "#2a3040", light=L, shade="#141822", core=.1, rim=rim, rim_dir=rd, rim_px=3, ink=ink, R=r * 1.2)
    return dict(head=(x, y, r), hands=hands, feet=gy, shoulder=(x, top), box=(x - r * 2, y - r * 1.2, x + r * 2, gy + r * .2))

def lizard_shadow(p, from_xy=None, wall_pts=None, L=None, col=(.08, .07, .1), alpha=.72, pose="rock_sit", yaw=-90.0, face="public", blur=6.0,
                  head_down=0.0, **hooks):
    """THE PROTECTOR'S SHADOW drawn as THE LIZARD'S SILHOUETTE: the lizard in profile painted as one flat dark shape, warped onto the
    quad wall_pts = [top-left, top-right, bottom-right, bottom-left] on screen (a wall, a curtain, the frosted glass, the pavement, the
    columns). from_xy is unused by the drawing (kept for the call shape). head_down 0..1 lowers his head (40). Multiplies p."""
    tmp = Plane()
    lizard(tmp, 380, 700, 230, yaw, 0, pose=("strike" if head_down > .5 else pose), face=face, silhouette=((1, 1, 1), 1.0), tail_k=1.0)
    a = tmp.a
    ys, xs = np.nonzero(a > .05)
    if not len(xs): return
    x0, y0, x1, y1 = xs.min(), ys.min(), xs.max(), ys.max()
    src = np.float32([[x0, y0], [x1, y0], [x1, y1], [x0, y1]])
    dst = np.float32(wall_pts)
    M = cv2.getPerspectiveTransform(src, dst)
    wa = cv2.warpPerspective(a, M, (W, H), flags=cv2.INTER_LINEAR)
    if blur: wa = cv2.GaussianBlur(wa, (0, 0), blur)
    m = np.clip(wa, 0, 1) * alpha
    p.rgb[:] = p.rgb * (1 - m[..., None]) + np.array(col, np.float32) * m[..., None]
    p.a[:] = np.maximum(p.a, m)
    return m

# ====================================================================== RIVERWORLD (Artist A, 2026-12-13): ONE 3D layout
# World metres, y up. The slow brown-green river runs along x (water y = 0 where z < edge(x)); the bank: a sand-and-mud slope (mud at
# the waterline) rising to the yard (y = YARD) of bare scratched earth; the far shore across the river and the forest wall behind the
# yard. Three sites along x: 'old' (x ~ 0: THE ROCK, the roost log, the bamboo-and-thatch hen house on stilts), the 'forest' (x ~ -300)
# and 'new' (x ~ +300: THE NEW ROCK, the new hen house with its gate). The ground, water, sky and far walls are ray-cast per pixel; the
# drawn props (rock, house, log, bamboo, reeds, hyacinth, palms, fence) are painted at their projected points in depth order.
def _vn(x, z, seed=0):
    x = np.asarray(x, np.float32); z = np.asarray(z, np.float32)
    xi, zi = np.floor(x), np.floor(z); fx, fz = x - xi, z - zi
    def h(i, j):
        v = np.sin(i * 127.1 + j * 311.7 + seed * 74.7) * 43758.5453
        return v - np.floor(v)
    ux = fx * fx * (3 - 2 * fx); uz = fz * fz * (3 - 2 * fz)
    a = h(xi, zi); b = h(xi + 1, zi); c = h(xi, zi + 1); d = h(xi + 1, zi + 1)
    return (a + (b - a) * ux) * (1 - uz) + (c + (d - c) * ux) * uz

YARD = .6; SLOPE = .22; FAR_Z = -42.0; FOREST_Z = 26.0
SITE_X = dict(old=0.0, forest=-300.0, new=300.0)
def _edge(x): return .25 * np.sin(np.asarray(x, np.float64) * .21 + .7) + .1 * np.sin(np.asarray(x, np.float64) * .83)
def ground_y(x, z):
    return float(np.clip(SLOPE * (z - float(_edge(x))), -1, YARD))
ROCK_OLD = v3(0.0, 0.0, 1.25); ROCK_OLD[1] = ground_y(0.0, 1.25)
ROCK_NEW = v3(300.0, 0.0, 1.35); ROCK_NEW[1] = ground_y(300.0, 1.35)
ROCK_W, ROCK_H = 2.3, 1.2                         # metres: the flat top at about ground + ROCK_H
ROCK_TOP = ROCK_OLD + v3(0, ROCK_H * .98, 0)
NEW_TOP = ROCK_NEW + v3(0, ROCK_H * .95, 0)
LOG_OLD = (v3(-2.6, YARD + .38, 4.6), v3(2.8, YARD + .38, 4.9))       # the roost log, ends
LOG_NEW = (v3(297.2, YARD + .38, 4.4), v3(302.4, YARD + .38, 4.8))
HOUSE_OLD = v3(-1.2, YARD, 8.6); HOUSE_NEW = v3(301.8, YARD, 8.0)
RIVER_SUN = {   # tod: sun / moon (world dir TO it, None = behind the target), colour, k, sky (top, mid, horizon), ambient, haze, night, obj tint
    "golden":       dict(col="#ffcf8a", k=1.0, sky=("#7d9ab8", "#f0c890", "#ffe2a8"), amb="#8a8aa8", haze="#ffd8a0", night=0, tint=(1, 1, 1)),
    "golden_shade": dict(col="#ffcf8a", k=.9, sky=("#7d9ab8", "#f0c890", "#ffe2a8"), amb="#7a86a8", haze="#f4d0a4", night=0, tint=(.86, .9, 1.0)),
    "timelapse":    dict(col="#ffcf8a", k=1.0, sky=("#7d9ab8", "#f0c890", "#ffe2a8"), amb="#8a8aa8", haze="#ffd8a0", night=0, tint=(1, 1, 1)),
    "morning":      dict(col="#fff0d0", k=.85, sky=("#8ab0d0", "#d8e4e8", "#f4ead8"), amb="#9aa8c0", haze="#e8ecec", night=0, tint=(.96, .98, 1.0)),
    "dawn":         dict(col="#f4c0b0", k=.7, sky=("#7a88a8", "#c8a8b0", "#f0c8b0"), amb="#8a92b0", haze="#d8c0c4", night=0, tint=(.82, .82, .92)),
    "dawn_warm":    dict(col="#ffb898", k=.85, sky=("#8a8cb0", "#e0a8a8", "#ffd0b0"), amb="#9a94b4", haze="#f0c8c0", night=0, tint=(.95, .88, .9)),
    "overcast":     dict(col="#e8e8e0", k=.55, sky=("#9aa2aa", "#b8bcb8", "#d0d0c8"), amb="#a0a8b0", haze="#c8ccc8", night=0, tint=(.86, .88, .9)),
    "dusk":         dict(col="#ff9a50", k=.95, sky=("#4a4a7a", "#c86a5a", "#ffb070"), amb="#7a6a90", haze="#f0a070", night=0, tint=(.92, .8, .78)),
    "late_dusk":    dict(col="#d07a6a", k=.6, sky=("#2a2e58", "#6a4a7a", "#c07a70"), amb="#5a5a80", haze="#a07088", night=.4, tint=(.6, .58, .72)),
    "bluehour":     dict(col="#c8d8f0", k=.55, sky=("#1e2a50", "#3a4a78", "#a8b8cc"), amb="#5a6a90", haze="#8a9ab8", night=.6, tint=(.5, .56, .74)),
    "night":        dict(col="#d8e4f4", k=.6, sky=("#141a30", "#1e2a44", "#3a4a6a"), amb="#3a4a70", haze="#5a6a90", night=1, tint=(.48, .5, .62)),
    "moon":         dict(col="#e0eaf8", k=.7, sky=("#141a32", "#22304e", "#46587a"), amb="#3e4e78", haze="#62749a", night=1, tint=(.52, .55, .68)),
    "forest":       dict(col="#d8e8c8", k=.6, sky=("#6a8a70", "#a8c0a0", "#c8d8b8"), amb="#5a7a60", haze="#a0b898", night=0, tint=(.7, .8, .7)),
}

def _site_of(x): return min(SITE_X, key=lambda k: abs(SITE_X[k] - x))

class RiverWorld(_Layout):
    """THE RIVER WORLD as ONE 3D layout (sites 'old', 'forest', 'new'; see the module notes). RiverWorld.cam(name) -> Cam for
    RIVER_CAMS (cx, cy, zoom optional); RiverWorld.cam_at(eye, target, f, cx, cy, roll, sun). RiverWorld().render(cam, tod='golden',
    sun=None, sun_k=1.0, props=True, rock=True, house=True, log=True, letters='none', pile=0, new_pile=0, golden=False, daisies=True,
    flock=0, flock_pose='sleep', front_depth=None, stars=True, moon=True, phase=0.0) -> dict(img (H, W, 3 float), occl, depth, mat
    (1 water, 2 sand, 3 yard, 4 far shore, 5 forest, 0 sky), pts (named screen points: rock_top, rock, hollow, log_l, log_r, house,
    new_top, ...), L (light-pass dict), cam, sun_xy, horizon, front (rgb, a: props nearer than front_depth), water_mask, S, tint, rock
    (the rock's anchors in screen px)). World points: ROCK_OLD, ROCK_TOP, ROCK_NEW, NEW_TOP, LOG_OLD, LOG_NEW, HOUSE_OLD, HOUSE_NEW.
    The rock is drawn 'back' (pile, hollow) from the river side and 'front' (HERO, daisies) from the flock side."""
    _RT = ROCK_TOP; _NT = NEW_TOP
    CAMS = {  # name: (eye, target, f)  -- the frozen lenses: RESCUE_LOW, R_CAM, NR_CAM
        "WATERLINE":   ((-.35, .16, -5.2), (-.1, .55, 0.0), 1000.0),
        "RESCUE_LOW":  ((2.6, .95, -.6), (-3.2, .75, 3.6), 900.0),
        "EYE_CLOSE":   ((1.1, .62, -.9), (-1.2, .9, 2.6), 1000.0),
        "SETDOWN":     ((2.6, 2.6, -1.4), (-.4, .6, 2.6), 900.0),
        "SURF_LOW":    ((3.4, .5, -.2), (-1.0, 1.0, 3.0), 820.0),
        "HERO_MUD":    ((.6, .9, 4.6), (0.0, 1.0, 1.25), 950.0),
        "LOG_SIDE":    ((3.8, YARD + .5, 5.0), (-2.0, YARD + .6, 4.4), 900.0),
        "R_CAM":       ((.25, .45, -1.45), (.05, 1.3, 3.4), 1060.0),
        "LOG_OTS":     ((.4, YARD + .62, 4.9), (.0, 1.5, 1.3), 900.0),
        "ROCK_CLOSE":  ((-1.25, 1.55, .15), (.1, 1.65, 1.2), 1000.0),
        "LOG_HIGH":    ((1.8, 4.2, 7.6), (.0, YARD + .3, 4.6), 900.0),
        "LOG_END":     ((3.4, YARD + .42, 5.0), (.0, YARD + .5, 4.7), 1000.0),
        "FROG_EDGE":   ((1.2, .25, -1.6), (-.2, .7, 2.0), 900.0),
        "DOT_TURN":    ((1.6, YARD + .35, 7.0), (-.6, YARD + .5, 3.0), 900.0),
        "FLOCK_HIGH":  ((.6, 5.2, 8.6), (-.2, YARD, 3.6), 850.0),
        "SPLASH_OTS":  ((.6, .9, 3.2), (-.8, .2, -2.2), 900.0),
        "LAST_LOG":    ((3.4, YARD + .4, 4.95), (-2.6, YARD + .5, 4.5), 1000.0),
        "GOLDIE_LOW":  ((1.4, YARD + .3, 5.6), (.4, YARD + .7, 4.7), 1000.0),
        "GOLDIE_OTS":  ((.6, YARD + .55, 4.9), (.0, 1.7, 1.3), 1000.0),
        "GOLDIE_CLOSE": ((.6, YARD + .5, 3.7), (.6, YARD + .5, 4.8), 1000.0),
        "KILL_LOW":    ((1.6, 1.5, .55), (-.1, 1.45, 1.35), 1000.0),
        "PILE_CLOSE":  ((-.4, 1.6, -.2), (-.45, .0, .95), 1000.0),
        "FERN_LOW":    ((-300.0, .25, 9.0), (-300.6, .6, 14.0), 900.0),
        "ROOTS_HIGH":  ((-301.5, 5.0, 10.0), (-300.0, .4, 13.0), 850.0),
        "NEW_ARRIVE":  ((302.6, 1.1, -1.2), (300.0, 1.0, 2.5), 900.0),
        "SCAN":        ((301.4, 1.7, .2), (300.0, 1.7, 1.6), 1000.0),
        "STILL_LOW":   ((301.6, .55, -.4), (300.0, 1.2, 1.6), 950.0),
        "ROOST_FOOT":  ((302.0, 4.6, 4.0), (300.0, .6, 1.6), 900.0),
        "MOON_GUARD":  ((301.2, .4, -.6), (300.0, 1.9, 1.6), 950.0),
        "NR_CAM":      ((300.25, .45, -1.45), (300.05, 1.3, 3.4), 1060.0),
        "GATE":        ((303.2, YARD + .8, 5.2), (301.8, YARD + .7, 8.0), 950.0),
        "REFLECT":     ((300.9, .3, -2.0), (298.8, .1, .2), 1000.0),
        "REEDS_RUN":   ((298.2, .25, -.6), (300.0, .5, 1.6), 900.0),
        "CHIN_TUCK":   ((300.9, 1.2, .1), (300.0, 1.45, 1.4), 1000.0),
        "NR_CAM_WIDE": ((300.3, .38, -3.4), (300.0, 1.05, 1.6), 1000.0),
        "NR_CAM_PUSH": ((300.3, .42, -2.7), (300.0, 1.15, 1.6), 1000.0),
        "LENS_TURN":   ((299.2, 1.72, .05), (300.1, 1.75, 1.35), 1000.0),
    }
    del _RT, _NT
    TOD = RIVER_TOD

    @staticmethod
    def cam(name, cx=540.0, cy=960.0, zoom=1.0):
        c = RiverWorld.CAMS[name]
        cm = Cam(c[0], c[1], f=c[2] * zoom, cx=cx, cy=cy); cm.name = name; cm.sun = None; return cm

    @staticmethod
    def cam_at(eye, target, f=1000.0, cx=540.0, cy=960.0, roll=0.0, up=(0, 1, 0), sun=None):
        cm = Cam(eye, target, up=up, f=f, cx=cx, cy=cy, roll=roll); cm.name = "custom"; cm.sun = sun; return cm

    @staticmethod
    def pt(cam, P): return cam.pt(P) if cam.depth(P) > .02 else (-9999.0, -9999.0)

    @staticmethod
    def tint(tod):
        """the multiply colour for figures painted in this light state (nights: blue, never black)"""
        return RIVER_SUN[tod]["tint"]

    def _sky(self, d, S, stars=True):
        el = np.clip(d[..., 1], -.2, 1)
        top, mid, hor = (np.array(D.C(c), np.float32) for c in S["sky"])
        t = np.clip(el / .5, 0, 1)[..., None]
        col = hor * (1 - np.clip(t * 2.4, 0, 1)) + mid * np.clip(t * 2.4, 0, 1)
        col = col * (1 - np.clip((t - .4) * 1.7, 0, 1)) + top * np.clip((t - .4) * 1.7, 0, 1)
        sd = unit(v3(*S["sun"])).astype(np.float32)
        cs = np.clip(d[..., 0] * sd[0] + d[..., 1] * sd[1] + d[..., 2] * sd[2], -1, 1)
        halo = (np.exp((cs - 1) * 9) * .5 + np.exp((cs - 1) * 70) * .6)[..., None] * (1 - .55 * S["night"])
        col = col + np.array(D.C(S["col"]), np.float32) * halo * S["k"]
        return col

    def render(self, cam, tod="golden", sun=None, sun_k=1.0, props=True, rock=True, house=True, log=True, letters="none", pile=0, new_pile=0,
               golden=False, daisies=True, flock=0, flock_pose="sleep", front_depth=None, stars=True, moon=True, phase=0.0, blood_spots=None,
               reeds=True, glint=0.0, rock_view=None, extra=None, sky_clouds=True):
        S = dict(RIVER_SUN[tod])
        sv = sun or getattr(cam, "sun", None)
        if sv is None:      # the source BEHIND the subject, off-axis, lifted
            fh = unit(v3(cam.fwd[0], 0, cam.fwd[2])); fh = rotv(fh, v3(0, 1, 0), 16)
            sv = tuple(fh * .97 + v3(0, .24 if S["night"] < .5 else .3, 0))
        S["sun"] = sv; S["k"] *= sun_k
        if tod == "timelapse": S["k"] = 1.0 - .5 * math.sin(math.pi * phase)
        site = _site_of(cam.e[0]); sx0 = SITE_X[site]
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        dx = (xx - cam.cx) / cam.f; dy = -(yy - cam.cy) / cam.f
        d = cam.fwd.astype(np.float32)[None, None, :] + cam.r.astype(np.float32)[None, None, :] * dx[..., None] + cam.u.astype(np.float32)[None, None, :] * dy[..., None]
        d /= np.linalg.norm(d, axis=2, keepdims=True)
        e = cam.e.astype(np.float32)
        INF = np.float32(1e9)
        best = np.full((H, W), INF, np.float32); mat = np.zeros((H, W), np.int8)
        def take(t, ok, mid):
            ok = ok & (t > 1e-3) & (t < best); best[ok] = t[ok]; mat[ok] = mid
        forest = site == "forest"
        with np.errstate(divide="ignore", invalid="ignore"):
            if not forest:
                t = -e[1] / d[..., 1]; P = e + d * t[..., None]
                take(t, (P[..., 2] < _edge(P[..., 0])) & (P[..., 2] > FAR_Z) & (e[1] > 0), 1)
                ze = np.full((H, W), float(_edge(e[0])), np.float32)
                for _ in range(3):
                    den = SLOPE * d[..., 2] - d[..., 1]
                    t = (SLOPE * ze - SLOPE * e[2] + e[1]) / den; P = e + d * t[..., None]
                    ze = _edge(P[..., 0]).astype(np.float32)
                take(t, (P[..., 1] >= -.02) & (P[..., 1] <= YARD), 2)
            t = (YARD - e[1]) / d[..., 1]; P = e + d * t[..., None]
            ok = (P[..., 2] > _edge(P[..., 0]) + YARD / SLOPE - .01) if not forest else np.ones((H, W), bool)
            take(t, ok & (P[..., 2] < FOREST_Z) & (e[1] > YARD - .3), 3)
            if not forest:
                t = (.8 - e[1]) / d[..., 1]; P = e + d * t[..., None]
                take(t, (P[..., 2] <= FAR_Z) & (P[..., 2] > FAR_Z - 8) & (e[1] > .8), 4)
                t = (FAR_Z - 2 - e[2]) / d[..., 2]; P = e + d * t[..., None]
                th = 7 + 4 * _vn(P[..., 0] * .12, 0 * P[..., 0], 5) + 2.5 * _vn(P[..., 0] * .5, 0 * P[..., 0], 6)
                take(t, (P[..., 1] < th) & (P[..., 1] > -1) & (d[..., 2] < 0), 4)
            fz = FOREST_Z if not forest else e[2] + 7.0
            t = (fz - e[2]) / d[..., 2]; P = e + d * t[..., None]
            th = 9 + 5 * _vn(P[..., 0] * .15, 0 * P[..., 0], 7) + 3 * _vn(P[..., 0] * .6, 0 * P[..., 0], 8)
            take(t, (P[..., 1] < th) & (P[..., 1] > -1) & (d[..., 2] > 0), 5)
        P = e + d * np.where(best < INF, best, 400)[..., None]
        Px, Py, Pz = P[..., 0], P[..., 1], P[..., 2]
        sd = unit(v3(*S["sun"])).astype(np.float32)
        sun_col = np.array(D.C(S["col"]), np.float32) * S["k"]
        amb = np.array(D.C(S["amb"]), np.float32)
        img = self._sky(d, S).astype(np.float32)
        nk = S["night"]
        n_a = _vn(Px * .9, Pz * .9, 1)
        # ---- sand / mud slope
        m2 = mat == 2
        if m2.any():
            sand = np.array(D.C(PAL["sand"]), np.float32); mud = np.array(D.C(PAL["mud"]), np.float32)
            wet = (1 - D.smoothstep(.03, .2, Py))[..., None]
            alb = sand * (.9 + .14 * n_a[..., None]) * (1 - wet) + mud * .8 * wet
            col = alb * (amb * .6 + sun_col * .55) * 1.1
            img = np.where(m2[..., None], col, img)
        m3 = mat == 3
        if m3.any():
            earth = np.array(D.C("#9a7a56" if not forest else "#3a4a2a"), np.float32)
            alb = earth * (.85 + .2 * n_a[..., None])
            col = alb * (amb * .6 + sun_col * .5) * 1.1
            img = np.where(m3[..., None], col, img)
        wm = mat == 1
        if wm.any():
            rd_ = d.copy(); rd_[..., 1] = np.abs(rd_[..., 1]); rd_ /= np.linalg.norm(rd_, axis=2, keepdims=True)
            refl = self._sky(rd_, S)
            fres = (.2 + .7 * (1 - np.abs(d[..., 1])) ** 5)[..., None]
            body = np.array(D.C(PAL["river_brown"]), np.float32) * (amb * .55 + sun_col * .35)
            col = refl * fres + body * (1 - fres)
            edge_d = _edge(Px) - Pz
            shade = (1 - D.smoothstep(.0, 3.0, edge_d)) * .6
            cool = np.array(D.C(PAL["river_shade"] if nk < .5 else PAL["night_water"]), np.float32)
            col = col * (1 - shade[..., None] * .7) + cool * (shade[..., None] * .7)
            col = col * (1 - .05 * D.smoothstep(4, 30, best)[..., None])
            img = np.where(wm[..., None], col, img)
        for mid_, c_ in ((4, "#4a6a40"), (5, "#2e4a2e")):
            m_ = mat == mid_
            if m_.any():
                tc = np.array(D.C(c_), np.float32) * (.8 + .35 * _vn(Px * .7 + Pz * .7, Py * 1.2, 40 + mid_)[..., None])
                hz = np.array(D.C(S["haze"]), np.float32)
                col = tc * (amb * .7 + sun_col * .25)
                k_h = .5 if mid_ == 4 else .32
                col = col * (1 - k_h) + hz * k_h * (amb * .3 + sun_col * .7) * (1 - .4 * nk)
                img = np.where(m_[..., None], col, img)
        dist = np.clip(best / 55.0, 0, 1)
        hz = np.array(D.C(S["haze"]), np.float32) * (.5 + .5 * S["k"])
        img = np.where((mat > 0)[..., None], img * (1 - .45 * dist[..., None]) + hz * (.45 * dist[..., None]), img)
        edge = cv2.Canny((mat.astype(np.uint8) * 40), 10, 20) > 0
        edge = cv2.GaussianBlur(cv2.dilate(edge.astype(np.uint8), np.ones((2, 2), np.uint8)).astype(np.float32), (0, 0), .8) * .45
        edge *= (best < 30).astype(np.float32)
        img = img * (1 - edge[..., None]) + np.array(INK_W, np.float32) * edge[..., None]
        depth = np.where(best < INF, best, 1e4).astype(np.float32)
        sky_mask = (mat == 0).astype(np.float32)
        sxy = cam.pt(cam.e + sd * 100) if (sd @ cam.fwd) > 0 else (-9999.0, -9999.0)
        # ---- drawn detail on the flat fields: sky (clouds, stars, the moon), water (ripple strokes), sand (strokes, pebbles, prints)
        det = Plane(); det.rgb[:] = img; det.a[:] = 1
        Lc = cam.light(sd); rdc = (Lc[0], Lc[1])
        self._sky_detail(det, cam, S, sxy, sky_mask, stars, moon, sky_clouds)
        self._ground_detail(det, cam, S, mat, best, P)
        img = det.rgb.copy()
        # ---- props, painter's order
        back, front = Plane(), Plane()
        fd = front_depth if front_depth is not None else -1.0
        objs = self._objects(cam, site, rock, house, log, reeds, props)
        objs.sort(key=lambda o: -o[0])
        rock_anch = None; tint = np.array(S["tint"], np.float32)
        for dep, kind, arg in objs:
            pl = front if (0 < dep < fd) else back
            r = self._draw(pl, cam, kind, arg, S, Lc, rdc, dict(letters=letters, pile=pile, new_pile=new_pile, golden=golden, daisies=daisies,
                                                                  blood_spots=blood_spots, glint=glint, rock_view=rock_view))
            if kind in ("rock_old", "rock_new") and r is not None: rock_anch = r
        for pl in (back, front):
            pl.rgb *= tint[None, None, :]
        if extra is not None: extra(back, cam, S)
        img = D.compose([(back, {})], base=img)
        occl = np.clip(1 - cv2.GaussianBlur(sky_mask, (0, 0), 3), 0, 1)
        occl = np.clip(np.maximum(occl, back.a), 0, 1)
        hz_y = cam.pt(cam.e + unit(v3(cam.fwd[0], 0, cam.fwd[2])) * 300)[1]
        pts = {}
        for nm, P_ in (("rock", ROCK_OLD), ("rock_top", ROCK_TOP), ("new_rock", ROCK_NEW), ("new_top", NEW_TOP), ("log_l", LOG_OLD[0]), ("log_r", LOG_OLD[1]),
                       ("new_log_l", LOG_NEW[0]), ("new_log_r", LOG_NEW[1]), ("house", HOUSE_OLD), ("new_house", HOUSE_NEW)):
            pts[nm] = self.pt(cam, P_)
        L = dict(core=[], glow=[], haze=[[int(hz_y - 260), int(hz_y + 140), tuple(np.array(D.C(S["haze"]), float)), .16]], vig=.16)
        sx, sy = sxy
        if -300 < sx < W + 300 and -300 < sy < H + 300:
            gk = (.45 if nk < .5 else .32) * S["k"]
            L["glow"].append((sx, sy, 620 if nk < .5 else 520, tuple(np.array(D.C(S["col"]), float)), gk))
            L["core"].append((sx, sy, 110 if nk < .5 else 70, (1.0, .95, .8) if nk < .5 else (.9, .95, 1.0), .7 * S["k"]))
            L["rays"] = dict(src=(sx, sy), mask=sky_mask * (1 - back.a), k=.3 * S["k"] * (1 - .5 * nk), length=.6,
                             tint=(1, .82, .55) if nk < .5 else (.75, .85, 1.0))
        return dict(img=np.clip(img, 0, 1.5).astype(np.float32), occl=occl.astype(np.float32), depth=depth, pts=pts, L=L, cam=cam,
                    sun_xy=(float(sx), float(sy)), horizon=float(hz_y), front=(front.rgb, front.a), sky_mask=sky_mask, water_mask=wm.astype(np.float32),
                    mat=mat, light=Lc, rim_dir=rdc, sun=tuple(float(v) for v in sd), S=S, tint=tuple(float(v) for v in tint), rock=rock_anch)

    # ---------------------------------------------------------------- drawn detail
    def _sky_detail(self, pl, cam, S, sxy, sky_mask, stars, moon, clouds):
        if sky_mask.sum() < 50: return
        ys, xs = np.nonzero(sky_mask > .5)
        y_lo = int(ys.max()); rr = np.random.default_rng(int(abs(cam.e[0] * 13 + cam.e[2] * 7)) % 1000)
        nk = S["night"]
        if clouds:      # long soft cloud streaks (drawn shapes), lit on the side toward the source
            top, mid, hor = S["sky"]
            for j in range(7):
                cy = rr.uniform(max(0, y_lo - 900), y_lo - 40); cx = rr.uniform(-100, W + 100)
                w_ = rr.uniform(260, 620); h_ = rr.uniform(22, 50)
                lit = mix(S["col"], "#ffffff", .3) if nk < .5 else mix(S["col"], "#8a9ac0", .4)
                base = mix(mid, top, .3) if nk < .5 else mix(top, mid, .5)
                pl.flat(ellipse(cx, cy, w_, h_), base, alpha=.55, blur=10, clip=sky_mask)
                pl.flat(ellipse(cx + (sxy[0] - cx) * .05, cy - h_ * .35, w_ * .85, h_ * .45), lit, alpha=.35 + .2 * (1 - nk), blur=6, clip=sky_mask)
        if nk > .3 and stars:
            for j in range(int(140 * nk)):
                x_, y_ = rr.uniform(0, W), rr.uniform(0, max(10, y_lo - 60))
                r_ = rr.uniform(1.2, 3.2) if j % 9 else rr.uniform(3.5, 5)
                pl.flat(ellipse(x_, y_, r_, r_), "#f2f4ff", alpha=rr.uniform(.45, .95) * nk, clip=sky_mask)
                if r_ > 3.4:
                    pl.stroke([(x_ - r_ * 2.6, y_), (x_ + r_ * 2.6, y_)], 1.6, 1.6, "#e8eeff", alpha=.6 * nk, clip=sky_mask)
                    pl.stroke([(x_, y_ - r_ * 2.6), (x_, y_ + r_ * 2.6)], 1.6, 1.6, "#e8eeff", alpha=.6 * nk, clip=sky_mask)
        if nk > .3 and moon and -200 < sxy[0] < W + 200 and -200 < sxy[1] < H + 200:
            mx, my = sxy
            for rk, a_ in ((260, .12), (160, .2), (95, .35)):
                pl.flat(ellipse(mx, my, rk, rk), "#9aaccc", alpha=a_ * nk, blur=rk * .35)
            pl.flat(ellipse(mx, my, 58, 58), PAL["moon"])
            for (ox, oy, rk) in ((-14, -10, 12), (16, 8, 9), (-4, 20, 7), (20, -16, 6)):
                pl.flat(ellipse(mx + ox, my + oy, rk, rk), "#c8ccd4", alpha=.7)

    def _ground_detail(self, pl, cam, S, mat, best, P):
        rr = np.random.default_rng(int(abs(cam.e[0] * 31 + cam.e[2] * 17)) % 1000)
        Lk = .5 + .5 * S["k"]
        wm = (mat == 1).astype(np.float32); sm = (mat == 2).astype(np.float32); ym = (mat == 3).astype(np.float32)
        nk = S["night"]
        # water: ripple strokes (lit lines and dark lines), sized by distance
        if wm.sum() > 100:
            for j in range(150):
                y_ = rr.uniform(0, H); x_ = rr.uniform(-50, W + 50)
                yi, xi = int(min(H - 1, max(0, y_))), int(min(W - 1, max(0, x_)))
                if wm[yi, xi] < .5: continue
                dd = best[yi, xi]; ln = min(140, max(10, 260 / max(dd, .5))) * rr.uniform(.5, 1.2)
                th = min(6, max(1.2, 9 / max(dd, .6)))
                lit = j % 3 != 0
                col = mix(S["col"], "#ffffff", .2) if lit else "#1c2622"
                pl.stroke([(x_ - ln, y_ + th * .3), (x_, y_ - th * .4), (x_ + ln * .8, y_ + th * .5)], th, th * .4, col, alpha=(.3 if lit else .18) * (Lk if lit else 1), clip=wm, taper=(.5, .5))
        if sm.sum() > 100 or ym.sum() > 100:
            gm = np.clip(sm + ym, 0, 1)
            for j in range(260):
                y_ = rr.uniform(0, H); x_ = rr.uniform(0, W)
                yi, xi = int(min(H - 1, y_)), int(min(W - 1, x_))
                if gm[yi, xi] < .5: continue
                dd = best[yi, xi]; sc = min(34, max(4, 200 / max(dd, .5)))
                k_ = rr.uniform()
                if k_ < .45:     # sand ripple / scratch strokes
                    pl.stroke([(x_ - sc, y_), (x_, y_ - sc * .08), (x_ + sc, y_ + sc * .05)], max(1.2, sc * .07), max(1, sc * .04), "#5a4632", alpha=.35, clip=gm)
                    pl.stroke([(x_ - sc, y_ - sc * .09), (x_ + sc * .8, y_ - sc * .1)], max(1, sc * .05), max(.8, sc * .03), "#f0dcb0", alpha=.3 * Lk, clip=gm)
                elif k_ < .75:   # pebbles
                    r_ = sc * rr.uniform(.08, .2)
                    pl.flat(ellipse(x_, y_, r_ * 1.4, r_), "#b8aa98" if k_ < .6 else "#7a6e64", alpha=.9, clip=gm)
                    pl.ink(ellipse(x_, y_, r_ * 1.4, r_), max(1, r_ * .2), INK_W, alpha=.5, clip=gm)
                else:            # three-toe hen prints
                    for a in (-30, 0, 30):
                        aa = math.radians(a - 90)
                        pl.stroke([(x_, y_), (x_ + math.cos(aa) * sc * .35, y_ + math.sin(aa) * sc * .18)], max(1, sc * .05), max(.8, sc * .03), "#4a3828", alpha=.45, clip=gm)

    # ---------------------------------------------------------------- props
    def _objects(self, cam, site, rock, house, log, reeds, props):
        out = []
        def add(kind, P, arg=None):
            dz = cam.depth(P)
            if dz > .25: out.append((dz, kind, (np.asarray(P, float), arg)))
        sx = SITE_X[site]
        if site == "forest":
            for i in range(26):
                P = v3(sx - 9 + (i * 3.7) % 18 + .8 * math.sin(i * 2.1), YARD, 10.0 + (i * 5.3) % 14)
                add("tree", P, i)
            for i in range(30):
                add("fern", v3(sx - 6 + (i * 2.9) % 12, YARD, 9.0 + (i * 1.7) % 8), i)
            return out
        if rock: add("rock_old" if site == "old" else "rock_new", ROCK_OLD if site == "old" else ROCK_NEW)
        if log:
            L0, L1 = (LOG_OLD if site == "old" else LOG_NEW)
            add("log", (L0 + L1) / 2, (L0, L1))
        if house: add("house", HOUSE_OLD if site == "old" else HOUSE_NEW, site)
        if not props: return out
        for i, (bx, bz) in enumerate(((-6.5, 6.5), (5.4, 7.5), (8.5, 3.2), (-9.5, 2.6), (12.0, 9.0), (-13.0, 8.0))):
            add("bamboo", v3(sx + bx, ground_y(sx + bx, bz), bz), i)
        add("banana", v3(sx + 3.6, YARD, 10.5), 0); add("palm", v3(sx - 5.5, YARD, 13.0), 0); add("palm", v3(sx + 9.0, YARD, 15.0), 1)
        add("fence", v3(sx - 1.0, YARD, 11.2), (sx - 7.0, sx + 5.0))
        if reeds:
            for i, rx_ in enumerate(np.arange(-14.0, 15.0, 1.6)):
                if abs(rx_) < 1.4: continue
                P0 = v3(sx + rx_ + .35 * math.sin(i * 2.3), 0, float(_edge(sx + rx_)) - .1 - .4 * ((i * 7) % 3) / 2)
                if cam.depth(P0) > 2.2: add("reeds", P0, i)
            for i in range(16):
                x_ = -12 + 1.6 * i + .7 * math.sin(i * 3.1)
                P0 = v3(sx + x_, 0, float(_edge(sx + x_)) - 1.6 - 2.4 * ((i * 5) % 4) / 3)
                if cam.depth(P0) > 2.6: add("hyacinth", P0, i)
        return out

    def _draw(self, pl, cam, kind, arg, S, Lc, rdc, o):
        P, a = arg
        x, y = cam.pt(P); ppm = cam.f / max(cam.depth(P), .05)
        ink = max(1.5, min(8, ppm * .012))
        if kind in ("rock_old", "rock_new"):
            view = o.get("rock_view") or ("back" if cam.e[2] < P[2] else "front")
            new = kind == "rock_new"
            return rock(pl, "new" if new else "old", Lc, rdc, letters=o["letters"], daisies=o["daisies"], pile=(o["new_pile"] if new else o["pile"]),
                        x=x, y=y, w=ROCK_W * ppm, view=view, golden=o["golden"] and not new, glint=o["glint"], blood_spots=o["blood_spots"], ink=ink)
        if kind == "log": return _log(pl, cam, a[0], a[1], Lc, rdc, ink)
        if kind == "house": return _house(pl, x, y, ppm, Lc, rdc, ink, new=(a == "new"))
        if kind == "bamboo": return _bamboo(pl, x, y, ppm, Lc, rdc, ink, a)
        if kind == "banana": return _banana(pl, x, y, ppm, Lc, rdc, ink)
        if kind == "palm": return _palm(pl, x, y, ppm, Lc, rdc, ink, a)
        if kind == "fence": return _fence(pl, cam, a, P[2], Lc, rdc, ink)
        if kind == "reeds": return _reeds(pl, x, y, ppm, Lc, rdc, ink, a)
        if kind == "hyacinth": return _hyacinth(pl, x, y, ppm, Lc, rdc, ink, a)
        if kind == "tree": return _tree(pl, x, y, ppm, Lc, rdc, ink, a)
        if kind == "fern": return _fern(pl, x, y, ppm, Lc, rdc, ink, a)

def _log(pl, cam, A, B, L, rd, ink):
    a, b = cam.pt(A), cam.pt(B); ra, rb = cam.rad(A, .2), cam.rad(B, .2)
    if cam.depth(A) < .3 or cam.depth(B) < .3: return
    q = np.concatenate([_circ(a[0], a[1], ra), _circ(b[0], b[1], rb)])
    m = form(pl, hull(q), "#6a5038", light=L, shade="#2e2218", core=.12, rim=RIM, rim_dir=rd, rim_px=3, ink=ink, ink_col=INK_W, R=(ra + rb) / 2).full()
    for j in range(4):
        t0 = j * .23 + .05
        p0 = (a[0] + (b[0] - a[0]) * t0, a[1] + (b[1] - a[1]) * t0 - (ra * .3)); p1 = (a[0] + (b[0] - a[0]) * (t0 + .15), a[1] + (b[1] - a[1]) * (t0 + .15) - ra * .25)
        pl.stroke([p0, p1], ink * .8, ink * .5, "#2e2218", alpha=.6, clip=m)
    for E, r_ in ((A, ra), (B, rb)):     # the stumps under it
        ex, ey = cam.pt(E + v3(0, -.38, 0)); top = cam.pt(E)
        form(pl, poly([(ex - r_ * .5, top[1]), (ex + r_ * .5, top[1]), (ex + r_ * .55, ey), (ex - r_ * .55, ey)]), "#5a4430", light=L, shade="#241a12", core=.1, rim=RIM, rim_dir=rd, rim_px=2, ink=ink, ink_col=INK_W, R=r_)

def _house(pl, x, y, ppm, L, rd, ink, new=False):
    """the bamboo-and-thatch hen house on short stilts with a plank ramp (and the new one's woven gate)"""
    w = 5.2 * ppm; h = 2.0 * ppm; st = .7 * ppm
    x0, x1 = x - w / 2, x + w / 2; fy = y - st
    for j in range(6):
        sx_ = x0 + w * (.05 + .18 * j)
        form(pl, poly([(sx_ - ppm * .06, fy), (sx_ + ppm * .06, fy), (sx_ + ppm * .07, y), (sx_ - ppm * .07, y)]), PAL["stilt_wood"], light=L, shade="#2e2018", core=.1, ink=ink, ink_col=INK_W, R=ppm * .06)
    wall = poly([(x0, fy), (x1, fy), (x1, fy - h), (x0, fy - h)])
    wm = form(pl, wall, "#b8a060", light=L, shade="#5a4a28", core=.1, rim=RIM, rim_dir=rd, rim_px=2, ink=ink, ink_col=INK_W, R=w * .3).full()
    for j in range(int(w / max(4, ppm * .16))):
        xx = x0 + j * ppm * .16
        pl.stroke([(xx, fy - h), (xx, fy)], max(1, ink * .6), max(1, ink * .6), "#6a5a32", alpha=.55, clip=wm, taper=(0, 0))
    for j in range(3):
        yy = fy - h * (.25 + .3 * j)
        pl.stroke([(x0, yy), (x1, yy)], ink * 1.6, ink * 1.6, "#8a7440", alpha=.9, clip=wm, taper=(0, 0))
    door = poly([(x - w * .12, fy), (x + w * .1, fy), (x + w * .1, fy - h * .7), (x - w * .12, fy - h * .7)])
    pl.flat(door, "#1e1610"); pl.ink(door, ink, INK_W)
    roof = poly([(x0 - w * .1, fy - h * .95), (x - w * .05, fy - h * 2.0), (x + w * .1, fy - h * 2.05), (x1 + w * .1, fy - h * .95)])
    rm = form(pl, roof, PAL["thatch"], light=L, shade="#5a4422", core=.12, rim=RIM, rim_dir=rd, rim_px=3, ink=ink, ink_col=INK_W, R=w * .3).full()
    for j in range(40):
        t = j / 40.0; xx = x0 - w * .1 + (w * 1.2) * t
        pl.stroke([(xx, fy - h * .95), (xx + (x - xx) * .25, fy - h * 1.35)], max(1, ink * .7), max(1, ink * .4), "#6a5228" if j % 2 else "#d8c080", alpha=.6, clip=rm)
    ramp = poly([(x + w * .02, fy + ppm * .02), (x - w * .1, fy), (x - w * .3, y + ppm * .1), (x - w * .14, y + ppm * .14)])
    form(pl, ramp, "#8a6a44", light=L, shade="#3a2a1a", core=.1, ink=ink, ink_col=INK_W, R=ppm * .3)
    for j in range(4):
        t = (j + 1) / 5
        pl.stroke([(x + w * .02 + (-w * .16) * t, fy + (y - fy) * t), (x - w * .1 + (-w * .2) * t, fy + (y - fy) * t)], ink * .8, ink * .8, "#3a2a1a", taper=(0, 0))
    if new:
        gate(pl, x + w * .1, fy, h * .7, 0.0, L, rd, ink=ink)

def _bamboo(pl, x, y, ppm, L, rd, ink, seed):
    rr = np.random.default_rng(50 + seed)
    for j in range(9):
        bx = x + rr.uniform(-1, 1) * ppm * .8; hgt = ppm * rr.uniform(5, 9); lean = rr.uniform(-.25, .25)
        top = (bx + lean * hgt, y - hgt)
        wd = max(2, ppm * .08)
        pl.stroke([(bx, y), (bx + lean * hgt * .5, y - hgt * .5), top], wd * 1.4, wd * .8, INK_W, taper=(0, .3))
        pl.stroke([(bx, y), (bx + lean * hgt * .5, y - hgt * .5), top], wd, wd * .55, PAL["bamboo"] if j % 3 else "#a8b45a", taper=(0, .3))
        for k in range(1, 7):
            t = k / 7; nx, ny = bx + lean * hgt * t, y - hgt * t
            pl.stroke([(nx - wd * .6, ny), (nx + wd * .6, ny)], max(1, wd * .25), max(1, wd * .25), PAL["bamboo_sh"], taper=(0, 0))
            if k > 2 and rr.uniform() < .7:
                sd_ = rr.choice([-1, 1]); ln = ppm * rr.uniform(.6, 1.1)
                lf = spline([(nx, ny), (nx + sd_ * ln * .5, ny - ln * .12), (nx + sd_ * ln, ny + ln * .1), (nx + sd_ * ln * .5, ny + ln * .04)], t=.8)
                pl.flat(lf, "#6a8a34" if rr.uniform() < .6 else "#8aa448"); pl.ink(lf, max(1, ink * .4), INK_W, alpha=.7)

def _banana(pl, x, y, ppm, L, rd, ink):
    h = 2.6 * ppm
    form(pl, poly([(x - ppm * .12, y), (x + ppm * .12, y), (x + ppm * .08, y - h), (x - ppm * .08, y - h)]), "#7a8a48", light=L, shade="#3a4a22", core=.1, ink=ink, ink_col=INK_W, R=ppm * .1)
    for j, a in enumerate((-150, -115, -70, -35, -95)):
        aa = math.radians(a); ln = ppm * 1.8
        tip = (x + math.cos(aa) * ln, y - h + math.sin(aa) * ln * .6)
        lf = spline([(x, y - h), ((x + tip[0]) / 2, (y - h + tip[1]) / 2 - ppm * .4), tip, ((x + tip[0]) / 2, (y - h + tip[1]) / 2 + ppm * .1)], t=.8)
        form(pl, lf, "#5a8a3a", light=L, shade="#2a4a1e", core=.1, rim=RIM, rim_dir=rd, rim_px=2, ink=ink, ink_col=INK_W, R=ppm * .3)
        pl.stroke([(x, y - h), tip], max(1, ink * .6), max(1, ink * .3), "#a8c070", alpha=.7)

def _palm(pl, x, y, ppm, L, rd, ink, seed):
    h = (8.0 + 2 * seed) * ppm; lean = .12 * (1 if seed else -1)
    top = (x + lean * h, y - h)
    pl.stroke([(x, y), (x + lean * h * .4, y - h * .5), top], ppm * .35, ppm * .22, INK_W, taper=(0, 0))
    pl.stroke([(x, y), (x + lean * h * .4, y - h * .5), top], ppm * .26, ppm * .15, "#8a7458", taper=(0, 0))
    for j in range(9):
        aa = math.radians(-180 + j * 22.5); ln = ppm * 3.0
        tip = (top[0] + math.cos(aa) * ln, top[1] + abs(math.sin(aa)) * ln * .2 + ln * .35)
        mid = (top[0] + math.cos(aa) * ln * .5, top[1] - ppm * .5 * (1 - abs(math.cos(aa))))
        pl.stroke([top, mid, tip], ppm * .3, ppm * .04, INK_W, taper=(0, .8))
        pl.stroke([top, mid, tip], ppm * .22, ppm * .02, "#4a7a34" if j % 2 else "#6a9a44", taper=(0, .8))

def _fence(pl, cam, span, z, L, rd, ink):
    xa, xb = span
    for i, xx in enumerate(np.arange(xa, xb, .5)):
        P0 = v3(xx, YARD, z); P1 = v3(xx, YARD + 1.1, z)
        if cam.depth(P0) < .3: continue
        a, b = cam.pt(P0), cam.pt(P1); w_ = max(1.5, cam.rad(P0, .05))
        pl.stroke([a, b], w_ * 1.5, w_ * 1.5, INK_W, taper=(0, 0)); pl.stroke([a, b], w_, w_, "#a8944a", taper=(0, 0))
    for yy in (.35, .75):
        A, B = v3(xa, YARD + yy, z), v3(xb, YARD + yy, z)
        if cam.depth(A) < .3 or cam.depth(B) < .3: continue
        w_ = max(1.5, cam.rad((A + B) / 2, .04))
        pl.stroke([cam.pt(A), cam.pt(B)], w_ * 1.5, w_ * 1.5, INK_W, taper=(0, 0)); pl.stroke([cam.pt(A), cam.pt(B)], w_, w_, "#c8b060", taper=(0, 0))

def _reeds(pl, x, y, ppm, L, rd, ink, seed):
    rr = np.random.default_rng(80 + seed)
    for j in range(11):
        bx = x + rr.uniform(-.5, .5) * ppm; hgt = ppm * rr.uniform(1.0, 2.0); bend = rr.uniform(-.4, .4) * hgt
        pts = [(bx, y), (bx + bend * .3, y - hgt * .55), (bx + bend, y - hgt)]
        wd = max(1.5, ppm * .035)
        pl.stroke(pts, wd * 1.6, wd * .3, INK_W, taper=(0, .9)); pl.stroke(pts, wd, wd * .2, PAL["reeds"] if j % 3 else "#a8b060", taper=(0, .9))
        if j % 4 == 0:
            pl.flat(ellipse(bx + bend, y - hgt - ppm * .1, wd * 1.2, ppm * .14), "#6a4a2a"); pl.ink(ellipse(bx + bend, y - hgt - ppm * .1, wd * 1.2, ppm * .14), max(1, ink * .5), INK_W)
    pl.stroke([(x - ppm * .6, y), (x + ppm * .6, y)], max(1.5, ppm * .02), max(1, ppm * .015), "#e0ecf0", alpha=.45)

def _hyacinth(pl, x, y, ppm, L, rd, ink, seed):
    rr = np.random.default_rng(120 + seed)
    for j in range(9):
        lx = x + rr.uniform(-.7, .7) * ppm; ly = y + rr.uniform(-.12, .12) * ppm
        r_ = ppm * rr.uniform(.09, .15)
        lf = ellipse(lx, ly - r_ * .5, r_, r_ * .8, rot=rr.uniform(-30, 30))
        form(pl, lf, mix(PAL["hyacinth"], "#9ac060", .25), light=L, shade="#2a4a24", core=.1, rim=RIM, rim_dir=rd, rim_px=2, ink=max(1, ink * .7), ink_col=INK_W, R=r_)
        pl.stroke([(lx - r_ * .5, ly - r_ * .5), (lx + r_ * .3, ly - r_ * .7)], max(1, r_ * .1), max(1, r_ * .05), "#c8e090", alpha=.7)
    if seed % 2 == 0:
        fx, fy = x + rr.uniform(-.2, .2) * ppm, y - ppm * .5
        for k in range(5):
            pr_ = ppm * .07
            pl.flat(ellipse(fx + (k % 2) * pr_ * 1.2 - pr_ * .6, fy - k * pr_ * .9, pr_, pr_ * .8), PAL["hyacinth_flower"])
            pl.ink(ellipse(fx + (k % 2) * pr_ * 1.2 - pr_ * .6, fy - k * pr_ * .9, pr_, pr_ * .8), max(1, ink * .4), INK_W, alpha=.7)

def _tree(pl, x, y, ppm, L, rd, ink, seed):
    rr = np.random.default_rng(200 + seed); w_ = ppm * rr.uniform(.4, .8); h = ppm * 14
    tr = poly([(x - w_, y), (x - w_ * .6, y - h), (x + w_ * .6, y - h), (x + w_, y)])
    m = form(pl, tr, "#5a4a3a", light=L, shade="#1e1a16", core=.12, rim=RIM, rim_dir=rd, rim_px=3, ink=ink, ink_col=INK_W, R=w_).full()
    for j in range(6):
        xx = x + rr.uniform(-.8, .8) * w_
        pl.stroke([(xx, y - h * .9), (xx + rr.uniform(-10, 10), y - h * .1)], ink, ink * .5, "#2a2018", alpha=.6, clip=m)
    for j in range(5):   # the fig's hanging aerial roots / buttress roots
        a = rr.uniform(-1, 1)
        pl.stroke([(x + a * w_ * .6, y - ppm * 1.5), (x + a * w_ * 1.6, y - ppm * .5), (x + a * w_ * 2.6, y)], max(2, w_ * .25), max(1, w_ * .12), "#4a3e30", taper=(0, .5))

def _fern(pl, x, y, ppm, L, rd, ink, seed):
    rr = np.random.default_rng(300 + seed)
    for j in range(7):
        aa = math.radians(-160 + j * 23 + rr.uniform(-8, 8)); ln = ppm * rr.uniform(.7, 1.2)
        tip = (x + math.cos(aa) * ln, y + math.sin(aa) * ln * .8)
        mid = (x + math.cos(aa) * ln * .5, y + math.sin(aa) * ln * .5 - ppm * .1)
        pl.stroke([(x, y), mid, tip], ppm * .12, ppm * .02, INK_W, taper=(0, .8)); pl.stroke([(x, y), mid, tip], ppm * .08, ppm * .01, PAL["fern"], taper=(0, .8))

RESCUE_POSE = dict(x=470.0, y=720.0, s=400.0, yaw=35.0, pitch=4.0, pose='rescue_pose', face='public', wet=1.0)

# ---------------------------------------------------------------- the designed back row of R_CAM / NR_CAM (friends lesson: from a low lens
# the bank top hides the yard, so the roost log, its row of hens and the hen house are placed in SCREEN space on a designed line above
# the rock, drawn into the plate behind the rock and the lizard)
ROW_SLOTS = 12
DESIGN = {
    "R_CAM":  dict(house=(860, 700, 70.0, False), log=((-40.0, 708.0), (780.0, 676.0), 20.0), hen_s=118.0),
    "NR_CAM": dict(house=(860, 700, 70.0, True), log=((-40.0, 708.0), (780.0, 676.0), 20.0), hen_s=118.0),
}
def log_row(p, a, b, r, slots, pose="look", L=(-.4, -.5, .75), rd=(1, -.3), hen_s=70.0, look_at=(560, 760), tint=None):
    """the roost log as a screen-space tube from a to b (radius r) with its row of hens: slots = ROW_SLOTS entries, each a hen kind or
    None (a gap); pose 'look' (awake, facing the lens and the rock) | 'asleep' (heads tucked) | 'river' (all facing away from the rock,
    toward the river and the lens: 50)"""
    q = np.concatenate([_circ(a[0], a[1], r), _circ(b[0], b[1], r)])
    form(p, hull(q), "#6a5038", light=L, shade="#2e2218", core=.12, rim=RIM, rim_dir=rd, rim_px=3, ink=3, ink_col=INK_W, R=r)
    for j in range(len(slots)):
        k = slots[j]
        if not k: continue
        t = (j + .5) / len(slots)
        x = a[0] + (b[0] - a[0]) * t; y = a[1] + (b[1] - a[1]) * t - r * .2
        s_ = hen_s * (1 - .25 * t)
        y_ = y - s_ * .28
        if pose == "asleep":
            hen(k, p, x, y_, s_, -70 if j % 2 else 70, 0, L, rd, pose="roost", face="sleep", simple=False)
        else:
            lk = (float(np.clip((look_at[0] - x) / 400, -1, 1)), float(np.clip((look_at[1] - y) / 400, -1, 1)))
            hen(k, p, x, y_, s_, 25 if x < look_at[0] else -25, 0, L, rd, pose="roost", face="calm", look=lk, simple=False)

def _design_draw(pl, name, S, Lc, rdc, row, row_pose):
    dz = DESIGN.get(name)
    if not dz: return
    hx, hy, ppm, new = dz["house"]
    _house(pl, hx, hy, ppm, Lc, rdc, 2.5, new=new)
    (a, b, r) = dz["log"]
    if row is not None:
        log_row(pl, a, b, r, row, row_pose, Lc, rdc, hen_s=dz["hen_s"])
_RW_render0 = RiverWorld.render
def _rw_render(self, cam, tod="golden", row=None, row_pose="look", **kw):
    """render() + the designed back row on R_CAM / NR_CAM (row = ROW_SLOTS hen kinds or None; None = no log row drawn)"""
    nm = getattr(cam, "name", "")
    if nm in DESIGN: kw.setdefault("house", False); kw.setdefault("log", False)
    if nm in DESIGN and row is not None:
        ex0 = kw.pop("extra", None)
        def extra(pl, cam_, S):
            Lc = cam_.light(unit(v3(*S["sun"]))); rdc = (Lc[0], Lc[1])
            tmp = Plane(); _design_draw(tmp, nm, S, Lc, rdc, row, row_pose)
            tmp.rgb *= np.array(S["tint"], np.float32)[None, None, :]
            # behind everything already painted on the back plane (the rock): under it
            a_ = pl.a[..., None]
            pl.rgb[:] = pl.rgb + tmp.rgb * (1 - a_); pl.a[:] = pl.a + tmp.a * (1 - pl.a)
            if ex0: ex0(pl, cam_, S)
        kw["extra"] = extra
    elif nm in DESIGN and row is None:
        ex0 = kw.pop("extra", None)
        def extra(pl, cam_, S):
            Lc = cam_.light(unit(v3(*S["sun"]))); rdc = (Lc[0], Lc[1])
            tmp = Plane(); dz = DESIGN[nm]; hx, hy, ppm, new = dz["house"]; _house(tmp, hx, hy, ppm, Lc, rdc, 2.5, new=new)
            tmp.rgb *= np.array(S["tint"], np.float32)[None, None, :]
            a_ = pl.a[..., None]; pl.rgb[:] = pl.rgb + tmp.rgb * (1 - a_); pl.a[:] = pl.a + tmp.a * (1 - pl.a)
            if ex0: ex0(pl, cam_, S)
        kw["extra"] = extra
    return _RW_render0(self, cam, tod, **kw)
RiverWorld.render = _rw_render


def cast_hash():
    """the hash B and C put in their bake keys (Keeper already includes it)"""
    return _filehash(__file__, D.__file__)
