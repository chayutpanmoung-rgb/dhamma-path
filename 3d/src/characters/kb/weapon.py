# ขวานช่างไม้ · ค้อนเหล็ก · ดอกบัวเหล็กแดง (กรอบมือขวา: x ออกข้าง y ขึ้นตามด้าม)
lotus=[]
sp=lambda q,p:math.copysign(abs(q)**p,q)
if K['weapon']=='axe':
    cen=lambda y:-.012*math.sin((y+.18)/.62*math.pi)
    wtube('haft',[(.0,-.190),(.016,-.186),(.0195,-.170),(.0165,-.140),(.0142,-.08),(.0140,0),(.0140,.09),(.0138,.20),(.0142,.32),(.0150,.425)],'6b4526','cloth_',360,n=16,cen=cen);o=gold.pop();MATG.pop('haft');cloth.append(o);zcol(o,lambda p:'4a2d17' if (math.sin((p-GC_).dot(ga)*170)+math.sin((p-GC_).dot(ga)*61))>1.1 else None)
    for i,(y,r_) in enumerate(((-.150,.0215),(.105,.0195),(.285,.0205))): wtube('ab_%d'%i,[(.012,y-.014),(r_*.92,y-.012),(r_,y-.004),(r_,y+.004),(r_*.92,y+.012),(.012,y+.014)],GOA,'gold',90,n=16,cen=cen)
    wtube('htop',[(.012,.408),(.0195,.410),(.0205,.420),(.017,.430),(.010,.440),(.0,.446)],GOA,'gold',90,n=16,cen=cen)
    # หัวขวาน: บ้องสวมด้าม ใบผายกว้าง คมโค้ง
    Y0,XL=.365,.225
    def axeh(u,v):
        x=-.050+(XL+.050)*v;t=min(1,max(0,x)/XL);a=u*TAU;c_,s_=math.cos(a),math.sin(a);hu=.036+.030*t+.082*t**2.4;hd=.036+.050*t+.112*t**2.0;h_=hu if c_>0 else hd;th=.0245*(1-t)**.75+.0012;th=th if x>-.034 else .0245*(.75+.25*(x+.05)/.016)
        if v<.001: h_*=.0;th*=.0
        yy=sp(c_,.45)*h_;xx=x-(.030*(yy/.15)**2)*t;return GM(cen(Y0)+xx,Y0+yy,sp(s_,.62)*th)
    o=grid('axeh',axeh,40,34,True,'565c68');recalc(o);paint(o,lambda u,v:'eef2f8' if v>.88 else ('c3cad6' if v>.80 else ('2a2e38' if .30<v<.335 or .22<v<.24 else None)),34);mat_of(o,'steel',900,'@hand_r')
    for k_ in(1,-1):   # ลายดอกบนใบขวานสองด้าน
        def med(u,v,k_=k_): a=u*TAU;r_=.019*v*(1+.16*math.cos(a*4)*ss(.5,1,v));return GM(cen(Y0)+.070+math.cos(a)*r_,Y0-.008+math.sin(a)*r_,k_*(.0165+.004*math.sqrt(max(0,1-v*v))-(.006 if v>.98 else 0)))
        o=grid('med%d'%k_,med,24,8,True,GOA);recalc(o);paint(o,lambda u,v:MT['gem'] if v<.45 else None,8);mat_of(o,'gold',70,'@hand_r')
