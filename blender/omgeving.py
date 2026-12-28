
def ell(c,r,mat,seg=24):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=max(6,seg//2),location=c);o=bpy.context.object;o.scale=r;bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);return reg(o,mat)
def plat(V_,F_,m,naar=(0,-1,0)):
    me=bpy.data.meshes.new('p');me.from_pydata(V_,[],F_);o=bpy.data.objects.new('p',me);sc.collection.objects.link(o)
    for p_ in me.polygons:
        if p_.normal.dot(Vector(naar))<0:p_.flip()
    return reg(o,m)
q=np.random.default_rng(W_*11)
# ================= STRAAT =================
for i in range(-14,30):rbox((-1+i*.74,1.62,.045),(.72,.62,.13),.04,'stoep',seg=2)
for i in range(-9,20):rbox((-1+i*1.16,1.29,.05),(1.14,.14,.16),.045,'steen',seg=2)
for i in range(-9,20):rbox((-1+i*1.16,-2.02,.04),(1.14,.16,.14),.045,'steen',seg=2)
# buurhuizen: minder detail, staan verder weg
def buur(x0,w,h,y,mw,md,rows,cols,seed):
    for n_ in range(int(w/.42)):rbox((x0+.2+n_*.42,y-.10,h-.17),(.14,.26,.18),.045,'wit',seg=2)
    rbox((x0+w*.7,y+1.2,h+.9),(.55,.5,1.2),.05,'steen',seg=2);rbox((x0+w*.7,y+1.2,h+1.5),(.70,.65,.14),.05,'wit',seg=2)
    box(x0,x0+w,y,y+3,0,h,mw);rbox((x0+w/2,y-.03,.35),(w+.1,.16,.7),.06,'steen2',seg=2);rbox((x0+w/2,y-.02,h),(w+.3,.5,.18),.07,'wit',seg=2)
    for i in range(int(w/.62)):rbox((x0+.31+i*w/int(w/.62),y+.15,h+.28),(w/int(w/.62)-.02,1.0,.28),.12,md,(.42,0,0),2)
    for r in range(rows):
        for c in range(cols):
            x=x0+w*(c+.5)/cols;z=1.75+r*(h-1.4)/rows+.35
            if r==0 and c==seed%cols:rbox((x,y-.04,1.0),(1.0,.14,2.0),.07,'wit',seg=2);rbox((x,y-.10,.95),(.78,.1,1.84),.06,'teal' if seed%2 else 'geel',seg=2);continue
            rbox((x,y-.03,z),(1.12,.14,1.22),.05,'wit',seg=2);rbox((x,y-.10,z),(.92,.04,1.02),.02,'ruit',seg=1);rbox((x,y-.12,z),(.045,.04,1.02),.01,'wit',seg=1);rbox((x,y-.12,z+.1),(.92,.04,.045),.01,'wit',seg=1);rbox((x,y-.12,z-.68),(1.3,.32,.1),.04,'wit',seg=2);rbox((x,y-.06,z+.70),(1.26,.2,.14),.05,'wit',seg=2);bladeren((x,y-.2,z-.60),.20,26,r*5+c,s=.15,op=-.1);bladeren((x-.3,y-.2,z-.60),.18,22,r*5+c+9,s=.15,op=-.1);bladeren((x+.3,y-.2,z-.60),.18,22,r*5+c+3,s=.15,op=-.1)
            for k in range(3):bloem(x-.32+k*.32,y-.32,z-.70,('roze','wit','geelb')[(k+c+r)%3],1.0)

def rij(n,x0,x1,f):
    for k in range(n):f(x0+(x1-x0)*(k+q.random()*.8)/n,k)
def palm(x,y,h,s,seed):
    b=.5*(1 if seed%2 else -1);pts=[(x+b*t*t,y,h*t) for t in np.linspace(0,1,7)];tube(pts,.12*s,'hout',9)
    for t in np.linspace(.08,.95,10):torus((x+b*t*t,y,h*t),.115*s,.035*s,'z','hout',10)
    tx,tz=x+b,h
    for k in range(9):
        a=k*.698+seed;L=1.5*s*(.85+.3*((k*3)%4)/3);dx,dy=math.cos(a),math.sin(a)*.8;V_=[];F_=[];n=8
        for i in range(n):
            t=i/(n-1);r_=L*t;z=tz+.34*s*math.sin(t*2.2)-.95*s*t*t;w=.26*s*math.sin(min(1,t*1.15+.12)*3.0)+.02;V_+=[(tx+dx*r_-dy*w,y+dy*r_+dx*w,z-.10*s),(tx+dx*r_,y+dy*r_,z+.03),(tx+dx*r_+dy*w,y+dy*r_-dx*w,z-.10*s)]
        for i in range(n-1):F_+=[(3*i,3*i+1,3*i+4,3*i+3),(3*i+1,3*i+2,3*i+5,3*i+4)]
        o=plat(V_,F_,('blad','blad2','blad3')[k%3],(0,0,1));d=o.modifiers.new('s','SOLIDIFY');d.thickness=.02;fin(o);bpy.ops.object.modifier_apply(modifier='s')
    for k in range(3):blob((tx+.13*s*math.cos(k*2.1),y+.13*s*math.sin(k*2.1)-.08,tz-.10*s),.10*s,'hout',2,0)
def den(x,y,h,r,seed,sneeuw=True):
    cyl((x,y,.3),.12*r+.04,.7,'z','hout',.02,10)
    for k in range(5):
        z=.45+k*h*.17;R_=r*(1-k*.17);pr=[(1e-4,h*.30),(R_*.42,h*.10),(R_,-.08*h),(R_*.6,-.03*h),(1e-4,0)];c=lathe(pr,('blad','blad2')[k%2],'z',(x,y,z),14)
        for v in c.data.vertices:
            a=math.atan2(v.co.y-y,v.co.x-x);rr_=math.hypot(v.co.x-x,v.co.y-y);v.co.z-=.10*rr_*abs(math.sin(a*3.5+k))
        if sneeuw:
            c=lathe([(1e-4,h*.31),(R_*.40,h*.125),(R_*.80,.0*h),(1e-4,.02)],'sneeuw','z',(x,y,z+.015),14)
def lolly(x,y,h,r,m1,m2,seed):
    cyl((x,y,h/2),.06,h,'z','wit',.02,10);cyl((x,y,h+r*.8),r,.26,'y',m1,.10,32);n=30;pts=[(x+r*.86*(t/n)*math.cos(t*.62),y-.15,h+r*.8+r*.86*(t/n)*math.sin(t*.62)) for t in range(2,n)];tube(pts,.055*r+.02,m2,7)
def cactus(x,y,h,seed):
    cyl((x,y,h/2),.24,h,'z','blad',.23,12);[cyl((x+.24*math.cos(a),y+.24*math.sin(a),h/2),.03,h*.86,'z','blad2',.01,5) for a in np.arange(3.3,6.3,.5)]
    for s,z,l in((1,.45,.42),(-1,.58,.34)):tube([(x,y,h*z),(x+s*.36,y,h*z+.02),(x+s*.50,y,h*z+.16),(x+s*.52,y,h*z+l*h*.6)],.13,'blad',9);blob((x+s*.52,y,h*z+l*h*.6),.13,'blad',2,0)
    for k in range(3):blob((x+.1*(k-1),y-.05,h+.02),.09,'roze',1,.1,k)
def rots(x,y,r,seed,m='steen'):blob((x,y,r*.25),r,m,2,.20,seed,.7)
def lantaarn2(x,y,m,g='lamp'):lathe([(1e-4,0),(.20,0),(.20,.08),(.11,.14),(.07,.5),(.05,3.0),(.10,3.05),(1e-4,3.06)],m,'z',(x,y,.08),16);blob((x,y,3.36),.26,g,2,0);torus((x,y,3.12),.16,.05,'z',m,16)
def bomenrij(f):
    for x,y,h in((-4.6,3.1,1),(1.0,4.7,1.15),(-1.9,5.2,.9),(12.9,5.4,1.6)):f(x,y,h)
def bol(x0,x1,n,y,m,r,sq=.6,z=0):
    for k in range(n):blob((x0+(x1-x0)*k/(n-1)+q.random()*2,y+q.random()*3,z),r*(.8+.5*q.random()),m,4,.05,k+int(y),sq)
L,R_=[(10.75,5.2,6.6,1.95,'muur2','dak2',2,3,1),(16.4,4.6,7.9,1.95,'muur3','dak',3,2,2),(-10.6,4.6,5.6,2.3,'muur3','dak2',2,2,3)],0
KB={2:[(.98,.94,.84),(.96,.56,.42),(.10,.50,.76),(.98,.60,.16)],3:[(.70,.36,.18),(.40,.58,.84),(.92,.96,1),(.92,.96,1)],4:[(.62,.84,.98),(1,.74,.40),(.96,.30,.50),(.44,.34,.92)],5:[(.98,.80,.54),(.94,.60,.42),(.20,.62,.68),(.96,.76,.24)],6:[(.72,.58,.28),(.52,.66,.36),(.18,.60,.14),(.30,.50,.14)],7:[(.20,.16,.46),(.34,.14,.42),(.10,.60,.80),(.80,.20,.60)],8:[(.84,.86,.96),(.70,.70,.90),(.44,.80,.96),(.96,.60,.36)]}[W_]
for k,c in zip(('muur2','muur3','dak','dak2'),KB):mats[k].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*c,1);M[k]=(c,*M[k][1:])
for b in L:buur(*b)
if W_==2:
    bomenrij(lambda x,y,h:palm(x,y,3.3*h,.95*h,int(x*3)+20));lantaarn2(-3.1,1.55,'wit');lantaarn2(10.35,1.55,'wit')
    for k in range(9):lathe([(1e-4,0),(.11,0),(.12,.9),(.10,.98),(1e-4,1.0)],'hout','z',(-5.6+k*1.05,2.25,0),10)
    for k in range(8):tube([(-5.6+k*1.05,2.2,.84),(-5.08+k*1.05,2.18,.66),(-4.55+k*1.05,2.2,.84)],.035,'bamboe',6)
    torus((-3.5,1.95,.62),.26,.09,'y','koraal',26);rbox((-1.0,1.70,.30),(.7,.5,.44),.05,'hout',seg=2);rbox((-1.0,1.70,.55),(.76,.56,.08),.03,'bamboe',seg=2);rbox((-.35,1.65,.24),(.5,.46,.36),.05,'bamboe',seg=2)
    for x,m in((12.2,'koraal'),(14.4,'blauw')):cyl((x,1.5,1.0),.025,1.9,'z','wit',.005,8);[plat([(x,1.5,2.35),(x+.95*math.cos(a),1.5+.95*math.sin(a),1.90),(x+.95*math.cos(a+.7854),1.5+.95*math.sin(a+.7854),1.90)],[(0,1,2)],('wit',m)[k%2],(0,0,1)) for k,a in enumerate(np.arange(0,6.28,.7854))];rbox((x+.2,1.35,.24),(1.3,.5,.08),.03,m,(0,-.12,0),2)
    for k in range(46):
        x=-9+q.random()*28;y=-2.7-q.random()*6.5;t=k%4
        if t==0:[tube([(x,y,.03),(x+.10*math.cos(a),y+.10*math.sin(a),.05),(x+.20*math.cos(a),y+.20*math.sin(a),.02)],.045,'koraal',6) for a in np.arange(0,6.28,1.2566)]
        elif t==1:ell((x,y,.05),(.15,.12,.09),('roze','wit')[k%2],14);[tube([(x-.12+.06*j,y-.10,.06),(x-.10+.05*j,y-.02,.14),(x-.08+.04*j,y+.06,.13)],.012,'steen',4) for j in range(5)]
        elif t==2:
            for j in range(6):spriet(x+j*.06,y,-.02,.28+.14*(j%3),(j-2.5)*.08,('blad2','blad3')[j%2],.03)
        else:rots(x,y,.10+.14*q.random(),k,'steen2')
    lathe([(1e-4,0),(.20,0),(.26,.36),(.24,.36),(1e-4,.30)],'koraal','z',(2.2,-3.6,0),18);ell((2.2,-3.6,.32),(.22,.22,.12),'stoep',14);ell((3.0,-3.9,.10),(.42,.36,.30),'stoep',18);rbox((3.0,-3.9,.44),(.14,.14,.16),.02,'stoep',seg=1);spriet(3.0,-3.9,.5,.3,0,'koraal',.03)
