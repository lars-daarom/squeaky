# ================= STRAAT =================
for i in range(-14,30):rbox((-1+i*.74,1.62,.045),(.72,.62,.13),.04,'stoep',seg=2)
for i in range(-9,20):rbox((-1+i*1.16,1.29,.05),(1.14,.14,.16),.045,'steen',seg=2)
for i in range(-9,20):rbox((-1+i*1.16,-2.02,.04),(1.14,.16,.14),.045,'steen',seg=2)
# brandkraan, bank, lantaarns, potten, brievenbus, hek
def lantaarn(x,y):
    lathe([(1e-4,0),(.20,0),(.20,.08),(.11,.14),(.085,.5),(.055,.6),(.05,3.3),(.09,3.34),(.09,3.42),(1e-4,3.42)],'teal','z',(x,y,.08),20);tube([(x,y,3.40),(x+.02,y,3.82),(x+.34,y,3.98),(x+.62,y,3.84)],.038,'teal');lathe([(.05,.10),(.10,.04),(.27,-.10),(.28,-.13),(1e-4,-.11)],'teal','z',(x+.62,y,3.72),28);blob((x+.62,y,3.58),.13,'lamp',2,0)
lantaarn(-3.1,1.52);lantaarn(10.35,1.52)
def kraan(x,y):
    lathe([(1e-4,0),(.24,0),(.24,.07),(.17,.10),(.165,.58),(.20,.60),(.20,.67),(.15,.72),(.12,.82),(.06,.88),(1e-4,.89)],'koraal','z',(x,y,.09),24);cyl((x,y-.19,.52),.085,.12,'y','zink');cyl((x+.20,y,.52),.07,.12,'x','zink');cyl((x-.20,y,.52),.07,.12,'x','zink');cyl((x,y,1.01),.05,.07,'z','zink',.02,6)
kraan(1.55,1.56)
for x in(5.28,7.12):pot(x,1.42,.10,1.15,'teal',int(x*9))
pot(3.05,1.45,.10,.95,'geel',4);pot(8.9,1.46,.10,1.0,'koraal',7)
rbox((-1.0,1.62,.46),(1.7,.42,.07),.03,'hout',seg=2);rbox((-1.0,1.84,.78),(1.7,.06,.16),.03,'hout',seg=2);rbox((-1.0,1.84,1.0),(1.7,.06,.16),.03,'hout',seg=2)
for s in(1,-1):tube([(-1+s*.7,1.45,.08),(-1+s*.7,1.47,.42),(-1+s*.7,1.80,.44),(-1+s*.7,1.90,1.1)],.035,'teal')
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
buur(10.75,5.2,6.6,1.95,'muur2','dak2',2,3,1);buur(16.4,4.6,7.9,1.95,'muur3','dak',3,2,2);buur(-10.6,4.6,5.6,2.3,'muur3','dak2',2,2,3)
# straatleven: fiets, brievenbus, tafeltje, reclamebord, melkflessen
def fiets(x,y,m):
    for s in(-.52,.52):
        torus((x+s,y,.42),.31,.03,'y','zwart',30);torus((x+s,y,.42),.05,.02,'y','staal',10)
        for k in range(5):a=k*.628;tube([(x+s-.3*math.cos(a),y,.42-.3*math.sin(a)),(x+s,y,.42),(x+s+.3*math.cos(a),y,.42+.3*math.sin(a))],.006,'staal',4)
    A,B,C,D_,E_=(x-.52,y,.42),(x-.10,y,.40),(x-.22,y,.86),(x+.36,y,.88),(x+.52,y,.42)
    for p,q_ in((A,B),(A,C),(B,C),(C,D_),(B,D_),(D_,E_)):tube([p,tuple((np.array(p)+np.array(q_))/2),q_],.028,m,8)
    rbox((x-.24,y,.93),(.26,.14,.07),.03,'hout',seg=3);tube([(x+.36,y,.88),(x+.33,y,1.04),(x+.42,y,1.08)],.02,'staal',6);tube([(x+.42,y-.2,1.06),(x+.44,y,1.10),(x+.42,y+.2,1.06)],.022,'zwart',6);cyl((x-.10,y-.03,.40),.09,.03,'y','staal',.008,16)
    rbox((x+.60,y,.98),(.30,.34,.22),.05,'hout',seg=2);bladeren((x+.60,y,1.08),.16,26,3,s=.13,op=-.1);bloem(x+.55,y-.1,1.0,'roze',.8);bloem(x+.68,y-.12,1.02,'geelb',.8)
