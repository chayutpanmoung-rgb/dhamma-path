# ท่าถืออาวุธและท่ายืนของยักษ์
HRI=arm.data.bones['hand_r'].matrix_local.inverted()
def gripw(): bpy.context.view_layer.update();return P['hand_r'].matrix@HRI@GC_
def axisw(): return ((P['hand_r'].matrix@HRI).to_3x3()@ga).normalized()
def thumbgrip():
    bpy.context.view_layer.update();T_=(P['hand_r'].matrix@HRI);W=lambda x,y,z:T_@(GC_+gd*x+ga*y+gn*z);r=RH
    for n,t in(('thumb_01_r',W(-.016,.034,r+.012)),('thumb_02_r',W(.010,.026,r+.014)),('thumb_03_r',W(r+.012,.016,r*.55))):
        bpy.context.view_layer.update();b=P[n];c=(b.tail-b.head).normalized();d=(t-b.head).normalized();ax_=c.cross(d)
        if ax_.length>1e-6: rv(n,ax_.normalized(),math.degrees(c.angle(d)))
def fist(s,deg,th=None):
    for nme,k_ in(('index',.96),('middle',1),('ring',1.02),('pinky',1.04)):
        for j,m_ in(('01',deg[0]),('02',deg[1]),('03',deg[2])):
            n,d=PN(s);b=P[f'{nme}_{j}_{s}'];f=(b.tail-b.head).normalized();ax_=REFAX[s]
            ax_=(P['hand_'+s].matrix@arm.data.bones['hand_'+s].matrix_local.inverted()).to_3x3()@ax_;rv(b.name,ax_.normalized(),m_*k_)
    if th:
        n,d=PN(s);a=(P['index_01_'+s].head-P['pinky_01_'+s].head).normalized();rv('thumb_01_'+s,d,th[0]);rv('thumb_01_'+s,a,th[1]);rv('thumb_02_'+s,a,th[2]);rv('thumb_03_'+s,a,th[3])
REFAX={}
for s in 'lr':
    h,i_,p_=J['hand_'+s],J['index_01_'+s]-J['hand_'+s],J['pinky_01_'+s]-J['hand_'+s];n=i_.cross(p_).normalized();t_=J['thumb_02_'+s]-J['hand_'+s];n=n if n.dot(t_)>0 else -n;d=((i_+p_)/2).normalized();REFAX[s]=d.cross(n).normalized()
def bosspose(t,w):
    s=math.sin(t*TAU);st=K['stance']
    if not w:
        for q,k in(('l',1),('r',-1)): rv('thigh_'+q,(0,1,0),-k*st);rv('foot_'+q,(0,1,0),k*st);rv('foot_'+q,(0,0,1),k*9)
        bpy.context.view_layer.update();mv(J['foot_l'].z-P['foot_l'].head.z)
    if K['weapon']=='sword':
        tg=V((AR.x-.235,-.27,PV+.27+.010*s*(not w)))
        ik('r',tg,(-.80,.50,-.45));palm('r',(.96,-.05,0),(.02,-.97,-.10));rv('hand_r',(0,1,0),-13);rv('hand_r',(1,0,0),8);fist('r',GDEG);thumbgrip()
    elif K['weapon']!='mace': kchold(t,w)
    else:
        zc=1.069+(.035+.018*math.cos(2*t*TAU) if w else 0);tg=V((AR.x-.215,-.215,zc))
        for _ in range(5):
            ik('r',tg,(-.80,.5,-.35));palm('r',(1,0,0),(0,-1,0));a=axisw();r_=a.cross(V((0,0,1)))
            if r_.length>1e-5: rv('hand_r',r_.normalized(),math.degrees(a.angle(V((0,0,1)))))
            e=V((AR.x-.215,-.27,zc))-gripw();0 and print('it',[round(q,3) for q in tg],[round(q,3) for q in P['hand_r'].head],[round(q,3) for q in gripw()],[round(q,3) for q in P['upperarm_r'].head],[round(q,3) for q in P['lowerarm_r'].head]) if t==0 else 0;tg=tg+e
        fist('r',GDEG);thumbgrip()
    if t==0: print('GRIP',w,[round(q,3) for q in gripw()],[round(q,3) for q in axisw()])
    if not w:
        if K['left'] in KCL: KCL[K['left']](t)
        elif K['left']=='hip': ik('l',V((WX+.028,.030,PV+.128)),(1,.42,-.05));palm('l',(-.90,-.1,-.3),(-.30,-.88,-.34));fist('l',(14,26,18))
        else: ik('l',V((AL_.x+.100,-.050,PV+.005)),(.55,.8,-.1));palm('l',(-.85,.35,0),(-.05,-.22,-1));fist('l',(52,66,42),(-20,28,22,26))
    else: fist('l',(26,34,22))
    if K.get('flame'):
        for i,n in enumerate(FLB): ph=i*2.1;q=2 if not w else 1;rv(n,(0,1,0),5*math.sin(t*TAU*q+ph)+(2.5*math.sin(t*TAU*3+ph*1.7) if not w else 0));rv(n,(1,0,0),(-7 if w else 0)+4*math.sin(t*TAU*q+ph+1.3))
    if K.get('wind'): rv('wind',(0,0,1),120*t)
