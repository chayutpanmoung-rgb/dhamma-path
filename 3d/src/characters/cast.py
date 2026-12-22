import sys,re;KEY=sys.argv[1]
SK=lambda n:n
SPEC=dict(
 monk=dict(g='male',skin='young_asian_male',wear='monk',tan=(.74,.60,.50),smile=.26,col=('c06417','a04f10','ca6e1e','b45a14'),sash='a56a26',tri=1.0),
 nun=dict(g='female',skin='young_asian_female',wear='monk',angsa='a54e12',tan=(.80,.67,.57),smile=.3,col=('cf7d22','ae6317','d68930','c27120'),sash='a87628',breast=0,tri=1.0),
 smonk=dict(g='male',age='old',old=.75,skin='old_asian_male',wear='monk',tan=(.84,.76,.68),smile=.3,col=('95501c','783c10','a05a24','8a4718'),sash='7d4c1e'),
 tm=dict(g='male',skin='young_asian_male',wear='tm',tan=(.80,.66,.56),smile=.3,hair='short02',hairc=(.34,.24,.19),brow='eyebrow010',tri=1.0),
 tf=dict(g='female',skin='young_asian_female',wear='tf',tan=(.86,.73,.64),smile=.32,hair='braid01',hairc=(.42,.30,.26),brow='eyebrow004',lash=1,tri=1.0),
 elder=dict(g='male',age='old',old=.85,skin='old_asian_male',wear='elder',tan=(.84,.75,.66),smile=.28,hair='short01',hairc=(2.6,2.6,2.5),brow='eyebrow008',browc=(3,3,3)),
 noble=dict(g='male',skin='young_asian_male',wear='noble',tan=(.86,.73,.62),smile=.2,hair='short04',hairc=(.30,.22,.18),brow='eyebrow010'),
 woman=dict(g='female',skin='middleage_asian_female',wear='woman',tan=(.84,.70,.60),smile=.34,hair='long01',hairc=(.24,.17,.15),brow='eyebrow004',lash=1),
 guard=dict(g='male',muscle=1,race=('african',.45),skin='middleage_asian_male',wear='guard',tan=(.80,.15,.09),smile=0,angry=1,hair='afro01',hairc=(.30,.10,.06),brow='eyebrow008',browc=(.25,.12,.08),spear=1),
 sinner=dict(g='male',thin=.6,skin='middleage_asian_male',wear='sinner',tan=(.62,.55,.50),smile=0,sad=1,hair='short01',hairc=(.35,.32,.30),brow='eyebrow010',lo=1),
 deva=dict(g='male',skin='young_asian_male',wear='deva',tan=(.95,.80,.66),smile=.34,hair='short04',hairc=(.2,.15,.13),brow='eyebrow010',lash=1),
 devi=dict(g='female',skin='young_asian_female',wear='devi',tan=(.98,.86,.76),smile=.36,hair='long01',hairc=(.2,.14,.13),brow='eyebrow004',lash=1))
SPEC.update(
 stu=dict(g='male',skin='young_asian_male',wear='mod',tan=(.82,.68,.58),smile=.34,hair='short02',hairc=(.26,.20,.17),brow='eyebrow010',tri=1.0,top='f4f5f3',bot='1d2a4a',belt='2a211c',shoe='17171b',sl=.52,pin='2c4f9a'),
 stg=dict(g='female',skin='young_asian_female',wear='mod',tan=(.88,.75,.66),smile=.36,hair='ponytail01',hairc=(.30,.22,.20),brow='eyebrow004',lash=1,tri=1.0,top='f4f5f3',skirt='1d2a4a',belt='2a211c',shoe='17171b',sock=1,sl=.50,pin='2c4f9a'),
 hij=dict(g='female',skin='young_asian_female',wear='mod',tan=(.86,.72,.62),smile=.36,brow='eyebrow004',lash=1,tri=1.0,top='f4f5f3',skirt='1d2a4a',long=1,belt=None,shoe='17171b',sock=1,sl=.97,out=1,hijab='f2f3f1'),
 man=dict(g='male',age='old',old=.45,skin='middleage_asian_male',wear='mod',tan=(.80,.66,.56),smile=.32,hair='short02',hairc=(.95,1.06,1.22),brow='eyebrow010',browc=(1.3,1.3,1.3),tri=.95,top='eef0ec',bot='3a3f46',belt='2a211c',shoe='2a201a',sl=.55),
 lead=dict(g='male',age='old',old=.3,skin='middleage_asian_male',wear='mod',tan=(.74,.60,.50),smile=.34,hair='short02',hairc=(.36,.32,.30),brow='eyebrow010',tri=.95,top='2f4672',bot='2a2d36',belt='7a4a26',shoe='4a2e1c',sl=.62,mho=1),
 lady=dict(g='female',skin='middleage_asian_female',wear='mod',tan=(.86,.73,.64),smile=.34,hair='long01',hairc=(.28,.20,.18),brow='eyebrow004',lash=1,tri=.95,top='8a3a4a',skirt='2a2838',long=.5,belt='d0a44a',shoe='2a1a1c',sl=.94))
K=SPEC[KEY];src=open('/home/claude/real/mk2.py').read()
base=src.split("exec(compile(src,'base','exec'))")[0]
exec(base)
# ---- รูปร่าง
a=src.index("tgt('macrodetails/asian-male-young',.88)");b=src.index("def clo(path):")
G=K['g'];AG=K.get('age','young');o_=K.get('old',1 if AG=='old' else 0);rc,rw=K.get('race',('caucasian',.12));L=[]
for ag,w in((AG,o_ if AG=='old' else 1),('young',1-o_ if AG=='old' else 0)):
    if w<=0: continue
    L+= [(f'macrodetails/asian-{G}-{ag}',(1-rw)*w),(f'macrodetails/{rc}-{G}-{ag}',rw*w)]
    if K.get('muscle'): L.append((f'macrodetails/universal-{G}-{ag}-maxmuscle-averageweight',w))
    elif K.get('thin'): L+=[(f'macrodetails/universal-{G}-{ag}-minmuscle-minweight',w*K['thin']),(f'macrodetails/universal-{G}-{ag}-minmuscle-averageweight',w*(1-K['thin']))]
    else: L+=[(f'macrodetails/universal-{G}-{ag}-averagemuscle-averageweight',.8*w),(f'macrodetails/universal-{G}-{ag}-minmuscle-averageweight',.2*w)]
