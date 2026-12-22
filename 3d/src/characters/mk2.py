src=open('/home/claude/real/monk.py').read().split('# ---- ผืนผ้า')[0]
a=src.index("for n in('upperarm_l','upperarm_r'):");b=src.index("bpy.context.view_layer.update();dg=")
pose='''
def rv(n,ax,deg):
    bpy.context.view_layer.update();b=arm.pose.bones[n];h=b.head.copy();b.matrix=M.Translation(h)@M.Rotation(math.radians(deg),4,V(ax))@M.Translation(-h)@b.matrix
def aim(n,d):
    bpy.context.view_layer.update();b=arm.pose.bones[n];c=(b.tail-b.head).normalized();d=V(d).normalized();rv(n,c.cross(d).normalized(),math.degrees(c.angle(d)))
P=arm.pose.bones
for s,k in(('l',1),('r',-1)):
    aim('upperarm_'+s,(k*.2,.05,-1));aim('lowerarm_'+s,(k*.07,-.2,-1));aim('hand_'+s,(k*.0,-.16,-1))
    rv('thigh_'+s,(0,1,0),k*4.4);rv('foot_'+s,(0,1,0),-k*4.4);rv('foot_'+s,(0,0,1),-k*4)
    def pn():
        bpy.context.view_layer.update();h=P['hand_'+s].head;i=P['index_01_'+s].head-h;p=P['pinky_01_'+s].head-h;n=i.cross(p).normalized();t=P['thumb_03_'+s].tail-h;n=n if n.dot(t)>0 else -n;return n,((i+p)/2).normalized()
    n,d=pn();want=V((-k*.92,.38,0));want=(want-d*want.dot(d)).normalized();n=(n-d*n.dot(d)).normalized();an=math.degrees(math.atan2(n.cross(want).dot(d),n.dot(want)));print('twist',s,an)
    ld=(P['lowerarm_'+s].tail-P['lowerarm_'+s].head).normalized();rv('lowerarm_'+s,ld,an*.55);n,d=pn();n=(n-d*n.dot(d)).normalized();an=math.degrees(math.atan2(n.cross(want).dot(d),n.dot(want)));rv('hand_'+s,d,an)
    n,d=pn()
    for q,(name,c) in enumerate((('index',9),('middle',13),('ring',16),('pinky',19))):
        base=P[name+'_01_'+s];f=(base.tail-base.head).normalized();ax=f.cross(n).normalized()
        # รวบนิ้วให้ชิด แล้วงอเข้าหาฝ่ามือ
        side=n.cross(d).normalized();off=math.degrees(math.asin(max(-1,min(1,f.dot(side)))));rv(name+'_01_'+s,n,off*.75 if n.cross(f).dot(side)<0 else -off*.75)
        for j,m in(('01',1),('02',1.7),('03',1.1)): rv(f'{name}_{j}_{s}',ax,c*m)
    rv('thumb_01_'+s,d,-k*8)
'''
src=src[:a]+pose+src[b:]
src=src.replace("tgt('expression/units/caucasian/mouth-corner-puller',.55)","tgt('expression/units/asian/mouth-corner-puller',.26);[tgt(f'eyes/{q}-eye-height2-incr',.08) for q in 'lr'];[tgt(f'eyes/{q}-eye-scale-incr',.12) for q in 'lr']")
src=src.replace("# ---- กระดูก","a2,f2,ft2=objload(R+'sys/eyelashes/eyelashes02/eyelashes02.obj');LU,LF=a2,ft2;lash=mk('lash',[T(v) for v in clo(R+'sys/eyelashes/eyelashes02/eyelashes02.mhclo')],f2,a2,ft2)\n# ---- กระดูก",1)
src=src.replace("for o in(body,eyes): m=o.","lw=lash.vertex_groups.new(name='head');lw.add(range(len(lash.data.vertices)),1,'REPLACE')\nfor o in(body,eyes,lash): m=o.")
src=src.replace("used=set(","pl=bpy.data.meshes.new_from_object(lash.evaluated_get(dg))\nused=set(",1)
exec(compile(src,'base','exec'))
import time,glob;from mathutils import noise
TAU=math.pi*2;ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(max(0,min(1,(x-a)/(b-a))));nz=lambda *p:noise.noise(V(p))
lin=lambda h:[(lambda c:c/12.92 if c<.04045 else((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4)]
def grid(name,fn,nu,nv,cyc,col):
    vs=[fn(i/(nu if cyc else nu-1),j/(nv-1)) for i in range(nu) for j in range(nv)];m=nu if cyc else nu-1
    o=mk(name,vs,[[i*nv+j,((i+1)%nu)*nv+j,((i+1)%nu)*nv+j+1,i*nv+j+1] for i in range(m) for j in range(nv-1)]);tint(o,col);return o
def tint(o,col):
    ca=o.data.color_attributes.get('Col') or o.data.color_attributes.new('Col','FLOAT_COLOR','POINT');c=lin(col) if isinstance(col,str) else col
    for d in ca.data: d.color=[*c,1]
def recalc(o):
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free();[setattr(p,'use_smooth',True) for p in o.data.polygons]
from mathutils.geometry import convex_hull_2d
def hullr(pts,cy,NT):
    P2=[V((p.x,p.y-cy)) for p in pts];h=[P2[i] for i in convex_hull_2d(P2)];R_=[]
    for i in range(NT):
        t=i/NT*TAU;d=V((math.sin(t),-math.cos(t)));best=.05
        for k in range(len(h)):
            a,b=h[k],h[(k+1)%len(h)];e=b-a;den=d.x*e.y-d.y*e.x
            if abs(den)<1e-9: continue
            r=(a.x*e.y-a.y*e.x)/den;u=(a.x*d.y-a.y*d.x)/den
            if r>0 and -1e-6<=u<=1+1e-6: best=max(best,r)
        R_.append(best)
    return R_
CY=.005;NT=360
# ===== ท่อนล่าง: จีวรและสบง
bodyL=[PC[i] for i in used if dom[i].split('_')[0] in('thigh','calf','pelvis','spine')]
zs=[.14+.93*i/93 for i in range(94)];tab=[]
for z in zs: tab.append(hullr([p for p in bodyL if abs(p.z-z)<.022],CY,NT))
tab=np.array(tab)
for i in range(len(zs)-2,-1,-1): tab[i]=np.maximum(tab[i],tab[i+1]*(.9942 if zs[i]<.85 else .9))
ker=np.exp(-.5*(np.arange(-9,10)/4.)**2);ker/=ker.sum()
tab=np.apply_along_axis(lambda c:np.convolve(np.pad(c,9,'edge'),ker,'valid'),0,tab);kt=np.exp(-.5*(np.arange(-24,25)/9.)**2);kt/=kt.sum();tab=np.apply_along_axis(lambda c:np.convolve(np.pad(c,24,'wrap'),kt,'valid'),1,tab)
def rad(t,z):
    a=(t%1)*NT;i=int(a)%NT;fa=a-int(a);b=max(0,min(len(zs)-1.001,(z-.14)/.01));j=int(b);fb=b-j;g=lambda jj:tab[jj][i]*(1-fa)+tab[jj][(i+1)%NT]*fa
    return g(j)*(1-fb)+g(j+1)*fb
def crease(x): # สันผ้าคม ไหล่ผ้ามน
    return abs(math.sin(math.pi*x))**1.35
def skirt(off,z0,z1,seed,edge):
    def f(u,v):
        z=z1+(z0-z1)*v;t=u;th=(t+.5)%1-.5;r=rad(t,z)+off
        lo=ss(.15,1,v);d=0
        # รอยทบซ้อนด้านหน้า: ขอบผ้าทับลงมาตรง ๆ แล้วเรียบออกไป
        q=th-edge-.006*math.sin(v*3+seed);d+=.0095*(ss(-.0035,.0035,q))*(1-ss(.0,.33,q)) if q>-.05 else 0
        for k,(c,w,am) in enumerate(((.035,.02,.006),(.085,.026,.0065),(.15,.032,.005),(-.03,.018,.0035),(-.09,.03,.004))):
            x=(th-edge-c-.018*(v-.3)*(k-1.5)*.5-.006*nz(v*3,k*7+seed,0))/w;d+=1.45*am*math.exp(-x*x*1.2)*(1-.35*x)*ss(.0+.06*k,.5+.05*k,v)*(.75+.5*nz(v*2.2,k*3.1,seed))
        for k in range(9):
            c=.2+k*.075+.02*nz(k*5.3,seed,1);x=((t-c-.03*(v-.5)*nz(k*2.7,seed,4)*2+.5)%1-.5)/(.018+.012*abs(nz(k,seed,8)));d+=(.0065+.006*nz(k*1.9,seed,3))*math.exp(-x*x)*ss(.05,.75,v)
        d+=.0025*nz(t*14,v*2.2,seed)*lo
        # รอยรั้งเฉียงจากเอว
        d+=.0036*crease(t*15+v*2.6+.4*nz(t*6,v*4,seed+3))*(1-ss(.05,.42,v))*(.6+.6*nz(t*8,v*5,seed+9))
        hem=.0022*ss(.955,.965,v)-.0012*math.exp(-((v-.957)/.004)**2);seam=-.0009*(math.exp(-((v-.5)/.0035)**2)+math.exp(-(((th-.24)/.0016)**2))+math.exp(-(((th+.27)/.0016)**2)))
        r+=d+hem+seam;zz=z-.006*math.sin(th*9+seed)*v*v
        if v>.999: r-=.004
        return V((math.sin(t*TAU)*r,CY-math.cos(t*TAU)*r,zz))
    return f
LOW,LIN=.355,.2
rb=grid('low',skirt(.017,LOW,1.055,2.,.055),420,300,True,'cb5a07');recalc(rb)
sab=grid('sab',skirt(.004,LIN,.52,7.,-.02),300,130,True,'ad4705');recalc(sab)
# ===== ท่อนบน
nk=J['neck_01'];ar=J['upperarm_r'];al=J['upperarm_l'];el=J['lowerarm_l'];ax=(el-al).normalized();AL=(el-al).length
pa=lambda p:(p-al).dot(ax)/AL
bm=bmesh.new();vm={i:bm.verts.new(PC[i]) for i in used};[bm.faces.new([vm[i] for i in f]) for f in F];bm.normal_update()
def drop(i):
    d=dom[i];h=d.split('_')[0];p=PC[i]
    return h in('head','hand','index','middle','ring','pinky','thumb','foot','ball','lowerarm','calf') or (d=='upperarm_r' and p.z<ar.z-.06) or (d=='upperarm_l' and pa(p)>.70) or p.z<.8 or (d=='neck_01' and p.z>nk.z+.05)
bmesh.ops.delete(bm,geom=[vm[i] for i in used if drop(i)],context='VERTS');bmesh.ops.holes_fill(bm,edges=[e for e in bm.edges if e.is_boundary],sides=0);bm.normal_update()
for v in bm.verts: v.co+=v.normal*(.0135+.010*ss(.0,.5,pa(v.co))*.35*(1 if v.co.x>.12 else 0))
me=bpy.data.meshes.new('u');bm.to_mesh(me);bm.free();up=bpy.data.objects.new('up',me);sc.collection.objects.link(up)
def bake_mod(o):
    n=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));o.modifiers.clear();o.data=n
