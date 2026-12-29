import sys
sys.path.insert(0,'/home/claude/squeaky/blender')
from levels import LV
from werelden import maak,PAL
WAT=sys.argv[1];W_=1;NR=0;CF=None
if WAT.startswith('huis'):
    t_=WAT[4:].split('_');W_=int(t_[0]) if len(t_)>1 else 1;NR=int(t_[-1]);CF=maak(W_-1)[NR-1]
if WAT.startswith('wereld'):W_=int(WAT[6:])
h=open('/home/claude/bo/lift_blender.py').read();h=h[:h.index("# ---------- onderstel ----------")]
h=h.replace("bpy.ops.wm.open_mainfile(filepath='/home/claude/bo/Bo.blend')","bpy.ops.wm.read_factory_settings(use_empty=True)")
h=h.replace("mats={}","""M.update({'geel':((1,.48,.0),0,.30,0),'teal':((.0,.17,.42),0,.40,0),'koraal':((1,.18,.10),0,.40,0),'creme':((.98,.93,.84),0,.38,0),'muur':((0.3,0.74,0.76),0,.85,0),'muur2':((1,0.62,0.22),0,.85,0),'muur3':((0.98,0.42,0.5),0,.85,0),'steen':((0.56,0.6,0.78),0,.8,0),'steen2':((0.7,0.68,0.82),0,.85,0),'baksteen':((0.16,0.58,0.64),0,.85,0),'dak':((0.96,0.2,0.12),0,.6,0),'dak2':((0.2,0.32,0.78),0,.6,0),'wit':((0.98,0.95,0.9),0,.5,0),
'behang1':((1,0.5,0.36),0,.9,0),'behang2':((0.98,0.72,0.22),0,.9,0),'behang3':((0.95,0.42,0.62),0,.9,0),'gras':((0.26,0.68,0.1),0,.95,0),'blad':((0.05,0.58,0.22),0,.9,0),'blad2':((0.36,0.76,0.1),0,.9,0),'aarde':((.20,.11,.06),0,.95,0),'roze':((1,0.26,0.48),0,.6,0),'geelb':((1,0.74,0.04),0,.6,0),
'kozijn':((.98,.95,.90),0,.4,0),'ruit':((.12,.42,.62),0,.12,.3),'heuvel1':((0.28,0.72,0.34),0,1,0),'heuvel2':((0.34,0.7,0.66),0,1,0),'wolk':((1,1,1),0,1,0),'mint':((0.22,0.86,0.56),0,.9,0),'mint2':((0.92,0.98,0.8),0,.9,0),'krul':((1,0.28,0.5),0,.45,0),'japon':((1,0.36,0.12),0,.85,0),'stoep':((0.8,0.7,0.78),0,.85,0),'deur':((1,.18,.10),0,.4,0),'blad3':((.62,.88,.10),0,.9,0),'goud':((1,.66,.10),.6,.28,0),'zwart':((.02,.025,.06),0,.35,0),'snavel':((1,.42,.0),0,.4,0),'eend':((1,.74,.0),0,.28,0),'paars':((.42,.16,.80),0,.5,0),'blauw':((.03,.40,.92),0,.4,0),'grijs':((.42,.48,.66),0,.8,0),'grijs2':((.66,.72,.88),0,.8,0)})
M.update({'neon1':((.10,1,.95),0,.3,1),'neon2':((1,.20,.75),0,.3,1),'neon3':((1,.88,.15),0,.3,1),'sneeuw':((.94,.98,1),0,.55,0),'ijs':((.55,.86,1),0,.12,0),'zee':((.02,.42,.78),0,.14,0),'schuim':((.92,.98,1),0,.6,0),'snoep1':((1,.22,.36),0,.25,0),'snoep2':((.45,.30,.98),0,.25,0),'metaal':((.72,.76,.86),.7,.34,0),'bamboe':((.80,.72,.26),0,.5,0),'bamboe2':((.50,.62,.18),0,.5,0)})
if W_>1 and not CF:
    for k_,v_ in PAL[W_-1].items():M[k_]=(v_,*M[k_][1:])
if CF:
    for d_ in(CF['kl'],{k_:v_ for k_,v_ in CF['bew'].items() if k_ in('mint','mint2','japon')}):
        for k_,v_ in d_.items():M[k_]=(v_,*M[k_][1:])
mats={}""")
exec(h)
from scipy.spatial import cKDTree
FY=1.75;X0,X1=2.7,9.7;WIN=CF['ramen'] if CF else [];WW,WH=1.50,1.36
def box(x0,x1,y0,y1,z0,z1,mat):
    bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2));o=bpy.context.object;o.scale=(x1-x0,y1-y0,z1-z0);bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);return reg(o,mat)
