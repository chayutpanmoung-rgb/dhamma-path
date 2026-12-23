# สุนัขนรก: python3 helldog.py [quick]
import bpy,bmesh,math,sys,numpy as np,re,os
from mathutils import Vector as V,Matrix as M
from mathutils.bvhtree import BVHTree
from PIL import Image,ImageFilter
Q_=len(sys.argv)>1;bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;TAU=math.tau;O='/tmp/kc/out/dog_'
K={};s2l=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4);l2s=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.clip(c,0,None)**(1/2.4)-.055)
lin=lambda h:[float(s2l(np.array(int(h[i:i+2],16)/255))) for i in(0,2,4)]
hs=open('/home/claude/real/kc/kc_help.py').read();exec(hs[hs.index('def glowtex('):hs.index('def glowmat(')])
def obj(n,vs,fs,uvs=None):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(v) for v in vs],[],fs)
    if uvs:
        l=me.uv_layers.new(name='UVMap')
        for p in me.polygons:
            for li in p.loop_indices: l.data[li].uv=uvs[me.loops[li].vertex_index]
    o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);[setattr(p,'use_smooth',True) for p in me.polygons];return o
parts=[]
def spine(P,n):
    P=[np.array(p,float) for p in P];o=[]
    for i in range(n):
        t=i/(n-1)*(len(P)-1);j=min(len(P)-2,int(t));f=t-j;g=lambda q:P[max(0,min(len(P)-1,q))];p0,p1,p2,p3=g(j-1),g(j),g(j+1),g(j+2);o.append(.5*((2*p1)+(p2-p0)*f+(2*p0-5*p1+4*p2-p3)*f*f+(3*p1-p0-3*p2+p3)*f**3))
    return o
def limb(P,n=26,k=20,cap=1):   # P = (x,y,z,รัศมีข้าง,รัศมีบนล่าง)
    S=spine(P,n);vs=[];fs=[]
    for i,p in enumerate(S):
        a,b=S[max(0,i-1)][:3],S[min(n-1,i+1)][:3];t=V(b-a).normalized();sd=V((1,0,0));sd=(sd-t*sd.dot(t)).normalized();up=sd.cross(t).normalized();c=V(p[:3])
        for q in range(k): an=q/k*TAU;vs.append(c+sd*(math.cos(an)*max(.002,p[3]))+up*(math.sin(an)*max(.002,p[4])))
    for i in range(n-1):
        for q in range(k): fs.append([i*k+q,i*k+(q+1)%k,(i+1)*k+(q+1)%k,(i+1)*k+q])
    fs+=[list(range(k))[::-1],[(n-1)*k+q for q in range(k)]];parts.append(obj('p',vs,fs))
    for p in(S[0],S[-1]): ell(p[:3],(p[3],min(p[3],p[4]),p[4]))
def ell(c,r,rot=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=1);o=bpy.context.object;m=M.Diagonal((*r,1))
    if rot: m=rot.to_4x4()@m
    o.data.transform(M.Translation(V([float(q) for q in c]))@m);parts.append(o)
