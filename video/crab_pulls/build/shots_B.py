"""Artist B: inside the bucket - shots 8-16, 18, 34-37 (shotlist_full.json). See bucket_kit.py for the method.

Each shot = a Scene: a camera, a palette, the set planes (built once per process), and drawing states (one bake per state:
bg + actor groups + light layer). The frame function picks the state from the beats (st["actors"][id]["drawing"]) or,
until beats_full.json has the shot, from the shot list's own beats (frame -> drawing), then adds the per-frame life:
small actor moves, tally draw-on, the camera (scenelib.camera).

Preview without render.py:  python build/shots_B.py preview 8            (every state of shot 8 -> work/B/)
Bake all states first:      python build/shots_B.py bake [ids...]
"""
import os, sys, math, json
import numpy as np, cv2, skia

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import crab_cast as K
from crab_cast import D, Plane, form, ellipse, spline, poly, rast, mix, v3, unit
import bucket_kit as BK
from bucket_kit import TALLY_TH, R, HB, WY, on_wall, on_water, wallp, snap, grab_hand, sun_from_pixel, PAL

ROOT = os.path.dirname(HERE)
PREV = os.path.join(ROOT, "work", "B")


def _ease(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)


def _camera(c, st):
    """scenelib.camera, but a pan or shake never shows past the baked frame: the zoom grows just enough to cover it"""
    import scenelib as L
    cam = dict((st or {}).get("camera") or {})
    sc = float(cam.get("scale", 1.0)); cx = float(cam.get("cx", 540)); cy = float(cam.get("cy", 960))
    sh = (st or {}).get("shake") or (0, 0)
    ox = float(cam.get("pan_x") or 0) + sh[0]; oy = float(cam.get("pan_y") or 0) + sh[1]
    def need(k):
        ax, ay = ox * k, oy * k
        return max(1.0, (cx + ax) / max(cx, 1), (1080 - cx - ax) / max(1080 - cx, 1), (cy + ay) / max(cy, 1), (1920 - cy - ay) / max(1920 - cy, 1))
    k = 1.0
    if need(1.0) > sc + .07:                 # a pan larger than the baked frame allows is scaled down (the tilt / whip reads smaller)
        lo, hi = 0.0, 1.0
        for _ in range(20):
            m = (lo + hi) / 2
            if need(m) > sc + .07: hi = m
            else: lo = m
        k = lo
        cam["pan_x"] = float(cam.get("pan_x") or 0) * k; cam["pan_y"] = float(cam.get("pan_y") or 0) * k
    n = need(k)
    if n > sc + 1e-4 or k < 1:
        cam["scale"] = max(sc, n); st = dict(st); st["camera"] = cam
    return L.camera(c, st)


MARK_BORN = {"I": 939, "slide_a": 1143, "slide_b": 1146, "II": 1273, "pullerI": 3580}   # global frame each mark is first scratched


def pick(st, aid, part=""):
    """the named drawing an actor (or one of its parts) shows now: drawing_b once the blend passes half"""
    a = (st.get("actors") or {}).get(aid) or {}
    d, db, b = a.get(part + "drawing"), a.get(part + "drawing_b"), a.get(part + "blend", 0.0) or 0.0
    return (db if (db and b >= .5) else d) or ""


def blend(st, aid, part=""):
    a = (st.get("actors") or {}).get(aid) or {}
    return float(a.get(part + "blend", 0.0) or 0.0)


def mark_progress(st, f, names):
    """overlay p (tally_scratch) / len (slide_scratches) when the beats give it, else the story clock MARK_BORN"""
    ov = st.get("overlays") or {}
    out = {}
    for n in names:
        b = MARK_BORN.get(n, 0)
        out[n] = 1.0 if f >= b + 10 else (max(0.0, min(1.0, (f - b) / 8.0)) if f >= b else 0.0)
    for o in ov.values():
        if not o or not o.get("on", True): continue
        t = o.get("type"); txt = (o.get("text") or "")
        p = o.get("p", 1.0)
        if t == "tally_scratch":
            n = "pullerI" if "puller" in txt else ("II" if txt.strip() == "II" else "I")
            if n in names: out[n] = max(0.0, min(1.0, p))
        elif t == "slide_scratches":
            L_ = o.get("len", p)
            for n in ("slide_a", "slide_b"):
                if n in names: out[n] = max(0.0, min(1.0, float(L_)))
    return out


class Scene:
    sid = None; ver = 1; pal = "hope"; states = ()
    groups = {}            # baked group name -> beats actor id (its channels dx dy scale rot_add alpha move the group)
    fx_under = False       # light layer under the actors (when the beats carry an actor far across the baked light)
    own_fx = False         # the shot sets its own light rise (eased) instead of the beats' flare
    tone_ref = None        # a state whose tone fit every state of the shot shares (one grade through the whole shot)
    def __init__(self): self._set = None
    # ---- to override
    def setup(self): raise NotImplementedError           # -> dict(cam=, B=, sun_s=, sun_w=, Lw=, bg=[(plane, opts)], light_mask_fn=)
    def actors(self, S, state): raise NotImplementedError  # -> [(group name, [(plane, opts)])]
    def finish_kw(self): return {}
    def frame_state(self, f, st):
        if st.get("beats"):
            try:
                r = self.beat_state(f, st)
                if r in self.states: return r
            except Exception as ex:
                print("shot", self.sid, "beat_state:", ex)
        return self.plan_state(f, st)
    def beat_state(self, f, st): return self.plan_state(f, st)
    def plan_state(self, f, st): return self.states[0]
    def life(self, f, st, state): return {}            # -> kwargs for BK.draw_state (offs, marks_progress, ...)
    # ---- machinery
    def S(self):
        if self._set is None: self._set = self.setup()
        return self._set
    def _prm_path(self):
        return os.path.join(BK.CACHE, "prm_%s.json" % BK.bake_key(self.sid, "ref_" + str(self.tone_ref), self.ver))
    def bake(self, state):
        S = self.S(); P = PAL[self.pal]
        kw = dict(self.finish_kw())
        if self.tone_ref and state != self.tone_ref:
            pp = self._prm_path()
            if not os.path.exists(pp): self.bake(self.tone_ref)
            b, gs = json.load(open(pp)); kw["prm"] = (b, gs)
        groups = self.actors(S, state)
        res = BK.finish_state(S["bg"], groups, S["sun_s"], P, light_mask_fn=S.get("light_mask_fn"), **kw)
        if self.tone_ref and state == self.tone_ref:
            b, gs = res["prm"]; json.dump([float(b), [float(g) for g in gs]], open(self._prm_path(), "w"))
        return res
    def layers(self, state):
        return BK.kept(BK.bake_key(self.sid, state, self.ver), lambda: self.bake(state))
    def marks(self):
        """the marks in screen space, kept on disk with the bakes (so a kept shot never rebuilds its set just for them)"""
        if not hasattr(self, "_marks"):
            p = os.path.join(BK.CACHE, "marks_%s_%s.json" % (self.sid, BK.bake_key(self.sid, "marks", self.ver)))
            if os.path.exists(p):
                self._marks = {n: [(tuple(q), r) for q, r in v] for n, v in json.load(open(p)).items()}
            else:
                S = self.S(); self._marks = {n: [(tuple(map(float, q)), float(r)) for q, r in BK.mark_screen(S["cam"], n)] for n in self.mark_names()}
                json.dump(self._marks, open(p, "w"))
        return self._marks
    def mark_names(self): return ()
    def draw(self, c, f, st):
        state = self.frame_state(f, st)
        Lr = self.layers(state)
        kw = self.life(f, st, state)
        shake = kw.pop("shake", None); over = kw.pop("over", None)
        if st.get("beats"):
            shake = None                                   # the beats carry the shake (scenelib applies it)
            kw["marks_progress"] = {**kw.get("marks_progress", {}), **mark_progress(st, f, self.mark_names())} if not kw.get("own_marks") else kw.get("marks_progress")
            fl = (st.get("light") or {}).get("flare")
            if fl is not None and not self.own_fx: kw["fx_alpha"] = .72 + .38 * float(fl)
            xf = dict(kw.get("xforms") or {}); al = dict(kw.get("alphas") or {}); offs = dict(kw.get("offs") or {})
            for g, aid in self.groups.items():
                a = (st.get("actors") or {}).get(aid)
                if not a or g not in Lr["acts"] or Lr["acts"][g][0] is None: continue
                if not a.get("visible", True): al[g] = 0.0; continue
                al[g] = al.get(g, 1.0) * float(a.get("alpha", 1.0))
                img, at = Lr["acts"][g]
                px, py = at[0] + img.width() / 2, at[1] + img.height() / 2
                dx, dy = float(a.get("dx", 0) or 0), float(a.get("dy", 0) or 0)
                sc = float(a.get("scale", 1) or 1); ro = float(a.get("rot_add", 0) or 0)
                if dx or dy or sc != 1 or ro:
                    prev = xf.get(g)
                    def T(cv, px=px, py=py, dx=dx, dy=dy, sc=sc, ro=ro, prev=prev):
                        cv.translate(px + dx, py + dy); cv.rotate(ro); cv.scale(sc, sc); cv.translate(-px, -py)
                        if prev: prev(cv)
                    xf[g] = T
            kw["xforms"], kw["alphas"], kw["offs"] = xf, al, offs
        else:
            mp = mark_progress({}, f, self.mark_names()); mp.update(kw.get("marks_progress") or {}); kw["marks_progress"] = mp
        kw.pop("own_marks", None)
        with _camera(c, st):
            if shake: c.translate(*shake)
            BK.draw_state(c, Lr, marks=self.marks(), fx_under=self.fx_under, **kw)
            if over: over(c)
            self.overlays(c, f, st)
    def overlays(self, c, f, st): pass


def drawing_at(st, actor, schedule, default):
    """the drawing id for an actor: from the beats when the shot has them, else from the shot-list schedule [(global frame, id)]"""
    a = (st.get("actors") or {}).get(actor) or {}
    if st.get("beats") and a.get("drawing"): return a["drawing"]
    f = st.get("f0", 0) + st.get("lf", 0)
    d = default
    for fr, dr in schedule:
        if f >= fr: d = dr
    return d


def paint(c, cam, S, ink=12, detail=1.0, rimk=.5, rimw=7, shadow=False, rimcol=None, gloss=1.0):
    p = Plane(); p.ink_k = 1.0
    c.paint(p, cam, S["Lw"], sun=S.get("crab_sun", S["sun_w"]), ink=ink, detail=detail, shadow_plane=shadow, gloss=gloss)
    sd = (S["sun_s"][0] - 540, S["sun_s"][1] - 960)
    if rimk > 0: D.silhouette_rim(p, sd, rimcol or PAL[S["pal"]]["rim"], width=rimw, k=rimk)
    return p