def blob(c,r,mat,sub=3,am=.12,seed=0,sq=1):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=1);o=bpy.context.object;q=np.random.default_rng(seed);D=q.normal(size=(7,3))*2.6;ph=q.random(7)*6.28
    for v in o.data.vertices:
        p=np.array(v.co);n=sum(math.sin(D[k]@p+ph[k]) for k in range(7))/3.;v.co=Vector(p*(1+am*n)*np.array([r,r,r*sq]))
    o.location=c;bpy.ops.object.transform_apply(location=True);return reg(o,mat)
def bladeren(c,r,n,seed,ms=('blad','blad2','blad3'),sq=1,s=.17,op=-.45):
    # losse, naar buiten gevouwen bladeren over een kern: rand blijft levendig, weinig driehoeken
    q=np.random.default_rng(seed);G={m:([],[]) for m in ms}
    for k in range(n):
        d=q.normal(size=3);d/=np.linalg.norm(d)
        if d[2]<op or d[1]>.55:continue
        p=np.array(c)+d*np.array([r,r,r*sq])*(.94+.10*q.random());t=np.cross(d,(0,0,1.));t/=np.linalg.norm(t)+1e-6;u=np.cross(t,d);a=q.random()*1.6-.8;dn=-(u*math.cos(a)+t*math.sin(a));si=np.cross(d,dn);w=s*(.75+.5*q.random())
        m=ms[min(len(ms)-1,int((d[2]*.5+.5)*1.15*len(ms)*(.65+.5*q.random())))];V,F=G[m];b=len(V)
        V+=[tuple(p-dn*w*.55+d*.02),tuple(p+si*w*.42+d*w*.18),tuple(p+dn*w*.9+d*w*.42),tuple(p-si*w*.42+d*w*.18),tuple(p+dn*w*.1+d*w*.40)]
        F+=[(b,b+1,b+4),(b+1,b+2,b+4),(b+2,b+3,b+4),(b+3,b,b+4)]
    for m,(V,F) in G.items():
        if not V:continue
        me=bpy.data.meshes.new('bl');me.from_pydata(V,[],F);bm=bmesh.new();bm.from_mesh(me);bm.to_mesh(me);bm.free();o=bpy.data.objects.new('bl',me);sc.collection.objects.link(o)
        for p_ in me.polygons:
            if (Vector(p_.normal)).dot(Vector(p_.center)-Vector(c))<0:p_.flip()
        reg(o,mats and m)
def boom(x,y,h,r,seed,dicht=230):
    lathe([(1e-4,-.1),(.30,-.08),(.20,.10),(.135,h*.35),(.12,h*.7),(.10,h)],'hout','z',(x,y,0),12)
    tube([(x,y,h*.55),(x+.32,y-.05,h*.78),(x+.55,y-.05,h*1.0)],.065,'hout',8);tube([(x,y,h*.62),(x-.28,y-.05,h*.84),(x-.5,y,h*1.02)],.055,'hout',8)
    for k,(dx,dy,dz,s_) in enumerate(((0,0,.55,1),(-.70,.1,.12,.68),(.74,.05,.18,.66),(.22,-.25,1.18,.64),(-.38,-.2,.95,.58))):
        blob((x+dx*r,y+dy*r,h+dz*r),r*s_*.95,'blad',2,.08,seed+k);bladeren((x+dx*r,y+dy*r,h+dz*r),r*s_*.97,int(dicht*s_*s_)+50,seed*7+k,s=.26*r)