if W_==3:
    bomenrij(lambda x,y,h:den(x,y,3.6*h,1.35*h,int(x)));den(-6.8,3.6,3,1.1,2);den(-.4,3.0,1.8,.75,5);lantaarn2(-3.1,1.55,'zwart');lantaarn2(10.35,1.55,'zwart')
    for k in range(18):rbox((-5.4+k*.46,2.22,.5),(.13,.09,.95),.04,'hout',seg=2);blob((-5.4+k*.46,2.22,1.0),.11,'sneeuw',1,0,0,.7)
    for z in(.35,.75):rbox((-1.6,2.27,z),(8.0,.07,.12),.03,'hout',seg=1);rbox((-1.6,2.26,z+.08),(8.0,.10,.05),.02,'sneeuw',seg=2)
    x,y=-1.0,1.72
    ell((x,y,.42),(.44,.40,.40),'sneeuw',24);ell((x,y,.98),(.32,.30,.30),'sneeuw',22);ell((x,y,1.40),(.23,.22,.22),'sneeuw',20);lathe([(.05,0),(1e-4,.26)],'snavel','y',(x,y-.20,1.40),10);torus((x,y,1.20),.24,.065,'z','koraal',22);cyl((x,y,1.62),.27,.04,'z','zwart',.01,20);cyl((x,y,1.76),.17,.28,'z','zwart',.02,20)
    for s in(1,-1):blob((x+s*.08,y-.20,1.47),.032,'zwart',1,0);tube([(x+s*.28,y,1.02),(x+s*.5,y-.05,1.18),(x+s*.68,y-.05,1.30)],.02,'hout',5)
    for z in(.9,1.02):blob((x,y-.30,z),.035,'zwart',1,0)
    for s in(1,-1):tube([(12.0,1.5+s*.18,.10),(12.8,1.5+s*.18,.10),(13.3,1.5+s*.18,.34)],.03,'koraal',6)
    for k in range(4):rbox((12.5,1.32+k*.12,.28),(1.1,.10,.04),.015,'hout',seg=1)
    for k in range(26):x=-9+q.random()*28;y=-2.8-q.random()*6.5;blob((x,y,-.06),.35+.5*q.random(),'sneeuw',2,.12,k,.45)
    for k in range(9):den(-9+k*3.2+q.random(),-3.2-q.random()*1.6,.75,.36,k)
    for k in range(14):rots(-9+q.random()*28,-3-q.random()*6,.16+.15*q.random(),k)
