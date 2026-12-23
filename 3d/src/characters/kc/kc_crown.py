# มงกุฎบัวเหล็ก (ขุม 5) · ผมเปลวไฟกับกะบังทอง (ขุม 6) · หมวกเหล็กหนาม (ขุม 7)
ZT=H-.040
def capband(name,zl,h,off,rel=.0035,tri=420,gem=26,cc=None):   # กระบังหน้ารอบศีรษะ
    def f(u,v):
        a=u*TAU;z=zl(a)+h*v;e=min(1,v/.10,(1-v)/.10);r=hr_(a,z)+(-.004)*(1-e)+e*(off+rel*(crease(v*3)*.8+(.8*crease(u*gem) if .34<v<.66 else 0)));return V((math.sin(a)*r,cyh-math.cos(a)*r,z))
    o=grid(name,f,180,16,True,GOA);m=o.modifiers.new('s','SMOOTH');m.factor=.3;m.iterations=1;bake_mod(o);recalc(o);paint(o,cc or (lambda u,v:(MT['gem'] if (u*gem)%1<.45 else (MT['gem2'] if (u*gem)%1<.55 else GOB)) if .36<v<.64 else None),16);return mat_of(o,'gold',tri,'head')
def shellcap(name,zl,off,tri,g,col,colf=None,ridges=0,NU=120,NV=34):
    """ครอบศีรษะปิดบน"""
    def f(u,v):
        a=u*TAU;zb=zl(a);d=V((math.sin(a),-math.cos(a),0));c0=V((0,cyh,ez+.020));p0=c0+V((0,0,zb-ez-.020))
        el=v*math.pi/2;o_=V((0,cyh,zb+(ez+.045-zb)*ss(0,.5,v)));dd=(d*math.cos(el)+V((0,0,1))*math.sin(el)).normalized();h=HBV.ray_cast(o_+dd*.34,-dd);p=h[0] if h[0] else o_+dd*.09;e=ss(0,.05,v);return p+dd*(-.004*(1-e)+e*(off+ridges*crease(u*12)*(1-v)**.4*ss(.1,.3,v)))
    o=grid(name,f,NU,NV,True,col);m=o.modifiers.new('s','SMOOTH');m.factor=.5;m.iterations=4;bake_mod(o);recalc(o)
    if colf: paint(o,colf,NV)
    return o if g is None else mat_of(o,g,tri,'head')
if CROWN=='lotus':
    zc_=lambda a:zlow(a);cap=shellcap('cap',zc_,.0065,600,'iron','30353a',ridges=.003);capband('cband',lambda a:zlow(a)-.001,.030,.0075)
    CX_=V((0,cyh,0));Rr=lambda a,z:hr_(a,min(z,H-.012))
    # ชั้นนอก-กลาง-ใน
    for t,(n_,z_,dr,L,w,a0,a1,ph) in enumerate(((10,H-.052,.004,.165,.043,18,84,0),(9,H-.036,-.012,.172,.041,4,46,.5),(7,H-.022,-.030,.150,.034,-4,18,.0))):
        for i in range(n_):
            a=(i+ph)/n_*TAU;d=V((math.sin(a),-math.cos(a),0));r=Rr(a,z_)+dr;petal('pt%d_%d'%(t,i),V((0,cyh,z_))+d*r,(0,0,1),d,L*(1+.05*math.cos(a)),w,'head',a0=a0,a1=a1,tri=(130,120,100)[t],tip=1.0)
    # เกสรและยอด
    lp=[(.052,-.020),(.056,.010),(.050,.030),(.040,.044),(.030,.052),(.034,.060),(.022,.078),(.026,.086),(.015,.112),(.020,.122),(.013,.150),(.008,.180),(.005,.205),(.0005,.232)]
    lathe('spire',lp,V((0,cyh,H-.010)),GOA,n=16,tri=700,ridge=.05);o=gold.pop();mat_of(o,'gold',700,'head');paint(o,lambda u,v:MT['gem'] if .10<v<.22 and (u*10)%1<.5 else (GOB if .22<v<.36 else None),max(24,len(lp)*5))
    for i in range(7):
        j=i-3;a=j*.30;k_=1-abs(j)/3;d=V((math.sin(a),-math.cos(a),0));petal('fl%d'%i,R_ap(a,zlow(a)+.024,.008),(0,0,1),d,.040+.024*k_,.0125+.004*k_,'head',a0=0,a1=22,g='gold',tri=70,base=GOB,mid=MT['gem'],rim=GOA,th=.0028,nv=11,nu=7)
