"""Acted memes: the character performs the meme (new face drawings per frame, eased eye/lid/brow moves, new head-angle
drawings for turns), rendered through the real army build so camera, light, grade and captions are the shipped ones.

    python acted.py [01 02 ...]      (run with any cwd; writes video/army/work/meme_acted/)

Method (see MEMER.md section 7b):
  * every meme is a TRACK: a function tau -> override dict, on a meme clock tau (= the global frame, except that a PAUSE
    holds the global frame at hold_at for P frames while the performance keeps going - the pause the voice would need);
  * overrides reach the drawing code through small hooks (source patches of the face lines, wrappers on head/lach_bust)
    and every overridden drawing is cached under its own key in the scratch cache, never the build cache;
  * nothing in the build folder is written or changed.
"""
import sys, os, math, hashlib, inspect, re, json

ARMY = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))), "video", "army")
BUILD = os.path.join(ARMY, "build")
OUT = os.path.join(ARMY, "work", "meme_acted")
SCR = os.path.join(OUT, "_cache")
os.makedirs(OUT, exist_ok=True); os.makedirs(SCR, exist_ok=True)
os.chdir(ARMY); sys.path.insert(0, BUILD)

import numpy as np, cv2  # noqa: E402
import render as RN       # noqa: E402

R = RN.Renderer(nocap=False)
import shots_r4_g1 as g1, shots_r4_g2 as g2, shots_r4_g3 as g3, g4r5_shots as g5, g4r5 as g5lib, army_dl_g2 as ADL  # noqa: E402

OV = {}          # active overrides: "xerx", "ephi", "g3:<drawing>", "lach"


def okey(k): return hashlib.md5(repr(OV.get(k)).encode()).hexdigest()[:12]


def patch_src(mod, name, edit):
    """re-define mod.name from its own source after edit(src) - a new drawing of the same character, same file untouched"""
    src = inspect.getsource(getattr(mod, name))
    new = edit(src)
    assert new != src, name
    mod.__dict__["_AOV"] = OV
    exec(compile(new, "<acted:%s>" % name, "exec"), mod.__dict__)


# ---------------------------------------------------------------- shot 13: Xerxes (eyes, lids, brows, sweat bead)
def _x(src):
    a = 'eyes_pair(p, e1, e2, (22, 31), (17, 29), iris="#5a3a22", look=(-.45, -.55), lid=.28, tilt=(-14, 14), closed=blink)'
    b = ('_o = _AOV.get("xerx") or {}; _B = _o.get("brow", 0); eyes_pair(p, e1, e2, (22, 31), (17, 29), iris="#5a3a22", '
         'look=_o.get("look", (-.45, -.55)), lid=_o.get("lid", .28), tilt=_o.get("tilt", (-14, 14)), closed=_o.get("blink", blink))')
    src = src.replace(a, b)
    out = []
    for ln in src.split("\n"):
        if "(e1[0] - 40, e1[1] - 58)" in ln or "(e2[0] - 30, e2[1] - 72)" in ln:
            ln = re.sub(r"(e[12]\[1\] - \d+)", r"\1 - _B", ln)
            out.append(ln)
            if "e2[0] - 30" in ln:
                ind = ln[:len(ln) - len(ln.lstrip())]
                out.append(ind + 'if _o.get("sweat", 0) > 0:')
                out.append(ind + '    _k = _o["sweat"]; _sx, _sy = hx + 168, hy - 66 + _o.get("sweat_dy", 0)')
                out.append(ind + '    _dr = spline([(_sx, _sy - 34 * _k), (_sx + 15 * _k, _sy + 2 * _k), (_sx + 12 * _k, _sy + 16 * _k), (_sx, _sy + 22 * _k), (_sx - 12 * _k, _sy + 16 * _k), (_sx - 15 * _k, _sy + 2 * _k)], t=.8)')
                out.append(ind + '    form(p, _dr, "#bfe0f4", light=KEY, shade="#6a9ac8", core=.1, spec=(.8, 18), ink=7, R=8)')
                out.append(ind + '    p.add(ellipse(_sx - 5 * _k, _sy + 4 * _k, 4 * _k, 6 * _k), (1, 1, 1), alpha=.9)')
            continue
        out.append(ln)
    return _x2("\n".join(out))


