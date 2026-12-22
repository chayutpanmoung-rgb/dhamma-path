import bpy,bmesh,gzip,json,math,numpy as np,random,sys
from mathutils import Vector as V,Matrix as M,kdtree
from mathutils.bvhtree import BVHTree
R='/home/claude/real/';D=R+'mpfb2/src/mpfb/data/'
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
# ---- หุ่นคนฐาน + รูปร่างชายเอเชีย
co=[];uv=[];F=[];FT=[];g=''
for l in open(D+'3dobjs/base.obj'):
    p=l.split()
    if not p: continue
    if p[0]=='v': co.append([float(x) for x in p[1:4]])
    elif p[0]=='vt': uv.append([float(x) for x in p[1:3]])
    elif p[0]=='g': g=p[1]
    elif p[0]=='f' and g=='body': q=[x.split('/') for x in p[1:]];F.append([int(a[0])-1 for a in q]);FT.append([int(a[1])-1 for a in q])
co=np.array(co)
def tgt(f,w):
    for l in gzip.open(D+'targets/'+f+'.target.gz','rt'):
        p=l.split()
        if len(p)==4 and p[0][0]!='#': co[int(p[0])]+=w*np.array([float(x) for x in p[1:]])
tgt('macrodetails/asian-male-young',.88);tgt('macrodetails/caucasian-male-young',.12)
tgt('macrodetails/universal-male-young-averagemuscle-averageweight',.8);tgt('macrodetails/universal-male-young-minmuscle-averageweight',.2)
tgt('expression/units/caucasian/mouth-corner-puller',.55)
def clo(path):
    vs=[];sc_={};on=0
    for l in open(path):
        p=l.split()
        if not p: continue
        if p[0] in('x_scale','y_scale','z_scale'): sc_[p[0][0]]=(int(p[1]),int(p[2]),float(p[3]))
        elif p[0]=='verts': on=1
        elif on:
            if p[0][0].isalpha(): break
            if len(p)==1: vs.append(co[int(p[0])].copy())
            elif len(p)>=9:
                a=[int(x) for x in p[:3]];b=[float(x) for x in p[3:9]];s=[abs(co[sc_[k][0]]['xyz'.index(k)]-co[sc_[k][1]]['xyz'.index(k)])/sc_[k][2] for k in 'xyz']
                vs.append(sum(co[a[i]]*b[i] for i in range(3))+np.array(b[3:6])*s)
    return vs
grp=json.load(open(D+'mesh_metadata/basemesh_vertex_groups.json'))
def idx(n): return [i for a,b in grp[n] for i in range(a,b+1)]
gz=co[idx('joint-ground')].mean(0)[1]
T=lambda v:V((v[0]*.1,-v[2]*.1,(v[1]-gz)*.1))
def mk(name,vs,fs,uvs=None,ft=None):
    me=bpy.data.meshes.new(name);me.from_pydata(vs,[],fs);o=bpy.data.objects.new(name,me);sc.collection.objects.link(o)
    if uvs:
        l=me.uv_layers.new(name='UVMap')
        for p,t in zip(me.polygons,ft):
            for li,ti in zip(p.loop_indices,t): l.data[li].uv=uvs[ti]
    for p in me.polygons: p.use_smooth=True
    me.update();return o
body=mk('body',[T(v) for v in co],F,uv,FT)
W=json.load(open(D+'rigs/standard/weights.game_engine.json'))['weights']
for n,l in W.items():
    vg=body.vertex_groups.new(name=n)
    for i,w in l: vg.add([i],w,'REPLACE')
def objload(p):
    a=[];f=[];ft=[]
    for l in open(p):
        q=l.split()
        if q and q[0]=='vt': a.append([float(x) for x in q[1:3]])
        elif q and q[0]=='f': r=[x.split('/') for x in q[1:]];f.append([int(x[0])-1 for x in r]);ft.append([int(x[1])-1 for x in r])
    return a,f,ft
