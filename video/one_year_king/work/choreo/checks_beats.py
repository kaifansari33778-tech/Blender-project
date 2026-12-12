# one_year_king: blinks, the json, the checks through build/timeline.py, swap counts and beats.md (exec'd by make_beats_full.py)

# ---------------------------------------------------------------- blinks (3 f shut), only on open eyes (autoblink reads the cast mapping)
BLINK_ACT = {"k1", "k2", "k3", "k4", "king", "young_king", "timekeeper", "boatman", "painter", "servant", "adviser", "courtiers", "modern", "builder", "farmer", "guard", "guards"}
NO_BLINK = {("1", "k1"), ("2", "k1"),   # 1: the glint lands at 32; a blink there would compete                       # frozen (shocked) after the crown
            ("7", "servant"), ("16", "king"),  # the king changes person on the swaps
            ("29", "young_king"),              # walking, then the glance: no room
            ("39", "timekeeper"),              # his eyes ARE the beat
            ("11", "boatman"), ("14", "boatman"), ("41", "boatman"),   # faces 40-60 px from far away
            ("20", "k4"), ("22", "guards"), ("37", "guards"), ("40", "guards"), ("30", "worker"), ("6", "guard")}
SMALL_FACE = {sid for sid, px in SLJ["stats"]["face_px"].items() if px < 80}
for sid, sh in shots.items():
    for aid, Aa in sh["actors"].items():
        if aid not in BLINK_ACT or (sid, aid) in NO_BLINK or Aa.get("blinks") or sid in SMALL_FACE: continue
        if SHOT[sid]["f1"] - SHOT[sid]["f0"] < 70: continue
        if any(k.get("lids") is not None for k in Aa["keys"]): continue          # has its own slow blink
        bl = autoblink(sid, aid, first=0.4 if aid in ("young_king", "k1", "boatman", "modern", "timekeeper") else 0.62)
        if bl: Aa["blinks"] = [dict(f=b, frames=3, half=False) for b in bl]; note(sid, bl[0], aid, "blink (3 f shut)" + ("" if len(bl) == 1 else f" and {bl[1:]}"))

# ---------------------------------------------------------------- the drawing table (cast_king mapping) and the json
DRAWTAB = {}
for (sid, who, i), v in STATES.items():
    DRAWTAB.setdefault(sid, {}).setdefault(who, {})[i] = dict(what=v["what"], cast=v["cast"], new=v["add"])
ALL = {k: shots[k] for k in ORDER if k in shots}
for sid, sh in ALL.items(): sh["drawings"] = DRAWTAB.get(sid, {})
YEAR = [dict(shot=g["sid"], f=g["f"], sand=g["v"], why=g["why"], flip=g["flip"]) for g in sorted(GLASS, key=lambda g: g["f"]) if g["why"] or g["flip"]]
meta = dict(fps=60, on=1, shotlist="shotlist_full.json", shotlist_version=SLJ.get("version"), frames=[0, TOTAL - 1], end_card=END,
            made_by="Choreographer, work/choreo/make_beats_full.py, 2026-12-11",
            locked_camera=sorted(LOCKED, key=int),
            rules="small changes = eased in-betweens of named drawings (drawing -> drawing_b, blend 0 -> 1, in_out_cubic 8-14 f; eye slides 6-12 f; "
                  "wind-up = blend dips below 0 on main gags; settle = blend overshoots 1 and eases back over 8 f); big changes = 1-frame swaps to new full "
                  "drawings with a dy settle (position only) or the Director's cuts; props travel rigid on progress channels; all actors on ones; mouths on a "
                  "2-frame grid; gags land S+1 on the stressed vowel, other beats S-1; no size keys, no shake; the locked throne-room camera never moves; "
                  "quiet zone 44-59: no wind-up, no overshoot; end = the standard end card",
            channels={"blend": "0..1 in-between drawing -> drawing_b (about -0.08 .. 1.06: extrapolate, do not clamp); the expression changes where blend crosses 0.5",
                      "dx, dy": "screen px added to the placed position (rigid); breath loops are in dy",
                      "rot_add": "degrees (the glass flip 0 -> 180 about its centre; the crown's rock; boat rocks)",
                      "sand": "the Year Glass: sand left in the top bulb, 0..1 (0 = empty: every last day)", "flow": "1 = the sand thread runs",
                      "grain": "0..1 the last grain falling from the neck to the heap",
                      "lift, carry": "shot 6: the crown (and the guard's hands) raised lift x 140 px, placed at lerp(K3 head, K1 head, carry)",
                      "crown.slide": "shot 25: the big crown slid down to his nose 0..1", "chain": "shot 8: the last chain lowering 0..1",
                      "sK.in": "shot 9: servant K slid in from its edge 0..1 (1.04 = settle)", "shadow": "shot 21: the guards' shadows over K4 0..1",
                      "up / down": "shots 36 / 40: hanky ripple progress 0..1 left to right (hanky at screen fraction u moves over 8 f when the progress passes u)",
                      "near": "shot 40: his walk toward the lens 0..1 (about 4 % bigger at 1: redraw by depth)", "walk": "shot 52: progress up the path 0..1",
                      "tears, wine, gulp, snore, puff, birds, cloak, bob, sway, wave": "0..1 effects (see each drawing's note)",
                      "lids, p1.lids, p2.lids": "0 open .. 1 shut (slow blinks)", "hands.dy, goblet.rot, lantern.rot, s1.fan": "a part moved rigidly about its joint (px / deg)",
                      "mouth": "'talk' / 'open' / 'o' / None: cast_king draw(mouth=0.45 / 0.85 / 'o' / None = the expression's mouth)",
                      "blink": "True = cast_king draw(blink=1.0) for 3 frames", "light.cycle": "34: the time-lapse day 0..1", "light.sun": "40, 46: the sun breaking through 0..1",
                      "light.bright": "52", "light.shaft": "56", "light.sandlight": "27: flicker +-0.08"},
            year_glass=YEAR)
