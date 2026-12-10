"""shots_C.py - Artist C: crow_resentment shots 31-49 (the frozen morning, the death, the stone, the lesson, the warm house, the holder on the fence, the cafe payoff); the end card stays the renderer default.

STUB by the Director (2026-12-09): every shot of batch C is a placeholder card (placeholder.py) so the timeline, stills, sheets and parts run.
Replace each entry of SHOTS with the real draw function: draw_fn(c, f, st) (see CONTRACT.md "The meeting point"). Read both
st["actors"][id]["drawing"] and "drawing_b"/"blend" from the beats file (genius_habits lesson: shot code that reads only "drawing" drops the gags).
Import the shared cast read-only: import crow_cast as CC (owner Artist A)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path: sys.path.insert(0, HERE)
import placeholder

SHOTS = placeholder.shots_for("C")
