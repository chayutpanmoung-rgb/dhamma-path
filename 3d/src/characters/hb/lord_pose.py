_ps=open(RR+'boss_pose.py').read();exec(_ps[:_ps.index('def bosspose')])
def setxb(n,c,ang):
    b=P[n];bpy.context.view_layer.update();b.matrix=M.Translation(c)@M.Rotation(math.radians(ang),4,'Z')@arm.data.bones[n].matrix_local.to_3x3().to_4x4()
def bosspose(t,w):
    s=math.sin(t*TAU);st=K['stance'];wp_=K['weapon']
    if not w:
        for q,k in(('l',1),('r',-1)): rv('thigh_'+q,(0,1,0),-k*st);rv('foot_'+q,(0,1,0),k*st);rv('foot_'+q,(0,0,1),k*7)
        bpy.context.view_layer.update();mv(J['foot_l'].z-P['foot_l'].head.z)
    else: rv('upperarm_l',(0,1,0),-10 if KEY=='lord6' else -3)
    if wp_=='lotus':
        ik('r',V((AR.x-.045,-.225,NK.z-.265+.005*s*(not w))),(-.70,.45,-.75));palm('r',(.93,.25,.05),(.22,-.96,.12));rv('hand_r',(0,1,0),-9);fist('r',GDEG);thumbgrip()
    elif wp_=='sceptre':
        ik('r',V((AR.x-.120,-.225,PV+.275+.005*s*(not w))),(-.75,.5,-.6));palm('r',(.95,.10,0),(.05,-.97,.02));rv('hand_r',(0,1,0),-7);rv('hand_r',(1,0,0),6);fist('r',GDEG);thumbgrip()
    else:
        ik('r',V((AR.x-.125,-.205,NK.z-.155+.006*s*(not w))),(-.35,.35,-.9));palm('r',(.10,-.22,.97),(-.50,-.84,-.10));fist('r',(4,7,6));[rv(n+'_01_r',PN('r')[0],k) for n,k in(('index',-5),('pinky',6))];rv('thumb_01_r',PN('r')[1],-10)
        bpy.context.view_layer.update();T_=P['hand_r'].matrix@HRI;c=T_@(hR+gd*.085+gn*.012);k=t
        if w: setxb('orba',c,-90*t);setxb('orbb',c,55+26*s)
        else: setxb('orba',c,-180*t);setxb('orbb',c,55+360*t)
    if t==0: print('GRIP',w,[round(q,3) for q in gripw()],[round(q,3) for q in axisw()])
    if not w:
        lf=K['left']
        if lf=='open': ik('l',V((AL_.x+.075,-.085,PV+.045+.003*s)),(.6,.75,-.2));palm('l',(-.62,-.70,.10),(.10,-.30,-.95));fist('l',(3,6,5))
        elif lf=='belly': ik('l',V((AL_.x-.060,-.235,PV+.185+.004*s)),(.75,.45,-.55));palm('l',(-.15,-.10,.95),(-.80,-.58,.0));fist('l',(5,9,8))
        else: ik('l',V((AL_.x+.085,-.215,PV+.150+.004*s)),(.6,.6,-.5));palm('l',(-.10,-.45,.88),(.22,-.92,-.20));fist('l',(4,8,7))
def bow(t): k=math.sin(min(1,t*2)*math.pi/2) if t<.5 else math.sin(min(1,(1-t)*2)*math.pi/2);rv('spine_03',(1,0,0),2.5*k);rv('neck_01',(1,0,0),6*k);rv('head',(1,0,0),7*k)
