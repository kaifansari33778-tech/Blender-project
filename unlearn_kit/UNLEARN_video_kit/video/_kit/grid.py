import sys
from PIL import Image, ImageDraw
import numpy as np
for name in sys.argv[1:]:
    im=Image.open(f'v3/{name}_rgba.png')
    a=np.array(im)[...,3]; ys,xs=np.where(a>20); print(name,'bbox',xs.min(),ys.min(),xs.max(),ys.max())
    bg=Image.new('RGBA',im.size,(255,255,255,255)); bg.alpha_composite(im)
    d=ImageDraw.Draw(bg)
    for x in range(0,im.width,100): d.line([(x,0),(x,im.height)],fill=(0,160,255,255),width=2)
    for y in range(0,im.height,100): d.line([(0,y),(im.width,y)],fill=(0,160,255,255),width=2)
    bg=bg.convert('RGB').resize((im.width//2,im.height//2))
    d=ImageDraw.Draw(bg)
    for x in range(0,im.width,200): d.text((x//2+3,3),str(x),fill=(255,0,0))
    for y in range(0,im.height,200): d.text((3,y//2+3),str(y),fill=(255,0,0))
    bg.save(f'v3/_grid_{name}.jpg',quality=85)
