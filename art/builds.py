from lib import *
B={}  # name:(n, heightpx@2x, fn)
def reg(name,n,h,**k):
    def d(f):B[name]=(n,h,f,k);return f
    return d
DK='#8c6d48'
def fence(x0,y0,x1,y1,col='#d9cdb0',z=.22):
    L=math.hypot(x1-x0,y1-y0);k=max(2,int(L/.22))
    for i in range(k+1):
        t=i/k;cbox(x0+(x1-x0)*t,y0+(y1-y0)*t,0,.035,.035,z,mat(col))
    for q in(.4,.8):rod((x0,y0,z*q),(x1,y1,z*q),.013,mat(col))
@reg('palace',5,330)
def _():
    yard(5,'#d9c79c','pave');W=mat('#f4d58a','stucco');T=mat(WHITE)
    box(-2.1,-1.9,0,.9,1.9,.14,mat('#cfc3a5','stone'))
    box(-1.9,-1.7,.14,.5,1.7,1.75,W);box(-1.95,-1.75,.9,.55,1.75,.96,T);box(-1.98,-1.78,1.7,.58,1.78,1.8,T)
    # wings
    for s in(-1,1):
        y=s*1.25;box(.5,y-.45,.14,.85,y+.45,1.75,W);box(.46,y-.5,1.7,.9,y+.5,1.8,T)
    hip(-1.9,-1.7,.5,1.7,1.8,.6,.12)
    for s in(-1,1):hip(-.1,s*1.25-.45,.85,s*1.25+.45,1.81,.4,.08)
    # arcade between wings
    for i in range(5):
        y=-.68+i*.34;cyl(.82,y,.14,.05,.72,T);cyl(.82,y,.98,.04,.6,T)
    box(.5,-.8,.86,.9,.8,.94,T);box(.5,-.8,1.58,.9,.8,1.72,T)
    for i in range(4):
        y=-.51+i*.34;arch('X',.51,y,.24,.62,.14);win('X',.51,y,1.05,.16,.4,'#2f7f7a')
        box(.86,y-.17,.98,.89,y+.17,1.02,T);box(.86,y-.17,1.12,.89,y+.17,1.15,T)
    for s in(-1,1):
        for q in(-.2,.2):win('X',.86,s*1.25+q,.38,.16,.34);win('X',.86,s*1.25+q,1.12,.16,.38)
    for x in(-1.5,-.95,-.4,.15):win('Y',1.71,x,.4,.2,.34);win('Y',1.71,x,1.12,.2,.38)
    # clock cupola
    cbox(-.7,0,2.2,.7,.7,.75,W);cbox(-.7,0,2.92,.82,.82,.07,T)
    cyl(-.33,0,2.62,.0,.0,T)
    for f,c in(('X',-.34),('Y',.36)):
        u=0 if f=='X' else -.7;arch(f,c,u,.3,.42,2.36,'#38505a')
    ball(-.7,0,2.98,.36,mat('#2f8f8a','board',rough=.4),sz=.95,sub=3);cyl(-.7,0,3.28,.07,.14,T);flag(-.7,0,3.4,.7,s=1.15)
    # garden
    for y in(-1.7,1.7):
        box(1.15,y-.5,0,2.2,y+.5,.03,mat('#6fa040','leaf',sc=14))
        for a,b in((1.25,-.4),(1.25,.4),(2.1,-.4),(2.1,.4),(1.7,0)):shrub(a,y+b,.12,'#e8486a' if y<0 else '#f3b32c',seed=3)
    cyl(1.65,0,0,.52,.14,mat('#d8ccb0','stone'),n=24);cyl(1.65,0,.12,.45,.03,mat('#4fb3c4',rough=.1),n=24);cyl(1.65,0,.1,.07,.4,T);cyl(1.65,0,.48,.2,.05,T,.24);ball(1.65,0,.58,.08,mat('#9fe0ea',rough=.1))
    palm(2.15,-.95,1.25,.12,2,1,s=.8);palm(2.15,.95,1.25,.12,4,2,s=.8);palm(-1.2,2.2,1.4,.15,1,5,s=.85);palm(.3,2.2,1.2,.1,3,6,s=.8)
    for i in range(3):box(.9+i*.12,-.4,0,1.02+i*.12,.4,.14-i*.045,T)
@reg('dock',4,190)
def _():
    box(-1.95,-1.95,-.03,1.95,.35,.012,mat('#bfae8a','pave'))
    P=mat('#a5835a','plankX')
    box(-1.3,.2,.02,1.5,1.95,.12,P);box(-1.95,-.1,.0,1.95,.42,.1,mat('#a09684','stone'))
    for x in(-1.2,-.3,.6,1.4):
        for y in(.8,1.4,1.9):cyl(x,y,-.6,.06,.86,mat('#5d452d','board'))
    W=mat('#d98f5a','board');box(-1.8,-1.8,0,.35,-.35,1.0,W);gable(-1.8,-1.8,.35,-.35,1,.5,'X',.14,'#8fa3a3','tin',W)
    quadbox('X',.36,-1.08,0,.7,.72,.03,mat('#4b6d70','plankY'));win('X',.36,-1.08,1.05,.24,.2,None)
    for x in(-1.4,-.7,0):quadbox('Y',-.34,x,0,.45,.6,.03,mat('#4b6d70','plankX'))
    awn('Y',-.34,-.7,.8,1.9,.3,('#2f7f86',WHITE),10)
    for a in((.75,-1.5),(1.0,-1.5),(.88,-1.25),(.75,-.9),(1.35,-1.4),(1.6,-1.4),(1.35,-1.0)):crate(*a,0,.23)
    crate(.87,-1.45,.2,.22);crate(1.47,-1.4,.2,.22)
    for a in((-.9,.75),(-.65,.75),(-.78,.98)):barrel(*a,.12)
    for a in((.9,.9),(1.05,1.1),(.85,1.15)):sack(*a,.12)
    # crane
    c=mat('#d9a42c');cbox(.45,1.35,.12,.3,.3,.35,c);rod((.45,1.35,.4),(.45,1.35,1.5),.05,c);rod((.45,1.3,1.35),(.1,2.1,1.75),.035,c);rod((.45,1.35,1.5),(.1,2.1,1.75),.012,mat('#333333'));rod((.1,2.1,1.75),(.1,2.1,.9),.01,mat('#333333'));crate(.1,2.1,.7,.2)
    flag(1.75,-1.75,0,1.1,s=.9)
@reg('shack',1,60)
def _():
    W=mat('#a58560','plankX');box(-.34,-.34,0,.28,.3,.5,mat('#a58560','plankY'));gable(-.34,-.34,.28,.3,.5,.22,'X',.08,'#9a9f96','tin',W);door('X',.29,-.05,.2,.4,'#4d6b5b');barrel(.38,.34,0,.05,.13)
@reg('shack2',1,60)
def _():
    box(-.34,-.34,0,.28,.3,.48,mat('#7f9a8c','board'));gable(-.34,-.34,.28,.3,.48,.3,'Y',.1,'#b69a5a','thatch',mat('#7f9a8c','board'));door('Y',.31,-.03,.2,.38,'#6b3a20');shrub(.38,-.3,.08)
