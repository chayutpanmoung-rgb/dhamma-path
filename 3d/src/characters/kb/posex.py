# ท่าของบอส 2 3 4
def _hold(tg0,ax,hint,pw,pf_,it=6):   # จับด้ามให้แกนชี้ตาม ax และจุดกำอยู่ที่ tg0
    ax=V(ax).normalized();tg=V(tg0)
    for _ in range(it):
        ik('r',tg,hint);palm('r',pw,pf_);a=axisw();r_=a.cross(ax)
        if r_.length>1e-5: rv('hand_r',r_.normalized(),math.degrees(a.angle(ax)))
        tg=tg+(V(tg0)-gripw())
    fist('r',GDEG);thumbgrip()
def poseR(t,w):
    s=math.sin(t*TAU);b=(.010*math.cos(2*t*TAU) if w else .006*s)
    if K['weapon']=='axe': _hold((AR.x-.215,-.300,PV+.245+b),(-.22,-.30,.93),(-.80,.50,-.45),(.96,-.05,0),(.02,-.97,-.10))
    elif K['weapon']=='hammer': _hold((AR.x-.245,-.265,PV+.115+b),(-.26,-.12,.96),(-.85,.45,-.35),(1,0,0),(0,-1,0))
    else: _hold((AR.x-.175,-.300,PV+.270+b),(-.16,-.26,.95),(-.80,.50,-.45),(.96,-.05,0),(.02,-.97,-.10))
def thumbL():   # พับหัวแม่มือทับนิ้วในกำปั้นซ้าย
    bpy.context.view_layer.update();n,d=PN('l');a,b=P['index_02_l'],P['middle_02_l'];T1=((a.head+a.tail)/2).lerp((b.head+b.tail)/2,.55)+n*.004+d*.012
    for nm in('thumb_01_l','thumb_02_l','thumb_03_l'):
        bpy.context.view_layer.update();q=P[nm];c=(q.tail-q.head).normalized();w_=(T1-q.head).normalized();ax_=c.cross(w_)
        if ax_.length>1e-6: rv(nm,ax_.normalized(),math.degrees(c.angle(w_))*(.8 if nm=='thumb_01_l' else 1))
def poseL(t,w):
    s=math.sin(t*TAU);b=(.010*math.cos(2*t*TAU) if w else .006*s);L_=K['left']
    if L_=='inkbox': ik('l',V((AL_.x-.020,-.255,PV+.205+b)),(.85,.5,-.4));palm('l',(0,-.12,1),(-.50,-.86,.02));fist('l',(16,24,14))
    elif L_=='open': ik('l',V((AL_.x+.085,-.235,PV+.215+b)),(.85,.5,-.4));palm('l',(-.05,-.25,1),(.10,-.98,-.05));fist('l',(10,18,12))
    elif w: fist('l',(56,70,44));thumbL()
    else: ik('l',V((AL_.x+.135,-.045,PV+.045)),(.75,.65,-.1));palm('l',(-.85,.35,0),(-.05,-.22,-1));fist('l',(58,72,46));thumbL()
    if K.get('smoke') and w is not None: rv('wind',(0,1,0),4.0*math.sin(t*TAU));rv('wind',(0,0,1),7*math.sin(t*TAU+1.2))
