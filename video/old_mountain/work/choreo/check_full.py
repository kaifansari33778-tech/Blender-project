# exec'd at the end of make_beats_full.py (shares its globals): checks through the real build/timeline.py on every frame, writes selfcheck_full.json,
# the Choreographer section of motion_notes.md and swaps_full.txt (every swap frame per shot, for the lead's render checks).
# Copied from video/dog_farmer/work/choreo/check_full.py; new here: pop scan (shotutil.pop_scan) on every actor, the jolt in 4, the matched framings
# of the top-down lock / the montage / the tiers / 55-56, G3 (no blink, no overshoot), the freeze before the main turn, the new landing kinds.
sys.path.insert(0, os.path.join(ROOT, "build"))
from timeline import Timeline
import shotutil
tl = Timeline(os.path.join(ROOT, "shotlist_full.json"), os.path.join(ROOT, "beats_full.json"))
warns = list(tl.warn)
SH = {str(x.id): x for x in tl.shots}
def ast(sid, aid, f): return SH[sid].actor_state(SH[sid].actors[aid], f)
def in_quiet(f): return quiet_at(f)
def on_screen(a): return a.get("drawing_b") if (a.get("blend") or 0) >= 0.5 else a.get("drawing")

# ---------------------------------------------------------------- landings
land = []
for b in BEATS:
    sid = b["sid"]; f0, f1 = SHOT[sid]["f0"], SHOT[sid]["f1"]; got = None; lo_ = max(f0, b["L"] - 8)
    k = b["kind"]
    if k in ("swap", "half"):
        got = next((f for f in range(lo_, f1) if ast(sid, b["actor"], f).get("drawing_b") == b["target"] and (ast(sid, b["actor"], f).get("blend") or 0) >= 0.5
                    and not (f > lo_ and on_screen(ast(sid, b["actor"], f - 1)) == b["target"])), None)
    elif k in ("ease", "contact"):
        got = next((f for f in range(lo_, f1) if ast(sid, b["actor"], f).get("drawing_b") == b["target"] and (ast(sid, b["actor"], f).get("blend") or 0) >= 1 - 1e-6), None)
    elif k in ("reactstart", "easestart"):
        g = next((f for f in range(lo_, f1) if ast(sid, b["actor"], f).get("drawing_b") == b["target"] and (ast(sid, b["actor"], f).get("blend") or 0) > 1e-6), None); got = g - 1 if g else None
    elif k == "cut":
        got = f0 if on_screen(ast(sid, b["actor"], f0)) == b["target"] else None
    elif k == "cross":
        got = next((f for f in range(lo_, f1) if (ast(sid, b["actor"], f).get("path") or 0) >= (ast(sid, b["target"], f).get("path") or 0)), None)
    elif k == "chan":
        got = next((f for f in range(max(f0, b["L"] - 30), f1) if abs((ast(sid, b["actor"], f).get(b["ch"]) or 0) - b["v"]) < 1e-6), None)
    elif k == "light":
        got = next((f for f in range(lo_, f1) if tl.state(f)["light"].get(b["ch"], 0) >= b["v"] - 1e-6), None)
    elif k == "lightstart":
        g = next((f for f in range(lo_, f1) if tl.state(f)["light"].get(b["ch"], 0) > tl.state(f0)["light"].get(b["ch"], 0) + 1e-6), None); got = g - 1 if g else None
    elif k == "lightfrom":
        g = next((f for f in range(lo_, f1) if tl.state(f)["light"].get(b["ch"], 0) > b["v"] + 1e-6), None); got = g - 1 if g else None
    elif k == "overlay":
        got = next((f for f in range(lo_, f1) if tl.state(f)["overlays"].get(b["actor"], {}).get("p", 0) >= 1 - 1e-6), None)
    S_ = b["S"]
    if b["rule"] == "free" or S_ is None: lo, hi = b["L"] - 1, b["L"] + 1
    elif b["rule"] == "gag": lo, hi = S_, S_ + 3
    elif b["rule"] == "react": lo, hi = b["act"] + 1, b["act"] + 4
    else: lo, hi = S_ - 3, S_ + 1
    land.append(dict(shot=sid, word=WORDS[b["word"]]["w"] if b["word"] else "", S=S_, rule=b["rule"], planned=b["L"], shown=got, window=[lo, hi], gag=b["gag"],
                     actor=b["actor"], kind=k, what=b["what"], ok=got is not None and lo <= got <= hi and got == b["L"]))