if K['smile']: L.append(('expression/units/asian/mouth-corner-puller',K['smile']))
if not K.get('angry') and not K.get('sad'): L+=[(f'expression/units/asian/eyebrows-{q}-inner-up',.75 if G=='female' else .35) for q in('left','right')]
if K.get('angry'): L+=[(f'expression/units/asian/eyebrows-{q}-down',1.0) for q in('left','right')]+[('expression/units/asian/mouth-depression',.5)]+[(f'expression/units/asian/nose-{q}-dilatation',.8) for q in('left','right')]
if K.get('sad'): L+=[(f'expression/units/asian/eyebrows-{q}-inner-up',.9) for q in('left','right')]+[('expression/units/asian/mouth-depression',.6)]
if G=='female': L.append(('breast/female-young-averagemuscle-averageweight-mincup-averagefirmness',1.0));L+=[(f'eyes/{q}-eye-scale-incr',.3) for q in 'lr']
else: L+=[(f'eyes/{q}-eye-scale-incr',.12) for q in 'lr']
src=src[:a]+''.join('tgt(%r,%r);'%x for x in L)+'\n'+src[b:]
def asset(var,mh,ob): return f"_u,_f,_t=objload({ob!r});ASSET[{var!r}]=(mk({var!r},[T(v) for v in clo({mh!r})],_f,_u,_t),_u,_t)\n"
ex='ASSET={}\n';S0='/home/claude/real/sys/'
if K.get('hair'): h=K['hair'];ex+=asset('hair',f'{S0}hair/{h}/{h}.mhclo',f'{S0}hair/{h}/{h}.obj')
if K.get('brow'): h=K['brow'];ex+=asset('brow',f'{S0}eyebrows/{h}/{h}.mhclo',f'{S0}eyebrows/{h}/{h}.obj')
src=src.replace("# ---- กระดูก",ex+"# ---- กระดูก",1).replace("for o in(body,eyes,lash): m=o.","for _o in ASSET.values(): _g=_o[0].vertex_groups.new(name='head');_g.add(range(len(_o[0].data.vertices)),1,'REPLACE')\nfor o in[body,eyes,lash]+[q[0] for q in ASSET.values()]: m=o.",1)
src=src.replace("used=set(","PA={k:(bpy.data.meshes.new_from_object(v[0].evaluated_get(dg)),v[1],v[2]) for k,v in ASSET.items()}\nused=set(",1)
src=src.replace("            if p[0][0].isalpha(): break","            if p[0][0].isalpha():\n                if vs: break\n                continue")
exec(compile(src,'base','exec'))
bpy.context.view_layer.objects.active=arm;bpy.ops.object.mode_set(mode='POSE');bpy.ops.pose.armature_apply();bpy.ops.object.mode_set(mode='OBJECT')
for o in[body,eyes,lash]+[q[0] for q in ASSET.values()]: o.modifiers.clear();o.hide_render=True
NK=J['neck_01'];AR=J['upperarm_r'];AL_=J['upperarm_l'];PV=J['pelvis'].z;KN=J['calf_l'].z;AN=J['foot_l'].z
import time,glob;from mathutils import noise
m2=open('/home/claude/real/mk2.py').read();i0=m2.index("import time,glob;from mathutils import noise");i1=m2.index("LOW,LIN=.355,.2");hd=m2[i0:i1]
hd=hd.replace("def skirt(off,z0,z1,seed,edge):","def skirt(off,z0,z1,seed,edge,FS=1,HEM=1):").replace("d+=1.45*am","d+=1.45*FS*am").replace("d+=(.0065+","d+=FS*(.0065+").replace("d+=.0036*crease","d+=FS*.0036*crease")
exec(hd)
near=lambda p:dom[kd.find(p)[1]]
cloth=[];gold=[];TRI={}
def add(o,tri,part='body'): cloth.append(o);TRI[o.name]=(tri,part);return o
def bake_mod(o):
    n=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));o.modifiers.clear();o.data=n
def solid(o,t,off=-1):
    c=None;m=o.modifiers.new('s','SOLIDIFY');m.thickness=t;m.offset=off;bake_mod(o);[setattr(p,'use_smooth',True) for p in o.data.polygons]
def zcol(o,fn):
    ca=o.data.color_attributes['Col']
    for v,d in zip(o.data.vertices,ca.data):
        c=fn(v.co)
        if c: d.color=[*lin(c),1]
def biggest(bm):
    seen=set();best=[]
    for v in bm.verts:
        if v in seen: continue
        st=[v];seen.add(v);isl=[]
        while st:
            x=st.pop();isl.append(x)
            for e in x.link_edges:
                y=e.other_vert(x)
                if y not in seen: seen.add(y);st.append(y)
        if len(isl)>len(best): best=isl
    b_=set(best);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v not in b_],context='VERTS')
def armpar(p,s):  # 0..1 ต้นแขน 1..2 ปลายแขน
    al=J['upperarm_'+s];el=J['lowerarm_'+s];ha=J['hand_'+s];a1=el-al;a2=ha-el;t1=(p-al).dot(a1)/a1.length_squared;t2=(p-el).dot(a2)/a2.length_squared
    return t1 if t1<1 and t2<=.02 else 1+max(0,t2)
HL=set(('hand','index','middle','ring','pinky','thumb'))
bb=BVHTree.FromObject(colb,bpy.context.evaluated_depsgraph_get())
def shell(name,keepbody,off,vox=.0062,smooth=50,mind=.0085):
    bm=bmesh.new();vm={i:bm.verts.new(PC[i]) for i in used};[bm.faces.new([vm[i] for i in f]) for f in F];bm.normal_update()
    bmesh.ops.delete(bm,geom=[vm[i] for i in used if not keepbody(PC[i],dom[i])],context='VERTS');bmesh.ops.holes_fill(bm,edges=[e for e in bm.edges if e.is_boundary],sides=0);bm.normal_update()
    for v in bm.verts: v.co+=v.normal*(off(v.co) if callable(off) else off)
    me=bpy.data.meshes.new(name);bm.to_mesh(me);bm.free();o=bpy.data.objects.new(name,me);sc.collection.objects.link(o)
    m=o.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=vox;m=o.modifiers.new('s','SMOOTH');m.factor=.6;m.iterations=smooth;bake_mod(o)
    for v in o.data.vertices:
        h=bb.find_nearest(v.co);w=v.co-h[0];dd=w.length*(1 if w.dot(h[1])>0 else -1)
        if dd<mind: v.co=h[0]+h[1]*mind
    return o
def finish_shell(o,delete,fold,planes=(),relax=20,snap=None,arms=None):
    bm=bmesh.new();bm.from_mesh(o.data);planes=list(planes)
    if arms:
        for s,k in(('l',1),('r',-1)):
            q=1 if arms>1 else 0;p0,p1=(J['lowerarm_'+s],J['hand_'+s]) if q else (J['upperarm_'+s],J['lowerarm_'+s]);c_=p0.lerp(p1,arms-q);n_=(p1-p0).normalized()
            vs=[v for v in bm.verts if v.co.x*k>AL_.x-.04 and near(v.co).split('_')[0] in('upperarm','lowerarm','hand') and (v.co-(c_-n_*((c_-v.co).dot(n_)))).length<.085 and (K['wear']!='mod' or armd(v.co)<.062) and (v.co.z>PV+.14 or arms>1) and (arms<1 or (v.co-(p0+n_*((v.co-p0).dot(n_)))).length<.062)];st=set(vs);ge=vs+[e for e in bm.edges if all(x in st for x in e.verts)]+[f for f in bm.faces if all(x in st for x in f.verts)]
            bmesh.ops.bisect_plane(bm,geom=ge,plane_co=c_,plane_no=n_,clear_outer=True)
            planes.append((c_,n_,k))
    ARMP=[p for p in planes if len(p)==3];planes=[p for p in planes if len(p)==2]
    for co_,no_ in planes: bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=co_,plane_no=no_,clear_outer=True)
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if delete(v.co)],context='VERTS');biggest(bm);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.normal_update()
    def rel(n,k=1):
        for _ in range(n):
            hb=[v for v in bm.verts if v.is_boundary and not any(abs((v.co-c).dot(n_))<.003 for c,n_ in planes) and not any(abs((v.co-c).dot(n_))<.004 and v.co.x*k_>AL_.x-.05 for c,n_,k_ in ARMP)]
            bmesh.ops.smooth_vert(bm,verts=hb,factor=.5,use_axis_x=1,use_axis_y=1,use_axis_z=1)
            if snap:
                for v in hb:
                    q=snap(v.co)
                    if q is not None: v.co=v.co.lerp(q,.35)
    rel(relax);bm.normal_update()
    if fold:
        for v in bm.verts: v.co=v.co+v.normal*fold(v.co,v.normal)
    rel(10);bm.normal_update();bm.to_mesh(o.data);bm.free();[setattr(p,'use_smooth',True) for p in o.data.polygons];return o
