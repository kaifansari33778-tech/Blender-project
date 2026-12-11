"""Editor: tests timeline.py (Army copy of the Musashi tests; the frame constants come from timeline.py) against its formulas with a hand-made shot list and beats file, so it does not depend on the Director's list.
python build/test_timeline.py      (writes build/out/test_shotlist.json and test_beats.json, prints PASS/FAIL lines)"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from timeline import Timeline, back_s, ease, END_CARD_FROM, TOTAL_DEFAULT

OUT = os.path.join(HERE, "out"); os.makedirs(OUT, exist_ok=True)
SL = {"total_frames": TOTAL_DEFAULT, "shots": [
    {"id": 1, "f0": 0, "f1": 300, "camera": {"zoom_from": 1.04, "zoom_to": 1.0, "about": [540, 860]},
     "actors": [{"id": "boy", "who": "musashi_boy", "x": 540, "y": 900, "s": 1.0, "pose": "stand", "at": "feet"}]},
    {"id": 2, "f0": 300, "f1": 500, "actors": [{"id": "ms", "who": "musashi", "x": 500, "y": 700, "s": 1.4}]},
    {"id": "3b", "f0": 600, "f1": 700},                                                 # a gap 500-600 before it
]}
L = 360
beats = {"meta": {"fps": 60, "on": 2},
 "shots": {
  "2": {"f0": 300, "f1": 500,
        "camera": [{"f": 300, "scale": 1.0, "cx": 540, "cy": 900}, {"f": 400, "scale": 1.1, "cx": 540, "cy": 900, "ease": "linear"}],
        "freeze": [[440, 460]],
        "actors": {"ms": {"on": 2, "follow": {"hair.rot": {"from": "head.rot", "lag": 4}},
                          "keys": [{"f": 300, "drawing": "ms_34_idle", "sx": 1, "sy": 1, "dx": 0, "head.rot": 0},
                                   {"f": L, "drawing": "ms_34_point", "ease": "step", "sx": 1, "sy": 1, "dx": 20,
                                    "snap": {"by": {"sx": 0.05, "sy": 0.05, "dx": 8}, "frames": 6}},
                                   {"f": 340, "dx": 0},
                                   {"f": 370, "head.rot": 0}, {"f": 380, "head.rot": 10, "ease": "linear"},
                                   {"f": 400, "drawing": ["run1", "run2", "run3"], "cycle_on": 3},
                                   {"f": 420, "drawing": ["a", "b"], "cycle_on": 2, "once": True},
                                   {"f": 470, "scale": 0}, {"f": 476, "scale": 1, "ease": "pop:0.10"}],
                          "blinks": [{"f": 430, "frames": 3, "half": False}],
                          "mouth": [[330, "flat"], [334, "open"]]}},
        "overlays": [{"id": "sign", "type": "label", "f_in": 350, "in": {"kind": "popin"}, "f_out": 500},
                     {"id": "old", "type": "title", "f_in": 350, "in": {"kind": "pop", "frames": 9, "ease": "out_cubic", "overshoot": 0.06}}],
        "loops": [{"target": "actor:ms", "channel": "sy", "kind": "sine", "amp": 0.02, "period": 40, "f0": 300, "f1": 500},
                  {"target": "actor:ms", "channel": "dy", "kind": "sine", "amp": 3, "period": 40, "f0": 300, "f1": 500}],
        "shake": [{"f": 362, "frames": 6, "amp_px": 12}, {"f": 380, "kind": "bump", "frames": 1, "dx": 14, "dy": 0},
                  {"f": 390, "frames": 30, "amp_px": 30}]}}}
PS = os.path.join(OUT, "test_shotlist.json"); json.dump(SL, open(PS, "w"), indent=1)
P = os.path.join(OUT, "test_beats.json"); json.dump(beats, open(P, "w"), indent=1)
tl = Timeline(shotlist=PS, beats=P)
bad = 0
def check(name, got, want, tol=1e-6):
    global bad
    ok = (abs(got - want) <= tol) if isinstance(want, (int, float)) and not isinstance(want, bool) and got is not None and not isinstance(got, (bool, str)) else got == want
    if not ok: bad += 1
    print(("PASS " if ok else "FAIL ") + name, "got", got, "want", want)
s = lambda f: tl.state(f)
A = lambda f: s(f)["actors"]["ms"]

# eases
for o, v in ((0.04, 1.05), (0.06, 1.28), (0.10, 1.70158)): check(f"back_s({o})", round(back_s(o), 2 if o < .1 else 5), v, 0.011)
check("pop:0.10 at 0", ease("pop:0.10", 0), 0.0)
check("pop:0.10 peak 1.10 on frame 4 of 6", ease("pop:0.10", 4 / 6), 1.10)
check("pop:0.10 at 6 of 6", ease("pop:0.10", 1), 1.0)
check("pop:0.10 monotone up to the peak", all(ease("pop:0.10", i / 60) <= ease("pop:0.10", (i + 1) / 60) + 1e-12 for i in range(40)), True)

# tiling: gaps and the end card
ids = [(x.id, x.f0, x.f1) for x in tl.shots]
check("gap shot filled 500-600", ("gap500", 500, 600) in ids, True)
check("gap shot after the list to the end card", ("gap700", 700, END_CARD_FROM) in ids, True)
check("end card from END_CARD_FROM to the last frame", ids[-1], ("end", END_CARD_FROM, TOTAL_DEFAULT))
check("end card state flag", s(END_CARD_FROM + 20)["end_card"], True)
check("string shot id kept", s(650)["id"], "3b")
check("every frame evaluates", all(isinstance(s(f)["camera"]["scale"], (int, float)) for f in range(0, TOTAL_DEFAULT, 41)), True)

# held on twos (grid from f0 = 300, rounded up)
check("on 2: frame 361 reads grid frame 362", A(361)["held_f"], 362)
check("on 2: frame 362 reads 362", A(362)["held_f"], 362)
check("smooth dx read every frame (not held): 361 = 20 + 8 (1 - 1/6)^3", A(361)["dx"], 20 + 8 * (1 - 1 / 6) ** 3)
# drawing swap: stepped, never interpolated; the snap lands past rest and settles in 6 f
check("drawing before the swap", A(358)["drawing"], "ms_34_idle")
check("drawing swaps 1 frame early on the grid (359 -> 360)", A(359)["drawing"], "ms_34_point")
check("drawing on L", A(L)["drawing"], "ms_34_point")
check("snap sx on L = 1.05 (no travel: signed as given)", A(L)["sx"], 1.05)
check("snap sx settles: L+2 = 1 + .05 (1 - 2/6)^3 (+ breath)", A(L + 2)["sx"], 1 + .05 * (1 - 2 / 6) ** 3)
check("snap gone after 6 f", A(L + 6)["sx"], 1.0)
dx_l = 20 + 8                                                                           # travelled 0 -> 20: overshoot +8 past it
check("snap dx on L past rest in the travel direction", A(L)["dx"], dx_l)
check("sy breath loop held with the drawing (on 2): 367 reads 368", A(L + 7)["sy"], 1 + 0.02 * math.sin(2 * math.pi * (L + 8 - 300) / 40))
check("dy breath loop smooth (every frame)", A(L + 3)["dy"], 3 * math.sin(2 * math.pi * (L + 3 - 300) / 40))
# cycles
check("cycle on threes: 400 run1", A(400)["drawing"], "run1")
check("cycle on threes: 404 -> grid 404 -> run2", A(404)["drawing"], "run2")
check("cycle on threes: 410 -> run1 again (loop)", A(410)["drawing"], ["run1", "run2", "run3"][(410 - 400) // 3 % 3])
check("cycle once holds the last drawing", A(430)["drawing"], "b")
# follow (secondary motion trails 4 frames)
check("follow: hair.rot = head.rot 4 f earlier (grid)", A(379)["hair.rot"], 10 * ((tl.shots[1].held(tl.shots[1].actors["ms"], 375)) - 370) / 10)
# blink shut for all 3 frames, mouth stepped
check("3-frame shut blink", [A(f)["eyes"] for f in (430, 431, 432)], ["closed", "closed", "closed"])
check("blink over", A(434)["blink"], False)
check("mouth stepped", A(335)["mouth"], "open")
# pop-in scale on an actor
check("actor pop scale 0 at 470", A(470)["scale"], 0.0)
check("actor pop scale 1.10 at 474 (grid)", A(474)["scale"], 1.10)
check("actor pop scale 1.0 at 476", A(476)["scale"], 1.0)
# overlays
check("overlay popin p at f_in+4 = 1.10", s(354)["overlays"]["sign"]["p"], 1.10)
check("overlay popin p at f_in+6 = 1.0", s(356)["overlays"]["sign"]["p"], 1.0)
check("overlay popin p before f_in = 0", s(349)["overlays"]["sign"]["p"], 0.0)
check("old pop with out_back still works", s(353)["overlays"]["old"]["p"], ease("out_back:0.06", 3 / 9))
# camera: smooth every frame (never held), freeze holds the loops
check("camera linear every frame", s(361)["camera"]["scale"], 1.0 + .1 * 61 / 100)
check("freeze flag", s(450)["freeze"], True)
check("loop frozen at freeze start", A(450)["dy"], 3 * math.sin(2 * math.pi * (440 - 300) / 40))
# shake and bump
check("shake = one jolt: 12 px down on its 3rd frame (2026-12-05)", s(364)["shake"], (12 * math.cos(math.radians(90)), 12.0))
check("shake jolt on its 1st frame = amp / 3", round(s(362)["shake"][1], 6), 4.0)
check("grow:0.65:0.04:0.6 starts at 0.65, 1.04 at 0.6, 1 at 1", (ease("grow:0.65:0.04:0.6", 0), round(ease("grow:0.65:0.04:0.6", 0.6), 9), ease("grow:0.65:0.04:0.6", 1)), (0.65, 1.04, 1.0))
check("shake off after 6 f", s(368)["shake"], (0.0, 0.0))
check("bump: one frame", (s(380)["shake"], s(381)["shake"]), ((14.0, 0.0), (0.0, 0.0)))
check("shake outside 10-15 px / 3-8 f warned", any("rule: 10-15 px, 3-8 f" in w for w in tl.warn), True)
# shot-list defaults
st0 = s(150)
check("no-beats camera drift from the shot list", st0["camera"]["scale"], 1.04 + (1.0 - 1.04) * 150 / 300)
check("no-beats actor base", st0["actors"]["boy"]["who"], "musashi_boy")
check("no-beats actor held on twos by default", st0["actors"]["boy"]["held_f"], 150)
check("no-beats actor odd frame rounds up", s(151)["actors"]["boy"]["held_f"], 152)

# no beats file, a malformed entry, a half-written file
tl0 = Timeline(shotlist=PS, beats=os.path.join(OUT, "no_such_beats.json"))
check("missing beats.json: warns", any("not found" in w for w in tl0.warn), True)
P2 = os.path.join(OUT, "test_beats_bad.json")
json.dump({"shots": {"1": {"actors": {"x": {"keys": "not a list"}}}, "2": {"loops": [{"target": "camera"}]}}}, open(P2, "w"))
tl2 = Timeline(shotlist=PS, beats=P2)
check("malformed shot 1 falls back", tl2.state(100)["beats"], False)
import contextlib, io
_buf = io.StringIO()
with contextlib.redirect_stdout(_buf): _st2 = tl2.state(320)               # the malformed fixture warns by design
check("shot 2 loop missing fields falls back at state()", _st2["beats"], False)
check("malformed fixture warned (expected)", "beats evaluation failed" in _buf.getvalue(), True)
open(P2, "w").write('{"shots": {"1": ')
check("half-written beats.json: defaults", Timeline(shotlist=PS, beats=P2).state(10)["beats"], False)
# placeholder when there is no shot list
tlp = Timeline(shotlist=os.path.join(OUT, "no_such_shotlist.json"), beats=P2)
check("placeholder: first shot at 0", tlp.shots[0].f0, 0)
check("placeholder: ends with the end card", (tlp.shots[-1].id, tlp.shots[-1].f0), ("end", END_CARD_FROM))
_W = json.load(open(os.path.join(os.path.dirname(HERE), "words.json"), encoding="utf-8"))
_NS = len({w["sentence"] for w in _W})                     # Army: the last sentence is the CTA ("Follow for more.") on the end card
check(f"placeholder: one shot per sentence before the CTA ({_NS - 1}) + end", len(tlp.shots), _NS)
for w in tl.warn[:6]: print("EXPECTED (fixture)", w)          # the fixture's gaps and its 30 px / 30 f shake are there to test the warnings

# Choreographer 2026-12-11: the REAL shot list + beats_full.json (FRIENDS_BEATS if set) must load and evaluate every frame with NO warning
_ROOT = os.path.dirname(HERE)
_RB = os.environ.get("FRIENDS_BEATS") or os.path.join(_ROOT, "beats_full.json")
_RS = os.path.join(_ROOT, "shotlist_full.json")
if os.path.exists(_RB) and os.path.exists(_RS):
    _buf = io.StringIO()
    with contextlib.redirect_stdout(_buf):
        tlr = Timeline(shotlist=_RS, beats=_RB)
        _n = sum(1 for f in range(tlr.total) if tlr.state(f)["beats"]) if hasattr(tlr, "total") else sum(1 for f in range(TOTAL_DEFAULT) if tlr.state(f)["beats"])
    check(f"real beats ({os.path.basename(_RB)}): no warnings", tlr.warn, [])
    check("real beats: story frames evaluated through the beats", _n >= END_CARD_FROM - 1, True)
    for w in tlr.warn[:10]: print("WARN (real)", w)
print("ALL PASS" if not bad else f"{bad} FAILED")