def _x2(src):
    """round 2, 'who, me?': the head block leans back (new drawing per lean step), the near hand leaves the armrest for his chest,
    the mouth drops to a small 'o'"""
    src = src.replace("    hx, hy, hr = 470, 700, 210\n", '    hx, hy, hr = 470, 700, 210\n    _o = _AOV.get("xerx") or {}; _LX, _LY = _o.get("lean", (0, 0))\n')
    src = src.replace("    # hair: a bunch of black curls at the back of the neck", "    hx, hy = 470 + _LX, 700 + _LY\n    # hair: a bunch of black curls at the back of the neck")
    src = src.replace("    # the near arm resting on the throne", "    hx, hy = 470, 700\n    # the near arm resting on the throne")
    a = 'p.stroke([(hx + 56, hy + 104), (hx + 96, hy + 94), (hx + 136, hy + 98), (hx + 160, hy + 112)], 8, 5, D.INK, taper=(.3, .3))'
    src = src.replace(a, 'if _o.get("o"): form(p, ellipse(hx + 104, hy + 108, 17, 22), "#4a1418", light=KEY, shade="#2a0a10", ink=7, R=6)\n'
                         '        else: ' + a)
    out = []
    for ln in src.split("\n"):
        s = ln.strip()
        if s.startswith(("nsl = spline(", "form(p, nsl,", "p.stroke([(hx - 300, 1252)", "p.multiply(ellipse(hx - 250, 1262", "D.ball_hand(p, hx - 250, 1226", "form(p, ellipse(hx - 232, 1214")):
            ln = ln[:len(ln) - len(s)] + 'if not _o.get("chest"): ' + s
        out.append(ln)
    src = "\n".join(out).rstrip() + "\n"
    src += '''    if _o.get("chest"):
        _c = _o["chest"]
        _hx_, _hy_ = (hx - 250) + (230) * _c, 1226 - 150 * _c
        _ex_, _ey_ = hx - 330, 1180 - 20 * _c
        _sl = D.taper_poly([(hx - 330, 1000), (hx - 362, 1120), (hx - 300 + 40 * _c, 1190 - 20 * _c), (_hx_ - 44, _hy_ + 8)], 150, 112, taper=(0, 0))
        form(p, _sl, "#5c2a6c", light=KEY, shade="#2e1838", core=.15, rim="#ffb880", rim_dir=(.8, -.5, 0), rim_px=10, ink=13, R=60, ao=.6)
        p.stroke([(_hx_ - 50, _hy_ - 50), (_hx_ - 38, _hy_ + 58)], 16, 16, "#d6a44c", taper=(0, 0))
        D.ball_hand(p, _hx_, _hy_, 54, col="#f3ece6", light=KEY, shade="#b9a6a4", rim=RIM, rim_dir=(.8, -.5, 0), ink=11, knuckles=3, k_ang=0)
        form(p, ellipse(_hx_ + 14, _hy_ - 20, 9, 9), "#ffd870", light=KEY, ink=3, rim_dir=(.7, -.6, 0), **GOLD)
'''
    return src


patch_src(g1, "s13_xerxes", _x)
_KMEM = {}
_keep = g1.keep


def _keep2(name, fn, *key):
    if name == "g1s13" and OV.get("xerx"):
        k = (name, key, okey("xerx"))
        if k not in _KMEM: _KMEM[k] = g1.K.to_img(g1.to_bgra(fn()))
        return _KMEM[k]
    return _keep(name, fn, *key)


g1.keep = _keep2


# ---------------------------------------------------------------- shot 15: the traitor (eye, lid, brow, whistle pucker, drawn notes)
def _e(src):
    src = src.replace('look = (-.9, .1) if eye_state == "eye_side" else (.55, .2)',
                      'look = (-.9, .1) if eye_state == "eye_side" else (.55, .2); _o = _AOV.get("ephi") or {}; look = _o.get("look", look)')
    src = src.replace('lid=.42, lid_tilt=-14', 'lid=_o.get("lid", .42), lid_tilt=-14')
    src = src.replace("(ex - r * .14, ey - r * .27), (ex + r * .04, ey - r * .36), (ex + r * .2, ey - r * .3)",
                      '(ex - r * .14, ey - r * (.27 + _o.get("brow", 0))), (ex + r * .04, ey - r * (.36 + _o.get("brow", 0))), (ex + r * .2, ey - r * (.3 + _o.get("brow", 0) * .8))')
    out = []
    for ln in src.split("\n"):
        if "p.stroke([(hx - r * .9, hy + r * .46)" in ln or "p.stroke([(hx - r * .48, hy + r * .38)" in ln:
            ind = ln[:len(ln) - len(ln.lstrip())]
            out.append(ind + 'if not _o.get("pucker"): ' + ln.strip())
            if "hx - r * .48" in ln:      # the whistle: lips pushed out past the profile edge, a small dark hole at the front
                out.append(ind + 'if _o.get("pucker"):')
                out.append(ind + '    _lx, _ly = hx - r * .93, hy + r * .43')
                out.append(ind + '    form(p, spline([(_lx + r * .1, _ly - r * .08), (_lx - r * .04, _ly - r * .085), (_lx - r * .12, _ly - r * .02), (_lx - r * .12, _ly + r * .04), (_lx - r * .03, _ly + r * .09), (_lx + r * .1, _ly + r * .08)], t=.8), "#efe8e2", light=MOON, shade="#b4a4a2", core=.12, rim=TORCH, rim_dir=trd, rim_px=4, ink=8, R=10)')
                out.append(ind + '    p.flat(ellipse(_lx - r * .115, _ly + r * .01, r * .022, r * .04), "#3a1418")')
                out.append(ind + '    p.stroke([(_lx + r * .14, _ly - r * .14), (_lx + r * .2, _ly), (_lx + r * .14, _ly + r * .13)], 6, 3, INK, alpha=.8, taper=(.3, .3))')
            continue
        out.append(ln)
    src = "\n".join(out).rstrip() + "\n"
    src += ('    for _i, _n in enumerate(_o.get("notes", ())):\n'
            '        if _n <= 0: continue\n'
            '        _k = min(1.0, _n * 3); _u = _n\n'
            '        _nx = hx - r * 1.22 - _i * 70 - 40 * _u + 14 * math.sin(_u * 6 + _i); _ny = hy + r * .2 - 260 * _u - _i * 30\n'
            '        _s = 30 * _k\n'
            '        if _s < 3: continue\n'
            '        form(p, ellipse(_nx, _ny, _s, _s * .74, -22), "#f4ead2", light=MOON, shade="#c8b89a", core=.1, ink=7, R=6)\n'
            '        p.stroke([(_nx + _s * .86, _ny - _s * .1), (_nx + _s * .9, _ny - _s * 3.2)], 13, 13, INK, taper=(0, 0))\n'
            '        p.stroke([(_nx + _s * .86, _ny - _s * .2), (_nx + _s * .9, _ny - _s * 3.1)], 6, 6, "#f4ead2", taper=(0, 0))\n'
            '        p.stroke([(_nx + _s * .9, _ny - _s * 3.15), (_nx + _s * 1.9, _ny - _s * 2.3), (_nx + _s * 1.7, _ny - _s * 1.6)], 13, 9, INK, taper=(0, .3))\n'
            '        p.stroke([(_nx + _s * .95, _ny - _s * 3.0), (_nx + _s * 1.8, _ny - _s * 2.3), (_nx + _s * 1.68, _ny - _s * 1.75)], 6, 4, "#f4ead2", taper=(0, .3))\n')
    return src


