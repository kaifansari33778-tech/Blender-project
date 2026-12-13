"""shotutil.py - pipeline helpers for every artist's shot module (lizard_chicken). Director, 2026-12-13 (copied from video/friends/build).
Copied from video/old_mountain/build/shotutil.py (itself kept from dog_farmer) with lift_rows / neutral_darks (old_mountain cutil_C.py)
and the ghost scan (old_mountain work/B/ghostscan.py) added. Import read-only:
    import shotutil as U
What is here (each one is a lesson from an earlier video):
  cam(c, st, drift, min_scale)        scenelib.camera with a scale floor and over-scan for pans (never an empty edge, crab lesson)
  swapped / latched                   a beat's drawing swap, HELD from its landing frame on (dog_farmer: no one-frame pop-backs)
  blend_of, blink, beat_frame         read the beats file or fall back to the shot list's beat frames (genius lesson: read drawing_b + blend)
  ease_io, prog                       eased progress
  consts_key(globals())               hash of a module's UPPER-CASE constants: an edit to a camera or placement re-bakes (dog_farmer A)
  bake_key(*files, extra=...)         the cast hash (lizard_cast.py + depthlight.py) + your own files + the shot constants (fish lesson)
  arr_cache(keeper, name, fn, *extra) float arrays kept on disk under the same key rule
  chest_up(hy, r)                     the body's bottom in head radii so the torso runs off the frame bottom (no knees, no boots)
  tag(c, st, f, oid)                  the screen-fixed source tag, drawn OUTSIDE the camera, with an explicit out frame (lead's tag frames)
  band_hits(alpha, st)                pixels of a key layer (face, hands, rope knot, key, phone) inside the caption band y 1290-1440 THROUGH the shot camera
  blacks(img, box)                    luma p0.5 (<= 13) and the darkest 2 % per channel (< 20), measured on what the camera shows
  flat_gate(img)                      the largest flat single-colour region as a share of the frame (< 4 %)
  pop_scan(fn, f0, f1)                frames where a drawing id goes A -> B -> A within 3 frames (run before the join)
  ghost_scan(frames, f0)              frames that are a DISSOLVE of their neighbours (a pose at one partial alpha): old_mountain lesson, run on every sheet
  neutral_darks(img), lift_rows(img, lifts)   pull tinted darks to grey; lift full-width dark edge rows in the shot's own shade colour
  red_field(img, x0, x1)              mean luma behind the caption band (y 1290-1440) for red-word shots: pass < 90, and not warm
"""
import os, sys, math, glob, hashlib, contextlib
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import lizard_cast as MC

W, H = 1080, 1920
CAP = (1290, 1440)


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
    """swapped(), but held: True from the FIRST frame of the shot where the swap lands, on every frame after it (dog_farmer: an overshoot
    key dipping back under .5 popped the old drawing back for one frame in shots 38 and 39). Never earlier than the shot's own frame."""
    f0, f1 = int(st.get("f0", 0)), int(st.get("f1", 0))
    key = (f0, actor, tuple(names), frame)
    if key not in _LATCH:
        if not _TL:
            import timeline as T
            _TL.append(T.Timeline())
        first = None
        for g in range(f0, max(f0 + 1, f1)):
            if swapped(_TL[0].state(g), actor, names, frame, g): first = g; break
        _LATCH[key] = max(first, frame) if first is not None else frame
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


def consts_key(g):
    """a hash of every UPPER-CASE constant in the module globals g (tuples, dicts, numbers, strings): pass globals()"""
    items = sorted((k, repr(v)) for k, v in g.items() if k.isupper() and isinstance(v, (tuple, list, dict, int, float, str)))
    return hashlib.sha1(repr(items).encode()).hexdigest()[:12]


def bake_key(*files, extra=""):
    """THE BAKE KEY (fish + dog lessons): lizard_cast.py's hash + depthlight.py + your own files + the shot constants (extra)"""
    return MC._filehash(MC.__file__, MC.D.__file__, *files) + hashlib.sha1(repr(extra).encode()).hexdigest()[:8]


