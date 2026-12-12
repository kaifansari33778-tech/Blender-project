# one_year_king: the 59 shot functions (exec'd by make_beats_full.py, which owns the helpers). Frames are global, 60 fps.

# ====================================================================== HOOK 1-4 (A)
def s1():
    sid = "1"; f0, f1 = fr(sid); L = G(3)
    a = d("baker_knead_34L", "k1", "K1 the baker kneading, 3/4 front-left, from low; content, lids half down", cm("baker", "knead", "calm", yaw=-30, pitch=-8, lids=0.35))
    b = d("baker_knead_34L_press", "k1", "same, both ball hands pressed 18 px deeper into the dough, shoulders 6 px lower (the press of the knead)", cm("baker", "knead", "calm", yaw=-30, pitch=-8, lids=0.35, hands_dy=18))
    c0, c1 = d("offscreen_top", "crown", "the crown's gold glint above the top edge (not in frame)"), d("descending_top", "crown", "the crown's glint + its warm light shaft, coming down from the top edge (`dy` px, 0 = its rest at y ~180)")
    ks, lp = oscrun("k1", "blend", f0, f1, 0.0, 1.0, 36, "knead: press and roll, 36 f a cycle (eased in-between, on ones)")
    k1 = [hold(f0, a, b=b)] + ks
    SWAPS.append(dict(sid=sid, actor="crown", b=c1, L=L - 12, start=L - 12, end=L - 12, unseen=True))   # off the top edge: an unseen swap
    cr = [hold(f0, c0), K(f0, dy=-260.0), K(L - 12, ease="step", drawing=c1, drawing_b=c1, blend=0.0)] + chan(sid, "crown", "dy", L - 12, L, -260.0, 0.0, "out_cubic", "the glint slides down from the top edge (12 f)")
    beat(sid, 3, L, "crown", "chan", "the crown's glint arrives in the light shaft above him (12 f out_cubic from the top edge)", gag="G1a", minor=True, ch="dy", v=0.0)
    shot(sid, camera=cam(sid), actors={"k1": A(f0, k1), "crown": A(f0, cr)},
         loops=[lp, breath("k1", f0, f1, 2.0, 120), loop("actor:crown", "dy", L + 8, f1, 3.0, 60, why="the glint hovers")])
    note(sid, f0, "k1", "OPEN mid-knead (blend loop 36 f, press <-> roll), breathing 2 px; soft push 1.00 -> 1.05")
    note(sid, L - 12, "crown", f"'KING-dom' (S {S(3)}): the glint slides down from the top edge {L - 12}-{L} (out_cubic), hovers 3 px after")

def s2():
    sid = "2"; f0, f1 = fr(sid); L = G(6)
    a = d("baker_knead_34R", "k1", "K1 kneading from the other side, 3/4 front-right, low from the table edge", cm("baker", "knead", "jolly", yaw=30, pitch=-8))
    p = d("baker_knead_34R_press", "k1", "same, hands pressed into the dough (knead press)", cm("baker", "knead", "jolly", yaw=30, pitch=-8, hands_dy=18))
    fz = d("baker_frozen_eyesup", "k1", "frozen mid-knead, eyes rolled up to the crown on his head, mouth a small o", cm("baker", "knead", "frozen", yaw=30, pitch=-8, look=(0, -1)))
    fa, oh = d("falling", "crown", "the big five-point crown falling (rigid; `dy` px, 0 = on his head)"), d("on_head", "crown", "the crown sitting on his baker's cap, a little crooked")
    pf = d("puff", "flour", "a flour puff from the impact (`puff` 0 -> 1 = burst size, then hangs and drifts up)")
    ks, lp = osc("k1", "blend", f0, L, 0.0, 1.0, 29, "knead until the crown lands")
    k1 = [hold(f0, a, b=p)] + ks + tw(sid, "k1", L + 12, a, fz, n=10, over=0.03, kind="eyes", why="freezes, eyes roll up (eyes lead: pupils at min(1, 1.4 blend))")
    cr = [hold(f0, fa), K(f0, dy=-560.0), K(L - 13, dy=-560.0)] + gravity("dy", L - 12, 11, -560.0, -50.0, "falls from just above the top edge, t squared (12 f: the ladder's drop)") + \
         [K(L, ease="step", drawing=oh, drawing_b=oh, blend=0.0, dy=6.0, why="'be-COME': lands, 6 px dip (no size squash)"), K(L + 6, ease="out_cubic", dy=0.0)]
    SWAPS.append(dict(sid=sid, actor="crown", b=oh, L=L, start=L - 12, end=L + 6))
    fl = [hold(f0, pf), K(f0, puff=0.0, alpha=0.0), K(L - 1, puff=0.0, alpha=0.0), K(L, ease="step", alpha=1.0), K(L + 10, ease="out_cubic", puff=1.0),
          K(f1 + 30, ease="linear", dy=-40.0, alpha=0.4), K(L + 10, dy=0.0)]
    beat(sid, 6, L, "crown", "swap", "the crown lands on his head (12 f t-squared fall from the top edge, 6 px dip), the flour puff bursts", gag="G1", target=oh)
    beat(sid, 6, L + 12, "k1", "tween", "K1 freezes, eyes roll up to it (10 f, 2 f after the landing)", react=True, target=fz, anchored=False)
    shot(sid, camera=cam(sid), actors={"k1": A(f0, k1), "crown": A(f0, cr), "flour": A(f0, fl)}, loops=[lp, breath("k1", f0, L, 2.0, 110)])
    note(sid, f0, "k1", f"OPEN kneading (blend loop, 2 cycles ending on the landing frame {L}); soft pull 1.04 -> 1.00")
    note(sid, L - 6, "crown", f"'be-COME' (S {S(6)}): falls {L - 12}-{L - 1} (t squared, -560 -> -50 px; a smear on the last 4 frames if the Artist has one), lands {L} with a 6 px dip (6 f); flour puff 0 -> 1 {L}-{L + 10}, then hangs and drifts")
    note(sid, L + 2, "k1", f"freezes: eyes roll up {L + 2}-{L + 12} (3 % settle); still to the cut ({f1 - L - 12} f), no blink (shocked)")

def s3():
    sid = "3"; f0, f1 = fr(sid); L = B(11)
    d("k2_k3_k4_sobbing", "portraits", "three painted canvases of K2, K3, K4 mid-sob in gilded frames (rigid; the wall moves under `pan_x`)")
    px = [dict(f=f0, pan_x=round(9.0 * (f0 - L), 1)), dict(f=f1 + 20, ease="linear", pan_x=round(9.0 * (f1 + 20 - L), 1))]
    beat(sid, 11, L, "camera", "panx0", "the track centres the K3 portrait (pan_x = 0 means K3 centred)")
    shot(sid, camera=cam(sid, extra=px), actors={"portraits": A(f0, [hold(f0, "k2_k3_k4_sobbing")])})
    note(sid, f0, "camera", f"constant track 9 px/f to the right (pan_x {9 * (f0 - L)} -> {9 * (f1 - 1 - L)}), linear through both cuts; K3's portrait is centred on 'EV-er' (S {S(11)}) at f{L} (pan_x 0); the frames are rigid, nothing else moves")

def s4():
    sid = "4"; f0, f1 = fr(sid); L = G(16)
    a = d("deadpan_palette", "painter", "the court painter beside the empty frame, palette in one ball hand, brush loaded blue in the other, deadpan", cm("NEW:painter", "NEW:palette_low", "deadpan", yaw=-25))
    b = d("brush_up_glance", "painter", "same, brush lifted 40 px toward the canvas, eyes slid to the empty frame (look -1, 0)", cm("NEW:painter", "NEW:palette_brush_up", "deadpan", yaw=-25, look=(-1, 0)))
    d("empty", "frame", "the empty gilded frame (static)")
    pt = [hold(f0, a)] + tw(sid, "painter", L, a, b, n=8, wind=0.06, wn=4, over=0.05, kind="eyes", why="'DAY': brush up, eyes to the canvas (eyes lead)")
    beat(sid, 16, L, "painter", "tween", "the painter lifts the loaded brush and glances at the empty canvas (eyes first, 8 f, wind-up 4 f)", gag="G2b", target=b)
    shot(sid, camera=cam(sid), actors={"painter": A(f0, pt), "frame": A(f0, [hold(f0, "empty")])}, loops=[breath("painter", f0, f1, 2.5, 110)])
    note(sid, f0, "painter", "OPEN deadpan beside the empty frame, breathing 2.5 px; soft push 1.00 -> 1.04 (the track settles into it)")
    note(sid, L - 16, "painter", f"'DAY' (S {S(16)}): wind-up (brush dips) {L - 12}-{L - 8}, brush up + glance {L - 8}-{L} (shortened to clear the 15 f after the cut), settle 5 % 8 f; hold {f1 - L} f")

# ====================================================================== THE RULE 5-9 (A)
def s5():
    sid = "5"; f0, f1 = fr(sid)
    d("hand_on_glass_34R", "timekeeper", "the timekeeper close beside the glass, one ball hand on its frame, 3/4 right, deadpan (`lids` = his slow blink)", cm("timekeeper", "steady", "deadpan", yaw=30))
    d("full_upper_close", "glass", "the Year Glass close: top bulb full, thread not running (`sand` 1, `flow` 0)")
    tk = [hold(f0, "hand_on_glass_34R"), K(f0, lids=0.0)] + slowblink(f0 + 46, 7, 3, 7, why="the one slow deadpan blink")
    MOVES.append(dict(sid=sid, actor="timekeeper", ch="lids", start=f0 + 46, L=f0 + 63, kind="blink"))
    g = [hold(f0, "full_upper_close"), K(f0, flow=0), gl(sid, f0, 1.0, "full, waiting for the next king"), gl(sid, f1 - 1, 1.0)]
    shot(sid, camera=cam(sid), actors={"timekeeper": A(f0, tk), "glass": A(f0, g)}, loops=[breath("timekeeper", f0, f1, 2.5, 120)])
    note(sid, f0, "all", f"NO BEAT. OPEN on the deadpan timekeeper by the full glass (sand 1, not running); breathing 2.5 px; one slow blink {f0 + 46}-{f0 + 63}; soft pull 1.04 -> 1.00")

def s6():
    sid = "6"; f0, f1 = fr(sid); L1 = B(24); L2 = G(27)
    k3a = d("sob_beard_34R", "k3", "K3 the big beard, old, sobbing, 3/4 right, from low at the dais foot", cm("king_beard", "fret", "crying", yaw=30, pitch=-10))
    k3b = d("sob_beard_harder", "k3", "same, sobbing harder: head down 6 deg, shoulders up, mouth wider", cm("king_beard", "fret", "crying", yaw=30, pitch=-4))
    k1a = d("robe_waiting_34L", "k1", "K1 in the crimson robe (no crown yet), beaming, waiting, 3/4 left", cm("king_fat", "idle", "jolly", yaw=-30, pitch=-10, crown=None))
    k1b = d("whoop", "k1", "K1 whooping, both ball hands up past his ears, crown on (the crown actor draws it)", cm("king_fat", "cheer", "cheer", yaw=-30, pitch=-10, crown=None))
    ga = d("arm_from_top", "guard", "a guard's sleeve and ball hands from the top right edge, his apologetic face just in frame; the hands follow the crown (`lift`, `carry`)", cm("guard", "NEW:hands_up_hold", "sad", yaw=-20, pitch=20))
    ca, cl, ck = d("on_k3", "crown", "the crown on K3's head"), d("lifted", "crown", "the crown in the guard's ball hands: placed at lerp(K3 head top, K1 head top, `carry`) raised `lift` x 140 px"), d("on_k1", "crown", "the crown on K1's head, rocking (`rot_add`)")
    k3 = [hold(f0, k3a)] + tw(sid, "k3", L1 + 4, k3a, k3b, n=8, over=0.03, why="sobs harder as the crown goes")
    cr = [hold(f0, ca), K(f0, lift=0.0, carry=0.0), K(L1 - 12, ease="step", drawing=cl, drawing_b=cl, blend=0.0)]
    SWAPS.append(dict(sid=sid, actor="crown", b=cl, L=L1 - 12, start=L1 - 12, end=L1 - 12, unseen=True))   # the same crown, now drawn in the hands (lift 0 = on K3's head)
    cr += chan(sid, "crown", "lift", L1 - 12, L1, 0.0, 1.0, "in_out_cubic", "'NEW': lifted off K3 (12 f)")
    cr += chan(sid, "crown", "carry", L1 + 8, L2 - 10, 0.0, 1.0, "in_out_cubic", "carried across to K1 (in the hands)")
    cr += [K(L2 - 8, lift=1.0)] + gravity("lift", L2 - 7, 6, 1.0, 0.04) + [K(L2, ease="step", drawing=ck, drawing_b=ck, blend=0.0, lift=0.0, rot_add=0.0, why="'CHO-sen': planted on K1")]
    SWAPS.append(dict(sid=sid, actor="crown", b=ck, L=L2, start=L2 - 8, end=L2 + 18))
    gd = [hold(f0, ga), K(f0, lift=0.0, carry=0.0)] + chan(sid, "guard", "lift", L1 - 12, L1, 0.0, 1.0) + chan(sid, "guard", "carry", L1 + 8, L2 - 10, 0.0, 1.0)
    gd += [K(L2 - 8, lift=1.0)] + gravity("lift", L2 - 7, 6, 1.0, 0.04) + [K(L2, lift=0.0), K(L2 + 12, lift=0.0), K(L2 + 32, ease="in_cubic", dy=-320.0, why="the hands go back up out of frame")] + [K(L2 + 12, dy=0.0)]
    MOVES.append(dict(sid=sid, actor="guard", ch="dy", start=L2 + 12, L=L2 + 32, kind="exit"))
    k1 = [hold(f0, k1a)] + tw(sid, "k1", L2 + 2, k1a, k1b, n=8, over=0.03, why="whoops, arms up (2 f after the plant)")
    beat(sid, 24, L1, "crown", "chan", "the guard's hands lift the crown off K3 (12 f in_out)", ch="lift", v=1.0)
    beat(sid, 27, L2, "crown", "swap", "the crown is planted on K1 and rocks; K1 whoops 2 f later", gag="G3", minor=True, target=ck)
    shot(sid, camera=cam(sid), actors={"k3": A(f0, k3), "k1": A(f0, k1), "guard": A(f0, gd), "crown": A(f0, cr)},
         loops=[loop("actor:k3", "dy", f0, f1, 2.0, 16, why="sob bob"), breath("k1", f0, L2 - 6, 2.5, 100), breath("guard", f0, L1 - 14, 2.0, 120),
                loop("actor:crown", "rot_add", L2, L2 + 24, 5.0, 12, decay=3.0, why="the crown rocks on his head and settles (decaying)")])
    note(sid, f0, "all", "OPEN low at the dais: K3 sobbing (2 px sob bob, 16 f), K1 beaming and breathing, the guard's hands at the top edge; soft push 1.00 -> 1.04")
    note(sid, L1 - 12, "crown+guard", f"'NEW' (S {S(24)}, hedged): the hands lift the crown {L1 - 12}-{L1}; K3 sobs harder {L1 - 4}-{L1 + 4}; carried across {L1 + 8}-{L2 - 10} (in_out, `carry` 0 -> 1, the hands follow the same channels)")
    note(sid, L2 - 7, "crown", f"'CHO-sen' (S {S(27)}): drops onto K1 {L2 - 7}-{L2 - 1} (t squared), planted {L2}, rocks 5 deg decaying to {L2 + 24}; K1 whoops {L2 - 6}-{L2 + 2}; the guard's hands rise out {L2 + 12}-{L2 + 32}")

