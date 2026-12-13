#!/bin/bash
# Artist A: render stills (args: frames) two at a time into work/A/f<frame>.png
cd /home/user/Blender-project/video/lizard_chicken
export LIZARD_BEATS=$PWD/beats_full.json
echo "$@" | tr ' ' '\n' | xargs -P 2 -I{} sh -c 'python3 build/render.py still {} work/A/f{}.png 2>&1 | grep -v Fontc | tail -1'