m=up.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=.0062;m=up.modifiers.new('s','SMOOTH');m.factor=.6;m.iterations=60;bake_mod(up)
bb=BVHTree.FromObject(colb,bpy.context.evaluated_depsgraph_get())
bm=bmesh.new();bm.from_mesh(up.data)
for v in bm.verts:
    h=bb.find_nearest(v.co);w=v.co-h[0];s_=1 if w.dot(h[1])>0 else -1;dd=w.length*s_
    if dd<.0095: v.co=h[0]+h[1]*.0095
A=V((nk.x+.068,0,nk.z+.012));B=V((ar.x+.012,0,ar.z-.165));sl=(A.z-B.z)/(A.x-B.x);line=lambda x:B.z+(x-B.x)*sl;pnl=V((-sl,0,1)).normalized()
bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=B,plane_no=pnl,clear_outer=True)
bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=V((0,0,1.03)),plane_no=V((0,0,1)),clear_inner=True)
near=lambda p:dom[kd.find(p)[1]]
bmesh.ops.delete(bm,geom=[v for v in bm.verts if pa(v.co)>.43 and near(v.co).endswith('arm_l') and v.co.x>al.x-.03],context='VERTS')
def biggest(bm):
    seen=set();best=[]
    for v in bm.verts:
        if v in seen: continue
        st=[v];seen.add(v);isl=[]
        while st:
            x=st.pop();isl.append(x)
            for e in x.link_edges:
                y=e.other_vert(x)
                if y not in seen: seen.add(y);st.append(y)
        if len(isl)>len(best): best=isl
    b_=set(best);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v not in b_],context='VERTS')