def s7():
    sid = "7"; f0, f1 = fr(sid); L1 = S(29) + 2; L2 = G(34); USED.add(29)
    th = d("throne_34R", "k1", "K1 seated on the throne, crown, crimson robe, goblet held at the chest, 3/4 right (full figure, small: head 90 px)", cm("king_fat", "NEW:throne_goblet", "feast", yaw=30, pitch=10, full=True))
    go = d("throne_goblet_out", "k1", "same, the goblet held out sideways toward the servant's jug, eyes on the jug", cm("king_fat", "NEW:throne_goblet_out", "feast", yaw=40, pitch=10, look=(1, 0), full=True))
    ta, tb = d("flip_tilt", "timekeeper", "the timekeeper's hands on the glass lying on its side", cm("timekeeper", "flip_a", "deadpan", yaw=20, pitch=10, full=True)), d("flip_upright", "timekeeper", "his hands on the glass upright", cm("timekeeper", "flip_b", "deadpan", yaw=20, pitch=10, full=True))
    gt, gf = d("tilted", "glass", "the Year Glass on its side, the sand in the bulb that will be on top (rotated by `rot_add` about its centre)"), d("full_running", "glass", "the glass upright, top bulb full (`sand`), the thread running (`flow` 1)")
    sa, sb = d("pour_jug", "servant", "a servant beside the throne with a wine jug, waiting", cm("servant", "NEW:jug_hold", "neutral", yaw=-30, pitch=10, full=True)), d("pour_jug_tilt", "servant", "same, the jug tipped, wine pouring into K1's goblet (`wine` 0..1 = the stream)", cm("servant", "NEW:jug_pour", "neutral", yaw=-30, pitch=10, full=True))
    nf = L1 - f0
    g = [hold(f0, gt), K(f0, flow=0, rot_add=0.0), gl(sid, f0, 1.0)] + flip(sid, "glass", L1, n=nf, deg=90.0, ease="out_cubic", why="mid-turn on the cut: on its side -> upright") + \
        [K(L1, ease="step", drawing=gf, drawing_b=gf, blend=0.0, rot_add=0.0, flow=1, why="'ONE': upright, the sand starts"), gl(sid, L1, 1.0, "K1's year starts")] + glass_drift(sid, L1, f1, 1.0)[1:]
    FLIPS[-1]["start"] = f0; MOVES[-1]["start"] = f0
    SWAPS.append(dict(sid=sid, actor="glass", b=gf, L=L1, start=f0, end=L1))
    tk = [hold(f0, ta, b=tb), K(L1, ease="out_cubic", blend=1.0, why="his hands turn with the glass (flip_a -> flip_b), from the cut")]
    TWEENS.append(dict(sid=sid, actor="timekeeper", part=None, a=ta, b=tb, start=f0, L=L1, n=nf, wind=0, over=0, kind="flip"))
    k1 = [hold(f0, th)] + tw(sid, "k1", L2, th, go, n=10, wind=0.06, wn=6, over=0.05, why="'AN-ything': goblet out for wine")
    sv = [hold(f0, sa), K(f0, wine=0.0)] + tw(sid, "servant", L2 + 12, sa, sb, n=10, over=0.03, why="tips the jug (react)") + chan(sid, "servant", "wine", L2 + 12, L2 + 18, 0.0, 1.0, "in_out_cubic", "the stream reaches the goblet")
    beat(sid, 29, L1, "glass", "swap", "the glass, mid-flip on the cut, lands upright and running on 'ONE' (S+2; turning from the cut, out_cubic)", target=gf, anchored=False)
    beat(sid, 34, L2, "k1", "tween", "K1 holds the goblet out sideways for wine, eyes on the jug (wind-up 6 f, 10 f)", gag="G4", target=go)
    shot(sid, camera=cam(sid), actors={"k1": A(f0, k1), "timekeeper": A(f0, tk), "glass": A(f0, g), "servant": A(f0, sv)},
         loops=[breath("k1", f0, f1, 2.5, 100), breath("timekeeper", L1 + 10, f1, 2.0, 120), breath("servant", f0, L2, 2.0, 110),
                loop("actor:servant", "wine", L2 + 18, f1, 0.08, 10, why="the stream ripples")])
    note(sid, f0, "all", "LOCKED CAMERA (one key, never moves). OPEN on the glass on its side in the timekeeper's hands; K1 seated, goblet at his chest; the servant waiting with the jug")
    note(sid, L1 - 8, "glass+timekeeper", f"'ONE' (S {S(29)}, hedged, landed S+2): the shot OPENS mid-flip: the glass on its side turns rot_add 0 -> 90 {f0}-{L1 - 1} (out_cubic, moving on the cut), upright drawing on {L1}, sand 1.0, thread running; his hands blend flip_a -> flip_b in sync")
    note(sid, L2 - 16, "k1", f"'AN-ything' (S {S(34)}): wind-up {L2 - 16}-{L2 - 10}, goblet out {L2 - 10}-{L2}, settle 5 % 8 f; the servant tips the jug {L2 + 2}-{L2 + 12} (react), stream {L2 + 12}-{L2 + 18}, ripples to the cut")

def s8():
    sid = "8"; f0, f1 = fr(sid); L = G(38)
    a = d("chains_bowed_34L", "k1", "K1 close from low, head bowed a little under the gold chains piling on him, 3/4 left (`chain` 0 -> 1 = the last chain lowering onto his shoulders)", cm("king_fat", "feast", "jolly", yaw=-30, pitch=-12, prop=False))
    b = d("chains_drumstick", "k1", "same, a drumstick as big as his arm in his right ball hand, beaming, head up", cm("king_fat", "feast", "feast", yaw=-30, pitch=-16))
    sa, sb = d("arm_from_top", "servant", "a servant's sleeve and ball hand from the top edge holding the giant drumstick (`dy` px, -300 = off the top)", cm("servant", "NEW:arm_down_hold", "neutral")), d("arm_empty", "servant", "the same sleeve, ball hand empty (the drumstick is now in K1's hand)", cm("servant", "NEW:arm_down_empty", "neutral"))
    k1 = [hold(f0, a), K(f0, chain=0.0), K(f0 + 20, ease="out_cubic", chain=1.0, why="the last chain settles (continues from the cut)")] + tw(sid, "k1", L, a, b, n=8, wind=0.05, wn=6, over=0.05, why="'FEASTS': takes the drumstick, beams")
    MOVES.append(dict(sid=sid, actor="k1", ch="chain", start=f0, L=f0 + 20, kind="continue"))
    sv = [hold(f0, sa), K(f0, dy=-300.0)] + chan(sid, "servant", "dy", L - 14, L - 2, -300.0, 0.0, "out_cubic", "the hand comes in from the top edge (12 f)") + [K(L, ease="step", drawing=sb, drawing_b=sb, blend=0.0, why="hand-over: the drumstick changes hands on L")]
    SWAPS.append(dict(sid=sid, actor="servant", b=sb, L=L, start=L, end=L))
    beat(sid, 38, L, "k1", "tween", "the drumstick is put into his ball hand; he beams, head up (wind-up 6 f, 8 f)", gag="G5a", target=b)
    shot(sid, camera=cam(sid), actors={"k1": A(f0, k1), "servant": A(f0, sv)}, loops=[breath("k1", f0 + 20, L - 14, 2.0, 60)])
    note(sid, f0, "k1", f"OPEN on the chain lowering onto him (`chain` 0 -> 1 {f0}-{f0 + 20}, continuing from the cut); soft push 1.00 -> 1.04")
    note(sid, L - 14, "k1+servant", f"'FEASTS' (S {S(38)}): the servant's hand + drumstick slides down {L - 14}-{L - 2}; K1 wind-up {L - 14}-{L - 8}, takes it and beams {L - 8}-{L}; the drumstick changes hands on {L}; hold {f1 - L} f")

def s9():
    sid = "9"; f0, f1 = fr(sid); L = G(40)
    a = d("throne_point_up", "k1", "K1 on the throne from high 3/4, pointing up at the palace model the servant holds out", cm("king_fat", "point", "jolly", yaw=20, pitch=25))
    b = d("throne_beam", "k1", "same, both ball hands up, beaming at the crowd of servants", cm("king_fat", "cheer", "feast", yaw=10, pitch=25))
    s0 = d("one_with_palace", "servants", "one servant holding out a palace model (s0, in frame from the cut)", cm("servant", "tray", "neutral", yaw=-30, pitch=25))
    s1 = d("crowd_in", "servants", "the same + six servants s1..s6 crowding in from every edge with fan, grapes, goblet, cushion, tray, harp; each placed at lerp(off its edge, its spot, `sK.in`)", cm("servant", "tray", "smile", pitch=25))
    order = [(k, L + 3 * (k - 1)) for k in range(1, 7)]
    sv = [hold(f0, s1, **{"s%d.in" % k: 0.0 for k, _ in order})]
    for k, Lk in order:
        sv += [K(Lk - 10, **{"s%d.in" % k: 0.0}), K(Lk, ease="out_cubic", **{"s%d.in" % k: 1.04}), K(Lk + 6, ease="in_out_cubic", **{"s%d.in" % k: 1.0})]
        MOVES.append(dict(sid=sid, actor="servants", ch="s%d.in" % k, start=Lk - 10, L=Lk, kind="slide"))
    k1 = [hold(f0, a)] + tw(sid, "k1", L + 12, a, b, n=10, over=0.04, why="beams at them (react)")
    beat(sid, 40, L, "servants", "chan", "six servants crowd in from every edge (10 f out_cubic each, 3 f apart, 4 % settle on position)", gag="G5", ch="s1.in", v=1.04)
    shot(sid, camera=cam(sid), actors={"k1": A(f0, k1), "servants": A(f0, sv)},
         loops=[breath("k1", f0, L, 2.5, 100), loop("actor:servants", "s1.fan", L + 10, f1, 10.0, 24, why="the fan waves +-10 deg")])
    note(sid, f0, "all", f"OPEN on K1 pointing up at the palace model (servant s0 in frame, s1-s6 off their edges); soft pull 1.04 -> 1.00; this is a crowd, so the drawing `crowd_in` is on from the cut with every sK.in = 0")
    note(sid, L - 10, "servants", f"'SER-vants' (S {S(40)}): s1..s6 slide in, arriving {L}, {L + 3}, ... {L + 15} (out_cubic 10 f, 4 % settle 6 f); K1 beams {L + 2}-{L + 12}; the fan waves to the cut")

def s10():
    sid = "10"; f0, f1 = fr(sid); L = G(45)
    a = d("throne_sip", "k1", "K1 seated on the throne sipping, goblet at his lips, eyes shut in bliss (full figure, small)", cm("king_fat", "drink", "drunk", yaw=30, pitch=10, full=True, eyes="half"))
    b = d("throne_frozen_sip", "k1", "same, goblet frozen at his lips, eyes slid hard right to the glass, wide", cm("king_fat", "drink", "frozen", yaw=30, pitch=10, look=(1, 0), full=True))
    d("stand", "timekeeper", "the timekeeper standing by the glass, deadpan", cm("timekeeper", "keep", "deadpan", yaw=20, pitch=10, full=True))
    og, em = d("one_grain", "glass", "the glass with one grain left at the neck (`grain` 0 -> 1 = that grain falling to the heap)"), d("empty", "glass", "the glass empty on top, thread stopped")
    g = [hold(f0, og), K(f0, flow=0, grain=0.0), gl(sid, f0, 0.003, "one grain left: K1's last day"), K(L - 9, grain=0.0)] + gravity("grain", L - 8, 8, 0.0, 1.0, "the last grain falls (8 f, t squared)") + \
        [K(L, ease="step", drawing=em, drawing_b=em, blend=0.0, why="'DAY': empty"), gl(sid, L, 0.0, "EMPTY: K1's last day"), gl(sid, f1 - 1, 0.0)]
    SWAPS.append(dict(sid=sid, actor="glass", b=em, L=L, start=L - 8, end=L))
    k1 = [hold(f0, a)] + tw(sid, "k1", L + 12, a, b, n=10, over=0.0, kind="eyes", why="eyes slide to the glass, the goblet freezes")
    beat(sid, 45, L, "glass", "swap", "the last grain drops (8 f) and the glass is empty", gag="G6", target=em)
    shot(sid, camera=cam(sid), actors={"k1": A(f0, k1), "timekeeper": A(f0, [hold(f0, "stand")]), "glass": A(f0, g)},
         loops=[zloop("actor:k1", "dy", f0, L, 2.0, 30, why="sipping: goblet and head bob 2 px, stops on the grain"), breath("timekeeper", f0, f1, 2.0, 120)])
    note(sid, f0, "all", "LOCKED CAMERA. OPEN on K1 sipping (bob 2 px), one grain left in the glass (sand 0.003)")
    note(sid, L - 8, "glass", f"'DAY' (S {S(45)}): the grain falls {L - 8}-{L} (t squared), empty drawing on {L} (sand 0); K1's sip bob ends on {L}; his eyes slide to the glass {L + 2}-{L + 12} (no overshoot: frozen); hold {f1 - L - 12} f")

# ====================================================================== THE ISLAND 10-15 (C)
def s11():
    sid = "11"; f0, f1 = fr(sid); L = G(50)
    d("rowing_away", "boat", "bird's-eye: the small boat on the huge dusk sea, wake back to the kingdom (`dy` px = travel)")
    ra, rb = d("row_wide", "boatman", "the boatman from straight above, oars reaching forward", cm("boatman", "oar", "kind", pitch=60, full=True)), d("row_wide_pull", "boatman", "same, oars pulled back", cm("boatman", "oar", "kind", pitch=60, full=True, hands_dx=-40))
    ha = d("boat_hunched_cry", "k1", "K1 hunched in the stern from above, crying (silhouette)", cm("king_fat", "fret", "crying", pitch=60, full=True))
    wa = d("boat_wail", "k1", "K1 from above, head thrown back, wailing, tears spraying sideways (a new silhouette)", cm("king_fat", "open", "crying", pitch=40, full=True))
    ks, lp = oscrun("boatman", "blend", f0, f1, 0.0, 1.0, 44, "rowing stroke 44 f (eased in-between)")
    bm = [hold(f0, ra, b=rb)] + ks
    k1 = [hold(f0, ha)] + swap(sid, "k1", L, wa, settle=3.0, sn=6, why="'a-CROSS': wails (small figure: 1-frame swap)")
    beat(sid, 50, L, "k1", "swap", "K1 wails, head back, tears spray (small figure, 1-frame swap, 3 px settle)", gag="G6b", minor=True, target=wa)
    shot(sid, camera=cam(sid), actors={"boat": A(f0, [hold(f0, "rowing_away"), K(f0, dy=0.0), K(f1 + 20, ease="linear", dy=-45.0)]), "boatman": A(f0, bm), "k1": A(f0, k1)},
         loops=[lp, loop("actor:k1", "dy", f0, L - 6, 1.5, 16, why="sob bob"), loop("bg:swell", "drift", f0, f1, 1.0, 120, why="swells drift")])
    note(sid, f0, "all", "OPEN from straight above: the boat travels up-frame (dy 0 -> -45 px, linear), rowing stroke 44 f, K1 sobbing (1.5 px); swells drift; soft push 1.00 -> 1.05")
    note(sid, L, "k1", f"'a-CROSS' (S {S(50)}): 1-frame swap to the wail silhouette on {L}, 3 px settle 6 f; hold {f1 - L} f")