def casa(wall,sh,fl):
    yard(2,'#a8a35e');W=mat(wall,'stucco');box(-.8,-.8,0,.45,.7,.09,mat('#cfc3a5','stone'));box(-.75,-.75,.05,.4,.65,.85,W)
    hip(-.75,-.75,.4,.65,.86,.42,.13);door('X',.41,-.05,.24,.5,sh,.05)
    for y in(-.5,.42):win('X',.41,y,.32,.18,.28,sh)
    for x in(-.45,.08):win('Y',.66,x,.32,.18,.28,sh)
    slab([(.4,-.35,.72),(.72,-.35,.62),(.72,.25,.62),(.4,.25,.72)],.03,mat(TC,'tileY'))
    for y in(-.31,.21):cyl(.68,y,0,.025,.62,mat(WHITE))
    box(.4,-.35,0,.72,.25,.05,mat('#cfc3a5','stone'))
    for a in((.62,.5),(.62,-.6),(-.4,.82),(.1,.82)):shrub(*a,.1,fl,seed=2)
    fence(.88,-.88,.88,-.3);fence(.88,.2,.88,.88);fence(.68,.88,-.88,.88);palm(-.55,.82,1.15,.1,1,4,s=.62)
for i,(w,s,f) in enumerate((('#f2a9a0','#2f7f7a','#f3c33c'),('#7cc4c0','#f6efdd','#e8486a'),('#f3cf6b','#3f6fa0','#e8486a'))):reg('house%d'%i,2,90)(lambda w=w,s=s,f=f:casa(w,s,f))
@reg('tenement',3,210)
def _():
    yard(3,'#c2b08a','pave');W=mat('#e9b27c','stucco');W2=mat('#d8c9a4','stucco')
    box(-1.3,-1.3,0,.85,1.2,2.35,W);box(-1.32,-1.32,0,.88,1.22,.3,mat('#9c7f64','stone'))
    for z in(.85,1.6,2.33):box(-1.34,-1.34,z,.9,1.24,z+.06,mat(WHITE))
    box(-1.34,-1.34,2.39,.9,1.24,2.52,W2);box(-1.2,-1.2,2.4,.76,1.1,2.53,mat('#b7a48a'))
    for k in range(3):
        z=.38+k*.76
        for i,y in enumerate((-1.0,-.45,.1,.65,1.0)[:4]):
            if k==0 and i==1:continue
            win('X',.86,y+.12,z,.2,.36,'#2f7f7a')
        for x in(-1.0,-.45,.1,.6):win('Y',1.21,x,z,.2,.36,'#2f7f7a')
        if k:
            for y in(-.88,.22):
                box(.86,y-.25,z-.08,1.12,y+.25,z-.03,mat(WHITE));fence(1.1,y-.23,1.1,y+.23,'#3b4a4a',.0) if 0 else None
                for j in range(7):cbox(1.1,y-.23+j*.077,z-.05,.02,.02,.2,mat('#36484a'))
                rod((1.1,y-.25,z+.15),(1.1,y+.25,z+.15),.014,mat('#36484a'));shrub(1.0,y+.15,.06,'#e8486a',z=z)
    door('X',.89,-.33,.3,.56,'#7a3f22');awn('X',.88,-.33,.76,.6,.25,('#e0a030',WHITE),4)
    cbox(-.8,-.6,2.5,.4,.4,.35,W2);cyl(.1,.4,2.62,.2,.3,mat('#8a9a9a'),.2)
    for x in(.05,.6):rod((x,-1,2.5),(x,-1,2.95),.012,mat('#555555'))
    for i,c in enumerate(('#ffffff','#e8785a','#6fb0c0','#ffffff')):box(.02+i*.15,-1.01,2.7,.14+i*.15,-1.0,2.92,mat(c))
    rod((.0,-1,2.93),(.65,-1,2.93),.006,mat('#555555'));shrub(1.25,1.2,.14,'#f3c33c');shrub(1.25,-1.2,.14,'#f3c33c');palm(1.2,.55,1.3,.1,0,7,s=.7)
@reg('farm',2,120)
def _():
    yard(2,'#a98a56');W=mat('#c6533c','board');box(-.8,-.8,0,.3,.55,.8,W);gable(-.8,-.8,.3,.55,.8,.55,'Y',.12,'#9aa39b','tin',W)
    quadbox('Y',.56,-.25,0,.5,.58,.03,mat('#f1e7cf','plankX'));rod((-.5,.6,0),(0,.6,.58),.02,mat('#c6533c'));rod((0,.6,0),(-.5,.6,.58),.02,mat('#c6533c'));quadbox('Y',.56,-.25,.85,.22,.22,.02,mat('#3a2a24'))
    win('X',.31,-.45,.3,.18,.24,None);win('X',.31,.2,.3,.18,.24,None)
    cyl(.62,-.55,0,.2,.95,mat('#b9c0b4','board'));cyl(.62,-.55,.95,.22,.22,mat('#7d8a86'),.02)
    for a in((.6,.2),(.75,.35),(.55,.42)):sack(*a)
    for a in((.4,.8),(.62,.78)):crate(*a,0,.18)
    fence(.9,-.2,.9,.9,'#a58560');fence(.7,.9,-.9,.9,'#a58560')
@reg('wharf',2,110)
def _():
    P=mat('#a5835a','plankX');box(-.95,-.95,.04,.95,.95,.14,P)
    for x in(-.85,0,.85):
        for y in(-.85,0,.85):cyl(x,y,-.5,.05,.75,mat('#5d452d','board'))
    W=mat('#5fa0a8','board');box(-.7,-.7,.14,.25,.3,.75,W);gable(-.7,-.7,.25,.3,.75,.35,'Y',.1,'#b69a5a','thatch',W);door('X',.26,-.2,.22,.45,'#f1e7cf',.14);win('Y',.31,-.2,.4,.18,.2,WHITE)
    for a in((.6,.55),(.45,.72)):barrel(*a,.14,.07,.18)
    rod((.7,-.7,.14),(.7,-.7,.8),.018,P);rod((.7,-.1,.14),(.7,-.1,.8),.018,P);rod((.7,-.7,.75),(.7,-.1,.75),.01,P)
    for i in range(5):cbox(.7,-.62+i*.12,.55,.015,.05,.17,mat('#b8c8cc',rough=.3))
    # boat
    ball(-.1,.72,.24,.1,mat('#d8463c'),sx=3,sy=1.3,sz=.7);box(-.3,.66,.27,.1,.78,.3,mat('#f1e7cf'))
@reg('logging',2,110)
def _():
    yard(2,'#9d8152');W=mat('#8f6a42','board');box(-.75,-.75,0,.1,.2,.6,W);gable(-.75,-.75,.1,.2,.6,.4,'X',.13,'#7c8f80','tin',W);door('X',.11,-.28,.24,.45,'#4a3020')
    L=mat('#7a5534','board')
    for r,k in((0,4),(1,3),(2,2)):
        for i in range(k):rod((-.7,.42+.07*r+i*.14,.07+r*.12),(.4,.42+.07*r+i*.14,.07+r*.12),.068,L,10);rod((.4,.42+.07*r+i*.14,.07+r*.12),(.405,.42+.07*r+i*.14,.07+r*.12),.06,mat('#d9b57c'),10)
    cbox(.55,-.4,0,.35,.6,.25,mat('#6d8a8c'));cyl(.55,-.4,.25,.02,.0,L);bl=cyl(.55,-.4,.22,.16,.02,mat('#c8ccc8',rough=.3))
    for i in range(3):box(.45+0*i,.1+i*.0,.02+i*.05,.85,.35,.06+i*.05,mat('#d9b57c','plankY'))
    cyl(.75,.7,0,.09,.12,L);cyl(.75,.7,.12,.085,.01,mat('#d9b57c'))
