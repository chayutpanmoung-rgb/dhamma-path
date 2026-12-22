# ===== ผิว: เก็บเฉพาะที่เห็น เพิ่มความเนียนหัวและมือ
bo=mk('skin',PC,F,uv,FT);bm=bmesh.new();bm.from_mesh(bo.data);bm.verts.ensure_lookup_table()
def hidden(v):
    p=v.co;d=dom.get(v.index);
    if d is None: return True
    h=d.split('_')[0]
    if h in('head','hand','index','middle','ring','pinky','thumb','foot','ball'): return False
    if d.endswith('arm_r'): return False
    if d=='lowerarm_l': return False
    if d=='upperarm_l': return pa(p)<.36 
    if h in('thigh','calf','pelvis'): return p.z>LIN+.06
    return line(p.x)-p.z>.05
bad=set(v for v in bm.verts if hidden(v));bmesh.ops.delete(bm,geom=list(bad),context='VERTS');bm.to_mesh(bo.data);bm.free()
m=bo.modifiers.new('ss','SUBSURF');m.levels=1;m.render_levels=1;bake_mod(bo);[setattr(p,'use_smooth',True) for p in bo.data.polygons]
hs=bo.copy();hs.data=bo.data.copy()
g=bo.vertex_groups.new(name='k')
for v in bo.data.vertices:
    q=near(v.co).split('_')[0];g.add([v.index],0 if q in('head','index','middle','ring','pinky','thumb','hand') else 1,'REPLACE')
m=bo.modifiers.new('d','DECIMATE');m.ratio=.33;bake_mod(bo);[setattr(p,'use_smooth',True) for p in bo.data.polygons]
ey=mk('eye',[v.co for v in pe.vertices],[list(p.vertices) for p in pe.polygons],EU,EF);la=mk('lashes',[v.co for v in pl.vertices],[list(p.vertices) for p in pl.polygons],LU,LF)
# ===== รวมผ้าละเอียด แล้วอบลงผืนเบา
def join(L,name):
    bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in L];bpy.context.view_layer.objects.active=L[0];bpy.ops.object.join();L[0].name=name;return L[0]
lows=[]
for o in cloth:
    q=o.copy();q.data=o.data.copy();sc.collection.objects.link(q);n=sum(len(p.vertices)-2 for p in q.data.polygons)
    want={'low':5200,'sab':1500,'up':5200,'pleat':3000,'sangha':1600,'sash':2200,'knot':500,'tail':450}[o.name.split('.')[0]]
    m=q.modifiers.new('t','TRIANGULATE');m=q.modifiers.new('d','DECIMATE');m.ratio=want/n;bake_mod(q);lows.append(q)
hi=join(cloth,'hi');lo=join(lows,'robe');[setattr(p,'use_smooth',True) for p in lo.data.polygons]
bpy.ops.object.select_all(action='DESELECT');lo.select_set(True);bpy.context.view_layer.objects.active=lo;bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=math.radians(62),island_margin=.004,area_weight=.3);bpy.ops.object.mode_set(mode='OBJECT')
print('low tri',len(lo.data.polygons),'skin',sum(len(p.vertices)-2 for p in bo.data.polygons))
colb.modifiers.clear();colb.hide_render=True;body.hide_render=eyes.hide_render=lash.hide_render=True;la.hide_render=True
sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=1
def nodes(o,vc=False):
    m=bpy.data.materials.new(o.name+'_m');m.use_nodes=True;nt=m.node_tree;o.data.materials.clear();o.data.materials.append(m)
    if vc: e=nt.nodes.new('ShaderNodeEmission');a=nt.nodes.new('ShaderNodeVertexColor');a.layer_name='Col';nt.links.new(a.outputs[0],e.inputs[0]);nt.links.new(e.outputs[0],nt.nodes['Material Output'].inputs[0])
    return m
nodes(hi,True);ml=nodes(lo);ms=nodes(bo)
T0=time.time()
def bk(kind,obj,mat,size,spl,src_=None,cs='Non-Color'):
    im=bpy.data.images.new(kind+obj.name,size,size,float_buffer=False,is_data=cs!='sRGB');n=mat.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;mat.node_tree.nodes.active=n;sc.cycles.samples=spl
    bpy.ops.object.select_all(action='DESELECT')
    if src_: src_.select_set(True)
    obj.select_set(True);bpy.context.view_layer.objects.active=obj
    bpy.ops.object.bake(type=kind,use_selected_to_active=bool(src_),cage_extrusion=.012,max_ray_distance=.03,margin=8,normal_space='TANGENT') if src_ else bpy.ops.object.bake(type=kind,margin=8)
    a_=np.empty(size*size*4,np.float32);im.pixels.foreach_get(a_);print(kind,obj.name,round(time.time()-T0));return a_.reshape(size,size,4)[...,:3]