elif K['weapon']=='hammer':
    ya,yb=-.50,.50
    wtube('shaft',[(.0,ya-.002),(.0165,ya)]+[(.0168,ya+(yb-ya)*i/14) for i in range(1,15)],'4a4d52','iron',400,n=16)
    for i,y in enumerate((-.42,-.14,.13,.36)): wtube('bnd%d'%i,[(.015,y-.024),(.0245,y-.018),(.0265,y),(.0245,y+.018),(.015,y+.024)],GOA,'gold',90,n=16)
    wtube('foot_',[(.0,ya-.060),(.014,ya-.050),(.028,ya-.024),(.030,ya),(.022,ya+.018),(.016,ya+.024)],GOA,'gold',130,n=8)
    wtube('neck_',[(.016,yb-.075),(.030,yb-.060),(.034,yb-.030),(.046,yb+.004)],GOA,'gold',110,n=16)
    HY,HL_,HS=yb+.080,.180,.088   # หัวค้อนก้อนเหล็กเหลี่ยม แปดเหลี่ยมหน้าบาน
    OC=[(-1,-.62),(-.62,-1),(.62,-1),(1,-.62),(1,.62),(.62,1),(-.62,1),(-1,.62)];Pn=[(-1.0,.0),(-1.0,.86),(-.93,1.0),(-.70,1.0),(-.62,.84),(-.34,.80),(-.28,.90),(.28,.90),(.34,.80),(.62,.84),(.70,1.0),(.93,1.0),(1.0,.86),(1.0,.0)]
    rn=random.Random(5)
    vs=[];fs=[]
    for x_,r_ in Pn:
        for a,b in OC: j=1+rn.uniform(-.035,.035) if .2<abs(x_)<.99 else 1;vs.append(GM(x_*HL_,HY+a*r_*HS*j,b*r_*HS*j))
    for i in range(len(Pn)-1):
        for k_ in range(8): fs.append([i*8+k_,i*8+(k_+1)%8,(i+1)*8+(k_+1)%8,(i+1)*8+k_])
    o=mk('hhead',vs,fs);bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4);bm.to_mesh(o.data);bm.free();tint(o,'63686e');recalc(o)
    ca=o.data.color_attributes['Col']
    for v_,d_ in zip(o.data.vertices,ca.data):
        x_=abs((v_.co-GC_).dot(gx))/HL_;d_.color=[*lin('9aa0a6' if x_>.985 else ('6d7278' if x_>.68 else '45494e')),1]
    mat_of(o,'iron',10**9,'@hand_r')
    for i,x0 in enumerate((-.80,0,.80)):   # ปลอกสำริดรัดหัวค้อน + ตะปูหัวหมุด
        w,R_=(.030,1.06) if i!=1 else (.040,.97)
        def hb(u,v,x0=x0,w=w,R_=R_):
            k_=u*8;i_=int(k_)%8;f_=k_-int(k_);a=OC[i_][0]*(1-f_)+OC[(i_+1)%8][0]*f_;b=OC[i_][1]*(1-f_)+OC[(i_+1)%8][1]*f_;e=(.90 if v<.02 or v>.98 else 1);return GM(x0*HL_+(v-.5)*w*2*.5*1.6,HY+a*HS*R_*e,b*HS*R_*e)
        o=grid('hb%d'%i,hb,48,8,True,GOA);recalc(o);paint(o,lambda u,v:GOB if .3<v<.7 and (u*16)%1<.5 else None,8);mat_of(o,'gold',220,'@hand_r')
    peak('hpk',GM(0,HY+HS*.90,0),ga,.070,.034,'iron','@hand_r',12,ns=6,nl=4,top=GOA)
elif K['weapon']=='lotus':
    cen=lambda y:.016*math.sin(y*9.5+.2)*ss(.05,.2,abs(y))
    wtube('stem',[(.0,-.420),(.007,-.415),(.0105,-.36),(.0112,-.2),(.0112,0),(.0112,.2),(.0118,.34),(.0135,.385)],IR,'iron',420,n=10,cen=cen)
    for i,(y,sg) in enumerate(((-.27,1),(.155,-1),(.265,1))):   # หนามเหล็กบนก้าน
        o=peak('thn%d'%i,GM(cen(y)+sg*.006,y,0),gx*sg+ga*.9,.030,.007,'iron','@hand_r',i+3,ns=5,nl=3)
    for i,y in enumerate((-.10,.105)): wtube('bnd%d'%i,[(.009,y-.013),(.0165,y-.009),(.0185,y),(.0165,y+.009),(.009,y+.013)],GOA,'gold',70,n=14,cen=cen)
    LC=.400;x0=cen(LC)
    wtube('cal',[(.012,LC-.022),(.022,LC-.012),(.030,LC),(.020,LC+.012),(.0,LC+.014)],IR,'iron',90,n=12,cen=lambda y:x0)
    def petal(k_,n_,ro,l,w,open_,cup,y0,ph):   # กลีบ: โค้งออกตามองศาบาน
        a=(k_+ph)/n_*TAU;out=gx*math.cos(a)+gz*math.sin(a);sd=ga.cross(out).normalized();nu,nv=7,10;vs=[];uvs=[]
        for i in range(nu):
            for j in range(nv):
                u=i/(nu-1)*2-1;v=j/(nv-1);W=w*(math.sin(min(1,(.12+.88*v)**.85)*math.pi)**.72 if v<.999 else 0)+.0012;th_=open_*(.35+.65*v);r_=ro+l*(math.sin(open_)*v*.55+.45*math.sin(th_)*v);y=l*(math.cos(open_)*v*.5+.5*math.cos(th_*1.1)*v);n_in=(-out*math.cos(th_)+ga*math.sin(th_));p=GM(x0,LC+y0,0)+out*r_+ga*y+sd*(u*W)+n_in*(cup*W*u*u);vs.append(p);uvs.append((i/(nu-1),v))
        fs=[[i*nv+j,(i+1)*nv+j,(i+1)*nv+j+1,i*nv+j+1] for i in range(nu-1) for j in range(nv-1)];o=mk('pt%d%d'%(n_,k_),vs,fs,uvs,fs);[setattr(p,'use_smooth',True) for p in o.data.polygons];g=o.vertex_groups.new(name='hand_r');g.add(range(len(vs)),1,'REPLACE');lotus.append(o)
    for k_ in range(8): petal(k_,8,.020,.150,.040,1.22,.45,.000,0)
    for k_ in range(7): petal(k_,7,.017,.150,.039,.72,.60,.006,.5)
    for k_ in range(5): petal(k_,5,.010,.140,.036,.26,.75,.010,.2)
