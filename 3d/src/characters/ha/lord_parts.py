# ชิ้นส่วนของเทพผู้ปกครองชั้น 1-3: เรียกจาก lord.py ต่อท้าย cast.py (บางส่วนมาจาก boss_parts.py)
# ชิ้นส่วนของยักษ์: เรียกจาก boss.py ต่อท้าย cast.py (ใช้ตัวแปรของ cast.py ทั้งหมด)
MT=K['metal'];GOA,GOB=MT['A'],MT['B'];IR='4b494d';MATG={};wind=[];orb=[];PRP=K['prop']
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
def sarc(p): return math.atan2(p.x,-(p.y-cyh))*.088
sE=sarc(EC+V((0,-.012,0)));sM=sarc(V((MX,min(p.y for p in LP)+.012,MZ)))
bw=K.get('brow_w',1);YK=K.get('yak')
for s in(1,-1):
    e=ER;z0=ez
    if YK:   # คิ้วยักษ์โค้งสง่า ไม่ขมวด + หนวดม้วนเล็ก + เขี้ยว
        B_=[(sE-e*1.02,z0+e*1.02),(sE-e*.50,z0+e*1.36),(sE+e*.25,z0+e*1.60),(sE+e*1.0,z0+e*1.52),(sE+e*1.62,z0+e*1.36),(sE+e*2.0,z0+e*1.52)]
        p_,n_=facepath([(s*x,z) for x,z in B_],80);strand('brow%d'%s,p_,n_,lambda v:bw*(.0010+.0028*ss(0,.28,v))*(1-.80*ss(.45,1,v)),lambda v:bw*(.0012+.0010*ss(0,.3,v))*(1-.6*ss(.6,1,v)),K['browc'],300,groove=.12)
        M_=[(sM*.42,MZ1+.0052),(sM*.80,MZ1+.0040),(sM+.003,MZ1+.0012),(sM+.009,MZ1+.003),(sM+.013,MZ1+.0075)]
        p_,n_=facepath([(s*x,z) for x,z in M_],64);strand('must%d'%s,p_,n_,lambda v:.0002+.0010*ss(0,.4,v)*(1-.8*ss(.5,1,v)),lambda v:.0008*(1-.5*v),K['browc'],120,k=8)
        L_,r_=K['tusk'];b0=V((s*MX*.90,0,(MZ0+MZ1)/2-.001));y0=min(p.y for p in LP if abs(abs(p.x)-abs(b0.x))<.006)
        TP=[(b0.x*.92,y0+.010,b0.z-.003),(b0.x,y0+.000,b0.z-.001),(b0.x+s*L_*.17,y0-.006,b0.z+L_*.22),(b0.x+s*L_*.30,y0-.006,b0.z+L_*.60),(b0.x+s*L_*.24,y0+.001,b0.z+L_*1.0)]
        q=smoothpath(TP,26);strand('tusk%d'%s,q,[V((0,-1,0))]*26,lambda v:r_*(1-v)**.6*(1-.1*math.sin(v*9))+.0003,lambda v:r_*(1-v)**.6+.0003,'f7ecd0',150,k=12)
    else:    # คิ้วโก่งเรียวแบบจิตรกรรมไทย
        B_=[(sE-e*1.12,z0+e*1.02),(sE-e*.55,z0+e*1.42),(sE+e*.20,z0+e*1.66),(sE+e*.95,z0+e*1.48),(sE+e*1.62,z0+e*1.02)]
        p_,n_=facepath([(s*x,z) for x,z in B_],60,off=.0004);strand('brow%d'%s,p_,n_,lambda v:bw*(.0010+.0019*ss(0,.22,v))*(1-.80*ss(.45,1,v)),lambda v:bw*.0010*(1-.5*v),K['browc'],200,k=8)
# ---- ผมท้ายทอยใต้มงกุฎ เป็นขมวดปั้น
az=[0,35,65,95,125,180];zl_=[.060,.057,.044,.036,.020,.004] if YK else [.043,.042,.037,.031,.018,.004]
zlow=lambda a:ez+float(np.interp(abs(math.degrees((a+math.pi)%TAU-math.pi)),az,zl_))
def hairf(u,v):
    a=math.pi+(u-.5)*2*math.radians(82);zt=zlow(a)+.012;zb=ez-.088+.030*abs(u-.5)*2;z=zt+(zb-zt)*v;p,n=hray(a,z);e=min(1,v/.05,(1-v)/.07,u/.05,(1-u)/.05)
    q=math.hypot(((u*9+.5*(int(v*5)%2))%1)-.5,((v*5)%1)-.5)
    return p+n*(-.003+e*(.0085+.0045*(1-min(1,q*1.9))**.7+.0010*math.cos(q*34)))
