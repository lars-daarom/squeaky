import bpy, numpy as np, math, json, sys
from mathutils import Vector, Euler, Matrix
from mathutils.bvhtree import BVHTree
from scipy.spatial import cKDTree
rng=np.random.default_rng(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def ell(c,r,rot=(0,0,0),seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,location=c,rotation=rot)
    o=bpy.context.object; o.scale=r; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); return o
def chain(pts,rs,n=14):
    out=[];P=np.array(pts,float)
    t=np.linspace(0,len(P)-1,n*(len(P)-1)+1)
    for a in t:
        i=min(int(a),len(P)-2);f=a-i
        p0=P[max(i-1,0)];p1=P[i];p2=P[i+1];p3=P[min(i+2,len(P)-1)]
        p=.5*((2*p1)+(-p0+p2)*f+(2*p0-5*p1+4*p2-p3)*f*f+(-p0+3*p1-3*p2+p3)*f**3)
        r=rs[i]*(1-f)+rs[i+1]*f
        out.append((p,r))
    return out
TR=[(0,-.50,1.15),(0,-.80,1.05),(0,-1.02,.95),(0,-1.20,1.00),(0,-1.27,1.17)]; TRr=[.23,.165,.125,.105,.118]
TA=[(0,.55,.50),(0,.86,.50),(0,1.10,.70),(0,1.20,.98)]; TAr=[.15,.10,.085,.075]
parts=[]
torso=[((0,0,.98),(.76,.70,.76)),((0,-.05,.76),(.80,.76,.58)),((0,0,1.36),(.67,.62,.54))]
for c,r in torso: parts.append(ell(c,r))
def earE(s): return [((s*.86,.05,1.50),(.36,.085,.27),(0,s*math.radians(28),s*math.radians(-10))),((s*1.08,.03,1.30),(.27,.075,.31),(0,s*math.radians(38),s*math.radians(-10)))]
for s in(1,-1):
    for c,r,e in earE(s): parts.append(ell(c,r,e))
    parts.append(ell((s*.62,.04,1.60),(.22,.10,.15),(0,s*.4,0)))
    for p,r in chain([(s*.64,-.18,1.0),(s*.80,-.36,.86),(s*.84,-.55,.80)],[.17,.14,.145],6): parts.append(ell(p,(r,)*3,seg=20))
    parts.append(ell((s*.34,-.02,.24),(.24,.24,.24))); parts.append(ell((s*.36,-.17,.12),(.23,.31,.125)))
for p,r in chain(TR,TRr): parts.append(ell(p,(r,)*3,seg=24))
for p,r in chain(TA,TAr): parts.append(ell(p,(r,)*3,seg=20))
bpy.ops.object.select_all(action='DESELECT')
for o in parts:o.select_set(True)
bpy.context.view_layer.objects.active=parts[0]; bpy.ops.object.join()
B=bpy.context.object; B.name='Bo_lijf'
m=B.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=.028
m=B.modifiers.new('s','SMOOTH');m.factor=.5;m.iterations=14
bpy.ops.object.modifier_apply(modifier='r');bpy.ops.object.modifier_apply(modifier='s')
bpy.ops.object.shade_smooth()
# eyes
EYE=[(.262,-.475,1.44),(-.262,-.475,1.44)];ER=.262
eyes=[]
for i,c in enumerate(EYE):
    e=ell(c,(ER,)*3,seg=64);e.name='Bo_oog_%d'%i;bpy.ops.object.shade_smooth();eyes.append(e)
# bucket hat: lathe profile (upside down pail)
def lathe(name,prof,seg=72):
    me=bpy.data.meshes.new(name);V=[];F=[]
    for r,z in prof:
        for k in range(seg):
            a=2*math.pi*k/seg;V.append((r*math.cos(a),r*math.sin(a),z))
    n=len(prof)
    for i in range(n-1):
        for k in range(seg): F.append((i*seg+k,i*seg+(k+1)%seg,(i+1)*seg+(k+1)%seg,(i+1)*seg+k))
    me.from_pydata(V,[],F);me.update();o=bpy.data.objects.new(name,me);sc.collection.objects.link(o)
    for p in me.polygons:p.use_smooth=True
    return o
