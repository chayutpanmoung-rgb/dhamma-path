# ผิวยักษ์: ใช้รายละเอียดจากผิวเดิม ลงสีใหม่ เส้นขอบตา ปาก เล็บ และรอยแตกลายไฟ
def msk(f): return np.asarray(Image.open(D+'textures/'+f+'.jpg').convert('L').resize((Sk,Sk)),np.float32)[::-1][...,None]/255
g_=sl_.mean(2);bl_=np.asarray(Image.fromarray((np.clip(l2s(g_),0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(60)),np.float32)/255
dt=np.clip(l2s(g_)/(bl_+1e-3),.55,1.25)**1.6;sca=S01(math.radians(52),math.radians(66),np.abs(np.arctan2(PS[...,0],-(PS[...,1]-cyh))))*S01(ez-.05,ez-.03,PS[...,2]);sca=np.maximum(sca,S01(ez+.035,ez+.05,PS[...,2]));dt=dt*(1-sca)+sca;hgt=hgt*(1-sca);gy,gx=np.gradient(hgt);nn=np.dstack([-gx,-gy,np.ones_like(gx)]);nn/=np.linalg.norm(nn,axis=2,keepdims=True);sv(nn*.5+.5,'sn.jpg',False,1024);HU=K.get('hue',1);n1=fnoise(PS,3.,1);n2=fnoise(PS,14.,2);n3=fnoise(PS,60.,3,2)
if K['skinc'] is None: K['skinc_']=0;sl0_=sl_*(1+.05*n1+.03*n2)[...,None]
tone=dt*(1+.07*n1+.06*n2+.03*n3);sk1=np.array(K['skinc'] or (.5,.5,.5));hue=np.stack([tone,tone*(1+.28*HU*np.clip(n2,-1,1)),tone*(1-.1*HU*n2)],2);sl_=sk1*hue if K['skinc'] else sl0_
if K['skinc'] and not K.get('yak'): wr_=S01(-.2,.9,n1*.6+n2*.5)[...,None];sl_=sl_*(1-.30*wr_)+np.array([.085,.235,.060])*tone[...,None]*.30*wr_   # แต้มอุ่นอมทองในเขียวมรกต
Em=None
DE=np.stack([np.abs(PS[...,0]),PS[...,1],PS[...,2]],2)-np.array(EC);er=np.linalg.norm(DE,axis=2)
if K.get('yak'): up_=S01(-ER*.10,ER*.15,DE[...,2]);lin_=(1-S01(ER*1.0,ER*1.12,er))*(.40+.5*up_)
if 1:   # เส้นขอบตาแบบจิตรกรรม: เข้มเปลือกบน ลากหางตาเฉียงขึ้น
    up_=S01(-ER*.10,ER*.15,DE[...,2]);lin_=lin_ if K.get('yak') else (1-S01(ER*1.01,ER*1.13,er))*(.45+.5*up_)
    q0=np.array([ER*.86,ER*.10]);q1=np.array([ER*1.75,ER*.52]);w=np.stack([DE[...,0],DE[...,2]],2)-q0;L2=((q1-q0)**2).sum();t_=np.clip((w@(q1-q0))/L2,0,1);dd=np.linalg.norm(w-t_[...,None]*(q1-q0),axis=2);tail=(1-S01(.0006+.0012*(1-t_),.0016+.0016*(1-t_),dd))*(1-S01(.030,.036,DE[...,1]));lin_=np.maximum(lin_,tail*.88)
    ck=np.exp(-((DE[...,0]-ER*.75)**2+(DE[...,2]+ER*2.0)**2)/(ER*1.25)**2)*(PS[...,1]<cyh)*(np.abs(DE[...,2])<.08);sl_=sl_*(1+ck[...,None]*np.array([.16,-.03,-.02] if not K['skinc'] or K.get('yak') else [1.1,.10,.12]))   # แก้มระเรื่อ
sl_=sl_*(1-lin_[...,None])
zz_=PS[...,2]-ez;an_=np.degrees(np.abs(np.arctan2(PS[...,0],-(PS[...,1]-cyh))));z0_=np.interp(an_,[0,48,58,68,74,80,180],[.060,.050,.030,.004,-.014,.012,.012])+(.022 if K.get('yak') else 0)*(an_<55);z0_=z0_+.0012*np.sin(PS[...,2]*1500+an_*3);hr=S01(-.0015,.0025,zz_-z0_)*(PS[...,2]>MZ1)*(1-msk('mpfb_ears')[...,0]);hr=np.clip(hr,0,1)[...,None];sl_=sl_*(1-hr)+np.array(lin(K['hairc']))*(1+.25*np.sin(an_*9))[...,None]*hr
q=np.clip(msk('mpfb_lips')*1.1,0,1)*(.85 if K['skinc'] else .75);sl_=sl_*(1-q)+np.array(K['lipc'])*hue*q;q=msk('mpfb_inside-mouth');sl_=sl_*(1-q)+np.array([.10,.018,.016])*q
if K['skinc']: q=np.clip(msk('mpfb_fingernails')+msk('mpfb_toenails'),0,1);sl_=sl_*(1-q*.5)+np.array([.55,.42,.30])*q*.35
def eyetex(sz=512):   # ตาโพลง: ตาดำเล็กลง ม่านตาเรืองทอง ขอบดำ
    im=np.asarray(Image.open(R+'sys/eyes/materials/brown_eye.png').convert('RGB').resize((1024,1024)),np.float32)/255;yy,xx=np.mgrid[0:1024,0:1024]/1024.;out=np.ones((1024,1024,3))*np.array([.90,.84,.70]);em=np.zeros((1024,1024,3));rgn=np.random.default_rng(4)
    for cx_,cy_ in((.708,.296),(.288,.708)):
        dx,dy=xx-cx_,yy-cy_;r=np.hypot(dx,dy);a=np.arctan2(dy,dx);ins=r<.285;ri=.098;q=r/ri
        fib=.72+.28*np.sin(a*46+3*np.sin(a*7))*np.sin(q*9+a*3);ir=np.stack([np.clip(np.array(K['iris'])[i]*fib*(.55+.65*q),0,1.2) for i in range(3)],2)*.62
        scl=np.stack([.93-.10*S01(.13,.26,r),.86-.34*S01(.12,.27,r),.70-.42*S01(.12,.27,r)],2);v=im.mean(2)/(im.mean(2)[ins&(r>.15)].mean());scl=scl*np.clip(v,.7,1.1)[...,None]
        c=np.where((q<1)[...,None],ir,scl);rg_=np.exp(-((q-1)/.10)**2)[...,None];c=c*(1-.92*rg_);pu=(1-S01(.40,.46,q))[...,None];c=c*(1-pu)+.012*pu;out=np.where(ins[...,None],c,out);g=((q<.95)*S01(.44,.55,q)*fib)[...,None];em=np.where(ins[...,None],g*np.array([1.,.30,.02]),em)
    for a_,f in((out,'e.png'),)+(((em,'ee.png'),) if K.get('eyeglow') else ()): Image.fromarray((np.clip(a_,0,1)*255).astype(np.uint8)).resize((sz,sz),Image.LANCZOS).save(O+f)