patch_src(g2, "ephi15", _e)
_ver = g2.ver
g2.ver = lambda sid: _ver(sid) + ("_acted_" + okey("ephi") if sid == 15 and OV.get("ephi") else "")
_layered = g2.layered


def _layered2(name, ver, groups, state, build):
    if name != "s15" or not OV.get("ephi"): return _layered(name, ver, groups, state, build)
    keep = ADL.CACHE; ADL.CACHE = SCR
    try: return _layered(name, ver, groups, state, build)
    finally: ADL.CACHE = keep


g2.layered = _layered2


# ---------------------------------------------------------------- shots 30, 34, 41: g3 heads (Simo, Bishnu) through head() + pic()
_CUR = [None]
_head = g3.head


def _head2(p, F, *a, **kw):
    o = _CUR[0]
    if o and (kw.get("eyes") or {}).get("iris") == o.get("iris"):
        for k in ("eyes", "brows"):
            if k in o:
                d = dict(kw.get(k) or {}); d.update(o[k]); kw[k] = d
        if "mouth" in o: kw["mouth"] = o["mouth"]
    return _head(p, F, *a, **kw)


g3.head = _head2
_pic = g3.pic
_PMEM = {}


def _pic2(name):
    o = OV.get("g3:" + name)
    if not o: return _pic(name)
    k = (name, repr(o))
    if k not in _PMEM:
        _CUR[0] = o
        try: res = g3.DRAW[name][0]()
        finally: _CUR[0] = None
        path = os.path.join(SCR, "g3_%s_%s.png" % (name, hashlib.md5(repr(k).encode()).hexdigest()[:12]))
        if isinstance(res, tuple): g3.G.save_rgba(path, *res)
        else: g3.G.save_rgba(path, res)
        _PMEM[k] = g3.G.to_skia(path)
    return _PMEM[k]


g3.pic = _pic2


# ---------------------------------------------------------------- shot 42: Lachhiman (head yaw/pitch drawn per angle, face, one brow)
_lb = g5.lach_bust


def _lb2(pl, nx, ny, s, side, L, RD, **kw):
    o = OV.get("lach")
    if o:
        for k in ("yaw", "pitch"):
            if k in o: kw[k] = o[k]
        f = dict(kw.get("face") or {}); f.update(o.get("face", {})); kw["face"] = f
    return _lb(pl, nx, ny, s, side, L, RD, **kw)


g5.lach_bust = _lb2
_brows = g5.brows


def _brows2(pl, h, kind, hm):
    o = OV.get("lach")
    lift = (o or {}).get("brow_lift", 0)
    if not lift: return _brows(pl, h, kind, hm)
    for lon in (24, -24):          # stern brows; the camera-side one (lon +24) raised by `lift` degrees, its outer end most
        if h.facing(lon, 22) < .15: continue
        sg = 1 if lon > 0 else -1
        tl = [(lon - 14 * sg, 19), (lon, 24), (lon + 15 * sg, 26)]
        if lon > 0: tl = [(a, b + lift * w) for (a, b), w in zip(tl, (.6, 1.0, 1.1))]
        top = [(a, b + 1.5) for a, b in tl]; bot = [(a, b - 5.5) for a, b in tl[::-1]]
        ps = [q for q in top + bot if h.facing(*q) > .05]
        if len(ps) >= 4:
            g5.form(pl, g5.spline(h.pts(ps), t=.6), "#2a2024", light=(.3, -1, .4), shade="#120c10", core=.1, ink=max(2, h.r * .02), R=6, clip=hm)


g5.brows = _brows2
_ks = g5lib.kept_scene
_SMEM = {}


def _ks2(name, builder):
    if not (name.startswith("r5_42_") and OV.get("lach")): return _ks(name, builder)
    k = (name, okey("lach"))
    if k not in _SMEM:
        g5lib._CUR[0] = g5lib.target_for(name)
        r = builder()
        a = np.clip(r["a"], 0, 1).astype(np.float32)
        a = np.maximum(a, cv2.GaussianBlur(a, (0, 0), 1.2) * .999)
        _SMEM[k] = (g5lib.G.to_skia(r["bg"]), g5lib.G.to_skia(r["full"], a))
    return _SMEM[k]


g5lib.kept_scene = _ks2


