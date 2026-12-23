exec(open('/home/claude/real/hc/er_shape.py').read())
hh=head();bh=body();H=[]
for i in range(3): o=hh.copy();sc.collection.objects.link(o);o.matrix_world=TM(i);H.append(o)
hh.hide_render=True
exec(open('/home/claude/real/hc/er_view.py').read())
view('/tmp/hc/clay.png',VW[sys.argv[1] if len(sys.argv)>1 else 'a']);print('t',time.time()-T0,len(hh.data.vertices),len(bh.data.vertices))
