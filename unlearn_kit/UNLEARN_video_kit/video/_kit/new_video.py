"""python video/_kit/new_video.py <story>   makes video/<story>/dzine with the whole kit, ready to work in."""
import sys, os, shutil, glob
K = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(os.path.dirname(K), sys.argv[1], 'dzine')
os.makedirs(os.path.join(D, 'v3'), exist_ok=True)
for p in glob.glob(K + '/*.py') + [K + '/dzine_helpers.js']:
    q = os.path.join(D, os.path.basename(p))
    if os.path.basename(p) != 'new_video.py' and not os.path.exists(q):
        shutil.copy(p, q)
print('ready:', D)