# ================================================================ round 2: body performances (new pose drawings)
# ---- shot 19: Skanderbeg's smug sip. The near arm leaves the sword grip and brings a gold goblet to the beard (new arm drawings per
# pose), eyes shut on the sip, then the cup comes down with smug half-lids and a breath puff.
def _sk(src):
    src = src.replace("hx, hy, r = 470, 790, 214", 'hx, hy, r = 470, 790, 214; _o = _AOV.get("skan") or {}; _S = _o.get("sip")')
    for a in ('arm_tube([(170, 1220), (205, 1390), (250, 1530)], 84, 74, "#6a6470", mailed=True)', 'vambrace([(250, 1530), (450, 1600), (612, 1628)], 70)',
              'D.ball_hand(p, 660, 1618, 56, knuckles=3, k_ang=-20, **HAND)'):
        src = src.replace(a, "if not _S: " + a)
    src = src.replace('    if blink:\n        D.face(p, hx, hy - r * .05, r, turn=turn, mood="hard", shut=True',
                      '    if blink or _S == "lips":\n        D.face(p, hx, hy - r * .05, r, turn=turn, mood="hard", shut=True')
    src = src.replace('D.face(p, hx, hy - r * .05, r, turn=turn, mood="hard", iris="#6b4a2a", look=(.5, .05), mouth=False, brows=False)',
                      'D.face(p, hx, hy - r * .05, r, turn=turn, mood=("smug" if _S == "down" else "hard"), iris="#6b4a2a", look=_o.get("look", (.5, .05)), mouth=False, brows=False)')
    a = 'p.stroke([(fx - r * .14, hy + r * .52), (fx + r * .02, hy + r * .5), (fx + r * .16, hy + r * .53)], 7, 7, INK, alpha=.85, taper=(.3, .3))'
    src = src.replace(a, a + '''
    if _S:
        _P = dict(chest=((170, 1200), (232, 1430), (428, 1338), (452, 1318), 0), lips=((170, 1200), (262, 1420), (476, 1066), (494, 1040), -38),
                  down=((170, 1200), (236, 1426), (420, 1322), (446, 1300), 0))[_S]
        (_s0, _el, _wr, (_hx, _hy), _ang) = _P
        arm_tube([_s0, ((_s0[0] + _el[0]) / 2 - 10, (_s0[1] + _el[1]) / 2), _el], 84, 74, "#6a6470", mailed=True)
        vambrace([_el, ((_el[0] + _wr[0]) / 2, (_el[1] + _wr[1]) / 2 + 10), _wr], 70)
        _ca, _sa = math.cos(math.radians(_ang)), math.sin(math.radians(_ang))
        def _R(x, y): return (_hx + x * _ca - y * _sa, _hy + x * _sa + y * _ca)
        p.stroke([_R(0, -30), _R(0, -96)], 18, 14, "#c8963e", taper=(0, 0))
        form(p, ellipse(*_R(0, 2), 42, 12, _ang), "#d4a24c", light=(.5, -.8, .3), rim="#fff4cc", rim_dir=rd, rim_px=4, ink=8, **GOLD)
        _bw = spline([_R(-64, -170), _R(64, -170), _R(56, -120), _R(26, -96), _R(-26, -96), _R(-56, -120)], t=.75)
        form(p, _bw, "#d8a64e", light=(.5, -.8, .3), rim="#fff4cc", rim_dir=rd, rim_px=6, ink=11, R=30, **GOLD)
        p.stroke([_R(-58, -146), _R(0, -136), _R(58, -146)], 8, 8, "#a8722e", taper=(0, 0))
        form(p, ellipse(*_R(0, -170), 64, 15, _ang), "#7a1828", light=(0, -1, .3), shade="#4a0e18", ink=8)
        D.ball_hand(p, _hx, _hy - 14, 56, knuckles=3, k_ang=0, **HAND)
        for _i, _q in enumerate(_o.get("puff", ())):
            if _q <= 0: continue
            _px, _py = fx + r * .6 + 190 * _q + _i * 50, hy + r * .5 - 90 * _q - _i * 30
            _rr = (30 + 70 * _q) * (1 - .25 * _i)
            for _j, (_ox, _oy, _f) in enumerate(((0, 0, 1), (-_rr * .7, _rr * .3, .7), (_rr * .6, -_rr * .35, .65))):
                p.flat(ellipse(_px + _ox, _py + _oy, _rr * _f * 1.2, _rr * _f), "#fbf4ea", alpha=.85 * (1 - _q) ** .6, blur=_rr * .18)
''')
    return src


patch_src(g2, "skan19", _sk)
_ver1 = g2.ver
g2.ver = lambda sid: _ver1(sid) + ("_acted_" + okey("skan") if sid == 19 and OV.get("skan") else "")
_layered_r1 = g2.layered


def _layered3(name, ver, groups, state, build):
    if name != "s19" or not OV.get("skan"): return _layered_r1(name, ver, groups, state, build)
    keep = ADL.CACHE; ADL.CACHE = SCR
    try: return _layered_r1(name, ver, groups, state, build)
    finally: ADL.CACHE = keep


g2.layered = _layered3


