# ================= EINDBAZEN: schone, vrolijke beesten. De vuillaag maakt het spel er zelf overheen. =================
def ell(c,r,mat,seg=28,rot=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=max(6,seg//2),location=(0,0,0));o=bpy.context.object;o.scale=r
    if rot:o.rotation_euler=rot
    o.location=c;bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);return reg(o,mat)
def buik(m,m2,b=1.12,h=1.0):ell((0,0,0),(b,.80,h),m,48);ell((0,-.18,-.22),(b*.72,.68,h*.70),m2,40)
def wang(m='roze',y=-.70,z=-.02):
    for s in(1,-1):ell((s*.70,y+.10,z),(.17,.07,.12),m,16)
M.update({'varken':((1,.46,.56),0,.55,0),'varken2':((1,.72,.76),0,.5,0),'inkt':((.62,.30,.98),0,.4,0),'inkt2':((.92,.76,1),0,.45,0),'yeti':((.86,.95,1),0,.8,0),'yeti2':((.40,.74,1),0,.6,0),'gum':((.98,.24,.52),0,.18,0),'gum2':((1,.70,.80),0,.2,0),'vos':((1,.56,.16),0,.7,0),'vos2':((1,.90,.72),0,.7,0),'kikker':((.34,.82,.14),0,.35,0),'kikker2':((.90,.98,.56),0,.4,0),'robot':((.16,.62,.98),.2,.28,0),'robot2':((.92,.96,1),0,.3,0),'alien':((.30,.92,.72),0,.35,0),'alien2':((.80,1,.90),0,.4,0)})
for k in('varken','varken2','inkt','inkt2','yeti','yeti2','gum','gum2','vos','vos2','kikker','kikker2','robot','robot2','alien','alien2'):
    c,m,r,e=M[k];q_=bpy.data.materials.new('hw_'+k);q_.use_nodes=True;b=q_.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Metallic'].default_value=m;b.inputs['Roughness'].default_value=r;mats[k]=q_
def poot(n,m,m2,t=3):
    ell((0,0,0),(.27,.23,.25),m,22)
    for k in range(t):a=(k-(t-1)/2)*.62;ell((.23*math.sin(a),-.06,.22*math.cos(a)),(.10,.10,.13),m2,12)
    part(n)
# 1 varken
buik('varken','varken2')
for s in(1,-1):ell((s*.62,-.02,.92),(.26,.12,.34),'varken',20,(0,s*.45,0));ell((s*.62,-.10,.90),(.15,.08,.22),'varken2',16,(0,s*.45,0));ell((s*.55,-.10,-.92),(.30,.34,.20),'varken',18)
ell((0,-.86,-.02),(.30,.17,.21),'varken2',24)
for s in(1,-1):ell((s*.11,-1.02,.0),(.055,.03,.085),'koraal',10)
wang('koraal');tube([(.0,.78,-.2),(.16,.95,-.05),(.0,1.02,.08),(-.10,.95,-.02)],.05,'varken',7);part('b1');poot('p1','varken','varken2',2)
# 2 inktvis
buik('inkt','inkt2',1.06,1.06)
for k in range(7):
    a=(k-3)*.42;x=1.0*math.sin(a);tube([(x*.75,-.25,-.75),(x*1.15,-.42,-1.05),(x*1.5,-.40,-1.12+.10*(k%2)),(x*1.62+.12*(k%2),-.36,-.90)],.16,'inkt',10);blob((x*1.15,-.56,-1.03),.06,'inkt2',1,0);blob((x*1.42,-.54,-1.08),.05,'inkt2',1,0)
for x,z,r_ in((-.55,.72,.15),(.62,.66,.12),(.15,.96,.11),(-.18,.88,.08)):ell((x,-.42+.15*abs(z-.6),z),(r_,r_*.6,r_),'inkt2',14)
wang('roze');part('b2');poot('p2','inkt','inkt2',1)
# 3 yeti
buik('yeti','yeti2',1.14,1.02)
q=np.random.default_rng(4)
for k in range(120):
    d=q.normal(size=3);d/=np.linalg.norm(d)
    if d[1]<-.55 or d[2]<-.9:continue
    p=d*np.array([1.12,.80,1.0]);c=lathe([(.13,0),(1e-4,.34)],'yeti','z',(0,0,0),5);c.data.transform(Matrix.Translation(Vector(p))@Vector(d+np.array([0,0,-.55])).to_track_quat('Z','Y').to_matrix().to_4x4())
for s in(1,-1):tube([(s*.62,0,.76),(s*.92,-.05,1.0),(s*.98,-.08,1.32)],.12,'vos2',9);ell((s*.98,-.08,1.34),(.10,.10,.12),'vos2',10);lathe([(.075,0),(1e-4,-.20)],'wit','z',(s*.22,-.80,-.42),8)
wang('roze');part('b3');poot('p3','yeti','yeti2',3)
# 4 gombeer
buik('gum','gum2',1.08,1.02)
for s in(1,-1):ell((s*.72,0,.86),(.34,.20,.34),'gum',22);ell((s*.72,-.14,.86),(.19,.10,.19),'gum2',18);ell((s*.52,-.34,-.90),(.34,.34,.26),'gum',20);ell((s*.52,-.62,-.88),(.18,.08,.15),'gum2',14)
ell((0,-.80,.0),(.25,.14,.17),'gum2',20);ell((0,-.94,.06),(.10,.06,.07),'snoep2',12)
for k in range(26):
    d=q.normal(size=3);d/=np.linalg.norm(d)
    if d[1]<-.3 or d[1]>.8:continue
    rbox(tuple(d*np.array([1.09,.82,1.03])),(.09,.09,.09),.02,('wit','geelb','blauw')[k%3],(k,k*2,0),1)
wang('snoep1');part('b4');poot('p4','gum','gum2',3)
# 5 woestijnvos
buik('vos','vos2')
for s in(1,-1):
    for k in range(6):ell((s*(.58+.085*k),0,.80+.20*k),(.33-.045*k,.13,.24),'vos',18,(0,s*.4,0))
    for k in range(5):ell((s*(.60+.085*k),-.11,.86+.19*k),(.18-.028*k,.07,.18),'vos2',14,(0,s*.4,0))
    ell((s*.50,-.30,-.92),(.26,.32,.18),'vos',18)
ell((0,-.82,-.04),(.24,.20,.15),'vos2',20);ell((0,-1.0,.02),(.085,.06,.06),'zwart',12);tube([(.7,.5,-.5),(1.25,.5,-.45),(1.50,.45,.05)],.20,'vos',10);ell((1.50,.45,.16),(.21,.21,.26),'vos2',16);wang('koraal');part('b5');poot('p5','vos','vos2',3)
# 6 kikker
buik('kikker','kikker2',1.22,.92)
for s in(1,-1):ell((s*.40,-.30,.62),(.40,.36,.36),'kikker',26);ell((s*.92,.0,-.62),(.44,.42,.38),'kikker',22);ell((s*1.02,-.42,-.92),(.34,.22,.10),'kikker2',16)
for x,z in((-.80,.42),(.88,.36),(.0,.80),(-.95,.10),(.99,.02)):ell((x,-.30+.10*abs(x),z),(.12,.10,.12),'blad',12)
wang('roze',-.72,-.06);bladeren((0,.05,1.0),.30,34,5,s=.22,op=-.2);part('b6');poot('p6','kikker','kikker2',3)
# 7 robot
rbox((0,0,-.02),(2.10,1.50,1.95),.42,'robot',seg=6);rbox((0,-.60,.36),(1.62,.42,.86),.28,'robot2',seg=5);rbox((0,-.68,-.52),(1.20,.24,.56),.10,'zwart',seg=3)
for k in range(5):rbox((-.42+k*.21,-.81,-.52),(.13,.05,.36),.03,('neon1','neon2','neon3','neon1','neon2')[k],seg=2)
for s in(1,-1):cyl((s*1.10,0,.22),.24,.22,'x','geelb',.05,22);cyl((s*.5,-.1,-1.08),.24,.24,'z','zwart',.05,20);tube([(s*.45,0,.92),(s*.58,0,1.18),(s*.54,0,1.40)],.045,'metaal',7);blob((s*.54,0,1.46),.13,('neon1','neon2')[s>0],2,0)
part('b7');cyl((0,0,0),.22,.30,'z','geelb',.06,20);[rbox((s*.13,-.02,.26),(.12,.18,.28),.05,'metaal',(0,s*.25,0),3) for s in(1,-1)];part('p7')
# 8 buitenaards beest
buik('alien','alien2',1.06,1.0)
ell((0,-.02,.62),(1.16,.72,.62),'alien',40)
for s in(1,-1):tube([(s*.42,0,1.08),(s*.62,-.05,1.38),(s*.86,-.05,1.52)],.06,'alien',8);blob((s*.90,-.05,1.55),.16,'neon3',2,0);ell((s*.42,-.24,-.94),(.26,.32,.18),'alien',18)
for x,z,r_ in((-.72,.92,.13),(.66,.98,.10),(.0,1.13,.12),(-.92,.58,.09),(.94,.62,.12)):ell((x,-.36,z),(r_,r_*.6,r_),'neon1',12)
wang('snoep2',-.70,.0);part('b8');poot('p8','alien','alien2',3)
# mond met tong en tanden, kijkt naar voren
lathe([(1e-4,0),(.20,.004),(.34,.04),(.37,.09),(.34,.12)],'zwart','y',(0,0,0),30);ell((0,-.02,-.17),(.21,.06,.13),'roze',20)
for s in(1,-1):rbox((s*.10,-.03,.25),(.15,.06,.13),.03,'wit',seg=3)
part('mond')
# kluit vuil om te gooien
blob((0,0,0),.24,'wit',3,.22,3);part('kluit')

