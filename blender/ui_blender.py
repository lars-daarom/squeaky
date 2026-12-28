import bpy,math,sys,numpy as np
from mathutils import Vector,Matrix,Euler
what=sys.argv[1]
bpy.ops.wm.open_mainfile(filepath='/home/claude/bo/Bo.blend') if what=='logo' else bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
if what=='logo':
    for o in list(sc.objects):
        if o.type in('LIGHT','CAMERA') or o.name=='Vloer':bpy.data.objects.remove(o)
def mat(n,c,r=.3,m=0,tr=0,ior=1.45,coat=0,em=0):
    q=bpy.data.materials.new(n);q.use_nodes=True;b=q.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m;b.inputs['Transmission Weight'].default_value=tr;b.inputs['IOR'].default_value=ior;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.05
    if em:b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=em
    return q
Y=mat('geel',(.98,.46,.02),.28,coat=.8);TL=mat('teal',(.012,.10,.125),.38,coat=.4);TL2=mat('teal2',(.03,.20,.24),.35,coat=.5);ZN=mat('zink',(.62,.67,.70),.25,1);ST=mat('staal',(.8,.82,.84),.14,1);KO=mat('koraal',(.95,.17,.09),.35,coat=.7);WI=mat('wit',(.93,.88,.78),.35,coat=.5);RU=mat('rub',(.02,.022,.026),.5);WA=mat('water',(.75,.95,1),.02,tr=1,ior=1.33);GEM=mat('gem',(.42,.88,1),.0,tr=1,ior=1.9);GR=mat('groen',(.18,.55,.14),.35,coat=.6)
w=bpy.data.worlds.new('u');sc.world=w;w.use_nodes=True;nt=w.node_tree;bg=nt.nodes['Background'];g=nt.nodes.new('ShaderNodeTexGradient');tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');cr=nt.nodes.new('ShaderNodeValToRGB')
mp.inputs['Rotation'].default_value=(0,math.radians(90),0);nt.links.new(tc.outputs['Generated'],mp.inputs['Vector']);nt.links.new(mp.outputs[0],g.inputs[0]);nt.links.new(g.outputs[0],cr.inputs[0]);nt.links.new(cr.outputs[0],bg.inputs[0]);cr.color_ramp.elements[0].color=(.25,.22,.2,1);cr.color_ramp.elements[1].color=(.75,.9,1,1);bg.inputs[1].default_value=.75
def light(loc,e,s,c=(1,1,1),to=(0,0,0)):
    l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=s;l.color=c;o=bpy.data.objects.new('l',l);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);return o
def add(me,name,m,smooth=True):
    o=bpy.data.objects.new(name,me);sc.collection.objects.link(o);me.materials.append(m)
    if smooth:
        for p in me.polygons:p.use_smooth=True
        me.set_sharp_from_angle(angle=math.radians(40))
    return o
def rbox(c,d,bv,m,seg=6,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.scale=d;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);b=o.modifiers.new('b','BEVEL');b.width=min(bv,min(d)*.49);b.segments=seg;o.rotation_euler=rot;o.location=c;o.data.materials.append(m)
    for p in o.data.polygons:p.use_smooth=True
    return o
def lathe(prof,m,axis='y',c=(0,0,0),seg=96):
    V=[];F=[]
    for r,z in prof:
        for k in range(seg):a=2*math.pi*k/seg;V.append((r*math.cos(a),r*math.sin(a),z))
    for i in range(len(prof)-1):
        for k in range(seg):F.append((i*seg+k,i*seg+(k+1)%seg,(i+1)*seg+(k+1)%seg,(i+1)*seg+k))
    me=bpy.data.meshes.new('l');me.from_pydata(V,[],F);R={'y':Matrix.Rotation(math.pi/2,4,'X'),'z':Matrix(),'x':Matrix.Rotation(math.pi/2,4,'Y')}[axis];me.transform(Matrix.Translation(c)@R);me.validate();return add(me,'l',m)
def sph(c,r,m,s=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,location=c);o=bpy.context.object;o.scale=[r*x for x in s];o.data.materials.append(m)
    for p in o.data.polygons:p.use_smooth=True
    return o
def curve(pts,r,m,closed=False,res=16):
    cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=6;cu.resolution_u=res;cu.use_fill_caps=True;s=cu.splines.new('POLY');s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts):p.co=(*q,1)
    s.use_cyclic_u=closed;cu.materials.append(m);o=bpy.data.objects.new('c',cu);sc.collection.objects.link(o);return o
    
