BIG=[('torso/torso-scale-horiz-incr',.55),('torso/torso-scale-depth-incr',.5),('torso/torso-muscle-pectoral-incr',.6)]+_lr('arms/%s-upperarm-muscle-incr',.7)+_lr('arms/%s-upperarm-shoulder-muscle-incr',.7)+_lr('arms/%s-lowerarm-muscle-incr',.6)+_lr('hands/%s-hand-scale-incr',.4)
ROAR=[(E_+'mouth-open',1.75),('chin/chin-jaw-drop-incr',.6),('mouth/mouth-scale-horiz-incr',1.0),('mouth/mouth-scale-vert-incr',.5),(E_+'mouth-upward-retraction',.55),(E_+'mouth-depression-retraction',.35),('mouth/mouth-angles-down',.5)]
GRIN=[('mouth/mouth-scale-horiz-incr',1.5),(E_+'mouth-upward-retraction',1.0),(E_+'mouth-corner-puller',.30),(E_+'mouth-parling',.35),(E_+'mouth-depression-retraction',.2)]
CLEN=[('mouth/mouth-scale-horiz-incr',1.5),('mouth/mouth-scale-vert-incr',.5),(E_+'mouth-upward-retraction',.75),(E_+'mouth-parling',.55),(E_+'mouth-depression-retraction',.75),('mouth/mouth-angles-down',1.)]
def noface(*n): return [q for q in FACE if q[0].split('/')[-1] not in n]
BOSS.update(
 # 5 มหาโรรุวนรก: ผิวเขียวมรกตเข้ม มงกุฎกลีบบัวเหล็ก อ้าปากคำราม
 boss5=dict(tg=noface('neck-scale-vert-decr')+[('neck/neck-scale-vert-decr',.2)]+ROAR+BIG+[('forehead/forehead-nubian-incr',.4)],tongue=1,teethfn='roar',eyew=(.95,.25,.080),mouthw=(.62,.42),nosew=.34,mass=.25,skinc=(.010,.105,.052),lipc=(.030,.020,.018),iris=(2.0,1.1,.10),eyeglow=1,ironpr=(.44,.60),
  hairc='0b0f0d',browc='0a0f0c',browm=0,brow_w=1.55,tusk=(.044,.0092),
  metal=dict(A='e0ab3e',B='8d5c1a',gem='c01f52',gem2='1fa878'),iron='3b4046',
  crown=dict(kind='lotus',tiers=0,h=.2,cap='iron',flames=0,fh=0,rim=0),
  pants='14181a',pat='c8983a',panel='1b1f22',panel2='0f4a3a',edge='e0ab3e',cuff='iron',
  chest='sangwan',ep='petal',weapon='lotus',hold=('raise',.225,-.27,.250,(.96,-.05,0),(.02,-.97,-.10),-11,6),stance=8,left='claw',hue=.5),
 # 6 ตาปนนรก: ผิวส้มถ่านไฟ ผมเปลวไฟ หลาวเหล็กปลายแดง
 boss6=dict(tg=noface('nose-hump-incr','chin-width-incr')+GRIN+[('head/head-invertedtriangular',.5),('chin/chin-height-incr',.5),('nose/nose-point-down',.6),('nose/nose-hump-incr',1.),('torso/torso-vshape-incr',.4)]+_lr('cheek/%s-cheek-inner-decr',.6)+_lr('eyes/%s-eye-corner1-down',1.)+_LR('eyebrows-%s-down',.6)+_LR('nose-%s-elevation',.5),teethfn='sabre',eyew=(.85,.25,.070),mouthw=(.40,.40),nosew=.22,mass=0,skinc=(.33,.066,.002),lipc=(.09,.010,.006),iris=(2.3,1.5,.25),eyeglow=1,
  hairc='ff7a10',browc='8a1606',browm=0,browfl=1,brow_w=1.35,tusk=(.038,.0066),flame=1,heat=('cband',),heatw=.022,emk=.8,glowk=.85,
  metal=dict(A='f0b53e',B='b26a1c',gem='d02408',gem2='e87a10'),iron='46434a',
  crown=dict(kind='flame',tiers=0,h=.2,cap='gold',flames=0,fh=0,rim=0),
  pants='6e1208',pat='f0a030',panel='c2480c',panel2='7a1408',edge='f0b53e',cuff='gold',
  chest='sash',weapon='spear',hold=('pole',.225,-.270,1.02,(-.085,-.02,1)),stance=6,left='calm',hue=1.5,sgw=.040),
 # 7 มหาตาปนนรก: ผิวน้ำตาลแดงเข้ม ร้อนแดงตามขอบเกราะ เกราะหนาม กระบองหนาม
 boss7=dict(tg=FACE+CLEN+BIG+[('head/head-square',.8),('chin/chin-width-incr',.6),('chin/chin-prognathism-incr',.6),('nose/nose-scale-horiz-incr',.6),('eyebrows/eyebrows-trans-forward',.8)]+_LR('eyebrows-%s-down',.5),teethfn='clench',eyew=(.75,.25,.060),mouthw=(.44,.42),nosew=.42,mass=.5,skinc=(.120,.021,.012),lipc=(.045,.010,.010),iris=(2.4,.55,.06),eyeglow=1,
  hairc='120a09',browc='1a0a08',browm=0,brow_w=1.7,tusk=(.034,.0125),heat=('plate','brc','pld','cap','karb'),heatw=.0095,emk=.8,
  metal=dict(A='c8892e',B='6e3d14',gem='e03a0c',gem2='e03a0c'),iron='484a50',
  crown=dict(kind='helm',tiers=0,h=.2,cap='iron',flames=0,fh=0,rim=0),kan=0,
  pants='1a1012',pat='8c2416',panel='141214',panel2='6a0f10',edge='c8892e',cuff='iron',karb=(.092,.150),karboff=.0125,glowk=1.5,
  chest='plate',ep='spike',weapon='club',hold=('raise',.225,-.27,.215,(.96,-.05,0),(.02,-.97,-.10),-8,4),stance=9,left='fistup',hue=.5))