def s12():
    sid = "12"; f0, f1 = fr(sid)
    d("bow_lookback_34", "k1", "K1 in the bow facing us, head turned 3/4 toward the black jungle behind him, wet eyes", cm("king_fat", "beg", "beg", yaw=35, pitch=-10))
    d("wild", "island", "the wild jungle island looming over the bow (vines sway: bg loop)")
    shot(sid, camera=cam(sid), actors={"k1": A(f0, [hold(f0, "bow_lookback_34")]), "island": A(f0, [hold(f0, "wild")])},
         loops=[loop("actor:k1", "dy", f0, f1, 2.5, 110, why="the boat bobs 2.5 px (slow)"), loop("actor:k1", "rot_add", f0, f1, 0.6, 110, phase=1.2, why="the bow rocks 0.6 deg"),
                loop("bg:vines", "sway", f0, f1, 1.0, 90, why="vines sway")])
    note(sid, f0, "all", "NO BEAT (the picture is complete at the cut). Boat bob 2.5 px + rock 0.6 deg (110 f), vines sway; soft push 1.00 -> 1.04; no blink (wet eyes)")

def s13():
    sid = "13"; f0, f1 = fr(sid); L = G(62)
    a = d("beach_goblet_34L", "k1", "K1 alone on the beach at night, goblet in his ball hand, 3/4 left", cm("king_fat", "toast", "sad", yaw=-30))
    b = d("goblet_tip", "k1", "same, the goblet tipped upside down over his open other hand, looking into it", cm("king_fat", "NEW:goblet_tip", "sad", yaw=-30, pitch=12, look=(0, 1)))
    d("blink_loop", "eyes", "two pairs of animal eyes in the leaves (`p1.lids`, `p2.lids` 0 open .. 1 shut)")
    di, df = d("in_goblet", "drop", "the last drop, hidden in the goblet"), d("fall", "drop", "one red drop falling from the rim (`dy` px from the rim)")
    k1 = [hold(f0, a)] + tw(sid, "k1", L, a, b, n=10, over=0.03, why="'a-LONE': tips the goblet")
    dr = [hold(f0, di), K(f0, dy=0.0, alpha=1.0), K(L - 1, dy=0.0), K(L, ease="step", drawing=df, drawing_b=df, blend=0.0)] + gravity("dy", L, 10, 0.0, 95.0, "the drop falls 10 f (t squared)") + \
         [K(L + 10, alpha=1.0), K(L + 13, ease="in_out_cubic", alpha=0.0)]
    SWAPS.append(dict(sid=sid, actor="drop", b=df, L=L, start=L, end=L + 13))
    ey = [hold(f0, "blink_loop"), K(f0, **{"p1.lids": 0.0, "p2.lids": 0.0})] + slowblink(f0 + 20, 5, 2, 5, "p1") + slowblink(f0 + 32, 5, 2, 5, "p2") + slowblink(L + 34, 5, 2, 5, "p1") + slowblink(L + 40, 5, 2, 5, "p2")
    beat(sid, 62, L, "k1", "tween", "he tips the goblet upside down; one drop falls (10 f)", gag="G7", minor=True, target=b)
    shot(sid, camera=cam(sid), actors={"k1": A(f0, k1), "eyes": A(f0, ey), "drop": A(f0, dr)}, loops=[breath("k1", f0, f1, 2.5, 120)])
    note(sid, f0, "all", f"OPEN on K1 alone, breathing; the two pairs of eyes blink slowly ({f0 + 20}, {f0 + 32}) then stay open through the gag; soft push 1.00 -> 1.04")
    note(sid, L - 10, "k1+drop", f"'a-LONE' (S {S(62)}, hedged): tips the goblet {L - 10}-{L}; the drop falls {L}-{L + 10}, fades {L + 10}-{L + 13}; the eyes blink again {L + 34}, {L + 40}")

def s14():
    sid = "14"; f0, f1 = fr(sid)
    d("toward_lens", "boat", "the boat rowing toward us at night, the bow empty")
    ra, rb = d("row_toward", "boatman", "the boatman small at the oars, reaching", cm("boatman", "oar", "kind", full=True)), d("row_toward_pull", "boatman", "same, pulled", cm("boatman", "oar", "kind", full=True, hands_dx=-40))
    ks, lp = oscrun("boatman", "blend", f0, f1, 0.0, 1.0, 56, "slow rowing 56 f")
    shot(sid, camera=cam(sid), actors={"boat": A(f0, [hold(f0, "toward_lens")]), "boatman": A(f0, [hold(f0, ra, b=rb)] + ks)},
         loops=[lp, loop("actor:boat", "dy", f0, f1, 2.0, 100, why="the boat lifts on the swell"), loop("bg:water", "drift", f0, f1, 1.0, 120)])
    note(sid, f0, "all", "QUIET. NO BEAT. Slow rowing 56 f, swell 2 px, water drift; soft pull 1.03 -> 1.00")

def s15():
    sid = "15"; f0, f1 = fr(sid)
    ra, rb = d("row_34R_close", "boatman", "the boatman close, rowing home alone, lantern light on his kind tired face", cm("boatman", "oar", "kind", yaw=30)), d("row_34R_close_pull", "boatman", "same, oar pulled back, shoulders 8 px back", cm("boatman", "oar", "kind", yaw=30, hands_dx=-50))
    d("stack", "hankies", "the stack of folded white handkerchiefs on the bench (static)")
    ks, lp = oscrun("boatman", "blend", f0, f1, 0.0, 1.0, 60, "slow rowing 60 f")
    bm = [hold(f0, ra, b=rb), K(f0, lids=0.0)] + ks + slowblink(f0 + 58, 7, 4, 7, why="a tired slow blink")
    MOVES.append(dict(sid=sid, actor="boatman", ch="lids", start=f0 + 58, L=f0 + 76, kind="blink"))
    shot(sid, camera=cam(sid), actors={"boatman": A(f0, bm), "hankies": A(f0, [hold(f0, "stack")])}, loops=[lp, loop("actor:boatman", "lantern.rot", f0, f1, 1.0, 70, why="the lantern sways 1 deg")])
    note(sid, f0, "boatman", f"QUIET. NO BEAT. Slow rowing 60 f (eased blend), lantern sway 1 deg, one tired slow blink {f0 + 58}-{f0 + 76}; soft push 1.00 -> 1.03")

# ====================================================================== THE PARTY KINGS 16-23
def s16():
    sid = "16"; f0, f1 = fr(sid); L1 = G(73); L2 = G(76)
    k2 = d("k2_party_up", "king", "K2 seated on the throne, goblet raised high, party face (full figure, small)", cm("king_skinny", "toast", "drunk", yaw=30, pitch=10, full=True))
    k3 = d("k3_party_up", "king", "K3 in the identical pose", cm("king_beard", "toast", "feast", yaw=30, pitch=10, full=True))
    k4 = d("k4_party_up", "king", "K4 in the identical pose", cm("king_young", "toast", "smug", yaw=30, pitch=10, full=True))
    d("stand", "timekeeper", "the timekeeper by the glass", cm("timekeeper", "keep", "deadpan", yaw=20, pitch=10, full=True))
    l8, l6, l3 = d("level_80", "glass", "the glass running (`sand` ~0.8)"), d("level_60", "glass", "the glass running (`sand` ~0.6)"), d("level_30", "glass", "the glass running (`sand` ~0.3)")
    kg = [hold(f0, k2)] + swap(sid, "king", L1, k3, why="'KING': K2 -> K3, same pose") + swap(sid, "king", L2, k4, why="'SAME': K3 -> K4")
    g = [hold(f0, l8), K(f0, flow=1), gl(sid, f0, 0.80, "K2's year"), gl(sid, L1 - 1, 0.795),
         K(L1, ease="step", drawing=l6, drawing_b=l6, blend=0.0), gl(sid, L1, 0.60, "K3's year (step down on the swap)", ease="step"), gl(sid, L2 - 1, 0.596),
         K(L2, ease="step", drawing=l3, drawing_b=l3, blend=0.0), gl(sid, L2, 0.30, "K4's year", ease="step"), gl(sid, f1 - 1, 0.293)]
    SWAPS.append(dict(sid=sid, actor="glass", b=l6, L=L1, start=L1, end=L1)); SWAPS.append(dict(sid=sid, actor="glass", b=l3, L=L2, start=L2, end=L2))
    beat(sid, 73, L1, "king", "swap", "1-frame swap K2 -> K3 in the identical pose; the sand steps down to 0.6", gag="G8", target=k3)
    beat(sid, 76, L2, "king", "swap", "1-frame swap K3 -> K4; the sand steps down to 0.3", gag="G8", target=k4)
    shot(sid, camera=cam(sid), actors={"king": A(f0, kg), "timekeeper": A(f0, [hold(f0, "stand")]), "glass": A(f0, g)},
         loops=[loop("actor:king", "dy", f0, f1, 2.5, 30, why="the party toast bob 2.5 px, 30 f (the same in all three)"), breath("timekeeper", f0, f1, 2.0, 120)])
    note(sid, f0, "all", "LOCKED CAMERA. OPEN on K2 toasting (bob 2.5 px, 30 f: one loop shared by the three kings, so the swaps do not jump), sand 0.8 running")
    note(sid, L1, "king+glass", f"'KING' (S {S(73)}): hard 1-frame swap to K3, sand 0.6 on {L1}; 'SAME' (S {S(76)}): K4, sand 0.3 on {L2}; nothing eases (the Director's rule); hold {f1 - L2} f")

def s17():
    sid = "17"; f0, f1 = fr(sid); L = G(83)
    a = d("goblet_raise_34R", "k2", "K2 at the table in profile-3/4 right, goblet raised to his lips, swaying, low", cm("king_skinny", "drink", "drunk", yaw=50, pitch=-10))
    b = d("gulp_tilt", "k2", "same, head back 25 deg, goblet vertical, neck stretched (`gulp` = the throat bulge)", cm("king_skinny", "drink", "drunk", yaw=50, pitch=-20, neck=1.3))
    k2 = [hold(f0, a), K(f0, gulp=0.0)] + tw(sid, "k2", L, a, b, n=12, wind=0.08, wn=6, over=0.05, why="'DRINK-ing': the long tilt")
    ks, lp = oscrun("k2", "gulp", L + 8, f1, 0.0, 1.0, 16, "gulps: the throat bulge every 16 f")
    beat(sid, 83, L, "k2", "tween", "the long tilt: goblet vertical, neck stretched (wind-up 6 f, 12 f, 5 % settle); then the gulps", gag="G9a", target=b)
    shot(sid, camera=cam(sid), actors={"k2": A(f0, k2 + ks)}, loops=[lp, zloop("actor:k2", "dx", f0, L - 18, 3.0, 80, why="drunk sway 3 px"), breath("k2", f0, f1, 2.0, 110)])
    note(sid, f0, "k2", "OPEN on K2 swaying (dx 3 px, 80 f), breathing; soft push 1.00 -> 1.04")
    note(sid, L - 18, "k2", f"'DRINK-ing' (S {S(83)}): wind-up {L - 18}-{L - 12}, tilt {L - 12}-{L}, settle 8 f; gulps (16 f) from {L + 8} to the cut")

def s18():
    sid = "18"; f0, f1 = fr(sid)
    d("pie_asleep_top", "k3", "K3 from above asleep face-down in a giant pie, crown tipped into it (`snore` = the beard rising)", cm("king_beard", "NEW:face_down", "NEW:asleep", pitch=70))
    shot(sid, camera=cam(sid), actors={"k3": A(f0, [hold(f0, "pie_asleep_top"), K(f0, snore=0.0)])}, loops=[loop("actor:k3", "snore", f0, f1, 1.0, 40, why="snore: beard rises and falls")])
    note(sid, f0, "k3", "NO BEAT (G9b on the cut). Snore loop 40 f; soft pull 1.04 -> 1.00")

def s19():
    sid = "19"; f0, f1 = fr(sid)
    a, b = d("table_dance_34L", "k4", "K4 dancing on the feast table, crown over one eye, full figure from low, left foot up", cm("king_young", "cheer", "smug", yaw=-30, pitch=-15, full=True)), d("table_dance_34L_b", "k4", "same, right foot up, arms swapped", cm("king_young", "toast", "smug", yaw=-30, pitch=-15, full=True, mirror=True))
    ks, lp = oscrun("k4", "blend", f0, f1, 0.0, 1.0, 24, "dance: 12 f a side (eased in-between)")
    shot(sid, camera=cam(sid), actors={"k4": A(f0, [hold(f0, a, b=b)] + ks)}, loops=[lp, loop("actor:k4", "dy", f0, f1, 4.0, 12, why="the dance bounce 4 px")])
    note(sid, f0, "k4", "NO BEAT (G9c on the cut). Dance loop 24 f (blend), bounce 4 px every 12 f; soft push 1.00 -> 1.03")

