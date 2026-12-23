# ชิ้นส่วนของยักษ์: เรียกจาก boss.py ต่อท้าย cast.py (ใช้ตัวแปรของ cast.py ทั้งหมด)
MT=K['metal'];GOA,GOB=MT['A'],MT['B'];IR=K.get('iron','4b494d');MATG={};wind=[];ember=[]
S=-1;eL=[v.co for v in pe.vertices if v.co.x>0];EC=sum(eL,V((0,0,0)))/len(eL);ER=(max(p.x for p in eL)-min(p.x for p in eL))/2;ez=EC.z
def uvmask(f,th=.5):
    from PIL import Image as _I
    a=np.asarray(_I.open(D+'textures/'+f+'.jpg').convert('L'),np.float32)[::-1]/255;n=a.shape[0];o=set()
    for q,t in zip(F,FT):
        for i,ti in zip(q,t):
            u_,v_=uv[ti]
            if a[min(n-1,int(v_*n)),min(n-1,int(u_*n))]>th: o.add(i)
    return o
EARS=uvmask('mpfb_ears');LIPS=uvmask('mpfb_lips');LP=[PC[i] for i in LIPS];MZ=sum(p.z for p in LP)/len(LP);MX=max(p.x for p in LP);MZ0=min(p.z for p in LP);MZ1=max(p.z for p in LP)
hd_=[PC[i] for i in used if dom[i]=='head' and i not in EARS];cyh=(min(p.y for p in hd_ if p.z>ez+.04)+max(p.y for p in hd_ if p.z>ez+.04))/2
HBV=BVHTree.FromPolygons(PC,[f for f in F if not any(i in EARS for i in f) and all(dom[i] in('head','neck_01') for i in f)])
ear_=[PC[i] for i in EARS if PC[i].x>0];EAR=sum(ear_,V((0,0,0)))/len(ear_);EARZ=(min(p.z for p in ear_),max(p.z for p in ear_));EARX=max(p.x for p in ear_)
print('face',dict(ez=round(ez,3),EC=[round(q,3) for q in EC],ER=round(ER,4),MX=round(MX,4),MZ=(round(MZ0,3),round(MZ1,3)),cyh=round(cyh,3),ear=[round(q,3) for q in EAR],earz=EARZ,H=H))
def hray(a,z,off=0):
    d=V((math.sin(a),-math.cos(a),0));o=V((0,cyh,z))+d*.3;h=HBV.ray_cast(o,-d)
    return (h[0]+h[1]*off,h[1]) if h[0] else (V((0,cyh,z))+d*.08,d)
