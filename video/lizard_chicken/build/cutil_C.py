"""cutil_C.py - Artist C's finishing and per-frame helpers for lizard_chicken (shots_C.py; copied from friends C 2026-12-13).
One finished picture per drawing state; ONE fixed grade per shot, fitted on the shot's reference state and stored on disk; the painted
colours of key objects mixed back in (keep_mix); dark pixels pulled toward their own grey (neutral darks, dog B lesson); one per-channel
black level measured on the reference state inside the area the camera shows (dog C lesson). Then per frame: pick the state from a
latched swap ladder (no pop-backs), draw it through the shot camera with a slow drift, add the screen-fixed tag outside the camera."""
import sys, os, math, json, hashlib
import numpy as np, cv2, skia

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import lizard_cast as MC
import shotutil as U
from lizard_cast import D

W, H = 1080, 1920
CACHE = os.path.join(HERE, "cache_C")
KP = MC.Keeper(CACHE, "l1", files=[os.path.join(HERE, "cast_C.py"), os.path.join(HERE, "cutil_C.py")])


def neutral_darks(img, knee=.2, k=.85):
    """pull every pixel below a luma knee toward its own grey (red- or blue-tinted floors failed the critic in dog_farmer)"""
    l = D.lum(img)[..., None]; t = (np.clip(1 - l / knee, 0, 1) ** 1.2) * k
    return np.clip(img + (l - img) * t, 0, 1)


def raw_of(st):
    """the composed picture before the light pass: st = dict(layers=[(Plane, opts)], L=..., occl=..., keep=[mask...])"""
    img = D.compose(st["layers"])
    if st.get("expo"): img = img * float(st["expo"])     # a whole-picture light step (the room dims)
    sh = st.get("shade")                       # (y0, y1, rgb, k): a soft cool multiply across a band (caption field, shadowed ground)
    if sh is not None:
        y0, y1, col, k = sh[:4]; ds = sh[4] if len(sh) > 4 else 0.0
        m = np.zeros((H, W), np.float32); m[y0:y1] = 1; m = cv2.GaussianBlur(m, (0, 0), 40)[..., None] * k
        if ds:                                 # desaturate first: a warm prop (the orange quilt) under a red word must go cool, not brown
            lum = (img @ np.array([.299, .587, .114], np.float32))[..., None]
            img = img + (lum - img) * (m / max(k, 1e-3)) * ds
        img = img * (1 - m + m * np.asarray(col, np.float32))
    return img


def lift_rows(img, lifts):
    """(y0, y1, rgb, k): a soft additive lift of a full-width dark band, on the finished picture (no black bars at the frame edges)"""
    for y0, y1, col, k in lifts or ():
        m = np.zeros((H, W), np.float32); m[max(0, y0):y1] = 1; m = cv2.GaussianBlur(m, (0, 0), 14)[..., None] * k
        img = np.clip(img + m * np.asarray(col, np.float32) * (1 - np.clip(img.max(axis=2, keepdims=True) * 5, 0, 1)), 0, 1)
    return img


def finish_state(st, prm, bk=None, keep=.75, knee=.2):
    raw = raw_of(st)
    img = MC.finish(raw, st["L"], prm, st.get("occl"))
    km = st.get("keep")
    if km is not None and keep:
        img = MC.keep_mix(img, raw, km, keep, prm=prm)
    img = neutral_darks(img, knee)
    if bk is not None:
        img = np.clip((img - bk) / (1 - bk), 0, 1)
    return lift_rows(img, st.get("lift"))


def black_level(img, box=(70, 230, 1010, 1580), off=.045):
    x0, y0, x1, y1 = box; reg = img[y0:y1, x0:x1]
    reg = np.concatenate([reg[:max(0, 1290 - y0)], reg[max(0, 1440 - y0):]], 0).reshape(-1, 3)[::3]
    return np.clip(np.percentile(reg, 2, axis=0) - off, 0, .45).astype(np.float32)


class ShotBake:
    """states for one shot. builders: {state: fn() -> dict(layers, L, occl, keep)}; ref: the state the grade and black level are
    measured on; fixed: a set (black, gamma) instead of the fit (bright sets); median: the fit target; box: where the camera shows."""
    def __init__(self, name, builders, ref, fixed=None, median=36.0, box=(70, 230, 1010, 1580), off=.045, keep=.75, knee=.2, v="1",
                 extra=()):
        self.name, self.b, self.ref, self.fixed, self.median, self.box, self.off = name, builders, ref, fixed, median, box, off
        self.keep, self.knee, self.v, self.extra = keep, knee, v, extra
        self._cal = None
        self.items = {}

    def _src(self):
        return "".join(MC._deep_src(f) for f in self.b.values())

    def cal(self):
        """(prm, bk) for the shot: measured once on the reference state, stored as json"""
        if self._cal is not None: return self._cal
        def make():
            st = self.b[self.ref]()
            raw = raw_of(st)
            if self.fixed is not None: prm = list(self.fixed)
            else:
                lp = MC.light_pass(raw, st["L"], st.get("occl"))
                prm = MC.grade_clamp(MC.grade_params(lp, self.median))
            img = finish_state(st, prm, None, self.keep, self.knee)
            bk = black_level(img, self.box, self.off)
            return dict(prm=[float(v) for v in prm], bk=[float(v) for v in bk])
        v = KP.json("cal_%s" % self.name, make, self.v, self.fixed, self.median, self.box, self.off, self.keep, self.knee, self._src(),
                    repr(self.extra))
        self._cal = (v["prm"], np.array(v["bk"], np.float32))
        return self._cal

    def item(self, state):
        if state in self.items: return self.items[state]
        prm, bk = self.cal()
        fn = self.b[state]
        def make():
            st = fn()
            img = finish_state(st, prm, bk, self.keep, self.knee)
            if st.get("cut") is not None:                       # a sprite cut from the FULL finished picture (crab C lesson)
                return MC.sprite_of(img, np.clip(st["cut"], 0, 1).astype(np.float32), pad=3)
            return img
        it = KP.kept("%s_%s" % (self.name, state), make, self.v, list(prm), [float(x) for x in bk], self._src(), repr(self.extra))
        self.items[state] = it
        return it

    def image(self, state):
        """the finished float picture (for checks)"""
        img, _ = self.item(state)
        a = img.toarray(colorType=skia.kRGBA_8888_ColorType)
        return a[..., :3].astype(np.float32) / 255


def draw(c, st, item, drift=(0.0, 0.0), min_scale=1.0, alpha=1.0):
    with U.cam(c, st, drift, min_scale):
        MC.put(c, item, alpha=alpha)


def ladder(st, f, steps):
    """steps: [(state, actor, names, frame)] in story order after the first state; returns the last one that has latched (held)"""
    cur = steps[0][0]
    for s in steps[1:]:
        state, actor, names, frame = s
        if U.latched(st, actor, names, frame, f): cur = state
    return cur


def tags(c, st, f):
    for ov in st["shot"].get("overlays", []) or []:
        if ov.get("kind") == "source_tag" or "tag" in str(ov.get("id", "")):
            U.tag(c, st, f, ov["id"])


def plane_from(img, a=None):
    p = D.Plane(); p.a = np.ones((H, W), np.float32) if a is None else a.astype(np.float32)
    p.rgb = (img * p.a[..., None]).astype(np.float32); return p
