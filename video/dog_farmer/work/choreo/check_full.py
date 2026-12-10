# exec'd at the end of make_beats_full.py (shares its globals): checks through the real build/timeline.py on every frame, writes selfcheck_full.json,
# the Choreographer section of motion_notes.md and swaps_full.txt (every swap frame per shot, for the lead's render checks).
sys.path.insert(0, os.path.join(ROOT, "build"))
from timeline import Timeline
tl = Timeline(os.path.join(ROOT, "shotlist_full.json"), os.path.join(ROOT, "beats_full.json"))
warns = list(tl.warn)
SH = {str(x.id): x for x in tl.shots}
def ast(sid, aid, f): return SH[sid].actor_state(SH[sid].actors[aid], f)
SHOT_OF = {}
for sid in ORDER:
    for f in range(SHOT[sid]["f0"], SHOT[sid]["f1"]): SHOT_OF[f] = sid
def in_quiet(f): return SHOT_OF.get(f) in QUIET_SHOTS or 4593 <= f < END
def on_screen(a): return a.get("drawing_b") if (a.get("blend") or 0) >= 0.5 else a.get("drawing")

# ---------------------------------------------------------------- landings
land = []
for b in BEATS:
    sid = b["sid"]; f0, f1 = SHOT[sid]["f0"], SHOT[sid]["f1"]; got = None; lo_ = max(f0, b["L"] - 8)
    if b["kind"] in ("swap", "half"):
        got = next((f for f in range(lo_, f1) if ast(sid, b["actor"], f).get("drawing_b") == b["target"] and (ast(sid, b["actor"], f).get("blend") or 0) >= 0.5
                    and not (f > lo_ and on_screen(ast(sid, b["actor"], f - 1)) == b["target"])), None)
    elif b["kind"] in ("ease", "contact"):
        got = next((f for f in range(lo_, f1) if ast(sid, b["actor"], f).get("drawing_b") == b["target"] and (ast(sid, b["actor"], f).get("blend") or 0) >= 1 - 1e-6), None)
    elif b["kind"] == "cycle":
        got = next((f for f in range(lo_, f1) if ast(sid, b["actor"], f).get("drawing") == b["target"]), None)
    elif b["kind"] == "reactstart":
        g = next((f for f in range(lo_, f1) if ast(sid, b["actor"], f).get("drawing_b") == b["target"] and (ast(sid, b["actor"], f).get("blend") or 0) > 1e-6), None); got = g - 1 if g else None
    elif b["kind"] == "chan":
        got = next((f for f in range(max(f0, b["L"] - 30), f1) if abs((ast(sid, b["actor"], f).get(b["ch"]) or 0) - b["v"]) < 1e-6), None)
    elif b["kind"] == "chanstart":
        g = next((f for f in range(max(f0, b["L"] - 30), f1) if abs(ast(sid, b["actor"], f).get(b["ch"]) or 0) > 1e-6), None); got = g - 1 if g else None
    elif b["kind"] == "cam":
        got = next((f for f in range(max(f0, b["L"] - 30), f1) if abs((tl.state(f)["camera"].get(b["ch"]) or 0) - b["v"]) < 1e-6 * max(1.0, abs(b["v"]))), None)
    elif b["kind"] == "light":
        got = next((f for f in range(lo_, f1) if tl.state(f)["light"].get(b["ch"], 0) >= b["v"] - 1e-6), None)
    elif b["kind"] == "lightstart":
        g = next((f for f in range(lo_, f1) if tl.state(f)["light"].get(b["ch"], 0) > 1e-6), None); got = g - 1 if g else None
    elif b["kind"] == "overlay":
        got = next((f for f in range(lo_, f1) if tl.state(f)["overlays"].get(b["actor"], {}).get("p", 0) >= 1 - 1e-6), None)
    S_ = b["S"]
    if b["rule"] == "free" or S_ is None: lo, hi = b["L"] - 1, b["L"] + 1
    elif b["rule"] == "gag": lo, hi = S_, S_ + 3
    elif b["rule"] == "react": lo, hi = b["act"] + 1, b["act"] + 4
    else: lo, hi = S_ - 3, S_ + 1
    land.append(dict(shot=sid, word=WORDS[b["word"]]["w"] if b["word"] else "", S=S_, rule=b["rule"], planned=b["L"], shown=got, window=[lo, hi], gag=b["gag"],
                     actor=b["actor"], kind=b["kind"], what=b["what"], ok=got is not None and lo <= got <= hi and got == b["L"]))
