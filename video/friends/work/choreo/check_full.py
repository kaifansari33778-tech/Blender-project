# exec'd at the end of make_beats_full.py (shares its globals): checks through the real build/timeline.py on every frame, writes selfcheck_full.json,
# swaps_full.txt and the Choreographer section of motion_notes.md. Copied from video/old_mountain/work/choreo/check_full.py; new here: the GHOST scan
# (no actor's blend strictly between 0 and 1 on any frame), gag key vs vowel (hand reading AND the Editor's vowel), no shake, timeline warnings = [].
sys.path.insert(0, os.path.join(ROOT, "build"))
from timeline import Timeline
import shotutil
tl = Timeline(os.path.join(ROOT, "shotlist_full.json"), os.path.join(ROOT, "beats_full.json"))
warns = list(tl.warn)
SH = {str(x.id): x for x in tl.shots}
def ast(sid, aid, f): return SH[sid].actor_state(SH[sid].actors[aid], f)
def on_screen(a): return a.get("drawing_b") if (a.get("blend") or 0) >= 0.5 else a.get("drawing")

states = {}
errors = []
for f in range(TOTAL):
    try: states[f] = tl.state(f)
    except Exception as e: errors.append((f, repr(e)))
warns = list(tl.warn)

# ---------------------------------------------------------------- landings
land = []
for b in BEATS:
    sid = b["sid"]; f0, f1 = SHOT[sid]["f0"], SHOT[sid]["f1"]; got = None; lo_ = max(f0, b["L"] - 8); k = b["kind"]
    def sa(f): return states[f]["actors"][b["actor"]]
    if k == "swap":
        got = next((f for f in range(lo_, f1) if sa(f).get("drawing_b") == b["target"] and (sa(f).get("blend") or 0) >= 0.5
                    and not (f > f0 and on_screen(sa(f - 1)) == b["target"])), None)
    elif k == "chan":
        got = next((f for f in range(max(f0, b["L"] - 30), f1) if abs((sa(f).get(b["ch"]) or 0) - b["v"]) < 1e-6), None)
    elif k == "chanstep":
        got = next((f for f in range(max(f0, b["L"] - 30), f1) if abs((sa(f).get(b["ch"]) or 0) - b["v"]) < 1e-6), None)
    elif k == "lightstart":
        g = next((f for f in range(lo_, f1) if states[f]["light"].get(b["ch"], 0) > states[f0]["light"].get(b["ch"], 0) + 1e-6), None); got = g - 1 if g else None
    elif k == "overlay":
        got = next((f for f in range(lo_, f1) if states[f]["overlays"].get(b["actor"], {}).get("p", 0) >= 1 - 1e-6), None)
    S_, E_ = b["S"], b["ED"]
    if b["rule"] == "free" or S_ is None: lo, hi = b["L"] - 1, b["L"] + 1
    elif b["rule"] == "react": lo, hi = b["act"] + 1, b["act"] + 4
    else:
        vs = [S_] + ([E_] if E_ is not None and abs(E_ - S_) <= 3 else []); lo, hi = max(vs) - 3, min(vs)   # 0-3 f before BOTH vowel readings
        # (an Editor frame more than 3 f from the hand reading is the word START, not the vowel: the hand reading rules there)
    land.append(dict(shot=sid, word=WORDS[b["word"]]["w"] if b["word"] else "", S=S_, ED=E_, rule=b["rule"], planned=b["L"], shown=got, window=[lo, hi], gag=b["gag"],
                     actor=b["actor"], kind=k, what=b["what"], ok=got is not None and lo <= got <= hi and got == b["L"]))
bad_land = [x for x in land if not x["ok"]]
gag_table = [dict(shot=x["shot"], gag=x["gag"], actor=x["actor"], word=x["word"], key=x["shown"], vowel=x["S"], editor_vowel=x["ED"],
                  early=(x["S"] - x["shown"]) if (x["S"] is not None and x["shown"] is not None) else None,
                  early_vs_editor=(x["ED"] - x["shown"]) if (x["ED"] is not None and x["shown"] is not None) else None, rule=x["rule"]) for x in land if x["gag"]]
