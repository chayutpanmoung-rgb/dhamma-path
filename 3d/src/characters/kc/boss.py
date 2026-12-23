# ปั้นนายนิรยบาลประจำขุม (ยักษ์แบบไทย): python3 boss.py <key> [quick]
# ใช้ cast.py + fin2.py เดิมทั้งชุดโดยแก้ข้อความในหน่วยความจำ ไม่แตะไฟล์เดิม · เพิ่มขุมใหม่ = เพิ่มแถวใน BOSS
import sys
E_='expression/units/asian/'
_lr=lambda n,w:[(n%q,w) for q in 'lr']
_LR=lambda n,w:[(E_+n%q,w) for q in('left','right')]
# หน้ายักษ์พื้นฐาน: ตาโพลง ปีกจมูกบาน แสยะเห็นฟัน หูแหลม
FACE=[('nose/nose-flaring-incr',1.),('nose/nose-width3-incr',.9),('nose/nose-hump-incr',.6),('nose/nose-point-width-incr',.5),('nose/nose-volume-incr',.3),('nose/nose-curve-convex',.5)]+_LR('nose-%s-dilatation',1.)+_LR('nose-%s-elevation',.5)\
 +_LR('eyebrows-%s-extern-up',1.)+_LR('eyebrows-%s-down',.75)+_lr('eyes/%s-eye-scale-incr',1.)+_lr('eyes/%s-eye-height2-incr',.8)+_lr('eyes/%s-eye-corner2-up',1.)+_LR('eye-%s-opened-up',.8)+_lr('eyes/%s-eye-bag-incr',.4)\
 +[('chin/chin-width-incr',.8),('chin/chin-prominent-incr',.6),('chin/chin-bones-incr',.4),('cheek/l-cheek-bones-incr',.8),('cheek/r-cheek-bones-incr',.8)]\
 +_lr('ears/%s-ear-shape-pointed',1.)+_lr('ears/%s-ear-scale-incr',.7)+_lr('ears/%s-ear-lobe-incr',1.)+[('neck/neck-scale-horiz-incr',1.),('neck/neck-scale-depth-incr',.8),('torso/torso-vshape-incr',.6),('torso/torso-scale-horiz-incr',.5),('neck/neck-scale-vert-decr',.9)]
SNARL=[('mouth/mouth-scale-horiz-incr',1.3),(E_+'mouth-upward-retraction',.75),(E_+'mouth-parling',.35),(E_+'mouth-depression-retraction',.35),('mouth/mouth-angles-down',.8)]
BOSS=dict(
 # 1 สัญชีพนรก: ผิวแดงเข้ม ดาบ ลมกรรม
 boss1=dict(tg=FACE+SNARL,eyew=(.95,.25,.075),mouthw=(.34,.42),nosew=.28,mass=0,skinc=(.33,.014,.011),lipc=(.13,.012,.012),iris=(1.25,.62,.08),
  hairc='160b0a',browc='140907',browm=0,brow_w=1.25,tusk=(.042,.0082),
  metal=dict(A='e6ad3c',B='a8641c',gem='b0182a',gem2='0f7a55'),
  crown=dict(tiers=3,h=.150,cap='gold',flames=7,fh=.050,rim=0),
  pants='123f3c',pat='d9a441',panel='32204f',panel2='7c1420',edge='e8b545',cuff='gold',
  chest='sangwan',weapon='sword',wyaw=58,wind=1,stance=6,left='hip'),
 # 8 อเวจีมหานรก: ผิวดำแตกลายไฟ โซ่เหล็ก กระบองเหล็ก
 boss8=dict(tg=FACE+SNARL+[('chin/chin-width-incr',.4),('head/head-square',.4),('torso/torso-scale-horiz-incr',.6),('torso/torso-scale-depth-incr',.7),('torso/torso-muscle-pectoral-incr',.8),('torso/torso-muscle-dorsi-incr',.6)]+_lr('arms/%s-upperarm-muscle-incr',1.)+_lr('arms/%s-upperarm-shoulder-muscle-incr',1.)+_lr('arms/%s-lowerarm-muscle-incr',1.)+_lr('arms/%s-upperarm-scale-horiz-incr',.6)+_lr('arms/%s-lowerarm-scale-horiz-incr',.6)+_lr('hands/%s-hand-scale-incr',.6),eyew=(1.0,.25,.085),mouthw=(.42,.42),nosew=.34,mass=.6,skinc=(.062,.050,.047),lipc=(.018,.012,.012),iris=(2.2,.8,.12),cracks=1,skinr=.70,emk=1.25,eyeglow=1,
  hairc='0d0b0c',browc='d99a34',browm=1,brow_w=1.4,tusk=(.054,.0105),
  metal=dict(A='d59a35',B='7f4715',gem='d8330a',gem2='d8330a'),iron='4b494d',
  crown=dict(tiers=5,h=.250,cap='iron',flames=9,fh=.066,rim=10),
  pants='2a1012',pat='b8742a',panel='17141a',panel2='6d1510',edge='d59a35',cuff='iron',
  chest='chains',karb=(.102,.186),hue=.25,weapon='mace',wind=0,stance=8,left='chain'))
