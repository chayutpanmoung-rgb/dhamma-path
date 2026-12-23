# ชิ้นส่วนเทพ: ยืมฟังก์ชันจาก boss_parts.py เป็นช่วง ๆ แล้วปั้นชุด ชฎา และของถือใหม่
_B=open(RR+'boss_parts.py').read()
def cut(a,b): i=_B.index(a);return _B[i:_B.index(b,i)]
exec(cut("MT=K['metal']","bw=K.get('brow_w'"))
def sarc(p): return math.atan2(p.x,-(p.y-cyh))*.088
sE=sarc(EC+V((0,-.012,0)));PA.pop('teeth');LD=KEY
def poly(o): return sum(len(p.vertices)-2 for p in o.data.polygons)
def fixn(o):
    bm=bmesh.new();bm.from_mesh(o.data)
    if bm.calc_volume(signed=True)<0: bmesh.ops.reverse_faces(bm,faces=bm.faces);bm.to_mesh(o.data)
    bm.free()
exec(cut("def leaf(name","nF=CR['flames']").replace(".22+v*.92",".17+v*.83").replace(".22+h_*.92",".17+h_*.83"));exec(cut("def rosette(name","# ---- สนับเพลา"))
R_ap=lambda a,z,o:V((0,cyh,z))+V((math.sin(a),-math.cos(a),0))*(hr_(a,z)+o)
def petal(name,c,out,up,h,w,c0,c1,tri,part='head',curl=.0,cup=.25,g='petal',nu=5,nv=None,rim=None,full=.62,th=.0013):
    """กลีบมน ไล่สีจากโคน c0 ไปปลาย c1 · curl>0 ปลายบานออก"""
    out=V(out).normalized();up=V(up);up=(up-out*up.dot(out)).normalized();sd=up.cross(out).normalized();W=lambda v:w*(math.sin(min(1,v/full)*math.pi/2) if v<full else math.cos((v-full)/(1-full)*math.pi/2)**.75)*(1-.0*v)+w*.16*(1-v)
    nv=nv or (6 if tri>=30 else 5)
    def f(u,v): x=(u-.5)*2;ww=W(v);return c+sd*(x*ww)+up*(h*v)+out*(curl*h*v*v-cup*ww*x*x)
    o=grid(name,f,nu,nv,False,c0);ca=o.data.color_attributes['Col']
    for i in range(nu):
        for j in range(nv): x=abs(i/(nu-1)-.5)*2;v=j/(nv-1);ca.data[i*nv+j].color=[*(lin(rim) if rim and (x>.72 or v>.90) else mixc(c0,c1,ss(.15,.95,v))),1]
    [setattr(p,'use_smooth',True) for p in o.data.polygons];n_=o.data.polygons[len(o.data.polygons)//2].normal
    if n_.dot(out)<0: bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.reverse_faces(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free()
    return mat_of(o,g,10**6,part)
def bloom(name,c,ax,R,rows,part,g='petal',ctr=None,tri=30,th=.0013):
    """ดอกไม้: rows=[(จำนวนกลีบ มุมบานองศา ความยาว ครึ่งกว้าง สีโคน สีปลาย เฟส)]"""
    ax=V(ax).normalized();e1=ax.cross(V((.31,.2,.93)) if abs(ax.z)<.9 else V((0,1,0))).normalized();e2=ax.cross(e1)
    for r_,(n,op,l,w,c0,c1,ph) in enumerate(rows):
        o_=math.radians(op)
        for i in range(n):
            a=(i+ph)/n*TAU;d=e1*math.cos(a)+e2*math.sin(a);up=(ax*math.cos(o_)+d*math.sin(o_));out=(d*math.cos(o_)-ax*math.sin(o_));petal('%s%d_%d'%(name,r_,i),c+d*(R*.06),out,up,l*R,w*R,c0,c1,tri,part,curl=.16,cup=-.35,g=g,th=th)
    if ctr:
        col,rr,gg=ctr
        def f(u,v): f_=v*math.pi;return c+ax*(rr*(.55-.75*math.cos(f_)))+(e1*math.cos(u*TAU)+e2*math.sin(u*TAU))*(rr*math.sin(f_))
        o=grid(name+'c',f,14,8,True,col);recalc(o);mat_of(o,gg,60,part)
# ---- ผมท้ายทอยใต้ชฎา
az=[0,35,65,95,125,180];zl_=[.050,.047,.038,.030,.014,.000]
zlow=lambda a:ez+float(np.interp(abs(math.degrees((a+math.pi)%TAU-math.pi)),az,zl_))
HAZ=[36,46,56,66,76,84,98,110,125,180];HZB=[.046,.034,.022,.004,-.012,.010,.012,-.030,-.058,-.080]
def hairf(u,v):
    x=(u-.5)*2;a=math.pi+x*math.radians(144);dg=180-abs(x)*144;zt=zlow(a)+.012;zb=ez+float(np.interp(dg,HAZ,HZB));zb=min(zb,zt-.004);z=zt+(zb-zt)*v;p,n=hray(a,z);d=(zt-zb)*(1-v);e=min(1,(d/.010 if v>.3 else 1),(1-abs(x))/.04);e=ss(0,1,max(0,e));return p+n*(-.0025+e*(.0056+.0011*abs(math.cos(a*23+v*1.5))**.6))
o=grid('hairb',hairf,220,34,False,K['hairc']);recalc(o);add(o,760,'head')
# ---- ชฎา: ครอบแนบศีรษะ + ชั้นเชิงบาตร + ยอด
exec(cut("CR=K['crown']","def leaf(name"))
def crownflame(n,span,z0,hh,w,tri=70,back=.10):
    for i in range(n):
        j=i-(n-1)/2;a=j*(span/(n-1));k_=1-abs(j)/((n-1)/2);d=V((math.sin(a),-math.cos(a),0));leaf('fl%d'%i,V((d.x*RX*1.085,cyt+d.y*RY*1.085,z0)),d,(d.x*.10,d.y*.10,1),hh*(.62+.50*k_**1.5),w*(.8+.25*k_),'gold',GOB,GOA,tri,lean=-.10*(j>0)+.10*(j<0),back=back,gem=MT['gem'])
def oncrown(a,r1,z): d=V((math.sin(a),-math.cos(a),0));return V((d.x*r1*RX,cyt+d.y*r1*RY,ZT+z)),d
if LD=='lord4':   # กลีบบัวซ้อนเป็นชั้น ปลายฟ้า ขอบทองอ่อน
    for t,(r1,z1) in enumerate([(1.10,-.004)]+TZ):
        n=(16,14,12,10,8)[t];h=(.058,.052,.046,.040,.036)[t];w=(.0205,.0190,.0170,.0150,.0130)[t]
        for i in range(n): c,d=oncrown((i+.5*(t%2))/n*TAU,r1*.985,z1);petal('cp%d_%d'%(t,i),c,d,(d.x*.30,d.y*.30,1),h,w,'d5e9f7','3a93db',30,curl=.42,cup=.22,rim='f2c65a',full=.55)
    c=V((0,cyt,ZT+hT-.088));bloom('ctop',c,(0,0,1),.050,[(6,22,1.0,.36,'d5e9f7','3a93db',0),(5,8,1.15,.34,'ffffff','8accf2',.5)],'head',tri=26)
    c,d=oncrown(0,1.10,.012);rosette('cfr',c+d*.006,d,.021,1.35,'head',MT['gem'],pet=6,dome=.008,tri=120)
elif LD=='lord5':   # ดอกไม้ไหว: ช่อดอกบนก้านทองรอบชฎา
    FL=lambda nm,c,d,R:bloom(nm,c,d,R,[(6,68,1.0,.40,'ffe9f0','f0508c',0),(5,40,.68,.30,'fff2d8','ff9cc0',.5)],'head',ctr=('ffcf5a',R*.24,'gold'),tri=22)
    for i in range(7): j=i-3;a=j*.40;c,d=oncrown(a,1.13,.004-.002*abs(j));FL('bf%d'%i,c+d*.004,(d.x,d.y,.25),(.027,.0215,.019,.017)[abs(j)])
    for i,(a,r0,zz,h,Rf) in enumerate(((0,.62,.080,.150,.036),(.62,.80,.045,.128,.030),(-.62,.80,.045,.128,.030),(1.25,.86,.030,.098,.027),(-1.25,.86,.030,.098,.027),(2.2,.80,.045,.110,.026),(-2.2,.80,.045,.110,.026))):
        c,d=oncrown(a,r0,zz);tp_=c+d*(.055 if i else .026)+V((0,0,h));q=smoothpath([c,c+d*.026+V((0,0,h*.45)),tp_],14);strand('st%d'%i,q,[d]*14,lambda v:.0030-.0012*v,lambda v:.0030-.0012*v,GOA,60,k=8,g='gold')
        FL('sf%d'%i,tp_,(d.x*1.0,d.y*1.0,.45),Rf)
        for s_ in(-1,1): leaf('sl%d%d'%(i,s_),q[6],d,(d.y*s_*.8,-d.x*s_*.8,.8),.030,.0075,'gold',GOB,GOA,24)
    c=V((0,cyt,ZT+hT-.012));FL('ftop',c,(0,-.25,1),.026)
else:   # มงกุฎสูงหลายชั้น เปลวทองรอบชั้น + พัดรัศมีด้านหลัง
    crownflame(9,2.0,ZT+.002,.066,.0165)
    for t,(r1,z1) in enumerate(TZ[:5]):
        n_=12-t*1
        for i in range(n_): c,d=oncrown((i+.5*(t%2))/n_*TAU,r1*.97,z1-.002);leaf('rf%d_%d'%(t,i),c,d,(d.x*.35,d.y*.35,1),.036*(1-t*.09),.0105*(1-t*.08),'gold',GOB,GOA,22,back=-.10)
    yb=cyh+.046;fc=V((0,yb,ez+.034));B0=V((0,1,.0));nr_=17
    for i in range(nr_):
        j=i-(nr_-1)/2;a=j/((nr_-1)/2)*math.radians(112);d=V((math.sin(a),.16,math.cos(a)));big=(i%2==0);L_=(.158 if big else .130)*(1+.16*math.cos(a));leaf('fan%d'%i,fc+V((math.sin(a)*.084,.005*(not big),math.cos(a)*.084)),(0,-1,.0),d,L_,.0290 if big else .0235,'gold','ffe6a6' if big else GOB,GOA,74 if big else 48,back=.05)
    for i in range(0,nr_,2): a=(i-(nr_-1)/2)/((nr_-1)/2)*math.radians(112);rosette('fr%d'%i,fc+V((math.sin(a)*.128,-.0045,math.cos(a)*.128)),(0,-1,0),.0125,1.0,'head',MT['gem'],pet=6,dome=.006,tri=56)
    def arc(u,v,R0=.092): a=(u-.5)*2*math.radians(116);b=v*TAU;r=R0+.012*math.cos(b);return fc+V((math.sin(a)*r,.0065*math.sin(b)+.002,math.cos(a)*r))
    o=grid('fanarc',arc,90,12,False,GOA);recalc(o);paint(o,lambda u,v:MT['gem'] if (u*21)%1<.42 else GOA,12);mat_of(o,'gold',420,'head')
# ---- กรรเจียกจรและตุ้มหู
_k=cut("for s in(1,-1):\n    a=s*math.radians(103)","# ---- กรองคอ")
if LD=='lord4': _k=_k.replace("GOB,240,k=16","GOB,220,k=16")
exec(_k)
# ---- ผ้านุ่งยาว เสื้อ
zs0=AN+.045;H1,H2=K['hem']
sk=longskirt(zs0,PV+.125,.013,K['pants'],FS=1.15,bands=((0,.022,K['edge']),(.022,.078,H1),(.078,.090,K['edge']),(.090,.118,K['tunic']),(.118,.128,K['edge'])),edge=.05,tri=3900)
tp=top('tunic',.66,lambda p:.0095+.004*ss(PV+.13,PV+.05,p.z)*(abs(p.x)<AL_.x+.02),K['tunic'],PV+.045,neck=.082,fold=.55,trim=K['edge'],tri=4000)
TB=bvh([tp]);TS=bvh([tp,sk])
HT_=None;exec(cut("def hulltab(objs","HT_=hulltab(["));HT_=hulltab([sk],AN+.02,PV+.11,n=80);exec(cut("def tongue(name","zb_=PV+.105"));zb_=PV+.105
_tg=tongue
def tongue(*a,**k): k.setdefault('nv',150);o=_tg(*a,**k);TRI[o.name]=(TRI[o.name][0],'skirt');return o
P1,P2_,ED=K['panel'],K['panel2'],K['edge'];BO_=[sk,tp]
if LD=='lord4':
    BO_+=[tongue('fr2',0,.120,.150,zb_,AN+.165,.010,P2_,ED,mot=P1,tri=420,eg=.007),tongue('fr1',0,.080,.092,zb_,AN+.300,.022,P1,ED,mot='f3ead0',tri=400,eg=.007),tongue('bk1',.5,.090,.110,zb_,AN+.30,.010,P1,ED,mot=P2_,tri=320,eg=.007)]
    for s in(1,-1): BO_.append(tongue('sidf%d'%s,s*.115,.060,.085,zb_,KN+.09,.012,'c9e6f8',ED,tri=260,eg=.006))
elif LD=='lord5':
    BO_+=[tongue('fr2',0,.150,.170,zb_,KN-.02,.010,P2_,ED,mot=ED,tri=420,eg=.007),tongue('fr1',0,.085,.080,zb_,AN+.14,.023,P1,ED,mot=P2_,tri=430,eg=.007),tongue('bk1',.5,.095,.115,zb_,KN-.06,.010,P1,ED,mot=P2_,tri=320,eg=.007)]
    for s in(1,-1): BO_+=[tongue('sidf%d'%s,s*.120,.075,.110,zb_,KN+.16,.012,P1,ED,mot=ED,tri=280,eg=.007),tongue('sidb%d'%s,s*.27,.080,.120,zb_,KN+.19,.010,P2_,ED,mot=ED,tri=280,eg=.007)]
else:
    BO_+=[tongue('fr2',0,.150,.190,zb_,AN+.19,.010,P2_,ED,mot=ED,tri=440,eg=.009),tongue('fr1',0,.095,.112,zb_,AN+.105,.023,P1,ED,mot=P2_,tri=440,eg=.009)]
    for s in(1,-1): BO_+=[tongue('sidf%d'%s,s*.125,.085,.120,zb_,KN+.07,.012,P1,ED,mot=ED,tri=300,eg=.009)]
_n0=[o.name[:3] for o in BO_]
exec(cut("bl=band('belt'","_bb0=bb;ARMB").replace("[o for o in cloth if o.name[:3] in('pan','sid','fr1','fr2','bk1')]","BO_"))
exec(cut("_bb0=bb;ARMB","for s in 'lr':\n    ring('ab'"))
# ---- ตัวแทนผิวนอกของเสื้อ: ใช้วางกรองคอและเครื่องอก
_nb2=mk('nohead2',PC,[f for f in F if not any(dom[i]=='head' or (dom[i]=='neck_01' and PC[i].z>NK.z+.055) for i in f)]);bmq=bmesh.new();bmq.from_mesh(_nb2.data);bmesh.ops.delete(bmq,geom=[v for v in bmq.verts if not v.link_faces],context='VERTS');bmesh.ops.triangulate(bmq,faces=bmq.faces);bmesh.ops.subdivide_edges(bmq,edges=bmq.edges,cuts=1,use_grid_fill=True);bmq.normal_update()
for v in bmq.verts:
    if v.co.z>PV+.08:
        h=TB.ray_cast(v.co+v.normal*.045,-v.normal,.06)
        if h[0]: v.co=h[0]+v.normal*.0012
for _ in range(3): bmesh.ops.smooth_vert(bmq,verts=[v for v in bmq.verts if v.co.z>PV+.08 and abs(v.co.x)<AL_.x+.02],factor=.35,use_axis_x=1,use_axis_y=1,use_axis_z=1)
bmq.to_mesh(_nb2.data);bmq.free();_nb2.hide_render=True;_nb2.hide_set(True);_bB=bodyB;PX=bvh([_nb2]);bodyB=lambda *o:bvh([_nb2]+list(o))
# ---- กำไล ปลอกแขน กำไลเท้า
NB_=cl=None
for s in 'lr':
    bb0_=ARMB[s];ARMB[s]=bvh([tp]) if 0 else bb0_
    ring('ab',.60,.735,.0125,s,rings=3,tri=230);ring('wr',1.62,1.92,.0035,s,rings=4,tri=230)
    k=1 if s=='l' else -1;c0=J['upperarm_'+s].lerp(J['lowerarm_'+s],.66);h=ARMB[s].ray_cast(c0+V((k*.2,-.03,0)),V((-k,.15,0)).normalized())
    if h[0]: rosette('ar'+s,h[0]+V((k*.0165,-.002,0)),(k,-.15,0),.021,1.35,'@upperarm_'+s,MT['gem'],pet=6,dome=.007,tri=100)
    c=J['calf_'+s];f__=J['foot_'+s];L_=lambda z:c.lerp(f__,(c.z-z)/(c.z-f__.z));ringgrid('ank'+s,L_(AN+.040),L_(AN+.004),.004,GOA,R0=.105,RM=.085,rings=2,rel=.004,tri=300);o=gold.pop();paint(o,lambda u,v:MT['gem'] if abs(v-.5)<.12 and (u*12)%1<.5 else None,22);mat_of(o,'gold',150,'@calf_'+s)
def frontpt(x,z,off=.0): h=bodyB().ray_cast(V((x,-1,z)),V((0,1,0)));return (h[0] if h[0] else V((x,-.1,z)))+V((0,-off,0)),(h[1] if h[0] else V((0,-1,0)))
xs=AL_.x-.062
_TF=[f for f in F if all(dom[i].split('_')[0] in('spine','clavicle','pelvis','thigh') for i in f)];_TBV=BVHTree.FromPolygons(PC,_TF)
def torsow(p):
    h=_TBV.find_nearest(p);w={};tot=0
    for i in _TF[h[2]]:
        k=1/((PC[i]-h[0]).length+1e-4);tot+=k
        for g in body.data.vertices[i].groups:
            n=body.vertex_groups[g.group].name
            if n.split('_')[0] in('spine','clavicle','pelvis','thigh'): w[n]=w.get(n,0)+k*g.weight
    t=sum(w.values()) or 1;return {n:x/t for n,x in w.items()}
def hangw(p):
    k=ss(PV+.16,PV+.02,p.z);a=torsow(p) if k<1 else {};b=skirtw(p) if k>0 else {};o={}
    for d_,q in((a,1-k),(b,k)):
        for n,x in d_.items(): o[n]=o.get(n,0)+x*q
    return o
def sangwan(w,cA,g1,g2,n=62):
    for s in(1,-1):
        o=ribbon('sgw%d'%s,([(-s*(AL_.x-.075),PV+.098),(s*.012,NK.z-.235),(s*xs,NK.z-.060)],[(-s*(AL_.x-.075),PV+.098),(s*.012,NK.z-.235),(s*xs,NK.z-.060)]),w,cA,TS,th=.0055,off=.003 if s>0 else .0065,tri=620,nu=20,n=60);cloth.remove(o);nv=300;ca=o.data.color_attributes['Col']
        for i in range(20):
            for j in range(nv): x=i/19;w_=(j/nv*n)%1;ca.data[i*nv+j].color=[*lin(GOA if x<.26 or x>.74 or w_<.18 else (g1 if int(j/nv*n)%2 else g2)),1]
        mat_of(o,'gold',560,hangw)
if LD=='lord4':   # ผ้าสะพายอัดกลีบขาวขอบทองอ่อน พาดบ่าซ้าย
    x=AL_.x-.050;sb=ribbon('sabai',([(-AL_.x+.060,PV+.135),(.030,NK.z-.190),(x,NK.z-.040)],[(x-.030,PV-.20),(x-.015,PV+.10),(x,NK.z-.040)]),.090,K['sash'],TS,th=.0065,off=.004,ple=5,tri=1500,edgecol=ED);TRI['sabai']=(1500,hangw)
    p,n=frontpt(.062,NK.z-.150,.016);rosette('tap',p,(.12,-1,.1),.030,1.25,'@spine_03',MT['gem'],pet=8,dome=.011,tri=150)
elif LD=='lord5':
    sangwan(.0185,GOA,MT['gem'],'ffd9e6');p,n=frontpt(0,NK.z-.232,.012);bloom('tap',p,(0,-1,.08),.050,[(8,72,1.0,.36,'ffe9f0','f0508c',0),(7,48,.72,.30,'fff2d8','ff8ab4',.5)],'@spine_03',ctr=('ffcf5a',.0125,'gold'),tri=30)
    for s in(1,-1):   # ดอกไม้บนบ่า
        q='l' if s>0 else 'r';a0=J['upperarm_'+q];h=TB.ray_cast(V((a0.x+s*.004,a0.y,a0.z+.2)),V((0,0,-1)));b_=h[0] if h[0] else a0;bloom('ep'+q,b_+V((0,0,.003)),(s*.55,-.25,.85),.050,[(7,70,1.0,.38,'ffe9f0','f0508c',0),(6,44,.70,.30,'fff2d8','ff9cc0',.5)],'@clavicle_'+q,ctr=('ffcf5a',.012,'gold'),tri=28)
else:
    sangwan(.022,GOA,MT['gem'],'ffe2a0');p,n=frontpt(0,NK.z-.232,.012);rosette('tap',p,(0,-1,.05),.050,1.35,'@spine_03',MT['gem'],pet=10,dome=.015,tri=200)
    for s in(1,-1):   # อินทรธนูปลายงอน
        q='l' if s>0 else 'r';a0=J['upperarm_'+q]
        for i,(dx,dy,l,w,ux) in enumerate(((.006,-.004,.105,.036,1.35),(-.006,-.030,.074,.026,.95),(-.004,.034,.080,.026,1.05))):
            h=TB.ray_cast(V((a0.x+s*dx,a0.y+dy,a0.z+.2)),V((0,0,-1)));b_=h[0] if h[0] else a0;leaf('ep%s%d'%(q,i),b_+V((-s*.022,0,-.002)),(-s*.30,-1+(dy>0)*2,.35),(s*ux,dy*3,.62),l,w,'gold',GOB,GOA,120,'@clavicle_'+q,back=-.40,gem=MT['gem'])
    # ผ้าคลุมบ่าสองชายด้านหลัง
    CB=bvh([tp,sk,bl]);zt_=AL_.z+.0;zb0=KN-.13;NV,NU=90,26
    for s in(1,-1):
        P_=np.zeros((NU,NV,3))
        for i in range(NU):
            u=i/(NU-1);yp=None
            for j in range(NV):
                v=j/(NV-1);z=(AL_.z+.02)+(zb0-AL_.z-.02)*v;x=s*((.040-.012*v)+(AL_.x-.030+.050*ss(.1,1,v))*u);h=None
                for k in range(10):
                    h=CB.ray_cast(V((x*(1-.05*k),.9,z)),V((0,-1,0)))
                    if h[0]: break
                y=(h[0].y if h[0] else (yp or .05))+.012
                if yp is not None: y=max(y,yp-.0010)
                yp=y;P_[i,j]=(x,y,z)
        for _ in range(8): q=np.pad(P_[...,1],1,'edge');P_[...,1]=np.maximum(P_[...,1],(q[1:-1,1:-1]*2+q[:-2,1:-1]+q[2:,1:-1]+q[1:-1,:-2]+q[1:-1,2:])/6)
        for i in range(NU):
            for j in range(NV): u,v=i/(NU-1),j/(NV-1);P_[i,j,1]+=(.0075*(1+math.sin(u*TAU*2.6+.6*math.sin(v*5)+s))*ss(.02,.35,v)+.010*v)
        # ขอบบนโค้งข้ามบ่ามาด้านหน้าเล็กน้อย ซ่อนใต้อินทรธนู
        def capef(u,v,P_=P_,s=s):
            a=u*(NU-1);i=min(NU-2,int(a));fa=a-i
            if v<.10:
                t=v/.10;e=P_[i,0]*(1-fa)+P_[i+1,0]*fa;y0=e[1];y=(AL_.y-.030)+(y0-AL_.y+.030)*t;h=PX.ray_cast(V((e[0],y,2.4)),V((0,0,-1)));z=(h[0].z if h[0] else e[2]);z=max(z,e[2]-.01) if t>.8 else z;g=(e[2]-z)*ss(.72,1,t);return V((e[0],y,z+g+.0085))
            b=(v-.10)/.90*(NV-1);j=min(NV-2,int(b));fb=b-j;q=(P_[i,j]*(1-fa)+P_[i+1,j]*fa)*(1-fb)+(P_[i,j+1]*(1-fa)+P_[i+1,j+1]*fa)*fb;return V(q.tolist())
        nu,nv=44,120;o=grid('cape%d'%s,capef,nu,nv,False,K['cape']);m=o.modifiers.new('s','SMOOTH');m.factor=.5;m.iterations=6;bake_mod(o);ca=o.data.color_attributes['Col']
        for i in range(nu):
            for j in range(nv):
                u,v=i/(nu-1),j/(nv-1);w_=.19;d=min(u,1-u)*w_;e=(1-v)*.80;dm=abs(((v*18)%1)-.5)*.044+abs(((u*4)%1)-.5)*w_/4*1.1
                c=K['edge'] if d<.008 or e<.012 or .058<e<.066 else (K['panel2'] if e<.058 and abs(((u*7)%1)-.5)+abs(e-.035)/.05<.42 else (K['capeb'] if e<.058 or dm<.0125 else None))
                if c: ca.data[i*nv+j].color=[*lin(c),1]
        solid(o,.0035);recalc(o);add(o,900,hangw)
exec(cut("def karb(r0","_nb2=mk('nohead2'"));karb(K['karb'][0]-.012,K['karb'][1],.17 if LD!='lord4' else .26,{'lord4':16,'lord5':20,'lord6':24}[LD],{'lord4':3,'lord5':3,'lord6':5}[LD],1,1200)
def liftout(o,mn=.0022,it=2):   # ดันจุดที่จมใต้เสื้อ ผ้าสะพาย หรือผ้าคลุม ขึ้นมา แล้วเกลี่ยรอยต่อ
    TT=bvh([tp]+[q for q in cloth if q.name[:4] in('saba','cape')])
    for k in range(it+1):
        if k:
            bm=bmesh.new();bm.from_mesh(o.data);bm.verts.ensure_lookup_table();mv_=[v for v in bm.verts if any(e.other_vert(v).index in UP_ or v.index in UP_ for e in v.link_edges)]
            for _ in range(5): bmesh.ops.smooth_vert(bm,verts=mv_,factor=.5,use_axis_x=1,use_axis_y=1,use_axis_z=1)
            bm.to_mesh(o.data);bm.free()
        UP_=set() if not k else UP_
        for v in o.data.vertices:
            h=PX.find_nearest(v.co);n=h[1];r=TT.ray_cast(v.co+n*.035,-n,.0349)
            if r[0] and r[1].dot(n)>.1: v.co=r[0]+n*mn;UP_.add(v.index)
    o.data.update()
liftout(gold[-1])
bodyB=_bB
# ---- กรอบมือและของถือ
exec(cut("hR=J['hand_r']","if K['weapon']=='sword':").replace("RH=.0138 if K['weapon']=='sword' else .0155","RH=K['rh']"))
GV=lambda x,y,z:gx*x+ga*y+gz*z
if K['weapon']=='lotus':
    ST_=lambda y:.030*math.sin((y+.36)*2.6)*1.0-.030*math.sin(.36*2.6)   # ก้านโค้งอ่อน ผ่านกลางอุ้งมือ
    y0_,y1_=-.36,.245
    def stem(u,v): y=y0_+(y1_-y0_)*v;a=u*TAU;r=.0066+.0012*math.cos(v*40)*.15+.0016*ss(.93,1,v);return GM(ST_(y)+math.cos(a)*r,y,math.sin(a)*r)
    o=grid('stem',stem,10,60,True,'5f9a58');recalc(o);paint(o,lambda u,v:mixc('4c8a50','9cc27a',v) and ('4f8d52' if v<.5 else '78ab66'),60);mat_of(o,'petal',340,'@hand_r')
    tp_=GM(ST_(y1_),y1_-.006,0);ax_=GV(-.10,1,.10);bloom('lot',tp_,ax_,.092,[(8,74,.98,.31,'fff2f6','ff6f9f',0),(8,50,1.05,.33,'fff6f9','ff6496',.5),(7,29,1.0,.32,'fffafc','ff86ae',.2),(5,12,.86,.30,'ffffff','ffb0ca',.6)],'@hand_r',ctr=('f2cf52',.017,'petal'),tri=46)
    # ดอกตูมเล็กบนก้านแยก
    b0=GM(ST_(.07),.07,0);b1=GM(ST_(.07)-.070,.170,.034);q=smoothpath([b0,GM(ST_(.07)-.030,.115,.010),b1],14);strand('stem2',q,[V((0,-1,0))]*14,lambda v:.0042,lambda v:.0042,'5f9a58',110,part='@hand_r',k=8,g='petal');bloom('bud',b1,GV(-.35,1,.1),.050,[(5,16,1.0,.34,'ffffff','ff7fae',0),(4,5,1.1,.32,'fff0f5','ff94ba',.5)],'@hand_r',tri=30)
elif K['weapon']=='sceptre':
    y0_,y1_=-.30,.44
    wtube('shaft',[(.0088,y0_)]+[(.0098,y0_+.03+(y1_-y0_-.03)*i/12) for i in range(13)],GOA,'gold',240,n=12,colf=lambda u,v:GOB if (v*26+u)%1<.22 else None)
    wtube('sfoot',[(.0,y0_-.050),(.007,y0_-.040),(.0165,y0_-.018),(.0125,y0_-.006),(.018,y0_+.004),(.009,y0_+.020)],GOA,'gold',110,n=16,ridge=.05)
    for i,y in enumerate((-.075,.075,.27)): wtube('bnd%d'%i,[(.0095,y-.016),(.0155,y-.010),(.018,y),(.0155,y+.010),(.0095,y+.016)],GOA,'gold',90,n=16,colf=lambda u,v:MT['gem'] if abs(v-.5)<.14 and (u*8)%1<.5 else None)
    wtube('shead',[(.010,y1_-.02),(.020,y1_-.010),(.026,y1_),(.018,y1_+.012),(.022,y1_+.026),(.030,y1_+.045),(.027,y1_+.066),(.015,y1_+.090),(.018,y1_+.098),(.010,y1_+.115),(.004,y1_+.165),(.0,y1_+.185)],GOA,'gold',360,n=24,ridge=.07,rn=8,colf=lambda u,v:MT['gem'] if .36<v<.52 and (u*8)%1<.55 else None)
    for i in range(6): a=i/6*TAU;d=GV(math.cos(a),0,math.sin(a));leaf('shl%d'%i,GM(math.cos(a)*.024,y1_-.002,math.sin(a)*.024),d,ga+d*.42,.062,.0135,'gold',GOB,GOA,40,'@hand_r',back=.30,gem=MT['gem'])
else:   # ของวิเศษโคจร: ปั้นไว้ข้างตัวรอบแกนตั้ง แล้วให้กระดูก orba orbb พาไปเหนือฝ่ามือ
    C0=V((-.75,0,1.2));bpy.context.view_layer.objects.active=arm;bpy.ops.object.mode_set(mode='EDIT')
    for n in('orba','orbb'): e_=arm.data.edit_bones.new(n);e_.head=C0;e_.tail=C0+V((0,0,.1));e_.parent=arm.data.edit_bones['Root']
    bpy.ops.object.mode_set(mode='OBJECT');K['xb']=['orba','orbb'];PC_=lambda a,r,z:C0+V((math.cos(a)*r,math.sin(a)*r,z))
    for i in range(4):   # พลอยเจียระไนเรืองแสง 4 เม็ด
        c=PC_(i/4*TAU,.108,.082);n=6;prof=[(.0,-.030),(.0210,.004),(.0140,.016),(.0,.018)]
        o=grid('jw%d'%i,lambda u,v,c=c:(lambda k:V((c.x+math.cos(u*TAU)*prof[k][0],c.y+math.sin(u*TAU)*prof[k][0],c.z+prof[k][1])))(int(round(v*3))),n,4,True,'ff3f86');recalc(o);mat_of(o,'gemp',60,'@orba')
        def tail(u,v,i=i): a=(i/4)*TAU+.20+v*1.05;r=.108+(u-.5)*.013*math.sin(min(1,v*1.0)*math.pi)**.5;return C0+V((math.cos(a)*r,math.sin(a)*r,.082+(u-.5)*.004))
        nu,nv=2,14;vs=[tail(a/(nu-1),b/(nv-1)) for a in range(nu) for b in range(nv)];uvs=[(1-b/(nv-1),.25+.5*a/(nu-1)) for a in range(nu) for b in range(nv)];fs=[[a*nv+b,(a+1)*nv+b,(a+1)*nv+b+1,a*nv+b+1] for a in range(nu-1) for b in range(nv-1)];o=mk('wnd%d'%i,vs,fs,uvs,fs);g_=o.vertex_groups.new(name='orba');g_.add(range(len(vs)),1,'REPLACE');wind.append(o)
    K['winda']=.95;bloom('obf',PC_(0,.082,.150),(.25,-.25,1),.046,[(6,66,1.0,.40,'ffffff','ff6fa4',0),(5,38,.70,.32,'fff2d8','ffb0cc',.5)],'@orbb',ctr=('ffcf5a',.011,'gold'),tri=30)
    c=PC_(math.pi,.082,.128)   # วิมานทองจิ๋ว: ฐานซ้อน เสา หลังคาซ้อนชั้น ยอดแหลม
    sq=lambda a,p=.30:1/(abs(math.cos(a))**(1/p)+abs(math.sin(a))**(1/p))**p
    pr=[(.0,-.004),(.034,-.004),(.034,.002),(.029,.003),(.029,.008),(.024,.009),(.024,.013),(.016,.013),(.016,.034),(.031,.034),(.030,.038),(.021,.049),(.025,.050),(.016,.062),(.019,.063),(.011,.076),(.0125,.078),(.005,.092),(.0065,.095),(.0025,.106),(.0,.130)]
    def pal(u,v): i=int(round(v*(len(pr)-1)));a=u*TAU;r=pr[i][0]*sq(a);return c+V((math.cos(a)*r,math.sin(a)*r,pr[i][1]))
    o=grid('pal',pal,24,len(pr),True,GOA);recalc(o);paint(o,lambda u,v:'f4699a' if int(round(v*(len(pr)-1))) in(10,12,14) else (GOB if int(round(v*(len(pr)-1))) in(7,8) else GOA),len(pr));mat_of(o,'gold',560,'@orbb')
    for i in range(4):
        a=i/4*TAU+math.pi/4
        for zz,r in((.036,.034),(.0505,.027)): d=V((math.cos(a),math.sin(a),0));leaf('pl%d%d'%(i,int(zz*1000)),c+d*r+V((0,0,zz)),d,(d.x*.4,d.y*.4,1),.014,.0042,'gold',GOA,GOA,12,'@orbb')
print('LORD tri est',sum(min(TRI[o.name][0],poly(o)) for o in gold),{g:sum(min(TRI[o.name][0],poly(o)) for o in gold if MATG.get(o.name)==g) for g in set(MATG.values())},'cloth',sum(TRI[o.name][0]*.72 for o in cloth))
