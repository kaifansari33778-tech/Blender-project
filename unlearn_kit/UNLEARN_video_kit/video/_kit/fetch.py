"""python fetch.py name=id_suffix ...   downloads into v3/<name>.png, cuts magenta unless name starts with bg_/sc_, writes a preview sheet."""
import sys, subprocess, os
from PIL import Image
BASE='https://media3.dzine.ai/stylar_product/p/22276612/banana3imageedit/1_output_'
names=[]
for a in sys.argv[1:]:
    n,u=a.split('=')
    p=f'v3/{n}.png'
    if not os.path.exists(p):
        url = u if u.startswith('http') else (BASE.replace('banana3imageedit', u.split('/')[0]) + u.split('/')[1] if '/' in u else BASE + u)
        tmp = p + '.dl'
        subprocess.run(['curl','-sSfL','-o',tmp,url],check=True)
        Image.open(tmp).convert('RGB').save(p)          # some models hand back webp: always store real png
        os.remove(tmp)
    if not n.startswith(('bg_','sc_')) and not os.path.exists(f'v3/{n}_rgba.png'):
        subprocess.run([sys.executable,'layers.py','cut',p,f'v3/{n}_rgba.png'],check=True,stdout=subprocess.DEVNULL)
    names.append(n)
tw,th=255,453
sheet=Image.new('RGB',(tw*len(names),th),(40,90,60))
for i,n in enumerate(names):
    q=f'v3/{n}_rgba.png' if os.path.exists(f'v3/{n}_rgba.png') else f'v3/{n}.png'
    im=Image.open(q).convert('RGBA').resize((tw,th))
    sheet.paste(im,(tw*i,0),im)
sheet.save('v3/_view.jpg',quality=82)
print(names)