def s20():
    sid = "20"; f0, f1 = fr(sid); L1 = G(90); L2 = G(93)
    a = d("at_glass_sly", "k4", "K4 by the glass, one ball hand on its frame, goblet in the other, sly side-eye (full figure, small)", cm("king_young", "NEW:hand_on_glass", "smug", yaw=30, pitch=10, full=True))
    b = d("toast_self", "k4", "same, the goblet raised to himself, chin up, smug grin", cm("king_young", "toast", "smug", yaw=20, pitch=5, full=True))
    c = d("toast_frozen", "k4", "same toast, the grin frozen, eyes slid to the glass", cm("king_young", "toast", "worried", yaw=20, pitch=5, look=(1, 0), full=True))
    ta = d("stand_eyes_down", "timekeeper", "the timekeeper by the glass, eyes down, deadpan", cm("timekeeper", "keep", "deadpan", yaw=20, pitch=15, full=True, look=(0, 1)))
    tb = d("flip_back_nolook", "timekeeper", "his hands on the glass, turning it back, eyes still down", cm("timekeeper", "flip_b", "deadpan", yaw=20, pitch=15, full=True, look=(0, 1)))
    lo, fl = d("low_upright", "glass", "the glass running, little left on top (`sand` ~0.2)"), d("flipped", "glass", "the glass turned over by K4: most of the sand on top again (`sand` ~0.8)")
    g = [hold(f0, lo), K(f0, flow=1, rot_add=0.0), gl(sid, f0, 0.20, "K4's year, late"), gl(sid, L1 - 9, 0.199)] + flip(sid, "glass", L1, why="K4 turns it over") + \
        [K(L1, ease="step", drawing=fl, drawing_b=fl, blend=0.0, rot_add=0.0), gl(sid, L1, 0.801, "flipped: the bottom's sand is on top (rise on a flip)", ease="step", flip=True), gl(sid, L2 - 9, 0.797)] + \
        flip(sid, "glass", L2, why="the timekeeper turns it back") + [K(L2, ease="step", drawing=lo, drawing_b=lo, blend=0.0, rot_add=0.0), gl(sid, L2, 0.203, "flipped back", ease="step", flip=True), gl(sid, f1 - 1, 0.196)]
    SWAPS.append(dict(sid=sid, actor="glass", b=fl, L=L1, start=L1 - 8, end=L1)); SWAPS.append(dict(sid=sid, actor="glass", b=lo, L=L2, start=L2 - 8, end=L2))
    k4 = [hold(f0, a)] + tw(sid, "k4", L1, a, b, n=10, wind=0.06, wn=6, over=0.05, why="'THINK': shoves the glass over with one hand and toasts himself") + tw(sid, "k4", L2 + 12, b, c, n=10, over=0.0, why="the toast freezes (react)")
    tk = [hold(f0, ta)] + tw(sid, "timekeeper", L2, ta, tb, n=8, over=0.0, why="turns it back without looking")
    beat(sid, 90, L1, "glass", "swap", "K4 shoves the glass over (rot 0 -> 180, 8 f) and toasts himself (wind-up 6 f)", gag="G10", target=fl)
    beat(sid, 93, L2, "glass", "swap", "the timekeeper, eyes down, turns it straight back (8 f); K4's toast freezes 2-12 f later", gag="G10", target=lo)
    shot(sid, camera=cam(sid), actors={"k4": A(f0, k4), "timekeeper": A(f0, tk), "glass": A(f0, g)},
         loops=[breath("k4", f0, L1 - 16, 2.5, 100), breath("timekeeper", f0, L2 - 8, 2.0, 120), breath("timekeeper", L2 + 8, f1, 2.0, 120)])
    note(sid, f0, "all", "LOCKED CAMERA. OPEN on K4 sly at the glass (sand 0.2), the timekeeper eyes down; both breathing")
    note(sid, L1 - 16, "k4+glass", f"'THINK' (S {S(90)}): K4 wind-up {L1 - 16}-{L1 - 10}, the glass turns {L1 - 8}-{L1 - 1} while he lifts the toast {L1 - 10}-{L1}; sand 0.8 on {L1}")
    note(sid, L2 - 8, "timekeeper+glass", f"'END' (S {S(93)}): the timekeeper turns it back {L2 - 8}-{L2} without looking up (sand 0.2 again on {L2}); K4's toast freezes {L2 + 2}-{L2 + 12}; hold {f1 - L2 - 12} f (P1 pause)")

def s21():
    sid = "21"; f0, f1 = fr(sid); L = G(98)
    a = d("throne_smug_34L", "k4", "K4 close on the throne, smug, 3/4 left; `shadow` 0..1 = the two guards' shadows falling over him from the left", cm("king_young", "throne", "smug", yaw=-30))
    b = d("smile_drop", "k4", "same, the smile dropped, eyes slid left to the guards", cm("king_young", "throne", "worried", yaw=-30, look=(-1, 0)))
    gs, ge = d("shadows_only", "guards", "the guards off the left edge (only their shadows: see k4 `shadow`)"), d("enter_left", "guards", "two guards' faces at the left edge, sorry brows (`dx` px, -300 = off the edge)", cm("guard", "lead", "sad", yaw=30))
    k4 = [hold(f0, a), K(f0, shadow=0.0)] + chan(sid, "k4", "shadow", f0 + 15, f0 + 29, 0.0, 1.0, "in_out_cubic", "the shadows slide over him (14 f)") + tw(sid, "k4", L + 3, a, b, n=8, over=0.03, why="the smile drops (react)")
    SWAPS.append(dict(sid=sid, actor="guards", b=ge, L=L - 12, start=L - 12, end=L - 12, unseen=True))   # off the left edge: unseen
    gd = [hold(f0, gs), K(f0, dx=-300.0), K(L - 12, ease="step", drawing=ge, drawing_b=ge, blend=0.0)] + chan(sid, "guards", "dx", L - 12, L, -300.0, 0.0, "out_cubic", "'CAME': the faces arrive at the edge (12 f)")
    beat(sid, 98, L, "guards", "chan", "the guards' sorry faces arrive at the left edge (12 f); K4's smile drops 3 f later", gag="G10b", minor=True, ch="dx", v=0.0)
    shot(sid, camera=cam(sid), actors={"k4": A(f0, k4), "guards": A(f0, gd)}, loops=[breath("k4", f0, f1, 2.5, 100), breath("guards", L + 6, f1, 2.0, 110)])
    note(sid, f0, "k4", f"OPEN on K4 smug, breathing; the shadows slide over him {f0 + 15}-{f0 + 29}; soft push 1.00 -> 1.05")
    note(sid, L - 12, "guards+k4", f"'CAME' (S {S(98)}): the guards slide in {L - 12}-{L} (out_cubic); the smile drops {L - 5}-{L + 3}; hold {f1 - L - 3} f")

def s22():
    sid = "22"; f0, f1 = fr(sid); L = G(105)
    a = d("cling_horizontal", "k4", "K4 lifted level like a plank, arms and legs hugging the glass, crying quietly (full figure)", cm("king_young", "NEW:cling_level", "crying", yaw=0, pitch=10, full=True))
    b = d("cling_wail", "k4", "same, mouth a big square wail, tears flying (`tears` 0..1)", cm("king_young", "NEW:cling_level", "crying", yaw=0, pitch=0, full=True, mouth="wail"))
    ga, gb = d("plank_lift_lean", "guards", "two sorry guards holding him level, one at the shoulders, one at the knees, leaning back", cm("guard", "NEW:carry_level", "sad", pitch=10, full=True)), d("plank_lift_tug", "guards", "same, leaning back 4 deg more (the gentle tug)", cm("guard", "NEW:carry_level_tug", "sad", pitch=10, full=True))
    d("steady_glass", "timekeeper", "the timekeeper steadying the glass with both hands, deadpan", cm("timekeeper", "steady", "deadpan", yaw=20, pitch=10, full=True))
    d("empty", "glass", "the glass empty (K4's last day)")
    ks, lp = oscrun("guards", "blend", f0, f1, 0.0, 1.0, 36, "the gentle tug, 36 f (eased in-between)")
    k4 = [hold(f0, a), K(f0, tears=0.0)] + tw(sid, "k4", L, a, b, n=8, wind=0.06, wn=6, over=0.05, why="'CRY-ing': the big square wail") + chan(sid, "k4", "tears", L - 4, L + 4, 0.0, 1.0, "out_cubic", "tears fly with the wail")
    g = [hold(f0, "empty"), K(f0, flow=0), gl(sid, f0, 0.0, "K4's last day: empty"), gl(sid, f1 - 1, 0.0)]
    beat(sid, 105, L, "k4", "tween", "K4's mouth opens to a big square wail, tears fly (wind-up 6 f, 8 f)", gag="G11", target=b)
    shot(sid, camera=cam(sid), actors={"k4": A(f0, k4), "guards": A(f0, [hold(f0, ga, b=gb)] + ks), "timekeeper": A(f0, [hold(f0, "steady_glass")]), "glass": A(f0, g)},
         loops=[lp, loop("actor:k4", "dx", f0, f1, 3.0, 36, phase=-math.pi / 2, why="he stretches with the tug, 3 px"), loop("actor:glass", "rot_add", f0, f1, 0.8, 36, phase=-math.pi / 2, why="the glass wobbles 0.8 deg with the tug"),
                breath("timekeeper", f0, f1, 2.0, 120), loop("actor:k4", "tears", L + 4, f1, 0.1, 10, why="tears keep flying")])
    note(sid, f0, "all", "LOCKED CAMERA. OPEN on the plank lift: the guards' tug loop (36 f blend) pulls K4 3 px and wobbles the glass 0.8 deg in phase; the timekeeper steadies it; sand 0 (empty)")
    note(sid, L - 14, "k4", f"'CRY-ing' (S {S(105)}): wind-up {L - 14}-{L - 8}, the wail {L - 8}-{L}, tears {L - 4}-{L + 4}; hold {f1 - L} f to the cut")

def s23():
    sid = "23"; f0, f1 = fr(sid); L = G(109)
    d("kneel_beg_34R", "k4", "K4 kneeling on the quay steps, goblet held out for one more, begging, 3/4 right (`goblet.rot` = the tremble)", cm("king_young", "beg", "beg", yaw=30, pitch=-10))
    a = d("stand_hanky", "boatman", "the boatman standing in the boat, a folded hanky already on his palm, kind", cm("boatman", "offer", "kind", yaw=-30, pitch=-10))
    b = d("hanky_offer_nod", "boatman", "same, the hanky 30 px closer, head down 8 deg (the kind nod)", cm("boatman", "offer", "kind", yaw=-30, pitch=0, hands_dx=-30))
    d("stack", "hankies", "the hanky stack on his bench")
    bm = [hold(f0, a)] + tw(sid, "boatman", L, a, b, n=10, over=0.03, why="'STAY': the hanky a little closer, a kind nod")
    beat(sid, 109, L, "boatman", "tween", "the boatman holds the hanky closer with a small kind nod (10 f)", gag="G12", minor=True, target=b)
    shot(sid, camera=cam(sid), actors={"k4": A(f0, [hold(f0, "kneel_beg_34R")]), "boatman": A(f0, bm), "hankies": A(f0, [hold(f0, "stack")])},
         loops=[loop("actor:k4", "goblet.rot", f0, f1, 2.0, 10, why="the goblet trembles 2 deg"), loop("actor:k4", "dy", f0, f1, 2.0, 18, why="sob bob 2 px"), breath("boatman", f0, f1, 2.0, 120)])
    note(sid, f0, "all", "OPEN on K4 begging (goblet tremble 2 deg/10 f, sob bob), the boatman with the hanky; soft push 1.00 -> 1.04")
    note(sid, L - 10, "boatman", f"'STAY' (S {S(109)}): hanky closer + nod {L - 10}-{L}, 3 % settle; hold {f1 - L} f")

# ====================================================================== THE YOUNG KING'S YEAR 24-32
def s24():
    sid = "24"; f0, f1 = fr(sid)
    d("doorway_small_34", "young_king", "the young king small in the great doorway in dawn light, 3/4 (`cloak` = the sway)", cm("young_king", "calm", "calm", yaw=20, full=True))
    sa, sb = d("bow_rows", "servants", "two rows of servants either side of the hall, upright (far, small)", cm("servant", "tray", "neutral", full=True)), d("bow_rows_down", "servants", "same, bowed", cm("servant", "NEW:bow", "neutral", full=True, pitch=30))
    sv = [hold(f0, sa)] + tw(sid, "servants", f0 + 33, sa, sb, n=12, over=0.0, why="the servants bow (12 f)")
    shot(sid, camera=cam(sid), actors={"young_king": A(f0, [hold(f0, "doorway_small_34"), K(f0, cloak=0.0)]), "servants": A(f0, sv)},
         loops=[loop("actor:young_king", "cloak", f0, f1, 1.0, 70, why="the cloak sways in the dawn draught"), breath("young_king", f0, f1, 2.0, 110)])
    note(sid, f0, "all", f"NO BEAT. Cloak sway, breathing; the servants bow {f0 + 21}-{f0 + 33} (12 f, no overshoot); soft push 1.00 -> 1.05")

def s25():
    sid = "25"; f0, f1 = fr(sid); L1 = G(115); L2 = G(118)
    a = d("crowned_big_34L", "young_king", "the young king at the dais side, the big party crown just set on him (`crown.slide` 0 -> 1 = down to his nose), calm, 3/4 left", cm("young_king", "calm", "calm", yaw=-30, crown="party"))
    b = d("crown_on_nose", "young_king", "same, the crown down on his nose, eyes rolled up at it", cm("young_king", "calm", "curious", yaw=-30, crown="party", look=(0, -1)))
    c = d("circlet_cushion", "young_king", "NEW FULL DRAWING: the big crown on a red cushion in his ball hands, the plain bronze circlet on his head, a small smile", cm("young_king", "NEW:cushion", "smile", yaw=-30))
    ta = d("arm_from_top", "timekeeper", "the timekeeper's grey sleeve and ball hand at the top edge (he just set the crown)", cm("timekeeper", "NEW:arm_down", "deadpan"))
    yk = [hold(f0, a), K(f0, **{"crown.slide": 0.0})] + chan(sid, "young_king", "crown.slide", L1 - 6, L1, 0.0, 1.0, "in_cubic", "'YOUNG': the crown slides down to his nose (6 f)")
    yk += tw(sid, "young_king", L1 + 12, a, b, n=8, over=0.03, kind="eyes", why="eyes roll up at it (react)")
    yk += [K(L2 - 1, **{"crown.slide": 1.0})] + swap(sid, "young_king", L2, c, settle=4.0, sn=8, why="'CROWNED': new drawing (costume change)") + [K(L2, ease="step", **{"crown.slide": 0.0})]
    tk = [hold(f0, ta), K(f0, dy=0.0)] + chan(sid, "timekeeper", "dy", L1 + 24, L1 + 44, 0.0, -300.0, "in_cubic", "the hand goes back up out of frame")
    beat(sid, 115, L1, "young_king", "chan", "the big crown slides down to his nose (6 f, in_cubic)", gag="G13", minor=True, ch="crown.slide", v=1.0)
    beat(sid, 118, L2, "young_king", "swap", "new drawing: the big crown on a cushion, the plain circlet on his head, small smile (4 px settle)", gag="G13", target=c)
    shot(sid, camera=cam(sid), actors={"young_king": A(f0, yk), "timekeeper": A(f0, tk)}, loops=[breath("young_king", f0, L1 - 8, 2.5, 110), breath("young_king", L2 + 10, f1, 2.5, 110)])
    note(sid, f0, "young_king", "OPEN on the young king calm under the too-big crown, breathing; soft pull 1.04 -> 1.00")
    note(sid, L1 - 6, "young_king", f"'YOUNG' (S {S(115)}): the crown slides to his nose {L1 - 6}-{L1}; eyes roll up {L1 + 4}-{L1 + 12}; the timekeeper's hand rises out {L1 + 24}-{L1 + 44}")
    note(sid, L2, "young_king", f"'CROWNED' (S {S(118)}): 1-frame swap to the cushion + circlet drawing on {L2}, 4 px settle 8 f; hold {f1 - L2} f")

