# มงกุฎ 3 แบบ: square เชิงชั้นย่อเหลี่ยม · ridge สันเขา · lotus ดอกบัวตูม
exec(open(RR+'kb/_leaf.py').read())
import random
R_ap=lambda a,z,o:V((0,cyh,z))+V((math.sin(a),-math.cos(a),0))*(hr_(a,z)+o)
def peak(name,c,ax,h,r,g,part,seed,tri=10**9,ns=7,nl=5,col=None,top=None,flat=1,twist=0,lst=None):
    """ยอดเขาเหล็ก: กรวยเหลี่ยมหยาบ ฐานกว้างปลายแหลม"""
    rn=random.Random(seed);ax=V(ax).normalized();e1=ax.cross(V((0,1,.001)));e1=(e1 if e1.length>.05 else ax.cross(V((1,0,0)))).normalized();e2=ax.cross(e1);jt=[[1+rn.uniform(-.24,.24) for _ in range(nl)] for _ in range(ns)];lean=(rn.uniform(-.10,.10)*h,rn.uniform(-.10,.10)*h);rid=[1.22 if i%2 else .84 for i in range(ns)]
    def f(u,v):
        i=int(round(u*ns))%ns;j=int(round(v*(nl-1)));q=j/(nl-1);R=r*((1-q)**.82)*(jt[i][j] if j<nl-1 else 0)*(rid[i]*(1-q)+q);a=(i/ns+twist)*TAU;z=q*h*(1+(.10*(jt[i][j]-1) if 0<j<nl-1 else 0));return c+ax*z+e1*(math.cos(a)*R+lean[0]*q*q)+e2*(math.sin(a)*R*flat+lean[1]*q*q)
    o=grid(name,f,ns,nl,True,col or IR);recalc(o)
    if top: paint(o,lambda u,v:top if v>.70 else None,nl)
    return mat_of(o,g,tri,part,lst)
_ty=CR['type'];nT=CR['tiers'];hT=CR['h']
if _ty=='square':
    SQ=lambda a,p=7:1/((abs(math.sin(a))**p+abs(math.cos(a))**p)**(1/p))
    pf=[(1.0,-.012)];z=0
    for i in range(nT):
        st=hT*.70/nT*(1.12-.14*i);r1=1.10*(1-i*.235);pf+=[(r1*.93,z),(r1,z+st*.10),(r1,z+st*.46),(r1*.91,z+st*.52),(r1*.84,z+st*.64),(r1*.80,z+st*.98)];z+=st
    r=pf[-1][0];hs=hT-z;pf+=[(r*.62,z+hs*.10),(r*.70,z+hs*.30),(r*.58,z+hs*.46),(r*.34,z+hs*.62),(.0,z+hs)]
    NVT=len(pf)*3+1
    def tierf(u,v):
        t=v*(len(pf)-1);i=min(len(pf)-2,int(t));k_=t-i;r_=pf[i][0]*(1-k_)+pf[i+1][0]*k_;z_=pf[i][1]*(1-k_)+pf[i+1][1]*k_;a=u*TAU;s_q=min(SQ(a),1.235);b_=ss(-.012,.004,z_);r_*=(1-b_)+b_*s_q;return V((math.sin(a)*r_*RX,cyt-math.cos(a)*r_*RY,ZT+z_))
    ti=grid('tiers',tierf,96,NVT,True,GOA);recalc(ti)
    def tic(u,v):
        i=int(v*(len(pf)-1));q=(i-1)%6 if 1<=i<=nT*6 else 9;w=(u*32)%1
        if q==1: return (MT['gem'] if w<.6 else GOA)
        if q in(3,4,5): return GOB
        return GOA
    paint(ti,tic,NVT);mat_of(ti,'gold',1500,'head')
    z=0
    for i in range(nT):   # กาบมุมทุกชั้น + แผ่นหน้า
        st=hT*.70/nT*(1.12-.14*i);r1=1.10*(1-i*.235)
        for j in range(4):
            a=math.pi/4+j*math.pi/2;d=V((math.sin(a),-math.cos(a),0));k_=1.235*r1;leaf('cr%d%d'%(i,j),V((d.x*RX*k_*.97,cyt+d.y*RY*k_*.97,ZT+z+st*.30)),d,(d.x*.18,d.y*.18,1),.040*(1-.2*i),.0105*(1-.15*i),'gold',GOB,GOA,46,back=-.05)
        if i<2:
            for j in(0,1,3): a=j*math.pi/2;d=V((math.sin(a),-math.cos(a),0));leaf('cf%d%d'%(i,j),V((d.x*RX*r1*1.0,cyt+d.y*RY*r1*1.0,ZT+z+st*.05)),d,(d.x*.05,d.y*.05,1),(.052 if j==0 else .036)*(1-.15*i),(.017 if j==0 else .012)*(1-.15*i),'gold',GOB,GOA,70,gem=MT['gem'])
        z+=st