@reg('mine',3,170)
def _():
    yard(3,'#a07a5a');K=mat('#8a7868','stone',amt=.35)
    for a in((-.9,-.7,.35,.8),(-.3,-1.0,.3,.65),(-1.0,.1,.25,.65),(-.35,-.35,.35,.7),(-1.1,-1.1,.5,.6)):ball(*a,K,rough=.35,sub=2)
    T=mat('#6b4a2c','board');box(.18,-.42,0,.3,.42,.8,mat('#241a16'))
    for y in(-.42,.42):cbox(.3,y,0,.12,.12,.85,T)
    cbox(.3,0,.8,.16,1.05,.12,T)
    for y in(-.15,.15):rod((.3,y,.03),(1.4,y,.03),.016,mat('#5a5f62'))
    for i in range(8):cbox(.42+i*.13,0,0,.05,.42,.025,T)
    for x,c in((.7,'#c0603a'),(1.12,'#c0603a')):cbox(x,0,.07,.3,.26,.2,mat('#5f6b70',rough=.5));ball(x,0,.27,.13,mat(c,'stone'),sz=.5,rough=.4,sub=1)
    # headframe
    for a in((-.0,.75),(.5,.75),(-.0,1.25),(.5,1.25)):rod((a[0],a[1],0),(.25,1.0,1.55),.04,T)
    for z in(.5,1.0):
        k=.25*(1-z/1.55);[rod((.25-k,1-k,z),(.25+k,1+k,z),.02,T),rod((.25+k,1-k,z),(.25-k,1+k,z),.02,T)]
    o=cyl(.25,1.0,1.5,.17,.04,mat('#444a4c'));box(.72,.85,0,1.35,1.35,.5,mat('#7f9a8c','board'));gable(.72,.85,1.35,1.35,.5,.2,'X',.07,'#b0603c','tin',mat('#7f9a8c','board'));door('X',1.36,1.1,.18,.36)
    for a in((1.1,-1.0),(.8,-1.15),(1.2,-.7)):ball(a[0],a[1],.05,.2,mat('#c0603a','stone'),sz=.7,rough=.4,sub=2)
@reg('distillery',3,260)
def _():
    yard(3,'#bba47c','pave');W=mat('#c9784a','board');box(-1.35,-1.3,0,.4,.5,1.25,W);gable(-1.35,-1.3,.4,.5,1.25,.55,'X',.12,'#7f9490','tin',W)
    for y in(-.95,-.4,.15):win('X',.41,y,.55,.3,.42,None)
    for x in(-1.0,-.45,.1):win('Y',.51,x,.55,.3,.42,None)
    quadbox('X',.41,-.4,1.12,1.1,.24,.03,mat('#2f6f73'));quadbox('X',.41,-.4,1.18,.95,.12,.04,mat('#f3c33c'))
    smokestack(-.95,.95,0,2.6,.2);cbox(-.95,.95,0,.55,.55,.4,mat('#9c5a40','stone'))
    C=mat('#d08a4a',rough=.25,metal=.9,amt=.1)
    for y in(.9,1.2):
        x=.15 if y<1 else .75;cyl(x,.95,.1,.24,.4,C);ball(x,.95,.5,.24,C,sz=.7);rod((x,.95,.6),(x,.95,.95),.05,C);rod((x,.95,.95),(x+.35,.95,.7),.035,C)
    for i in range(4):
        for r in range(2 if i<3 else 1):barrel(.75,-1.1+i*.23+r*.1,r*.21,.1,.22)
    for i in range(3):barrel(1.05,-1.1+i*.23,0,.1,.22)
    shrub(1.25,1.25,.13);cyl(1.05,.25,0,.05,.05,C)
@reg('cigar',3,190)
def _():
    yard(3,'#c2b08a','pave');W=mat('#8fb996','stucco');T=mat(WHITE);box(-1.3,-1.25,0,.75,1.1,1.6,W);box(-1.34,-1.29,.8,.79,1.14,.86,T);box(-1.36,-1.31,1.55,.81,1.16,1.66,T);hip(-1.3,-1.25,.75,1.1,1.66,.45,.1)
    for z in(.28,1.0):
        for y in(-.95,-.45,.4,.85):win('X',.76,y,z,.22,.38,'#7a4a2a')
        for x in(-1,-.5,0,.45):win('Y',1.11,x,z,.22,.38,'#7a4a2a')
    arch('X',.77,-.03,.4,.68);quadbox('X',.76,-.03,.9,.55,.5,.03,mat('#7a2f22'));ball(.8,-.03,1.15,.14,mat('#f3c33c'),sx=.2)
    L=mat('#a8763c','leaf',amt=.4)
    for x in(-.9,-.1):rod((x,1.35,0),(x,1.35,.5),.02,mat(DK))
    rod((-.9,1.35,.5),(-.1,1.35,.5),.015,mat(DK))
    for i in range(9):cbox(-.85+i*.09,1.35,.15,.05,.04,.34,L)
    for a in((1.1,.6),(1.1,.85),(1.3,.72)):crate(*a,0,.2)
    crate(1.12,.72,.18,.2);palm(1.2,-1.1,1.4,.1,0,9,s=.75);shrub(1.05,-.6,.12,'#e8486a')
@reg('market',2,110)
def _():
    yard(2,'#c8b48c','pave');P=mat('#8c6238')
    for (x,y,c) in((-.45,-.45,('#d8463c',WHITE)),(.45,-.5,('#f0a92c',WHITE)),(-.5,.45,('#2f8f8a',WHITE))):
        for a in(-.33,.33):
            for b in(-.33,.33):rod((x+a,y+b,0),(x+a,y+b,.72 if b<0 else .72),.02,P)
        for i in range(6):
            u=y-.4+i*.8/6;m=mat(c[i%2]);slab([(x-.4,u,.7),(x,u,.92),(x,u+.8/6,.92),(x-.4,u+.8/6,.7)],.02,m);slab([(x,u,.92),(x+.4,u,.7),(x+.4,u+.8/6,.7),(x,u+.8/6,.92)],.02,m)
        cbox(x+.2,y,0,.26,.62,.3,mat('#a5794a','plankY'))
        R=random.Random(int(x*9+y*31))
        for i in range(16):ball(x+.12+R.random()*.18,y-.26+R.random()*.52,.33,.045,mat(R.choice(['#f0a020','#d8402c','#7ab03a','#f6d23c'])),sub=1)
    for a in((.45,.35),(.65,.55),(.35,.65)):sack(*a)
    crate(.7,.25,0,.17);barrel(.72,.78,0,.08,.18)
