import bpy,math,random,os
from mathutils import Vector
S=bpy.context.scene
PPU=128/math.sqrt(2)
M={}
def reset():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
    for m in list(bpy.data.meshes): bpy.data.meshes.remove(m)
def setup(samples=40):
    S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=samples
    S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.max_bounces=4
    S.render.film_transparent=True;S.view_settings.view_transform='Standard';S.view_settings.look='None'
    S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA'
    S.render.resolution_percentage=100;S.render.use_persistent_data=True
    S.cycles.pixel_filter_type='BLACKMAN_HARRIS';S.cycles.filter_width=1.2
    w=S.world or bpy.data.worlds.new('w');S.world=w;w.use_nodes=True
    bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(.52,.70,1,1);bg.inputs[1].default_value=.75
def stage(n,shadow=True):
    s=bpy.data.lights.new('s','SUN');s.energy=3.9;s.angle=.03;s.color=(1,.9,.72)
    o=bpy.data.objects.new('s',s);S.collection.objects.link(o)
    o.rotation_euler=Vector((1,.38,1.05)).to_track_quat('Z','Y').to_euler()
    if shadow:
        bpy.ops.mesh.primitive_plane_add(size=n*3+6,location=(0,0,-.002));p=bpy.context.object;p.is_shadow_catcher=True
def shoot(path,W,H,below):
    """anchor (origin on ground) lands at x=W/2,y=H-below"""
    c=bpy.data.cameras.new('c');c.type='ORTHO';o=bpy.data.objects.new('c',c);S.collection.objects.link(o)
    c.ortho_scale=max(W,H)/PPU;c.clip_end=200
    o.rotation_euler=(math.radians(60),0,math.radians(135))
    d=o.rotation_euler.to_matrix();up=d@Vector((0,1,0));back=d@Vector((0,0,1))
    o.location=back*40+up*((H/2-below)/PPU)
    S.camera=o;S.render.resolution_x=W;S.render.resolution_y=H;S.render.filepath=path
    bpy.ops.render.render(write_still=True)
def h2l(h):
    h=h.lstrip('#');return tuple(((int(h[i:i+2],16)/255)**2.2) for i in(0,2,4))
def mat(col,kind='plain',rough=.8,amt=.18,sc=9,metal=0):
    k=(col,kind,rough,amt,sc)
    if k in M:return M[k]
    m=bpy.data.materials.new(kind);m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;b=N['Principled BSDF']
    c=h2l(col);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    geo=N.new('ShaderNodeNewGeometry')
    ns=N.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=sc;ns.inputs['Detail'].default_value=5
    L.new(geo.outputs['Position'],ns.inputs['Vector'])
    r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.7
    r.color_ramp.elements[0].color=(*[x*(1-amt*1.6) for x in c],1);r.color_ramp.elements[1].color=(*[min(1,x*(1+amt)) for x in c],1)
    L.new(ns.outputs[0],r.inputs[0]);out=r.outputs[0]
    def wave(axis,scale,dist=0):
        w=N.new('ShaderNodeTexWave');w.bands_direction=axis;w.inputs['Scale'].default_value=scale;w.inputs['Distortion'].default_value=dist
        L.new(geo.outputs['Position'],w.inputs['Vector']);return w.outputs['Fac']
    def bump(f,s,d=.03):
        bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=s;bp.inputs['Distance'].default_value=d
        L.new(f,bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    def mul(col,f,lo):
        mr=N.new('ShaderNodeMapRange');mr.inputs['To Min'].default_value=lo;L.new(f,mr.inputs[0])
        mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1
        L.new(col,mx.inputs[6]);L.new(mr.outputs[0],mx.inputs[7]);return mx.outputs[2]
    if kind in('tileX','tileY'):   # ridge lines vary along X or Y
        f=wave(kind[-1],3.4);bump(f,.9,.05);out=mul(out,f,.55);out=mul(out,wave('Z',3.2),.8)
    elif kind in('tinX','tinY'):f=wave(kind[-1],5);bump(f,.6,.03);out=mul(out,f,.72)
    elif kind=='board':f=wave('Z',3.4);bump(f,.6,.03);out=mul(out,f,.72)
    elif kind in('plankX','plankY'):f=wave(kind[-1],2.6);bump(f,.5,.02);out=mul(out,f,.7)
    elif kind=='stucco':bump(ns.outputs[0],.25,.03)
    elif kind=='thatch':
        ns.inputs['Scale'].default_value=30;mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,.25)
        L.new(geo.outputs['Position'],mp.inputs[0]);L.new(mp.outputs[0],ns.inputs['Vector']);bump(ns.outputs[0],1,.06)
    elif kind=='stone':
        v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=6;L.new(geo.outputs['Position'],v.inputs['Vector'])
        out=mul(out,v.outputs['Color'],.6);bump(v.outputs['Distance'],.5,.03)
    elif kind=='pave':
        br=N.new('ShaderNodeTexBrick');br.inputs['Scale'].default_value=3.2;br.inputs['Mortar Size'].default_value=.03
        L.new(geo.outputs['Position'],br.inputs['Vector']);iv=N.new('ShaderNodeInvert');L.new(br.outputs['Fac'],iv.inputs[1]);out=mul(out,iv.outputs[0],.7)
    elif kind=='leaf':b.inputs['Roughness'].default_value=.6
    L.new(out,b.inputs['Base Color']);M[k]=m;return m
