# ภาพร่างเร็ว (ท่ายืนตั้งต้น) ก่อนอบภาพจริง
from PIL import Image
for o in list(sc.objects): o.hide_render=True
_bo=mk('skq',PC,F,uv,FT);_m=_bo.modifiers.new('s','SUBSURF');_m.render_levels=1;_ey=mk('eyq',[v.co for v in pe.vertices],[list(p.vertices) for p in pe.polygons],EU,EF)
def _mt(o,c=None,r=.5,me=0,tx=None,vc=0,em=0):
    q=bpy.data.materials.new('q');q.use_nodes=True;nt=q.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=me
    if c: b.inputs['Base Color'].default_value=(*c,1)
    if tx: t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(tx);nt.links.new(t.outputs[0],b.inputs['Base Color'])
    if vc: t=nt.nodes.new('ShaderNodeVertexColor');t.layer_name='Col';nt.links.new(t.outputs[0],b.inputs['Base Color'])
    if em: b.inputs['Emission Color'].default_value=(1,.3,.05,1);b.inputs['Emission Strength'].default_value=em
    o.data.materials.clear();o.data.materials.append(q);o.hide_render=False
_mt(_bo,K['skinc'],.45);_mt(_ey,tx=R+'sys/eyes/materials/brown_eye.png',r=.08)
for o in cloth: _mt(o,vc=1,r=.8)
for o in gold: g=MATG.get(o.name);_mt(o,vc=1,r=.3 if g!='iron' else .5,me=.9 if g!='ember' else 0,em=3 if g=='ember' else 0)
O='/tmp/kc/f/'+KEY
s2l=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4);l2s=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.clip(c,0,None)**(1/2.4)-.055)
if glow:
    glowtex()
    for o in glow:
        _mt(o,tx=O+'fc.png',r=.55);nt=o.data.materials[0].node_tree;t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(O+'fe.png');b=nt.nodes['Principled BSDF'];nt.links.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1
sc.render.engine='CYCLES';sc.cycles.samples=6;sc.cycles.use_denoising=False;sc.world=bpy.data.worlds.new('w');sc.world.use_nodes=True;_n=sc.world.node_tree.nodes['Background'];_n.inputs[0].default_value=(.75,.73,.7,1);_n.inputs[1].default_value=.8
def _l(p,e,s): l=bpy.data.objects.new('l',bpy.data.lights.new('l','AREA'));l.data.energy=e;l.data.size=s;l.location=p;sc.collection.objects.link(l);l.rotation_euler=(V((0,0,1.2))-l.location).to_track_quat('-Z','Y').to_euler()
_l((-1.6,-2.4,2.8),140,.8);_l((1.8,2,2.4),90,1)
_c=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc.collection.objects.link(_c);sc.camera=_c;sc.view_settings.view_transform='Standard'
im=[]
for an,ds,tz,ln,w in((0,5.2,.97,85,300),(.7,5.2,.97,85,300),(math.pi*.97,5.2,.97,85,300),(.0,1.35,H-.03,85,480),(.75,1.35,H-.03,85,480),(math.pi*.72,1.35,H-.03,85,360)):
    sc.render.resolution_x=w;sc.render.resolution_y=640;_c.data.lens=ln;_c.data.sensor_fit='VERTICAL';_c.data.sensor_height=36*.92 if ds>2 else 36;_c.location=V((math.sin(an)*ds,-math.cos(an)*ds,tz+.05));_c.rotation_euler=(V((0,0,tz))-_c.location).to_track_quat('-Z','Y').to_euler();p_=f'/tmp/kc/f/q_{KEY}.png';sc.render.filepath=p_;bpy.ops.render.render(write_still=True);im.append(Image.open(p_).convert('RGB').copy())
_w=sum(i.width for i in im[:3]);_o=Image.new('RGB',(max(_w,sum(i.width for i in im[3:])),1280));x=0
for i in im[:3]: _o.paste(i,(x,0));x+=i.width
x=0
for i in im[3:]: _o.paste(i,(x,640));x+=i.width
_o.save(f'/tmp/kc/f/q_{KEY}.png');print('QUICKOK tri est',sum(min(TRI[o.name][0],sum(len(p.vertices)-2 for p in o.data.polygons)) for o in gold),{g:sum(min(TRI[o.name][0],sum(len(p.vertices)-2 for p in o.data.polygons)) for o in gold if MATG.get(o.name)==g) for g in set(MATG.values())},'cloth',sum(TRI[o.name][0]*.72 for o in cloth))
