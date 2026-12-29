import sys
WAT=sys.argv[1];ARG=list(sys.argv);_l=WAT in('logo','bo','icoon');_kaal='kaal' in ARG
src=open('/home/claude/squeaky/blender/ui_blender.py').read();head=src[:src.index("if what=='logo':\n    light(")]
sys.argv=['x','logo' if _l else 'knop'];exec(head)
import shapely.geometry as G,shapely.affinity as AF
from shapely.ops import unary_union as UU
NA=mat('navy',(.010,.030,.115),.35,coat=.7);WH=mat('wit2',(.96,.95,.93),.25,coat=1);YE=mat('geel2',(1,.55,.008),.25,coat=1);YD=mat('geeld',(.90,.24,.0),.35,coat=.6);CY=mat('cyaan',(.01,.42,.88),.25,coat=1);CD=mat('cyaand',(.0,.18,.55),.35,coat=.6);CO=mat('kor',(1,.10,.055),.25,coat=1);CR=mat('kord',(.62,.02,.03),.35,coat=.6);LI=mat('lim',(.20,.70,.03),.25,coat=1);LD=mat('limd',(.04,.36,.03),.35,coat=.6);GL_=mat('glas',(.34,.80,.98),.12,coat=1);GL2=mat('glas2',(.78,.96,1),.2,coat=1);VU=mat('vuil',(.33,.22,.10),.7);VU2=mat('vuil2',(.46,.33,.17),.7);SC=mat('schuim',(.97,.99,1),.22,coat=1);RU2=mat('rub2',(.03,.035,.06),.4)
R.filepath=''
def shot2(name,cx,cz,sw,rw,rh,spp=40):
    cam.location=(cx,-14,cz);cam.rotation_euler=(math.pi/2,0,0);cm.ortho_scale=sw if rw>=rh else sw*rh/rw;R.resolution_x=rw;R.resolution_y=rh;sc.cycles.samples=spp;R.filepath=f'/home/claude/squeaky/blender/ui/{name}.png';bpy.ops.render.render(write_still=True)
def pl(g,m,y,d=.2,bv=.06):return vlak(g.buffer(-bv,resolution=24) if bv else g,m,(0,y,0),0,max(d/2-bv,.004),bv)
def rr(w,h,r,x=0,z=0):return G.box(x-w/2+r,z-h/2+r,x+w/2-r,z+h/2-r).buffer(r,resolution=24) if w>2*r+1e-3 and h>2*r+1e-3 else G.LineString([(x-w/2+r,z),(x+w/2-r,z)] if w>=h else [(x,z-h/2+r),(x,z+h/2-r)]).buffer(r,resolution=24)
def blad(g,kl,donk,y=0,rim=.13,out=.10,lip=.13):
    # sticker-opbouw: donkerblauwe rand, witte rand, donkere onderkant, gekleurd bovenvlak
    n=UU([g.buffer(rim+out,resolution=24),AF.translate(g.buffer(rim+out,resolution=24),0,-lip*.9)]);pl(n,NA,y+.10,.30,.10);pl(g.buffer(rim,resolution=24),WH,y-.02,.30,.10);pl(g,donk,y-.14,.30,.10);pl(AF.translate(g.buffer(-.045),0,lip*.42),kl,y-.24,.34,.15)
def schuim(pts,seed=1,y=-.45):
    q=np.random.default_rng(seed)
    for x,z,r in pts:sph((x,y-q.random()*.12,z),r,SC)
