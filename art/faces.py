import lib,builds,math
from lib import *
setup(48);lib.PPU=430
for k,(skin,sh,lg,hat,ex) in builds.P.items():
    if k=='hauler':continue
    reset();stage(1,False);builds.person(k,0);s=.72 if ex==2 else 1
    d=mat('#1a1210',rough=.3)
    a=math.radians(20)
    for t in(-1,1):
        an=a+t*.36;ball(.064*s*math.cos(an),.064*s*math.sin(an),.482*s,.0095*s,d,sub=2)
    if k in('gent','farmer','soldier'):
        for t in(-1,1):ball(.068*s*math.cos(a+t*.17),.068*s*math.sin(a+t*.17),.452*s,.016*s,mat('#2a1a14'),sz=.45,sub=2)
    else:ball(.066*s*math.cos(a),.066*s*math.sin(a),.447*s,.014*s,mat('#7a2f28' if k!='woman' else '#c02f38'),sz=.4,sub=2)
    ball(.071*s*math.cos(a),.071*s*math.sin(a),.467*s,.011*s,mat(skin,amt=.05),sub=2)
    c=bpy.data.cameras.new('c');c.type='ORTHO';o=bpy.data.objects.new('c',c);S.collection.objects.link(o);c.ortho_scale=.40*s
    v=Vector((math.cos(math.radians(38)),math.sin(math.radians(38)),.02));o.location=v*10+Vector((0,0,.435*s));o.rotation_euler=v.to_track_quat('Z','Y').to_euler()
    S.camera=o;S.render.resolution_x=148;S.render.resolution_y=176;S.render.filepath='out/f_%s.png'%k;bpy.ops.render.render(write_still=True)
