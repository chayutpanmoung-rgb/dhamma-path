# ยักษ์ลูกน้อง: python3 yak.py yak [quick|pose] · อ่าน boss.py มาแก้ในหน่วยความจำ ไม่แตะไฟล์ชุดบอส
import sys
b_=open('/home/claude/real/boss.py').read()
def su(s,a,b,n=1):
    assert a in s,('ไม่พบ yak',a[:70]);return s.replace(a,b,n)
ROW='''BOSS['yak']=dict(tg=[q for q in FACE if q[0]!='torso/torso-scale-horiz-incr']+SNARL,eyew=(.90,.25,.07),mouthw=(.30,.42),nosew=.26,mass=0,lean=.62,
  skinc=(.265,.180,.160),hue=0,lipc=(.060,.016,.014),iris=(1.25,.70,.10),skinr=.56,skinratio=.098,
  hairc='15100e',browc='15100e',browm=0,brow_w=1.15,tusk=(.027,.0066),
  metal=dict(A='b58a4a',B='6b4826',gem='5a1712',gem2='5a1712'),iron='4b494d',
  pants='26211f',pat='4a3e34',panel='4e2c20',panel2='4e2c20',edge='8a6a3c',sash='6b2c1e',strap='4a2f1e',
  weapon='spear',wyaw=90,wind=0,stance=7,crouch=9,left='ready',stride=17)
KEY=sys.argv[1]'''
b_=su(b_,"KEY=sys.argv[1]",ROW)
b_=su(b_,"w*(1-K['mass']))","w*(1-K['mass']-K['lean'])),(f'macrodetails/universal-{G}-{ag}-averagemuscle-averageweight',w*K['lean'])")
b_=b_.replace("RR+'boss_parts.py'","RR+'yak_parts.py'")
# ผิวเข้ม-อ่อนชัดขึ้น เพราะเกมย้อมสีตามความสว่างของภาพ
b_=su(b_,"exec(open(RR+'boss_skin.py').read())","exec(open(RR+'boss_skin.py').read().replace('**1.6;sca','**2.0;sca'))")
b_=su(b_,"exec(open(RR+'boss_mat.py').read())","exec(open(RR+'boss_mat.py').read().replace(\\\"steel=(.24,.25)\\\",\\\"steel=(.30,.35),wood=(.62,0)\\\"));liplow()") if 0 else b_
b_=su(b_,"IB_=f_.index(\"action('walk'\")","""f_=sub(f_,"m.ratio=.20 if q3>=1 else .14","m.ratio=K['skinratio']")
f_=sub(f_,"exec(open(RR+'boss_mat.py').read())","exec(open(RR+'boss_mat.py').read().replace('steel=(.24,.25)','steel=(.30,.35),wood=(.62,0)'));lipsplit(bo)")
f_=sub(f_,"exec(open(RR+'boss_bake.py').read())","wpn=[o for o in gold if TRI[o.name][1]=='@hand_r'];wpn+=[o for o in hig if (sum((v.co for v in o.data.vertices),V((0,0,0)))/len(o.data.vertices)-GC_).cross(ga).length<.03];[setattr(o,'hide_render',True) for o in wpn];print('wpn',len(wpn));exec(open(RR+'boss_bake.py').read())")
f_=sub(f_,"aos=bk('AO',bo,ms,1024,16)[...,0]","aos=bk('AO',bo,ms,1024,16)[...,0];[setattr(o,'hide_render',False) for o in wpn]")
f_=sub(f_,"bo.hide_render=True;ao1=bk('AO'","colr=fillmiss(colr);bo.hide_render=True;ao1=bk('AO'")
f_=sub(f_,"exec(open(RR+'boss_pose.py').read())","exec(yakpose(open(RR+'boss_pose.py').read()))")
IB_=f_.index("action('walk'")""")
exec(compile(b_,'bossy','exec'))
