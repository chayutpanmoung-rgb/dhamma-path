# เกราะและบ่าของขุม 5 และ 7
EP=K.get('ep','leaf')
def shw(q,k=.55): return lambda p:{'clavicle_'+q:1-k,'upperarm_'+q:k}
if EP=='petal':
    for s in(1,-1):
        q='l' if s>0 else 'r';a0=J['upperarm_'+q];UP=V((s*.62,0,.78)).normalized();h=bb.ray_cast(a0+UP*.25,-UP);c=(h[0] if h[0] else a0+UP*.06)+UP*.002;SO=UP.cross(V((0,1,0))).normalized();SO=SO if SO.x*s>0 else -SO
        for t,(n_,L,w,a_0,a_1,sp_,z_,rr) in enumerate(((9,.160,.047,66,128,5.4,.002,.016),(6,.140,.038,26,84,4.6,.010,.006))):
            for i in range(n_):
                an=(i-(n_-1)/2)/(n_-1)*sp_;d=SO*math.cos(an)+V((0,1,0))*math.sin(an);petal('ep%s%d%d'%(q,t,i),c+d*rr+UP*z_,UP,d,L*(1-.12*abs(an)/2),w,shw(q,.45),a0=a_0,a1=a_1,tri=120,tip=1.0)
        lathe('epd'+q,[(.020,-.004),(.022,.012),(.018,.028),(.009,.042),(.0,.060)],V((0,0,0)),GOA,n=16,tri=100);o=gold.pop();o.data.transform(M.Translation(c)@V((0,0,1)).rotation_difference(UP).to_matrix().to_4x4());mat_of(o,'gold',100,shw(q,.45));paint(o,lambda u,v:MT['gem'] if v>.55 else None,25)
def platew(p):   # เกราะแข็ง: ไม่ตามต้นแขน
    w=dict(bodyw(p,True))
    for q in 'lr': x=w.pop('upperarm_'+q,0)+w.pop('lowerarm_'+q,0);w['spine_03']=w.get('spine_03',0)+x*.75;w['clavicle_'+q]=w.get('clavicle_'+q,0)+x*.25
    return w
if K['chest']=='plate':
    zb0=PV+.125;zt0=NK.z-.040
    def pred(p):
        n=dom[kd.find(p)[1]].split('_')[0]
        return (p-V((0,NK.y+.012,NK.z+.02))).length>.128 and p.z>zb0 and p.z<NK.z+.012 and n in('spine','clavicle','pelvis','upperarm','neck') and abs(p.x)<AL_.x-.030-.055*max(0,1-abs(p.z-(AL_.z-.02))/.12)*0 and not(p.z<AL_.z-.115 and n=='upperarm')
    def rel(p):
        z=(p.z-zb0);l=ss(NK.z-.215,NK.z-.250,p.z);return .0060*l*((z/.043)%1)**1.6+.004*(1-l)*ss(.055,.012,abs(p.x))*(p.y<0)
    _sd=solid;solid=lambda *a,**k:None
    pl_o=patch('plate',pred,.0115,.004,IR,sub=1,tri=1700,relief=rel);gold.remove(pl_o)
    for v in pl_o.data.vertices:
        h=bb.find_nearest(v.co);dd=(v.co-h[0]).length*(1 if (v.co-h[0]).dot(h[1])>0 else -1)
        if dd<.0045: v.co=h[0]+h[1]*.0045
    solid=_sd;nc_=len(cloth);piping(pl_o,GOA,.0060,170)
    for i,o in enumerate(cloth[nc_:]): mat_of(o,'gold',170,platew)
    del cloth[nc_:];[setattr(p,'use_smooth',True) for p in pl_o.data.polygons];xE=AL_.x-.030
    def pc(p):
        z=(p.z-zb0);l=p.z<NK.z-.232
        if abs(p.x)>xE-.012: return GOA
        if l and (z/.043)%1<.16: return GOA
        if abs(p.z-(NK.z-.226))<.006: return GOA
        return '2a2c31' if l else '34373d'
    zcol(pl_o,pc);mat_of(pl_o,'gold',1700,platew);_pb=bvh([pl_o]);TAPB=lambda:bvh([pl_o])
    for o in gold:   # กรองคอทับบนเกราะเสมอ
        if not o.name.startswith('karb'): continue
        TRI[o.name]=(TRI[o.name][0],platew)
        for v in o.data.vertices:
            h=bb.find_nearest(v.co);n=h[1];top=None;p=h[0]-n*.002
            for _ in range(6):
                r=_pb.ray_cast(p,n,.045)
                if not r[0]: break
                top=r[0];p=r[0]+n*.0004
            if top is not None:
                d=(v.co-top).dot(n)
                if d<.0035: v.co+=n*(.0035-d)
    def at_(c):
        m={};return lambda p:m['w'] if 'w' in m else m.setdefault('w',platew(c))
    n_=0
    for sy in(-1,1):
        for r,(z,xs_) in enumerate(((NK.z-.115,(.052,.118)),(NK.z-.185,(.045,.105,.158)),(PV+.215,(.034,.092,)),(PV+.170,(.062,.118)))):
            for x in xs_:
                for s in(1,-1):
                    if sy<0 and r==1 and x<.05: continue
                    h=_pb.ray_cast(V((s*x,sy,z)),V((0,-sy,0)))
                    if h[0]: n=h[1] if h[1].y*sy>0 else -h[1];spike('cs%d'%n_,h[0]-n*.002,n+V((0,0,.10)),(.064 if r<2 else .044),.0112 if r<2 else .0088,at_(h[0].copy()),k=7);n_+=1