if W_==4:
    bomenrij(lambda x,y,h:lolly(x,y,2.6*h,1.05*h,('snoep1','snoep2','geelb')[int(abs(x))%3],'wit',1));lolly(-.3,3.4,1.7,.62,'snoep2','wit',1);lolly(-3.2,3.6,1.9,.7,'geelb','snoep1',1);lantaarn2(-3.1,1.55,'snoep1');lantaarn2(10.35,1.55,'snoep1')
    for k in range(18):cyl((-5.4+k*.46,2.22,.5),.07,1.0,'z',('snoep1','wit')[k%2],.03,8);blob((-5.4+k*.46,2.22,1.04),.10,('geelb','snoep2')[k%2],1,0)
    x=-1.0;rbox((x,1.72,.62),(1.1,.6,.66),.08,'snoep1',seg=3);rbox((x,1.40,.62),(.9,.03,.44),.03,'wit',seg=2)
    for s in(1,-1):torus((x+s*.38,1.40,.26),.20,.045,'y','geelb',20);cyl((x+s*.5,1.72,1.35),.025,.9,'z','goud',.005,6)
    for k in range(8):plat([(x-.7+k*.175,1.38,1.72),(x-.525+k*.175,1.38,1.72),(x-.525+k*.175,1.95,2.0),(x-.7+k*.175,1.95,2.0)],[(0,1,2,3)],('snoep1','wit')[k%2],(0,-1,1))
    for k in range(22):blob((x-.36+.72*q.random(),1.72+.2*(q.random()-.5),1.02+.14*q.random()),.08,('wit','geelb')[k%3==0],1,.2,k)
    for k,m in enumerate(('snoep1','blauw','geelb','snoep2','blad2')):a=k*.5-1;ell((12.4+.34*math.sin(a)*1.4,1.5+.1*(k%2),2.1+.25*(k%2)),(.20,.20,.25),m,16);tube([(12.4+.34*math.sin(a)*1.4,1.5,1.88),(12.4+.2*a*.4,1.5,1.2),(12.4,1.5,.5)],.008,'wit',4)
    rbox((12.4,1.5,.32),(.4,.4,.4),.06,'geelb',seg=2)
    for k in range(60):
        x=-9+q.random()*28;y=-2.6-q.random()*6.8;t=k%5
        if t==0:lolly(x,y,.42,.20,('snoep1','snoep2','geelb')[k%3],'wit',k)
        elif t==1:blob((x,y,.06),.16,('blauw','geelb','snoep1','snoep2')[k%4],2,0,0,.8);blob((x,y,.14),.11,'wit',1,0,0,.5)
        elif t==2:tube([(x,y,-.05),(x,y,.40),(x+.06,y,.52),(x+.17,y,.50),(x+.20,y,.40)],.045,('snoep1','wit')[k%2],7)
        else:bloem(x,y,0,('wit','geelb','snoep1')[k%3],1.5)