gag_late = [g for g in gag_table if g["early"] is not None and (g["early"] < 0 or g["early"] > 3 or (g["early_vs_editor"] is not None and not 0 <= g["early_vs_editor"] <= 3))]
gag_quiet = [g for g in gag_table if g["key"] is not None and quiet_at(g["key"])]

# ---------------------------------------------------------------- every frame: ghosts, overshoot in quiet, drift, stillness, steps
def sig(st_, cam=True):
    parts = [tuple(sorted((k, round(v, 5) if isinstance(v, float) else v) for k, v in st_["camera"].items()))] if cam else []
    for aid, a in sorted(st_["actors"].items()): parts.append(tuple((k, round(v, 3) if isinstance(v, float) else str(v)) for k, v in sorted(a.items()) if k != "held_f"))
    for oid, o in sorted(st_["overlays"].items()): parts.append((oid, tuple((k, round(v, 3) if isinstance(v, float) else str(v)) for k, v in sorted(o.items()) if k != "since_in" and not isinstance(v, dict))))
    parts.append(str({k: round(v, 4) for k, v in st_["light"].items()})); parts.append(str({k: {c: round(x, 4) for c, x in v.items()} for k, v in st_["bg"].items()}))
    parts.append(str({k: round(v, 4) for k, v in st_["travel"].items()}))
    return parts
def camxy(cm):
    s = cm.get("scale", 1.0); cx = cm.get("cx", 540); cy = cm.get("cy", 960)
    return cx + s * (GX - cx) + (cm.get("pan_x") or 0), cy + s * (GY - cy) + (cm.get("pan_y") or 0)
PX_OK = {("48", "max", 4557): "the t^2 drop (40 px in 6 f) at gravity speed", ("48", "max", 4558): "the t^2 drop at gravity speed"}
# (a dx/dy step on the frame the drawing latches is the new drawing's own placement, not a jump: skipped above)
ghosts, quiet_over, still, camonly, drift, pxsteps, frames_in, light_back, shaken = [], [], {}, {}, {}, [], {}, [], []
prev = None
for f in range(END):
    st_ = states[f]; sid = str(st_["id"]); frames_in[sid] = frames_in.get(sid, 0) + 1
    if st_["shake"] != (0.0, 0.0): shaken.append(f)
    for aid, a in st_["actors"].items():
        bl = a.get("blend")
        if isinstance(bl, (int, float)) and 1e-9 < bl < 1 - 1e-9: ghosts.append((sid, aid, f, round(bl, 4), a.get("drawing"), a.get("drawing_b")))
        if quiet_at(f) and isinstance(bl, (int, float)) and bl > 1 + 1e-9: quiet_over.append((sid, aid, f, round(bl, 4)))
    if prev is not None and str(prev["id"]) == sid:
        if sig(st_) == sig(prev): still[sid] = still.get(sid, 0) + 1
        if sig(st_, False) == sig(prev, False): camonly[sid] = camonly.get(sid, 0) + 1
        for ch, v in st_["light"].items():
            if isinstance(v, (int, float)) and v < prev["light"].get(ch, v) - 1e-9: light_back.append((sid, ch, f))
        x1, y1 = camxy(st_["camera"]); x0, y0 = camxy(prev["camera"]); drift.setdefault(sid, []).append(float(np.hypot(x1 - x0, y1 - y0).mean()))
        for aid, a in st_["actors"].items():
            pa = prev["actors"].get(aid, {})
            for ch in ("dx", "dy"):
                if abs((a.get(ch) or 0) - (pa.get(ch) or 0)) > 8 and (sid, aid, f) not in PX_OK and on_screen(a) == on_screen(pa): pxsteps.append((sid, aid, ch, f, round((a.get(ch) or 0) - (pa.get(ch) or 0), 2)))
    prev = st_
shot_stats = {}
for sid in ALL:
    n = frames_in.get(sid, 0); d = drift.get(sid, [0])
    shot_stats[sid] = dict(frames=n, still_pct=round(100 * still.get(sid, 0) / max(1, n), 1), camera_only_pct=round(100 * camonly.get(sid, 0) / max(1, n), 1),
                           drift_min_px=round(min(d), 3), drift_mean_px=round(float(np.mean(d)), 3), cam=CAMS.get(sid))