# ---- shot 34: Bishnu asleep (slumped, head dropped and tilted, topi askew, snoring 'o', drool, drawn Zs), then bolt upright,
# one eye open, the hand on the kukri hilt at his sash
def _b34(src):
    src = src.replace("F = Face(420, 640, 200, yaw=58, pitch=2)",
                      '_o = _AOV.get("bish34") or {}; _by = _o.get("body_dy", 0); F = Face(420 + _o.get("hdx", 0), 640 + _o.get("hdy", 0), 200, yaw=58 + _o.get("yaw", 0), pitch=2 + _o.get("pitch", 0), roll=_o.get("roll", 0))')
    src = src.replace("(180, 860), (330, 810), (520, 830), (600, 930)", "(180, 860 + _by), (330, 810 + _by), (520, 830 + _by), (600, 930 + _by * .6)")
    src = src.replace("(430, 820), (520, 815), (560, 880), (500, 900), (440, 870)", "(430, 820 + _by), (520, 815 + _by), (560, 880 + _by), (500, 900 + _by), (440, 870 + _by)")
    src = src.replace("hero.multiply(ellipse(430, 830, 150, 50)", "hero.multiply(ellipse(430 + _o.get('hdx', 0), 830 + _o.get('hdy', 0) * .6, 150, 50)")
    src = src.replace("arm = D.taper_poly([(420, 880), (540, 1010), (700, 990)], 110, 84, taper=(0, 0))",
                      '_A = _o.get("arm", [(420, 880), (540, 1010), (700, 990)]); arm = D.taper_poly(_A, 110, 84, taper=(0, 0))')
    src = src.replace("form(hero, ellipse(690, 990, 30, 54, -5)", "form(hero, ellipse(_A[-1][0] - 10, _A[-1][1], 30, 54, _o.get('cuff_rot', -5))")
    src = src.replace("G.ball_hand(hero, 730, 975, 74,", '_H = _o.get("hand", (730, 975)); G.ball_hand(hero, _H[0], _H[1], 74,')
    src = src.replace("for d in (-1, 1): G.fold(hero, am, [(500, 960 + d * 20)", "for d in ((-1, 1) if not _o.get('arm') else ()): G.fold(hero, am, [(500, 960 + d * 20)")
    src = src.replace("    # the bag on his lap", '    if _o: G.kukri(hero, (440, 1262), 100, 300, Lk, rim=RIM, sheathed=True)\n    # the bag on his lap')
    a = 'mouth="smile", brows=dict(tilt=-6 if content else 0, lat=24, w=15, col="#1e1618", thick=1.1))'
    src = src.replace(a, a + '''
    if _o.get("drool"):
        _mx, _my = F.pt(14, -38)
        hero.stroke([(_mx, _my), (_mx + 4, _my + 40 * _o["drool"]), (_mx - 2, _my + 70 * _o["drool"])], 9, 4, "#cfe6f4", alpha=.9, taper=(.1, .6))
        hero.flat(ellipse(_mx - 2, _my + 72 * _o["drool"], 7, 9), "#e6f4fc", alpha=.9)
    for _i, _z in enumerate(_o.get("zs", ())):
        if _z <= 0: continue
        _zs = (26 + 16 * _i) * min(1, _z * 3); _zx = 600 + _i * 70 + 30 * _z; _zy = 520 - _i * 90 - 60 * _z
        _pts = [(_zx - _zs, _zy - _zs), (_zx + _zs, _zy - _zs), (_zx - _zs, _zy + _zs), (_zx + _zs, _zy + _zs)]
        hero.stroke(_pts, _zs * .42 + 8, _zs * .42 + 8, "#1a1216", alpha=min(1, (1 - _z) * 4), taper=(0, 0))
        hero.stroke(_pts, _zs * .42, _zs * .42, "#f4ead2", alpha=min(1, (1 - _z) * 4), taper=(0, 0))''')
    return src


patch_src(g3, "p34_inside", _b34)
patch_src(g3, "bishnu_face", lambda s: s.replace("height=.42, tilt=.16, lat=30)", 'height=.42, tilt=.16 + ((_AOV.get("bish34") or {}).get("topi", 0)), lat=30)'))
_pic_r1 = g3.pic


def _pic3(name):
    if name != "bish_seat_content" or not OV.get("bish34"): return _pic_r1(name)
    k = ("b34", repr(OV.get("bish34")))
    if k not in _PMEM:
        _CUR[0] = OV["bish34"].get("head")
        try: res = g3.DRAW[name][0]()
        finally: _CUR[0] = None
        path = os.path.join(SCR, "g3_b34_%s.png" % hashlib.md5(repr(k).encode()).hexdigest()[:12])
        g3.G.save_rgba(path, *res) if isinstance(res, tuple) else g3.G.save_rgba(path, res)
        _PMEM[k] = g3.G.to_skia(path)
    return _PMEM[k]


g3.pic = _pic3
_s34 = R.shots["34"]


def _s34b(c, f, st):         # the whole shot draws the asleep/ready drawing from the start when the meme is on
    if OV.get("bish34"):
        st = dict(st); ac = dict(st.get("actors") or {}); b = dict(ac.get("bish") or {}); b["drawing"] = "bish_seat_content"; ac["bish"] = b; st["actors"] = ac
    return _s34(c, f, st)


R.shots["34"] = _s34b


# ---- shot 42: Lachhiman's sigma stare. A new low-angle drawing (chin up, face to the lens), the slouch hat's brim shadow over his eyes,
# two glints in the shadow, one brow up; the camera pushes in slowly toward his face
_lb_r1 = g5.lach_bust