RX=lambda d:M.Rotation(math.radians(d),3,'X')
# ---- ลำตัว คอ หัว
limb([(0,-.30,.500,.082,.095),(0,-.23,.485,.112,.140),(0,-.12,.468,.122,.158),(0,.00,.480,.112,.138),(0,.12,.510,.088,.100),(0,.21,.530,.086,.092),(0,.29,.525,.090,.094),(0,.345,.530,.062,.062)],40,28)
limb([(0,-.235,.535,.090,.115),(0,-.310,.610,.082,.100),(0,-.372,.690,.070,.082),(0,-.405,.745,.060,.066)],20,22)
ell((0,-.425,.768),(.074,.090,.066));limb([(0,-.455,.766,.062,.055),(0,-.510,.746,.049,.051),(0,-.565,.736,.041,.045),(0,-.608,.731,.036,.038)],20,20)
ell((0,-.632,.757),(.023,.019,.017))
limb([(0,-.420,.722,.052,.032),(0,-.490,.690,.040,.022),(0,-.555,.660,.032,.018),(0,-.590,.650,.025,.014)],16,18)   # ขากรรไกรล่างอ้า
for s in(1,-1):
    ell((s*.046,-.430,.735),(.034,.055,.045));ell((s*.030,-.490,.800),(.024,.034,.012),RX(14))   # แก้ม โหนกคิ้ว
    ell((s*.021,-.596,.722),(.018,.036,.027))
    limb([(s*.046,-.392,.806,.026,.012),(s*.058,-.384,.850,.026,.010),(s*.068,-.384,.895,.015,.007),(s*.073,-.392,.930,.003,.003)],14,14)
    # ขาหน้า
    ell((s*.088,-.205,.470),(.052,.088,.120),RX(-14));limb([(s*.100,-.225,.450,.050,.075),(s*.112,-.180,.345,.040,.052),(s*.108,-.195,.250,.031,.037),(s*.104,-.212,.140,.024,.027),(s*.104,-.222,.070,.023,.025),(s*.105,-.240,.034,.032,.026)],30,18)
    # ขาหลัง
    ell((s*.078,.265,.440),(.056,.105,.130),RX(22));limb([(s*.084,.255,.450,.052,.098),(s*.104,.215,.340,.048,.072),(s*.106,.270,.255,.032,.046),(s*.104,.345,.185,.021,.029),(s*.103,.345,.115,.020,.023),(s*.103,.330,.060,.021,.022),(s*.104,.310,.032,.031,.024)],34,18)
    for y0 in(-.262,.288):
        for i,dx in enumerate((-.024,-.008,.008,.024)): ell((s*.105+dx,y0-(.012 if i in(1,2) else .002),.020),(.0105,.026,.018))
    ell((s*.055,-.060,.470),(.070,.130,.120))
limb([(0,.345,.548,.038,.038),(0,.425,.572,.022,.023),(0,.480,.625,.017,.018),(0,.500,.710,.012,.013),(0,.480,.790,.006,.006),(0,.455,.835,.002,.002)],26,12)
bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in parts];bpy.context.view_layer.objects.active=parts[0];bpy.ops.object.join();hi=bpy.context.object;hi.name='hi'
def ap(o): d=bpy.context.evaluated_depsgraph_get();n=bpy.data.meshes.new_from_object(o.evaluated_get(d));o.modifiers.clear();o.data=n;[setattr(p,'use_smooth',True) for p in n.polygons]
m=hi.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=.0050;m=hi.modifiers.new('s','SMOOTH');m.factor=.55;m.iterations=9;ap(hi)
# รายละเอียด: กล้ามเนื้อ ซี่โครง ร่องขน
from mathutils import noise
hi.data.update()
for v in hi.data.vertices:
    x,y,z=v.co;n=v.normal;d=0;side=abs(n.x)
    if -.20<y<.12 and .36<z<.58: d+=.0040*side*math.sin((y+.35*(z-.47))*TAU/.047)*min(1,(y+.20)/.06,(.12-y)/.06)*max(0,1-abs(z-.46)/.10)
    d+=.0018*noise.noise(V((x*26,y*9,z*20)))*(z>.12)+.0012*noise.noise(V((x*70,y*22,z*55)))*(z>.12)
    v.co=v.co+n*d
hi.data.update()
hb=BVHTree.FromObject(hi,bpy.context.evaluated_depsgraph_get())
lo=hi.copy();lo.data=hi.data.copy();sc.collection.objects.link(lo);lo.name='skin';nt_=sum(len(p.vertices)-2 for p in lo.data.polygons);lo.modifiers.new('t','TRIANGULATE');m=lo.modifiers.new('d','DECIMATE');m.ratio=4850/nt_;ap(lo)
# ---- เขี้ยว ตา เล็บ ปลอกคอ เปลวไฟ
def cone(p,d,L,r,uv=None,k=6,bend=(0,0,0),n=5,p_=.8):
    d=V(d).normalized();e1=d.cross(V((.3,.2,.9))).normalized();e2=d.cross(e1);vs=[];uvs=[]
    for i in range(k+1):
        for j in range(n): v=j/(n-1);r_=r*(1-v)**p_+.0002;vs.append(V(p)+d*(L*v)+V(bend)*(v*v)+(e1*math.cos(i/k*TAU)+e2*math.sin(i/k*TAU))*r_);uvs.append((uv(i/k,v) if uv else (.6,.02)))
    return vs,[[i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1] for i in range(k) for j in range(n-1)],uvs