@reg('church',3,360)
def _():
    yard(3,'#cdbb94','pave');W=mat('#f7f0e0','stucco');T=mat('#e2b65c');box(-1.3,-.95,0,.55,.45,1.35,W);gable(-1.3,-.95,.55,.45,1.35,.6,'X',.08,TC,'tile',W)
    # facade
    box(.55,-1.0,0,.68,.5,1.65,W);v=[(.55,-.9,1.65),(.55,.4,1.65),(.55,-.25,2.3)];mesh([(.55,-.9,1.65),(.55,.4,1.65),(.55,-.25,2.25),(.68,-.9,1.65),(.68,.4,1.65),(.68,-.25,2.25)],[(0,1,2),(5,4,3),(0,2,5,3),(1,4,5,2)],W)
    arch('X',.69,-.25,.42,.8,0,'#7a3f22');cyl(.7,-.25,0,.0,.0,W)
    o=ball(.69,-.25,1.3,.2,mat('#3f8fb0',rough=.2),sx=.1,sub=3);ball(.685,-.25,1.3,.25,T,sx=.08,sub=3)
    for y in(-.9,.4):cbox(.7,y,0,.1,.12,1.7,T)
    # tower
    box(.0,.5,0,.7,1.2,2.4,W)
    for z in(1.0,1.75,2.38):box(-.05,.45,z,.75,1.25,z+.07,T)
    arch('X',.71,.85,.28,.5,1.85);arch('Y',1.21,.35,.28,.5,1.85);win('X',.71,.85,.5,.16,.3,None);win('Y',1.21,.35,.5,.16,.3,None);arch('X',.71,.85,.2,.4,1.2,'#3f8fb0');arch('Y',1.21,.35,.2,.4,1.2,'#3f8fb0')
    for x in(-1.0,-.55):arch('Y',.46,x,.2,.6,.4,'#3f8fb0')
    cyl(.35,.85,2.45,.38,.75,mat(TC,'board'),.02,4) if 0 else hip(0,.5,.7,1.2,2.45,.75,.04)
    rod((.35,.85,3.15),(.35,.85,3.6),.025,T);rod((.35,.72,3.42),(.35,.98,3.42),.022,T)
    for i in range(2):box(.68+i*.15,-.65,0,.83+i*.15,.15,.1-i*.05,mat('#cfc3a5','stone'))
    shrub(1.2,-1.1,.17,'#e8486a');shrub(1.25,1.25,.15,'#f3c33c');shrub(-.7,.8,.15,'#ffffff');palm(-1.0,1.15,1.3,.1,2,3,s=.7);palm(1.15,.55,1.1,.1,1,8,s=.6)
@reg('clinic',2,120)
def _():
    yard(2,'#cfc3a0','pave');W=mat('#f4f1e6','stucco');box(-.85,-.85,0,.5,.7,1.0,W);box(-.9,-.9,1.0,.55,.75,1.1,mat('#4fa6a0'));box(-.78,-.78,1.05,.43,.63,1.12,mat('#c8bfa8'))
    door('X',.51,-.08,.32,.55,'#4fa6a0')
    for y in(-.58,.42):win('X',.51,y,.35,.22,.34,None,'#5fa9bd')
    for x in(-.55,-.1,.28):win('Y',.71,x,.35,.2,.34,None,'#5fa9bd')
    slab([(.5,-.4,.75),(.85,-.4,.72),(.85,.25,.72),(.5,.25,.75)],.05,mat('#4fa6a0'));[cyl(.8,y,0,.025,.7,mat(WHITE)) for y in(-.35,.2)]
    # emblem: green cross
    G=mat('#2f9a5c');quadbox('X',.56,-.08,1.12,.12,.36,.05,G);quadbox('X',.56,-.08,1.24,.36,.12,.05,G)
    shrub(.72,.6,.12,'#e8486a');shrub(.72,-.72,.12,'#e8486a');cbox(-.4,-.3,1.1,.4,.3,.18,mat('#9aa6a4'))
@reg('school',3,200)
def _():
    yard(3,'#b8ab70');W=mat('#f0c98a','board');T=mat(WHITE);box(-1.3,-1.25,0,.35,1.2,.12,mat('#cfc3a5','stone'));box(-1.25,-1.2,.1,.3,1.15,1.05,W);gable(-1.25,-1.2,.3,1.15,1.05,.5,'Y',.14,'#4d8a86','tin',W)
    for y in(-.9,-.45,.45,.88):win('X',.31,y,.38,.26,.4,WHITE)
    for x in(-.9,-.1):win('Y',1.16,x,.38,.26,.4,WHITE)
    door('X',.31,0,.32,.58,'#4d8a86',.1);cbox(-.45,0,1.45,.4,.4,.4,W);hip(-.65,-.2,-.25,.2,1.85,.35,.08,'#4d8a86','tin');arch('X',-.24,0,.2,.3,1.52);ball(-.22,0,1.6,.06,mat('#e0b040'))
    slab([(.35,-.35,.9),(.75,-.35,.75),(.75,.35,.75),(.35,.35,.9)],.03,mat('#4d8a86','tinY'));[cyl(.7,y,0,.03,.75,T) for y in(-.3,.3)]
    flag(1.1,-1.1,0,1.4)
    # swings
    for x in(.75,1.25):[rod((x-.1,.75,0),(x,.75,.6),.018,mat('#d8463c')),rod((x+.1,.75,0),(x,.75,.6),.018,mat('#d8463c'))]
    rod((.75,.75,.6),(1.25,.75,.6),.018,mat('#d8463c'))
    for x in(.9,1.1):rod((x,.75,.6),(x,.75,.2),.006,mat('#555555'));cbox(x,.75,.18,.1,.08,.02,mat(DK))
    ball(-.6,1.33,.1,.0,T);shrub(-1.0,1.33,.1,'#e8486a');shrub(-.2,1.33,.1,'#f3c33c');palm(1.2,1.2,1.3,.12,3,11,s=.7)
@reg('cantina',2,130)
def _():
    yard(2,'#c69f6a','pave');W=mat('#e2574c','stucco');box(-.85,-.85,0,.25,.75,.95,W);box(-.9,-.9,.93,.3,.8,1.05,mat('#f3c33c'))
    door('X',.26,-.35,.26,.52,'#2f7f7a');win('X',.26,.3,.35,.34,.32,'#2f7f7a');win('Y',.76,-.3,.35,.3,.32,'#2f7f7a')
    quadbox('X',.31,-.05,1.05,.95,.3,.04,mat('#2f6f73'));quadbox('X',.35,-.05,1.12,.8,.05,.02,mat('#f6d23c'));quadbox('X',.35,-.05,1.22,.6,.05,.02,mat('#f6d23c'))
    for (x,y,c) in((.62,-.55,'#f3c33c'),(.62,.5,'#2f8f8a')):
        cyl(x,y,.3,.02,.45,mat(WHITE));cyl(x,y,.62,.3,.16,mat(c,'thatch'),.02,10);cyl(x,y,0,.02,.26,mat(DK));cyl(x,y,.26,.16,.02,mat('#d9c08a'))
        for a in(0,2.1,4.2):cyl(x+.24*math.cos(a),y+.24*math.sin(a),0,.05,.14,mat('#7a4a2a'))
    barrel(-.6,.88,0,.07,.18);palm(.0,.88,1.2,.12,1,13,s=.62)