from shapely.geometry import Polygon
from shapely.ops import unary_union
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
def vlak(g,m,loc,rot,ex,bv):
    cu=bpy.data.curves.new('t','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=ex;cu.bevel_depth=bv;cu.bevel_resolution=6
    for P in (g.geoms if hasattr(g,'geoms') else [g]):
        for R_ in [P.exterior,*P.interiors]:
            c=list(R_.coords)[:-1];p=cu.splines.new('POLY');p.points.add(len(c)-1);p.use_cyclic_u=True
            for q,(x,y) in zip(p.points,c):q.co=(x,y,0,1)
    cu.materials.append(m);o=bpy.data.objects.new('t',cu);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(math.pi/2,-rot,0);return o
_F=[None]
def glyph(ch,size,buf=0):
    if _F[0] is None:
        f=TTFont('/home/claude/bo/font/fonts/variable/AlloVariable.ttf');_F[0]=instantiateVariableFont(f,{a.axisTag:(a.maxValue if a.axisTag=='wght' else a.defaultValue) for a in f['fvar'].axes})
    f=_F[0];gs=f.getGlyphSet();n=f.getBestCmap()[ord(ch)];pen=DecomposingRecordingPen(gs);gs[n].draw(pen);k=size/f['head'].unitsPerEm;C=[];cur=[]
    for op,a in pen.value:
        if op=='moveTo':cur=[a[0]]
        elif op=='lineTo':cur.append(a[0])
        elif op=='qCurveTo':
            pts=list(a);p0=cur[-1]
            for i_ in range(len(pts)-1):
                c=pts[i_];e=pts[i_+1] if i_==len(pts)-2 else ((pts[i_][0]+pts[i_+1][0])/2,(pts[i_][1]+pts[i_+1][1])/2)
                for t in np.linspace(.1,1,10):cur.append(((1-t)**2*p0[0]+2*t*(1-t)*c[0]+t*t*e[0],(1-t)**2*p0[1]+2*t*(1-t)*c[1]+t*t*e[1]))
                p0=e
        elif op=='curveTo':
            p0=cur[-1];b,c,e=a
            for t in np.linspace(.08,1,12):cur.append(tuple((1-t)**3*p0[d]+3*t*(1-t)**2*b[d]+3*t*t*(1-t)*c[d]+t**3*e[d] for d in(0,1)))
        elif op in('closePath','endPath'):C.append([(x*k,y*k) for x,y in cur])
    P=[Polygon(c).buffer(0) for c in C if len(c)>3];P.sort(key=lambda q:-q.area);g=P[0]
    for q in P[1:]:g=g.difference(q) if g.contains(q.representative_point()) else g.union(q)
    e=.035*size;g=g.buffer(e).buffer(-2*e).buffer(e);g=g.buffer(buf,resolution=24) if buf else g
    return g.simplify(.002)
def rrect(w_,h_,rr,m,y,d,bv=.09):
    g=Polygon([(-w_/2+rr,-h_/2+rr),(w_/2-rr,-h_/2+rr),(w_/2-rr,h_/2-rr),(-w_/2+rr,h_/2-rr)]).buffer(rr-bv,resolution=24) if w_>2*rr+.001 and h_>2*rr+.001 else __import__('shapely').geometry.LineString([(-w_/2+rr,0),(w_/2-rr,0)] if w_>h_ else [(0,-h_/2+rr),(0,h_/2-rr)]).buffer(rr-bv,resolution=32)
    return vlak(g,m,(0,y,0),0,d/2-bv,bv)
import glob
FONT=[p for p in glob.glob('/home/claude/bo/font/fonts/**/*.ttf',recursive=True)+glob.glob('/home/claude/bo/font/fonts/**/*.otf',recursive=True) if 'Black.' in p]
FONT=FONT[0] if FONT else '/home/claude/bo/font/fonts/variable/AlloVariable.ttf'
cm=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cm);sc.collection.objects.link(cam);sc.camera=cam;cm.type='ORTHO'
R=sc.render;R.engine='CYCLES';sc.cycles.use_denoising=True;R.film_transparent=True;sc.view_settings.view_transform='Standard';R.image_settings.color_mode='RGBA'
def shot(name,x,z,sw,rw,rh,spp=48,pitch=0,look=0):
    cam.location=(x,-14,z);cam.rotation_euler=(math.pi/2,0,0)
    if pitch:cam.location=(x,-14*math.cos(pitch),z+14*math.sin(pitch));cam.rotation_euler=(math.pi/2-pitch,0,0)
    cm.ortho_scale=sw*(1 if rw>=rh else rh/rw) if False else (sw if rw>=rh else sw*rh/rw);R.resolution_x=rw;R.resolution_y=rh;sc.cycles.samples=spp;R.filepath=f'/home/claude/bo/ui/{name}.png';bpy.ops.render.render(write_still=True)