class Bag:
    def __init__(s): s.v=[];s.f=[];s.u=[];s.b=[]
    def add(s,t,bone): b=len(s.v);s.v+=t[0];s.f+=[[i+b for i in f] for f in t[1]];s.u+=t[2];s.b+=[bone]*len(t[0])
bone_=Bag();iron=Bag();glow=Bag()
for s in(1,-1):
    bone_.add(cone((s*.024,-.612,.716),(s*.05,-.05,-1),.040,.0062,bend=(0,.006,0)),'head');bone_.add(cone((s*.018,-.580,.655),(s*.10,-.10,1),.034,.0056,bend=(0,.006,0)),'jaw')
    for i in range(4): y=-.595+.030*i;bone_.add(cone((s*(.029+.0035*i),y+.012,.712),(0,0,-1),.013,.0048,k=4,n=3),'head');bone_.add(cone((s*(.019+.0045*i),y+.018,.660+.010*i),(0,0,1),.012,.0042,k=4,n=3),'jaw')
    bone_.add(cone((s*.008,-.628,.712),(0,0,-1),.012,.0042,k=4,n=3),'head')
    for y0 in(-.262,.288):
        for i,dx in enumerate((-.024,-.008,.008,.024)): bone_.add(cone((s*.105+dx,y0-(.034 if i in(1,2) else .024),.016),(0,-1,-.35),.022,.0055,k=5,n=4),'root')
def ball(c,r,uvf,k=12,n=8):
    vs=[];u=[]
    for i in range(k+1):
        for j in range(n): a=i/k*TAU;b=j/(n-1)*math.pi;vs.append(V(c)+V((math.sin(b)*math.cos(a)*r[0],-math.cos(b)*r[1],math.sin(b)*math.sin(a)*r[2])));u.append(uvf(b))
    return vs,[[i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1] for i in range(k) for j in range(n-1)],u
for s in(1,-1):
    h=hb.ray_cast(V((s*.034,-.80,.779)),V((0,1,0)));e=h[0] if h[0] else V((s*.034,-.50,.779));print('eye',e);glow.add(ball(e+V((s*.004,.004,0)),(.0150,.0115,.0105),lambda b:(.25+.08*min(1,b),.06+.22*min(1,b/1.5))),'head')
# ปลอกคอเหล็กหนาม
c0=V((0,-.318,.622));ax=V((0,-.60,.80)).normalized();e1=V((1,0,0));e2=ax.cross(e1).normalized();NU,NW=32,8;rv_=[]
for i in range(NU):
    d=e1*math.cos(i/NU*TAU)+e2*math.sin(i/NU*TAU)
    for w,off in((-.020,.001),(-.022,.010),(-.016,.014),(.016,.014),(.022,.010),(.020,.001)):
        p=c0+ax*w;h=hb.ray_cast(p+d*.2,-d);r=(h[0]-p).length if h[0] else .09;rv_.append(p+d*(r+off))
b0=len(iron.v);iron.v+=rv_;iron.u+=[(.6,.02)]*len(rv_);iron.b+=['neck']*len(rv_);iron.f+=[[b0+i*6+j,b0+((i+1)%NU)*6+j,b0+((i+1)%NU)*6+j+1,b0+i*6+j+1] for i in range(NU) for j in range(5)]
for i in range(10):
    d=e1*math.cos((i+.5)/10*TAU)+e2*math.sin((i+.5)/10*TAU);h=hb.ray_cast(c0+d*.2,-d);r=(h[0]-c0).length if h[0] else .09;iron.add(cone(c0+d*(r+.012),d,.042,.0095,k=6,n=4),'neck')