drift_low = {k: v["drift_min_px"] for k, v in shot_stats.items() if v["drift_min_px"] < 0.5}
still_high = {k: v["still_pct"] for k, v in shot_stats.items() if v["still_pct"] > 21}
camonly_high = {k: v["camera_only_pct"] for k, v in shot_stats.items() if v["camera_only_pct"] > 21}

# ---------------------------------------------------------------- pop scan + latch
pops = []
for sid in ALL:
    f0, f1 = SHOT[sid]["f0"], SHOT[sid]["f1"]; acts = list(SH[sid].actors)
    pops += [(sid,) + p for p in shotutil.pop_scan(lambda f: {a: on_screen(states[f]["actors"][a]) for a in acts}, f0, f1, acts)]
latch_bad = []
for t in CHANGES:
    nxt = min([u["start"] for u in CHANGES if u["sid"] == t["sid"] and u["actor"] == t["actor"] and u["start"] > t["L"] - 1 and u is not t] + [SHOT[t["sid"]]["f1"]])
    bad = [f for f in range(t["L"], nxt) if on_screen(states[f]["actors"][t["actor"]]) != t["b"]]
    if bad: latch_bad.append((t["sid"], t["actor"], t["b"], bad[:3]))

# ---------------------------------------------------------------- blinks, breath, edges, accents, cameras
NOBLINK = {"drop_oh", "shake_shaker", "shake_shaker_far", "dance", "flop_seat", "cheeks_gasp", "floor_cry", "asleep_couch_side", "turn_look", "mug_turned_34FL",
           "dangle", "hidden_willow", "ots_phone_rear_right", "ots_rear_left_high", "ots_regrip", "slip_drop", "caught", "window_hats_grin", "blowers_out", "blowers_half",
           "jab", "pocket", "panel_curl", "panel_dance", "panel_cafe", "heave_step"}
blink_face, blink_bad = [], []
for f in range(END):
    for aid, a in states[f]["actors"].items():
        if a.get("blink") and on_screen(a) in NOBLINK: blink_face.append((str(states[f]["id"]), aid, f, on_screen(a)))
for sid, sh in ALL.items():
    for aid, Aa in sh.get("actors", {}).items():
        for bk in Aa.get("blinks", []):
            if bk["f"] - SHOT[sid]["f0"] < 10 or SHOT[sid]["f1"] - bk["f"] < 15: blink_bad.append((sid, aid, bk["f"], "near a cut"))
            for t in CHANGES + MOVES:
                if t["sid"] == sid and t["actor"] == aid and t["start"] - 3 <= bk["f"] <= t.get("end", t["L"]) + 3: blink_bad.append((sid, aid, bk["f"], "inside a move"))
breath_bad = [(sid, L_["target"], L_["amp"], L_["period"]) for sid, sh in ALL.items() for L_ in sh.get("loops", []) if L_["channel"] == "dy" and "breath" in L_.get("why", "")
              and L_["f1"] > L_["f0"] and not (2.0 <= L_["amp"] <= 3.0 and 108 <= L_["period"] <= 300)]
edge = []
for t in CHANGES + MOVES:
    if t["actor"] == "light" or (t["sid"], t["actor"]) in EXEMPT: continue
    f0, f1 = SHOT[t["sid"]]["f0"], SHOT[t["sid"]]["f1"]
    if t["start"] - f0 < 15 or f1 - t["start"] <= 24: edge.append((t["sid"], t["actor"], t.get("b") or t.get("ch"), t["start"], f"starts {t['start'] - f0} f after the cut, {f1 - t['start']} f before the next"))
quiet_swaps_over = [(t["sid"], t["actor"], t["b"], t["over"]) for t in CHANGES if (quiet_at(t["L"]) or t["sid"] in SOFT_SHOTS) and t["over"]]
windups_quiet = [(sid, aid, k["f"]) for sid, sh in ALL.items() if quiet_at(SHOT[sid]["f0"]) for aid, Aa in sh.get("actors", {}).items() for k in Aa["keys"] if "wind-up" in str(k.get("why", ""))]
size_keys = [(sid, aid, k["f"]) for sid, sh in ALL.items() for aid, Aa in sh.get("actors", {}).items() for k in Aa["keys"] if any(c in k for c in ("sx", "sy", "scale"))]
acc = {}
for t in CHANGES:
    if t["kind"] != "stage": acc.setdefault((t["sid"], t["actor"]), []).append(t["L"])
