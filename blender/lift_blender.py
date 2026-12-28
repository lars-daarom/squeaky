import bpy,bmesh,numpy as np,math,json
from mathutils import Vector,Matrix,Euler
from mathutils.bvhtree import BVHTree
rng=np.random.default_rng(3)
bpy.ops.wm.open_mainfile(filepath='/home/claude/bo/Bo.blend')
sc=bpy.context.scene
bo_objs=[o for o in sc.objects if o.name.startswith('Bo_')]
for o in list(sc.objects):
    if o.name=='Vloer' : pass
# kleur, metaal, ruwheid, gloed
M={'geel':((1,.48,.0),0,.30,0),'creme':((.98,.93,.84),0,.42,0),'teal':((.0,.17,.42),0,.40,0),'zink':((.60,.65,.67),1,.30,0),'staal':((.80,.82,.83),1,.16,0),'rubber':((.035,.037,.042),0,.80,0),
'koraal':((1,.18,.10),0,.45,0),'lamp':((1,.86,.58),0,.15,1),'oranje':((1,.36,.03),0,.2,.6),'rood':((.75,.03,.02),0,.25,.4),'hout':((.42,.22,.10),0,.7,0),'spons':((1,.74,.16),0,.95,0),'donker':((.02,.03,.035),0,.7,0),'muur':((.74,.50,.31),0,.85,0),'steen':((.42,.47,.47),0,.8,0),'baksteen':((.62,.27,.15),0,.85,0),'dak':((.80,.19,.10),0,.6,0),'wit':((.93,.89,.80),0,.5,0)}
mats={}
for k,(c,m,r,e) in M.items():
    q=bpy.data.materials.new('hw_'+k);q.use_nodes=True;b=q.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Metallic'].default_value=m;b.inputs['Roughness'].default_value=r
    if e:b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=e*2
    mats[k]=q
cur=[]
def reg(o,mat):
    o.data.materials.clear();o.data.materials.append(mats[mat]);cur.append(o);return o
def fin(o):
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
def rbox(c,d,bv,mat,rot=(0,0,0),seg=4):
    bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.scale=d;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    bv=min(bv,min(d)*.49);m=o.modifiers.new('b','BEVEL');m.width=bv;m.segments=seg;bpy.ops.object.modifier_apply(modifier='b')
    o.rotation_euler=rot;o.location=c;bpy.ops.object.transform_apply(location=True,rotation=True);return reg(o,mat)
def lathe(prof,mat,axis='z',c=(0,0,0),seg=40,sx=1,sy=1):
    V=[];F=[]
    for r,z in prof:
        for k in range(seg):
            a=2*math.pi*k/seg;V.append((r*math.cos(a)*sx,r*math.sin(a)*sy,z))
    for i in range(len(prof)-1):
        for k in range(seg):F.append((i*seg+k,i*seg+(k+1)%seg,(i+1)*seg+(k+1)%seg,(i+1)*seg+k))
    me=bpy.data.meshes.new('l');me.from_pydata(V,[],F);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    R={'z':Matrix(),'x':Matrix.Rotation(math.pi/2,4,'Y'),'y':Matrix.Rotation(math.pi/2,4,'X')}[axis]
    me.transform(Matrix.Translation(c)@R);o=bpy.data.objects.new('l',me);sc.collection.objects.link(o);return reg(o,mat)
def cyl(c,r,h,axis,mat,b=.02,seg=32):
    b=min(b,r*.45,h*.45);p=[(1e-4,-h/2)]+[(r-b+b*math.sin(t),-h/2+b-b*math.cos(t)) for t in np.linspace(0,math.pi/2,4)]+[(r-b+b*math.cos(t),h/2-b+b*math.sin(t)) for t in np.linspace(0,math.pi/2,4)]+[(1e-4,h/2)]
    return lathe(p,mat,axis,c,seg)
def torus(c,R,r,axis,mat,seg=48,sx=1,sy=1):
    return lathe([(R+r*math.cos(t),r*math.sin(t)) for t in np.linspace(0,2*math.pi,13)],mat,axis,c,seg,sx,sy)