# เปลวไฟบนสันหลัง
rg=np.random.default_rng(3);U=lambda a,b:float(rg.uniform(a,b))
def flame(p,d,L,W,bone,bk):
    n=8;k=5;d=V(d).normalized();sd=V((1,0,0)) if abs(d.x)<.8 else V((0,1,0));nn=d.cross(sd).normalized();sd=nn.cross(d);sw=U(-.30,.30);vs=[];u=[];wt=[]
    for i in range(k+1):
        for j in range(n):
            v=j/(n-1);c=V(p)+d*(L*v)+V((sw*L*math.sin(v*4.4)*(.3+.7*v),L*(.50*v*v-.16*math.sin(v*5)),L*.22*v*v));w=W*((v+.22)/1.22)**.45*(1-v)**.8*1.75+.0002;a=i/k*TAU;vs.append(c+sd*(math.cos(a)*w*.62)+nn*(math.sin(a)*w));u.append((.25+.23*math.cos(a+1.57),.10+.88*v))
    b=len(glow.v);glow.add((vs,[[i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1] for i in range(k) for j in range(n-1)],u),bone)
    for i in range(k+1):
        for j in range(n): glow.b[b+i*n+j]=(bone,bk,((j/(n-1))**1.3))
q=0
for i in range(17):
    y=-.43+.050*i;env=math.sin(min(1,(i+2)/9)*math.pi*.5)*(1-.55*max(0,(i-9)/8))
    for x in((0,) if i%2 else (-.026,.026)):
        h=hb.ray_cast(V((x*(1.2 if i>4 else .8),y,1.1)),V((0,0,-1)))
        if not h[0]: continue
        bone='head' if y<-.385 else 'neck' if y<-.27 else 'body';flame(h[0]-V((0,0,.006)),h[1]+V((0,.45,.25)),(.120+U(-.03,.04))*env,.0185+U(-.003,.003),bone,('fa','fb')[q%2]);q+=1
for i in range(3): p=V((0,(.500,.482,.462)[i],(.72,.785,.825)[i]));flame(p,(0,-.1,1),(.05,.07,.085)[i],.0105,'tail2',('fa','fb')[i%2])
bO=obj('teeth',bone_.v,bone_.f,bone_.u);iO=obj('iron',iron.v,iron.f,iron.u);gO=obj('flame',glow.v,glow.f,glow.u)
for o in(bO,iO,gO):
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free()
ton=obj('ton',*ball((0,-.530,.690),(.020,.062,.0065),lambda b:(.6,.02),k=8,n=6)[:2])
# ---- โครงกระดูก
ar=bpy.data.armatures.new('rig');arm=bpy.data.objects.new('rig',ar);sc.collection.objects.link(arm);bpy.context.view_layer.objects.active=arm;bpy.ops.object.mode_set(mode='EDIT')
BN=dict(root=((0,0,0),(0,0,.1),None),body=((0,.15,.50),(0,-.15,.50),'root'),neck=((0,-.25,.56),(0,-.38,.70),'body'),head=((0,-.40,.745),(0,-.60,.745),'neck'),jaw=((0,-.425,.722),(0,-.59,.652),'head'),earl=((.046,-.39,.81),(.072,-.39,.92),'head'),earr=((-.046,-.39,.81),(-.072,-.39,.92),'head'),tail1=((0,.36,.53),(0,.48,.63),'body'),tail2=((0,.48,.63),(0,.47,.83),'tail1'),fa=((0,0,.60),(0,0,.72),'body'),fb=((0,.1,.60),(0,.1,.72),'body'))
for n,(h,t,p) in BN.items(): e=ar.edit_bones.new(n);e.head=h;e.tail=t;e.parent=ar.edit_bones[p] if p else None
bpy.ops.object.mode_set(mode='OBJECT')
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(max(0,min(1,(x-a)/(b-a))))
def wts(p):
    x,y,z=p;w={}
    if y>.345 and z>.50: t1=ss(.345,.40,y);t2=ss(.60,.68,z);return {'body':1-t1,'tail1':t1*(1-t2),'tail2':t1*t2}
    a=(V(p)-V((0,-.25,.56))).dot(V((0,-.68,.73)));nk=ss(-.06,.06,a)*(z>.45);hd=ss(.17,.235,a) if y<-.33 else 0;hd=max(hd,ss(-.44,-.47,y)*(z>.60))
    jl=.722+(y+.425)*.30;jw=(1-ss(jl-.006,jl+.010,z))*ss(-.425,-.455,y)*(z>.60);er=ss(.812,.845,z)*(abs(x)>.03)*(y>-.43)
    bd=ss(.22,.40,z)
    w={'jaw':hd*jw,'earl' if x>0 else 'earr':hd*(1-jw)*er,'head':hd*(1-jw)*(1-er),'neck':nk*(1-hd),'body':(1-nk)*(1-hd)*bd,'root':(1-nk)*(1-hd)*(1-bd)};return w
