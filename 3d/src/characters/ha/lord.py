# ปั้นเทพผู้ปกครองสวรรค์ชั้น 1-3: python3 lord.py <lord1|lord2|lord3> [quick]
# ใช้ cast.py + fin2.py เดิมโดยแก้ข้อความในหน่วยความจำ (แบบเดียวกับ boss.py) ไม่แตะไฟล์เดิม
import sys,os
E_='expression/units/asian/'
_lr=lambda n,w:[(n%q,w) for q in 'lr']
_LR=lambda n,w:[(E_+n%q,w) for q in('left','right')]
# หน้าเทพ: รูปไข่ จมูกโด่งเรียว ตายาวหางตาเชิด ยิ้มละมุน
DEVF=[('head/head-oval',.55),('head/head-scale-horiz-decr',.18),('cheek/l-cheek-volume-decr',.25),('cheek/r-cheek-volume-decr',.25),('nose/nose-width2-decr',.3),('nose/nose-width3-decr',.45),('nose/nose-point-width-decr',.3),('nose/nose-scale-depth-incr',.25),('nose/nose-greek-incr',.25),('chin/chin-width-decr',.25),(E_+'mouth-corner-puller',.52),('mouth/mouth-cupidsbow-incr',.4),('mouth/mouth-scale-depth-decr',.6),('mouth/mouth-trans-backward',.35),('mouth/mouth-lowerlip-volume-decr',.35),('mouth/mouth-upperlip-volume-decr',.35),('mouth/mouth-upperlip-middle-down',.25),('mouth/mouth-angles-up',.25),('mouth/mouth-scale-horiz-incr',.12),('neck/neck-scale-vert-incr',.25)]\
 +_lr('eyes/%s-eye-scale-incr',1.)+_lr('eyes/%s-eye-corner2-up',.55)+_LR('eye-%s-closure',.20)+_LR('eyebrows-%s-extern-up',.35)+_lr('ears/%s-ear-lobe-incr',1.)+_lr('ears/%s-ear-scale-incr',.15)
YAKF=[('nose/nose-flaring-incr',.7),('nose/nose-width3-incr',.7),('nose/nose-hump-incr',.25),('nose/nose-point-width-incr',.4),('nose/nose-volume-incr',.2)]+_LR('nose-%s-dilatation',.5)+_LR('eyebrows-%s-extern-up',.7)+_lr('eyes/%s-eye-scale-incr',1.)+_lr('eyes/%s-eye-height2-incr',.35)+_lr('eyes/%s-eye-corner2-up',1.)+_LR('eye-%s-closure',.17)\
 +[('chin/chin-width-incr',.6),('chin/chin-prominent-incr',.4),('cheek/l-cheek-bones-incr',.4),('cheek/r-cheek-bones-incr',.4),('mouth/mouth-scale-horiz-incr',1.),(E_+'mouth-corner-puller',.7),('head/head-square',.2),('mouth/mouth-lowerlip-volume-incr',.4)]\
 +_lr('ears/%s-ear-shape-pointed',.8)+_lr('ears/%s-ear-scale-incr',.5)+_lr('ears/%s-ear-lobe-incr',1.)+[('neck/neck-scale-horiz-incr',.9),('neck/neck-scale-depth-incr',.7),('torso/torso-vshape-incr',.4),('torso/torso-scale-horiz-incr',.75),('torso/torso-scale-depth-incr',.5),('neck/neck-scale-vert-decr',.5)]+_lr('arms/%s-upperarm-muscle-incr',.6)+_lr('arms/%s-upperarm-shoulder-muscle-incr',.7)
