# วัสดุเพิ่ม: กลีบบัวเหล็กแดง (lotus) และควัน (smokeeye ชื่อมีคำว่า eye = เกมไม่ให้ทอดเงา)
if globals().get('lotus'):
    W_,H_=128,256;yy,xx=np.mgrid[0:H_,0:W_];v=1-yy/(H_-1);u=xx/(W_-1)*2-1;ed=np.abs(u);rg=np.random.default_rng(3)
    vein=np.exp(-((((np.abs(u)*(1.6-1.0*v)*5)%1)-.5)/.13)**2)*.55;heat=np.clip(.10+.30*v**1.8+.62*(np.maximum(ed-.55,0)/.45)**1.5+.50*np.maximum(v-.74,0)/.26+.26*(1-S01(0,.22,v))-.16*vein+.04*rg.normal(0,1,(H_,W_)),0,1.1)
    e_=np.stack([np.clip(heat*1.2,0,1),np.clip((heat-.42)*.52,0,.34),np.clip((heat-.95)*.4,0,.1)],2);b_=np.stack([.055+.20*heat,.018+.03*heat,.014+.006*heat],2)
    for a_,f in((e_,'le.png'),(b_,'lb.png')): Image.fromarray((np.clip(l2s(a_),0,1)*255).astype(np.uint8)).save(O+f)
    o=join(lotus,'lotus_');setm(o,emis(mat('lotus',O+'lb.png',None,.85,False,0),O+'le.png',K.get('lotk',.95)));objs.append(o);print('lotus',sum(len(p.vertices)-2 for p in o.data.polygons))
if globals().get('smoke'):
    W_,H_=512,128;yy,xx=np.mgrid[0:H_,0:W_];x=xx/W_;y=yy/H_;rg=np.random.default_rng(12);a=np.zeros((H_,W_))
    for i in range(13): c=rg.uniform(.25,.75);w=rg.uniform(.03,.10);x0=rg.uniform(-.1,.35);L_=rg.uniform(.45,.9);a+=rg.uniform(.30,.70)*np.exp(-((y-c-.13*np.sin(x*rg.uniform(5,11)+i)*x)/(w*(.6+x)))**2)*S01(x0,x0+.2,x)*(1-S01(x0+L_-.3,x0+L_,x))
    a=np.clip(a,0,1)*np.sin(np.clip(y,0,1)*np.pi)**1.1*S01(0,.16,x)*(1-S01(.62,1,x));im=np.zeros((H_,W_,4),np.uint8);im[...,:3]=[186,160,206];im[...,3]=(a*K.get('smk',.62)*255).astype(np.uint8);Image.fromarray(im).save(O+'w.png')
    o=join(smoke,'smoke_');m=mat('smokeeye',O+'w.png',None,.95,True);emis(m,None,1,(.20,.13,.26));m.use_backface_culling=False;setm(o,m);objs.append(o)
