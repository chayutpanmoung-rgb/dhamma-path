# แผ่นพุ่มไม้ เรนเดอร์จากใบไม้จริงทีละใบใน Blender (พื้นโปร่ง) → tex/leaf.webp (2x2: พุ่มใบ, กอหญ้า, กอดอกไม้, ใบไผ่/ใบสน)
import bpy,math,random,sys
from mathutils import Vector,Matrix,Euler
random.seed(4); R=random.random
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=40; s.cycles.use_denoising=False; s.render.film_transparent=True; s.render.resolution_x=s.render.resolution_y=512; s.view_settings.view_transform='Standard'
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.75
    l=bpy.data.lights.new('s','SUN'); l.energy=2.2; l.angle=.6; o=bpy.data.objects.new('s',l); s.collection.objects.link(o); o.rotation_euler=(math.radians(-38),math.radians(20),0)
    c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=2; o=bpy.data.objects.new('c',c); s.collection.objects.link(o); o.location=(0,0,6); s.camera=o; return s
def lin(h): return tuple((int(h[i:i+2],16)/255)**2.2 for i in(1,3,5))+(1,)
M={}
def mat(h,tr=.35):
    if h in M: return M[h]
    m=bpy.data.materials.new(h); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=lin(h); b.inputs['Roughness'].default_value=.55; t=n.nodes.new('ShaderNodeBsdfTranslucent'); t.inputs[0].default_value=lin(h); x=n.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value=tr; n.links.new(b.outputs[0],x.inputs[1]); n.links.new(t.outputs[0],x.inputs[2]); n.links.new(x.outputs[0],n.nodes['Material Output'].inputs[0]); M[h]=m; return m
def obj(v,f,m,mw=None):
    me=bpy.data.meshes.new('m'); me.from_pydata(v,[],f); me.materials.append(mat(m)); me.shade_smooth(); o=bpy.data.objects.new('o',me); bpy.context.scene.collection.objects.link(o); 
    if mw: o.matrix_world=mw
    return o
def leafG(L,W,fold=.25,bend=.3,n=7,tip=1.3):   # ใบทรงรี ปลายแหลม พับกลาง โค้งงอ
    v=[];f=[]
    for i in range(n+1):
        t=i/n; w=W*math.sin(math.pi*min(1,t**.75))**.9*(1-t**4*.2); y=t*L; z=-bend*L*t*t; v+=[(-w,y,z+w*fold*2),(0,y,z),(w,y,z+w*fold*2)]
        if i<n: a=i*3; f+=[(a,a+1,a+4,a+3),(a+1,a+2,a+5,a+4)]
    return v,f
def rend(s,n): s.render.filepath='/home/claude/d3/raw/'+n+'.png'; bpy.ops.render.render(write_still=True)
# 1 พุ่มใบ
s=reset(); M.clear(); G=['#3f7a2a','#4f8f33','#2f6322','#6aa53f','#86b94c','#386e2c']
for k in range(300):
    a=R()*6.283; r=math.sqrt(R())*.78; x,y=math.cos(a)*r,math.sin(a)*r; z=(1-r*r)*.6*R(); L=.17+R()*.12; v,f=leafG(L,L*.27); obj(v,f,random.choice(G),Matrix.Translation((x,y,z))@Euler((R()*1.0-.55,R()*1.2-.6,a-1.57+random.gauss(0,.7))).to_matrix().to_4x4())
for k in range(9):
    a=k*.7+R()*.3; v=[(-.008,0,0),(.008,0,0),(.004,.75,.1),(-.004,.75,.1)]; obj(v,[(0,1,2,3)],'#5a4530',Euler((0,0,a)).to_matrix().to_4x4())
rend(s,'leaf')
# 2 กอหญ้า
s=reset(); M.clear(); G=['#5f8c33','#7ba443','#4a7429','#94b557','#3f6a26']
for k in range(120):
    x=random.gauss(0,.24); L=.7+R()*1.05; lean=x*1.3+random.gauss(0,.22); w=.013+R()*.012; v=[];f=[]
    for i in range(9):
        t=i/8; ww=w*(1-t**1.6); X=x+lean*t**1.8*.8; Y=-1+L*t*(1-.12*abs(lean)*t); v+=[(X-ww,Y,R()*.0+k*.004),(X+ww,Y,k*.004+.01)]
        if i<8: a=i*2; f.append((a,a+1,a+3,a+2))
    obj(v,f,random.choice(G))
rend(s,'grass')
# 3 กอดอกไม้
s=reset(); M.clear(); 
for k in range(70):
    x=random.gauss(0,.33); L=.25+R()*.45; v,f=leafG(L,L*.13,bend=.1); obj(v,f,random.choice(['#4a7d2c','#5f9438','#3b6a27']),Matrix.Translation((x,-1,k*.003))@Euler((0,0,-x*1.5+random.gauss(0,.35))).to_matrix().to_4x4())
for k in range(13):
    x=random.gauss(0,.36); y=-.25+R()*.85; v=[(x*.5-.009,-1,.2),(x*.5+.009,-1,.2),(x+.006,y,.25),(x-.006,y,.25)]; obj(v,[(0,1,2,3)],'#4a7d2c'); c=random.choice(['#ffffff','#fff3f6','#ffffff','#fdf6e6'])
    for j in range(8):
        v,f=leafG(.115,.036,bend=.35,fold=.1); obj(v,f,c,Matrix.Translation((x,y,.3+k*.02))@Euler((.25,0,j*.785+k)).to_matrix().to_4x4())
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.034,location=(x,y,.33+k*.02),segments=14,ring_count=8); bpy.context.object.data.materials.append(mat('#f2b632',0))
rend(s,'flower')
# 4 กิ่งไผ่
s=reset(); M.clear()
for b in range(9):
    a=-1.15+b*.29+random.gauss(0,.08); L=.75+R()*.5; p=[]
    for i in range(12): t=i/11; p.append((math.sin(a)*L*t, .55*math.cos(a)*L*t*1.6-.75*t*t+.25*0, t*.1))
    for i in range(1,12):
        for sd in(-1,1):
            q=p[i]; dr=math.atan2(-(p[i][0]-p[i-1][0]),p[i][1]-p[i-1][1]); l=.26+R()*.14; v,f=leafG(l,l*.085,bend=.4,fold=.3); obj(v,f,random.choice(['#6f9a3a','#8bb04a','#557f2c','#a3c05c']),Matrix.Translation(q)@Euler((R()*.5-.2,R()*.5-.25,dr+sd*(.5+R()*.3))).to_matrix().to_4x4())
    for i in range(11): x0,y0,_=p[i];x1,y1,_=p[i+1]; obj([(x0-.006,y0,0),(x0+.006,y0,0),(x1+.006,y1,0),(x1-.006,y1,0)],[(0,1,2,3)],'#7d8a45')
rend(s,'bamboo')