def _lb3(pl, nx, ny, s, side, L, RD, **kw):
    b = _lb_r1(pl, nx, ny, s, side, L, RD, **kw)
    o = OV.get("lach") or {}
    if o.get("brim"):
        h = b["head"]
        (e1, _), (e2, _) = h.S(24, 6), h.S(-24, 6)
        cx, cy = (e1[0] + e2[0]) / 2, (e1[1] + e2[1]) / 2 - h.r * .06
        hm = g5.rast(g5.ellipse(h.x, h.y, h.r - 2, h.r - 2)).full()
        pl.multiply(g5.ellipse(cx, cy - h.r * .02, h.r * 1.3, h.r * .34), (.22, .18, .24), alpha=o["brim"], blur=h.r * .06, clip=hm)
        g = o.get("glint", 0)
        if g > 0:
            for (ex, ey) in (e1, e2):
                ln = h.r * .16 * g
                pl.stroke([(ex - ln, ey), (ex + ln, ey)], 5, 5, "#fff6e0", taper=(1, 1))
                pl.stroke([(ex, ey - ln * .8), (ex, ey + ln * .8)], 5, 5, "#fff6e0", taper=(1, 1))
                pl.flat(g5.ellipse(ex, ey, h.r * .035 * g + 2, h.r * .035 * g + 2), "#ffffff")
    return b


g5.lach_bust = _lb3
_s42 = R.shots["42"]


def _s42b(c, f, st):
    o = OV.get("lach") or {}
    if o.get("push"):
        st = dict(st); cm = dict(st.get("camera") or {})
        k = o["push"]; cm["scale"] = float(cm.get("scale", 1.0)) * (1 + .2 * k); cm["cx"] = 520 + 80 * k; cm["cy"] = 640 + 60 * k
        st["camera"] = cm
    return _s42(c, f, st)


R.shots["42"] = _s42b


# ================================================================ tracks
def ease(u): u = max(0., min(1., u)); return 4 * u ** 3 if u < .5 else 1 - (-2 * u + 2) ** 3 / 2
def oc(u): u = max(0., min(1., u)); return 1 - (1 - u) ** 3


def lerp(a, b, u):
    if isinstance(a, tuple): return tuple(lerp(x, y, u) for x, y in zip(a, b))
    return a + (b - a) * u


def seg(t, keys, fn=ease):
    """keys [(frame, value), ...] - eased between neighbours, held outside"""
    if t <= keys[0][0]: return keys[0][1]
    for (f0, v0), (f1, v1) in zip(keys, keys[1:]):
        if t <= f1: return lerp(v0, v1, fn((t - f0) / max(1e-6, f1 - f0)))
    return keys[-1][1]


def rnd(v):
    if isinstance(v, tuple): return tuple(rnd(x) for x in v)
    if isinstance(v, float): return round(v, 3)
    return v


def T01(t):      # Xerxes: caught out by his own counter. eyes slide from the counter to us, brows lift, blink, sweat bead
    o = dict(look=seg(t, [(1314, (-.45, -.55)), (1326, (.22, .55))]), lid=seg(t, [(1314, .28), (1326, .2)]),
             tilt=seg(t, [(1314, (-14., 14.)), (1326, (-4., 6.))]), brow=seg(t, [(1316, 0.), (1328, 6.)]), blink=1331 <= t <= 1333)
    if t >= 1336:
        o["sweat"] = seg(t, [(1336, .01), (1346, 1.)], oc); o["sweat_dy"] = seg(t, [(1346, 0.), (1380, 26.)])
    return {"xerx": o}


def T02(t):      # the traitor: caught looking at the lens, eyes roll up to the sky, brow up, the whistle pucker, two drawn notes
    look = (-.9, .1) if t < 1498 else seg(t, [(1508, (.55, .2)), (1518, (-.5, -1.9))])
    o = dict(look=look, lid=seg(t, [(1508, .42), (1518, .04)]), brow=seg(t, [(1508, 0.), (1518, .12)]), pucker=t >= 1520,
             notes=(rnd(seg(t, [(1524, 0.), (1560, 1.)], lambda u: u)), rnd(seg(t, [(1536, 0.), (1572, 1.)], lambda u: u))))
    return {"ephi": o}


def T03(t):      # Simo: cheeks full of snow, the eye leaves the soldier for the lens, slow blink, the hamster stare
    lid = seg(t, [(3058, .58), (3070, .45)])
    if 3080 <= t <= 3094: lid = seg(t, [(3080, .45), (3086, .97), (3088, .97), (3094, .45)])
    e = dict(look=seg(t, [(3058, (.6, -.1)), (3070, (-.35, .05))]), lid=lid, lid_tilt=seg(t, [(3058, 14.), (3070, 6.)]),
             squint=seg(t, [(3058, (.75, .75)), (3070, (.92, .92))]))
    b = dict(tilt=seg(t, [(3060, 18.), (3072, 6.)]), lat=seg(t, [(3060, 24.), (3072, 27.)]))
    return {"g3:simo_near_narrow": dict(iris=g3.SIMO_IRIS, eyes=rnd(e), brows=rnd(b))}


def T04(t):      # Bishnu at peace on the train: one eye snaps open (3 frames), side-eye down the aisle, the smile stays
    if t < 3558: e = dict(shut=(True, True))
    else: e = dict(shut=(False, True), lid=seg(t, [(3558, .58), (3560, .3)], oc), look=(.85, .0))
    return {"g3:bish_seat_content": dict(iris=g3.BISH_IRIS, eyes=rnd(e))}