def setw(o,f):
    for i,v in enumerate(o.data.vertices):
        for n,x in f(i,v.co).items():
            if x>.004: (o.vertex_groups.get(n) or o.vertex_groups.new(name=n)).add([i],x,'REPLACE')
    o.modifiers.new('a','ARMATURE').object=arm;o.parent=arm
bw=lambda bag:(lambda i,p:{bag.b[i]:1} if isinstance(bag.b[i],str) else {bag.b[i][0]:1-bag.b[i][2],bag.b[i][1]:bag.b[i][2]})
# เปลวที่คอและหาง: ตามกระดูกหลักมากกว่า
for i,b in enumerate(glow.b):
    if not isinstance(b,str) and b[0]!='body': glow.b[i]=(b[0],b[1],b[2]*0)
# ---- วัสดุและภาพ
def bakeset():
    global Pp
    sc.render.engine='CYCLES';sc.cycles.device='CPU';bpy.ops.object.select_all(action='DESELECT');lo.select_set(True);bpy.context.view_layer.objects.active=lo;bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=math.radians(66),island_margin=.004);bpy.ops.object.mode_set(mode='OBJECT')
    for o in(bO,iO,gO,ton): o.hide_render=True
    def nm(o):
        m=bpy.data.materials.new('b');m.use_nodes=True;o.data.materials.clear();o.data.materials.append(m);return m
    m=nm(lo);mh=nm(hi);nt=mh.node_tree;g=nt.nodes.new('ShaderNodeNewGeometry');a=nt.nodes.new('ShaderNodeVectorMath');a.operation='ADD';a.inputs[1].default_value=(1,1,1);e=nt.nodes.new('ShaderNodeEmission');nt.links.new(g.outputs['Position'],a.inputs[0]);nt.links.new(a.outputs[0],e.inputs[0]);nt.links.new(e.outputs[0],nt.nodes['Material Output'].inputs[0])
    def b(kind,s,sp):
        im=bpy.data.images.new(kind,s,s,float_buffer=True,is_data=True);n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;m.node_tree.nodes.active=n;sc.cycles.samples=sp;bpy.ops.object.select_all(action='DESELECT');hi.select_set(True);lo.select_set(True);bpy.context.view_layer.objects.active=lo;bpy.ops.object.bake(type=kind,use_selected_to_active=True,cage_extrusion=.012,max_ray_distance=.03,margin=8,normal_space='TANGENT');r=np.empty(s*s*4,np.float32);im.pixels.foreach_get(r);return r.reshape(s,s,4)[...,:3]
    sc.world=bpy.data.worlds.new('w');sc.world.light_settings.distance=.12
    S=1024;Pp=b('EMIT',S,1)-1;N=b('NORMAL',S,1);A=b('AO',512,14)[...,0];A=np.asarray(Image.fromarray((np.clip(A,0,1)*255).astype(np.uint8)).resize((S,S),Image.BICUBIC),np.float32)/255
    x,y,z=Pp[...,0],Pp[...,1],Pp[...,2];S01=lambda a,b,q:(lambda t:t*t*(3-2*t))(np.clip((q-a)/(b-a),0,1))
    def fn(p,f,sd,oc=3):
        r=0;a=1;rr=np.random.default_rng(sd)
        for i in range(oc):
            for j in range(3): k=rr.normal(0,1,3);k=k/np.linalg.norm(k)*f*TAU;r=r+a*np.sin(p@k.astype(np.float32)+rr.uniform(0,6.28))
            f*=2.1;a*=.55
        return r/3
    n1=fn(Pp,5,1);n2=fn(Pp*np.array([1,.35,1]),38,2);c=np.array([.021,.018,.018])*(1+.35*n1+.35*n2)[...,None];c=np.clip(c,.004,1)
    # รอยไหม้แดงบนหลัง
    from scipy.spatial import cKDTree
    top=S01(.44,.60,z)*S01(-.40,-.30,y)*(1-S01(.33,.42,y));cell=.052;rr=np.random.default_rng(5);G=np.stack(np.meshgrid(*[np.arange(q) for q in(10,24,20)],indexing='ij'),-1).reshape(-1,3);pts=(G+rr.uniform(.05,.95,G.shape))*cell+np.array([-.26,-.72,-.03]);T=cKDTree(pts);w=np.stack([fn(Pp,12,20+i,2) for i in range(3)],2)*.008;q=(Pp+w).reshape(-1,3);_,ix=T.query(q,k=3,workers=2);a_=pts[ix[:,0]];r=np.full(len(q),9.)
    for j in(1,2): bb=pts[ix[:,j]];e_=bb-a_;L=np.linalg.norm(e_,axis=1)+1e-9;r=np.minimum(r,np.abs(((q-(a_+bb)/2)*e_).sum(1)/L))
    d=r.reshape(S,S);mk=np.clip(top*(.80+1.15*fn(Pp,3.2,40,2)),0,1);wd=.0034*mk*np.clip(.8+.6*fn(Pp,9,41,2),.2,1.5)+1e-5;core=(1-S01(wd*.3,wd,d))*(mk>.08);halo=np.exp(-d/.0055)*mk
    em=core[...,None]*np.array([1.,.17,.006])+(halo**1.6)[...,None]*np.array([.30,.016,.0])
    mouth=S01(-.44,-.47,y)*S01(.030,.024,np.abs(x))*((z<.722)&(z>.668+(-.0)*y))*(np.abs(N[...,2]-.5)>=0);jl=.700+(y+.46)*.18;mouth=S01(-.45,-.48,y)*np.exp(-((z-jl)/.013)**2)*(np.abs(x)<.030)
    c=c*(1-mouth[...,None])+np.array([.10,.008,.008])*mouth[...,None];nose=(y<-.640)&(z>.738);c[nose]=[.006,.006,.006]
    er=np.minimum(np.linalg.norm(Pp-np.array([.036,-.500,.779]),axis=2),np.linalg.norm(Pp-np.array([-.036,-.500,.779]),axis=2));em+=np.exp(-(er/.022)**2)[...,None]*np.array([.35,.03,.001])
    c=c*np.clip(A*1.15,.15,1)[...,None]*(1-.6*halo[...,None])
    def sv(a,f,srgb,s): Image.fromarray((np.clip(l2s(a) if srgb else a,0,1)*255+.5).astype(np.uint8)[::-1]).resize((s,s),Image.LANCZOS).save(O+f,quality=92)
    sv(c,'c.jpg',True,1024);sv(em,'em.jpg',True,1024);sv(N,'n.jpg',False,1024);hi.hide_render=True