def s26():
    sid = "26"; f0, f1 = fr(sid); L = G(123)
    a = d("throne_34R", "young_king", "the young king seated on the throne, circlet, slate cloak, 3/4 right (full figure, small)", cm("young_king", "throne", "calm", yaw=10, pitch=10, full=True))
    b = d("throne_turn_to_glass", "young_king", "same, head and shoulders turned 25 deg to the glass, watching the first grain", cm("young_king", "throne", "thoughtful", yaw=40, pitch=10, look=(1, 0.3), full=True))
    ta, tb = d("flip_tilt", "timekeeper", "hands on the glass on its side", cm("timekeeper", "flip_a", "deadpan", yaw=20, pitch=10, full=True)), d("flip_upright", "timekeeper", "hands on the glass upright", cm("timekeeper", "flip_b", "deadpan", yaw=20, pitch=10, full=True))
    gt, gf = d("tilted", "glass", "the glass on its side"), d("full_running", "glass", "upright, full, running")
    g = [hold(f0, gt), K(f0, flow=0, rot_add=0.0), gl(sid, f0, 1.0)] + flip(sid, "glass", L, deg=90.0, why="on its side -> upright") + [K(L, ease="step", drawing=gf, drawing_b=gf, blend=0.0, rot_add=0.0, flow=1), gl(sid, L, 1.0, "the young king's year starts")] + glass_drift(sid, L, f1, 1.0)[1:]
    SWAPS.append(dict(sid=sid, actor="glass", b=gf, L=L, start=L - 8, end=L))
    tk = [hold(f0, ta, b=tb), K(L - 8, ease="step", drawing=ta, drawing_b=tb, blend=0.0), K(L, ease="in_out_cubic", blend=1.0)]
    TWEENS.append(dict(sid=sid, actor="timekeeper", part=None, a=ta, b=tb, start=L - 8, L=L, n=8, wind=0, over=0, kind="pose"))
    yk = [hold(f0, a)] + tw(sid, "young_king", L + 4, a, b, n=10, over=0.03, kind="eyes", why="turns to watch the first grain (eyes lead)")
    beat(sid, 123, L, "glass", "swap", "the timekeeper flips the glass (8 f); upright and running on 'FIRST'", gag="G14", target=gf)
    beat(sid, 123, L + 4, "young_king", "tween", "the young king turns to watch the first grain (10 f, 4 f after)", react=True, target=b, anchored=False)
    shot(sid, camera=cam(sid), actors={"young_king": A(f0, yk), "timekeeper": A(f0, tk), "glass": A(f0, g)},
         loops=[breath("young_king", f0, f1, 2.0, 110), breath("timekeeper", L + 8, f1, 2.0, 120), loop("bg:sand", "thread", L, f1, 1.0, 8, kind="saw", why="the sand thread glitters")])
    note(sid, f0, "all", "LOCKED CAMERA. OPEN on the glass on its side, the young king seated, breathing")
    note(sid, L - 8, "glass", f"'FIRST' (S {S(123)}): flip {L - 8}-{L} (rot 0 -> 90 from its side, the hands blend flip_a -> flip_b), running 1.0 on {L}; he turns to it {L - 6}-{L + 4} (eyes lead, 3 % settle); hold {f1 - L - 4} f")

def s27():
    sid = "27"; f0, f1 = fr(sid); L = G(128)
    a = d("throne_watch_34R", "young_king", "close through the glass's frame: his face lit by the falling sand, goblet in hand, 3/4 right", cm("young_king", "NEW:throne_goblet", "thoughtful", yaw=30, look=(1, 0)))
    b = d("goblet_down", "young_king", "same, the goblet set down untouched on the throne arm, hand resting by it", cm("young_king", "NEW:throne_goblet_down", "calm", yaw=30, look=(1, 0)))
    ta, tb = d("edge_brow", "timekeeper", "the timekeeper's face at the frame edge, deadpan", cm("timekeeper", "keep", "deadpan", yaw=-30)), d("edge_brow_up", "timekeeper", "same, one brow raised 12 px", cm("timekeeper", "keep", "deadpan", yaw=-30, brow_l=12))
    yk = [hold(f0, a)] + tw(sid, "young_king", L, a, b, n=12, over=0.03, why="'STRANGE': sets the goblet down untouched")
    tk = [hold(f0, ta)] + tw(sid, "timekeeper", L + 10, ta, tb, n=8, over=0.0, why="one brow up (react)")
    beat(sid, 128, L, "young_king", "tween", "he sets the goblet down untouched (12 f); the timekeeper's brow rises 2-10 f later", gag="G14b", minor=True, target=b)
    shot(sid, camera=cam(sid), actors={"young_king": A(f0, yk), "timekeeper": A(f0, tk)},
         loops=[breath("young_king", f0, f1, 2.5, 110), breath("timekeeper", f0, f1, 2.0, 120), loop("light", "sandlight", f0, f1, 0.08, 9, why="the sand's light flickers on his face")])
    note(sid, f0, "all", "OPEN close through the glass frame, sand light flickering (light `sandlight` +-0.08); soft push 1.00 -> 1.04")
    note(sid, L - 12, "young_king", f"'STRANGE' (S {S(128)}): goblet down {L - 12}-{L} (3 % settle); the timekeeper's brow {L + 2}-{L + 10}; hold {f1 - L - 10} f")

def s28():
    sid = "28"; f0, f1 = fr(sid); L1 = G(131); L2 = B(133)
    a = d("reach_grape_34L", "young_king", "the young king across the table, reaching to the pile, 3/4 left", cm("young_king", "NEW:reach_low", "calm", yaw=-30))
    b = d("one_grape_nod", "young_king", "same, one grape held up in his ball hand, head dipped 6 deg (a small nod)", cm("young_king", "NEW:hold_up_small", "smile", yaw=-30, pitch=6))
    sa = d("present_pile", "servants", "three servants presenting a pile of food taller than they are, facing him", cm("servant", "tray", "neutral", yaw=30))
    sb = d("exchange_look", "servants", "same, the outer two looking at each other (heads 20 deg in, pupils across)", cm("servant", "tray", "curious", yaw=10))
    yk = [hold(f0, a)] + tw(sid, "young_king", L1, a, b, n=10, wind=0.05, wn=6, over=0.05, why="'TOUCHED': one grape, a small nod")
    sv = [hold(f0, sa)] + tw(sid, "servants", L2, sa, sb, n=10, over=0.03, kind="eyes", why="'FEASTS': they look at each other")
    beat(sid, 131, L1, "young_king", "tween", "he holds up one grape with a small nod (wind-up 6 f, 10 f)", gag="G15", target=b)
    beat(sid, 133, L2, "servants", "tween", "the servants look at each other (10 f, eyes lead)", target=sb)
    shot(sid, camera=cam(sid), actors={"young_king": A(f0, yk), "servants": A(f0, sv)}, loops=[breath("young_king", f0, f1, 2.5, 110), breath("servants", f0, f1, 2.0, 100)])
    note(sid, f0, "all", "OPEN across the table, everyone breathing; soft pull 1.04 -> 1.00")
    note(sid, L1 - 16, "young_king", f"'TOUCHED' (S {S(131)}): wind-up {L1 - 16}-{L1 - 10}, grape up + nod {L1 - 10}-{L1}; 'FEASTS' (S {S(133)}): the servants look at each other {L2 - 10}-{L2}; their second look (back at the pile) is cut (one accent a second)")

def s29():
    sid = "29"; f0, f1 = fr(sid); L = G(136)
    wa = d("walk_in_34R", "young_king", "the young king walking in, 3/4 right, left foot forward (full figure, small; `dx` = travel)", cm("young_king", "calm", "calm", yaw=30, pitch=10, full=True, legs="walk_a"))
    wb = d("walk_in_34R_b", "young_king", "same, right foot forward", cm("young_king", "calm", "calm", yaw=30, pitch=10, full=True, legs="walk_b"))
    gp = d("walk_glance_plan", "young_king", "standing by the glass, the rolled plan already in his ball hand, glancing up at the glass", cm("young_king", "NEW:hold_plan", "thoughtful", yaw=40, pitch=10, look=(1, -0.6), full=True))
    da, db = d("doze_stand", "timekeeper", "the timekeeper dozing on his feet by the glass, eyes shut", cm("timekeeper", "keep", "NEW:asleep", yaw=20, pitch=10, full=True)), d("doze_nod", "timekeeper", "same, head dropped 10 deg", cm("timekeeper", "keep", "NEW:asleep", yaw=20, pitch=20, full=True))
    stop = L - 10
    nst = int(round((stop - f0) / 30.0)); per = (stop - f0) / nst
    yk = [hold(f0, wa, b=wb, dx=-260.0), K(stop, ease="linear", dx=0.0, why="walks in, stops at the glass on a whole stride"), K(stop, ease="step", blend=0.0)]
    yk[0]["blend"] = 0.5
    MOVES.append(dict(sid=sid, actor="young_king", ch="dx", start=f0, L=stop, kind="continue"))
    lps = [loop("actor:young_king", "blend", f0, stop, 0.5, round(per, 3), phase=-math.pi / 2, why="two-drawing step, 15 f a step"),
           loop("actor:young_king", "dy", f0, stop, 1.5, round(per / 2, 3), why="step bob, ends on a zero")]
    yk += tw(sid, "young_king", L, wa, gp, n=10, over=0.03, kind="eyes", why="'MOR-ning': glances up at the glass, plan in hand")
    ks, lp = oscrun("timekeeper", "blend", f0, f1, 0.0, 1.0, 90, "doze nod 90 f")
    g = [hold(f0, "level_95"), K(f0, flow=1)] + glass_drift(sid, f0, f1, 0.95)
    d("level_95", "glass", "the glass running, nearly full (`sand` ~0.95)")
    beat(sid, 136, L, "young_king", "tween", "he glances up at the glass, the plan already in his hand (10 f, eyes lead)", gag="G16a", minor=True, target=gp)
    shot(sid, camera=cam(sid), actors={"young_king": A(f0, yk), "timekeeper": A(f0, [hold(f0, da, b=db)] + ks), "glass": A(f0, g)}, loops=lps + [lp, breath("young_king", L + 8, f1, 2.0, 110)])
    note(sid, f0, "young_king", f"LOCKED CAMERA. OPEN mid-walk (continuing from the cut): dx -260 -> 0 {f0}-{stop}, two-drawing step every {per / 2:.1f} f (blend), 3 px step bob; stops on a whole stride at {stop}")
    note(sid, L - 10, "young_king", f"'MOR-ning' (S {S(136)}, hedged): glance + plan {L - 10}-{L}; the timekeeper dozes (nod 90 f); sand 0.95 running; hold {f1 - L} f (he does not walk on: it would start inside the last 24 f)")

def s30():
    sid = "30"; f0, f1 = fr(sid); L1 = B(140); L2 = B(141)
    d("plan_send_34L", "young_king", "the young king at the gangplank foot, the plan open in his ball hands, 3/4 left", cm("young_king", "NEW:hold_plan_open", "calm", yaw=-30, pitch=-10))
    ya = "plan_send_34L"; yb = d("plan_send_nod", "young_king", "same, head dipped 8 deg (the nod)", cm("young_king", "NEW:hold_plan_open", "smile", yaw=-30, pitch=-2))
    ba = d("builder_step", "worker", "the builder stepping onto the gangplank, hammer on his shoulder, slate-blue armband, 3/4 right", cm("builder", "hammer", "work", yaw=30, pitch=-10))
    bb = d("builder_nod", "worker", "same, a nod, hammer tipped 15 deg like a salute", cm("builder", "hammer", "smile", yaw=30, pitch=-2))
    fa = d("farmer_step", "farmer", "the farmer with hoe and seed sack, armband, stepping on from the left (`dx` px, -480 = off the left edge)", cm("farmer", "hoe", "smile", yaw=30, pitch=-10))
    fb = d("farmer_tip", "farmer", "same, one ball hand tipping his straw hat", cm("farmer", "NEW:hat_tip", "smile", yaw=30, pitch=-6))
    wk = [hold(f0, ba)] + tw(sid, "worker", L1, ba, bb, n=10, over=0.03, why="'BUILD-ers': nods, tips the hammer")
    wk += [K(L1 + 10, dx=0.0)] + chan(sid, "worker", "dx", L1 + 10, L1 + 34, 0.0, 480.0, "in_cubic", "steps past into the boat (out right)")
    fm = [hold(f0, fa), K(f0, dx=-480.0)] + chan(sid, "farmer", "dx", L2 - 26, L2 - 8, -480.0, 0.0, "out_cubic", "steps on from the left") + tw(sid, "farmer", L2, fa, fb, n=8, over=0.03, why="'FARM-ers': tips his hat")
    yk = [hold(f0, ya)] + tw(sid, "young_king", L2 + 14, ya, yb, n=8, over=0.0, why="a small nod back (held: the head-up would start inside the last 24 f)")
    beat(sid, 140, L1, "worker", "tween", "the builder nods and tips his hammer (10 f)", target=bb)
    beat(sid, 141, L2, "farmer", "tween", "the farmer (in from the left 18 f before) tips his hat (8 f)", target=fb)
    shot(sid, camera=cam(sid), actors={"young_king": A(f0, yk), "worker": A(f0, wk), "farmer": A(f0, fm)},
         loops=[breath("young_king", f0, L2 + 4, 2.5, 110), loop("actor:worker", "dy", L1 + 10, L1 + 34, 2.0, 12, why="step bob"), loop("actor:farmer", "dy", L2 - 26, L2 - 8, 2.0, 12, why="step bob"),
                breath("worker", f0, L1 - 12, 2.0, 100)])
    note(sid, f0, "all", "OPEN on the young king with the plan and the builder at the gangplank; soft push 1.00 -> 1.04; the farmer waits off the left edge")
    note(sid, L1 - 10, "worker", f"'BUILD-ers' (S {S(140)}): nod + hammer tip {L1 - 10}-{L1}; steps out right {L1 + 10}-{L1 + 34} (in_cubic, step bob)")
    note(sid, L2 - 26, "farmer", f"the farmer steps on {L2 - 26}-{L2 - 8} (out_cubic); 'FARM-ers' (S {S(141)}): hat tip {L2 - 8}-{L2}; the young king nods back {L2 + 6}-{L2 + 14} and holds it")

def s31():
    sid = "31"; f0, f1 = fr(sid)
    ba, bb = d("loaded_workers", "boat", "high over the boat full of workers, baskets and ladders, oars reaching"), d("loaded_workers_pull", "boat", "same, oars pulled")
    wa, wb = d("edge_wave", "young_king", "the young king at the quay edge, small, one ball hand up waving (hand left)", cm("young_king", "wave", "smile", pitch=40, full=True)), d("edge_wave_b", "young_king", "same, the hand right", cm("young_king", "wave", "smile", pitch=40, full=True, hands_dx=40))
    k1, l1 = oscrun("boat", "blend", f0, f1, 0.0, 1.0, 40, "oars 40 f")
    k2, l2 = oscrun("young_king", "blend", f0, f1, 0.0, 1.0, 36, "the wave, 18 f a side")
    shot(sid, camera=cam(sid), actors={"boat": A(f0, [hold(f0, ba, b=bb), K(f0, dy=0.0), K(f1 + 20, ease="linear", dy=-40.0)] + k1), "young_king": A(f0, [hold(f0, wa, b=wb)] + k2)},
         loops=[l1, l2, loop("bg:waves", "phase", f0, f1, 1.0, 72, why="waves")])
    note(sid, f0, "all", "NO BEAT. The boat pushes off (dy 0 -> -40 linear), oars 40 f; the young king waves (36 f); waves; soft pull 1.03 -> 1.00")