DEVB=[('torso/torso-vshape-incr',.45),('torso/torso-scale-horiz-incr',.25)]+_lr('arms/%s-upperarm-shoulder-muscle-incr',.35)
LORD=dict(
 # 1 จาตุมหาราชิกา: ท้าวเวสสุวรรณ ยักษ์กายทอง กระบองยาวตั้งพื้นหน้าตัว
 lord1=dict(yak=1,tg=YAKF,body='max',mass=.35,eyew=(.95,.25,.060),mouthw=(.18,.42),nosew=.18,skinc=(.90,.395,.085),lipc=(.42,.11,.05),iris=(.95,.42,.10),skinr=.40,skinm=.20,hue=.2,
  hairc='160b0a',browc='1c100a',brow_w=1.05,tusk=(.021,.0046),
  metal=dict(A='f0b840',B='b06a1c',gem='c0142a',gem2='0f8a58'),
  crown=dict(kind='tier',tiers=5,h=.275,flames=9,fh=.060,rim=12),
  pants='7d0f1a',pat='f0bc4a',patn=22,panel='0f5a3c',panel2='14704a',edge='f0c050',hem='0f5a3c',jacket='830f1c',jpat='f0bc4a',jtrim='0f6a46',
  prop='club',karb=(.092,.215),ep=1.35),
 # 2 ดาวดึงส์: พระอินทร์ กายเขียวมรกต ชฎายอดแหลม ถือวชิระ
 lord2=dict(tg=DEVF+DEVB+[('chin/chin-prominent-incr',.35),('chin/chin-width-incr',.25),('head/head-rectangular',.3)],body='mid',mass=0,eyew=(.24,.24,.012),mouthw=(0,.42),nosew=0,skinc=(.032,.262,.110),lipc=(.30,.085,.058),iris=None,skinr=.43,skinm=.12,hue=.5,
  hairc='120d10',browc='14100e',brow_w=1.18,
  metal=dict(A='f3c24e',B='b97a22',gem='d8203a',gem2='f6f2e4'),
  crown=dict(kind='chada',h=.390,flames=7,fh=.058,rim=0),
  pants='e6d8b8',pat='c08a1e',patn=26,panel='0d6b48',panel2='efe2c4',edge='e8b040',hem='0d6b48',sash='f2e8d0',
  prop='vajra',karb=(.090,.176)),
 # 3 ยามา: ท้าวสุยาม ชุดม่วงเงิน ดวงแก้วเรืองแสงเหนือฝ่ามือ
 lord3=dict(tg=DEVF+DEVB+[('head/head-oval',.3),('nose/nose-scale-vert-incr',.15)],body='mid',mass=0,eyew=(.24,.24,.012),mouthw=(0,.42),nosew=0,skinc=None,tan=(1.02,.86,.73),lipc=(.40,.095,.080),iris=None,skinr=.50,hue=.5,
  hairc='171018',browc='1a1216',brow_w=1.,
  metal=dict(A='e6eaf4',B='8f95b4',gem='8a3fd0',gem2='f4d9ff'),
  crown=dict(kind='ray',h=.300,flames=7,fh=.052,rim=0),
  pants='54407f',pat='dfe3f2',patn=24,panel='c4c8de',panel2='7f66ae',edge='dfe2f0',hem='b9bed8',jacket='634a92',jpat='e2e4f4',jtrim='d4d8ea',
  prop='orb',karb=(.090,.172)))
KEY=sys.argv[1];QUICK=len(sys.argv)>2;B_K=LORD[KEY]
RR='/home/claude/real/';HA=RR+'ha/';TMP='/tmp/ha/'
s_=open(RR+'cast.py').read();f_=open(RR+'fin2.py').read()
def sub(s,a,b,n=1):
    assert a in s,('ไม่พบ',a[:60]);return s.replace(a,b,n)
