# บ่า เครื่องอก ด้ายดำ เคราหิน
def tube(name,pts,r,col,tri,part,to=None,g=None,k=5,rf=None):
    n=len(pts);T_=[(pts[min(n-1,i+1)]-pts[max(0,i-1)]).normalized() for i in range(n)];b=T_[0].cross(V((.3,.2,.93))).normalized();B_=[]
    for t in T_: b=(b-t*b.dot(t)).normalized();B_.append(b.copy())
    def f(u,v): i=min(n-1,int(round(v*(n-1))));a=u*TAU;q=r*(rf(v) if rf else 1);return pts[i]+B_[i]*(math.cos(a)*q)+T_[i].cross(B_[i])*(math.sin(a)*q)
    o=grid(name,f,k,n,True,col);recalc(o)
    if g: return mat_of(o,g,tri,part)
    return add(o,tri/.72 if tri>1e6 else tri,part)
_nb3=mk('nohead3',PC,[f for f in F if not any(dom[i]=='head' or (dom[i]=='neck_01' and PC[i].z>NK.z+.012 and abs(PC[i].x)<.072) for i in f)]);_nb3.hide_render=True;_nb3.hide_set(True);bodyB=lambda *o:bvh([_nb3]+list(o))
EPK=K.get('ep')
for s in(1,-1):
    q='l' if s>0 else 'r';a0=J['upperarm_'+q];cl='clavicle_'+q;ua='upperarm_'+q;mix=lambda p,cl=cl,ua=ua:{cl:.55,ua:.45}
    def top_at(dx,dy): p=V((a0.x+s*dx,a0.y+dy,a0.z+.25));h=bb.ray_cast(p,V((0,0,-1)));return h[0] if h[0] else a0.copy()
    if EPK=='plate':   # แผ่นบ่าเหลี่ยมเรียงสองชั้น ขอบตรงแบบไม้บรรทัดช่าง
        for i,(dx,w,l,up) in enumerate(((-.026,.060,.092,.034),(.004,.046,.066,.014))):
            def pf_(u,v,dx=dx,w=w,l=l,up=up):
                y=(u-.5)*2;x=dx+l*v;b_=top_at(min(x,.045),y*w*.55);ed=min(1,(1-abs(y))/.10,(1-v)/.07,v/.05);ww=w*(1-.18*v);return V((a0.x+s*x,a0.y+.004+y*ww,max(b_.z,a0.z+.030)+up-.35*max(0,x-.03)-1.9*(y*ww)**2*3+.004*ed+(.0035 if min(1-abs(y),1-v)<.16 else 0)))
            o=grid('ep%s%d'%(q,i),pf_,29,24,False,GOB);solid(o,.005,-1);recalc(o);ca=o.data.color_attributes['Col'];n_=len(ca.data)
            for vi,v_ in enumerate(o.data.vertices):
                x=(abs(v_.co.x)-abs(a0.x)-dx)/l;y=(v_.co.y-a0.y-.004)/(w*(1-.18*x));e_=min(1-abs(y),1-x);c=GOA if e_<.17 else (MT['gem'] if abs(abs(y)-.38)<.09 and .25<x<.75 else GOB);ca.data[vi].color=[*lin(c),1]
            mat_of(o,'gold',330,mix)
        p=top_at(-.012,-.0);rosette('ept'+q,p+V((0,-.012,.034)),(s*.15,-.75,.8),.021,1,mix,MT['gem'],pet=4,dome=.010,tri=80)
    elif EPK=='mount':   # บ่าภูเขาเหล็ก: ฐานครอบหัวไหล่ + ยอดหยัก
        c=a0+V((s*.004,.0,-.004))
        def dm(u,v):
            a=u*TAU;ph=v*math.radians(100);d=V((math.sin(ph)*math.cos(a),math.sin(ph)*math.sin(a),math.cos(ph)));d=(M.Rotation(s*math.radians(26),3,'Y')@d);h=bb.ray_cast(c+d*.25,-d);r_=min(.120,(h[0]-c).length if h[0] else .08);j=nz(round(u*14)*3.1,round(v*6)*2.7,s*5.);return c+d*(max(r_,.066)+.014+.007*j+(.006 if v>.90 else 0))
        o=grid('epb'+q,dm,28,13,True,IR);recalc(o);paint(o,lambda u,v:GOA if v>.90 else None,13);mat_of(o,'iron',560,mix)
        for i,(dx,dy,h_,r_,ox,oy) in enumerate(((.018,.000,.178,.050,.62,.0),(-.030,-.018,.112,.040,.22,-.18),(.052,-.030,.118,.038,1.05,-.30),(.050,.042,.122,.040,.95,.34),(-.022,.046,.100,.038,.25,.32),(.078,.004,.092,.034,1.7,.0),(.020,-.056,.078,.030,.62,-.85))):
            b_=top_at(min(dx,.06),dy)+V((s*max(0,dx-.06),0,-.012-max(0,dx-.06)*1.2));peak('ep%s%d'%(q,i),b_,(s*ox,oy,1),h_,r_,'iron',mix,50+i+(20 if s>0 else 0),nl=6,top='8b9096')
        for i,(ax_,lc) in enumerate(((-.9,0),(0,0),(.9,0))): pass
    elif EPK=='petal':   # กลีบบัวซ้อนบนบ่า
        for i,(dx,dy,l,w,ux,uy) in enumerate(((.004,-.036,.108,.040,.85,-.10),(-.004,.044,.086,.034,.75,.55),(.016,.000,.112,.040,1.05,0),(-.026,-.014,.060,.026,.35,-.25))):
            b_=top_at(dx,dy);leaf('ep%s%d'%(q,i),b_+V((-s*.012,0,-.004)),(-s*.55,uy*1.2-.15,.9) if i else (-s*.25,-1,.42),(s*ux,uy,.62),l,w,'gold',MT['gem'] if i<3 else MT['gem2'],GOA,130,mix,back=-.38)
        budf(top_at(-.006,0)+V((0,0,-.004)),(s*.42,-.05,1),.096,.021,'epb'+q,mix,GOA,MT['gem2'],tri=130)