def bow(t): k=math.sin(min(1,t*2)*math.pi/2) if t<.5 else math.sin(min(1,(1-t)*2)*math.pi/2);rv('neck_01',(1,0,0),7*k);rv('head',(1,0,0),9*k)
WX=max(abs(v.co.x) for v in go_belt.data.vertices) if 0 else K.get('waistx',.165)

def kcv(t,w,g): return g   # เผื่อปรับ
def kchold(t,w):
    s=math.sin(t*TAU);H_=K['hold']
    if H_[0]=='raise':
        dx,y,dz,pw_,pf_,ry,rx=H_[1:];tg=V((AR.x-dx,y,PV+dz+.010*s*(not w)));ik('r',tg,(-.80,.50,-.45));palm('r',pw_,pf_);rv('hand_r',(0,1,0),ry);rv('hand_r',(1,0,0),rx);fist('r',GDEG);thumbgrip()
    else:   # ถือด้ามยาวตั้งเอียง: แกนอาวุธ = H_[4]
        dx,y,zc,ax=H_[1:];ax=V(ax).normalized();zc=zc+(.035+.018*math.cos(2*t*TAU) if w else 0);tg=V((AR.x-dx,y+.055,zc))
        for _ in range(5):
            ik('r',tg,(-.80,.5,-.35));palm('r',(1,0,0),(0,-1,0));a=axisw();r_=a.cross(ax)
            if r_.length>1e-5: rv('hand_r',r_.normalized(),math.degrees(a.angle(ax)))
            tg=tg+V((AR.x-dx,y,zc))-gripw()
        fist('r',GDEG);thumbgrip()
def thumbover():   # นิ้วโป้งพาดทับนิ้วชี้กับนิ้วกลางที่กำอยู่
    bpy.context.view_layer.update();n,d=PN('l');i=P['index_02_l'];m_=P['middle_02_l'];ou=(P['index_02_l'].head-P['index_01_l'].head).normalized()
    for b,t in(('thumb_01_l',i.head.lerp(P['index_01_l'].head,.35)+n*.022),('thumb_02_l',i.tail+n*.004+ou*.014),('thumb_03_l',m_.tail+n*.002+ou*.014)):
        bpy.context.view_layer.update();q=P[b];c=(q.tail-q.head).normalized();e=(t-q.head).normalized();ax_=c.cross(e)
        if ax_.length>1e-6: rv(b,ax_.normalized(),math.degrees(c.angle(e)))
def _claw(t):   # กางกรงเล็บ (ขุม 5)
    s=math.sin(t*TAU);ik('l',V((AL_.x+.200,-.200,PV+.290+.008*s)),(.75,.45,-.55));palm('l',(-.10,-.98,.05),(.28,.06,.95));fist('l',(26,46,38),(0,-26,10,16))
    for n,a in(('index',-7),('ring',6),('pinky',13)): m_,d=PN('l');rv(n+'_01_l',m_,a)
def _calm(t):   # ยื่นฝ่ามือสั่งสุนัข (ขุม 6)
    s=math.sin(t*TAU);ik('l',V((AL_.x+.165,-.185,PV+.110+.008*s)),(.75,.55,-.20));palm('l',(.05,-.12,-1),(.45,-.88,.14));fist('l',(-4,8,6))
def _fistup(t): # กำหมัดหน้าเอว (ขุม 7)
    s=math.sin(t*TAU);ik('l',V((AL_.x+.080,-.205,PV+.185+.006*s)),(.85,.50,-.30));palm('l',(-.95,.05,.05),(-.10,-.92,.20));fist('l',(66,80,48));thumbover()
KCL=dict(claw=_claw,calm=_calm,fistup=_fistup)