def tube(pts,r,mat,seg=10):
    cu=bpy.data.curves.new('t','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=3;cu.resolution_u=6;cu.use_fill_caps=True
    s=cu.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
    for p,q in zip(s.bezier_points,pts):p.co=q;p.handle_left_type=p.handle_right_type='AUTO'
    o=bpy.data.objects.new('t',cu);sc.collection.objects.link(o);fin(o);bpy.ops.object.convert(target='MESH');return reg(bpy.context.object,mat)
def arc(c,r0,r1,w,a0,a1,mat,n=26):
    V=[];F=[]
    P=[(r0,-w/2),(r1-.03,-w/2),(r1,-w/2+.03),(r1,w/2-.03),(r1-.03,w/2),(r0,w/2)];m=len(P)
    for i in range(n+1):
        a=a0+(a1-a0)*i/n
        for r,y in P:V.append((c[0]+r*math.cos(a),c[1]+y,c[2]+r*math.sin(a)))
    for i in range(n):
        for k in range(m):F.append((i*m+k,i*m+(k+1)%m,(i+1)*m+(k+1)%m,(i+1)*m+k))
    F+= [tuple(range(m)),tuple(n*m+k for k in range(m))]
    me=bpy.data.meshes.new('a');me.from_pydata(V,[],F);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();o=bpy.data.objects.new('a',me);sc.collection.objects.link(o);return reg(o,mat)
def bolt(c,axis,mat='staal',r=.035):cyl(c,r,.035,axis,mat,.012,8)
parts={}
def part(name):
    global cur
    bpy.ops.object.select_all(action='DESELECT')
    for o in cur:o.select_set(True)
    bpy.context.view_layer.objects.active=cur[0]
    if len(cur)>1:bpy.ops.object.join()
    o=bpy.context.view_layer.objects.active;o.name='Lift_'+name;o.data.transform(o.matrix_world);o.matrix_world=Matrix()
    for p in o.data.polygons:p.use_smooth=True
    o.data.set_sharp_from_angle(angle=math.radians(38));parts[name]=o;cur=[]
# ---------- onderstel ----------
WX,WY,WR=1.30,.86,.52
rbox((0,0,.96),(4.0,1.56,.60),.24,'geel',seg=6)
rbox((1.62,0,1.02),(.92,1.62,.66),.29,'geel',seg=7)
rbox((-1.62,0,1.00),(.84,1.60,.56),.24,'geel',seg=6)
rbox((0,0,.64),(4.1,1.36,.26),.10,'teal')
for s in(1,-1):
    for x in(WX,-WX):
        arc((x,s*.86,WR),.64,.72,.50,math.radians(-4),math.radians(184),'creme');cyl((x,s*.70,WR+.02),.63,.16,'y','donker')
    rbox((0,s*.795,.93),(1.02,.05,.40),.09,'creme')
    # druppel als eigen merkteken
    lathe([(1e-4,-.155),(.06,-.145),(.10,-.105),(.115,-.06),(.10,-.005),(.065,.055),(.028,.115),(1e-4,.155)],'teal','z',(0,0,0),24,1,.25);cur[-1].data.transform(Matrix.Translation((-.24,s*.822,.92)))
    rbox((.22,s*.835,.98),(.34,.03,.045),.014,'teal');rbox((.22,s*.835,.87),(.24,.03,.045),.014,'teal')
    for x in(-.44,.44):
        for z in(.80,1.06):bolt((x,s*.825,z),'y')
    tube([(-.62,s*.86,.60),(0,s*.93,.57),(.62,s*.86,.60)],.04,'zink')
    # gezicht: koplampen
    cyl((2.05,s*.47,1.05),.225,.16,'x','zink',.04);lathe([(.172,0),(.165,.03),(.12,.062),(.06,.078),(1e-4,.082)],'lamp','x',(2.13,s*.47,1.05),32);torus((2.135,s*.47,1.05),.185,.022,'x','staal')
    cyl((-2.04,s*.55,1.02),.085,.06,'x','rood',.02)
    rbox((2.02,s*.47,1.305),(.22,.40,.055),.025,'geel',(0,.18,-s*.0))
tube([(2.13,-.20,.90),(2.165,-.10,.845),(2.17,0,.83),(2.165,.10,.845),(2.13,.20,.90)],.026,'teal')
tube([(1.98,-.80,.60),(2.20,-.58,.58),(2.25,0,.58),(2.20,.58,.58),(1.98,.80,.60)],.085,'zink')
tube([(-1.96,-.76,.60),(-2.15,-.52,.58),(-2.18,0,.58),(-2.15,.52,.58),(-1.96,.76,.60)],.07,'zink')
rbox((.72,0,1.285),(2.0,1.26,.07),.03,'teal')
for i in range(9):rbox((-.12+i*.21,0,1.325),(.05,1.10,.03),.012,'zink')
for s in(1,-1):rbox((.72,s*.40,1.36),(1.3,.16,.09),.04,'rubber')
# draaikrans en steunen
cyl((-1.42,0,1.36),.60,.20,'z','teal',.05,48);cyl((-1.42,0,1.47),.48,.08,'z','zink',.02,48)
for k in range(12):
    a=k*math.pi/6;bolt((-1.42+.54*math.cos(a),.54*math.sin(a),1.47),'z')
for s in(1,-1):
    rbox((-1.42,s*.27,1.66),(.62,.09,.44),.045,'teal');cyl((-1.42,s*.27,1.80),.25,.09,'y','teal',.03)
cyl((-1.42,0,1.80),.10,.72,'y','staal',.03);bolt((-1.42,-.37,1.80),'y',r=.05)
for s in(1,-1):rbox((-.72,s*.13,1.44),(.20,.06,.24),.03,'teal')
cyl((-.72,0,1.46),.05,.36,'y','staal')
# slang op haspel, zwaailicht, borstel
for i in range(3):torus((-.36,.50+i*.0,1.0),.0001,.0001,'y','koraal',8)
for y in(-.62,-.55,-.48):torus((-.98,y,1.52),.20,.042,'y','koraal')
cyl((-.98,-.55,1.52),.15,.26,'y','zink');
for y in(-.70,-.40):cyl((-.98,y,1.52),.27,.03,'y','teal',.01)
tube([(-.98,-.55,1.30),(-.80,-.62,1.28),(-.62,-.72,1.16),(-.60,-.80,1.0)],.035,'koraal')
cyl((-1.92,.50,1.32),.12,.08,'z','teal');lathe([(.095,0),(.10,.07),(.085,.14),(.05,.175),(1e-4,.185)],'oranje','z',(-1.92,.50,1.35),24)
rbox((-1.92,-.45,1.33),(.20,.34,.16),.05,'spons')
part('onderstel')
# ---------- wiel ----------
lathe([(.30,-.19),(.40,-.215),(.47,-.20),(.505,-.15),(.515,-.06),(.515,.06),(.505,.15),(.47,.20),(.40,.215),(.30,.19)],'rubber','y',seg=56)
for k in range(20):
    a=2*math.pi*k/20
    for s in(1,-1):rbox((.512*math.cos(a+s*.07),s*.085,.512*math.sin(a+s*.07)),(.05,.17,.075),.016,'rubber',(0,-(a+s*.07),s*.25),2)
for s in(1,-1):
    lathe([(.32,.0),(.31,.035),(.27,.04),(.24,.012),(.13,.02),(.12,.07),(.09,.095),(1e-4,.10)] if s>0 else [(.32,.0),(.31,-.035),(.27,-.04),(.24,-.012),(.13,-.02),(.12,-.07),(.09,-.095),(1e-4,-.10)],'creme','y',(0,-s*.17,0),40)
    for k in range(5):bolt((.185*math.cos(k*1.2566),-s*.20,.185*math.sin(k*1.2566)),'y',r=.03)
cyl((0,0,0),.31,.36,'y','creme')
part('wiel')
# ---------- armen ----------
L=2.35
rbox((L/2-.05,0,0),(L-.30,.30,.32),.075,'geel');cyl((0,0,0),.22,.34,'y','geel',.04)
for s in(1,-1):
    rbox((L-.18,s*.165,0),(.62,.07,.30),.03,'geel');cyl((L,s*.165,0),.20,.07,'y','geel',.025)
    cyl((1.42,s*.155,0),.075,.02,'y','teal');cyl((1.66,s*.155,0),.055,.02,'y','teal')
cyl((L,0,0),.085,.50,'y','staal');bolt((L,-.255,0),'y',r=.05)
rbox((.98,0,-.20),(.26,.12,.16),.04,'teal');cyl((.98,0,-.24),.045,.22,'y','staal')
rbox((1.34,0,.20),(.24,.12,.14),.04,'teal');cyl((1.34,0,.24),.04,.20,'y','staal')
tube([(.10,.10,.20),(.7,.10,.195),(1.4,.12,.19),(1.9,.12,.20)],.028,'koraal')
for x in(.5,1.1,1.7):rbox((x,.10,.175),(.05,.10,.09),.015,'zink')
part('arm1')
rbox((L/2,0,0),(L-.26,.22,.26),.06,'creme');cyl((0,0,0),.19,.24,'y','creme',.04);cyl((L,0,0),.17,.24,'y','creme',.04)
for s in(1,-1):
    for x in(.62,.95,1.28,1.60):cyl((x,s*.111,0),.062,.015,'y','teal')
cyl((L,0,0),.075,.52,'y','staal')
rbox((.62,0,.17),(.22,.10,.14),.035,'teal');cyl((.62,0,.21),.04,.20,'y','staal')
tube([(.05,.07,-.15),(.7,.07,-.155),(1.5,.07,-.155),(2.0,.07,-.15)],.026,'koraal')
part('arm2')
cyl((.40,0,0),.085,.72,'x','teal',.02);cyl((0,0,0),.085,.15,'y','teal',.02);cyl((.77,0,0),.10,.07,'x','zink',.02)
part('cilinder')
cyl((-.42,0,0),.048,.84,'x','staal',.01);cyl((0,0,0),.08,.14,'y','zink',.02)
part('zuiger')
# ---------- wasteil ----------
def z2(z):return 1.10+.15*(z/.80)
pr=[(1e-4,.03),(1.02,.03),(1.08,.05)]
for z in np.linspace(.10,.76,34):
    rib=.026*sum(math.exp(-((z-q)/.022)**2) for q in(.22,.30,.56,.64));pr.append((z2(z)+rib,z))
out=[(r,z) for r,z in pr];inn=[(z2(z)-.035,z) for z in np.linspace(.76,.09,8)]+[(1.0,.065),(1e-4,.065)]
lathe(out+inn,'zink','z',seg=88,sy=.95)
torus((0,0,.78),1.255,.058,'z','geel',88,1,.952)
lathe([(1.12,.0),(1.16,.02),(1.17,.06),(1.14,.10),(1.10,.10)],'teal','z',(0,0,-.02),88,1,.95)
rbox((0,0,-.03),(1.9,.34,.10),.04,'teal');rbox((0,0,-.03),(.34,1.8,.10),.04,'teal')
rbox((-1.24,0,.30),(.18,.62,.54),.07,'teal')
for s in(1,-1):rbox((-1.41,s*.19,.30),(.28,.08,.30),.035,'teal');cyl((-1.46,s*.19,.30),.16,.08,'y','teal',.025)
for y in(-.25,.25):
    for z in(.12,.48):bolt((-1.33,y,z),'x')
for a in(-.55,.9+math.pi/2,):
    c=(1.23*math.cos(a),1.17*math.sin(a));t=(-math.sin(a),math.cos(a));o=(math.cos(a)*.12,math.sin(a)*.12)
    tube([(c[0]+t[0]*.20,c[1]+t[1]*.20,.44),(c[0]+t[0]*.18+o[0],c[1]+t[1]*.18+o[1],.43),(c[0]-t[0]*.18+o[0],c[1]-t[1]*.18+o[1],.43),(c[0]-t[0]*.20,c[1]-t[1]*.20,.44)],.03,'staal')
# plaatje met druppel, haak
rbox((.15,-1.185,.43),(.46,.05,.30),.05,'geel');lathe([(1e-4,-.10),(.045,-.093),(.07,-.06),(.074,-.03),(.06,.01),(.038,.045),(.016,.08),(1e-4,.105)],'teal','z',(0,0,0),20,1,.3);cur[-1].data.transform(Matrix.Translation((.15,-1.215,.42)))
tube([(-.62,-1.06,.80),(-.62,-1.20,.83),(-.62,-1.31,.77),(-.62,-1.33,.70),(-.62,-1.27,.67)],.024,'staal')
part('teil')
# ---------- hangende emmer ----------
lathe([(1e-4,-.62),(.145,-.62),(.155,-.60),(.185,-.36),(.20,-.345),(.20,-.325),(.182,-.33),(.145,-.585),(1e-4,-.59)],'koraal','z',seg=36)
tube([(-.19,0,-.35),(-.17,0,-.17),(-.06,0,-.03),(0,0,0),(.06,0,-.03),(.17,0,-.17),(.19,0,-.35)],.013,'staal')
rbox((.03,0,-.33),(.22,.16,.14),.045,'spons',(.2,.3,.4))
part('emmertje')
# ---------- export ----------
buf=bytearray();man={}
def put(n,x):
    while len(buf)%4:buf.append(0)
    man[n]=[len(buf),x.size,x.dtype.name];buf.extend(x.tobytes())
keys=dict(onderstel='ch',wiel='wh',arm1='a1',arm2='a2',cilinder='cy',zuiger='ro',teil='tb',emmertje='pl');tot=0
for nm,o in parts.items():
    me=o.data;me.calc_loop_triangles();nl=len(me.loops);co=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3)
    vi=np.empty(nl,np.int32);me.loops.foreach_get('vertex_index',vi);cn=np.empty(nl*3,np.float32);me.corner_normals.foreach_get('vector',cn);cn=cn.reshape(-1,3)
    lt=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('loops',lt);mi=np.empty(nl,np.int32)
    for p in me.polygons:mi[p.loop_start:p.loop_start+p.loop_total]=p.material_index
    key=np.c_[vi,np.round(cn*60).astype(int),mi];u,idx,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);inv=inv.ravel()
    P=co[vi[idx]];N=cn[idx];mm=mi[idx];tri=inv[lt].reshape(-1,3)
    bvh=BVHTree.FromPolygons(co.tolist(),vi[lt].reshape(-1,3).tolist());ds=rng.normal(size=(26,3));ds/=np.linalg.norm(ds,axis=1)[:,None];ao=np.ones(len(P));cache={}
    for i in range(len(P)):
        k=(int(vi[idx[i]]),*np.round(N[i]*3).astype(int))
        if k in cache:ao[i]=cache[k];continue
        h=0;og=Vector(P[i]+N[i]*.012)
        for q in ds:
            v=Vector(q+N[i]*1.03).normalized();r=bvh.ray_cast(og,v,.6)
            if r[0] is not None:h+=1-r[3]/.6*.7
        ao[i]=cache[k]=1-h/26
    names=[m.name[3:] for m in me.materials];col=np.array([M[names[j]][0] for j in range(len(names))]);pr_=np.array([M[names[j]][1:] for j in range(len(names))],float)
    # zachte randen lichter: ongeveer slijtage langs open randen
    k=keys[nm];y=lambda A:np.c_[A[:,0],A[:,2],-A[:,1]]
    put(k+'P',np.round(y(P)/(12 if k=='fa' else 3)*32767).astype(np.int16));put(k+'N',np.round(y(N)*127).astype(np.int8));put(k+'C',np.round(col[mm]**(1/2.2)*255).astype(np.uint8));put(k+'M',np.round(np.c_[pr_[mm],ao]*255).astype(np.uint8));put(k+'T',tri.astype(np.uint16) if len(P)<65536 else tri.astype(np.uint32));tot+=len(tri);print(nm,len(P),len(tri))