bad_land = [x for x in land if not x["ok"]]
gags = sorted([(x["shown"], x["shot"], x["gag"], x["word"]) for x in land if x["gag"] and x["shown"] is not None])
gag_quiet = [x for x in land if x["gag"] and x["shown"] and in_quiet(x["shown"])]
gag_close = [(a[0], a[1], b_[0], b_[1]) for a, b_ in zip(gags, gags[1:]) if 0 < b_[0] - a[0] < 15 and a[1] == b_[1]]

# ---------------------------------------------------------------- every frame
def sig(st_, cam=True):
    parts = [tuple(sorted((k, round(v, 5) if isinstance(v, float) else v) for k, v in st_["camera"].items()))] if cam else []
    parts.append(tuple(round(x, 3) for x in st_["shake"]))
    for aid, a in sorted(st_["actors"].items()): parts.append(tuple((k, round(v, 3) if isinstance(v, float) else str(v)) for k, v in sorted(a.items()) if k != "held_f"))
    for oid, o in sorted(st_["overlays"].items()): parts.append((oid, tuple((k, round(v, 3) if isinstance(v, float) else str(v)) for k, v in sorted(o.items()) if k != "since_in" and not isinstance(v, dict))))
    parts.append(str({k: round(v, 4) for k, v in st_["light"].items()})); parts.append(str({k: {c: round(x, 4) for c, x in v.items()} for k, v in st_["bg"].items()}))
    parts.append(str({k: round(v, 4) for k, v in st_["travel"].items()}))
    return parts
def camxy(cm, sh=(0, 0)):
    s = cm.get("scale", 1.0); cx = cm.get("cx", 540); cy = cm.get("cy", 960)
    return cx + s * (GX - cx) + (cm.get("pan_x") or 0) + sh[0], cy + s * (GY - cy) + (cm.get("pan_y") or 0) + sh[1]
MONO = ("cloud", "shadow", "dusk", "strip", "sweep", "grey", "dim", "flood", "tier", "sunset", "season", "dark", "day", "sun", "warm")
errors, still, camonly, drift, bigsteps, pxsteps, frames_in, quiet_over, states, fallback, light_back = [], {}, {}, {}, [], [], {}, [], {}, [], []
prev = None
for f in range(TOTAL):
    try: st_ = tl.state(f)
    except Exception as e: errors.append((f, repr(e))); prev = None; continue
    states[f] = st_
    if f >= END: continue
    sid = str(st_["id"]); frames_in[sid] = frames_in.get(sid, 0) + 1
    if in_quiet(f):
        for aid, a in st_["actors"].items():
            if isinstance(a.get("blend"), float) and a["blend"] > 1 + 1e-6: quiet_over.append((sid, aid, f, round(a["blend"], 4)))
    if prev is not None and str(prev["id"]) == sid:
        if sig(st_) == sig(prev): still[sid] = still.get(sid, 0) + 1
        if sig(st_, False) == sig(prev, False): camonly[sid] = camonly.get(sid, 0) + 1
        for ch in MONO:
            if st_["light"].get(ch, 0) < prev["light"].get(ch, 0) - 1e-9: light_back.append((sid, ch, f))
        x1, y1 = camxy(st_["camera"]); x0, y0 = camxy(prev["camera"]); d = float(np.hypot(x1 - x0, y1 - y0).mean())
        drift.setdefault(sid, []).append(d)
        for aid, a in st_["actors"].items():
            pa = prev["actors"].get(aid, {})
            bl, pb = a.get("blend"), pa.get("blend")
            if isinstance(bl, float) and isinstance(pb, float) and a.get("drawing_b") == pa.get("drawing_b") and a.get("drawing") == pa.get("drawing") and abs(bl - pb) > 0.6:
                bigsteps.append((sid, aid, f, round(pb, 3), round(bl, 3)))
            if isinstance(bl, float) and isinstance(pb, float) and a.get("drawing_b") == pa.get("drawing_b") and a.get("drawing") == pa.get("drawing") and pb >= 1 - 1e-6 and bl < 1 - 1e-6:
                fallback.append((sid, aid, f, round(pb, 4), round(bl, 4)))
            for ch in ("dx", "dy"):
                if abs((a.get(ch) or 0) - (pa.get(ch) or 0)) > 8: pxsteps.append((sid, aid, ch, f, round((a.get(ch) or 0) - (pa.get(ch) or 0), 2)))
    prev = st_
