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

<!-- CHOREOGRAPHER SECTION (written by work/choreo/make_beats_full.py; everything below is regenerated) -->

# Choreographer: how everything moves (for Artists A, B, C), 2026-12-10

From `work/choreo/make_beats_full.py` (+ `check_full.py`), which writes `beats_full.json` (read by `build/timeline.py`; `CROW_BEATS` or the default next to shotlist_full.json) and `work/choreo/selfcheck_full.json`, `work/choreo/swaps_full.txt`. Voice v1, 4979 frames, end card from 4804. Global frames at 60 fps. The Director's notes above stay as the brief; where this section differs, this section is what `beats_full.json` does.

## How to read the beats (every shot)

- **drawing / drawing_b / blend.** Every actor carries `drawing` (A), `drawing_b` (B) and `blend`. **blend >= .5 means drawing B is on screen** (a swap). Where a row below says *eased* (glances, the gust, the reset in 16, the sincere L5 in 29, the quiet-zone turns, dissolves), draw the in-between by blend (lerp the head tilt, pupils, lids, feathers; cross-fade a dissolve) instead of switching at .5. blend may run a little past 1 (1.04-1.06) for 6 f after a swap: that is the settle; draw B there (a parametric artist may extrapolate). Ids are the Director's (shotlist_full.json); ADD marks one new id.
- **Swaps** are 2 f: blend 0 on L-1, .5 on L (B on screen), 1.0x on L+1. **The lock-on** (3, 7, 13, 16, 24 and the holder in 48) adds `crest` 0 -> 1.08 (4 f, out_cubic) -> 1 (by L+10): the crest feather layer (the holder: shoulders up to the ears). After a lock-on nothing moves on that actor (no breath, no blink).
- **Ones.** Every actor is on ones (`on` 1); every channel changes on every frame it is keyed; draw at sub-pixel positions. Cycles are `cyc` saw channels 0-1 (drawing = floor(cyc x n)): crawl, dribble, tiptoe, dive, wings, pecking, replay, bell. `shiv` / `tremble` saws: +offset when < .5, -offset when >= .5 (on twos).
- **dx, dy** are screen px added to the placed actor (breath 1.5-3 px on 120-150 f; landing dips; bounces). There are NO size keys on any actor and no shake. `blink` True = shut (3 f). `mouth` = 'laugh_open' / 'laugh_mid' / 'open' / 'wide' / None (None = the drawing's own mouth).
- **Light** (`st['light']`): `days` (15, 41: frac = time of day, 0 noon, .5 midnight), `snow` (17 yard whitening), `backlight` (24), `sun`, `glitter` (31, 35), `window` flicker (27, 44), `band` (38), `flare` (40). **bg loops** (`st['bg']`): `snow_near/mid/far/sparse` and `leaves_near/far` -> `fall` phase 0-1; `door_leaf` -> `tap` (16).
- **Overlays**: the three source tags slide in from the left over 10 f (`p` 0-1) on their word and are static (p = 1) on the shots they are carried over; off on the cut.
- **Camera** through `scenelib.camera(c, st)`: every shot drifts linearly (push or pull, scale never under 1.0), fast enough that the mean picture point moves >= 0.5 px a frame (lead rule), including the Director's locked shots (2, 11, 15, 22-24, 33, 41). 4 and 24 add the eased push-ins (+0.05 out_cubic, 30 f / 18 f). 22, 23, 24 open on the identical framing (scale 1.0, same about, same rate).

## Batch A - Artist A: shots 1-12

### Shot 1   frames 0-78   "A boy threw a stone"   camera push 1.0 -> 1.0628 about [500, 640] (4.83 %/s)

| actor | drawing | what |
|---|---|---|
| boy | `throw_windup_34L` | arm cocked, stone in the ball hand |
| boy | `throw_follow` | follow-through: arm forward and down, body twisted, bobble flying |
| crow | `post_calm_34` | perched calm, small, three-quarter front |
| stone | `in_hand` | sunk in the ball hand (drawn with the boy) |
| stone | `flying_smear` | grey smear leaving toward the crow; `fly` 0-1 = across and out of frame left of the crow |

| frame | who | what |
|---|---|---|
| 0 | all | OPEN on the readable wind-up (arm cocked, stone in hand); the crow small and calm on its post. Camera push 1.0 -> 1.0628 linear. The boy breathes 2 px; the crow does not move one feather (no breath, no blink) |
| 56 | boy | 'STONE' (S 63): wind-up 56-62 (dy +5, rot -2, out_cubic), held; SWAP to throw_follow on 64 (blend .5), settle 6 f (blend 1.06 -> 1) |
| 64 | stone | flying_smear on 64; `fly` 0 -> 1 linear 64-69: crosses and leaves frame left of the crow; then 10 f of hold to the cut. EXCEPTION: the throw is 16 f before the cut (inside the last 24 f) because 'stone' vowel is 63; the action is a swap + 5 f smear |

**Swap frames (B first on screen):** 64 boy `throw_follow`, 64 stone `flying_smear`

**Reads:** boy throw_windup_34L -> throw_follow (blend >= .5 = B) reads dy, rot_add; stone in_hand -> flying_smear reads fly 0-1 (path across and out); crow post_calm_34 static

### Shot 2   frames 79-158   "at a crow. It"   camera push 1.0 -> 1.0624 about [560, 600] (4.74 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `post_close_34L` | close three-quarter left, sleek, calm (blink drawing) |
| stone | `off_left` | not in frame |
| stone | `smear_past` | grey smear 40 px above the crown; `fly` 0-1 = left edge to right edge |

| frame | who | what |
|---|---|---|
| 79 | all | OPEN close on the calm crow. Director had it locked (deadpan); the lead's >= 0.5 px drift rule wins: a slow linear push 1.0 -> 1.0624 |
| 101 | stone | 'CROW' (S 103): smear_past from 102, `fly` 0 -> 1 linear 102-107 (5 f, 40 % across on 104). The crow's breath stops 98-110 (Memer 4.2: not one feather) |
| 125 | crow | the deadpan blink 21 f later: 125-127 shut (3 f) |

**Swap frames (B first on screen):** 102 stone `smear_past`

**Reads:** crow post_close_34L (blink via st['actors']['crow']['blink']) + breath dy; stone smear_past reads fly 0-1 (left edge -> right edge)

### Shot 3   frames 159-292   "missed, but the crow never"   camera pull 1.1121 -> 1.0 about [480, 760] (5.06 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `ots_high_neutral` | high rear three-quarter, head turned toward the throw |
| crow | `look_down_stone` | head turned down to the stone (blend .5 = the 30 deg in-between drawing) |
| crow | `lockon_ots_high` | LOCK-ON: head tilted 80 deg, one eye on the boy, body sleeked; crest layer reads `crest` |
| boy | `far_arm_up` | far, arm still up |
| boy | `far_smile_drain` | far, smile drained to unease |
| stone | `landing` | in the grass at the post foot; `roll` 0-1 = the last 20 px roll to rest |

| frame | who | what |
|---|---|---|
| 159 | all | OPEN high over the shoulder: the stone rolling its last 20 px to rest (159-173, out_cubic; it is still moving from the throw). Camera pull 1.1121 -> 1.0 linear |
| 178 | crow | head turns down on twos: middle drawing 178-179 (blend .5), look_down_stone from 180; one blink 200 |
| 226 | crow | 'BUT' (S 225): LOCK-ON L0, 2 f swap (.5 on 226), blend 1.06 settling to 233; crest 0 -> 1.08 226-230 -> 1 by 236. Breath stops 218: dead still to the cut (67 f) |
| 230 | boy | smile drains 230-240 (eased; draw the mouth by blend) |
| 252 | tag_marzluff | 'NEV-er' (S 263): the tag slides in 252-262 (out_cubic), on to the cut; carried static in 4 |

**Swap frames (B first on screen):** 178 crow `look_down_stone (blend .5: the middle drawing, or B)`, 180 crow `look_down_stone`, 226 crow `lockon_ots_high`, 235 boy `far_smile_drain` (eased: mid of the ease)

**Reads:** crow ots_high_neutral -> look_down_stone (blend .5 = middle drawing) -> lockon_ots_high, reads crest 0-1.08, dy (breath); boy far_arm_up -> far_smile_drain (blend eased); stone landing reads roll 0-1

### Shot 4   frames 293-379   "forgot."   camera push 1.0 -> 1.0727 about [520, 760] (5.07 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `eye_ecu_profile_glare` | ECU profile eye, the boy reflected |
| crow | `membrane_sweep` | the nictitating membrane across the eye (blend = how far across) |

| frame | who | what |
|---|---|---|
| 293 | camera | villain-origin push: + 0.05 out_cubic over 30 f from the cut on top of the linear drift (total 1.0 -> 1.1227); never stops |
| 306 | crow | 'for-GOT' (S 306, first frame allowed 308): membrane sweeps across 306-310 and back 310-314 (in_out, blend 0 -> 1 -> 0; blend >= .5 308-311). Draw it by blend (front to back). Then the reflection holds to the cut |

**Swap frames (B first on screen):** 308 crow `membrane_sweep`

**Reads:** crow eye_ecu_profile_glare -> membrane_sweep (blend = membrane position 0-1, draw by blend), reads glint (catchlight 0-0.15); tag_marzluff static (from_cut)

### Shot 5   frames 380-453   "From that day on, it"   camera push 1.0 -> 1.0604 about [520, 700] (4.96 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `stakeout_perched` | upright, head toward the door |
| crow | `stakeout_hunch` | the STAKE-OUT HUNCH: shoulders up, head low, leaning forward |
| door | `shut` |  |

| frame | who | what |
|---|---|---|
| 419 | crow | 'ON' (S 420): swap to the hunch on 419, settle to 427; `head.blend` = the body's blend 3 f later (the head turn trails). Breath pauses 413-429 |

**Swap frames (B first on screen):** 419 crow `stakeout_hunch`

**Reads:** crow stakeout_perched -> stakeout_hunch reads head.blend (the head's own blend, 3 f behind) and dy; door shut static (STAKEOUT_CAM)

### Shot 6   frames 454-578   "stopped looking for food."   camera pull 1.1049 -> 1.0 about [540, 760] (5.08 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `feet_low_glare` | from below at the feet, head glaring off-frame (never moves) |
| worm | `worm_crawl` | crawling over the toes: `cyc` 0-1 saw = 3 crawl drawings on twos, `crawl` 0-1 = along the toes |
| worm | `worm_lookup` | stopped on the toe, front end up |
| worm | `worm_leave` | crawling off the far side (`crawl2` 0-1) |

| frame | who | what |
|---|---|---|
| 454 | worm | crawls from the cut (`crawl` 0 -> 1 linear to 522; cycle on twos); 'FOOD' (S 522): worm_lookup on 523, settle 6 f; hold 28 f; worm_leave on 551, `exit` 0 -> 1 in_cubic 551-565 |
| 454 | crow | never moves: breath 2.5 px + wind in the feathers only |

**Swap frames (B first on screen):** 523 worm `worm_lookup`, 551 worm `worm_leave`

**Reads:** crow feet_low_glare reads dy, feathers; worm worm_crawl/-lookup/-leave reads cyc (saw 0-1: drawing = floor(cyc*3)), crawl, exit (0-1 paths)

### Shot 7   frames 579-702   "It did only one thing."   camera push 1.0 -> 1.1026 about [560, 720] (5.0 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `ots_lockon_left` | OTS lock-on at the cut |
| crow | `lockon_step_track` | tracking: `track` 0-4 = the 5 stepped head angles |
| crow | `lockon_hold` | stopped dead on the boy |
| boy | `dribble_34R` | dribbling left to right: `cyc` saw = 3 drawings on twos, `travel` 0-1 across |
| boy | `stop_ball` | stopped, foot on the ball |

| frame | who | what |
|---|---|---|
| 579 | boy | dribbles across from the cut (`travel` 0 -> 1 linear to 655); stop_ball on 655, settle 6 f; breath after |
| 631 | crow | 'ONE' (S 630): lockon_step_track from 631; `track` steps 0->1->2->3 in 2 f snaps at [631, 639, 647] (linear over 2 f, then dead still 6 f); 'THING' (S 654): lockon_hold on 655, with the boy's stop |

**Swap frames (B first on screen):** 631 crow `lockon_step_track`, 655 boy `stop_ball`, 655 crow `lockon_hold`

**Reads:** crow ots_lockon_left -> lockon_step_track (reads track 0-3, round or lerp over its 2 f) -> lockon_hold; boy dribble_34R (cyc, travel) -> stop_ball

### Shot 8   frames 703-811   "It watched the boy."   camera push 1.0 -> 1.0901 about [560, 720] (5.0 %/s)

| actor | drawing | what |
|---|---|---|
| boy | `lawn_rear34R_ball` | rear three-quarter with the ball, unaware |
| boy | `look_up_uneasy` | turned, looking straight up at the crow, hands drawn in (blend .5 = the middle turn drawing) |
| crow_edge | `beak_corner` | the crow's beak and head edge in the corner |

| frame | who | what |
|---|---|---|
| 749 | boy | 'BOY' (S 753): pupils slide 749-752; middle drawing 752-753; look_up_uneasy from 754; hold; one uneasy blink 786 |

**Swap frames (B first on screen):** 752 boy `look_up_uneasy (blend .5: the middle drawing, or B)`, 754 boy `look_up_uneasy`

**Reads:** boy lawn_rear34R_ball -> look_up_uneasy (blend .5 = middle) reads pupil (0-1, eyes to the crow), blink; crow_edge beak_corner reads dy

### Shot 9   frames 812-900   "Every time he stepped outside,"   camera push 1.0 -> 1.0757 about [560, 820] (5.16 %/s)

| actor | drawing | what |
|---|---|---|
| boy | `umbrella_tiptoe_34R` | tiptoe under the umbrella, peering left; `cyc` saw = 2 tiptoe drawings, `travel` 0-1 |
| boy | `umbrella_peer_R` | eyes darted right, umbrella twitched with them (eased: draw pupils + umbrella by blend) |
| door | `open` |  |

| frame | who | what |
|---|---|---|
| 812 | boy | tiptoes from the cut: 2 steps (812-850, `cyc` saw 30 f, `travel` 0 -> 1, bob 2 px); one nervous blink 832 |
| 852 | boy | 'STEPPED' (S 863): eye dart right 852-862 (eased; 'out-SIDE' 892 is inside the last 24 f, so the dart goes on 'stepped'); hold to the cut |

**Swap frames (B first on screen):** 857 boy `umbrella_peer_R` (eased: mid of the ease)

**Reads:** boy umbrella_tiptoe_34R (cyc, travel, bob) -> umbrella_peer_R (blend = pupils + umbrella twitch, eased), blink; door open static

### Shot 10   frames 901-1024   "the crow dove from the sky and"   camera push 1.0 -> 1.1018 about [540, 700] (4.97 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `dive_tucked_small` | small, tucked, entering at the top |
| crow | `dive_cycle` | the dive: `cyc` saw = 3 drawings on twos (tucked, wings back, flaring); `dive` 0-1 = drop + growth along the path |
| crow | `dive_flare_scold` | wings flared at the bottom, beak wide open (mouth track) |
| umbrella | `rim_from_below` |  |

| frame | who | what |
|---|---|---|
| 945 | crow | 'DOVE' (S 944): dive_cycle from 945; `dive` 0.06 -> 1 keyed every frame, t squared (gravity) 944-1001; 'SKY' (S 1001): dive_flare_scold on 1002 (settle 4 f); mouth open/wide every 6 f from 1002 |

**Swap frames (B first on screen):** 945 crow `dive_cycle`, 1002 crow `dive_flare_scold`

**Reads:** crow dive_tucked_small -> dive_cycle (cyc, dive 0-1 = drop and growth) -> dive_flare_scold (mouth 'open'/'wide'); umbrella rim_from_below reads rot_add

### Shot 11   frames 1025-1107   "attacked."   camera push 1.0 -> 1.0693 about [560, 760] (5.07 %/s)

| actor | drawing | what |
|---|---|---|
| boy | `shock_O_inside_out` | shocked O, hands up, umbrella inside out (no blink) |
| boy | `gone_in` | gone inside (blend .5 = the sprint drawing) |
| cap | `flying` | the red cap tugged off by the bobble: `arc` 0-1 along its eased arc to the step |
| cap | `spin_on_step` | on the step: `spin` 0-1 decaying spin, dy = the 3 bounces |
| crow | `tail_exit` | tail and feet exiting top (`exit` 0-1) |
| door | `open` |  |
| door | `slammed` |  |

| frame | who | what |
|---|---|---|
| 1025 | all | OPEN on the shock (the cut on 'attacked' is the gag). The cap is in flight on the cut: `arc` 0 -> 1 in_out 1025-1045; lands, 3 bounces (14 / 7 / 3 px) 1046-1068, spins to rest by 1080. The crow's tail rises out 1025-1045. Camera: Director locked; slow push for the drift rule |
| 1060 | boy | bolts in on twos: sprint drawing 1060-1061, gone_in from 1062; the door SLAMS on 1070 (2 f swap); all still from 1080 to the cut |

**Swap frames (B first on screen):** 1046 cap `spin_on_step`, 1060 boy `gone_in (blend .5: the middle drawing, or B)`, 1062 boy `gone_in`, 1070 door `slammed`

**Reads:** boy shock_O_inside_out -> gone_in (blend .5 = sprint), reads dx tremble; cap flying (arc) -> spin_on_step (spin, dy); crow tail_exit reads exit; door open -> slammed

### Shot 12   frames 1108-1221   "When the boy hid inside,"   camera push 1.0 -> 1.0929 about [620, 700] (4.93 %/s)

| actor | drawing | what |
|---|---|---|
| boy | `wall_breath_rear34` | back to the wall, catching his breath |
| boy | `peek_gap` | curtain hooked aside, eye to the gap (eased: lean by blend) |
| boy | `recoil_flat` | snapped flat against the wall |
| eye | `curtain_closed` |  |
| eye | `eye_in_gap` | the crow's lock-on eye filling the gap behind the glass |
| eye | `curtain_shut` | curtain snapped shut |

| frame | who | what |
|---|---|---|
| 1108 | boy | panting 3 px / 50 f to 1151; one blink 1126; the peek eases 1151-1163 |
| 1165 | eye | 'in-SIDE' (S 1164): eye_in_gap on 1165 (the reveal); RECOIL on 1185 (boy, settle 6 f) and the curtain shuts on 1186; then hold 37 f (shocked: no blink) |

**Swap frames (B first on screen):** 1157 boy `peek_gap` (eased: mid of the ease), 1165 eye `eye_in_gap`, 1185 boy `recoil_flat`, 1186 eye `curtain_shut`

**Reads:** boy wall_breath_rear34 -> peek_gap (eased) -> recoil_flat, reads dy, blink; eye curtain_closed -> eye_in_gap -> curtain_shut

## Batch B - Artist B: shots 13-30

### Shot 13   frames 1222-1344   "the crow sat on the fence"   camera pull 1.101 -> 1.0 about [520, 700] (4.96 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `stakeout_landing` | landing on the post (wings half folded) |
| crow | `stakeout_hunch` |  |
| crow | `stakeout_lockon` | stake-out LOCK-ON, crest layer reads `crest`, body sleek |
| door | `shut` |  |
| door | `handle_down` | the handle turned down |

| frame | who | what |
|---|---|---|
| 1222 | crow | lands on the cut: dy dips 6 px 1222-1227 and recovers by 1238 (the landing's end, not an entrance); 'SAT' (S 1261): hunch on 1260 |
| 1288 | door + crow | 'FENCE' (S 1289): the handle turns on 1288; LOCK-ON L2 on 1290 (2 f swap, blend 1.06 -> 1, crest 1290-1294); dead still 55 f to the cut |

**Swap frames (B first on screen):** 1260 crow `stakeout_hunch`, 1288 door `handle_down`, 1290 crow `stakeout_lockon`

**Reads:** crow stakeout_landing (dy) -> stakeout_hunch -> stakeout_lockon (crest); door shut -> handle_down

### Shot 14   frames 1345-1425   "and waited."   camera push 1.0 -> 1.0685 about [600, 820] (5.14 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `lockon_head_edge` | lock-on head at the frame edge, crest up: never moves |
| door | `shut` |  |
| door | `crack_bottle` | the door open a crack |
| hand | `none` | not in frame |
| hand | `bottle_set` | sleeve + ball hand with the empty bottle: `reach` 0-1 = from the crack down to the step; `bottle` 1 = the bottle left standing |

| frame | who | what |
|---|---|---|
| 1361 | door + hand | 'WAIT-ed' (S 1360, first frame allowed 1360): crack on 1361; the hand comes in 1365 and sets the bottle down 1365-1376; lets go 1378 (`bottle` 1); withdraws 1378-1390; the door shuts on 1396. The crow does not move (crest stays up: it lowers only by the cut to 15) |

**Swap frames (B first on screen):** 1361 door `crack_bottle`, 1365 hand `bottle_set`, 1396 door `shut`

**Reads:** crow lockon_head_edge (crest 1, static: no breath); door shut <-> crack_bottle; hand none -> bottle_set reads reach 0-1 and bottle (0 in hand, 1 left on the step)

### Shot 15   frames 1426-1537   "Days passed like that,"   camera push 1.0 -> 1.0939 about [540, 760] (5.08 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `stakeout_hunch_frozen` | the hunch, pixel-identical every frame (no breath, no blink) |
| snail | `snail_on_post` | climbing the post: `climb` 0-1 (on twos) |
| snail | `snail_on_tail` | crossing the tail: `cross` 0-1 (on twos) |

| frame | who | what |
|---|---|---|
| 1426 | all | TIME-LAPSE: the crow pixel-identical (no loop on it). Director locked; slow push for the drift rule (1.0 -> 1.0939) |
| 1460 | light | 'PASSED' (S 1461): light `days` 0 -> 3 in_out 1460-1520: frac(days) = time of day (0 noon, .5 midnight with the window warm); 3 cycles. Snail on twos: climbs to 1495, onto the tail 1496 ('THAT' S 1495), crosses 1496-1526 |

**Swap frames (B first on screen):** 1496 snail `snail_on_tail`

**Reads:** crow stakeout_hunch_frozen static; snail climb / cross (0-1, already stepped on twos); st['light']['days'] (frac = time of day)

### Shot 16   frames 1538-1609   "then weeks,"   camera push 1.0 -> 1.0586 about [600, 700] (4.95 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `profile_leaves_frozen` | right profile, leaves on its back and crown |
| crow | `profile_lockon_leaves` | profile LOCK-ON, crest via `crest` |
| leaf | `on_crown` | the dry leaf on its crown |
| leaf | `slide_off` | sliding off: `slide` 0-1 (eased) |

| frame | who | what |
|---|---|---|
| 1549 | door leaf | 'WEEKS' (S 1550 hedge, first frame allowed 1553): the leaf at the door taps 1549-1555 (bg:door_leaf tap, peak 1552); LOCK-ON L3 on 1553, crest 1553-1557; the crown leaf slides off 1555-1567 |
| 1585 | crow | hold dead still 32 f, then the slow reset 1585-1599 (blend back, crest 1 -> 0, in_out); still 11 f to the cut |

**Swap frames (B first on screen):** 1553 crow `profile_lockon_leaves`, 1555 leaf `slide_off`, 1592 crow `profile_leaves_frozen` (reset: mid of the ease)

**Reads:** crow profile_leaves_frozen <-> profile_lockon_leaves (crest; the reset is eased: lerp by blend if you can); leaf on_crown -> slide_off (slide 0-1); bg door_leaf tap 0-1

### Shot 17   frames 1610-1704   "then winter came."   camera pull 1.0811 -> 1.0 about [480, 860] (5.18 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `high_34_hunch` | from high three-quarter, head to the door |
| crow | `snowcap_small` | the same with a small snow cap (dissolve by blend) |
| stone | `in_grass` |  |
| stone | `under_snow` | covered (dissolve by blend: the last edge fills in) |

| frame | who | what |
|---|---|---|
| 1610 | all | the yard whitens: light `snow` 0 -> 1 in_out 1610-1650; 3 snow layers (saw loops) |
| 1630 | stone + crow | 'CAME' (S 1651): stone in_grass -> under_snow dissolve 1630-1650; the crow's cap 1652-1666 (dissolve) |

**Swap frames (B first on screen):** 1640 stone `under_snow` (dissolve: mid of the ease), 1659 crow `snowcap_small` (dissolve: mid of the ease)

**Reads:** crow high_34_hunch -> snowcap_small (cross-fade by blend); stone in_grass -> under_snow (cross-fade by blend); light snow 0-1; bg snow_near/mid/far fall phase

### Shot 18   frames 1705-1825   "The other birds were busy gathering seeds,"   camera push 1.0 -> 1.0966 about [500, 640] (4.83 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `rail_34R_puffed_cap` | on the rail, puffed, snow cap, glaring off-frame at the door (no blink) |
| jay | `jay_incoming` | flying in from the right: `fly` 0-1 |
| jay | `jay_land_acorn` | landed with the acorn; `head` -1..0: the glance at the door |
| jay | `jay_doubletake_hold` | square on the crow, acorn in beak (the double-take) |

| frame | who | what |
|---|---|---|
| 1744 | jay | 'BUS-y' (S 1757): flies in 1744-1757 (out_cubic from the right edge), lands 1758 (dip 5 px, settle) |
| 1781 | jay | looks at the door: eyes 1781-1784, head 1784-1791 (`head.blend`); 'SEEDS' (S 1811): jay_doubletake_hold on 1812. The stare holds 14 f to the cut (CONFLICT: 'seeds' is 15 f before the cut; the Memer's 30 f hold does not fit) |

**Swap frames (B first on screen):** 1758 jay `jay_land_acorn`, 1812 jay `jay_doubletake_hold`

**Reads:** crow rail_34R_puffed_cap (dy); jay jay_incoming (fly 0-1 from the right) -> jay_land_acorn (pupil -1..0 to the door, head.blend 0-1 head to the door, dy) -> jay_doubletake_hold

### Shot 19   frames 1826-1903   "finding shelter,"   camera push 1.0 -> 1.0659 about [540, 800] (5.14 %/s)

| actor | drawing | what |
|---|---|---|
| sparrows | `box_busy` | three at the box, one with a feather: `push` 0-1 = the feather into the hole |
| sparrows | `stuff_pop` | the feather in; the third sparrow's head popped out |
| crow | `tiny_far_post` |  |

| frame | who | what |
|---|---|---|
| 1862 | sparrows | 'SHEL-ter' (S 1871): feather push 1862-1870; pop-out on 1872 (settle 4 f) |

**Swap frames (B first on screen):** 1872 sparrows `stuff_pop`

**Reads:** sparrows box_busy (bob, push 0-1) -> stuff_pop; crow tiny_far_post static

### Shot 20   frames 1904-1990   "getting ready."   camera pull 1.0712 -> 1.0 about [540, 700] (4.97 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `from_below_level` | from below the chin, puffed, unmoved |
| flock | `line_streaming` | 14-20 crows: `travel` 0-1 across to the upper right, `cyc` = 3 wing drawings on twos |
| flock | `caller_beak_open` | the low crow calling down |

| frame | who | what |
|---|---|---|
| 1919 | flock | streams across from the cut (`travel` linear, clear by 1985); 'READ-y' (S 1918 hedge, first frame allowed 1919): caller_beak_open on 1919 |

**Swap frames (B first on screen):** 1919 flock `caller_beak_open`

**Reads:** crow from_below_level (dy); flock line_streaming (travel, cyc) -> caller_beak_open

### Shot 21   frames 1991-2047   "But the crow was"   camera push 1.0 -> 1.0474 about [420, 820] (5.08 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `tiny_high_hunch` |  |

| frame | who | what |
|---|---|---|
| 1991 | all | no beat: only snow (2 layers) and the push 1.0 -> 1.0474 |

**Swap frames (B first on screen):** none

**Reads:** crow tiny_high_hunch static; bg snow

### Shot 22   frames 2048-2136   "still on the fence,"   camera push 1.0 -> 1.0729 about [540, 700] (4.97 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `rule3_cap15` | rule-of-three crow (same framing and drift as 22) |

| frame | who | what |
|---|---|---|
| 2048 | all | RULE OF THREE: identical framing on the cut (scale 1.0 about [540, 700]), the same push rate in 22-24; only snow and a slow breath; no blink |

**Swap frames (B first on screen):** none

**Reads:** crow rule3_cap15 (dy breath); bg snow

### Shot 23   frames 2137-2211   "still watching,"   camera push 1.0 -> 1.0613 about [540, 700] (4.97 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `rule3_cap40` | rule-of-three crow (same framing and drift as 22) |

| frame | who | what |
|---|---|---|
| 2137 | all | RULE OF THREE: identical framing on the cut (scale 1.0 about [540, 700]), the same push rate in 22-24; only snow and a slow breath; no blink |

**Swap frames (B first on screen):** none

**Reads:** crow rule3_cap40 (dy breath); bg snow

### Shot 24   frames 2212-2289   "still waiting for its"   camera push 1.0 -> 1.0637 about [540, 700] (4.97 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `rule3_cap70_tilt` | tottering cap (`cap.rot` deg, `cap.slide` 0-1 = off) |
| crow | `rule3_lockon_epic` | mock-epic LOCK-ON, crest full, under the backlight |

| frame | who | what |
|---|---|---|
| 2212 | crow | opens identical to 22/23 (scale 1.0); the cap totters in 2 f rocks every 12 f from 2218; breath stops 2232 |
| 2238 | crow + light + camera | 'WAIT-ing' (S 2237 hedge): LOCK-ON L4 on 2238, crest 2238-2242; cap slides off 2240-2250 (in_cubic); backlight 0 -> 1 2240-2256; the camera push + 0.05 out_cubic 2238-2256 on top of the drift (the one fast push). Still from 2256 to the cut (34 f) |

**Swap frames (B first on screen):** 2238 crow `rule3_lockon_epic`

**Reads:** crow rule3_cap70_tilt (cap.rot deg, cap.slide 0-1) -> rule3_lockon_epic (crest); st['light']['backlight'] 0-1

### Shot 25   frames 2290-2401   "revenge."   camera push 1.0 -> 1.0919 about [560, 700] (4.96 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `ots_lockon_head_door` | lock-on head over the shoulder, eye on the door: never moves |
| boy | `hang_feeder_smile` | at the open window, hanging the feeder, smiling |
| boy | `window_shut_gone` | window shut, boy gone, warm light stays |
| birds | `none` | no birds |
| birds | `feeder_eating` | jay + 3 sparrows on the feeder: `fly` 0-1 = flying in, `cyc` = 2 peck drawings on twos |

| frame | who | what |
|---|---|---|
| 2290 | all | OPEN on the undercut: the boy smiling, hanging the feeder (the cut on 'revenge' carries the gag); one blink 2304. The crow never moves (no breath) |
| 2321 | boy + birds | the window shuts / boy gone on 2321; birds fly in 2333-2345 and peck on twos to 2360; then ALL STILL to the cut (the 1.2 s beat, 42 f of camera drift only) |

**Swap frames (B first on screen):** 2321 boy `window_shut_gone`, 2333 birds `feeder_eating`

**Reads:** crow ots_lockon_head_door static (crest 1); boy hang_feeder_smile -> window_shut_gone, blink; birds none -> feeder_eating (fly 0-1, cyc 0-1 = 2 pecks)

### Shot 26   frames 2402-2530   "Every day it got thinner."   camera push 1.0 -> 1.1052 about [460, 700] (4.93 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `profile_thin` | thin, left profile close, neck showing, frost tips, silver rim |
| crow | `profile_thin_gust` | the breast feathers parted by the gust (eased: draw by blend) |

| frame | who | what |
|---|---|---|
| 2402 | crow | QUIET. Breath 2 px / 150 f (slower, shallower); one blink 2442 (3 f) |
| 2469 | crow | 'THIN-ner' (S 2484): gust 2469-2483 (in_out), held 10 f, settles back 2493-2513 |

**Swap frames (B first on screen):** 2476 crow `profile_thin_gust` (eased: mid of the ease), 2503 crow `profile_thin` (eased: mid of the ease)

**Reads:** crow profile_thin <-> profile_thin_gust (eased: lerp the feathers by blend), dy, blink

### Shot 27   frames 2531-2585   "Every night it"   camera push 1.0 -> 1.0461 about [420, 860] (5.12 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `tiny_night_rear` |  |

| frame | who | what |
|---|---|---|
| 2531 | all | QUIET. No beat: falling snow and the window's slight flicker (light `window` +-0.04) |

**Swap frames (B first on screen):** none

**Reads:** crow tiny_night_rear static; bg snow; st['light']['window'] (+-0.04 flicker)

### Shot 28   frames 2586-2699   "shook harder in the cold,"   camera pull 1.0956 -> 1.0 about [560, 760] (5.07 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `shiver_low_34R` | frost-thin, shivering: `shiv` saw 0-1 -> offset +2 px if shiv < .5 else -2 px |
| crow | `shiver_tight` | pulled tighter, smaller and rounder (eased 12 f) |

| frame | who | what |
|---|---|---|
| 2586 | crow | QUIET. The shiver is a drawing offset, not a camera shake: `shiv` saw, 8 f period (4 f each side) to 2638, then 4 f (on twos); one blink 2612 |
| 2638 | crow | 'COLD' (S 2651): pulls tighter 2638-2650 (eased) |

**Swap frames (B first on screen):** 2644 crow `shiver_tight` (eased: mid of the ease)

**Reads:** crow shiver_low_34R -> shiver_tight (eased), reads shiv (saw: +2 px when < .5, -2 px when >= .5), blink

### Shot 29   frames 2700-2771   "but its eyes never"   camera push 1.0 -> 1.06 about [520, 760] (5.07 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `eye_ecu_frost` | ECU profile eye, dull and frosted |
| crow | `eye_ecu_lockon_frost` | the same tilted into the lock-on (SINCERE: lerp the tilt by blend, never a snap) |

| frame | who | what |
|---|---|---|
| 2725 | crow | QUIET. 'NEV-er' (S 2746): L5 eases in 2725-2745 (in_out_cubic; draw the tilt by blend: B is NOT swapped in at .5); the tremble (1 px on twos) starts at 2735 and runs to the cut. No blink. NOT a joke |

**Swap frames (B first on screen):** 2735 crow `eye_ecu_lockon_frost` (sincere: mid of the ease)

**Reads:** crow eye_ecu_frost -> eye_ecu_lockon_frost: LERP the tilt by blend (no threshold swap); tremble saw (+-1 px on twos)

### Shot 30   frames 2772-2859   "left that door."   camera push 1.0 -> 1.0726 about [520, 720] (5.0 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `stakeout_lockon_frost` | frost-thin lock-on from the stake-out camera |

| frame | who | what |
|---|---|---|
| 2772 | all | QUIET. Only snow and a slow, shallow breath (1.5 px / 150 f) |

**Swap frames (B first on screen):** none

**Reads:** crow stakeout_lockon_frost (dy); bg snow

## Batch C - Artist C: shots 31-49

### Shot 31   frames 2860-2989   "Until one frozen morning, it"   camera push 1.0 -> 1.1087 about [420, 800] (5.05 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `tiny_high_frozen` | motionless (no breath) |

| frame | who | what |
|---|---|---|
| 2911 | light | QUIET. 'FRO-zen' (S 2912): light `sun` 0 -> 1 in_out 2911-2941; frost glitter loop; the crow still |

**Swap frames (B first on screen):** none

**Reads:** crow tiny_high_frozen static; st['light']['sun'] 0-1, ['glitter'] +-0.1

### Shot 32   frames 2990-3088   "fell off the fence,"   camera pull 1.0839 -> 1.0 about [540, 800] (5.14 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `dead_topdown` | lying on its side, eyes closed; NOTHING moves on the body |

| frame | who | what |
|---|---|---|
| 2990 | all | THE DEATH is this cut on 'fell' (word start 2990; the vowel is 3003): a new drawing, never a bend. Nothing on the body moves; a few flakes drift (one sparse layer); camera pull 1.0839 -> 1.0 |

**Swap frames (B first on screen):** none

**Reads:** crow dead_topdown static (no loop); bg snow_sparse

### Shot 33   frames 3089-3198   "and it didn't get up."   camera push 1.0 -> 1.095 about [540, 900] (5.23 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `dead_ground_34` | lying, from snow level; nothing moves |

| frame | who | what |
|---|---|---|
| 3089 | crow | QUIET. One flake drifts down from the cut and settles on the wing on 3109 ('DID-n't' S 3110; out_cubic, it is a falling flake already in the air); nothing else moves. Director locked: slow push for the drift rule |

**Swap frames (B first on screen):** none

**Reads:** crow dead_ground_34 static, reads flake 0-1 (top of frame -> on the wing)

### Shot 34   frames 3199-3319   "The stone never touched it."   camera push 1.0 -> 1.1028 about [600, 820] (5.14 %/s)

| actor | drawing | what |
|---|---|---|
| crow | `dead_head_wing_top` | dead head and wing tip, top-down |
| stone | `under_mound` | under a small snow mound |
| stone | `revealed_clean` | clean (the mound blown off: dissolve by blend) |

| frame | who | what |
|---|---|---|
| 3230 | stone | QUIET. The wind starts on 'NEV-er' (S 3230) and the stone is clean on 3250 (just before 'touched' 3255): dissolve 3230-3250 in_out; grains drift 3230-3270; then hold |

**Swap frames (B first on screen):** 3240 stone `revealed_clean` (dissolve: mid of the ease)

**Reads:** crow dead_head_wing_top static; stone under_mound -> revealed_clean (cross-fade by blend), grains 0-1

### Shot 35   frames 3320-3426   "The grudge did."   camera push 1.0 -> 1.0924 about [540, 900] (5.23 %/s)

| actor | drawing | what |
|---|---|---|
| post | `grooves_empty` | the empty post cap with the worn grooves, door beyond |
| crow | `dead_eye_corner` **ADD** | LEAD 2026-12-10: the crow's closed eye at the lower left (from 34's drawing), so the shot has a face; never moves |

| frame | who | what |
|---|---|---|
| 3320 | all | QUIET. Only the push 1.0 -> 1.0924 and the frost sparkle; the crow's closed eye at the lower left (actor `crow`, drawing dead_eye_corner, ADD) never moves |

**Swap frames (B first on screen):** none

**Reads:** post grooves_empty static; NEW actor crow = dead_eye_corner (closed eye, lower left, from 34's drawing; not in the shot list: read it from st['actors'].get('crow')); light glitter

### Shot 36   frames 3427-3586   "Psychologists call this rumination,"   camera push 1.0 -> 1.1345 about [560, 760] (5.07 %/s)

| actor | drawing | what |
|---|---|---|
| holder | `table_hunch_34R` | hunched at the table staring at the stone |
| holder | `turn_stone` | rolling the stone over with one ball hand (eased 16 f: lerp the hand by blend) |
| stone | `on_table` | `roll` 0-1 = turned over with the hand |

| frame | who | what |
|---|---|---|
| 3427 | holder | QUIET. Breath 2.5 px / 135 f; one blink 3487 |
| 3467 | tag_nolen | 'CALL' (S 3478): tag slides in 3467-3477 |
| 3510 | holder + stone | 'rumi-NA-tion' (S 3527): the stone turn 3510-3526 (eased), stone roll 3512-3526 |

**Swap frames (B first on screen):** 3518 holder `turn_stone` (eased: mid of the ease)

**Reads:** holder table_hunch_34R -> turn_stone (eased), dy, blink; stone on_table roll 0-1; tag_nolen slide

### Shot 37   frames 3587-3675   "replaying the same hurt"   camera push 1.0 -> 1.0717 about [420, 700] (4.89 %/s)

| actor | drawing | what |
|---|---|---|
| holder | `ots_rear34R_window` | over his shoulder at the window (breathing only) |
| replay | `throw_follow_grey` | grey replay in the glass, follow-through |
| replay | `throw_cycle` | the replay looping: `cyc` saw = wind-up / throw, on threes |

| frame | who | what |
|---|---|---|
| 3634 | replay | QUIET. 'SAME' (S 3643): the grey replay eases to the loop 3634-3642, then cycles (2 drawings on threes) to the cut |

**Swap frames (B first on screen):** 3638 replay `throw_cycle` (eased: mid of the ease)

**Reads:** holder ots_rear34R_window (dy); replay throw_follow_grey -> throw_cycle (cyc saw: drawing = floor(cyc*2)); tag_nolen static

### Shot 38   frames 3676-3783   "again and again."   camera pull 1.0885 -> 1.0 about [560, 700] (4.96 %/s)

| actor | drawing | what |
|---|---|---|
| holder | `close_34L_tracking` | close, eyes following the light band: `pupil` 0-1 = left to right |

| frame | who | what |
|---|---|---|
| 3676 | light + holder | QUIET. light `band` saw 0-1 every 36 f (crossings start 3692, 3728, 3764); `pupil` the same 3 f later; one blink 3764 |

**Swap frames (B first on screen):** none

**Reads:** holder close_34L_tracking reads pupil (saw 0-1), dy, blink; st['light']['band'] (saw 0-1 = the band's position across his face)

### Shot 39   frames 3784-3869   "The wound is old,"   camera push 1.0 -> 1.0727 about [520, 800] (5.13 %/s)

| actor | drawing | what |
|---|---|---|
| holder | `soft_behind_34` | soft behind |
| stone | `dusty_sill` | the dusty stone on the sill + cobweb (`wind` = cobweb sway) |

| frame | who | what |
|---|---|---|
| 3799 | tag_witvliet | QUIET. 'WOUND' (S 3792) is inside the first 15 f: the tag starts at 3799 (cut + 15) and arrives 3809; cobweb sway; one blink 3834 |

**Swap frames (B first on screen):** none

**Reads:** holder soft_behind_34 (dy, blink); stone dusty_sill (wind = cobweb sway px); tag_witvliet slide

### Shot 40   frames 3870-3970   "but the pain feels brand new"   camera push 1.0 -> 1.0828 about [540, 700] (4.97 %/s)

| actor | drawing | what |
|---|---|---|
| holder | `eyes_ecu_34L` | ECU eyes |
| holder | `eyes_flinch_flare` | brows knit, eyes squeezed (eased 8 f) |

| frame | who | what |
|---|---|---|
| 3928 | light + holder | QUIET. 'BRAND' (S 3939): flare 0 -> 1 3928-3938; the flinch 3932-3940 (eased, no overshoot) |

**Swap frames (B first on screen):** 3936 holder `eyes_flinch_flare` (eased: mid of the ease)

**Reads:** holder eyes_ecu_34L -> eyes_flinch_flare (eased), dy 1.5; st['light']['flare'] 0-1; tag_witvliet static

### Shot 41   frames 3971-4051   "every day."   camera push 1.0 -> 1.0677 about [540, 760] (5.08 %/s)

| actor | drawing | what |
|---|---|---|
| holder | `table_hunch_through_glass` | pixel-identical (no breath) |

| frame | who | what |
|---|---|---|
| 4004 | light | QUIET. TIME-LAPSE (rhyme of 15): 'DAY' (S 4005): light `days` 0 -> 2 in_out 4004-4044; the holder pixel-identical. Director locked: slow push for the drift rule |

**Swap frames (B first on screen):** none

**Reads:** holder table_hunch_through_glass static; st['light']['days'] (frac = time of day); tag_witvliet static

### Shot 42   frames 4052-4130   "Holding a grudge doesn't"   camera push 1.0 -> 1.0678 about [500, 900] (5.22 %/s)

| actor | drawing | what |
|---|---|---|
| holder | `hand_over_stone` | ball hand pressed over the stone, face beyond |

| frame | who | what |
|---|---|---|
| 4052 | holder | QUIET. No beat: the hand presses 2 px on a slow breath; one blink 4092 (face beyond) |

**Swap frames (B first on screen):** none

**Reads:** holder hand_over_stone (dy 2 px: the hand and shoulders), blink

### Shot 43   frames 4131-4234   "punish the one who hurt you."   camera pull 1.0852 -> 1.0 about [560, 700] (4.96 %/s)

| actor | drawing | what |
|---|---|---|
| boy | `asleep_34_pillow` | asleep, smiling |
| boy | `sleep_turn` | turned over, quilt pulled up (eased 12 f) |

| frame | who | what |
|---|---|---|
| 4175 | boy | QUIET. 'HURT' (S 4188): the turn 4175-4187 (eased, no overshoot); breathing 3 px / 135 f either side |

**Swap frames (B first on screen):** 4181 boy `sleep_turn` (eased: mid of the ease)

**Reads:** boy asleep_34_pillow -> sleep_turn (eased), dy

### Shot 44   frames 4235-4330   "They're inside, warm,"   camera push 1.0 -> 1.0771 about [700, 720] (4.87 %/s)

| actor | drawing | what |
|---|---|---|
| family | `table_window` | the family at the table in the warm window |
| family | `laugh_lean` | all three lean back laughing (eased 12 f) |

| frame | who | what |
|---|---|---|
| 4284 | family | QUIET. 'WARM' (S 4297): laugh_lean 4284-4296 (eased); laugh mouths open/mid every 8 f from 4290; laugh bob 1.5 px / 16 f |

**Swap frames (B first on screen):** 4290 family `laugh_lean` (eased: mid of the ease)

**Reads:** family table_window -> laugh_lean (eased), mouth 'laugh_open'/'laugh_mid', bob, dy; light window flicker

### Shot 45   frames 4331-4416   "living their life."   camera push 1.0 -> 1.0703 about [560, 700] (4.96 %/s)

| actor | drawing | what |
|---|---|---|
| boy | `table_cocoa_laugh` | laughing with cocoa |
| family | `laugh_behind` | mum and dad laughing behind |

| frame | who | what |
|---|---|---|
| 4331 | all | QUIET. No beat: laugh loops, small (boy bob 1.5 px / 16 f, family 1 px / 18 f); laugh mouths every 8 f, the family 4 f behind the boy |

**Swap frames (B first on screen):** none

**Reads:** boy table_cocoa_laugh (mouth, bob); family laugh_behind (mouth, bob)

### Shot 46   frames 4417-4545   "The one freezing on the fence"   camera push 1.0 -> 1.1059 about [520, 700] (4.96 %/s)

| actor | drawing | what |
|---|---|---|
| holder | `fence_crow_hunch` | on the fence post in the crow's hunch, frosted; `fog` 0-1 = breath cloud, `snow` 0-1 = snow on the shoulders |

| frame | who | what |
|---|---|---|
| 4417 | holder | QUIET. Breath fog clouds at 4433, 4476 (12 f up, 28 f fading); snow settles on the shoulders 4466-4486 ('FENCE' S 4487); one blink 4463 |

**Swap frames (B first on screen):** none

**Reads:** holder fence_crow_hunch reads fog 0-1, snowfall 0-1 (shoulder snow), dy, blink; bg snow

### Shot 47   frames 4546-4610   "is you."   camera push 1.0 -> 1.053 about [520, 700] (4.96 %/s)

| actor | drawing | what |
|---|---|---|
| holder | `fence_close_frost` | close, frosted, the window reflected in the eye |

| frame | who | what |
|---|---|---|
| 4562 | holder | QUIET. One breath fog 4562-4602 (over 'is YOU'); nothing else; no blink |

**Swap frames (B first on screen):** none

**Reads:** holder fence_close_frost reads fog 0-1, dy

### Shot 48   frames 4611-4683   "Send this to the friend who"   camera push 1.0 -> 1.059 about [640, 700] (4.91 %/s)

| actor | drawing | what |
|---|---|---|
| holder | `cafe_34L_relaxed` | laughing a little |
| holder | `human_lockon` | HUMAN LOCK-ON: the crow's tilt, one eye wide; shoulders (`crest`) up to the ears over 4 f |
| friends | `laugh_overlap` | three friends laughing (keep laughing) |
| bell | `still` |  |
| bell | `swing` | mid-swing: `cyc` saw = 3 swing drawings on twos |

| frame | who | what |
|---|---|---|
| 4644 | bell | 'TO' (S 4645): the bell swings from 4644 (3 drawings on twos to 4680) |
| 4664 | holder | 'FRIEND' (S 4663): human_lockon on 4664 (2 f swap, blend 1.06 -> 1, shoulders `crest` 4664-4668); his laugh mouth shuts on 4663; no reset, held across the cut into 49. EXCEPTION: the snap starts 21 f before the cut (inside the last 24 f): the payoff is on the word and the pose carries over the cut |

**Swap frames (B first on screen):** 4644 bell `swing`, 4664 holder `human_lockon`

**Reads:** holder cafe_34L_relaxed -> human_lockon (crest = shoulders 0-1.08), mouth; friends laugh_overlap (mouth, bob); bell still -> swing (cyc)

### Shot 49   frames 4684-4803   "still can't let it go."   camera push 1.0 -> 1.0985 about [560, 700] (4.96 %/s)

| actor | drawing | what |
|---|---|---|
| holder | `human_lockon_close` | close lock-on, one eye on the door |
| holder | `lockon_narrow` | the narrowed eye narrowed a little more (eased 6 f) |
| friends | `soft_laugh` | laughing soft behind |
| friends | `nudge` | a friend nudges his arm, laughing |

| frame | who | what |
|---|---|---|
| 4684 | holder | opens on the held lock-on (crest 1); no reset to the card; one slow breath from 4747 |
| 4734 | friends + holder | 'LET' (S 4733): the nudge on 4734 (settle 6 f); his eye narrows 4737-4743 (eased); then held 61 f to the card |

**Swap frames (B first on screen):** 4734 friends `nudge`, 4740 holder `lockon_narrow` (react: mid of the ease)

**Reads:** holder human_lockon_close -> lockon_narrow (eased), crest 1, dy; friends soft_laugh -> nudge (mouth, bob)

## End card

Frames 4804-4978: the standard UNLEARN card; no beats.

## Changes from the Director's plan

- Every beat moved from word start + 1 to the stressed vowel (+1 for jokes, -1 for the rest; table below). s/f/th/st words moved 7-15 f.
- Locked shots (2, 11, 15, 22-24, 33, 41) now drift (lead: >= 0.5 px a frame on every shot); the rule-of-three shots share one framing and rate.
- 1: the throw lands on the vowel of 'stone' (64), 16 f before the cut (inside the last 24 f; a 2 f swap + 5 f smear). 4: the membrane on cut + 15 (308 = S + 2).
- 9: the eye dart lands on 'stepped' (862): 'out-SIDE' (892) is inside the last 24 f. 14: crack on 1361, bottle down 1376, door shut 1396.
- 18: the double-take lands on 'seeds' (1812) and holds only 14 f to the cut (the Memer asked 30). 25: window 2321 and birds 2345 as the Director placed them (no word in the pause).
- 34: the wind starts on 'never' (3230), the stone is clean by 3250, before 'touched'. 35: the crow's closed eye added at the lower left (lead decision, ADD id `dead_eye_corner`).
- 39: the tag slides in from cut + 15 (3799-3809): 'wound' is inside the first 15 f. 48: the payoff snap is 21 f before the cut (on 'friend') and is held across it.
- Lock-ons: one recipe for all (no wind-up), so G12 copies the crow exactly. The quiet zone has no overshoot anywhere.

## Stress table (beat words)

| word | text | word starts | S (stressed vowel) | how read |
|---|---|---|---|---|
| 5 | stone | 48 | 63 | STONE: s hiss 48-58, t burst 62, o 63 (word start 48) |
| 8 | crow. | 94 | 103 | CROW: k 94, r 95-102, o 103 |
| 11 | but | 223 | 225 | BUT: b 223-224, u 225 |
| 14 | never | 263 | 263 | NEV-er: n + e 263 (weak after 'crow'), v 264-273, er 276 |
| 15 | forgot. | 293 | 306 | for-GOT: for 294-298, g 299-305, o 306 |
| 19 | on, | 420 | 420 | ON: o 420 |
| 24 | food. | 513 | 522 | FOOD: f 512-520, oo 522 |
| 28 | one | 618 | 630 | ONE: w glide 618-628, o 630 |
| 29 | thing. | 644 | 654 | THING: th 646-653, i 654 |
| 33 | boy. | 748 | 753 | BOY: b 751-752, oi 753 |
| 37 | stepped | 853 | 863 | STEPPED: s 854-859, t 862, e 863 |
| 41 | dove | 943 | 944 | DOVE: d 943, o 944 |
| 44 | sky | 990 | 1001 | SKY: s 989-997, k 1000, ai 1001 |
| 51 | inside, | 1145 | 1164 | in-SIDE: in 1145-1154, s 1155-1162, ai 1164 |
| 54 | sat | 1249 | 1261 | SAT: s 1250-1259, a 1261 |
| 57 | fence | 1282 | 1289 | FENCE: f 1282-1288, e 1289 |
| 59 | waited. | 1352 | 1360 | WAIT-ed: w 1352-1359, ei 1360 |
| 61 | passed | 1452 | 1461 | PASSED: s of 'Days' 1451-1455, p 1459, a 1461 |
| 63 | that, | 1490 | 1495 | THAT: th 1490-1494, a 1495 |
| 65 | weeks, | 1546 | 1550 | WEEKS: hedge: w 1546-1548, ee 1549-1561 at one level (glide); s 1568. Frame check |
| 68 | came. | 1644 | 1651 | CAME: k 1646-1648, ei 1651 |
| 73 | busy | 1752 | 1757 | BUS-y: b 1755-1756, u 1757 |
| 75 | seeds, | 1793 | 1811 | SEEDS: s 1800-1810, ee 1811 |
| 77 | shelter, | 1854 | 1871 | SHEL-ter: sh 1862-1869, e 1871 |
| 79 | ready. | 1916 | 1918 | READ-y: hedge: r 1916-1917, e 1918 (flat level). Frame check |
| 91 | waiting | 2235 | 2237 | WAIT-ing: hedge: w 2235-2236, ei 2237 (flat level). Frame check |
| 99 | thinner. | 2471 | 2484 | THIN-ner: th 2472-2482, i 2484 |
| 107 | cold, | 2645 | 2651 | COLD: k 2646-2648, o 2651 |
| 111 | never | 2740 | 2746 | NEV-er: n 2745, e 2746 |
| 117 | frozen | 2898 | 2912 | FRO-zen: f 2902-2911, o 2912 |
| 120 | fell | 2990 | 3003 | FELL: f 2991-3002, e 3003 (the cut is 2990, the word start: the Director's) |
| 126 | didn't | 3106 | 3110 | DID-n't: d 3108, i 3110 |
| 131 | never | 3229 | 3230 | NEV-er: n + e 3229-3231, v 3232-3240 |
| 138 | call | 3467 | 3478 | CALL: k 3467-3477, aw 3478 |
| 140 | rumination, | 3502 | 3527 | rumi-NA-tion: ru 3511, mi 3516, n 3521-3525, a 3527 |
| 143 | same | 3630 | 3643 | SAME: s 3630-3642, ei 3643 |
| 146 | and | 3710 | 3710 | AND: a 3710 (the light pass is a loop, not anchored) |
| 149 | wound | 3790 | 3792 | WOUND: hedge: w 3790-3791, oo 3792 (flat level) |
| 156 | brand | 3924 | 3939 | BRAND: s of 'feels' 3924-3927, b 3928-3934, r 3935-3938, a 3939 |
| 159 | day. | 3999 | 4005 | DAY: y of 'every' 3999-4001, d 4002-4004, ei 4005 |
| 168 | hurt | 4179 | 4188 | HURT: h 4179-4187, ur 4188 |
| 172 | warm, | 4294 | 4297 | WARM: w 4294-4296, a 4297 |
| 181 | fence | 4479 | 4487 | FENCE: f 4478-4485, e 4487 |
| 186 | to | 4635 | 4645 | TO: s of 'this' 4634-4639, t 4642, oo 4645 |
| 188 | friend | 4656 | 4663 | FRIEND: f 4654-4661, r 4662, e 4663 |
| 192 | let | 4731 | 4733 | LET: l 4731-4732, e 4733 |

## Landing check (through build/timeline.py)

| shot | word | S | rule | planned | shown | window | gag | what |
|---|---|---|---|---|---|---|---|---|
| 1 | stone | 63 | gag | 64 | 64 | 63-66 | G1 | THE THROW: wind-up drawing -> follow-through (wind-up 6 f before; settle 6 f) |
| 2 | crow. | 103 | gag | 104 | 104 | 103-106 | G1 | the stone whips past the crown (mid-crossing); the crow does NOT move |
| 3 |  | None | free | 180 | 180 | 179-181 |  | head turns down to the stone (cut + 15 .. + 21; 'missed' is inside the first 15 f) |
| 3 | but | 225 | gag | 226 | 226 | 225-228 | G1/L0 | LOCK-ON L0 onto the boy |
| 3 | but | 225 | react | 230 | 230 | 227-230 |  | far away, his smile drains (starts as the crest is up) |
| 3 | never | 263 | beat | 262 | 262 | 260-264 |  | source tag slides in from the left (10 f) |
| 4 | forgot. | 306 | gag | 308 | 308 | 306-309 | G2 | the membrane shutter (B from the middle of the 4 f sweep) |
| 5 | on, | 420 | beat | 419 | 419 | 417-421 |  | the crow shuffles into the stake-out hunch; the head trails 3 f (head.blend) |
| 6 | food. | 522 | gag | 523 | 523 | 522-525 | G3 | the worm stops on the toe and looks up at the crow |
| 6 |  | None | free | 551 | 551 | 550-552 |  | the worm gives up and crawls off (28 f after the look-up) |
| 7 | one | 630 | gag | 631 | 631 | 630-633 | G4b | LOCK-ON L1: tracking in hard 2 f steps every 8 f |
| 7 | thing. | 654 | gag | 655 | 655 | 654-657 | G4b | the boy stops; the head stops dead on the same frame |
| 8 | boy. | 753 | gag | 754 | 754 | 753-756 | G4b | the boy turns and looks straight up at the crow (eyes lead by 3 f) |
| 9 | stepped | 863 | beat | 862 | 862 | 860-864 |  | eyes dart right, the umbrella twitches with them (eased 10 f) |
| 10 | dove | 944 | gag | 945 | 945 | 944-947 | G5 | the DIVE starts (3-drawing cycle on twos, drop t squared) |
| 10 | sky | 1001 | gag | 1002 | 1002 | 1001-1004 | G5 | wings flare wide at the bottom, beak open: the scold |
| 11 |  | None | free | 1062 | 1062 | 1061-1063 |  | he bolts inside (2 sprint drawings) |
| 11 |  | None | free | 1070 | 1070 | 1069-1071 |  | the door SLAMS |
| 12 | inside, | 1164 | free | 1163 | 1163 | 1162-1164 |  | he hooks the curtain aside and leans his eye to the gap |
| 12 | inside, | 1164 | gag | 1165 | 1165 | 1164-1167 | G6 | the crow's lock-on eye is RIGHT THERE in the gap |
| 12 |  | None | free | 1185 | 1185 | 1184-1186 |  | RECOIL flat against the wall (20 f after the reveal) |
| 13 | sat | 1261 | beat | 1260 | 1260 | 1258-1262 |  | folds its wings and settles into the stake-out hunch |
| 13 | fence | 1289 | beat | 1288 | 1288 | 1286-1290 |  | the door handle turns (the trigger) |
| 13 | fence | 1289 | gag | 1290 | 1290 | 1289-1292 | G7b/L2 | LOCK-ON L2 snap, crest up, body sleeks |
| 14 | waited. | 1360 | gag | 1361 | 1361 | 1360-1363 | G7b | the door opens a crack... |
| 14 |  | None | free | 1376 | 1376 | 1375-1377 |  | ...a ball hand sets down an empty milk bottle |
| 14 |  | None | free | 1396 | 1396 | 1395-1397 |  | the hand withdraws, the door shuts |
| 15 | passed | 1461 | beat | 1460 | 1460 | 1458-1462 |  | the light starts to cycle (days 0 -> 3 over 60 f) |
| 15 | that, | 1495 | gag | 1496 | 1496 | 1495-1498 | G8 | the snail reaches the tail and crosses it (on twos, 30 f) |
| 16 | weeks, | 1550 | gag | 1553 | 1553 | 1550-1553 | G8/L3 | LOCK-ON L3: a dry leaf taps the door; the head snaps |
| 17 | came. | 1651 | beat | 1650 | 1650 | 1648-1652 |  | the stone disappears under the snow (dissolve 20 f) |
| 18 | busy | 1757 | gag | 1758 | 1758 | 1757-1760 | G9 | the jay lands with the acorn |
| 18 | seeds, | 1811 | gag | 1812 | 1812 | 1811-1814 | G9 | DOUBLE-TAKE: from the door square back onto the crow, acorn in beak |
| 19 | shelter, | 1871 | gag | 1872 | 1872 | 1871-1874 | G9 | a sparrow pushes the feather in and the third sparrow's head pops out |
| 20 | ready. | 1918 | gag | 1919 | 1919 | 1918-1921 | G9 | the low crow calls down at ours; ours does not move |
| 24 | waiting | 2237 | gag | 2238 | 2238 | 2237-2240 | G11/L4 | LOCK-ON L4, mock-epic: snap, crest full, the cap slides off, the backlight blazes |
| 25 |  | None | free | 2321 | 2321 | 2320-2322 |  | the boy shuts the window and goes (+30 after 'revenge' starts; the feeder is the undercut on the cut) |
| 25 |  | None | free | 2345 | 2345 | 2344-2346 |  | the jay and three sparrows land on the feeder and peck |
| 26 | thinner. | 2484 | beat | 2483 | 2483 | 2481-2485 |  | a cold gust parts the breast feathers, eased 14 f (not a joke) |
| 28 | cold, | 2651 | beat | 2650 | 2650 | 2648-2652 |  | it pulls itself tighter (a smaller, rounder drawing); the shiver gets faster |
| 29 | never | 2746 | beat | 2745 | 2745 | 2743-2747 |  | L5 SINCERE: the head eases into the lock-on over 20 f and trembles |
| 31 | frozen | 2912 | beat | 2911 | 2911 | 2909-2913 |  | the first weak sunlight starts to creep onto the fence and the crow (30 f) |
| 33 | didn't | 3110 | beat | 3109 | 3109 | 3107-3111 |  | a snowflake settles on the folded wing |
| 34 | never | 3230 | free | 3250 | 3250 | 3249-3251 |  | a breath of wind brushes the snow off the stone (starts on 'never', clean by 'touched') |
| 36 | call | 3478 | beat | 3477 | 3477 | 3475-3479 |  | source tag slides in |
| 36 | rumination, | 3527 | beat | 3526 | 3526 | 3524-3528 |  | he rolls the stone over with one ball hand (16 f) |
| 37 | same | 3643 | beat | 3642 | 3642 | 3640-3644 |  | the replay snaps back to the wind-up and throws again (cycle) |
| 39 | wound | 3792 | free | 3809 | 3809 | 3808-3810 |  | source tag slides in (starts cut + 15: 'wound' is in the first 15 f) |
| 40 | brand | 3939 | beat | 3938 | 3938 | 3936-3940 |  | the replay in his eyes flares warm and bright |
| 40 | brand | 3939 | react | 3932 | 3932 | 3929-3932 |  | he flinches (brows knit, eyes squeeze), starting 4 f into the flare |
| 41 | day. | 4005 | beat | 4004 | 4004 | 4002-4006 |  | the light swings day, night, day (2 cycles in 40 f) |
| 43 | hurt | 4188 | beat | 4187 | 4187 | 4185-4189 |  | he turns over in his sleep, smiling, pulling the quilt up |
| 44 | warm, | 4297 | beat | 4296 | 4296 | 4294-4298 |  | the family laughs (lean-back laugh drawing) |
| 46 | fence | 4487 | beat | 4486 | 4486 | 4484-4488 |  | his breath fogs and snow settles on his shoulders; he does not move |
| 48 | to | 4645 | beat | 4644 | 4644 | 4642-4646 |  | the door opens a crack and the bell swings (3 drawings on twos) |
| 48 | friend | 4663 | gag | 4664 | 4664 | 4663-4666 | G12 | PAYOFF: his head snaps to the crow's lock-on; shoulders rise over 4 f |
| 49 | let | 4733 | gag | 4734 | 4734 | 4733-4736 | G12 | a friend nudges his arm, laughing |
| 49 | let | 4733 | react | 4737 | 4737 | 4735-4738 |  | he does not move; only the narrowed eye narrows a little more (starts 3 f after the nudge) |