def loops_of(o):
    bm=bmesh.new();bm.from_mesh(o.data);ad={}
    for e in bm.edges:
        if e.is_boundary: a,b=e.verts;ad.setdefault(a,[]).append(b);ad.setdefault(b,[]).append(a)
    R_=[];vis=set()
    for v in ad:
        if v in vis: continue
        l=[v];vis.add(v)
        while 1:
            n=[x for x in ad[l[-1]] if x not in vis]
            if not n: break
            l.append(n[0]);vis.add(n[0])
        R_.append([x.co.copy() for x in l])
    bm.free();return R_
def resample(l,n):
    P_=[V(p) for p in l]
    for _ in range(4): P_=[(P_[i-1]+P_[i]*2+P_[(i+1)%len(P_)])/4 for i in range(len(P_))]
    L=[0]
    for i in range(len(P_)): L.append(L[-1]+(P_[(i+1)%len(P_)]-P_[i]).length)
    o=[];j=0
    for i in range(n):
        t=L[-1]*i/n
        while L[j+1]<t: j+=1
        o.append(P_[j].lerp(P_[(j+1)%len(P_)],(t-L[j])/max(1e-9,L[j+1]-L[j])))
    return o
def bvh(objs):
    bm=bmesh.new();[bm.from_mesh(o.data) for o in objs];b=BVHTree.FromBMesh(bm);bm.free();return b
PSH=V((.150,0,1.415))
def foldrad(v,n,amp=1):  # รอยพับแผ่จากบ่าซ้าย
    p=v;dx,dz=p.x-PSH.x,p.z-PSH.z;r=math.hypot(dx,dz);ph=math.atan2(-dx,-dz);s=1 if p.y<0 else -1;side=ss(.55,.9,abs(n.x));u=ph*5.2+.35*nz(r*6,ph*2.,s*3)+(.3 if s<0 else 0)
    k=math.floor(u);a_=.45+.55*abs(nz(k*3.7,s*5.1,.5)*1.9);a_*=.35+.65*ss(-.35,.35,nz(r*5+k*2.3,k*1.7,s*9))+.15
    d=.0085*a_*crease(u)*ss(.03,.16,r)*(1-side)+.0032*crease(u*2.3+.7*nz(r*9,ph*3,s))*ss(.05,.2,r)*(1-side)*(.5+nz(p.x*9,p.z*9,s))
    return amp*(d+.0045*crease(p.y*15+(p.z-1.3)*3+.6*nz(p.y*8,p.z*7,2))*side)
def foldtunic(p,n,amp=1):
    aS='l' if p.x>0 else 'r';t=armpar(p,aS)
    if abs(p.x)>AL_.x-.02 and t>.05: return amp*(.0055*crease(t*5+1.1*nz(p.y*9,p.x*7,t*2)+p.y*3)*ss(.1,.6,t))
    lo=ss(NK.z-.1,PV+.12,p.z);an=math.atan2(p.x,-p.y)
    return amp*(.0065*crease(an*2.3+.9*nz(p.x*5,p.z*4,p.y*5))*lo*(.5+.8*abs(nz(an*2,3,p.z*3)))+.004*crease((p.z*13)+3*nz(p.x*4,p.y*4,p.z*3))*(1-ss(.0,.13,abs(p.z-PV-.2)))*ss(.05,.14,abs(p.x)))