def struik(x,y,z,r,seed,n=70,bl=None):
    blob((x,y,z),r*.93,'blad',2,.10,seed,.85);bladeren((x,y,z),r*.95,n,seed+5,sq=.85,s=.30*r+.03,op=-.2)
    if bl:
        q=np.random.default_rng(seed)
        for k in range(6):
            a=q.random()*3.1;e=q.random()*1.1+.1;blob((x+r*math.cos(a)*math.cos(e),y-r*math.sin(a)*math.cos(e),z+r*.85*math.sin(e)),r*.13+.015,bl,1,0,0)
def spriet(x,y,z,h_,dx,m,w=.018):
    me=bpy.data.meshes.new('s');me.from_pydata([(x-w,y,z),(x+w,y,z),(x,y+w,z),(x+dx,y,z+h_)],[],[(0,1,3),(1,2,3),(2,0,3)]);o=bpy.data.objects.new('s',me);sc.collection.objects.link(o);reg(o,m)
def bloem(x,y,z,m,s=1):
    spriet(x,y,z,.24*s,0,'blad',.014*s)
    for k in range(5):
        a=k*1.2566;blob((x+.055*s*math.cos(a),y-.01,z+.22*s+.055*s*math.sin(a)),.042*s,m,1,0,0)
    blob((x,y-.035*s,z+.22*s),.032*s,'geelb' if m!='geelb' else 'koraal',1,0,0)
def pot(x,y,z,s,m,seed):
    lathe([(1e-4,0),(.13*s,0),(.19*s,.27*s),(.215*s,.27*s),(.215*s,.33*s),(.175*s,.33*s),(.165*s,.28*s),(1e-4,.28*s)],m,'z',(x,y,z),20);struik(x,y,z+.42*s,.22*s,seed,60)
    q=np.random.default_rng(seed)
    for k in range(5):bloem(x+(q.random()-.5)*.34*s,y-.14*s,z+.34*s+q.random()*.12*s,('roze','geelb','wit')[k%3],s*.75)

if WAT.startswith('huis'):
    exec(open('/home/claude/squeaky/blender/huis.py').read())
elif WAT.startswith('wereld'):
    exec(open('/home/claude/squeaky/blender/omgeving.py').read())
elif WAT=='puzzel':
    exec(open('/home/claude/squeaky/blender/puzzel.py').read())
elif WAT=='bazen':
    exec(open('/home/claude/squeaky/blender/bazen.py').read())
elif WAT=='straat':
    exec(open('/home/claude/squeaky/blender/straat.py').read())
else:
    exec(open('/home/claude/squeaky/blender/dingen.py').read())
# ================= export: alleen wat de camera ooit kan zien =================
buf=bytearray();man={}
def put(n,x):
    while len(buf)%4:buf.append(0)
    man[n]=[len(buf),x.size,x.dtype.name];buf.extend(x.tobytes())
