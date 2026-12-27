import builds
from lib import *
setup(40);T=lambda:mat('#e0a83a',amt=.08);SK=lambda:mat('#9a6440',amt=.05);WD=lambda:mat('#b98a4e');ST=lambda:mat('#8f9aa0',rough=.3,metal=.6)
SH=lambda:mat(builds.P[who_][1],amt=.08);SK2=lambda:mat(builds.P[who_][0],amt=.05);who_='farmer'
def arm(y,th):
    s=(0,y,.38);h=(math.sin(th)*.17,y*.8,.38-math.cos(th)*.17);rod(s,h,.023,T());ball(*h,.027,SK(),sub=1);return h
def tool(w,f):
    # long-handled tools, both hands: raised, halfway, landed
    ax=w=='axe';th=((2.5,1.8,1.25) if ax else (2.3,1.5,.8))[f];hd=((3.3,2.1,1.45) if ax else (2.9,1.7,.62))[f]
    h=(math.sin(th)*.15,0,.38-math.cos(th)*.15)
    for y in(-.085,.085):rod((0,y,.38),(h[0],y*.3,h[2]),.023,SH());ball(h[0],y*.3,h[2],.026,SK2(),sub=1)
    L=.24 if ax else .32;b=(h[0]-math.sin(hd)*.07,0,h[2]+math.cos(hd)*.07);e=(h[0]+math.sin(hd)*L,0,h[2]-math.cos(hd)*L);rod(b,e,.012,WD())
    n=(math.cos(hd),math.sin(hd));s=-1 if ax else -1;m=mat('#c3ccd0',rough=.6)
    q=[(e[0]+n[0]*a+math.sin(hd)*c,e[2]+n[1]*a-math.cos(hd)*c) for a,c in(((.015,.03),(-.085,.05),(-.085,-.055),(.015,-.03)) if ax else ((.01,.012),(-.1,.03),(-.1,.0),(.01,-.012)))]
    t=.016 if ax else .055
    mesh([(a,y,z) for y in(-t,t) for a,z in q],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],m)
    return((-6,4,12) if ax else (-4,8,20))[f]
def pose(w,f,who='builder'):
    builds.person(who,0,False)
    if w in('axe','hoe'):return tool(w,f)
    if w=='ham':
        th=(2.45,1.75,1.05)[f];h=arm(.09,th);arm(-.09,.75);hd=(3.5,2.3,1.35)[f]
        e=(h[0]+math.sin(hd)*.17,h[1],h[2]-math.cos(hd)*.17);rod(h,e,.013,WD());n=(math.cos(hd),math.sin(hd))
        rod((e[0]-n[0]*.05,e[1],e[2]-n[1]*.05),(e[0]+n[0]*.05,e[1],e[2]+n[1]*.05),.03,ST(),8);return(-5,4,15)[f]
    x=(.0,.09)[f];rod((0,.09,.38),(.11+x,.06,.27),.023,T());ball(.11+x,.06,.27,.027,SK(),sub=1);rod((0,-.09,.38),(.2,-.05,.24),.023,T());ball(.2,-.05,.24,.026,SK(),sub=1)
    q=[(.12+x,.29),(.38+x,.225),(.38+x,.2),(.12+x,.2)]
    mesh([(a,y,z) for y in(.062,.074) for a,z in q],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],mat('#c3ccd0',rough=.6))
    box(.27,-.16,.17,.33,.2,.2,WD());[rod((.3,y,.17),(.3+q,y,0),.012,WD()) for y in(-.12,.16) for q in(-.06,.06)];return(8,14)[f]
JOBS=[('ham',3,'builder','ham'),('saw',2,'builder','saw')]+[(w,3,p,w+'_'+p) for w in('axe','hoe') for p in('farmer','woman2')]
for w,c,who,name in JOBS:
    who_=who
    for d in range(4):
        for f in range(c):
            out='out/work_%s_%d_%d.png'%(name,d,f)
            if os.path.exists(out):continue
            reset();stage(1);tilt=pose(w,f,who);piv=bpy.data.objects.new('p',None);S.collection.objects.link(piv)
            for o in S.objects:
                if o.type=='MESH' and not o.is_shadow_catcher:o.parent=piv
            piv.rotation_euler=(0,math.radians(0 if w=='saw' else tilt),math.radians([90,0,-90,180][d]));shoot(out,96,96,34)
