#!/bin/bash
cd /home/user/Blender-project/video/two_frogs/build
for r in "0 155" "155 252" "252 322" "2970 3083" "3083 3182" "3182 3272" "3272 3358" "3358 3459" "3459 3569" "3569 3661" "3661 3755" "3755 3844" "4099 4259" "4259 4356" "4356 4472" "4472 4632" "4632 4778" "4778 4905" "4905 5087"; do
  python3 render.py run 1 --range $r 2>&1 | grep -E "done|FAIL|Error|Traceback|exited|rror"; echo "R $r"
done
echo ALLDONE