def bucket_set(cam, sun_px, pal_name, caustic=None, bail=True, gulls=True, seed=7, low_dark=.45, sky_seed=7, rim_ink=13,
               haze_top=.28, extra=None, glint_x=None, Lw=None, light_dir=None, refl_k=.75):
    """the standard bucket set seen through `cam` with the sun at screen pixel sun_px"""
    P = PAL[pal_name]
    S_dir, sun_w = sun_from_pixel(cam, *sun_px)
    sun_s = cam.pt(sun_w)
    B = K.BucketInside(cam, R=R, Hb=HB, Wy=WY, sun=unit(v3(*light_dir)) if light_dir is not None else S_dir, seed=seed)
    sky = BK.sky_plane(cam, sun_s, P, seed=sky_seed, gulls=gulls)
    wall = B.paint_wall(shadow=P["wall_sh"], lit_col=P["wall_lit"], env_sky=P["env"], caustic=P["caustic"] if caustic is None else caustic)
    BK.wall_detail(B, cam, wall, seed=seed)
    Pw = np.where(np.isfinite(B.P), B.P, 0)
    yw = Pw[..., 1]
    low = np.clip(1 - (yw - WY) / 14, 0, 1).astype(np.float32) * B.wall
    if low_dark: wall.multiply(K.Mask((low * low_dark).astype(np.float32), 0, 0), (.62, .52, .56))
    Lw = unit(v3(*Lw)) if Lw is not None else unit(-cam.fwd * .8 + v3(0, .9, 0) + cam.r * .25)
    Lc = cam.light(Lw)
    rim = BK.rim_plane(B, cam, Lc, sun_s, P, ink=rim_ink)
    wat = BK.water_plane(B, cam, sun_s, P, glint_x=glint_x, sun_w=sun_w, refl_k=refl_k)
    bg = [(sky, dict(blur=2.5))]
    hz = np.clip(haze_top - np.linspace(0, 1, 1920, dtype=np.float32)[:, None] * .3, 0, haze_top) * np.ones((1, 1080), np.float32) * B.wall
    bg.append((wall, dict(blur=.8, haze=hz, haze_col=P["haze"])))
    bg.append((wat, dict(blur=.6)))
    if bail:
        bl = BK.bail_plane(cam, Lc, sun_s, P); bg.append((bl, dict(blur=1.6, haze=.12, haze_col=P["haze"])))
    bg.append((rim, dict(blur=.4)))
    skym = B.sky.astype(np.float32)
    def lmf(occ):
        return np.clip((D.lum(sky.straight()) - .7) * 4, 0, 1) * skym * (1 - np.clip(occ + rim.a, 0, 1))
    S = dict(cam=cam, B=B, sun_s=sun_s, sun_w=sun_w, Lw=Lw, Lc=Lc, bg=bg, light_mask_fn=lmf, pal=pal_name, wall=wall, water=wat, sky=sky)
    if extra: extra(S)
    return S



# ---------------------------------------------------------------------- placing by the picture
def px_ray(cam, sx, sy):
    return unit(cam.fwd + (sx - cam.cx) / cam.f * cam.r - (sy - cam.cy) / cam.f * cam.u)


def wall_at_px(cam, sx, sy):
    """(th, y) of the wall point seen at pixel (sx, sy)"""
    d = px_ray(cam, sx, sy); e = cam.e
    a = d[0] ** 2 + d[2] ** 2; b = 2 * (e[0] * d[0] + e[2] * d[2]); c = e[0] ** 2 + e[2] ** 2 - R * R
    t = (-b + math.sqrt(max(b * b - 4 * a * c, 0))) / (2 * a)
    P = e + d * t
    return math.atan2(P[0], P[2]), float(P[1])


def ray_at_px(cam, sx, sy, dist):
    """the point on the pixel's ray at horizontal distance `dist` from the camera"""
    d = px_ray(cam, sx, sy); t = dist / max(1e-6, math.hypot(d[0], d[2])); return cam.e + d * t


def water_at_px(cam, sx, sy):
    d = px_ray(cam, sx, sy); t = (WY - cam.e[1]) / d[1]; P = cam.e + d * t
    return float(P[0]), float(P[2])


def water_crab(x, z, s, look, face, seed, eyes=None, claws=None, sink=.1, legs=None, big_claw=1.0, HD=.27, tilt_back=0.0):
    """a crab sitting in the water at (x, z), facing the world point `face`; tilt_back (rad) leans it back on its rear legs"""
    fwd = unit(v3(face[0] - x, 0, face[2] - z))
    ey = v3(0, 1, 0)
    if tilt_back:
        ca, sa = math.cos(tilt_back), math.sin(tilt_back)
        ey, fwd = unit(ey * ca - fwd * sa), unit(fwd * ca + ey * sa)
    ex = unit(np.cross(ey, fwd))
    c = K.Crab(v3(x, WY - sink, z), ex, ey, fwd, s=s, look=look, seed=seed, eyes=eyes, claws=claws, legs=legs, big_claw=big_claw, HD=HD)
    return c


def wall_crab(th, y, s, look, seed, up=(0, 1, 0), eyes=None, claws=None, legs=None, HD=.27, big_claw=1.0):
    P, ex, n, ez = on_wall(th, y, s, up=up)
    c = K.Crab(P, ex, n, ez, s=s, look=look, seed=seed, eyes=eyes, claws=claws, legs=legs or K.climb_legs(.8, .9), HD=HD, big_claw=big_claw)
    c.snap = snap
    return c


def where(tag, cam, **pts):
    print(tag, {k: [int(round(v)) for v in cam.pt(p)] for k, p in pts.items()})


# ====================================================================== shot 8: close on the wall, three-quarter from below - the climb starts
class Shot8(Scene):
    """v3 (lead review): the hero big (about half the frame width) mid-climb in three-quarter, close; the water line low in the
    frame with the puller in it, stalks turned up after him; the olive crab's claw rising soft in the near foreground"""
    sid = 8; ver = 4; pal = "hope"; states = ("L|wall", "R|wall", "L|climber", "R|climber")
    groups = {"hero": "hero_crab"}
    def setup(self):
        cam = K.Cam((-3.6, 7.4, 1.0), (0.0, 11.5, 15.0), f=1150, cy=960, roll=-3)
        def more(S):
            BK.wall_detail(S["B"], S["cam"], S["wall"], seed=11, drips=True, rivet_th=(-.2, .12, .3))
            BK.ripple_rings(S["water"], cam, -3.5, 6.0, .45, PAL["hope"], n=2, alpha=.35)
            S["crab_sun"] = cam.e + v3(-6, 4, -12)
        return bucket_set(cam, (700, 120), "hope", caustic=.45, low_dark=.35, bail=False, gulls=True, refl_k=.55, Lw=(-.3, .3, -1), extra=more)
    def finish_kw(self): return dict(k_glow=.6)
    def actors(self, S, state):
        cam = S["cam"]; s = 2.05
        th, y = wall_at_px(cam, 540, 680)
        hs, ps = state.split("|")
        R_up = hs == "R"
        hero = wall_crab(th, y, s, "hero", 1, legs=K.climb_legs(1.0 if R_up else .5, 1.0),
                         claws={"R": dict(hand=(1.05, .35, 1.9 if R_up else 1.25), dir=(.5, .35, .85), open=40 if R_up else 18, k=1.05),
                                "L": dict(hand=(-1.15, .3, 1.25 if R_up else 1.85), dir=(-.5, .35, .85), open=18 if R_up else 40, k=1.0)},
                         eyes=dict(look=(0, -1), lid=.4, tilt=20, size=1.4, stalk=(0, .4)))
        hp = paint(hero, cam, S, ink=12, detail=1.0, rimk=.75, rimw=10)
        # the puller in the water below him, stalks up and following (eyes on the hero) once he climbs
        x, z = water_at_px(cam, 830, 1530)
        climber = ps == "climber"
        pc = water_crab(x, z, .95, "puller", cam.e * .35 + hero.O * .65, 5, sink=-.3, big_claw=1.3, HD=.3,
                        eyes=dict(look=(-.6, -1) if climber else (.4, .3), lid=.3 if climber else .6, tilt=0, size=1.45, stalk=(-.5, 1.0) if climber else (0, .0), iris="#3a1a12"),
                        claws={"R": dict(hand=(.7, -.1, 1.1), dir=(-.4, -.1, .8), open=6), "L": dict(hand=(-.6, -.1, 1.0), dir=(.4, -.1, .8), open=6, k=.62)})
        pu = paint(pc, cam, S, ink=10, detail=.9, rimk=.6, rimw=6)
        BK.cut_at_water(pu, cam, [pc])
        # the olive claw: a crab in the near foreground, its big claw up out of the water (soft, named cut by the frame edge)
        x2, z2 = water_at_px(cam, 150, 2300)
        cl = water_crab(x2, z2, 1.5, "olive", v3(x2 + 2, 0, z2 + 6), 31, sink=1.2,
                        claws={"R": dict(hand=(.6, 2.2, .9), dir=(.1, 1, .25), open=38, k=1.15), "L": dict(hand=(-.6, -.2, .9), open=6, k=.7)},
                        eyes=dict(look=(0, -1), lid=.5, size=1.2, stalk=(0, .6)))
        Bw = cl.W((.58, -.06, .42)); tip = ray_at_px(cam, 240, 1640, math.hypot(*(Bw - cam.e)[[0, 2]]) * .92)
        grab_hand(cl, "R", tip, k=1.25, close=40)
        fg = Plane(); cl.paint(fg, cam, S["Lw"], sun=S["sun_w"], ink=9, detail=.6, shadow_plane=False)
        BK.cut_at_water(fg, cam, [cl])
        where("s8", cam, hero=hero.O, pul=pc.O, claw=cl.claw_geo("R")["Hc"])
        return [("pul", [(pu, {})]), ("hero", [(hp, {})])]       # (the near foreground crab was cut by the edge: dropped)
    def plan_state(self, f, st):
        return ("R" if f >= 757 else "L") + "|" + ("climber" if f >= 761 else "wall")
    def beat_state(self, f, st):
        return ("R" if pick(st, "hero_crab").endswith("_R") else "L") + "|" + ("climber" if pick(st, "puller", "eyes.").endswith("climber") else "wall")
    def life(self, f, st, state):
        lf = st.get("lf", 0)
        rise = 0 if st.get("beats") else (-14 * _ease((f - 757) / 10) if f >= 757 else 0)
        return dict(offs={"hero": (0, rise + 1.5 * math.sin(lf / 9)), "pul": (0, .8 * math.sin(lf / 11))})


