
# ================= SPELONDERDELEN =================
def ell(c,r,mat,seg=24):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=max(6,seg//2),location=c);o=bpy.context.object;o.scale=r;bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);return reg(o,mat)
# rolluik: hangt aan de bovenkant, y omlaag 1.36
for k in range(9):rbox((0,0,-.075-k*.150),(1.50,.07,.146),.03,('deur','koraal')[k%2] if 0 else ('geelb' if k%2 else 'blauw'),seg=2)
rbox((0,-.03,-1.33),(1.54,.12,.08),.03,'wit',seg=3);tube([(-.13,-.06,-1.30),(0,-.14,-1.26),(.13,-.06,-1.30)],.022,'goud',7);part('luik')
# waterrad
torus((0,0,0),.50,.045,'y','geel',40);torus((0,-.20,0),.50,.045,'y','geel',40);cyl((0,-.10,0),.12,.34,'y','koraal',.03,24);blob((0,-.28,0),.06,'goud',2,0)
for k in range(8):
    a=k*math.pi/4;c=rbox((0,0,0),(.34,.05,.05),.02,'geel',seg=2);c.data.transform(Matrix.Translation((.30*math.cos(a),-.02,.30*math.sin(a)))@Matrix.Rotation(-a,4,'Y'));c=rbox((0,0,0),(.05,.30,.24),.02,('blauw','wit')[k%2],seg=2);c.data.transform(Matrix.Translation((.53*math.cos(a),-.10,.53*math.sin(a)))@Matrix.Rotation(-a+math.pi/2,4,'Y'))
part('rad')
# duif: dik, slaperig en brutaal
ell((0,0,.20),(.25,.19,.20),'grijs',26);ell((.10,0,.27),(.17,.165,.17),'grijs',22);ell((.17,0,.46),(.145,.135,.145),'grijs2',24);ell((.10,0,.33),(.165,.155,.07),'mint',20);ell((-.27,0,.20),(.17,.10,.05),'grijs2',16);ell((-.36,0,.21),(.09,.09,.03),'zwart',12)
lathe([(.055,0),(.03,.07),(1e-4,.13)],'snavel','x',(.29,0,.44),12)
for s in(1,-1):
    ell((.215,s*.095,.50),(.058,.045,.062),'wit',16);ell((.235,s*.118,.495),(.03,.026,.034),'zwart',12);c=ell((.205,s*.098,.545),(.066,.052,.032),'grijs',12);tube([(.02,s*.07,.05),(.02,s*.07,.0),(.07,s*.07,-.01)],.018,'snavel',6)
part('duif')
ell((-.04,0,.0),(.20,.035,.11),'grijs2',18);ell((-.12,-.012,-.03),(.17,.03,.07),'grijs',14);ell((-.20,-.02,-.045),(.12,.028,.045),'zwart',12);part('vleugel')
# zeepfles met pomp
rbox((0,0,-.02),(.46,.30,.56),.12,'blauw',seg=5);rbox((0,-.15,-.04),(.32,.03,.30),.05,'wit',seg=3);ell((0,-.17,-.05),(.09,.02,.09),'blauw',18);ell((.09,-.17,.05),(.04,.018,.04),'blauw',12);cyl((0,0,.30),.10,.10,'z','geelb',.02,20);cyl((0,0,.40),.035,.16,'z','geelb',.01,12);rbox((-.05,0,.49),(.26,.10,.07),.03,'geelb',seg=3);torus((0,.05,.64),.09,.016,'y','goud',18);part('zeep')
# wasgoed, hangt aan de lijn
def lap(V_,m,strepen=None):
    import mathutils.geometry as MG
    me=bpy.data.meshes.new('l');bm=bmesh.new();vs=[bm.verts.new((x,0,z)) for x,z in V_];bm.faces.new(vs);bmesh.ops.triangulate(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    o=bpy.data.objects.new('l',me);sc.collection.objects.link(o);fin(o);d=o.modifiers.new('s','SOLIDIFY');d.thickness=.045;d.offset=0;bpy.ops.object.modifier_apply(modifier='s');return reg(o,m)
def knijp(xs):
    for x in xs:rbox((x,-.02,.03),(.05,.07,.17),.015,'geelb',seg=2)
lap([(-.24,0),(.24,0),(.52,-.20),(.42,-.42),(.27,-.32),(.27,-.92),(-.27,-.92),(-.27,-.32),(-.42,-.42),(-.52,-.20)],'wit')
for z in(-.42,-.60,-.78):box(-.268,.268,-.045,.045,z-.045,z+.045,'koraal')
knijp((-.2,.2));part('trui')
for x,m in((-.22,'geelb'),(.20,'roze')):
    lap([(x-.12,0),(x+.12,0),(x+.12,-.48),(x+.30,-.60),(x+.26,-.76),(x-.02,-.74),(x-.12,-.58)],m);box(x-.122,x+.122,-.04,.04,-.13,-.07,'wit')
knijp((-.22,.20));part('sok')
lap([(-.36,0),(.36,0),(.44,-.52),(.10,-.50),(.0,-.28),(-.10,-.50),(-.44,-.52)],'wit')
for k in range(9):ell((-.27+(k%3)*.27,-.03,-.10-(k//3)*.15),(.045,.03,.045),'koraal',8)
knijp((-.3,.3));part('broek')
# badeend
def eend(c,s):
    x,y,z=c;ell((x,y,z+.13*s),(.20*s,.16*s,.13*s),'eend',26);ell((x-.17*s,y,z+.20*s),(.08*s,.07*s,.06*s),'eend',16);ell((x+.09*s,y,z+.33*s),(.125*s,.12*s,.12*s),'eend',24);ell((x+.22*s,y,z+.31*s),(.075*s,.07*s,.025*s),'snavel',14)
    for q_ in(1,-1):ell((x+.15*s,y+q_*.085*s,z+.375*s),(.026*s,.022*s,.032*s),'zwart',10);ell((x-.03*s,y+q_*.15*s,z+.15*s),(.10*s,.03*s,.06*s),'eend',14)
eend((0,0,0),1.15);part('eend')
# kruimeldieven per wereld
ell((0,0,.24),(.26,.18,.18),'wit',26);ell((.16,0,.46),(.14,.13,.14),'wit',22);ell((-.28,0,.24),(.15,.09,.05),'grijs2',14);ell((-.38,0,.25),(.08,.07,.03),'zwart',10);lathe([(.05,0),(.045,.10),(1e-4,.18)],'snavel','x',(.27,0,.44),12)
for s in(1,-1):blob((.25,s*.085,.50),.035,'zwart',2,0);tube([(.0,s*.07,.09),(.0,s*.07,.03),(.08,s*.07,.0)],.02,'snavel',6)
part('dief_meeuw')
ell((-.06,0,.0),(.24,.03,.10),'grijs2',18);ell((-.24,-.01,-.02),(.12,.025,.05),'zwart',12);part('vl_meeuw')
ell((0,0,.30),(.23,.21,.30),'zwart',26);ell((.07,0,.27),(.19,.17,.25),'wit',24);ell((.02,0,.60),(.17,.165,.155),'zwart',24);lathe([(.055,0),(1e-4,.15)],'snavel','x',(.16,0,.58),10);torus((0,0,.47),.17,.045,'z','koraal',22)
for s in(1,-1):ell((.13,s*.075,.64),(.05,.045,.055),'wit',14);blob((.17,s*.08,.64),.026,'zwart',1,0);ell((.08,s*.10,.02),(.13,.08,.03),'snavel',12)
part('dief_pinguin')
ell((0,0,-.12),(.09,.03,.20),'zwart',16);part('vl_pinguin')
ell((0,0,.24),(.20,.18,.22),'hout',24);ell((.08,0,.22),(.14,.13,.16),'bamboe',20);ell((.05,0,.56),(.20,.19,.18),'hout',24);ell((.14,0,.52),(.12,.14,.12),'bamboe',18);ell((.24,0,.50),(.03,.05,.02),'zwart',10)
for s in(1,-1):ell((.0,s*.20,.58),(.05,.06,.08),'bamboe',12);ell((.19,s*.065,.60),(.045,.045,.055),'wit',12);blob((.225,s*.065,.60),.026,'zwart',1,0);ell((.14,s*.14,.04),(.12,.07,.05),'hout',12)
tube([(-.16,0,.14),(-.36,0,.16),(-.44,0,.36),(-.34,0,.48),(-.26,0,.40)],.035,'hout',7);part('dief_aap')
tube([(0,0,0),(-.02,0,-.12),(.08,0,-.24)],.045,'hout',7);ell((.10,0,-.26),(.06,.05,.06),'bamboe',12);part('vl_aap')
ell((0,0,.28),(.28,.24,.17),'wit',26);torus((0,0,.28),.26,.04,'z','neon2',28,1,.88);ell((.20,0,.28),(.12,.14,.11),'zwart',20);ell((.28,0,.29),(.05,.07,.06),'neon1',14);cyl((0,0,.12),.07,.12,'z','metaal',.02,12);rbox((0,0,.03),(.16,.16,.08),.03,'zwart',seg=2);part('dief_drone')
tube([(0,0,.0),(0,.12,.06),(0,.26,.10)],.02,'zwart',5);torus((0,.30,.12),.17,.02,'z','neon1',20);rbox((0,.30,.12),(.30,.035,.015),.005,'wit',seg=1);part('vl_drone')
# slak met huisje
tube([(-.34,0,.05),(0,0,.07),(.26,0,.08),(.36,0,.24)],.085,'mint',10);[torus((-.05,0,.26),.05+.045*k,.055,'y',('koraal','geelb')[k%2],20) for k in range(4)];ell((-.05,0,.26),(.23,.11,.23),'koraal',24);torus((-.05,-.09,.26),.13,.035,'y','geelb',20);blob((-.05,-.12,.26),.05,'geelb',1,0)
for s in(1,-1):tube([(.36,s*.04,.28),(.40,s*.06,.40),(.44,s*.07,.46)],.018,'mint',6);ell((.45,s*.075,.49),(.045,.04,.045),'wit',12);blob((.48,s*.08,.49),.022,'zwart',1,0)
part('slak')
# slingers: het zwaartepunt hangt in de oorsprong
torus((0,0,0),.33,.12,'y','wit',32);[rbox((.33*math.cos(a),0,.33*math.sin(a)),(.16,.27,.27),.05,'koraal',(0,-a,0),2) for a in(.785,2.356,3.927,5.498)];tube([(0,0,.42),(0,0,.52),(0,0,.60)],.03,'bamboe',6);part('sl2')
cyl((0,0,0),.27,.50,'z','lamp',.05,20);cyl((0,0,.30),.33,.09,'z','zwart',.03,20);cyl((0,0,-.30),.33,.09,'z','zwart',.03,20);[cyl((.29*math.cos(a),.29*math.sin(a),0),.025,.56,'z','zwart',.005,6) for a in np.arange(0,6.28,1.047)];lathe([(.30,0),(1e-4,.22)],'zwart','z',(0,0,.34),16);part('sl3')
blob((0,0,0),.40,'snoep1',3,0);[torus((0,0,.26*math.cos(t)),.40*math.sin(t)+.005,.035,'z','wit',26) for t in(.55,1.1,1.57,2.05,2.6)];cyl((0,0,.46),.07,.14,'z','geelb',.02,12);part('sl4')
lathe([(1e-4,-.40),(.10,-.36),(.36,-.12),(.38,.05),(.22,.22),(.13,.30),(.17,.36),(1e-4,.36)],'goud','z',seg=24);torus((0,0,0),.38,.035,'z','blauw',26);[blob((.37*math.cos(a),.37*math.sin(a),-.08),.05,'koraal',1,0) for a in np.arange(0,6.28,.785)];part('sl5')
[blob((.17*math.cos(a),.17*math.sin(a),-.05-.1*(k%2)),.23,'hout',2,.03,k) for k,a in enumerate(np.arange(0,6.28,1.57))];bladeren((0,0,.18),.26,46,3,s=.26,op=-.3);part('sl6')
blob((0,0,0),.36,'metaal',3,0);[rbox((.355*math.cos(a)*math.cos(e),.355*math.sin(a)*math.cos(e),.355*math.sin(e)),(.03,.12*math.cos(e)+.02,.11),.01,('neon1','staal','neon2','staal','neon3')[(i+j*2)%5],(0,-e,a),1) for j,e in enumerate((-.9,-.45,0,.45,.9)) for i,a in enumerate(np.arange(0,6.28,.52))];cyl((0,0,.40),.06,.1,'z','zwart',.02,10);part('sl7')
blob((0,0,0),.30,'geelb',3,.02,2);torus((0,0,0),.50,.05,'z','snoep2',34);torus((0,0,0),.41,.03,'z','roze',30);part('sl8')
# ballon, waterton, poort
ell((0,0,0),(.38,.38,.45),'wit',28);lathe([(1e-4,.06),(.07,-.04),(1e-4,-.05)],'wit','z',(0,0,-.47),10);part('bal')
cyl((0,0,0),.34,.66,'z','blauw',.10,24);[torus((0,0,z),.345,.035,'z','geelb',24) for z in(-.20,.20)];ell((0,-.33,0),(.13,.03,.16),'wit',16);lathe([(1e-4,.13),(.05,.03),(.065,-.03),(.04,-.08),(1e-4,-.09)],'blauw','y',(0,-.36,0),12) if 0 else ell((0,-.355,-.02),(.065,.02,.08),'blauw',12);cyl((0,0,.40),.08,.16,'z','zink',.02,12);part('ton')
torus((0,0,0),.52,.09,'y','wit',40);torus((0,-.05,0),.52,.05,'y','neon1',40);[cyl((.62*math.cos(a),0,.62*math.sin(a)),.08,.14,'y','geelb',.02,10) for a in np.arange(.39,6.28,.785)];part('poort1')
torus((0,0,0),.52,.09,'y','wit',40);torus((0,-.05,0),.52,.05,'y','neon2',40);part('poort2')
# klapluik in de kleuren van een spektakel
for s in(1,-1):
    pass
for k in range(6):rbox((-.625+k*.25,0,-.68),(.245,.07,1.36),.03,('snoep1','wit')[k%2],seg=2)
rbox((0,-.05,-.68),(.5,.05,.5),.12,'geelb',seg=3);blob((0,-.09,-.68),.10,'snoep1',2,0);part('klap')
# windhaan en windzak
rbox((0,0,0),(1.0,.03,.045),.012,'goud',seg=2);c=lathe([(.12,0),(1e-4,.22)],'goud','x',(.46,0,0),4);ell((-.05,0,.24),(.22,.04,.15),'goud',18);ell((.12,0,.42),(.08,.04,.09),'goud',14);ell((.13,0,.53),(.07,.025,.05),'koraal',10);ell((-.30,0,.34),(.10,.03,.18),'goud',12);lathe([(.03,0),(1e-4,.08)],'snavel','x',(.19,0,.42),8);part('haan')
# ================= HOEDEN voor Bo =================
lathe([(.40,0),(.36,.03),(.20,.42),(1e-4,.82)],'geelb','z',seg=32);torus((0,0,.02),.385,.05,'z','roze',32)
for k in range(12):
    t=k/12;a=k*2.4;r=(.36-.36*t*.95)*.98;blob((r*math.cos(a),r*math.sin(a),.08+t*.66),.045,('blauw','koraal','wit')[k%3],1,0,0)
for k in range(9):a=k*.698;ell((.07*math.cos(a),.07*math.sin(a),.84),(.055,.055,.055),('roze','wit','blauw')[k%3],8)
part('h_feest')
def plaat(V_,F_):
    me=bpy.data.meshes.new('b');me.from_pydata(V_,[],F_);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();o=bpy.data.objects.new('b',me);sc.collection.objects.link(o);reg(o,'wit')
plaat([(-.56,0,.36),(.56,0,.36),(-.27,-.20,0),(.27,-.20,0),(-.27,.20,0),(.27,.20,0),(0,-.21,.26),(0,.21,.26)],[(0,2,6),(2,3,6),(3,1,6),(0,4,7),(4,5,7),(5,1,7),(2,3,5,4),(0,6,7),(1,6,7)]);plaat([(-.27,0,.22),(.27,0,.22),(0,-.09,.24),(0,.09,.24),(0,0,.70)],[(0,2,4),(2,1,4),(1,3,4),(3,0,4)])
tube([(0,0,.56),(0,0,.70),(0,0,.86)],.013,'hout',6);rbox((.11,0,.78),(.20,.015,.13),.006,'koraal',seg=1);part('h_boot')
lathe([(1e-4,0),(.26,0),(.34,.34),(.39,.34),(.39,.46),(.33,.46),(.31,.40),(1e-4,.40)],'japon','z',seg=30);tube([(0,0,.38),(.03,0,.60),(-.02,0,.80)],.026,'blad',8)
for k in range(8):a=k*.785;ell((-.02+.15*math.cos(a),-.03,.86+.15*math.sin(a)),(.085,.035,.085),'wit',12)
ell((-.02,-.055,.86),(.085,.05,.085),'geelb',16)
for s in(1,-1):ell((s*.14,0,.52),(.13,.05,.05),'blad2',12)
part('h_pot')
cyl((0,0,.13),.36,.24,'z','goud',.03,36);torus((0,0,.03),.365,.045,'z','wit',36)
for k in range(8):
    a=k*.785;lathe([(.13,0),(1e-4,.26)],'goud','z',(.31*math.cos(a),.31*math.sin(a),.22),4);ell((.315*math.cos(a),.315*math.sin(a),.50),(.045,.045,.045),('koraal','blauw')[k%2],12);ell((.37*math.cos(a+.39),.37*math.sin(a+.39),.14),(.05,.05,.05),('blauw','koraal')[k%2],12)
part('h_kroon')
eend((-.03,0,-.02),2.0);part('h_eend')
# meer hoeden, een nieuwe mijlpaal per wereld
cyl((0,0,.10),.35,.18,'z','wit',.05,28);ell((0,0,.22),(.42,.42,.12),'wit',26);torus((0,0,.03),.355,.04,'z','blauw',28);tube([(.30,.10,.02),(.44,.12,-.14),(.46,.12,-.32)],.035,'blauw',6);part('h_matroos')
ell((0,0,.12),(.40,.40,.34),'koraal',28);torus((0,0,.02),.39,.09,'z','wit',30);[ell((.33*math.cos(a),.33*math.sin(a),.24),(.05,.05,.05),'geelb',8) for a in np.arange(0,6.28,.785)];ell((0,0,.52),(.14,.14,.14),'wit',16);part('h_muts')
lathe([(.34,0),(.25,.44),(1e-4,.44)],'koraal','z',(0,0,0),28);torus((0,0,.02),.335,.03,'z','goud',28);tube([(0,0,.43),(.20,-.12,.45),(.33,-.18,.18)],.024,'goud',7);ell((.33,-.18,.12),(.045,.045,.09),'goud',10);part('h_fez')
for k in range(13):
    a=k*.483;c=lathe([(1e-4,0),(.10,.16),(.07,.34),(1e-4,.50)],('blad','blad2','blad3')[k%3],'z',(0,0,0),5);c.data.transform(Matrix.Translation((.31*math.cos(a),.31*math.sin(a),0))@Matrix.Rotation(.42,4,Vector((-math.sin(a),math.cos(a),0)))@Matrix.Diagonal((1,.55,1,1)))
torus((0,0,.03),.33,.05,'z','hout',24);[ell((.36*math.cos(a),.36*math.sin(a),.06),(.075,.075,.075),('roze','geelb')[i%2],10) for i,a in enumerate(np.arange(.2,6.4,1.04))];part('h_blad')
tube([(-.62,0,-.40),(-.46,0,.06),(0,0,.24),(.46,0,.06),(.62,0,-.40)],.075,'zwart',12)
for s in(1,-1):cyl((s*.66,0,-.50),.24,.20,'x','neon2',.06,24);cyl((s*.77,0,-.50),.14,.06,'x','neon1',.02,18)
part('h_koptel')
torus((0,0,.02),.36,.06,'z','metaal',30);ell((0,0,.06),(.35,.35,.22),'blauw',26)
for s in(1,-1):tube([(s*.16,0,.24),(s*.26,0,.48),(s*.22,0,.68)],.028,'metaal',7);ell((s*.22,0,.74),(.10,.10,.10),('neon1','neon3')[s>0],14)
part('h_antenne')