def mat(n,c=None,tex=None,nrm=None,em=None,rough=.6,metal=0,es=1):
    m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if c: b.inputs['Base Color'].default_value=(*lin(c),1)
    for f,s in((tex,'Base Color'),(em,'Emission Color')):
        if f: t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f);nt.links.new(t.outputs[0],b.inputs[s])
    if em: b.inputs['Emission Strength'].default_value=es
    if nrm: t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(nrm);t.image.colorspace_settings.name='Non-Color';w=nt.nodes.new('ShaderNodeNormalMap');nt.links.new(t.outputs[0],w.inputs[1]);nt.links.new(w.outputs[0],b.inputs['Normal'])
    return m
def setm(o,m): o.data.materials.clear();o.data.materials.append(m)
glowtex(128);bakeset()
setm(lo,mat('fur',None,O+'c.jpg',O+'n.jpg',O+'em.jpg',.62,0,1.2));setm(bO,mat('bone','e8dcba',rough=.4));setm(iO,mat('iron','565a62',rough=.42,metal=.8));setm(gO,mat('flame',None,O+'fc.png',None,O+'fe.png',.55,0,1.0));setm(ton,mat('tongue','7a1c22',rough=.35))
setw(lo,lambda i,p:wts(p));setw(bO,bw(bone_));setw(iO,bw(iron));setw(gO,bw(glow));setw(ton,lambda i,p:{'jaw':1})
SC=.84
for o in(lo,bO,iO,gO,ton): o.data.transform(M.Scale(SC,4))
bpy.context.view_layer.objects.active=arm;bpy.ops.object.mode_set(mode='EDIT')
for e in ar.edit_bones: e.head,e.tail=e.head*SC,e.tail*SC
bpy.ops.object.mode_set(mode='OBJECT')
# ---- ท่ายืนหายใจ
P=arm.pose.bones
for b in P: b.rotation_mode='QUATERNION'
def rv(n,ax,deg):
    bpy.context.view_layer.update();b=P[n];h=b.head.copy();b.matrix=M.Translation(h)@M.Rotation(math.radians(deg),4,V(ax))@M.Translation(-h)@b.matrix