# ====================================================================== shot 9: side close along the wall, claw over claw
class Shot9(Scene):
    sid = 9; ver = 2; pal = "hope"; states = ("R|open", "R|grip", "L|open", "L|grip")
    groups = {"hero": "hero_crab"}
    def setup(self):
        cam = K.Cam((-5.8, 18.2, 8.8), (0.0, 20.4, 14.4), f=1000, cy=960, roll=0)
        return bucket_set(cam, (840, 120), "hope", caustic=.5, low_dark=.35, bail=False, gulls=False)
    def actors(self, S, state):
        cam = S["cam"]; s = 2.1
        hs, gs = state.split("|")
        Rup = hs == "R"; grip = gs == "grip"
        legs = K.climb_legs(.9 if Rup else .6, 1.0)
        th0, y0 = wall_at_px(S["cam"], 560, 820)
        hero = wall_crab(th0, y0, s, "hero", 1, legs=legs,
                         claws={"R": dict(hand=(.8, .4, 2.15 if Rup else 2.0), dir=(.2, .5, .9), open=(4 if grip else 40) if Rup else 6, k=1.05),
                                "L": dict(hand=(-.9, .45, 1.3 if Rup else 2.25), dir=(-.2, .5, .9), open=12 if Rup else (4 if grip else 44), k=1.0)},
                         eyes=dict(look=(0, -1), lid=.45, tilt=20, size=1.35, stalk=(0, .3)))
        hp = paint(hero, cam, S, ink=12, detail=1.0, rimk=.7, rimw=9)
        where("s9", cam, hero=hero.O, R=hero.claw_geo("R")["H0"], L=hero.claw_geo("L")["H0"])
        return [("hero", [(hp, {})])]
    def plan_state(self, f, st):
        if f < 843: return "R|" + ("grip" if f >= 807 else "open")
        return "L|" + ("grip" if f >= 860 else "open")
    def beat_state(self, f, st):
        h = "L" if pick(st, "hero_crab").endswith("reachL") else "R"
        part = "clawL." if h == "L" else "clawR."
        return h + "|" + ("grip" if pick(st, "hero_crab", part).endswith("grip") else "open")
    def overlays(self, c, f, st):
        ov = st.get("overlays") or {}
        drops = [(o, i) for i, o in enumerate(ov.values()) if o and o.get("type") == "water_drop" and o.get("on", True)]
        if not st.get("beats"):
            drops = [(dict(fall=max(0, min(1, ((f - (813 + 3 * i)) / 20) ** 3)), alpha=1.0 if f >= 811 + 3 * i else 0), i) for i in range(3)]
        for o, i in drops:
            fa = float(o.get("fall", 0) or 0); a = float(o.get("alpha", 1.0) or 0) * (1 if f < 894 else 0)
            if a <= 0: continue
            x0, y0 = [(470, 900), (520, 930), (430, 960)][i % 3]
            y = y0 + fa * 1200; r = 7 + i
            p = skia.Paint(AntiAlias=True)
            p.setColor(skia.Color4f(.12, .08, .12, .6 * a)); c.drawOval(skia.Rect.MakeXYWH(x0 - r - 2, y - r * 1.3 - 2, 2 * r + 4, 2.6 * r + 4), p)
            p.setColor(skia.Color4f(.95, .92, .88, .9 * a)); c.drawOval(skia.Rect.MakeXYWH(x0 - r, y - r * 1.3, 2 * r, 2.6 * r), p)
            p.setColor(skia.Color4f(1, 1, 1, a)); c.drawCircle(x0 - r * .35, y - r * .5, r * .3, p)
    def life(self, f, st, state):
        lf = st.get("lf", 0); since = f - (855 if state.startswith("L") else 801)
        settle = -10 * math.exp(-since / 4) * math.cos(since / 3) if since < 14 else 0
        return dict(offs={"hero": (0, settle + 1.2 * math.sin(lf / 8))})


# ====================================================================== shot 10: low under the rim, the claw hooks over into the sun
class Shot10(Scene):
    sid = 10; ver = 2; pal = "hope"; states = ("reach_rim_below", "rim_hook_wide")
    groups = {"hero": "hero_crab"}
    def setup(self):
        cam = K.Cam((0.9, 19.0, 9.8), (0.0, HB, 14.8), f=880, cy=430, roll=2)
        def more(S):
            BK.wall_detail(S["B"], S["cam"], S["wall"], seed=19, drips=True, rivet_th=(-.32, .3, -.12))
        def more2(S):
            more(S); S["crab_sun"] = S["cam"].e + v3(4, -6, -20)
        return bucket_set(cam, (600, 330), "hope", caustic=.5, low_dark=.2, bail=False, gulls=True, light_dir=(-.15, .5, 1),
                          Lw=(.2, -.35, -1), extra=more2)
    def mark_names(self): return ("I",)
    def actors(self, S, state):
        cam = S["cam"]; s = 1.75
        hook = state == "rim_hook_wide"
        th0, y0 = wall_at_px(cam, 545, 680)
        hero = wall_crab(th0, HB - (2.0 if hook else 3.3), s, "hero", 1, legs=K.climb_legs(1.0, 1.0),
                         claws={"R": dict(hand=(.9, .4, 2.0), dir=(.3, .5, .9), open=40, k=1.05),
                                "L": dict(hand=(-1.0, .4, 1.9), dir=(-.3, .5, .9), open=36, k=1.0)},
                         eyes=dict(look=(0, -1), lid=0 if hook else .4, tilt=0 if hook else 18, size=1.45 if hook else 1.3,
                                   pupil=1.2 if hook else 1.0, stalk=(0, .5) if hook else (0, .3)))
        if hook:
            hero.claws["R"].update(stretch=False)
            grab_hand(hero, "R", wallp(-.07, HB + 1.5, R + 1.1), k=1.2, close=12)
            hero.claws["L"].update(hand=(-1.1, .5, 1.6), open=50)
        hp = paint(hero, cam, S, ink=12, detail=1.0, rimk=.75, rimw=10)
        where("s10", cam, hero=hero.O, rim=wallp(0, HB))
        return [("hero", [(hp, {})])]
    def plan_state(self, f, st): return "rim_hook_wide" if f >= 931 else "reach_rim_below"
    def beat_state(self, f, st): return "rim_hook_wide" if pick(st, "hero_crab").endswith("rim_hook") else "reach_rim_below"
    def life(self, f, st, state):
        lf = st.get("lf", 0)
        return dict(offs={"hero": (0, 1.2 * math.sin(lf / 8))}, marks_progress={"I": max(0.0, min(1.0, (f - 939) / 8))},
                    fx_alpha=.72 + .38 * _ease((f - 937) / 12))


# ====================================================================== shot 11: the puller at the bottom, the side-eye
class Shot11(Scene):
    sid = 11; ver = 1; pal = "rose"; states = ("hunched_bored", "stalks_up", "lean_back_claw_half")
    groups = {"pul": "puller", "hero": "hero_crab"}
    def setup(self):
        cam = K.Cam((2.6, WY + .3, -8.0), (-1.0, WY + .3, 6.0), f=620, cy=960, roll=-3)
        return bucket_set(cam, (760, 200), "rose", caustic=.25, low_dark=.5, bail=False, gulls=False, refl_k=.4)
    def mark_names(self): return ("I",)
    def actors(self, S, state):
        cam = S["cam"]
        P0 = ray_at_px(cam, 420, 960, 5.6); x, z = float(P0[0]), float(P0[2])
        lean = state == "lean_back_claw_half"; up = state != "hunched_bored"
        eyes = dict(look=(.6, -.8) if up else (0, .2), lid=.55, tilt=0, size=1.35, stalk=(.6, .5) if up else (0, -.1), iris="#3a1a12")
        claws = {"R": dict(hand=(.95, .55, 1.15) if lean else (.6, -.3, 1.25), dir=(.25, .75, .6) if lean else (-.6, -.15, .8), open=48 if lean else 8, k=1.0),
                 "L": dict(hand=(-.55, -.15, .95), dir=(.6, 0, .8), open=8, k=.62)}
        pul = water_crab(x, z, 2.3, "puller", cam.e, 5, eyes=eyes, claws=claws, sink=-.5, big_claw=1.35, HD=.3, tilt_back=.32 if lean else 0)
        pp = paint(pul, cam, S, ink=12, detail=1.0, rimk=.7, rimw=9)
        BK.cut_at_water(pp, cam, [pul])
        th, y = wall_at_px(cam, 820, 330)
        hero = wall_crab(th, min(y, HB - 1.2), 1.6, "hero", 1, claws={"R": dict(hand=(.9, .4, 2.0), dir=(.3, .5, .9), open=30)})
        hp = paint(hero, cam, S, ink=7, detail=.6, rimk=.8, rimw=5)
        where("s11", cam, pul=pul.O, hero=hero.O, R=pul.claw_geo("R")["Hc"])
        return [("hero", [(hp, dict(haze=.25))]), ("pul", [(pp, {})])]
    def plan_state(self, f, st):
        return "lean_back_claw_half" if f >= 1017 else ("stalks_up" if f >= 1008 else "hunched_bored")
    def beat_state(self, f, st):
        if pick(st, "puller").endswith("lean_claw_half"): return "lean_back_claw_half"
        return "stalks_up" if pick(st, "puller", "stalks.").endswith("hero") else "hunched_bored"
    def life(self, f, st, state):
        lf = st.get("lf", 0)
        since = f - 1017
        settle = (6 * math.exp(-since / 3) * math.cos(since / 2.2)) if 0 <= since < 10 and not st.get("beats") else 0
        return dict(offs={"pul": (0, settle + 1.0 * math.sin(lf / 10)), "hero": (0, -.6 * lf / 30)})


def rim_crab(th, s, look, seed, face_out=.0, eyes=None, claws=None, legs=None, lift=.45):
    """a crab sitting ON the rim at angle th, facing outward (face_out turns it sideways, rad)"""
    out = v3(math.sin(th + face_out), 0, math.cos(th + face_out))
    ey = v3(0, 1, 0); ex = unit(np.cross(ey, out))
    P = v3((R + .1) * math.sin(th), HB + .25 + lift * s, (R + .1) * math.cos(th))
    return K.Crab(P, ex, ey, out, s=s, look=look, seed=seed, eyes=eyes, claws=claws, legs=legs)