def mesh(v,f,m,smooth=False):
    me=bpy.data.meshes.new('m');me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new('m',me);S.collection.objects.link(o)
    me.materials.append(m)
    if smooth:
        for p in me.polygons:p.use_smooth=True
    return o
def box(x0,y0,z0,x1,y1,z1,m):
    v=[(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]
    return mesh(v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
def cbox(x,y,z,w,d,h,m):return box(x-w/2,y-d/2,z,x+w/2,y+d/2,z+h,m)
def cyl(x,y,z,r,h,m,r2=None,n=14):
    r2=r if r2 is None else r2
    v=[(x+r*math.cos(a),y+r*math.sin(a),z) for a in[i*2*math.pi/n for i in range(n)]]+[(x+r2*math.cos(a),y+r2*math.sin(a),z+h) for a in[i*2*math.pi/n for i in range(n)]]
    return mesh(v,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m)
def rod(a,b,r,m,n=6):
    a=Vector(a);b=Vector(b);q=(b-a).to_track_quat('Z','Y');l=(b-a).length;v=[]
    for z in(0,l):
        for i in range(n):v.append(a+q@Vector((r*math.cos(i*2*math.pi/n),r*math.sin(i*2*math.pi/n),z)))
    return mesh(v,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m)
def ball(x,y,z,r,m,sx=1,sy=1,sz=1,rough=0,sub=2,seed=0):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=1,location=(x,y,z));o=bpy.context.object
    R=random.Random(seed+int(x*99+y*77+z*31))
    for v in o.data.vertices:
        k=1+(R.random()-.5)*rough;v.co=Vector((v.co.x*sx*r*k,v.co.y*sy*r*k,v.co.z*sz*r*k))
    o.data.materials.append(m)
    if rough<.3:
        for p in o.data.polygons:p.use_smooth=True
    return o
TC='#c4613a'
def slab(p,t,m): # extrude quad/tri down by t
    n=len(p);v=[tuple(a) for a in p]+[(a[0],a[1],a[2]-t) for a in p]
    return mesh(v,[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],m)
def gable(x0,y0,x1,y1,z,h,ax='X',ov=.12,col=TC,kind='tile',wall=None):
    """ridge runs along ax"""
    t=.05
    if wall:
        if ax=='X':
            ym=(y0+y1)/2;v=[(x0,y0,z),(x0,y1,z),(x0,ym,z+h),(x1,y0,z),(x1,y1,z),(x1,ym,z+h)]
        else:
            xm=(x0+x1)/2;v=[(x0,y0,z),(x1,y0,z),(xm,y0,z+h),(x0,y1,z),(x1,y1,z),(xm,y1,z+h)]
        mesh(v,[(0,1,2),(3,4,5),(0,1,4,3),(1,2,5,4),(0,2,5,3)],wall)
    if ax=='X':
        ym=(y0+y1)/2;s=h/((y1-y0)/2);m=mat(col,kind+'X' if kind in('tile','tin') else kind);a,b=x0-ov,x1+ov
        slab([(a,ym,z+h+t),(b,ym,z+h+t),(b,y1+ov,z-s*ov+t),(a,y1+ov,z-s*ov+t)][::-1],t,m)
        slab([(a,y0-ov,z-s*ov+t),(b,y0-ov,z-s*ov+t),(b,ym,z+h+t),(a,ym,z+h+t)],t,m)
        rod((a,ym,z+h+t),(b,ym,z+h+t),.035,mat(col))
    else:
        xm=(x0+x1)/2;s=h/((x1-x0)/2);m=mat(col,kind+'Y' if kind in('tile','tin') else kind);a,b=y0-ov,y1+ov
        slab([(xm,a,z+h+t),(x1+ov,a,z-s*ov+t),(x1+ov,b,z-s*ov+t),(xm,b,z+h+t)],t,m)
        slab([(x0-ov,a,z-s*ov+t),(xm,a,z+h+t),(xm,b,z+h+t),(x0-ov,b,z-s*ov+t)],t,m)
        rod((xm,a,z+h+t),(xm,b,z+h+t),.035,mat(col))
def hip(x0,y0,x1,y1,z,h,ov=.12,col=TC,kind='tile'):
    x0-=ov;y0-=ov;x1+=ov;y1+=ov;w,d=x1-x0,y1-y0;i=min(w,d)/2;xm,ym=(x0+x1)/2,(y0+y1)/2
    if w>=d:p,q=(x0+i,ym,z+h),(x1-i,ym,z+h)
    else:p,q=(xm,y0+i,z+h),(xm,y1-i,z+h)
    A,B,C,D=(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)
    mx=mat(col,kind+'X' if kind in('tile','tin') else kind);my=mat(col,kind+'Y' if kind in('tile','tin') else kind)
    def f(pts,m):
        v=[];[v.append(a) for a in pts if a not in v];slab(v,.04,m)
    if w>=d:f([A,B,q,p],mx);f([C,D,p,q],mx);f([B,C,q],my);f([D,A,p],my)
    else:f([B,C,q,p],my);f([D,A,p,q],my);f([A,B,p],mx);f([C,D,q],mx)
    for a,b in((A,p),(D,p if w>=d else q),(B,q if w>=d else p),(C,q),(p,q)):
        if a!=b:rod(a,b,.03,mat(col))
WHITE='#f6efdd';GL='#27445a'
def quadbox(face,c,u,z,w,h,t,m):
    if face=='X':return box(c,u-w/2,z,c+t,u+w/2,z+h,m)
    return box(u-w/2,c,z,u+w/2,c+t,z+h,m)
def win(face,c,u,z,w=.22,h=.32,sh='#2f7f7a',glass=GL):
    quadbox(face,c,u,z-.03,w+.07,h+.06,.02,mat(WHITE));quadbox(face,c,u,z,w,h,.028,mat(glass,rough=.15,amt=.05))
    quadbox(face,c,u,z,.02,h,.034,mat(WHITE));quadbox(face,c,u,z-.05,w+.12,.035,.06,mat(WHITE))
    if sh:
        for s in(-1,1):quadbox(face,c,u+s*(w/2+.075),z-.01,.1,h+.02,.04,mat(sh,'board'))
def door(face,c,u,w=.3,h=.55,col='#6b3a20',z=0):
    quadbox(face,c,u,z,w+.1,h+.06,.025,mat(WHITE));quadbox(face,c,u,z,w,h,.04,mat(col,'plank'+('Y' if face=='X' else 'X')))
def arch(face,c,u,w,h,z=0,col='#3a2a24'):
    quadbox(face,c,u,z,w,h-w/2,.02,mat(col))
    n=12;v=[]
    for i in range(n+1):
        a=math.pi*i/n;d=math.cos(a)*w/2;e=z+h-w/2+math.sin(a)*w/2
        v.append((c+.02,u+d,e) if face=='X' else (u+d,c+.02,e))
    mesh(v,[tuple(range(n+1)) if face=='X' else tuple(range(n+1))[::-1]],mat(col))
def awn(face,c,u,z,w,d,cols=('#d8463c',WHITE),n=6):
    for i in range(n):
        a=u-w/2+w*i/n;b=a+w/n;m=mat(cols[i%2])
        p=[(c,a,z),(c+d,a,z-d*.5),(c+d,b,z-d*.5),(c,b,z)] if face=='X' else [(a,c,z),(b,c,z),(b,c+d,z-d*.5),(a,c+d,z-d*.5)]
        slab(p,.02,m)
        q=[(c+d,a,z-d*.5),(c+d,b,z-d*.5),(c+d,b,z-d*.5-.07),(c+d,a,z-d*.5-.07)] if face=='X' else [(a,c+d,z-d*.5),(b,c+d,z-d*.5),(b,c+d,z-d*.5-.07),(a,c+d,z-d*.5-.07)]
        mesh(q,[(0,1,2,3)],m)
def yard(n,col='#b99a68',kind='plain',e=.06):box(-n/2+e,-n/2+e,-.03,n/2-e,n/2-e,.012,mat(col,kind,sc=4))
def shrub(x,y,r=.14,fl=None,seed=0,z=0):
    ball(x,y,z+r*.7,r,mat('#3f7a2c','leaf',amt=.4,sc=20),rough=.45,sub=2,seed=seed)
    if fl:
        R=random.Random(seed+int(x*50+y*20))
        for i in range(9):
            a=R.random()*6.28;b=R.random()*1.3;ball(x+math.cos(a)*math.cos(b)*r,y+math.sin(a)*math.cos(b)*r,z+r*.7+math.sin(b)*r,.028,mat(fl),sub=1)
def blade(p,dirn,L,w,droop,m,seg=6,rise=.5):
    """curved leaf ribbon"""
    p=Vector(p);d=Vector((math.cos(dirn),math.sin(dirn),0));s=Vector((-d.y,d.x,0));v=[];f=[]
    for i in range(seg+1):
        t=i/seg;c=p+d*(L*t*(1-.12*t))+Vector((0,0,L*(rise*t-droop*t*t)));ww=w*math.sin(math.pi*min(.97,t*.85+.12))
        v+=[tuple(c-s*ww-Vector((0,0,ww*.5))),tuple(c),tuple(c+s*ww-Vector((0,0,ww*.5)))]
        if i:b=3*i;f+=[(b-3,b-2,b+1,b),(b-2,b-1,b+2,b+1)]
    return mesh(v,f,m)
def palm(x,y,h=1.5,lean=.25,la=0,seed=0,n=11,s=1,nuts=True):
    R=random.Random(seed);tm=mat('#94785a','board',amt=.3);pts=[]
    for i in range(8):
        t=i/7;k=lean*t*t;pts.append((x+math.cos(la)*k,y+math.sin(la)*k,h*t))
    for i in range(7):rod(pts[i],pts[i+1],(.06-.004*i)*s,tm,8)
    top=pts[-1]
    for i in range(n):
        a=i*2*math.pi/n+R.random()*.3;m=mat(R.choice(['#4f8a2e','#5f9a35','#3f7a2b','#74a43c']),'leaf',amt=.3)
        blade(top,a,(.72+R.random()*.18)*s,.085*s,.75+R.random()*.35,m,rise=.42+R.random()*.35)
    if nuts:
        for i in range(4):ball(top[0]+.07*math.cos(i*1.7),top[1]+.07*math.sin(i*1.7),top[2]-.06,.045*s,mat('#7a5a2a'),sub=1)
def barrel(x,y,z=0,r=.09,h=.22):
    cyl(x,y,z,r*.88,h/2,mat('#8a5a30','plankX'),r);cyl(x,y,z+h/2,r,h/2,mat('#8a5a30','plankX'),r*.88);cyl(x,y,z+h*.3,r+.005,.02,mat('#444444'));cyl(x,y,z+h*.65,r+.005,.02,mat('#444444'))
def crate(x,y,z=0,s=.2,col='#b98a4e'):
    cbox(x,y,z,s,s,s*.85,mat(col,'plankX'));cbox(x,y,z+s*.85,s*1.05,s*1.05,.015,mat('#8f6535'))
def sack(x,y,z=0,r=.1):ball(x,y,z+r*.7,r,mat('#cdb98c'),sz=.75,sub=2,rough=.1)
def flag(x,y,z,h,cols=('#1f7f86','#f3c33c','#d8463c'),s=1):
    rod((x,y,z),(x,y,z+h),.015*s,mat('#e8e2d0'));ball(x,y,z+h,.03*s,mat('#e0b040'),sub=1)
    # flies toward +y -x (screen right)
    for i,c in enumerate(cols):
        v=[];f=[]
        for k in range(7):
            t=k/6*.42*s;w=math.sin(k*1.3)*.03*s
            for zz in(z+h-.03-.085*s*i,z+h-.03-.085*s*(i+1)):v.append((x-t*.7+w,y+t*.7+w,zz))
            if k:b=2*k;f.append((b-2,b-1,b+1,b))
        mesh(v,f,mat(c))
def smokestack(x,y,z,h,r=.13,col='#a8553a'):cyl(x,y,z,r,h,mat(col,'board'),r*.75);cyl(x,y,z+h,r*.95,.05,mat('#5a3a30'))
