"""cutil_C.py - Artist C's shot helpers for dog_farmer (shots_C.py 24-27, 35-51; copied from fish_market C).
Beats: read BOTH st["actors"][id]["drawing"] and "drawing_b" + "blend" (blend >= .5 = drawing_b on screen); fall back to the
shot list's beat frames when the beats file does not name the drawing (genius_habits lesson)."""
import sys, os, math, contextlib
import numpy as np, skia, cv2
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import cast_C as C
from cast_C import K, D
import dog_cast as DC

W, H = 1080, 1920

@contextlib.contextmanager
def cam(c, st, drift=(0.0, 0.0), min_scale=1.0):
    """scenelib.camera with a floor on the scale and over-scan for any pan (never an empty edge), plus a slow drift (px over the shot)"""
    import scenelib as L
    cm = dict((st.get("camera") or {}))
    px, py = float(cm.get("pan_x") or 0.0), float(cm.get("pan_y") or 0.0)
    lf, n = st.get("lf", 0), max(1, st.get("f1", 1) - st.get("f0", 0))
    dx, dy = drift[0] * (lf / n - .5), drift[1] * (lf / n - .5)
    need = 1.0 + 2 * max(abs(px + dx) / W, abs(py + dy) / H) + .002
    sc = max(float(cm.get("scale", 1.0)), min_scale, need)
    cm.update(scale=sc, pan_x=px + dx, pan_y=py + dy)
    with L.camera(c, dict(st, camera=cm)):
        yield

def beat_frame(st, n, default):
    try:
        b = st["shot"].get("beats", [])
        return int(b[n]["frame"]) if n < len(b) else default
    except Exception:
        return default

def swapped(st, actor, names, frame, f):
    """True once `actor` shows one of `names`: drawing_b with blend >= .5, or drawing; else (no beats naming it) f >= frame"""
    a = (st.get("actors") or {}).get(actor) or {}
    d, db, bl = str(a.get("drawing") or ""), str(a.get("drawing_b") or ""), float(a.get("blend") or 0.0)
    cur = db if (db and bl >= .5) else d
    known = any(n in d or n in db for n in names) or (st.get("beats") and (d or db))
    if any(n in cur for n in names): return True
    if st.get("beats") and known and any(n in d or n in db for n in names): return False
    return f >= frame

_LATCH = {}
_TL = []
def latched(st, actor, names, frame, f):
    """swapped(), but held: True from the FIRST frame of the shot where the swap lands, on every frame after it (an overshoot key that
    dips back under .5 popped the old drawing back for one frame - critic MOT-01). The landing frame stays where the beats put it."""
    f0, f1 = int(st.get("f0", 0)), int(st.get("f1", 0))
    key = (f0, actor, tuple(names), frame)
    if key not in _LATCH:
        if not _TL:
            import timeline as T
            _TL.append(T.Timeline())
        first = None
        for g in range(f0, max(f0 + 1, f1)):
            if swapped(_TL[0].state(g), actor, names, frame, g): first = g; break
        _LATCH[key] = max(first, frame) if first is not None else frame     # never earlier than the shot's own landing frame
    return f >= _LATCH[key]

def blend_of(st, actor, name):
    a = (st.get("actors") or {}).get(actor) or {}
    if str(a.get("drawing_b") or "") == name: return max(0.0, min(1.0, float(a.get("blend") or 0.0)))
    if str(a.get("drawing") or "") == name: return 1.0
    return None

def blink(st, actor, f, starts=()):
    a = (st.get("actors") or {}).get(actor) or {}
    if a.get("blink"): return True
    return any(s <= f < s + 3 for s in starts)

def ease_io(t):
    t = min(1.0, max(0.0, t)); return t * t * (3 - 2 * t)

def prog(f, start, n, fn=ease_io):
    return fn((f - start) / float(n))

def front_alpha(layers, blur_k=1.0):
    """the alpha of everything in front of the first (plate) layer, blurred as composed"""
    import cv2
    a = np.zeros((H, W), np.float32)
    for pl, kw in layers[1:]:
        x = pl.a
        if kw.get("blur"): x = cv2.GaussianBlur(x, (0, 0), kw["blur"] * blur_k)
        a = a + x * (1 - a)
    return np.clip(a, 0, 1)