if W_==5:
    bomenrij(lambda x,y,h:palm(x,y,3.0*h,.95*h,int(x*5)+9));cactus(-3.0,3.0,1.9,1);cactus(.0,3.4,1.4,2);lantaarn2(-3.1,1.55,'goud');lantaarn2(10.35,1.55,'goud')
    for x,s,m in((-1.5,1.0,'japon'),(-.95,.72,'blauw'),(-.5,.55,'geel'),(12.0,.9,'blauw'),(12.6,.6,'japon')):lathe([(1e-4,0),(.16*s,0),(.32*s,.30*s),(.30*s,.55*s),(.15*s,.72*s),(.20*s,.84*s),(.16*s,.86*s),(1e-4,.70*s)],m,'z',(x,1.65,.10),20);torus((x,1.65,.10+.40*s),.31*s,.03*s,'z','geelb',20)
    for k in range(5):rbox((13.7+.0*k,1.45,.12+k*.09),(1.0-.04*k,.6,.08),.03,('koraal','geelb','blauw','japon','paars')[k],seg=2)
    for k in range(12):rbox((-5.6+k*.72,2.4,.34),(.68,.24,.62+.1*(k%2)),.08,('steen','steen2')[k%2],seg=2)
    for k in range(48):
        x=-9+q.random()*28;y=-2.7-q.random()*6.6;t=k%4
        if t==0:cactus(x,y,.45+.3*q.random(),k)
        elif t==1:rots(x,y,.14+.24*q.random(),k,('steen','steen2')[k%2])
        elif t==2:blob((x,y,.02),.7+.5*q.random(),'gras',2,.05,k,.12)
        else:
            for j in range(6):spriet(x+j*.05,y,-.02,.24+.12*(j%3),(j-2.5)*.09,('blad3','blad2')[j%2],.025)