def wis():
    for o in list(sc.objects):
        if o.type in('MESH','CURVE','FONT'):bpy.data.objects.remove(o)
if what=='logo':
    light((-4,-7,7),620,2.5,(1,.95,.86));light((6,-4,4),240,2,(.8,.92,1));light((0,6,6),380,3,(1,.86,.7))
    word='Squeaky';x=0;tilt=[-.07,.05,-.04,.06,-.05,.05,.09];dz=[.05,-.06,.10,-.05,.08,-.04,.06];S=[2.05,1.72,1.72,1.72,1.72,1.72,1.76]
    for i,ch in enumerate(word):
        g=glyph(ch,S[i]);a,_,b,_=g.bounds;L=(x-a,-1.6,dz[i]);vlak(g.buffer(-.045),Y,L,tilt[i],.12,.055)
        vlak(glyph(ch,S[i],.075).buffer(-.04),WI,(L[0],-1.40,L[2]),tilt[i],.09,.045);vlak(glyph(ch,S[i],.155).buffer(-.05),TL,(L[0]+.02,-1.12,L[2]-.05),tilt[i],.18,.055);x+=b-a+.06
    W=x;cx=W/2;sc.objects
    rbox((cx+.05,-1.75,-.60),(W*.80,.18,.17),.07,Y);rbox((cx+.05,-1.75,-.76),(W*.83,.05,.17),.018,RU);rbox((cx+.05,-1.62,-.52),(.62,.22,.26),.09,TL)
    q=np.random.default_rng(3)
    for k in range(34):
        a=q.random();sph((cx+(a-.5)*W*.96,-1.88-q.random()*.04,-.25+q.random()*1.4),.025+.055*q.random()**2,WA,(1,.5,1.15))
    for o in list(sc.objects):
        if o.name.startswith('Bo_iris'):bpy.data.objects.remove(o)
    IR=mat('iris',(.36,.13,.02),.08,coat=1);PU=mat('pup',(.004,.004,.006),.05,coat=1);GL=mat('gl',(1,1,1),.2,em=1.6)
    for sx in(1,-1):
        def kap(rad,hk,m,dx=0,dzz=0):
            pf=[(rad*math.sin(t),-rad*math.cos(t)) for t in np.linspace(1e-3,hk,26)];o=lathe(pf,m,'z',(0,0,0),80);o.name='Bo_iris';o.rotation_euler=(math.radians(-90+dzz),0,math.radians(dx));o.location=(sx*.262,-.475,1.44)
        d=-sx*7;kap(.2645,.80,IR,d,4);kap(.267,.60,PU,d,4);kap(.270,.17,GL,d-16,24);kap(.270,.08,GL,d+17,-13)
    bo=bpy.data.objects.new('B',None);sc.collection.objects.link(bo)
    for o in sc.objects:
        if o.name.startswith('Bo_') and o.parent is None:o.parent=bo
    hm=bpy.data.materials['vacht'].node_tree;hb=[n for n in hm.nodes if n.type=='BSDF_HAIR_PRINCIPLED'][0];an=[n for n in hm.nodes if n.type=='ATTRIBUTE'][0];hs=hm.nodes.new('ShaderNodeHueSaturation');hs.inputs['Saturation'].default_value=1.08;hm.links.new(an.outputs['Color'],hs.inputs['Color']);hm.links.new(hs.outputs[0],hb.inputs['Color']);hb.inputs['Roughness'].default_value=.55;hb.inputs['Coat'].default_value=0 if 'Coat' in hb.inputs else 0
    bo.location=(cx,.95,.20);bo.scale=(1.12,)*3
    light((cx,-9,2.5),300,3);shot('logo',cx,.86,W+.55,1100,720,64)
    print('W',W)
else:
    light((-5,-8,8),700,3,(1,.96,.9));light((7,-5,3),260,2.5,(.82,.93,1));light((0,5,7),300,4)