@reg('theatre',3,240)
def _():
    yard(3,'#c9a58a','pave');W=mat('#e58fa0','stucco');T=mat(WHITE);box(-1.35,-1.25,0,.5,1.15,1.6,W);box(.5,-1.1,0,.8,1.0,2.0,W);box(.46,-1.14,1.98,.84,1.04,2.1,T)
    for i,(w,h) in enumerate(((1.3,.22),(.9,.2),(.5,.2))):box(.52,-.05-w/2,2.1+i*.2,.78,-.05+w/2,2.1+i*.2+h,W);box(.5,-.05-w/2-.03,2.28+i*.2,.8,-.05+w/2+.03,2.33+i*.2,mat('#2f8f8a'))
    cbox(.68,-.05,2.7,.05,.05,.35,mat('#f3c33c'))
    box(.8,-.8,.8,1.2,.7,.98,mat('#2f8f8a'));quadbox('X',1.2,-.05,.82,1.4,.14,.02,mat('#fff3b8'))
    for i in range(11):ball(1.22,-.75+i*.14,.99,.025,mat('#ffd84a'),sub=1)
    for i in range(3):quadbox('X',.81,-.45+i*.4,0,.28,.6,.03,mat('#8a2f3a'));quadbox('X',.81,-.45+i*.4,.2,.14,.3,.04,mat('#5fa9bd',rough=.2))
    for y in(-.92,.82):quadbox('X',.81,y,.2,.2,.42,.03,mat('#f3c33c'))
    for i in range(5):quadbox('X',.8,-.65+i*.3,1.1,.06,.8,.05,T)
    # vertical sign
    box(.6,1.0,.95,.72,1.3,1.95,mat('#2f6f73'));[ball(.74,1.15,1.05+i*.13,.03,mat('#ffd84a'),sub=1) for i in range(7)]
    box(-1.3,-1.2,1.6,.45,1.1,1.66,mat('#b7a48a'));gable(-1.2,-1.1,.4,1.0,1.62,.25,'X',.02,'#9a9f96','tin',W)
    for x in(-1,-.4):win('Y',1.16,x,.5,.2,.5,'#2f8f8a')
    shrub(1.3,1.25,.13,'#f3c33c');shrub(1.3,-1.25,.13,'#f3c33c')
@reg('police',2,130)
def _():
    yard(2,'#c2b08a','pave');W=mat('#8fb0c8','stucco');box(-.85,-.85,0,.45,.7,1.05,W);box(-.9,-.9,1.0,.5,.75,1.14,mat(WHITE));box(-.8,-.8,1.05,.4,.65,1.15,mat('#a89a86'))
    arch('X',.46,-.1,.34,.62,0,'#2c3f5c')
    for y in(-.6,.42):win('X',.46,y,.38,.18,.28,None);[quadbox('X',.49,y-.06+i*.06,.38,.012,.28,.01,mat('#333333')) for i in range(3)]
    for x in(-.5,0):win('Y',.71,x,.38,.18,.28,'#2c3f5c')
    ball(.52,-.1,.82,.09,mat('#f3c33c'),sx=.3);cyl(.62,-.42,0,.02,.5,mat('#333333'));ball(.62,-.42,.55,.06,mat('#7fc0ff'));flag(-.2,-.1,1.12,.7,s=.8)
    # car
    cbox(-.1,.86,.05,.5,.2,.12,mat('#2c3f5c',rough=.3));cbox(-.12,.86,.16,.26,.18,.1,mat('#e8e6dc',rough=.3));[ball(a,.96,.06,.05,mat('#222222'),sy=.4) for a in(-.27,.07)]
@reg('garrison',3,200)
def _():
    yard(3,'#b59d6c');K=mat('#c9b487','stone');box(-1.4,-1.4,0,-1.2,1.4,.75,K);box(-1.21,-1.4,0,1.4,-1.2,.74,K);box(1.25,-1.4,0,1.4,-.4,.6,K);box(1.25,.4,0,1.4,1.24,.6,K);box(-1.19,1.25,0,1.4,1.4,.59,K)
    for i in range(14):
        cbox(-1.32+i*.2,1.33,.6,.1,.15,.09,K)
        if abs(-1.32+i*.2)>.4:cbox(1.33,-1.32+i*.2,.6,.15,.1,.09,K)
    for x,y in((1.25,-1.25),(1.25,1.25),(-1.25,1.25)):cyl(x,y,0,.26,.9,K,.24);cyl(x,y,.88,.29,.08,mat('#a8946a','stone'));cyl(x,y,.96,.27,.3,mat(TC),.02)
    W=mat('#8f9a5c','board');box(-1.05,-1.05,0,.0,.9,.75,W);gable(-1.05,-1.05,0,.9,.75,.4,'Y',.1,'#6f7a4a','tin',W)
    for y in(-.7,-.2,.6):win('X',.01,y,.28,.2,.26,None)
    door('X',.01,.2,.24,.48);flag(.65,-.65,0,1.5);cbox(.7,.6,.08,.35,.12,.08,mat('#4a4f42'));rod((.7,.6,.2),(1.1,.6,.3),.04,mat('#3c4038'));[cyl(.6,y,0,.0,.0,W) for y in(.5,)];[ball(.62,y,.1,.1,mat('#5a4028'),sy=.25) for y in(.5,.7)]
@reg('hotel',3,330)
def _():
    yard(3,'#d8c9a4','pave');W=mat('#8fd0cc','stucco');T=mat(WHITE);box(-1.35,-1.3,0,.35,.75,3.0,W)
    for k in range(5):
        z=.62+k*.48;box(.3,-1.32,z,.62,.77,z+.05,T)
        for i in range(4):
            y=-1.03+i*.5;quadbox('X',.36,y,z+.06,.26,.34,.02,mat(GL,rough=.15));
        box(.6,-1.32,z+.05,.62,.77,z+.17,mat('#f3a49a'))
        for x in(-1.05,-.6,-.15,.2):win('Y',.76,x,z+.1,.2,.26,None)
    box(-1.4,-1.35,2.98,.65,.8,3.1,T);box(-.9,-.8,3.1,-.1,.2,3.35,W);box(-.95,-.85,3.35,-.05,.25,3.42,T)
    for i in range(6):cbox(-.05+.0*i,-.75+i*.3,3.15,.05,.2,.3,mat('#e8486a'))
    rod((-.05,-1.0,3.13),(-.05,1.0,3.13),.02,T) if 0 else None
    box(.35,-1.3,0,.75,.75,.55,mat('#f4e6c8','stucco'));[quadbox('X',.76,-1.0+i*.42,.08,.3,.36,.02,mat('#5fa9bd',rough=.1)) for i in range(5)];awn('X',.76,-.28,.62,.7,.35,('#e8486a',WHITE),6)
    # pool
    box(-1.0,.95,0,.85,1.4,.04,T);box(-.92,1.0,.03,.77,1.35,.05,mat('#38b6d0',rough=.05,amt=.08))
    for x in(1.0,1.2):cyl(1.15,x,.0,.015,.4,T);cyl(1.15,x,.36,.2,.1,mat('#f3c33c' if x<1.1 else '#e8486a'),.01,10)
    palm(1.2,-1.15,1.6,.15,0,21,s=.8);palm(1.2,.5,1.4,.15,5,22,s=.75);shrub(1.1,-.75,.12,'#e8486a')