def ribbon(name,path,w,col,B,th=.012,off=.006,ple=0,nu=60,n=60,top=True,closed=False,tri=900,edgecol=None):
    """path=(front[(x,z)..],back[(x,z)..]) จากล่างหน้า→บ่า→ล่างหลัง"""
    fr,bk=path;W_=16
    def side(P_,s):
        P_=[V((x,0,z)) for x,z in P_];L=[0]
        for i in range(1,len(P_)): L.append(L[-1]+(P_[i]-P_[i-1]).length)
        out=[]
        for i in range(n):
            t=L[-1]*i/(n-1);j=min(len(P_)-2,max(0,next((q for q in range(len(P_)-1) if L[q+1]>=t),len(P_)-2)));c=P_[j].lerp(P_[j+1],(t-L[j])/(L[j+1]-L[j]+1e-9));d=(P_[j+1]-P_[j]).normalized();wd=V((d.z,0,-d.x));row=[]
            for q in range(W_+1):
                g=c+wd*((q/W_-.5)*w);h=None
                for k in range(12):
                    h=B.ray_cast(V((g.x-math.copysign(k*.008,g.x),s,g.z)),V((0,-s,0)))
                    if h[0]: break
                row.append(V((g.x,(h[0].y if h[0] else 0)+s*off,g.z)))
            out.append(row)
        return out
    A_=side(fr,-1);rows=A_
    if bk:
        B_=side(bk,1)[::-1]
        mid=[]
        for i in range(1,14):
            t=i/14;row=[]
            for q in range(W_+1):
                p0,p1=A_[-1][q],B_[0][q];p=p0.lerp(p1,t);h=B.ray_cast(V((p.x,p.y,2.2)),V((0,0,-1)));row.append(V((p.x,p.y,(h[0].z if h[0] else p.z)+off)))
            mid.append(row)
        rows=A_+mid+B_
    ar=np.array([[list(p) for p in r] for r in rows]).transpose(1,0,2)
    for _ in range(12):
        q=np.pad(ar,((1,1),(1,1),(0,0)),'edge');ar=(q[1:-1,1:-1]*2+q[:-2,1:-1]+q[2:,1:-1]+q[1:-1,:-2]+q[1:-1,2:])/6
    nm=np.cross(np.gradient(ar,axis=0),np.gradient(ar,axis=1));nm/=np.linalg.norm(nm,axis=2,keepdims=True)+1e-9
    if nm[W_//2,n//3][1]>0: nm=-nm
    def smp(M_,u,v):
        a=u*W_;b=v*(M_.shape[1]-1);i=min(W_-1,int(a));j=min(M_.shape[1]-2,int(b));fa,fb=a-i,b-j
        return V((M_[i,j]*(1-fa)*(1-fb)+M_[i+1,j]*fa*(1-fb)+M_[i,j+1]*(1-fa)*fb+M_[i+1,j+1]*fa*fb).tolist())
    def f(u,v):
        if u<.08: x=0;o=th*u/.08
        elif u>.92: x=1;o=th*(1-u)/.08
        else:
            x=(u-.08)/.84;o=th+.002*nz(x*3,v*9,2)-.3*th*(math.exp(-(x/.05)**2)+math.exp(-((1-x)/.05)**2))
            if ple: k=x*ple+.12*nz(v*8,x*2,3);o+=.0055*(crease(k)-.5)
        e=ss(0,.006,v)*(1-ss(.994,1,v));return smp(ar,x,v)+smp(nm,x,v)*(o*e)
    o=grid(name,f,nu,int(n*(5 if bk else 3)),False,col)
    if edgecol:
        ca=o.data.color_attributes['Col'];nv=int(n*(5 if bk else 3))
        for i in range(nu):
            for j in range(nv):
                if i/(nu-1)<.16 or i/(nu-1)>.84 or j<nv*.05 or j>nv*.95: ca.data[i*nv+j].color=[*lin(edgecol),1]
    recalc(o);return add(o,tri)
def band(name,z0,z1,col,objs,wr=1,tri=1600,thk=.0085,bodyonly=False,knots=None,tilt=0):
    AP=[]
    for o in objs: AP+=[v.co for v in o.data.vertices]
    if bodyonly: AP+=[PC[i] for i in used if dom[i].split('_')[0] in('spine','pelvis','thigh')]
    tb=[]
    for i in range(10): z=z0+(z1-z0)*i/9;tb.append(hullr([p for p in AP if abs(p.z-z)<.008 and abs(p.x)<AL_.x+.03],CY,NT))
    tb=np.array(tb);tb=np.apply_along_axis(lambda c:np.convolve(np.pad(c,24,'wrap'),kt,'valid'),1,tb)
    def f(u,v):
        a=(u%1)*NT;i=int(a);fa=a-i;b=v*8.999;j=int(b);fb=b-j;g=lambda q:tb[q][i%NT]*(1-fa)+tb[q][(i+1)%NT]*fa;r=g(j)*(1-fb)+g(j+1)*fb
        k=v*4.2+.55*nz(math.sin(u*TAU)*2.2,math.cos(u*TAU)*2.2,1.5)+.25*nz(math.sin(u*TAU)*5,v*3,4+math.cos(u*TAU)*5)
        r+=thk+.0048*wr*crease(k)-(thk+.004)*(math.exp(-(v/.05)**2)+math.exp(-((1-v)/.05)**2));z=z0+(z1-z0)*v+.004*wr*math.sin(u*TAU*2+1)+tilt*math.cos(u*TAU)
        if knots is not None: pin=math.exp(-((((u+.5)%1-.5)-knots)/.03)**2);zc=(z0+z1)/2;z=(z-zc)*(1-.38*pin)+zc
        return V((math.sin(u*TAU)*r,CY-math.cos(u*TAU)*r,z))
    o=grid(name,f,360,48,True,col);recalc(o);add(o,tri)
    if knots is not None:
        fy=f(knots,.5);KX,KY=fy.x,fy.y;zc=(z0+z1)/2;SB=bvh([o]+[q for q in objs])
        def knot(u,v):
            t=u*TAU;ff=v*math.pi;x=math.sin(ff)*math.cos(t);y=math.sin(ff)*math.sin(t);z=-math.cos(ff);w=1+.10*crease(z*2.2+x*1.1+.3)-.05;return V((KX+x*.032*w,KY-.003-y*.02*w,zc+z*.028*w+.006*x))
        k_=grid(name+'k',knot,70,48,True,col);recalc(k_);add(k_,320)
        for x0,w,L,sw,lift,seed in((KX+.012,.062,.26,.012,.006,1),(KX-.012,.056,.19,-.016,.0125,5)):
            def tl(u,v):
                z=zc-.008-L*v;c=x0+sw*v;ww=w*(.45+.55*ss(0,.3,v));x=c+(u-.5)*ww;h=SB.ray_cast(V((c,-1,z)),V((0,1,0)));y=(h[0].y if h[0] else KY)
                return V((x,y-lift-.006*crease(u*3+.3*nz(v*3,seed,0)+.15)*(1-.3*v)-.004*math.sin(u*math.pi)-.012*(1-ss(0,.22,v)),z+.003*math.sin(u*9)))
            t_=grid(name+'t%d'%seed,tl,46,110,False,col);solid(t_,.0035);tint(t_,col);recalc(t_);add(t_,330)
    return o
def patch(name,pred,off,thick,col,sub=1,tri=700,to=None,relief=None):
    """แผ่นที่แนบตัว: เครื่องประดับ รองเท้า"""
    o=mk(name,PC,F);bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.index not in used],context='VERTS');bm.to_mesh(o.data);bm.free()
    m=o.modifiers.new('s','SUBSURF');m.levels=sub+1;bake_mod(o);bm=bmesh.new();bm.from_mesh(o.data);bm.normal_update();bmesh.ops.delete(bm,geom=[v for v in bm.verts if not pred(v.co)],context='VERTS')
    for _ in range(30): bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if v.is_boundary],factor=.5,use_axis_x=1,use_axis_y=1,use_axis_z=1)
    for v in bm.verts: v.co+=v.normal*(off+(relief(v.co) if relief else 0))
    bm.to_mesh(o.data);bm.free();solid(o,thick,-1);tint(o,col);(gold if to is None else to).append(o);TRI[o.name]=(tri,'body');return o
def lathe(name,prof,c,col,n=36,sx=1,sy=1,tri=600,ridge=0):
    def f(u,v):
        t=v*(len(prof)-1);i=min(len(prof)-2,int(t));k=t-i;r=prof[i][0]*(1-k)+prof[i+1][0]*k;z=prof[i][1]*(1-k)+prof[i+1][1]*k;r*=1+ridge*math.sin(u*TAU*12);return V((c.x+math.sin(u*TAU)*r*sx,c.y-math.cos(u*TAU)*r*sy,c.z+z))
    o=grid(name,f,n*2,max(24,len(prof)*5),True,col);recalc(o);gold.append(o);TRI[o.name]=(tri,'head');return o
def ringgrid(name,p0,p1,off,col,rel=.004,R0=.13,tri=300,rings=2,RM=.075):
    ax_=(p1-p0).normalized();e1=ax_.cross(V((0,1,0))).normalized();e2=ax_.cross(e1)
    def f(u,v):
        d=e1*math.cos(u*TAU)+e2*math.sin(u*TAU);w=(v-.12)/.76;q=p0.lerp(p1,max(0,min(1,w)));h=bb.ray_cast(q+d*R0,-d);r_=min((h[0]-q).length if h[0] else .04,RM)
        o_=off+rel*crease(max(0,min(1,w))*rings+.0)*1.0+.003;o_=o_ if .0<=w<=1 else -.002
        return q+d*(r_+o_)
    o=grid(name,f,56,22,True,col);m=o.modifiers.new('s','SMOOTH');m.factor=.4;m.iterations=2;bake_mod(o);tint(o,col);recalc(o);gold.append(o);TRI[o.name]=(tri,'body');return o
def armring(name,a,b,off,col='e8b23a'):
    for s in 'lr':
        q=1 if a>1 else 0;A0,A1_=(J['lowerarm_'+s],J['hand_'+s]) if q else (J['upperarm_'+s],J['lowerarm_'+s]);ringgrid(name+s,A0.lerp(A1_,a-q),A0.lerp(A1_,b-q),off,col,R0=.085,RM=.036 if a>1 else (.075 if K.get('muscle') else .056))
def anklet(z0,z1):
    for s in 'lr':
        c=J['calf_'+s];f_=J['foot_'+s];L=lambda z:c.lerp(f_,(c.z-z)/(c.z-f_.z));ringgrid('ank'+s,L(z1),L(z0),.003,'e8b23a',R0=.10)