prof=[(.355,.0),(.385,-.012),(.400,.008),(.392,.03),(.372,.036),(.362,.07),(.350,.12),(.352,.13),(.358,.14),(.352,.15),(.344,.16),(.322,.27),(.324,.28),(.329,.29),(.323,.30),(.314,.31),(.296,.40),(.300,.415),(.292,.43),(.275,.425),(.268,.41),(.262,.40),(.0001,.398)]
inner=[(.0001,.385),(.262,.385),(.34,.04),(.355,.0)]
buck=lathe('Bo_emmer',inner[:-1]+prof)
# handle
cu=bpy.data.curves.new('h','CURVE');cu.dimensions='3D';cu.bevel_depth=.011;cu.bevel_resolution=3
sp=cu.splines.new('POLY');N=40;sp.points.add(N)
for k in range(N+1):
    a=math.pi*k/N;sp.points[k].co=(.405*math.cos(a),-.40*math.sin(a)*.93,.075-.16*math.sin(a)*1.0,1)
ho=bpy.data.objects.new('hh',cu);sc.collection.objects.link(ho)
bpy.ops.object.select_all(action='DESELECT');ho.select_set(True);bpy.context.view_layer.objects.active=ho;bpy.ops.object.convert(target='MESH')
hub=[ell((s*.392,0,.075),(.025,.035,.035),seg=16) for s in(1,-1)]
bpy.ops.object.select_all(action='DESELECT')
for o in [ho,*hub,buck]:o.select_set(True)
bpy.context.view_layer.objects.active=buck;bpy.ops.object.join()
buck=bpy.context.object
for p in buck.data.polygons:p.use_smooth=True
BM=Matrix.Translation((.10,.07,1.95))@Euler((math.radians(-7),math.radians(11),.5)).to_matrix().to_4x4()
buck.data.transform(BM)
# squeegee tail
def box(name,c,d,bev):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c);o=bpy.context.object;o.name=name;o.scale=d;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    m=o.modifiers.new('b','BEVEL');m.width=bev;m.segments=3;bpy.ops.object.modifier_apply(modifier='b');bpy.ops.object.shade_smooth()
    bpy.ops.object.transform_apply(location=True);return o
sq1=box('Bo_wisser_houder',(0,1.21,1.06),(.62,.085,.085),.03)
sq2=box('Bo_wisser_rubber',(0,1.215,1.145),(.66,.03,.13),.010)
nose=[]
def arr(o):
    me=o.data;me.calc_loop_triangles();n=len(me.vertices)
    v=np.empty(n*3,np.float32);me.vertices.foreach_get('co',v)
    nn=np.empty(n*3,np.float32);me.vertices.foreach_get('normal',nn)
    t=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('vertices',t)
    return v.reshape(-1,3),nn.reshape(-1,3),t.reshape(-1,3)
V,Nn,T=arr(B);print('lijf',len(V),len(T))
# ---- weights
def segd(P,a,b):
    a=np.array(a,float);b=np.array(b,float);ab=b-a;t=np.clip(((P-a)@ab)/(ab@ab),0,1);return np.linalg.norm(P-(a+t[:,None]*ab),axis=1),t
def polyd(P,pts,rs):
    best=np.full(len(P),9.);par=np.zeros(len(P))
    for i in range(len(pts)-1):
        d,t=segd(P,pts[i],pts[i+1]);r=rs[i]*(1-t)+rs[i+1]*t;d=d-r;m=d<best;best[m]=d[m];par[m]=i+t[m]
    return best,par
def elld(P,c,r):
    q=(P-np.array(c))/np.array(r);k=np.linalg.norm(q,axis=1);return (k-1)*min(r)
