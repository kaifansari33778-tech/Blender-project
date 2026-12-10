"""Editor: the timeline of the two_frogs build (copied from video/genius_habits/build on 2026-12-10 by the Director; frame constants and env names changed). Before: the timeline of the genius_habits build (copied from video/crab_pulls/build on 2026-12-09; frame constants and env names changed). Before: the timeline of the crab_pulls build (copied from video/army/build on 2026-12-09; frame constants changed). Was: the timeline of the Army build (copied from video/butterfly_cockroach/build/timeline.py on 2026-12-07; only the frame constants and env names changed). Loads beats.json (Choreographer) on top of the shot list
(Director) and evaluates every channel of the shot that owns a frame. Formulas: CONTRACT.md "Motion model" and ../beats_spec.md section M
(written by the Editor from agents/REFERENCE_MOTION_RULES.md); the older Emu War formulas (eases, loops, blinks, mouth, overlays) are kept.

    from timeline import Timeline
    tl = Timeline()                 # the shot list: $TWOFROGS_SHOTLIST, else ../shotlist_15s.json if present, else ../shotlist.json,
                                    # else a placeholder (one grey shot per sentence); beats: ../beats_15s.json with the 15 s list if present, else ../beats.json
    st = tl.state(f)                # dict for global frame f, see CONTRACT.md

What is new against Emu War (the motion model of REFERENCE_MOTION_RULES.md):
  drawing       a stepped channel per actor (and "<part>.drawing" per part): the id of the drawing shown. It SWAPS, never interpolates.
                A list value is a cycle of drawings, one every `cycle_on` frames (default the actor's `on`), looping (or held on the last with "once": true).
  on            per actor (beats: actors[id].on, default meta.on, default 2): the actor's drawing-level channels are HELD ON TWOS/THREES: they are
                evaluated on the grid on_from + k*on, rounded UP, so a key between grid frames shows up to on-1 frames early, never late.
                Channels in `smooth` (default x, y, dx, dy, alpha: a sliding layer) are evaluated on every frame. Camera, overlays, light: every frame.
  snap          a key may carry "snap": {"by": o | {channel: o}, "frames": n (4-8, default 6)}: the channel lands o past its rest value
                (past = in the direction it travelled from the previous key; o as signed when it did not move) and settles back in n frames:
                value(f) = v + o * (1 - (f - L) / n) ** 3. Meant for swaps (arrival "step").
  ease "pop:o"  0 -> 1 + o at 2/3 of the move (out_cubic) -> 1 (in_out_cubic). Over 6 frames with o 0.10: 0, ..., 1.10 on frame 4, 1.0 on frame 6.
                Overlay in.kind "popin" = this ease, 6 frames, o 0.10 (p runs 0 -> 1.10 -> 1.0). Actor channel `scale` (default 1) takes it too.
  shake         {f, frames 3-8, amp_px 10-15, up?, dir_deg?}: ONE directional jolt (2026-12-05, replaces the two-sine jitter): out to amp_px in
                `up` frames (default 3), back over the rest (out_cubic), direction dir_deg (default 90 = down). Or {f, kind: "bump", frames 1, dx, dy}.
  ease "grow:a:o:k"  the reference squash-pop: starts at a (0.65), up to 1 + o (1.04) at t = k (0.6), settles to 1. Overlays: "in": {"kind": "popin",
                "frames": 10, "ease": "grow:0.65:0.04:0.6"} keeps in_kind "popin" and p (65 % on the first frame, 104 % on frame 6, 100 % on frame 10).
  follow        per actor: {"hair.rot": {"from": "head.rot", "lag": 4, "gain": 1.0}}: secondary motion trailing its source by `lag` frames.
  blinks        {f, frames, half: false} = shut for all frames (the reference's 3-frame blink); without "half" the Emu War 6-frame blink.
  end card      every frame from END_CARD_FROM (END_CARD_FROM) belongs to the end-card shot (id "end" unless the shot list has a shot starting there).
  gaps          frames the shot list does not cover (a 15 s test list) belong to grey "gap" shots, so every frame of the voice evaluates.

state(f) keys
    id, f0, f1, lf                  shot id, first frame, first frame of the next shot, local frame f - f0
    beats                           True if the shot was found in beats.json, False if it is running on shot-list defaults
    shot                            the shot's dict from the shot list (read only); gap shots: {"gap": True}; the end card: {"end_card": True}
    end_card                        True on the end-card shot
    camera                          {scale, cx, cy, rot, + any keyed channel (pan_x, pan_y, blur)}
    actors                          {id: shot-list fields + every keyed channel (held on the actor's grid), loops added, blink: bool, mouth: shape|None,
                                     held_f: the grid frame the drawing-level channels were read at}
    overlays                        {id: shot-list fields + keyed values + on, p, alpha, out_p, since_in, in_kind, out_kind, ...}
    light, bg, travel, shake (dx, dy), freeze, transition_in, transition_out
"""
import json, math, os, bisect

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FPS = 60
END_CARD_FROM = 4905          # "Follow UNLEARN for more stories like this." starts at 81.764 s (../words.json word 212 f0, voice v1 locked)
TOTAL_DEFAULT = 5087          # 84.783 s x 60: ../narration.wav (voice v1, locked; ../timing.md)
SAMPLE_END = 1644             # check render only (no samples to the user): frames 0..1643 = the fall, the crowd, frog 1 gives up; 1644 = "But the second frog"