@reg('bungalow',2,110)
def _():
    yard(2,'#d9c48c');P=mat('#b48a58','plankX');
    for (x,y,r) in((-.4,-.35,.45),(.35,.45,.38)):
        cyl(x,y,.0,r+.1,.1,P);cyl(x,y,.1,r,.45,mat('#d9b878','thatch'));cyl(x,y,.52,r+.2,.55,mat('#b8964e','thatch'),.03,18);quadbox('X',x+r-.02,y,.1,.2,.36,.03,mat('#5a3a22'));quadbox('Y',y+r-.02,x,.22,.18,.18,.03,mat('#2f8f8a'))
    palm(.55,-.6,1.5,.3,5,31,s=.75);palm(-.7,.7,1.3,.25,2,32,s=.7);cyl(.8,.0,0,.012,.34,mat(WHITE));cyl(.8,.0,.3,.17,.08,mat('#e8486a'),.01,10);cbox(.75,-.2,.05,.3,.1,.03,mat(WHITE));shrub(-.1,.85,.09,'#e8486a')
@reg('radio',2,340)
def _():
    yard(2,'#b8ab80');W=mat('#f0b45a','stucco');box(-.8,-.8,0,.3,.4,.85,W);box(-.85,-.85,.83,.35,.45,.93,mat('#2f6f73'));door('X',.31,-.4,.24,.5,'#2f6f73');quadbox('X',.31,.08,.3,.4,.34,.02,mat(GL,rough=.1));win('Y',.41,-.3,.35,.24,.3,None)
    R=mat('#d8463c');w=mat(WHITE);c=(.4,.65)
    for k in range(9):
        z0,z1=k*.36,(k+1)*.36;a,b=.22*(1-z0/3.5),.22*(1-z1/3.5);m=R if k%2==0 else w
        q=[(1,1),(1,-1),(-1,-1),(-1,1)]
        for i in range(4):
            p,s=q[i],q[(i+1)%4];rod((c[0]+a*p[0],c[1]+a*p[1],z0),(c[0]+b*p[0],c[1]+b*p[1],z1),.018,m);rod((c[0]+a*p[0],c[1]+a*p[1],z0),(c[0]+b*s[0],c[1]+b*s[1],z1),.01,m);rod((c[0]+b*p[0],c[1]+b*p[1],z1),(c[0]+b*s[0],c[1]+b*s[1],z1),.01,m)
    rod((*c,3.2),(*c,3.75),.012,w);ball(*c,3.78,.05,mat('#ff5040'));shrub(.7,-.5,.12,'#e8486a');cbox(-.3,-.2,.93,.4,.3,.15,mat('#9aa6a4'))
@reg('depot',2,120)
def _():
    yard(2,'#b39566');W=mat('#b98a5a','board');box(-.8,-.8,0,.1,.6,.8,W);gable(-.8,-.8,.1,.6,.8,.4,'Y',.12,'#c8813a','tin',W);quadbox('X',.11,-.45,0,.45,.6,.03,mat('#5a4a3a'));quadbox('X',.11,.2,0,.45,.6,.03,mat('#5a4a3a'));quadbox('X',.11,-.12,.68,1.0,.16,.04,mat('#f3e2b0'))
    # truck
    C=mat('#2f7f86',rough=.35);cbox(.58,-.45,.1,.4,.26,.18,C);cbox(.52,-.45,.26,.2,.24,.16,C);cbox(.58,-.0,.12,.42,.55,.06,mat('#a5794a','plankY'));[cbox(.58+s*.2,-.0,.18,.02,.55,.13,mat('#a5794a')) for s in(-1,1)]
    for a in((.5,-.12),(.66,.05),(.52,.14)):crate(*a,.18,.13)
    for x in(.38,.78):[ball(x,y,.08,.08,mat('#222222'),sx=.4) for y in(-.45,.12)]
    crate(-.5,.8,0,.2);crate(-.25,.8,0,.2);crate(-.38,.8,.17,.18);sack(.1,.78)
@reg('yard',2,120)
def _():
    yard(2,'#b39566');W=mat('#7f9a6c','board');box(-.8,-.8,0,-.1,.4,.75,W);gable(-.8,-.8,-.1,.4,.75,.35,'Y',.12,'#b0603c','tin',W);door('X',-.09,-.2,.26,.48,'#f3c33c')
    for i in range(4):box(.05,-.8+0*i,.02+i*.05,.85,-.5,.06+i*.05,mat('#d9b57c','plankY'))
    ball(.5,.5,.0,.3,mat('#d8c08a'),sz=.6,rough=.12);
    for i in range(3):
        for j in range(3-i):cbox(.35+i*.05+j*.15,-.1,i*.09,.13,.3,.08,mat('#b0553a'))
    for a in((-.5,.65),(-.5,.9)):[rod((a[0],a[1],0),(a[0],a[1],.6),.018,mat(DK))]
    rod((-.5,.65,.6),(.0,.65,.6),.02,mat(DK));cbox(-.2,.72,0,.5,.22,.28,mat('#a5794a','plankX'));barrel(.75,.15,0,.08,.18)
@reg('plaza',2,120)
def _():
    yard(2,'#dcc79c','pave');K=mat('#e6dcc4','stone');cyl(0,0,0,.52,.13,K,n=20);cyl(0,0,.1,.45,.04,mat('#4fb3c4',rough=.08,amt=.06),n=20);cyl(0,0,.1,.08,.35,K);cyl(0,0,.42,.12,.06,K,.27);cyl(0,0,.47,.24,.02,mat('#8fdbe6',rough=.05));cyl(0,0,.45,.05,.25,K);ball(0,0,.75,.08,K)
    for a in((-.75,-.75),(.75,-.75),(.75,.75),(-.75,.75)):box(a[0]-.17,a[1]-.17,0,a[0]+.17,a[1]+.17,.07,K);shrub(a[0],a[1],.14,'#e8486a' if a[0]*a[1]>0 else '#f3c33c',z=.05)
    for a in((.8,0),(0,.8)):cbox(a[0],a[1],.09,.12 if a[0] else .4,.4 if a[0] else .12,.03,mat('#8a5a30'));cbox(a[0],a[1],0,.08,.08,.1,mat('#444444'))
@reg('garden',1,60)
def _():
    box(-.47,-.47,-.02,.47,.47,.02,mat('#6f9c3c','leaf',sc=14))
    for i,a in enumerate(((-.25,-.25),(.25,-.28),(-.28,.25),(.27,.25),(0,0),(.3,0),(0,.3))):shrub(*a,.11,['#e8486a','#f3c33c','#ffffff','#c060c0'][i%4],seed=i)
@reg('statue',1,150)
def _():
    box(-.45,-.45,-.02,.45,.45,.05,mat('#cfc3a5','pave'));cbox(0,0,.05,.42,.42,.35,mat('#e6dcc4','stone'));cbox(0,0,.4,.48,.48,.05,mat('#e6dcc4'))
    Z=mat('#4f8a78',rough=.35,metal=.5);[cyl(x,y,.45,.05,.35,Z) for x,y in((.04,-.07),(.04,.07))];cyl(.02,0,.78,.11,.4,Z,.14);ball(.02,0,1.27,.085,Z);cyl(.02,0,1.32,.13,.02,Z);cyl(.02,0,1.33,.07,.07,Z);rod((.05,.13,1.1),(.3,.25,1.32),.035,Z);rod((.02,-.14,1.1),(.12,-.2,.8),.035,Z)