shot_stats = {}
for sid in ALL:
    n = frames_in.get(sid, 0); d = drift.get(sid, [0])
    shot_stats[sid] = dict(frames=n, still_pct=round(100 * still.get(sid, 0) / max(1, n), 1), camera_only_pct=round(100 * camonly.get(sid, 0) / max(1, n), 1),
                           drift_min_px=round(min(d), 3), drift_mean_px=round(float(np.mean(d)), 3), cam=CAMS.get(sid))
drift_low = {k: v["drift_min_px"] for k, v in shot_stats.items() if v["drift_min_px"] < 0.5}
still_high = {k: v["still_pct"] for k, v in shot_stats.items() if v["still_pct"] > 21}
camonly_high = {k: v["camera_only_pct"] for k, v in shot_stats.items() if v["camera_only_pct"] > 21}

# ---------------------------------------------------------------- pop scan (dog_farmer lesson): the drawing on screen never goes A -> B -> A within 3 frames
pops = []
for sid in ALL:
    f0, f1 = SHOT[sid]["f0"], SHOT[sid]["f1"]; acts = list(SH[sid].actors)
    pops += [(sid,) + p for p in shotutil.pop_scan(lambda f: {a: on_screen(states[f]["actors"][a]) for a in acts}, f0, f1, acts)]
# latch: after each swap's landing, the landed drawing stays on screen until that actor's next change starts
latch_bad = []
for t in CHANGES:
    if t["kind"] in ("swap", "react", "contact", "refold") and t["b"] not in ("brows",):
        nxt = min([u["start"] for u in CHANGES if u["sid"] == t["sid"] and u["actor"] == t["actor"] and u["start"] > t["L"]] + [SHOT[t["sid"]]["f1"]])
        bad = [f for f in range(t["L"], nxt) if on_screen(states[f]["actors"][t["actor"]]) != t["b"]]
        if bad: latch_bad.append((t["sid"], t["actor"], t["b"], bad[:3]))

# ---------------------------------------------------------------- the jolt (shot 4 only), matched framings, G3, the freeze before the main turn
jolt = [(f, tuple(round(x, 2) for x in states[f]["shake"])) for f in range(SHOT["4"]["f0"], SHOT["4"]["f1"]) if states[f]["shake"] != (0.0, 0.0)]
shake_elsewhere = sorted({str(states[f]["id"]) for f in range(END) if states[f]["shake"] != (0.0, 0.0) and str(states[f]["id"]) != "4"})
def cam0(f): c = states[f]["camera"]; return (round(c["scale"], 5), c["cx"], c["cy"])
matches = {"top-down lock 4/21/22/23/45/53/58": [cam0(SHOT[s]["f0"]) for s in ("4", "21", "22", "23", "45", "53", "58")],
           "montage 42/43/44": [cam0(SHOT[s]["f0"]) for s in ("42", "43", "44")],
           "55 last / 56 first": [cam0(SHOT["55"]["f1"] - 1), cam0(SHOT["56"]["f0"])],
           "tiers 31/32/33 (1.0 / 1.05 / 1.10)": [cam0(SHOT[s]["f0"]) for s in ("31", "32", "33")]}