def ss(a,b,x):
    t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def weights(P):
    W=np.zeros((len(P),17));tor=np.min([elld(P,c,r) for c,r in torso],0)
    tr,tp=polyd(P,TR,TRr);ta,tap=polyd(P,TA,TAr)
    D=[tor,tr,ta];
    ears=[];arms=[];legs=[]
    for s in(1,-1):
        d,t=polyd(P,[(s*.60,.04,1.62),(s*.86,.05,1.50),(s*1.16,.03,1.12)],[.13,.24,.22]);ears.append(t)
        # ears are flat: use slab
        d=np.where(np.abs(P[:,1]-.04)<.2,d,9);D.append(np.where(P[:,0]*s>.55,d,9))
    for s in(1,-1): D.append(segd(P,(s*.70,-.24,.95),(s*.84,-.55,.80))[0]-.145)
    for s in(1,-1): D.append(np.minimum(elld(P,(s*.36,-.17,.12),(.23,.31,.125)),elld(P,(s*.34,-.02,.20),(.24,.24,.20))))
    D=np.array(D).T;w=np.exp(-np.maximum(D,-.05)/.045);w/=w.sum(1,keepdims=True)
    z=P[:,2];hd=ss(.95,1.45,z);bel=np.exp(-((z-.72)/.38)**2)*(1-hd)*ss(.12,.5,z)
    W[:,2]+=w[:,0]*hd;W[:,1]+=w[:,0]*bel;W[:,0]+=w[:,0]*np.maximum(0,1-hd-bel)
    def ch(col,par,b0,nb,L,base):
        u=np.clip(par/L*nb,0,nb-1e-6)-.5
        i0=np.clip(np.floor(u),0,nb-1).astype(int);f=np.clip(u-i0,0,1);i1=np.minimum(i0+1,nb-1)
        np.add.at(W,(np.arange(len(P)),b0+i0),w[:,col]*(1-f));np.add.at(W,(np.arange(len(P)),b0+i1),w[:,col]*f)
    ch(1,tp,3,4,4,2);ch(2,tap,11,2,3,0);ch(3,ears[0],7,2,2,2);ch(4,ears[1],9,2,2,2)
    W[:,13]+=w[:,5];W[:,14]+=w[:,6];W[:,15]+=w[:,7];W[:,16]+=w[:,8]
    return W,w,D
W,wp,_=weights(V)
# smooth weights over mesh a little
ed=np.vstack([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]])
from scipy.sparse import coo_matrix,diags
A=coo_matrix((np.ones(len(ed)*2),(np.r_[ed[:,0],ed[:,1]],np.r_[ed[:,1],ed[:,0]])),shape=(len(V),)*2).tocsr();A=diags(1/np.maximum(A.sum(1).A1 if hasattr(A.sum(1),'A1') else np.asarray(A.sum(1)).ravel(),1))@A
for _ in range(8): W=.4*W+.6*(A@W);wp=.4*wp+.6*(A@wp)
# ---- AO
bm_v=[];bm_t=[];off=0
for o in [B,*eyes,buck,sq1,sq2]:
    v,n,t=arr(o);bm_v.append(v);bm_t.append(t+off);off+=len(v)
bvh=BVHTree.FromPolygons(np.vstack(bm_v).tolist(),np.vstack(bm_t).tolist())
def ao(P,N,ns=40):
    d=rng.normal(size=(ns,3));d/=np.linalg.norm(d,axis=1)[:,None];out=np.empty(len(P))
    for i in range(len(P)):
        n=N[i];o=Vector(P[i]+n*.03);h=0
        for q in d:
            q=q+n*1.02;v=Vector(q)
            hit=bvh.ray_cast(o,v.normalized(),1.1)
            if hit[0] is not None:h+=1-.6*hit[3]/1.1
            elif q[2]<0 and o.z/(-q[2]+1e-5)<.6:h+=.55
        out[i]=1-h/ns
    return out
aoV=ao(V,Nn,28)
aoV=.5*aoV+.5*(A@aoV)
# ---- hair
NH=64000
a=V[T[:,0]];b=V[T[:,1]];c=V[T[:,2]];area=np.linalg.norm(np.cross(b-a,c-a),axis=1)/2
cen=(a+b+c)/3
dens=1+1.4*wp[T].mean(1)[:,1]+.5*wp[T].mean(1)[:,3:5].sum(1)+1.0*np.exp(-np.min([np.linalg.norm(cen-np.array(e),axis=1) for e in EYE],0)**2/.16)
p=area*dens
pick=rng.choice(len(T),int(NH*1.35),p=p/p.sum());u=rng.random((len(pick),2));m=u.sum(1)>1;u[m]=1-u[m]
bw=np.c_[1-u.sum(1),u];tri=T[pick]
ip=lambda X:np.einsum('ij,ij...->i...',bw,X[tri])
R=ip(V);N=ip(Nn);N/=np.linalg.norm(N,axis=1)[:,None];HW=ip(W);HP=ip(wp);HA=ip(aoV)
de=np.min([np.linalg.norm(R-np.array(e),axis=1) for e in EYE],0)
BMi=np.array(BM.inverted());loc=(np.c_[R,np.ones(len(R))]@BMi.T)[:,:3];under=(np.hypot(loc[:,0],loc[:,1])<.30)&(loc[:,2]>.03)
tipd=np.linalg.norm(R-np.array(TR[-1]),axis=1)
nostr=(np.einsum('ij,j->i',R-np.array(TR[-1]),np.array([0,-.30,.95]))>.088)&(tipd<.2)
keep=(de>ER*1.01)&~under&~nostr
R,N,HW,HP,HA,de=[x[keep][:NH] for x in(R,N,HW,HP,HA,de)];NH=len(R);print('haren',NH)
z=R[:,2]
tor,tru,tail=HP[:,0],HP[:,1],HP[:,2];ear=HP[:,3]+HP[:,4];arm=HP[:,5]+HP[:,6];leg=HP[:,7]+HP[:,8]
def nz(P,s,seed):
    r=np.random.default_rng(seed);o=0
    for k in range(6):
        d=r.normal(size=3)*s;o=o+np.sin(P@d+r.random()*6.28)
    return o/3