exec(open('/home/claude/real/kc/kc_spec.py').read())
KEY=sys.argv[1];QUICK=len(sys.argv)>2;B_K=BOSS[KEY]
RR='/home/claude/real/'
s_=open(RR+'cast.py').read();f_=open(RR+'fin2.py').read()
def sub(s,a,b,n=1):
    assert a in s,('ไม่พบ',a[:60]);return s.replace(a,b,n)
s_=sub(s_,"K=SPEC[KEY];","SPEC[KEY]=dict(dict(g='male',muscle=1,skin='middleage_asian_male',wear='boss',tan=(1,1,1),smile=0,angry=0,sad=1e-9),**B_K);K=SPEC[KEY];K['sad']=0;")
s_=sub(s_,"L.append((f'macrodetails/universal-{G}-{ag}-maxmuscle-averageweight',w))","L+=[(f'macrodetails/universal-{G}-{ag}-maxmuscle-averageweight',w*(1-K['mass'])),(f'macrodetails/universal-{G}-{ag}-maxmuscle-maxweight',w*K['mass'])]")
s_=sub(s_,"if not K.get('angry') and not K.get('sad'):","L+=K['tg']\nif 0:")
s_=sub(s_,"else: L+=[(f'eyes/{q}-eye-scale-incr',.12) for q in 'lr']","")
s_=sub(s_,"ex='ASSET={}\\n';S0='/home/claude/real/sys/'","ex='ASSET={}\\n';S0='/home/claude/real/sys/';ex+=asset('teeth',S0+'teeth/teeth_shape01/teeth_shape01.mhclo',S0+'teeth/teeth_shape01/teeth_shape01.obj')"+("+asset('tongue',S0+'tongue/tongue01/tongue01.mhclo',S0+'tongue/tongue01/tongue01.obj')" if B_K.get('tongue') else ''))
WARP='''
def _warp():
    a_,r0_,fw_=K['eyew']
    for q_ in 'lr':
        c_=co[idx(f'joint-{q_}-eye')].mean(0);d_=co-c_;r_=np.linalg.norm(d_*np.array([1,1,.8]),axis=1);w_=np.exp(-(r_/r0_)**2)[:,None];co[:]=co+d_*w_*np.array([a_*.95,a_,a_*.8])+w_*np.array([0,0,fw_])
    a_,r0_=K['mouthw'];c_=co[idx('helper-upper-teeth')+idx('helper-lower-teeth')].mean(0)+np.array([0,0,.22]);d_=co-c_;r_=np.linalg.norm(d_*np.array([.8,1.25,.7]),axis=1);w_=np.exp(-(r_/r0_)**2);co[:,0]+=d_[:,0]*w_*a_
    c_=np.array([0,(co[idx('joint-l-eye')].mean(0)[1]+c_[1])/2-.02,c_[2]]);d_=co-c_;r_=np.linalg.norm(d_*np.array([1,1,.6]),axis=1);w_=np.exp(-(r_/.2)**2);co[:,0]+=d_[:,0]*w_*K['nosew']
_warp()
'''
s_=sub(s_,"\nexec(compile(src,'base','exec'))","\nsrc=src.replace('gz=co[',WARP+'gz=co[',1)\nexec(compile(src,'base','exec'))")
s_=sub(s_,"print('parts',len(cloth)","exec(open(RR+'kc/boss_parts.py').read())\nif QUICK and sys.argv[2]=='pose':\n    import numpy as np;_a=f_.index('P=arm.pose.bones;BN');_b=IB_;H0=0;exec(f_[_a:_b]);reset();print('REST',gripw(),axisw());idle(0);reset();walk(.2);sys.exit()\nif QUICK: exec(open(RR+'kc/boss_quick.py').read());sys.exit()\nprint('parts',len(cloth)")
# ---- ขั้นจบ: น้ำหนัก วัสดุ ลายผิว ท่าถืออาวุธ
f_=sub(f_,"for o in gold:\n","hig=[]\nfor o in gold:\n    if MATG[o.name]=='gold': q=o.copy();q.data=o.data.copy();sc.collection.objects.link(q);hig.append(q)\nfor o in gold:\n")
f_=sub(f_,"elif part=='head': w={'head':1}","elif callable(part): w=part(v.co)\n        elif part[0]=='@': w={part[1:]:1}\n        elif part=='head': w={'head':1}")
f_=sub(f_,"if KEY=='guard': g_=sl_","if 0: g_=sl_")
f_=sub(f_,"sl_=sl_*np.array(K['tan'])*np.power","exec(open(RR+'kc/boss_skin.py').read())\nsl_=sl_*np.array(K['tan'])*np.power")
f_=sub(f_,"cc=cc*(1+.03*rng","cc=clothpat(cc);cc=cc*(1+.03*rng")
f_=sub(f_,"bo=mk('skin',PC,F,uv,FT);","bo=mk('skin',PC,F,uv,FT)\nfor g_ in body.vertex_groups: bo.vertex_groups.new(name=g_.name)\nfor v in body.data.vertices:\n    for g_ in v.groups:\n        if g_.weight>.004: bo.vertex_groups[body.vertex_groups[g_.group].name].add([v.index],g_.weight,'REPLACE')\n")
f_=sub(f_,'smooth(bo);skinw(bo)','smooth(bo);print("vg",len(bo.vertex_groups),len(bo.data.vertices[9].groups))')
f_=sub(f_,"el-a);aim2('lowerarm_'+s","el-a);bpy.context.view_layer.update();aim2('lowerarm_'+s")
f_=sub(f_,'lows=[];','for o in cloth:\n    if TRI[o.name][1]==\'@hand_r\': o.data.transform(M.Translation((1.5,0,0)))\nlows=[];')
f_=sub(f_,"nor=bk('NORMAL'","exec(open(RR+'kc/boss_bake.py').read())\nnor=bk('NORMAL'")
i_=f_.index("setm(lo,mat('cloth'");i2_=f_.index("def tex(src_,mul");f_=f_[:i_]+"exec(open(RR+'kc/boss_mat.py').read())\n"+f_[i2_:]
f_=sub(f_,"if gold: go=join(gold,'gold');setm(go,mat('gold',None,None,.30,False,.92,'e3a93a'));objs.append(go)","metals()")
f_=sub(f_,"def walk(t):","exec(open(RR+'kc/boss_pose.py').read())\ndef walk(t):")
f_=sub(f_,"        if gu and q=='r': continue\n","        if q=='r': continue\n")
f_=sub(f_,"    if gu: spearhold()\n    if KEY=='sinner': rv('spine_01',(1,0,0),7);rv('spine_03'","    bosspose(t,1)\n    if 0: rv('spine_01',(1,0,0),7);rv('spine_03'")
f_=sub(f_,"    if gu: spearhold()\n    if KEY=='sinner': rv('spine_01',(1,0,0),7);rv('head'","    bosspose(t,0)\n    if 0: rv('spine_01',(1,0,0),7);rv('head'")
i_=f_.index("def wai(t):");i2_=f_.index("action('walk'");f_=f_[:i_]+"def wai(t):\n    idle(t);bow(t)\n"+f_[i2_:]
f_=sub(f_,"AS=dict(","AS=B_K.get('stride',17) if 1 else dict(")
f_=sub(f_,"for n in ORD+FG:","for n in ORD+FG+(['wind'] if K.get('wind') else [])+(FLB if K.get('flame') else []):")
f_=sub(f_,"export_animations=True","export_vertex_color='MATERIAL',export_animations=True")
f_=sub(f_,'up2=lambda a,s:','for v in lo.data.vertices:\n    if v.co.x>1: v.co.x-=1.5\nup2=lambda a,s:')
s_=sub(s_,"exec(open('/home/claude/real/fin2.py').read())","exec(compile(f_,'fin2b','exec'))")
f_=f_.replace("R+'out/","'/tmp/kc/out/").replace("os.makedirs(R+'out'","os.makedirs('/tmp/kc/out'")
f_=sub(f_,'allB=bvh([hi]);',"allB=bvh([hi]+[o for o in gold if o.name.startswith('plate')]);")
IB_=f_.index("action('walk'")
exec(compile(s_,'castb','exec'))