json.dump(dict(meta=meta, shots=ALL), open(os.path.join(ROOT, "beats_full.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)

# ---------------------------------------------------------------- checks through the real timeline, every frame
from timeline import Timeline
tl = Timeline(os.path.join(ROOT, "shotlist_full.json"), os.path.join(ROOT, "beats_full.json"))
warns = [w for w in tl.warn if "not in the shot list" not in w]
SH = {str(x.id): x for x in tl.shots}
def ast(sid, aid, f): return SH[sid].actor_state(SH[sid].actors[aid], f)
def rest(a, pre):
    d_, db, bl = a.get(pre + "drawing"), a.get(pre + "drawing_b"), a.get(pre + "blend")
    if isinstance(d_, list) or d_ is None: return None
    bl = 0.0 if bl is None else bl
    if bl <= 1e-9: return ("rest", d_)
    if bl >= 1 - 1e-9: return ("rest", db)
    return ("mid", d_, db)
land = []
for b in BEATS:
    sid = b["sid"]; f0, f1 = SHOT[sid]["f0"], SHOT[sid]["f1"]; got = None
    if b["kind"] == "tween":
        pre = (b["part"] + ".") if b["part"] else ""
        ov_ = next((t["over"] for t in TWEENS if t["sid"] == sid and t["actor"] == b["actor"] and t["part"] == b["part"] and t["b"] == b["target"] and t["L"] == b["L"]), 0.0)
        for f in range(max(f0, b["L"] - 14), f1):
            a = ast(sid, b["actor"], f); r_ = rest(a, pre)
            if ov_ and a.get(pre + "drawing_b") == b["target"] and (a.get(pre + "blend") or 0) >= 1 + ov_ - 0.002: got = f; break
            if not ov_ and r_ and r_[0] == "rest" and r_[1] == b["target"]: got = f; break
    elif b["kind"] == "swap":
        for f in range(max(f0 + 1, b["L"] - 14), f1):
            if ast(sid, b["actor"], f).get("drawing") == b["target"] and ast(sid, b["actor"], f - 1).get("drawing") != b["target"]: got = f; break
    elif b["kind"] == "chan":
        for f in range(max(f0, b["L"] - 14), f1):
            v = ast(sid, b["actor"], f).get(b["ch"])
            if v is not None and abs(v - b["v"]) < 1e-3: got = f; break
    elif b["kind"] in ("ripple", "ripplestart"):
        for f in range(max(f0, b["L"] - 14), f1):
            v = ast(sid, b["actor"], f).get(b["ch"]) or 0
            if v > 1e-6: got = f + (7 if b["kind"] == "ripple" else 0); break
    elif b["kind"] == "light":
        for f in range(max(f0, b["L"] - 30), f1):
            if tl.state(f)["light"].get(b["ch"], 0) >= 0.999 * b["v"]: got = f; break
    elif b["kind"] == "lightstart":
        for f in range(max(f0, b["L"] - 14), f1):
            if tl.state(f)["light"].get(b["ch"], 0) > tl.state(f - 1)["light"].get(b["ch"], 0) + 1e-6: got = f; break
    elif b["kind"] == "panx0":
        for f in range(max(f0, b["L"] - 14), f1):
            if tl.state(f)["camera"].get("pan_x", 1) >= -1e-6: got = f; break
    else: got = b["L"]
    S_ = b["S"]
    if not b["anchored"]: lo, hi = b["L"] - 1, b["L"] + 1
    elif b["gag"]: lo, hi = S_, S_ + 3
    elif b["react"]: lo, hi = S_ - 3, S_ + 4
    else: lo, hi = S_ - 3, S_ + 1
    land.append(dict(shot=sid, word=WORDS[b["word"]]["w"] if b["word"] else "", S=S_, planned=b["L"], shown=got, window=[lo, hi], gag=b["gag"], minor=b["minor"],
                     what=b["what"], anchored=b["anchored"], ok=got is not None and lo <= got <= hi))
bad_land = [x for x in land if not x["ok"]]
errors, jumps, bigsteps, stills, px_steps, cam_moved, sand_rise, mouth_bad = [], [], [], [], [], [], [], []
cycles = set()
swapf = {(w["sid"], w["actor"], w["L"]) for w in SWAPS}
flipf = {(fl["sid"], fl["L"]) for fl in FLIPS}
MOUTH_EXPECT = {"42", "43", "45", "46", "47", "51", "52"}
last = {}; prev = None; run = 0; pid = None; prevst = None; lastsand = None; cam0 = {}
def sig(st_):
    cm_ = st_["camera"]; parts = [tuple(sorted((k, round(v, 5) if isinstance(v, float) else v) for k, v in cm_.items()))]
    for aid, a in sorted(st_["actors"].items()): parts.append(tuple((k, round(v, 3) if isinstance(v, float) else str(v)) for k, v in sorted(a.items()) if k != "held_f"))
    parts.append(str({k: round(v, 4) for k, v in st_["light"].items()})); parts.append(str(st_["bg"]))
    return parts
for f in range(TOTAL):
    try: st_ = tl.state(f)
    except Exception as e: errors.append((f, repr(e))); continue
    if f >= END: continue
    sid = str(st_["id"])
    if sid in LOCKED:
        c_ = {k: round(v, 6) for k, v in st_["camera"].items() if isinstance(v, (int, float))}
        if sid not in cam0: cam0[sid] = c_
        elif c_ != cam0[sid] or any(abs(x) > 1e-9 for x in st_["shake"]): cam_moved.append((sid, f))
    for aid, a in st_["actors"].items():
        if a.get("mouth") is not None and sid not in MOUTH_EXPECT: mouth_bad.append((sid, aid, f, "mouth where nobody speaks"))
        if aid == "glass" and "sand" in a:
            sd = a["sand"]
            if lastsand and lastsand[0] == f - 1 and sd > lastsand[1] + 1e-9 and (sid, f) not in flipf and not (sid != lastsand[2]):
                sand_rise.append((sid, f, round(lastsand[1], 4), round(sd, 4)))
            lastsand = (f, sd, sid)
        pres = {""} | {k[:-len("drawing")] for k in a if k.endswith(".drawing")}
        for pre in pres:
            key = (sid, aid, pre); r = rest(a, pre); bl = a.get(pre + "blend")
            if key in last and last[key][0] == f - 1 and (sid, aid, f) not in swapf:
                pr = last[key][1]
                if r and pr and r[0] == "rest" and pr[0] == "rest" and r[1] != pr[1]: jumps.append((sid, aid, pre or "-", f, pr[1], r[1]))
                if r and pr and r[0] == "mid" and pr[0] == "rest" and pr[1] not in (r[1], r[2]): jumps.append((sid, aid, pre or "-", f, pr[1], r[1:]))
                pbl = last[key][2]
                if isinstance(bl, float) and isinstance(pbl, float) and abs(bl - pbl) > 0.5 and a.get(pre + "drawing_b") == last[key][3]: bigsteps.append((sid, aid, pre or "-", f, round(pbl, 3), round(bl, 3)))
            last[key] = (f, r, bl, a.get(pre + "drawing_b"))
        if prevst and str(prevst["id"]) == sid and aid in prevst["actors"]:
            pa = prevst["actors"][aid]
            for ch in ("dx", "dy"):
                dd = abs((a.get(ch) or 0) - (pa.get(ch) or 0))
                if dd > 80: px_steps.append((sid, aid, ch, f, round(dd, 1)))
    s = sig(st_)
    if prev is not None and s == prev and sid == pid: run += 1
    else:
        if run >= 20: stills.append((pid, f - run - 1, f - 1, run + 1))
        run = 0
    prev, pid, prevst = s, sid, st_
# the glass is empty on every last day
lastday = []
for sid, f in (("10", next(b["L"] for b in BEATS if b["sid"] == "10")), ("22", SHOT["22"]["f0"]), ("38", next(b["L"] for b in BEATS if b["sid"] == "38"))):
    v = ast(sid, "glass", f).get("sand"); lastday.append(dict(shot=sid, f=f, sand=v, ok=v is not None and abs(v) < 1e-9))
mouth_missing = [sid for sid in MOUTH_EXPECT if not any(A_.get("mouth") for A_ in ALL[sid]["actors"].values())]
LAD = dict(pose=(8, 14), eyes=(6, 12))
tw_len = [(t["sid"], t["actor"], t["part"], t["kind"], t["n"]) for t in TWEENS if t["kind"] in LAD and not (LAD[t["kind"]][0] <= t["n"] <= LAD[t["kind"]][1])]
edge = []
for t in TWEENS + MOVES + SWAPS:
    f0, f1 = SHOT[t["sid"]]["f0"], SHOT[t["sid"]]["f1"]; st0 = t["start"]
    if st0 <= f0 + 1: continue
    if st0 - f0 < 15 or f1 - st0 < 24: edge.append((t["sid"], t["actor"], t.get("part") or t.get("ch") or t.get("b") or "-", st0, "starts lf %d / %d before the cut" % (st0 - f0, f1 - st0)))
size_keys = [(sid, aid, k["f"]) for sid, sh in ALL.items() for aid, Aa in sh.get("actors", {}).items() for k in Aa["keys"] if any(c in k for c in ("sx", "sy", "scale"))]
quiet_over = [(t["sid"], t["actor"], t["over"], t["wind"]) for t in TWEENS if t["sid"] in QUIET and (t["over"] or t["wind"])]
minor_loud = [(t["sid"], t["actor"], t["over"], t["wind"]) for t in TWEENS for b in BEATS if b["minor"] and b["sid"] == t["sid"] and b["L"] == t["L"] and b["actor"] == t["actor"] and (t["wind"] or t["over"] > 0.03)]
missing = [sid for sid in ORDER if sid not in ALL and sid != "end"]
blink_bad = []
for sid, sh in ALL.items():
    for aid, Aa in sh.get("actors", {}).items():
        for bk in Aa.get("blinks", []):
            if bk["f"] - SHOT[sid]["f0"] < 10 or SHOT[sid]["f1"] - bk["f"] < 15: blink_bad.append((sid, aid, bk["f"], "near a cut"))
            if not eyes_open(sid, aid, bk["f"]): blink_bad.append((sid, aid, bk["f"], "blink on eyes that are not open (shocked/crying/happy/asleep)"))
            for t in TWEENS:
                if t["sid"] == sid and t["actor"] == aid and t["start"] - 3 <= bk["f"] <= t["L"] + 3: blink_bad.append((sid, aid, bk["f"], "inside a move"))
breath_bad = []
for sid, sh in ALL.items():
    for lp in sh.get("loops", []):
        if "breath" in (lp.get("why") or "") and lp["amp"] and not (2.0 <= lp["amp"] <= 3.0): breath_bad.append((sid, lp["target"], lp["amp"]))
gl_ = sorted([x for x in land if x["gag"] and x["shown"]], key=lambda x: x["shown"])
gag_close = [(a["shot"], a["gag"], a["shown"], b["shot"], b["gag"], b["shown"]) for a, b in zip(gl_, gl_[1:]) if 0 < b["shown"] - a["shown"] < 15 and a["gag"] != b["gag"]]
drift_missing = [sid for sid in ALL if sid not in LOCKED and len(ALL[sid]["camera"]) < 3]
tiles = []
fs = sorted((s_["f0"], s_["f1"], str(s_["id"])) for s_ in SLJ["shots"])
for (a0, a1, ai), (b0, b1, bi) in zip(fs, fs[1:]):
    if a1 != b0: tiles.append((ai, a1, bi, b0))
if fs[0][0] != 0 or fs[-1][1] != TOTAL: tiles.append(("ends", fs[0][0], fs[-1][1]))
for sid in ALL:
    if (ALL[sid]["f0"], ALL[sid]["f1"]) != (SHOT[sid]["f0"], SHOT[sid]["f1"]): tiles.append(("beats vs shot list", sid))
mouth_shots = sorted({sid for sid, sh in ALL.items() for aid, Aa in sh.get("actors", {}).items() if Aa.get("mouth")}, key=int)
pose_new = sorted({(v["cast"]["pose"]) for v in STATES.values() if v["cast"] and v["cast"].get("pose") and v["cast"]["pose"] not in CK.POSES})
expr_new = sorted({(v["cast"]["expression"]) for v in STATES.values() if v["cast"] and v["cast"].get("expression") and v["cast"]["expression"] not in CK.EXPRESSIONS})
cast_new = sorted({(v["cast"]["cast"]) for v in STATES.values() if v["cast"] and v["cast"]["cast"] not in CK.CAST})
report = dict(shots=len(ALL), missing_shots=missing, tiling_problems=tiles, beats=len(BEATS), tweens=len(TWEENS), swaps=len(SWAPS), moves=len(MOVES), drawings=len(STATES),
              drawings_added=sorted("%s:%s:%s" % (k[0], k[1], k[2]) for k, v in STATES.items() if v["add"]), landing_problems=bad_land,
              locked_camera_moved=cam_moved[:10], camera_drift_missing=drift_missing, sand_rises_outside_flips=sand_rise[:10], glass_on_last_days=lastday,
              mouth_missing=mouth_missing, mouth_outside_speech=mouth_bad[:10], mouth_shots=mouth_shots, breath_off_2_3px=breath_bad,
              minor_gags_not_subtle=minor_loud, frames_evaluated=TOTAL, evaluation_errors=errors[:5], undeclared_jumps=jumps[:40], blend_steps_over_0_5=bigsteps[:40],
              px_steps_over_80=px_steps[:40], tween_lengths_off_ladder=tw_len, edge_moves=edge, size_keys_on_actors=size_keys, overshoot_in_quiet=quiet_over,
              blinks_badly_placed=blink_bad, still_runs_20f=stills, gags_within_15f=gag_close, timeline_warnings=warns,
              cast_names_new=cast_new, poses_new=pose_new, expressions_new=expr_new, landings=land)
json.dump(report, open(os.path.join(HERE, "selfcheck_full.json"), "w", encoding="utf-8"), indent=1, default=str)
print(json.dumps({k: v for k, v in report.items() if k not in ("landings", "drawings_added")}, indent=0, default=str, ensure_ascii=False))
print("ADD drawings:", len(report["drawings_added"]))

# ---------------------------------------------------------------- swaps per shot: 1-frame swaps + eased in-betweens
RANGES = [("1-4 hook", 1, 4), ("5-10 the rule", 5, 10), ("11-15 the island", 11, 15), ("16-23 the party kings", 16, 23), ("24-34 the young king's year", 24, 34),
          ("35-40 the last day", 35, 40), ("41-43 the boatman", 41, 43), ("44-52 answer and reveal", 44, 52), ("53-59 the moral", 53, 59)]
PERSHOT = {}; BYBATCH = {}
for sid in ORDER:
    if sid not in ALL: continue
    sws = sum(1 for w in SWAPS if w["sid"] == sid and not w.get("unseen")); tws = sum(1 for t in TWEENS if t["sid"] == sid)
    PERSHOT[sid] = dict(swaps=sws, inbetweens=tws, drawings=sum(1 for k in STATES if k[0] == sid))
    bb = BYBATCH.setdefault(SHOT[sid]["batch"], [0, 0, 0]); bb[0] += sws; bb[1] += tws; bb[2] += PERSHOT[sid]["drawings"]
PERRANGE = []
for name, a, b in RANGES:
    ids = [str(k) for k in range(a, b + 1)]
    PERRANGE.append(dict(range=name, swaps=sum(PERSHOT[i]["swaps"] for i in ids), inbetweens=sum(PERSHOT[i]["inbetweens"] for i in ids), drawings=sum(PERSHOT[i]["drawings"] for i in ids)))
json.dump(dict(per_range=PERRANGE, per_batch=BYBATCH, per_shot=PERSHOT), open(os.path.join(HERE, "swapcount.json"), "w"), indent=1)
for r in PERRANGE: print(r)
print("per batch [1-frame swaps, eased in-betweens, drawings]:", BYBATCH)

# ---------------------------------------------------------------- per-frame dumps of the four peak beats (the reference strips are not on disk)
PEAKS = [("2", 132, "the crown lands (G1)", "crown", "k1"), ("40", 4214, "PAY: the ripple and the sun (main turn)", "crowd", "guards"),
         ("46", 4857, "REVEAL: the sun clears the hill", None, "young_king"), ("59", 6232, "LAST FRAME: he looks up and smiles", None, "modern")]
DUMP = []
for sid, L, name, a1, a2 in PEAKS:
    rows = []
    for f in range(L - 36, min(L + 37, SHOT[sid]["f1"])):
        if f < SHOT[sid]["f0"]: continue
        st_ = tl.state(f); r = dict(f=f, cam=round(st_["camera"].get("scale", 1), 5))
        for aid in (a1, a2):
            if aid and aid in st_["actors"]:
                a = st_["actors"][aid]
                r[aid] = {k: (round(v, 3) if isinstance(v, float) else v) for k, v in a.items() if k in ("drawing", "drawing_b", "blend", "dy", "down", "up", "near", "blink", "mouth")}
        r["light"] = {k: round(v, 3) for k, v in st_["light"].items()}
        rows.append(r)
    DUMP.append(dict(shot=sid, L=L, name=name, frames=rows))
json.dump(DUMP, open(os.path.join(HERE, "peak_dumps.json"), "w"), indent=0)

# ---------------------------------------------------------------- beats.md
by_shot = {}
for (sid, who, i), v in STATES.items(): by_shot.setdefault(sid, []).append((who, i, v["what"], v["add"], v["cast"]))
def castcol(c):
    if not c: return "(prop / set)"
    bits = [f"`{c['cast']}`"]
    if c.get("pose"): bits.append(f"pose `{c['pose']}`")
    if c.get("expression"): bits.append(f"expr `{c['expression']}`")
    if c.get("yaw"): bits.append(f"yaw {c['yaw']}")
    if c.get("pitch"): bits.append(f"pitch {c['pitch']}")
    if c.get("look"): bits.append(f"look {tuple(c['look'])}")
    for k in sorted(c):
        if k not in ("cast", "pose", "expression", "yaw", "pitch", "look"): bits.append(f"{k} {c[k]}")
    return ", ".join(bits)
MD = ["# one_year_king: beats (Choreographer, 2026-12-11)", "",
      "Written by `work/choreo/make_beats_full.py` (+ `shots_beats.py`, `checks_beats.py`) -> `beats_full.json` (read by `build/timeline.py`: the default for `shotlist_full.json`, or `ONEYEAR_BEATS`). "
      f"Shot list {SLJ.get('version')}; voice v1 locked; {TOTAL} frames; end card from {END} (no beats: the standard card). Frames are global, 60 fps. Self-check: `work/choreo/selfcheck_full.json`; swap counts: `work/choreo/swapcount.json`; peak dumps: `work/choreo/peak_dumps.json`.", "",
      "## How to read st['actors'][id] (all three Artists)", "",
      "- **Drawings.** `drawing` = the drawing to show; `drawing_b` + `blend` = an eased in-between: draw `lerp(params(drawing), params(drawing_b), blend)`. The params are the cast_king.draw() arguments in the table of each shot (and in `beats_full.json` shots[id].drawings): "
      "lerp `yaw`, `pitch`, `look`, the two POSES' hand points (arms travel round the shoulder), `lids`, any px offset; the `expression` (and mouth shape) changes on the frame blend crosses 0.5. `blend` runs about -0.08 (wind-up) to 1.06 (settle): extrapolate, do not clamp. "
      "`drawing == drawing_b` or `blend == 0`: draw `drawing` as it is. A pose or expression marked `NEW:` is not in cast_king yet (Artist A adds it; list below).",
      "- **Big changes** (the crown planted, the circlet + cushion in 25, K1's wail in 11, the king swaps in 16, the stride in 54, the glass turned over) are a 1-frame change of `drawing`, sometimes with a `dy` settle (position only: no size keys anywhere).",
      "- **The locked camera** (shots " + ", ".join(sorted(LOCKED, key=int)) + ") has one key (scale 1, cx 540, cy 960) and never moves: no drift, no shake. Every other shot has a soft drift (keys outside the shot).",
      "- **The Year Glass**: actor `glass`, `sand` = sand left in the top bulb (0..1), `flow` 1 = the thread runs, `grain` 0..1 = the last grain falling, `rot_add` = the flip about its centre (180 deg from upright in 20; 90 deg from the `tilted` drawing, which is already on its side, in 7 and 26), then the next drawing at 0. The sand never rises except on a flip and is 0 on every last day (10, 22, 38). The whole curve is in meta.year_glass and in the table below.",
      "- **Breath** is a dy loop (2-3 px, 100-120 f) added into `dy`; sobs and bobs are separate dy loops. **Blinks** are 3 frames shut (`blink` True), placed only on open eyes (never on frozen/surprised, crying, happy-shut or asleep faces).",
      "- **Mouths** (`mouth`): the boatman in 42-43 ('Every king cried on this day. Why are you smiling?'), the young king in 45, 46, 47, 51, 52 ('because ... the rest of my life'). 'talk' / 'open' / 'o' = cast_king mouth 0.45 / 0.85 / 'o'; None = the expression's own mouth (closed).", ""]
for batch, title in (("A", "Artist A"), ("B", "Artist B"), ("C", "Artist C")):
    ids = [sid for sid in ORDER if sid in ALL and SHOT[sid].get("batch") == batch]
    MD += [f"## {title}: shots {', '.join(ids)}  ({BYBATCH[batch][2]} drawings; {BYBATCH[batch][0]} one-frame swaps + {BYBATCH[batch][1]} eased in-betweens)", ""]
    for sid in ids:
        s = SHOT[sid]
        MD += [f"### Shot {sid}  f{s['f0']}-{s['f1'] - 1}  \"{s['words']}\"{'  LOCKED CAMERA' if sid in LOCKED else ''}", "", "| actor | drawing id | what | cast_king |", "|---|---|---|---|"]
        for who, i, what, add, c in by_shot.get(sid, []): MD.append(f"| {who} | `{i}`{' (NEW)' if add else ''} | {what} | {castcol(c)} |")
        MD += [""] + [f"- f{f} {who}: {what}" for f, who, what in sorted(notes.get(sid, []), key=lambda x: x[0])] + [""]
MD += ["## Swap count per shot range", "", "| range | 1-frame swaps | eased in-betweens | drawings |", "|---|---|---|---|"]
for r in PERRANGE: MD.append(f"| {r['range']} | {r['swaps']} | {r['inbetweens']} | {r['drawings']} |")
MD += ["", "## The Year Glass over the film", "", "| shot | frame | sand | why |", "|---|---|---|---|"]
for y in YEAR: MD.append(f"| {y['shot']} | {y['f']} | {y['sand']} | {y['why'] or ''}{' (flip)' if y['flip'] else ''} |")
MD += ["", "## For Artist A's cast file (cast_king.py)", "",
       "- Cast names not in CAST yet: " + ", ".join(f"`{x}`" for x in cast_new),
       "- Poses not in POSES yet: " + ", ".join(f"`{x}`" for x in pose_new),
       "- Expressions not in EXPRESSIONS yet: " + ", ".join(f"`{x}`" for x in expr_new),
       "- Extra keys in the mapping (`hands_dx`, `hands_dy`, `lids`, `neck`, `tilt`, `brow_l`, `legs`, `prop`, `crown`, `eyes`, `hammer`, `mouth`) are offsets the Artist applies on top of the pose; they lerp with `blend`.", "",
       "## Where the shot list's timing was not honoured", "",
       "- Every beat moved from the Director's word start + 1 to the stressed vowel (S + 1 for gags, S - 1 for the rest): table below.",
       "- 2: the crown lands on 'be-COME' S+1 (132, as the Director); K1's freeze is an eased 10 f eye roll 2 f later; the crown dips 6 px on position (no size squash).",
       "- 4: the painter's move is 8 f with a 4 f wind-up (a 10 + 6 would start 12 f after the cut).",
       "- 6: the crown travels on progress channels (`lift`, `carry`) in the guard's hands between 'new' and 'chosen', so it is never in two places.",
       "- 7: the flip lands on S+2 of 'ONE' (670): S-1 would start the flip 6 f after the cut.",
       "- 8: the drumstick changes hands on the landing frame (the servant's hand comes in from the top 12 f before).",
       "- 9: the six servants slide in (position 4 % settle), not pop.",
       "- 16: no settles on the king swaps (the Director: nothing eases); the toast bob is one loop shared by K2-K4.",
       "- 20: K4 shoves the glass over with one hand while he toasts (one beat, not two).",
       "- 24: the servants' bow (Director's note) is keyed on a new `servants` actor (`bow_rows` -> `bow_rows_down`).",
       "- 28: the servants' second look (back at the pile) is cut: one accent a second.",
       "- 29: he walks in and stops at the glass; he does not walk out again (it would start inside the last 24 f).",
       "- 30: the farmer is his own actor (`farmer`), stepping in from the left while the builder steps out right.",
       "- 34: the smoke is on 'YEAR' (3589) as a fill from the cut, not on 'went' ('went' 3616 and 'by' 3628 are 12 f apart).",
       "- 39: the eye lift is a 6 f slide landing S+3 of 'walked' (a 10 f look would start 11 f after the cut).",
       "- 40: the hanky ripple STARTS on 'SMIL-ing' (4214) and runs 40 f; the guards' hands drop 8 f later (both would otherwise start inside the first 15 f).",
       "- 44: no mouth: 'The young king said' is narration; his mouth starts on 'because' (45), as the lead asked (the Director's note said mouth in 44).",
       "- 47: 'anymore' is hedged on the lexical stress MORE (5043); the loudest syllable is AN (5022).",
       "- 18, 19, 32: no beat (the gag is the picture on the cut).",
       "- 8: the drumstick hand-over swap (servant `arm_empty`) is on the landing frame, 23 f before the cut: it is part of the beat, not a new move.",
       "- 2: the crown's last two falling frames step 80-89 px (a 12 f drop from the top edge): a smear on the last 4 frames is welcome.", "",
       "## Stress table (beat words)", "", "| word | text | word starts | S (stressed vowel) | how read |", "|---|---|---|---|---|"]
for i in sorted(USED): MD.append(f"| {i} | {WORDS[i]['w']} | {WORDS[i]['f0']} | {S(i)} | {OV[i][1]} |")
MD += ["", "## Landing check (through build/timeline.py)", "", "| shot | word | S | planned | shown | window | gag | what |", "|---|---|---|---|---|---|---|---|"]
for x in land: MD.append(f"| {x['shot']} | {x['word']} | {x['S']} | {x['planned']} | {x['shown']} | {x['window'][0]}-{x['window'][1]} | {(x['gag'] or '') + (' minor' if x['minor'] else '')} | {x['what']}{'' if x['ok'] else ' **OUT OF WINDOW**'} |")
open(os.path.join(ROOT, "beats.md"), "w", encoding="utf-8").write("\n".join(MD) + "\n")
print("wrote beats_full.json + beats.md;", len(BEATS), "beats,", len(STATES), "drawings")