bad_land = [x for x in land if not x["ok"]]
gags = sorted([(x["shown"], x["shot"], x["gag"], x["word"]) for x in land if x["gag"] and x["shown"] is not None])
gag_quiet = [x for x in land if x["gag"] and x["shown"] and in_quiet(x["shown"])]
gag_close = [(a[0], a[1], b_[0], b_[1]) for a, b_ in zip(gags, gags[1:]) if b_[0] - a[0] < 24 and a[1] == b_[1]]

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
        for ch in ("drain", "rain", "grey"):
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

# ---------------------------------------------------------------- the opening (lead): the freeze 10 f before the snap, nothing on the dog after it but the drift; one jolt
fz = states[214]["actors"]["dog"]
freeze_bad = [f for f in range(216, 224) if on_screen(states[f]["actors"]["dog"]) != "guard_freeze_34F" or abs((states[f]["actors"]["dog"].get("dy") or 0) - (states[216]["actors"]["dog"].get("dy") or 0)) > 1e-9
              or abs((states[f]["actors"]["dog"].get("blend") or 0) - 1) > 1e-9]
freeze_loops = [f for f in range(209, 224) if abs((states[f]["actors"]["dog"].get("tail") or 0)) > 1e-9]
jolt = [(f, tuple(round(x, 2) for x in states[f]["shake"])) for f in range(222, 236) if states[f]["shake"] != (0.0, 0.0)]
# the 1.2 s beat after 'expected.': the mother settled on flat_look_down from 4561 to the cut
beat43_bad = [f for f in range(4561, 4593) if on_screen(states[f]["actors"]["mother"]) != "flat_look_down" or abs((states[f]["actors"]["mother"].get("blend") or 0) - 1) > 1e-6]
# matched framings on the first frames (evenings, mornings, the match cut, the bookend)
def cam0(f): c = states[f]["camera"]; return (round(c["scale"], 5), c["cx"], c["cy"])
matches = {"evenings 16/17/18/24": [cam0(SHOT[s]["f0"]) for s in ("16", "17", "18", "24")], "mornings 37/41/42/43": [cam0(SHOT[s]["f0"]) for s in ("37", "41", "42", "43")],
           "match 35 last / 36 first": [cam0(SHOT["35"]["f1"] - 1), cam0(SHOT["36"]["f0"])], "bookend 1 / 52": [cam0(0), cam0(SHOT["52"]["f0"])]}
match_bad = {k: v for k, v in matches.items() if k != "match 35 last / 36 first" and len(set(v)) > 1}
mm = matches["match 35 last / 36 first"]
if abs(mm[0][0] - mm[1][0]) > 0.002 or mm[0][1:] != mm[1][1:]: match_bad["match 35 last / 36 first"] = mm

# blinks on faces that must not blink (shocked, snapping, snarling, staring, eyes shut, asleep)
NOBLINK = {"bitten_34FL_high", "halfbent_34FL_roundeyes", "guard_freeze_34F", "snap_profile_R", "guard_lying_34FR_mid", "snap_up_34F", "lip_lift_profile_R",
           "backed_in_shadow", "ots_ears_flat", "stare_34FL_night", "stare_eyes_to_bone", "waiter_flourish_34FL", "tin_peer_one_eye", "cheek_hands_bliss",
           "knife_squint", "asleep_stir_a", "asleep_stir_b", "jolt_awake_stir", "flat_look_down", "smile_fade", "eyes_ecu_slide_up", "thin_wet_head_34FR_road",
           "head_top_eyes_up", "inspector_ears_flat"}
blink_face = []
for f in range(END):
    for aid, a in states[f]["actors"].items():
        if a.get("blink") and on_screen(a) in NOBLINK: blink_face.append((str(states[f]["id"]), aid, f, on_screen(a)))

