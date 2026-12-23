# ขาใต้ผ้านุ่ง: บีบเข้าแกนขา กันน่องทะลุชายผ้าตอนก้าว
_gn={g.index:g.name for g in bo.vertex_groups}
for v in bo.data.vertices:
    if zs0+.004<v.co.z<PV-.10 and abs(v.co.x)<.24 and v.groups and _gn[max(v.groups,key=lambda g:g.weight).group].split('_')[0] in('thigh','calf','foot'):
        s='l' if v.co.x>0 else 'r';a_,b_=(J['calf_'+s],J['foot_'+s]) if v.co.z<KN else (J['thigh_'+s],J['calf_'+s]);t=(a_.z-v.co.z)/(a_.z-b_.z);v.co=v.co.lerp(a_.lerp(b_,t),.58*ss(zs0+.004,zs0+.07,v.co.z))
# วัสดุ: ชื่อ skin cloth gold eye ตรงกับที่เกมใช้ · iron steel ember เป็นวัสดุมาตรฐาน ไม่ต้องแก้เกม
eyetex()
def emis(m,f,st,col=None):
    nt=m.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Emission Strength'].default_value=st
    if f: t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f);nt.links.new(t.outputs[0],b.inputs['Emission Color'])
    else: b.inputs['Emission Color'].default_value=(*col,1)
    return m
setm(lo,mat('cloth',O+'c.jpg',O+'n.jpg',.80));m_=mat('skin',O+'s.jpg',O+'sn.jpg',K.get('skinr',.50));setm(bo,emis(m_,O+'em.jpg',K.get('emk',.85)) if K.get('cracks') else m_);m_=mat('eye',O+'e.png',None,.08);setm(ey,emis(m_,O+'ee.png',1.1) if K.get('eyeglow') else m_)
def goldbake(o):   # เครื่องทอง: อบลายและพลอยลงภาพ แล้วใช้รูปทรงเบา
    bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;smooth(o);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=math.radians(66),island_margin=.0025,area_weight=.2);bpy.ops.object.mode_set(mode='OBJECT')
    hg=join(hig,'hig');nodes(hg,True);m=nodes(o);lo.hide_render=True;bo.hide_render=False;G_=1536
    def b_(kind,size,spl):
        im=bpy.data.images.new(kind+'g',size,size,is_data=True);n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;m.node_tree.nodes.active=n;sc.cycles.samples=spl;bpy.ops.object.select_all(action='DESELECT');hg.select_set(True);o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.bake(type=kind,use_selected_to_active=True,cage_extrusion=.0075,max_ray_distance=.016,margin=6,normal_space='TANGENT');a_=np.empty(size*size*4,np.float32);im.pixels.foreach_get(a_);return a_.reshape(size,size,4)[...,:3]
    sc.world.light_settings.distance=.05;n_=b_('NORMAL',G_,1).copy();c_=b_('EMIT',G_,1).copy();a_=up2(b_('AO',1024,20)[...,0],G_)[...,None];ms_=c_.max(2)<.004;c_[ms_]=lin(GOB);n_[ms_]=(.5,.5,1);a_=np.where(ms_[...,None],np.maximum(a_,.6),a_);c_=c_*np.power(np.clip(a_*1.12,.12,1),np.array([.75,.95,1.15]));sv(c_,'gc.jpg',True);sv(n_,'gn.jpg',False);hg.hide_render=True;hg.hide_set(True)
    setm(o,mat('gold',O+'gc.jpg',O+'gn.jpg',.30,False,.90));print('metal gold',sum(len(p.vertices)-2 for p in o.data.polygons));return o
def metals():
    bmj=bmesh.new();[bmj.from_mesh(o.data) for o in gold+[bo,lo]];B=BVHTree.FromBMesh(bmj);bmj.free();rg=np.random.default_rng(1);dr=rg.normal(0,1,(22,3));dr/=np.linalg.norm(dr,axis=1,keepdims=True);dr=[V(d.tolist()) for d in dr];grp={};n_=0
    for o in gold: grp.setdefault(MATG[o.name],[]).append(o)
    for o in gold:
        o.data.update();ca=o.data.color_attributes['Col'];g=MATG[o.name]
        for v,d in zip(o.data.vertices,ca.data):
            h=0;N_=v.normal;p=v.co+N_*.0012
            for q in dr:
                q=q if q.dot(N_)>0 else -q;r=B.ray_cast(p,q,.040)
                if r[0]: h+=1-r[3]/.040*.7
            a=max(0,1-h/len(dr)*1.25);a={'petal':.90+.10*a,'gemp':1,'gemg':1}.get(g,.30+.70*a);c=d.color;d.color=[c[0]*a,c[1]*a**1.15,c[2]*a**1.3,1]
        o.data.color_attributes.active_color=ca;o.data.color_attributes.render_color_index=list(o.data.color_attributes).index(ca)
    PR=dict(petal=(.42,0),gemp=(.12,0),gemg=(.12,0),gold=(.30,.92),iron=(.46,.78),steel=(.24,.25),ember=(.6,0))
    for g,l in grp.items():
        o=join(l,g+'_');
        if g=='gold': objs.append(goldbake(o));continue
        bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
        try: bpy.ops.object.shade_smooth_by_angle(angle=math.radians(100 if g=='iron' else 48))
        except Exception as e: print('smooth?',e)
        m=mat(g,None,None,PR[g][0],False,PR[g][1])
        if g in('gemp','gemg'): c_={'gemp':(1.,.16,.42),'gemg':(1.,.55,.10)}[g];emis(m,None,.38,c_);m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*[q*.8 for q in c_],1)
        else: nt=m.node_tree;a=nt.nodes.new('ShaderNodeVertexColor');a.layer_name='Col';nt.links.new(a.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color'])
        
        if g=='petal': m.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.93,.95,1);m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.15
        setm(o,m);objs.append(o);print('metal',g,sum(len(p.vertices)-2 for p in o.data.polygons))
    if wind:
        W_,H_=512,64;yy,xx=np.mgrid[0:H_,0:W_];x=xx/W_;y=yy/H_;rg=np.random.default_rng(9);a=np.zeros((H_,W_))
        for i in range(15): c=rg.uniform(.06,.94);w=rg.uniform(.008,.045);x0=rg.uniform(-.1,.55);L_=rg.uniform(.3,.75);a+=rg.uniform(.5,1.1)*np.exp(-((y-c-.03*np.sin(x*7+i))/w)**2)*S01(x0,x0+.18,x)*(1-S01(x0+L_-.2,x0+L_,x))
        a=np.clip(a,0,1)*np.sin(np.clip(y,0,1)*np.pi)**.6*S01(0,.12,x)*(1-S01(.86,1,x));im=np.zeros((H_,W_,4),np.uint8);im[...,:3]=[255,214,226];im[...,3]=(a*K.get('winda',.72)*255).astype(np.uint8);Image.fromarray(im).save(O+'w.png')
        o=join(wind,'wind_');m=mat('windeye',O+'w.png',None,.9,True);emis(m,None,1,(1.,.62,.70));m.use_backface_culling=False;setm(o,m);objs.append(o)   # ชื่อมีคำว่า eye = เกมไม่ให้ทอดเงา