ac=bpy.data.actions.new('idle');arm.animation_data_create();arm.animation_data.action=ac
for fr in range(0,97,6):
    t=fr/96
    for b in P: b.matrix_basis=M()
    bpy.context.view_layer.update();s=lambda k,ph=0:math.sin(t*TAU*k+ph)
    b=P['body'];b.matrix=M.Translation((0,0,.0045*s(2)))@b.matrix;rv('body',(1,0,0),.7*s(2));rv('neck',(1,0,0),1.6*s(2,.6)+1.5*s(1));rv('neck',(0,0,1),4*s(1,.4));rv('head',(0,0,1),7*s(1));rv('head',(1,0,0),2*s(2,1.2));rv('jaw',(1,0,0),2.5+3.5*s(4));rv('tail1',(0,0,1),9*s(2));rv('tail2',(0,0,1),11*s(2,-.9));rv('earl',(1,0,0),4*max(0,s(3)));rv('earr',(1,0,0),4*max(0,s(3,1.7)));rv('fa',(1,0,0),8*s(4));rv('fa',(0,1,0),6*s(3));rv('fb',(1,0,0),8*s(4,2.2));rv('fb',(0,1,0),6*s(3,1.5))
    for b in P: b.keyframe_insert('rotation_quaternion',frame=fr)
    P['body'].keyframe_insert('location',frame=fr)
arm.animation_data.action=None;tr=arm.animation_data.nla_tracks.new();tr.name='idle';st=tr.strips.new('idle',0,ac)
try: st.action_slot=ac.slots[0]
except Exception: pass
for b in P: b.matrix_basis=M()
OB=[lo,bO,iO,gO,ton]
for o in OB:
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
    if len(o.vertex_groups)>1: bpy.ops.object.vertex_group_limit_total(limit=4);bpy.ops.object.vertex_group_normalize_all(lock_active=False)
bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in OB+[arm]]
sc.render.fps=24;bpy.ops.export_scene.gltf(filepath='/tmp/kc/out/helldog.glb',use_selection=True,export_format='GLB',export_image_format='AUTO',export_animations=True,export_animation_mode='NLA_TRACKS',export_def_bones=False,export_optimize_animation_size=True,export_force_sampling=True,export_frame_step=2)
print('done dog',{o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o in OB},'top',max(v.co.z for v in lo.data.vertices))