hh_=grid('hairb',hairf,110,60,False,K['hairc']);recalc(hh_);add(hh_,620,'head')
# ---- มงกุฎ: ครอบแนบศีรษะ + ชั้นเชิงบาตร + ยอด
CR=K['crown'];ZT=H-.040;cg='gold';cA=GOA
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
# ---- มงกุฎแต่ละองค์
CK=CR['kind'];hT=CR['h'];TZ=[]
if CK=='tier':
    nT=CR['tiers'];pf=[(1.0,-.012)];z=0
    for i in range(nT):
        st=hT*.52/nT*(1.15-.3*i/nT);r1=1.15*(1-i/nT*.78);r2=r1*.80;pf+=[(r1*.94,z),(r1,z+st*.12),(r1,z+st*.30),(r1*.90,z+st*.42),(r2*.92,z+st*.55),(r2*.86,z+st*.95)];TZ.append((r1,z+st*.30));z+=st
    r=pf[-1][0];hs=hT-z;pf+=[(r*1.12,z+.004),(r*1.02,z+hs*.10),(r*.62,z+hs*.20),(r*.74,z+hs*.26),(r*.46,z+hs*.38),(r*.52,z+hs*.43),(r*.24,z+hs*.62),(r*.10,z+hs*.84),(.012,z+hs),(.0,z+hs+.001)]
    GR=lambda i:(i-1)%6==1 and 1<=i<=nT*6;DK=lambda i:(i-1)%6 in(3,4,5) and 1<=i<=nT*6
elif CK=='chada':   # ชฎายอดแหลมสูงเรียว
    P0=[(1.0,-.012),(1.08,0),(1.12,.010),(1.12,.020),(1.0,.028),(.94,.036),(1.0,.046),(1.0,.054),(.86,.064),(.80,.078),(.85,.088),(.85,.095),(.70,.106),(.62,.126),(.66,.136),(.66,.142),(.52,.154),(.45,.178),(.48,.187),(.48,.192),(.37,.204),(.31,.232),(.335,.241),(.335,.246),(.24,.258),(.175,.296),(.115,.334),(.055,.368),(.012,.389),(0,.390)]
    pf=[(r,z*hT/.39) for r,z in P0];GR=lambda i:i in(2,6,10,14,18,22);DK=lambda i:i in(4,8,9,12,13,16,17,20,21)
else:   # มงกุฎเงินทรงดอกบัวตูม ยอดจันทร์เสี้ยวและรัศมี
    P0=[(1.0,-.012),(1.08,0),(1.12,.010),(1.12,.021),(1.0,.030),(.95,.040),(1.0,.052),(.99,.075),(.88,.098),(.72,.113),(.60,.120),(.64,.129),(.64,.136),(.50,.144),(.47,.156),(.44,.172),(.32,.186),(.22,.193),(.25,.200),(.25,.205),(.13,.212),(.09,.226),(.0,.228)]
    pf=P0;GR=lambda i:i in(2,11,18);DK=lambda i:i in(4,5,9,13,16)
def tierf(u,v):
    t=v*(len(pf)-1);i=min(len(pf)-2,int(t));k_=t-i;r_=pf[i][0]*(1-k_)+pf[i+1][0]*k_;z_=pf[i][1]*(1-k_)+pf[i+1][1]*k_;a=u*TAU;r_*=1+(.018 if CK!='ray' else (.045 if .035<z_<.112 else .014))*math.cos(a*(16 if CK!='ray' else 12));return V((math.sin(a)*r_*RX,cyt-math.cos(a)*r_*RY,ZT+z_))
NVT=len(pf)*4+1;ti=grid('tiers',tierf,96,NVT,True,GOA);recalc(ti)
def tic(u,v):
    i=int(v*(len(pf)-1))
    if GR(i): return MT['gem'] if (u*24)%1<.5 else GOA
    return GOB if DK(i) else GOA