def glans(g,y):pl(g,GL2,y,.02,.004)
circ=lambda r,x=0,z=0:G.Point(x,z).buffer(r,resolution=40)
arcl=lambda r,a,b,x=0,z=0:G.LineString([(x+r*math.cos(t),z+r*math.sin(t)) for t in np.linspace(a,b,40)])
def ico(n):
    if n=='speel':return G.Polygon([(-.24,-.36),(.42,0),(-.24,.36)]).buffer(.13,resolution=20)
    if n=='pauze':return UU([rr(.24,.84,.10,-.24),rr(.24,.84,.10,.24)])
    if n=='opnieuw':
        a=arcl(.40,.75,5.75).buffer(.105,resolution=20);p=(.40*math.cos(.75),.40*math.sin(.75));return UU([a,G.Polygon([(p[0]-.30,p[1]+.02),(p[0]+.23,p[1]+.26),(p[0]+.20,p[1]-.32)]).buffer(.05)])
    if n=='kaart':return UU([rr(.36,.36,.09,x,z) for x in(-.24,.24) for z in(-.24,.24)])
    if n=='huis':return UU([G.Polygon([(-.52,.02),(0,.50),(.52,.02)]).buffer(.07),rr(.70,.56,.08,0,-.20)]).difference(rr(.22,.36,.05,0,-.34))
    if n=='volgende':return UU([G.Polygon([(x-.17,-.32),(x+.23,0),(x-.17,.32)]).buffer(.10,resolution=20) for x in(-.20,.24)])
    if n in('muziek','muziek0'):
        g=UU([AF.rotate(AF.scale(circ(.20,-.26,-.34),1.15,.85),20),AF.rotate(AF.scale(circ(.20,.32,-.22),1.15,.85),20),rr(.12,.80,.05,-.10,.06),rr(.12,.80,.05,.47,.18),G.Polygon([(-.15,.34),(.52,.48),(.52,.68),(-.15,.52)]).buffer(.03)]);return g
    if n in('geluid','geluid0'):
        g=[rr(.30,.36,.06,-.40),G.Polygon([(-.36,-.16),(.0,-.44),(.0,.44),(-.36,.16)]).buffer(.05)]
        if n=='geluid':g+=[arcl(.28,-.8,.8,.04).buffer(.065),arcl(.52,-.8,.8,.04).buffer(.065)]
        return UU(g)
    if n=='hoed':return UU([G.Polygon([(-.33,-.18),(.33,-.18),(.25,.46),(-.25,.46)]).buffer(.05),rr(1.12,.17,.085,0,-.27)]).difference(rr(.60,.09,.02,0,.02))
    if n=='slot':return UU([rr(.86,.66,.13,0,-.18),G.LineString([(-.25,.10),(-.25,.32)]+list(arcl(.25,math.pi,0,0,.32).coords)+[(.25,.10)]).buffer(.095)]).difference(UU([circ(.10,0,-.12),rr(.09,.24,.04,0,-.24)]))
def _ico2(n,oud=ico):
    if n in('links','rechts'):
        s=1 if n=='rechts' else -1;return UU([G.Polygon([(s*.04,-.44),(s*.56,0),(s*.04,.44)]).buffer(.07,resolution=20),rr(.62,.30,.10,-s*.22,0)])
    if n=='tandwiel':return UU([circ(.36)]+[AF.rotate(rr(.24,.22,.05,0,.43),k*45,origin=(0,0)) for k in range(8)]).difference(circ(.155))
    if n=='thuis':return UU([rr(1.0,1.0,.26).difference(rr(.70,.70,.14)),rr(.44,.13,.04),rr(.13,.44,.04)])
    return oud(n)
ico=_ico2
def rond(name,kl,do,i,px=220,wit=WH,streep=False):
    blad(circ(.90),kl,do);g=AF.scale(ico(i),1.02,1.02);g=AF.translate(g,0,.05);pl(g.buffer(.055),do,-.44,.10,.03);pl(g,wit,-.50,.14,.06)
    if streep:s=G.LineString([(-.55,-.46),(.55,.56)]);pl(s.buffer(.17),NA,-.56,.10,.04);pl(s.buffer(.105),CO,-.62,.12,.05)
    sph((-.42,-.60,.60),.10,WH,(1.7,.15,.8)).rotation_euler=(0,-.62,0);shot2(name,0,-.05,2.46,px,px);wis()
def raam(w,h,kl,do,y=0,schoon=True):
    # paneel in de vorm van een raam met kozijn en vensterbank
    g=rr(w,h,.55);blad(g,kl,do,y,.15,.13,.20);inn=rr(w-.75,h-.75,.36);pl(inn.buffer(.09),do,y-.46,.08,.03);pl(inn,GL_ if schoon else VU,y-.50,.10,.03)
    return inn
if not _l:
    light((-5,-8,8),720,3,(1,.97,.92));light((7,-6,3),300,2.5,(.85,.94,1));light((0,-9,-6),120,4,(.7,.85,1))
