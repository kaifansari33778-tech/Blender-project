"""placeholder.py - Director's stub pictures (2026-12-09) so the timeline, sheets and parts run before the Artists deliver.
Each stub shot draws a flat card in the section's palette with the shot number, its cinematic angle and the idea, plus the screen-fixed
source tags from st["overlays"] (or the shot list when no beats exist). Artists replace their shots in shots_A/B/C.py; delete this file
when no shot uses it. Never ships: render.py parts for export refuse nothing here, so the lead must check that no stub is left (grep 'placeholder')."""
import os, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import crow_cast as CC                 # first: it puts agents/artist/kit on sys.path
import skia
import doodle

W, H = 1080, 1920
P = CC.PAL
SECTION_BG = {
    "Hook": (P["lawn_gold"], P["sky_day"]), "The obsession": (P["lawn_gold"], P["door_green"]), "Weeks into winter": (P["snow_shadow"], P["sky_winter"]),
    "The crow wastes away": (P["sky_night"], P["sky_winter"]), "The fall": (P["snow"], P["snow_shadow"]), "The reveal": (P["snow"], P["sky_winter"]),
    "The lesson": (P["sky_night"], P["window_warm"]), "Share line": (P["window_warm"], P["boy_cap_red"]),
}

def _col(h, a=255):
    h = h.lstrip("#"); return skia.Color(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)

def draw(c, f, st):
    shot = st.get("shot") or {}
    sec = str(shot.get("section", ""))
    top, bot = next((v for k, v in SECTION_BG.items() if sec.startswith(k)), ("#808080", "#606060"))
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, H)], [_col(bot), _col(top)])))
    import scenelib as L
    with L.camera(c, st):
        c.drawCircle(540, 760, 260, skia.Paint(Color=_col(P["crow_black"], 200), AntiAlias=True))      # a ball where the subject sits
    fb = skia.Font(doodle.face("ariblk.ttf"), 120); fs = skia.Font(doodle.face("arialbd.ttf"), 34)
    white = skia.Paint(Color=skia.Color(250, 246, 236), AntiAlias=True)
    c.drawString("SHOT %s" % st.get("id"), 80, 520, fb, white)
    y = 880
    for line in textwrap.wrap(shot.get("cam", ""), 46)[:4] + [""] + textwrap.wrap(shot.get("idea", ""), 46)[:6]:
        c.drawString(line, 80, y, fs, white); y += 44
    c.drawString("PLACEHOLDER (Director stub) - batch %s" % shot.get("batch", "?"), 80, 1560, fs, white)
    ovs = st.get("overlays") or {}
    for o in shot.get("overlays", []):
        if o.get("kind") != "source_tag": continue
        on = ovs.get(o["id"])
        if on is not None: p = on.get("p", 1.0) if on.get("on", True) else 0.0
        else: p = 1.0 if (o.get("from_cut") or f >= o.get("at_frame", st.get("f0", 0))) else 0.0
        CC.source_tag(c, o["text"], min(1.0, p))

def shots_for(batch):
    """{shot id: draw} for every shot of the batch in ../shotlist_full.json"""
    import json
    try: sl = json.load(open(os.path.join(os.path.dirname(HERE), "shotlist_full.json"), encoding="utf-8"))
    except Exception: return {}
    return {s["id"]: draw for s in sl.get("shots", []) if s.get("batch") == batch and s.get("id") != "end"}