# ---------------------------------------------------------------- rules on the keys
EXEMPT = {("2", "dog"): "the lead's freeze 8-12 f before the snap cut", ("1", "bone"): "in flight at the cut (the hook opens mid-action)",
          ("27", "bone"): "falling at the cut (the bite is the cut)", ("29", "light"): "the Director's drain from the cut (a 55 f shot)",
          ("47", "son"): "the eyes are drawn already moving at the cut (Director)"}
edge = []
for t in CHANGES + MOVES:
    if t["actor"] == "camera" or (t["sid"], t["actor"]) in EXEMPT: continue
    f0, f1 = SHOT[t["sid"]]["f0"], SHOT[t["sid"]]["f1"]
    if t["start"] - f0 < 15 or f1 - t["start"] <= 24: edge.append((t["sid"], t["actor"], t.get("b") or t.get("ch"), t["start"], f"starts lf {t['start'] - f0}, {f1 - t['start']} f before the cut"))
quiet_bad = [(t["sid"], t["actor"], t["b"], t["over"]) for t in CHANGES if in_quiet(t["L"]) and t["over"]]
quiet_swaps = [(t["sid"], t["actor"], t["b"], t["kind"]) for t in CHANGES if in_quiet(t["L"]) and t["kind"] not in ("eased", "react", "contact")]
quiet_fast = [(t["sid"], t["actor"], t["b"], t["n"]) for t in CHANGES if in_quiet(t["L"]) and t["kind"] != "contact" and t["n"] < 10]
quiet_windups = [(sid, aid, k["f"]) for sid, sh in ALL.items() if sid in QUIET_SHOTS for aid, Aa in sh.get("actors", {}).items() for k in Aa["keys"] if "wind-up" in str(k.get("why", ""))]
size_keys = [(sid, aid, k["f"]) for sid, sh in ALL.items() for aid, Aa in sh.get("actors", {}).items() for k in Aa["keys"] if any(c in k for c in ("sx", "sy", "scale"))]
shake_shots = sorted({sid for sid, sh in ALL.items() if sh.get("shake")}, key=int)
blink_bad = []
for sid, sh in ALL.items():
    for aid, Aa in sh.get("actors", {}).items():
        for bk in Aa.get("blinks", []):
            if bk["f"] - SHOT[sid]["f0"] < 10 or SHOT[sid]["f1"] - bk["f"] < 15: blink_bad.append((sid, aid, bk["f"], "near a cut"))
            for t in CHANGES:
                if t["sid"] == sid and t["actor"] == aid and t["start"] - 3 <= bk["f"] <= t["end"] + 3: blink_bad.append((sid, aid, bk["f"], "inside a move"))
breath_bad = [(sid, L["target"], L["amp"], L["period"]) for sid, sh in ALL.items() for L in sh.get("loops", []) if L["channel"] == "dy" and "breath" in L.get("why", "")
              and L["f1"] > L["f0"] and not (1.5 <= L["amp"] <= 3.0 and 100 <= L["period"] <= 300)]
ids_add = sorted({(d["shot"], d["who"], d["id"]) for d in STATES.values() if d["add"]}, key=lambda x: int(x[0]))
missing = [sid for sid in ORDER if sid not in ALL and sid != "end"]
tags = {}
for sid, sh in ALL.items():
    for o in sh.get("overlays", []): tags.setdefault(o["id"], []).append((sid, o["f_in"], o["f_out"]))
