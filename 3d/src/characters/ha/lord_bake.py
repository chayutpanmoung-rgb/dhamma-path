for o in PROPS+orb: o.hide_render=True   # ของในมืออยู่ข้างต้นขาในท่าตั้งต้น ไม่ให้ทิ้งเงาบนผ้า
# พิกัด 3 มิติของทุกจุดภาพ (ใช้วาดลายผ้า รอยแตก เส้นขอบตา)
def posbake(o,size):
    old=[m for m in o.data.materials];m=bpy.data.materials.new('pos');m.use_nodes=True;nt=m.node_tree;g=nt.nodes.new('ShaderNodeNewGeometry');a=nt.nodes.new('ShaderNodeVectorMath');a.operation='ADD';a.inputs[1].default_value=(1,1,1);e=nt.nodes.new('ShaderNodeEmission');nt.links.new(g.outputs['Position'],a.inputs[0]);nt.links.new(a.outputs[0],e.inputs[0]);nt.links.new(e.outputs[0],nt.nodes['Material Output'].inputs[0])
    o.data.materials.clear();o.data.materials.append(m);im=bpy.data.images.new('p'+o.name,size,size,float_buffer=True,is_data=True);t=nt.nodes.new('ShaderNodeTexImage');t.image=im;nt.nodes.active=t;sc.cycles.samples=1;bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.bake(type='EMIT',margin=12)
    r=np.empty(size*size*4,np.float32);im.pixels.foreach_get(r);bpy.data.images.remove(im);o.data.materials.clear();[o.data.materials.append(q) for q in old];return r.reshape(size,size,4)[...,:3]-1
PL=posbake(lo,S_);PS=posbake(bo,2048)
S01=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def fnoise(p,f,sd=0,oc=3):
    r=0;a=1;rg=np.random.default_rng(sd+11)
    for i in range(oc):
        for j in range(3): k=rg.normal(0,1,3);k=k/np.linalg.norm(k)*f*TAU;r=r+a*np.sin(p@k.astype(np.float32)+rg.uniform(0,6.28));
        f*=2.1;a*=.55
    return r/3
def clothpat(cc):   # ลายพุ่มข้าวบิณฑ์ทองบนผ้านุ่ง และลายพุ่มเล็กบนเสื้อ
    wv=(np.sin(PL[...,2]*2600)*.035+np.sin((PL[...,0]*1.3+PL[...,1])*2100)*.035+.10*fnoise(PL*np.array([3.,3.,.6],np.float32),5.,3,2))[...,None];cc=cc*(1+wv)   # เนื้อผ้าไหมทอ
    x,y,z=PL[...,0],PL[...,1],PL[...,2];an=np.arctan2(x,-(y-CY));out=cc
    for kc,kp,nu_,dv,zr in((K['pants'],K['pat'],K['patn'],.066,(AN+.16,PV+.12)),(K.get('jacket'),K.get('jpat'),20,.056,(0,9))):
        if not kc: continue
        c=np.array(lin(kc));hit=(np.abs(colr-c).max(2)<.012+c.max()*.10)*(z>zr[0])*(z<zr[1]);u=an/TAU*nu_;v=z/dv;u=u+.5*(np.floor(v)%2);fu=np.abs(u%1-.5)*2;fv=np.abs(v%1-.5)*2;d=fu**.95+fv**1.05
        m=1-S01(.26,.33,d);m=np.maximum(m,.75*(S01(.46,.50,d)-S01(.60,.66,d)));m=np.maximum(m,.8*(1-S01(.16,.26,np.hypot(fu-1,fv-1))));m=(m*hit)[...,None];g=np.array(lin(kp));sh_=np.clip(cc.mean(2,keepdims=True)/max(c.mean(),1e-4),.35,1.1);out=out*(1-m*.92)+g*m*.92*sh_;print('pat',kc,round(float(hit.mean()),3))
    return out
