VW=dict(a=[(0,13,1.98,4.2,560),(.7,13,1.98,4.3,640),(1.571,13,1.98,4.6,700)],h=[(0,13,2.45,2.3,700),(.6,13,2.45,2.3,700),(1.2,13,2.4,2.3,560)],b=[(3.14,13,1.98,4.2,560),(2.4,13,1.98,4.3,640)])
def view(out,vs,h=560,spl=12):
    sc.render.engine='CYCLES';sc.cycles.samples=spl;sc.cycles.use_denoising=True;w=bpy.data.worlds.new('vw');sc.world=w;w.use_nodes=True;n=w.node_tree.nodes['Background'];n.inputs[0].default_value=(.55,.60,.68,1);n.inputs[1].default_value=.8
    l=bpy.data.objects.new('l',bpy.data.lights.new('l','SUN'));l.data.energy=2.2;l.data.angle=.1;sc.collection.objects.link(l);l.rotation_euler=(math.radians(48),0,math.radians(-38))
    c=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc.collection.objects.link(c);sc.camera=c;c.data.type='ORTHO';sc.view_settings.view_transform='Standard';I=[]
    for a,d,z,sz,wd in vs:
        sc.render.resolution_x=wd;sc.render.resolution_y=h;c.data.sensor_fit='VERTICAL';c.data.ortho_scale=sz;ox=-.55 if a==1.571 else 0;c.location=(math.sin(a)*d,-math.cos(a)*d+(ox if sz>3 else -1.6),z+.8);c.rotation_euler=(V((0,ox if sz>3 else -1.6,z))-c.location).to_track_quat('-Z','Y').to_euler();sc.render.filepath='/tmp/hc/f/v.png';bpy.ops.render.render(write_still=True);I.append(Image.open('/tmp/hc/f/v.png').convert('RGB').copy())
    o=Image.new('RGB',(sum(i.width for i in I),h));x=0
    for i in I: o.paste(i,(x,0));x+=i.width
    o.save(out)
