def leaf(name,c,out,up,hh,w,g,col,rim,tri,part='head',lean=0,back=0,gem=None):
    out=V(out).normalized();up=V(up).normalized();sd=up.cross(out).normalized();NV=20
    def f(u,v):
        W=w*(math.sin(min(1,.22+v*.92)*math.pi)**.75)*(1-v)**.32+.0004;x=(u-.5)*2;th_=1-abs(x);d=.0042*th_**.7*(1-v*.6)*(w/.018)**.5*(1+.35*math.cos(v*16)*th_)
        return c+sd*(x*W+lean*hh*v*v)+up*(hh*v)+out*(d-back*hh*v*v+.0008)
    o=grid(name,f,13,NV,False,col);solid(o,max(.0016,.0022*(w/.018)**.5));recalc(o)
    bm=bmesh.new();bm.from_mesh(o.data)
    if bm.calc_volume(signed=True)<0: bmesh.ops.reverse_faces(bm,faces=bm.faces);bm.to_mesh(o.data)
    bm.free()
    ca=o.data.color_attributes['Col']
    for v_,d_ in zip(o.data.vertices,ca.data):
        q=v_.co-c;h_=q.dot(up)/hh;x=(q.dot(sd)-lean*hh*h_*h_)/(w*(math.sin(min(1,max(0,.22+h_*.92))*math.pi)**.75+.01)*(max(0,1-h_))**.32+.0004)
        cc_=rim if abs(x)>.62 or h_>.86 else (gem if gem and h_<.46 and h_>.10 and abs(x)<.42 else col);d_.color=[*lin(cc_),1]
    return mat_of(o,g,tri,part)