paint(ti,tic,NVT);mat_of(ti,'gold',{'tier':1550,'chada':1500,'ray':1300}[CK],'head')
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
nF=CR['flames'];R_ap=lambda a,z,o:V((0,cyh,z))+V((math.sin(a),-math.cos(a),0))*(hr_(a,z)+o)
for i in range(nF):   # กระจังหน้าเรียงบนกระบังหน้า
    j=i-(nF-1)/2;a=j*(1.95/(nF-1))*1.02;k_=1-abs(j)/((nF-1)/2);d=V((math.sin(a),-math.cos(a),0));leaf('fl%d'%i,V((d.x*RX*1.085,cyt+d.y*RY*1.085,ZT+.002)),d,(d.x*.10,d.y*.10,1),CR['fh']*(.62+.50*k_**1.5),.0165*(.8+.25*k_)*(1.12 if nF<9 else 1),'gold',GOB,GOA,70,lean=-.10*(j>0)+.10*(j<0),back=.10,gem=MT['gem'])
if CR['rim']:
    for t,(r1,z1) in enumerate(TZ[:4]):
        n_=max(6,CR['rim']-t*1)
        for i in range(n_):
            a=(i+.5*(t%2))/n_*TAU;d=V((math.sin(a),-math.cos(a),0));leaf('rf%d_%d'%(t,i),V((d.x*r1*RX*.97,cyt+d.y*r1*RY*.97,ZT+z1-.002)),d,(d.x*.35,d.y*.35,1),.030*(1-t*.13),.0095*(1-t*.12),'gold',GOB,GOA,20,back=-.10)
if CK=='ray':   # ยอด: ดวงกลมในจันทร์เสี้ยว มีรัศมีเงินแผ่
    C0=V((0,cyt,ZT+.262));FW=V((0,-1,0))
    def disc(u,v): f=v*math.pi;return C0+V((math.cos(u*TAU)*math.sin(f)*.0165,-math.cos(f)*.011,math.sin(u*TAU)*math.sin(f)*.0165))
    o=grid('sun',disc,24,12,True,MT['gem2']);recalc(o);mat_of(o,'gold',160,'head')
    def cres(u,v):   # จันทร์เสี้ยวหงาย
        a=-math.pi/2+(v-.5)*math.radians(236);w=.0088*math.cos((v-.5)*math.pi)**.75+.0004;R_=.0305-w*.25;q=u*TAU;r_=R_+math.cos(q)*w;return C0+V((math.cos(a)*r_,math.sin(q)*w*.62,math.sin(a)*r_))
    o=grid('moon',cres,14,40,True,GOA);recalc(o);mat_of(o,'gold',300,'head')
    for i in range(7):
        an=math.radians(90+(i-3)*25);d=V((math.cos(an),0,math.sin(an)));L_=(.050 if i%2 else .034)*(1.25 if i==3 else 1);leaf('ry%d'%i,C0+d*.0150,FW,d,L_,.0052,'gold',GOB,GOA,36)
    for i in range(13):   # รัศมีรอบมงกุฎ แผ่เป็นวงเหมือนแสงเช้า
        a=math.radians((i-6)*19);d=V((math.sin(a),-math.cos(a),0));l_=.074 if i%2==0 else .050;leaf('sr%d'%i,V((d.x*RX*.97,cyt+d.y*RY*.97,ZT+.050)),d,(d.x*.40,d.y*.40,1),l_,.0092,'gold',GOA,GOB,34,back=-.05)
# กรรเจียกจร: เปลวหลังใบหูกวาดขึ้น + ตุ้มหู
for s in(1,-1):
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
def hulltab(objs,z0,z1,n=60,extra=.012):
    AP=[v.co for o in objs for v in o.data.vertices];tb=np.array([hullr([p for p in AP if abs(p.z-(z0+(z1-z0)*i/(n-1)))<extra],CY,NT) for i in range(n)])
    tb=np.apply_along_axis(lambda c:np.convolve(np.pad(c,24,'wrap'),kt,'valid'),1,tb);k3=np.exp(-.5*(np.arange(-6,7)/2.5)**2);k3/=k3.sum();tb=np.apply_along_axis(lambda c:np.convolve(np.pad(c,6,'edge'),k3,'valid'),0,tb)
    def g(t,z):
        a=(t%1)*NT;i=int(a)%NT;f=a-int(a);b=max(0,min(n-1.001,(z-z0)/(z1-z0)*(n-1)));j=int(b);q=b-j;h=lambda jj:tb[jj][i]*(1-f)+tb[jj][(i+1)%NT]*f;return h(j)*(1-q)+h(j+1)*q
    return g