def hr_(a,z): p=hray(a,z)[0];return math.hypot(p.x,p.y-cyh)
def mat_of(o,g,tri,part,lst=None): MATG[o.name]=g;TRI[o.name]=(tri,part);(gold if lst is None else lst).append(o);return o
def paint(o,fn,nv):
    ca=o.data.color_attributes['Col'];n=len(ca.data)
    for i in range(n):
        c=fn((i//nv)/max(1,n//nv-1),(i%nv)/(nv-1))
        if c: ca.data[i].color=[*lin(c),1]
def mixc(a,b,t): a,b=lin(a),lin(b);return [x*(1-t)+y*t for x,y in zip(a,b)]
exec(open(RR+'kc/kc_help.py').read())
# ---- เส้นปั้นนูนตามผิวหน้า (คิ้ว หนวด เครา)
def smoothpath(P_,n):
    P_=[V(p) for p in P_];o=[]
    for i in range(n):
        t=i/(n-1)*(len(P_)-1);j=min(len(P_)-2,int(t));f=t-j;g=lambda q:P_[max(0,min(len(P_)-1,q))];p0,p1,p2,p3=g(j-1),g(j),g(j+1),g(j+2)
        o.append(.5*((2*p1)+(p2-p0)*f+(2*p0-5*p1+4*p2-p3)*f*f+(3*p1-p0-3*p2+p3)*f**3))
    return o
def strand(name,pts,nrm,w,h,col,tri,part='head',n=70,k=14,groove=0,g=None,flat=0,lift=0):
    N_=len(pts);T_=[(pts[min(N_-1,i+1)]-pts[max(0,i-1)]).normalized() for i in range(N_)]
    def f(u,v):
        i=min(N_-1,int(round(v*(N_-1))));t=T_[i];nn_=nrm[i];b=t.cross(nn_).normalized();nn_=b.cross(t).normalized();a=u*TAU;W=w(v);Hh=h(v)*(1+groove*math.cos(a*3));return pts[i]+b*(math.cos(a)*W)+nn_*(math.sin(a)*Hh+lift)
    o=grid(name,f,k,N_,True,col);recalc(o)
    if g: mat_of(o,g,tri,part)
    else: add(o,tri,part)
    return o
def facepath(P2,n,off=.0015):
    pts=[];nr=[]
    for q in smoothpath([(s,z,0) for s,z in P2],n): p,nn_=hray(q.x/.088,q.y,off);pts.append(p);nr.append(nn_)
    for _ in range(2): nr=[(nr[max(0,i-1)]+nr[i]*2+nr[min(n-1,i+1)]).normalized() for i in range(n)]
    return pts,nr
def spiral(c,r0,turns,a0,dr,n=9,sg=1): return [(c[0]+math.cos(a0+sg*TAU*turns*i/(n-1))*r0*(1-dr*i/(n-1)),c[1]+math.sin(a0+sg*TAU*turns*i/(n-1))*r0*(1-dr*i/(n-1))) for i in range(n)]
bw=K.get('brow_w',1);bg='gold' if K['browm'] else None
def sarc(p): return math.atan2(p.x,-(p.y-cyh))*.088
sE=sarc(EC+V((0,-.012,0)));sM=sarc(V((MX,min(p.y for p in LP)+.012,MZ)))
for s in(1,-1):
    e=ER;z0=ez
    B_=[(sE-e*1.10,z0+e*.50),(sE-e*.60,z0+e*1.02),(sE+e*.15,z0+e*1.34),(sE+e*.95,z0+e*1.22),(sE+e*1.60,z0+e*1.08)]+[(x,z) for x,z in spiral((sE+e*1.92,z0+e*1.62),e*.56,1.15,-math.pi*.5,.62)]
    B_=[(s*x,z) for x,z in B_];p_,n_=facepath(B_ if not K.get('browfl') else B_[:5]+[(s*(sE+e*2.15),z0+e*1.55),(s*(sE+e*2.35),z0+e*2.3)],80 if not K.get('browfl') else 22,off=.0015 if not K.get('browfl') else .001)
    if K.get('browfl'): lock('browf%d'%s,p_,n_,.0098,.75,None,ns=8,sharp=.55)
    else: strand('brow%d'%s,p_,n_,lambda v:bw*(.0028+.0042*ss(0,.25,v))*(1-.62*ss(.5,1,v)),lambda v:bw*(.0042+.0022*ss(0,.3,v))*(1-.45*ss(.6,1,v)),K['browc'],460,groove=.22,g=bg)
    # หนวดม้วนจากมุมปากขึ้นแก้ม
    M_=[(sM*.55,MZ1+.0065),(sM*.95,MZ1+.0045),(sM+.013,MZ1+.002),(sM+.024,MZ1+.010)]+spiral((sM+.021,MZ1+.021),.0095,1.05,-math.pi*.12,.62)
    M_=[(s*x,z) for x,z in M_];p_,n_=facepath(M_,64);strand('must%d'%s,p_,n_,lambda v:bw*(.0014+.0022*ss(0,.3,v))*(1-.5*ss(.6,1,v)),lambda v:bw*.0030*(1-.35*v),K['browc'],270,groove=.2,g=bg)
    # เคราข้างคาง
    C_=[(sM*.55,MZ0-.012),(sM*1.0,MZ0-.010),(sM+.012,MZ0-.004)]+spiral((sM+.018,MZ0+.004),.0075,.9,-math.pi*.5,.6)
    C_=[(s*x,z) for x,z in C_];p_,n_=facepath(C_,50);strand('beard%d'%s,p_,n_,lambda v:bw*(.0012+.0018*ss(0,.3,v))*(1-.45*ss(.6,1,v)),lambda v:bw*.0026*(1-.35*v),K['browc'],150,groove=.2,g=bg)
    if K.get('teethfn'): continue
    # เขี้ยวงอกขึ้นจากมุมปาก
    L_,r_=K['tusk'];b0=V((s*MX*.86,0,MZ-.004));y0=min(p.y for p in LP if abs(abs(p.x)-abs(b0.x))<.006)
    TP=[(b0.x*.90,y0+.012,b0.z-.004),(b0.x,y0+.001,b0.z-.001),(b0.x+s*L_*.17,y0-.007,b0.z+L_*.22),(b0.x+s*L_*.32,y0-.007,b0.z+L_*.60),(b0.x+s*L_*.26,y0+.000,b0.z+L_*1.0)]
    q=smoothpath(TP,26);strand('tusk%d'%s,q,[V((0,-1,0))]*26,lambda v:r_*(1-v)**.6*(1-.1*math.sin(v*9))+.0003,lambda v:r_*(1-v)**.6+.0003,'f3e6c4',150,k=12)
    x_=s*MX*.36;y1=min(p.y for p in LP if abs(abs(p.x)-abs(x_))<.006)+.003
    q=smoothpath([(x_,y1+.004,MZ1-.004),(x_*1.02,y1-.001,MZ1-.010),(x_*1.0,y1+.002,MZ1-.021)],12);strand('fang%d'%s,q,[V((0,-1,0))]*12,lambda v:.0036*(1-v)**.7+.0002,lambda v:.0036*(1-v)**.7+.0002,'f3e6c4',60,k=10)
if K.get('teethfn'): kcteeth()
t_=PA.pop('teeth');tee=mk('teeth_',[v.co for v in t_[0].vertices],[list(p.vertices) for p in t_[0].polygons]);tint(tee,'e9d9b4');teefix(tee);zcol(tee,lambda p:None);add(tee,520,'head')
if 'tongue' in PA:
    t_=PA.pop('tongue');ton=mk('tongue_',[v.co for v in t_[0].vertices],[list(p.vertices) for p in t_[0].polygons]);tint(ton,'8a2430');add(ton,170,'head')
# ---- ผมท้ายทอยใต้มงกุฎ เป็นขมวดปั้น
az=[0,35,65,95,125,180];zl_=[.060,.057,.044,.036,.020,.004]
zlow=lambda a:ez+float(np.interp(abs(math.degrees((a+math.pi)%TAU-math.pi)),az,zl_))
def hairf(u,v):
    a=math.pi+(u-.5)*2*math.radians(82);zt=zlow(a)+.012;zb=ez-.088+.030*abs(u-.5)*2;z=zt+(zb-zt)*v;p,n=hray(a,z);e=min(1,v/.05,(1-v)/.07,u/.05,(1-u)/.05)
    q=math.hypot(((u*9+.5*(int(v*5)%2))%1)-.5,((v*5)%1)-.5)
    return p+n*(-.003+e*(.0085+.0045*(1-min(1,q*1.9))**.7+.0010*math.cos(q*34)))
if CROWN not in('flame','helm'): hh_=grid('hairb',hairf,110,60,False,K['hairc']);recalc(hh_);add(hh_,620,'head')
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
CR=K['crown'];R_ap=lambda a,z,o:V((0,cyh,z))+V((math.sin(a),-math.cos(a),0))*(hr_(a,z)+o)
if CROWN=='tier':
    # ---- มงกุฎ: ครอบแนบศีรษะ + ชั้นเชิงบาตร + ยอด
    CR=K['crown'];ZT=H-.040;cg=CR['cap'];cA=GOA if cg=='gold' else IR
    def capf(u,v):
        a=u*TAU;zl=zlow(a);z=zl+(ZT-zl)*v;r=hr_(a,max(z,zl));t=(z-zl)
        rel=.0065+.0035*crease(min(1,t/.009))+(.0030*(1-ss(.0,.0045,abs(t-.019))) if t<.03 else 0)+.0035*(ss(.026,.028,t)-ss(.033,.035,t))+(.0022*crease(u*30)*crease((t-.036)/.02) if t>.036 else 0)
        e=ss(0,.02,v);r=r+(-.003)*(1-e)+rel*e;d=V((math.sin(a),-math.cos(a),0));return V((0,cyh,z))+d*r
    cap=grid('cap',capf,200,46,True,cA);m=cap.modifiers.new('s','SMOOTH');m.factor=.35;m.iterations=2;bake_mod(cap);recalc(cap)
    def capc(u,v):
        a=u*TAU;t=v*(ZT-zlow(a))
        if t<.010 or .026<t<.036: return GOA
        if .012<t<.025: return MT['gem'] if (u*26)%1<.45 else (MT['gem2'] if (u*26)%1<.55 else GOB)
        return GOA if cg=='gold' and crease(u*30)>.5 else (GOB if cg=='gold' else IR)
    paint(cap,capc,46);mat_of(cap,cg,950 if cg=='gold' else 1300,'head')
    RX=hr_(math.pi/2,ZT)+.004;RY=(hr_(0,ZT)+hr_(math.pi,ZT))/2+.004;cyt=cyh+(hr_(math.pi,ZT)-hr_(0,ZT))/2
    nT=CR['tiers'];hT=CR['h'];pf=[(1.0,-.012)];z=0;r=1.0;TZ=[]
    for i in range(nT):
        st=hT*.46/nT*(1.15-.3*i/nT);r1=1.13*(1-i/nT*.80);r2=r1*.80
        pf+=[(r1*.94,z),(r1,z+st*.12),(r1,z+st*.30),(r1*.90,z+st*.42),(r2*.92,z+st*.55),(r2*.86,z+st*.95)];TZ.append((r1,z+st*.30));z+=st
    r=pf[-1][0];hs=hT-z
    pf+=[(r*1.12,z+.004),(r*1.02,z+hs*.10),(r*.62,z+hs*.20),(r*.74,z+hs*.26),(r*.46,z+hs*.38),(r*.52,z+hs*.43),(r*.24,z+hs*.62),(r*.10,z+hs*.84),(.012,z+hs),(.0,z+hs+.001)]
    def tierf(u,v):
        t=v*(len(pf)-1);i=min(len(pf)-2,int(t));k_=t-i;r_=pf[i][0]*(1-k_)+pf[i+1][0]*k_;z_=pf[i][1]*(1-k_)+pf[i+1][1]*k_;a=u*TAU;r_*=1+.018*math.cos(a*16);return V((math.sin(a)*r_*RX,cyt-math.cos(a)*r_*RY,ZT+z_))
    NVT=len(pf)*4+1;ti=grid('tiers',tierf,96,NVT,True,GOA);recalc(ti)
    def tic(u,v):
        i=int(v*(len(pf)-1));q=(i-1)%6 if 1<=i<=nT*6 else 9
        if q in(1,): return MT['gem'] if (u*24)%1<.5 else GOA
        if q in(3,4,5): return IR if cg=='iron' else GOB
        return GOA
    paint(ti,tic,NVT);mat_of(ti,'gold',950+130*nT,'head')
    nF=CR['flames'];R_ap=lambda a,z,o:V((0,cyh,z))+V((math.sin(a),-math.cos(a),0))*(hr_(a,z)+o)
    for i in range(nF):   # กระจังหน้า เปลวไฟเรียงบนกระบังหน้า
        j=i-(nF-1)/2;a=j*(1.95/(nF-1))*1.02;k_=1-abs(j)/((nF-1)/2);d=V((math.sin(a),-math.cos(a),0));leaf('fl%d'%i,V((d.x*RX*1.085,cyt+d.y*RY*1.085,ZT+.002)),d,(d.x*.10,d.y*.10,1),CR['fh']*(.62+.50*k_**1.5),.0165*(.8+.25*k_),'gold',GOB,GOA,70,lean=-.10*(j>0)+.10*(j<0),back=.10,gem=MT['gem'])
    if CR['rim']:
        for t,(r1,z1) in enumerate(TZ[:4]):
            n_=max(6,CR['rim']-t*1)
            for i in range(n_):
                a=(i+.5*(t%2))/n_*TAU;d=V((math.sin(a),-math.cos(a),0));leaf('rf%d_%d'%(t,i),V((d.x*r1*RX*.97,cyt+d.y*r1*RY*.97,ZT+z1-.002)),d,(d.x*.35,d.y*.35,1),.030*(1-t*.13),.0095*(1-t*.12),'gold',GOB,GOA,20,back=-.10)

else: exec(open(RR+'kc/kc_crown.py').read())
# กรรเจียกจร: เปลวหลังใบหูกวาดขึ้น + ตุ้มหู
for s in((1,-1) if K.get('kan',1) else ()):
    a=s*math.radians(103);b0=R_ap(a,EARZ[0]+.010,.012);q=[b0+V((s*x,y,z)) for x,y,z in((0,.0,0),(.016,.010,.030),(.020,.016,.062),(.034,.022,.094),(.060,.026,.128))];q=smoothpath(q,40)
    o=strand('kan%d'%s,q,[V((s*.25,-1,0)).normalized()]*40,lambda v:.0155*(math.sin(min(1,.18+v*.95)*math.pi)**.6)*(1-v)**.25+.0006,lambda v:.0042*(1-.6*v),GOB,240,k=16,g='gold',groove=.0)
    paint(o,lambda v,u:None,2)
    ca=o.data.color_attributes['Col']
    for i in range(16):
        for j in range(40):
            c=abs(math.cos(i/16*TAU));ca.data[i*40+j].color=[*lin(GOA if c>.62 or j>32 else (MT['gem'] if j%8<4 and c<.35 else GOB)),1]
    for i,(l,an) in enumerate(((.036,.2),(.030,-.35))):
        leaf('kl%d%d'%(s,i),q[9+i*9]+V((s*.004,-.002,0)),(s*.25,-1,0),(s*math.cos(an),0,.5+math.sin(an)),l,.0095,'gold',GOB,GOA,40)
    c_=V((s*(EARX-.008),EAR.y-.006,EARZ[0]+.004))
    def dz(u,v,c_=c_): r_=[.003,.011,.009,.0125,.010,.0045,.0005];t=v*6;i=min(5,int(t));r_=r_[i]*(1-t+i)+r_[i+1]*(t-i);return V((c_.x+math.cos(u*TAU)*r_,c_.y+math.sin(u*TAU)*r_,c_.z+.004-.040*v))
    o=grid('dz%d'%s,dz,16,19,True,GOA);recalc(o);paint(o,lambda u,v:MT['gem'] if .42<v<.60 else None,19);mat_of(o,'gold',110,'head')
# ---- กรองคอ
def karb(r0,r1,scal,ns,rings,gr,tri,name='karb',off=.0045):
    n0=len(gold);neckgrid(name,r0,r1,GOB,None,off=off,rel=.0,rings=1,ruf=0,tri=tri)
    o=gold.pop();NU,NV=120,26;P_=np.array([list(v.co) for v in o.data.vertices]).reshape(NU,NV,3);Q=P_.copy();n_=np.cross(np.roll(P_,-1,0)-np.roll(P_,1,0),np.gradient(P_,axis=1));n_/=np.linalg.norm(n_,axis=2,keepdims=True)+1e-9;n_*=1 if n_[0,NV//2][1]<0 else -1;ca=o.data.color_attributes['Col']
    for i in range(NU):
        sc_=abs(math.sin(i/NU*math.pi*ns))**.7;e_=1-scal*(1-sc_)
        for j in range(NV):
            v=j/(NV-1)*e_*(NV-1);k=min(NV-2,int(v));f=v-k;p=P_[i,k]*(1-f)+P_[i,k+1]*f;w=j/(NV-1);ed=min(1,w/.05,(1-w)/.05);x=w*rings;fr=x%1;b=crease(x)
            Q[i,j]=p+n_[i,j]*(ed*(.0035*b+(.0022*crease(i/NU*ns*2) if fr>.3 and fr<.7 else 0))-.003*(1-ed))
            rim=fr<.16 or fr>.84;c=GOA if rim or w>.93 or w<.05 else (MT['gem'] if gr and int(x)%2==0 and crease(i/NU*ns)>.72 else (MT['gem2'] if gr and int(x)%2==1 and crease(i/NU*ns*2)>.8 else GOB));ca.data[i*NV+j].color=[*lin(c),1]
    B_=bodyB()
    for v_,p,qn in zip(o.data.vertices,Q.reshape(-1,3),range(NU*NV)):
        v_.co=p;h=B_.find_nearest(v_.co);dd=(v_.co-h[0]).dot(h[1]);j=qn%NV;mn=.0042 if 1<j<NV-2 else -.002
        if dd<mn: v_.co+=h[1]*(mn-dd)
    o.data.update();return mat_of(o,'gold',tri,'body')
_nb2=mk('nohead2',PC,[f for f in F if not any(dom[i]=='head' or (dom[i]=='neck_01' and PC[i].z>NK.z+.055) for i in f)]);_nb2.hide_render=True;_nb2.hide_set(True);_bB=bodyB;bodyB=lambda *o:bvh([_nb2]+list(o));karb(K.get('karb',(.090,.182))[0],K.get('karb',(.090,.182))[1],.17,22,4,1,1200,off=K.get('karboff',.0045));bodyB=_bB
# ---- ดอกประดับ
def rosette(name,c,n,R0,sz,part,gem,up=V((0,0,1)),pet=8,dome=.010,tri=160):
    n=V(n).normalized();e2=(up-n*up.dot(n)).normalized();e1=e2.cross(n)
    def f(u,v): a=u*TAU;r_=R0*v*(1+.13*math.cos(a*pet)*ss(.5,1,v));h=dome*(1-v*v)**.5*(1+.0)+.0035*crease(v*2.5)*(v>.4) if v<.98 else -.003;return c+e1*(math.sin(a)*r_)+e2*(math.cos(a)*r_*sz)+n*h
    o=grid(name,f,pet*6,14,True,GOA);recalc(o);paint(o,lambda u,v:gem if v<.40 else (GOB if .46<v<.62 else None),14);bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bm.to_mesh(o.data);bm.free();return mat_of(o,'gold',tri,part)
# ---- สนับเพลา (โจงกระเบน) + ชายไหวชายแครง
pt=pants('pants',KN-.092,.010,K['pants'],puff=.040,tri=3000)
def hulltab(objs,z0,z1,n=60,extra=.012):
    AP=[v.co for o in objs for v in o.data.vertices];tb=np.array([hullr([p for p in AP if abs(p.z-(z0+(z1-z0)*i/(n-1)))<extra],CY,NT) for i in range(n)])
    tb=np.apply_along_axis(lambda c:np.convolve(np.pad(c,24,'wrap'),kt,'valid'),1,tb);k3=np.exp(-.5*(np.arange(-6,7)/2.5)**2);k3/=k3.sum();tb=np.apply_along_axis(lambda c:np.convolve(np.pad(c,6,'edge'),k3,'valid'),0,tb)
    def g(t,z):
        a=(t%1)*NT;i=int(a)%NT;f=a-int(a);b=max(0,min(n-1.001,(z-z0)/(z1-z0)*(n-1)));j=int(b);q=b-j;h=lambda jj:tb[jj][i]*(1-f)+tb[jj][(i+1)%NT]*f;return h(j)*(1-q)+h(j+1)*q
    return g
HT_=hulltab([pt],KN-.06,PV+.11)
def tongue(name,tc,w0,w1,z1,z0,off,col,edge,tri=420,tip=.28,mot=None,nu=34,nv=64,fold=.004,eg=.0085):
    hw=lambda v:max(.0015,(w0+(w1-w0)*v)/2*(1 if v<1-tip else max(0,math.cos((v-1+tip)/tip*math.pi/2))**.62))
    def f(u,v):
        z=z1+(z0-z1)*v;x=(u-.5)*2;y=x*hw(v);r=HT_(tc,z);r=HT_(tc+y/(r*TAU),z)+off+fold*math.cos(x*math.pi*2.0)*ss(.05,.4,v)+.012*ss(.35,1,v)*v;t=tc+y/(r*TAU);return V((math.sin(t*TAU)*r,CY-math.cos(t*TAU)*r,z))
    o=grid(name,f,nu,nv,False,col);ca=o.data.color_attributes['Col'];L_=z1-z0
    for i in range(nu):
        for j in range(nv):
            v=j/(nv-1);y=abs((i/(nu-1)-.5)*2)*hw(v);d=hw(v)-y;e=(1-v)*L_
            if d<eg or e<eg*1.8: c=edge
            elif d<eg*1.8: c=col
            elif mot and abs(((v*L_/.045)%1)-.5)*.045+y*.8<.0125: c=mot
            else: continue
            ca.data[i*nv+j].color=[*lin(c),1]
    solid(o,.004,1);recalc(o);sd=0 if abs(((tc+.5)%1)-.5)<.05 or abs(tc-.5)<.05 else (1 if tc>0 else -1)
    def pw(p):
        b=bodyw(p,True);h=sum(x for n,x in b.items() if n.split('_')[0] in('thigh','calf'));s=ss(-.07,.07,p.x) if sd==0 else (1 if sd>0 else 0);return {'pelvis':1-h,'thigh_l':h*s,'thigh_r':h*(1-s)}
    return add(o,tri,pw)
zb_=PV+.105
P1,P2_,ED=K['panel'],K['panel2'],K['edge']
for s in(1,-1):
    tongue('sidf%d'%s,s*.090,.080,.105,zb_,PV-.235,.011,P2_,ED,mot=ED,tri=330)
    tongue('sidb%d'%s,s*.265,.090,.130,zb_,PV-.200,.010,P1,ED,mot=P2_,tri=330)
tongue('fr2',0,.105,.130,zb_,KN+.055,.018,P2_,ED,mot=None,tri=360)
tongue('fr1',0,.080,.088,zb_,KN+.115,.025,P1,ED,mot=ED,tri=380)
tongue('bk1',.5,.075,.100,zb_,KN+.045,.011,P1,ED,mot=ED,tri=360)
bl=band('belt',PV+.078,PV+.150,GOA,[o for o in cloth if o.name[:3] in('pan','sid','fr1','fr2','bk1')],wr=.0,bodyonly=True,tri=1100,thk=.011);cloth.remove(bl);NVB=48;ca=bl.data.color_attributes['Col']
NUB=360
for i in range(NUB):
    for j in range(NVB):
        v=j/(NVB-1);u=i/NUB;x=(u*44)%1;c=GOA if v<.17 or v>.83 else (MT['gem'] if abs(x-.5)*2+abs(v-.5)*3<.62 else GOB);ca.data[i*NVB+j].color=[*lin(c),1];q=bl.data.vertices[i*NVB+j]
        rr=(V((q.co.x,q.co.y-CY,0))).normalized();q.co+=rr*(.004*(v<.17 or v>.83)*(0<j<NVB-1)+.003*max(0,1-(abs(x-.5)*2+abs(v-.5)*3)/.62))

for i in range(NUB):   # ปิดขอบบนเข็มขัดเข้าหาเอว
    for j in(NVB-3,NVB-2,NVB-1): q=bl.data.vertices[i*NVB+j];d=V((q.co.x,q.co.y-CY,0));q.co-=d.normalized()*(.003,.009,.018)[j-NVB+3];q.co.z+=.001*(j-NVB+3)
mat_of(bl,'gold',760,'body');K['waistx']=max(v.co.x for v in bl.data.vertices);print('waist',K['waistx'])
fb=min((v.co for v in bl.data.vertices if abs(v.co.x)<.02 and abs(v.co.z-PV-.114)<.02),key=lambda p:p.y)
rosette('buckle',fb+V((0,.002,0)),(0,-1,0),.046,1.12,'pelvis',MT['gem'],pet=8,dome=.014,tri=150)
_bb0=bb;ARMB={s:BVHTree.FromPolygons(PC,[f for f in F if all(dom[i][-2:]=='_'+s and dom[i].split('_')[0] in('upperarm','lowerarm','hand') for i in f)]) for s in 'lr'}
# กำไลและปลอก
def ring(name,a,b,off,s,rel=.004,rings=3,g='gold',tri=180,flare=0):
    global bb
    q=1 if a>1 else 0;A0,A1=(J['lowerarm_'+s],J['hand_'+s]) if q else (J['upperarm_'+s],J['lowerarm_'+s]);bb=ARMB[s];ringgrid(name+s,A0.lerp(A1,a-q),A0.lerp(A1,b-q),off,GOA if g=='gold' else IR,R0=.088,RM=.045 if a>1 else .078,rel=rel,rings=rings,tri=tri);bb=_bb0;o=gold.pop()
    paint(o,lambda u,v:(MT['gem'] if abs(v-.5)<.13 and (u*10)%1<.5 else (GOB if abs((v*rings)%1-.5)<.2 else None)) if g=='gold' else (GOA if v<.2 or v>.8 else None),22);return mat_of(o,g,tri,('@upperarm_' if a<1 else '@lowerarm_')+s)
for s in 'lr':
    ring('ab',.36,.56,.0045,s)
    if not K.get('iron'): ring('wr',1.66,1.93,.0035,s,rings=4)
    elif K['chest']=='plate': ring('wr',1.80,1.95,.0100,s,rings=2)
    else: ring('wr',1.80,1.94,.0045,s,rings=2)
    k=1 if s=='l' else -1;c0=J['upperarm_'+s].lerp(J['lowerarm_'+s],.46);h=ARMB[s].ray_cast(c0+V((k*.2,-.03,0)),V((-k,.15,0)).normalized())
    if h[0]: rosette('ar'+s,h[0]+V((k*.006,-.001,0)),(k,-.15,0),.024,1.45,'@upperarm_'+s,MT['gem'],pet=6,dome=.008,tri=110)
    c=J['calf_'+s];f__=J['foot_'+s];L_=lambda z:c.lerp(f__,(c.z-z)/(c.z-f__.z))
    for nm,z1,z0,off,rg in(('ank',AN+.095,AN+.045,.004,3),('cuf',KN-.050,KN-.118,.0115,4)):
        gg='gold' if nm=='ank' or K['cuff']=='gold' else 'iron';ringgrid(nm+s,L_(z1),L_(z0),off,GOA if gg=='gold' else IR,R0=.105,RM=.085,rings=rg,rel=.0045,tri=300);o=gold.pop();paint(o,lambda u,v:(MT['gem'] if abs(v-.5)<.12 and (u*12)%1<.5 else (GOB if abs((v*rg)%1-.5)<.18 else None)) if gg=='gold' else (GOA if v<.18 or v>.82 else None),22);mat_of(o,gg,170,'@calf_'+s)
# อินทรธนู: เปลวบนบ่า
for s in((1,-1) if K.get('ep','leaf')=='leaf' else ()):
    q='l' if s>0 else 'r';a0=J['upperarm_'+q]
    for i,(dx,dy,l,w,ux) in enumerate(((.010,-.004,.115,.032,1.25),(-.004,-.026,.080,.026,.80),(-.002,.030,.090,.026,.95))):
        p=V((a0.x+s*dx,a0.y+dy,a0.z+.2));h=bb.ray_cast(p,V((0,0,-1)));b_=h[0] if h[0] else a0;leaf('ep%s%d'%(q,i),b_+V((-s*.018,0,-.006)),(-s*.30,-1+(dy>0)*2,.35),(s*ux,dy*3,.70),l,w,'gold',GOB,GOA,120,'@clavicle_'+q,back=-.42,gem=MT['gem'])
# ---- เครื่องอกและโซ่
def spath(fr,bk,n=70,off=.004,B=None):
    B=B or bodyB();out=[]
    def side(P_,s):
        P_=smoothpath([(x,0,z) for x,z in P_],n);r=[]
        for c in P_:
            for k in range(14):
                h=B.ray_cast(V((c.x-math.copysign(k*.008,c.x),s,c.z)),V((0,-s,0)))
                if h[0]: break
            r.append(V((c.x,(h[0].y if h[0] else 0),c.z)))
        return r
    A_=side(fr,-1);B_=side(bk,1)[::-1];mid=[]
    for i in range(1,12):
        p=A_[-1].lerp(B_[0],i/12);h=B.ray_cast(V((p.x,p.y,2.4)),V((0,0,-1)));mid.append(V((p.x,p.y,h[0].z if h[0] else p.z)))
    P_=A_+mid+B_;P_=P_ if len(P_)<3 else P_
    for _ in range(6): P_=[P_[0]]+[(P_[i-1]+P_[i]*2+P_[i+1])/4 for i in range(1,len(P_)-1)]+[P_[-1]]
    N_=[]
    for p in P_: h=B.find_nearest(p);N_.append(h[1])
    P_=[p if (p-B.find_nearest(p)[0]).dot(n_)>0 else B.find_nearest(p)[0] for p,n_ in zip(P_,N_)]
    return [p+n_*off for p,n_ in zip(P_,N_)],N_
def respace(P_,N_,step):
    L=[0]
    for i in range(1,len(P_)): L.append(L[-1]+(P_[i]-P_[i-1]).length)
    n=max(2,int(round(L[-1]/step)));o=[];j=0
    for i in range(n+1):
        t=L[-1]*i/n
        while j<len(L)-2 and L[j+1]<t: j+=1
        f=(t-L[j])/max(1e-9,L[j+1]-L[j]);o.append((P_[j].lerp(P_[j+1],f),N_[j].lerp(N_[j+1],f).normalized()))
    return o
def chain(name,P_,N_,ln,lw,wr,part,g='iron',col=None,ks=9,kc=5):
    """โซ่ห่วงสลับแนว: ln ยาวห่วง lw กว้างห่วง wr รัศมีเหล็ก"""
    st=respace(P_,N_,ln-wr*2.3);V_,F_=[],[];C=[]
    for i in range(len(st)-1):
        a,b=st[i],st[i+1];c=(a[0]+b[0])/2;t=(b[0]-a[0]).normalized();n=(a[1]+b[1]).normalized();n=(n-t*n.dot(t)).normalized();s_=t.cross(n)
        w_=(s_*.93+n*.36).normalized() if i%2==0 else (n*.80-s_*.60).normalized();h_=t.cross(w_).normalized();b0=len(V_);R2=lw/2-wr;Lh=ln/2-wr-R2;C.append(c)
        for q in range(ks*2):
            an=(q+.5)/(ks*2)*TAU;cx_,cy_=math.cos(an),math.sin(an);p=t*(cx_*R2+math.copysign(Lh,cx_))+w_*(cy_*R2);ou=(t*cx_+w_*cy_)
            for k in range(kc): bn=k/kc*TAU;V_.append(c+p+ou*(math.cos(bn)*wr)+h_*(math.sin(bn)*wr))
        for q in range(ks*2):
            for k in range(kc): F_.append([b0+q*kc+k,b0+((q+1)%(ks*2))*kc+k,b0+((q+1)%(ks*2))*kc+(k+1)%kc,b0+q*kc+(k+1)%kc])
    o=mk(name,V_,F_);tint(o,col or IR);recalc(o)
    if part=='body': kk=kdtree.KDTree(len(C));[kk.insert(c,i) for i,c in enumerate(C)];kk.balance();part=lambda p,kk=kk:bodyw(kk.find(p)[0],True)
    return mat_of(o,g,10**9,part)
xs=AL_.x-.062;ch=K['chest']
if ch in('sangwan','sash'):
    for s in((1,-1) if ch=='sangwan' else (1,)):
        o=ribbon('sgw%d'%s,([(-s*(AL_.x-.075),PV+.098),(s*.012,NK.z-.235),(s*xs,NK.z-.060)],[(-s*(AL_.x-.075),PV+.098),(s*.012,NK.z-.235),(s*xs,NK.z-.060)]),K.get('sgw',.021),GOA,bodyB(),th=.0055,off=.003 if s>0 else .0065,tri=620,nu=20,n=60);cloth.remove(o);nv=300
        ca=o.data.color_attributes['Col']
        for i in range(20):
            for j in range(nv):
                x=i/19;w=(j/nv*62)%1;c=GOA if x<.26 or x>.74 or w<.18 else (MT['gem'] if int(j/nv*62)%2 else MT['gem2']);ca.data[i*nv+j].color=[*lin(c),1]
        mat_of(o,'gold',560,'body')
elif ch=='chains':
    for s in(1,-1):
        P_,N_=spath([(-s*(AL_.x-.070),PV+.105),(s*.010,NK.z-.250),(s*xs,NK.z-.070)],[(-s*(AL_.x-.070),PV+.105),(s*.010,NK.z-.250),(s*xs,NK.z-.070)],off=.011 if s>0 else .019);chain('chn%d'%s,P_,N_,.064,.041,.0070,'body',ks=5,kc=4)
exec(open(RR+'kc/kc_body.py').read())
zc=NK.z-.232;h=TAPB().ray_cast(V((0,-1,zc)),V((0,1,0))) if K['chest']=='plate' else bodyB().ray_cast(V((0,-1,zc)),V((0,1,0)));rosette('tap',h[0]+V((0,-.026 if ch=='chains' else -.012 if ch!='plate' else -.004,0)),(0,-1,.05),.042 if ch=='sangwan' else .046,1.35,'@spine_03',MT['gem'],pet=8,dome=.015,tri=170)
if K['left']=='chain':   # โซ่พันแขนท่อนล่างซ้ายและปลายห้อย
    for s in 'lr':
        a,b=J['lowerarm_'+s],J['hand_'+s];ax_=(b-a).normalized();e1=ax_.cross(V((0,1,0))).normalized();e2=ax_.cross(e1);P_,N_=[],[];tn_=2.5
        for i in range(90):
            t=i/89;q=a.lerp(b,.22+.50*t);an=t*tn_*TAU;d=e1*math.cos(an)+e2*math.sin(an);h=ARMB[s].ray_cast(q+d*.085,-d);r_=min(.066,(h[0]-q).length if h[0] else .045);P_.append(q+d*(r_+.0085));N_.append(d)
        for _ in range(4): P_=[P_[0]]+[(P_[i-1]+P_[i]*2+P_[i+1])/4 for i in range(1,89)]+[P_[-1]]
        chain('arc'+s,P_,N_,.050,.032,.0058,'@lowerarm_'+s,ks=4,kc=4)
        if s=='l':
            for i,(t,dx,dy,L_) in enumerate(((.66,.052,-.012,.25),(.52,.050,.030,.17))):
                p=a.lerp(b,t);h=ARMB[s].ray_cast(p+V((.12,dy,0)),V((-1,0,0)));x0=(h[0].x if h[0] else p.x+.04)+.016;chain('hng%d'%i,[V((x0+.030*ss(0,.5,q/30)+(.02*q/30),p.y+dy,p.z-L_*q/30)) for q in range(31)],[V((1,0,0))]*31,.046,.030,.0056,'@lowerarm_l',ks=4,kc=4)
# ---- อาวุธ: ปั้นในกรอบมือ แล้ววางเข้าอุ้งมือขวา (x=ปลายนิ้ว y=ไปทางนิ้วชี้ z=ออกจากฝ่ามือ)
hR=J['hand_r'];i1,p1=J['index_01_r'],J['pinky_01_r'];km=(i1+p1)/2;gd=(km-hR).normalized();ga=(i1-p1);ga=(ga-gd*ga.dot(gd)).normalized();gn=gd.cross(ga).normalized();th=J['thumb_02_r']-hR;gn=gn if gn.dot(th)>0 else -gn
RH=dict(sword=.0138,lotus=.0150,club=.0165).get(K['weapon'],.0155)
GDEG=K.get('grip',(58,80,48));rax=gd.cross(gn).normalized()   # หาแกนกลางอุ้งมือจากท่ากำ แล้ววางด้ามตรงนั้น
def fingpts(q):
    P_=[J[f'{q}_0{j}_r'] for j in(1,2,3)];P_.append(P_[2]+(P_[2]-P_[1])*.92);o=[P_[0]];a=0
    for j in range(3): a+=GDEG[j];o.append(o[-1]+M.Rotation(math.radians(a),3,rax)@(P_[j+1]-P_[j]))
    return o
def segd(c,a,b): d=V(b)-V(a);t=max(0,min(1,(V(c)-V(a)).dot(d)/max(1e-9,d.length_squared)));return (V(c)-V(a)-d*t).length
def inpoly(c,Q):
    r=False
    for i in range(len(Q)):
        (x1,y1),(x2,y2)=Q[i-1],Q[i]
        if (y1>c[1])!=(y2>c[1]) and c[0]<(x2-x1)*(c[1]-y1)/(y2-y1)+x1: r=not r
    return r
G0=GDEG;cand=[]
for k_ in range(15):
    GDEG=tuple(g*(.30+.06*k_) for g in G0);FP=[fingpts(q) for q in('index','middle','ring','pinky')];av=[sum((f[j]-hR for f in FP),V((0,0,0)))/4 for j in range(4)];av=[(q.dot(gd),q.dot(gn)) for q in av];pb=(av[0][0]-.05,av[0][1]);Q=[pb]+av;best=(0,0,0)
    for x_ in range(40):
        for y_ in range(36):
            c=(av[0][0]-.03+.002*x_,av[0][1]+.002*y_)
            if inpoly(c,Q):
                r_=min(segd(c,Q[j],Q[j+1]) for j in range(4))
                if r_>best[0]: best=(r_,*c)
    cand.append((abs(best[0]-RH-.0075),best,GDEG))
_,best,GDEG=min(cand,key=lambda q:q[0]);print('gripdeg',[round(q) for q in GDEG],[round(c[1][0],4) for c in cand])
RGR=best[0]-.0085;GC_=hR+gd*best[1]+gn*best[2];print('grip',[round(q,4) for q in best],'RH',RH);WY=math.radians(K.get('wyaw',0));gx,gz=gd*math.cos(WY)-gn*math.sin(WY),gn*math.cos(WY)+gd*math.sin(WY);GM=lambda x,y,z:GC_+gx*x+ga*y+gz*z
def wtube(name,prof,c0,g,tri,n=20,ridge=0,rn=8,colf=None,sx=1,cen=None):
    nv=len(prof)*3+1
    def f(u,v):
        t=v*(len(prof)-1);i=min(len(prof)-2,int(t));k_=t-i;r_=prof[i][0]*(1-k_)+prof[i+1][0]*k_;y=prof[i][1]*(1-k_)+prof[i+1][1]*k_;a=u*TAU;r_*=1+ridge*math.cos(a*rn);cx_=cen(y) if cen else 0;return GM(cx_+math.cos(a)*r_*sx,y,math.sin(a)*r_)
    o=grid(name,f,n,nv,True,c0);recalc(o)
    if colf: paint(o,colf,nv)
    return mat_of(o,g,tri,'@hand_r')
if K['weapon']=='sword':
    BL=.80;bend=lambda y:-.115*max(0,(y-.10)/BL)**1.7   # ดาบไทย: โค้งไปทางสัน ปลายผาย
    wtube('grip',[(.012,-.115),(.0148,-.10),(.0136,-.05),(.0140,0),(.0136,.05),(.0150,.082)],'5a1a16','cloth_',220,ridge=.05,rn=6)
    cloth.append(gold.pop());tint(cloth[-1],'7a2018');zcol(cloth[-1],lambda p:'e0b050' if ((p-GC_).dot(ga)*55)%1<.22 else None);MATG.pop('grip')
    wtube('pom',[(.0,-.168),(.008,-.166),(.013,-.152),(.022,-.142),(.018,-.130),(.021,-.122),(.015,-.110)],GOA,'gold',220,ridge=.05)
    wtube('guard_',[(.015,.080),(.024,.084),(.034,.090),(.038,.096),(.032,.102),(.022,.108),(.024,.118),(.014,.130)],GOA,'gold',320,ridge=.10,rn=8,sx=1.25)
    def blade(u,v):
        y=.118+BL*v;a=u*TAU;ti=ss(1,.80,v);w=(.021+.017*ss(.1,.78,v))*(.10+.90*ti**.6);x=math.cos(a);z=math.sin(a);ed=abs(z)**1.25*math.copysign(1,z);xx=x*w;return GM(bend(y)+xx+(.012*ss(.75,1,v)),y,ed*.0052*(1-.35*v)*(.55+.45*(x<.2)))
    o=grid('blade',blade,24,70,True,'cfd3d8');recalc(o);paint(o,lambda u,v:'e9ecef' if math.cos(u*TAU)>.45 else ('9aa0a8' if math.cos(u*TAU)>-.55 else 'c9a24a' if v<.5 else 'b9bec5'),70);mat_of(o,'steel',760,'@hand_r')
    for i,(r_,dy) in enumerate(((.0065,0),)):   # พู่ห้อยท้ายด้าม
        def tas(u,v): a=u*TAU;r1=[.003,.010,.008,.013,.016,.015,.002];t=v*6;i=min(5,int(t));r1=r1[i]*(1-t+i)+r1[i+1]*(t-i);r1*=1+.10*math.cos(a*9)*(v>.4);return GM(math.cos(a)*r1,-.158-.115*v,math.sin(a)*r1)
        o=grid('tas',tas,36,26,True,'a3161c');recalc(o);zcol(o,lambda p:GOA if -.200<(p-GC_).dot(ga)<-.182 else None);add(o,180,'@hand_r')
elif K['weapon']!='mace': exec(open(RR+'kc/kc_weapon.py').read())
else:
    y0_,y1_=-(1.02),.62
    def shc(u,v): y=y0_+(y1_-y0_)*v;return GOA if any(abs(y-q)<.012 for q in(-.72,-.36,.30)) else None
    wtube('shaft',[(.017,y0_),(.0157,y0_+.05)]+[(.0157,y0_+.05+(y1_-y0_-.05)*i/16) for i in range(1,17)],IR,'iron',420,n=14)
    for i,y in enumerate((-.72,-.36,.30)): wtube('bnd%d'%i,[(.017,y-.022),(.024,y-.016),(.027,y),(.024,y+.016),(.017,y+.022)],GOA,'gold',90,n=16)
    wtube('foot_',[(.0,y0_-.045),(.012,y0_-.035),(.026,y0_-.012),(.028,y0_+.02),(.022,y0_+.045),(.017,y0_+.05)],GOA,'gold',130,n=16)
    def head(u,v):   # หัวกระบองเหล็กเป็นกลีบ มีร่องไฟ
        a=u*TAU;y=y1_-.045+.300*v;r0=.024+.050*math.sin(min(1,v*1.02)*math.pi)**.55*(.74+.42*v);fl=abs(math.cos(a*4))**.55;return GM(math.cos(a)*r0*(.70+.34*fl),y,math.sin(a)*r0*(.70+.34*fl))
    o=grid('mhead',head,96,30,True,IR);recalc(o);paint(o,lambda u,v:GOA if v<.08 or v>.93 else None,30);mat_of(o,'iron',1200,'@hand_r')
    def core(u,v): a=u*TAU;y=y1_-.03+.265*v;r0=(.024+.050*math.sin(min(1,v*1.02)*math.pi)**.55*(.74+.42*v))*.86;return GM(math.cos(a)*r0,y,math.sin(a)*r0)
    o=grid('mcore',core,28,14,True,'ff5a14');recalc(o);mat_of(o,'ember',260,'@hand_r')
    wtube('mcap',[(.030,.858),(.044,.866),(.046,.876),(.030,.888),(.020,.900),(.026,.910),(.014,.935),(.004,.985),(.0,.986)],GOA,'gold',240,n=20,ridge=.06)
# ---- กระดูกลม + ริ้วลมกรรม
if K.get('wind'):
    bpy.context.view_layer.objects.active=arm;bpy.ops.object.mode_set(mode='EDIT');e=arm.data.edit_bones.new('wind');e.head=(0,0,0);e.tail=(0,0,.3);e.parent=arm.data.edit_bones['Root'];bpy.ops.object.mode_set(mode='OBJECT')
    for k in range(3):
        for j,(z0,z1,R0,R1,w,tw,a0) in enumerate(((.08,1.40,.52,.48,.160,.92,0),(.02,.95,.60,.40,.090,.70,.17))):
            def wf(u,v):
                a=(k/3+a0+tw*v)*TAU;r=R0+(R1-R0)*v+.035*math.sin(v*7+k*2);z=z0+(z1-z0)*v+.03*math.sin(a*2+k);W_=w*(math.sin(max(0,min(1,v))*math.pi)**.6)+.002;til=.5+.35*math.sin(v*9);return V((math.sin(a)*(r+(u-.5)*W_*til*.8),-math.cos(a)*(r+(u-.5)*W_*til*.8),z+(u-.5)*W_))
            nu,nv=5,44;vs=[wf(i/(nu-1),q/(nv-1)) for i in range(nu) for q in range(nv)];uvs=[(q/(nv-1),i/(nu-1)) for i in range(nu) for q in range(nv)];fs=[[i*nv+q,(i+1)*nv+q,(i+1)*nv+q+1,i*nv+q+1] for i in range(nu-1) for q in range(nv-1)]
            o=mk('wnd%d%d'%(k,j),vs,fs,uvs,fs);g=o.vertex_groups.new(name='wind');g.add(range(len(vs)),1,'REPLACE');wind.append(o)
if K.get('flame'): flamebones()
for o in gold:   # เหลี่ยมคมของเครื่องโลหะ
    pass
def vcol_ao():
    B=bvh([hi]+gold+[bo]) if 0 else BVHTree.FromPolygons(PC,F)
