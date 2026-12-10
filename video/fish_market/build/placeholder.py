"""placeholder.py - Director's stub pictures (fish_market, 2026-12-10) so the timeline, sheets and parts run before the Artists deliver.
Each stub shot draws a flat card in its section's palette with the shot number, its cinematic angle and the idea, plus the screen-fixed
source tags from st["overlays"] (or the shot list when no beats exist). Artists replace their shots in shots_A/B/C.py; delete this file
when no shot uses it. Never ships: the lead greps for 'placeholder' before the final join."""
import os, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import fish_cast as FC                 # first: it puts agents/artist/kit on sys.path
import skia
import doodle

W, H = 1080, 1920
P = FC.PAL
SECTION_BG = {
    "Hook": (P["market_tile"], P["market_ice"]), "The perfume shop": (P["perfume_wall"], P["perfume_gold"]),
    "The point": (P["street_dusk"], P["street_sky"]), "The turn": (P["cafe_grey"], P["cafe_window"]),
    "Two tables": (P["cafe_grey"], P["ws_lamp"]), "How it spreads": (P["ws_wood"], P["ws_lamp"]),
    "The advice": (P["ws_dusk"], P["ws_lamp"]),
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
        c.drawCircle(540, 760, 260, skia.Paint(Color=_col(P["hoodie"], 220), AntiAlias=True))      # a ball where the hero sits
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
        FC.source_tag(c, o["text"], min(1.0, p))

def shots_for(batch):
    """{shot id: draw} for every shot of the batch in ../shotlist_full.json"""
    import json
    try: sl = json.load(open(os.path.join(os.path.dirname(HERE), "shotlist_full.json"), encoding="utf-8"))
    except Exception: return {}
    return {s["id"]: draw for s in sl.get("shots", []) if s.get("batch") == batch and s.get("id") != "end"}
