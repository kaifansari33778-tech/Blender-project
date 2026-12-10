"""frogs_cast.py - the shared cast and set of 'two_frogs' (UNLEARN). Artist A owns it; Artists B and C import it READ-ONLY
(ask A for changes). Look: the depthlight look of crab_pulls / genius_habits (warm ink, soft form + one core shadow, the source
BEHIND, rim, glow, haze, one fixed grade baked per shot). The helper block (Cam, form_m, form_alb, Keeper, put, light_pass,
grade_fixed, cloud2 ...) is COPIED from video/genius_habits/build/genius_cast.py.

API IN BRIEF
  Frogs are REAL frogs: a 3D model ray-cast per pixel through any Cam (crouched on four legs, folded back legs, webbed toes with
  round pads, a tympanum behind each eye, a vocal sac, no hands), with cartoon faces (gold eyes with horizontal pupils and real
  3D lids, brows, mouth). Redraw for each camera; never tilt or warp a finished sprite.

  fr = Frog(kind, pose="sit", head=(yaw, pitch, roll), face=FACE("shout", look=(0, -.8)), sac=.55, sac_empty=False,
            joints={"L": dict(knee=(..)), "armR": dict(wr=(..))}, paddle=0..1, mud=0..1, seed=0)
      kind   'frog2' (hero: leaf green, orange webbed toes, brown mask stripe over the tympanum), 'frog1' (olive-grey, heavy lids),
             'c1' bullfrog, 'c2' red-eyed tree frog, 'c3' glass frog, 'c4' dart frog, 'c5' toad (eyes shut), 'c6' froglet (tail stump)
      pose   'sit' (crouch, front up), 'flat' (belly flat, legs splayed: dazed), 'lounge' (C1 belly-flat, legs tucked), 'lockin'
             (low coiled crouch), 'leap' (stretched, hind legs straight back), 'splat' (spread-eagled: on a wall / belly up via M),
             'lifted' (dangling under a balloon sac; paddle 0..1 swaps the leg phase)
      head   degrees: yaw + turns the face to ITS left, pitch + = chin down, roll
      face   FACE(name, **overrides): names in FACES (calm hopeful bright smile warm dazed sleepy blank curious down wide gasp shout
             scream furious straining bored speak eager pity pity_blink weary exhale unmoved hope_look deflated cheer cheer_wide
             watch calm_up lockin closed); keys lid (None = species), tilt (lid tilt, + angry), brow, brow_dy, mouth
             ('line' 'smile' 'frown' 'wavy' 'open' 'o'), open 0..1, corners -1..1, look (x, y) (-1..1, y + = up), blink=True
      sac    0 none, .55 shout, 1.0 balloon (= head size), 1.9 bigger than the body; sac_empty=True: C1's limp bag
  pl, info = frog_plane(fr, cam, M=place(origin, heading, pitch, roll, scale), Lw=sun_dir(sun), fill=(0, .25, 1), fill_k=.75,
                        rim="#ffd890", rim_k=1, glow=(colour, k), tint=(colour, k), sat=1)
      paints one frog on a fresh Plane (species scale applied); info: box, hpx (head radius px), eyes, head, mouth, sac (x, y, r)
  fr.paint(pl, cam, M, ...)  the same onto an existing Plane (M scale is NOT multiplied by the species scale there)
  frog_cam(view_yaw, view_pitch, cx, cy, px_per_unit, anchor=(0, 1.4, .3))  a camera on a frog at the origin: yaw 0 = its face,
      +90 its left side (profile facing screen LEFT), -90 profile facing RIGHT; pitch + from above, - from below. NEVER |yaw| > 120.
  place(origin, heading, pitch, roll, scale)  M for a frog in the world (heading 0 = facing +z; pitch + = nose down)

  THE PIT (one layout, world units = frog units): PIT_R = 10, PIT_D = 46; the rim circle at y 0, the mud at y -46.
      WEST = world -x = the sun's side; the crowd sits on the WEST rim (CROWD_ORDER c3 c5 c1(+c2) c4 c6, left to right seen from
      the pit; crowd_phi(i) gives the rim angle; 180 = due west).
  pit = Pit();  r = pit.render(cam, sun=12, h=H, w=W, oy=0)   per-pixel ray cast: r["img"] (h, w, 3 float, unlit by the light pass),
      masks sky / forest / ground / wall / floor, depth, P (world points), pal (the sky palette of that sun height)
  pit.lip(pl, cam, sun)          the rim's moss lip, grass blades and back-lit tips along the circle
  pit.rim_pt(phi, r_off, y), pit.rim_curve(cam, ...), pit.crowd_spot(phi, r_off, lean, scale, turn) -> M facing the centre
  sun_dir(sun_deg) world vector to the sun (west); sky_pal(sun) the sky colours by the story clock (gold at 14, red at <= 4)

  BAKING (optional, used by shots_A): Shot(keeper, n, bg_fn, layers, L, ref, median) + frame(c, st, S, items) as in genius_habits,
      with finish(): the light pass + ONE fixed grade per shot (black point <= .05, gamma .45-2.6) + the frogs' saturation restored
      inside their outlines (sat_mask).
No grain anywhere."""