a,f,ft=objload(R+'sys/eyes/low-poly/low-poly.obj');EU,EF=a,ft;eyes=mk('eyes',[T(v) for v in clo(R+'sys/eyes/low-poly/low-poly.mhclo')],f,a,ft)
# ---- กระดูก
rig=json.load(open(D+'rigs/standard/rig.game_engine.json'));rig=rig.get('bones',rig)
arm=bpy.data.objects.new('rig',bpy.data.armatures.new('rig'));sc.collection.objects.link(arm);bpy.context.view_layer.objects.active=arm;bpy.ops.object.mode_set(mode='EDIT')
def pt(h):
    if h['strategy']=='CUBE': return T(co[idx(h['cube_name'])].mean(0))
    if h['strategy']=='MEAN': return T(co[h['vertex_indices']].mean(0))
    return T(co[h['vertex_index']])
for n,b in rig.items(): e=arm.data.edit_bones.new(n);e.head=pt(b['head']);e.tail=pt(b['tail']);e.roll=b.get('roll',0)
for n,b in rig.items():
    if b['parent']: arm.data.edit_bones[n].parent=arm.data.edit_bones[b['parent']]
bpy.ops.object.mode_set(mode='OBJECT')
ew=eyes.vertex_groups.new(name='head');ew.add(range(len(eyes.data.vertices)),1,'REPLACE')
for o in(body,eyes): m=o.modifiers.new('a','ARMATURE');m.object=arm
def rot(n,ax,deg):
    bpy.context.view_layer.update();b=arm.pose.bones[n];h=b.head.copy();b.matrix=M.Translation(h)@M.Rotation(math.radians(deg),4,ax)@M.Translation(-h)@b.matrix
for n in('upperarm_l','upperarm_r'):
    b=arm.data.bones[n];d=b.tail_local-b.head_local;ang=math.degrees(math.atan2(abs(d.x),-d.z));s=1 if n[-1]=='l' else -1;rot(n,'Y',s*(ang-17));print(n,ang)
for s,k in(('l',1),('r',-1)):
    rot('lowerarm_'+s,'X',24 if s=='r' else 12);rot('lowerarm_'+s,'Y',k*9);rot('hand_'+s,'Z',-k*12);rot('thigh_'+s,'Y',k*4.6);rot('foot_'+s,'Y',-k*4.6);rot('foot_'+s,'Z',-k*5)
    for q in('index','middle','ring','pinky'):
        for j in('01','02'): rot(f'{q}_{j}_{s}','X',-13);rot(f'{q}_{j}_{s}','Y',k*7)
bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
pb=bpy.data.meshes.new_from_object(body.evaluated_get(dg));pe=bpy.data.meshes.new_from_object(eyes.evaluated_get(dg))
used=set(i for f in F for i in f);dom={}
for i in used:
    gs=body.data.vertices[i].groups
    dom[i]=body.vertex_groups[max(gs,key=lambda g:g.weight).group].name if gs else ''