CLOSE_OK = {("23", 2062): "the pocket 46 f after the jab is the Director's follow-through; 60 f would put it 11 f before the cut",
            ("48", 4553): "the slip is the start of the one fall that the catch ends (one accent: slip-fall-catch)",
            ("51", 4809): "the lead's two actions on 'let' and 'go' (16 f apart, the words' own spacing)"}
close_all = [(k[0], k[1], a, b) for k, v in acc.items() for a, b in zip(sorted(v), sorted(v)[1:]) if b - a < 60]
close_accents = [x for x in close_all if (x[0], x[2]) not in CLOSE_OK]
def cam0(f): c = states[f]["camera"]; return (round(c["scale"], 5), c.get("pan_y", 0))
rcam = {s: cam0(SHOT[s]["f0"]) for s in ("1", "4", "24", "45", "52")}
c38, c39 = states[SHOT["38"]["f1"] - 1]["camera"], states[SHOT["39"]["f0"]]["camera"]
match_38_39 = dict(last38=round(c38["scale"], 6), first39=round(c39["scale"], 6), step=round(c39["scale"] - c38["scale"], 6), about=(c38["cx"], c38["cy"], c39["cx"], c39["cy"]))
cam18 = sorted({round(states[f]["camera"]["scale"], 6) for f in range(SHOT["18"]["f0"], SHOT["18"]["f1"])})
ids_add = sorted({(d["shot"], d["who"], d["id"]) for d in STATES.values() if d["add"]}, key=lambda x: int(x[0]))
missing = [sid for sid in ORDER if sid not in ALL and sid != "end"]
report = dict(shots=len(ALL), missing_shots=missing, beats=len(BEATS), changes=len(CHANGES), moves=len(MOVES), drawings=len(STATES),
              timeline_warnings=warns, evaluation_errors=errors[:5], landing_problems=bad_land, gags_not_0_3_before_vowel=gag_late, gags_in_quiet_zone=gag_quiet,
              ghost_frames=ghosts[:40], ghost_count=len(ghosts), pop_backs=pops[:40], latch_breaks=latch_bad[:40], overshoot_in_quiet=quiet_over[:20], overshoot_swaps_in_calm=quiet_swaps_over,
              windups_in_quiet=windups_quiet, shake_frames=shaken[:10], size_keys_on_actors=size_keys, px_steps_over_8=pxsteps[:40], light_ramps_fall_back=light_back[:20],
              edge_moves=edge, edge_exempt={f"{k[0]} {k[1]}": v for k, v in EXEMPT.items()}, blinks_on_noblink_faces=blink_face[:20], blinks_badly_placed=blink_bad,
              breath_out_of_range=breath_bad, drift_under_0_5px=drift_low, still_over_21pct=still_high, camera_only_over_21pct=camonly_high, accents_under_60f=close_accents,
              r_cam_first_frames=rcam, match_38_39=match_38_39, shot18_scales=cam18, drawings_added=ids_add, gag_table=gag_table, shot_stats=shot_stats, landings=land)
json.dump(report, open(os.path.join(HERE, "selfcheck_full.json"), "w", encoding="utf-8"), indent=1, default=str)
print(json.dumps({k: v for k, v in report.items() if k not in ("landings", "shot_stats", "drawings_added", "gag_table", "edge_exempt")}, indent=0, default=str, ensure_ascii=False))
print("GAGS key vs vowel:"); [print("  ", g) for g in gag_table]
print("ADD drawings:", len(ids_add), ids_add)
print("drift min/mean px, still %, camera-only %:", {k: (v["drift_min_px"], v["drift_mean_px"], v["still_pct"], v["camera_only_pct"]) for k, v in shot_stats.items()})

# ---------------------------------------------------------------- swap frames per shot (B first on screen)
SW = {}
for t in CHANGES: SW.setdefault(t["sid"], []).append(t)
def swtxt(t):
    tag = {"contact": " (contact)", "react": " (reaction)", "entrance": " (entrance)", "stage": " (stage)", "tuft": " (tuft)"}.get(t["kind"], "")
    return f"{t['L']} {t['actor']}: {t['a']} -> {t['b']}{tag}" + (f" [blend {1 + t['over']:.2f} -> 1 by {t['end']}]" if t["over"] else "")
