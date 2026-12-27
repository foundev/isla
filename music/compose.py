"""Original tunes for Isla Bochinche. Everything here is composed from scratch: chord cycles, montunos and melodies."""
import mido,random,subprocess,os
TPB=480;E=TPB//2;SX=TPB//4
PROG={'bass':(0,32),'gtr':(1,24),'pno':(2,0),'tpt':(3,56),'flt':(4,73),'mut':(5,59),'str':(6,48),'vib':(7,11),'mar':(8,12),'tre':(10,25),'acc':(11,21),'cla':(12,71),'gt2':(13,24),'vln':(14,40)}
PAN={'bass':64,'gtr':38,'pno':84,'tpt':74,'flt':50,'mut':70,'str':64,'vib':92,'mar':40,'tre':88,'acc':74,'cla':46,'gt2':92,'vln':78}
REV={'bass':10,'gtr':45,'pno':40,'tpt':70,'flt':70,'mut':75,'str':80,'vib':70,'mar':50,'tre':30,'acc':38,'cla':50,'gt2':42,'vln':62}
D=dict(clave=75,mar=70,cab=69,bonH=60,bonL=61,conMute=62,conO=63,conL=64,timH=65,timL=66,gS=73,gL=74,bell=56,kick=36,wbH=76,wbL=77,shk=82,cr=49)
CH={'m':(0,3,7),'M':(0,4,7),'7':(0,4,7,10),'m7':(0,3,7,10),'M7':(0,4,7,11),'6':(0,4,7,9),'m6':(0,3,7,9),'9':(0,4,7,10,14),'dim':(0,3,6,9),'m9':(0,3,7,10,14)}
class T:
    def __init__(s,name,bpm,seed,swing=0):s.n=name;s.bpm=bpm;s.ev=[];s.R=random.Random(seed);s.vol={}
    def note(s,ch,p,t,d,v,h=8):
        t=max(0,int(t+s.R.gauss(0,h*.5)));v=max(1,min(127,int(v+s.R.gauss(0,4))))
        s.ev+=[(t,1,ch,int(p),v),(t+max(20,int(d)),0,ch,int(p),0)]
    def i(s,inst,p,t,d,v):s.note(PROG[inst][0],p,t,d,v)
    def d(s,k,t,v):s.note(9,D[k],t,60,v,6)
    def save(s):
        m=mido.MidiFile(ticks_per_beat=TPB);tr=mido.MidiTrack();m.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(s.bpm)))
        for k,(c,p) in PROG.items():
            tr.append(mido.Message('program_change',channel=c,program=p))
            for cc,v in((10,PAN[k]),(91,REV[k]),(7,s.vol.get(k,100))):tr.append(mido.Message('control_change',channel=c,control=cc,value=v))
        for cc,v in((91,35),(7,s.vol.get('dr',92))):tr.append(mido.Message('control_change',channel=9,control=cc,value=v))
        now=0
        for t,on,c,p,v in sorted(s.ev,key=lambda e:(e[0],e[1])):
            tr.append(mido.Message('note_on' if on else 'note_off',channel=c,note=p,velocity=v,time=t-now));now=t
        m.save(s.n+'.mid')
def vo(ch,lo):  # close voicing from lo upward
    r,q=ch;ps=sorted({(r+i)%12 for i in CH[q]});out=[]
    for k in range(lo,lo+13):
        if k%12 in ps and len(out)<4:out.append(k)
    return out
def scale_run(key,mode):return [ (key+i)%12 for i in ((0,2,3,5,7,8,11) if mode=='hm' else (0,2,3,5,7,8,10) if mode=='m' else (0,2,4,5,7,9,11))]
# ---- percussion (bar = 8 eighths, 2-bar clave)
def perc(t,b,style,k=1.0,fill=False):
    o=b*8*E;c=b%2
    if style in('son','cha','guajira'):
        for x in ((2,4) if c==0 else (0,3,6)):t.d('clave',o+x*E,78*k)
        for x in range(8):t.d('mar',o+x*E,(62 if x%2==0 else 44)*k)
        for x,h,v in((0,'conMute',58),(1,'conMute',34),(2,'conMute',72),(3,'conMute',36),(4,'conMute',56),(5,'conMute',34),(6,'conO',84),(7,'conO',78)):t.d(h,o+x*E,v*k)
        for x,h,v in((0,'bonH',74),(1,'bonH',42),(2,'bonH',52),(3,'bonH',42),(4,'bonH',68),(5,'bonH',42),(6,'bonL',70),(7,'bonH',44)):t.d(h,o+x*E,v*k*.8)
    if style in('son','cha'):
        for x in(0,2,4,6):t.d('gL' if x%4==0 else 'gS',o+x*E,54*k)
        if style=='cha':
            for x in(0,2,4,6):t.d('bell',o+x*E,50*k)
            for x in(3,7):t.d('gS',o+x*E,40*k)
    if style=='bolero':
        for x in range(8):t.d('mar',o+x*E,(52 if x%2==0 else 36)*k)
        for x,h,v in((0,'bonH',62),(1,'bonH',34),(1.5,'bonH',34),(2,'bonH',46),(3,'bonH',34),(4,'bonH',56),(5,'bonH',34),(6,'bonL',56),(7,'bonH',34)):t.d(h,o+x*E,v*k)
        for x,v in((4,48),(6,66),(7,62)):t.d('conO',o+x*E,v*k)
        t.d('conL',o,40*k)
    if style=='bossa':
        for x in range(16):t.d('shk',o+x*SX,(46 if x%4==2 else 28)*k)
        for x in ((0,3,6) if c==0 else (2,5)):t.d('wbH',o+x*E,54*k)
        for x in(3,7):t.d('conO',o+x*E,54*k)
        for x in(0,4):t.d('kick',o+x*E,44*k)
    if fill:
        for j in range(8):t.d('timH' if j<5 else 'timL',o+4*E+j*SX,(50+j*6)*k)
