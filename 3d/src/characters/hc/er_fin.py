exec(open('/home/claude/real/hc/er_view.py').read())
def miscTex(S=256):
    yy,xx=np.mgrid[0:S,0:S];x=(xx+.5)/S;v=1-(yy+.5)/S;H=lambda h:np.array([int(h[i:i+2],16)/255 for i in(0,2,4)]);c=np.zeros((S,S,3))
    t=np.clip(v/.48,0,1)[...,None];tusk=H('cdb285')*(1-S01(0,.35,t))+H('ece0c6')*S01(0,.35,t);tusk=tusk*(1-.05*np.abs(np.sin(v*190))[...,None]);c[:]=tusk
    nl=(x>.55)&(v<.5);w=(v/.48)[...,None];nail=H('cdb5a4')*(1-w)+H('e8d6c8')*w;c=np.where(nl[...,None],nail*(.94+.06*np.cos((x-.775)*60))[...,None],c)
    r=np.hypot(x-.75,v-.75)/.22;an=np.arctan2(v-.75,x-.75);iris=H('6b3f1c')*(.75+.35*np.sin(an*23)[...,None]*.4+.35*S01(.2,.6,r)[...,None]);e=iris;e=np.where((r<.24)[...,None],H('0c0705'),e);e=np.where((r>.60)[...,None],H('2a1509'),e);e=np.where((r>.74)[...,None],H('d8c4b0'),e);e=np.where((r>.93)[...,None],H('6b4a40'),e);e=np.where((np.hypot(x-.735+.02,v-.80)<.022)[...,None],H('ffffff'),e);k=(x>.5)&(v>.5);c=np.where(k[...,None],e,c)
    c=np.where(((x<.38)&(v>.5)&(v<.72))[...,None],H('c9b0a4'),c);c=np.where(((x>=.38)&(x<.5)&(v>.5)&(v<.72))[...,None],H('2a1a12'),c);c=np.where(((x<.5)&(v>.75))[...,None],H('f4e2b8')*(.95+.05*np.sin(v*160))[...,None],c)
    Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).save(O+'misc_c.png')
miscTex()
def mat(n,tex=None,nrmt=None,rough=.6,metal=0,ns=1,c=None,dbl=False):
    m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;m.use_backface_culling=not dbl
    if c: b.inputs['Base Color'].default_value=(*c,1)
    if tex: t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(tex);nt.links.new(t.outputs[0],b.inputs['Base Color'])
    if nrmt: t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(nrmt);t.image.colorspace_settings.name='Non-Color';w=nt.nodes.new('ShaderNodeNormalMap');w.inputs[0].default_value=ns;nt.links.new(t.outputs[0],w.inputs[1]);nt.links.new(w.outputs[0],b.inputs['Normal'])
    return m
def setm(o,m): o.data.materials.clear();o.data.materials.append(m)
setm(gO,mat('gold',O+'gold_c.png',O+'gold_n.png',.32,.88,dbl=True));setm(cO,mat('cloth',O+'cloth_c.png',O+'cloth_n.png',.72,.0,dbl=True));setm(mO,mat('ivory',O+'misc_c.png',None,.30,dbl=True))
if QK:
    W_=mat('hq',c=(.72,.66,.60));setm(lh,W_);setm(lb,W_);HH=[]
    for i in range(3): o=lh.copy();sc.collection.objects.link(o);o.matrix_world=TMI[i];HH.append(o)
    for o in(lh,hh,bh): o.hide_render=True
    for a in(sys.argv[2] if len(sys.argv)>2 else 'a,h,b').split(','): view(f'/tmp/hc/q_{a}.png',VW[a],620,14)
else: exec(open('/home/claude/real/hc/er_out.py').read())