acc = {}
for t in CHANGES: acc.setdefault((t["sid"], t["actor"]), []).append(t["L"])
close_accents = [(k[0], k[1], a, b) for k, v in acc.items() for a, b in zip(sorted(v), sorted(v)[1:]) if b - a < 60]
report = dict(shots=len(ALL), missing_shots=missing, beats=len(BEATS), gags=gags, gag_in_quiet_zone=gag_quiet, gags_under_24f_in_one_shot=gag_close, changes=len(CHANGES), moves=len(MOVES),
              drawings=len(STATES), drawings_added=ids_add, landing_problems=bad_land, frames_evaluated=TOTAL, evaluation_errors=errors[:5],
              blend_steps_over_0_6=bigsteps[:40], state_falls_back=fallback[:40], light_ramps_fall_back=light_back[:20], px_steps_over_8=pxsteps[:40], edge_moves=edge, edge_exempt={f"{k[0]} {k[1]}": v for k, v in EXEMPT.items()}, overshoot_in_quiet=quiet_bad, swaps_in_quiet=quiet_swaps,
              fast_in_quiet=quiet_fast, windups_in_quiet=quiet_windups, blend_over_1_in_quiet=quiet_over[:20], freeze_breaks=freeze_bad, loops_in_freeze=freeze_loops[:10], jolt=jolt,
              beat43_breaks=beat43_bad, matched_framings=matches, match_problems=match_bad, blinks_on_noblink_faces=blink_face,
              size_keys_on_actors=size_keys, shake_shots=shake_shots, blinks_badly_placed=blink_bad, breath_out_of_range=breath_bad, drift_under_0_5px=drift_low,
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
    return f"{f} {a}: {fa} -> {b}" + {"contact": " (contact)", "swapback": " (back)", "react": " (reaction)"}.get(k, "")
lines = ["# dog_farmer swap frames (Choreographer, work/choreo/make_beats_full.py). Frame = the first frame drawing B is on screen (blend >= .5); eased rows give the",
         "# in-between's start-arrival (lerp by blend; a thresholding reader switches at the middle). Cycles: 9 shiver from 944, 16 spin from the cut, 17 polite wag, 40 asleep stir.", ""]
for sid in ORDER:
    if sid in SW: lines.append(f"{sid}: " + "; ".join(swtxt(x) for x in sorted(SW[sid], key=lambda y: y[0])))
    elif sid in ALL: lines.append(f"{sid}: none (held drawings; loops and the camera only)")
open(os.path.join(HERE, "swaps_full.txt"), "w").write("\n".join(lines) + "\n")

# ---------------------------------------------------------------- the Choreographer section of motion_notes.md
by_shot = {}
for d in STATES.values(): by_shot.setdefault(d["shot"], []).append(d)
MARK = "<!-- CHOREOGRAPHER SECTION (written by work/choreo/make_beats_full.py; everything below is regenerated) -->"
MD = [MARK, "", "# Choreographer: how everything moves (for Artists A, B, C), 2026-12-10", "",
      "From `work/choreo/make_beats_full.py` (+ `check_full.py`), which writes `beats_full.json` (read by `build/timeline.py`; `DOG_BEATS` or the default next to "
      "shotlist_full.json), `work/choreo/selfcheck_full.json` and `work/choreo/swaps_full.txt`. Voice v2, 5699 frames, end card from 5516. Global frames at 60 fps. "
      "The Director's notes above stay as the brief; where this section differs, this section is what `beats_full.json` does.", "",
      "## How to read the beats (every shot)", "",
      "- **drawing / drawing_b / blend.** Every actor carries `drawing` (A), `drawing_b` (B) and `blend`. **blend >= .5 means drawing B is on screen** (a swap). "
      "Where a row below says *eased* (every change in the quiet shots 6-15, 22-36, 44-52, and the slides in 35/37), draw the in-between by blend "
      "(lerp lids, ears, eyes, arms, the basin's lift, the tier, the bubble's size) instead of switching at .5. blend runs a little past 1 (1.03-1.06) for 4-6 f after a "
      "gag-stretch swap: that is the settle; draw B there. Never past 1 in a quiet shot. Ids are exactly the Director's (shotlist_full.json / artist_requests.md).",
      "- **Each shot's `marks`** in beats_full.json lists its exact landing frames (frame, actor, target drawing or channel, word, stressed-vowel frame S). Code against those numbers.",
      "- **Swaps** are 2 f: blend 0 on L-1, .5 on L (B on screen), 1.0x on L+1. **Drawing cycles** (9 shiver, 16 spin, 17 polite wag, 40 asleep stir) are timeline cycles: "
      "`st['actors'][id]['drawing']` already names the drawing of the frame.",
      "- **Ones.** Every actor is on ones (`on` 1); draw at sub-pixel positions. Saw channels 0-1 pick a drawing (drawing = floor(v x n)): `step` (12, 2), `chew` (13: 2, 19: 4, 30: 2), "
      "`tail` (15: 2 blur drawings), `stir` (40), `steam` (34). Sine channels -1..1: `tail` (the dog's idle sway, about 8 deg), `tie` (14), `wag` (14), `scroll` (thumb, 2 px), `rise` (34 dots).",
      "- **dx, dy** are screen px added to the placed actor (breath 1.5-3 px on 108-150 f; the stiffen in 2; the wind-up in 38; the nod in 41). There are NO size keys on any actor. "
      "`blink` True = shut (3 f). `mouth` = 'o' / 'shut' (5, the blow) and 'open' / 'shut' (40, asleep then awake); nobody speaks a line, so there is no lip sync.",
      "- **Other channels (0-1 unless noted):** `arc` (1 the bone's flight), `puff` (5, 18), `skid` (16), `thump` (18), `pupil` (18, 19, 20, 47), `push` (19), `drop` / `roll` (21), "
      "`fall` + `rot_add` deg (27 the bone), `exit` (28), `rise` (33), `down` (35), `slide` (37 her arm, 43 the empty tiffin), `curl` (46), `enter` (49).",
      "- **Light** (`st['light']`): `lamp` (1, 13, 30, 31, 35, 50, 52 flicker), `drain` + `rain` (6), `flame` (20, 21, 23), `grey` (29-31 the memory drains), `steam` (45 the swell), "
      "`glow` (46). Every ramp ARRIVES and then HOLDS on its own key (no state eases back). Fit light changes in linear light; nothing flashes. "
      "**bg loops** (`st['bg']`): `dust` (1), `rain` (7, 9 rings, 10, 11, 12, 29), `beads` (8), `steam` (18, 38, 48), phase 0-1. **travel** (12): `road_bg` 0-1 = the background pan, 3 px a frame.",
      "- **Camera** through `scenelib.camera(c, st)`: every shot drifts linearly (push or pull, scale never under 1.0) so the mean picture point moves >= 0.5 px a frame "
      "(lead rule), the Director's locked shots included. Matched framings open identically: the evenings 16, 17, 18, 24; the mornings 37, 41, 42, 43; 36 opens on 35's last "
      "framing (the match cut); 52 opens on frame 1's. `rack` 0-1 in 5 (hand -> face) and 36 (tiffin -> son); `rot` deg in 9. **The one jolt**: shot 3 `st['shake']` "
      "(12 px down, 8 f from the snap cut 224); shot 3's camera opens at 1.025 so it never shows an edge.",
      "- **Overlays**: 'A parable' static from frame 0 (1-3); the other three tags slide in from the left over 10 f from the Director's at_frame (`p` 0-1) and are static on the shots they are carried over.", ""]
for batch, title in (("A", "Batch A - Artist A: shots 1-6, 16-19, 52"), ("B", "Batch B - Artist B: shots 7-15, 20-23, 28-34"), ("C", "Batch C - Artist C: shots 24-27, 35-51")):
    MD += [f"## {title}", ""]
    for sid in ORDER:
        if sid not in shots or SHOT[sid].get("batch") != batch: continue
        s = SHOT[sid]; c_ = CAMS[sid]
        MD += [f"### Shot {sid}   frames {s['f0']}-{s['f1'] - 1}   \"{s['words']}\"   {'QUIET   ' if sid in QUIET_SHOTS else ''}camera {c_['direction']} {c_['z0']} -> {c_['z1']} about {c_['about']} ({c_['pct_per_s']} %/s linear)", "",
               "| actor | drawing | what |", "|---|---|---|"]
        for d in by_shot.get(sid, []): MD.append(f"| {d['who']} | `{d['id']}`{' **ADD**' if d['add'] else ''} | {d['what']} |")
        MD += ["", "| frame | who | what |", "|---|---|---|"]
        for f, who, what in sorted(notes.get(sid, []), key=lambda x: x[0]): MD.append(f"| {f} | {who} | {what} |")
        MD += ["", "**Swap frames (B first on screen):** " + ("; ".join(swtxt(x) for x in sorted(SW.get(sid, []), key=lambda y: y[0])) or "none"),
               "", "**Reads:** " + "; ".join(x.split(": ", 1)[1] for x in needs[batch] if x.startswith(f"shot {sid}:")), ""]
MD += ["## End card", "", f"Frames {END}-{TOTAL - 1}: the standard UNLEARN card; no beats.", "",
       "## Changes from the Director's plan", "",
       "- Every beat moved from the word start (+0/+1) to the stressed vowel (+1 for jokes, -1 for the rest; eased moves ARRIVE at S-1). s/f/th words moved 6-14 f ('same' +14, 'saved' +12, 'smile' +12, 'thought' +12, 'found' +9, 'farmer' +8, 'hurts' +8, 'call' +7, 'adaptation' +29 to the TA).",
       "- 2: the freeze moves from 183 ('and') to 214, 10 f before the snap cut (lead: 8-12 f), with a 3 px stiffen; the loops stop on a zero at 194. The camera keeps its drift (lead rule) instead of stopping.",
       "- 3: one 12 px / 8 f jolt on the snap cut (lead, if the guide allows: REFERENCE_MOTION_RULES 6 does, for impacts); the Director's 'no shake' gives way. 27 (the second bite) has none.",
       "- 8: the 6 f half blink becomes a 3 f blink (lead). 10: the 12 f step-in from out of frame is dropped (an entrance in the first 15 f); he walks at the cut and stops on 'road'.",
       "- 16 / 40: the spin is 4 f a drawing (16 f a turn) and the asleep stir 12 f a drawing; 'on twos' would flicker at 7.5 and 15 cycles a second.",
       "- 15 is quiet (lead: the rescue 7-15): the ears are eased 10 f, not swapped.",
       "- 24: the plain lift is 26 f (lead: slow and plain), 2490-2516, its middle on 'BONE'; the ears 2520-2534.",
       "- 27: the bone lands in the straw at 2766 (a t^2 fall from the cut), not on 'saved'; the hand and the dog ease back on 'saved' (2813).",
       "- 28: the hand leaves first (2912-2936), then the eyes go to the bone on 'dog' (2961): one thing at a time.",
       "- 43: the palm lands on 'ex-PEC-ted' S + 1 = 4501 (Director 4493 on the word start + 16); the slide back 4530 and the flat look 4560 are the Director's; at rest 4561.",
       "- 49: the hand's entrance and set-down are one 20 f ease (14 f would cross the frame too fast).",
       "- Locked shots drift (lead: >= 0.5 px a frame everywhere): 3, 16-18, 24, 26, 27, 35-37, 40-43, 47.", "",
       "## Stress table (beat words)", "", "| word | text | word starts | S (stressed vowel) | how read |", "|---|---|---|---|---|"]
for i in sorted(USED):
    if i in OV: MD.append(f"| {i} | {WORDS[i]['w']} | {WORDS[i]['f0']} | {S(i)} | {OV[i][1]} |")
MD += ["", "## Landing check (through build/timeline.py)", "", "| shot | word | S | rule | planned | shown | window | gag | what |", "|---|---|---|---|---|---|---|---|---|"]
for x in land: MD.append(f"| {x['shot']} | {x['word']} | {x['S']} | {x['rule']} | {x['planned']} | {x['shown']} | {x['window'][0]}-{x['window'][1]} | {x['gag'] or ''} | {x['what']}{'' if x['ok'] else ' **OUT OF WINDOW**'} |")
path = os.path.join(ROOT, "motion_notes.md"); txt = open(path, encoding="utf-8").read()
if MARK in txt: txt = txt[:txt.index(MARK)]
open(path, "w", encoding="utf-8").write(txt.rstrip() + "\n\n" + "\n".join(MD) + "\n")
print("wrote beats_full.json + motion_notes.md section + swaps_full.txt;", len(BEATS), "beats,", len(STATES), "drawings,", len(CHANGES), "changes")