STEPPED = {"who", "pose", "expr", "hold", "hold_b", "view", "face", "stance", "opt", "eyes", "mouth", "visible", "lit", "drawing", "drawing_b",
           "lean", "hip", "drop", "pitch", "head_rot"}       # lean..head_rot stepped on figures since Mithridates v2 (beats_spec section 7)
ACTOR_DEFAULTS = dict(sx=1.0, sy=1.0, scale=1.0, dx=0.0, dy=0.0, rot_add=0.0, alpha=1.0, visible=True,
                      lean=0.0, hip=0.0, drop=0.0, pitch=0.0, head_rot=0.0, eyes=None, mouth=None, lit=None, drawing=None)
NOT_CHANNELS = {"f", "ease", "snap", "cycle_on", "once", "note", "why"}
SMOOTH_DEFAULT = ("x", "y", "dx", "dy", "alpha")
ON_DEFAULT = 2


def is_stepped(name):
    return name in STEPPED or name.endswith(".drawing")


def is_cycle_channel(name):
    return name == "drawing" or name.endswith(".drawing")


# ------------------------------------------------------------------ easing (beats_spec.md section 3, plus pop)
_BACK = {}
def back_s(o):
    """s such that the peak overshoot of out_back is o: solves 4 s^3 / (27 (s + 1)^2) = o (bisection)."""
    o = float(o)
    if o <= 0: return 0.0
    if o not in _BACK:
        lo, hi = 0.0, 50.0
        for _ in range(200):
            m = (lo + hi) / 2
            if 4 * m ** 3 / (27 * (m + 1) ** 2) < o: lo = m
            else: hi = m
        _BACK[o] = (lo + hi) / 2
    return _BACK[o]

def ease(name, t):
    t = 0.0 if t < 0 else 1.0 if t > 1 else t
    if not name or name == "linear": return t
    if name in ("step", "hold", "swap"): return 1.0 if t >= 1 else 0.0
    if name == "out_cubic": return 1 - (1 - t) ** 3
    if name == "in_cubic": return t ** 3
    if name == "in_out_cubic": return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2
    if name.startswith("out_back"):
        o = float(name.split(":")[1]) if ":" in name else 0.10
        s = back_s(o)
        return 1 + (s + 1) * (t - 1) ** 3 + s * (t - 1) ** 2
    if name.startswith("grow"):                      # reference squash-pop (Choreographer 2026-12-05, 05-reference-motion-measured.md):
        # "grow:a:o:k": starts at a (e.g. 0.65), out_cubic up to 1 + o (e.g. 1.04) at t = k, in_out_cubic back to 1 at t = 1.
        # As an overlay in-ease (frames 10, k 0.6): visible at a on its first frame, 104 % on frame 6, 100 % on frame 10.
        parts = name.split(":"); a = float(parts[1]) if len(parts) > 1 else 0.65
        o = float(parts[2]) if len(parts) > 2 else 0.04; k = float(parts[3]) if len(parts) > 3 else 0.6
        if t < k: return a + (1 + o - a) * (1 - (1 - t / k) ** 3)
        u = (t - k) / (1 - k)
        return 1 + o - o * (4 * u ** 3 if u < 0.5 else 1 - (-2 * u + 2) ** 3 / 2)
    if name.startswith("pop"):                       # pop-in: 0 -> 1 + o at t = 2/3 (out_cubic) -> 1 at t = 1 (in_out_cubic)
        o = float(name.split(":")[1]) if ":" in name else 0.10
        if t < 2 / 3: return (1 + o) * (1 - (1 - t * 1.5) ** 3)
        u = (t - 2 / 3) * 3
        return 1 + o - o * (4 * u ** 3 if u < 0.5 else 1 - (-2 * u + 2) ** 3 / 2)
    raise ValueError("unknown ease %r" % name)