elif CROWN=='flame':
    # หนังศีรษะเรืองไฟ + กะบังหน้าทองบาง
    zn=lambda a:zlow(a) if abs(math.degrees((a+math.pi)%TAU-math.pi))<112 else zlow(a)-.085*ss(112,138,abs(math.degrees((a+math.pi)%TAU-math.pi)))
    o=shellcap('scalp',zn,.007,0,None,'ff7a10',NU=44,NV=14);vs=[v.co.copy() for v in o.data.vertices];fs=[list(p.vertices) for p in o.data.polygons];bpy.data.objects.remove(o);NVs=14;addglow('scalp_',vs,fs,[(.25+.12*math.sin(i//NVs*.9),.50+.12*math.sin(i//NVs*1.7+(i%NVs)*.5)) for i in range(len(vs))],'head')
    capband('cband',lambda a:zlow(a)+.004,.019,.0085,rel=.0028,tri=360,gem=30)
    for i in range(3):
        j=i-1;a=j*.27;d=V((math.sin(a),-math.cos(a),0));leaf('fl%d'%i,R_ap(a,zlow(a)+.018,.012),d,(d.x*.1,d.y*.1,1),.052-.018*abs(j),.0155-.003*abs(j),'gold',GOB,GOA,90,lean=-.12*(j>0)+.12*(j<0),back=.08,gem=MT['gem'])
    def flm(i,a,el,L,W,out,sway,up=1.,bone=None):
        d=V((math.sin(a)*math.cos(el),-math.cos(a)*math.cos(el),math.sin(el)));o_=V((0,cyh,ez+.045));h=HBV.ray_cast(o_+d*.34,-d);b=(h[0] if h[0] else o_+d*.1)-d*.004;dh=V((math.sin(a),-math.cos(a),0));sd=V((math.cos(a),math.sin(a),0));N_=11;pts=[]
        for j in range(N_):
            v=j/(N_-1);r_=out*(math.sin(min(1,v*1.25)*math.pi*.5)-.55*v*v);pts.append(b+d*(L*.16*math.sin(v*math.pi*.5))+dh*(L*r_)+V((0,0,up*L*(v**1.12)))+sd*(sway*L*math.sin(v*math.pi*1.55)*(.35+.65*v)))
        # แผ่นปอยหันด้านกว้างออกข้างหน้า
        n=(dh*.75+V((0,-.8,0))).normalized();lock('lk%d'%i,pts,[n]*N_,W,.55,bone or FLB[i%3],ns=6)
    q=0;R_=np.random.default_rng(5);U=lambda a,b:float(R_.uniform(a,b))
    for i in range(9): j=i-4;flm(q,j*.36,.62,.115+.030*(1-abs(j)/4),.0165,.30,(-1)**i*.16);q+=1
    for i in range(12): a=(i+.5)/12*TAU;flm(q,a,.88,U(.165,.205),.0215,.42,(-1)**i*.17);q+=1
    for i in range(8): a=i/8*TAU+.2;flm(q,a,1.18,U(.215,.255),.0235,.26,(-1)**i*.15);q+=1
    flm(q,0,1.50,.300,.0260,.05,.14);q+=1;flm(q,.9,1.42,.262,.0230,.12,-.16);q+=1;flm(q,-.9,1.42,.250,.0230,.12,.18);q+=1
    for r in range(3):
        for i in range(6): a=math.pi+(i-2.5)*.36+(.18 if r%2 else 0);flm(q,a,-.05-.33*r,.115-.012*r,.0205-.002*r,.66,(-1)**i*.12,up=(.72,.55,.20)[r]);q+=1
    for s in(1,-1):
        for r in range(2): flm(q,s*(1.98+.12*r),.25-.32*r,.110,.0160,.70,s*.10,up=.85);q+=1
elif CROWN=='helm':
    aa=lambda a:abs(math.degrees((a+math.pi)%TAU-math.pi));zh=lambda a:ez+float(np.interp(aa(a),[0,14,40,66,84,112,128,180],[.030,.046,.052,.046,.040,.036,-.050,-.075]))
    cap=shellcap('cap',zh,.0105,1500,'iron',IR,colf=lambda u,v:GOA if v<.055 else ('26282b' if v<.09 else None),ridges=.0035)
    capband('cband',lambda a:zh(a)+.004,.022,.0125,tri=460,gem=22)
    # สันกลางหมวกและยอดหนาม
    def crest(u,v):
        th=.62+v*1.75;d=V((0,-math.cos(th),math.sin(th)));o_=V((0,cyh,ez+.045));h=HBV.ray_cast(o_+d*.34,-d);p=h[0] if h[0] else o_+d*.1;a=u*TAU;e=min(1,v/.06,(1-v)/.06);return p+d*(.010+.0175*e*max(0,math.sin(a)))+V((math.cos(a)*.0085,0,0))
    o=grid('crest',crest,12,40,True,GOB);recalc(o);paint(o,lambda u,v:GOA if abs(u-.25)<.09 else None,40);mat_of(o,'gold',260,'head')
    def hp(a,el,off=.010): d=V((math.sin(a)*math.cos(el),-math.cos(a)*math.cos(el),math.sin(el)));o_=V((0,cyh,ez+.045));h=HBV.ray_cast(o_+d*.34,-d);return (h[0] if h[0] else o_+d*.1)+d*off,d
    for i,(a,el,L,r) in enumerate([(0,1.50,.170,.0155)]+[(s*x,e,l,w) for s in(1,-1) for x,e,l,w in((.30,.50,.070,.0095),(.78,.56,.088,.0110),(1.28,.62,.112,.0125),(1.85,.66,.100,.0120),(2.45,.60,.085,.0110),(.62,1.05,.095,.0110),(1.75,1.08,.105,.0115),(2.75,1.02,.080,.0105))]+[(math.pi,.15,.070,.010),(2.7,-.05,.060,.009),(-2.7,-.05,.060,.009)]):
        p,d=hp(a,el);spike('hs%d'%i,p,(d+V((0,0,.45))).normalized(),L,r,'head',k=8,bend=(0,0,L*.16))
