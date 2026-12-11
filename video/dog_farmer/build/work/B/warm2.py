import sys; sys.path.insert(0, "/home/user/Blender-project/video/dog_farmer/build"); ids = [int(x) for x in sys.argv[1:]]; sys.argv = ["x"]
import shots_B as S, time
for sid in ids:
    t = time.time(); St = S.shot_states(sid)
    for k in St: St[k]
    print("warm", sid, round(time.time() - t, 1), flush=True)
