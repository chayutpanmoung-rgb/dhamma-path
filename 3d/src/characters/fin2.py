from PIL import Image,ImageFilter
T0=time.time()
def join(L,name):
    bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in L];bpy.context.view_layer.objects.active=L[0]
    if len(L)>1: bpy.ops.object.join()
    L[0].name=name;return L[0]
smooth=lambda o:[setattr(p,'use_smooth',True) for p in o.data.polygons]
# ===== น้ำหนักกระดูกของผ้า
F2=[f for f in F if not any(dom[i].split('_')[0] in HL|{'lowerarm'} for i in f)];bb2=BVHTree.FromPolygons(PC,F2)
def bodyw(p,na=False):
    h=(bb2 if na else bb).find_nearest(p);f=(F2 if na else F)[h[2]];w={};tot=0
    for i in f:
        k=1/((PC[i]-h[0]).length+1e-4);tot+=k
        for g in body.data.vertices[i].groups: n=body.vertex_groups[g.group].name;w[n]=w.get(n,0)+k*g.weight
    return {n:x/tot for n,x in w.items()}
ARMK=False
def armnear(p,o=None):
    if not ARM_[0]: return False
    s='l' if p.x>0 else 'r';a=J['lowerarm_'+s];b=J['hand_'+s];d=b-a;t=max(0,min(1.3,(p-a).dot(d)/d.length_squared));return (p-(a+d*t)).length<(.13 if ARM_[0]==2 else .058 if ARM_[0]==3 else .066) and (ARM_[0]>=2 or (p-a).dot(d)/d.length_squared<.62)
ARM_=[False]
def skirtw(p):
    h=ss(PV+.03,PV-.20,p.z);s=ss(-.12,.12,p.x);k=ss(KN+.12,KN-.16,p.z)*.62;w={'pelvis':1-h}
    for n,q in(('l',s),('r',1-s)): w['thigh_'+n]=h*q*(1-k);w['calf_'+n]=h*q*k
    return w
def weigh(o,part):
    acc={}
    for v in o.data.vertices:
        if part=='skirt': w=skirtw(v.co) if v.co.z<PV+.03 else bodyw(v.co,True)
        elif part=='head': w={'head':1}
        else:
            w=bodyw(v.co,part=='legs' or (v.co.z<PV+.22 and not armnear(v.co)))
            if v.co.z<PV+.0 and part!='legs' and not armnear(v.co): w=skirtw(v.co)
            for n in list(w):
                pass
        for n,x in w.items():
            if x>.004: acc.setdefault(n,[]).append((v.index,x))
    for n,l in acc.items():
        g=o.vertex_groups.new(name=n)
        for i,x in l: g.add([i],x,'REPLACE')
lows=[];q3=K.get('tri',.72)
for o in cloth:
    q=o.copy();q.data=o.data.copy();sc.collection.objects.link(q);n=sum(len(p.vertices)-2 for p in q.data.polygons);tri,part=TRI[o.name]
    q.modifiers.new('t','TRIANGULATE');m=q.modifiers.new('d','DECIMATE');m.ratio=min(1,tri*q3/n);bake_mod(q);ARM_[0]=(2 if o.name[:3] in('slv','slw') else ARMK and o.name.startswith('coat'));weigh(q,part);lows.append(q)
for o in gold:
    n=sum(len(p.vertices)-2 for p in o.data.polygons);tri,part=TRI[o.name];o.modifiers.new('t','TRIANGULATE');m=o.modifiers.new('d','DECIMATE');m.ratio=min(1,tri/n);bake_mod(o);ARM_[0]=2 if o.name[:2] in('wr','ab') else False;weigh(o,part);smooth(o)
print('weights',round(time.time()-T0))
hi=join(cloth,'hi');lo=join(lows,'cloth');smooth(lo);allB=bvh([hi]);
# ===== ผิวที่เห็น
bo=mk('skin',PC,F,uv,FT);bm=bmesh.new();bm.from_mesh(bo.data);bm.verts.ensure_lookup_table();bm.normal_update()
def cov(v):
    if dom[v.index].split('_')[0]=='head' or dom[v.index].split('_')[0] in HL: return False
    for t in(V((0,0,0)),V((.25,0,0)),V((-.25,0,0)),V((0,0,.25)),V((0,0,-.25))):
        h=allB.ray_cast(v.co-v.normal*.004,(v.normal+t).normalized(),.075 if v.co.z>PV-.02 else .16)
        if h[0] is None: return False
    return True