PC=[v.co.copy() for v in pb.vertices];H=max(PC[i].z for i in used);J={n:arm.pose.bones[n].head.copy() for n in rig};print('H',H,{k:tuple(round(x,2) for x in J[k]) for k in('neck_01','upperarm_l','upperarm_r','lowerarm_l','hand_l','pelvis','calf_l','foot_l','clavicle_l')})
kd=kdtree.KDTree(len(used));[kd.insert(PC[i],i) for i in used];kd.balance()
colb=mk('col',PC,F)
# ---- ผืนผ้า: พองจากตัวคน + เปลือกช่วงขา แล้วตัดเป็นห่มเฉียง
def shell(off,vox,low):
    bm=bmesh.new();vm={i:bm.verts.new(PC[i]) for i in used};[bm.faces.new([vm[i] for i in f]) for f in F];bm.normal_update()
    def sk_(i):
        d=dom[i];p=PC[i];h=d.split('_')[0]
        return h in('head','hand','index','middle','ring','pinky','thumb','foot','ball') or d=='lowerarm_r' or (d=='upperarm_r' and p.z<J['upperarm_r'].z-.08) or (d=='neck_01' and p.z>J['neck_01'].z+.04)
    bmesh.ops.delete(bm,geom=[vm[i] for i in used if sk_(i)],context='VERTS');bmesh.ops.holes_fill(bm,edges=[e for e in bm.edges if e.is_boundary],sides=0)
    for v in bm.verts: v.co+=v.normal*off
    hb=bmesh.new()
    for i in used:
        if low<PC[i].z<J['pelvis'].z+.10 and dom[i].split('_')[0] in('pelvis','thigh','calf','foot','spine'):
            q=PC[i].copy();c=V((0,.01,q.z));k=1+.1*max(0,(J['pelvis'].z-q.z))/J['pelvis'].z;q=c+(q-c)*k;q.z=PC[i].z;hb.verts.new(q)
    r=bmesh.ops.convex_hull(hb,input=hb.verts);bmesh.ops.delete(hb,geom=[e for e in r['geom_interior'] if isinstance(e,bmesh.types.BMVert)],context='VERTS');bmesh.ops.recalc_face_normals(hb,faces=hb.faces);hb.normal_update()
    for v in hb.verts: v.co+=v.normal*off
    t=bpy.data.meshes.new('t');hb.to_mesh(t);bm.from_mesh(t);me=bpy.data.meshes.new('s');bm.to_mesh(me);o=bpy.data.objects.new('robe',me);sc.collection.objects.link(o)
    m=o.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=vox;m2=o.modifiers.new('sm','SMOOTH');m2.factor=.6;m2.iterations=22
    bpy.context.view_layer.update();n=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));o.modifiers.clear();o.data=n;return o
def cut(o,keep):
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if not keep(v.co)],context='VERTS')
    # เก็บเกาะใหญ่สุด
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
    b=set(best);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v not in b],context='VERTS')
    for _ in range(3): bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if v.is_boundary],factor=.5,use_axis_x=1,use_axis_y=1,use_axis_z=1)
    bm.to_mesh(o.data);bm.free();[setattr(p,'use_smooth',True) for p in o.data.polygons]
nk=J['neck_01'];ar=J['upperarm_r'];hl=J['hand_l'];el=J['lowerarm_l'];arax=(hl-el).normalized()
A=V((nk.x+.075,0,nk.z-.005));B=V((ar.x+.01,0,ar.z-.17));slope=(A.z-B.z)/(A.x-B.x)
line=lambda x:B.z+(x-B.x)*slope
Lo,Li=J['calf_l'].z*.86,J['calf_l'].z*.36
def nd(p): return dom[kd.find(p)[1]]
def k1(p):
    d=nd(p)
    if d.split('_')[0] in('hand','index','middle','ring','pinky','thumb') and (PC[kd.find(p)[1]]-p).length>=.035: d='thigh'
    if d=='lowerarm_r' and p.z<ar.z-.2: d='spine'
    if p.z<Lo or p.z>line(p.x)+(.02 if p.y>0 else 0): return False
    if d in('head','neck_01') or d.endswith('_r') and d.split('_')[0] in('upperarm','lowerarm','hand','index','middle','ring','pinky','thumb'): return p.x>-.12 and d in('neck_01',) and p.z<nk.z
    if d.split('_')[0] in('hand','index','middle','ring','pinky','thumb') and (PC[kd.find(p)[1]]-p).length<.035: return False
    if d=='lowerarm_l' and (p-el).dot(arax)>(hl-el).length*.72: return False
    return True
robe=shell(.024,.0125,.24);cut(robe,k1);print('robe',len(robe.data.vertices))
sab=shell(.008,.016,.16);cut(sab,lambda p:Li<p.z<J['pelvis'].z and abs(p.x)<.3 and True);sab.name='sabong'
# ---- จำลองผ้าให้ทิ้งตัวและยับจริง
colb.modifiers.new('c','COLLISION');colb.collision.thickness_outer=.006;colb.collision.cloth_friction=18
pin=robe.vertex_groups.new(name='pin');bm=bmesh.new();bm.from_mesh(robe.data);bm.verts.ensure_lookup_table()
for v in bm.verts:
    top=line(v.co.x)-v.co.z
    if (v.is_boundary and v.co.z>Lo+.2 and top<.06) : pin.add([v.index],1,'REPLACE')
    elif top<.05: pin.add([v.index],.35,'REPLACE')