match_bad = {k: v for k, v in matches.items() if not k.startswith("tiers") and len(set(v)) > 1}
if [m[0] for m in matches["tiers 31/32/33 (1.0 / 1.05 / 1.10)"]] != [1.0, 1.05, 1.1]: match_bad["tiers"] = matches["tiers 31/32/33 (1.0 / 1.05 / 1.10)"]
g3_bad = [(str(states[f]["id"]), f, aid) for f in range(SHOT["21"]["f0"], SHOT["23"]["f1"]) for aid, a in states[f]["actors"].items()
          if a.get("blink") or (isinstance(a.get("blend"), float) and a["blend"] > 1 + 1e-6)]
fz0 = 3405
freeze35 = [f for f in range(fz0, SHOT["35"]["f1"]) if on_screen(states[f]["actors"]["old"]) != "pillow_eyes_jupan" or abs((states[f]["actors"]["old"].get("dy") or 0)) > 1e-6]

# blinks on faces that must not blink (shocked, staring, deadpan, eyes shut, laughing, falling, rolling)
NOBLINK = {"walk_hum_34FR_low", "trip_34FR_low", "fall_rigid_34F", "roll_cycle_4_on2", "roll_in_topdown", "flat_back_swirl", "flat_back_eyes_down", "close_white_34FR",
           "close_pink_34FR", "sit_stare_34FL", "walk_shaking_34FL", "walk_lookback_34R", "lie_closed_mouth_34FL", "lie_turned_away_34RL", "bed_topdown_flat", "bed_topdown_flick",
           "bed_topdown_sweep", "tier4_arm_out_low", "pillow_eyes_jupan", "bolt_upright_low_34FL", "seated_surprised_34FL", "under_quilt_hand_up", "fling_quilt_34FR",
           "rise_one_knee_34FR", "stride_34FR_low", "trust_stand_34FL_low", "trust_fall_30", "trust_fall_70", "roll_laugh_cycle", "roll_land_bounce", "climb_all_fours_cycle",
           "roll_far", "angel_cycle_2", "angel_laugh_louder", "roll_in_far", "pillow_bg_34FR", "pillow_bg_lit", "turn_watch_34L"}
blink_face = []
for f in range(END):
    for aid, a in states[f]["actors"].items():
        if a.get("blink") and on_screen(a) in NOBLINK: blink_face.append((str(states[f]["id"]), aid, f, on_screen(a)))

# ---------------------------------------------------------------- rules on the keys
edge = []
for t in CHANGES + MOVES:
    if t["actor"] in ("camera",) or (t["sid"], t["actor"]) in EXEMPT: continue
    f0, f1 = SHOT[t["sid"]]["f0"], SHOT[t["sid"]]["f1"]
    if t["start"] - f0 < 15 or f1 - t["start"] <= 24: edge.append((t["sid"], t["actor"], t.get("b") or t.get("ch"), t["start"], f"starts lf {t['start'] - f0}, {f1 - t['start']} f before the cut"))
quiet_bad = [(t["sid"], t["actor"], t["b"], t["over"]) for t in CHANGES if in_quiet(t["L"]) and t["over"]]
quiet_swaps = [(t["sid"], t["actor"], t["b"], t["kind"]) for t in CHANGES if in_quiet(t["L"]) and t["kind"] not in ("eased", "react")]
quiet_fast = [(t["sid"], t["actor"], t["b"], t["n"]) for t in CHANGES if in_quiet(t["L"]) and t["n"] < 10]
quiet_windups = [(sid, aid, k["f"]) for sid, sh in ALL.items() if sid in QUIET_SHOTS for aid, Aa in sh.get("actors", {}).items() for k in Aa["keys"] if "wind-up" in str(k.get("why", ""))]
size_keys = [(sid, aid, k["f"]) for sid, sh in ALL.items() for aid, Aa in sh.get("actors", {}).items() for k in Aa["keys"] if any(c in k for c in ("sx", "sy", "scale"))]
shake_shots = sorted({sid for sid, sh in ALL.items() if sh.get("shake")}, key=int)
blink_bad = []
for sid, sh in ALL.items():
    for aid, Aa in sh.get("actors", {}).items():
        for bk in Aa.get("blinks", []):
            if bk["f"] - SHOT[sid]["f0"] < 10 or SHOT[sid]["f1"] - bk["f"] < 15: blink_bad.append((sid, aid, bk["f"], "near a cut"))
            for t in CHANGES + MOVES:
                if t["sid"] == sid and t["actor"] == aid and t["start"] - 3 <= bk["f"] <= t.get("end", t["L"]) + 3: blink_bad.append((sid, aid, bk["f"], "inside a move"))