c_=set(v for v in bm.verts if v.index in used and cov(v))
for _ in range(2): c_=set(v for v in c_ if all(e.other_vert(v) in c_ for e in v.link_edges))
bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.index not in used or v in c_],context='VERTS')
lay=bm.verts.layers.int.new('src')
bm.to_mesh(bo.data);bm.free()
for v in bo.data.vertices: pass
bmw={}
def skinw(o):
    acc={}
    for v in o.data.vertices:
        for n,x in bodyw(v.co).items():
            if x>.004: acc.setdefault(n,[]).append((v.index,x))
    for n,l in acc.items():
        g=o.vertex_groups.new(name=n)
        for i,x in l: g.add([i],x,'REPLACE')
m=bo.modifiers.new('ss','SUBSURF');m.levels=1;bake_mod(bo);m=bo.modifiers.new('d','DECIMATE');m.ratio=.20 if q3>=1 else .14;bake_mod(bo);smooth(bo);skinw(bo)
def rigid(name,pm): 
    o=mk(name,[v.co for v in pm[0].vertices],[list(p.vertices) for p in pm[0].polygons],pm[1],pm[2]);g=o.vertex_groups.new(name='head');g.add(range(len(o.data.vertices)),1,'REPLACE');return o
ey=rigid('eye',(pe,EU,EF));extra={k:rigid(k,v) for k,v in PA.items()}
if K.get('lash'): extra['lash']=rigid('lash',(pl,LU,LF))
if K.get('hair')=='long01' and 'hair' in extra or K.get('hair')=='braid01': # ปลายผมตามลำตัว
    o=extra['hair'];g=o.vertex_groups['head'];s=o.vertex_groups.new(name='spine_03')
    for v in o.data.vertices:
        t=ss(NK.z+.06,NK.z-.10,v.co.z);g.add([v.index],1-t,'REPLACE');s.add([v.index],t,'REPLACE')
if 'hair' in extra:
    o=extra['hair'];n=sum(len(p.vertices)-2 for p in o.data.polygons)
    if n>3200*q3: m=o.modifiers.new('d','DECIMATE');m.ratio=3200*q3/n;bake_mod(o);smooth(o)
# ===== อบภาพ
bpy.ops.object.select_all(action='DESELECT');lo.select_set(True);bpy.context.view_layer.objects.active=lo;bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=math.radians(62),island_margin=.004,area_weight=.3);bpy.ops.object.mode_set(mode='OBJECT')
colb.hide_render=True;colb.hide_set(True)
for o in list(extra.values())+[ey]: o.hide_render=True
sc.render.engine='CYCLES';sc.cycles.device='CPU'
def nodes(o,vc=False):
    m=bpy.data.materials.new(o.name+'_m');m.use_nodes=True;nt=m.node_tree;o.data.materials.clear();o.data.materials.append(m)
    if vc: e=nt.nodes.new('ShaderNodeEmission');a=nt.nodes.new('ShaderNodeVertexColor');a.layer_name='Col';nt.links.new(a.outputs[0],e.inputs[0]);nt.links.new(e.outputs[0],nt.nodes['Material Output'].inputs[0])
    return m
nodes(hi,True);ml=nodes(lo);ms=nodes(bo);S_=1536
def bk(kind,obj,mat,size,spl,src_=None):
    im=bpy.data.images.new(kind+obj.name,size,size,is_data=True);n=mat.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;mat.node_tree.nodes.active=n;sc.cycles.samples=spl;bpy.ops.object.select_all(action='DESELECT')
    if src_: src_.select_set(True)
    obj.select_set(True);bpy.context.view_layer.objects.active=obj
    if src_: bpy.ops.object.bake(type=kind,use_selected_to_active=True,cage_extrusion=.012,max_ray_distance=.03,margin=8,normal_space='TANGENT')
    else: bpy.ops.object.bake(type=kind,margin=8)
    a_=np.empty(size*size*4,np.float32);im.pixels.foreach_get(a_);return a_.reshape(size,size,4)[...,:3]