bm.free()
tx=bpy.data.textures.new('n','CLOUDS');tx.noise_scale=.16
c=robe.modifiers.new('cl','CLOTH');s=c.settings;s.quality=9;s.mass=.35;s.tension_stiffness=18;s.compression_stiffness=12;s.shear_stiffness=6;s.bending_stiffness=1.8;s.air_damping=2;s.vertex_group_mass='pin';s.pin_stiffness=1;s.shrink_min=-.06
c.collision_settings.distance_min=.006;c.collision_settings.collision_quality=4;c.collision_settings.use_self_collision=True;c.collision_settings.self_distance_min=.004
N=int(sys.argv[1]) if len(sys.argv)>1 else 45;sc.frame_start=1;sc.frame_end=N+1;c.point_cache.frame_end=N+1
import time;t0=time.time()
for f in range(1,N+1): sc.frame_set(f)
print('sim',time.time()-t0)
def bake(o):
    n=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));o.modifiers.clear();o.data=n
bake(robe);m=robe.modifiers.new('s','SMOOTH');m.factor=.5;m.iterations=7;bake(robe)
bm=bmesh.new();bm.from_mesh(robe.data)
hz=[v for v in bm.verts if v.is_boundary and v.co.z<Lo+.12]
mz=sum(v.co.z for v in hz)/len(hz)
for _ in range(10):
    bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if v.is_boundary],factor=.5,use_axis_x=1,use_axis_y=1,use_axis_z=1)
    for v in hz: v.co.z+=(mz-v.co.z)*.12
bm.to_mesh(robe.data);bm.free();[setattr(p,'use_smooth',True) for p in robe.data.polygons]
bv=BVHTree.FromObject(robe,bpy.context.evaluated_depsgraph_get())
# ---- ขอบม้วน (ลูกบวบ) ตามแนวเฉียง
bm=bmesh.new();bm.from_mesh(robe.data);be=[e for e in bm.edges if e.is_boundary];ad={}
for e in be: a,b=e.verts;ad.setdefault(a,[]).append(b);ad.setdefault(b,[]).append(a)
loops=[];vis=set()
for v in ad:
    if v in vis: continue
    l=[v];vis.add(v)
    while 1:
        n=[x for x in ad[l[-1]] if x not in vis]
        if not n: break
        l.append(n[0]);vis.add(n[0])
    loops.append([x.co.copy() for x in l])
print('loops',[(len(l),round(sum(p.z for p in l)/len(l),2)) for l in loops]);bm.free()
nl=max((l for l in loops if len(l)>40 and sum(p.z for p in l)/len(l)>1.05),key=len)
def tube(pts,r,name,flat=1,close=True):
    P=[V(p) for p in pts]
    for _ in range(12): P=[(P[i-1]+P[i]*2+P[(i+1)%len(P)])/4 for i in range(len(P))]
    cu=bpy.data.curves.new(name,'CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=3;sp=cu.splines.new('POLY');sp.points.add(len(P)-1);sp.use_cyclic_u=close
    for i,p in enumerate(P): sp.points[i].co=(*p,1);sp.points[i].radius=1+.18*math.sin(i*.37)+.1*math.sin(i*.83+2)
    o=bpy.data.objects.new(name,cu);sc.collection.objects.link(o);me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o);q=bpy.data.objects.new(name,me);sc.collection.objects.link(q);[setattr(p,'use_smooth',True) for p in me.polygons];return q
