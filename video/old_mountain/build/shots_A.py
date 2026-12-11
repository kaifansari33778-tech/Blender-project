"""shots_A.py - batch A of old_mountain (Artist A (owner of mountain_cast.py)). Director stub, 2026-12-11: every shot of batch A draws the placeholder card until
the artist replaces it. Contract (CONTRACT.md): SHOTS = {shot id: draw(c, f, st)}; import mountain_cast as MC read-only (only A edits it);
kept pictures through MC.Keeper(folder=build/cache_A, files=[your own cast/helper files]) so mountain_cast.py's hash keys every bake;
pipeline helpers in shotutil.py (latched swaps, consts_key, bake_key, band_hits, blacks, flat_gate, pop_scan, tag)."""
from placeholder import shots_for

SHOTS = shots_for("A")