if WAT=='menu':rond('tandwiel',CY,CD,'tandwiel');rond('thuis',CY,CD,'thuis')
if WAT=='rij':rond('links',YE,YD,'links');rond('rechts',YE,YD,'rechts')
if WAT=='hoed':rond('hoed',CY,CD,'hoed')
if WAT=='knop':
    rond('pauze',CY,CD,'pauze');rond('speel',LI,LD,'speel',300);rond('opnieuw',YE,YD,'opnieuw');rond('kaart',CY,CD,'kaart');rond('huis',CY,CD,'huis');rond('volgende',LI,LD,'volgende',300);rond('muziek',CY,CD,'muziek');rond('muziek0',CY,CD,'muziek',220,WH,True);rond('geluid',CY,CD,'geluid');rond('geluid0',CY,CD,'geluid0',220,WH,True);rond('hendel',YE,YD,'pauze') if False else None
    # hendelknop
    blad(circ(.90),YE,YD)
    for s in(1,-1):
        g=G.Polygon([(-.34,s*.16),(0,s*.52),(.34,s*.16)]).buffer(.07);pl(g,NA,-.48,.12,.05)
    sph((-.42,-.60,.60),.10,WH,(1.7,.15,.8)).rotation_euler=(0,-.62,0);shot2('hendel',0,-.05,2.46,220,220);wis()
    # spuitknop
    blad(circ(1.0),CO,CR,0,.17,.12,.18);t=[(.50*math.sin(a)*math.sin(a/2)**1.35,.10+.52*math.cos(a)) for a in np.linspace(0,2*math.pi,72,endpoint=False)];g=G.Polygon(t).buffer(.03);pl(g.buffer(.07),CR,-.46,.10,.03);pl(g,WH,-.54,.18,.08);pl(arcl(.27,3.6,5.0,0,-.06).buffer(.045),CY,-.66,.03,.01)
    sph((-.52,-.62,.66),.12,WH,(1.7,.15,.8)).rotation_euler=(0,-.62,0);shot2('spuit',0,-.06,2.76,340,340);wis()
    # hendelrail
    pl(rr(1.02,5.5,.51),NA,.1,.3,.1);pl(rr(.82,5.3,.41),WH,0,.3,.1);pl(rr(.56,5.04,.28),CD,-.14,.2,.06);pl(rr(.40,4.88,.20),CY,-.2,.2,.08)
    for k in range(9):pl(rr(.20 if k%2 else .30,.05,.024,0,-1.9+k*.475),WH,-.32,.05,.012)
    shot2('rail',0,0,1.10,140,720);wis()
    # watermeter
    b=rr(8,1.06,.53);pl(b.difference(rr(7.36,.44,.22)),NA,.1,.3,.08);pl(rr(7.84,.90,.45).difference(rr(7.44,.52,.26)),WH,-.06,.3,.08);shot2('meter',0,0,8.06,720,98);wis()
    # grote speelknop met schuim
    g=rr(3.6,1.55,.775);blad(g,YE,YD,0,.17,.13,.22);t=AF.translate(AF.scale(ico('speel'),1.18,1.18),.04,.07);pl(t.buffer(.10),YD,-.46,.12,.04);pl(t,WH,-.56,.22,.10);sph((-1.2,-.62,.60),.13,WH,(3.2,.15,.6)).rotation_euler=(0,-.10,0)
    schuim([(-1.75,-.70,.24),(-1.42,-.92,.30),(-1.02,-1.0,.22),(-1.95,-.38,.16),(1.80,-.66,.25),(1.48,-.92,.28),(1.12,-1.02,.18),(2.0,-.30,.14),(-.72,-1.05,.13),(.86,-1.08,.11),(-2.08,-.62,.12),(2.10,-.72,.12)])
    shot2('start',0,-.12,4.75,600,330,56);wis()