def is_num(v): return isinstance(v, (int, float)) and not isinstance(v, bool)


# ------------------------------------------------------------------ one keyed track (any set of channels)
class Track:
    """keys: list of {f, ease?, snap?, channel: value...}. Per channel: stepped channels hold the last key; eased (numeric) channels run from the
    last key k0 (f_k <= f) to the next k1 with the ease written on k1. No k1: hold k0. Before the first key that carries a channel: the base value.
    A key with "snap" adds the settle term on its channels for `frames` frames after it."""
    def __init__(self, keys, stepped=None):
        keys = sorted(keys or [], key=lambda k: k["f"])          # stable: keys on the same frame keep their written order
        self.ch = {}
        for k in keys:
            for name, v in k.items():
                if name in NOT_CHANNELS: continue
                self.ch.setdefault(name, []).append((k["f"], v, k.get("ease"), k))
        self.fs = {n: [x[0] for x in lst] for n, lst in self.ch.items()}
        self.stepped = stepped if stepped is not None else is_stepped

    def _st(self, name): return self.stepped(name) if callable(self.stepped) else name in self.stepped

    def last_key(self, name, f):
        """(frame, key dict) of the last key at or before f carrying the channel, or (None, None)"""
        lst = self.ch.get(name)
        if not lst: return None, None
        i = bisect.bisect_right(self.fs[name], f) - 1
        return (lst[i][0], lst[i][3]) if i >= 0 else (None, None)

    def value(self, name, f, base=None):
        lst = self.ch.get(name)
        if not lst: return base
        i = bisect.bisect_right(self.fs[name], f) - 1
        if i < 0: return base
        f0, v0, _, k0 = lst[i]
        if self._st(name) or not is_num(v0): return v0
        if i + 1 < len(lst):
            f1, v1, e1, _ = lst[i + 1]
            val = v0 if (not is_num(v1) or f1 == f0) else v0 + (v1 - v0) * ease(e1 or "linear", (f - f0) / (f1 - f0))
        else:
            val = v0
        sn = k0.get("snap")
        if sn and f - f0 < (sn.get("frames") or 6):
            by = sn.get("by", 0.0)
            o = by.get(name, 0.0) if isinstance(by, dict) else by
            if o:
                prev = lst[i - 1][1] if i > 0 else base
                if is_num(prev) and abs(v0 - prev) > 1e-9: o = math.copysign(abs(o), v0 - prev)
                n = sn.get("frames") or 6
                val += o * (1 - (f - f0) / n) ** 3
        return val

    def values(self, f, base, names=None):
        out = dict(base)
        for name in self.ch:
            if names is None or name in names: out[name] = self.value(name, f, base.get(name))
        return out


def loop_add(L, f):
    """amp * exp(-decay * (f - f0) / 60) * sin(2 pi (f - f0) / period + phase), f0 <= f < f1; kind "saw": amp * frac((f - f0) / period + phase / 2 pi)."""
    d = f - L["f0"]
    if L.get("kind") == "saw":
        x = d / L["period"] + L.get("phase", 0) / (2 * math.pi); return L["amp"] * (x - math.floor(x))
    return L["amp"] * math.exp(-L.get("decay", 0) * d / FPS) * math.sin(2 * math.pi * d / L["period"] + L.get("phase", 0))

def shake_at(shakes, f):
    dx = dy = 0.0
    for s in shakes or []:
        n = s.get("frames", 1 if s.get("kind") == "bump" else 6)
        if s["f"] <= f < s["f"] + n:
            if s.get("kind") == "bump":                  # a directional bump: full on its first frame, out over `frames`
                k = 1 - (f - s["f"]) / n
                dx += s.get("dx", 0.0) * k; dy += s.get("dy", 0.0) * k
                continue
            # one directional jolt (measured in the reference, Paraguay 45.3 s): out to amp_px in `up` frames (default 3, 2 if frames < 6),
            # back to 0 over the remaining frames (out_cubic). Direction "dir_deg" (default 90 = straight down on screen).
            d = f - s["f"]; up = int(s.get("up", 3 if n >= 6 else 2)); amp = s["amp_px"]
            ang = math.radians(s.get("dir_deg", 90.0))
            if d < up: m = amp * (d + 1) / up
            else: m = amp * (1 - (1 - (1 - (d - up + 1) / max(1, n - up)) ** 3))
            dx += m * math.cos(ang); dy += m * math.sin(ang)
    return (dx, dy)