biggest(bm)
bs=[v for v in bm.verts if v.is_boundary and pa(v.co)>.45 and v.co.x>al.x-.05 and abs(line(v.co.x)-v.co.z)>.02]
for _ in range(25): bmesh.ops.smooth_vert(bm,verts=bs,factor=.5,use_axis_x=1,use_axis_y=1,use_axis_z=1)
bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.normal_update()
PS=V((.150,0,1.415))
for v in bm.verts:
    p=v.co;n=v.normal;dx,dz=p.x-PS.x,p.z-PS.z;r=math.hypot(dx,dz);ph=math.atan2(-dx,-dz)  # 0=ลงตรง, + = ไปทางขวาของพระ
    s=1 if p.y<0 else -1;side=ss(.55,.9,abs(n.x));u=ph*5.2+.35*nz(r*6,ph*2.,s*3)+(.3 if s<0 else 0)
    k=math.floor(u);a_=.45+.55*abs(nz(k*3.7,s*5.1,.5)*1.9);a_*=.35+.65*ss(-.35,.35,nz(r*5+k*2.3,k*1.7,s*9))+.15
    d=.0085*a_*crease(u)*ss(.03,.16,r)*(1-side);d+=.0032*crease(u*2.3+.7*nz(r*9,ph*3,s))*ss(.05,.2,r)*(1-side)*(.5+nz(p.x*9,p.z*9,s))
    d+=.0055*crease(p.y*15+(p.z-1.3)*3+.6*nz(p.y*8,p.z*7,2))*side*ss(-.1,.3,pa(p) if p.x>.1 else .3)
    if p.x>al.x-.04 and pa(p)>.1: d+=.004*crease(pa(p)*5+.8*nz(p.y*9,p.x*9,1)+p.y*4)*ss(.05,.4,pa(p))
    v.co=p+n*d
