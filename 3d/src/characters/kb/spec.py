ARMS=lambda a:_lr('arms/%s-upperarm-muscle-incr',a)+_lr('arms/%s-upperarm-shoulder-muscle-incr',a)+_lr('arms/%s-lowerarm-muscle-incr',a)
def _w(L,**k):   # ปรับน้ำหนักรายตัว: คำในชื่อ -> ตัวคูณ
    o=[]
    for n,w in L:
        for a,m in k.items():
            if a in n.replace('-','_'): w*=m
        o.append((n,w))
    return [q for q in o if abs(q[1])>1e-3]
BOSS=dict(
 # 2 กาฬสุตตนรก: ผิวดำคราม ด้ายดำ ขวานช่างไม้ กล่องเส้นดีด · หน้านิ่ง
 boss2=dict(tg=_w(FACE,nose_flaring=.5,width3=.5,dilatation=.35,elevation=0,extern_up=.75,eyebrows_left_down=.7,eyebrows_right_down=.7,opened_up=0,eye_bag=.2,height2=.35,chin_width=.5,cheek_bones=1.0)+[('mouth/mouth-scale-horiz-incr',.7),(E_+'mouth-compression',.5),('mouth/mouth-angles-down',.45),('head/head-square',.35)]+ARMS(.45),
  eyew=(.70,.25,.070),mouthw=(.24,.40),nosew=.12,mass=0,skinc=(.027,.031,.108),lipc=(.022,.020,.055),iris=(1.05,1.25,1.7),hue=.18,skinr=.46,
  hairc='0c0d16',browc='0a0a12',browm=0,brow_w=.95,tusk=(.030,.0066),tuskv=(.45,1,1),fang=(.006,.0022),
  browp=[(-1.15,.98),(-.62,1.08),(0,1.24),(.8,1.40),(1.45,1.52),(2.05,1.62)],
  mustp=lambda sM,a,b:[(sM*.45,b+.0055),(sM*.95,b+.0038),(sM+.010,b+.0010),(sM+.021,b-.0015),(sM+.031,b-.0025)],
  beardp=lambda sM,a,b:[(sM*.05,a-.012),(sM*.35,a-.0125),(sM*.70,a-.0125),(sM*.98,a-.0125)],
  metal=dict(A='d3d9e2',B='5b678c',gem='2b35c0',gem2='11142e'),ink='030304',
  crown=dict(type='square',tiers=3,h=.120,cap='gold',flames=5,fh=.040,rim=0),kan=.80,
  pants='1b2350',pat='94a2c2',panel='0e1130',panel2='3a478c',edge='c6cedc',cuff='gold',tip=.07,pet=4,karbs=(.0,4,3),
  patf=lambda u,v,fu,fv,d:(lambda a,b:.30+np.minimum(np.minimum(a*3.2,b*3.2),np.maximum(np.abs(.5-a)+np.abs(.5-b)-.10,0)*2.2))((lambda q:np.minimum(q,1-q))((u-.5*(np.floor(v)%2))*.75%1),(lambda q:np.minimum(q,1-q))(v*.75%1)),
  chest='threads',threads=1,lines=1,weapon='axe',wyaw=72,wind=0,stance=6,left='inkbox',ep='plate'),
 # 3 สังฆาตนรก: ผิวเทาเหล็กลายหิน บ่าภูเขาเหล็ก ค้อนเหล็ก
 boss3=dict(tg=_w(FACE,chin_width=1.35,chin_prominent=1.5,chin_bones=1.6,extern_up=.15,eyebrows_left_down=1.3,eyebrows_right_down=1.3,opened_up=.1,height2=.6,eye_corner2=.2,horiz=1.0)+_w(SNARL,parling=.45,upward=.25)+[('chin/chin-height-incr',.35),('head/head-square',1.),('neck/neck-scale-horiz-incr',.5),('torso/torso-scale-horiz-incr',1.),('torso/torso-scale-depth-incr',.9),('torso/torso-muscle-pectoral-incr',1.),('torso/torso-muscle-dorsi-incr',1.)]+ARMS(1.)+_lr('arms/%s-upperarm-scale-horiz-incr',1.)+_lr('arms/%s-lowerarm-scale-horiz-incr',1.)+_lr('hands/%s-hand-scale-incr',.9),
  eyew=(.62,.25,.05),mouthw=(.36,.42),nosew=.42,mass=1.,skinc=(.128,.136,.146),lipc=(.045,.042,.042),iris=(1.1,.55,.16),hue=.10,skinr=.60,rock=1,
  hairc='1b1c1e',browc='2a2c2f',browm=0,brow_w=1.75,tusk=(.036,.0130),tuskv=(.5,1,1),fang=(.012,.0034),jaw=1,mustp=lambda sM,a,b:[(sM*.35,b+.0075),(sM*.85,b+.0060),(sM+.010,b+.000),(sM+.020,b-.010),(sM+.026,b-.024)],
  browp=[(-1.30,.72),(-.75,.84),(0,1.08),(.8,1.18),(1.5,1.02),(2.05,.62)],
  metal=dict(A='b87a3c',B='5a4028',gem='9a3a16',gem2='3a4a52'),iron='474b50',ironang=24,shortwr=0,
  crown=dict(type='ridge',tiers=2,h=.060,cap='iron',flames=0,fh=.040,rim=0),kan=.55,
  pants='2c2b2c',pat='8f6538',panel='3b281a',panel2='4d5257',edge='b87a3c',cuff='iron',tip=.42,pet=6,karbs=(.0,8,3),karb=(.108,.190),
  patf=lambda u,v,fu,fv,d:.30+1.15*np.minimum(np.abs(((v+fu*.5)%1)-.5),np.abs(((v+fu*.5)%1)-.22)+.045),
  chest='plate',weapon='hammer',wyaw=78,wind=0,stance=9,left='fist',ep='mount'),
 # 4 โรรุวนรก: ผิวม่วงควัน ดอกบัวเหล็กแดง ควันรอบบ่า · หน้าโศกปนดุ
 boss4=dict(tg=_w(FACE,extern_up=0,eyebrows_left_down=.3,eyebrows_right_down=.3,opened_up=.45,eye_corner2=-.8,nose_flaring=.7,width3=.6,chin_width=.2,chin_prominent=.7,cheek_bones=1.1,elevation=.4)+_LR('eyebrows-%s-inner-up',1.)+[('mouth/mouth-scale-horiz-incr',.6),(E_+'mouth-open',.42),(E_+'mouth-depression',.7),('mouth/mouth-angles-down',1.)]+ARMS(.3),
  eyew=(.90,.25,.075),mouthw=(.26,.42),nosew=.15,mass=0,skinc=(.125,.055,.190),lipc=(.085,.018,.070),iris=(1.9,.55,.20),hue=.55,skinr=.55,eyeglow=1,eyeg=(1.,.16,.05),
  hairc='1a0f22',browc='1c0f24',browm=0,brow_w=1.05,tusk=(.034,.0070),tuskv=(1.25,1,.95),fang=(.027,.0040),
  browp=[(-1.16,1.02),(-1.02,1.52),(-.66,1.74),(-.05,1.50),(.65,1.14),(1.30,.72),(1.85,.40),(2.25,.42)],
  mustp=lambda sM,a,b:[(sM*.5,b+.0065),(sM*.95,b+.0035),(sM+.011,b-.005),(sM+.017,b-.018),(sM+.022,b-.030),(sM+.032,b-.033),(sM+.038,b-.025)],
  beardp=lambda sM,a,b:[(sM*.04,a-.012),(sM*.40,a-.013),(sM*.75,a-.017),(sM*.98,a-.024)],
  metal=dict(A='d47a40',B='7d3a1e',gem='6d22b0',gem2='a32a58'),iron='3a3338',
  crown=dict(type='lotus',tiers=2,h=.070,cap='gold',flames=0,fh=.04,rim=0),kan=.95,
  pants='3b1d52',pat='d08040',panel='5f2a7c',panel2='8c3350',edge='d98a4a',cuff='gold',pet=10,karbs=(.30,14,4),
  patf=lambda u,v,fu,fv,d:.30+1.05*np.minimum(np.abs(np.hypot(fu,(v%1)*1.05)-.94),np.abs(np.hypot(fu,(v%1)*1.05)-.46)+.03),
  chest='sangwan',smoke=1,weapon='lotus',wyaw=60,wind=0,stance=5,left='open',ep='petal'))