if what=='gem':
    # briljant: tafel, kroon, gordel, paviljoen
    n=8;V=[];F=[]
    def ring(r,z,o,k):return [(r*math.cos(2*math.pi*(i+o)/k),r*math.sin(2*math.pi*(i+o)/k),z) for i in range(k)]
    T=ring(.56,.34,.0,8);M=ring(.80,.22,.5,8);G=ring(1.,.02,0,16);G2=ring(1.,-.05,0,16);P=ring(.52,-.50,.5,8);V=T+M+G+G2+P+[(0,0,-.98)]
    t=lambda i:i%8;m_=lambda i:8+i%8;g_=lambda i:16+i%16;h=lambda i:32+i%16;p=lambda i:48+i%8;F=[tuple(range(8))]
    for i in range(8):
        F+=[(t(i),m_(i),t(i+1)),(t(i),g_(2*i),m_(i)),(t(i),m_(i-1),g_(2*i)),(m_(i),g_(2*i),g_(2*i+1)),(m_(i),g_(2*i+1),g_(2*i+2)),(h(2*i),p(i),h(2*i+1)),(h(2*i+1),p(i),h(2*i+2)),(h(2*i),p(i-1),p(i)),(p(i),p(i-1),56)]
    for i in range(16):F.append((g_(i),h(i),h(i+1),g_(i+1)))
    me=bpy.data.meshes.new('d');me.from_pydata(V,[],F);import bmesh;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();d=add(me,'Diamant',GEM,False)
    b=d.modifiers.new('b','BEVEL');b.width=.012;b.segments=2
    sc.cycles.max_bounces=16;sc.cycles.transmission_bounces=14
    for k,(x,z,e) in enumerate(((-2.5,2.5,300),(2.8,.8,240),(.2,-2.8,150),(-2.8,-1.2,120))):light((x,-3.2,z),e,.7,((1,1,1),(.6,.9,1),(1,.8,.7),(.5,.8,1))[k])
    cr.color_ramp.elements[0].color=(.10,.55,.80,1);cr.color_ramp.elements[1].color=(.80,1,1,1);bg.inputs[1].default_value=1.5;sc.view_settings.exposure=.35
    for k in range(12):
        d.rotation_euler=(.30,0,k*math.pi/4/12);shot('gem%02d'%k,0,-.24,2.2,168,168,96)
    bpy.ops.wm.save_as_mainfile(filepath='/home/claude/bo/uit/Diamant.blend',compress=True)