down=np.tile([0,0,-1.],(NH,1))
flow=down.copy()
flow+= (tru*1.8)[:,None]*np.array([0,-1.,0.1])+(tru*ss(.4,.1,np.linalg.norm(R-np.array(TR[-1]),axis=1))*3)[:,None]*np.array([0,0,1.])
s=np.sign(R[:,0]);flow[:,0]+=ear*s*1.0
flow+= (leg*.8)[:,None]*np.array([0,-1,0]);flow+=(tail*2)[:,None]*np.array([0,.8,.9]);flow+=(arm*1.2)[:,None]*np.array([0,-1,0])
ei=np.argmin([np.linalg.norm(R-np.array(e),axis=1) for e in EYE],0);away=R-np.array(EYE)[ei];away/=np.linalg.norm(away,axis=1)[:,None]
ne=np.exp(-((de-ER)/.12)**2);flow=flow*(1-ne)[:,None]+away*(ne*1.6)[:,None]
flow+=np.c_[nz(R,3,1),nz(R,3,2),nz(R,3,3)]*.38
flow-=N*np.einsum('ij,ij->i',flow,N)[:,None]
lift=np.where(tru>.5,.45,.85)
D=N*lift[:,None]+flow*.62+rng.normal(size=(NH,3))*.13;D/=np.linalg.norm(D,axis=1)[:,None]
L=.215*tor+.06*tru+.10*tail+.15*ear+.10*arm+.10*leg
L*=1-.72*ne;front=ss(-.2,-.6,-(-R[:,1])*1.0*-1) if False else ss(.2,.62,-R[:,1])
L*=1-.30*front*tor
cheek=np.exp(-((np.abs(R[:,0])-.55)**2+(z-1.12)**2+(R[:,1]+.35)**2)/.05);L*=1+.35*cheek
L*=rng.uniform(.62,1.12,NH)*(1+.12*nz(R,6,9))
L*=1+.38*np.clip(tor+ear+.6*arm+.5*leg+.5*tail,0,1)*(1-.6*ne);L=np.clip(L,.03,.45)
# colours (linear-ish sRGB, converted in shader)
coral=np.array([.93,.33,.25]);deep=np.array([.80,.20,.19]);cream=np.array([1.0,.86,.72]);pink=np.array([1.,.60,.55])
C=np.tile(coral,(NH,1));k=np.clip(.5+.5*nz(R,2.2,5),0,1)[:,None]*.35;C=C*(1-k)+deep*k
bel=np.clip(1.25-np.sqrt((R[:,0]/.50)**2+((z-.72)/.46)**2)+.1*nz(R,7,4),0,1)*front*tor;bel=ss(.15,.5,bel)
mask=ss(.17,.05,de-ER)*tor*.9
cr=np.clip(np.maximum(bel,mask),0,1)[:,None];C=C*(1-cr)+cream*cr
earin=(ear*(N[:,1]<-.35)*ss(.70,.85,np.abs(R[:,0])))[:,None];C=C*(1-earin*.85)+pink*earin*.85
bl=np.exp(-((np.abs(R[:,0])-.50)**2+(z-1.17)**2)/.012)*(R[:,1]<-.2);bl=(bl*.7)[:,None];C=C*(1-bl)+np.array([1.,.42,.42])*bl
tt=ss(.34,.10,np.linalg.norm(R-np.array(TR[-1]),axis=1))[:,None]*.9;C=C*(1-tt)+cream*tt
C*=rng.uniform(.88,1.08,(NH,1));C=np.clip(C,0,1)
g=rng.choice(NH,NH//26,replace=False);d,i=cKDTree(R[g]).query(R);cl=R[g][i]-R;cl*=np.minimum(1,.12/np.maximum(np.linalg.norm(cl,axis=1),1e-6))[:,None]
# skin colours by nearest hair
_,hi=cKDTree(R).query(V,k=6);CV=C[hi].mean(1);CV[(np.einsum('ij,j->i',V-np.array(TR[-1]),np.array([0,-.30,.95]))>.085)&(np.linalg.norm(V-np.array(TR[-1]),axis=1)<.2)]=[.30,.13,.12]
# ---- export (x,z,-y)
def yup(P): return np.c_[P[:,0],P[:,2],-P[:,1]]
def top4(W):
    i=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,i,1);w/=w.sum(1,keepdims=True);q=np.round(w*255).astype(int);q[:,0]+=255-q.sum(1);return i.astype(np.uint8),q.astype(np.uint8)