for it in range(16):
    hb=[v for v in bm.verts if v.is_boundary and v.co.x>al.x-.05 and v.co.z<al.z-.05 and v.co.z>1.08 and abs(line(v.co.x)-v.co.z)>.02]
    bmesh.ops.smooth_vert(bm,verts=hb,factor=.5,use_axis_x=1,use_axis_y=1,use_axis_z=1)
    for v in hb: v.co+=ax*((.43-pa(v.co))*AL*.35)
hr=set(hb)
for it in range(6):
    ring_=set(e.other_vert(v) for v in hr for e in v.link_edges)-hr;bmesh.ops.smooth_vert(bm,verts=list(ring_),factor=.5,use_axis_x=1,use_axis_y=1,use_axis_z=1)
bm.normal_update()
hems=[v for v in bm.verts if v.is_boundary]
bm.to_mesh(up.data)
# ขอบแขน: หนาและม้วนนิดหนึ่ง
ad={}
for e in bm.edges:
    if e.is_boundary: a,b=e.verts;ad.setdefault(a,[]).append(b);ad.setdefault(b,[]).append(a)
loops=[];vis=set()
for v in ad:
    if v in vis: continue
    l=[v];vis.add(v)
    while 1:
        n=[x for x in ad[l[-1]] if x not in vis]
        if not n: break
        l.append(n[0]);vis.add(n[0])
    loops.append([x.co.copy() for x in l])
bm.free();print('loops',[(len(l),round(sum(p.z for p in l)/len(l),2)) for l in loops])
[setattr(p,'use_smooth',True) for p in up.data.polygons];tint(up,'cb5a07')
UB=BVHTree.FromObject(up,bpy.context.evaluated_depsgraph_get())
def resample(l,n):
    P=[V(p) for p in l]
    for _ in range(4): P=[(P[i-1]+P[i]*2+P[(i+1)%len(P)])/4 for i in range(len(P))]
    L=[0]
    for i in range(len(P)): L.append(L[-1]+(P[(i+1)%len(P)]-P[i]).length)
    o=[];j=0
    for i in range(n):
        t=L[-1]*i/n
        while L[j+1]<t: j+=1
        o.append(P[j].lerp(P[(j+1)%len(P)],(t-L[j])/max(1e-9,L[j+1]-L[j])))
    return o
