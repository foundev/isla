import sys,time
from builds import *
import builds
sel=sys.argv[1:];setup(int(os.environ.get('SPP','40')));os.makedirs('out',exist_ok=True)
for name,(n,h,fn,k) in B.items():
    if sel and name not in sel:continue
    p='out/%s.png'%name
    if os.path.exists(p) and not sel:continue
    t=time.time();reset();stage(n,k.get('shadow',True));fn();pad=40
    W=n*128+pad*2+40+(int(h*.8) if h>200 else 0);H=n*64+h+pad;W+=W%2;shoot(p,W,H,n*32+pad//2);print('##',name,W,H,round(time.time()-t,1),flush=True)
if not sel or 'people' in sel:
    for k in builds.P:
        for d in range(4):
            for f in range(4):
                p='out/p_%s_%d_%d.png'%(k,d,f)
                if os.path.exists(p) and not sel:continue
                reset();stage(1);person(k,f)
                # d: 0=+gx(+Y) 1=+gy(+X) 2=-gx 3=-gy
                r=[90,0,-90,180][d];piv=bpy.data.objects.new('p',None);S.collection.objects.link(piv)
                for o in S.objects:
                    if o.type=='MESH' and not o.is_shadow_catcher:o.parent=piv
                piv.rotation_euler=(0,0,math.radians(r));shoot(p,96,96,34)
    print('## people')