blink_gaps = {}
for sid, sh in ALL.items():
    for aid, Aa in sh.get("actors", {}).items():
        bl = sorted(b["f"] for b in Aa.get("blinks", []))
        for a_, b_ in zip(bl, bl[1:]):
            if b_ - a_ < 90: blink_gaps.setdefault(sid, []).append((aid, a_, b_))
breath_bad = [(sid, L["target"], L["amp"], L["period"]) for sid, sh in ALL.items() for L in sh.get("loops", []) if L["channel"] == "dy" and "breath" in L.get("why", "")
              and L["f1"] > L["f0"] and not (2.0 <= L["amp"] <= 3.0 and 108 <= L["period"] <= 300)]
ids_add = sorted({(d["shot"], d["who"], d["id"]) for d in STATES.values() if d["add"]}, key=lambda x: int(x[0]))
missing = [sid for sid in ORDER if sid not in ALL and sid != "end"]
tags = {}
for sid, sh in ALL.items():
    for o in sh.get("overlays", []): tags.setdefault(o["id"], []).append((sid, o["f_in"], o["f_out"], (o.get("out") or {}).get("kind", "cut")))
acc = {}
for t in CHANGES: acc.setdefault((t["sid"], t["actor"]), []).append(t["L"])
close_accents = [(k[0], k[1], a, b) for k, v in acc.items() for a, b in zip(sorted(v), sorted(v)[1:]) if b - a < 60]
report = dict(shots=len(ALL), missing_shots=missing, beats=len(BEATS), gags=gags, gag_in_quiet_zone=gag_quiet, gags_under_15f_in_one_shot=gag_close, changes=len(CHANGES), moves=len(MOVES),
              drawings=len(STATES), drawings_added=ids_add, landing_problems=bad_land, frames_evaluated=TOTAL, evaluation_errors=errors[:5],
              pop_backs=pops[:40], latch_breaks=latch_bad[:40],
              blend_steps_over_0_6=bigsteps[:40], state_falls_back=fallback[:40], light_ramps_fall_back=light_back[:20], px_steps_over_8=pxsteps[:40], edge_moves=edge,
              edge_exempt={f"{k[0]} {k[1]}": v for k, v in EXEMPT.items()}, overshoot_in_quiet=quiet_bad, swaps_in_quiet=quiet_swaps,
              fast_in_quiet=quiet_fast, windups_in_quiet=quiet_windups, blend_over_1_in_quiet=quiet_over[:20], jolt=jolt, shake_outside_4=shake_elsewhere,
              g3_blinks_or_overshoot=g3_bad[:10], freeze_before_main_turn_breaks=freeze35[:10], matched_framings=matches, match_problems=match_bad, blinks_on_noblink_faces=blink_face[:20],
              size_keys_on_actors=size_keys, shake_shots=shake_shots, blinks_badly_placed=blink_bad, blinks_under_90f_apart=blink_gaps, breath_out_of_range=breath_bad, drift_under_0_5px=drift_low,
              still_over_21pct=still_high, camera_only_over_21pct=camonly_high, accents_under_60f=close_accents, tags=tags, timeline_warnings=warns, shot_stats=shot_stats, landings=land)
json.dump(report, open(os.path.join(HERE, "selfcheck_full.json"), "w", encoding="utf-8"), indent=1, default=str)
print(json.dumps({k: v for k, v in report.items() if k not in ("landings", "shot_stats", "drawings_added", "gags", "tags", "matched_framings", "edge_exempt")}, indent=0, default=str, ensure_ascii=False))
print("ADD drawings:", ids_add)
print("drift min/mean px, still %, camera-only %:", {k: (v["drift_min_px"], v["drift_mean_px"], v["still_pct"], v["camera_only_pct"]) for k, v in shot_stats.items()})

