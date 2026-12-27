import builds
from lib import *
setup(40);T=lambda:mat('#e0a83a',amt=.08);SK=lambda:mat('#9a6440',amt=.05);WD=lambda:mat('#b98a4e');ST=lambda:mat('#8f9aa0',rough=.3,metal=.6)
def arm(y,th):
    s=(0,y,.38);h=(math.sin(th)*.17,y*.8,.38-math.cos(th)*.17);rod(s,h,.023,T());ball(*h,.027,SK(),sub=1);return h
def pose(w,f):
    builds.person('builder',0,False)
    if w=='ham':
        th=(2.45,1.75,1.05)[f];h=arm(.09,th);arm(-.09,.75);hd=(3.5,2.3,1.35)[f]
        e=(h[0]+math.sin(hd)*.17,h[1],h[2]-math.cos(hd)*.17);rod(h,e,.013,WD());n=(math.cos(hd),math.sin(hd))
        rod((e[0]-n[0]*.05,e[1],e[2]-n[1]*.05),(e[0]+n[0]*.05,e[1],e[2]+n[1]*.05),.03,ST(),8);return(-5,4,15)[f]
    x=(.0,.09)[f];rod((0,.09,.38),(.11+x,.06,.27),.023,T());ball(.11+x,.06,.27,.027,SK(),sub=1);rod((0,-.09,.38),(.2,-.05,.24),.023,T());ball(.2,-.05,.24,.026,SK(),sub=1)
    q=[(.12+x,.29),(.38+x,.225),(.38+x,.2),(.12+x,.2)]
    mesh([(a,y,z) for y in(.062,.074) for a,z in q],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],mat('#c3ccd0',rough=.6))
    box(.27,-.16,.17,.33,.2,.2,WD());[rod((.3,y,.17),(.3+q,y,0),.012,WD()) for y in(-.12,.16) for q in(-.06,.06)];return(8,14)[f]
for w,c in(('ham',3),('saw',2)):
    for d in range(4):
        for f in range(c):
            reset();stage(1);tilt=pose(w,f);piv=bpy.data.objects.new('p',None);S.collection.objects.link(piv)
            for o in S.objects:
                if o.type=='MESH' and not o.is_shadow_catcher:o.parent=piv
            piv.rotation_mode='ZYX' if 0 else 'XYZ';piv.rotation_euler=(0,math.radians(tilt if w=='ham' else 0),math.radians([90,0,-90,180][d]));shoot('out/work_%s_%d_%d.png'%(w,d,f),96,96,34)
