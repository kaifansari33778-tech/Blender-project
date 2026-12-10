# crow_resentment: motion notes for the Choreographer (from the Director)

Director, 2026-12-09, written by `work/director_shotlist_full.py` from `shotlist_full.json`. You write `beats_full.json` (read by `build/timeline.py`, format: video/musashi/beats_spec.md section M; model: video/genius_habits/beats_full.json) and your own motion notes for the Artists. Global frames at 60 fps; voice v1 locked (4979 frames, end card from 4804).

## Rules for this video

- Jokes land 1 frame after the stressed word (lead rule); exceptions are listed per beat (the 15 f window or a late vowel).
- THE LOCK-ON (L0-L4 and G12): a 2 f drawing swap (neutral -> head tilted 70-90 degrees, one eye to the target, body sleeked 15 % thinner), the crest (or for the holder the shoulders) rises over 4 f after it, then 30-40 f dead still; the reset (only where the shot gives room) is a slow 14 f. L1 (7) is stepped: 2 f snaps every 8 f, no in-betweens. L5 (29) is NOT a snap: it eases in over 20 f and trembles. G12 (48-49) copies the crow's timing exactly and never resets.
- agents/REFERENCE_MOTION_RULES.md: pose, head and face changes are 1-2 frame drawing swaps with a small overshoot and a 4-8 f settle; glances 10-12 f eased with the eyes leading the head by 3 f; edge entrances eased 10-14 f.
- Big changes are new drawings on cuts (11 the inside-out umbrella, 12 the recoil, 13 the landing, 26 the thin crow, 32 the body, 46 the person on the fence); never bend a drawing into another. The death is the cut at f2990.
- Hard cuts only. No whips, spins, shakes or freezes (the end card is the only held frame). The fastest camera is the push in 24 on the lock-on (1.0 -> 1.08).
- Camera: slow push or pull about 3-4 % over the shot, direction alternating; locked in 2 (deadpan), 11 (slam), 15 and 41 (time-lapses), 22-24 at the cut (rule of three), 33 (stillness).
- Nothing starts in the first 15 f after a cut or the last 24 f before the next; hold each joke 20 f+ still after it lands.
- Time-lapses (15, 41): the light is keyed, the figure is pixel-identical (no breathing) - that is the read.
- Quiet zone 2402-4611: no bounce, no pop, no snap; breathing, slow blinks, falling snow, light. The crow's shiver (28) is a 2-drawing cycle on twos, not a camera shake. Nothing moves on the body (32-34) but snow.
- The 1.2 s beat after 'revenge.' (2290-2402): all action in 25 ends by f2360; hold still.
- Source tags: slide in from the left edge 10 f eased on the listed word; screen-fixed and carried across the cuts without a new entrance; off on the cut that ends the claim (no exit move).

## The beats and frames, shot by shot