json.dump(man,open('lift.json','w'));open('lift.bin','wb').write(buf);print('totaal',tot,len(buf))
# ---------- opstelling in het .blend-bestand ----------
H=3.2;P0=Vector((-1.42,0,1.80));Ax=Vector((.75-1.46,0,H+.30));d=Ax-P0;l=d.length;u=d/l;h=math.sqrt(max(0,L*L-l*l/4));n=Vector((-u.z,0,u.x));E=P0+d/2+n*h
ang=lambda v:math.atan2(v.z,v.x)
parts['arm1'].location=P0;parts['arm1'].rotation_euler=(0,-ang(E-P0),0);parts['arm2'].location=E;parts['arm2'].rotation_euler=(0,-ang(Ax-E),0);parts['teil'].location=(.75,0,H)
w=parts['wiel']
for i,(x,y) in enumerate(((WX,-WY),(WX,WY),(-WX,-WY),(-WX,WY))):
    o=w if i==0 else w.copy();o.location=(x,y,WR)
    if i:sc.collection.objects.link(o)
def loc(o,v):return o.matrix_basis@Vector(v)
bpy.context.view_layer.update()
def pist(a,b,first):
    c,z=(parts['cilinder'],parts['zuiger']) if first else (parts['cilinder'].copy(),parts['zuiger'].copy())
    if not first:sc.collection.objects.link(c);sc.collection.objects.link(z)
    c.location=a;z.location=b;c.rotation_euler=z.rotation_euler=(0,-ang(b-a),0)