_ARR = {}
def arr_cache(keeper, name, fn, *extra):
    """a float array kept as .npy (float16) in keeper.folder, keyed like Keeper.kept (source of fn + keeper.lib + extra)"""
    key = hashlib.sha1((name + MC._deep_src(fn) + keeper.lib + repr(extra)).encode()).hexdigest()[:14]
    if key in _ARR: return _ARR[key]
    path = os.path.join(keeper.folder, "arr_%s__%s.npy" % (name, key))
    if os.path.exists(path): a = np.load(path).astype(np.float32)
    else:
        a = np.asarray(fn(), np.float32)
        for old in glob.glob(os.path.join(keeper.folder, "arr_%s__*.npy" % name)):
            try: os.remove(old)
            except OSError: pass
        tmp = path[:-4] + ".%d.tmp.npy" % os.getpid(); np.save(tmp, a.astype(np.float16)); os.replace(tmp, path)
    _ARR[key] = a
    return a


def chest_up(hy, r):
    """bottom= value (in head radii) that runs the body off the frame bottom: no knees, no boots (dog_farmer framing lesson)"""
    return (1990 - hy) / r


def tag(c, st, f, oid):
    """screen-fixed source tag: on from its entrance (at_frame, slid in 10 f) or from the cut (from_cut), out (10 f fade) after out_frame
    when the shot list gives one (the lead's tag frames: 'Rözer et al., 2020' 4098-4251, 'Dunbar, 2018' 4616-4727, each ending on the
    cut that ends its claim). Draw it OUTSIDE the camera."""
    shot = st["shot"]; text = None; p = 0.0; alpha = 1.0
    for ov in shot.get("overlays", []) or []:
        if ov.get("id") != oid: continue
        text = ov.get("text")
        if ov.get("from_cut"): p = 1.0
        elif ov.get("at_frame") is not None:
            a0 = int(ov["at_frame"])
            p = 1.0 if ov.get("no_slide") and f >= a0 else (prog(f, a0, 10) if f >= a0 else 0.0)
        if ov.get("out_frame") is not None:
            alpha = 1.0 - prog(f, int(ov["out_frame"]), 10)
    if not text or p <= 0 or alpha <= 0: return
    if alpha < .999:
        import skia
        c.saveLayerAlpha(None, int(255 * alpha)); MC.source_tag(c, text, min(1.0, p)); c.restore()
    else:
        MC.source_tag(c, text, min(1.0, p))


def band_hits(alpha, st=None, thr=.5):
    """how many pixels of a key layer (alpha, full frame, drawn in WORLD space) land in the caption band y 1290-1440 after the shot camera
    (scale about cx, cy). Run it at the shot's LARGEST scale (push-in end). Returns the count; 0 is the pass."""
    a = np.asarray(alpha, np.float32)
    if st is not None and st.get("camera"):
        cm = st["camera"]; s = float(cm.get("scale", 1.0)); cx, cy = float(cm.get("cx", 540)), float(cm.get("cy", 960))
        M = np.float32([[s, 0, cx - s * cx + float(cm.get("pan_x") or 0)], [0, s, cy - s * cy + float(cm.get("pan_y") or 0)]])
        a = cv2.warpAffine(a, M, (W, H))
    return int((a[CAP[0]:CAP[1]] > thr).sum())


def blacks(img, box=(60, 210, 1020, 1600)):
    """img float rgb 0..1 or uint8, full frame AS THE CAMERA SHOWS IT. Measured inside box, caption band rows removed (dog_farmer: measure
    on the area the camera shows). Returns (luma p0.5 in 0-255, darkest 2 % per channel in 0-255, tint = max-min of those). Pass:
    luma <= 13, every channel < 20, tint small (neutral, not red or blue)."""
    x = np.asarray(img); x = x.astype(np.float32) / (255.0 if x.dtype == np.uint8 else 1.0)
    x0, y0, x1, y1 = box; reg = x[y0:y1, x0:x1]
    reg = np.concatenate([reg[:max(0, CAP[0] - y0)], reg[max(0, CAP[1] - y0):]], 0).reshape(-1, 3)
    luma = reg @ np.float32([.2126, .7152, .0722])
    p = float(np.percentile(luma, .5) * 255)
    ch = np.percentile(reg, 2, axis=0) * 255
    return round(p, 1), [round(float(v), 1) for v in ch], round(float(ch.max() - ch.min()), 1)


