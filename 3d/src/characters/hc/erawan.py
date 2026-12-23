# ช้างเอราวัณ 3 เศียร: python3 erawan.py [quick]
exec(open('/home/claude/real/hc/er_shape.py').read())
sys.path.insert(0,'/home/claude/real/hc');import er_tex;er_tex.goldtex(O);er_tex.clothtex(O)
from er_tex import S01,l2s,s2l
lin=lambda h:[float(s2l(np.array(int(h[i:i+2],16)/255))) for i in(0,2,4)]
hh=head();hh0=BVHTree.FromObject(hh,bpy.context.evaluated_depsgraph_get());print('head',time.time()-T0)
# ---------- รอยย่นขนาดกลาง ----------
TS=np.array(spine(TR,400));TL=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(TS[:,:3],axis=0),axis=1))]);TT=TL[-1]
def co(o): a=np.empty(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',a);return a.reshape(-1,3).astype(float)
def nn(o): a=np.empty(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('normal',a);return a.reshape(-1,3).astype(float)
def put(o,a): o.data.vertices.foreach_set('co',a.astype(np.float32).ravel());o.data.update()
from scipy.spatial import cKDTree
TK=cKDTree(TS[:,:3])
def trunk(P):    # คืน (ระยะตามงวง, อยู่บนงวงแค่ไหน)
    d,i=TK.query(P);r=TS[i,3];on=1-S01(1.10,1.38,d/r);return TL[i],on*S01(.42,.62,TL[i])
def snz(P,f,sd,oc=3):
    r=0;a=1;rr=np.random.default_rng(sd)
    for i in range(oc):
        for j in range(4): k=rr.normal(0,1,3);k=k/np.linalg.norm(k)*f*TAU;r=r+a*np.sin(P@k+rr.uniform(0,6.28))
        f*=2.05;a*=.55
    return r/3.2
P=co(hh);N=nn(hh);s,on=trunk(P);f=1-S01(0,.9,N[:,1])       # ด้านหน้างวงลึกกว่าด้านหลัง
ph=s/(.074-.030*np.clip(s/TT,0,1))+.32*snz(P,1.7,3,2)+.9*np.abs(P[:,0])*0;ring=np.abs(np.sin(np.pi*ph))**.55-1
d=.0095*ring*on*(.45+.55*f)*(1-.4*s/TT)
EY=np.array([[.292,-2.140,2.560],[-.292,-2.140,2.560]]);re=np.min([np.linalg.norm((P-e)*np.array([.6,1,1]),axis=1) for e in EY],0);d+=.0045*np.sin(re*TAU/.030)*S01(.045,.065,re)*(1-S01(.10,.17,re))*(np.abs(P[:,0])>.18)
d+=.0030*snz(P,2.2,5,3)*(1-on)*(np.abs(P[:,0])<.36);put(hh,P+N*d[:,None])
bh=body();P=co(bh);N=nn(bh);x,y,z=P.T;leg=1-S01(1.05,1.55,z);lx=np.abs(x)
d=.010*snz(P*np.array([1,1,.45]),1.1,8,3)*(1-leg);q=P@np.array([0,.93,.37]);d+=-.0075*(1-np.abs(np.sin(np.pi*(q/.105+.6*snz(P,.8,9,2)))))**3*S01(.35,.8,np.abs(N[:,0]))*(1-leg)*np.clip(.55+.6*snz(P,.7,10,2),0,1)
for z0,wd,fr in((.36,.13,.050),(.98,.20,.066),(.72,.12,.060)): d+=-.0065*np.abs(np.cos(np.pi*(z/fr+.35*snz(P,2.0,11,2))))**5*np.exp(-((z-z0)/wd)**2)
ck=S01(1.45,1.7,y)*(z<2.4);put(bh,P+N*d[:,None]);P=co(bh);P[:,2]=np.maximum(P[:,2],0);put(bh,P);print('body',time.time()-T0,len(P))
dg=bpy.context.evaluated_depsgraph_get();hb=BVHTree.FromObject(hh,dg);bb=BVHTree.FromObject(bh,dg)
def low(o,n,name,keep=None):
    l=o.copy();l.data=o.data.copy();l.name=name;sc.collection.objects.link(l);nt=sum(len(p.vertices)-2 for p in l.data.polygons);l.modifiers.new('t','TRIANGULATE');m=l.modifiers.new('d','DECIMATE');m.ratio=min(1,n/nt);ap(l)
    if keep:
        bm=bmesh.new();bm.from_mesh(l.data)
        for co_,no_ in(keep.planes if hasattr(keep,'planes') else ()):      # ตัดขอบคอให้เรียบ
            g=[f for f in bm.faces if (f.calc_center_median()-co_).length<.70 and abs((f.calc_center_median()-co_).dot(no_))<.25];ee={e for f in g for e in f.edges};vv={v for f in g for v in f.verts};bmesh.ops.bisect_plane(bm,geom=g+list(ee)+list(vv),plane_co=co_,plane_no=no_,dist=1e-5)
        bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>3])
        bmesh.ops.delete(bm,geom=[f for f in bm.faces if not keep(f.calc_center_median())],context='FACES');bm.to_mesh(l.data);bm.free()
    for p in l.data.polygons: p.use_smooth=True
    return l