if W_==6:
    bomenrij(lambda x,y,h:boom(x,y,3.0*h,1.45*h,int(x*7)+60));palm(-3.1,3.2,2.4,.8,3);palm(.2,3.4,2.1,.75,4);lantaarn2(-3.1,1.55,'hout');lantaarn2(10.35,1.55,'hout')
    for k in range(20):cyl((-5.6+k*.42,2.3,.55+.1*(k%3)),.09,1.1+.2*(k%3),'z',('bamboe','bamboe2')[k%2],.03,8)
    for z in(.5,.9):cyl((-1.6,2.22,z),.05,8.4,'x','hout',.01,8)
    for x,h in((-1.1,1.5),(12.6,1.9)):
        rbox((x,1.72,h*.45),(.8,.6,h*.9),.12,'steen',seg=3);rbox((x,1.72,h*.95),(1.0,.75,.22),.08,'steen2',seg=3)
        for s in(1,-1):rbox((x+s*.18,1.40,h*.62),(.18,.06,.14),.04,'zwart',seg=2)
        rbox((x,1.40,h*.36),(.42,.06,.12),.04,'zwart',seg=2);blob((x,1.38,h*.50),.09,'steen2',1,0);bladeren((x,1.6,h+.1),.36,40,3,s=.22,op=-.1)
    def paddo(x,y,s,m):lathe([(1e-4,0),(.10*s,0),(.07*s,.3*s),(1e-4,.34*s)],'wit','z',(x,y,-.02),12);ell((x,y,.34*s),(.26*s,.26*s,.17*s),m,18);[blob((x+.17*s*math.cos(a),y+.17*s*math.sin(a),.44*s),.045*s,'wit',1,0) for a in(3.6,4.5,5.6)]
    for k in range(54):
        x=-9+q.random()*28;y=-2.6-q.random()*6.8;t=k%4
        if t==0:paddo(x,y,.7+.7*q.random(),('koraal','geel','roze')[k%3])
        elif t==1:struik(x,y,.02,.26+.2*q.random(),k,50,('roze','geelb')[k%2])
        elif t==2:
            for j in range(7):a=j*.9;L_=.5+.2*(j%3);plat([(x,y,.02),(x+.10+L_*.5*math.cos(a),y+L_*.4*math.sin(a),.34),(x+L_*math.cos(a),y+L_*.8*math.sin(a),.16),(x-.06+L_*.5*math.cos(a),y+.1+L_*.4*math.sin(a),.34)],[(0,1,2,3)],('blad','blad2','blad3')[j%3],(0,-.5,1))
        else:bloem(x,y,0,('roze','geelb','wit')[k%3],1.9)