def step_states(name, builder, grid, deps, v=1, median=34.0, ref=None, cap_med=None, split=False, fixed=None, extra=None, keep=.75, deep=False, bk_box=None):
    """{key: kwargs}: one finished picture per key; ONE grade measured on the reference key (default the first) and fixed"""
    def make():
        out = {}; keys = list(grid); bk = None
        if ref is not None: keys.remove(ref); keys = [ref] + keys
        prm = tuple(fixed) if fixed is not None else None      # fixed: a set grade (black, gamma) for very bright snow pictures, where the
        for k in keys:                                          # median fit would crush the black crow (the gamma clamp)
            res = builder(**grid[k])
            ly, Lp, oc = res[:3]; km = res[3] if len(res) > 3 else None
            if prm is None:
                img, p2 = C.finish(ly, Lp, None, median=median, occl=oc)
                prm = (min(p2[0], .05), min(max(p2[1], .45), 2.6))
                if tuple(prm) != tuple(p2): img, _ = C.finish(ly, Lp, prm, median=median, occl=oc)
            else:
                img, _ = C.finish(ly, Lp, prm, median=median, occl=oc)
            if km is not None and keep:
                # (A's crow fix) the crow's own blue-black and violet sheen: the painted colours under the same fixed grade, WITHOUT the
                # warm light pass / warm darks, mixed back in inside its mask, so it never goes brown under the warm grade
                true = D.soften(C.grade_fixed(np.clip(D.compose(ly), 0, 1), prm), .3, 1.0)
                am = cv2.GaussianBlur(np.clip(km, 0, 1).astype(np.float32), (0, 0), 1.5)[..., None] * keep
                img = img * (1 - am) + true * am
            if deep:
                # (fish critic GRADE-01) the black point per channel, measured once on the reference drawing: the darkest 2 % of each
                # channel lands near 12/255, so the blacks are deep and neutral (not lifted brown); the same levels for every drawing
                if bk is None:
                    if bk_box:      # measure where the shot camera shows (critic GRADE-01): no vignetted edges, no caption band rows
                        x0, y0, x1, y1 = bk_box; reg = img[y0:y1, x0:x1]
                        reg = np.concatenate([reg[:max(0, 1290 - y0)], reg[max(0, 1440 - y0):]], 0)
                        bk = np.clip(np.percentile(reg.reshape(-1, 3)[::5], 2, axis=0) - .03, 0, .45).astype(np.float32)
                    else:
                        bk = np.clip(np.percentile(img.reshape(-1, 3)[::7], 2, axis=0) - .045, 0, .45).astype(np.float32)
                img = np.clip((img - bk) / (1 - bk), 0, 1)
            out[k] = C.rgba8(img)
            if split: out[k + "__front"] = C.sprite_of(img, front_alpha(ly), pad=3)
        return out
    return C.kept(name, make, deps=deps, v=v, fixed=repr(fixed), extra=repr(extra) + (repr(bk_box) if bk_box else ""), keep=keep, **(dict(deep=2) if deep else {}))

def source_tag(c, st, f, oid):
    """screen-fixed tag: on from its entrance (at_frame, slid in 10 f) or from the cut (from_cut); drawn OUTSIDE the camera"""
    shot = st["shot"]; o = (st.get("overlays") or {}).get(oid); p = None; text = None
    for ov in shot.get("overlays", []) or []:
        if ov.get("id") == oid:
            text = ov.get("text")
            if o and o.get("on"): p = float(o.get("p", 1.0) or 0.0)
            if o is not None:   # readable by the shot's first word: slid in over 8 f from the cut (the beats' ramp lands ~30 f late, critic MIN-01)
                p = max(p or 0.0, prog(f, int(st.get("f0", f)), 8))
            elif ov.get("from_cut"): p = 1.0
            elif ov.get("at_frame") is not None: p = prog(f, int(ov["at_frame"]), 10) if f >= int(ov["at_frame"]) else 0.0
    if not text or not p or p <= 0: return
    DC.source_tag(c, text, min(1.0, p))

def snow_fall(c, f, box, n=60, seed=1, size=(3, 7), speed=(2.0, 4.5), col=(1, 1, 1, .85), drift=.6):
    """live falling snow (vector dots, cheap): wraps inside box"""
    x0, y0, x1, y1 = box; r = np.random.default_rng(seed)
    xs, ys, ss, vs, ph = r.uniform(x0, x1, n), r.uniform(y0, y1, n), r.uniform(*size, n), r.uniform(*speed, n), r.uniform(0, 6.28, n)
    pt = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*col))
    for i in range(n):
        y = y0 + (ys[i] - y0 + vs[i] * f) % (y1 - y0)
        x = x0 + (xs[i] - x0 + 14 * math.sin(f * .03 * drift + ph[i])) % (x1 - x0)
        pt.setAlphaf(col[3] * (.5 + .5 * (ss[i] - size[0]) / (size[1] - size[0] + 1e-6)))
        c.drawCircle(float(x), float(y), float(ss[i]), pt)

def motes(c, f, box, n=30, seed=3, col=(1, .9, .75, .5)):
    x0, y0, x1, y1 = box; r = np.random.default_rng(seed)
    pt = skia.Paint(AntiAlias=True)
    for i in range(n):
        bx, by, ph, rr = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(0, 6.28), r.uniform(1.5, 3.5)
        x = bx + 18 * math.sin(f * .02 + ph); y = by - (f * .4 + ph * 30) % (y1 - y0) * .25
        pt.setColor4f(skia.Color4f(col[0], col[1], col[2], col[3] * (.5 + .5 * math.sin(f * .05 + ph))))
        c.drawCircle(float(x), float(y), rr, pt)