if WAT=='paneel':
    # raam als paneel, met glans en schuim op de vensterbank
    inn=raam(6.2,6.0,YE,YD);
    for a,b in((-1.9,.42),(-1.05,.16),(1.35,.30)):
        s=AF.rotate(G.box(a-b/2,-5,a+b/2,5),-28,origin=(0,0));glans(s.intersection(inn.buffer(-.12)),-.57)
    n=rr(7.0,.62,.31,0,-3.18);blad(n,WH,mat('witd',(.45,.62,.80),.3),-.3,.02,.12,.12)
    schuim([(-2.9,-2.78,.27),(-2.5,-2.85,.21),(-3.2,-2.92,.19),(-2.2,-2.93,.13),(2.75,-2.78,.29),(3.12,-2.9,.21),(2.35,-2.88,.18),(2.08,-2.95,.11),(-2.72,-2.50,.14),(2.95,-2.46,.13)],3,-1.0);shot2('paneel',0,-.14,7.45,760,716,48);wis()
    # leveltegels
    def tegel(name,ok):
        inn=raam(2.6,2.9,WH if ok else mat('grijs',(.56,.60,.68),.4),mat('witd2',(.42,.58,.78),.3),0,ok)
        if ok:
            for a,b in((-.6,.26),(-.1,.10),(.75,.18)):glans(AF.rotate(G.box(a-b/2,-4,a+b/2,4),-28,origin=(0,0)).intersection(inn.buffer(-.08)),-.57)
        else:
            q=np.random.default_rng(4)
            for k in range(9):pl(circ(.10+.24*q.random(),(q.random()-.5)*1.5,(q.random()-.5)*1.7).intersection(inn.buffer(-.06)),VU2,-.56,.02,.004) if True else None
            g=AF.scale(ico('slot'),.95,.95,origin=(0,0));pl(g.buffer(.09),NA,-.64,.10,.04);pl(g,YE,-.72,.18,.07)
        n=rr(3.0,.34,.17,0,-1.56);blad(n,WH if ok else bpy.data.materials['grijs'],bpy.data.materials['witd2'],-.3,.0,.10,.07);shot2(name,0,-.10,3.5,300,320,40);wis()
    tegel('tegel',True);tegel('tegel0',False)
    # trekker voor de overgang
    pl(rr(9.6,.62,.31),NA,.1,.3,.1);pl(rr(9.4,.42,.21),YE,-.05,.4,.16);pl(rr(9.7,.34,.06,0,-.42),NA,.16,.2,.03);pl(rr(1.5,.95,.25,0,.36),NA,.0,.3,.1);pl(rr(1.3,.75,.2,0,.36),CO,-.14,.4,.14);pl(rr(.62,1.6,.3,0,1.35),NA,.2,.3,.1);pl(rr(.42,1.6,.2,0,1.35),WH,.06,.3,.1);shot2('trekker',0,.72,9.9,1100,330,32);wis()
if WAT=='tekst':
    def woord(t,S,m,x,z,rot,kr=0,md=YD):
        L=[];w=0
        for i,ch in enumerate(t):
            if ch==' ':w+=.35*S;continue
            g=glyph(ch,S);a,_,b,_=g.bounds;L.append((ch,w-a));w+=b-a+.045*S
        for i,(ch,xx) in enumerate(L):
            u=(xx/w-.45)*2;zz=z-kr*u*u;ro=rot+(-.05 if i%2 else .05)-kr*u*.35;p=(x-w/2+xx,0,zz)
            vlak(glyph(ch,S,.20).buffer(-.07),NA,(p[0]+.02,-.9,p[2]-.09),ro,.16,.07);vlak(glyph(ch,S,.105).buffer(-.05),WH,(p[0],-1.2,p[2]),ro,.10,.05);vlak(glyph(ch,S).buffer(-.02),md,(p[0],-1.42,p[2]-.03),ro,.10,.03);vlak(glyph(ch,S).buffer(-.075),m,(p[0],-1.56,p[2]+.03),ro,.10,.065)
        return w
    woord('Squeaky',1.75,YE,0,.95,0,.22);woord('clean!',1.75,CY,0,-.62,0,.18,CD)
    q=np.random.default_rng(8)
    for k in range(0):sph(((q.random()-.5)*6.2,-1.95,-.6+q.random()*2.8),.03+.06*q.random()**2,WA,(1,.5,1.1))
    shot2('schoon',0,.80,8.3,1040,560,48);wis()
    woord('Pause',1.8,YE,0,0,0,.14);shot2('pauzetekst',0,.45,5.6,720,300,44);wis()
