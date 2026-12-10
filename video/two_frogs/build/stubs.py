"""two_frogs: placeholder pictures for shots no artist has drawn yet (Director, 2026-12-10).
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
MOODS = {
    "tf_forest_gold": ("#e9b25a", "#3e4a26"), "tf_pit_mouth": ("#d9a24c", "#0c1418"), "tf_pit_up_gold": ("#f2c46a", "#1d3a3a"),
    "tf_wall_climb": ("#d8a050", "#243c3c"), "tf_rim_across": ("#f0b85c", "#14201f"), "tf_rim_close": ("#e8a858", "#4a4028"),
    "tf_rim_row_low": ("#f0bc60", "#203836"), "tf_mud_cool": ("#b7b48c", "#2a3236"), "tf_mud_coolest": ("#8e9a96", "#1c2428"),
    "tf_shaft_warm": ("#f4c060", "#28403c"), "tf_wall_ochre": ("#d09048", "#3a3022"), "tf_rim_fire": ("#e8683a", "#1c2a2c"),
    "tf_lockin_dark": ("#6a5a3a", "#0e1416"), "tf_sun_disc": ("#fff0c0", "#5a3a22"), "tf_rim_amber": ("#e89a4c", "#4a3a26"),
    "tf_afterglow": ("#e8a890", "#5a4a5c"), "tf_reveal_rose": ("#f0b08c", "#6a4a4a"), "tf_memory_gold": ("#e8cc90", "#6a5a44"),
    "tf_cold_reuse": ("#8a9aa8", "#1e2a34"), "tf_gold_reuse": ("#ffcc5c", "#6a4420"), "tf_dawn_blue": ("#a8b4d0", "#262a44"),
    "tf_dawn_line": ("#e8b890", "#2a2e48"), "tf_sunrise": ("#ffcc70", "#4a5a3a"),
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