# ---- ผ้านุ่งยาวจรดข้อเท้า
P1,P2_,ED=K['panel'],K['panel2'],K['edge'];Z0=AN+.045
sk=longskirt(Z0,PV+.12,.013,K['pants'],FS=.85,seed=3,edge=.05,bands=((0,.022,ED),(.022,.095,K['hem']),(.095,.112,ED)),tri=4300)
for v in sk.data.vertices: k_=1+.13*ss(PV-.02,Z0,v.co.z);v.co.x*=k_;v.co.y=CY+(v.co.y-CY)*k_
jk=None
if K.get('jacket'):   # เสื้อทรงเข้ารูป ลายพุ่มทอง
    jk=top('jk',.30 if YK else .60,.0085,K['jacket'],PV+.085,trim='c08a2a' if YK else 'aab0cc',neck=.082,fold=.35,tri=2600)
    if YK:
        ribbon('plk',([(0,PV+.10),(0,NK.z-.10)],None),.046,K['jtrim'],bvh([jk]),th=.0035,off=.002,tri=260,edgecol=ED)
HT_=hulltab([sk],Z0,PV+.11,n=100)
SKW='skirt'
# ---- กรองคอ
KOF=.0145 if jk else 0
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
        v_.co=p;h=B_.find_nearest(v_.co);dd=(v_.co-h[0]).dot(h[1]);j=qn%NV;mn=KOF+.0042 if 1<j<NV-2 else KOF-.002
        if dd<mn: v_.co+=h[1]*(mn-dd)
    o.data.update();return mat_of(o,'gold',tri,'body')
_nb2=mk('nohead2',PC,[f for f in F if not any(dom[i]=='head' or (dom[i]=='neck_01' and PC[i].z>NK.z+.055) for i in f)]);_nb2.hide_render=True;_nb2.hide_set(True);_bB=bodyB;bodyB=lambda *o:bvh([_nb2]+list(o));karb(K['karb'][0],K['karb'][1],.17,22,5 if YK else 4,1,1300,off=.0045+KOF);bodyB=_bB
# ---- ดอกประดับ
def rosette(name,c,n,R0,sz,part,gem,up=V((0,0,1)),pet=8,dome=.010,tri=160):
    n=V(n).normalized();e2=(up-n*up.dot(n)).normalized();e1=e2.cross(n)
    def f(u,v): a=u*TAU;r_=R0*v*(1+.13*math.cos(a*pet)*ss(.5,1,v));h=dome*(1-v*v)**.5*(1+.0)+.0035*crease(v*2.5)*(v>.4) if v<.98 else -.003;return c+e1*(math.sin(a)*r_)+e2*(math.cos(a)*r_*sz)+n*h
    o=grid(name,f,pet*6,14,True,GOA);recalc(o);paint(o,lambda u,v:gem if v<.40 else (GOB if .46<v<.62 else None),14);bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5);bm.to_mesh(o.data);bm.free();return mat_of(o,'gold',tri,part)
def tongue(name,tc,w0,w1,z1,z0,off,col,edge,tri=420,tip=.28,mot=None,nu=34,nv=64,fold=.004,eg=.0085,flare=0):
    hw=lambda v:max(.0015,(w0+(w1-w0)*v)/2*(1 if v<1-tip else max(0,math.cos((v-1+tip)/tip*math.pi/2))**.62))
    def f(u,v):
        z=z1+(z0-z1)*v;x=(u-.5)*2;y=x*hw(v);r=HT_(tc,z);r=HT_(tc+y/(r*TAU),z)+off+fold*math.cos(x*math.pi*2.0)*ss(.05,.4,v)+.012*ss(.35,1,v)*v+flare*ss(.45,1,v)*v;t=tc+y/(r*TAU);return V((math.sin(t*TAU)*r,CY-math.cos(t*TAU)*r,z))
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
    return add(o,tri,'skirt')
