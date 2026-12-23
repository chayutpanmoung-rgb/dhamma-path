# ท่ายืนสง่าของเทพ: จับกระบองสองมือ ชูวชิระ หงายฝ่ามือรองดวงแก้ว
mx_=lambda v:V((-v.x,v.y,v.z))
HI={s:arm.data.bones['hand_'+s].matrix_local.inverted() for s in 'lr'};GCs={'r':GC_,'l':mx_(GC_)};GAs={'r':ga,'l':mx_(ga)};GDs={'r':gd,'l':mx_(gd)};GNs={'r':gn,'l':mx_(gn)}
TH_=lambda s:P['hand_'+s].matrix@HI[s]
def gripw(s): bpy.context.view_layer.update();return TH_(s)@GCs[s]
def axisw(s): bpy.context.view_layer.update();return (TH_(s).to_3x3()@GAs[s]).normalized()
def fist(s,deg):
    for nme,k_ in(('index',.96),('middle',1),('ring',1.02),('pinky',1.04)):
        for j,m_ in(('01',deg[0]),('02',deg[1]),('03',deg[2])):
            bpy.context.view_layer.update();ax_=TH_(s).to_3x3()@REFAX[s];rv(f'{nme}_{j}_{s}',ax_.normalized(),m_*k_)
def thumbgrip(s):
    bpy.context.view_layer.update();T_=TH_(s);W=lambda x,y,z:T_@(GCs[s]+GDs[s]*x+GAs[s]*y+GNs[s]*z);r=RH
    for n,t in(('thumb_01_',W(-.016,.034,r+.012)),('thumb_02_',W(.010,.026,r+.014)),('thumb_03_',W(r+.012,.016,r*.55))):
        bpy.context.view_layer.update();b=P[n+s];c=(b.tail-b.head).normalized();d=(t-b.head).normalized();ax_=c.cross(d)
        if ax_.length>1e-6: rv(n+s,ax_.normalized(),math.degrees(c.angle(d)))
REFAX={}
for s in 'lr':
    h,i_,p_=J['hand_'+s],J['index_01_'+s]-J['hand_'+s],J['pinky_01_'+s]-J['hand_'+s];n=i_.cross(p_).normalized();t_=J['thumb_02_'+s]-J['hand_'+s];n=n if n.dot(t_)>0 else -n;d=((i_+p_)/2).normalized();REFAX[s]=d.cross(n).normalized()
def hold(s,tg0,ax,hint,pw,pf_,it=7):   # แกนของด้ามชี้ ax จุดกำอยู่ที่ tg0
    ax=V(ax).normalized();tg=V(tg0)
    for _ in range(it):
        ik(s,tg,hint);palm(s,pw,pf_);a=axisw(s);r_=a.cross(ax)
        if r_.length>1e-5: rv('hand_'+s,r_.normalized(),math.degrees(a.angle(ax)))
        tg=tg+(V(tg0)-gripw(s))
    fist(s,GDEG);thumbgrip(s)
YC=K.get('clubY',-.275)
def lordpose(t,w):
    s=math.sin(t*TAU);b=.010*math.cos(2*t*TAU) if w else 0
    if not w:
        st=5 if YK else 2.5
        for q,k in(('l',1),('r',-1)): rv('thigh_'+q,(0,1,0),-k*st);rv('foot_'+q,(0,1,0),k*st);rv('foot_'+q,(0,0,1),k*9)
        bpy.context.view_layer.update();mv(J['foot_l'].z-P['foot_l'].head.z)
    if PRP=='club':
        if w: hold('r',(AR.x-.150,-.235,ZCL+.050+b),(0,0,1),(-.85,.45,-.35),(1,0,0),(0,-1,0));fist('l',(20,28,18))
        else:
            hold('r',(0,YC,ZCL),(0,0,1),(-.95,.30,-.30),(.62,.78,0),(.78,-.62,0));hold('l',(0,YC,ZCL+.088),(0,0,1),(.95,.30,-.30),(-.62,.78,0),(-.78,-.62,0))
    elif PRP=='vajra':
        hold('r',(AR.x-.085,-.255,NK.z-.150+b+.004*s*(not w)),(-.16,.26,.95),(-.55,.30,-.95),(.97,.05,.1),(.05,-.95,.26));fist('l',(12,18,12))
    else:
        ik('r',V((AR.x-.055,-.225,PV+.215+b+.004*s*(not w))),(-.60,.40,-.80));palm('r',(.04,-.06,1),(-.12,-.99,.0));fist('r',(-3,-9,-7));fist('l',(12,18,12))
    if t==0: print('GRIP',w,[[round(q,3) for q in gripw(s_)] for s_ in 'rl'],[[round(q,3) for q in axisw(s_)] for s_ in 'rl'])
LB=['clavicle_l','upperarm_l','lowerarm_l','hand_l']+[f'{n}_{j}_l' for n in('index','middle','ring','pinky','thumb') for j in('01','02','03')]
def bow(t):
    k=math.sin(min(1,t*2)*math.pi/2) if t<.5 else math.sin(min(1,(1-t)*2)*math.pi/2);rv('neck_01',(1,0,0),6*k);rv('head',(1,0,0),7*k)
    if PRP=='club': return
    q0={n:P[n].rotation_quaternion.copy() for n in LB}   # มือซ้ายทาบอกรับไหว้
    ik('l',V((.085,-.205,NK.z-.185)),(.85,.25,-.55));palm('l',(-.05,1,-.05),(-.93,-.12,.34));fist('l',(5,9,6));bpy.context.view_layer.update();q1={n:P[n].rotation_quaternion.copy() for n in LB}
    for n in LB:
        a,b=q0[n],q1[n]
        if a.dot(b)<0: b=-b
        P[n].rotation_quaternion=a.slerp(b,k)
    bpy.context.view_layer.update()