lines = ["# friends swap frames (Choreographer, work/choreo/make_beats_full.py). Frame = the first frame drawing B is on screen: blend 0 on the frame before,",
         "# 1 (or the settle value) on this frame, never in between (hard latch, no dissolve). Layer moves (`part.channel` 0-1) and per-frame paths are in beats_full.json marks.", ""]
for sid in ORDER:
    if sid in SW: lines.append(f"{sid}: " + "; ".join(swtxt(t) for t in sorted(SW[sid], key=lambda y: (y["L"], y["actor"]))))
    elif sid in ALL: lines.append(f"{sid}: none (held drawings; layer moves, loops and the camera only)")
open(os.path.join(HERE, "swaps_full.txt"), "w").write("\n".join(lines) + "\n")

# ---------------------------------------------------------------- the Choreographer section of motion_notes.md
by_shot = {}
for d in STATES.values(): by_shot.setdefault(d["shot"], []).append(d)
MARK = "<!-- CHOREOGRAPHER SECTION (written by work/choreo/make_beats_full.py; everything below is regenerated) -->"
MD = [MARK, "", "# Choreographer: how everything moves (for Artists A, B, C), 2026-12-11", "",
      "From `work/choreo/make_beats_full.py` (+ `check_full.py`), which writes `beats_full.json` (read by `build/timeline.py` through `FRIENDS_BEATS` or the default next to "
      f"shotlist_full.json), `work/choreo/selfcheck_full.json` and `work/choreo/swaps_full.txt`. {TOTAL} frames, end card from {END}. Global frames at 60 fps. "
      "The Director's notes above stay as the brief; where this section differs, this section is what `beats_full.json` does.", "",
      "## How to read the beats (every shot)", "",
      "- **drawing / drawing_b / blend: HARD LATCHES.** blend is 0 on the frame before a change and 1 (or 1.04-1.06) on the landing frame: drawing B is on screen from that frame "
      "and on every frame after it. blend is NEVER between 0 and 1 (checked on every frame: no dissolve, no ghost). blend above 1 is the settle: draw B, with its parameters a few % past rest "
      "(or 1-3 px further along the move), easing back to 1 over 4-8 f. Never above 1 in a quiet shot (12-21, 25-34, 42-52) or in 9-11, 35-36. Use `shotutil.latched`.",
      "- **Layer channels** (`arm.lift`, `hand.in`, `hand.reach`, `icon.rise`, `heart.rise`, `mud.fall`, `thumb.tap`, `tie.fix`, ...) are 0-1 (eased in the beats): move or turn that LAYER of "
      "the drawing (forearm + hand + prop as one piece) along its drawn path or about its joint. Never an in-between limb, never a cross-fade.",
      "- **`marks`** in each shot of beats_full.json lists its exact landing frames (frame, actor, target or channel, word, S = the hand-read stressed vowel, editor_vowel). Code against those numbers; overrides go in your shot file, never in beats_full.json.",
      "- **Gags land 1 f before the earlier of the two vowel readings** (0-3 f before both): see the gag table at the end.",
      "- **Per-frame paths** (`mud.fall`, `spider.drop`, `confetti`, the rope `dx` run in 4, Max's `dy` in 4 and 48, the phone `hop` in 38, the key `swing` in 51) are keyed on every frame; the value already holds the gravity or the pendulum.",
      "- **dx, dy** are screen px (breath 2-3 px on 120-150 f). No size keys on any actor. `blink` True = shut (3 f), never on shocked, eyes-shut, asleep or crying faces. `mouth` (open / mid / shut) "
      "only for 5 (Max telling the story), 19 (SUIT on his call), 37 (Max humming), 41 (Max on the phone from 3906).",
      "- **Light** (`st['light']`): every ramp ARRIVES and then HOLDS (no ramp falls back); fit in linear light, 45 %+ of the start.",
      "- **Camera** through `scenelib.camera(c, st)`: every shot drifts so the picture moves >= 0.5 px a frame (scale never under 1.0). R_CAM (1, 4, 24, 45, 52) opens at 1.0 every visit "
      "(frame 0's lens) and drifts in. 18 has NO zoom and NO push: a constant 1.05 with a slow `pan_y` tilt. 39 opens exactly where 38 ends (the same lens; the six are there on the cut). "
      "51 is the payoff push 1.0 -> 1.12. **No shake anywhere.**", ""]