buf=bytearray();man={}
def put(name,x):
    while len(buf)%4:buf.append(0)
    man[name]=[len(buf),x.size,x.dtype.name];buf.extend(x.tobytes())
pos=lambda P:np.round(yup(P)/2.5*32767).astype(np.int16);dirr=lambda P:np.round(np.clip(yup(P),-1,1)*127).astype(np.int8);u8=lambda x:np.round(np.clip(x,0,1)*255).astype(np.uint8)
put('sP',pos(V));put('sN',dirr(Nn));put('sT',T.astype(np.uint16) if len(V)<65536 else T.astype(np.uint32));bi,bwq=top4(W);put('sB',bi);put('sW',bwq);put('sC',u8(CV));put('sA',u8(aoV))
put('hP',pos(R));put('hN',dirr(N));put('hD',dirr(D));put('hL',u8(L/.46));put('hC',u8(C));put('hA',u8(HA));bi,bwq=top4(HW);put('hB',bi);put('hW',bwq);put('hK',dirr(cl/.12))
for nm,o in(('b',buck),('q',sq1),('r',sq2)):
    v,n,t=arr(o);put(nm+'P',pos(v));put(nm+'N',dirr(n));put(nm+'T',t.astype(np.uint16))
json.dump(man,open('bo.json','w'));open('bo.bin','wb').write(buf);print('bytes',len(buf))
# ---- armature in .blend
piv={'root':(0,0,.3),'buik':(0,0,.72),'hoofd':(0,0,1.0)}
ar=bpy.data.armatures.new('Bo_botten');ao_=bpy.data.objects.new('Bo_botten',ar);sc.collection.objects.link(ao_);bpy.context.view_layer.objects.active=ao_;bpy.ops.object.mode_set(mode='EDIT')
def cp(pts,n):
    P=np.array(pts,float);o=[]
    for t in np.linspace(0,len(P)-1,n+1):
        i=min(int(t),len(P)-2);o.append(P[i]+(P[i+1]-P[i])*(t-i))
    return o
E1=lambda s:cp([(s*.60,.04,1.62),(s*.86,.05,1.50),(s*1.16,.03,1.12)],2)
spec=[('root',(0,0,.2),(0,0,.5),None),('buik',(0,0,.5),(0,-.2,.72),0),('hoofd',(0,0,1.),(0,0,1.7),0)]
for n,pt,k,par in(('slurf',TR,4,2),('oor_L',E1(1),2,2),('oor_R',E1(-1),2,2),('staart',TA,2,0)):
    q=cp(pt,k)
    for j in range(k):spec.append((f'{n}_{j}',tuple(q[j]),tuple(q[j+1]),par if j==0 else len(spec)-1))
for s,n in((1,'L'),(-1,'R')):spec.append(('arm_'+n,(s*.66,-.2,.97),(s*.84,-.55,.80),0))
for s,n in((1,'L'),(-1,'R')):spec.append(('been_'+n,(s*.34,0,.32),(s*.36,-.17,.05),0))
eb=[]
for n,h,t,pa in spec:
    e=ar.edit_bones.new(n);e.head=h;e.tail=t;e.parent=eb[pa] if pa is not None else None;eb.append(e)
bpy.ops.object.mode_set(mode='OBJECT')
for j,(n,*_) in enumerate(spec):
    vg=B.vertex_groups.new(name=n)
    for i in np.nonzero(W[:,j]>.01)[0]:vg.add([int(i)],float(W[i,j]),'REPLACE')
