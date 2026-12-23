# อาวุธของขุม 5 6 7 ในกรอบมือขวา (GM: y ตามแนวด้าม)
HR='@hand_r';gdir=lambda x,y,z:(gx*x+ga*y+gz*z)
if K['weapon']=='lotus':   # คทาหัวบัวเหล็ก
    y0_,y1_=-.30,.50
    wtube('shaft',[(.0150,y0_),(.0150,y0_+.05)]+[(.0150,y0_+.05+(y1_-y0_-.05)*i/8) for i in range(1,9)],'26292d','iron',240,n=14,colf=lambda u,v:GOA if (v*8)%1<.10 and v>.45 else None)
    for i,y in enumerate((-.115,.125,.330)): wtube('bnd%d'%i,[(.016,y-.020),(.022,y-.014),(.026,y),(.022,y+.014),(.016,y+.020)],GOA,'gold',90,n=16)
    wtube('pom',[(.0,y0_-.075),(.006,y0_-.065),(.018,y0_-.045),(.027,y0_-.022),(.024,y0_-.004),(.030,y0_+.006),(.020,y0_+.022),(.015,y0_+.030)],GOA,'gold',200,ridge=.06)
    wtube('cup',[(.016,y1_-.050),(.028,y1_-.040),(.022,y1_-.026),(.036,y1_-.008),(.046,y1_+.012),(.040,y1_+.022),(.0,y1_+.024)],GOA,'gold',240,ridge=.05)
    for t,(n_,L,w,a0,a1,r_,dy,ph) in enumerate(((8,.165,.042,36,100,.030,.000,0),(7,.175,.041,14,56,.020,.006,.5),(5,.150,.034,2,22,.010,.010,.2))):
        for i in range(n_): a=(i+ph)/n_*TAU;d=gdir(math.cos(a),0,math.sin(a));petal('wp%d%d'%(t,i),GM(math.cos(a)*r_,y1_+dy,math.sin(a)*r_),ga,d,L,w,HR,a0=a0,a1=a1,tri=105,tip=1.0)
    wtube('stm',[(.022,y1_+.010),(.026,y1_+.050),(.020,y1_+.072),(.012,y1_+.090),(.015,y1_+.100),(.010,y1_+.150),(.006,y1_+.190),(.0006,y1_+.232)],GOA,'gold',330,ridge=.08,colf=lambda u,v:MT['gem'] if .12<v<.34 else None)
if K['weapon']=='spear':   # หลาวเหล็กยาว ปลายเผาไฟแดง
    y0_,y1_=-.925,.50;YT=K.get('ytip',1.10)
    wtube('shaft',[(.0165,y0_),(.0155,y0_+.05)]+[(.0155,y0_+.05+(y1_-y0_-.05)*i/14) for i in range(1,15)],IR,'iron',360,n=12)
    for i,y in enumerate((-.74,-.30,.20,.46)): wtube('bnd%d'%i,[(.016,y-.024),(.023,y-.016),(.026,y),(.023,y+.016),(.016,y+.024)],GOA,'gold',90,n=16)
    wtube('foot_',[(.0,y0_-.085),(.008,y0_-.060),(.020,y0_-.012),(.024,y0_+.010),(.017,y0_+.030)],GOA,'gold',110,n=16)
    wtube('gd',[(.016,y1_-.016),(.034,y1_-.002),(.040,y1_+.010),(.026,y1_+.024),(.030,y1_+.034),(.018,y1_+.050)],GOA,'gold',220,ridge=.10,rn=6)
    nv,k=16,12;vs=[];uvs=[]
    for i in range(k+1):
        a=i/k*TAU
        for j in range(nv):
            v=j/(nv-1);r_=(.0170+.0125*math.sin(min(1,v*2.4)*math.pi*.5)*ss(0,.12,v))*(1-v)**.62+.0004;q_=1+.22*math.cos(a*4)
            vs.append(GM(math.cos(a)*r_*q_,y1_+.03+(YT-y1_-.03)*v,math.sin(a)*r_*q_));uvs.append((.86+.06*math.cos(a*4),.03+.95*v))
    addglow('tip',vs,[[i*nv+j,(i+1)*nv+j,(i+1)*nv+j+1,i*nv+j+1] for i in range(k) for j in range(nv-1)],uvs,HR)
    for t in range(2):   # เงี่ยงข้าง
        for s in(1,-1): spike('brb%d%d'%(t,s),GM(s*.018,y1_+.115+.10*t,0),gdir(s*.80,.62,0) if 1 else 0,.070-.014*t,.0085,HR,k=6,flange=0)
if K['weapon']=='club':   # กระบองหนาม
    y0_,y1_=-.26,.66;Rc=lambda y:.0165+(.066-.0165)*ss(.10,.60,y)
    wtube('grip',[(.0165,y0_),(.0165,-.06),(.0165,.06),(.0170,.10)],'2a1512','iron',160,n=14,colf=lambda u,v:'5a1a14' if (v*9)%1<.5 else None)
    wtube('pom',[(.0,y0_-.060),(.010,y0_-.056),(.026,y0_-.036),(.030,y0_-.018),(.022,y0_-.002),(.026,y0_+.008),(.017,y0_+.024)],GOA,'gold',200,ridge=.07)
    wtube('gd',[(.017,.080),(.032,.090),(.034,.102),(.022,.114),(.024,.124)],GOA,'gold',180)
    body_=[(Rc(y),y) for y in np.linspace(.11,.62,12)]+[(.066,.65),(.058,.675),(.040,.692),(.0,.700)]
    wtube('clb',body_,'36393e','iron',760,n=24,ridge=.035,rn=8,colf=lambda u,v:'4a4e54' if crease(u*8)>.6 else None)
    for i,y in enumerate((.225,.385,.545)): r_=Rc(y);wtube('cbn%d'%i,[(r_-.002,y-.016),(r_+.006,y-.012),(r_+.007,y+.012),(r_-.002,y+.016)],GOB,'gold',170,n=24,colf=lambda u,v:GOA if v<.3 or v>.7 else None)
    n_=0
    for r,(y,m_,L) in enumerate(((.300,6,.050),(.355-.0,0,0),(.462,7,.062),(.605,7,.066))):
        for i in range(m_): a=(i+.5*(r%2))/m_*TAU;R_=Rc(y);spike('kn%d'%n_,GM(math.cos(a)*(R_-.003),y,math.sin(a)*(R_-.003)),gdir(math.cos(a),.18,math.sin(a)),L,.0125,HR,k=7);n_+=1
    for i in range(4): a=(i+.5)/4*TAU;spike('kt%d'%i,GM(math.cos(a)*.034,.690,math.sin(a)*.034),gdir(math.cos(a)*.75,.8,math.sin(a)*.75),.055,.011,HR,k=7)
    spike('ktt',GM(0,.695,0),ga,.120,.0155,HR,k=8)