def s32():
    sid = "32"; f0, f1 = fr(sid)
    d("asleep_near", "courtiers", "courtiers asleep where they fell, near, in the hall doorway (`snore`)", cm("NEW:courtier", "NEW:asleep_slumped", "NEW:asleep"))
    d("line_crossing", "boats", "a line of small boats heading for the island beyond (`dx` = drift)")
    shot(sid, camera=cam(sid), actors={"courtiers": A(f0, [hold(f0, "asleep_near"), K(f0, snore=0.0)]), "boats": A(f0, [hold(f0, "line_crossing"), K(f0, dx=0.0), K(f1 + 20, ease="linear", dx=24.0)])},
         loops=[loop("actor:courtiers", "snore", f0, f1, 1.0, 50, why="snore"), loop("actor:courtiers", "dy", f0, f1, 2.5, 50, why="breath with the snore")])
    note(sid, f0, "all", "NO BEAT (G16 is the composition on the cut). Snore 50 f, boats drift 24 px; soft push 1.00 -> 1.04")

def s33():
    sid = "33"; f0, f1 = fr(sid); L = G(152)
    a = d("watch_34L", "adviser", "the adviser under the arch watching the boats, tall hat, thin moustache, 3/4 left", cm("NEW:adviser", "think", "neutral", yaw=-30, pitch=-10))
    b = d("squint_lean", "adviser", "same, leaning in 10 deg, one eye squinted", cm("NEW:adviser", "think", "squint", yaw=-30, pitch=-4))
    ca, cb = d("watch", "courtiers", "two courtiers beside him watching", cm("NEW:courtier", "idle", "neutral", yaw=-30, pitch=-10)), d("tilt_sync", "courtiers", "same, both heads tilted 15 deg the same way", cm("NEW:courtier", "idle", "curious", yaw=-30, pitch=-10, tilt=15))
    ad = [hold(f0, a)] + tw(sid, "adviser", L, a, b, n=10, wind=0.06, wn=6, over=0.05, why="'under-STOOD': leans in and squints")
    co = [hold(f0, ca)] + tw(sid, "courtiers", L + 3, ca, cb, n=10, over=0.03, why="the heads tilt in sync (react 3 f)")
    beat(sid, 152, L, "adviser", "tween", "the adviser leans in and squints (wind-up 6 f, 10 f); the two heads tilt in sync 3 f later", gag="G17", target=b)
    shot(sid, camera=cam(sid), actors={"adviser": A(f0, ad), "courtiers": A(f0, co)}, loops=[breath("adviser", f0, f1, 2.5, 110), breath("courtiers", f0, f1, 2.0, 100, phase=0.8)])
    note(sid, f0, "all", "OPEN under the arch, all breathing; soft push 1.00 -> 1.05")
    note(sid, L - 16, "adviser", f"'under-STOOD' (S {S(152)}): wind-up {L - 16}-{L - 10}, lean + squint {L - 10}-{L}; heads tilt {L - 7}-{L + 3}; hold through the P2 pause ({f1 - L} f)")

def s34():
    sid = "34"; f0, f1 = fr(sid); L1 = B(155); L2 = G(157)
    ta, tb = d("stand", "timekeeper", "the timekeeper by the glass", cm("timekeeper", "keep", "deadpan", yaw=20, pitch=10, full=True)), d("glance_window", "timekeeper", "same, eyes slid up to the window", cm("timekeeper", "keep", "deadpan", yaw=30, pitch=5, look=(1, -1), full=True))
    w0, w1, w2 = d("island_wild", "window", "the island in the arched window, wild"), d("island_smoke", "window", "the island with threads of smoke"), d("island_lights", "window", "the island with warm lamp dots")
    d("level_80", "glass", "the glass running (`sand` 0.8 -> 0.05 over the time-lapse)")
    w = [hold(f0, w0)] + tw(sid, "window", L1, w0, w1, n=L1 - f0, over=0.0, kind="fill", why="'YEAR': smoke threads rise on the island (a fill that starts on the cut, as part of the time-lapse)") + tw(sid, "window", L2, w1, w2, n=12, over=0.0, why="'BY': the lamps come on")
    tk = [hold(f0, ta)] + tw(sid, "timekeeper", L2 + 4, ta, tb, n=10, over=0.0, kind="eyes", why="glances at the window")
    g = [hold(f0, "level_80"), K(f0, flow=1), gl(sid, f0, 0.80, "the young king's year: time-lapse"), gl(sid, L1, 0.42), gl(sid, L2, 0.05), gl(sid, f1 - 1, 0.035)]
    light = [dict(f=f0, cycle=0.0), dict(f=f1 - 1, ease="linear", cycle=1.0)]
    beat(sid, 155, L1, "window", "tween", "smoke threads rise on the island in the window (a fill from the cut, landing on 'YEAR') as the sand runs down", target=w1)
    beat(sid, 157, L2, "window", "tween", "lamp dots come on (12 f); the timekeeper glances at the window 4 f later", gag="G18", target=w2)
    shot(sid, camera=cam(sid), light=light, actors={"timekeeper": A(f0, tk), "window": A(f0, w), "glass": A(f0, g)}, loops=[breath("timekeeper", f0, f1, 2.0, 120)])
    note(sid, f0, "all", "LOCKED CAMERA. TIME-LAPSE: light `cycle` 0 -> 1 linear over the shot (dawn, noon, dusk, night: a grade ramp), the sand runs 0.80 -> 0.42 -> 0.05 (linear segments, never rises)")
    note(sid, L1 - 12, "window", f"'YEAR' (S {S(155)}): smoke fades in from the cut {f0}-{L1} (part of the time-lapse: a 12 f fill would start 7 f after the cut) (moved from 'went': 'went' 3616 and 'by' 3628 are 12 f apart); 'BY' (S {S(157)}): lamps {L2 - 12}-{L2}; the timekeeper glances {L2 - 6}-{L2 + 4}")

# ====================================================================== THE LAST DAY AT THE SHORE 35-40
def s35():
    sid = "35"; f0, f1 = fr(sid)
    a, b = d("tie_rope_34R", "boatman", "the boatman at the waterline tying up, 3/4 right", cm("boatman", "NEW:tie_rope", "kind", yaw=30, pitch=-10)), d("tie_rope_pull", "boatman", "same, the rope pulled tight, elbows out", cm("boatman", "NEW:tie_rope_pull", "kind", yaw=30, pitch=-10))
    d("stack", "hankies", "the hanky stack ready on the bench")
    ks, lp = oscrun("boatman", "blend", f0, f1, 0.0, 1.0, 30, "tying: pull every 30 f")
    shot(sid, camera=cam(sid), actors={"boatman": A(f0, [hold(f0, a, b=b)] + ks), "hankies": A(f0, [hold(f0, "stack")])}, loops=[lp])
    note(sid, f0, "boatman", "NO BEAT. Rope tie loop 30 f (blend); soft push 1.00 -> 1.04")

def s36():
    sid = "36"; f0, f1 = fr(sid); L = G(168)
    d("rows_hankies_down", "crowd", "high wide: the whole kingdom on the quay, white hankies held low; each hanky k at screen fraction u_k lifts over 8 f when `up` passes u_k", cm("crowd_a", "idle", "neutral", pitch=50, full=True))
    d("at_steps", "boat", "the boat at the quay steps")
    cr = [hold(f0, "rows_hankies_down"), K(f0, up=0.0)] + chan(sid, "crowd", "up", L - 8, L + 22, 0.0, 1.0, "linear", "hankies up in a ripple left to right (30 f)")
    beat(sid, 168, L, "crowd", "ripple", ch="up", what="hankies up in a ripple left to right: the first is up on 'SHORE', the last 30 f later", gag="G19a")
    shot(sid, camera=cam(sid), actors={"crowd": A(f0, cr), "boat": A(f0, [hold(f0, "at_steps")])},
         loops=[loop("actor:crowd", "sway", f0, f1, 1.0, 60, why="the crowd murmurs: 1-2 px sway"), loop("actor:boat", "dy", f0, f1, 1.5, 100, why="the boat bobs")])
    note(sid, f0, "all", "OPEN high and wide on the crowd, hankies low, a slow sway; soft pull 1.03 -> 1.00")
    note(sid, L - 8, "crowd", f"'SHORE' (S {S(168)}): ripple `up` 0 -> 1 {L - 8}-{L + 22} linear; the first hanky (u 0) is fully up on {L}; the last on {L + 30}")

def s37():
    sid = "37"; f0, f1 = fr(sid); L = G(173)
    d("sob_hanky_34R", "old_woman", "an old woman in the front row already sobbing into her hanky, 3/4 right", cm("crowd_b", "NEW:hanky_dab", "crying", yaw=30))
    a, b = d("stretch", "guards", "the two guards stretching their arms, warming up", cm("guard", "cheer", "neutral", yaw=-30)), d("stretch_b", "guards", "same, arms crossed the other way", cm("guard", "open", "neutral", yaw=-30))
    c = d("test_pull", "guards", "same two, both ball hands closed on the empty air, leaning back: the test pull", cm("guard", "dragged", "determined", yaw=-30))
    ks, lp = osc("guards", "blend", f0, L - 14, 0.0, 1.0, 36, "stretching, 36 f", exact=False)
    gd = [hold(f0, a, b=b)] + ks + tw(sid, "guards", L, a, c, n=8, wind=0.08, wn=6, over=0.06, why="'BREAK': the test pull")
    beat(sid, 173, L, "guards", "tween", "the guards test-pull the empty air (wind-up 6 f, 8 f, 6 % settle)", gag="G19", target=c)
    shot(sid, camera=cam(sid), actors={"old_woman": A(f0, [hold(f0, "sob_hanky_34R")]), "guards": A(f0, gd)},
         loops=[lp, loop("actor:old_woman", "dy", f0, f1, 2.5, 14, why="sob bob")])
    note(sid, f0, "all", "OPEN on the sobbing old woman (sob bob 2.5 px, 14 f) and the guards stretching (blend loop, whole cycles); soft push 1.00 -> 1.04")
    note(sid, L - 14, "guards", f"'BREAK' (S {S(173)}): wind-up {L - 14}-{L - 8}, test pull {L - 8}-{L}, 6 % settle; hold {f1 - L} f")

def s38():
    sid = "38"; f0, f1 = fr(sid); L = B(178)
    d("stand", "timekeeper", "the timekeeper alone in the empty hall in one shaft of light", cm("timekeeper", "keep", "deadpan", yaw=20, pitch=10, full=True))
    og, em = d("one_grain", "glass", "one grain left (10's drawing)"), d("empty", "glass", "empty")
    g = [hold(f0, og), K(f0, flow=0, grain=0.0), gl(sid, f0, 0.003, "one grain left: the young king's last day"), K(L - 9, grain=0.0)] + gravity("grain", L - 8, 8, 0.0, 1.0) + \
        [K(L, ease="step", drawing=em, drawing_b=em, blend=0.0), gl(sid, L, 0.0, "EMPTY: the young king's last day"), gl(sid, f1 - 1, 0.0)]
    SWAPS.append(dict(sid=sid, actor="glass", b=em, L=L, start=L - 8, end=L))
    beat(sid, 178, L, "glass", "swap", "the last grain drops (8 f); empty (no gag: the payoff is 39-40)", target=em)
    shot(sid, camera=cam(sid), actors={"timekeeper": A(f0, [hold(f0, "stand"), K(f0, lids=0.0)] + slowblink(f0 + 24, 6, 2, 6)), "glass": A(f0, g)},
         loops=[breath("timekeeper", f0, f1, 2.0, 120), loop("bg:dust", "drift", f0, f1, 1.0, 150, why="dust in the shaft")])
    MOVES.append(dict(sid=sid, actor="timekeeper", ch="lids", start=f0 + 24, L=f0 + 38, kind="blink"))
    note(sid, f0, "all", f"LOCKED CAMERA. OPEN on the empty hall, one shaft, dust drifting; the timekeeper breathes, one slow blink {f0 + 24}-{f0 + 38}")
    note(sid, L - 8, "glass", f"'be-FORE' (S {S(178)}): the grain falls {L - 8}-{L}, empty on {L}; hold {f1 - L} f")

def s39():
    sid = "39"; f0, f1 = fr(sid); L1 = S(182) + 3; L2 = G(185); USED.add(182)
    a = d("close_deadpan_34L", "timekeeper", "cut-in: the timekeeper's face in the shaft, deadpan, heavy lids, 3/4 left", cm("timekeeper", "keep", "deadpan", yaw=-30))
    b = d("eyes_up_door", "timekeeper", "same, lids up, eyes lifted toward the door (look 0.4, -1)", cm("timekeeper", "keep", "deadpan", yaw=-30, look=(0.4, -1), lids=-0.2))
    c = d("smile_small", "timekeeper", "same, the corners of his mouth lifted: the tiny smile", cm("timekeeper", "keep", "tiny_smile", yaw=-30, look=(0.4, -1)))
    tk = [hold(f0, a)] + tw(sid, "timekeeper", L1, a, b, n=6, over=0.03, kind="eyes", why="'WALKED': eyes up to the door (6 f slide)") + tw(sid, "timekeeper", L2, b, c, n=8, over=0.03, why="'BOAT': the corners of his mouth lift")
    beat(sid, 182, L1, "timekeeper", "tween", "his eyes lift toward the door (a 6 f slide: it starts 15 f after the cut)", gag="PAY-a", target=b)
    beat(sid, 185, L2, "timekeeper", "tween", "the corners of his mouth lift (8 f, 3 % settle)", gag="PAY-a", target=c)
    shot(sid, camera=cam(sid), actors={"timekeeper": A(f0, tk)}, loops=[breath("timekeeper", f0, f1 - 12, 2.0, 120)])
    note(sid, f0, "timekeeper", "OPEN on the deadpan face in the shaft, breathing (the breath ends on a zero 12 f before the cut: the loops freeze before the main turn); soft push 1.00 -> 1.03")
    note(sid, L1 - 6, "timekeeper", f"'WALKED' (S {S(182)}, hedged): eyes up {L1 - 6}-{L1} (S+3: a 10 f look would start 11 f after the cut); 'BOAT' (S {S(185)}): mouth corners lift {L2 - 8}-{L2}; hold {f1 - L2} f")