def splash(c, x, y, k, t, col="#fff4e4", col2="#c8d4dc"):
    """the splash crown as drawing number t (0..5): drops thrown up and out, then falling, then rings"""
    rr = np.random.default_rng(int(x * 7 + y))
    p = skia.Paint(AntiAlias=True)
    for i in range(14):
        a = rr.uniform(0, 2 * math.pi); v = rr.uniform(.6, 1.2)
        d = k * (40 + 70 * v * min(t, 4) / 4); h = k * 60 * v * math.sin(min(t, 5) / 5 * math.pi)
        px, py = x + math.cos(a) * d, y + math.sin(a) * d * .55 - h
        r = k * rr.uniform(5, 11) * (1 - t / 7)
        if r <= 0: continue
        p.setColor(skia.Color4f(*D.C("#2a2030"), .8)); c.drawCircle(px + 1.5, py + 2, r + 2.5, p)
        p.setColor(skia.Color4f(*D.C(col), .95)); c.drawCircle(px, py, r, p)
    if t <= 3:
        path = skia.Path()
        w = k * (60 + 30 * t); hh = k * (70 - 12 * t)
        for i in range(9):
            a0 = -math.pi + i * math.pi / 8
            path.moveTo(x + math.cos(a0) * w * .8, y + math.sin(a0) * w * .2)
            path.lineTo(x + math.cos(a0) * w, y - hh * (.6 + .4 * (i % 2)))
        p2 = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=k * 9, StrokeCap=skia.Paint.kRound_Cap, Color=skia.Color4f(*D.C(col), .9))
        p3 = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=k * 14, StrokeCap=skia.Paint.kRound_Cap, Color=skia.Color4f(*D.C("#2a2030"), .7))
        c.drawPath(path, p3); c.drawPath(path, p2)
    for j in range(2):
        rw = k * (70 + 40 * t + 30 * j); p4 = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=k * (5 - j * 2),
                                                          Color=skia.Color4f(*D.C(col2), max(0, .8 - t * .1 - j * .25)))
        c.drawOval(skia.Rect.MakeXYWH(x - rw, y - rw * .45, rw * 2, rw * .9), p4)


# ====================================================================== shot 12: close two-shot up the wall - the clamp
class Shot12(Scene):
    """v3 (lead review): a close two-shot looking up the wall. The hero big at the top, a claw hooked over the rim against the sky;
    the puller climbing right under him, near the lens and bigger, his thick rust claw (normal length) clamping the hero's
    rear leg, stalks turned to the lens."""
    sid = 12; ver = 3; pal = "rose"; states = ("smear", "reach", "clamp")
    groups = {"pul": "puller", "hero": "hero_crab"}
    def setup(self):
        cam = K.Cam((-2.4, HB - 10.8, 8.4), (0.0, HB - 6.6, 15.0), f=860, cy=960, roll=-4)
        def more(S):
            BK.wall_detail(S["B"], S["cam"], S["wall"], seed=41, drips=True, rivet_th=(-.25, .1, .35))
            BK.wall_detail(S["B"], S["cam"], S["wall"], seed=43, drips=True, rivet_th=(-.4, .22))
            S["crab_sun"] = S["cam"].e + v3(-3, 2, -14)
        return bucket_set(cam, (760, 90), "rose", caustic=.55, low_dark=.3, bail=False, gulls=True, refl_k=.5, light_dir=(-.2, .6, 1),
                          Lw=(-.25, .2, -1), extra=more)
    def finish_kw(self): return dict(k_glow=.7)
    def mark_names(self): return ("I",)
    def actors(self, S, state):
        cam = S["cam"]
        jolt = state == "clamp"
        th = -.02
        legs = K.climb_legs(1.0, 1.0)
        hero = wall_crab(th, HB - 2.1, 2.2, "hero", 1, legs=legs,
                         eyes=dict(look=(0, 1) if jolt else (0, -1), lid=0 if jolt else .35, tilt=-12 if jolt else 15, pupil=.8 if jolt else 1, size=1.45,
                                   stalk=(.5, -.3) if jolt else (0, .5)),
                         claws={"R": dict(hand=(.9, .4, 2.0), dir=(.3, .5, .9), open=30), "L": dict(hand=(-1.0, .4, 1.9), dir=(-.3, .5, .9), open=40 if jolt else 30)})
        grab_hand(hero, "R", wallp(th + .06, HB + .15, R + .45), k=1.1, close=8)
        if not jolt: grab_hand(hero, "L", wallp(th - .09, HB + .2, R + .6), k=1.0, close=10)
        if jolt:
            hero.legs = list(hero.legs); hero.legs[3] = (1.3, .1, -1.9); hero.legs[7] = (-1.2, -.2, -2.0)
        hp = paint(hero, cam, S, ink=12, detail=1.0, rimk=.85, rimw=10)
        pul = wall_crab(th - .05, HB - 7.4, 2.0, "puller", 5, big_claw=1.35, HD=.3, legs=K.climb_legs(.7, .9),
                        eyes=dict(look=(0, 0), lid=.55, tilt=0, size=1.5, stalk=(-.3, -.9), iris="#3a1a12"),
                        claws={"L": dict(hand=(-.8, -.2, 1.1), dir=(-.5, -.1, .8), open=8, k=.7)})
        leg = hero.leg_chain(3); tgt = leg[2] * .45 + leg[3] * .55
        B0 = pul.W((.58, -.06, .42))
        if state == "smear": pul.claws["R"].update(hand=(.9, -.2, 1.0), dir=(.6, -.2, .7), open=10, k=1.45)
        else: grab_hand(pul, "R", tgt, k=1.45, close=4 if jolt else 46)
        pp = paint(pul, cam, S, ink=12, detail=1.0, rimk=.7, rimw=8)
        where("s12", cam, hero=hero.O, pul=pul.O, tgt=tgt, hand=pul.claw_geo("R")["Hc"], eye=pul.W((.2, .4, .7)))
        return [("hero", [(hp, {})]), ("pul", [(pp, {})])]
    def plan_state(self, f, st):
        return "smear" if f < 1051 else ("clamp" if f >= 1080 else "reach")
    def beat_state(self, f, st):
        if pick(st, "puller").endswith("smear"): return "smear"
        return "clamp" if pick(st, "puller", "pincer.").endswith("shut") else "reach"
    def life(self, f, st, state):
        lf = st.get("lf", 0); out = dict(offs={"hero": (0, (10 if (f == 1083 and not st.get("beats")) else 0) + .8 * math.sin(lf / 9))})
        if state == "smear":
            def lines(c):
                p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=6, StrokeCap=skia.Paint.kRound_Cap, Color=skia.Color4f(1, .95, .88, .6))
                for dx in (-40, 0, 36):
                    c.drawLine(700 + dx, 1180, 650 + dx * .7, 900, p)
            out["between"] = lines
        return out