def blink_eyes(blinks, f):
    """default 6 frames: 2 half, 2 shut, 2 half (other lengths split in thirds); "half": false = shut for every frame. Kit names: 'half', 'closed'."""
    for b in blinks or []:
        n = b.get("frames", 6); d = f - b["f"]
        if 0 <= d < n:
            if b.get("half", True) is False: return "closed"
            a = n // 3; c = n - a
            return "closed" if a <= d < c else "half"
    return None


# ------------------------------------------------------------------ the shot
class ShotTL:
    def __init__(self, sl, bj, on_default=ON_DEFAULT):
        self.sl = sl; self.id = sl["id"]; self.f0 = sl["f0"]; self.f1 = sl["f1"]
        self.has = bj is not None; bj = bj or {}
        self.warn = []
        if self.has and (bj.get("f0", self.f0) != self.f0 or bj.get("f1", self.f1) != self.f1):
            self.warn.append(f"shot {self.id}: beats f0/f1 {bj.get('f0')}/{bj.get('f1')} differ from shot list {self.f0}/{self.f1}; shot list wins")
        cam = sl.get("camera") or {}
        a = cam.get("from") or {}; b = cam.get("to") or {}
        if not a and ("zoom_from" in cam or "about" in cam):        # Emu War style: zoom_from / zoom_to about one point
            ab = cam.get("about") or [540, 960]
            a = dict(zoom=cam.get("zoom_from", 1.0), cx=ab[0], cy=ab[1])
            zt = cam.get("zoom_to", a["zoom"])
            b = dict(zoom=zt, cx=ab[0], cy=ab[1]) if abs(zt - a["zoom"]) > 1e-9 else {}
        self.cam_base = dict(scale=a.get("zoom", a.get("scale", 1.0)), cx=a.get("cx", 540), cy=a.get("cy", 960), rot=a.get("rot", 0.0))
        if self.has:
            self.cam = Track(bj.get("camera"), stepped=set())          # the camera is always smooth
        else:                                    # no plan yet: the Director's drift, linear from the first to the last frame
            self.cam = Track([dict(f=self.f0, **self.cam_base),
                              dict(f=self.f1, scale=b.get("zoom", b.get("scale", 1.0)), cx=b.get("cx", 540), cy=b.get("cy", 960), rot=b.get("rot", 0.0), ease="linear")],
                             stepped=set()) if b else Track([], stepped=set())
        self.freeze = [tuple(w) for w in bj.get("freeze", [])]
        self.loops = bj.get("loops", [])
        self.shakes = bj.get("shake", [])
        for s in self.shakes:
            if s.get("kind") == "bump": continue
            if not (10 <= s.get("amp_px", 0) <= 15 and 3 <= s.get("frames", 6) <= 8):
                self.warn.append(f"shot {self.id}: shake at f{s.get('f')} is {s.get('amp_px')} px for {s.get('frames')} f (rule: 10-15 px, 3-8 f)")
        self.light = Track(bj.get("light"), stepped=set(STEPPED) | {"reveal", "wash", "keep"})
        self.travel = bj.get("travel", [])
        self.tr_in = bj.get("transition_in"); self.tr_out = bj.get("transition_out")
        # no plan yet: the Director's beats become plain stepped keys so the rough reel still changes
        dkeys, dlight, dov = {}, [], {}
        if not self.has:
            for bt in sl.get("beats", []) or []:
                if not isinstance(bt, dict): continue
                fb = bt.get("frame")
                if fb is None: continue
                for s_ in bt.get("set", []) or []:
                    dkeys.setdefault(s_["id"], []).append(dict(f=fb, ease="step", **{k: v for k, v in s_.items() if k != "id"}))
                for aid in bt.get("hide_actor", []) or []:
                    dkeys.setdefault(aid, []).append(dict(f=fb, visible=False))
                for so in bt.get("set_overlay", []) or []:
                    dov.setdefault(so["id"], []).append(dict(f=fb, ease="step", **{k: v for k, v in so.items() if k != "id"}))
                if isinstance(bt.get("light"), dict):
                    dlight.append(dict(f=fb, ease="step", **bt["light"]))
                for oid in bt.get("show", []) or []:
                    dov.setdefault(oid, []).append(dict(f=fb, shown=True))
            self.light = Track(dlight)
        # actors: shot-list values are the base
        self.actors = {}
        bja = bj.get("actors", {}) if self.has else {aid: dict(keys=k) for aid, k in dkeys.items()}
        sla = [a for a in (sl.get("actors") or []) if isinstance(a, dict) and "id" in a]
        for a in sla:
            base = dict(ACTOR_DEFAULTS); base.update({k: v for k, v in a.items()})
            self.actors[a["id"]] = self._actor(base, bja.get(a["id"], {}), a.get("at"), on_default)
        for aid in bja:
            if aid not in self.actors:
                self.warn.append(f"shot {self.id}: actor '{aid}' in beats.json is not in the shot list; drawn from its keys only")
                self.actors[aid] = self._actor(dict(ACTOR_DEFAULTS, id=aid), bja[aid], "feet", on_default)
        # overlays
        slo = {o["id"]: o for o in (sl.get("overlays") or []) if isinstance(o, dict) and "id" in o}   # shot-list overlays may be notes (strings)
        self.overlays = {}
        ov_step = set(STEPPED) | {"label", "colour", "col", "text", "fmt"}
        if self.has:
            for o in bj.get("overlays", []):
                base = dict(slo.get(o["id"], {}))
                if "alpha" in base: base["shot_alpha"] = base.pop("alpha")      # shot-list alpha is 0-255 paint strength, kept apart
                base.update({k: v for k, v in o.items() if k not in ("keys", "in", "out")})
                tin = dict(o.get("in") or dict(kind="static", frames=0))
                if tin.get("kind") == "popin":                                   # the reference pop: 0 -> 110 % -> 100 % over 6 frames
                    tin.setdefault("frames", 6); tin.setdefault("ease", "pop:%g" % tin.get("overshoot", 0.10))
                self.overlays[o["id"]] = dict(base=base, track=Track(o.get("keys"), stepped=ov_step),
                                              f_in=o.get("f_in", self.f0), f_out=o.get("f_out", self.f1),
                                              tin=tin, tout=o.get("out") or dict(kind="cut", frames=0))
            for oid, o in slo.items():
                if oid not in self.overlays:                                     # dropped by the Choreographer: listed, never on
                    base = dict(o); base["unplanned"] = True
                    if "alpha" in base: base["shot_alpha"] = base.pop("alpha")
                    self.overlays[oid] = dict(base=base, track=Track([]), f_in=self.f1, f_out=self.f1,
                                              tin=dict(kind="static", frames=0), tout=dict(kind="cut", frames=0))
        else:                                                                    # no plan: on from the cut or from at_frame
            for oid, o in slo.items():
                base = dict(o)
                if "alpha" in base: base["shot_alpha"] = base.pop("alpha")
                fi = self.f0 if o.get("from_cut") or "at_frame" not in o else o["at_frame"]
                shown = [k["f"] for k in dov.get(oid, []) if k.get("shown")]
                if not o.get("from_cut") and "at_frame" not in o and shown: fi = min(shown)
                self.overlays[oid] = dict(base=base, track=Track([k for k in dov.get(oid, []) if not k.get("shown")], stepped=ov_step), f_in=fi, f_out=self.f1,
                                          tin=dict(kind="static", frames=0), tout=dict(kind="cut", frames=0))
        # warnings the build can show
        for w in self.freeze:
            c0 = {k: self.cam.value(k, w[0], self.cam_base[k]) for k in self.cam_base}
            for g in range(w[0], min(w[1], self.f1)):
                if any(abs(self.cam.value(k, g, self.cam_base[k]) - c0[k]) > 1e-6 for k in c0):
                    self.warn.append(f"shot {self.id}: camera moves inside freeze {list(w)} (keys own the camera; loops are frozen)"); break

    def _actor(self, base, pa, at, on_default):
        base["pivot"] = pa.get("pivot", base.get("pivot") or ("feet" if at == "feet" else "chest"))
        mouth = sorted(pa.get("mouth", []), key=lambda m: m[0])
        on = int(pa.get("on", base.get("on", on_default)) or 1)
        if on not in (1, 2, 3): self.warn.append(f"shot {self.id}: actor {base.get('id')} on={on}; drawings are held on ones, twos or threes"); on = max(1, min(3, on))
        return dict(base=base, track=Track(pa.get("keys")), blinks=pa.get("blinks", []), mouth=mouth, mouth_f=[m[0] for m in mouth],
                    on=on, on_from=int(pa.get("on_from", self.f0)), smooth=set(pa.get("smooth", SMOOTH_DEFAULT)), follow=pa.get("follow") or {})

    def held(self, A, f):
        """the grid frame an actor's drawing-level channels are read at: on_from + k * on, rounded UP (early, never late), inside the shot"""
        n = A["on"]
        if n <= 1 or f <= A["on_from"]: return f
        g = A["on_from"] + -(-(f - A["on_from"]) // n) * n
        return min(g, self.f1 - 1)

    def frozen_at(self, f):
        for a, b in self.freeze:
            if a <= f < b: return a
        return None

    def _loops(self, target, f):
        """{channel: added value} for one target; inside a freeze window loops hold their value on its first frame."""
        fz = self.frozen_at(f); g = f if fz is None else fz
        out = {}
        for L in self.loops:
            if L.get("target") != target: continue
            if L.get("f0", self.f0) <= g < L.get("f1", self.f1):
                Lf = dict(L); Lf.setdefault("f0", self.f0)
                out[L["channel"]] = out.get(L["channel"], 0.0) + loop_add(Lf, g)
        return out

    def actor_state(self, A, f):
        g = self.held(A, f); tr = A["track"]; base = A["base"]; sm = A["smooth"]
        v = dict(base)
        for name in tr.ch:
            v[name] = tr.value(name, f if name in sm else g, base.get(name))
        tgt = "actor:" + str(base.get("id", "")); lf_, lg_ = self._loops(tgt, f), self._loops(tgt, g)
        for name in set(lf_) | set(lg_):                             # loops on smooth channels every frame, on the rest held with the drawing
            v[name] = (v.get(name) or 0.0) + (lf_.get(name, 0.0) if name in sm else lg_.get(name, 0.0))
        for name, spec in A["follow"].items():                      # secondary motion: trails its source by `lag` frames
            src = spec.get("from"); lag = int(spec.get("lag", 4)); gain = float(spec.get("gain", 1.0))
            sv = tr.value(src, self.held(A, max(self.f0, f - lag)), base.get(src, 0.0))
            if is_num(sv): v[name] = (v.get(name) or 0.0) + gain * (sv - (base.get(src) or 0.0))
        for name in list(v):                                         # drawing cycles: a list of drawing ids, one every cycle_on frames
            if is_cycle_channel(name) and isinstance(v[name], list) and v[name]:
                kf, key = tr.last_key(name, g)
                if kf is None: kf, key = self.f0, {}
                n = int(key.get("cycle_on", A["on"]) or 1); i = (g - kf) // n
                v[name] = v[name][min(i, len(v[name]) - 1) if key.get("once") else i % len(v[name])]
        e = blink_eyes(A["blinks"], g)
        v["blink"] = e is not None
        if e: v["eyes"] = e
        if A["mouth"]:
            i = bisect.bisect_right(A["mouth_f"], g) - 1
            if i >= 0: v["mouth"] = A["mouth"][i][1]
        v["held_f"] = g
        return v

    def state(self, f):
        st = dict(id=self.id, f0=self.f0, f1=self.f1, lf=f - self.f0, beats=self.has, shot=self.sl,
                  end_card=bool(self.sl.get("end_card")), transition_in=self.tr_in, transition_out=self.tr_out)
        cam = self.cam.values(f, self.cam_base)
        for ch, v in self._loops("camera", f).items(): cam[ch] = cam.get(ch, 0.0) + v
        st["camera"] = cam
        st["freeze"] = self.frozen_at(f) is not None
        st["shake"] = shake_at(self.shakes, f)
        light = self.light.values(f, {})
        for ch, v in self._loops("light", f).items(): light[ch] = light.get(ch, 0.0) + v
        st["light"] = light
        st["actors"] = {aid: self.actor_state(A, f) for aid, A in self.actors.items()}
        ovs = {}
        for oid, O in self.overlays.items():
            v = O["track"].values(f, O["base"])
            v.setdefault("alpha", 1.0)
            if v.get("alpha") is None: v["alpha"] = 1.0
            fi, fo, tin, tout = O["f_in"], O["f_out"], O["tin"], O["tout"]
            on = fi <= f < fo
            kin = tin.get("kind", "static"); nin = tin.get("frames", 0) or 0
            if kin == "static" or nin <= 0: p = 1.0 if f >= fi else 0.0
            else:
                t = (f - fi) / nin
                o = tin.get("overshoot", 0) or 0; e = tin.get("ease") or "out_cubic"
                if o > 0 and not (e.startswith("out_back") or e.startswith("pop")): e = f"out_back:{o}"
                p = ease(e, t) if f >= fi else 0.0
            kout = tout.get("kind", "cut"); nout = tout.get("frames", 0) or 0
            q = 0.0
            if kout != "cut" and nout > 0:
                q = ease(tout.get("ease") or "in_cubic", (f - (fo - nout)) / nout)
            alpha = v["alpha"]
            if kin == "fade": alpha *= max(0.0, min(1.0, p))
            if kout == "fade": alpha *= 1 - q
            for ch, add in self._loops("overlay:" + oid, f).items(): v[ch] = (v.get(ch) or 0.0) + add
            if "counter" in str(v.get("type", "")) and is_num(v.get("value")): v["value"] = int(round(v["value"]))
            v.update(on=on, p=p, out_p=q, alpha=alpha, since_in=f - fi, in_kind=kin, out_kind=kout,
                     **({"from": tin["from"]} if "from" in tin else {}))
            ovs[oid] = v
        st["overlays"] = ovs
        bg = {}
        for L in self.loops:
            t = L.get("target", "")
            if t.startswith("bg:"): bg.setdefault(t[3:], {})
        for name in bg: bg[name] = self._loops("bg:" + name, f)
        st["bg"] = bg
        st["travel"] = {T["target"]: max(0.0, min(1.0, (f - T["f0"]) / max(1, T["f1"] - T["f0"]))) for T in self.travel}
        return st


# ------------------------------------------------------------------ which files
def default_shotlist():
    env = os.environ.get("TWOFROGS_SHOTLIST")
    if env: return os.path.abspath(env)
    for n in ("shotlist_full.json", "shotlist_15s.json", "shotlist.json"):     # the full list, else a sample list
        p = os.path.join(ROOT, n)
        if os.path.exists(p): return p
    return None

def default_beats(shotlist):
    env = os.environ.get("TWOFROGS_BEATS")
    if env: return os.path.abspath(env)
    if shotlist and os.path.basename(shotlist) == "shotlist_full.json" and os.path.exists(os.path.join(ROOT, "beats_full.json")):
        return os.path.join(ROOT, "beats_full.json")
    if shotlist and os.path.basename(shotlist) == "shotlist_15s.json" and os.path.exists(os.path.join(ROOT, "beats_15s.json")):
        return os.path.join(ROOT, "beats_15s.json")
    return os.path.join(ROOT, "beats.json")

def total_frames():
    try: return int(json.load(open(os.path.join(ROOT, "captions.json"), encoding="utf-8"))["total_frames"])
    except Exception: return TOTAL_DEFAULT

def placeholder_shotlist(total, end_from):
    """no shot list yet: one grey shot per sentence (cut on the sentence's first word), so sheets, stills and parts work"""
    try:
        words = json.load(open(os.path.join(ROOT, "words.json"), encoding="utf-8"))
        starts = sorted({w["f0"] for w in words if w["i"] == 1 or w["sentence"] != words[w["i"] - 2]["sentence"]})
    except Exception:
        starts = [0]
    starts = [0] + [s for s in starts if 0 < s < end_from]
    shots = [dict(id=f"s{i + 1}", f0=a, f1=b, placeholder=True) for i, (a, b) in enumerate(zip(starts, starts[1:] + [end_from]))]
    return dict(total_frames=total, shots=shots, placeholder=True)


class Timeline:
    def __init__(self, shotlist=None, beats=None):
        self.warn = []
        shotlist = shotlist or default_shotlist()
        self.total = total_frames()
        if shotlist and os.path.exists(shotlist):
            self.sl = json.load(open(shotlist, encoding="utf-8")); self.shotlist_path = shotlist
        else:
            self.sl = placeholder_shotlist(self.total, END_CARD_FROM); self.shotlist_path = None
            self.warn.append("no shot list (shotlist_15s.json / shotlist.json): placeholder grey shots, one per sentence")
        if self.sl.get("total_frames") not in (None, self.total):
            self.warn.append(f"shot list total_frames {self.sl.get('total_frames')} is not the voice's {self.total}; the voice wins (frames past the list are grey gap shots)")
        self.end_from = int(self.sl.get("end_card_from", END_CARD_FROM))
        beats = beats or default_beats(self.shotlist_path)
        self.beats_path = beats
        bj = {}; meta = {}
        if os.path.exists(beats):
            try:
                jj = json.load(open(beats, encoding="utf-8")); bj = jj.get("shots", {}); meta = jj.get("meta", {}) or {}
            except Exception as e:
                self.warn.append(f"{os.path.basename(beats)} unreadable ({e}); every shot runs on shot-list defaults")
        else:
            self.warn.append(f"{os.path.basename(beats)} not found; every shot runs on shot-list defaults")
        self.on_default = int(meta.get("on", ON_DEFAULT))
        bj = {str(k): v for k, v in bj.items()}
        # the shot list as frames: sorted, cut at the end card, gaps filled, the end card added
        raw = []
        for s in self.sl.get("shots", []):
            s = dict(s)
            if "f0" not in s and isinstance(s.get("frames"), (list, tuple)): s["f0"], s["f1"] = s["frames"][:2]
            if "f0" not in s or "f1" not in s: self.warn.append(f"shot {s.get('id')}: no f0/f1, skipped"); continue
            raw.append(s)
        raw.sort(key=lambda s: s["f0"])
        self.end_id = "end"
        tiled, cur = [], 0
        for s in raw:
            if s["f0"] >= self.end_from:
                if s["f0"] == self.end_from and not any(t.get("end_card") for t in tiled):
                    s["end_card"] = True; s["f1"] = self.total; self.end_id = s["id"]
                    if cur < s["f0"]: tiled.append(dict(id=f"gap{cur}", f0=cur, f1=s["f0"], gap=True))
                    tiled.append(s); cur = self.total
                else:
                    self.warn.append(f"shot {s['id']} starts at {s['f0']}, at or after the end card ({self.end_from}); not used")
                continue
            if s["f0"] < cur:
                self.warn.append(f"shot {s['id']} starts at {s['f0']}, inside the previous shot (ends {cur}); starts at {cur}")
                s["f0"] = cur
                if s["f0"] >= s["f1"]: continue
            if s["f0"] > cur:
                self.warn.append(f"frames {cur}-{s['f0'] - 1} are in no shot: grey gap shot")
                tiled.append(dict(id=f"gap{cur}", f0=cur, f1=s["f0"], gap=True))
            if s["f1"] > self.end_from:
                self.warn.append(f"shot {s['id']} ends at {s['f1']}, past the end card's first frame {self.end_from}; cut there")
                s["f1"] = self.end_from
            tiled.append(s); cur = s["f1"]
        if cur < self.end_from:
            if raw: self.warn.append(f"frames {cur}-{self.end_from - 1} are in no shot: grey gap shot")
            tiled.append(dict(id=f"gap{cur}", f0=cur, f1=self.end_from, gap=True)); cur = self.end_from
        if cur < self.total:
            tiled.append(dict(id="end", f0=self.end_from, f1=self.total, end_card=True, size="card"))
        self.shot_dicts = tiled
        self.shots = []
        for s in tiled:
            b = bj.get(str(s["id"]))
            try:
                self.shots.append(ShotTL(s, b, self.on_default))
            except Exception as e:                       # a half-written or malformed shot in beats.json: run that shot on defaults
                self.warn.append(f"shot {s['id']}: beats entry unusable ({type(e).__name__}: {e}); running on shot-list defaults")
                self.shots.append(ShotTL(s, None, self.on_default))
        for s in self.shots: self.warn += s.warn
        self.starts = [s.f0 for s in self.shots]

    def shot_at(self, f):
        i = bisect.bisect_right(self.starts, f) - 1
        return self.shots[max(0, i)]

    def state(self, f):
        s = self.shot_at(f)
        try:
            return s.state(f)
        except Exception as e:                           # a beats entry that breaks while evaluating: that shot falls back to defaults
            i = self.shots.index(s)
            self.warn.append(f"shot {s.id}: beats evaluation failed at frame {f} ({type(e).__name__}: {e}); running on shot-list defaults")
            print("WARN", self.warn[-1])
            self.shots[i] = ShotTL(s.sl, None, self.on_default)
            return self.shots[i].state(f)


if __name__ == "__main__":
    import sys
    tl = Timeline(beats=sys.argv[2] if len(sys.argv) > 2 else None)
    print("shot list:", tl.shotlist_path or "placeholder", "| beats:", tl.beats_path, "| total", tl.total, "| end card from", tl.end_from, "id", tl.end_id)
    for w in tl.warn: print("WARN", w)
    f = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    st = tl.state(f); st.pop("shot")
    print(json.dumps(st, indent=1, default=str))