def tumbao(t,b,ch,nx,v=92):
    """anticipated bass: 'and of 2' and '4' (tied over the bar)"""
    o=b*8*E;r=lambda c:36+(c-36%12)%12 if False else (28+((c-28)%12))
    a=r(ch[0]);f=a+7 if a+7<48 else a-5
    if b==0:t.i('bass',a,o,3*E*.9,v)
    t.i('bass',f,o+3*E,3*E*.9,v);t.i('bass',r(nx[0]),o+6*E,5*E*.85,v+4)
def montuno(t,b,ch,nx,inst='pno',lo=60,v=70,octv=True):
    """syncopated 2-bar figure; second-bar push reads the coming chord"""
    o=b*8*E;c=b%2;P=vo(ch,lo);N=vo(nx,lo);pat=((0,0),(1,2),(2,1),(3,0),(5,2),(6,1),(7,'n0')) if c==0 else ((1,2),(2,1),(3,0),(5,2),(6,1),(7,'n0'))
    for x,k in pat:
        p=N[0] if k=='n0' else P[k%len(P)]
        t.i(inst,p,o+x*E,E*.8,v+(8 if x in(3,7) else 0))
        if octv and (k==0 or k=='n0'):t.i(inst,p+12,o+x*E,E*.8,v-2)
def tres(t,b,ch,lo=55,v=74):
    o=b*8*E;P=vo(ch,lo)+[vo(ch,lo)[0]+12]
    for x,k in((0,0),(1,2),(2,1),(3,3),(4,2),(5,0),(6,3),(7,1)) if b%2==0 else ((0,0),(1,1),(3,2),(4,3),(5,2),(6,1),(7,2)):t.i('gtr',P[k%len(P)],o+x*E,E*1.2,v+(8 if x in(0,3,6) else 0))
def melody(t,inst,b0,chords,key,mode,seed,lo,hi,dens=.6,v=88,thirds=None,rh=None):
    """phrase machine: motif A, A', B, cadence. chord tones on strong beats, steps between"""
    R=random.Random(seed);sc=scale_run(key,mode);gr=[p for p in range(lo,hi) if p%12 in sc]
    RH=rh or [[(0,3),(3,1),(4,2),(6,2)],[(0,2),(2,1),(3,3),(6,2)],[(1,1),(2,1),(3,3),(6,1),(7,1)],[(0,1),(1,1),(2,2),(5,1),(6,2)],[(0,6)],[(2,1),(3,1),(4,3)]]
    rA=R.choice(RH[:4]);rB=R.choice(RH[:4]);shape=[R.choice((-2,-1,-1,1,1,2)) for _ in range(8)];i=len(gr)//2+R.randint(-1,2)
    for k,ch in enumerate(chords):
        ct=[(ch[0]+q)%12 for q in CH[ch[1]]];ph=k%4;r=rA if ph in(0,2) else rB if ph==1 else RH[4]
        for j,(x,d) in enumerate(r):
            i+=shape[(j+(ph==2))%8]*(1 if ph!=1 else -1);i=max(1,min(len(gr)-2,i))
            if x in(0,3,4) or d>=3:
                c=[q for q in range(len(gr)) if gr[q]%12 in ct]
                if c:i=min(c,key=lambda q:(abs(q-i),q))
            o=(b0+k)*8*E+x*E;p=gr[i];extra=ch[1]=='7' and p%12==(ch[0]+3)%12
            if extra:p+=1
            t.i(inst,p,o,d*E*.88,v+(6 if x in(0,3) else -4))
            if thirds:t.i(thirds,gr[max(0,i-2)],o,d*E*.88,v-14)
def loop(prog,n):return [prog[i%len(prog)] for i in range(n)]
def riff(t,b,ch,v=84):
    o=b*8*E;P=vo(ch,64)
    for x,d in(((3,1),(6,1.6)) if b%2==0 else ((1,1),(3,1),(6,2))):
        for p in P[:3]:t.i('tpt',p,o+x*E,d*E*.8,v)
C,Db,Dd,Eb,Ee,F,Gb,G,Ab,A,Bb,B=range(12)
def son():
    t=T('1_son_del_muelle',98,11);v=[(A,'m'),(Dd,'m'),(Ee,'7'),(A,'m')];c2=[(F,'M'),(G,'7'),(C,'M'),(Ee,'7'),(A,'m'),(Dd,'m'),(Ee,'7'),(A,'m')];mo=[(A,'m'),(Ee,'7')]
    f=loop(v,4)+loop(v,16)+c2+loop(v,8)+c2+loop(mo,16)+loop(v,12)+[(Ee,'7'),(A,'m6')]
    N=len(f)
    for b,ch in enumerate(f):
        nx=f[min(N-1,b+1)];last=b==N-1
        if last:
            for p in(45,52,57,60,64,69):t.i('gtr',p,b*8*E+(p-45)*3,8*E,82)
            t.i('bass',33,b*8*E,6*E,96);t.d('timH',b*8*E,80);break
        tres(t,b,ch,v=80)
        if b>=2:tumbao(t,b,ch,nx)
        if b>=4:perc(t,b,'son',1,b in(19,27,43,59))
        elif b>=1:perc(t,b,'son',.6)
        if b>=20:montuno(t,b,ch,nx,v=62)
    melody(t,'tpt',4,f[4:12],A,'hm',3,64,82,v=80);melody(t,'tpt',12,f[12:20],A,'hm',3,64,82,v=82,thirds='mut')
    melody(t,'flt',20,f[20:28],A,'hm',8,69,89,v=84);melody(t,'gtr',28,f[28:36],A,'hm',14,60,79,v=100);melody(t,'tpt',36,f[36:44],A,'hm',8,64,82,v=82,thirds='mut')
    for b in range(44,60):
        if (b-44)%4>1:riff(t,b,f[b])
        elif (b-44)%4==0:melody(t,'flt',b,f[b:b+2],A,'hm',b,69,89,v=86)
    melody(t,'tpt',60,f[60:N-2],A,'hm',3,64,82,v=82,thirds='mut');t.vol={'gtr':112,'pno':78,'tpt':82,'mut':80,'flt':96,'bass':112};t.save()