if K.get('jaw'):   # เคราหินสกัดเป็นซี่ตามแนวกราม
    for i in range(5):
        t=(i-2)/2*.72;a=t*1.05;p,n_=hray(a,MZ0-.016+.030*abs(t)**1.6,.0);l=.046*(1-.40*abs(t));w=V((math.sin(a),-math.cos(a),0));peak('jb%d'%i,p-w*.004+V((0,0,.008)),(w.x*.45,w.y*.45,-1),l,.0165,'x','head',90+i,ns=5,nl=4,col=K['browc'],flat=.8,lst=[]);o=bpy.data.objects.get('jb%d'%i);MATG.pop(o.name,None);add(o,60,'head')
ch_=K['chest']
if ch_=='plate':   # สายเกราะตั้งสองเส้น คาดอกด้วยแผ่นสำริด
    for s in(1,-1):
        o=ribbon('hrn%d'%s,([(s*.082,PV+.105),(s*.092,NK.z-.20),(s*(AL_.x-.088),NK.z-.062)],[(s*.082,PV+.105),(s*.092,NK.z-.20),(s*(AL_.x-.088),NK.z-.062)]),.044,GOA,bodyB(),th=.0075,off=.010,tri=700,nu=22,n=60);cloth.remove(o);nv=300;ca=o.data.color_attributes['Col']
        for i in range(22):
            for j in range(nv): x=i/21;w=(j/nv*34)%1;ca.data[i*nv+j].color=[*lin(GOA if x<.20 or x>.80 or w<.10 else ('4c5055' if w>.14 else '26272a')),1]
        mat_of(o,'gold',760,'body')
    zb,zt_=NK.z-.262,NK.z-.205
    o=band('cst',zb,zt_,GOA,[],wr=0,tri=900,thk=.013,bodyonly=True);cloth.remove(o);ca=o.data.color_attributes['Col']
    for i in range(360):
        for j in range(48): v=j/47;x=(i/360*26)%1;ca.data[i*48+j].color=[*lin(GOA if v<.18 or v>.82 else ('4c5055' if abs(x-.5)<.36 else GOB)),1]
    tw_=lambda p:(lambda w:(lambda q:{n:x/q for n,x in w.items()})(sum(w.values())))({n:x for n,x in bodyw(p,True).items() if n.split('_')[0] in('spine','pelvis')} or {'spine_02':1});mat_of(o,'gold',800,tw_)
if K.get('threads'):   # ด้ายดำ: สายไขว้อกเส้นคู่ขนาน + พันแขน
    INK=K['ink'];xs_=AL_.x-.062
    for s in(1,-1):
        for j in(-1,0,1):
            o_=j*.0125;P_,N_=spath([(-s*(AL_.x-.072)+o_,PV+.100),(s*.010+o_,NK.z-.240),(s*xs_+o_,NK.z-.066)],[(-s*(AL_.x-.072)+o_,PV+.100),(s*.010+o_,NK.z-.240),(s*xs_+o_,NK.z-.066)],n=46,off=.0034 if s>0 else .0062)
            st=respace(P_,N_,.020);tube('th%d%d'%(s,j),[q[0] for q in st],.0030,INK,10**9,'body',k=4)
    for s in 'lr':
        for a_,b_,tn,A_,B_,pt_ in((.10,.60,6.0,'lowerarm_','hand_','@lowerarm_'),(.64,.90,3.0,'upperarm_','lowerarm_','@upperarm_')):
            a,b=J[A_+s],J[B_+s];ax_=(b-a).normalized();e1=ax_.cross(V((0,1,0))).normalized();e2=ax_.cross(e1);P_=[];n=int(tn*15)
            for i in range(n):
                t=i/(n-1);q=a.lerp(b,a_+(b_-a_)*t);an=t*tn*TAU;d=e1*math.cos(an)+e2*math.sin(an);h=ARMB[s].ray_cast(q+d*.085,-d);r_=min(.070,(h[0]-q).length if h[0] else .045);P_.append(q+d*(r_+.0014))
            tube('tw%s%s'%(A_[0],s),P_,.0026,INK,10**9,pt_+s,k=4)
