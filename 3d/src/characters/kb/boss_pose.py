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
exec(open(RR+'kb/posex.py').read())
def bosspose(t,w):
    s=math.sin(t*TAU);st=K['stance']
    if not w:
        for q,k in(('l',1),('r',-1)): rv('thigh_'+q,(0,1,0),-k*st);rv('foot_'+q,(0,1,0),k*st);rv('foot_'+q,(0,0,1),k*9)
        bpy.context.view_layer.update();mv(J['foot_l'].z-P['foot_l'].head.z)
    if K['weapon'] in('axe','hammer','lotus'): poseR(t,w)
    elif K['weapon']=='sword':
        tg=V((AR.x-.235,-.27,PV+.27+.010*s*(not w)))
        ik('r',tg,(-.80,.50,-.45));palm('r',(.96,-.05,0),(.02,-.97,-.10));rv('hand_r',(0,1,0),-13);rv('hand_r',(1,0,0),8);fist('r',GDEG);thumbgrip()
    else:
        zc=1.069+(.035+.018*math.cos(2*t*TAU) if w else 0);tg=V((AR.x-.215,-.215,zc))
        for _ in range(5):
            ik('r',tg,(-.80,.5,-.35));palm('r',(1,0,0),(0,-1,0));a=axisw();r_=a.cross(V((0,0,1)))
            if r_.length>1e-5: rv('hand_r',r_.normalized(),math.degrees(a.angle(V((0,0,1)))))
            e=V((AR.x-.215,-.27,zc))-gripw();0 and print('it',[round(q,3) for q in tg],[round(q,3) for q in P['hand_r'].head],[round(q,3) for q in gripw()],[round(q,3) for q in P['upperarm_r'].head],[round(q,3) for q in P['lowerarm_r'].head]) if t==0 else 0;tg=tg+e
        fist('r',GDEG);thumbgrip()
    if t==0: print('GRIP',w,[round(q,3) for q in gripw()],[round(q,3) for q in axisw()])
    if K['left'] in('inkbox','open','fist'): poseL(t,w)
    elif not w:
        if K['left']=='hip': ik('l',V((WX+.028,.030,PV+.128)),(1,.42,-.05));palm('l',(-.90,-.1,-.3),(-.30,-.88,-.34));fist('l',(14,26,18))
        else: ik('l',V((AL_.x+.100,-.050,PV+.005)),(.55,.8,-.1));palm('l',(-.85,.35,0),(-.05,-.22,-1));fist('l',(52,66,42),(-20,28,22,26))
    else: fist('l',(26,34,22))
    if K.get('wind'): rv('wind',(0,0,1),120*t)
def bow(t): k=math.sin(min(1,t*2)*math.pi/2) if t<.5 else math.sin(min(1,(1-t)*2)*math.pi/2);rv('neck_01',(1,0,0),7*k);rv('head',(1,0,0),9*k)
WX=max(abs(v.co.x) for v in go_belt.data.vertices) if 0 else K.get('waistx',.165)