sc.world=bpy.data.worlds.new('w');sc.world.light_settings.distance=.16
nor=bk('NORMAL',lo,ml,S_,1,hi);colr=bk('EMIT',lo,ml,S_,1,hi);bo.hide_render=True;ao1=bk('AO',lo,ml,1024,16,hi)[...,0];bo.hide_render=False;lo.hide_render=True;aos=bk('AO',bo,ms,1024,16)[...,0]
up2=lambda a,s:np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1)).resize((s,s),Image.BICUBIC),np.float32)/255
s2l=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4);l2s=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.clip(c,0,None)**(1/2.4)-.055)
O=R+'out/'+KEY+'_';import os;os.makedirs(R+'out',exist_ok=True)
def sv(a,f,srgb,size=1024): Image.fromarray((np.clip(l2s(a) if srgb else a,0,1)*255+.5).astype(np.uint8)[::-1]).resize((size,size),Image.LANCZOS).save(O+f,quality=92)
rng=np.random.default_rng(3);A1=np.clip(up2(ao1,S_),0,1)[...,None];cc=colr*np.power(A1,np.array([.7,1.0,1.15])*1.2);cc=cc*(1+.03*rng.normal(0,1,(S_,S_,1)))
sv(cc,'c.jpg',True);sv(nor,'n.jpg',False)
sk_=np.asarray(Image.open(glob.glob(R+'sys/skins/'+K['skin']+'/*.png')[0]).convert('RGB').resize((2048,2048)),np.float32)[::-1]/255;Sk=2048
Lm=sk_.mean(2);bl=np.asarray(Image.fromarray((Lm*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(9)),np.float32)/255;hp=np.clip(Lm-bl,-.06,.06);hgt=hp*10+(np.asarray(Image.fromarray(((rng.normal(0,.16,(Sk,Sk))+.5).clip(0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.3)),np.float32)/255-.5)*1.6
gy,gx=np.gradient(hgt);nn=np.dstack([-gx,-gy,np.ones_like(gx)]);nn/=np.linalg.norm(nn,axis=2,keepdims=True);sv(nn*.5+.5,'sn.jpg',False,1024)
As=up2(aos,Sk)[...,None];sl_=s2l(sk_)
if K.get('old'): g_=sl_.mean(2,keepdims=True)*np.array([1.22,.98,.80]);sl_=sl_*.5+g_*.5
if KEY=='guard': g_=sl_.mean(2,keepdims=True);sl_=sl_*.45+g_*.55
sl_=sl_*np.array(K['tan'])*np.power(np.clip(As*1.08,0,1),np.array([.55,1.0,1.2])*1.1);sv(sl_,'s.jpg',True,1024)
e_=np.asarray(Image.open(R+'sys/eyes/materials/brown_eye.png').convert('RGB').resize((512,512)),np.float32)/255;sat=(e_.max(2)-e_.min(2))/(e_.max(2)+1e-3);w_=np.clip((sat-.3)/.25,0,1)[...,None];Le=e_.mean(2,keepdims=True);tint_=np.array([1.3,.55,.1]) if KEY=='guard' else np.array([.95,.62,.38]);e_=e_*(1-w_)*np.array([.93,.91,.88])+w_*(Le*1.35*tint_);Image.fromarray((np.clip(e_,0,1)*255).astype(np.uint8)).save(O+'e.png')
def mat(n,tex=None,nrm=None,rough=.8,alpha=False,metal=0,vcol=None):
    m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if tex:
        t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(tex);nt.links.new(t.outputs[0],b.inputs['Base Color'])
        if alpha: nt.links.new(t.outputs[1],b.inputs['Alpha'])
    if vcol: b.inputs['Base Color'].default_value=(*lin(vcol),1)
    if nrm: q=nt.nodes.new('ShaderNodeTexImage');q.image=bpy.data.images.load(nrm);q.image.colorspace_settings.name='Non-Color';w=nt.nodes.new('ShaderNodeNormalMap');nt.links.new(q.outputs[0],w.inputs[1]);nt.links.new(w.outputs[0],b.inputs['Normal'])
    return m
def setm(o,m): o.data.materials.clear();o.data.materials.append(m)
setm(lo,mat('cloth',O+'c.jpg',O+'n.jpg',.82));setm(bo,mat('skin',O+'s.jpg',O+'sn.jpg',.52));setm(ey,mat('eye',O+'e.png',None,.08))
def tex(src_,mul,size,out):
    im=np.asarray(Image.open(src_).convert('RGBA').resize((size,size),Image.LANCZOS),np.float32)/255;im=im.copy();im[...,:3]=np.clip(im[...,:3]*np.array(mul),0,1);Image.fromarray((im*255).astype(np.uint8)).save(out);return out
if 'hair' in extra: setm(extra['hair'],mat('hair',tex(glob.glob(R+'sys/hair/'+K['hair']+'/*diffuse.png')[0],K['hairc'],768,O+'h.png'),None,.72,True))
if 'brow' in extra: setm(extra['brow'],mat('brow',tex(glob.glob(R+'sys/eyebrows/'+K['brow']+'/*.png')[0],K.get('browc',(.5,.4,.35)),256,O+'b.png'),None,.8,True))
if 'lash' in extra: setm(extra['lash'],mat('lash',tex(R+'sys/eyelashes/eyelashes02/eyelashes02.png',(.3,.25,.25),256,O+'l.png'),None,.8,True))
objs=[lo,bo,ey]+list(extra.values())
if gold: go=join(gold,'gold');setm(go,mat('gold',None,None,.30,False,.92,'e3a93a'));objs.append(go)
if K.get('spear'):
    hr=J['hand_r'];sp=[]
    def tube(r0,r1,za,zb,c,n=12): 
        o=grid('sp',lambda u,v:V((c.x+math.sin(u*TAU)*(r0+(r1-r0)*v),c.y-math.cos(u*TAU)*(r0+(r1-r0)*v),za+(zb-za)*v)),n,3,True,'5a3018');recalc(o);sp.append(o)
    K['spear_at']=1
hi.hide_set(True)
# ===== ท่าทาง
P=arm.pose.bones;BN=[b.name for b in P]
for b in P: b.rotation_mode='QUATERNION'
ORD=['pelvis','spine_01','spine_02','spine_03','neck_01','head','clavicle_l','clavicle_r','upperarm_l','upperarm_r','lowerarm_l','lowerarm_r','hand_l','hand_r','thigh_l','thigh_r','calf_l','calf_r','foot_l','foot_r']
FG=[f'{n}_{j}_{s}' for n in('index','middle','ring','pinky','thumb') for j in('01','02','03') for s in 'lr']
def reset():
    for b in P: b.matrix_basis=M()
    bpy.context.view_layer.update()
def wp(s): return P['hand_'+s].head
def ik(s,w,hint):
    k=1 if s=='l' else -1;bpy.context.view_layer.update();a=P['upperarm_'+s].head.copy();l1=(P['lowerarm_'+s].head-a).length;l2=(P['hand_'+s].head-P['lowerarm_'+s].head).length;d=w-a;D=min(d.length,(l1+l2)*.999);u=d.normalized();c=(l1*l1+D*D-l2*l2)/(2*l1*D);c=max(-1,min(1,c));hn=(V(hint)-u*V(hint).dot(u)).normalized();el=a+u*(l1*c)+hn*(l1*math.sqrt(1-c*c));aim2('upperarm_'+s,'lowerarm_'+s,el-a);aim2('lowerarm_'+s,'hand_'+s,w-P['lowerarm_'+s].head)
def aim2(n,ch,d):
    bpy.context.view_layer.update();c=(P[ch].head-P[n].head).normalized();d=V(d).normalized();ax_=c.cross(d)
    if ax_.length>1e-6: rv(n,ax_.normalized(),math.degrees(c.angle(d)))
def palm(s,want,fing):
    n,d=PN(s);ax_=d.cross(V(fing).normalized())
    if ax_.length>1e-5: rv('hand_'+s,ax_.normalized(),math.degrees(d.angle(V(fing))))
    n,d=PN(s);w=(V(want)-d*V(want).dot(d)).normalized();n=(n-d*n.dot(d)).normalized();an=math.degrees(math.atan2(n.cross(w).dot(d),n.dot(w)));ld=(P['hand_'+s].head-P['lowerarm_'+s].head).normalized();rv('lowerarm_'+s,ld,an*.5);n,d=PN(s);n=(n-d*n.dot(d)).normalized();w=(V(want)-d*V(want).dot(d)).normalized();an=math.degrees(math.atan2(n.cross(w).dot(d),n.dot(w)));rv('hand_'+s,d,an)
    n,d=PN(s);ax_=d.cross(V(fing).normalized())
    if ax_.length>1e-5: rv('hand_'+s,ax_.normalized(),math.degrees(d.angle(V(fing))))
def PN(s):
    bpy.context.view_layer.update();h=P['hand_'+s].head;i=P['index_01_'+s].head-h;p=P['pinky_01_'+s].head-h;n=i.cross(p).normalized();t=P['thumb_02_'+s].head-h;n=n if n.dot(t)>0 else -n;return n,((i+p)/2).normalized()
def curl(s,deg):
    for nme in('index','middle','ring','pinky'):
        for j in('01','02','03'):
            n,d=PN(s);b=P[f'{nme}_{j}_{s}'];f=(b.tail-b.head).normalized();ax_=f.cross(n)
            if ax_.length>1e-4: rv(b.name,ax_.normalized(),deg)
acts=[]
arm.animation_data_create()
def action(name,frames,fn):
    ac=bpy.data.actions.new(name);arm.animation_data.action=ac
    for fr in frames:
        reset();fn(fr/frames[-1]);bpy.context.view_layer.update()
        for n in ORD+FG: P[n].keyframe_insert('rotation_quaternion',frame=fr)
        P['pelvis'].keyframe_insert('location',frame=fr)
    acts.append(ac)
def mv(z,y=0): b=P['pelvis'];bpy.context.view_layer.update();b.matrix=M.Translation(V((0,y,z)))@b.matrix
AS=dict(monk=19,nun=18,smonk=17,tf=20,woman=20,devi=17,deva=18,elder=18,stg=19,hij=18,lady=18,man=20,lead=20,stu=21).get(KEY,24);gu=KEY=='guard'
def spearhold(t=0):
    ik('r',V((AR.x-.13,-.26,PV+.20)),(-.7,.6,-.4));palm('r',(.95,-.1,0),(.05,-.95,-.12));curl('r',52)
def walk(t):
    a=t*TAU;s=math.sin(a);c=math.cos(a);mv(.012*math.cos(2*a)-.012);rv('pelvis',(0,0,1),4*s);rv('spine_02',(0,0,1),-7*s);rv('spine_03',(1,0,0),2.0);rv('head',(0,0,1),3*s)
    for q,k in(('l',1),('r',-1)):
        ph=a+(0 if k>0 else math.pi);sw=math.sin(ph);rv('thigh_'+q,(1,0,0),-AS*sw-2);lift=max(0,math.cos(ph));rv('calf_'+q,(1,0,0),4+(AS*1.75)*lift**1.3+5*max(0,-sw));rv('foot_'+q,(1,0,0),-6*max(0,sw)+AS*.7*max(0,-math.sin(ph+.5))-4)
        if gu and q=='r': continue
        rv('upperarm_'+q,(1,0,0),AS*.62*sw);rv('lowerarm_'+q,(1,0,0),-8-AS*.35*max(0,-sw))
    if gu: spearhold()
    if KEY=='sinner': rv('spine_01',(1,0,0),7);rv('spine_03',(1,0,0),8);rv('head',(1,0,0),6)
def idle(t):
    s=math.sin(t*TAU);rv('spine_02',(1,0,0),.8*s);rv('spine_03',(1,0,0),1.1*s);rv('head',(1,0,0),-1.6*s);rv('head',(0,0,1),2.2*math.sin(t*TAU+1));rv('upperarm_l',(0,1,0),-.8*s);rv('upperarm_r',(0,1,0),.8*s)
    if gu: spearhold()
    if KEY=='sinner': rv('spine_01',(1,0,0),7);rv('head',(1,0,0),12)
def wai(t):
    s=math.sin(t*TAU);rv('spine_03',(1,0,0),2+.8*s);rv('head',(1,0,0),8+1.2*s)
    for q,k in(('l',1),('r',-1)): ik(q,V((k*.030,NK.y-.225,NK.z-.225)),(k*.75,.35,-.75));palm(q,(-k,0,0),(-k*.06,-.42,.9));curl(q,-7)
action('walk',list(range(0,25,3)),walk);action('idle',list(range(0,97,12)),idle);action('wai',list(range(0,97,16)),wai)
arm.animation_data.action=None
for ac in acts:
    tr=arm.animation_data.nla_tracks.new();tr.name=ac.name;st=tr.strips.new(ac.name,0,ac)
    try: st.action_slot=ac.slots[0]
    except Exception as e: pass
reset()
for o in objs: m=o.modifiers.new('a','ARMATURE');m.object=arm;o.parent=arm
# จำกัด 4 กระดูกต่อจุด
for o in objs:
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
    if len(o.vertex_groups)>1: bpy.ops.object.vertex_group_limit_total(limit=4);bpy.ops.object.vertex_group_normalize_all(lock_active=False)
bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in objs+[arm]]
sc.render.fps=24;bpy.ops.export_scene.gltf(filepath=R+'out/'+KEY+'.glb',use_selection=True,export_format='GLB',export_image_format='AUTO',export_animations=True,export_animation_mode='NLA_TRACKS',export_def_bones=False,export_optimize_animation_size=True,export_force_sampling=True,export_frame_step=2)
print('done',KEY,'cloth',sum(len(p.vertices)-2 for p in lo.data.polygons),'skin',sum(len(p.vertices)-2 for p in bo.data.polygons),os.path.getsize(R+'out/'+KEY+'.glb')//1024,'KB',round(time.time()-T0),'H',round(H,3))