def T05(t):      # Bishnu after the robbers ran: the anger drains into bored half-lids, eyes to us, slow blink - unbothered
    lid = seg(t, [(4162, .5), (4174, .62)])
    if 4182 <= t <= 4194: lid = seg(t, [(4182, .62), (4187, .97), (4189, .97), (4194, .62)])
    e = dict(look=seg(t, [(4160, (-.15, .05)), (4170, (.12, .14))]), lid=lid, lid_tilt=seg(t, [(4162, 16.), (4174, 2.)]))
    b = dict(tilt=seg(t, [(4162, 18.), (4176, -3.)]), lat=seg(t, [(4162, 22.), (4176, 22.5)]))
    return {"g3:bish41": dict(iris=g3.BISH_IRIS, eyes=rnd(e), brows=rnd(b))}


# Lachhiman's head turn: yaw drawn at each step (new drawings, eased-out spacing), eye dots lead by 3 frames
YAW06 = [(4261, 76.), (4262, 64.), (4264, 50.), (4266, 38.), (4268, 30.), (4270, 26.)]


def T06(t):
    yaw = 76.
    for f, y in YAW06:
        if t >= f: yaw = y
    u = (76 - yaw) / 50.
    look = seg(t, [(4258, (.85, .05)), (4261, (-.55, .08))]) if t < 4262 else lerp((-.55, .08), (-.06, .1), u)
    o = dict(yaw=yaw, pitch=round(2 - 4 * u, 2), face=dict(look=rnd(look), lid=rnd(seg(t, [(4270, .28), (4280, .34)])), brows="stern"),
             brow_lift=rnd(seg(t, [(4300, 0.), (4310, 5.)])))
    return {"lach": o}


# ================================================================ round 2 tracks (body performances)
def T01b(t):     # Xerxes 'who, me?': eyes to us, leans back in the throne, near hand to his chest, small 'o' mouth, big sweat drop
    lean = (0, 0) if t < 1316 else ((-40, -48) if t < 1318 else (-84, -96))
    chest = 0 if t < 1316 else (.5 if t < 1318 else 1.)
    o = dict(look=seg(t, [(1310, (-.45, -.55)), (1318, (.12, .72))]), lid=seg(t, [(1310, .28), (1318, .1)]), tilt=seg(t, [(1310, (-14., 14.)), (1318, (-4., 6.))]),
             brow=seg(t, [(1312, 0.), (1320, 16.)]), blink=1338 <= t <= 1340, lean=lean, chest=chest)
    if t >= 1322:
        o["sweat"] = seg(t, [(1322, .05), (1332, 2.4)], oc); o["sweat_dy"] = seg(t, [(1332, 0.), (1380, 40.)])
    return {"xerx": rnd(o)}


def T03b(t):     # Skanderbeg's smug sip on the wall while the years tick: goblet up, eyes shut, hold, cup down, smug half-lids, 'ahh' puff
    sip = None if t < 1842 else ("chest" if t < 1846 else ("lips" if t < 1874 else "down"))
    o = dict(sip=sip)
    if sip == "down":
        o["puff"] = (rnd(seg(t, [(1876, 0.), (1904, 1.)], oc)), rnd(seg(t, [(1882, 0.), (1910, 1.)], oc)))
        o["look"] = (.3, .25)
    return {"skan": o}


def T04b(t):     # Bishnu asleep on the train (slumped, snoring, drool, Zs), then bolt upright: one eye open, hand on the kukri
    if t < 3560:
        zs = tuple(round(((t - 3484 - i * 20) % 60) / 60, 3) for i in range(3))
        o = dict(hdx=40, hdy=80, pitch=-14, roll=16, body_dy=40, topi=.14, arm=[(420, 920), (540, 1060), (690, 1100)], hand=(722, 1088), cuff_rot=10,
                 drool=rnd(seg(t, [(3484, .3), (3540, 1.)])), zs=zs,
                 head=dict(iris=g3.BISH_IRIS, eyes=dict(shut=(True, True)), mouth="o"))
    elif t < 3562:
        o = dict(hdx=10, hdy=10, roll=4, body_dy=5, topi=.06, arm=[(420, 870), (470, 1030), (548, 1130)], hand=(556, 1130),
                 head=dict(iris=g3.BISH_IRIS, eyes=dict(shut=(False, True), lid=.12, look=(.9, 0)), mouth="tight", brows=dict(tilt=4)))
    else:
        o = dict(hdx=-10, hdy=-40, roll=-3, body_dy=-30, arm=[(430, 860), (380, 1060), (440, 1214)], hand=(446, 1232),
                 head=dict(iris=g3.BISH_IRIS, eyes=dict(shut=(False, True), lid=rnd(seg(t, [(3562, .12), (3572, .3)])), look=(.9, 0)), mouth="tight",
                           brows=dict(tilt=rnd(seg(t, [(3562, 4.), (3572, 14.)])))))
    return {"bish34": o}


def T06b(t):     # Lachhiman's sigma stare: eye leads, CUT to the new low-angle drawing, brim shadow, slow push, one brow, eye glints
    if t < 4262:
        if t < 4258: return {}
        return {"lach": dict(yaw=76., face=dict(look=rnd(seg(t, [(4258, (.85, .05)), (4261, (-.6, .08))]))))}
    g = seg(t, [(4300, 0.), (4306, 1.)], oc) if t < 4306 else seg(t, [(4306, 1.), (4316, .6)])
    return {"lach": rnd(dict(yaw=18., pitch=-12., face=dict(look=(-.05, -.05), lid=.3, brows="stern"), brim=1., glint=g,
                             brow_lift=seg(t, [(4292, 0.), (4302, 5.)]), push=seg(t, [(4262, 0.), (4376, 1.)])))}