TMI=[TM(i) for i in range(3)];TMV=[m.inverted() for m in TMI]
dcut=lambda p:(p-CUTP).dot(CUTN)
keeph=lambda p:dcut(p)>-.032 or p.y<-1.9 or abs(p.x)>.405
def keepb(p):
    if -.47<p.y<.85 and p.z>1.95: return False      # ใต้ผ้าปกหลัง มองไม่เห็น
    for i in range(3):
        q=TMV[i]@p
        if dcut(q)>.03 and (q-CUTP-CUTN*dcut(q)).length<.62: return False
    return True
keeph.planes=[(CUTP-CUTN*.032,CUTN)];keepb.planes=[(TMI[i]@(CUTP+CUTN*.03),(TMI[i].to_3x3()@CUTN).normalized()) for i in range(3)]
if QK: lh=low(hh,4700,'lh',keeph);lb=low(bh,8150,'lb',keepb)
else: lh=low(hh,4700,'lh',keeph);lb=low(bh,8150,'lb',keepb)
def loose(o,n=60):      # ลบเศษผิวที่หลุดเป็นเกาะเล็ก
    bm=bmesh.new();bm.from_mesh(o.data);seen=set();rm=[]
    for f in bm.faces:
        if f in seen: continue
        st=[f];C=[];seen.add(f)
        while st:
            q=st.pop();C.append(q)
            for e in q.edges:
                for g in e.link_faces:
                    if g not in seen: seen.add(g);st.append(g)
        if len(C)<n: rm+=C;print('loose',len(C),C[0].calc_center_median())
    bmesh.ops.delete(bm,geom=rm,context='FACES');bm.to_mesh(o.data);bm.free()
loose(lh);loose(lb)
tri=lambda o:sum(len(p.vertices)-2 for p in o.data.polygons)
print('low',tri(lh),tri(lb),time.time()-T0)
# ---------- ชิ้นส่วนแข็ง ----------
class Bag:
    def __init__(s): s.v=[];s.f=[];s.u=[];s.b=[]
    def add(s,t,bone,m=None):
        b=len(s.v);s.v+=[(m@V(v) if m else V(v)) for v in t[0]];s.f+=[[i+b for i in f] for f in t[1]];s.u+=t[2];s.b+=[bone]*len(t[0]) if not isinstance(bone,list) else bone
gold=Bag();misc=Bag()
def frame(d):
    d=V(d).normalized();a=V((0,0,1)) if abs(d.z)<.9 else V((0,1,0));e1=d.cross(a).normalized();return d,e1,d.cross(e1)
def tube(P,R,uv,k=8,closed=False,cap=False):
    n=len(P);vs=[];us=[];fs=[];e1=None
    for i in range(n):
        a,b=P[(i-1)%n if closed else max(0,i-1)],P[(i+1)%n if closed else min(n-1,i+1)];t=(V(b)-V(a)).normalized()
        if e1 is None: _,e1,_2=frame(t)
        e1=(e1-t*e1.dot(t)).normalized();e2=t.cross(e1);r=R[i] if hasattr(R,'__len__') else R
        for q in range(k+1): an=q/k*TAU;vs.append(V(P[i])+e1*math.cos(an)*r+e2*math.sin(an)*r);us.append(uv(q/k,i/(n-1)))
    for i in range(n if closed else n-1):
        for q in range(k): a=i*(k+1)+q;b=((i+1)%n)*(k+1)+q;fs.append([a,a+1,b+1,b])
    return vs,fs,us