def bolero():
    t=T('2_bolero_de_la_siesta',76,5);p=[(F,'M7'),(Dd,'m7'),(G,'m7'),(C,'7'),(A,'m7'),(Dd,'7'),(G,'m7'),(C,'7')];q=[(Bb,'M7'),(Bb,'m6'),(A,'m7'),(Dd,'7'),(G,'m7'),(C,'7'),(F,'6'),(C,'7')]
    f=p[4:]+p+p+q+p+q[:7]+[(F,'M7')];N=len(f)
    for b,ch in enumerate(f):
        o=b*8*E;P=vo(ch,53);r=28+((ch[0]-28)%12)
        if b==N-1:
            for j,x in enumerate(P+[P[0]+12,P[1]+12]):t.i('gtr',x,o+j*50,8*E,74)
            t.i('bass',r,o,7*E,84);t.i('vib',P[2]+12,o+300,6*E,60);break
        for j,k in enumerate((0,1,2,3,2,1,3,2)):t.i('gtr',P[k%len(P)]+(12 if k==0 and j else 0),o+j*E,E*1.6,66+(8 if j%4==0 else 0))
        t.i('bass',r,o,3*E*.95,86);t.i('bass',r+7 if r<40 else r-5,o+4*E,2*E*.9,78);t.i('bass',r+12 if r<36 else r,o+6*E,2*E*.9,74)
        if b>=2:perc(t,b,'bolero',.85)
        if b>=12:
            for x in P:t.i('str',x+12,o,7.8*E,44)
        if b%2 and b>=4:
            for j,x in enumerate(P[1:]):t.i('vib',x+12,o+(5+j)*E,2*E,52)
    RB=[[(0,3),(3,1),(4,4)],[(1,1),(2,2),(4,3),(7,1)],[(0,2),(2,2),(4,4)],[(0,1),(1,2),(3,1),(4,4)],[(0,7)]]
    melody(t,'mut',4,f[4:12],F,'M',21,62,80,v=84,rh=RB);melody(t,'flt',12,f[12:20],F,'M',9,67,86,v=80,rh=RB);melody(t,'mut',20,f[20:28],F,'M',33,64,82,v=88,rh=RB);melody(t,'gtr',28,f[28:36],F,'M',21,65,82,v=102,rh=RB);melody(t,'mut',36,f[36:N-1],F,'M',33,64,82,v=86,rh=RB,thirds='flt')
    t.vol={'gtr':108,'str':60,'mut':88,'flt':90,'vib':72,'bass':106,'dr':84};t.save()
def cha():
    t=T('3_cha_del_cartero',118,2);p=[(G,'6'),(G,'6'),(C,'7'),(C,'7'),(G,'6'),(Ee,'m7'),(A,'m7'),(Dd,'7')];q=[(C,'M'),(Dd,'7'),(B,'m'),(Ee,'7'),(A,'m7'),(Dd,'7'),(G,'6'),(Dd,'7')];mo=[(G,'M'),(C,'M'),(Dd,'7'),(C,'M')]
    f=mo+p+p+q+p+q+mo*4+p+q[:7]+[(G,'6')];N=len(f)
    for b,ch in enumerate(f):
        o=b*8*E;nx=f[min(N-1,b+1)]
        if b==N-1:
            for x,m in((0,1),(2,1),(3,1),(4,1)):
                for z in vo(ch,60):t.i('pno',z,o+x*E,E*.7,84);t.i('tpt',z+4 if 0 else z,o+x*E,E*.6,74)
                t.i('bass',31,o+x*E,E*.8,98);t.d('timH',o+x*E,84)
            break
        montuno(t,b,ch,nx,v=68);tumbao(t,b,ch,nx)
        for x in(2,6):
            for z in vo(ch,55)[:3]:t.i('gtr',z,o+x*E,E*.6,66)
        perc(t,b,'cha',.85 if b>3 else .7,b in(3,19,27,51))
    melody(t,'flt',4,f[4:12],G,'M',4,71,91,v=88);melody(t,'flt',12,f[12:20],G,'M',4,71,91,v=88,thirds='str');melody(t,'tpt',20,f[20:28],G,'M',17,62,81,v=78,thirds='mut');melody(t,'mar',28,f[28:36],G,'M',23,67,88,v=104);melody(t,'flt',36,f[36:44],G,'M',17,71,91,v=88)
    for b in range(44,60):
        if (b-44)%4<2:riff(t,b,f[b],76)
        elif (b-44)%4==2:melody(t,'flt',b,f[b:b+2],G,'M',b,74,93,v=90)
    melody(t,'flt',60,f[60:N-1],G,'M',4,71,91,v=88,thirds='mut');t.vol={'pno':86,'flt':98,'tpt':78,'mut':74,'str':66,'gtr':84,'mar':110,'bass':110,'dr':88};t.save()