@reg('ruin',1,60)
def _():
    K=mat('#8a7a68','stone')
    for i,a in enumerate(((-.2,-.2,.14),(.15,-.1,.12),(-.05,.2,.15),(.25,.22,.1),(-.3,.15,.1))):ball(*a[:2],.05,a[2],K,rough=.4,sub=1)
    rod((-.3,-.1,.02),(.2,.1,.3),.03,mat('#4a3626'));rod((.3,-.2,.02),(-.1,.2,.25),.03,mat('#4a3626'))
def scaf(n):
    yard(n,'#a88758');P=mat('#c69a5e');h=.8 if n<3 else 1.1;e=n/2-.18;k=n*2
    box(-e+.1,-e+.1,0,e-.1,e-.1,.08,mat('#b8ab98','stone'))
    for i in range(k+1):
        t=-e+2*e*i/k
        for a in((t,-e),)+(((-e,t),) if i else ())+(((t,e),)+(((e,t),) if i<k and i else ()) if i%2==0 else ()):rod((a[0],a[1],0),(a[0],a[1],h),.022,P)
    for z in(h*.5,h):
        for a,b in(((-e,-e),(e,-e)),((-e,-e),(-e,e)),((e,-e),(e,e)),((-e,e),(e,e))):rod((*a,z),(*b,z),.018,P)
    box(-e-.05,-e-.05,h*.5,e,-e+.14,h*.5+.02,P);box(-e-.05,-e,h*.5,-e+.14,e,h*.5+.02,P)
    crate(e*.4,e*.3,.08,.2);sack(e*.1,e*.5,.08);[box(-e*.3,-e*.2,.08+i*.04,e*.5,-e*.05,.11+i*.04,mat('#d9b57c')) for i in range(3)]
for n in(1,2,3,4):reg('site%d'%n,n,120)(lambda n=n:scaf(n))
# ---------- nature
def broad(seed,h=.9,cols=('#3c7428','#4b8a30','#2f6424'),r=.42):
    R=random.Random(seed);rod((0,0,0),(.03,.02,h),.06,mat('#6d5238','board'),8)
    for i in range(9):
        a=R.random()*6.28;d=R.random()*r*.75;ball(math.cos(a)*d,math.sin(a)*d,h+R.random()*.38,.2+R.random()*.13,mat(R.choice(cols),'leaf',amt=.45,sc=16),rough=.5,sub=2,seed=i,sz=.8)
reg('tree0',1,150)(lambda:palm(0,0,1.45,.28,1.2,1));reg('tree1',1,150)(lambda:palm(0,0,1.2,.35,4.5,2));reg('tree2',1,170)(lambda:(palm(-.1,.1,1.65,.22,.2,3),palm(.15,-.15,1.0,.3,3.4,4,s=.8)))
reg('tree3',1,140)(lambda:broad(1));reg('tree4',1,150)(lambda:broad(2,1.05,('#56902f','#6ba23a','#467c2a')));reg('tree5',1,140)(lambda:broad(5,.85,('#3c7428','#2f6424','#e8662c'),.38))
@reg('tree6',1,110)
def _():
    R=random.Random(4)
    for k in range(3):
        x,y=((-.15,.1),(.18,-.1),(.05,.22))[k]
        rod((x,y,0),(x,y,.5),.045,mat('#8fa050','board'))
        for i in range(7):blade((x,y,.5),i*.9+k,.45,.1,.75,mat(R.choice(['#5f9a35','#79b03f','#4f8a2e']),'leaf'),rise=.8)
@reg('bush0',1,70)
def _():
    for i,a in enumerate(((-.15,-.1,.18),(.15,.05,.2),(-.02,.2,.15))):shrub(*a,'#e8486a' if i==1 else None,seed=i)
@reg('bush1',1,70)
def _():
    for i in range(14):blade((0,0,.02),i*.45,.36,.04,.8,mat(['#5f9a35','#79b03f','#4f8a2e'][i%3],'leaf'),rise=.9)
@reg('rock0',1,80)
def _():
    K=mat('#9a8c78','stone',amt=.35);ball(0,0,.12,.26,K,rough=.35,sub=2);ball(.22,.15,.06,.14,K,rough=.4,sub=2)
@reg('ore',1,60)
def _():
    for i,a in enumerate(((-.2,-.1,.13),(.15,-.15,.16),(.05,.2,.14),(-.25,.25,.1))):ball(a[0],a[1],.04,a[2],mat('#b8552f','stone',amt=.35),rough=.4,sub=2,seed=i)
# ---------- crops, 3 stages
def crop(k,s):
    f=(.35,.7,1)[s];R=random.Random(7)
    box(-.5,-.5,-.02,.5,.5,.005,mat('#7a5534',amt=.3,sc=14)) if 0 else None
    if k=='banana':pts=[(-.25,-.25),(.25,-.25),(-.25,.25),(.25,.25)]
    elif k=='coffee':pts=[(x*.33-.33,y*.33-.33) for x in range(3) for y in range(3)]
    elif k=='tobacco':pts=[(x*.25-.375,y*.33-.33) for x in range(4) for y in range(3)]
    else:pts=[(x*.2-.4,y*.33-.33) for x in range(5) for y in range(3)]
    for (x,y) in pts:
        x+=R.uniform(-.02,.02);y+=R.uniform(-.03,.03);a0=R.random()*6
        if k=='maize':
            h=.5*f;rod((x,y,0),(x,y,h),.012,mat('#8fae45'),5)
            for i in range(5):blade((x,y,h*(.2+i*.17)),a0+i*2.4,.2*f+.03,.02,1.0,mat('#7fae38' if s<2 else '#a3b545','leaf'),4,.9)
            if s==2:ball(x+.03,y,h*.6,.035,mat('#f3c33c'),sz=2,sub=1);rod((x,y,h),(x,y,h+.09),.012,mat('#d9b85a'),5)
        elif k=='banana':
            h=.5*f;rod((x,y,0),(x,y,h),.04*f+.01,mat('#8fa050','board'))
            for i in range(7):blade((x,y,h),a0+i*.9,.38*f+.06,.085*f+.01,.8,mat(['#5fa035','#79b83f','#4f8f2e'][i%3],'leaf'),5,.85)
            if s==2:ball(x+.08,y+.06,h-.06,.07,mat('#f0d23c'),sz=1.3,sub=1,rough=.3)
        elif k=='sugar':
            for i in range(3):
                q=(x+R.uniform(-.05,.05),y+R.uniform(-.05,.05));h=.62*f;rod((*q,0),(*q,h),.012,mat('#b0a04a'),5)
                for j in range(3):blade((*q,h*.85),a0+j*2.1+i,.24*f+.04,.014,1.3,mat('#93b84a' if j%2 else '#b4c464','leaf'),4,1.5)
        elif k=='tobacco':
            for i in range(8):blade((x,y,.03+i*.022*f),a0+i*2.4,.17*f+.03,.05*f+.01,.7,mat(['#6fa83c','#8abf4c','#5c9434'][i%3],'leaf'),4,.6)
            if s==2:ball(x,y,.27,.03,mat('#f2a8b8'),sub=1,sz=1.6)
        else:
            ball(x,y,.14*f,.15*f+.02,mat('#2f6a2c','leaf',amt=.4,sc=20),rough=.45,sub=2,seed=3)
            if s==2:
                for i in range(7):a=R.random()*6;b=R.random();ball(x+.14*math.cos(a)*b**.3,y+.14*math.sin(a)*b**.3,.14+.13*(1-b)+.02,.022,mat('#d8302c'),sub=1)
