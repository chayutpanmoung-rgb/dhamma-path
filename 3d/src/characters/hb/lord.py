# ปั้นเทพผู้ปกครองสวรรค์ชั้น 4-6: python3 lord.py <lord4|lord5|lord6> [quick] · อ่าน boss.py มาแก้ในหน่วยความจำ ไม่แตะไฟล์เดิม
import sys
HB='/home/claude/real/hb/'
b_=open('/home/claude/real/boss.py').read()
def su(s,a,b,n=1):
    assert a in s,('ไม่พบ lord',a[:70]);return s.replace(a,b,n)
b_=su(b_,"KEY=sys.argv[1]","exec(open(HB+'lord_spec.py').read())\nKEY=sys.argv[1]")
b_=su(b_,"w*(1-K['mass']))","w*(1-K['mass']-K['lean'])),(f'macrodetails/universal-{G}-{ag}-averagemuscle-averageweight',w*K['lean'])")
b_=b_.replace("RR+'boss_parts.py'","HB+'lord_parts.py'").replace("RR+'boss_quick.py'","HB+'lord_quick.py'").replace("RR+'boss_skin.py'","HB+'lord_skin.py'").replace("RR+'boss_pose.py'","HB+'lord_pose.py'").replace("RR+'boss_bake.py'","HB+'lord_bake.py'").replace("RR+'boss_mat.py'","HB+'lord_mat.py'")
b_=su(b_,"(['wind'] if K.get('wind') else [])","K.get('xb',[])")
b_=su(b_,"IB_=f_.index(\"action('walk'\")","""f_=sub(f_,"m.ratio=.20 if q3>=1 else .14","m.ratio=K['skinratio']")
f_=sub(f_,"exec(open(HB+'lord_bake.py').read())","wpn=[o for o in gold+hig if TRI.get(o.name.split('.')[0],(0,''))[1] in('@hand_r','@orba','@orbb')];[setattr(o,'hide_render',True) for o in wpn];print('wpn',len(wpn));exec(open(HB+'lord_bake.py').read())")
f_=sub(f_,"aos=bk('AO',bo,ms,1024,16)[...,0]","aos=bk('AO',bo,ms,1024,24)[...,0];[setattr(o,'hide_render',False) for o in wpn]")
f_=sub(f_,"        P['pelvis'].keyframe_insert('location',frame=fr)","        P['pelvis'].keyframe_insert('location',frame=fr);[P[n].keyframe_insert('location',frame=fr) for n in K.get('xb',[])]")
f_=sub(f_,"        for n in ORD+FG","        for n in ORD+FG+K.get('xb',[]):\\n            q_=P[n].rotation_quaternion.copy()\\n            if fr>0 and q_.dot(QP[n])<0: q_.negate();P[n].rotation_quaternion=q_\\n            QP[n]=q_\\n        for n in ORD+FG")
f_=sub(f_,"np.clip(up2(ao1,S_),0,1)","np.clip(up2(ao1,S_),.42,1)")
f_=sub(f_,'p.z)*.62;w=','p.z)*.86;w=')
f_=sub(f_,"acts=[]","acts=[];QP={}")
f_=f_.replace("R+'out/","'/tmp/hb/out/").replace("os.makedirs(R+'out'","os.makedirs('/tmp/hb/out'")
IB_=f_.index("action('walk'")""")
exec(compile(b_,'lordb','exec'))