Every beat below is already anchored to its word in words.json (index i) and placed at word frame + offset; joke beats are +1 (the lead's rule). Window per shot: no beat in the first 15 f after the cut or the last 24 f before the next cut (the generator checks it). `set` = the drawing the Artist swaps to on that beat; you own the frames either side (wind-up, overshoot, settle).

### Shot 1  f0-78 (1.32 s)  LOW THREE-QUARTER from the lawn: the boy mid-throw, big; the crow small and calm on its post behind

- Words: "A boy threw a stone"
- Camera: slow push 1.00 -> 1.04 about [500, 640] (push along the throw line toward the crow)
- Actors at the cut: boy = `throw_windup_34L` (arm cocked, stone in the ball hand); crow = `post_calm_34` (still, smooth); stone = `in_hand`
- **f49** (i5 'stone' f48 +1) [swap] the THROW: swap to the follow-through (arm forward and down, body twisted, cap bobble flying), the stone a grey streak leaving toward the crow (6 f smear, then out of frame left of the crow)  -> set boy=`throw_follow`, stone=`flying_smear`
- Notes: The throw is a 2-drawing swap on 'stone' (+1) with a 6 f settle; the stone smear crosses 5 f. The crow does not move one feather in this shot.


### Shot 2  f79-158 (1.33 s)  CLOSE THREE-QUARTER at the post top: the stone whips past its head and it does not blink

- Words: "at a crow. It"
- Camera: locked 1.00 -> 1.00 about [560, 600] (locked for the deadpan (one of the locked shots))
- Actors at the cut: crow = `post_close_34L` (sleek, calm); stone = `off_left`
- **f95** (i8 'crow.' f94 +1) [move] the stone crosses past its crown in 5 f (smear), gone; the crow does NOT move; 20 f later one slow lid-blink (deadpan)  -> set stone=`smear_past`
- Notes: No breathing on the crow during the 5 smear frames (Memer 4.2); the blink 20 f after: 3 f down, 3 f up.


### Shot 3  f159-292 (2.23 s)  HIGH OVER THE CROW'S SHOULDER: down to the stone in the grass, then across the yard to the boy: the first LOCK-ON

- Words: "missed, but the crow never"
- Camera: slow tilt up 1.04 -> 1.00 about [480, 760] (ease back and up from the stone to the boy)
- Actors at the cut: crow = `ots_high_neutral` (head turned toward the throw); boy = `far_arm_up` (arm still up after the throw); stone = `landing` (lands in the grass on the cut)
- **f174** (i10 'missed,' f159 +15) [turn] the head turns down to the stone (3 drawings on twos: 0, 30, 60 degrees)  -> set crow=`look_down_stone`
- **f224** (i11 'but' f223 +1) [snap] LOCK-ON L0: the head snaps up onto the boy, tilt 80 degrees, ONE eye, crest up, body sleeks (2 f swap, 4 f settle); far away, the boy's smile drains  -> set crow=`lockon_ots_high`, boy=`far_smile_drain`
- **f264** (i14 'never' f263 +1) [tag] source tag 'Marzluff et al., 2010' slides in from the left (10 f)
- Overlay `tag_marzluff` (source_tag 'Marzluff et al., 2010'): in at f264, slide from the left edge 10 f, eased
- Notes: Head turn on twos; the lock-on snap is the video's signature: 2 f swap, crest rises over 4 f after it, then hold dead still 30-40 f.


### Shot 4  f293-379 (1.45 s)  EXTREME CLOSE PROFILE on the eye: the boy's face reflected in it; the third eyelid shutters

- Words: "forgot."
- Camera: push 1.00 -> 1.08 about [520, 760] (a 30 f eased push into the eye from the cut (villain-origin), then hold)
- Actors at the cut: crow = `eye_ecu_profile_glare` (the boy reflected)
- **f309** (i15 'forgot.' f293 +16) [swap] the membrane sweeps across (4 f) and back (4 f), like a shutter; after it the reflection is still there, sharper  -> set crow=`membrane_sweep`
- Overlay `tag_marzluff` (source_tag 'Marzluff et al., 2010'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Push eased 30 f from the cut; the sweep is 8 f total, front to back and back; hold still to the cut.


### Shot 5  f380-453 (1.23 s)  THE STAKE-OUT CAMERA (first use): behind-left of the crow on its post, slightly high, the green door and window beyond

- Words: "From that day on, it"
- Camera: slow push 1.00 -> 1.03 about [520, 700] (push toward the door)
- Actors at the cut: crow = `stakeout_perched` (upright, head toward the door); door = `shut`
- **f421** (i19 'on,' f420 +1) [swap] the crow shuffles into the STAKE-OUT HUNCH (shoulders up, head low, leaning forward) and its head turns to the door  -> set crow=`stakeout_hunch`
- Notes: The hunch is a swap with a 6 f settle; the head turn trails the body by 3 f.


### Shot 6  f454-578 (2.08 s)  LOW AT THE RAIL: the feet huge, a fat worm crossing the toes, the head far up glaring off-frame

- Words: "stopped looking for food."
- Camera: slow pull 1.03 -> 1.00 about [540, 760] (pull back a touch so the head stays in)
- Actors at the cut: crow = `feet_low_glare` (head never moves); worm = `worm_crawl` (crawling over the toes from the cut)
- **f514** (i24 'food.' f513 +1) [swap] the worm stops on the toe and lifts its front end as if looking up at the crow (the crow does not move)  -> set worm=`worm_lookup`
- **f549** (i24 'food.' f513 +36) [move] the worm gives up and crawls off the far side (14 f)  -> set worm=`worm_leave`
- Notes: Worm crawl on twos; the crow's only motion is breathing and wind in its feathers (Memer 4.2).


### Shot 7  f579-702 (2.07 s)  OVER THE CROW'S SHOULDER into the yard: the head tracks the boy in hard camera steps

- Words: "It did only one thing."
- Camera: slow drift right 1.00 -> 1.02 about [560, 720] (drift with the boy)
- Actors at the cut: crow = `ots_lockon_left` (lock-on, stepping); boy = `dribble_34R` (kicking the ball across)
- **f619** (i28 'one' f618 +1) [cycle] LOCK-ON L1: the head starts tracking the boy in hard steps (2 f snap every 8 f, no in-betweens)  -> set crow=`lockon_step_track`
- **f645** (i29 'thing.' f644 +1) [swap] the boy stops; the head stops dead on the same frame  -> set boy=`stop_ball`, crow=`lockon_hold`
- Notes: The steps are true 2 f snaps then dead stops, 8 f apart (Memer 4.2); the boy's dribble on twos.


### Shot 8  f703-811 (1.82 s)  THE CROW'S VIEW, HIGH: the boy with the ball slowly turns to look up at it

- Words: "It watched the boy."
- Camera: slow push 1.00 -> 1.03 about [560, 720] (creep in on his face)
- Actors at the cut: boy = `lawn_rear34R_ball` (unaware at the cut); crow_edge = `beak_corner`
- **f749** (i33 'boy.' f748 +1) [turn] the boy turns slowly (3 drawings on twos) and looks straight up at the crow; ball hands draw in  -> set boy=`look_up_uneasy`
- Notes: The turn is 3 drawings on twos, eyes lead the head by 3 f; then hold still 20 f+.


### Shot 9  f812-900 (1.48 s)  FULL FIGURE FROM THE PATH: the boy creeps out of the door under an umbrella held low like a shield

- Words: "Every time he stepped outside,"
- Camera: slow push 1.00 -> 1.03 about [560, 820] (push toward his eyes)
- Actors at the cut: boy = `umbrella_tiptoe_34R` (tiptoe, peering left); door = `open`
- **f869** (i38 'outside,' f868 +1) [glance] eyes dart left, then right (10 f each), umbrella twitches with them  -> set boy=`umbrella_peer_R`
- Notes: Tiptoe walk on twos, 2 steps; the eye dart eased 10 f.


### Shot 10  f901-1024 (2.07 s)  WORM'S-EYE FROM THE STEP up past the umbrella dome: the crow drops out of the sky

- Words: "the crow dove from the sky and"
- Camera: push 1.00 -> 1.06 about [540, 700] (push up into the dive)
- Actors at the cut: crow = `dive_tucked_small` (entering from the top); umbrella = `rim_from_below`
- **f944** (i41 'dove' f943 +1) [cycle] the DIVE: 3 drawings on twos (tucked, wings back, wings flaring) as it drops and grows  -> set crow=`dive_cycle`
- **f991** (i44 'sky' f990 +1) [swap] wings flare wide at the bottom of the dive, beak wide open (the scold)  -> set crow=`dive_flare_scold`
- Notes: Dive cycle on twos; the flare is a swap with a 4 f settle; no shake.


### Shot 11  f1025-1107 (1.38 s)  HIGH ON THE STEP: the umbrella turned inside out, the red cap flying, the boy bolting back in

- Words: "attacked."
- Camera: locked 1.00 -> 1.00 about [560, 760] (locked: the slam and the spinning cap carry it)
- Actors at the cut: boy = `shock_O_inside_out` (umbrella inside out, hands up); cap = `flying` (tugged by the bobble); crow = `tail_exit`; door = `open`
- **f1070** (i46 'attacked.' f1025 +45) [swap] he bolts inside (2 sprint drawings) and the door SLAMS (2 f); the cap lands on the step and spins to rest (3 small bounces)  -> set boy=`gone_in`, door=`slammed`, cap=`spin_on_step`
- Notes: Umbrella flip = 2 drawings; cap arc eased 20 f then spin with 3 bounces; the slam lands by f1080 so the spin settles in the P4 pause.


### Shot 12  f1108-1221 (1.90 s)  INSIDE, OVER THE BOY'S SHOULDER to the curtain gap: the crow's lock-on eye is RIGHT THERE

- Words: "When the boy hid inside,"
- Camera: slow push 1.00 -> 1.04 about [620, 700] (push into the gap)
- Actors at the cut: boy = `wall_breath_rear34` (back to the wall); eye = `curtain_closed`
- **f1146** (i51 'inside,' f1145 +1) [swap] the curtain is hooked aside: the crow's lock-on eye is right there behind the glass  -> set boy=`peek_gap`, eye=`eye_in_gap`
- **f1185** (i51 'inside,' f1145 +40) [swap] RECOIL: he snaps flat against the wall, and the curtain snaps shut (2 f)  -> set boy=`recoil_flat`, eye=`curtain_shut`
- Notes: Peek eased 12 f; the recoil is a swap with a 6 f settle; hold 20 f.


### Shot 13  f1222-1344 (2.05 s)  THE STAKE-OUT CAMERA (second use): back on the post; the handle turns

- Words: "the crow sat on the fence"
- Camera: slow pull 1.03 -> 1.00 about [520, 700] (pull back (alternates with 5's push))
- Actors at the cut: crow = `stakeout_landing` (landing on the post); door = `shut`
- **f1250** (i54 'sat' f1249 +1) [swap] the crow folds its wings and settles into the stake-out hunch  -> set crow=`stakeout_hunch`
- **f1283** (i57 'fence' f1282 +1) [snap] the door handle turns; LOCK-ON L2 snap, crest up, body sleeks thin  -> set door=`handle_down`, crow=`stakeout_lockon`
- Notes: Landing drawing on the cut, settle swap at 'sat'+1; lock-on 2 f snap, crest over 4 f, hold.


### Shot 14  f1345-1425 (1.35 s)  CLOSE ON THE DOORSTEP past the crow's locked-on head: an empty milk bottle

- Words: "and waited."
- Camera: slow push 1.00 -> 1.03 about [600, 820] (push toward the bottle)
- Actors at the cut: crow = `lockon_head_edge` (crest up); door = `shut`; hand = `none`
- **f1360** (i59 'waited.' f1352 +8) [swap] the door opens a crack; the ball hand sets the empty milk bottle down, withdraws; the door shuts (one action, 30 f)  -> set door=`crack_bottle`, hand=`bottle_set`
- Notes: Door crack and hand eased 10 f each; the crow does not move; the crest lowers only in 15.


### Shot 15  f1426-1537 (1.87 s)  THE STAKE-OUT CAMERA (third use), the TIME-LAPSE: days and nights swing over a crow that does not move

- Words: "Days passed like that,"
- Camera: locked 1.00 -> 1.00 about [540, 760] (locked: a time-lapse)
- Actors at the cut: crow = `stakeout_hunch_frozen` (identical every frame); snail = `snail_on_post` (climbing)
- **f1453** (i61 'passed' f1452 +1) [light] the light starts to cycle: day, night, day (3 cycles in 60 f, the window warm in each night)
- **f1491** (i63 'that,' f1490 +1) [move] the snail reaches the tail and crosses it (on twos, 30 f)  -> set snail=`snail_on_tail`
- Notes: Keep the crow pixel-identical (no breathing): that is the joke. The light cycle is keyed light, not cuts.


### Shot 16  f1538-1609 (1.20 s)  PROFILE ON THE POST, leaves raining: a leaf taps the door and the crow locks on, shedding a leaf from its head

- Words: "then weeks,"
- Camera: slow drift right 1.00 -> 1.03 about [600, 700] (drift toward the door)
- Actors at the cut: crow = `profile_leaves_frozen` (leaves on its back and crown); leaf = `on_crown`
- **f1553** (i65 'weeks,' f1546 +7) [snap] LOCK-ON L3: a dry leaf taps the door; the head snaps to 80 degrees and the crown leaf slides off (eased 12 f)  -> set crow=`profile_lockon_leaves`, leaf=`slide_off`
- Notes: Lock-on 2 f snap; the leaf slides off eased 12 f; leaves fall in 2 layers (near fast, far slow).


### Shot 17  f1610-1704 (1.58 s)  HIGH OVER THE YARD: the first snow falls and the stone at the post foot disappears

- Words: "then winter came."
- Camera: slow pull 1.03 -> 1.00 about [480, 860] (pull up and back)
- Actors at the cut: crow = `high_34_hunch` (head to the door); stone = `in_grass`
- **f1645** (i68 'came.' f1644 +1) [dissolve] the snow has covered the stone (its last edge fills in over 20 f); the crow's snow cap stands  -> set stone=`under_snow`, crow=`snowcap_small`
- Notes: Snow in 3 layers; the yard whitens over 40 f from the cut; no camera shake.


### Shot 18  f1705-1825 (2.02 s)  TWO BIRDS ON THE RAIL: a jay with an acorn lands, looks at the door, looks at the crow, looks at the crow again

- Words: "The other birds were busy gathering seeds,"
- Camera: slow push 1.00 -> 1.03 about [500, 640] (push between the two heads)
- Actors at the cut: crow = `rail_34R_puffed_cap` (glaring off-frame at the door); jay = `jay_incoming` (entering from the right)
- **f1753** (i73 'busy' f1752 +1) [swap] the jay lands with the acorn (landing drawing, 6 f settle)  -> set jay=`jay_land_acorn`
- **f1794** (i75 'seeds,' f1793 +1) [turn] DOUBLE-TAKE: the jay looks at the door (10 f), back at the crow (10 f), then holds square on the crow, acorn in beak  -> set jay=`jay_doubletake_hold`
- Notes: Jay head turns 10 f each, eyes leading 3 f; hold the stare 30 f.


### Shot 19  f1826-1903 (1.30 s)  LOW UP AT THE EAVES: sparrows stuffing a nest box with feathers; the crow tiny on the fence below

- Words: "finding shelter,"
- Camera: slow tilt down 1.00 -> 1.02 about [540, 800] (tilt down toward the tiny crow)
- Actors at the cut: sparrows = `box_busy` (one with a feather); crow = `tiny_far_post`
- **f1855** (i77 'shelter,' f1854 +1) [swap] a sparrow pushes the feather into the hole and the third sparrow's head pops out  -> set sparrows=`stuff_pop`
- Notes: Feather push 8 f, the pop-out a swap with a 4 f settle.


### Shot 20  f1904-1990 (1.45 s)  WORM'S-EYE UP PAST THE CROW: a long line of crows streams over to the winter roost; ours does not look up

- Words: "getting ready."
- Camera: slow pull 1.03 -> 1.00 about [540, 700] (pull to fit the flock)
- Actors at the cut: crow = `from_below_level` (puffed, unmoved); flock = `line_streaming` (crossing to the upper right)
- **f1919** (i79 'ready.' f1916 +3) [swap] the low crow calls down (beak open, head turned to ours); ours does not move  -> set flock=`caller_beak_open`
- Notes: Flock crosses on twos in the P7 pause, clears the frame by f1985.


### Shot 21  f1991-2047 (0.95 s)  HIGH WIDE FROM THE OAK: an empty white yard, one black crow on one post

- Words: "But the crow was"
- Camera: slow push 1.00 -> 1.04 about [420, 820] (push toward the tiny crow)
- Actors at the cut: crow = `tiny_high_hunch`
- no beat: the picture is complete at the cut
- Notes: Only falling snow moves (2 layers).


### Shot 22  f2048-2136 (1.48 s)  RULE OF THREE (1/3): the crow centred on the rail, slightly low, glaring past the lens; a small snow cap

- Words: "still on the fence,"
- Camera: locked 1.00 -> 1.00 about [540, 700] (locked: the rule of three needs identical frames)
- Actors at the cut: crow = `rule3_cap15`
- no beat: the picture is complete at the cut
- Notes: Nothing but snowfall and a slow breath; no blink.


### Shot 23  f2137-2211 (1.25 s)  RULE OF THREE (2/3): identical frame; a taller snow cap

- Words: "still watching,"
- Camera: locked 1.00 -> 1.00 about [540, 700] (locked)
- Actors at the cut: crow = `rule3_cap40`
- no beat: the picture is complete at the cut
- Notes: As 22.


### Shot 24  f2212-2289 (1.30 s)  RULE OF THREE (3/3) turning MOCK-EPIC: a tottering cap, then the window opens and the full lock-on under a hard backlight

- Words: "still waiting for its"
- Camera: push 1.00 -> 1.08 about [540, 660] (push in fast on the lock-on (the one fast push of the video))
- Actors at the cut: crow = `rule3_cap70_tilt`
- **f2236** (i91 'waiting' f2235 +1) [snap] LOCK-ON L4: the head snaps to 85 degrees toward the window, crest full, the cap slides off, the hard backlight blazes up (12-20 f light ease)  -> set crow=`rule3_lockon_epic`
- Notes: Cap totters (2 f rock every 12 f) until the snap; the light eases up 16 f after it; the push is the only fast zoom.


### Shot 25  f2290-2401 (1.87 s)  OVER THE CROW TO THE WINDOW: the boy, smiling, hangs a seed feeder; every bird but ours eats

- Words: "revenge."
- Camera: slow push 1.00 -> 1.03 about [560, 700] (push toward the feeder)
- Actors at the cut: crow = `ots_lockon_head_door` (eye on the door); boy = `hang_feeder_smile` (at the open window); birds = `none`
- **f2320** (i94 'revenge.' f2290 +30) [swap] the boy shuts the window and goes (the warm light stays)  -> set boy=`window_shut_gone`
- **f2345** (i94 'revenge.' f2290 +55) [swap] the jay and three sparrows land on the feeder and peck (on twos)  -> set birds=`feeder_eating`
- Notes: All action ends by f2360; hold still into the 1.2 s beat (a clean breath before the turn).


### Shot 26  f2402-2530 (2.15 s)  CLOSE PROFILE ON THE POST at grey dawn: thinner, the neck showing under the puff

- Words: "Every day it got thinner."
- Camera: slow push 1.00 -> 1.03 about [460, 700] (slow push, quiet)
- Actors at the cut: crow = `profile_thin`
- **f2483** (i99 'thinner.' f2471 +12) [move] a cold gust parts the breast feathers (eased 14 f) and they settle back (no joke)  -> set crow=`profile_thin_gust`
- Notes: Quiet: breathing slower and shallower; the gust eased 14 f; one slow blink.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 27  f2531-2585 (0.92 s)  NIGHT WIDE FROM ACROSS THE LANE: a dark house, one warm window, a small black shape on the fence

- Words: "Every night it"
- Camera: slow push 1.00 -> 1.03 about [420, 860] (push toward the crow)
- Actors at the cut: crow = `tiny_night_rear`
- no beat: the picture is complete at the cut
- Notes: Only falling snow and the window's slight flicker.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 28  f2586-2699 (1.90 s)  LOW CLOSE IN THE SNOWFALL: the crow shivering on the post against the moon

- Words: "shook harder in the cold,"
- Camera: slow pull 1.03 -> 1.00 about [560, 760] (slow pull, quiet)
- Actors at the cut: crow = `shiver_low_34R` (trembling loop)
- **f2646** (i107 'cold,' f2645 +1) [swap] it pulls itself tighter (a smaller, rounder drawing) and the shiver gets faster  -> set crow=`shiver_tight`
- Notes: Shiver: 2 px jitter on twos (a drawing cycle, not a shake), faster after the swap.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 29  f2700-2771 (1.20 s)  EXTREME CLOSE PROFILE ON THE EYE (the rhyme of 4): dull, frosted, and still turning to the lock-on

- Words: "but its eyes never"
- Camera: slow push 1.00 -> 1.03 about [520, 760] (very slow push)
- Actors at the cut: crow = `eye_ecu_frost`
- **f2745** (i111 'never' f2740 +5) [move] L5, SINCERE: the head eases into the lock-on over 20 f and trembles; no snap  -> set crow=`eye_ecu_lockon_frost`
- Notes: Ease the tilt over 20 f; a 1 px tremble on twos; no blink.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 30  f2772-2859 (1.47 s)  THE STAKE-OUT CAMERA (fourth use) at night: the frosted crow in its lock-on, the door dark

- Words: "left that door."
- Camera: slow push 1.00 -> 1.03 about [520, 720] (slow push)
- Actors at the cut: crow = `stakeout_lockon_frost`
- no beat: the picture is complete at the cut
- Notes: Only snow and a slow, shallow breath.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 31  f2860-2989 (2.17 s)  HIGH WIDE, FROZEN MORNING: everything white with frost, the crow motionless on its post

- Words: "Until one frozen morning, it"
- Camera: slow push 1.00 -> 1.03 about [420, 800] (slow push to the crow)
- Actors at the cut: crow = `tiny_high_frozen`
- **f2899** (i117 'frozen' f2898 +1) [light] the first weak sunlight creeps onto the top of the fence and the crow (eased 30 f)
- Notes: Nothing moves but the light; the crow is still (no breathing).
- Quiet: yes (no bounce, no pop, no gag)

### Shot 32  f2990-3088 (1.65 s)  TOP-DOWN AT THE FOOT OF THE POST: the crow lying in the snow, eyes closed

- Words: "fell off the fence,"
- Camera: slow pull 1.03 -> 1.00 about [540, 800] (a very slow pull up (quiet))
- Actors at the cut: crow = `dead_topdown` (lying, eyes closed)
- no beat: the picture is complete at the cut
- Notes: NOTHING moves on the body; only a few flakes drift. Hold the darkest frame of the video.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 33  f3089-3198 (1.83 s)  GROUND LEVEL IN THE SNOW: the body in the foreground, the warm window far behind

- Words: "and it didn't get up."
- Camera: locked 1.00 -> 1.00 about [540, 900] (locked: stillness)
- Actors at the cut: crow = `dead_ground_34`
- **f3108** (i126 'didn't' f3106 +2) [move] a snowflake settles on the folded wing; nothing else moves
- Notes: One flake, eased; nothing else.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 34  f3199-3319 (2.02 s)  TOP-DOWN INSERT: the stone and the crow's wing tip a hand's width apart; the wind clears the snow off the stone

- Words: "The stone never touched it."
- Camera: slow push 1.00 -> 1.04 about [600, 820] (slow push to the stone)
- Actors at the cut: crow = `dead_head_wing_top`; stone = `under_mound`
- **f3230** (i131 'never' f3229 +1) [move] a breath of wind brushes the snow off the stone (eased 20 f, snow grains drifting)  -> set stone=`revealed_clean`
- Notes: Wind eased 20 f; the drift settles; hold.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 35  f3320-3426 (1.78 s)  CLOSE ON THE EMPTY POST CAP: two grooves worn where the feet gripped all winter; the door far behind

- Words: "The grudge did."
- Camera: slow push 1.00 -> 1.05 about [540, 900] (slow push into the grooves)
- Actors at the cut: post = `grooves_empty`
- no beat: the picture is complete at the cut
- Notes: Only the push; frost sparkle loop.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 36  f3427-3586 (2.67 s)  HIGH THREE-QUARTER AT A KITCHEN TABLE: a man alone at night with a stone like the crow's

- Words: "Psychologists call this rumination,"
- Camera: slow push 1.00 -> 1.04 about [560, 760] (slow push)
- Actors at the cut: holder = `table_hunch_34R` (staring at the stone); stone = `on_table`
- **f3468** (i138 'call' f3467 +1) [tag] source tag 'Nolen-Hoeksema et al., 2008' slides in from the left (10 f)
- **f3511** (i140 'rumination,' f3502 +9) [swap] he rolls the stone over with one ball hand and sets it down (one turn, 16 f)  -> set holder=`turn_stone`
- Overlay `tag_nolen` (source_tag 'Nolen-Hoeksema et al., 2008'): in at f3468, slide from the left edge 10 f, eased
- Notes: Quiet: breathing, one blink at +60 f; the stone turn is the only move.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 37  f3587-3675 (1.48 s)  OVER HIS SHOULDER TO THE DARK WINDOW: in the glass, a grey replay of a stone being thrown

- Words: "replaying the same hurt"
- Camera: slow push 1.00 -> 1.04 about [420, 700] (push into the glass)
- Actors at the cut: holder = `ots_rear34R_window`; replay = `throw_follow_grey`
- **f3631** (i143 'same' f3630 +1) [cycle] the replay snaps back to the wind-up and throws again (2-drawing cycle, on threes)  -> set replay=`throw_cycle`
- Overlay `tag_nolen` (source_tag 'Nolen-Hoeksema et al., 2008'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Replay cycle on threes; his breathing only.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 38  f3676-3783 (1.80 s)  LOW CLOSE ON HIS FACE by the glass: the replay's grey flicker crossing his eyes, again and again

- Words: "again and again."
- Camera: slow pull 1.03 -> 1.00 about [560, 700] (slow pull)
- Actors at the cut: holder = `close_34L_tracking` (eyes follow the arc)
- **f3728** (i146 'and' f3710 +18) [light] the grey light crosses his face a third time and his eyes follow it again (the loop restarts)
- Overlay `tag_nolen` (source_tag 'Nolen-Hoeksema et al., 2008'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Light band crosses every 36 f, his eyes 3 f behind it; one blink at the end.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 39  f3784-3869 (1.43 s)  CLOSE ON THE SILL: the stone gathering dust, a cobweb from the stone to the mug; his face soft behind

- Words: "The wound is old,"
- Camera: slow push 1.00 -> 1.03 about [520, 800] (slow push)
- Actors at the cut: holder = `soft_behind_34`; stone = `dusty_sill`
- **f3799** (i149 'wound' f3790 +9) [tag] source tag 'Witvliet et al., 2001' slides in from the left (10 f)
- Overlay `tag_witvliet` (source_tag 'Witvliet et al., 2001'): in at f3799, slide from the left edge 10 f, eased
- Notes: Cobweb sways 1 px; nothing else.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 40  f3870-3970 (1.68 s)  EXTREME CLOSE ON HIS EYES: the replay flares bright again in them, brand new

- Words: "but the pain feels brand new"
- Camera: slow push 1.00 -> 1.03 about [540, 700] (slow push)
- Actors at the cut: holder = `eyes_ecu_34L`
- **f3925** (i156 'brand' f3924 +1) [swap] the replay in his eyes flares warm and bright; he flinches (brows knit, eyes squeeze)  -> set holder=`eyes_flinch_flare`
- Overlay `tag_witvliet` (source_tag 'Witvliet et al., 2001'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Flare eased 10 f; the flinch a swap with a 6 f settle.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 41  f3971-4051 (1.35 s)  FROM OUTSIDE HIS WINDOW, THE TIME-LAPSE: days and nights swing past; he does not move (the rhyme of 15)

- Words: "every day."
- Camera: locked 1.00 -> 1.00 about [540, 760] (locked: a time-lapse)
- Actors at the cut: holder = `table_hunch_through_glass` (identical every frame)
- **f4000** (i159 'day.' f3999 +1) [light] the light swings day, night, day (2 cycles in 40 f); he does not move
- Overlay `tag_witvliet` (source_tag 'Witvliet et al., 2001'): on from the cut (carried, screen-fixed, no re-entrance)
- Notes: Keep him pixel-identical; light keyed.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 42  f4052-4130 (1.32 s)  TABLE-LEVEL INSERT: his ball hand pressed over the stone, his face beyond

- Words: "Holding a grudge doesn't"
- Camera: slow push 1.00 -> 1.03 about [500, 900] (slow push)
- Actors at the cut: holder = `hand_over_stone`
- no beat: the picture is complete at the cut
- Notes: The hand presses 2 px on a slow breath.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 43  f4131-4234 (1.73 s)  HIGH OVER THE BOY'S BED: asleep, warm, smiling, the frosted window behind

- Words: "punish the one who hurt you."
- Camera: slow pull 1.03 -> 1.00 about [560, 700] (slow pull)
- Actors at the cut: boy = `asleep_34_pillow`
- **f4180** (i168 'hurt' f4179 +1) [swap] he turns over in his sleep, smiling, pulling the quilt up  -> set boy=`sleep_turn`
- Notes: Breathing; the turn is a swap with a 6 f settle.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 44  f4235-4330 (1.60 s)  THE STAKE-OUT CAMERA (fifth use), the post EMPTY: the family laughing at the table in the warm window

- Words: "They're inside, warm,"
- Camera: slow push 1.00 -> 1.03 about [700, 720] (slow push to the window)
- Actors at the cut: family = `table_window`
- **f4295** (i172 'warm,' f4294 +1) [swap] the family laughs (a lean-back laugh drawing for all three)  -> set family=`laugh_lean`
- Notes: Laugh swap with a 6 f settle; window light flicker small.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 45  f4331-4416 (1.43 s)  INSIDE AT THE TABLE, EYE LEVEL: the family's evening, the feeder busy outside the window

- Words: "living their life."
- Camera: slow drift left 1.00 -> 1.02 about [560, 700] (drift)
- Actors at the cut: boy = `table_cocoa_laugh`; family = `laugh_behind`
- no beat: the picture is complete at the cut
- Notes: Laugh loops on twos, small.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 46  f4417-4545 (2.15 s)  THE STAKE-OUT CAMERA (sixth use): a PERSON on the fence in the crow's hunch, frosted, staring at the warm window

- Words: "The one freezing on the fence"
- Camera: slow push 1.00 -> 1.03 about [520, 700] (slow push)
- Actors at the cut: holder = `fence_crow_hunch`
- **f4480** (i181 'fence' f4479 +1) [move] his breath fogs and snow settles on his shoulders (eased 20 f); he does not move
- Notes: Breath fog every 90 f; one slow blink.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 47  f4546-4610 (1.08 s)  LOW CLOSE ON HIS FROSTED FACE on the fence: 'is you'

- Words: "is you."
- Camera: slow push 1.00 -> 1.03 about [520, 700] (slow push)
- Actors at the cut: holder = `fence_close_frost`
- no beat: the picture is complete at the cut
- Notes: Breath fog once; nothing else.
- Quiet: yes (no bounce, no pop, no gag)

### Shot 48  f4611-4683 (1.22 s)  WARM CAFE, EYE LEVEL: three friends laughing; the door bell jingles; one friend snaps into the crow's lock-on

- Words: "Send this to the friend who"
- Camera: slow push 1.00 -> 1.03 about [640, 700] (push toward him)
- Actors at the cut: holder = `cafe_34L_relaxed` (laughing a little); friends = `laugh_overlap`; bell = `still`
- **f4636** (i186 'to' f4635 +1) [swing] the door opens a crack and the bell swings (drawn mid-swing, 3 drawings on twos)  -> set bell=`swing`
- **f4657** (i188 'friend' f4656 +1) [snap] PAYOFF: his head snaps to the crow's lock-on (2 f swap; the shoulders rise to the ears over 4 f, as the crow's crest does), one eye wide; the friends keep laughing  -> set holder=`human_lockon`
- Notes: Bell swing on twos; the snap is the crow's: 2 f, shoulders as a new drawing, hold 40 f+; no reset.


### Shot 49  f4684-4803 (2.00 s)  CLOSE ON THE LOCKED-ON FRIEND: one eye on the door, the laughter going on without him

- Words: "still can't let it go."
- Camera: slow push 1.00 -> 1.04 about [560, 700] (slow push to the end card)
- Actors at the cut: holder = `human_lockon_close`; friends = `soft_laugh`
- **f4732** (i192 'let' f4731 +1) [swap] a friend nudges his arm, laughing; he does not move (only the narrowed eye narrows a little more)  -> set friends=`nudge`, holder=`lockon_narrow`
- Notes: No reset: hold the lock-on to the cut at 4804; one slow breath only.


### End card  f4804-4978

Card whole on its first frame (4804); nothing but the ring glint loop. No caption from 4804 (CTA phrases 76-78 hidden).

## Counts

- Cuts 49, beats 51, timed changes 100 (1.21 a second, at most 2 in one second).