if WAT=='gem':
    exec(src[src.index("    # briljant: tafel"):src.index("    sc.cycles.max_bounces=16")].replace('\n    ','\n').replace('    # briljant','# briljant',1))
    sc.cycles.max_bounces=16;sc.cycles.transmission_bounces=14
    for o in list(sc.objects):
        if o.type=='LIGHT':bpy.data.objects.remove(o)
    d.modifiers.clear();light((-4,-8,7),700,3,(1,.96,.9));light((6,-7,1),260,2.2,(.7,.92,1))
    for k,(x,z,e) in enumerate(((-2.5,2.5,340),(2.8,.8,280),(.2,-2.8,190),(-2.8,-1.2,150))):light((x,-3.2,z),e,.7,((1,1,1),(.5,.85,1),(1,.55,.85),(.4,.7,1))[k])
    GEM.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.16,.72,1,1);GEM.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=.86
    cr.color_ramp.elements[0].color=(.02,.32,.85,1);cr.color_ramp.elements[1].color=(.60,.97,1,1);bg.inputs[1].default_value=1.4;sc.view_settings.exposure=.15
    for k in range(12):d.rotation_euler=(.34,0,k*math.pi/4/12);shot2('gem%02d'%k,0,-.24,2.3,232,232,90)
if _l:
    IR=mat('iris',(.42,.14,.01),.08,coat=1);PU=mat('pup',(.004,.004,.008),.05,coat=1);GW=mat('gl',(1,1,1),.2,em=1.6);LID=mat('lid',(1,.16,.09),.45)
    hm=bpy.data.materials['vacht'].node_tree;hb=[n for n in hm.nodes if n.type=='BSDF_HAIR_PRINCIPLED'][0];an=[n for n in hm.nodes if n.type=='ATTRIBUTE'][0];hs=hm.nodes.new('ShaderNodeHueSaturation');hs.inputs['Saturation'].default_value=1.04;hs.inputs['Value'].default_value=1.12;hs.inputs['Hue'].default_value=.4995;hm.links.new(an.outputs['Color'],hs.inputs['Color']);hm.links.new(hs.outputs[0],hb.inputs['Color']);hb.inputs['Roughness'].default_value=.5
    for o in list(sc.objects):
        if o.name.startswith('Bo_iris'):bpy.data.objects.remove(o)
    bo=bpy.data.objects.new('B',None);sc.collection.objects.link(bo)
    def kap(sx,rad,hk,m,dx=0,dzz=0):
        pf=[(rad*math.sin(t),-rad*math.cos(t)) for t in np.linspace(1e-3,hk,30)];o=lathe(pf,m,'z',(0,0,0),80);o.name='Bo_oogdeel';o.rotation_euler=(math.radians(-90+dzz),0,math.radians(dx));o.location=(sx*.262,-.475,1.44);o.parent=bo
    def ogen(soort):
        for o in list(sc.objects):
            if o.name.startswith('Bo_oogdeel'):bpy.data.objects.remove(o)
        for sx in(1,-1):
            if soort=='open':
                d=-sx*8;kap(sx,.2650,.88,IR,d,5);kap(sx,.268,.70,PU,d,5);kap(sx,.271,.20,GW,d-17,25);kap(sx,.271,.09,GW,d+18,-13)
            else:
                kap(sx,.272,2.2,LID);b=[]
                for t in np.linspace(-1.05,1.05,26):
                    e=(.36*math.cos(t*1.35)-.18) if soort=='blij' else (-.30*math.cos(t*1.35)+.02);v=Vector((math.sin(t)*math.cos(e),-math.cos(t)*math.cos(e),math.sin(e)))*.285;b.append((sx*.262+v.x,-.475+v.y,1.44+v.z))
                c=curve(b,.026,PU);c.name='Bo_oogdeel';c.parent=bo
    for o in list(sc.objects):
        if o.name.startswith('Bo_') and o.parent is None and not o.name.startswith('Bo_oogdeel'):o.parent=bo
    light((-4,-8,6),700,3,(1,.96,.9));light((6,-6,3),300,2.5,(.85,.95,1));light((0,6,6),420,3,(1,.9,.8))
