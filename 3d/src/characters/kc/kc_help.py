# ตัวช่วยของบอส 5 6 7: กลีบบัวเหล็ก หนามเหล็ก และวัตถุเรืองแสง (มีภาพไล่สีของตัวเอง)
CROWN=K['crown'].get('kind','tier');glow=[];GLW=[];FLB=['flame_a','flame_b','flame_c'];_rg=np.random.default_rng(17)
def frame(t,n): t=V(t).normalized();n=V(n);n=(n-t*n.dot(t)).normalized();return t,n,t.cross(n).normalized()
def lotusw(v,tip=.72): return max(0,((v+.10)/1.10)**.55*(1-v)**tip)/.5005*(1 if tip==.72 else 1)
def petal(name,c,up,out,L,w,part,a0=0,a1=60,g='iron',tri=110,base='343a40',rim='b4c0c4',mid='4c575e',cup=.38,th=.0035,nv=15,nu=9,hot=None,tip=.72):
    """กลีบบัว: งอกตาม up แล้วโค้งออกไปทาง out จากมุม a0 ถึง a1"""
    u_,o_,s_=frame(up,out);pts=[V(c)];ds=L/(nv*3);T_=[]
    for i in range(nv*3+1):
        v=i/(nv*3);a=math.radians(a0+(a1-a0)*v**1.25);d=u_*math.cos(a)+o_*math.sin(a);T_.append((d,o_*math.cos(a)-u_*math.sin(a)));pts.append(pts[-1]+d*ds)
    def f(u,v):
        i=min(nv*3,int(round(v*nv*3)));x=(u-.5)*2;W=w*lotusw(v,tip);q=abs(x);return pts[i]+s_*(x*W)+T_[i][1]*(-W*cup*(1-x*x)*1.0+W*cup*.0-.0+.10*W*max(0,1-q*5))
    o=grid(name,f,nu,nv,False,base);ca=o.data.color_attributes['Col']
    for i in range(nu):
        for j in range(nv):
            q=abs(i/(nu-1)-.5)*2;v=j/(nv-1);c_=lin(rim) if (q>.78 or v>.86) else mixc(base,mid,.55*v+.45*(1-q));ca.data[i*nv+j].color=[*c_,1]
    m=o.modifiers.new('s','SOLIDIFY');m.thickness=th;m.offset=0;bake_mod(o);recalc(o);return mat_of(o,g,tri,part)
def spike(name,p,n,L,r,part,hot=1,k=7,bend=None,flange=1):
    """หนามเหล็ก: โคนมีแหวน ปลายแหลม ปลายแดงร้อน"""
    n=V(n).normalized();e1=n.cross(V((.31,.17,.93))).normalized();e2=n.cross(e1);bend=V(bend) if bend else V((0,0,0))
    pf_=[(r*1.45,-.12*L),(r*1.45,.05*L),(r*1.0,.09*L),(r*.80,.35*L),(r*.45,.68*L),(.0004,L)] if flange else [(r*1.05,-.10*L),(r*1.0,.06*L),(r*.80,.35*L),(r*.45,.68*L),(.0004,L)]
    vs=[];uvs=[];nv=len(pf_)
    for i in range(k+1):
        a=i/k*TAU
        for r_,z in pf_: h=max(0,z/L);vs.append(V(p)+n*z+bend*(h*h)+(e1*math.cos(a)+e2*math.sin(a))*r_);uvs.append((.55+.16*(i%2),.02+.96*(h if hot else h*.45)))
    fs=[[i*nv+j,(i+1)*nv+j,(i+1)*nv+j+1,i*nv+j+1] for i in range(k) for j in range(nv-1)]
    return addglow(name,vs,fs,uvs,part)
def addglow(name,vs,fs,uvs,part):
    o=mk(name,vs,fs,uvs,fs);bm=bmesh.new();bm.from_mesh(o.data)
    if bm.calc_volume(signed=True)<0: bmesh.ops.reverse_faces(bm,faces=bm.faces);bm.to_mesh(o.data)
    bm.free();[setattr(p,'use_smooth',True) for p in o.data.polygons];o.hide_render=True;GLW.append((o,part))
    glow.append(o);return o