zb_=PV+.105;LP_=(KN-AN)
for s in(1,-1):
    tongue('hng%d'%s,s*.150,.050,.085,zb_,KN-.42*LP_,.010,K.get('sash',P2_),ED,tri=330,tip=.16,flare=.020)        # ชายผ้าห้อยข้าง
    tongue('sidf%d'%s,s*.082,.080,.112,zb_,KN-.02,.017,P2_,ED,mot=ED,tri=330,flare=.018)
    tongue('sidb%d'%s,s*.285,.095,.140,zb_,KN+.03,.011,P1,ED,mot=ED,tri=330,flare=.030)
tongue('fr2',0,.105,.140,zb_,AN+.34*LP_,.021,P2_ if not YK else P1,ED,mot=None,tri=420)
tongue('fr1',0,.080,.094,zb_,KN-.18*LP_,.028,P1 if not YK else K['pants'],ED,mot=ED,tri=380)
tongue('bk1',.5,.085,.120,zb_,KN-.25*LP_,.012,P1,ED,mot=ED,tri=360)
bl=band('belt',PV+.078,PV+.150,GOA,[o for o in cloth if o.name[:3] in('ski','jk','sid','fr1','fr2','bk1','hng')],wr=.0,bodyonly=True,tri=1100,thk=.011);cloth.remove(bl);NVB=48;ca=bl.data.color_attributes['Col']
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
    ring('ab',*((.40,.62,.0050) if not jk else ((.36,.62,.0050) if YK else (.50,.66,.0150))),s)
    if not K.get('iron'): ring('wr',1.42 if YK else 1.68,1.93,.0035,s,rings=6 if YK else 4)
    else: ring('wr',1.80,1.94,.0045,s,rings=2)
    k=1 if s=='l' else -1;c0=J['upperarm_'+s].lerp(J['lowerarm_'+s],.52);h=ARMB[s].ray_cast(c0+V((k*.2,-.03,0)),V((-k,.15,0)).normalized())
    if h[0]: rosette('ar'+s,h[0]+V((k*.006,-.001,0)),(k,-.15,0),.024,1.45,'@upperarm_'+s,MT['gem'],pet=6,dome=.008,tri=110)
    c=J['calf_'+s];f__=J['foot_'+s];L_=lambda z:c.lerp(f__,(c.z-z)/(c.z-f__.z))
    for nm,z1,z0,off,rg in(('ank',AN+.040,AN+.004,.0035,2),):
        gg='gold' if nm=='ank' or K['cuff']=='gold' else 'iron';ringgrid(nm+s,L_(z1),L_(z0),off,GOA if gg=='gold' else IR,R0=.105,RM=.085,rings=rg,rel=.0045,tri=300);o=gold.pop();paint(o,lambda u,v:(MT['gem'] if abs(v-.5)<.12 and (u*12)%1<.5 else (GOB if abs((v*rg)%1-.5)<.18 else None)) if gg=='gold' else (GOA if v<.18 or v>.82 else None),22);mat_of(o,gg,170,'@calf_'+s)
if K.get('ep'):
    # อินทรธนู: เปลวบนบ่า
    for s in(1,-1):
        q='l' if s>0 else 'r';a0=J['upperarm_'+q]
        for i,(dx,dy,l,w,ux) in enumerate(((.010,-.004,.115,.032,1.25),(-.004,-.026,.080,.026,.80),(-.002,.030,.090,.026,.95))):
            p=V((a0.x+s*dx,a0.y+dy,a0.z+.2));h=bb.ray_cast(p,V((0,0,-1)));b_=h[0] if h[0] else a0;leaf('ep%s%d'%(q,i),b_+V((-s*.018,0,-.006)),(-s*.30,-1+(dy>0)*2,.35),(s*ux,dy*3,.70),l*K['ep'],w*K['ep'],'gold',GOB,GOA,120,'@clavicle_'+q,back=-.42,gem=MT['gem'])
xs=AL_.x-.062;_sb=bodyB() if jk is None else bvh([_nb,jk])
if K.get('sash') and not YK:   # ผ้าสะพายเฉียงบ่าซ้าย
    x=AL_.x-.060;sh_=ribbon('sabai',([(-AL_.x+.062,PV+.135),(x,NK.z-.050)],[(-AL_.x+.062,PV+.135),(x,NK.z-.050)]),.062,K['sash'],_sb,th=.0055,off=.002,ple=3,tri=1100,edgecol=ED);_sb=bvh([_nb,sh_])
