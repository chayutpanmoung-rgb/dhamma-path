# อบภาพ ผิว โครงกระดูก ท่ายืน ส่งออก
sc.render.engine='CYCLES';sc.cycles.device='CPU'
for o in(gO,mO,cO): o.hide_render=True
def noise_np(p,f,sd,oc=3):
    r=0;a=1;rr=np.random.default_rng(sd)
    for i in range(oc):
        for j in range(4): k=rr.normal(0,1,3);k=k/np.linalg.norm(k)*f*TAU;r=r+a*np.sin(p@k.astype(np.float32)+rr.uniform(0,6.28))
        f*=2.05;a*=.55
    return r/3.2
def himat(n,sc1,sc2,st1,st2,pos=False):
    m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;L=nt.links.new;N_=nt.nodes.new;g=N_('ShaderNodeNewGeometry');out=nt.nodes['Material Output']
    nz=N_('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=3.2;nz.inputs['Detail'].default_value=3;L(g.outputs['Position'],nz.inputs['Vector']);mx=N_('ShaderNodeVectorMath');mx.operation='MULTIPLY_ADD';mx.inputs[1].default_value=(.12,.12,.12);L(nz.outputs['Color'],mx.inputs[0]);L(g.outputs['Position'],mx.inputs[2])
    def vor(sc_,wd):
        v=N_('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=sc_;L(mx.outputs[0],v.inputs['Vector']);r=N_('ShaderNodeMapRange');r.interpolation_type='SMOOTHSTEP';r.inputs['From Min'].default_value=0;r.inputs['From Max'].default_value=wd;L(v.outputs['Distance'],r.inputs['Value']);return r.outputs['Result']
    a=vor(sc1,.16);b=vor(sc2,.22);fn=N_('ShaderNodeTexNoise');fn.inputs['Scale'].default_value=sc2*1.6;L(g.outputs['Position'],fn.inputs['Vector'])
    big=N_('ShaderNodeTexNoise');big.inputs['Scale'].default_value=2.1;L(g.outputs['Position'],big.inputs['Vector']);mr=N_('ShaderNodeMapRange');mr.inputs['From Min'].default_value=.35;mr.inputs['From Max'].default_value=.65;mr.inputs['To Min'].default_value=.35;L(big.outputs['Fac'],mr.inputs['Value'])
    b1=N_('ShaderNodeBump');b1.inputs['Distance'].default_value=st1;L(mr.outputs[0],b1.inputs['Strength']);L(a,b1.inputs['Height']);b2=N_('ShaderNodeBump');b2.inputs['Distance'].default_value=st2;L(b,b2.inputs['Height']);L(b1.outputs[0],b2.inputs['Normal']);b3=N_('ShaderNodeBump');b3.inputs['Distance'].default_value=st2*.8;L(fn.outputs['Fac'],b3.inputs['Height']);L(b2.outputs[0],b3.inputs['Normal'])
    p=nt.nodes['Principled BSDF'];L(b3.outputs[0],p.inputs['Normal']);cb=N_('ShaderNodeCombineXYZ');L(a,cb.inputs[0]);L(b,cb.inputs[1]);L(mr.outputs[0],cb.inputs[2]);e=N_('ShaderNodeEmission');L(cb.outputs[0],e.inputs[0])
    ps=N_('ShaderNodeVectorMath');ps.operation='ADD';ps.inputs[1].default_value=(5,5,5);L(g.outputs['Position'],ps.inputs[0]);e2=N_('ShaderNodeEmission');L(ps.outputs[0],e2.inputs[0])
    def sel(k): L({'n':p,'c':e,'p':e2}[k].outputs[0],out.inputs[0])
    return m,sel
sc.world=bpy.data.worlds.new('bw');sc.world.light_settings.distance=.55
def grp(c,tag):      # แยกกลุ่มผิวก่อนคลี่ กันแผ่นทับกัน
    if tag=='h': return 1 if abs(c.x)>.365 and c.y>-1.80 else 2 if TK.query(np.array(tuple(c)))[1]>95 else 0
    if c.z<1.25: return 1+(c.x>0)+2*(c.y>0)
    return 0
def uvsplit(lo,tag):
    me=lo.data;g=[grp(p.center,tag) for p in me.polygons]
    for k in sorted(set(g)):
        for p,q in zip(me.polygons,g): p.select=q==k
        me.update();bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_mode(type='FACE');bpy.ops.uv.smart_project(angle_limit=math.radians(62),island_margin=.003,area_weight=.3);bpy.ops.object.mode_set(mode='OBJECT')
        for p in me.polygons: p.select=False
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.select_all(action='SELECT');bpy.ops.uv.average_islands_scale();bpy.ops.uv.pack_islands(rotate=True,margin=.005);bpy.ops.object.mode_set(mode='OBJECT')
def bake(lo,hi,tag,S,ext,md,sc1,sc2,st1,st2):
    bpy.ops.object.select_all(action='DESELECT');lo.select_set(True);bpy.context.view_layer.objects.active=lo;uvsplit(lo,tag)
    hm,sel=himat('hi'+tag,sc1,sc2,st1,st2);setm(hi,hm);lm=bpy.data.materials.new('lo'+tag);lm.use_nodes=True;setm(lo,lm)
    def b(kind,s,sp):
        im=bpy.data.images.new(tag+kind+str(s),s,s,float_buffer=True,is_data=True);n=lm.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;lm.node_tree.nodes.active=n;sc.cycles.samples=sp;bpy.ops.object.select_all(action='DESELECT');hi.select_set(True);lo.select_set(True);bpy.context.view_layer.objects.active=lo
        bpy.ops.object.bake(type=kind,use_selected_to_active=True,cage_extrusion=ext,max_ray_distance=md,margin=10,normal_space='TANGENT');r=np.empty(s*s*4,np.float32);im.pixels.foreach_get(r);return r.reshape(s,s,4)[...,:3]
    sel('p');P=b('EMIT',S,1)-5;sel('c');C=b('EMIT',S,2).copy();sel('n');N=b('NORMAL',S,2).copy();A=b('AO',512,24)[...,0];A=np.asarray(Image.fromarray((np.clip(A,0,1)*255).astype(np.uint8)).resize((S,S),Image.BICUBIC),np.float32)/255
    bad=N.max(2)<.02;N[bad]=(.5,.5,1);C[bad]=1;A=np.where(bad,1,A);print('bake',tag,time.time()-T0,bad.mean());return P,C,N,A
def save(a,f,srgb): Image.fromarray((np.clip(l2s(a) if srgb else a,0,1)*255+.5).astype(np.uint8)[::-1]).save(O+f,quality=94)
IV=np.array([.700,.606,.490]);PK=np.array([.70,.455,.385]);GR=np.array([.40,.355,.345])
def skin(P,C,A,pink,grey):
    n1=noise_np(P,1.0,31)[...,None];n2=noise_np(P,6,32,3)[...,None];c=IV*(1+.05*n1+.035*n2);pk=np.clip(pink*1.45,0,.85)[...,None];c=c*(1-pk)+PK*(1+.06*n2)*pk
    cv=1-(1-C[...,0])*(.05+.13*C[...,2]);cv=cv*(1-.05*(1-C[...,1]));gk=np.clip(grey+(1-cv)*1.3,0,.85)[...,None];c=c*(1-gk)+GR*gk
    ao=np.clip(A*1.12,0,1)[...,None];c=c*np.power(np.clip(ao,.05,1),np.array([.62,.80,.86]));return c   # เงาออกชมพูเทา
dots=lambda P,f,sd,th:S01(th,th+.35,noise_np(P,f,sd,2))
# หัว
for o in(bh,lb): o.hide_render=True
P,C,N,A=bake(lh,hh,'h',1024,.024,.055,17,48,.0026,.0011);sh=P.shape;q=P.reshape(-1,3).astype(float);s_t,on_=trunk(q);s_t=s_t.reshape(sh[:2]);on_=on_.reshape(sh[:2]);x,y,z=P[...,0],P[...,1],P[...,2];ear_=S01(.37,.50,np.abs(x))*(y>-1.80);er=np.minimum(*[np.linalg.norm((P-np.array(e,np.float32))*np.array([.7,1,1],np.float32),axis=2) for e in((.31,-2.15,2.556),(-.31,-2.15,2.556))])
ed_=S01(.62,.80,np.abs(x)-.15*(z-2.6))
pink=.42*ear_*(.7+.6*dots(P,5,41,.1))+.35*ear_*ed_+on_*(.10+.42*(s_t/TT)**1.5)*(.6+.6*dots(P,8,42,.0))+.30*np.exp(-(er/.085)**2)+.30*np.exp(-((z-1.88)/.10)**2)*(y>-2.32)*(y<-2.05)*(1-on_)+.10*dots(P,3,43,.1)
grey=.30*np.exp(-(er/.050)**2)+.05*on_
save(skin(P,C,A,pink,grey),'h_c.jpg',True);save(N,'h_n.jpg',False)
# ลำตัว (มีหัวกับผ้าอยู่ด้วยตอนอบเงา)
HB=[]
lq=lh.data.copy();bm=bmesh.new();bm.from_mesh(lq);bmesh.ops.delete(bm,geom=[f for f in bm.faces if min(dcut(v.co) for v in f.verts)<.055 and f.calc_center_median().y>-1.62],context='FACES');bm.to_mesh(lq);bm.free()
for i in range(3): o=bpy.data.objects.new('hb',lq);sc.collection.objects.link(o);o.matrix_world=TMI[i];o.hide_render=False;HB.append(o)
for o in(hh,lh): o.hide_render=True
cO.hide_render=False;bh.hide_render=lb.hide_render=False
P,C,N,A=bake(lb,bh,'b',1024,.022,.06,10,27,.0050,.0021);x,y,z=P[...,0],P[...,1],P[...,2]
pink=.32*(1-S01(.05,.32,z))*(.6+.6*dots(P,5,51,0))+.12*dots(P,2.2,52,.05)+.25*S01(1.45,1.62,y)*(z<1.6);grey=.16*(1-S01(.0,.16,z))+.05*(1-S01(.9,1.5,z))
save(skin(P,C,A,pink,grey),'b_c.jpg',True);save(N,'b_n.jpg',False)
for o in HB: bpy.data.objects.remove(o)
mh=mat('hide_h',O+'h_c.jpg',O+'h_n.jpg',.62);mb=mat('hide_b',O+'b_c.jpg',O+'b_n.jpg',.64);setm(lb,mb);setm(lh,mh)
# ---------- โครงกระดูก ----------
ar=bpy.data.armatures.new('rig');arm=bpy.data.objects.new('rig',ar);sc.collection.objects.link(arm);bpy.context.view_layer.objects.active=arm;bpy.ops.object.mode_set(mode='EDIT')
def bone(n,h,t,p,m=None):
    e=ar.edit_bones.new(n);e.head=m@V(h) if m else V(h);e.tail=m@V(t) if m else V(t);e.parent=ar.edit_bones[p] if p else None
bone('root',(0,0,0),(0,0,.3),None);bone('body',(0,.1,1.9),(0,.1,2.5),'root')
bone('tail1',(0,1.60,2.25),(0,1.69,1.80),'body');bone('tail2',(0,1.695,1.80),(0,1.70,1.30),'tail1');bone('tail3',(0,1.70,1.30),(0,1.70,.80),'tail2')
TI=[.50,.95,1.38,1.78,2.12];tp=lambda s_:V([float(np.interp(s_,TL,TS[:,k])) for k in range(3)])
for i in range(3):
    n_,m=INST[i][0],TMI[i];bone('neck_'+n_,(0,-1.02,2.36),(0,-1.45,2.60),'body',m);bone('head_'+n_,(0,-1.60,2.60),(0,-2.15,2.70),'neck_'+n_,m);p='head_'+n_
    for k in range(5): q=f't{k+1}_{n_}';bone(q,tp(TI[k]),tp(TI[k+1] if k<4 else TT),p,m);p=q
    for s,e in((1,'el_'),(-1,'er_')): bone(e+n_,(s*.33,-1.735,2.90),(s*.35,-1.735,2.30),'head_'+n_,m)
bpy.ops.object.mode_set(mode='OBJECT')
def wh(p,n_):    # น้ำหนักในพิกัดหัวต้นแบบ
    hd=ss(-.02,.24,dcut(p));w={'neck_'+n_:1-hd}
    e=ss(.355,.50,abs(p.x)) if p.y>-1.82 else 0
    if e>0: w['el_'+n_ if p.x>0 else 'er_'+n_]=hd*e;w['head_'+n_]=hd*(1-e);return w
    a,b=trunk(np.array([tuple(p)]));a,b=float(a[0]),float(b[0]);b*=ss(.40,.62,a)
    if b<=0: w['head_'+n_]=hd;return w
    ks=[ss(TI[k]-.18,TI[k]+.18,a) for k in range(5)];w['head_'+n_]=hd*(1-b*ks[0])
    for k in range(5): w[f't{k+1}_{n_}']=hd*b*ks[k]*(1-(ks[k+1] if k<4 else 0))
    return w
def wb(p):
    x,y,z=p;t1=ss(1.60,1.68,y)*(z<2.35)*(abs(x)<.12)
    if t1>0: a=ss(1.95,1.65,z) if 0 else 1-ss(1.65,1.95,z);b=1-ss(1.15,1.45,z);return {'body':1-t1,'tail1':t1*(1-a),'tail2':t1*a*(1-b),'tail3':t1*a*b}
    for i in range(3):
        q=TMV[i]@p;d=dcut(q)
        if (q-CUTP-CUTN*d).length<.60 and d>-.62: 
            k=ss(-.60,-.06,d)*ss(.60,.42,(q-CUTP-CUTN*d).length) if 0 else ss(-.60,-.06,d)*(1-ss(.42,.60,(q-CUTP-CUTN*d).length));
            if k>.01: return {'body':1-k,'neck_'+INST[i][0]:k}
    g=ss(.55,1.55,z);return {'root':1-g,'body':g}
def setw(o,f):
    A_={}
    for i,v in enumerate(o.data.vertices):
        W=sorted(f(i,v.co).items(),key=lambda q:-q[1])[:4];s_=sum(q[1] for q in W)
        for n,x in W:
            if x/s_>.004: A_.setdefault(n,[]).append((i,x/s_))
    for n,l in A_.items():
        g=o.vertex_groups.new(name=n)
        for i,x in l: g.add([i],x,'REPLACE')
    o.modifiers.new('a','ARMATURE').object=arm;o.parent=arm
HO=[]
for i in range(3):
    o=lh.copy();o.data=lh.data.copy();sc.collection.objects.link(o);o.hide_render=False;setw(o,lambda k,p:wh(p,INST[i][0]));o.data.transform(TMI[i]);o.name='head'+INST[i][0];HO.append(o)
bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in HO];bpy.context.view_layer.objects.active=HO[0];bpy.ops.object.join();ho=HO[0]
setw(lb,lambda i,p:wb(p));setw(cO,lambda i,p:{'body':1})
for o,bg in((gO,gold),(mO,misc)):
    src=o.data.attributes['src'].data;ix=[src[i].value for i in range(len(o.data.vertices))];setw(o,lambda i,p:({bg.b[ix[i]]:1} if bg.b[ix[i]]!='tail3' else {'tail3':1}));o.data.attributes.remove(o.data.attributes['src'])
print('skin',time.time()-T0)
# ---------- ท่ายืน 6 วินาที ----------
PB=arm.pose.bones
for b in PB: b.rotation_mode='QUATERNION'
RL={b.name:b.bone.matrix_local.to_3x3() for b in PB}
def rot(n,ax,deg):     # หมุนรอบแกนในพื้นที่ตัวละคร (อิงท่าพัก)
    a=(RL[n].inverted()@V(ax)).normalized();b=PB[n];b.rotation_quaternion=b.rotation_quaternion@__import__('mathutils').Quaternion(a,math.radians(deg))
ac=bpy.data.actions.new('idle');arm.animation_data_create();arm.animation_data.action=ac;FR_=144
AX_={n:(M.Rotation(math.radians(yw),3,'Z')) for n,_,yw,_,_ in INST}
for fr in range(0,FR_+1,6):
    t=fr/FR_;S=lambda k,ph=0:math.sin(t*TAU*k+ph)
    for b in PB: b.matrix_basis=M()
    br=S(2);PB['body'].location=RL['body'].inverted()@V((0,0,.007*br));PB['body'].scale=(1+.009*br,1+.004*br,1+.009*br)
    for j,n in enumerate('clr'):
        ph=(0,1.9,3.7)[j];X_=AX_[n]@V((1,0,0));Z_=V((0,0,1));Y_=AX_[n]@V((0,1,0));rot('neck_'+n,X_,.7*S(2,-.5)+.5*S(1,ph));rot('head_'+n,X_,1.3*S(1,ph+.6)+.4*S(2,-.9));rot('head_'+n,Z_,(1.8 if n=='c' else 1.2)*S(1,ph*1.3))
        for k in range(5): rot(f't{k+1}_{n}',Y_,(1.6,2.2,2.8,3.4,3.6)[k]*S(1,ph-.55*k));rot(f't{k+1}_{n}',X_,(.8,1.2,1.8,2.6,4.0)[k]*S(1,ph+1.1-.6*k)+(0,0,.4,1.0,2.4)[k]*S(2,ph-.5*k))
        for s,e in((1,'el_'),(-1,'er_')):
            f=(.5-.5*math.cos(t*TAU*2+ph+.25*s))**1.4;inn=(n=='l' and s<0) or (n=='r' and s>0);rot(e+n,Z_,-s*f*(5 if inn else 9 if n=='c' else 13))   # โบกหูมาข้างหน้า
    for k in range(3): rot(f'tail{k+1}',(0,1,0),(4,6,8)[k]*S(2,-.7*k));rot(f'tail{k+1}',(1,0,0),(1.0,1.5,2)[k]*S(1,-.6*k))
    for b in PB:
        b.keyframe_insert('rotation_quaternion',frame=fr)
    PB['body'].keyframe_insert('location',frame=fr);PB['body'].keyframe_insert('scale',frame=fr)
arm.animation_data.action=None;tr=arm.animation_data.nla_tracks.new();tr.name='idle';st=tr.strips.new('idle',0,ac)
try: st.action_slot=ac.slots[0]
except Exception: pass
for b in PB: b.matrix_basis=M()
OB=[lb,ho,gO,cO,mO]
for o,n in zip(OB,('body','heads','gold','cloth','ivory')): o.name=n
bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in OB+[arm]]
sc.render.fps=24;bpy.ops.export_scene.gltf(filepath='/tmp/hc/out/erawan.glb',use_selection=True,export_format='GLB',export_image_format='AUTO',export_animations=True,export_animation_mode='NLA_TRACKS',export_def_bones=False,export_optimize_animation_size=True,export_force_sampling=True,export_frame_step=4)
bpy.ops.wm.save_as_mainfile(filepath='/tmp/hc/erawan.blend')
P_=co(lb);print('done erawan',{o.name:tri(o) for o in OB},'back top',P_[:,2].max(),'shoulder',P_[(np.abs(P_[:,1]+.75)<.08)&(np.abs(P_[:,0])<.2)][:,2].max(),'all top',co(gO)[:,2].max(),'y',co(ho)[:,1].min(),co(mO)[:,1].min(),P_[:,1].max(),'x',np.abs(co(mO)[:,0]).max(),time.time()-T0)