SC=dict(huis=14,straat=24,verte=75,wolk=6,ballon=6,dvacht=3,dkleed=3,darm1=3,darm2=3,dmond=3);SC['draai']=14;SC.update({k:3 for k in parts if k not in SC});K=dict({k:k for k in parts},**dict(huis='hu',straat='st',verte='ve',wolk='wo',ballon='ba',dvacht='dv',dkleed='dk',darm1='d1',darm2='d2',dmond='dm',draai='dr'))
tot=[0,0]
for nm,o in parts.items():
    me=o.data;me.calc_loop_triangles();nl=len(me.loops);co=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3)
    vi=np.empty(nl,np.int32);me.loops.foreach_get('vertex_index',vi);cn=np.empty(nl*3,np.float32);me.corner_normals.foreach_get('vector',cn);cn=cn.reshape(-1,3)
    lt=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('loops',lt);lt=lt.reshape(-1,3);mi=np.empty(nl,np.int32)
    for p in me.polygons:mi[p.loop_start:p.loop_start+p.loop_total]=p.material_index
    bvh=BVHTree.FromPolygons(co.tolist(),vi[lt].tolist());n0=len(lt)
    if nm in('huis','straat','verte','draai'):
        T=co[vi[lt]];ce=T.mean(1);fn=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);ar=np.linalg.norm(fn,axis=1)/2;fn/=np.maximum(ar*2,1e-9)[:,None];ok=(ar>(.06 if nm not in('verte','draai') else 9e9))&(fn[:,1]<.6)
        for cx in(-12,-3,4,11,20):
            for cy,cz in((-16,.6),(-19,5),(-15,9)):
                e=np.array([cx,cy,cz]);d=e-ce;f=np.einsum('ij,ij->i',d,fn)>0
                for i in np.nonzero(f&~ok)[0]:
                    g=Vector(ce[i]+fn[i]*.012);v=Vector(e)-g;r=bvh.ray_cast(g,v.normalized(),v.length)
                    if r[0] is None:ok[i]=True
                    else:
                        g=Vector(T[i,0]*.8+ce[i]*.2+fn[i]*.012);v=Vector(e)-g
                        if bvh.ray_cast(g,v.normalized(),v.length)[0] is None:ok[i]=True
        lt=lt[ok]
    key=np.c_[vi,np.round(cn*60).astype(int),mi];used=np.unique(lt);mp=np.full(nl,-1);u,idx,inv=np.unique(key[used],axis=0,return_index=True,return_inverse=True);mp[used]=inv.ravel();idx=used[idx]
    P=co[vi[idx]];N=cn[idx];mm=mi[idx];tri=mp[lt];R=.6 if nm!='verte' else 2.5
    ds=np.random.default_rng(1).normal(size=(22,3));ds/=np.linalg.norm(ds,axis=1)[:,None];ao=np.ones(len(P));cache={}
    if nm!='wolk':
      for i in range(len(P)):
        k=(int(vi[idx[i]]),*np.round(N[i]*3).astype(int))
        if k in cache:ao[i]=cache[k];continue
        h=0;og=Vector(P[i]+N[i]*.012)
        for q_ in ds:
            r=bvh.ray_cast(og,Vector(q_+N[i]*1.03).normalized(),R)
            if r[0] is not None:h+=1-r[3]/R*.7
        ao[i]=cache[k]=1-h/22
    names=[m.name[3:] for m in me.materials];col=np.array([M[x][0] for x in names]);pr=np.array([M[x][1:] for x in names],float);k=K[nm];y=lambda A:np.c_[A[:,0],A[:,2],-A[:,1]]
    put(k+'P',np.round(y(P)/SC[nm]*32767).astype(np.int16));put(k+'N',np.round(y(N)*127).astype(np.int8));put(k+'C',np.round(col[mm]**(1/2.2)*255).astype(np.uint8));put(k+'M',np.round(np.c_[pr[mm],ao]*255).astype(np.uint8));put(k+'T',tri.astype(np.uint16) if len(P)<65536 else tri.astype(np.uint32))
    tot[0]+=n0;tot[1]+=len(tri);print(nm,len(P),n0,'->',len(tri))
man['schaal']={K[k]:v for k,v in SC.items()}
U='/home/claude/squeaky/blender/uit/'+WAT
import os;os.makedirs('/home/claude/squeaky/blender/uit',exist_ok=True)
json.dump(man,open(U+'.json','w'));open(U+'.bin','wb').write(buf);print('totaal',tot,len(buf))
bpy.ops.wm.save_as_mainfile(filepath=U+'.blend',compress=True)
