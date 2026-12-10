"""The Musashi grade: the approved emuwar grade (video/emuwar/build/grade.py: curve, saturation, light map, rays; no grain, no dither), with
a mood per place and the soft 'form light' turned almost off (ao .03), so the hard cel shadow shapes stay crisp (REFERENCE_MOTION_RULES.md 5)."""
import importlib.util, os
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "video", "emuwar", "build", "grade.py")
_s = importlib.util.spec_from_file_location("emuwar_grade", os.path.abspath(_p)); G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
HARD = dict(ao=.03)
G.SHOT.update({
    "village": dict(G.GOLD, gamma=1.06, sat=1.02, rays=.10, **HARD),          # warm afternoon, sun from the right
    "dojo": dict(G.LAMP, sat=.92, gamma=1.0, rays=.06, ray_side=-1, **HARD),  # honey wood, paper light from the left
    "dawn": dict(G.DUSK, sat=1.0, gamma=1.02, rays=.0, mood=(.03, -.01, .02), **HARD),   # indigo to rose
    "sea": dict(G.MORNING, sat=1.04, gamma=1.08, rays=.08, ray_side=1, mood=(-.01, .006, .02), **HARD),
    "strike": dict(G.BASE, sat=1.05, gamma=1.0, con=.14, rays=0, **HARD),    # the red impact frame: graphic, high contrast
    "cave": dict(G.LAMP, sat=.95, gamma=.98, bp=24, rays=0, bot=.16, **HARD),
})
def apply(buf, sid): return G.apply(buf, sid)