nl=max(loops,key=lambda l:sum(abs(line(p.x)-p.z)<.012 for p in l));N=420;E=resample(nl,N)
# ===== จีบซ้อนตามแนวเฉียง
dn=V((sl,0,-1)).normalized();sn=UB.find_nearest(E[0]+dn*.02)
def pleat(u,v):
    p=E[int(u*N)%N];w=.062
    if v<.08: q=p;h=UB.find_nearest(q+dn*.004);n=h[1] if h[1].dot(q-V((0,0,q.z)))>0 else -h[1];t=v/.08;return q-dn*(.004*math.sin(t*math.pi/2))+n*(-.004+.0125*t)
    x=(v-.08)/.92;q=p+dn*(w*x);h=UB.find_nearest(q);n=h[1] if h[1].dot(q-V((0,0,q.z)))>0 else -h[1]
    k=x*4+.22*nz(u*9,x*1.5,3)+.1*math.sin(u*31);fr=k%1;o=.0025+.0068*(1-fr)**.8*(1-.55*x)*ss(0,.1,fr)+.0015*nz(u*24,x*4,5)
    return h[0]+n*(o if x<.985 else -.002)
pl_=grid('pleat',pleat,N,72,True,'d06009');m=pl_.modifiers.new('s','SMOOTH');m.factor=.5;m.iterations=5;bake_mod(pl_);tint(pl_,'d06009');recalc(pl_)
# ===== สังฆาฏิ
bmj=bmesh.new();[bmj.from_mesh(o.data) for o in(rb,up,pl_)];AB=BVHTree.FromBMesh(bmj);bmj.free()
def hit(x,z,s):
    for k in range(10):
        h=AB.ray_cast(V((x-k*.01,s,z)),V((0,-s,0)))
        if h[0]: return h
    return None
XC,WD=.128,.098
def prof(x,zf,zb):
    pts=[]
    top=max((AB.ray_cast(V((x,y*.008,2)),V((0,0,-1)))[0] or V((0,0,0))).z for y in range(-9,10))
    for i in range(60): z=zf+(top-.035-zf)*i/59;h=hit(x,z,-1);pts.append(V((x,h[0].y-.006,z)))
    y0=pts[-1].y;b=[]
    for i in range(60): z=zb+(top-.035-zb)*i/59;h=hit(x,z,1);b.append(V((x,h[0].y+.006,z)))
    y1=b[-1].y
    for i in range(1,14): y=y0+(y1-y0)*i/14;h=AB.ray_cast(V((x,y,2)),V((0,0,-1)));pts.append(V((x,y,(h[0].z if h[0] else top)+.006)))
    return pts+b[::-1]
cols=[prof(XC+(j/16-.5)*WD,.80,.83) for j in range(17)];ar_=np.array([[list(p) for p in c] for c in cols])
for _ in range(14):
    q=np.pad(ar_,((1,1),(1,1),(0,0)),'edge');ar_=(q[1:-1,1:-1]*2+q[:-2,1:-1]+q[2:,1:-1]+q[1:-1,:-2]+q[1:-1,2:])/6
tn=np.gradient(ar_,axis=1);wd=np.gradient(ar_,axis=0);nm=np.cross(wd,tn);nm/=np.linalg.norm(nm,axis=2,keepdims=True)+1e-9
c0=ar_[8,30]-np.array([XC,CY,ar_[8,30][2]]);nm*=1 if nm[8,30].dot([0,-1,0])>0 else -1
def smp(A_,u,v):
    a=u*16;b=v*(A_.shape[1]-1);i=min(15,int(a));j=min(A_.shape[1]-2,int(b));fa,fb=a-i,b-j
    return V((A_[i,j]*(1-fa)*(1-fb)+A_[i+1,j]*fa*(1-fb)+A_[i,j+1]*(1-fa)*fb+A_[i+1,j+1]*fa*fb).tolist())
