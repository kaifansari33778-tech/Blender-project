#!/bin/bash
cd /home/user/Blender-project/video/two_frogs/build
for r in "3459 3569" "3358 3459" "4632 4778" "4472 4632" "3083 3182" "2970 3083" "3569 3661" "3182 3272" "3272 3358" "3755 3844" "155 252"; do
  echo "== $r $(date +%T)"
  python3 render.py run 1 --range $r 2>&1 | grep -E "done|FAIL|Error|Traceback|exited|line [0-9]+" | tail -8
done
echo ALLDONE