#           track, hold_at (global frame the pause freezes), pause frames, keys (meme clock), steps (from, to), crop for steps (x, y, w, h)
MEMES = {
    "01": ("xerxes_who_me", T01b, 1350, 30, [1305, 1316, 1318, 1328, 1345, 1376], (1308, 1334), (40, 260, 1000, 1240)),
    "02": ("traitor_innocent_whistle", T02, 1517, 44, [1505, 1513, 1520, 1534, 1548, 1560], (1506, 1532), (120, 300, 760, 820)),
    "03": ("skanderbeg_smug_sip", T03b, None, 0, [1830, 1842, 1846, 1862, 1882, 1900], (1838, 1864), (0, 480, 1080, 1300)),
    "04": ("bishnu_asleep_then_ready", T04b, 3569, 24, [3500, 3540, 3558, 3560, 3564, 3585], (3552, 3578), (60, 260, 960, 1300)),
    "05": ("bishnu_unbothered", T05, None, 0, [4150, 4166, 4175, 4187, 4195], (4158, 4184), (0, 300, 640, 700)),
    "06": ("lachhiman_sigma_stare", T06b, None, 0, [4255, 4262, 4290, 4304, 4330, 4370], (4286, 4312), (200, 200, 820, 1000)),
}


def gframe(meme, t):
    _, _, hold, P, *_ = MEMES[meme]
    if hold is None or t <= hold: return t
    return hold if t <= hold + P else t - P


_FMEM = {}


def frame(meme, t):
    track = MEMES[meme][1]
    OV.clear(); OV.update(track(t))
    gf = gframe(meme, t)
    k = (meme, gf, repr(OV))
    if k not in _FMEM:
        arr = R.draw(gf)
        _FMEM[k] = np.array(arr[..., :3] if arr.shape[2] == 4 else arr)
    OV.clear()
    return _FMEM[k], gf


def label(img, text, y=46, s=1.1):
    cv2.putText(img, text, (14, y), cv2.FONT_HERSHEY_SIMPLEX, s, (0, 0, 0), 6, cv2.LINE_AA)
    cv2.putText(img, text, (14, y), cv2.FONT_HERSHEY_SIMPLEX, s, (255, 255, 255), 2, cv2.LINE_AA)


def run(meme):
    name, track, hold, P, keys, (s0, s1), crop = MEMES[meme]
    log = []
    for i, t in enumerate(keys):
        img, gf = frame(meme, t)
        p = os.path.join(OUT, "%s_%s_k%d.png" % (meme, name, i + 1)); cv2.imwrite(p, img)
        log.append(dict(key=i + 1, tau=t, global_frame=gf, ov=json.loads(json.dumps(track(t), default=str))))
        print(meme, "key", i + 1, t, gf, flush=True)
    x, y, w, h = crop
    tiles = []
    for t in range(s0, s1 + 1, 2):
        img, gf = frame(meme, t)
        tile = cv2.resize(img[y:y + h, x:x + w], (w // 2, h // 2), interpolation=cv2.INTER_AREA)
        label(tile, "%d%s" % (t, "" if gf == t else " (hold %d)" % gf), y=30, s=.7)
        tiles.append(tile)
    cols = 7; rows = (len(tiles) + cols - 1) // cols
    th, tw = tiles[0].shape[:2]
    sheet = np.full((rows * th, cols * tw, 3), 30, np.uint8)
    for i, tl in enumerate(tiles): sheet[(i // cols) * th:(i // cols + 1) * th, (i % cols) * tw:(i % cols + 1) * tw] = tl
    cv2.imwrite(os.path.join(OUT, "steps_%s.jpg" % meme), sheet, [cv2.IMWRITE_JPEG_QUALITY, 90])
    json.dump(log, open(os.path.join(SCR, "keys_%s.json" % meme), "w"), indent=1)


def sheet():
    rows = []
    for meme, (name, track, hold, P, keys, *_r) in MEMES.items():
        tiles = []
        for i, t in enumerate(keys):
            p = os.path.join(OUT, "%s_%s_k%d.png" % (meme, name, i + 1))
            im = cv2.resize(cv2.imread(p), (270, 480), interpolation=cv2.INTER_AREA)
            gf = gframe(meme, t)
            label(im, "k%d  %d%s" % (i + 1, t, "" if gf == t else "*"), y=26, s=.6)
            tiles.append(im)
        while len(tiles) < 6: tiles.append(np.full((480, 270, 3), 30, np.uint8))
        head = np.full((44, 270 * 6, 3), 18, np.uint8)
        label(head, "%s  %s   pause: %s" % (meme, name, ("%.2f s held at frame %d" % (P / 60, hold)) if P else "none"), y=32, s=.8)
        rows.append(np.vstack([head, np.hstack(tiles)]))
    cv2.imwrite(os.path.join(OUT, "sheet.jpg"), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88])


if __name__ == "__main__":
    which = sys.argv[1:] or list(MEMES)
    if which == ["sheet"]: sheet(); sys.exit()
    if which[0] == "probe":            # probe MEME TAU [TAU..]: single full frames to _cache/probe_*
        for t in which[2:]:
            img, gf = frame(which[1], int(t)); cv2.imwrite(os.path.join(SCR, "probe_%s_%s.png" % (which[1], t)), img); print("probe", t, gf)
        sys.exit()
    for m in which: run(m)
    sheet()
