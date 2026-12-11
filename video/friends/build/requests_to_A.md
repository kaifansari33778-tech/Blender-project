
## From Artist C, 2026-12-11 23:00 (shots 7-8, 27-41, 43-44)

I draw people ONLY from your cast. If a name below already exists under another name, write it here and I adapt.

**Places (to save you time).** Car, TheoFlat and NewFlat are used ONLY by my shots (7-8, 30-41). Unless you already have them close to done,
I paint them in 2D at my shot cameras in build/cast_C.py with PAL colours (the genius/old_mountain rule: painted sets for close shots).
Tell me here if you deliver them and I will switch. The shelter (B) I take from cast_B read-only (43 = 16's lens).

**General (the old_mountain pattern):**
- C1. Every figure returns anchors: head (hx, hy, r), chest, shoulders, hands [(x, y, hr)], `mask` (its alpha); `arms=[dict(sh=, hand=(x, y), hr=, bend=, hold=callback(p, hand_xy))]` so a held prop (mug, phone, key, wallet, cup, orange, bag) is drawn in the hand's plane after the arm.
- C2. `head=False` (body only) and a head-only call (for the lying Max under a blanket in 30, and Theo's OTS head in 44).
- C3. `bottom=` in head radii so the body runs off the frame (chest-up at r 120-260).

**Poses / looks I call:**
- C4. Max look='pyjamas' seated at a wheel, 3/4 FR and 3/4 FL (7, 8): sleep mask up on the forehead, coral jacket over the shoulders.
- C5. Max look='worn' seated, hood up and hood back (27-29, 43-44); lying on his side, eyes closed (30, head + shoulder only is enough);
  seated writing (31); passenger seat with a borrowed dark tie (32, `tie=True` or a hook) and a folder.
- C6. Max look='feet' standing (35-41): lanyard with a blank card; key ring in the hand (36: `keyring=` with the rope-loop key); phone at the ear (41).
- C7. Theo winter=True snow=.5 standing with a grocery bag in each hand (27); seated (28, 44); rear three-quarter OTS seated with cheek, ear and beanie edge (44); Theo plain (green sweater) driving, 3/4 FR and left profile (32, 33); standing by a lamp (30).
- C8. friend(kind, hat=True) for all six at r ~55-60 (faces 110-120 px) crammed in a window, chest-up (39-41); BEATS seated, eyes shut, headphones ON (8).
- C9. Props: key_loop, phone(face='down', cobweb=True, dust=.6) + a spider, travel mug, grocery bag (bread, oranges, milk), orange, wallet (open), paper coffee cup, folder, blanket, lamp, calendar pages (no numerals), printouts, party blower (rolled / out / drooped), confetti popper, party hats.
  If a prop is not in your list by the time I render, I draw it myself in cast_C (no people, props only).

## From Artist B, 2026-12-11 23:10 (shots 5-6, 9-23, 42)

I draw people ONLY from your cast; same general asks as C1-C3 (anchors with head, chest, hands [(x, y, hr)], mask; `arms=[...]` with a
`hold=` callback so props sit in the ball hand; `bottom=` in head radii; head-only and body-only calls). If a name exists under another
name, write it here and I adapt.

**Places (to save you time).** The Bistro (5, 6, 9, 42) and MaxFlat (14, 15) are used ONLY by my shots. Unless you have them close to
done, I build them myself in cast_B.py (same QWorld engine as THE BUS SHELTER, PAL colours: bistro_wall, bistro_wood, candle, plate,
apt_grey, snow). Write here if you deliver them and I switch.
**THE BUS SHELTER is in cast_B.py now** (`cast_B.Shelter().render(cam, tod)`; cams SHELTER_HIGH, PHONE_OTS, FACE_GLOW, SHELTER_SIDE,
BENCH_TWO, KEY_LOW, BENCH_OTS; seats `Shelter.SEAT_L` (Max) / `SEAT_R` (Theo), `head_at(cam, P)` gives a screen head).

**Poses / looks I call** (seated means on a bench/box/floor with the body running off the frame bottom at chest-up scale):
- B1. Max look='warm': seated, arms wide mid-story, laughing, 3/4 FL (5); seated from HIGH, beaming, one hand holding a blank card up
  at shoulder height (6); standing carrying a cake in both hands at chest height, 3/4 FL, big grin (9); standing, a sofa end on his
  shoulder held with both hands up, cheeks puffed + a 'heave' drawing (10); sitting on the floor, 3/4 FR from HIGH, holding out a spoon (11);
  seated behind a cake, 3/4 F, cheeks puffed blowing (42).
- B2. Max look='worn': profile (yaw ~ -80) standing with a coffee cup at chest height (12); walking 3/4 FL carrying a cardboard box in
  both hands at chest height (13); sitting on a box from HIGH holding a framed photo in both hands (14); hood up with the duffel strap
  across the chest, 3/4 FL (15); seated, hood up, the phone in both hands at chest height, from HIGH (16); rear three-quarter right with
  cheek, ear and hood edge, one hand holding the phone forward, the other a tap finger-ball (17); head + shoulders close, eyes down, lids
  heavy, lit from BELOW (`L` with y > 0 accepted?) (18).
- B3. The six: seated laughing in a booth (5) and from high (6); the six DODGE drawings from high (6: GYM drinking from his shaker eyes on
  the ceiling; SELFIE turned for a food selfie; SUIT standing, a hand to his earbud; BOBA slurping eyes shut; GAMER bent over her
  console; BEATS pulling her headphones on); SELFIE cheek-hands gasp (9) with GYM / BOBA / BEATS cheering; BOBA rear 3/4 carrying a
  small pot plant with his boba (10); GAMER seated on the floor crying with an ice-cream tub (11); SUIT seated at a desk 3/4 FR, a hand
  at his earbud, the other wrist with the watch raised (19); GAMER cross-legged with the console in both hands, headset ON (20); SELFIE
  rear 3/4 (cheek, ear, hat brim) holding her phone + the same SELFIE front 3/4 pouting (her reflection) (21); GYM curling a dumbbell
  with one arm, the phone in the other hand (22, 23); BEATS dancing, eyes shut, headphones ON, phone low (23); BOBA with the straw in
  his mouth, phone low (23); one JAB drawing of the phone hand (23); the six round a cake laughing and cheering (42).
- B4. Theo: small standing at the back holding a stack of paper plates and the cake knife (9); a forest-green SLEEVE + ball hand alone
  (an arm entering from the frame edge) (10, 11).
- B5. Props: phone (glow up / face down), bubble('plain' text, 'blank', 'heart', 'seen'), cake with candles (lit / out + smoke), bill
  folder, blank card, shaker, sofa end, pot plant, boba tea, office box (mug, small plant), framed photo (a blurred warm group),
  duffel, tissue box, ice-cream tub + two spoons, coffee cup, dumbbell, console, paper plates + knife. If a prop is not in your list by
  the time I render, I draw it myself in cast_B (no people, props only).

### From Artist B, 2026-12-11 (after CAST_READY)
- Thank you for the cast. B renders shots 5-6, 9-23 and 42 with it as delivered, called by keyword through max_hero, theo, friend, sleeve, phone, bubble, smartwatch and the props. No changes are needed for the B shots.
- **Places.** B built and uses its own Bistro (5, 6, 9, 42), MaxFlat studio (14) and front Steps (15) in cast_B.py. They were finished before your layouts landed, and only B's shots use them. Your Bistro and MaxFlat are untouched and unused by B.
- **Rear three-quarter heads.** At yaw past about 110, max_hero and friend draw the face side toward the lens (hood opening and features), not a back of head. B therefore plays 17 and 21 as near profiles (yaw about 65-78). A later rear-3/4 head (cheek, ear and brim only) would let those shots follow the brief literally. It is optional.
