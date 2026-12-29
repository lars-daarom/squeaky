
# ================= HUIS =================
TOP=CF['top'];D=CF['deco'];ST=CF.get('stijl','');SP=CF.get('spel',{});DK=CF['dak'];LIJST=DK in('pannen','mansard','plat','kasteel','neon')
def gevel():
    xs=sorted({X0,X1}|{v for a,b,k in WIN for v in(a-WW*k/2,a+WW*k/2)});zs=sorted({1.30,TOP}|{v for a,b,k in WIN for v in(b-WH*k/2,b+WH*k/2)})
    for i in range(len(zs)-1):
        st=None
        for j in range(len(xs)-1):
            cx,cz=(xs[j]+xs[j+1])/2,(zs[i]+zs[i+1])/2;gat=any(abs(cx-a)<WW*k/2 and abs(cz-b)<WH*k/2 for a,b,k in WIN)
            if not gat and st is None:st=xs[j]
            if gat and st is not None:box(st,xs[j],FY,FY+.22,zs[i],zs[i+1],'muur');st=None
        if st is not None:box(st,X1,FY,FY+.22,zs[i],zs[i+1],'muur')
gevel();box(X0,X0+.2,FY+.2,FY+3,0,TOP,'muur');box(X1-.2,X1,FY+.2,FY+3,0,TOP,'muur')
rng=np.random.default_rng(NR+2)
for row in range(3):
    x=X0-.04
    while x<X1-.02:
        w=min(.86+.30*rng.random(),X1+.04-x);w=w if X1+.04-x-w>.25 else X1+.04-x
        rbox((x+w/2,FY-.02,.22+row*.42),(w-.05,.26,.39),.085,('steen','steen2')[int(rng.random()<.25)],seg=3);x+=w
rbox((6.2,FY-.05,1.36),(7.16,.34,.12),.05,'wit')
for s,x in((1,X0+.12),(-1,X1-.12)):
    for k in range(int((TOP-1.5)/.42)):
        w=.46 if k%2 else .30
        if ST in('','planken'):rbox((x+s*(w/2-.17),FY+.0,1.64+k*.42),(w,.14,.38),.05,'wit',seg=2)
        elif ST=='metaal':rbox((x,FY-.02,1.64+k*.42),(.34,.18,.38),.05,('metaal','wit')[k%2],seg=2);cyl((x,FY-.13,1.64+k*.42),.05,.05,'y','staal',.01,8)
if ST in('snoep','bamboe','vakwerk','neonwand'):
    for x in(X0+.08,X1-.08):
        if ST=='snoep':
            cyl((x,FY-.06,(1.42+TOP)/2),.15,TOP-1.42,'z','wit',.04,16)
            for z in np.arange(1.55,TOP-.1,.34):torus((x,FY-.06,z),.135,.055,'z',('snoep1','snoep2')[NR%2],16)
        if ST=='bamboe':
            for dx in(-.10,.10):
                cyl((x+dx,FY-.05,(1.4+TOP)/2),.095,TOP-1.4,'z','bamboe',.02,12)
                for z in np.arange(1.7+abs(dx)*2,TOP,.7):torus((x+dx,FY-.05,z),.09,.025,'z','bamboe2',12)
        if ST=='vakwerk':rbox((x,FY-.03,(1.42+TOP)/2),(.26,.16,TOP-1.42),.04,'hout',seg=2)
        if ST=='neonwand':rbox((x,FY-.02,(1.42+TOP)/2),(.24,.16,TOP-1.42),.05,'steen2',seg=2);rbox((x,FY-.12,(1.6+TOP)/2),(.06,.06,TOP-1.9),.025,('neon1','neon2','neon3')[NR%3],seg=2)
from werelden import puzzel as _pz
_lv={};_pz(_lv,(W_-1)*10+NR-1,'ABCDEFGHEG'[NR-1] if W_==1 else __import__('werelden').WR[W_-1]['levels'][NR-1][1]);MECH=[q for f in(_lv.get('fases') or [_lv.get('pz')]) if f for m in f['m'] for q in m.get('ps',[m['p']])]
def vrij(x,z,m=0):return all(math.hypot(x-a,z-b)>.85+m for a,b in MECH) and z<TOP-.35 and all(abs(x-a)>WW*k/2+.36+m or abs(z-b)>WH*k/2+.40+m for a,b,k in WIN) and not(abs(x-6.2)<.75+m and z<2.4+m) and all(abs(z-l)>.2 for l in CF.get('lijn',[])) and not('rad' in CF and math.hypot(x-CF['rad'][0],z-CF['rad'][1])<.95)
q=np.random.default_rng(NR*13)
SL=[(p[0],p[1]) for p in SP.get('slinger',[])]
def stroken(z,m,hh,dik=.014,eind=.32):
    st=X0+eind
    for a,b,k in sorted(WIN)+[(X1+.6,99,1)]:
        if abs(z-b)<WH*k/2+.36+hh/2 or b==99:
            e=min(X1-eind,a-WW*k/2-.20)
            if z<2.42 and st<6.86 and e>5.54:
                if 5.54-st>.12:box(st,5.54,FY-dik,FY,z-hh/2,z+hh/2,m)
                st=6.86
            if e-st>.12:box(st,e,FY-dik,FY,z-hh/2,z+hh/2,m)
            st=a+WW*k/2+.20
if ST=='planken':
    for z in np.arange(1.62,TOP-.1,.30):stroken(z,'baksteen',.035,.02)
elif ST=='vakwerk':
    for z in sorted({round(b-WH*k/2-.42,2) for a,b,k in WIN if b-WH*k/2-.42>1.7}):stroken(z,'hout',.17,.06,.2)
    for x in np.arange(3.6,9.2,.62):
        for z in np.arange(1.95,TOP-.5,1.0):
            if vrij(x,z,.02) and vrij(x,z+.4,.02) and vrij(x,z-.3,.02):rbox((x,FY-.02,z),(.10,.08,.86),.02,'hout',(0,(.5,-.5)[int(x*2)%2],0),1)
elif ST=='snoep':
    for n_ in range(70):
        x=3.1+q.random()*6.2;z=1.7+q.random()*(TOP-2.2)
        if vrij(x,z,-.08):rbox((x,FY-.0,z),(.20,.07,.07),.034,('snoep1','snoep2','geelb','wit','blauw')[n_%5],(0,q.random()*3,0),2)
elif ST=='adobe':
    for x in np.arange(3.05,9.5,.62):cyl((x,FY-.16,TOP-.45),.075,.42,'y','hout',.02,10)
    for n_ in range(26):
        x=3.1+q.random()*6.2;z=1.7+q.random()*(TOP-2.6)
        if vrij(x,z,-.05):rbox((x,FY+.01,z),(.18+.2*q.random(),.05,.09),.03,'baksteen',seg=2)