def neckgrid(name,r0,r1,col,L_,off=.004,rel=.0045,rings=3,ruf=.3,tri=1100,to=None):
    B=bodyB();c=V((0,NK.y+.012,NK.z-.0));NU,NV=120,26;pts=np.zeros((NU,NV,3))
    for i in range(NU):
        a=i/NU*TAU;d=V((math.sin(a),-math.cos(a),0));p=c+d*.052;h=B.find_nearest(p);p=h[0];s=0;tr=[p.copy()];ds=.004
        while s<r1+.004:
            n=h[1] if h[1].dot(p-(c-V((0,0,.12))))>0 else -h[1];t_=d*1.0+V((0,0,-.9));t_=(t_-n*t_.dot(n)).normalized();h=B.find_nearest(p+t_*ds);p=h[0];tr.append(p.copy());s+=ds
        for j in range(NV):
            k=(r0-.05+(r1-r0)*j/(NV-1))/ds;q=max(0,min(len(tr)-2,int(k)));pts[i,j]=tr[q].lerp(tr[q+1],max(0,min(1,k-q)))
    for _ in range(10): q=np.pad(pts,((1,1),(0,0),(0,0)),'wrap');q=np.pad(q,((0,0),(1,1),(0,0)),'edge');pts=(q[1:-1,1:-1]*2+q[:-2,1:-1]+q[2:,1:-1]+q[1:-1,:-2]+q[1:-1,2:])/6
    nm=np.cross(np.roll(pts,-1,0)-np.roll(pts,1,0),np.gradient(pts,axis=1));nm/=np.linalg.norm(nm,axis=2,keepdims=True)+1e-9;nm*=1 if nm[0,NV//2][1]<0 else -1
    def f(u,v):
        i=int(round(u*NU))%NU;j=min(NV-1,int(round(v*(NV-1))));e=min(1,v/.06,(1-v)/.06);return V((pts[i,j]+nm[i,j]*(off*e+.003+rel*crease(v*rings+.5)*(1+ruf*math.sin(u*TAU*28))*e)).tolist())
    o=grid(name,f,NU,NV,True,col);recalc(o)
    if to is None: gold.append(o)
    else: to.append(o)
    TRI[o.name]=(tri,'body');return o
def collar(r0,r1,col='e8b23a'): neckgrid('collar',r0,r1,col,None)
def piping(o,col,r=.0055,tri=260):
    for l in loops_of(o):
        if len(l)<24: continue
        E=resample(l,110);n_=len(E)
        def f(u,v):
            i=int(round(u*n_))%n_;T_=(E[(i+1)%n_]-E[i-1]).normalized();b1=T_.cross(V((.13,.31,.94))).normalized();b2=T_.cross(b1);return E[i]+b1*(math.cos(v*TAU)*r)+b2*(math.sin(v*TAU)*r)
        q=grid('pipe',f,n_,9,True,col);recalc(q);cloth.append(q);TRI[q.name]=(tri,'body')
TOR={'spine','clavicle','pelvis'}
# ===== จีวรพระ
def monkrobe(c1,c2,c3,c4,sashc,angsa=None):
    zf=H/1.64;LOW=KN*.66;LIN=KN*.45;zt=NK.z-.345
    rb=grid('low',skirt(.017,LOW,min(1.055,zt),2.,.055,1.4),420,300,True,c1);recalc(rb);add(rb,4200,'skirt')
    sab=grid('sab',skirt(.004,LIN,LOW+.17,7.,-.02,1.25),300,130,True,c2);recalc(sab);add(sab,1300,'skirt')
    if angsa:
        an=shell('angsa',lambda p,d:d.split('_')[0] in('spine','clavicle','pelvis') or (d.startswith('upperarm') and armpar(p,d[-1])<.34) or (d=='neck_01' and p.z<NK.z+.03),.006,mind=.006)
        c0=V((0,NK.y-.02,NK.z+.035));finish_shell(an,lambda p:p.z<PV+.1 or (p-c0).length<.088 or (abs(p.x)>AL_.x-.02 and armpar(p,'l' if p.x>0 else 'r')>.2),lambda p,n:foldtunic(p,n,.5));piping(an,'8f3a08',.004);solid(an,.003);tint(an,angsa);add(an,1500)
    ar,al=AR,AL_
    up=shell('up',(lambda p,d:d.split('_')[0] in TOR or (d=='upperarm_l' and armpar(p,'l')<.70) or (d=='upperarm_r' and p.z>ar.z-.06) or (d=='neck_01' and p.z<NK.z+.03)) if angsa else lambda p,d:not(d.split('_')[0] in HL|{'head','foot','ball','lowerarm','calf'} or (d=='upperarm_r' and p.z<ar.z-.06) or (d=='upperarm_l' and armpar(p,'l')>.70) or p.z<PV-.07 or (d=='neck_01' and p.z>NK.z+.05)),lambda p:.0135+.0035*ss(0,.5,armpar(p,'l'))*(p.x>.12),smooth=60,mind=.0095 if not angsa else .013);print('UP0',len(up.data.vertices),[round(f_(getattr(v.co,a_) for v in up.data.vertices),2) for a_ in 'xz' for f_ in(min,max)])
    global line
    A=V((NK.x+.068,0,NK.z+.012));B=V((ar.x+.012,0,ar.z-.165));sl=(A.z-B.z)/(A.x-B.x);line=lambda x:B.z+(x-B.x)*sl;pn=V((-sl,0,1)).normalized();PSH.x=al.x-.03;PSH.z=NK.z+.015
    ax=(J['lowerarm_l']-al);AL=ax.length;ax=ax.normalized()
    finish_shell(up,lambda p:p.x>al.x-.03 and armpar(p,'l')>.43 and near(p).endswith('arm_l'),lambda p,n:foldrad(p,n,1.3),planes=((B,pn),(V((0,0,zt-.025)),V((0,0,-1)))),relax=22,snap=lambda p:(p+ax*((.43-armpar(p,'l'))*AL)) if p.x>al.x-.05 and p.z>ar.z-.25 and abs(line(p.x)-p.z)>.02 else None)
    print('UP1',len(up.data.vertices),[round(f_(getattr(v.co,a_) for v in up.data.vertices),2) for a_ in 'xz' for f_ in(min,max)]);lp=loops_of(up);solid(up,.0035);tint(up,c1);add(up,4200);UB=bvh([up])
    nl=max(lp,key=lambda l:sum(abs(line(p.x)-p.z)<.014 for p in l));N=380;E=resample(nl,N);dn=V((sl,0,-1)).normalized()
    def pleat(u,v):
        p=E[int(u*N+.5)%N];w=.062
        if v<.08: h=UB.find_nearest(p+dn*.004);n=h[1] if h[1].dot(p-V((0,0,p.z)))>0 else -h[1];t=v/.08;return p-dn*(.004*math.sin(t*math.pi/2))+n*(-.004+.0125*t)
        x=(v-.08)/.92;q=p+dn*(w*x);h=UB.find_nearest(q);n=h[1] if h[1].dot(q-V((0,0,q.z)))>0 else -h[1];k=x*4+.22*nz(u*9,x*1.5,3)+.1*math.sin(u*31);fr=k%1
        return h[0]+n*((.0025+.0068*(1-fr)**.8*(1-.55*x)*ss(0,.1,fr)+.0015*nz(u*24,x*4,5)) if x<.985 else -.002)
    pl_=grid('pleat',pleat,N,72,True,c3);m=pl_.modifiers.new('s','SMOOTH');m.factor=.5;m.iterations=5;bake_mod(pl_);tint(pl_,c3);recalc(pl_);add(pl_,2400)
    x=AL_.x-.052;top=NK.z+.0
    sg=ribbon('sangha',([(x,PV-.07),(x,NK.z-.05)],[(x,PV-.04),(x,NK.z-.05)]),.096,c4,bvh([rb,up,pl_]),th=.016,tri=1500)
    if sashc: band('sash',zt-.037,zt+.075,sashc,[rb,up,pl_,sg],wr=1.25,knots=.012,tri=1900)
W_=K['wear'];GA='e8b23a'
def armd(p):
    s='l' if p.x>0 else 'r';m=9
    for a,b in((J['upperarm_'+s],J['lowerarm_'+s]),(J['lowerarm_'+s],J['hand_'+s])): d=b-a;t=max(0,min(1.25,(p-a).dot(d)/d.length_squared));m=min(m,(p-(a+d*t)).length)
    return m
def top(name,sleeve,off,col,zlow,neck=.075,fold=1,trim=None,neckdrop=.02,tri=4200,vneck=0):
    kb=lambda p,d:d.split('_')[0] in TOR|({'thigh'} if p.z>zlow-.06 else set()) or (d.split('_')[0] in('upperarm','lowerarm') and armpar(p,d[-1])<sleeve+.2) or (d=='neck_01' and p.z<NK.z+.04)
    o=shell(name,kb,off,mind=.009);c0=V((0,NK.y-neckdrop,NK.z+.035))
    dl=lambda p:(p-c0).length<neck or (vneck and p.y<0 and abs(p.x)<.05*(1-(NK.z-p.z)/vneck) and p.z>NK.z-vneck) or (abs(p.x)>AL_.x-.015 and p.z>PV+(.03 if sleeve>1 else .12) and armpar(p,'l' if p.x>0 else 'r')>sleeve+.02 and near(p).split('_')[0] in('upperarm','lowerarm','hand') and (K['wear']!='mod' or armd(p)<.060))
    def sn_(p):
        s='l' if p.x>0 else 'r'
        if abs(p.x)>AL_.x and p.z<AL_.z-.05 and armpar(p,s)>sleeve*.6:
            q=1 if sleeve>1 else 0;a_=(J['hand_'+s]-J['lowerarm_'+s]) if q else (J['lowerarm_'+s]-J['upperarm_'+s]);return p+a_*(sleeve-armpar(p,s))
        if p.z<zlow+.05: return V((p.x,p.y,zlow))
    finish_shell(o,dl,(lambda p,n:foldtunic(p,n,fold)) if fold else None,planes=((V((0,0,zlow)),V((0,0,-1))),),arms=sleeve)
    if trim: piping(o,trim)
    solid(o,.0035);tint(o,col)
    if 0: zcol(o,lambda p:trim if (p-c0).length<neck+.017 or p.z<zlow+.022 or (abs(p.x)>AL_.x-.01 and armpar(p,'l' if p.x>0 else 'r')>sleeve-.09) or (vneck and p.y<0 and p.z>NK.z-vneck-.03 and abs(p.x)<.05*(1-(NK.z-p.z)/vneck)+.016) else None)
    return add(o,tri)
def pants(name,z0,off,col,tri=2600,puff=0):
    o=shell(name,lambda p,d:d.split('_')[0] in('thigh','calf') and p.z>z0-.05 or d=='pelvis' or (d.startswith('spine') and p.z<PV+.13),lambda p:off+puff*ss(z0-.02,z0+.12,p.z)*(1-ss(PV-.12,PV+.02,p.z)),mind=.008,smooth=36)
    finish_shell(o,lambda p:p.z<z0 or p.z>PV+.115,lambda p,n:.006*crease(math.atan2(p.x-(.1 if p.x>0 else -.1),-p.y)*1.6+p.z*3+nz(p.x*6,p.y*6,p.z*4))*ss(PV,PV-.1,p.z)+.0045*crease(p.z*16+2.4*nz(p.x*5,p.y*6,p.z*3))*(1-ss(.0,.12,abs(p.z-KN))),planes=((V((0,0,z0)),V((0,0,-1))),(V((0,0,PV+.115)),V((0,0,1)))));solid(o,.003);tint(o,col);return add(o,tri,'legs')
def boots(col,zt=None,sole='3a2416'):
    zt=zt or AN+.12;foot=lambda p:near(p).split('_')[0] in('foot','ball','calf') and p.z<zt
    o=shell('boot',lambda p,d:d.split('_')[0] in('foot','ball') or (d.startswith('calf') and p.z<zt+.05),.013,vox=.0055,smooth=95,mind=.0035)
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z>zt],context='VERTS')
    for v in bm.verts: v.co.z=max(.002,v.co.z)
    bm.to_mesh(o.data);bm.free();[setattr(p,'use_smooth',True) for p in o.data.polygons];solid(o,.003);tint(o,col);zcol(o,lambda p:sole if p.z<.016 else ('c9a36a' if p.z>zt-.014 else None));return add(o,1800,'legs')