if EP=='spike':   # เกราะไหล่ซ้อนสามชั้นมีหนาม
    for s in(1,-1):
        q='l' if s>0 else 'r';a0=J['upperarm_'+q];ax_=(J['lowerarm_'+q]-a0).normalized();e2=V((0,-1,0));e2=(e2-ax_*e2.dot(ax_)).normalized();e1=ax_.cross(e2).normalized();e1=e1 if e1.x*s>0 else -e1   # e1 ชี้ออกข้าง
        dirn=(V((s*.80,0,.62))).normalized();fw=V((0,-1,0));dn=dirn.cross(fw).normalized();dn=dn if dn.z<0 else -dn
        c=a0+V((-s*.004,0,-.004))
        for t,(R_,t0,t1,col) in enumerate(((.104,-.98,.62,IR),(.099,.42,1.20,IR),(.095,1.02,1.66,IR))):
            def f(u,v,R_=R_,t0=t0,t1=t1):
                an=t0+(t1-t0)*v;b=(u-.5)*2*1.28;d=((dirn*math.cos(an)+dn*math.sin(an))*math.cos(b)+fw*math.sin(b)).normalized();h=bb.ray_cast(c+d*.25,-d);r_=(h[0]-c).length if h[0] and (h[0]-c).length<.13 else .06
                return c+d*(max(r_+.013,R_*(1-.10*abs(math.sin(b))))+.006*ss(.80,1,v))
            o=grid('pld%s%d'%(q,t),f,26,16,False,col);ca=o.data.color_attributes['Col']
            for i in range(26):
                for j in range(16):
                    if j>13 or i<1 or i>24 or (t==0 and j<1): ca.data[i*16+j].color=[*lin(GOA),1]
            solid(o,.005);recalc(o);mat_of(o,'iron',360,shw(q,(.45,.62,.80)[t]));B1=bvh([o])
            for an,b,L,r in (((-.62,0,.075,.012),(-.10,-.55,.080,.012),(-.10,.55,.080,.012),(.28,0,.105,.0145)),((.86,-.42,.062,.0105),(.86,.42,.062,.0105)),((1.36,0,.055,.0095),))[t]:
                d=((dirn*math.cos(an)+dn*math.sin(an))*math.cos(b)+fw*math.sin(b)).normalized();h=B1.ray_cast(c+d*.3,-d)
                if h[0]: spike('ps%s%d%d%d'%(q,t,int(an*50+99),int(b*50+99)),h[0]-d*.003,d+V((0,0,.18)),L,r,shw(q,(.45,.62,.80)[t]),k=8)
if K['chest']=='plate':   # ปลอกแขนเหล็กมีหนาม
    for q in 'lr':
        ring('brc',1.30,1.80,.0065,q,rel=.0045,rings=3,g='iron',tri=420);A0,A1=J['lowerarm_'+q],J['hand_'+q];ax_=(A1-A0).normalized();e1=ax_.cross(V((0,1,0))).normalized();e2=ax_.cross(e1);B1=bvh([gold[-1]])
        for r in range(3):
            for i in range(5):
                an=(i+.5*(r%2))/5*TAU;p=A0.lerp(A1,.38+.17*r);d=e1*math.cos(an)+e2*math.sin(an);h=B1.ray_cast(p+d*.15,-d)
                if h[0]:
                    inn=d.x*(1 if q=='l' else -1)<-.55;spike('bs%s%d%d'%(q,r,i),h[0]-d*.002,d-ax_*.15,.022 if inn else .040,.0078,'@lowerarm_'+q,k=6)