pist(Vector((-.72,0,1.46)),parts['arm1'].matrix_world@Vector((.98,0,-.24)),True);pist(parts['arm1'].matrix_world@Vector((1.34,0,.24)),parts['arm2'].matrix_world@Vector((.62,0,.21)),False)
parts['emmertje'].location=(.75-.62,-1.31,H+.68)
e=bpy.data.objects.new('Bo_in_teil',None);sc.collection.objects.link(e)
for o in bo_objs:
    if o.parent is None:o.parent=e
for o in sc.objects:
    if o.name.startswith('Bo_iris') and o.parent is None:o.parent=e
e.location=(.75,0,H+.07);e.rotation_euler=(0,0,1.05)
cam=sc.camera;cam.location=(3.2,-17,4.6);cam.rotation_euler=(Vector((.4,0,3.0))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.lens=62
for o in sc.objects:
    if o.type=='LIGHT':o.location*=2.0;o.data.energy*=4.5
import sys
cam.location=(4.6,-19,5.2);cam.rotation_euler=(Vector((3.6,0,4.3))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.lens=44
sc.render.resolution_x=760;sc.render.resolution_y=760;sc.cycles.samples=24;sc.render.filepath='/home/claude/bo/lift.png'
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/bo/uit/Hoogwerker.blend',compress=True)
'x' in sys.argv or bpy.ops.render.render(write_still=True)