for batch, title in (("A", "Batch A - Artist A: shots 1-4, 24-26, 45-52"), ("B", "Batch B - Artist B: shots 5-6, 9-23, 42"), ("C", "Batch C - Artist C: shots 7-8, 27-41, 43-44")):
    MD += [f"## {title}", ""]
    for sid in ORDER:
        if sid not in shots or SHOT[sid].get("batch") != batch: continue
        s = SHOT[sid]; c_ = CAMS.get(sid, {})
        MD += [f"### Shot {sid}   frames {s['f0']}-{s['f1'] - 1}   \"{s.get('words', '')}\"   {'QUIET   ' if quiet_at(s['f0']) else ''}camera {c_.get('direction')} {c_.get('z0')} -> {c_.get('z1')} about {c_.get('about')} ({c_.get('pct_per_s')} %/s)", "",
               "| actor | drawing | what |", "|---|---|---|"]
        for d in by_shot.get(sid, []): MD.append(f"| {d['who']} | `{d['id']}`{' **ADD**' if d['add'] else ''} | {d['what']} |")
        MD += ["", "| frame | who | what |", "|---|---|---|"]
        for f, who, what in sorted(notes.get(sid, []), key=lambda x: x[0]): MD.append(f"| {f} | {who} | {what} |")
        MD += ["", "**Swap frames (B first on screen):** " + ("; ".join(swtxt(t) for t in sorted(SW.get(sid, []), key=lambda y: (y["L"], y["actor"]))) or "none"),
               "", "**Reads:** " + ("; ".join(x.split(": ", 1)[1] for x in needs[batch] if x.startswith(f"shot {sid}:")) or "-"), ""]
MD += ["## End card", "", f"Frames {END}-{TOTAL - 1}: the standard UNLEARN card; no beats.", "",
       "## New drawings (ADD) the beats ask for", ""] + [f"- shot {a}: {b} `{c}`" for a, b, c in ids_add] + ["",
       "## Changes from the Director's plan", ""] + [f"- {c}" for c in CHANGES_FROM_PLAN] + ["",
       "## Gags: key vs vowel", "", "| shot | gag | actor | word | key (B on screen) | vowel (hand) | vowel (Editor) | early by |", "|---|---|---|---|---|---|---|---|"]
for g in gag_table: MD.append(f"| {g['shot']} | {g['gag']} | {g['actor']} | {g['word']} | {g['key']} | {g['vowel'] if g['vowel'] is not None else '-'} | {g['editor_vowel'] if g['editor_vowel'] is not None else '-'} | "
                              f"{g['early'] if g['early'] is not None else '(no word: ' + g['rule'] + ')'}{'' if g['early_vs_editor'] is None else ' / ' + str(g['early_vs_editor'])} |")
MD += ["", "## Stress table (beat words)", "", "| word | text | word starts | S (stressed vowel) | Editor vowel | how read |", "|---|---|---|---|---|---|"]
for i in sorted(USED):
    if i in OV: MD.append(f"| {i} | {WORDS[i]['w']} | {WORDS[i]['f0']} | {S(i)} | {ED.get(i, '-')} | {OV[i][1]} |")
MD += ["", "## Landing check (through build/timeline.py)", "", "| shot | word | S | Editor | rule | planned | shown | window | gag | what |", "|---|---|---|---|---|---|---|---|---|---|"]
for x in land: MD.append(f"| {x['shot']} | {x['word']} | {x['S']} | {x['ED'] if x['ED'] is not None else ''} | {x['rule']} | {x['planned']} | {x['shown']} | {x['window'][0]}-{x['window'][1]} | {x['gag'] or ''} | {x['what']}{'' if x['ok'] else ' **OUT OF WINDOW**'} |")
path = os.path.join(ROOT, "motion_notes.md"); txt = open(path, encoding="utf-8").read()
if MARK in txt: txt = txt[:txt.index(MARK)]
open(path, "w", encoding="utf-8").write(txt.rstrip() + "\n\n" + "\n".join(MD) + "\n")
print("wrote beats_full.json + motion_notes.md section + swaps_full.txt;", len(BEATS), "beats,", len(STATES), "drawings,", len(CHANGES), "changes")
