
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