if W_==7:
    for x,y,h in((-4.6,3.1,1),(1.0,4.2,1.1),(-1.9,4.4,.9)):
        cyl((x,y,1.3*h),.07,2.6*h,'z','zwart',.02,8)
        for k in range(4):torus((x,y,1.7*h+k*.42),.62*h-.12*k,.05,'z',('neon1','neon2','neon3')[(k+int(abs(x)))%3],26)
    lantaarn2(-3.1,1.55,'zwart','neon2');lantaarn2(10.35,1.55,'zwart','neon1')
    for x,m,g in((-1.2,'blauw','neon1'),(12.4,'paars','neon2')):
        rbox((x,1.70,.95),(.86,.62,1.70),.08,m,seg=3);rbox((x-.08,1.38,1.10),(.56,.04,1.10),.04,g,seg=2);[rbox((x-.08+(j%3-1)*.16,1.35,.75+(j//3)*.30),(.10,.04,.20),.02,('koraal','geelb','blad2','snoep2')[j%4],seg=1) for j in range(9)];rbox((x+.31,1.38,1.0),(.10,.04,.6),.02,'zwart',seg=1)
    cyl((14.4,1.45,1.5),.05,2.9,'z','zwart',.01,8);rbox((14.4,1.40,2.9),(.34,.26,.92),.08,'zwart',seg=2);[blob((14.4,1.28,3.2-.29*k),.10,('koraal','geelb','neon1')[k],2,0) for k in range(3)]
    for k in range(10):rbox((-5.5+k*.88,2.3,.5),(.08,.08,.9),.02,'zwart',seg=1);rbox((-5.06+k*.88,2.3,.72),(.80,.05,.06),.02,('neon1','neon2')[k%2],seg=1) if k<9 else None
    for k in range(9):rbox((-9+k*3.2,-3.3,.16),(2.2,.7,.36),.07,'steen2',seg=2);rbox((-9+k*3.2,-3.67,.24),(2.0,.04,.05),.015,('neon1','neon2','neon3')[k%3],seg=1);[bladeren((-9.7+k*3.2+j*.7,-3.3,.42),.26,34,k*3+j,s=.18,op=-.1) for j in range(3)]
    for k in range(12):rbox((-10+k*2.6,-5.6,.005),(1.4,.16,.02),.005,'geelb',seg=1)
    for k in range(3):rbox((-10+k*12,-7.6,.005),(11.6,.10,.02),.005,'wit',seg=1)
if W_==8:
    for x,y,h in((-4.6,3.2,1),(1.0,4.4,1.1),(-1.9,4.6,.8)):
        cyl((x,y,1.0*h),.06,2.0*h,'z','metaal',.02,8)
        for k in range(3):lathe([(1e-4,.34),(.5*h-.1*k,.10),(.52*h-.1*k,.0),(1e-4,.02)],('blad','blad3','blad2')[k],'z',(x,y,1.2*h+k*.55),18)
    lantaarn2(-3.1,1.55,'metaal','neon1');lantaarn2(10.35,1.55,'metaal','neon1')
    for k in range(9):cyl((-5.6+k*1.05,2.25,.45),.05,.9,'z','wit',.01,8);tube([(-5.6+k*1.05,2.25,.8),(-5.08+k*1.05,2.25,.8),(-4.55+k*1.05,2.25,.8)],.025,'koraal',5) if k<8 else None
    # maanwagen
    x=-1.0;rbox((x,1.68,.52),(1.3,.6,.24),.08,'wit',seg=3);[torus((x+dx,1.42,.26),.17,.085,'y','zwart',18) for dx in(-.45,0,.45)];rbox((x+.2,1.7,.78),(.5,.4,.3),.08,'geelb',seg=3);tube([(x-.45,1.7,.6),(x-.45,1.7,1.0),(x-.42,1.7,1.3)],.02,'metaal',6);lathe([(1e-4,0),(.16,.05),(.25,.16),(1e-4,.06)],'wit','z',(x-.42,1.7,1.28),16)
    # raket
    x=13.0;y=3.4;lathe([(.42,.5),(.62,1.0),(.70,2.2),(.60,3.3),(.32,4.2),(1e-4,4.75)],'wit','z',(x,y,0),30);lathe([(.45,3.75),(.32,4.2),(1e-4,4.77)],'koraal','z',(x,y,.02),30);cyl((x,y-.62,2.6),.24,.16,'y','geelb',.04,22);cyl((x,y-.68,2.6),.17,.10,'y','ruit',.02,20)
    for a in(.4,2.74,4.71):rbox((x+.72*math.cos(a),y+.72*math.sin(a),.62),(.5,.16,1.1),.07,'koraal',(0,-.35*math.cos(a),a if a<4 else 1.57),3)
    for k in range(20):
        x=-9+q.random()*28;y=-3-q.random()*6.4;r=.30+.5*q.random();torus((x,y,.0),r,.09+.05*q.random(),'z','steen2',22,1,.8);ell((x,y,-.02),(r*.93,r*.75,.03),'steen',18)
    for k in range(26):rots(-9+q.random()*28,-2.7-q.random()*6.6,.08+.20*q.random(),k,('steen','steen2')[k%2])
    for k in range(9):
        x=-9+q.random()*28;y=-3-q.random()*5
        for j in range(4):lathe([(1e-4,0),(.09,.04),(.07,.34),(1e-4,.52)],('neon1','blad3')[k%2],'z',(x+.12*math.cos(j*1.7),y+.1*math.sin(j*1.7),-.02),5)
part('straat')
# ================= VERTE =================
q=np.random.default_rng(W_)
if W_==2:
    box(-60,70,2.05,8.2,-.3,-.02,'gras');box(-60,70,8.2,75,-.4,-.10,'zee');box(-60,70,7.9,8.5,-.12,-.015,'schuim');box(-60,70,-20,-2.08,-.3,-.01,'gras')
    for k in range(16):x=-30+k*4+q.random()*2;y=12+q.random()*22;rbox((x,y,-.06),(2.4+q.random()*2,.12,.05),.02,'schuim',seg=1)
    for x,y,s,m in((-6,20,1.3,'koraal'),(4,27,1.6,'geelb'),(15,23,1.5,'wit'),(26,30,1.8,'roze'),(-18,28,1.6,'wit')):lathe([(1e-4,0),(.35*s,.02),(.55*s,.42*s),(1e-4,.42*s)],'wit','z',(x,y,-.1),14,2.4,1);cyl((x,y,1.9*s),.04*s,3*s,'z','hout',.01,6);plat([(x+.1*s,y,.65*s),(x+1.15*s,y,.65*s),(x+.1*s,y,3.3*s)],[(0,1,2)],m);plat([(x-.1*s,y,.75*s),(x-.8*s,y,.75*s),(x-.1*s,y,2.8*s)],[(0,1,2)],'wit')
    x,y=-9,24;[cyl((x,y,.9+k*1.5),1.25-.12*k,1.5,'z',('wit','koraal')[k%2],.02,24) for k in range(5)];cyl((x,y,8.3),.95,.25,'z','zwart',.05,24);cyl((x,y,8.9),.6,1.0,'z','lamp',.05,20);lathe([(.85,0),(1e-4,.9)],'koraal','z',(x,y,9.4),24);blob((x,y,-.4),3.2,'steen',3,.12,3,.4)
    bol(-40,60,8,48,'heuvel2',7,.35,-1)
if W_==3:
    box(-60,70,2.05,70,-.3,-.02,'gras');box(-60,70,-20,-2.08,-.3,-.01,'gras')
    for k in range(9):
        x=-34+k*8.5+q.random()*3;y=32+q.random()*8;h=13+q.random()*9;r=7+q.random()*3;m_=16;V_=[(x+(q.random()-.5),y,h)];ring=[]
        for lv_,(rr_,zz_) in enumerate(((.34,.66),(1,0))):
            for j in range(m_):a=j*6.283/m_;V_.append((x+r*rr_*math.cos(a)*(1+.18*math.sin(j*2.6+k)),y+r*rr_*math.sin(a)*.8,h*zz_*(1+(.14*math.sin(j*3.1+k) if lv_==0 else 0))-1))
        F1=[(0,1+j,1+(j+1)%m_) for j in range(m_)];F2=[(1+j,1+m_+j,1+m_+(j+1)%m_,1+(j+1)%m_) for j in range(m_)]
        for F_,m in((F1,'sneeuw'),(F2,('heuvel1','heuvel2')[k%2])):
            o=plat(V_,F_,m)
            for p_ in o.data.polygons:
                if p_.normal.dot(p_.center-Vector((x,y,2)))<0:p_.flip()
    bol(-30,45,8,17,'gras',6,.5,-2)
    for k in range(20):den(-24+k*2.8+q.random(),9+q.random()*7,2.4+q.random()*1.6,1.0,k,k%2==0)
if W_==4:
    box(-60,70,2.05,70,-.3,-.02,'gras');box(-60,70,-20,-2.08,-.3,-.01,'gras');bol(-32,48,7,32,'heuvel2',10,.7,-4);bol(-28,44,8,21,'heuvel1',6.5,.6,-3)
    for k in range(9):
        x=-22+k*5+q.random()*2;y=11+q.random()*4;h=1.7+q.random();r=1.3+q.random()*.5;n=12
        for j in range(n):a0,a1=j*6.283/n,(j+1)*6.283/n;m=('snoep1','wit') if k%2 else ('snoep2','wit');P=[(x+r*math.cos(a),y+r*math.sin(a),z_) for z_ in(0,h) for a in(a0,a1)]+[(x,y,h+1.5)];o=plat([P[0],P[1],P[3],P[2],P[4]],[(0,1,2,3),(3,2,4)],m[j%2]);[p_.flip() for p_ in o.data.polygons if p_.normal.dot(p_.center-Vector((x,y,1)))<0]
        blob((x,y,h+1.55),.16,'geelb',1,0)
if W_==5:
    box(-60,70,2.05,70,-.3,-.02,'gras');box(-60,70,-20,-2.08,-.3,-.01,'gras');bol(-36,52,9,30,'heuvel1',9,.42,-1.5);bol(-30,46,8,17,'heuvel2',6,.32,-.8)
    for x,y,s in((-7,24,7),(3,30,9),(20,27,8),(-20,30,8)):
        for k in range(7):t=k/7;w=s*(1-t);box(x-w,x+w,y-w,y+w,s*1.15*t-.3,s*1.15*(t+1/7)-.3,('steen2','steen')[k%2])
    for k in range(10):palm(-22+k*4.6+q.random()*2,9.5+q.random()*4,2.4+q.random(),.8,k)
if W_==6:
    box(-60,70,2.05,70,-.3,-.02,'gras');box(-60,70,-20,-2.08,-.3,-.01,'gras');bol(-34,50,8,34,'heuvel2',11,.85,-3);bol(-30,46,10,20,'heuvel1',6.5,.8,-2)
    x,y=4.5,24
    for k in range(6):box(x-5+k*.75,x+5-k*.75,y+k*.5,y+6,k*1.15-.3,(k+1)*1.15-.3,('steen','steen2')[k%2])
    box(x-1.4,x+1.4,y+3,y+5,6.6,8.4,'steen');box(x-.45,x+.45,y+2.95,y+3,6.6,7.8,'zwart');box(x-1.9,x+1.9,y+2.7,y+5.2,8.4,8.8,'steen2')
    box(-12.6,-10.2,20,20.4,-.2,9.5,'zee');[box(-12.4+k*.7,-12.1+k*.7,19.9,20,-.2,9.4,'schuim') for k in range(3)];blob((-11.4,19.4,0),1.7,'schuim',2,.2,3,.5)
    for k in range(16):boom(-24+k*3.4+q.random()*2,9.5+q.random()*4,2.2+q.random(),1.3,k+300,60)
if W_==7:
    box(-60,70,2.05,70,-.3,-.02,'gras');box(-60,70,-20,-2.08,-.3,-.01,'gras')
    for k in range(30):
        x=-30+k*2.3+q.random();rij_=k%2;y=(13,22)[rij_]+q.random()*3;w=1.9+q.random()*1.3;h=(5,9)[rij_]+q.random()*7;m=('heuvel1','heuvel2','muur2','muur3')[k%4];box(x,x+w,y,y+2,-.1,h,m);g=('neon1','neon2','neon3','ruit','ruit')[k%5]
        for r in range(int(h//.95)-1):
            for c in range(3):
                if q.random()<.62:box(x+w*(.12+.29*c),x+w*(.30+.29*c),y-.03,y,.7+r*.95,1.25+r*.95,g if q.random()<.35 else 'ruit')
        if k%3==0:box(x+w*.1,x+w*.9,y-.05,y,h-.35,h-.2,g);cyl((x+w/2,y+1,h+.9),.05,1.8,'z','zwart',.01,5)
if W_==8:
    box(-60,70,2.05,70,-.3,-.02,'gras');box(-60,70,-20,-2.08,-.3,-.01,'gras');bol(-34,50,9,34,'heuvel2',8,.4,-1.5);bol(-30,46,9,19,'heuvel1',5,.36,-1)
    for x,y,r in((-8,15,2.0),(1.5,18,2.6),(18,16,2.2),(25,20,2.8)):lathe([(r*math.sin(t),r*.9*math.cos(t)) for t in np.linspace(1.57,.02,12)],'muur2','z',(x,y,0),26);torus((x,y,.1),r,.2,'z','wit',26);[cyl((x+r*.8*math.sin(a),y-r*.85*math.cos(a),r*.42),.24,.1,'y','lamp',.02,12) for a in(-.6,0,.6)]
    # aarde en een ringplaneet aan de hemel
    x,y,z=-7,55,24;ell((x,y,z),(4.2,4.2,4.2),'blauw',36);[blob((x+3.9*math.sin(a)*math.cos(e),y-3.9*math.cos(a)*math.cos(e),z+3.9*math.sin(e)),r_,'blad2',2,.3,i,.7) for i,(a,e,r_) in enumerate(((-.5,.4,1.3),(.3,-.3,1.2),(.6,.7,.8),(-.8,-.5,.9),(.0,.1,.7)))]
    x,y,z=20,58,27;ell((x,y,z),(2.4,2.4,2.3),'geelb',30);torus((x,y,z),3.7,.28,'z','roze',44,1,.5)
part('verte')
if W_==8:rots(0,0,.8,3,'steen')
else:
    for c in((0,0,0,1.2),(1.1,.1,-.15,.9),(-1.15,.1,-.2,.85),(.45,-.1,.5,.85),(-.45,.0,.42,.75),(2.0,.1,-.35,.55),(-1.95,.1,-.35,.5)):blob(c[:3],c[3],'wolk',3,.05,int(c[0]*10)+60,.72)
part('wolk')
if W_ in(2,7):
    ell((0,0,0),(1.5,.55,.60),('koraal','neon2')[W_==7] if W_==2 else 'paars',30);[ell((0,0,0),(1.52,.20,.605),'wit',30)];rbox((0,0,-.72),(.7,.28,.24),.09,'geelb',seg=3)
    for a in(0,1.571,3.14,4.712):rbox((-1.32,.42*math.cos(a),.42*math.sin(a)),(.5,.08 if a in(0,3.14) else .08,.5) if a not in(0,3.14) else (.5,.5,.08),.03,'geelb',seg=2)
elif W_==8:
    ell((0,0,0),(1.25,1.0,.24),'metaal',32);ell((0,0,.20),(.55,.5,.42),'neon1',24);[blob((1.05*math.cos(a),.85*math.sin(a),-.06),.10,'neon3',1,0) for a in np.arange(0,6.28,.7)]
elif W_==5:
    n=14;V_=[];F_=[]
    for i in range(n+1):x=-1.3+2.6*i/n;z=.12*math.sin(x*3.2);V_+=[(x,-.6,z),(x,.6,z)]
    F_=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)];o=plat(V_,F_,'paars',(0,0,1));d=o.modifiers.new('s','SOLIDIFY');d.thickness=.08;fin(o);bpy.ops.object.modifier_apply(modifier='s');rbox((0,-.0,.09),(1.6,.7,.05),.02,'geelb',(0,0,0),1);[blob((s*1.3,y_,0),.08,'geelb',1,0) for s in(1,-1) for y_ in(-.55,0,.55)];lathe([(1e-4,0),(.26,0),(.30,.2),(.12,.42),(1e-4,.44)],'blauw','z',(.1,0,.1),16)
else:
    m=('koraal','koraal','snoep2','koraal')[W_%4] if W_!=6 else 'geelb';lathe([(1e-4,-.95),(.16,-.93),(.42,-.62),(.72,-.10),(.80,.30),(.66,.72),(.36,.94),(1e-4,1.0)],m,'z',seg=32)
    for k in range(8):a=k*math.pi/4;tube([(.17*math.cos(a),.17*math.sin(a),-.93),(.735*math.cos(a),.735*math.sin(a),-.10),(.815*math.cos(a),.815*math.sin(a),.30),(.37*math.cos(a),.37*math.sin(a),.95)],.035,'wit',6)
    for k in range(4):a=k*math.pi/2+.78;tube([(.17*math.cos(a),.17*math.sin(a),-.92),(.14*math.cos(a),.14*math.sin(a),-1.1),(.12*math.cos(a),.12*math.sin(a),-1.32)],.008,'donker',4)
    rbox((0,0,-1.42),(.28,.28,.24),.05,'hout',seg=2)
part('ballon')
if W_==4:
    # reuzenrad, draait in het spel
    for y_ in(-.5,.5):torus((0,y_,0),4.6,.10,'y','snoep1',48);torus((0,y_,0),3.0,.06,'y','wit',40)
    for k in range(12):a=k*math.pi/6;tube([(0,0,0),(2.3*math.cos(a),0,2.3*math.sin(a)),(4.6*math.cos(a),0,4.6*math.sin(a))],.06,'wit',5);ell((4.75*math.cos(a),0,4.75*math.sin(a)),(.62,.62,.58),('geelb','blauw','snoep2','blad2')[k%4],16)
    cyl((0,-.4,0),.7,.8,'y','geelb',.1,24);part('draai')