elif ST=='bamboe':
    for x in np.arange(3.12,9.4,.21):
        z0=1.45
        stuk=sorted([(b-WH*k/2-.30,b+WH*k/2+.36) for a,b,k in WIN if abs(x-a)<WW*k/2+.24]+([(0,2.4)] if abs(x-6.2)<.72 else []))+[(TOP-.05,99)]
        for lo_,hi_ in stuk:
            if lo_-z0>.12:cyl((x,FY+.02,(z0+lo_)/2),.098,lo_-z0,'z',('bamboe','baksteen','bamboe')[int(x*10)%3],.02,8)
            z0=max(z0,hi_)
elif ST=='neonwand':
    for x in np.arange(3.5,9.2,.72):
        for z in np.arange(1.95,TOP-.4,.72):
            if vrij(x,z,.0):rbox((x,FY-.0,z),(.64,.05,.64),.03,'baksteen',seg=1)
    for a,b,k in WIN:
        g=('neon1','neon2','neon3')[(NR+int(a))%3]
        for s in(1,-1):rbox((a+s*(WW*k/2+.25),FY-.08,b),(.06,.14,WH*k+.50),.025,g,seg=2);rbox((a,FY-.10,b+s*(WH*k/2+.46)),(WW*k+.56,.14,.06),.025,g,seg=2) if s>0 else None
elif ST=='metaal':
    for x in np.arange(3.5,9.2,.9):
        for z in np.arange(2.0,TOP-.4,.9):
            if vrij(x,z,.05):
                rbox((x,FY-.0,z),(.82,.06,.82),.06,('baksteen','muur')[int(x+z)%2],seg=2)
                for s in(1,-1):
                    for t in(1,-1):cyl((x+s*.33,FY-.04,z+t*.33),.035,.03,'y','staal',.008,8)
elif 'strepen' in D:
    for z in np.arange(1.75,TOP-.2,.62):
        st=X0+.32
        for a,b,k in sorted(WIN)+[(X1+.6,99,1)]:
            if abs(z-b)<WH*k/2+.36 or b==99:
                e=min(X1-.32,a-WW*k/2-.20)
                if e-st>.15:box(st,e,FY-.014,FY,z-.10,z+.10,'baksteen')
                st=a+WW*k/2+.20
elif 'tegels' in D:
    for x in np.arange(3.2,9.4,.31):
        for z in np.arange(1.7,TOP-.3,.31):
            if vrij(x,z,-.05) and (int(round((x-3.2)/.31))+int(round((z-1.7)/.31)))%2==0:rbox((x,FY-.0,z),(.285,.05,.285),.02,'baksteen',seg=1)
else:
    for n_ in range(16):
        cx=3.3+q.random()*5.9;cz=1.8+q.random()*(TOP-2.2)
        for dz in(-.15,0,.15):
            for dx in(-.32,0,.32):
                x=cx+dx*.8+(.13 if dz==0 else 0);z=cz+dz
                if q.random()<.66 and vrij(x,z):rbox((x,FY+.01,z),(.255,.07,.115),.03,'baksteen',seg=2)