if what=='knop':
    # grote spuitknop
    lathe([(1e-4,.28),(1.0,.28),(1.12,.24),(1.18,.12),(1.18,0),(1.02,0),(1.0,.1),(1e-4,.1)][::-1],ZN);lathe([(1e-4,.52),(.35,.51),(.66,.46),(.86,.37),(.95,.26),(.97,.1)][::-1],KO)
    for k in range(8):
        a=k*math.pi/4+.39;lathe([(1e-4,.05),(.04,.045),(.055,.02),(.055,0)][::-1],ST,'y',(1.09*math.cos(a),-.26,1.09*math.sin(a)),20)
    N=72;pr=[(.50*math.sin(a)*math.sin(a/2)**1.35,.08+.50*math.cos(a)) for a in np.linspace(0,2*math.pi,N,endpoint=False)]
    cu=bpy.data.curves.new('d','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=.05;cu.bevel_depth=.045;cu.bevel_resolution=5;s=cu.splines.new('POLY');s.points.add(N-1);s.use_cyclic_u=True
    for q,(x,z) in zip(s.points,pr):q.co=(x,z,0,1)
    cu.materials.append(WI);o=bpy.data.objects.new('d',cu);sc.collection.objects.link(o);o.rotation_euler=(math.pi/2,0,0);o.location=(0,-.50,0)
    shot('spuit',0,0,2.44,360,360,64)
    wis()
    # hendelknop en rail
    lathe([(1e-4,.42),(.5,.41),(.78,.35),(.93,.22),(.97,.05),(.97,0)][::-1],Y);lathe([(.60,.36),(.66,.42),(.72,.36)],ZN)
    for s in(1,-1):
        cu=curve([(-.24,-.47,s*.16),(0,-.48,s*.40),(.24,-.47,s*.16)],.065,TL)
    shot('hendel',0,0,2.05,220,220,64);wis()
    rrect(1.0,5.2,.5,ZN,0,.3,.08);rrect(.80,5.0,.40,TL,-.10,.2,.04);rbox((0,-.17,0),(.16,.12,4.1),.06,RU,6)
    for k in range(9):rbox((.25,-.20,-1.8+k*.45),(.12 if k%2 else .20,.03,.035),.012,WI,3)
    for z in(2.28,-2.28):lathe([(1e-4,.05),(.06,.045),(.08,.02),(.08,0)][::-1],ST,'y',(0,-.2,z),20)
    shot('rail',0,0,1.12,152,740,48);wis()
    # ronde knoppen
    def rond(name,m,f):
        lathe([(1e-4,.30),(.7,.29),(.88,.22),(.96,.08),(.96,0)][::-1],m);lathe([(.98,0),(1.08,.02),(1.10,.10),(1.04,.17),(.94,.17),(.93,.05)],ZN);f();shot(name,0,0,2.26,200,200,56);wis()
    bar=lambda x,z,w,h,r=0:rbox((x,-.33,z),(w,.12,h),.055,WI,5,(0,r,0))
    def tri(x,sx=1,m=WI,s=1):
        cu=bpy.data.curves.new('d','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=.05;cu.bevel_depth=.05;cu.bevel_resolution=5;p=cu.splines.new('POLY');p.points.add(2);p.use_cyclic_u=True
        for q,(a,b) in zip(p.points,((-.26,-.36),(.38,0),(-.26,.36))):q.co=(a*s,b*s,0,1)
        cu.materials.append(m);o=bpy.data.objects.new('d',cu);sc.collection.objects.link(o);o.rotation_euler=(math.pi/2,0,0 if sx>0 else math.pi);o.location=(x,-.34,0)
    rond('pauze',TL2,lambda:(bar(-.20,0,.20,.72),bar(.20,0,.20,.72)))
    rond('speel',TL2,lambda:tri(0))
    def opn():
        A=np.linspace(.6,5.6,40);curve([(.42*math.cos(a),-.33,.42*math.sin(a)) for a in A],.085,WI)
        o=rbox((.42*math.cos(.6)+.02,-.33,.42*math.sin(.6)-.02),(.34,.12,.12),.05,WI,4,(0,.1,0));rbox((.42*math.cos(.6)+.12,-.33,.42*math.sin(.6)+.14),(.12,.12,.36),.05,WI,4,(0,.1,0))
    rond('opnieuw',TL2,opn)
    def luid(aan):
        def f():
            rbox((-.38,-.33,0),(.22,.12,.30),.04,WI,4);cu=bpy.data.curves.new('d','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=.05;cu.bevel_depth=.035;p=cu.splines.new('POLY');p.points.add(3);p.use_cyclic_u=True
            for q,(a,b) in zip(p.points,((-.34,-.14),(-.02,-.38),(-.02,.38),(-.34,.14))):q.co=(a,b,0,1)
            cu.materials.append(WI);o=bpy.data.objects.new('d',cu);sc.collection.objects.link(o);o.rotation_euler=(math.pi/2,0,0);o.location=(0,-.33,0)
            if aan:
                for r in(.22,.42):curve([(.10+r*math.cos(a),-.33,r*math.sin(a)) for a in np.linspace(-.85,.85,20)],.055,WI)
            else:
                for s in(1,-1):curve([(.18,-.33,-.17*s),(.50,-.33,.17*s)],.06,WI)
        return f
    rond('geluid',TL2,luid(True));rond('stil',TL2,luid(False))
    # grote speelknop
    rrect(3.5,1.5,.75,ZN,0,.5,.12);rrect(3.24,1.24,.62,Y,-.16,.5,.17);tri(0,1,TL,1.05);sc.objects[-1].location.y=-.44
    shot('start',0,0,3.66,520,236,64);wis()
    # watermeter: glazen buis met zinken doppen
    for s in(1,-1):rbox((s*3.62,0,0),(.62,.9,1.02),.26,ZN,8);rbox((s*3.62,-.40,0),(.30,.2,.62),.12,TL,6)
    for z in(.43,-.43):rbox((0,0,z),(6.9,.34,.12),.055,ZN,5)
    shot('meter',0,0,8.0,720,102,64);wis()
    # druppel als icoon
    # paneel
    rrect(6,7,.85,TL,0,.4,.14);rrect(5.6,6.6,.68,WI,-.12,.4,.10)
    for x in(-2.38,2.38):
        for z in(-2.88,2.88):lathe([(1e-4,.07),(.08,.06),(.11,.02),(.11,0)][::-1],ST,'y',(x,-.32,z),24)
    shot('paneel',0,0,6.1,520,606,40)