def lock(name,pts,nrm,W,hf,bone,ns=8,sharp=.8,u0=.02):
    """ปอยเปลวไฟ: pts แนวกลางปอย"""
    N_=len(pts);vs=[];uvs=[];L_=[0]
    for i in range(1,N_): L_.append(L_[-1]+(pts[i]-pts[i-1]).length)
    for i in range(ns+1):
        a=i/ns*TAU
        for j in range(N_):
            v=j/(N_-1);t=(pts[min(N_-1,j+1)]-pts[max(0,j-1)]).normalized();n=nrm[j];b=t.cross(n).normalized();n=b.cross(t).normalized();w=W*(.62+.62*math.sin(min(1,v*1.7+.05)*math.pi)**1.0*(v<.6))*(1-v)**sharp+.0002 if 0 else W*((v+.22)/1.22)**.45*(1-v)**sharp*1.75+.0002
            vs.append(pts[j]+b*(math.cos(a)*w)+n*(math.sin(a)*w*hf));uvs.append((.25+.23*math.cos(a),.02+.96*v))
    fs=[[i*N_+j,(i+1)*N_+j,(i+1)*N_+j+1,i*N_+j+1] for i in range(ns) for j in range(N_-1)]
    o=addglow(name,vs,fs,uvs,'head')
    if bone:
        g=o.vertex_groups.new(name='head');s=o.vertex_groups.new(name=bone);GLW.pop()
        for v in o.data.vertices: k=((v.index%N_)/(N_-1))**1.4;g.add([v.index],1-k,'REPLACE');s.add([v.index],k,'REPLACE')
    return o
def flamebones():
    bpy.context.view_layer.objects.active=arm;bpy.ops.object.mode_set(mode='EDIT')
    for n,x in zip(FLB,(0,.06,-.06)): e=arm.data.edit_bones.new(n);e.head=(x,cyh,H-.06);e.tail=(x,cyh,H+.10);e.parent=arm.data.edit_bones['head']
    bpy.ops.object.mode_set(mode='OBJECT')
def glowtex(sz=256):   # ครึ่งซ้าย=เปลวผม · แถบถัดมา=หนามเหล็กปลายร้อน · แถบขวา=หลาวเหล็กเผาไฟ
    v,u=np.mgrid[0:sz,0:sz]/(sz-1);u,v=u,v;S=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));C=lambda *q:np.array(q,float)
    def ramp(t,ks): return np.stack([np.interp(t,[k[0] for k in ks],[k[1][i] for k in ks]) for i in range(3)],2)
    x=np.abs(u-.25)/.23;wv=.12*np.sin(v*17+u*30)+.06*np.sin(v*41-u*52);t=np.clip(v*.80+.55*np.clip(x,0,1)**1.8+wv*(.3+v)-.06,0,1)
    hair=ramp(t,[(0,C(1.,.50,.045)),(.20,C(1.,.30,.012)),(.45,C(.90,.105,.003)),(.72,C(.50,.022,.001)),(1,C(.17,.005,.0))])
    ir=C(.036,.034,.036);h=S(.36,.92,v);iron=ir*(1+.5*np.sin(u*300)[...,None]*0);sp=ramp(h,[(0,C(0,0,0)),(.35,C(.22,.008,0)),(.7,C(.95,.13,.004)),(1,C(1.,.50,.06))]);h2=S(.0,.75,v);rod=ramp(h2,[(0,C(0,0,0)),(.25,C(.25,.01,0)),(.55,C(1.,.10,.002)),(1,C(1.,.40,.04))])
    em=np.where((u<.5)[...,None],hair,np.where((u<.75)[...,None],sp,rod));bc=np.where((u<.5)[...,None],hair*.22,ir*(1.6+0*v[...,None]))
    for a,f in((em,'fe.png'),(bc,'fc.png')): Image.fromarray((np.clip(l2s(a),0,1)*255).astype(np.uint8)[::-1]).save(O+f)
def glowmat():
    for o,part in GLW:
        acc={}
        for v in o.data.vertices:
            w=part(v.co) if callable(part) else {part.lstrip('@'):1}
            for n_,x in w.items():
                if x>.004: acc.setdefault(n_,[]).append((v.index,x))
        for n_,l in acc.items():
            g=o.vertex_groups.new(name=n_)
            for i,x in l: g.add([i],x,'REPLACE')
    glowtex();m=mat('flame',O+'fc.png',None,.55,False,.0);return emis(m,O+'fe.png',K.get('glowk',1.1))
# ---- ปากและเขี้ยวเฉพาะตัว
def lipgap(x):
    P_=[p for p in LP if abs(abs(p.x)-abs(x))<.0055];zz=sorted(P_,key=lambda p:p.z);b=max(range(1,len(zz)),key=lambda i:zz[i].z-zz[i-1].z);return zz[b].z,zz[b-1].z,min(p.y for p in zz[b:]),min(p.y for p in zz[:b])   # ริมฝีปากบน (ขอบล่าง), ริมฝีปากล่าง (ขอบบน), หน้า y
def tk(name,TP,r,tri=140,col='f3e6c4',sq=1):
    q=smoothpath(TP,24);strand(name,q,[V((0,-1,0))]*24,lambda v:r*(1-v)**.6+.0003,lambda v:r*sq*(1-v)**.6+.0003,col,tri,k=12)