MUS={'max':'maxmuscle','mid':'averagemuscle'}[B_K['body']]
s_=sub(s_,"K=SPEC[KEY];","SPEC[KEY]=dict(dict(g='male',muscle=1,skin='young_asian_male',wear='boss',tan=(1,1,1),smile=0,angry=0,sad=1e-9),**B_K);K=SPEC[KEY];K['sad']=0;")
s_=sub(s_,"L.append((f'macrodetails/universal-{G}-{ag}-maxmuscle-averageweight',w))","L+=[(f'macrodetails/universal-{G}-{ag}-"+MUS+"-averageweight',w*(1-K['mass']))]+([(f'macrodetails/universal-{G}-{ag}-maxmuscle-maxweight',w*K['mass'])] if K['mass'] else [])")
s_=sub(s_,"if not K.get('angry') and not K.get('sad'):","L+=K['tg']\nif 0:")
s_=sub(s_,"else: L+=[(f'eyes/{q}-eye-scale-incr',.12) for q in 'lr']","")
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
s_=sub(s_,"print('parts',len(cloth)","exec(compile(open(HA+'lord_parts.py').read(),'parts','exec'))\nif QUICK: exec(compile(open(HA+'lord_quick.py').read(),'quick','exec'));sys.stdout.flush();os._exit(0)\nprint('parts',len(cloth)")
f_=f_.replace("R+'out/'","TMP+'out/'").replace("R+'out'","TMP+'out'")
if os.environ.get('DRAFT'): f_=f_.replace('S_=1536','S_=640')
f_=sub(f_,"for o in gold:\n","hig=[];PROPS=[]\nfor o in gold:\n    if MATG[o.name]=='gold': PROPS+=[o] if TRI[o.name][1]=='@hand_r' else [];q=o.copy();q.data=o.data.copy();sc.collection.objects.link(q);hig.append(q);PROPS+=[q] if TRI[o.name][1]=='@hand_r' else []\nfor o in gold:\n")
f_=sub(f_,"elif part=='head': w={'head':1}","elif callable(part): w=part(v.co)\n        elif part[0]=='@': w={part[1:]:1}\n        elif part=='head': w={'head':1}")
f_=sub(f_,"if KEY=='guard': g_=sl_","if 0: g_=sl_")
f_=sub(f_,"sl_=sl_*np.array(K['tan'])*np.power","exec(compile(open(HA+'lord_skin.py').read(),'skin','exec'))\nsl_=sl_*np.array(K['tan'])*np.power")
f_=sub(f_,"cc=cc*(1+.03*rng","cc=clothpat(cc);cc=cc*(1+.03*rng")
f_=sub(f_,"bo=mk('skin',PC,F,uv,FT);","bo=mk('skin',PC,F,uv,FT)\nfor g_ in body.vertex_groups: bo.vertex_groups.new(name=g_.name)\nfor v in body.data.vertices:\n    for g_ in v.groups:\n        if g_.weight>.004: bo.vertex_groups[body.vertex_groups[g_.group].name].add([v.index],g_.weight,'REPLACE')\n")
f_=sub(f_,'smooth(bo);skinw(bo)','smooth(bo)')
f_=sub(f_,"m.ratio=.20 if q3>=1 else .14","m.ratio=K.get('bodyr',.20)")
f_=sub(f_,"el-a);aim2('lowerarm_'+s","el-a);bpy.context.view_layer.update();aim2('lowerarm_'+s")
f_=sub(f_,"nor=bk('NORMAL'","exec(compile(open(HA+'lord_bake.py').read(),'bake','exec'))\nnor=bk('NORMAL'")
i_=f_.index("setm(lo,mat('cloth'");i2_=f_.index("def tex(src_,mul");f_=f_[:i_]+"exec(compile(open(HA+'lord_mat.py').read(),'mat','exec'))\n"+f_[i2_:]
f_=sub(f_,"if gold: go=join(gold,'gold');setm(go,mat('gold',None,None,.30,False,.92,'e3a93a'));objs.append(go)","metals()")
f_=sub(f_,"def walk(t):","exec(compile(open(HA+'lord_pose.py').read(),'pose','exec'))\ndef walk(t):")
f_=sub(f_,"        if gu and q=='r': continue\n","        if q=='r': continue\n")
f_=sub(f_,"    if gu: spearhold()\n    if KEY=='sinner': rv('spine_01',(1,0,0),7);rv('spine_03'","    lordpose(t,1)\n    if 0: rv('spine_01',(1,0,0),7);rv('spine_03'")
f_=sub(f_,"    if gu: spearhold()\n    if KEY=='sinner': rv('spine_01',(1,0,0),7);rv('head'","    lordpose(t,0)\n    if 0: rv('spine_01',(1,0,0),7);rv('head'")
i_=f_.index("def wai(t):");i2_=f_.index("action('walk'");f_=f_[:i_]+"def wai(t):\n    idle(t);bow(t)\n"+f_[i2_:]
f_=sub(f_,"AS=dict(","AS=K.get('stride',16) if 1 else dict(")
f_=sub(f_,"export_animations=True","export_vertex_color='MATERIAL',export_animations=True")
f_=sub(f_,"    if len(o.vertex_groups)>1:","    if len(o.vertex_groups)>1:")
s_=sub(s_,"exec(open('/home/claude/real/fin2.py').read())","exec(compile(f_,'fin2b','exec'))")
exec(compile(s_,'castb','exec'))
