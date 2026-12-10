"""shots_A.py - Artist A: fish_market shots of batch A (the fish market day and night, home, and OWNS build/fish_cast.py (the whole shared cast, the notebook, the workshop layout)).
DIRECTOR STUB (2026-12-10): every shot of batch A draws a placeholder card (build/placeholder.py). Replace each entry with a real draw
function: draw_fn(c, f, st) as in CONTRACT.md ("The meeting point"). Read drawings from the beats: st["actors"][id]["drawing"], then
"drawing_b" once "blend" >= .5. Import the shared cast READ-ONLY: import fish_cast as FC (Artist A owns it)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import placeholder as PH

SHOTS = PH.shots_for("A")          # {shot id: draw_fn}; the Artist replaces these one by one
