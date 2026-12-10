cd /home/user/Blender-project/video/crow_resentment/build
python3 render.py part 1426 1538 out/parts/p01426_01538.mp4 &
python3 render.py part 1991 2048 out/parts/p01991_02048.mp4; wait
python3 render.py part 2048 2137 out/parts/p02048_02137.mp4 &
python3 render.py part 2137 2212 out/parts/p02137_02212.mp4; wait
python3 render.py part 2212 2290 out/parts/p02212_02290.mp4
echo ALLDONE