fiets(11.9,1.52,'blauw')
rbox((-3.95,1.55,.75),(.46,.40,.92),.10,'geel');cyl((-3.95,1.55,1.21),.23,.40,'y','geel',.05,24);rbox((-3.95,1.33,1.08),(.30,.03,.06),.01,'zwart',seg=1);rbox((-3.95,1.55,.16),(.14,.14,.4),.03,'zwart',seg=2);rbox((-3.95,1.33,.78),(.26,.02,.2),.01,'wit',seg=1)
for s in(-.55,.55):cyl((14.0+s,1.45,.32),.17,.05,'z','geelb',.02,20);cyl((14.0+s,1.45,.18),.025,.30,'z','zwart',.005,8)
cyl((14.0,1.45,.62),.30,.05,'z','wit',.02,24);cyl((14.0,1.45,.34),.03,.56,'z','zwart',.005,8);cyl((14.0,1.45,1.35),.022,1.5,'z','hout',.005,8);lathe([(.80,0),(.55,.18),(.06,.34),(1e-4,.36)],'koraal','z',(14.0,1.45,1.95),12)
for k,x in enumerate((.35,.50)):lathe([(1e-4,0),(.055,0),(.055,.16),(.028,.22),(.032,.26),(1e-4,.26)],'wit','z',(x,1.60,.11),12)
boom(-4.7,3.0,2.5,1.15,11);boom(1.0,4.6,3.0,1.35,21);boom(-1.9,5.0,2.3,1.1,31);boom(12.9,1.95+3.6,5.4,1.7,41,160)
for k,x in enumerate((-5.2,-3.9,-2.7,-1.6,-.5,.6,1.7)):struik(x,2.78,.42,.60,k+50,150,(None,'roze','geelb')[k%3])
for i in range(17):rbox((-5.4+i*.46,2.22,.55),(.30,.07,.95),.07,'wit',seg=2)
for z in(.35,.78):rbox((-1.7,2.27,z),(7.7,.05,.10),.02,'wit',seg=1)
# voorgrond
q=np.random.default_rng(5)
for i in range(46):
    x=-9+q.random()*28;bloem(x,-2.5-q.random()*1.1,.0,('roze','geelb','wit')[i%3],1.1+q.random()*.6)
for i in range(16):struik(-9+i*1.9+q.random(),-3.4-q.random()*.6,.04,.34+.18*q.random(),i+80,70,(None,'wit','roze')[i%3])
for i in range(70):
    x=-9+q.random()*28;y=-4.2-q.random()*5.5;bloem(x,y,.0,('wit','geelb','roze')[i%3],.8+q.random()*.5)
for x,y,r_ in((-2.2,-5.2,.34),(4.6,-6.1,.42),(9.4,-4.9,.30),(1.9,-8.2,.36)):blob((x,y,.06),r_,'steen',2,.18,int(x*7)+90,.6)
part('straat')
# ================= VERTE: alles in een keer, weinig driehoeken =================
box(-60,70,2.05,60,-.3,-.02,'gras');box(-60,70,-20,-2.08,-.3,-.01,'gras')
for k in range(7):blob((-32+k*13+q.random()*4,30+q.random()*4,-4),10+q.random()*4,'heuvel2',4,.05,k+200,.75)
for k in range(8):blob((-28+k*9+q.random()*3,20+q.random()*3,-3),6.5+q.random()*2,'heuvel1',4,.05,k+300,.62)
cols=['muur','muur2','muur3','wit','behang3']
for k in range(20):
    x=-24+k*2.7+q.random();y=11+q.random()*4;w=1.7+q.random()*.7;hh=2.2+q.random()*2.2
    if -1<x<11.5 and False:continue
    box(x,x+w,y,y+1.5,-.1,hh,cols[k%5]);o=box(x-.12,x+w+.12,y-.1,y+1.6,hh,hh+.9,('dak','dak2')[k%2])
    for v in o.data.vertices:
        if v.co.z>hh+.5:v.co.x=x+w/2+(v.co.x-x-w/2)*.12
    for r in range(int(hh//1.1)):
        for c in range(2):box(x+w*(.18+.42*c),x+w*(.40+.42*c),y-.03,y,.55+r*1.05,1.15+r*1.05,'ruit')
for k in range(16):blob((-24+k*3.3+q.random()*2,9.5+q.random()*2,.8),1.1+q.random()*.6,('blad','blad2')[k%2],2,.12,k+400,1.15)
part('verte')
for c in((0,0,0,1.2),(1.1,.1,-.15,.9),(-1.15,.1,-.2,.85),(.45,-.1,.5,.85),(-.45,.0,.42,.75),(2.0,.1,-.35,.55),(-1.95,.1,-.35,.5)):blob(c[:3],c[3],'wolk',3,.05,int(c[0]*10)+60,.72)
part('wolk')
lathe([(1e-4,-.95),(.16,-.93),(.42,-.62),(.72,-.10),(.80,.30),(.66,.72),(.36,.94),(1e-4,1.0)],'koraal','z',seg=32)
for k in range(8):
    a=k*math.pi/4;tube([(.17*math.cos(a),.17*math.sin(a),-.93),(.735*math.cos(a),.735*math.sin(a),-.10),(.815*math.cos(a),.815*math.sin(a),.30),(.37*math.cos(a),.37*math.sin(a),.95)],.035,'wit',6)
for k in range(4):
    a=k*math.pi/2+.78;tube([(.17*math.cos(a),.17*math.sin(a),-.92),(.12*math.cos(a),.12*math.sin(a),-1.32)],.008,'donker',4)
rbox((0,0,-1.42),(.28,.28,.24),.05,'hout',seg=2);part('ballon')
