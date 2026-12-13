"""shots_C.py - Artist C: the shots of batch C in ../shotlist_full.json. DIRECTOR STUB 2026-12-13: every shot draws the
placeholder card until the Artist replaces it with SHOTS[id] = draw(c, f, st). Import lizard_cast read-only."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import placeholder

SHOTS = placeholder.shots_for("C")