def teefix(o):
    if K.get('teethfn')!='roar': return
    bm=bmesh.new();bm.from_mesh(o.data);seen=set();isl=[]
    for v in bm.verts:
        if v in seen: continue
        st=[v];seen.add(v);l=[]
        while st:
            x=st.pop();l.append(x.index)
            for e in x.link_edges:
                y=e.other_vert(x)
                if y not in seen: seen.add(y);st.append(y)
        isl.append(l)
    bm.free();V_=o.data.vertices;zu,zl,yu,yl=lipgap(MX*.2);mid=(zu+zl)/2;info=[(len(l),round(min(V_[i].co.z for i in l),3),round(max(V_[i].co.z for i in l),3),round(min(V_[i].co.y for i in l),3)) for l in isl];print('teeisl',len(isl),info[:8],'lip',round(zu,3),round(zl,3),round(yl,3))
    big=set(i for l in isl if len(l)>200 for i in l)
    for l in isl:
        if len(l)>200: continue
        zc_=sum(V_[i].co.z for i in l)/len(l);lo_=zc_<mid+.004;x0=sum(V_[i].co.x for i in l)/len(l)
        try: zu_,zl_,yu_,yl_=lipgap(min(abs(x0),MX*.8))
        except Exception: zu_,zl_,yu_,yl_=zu,zl,yu,yl
        y0=min(V_[i].co.y for i in l);dy=max(0,(yl_+.0065 if lo_ else yu_+.006)-y0);zt=max(V_[i].co.z for i in l);zb=min(V_[i].co.z for i in l);dz=(zl_+.0075-zt) if lo_ else (zu_-.0085-zb);dz=dz if lo_ else min(0,dz)
        for i in l: V_[i].co.y+=dy;V_[i].co.z+=dz
    bm=bmesh.new();bm.from_mesh(o.data);bm.verts.ensure_lookup_table();bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.index in big],context='VERTS');bm.to_mesh(o.data);bm.free()
def kcteeth():
    f=K['teethfn'];L_,r_=K['tusk']
    for s in(1,-1):
        if f=='roar':
            x=MX*.60;zu,zl,yu,yl=lipgap(x);print('lipgap',[round(q,3) for q in(zu,zl,yu,yl)],'MX',round(MX,3))
            tk('tusk%d'%s,[(s*x*.94,yl+.014,zl-.010),(s*x,yl+.004,zl+.000),(s*(x+L_*.16),yl-.004,zl+L_*.30),(s*(x+L_*.34),yl-.003,zl+L_*.66),(s*(x+L_*.34),yl+.005,zl+L_)],r_)
            x=MX*.36;zu,zl,yu,yl=lipgap(x);tk('ufang%d'%s,[(s*x*1.2,yu+.012,zu+.010),(s*x*1.26,yu+.004,zu),(s*x*1.34,yu+.001,zu-L_*.24),(s*x*1.30,yu+.006,zu-L_*.48)],r_*.78)
        if f=='sabre':
            x=MX*.62;y0=min(p.y for p in LP if abs(abs(p.x)-x)<.006 and p.z>MZ-.01);z0=MZ+.001
            tk('tusk%d'%s,[(s*x*.95,y0+.010,z0+.006),(s*x,y0+.001,z0+.000),(s*(x+L_*.10),y0-.006,z0-L_*.32),(s*(x+L_*.12),y0-.002,z0-L_*.70),(s*(x+L_*.02),y0+.007,z0-L_)],r_)
            x=MX*.34;y1=min(p.y for p in LP if abs(abs(p.x)-x)<.006);tk('lt%d'%s,[(s*x,y1+.010,MZ-.010),(s*x,y1+.003,MZ-.004),(s*x,y1+.004,MZ+.008)],r_*.62,60)
        if f=='clench':
            b=V((s*MX*.72,0,MZ-.006));y0=min(p.y for p in LP if abs(abs(p.x)-abs(b.x))<.006)
            tk('tusk%d'%s,[(b.x*.92,y0+.012,b.z-.006),(b.x,y0+.001,b.z-.002),(b.x+s*L_*.22,y0-.010,b.z+L_*.30),(b.x+s*L_*.34,y0-.012,b.z+L_*.66),(b.x+s*L_*.26,y0-.008,b.z+L_)],r_)
            for i,xx in enumerate((.12,.36)):   # ฟันขบเป็นซี่ใหญ่
                x=MX*xx;ys=min(p.y for p in LP if abs(abs(p.x)-x)<.006)+.0045
                for q,(za,zb) in enumerate(((MZ+.012,MZ+.0005),(MZ-.013,MZ-.0005))):
                    pts=[V((s*x,ys+.002,za)),V((s*x,ys,(za+zb)/2)),V((s*x,ys+.0008,zb))];pp=smoothpath(pts,10);w_=MX*.108
                    strand('inc%d%d%d'%(s,i,q),pp,[V((0,-1,0))]*10,lambda v,w_=w_:w_*(.80+.20*v)*(1 if v<.93 else .82),lambda v:.0032*(1 if v<.93 else .6),'efe0ba',44,k=10,n=10)