if WAT=='bo':
    ogen('slaap');shot2('bo_slaap',0,1.22,2.95,560,500,56)
if WAT=='logo':
    ogen('open');word='Squeaky';x=0;tilt=[-.07,.05,-.04,.06,-.05,.05,.09];dz=[.05,-.06,.10,-.05,.08,-.04,.06];S=[2.05,1.72,1.72,1.72,1.72,1.72,1.76]
    for i,ch in enumerate(word):
        g=glyph(ch,S[i]);a,_,b,_=g.bounds;L=(x-a,-1.6,dz[i]);vlak(g.buffer(-.02),YD,(L[0],-1.52,L[2]-.045),tilt[i],.12,.03);vlak(g.buffer(-.075),YE,(L[0],-1.72,L[2]+.03),tilt[i],.12,.07)
        vlak(glyph(ch,S[i],.10).buffer(-.05),WH,(L[0],-1.36,L[2]),tilt[i],.09,.05);vlak(glyph(ch,S[i],.22).buffer(-.07),NA,(L[0]+.02,-1.08,L[2]-.09),tilt[i],.18,.07);x+=b-a+.07
    W=x;cx=W/2
    pl(rr(W*.86,.40,.20,cx+.05,-.68),NA,-1.5,.3,.08);pl(rr(W*.82,.24,.12,cx+.05,-.64),CO,-1.72,.3,.10);pl(rr(W*.88,.22,.05,cx+.05,-.90),NA,-1.4,.2,.03)
    q=np.random.default_rng(3)
    for k in range(34):
        a=q.random();sph((cx+(a-.5)*W*.96,-2.0,-.25+q.random()*1.4),.025+.06*q.random()**2,WA,(1,.5,1.15))
    for x_,z_,r_ in((.1,-.62,.20),(.34,-.74,.15),(-.10,-.76,.13),(W-.1,-.60,.22),(W-.38,-.74,.16),(W+.12,-.76,.13)):sph((x_,-2.0,z_),r_,SC)
    bo.location=(cx,.95,.22);bo.scale=(1.12,)*3;light((cx,-9,2.5),200,3)
    if _kaal:
        for o_ in [bo,*bo.children_recursive]:o_.hide_render=True
        shot2('logo2',cx,.42,W+.75,1100,480,64)
    else:shot2('logo',cx,.84,W+.75,1100,730,64)

if WAT=='icoon':
    ogen('open');q=np.random.default_rng(12)
    # schuimkraag onderin, symmetrisch in gewicht maar niet in vorm
    for x_,z_,r_,y_ in((-1.15,.30,.40,-.9),(-.72,.22,.36,-1.15),(-.30,.13,.31,-1.35),(.10,.16,.34,-1.35),(.52,.20,.35,-1.2),(.95,.28,.40,-1.0),(1.28,.42,.30,-.8),(-1.38,.50,.26,-.7),(-.93,.60,.15,-1.05),(1.02,.68,.17,-1.0),(-.50,.47,.12,-1.3),(.36,.46,.10,-1.4),(-1.18,.80,.10,-.9),(0,-.35,.60,-1.2),(-.7,-.35,.6,-1.),(.7,-.35,.6,-1.),(-1.4,-.2,.5,-.8),(1.4,-.2,.5,-.8)):sph((x_,y_,z_),r_,SC)
    light((-3,3,4),420,2,(.7,.95,1));light((3,3,3),360,2,(1,.85,.6))
    for x_,z_,r_,y_ in((0,1.10,.165,-1.40),(-.145,1.03,.11,-1.42),(.15,1.04,.12,-1.42),(.03,.97,.115,-1.45),(-.10,1.20,.055,-1.42)):sph((x_,y_,z_),r_,SC)
    for o in sc.objects:
        if o.type=='LIGHT':o.data.energy*=.62
    hs.inputs['Saturation'].default_value=1.12;hs.inputs['Value'].default_value=1.0
    PX=int(ARG[3]) if len(ARG)>3 else 1024;shot2('icoon',0,1.36,2.44,PX,PX,int(ARG[2]) if len(ARG)>2 else 90)