# ---------------------------------------------------------------- swap frames per shot (B first on screen) for the lead
SW = {}
for t in CHANGES:
    eased = t["kind"] in ("eased", "react") and t["n"] > 2
    SW.setdefault(t["sid"], []).append((t["start"] + t["n"] // 2 if eased else t["L"], t["actor"], t["a"], t["b"], t["kind"], t["L"], t["n"]))
def swtxt(x):
    f, a, fa, b, k, L, n = x
    if k in ("eased", "react") and n > 2: return f"{f} {a}: {fa} -> {b} (eased {L - n}-{L}: blend .5 on {f}, at rest {L})"
    return f"{f} {a}: {fa} -> {b}" + {"contact": " (contact)", "swapback": " (back)", "react": " (reaction)", "refold": " (refold)"}.get(k, "")
lines = ["# old_mountain swap frames (Choreographer, work/choreo/make_beats_full.py). Frame = the first frame drawing B is on screen (blend >= .5); eased rows give the",
         "# in-between's start-arrival (lerp by blend; a thresholding reader switches at the middle). Rolls (2, 3, 4, 40, 41, 42-44, 46) are per-frame `path` + `roll` keys, not swaps.", ""]
for sid in ORDER:
    if sid in SW: lines.append(f"{sid}: " + "; ".join(swtxt(x) for x in sorted(SW[sid], key=lambda y: y[0])))
    elif sid in ALL: lines.append(f"{sid}: none (held drawings; paths, loops and the camera only)")
open(os.path.join(HERE, "swaps_full.txt"), "w").write("\n".join(lines) + "\n")

# ---------------------------------------------------------------- the Choreographer section of motion_notes.md
by_shot = {}
for d in STATES.values(): by_shot.setdefault(d["shot"], []).append(d)
MARK = "<!-- CHOREOGRAPHER SECTION (written by work/choreo/make_beats_full.py; everything below is regenerated) -->"
MD = [MARK, "", "# Choreographer: how everything moves (for Artists A, B, C), 2026-12-11", "",
      "From `work/choreo/make_beats_full.py` (+ `check_full.py`), which writes `beats_full.json` (read by `build/timeline.py` through `MOUNTAIN_BEATS` or the default next to "
      f"shotlist_full.json), `work/choreo/selfcheck_full.json` and `work/choreo/swaps_full.txt`. {TOTAL} frames, end card from {END}. Global frames at 60 fps. "
      "The Director's notes above stay as the brief; where this section differs, this section is what `beats_full.json` does.", "",
      "## How to read the beats (every shot)", "",
      "- **drawing / drawing_b / blend.** blend >= .5 means drawing B is on screen. Rows marked *eased* (every change in the quiet zones: shots 5-20, 24-30, 47-60) are drawn "
      "as in-betweens by blend (lerp lids, arms, the quilt, the bead) instead of switching at .5. blend runs a little past 1 (1.06-1.10) for a few frames after a gag swap: "
      "that is the settle; draw B there. Never past 1 in a quiet shot or in G3 (21-23).",
      "- **`marks`** in each shot of beats_full.json lists its exact landing frames (frame, actor, target, word, stressed-vowel frame S). Code against those numbers.",
      "- **Swaps** are 2 f: blend 0 on L-1, .5 on L, 1.0x on L+1. Every swap latches: the landed drawing stays on screen until that actor's next change (pop scan clean).",
      "- **Rolls and falls** (`path` 0-1 along the slope or the fall line, `roll` deg of body rotation, `arc` 0-1 + `rot_add` deg for flights) are keyed on every frame: "
      "place the body at `path` along the shot's slope and rotate the drawing by `roll`. Grass stains (`stains` 0-1) step up once per roll and hold.",
      "- **dx, dy** are screen px (breath 2-3 px on 120-150 f; frail in bed slower). No size keys on any actor. `blink` True = shut (3 f), never on shocked, staring or deadpan faces. "
      "`mouth` tracks: the boy lip-syncs his question in 31-34; other talkers flap on their line.",
      "- **Light** (`st['light']`): every ramp ARRIVES and then HOLDS (no ramp falls back). G3's `grey` steps .10/.30/.50 on the three numbers; the tiers' `tier` .25/.5/.75/1.0.",
      "- **Camera** through `scenelib.camera(c, st)`: every shot drifts (scale never under 1.0) so the picture moves >= 0.5 px a frame. Matched framings open identically: "
      "the top-down lock 4/21/22/23/45/53/58 (1.02), the montage 42/43/44, 55's last = 56's first, the tiers 31/32/33 at 1.0/1.05/1.10. "
      "**The one jolt**: shot 4 `st['shake']` on 'flat' (12 px, 8 f, down).", ""]
for batch, title in (("A", "Batch A - Artist A: shots 1-6, 9-11, 39-41, 59-60"), ("B", "Batch B - Artist B: shots 13-25, 27-37"), ("C", "Batch C - Artist C: shots 7, 8, 12, 26, 38, 42-58")):
    MD += [f"## {title}", ""]
    for sid in ORDER:
        if sid not in shots or SHOT[sid].get("batch") != batch: continue
        s = SHOT[sid]; c_ = CAMS[sid]
        MD += [f"### Shot {sid}   frames {s['f0']}-{s['f1'] - 1}   \"{s.get('words', '')}\"   {'QUIET   ' if sid in QUIET_SHOTS else ''}camera {c_['direction']} {c_['z0']} -> {c_['z1']} about {c_['about']} ({c_['pct_per_s']} %/s linear)", "",
               "| actor | drawing | what |", "|---|---|---|"]
        for d in by_shot.get(sid, []): MD.append(f"| {d['who']} | `{d['id']}`{' **ADD**' if d['add'] else ''} | {d['what']} |")
        MD += ["", "| frame | who | what |", "|---|---|---|"]
        for f, who, what in sorted(notes.get(sid, []), key=lambda x: x[0]): MD.append(f"| {f} | {who} | {what} |")
        MD += ["", "**Swap frames (B first on screen):** " + ("; ".join(swtxt(x) for x in sorted(SW.get(sid, []), key=lambda y: y[0])) or "none"),
               "", "**Reads:** " + ("; ".join(x.split(": ", 1)[1] for x in needs[batch] if x.startswith(f"shot {sid}:")) or "-"), ""]
MD += ["## End card", "", f"Frames {END}-{TOTAL - 1}: the standard UNLEARN card; no beats.", "",
       "## Changes from the Director's plan", ""] + [f"- {c}" for c in CHANGES_FROM_PLAN] + ["",
       "## Stress table (beat words)", "", "| word | text | word starts | S (stressed vowel) | how read |", "|---|---|---|---|---|"]
for i in sorted(USED):
    if i in OV: MD.append(f"| {i} | {WORDS[i]['w']} | {WORDS[i]['f0']} | {S(i)} | {OV[i][1]} |")
MD += ["", "## Landing check (through build/timeline.py)", "", "| shot | word | S | rule | planned | shown | window | gag | what |", "|---|---|---|---|---|---|---|---|---|"]
for x in land: MD.append(f"| {x['shot']} | {x['word']} | {x['S']} | {x['rule']} | {x['planned']} | {x['shown']} | {x['window'][0]}-{x['window'][1]} | {x['gag'] or ''} | {x['what']}{'' if x['ok'] else ' **OUT OF WINDOW**'} |")
path = os.path.join(ROOT, "motion_notes.md"); txt = open(path, encoding="utf-8").read()
if MARK in txt: txt = txt[:txt.index(MARK)]
open(path, "w", encoding="utf-8").write(txt.rstrip() + "\n\n" + "\n".join(MD) + "\n")
print("wrote beats_full.json + motion_notes.md section + swaps_full.txt;", len(BEATS), "beats,", len(STATES), "drawings,", len(CHANGES), "changes")