def lathe(prof,m,k=14,ur=1):   # prof: (r,z,v)
    vs=[];us=[];fs=[];n=len(prof)
    for i,(r,z_,v) in enumerate(prof):
        for q in range(k+1): an=q/k*TAU;vs.append(m@V((math.cos(an)*r,math.sin(an)*r,z_)));us.append((q/k*ur,v))
    for i in range(n-1):
        for q in range(k): a=i*(k+1)+q;b=a+k+1;fs.append([a,a+1,b+1,b])
    return vs,fs,us
def leafp(m,L,W,v0,v1,th=.012,u0=.0,bend=.0):   # กลีบกระจังนูน ใช้ลาย 1 กลีบ
    vs=[];us=[];R=[(0,.80),(.35,1.),(.70,.62),(1,.02)]
    for t,w in R:
        for q in(-1,0,1): vs.append(m@V((q*W*w*.5,(-th if q==0 else 0)-bend*t*t,L*t)));us.append((u0+.05+q*.045*w,v0+(v1-v0)*t*.96+.004))
    fs=[]
    for i in range(3):
        for q in range(2): a=i*3+q;fs.append([a,a+1,a+4,a+3])
    return vs,fs,us
def nugget(c,n,r,h,uvc,k=6):   # เม็ดนูนติดผิว
    n,e1,e2=frame(n);vs=[V(c)+n*h];us=[uvc]
    for q in range(k): an=q/k*TAU;vs.append(V(c)+(e1*math.cos(an)+e2*math.sin(an))*r-n*.003);us.append((uvc[0]+.01*math.cos(an),uvc[1]+.01*math.sin(an)))
    return vs,[[0,1+q,1+(q+1)%k] for q in range(k)],us
PG=(.3,.055);RB_=(.4,.82);DK=(.5,.95)
def bell(c,s,m=None,k=6):   # กระพรวน/พู่ทอง ห้อยลง
    return lathe([(.012*s,.0,.05),(.014*s,-.026*s,.11),(.042*s,-.058*s,.03),(.050*s,-.092*s,.06),(.026*s,-.128*s,.02),(.003*s,-.150*s,.05)],M.Translation(V(c)),k)
def bandring(c,ax,bv,prof,NU,off,rmax,bone,m=None,ur=2,inv=False,lift=None):   # สายรัดแนบผิว prof=(w,h,v)
    ax=V(ax).normalized();e1=V((1,0,0));e1=(e1-ax*e1.dot(ax)).normalized();e2=ax.cross(e1);vs=[];us=[];fs=[];n=len(prof);out=[]
    wm=max(abs(q[0]) for q in prof)*.8;RS=np.full((NU,3),np.nan)
    for i in range(NU):
        an=i/NU*TAU;d=e1*math.cos(an)+e2*math.sin(an)
        for k_,w in enumerate((-1,0,1)):
            p=V(c)+ax*(w*wm);h=bv.ray_cast(p,d,rmax)
            if h[0]: RS[i,k_]=(h[0]-p).length
    RS=np.where(np.isnan(RS),np.nanmedian(RS),RS)
    for i in range(NU+1):
        an=i/NU*TAU;d=e1*math.cos(an)+e2*math.sin(an);rs=RS[i%NU]
        for w,h_,v in prof:
            t=max(-1,min(1,w/wm));r=rs[1]+(rs[2]-rs[1])*max(0,t)+(rs[0]-rs[1])*max(0,-t);vs.append(V(c)+ax*w+d*float(r+off+h_));us.append((i/NU*ur,v))
        out.append((V(c)+d*float(rs[1]+off),d))
    for i in range(NU):
        for j in range(n-1): a=i*n+j;fs.append([a,a+n,a+n+1,a+1])
    return (vs,fs,us),out