def longskirt(z0,z1,off,col,seed=3,edge=.06,FS=1,bands=(),tri=4200,name='skirt'):
    o=grid(name,skirt(off,z0,z1,seed,edge,FS),420,300,True,col);recalc(o)
    if bands: zcol(o,lambda p:next((c for a_,b_,c in bands if a_<=(p.z-z0)/(z1-z0)<b_),None))
    return add(o,tri,'skirt')
_nb=mk('nohead',PC,[f for f in F if not any(dom[i]=='head' or (dom[i]=='neck_01' and PC[i].z>NK.z+.012) for i in f)]);_nb.hide_render=True;_nb.hide_set(True)
bodyB=lambda *o:bvh([_nb]+list(o))
if W_=='monk': monkrobe(*K['col'],K.get('sash'),K.get('angsa'))
elif W_=='tm':
    pt=pants('pants',AN+.13,.012,'5a4632',puff=.012);bt=boots('6b3f22',AN+.19);skr=lambda a:(lambda p:a+.024*ss(PV+.13,PV+.01,p.z)*(abs(p.x)<AL_.x+.02));tp=top('tunic',.96,skr(.012),'2f6f86',PV-.10,trim='e6c88a',vneck=.10)
    x=AL_.x-.05;rb=ribbon('strap',([(-AL_.x+.045,PV+.03),(x,NK.z-.045)],[(-AL_.x+.045,PV+.03),(x,NK.z-.045)]),.036,'7a4a26',bvh([tp]),th=.007,tri=600,nu=30)
    band('belt',PV+.075,PV+.15,'b9742a',[tp],knots=-.03,tri=1500)
    lp=resample(max(loops_of(tp),key=len) if loops_of(tp) else [V((0,0,0))]*4,4)
    c0=V((0,NK.y-.005,NK.z+.03))
    for j in range(3):
        def sc_(u,v,j=j):
            t=u*TAU;r=.078+.009*j;q=v*TAU;rr=.0185*(1+.07*math.sin(t*5+j*2))+.0035*crease(v*3+u*2.5+j*.3);return V((math.sin(t)*(r+rr*math.cos(q)),c0.y-math.cos(t)*(r*.92+rr*math.cos(q)),c0.z-.004-j*.014+rr*math.sin(q)-.022*math.cos(t)))
        s_=grid('scarf%d'%j,sc_,130,18,True,'e09a2c');recalc(s_);add(s_,520)
    ribbon('scarft',([(.055,NK.z-.21),(.035,NK.z-.03)],None),.062,'e09a2c',bvh([tp,rb]),th=.009,off=.012,ple=3,tri=360,edgecol='b5651a')
    bc=V((-AL_.x+.035,.06,PV-.045))
    def bag(u,v):
        t=u*TAU;f=v*math.pi;s=lambda q:math.copysign(abs(q)**.55,q);x=s(math.sin(f))*s(math.cos(t));y=s(math.sin(f))*s(math.sin(t));z=-s(math.cos(f));return V((bc.x-.035+x*.032-.01*z*z,bc.y+y*.095,bc.z+z*.085-.006*crease(y*2)))
    bg=grid('bag',bag,70,44,True,'8d5a30');recalc(bg);zcol(bg,lambda p:'d9b277' if abs(p.z-bc.z-.02)<.007 or abs(p.z-bc.z)<.005 else None);add(bg,520)