md=B.modifiers.new('rig','ARMATURE');md.object=ao_;B.parent=ao_
print([ (n,[round(float(x),3) for x in h]) for n,h,*_ in spec])
# ---- hair curves + materials
def mat(n,col,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Base Color'].default_value=(*col,1)
    for a_,v_ in k.items():b.inputs[a_.replace('_',' ')].default_value=v_
    return m
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
S=6;hc=bpy.data.hair_curves.new('Bo_vacht');hc.add_curves([S]*NH)
t=np.linspace(0,1,S)[None,:,None];grav=np.array([0,0,-1.])*(L**2)[:,None]*1.6
P=(R[:,None]+D[:,None]*L[:,None,None]*t+grav[:,None]*t*t)
hc.attributes['position'].data.foreach_set('vector',P.astype(np.float32).ravel())
ra=hc.attributes.get('radius') or hc.attributes.new('radius','FLOAT','POINT');ra.data.foreach_set('value',np.tile(np.array([1,1,.9,.7,.45,.1])*.0032,NH).astype(np.float32))
at=hc.attributes.new('kleur','FLOAT_COLOR','CURVE');at.data.foreach_set('color',np.c_[lin(C),np.ones(NH)].astype(np.float32).ravel())
hm=bpy.data.materials.new('vacht');hm.use_nodes=True;nt=hm.node_tree;nt.nodes.clear();ou=nt.nodes.new('ShaderNodeOutputMaterial');hb=nt.nodes.new('ShaderNodeBsdfHairPrincipled');an=nt.nodes.new('ShaderNodeAttribute');an.attribute_name='kleur'
nt.links.new(an.outputs['Color'],hb.inputs['Color']);hb.inputs['Roughness'].default_value=.38;nt.links.new(hb.outputs[0],ou.inputs[0]);hc.materials.append(hm)
hob=bpy.data.objects.new('Bo_vacht',hc);sc.collection.objects.link(hob)
B.data.materials.append(mat('huid',(.5,.07,.05),Roughness=.7));buck.data.materials.append(mat('zink',(.62,.66,.68),Metallic=1.,Roughness=.33));sq1.data.materials.append(mat('houder',(.95,.62,.08),Roughness=.35));sq2.data.materials.append(mat('rubber',(.02,.02,.025),Roughness=.5))
for i,e in enumerate(eyes):
    e.data.materials.append(mat('oogwit',(.95,.93,.9),Roughness=.03));
    # simple iris discs for the .blend
    for r_,cc,o_ in((.205,(.16,.07,.02),.002),(.145,(.004,.004,.005),.004)):
        th=r_/ER;m2=ell((0,0,0),(ER+o_,)*3,seg=96);me=m2.data
        import bmesh
        bm=bmesh.new();bm.from_mesh(me);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.y>-math.cos(th)*(ER+o_)],context='VERTS');bm.to_mesh(me);bm.free()
        me.transform(Matrix.Translation(EYE[i]));me.materials.append(mat('iris',cc,Roughness=.03));m2.name='Bo_iris'
        for p_ in me.polygons:p_.use_smooth=True
bpy.ops.mesh.primitive_plane_add(size=30);bpy.context.object.data.materials.append(mat('vloer',(.55,.66,.70),Roughness=.6));bpy.context.object.name='Vloer'
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.72,.85,1);w.node_tree.nodes['Background'].inputs[1].default_value=.7
def area_(loc,e,sz,col):
    l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=sz;l.color=col;o=bpy.data.objects.new('Licht',l);o.location=loc;o.rotation_euler=(Vector((0,0,1))-Vector(loc)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
area_((3,-4,5),420,1.6,(1,.93,.82));area_((-3.5,3,3.5),380,1.5,(1,.85,.7))
cm=bpy.data.cameras.new('c');co=bpy.data.objects.new('Camera',cm);sc.collection.objects.link(co);co.location=(1.7,-6.1,1.9);co.rotation_euler=(Vector((0,-.1,.98))-co.location).to_track_quat('-Z','Y').to_euler();cm.lens=68;sc.camera=co
sc.render.engine='CYCLES';sc.cycles.samples=40;sc.cycles.use_denoising=True;sc.render.resolution_x=640;sc.render.resolution_y=640;sc.view_settings.view_transform='AgX';sc.render.filepath='/home/claude/bo/still.png'
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/bo/Bo.blend',compress=True)
'x' in sys.argv or bpy.ops.render.render(write_still=True)