def flat_gate(img, tol=3):
    """the largest 4-connected region of one colour (within tol/255 per channel after a 3 px blur) as a share of the frame; pass < .04"""
    x = np.asarray(img); x = (x * 255).astype(np.uint8) if x.dtype != np.uint8 else x
    q = (cv2.GaussianBlur(x, (0, 0), 1.5) // max(1, tol)).astype(np.int32)
    lab = q[..., 0] * 65536 + q[..., 1] * 256 + q[..., 2]
    best = 0
    for v in np.unique(lab)[:4096]:
        m = (lab == v).astype(np.uint8)
        if m.sum() <= best: continue
        n, cc, stats, _ = cv2.connectedComponentsWithStats(m, connectivity=4)
        if n > 1: best = max(best, int(stats[1:, cv2.CC_STAT_AREA].max()))
    return best / float(x.shape[0] * x.shape[1])


def pop_scan(drawing_at, f0, f1, actors):
    """drawing_at(f) -> {actor: drawing id}. Returns [(frame, actor, a, b)] where a drawing goes A -> B -> A within 3 frames (a pop-back)."""
    seq = {a: [] for a in actors}
    for f in range(f0, f1):
        d = drawing_at(f)
        for a in actors: seq[a].append(d.get(a))
    bad = []
    for a, s in seq.items():
        for i in range(1, len(s) - 1):
            if s[i] != s[i - 1]:
                for j in range(i + 1, min(len(s), i + 3)):
                    if s[j] == s[i - 1] and s[j] != s[i]: bad.append((f0 + i, a, s[i - 1], s[i])); break
    return bad


def neutral_darks(img, knee=.2, k=.85):
    """pull every pixel below a luma knee toward its own grey (dog_farmer: red- or blue-tinted floors failed the critic)"""
    l = MC.D.lum(img)[..., None]; t = (np.clip(1 - l / knee, 0, 1) ** 1.2) * k
    return np.clip(img + (l - img) * t, 0, 1)


def lift_rows(img, lifts):
    """(y0, y1, rgb, k): a soft additive lift of a full-width dark band ON THE FINISHED PICTURE, in the shot's own shade colour, so fitting
    the black level to the camera area never leaves black rows at the frame edges (old_mountain lesson)"""
    for y0, y1, col, k in lifts or ():
        m = np.zeros((H, W), np.float32); m[max(0, y0):y1] = 1; m = cv2.GaussianBlur(m, (0, 0), 14)[..., None] * k
        img = np.clip(img + m * np.asarray(col, np.float32) * (1 - np.clip(img.max(axis=2, keepdims=True) * 5, 0, 1)), 0, 1)
    return img


def black_rows(img, thr=4):
    """rows (top or bottom edge runs) whose every pixel is under thr/255: must be [] before a part ships (crab + old_mountain lessons)"""
    x = np.asarray(img); x = x.astype(np.float32) / (255.0 if x.dtype == np.uint8 else 1.0)
    dark = (x.max(axis=(1, 2)) * 255) < thr
    return [int(y) for y in np.nonzero(dark)[0]]


def red_field(img, x0=200, x1=880):
    """mean luma (0-255) and mean (r - b) behind the caption band where a red word sits: pass = luma < 90 and r - b <= 10 (cool or dark
    field; fish lesson: red on a warm rug vanished). Measure on real frames of the whole red span, push-in included."""
    x = np.asarray(img); x = x.astype(np.float32) / (255.0 if x.dtype == np.uint8 else 1.0)
    reg = x[CAP[0]:CAP[1], x0:x1].reshape(-1, 3) * 255
    return round(float((reg @ np.float32([.2126, .7152, .0722])).mean()), 1), round(float((reg[:, 0] - reg[:, 2]).mean()), 1)


def ghost_scan(frames, f0=0, gap=3, big=80, min_px=1500):
    """frames: a list of frames (uint8 or float, any size; 270x480 is enough) of ONE shot from its rendered part. A frame that is a
    mix of the frames `gap` before and after it on the pixels that change a lot (one alpha everywhere, .25-.75) is a dissolve = a ghost
    (old_mountain: no cross-dissolves between poses, ever; entrances are latches). Returns [(frame, alpha, changed px)]. A light change
    may show up too: judge each run, a drawing must never dissolve."""
    fr = [np.asarray(a, np.float32) * (255.0 if np.asarray(a).dtype != np.uint8 and np.asarray(a).max() <= 1.0 else 1.0) for a in frames]
    hits = []
    for i in range(gap, len(fr) - gap):
        A, F, C = fr[i - gap], fr[i], fr[i + gap]
        d = np.abs(A - C).max(axis=2); m = d > big
        if m.sum() < min_px: continue
        x = (A - C)[m]; y = (F - C)[m]; k = np.abs(x) > 60
        if not k.any(): continue
        r = y[k] / x[k]
        if float(((r > .25) & (r < .75)).mean()) > .5: hits.append((f0 + i, round(float(np.median(r)), 2), int(m.sum())))
    return hits
