# ================= BARON GRIME en zijn acht machines =================
# Een mager stinkdier met een veel te grote kuif, een kraag als een vleermuis en een grijns vol tanden.
def ell(c,r,mat,seg=28,rot=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=max(6,seg//2),location=(0,0,0));o=bpy.context.object;o.scale=r
    if rot:o.rotation_euler=rot
    o.location=c;bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);return reg(o,mat)
M.update({'vacht':((.075,.055,.12),0,.55,0),'vacht2':((.17,.12,.26),0,.55,0),'baan':((.97,.96,1),0,.6,0),'jas':((.42,.10,.62),0,.40,0),'gif':((.62,1,.06),0,.32,0),'romp':((.27,.14,.46),.25,.30,0),'romp2':((.44,.24,.70),.2,.30,0),'messing':((1,.62,.12),.7,.24,0),'ijzer':((.30,.32,.44),.6,.36,0),'gloei':((1,.36,.02),0,.2,1),'neus':((1,.26,.36),0,.22,0),'geel2':((1,.80,.02),0,.35,0),'tand':((1,.97,.86),0,.25,0)})
for k in('vacht','vacht2','baan','jas','gif','romp','romp2','messing','ijzer','gloei','neus','geel2','tand'):
    c,m,r,e=M[k];q_=bpy.data.materials.new('hw_'+k);q_.use_nodes=True;b=q_.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Metallic'].default_value=m;b.inputs['Roughness'].default_value=r;mats[k]=q_
def plaat(V_,F_,m,dik=.05,naar=(0,-1,0)):
    me=bpy.data.meshes.new('p');me.from_pydata(V_,[],F_);o=bpy.data.objects.new('p',me);sc.collection.objects.link(o)
    for p_ in me.polygons:
        if p_.normal.dot(Vector(naar))<0:p_.flip()
    fin(o);d=o.modifiers.new('s','SOLIDIFY');d.thickness=dik;bpy.ops.object.modifier_apply(modifier='s');return reg(o,m)
def sweep(P,mat,sq=1,n=9,seg=24):
    # vloeiende slurf door punten (x,y,z,straal)
    P=[np.array(p,float) for p in P];Q=[2*P[0]-P[1],*P,2*P[-1]-P[-2]];C=[]
    for i in range(1,len(Q)-2):
        for t in np.arange(0,1,1/n):a,b,c,d=Q[i-1:i+3];C.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    C.append(P[-1]);C=np.array(C);T_=np.gradient(C[:,:3],axis=0);T_/=np.linalg.norm(T_,axis=1)[:,None]
    a0,b0=C[0],C[-1];kop=lambda c,t,s_:[np.r_[c[:3]+s_*t*c[3]*math.sin(u),c[3]*math.cos(u)] for u in(.35,.7,1.05,1.35,1.52)]
    C2=[*kop(a0,T_[0],-1)[::-1],*C,*kop(b0,T_[-1],1)];TT=[T_[0]]*5+list(T_)+[T_[-1]]*5;V_=[];F_=[]
    for c,t in zip(C2,TT):
        y_=np.array([0,1.,0]);y_-=t*(y_@t);y_/=np.linalg.norm(y_);x_=np.cross(y_,t)
        V_+=[tuple(c[:3]+c[3]*(x_*math.cos(k*2*math.pi/seg)+sq*y_*math.sin(k*2*math.pi/seg))) for k in range(seg)]
    m_=len(C2);F_=[(i*seg+k,i*seg+(k+1)%seg,(i+1)*seg+(k+1)%seg,(i+1)*seg+k) for i in range(m_-1) for k in range(seg)]+[tuple(range(seg))[::-1],tuple((m_-1)*seg+k for k in range(seg))]
    me=bpy.data.meshes.new('w');me.from_pydata(V_,[],F_);me.shade_smooth();o=bpy.data.objects.new('w',me);sc.collection.objects.link(o);bpy.context.view_layer.objects.active=o
    import bmesh;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();return reg(o,mat)
# --- baron: oorsprong is zijn middel
lathe([(.30,-.10),(.29,.05),(.22,.30),(.25,.52),(.16,.62),(1e-4,.64)],'jas','z',(0,0,0),30)
for k in range(3):blob((0,-.285+.02*k,.08+.16*k),.045,'messing',2,0)
plaat([(-.10,-.30,.55),(.10,-.30,.55),(.05,-.36,.42),(0,-.37,.30),(-.05,-.36,.42)],[(0,1,2,3,4)],'gif',.03)
# kraag: vijf punten achter het hoofd
for m,s_,y_ in(('jas',1.0,.30),('gif',.86,.255)):
    P=[(-.20,.42),(-.92,.78),(-.70,1.02),(-.98,1.38),(-.52,1.36),(0,1.30),(.52,1.36),(.98,1.38),(.70,1.02),(.92,.78),(.20,.42)]
    V_=[(x*s_,y_-.16*abs(x)*s_,.72+(z-.72)*s_) for x,z in P]+[(0,y_+.02,.85)];plaat(V_,[(i,i+1,11) for i in range(10)]+[(10,0,11)],m,.05)
ell((0,.0,1.12),(.50,.40,.40),'vacht',36);ell((0,-.10,.98),(.40,.36,.26),'vacht',28)
for s in(1,-1):
    for k,(dx,dz,l_,a) in enumerate(((.40,1.02,.34,1.9),(.42,.90,.30,2.2),(.34,.80,.24,2.55))):c=lathe([(.11,0),(.06,l_*.55),(1e-4,l_)],'vacht','z',(0,0,0),10);c.data.transform(Matrix.Translation((s*dx,-.08,dz))@Matrix.Rotation(s*a,4,'Y'))
    ell((s*.38,.05,1.44),(.13,.08,.15),'vacht',16,(0,s*.4,0));ell((s*.38,-.01,1.44),(.075,.05,.09),'neus',12,(0,s*.4,0))
    c=rbox((0,0,0),(.34,.10,.10),.04,'baan',seg=3);c.data.transform(Matrix.Translation((s*.215,-.40,1.445))@Matrix.Rotation(s*-.42,4,'Y'))
# snuit, neus en de witte baan
ell((0,-.40,1.02),(.26,.30,.17),'vacht2',28);ell((0,-.70,1.10),(.115,.10,.10),'neus',20)
tube([(0,-.56,1.17),(0,-.45,1.26),(0,-.41,1.38),(0,-.34,1.50)],.055,'baan',10)
# grijns: donkere mond met een rij tanden, mondhoeken omhoog
def boog(t):x=.40*t;return(x,-.62+.95*x*x,.885+.62*x*x)
tube([boog(t) for t in np.linspace(-1,1,13)],.092,'zwart',12)
for k in range(9):
    t=-0.86+k*.215;x,y,z=boog(t);punt=k in(1,7);c=lathe([(.052,.07),(.05,-.02),(1e-4,-.12)],'tand','z',(0,0,0),4) if punt else rbox((0,0,0),(.082,.07,.115),.022,'tand',seg=2)
    c.data.transform(Matrix.Translation((x,y-.055,z+.005))@Matrix.Rotation(-t*.65,4,'Y')@Matrix.Rotation(t*.55,4,'Z'))
# kuif: een golf die naar een kant krult
P=[(0,-.24,1.48,.24),(-.06,-.14,1.66,.29),(-.10,-.02,1.86,.32),(-.04,.06,2.06,.31),(.12,.04,2.22,.27),(.30,-.02,2.28,.22),(.45,-.08,2.22,.17),(.52,-.12,2.09,.13),(.48,-.14,1.98,.095)]
sweep(P,'baan',.86)
for s in(1,-1):tube([(s*.20,-.02,1.46),(s*.24-.06,.10,1.72),(s*.27-.06,.18,1.95),(s*.16+.02,.24,2.14)],.13,'vacht',10)
# monocle
torus((.185,-.44,1.27),.165,.028,'y','messing',26);tube([(.33,-.40,1.20),(.42,-.32,1.0),(.36,-.30,.78)],.011,'messing',5)
part('baron')
# staart: grote gestreepte S achter hem
S_=[(.16,.40,-.05,.15),(.52,.52,.02,.24),(.92,.58,.30,.33),(1.10,.60,.76,.38),(.98,.60,1.22,.38),(1.02,.60,1.62,.31),(1.24,.58,1.88,.21),(1.44,.55,1.92,.11)]
sweep(S_,'vacht',.7);sweep([(x+.04,y-r*.44,z+.02,r*.56) for x,y,z,r in S_],'baan',.8)
part('staart')
# handschoen
lathe([(.10,-.30),(.17,-.20),(.13,-.08),(1e-4,-.06)],'gif','z',(0,0,0),18);ell((0,0,.05),(.15,.12,.15),'gif',18)
for k in range(3):a=(k-1)*.42;c=ell((0,0,0),(.055,.055,.13),'gif',10);c.data.transform(Matrix.Translation((.12*math.sin(a),-.03,.05+.17*math.cos(a)))@Matrix.Rotation(a,4,'Y'))
c=ell((0,0,0),(.05,.05,.10),'gif',10);c.data.transform(Matrix.Translation((-.16,-.04,.04))@Matrix.Rotation(-1.1,4,'Y'));part('hand')
# --- bouwstenen voor machines
def bout(x,y,z,r=.05):cyl((x,y,z),r,.05,'y','messing',.015,6)
def gevaar(x0,x1,y,z,h):
    n=int((x1-x0)/.13)
    for k in range(n):c=rbox((x0+(k+.5)*(x1-x0)/n,y,z),((x1-x0)/n*.98,.05,h),.01,('geel2','zwart')[k%2],(0,.35,0),1)
def pijp(x,y,z,h,r=.13):lathe([(r,0),(r*.85,.05),(r*.85,h-.12),(r*1.25,h-.10),(r*1.25,h),(r*.8,h),(r*.7,h-.2),(1e-4,h-.2)],'ijzer','z',(x,y,z),18);torus((x,y,z+h*.45),r*.9,.03,'z','messing',18)
def rotor(x,y,z,r):cyl((x,y,z),.05,.34,'z','ijzer',.01,10);[rbox((x,y,z+.18),(2*r,.12,.03),.015,'gif',(0,0,a),1) for a in(.3,1.87)]
def kuip(r=1.0,h=1.0,m='romp',m2='romp2'):
    lathe([(1e-4,-.62*h),(.52*r,-.60*h),(.86*r,-.40*h),(1.0*r,-.05*h),(.96*r,.34*h),(.80*r,.54*h),(.62*r,.60*h),(.56*r,.55*h),(1e-4,.40*h)],m,'z',(0,0,0),44);torus((0,0,.56*h),.60*r,.085,'z','messing',36);torus((0,0,-.06*h),1.0*r,.06,'z','messing',48)
    for k in range(9):a=-math.pi/2+(k-4)*.36;bout(.97*r*math.cos(a),.97*r*math.sin(a)-.01,.20*h)
    torus((0,-.80*r,-.12*h),.37,.07,'y','ijzer',30);cyl((0,-.74*r,-.12*h),.35,.10,'y','zwart',.02,28)
# 1 Muck Mixer: vliegende betonmolen
kuip();c=lathe([(1e-4,-.62),(.34,-.60),(.60,-.20),(.60,.18),(.34,.62),(.40,.70),(.30,.70),(1e-4,.50)],'geel2','z',(0,0,0),28);c.data.transform(Matrix.Translation((-.98,.35,.62))@Matrix.Rotation(-.65,4,'Y'))
for z in(-.12,.10):c=torus((0,0,z),.605,.05,'z','zwart',28);c.data.transform(Matrix.Translation((-.98,.35,.62))@Matrix.Rotation(-.65,4,'Y'))
rotor(1.10,.1,.30,.46);tube([(.90,.1,.10),(1.02,.1,.20),(1.10,.1,.30)],.07,'ijzer',8);gevaar(-.60,.60,-.86,-.50,.12);part('m1')
# 2 Slop Sub: duikboot met scharen
c=lathe([(1e-4,-1.30),(.36,-1.20),(.72,-.72),(.80,0),(.72,.62),(.40,1.08),(1e-4,1.20)],'romp','x',(0,0,0),40);torus((0,0,.62),.56,.085,'z','messing',36);torus((0,-.74,-.10),.37,.07,'y','ijzer',30);cyl((0,-.70,-.10),.35,.10,'y','zwart',.02,28)
for x in(-.62,.62):torus((x,-.60,.12),.17,.05,'y','messing',20);cyl((x,-.58,.12),.15,.08,'y','gif',.02,20)
for s in(1,-1):
    tube([(s*.85,-.2,-.25),(s*1.25,-.4,-.45),(s*1.45,-.5,-.15)],.10,'ijzer',9)
    for t in(1,-1):c=lathe([(.15,0),(.19,.22),(.10,.48),(1e-4,.62)],'neus','z',(0,0,0),12);c.data.transform(Matrix.Translation((s*1.46+t*.13,-.52,.02))@Matrix.Rotation(t*.42,4,'Y')@Matrix.Diagonal((1,.7,1,1)))
tube([(.75,.1,.60),(.75,.1,1.10),(.75,-.06,1.22),(.75,-.24,1.22)],.07,'messing',10);cyl((.75,-.28,1.22),.12,.12,'y','gloei',.02,16);[rbox((-1.36,0,0),(.06,.70,.16),.03,'messing',(a,0,0),2) for a in(0,1.05,2.1)];part('m2')
# 3 Sleet Blower: sneeuwblazer met boor
kuip();lathe([(1e-4,-.75),(.14,-.45),(.30,-.10),(.42,.25),(.42,.36),(1e-4,.36)],'ijzer','y',(0,0,0),20) if 0 else None
for s in(1,-1):
    c=lathe([(.40,0),(.30,.30),(.16,.62),(1e-4,.95)],'ijzer','z',(0,0,0),18);c.data.transform(Matrix.Translation((s*1.02,-.25,-.10))@Matrix.Rotation(s*1.9,4,'Y'))
    for k in range(4):c=torus((0,0,.08+k*.20),.40-.095*k,.045,'z','ijs',20);c.data.transform(Matrix.Translation((s*1.02,-.25,-.10))@Matrix.Rotation(s*1.9,4,'Y'))
    tube([(s*.55,-.25,-.72),(s*.60,-.62,-.86),(s*.62,-.98,-.74)],.07,'messing',8);tube([(s*.55,-.1,-.45),(s*.55,-.25,-.72)][:2]+[(s*.57,-.3,-.80)],.06,'ijzer',7)
lathe([(.22,0),(.18,.3),(.34,.72),(.30,.72),(1e-4,.4)],'ijs','z',(-.72,.35,.52),20);[blob((-.72+.16*math.cos(k*2),.35+.12*math.sin(k*2),1.26),.17,'sneeuw',2,.1,k) for k in range(4)];pijp(.74,.40,.45,.8);gevaar(-.60,.60,-.86,-.50,.12);part('m3')
# 4 Goo Cannon: kauwgomautomaat met twee kanonnen
kuip()
for s in(1,-1):
    ell((s*1.12,.05,.42),(.44,.40,.44),'wit',28)
    for k in range(16):a=k*2.4;h=-.32+.62*k/15;r=.43*math.sqrt(max(.05,1-(h/.44)**2));blob((s*1.12+r*math.cos(a),.05-abs(r*math.sin(a))*.9,.42+h),.095,('snoep1','snoep2','gif','geel2')[k%4],1,0)
    cyl((s*1.12,.05,-.02),.36,.18,'z','messing',.04,24);c=lathe([(.17,0),(.17,.42),(.24,.46),(.24,.60),(.15,.60),(1e-4,.40)],'snoep1','z',(0,0,0),20);c.data.transform(Matrix.Translation((s*.98,-.45,-.25))@Matrix.Rotation(1.25,4,'X')@Matrix.Rotation(s*.3,4,'Y'))
gevaar(-.60,.60,-.86,-.50,.12);part('m4')
# 5 Dust Scorpion: schorpioen met ventilatorstaart
kuip(1.04,.86,'jas','romp2')
for k in range(7):t=k/6;a=-.3+t*2.5;ell((-1.0-.62*math.sin(a)*1.0,.35,-.1+1.25*(1-math.cos(a))*.80),(.25-.018*k,.24-.018*k,.20),('romp','messing')[k%2],18)
fx,fz=-1.02,2.02;torus((fx,.1,fz),.44,.07,'y','messing',30);[rbox((fx,.08,fz),(.78,.04,.17),.02,'gif',(0,a,0),2) for a in(0,1.05,2.1)];cyl((fx,.02,fz),.10,.12,'y','ijzer',.02,14)
for s in(1,-1):
    for k in range(3):tube([(s*.72,.0,-.34),(s*(1.12+.06*k),-.15+.22*k,-.12),(s*(1.30+.08*k),-.2+.26*k,-.92)],.075,'ijzer',8)
    tube([(s*.80,-.35,-.05),(s*1.18,-.62,.10),(s*1.30,-.72,.34)],.10,'messing',9);[ell((s*1.32+t*.14,-.76,.58),(.12,.12,.28),'jas',14,(0,t*.35,0)) for t in(1,-1)]
part('m5')
# 6 Swamp Stomper: happende plant op poten
kuip(1.02,.92,'blad','blad2')
for s in(1,-1):
    for k in range(9):a=(k-4)*.33;c=lathe([(.075,0),(1e-4,.30)],'tand','z',(0,0,0),6);c.data.transform(Matrix.Translation((.94*math.sin(a),-.86*math.cos(a),-.50 if s<0 else .34))@Matrix.Rotation(0 if s<0 else math.pi,4,'X'))
    for t in(1,-1):tube([(s*.60,t*.3,-.42),(s*1.18,t*.35-.1,-.20),(s*1.30,t*.4-.15,-1.02)],.10,'romp',9);ell((s*1.32,t*.4-.24,-1.04),(.22,.26,.10),'romp2',14)
    tube([(s*.70,.3,.40),(s*1.15,.25,.85),(s*1.38,.0,1.10)],.075,'blad2',9);ell((s*1.46,-.06,1.16),(.30,.24,.22),'neus',20);[lathe([(.045,0),(1e-4,-.17)],'tand','z',(s*1.46+(k-1.5)*.13,-.24,1.10),5) for k in range(4)]
bladeren((0,.45,.60),.62,40,3,s=.42,op=-.1);part('m6')
# 7 Smog Fortress: vliegende fabriek
rbox((0,0,-.05),(2.10,1.45,1.05),.22,'romp',seg=5);rbox((0,0,.46),(1.7,1.2,.22),.09,'zwart',seg=3);torus((0,0,.58),.60,.085,'z','messing',36);torus((0,-.80,-.12),.37,.07,'y','ijzer',30);cyl((0,-.72,-.12),.35,.10,'y','zwart',.02,28)
for x,h in((-.88,1.5),(-.56,1.15),(.88,1.7)):pijp(x,.42,.45,h,.17)
for s in(1,-1):
    rbox((s*.72,-.735,-.02),(.36,.04,.40),.05,('neon1','neon2')[s>0],seg=2);rbox((s*.72,-.76,-.02),(.42,.03,.05),.01,'zwart',seg=1);tube([(s*1.02,0,.05),(s*1.40,-.2,.16),(s*1.52,-.45,-.05)],.10,'ijzer',9);torus((s*1.52,-.55,-.16),.24,.055,'y','neon2' if s>0 else 'neon1',24);cyl((s*1.52,-.55,-.16),.20,.14,'y','zwart',.03,20)
    lathe([(.30,.18),(.36,.0),(.26,-.14),(1e-4,-.10)],'ijzer','z',(s*.62,0,-.68),20);lathe([(.22,0),(1e-4,-.36)],'gloei','z',(s*.62,0,-.78),12)
gevaar(-.92,.92,-.74,-.45,.13);part('m7')
# 8 Grime Titan: reuzenrobot met vuisten
kuip(1.06,1.04,'romp','romp2');rbox((0,.05,.36),(2.9,.95,.50),.20,'jas',seg=5);gevaar(-1.30,1.30,-.46,.36,.13)
for s in(1,-1):
    ell((s*1.36,.0,.52),(.46,.44,.44),'messing',28);[lathe([(.10,0),(1e-4,.40)],'tand','z',(s*(1.16+.20*k),.05,.84-.05*abs(k-1)),8) for k in range(3)];tube([(s*1.45,-.05,.25),(s*1.66,-.18,-.12),(s*1.60,-.38,-.42)],.18,'ijzer',11);rbox((s*1.58,-.52,-.72),(.64,.60,.56),.18,'gif',seg=4)
    for k in range(4):ell((s*1.58+(k-1.5)*.15,-.82,-.72),(.085,.12,.20),'messing',12)
    pijp(s*.86,.46,.55,1.35,.18);lathe([(.34,.20),(.42,.0),(.30,-.18),(1e-4,-.12)],'ijzer','z',(s*.48,0,-.72),20);lathe([(.26,0),(1e-4,-.52)],'gloei','z',(s*.48,0,-.86),12)
part('m8')
# kern, deksel, open mond, kluit
blob((0,0,0),.28,'gloei',3,0);torus((0,-.02,0),.29,.035,'y','messing',26);part('kern')
cyl((0,0,0),.34,.10,'y','ijzer',.04,30);[bout(.24*math.cos(a),-.06,.24*math.sin(a)) for a in np.arange(0,6.28,1.047)];rbox((0,-.07,0),(.30,.05,.09),.03,'geel2',(0,.785,0),2);rbox((0,-.07,0),(.30,.05,.09),.03,'geel2',(0,-.785,0),2);part('deksel')
lathe([(1e-4,.06),(.16,.05),(.24,.0),(.21,-.03)],'zwart','y',(0,0,0),26);ell((0,-.03,-.09),(.13,.06,.08),'neus',16);[rbox((x,-.05,.15),(.075,.05,.09),.02,'tand',seg=2) for x in(-.10,0,.10)];part('mond')
blob((0,0,0),.24,'wit',3,.22,3);part('kluit')