elif W_=='mod':
    sl=K['sl'];zw=PV+.10
    if K.get('bot'): pants('pants',AN+.026,.019,K['bot'],puff=.002,tri=3000)
    else:
        lg=K.get('long',0);z0=AN+.05 if lg==1 else KN-.10 if lg else KN-.05;sk=longskirt(z0,PV+(.135 if K.get('out') else .112),.004 if K.get('out') else .021,K['skirt'],FS=1.5 if lg==1 else 1.9,edge=.04,tri=3600)
    bt_=boots(K['shoe'],AN+.022,sole='101012');tint(bt_,K['shoe']);zcol(bt_,lambda p:'101012' if p.z<.014 else None)
    if K.get('sock'):
        for q in 'lr': patch('sock'+q,lambda p,q=q:near(p) in('calf_'+q,'foot_'+q) and AN+.0<p.z<AN+.13,.0035,.002,'f2f2f0',to=cloth,tri=300)
    if K.get('mho') or K.get('out'): tp=top('shirt',sl,lambda p:.013+(.030 if K.get('out') else .016)*ss(PV+.17,PV+.05,p.z)*(abs(p.x)<AL_.x+.02),K['top'],PV-.10,neck=.060,fold=.95,trim='1f3052' if K.get('mho') else 'e4e6e4',vneck=.04 if K.get('mho') else 0,tri=4000)
    else: tp=top('shirt',sl,lambda p:.010+.006*ss(PV+.13,PV+.22,p.z)*(abs(p.x)<AL_.x+.02),K['top'],zw-.02,neck=.060,fold=.95,vneck=.036,tri=4000)
    vs_=shell('vest',lambda p,d:d.split('_')[0] in TOR and p.z>PV+.02,.0065,mind=.005);finish_shell(vs_,lambda p:p.z<PV+.085 or p.z>AR.z-.035,None);solid(vs_,.0015);tint(vs_,K['top']);add(vs_,900)
    BT=bvh([tp])
    if K.get('belt') and not K.get('mho'): band('belt',PV+.085,PV+.122,K['belt'],[tp],wr=.05,tri=700,thk=.0065)
    if not K.get('hijab'):
        neckgrid('col',.056,.086,'dfe6f0' if K['top'][0]=='f' else K['top'],None,off=.0145,rel=.0015,rings=1,ruf=0,tri=700,to=cloth)
        ribbon('plk',([(0,zw+.0 if not K.get('mho') else PV-.08),(0,NK.z-.095)],None),.030,K['top'],BT,th=.0035,off=.002,tri=260)
        for j in range(5):
            z_=NK.z-.115-j*.062
            if z_<zw+.03: break
            h=BT.ray_cast(V((0,-1,z_)),V((0,1,0)))
            if h[0]: b0=h[0];o=grid('bt%d'%j,lambda u,v,b0=b0:V((b0.x+math.cos(u*TAU)*.0052*math.sin(v*math.pi/2),b0.y-.0085-.002*math.cos(v*math.pi/2),b0.z+math.sin(u*TAU)*.0052*math.sin(v*math.pi/2))),14,5,True,'c9b27a' if K.get('mho') else 'd8dce4');recalc(o);cloth.append(o);TRI[o.name]=(40,'body')
    if K.get('pin'):
        for j in range(4):   # ขีดแทนชื่อปัก ไม่ใส่ตราหรือชื่อโรงเรียน
            ribbon('pin%d'%j,([(.062+j*.013,NK.z-.158),(.062+j*.013,NK.z-.150)],None),.0085,K['pin'],BT,th=.002,off=.0022,tri=20,nu=10,n=6)
    if K.get('hijab'):
        for q in 'lr': ringgrid('slv'+q,J['upperarm_'+q].lerp(J['lowerarm_'+q],.86),J['upperarm_'+q].lerp(J['lowerarm_'+q],1.0),.009,K['top'],R0=.085,RM=.06,rings=1,rel=.002);cloth.append(gold.pop());ringgrid('slw'+q,J['lowerarm_'+q],J['lowerarm_'+q].lerp(J['hand_'+q],.93),.009,K['top'],R0=.085,RM=.05,rings=3,rel=.002,tri=420);cloth.append(gold.pop())
        HD=J['head'];fc=[PC[i] for i in used if dom[i]=='head'];fy=min(p.y for p in fc);ch=min(p.z for p in fc if p.y<fy+.05);FC=V((0,fy+.012,(ch+H)/2-.014))
        hj=shell('hij',lambda p,d:d in('head','neck_01') or (d.split('_')[0] in('spine','clavicle') and p.z>NK.z-.16) or (d.startswith('upperarm') and p.z>AL_.z-.06),lambda p:.016+.014*ss(NK.z+.12,NK.z-.02,p.z),vox=.0062,smooth=80,mind=.007)
        ry=(H-ch)/2;finish_shell(hj,lambda p:(p.y<fy+.085 and (p.x/.063)**2+((p.z-FC.z)/(ry*.76))**2<1) or p.z<NK.z-.125-.05*(1 if p.y<0 else .4)*(1-min(1,abs(p.x)/.17)),lambda p,n:.0058*crease(math.atan2(p.x,-p.y+.02)*2.4+p.z*9+.8*nz(p.x*8,p.y*7,p.z*6))*ss(H-.12,NK.z+.03,p.z),relax=26)
        piping(hj,K['hijab'],.0032,200);solid(hj,.003);tint(hj,K['hijab']);add(hj,2600)
elif W_=='tf':
    sk=longskirt(AN+.05,PV+.17,.010,'2f4a7a',FS=1.1,bands=((0,.03,'e8c061'),(.03,.10,'8a2a4a'),(.10,.118,'e8c061'),(.16,.168,'e8c061')));tp=top('blouse',.98,.010,'f3e3d2',PV+.115,trim='c2557f',neck=.08,fold=.9)
    B_=bvh([tp,sk]);x=AL_.x-.06;sb=ribbon('sabai',([(-AL_.x+.05,PV+.12),(x,NK.z-.045)],[(x-.01,PV-.12),(x,NK.z-.045)]),.105,'c2457a',B_,th=.007,ple=5,tri=1700,edgecol='f0c96a')
    band('belt',PV+.10,PV+.155,GA,[tp,sk,sb],wr=.25,tri=900,thk=.007)
elif W_=='elder':
    sk=longskirt(AN+.07,PV+.13,.010,'efe8d8',FS=1.5,bands=((0,.035,'b5792a'),),edge=.03);B_=bodyB(sk);x=AL_.x-.05
    ribbon('shawl',([(x-.01,PV-.03),(x,NK.z-.045)],[(x-.03,PV-.10),(x,NK.z-.045)]),.15,'f4eee0',B_,th=.008,ple=6,tri=2000,edgecol='b5792a');band('belt',PV+.085,PV+.14,'c9a25a',[sk],bodyonly=True,tri=1100,knots=.03)
    neckgrid('beads',.112,.122,'5a2f16',None,off=.003,rel=.006,rings=1,ruf=.9,tri=500,to=cloth)
elif W_=='noble':
    pt=pants('pants',KN-.06,.016,'7a1f2e',puff=.03);boots('8a5a22',AN+.05);skr=lambda a:(lambda p:a+.052*ss(PV+.13,PV+.0,p.z)*(abs(p.x)<AL_.x+.02));tp=top('coat',.98,skr(.010),'5b2f7a',PV-.13,trim=GA,vneck=.05,fold=.9);band('belt',PV+.07,PV+.16,'c98f22',[tp],knots=.0,tri=1500)
    x=AL_.x-.05;ribbon('sashd',([(-AL_.x+.05,PV+.13),(x,NK.z-.045)],[(x-.02,PV-.02),(x,NK.z-.045)]),.075,'d9a83a',bvh([tp]),th=.007,ple=3,tri=1100,edgecol='8a2a3a');collar(.098,.122)