S_=2048
sc.world=bpy.data.worlds.new('w');sc.world.light_settings.distance=.16
nor=bk('NORMAL',lo,ml,S_,1,hi);colr=bk('EMIT',lo,ml,S_,1,hi)
lo.hide_render=True;ao1=None
lo.hide_render=False;ao1=bk('AO',lo,ml,1024,24,hi)[...,0]
lo.hide_render=True;aos=bk('AO',bo,ms,1024,24)[...,0]
from PIL import Image,ImageFilter
up2=lambda a,s:np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1)).resize((s,s),Image.BICUBIC),np.float32)/255
rng=np.random.default_rng(3);A1=np.clip(up2(ao1,S_),0,1)[...,None]
s2l=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4);l2s=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.clip(c,0,None)**(1/2.4)-.055)
warm=np.array([.62,1.0,1.25]);cc=colr*np.power(A1,warm*1.25);n1=rng.normal(0,1,(S_,S_,1));cc=cc*(1+.035*n1)
big=np.asarray(Image.fromarray((rng.random((48,48))*255).astype(np.uint8)).resize((S_,S_),Image.BICUBIC),np.float32)[...,None]/255;cc*=.93+.14*big
def sv(a,f,srgb): b=(np.clip(l2s(a) if srgb else a,0,1)*255+.5).astype(np.uint8)[::-1];Image.fromarray(b).save(R+f,quality=90)
sv(cc,'t_cloth.jpg',True);sv(nor,'t_clothn.jpg',False)
sk_=np.asarray(Image.open(glob.glob(R+'sys/skins/young_asian_male/*.png')[0]).convert('RGB'),np.float32)[::-1]/255
L=sk_.mean(2);bl=np.asarray(Image.fromarray((L*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(9)),np.float32)/255;hp=np.clip(L-bl,-.06,.06)
fine=np.asarray(Image.fromarray(((rng.normal(0,.16,(S_,S_))+.5).clip(0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.3)),np.float32)/255-.5;hgt=hp*10+fine*1.6
gy,gx=np.gradient(hgt);nn=np.dstack([-gx*1.0,-gy*1.0,np.ones_like(gx)]);nn/=np.linalg.norm(nn,axis=2,keepdims=True);sv(nn*.5+.5,'t_skinn.jpg',False)
As=up2(aos,S_)[...,None];sl_=s2l(sk_);tan=np.array([.74,.60,.50]);sl_=sl_*tan;sl_=sl_*np.power(np.clip(As*1.08,0,1),np.array([.55,1.0,1.2])*1.1);sv(sl_,'t_skin.jpg',True)
def mat(n,tex,nrm=None,rough=.8,ns=1,alpha=False,sheen=False):
    m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=rough;t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(tex);nt.links.new(t.outputs[0],b.inputs['Base Color'])
    if alpha: nt.links.new(t.outputs[1],b.inputs['Alpha'])
    if nrm: q=nt.nodes.new('ShaderNodeTexImage');q.image=bpy.data.images.load(nrm);q.image.colorspace_settings.name='Non-Color';w=nt.nodes.new('ShaderNodeNormalMap');w.inputs[0].default_value=ns;nt.links.new(q.outputs[0],w.inputs[1]);nt.links.new(w.outputs[0],b.inputs['Normal'])
    return m
e_=np.asarray(Image.open(R+'sys/eyes/materials/brown_eye.png').convert('RGB'),np.float32)/255;sat=(e_.max(2)-e_.min(2))/(e_.max(2)+1e-3);w_=np.clip((sat-.3)/.25,0,1)[...,None];Lm=e_.mean(2,keepdims=True);e_=e_*(1-w_)*np.array([.93,.91,.88])+w_*(Lm*1.35*np.array([.95,.62,.38]));Image.fromarray((np.clip(e_,0,1)*255).astype(np.uint8)).save(R+'t_eye.png')
def setm(o,m): o.data.materials.clear();o.data.materials.append(m)
setm(lo,mat('cloth',R+'t_cloth.jpg',R+'t_clothn.jpg',.82));setm(bo,mat('skin',R+'t_skin.jpg',R+'t_skinn.jpg',.52));setm(ey,mat('eye',R+'t_eye.png',None,.08));0
bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in(lo,bo,ey)]
bpy.ops.export_scene.gltf(filepath=R+'monk2.glb',use_selection=True,export_format='GLB',export_image_format='AUTO',export_animations=False,export_tangents=False)
import os;print('done',os.path.getsize(R+'monk2.glb')//1024,'KB',round(time.time()-T0));bpy.ops.wm.save_as_mainfile(filepath=R+'monk2.blend')
