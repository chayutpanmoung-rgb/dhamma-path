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
def clothpat(cc):   # ลายพุ่มบนสนับเพลา
    c=np.array(lin(K['pants']));hit=(np.abs(colr-c).max(2)<.012+c.max()*.12);x,y,z=PL[...,0],PL[...,1],PL[...,2];sd=np.where(x>0,1,-1);lx=x-sd*.105;an=np.arctan2(lx,-(y-CY))
    u=an/TAU*12;v=(z-KN)/.056;u=u+.5*(np.floor(v)%2);fu=np.abs(u%1-.5)*2;fv=np.abs(v%1-.5)*2;d=fu**.85+fv**.85
    d=K['patf'](u,v,fu,fv,d) if K.get('patf') else d;m=1-S01(.40,.47,d);m=m if not K.get('patf') else 1-S01(.36,.44,d);d=d if not K.get('patf') else 9.;fu,fv=(fu,fv) if not K.get('patf') else (0.,0.);m=np.maximum(m,.55*(S01(.60,.64,d)-S01(.72,.76,d)));m=np.maximum(m,.8*(1-S01(.26,.36,np.hypot(fu-1,fv-1))));m=(m*hit*(z<PV+.07))[...,None];g=np.array(lin(K['pat']));out=cc*(1-m)+g*m*.9*np.clip(cc.mean(2,keepdims=True)/max(c.mean(),1e-4),.35,1.1);print('pat',round(float(hit.mean()),3));return out