def guajira():
    t=T('4_guajira_del_monte',84,8);p=[(Dd,'M'),(G,'M'),(A,'7'),(G,'M')];q=[(B,'m'),(Ee,'m7'),(A,'7'),(Dd,'M'),(G,'M'),(Ee,'m7'),(A,'7'),(Dd,'M')]
    f=p+p*3+q+p*2+q+p*2+[(A,'7'),(Dd,'6')];N=len(f)
    for b,ch in enumerate(f):
        nx=f[min(N-1,b+1)]
        if b==N-1:
            for j,x in enumerate((38,50,57,62,66,71)):t.i('gtr',x,b*8*E+j*60,8*E,76)
            break
        tres(t,b,ch,57,78)
        if b>=2:tumbao(t,b,ch,nx,86)
        if b>=4:perc(t,b,'guajira',.78,b in(15,31))
        if b>=16:
            for z in vo(ch,50)[:3]:t.i('str',z+12,b*8*E,7.6*E,36)
    melody(t,'gtr',4,f[4:16],Dd,'M',6,66,84,v=104);melody(t,'flt',16,f[16:24],Dd,'M',12,69,88,v=82);melody(t,'gtr',24,f[24:32],Dd,'M',19,64,84,v=104);melody(t,'mut',32,f[32:40],Dd,'M',12,62,81,v=80,thirds='gtr');melody(t,'flt',40,f[40:N-1],Dd,'M',6,69,88,v=84)
    t.vol={'gtr':114,'str':58,'flt':94,'mut':82,'bass':108,'dr':86};t.save()
def bossa():
    t=T('5_lluvia_en_el_malecon',122,4);p=[(Dd,'m9'),(Dd,'m9'),(G,'9'),(G,'9'),(C,'M7'),(C,'M7'),(A,'7'),(A,'7')];q=[(F,'M7'),(F,'M7'),(F,'m6'),(F,'m6'),(Ee,'m7'),(A,'7'),(Dd,'m9'),(G,'9')]
    f=p+p+p+q+p+q+p+p[:4]+[(C,'M7'),(C,'M7')];N=len(f)
    for b,ch in enumerate(f):
        o=b*8*E;P=vo(ch,54);r=28+((ch[0]-28)%12)
        if b==N-1:
            for j,x in enumerate(P):t.i('gtr',x,o+j*70,8*E,70)
            t.i('vib',83,o+400,6*E,56);t.i('bass',r,o,7*E,80);break
        for x,d in(((0,2),(3,1),(5,2)) if b%2==0 else ((0,1),(2,1.4),(4,1),(7,1))):
            for z in P[1:]:t.i('gtr',z,o+x*E,d*E*.8,64)
        t.i('bass',r,o,3*E*.9,84);t.i('bass',r+7 if r<40 else r-5,o+3*E,E*.8,68);t.i('bass',r+7 if r<40 else r-5,o+4*E,3*E*.9,82);t.i('bass',r,o+7*E,E*.8,66)
        if b>=4:perc(t,b,'bossa',.9)
        if b>=16 and b%2==0:
            for z in P:t.i('str',z+12,o,15.5*E,36)
    RB=[[(0,3),(3,2),(5,3)],[(1,2),(3,3),(6,2)],[(0,1),(1,2),(3,3)],[(2,1),(3,2),(5,3)],[(0,7)]]
    melody(t,'flt',8,f[8:16],C,'M',31,67,86,v=82,rh=RB);melody(t,'vib',16,f[16:24],C,'M',31,69,88,v=88,rh=RB);melody(t,'mut',24,f[24:32],C,'M',44,64,82,v=80,rh=RB);melody(t,'pno',32,f[32:40],C,'M',52,69,91,v=80,rh=RB);melody(t,'flt',40,f[40:48],C,'M',44,69,88,v=84,rh=RB,thirds='vib');melody(t,'flt',48,f[48:N-1],C,'M',31,67,86,v=80,rh=RB)
    t.vol={'gtr':104,'str':56,'flt':92,'vib':84,'mut':82,'pno':88,'bass':104,'dr':84};t.save()