if 1:
    for s in(1,-1):
        o=ribbon('sgw%d'%s,([(-s*(AL_.x-.075),PV+.098),(s*.012,NK.z-.235),(s*xs,NK.z-.060)],[(-s*(AL_.x-.075),PV+.098),(s*.012,NK.z-.235),(s*xs,NK.z-.060)]),.021,GOA,_sb,th=.0055,off=.003 if s>0 else .0065,tri=620,nu=20,n=60);cloth.remove(o);nv=300
        ca=o.data.color_attributes['Col']
        for i in range(20):
            for j in range(nv):
                x=i/19;w=(j/nv*62)%1;c=GOA if x<.26 or x>.74 or w<.18 else (MT['gem'] if int(j/nv*62)%2 else MT['gem2']);ca.data[i*nv+j].color=[*lin(c),1]
        mat_of(o,'gold',560,'body')
zc=NK.z-.232;h=_sb.ray_cast(V((0,-1,zc)),V((0,1,0)));rosette('tap',h[0]+V((0,-.012,0)),(0,-1,.05),.044 if not YK else .052,1.35,'@spine_03',MT['gem'],pet=8,dome=.015,tri=190)
# ---- อาวุธ: ปั้นในกรอบมือ แล้ววางเข้าอุ้งมือขวา (x=ปลายนิ้ว y=ไปทางนิ้วชี้ z=ออกจากฝ่ามือ)
hR=J['hand_r'];i1,p1=J['index_01_r'],J['pinky_01_r'];km=(i1+p1)/2;gd=(km-hR).normalized();ga=(i1-p1);ga=(ga-gd*ga.dot(gd)).normalized();gn=gd.cross(ga).normalized();th=J['thumb_02_r']-hR;gn=gn if gn.dot(th)>0 else -gn
RH=dict(club=.0155,vajra=.0135).get(PRP,.0135)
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
ZCL=PV+.11
# ---- ของประจำองค์
GML=lambda x,y,z:GC_+gd*x+ga*y+gn*z
if PRP=='club':   # กระบองยาวตั้งพื้น: ด้ามบน ลำเป็นเหลี่ยมประดับแก้ว ปลายล่างเรียวจรดพื้น
    yb=-(ZCL-.004)
    wtube('chandle',[(.0150,-.075),(.0158,-.05),(.0155,.0),(.0155,.10),(.0162,.155)],GOB,'gold',200,n=16,ridge=.05,rn=8,colf=lambda u,v:GOA if (v*13)%1<.45 else 'a02028')
    wtube('cpom',[(.0150,.146),(.024,.150),(.028,.158),(.022,.168),(.030,.180),(.037,.196),(.035,.212),(.024,.226),(.026,.232),(.015,.246),(.008,.266),(.003,.290),(.0,.292)],GOA,'gold',420,n=32,ridge=.05,colf=lambda u,v:MT['gem'] if .42<v<.54 and (u*8)%1<.55 else (GOB if .56<v<.62 else None))
    pb=[(.0150,-.070),(.026,-.078),(.034,-.088),(.026,-.100),(.030,-.112),(.043,-.130),(.047,-.150),(.036,-.166)];n_=9;y0,y1=-.172,yb+.115
    for i in range(n_):   # ปล้องลดหลั่นลงปลาย
        t=i/n_;ya=y0+(y1-y0)*t;yc=y0+(y1-y0)*(t+1/n_);R_=.050-.021*t;L_=ya-yc;pb+=[(R_*.80,ya),(R_*1.10,ya-L_*.07),(R_*1.10,ya-L_*.15),(R_*.86,ya-L_*.22),(R_*.94,ya-L_*.55),(R_*.82,ya-L_*.96)]
    pb+=[(.022,yb+.112),(.033,yb+.100),(.033,yb+.090),(.022,yb+.078),(.027,yb+.050),(.020,yb+.022),(.010,yb+.002),(.0,yb)]
    nb=len(pb)-1
    def cbc(u,v):
        i=int(v*nb)-8
        if 0<=i<n_*6:
            q=i%6
            if q in(1,): return MT['gem'] if (u*12)%1<.5 else GOA
            if q in(3,4): x=(u*8+.5)%1;k_=(v*nb-8-(i//6)*6-3)/2;return GOA if abs(x-.5)<.10 else (MT['gem2'] if abs(x-.5)+abs(k_-.5)*.0>.10 and (i//6)%2 else ('b0182c' if abs(x-.5)>.10 else GOA))
        return None
    wtube('cbody',pb,GOA,'gold',2300,n=48,ridge=.045,rn=8,colf=cbc)
elif PRP=='vajra':   # วชิระสองปลาย ปลายกลีบสี่แฉกงุ้มเข้าหาแกน
    wtube('vgrip',[(.0,-.050),(.020,-.049),(.021,-.043),(.0145,-.036),(.0120,-.022),(.0135,-.012),(.0155,0),(.0135,.012),(.0120,.022),(.0145,.036),(.021,.043),(.020,.049),(.0,.050)],GOA,'gold',420,n=24,ridge=.05,rn=8)
    for sg in(1,-1):
        wtube('vb%d'%sg,[(.012,sg*.046),(.027,sg*.054),(.031,sg*.063),(.024,sg*.074),(.017,sg*.080),(.010,sg*.088),(.0065,sg*.120),(.0085,sg*.150),(.0060,sg*.176),(.0,sg*.200)],GOA,'gold',260,n=24,ridge=.10,rn=8,colf=lambda u,v:MT['gem'] if .16<v<.26 and (u*8)%1<.5 else None)
        for j in range(4):
            a=(j+.5)/4*TAU;ca,sa=math.cos(a),math.sin(a);q=smoothpath([GM(ca*r,sg*y,sa*r) for r,y in((.014,.066),(.033,.082),(.044,.108),(.041,.136),(.026,.162),(.010,.182))],30);out=(gx*ca+gz*sa).normalized()
            strand('vp%d%d'%(sg,j),q,[out]*30,lambda v:.0068*(1-.55*v)+.0002,lambda v:.0072*(1-.6*v)*(1+.18*math.cos(v*22)*(v<.8))+.0002,GOA,150,part='@hand_r',k=10,g='gold')
else:   # ดวงแก้วลอยเหนือฝ่ามือ
    OR_=.054;OC=hR+gd*.088+gn*(.056+OR_)
    def sphm(name,R_,nu,nv):
        vs=[];uvs=[]
        for i in range(nu+1):
            for j in range(nv+1): a=i/nu*TAU;f=j/nv*math.pi;vs.append(OC+V((math.cos(a)*math.sin(f),math.sin(a)*math.sin(f),math.cos(f)))*R_);uvs.append((i/nu,j/nv))
        fs=[[i*(nv+1)+j,i*(nv+1)+j+1,(i+1)*(nv+1)+j+1,(i+1)*(nv+1)+j] for i in range(nu) for j in range(nv)];o=mk(name,vs,fs,uvs,fs);g=o.vertex_groups.new(name='hand_r');g.add(range(len(vs)),1,'REPLACE');[setattr(p,'use_smooth',True) for p in o.data.polygons];orb.append(o)
    sphm('orbeye',OR_,32,18);sphm('auraeye',OR_*1.24,20,12);r_e1=(gn*.98-gd*.20).normalized();r_n=r_e1.cross(ga).normalized();RO=OR_*1.40
    def ringf(u,v): a=u*TAU;q=v*TAU;d=r_e1*math.cos(a)+ga*math.sin(a);return OC+d*(RO+math.cos(q)*.0036)+r_n*(math.sin(q)*.0036)
    o=grid('oring',ringf,64,9,True,GOA);recalc(o);mat_of(o,'gold',380,'@hand_r')
    for i in range(11):   # รัศมีเงินรอบดวงแก้ว เฉพาะครึ่งบน
        a=math.radians((i-5)*23);d=r_e1*math.cos(a)+ga*math.sin(a);leaf('or%d'%i,OC+d*RO,r_n if r_n.dot(gd)>0 else -r_n,d,.024 if i%2 else .038,.0056,'gold',GOB,GOA,24,part='@hand_r')
# รวมจุดซ้อนที่ปลายแหลม
for o in gold:
    bm=bmesh.new();bm.from_mesh(o.data);n0=len(bm.verts);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=2e-5)
    if len(bm.verts)<n0: bmesh.ops.dissolve_degenerate(bm,edges=bm.edges,dist=1e-6);bm.to_mesh(o.data)
    bm.free();[setattr(p,'use_smooth',True) for p in o.data.polygons]