# ====================================================================== shot 13: level, close on the wall - the fall
class Shot13(Scene):
    """v3 (lead review): no water-disc framing. A level camera close to the wall: the hero peels off it at the top of the frame,
    then a new drawing - big, belly-up, legs flailing, filling the upper frame - drops to the water; splash cut. The puller sits
    in the water at the bottom right, flat stare into the lens, below the caption band."""
    sid = 13; ver = 4; pal = "rose"; states = ("peel|look", "peel|yank", "fall|yank", "gone|yank", "gone|rest")
    groups = {"pul": "puller"}
    LAND = (560, 1530)
    def setup(self):
        cam = K.Cam((1.5, WY + 2.4, 4.5), (0.0, WY + 5.5, 15.0), f=780, cy=960, roll=0)
        def more(S):
            BK.wall_detail(S["B"], S["cam"], S["wall"], seed=53, drips=True, rivet_th=(-.3, .05, .3))
            S["crab_sun"] = S["cam"].e + v3(3, 6, -10)
        return bucket_set(cam, (700, 80), "rose", caustic=.45, low_dark=.4, bail=False, gulls=True, refl_k=.55, light_dir=(.1, .6, 1),
                          Lw=(.2, .4, -1), extra=more)
    def finish_kw(self): return dict(k_glow=.7)
    def mark_names(self): return ("I", "slide_a", "slide_b")
    def actors(self, S, state):
        cam = S["cam"]; hs, ps = state.split("|")
        groups = []
        if hs == "peel":
            th, y = wall_at_px(cam, 540, 470)
            hero = wall_crab(th, y, 2.2, "hero", 1, legs=[(1.3, -.2, 1.2), (1.8, -.42, .3), (1.7, -.42, -.6), (1.2, .1, -1.4),
                                                         (-1.3, -.42, 1.1), (-1.9, -.1, .2), (-1.7, -.42, -.7), (-1.2, .2, -1.3)],
                             eyes=dict(look=(0, 1), lid=0, pupil=.8, size=1.45, stalk=(.3, .6)),
                             claws={"R": dict(hand=(1.0, .3, 1.5), dir=(.4, .3, .8), open=50), "L": dict(hand=(-1.0, .5, 1.4), dir=(-.4, .5, .8), open=50)})
            if ps == "yank":       # tipping out from the wall: the back end swings away first
                a = .35; n = hero.ey; z_ = hero.ez
                hero.ey = unit(n * math.cos(a) + z_ * math.sin(a)); hero.ez = unit(z_ * math.cos(a) - n * math.sin(a))
        else:
            Pf = ray_at_px(cam, 540, 500, 6.5)
            legs = [(1.5, -.6, 1.2), (2.1, -.2, .5), (1.9, -.7, -.5), (1.3, -.3, -1.5), (-1.4, -.3, 1.4), (-2.1, -.7, .4), (-1.9, -.2, -.6), (-1.2, -.7, -1.5)]
            ey = unit(unit(Pf - cam.e) + v3(.12, -.1, 0)); ez = unit(v3(-.55, -.8, 0)); ez = unit(ez - (ez @ ey) * ey); ex = np.cross(ey, ez)
            hero = K.Crab(Pf, ex, ey, ez, s=1.2, look="hero", seed=1, legs=legs,
                          claws={"R": dict(hand=(1.3, -.2, 1.2), dir=(.7, .3, .5), open=60), "L": dict(hand=(-1.3, -.5, 1.0), dir=(-.7, -.3, .5), open=55)},
                          eyes=dict(look=(0, 0), lid=0, pupil=.7, size=1.5, stalk=(.6, -.5)))
        if hs != "gone":
            hp = paint(hero, cam, S, ink=12, detail=1.0, rimk=.75, rimw=9); groups.append(("hero", [(hp, {})]))
        x, z = water_at_px(cam, 640, 1730)
        yank = ps == "yank"
        pul = water_crab(x, z, .8, "puller", cam.e, 5, sink=-.2, big_claw=1.3, HD=.3,
                         eyes=dict(look=(0, 0), lid=.62, tilt=(10 if yank else 0), size=1.5, stalk=(0, .3), iris="#3a1a12"),
                         claws={"R": dict(hand=(.9, 1.2, .9) if yank else (.8, .1, 1.2), dir=(.2, 1, .2) if yank else (.2, .2, 1), open=4 if yank else 6, k=1.0),
                                "L": dict(hand=(-.6, .1, 1.0), dir=(-.1, .1, 1), open=6, k=.62)})
        pp = paint(pul, cam, S, ink=11, detail=.9, rimk=.6, rimw=6)
        BK.cut_at_water(pp, cam, [pul])
        where("s13", cam, hero=hero.O, pul=pul.O, eye=pul.W((.2, .4, .7)), land=v3(0, WY, 12.6))
        return [("pul", [(pp, {})])] + groups
    def plan_state(self, f, st):
        if f < 1143: return "peel|" + ("yank" if f >= 1135 else "look")
        if f < 1181: return "fall|yank"
        return "gone|" + ("rest" if f >= 1183 else "yank")
    def beat_state(self, f, st):
        h = pick(st, "hero_crab"); p = pick(st, "puller")
        hs = "peel" if h.endswith("peeling") else ("gone" if h.endswith("splashed") else "fall")
        ps = "look" if p.endswith("lookcam_up") else ("rest" if p.endswith("claw_rest") else "yank")
        if hs == "fall" and ps != "yank": ps = "yank"
        if hs == "peel" and ps == "rest": ps = "yank"
        return hs + "|" + ps
    def life(self, f, st, state):
        hx, hy = 540, 470
        out = {}
        if state.startswith("fall"):
            tt = max(0.0, min(1.0, (f - 1143) / 38)) ** 2
            sc_ = 1 - .45 * tt; ty = (self.LAND[1] - 80 - hy) * tt
            def xf(c, sc_=sc_, ty=ty, tt=tt): c.translate(hx, hy + ty); c.rotate(70 * tt); c.scale(sc_, sc_); c.translate(-hx, -hy)
            out["xforms"] = {"hero": xf}
        elif state.startswith("peel"):
            jit = 3 * math.sin(f * 2.3) if f >= 1135 else 0
            out["offs"] = {"hero": (jit, 0)}
        if f >= 1181:
            k = (f - 1181) // 2
            a = 1.0 if f < 1193 else max(0.0, 1 - (f - 1193) / 6)
            def sp(c, k=k, a=a):
                c.saveLayerAlpha(None, int(255 * a)); splash(c, self.LAND[0], self.LAND[1] - 40, 1.4, min(k, 6)); c.restore()
            out["over"] = sp
        if 1181 <= f < 1187: out["shake"] = ((-1) ** f * 10, ((-1) ** (f // 2)) * 6)
        return out


# ====================================================================== shot 14: up the wall from the puller's shoulder - climbing again, tally II
class Shot14(Scene):
    """v3 (lead review): a steep camera up the wall. The puller near the lens at the bottom (below the caption band), the hero big
    above him climbing past I and scratching II. The puller's deflate is a new drawing: body drops, shell sags out, legs splay,
    stalks droop."""
    sid = 14; ver = 4; pal = "rose"; states = ("L|bored", "R|bored", "S|bored", "S|rollA", "S|rollB", "S|deflated")
    groups = {"hero": "hero_crab", "pul": "puller"}
    def setup(self):
        cam = K.Cam((-6.5, 16.0, 3.0), (0.0, 21.0, 15.0), f=1300, cy=960, roll=-3)
        def more(S):
            BK.wall_detail(S["B"], S["cam"], S["wall"], seed=61, drips=True, rivet_th=(-.3, .12, .3))
            S["crab_sun"] = S["cam"].e + v3(-2, 3, -12)
        return bucket_set(cam, (640, 90), "rose", caustic=.45, low_dark=.35, bail=False, gulls=True, refl_k=.5, light_dir=(-.1, .6, 1),
                          Lw=(-.2, .3, -1), extra=more)
    def finish_kw(self): return dict(k_glow=.7)
    def mark_names(self): return ("I", "II", "slide_a", "slide_b")
    def actors(self, S, state):
        cam = S["cam"]; hs, ps = state.split("|")
        Rup = hs in ("R", "S")
        hero = wall_crab(TALLY_TH + .01, 24.6, 2.0, "hero", 1, legs=K.climb_legs(.9 if Rup else .6, 1.0),
                         claws={"R": dict(hand=(.8, .4, 2.0 if Rup else 1.3), dir=(.3, .5, .9), open=14 if Rup else 40),
                                "L": dict(hand=(-.9, .4, 1.3 if Rup else 2.0), dir=(-.3, .5, .9), open=40 if Rup else 14)},
                         eyes=dict(look=(0, -1), lid=.4, tilt=20, size=1.4, stalk=(0, .4)))
        if hs == "S":     # the near claw on tally II's spot, scratching (the hero is lower in the bake: beats move him up)
            m0 = BK.wallp(*BK.MARKS["II"][0], R - .1); m0 = m0 + v3(0, -2.0, 0)
            grab_hand(hero, "R", m0, k=1.0, close=6)
            hero.eyes.update(look=(.6, -.6), lid=.35, tilt=24)
        hp = paint(hero, cam, S, ink=12, detail=1.0, rimk=.75, rimw=9)
        defl = ps == "deflated"
        lk = {"bored": (.3, -1), "rollA": (-.9, -.5), "rollB": (.9, -.4), "deflated": (0, .6)}[ps]
        th_p, y_p = wall_at_px(cam, 800, 1640)
        if not defl:
            pul = wall_crab(th_p, y_p, 1.35, "puller", 5, up=(.35, 1, 0), big_claw=1.3, HD=.3, legs=K.climb_legs(.3, .8),
                            eyes=dict(look=lk, lid=.55, tilt=0, size=1.45, stalk=(.3, .9), iris="#3a1a12"),
                            claws={"R": dict(hand=(.7, .1, 1.1), dir=(-.4, -.3, .8), open=4), "L": dict(hand=(-.6, .0, 1.0), dir=(.5, -.2, .8), open=4, k=.62)})
        else:      # the deflate: a new drawing - dropped a body length, shell sagged out from the wall, legs splayed flat, stalks down
            legs = [(1.5, -.42, 1.0), (2.2, -.42, .2), (2.1, -.42, -.8), (1.4, -.42, -1.7), (-1.5, -.42, 1.0), (-2.2, -.42, .1), (-2.0, -.42, -.9), (-1.3, -.42, -1.8)]
            pul = wall_crab(th_p, y_p + .1, 1.35, "puller", 5, up=(.6, 1, 0), big_claw=1.3, HD=.22, legs=legs,
                            eyes=dict(look=(0, .8), lid=.78, tilt=-28, size=1.4, stalk=(-.6, -1.0), iris="#3a1a12"),
                            claws={"R": dict(hand=(.9, -.5, .6), dir=(.2, -.9, .3), open=2), "L": dict(hand=(-.8, -.5, .5), dir=(-.2, -.9, .3), open=2, k=.62)})
            a = .5; n = pul.ey; z_ = pul.ez
            pul.ey = unit(n * math.cos(a) - z_ * math.sin(a)); pul.ez = unit(z_ * math.cos(a) + n * math.sin(a)); pul.ex = unit(np.cross(pul.ey, pul.ez))
        pp = paint(pul, cam, S, ink=12, detail=1.0, rimk=.6, rimw=7)
        where("s14", cam, hero=hero.O, pul=pul.O, eye=pul.W((.2, .4, .7)), I=BK.wallp(*BK.MARKS["I"][0]), II=BK.wallp(*BK.MARKS["II"][0]))
        return [("hero", [(hp, {})]), ("pul", [(pp, {})])]
    def plan_state(self, f, st):
        if f < 1272: return ("R" if ((f - 1216) // 6) % 2 == 0 else "L") + "|bored"
        if f < 1282: return "S|bored"
        if f < 1293: return "S|rollA"
        if f < 1304: return "S|rollB"
        return "S|deflated"
    def beat_state(self, f, st):
        h = pick(st, "hero_crab")
        hs = "S" if h.endswith("scratch") else ("L" if h.endswith("_L") else "R")
        if hs != "S": return hs + "|bored"
        a = (st.get("actors") or {}).get("puller") or {}
        if pick(st, "puller").endswith("deflated"): return "S|deflated"
        r = float(a.get("eyes.roll", 0) or 0)
        return "S|" + ("bored" if r <= .02 else ("rollA" if r < .5 else ("rollB" if r < .98 else "bored")))
    def life(self, f, st, state):
        lf = st.get("lf", 0)
        if st.get("beats"): return dict(offs={"pul": (0, .6 * math.sin(lf / 9))})
        return dict(offs={"hero": (0, -60 * min(1.0, lf / 56))}, marks_progress={"II": max(0.0, min(1.0, (f - 1273) / 8))})


# ====================================================================== shot 15: behind and below, close - the three claws
class Shot15(Scene):
    sid = 15; ver = 2; pal = "rose"; states = ("spread", "c1", "c2", "c3", "grip_lost_back")
    groups = {"hero": "hero_crab", "own": "pullers3"}
    def setup(self):
        cam = K.Cam((0.9, 17.2, 9.6), (0.0, 20.5, 15.0), f=900, cy=960, roll=-3)
        return bucket_set(cam, (700, 60), "rose", caustic=.3, low_dark=.4, bail=False, gulls=False)
    def actors(self, S, state):
        cam = S["cam"]
        th, y = wall_at_px(cam, 540, 470)
        lost = state == "grip_lost_back"
        legs = [(1.2, -.42, 1.4), (1.85, -.42, .5), (1.9, -.42, -.7), (1.3, -.42, -1.6), (-1.2, -.42, 1.4), (-1.85, -.42, .5), (-1.9, -.42, -.7), (-1.3, -.42, -1.6)]
        if lost:
            legs = [(1.1, .3, 1.0), (1.7, .2, .3), (1.8, -.42, -.7), (1.3, -.42, -1.6), (-1.1, .4, 1.0), (-1.7, .1, .3), (-1.9, -.42, -.7), (-1.3, -.42, -1.6)]
        hero = wall_crab(th, y - (.5 if lost else 0), 1.75, "hero", 1, legs=legs,
                         claws={"R": dict(hand=(.9, .9 if lost else .4, 1.6 if lost else 2.0), dir=(.4, .9 if lost else .4, .7), open=60 if lost else 20),
                                "L": dict(hand=(-.9, .9 if lost else .4, 1.5 if lost else 2.0), dir=(-.4, .9 if lost else .4, .7), open=60 if lost else 20)},
                         eyes=dict(look=(0, -1), lid=0 if lost else .4, tilt=-10 if lost else 18, size=1.3, pupil=.85 if lost else 1))
        if lost:   # peel back off the wall: dorsal side tips toward us
            a = .45; n = hero.ey; z_ = hero.ez
            hero.ey = unit(n * math.cos(a) - z_ * math.sin(a)); hero.ez = unit(z_ * math.cos(a) + n * math.sin(a))
            hero.ex = unit(np.cross(hero.ey, hero.ez)) * -1 if np.dot(np.cross(hero.ey, hero.ez), hero.ex) < 0 else unit(np.cross(hero.ey, hero.ez))
        hp = paint(hero, cam, S, ink=11, detail=1.0, rimk=.75, rimw=9)
        groups = [("hero", [(hp, {})])]
        n_cl = {"spread": 0, "c1": 1, "c2": 2, "c3": 3, "grip_lost_back": 3}[state]
        owners = [("olive", 8, 6, -.16, 3), ("brown", 21, 7, .0, 2), ("rust", 23, 3, .15, 7)]
        pl = Plane()
        for i, (look, sd, leg_i, dth, side_leg) in enumerate(owners):
            tw, ty = wall_at_px(cam, [300, 560, 820][i], [1150, 1200, 1140][i])
            c = wall_crab(tw, ty, 1.05, look, sd, up=(-dth * 3, 1, 0), legs=K.climb_legs(.15, .45),
                          eyes=dict(look=(-1, -.2), lid=.55, tilt=0, size=1.3, stalk=(0, .5)),
                          claws={"L": dict(hand=(-.8, .3, 1.3), dir=(-.3, .5, .8), open=20, k=.8)})
            if i < n_cl:
                ch = hero.leg_chain(leg_i if i != 1 else 7); tgt = ch[2] * .5 + ch[3] * .5
                c.claws["R"].update(stretch=True, bow=.5); grab_hand(c, "R", tgt, k=1.0, close=4); c.claws["R"]["stretch"] = True
            else:
                c.claws["R"].update(hand=(.9, .5, 1.6), dir=(.2, .8, .6), open=40)
            c.paint(pl, cam, S["Lw"], sun=S["sun_w"], ink=9, detail=.8, shadow_plane=False)
        D.silhouette_rim(pl, (S["sun_s"][0] - 540, S["sun_s"][1] - 960), PAL["rose"]["rim"], width=6, k=.6)
        groups.insert(0, ("own", [(pl, dict(haze=.08))]))
        where("s15", cam, hero=hero.O)
        return groups
    def plan_state(self, f, st):
        if f >= 1408: return "grip_lost_back"
        return "c3" if f >= 1374 else ("c2" if f >= 1370 else ("c1" if f >= 1366 else "spread"))
    def beat_state(self, f, st):
        if pick(st, "hero_crab").endswith("grip_lost"): return "grip_lost_back"
        n = sum(pick(st, "pullers3", "claw_%s." % k).endswith("clamp") for k in ("olive", "brown", "rust"))
        return ["spread", "c1", "c2", "c3"][n]
    def life(self, f, st, state):
        lf = st.get("lf", 0)
        since = f - 1408
        drop = 40 * _ease(since / 14) if since >= 0 else 0
        tug = 6 * math.sin(f * 1.7) if state in ("c3",) else 0
        return dict(offs={"hero": (tug * .5, drop + tug), "own": (0, drop * .3)})


# ====================================================================== shot 16: close and low on the pile - the darkest frame
class Shot16(Scene):
    """v3 (lead review): close, low at the water: a heap of three shells (rust, brown, olive) piled in the water by the wall; the
    hero is under them, only his blue eye stalks poke out of the top, big - blink, then droop."""
    sid = 16; ver = 4; pal = "dark"; states = ("pile", "pile_blink", "pile_droop")
    groups = {"hero": "hero_crab", "pile": "pile"}
    def setup(self):
        cam = K.Cam((0.4, WY + 2.3, 6.4), (0.0, WY + 1.9, 13.0), f=1150, cy=960, roll=1.5)
        def more(S):
            BK.wall_detail(S["B"], S["cam"], S["wall"], seed=71, drips=True, rivet_th=(-.25, .05, .3))
            BK.wall_detail(S["B"], S["cam"], S["wall"], seed=73, drips=True, rivet_th=(-.12, .18))
            hx, hz = water_at_px(cam, 540, 1400)
            BK.ripple_rings(S["water"], cam, hx, hz, 2.2, PAL["dark"], n=3, alpha=.45)
            BK.ripple_rings(S["water"], cam, hx - 1.6, hz - 1.2, 1.1, PAL["dark"], n=2, alpha=.35)
            S["crab_sun"] = S["cam"].e + v3(2, 8, -6)
        return bucket_set(cam, (560, -300), "dark", caustic=.3, low_dark=.35, bail=False, gulls=False, refl_k=.7, light_dir=(.2, .7, 1),
                          Lw=(.2, .8, -.6), extra=more)
    def actors(self, S, state):
        cam = S["cam"]
        droop = state == "pile_droop"; blink = state == "pile_blink"
        x, z = water_at_px(cam, 540, 1400)
        # the hero, under the heap: body hidden behind the shells, eye stalks long up out of the top
        hero = water_crab(x + .1, z + .9, 1.25, "hero", cam.e, 1, sink=-1.45,
                          eyes=dict(look=(0, 0) if not droop else (.2, .7), lid=1.0 if blink else (.7 if droop else .3), tilt=-25 if droop else 0, size=1.75,
                                    pupil=.95, stalk=(2.6, -.6) if droop else (.3, 3.6)),
                          claws={"R": dict(open=6), "L": dict(open=6)})
        hp = paint(hero, cam, S, ink=12, detail=1.0, rimk=.8, rimw=8)
        pl = Plane(); top = []
        heap = [("rust", 23, -1.05, .2, (.6, 0, 1), 1.15, -.15, 0.0), ("brown", 21, 1.0, .35, (-.7, 0, 1), 1.1, -.15, 0.0),
                ("olive", 8, .05, .45, (-.4, 0, 1), 1.05, -.95, .35)]
        for look, sd, dx, dz, face, s_, sink, tb in heap:
            c = water_crab(x + dx, z + dz, s_, look, v3(x + dx + face[0], 0, z + dz + face[2]), sd, sink=sink, tilt_back=tb,
                           eyes=dict(look=(0, .3), lid=1.0, tilt=0, size=.35, stalk=(0, -1.6)), claws={"R": dict(open=6), "L": dict(open=6)})
            top.append(c)
        for c in sorted(top, key=lambda c: -cam.depth(c.O)):
            c.paint(pl, cam, S["Lw"], sun=S.get("crab_sun", S["sun_w"]), ink=11, detail=.9, shadow_plane=False)
        # (no water cut: close up, the cut shows as a box; the shells sit on the waterline)
        D.silhouette_rim(pl, (0, -900), PAL["dark"]["rim"], width=6, k=.6)
        where("s16", cam, hero=hero.O, eyes=hero.W((.27, .4 + .12 * 3.6, .7)), pile=top[2].O)
        return [("hero", [(hp, {})]), ("pile", [(pl, {})])]
    def plan_state(self, f, st):
        if 1448 <= f < 1452: return "pile_blink"
        return "pile_droop" if f >= 1465 else "pile"
    def beat_state(self, f, st):
        a = (st.get("actors") or {}).get("hero_crab") or {}
        if pick(st, "hero_crab").endswith("droop"): return "pile_droop"
        if a.get("blink"): return "pile_blink"
        return "pile"
    def finish_kw(self): return dict(vignette=.3, k_glow=.5)
    def life(self, f, st, state):
        lf = st.get("lf", 0)
        return dict(offs={"pile": (0, .8 * math.sin(lf / 11)), "hero": (0, .8 * math.sin(lf / 11))})


# ====================================================================== shot 18: the waterline, the small olive crab - four claws
class Shot18(Scene):
    sid = 18; ver = 4; pal = "dark"; states = ("look", "claw_wall", "four_clamp")
    groups = {"olive": "small_crab"}
    tone_ref = "claw_wall"
    def setup(self):
        cam = K.Cam((0.3, WY + 9.0, 7.4), (0.0, WY, 12.1), f=1330, cy=900, roll=0)       # high, looking down on the water by the wall
        def more(S): BK.wall_detail(S["B"], S["cam"], S["wall"], seed=31, drips=True, rivet_th=(-.25, .22, .05))
        return bucket_set(cam, (560, -500), "dark", caustic=.32, low_dark=.25, bail=False, gulls=False, refl_k=.3, light_dir=(.1, .55, 1), extra=more)
    def finish_kw(self): return dict(median=31, vignette=.2, k_glow=.35, warm=1.6)
    def actors(self, S, state):
        cam = S["cam"]
        x, z = 0.0, 12.4
        up = state != "look"
        ol = water_crab(x, z, 1.4, "olive", v3(x + .4, 0, 15), 8, sink=-.35,
                        eyes=dict(look=(0, .6) if not up else (.2, -.6), lid=.1 if state != "four_clamp" else 0, pupil=1.0 if state != "four_clamp" else .7,
                                  size=1.7, stalk=(.2, .9)),
                        claws={"R": dict(hand=(.8, .2, 1.2), dir=(.4, .3, .8), open=14), "L": dict(hand=(-.6, 0, 1.0), dir=(-.3, .1, .9), open=10)})
        if up:
            ol.claws["R"].update(stretch=False); grab_hand(ol, "R", v3(x, WY + 2.2, 15.0) * np.array([1, 1, 1]) if False else BK.wallp(math.atan2(x + .4, 14.9), WY + 1.5), k=1.1, close=10)
        op = paint(ol, cam, S, ink=9, detail=.9, rimk=.5, rimw=6)
        BK.cut_at_water(op, cam, [ol])
        groups = [("olive", [(op, {})])]
        # four crabs already in the water round him, all whole in frame, each with a normal claw: resting, open and rising, shut on a leg
        ring = [("rust", 23, -2.55, .35, "w"), ("brown", 21, 2.55, .35, "e"), ("brown", 24, -1.45, -2.25, "s"), ("rust", 25, 1.45, -2.25, "n")]
        legs_ol = [ol.leg_chain(i) for i in range(8)]
        for look, sd, dx, dz, tag in ring:
            pl = Plane()
            c = water_crab(x + dx, z + dz, 1.0, look, v3(x, 0, z), sd, sink=-.3,
                           eyes=dict(look=(0, 0), lid=.6 if state != "four_clamp" else .4, tilt=12 if state == "four_clamp" else 0, size=1.4, stalk=(0, .6)),
                           claws={"L": dict(hand=(-.6, 0, 1.0), dir=(.3, 0, .9), open=6, k=.75)})
            Bw = c.W((.58, -.06, .42))
            ch = min(legs_ol, key=lambda q: np.linalg.norm((q[2] + q[3]) * .5 - Bw)); tgt = ch[2] * .5 + ch[3] * .5
            if state == "look": c.claws["R"].update(hand=(.7, -.1, 1.0), dir=(.3, -.2, .9), open=8, k=1.5)
            elif state == "claw_wall": grab_hand(c, "R", Bw + (tgt - Bw) * .6 + v3(0, .9, 0), k=1.5, close=55)
            else: grab_hand(c, "R", tgt, k=1.5, close=4)
            c.paint(pl, cam, S["Lw"], sun=S["sun_w"], ink=11, detail=.9, shadow_plane=False)
            D.silhouette_rim(pl, (S["sun_s"][0] - 540, S["sun_s"][1] - 960), PAL["dark"]["rim"], width=5, k=.5)
            BK.cut_at_water(pl, cam, [c])
            groups.insert(0 if tag in ("n", "s") else len(groups), ("claw_" + tag, [(pl, {})]))
            where("s18 " + tag, cam, c=c.O, eye=c.W((.2, .4, .7)))
        where("s18", cam, ol=ol.O)
        return groups
    def plan_state(self, f, st):
        return "four_clamp" if f >= 1721 else ("claw_wall" if f >= 1677 else "look")
    def beat_state(self, f, st):
        if pick(st, "small_crab", "eyes.").endswith("flat"): return "four_clamp"
        return "claw_wall" if pick(st, "small_crab").endswith("claw_on_wall") else "look"
    def life(self, f, st, state):
        lf = st.get("lf", 0)
        out = dict(offs={"olive": (0, .8 * math.sin(lf / 9))}, alphas={}, own_marks=False)
        ov = st.get("overlays") or {}
        for e, d in (("n", (0, -1)), ("e", (1, 0)), ("s", (0, -1)), ("w", (-1, 0))):
            o = ov.get("claw_" + e)
            if st.get("beats"): p = float(o.get("p", 1.0)) if (o and o.get("on", True)) else 1.0
            else: p = max(0.0, min(1.0, (f - 1718) / 8)) ** 3 if f >= 1700 else 1.0
            p = min(1.0, p)
            out["alphas"]["claw_" + e] = 1.0
            out["offs"]["claw_" + e] = (d[0] * 30 * (1 - p), d[1] * 20 * (1 - p))      # the lunge in, small: they are already there
        if 1721 <= f < 1725 and not st.get("beats"): out["shake"] = ((-1) ** f * 6, 0)
        return out


# ====================================================================== shot 34: dawn, close under him - climbing past the marks into the sun
class Shot34(Scene):
    """v3 (lead review): close and low under the hero, big, climbing past I and II toward the rim, the dawn sun right behind his
    shell (rim light, glow, haze), lit warm from the front so he never goes black. Sincere: no gag."""
    sid = 34; ver = 4; pal = "dawn"; states = ("L", "R")
    tone_ref = "L"; fx_under = True
    groups = {"hero": "hero_crab"}
    def setup(self):
        cam = K.Cam((-2.4, 18.6, 8.2), (0.0, 25.8, 15.0), f=1000, cy=960, roll=-2)
        def more(S):
            BK.wall_detail(S["B"], S["cam"], S["wall"], seed=83, drips=True, rivet_th=(-.3, .02, .3))
            S["crab_sun"] = S["cam"].e + v3(2, 6, -10)
            S["Lw"] = unit(-cam.fwd + cam.r * .3 + cam.u * .2)      # the crab's warm front fill (bounce off the dawn water); the set keeps its own
        return bucket_set(cam, (560, 560), "dawn", caustic=.6, low_dark=.3, bail=False, gulls=True, refl_k=.6, light_dir=(.1, .6, 1),
                          Lw=(.15, .35, -1), extra=more)
    def finish_kw(self): return dict(k_glow=.55, bloom_k=.25, median=46)
    def mark_names(self): return ("I", "II")          # the slides would run through the caption band here
    def actors(self, S, state):
        cam = S["cam"]
        Rup = state == "R"
        hero = wall_crab(TALLY_TH + .015, 26.4, 1.9, "hero", 1, legs=K.climb_legs(.9 if Rup else .6, 1.0),
                         claws={"R": dict(hand=(.8, .4, 2.0 if Rup else 1.3), dir=(.3, .5, .9), open=14 if Rup else 40),
                                "L": dict(hand=(-.9, .4, 1.3 if Rup else 2.0), dir=(-.3, .5, .9), open=40 if Rup else 14)},
                         eyes=dict(look=(0, -1), lid=.15, tilt=0, size=1.45, stalk=(0, .6)))
        hp = paint(hero, cam, S, ink=12, detail=1.0, rimk=1.0, rimw=12, rimcol="#fff2c8")
        where("s34", cam, hero=hero.O, I=BK.wallp(*BK.MARKS["I"][0]), II=BK.wallp(*BK.MARKS["II"][0]), rim=BK.wallp(TALLY_TH, HB))
        return [("hero", [(hp, {})])]
    def plan_state(self, f, st): return "R" if ((f - 3288) // 8) % 2 else "L"
    def beat_state(self, f, st): return "L" if pick(st, "hero_crab").endswith("_L") else "R"
    def life(self, f, st, state):
        lf = st.get("lf", 0)
        return dict(offs={"hero": (0, 0 if st.get("beats") else -lf * .8)})


# ====================================================================== shot 35: worm's-eye at dawn - the kind look down
class Shot35(Scene):
    sid = 35; ver = 6; pal = "dawn"; states = ("look_up", "kind_down")
    groups = {"hero": "hero_crab", "crowd": "crowd"}
    def finish_kw(self): return dict(bloom_k=.22, k_glow=.6)
    def setup(self):
        cam = K.Cam((0.0, WY + 1.1, -6.0), (0.0, WY + 1.1 + 21 * math.tan(math.radians(22)), 15.0), f=760, cy=960, roll=1.5)
        return bucket_set(cam, (600, 200), "dawn", caustic=.5, low_dark=.4, bail=True, gulls=True, refl_k=.55)
    def actors(self, S, state):
        cam = S["cam"]
        th, y = wall_at_px(cam, 560, 700)
        kind = state == "kind_down"
        hero = wall_crab(th, min(y, HB - 2.5), 2.5, "hero", 1, up=(.45, -1, 0) if kind else (.15, 1, 0), legs=K.climb_legs(.7, .9),
                         eyes=dict(look=(0, 1) if kind else (0, -1), lid=.2 if kind else .3, tilt=0, size=1.4, stalk=(0, .4)),
                         claws={"R": dict(hand=(.9, .4, 1.5), dir=(.3, .5, .8), open=24), "L": dict(hand=(-.9, .4, 1.4), dir=(-.3, .5, .8), open=20)})
        hp = paint(hero, cam, S, ink=10, detail=.9, rimk=.8, rimw=8, rimcol="#fff4d0")
        pl = Plane(); cs = []
        for sx, look, sd in [(330, "olive", 8), (760, "brown", 21)]:
            wx, wz = water_at_px(cam, sx + (90 if sx < 540 else -70), 1600); P0 = v3(wx, 0, wz)
            c = water_crab(float(P0[0]), float(P0[2]), .3, look, v3(float(P0[0]) * .5, 0, 15), sd, sink=-.4,
                           eyes=dict(look=(0, -1), lid=.1, size=1.3, stalk=(0, 1.0)), claws={"R": dict(open=10), "L": dict(open=10)})
            cs.append(c)
        for c in sorted(cs, key=lambda c: -cam.depth(c.O)): c.paint(pl, cam, S["Lw"], sun=S["sun_w"], ink=10, detail=.6, shadow_plane=False)
        # (no water cut: the near pair sit in the foreground blur; a cut box shows at this distance)
        where("s35", cam, hero=hero.O, c0=cs[0].O, c1=cs[1].O)
        return [("hero", [(hp, {})]), ("crowd", [(pl, dict(blur=5, haze=.1))])]
    def plan_state(self, f, st): return "kind_down" if f >= 3384 else "look_up"
    def beat_state(self, f, st): return "kind_down" if pick(st, "hero_crab", "stalks.").endswith("kind_down") else "look_up"
    def life(self, f, st, state):
        lf = st.get("lf", 0)
        return dict(offs={"hero": (0, 1.2 * math.sin(lf / 10)), "crowd": (2 * math.sin(lf / 13), 1.5 * math.sin(lf / 9))})


# ====================================================================== shot 36: low, long lens across the bucket - over the rim, the puller's own mark
class Shot36(Scene):
    """v3 (lead review): a clean low view from the far side of the bucket on a long lens: the whole wall from the water to the rim.
    The hero big on the rim, going over it, silhouetted and rim-lit against the dawn sky; his marks (I, II, the slides) on the wall
    under him; the puller small at the bottom by the water, looking up, then scratching his own I. Worn wall, sky not clipped."""
    sid = 36; ver = 6; pal = "dawn"; states = ("reach|flat", "over|flat", "over|up", "over|scratch")
    groups = {"hero": "hero_crab", "pul": "puller"}
    tone_ref = "over|flat"; own_fx = True; fx_under = True
    TH = -.17
    def setup(self):
        th = self.TH
        cam = K.Cam((3.6, 8.8, -10.0), (R * math.sin(th), 18.0, R * math.cos(th)), f=1640, cy=960, roll=0)
        def more(S):
            BK.wall_detail(S["B"], S["cam"], S["wall"], seed=29, drips=True, rivet_th=(-.42, -.25, .02))
            S["crab_sun"] = S["cam"].e + v3(-3, 4, -12)
            S["Lw"] = unit(-cam.fwd + cam.u * .5 + cam.r * .2)
        return bucket_set(cam, (470, 150), "dawn", caustic=.9, low_dark=.45, bail=False, gulls=True, refl_k=.55, light_dir=(-.2, .5, 1),
                          haze_top=.24, extra=more)
    def finish_kw(self): return dict(k_glow=.6, bloom_k=.22, median=42)
    def mark_names(self): return ("I", "II", "slide_a", "slide_b", "pullerI")
    def actors(self, S, state):
        cam = S["cam"]; hs, ps = state.split("|")
        over = hs == "over"
        # on the inside of the wall at the top, back to us; going over = the front tips out past the rim (a new drawing)
        hero = wall_crab(TALLY_TH, HB - (.4 if over else 1.9), 2.4, "hero", 1, legs=K.climb_legs(1.0 if over else .8, 1.0),
                         eyes=dict(look=(0, -1), lid=.2, size=1.4, stalk=(0, .6)),
                         claws={"R": dict(hand=(.9, .6, 1.9), dir=(.3, .6, .8), open=18), "L": dict(hand=(-.9, .6, 1.8), dir=(-.3, .6, .8), open=18)})
        if over:
            out = v3(math.sin(TALLY_TH), 0, math.cos(TALLY_TH)); a = .7
            ez = unit(hero.ez * math.cos(a) + out * math.sin(a)); ey = unit(hero.ey - (hero.ey @ ez) * ez)
            hero.ez, hero.ey = ez, ey; hero.ex = unit(np.cross(ey, ez))
            hero.O = hero.O + v3(0, .5, 0) + out * .5
        hp = paint(hero, cam, S, ink=12, detail=1.0, rimk=1.0, rimw=12, rimcol="#fff2c8")
        tp, yp = BK.MARKS["pullerI"][0]
        mx, mz = (R - 1.6) * math.sin(tp + .05), (R - 1.6) * math.cos(tp + .05)
        scr = ps == "scratch"; flat = ps == "flat"
        pul = water_crab(mx, mz, 2.3, "puller", cam.e if not scr else BK.wallp(tp, yp), 5, sink=-.35, big_claw=1.3, HD=.3,
                         eyes=dict(look=(0, .3) if flat else ((0, -1) if not scr else (.4, -.6)), lid=.58 if flat else (.1 if not scr else .3), tilt=0, size=1.5,
                                   stalk=(0, .2) if flat else (0, 1.0), iris="#3a1a12"),
                         claws={"R": dict(hand=(.7, .1, 1.1), dir=(.2, .2, 1), open=10), "L": dict(hand=(-.6, 0, 1.0), dir=(-.1, .1, 1), open=8, k=.62)})
        if scr: grab_hand(pul, "R", BK.wallp(tp + .045, 8.1, R - .3), k=1.3, close=4)      # beside the end of his mark, not over it
        pp = paint(pul, cam, S, ink=11, detail=.9, rimk=.6, rimw=6)
        BK.cut_at_water(pp, cam, [pul])
        where("s36", cam, hero=hero.O, pul=pul.O, pI=BK.wallp(tp, yp), I=BK.wallp(*BK.MARKS["I"][0]), rim=BK.wallp(TALLY_TH, HB))
        return [("pul", [(pp, {})]), ("hero", [(hp, {})])]
    def plan_state(self, f, st):
        if f < 3502: return "reach|flat"
        return "over|" + ("scratch" if f >= 3568 else ("up" if f >= 3554 else "flat"))
    def beat_state(self, f, st):
        h = "over" if pick(st, "hero_crab").endswith("rim_over") else "reach"
        p = pick(st, "puller"); ps = "scratch" if p.endswith("claw_wall") else ("up" if p.endswith("lookup") else "flat")
        if h == "reach" and ps != "flat": h = "over"
        return h + "|" + ps
    def life(self, f, st, state):
        lf = st.get("lf", 0)
        out = dict(offs={"hero": (0, -8 * _ease((f - 3502) / 12) if f >= 3502 else 0), "pul": (0, .8 * math.sin(lf / 9))},
                   fx_alpha=.72 + .3 * _ease((f - 3500) / 40))      # the dawn rises slowly from the climb to the cut
        return out


# ====================================================================== shot 37: profile on the rim - the last claw slips off
class Shot37(Scene):
    sid = 37; ver = 4; pal = "dawn"; states = ("calm|open", "calm|clamp")
    groups = {"hero": "hero_crab", "olive": "olive_claw"}
    def setup(self):
        cam = K.Cam((0.0, HB + 1.4, 9.4), (0.0, HB + .9, 15.1), f=760, cy=540, roll=0)
        def more(S):
            BK.wall_detail(S["B"], S["cam"], S["wall"], seed=23, drips=True, rivet_th=(-.3, .28))
            BK.wall_detail(S["B"], S["cam"], S["wall"], seed=25, drips=True, rivet_th=(-.15, .12))
            BK.wall_detail(S["B"], S["cam"], S["wall"], seed=27, drips=True, rivet_th=(.4, -.45))
        def more2(S):
            more(S); S["crab_sun"] = S["cam"].e + v3(8, 14, -20)
            S["Lw"] = unit(-cam.fwd + cam.u * .6 + cam.r * .4)      # warm dawn fill on the crabs from the open side
        return bucket_set(cam, (840, 230), "dawn", caustic=1.2, low_dark=.7, bail=False, gulls=True, refl_k=.5, light_dir=(.35, .6, 1),
                          Lw=(.3, .75, -.8), extra=more2)
    def finish_kw(self): return dict(median=56, k_glow=.7, bloom_k=.25)
    def actors(self, S, state):
        cam = S["cam"]; hs, cs_ = state.split("|")
        clamp = cs_ == "clamp"
        hero = rim_crab(.035, 1.5, "hero", 1, face_out=-math.pi / 2, lift=.42,
                        eyes=dict(look=(-1, 0), lid=.35, tilt=0, size=1.4, stalk=(0, .5)),
                        claws={"R": dict(hand=(.8, .1, 1.2), dir=(.3, .1, .9), open=8), "L": dict(hand=(-.8, .1, 1.1), dir=(-.3, .1, .9), open=8)})
        hp = paint(hero, cam, S, ink=12, detail=1.0, rimk=.9, rimw=10, rimcol="#fff4d0")
        # the olive crab climbing just under the rim on the inside: a real claw (normal length) rising to his rear leg, then shut on it
        rear = min([hero.leg_chain(i) for i in (3, 7)], key=lambda c: cam.pt(c[3])[0])
        tgt = rear[2] * .45 + rear[3] * .55
        tho = math.atan2(tgt[0], tgt[2]) - .05
        ol = wall_crab(tho, HB - 3.85, 1.25, "olive", 8, up=(-.25, 1, 0), legs=K.climb_legs(.6, .9),
                       eyes=dict(look=(.3, -1), lid=.55, size=1.4, stalk=(0, .7)),
                       claws={"L": dict(hand=(-.7, .2, 1.3), dir=(-.3, .4, .8), open=8, k=.75)})
        if clamp: grab_hand(ol, "R", tgt, k=2.1, close=4)
        else:
            B0 = ol.W((.58, -.06, .42)); grab_hand(ol, "R", B0 + (tgt - B0) * .8 + v3(0, -.25, 0), k=2.1, close=46)
        op = paint(ol, cam, S, ink=12, detail=1.0, rimk=.7, rimw=8, rimcol="#fff4d0")
        where("s37", cam, hero=hero.O, ol=ol.O, tgt=tgt, hand=ol.claw_geo("R")["Hc"], oleye=ol.W((.2, .4, .7)), olfront=ol.W((0, 0, 1)))
        return [("olive", [(op, {})]), ("hero", [(hp, {})])]
    def plan_state(self, f, st):
        return "calm|clamp" if 3648 <= f < 3713 else "calm|open"
    def beat_state(self, f, st): return "calm|clamp" if pick(st, "olive_claw").endswith("clamped") else "calm|open"
    def life(self, f, st, state):
        lf = st.get("lf", 0)
        if st.get("beats"): return dict(offs={"hero": (0, .6 * math.sin(lf / 12))})
        if f < 3655: dy = 260 * (1 - _ease((f - 3625) / 30)) if f >= 3625 else 420
        elif f < 3717: dy = 0
        else: dy = 420 * _ease((f - 3717) / 12)
        return dict(offs={"olive": (0, dy), "hero": (0, .6 * math.sin(lf / 12))})


SCENES = {s.sid: s for s in (Shot8(), Shot9(), Shot10(), Shot11(), Shot12(), Shot13(), Shot14(), Shot15(), Shot16(), Shot18(), Shot34(), Shot35(), Shot36(), Shot37())}
SHOTS = {sid: (lambda sc: (lambda c, f, st: sc.draw(c, f, st)))(sc) for sid, sc in SCENES.items()}


# ---------------------------------------------------------------------- previews and baking from the command line
def preview(sid, states=None):
    os.makedirs(PREV, exist_ok=True)
    sc = SCENES[sid]
    mp = os.path.join(BK.CACHE, "marks_%s_%s.json" % (sc.sid, BK.bake_key(sc.sid, "marks", sc.ver)))
    if os.path.exists(mp): os.remove(mp)
    if hasattr(sc, "_marks"): del sc._marks
    if sc.tone_ref and os.path.exists(sc._prm_path()): os.remove(sc._prm_path())
    if sc.tone_ref and states and sc.tone_ref not in states: states = [sc.tone_ref] + list(states)
    for state in (states or sc.states):
        pm = BK._paths(BK.bake_key(sc.sid, state, sc.ver))[3]
        if os.path.exists(pm): os.remove(pm)          # a preview always rebakes
        BK._MEM.pop(BK.bake_key(sc.sid, state, sc.ver), None)
        Lr = sc.layers(state)
        sf = skia.Surface(1080, 1920); c = sf.getCanvas(); c.clear(skia.ColorBLACK)
        BK.draw_state(c, Lr, marks=sc.marks())
        out = os.path.join(PREV, "s%s_%s.png" % (sid, state.replace("|", "-"))); sf.makeImageSnapshot().save(out, skia.kPNG); print("wrote", out)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] in ("preview", "bake"):
        ids = [int(x) for x in a[1:] if x.isdigit()] or sorted(SCENES)
        st = [x for x in a[1:] if not x.isdigit()] or None
        for i in ids:
            if a[0] == "preview": preview(i, st)
            else:
                for s in SCENES[i].states: SCENES[i].layers(s); print("baked", i, s)
