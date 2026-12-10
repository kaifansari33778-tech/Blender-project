"""crow_cast.py - THE SHARED CAST FILE of crow_resentment. OWNER: Artist A (B and C import it read-only and ask A for changes).

STUB written by the Director on 2026-12-09 so the build runs before A starts. Artist A replaces everything below the palette
with the real cast (built on agents/artist/kit/depthlight.py; copy helpers from video/genius_habits/build/genius_cast.py, never import
from another story's folder):
  Crow(pose, view, cond, crest, lockon, eyes, membrane).paint(...)   the crow in any view; cond sleek/hunched/puffed/thin/frost_thin/dead
  boy(...)                                                            ball head, RED bobble cap, mustard raincoat / jumper
  Yard().render(cam, season, tod, stone=..., feeder=...)             the yard as ONE 3D layout; named cameras below
  jay / sparrows / flock / worm / snail                                real animals
  stone(...)                                                          the flat warm-grey pebble with the pale band
  source_tag(c, text, p)                                              screen-fixed tag plate (top band x 80, y 236, cap 38 px)
Shot list: ../shotlist_full.json; requests: ../artist_requests.md (SHARED table)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
KIT = os.path.join(PROJ, "agents", "artist", "kit")
if KIT not in sys.path: sys.path.append(KIT)
import skia
import doodle

# ONE palette for the shared yard across all artists (Director, artist_requests.md SHARED). Import PAL; never pick yard colours by eye.
PAL = dict(
    sky_day="#9fc4c2", sky_winter="#5d7c8f", sky_night="#1d2b45",
    lawn_gold="#c9a24a", snow="#e8eef2", snow_shadow="#a9bccb",
    fence_wood="#8a6a4e", door_green="#2f6b4f", brass="#c79a3a", window_warm="#ffb85c", house_wall="#e6d6b8",
    stone="#8f8578", stone_band="#cfc6b6",
    crow_black="#15161c", crow_sheen="#3b3f7a", crow_rim_gold="#f2c46a", crow_rim_silver="#cfd8e6",
    boy_cap_red="#c8312b", boy_mustard="#d9a227",
    ink="#2a1d17",
)
# Named cameras of the yard layout (A fills in eye/target/lens). STAKEOUT_CAM is used by 5 (A), 13, 15, 30 (B), 44, 46 (C).
CAMERAS = dict(STAKEOUT_CAM=None, OAK_HIGH=None, LAWN_LOW=None, POST_TOP=None, DOORSTEP=None)
SEASONS = ("autumn", "late_autumn", "first_snow", "winter", "winter_night", "frozen_morning")


def source_tag(c, text, p=1.0, x=80, y=236, cap=38):
    """screen-fixed source tag: cream text on a dark rounded plate, slid in from the left edge by p (0..1). Stub look; A owns the final."""
    if p <= 0: return
    f = skia.Font(doodle.face("arialbd.ttf"), cap / 0.72)
    w = f.measureText(text); pad = 18
    dx = (1 - min(1.0, p)) * -(w + 2 * pad + x)
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + dx - pad, y - pad * 0.6, w + 2 * pad, cap + pad * 1.2), 14, 14)
    c.drawRRect(r, skia.Paint(Color=skia.Color(30, 24, 22, 200), AntiAlias=True))
    c.drawString(text, x + dx, y + cap, f, skia.Paint(Color=skia.Color(244, 234, 214), AntiAlias=True))
