"""Writes Masala launcher icons into the generated Android project."""
import os
from PIL import Image, ImageDraw
GOLD=(242,169,0); CREAM=(251,246,238); CHAR=(43,42,40); RED=(200,55,45)
def bowl(size, bg=None, inset=1.0):
    S=size*4
    im=Image.new('RGBA',(S,S),bg or (0,0,0,0)); d=ImageDraw.Draw(im)
    k=S/108*inset; o=(S-S*inset)/2
    def X(v): return o+v*k
    # steam
    for cx in (40,54,68):
        d.arc([X(cx-6),X(16),X(cx+6),X(32)],200,340,fill=CREAM,width=int(3*k))
    # bowl
    d.pieslice([X(20),X(34),X(88),X(94)],0,180,fill=CREAM)
    d.ellipse([X(20),X(46),X(88),X(60)],fill=RED)
    for bx in (36,54,68):
        d.rounded_rectangle([X(bx),X(48),X(bx+9),X(56)],radius=int(2*k),fill=(246,213,142))
    return im.resize((size,size),Image.LANCZOS)
res='android/app/src/main/res'
dens={'mdpi':1,'hdpi':1.5,'xhdpi':2,'xxhdpi':3,'xxxhdpi':4}
for n,m in dens.items():
    d=f'{res}/mipmap-{n}'
    if not os.path.isdir(d): continue
    fg=bowl(int(108*m),None,0.72); fg.save(f'{d}/ic_launcher_foreground.png')
    legacy=Image.new('RGBA',(int(48*m),)*2,GOLD); b=bowl(int(48*m),None,0.82); legacy.alpha_composite(b)
    legacy.save(f'{d}/ic_launcher.png')
    r=Image.new('RGBA',legacy.size,(0,0,0,0)); mask=Image.new('L',legacy.size,0); ImageDraw.Draw(mask).ellipse([0,0,legacy.size[0]-1,legacy.size[1]-1],fill=255)
    r.paste(legacy,(0,0),mask); r.save(f'{d}/ic_launcher_round.png')
bgx=f'{res}/values/ic_launcher_background.xml'
if os.path.isdir(f'{res}/values'):
    open(bgx,'w').write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#F2A900</color>\n</resources>\n')
print('icons written')
