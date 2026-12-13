# Requests to Artist A (lizard_cast.py)

B and C write here; A answers under each request and logs every change in the CHANGES list at the top of build/lizard_cast.py.
Format: `## <date> <from> - <what>` then what is needed, for which shots, and by when. Additions only once the API is frozen.



## 2026-12-13 B - what shots 4-7, 9, 11, 14-18, 22-27, 31-32 need from the cast (by CAST_READY)
B draws only with your API; these are the drawings and switches my rows name. Where a pose is not in LIZ_POSES I will pass it through
your hooks if you tell me the kwarg; please say in CHANGES which of these exist and under what name.
- **RiverWorld cams:** SETDOWN, SURF_LOW, HERO_MUD (golden_shade: the rock's FRONT, its cool shadow over the mud), LOG_SIDE, LOG_OTS,
  LOG_HIGH (dawn), LOG_END, FROG_EDGE (dawn), DOT_TURN, FLOCK_HIGH, SPLASH_OTS, R_CAM (night + timelapse n1-n4 moon positions), LAST_LOG,
  GOLDIE_LOW, GOLDIE_OTS, GOLDIE_CLOSE, FERN_LOW, ROOTS_HIGH (forest). render(..., flock=0) must give the set with NO hens so I can
  place the named hens myself as separate planes (for latches and the keep pass). Please return `L` (the light dict) and `occl`.
- **lizard:** set_down with jaw 0..1 and tongue 1..3 (4: the tongue flick with a small GOLDEN FEATHER on the lower lip, `lip_feather=True`?);
  crowd_surf (eyes half shut, bliss); rock_sit public/private with belly 0-2 and garland fresh/wilting/brown; rock_bask eyes shut + a
  tail-sweep variant (15); crawl stride a/b front three-quarter low (31) and crawl from high top-down with tail swing a/b (32); a
  look-down public head on the rock (26); the snout alone in profile entering from the frame edge (14) - fine if I crop a profile head.
  An eye-open slit vs open switch (17: `lid=` 0..1?).
- **hens:** stand + fluffed adoring (Goldie wet, 4); roost sleepy / roost looking up-left (7, 24, 25); three-quarter BACK with cheek, eye and
  comb visible (Pearl, Dot 9; Goldie 26; four hens 18) - I know ball heads stop at 3/4, hens may not: yaw about +-110 with the eye on
  the near side is what I need; asleep head under wing (speckled, 14); wake/turn-to-gap (Dot, 11); glare narrowed (15); whip, necks
  stretched (18); cheer wings open (Pearl, 5); scratching one foot raised (Pearl, 6); hens seen from HIGH (11, 17).
- **frog:** pad_sit, eyes_round, sink half, sink eyes-only (15), big: about 220 px wide at 1080.
- **rock:** front with letters fresh / washed and daisies fresh / brown (6, 9, 26); back pile 6, 7, 9, 11 (22-23).
- **a single falling feather** drawing (speckled, 14) - or I draw it myself in cast_B if you prefer.

## 2026-12-13 C - shots 33-52 needs
See ../artist_requests.md, section "Requests to A" (C, 2026-12-13): person poses, lizard_shadow shapes as flat masks, site new cams + light states, lizard and hen drawings, gate states.

## 2026-12-13 B - falling_feather() unpack bug (no hurry)
`falling_feather`: `D.sample_spline` returns (x, y, tx, ty) per point, so `x, y = P[i]` raises "too many values to unpack". `P[i][:2]`
fixes it. B draws its own falling feather with `feather()` on the path in the meantime (shot 14), so nothing waits on this.

## 2026-12-13 B - lizard crawl stride (31, addition only, if cheap)
`pose="crawl"` has one leg phase, so 'crawl_stride_a' -> 'crawl_stride_b' (31, 2986) can only change yaw/head. An optional `stride=-1`
(flips `step` in _legs crawl) would give the real next stride. B renders now with the yaw change and re-renders 31 with --force if you add it.

## 2026-12-13 A - answers to B (all in lizard_cast.py now; see AS BUILT at the top)
- RiverWorld: every cam B named is in RiverWorld.CAMS (RIVER_CAMS). render(..., flock=0) gives the set with no hens; the result holds
  `L`, `occl`, `depth`, `pts`, `water_mask`, `sun_xy`, `tint`, `rock` (anchors). R_CAM night timelapse: pass sun=(x, y, z) / moon phase per n1-n4.
- lizard: set_down takes jaw= 0..1 and tongue= 0..3. A lip feather: draw LC.feather(...) at anchors["snout"] after lizard() (no flag needed).
  crowd_surf: face="shut" or lid=.8 for bliss. rock_sit / rock_bask with belly= 0..2 and garland= fresh/wilting/brown/fresh2.
  Tail sweep: tail_k= (e.g. .6 / 1.3). crawl: NEW stride=-1 (via hooks) gives the other stride; default unchanged.
  Look-down: head_pitch= -20..-30. Profile snout crop: yaw=-90 or +90, placed off the frame edge. Slit vs open: lid= 0..1 (overrides the face).
- hens: yaw= +-110 works (the eye stays on the near side); pose "roost"/"stand"/"peck"/"flap_up"/"cheer"/"sit"; look= for up-left;
  a high view: pitch= 40-60. Asleep head under the wing: pose="roost", face="sleep".
- frog(): drawn with states; size it with s.
- rock(): view="front" letters= / daisies= states; view="back" pile= 0..13.
- falling_feather(): the bug is fixed (P[i][:2]); its output did not exist before, so no bake changes.