elif W_=='woman':
    sk=longskirt(AN+.05,PV+.16,.010,'7d2f3a',FS=1.2,bands=((0,.05,'d9a83a'),(.05,.12,'3f2a5a'),(.12,.13,'d9a83a')));zt=AR.z-.055
    tp=shell('chest',lambda p,d:d.split('_')[0] in TOR and p.z<NK.z-.03,.011,mind=.008);finish_shell(tp,lambda p:p.z>zt or p.z<PV+.08,lambda p,n:.007*crease(p.z*22+1.6*nz(p.x*5,p.y*5,p.z*3)+p.x*2),planes=((V((0,0,zt)),V((0,0,1))),(V((0,0,PV+.075)),V((0,0,-1)))));piping(tp,'e2b23c',.004);solid(tp,.004);tint(tp,'3f8f6a');add(tp,2200)
    B_=bodyB(tp,sk);x=AL_.x-.055;sb=ribbon('sabai',([(-AL_.x+.055,PV+.15),(x,NK.z-.045)],[(x-.02,PV-.10),(x,NK.z-.045)]),.12,'e2b23c',B_,th=.007,ple=6,tri=1900,edgecol='b5482a');band('belt',PV+.09,PV+.145,GA,[tp,sk,sb],wr=.2,tri=900,thk=.007);armring('wr',1.80,1.90,.003)
elif W_=='sinner':
    longskirt(KN+.02,PV+.05,.010,'6a6258',FS=2,seed=9,bands=((0,.05,'4d463e'),),tri=2200);band('belt',PV+.02,PV+.06,'4a4036',[],bodyonly=True,tri=500)
elif W_ in('guard','deva','devi'):
    gu=W_=='guard';c1={'guard':'8f1712','deva':'1f7a5c','devi':'b5305f'}[W_];c2={'guard':'2a0f0c','deva':'c23a2a','devi':'3a6fb0'}[W_];z0=KN-.03 if gu else AN+.06
    sk=longskirt(z0,PV+.13,.012,c1,FS=1.6 if not gu else 1.9,bands=((0,.035,GA),(.035,.10,c2),(.10,.115,GA),(.20,.21,GA)),edge=.05);objs=[sk]
    if W_=='devi':
        zt=AR.z-.055;tp=shell('chest',lambda p,d:d.split('_')[0] in TOR and p.z<NK.z-.03,.011,mind=.008);finish_shell(tp,lambda p:p.z>zt or p.z<PV+.07,lambda p,n:.005*crease(p.z*24+1.4*nz(p.x*5,p.y*5,p.z*3)),planes=((V((0,0,zt)),V((0,0,1))),(V((0,0,PV+.075)),V((0,0,-1)))));piping(tp,GA,.005);solid(tp,.004);tint(tp,'e8c25a');add(tp,2000);objs.append(tp)
        x=AL_.x-.055;objs.append(ribbon('sabai',([(-AL_.x+.055,PV+.15),(x,NK.z-.045)],[(x-.02,PV-.25),(x,NK.z-.045)]),.11,'f08fae',bodyB(tp,sk),th=.006,ple=6,tri=1700,edgecol='f3c860'))
    bl=band('belt',PV+.085,PV+.15,'d79a2a',objs,wr=.25,bodyonly=True,tri=1000)
    ribbon('front',([(0,z0+.10),(0,PV+.10)],None),.105 if not gu else .12,c2,bvh([sk,bl]),th=.008,off=.008,ple=2,tri=500,edgecol=GA)
    for s in(1,-1): ribbon('side%d'%s,([(s*.085,PV-.24),(s*.06,PV+.09)],None),.055,'e0a32e' if not gu else '5a1410',bvh([sk,bl]),th=.007,off=.010,ple=1,tri=260,edgecol=GA)
    collar(.098,.158 if not gu else .172);armring('ab',.30,.46,.004);armring('wr',1.72,1.90,.003);anklet(AN+.05,AN+.09)
    HD=J['head'];HT=H;hv=[PC[i] for i in used if dom[i]=='head' and PC[i].z>HT-.10];cx=V((0,sum(p.y for p in hv)/len(hv),0))
    hw=max(abs(p.x) for p in hv);hy=(max(p.y for p in hv)-min(p.y for p in hv))/2
    CD={'guard':.004,'deva':.006,'devi':-.012}[W_];kx=1.19 if gu else 1.2;cx.y+=.012;hy*=1.07
    if gu: lathe('crown',[(1.0*kx,-.085),(1.07*kx,-.08),(1.09*kx,-.06),(1.03*kx,-.045),(1.05*kx,-.03),(.98*kx,-.018)],V((cx.x,cx.y,HT-CD+.012)),GA,sx=hw,sy=hy,ridge=.02,tri=700)
    else: lathe('crown',[(1.0*kx,-.080),(1.09*kx,-.074),(1.12*kx,-.055),(1.04*kx,-.042),(1.06*kx,-.026),(.98*kx,-.01),(.92,.02),(.95,.03),(.80,.05),(.70,.055),(.73,.065),(.58,.09),(.50,.095),(.52,.105),(.38,.135),(.26,.14),(.28,.15),(.16,.20),(.09,.27),(.02,.345),(.0,.35)],V((cx.x,cx.y,HT-CD)),GA,sx=hw,sy=hy,ridge=.012,tri=1500)
    for i in range(7 if gu else 5):  # กระจังรอบมงกุฎ
        a_=(i-(3 if gu else 2))*(.42 if gu else .46);R0=1.045*kx;cc=V((math.sin(a_)*hw*R0,cx.y-math.cos(a_)*hy*R0,HT-.05-CD));hh=.075-.008*abs(i-(3 if gu else 2)) if gu else .06-.006*abs(i-2)
        def fl(u,v,cc=cc,a_=a_,hh=hh):
            t=u*TAU;r=.021*math.sin(min(1,v*1.25+.18)*math.pi)**.8*(1-v)**.35;q=V((math.cos(t)*r,math.sin(t)*r*.35,v*hh));c_,s_=math.cos(-a_),math.sin(-a_);return V((cc.x+q.x*math.cos(a_)+q.y*math.sin(a_),cc.y+q.x*math.sin(a_)-q.y*math.cos(a_),cc.z+q.z))
        o=grid('fl%d'%i,fl,20,16,True,GA);recalc(o);gold.append(o);TRI[o.name]=(90,'head')
    for s in(1,-1):
        c_=V((s*(hw*1.06),cx.y+.0,HT-.135));o=grid('ear%d'%s,lambda u,v,c_=c_:V((c_.x+math.cos(u*TAU)*.009*math.sin(v*math.pi)**.7,c_.y+math.sin(u*TAU)*.018*math.sin(v*math.pi)**.7,c_.z-.03+v*.07)),16,14,True,GA);recalc(o);gold.append(o);TRI[o.name]=(80,'head')
    if gu:
        for s in(1,-1):  # เขี้ยว
            mz=[PC[i] for i in used if dom[i]=='head'];my=min(p.y for p in mz if abs(p.z-(HT-.178))<.012 and abs(p.x)<.03);c_=V((s*.017,my+.004,HT-.176));o=grid('fang%d'%s,lambda u,v,c_=c_:V((c_.x+math.cos(u*TAU)*.0045*(1-v),c_.y-.004*v+math.sin(u*TAU)*.0045*(1-v),c_.z-.020*v)),10,6,True,'f4ecd8');recalc(o);cloth.append(o);TRI[o.name]=(40,'head')
print('parts',len(cloth),len(gold),round(time.time()))
exec(open('/home/claude/real/fin2.py').read())
