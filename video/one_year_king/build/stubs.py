"""one_year_king: placeholder pictures for shots no artist has drawn yet (Director, 2026-12-11; copied from two_frogs).
Not a shot module (the renderer only loads build/shots*.py); shots_A/B/C.py import placeholder() from here so the timeline and the
renderer run end to end before the art exists. Each artist replaces its own entries in SHOTS with real draw functions.
A placeholder shows the shot's baked-mood colours (a warm top, a cool bottom: the pit's palette), the shot id, its named camera,
the batch and the current frame; it goes through scenelib.camera so the shot list's push/pull is visible. Fonts come from doodle.FONTS
(assets/fonts on Linux), never a hard-coded Windows path."""
import os, sys
import skia
HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.abspath(os.path.join(HERE, "..", "..", "..", "agents", "artist", "kit"))
if KIT not in sys.path: sys.path.insert(0, KIT)
import doodle
import scenelib as L

W, H = 1080, 1920
# top colour (the light behind), bottom colour (the depth), per bake mood: the colour plan of shotlist.md in two stops
MOODS = {   # one_year_king bake moods (shotlist.md colour plan), top / bottom
    "ok_bakery_gold": ("#f6c46a", "#7a4a2a"), "ok_gallery_marble": ("#e8dcc8", "#7a2a34"), "ok_hall_gold": ("#ffcf8a", "#5a2a2a"),
    "ok_hall_night": ("#f0a050", "#2a1a2a"), "ok_hall_dawn": ("#ffd8b0", "#4a4a6a"), "ok_hall_noon": ("#f4e4c0", "#6a5a4a"),
    "ok_hall_timelapse": ("#e8c890", "#3a3a5a"), "ok_hall_empty_shaft": ("#ffe2a8", "#3a2a3a"), "ok_sea_dusk": ("#f0906a", "#2a3e5a"),
    "ok_jungle_gloom": ("#8a7a9a", "#1e2e2a"), "ok_beach_moon": ("#9a9ac8", "#1e2440"), "ok_quay_dusk": ("#d890a8", "#2a3050"),
    "ok_quay_dawn": ("#ffd6a0", "#3a5a8a"), "ok_balcony_morning": ("#f8e0b0", "#4a6a8a"), "ok_shore_pearl": ("#d8d8d8", "#5a6a7a"),
    "ok_shore_sunrise": ("#ffd890", "#4a6a8a"), "ok_sea_sunrise": ("#ffe0a8", "#2f6a9a"), "ok_island_sunrise": ("#ffe8b0", "#4a8a4a"),
    "ok_modern_morning": ("#f8e8d0", "#5a6a8a"), "ok_modern_dusk": ("#f0a878", "#3a3a5a"), "ok_island_last": ("#fff0c0", "#5a7a3a"),
}
_FONT = {}
def _font(size):
    if size not in _FONT: _FONT[size] = skia.Font(doodle.face(doodle.CAPTION_FONT), size)
    return _FONT[size]

def placeholder(batch):
    def draw(c, f, st):
        shot = st.get("shot") or {}
        top, bot = MOODS.get(shot.get("mood") or "", ("#7a8a90", "#2a3034"))
        with L.camera(c, st):
            c.drawRect(skia.Rect.MakeXYWH(-200, -200, W + 400, H + 400), skia.Paint(Shader=skia.GradientShader.MakeLinear(
                [(0, 0), (0, H)], [skia.Color(*[int(top[i:i + 2], 16) for i in (1, 3, 5)]), skia.Color(*[int(bot[i:i + 2], 16) for i in (1, 3, 5)])])))
            c.drawCircle(540, 760, 260, skia.Paint(AntiAlias=True, Color=skia.Color(255, 255, 255, 40)))        # where the face goes
        p = skia.Paint(AntiAlias=True, Color=skia.Color(250, 244, 226))
        c.drawString("SHOT %s" % st.get("id"), 80, 330, _font(110), p)
        words = (shot.get("cam") or "").split(); line, y = "", 420
        for w in words:                                               # wrap the named camera into the top band
            if _font(40).measureText(line + " " + w) > 900: c.drawString(line, 80, y, _font(40), p); line, y = w, y + 52
            else: line = (line + " " + w).strip()
            if y > 900: break
        if line and y <= 900: c.drawString(line, 80, y, _font(40), p)
        c.drawString("PLACEHOLDER - ARTIST %s - f%d (local %d)" % (batch, f, st.get("lf", 0)), 80, 1180, _font(34), p)
    return draw

def table(batch, ids):
    return {i: placeholder(batch) for i in ids}
