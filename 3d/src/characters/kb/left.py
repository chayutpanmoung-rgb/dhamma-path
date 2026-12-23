# มือซ้าย: กล่องเส้นดีดของช่างไม้ + ด้ายขึง · ริ้วควัน
smoke=[]
hL=J['hand_l'];i2,p2=J['index_01_l'],J['pinky_01_l'];gdL=((i2+p2)/2-hL).normalized();gaL=i2-p2;gaL=(gaL-gdL*gaL.dot(gdL)).normalized();gnL=gdL.cross(gaL).normalized();gnL=gnL if gnL.dot(J['thumb_02_l']-hL)>0 else -gnL
if K['left']=='inkbox':
    BC=hL+gdL*.078+gnL*.052;GL=lambda x,y,z:BC+gdL*x+gaL*y+gnL*z   # x ยาวตามนิ้ว z ขึ้นจากฝ่ามือ
    def hull_(u,v):   # ตัวกล่องทรงเรือขุดจากไม้
        x=-.095+.200*v;a=u*TAU;t=(x+.095)/.200;w=.030*(1-.55*max(0,(t-.62)/.38)**1.6)*(.72+.28*ss(0,.14,t));h_=.021+.010*max(0,(t-.6)/.4)**1.5;e=0 if v<.001 or v>.999 else 1;return GL(x,sp(math.cos(a),.42)*w*e,(sp(math.sin(a),.42)*h_*e)+.012*max(0,(t-.6)/.4)**2)
    o=grid('ibx',hull_,36,30,True,'5a3920');recalc(o);zcol(o,lambda p:'2c1a0e' if (p-BC).dot(gnL)>.018 and abs((p-BC).dot(gaL))<.018 and -.080<(p-BC).dot(gdL)<.035 else ('74502f' if math.sin((p-BC).dot(gdL)*230+3*(p-BC).dot(gnL)*40)>.7 else None));add(o,420,'@hand_l')
    for i,x in enumerate((-.088,.052)):   # ปลอกเงิน
        def rb_(u,v,x=x,i=i): a=u*TAU;w,h_=(.0275,.0245) if i==0 else (.0295,.0265);e=.93 if v<.02 or v>.98 else 1.06;return GL(x+(v-.5)*.016,sp(math.cos(a),.42)*w*e,sp(math.sin(a),.42)*h_*e)
        o=grid('ibr%d'%i,rb_,32,6,True,GOA);recalc(o);mat_of(o,'gold',110,'@hand_l')
    WC=(-.030,0,.036)   # วงล้อม้วนด้าย: แกนขวางกล่อง
    def reel(u,v): P_=[(.0,-.0215),(.034,-.0215),(.036,-.0185),(.034,-.0155),(.0255,-.0150),(.0275,0),(.0255,.0150),(.034,.0155),(.036,.0185),(.034,.0215),(.0,.0215)];t=v*(len(P_)-1);i=min(len(P_)-2,int(t));k_=t-i;r_=P_[i][0]*(1-k_)+P_[i+1][0]*k_;y=P_[i][1]*(1-k_)+P_[i+1][1]*k_;a=u*TAU;return GL(WC[0]+math.cos(a)*r_,y,WC[2]+math.sin(a)*r_)
    o=grid('reel',reel,28,31,True,GOA);recalc(o);cl=[i for i,v_ in enumerate(o.data.vertices) if abs((v_.co-BC).dot(gaL))<.0148];ca=o.data.color_attributes['Col']
    for i in cl: ca.data[i].color=[*lin(K['ink']),1]
    mat_of(o,'gold',420,'@hand_l')
    # ด้ายขึงตรงจากปากกล่องถึงกำปั้นขวา: ปลายละกระดูก จึงตึงเสมอทุกท่า
    e0=GL(.104,0,.020);e1=GM(.0,-.200,0);e00=GL(-.030,0,.063)
    tube('thr0',[e00,GL(.03,0,.045),e0],.0042,K['ink'],10**9,'@hand_l',k=5)
    vs=[];ax_=(e1-e0).normalized();b1=ax_.cross(V((0,0,1))).normalized();b2=ax_.cross(b1)
    for c in(e0,e1):
        for i in range(6): a=i/6*TAU;vs.append(c+b1*(math.cos(a)*.0046)+b2*(math.sin(a)*.0046))
    o=mk('thr1',vs,[[i,(i+1)%6,6+(i+1)%6,6+i] for i in range(6)]);tint(o,K['ink']);recalc(o);mid=(e0+e1)/2
    add(o,10**10,lambda p,e0=e0.copy(),e1=e1.copy():{'hand_l':1} if (p-e0).length<(p-e1).length else {'hand_r':1})
if K.get('smoke'):
    bpy.context.view_layer.objects.active=arm;bpy.ops.object.mode_set(mode='EDIT');e=arm.data.edit_bones.new('wind');e.head=(0,0,NK.z-.10);e.tail=(0,0,NK.z+.2);e.parent=arm.data.edit_bones['spine_03'];bpy.ops.object.mode_set(mode='OBJECT')
    # (x0,y0,z0) ฐาน · ปลายลอย · กว้าง · คลื่น
    SM=[(.155,.085,.00,.300,.060,.40,.120,1.3),(-.155,.085,.00,-.300,.060,.40,.120,-1.3),(.235,.030,-.03,.420,-.010,.30,.095,2.2),(-.235,.030,-.03,-.420,-.010,.30,.095,-2.2),(.07,.130,-.04,.165,.150,.52,.120,.6),(-.07,.130,-.04,-.165,.150,.52,.120,-.6)]
    for q_,(x0_,y0_2,z0_,x1_,y1_2,hh_2,w_2,ph_) in enumerate(SM):
        nu,nv=4,18;vs=[];uvs=[]
        for i in range(nu):
            for j in range(nv):
                u=i/(nu-1)-.5;v=j/(nv-1);wv=math.sin(v*6.2+ph_)*.034*ss(0,.4,v);x=x0_+(x1_-x0_)*v**.8+wv*math.copysign(1,x0_);y=y0_2+(y1_2-y0_2)*v+.022*math.sin(v*5+ph_*2);tw=.7*math.sin(v*4+ph_);W_=w_2*(.35+.65*math.sin(min(1,.15+v*.85)*math.pi)**.7)
                vs.append(V((x+u*W_*math.cos(tw),y+u*W_*math.sin(tw),NK.z-.02+z0_+hh_2*v)));uvs.append((v,i/(nu-1)))
        fs=[[i*nv+j,(i+1)*nv+j,(i+1)*nv+j+1,i*nv+j+1] for i in range(nu-1) for j in range(nv-1)];o=mk('smk%d'%q_,vs,fs,uvs,fs);[setattr(p,'use_smooth',True) for p in o.data.polygons];g=o.vertex_groups.new(name='wind');g.add(range(len(vs)),1,'REPLACE');smoke.append(o)