def s40():
    sid = "40"; f0, f1 = fr(sid); L = G(186)
    wa = d("walk_smile_bundle", "young_king", "low on the quay: the young king walking toward us smiling, bundle on his shoulder, left foot forward (`near` 0..1 = his depth travel toward the lens, about 4 % bigger at 1: redraw by depth, no scale key)", cm("young_king", "NEW:bundle_shoulder", "warm", yaw=10, pitch=-10, legs="walk_a"))
    wb = d("walk_smile_bundle_b", "young_king", "same, right foot forward", cm("young_king", "NEW:bundle_shoulder", "warm", yaw=10, pitch=-10, legs="walk_b"))
    d("hankies_up", "crowd", "the crowd behind, every hanky up; each hanky k at screen fraction u_k lowers over 8 f when `down` passes u_k", cm("crowd_a", "NEW:hanky_up", "neutral"))
    ga, gb = d("reaching", "guards", "the guards reaching forward to grab", cm("guard", "reach", "determined", yaw=20)), d("hands_drop", "guards", "same, hands dropped to their sides, puzzled", cm("guard", "idle", "curious", yaw=20))
    yk = [hold(f0, wa, b=wb, near=0.0), K(f1 + 20, ease="linear", near=1.0)]
    yk[0]["blend"] = 0.5
    lps = [loop("actor:young_king", "blend", f0, f1, 0.5, 30, phase=-math.pi / 2, why="two-drawing step, 15 f a step"), loop("actor:young_king", "dy", f0, f1, 1.5, 15, phase=math.pi / 2, why="step bob 3 px")]
    cr = [hold(f0, "hankies_up"), K(f0, down=0.0)] + chan(sid, "crowd", "down", L - 1, L + 39, 0.0, 1.0, "linear", "hankies lower in a ripple (40 f), starting on the word")
    gd = [hold(f0, ga)] + tw(sid, "guards", L + 8, ga, gb, n=10, over=0.0, why="their hands drop as the ripple passes")
    light = [dict(f=f0, sun=0.0), dict(f=L, sun=0.0), dict(f=L + 30, ease="out_cubic", sun=1.0)]
    MOVES.append(dict(sid=sid, actor="light", ch="sun", start=L, L=L + 30, kind="light"))
    beat(sid, 186, L, "crowd", "ripplestart", "the hankies start to lower in a ripple on 'SMIL-ing' (40 f, left to right); the guards' hands drop 8 f later; the sun breaks through from this frame (30 f)", gag="PAY", ch="down")
    shot(sid, camera=cam(sid), light=light, actors={"young_king": A(f0, yk), "crowd": A(f0, cr), "guards": A(f0, gd)}, loops=lps + [breath("guards", L + 14, f1, 2.0, 110)])
    note(sid, f0, "all", "OPEN on him already walking toward us (continuing from the cut: `near` 0 -> 1 linear, step every 15 f, bob 3 px); the crowd frozen with hankies up (no loop: the freeze before the main turn); soft pull 1.04 -> 1.00")
    note(sid, L - 8, "crowd+guards", f"'SMIL-ing' (S {S(186)}): ripple `down` 0 -> 1 {L}-{L + 39} (starts ON the word: the arrival version would start 9 f after the cut); the guards' hands drop {L - 2}-{L + 8}; light `sun` 0 -> 1 {L}-{L + 30}; hold through P3")

# ====================================================================== THE BOATMAN 41-43
def s41():
    sid = "41"; f0, f1 = fr(sid)
    d("leaving", "boat", "high wide: the small boat leaving the quay on the sunrise sea (`dy` = travel)")
    ra, rb = d("row_turn_head", "boatman", "the boatman at the oars, head turned to his passenger", cm("boatman", "oar", "curious", yaw=40, pitch=50, full=True)), d("row_turn_head_pull", "boatman", "same, oars pulled", cm("boatman", "oar", "curious", yaw=40, pitch=50, full=True, hands_dx=-40))
    d("bow_seated", "young_king", "the young king seated in the bow, small", cm("young_king", "calm", "warm", pitch=50, full=True))
    ks, lp = oscrun("boatman", "blend", f0, f1, 0.0, 1.0, 44, "rowing 44 f")
    shot(sid, camera=cam(sid), actors={"boat": A(f0, [hold(f0, "leaving"), K(f0, dy=0.0), K(f1 + 20, ease="linear", dy=-30.0)]), "boatman": A(f0, [hold(f0, ra, b=rb)] + ks), "young_king": A(f0, [hold(f0, "bow_seated")])},
         loops=[lp, loop("bg:clouds", "drift", f0, f1, 1.0, 200)])
    note(sid, f0, "all", "NO BEAT. The boat leaves (dy 0 -> -30 linear), rowing 44 f; clouds drift; soft push 1.00 -> 1.04")

def s42():
    sid = "42"; f0, f1 = fr(sid); L = G(192)
    a = d("turned_puzzled", "boatman", "the boatman near, turned to the young king, puzzled, oar resting, 3/4 left", cm("boatman", "NEW:oar_rest", "curious", yaw=-30))
    b = d("hanky_offer", "boatman", "same, the folded hanky held out on his palm toward him", cm("boatman", "offer", "curious", yaw=-30))
    d("bow_smile_34L", "young_king", "the young king behind in the bow, calm smile, 3/4 left", cm("young_king", "calm", "warm", yaw=-25))
    bm = [hold(f0, a)] + tw(sid, "boatman", L, a, b, n=10, over=0.03, why="'CRIED': holds out the folded hanky")
    beat(sid, 192, L, "boatman", "tween", "the boatman holds out the folded hanky (10 f, 3 % settle)", gag="G20a", minor=True, target=b)
    shot(sid, camera=cam(sid), actors={"boatman": A(f0, bm, mouth=talk(sid, "boatman", f0, f1, 190, 195)), "young_king": A(f0, [hold(f0, "bow_smile_34L")])},
         loops=[breath("boatman", f0, f1, 2.0, 120), breath("young_king", f0, f1, 2.5, 110, phase=1.0), loop("actor:boatman", "rot_add", f0, f1, 0.5, 120, why="the boat rocks")])
    note(sid, f0, "all", "OPEN two in depth; the boatman's mouth moves on 'every king cried on this day.' (from the voice); both breathe; soft push 1.00 -> 1.04")
    note(sid, L - 10, "boatman", f"'CRIED' (S {S(192)}): the hanky out {L - 10}-{L}; hold {f1 - L} f")

def s43():
    sid = "43"; f0, f1 = fr(sid); L = G(199)
    a = d("ask_34R", "boatman", "low close on the boatman asking, the hanky on his palm, 3/4 right", cm("boatman", "offer", "curious", yaw=30, pitch=-12))
    b = d("hanky_pushed_back", "boatman", "same, his hand folded back over the hanky by the young king's hands, eyes down at it", cm("boatman", "NEW:offer_folded", "kind", yaw=30, pitch=-4, look=(0, 1)))
    h0 = d("offscreen_right", "yk_hands", "the young king's sleeves and ball hands off the right edge (`dx` px, 320 = off)", cm("young_king", "NEW:hands_only"))
    h1 = d("reach_in", "yk_hands", "his two ball hands reaching in, open", cm("young_king", "NEW:hands_only_open"))
    h2 = d("fold_back", "yk_hands", "his two ball hands cupped over the boatman's hand, folding it closed over the hanky", cm("young_king", "NEW:hands_only_fold"))
    hk = [hold(f0, h0), K(f0, dx=320.0), K(L - 22, ease="step", drawing=h1, drawing_b=h1, blend=0.0)] + chan(sid, "yk_hands", "dx", L - 22, L - 10, 320.0, 0.0, "out_cubic", "the hands come in from the right edge (12 f)")
    SWAPS.append(dict(sid=sid, actor="yk_hands", b=h1, L=L - 22, start=L - 22, end=L - 22, unseen=True))   # off the right edge: unseen
    hk += tw(sid, "yk_hands", L, h1, h2, n=10, over=0.03, why="'SMIL-ing': folds his hand back over the hanky")
    bm = [hold(f0, a)] + tw(sid, "boatman", L, a, b, n=10, over=0.03, why="his hand closes with theirs (contact: the same frames)")
    beat(sid, 199, L, "yk_hands", "tween", "the young king's hands fold the boatman's hand back over the hanky; the boatman looks down (10 f, both on the same frames)", gag="G20b", target=h2)
    shot(sid, camera=cam(sid), actors={"boatman": A(f0, bm, mouth=talk(sid, "boatman", f0, f1, 196, 199)), "yk_hands": A(f0, hk)}, loops=[breath("boatman", f0, f1, 2.0, 120)])
    note(sid, f0, "boatman", "OPEN low close; his mouth moves on 'Why are you smiling?' (from the voice); soft push 1.00 -> 1.03")
    note(sid, L - 22, "yk_hands", f"the hands slide in {L - 22}-{L - 10} (out_cubic); 'SMIL-ing' (S {S(199)}): fold {L - 10}-{L}, the boatman's hand and eyes on the same frames; hold {f1 - L} f")

# ====================================================================== THE ANSWER AND THE REVEAL 44-52 (C), quiet
def s44():
    sid = "44"; f0, f1 = fr(sid)
    d("bow_close_warm", "young_king", "close on the young king in the bow, sunrise behind, warm closed smile", cm("young_king", "calm", "warm", yaw=-20))
    shot(sid, camera=cam(sid), actors={"young_king": A(f0, [hold(f0, "bow_close_warm")])}, loops=[breath("young_king", f0, f1, 3.0, 110)])
    note(sid, f0, "young_king", "QUIET. NO BEAT. Breathing 3 px; mouth closed ('The young king said' is narration; his mouth starts on 'because' in 45); soft push 1.00 -> 1.03")

def s45():
    sid = "45"; f0, f1 = fr(sid); L = B(209)
    a = d("profile_look_back", "young_king", "profile at the stern looking back at the palace across the water", cm("young_king", "calm", "calm", yaw=60))
    b = d("profile_soft", "young_king", "same, the eyes softened and lowered a little", cm("young_king", "calm", "warm", yaw=60, pitch=6, look=(0, 0.4)))
    yk = [hold(f0, a)] + tw(sid, "young_king", L, a, b, n=12, kind="eyes", why="'PAL-ace': eyes soften and lower")
    beat(sid, 209, L, "young_king", "tween", "his eyes soften and lower (12 f, no overshoot)", target=b)
    shot(sid, camera=cam(sid), actors={"young_king": A(f0, yk, mouth=talk(sid, "young_king", f0, f1, 204, 209))}, loops=[breath("young_king", f0, f1, 2.5, 120)])
    note(sid, f0, "young_king", "QUIET. OPEN in profile; his mouth moves from 'because' (the cut) through 'palace,'; breathing; soft pull 1.03 -> 1.00")
    note(sid, L - 12, "young_king", f"'PAL-ace' (S {S(209)}): eyes soften {L - 12}-{L}; hold {f1 - L} f")

def s46():
    sid = "46"; f0, f1 = fr(sid); L = B(211)
    d("built_backlit", "island", "the built island ahead, back-lit by the sunrise (light `sun` 0..1 = the sun clearing the hill: slopes and the new palace lit)")
    d("bow_standing_34R", "young_king", "the young king standing in the bow, 3/4 right, seen low from the water ahead", cm("young_king", "calm", "warm", yaw=30, pitch=-12))
    light = [dict(f=f0, sun=0.0), dict(f=L, sun=0.0), dict(f=L + 30, ease="out_cubic", sun=1.0, why="'BUILT': the sun clears the hill (out_cubic: visible on the word, then the slow flood)")]
    MOVES.append(dict(sid=sid, actor="light", ch="sun", start=L, L=L + 30, kind="light"))
    beat(sid, 211, L, "light", "lightstart", "the sun clears the hill: light floods the slopes and the palace (30 f out_cubic from 'BUILT')", ch="sun")
    shot(sid, camera=cam(sid), light=light, actors={"island": A(f0, [hold(f0, "built_backlit")]), "young_king": A(f0, [hold(f0, "bow_standing_34R")], mouth=talk(sid, "young_king", f0, f1, 210, 214))},
         loops=[breath("young_king", L + 30, f1, 2.5, 110), loop("actor:young_king", "rot_add", L + 30, f1, 0.4, 110, why="the boat rocks")])
    note(sid, f0, "all", f"QUIET, THE REVEAL. OPEN with everything still but his mouth ('I built a new one.') until the light: no loops before {L + 30} (the freeze before the biggest beat); push 1.00 -> 1.06")
    note(sid, L, "light", f"'BUILT' (S {S(211)}): `sun` 0 -> 1 {L}-{L + 30} (out_cubic: 10 % on the first frame); breath and the boat's rock start after it")

def s47():
    sid = "47"; f0, f1 = fr(sid); L = B(220)
    d("bow_lookback_34", "young_king", "12's camera: the young king in the bow facing us, head turned 3/4 to the island, smiling", cm("young_king", "calm", "warm", yaw=35, pitch=-10))
    a, b = d("built", "island", "the built island: farms and homes in the sun"), d("birds_smoke", "island", "same, birds lifted off the orchard and a chimney puff (`birds` 0..1 = the flight, `puff` 0..1)")
    il = [hold(f0, a, b=b), K(f0, birds=0.0, puff=0.0), K(L, ease="step", drawing=b, drawing_b=b, blend=0.0)] + chan(sid, "island", "birds", L, f1 + 20, 0.0, 1.0, "linear", "birds lift off and fly") + chan(sid, "island", "puff", L, L + 16, 0.0, 1.0, "out_cubic", "a chimney puffs")
    SWAPS.append(dict(sid=sid, actor="island", b=b, L=L, start=L, end=L + 16))
    beat(sid, 220, L, "island", "swap", "birds lift off the orchard; a chimney puffs (no overshoot)", target=b)
    shot(sid, camera=cam(sid), actors={"young_king": A(f0, [hold(f0, "bow_lookback_34")], mouth=talk(sid, "young_king", f0, f1, 215, 220)), "island": A(f0, il)},
         loops=[loop("actor:young_king", "dy", f0, f1, 2.5, 110, why="the boat bobs as in 12"), loop("actor:young_king", "rot_add", f0, f1, 0.6, 110, phase=1.2, why="as in 12")])
    note(sid, f0, "all", "QUIET. 12's camera and 12's bob (2.5 px + 0.6 deg, 110 f); his mouth on 'That island isn't a jungle anymore.'; push 1.00 -> 1.04")
    note(sid, L, "island", f"'any-MORE' (S {S(220)}, hedged): birds lift {L}-cut (linear), chimney puff {L}-{L + 16}")

