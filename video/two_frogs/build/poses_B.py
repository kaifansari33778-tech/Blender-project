"""poses_B.py - Artist B's extra poses for A's frog2d rig (v4 kit), installed by wrapping frog2d.pose_pts at import.
Only pose names starting with "b_" are handled here; every other pose goes to A's function unchanged.
  b_crouch:k        sitting, body and head lowered by k (0..1) - the coil before a jump
  b_wave:lv:circ    sitting, the frog's right front foot raised by lv (0..1) and circled (circ = angle in radians): the thank-you wave
  b_reach:lv        jump pose with both arms stretched up (grabbing at the wall)"""
import math
import numpy as np
import frog2d as G

def _lerp3(a, b, t): return tuple(float(x) + (float(y) - float(x)) * t for x, y in zip(a, b))

def b_pose(pose, P):
    name, *args = pose.split(":"); args = [float(a) for a in args]
    hx, hy, hz = P["head"]; bx, by, bz = P["body"]
    if name == "b_crouch":
        k = args[0] if args else 1.0
        J = _ORIG("sit", P); d = by * .28 * k
        (c0, r0, t0) = J["body"]; J["body"] = ((c0[0], c0[1] - d, c0[2] - .05 * k), r0, t0 - 6 * k)
        (c1, r1, t1) = J["head"]; J["head"] = ((c1[0], c1[1] - d * 1.25, c1[2] + .04 * k), r1, t1 + 6 * k)
        for s in (-1, 1):
            for j in ("sh", "el"):
                p = J["%s%d" % (j, s)]; J["%s%d" % (j, s)] = (p[0], p[1] - d * (1.0 if j == "sh" else .6), p[2])
            p = J["kn%d" % s]; J["kn%d" % s] = (p[0] * 1.08, p[1] - d * .5, p[2])
        return J
    if name == "b_wave":
        lv = args[0] if args else 1.0; circ = args[1] if len(args) > 1 else 0.0
        J = _ORIG("sit", P); s = -1
        wr_up = (s * bx * 1.15 + .12 * math.cos(circ), by * 3.0 + .12 * math.sin(circ), bz * .75)
        el_up = (s * bx * 1.25, by * 2.0, bz * .8)
        J["wr%d" % s] = _lerp3(J["wr%d" % s], wr_up, lv); J["el%d" % s] = _lerp3(J["el%d" % s], el_up, lv)
        J["sh%d" % s] = _lerp3(J["sh%d" % s], (s * bx * .75, by * 1.6, bz * .45), lv)
        return J
    if name == "b_reach":
        lv = args[0] if args else 1.0
        J = _ORIG("jump", P)
        for s in (-1, 1):
            sh = np.array(J["sh%d" % s], float)
            J["el%d" % s] = _lerp3(J["el%d" % s], sh + np.array([s * .18, .1, .45]), lv)
            J["wr%d" % s] = _lerp3(J["wr%d" % s], sh + np.array([s * .32, .05, .85]), lv)
        return J
    return _ORIG(pose, P)

if not getattr(G.pose_pts, "_artist_b", False):
    _ORIG = G.pose_pts
    def pose_pts(pose, P):
        if isinstance(pose, str) and pose.startswith("b_"): return b_pose(pose, P)
        return _ORIG(pose, P)
    pose_pts._artist_b = True; pose_pts._orig = _ORIG
    G.pose_pts = pose_pts
else:
    _ORIG = G.pose_pts._orig