for k in('maize','banana','sugar','tobacco','coffee'):
    for s in range(3):reg('%s%d'%(k,s),1,90)(lambda k=k,s=s:crop(k,s))
# ---------- ships (no ground shadow), length along X axis, floats at z=0
def hull(L,Wd,h,m,m2,z=-.12):
    n=14;v=[];f=[]
    for i in range(n+1):
        t=i/n;x=-L/2+L*t;b=math.sin(math.pi*min(1,.16+t*.9))**.45 if t>.55 else min(1,.72+t);b=max(.02,b if t<.98 else .03);up=.12*abs(t-.45)*2
        for zz,k in((z,.75),(z+h*.45,.95),(z+h+up,1)):v+=[(x,-Wd/2*b*k,zz),(x,Wd/2*b*k,zz)]
        if i:
            q=6*i;p=q-6;f+=[(p+0,q+0,q+2,p+2),(p+2,q+2,q+4,p+4),(p+1,p+3,q+3,q+1),(p+3,p+5,q+5,q+3),(p+4,q+4,q+5,p+5)]
    f+=[(0,2,4,5,3,1)];o=mesh(v,f,m);o.data.materials.append(m2)
    for p in o.data.polygons:
        if p.center.z<z+h*.4 and abs(p.normal.z)<.8:p.material_index=1
@reg('ship',5,230,shadow=False)
def _():
    hull(4.6,1.05,.6,mat('#2c4f5c',rough=.5),mat('#a83c2c',rough=.5));z=.44;D=mat('#b08a5c','plankY');box(-1.0,-.4,z,1.15,.4,z+.06,D)
    W=mat(WHITE);box(-1.95,-.4,z,-1.1,.4,z+.5,W);box(-1.85,-.42,z+.5,-1.2,.42,z+.9,W);box(-1.9,-.46,z+.9,-1.12,.46,z+.95,mat('#e8a23a'));[quadbox('Y',.42,-1.75+i*.17,z+.62,.11,.14,.02,mat(GL,rough=.1)) for i in range(4)];[quadbox('X',-1.2,-.3+i*.2,z+.62,.13,.14,.02,mat(GL,rough=.1)) for i in range(4)];[quadbox('Y',.4,-1.8+i*.2,z+.18,.09,.1,.02,mat(GL)) for i in range(4)]
    cyl(-1.6,0,z+.95,.17,.5,mat('#e8a23a'),.15);cyl(-1.6,0,z+1.3,.165,.1,mat('#2c4f5c'));cyl(-1.6,0,z+1.42,.15,.05,mat('#222222'))
    Y=mat('#d9a42c')
    for x in(-.35,.95):rod((x,0,z),(x,0,z+1.15),.035,Y);rod((x,0,z+.3),(x+.5,.0,z+.95),.022,Y);rod((x,0,z+1.15),(x+.5,0,z+.95),.008,mat('#333333'))
    for x in(-.75,.2,.6):cbox(x,0,z+.05,.5 if x<0 else .3,.6,.13,mat('#8a5a3a','plankY'))
    for a in((-.7,.1),(-.9,-.1),(.25,.1),(.62,-.1)):crate(a[0],a[1],z+.18,.2)
@reg('boat',2,130,shadow=False)
def _():
    hull(1.1,.36,.24,mat('#e8a23a'),mat('#c9503a'),-.07);rod((.05,0,.1),(.05,0,1.15),.016,mat(DK));mesh([(.03,0,.25),(.03,0,1.1),(-.5,.05,.28)],[(0,1,2)],mat('#f6efdd'));mesh([(.08,0,.3),(.08,0,1.0),(.48,.03,.3)],[(0,1,2)],mat('#e2574c'))
# ---------- people: outfit -> (skin,shirt,legs,hat,extra)
P={'farmer':('#9a6440','#f1e7cf','#7a5a3a','straw',0),'woman':('#8a5434','#d8463c','dress',None,0),'woman2':('#c08a60','#2f9a96','dress','straw',1),'worker':('#7a4a2c','#4a78a8','#3a5878','cap',0),'gent':('#c89468','#f0dcae','#e8d9b0','panama',0),'soldier':('#9a6440','#6f7a4a','#5a6440','cap2',0),'kid':('#a06a44','#f3c33c','#3f6fa0',None,2),'priest':('#b07a50','#2a2a30','dress',None,0),'tourist':('#e0ac84','#ff7a5a','#f1e7cf','panama',0),'hauler':('#8a5434','#c97a3a','#5a4630','straw',3),'builder':('#9a6440','#e0a83a','#4a5a68','cap3',0)}
def person(k,fr,arms=True):
    skin,sh,lg,hat,ex=P[k];s=.72 if ex==2 else 1;SK=mat(skin,amt=.05);T=mat(sh,amt=.08);a=[.0,.55,0,-.55][fr];z=lambda v:v*s
    # walks toward +X
    if lg=='dress':
        cyl(0,0,z(.06),z(.085),z(.24),T,z(.05),10)
        for d,y in((a,-.03),(-a,.03)):rod((math.sin(d)*z(.07),y*s,0),(0,y*s,z(.12)),z(.022),SK)
    else:
        for d,y in((a,-.035),(-a,.035)):rod((math.sin(d)*z(.13),y*s,.0),(0,y*s,z(.24)),z(.032),mat(lg,amt=.08))
    cyl(0,0,z(.22),z(.062),z(.18),T,z(.075),10)
    for d,y in((-a,-.09),(a,.09)) if arms else ():
        if ex==3:d=1.1
        rod((0,y*s,z(.38)),(math.sin(d)*z(.15),y*s*1.1,z(.38)-math.cos(d)*z(.15)),z(.022),T if d!=9 else SK);ball(math.sin(d)*z(.17),y*s*1.1,z(.38)-math.cos(d)*z(.17),z(.024),SK,sub=1)
    ball(0,0,z(.475),z(.068),SK,sub=2)
    if hat in('straw','panama'):
        m=mat('#e6cf86' if hat=='straw' else '#f7f2e4');r=.13 if hat=='straw' else .1;cyl(0,0,z(.5),z(r),z(.015),m);cyl(0,0,z(.51),z(.062),z(.055),m,z(.05));cyl(0,0,z(.512),z(.065),z(.016),mat('#8a3a2a'),z(.063)) if hat=='panama' else None
    elif hat:
        m=mat({'cap':'#3a4a58','cap2':'#5a6440','cap3':'#d8463c'}[hat]);cyl(0,0,z(.5),z(.072),z(.05),m,z(.066));cyl(z(.04),0,z(.5),z(.06),z(.01),m)
    else:ball(-z(.012),0,z(.49),z(.072),mat('#2a1a14'),sub=2,sx=.95,sz=.9)
    if ex==1:cyl(z(.02),z(.15),z(.18),z(.05),z(.06),mat('#b98a4e'),z(.06))
    if ex==3:
        cbox(.3,0,.1,.26,.2,.1,mat('#a5794a','plankY'));[rod((.18,y,.18),(.08,y,.24),.014,mat('#8a5a30')) for y in(-.08,.08)];[ball(.3,y,.07,.075,mat('#4a3626'),sy=.25) for y in(-.12,.12)];sack(.27,.03,.18,.07);sack(.36,-.03,.18,.06)
