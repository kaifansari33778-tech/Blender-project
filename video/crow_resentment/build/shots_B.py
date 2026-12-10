"""shots_B.py - Artist B: crow_resentment shots 13-30 (the waiting: milk bottle, time-lapse, winter, the birds, the rule of three, the feeder, the wasting nights).

STUB by the Director (2026-12-09): every shot of batch B is a placeholder card (placeholder.py) so the timeline, stills, sheets and parts run.
Replace each entry of SHOTS with the real draw function: draw_fn(c, f, st) (see CONTRACT.md "The meeting point"). Read both
st["actors"][id]["drawing"] and "drawing_b"/"blend" from the beats file (genius_habits lesson: shot code that reads only "drawing" drops the gags).
Import the shared cast read-only: import crow_cast as CC (owner Artist A)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import placeholder

SHOTS = placeholder.shots_for("B")