# งา
TK_=[(.198,-2.325,2.10,.066),(.236,-2.47,1.86,.066),(.285,-2.70,1.665,.060),(.330,-2.98,1.575,.050),(.335,-3.24,1.62,.037),(.300,-3.45,1.76,.021),(.275,-3.53,1.85,.004)]
for i in range(3):
    n_=INST[i][0];m=TMI[i];sc_=INST[i][3]
    for s in(1,-1):
        Q=spine(TK_,11);misc.add(tube([V((s*p[0],p[1],p[2])) for p in Q],[p[3] for p in Q],lambda u,v:(.02+.96*u*0+.1,.02+.46*v),8),'head_'+n_,m)
        for t0,t1 in((.21,.27),(.50,.54)):
            a=[Q[0]*0+np.array(spine(TK_,101)[int(100*t)]) for t in(t0,(t0+t1)/2,t1)];gold.add(tube([V((s*p[0],p[1],p[2])) for p in(a[0],a[0],a[1],a[2],a[2])] and [V((s*a[0][0],a[0][1],a[0][2])),V((s*(a[0][0]*.9+a[1][0]*.1),a[0][1]*.9+a[1][1]*.1,a[0][2]*.9+a[1][2]*.1)),V((s*a[1][0],a[1][1],a[1][2])),V((s*(a[2][0]*.9+a[1][0]*.1),a[2][1]*.9+a[1][1]*.1,a[2][2]*.9+a[1][2]*.1)),V((s*a[2][0],a[2][1],a[2][2]))],[a[0][3]*.98,a[0][3]+.013,a[1][3]+.016,a[2][3]+.013,a[2][3]*.98],lambda u,v:(u,.14+.22*v),8),'head_'+n_,m)
        # ตา: ลูกตาโผล่จากเปลือก
        h=hb.ray_cast(V((s*.60,-2.150,2.556)),V((-s,0,0)));e=h[0];nr=V((s*.90,-.42,.04)).normalized();_,e1,e2=frame(nr);e2=V((0,0,1))-nr*nr.z;e2.normalize();e1=nr.cross(e2);vs=[];us=[];K_=12;R_=6
        if i==0 and s==1: print('eye',e)
        for a in range(R_+1):
            th=a/R_*1.45
            for q in range(K_): an=q/K_*TAU;vs.append(e-nr*.017+nr*math.cos(th)*.033+(e1*math.cos(an)*1.25+e2*math.sin(an)*.90)*math.sin(th)*.039);us.append((.75+.22*math.cos(an)*th/1.45,.75+.22*math.sin(an)*th/1.45))
        misc.add((vs,[[a*K_+q,a*K_+(q+1)%K_,(a+1)*K_+(q+1)%K_,(a+1)*K_+q] for a in range(R_) for q in range(K_)],us),'head_'+n_,m)
        # เปลือกตาบนและขนตา
        L=[e-nr*.012+e1*(t*.054)+e2*(.034*(1-t*t)-.004)+nr*(.022*(1-t*t)+.004) for t in np.linspace(-1,1,7)];misc.add(tube(L,[.003,.009,.012,.013,.012,.009,.003],lambda u,v:(.30,.60),5),'head_'+n_,m)
        L=[e-nr*.012+e1*(t*.052)-e2*(.031*(1-t*t)-.002)+nr*(.017*(1-t*t)+.002) for t in np.linspace(-1,1,6)];misc.add(tube(L,[.002,.007,.009,.009,.007,.002],lambda u,v:(.30,.60),4),'head_'+n_,m)
        for t in(-.75,-.45,-.15,.15,.45,.75): p=e-nr*.012+e1*(t*.050)+e2*(.032*(1-t*t)-.008)+nr*(.029*(1-t*t)+.008);dn=(nr*1.0-e2*.55+e1*t*.5+V((0,-.25,0))).normalized();a_=e1;misc.add(([p-a_*.0028,p+a_*.0028,p+dn*.034-e2*.0],[[0,1,2]],[(.45,.60)]*3),'head_'+n_,m);
    # รัดเกล้า/มงกุฎ
    top=[hb.ray_cast(V((.17*math.cos(a),-1.925+.17*math.sin(a),4)),V((0,0,-1)))[0].z for a in np.linspace(0,TAU,24)];z0=min(top);zz=max(top);MC=M.Translation((0,-1.925,zz-.03))@M.Rotation(math.radians(7),4,'X')
    k=20;vs=[];us=[]
    for a in range(k+1):
        an=a/k*TAU;c_,s_=math.cos(an),math.sin(an)
        for r,dz,v in((.215,-.004,.145),(.222,.012,.18),(.214,.035,.30),(.200,.050,.35)):
            hz=hb.ray_cast(V((r*c_,-1.925+r*s_,4)),V((0,0,-1)))[0].z;tz=zz-.035-.12*(r*s_)*0;w={-.004:1,.012:.9,.035:.45,.050:0}[dz];vs.append(V((r*c_,-1.925+r*s_,hz*w+(zz+.005)*(1-w)+dz)));us.append((a/k*2,v))
    fs=[[a*4+j,(a+1)*4+j,(a+1)*4+j+1,a*4+j+1] for a in range(k) for j in range(3)];gold.add((vs,fs,us),'head_'+n_,m)
    pr=[(.200,.030,.05),(.178,.045,.95),(.172,.050,.16),(.178,.085,.34),(.158,.092,.95),(.146,.098,.02),(.128,.120,.95),(.120,.126,.40),(.106,.180,.56),(.112,.186,.02),(.090,.204,.95),(.082,.210,.57),(.070,.255,.72),(.076,.262,.02),(.054,.280,.95),(.050,.286,.03),(.058,.312,.07),(.036,.340,.02),(.040,.352,.08),(.026,.376,.03),(.029,.388,.08),(.016,.420,.03),(.010,.470,.06),(.003,.560,.10)]
    pr=[(r,z_*1.18,v) for r,z_,v in pr];gold.add(lathe(pr,MC,12,1),'head_'+n_,m)
    for r,zz_,L,W,nq,ph_ in((.176,.105,.105,.072,14,0),(.122,.215,.078,.058,10,.5)):
        for a in range(nq): an=(a+ph_)/nq*TAU;gold.add(leafp(MC@M.Rotation(an,4,'Z')@M.Translation((0,-r,zz_-.015))@M.Rotation(math.radians(14),4,'X'),L*(1.35 if a==0 and ph_==0 else 1),W,.39,.56,u0=.0),'head_'+n_,m)
    # ตาข่ายคลุมกระพอง
    C=V((0,-1.90,2.66));NR=7
    def hit(ph_,th_):     # ph ซ้ายขวา th เงยจากแนวราบ
        dd=V((math.sin(ph_)*math.cos(th_),-math.cos(ph_)*math.cos(th_),math.sin(th_)));h=hh0.ray_cast(C+dd*1.2,-dd);return (h[0],h[1]) if h[0] else (C+dd*.4,dd)
    nd={}
    def end(ph_): a=abs(ph_)/1.25;return .16+.50*a**1.2-.20*max(0,1-a*3.2)   # ชายตาข่าย แหลมกลางหน้าผาก
    NC=8
    for j in range(NR):
        for i_ in range(-NC//2,NC//2+1):
            f_=i_+(.5 if j%2 else 0)
            if abs(f_)>NC/2: continue
            ph_=f_/(NC/2)*1.22;t=j/(NR-1);th_=1.16+(end(ph_)-1.16)*t;p,nr=hit(ph_*(.62+.38*t),th_);nd[j,f_]=(p+nr*.009,nr)
    def strand(a,b,w=.0062):
        p0,n0=a;p1,n1=b;q=(p0+p1)/2;h=hh0.find_nearest(q);pm=h[0]+h[1]*.009;return tube([p0,pm,p1] if (p0-p1).length>.105 else [p0,p1],w,lambda u,v:(.2+u*.1,.03+.05*v),3)
    for (j,f_),a in nd.items():
        for g_ in(f_-.5,f_+.5):
            if (j+1,g_) in nd: gold.add(strand(a,nd[j+1,g_]),'head_'+n_,m)
        if j>0: gold.add(nugget(a[0]-a[1]*.004,a[1],.0175,.017,RB_ if (j%2==0 and int(f_)%2==0) else PG,5),'head_'+n_,m)
    lastr=sorted([k_ for k_ in nd if k_[0]==NR-1],key=lambda q:q[1])
    B_=[nd[k_] for k_ in lastr];
    for a,b in zip(B_[:-1],B_[1:]): gold.add(strand(a,b,.011),'head_'+n_,m)
    for a in B_:                       # พู่ห้อยชายตาข่าย
        p,nr=a;dn=(V((0,0,-1))+nr*nr.z).normalized();q=[p,p+dn*.028+nr*.006,p+dn*.055+nr*.010,p+dn*.085+nr*.006];gold.add(tube(q,[.005,.015,.017,.002],lambda u,v:(.2+u*.1,.02+.08*v),5),'head_'+n_,m)
    p,nr=hit(0,.62);p2=p+nr*.012;_,e1,e2=frame(nr);e1=V((1,0,0));e2=nr.cross(e1).normalized()
    for r,k_,h_,uv in((.066,12,.022,PG),(.043,10,.040,RB_)): gold.add(nugget(p2,nr,r,h_,uv,k_),'head_'+n_,m)
    for a in range(12): an=a/12*TAU;d_=e1*math.cos(an)+e2*math.sin(an);gold.add(nugget(p2+d_*.070,nr,.017,.018,PG,5),'head_'+n_,m)
    # ปลอกคอทอง + สายสร้อยระย้า
    c_=CUTP+CUTN*(-.005);pf=[(-.062,-.012,.02),(-.060,.014,.06),(-.050,.020,.15),(.050,.020,.35),(.060,.014,.06),(.062,-.012,.02)]
    r_,rg_=bandring(c_,CUTN,hh0,pf,26,.012,.9,None,ur=3);gold.add(r_,'neck_'+n_,m)
    dn_=(V((0,0,-1))-CUTN*V((0,0,-1)).dot(CUTN)).normalized();lo=[g for g in rg_[:-1] if g[1].dot(dn_)>.05];lo.sort(key=lambda g:math.atan2(g[1].x,g[1].dot(dn_)))
    pts=[]
    for a,b in zip(lo[:-1:2],lo[2::2]):
        for t in np.linspace(0,1,4)[:-1]:
            q=a[0].lerp(b[0],t);d_=a[1].lerp(b[1],t).normalized();pts.append(q+d_*.012+dn_*(.075*math.sin(t*math.pi))+CUTN*-.01)
    pts.append(b[0]+b[1]*.012);gold.add(tube(pts,.012,lambda u,v:(u*.2,.03+.05*((v*40)%1)),5),'neck_'+n_,m)
    for a in lo[::2]:
        q=m@(a[0]+a[1]*.022);gold.add(bell(q,.78,k=6),'neck_'+n_)
print('gold heads',sum(len(f)-2 for f in gold.f),time.time()-T0)
# ---------- ผ้าปกหลัง ----------
cl=Bag();NYC,NXC=16,15;Y0,Y1=-.60,.98;WH=1.72;FRH=.13;AX=2.02
def sect(yv):    # หน้าตัดครึ่งซ้ายจากกลางหลังลงชาย
    pts=[]
    for a in np.linspace(0,math.pi/2,26):
        d_=V((math.sin(a),0,math.cos(a)));h=bb.ray_cast(V((0,yv,AX))+d_*1.6,-d_);p=h[0] if h[0] else V((0,yv,AX))+d_*.7;pts.append(V((p.x,yv,p.z))+d_*.030)
    x_=max(p.x for p in pts);xe=pts[-1].x
    for z_ in np.linspace(AX-.06,.9,20): t=AX-z_;h=bb.ray_cast(V((1.6,yv,z_)),V((-1,0,0)));xb=h[0].x if h[0] else 0;xe=max(xe-.006,xb+.03) if t>.10 else max(xe,xb+.03);pts.append(V((xe,yv,z_)))
    return pts
secs=[]
ys=np.linspace(Y0,Y1,NYC)
for yv in ys:
    p=sect(float(yv));L=[0]
    for a,b in zip(p[:-1],p[1:]): L.append(L[-1]+(b-a).length)
    o_=[]
    for u in np.linspace(0,1,NXC):
        w=u*WH;j=min(len(L)-2,int(np.searchsorted(L,w)-1) if w>0 else 0);t=(w-L[j])/max(1e-6,L[j+1]-L[j]);q=p[j].lerp(p[j+1],t);fold=ss(.62,1,u)*.020*math.sin(yv*13.5+.5);q.x+=fold+ss(.5,1,u)*.012;o_.append(q)
    secs.append(o_)
for s in(1,-1):
    vs=[];us=[];fs=[]
    for a,yv in enumerate(ys):
        for j,q in enumerate(secs[a]): vs.append(V((s*q.x,q.y,q.z)));us.append((.002+.996*j/(NXC-1),a/(NYC-1)))
    for a in range(NYC-1):
        for j in range(NXC-1): f_=[a*NXC+j,a*NXC+j+1,(a+1)*NXC+j+1,(a+1)*NXC+j];fs.append(f_ if s<0 else f_[::-1])
    cl.add((vs,fs,us),'x')
    # พู่ปลายครุย และขอบทองนูน
    ed=[V((s*secs[a][-1].x,secs[a][-1].y,secs[a][-1].z)) for a in range(NYC)]
    for t in np.linspace(0,1,19):
        q=t*(NYC-1);j=min(NYC-2,int(q));p=ed[j].lerp(ed[j+1],q-j);gold.add(lathe([(.007,.0,.05),(.030,-.044,.03),(.033,-.066,.06),(.002,-.108,.05)],M.Translation(p+V((0,0,.012))),4),'body')
for a in(0,-1):
    q=secs[a];full=[V((-p.x,p.y,p.z)) for p in q[::-1]]+[V(p) for p in q[1:]];gold.add(tube(full,.017,lambda u,v:(u*.2,.03+.05*((v*31)%1)),5),'body')
for s in(1,-1): gold.add(tube([V((s*q[int(NXC*.925)].x+s*.006,q[0].y,q[int(NXC*.925)].z)) for q in secs],.013,lambda u,v:(u*.2,.05),4),'body')
# ---------- สายรัดอก สายโยงหาง ----------
def onbody(p,c,off=.02):
    d_=(V(p)-V(c)).normalized();h=bb.ray_cast(V(c)+d_*2.2,-d_);q=h[0] if h[0] else V(p);return q+d_*off,d_
def strap(Q,n,off,r,bells=0,bs=1,uvv=(.14,.36),w=.05,NC_=V((0,0,2.05))):
    S=[V(q) for q in Q];pp=spine([tuple(q) for q in Q],n);vs=[];us=[];fs=[];pt=[]
    for q in pp: c=V((0,max(-.9,min(1.1,float(q[1]))),2.02));pt.append(onbody(V(q[:3]),c,off))
    for _ in range(2): pt=[pt[0]]+[((pt[i-1][0]+pt[i][0]*2+pt[i+1][0])/4+pt[i][1]*.003,pt[i][1]) for i in range(1,n-1)]+[pt[-1]]
    for i,(p,d_) in enumerate(pt):
        t=(pt[min(n-1,i+1)][0]-pt[max(0,i-1)][0]).normalized();sd=t.cross(d_).normalized()
        for a,h_,v in((-1,-.02,uvv[0]),(-.92,.006,uvv[0]+.02),(.92,.006,uvv[1]-.02),(1,-.02,uvv[1])): vs.append(p+sd*a*w+d_*h_);us.append((i*.11*4.5/ n*n/8,v))
    for i in range(n-1):
        for j in range(3): a=i*4+j;fs.append([a,a+4,a+5,a+1])
    gold.add((vs,fs,us),'body')
    if bells:
        for i in range(1,n-1,bells): gold.add(bell(pt[i][0]+pt[i][1]*.016+V((0,0,-w*.7)),bs,k=6),'body')
strap([(-.70,-.58,1.86),(-.62,-.95,1.72),(-.40,-1.30,1.62),(0,-1.50,1.55),(.40,-1.30,1.62),(.62,-.95,1.72),(.70,-.58,1.86)],27,.038,0,3,1.0)
for s in(1,-1): strap([(s*.52,.97,2.55),(s*.42,1.22,2.40),(s*.22,1.46,2.28),(0,1.70,2.18)],12,.018,0,3,.8,w=.032)
print('straps',time.time()-T0)
# ---------- กำไลเท้า เล็บ ----------
for s in(1,-1):
    for (cx,cy,cz),bn,nl,rf in(((.43,-.905,.46),'root',5,(.222,.240)),((.405,.995,.47),'root',4,(.200,.228))):
        for dz,pf in((0,[(-.040,-.010,.02),(-.038,.014,.06),(-.030,.018,.15),(.030,.018,.35),(.038,.014,.06),(.040,-.010,.02)]),(-.075,[(-.016,-.008,.03),(0,.016,.07),(.016,-.008,.03)])):
            r_,rg_=bandring((s*cx,cy,cz+dz),(0,0,1),bb,pf,18,.004,.42,None,ur=2);gold.add(r_,bn)
        for g in rg_[:-1:2]: gold.add(nugget(g[0]+g[1]*.012+V((0,0,-.020)),g[1],.017,.020,PG,5),bn)
        cy0=-.945 if cy<0 else .94
        for i in range(nl):
            a=(i-(nl-1)/2)*(.52 if nl==5 else .56);d_=V((math.sin(a),-math.cos(a),0));big=1.12-.09*abs(i-(nl-1)/2);h=bb.ray_cast(V((s*cx,cy0,.055))+d_*.6,-d_);p=h[0];t_=V((0,0,1)).cross(d_).normalized();vs=[];us=[];K1,K2=7,4
            for b in range(K2):
                v=b/(K2-1);zz_=-.050+.112*v*big;w_=.052*big*(1-.80*max(0,v-.25)**2*1.78)**.5;h2=bb.ray_cast(V((s*cx,cy0,.055+zz_))+d_*.6,-d_);r0=h2[0] if h2[0] else p
                for q in range(K1): e_=q/(K1-1)*2-1;vs.append(V((r0.x,r0.y,.055+zz_))+t_*(e_*w_)+d_*(.020*(1-e_*e_)**.5*(1-v**4)-.004-(e_*w_)**2*2.4));us.append((.60+.35*q/(K1-1),.03+.42*v))
            misc.add((vs,[[b*K1+q,b*K1+q+1,(b+1)*K1+q+1,(b+1)*K1+q] for b in range(K2-1) for q in range(K1-1)],us),bn)
# พู่หาง
rg=np.random.default_rng(4)
for i in range(16):
    a=i/16*TAU*2.4;p=V((0,1.70,.90-.012*(i%6)));d_=V((math.cos(a)*.10,math.sin(a)*.10,-1)).normalized();L=.30+.10*rg.random();Q=[p+V((math.cos(a),math.sin(a),0))*.012,p+d_*L*.5+V((math.cos(a),math.sin(a),0))*.030,p+d_*L];misc.add(tube(Q,[.008,.012,.001],lambda u,v:(.30+.15*0,.90-.05*v),3),'tail3')
gO=obj('gold',gold.v,gold.f,gold.u);mO=obj('misc',misc.v,misc.f,misc.u);cO=obj('cloth',cl.v,cl.f,cl.u)
bm=bmesh.new();bm.from_mesh(cO.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bm.to_mesh(cO.data);bm.free()
for o in(gO,mO):
    bm=bmesh.new();bm.from_mesh(o.data);lay=bm.verts.layers.int.new('src')
    for i,v in enumerate(bm.verts): v[lay]=i
    bmesh.ops.triangulate(bm,faces=bm.faces);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free()
# แผ่นเปิด (เล็บ สายรัด ปลอกคอ) ต้องหันออกจากตัว: เทียบทิศกับแกนชิ้น — ใช้สองด้านใน game กับ gold, เล็บตรวจแยก
print('tri gold',tri(gO),'misc',tri(mO),'cloth',tri(cO),'head',tri(lh),'body',tri(lb),'sum',tri(gO)+tri(mO)+tri(cO)+3*tri(lh)+tri(lb),time.time()-T0)
exec(open('/home/claude/real/hc/er_fin.py').read())