elif _ty=='ridge':
    # ฐานเตี้ยกว้างเหล็ก ขอบสำริด แล้วเรียงยอดเขาสามวง
    prof=[(1.0,-.012),(1.10,.0),(1.17,.008),(1.17,.020),(1.08,.026),(.90,.040),(.55,.055),(.0,.060)]
    def bf(u,v): t=v*(len(prof)-1);i=min(len(prof)-2,int(t));k_=t-i;r_=prof[i][0]*(1-k_)+prof[i+1][0]*k_;z_=prof[i][1]*(1-k_)+prof[i+1][1]*k_;a=u*TAU;return V((math.sin(a)*r_*RX,cyt-math.cos(a)*r_*RY,ZT+z_))
    NVT=len(prof)*3+1;ti=grid('tiers',bf,60,NVT,True,GOA);recalc(ti);paint(ti,lambda u,v:GOB if v>.6 else (MT['gem'] if .30<v<.42 and (u*18)%1<.5 else None),NVT);mat_of(ti,'gold',620,'head')
    rn=random.Random(7)
    for i in range(11):
        a=(i-5)/11*TAU;d=V((math.sin(a),-math.cos(a),0));k_=.5+.5*math.cos(a);h_=(.046+.026*k_)*(1.10 if i%2 else .74)*(1+rn.uniform(-.06,.06));peak('rg%d'%i,V((d.x*RX*1.06,cyt+d.y*RY*1.06,ZT+.012)),(d.x*.30,d.y*.30,1),h_,.036,'iron','head',i+1,top=GOA)
    for i in range(7):
        a=(i+.5)/7*TAU;d=V((math.sin(a),-math.cos(a),0));peak('rh%d'%i,V((d.x*RX*.62,cyt+d.y*RY*.62,ZT+.026)),(d.x*.16,d.y*.16,1),.074+.018*(i%2),.042,'iron','head',i+31,top=GOA)
    peak('rt',V((0,cyt,ZT+.035)),(0,0,1),.098,.050,'iron','head',77,ns=8,nl=6,top=GOA)
    d=V((0,-1,0));leaf('plq',V((0,cyt-RY*1.19,ZT-.010)),d,(0,-.12,1),.050,.024,'gold',GOB,GOA,120,gem=MT['gem'])
elif _ty=='lotus':
    prof=[(1.0,-.012),(1.09,.0),(1.12,.008),(1.06,.016),(.86,.024),(.60,.038),(.42,.050),(.46,.058),(.36,.066),(.42,.076),(.57,.094),(.60,.112),(.53,.138),(.36,.168),(.16,.194),(.05,.214),(.0,.228)]
    NB=len(prof)*4+1
    def bf(u,v): t=v*(len(prof)-1);i=min(len(prof)-2,int(t));k_=t-i;r_=prof[i][0]*(1-k_)+prof[i+1][0]*k_;z_=prof[i][1]*(1-k_)+prof[i+1][1]*k_;a=u*TAU;w=ss(.082,.10,z_)*(1-ss(.20,.24,z_));r_*=1+.075*w*(abs(math.cos(a*4))**.7-.5);return V((math.sin(a)*r_*RX*.98,cyt-math.cos(a)*r_*RY*.98,ZT+z_))
    ti=grid('tiers',bf,96,NB,True,GOA);recalc(ti)
    def tic(u,v):
        z_=v*(len(prof)-1)
        if z_>8.6: return MT['gem2'] if abs(math.cos(u*TAU*4))>.45 and z_<13.2 else GOA
        return MT['gem'] if 1.6<z_<2.5 and (u*24)%1<.5 else (GOB if z_>3 else GOA)
    paint(ti,tic,NB);mat_of(ti,'gold',1500,'head')
    for i in range(11):   # กลีบบัวบานรอบขอบ
        a=(i-5)/11*TAU;d=V((math.sin(a),-math.cos(a),0));k_=.5+.5*math.cos(a);leaf('lp%d'%i,V((d.x*RX*1.02,cyt+d.y*RY*1.02,ZT+.002)),d,(d.x*.42,d.y*.42,1),.050+.016*k_,.0235,'gold',MT['gem'],GOA,96,back=-.30)
    for i in range(8):
        a=(i+.5)/8*TAU;d=V((math.sin(a),-math.cos(a),0));leaf('lq%d'%i,V((d.x*RX*.70,cyt+d.y*RY*.70,ZT+.022)),d,(d.x*.30,d.y*.30,1),.058,.0200,'gold',GOB,GOA,80,back=-.22,gem=MT['gem2'])
def budf(c,ax,h,r,name,part,col1,col2,tri=130,g='gold'):   # ดอกบัวตูมเล็ก
    ax=V(ax).normalized();e1=ax.cross(V((0,1,.01))).normalized();e2=ax.cross(e1);P_=[(.18,0),(.20,.18),(.34,.22),(.20,.28),(.62,.40),(.92,.54),(.80,.70),(.42,.86),(.0,1.0)]
    def f(u,v): t=v*(len(P_)-1);i=min(len(P_)-2,int(t));k_=t-i;r_=(P_[i][0]*(1-k_)+P_[i+1][0]*k_)*r;y=(P_[i][1]*(1-k_)+P_[i+1][1]*k_)*h;a=u*TAU;r_*=1+(.12*(abs(math.cos(a*2.5))-.5) if y>.3*h else 0);return c+ax*y+e1*(math.cos(a)*r_)+e2*(math.sin(a)*r_)
    o=grid(name,f,20,25,True,col1);recalc(o);paint(o,lambda u,v:col2 if v>.45 and v<.86 and abs(math.cos(u*TAU*2.5))>.4 else None,25);return mat_of(o,g,tri,part)
if _ty=='lotus':
    for i,a_ in enumerate((-100,-58,58,100)):
        a=math.radians(a_);d=V((math.sin(a),-math.cos(a),0));budf(V((d.x*RX*.84,cyt+d.y*RY*.84,ZT+.012)),(d.x*.32,d.y*.32,1),.105 if abs(a_)<90 else .088,.021,'lb%d'%i,'head',GOA,MT['gem2'])