# ==== second set: written melodies over older dance forms, small acoustic groups
def deg(tok,key,mode):
    a=0
    while tok[-1] in '#b':a+=1 if tok[-1]=='#' else -1;tok=tok[:-1]
    d=int(tok)-1;sc=(0,2,4,5,7,9,11) if mode=='M' else (0,2,3,5,7,8,11);return key+sc[d%7]+12*(d//7)+a
def mel(t,inst,b,txt,key,mode,v=90,L=8,third=None,orn=.25,leg=.9):
    """bars split by |, tokens degree:eighths, r = rest. third = second player a diatonic third below"""
    for k,bar in enumerate(txt.split('|')):
        x=0
        for tok in bar.split():
            d,n=tok.split(':');n=int(n)
            if d!='r':
                p=deg(d,key,mode);o=(b+k)*L*E+x*E;acc=6 if x in(0,3) else 0
                if n>=2 and t.R.random()<orn:t.i(inst,p-1 if t.R.random()<.5 else p+2,o-38,34,v-22)
                pl(t,inst,p,o,n*E*leg,v+acc)
                if third:
                    q=d.rstrip('#b');low=deg(str(int(q)-2)+d[len(q):],key,mode) if d==q else p-3
                    pl(t,third,low,o+9,n*E*leg,v+acc-12)
            x+=n
        assert x==L,(bar,x)
def pl(t,inst,p,o,d,v):
    if inst=='tre':t.i('tre',p,o,d,v);t.i('tre',p+12,o+11,d,v-20)
    else:t.i(inst,p,o,d,v)
def strum(t,inst,ch,o,d,v,lo=50,up=False,n=4):
    P=vo(ch,lo);P=(P+[P[0]+12])[:n+1]
    for j,p in enumerate(P[::-1] if up else P):t.i(inst,p,o+j*13,d,v-j*3)
def treslick(t,b,ch,nx,v=78,lo=60):
    o=b*8*E;P=vo(ch,lo);P=P+[P[0]+12];q=vo(nx,lo)[0]
    for x,k in((0,0),(1,2),(2,1),(3,3),(5,2),(6,1),(7,'n')) if b%2==0 else ((1,2),(2,3),(3,1),(4,2),(5,0),(6,2),(7,'n')):pl(t,'tre',q if k=='n' else P[k%len(P)],o+x*E,E*.85,v+(9 if x in(3,7) else 0))
def closing(t,b,ch,L=8,v=84):
    strum(t,'gtr',ch,b*L*E,7*E,v,48);strum(t,'gt2',ch,b*L*E+20,7*E,v-10,60,n=3);t.i('bass',28+((ch[0]-28)%12),b*L*E,5*E,96)
def vecino():
    t=T('6_vecino_nuevo',102,61);K=62;I,V,S,I7=(Dd,'M'),(A,'7'),(G,'M'),(Dd,'7')
    a=[I,I,V,V,V,V,I,I];b=[S,S,I,I,V,V,I,I];mo=[I,V];f=[I,I,V,I]+a+a+b+a+mo*8+b+a+[I];N=len(f)
    Atx="r:2 5:1 5:1 6:1 5:1 3:2|r:1 3:1 4:1 5:1 r:1 3:1 1:2|r:2 2:1 2:1 4:1 3:1 2:2|r:1 2:1 4:1 6:1 r:1 5:1 4:2|r:2 4:1 4:1 6:1 5:1 4:2|r:1 4:1 2:1 4:1 r:1 3:1 2:2|3:3 5:1 r:1 3:1 2:1 1:1|1:6 r:2"
    Btx="8:3 8:1 r:1 6:1 4:2|r:1 6:1 8:1 9:1 r:1 8:1 6:2|5:3 5:1 r:1 8:1 5:2|r:1 3:1 5:1 6:1 r:1 5:1 3:2|4:3 4:1 r:1 6:1 5:2|r:1 7:1 6:1 5:1 r:1 4:1 2:2|3:1 5:1 3:1 2:1 r:1 3:1 2:1 1:1|1:6 r:2"
    for q,ch in enumerate(f):
        nx=f[min(N-1,q+1)]
        if q==N-1:closing(t,q,ch);t.d('bonH',q*8*E,70);break
        treslick(t,q,ch,nx,72 if q>3 else 86)
        for x in(2,6):strum(t,'gtr',ch,q*8*E+x*E,E*.7,60,52,x==6,3)
        if q>=2:tumbao(t,q,ch,nx,90)
        perc(t,q,'guajira' if q>=4 else 'none',.82,q in(19,35,51))
        if q>=4:
            for x in(0,2,4,6):t.d('gL' if x%4==0 else 'gS',q*8*E+x*E,44)
    mel(t,'gtr',4,Atx,K,'M',104,third='gt2');mel(t,'gtr',12,Atx,K,'M',104,third='gt2');mel(t,'gtr',20,Btx,K,'M',106,third='gt2');mel(t,'flt',28,Atx,K+12,'M',84)
    c1="5:1 5:1 r:1 6:1 5:1 r:1 3:2|2:1 4:1 r:1 4:1 2:2 r:2";r1="r:1 8:1 5:1 3:1 5:1 6:1 5:1 3:1|4:1 r:1 2:1 4:1 7:1 6:1 5:1 4:1";r2="8:1 7:1 8:1 5:1 r:1 6:1 5:1 3:1|2:1 4:1 5:1 7:1 r:1 9:1 7:2";r3="3:1 5:1 8:1 10:1 9:1 8:1 6:1 5:1|r:1 7:1 r:1 6:1 5:1 4:1 2:2"
    for k,(w,x) in enumerate((('g',c1),('t',r1),('g',c1),('t',r2),('g',c1),('f',r3),('g',c1),('t',r1))):
        if w=='g':mel(t,'gtr',36+2*k,x,K,'M',106,third='gt2')
        elif w=='t':mel(t,'tre',36+2*k,x,K,'M',98)
        else:mel(t,'flt',36+2*k,x,K+12,'M',86)
    mel(t,'gtr',52,Btx,K,'M',106,third='gt2');mel(t,'gtr',60,Atx,K,'M',106,third='gt2');mel(t,'flt',60,Atx,K+12,'M',66)
    t.vol={'gtr':116,'gt2':104,'tre':80,'flt':88,'bass':112,'dr':84};t.save()
def fidelia():
    t=T('7_el_acordeon_de_fidelia',148,71);K=67;I,V,S=(G,'M'),(Dd,'7'),(C,'M')
    a=[I,V,V,I];b=[S,I,V,I];f=a+a*4+b*4+a*4+[I,I,V,V]*4+b*4+a*4+[I];N=len(f)
    A1="5:1 3:1 5:1 8:1 7:1 5:1 6:1 5:1|4:1 2:1 4:1 7:1 6:1 5:1 4:1 2:1|2:1 4:1 5:1 7:1 9:1 7:1 5:1 4:1|3:1 5:1 3:1 2:1 1:2 r:2"
    A2="8:1 5:1 3:1 5:1 8:1 9:1 8:1 5:1|7:1 5:1 4:1 5:1 7:1 9:1 7:1 5:1|r:1 4:1 5:1 7:1 r:1 6:1 5:1 4:1|3:1 r:1 5:1 r:1 8:2 r:2"
    B1="6:1 8:1 6:1 4:1 6:2 8:2|5:1 8:1 5:1 3:1 5:2 8:2|4:1 5:1 7:1 9:1 8:1 7:1 5:1 4:1|3:1 5:1 8:1 5:1 8:2 r:2"
    B2="r:1 4:1 6:1 8:1 11:2 8:2|r:1 3:1 5:1 8:1 10:2 8:2|9:1 9:1 7:1 5:1 7:1 6:1 5:1 4:1|5:1 3:1 2:1 3:1 1:2 r:2"
    J="8:1 r:1 8:1 5:1 r:1 6:1 5:2|r:1 3:1 5:1 r:1 8:2 5:2|7:1 r:1 7:1 5:1 r:1 6:1 5:2|r:1 4:1 5:1 r:1 9:2 7:2"
    for q,ch in enumerate(f):
        o=q*8*E;r=28+((ch[0]-28)%12);g=r+7 if r<40 else r-5
        if q==N-1:closing(t,q,ch);strum(t,'acc',ch,o,2*E,80,60);t.d('conL',o,100);break
        for x,p in((0,r),(2,g),(4,r),(6,g)) if q%2==0 else ((0,r),(3,r+4 if ch[1]=='M' else r+4),(4,g),(6,g)):t.i('bass',p,o+x*E,E*1.3,92)
        for x in(2,6):strum(t,'gtr',ch,o+x*E,E*.5,66,52,False,3)
        for x in(1,3,5,7):strum(t,'gtr',ch,o+x*E,E*.35,44,57,True,2)
        # guira and tambora
        for x in range(8):t.d('gS' if x%2 else 'gL',o+x*E,58 if x%4==0 else 46)
        for x in(3,7):t.d('cab',o+x*E+SX,44)
        for x,h,v in((0,'conL',88),(1,'timL',34),(2,'conMute',64),(3,'conMute',58),(4,'conL',60),(5,'timL',34),(6,'conO',84),(7,'conO',80)):t.d(h,o+x*E,v*.9)
        if q%8==7:
            for x in(5,5.5,6,6.5,7,7.5):t.d('conO',o+x*E,70+x*3)
    q=0
    for x in(A1,A1,A2,A1,A2):mel(t,'acc',q,x,K,'M',92,third='acc' if x is A2 else None,orn=.1);q+=4
    for x in(B1,B2,B1,B2):mel(t,'acc',q,x,K,'M',92,third='acc',orn=.1);q+=4
    for x in(A1,A2,A1,A2):mel(t,'cla',q,x,K,'M',88,orn=.1);mel(t,'acc',q,"r:8|r:8|r:8|r:4 8:1 7:1 5:2",K,'M',84);q+=4
    for k in range(4):mel(t,'acc' if k%2==0 else 'cla',q,J,K,'M',92,third='acc' if k%2==0 else None,orn=.1);q+=4
    for x in(B1,B2,B1,B2):mel(t,'acc',q,x,K,'M',92,third='cla',orn=.1);q+=4
    for x in(A1,A2,A2,A1):mel(t,'acc',q,x,K,'M',94,third='acc' if x is A2 else None,orn=.1);q+=4
    t.vol={'acc':92,'cla':92,'gtr':86,'bass':112,'dr':90};t.save()
def danzon():
    t=T('8_danzon_de_la_audiencia',112,81);K=65;I,V,S,VI,III=(F,'M'),(C,'7'),(Bb,'M'),(Dd,'m'),(A,'7')
    p=[I,V,V,I];a=[I,I,V,V,V,V,I,I];c=[VI,VI,III,III,III,III,VI,VI];f=p+p+a+a+p+c+c+p+a+a+[I];N=len(f)
    P1="5:2 8:1 7:2 8:1 9:2|7:2 5:2 4:2 2:2|4:2 7:1 6:2 5:1 4:2|3:2 5:2 8:2 r:2"
    A1="3:2 4:1 5:2 6:1 5:2|8:3 7:1 6:2 5:2|4:2 5:1 6:2 5:1 4:2|2:4 r:4|2:2 3:1 4:2 5:1 4:2|7:3 6:1 5:2 4:2|3:2 4:1 5:2 4:1 3:2|1:4 r:4"
    C1="6:3 7:1 8:4|10:3 9:1 8:2 7:2|7:2 8:1 9:2 8:1 7:2|5#:4 r:4|5#:3 7:1 9:4|11:2 10:2 9:2 7:2|8:2 9:1 8:2 7:1 6:2|6:6 r:2"
    for q,ch in enumerate(f):
        o=q*8*E;r=28+((ch[0]-28)%12);g=r+7 if r<40 else r-5;Q=vo(ch,55)
        if q==N-1:closing(t,q,ch);strum(t,'pno',ch,o,6*E,78,53);t.d('timL',o,84);break
        cin=q%2==0
        for x,d in((0,3),(3,1),(4,2),(6,2)) if cin else ((0,2),(4,2),(6,2)):t.i('bass',r if x in(0,4) else g,o+x*E,d*E*.85,88)
        for x in(2,3,6) if cin else(2,6):
            for z in Q[:3]:t.i('pno',z,o+x*E,E*.8,60)
        for x in(0,2,3,5,6) if cin else(0,2,4,6):t.d('timH' if x else 'timL',o+x*E,66 if x in(0,3) else 50)
        for x in(0,2,3,4,6,7):t.d('gL' if x in(0,4) else 'gS',o+x*E,52)
        if 24<=q<44:
            for z in Q[:3]:t.i('str',z,o,7.6*E,38)
    q=0
    mel(t,'flt',0,P1,K+12,'M',84);mel(t,'flt',4,P1,K+12,'M',86,third='cla');mel(t,'cla',8,A1,K,'M',92,third='gt2');mel(t,'flt',16,A1,K+12,'M',86,third='cla');mel(t,'flt',24,P1,K+12,'M',84)
    mel(t,'vln',28,C1,K,'M',82,orn=.1,leg=.97);mel(t,'vln',36,C1,K,'M',84,orn=.1,leg=.97);mel(t,'pno',36,"r:4 8:1 10:1 13:2|r:8|r:4 9:1 7:1 5#:2|r:2 7:1 9:1 11:4|r:8|r:4 11:1 9:1 7:2|r:8|r:2 6:1 8:1 10:1 13:3",K+12,'M',66,orn=0)
    mel(t,'flt',44,P1,K+12,'M',86,third='cla');mel(t,'cla',48,A1,K,'M',92,third='gt2');mel(t,'flt',56,A1,K+12,'M',88,third='cla');mel(t,'vln',56,A1,K,'M',62,orn=0)
    t.vol={'flt':90,'cla':94,'gt2':80,'vln':84,'pno':84,'str':58,'bass':108,'dr':80};t.save()
def habanera():
    t=T('9_carta_sin_sello',70,91);K=69;i,V,I=(A,'m'),(Ee,'7'),(A,'M')
    m=[i,i,V,V,V,V,i,i];M_=[I,I,V,V,V,V,I,I];f=[i,V,i,i]+m+m+M_+M_+m[:8]+[i];N=len(f)
    X="5:3 4:1 3:2 2:2|1:4 r:1 1:1 2:1 3:1|4:3 3:1 2:2 0:2|2:6 r:2|2:3 3:1 4:2 5:2|6:3 5:1 4:2 2:2|3:3 2:1 1:2 0:2|1:6 r:2"
    Y="3:3 4:1 5:2 8:2|7:2 6:2 5:4|4:3 5:1 6:2 5:2|4:6 r:2|2:3 3:1 4:2 7:2|6:2 5:2 4:4|5:3 4:1 3:2 2:2|1:6 r:2"
    for q,ch in enumerate(f):
        o=q*8*E;r=28+((ch[0]-28)%12);Q=vo(ch,52)
        if q==N-1:
            for j,z in enumerate((45,52,57,60,64,69,76)):t.i('gtr',z,o+j*85,9*E,76-j*2)
            t.i('bass',33,o,8*E,80);break
        # habanera bass, with the guitar answering on top
        for x,p,d in((0,r,3),(3,r+7 if r<40 else r-5,1),(4,r+12 if r<36 else r,2),(6,r+7 if r<40 else r-5,2)):t.i('bass',p,o+x*E,d*E*.9,80)
        for x,k in((0,0),(1,1),(2,2),(3,1),(4,0),(5,2),(6,1),(7,2)):t.i('gt2',Q[k%len(Q)]+(12 if k==0 and x==4 else 0),o+x*E,E*1.7,60+(6 if x in(0,3) else 0))
        if q>=12:
            for x,v in((0,40),(2,26),(3,34),(4,40),(6,30),(7,24)):t.d('mar',o+x*E,v)
            for x,h,v in((0,'bonL',34),(3,'bonH',38),(4,'bonH',32),(6,'bonH',34)):t.d(h,o+x*E,v)
    mel(t,'gtr',4,X,K,'hm',102,orn=.35);mel(t,'gtr',12,X,K,'hm',102,third='gt2',orn=.35);mel(t,'flt',20,Y,K,'M',84);mel(t,'gtr',28,Y,K,'M',104,third='gt2');mel(t,'flt',28,"r:8|r:4 8:1 9:1 10:2|r:8|r:2 9:2 8:2 7:2|r:8|r:4 11:2 9:2|r:8|r:2 5:2 8:4",K,'M',70)
    mel(t,'gtr',36,X,K,'hm',100,orn=.35);t.vol={'gtr':118,'gt2':88,'flt':84,'bass':104,'dr':78};t.save()
def herradura():
    t=T('10_camino_de_herradura',116,101);K=64;L=6;I,S,V=(Ee,'M'),(A,'M'),(B,'7');a=[I,S,V,V];f=a+a*4+a*4+a*4+a*4+a*4+a*2+[I];N=len(f)
    A1="5:1 5:1 5:1 6:1 5:1 3:1|4:2 6:2 4:2|5:3 4:1 3:1 2:1|2:4 r:2|3:1 3:1 3:1 5:1 3:1 1:1|4:2 6:2 8:2|7:3 6:1 5:1 4:1|5:4 r:2"
    B1="8:3 7:1 6:1 5:1|6:2 4:2 6:2|5:1 6:1 5:1 4:1 3:1 2:1|2:4 r:2|3:1 4:1 5:1 8:2 5:1|6:2 8:2 6:2|7:1 6:1 5:1 4:1 2:1 4:1|5:4 r:2"
    D1="8:1 5:1 3:1 5:1 3:1 1:1|4:1 6:1 8:1 11:1 8:1 6:1|9:1 7:1 5:1 7:1 5:1 4:1|2:1 4:1 5:1 7:1 5:1 4:1|3:1 5:1 8:1 10:1 8:1 5:1|6:2 8:2 6:2|7:1 9:1 7:1 5:1 4:1 2:1|5:4 r:2"
    for q,ch in enumerate(f):
        o=q*L*E;r=28+((ch[0]-28)%12);Q=vo(ch,56);Q=Q+[Q[0]+12]
        if q==N-1:closing(t,q,ch,L);break
        if q%2==0:
            for x in(0,3):t.i('bass',r,o+x*E,2.6*E,88)
        else:
            for x,p in((0,r),(2,r+7 if r<40 else r-5),(4,r)):t.i('bass',p,o+x*E,1.8*E,86)
        for x in range(6):pl(t,'tre',Q[(0,2,1,3,2,1)[x]%len(Q)],o+x*E,E,66+(10 if x in((0,3) if q%2==0 else (0,2,4)) else 0))
        for x in(0,3) if q%2==0 else(2,4):strum(t,'gtr',ch,o+x*E,E*1.1,58,50,False,3)
        if q>=4:
            for x in range(6):t.d('mar',o+x*E,52 if x in(0,3) else 34)
            for x in(0,2,3) if q%2==0 else(0,2,4):t.d('clave',o+x*E,46)
            for x,h in((0,'bonL'),(2,'bonH'),(3,'bonH'),(5,'bonH')):t.d(h,o+x*E,46)
            for x in(0,3):t.d('gL',o+x*E,34)
    mel(t,'gtr',4,A1,K,'M',104,L,'gt2');mel(t,'gtr',12,A1,K,'M',104,L,'gt2');mel(t,'flt',20,B1,K+12,'M',82,L);mel(t,'flt',28,B1,K+12,'M',84,L);mel(t,'tre',36,D1,K,'M',100,L);mel(t,'tre',44,D1,K,'M',100,L);mel(t,'gtr',52,B1,K,'M',106,L,'gt2');mel(t,'gtr',60,B1,K,'M',106,L,'gt2');mel(t,'flt',68,A1,K+12,'M',84,L);mel(t,'gtr',76,A1,K,'M',104,L,'gt2');mel(t,'gtr',84,A1,K,'M',106,L,'gt2');mel(t,'flt',84,A1,K+12,'M',68,L)
    t.vol={'gtr':116,'gt2':102,'tre':84,'flt':88,'bass':110,'dr':80};t.save()
def gallinas():
    t=T('11_dos_gallinas_y_un_ministro',116,111);K=60;I,S,V=(C,'M'),(F,'M'),(G,'7');a=[I,S,V,I];f=a+a*4+a*2+a*2+a*4+a*2+a*2+[I];N=len(f)
    R1="r:1 5:1 r:1 3:1 5:1 r:1 6:1 5:1|r:1 6:1 r:1 4:1 6:1 r:1 8:1 6:1|r:1 7:1 r:1 5:1 7:1 r:1 6:1 4:1|3:1 r:1 5:1 r:1 1:2 r:2"
    R2="r:1 8:1 5:1 8:1 r:1 10:1 8:1 5:1|r:1 8:1 6:1 8:1 r:1 11:1 8:1 6:1|r:1 9:1 7:1 5:1 r:1 7:1 6:1 5:1|8:1 r:1 5:1 r:1 8:2 r:2"
    H="8:2 r:1 8:1 9:1 8:1 6:2|r:1 4:1 6:1 8:1 r:1 6:1 4:2|5:2 r:1 5:1 7:1 9:1 7:2|8:1 r:1 5:1 r:1 8:2 r:2"
    G2="5:1 5:1 r:1 5:1 6:1 5:1 3:2|4:1 4:1 r:1 6:1 8:2 6:2|7:1 r:1 7:1 6:1 r:1 5:1 4:2|3:1 2:1 r:1 1:1 r:4"
    for q,ch in enumerate(f):
        o=q*8*E;nx=f[min(N-1,q+1)]
        if q==N-1:closing(t,q,ch);pl(t,'tre',72,o,2*E,96);t.d('bonL',o,96);break
        if q>=4:tumbao(t,q,ch,nx,96)
        if q>=4:
            for x in range(8):t.d('mar',o+x*E,60 if x%2==0 else 44);t.d('gS',o+x*E,40 if x%2==0 else 28)
            for x,h,v in((0,'bonL',60),(1,'bonH',50),(2.5,'bonH',46),(3,'bonH',72),(4,'bonL',40),(5,'bonH',58),(6,'bonL',74),(7,'bonH',62)):t.d(h,o+x*E,v)
        if q>=20:
            for x in(1,3,6) if q%2 else(2,4,7):strum(t,'gtr',ch,o+x*E,E*.6,60,52,q%2==0,3)
        if q%8==3 and q>=4:
            for j in range(6):t.d('bonH',o+5*E+j*SX,56+j*7)
    for q,x in zip(range(0,20,4),(R1,R1,R2,R1,R2)):mel(t,'tre',q,x,K+12 if 0 else K,'M',100,orn=.1)
    for q in(20,24):mel(t,'tre',q,R1,K,'M',74,orn=0);mel(t,'gtr',q,G2,K,'M',108,third='gt2')
    for q in(28,32):mel(t,'tre',q,R1,K,'M',74,orn=0);mel(t,'flt',q,H,K+12,'M',88)
    for q,x in zip(range(36,52,4),(R2,R1,R2,R2)):mel(t,'tre',q,x,K,'M',104,orn=.15)
    for q in(52,56):mel(t,'tre',q,R1,K,'M',74,orn=0);mel(t,'gtr',q,G2,K,'M',108,third='gt2')
    for q in(60,64):mel(t,'tre',q,R2,K,'M',80,orn=0);mel(t,'flt',q,H,K+12,'M',90);mel(t,'gtr',q,H,K,'M',98,third='gt2')
    t.vol={'gtr':112,'gt2':100,'tre':96,'flt':88,'bass':114,'dr':92};t.save()
import sys
ALL=[son,bolero,cha,guajira,bossa,vecino,fidelia,danzon,habanera,herradura,gallinas]
PICK=sys.argv[1:] # names to redo, or none for all
for f in ALL:
    if not PICK or f.__name__ in PICK:f()
WARM='bass=g=1.5:f=140,treble=g=-2.5:f=7500,'
for m in sorted(x for x in os.listdir('.') if x.endswith('.mid')):
    n=m[:-4];subprocess.run(['fluidsynth','-ni','-g','0.55','-r','44100','-o','synth.reverb.room-size=0.55','-o','synth.reverb.level=0.5','-F',n+'.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',m],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',n+'.wav','-af','highpass=f=35,'+(WARM if int(n.split('_')[0])>5 else '')+'acompressor=threshold=-18dB:ratio=2.2:attack=15:release=160,loudnorm=I=-16:TP=-1.5:LRA=9,silenceremove=stop_periods=-1:stop_duration=2:stop_threshold=-55dB','-ar','44100','-b:a','112k',n+'.mp3'])