def sang(u,v):  # u=ตามกว้าง (0..1 พับปิดข้าง) v=ตามยาว
    th=.017
    if u<.1: x=0;o=th*(u/.1)
    elif u>.9: x=1;o=th*((1-u)/.1)
    else:
        x=(u-.1)/.8;o=th-.002*math.exp(-((x-.33)/.012)**2)-.002*math.exp(-((x-.68)/.012)**2)+.0025*ss(.33,.36,x)-.002*ss(.68,.71,x)+.002*nz(x*3,v*9,2)-.004*(math.exp(-(x/.04)**2)+math.exp(-((1-x)/.04)**2))
    e=ss(0,.004,v)*(1-ss(.996,1,v));return smp(ar_,x,v)+smp(nm,x,v)*(o*e)
sg=grid('sangha',sang,100,520,False,'bf5005');recalc(sg)
# ===== ผ้ารัดอก
bmj=bmesh.new();[bmj.from_mesh(o.data) for o in(rb,up,pl_,sg)];AP=[v.co.copy() for v in bmj.verts];bmj.free()
z0,z1=1.018,1.112;tb=[]
for i in range(12): z=z0+(z1-z0)*i/11;tb.append(hullr([p for p in AP if abs(p.z-z)<.006 and abs(p.x)<.215],CY,NT))
tb=np.array(tb);tb=np.apply_along_axis(lambda c:np.convolve(np.pad(c,24,'wrap'),kt,'valid'),1,tb);SC='b0752a'
def sash(u,v):
    a=(u%1)*NT;i=int(a);fa=a-i;b=v*10.999;j=int(b);fb=b-j;j2=min(11,j+1);g=lambda q:tb[q][i%NT]*(1-fa)+tb[q][(i+1)%NT]*fa;r=g(j)*(1-fb)+g(j2)*fb
    k=v*4.2+.55*nz(math.sin(u*TAU)*2.2,math.cos(u*TAU)*2.2,1.5)+.25*nz(math.sin(u*TAU)*5,v*3,4+math.cos(u*TAU)*5)
    r+=.0085+.0048*crease(k)-.0125*(math.exp(-(v/.05)**2)+math.exp(-((1-v)/.05)**2));z=z0+(z1-z0)*v+.004*math.sin(u*TAU*2+1)
    pin=math.exp(-((((u+.5)%1-.5)-.012)/.03)**2);z=(z-1.065)*(1-.38*pin)+1.065;return V((math.sin(u*TAU)*r,CY-math.cos(u*TAU)*r,z))
sh=grid('sash',sash,460,60,True,SC);recalc(sh)
fy=sash(.012,.5);KX=fy.x;KY=fy.y;bmj=bmesh.new();[bmj.from_mesh(o.data) for o in(rb,sh)];SB=BVHTree.FromBMesh(bmj);bmj.free()
def knot(u,v):
    t=u*TAU;f=v*math.pi;x=math.sin(f)*math.cos(t);y=math.sin(f)*math.sin(t);z=-math.cos(f);w=1+.10*crease(z*2.2+x*1.1+.3)-.05;return V((KX+x*.036*w,KY-.004-y*.022*w,1.064+z*.03*w+.006*x))
kn=grid('knot',knot,90,60,True,SC);recalc(kn)
def tail(x0,w,L,sw,lift,seed):
    def f(u,v):
        z=1.055-L*v;c=x0+sw*v;ww=w*(.45+.55*ss(0,.3,v));x=c+(u-.5)*ww
        h=SB.ray_cast(V((c,-1,z)),V((0,1,0)));y=(h[0].y if h[0] else KY);fo=.006*crease(u*3+.3*nz(v*3,seed,0)+.15)*(1-.3*v)
        return V((x,y-lift-fo-.004*math.sin(u*math.pi)-.012*(1-ss(0,.22,v)),z+.003*math.sin(u*9)))
    o=grid('tail',f,60,150,False,SC);m=o.modifiers.new('s','SOLIDIFY');m.thickness=.0035;bake_mod(o);tint(o,SC);recalc(o);return o
t1=tail(KX+.012,.066,.27,.012,.006,1);t2=tail(KX-.012,.060,.20,-.016,.0125,5)
def solid(o,t):
    m=o.modifiers.new('s','SOLIDIFY');m.thickness=t;m.offset=-1;bake_mod(o);[setattr(p,'use_smooth',True) for p in o.data.polygons]
solid(up,.0035);tint(up,'cb5a07')
cloth=[rb,sab,up,pl_,sg,sh,kn,t1,t2]
print('high',{o.name:len(o.data.vertices) for o in cloth})
exec(open('/home/claude/real/finish.py').read())