def s48():
    sid = "48"; f0, f1 = fr(sid); L = B(224)
    fa, fb = d("field_wave_up", "farmer", "a farmer on the terraces waving up, hand left", cm("farmer", "wave", "cheer", pitch=40, full=True)), d("field_wave_up_b", "farmer", "same, hand right", cm("farmer", "wave", "cheer", pitch=40, full=True, hands_dx=40))
    ha, hb = d("row", "homes", "a row of new homes, doors shut"), d("door_open_wave", "homes", "same, one door open, a woman stepping out waving", cm("crowd_b", "wave", "cheer", pitch=40, full=True))
    ks, lp = oscrun("farmer", "blend", f0, f1, 0.0, 1.0, 36, "the wave")
    hm = [hold(f0, ha)] + tw(sid, "homes", L, ha, hb, n=10, why="'HOMES': a door opens, a woman steps out waving")
    beat(sid, 224, L, "homes", "tween", "a door opens and a woman steps out waving (10 f)", target=hb)
    shot(sid, camera=cam(sid), actors={"farmer": A(f0, [hold(f0, fa, b=fb)] + ks), "homes": A(f0, hm)}, loops=[lp, loop("bg:smoke", "rise", f0, f1, 1.0, 90)])
    note(sid, f0, "all", "QUIET. OPEN on the farmer waving (36 f), chimney smoke; soft pull 1.03 -> 1.00")
    note(sid, L - 10, "homes", f"'HOMES' (S {S(224)}): the door {L - 10}-{L}; hold {f1 - L} f")

def s49():
    sid = "49"; f0, f1 = fr(sid); L = B(227)
    a = d("waiting_row", "people", "low on the beach: the people he sent (builder, farmer, worker, mason, a child), waiting, faces in the sunrise; parts p1..p5 = each person", cm("builder", "idle", "smile", pitch=-10))
    b = d("wave_up", "people", "same, every arm up waving", cm("builder", "cheer", "cheer", pitch=-10))
    pp = [hold(f0, a, part="p%d" % k) for k in range(1, 6)]
    for k in range(1, 6):
        pp += tw(sid, "people", L + 2 * (k - 1), a, b, n=12, part="p%d" % k, why="arms up" if k == 1 else None)
    beat(sid, 227, L, "people", "tween", "every arm goes up waving (12 f each, staggered 2 f; the first lands on 'WAIT-ing')", part="p1", target=b)
    shot(sid, camera=cam(sid), actors={"people": A(f0, pp)}, loops=[breath("people", f0, f1, 2.0, 110), loop("actor:people", "wave", L + 20, f1, 1.0, 36, why="the arms wave (36 f)")])
    note(sid, f0, "people", "QUIET. OPEN on the row waiting, breathing; soft push 1.00 -> 1.04")
    note(sid, L - 12, "people", f"'WAIT-ing' (S {S(227)}): arms up p1..p5 {L - 12}-{L + 8} (12 f each, 2 f apart), the wave loop from {L + 20}")

def s50():
    sid = "50"; f0, f1 = fr(sid)
    d("row_far_end", "portraits", "the gallery from the far end: the row of sobbing portraits in quiet morning light")
    shot(sid, camera=cam(sid), actors={"portraits": A(f0, [hold(f0, "row_far_end")])}, loops=[loop("bg:dust", "drift", f0, f1, 1.0, 150, why="dust in the window light")])
    note(sid, f0, "all", "QUIET. NO BEAT. Dust drift; soft push 1.00 -> 1.03")

def s51():
    sid = "51"; f0, f1 = fr(sid)
    d("step_greet_34R", "young_king", "at the jetty: the young king stepping off, both ball hands held by the builder", cm("young_king", "NEW:hands_held", "warm", yaw=30))
    d("take_hands_34L", "builder", "the builder taking both his hands, beaming", cm("builder", "NEW:hands_held", "cheer", yaw=-30))
    shot(sid, camera=cam(sid), actors={"young_king": A(f0, [hold(f0, "step_greet_34R")], mouth=talk(sid, "young_king", f0, f1, 236, 239)), "builder": A(f0, [hold(f0, "take_hands_34L")])},
         loops=[loop("actor:young_king", "hands.dy", f0, f1, 3.0, 20, why="the handshake, 3 px"), loop("actor:builder", "hands.dy", f0, f1, 3.0, 20, why="the same handshake (in phase: contact)"),
                breath("young_king", f0, f1, 2.5, 110), breath("builder", f0, f1, 2.5, 100, phase=1.0)])
    note(sid, f0, "all", "QUIET. NO BEAT. The joined hands shake 3 px every 20 f (both actors, one phase); his mouth on 'I'll live well for'; soft pull 1.03 -> 1.00")

def s52():
    sid = "52"; f0, f1 = fr(sid); L = B(244)
    d("path_group", "walkers", "wide true scale: the young king and his people walking up the path to the new palace (`walk` 0..1 = progress up the path; the young king's mouth = `mouth`, head 40 px: draw it if it reads)")
    d("built", "island", "the built island hill")
    light = [dict(f=f0, bright=0.0), dict(f=L, bright=0.0), dict(f=L + 24, ease="out_cubic", bright=1.0, why="'LIFE': the sun clears a cloud")]
    MOVES.append(dict(sid=sid, actor="light", ch="bright", start=L, L=L + 24, kind="light"))
    beat(sid, 244, L, "light", "lightstart", "the sun clears a cloud: the hill brightens (24 f out_cubic)", ch="bright")
    shot(sid, camera=cam(sid), light=light, actors={"walkers": A(f0, [hold(f0, "path_group"), K(f0, walk=0.0), K(f1 + 20, ease="linear", walk=1.0)], mouth=talk(sid, "young_king", f0, f1, 240, 244)), "island": A(f0, [hold(f0, "built")])},
         loops=[loop("actor:walkers", "dy", f0, f1, 1.5, 15, why="step bob")])
    note(sid, f0, "all", "QUIET. The group walks up the path (`walk` linear, bob 1.5 px every 15 f); push 1.00 -> 1.04")
    note(sid, L, "light", f"'LIFE' (S {S(244)}): `bright` 0 -> 1 {L}-{L + 24}")

# ====================================================================== THE MORAL 53-59 (C; 56 A), quiet
def s53():
    sid = "53"; f0, f1 = fr(sid)
    d("window_34R", "modern", "a young man today at a window, slate-blue hoodie, city sunrise, 3/4 right", cm("NEW:modern", "calm", "calm", yaw=30))
    shot(sid, camera=cam(sid), actors={"modern": A(f0, [hold(f0, "window_34R")])}, loops=[breath("modern", f0, f1, 2.5, 120)])
    note(sid, f0, "modern", "QUIET. NO BEAT. Breathing, one blink; soft push 1.00 -> 1.03")

def s54():
    sid = "54"; f0, f1 = fr(sid); L = B(250)
    d("stand_full_34L", "modern", "full figure from low, standing at the window, 3/4 left", cm("NEW:modern", "idle", "calm", yaw=-30, pitch=-12, full=True))
    sp = d("spring_stride", "modern", "NEW FULL DRAWING: springing off toward the door in a long stride, bag on his shoulder", cm("NEW:modern", "NEW:stride_bag", "determined", yaw=-40, pitch=-12, full=True))
    md = [hold(f0, "stand_full_34L")] + swap(sid, "modern", L, sp, settle=6.0, sn=8, sease="out_cubic", why="'EN-ergy': the stride (new drawing)") + [K(L + 8, dx=0.0)] + chan(sid, "modern", "dx", L + 8, L + 38, 0.0, -70.0, "out_cubic", "the stride carries on toward the door")
    beat(sid, 250, L, "modern", "swap", "new drawing: he springs toward the door (6 px settle, out_cubic, no overshoot)", target=sp)
    shot(sid, camera=cam(sid), actors={"modern": A(f0, md)}, loops=[breath("modern", f0, L - 10, 2.5, 110)])
    note(sid, f0, "modern", "QUIET. OPEN standing, breathing; soft pull 1.03 -> 1.00")
    note(sid, L, "modern", f"'EN-ergy' (S {S(250)}): 1-frame swap to the stride on {L}, rises 6 px into place over 8 f, then carries 70 px toward the door {L + 8}-{L + 38}")

def s55():
    sid = "55"; f0, f1 = fr(sid)
    d("desk_lean_back_up", "modern", "high over his desk at dusk, leaning back, looking up, work done", cm("NEW:modern", "NEW:lean_back", "calm", pitch=40, look=(0, -1)))
    shot(sid, camera=cam(sid), actors={"modern": A(f0, [hold(f0, "desk_lean_back_up")])}, loops=[breath("modern", f0, f1, 3.0, 120)])
    note(sid, f0, "modern", "QUIET. NO BEAT. A slow deep breath 3 px; soft push 1.00 -> 1.03")

def s56():
    sid = "56"; f0, f1 = fr(sid); L = B(260)
    d("throne_34R", "modern", "the modern young man seated on the throne in his hoodie (C's model, A composes; full figure, small)", cm("NEW:modern", "throne", "calm", yaw=20, pitch=10, full=True))
    d("stand_kind", "timekeeper", "the timekeeper beside the glass, kind", cm("timekeeper", "keep", "kind", yaw=20, pitch=10, full=True))
    d("full_running", "glass", "the glass full and running (his year)")
    light = [dict(f=f0, shaft=0.0), dict(f=L - 24, shaft=0.0), dict(f=L, ease="in_out_cubic", shaft=1.0, why="'THRONE': the shaft settles on the throne")]
    MOVES.append(dict(sid=sid, actor="light", ch="shaft", start=L - 24, L=L, kind="light"))
    g = [hold(f0, "full_running"), K(f0, flow=1)] + glass_drift(sid, f0, f1, 1.0)
    beat(sid, 260, L, "light", "light", "the light shaft settles on the throne (24 f in_out, arriving on 'THRONE')", ch="shaft", v=1.0)
    shot(sid, camera=cam(sid), light=light, actors={"modern": A(f0, [hold(f0, "throne_34R")]), "timekeeper": A(f0, [hold(f0, "stand_kind")]), "glass": A(f0, g)},
         loops=[breath("modern", f0, f1, 2.5, 110), breath("timekeeper", f0, f1, 2.0, 120, phase=1.0), loop("bg:sand", "thread", f0, f1, 1.0, 8, kind="saw", why="the sand thread")])
    note(sid, f0, "all", "LOCKED CAMERA, SINCERE. The glass full and running (sand 1.0 -> 0.985); both breathe")
    note(sid, L - 24, "light", f"'THRONE' (S {S(260)}): `shaft` 0 -> 1 {L - 24}-{L} (in_out)")

def s57():
    sid = "57"; f0, f1 = fr(sid); L = B(267)
    a = d("balcony_34L", "modern", "on the balcony at golden hour, 3/4 left, the lit palace doors behind", cm("NEW:modern", "calm", "calm", yaw=-30))
    b = d("turn_to_doors", "modern", "same, head and shoulders half turned (25 deg) toward the doors", cm("NEW:modern", "calm", "thoughtful", yaw=-55, look=(-1, 0)))
    d("inside_small", "party", "the party small inside the doors (`bob` loop)")
    md = [hold(f0, a)] + tw(sid, "modern", L, a, b, n=12, kind="eyes", why="'PAL-ace': half turns to the doors (eyes lead)")
    beat(sid, 267, L, "modern", "tween", "he half turns toward the doors (12 f, eyes lead, no overshoot)", target=b)
    shot(sid, camera=cam(sid), actors={"modern": A(f0, md), "party": A(f0, [hold(f0, "inside_small"), K(f0, bob=0.0)])},
         loops=[breath("modern", f0, f1, 2.5, 110), loop("actor:party", "bob", f0, f1, 1.0, 24, why="the party bobs inside")])
    note(sid, f0, "all", "QUIET. OPEN at the threshold, breathing; the party bobs inside; soft push 1.00 -> 1.03")
    note(sid, L - 12, "modern", f"'PAL-ace' (S {S(267)}, hedged): half turn {L - 12}-{L}; hold {f1 - L} f")

def s58():
    sid = "58"; f0, f1 = fr(sid)
    wa, wb = d("carry_plank_34R", "modern", "wide on the island beach: he carries a plank on his shoulder among the builders, left foot forward (`dx` = travel)", cm("NEW:modern", "plank", "smile", yaw=30, full=True, legs="walk_a")), \
        d("carry_plank_34R_b", "modern", "same, right foot forward", cm("NEW:modern", "plank", "smile", yaw=30, full=True, legs="walk_b"))
    ba, bb = d("work", "builder", "a builder hammering, hammer up", cm("builder", "hammer", "work", full=True)), d("work_down", "builder", "same, hammer down", cm("builder", "hammer", "work", full=True, hammer="down"))
    ma, mb = d("work", "mason", "the mason with a plank", cm("mason", "plank", "work", full=True)), d("work_b", "mason", "same, plank set down a little", cm("mason", "plank", "work", full=True, hands_dy=12))
    md = [hold(f0, wa, b=wb, dx=0.0), K(f1 + 20, ease="linear", dx=80.0)]
    md[0]["blend"] = 0.5
    k1, l1 = oscrun("builder", "blend", f0, f1, 0.0, 1.0, 24, "hammer 24 f")
    k2, l2 = oscrun("mason", "blend", f0, f1, 0.0, 1.0, 48, "the plank 48 f")
    shot(sid, camera=cam(sid), actors={"modern": A(f0, md), "builder": A(f0, [hold(f0, ba, b=bb)] + k1), "mason": A(f0, [hold(f0, ma, b=mb)] + k2)},
         loops=[loop("actor:modern", "blend", f0, f1, 0.5, 30, phase=-math.pi / 2, why="two-drawing step, 15 f a step"), loop("actor:modern", "dy", f0, f1, 1.5, 15, phase=math.pi / 2, why="step bob"), l1, l2])
    note(sid, f0, "all", "QUIET. NO BEAT. He walks with the plank (dx 0 -> 80 linear, step every 15 f), the builders work (hammer 24 f, plank 48 f); soft push 1.00 -> 1.03")

def s59():
    sid = "59"; f0, f1 = fr(sid); L = B(275)
    a = d("work_plank_34L", "modern", "frame 1's camera: low over his ball hands setting a plank, 3/4 left, eyes down (`hands.dy` = the press)", cm("NEW:modern", "NEW:press_plank", "work", yaw=-30, pitch=12, look=(0, 1)))
    b = d("look_up_smile", "modern", "same hands, head up, looking up into the sunrise, smiling", cm("NEW:modern", "NEW:press_plank", "warm", yaw=-25, pitch=-10, look=(0.3, -1)))
    md = [hold(f0, a)] + tw(sid, "modern", L, a, b, n=12, kind="eyes", why="'LIVE': looks up into the sunrise and smiles (eyes lead)")
    beat(sid, 275, L, "modern", "tween", "he looks up into the sunrise and smiles (12 f, eyes lead, no overshoot)", target=b)
    shot(sid, camera=cam(sid), actors={"modern": A(f0, md)}, loops=[zloop("actor:modern", "hands.dy", f0, L - 12, 3.0, 24, why="the hands press the plank 3 px"), breath("modern", f0, f1, 2.5, 110)])
    note(sid, f0, "modern", "QUIET, LAST FRAME. OPEN low over his hands pressing the plank (3 px, 24 f), breathing; push 1.00 -> 1.04 (as 1)")
    note(sid, L - 12, "modern", f"'LIVE' (S {S(275)}): looks up and smiles {L - 12}-{L}; hold {f1 - L} f to the card")

FUNCS = [globals()["s%d" % k] for k in range(1, 60)]
for fn in FUNCS: fn()
