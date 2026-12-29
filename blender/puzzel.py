# ================= PUZZELONDERDELEN. 'merk' en 'merk2' krijgen in het spel de kleur van het mechaniek. =================
M.update({'merk':((1,0,1),0,.32,0),'merk2':((1,1,0),0,.32,0)})
def ell(c,r,mat,seg=24,rot=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=max(6,seg//2),location=(0,0,0));o=bpy.context.object;o.scale=r
    if rot:o.rotation_euler=rot
    o.location=c;bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);return reg(o,mat)
for k in('merk','merk2'):
    q_=bpy.data.materials.new('hw_'+k);q_.use_nodes=True;q_.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*M[k][0],1);mats[k]=q_
# rad
torus((0,0,0),.46,.065,'y','merk',40);torus((0,-.20,0),.46,.065,'y','merk',40);cyl((0,-.10,0),.15,.36,'y','goud',.04,24);blob((0,-.30,0),.08,'wit',2,0)
for k in range(8):
    a=k*math.pi/4;c=rbox((0,0,0),(.32,.05,.06),.02,'wit',seg=2);c.data.transform(Matrix.Translation((.28*math.cos(a),-.02,.28*math.sin(a)))@Matrix.Rotation(-a,4,'Y'));c=rbox((0,0,0),(.06,.30,.24),.025,('merk','wit')[k%2],seg=2);c.data.transform(Matrix.Translation((.50*math.cos(a),-.10,.50*math.sin(a)))@Matrix.Rotation(-a+math.pi/2,4,'Y'))
part('pz_rad')
cyl((0,0,0),.60,.07,'y','wit',.025,40);torus((0,-.03,0),.56,.035,'y','merk',40);part('pz_voet')
# hendel: voetplaat met twee standen en een kantelarm
rbox((0,0,-.10),(.98,.10,.56),.09,'wit',seg=4)
for s in(1,-1):cyl((s*.34,-.06,-.12),.10,.06,'y',('merk2','merk')[s<0],.02,18)
cyl((0,-.10,-.16),.17,.20,'y','goud',.04,24);part('pz_hvoet')
tube([(0,0,0),(0,0,.24),(0,0,.46)],.055,'wit',10);blob((0,0,.54),.175,'merk',3,0);cyl((0,-.06,0),.10,.14,'y','merk',.03,20);part('pz_harm')
# emmer aan een katrol
lathe([(1e-4,-.30),(.26,-.30),(.36,.26),(.40,.27),(.40,.32),(.34,.32),(.25,-.22),(1e-4,-.22)],'merk','z',seg=30);torus((0,0,-.02),.325,.025,'z','wit',30);torus((0,0,-.16),.295,.025,'z','wit',30);tube([(-.37,0,.29),(-.22,-.05,.62),(0,-.06,.72),(.22,-.05,.62),(.37,0,.29)],.026,'goud',7);part('pz_emmer')
cyl((0,0,0),.20,.12,'y','goud',.03,24);cyl((0,-.04,0),.10,.12,'y','merk',.02,20);rbox((0,.10,.10),(.16,.34,.12),.04,'zwart',seg=2);part('pz_katrol')
# trechter en tuit
lathe([(.12,-.42),(.14,-.12),(.52,.20),(.58,.22),(.58,.30),(.50,.30),(.10,-.02),(.08,-.42)],'merk','z',seg=34);torus((0,0,.27),.55,.045,'z','wit',34);torus((0,0,-.14),.16,.045,'z','goud',20);part('pz_trechter')
tube([(0,.30,.16),(0,.06,.16),(0,-.10,.10),(0,-.14,-.10)],.12,'merk',14);torus((0,-.14,-.12),.13,.04,'z','wit',20);torus((0,.10,.16),.13,.035,'y','goud',18);part('pz_tuit')
# klok
lathe([(1e-4,.22),(.12,.21),(.20,.10),(.24,-.12),(.34,-.26),(.35,-.32),(.29,-.32),(.18,-.10),(1e-4,.10)],'merk','z',seg=32);torus((0,0,-.27),.335,.03,'z','wit',32);blob((0,0,-.32),.085,'goud',2,0);torus((0,0,.28),.07,.022,'y','goud',14);part('pz_bel')
# rolkast en luik
rbox((0,0,0),(1.94,.42,.36),.13,'merk',seg=4)
for s in(1,-1):cyl((s*.95,0,0),.20,.08,'x','wit',.03,22)
rbox((0,-.22,0),(1.3,.03,.08),.015,'merk2',seg=2);part('pz_kap')
for k in range(9):rbox((0,0,-.075-k*.150),(1.50,.07,.146),.03,('merk','merk2')[k%2],seg=2)
rbox((0,-.03,-1.33),(1.54,.12,.09),.03,'wit',seg=3);tube([(-.13,-.06,-1.30),(0,-.14,-1.26),(.13,-.06,-1.30)],.022,'goud',7);part('pz_luik')
# verzegeld raam
for s in(1,-1):
    rbox((s*.83,-.05,0),(.18,.26,1.72),.06,'staal',seg=3);rbox((0,-.05,s*.77),(1.80,.26,.18),.06,'staal',seg=3)
    for t in(1,-1):cyl((s*.83,-.20,t*.77),.075,.08,'y','goud',.02,6)
part('pz_slot')
q=np.random.default_rng(3)
for k in range(9):a=k*.7;c=rbox((0,0,0),(.42+.2*q.random(),.30,.42+.2*q.random()),.05,'ijs',(q.random(),q.random(),q.random()),2);c.data.transform(Matrix.Translation((.30*math.cos(a)*(k>0),-.12-.1*q.random(),.30*math.sin(a)*(k>0))))
for k in range(5):blob((.36*math.cos(k*1.3),-.20,.36*math.sin(k*1.3)+.1),.12,'sneeuw',2,.1,k,.7)
part('pz_ijs')
rbox((0,0,.34),(.20,.14,.42),.05,'merk',seg=3);c=lathe([(.30,0),(1e-4,-.34)],'merk','z',(0,0,.14),3);part('pz_pijl')
