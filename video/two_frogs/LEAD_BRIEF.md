# two_frogs - lead brief (read this first, then your guide and RULEBOOK.md)

Project root: /home/user/Blender-project   Story folder: video/two_frogs
Input: narration_raw.mp3 (87.4 s, mono 44.1 kHz), transcript_rough.txt (faster-whisper small.en, rough).

## The story (already recorded - never rewrite the words)
A motivational fable, "The two frogs in the pit". Two frogs fall into a deep pit. The other frogs gather at the edge and shout
"you'll never get out, stop trying, it's over, just give up". Frog 1 believes them, stops, sits in the mud, closes his eyes.
Frog 2 keeps jumping (hits the wall, falls; slips, lands on his back), the crowd gets louder ("Stop! Are you stupid? It's impossible!"),
he jumps harder, higher, again and again, and is out. Silence. "How did you do that? Didn't you hear us?" He smiles and points to his ears:
he was deaf; he thought they were cheering, every "give up" he heard as "keep going". Moral: there will always be people at the edge of
your pit telling you it's too deep, too hard, too late; not every voice deserves your ears; the day you stop listening to the wrong ones
is the day you climb out. End: "Follow UNLEARN for more stories like this." (end card starts on "Follow").

## Mode
The user said "Make full video of this": NO sample stills to the user. The lead gates every sheet itself and delivers only the finished video.
Page: UNLEARN (end card: scenelib.end_card, assets/unlearn_host_cta.jpg).

## House notes that matter here
- Animals are real animals (USER_STANDING_RULES "animals-as-animals"): frogs crouch on four legs, big folded back legs, webbed toes, hop and
  cling; cartoon faces (eyes, brows, mouth when speaking) kept. No frog stands like a human or has hands.
- An older Unlearn frog video (2026-12-01, tower, RULEBOOK line ~455) existed in an old style; this one is new, in the depthlight style, a PIT,
  not a tower. Do not reuse that cover title.
- The deaf frog: NO joke at his deafness. The reveal is sincere and warm. The moral section is sincere: no gags there.
- Gags may live in the crowd's heckling (they are the comedy: comment-section energy) and in frog 1's give-up, kept kind.
- Voice only, no music, no sfx. Hard cuts only. Every shot has a face (frog or person).
- Moral section (71-84 s): we may cut to people (ball-head characters) at the edge of a person's "pit" (a metaphor), as crab_pulls did.

## This machine (Linux, not Windows)
- python3 (3.13), 4 CPU cores, 15 GB RAM. numpy, opencv (cv2), skia-python, Pillow, faster-whisper, pyloudnorm, ffmpeg/ffprobe installed.
- Fonts: assets/fonts/ holds Linux stand-ins under the Windows file names (ARLRDBD.TTF, ariblk.ttf, arialbd.ttf, ...).
  agents/artist/kit/doodle.py FONTS falls back to it automatically. Any code that hard-codes "C:/Windows/Fonts" must use doodle.FONTS instead.
- faster-whisper cannot decode the mp3: ffmpeg -> 16 kHz mono wav -> wave module -> float32 numpy array.
- Use `python3`. Keep scratch files in your story subfolders (work/), not the repo root.

## Models to copy
- video/crab_pulls: closest story shape (animals in a container, crowd pressure, a moral section with people). Look at its sheets.
- video/genius_habits: the newest and best build code (render.py, beats with drawing/drawing_b/blend, verify_parts.py). Copy ITS build/.

Privacy: never put the user's name, email or any personal detail into any request to an outside service.
