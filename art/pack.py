import json,os,sys
import numpy as np
from PIL import Image
sys.argv=['x'];
from builds import B,P
items=[]
def load(name,below):
    a=np.array(Image.open('out/%s.png'%name)).astype(np.float32);H,W=a.shape[:2]
    al=a[...,3];lum=a[...,:3].max(-1)
    sh=lum<10 # shadow catcher pixels: soften and tint
    al2=np.where(sh,np.clip((al-14)*.74,0,150),al);a[...,3]=al2
    a[sh]=np.stack([np.full(sh.sum(),18),np.full(sh.sum(),28),np.full(sh.sum(),44),al2[sh]],-1)
    ys,xs=np.where(a[...,3]>3);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    return Image.fromarray(a[y0:y1,x0:x1].astype(np.uint8)),int(W//2-x0),int(H-below-y0)
for n,(k,h,f,o) in B.items():
    im,ax,ay=load(n,k*32+20);items.append((n,im,ax,ay))
for p in P:
    for d in range(4):
        for f in range(4):
            n='p_%s_%d_%d'%(p,d,f);im,ax,ay=load(n,34);items.append((n,im,ax,ay))
for w,c in(('ham',3),('saw',2),('axe_farmer',3),('axe_woman2',3),('hoe_farmer',3),('hoe_woman2',3)):
    for d in range(4):
        for f in range(c):
            n='work_%s_%d_%d'%(w,d,f);im,ax,ay=load(n,34);items.append((n,im,ax,ay))
for p in P:
    if p!='hauler':
        im=Image.open('out/f_%s.png'%p).convert('RGBA');items.append(('f_'+p,im,74,176))
items.sort(key=lambda t:-t[1].height)
W=2560;x=y=h=0;pos={};pl=[]
for n,im,ax,ay in items:
    if x+im.width+2>W:x=0;y+=h+2;h=0
    pos[n]=[x,y,im.width,im.height,ax,ay];pl.append((im,x,y));x+=im.width+2;h=max(h,im.height)
A=Image.new('RGBA',(W,y+h));[A.paste(im,(a,b)) for im,a,b in pl]
A.save('../site/sprites.webp',quality=88,alpha_quality=95,method=6);open('../site/atlas.js','w').write('// sprite: [x,y,w,h,anchorX,anchorY] in the sheet; drawn at half size\nconst ATLAS='+json.dumps(pos,separators=(',',':'))+';\n')
print(A.size,os.path.getsize('../site/sprites.webp'));bg=Image.new('RGBA',A.size,(120,165,75,255));bg.alpha_composite(A);bg.convert('RGB').save('sheet.png')