for i,(a,b,k) in enumerate(WIN):
    w,h=WW*k,WH*k
    for s in(1,-1):
        rbox((a+s*(w/2+.07),FY-.05,b),(.17,.28,h+.30),.055,'kozijn');rbox((a,FY-.05,b+s*(h/2+.07)),(w+.30,.28,.17),.055,'kozijn')
        box(a+s*w/2-(.06 if s>0 else 0),a+s*w/2+(0 if s>0 else .06),FY+.02,FY+.24,b-h/2,b+h/2,'wit')
    rbox((a,FY-.045,b),(.05,.10,h),.018,'kozijn',seg=2)
    rbox((a,FY-.13,b-h/2-.21),(w+.50,.44,.13),.055,'wit');rol=i in CF.get('luik',[])
    if rol:rbox((a,FY-.16,b+h/2+.27),(w+.44,.50,.34),.12,'deur');rbox((a,FY-.42,b+h/2+.27),(w+.2,.02,.07),.01,'wit',seg=1)
    else:
        rbox((a,FY-.05,b+h/2+.25),(w+.44,.28,.18),.07,'wit');rbox((a,FY-.10,b+h/2+.28),(.26,.30,.30),.06,'wit',seg=3)
    for s in(1,-1):rbox((a+s*.62*k,FY-.06,b-h/2-.33),(.13,.24,.14),.045,'wit',seg=3)
    if 'luiken' in D:
        for s in(1,-1):rbox((a+s*(w/2+.42),FY-.03,b),(.42,.08,h+.1),.03,'deur',seg=2)
    laag=b<4 and 'luifels' not in D
    if ('bakken' in D and laag) or ('bakken2' in D and i%2==0):
        z=b-h/2-.40;rbox((a,FY-.34,z),(w+.1,.26,.24),.05,'deur',seg=3);rbox((a,FY-.34,z+.13),(w+.16,.31,.06),.025,'wit',seg=2)
        for n_ in range(7):
            x=a-w/2+.12+n_*(w-.24)/6;bladeren((x,FY-.36,z+.15),.13,16,i*9+n_,s=.11,op=-.1)
            if n_%2==0:bloem(x,FY-.44,z+.10,('roze','geelb','wit')[(n_//2+i)%3],.62)
    # kamer
    m='behang%d'%(1+(i//2)%3);y1=FY+1.75;rx=min(1.28,1.2*k+.05);z0=b-min(1.0,h/2+.25);z1=b+h/2+.25
    box(a-rx,a+rx,y1,y1+.05,z0,z1,m);box(a-rx-.05,a-rx,FY+.22,y1,z0,z1,m);box(a+rx,a+rx+.05,FY+.22,y1,z0,z1,m);box(a-rx,a+rx,FY+.22,y1,z0-.05,z0,'hout');box(a-rx,a+rx,FY+.22,y1,z1,z1+.05,'wit')
    if (i+NR)%2:
        for n_ in range(8):box(a-rx+.10+n_*.30,a-rx+.17+n_*.30,y1-.012,y1,z0,z1,'wit')
    else:
        for n_ in range(24):blob((a-rx+.2+(n_%6)*.42+(.2 if n_//6%2 else 0),y1-.01,z0+.35+n_//6*.42),.05,'wit',1,0,0,1)
    rbox((a,y1-.02,z0+.16),(2*rx,.05,.30),.02,'wit',seg=2);tube([(a-.98*k,FY+.26,b+.62*k),(a,FY+.26,b+.62*k),(a+.98*k,FY+.26,b+.62*k)],.022,'goud',6)
    for s in(1,-1):blob((a+s*1.0*k,FY+.26,b+.62*k),.045,'goud',2,0)
    t=(i+NR)%4
    if t==0:rbox((a+.42,y1-.05,b+.22),(.56,.05,.44),.02,'hout',seg=2);rbox((a+.42,y1-.08,b+.22),(.46,.02,.34),.005,'mint2',seg=1);blob((a+.42,y1-.09,b+.18),.10,'koraal',2,.05,3)
    elif t==1:tube([(a+.45,y1-.35,z1),(a+.45,y1-.35,b+.52)],.012,'donker',4);lathe([(.06,.16),(.22,-.05),(.21,-.055),(1e-4,-.02)],'geel','z',(a+.45,y1-.35,b+.40),24);blob((a+.45,y1-.35,b+.35),.07,'lamp',2,0)
    elif t==2:
        rbox((a+.45,y1-.12,b+.02),(.62,.22,.05),.02,'hout',seg=2)
        for n_ in range(5):rbox((a+.24+n_*.09,y1-.12,b+.17),(.07,.16,.24+.04*(n_%3)),.012,('koraal','teal','geel','mint2','roze')[n_],seg=2)
    else:cyl((a+.45,y1-.05,b+.28),.24,.06,'y','geelb',.02,24);cyl((a+.45,y1-.09,b+.28),.19,.02,'y','wit',.005,24);rbox((a+.45,y1-.11,b+.34),(.025,.01,.13),.004,'zwart',seg=1);rbox((a+.49,y1-.11,b+.28),(.10,.01,.025),.004,'zwart',seg=1)
if ST=='vakwerk':
    for a,b,k in WIN:
        w,h_=WW*k,WH*k;rbox((a,FY-.16,b-h_/2-.12),(w+.52,.46,.13),.06,'sneeuw',seg=3);rbox((a,FY-.08,b+h_/2+.40),(w+.46,.34,.15),.07,'sneeuw',seg=3)
        for n_ in range(7):lathe([(.045,0),(1e-4,-.16-.14*((n_*5)%3)/2)],'ijs','z',(a-w/2+n_*w/6,FY-.33,b-h_/2-.26),6)
if ST=='snoep':
    for a,b,k in WIN:
        for n_ in range(9):blob((a-WW*k/2-.10+n_*(WW*k+.2)/8,FY-.12,b+WH*k/2+.34),.13,('wit','snoep1')[n_%2],1,0,0)
for x,z in SL:
    tube([(x,FY,z+.02),(x,FY-.4,z+.10),(x,FY-.78,z)],.04,'zwart',7);cyl((x,FY-.06,z+.03),.12,.1,'y','goud',.02,12)
if 'poort' in SP:
    a,b,k=WIN[SP['poort'][2]]
    for s in(1,-1):rbox((a+s*(WW*k/2+.13),FY-.18,b),(.20,.30,WH*k+.36),.09,'metaal',seg=3);rbox((a,FY-.18,b+s*(WH*k/2+.13)),(WW*k+.46,.30,.20),.09,'metaal',seg=3)
for x,z in SP.get('ton',[]):
    tube([(x,FY,z-.5),(x,FY-.30,z-.52),(x,FY-.52,z-.45)],.05,'zwart',7)
# deur met raampje, paneel, brievengleuf, huisnummer, mat en luifeltje
rbox((6.2,FY-.03,1.10),(1.20,.24,2.2),.10,'wit');rbox((6.2,FY-.12,1.04),(.94,.12,1.98),.08,'deur')
if NR%2:cyl((6.2,FY-.185,1.50),.23,.05,'y','wit',.02);cyl((6.2,FY-.20,1.50),.175,.05,'y','lamp',.02)
else:
    for s in(-.17,.17):rbox((6.2+s,FY-.185,1.52),(.27,.05,.56),.05,'wit');rbox((6.2+s,FY-.205,1.52),(.18,.05,.46),.04,'lamp')
for s in(-.2,.2):rbox((6.2+s,FY-.185,.62),(.30,.05,.62),.05,'deur')
rbox((6.2,FY-.20,1.06),(.26,.03,.07),.02,'goud',seg=2);cyl((6.55,FY-.24,.98),.05,.10,'y','goud',.02);cyl((6.98,FY-.12,1.62),.05,.06,'y','goud',.02,16)
rbox((6.2,FY-.40,.06),(1.36,.62,.13),.05,'steen');rbox((6.2,FY-.46,.135),(.86,.40,.035),.015,'baksteen',seg=2);rbox((6.2,FY-.16,2.28),(1.42,.40,.14),.06,'wit')
for s in(-1,1):rbox((6.2+s*.56,FY-.10,2.12),(.12,.26,.22),.045,'wit',seg=3)
for x in(5.34,7.06):
    tube([(x,FY,2.0),(x,FY-.22,2.05),(x,FY-.26,1.93)],.028,'zwart');lathe([(.05,.05),(.13,-.06),(.135,-.08),(1e-4,-.075)],'zwart','z',(x,FY-.26,1.88),24);blob((x,FY-.26,1.80),.075,'lamp',2,0)
gx=X1-.24;tube([(gx,FY-.12,TOP),(gx,FY-.12,TOP*.6),(gx,FY-.12,1.5),(gx,FY-.14,.30),(gx,FY-.30,.14)],.075,'zink',12)
for z in np.arange(1.8,TOP,2.1):cyl((gx,FY-.12,z),.10,.07,'z','teal',.02)
# daklijst
if LIJST:
    rbox((6.2,FY+.12,TOP-.03),(7.36,.74,.20),.08,'wit');rbox((6.2,FY+.08,TOP+.18),(7.56,.90,.20),.09,'wit')
    for n_ in range(15 if ST!='adobe' else 0):rbox((2.95+n_*.464,FY-.10,TOP-.20),(.15,.28,.20),.05,'wit',seg=2)
def pannen(n,z,mat='dak',st=.36,hz=.30,kr=.26):
    for r in range(n):
        m=15-r;x0_=2.81+r*kr
        for i in range(m):rbox((x0_+i*.522,FY+.02+r*st,z+r*hz),(.50,.95,.28),.135,mat if (i*7+r*3)%11 else 'dak2',(.42 if n<5 else .62,0,0),3)
    if n>4:rbox((6.2,FY+.02+n*st,z+n*hz-.06),((15-n)*.522+.3,.3,.24),.11,'wit',seg=3)
if CF['dak']=='pannen':pannen(CF['rijen'],TOP+.47)
if DK in('schuin','a'):
    n=8 if DK=='schuin' else 11
    for r in range(n):
        w=7.7-r*(.78 if DK=='schuin' else .62);z=TOP+.12+r*.27
        rbox((6.2,FY+.16+r*.02,z),(w-.35,.24,.27),.02,('muur','baksteen')[r%2] if ST!='vakwerk' else ('hout','muur')[r%2],seg=1)
        for s in(1,-1):rbox((6.2+s*w/2,FY-.02,z),(.62 if DK=='schuin' else .50,.95,.20),.07,'dak',(0,s*(.335 if DK=='schuin' else .41),0),3)
    rbox((6.2,FY-.02,TOP+.12+n*.27),(7.7-n*(.78 if DK=='schuin' else .62)+.5,.95,.22),.09,'dak',seg=3)
    cyl((6.2,FY+.02,TOP+.95),.40,.16,'y','wit',.04);cyl((6.2,FY-.05,TOP+.95),.29,.10,'y','ruit',.02);rbox((6.2,FY-.02,TOP+.0),(7.5,.40,.16),.06,'wit' if ST!='vakwerk' else 'hout',seg=3)
if DK=='sneeuwdak':
    pannen(5,TOP+.35)
    for n_ in range(16):blob((2.75+n_*.46,FY-.34,TOP+.36),.30,'sneeuw',2,.12,n_,.62)
    for r in range(3):
        for n_ in range(12-r*2):blob((3.4+r*.5+n_*.5,FY+.2+r*.5,TOP+.95+r*.42),.42,'sneeuw',2,.12,n_+r*20,.45)
    for n_ in range(13):lathe([(.06,0),(1e-4,-.20-.16*((n_*7)%3)/2)],'ijs','z',(2.9+n_*.55,FY-.52,TOP+.22),6)
if DK=='tent':
    n=22
    for i in range(n):
        x0,x1=2.45+i*7.5/n,2.45+(i+1)*7.5/n;m=('dak','wit')[i%2];tx=6.2;tz=TOP+2.5;P=[(x0,FY-.55,TOP+.05),(x1,FY-.55,TOP+.05),(tx+(x1-tx)*.45,FY-.2,TOP+.95),(tx+(x0-tx)*.45,FY-.2,TOP+.95),(tx,FY+.6,tz)]
        me=bpy.data.meshes.new('t');me.from_pydata(P,[],[(0,1,2,3),(3,2,4)]);o=bpy.data.objects.new('t',me);sc.collection.objects.link(o)
        for p_ in me.polygons:
            if p_.normal.y>0:p_.flip()
        reg(o,m);cyl(((x0+x1)/2,FY-.55,TOP+.03),7.5/n/2,.08,'y',m,.02,14)
    tube([(6.2,FY+.6,TOP+2.4),(6.2,FY+.6,TOP+2.8),(6.2,FY+.6,TOP+3.2)],.035,'goud',7);rbox((6.52,FY+.6,TOP+3.02),(.6,.03,.32),.012,'snoep2',seg=1);blob((6.2,FY+.6,TOP+3.24),.08,'goud',2,0)
if DK=='kasteel':
    for n_ in range(9):rbox((2.98+n_*.805,FY+.05,TOP+.55),(.48,.42,.60),.07,'muur',seg=2);rbox((2.98+n_*.805,FY+.03,TOP+.88),(.56,.50,.10),.04,'wit',seg=2)
if DK=='koepel':
    rbox((6.2,FY+.08,TOP+.10),(7.4,.60,.26),.10,'wit',seg=3)
    for x,R_ in((3.7,.85),(6.2,1.45),(8.7,.85)):
        cyl((x,FY+.75,TOP+.40),R_*.92,.45,'z','muur',.05,28);lathe([(R_*math.sin(t)*(1.0 if t>1 else 1.02),R_*1.05*math.cos(t)) for t in np.linspace(1.75,.12,16)]+[(.05,R_*1.25),(1e-4,R_*1.38)],'dak','z',(x,FY+.75,TOP+.82),32);blob((x,FY+.75,TOP+.82+R_*1.42),.09,'goud',2,0)
        for k_ in range(5):blob((x-R_*.7+k_*R_*.35,FY+.75-R_*.93*math.cos((k_-2)*.38),TOP+.40),.07,'goud',1,0)
if DK=='blad':
    for r in range(5):
        for n_ in range(17-r*2):
            x=2.65+r*.44+n_*.44
            for d_ in range(3):
                L_=.85+.25*((n_+d_)%3);a_=(d_-1)*.35+(x-6.2)*.05;bx=x+(d_-1)*.12;zb=TOP+.62+r*.42;me=bpy.data.meshes.new('b');me.from_pydata([(bx,FY+.05+r*.16,zb),(bx+.13+a_*.3,FY-.22+r*.16,zb-L_*.42),(bx+a_*L_*.5,FY-.36+r*.16,zb-L_*.95),(bx-.13+a_*.3,FY-.22+r*.16,zb-L_*.42),(bx+a_*.3,FY-.30+r*.16,zb-L_*.42)],[],[(0,4,1),(1,4,2),(2,4,3),(3,4,0)]);o=bpy.data.objects.new('b',me);sc.collection.objects.link(o)
                for p_ in me.polygons:
                    if p_.normal.y>0:p_.flip()
                reg(o,('dak','blad2','dak')[(n_+r+d_)%3])
    cyl((6.2,FY+.75,TOP+2.42),.12,5.0,'x','bamboe',.03,12)
if DK=='neon':
    rbox((6.2,FY+.25,TOP+.42),(7.2,.5,.34),.05,'steen',seg=2);rbox((6.2,FY-.03,TOP+.42),(6.9,.06,.08),.03,'neon1',seg=2)
    for x,w,h_,g in((4.1,1.5,.9,'neon2'),(6.6,2.0,1.4,'neon3'),(8.8,1.0,2.1,'neon1')):
        rbox((x,FY+.5,TOP+.75+h_/2),(w,.16,h_),.08,'zwart',seg=2);rbox((x,FY+.40,TOP+.75+h_/2),(w-.14,.05,h_-.14),.06,g,seg=2);rbox((x,FY+.385,TOP+.75+h_/2),(w-.26,.05,h_-.26),.05,'steen',seg=2)
        for k_ in range(3):rbox((x-(w-.5)*.12*k_,FY+.35,TOP+.75+h_*(.28+.22*k_)),((w-.5)*(1-.24*k_),.04,.07),.02,(g,'neon2','neon1')[k_],seg=1)
    tube([(3.1,FY+.9,TOP+.4),(3.1,FY+.9,TOP+1.6),(3.1,FY+.9,TOP+2.6)],.03,'zwart',6);blob((3.1,FY+.9,TOP+2.65),.08,'neon2',2,0)
if DK=='capsule':
    rbox((6.2,FY+.10,TOP+.10),(7.4,.60,.30),.13,'wit',seg=3)
    for x,R_ in((4.2,1.05),(7.6,1.5)):
        lathe([(R_*math.sin(t),R_*.92*math.cos(t)) for t in np.linspace(1.57,.02,14)]+[(1e-4,R_*.92)],'dak','z',(x,FY+.9,TOP+.30),32);torus((x,FY+.9,TOP+.32),R_,.09,'z','wit',36)
        for a_ in(-.5,0,.5):cyl((x+R_*.82*math.sin(a_),FY+.9-R_*.86*math.cos(a_),TOP+.72),.17,.06,'y','lamp',.02,16);torus((x+R_*.82*math.sin(a_),FY+.88-R_*.86*math.cos(a_),TOP+.72),.18,.035,'y','wit',16)
    tube([(6.0,FY+.9,TOP+.2),(6.0,FY+.9,TOP+1.2),(6.0,FY+.9,TOP+2.2)],.04,'metaal',7);lathe([(1e-4,0),(.25,.05),(.46,.22),(.49,.24),(.26,.12),(1e-4,.08)],'wit','x',(5.85,FY+.85,TOP+2.2),24);blob((6.3,FY+.85,TOP+2.2),.07,'neon2',2,0)
if ST=='planken':
    for z in(TOP*.5,):torus((9.32,FY-.10,z-1.0),.26,.085,'y','wit',28);[torus((9.32,FY-.10,z-1.0),.26,.09,'y','koraal',4) for k_ in range(0)]
if CF['dak']=='trap':
    for n_ in range(5):
        w=6.96-n_*1.12;box(6.2-w/2,6.2+w/2,FY,FY+.24,TOP+n_*.40-.02,TOP+(n_+1)*.40,'muur')
        rbox((6.2,FY+.08,TOP+(n_+1)*.40+.03),(w+.16,.46,.13),.05,'wit',seg=3)
    cyl((6.2,FY-.12,TOP+.83),.50,.22,'y','wit',.05);cyl((6.2,FY-.20,TOP+.83),.37,.12,'y','ruit',.02)
    for r in(0,1.571):rbox((6.2,FY-.27,TOP+.83),(.70,.04,.05),.01,'wit',(0,r,0),1)
    rbox((6.2,FY-.02,TOP+.02),(7.1,.30,.13),.05,'wit',seg=3)
if CF['dak']=='mansard':
    n=CF['rijen']+1
    for r in range(n):
        for i in range(14-(r%2)):
            x=2.86+i*.51+(r%2)*.255;rbox((x,FY+.02+r*.10,TOP+.45+r*.30),(.49,.13,.44),.06,'dak' if (i*5+r*3)%9 else 'dak2',(-.28,0,0),2);cyl((x,FY-.03+r*.10,TOP+.25+r*.30),.235,.13,'y','dak' if (i*5+r*3)%9 else 'dak2',.04,16)
    rbox((6.2,FY+.02+n*.10,TOP+.42+n*.30),(7.2,.36,.17),.07,'wit',seg=3)
    for x in(4.55,7.85):
        z=TOP+1.0;rbox((x,FY-.02,z),(1.0,.50,1.05),.12,'wit',seg=3);rbox((x,FY-.28,z-.03),(.70,.05,.72),.05,'ruit');rbox((x,FY-.31,z-.03),(.045,.05,.72),.01,'wit',seg=1);rbox((x,FY-.31,z+.02),(.70,.05,.045),.01,'wit',seg=1);cyl((x,FY+.0,z+.40),.54,.56,'y','wit',.05,28);cyl((x,FY-.27,z+.44),.34,.08,'y','ruit',.02,24);rbox((x,FY-.0,z+.40),(1.16,.58,.09),.035,'wit',seg=2)
if CF['dak']=='plat':
    for n_ in range(16):lathe([(1e-4,0),(.10,0),(.10,.06),(.055,.10),(.085,.26),(.05,.42),(.10,.46),(.10,.52),(1e-4,.52)],'wit','z',(2.95+n_*.434,FY+.05,TOP+.28),12)
    rbox((6.2,FY+.05,TOP+.86),(7.3,.36,.14),.05,'wit',seg=3)
if 'schoorsteen' in D:
    z=TOP+(1.75 if CF['dak']!='trap' else .9)+(.5 if CF['rijen']>4 else 0);x=8.45
    rbox((x,FY+1.4,z),(.66,.6,1.7),.05,'baksteen',seg=2);rbox((x,FY+1.4,z+.85),(.86,.80,.18),.06,'wit',seg=3)
    for r in range(4):
        for s in(-.17,.17):rbox((x+s*(1 if r%2 else -1),FY+1.09,z-.5+r*.30),(.27,.05,.14),.03,'dak',seg=2)
    for s in(-.17,.17):lathe([(.09,0),(.11,.02),(.085,.24),(.12,.30),(.12,.34),(1e-4,.34)],'dak','z',(x+s,FY+1.4,z+.93),16)
if 'klimop' in D:
    q=np.random.default_rng(NR*3)
    for tak in range(5):
        x=X0+.18+tak*.10;z=.2
        while z<TOP*(.93-.13*tak):
            z+=.17;x+=(q.random()-.42)*.13;x=min(max(x,X0),3.42+.25*(z<2.2))
            if vrij(x,z,-.18):bladeren((x,FY-.03,z),.15,11,int(z*100)+tak,('blad','blad2'),s=.17,op=-1)
if 'luifels' in D:
    for a,z in CF['luifel']:
        n=11;w=2.02
        for i in range(n):
            x=a-w/2+(i+.5)*w/n;m=('koraal','wit')[i%2];me=bpy.data.meshes.new('l');v=[];f=[]
            P=[(FY-.02,z+.50),(FY-.45,z+.34),(FY-.86,z+.04),(FY-.90,z-.02),(FY-.90,z-.15)]
            for y_,z_ in P:v+=[(x-w/n/2,y_,z_),(x+w/n/2,y_,z_)]
            v+=[(x-w/n*.3,FY-.90,z-.20),(x+w/n*.3,FY-.90,z-.20)];f=[(2*k_+2,2*k_+3,2*k_+1,2*k_) for k_ in range(5)];f+=[tuple(reversed(t)) for t in f];me.from_pydata(v+[(p[0],p[1]+.015,p[2]-.015) for p in v],[],f[:5]+[tuple(i_+12 for i_ in t) for t in f[5:]]);o=bpy.data.objects.new('l',me);sc.collection.objects.link(o);reg(o,m)
        for s in(1,-1):tube([(a+s*w/2,FY,z-.12),(a+s*w/2,FY-.45,z-.02),(a+s*w/2,FY-.86,z+.02)],.024,'zwart',6)
        tube([(a-w/2,FY-.86,z+.02),(a,FY-.86,z+.02),(a+w/2,FY-.86,z+.02)],.026,'zwart',6)
if 'bord' in D:
    # bakkersbord: krakeling
    tube([(6.2,FY,4.55),(6.2,FY-.3,4.62),(6.2,FY-.62,4.55)],.03,'zwart');cyl((6.2,FY-.34,3.98),.50,.12,'y','wit',.04);cyl((6.2,FY-.38,3.98),.43,.10,'y','deur',.03);torus((6.2,FY-.46,3.98),.215,.115,'y','geelb',28);torus((6.2,FY-.50,3.98),.215,.100,'y','roze',28)
    for k in range(14):a=k*.449;rr_=.17+.09*(k%3)/2;c=rbox((0,0,0),(.055,.02,.018),.006,('wit','blauw','geelb','mint2')[k%4],seg=1);c.data.transform(Matrix.Translation((6.2+rr_*math.cos(a),FY-.602,3.98+rr_*math.sin(a)))@Matrix.Rotation(k*1.3,4,'Y'))
    for s in(-.2,.2):tube([(6.2+s,FY-.34,4.40),(6.2+s,FY-.34,4.50),(6.2+s,FY-.34,4.58)],.014,'zwart',5)
if 'rad' in CF:
    x,z=CF['rad'];rbox((x,FY-.04,z),(1.0,.12,1.0),.10,'wit',(0,.785,0));cyl((x,FY-.18,z),.13,.30,'y','goud',.03)
    for i in CF['luik']:
        a,b,k=WIN[i];zt=b+WH*k/2+.27;s=1 if a>x else -1;tube([(x+s*.05,FY-.10,z+.1),(x+s*.12,FY-.10,(z+zt)/2),(x+s*.3,FY-.10,zt),(a-s*(WW*k/2+.2),FY-.14,zt)],.045,'goud',8)
if 'tank' in D:
    for s in(-.5,.5):
        for t in(-.4,.4):cyl((7.6+s,FY+1.1+t,TOP+1.2),.05,1.6,'z','zwart',.01,8)
    cyl((7.6,FY+1.1,TOP+2.4),.80,1.3,'z','hout',.05,24);lathe([(.92,0),(.5,.38),(1e-4,.62)],'dak','z',(7.6,FY+1.1,TOP+3.05),24)
    for z in(1.95,2.4,2.85):torus((7.6,FY+1.1,TOP+z),.81,.03,'z','zwart',28)
    cyl((4.2,FY+1.2,TOP+1.3),.28,2.2,'z','baksteen',.05,20);torus((4.2,FY+1.2,TOP+2.4),.29,.07,'z','wit',20)
if 'pijpen' in D:
    tube([(6.2,FY-.1,8.2),(6.2,FY-.1,7.4),(6.2,FY-.1,6.6)],.07,'goud',10);cyl((6.2,FY-.12,7.4),.26,.14,'y','wit',.03,24);cyl((6.2,FY-.2,7.4),.20,.05,'y','geelb',.01,24);rbox((6.25,FY-.24,7.44),(.18,.02,.03),.008,'koraal',(0,-.7,0),1)
if 'vogelhuis' in D:rbox((6.2,FY-.20,5.35),(.5,.36,.52),.04,'geel',seg=2);rbox((6.2,FY-.22,5.70),(.72,.5,.10),.03,'dak',seg=2);cyl((6.2,FY-.39,5.40),.10,.03,'y','zwart',.005,16);cyl((6.2,FY-.44,5.20),.02,.16,'y','hout',.005,8)
for z in CF.get('lijn',[]):
    for s,x in((1,3.05),(-1,9.35)):cyl((x,FY-.62,z),.13,.09,'y','geelb',.02,20);tube([(x,FY,z+.12),(x,FY-.35,z+.10),(x,FY-.60,z)],.032,'zwart',7)
    for d_ in(.09,-.09):tube([(3.05,FY-.64,z+d_),(6.2,FY-.64,z+d_-.02),(9.35,FY-.64,z+d_)],.012,'wit',5)
if 'haan' in D:tube([(6.2,FY+1.1,TOP+1.0),(6.2,FY+1.1,TOP+1.8),(6.2,FY+1.1,TOP+2.4)],.045,'zwart',8);blob((6.2,FY+1.1,TOP+2.4),.10,'goud',2,0)
if 'ster' in D:
    cyl((6.2,FY-.03,8.05),.40,.12,'y','wit',.03,28);cyl((6.2,FY-.08,8.05),.33,.10,'y','baksteen',.02,28);V_=[(6.2+(.24 if n_%2==0 else .11)*math.sin(n_*math.pi/5),FY-.16,8.05+(.24 if n_%2==0 else .11)*math.cos(n_*math.pi/5)) for n_ in range(10)]+[(6.2,FY-.22,8.05)]
    me=bpy.data.meshes.new('s');me.from_pydata(V_,[],[(10,n_,(n_+1)%10) for n_ in range(10)]);o=bpy.data.objects.new('s',me);sc.collection.objects.link(o)
    for p_ in me.polygons:
        if p_.normal.y>0:p_.flip()
    reg(o,'lamp')
if 'hotel' in D:
    rbox((6.2,FY-.20,6.45),(.62,.30,2.5),.12,'deur');rbox((6.2,FY-.36,6.45),(.46,.05,2.30),.08,'wit')
    for n_,ch in enumerate('HOTEL'):
        cu=bpy.data.curves.new('t','FONT');cu.body=ch;cu.size=.50;cu.extrude=.025;cu.align_x='CENTER';cu.align_y='CENTER';cu.resolution_u=2;o=bpy.data.objects.new('t',cu);sc.collection.objects.link(o);o.rotation_euler=(math.pi/2,0,0);o.location=(6.2,FY-.40,7.33-n_*.44);fin(o);bpy.ops.object.convert(target='MESH');bpy.ops.object.transform_apply(location=True,rotation=True);reg(bpy.context.object,'deur')
    for s in(1,-1):
        for n_ in range(9):blob((6.2+s*.265,FY-.37,5.35+n_*.275),.035,'lamp',1,0)
    for s in(-1,1):struik(6.2+s*1.0,1.42,.62,.34,NR+s,80);cyl((6.2+s*1.0,1.42,.24),.24,.34,'z','goud',.04,20)
part('huis')
# ================= BEWONER: Dot =================
def ell(c,r,mat,seg=36):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,location=c);o=bpy.context.object;o.scale=r;bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);return reg(o,mat)
def samen(name,vs):
    bpy.ops.object.select_all(action='DESELECT')
    global cur
    for o in cur:o.select_set(True)
    bpy.context.view_layer.objects.active=cur[0];bpy.ops.object.join();o=bpy.context.object;m=o.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=vs;m=o.modifiers.new('s','SMOOTH');m.factor=.5;m.iterations=10
    bpy.ops.object.modifier_apply(modifier='r');bpy.ops.object.modifier_apply(modifier='s');o.data.materials.clear()
    for k in('mint','mint2','roze'):o.data.materials.append(mats[k])
    return o
BW=CF['bew'];O=BW['oor'];HF=BW['hoofd']
ell((0,0,-.30),(.50,.40,.52),'mint');ell((0,0,.26),(.47,.40,.42) if O!='punt' else (.50,.40,.37),'mint')
for s in(1,-1):
    if O=='rond':ell((s*.40,.02,.52),(.13,.09,.16),'mint')
    if O=='lang':
        for k in range(6):ell((s*(.22+.035*k+.05*max(0,k-3)),.02,.62+.09*k-.05*max(0,k-3)),(.095,.07,.10),'mint')
    if O=='punt':
        for k in range(5):ell((s*(.30+.02*k),.02,.50+.07*k),(.15-.026*k,.08-.012*k,.09),'mint')
    if O=='hoorn':ell((s*.46,.02,.34),(.17,.08,.09),'mint')
    if O=='spriet':ell((s*.13,0,.68),(.05,.05,.07),'mint')
o=samen('x',.042)
for p in o.data.polygons:
    c=p.center;f=((c.x/.36)**2+((c.z-.17)/.30)**2)<1 and c.y<-.1;p.material_index=1 if f else 0
    if ((abs(c.x)-.31)**2+(c.z-.06)**2)<.0052 and c.y<-.1:p.material_index=2
cur=[o];part('dvacht')
# japon met kraag, krulspelden, bril, neus
lathe([(.36,.02),(.47,-.08),(.545,-.30),(.57,-.62),(.55,-.90),(1e-4,-.92)],'japon','z',seg=40,sy=.82)
torus((0,0,-.045),.40,.062,'z','wit',40,1,.84)
for k in range(7):
    a=k*math.pi*2/7+.2;r=.55;ell((r*math.cos(a),r*.82*math.sin(a),-.36),(.07,.07,.07),'wit' if HF not in('kok','kroon') else 'geelb',10)
tp=.66 if O!='punt' else .61
def bril(m,r=.170,d=.032):
    for s in(1,-1):torus((s*.180,-.455,.26),r,d,'y',m,22)
if HF=='krul':
    bril('geelb')
    for x,z,r in((0,.72,0),(-.32,.60,.6),(.32,.60,-.6)):
        c=lathe([(1e-4,-.14),(.09,-.14),(.115,-.12),(.095,-.08),(.095,.08),(.115,.12),(.09,.14),(1e-4,.14)],'krul','x',(0,0,0),14);c.data.transform(Matrix.Translation((x,-.10,z))@Matrix.Rotation(r,4,'Y'))
if HF=='snor':
    lathe([(1e-4,.24),(.20,.24),(.215,.22),(.19,.02),(.33,.0),(.34,-.025),(1e-4,-.03)],'donker','z',(0,-.02,tp),26);torus((0,-.02,tp+.05),.195,.03,'z','koraal',24)
    for s in(1,-1):tube([(0,-.50,.045),(s*.10,-.51,.055),(s*.20,-.47,.01),(s*.27,-.44,.07)],.038,'donker',7)
if HF=='kok':
    cyl((0,-.02,tp+.03),.25,.16,'z','wit',.03,24)
    for k in range(7):a=k*.9;ell((.17*math.cos(a) if k else 0,-.02+.15*math.sin(a) if k else -.02,tp+.20+(.05 if not k else 0)),(.16,.15,.13),'wit',14)
if HF=='vlieger':
    bril('hout',.180,.05);torus((0,-.02,.30),.478,.035,'z','hout',36,1,.88);ell((0,.03,.44),(.43,.37,.30),'japon',24);torus((0,.02,.56),.30,.03,'z','goud',30)
if HF=='douche':
    ell((0,.03,.56),(.46,.40,.26),'roze',26);torus((0,.02,.50),.46,.05,'z','wit',34,1,.88)
    for k in range(9):a=k*2.4;r=.12+.03*k;ell((r*math.cos(a),r*.86*math.sin(a)+.0,.80-.011*k*k*.22),(.045,.045,.03),'wit',8)
if HF=='veer':
    ell((0,-.02,tp+.02),(.44,.36,.06),'krul',28);ell((0,-.02,tp+.10),(.24,.21,.13),'krul',22);torus((0,-.02,tp+.07),.235,.03,'z','geelb',24)
    for k in range(3):tube([(.16,-.12,tp+.08),(.26+.05*k,-.10,tp+.30+.04*k),(.40+.08*k,-.08,tp+.34-.06*k)],.045,('geelb','wit','mint2')[k],7)
if HF=='knijper':
    for x,z,r in((-.16,.60,.5),(.02,.70,-.1),(.20,.62,-.6)):
        for s in(1,-1):
            c=rbox((0,0,0),(.055,.06,.26),.015,('geelb','roze','blauw')[int(x*9)%3],seg=2);c.data.transform(Matrix.Translation((x,-.10,z))@Matrix.Rotation(r+s*.13,4,'Y')@Matrix.Translation((s*.035,0,.06)))
if HF=='propeller':
    ell((0,.0,.54),(.36,.33,.20),'koraal',26);torus((0,0,.52),.355,.03,'z','geelb',30,1,.92);cyl((0,0,.80),.02,.16,'z','staal',.004,8);rbox((0,0,.88),(.52,.10,.025),.01,'geelb',(0,.12,.3),2);blob((0,0,.89),.04,'koraal',2,0)
    for s in(1,-1):ell((s*.13,0,.80),(.05,.05,.05),'geelb',12)
if HF=='nacht':
    for k in range(8):ell((.05*k*(1 if k<5 else 1.25),.0,.56+.055*k-.03*max(0,k-4)**2*.6),(.34-.036*k,.31-.034*k,.12),('paars','blauw')[k%2],18)
    torus((0,0,.52),.34,.055,'z','wit',30,1,.92);ell((.47,-.01,.60),(.085,.085,.085),'wit',14)
if HF=='matroos':
    cyl((0,-.02,tp+.03),.27,.12,'z','wit',.04,26);ell((0,-.02,tp+.12),(.31,.28,.08),'wit',24);torus((0,-.02,tp+.0),.27,.028,'z','blauw',26);tube([(.24,.04,tp),(.34,.06,tp-.12),(.36,.06,tp-.26)],.025,'blauw',6)
if HF=='duikbril':
    torus((0,-.0,.27),.475,.045,'z','zwart',34,1,.88);rbox((0,-.50,.27),(.10,.08,.09),.03,'koraal',seg=2);tube([(.44,-.30,.05),(.54,-.20,.40),(.52,-.16,.86)],.045,'koraal',8);torus((.52,-.16,.84),.05,.02,'z','wit',12)
    for s in(1,-1):torus((s*.180,-.475,.26),.178,.055,'y','koraal',24)
if HF=='zon':
    ell((0,-.02,tp+.03),(.40,.34,.05),'geelb',26);ell((0,-.02,tp+.09),(.22,.20,.12),'geelb',20);torus((0,-.02,tp+.06),.21,.03,'z','koraal',22)
    for s in(1,-1):torus((s*.180,-.455,.26),.175,.04,'y','koraal',5)
if HF in('strohoed','tropen'):
    ell((0,-.02,tp+.02),(.50,.42,.05),'bamboe' if HF=='strohoed' else 'hout',28);ell((0,-.02,tp+.10),(.27,.24,.17),'bamboe' if HF=='strohoed' else 'hout',22);torus((0,-.02,tp+.06),.26,.03,'z','koraal' if HF=='strohoed' else 'blad2',24)
if HF in('muts','muts2'):
    m_='koraal' if HF=='muts' else 'blauw';ell((0,.0,.56),(.42,.37,.24),m_,26);torus((0,0,.50),.42,.07,'z','wit',30,1,.90)
    for k in range(9):a=k*.7;ell((.05*math.cos(a),.05*math.sin(a),.84),(.075,.075,.075),'wit',8)
    for k in range(8):a=k*.785;ell((.36*math.cos(a),.32*math.sin(a),.64),(.04,.04,.04),'geelb',6)
if HF=='oorwarm':
    tube([(-.46,0,.30),(-.30,0,.66),(0,0,.76),(.30,0,.66),(.46,0,.30)],.045,'geelb',9)
    for s in(1,-1):ell((s*.50,-.02,.26),(.11,.19,.19),'roze',18)
if HF=='sjaal':
    torus((0,-.0,-.02),.42,.10,'z','koraal',30,1,.86);rbox((.24,-.42,-.26),(.17,.07,.44),.03,'koraal',(.1,-.15,0),2);bril('blauw')
if HF=='clown':
    ell((0,-.51,.10),(.115,.10,.10),'snoep1',16)
    for k in range(13):a=-.25+k*.30;ell((.42*math.cos(a),.03,.36+.34*math.sin(a)),(.13,.12,.13),('snoep1','geelb','blauw')[k%3],10)
if HF=='feest':
    lathe([(.22,0),(.10,.28),(1e-4,.52)],'snoep2','z',(0,-.04,tp-.02),20);ell((0,-.04,tp+.52),(.06,.06,.06),'geelb',10);torus((0,-.04,tp),.22,.035,'z','wit',22)
if HF=='suiker':
    for k in range(22):t_=k/22;a=k*1.05;r=.34*(1-t_)+.02;ell((r*math.cos(a),r*.9*math.sin(a),.50+.42*t_),(.10*(1-.5*t_),)*3,('snoep1','wit')[k%2],8)
if HF=='hoedje':
    lathe([(1e-4,.30),(.17,.30),(.19,.27),(.17,.02),(.30,.0),(.31,-.025),(1e-4,-.03)],'snoep1','z',(.10,-.02,tp),24);torus((.10,-.02,tp+.05),.175,.03,'z','geelb',22);bril('snoep2')
if HF in('tulband','sluier'):
    for k in range(4):torus((0,.0,.46+k*.075),.40-.05*k,.075,'z',('wit','geelb')[HF=='sluier'] if k%2 else ('koraal','blauw')[HF=='sluier'],28,1,.90)
    ell((0,0,.68),(.24,.22,.14),'koraal' if HF=='tulband' else 'blauw',18);ell((0,-.38,.58),(.07,.04,.09),'goud',12)
if HF=='fez':lathe([(.24,0),(.18,.30),(1e-4,.30)],'koraal','z',(0,-.02,tp-.02),24);tube([(0,-.02,tp+.29),(.14,-.10,tp+.30),(.24,-.14,tp+.10)],.018,'goud',6);ell((.24,-.14,tp+.06),(.03,.03,.06),'goud',8)
if HF=='bladkroon':
    for k in range(11):
        a=k*.571;c=lathe([(1e-4,0),(.085,.13),(.06,.26),(1e-4,.38)],('blad','blad2','blad3')[k%3],'z',(0,0,0),5);c.data.transform(Matrix.Translation((.30*math.cos(a),.27*math.sin(a),.52))@Matrix.Rotation(.5,4,Vector((-math.sin(a),math.cos(a),0)))@Matrix.Diagonal((1,.5,1,1)))
if HF=='bloem':
    for k in range(8):a=k*.785;ell((.18+.15*math.cos(a),-.20,.62+.15*math.sin(a)),(.095,.045,.095),'roze',12)
    ell((.18,-.24,.62),(.08,.05,.08),'geelb',12)
if HF=='koptel':
    tube([(-.47,0,.30),(-.32,0,.68),(0,0,.80),(.32,0,.68),(.47,0,.30)],.05,'zwart',9)
    for s in(1,-1):cyl((s*.50,-.02,.26),.18,.14,'x','neon2',.04,20);cyl((s*.58,-.02,.26),.10,.05,'x','zwart',.02,16)
if HF=='kam':
    for k in range(6):ell((0,-.22+.10*k,.70+.07*math.sin(k*.6)),(.05,.08,.19),('neon2','neon1')[k%2],12)
if HF=='vizier':rbox((0,-.44,.27),(.86,.12,.30),.11,'neon1' if W_==7 else 'geelb',seg=4) if False else rbox((0,.0,.60),(.90,.78,.14),.06,'neon1',seg=3);torus((.180,-.455,.26),.172,.03,'y','neon2',22);torus((-.180,-.455,.26),.172,.03,'y','neon1',22)
if HF=='pet':ell((0,.0,.55),(.42,.37,.24),'neon3',26);ell((0,-.42,.53),(.28,.20,.03),'zwart',22)
if HF=='helm':
    torus((0,.02,-.13),.47,.075,'z','wit',34,1,.86);torus((0,-.02,.28),.52,.055,'y','wit',40)
    for s in(1,-1):cyl((s*.53,0,.26),.11,.12,'x','koraal',.03,16)
if HF=='antenne':
    torus((0,0,.50),.40,.05,'z','metaal',30,1,.9)
    for s in(1,-1):tube([(s*.2,0,.60),(s*.28,0,.78),(s*.24,0,.92)],.02,'metaal',6);ell((s*.24,0,.96),(.07,.07,.07),('neon1','neon2')[s>0],12)
if HF=='ster3':
    ell((0,.0,.56),(.42,.37,.22),'paars',26)
    for k in range(6):a=k*1.05;ell((.34*math.cos(a),.30*math.sin(a),.64),(.05,.05,.05),'geelb',5)
    ell((0,0,.80),(.09,.09,.09),'geelb',6)
if HF=='kroon':
    cyl((0,-.02,tp+.05),.24,.15,'z','goud',.02,28)
    for k in range(7):a=k*math.pi*2/7;c=lathe([(.075,0),(1e-4,.17)],'goud','z',(.215*math.cos(a),-.02+.215*math.sin(a),tp+.11),4);ell((.215*math.cos(a),-.02+.215*math.sin(a),tp+.29),(.03,.03,.03),('koraal','blauw')[k%2],8)
    torus((.180,-.455,.26),.172,.026,'y','goud',24);tube([(.34,-.42,.22),(.40,-.38,-.05),(.36,-.38,-.25)],.010,'goud',5)
ell((0,-.475,.10),(.075,.065,.055),'koraal',12)
part('dkleed')
# arm in twee delen, langs +x
rbox((.17,0,0),(.42,.17,.17),.083,'japon',seg=4);torus((.36,0,0),.078,.026,'x','wit',20);part('darm1')
rbox((.14,0,0),(.34,.125,.125),.06,'mint',seg=4);ell((.34,0,0),(.095,.075,.085),'mint',20);ell((.345,-.03,.075),(.035,.035,.055),'mint',12);part('darm2')
# mond
lathe([(1e-4,0),(.05,.001),(.085,.012),(.09,.02)],'donker','y',(0,0,0),24);ell((0,-.004,-.04),(.05,.012,.03),'roze',14);part('dmond')