cen=lambda p:V((0,0,p.z));parts=[]
for j in range(4):
    pts=[]
    for p in nl:
        q=p.copy();q.z-=j*.0135;h=bv.find_nearest(q);n=(q-V((.0,.01,q.z)));n.z=0;n.normalize();pts.append((h[0] if h[0] and j else q)+n*.006)
    parts.append(tube(pts,.0105,'roll%d'%j))
# ---- สังฆาฏิพาดบ่าซ้าย
def hit(x,z,s):
    lowz=z<ar.z-.16
    for k in range(14 if lowz else 1):
        h=bv.ray_cast(V((x-k*.012,s,z)),V((0,-s,0)))
        if h[0] and (abs(h[1].y)>.35 or lowz) : return V((x,h[0].y+s*.012,z))
    return None
def strip(xc,w,zf,zb):
    n=46;m=9;top=max((bv.ray_cast(V((xc,ar.y+y*.01,2)),V((0,0,-1)))[0] or V((0,0,0))).z for y in range(-6,7))+.055;path=[]
    for i in range(n):
        t=i/(n-1)
        path.append(t)
    vs=[];
    for i in range(n):
        t=i/(n-1)
        for j in range(m):
            x=xc+(j/(m-1)-.5)*w
            if t<.44: z=zf+(top-.09-zf)*t/.44;p=hit(x,z,-1)
            elif t>.56: z=zb+(top-.09-zb)*(1-t)/.44;p=hit(x,z,1)
            else:
                y=None;p=None
            vs.append(p)
    for i in range(n):
        if any(vs[i*m+j] is None for j in range(m)) :
            for j in range(m): vs[i*m+j]=None
    # ต่อช่วงบนบ่าด้วยรังสีจากบน
    a=[i for i in range(n) if vs[i*m] is None];a=[i for i in range(max(2,a[0]),min(n-3,a[-1])+1)];i0,i1=a[0]-1,a[-1]+1;print('over',i0,i1,top)
    for i in a:
        t=(i-i0)/(i1-i0)
        for j in range(m):
            p0,p1=vs[i0*m+j],vs[i1*m+j];y=p0.y+(p1.y-p0.y)*t;h=bv.ray_cast(V((p0.x,y,2)),V((0,0,-1)));vs[i*m+j]=(h[0] if h[0] else V((p0.x,y,top-.055)))+V((0,0,.012))
    for _ in range(9):
        vs=[(vs[k]*2+vs[max(0,k//m-1)*m+k%m]+vs[min(n-1,k//m+1)*m+k%m]+vs[k//m*m+max(0,k%m-1)]+vs[k//m*m+min(m-1,k%m+1)])/6 for k in range(n*m)]
    for k in range(n*m): vs[k]=vs[k]+(V((0,-1,0)) if vs[k].y<0 else V((0,1,0)))*.004*math.cos((k%m)/(m-1)*TAU*2)
    o=mk('sangha',vs,[[i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j] for i in range(n-1) for j in range(m-1)]);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.014;q.offset=0;b=o.modifiers.new('b','BEVEL');b.width=.004;b.segments=2;bake(o);[setattr(p,'use_smooth',True) for p in o.data.polygons];return o
TAU=math.pi*2;sg=strip(A.x+.055,.115,J['pelvis'].z-.12,J['pelvis'].z-.05)
bm=bmesh.new();bm.from_mesh(sab.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z>mz+.016],context='VERTS');bm.to_mesh(sab.data);bm.free()
# ---- ตัดผิวที่อยู่ใต้ผ้าทิ้ง ลดงานเครื่อง และรวมชิ้น
sb=BVHTree.FromObject(sab,bpy.context.evaluated_depsgraph_get())
bo=mk('skin',PC,F,uv,FT);bm=bmesh.new();bm.from_mesh(bo.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.index not in used],context='VERTS')
bm.normal_update()
hid=lambda v:(lambda h:h[0] is not None and h[3]<.06)(bv.ray_cast(v.co+v.normal*.001,v.normal)) or (lambda h:h[0] is not None and h[3]<.09)(sb.ray_cast(v.co+v.normal*.001,v.normal)) or (mz+.02<v.co.z<J['pelvis'].z-.03 and dom.get(v.index,'').split('_')[0] in('thigh','calf','pelvis'))
bad=set(v for v in bm.verts if hid(v));bmesh.ops.delete(bm,geom=[f for f in bm.faces if all(v in bad and all(e.other_vert(v) in bad for e in v.link_edges) for v in f.verts)],context='FACES')
bm.to_mesh(bo.data);bm.free();[setattr(p,'use_smooth',True) for p in bo.data.polygons]
ey=mk('eye',[v.co for v in pe.vertices],[list(p.vertices) for p in pe.polygons],EU,EF)
def dec(o,r):
    m=o.modifiers.new('d','DECIMATE');m.ratio=r;bake(o);[setattr(p,'use_smooth',True) for p in o.data.polygons]
dec(robe,.5);[dec(p,.3) for p in parts];dec(sab,.4);dec(bo,.6)
# ---- เงาซอกผ้า (AO) ลงสีจุดยอด
allo=[robe,sab,sg,bo]+parts;bm=bmesh.new()
for o in allo: bm.from_mesh(o.data)
bv2=BVHTree.FromBMesh(bm);bm.free();random.seed(1);dirs=[]
while len(dirs)<40:
    d=V((random.uniform(-1,1),random.uniform(-1,1),random.uniform(-1,1)))
    if .1<d.length<1: dirs.append(d.normalized())
def ao(o,col,dark,k):
    me=o.data;ca=me.color_attributes.new('Color','FLOAT_COLOR','POINT')
    for v in me.vertices:
        n=v.normal;h=0;t=0
        for d in dirs:
            c=d.dot(n)
            if c<=.05: continue
            t+=c;r=bv2.ray_cast(v.co+n*.004,d,.22)
            if r[0] is not None: h+=c*(1-r[3]/.22)
        a=max(0,1-k*h/max(t,1e-6));ca.data[v.index].color=[dark[i]+(col[i]-dark[i])*a for i in range(3)]+[1]
lin=lambda h:[(lambda c:c/12.92 if c<.04045 else((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4)]
OR,DK=lin('d9680f'),lin('6e2503')
ao(robe,OR,DK,1.5);ao(sab,lin('c4580c'),DK,1.3);ao(sg,lin('d0600d'),DK,1.3);[ao(p,lin('d2640e'),DK,1.5) for p in parts];ao(bo,[.86,.66,.5],[.3,.13,.08],1.1)
def mat(n,tex=None,rough=.8):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=rough
    if tex: i=bpy.data.images.load(tex);t=m.node_tree.nodes.new('ShaderNodeTexImage');t.image=i;i.scale(1024,1024) if i.size[0]>1024 else 0;m.node_tree.links.new(t.outputs[0],b.inputs['Base Color'])
    m.use_backface_culling=False;return m
import glob
sk=mat('skin',glob.glob(R+'sys/skins/young_asian_male/*.png')[0],.55);cl=mat('cloth');em=mat('eye',R+'mh/makehuman/data/eyes/materials/brown_eye.png' if glob.glob(R+'mh/makehuman/data/eyes/materials/brown_eye.png') else sorted(glob.glob(R+'sys/eyes/materials/brown*.png'))[0],.1)
for o in[robe,sab,sg]+parts: o.data.materials.clear();o.data.materials.append(cl)
bo.data.materials.append(sk);ey.data.materials.append(em)
bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in[robe,sab,sg]+parts];bpy.context.view_layer.objects.active=robe;bpy.ops.object.join();robe.name='robe'
bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in(robe,bo,ey)]
bpy.ops.export_scene.gltf(filepath=R+'monk.glb',use_selection=True,export_format='GLB',export_vertex_color='ACTIVE',export_image_format='JPEG',export_jpeg_quality=86,export_animations=False)
print('tri',{o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o in(robe,bo,ey)})
bpy.ops.wm.save_as_mainfile(filepath=R+'monk.blend')
