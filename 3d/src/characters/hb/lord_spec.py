_f=[('eyes/%s-eye-scale-incr'%q,.42) for q in 'lr']+[('eyes/%s-eye-height2-incr'%q,.22) for q in 'lr']+[('eyes/%s-eye-corner2-up'%q,.22) for q in 'lr']+[('eyes/%s-eye-push2-out'%q,.30) for q in 'lr']+[('eyes/%s-eye-bag-decr'%q,.6) for q in 'lr']+[('eyes/%s-eye-epicanthus-out'%q,.5) for q in 'lr']\
 +[('nose/nose-scale-horiz-decr',.35),('nose/nose-width3-decr',.35),('nose/nose-greek-incr',.45),('nose/nose-flaring-decr',.6),('nose/nose-point-width-decr',.3),('mouth/mouth-angles-up',.25),('mouth/mouth-scale-horiz-incr',.12),('mouth/mouth-upperlip-height-decr',.30),('mouth/mouth-lowerlip-height-decr',.25),('mouth/mouth-scale-depth-decr',.35),('head/head-oval',.35),('chin/chin-prominent-incr',.25),('chin/chin-height-incr',.12),('cheek/l-cheek-bones-incr',.2),('cheek/r-cheek-bones-incr',.2)]\
 +[('neck/neck-scale-horiz-decr',.1),('torso/torso-vshape-incr',.3),('torso/measure-shoulder-dist-incr',.3)]
_c=dict(skin='young_asian_male',lash=0,eyew=(0,.25,0),mouthw=(0,.42),nosew=0,mass=0,lean=.78,lord=1,iris=(1,1,1),hue=0,skinr=.52,skinratio=.17,iron='4b494d',wind=0,stance=2.2,stride=14,browm=0,brow_w=1,tusk=(0,0),hairc='15100f',cuff='gold')
BOSS.update(
 # 4 ดุสิต: ท้าวสันดุสิต ฟ้า-ขาว ทองอ่อน ชฎากลีบบัว ถือดอกบัวก้านยาว
 lord4=dict(_c,tg=_f+[('head/head-round',.25)],smile=.40,brow_w=1.12,tan=(1.0,.835,.70),lipc=(.42,.105,.085),blush=.12,skinc=(.62,.40,.28),browc='2a1c16',
  metal=dict(A='f1d99c',B='b8955a',gem='2f86d6',gem2='9ad4f2'),crown=dict(tiers=4,h=.27,cap='gold',flames=0,fh=0,rim=0),
  tunic='5a9ccb',tpat='f3ead0',tpat2='bfe0f4',pants='dfe7ec',pat='5aa6dc',pat2='d9bd78',motif='lotus',hem=('6fb4e4','d9bd78'),panel='78bdea',panel2='e4ebef',edge='dcc07c',sash='e8edf0',
  karb=(.092,.158),weapon='lotus',rh=.0085,left='open'),
 # 5 นิมมานรดี: ท้าวสุนิมมิต ชมพูกุหลาบ-ทอง ชฎาดอกไม้ไหว ของวิเศษโคจรเหนือฝ่ามือ
 lord5=dict(_c,tg=_f+[('chin/chin-triangle',.35),('eyes/l-eye-scale-incr',.12),('eyes/r-eye-scale-incr',.12)],smile=.46,brow_w=.92,tan=(1.05,.81,.72),lipc=(.48,.075,.085),blush=.22,skinc=(.66,.37,.27),browc='3a1c16',
  metal=dict(A='efb84e',B='b26f2a',gem='e01f66',gem2='ff9cc4'),crown=dict(tiers=2,h=.185,cap='gold',flames=0,fh=0,rim=0),
  tunic='d9487f',tpat='f7d58c',tpat2='ffd0e0',pants='ad2a62',pat='f0c060',pat2='ffb6d0',motif='flower',hem=('f4a6c2','efb84e'),panel='f6b4cb',panel2='a8265c',edge='efb84e',sash='f6b4cb',
  karb=(.092,.164),weapon='none',rh=.0138,left='belly'),
 # 6 ปรนิมมิตวสวัตดี: ท้าววสวัตดี ทองสว่าง-งาช้าง มงกุฎสูงสุด พัดรัศมีหลังมงกุฎ ผ้าคลุมบ่า คทาทอง
 lord6=dict(_c,tg=_f+[('head/head-rectangular',.4),('chin/chin-width-incr',.25),('chin/chin-prominent-incr',.2),('torso/torso-scale-horiz-incr',.2)],smile=.36,brow_w=1.32,tan=(.98,.755,.53),lipc=(.36,.090,.050),blush=.12,skinc=(.64,.39,.19),browc='241610',
  metal=dict(A='ffc53c',B='c27f1c',gem='c4102e',gem2='ffb43a'),crown=dict(tiers=6,h=.40,cap='gold',flames=9,fh=.062,rim=11),
  tunic='efd595',tpat='b9740f',tpat2='c4102e',pants='d39a2c',pat='f6e3b0',pat2='b81a30',motif='kanok',hem=('efd9a0','ffc53c'),panel='fbedc4',panel2='a81a2c',edge='f2b632',sash='f0e4c8',cape='e2c98c',capeb='bd8420',
  karb=(.092,.180),weapon='sceptre',rh=.0105,left='offer'))
