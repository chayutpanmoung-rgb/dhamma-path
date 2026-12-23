# ผิวยักษ์: ใช้รายละเอียดจากผิวเดิม ลงสีใหม่ เส้นขอบตา ปาก เล็บ และรอยแตกลายไฟ
def msk(f): return np.asarray(Image.open(D+'textures/'+f+'.jpg').convert('L').resize((Sk,Sk)),np.float32)[::-1][...,None]/255
g_=sl_.mean(2);bl_=np.asarray(Image.fromarray((np.clip(l2s(g_),0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(60)),np.float32)/255
dt=np.clip(l2s(g_)/(bl_+1e-3),.55,1.25)**1.6;sca=S01(math.radians(52),math.radians(66),np.abs(np.arctan2(PS[...,0],-(PS[...,1]-cyh))))*S01(ez-.05,ez-.03,PS[...,2]);sca=np.maximum(sca,S01(ez+.035,ez+.05,PS[...,2]));dt=dt*(1-sca)+sca;hgt=hgt*(1-sca);gy,gx=np.gradient(hgt);nn=np.dstack([-gx,-gy,np.ones_like(gx)]);nn/=np.linalg.norm(nn,axis=2,keepdims=True);sv(nn*.5+.5,'sn.jpg',False,1024);HU=K.get('hue',1);n1=fnoise(PS,3.,1);n2=fnoise(PS,14.,2);n3=fnoise(PS,60.,3,2)
tone=dt*(1+.13*n1+.09*n2+.06*n3);sk1=np.array(K['skinc']);hue=np.stack([tone,tone*(1+.28*HU*np.clip(n2,-1,1)),tone*(1-.1*HU*n2)],2);sl_=sk1*hue
Em=None;p=PS
if K.get('cracks'):
    from scipy.spatial import cKDTree
    w3=np.stack([fnoise(PS,5.,20+i) for i in range(3)],2)*.020+np.stack([fnoise(PS,22.,30+i,2) for i in range(3)],2)*.0045
    def vor(cell,sd):
        rg=np.random.default_rng(sd);n=[int(1.5/cell)+2,int(.8/cell)+2,int(1.9/cell)+2];G_=np.stack(np.meshgrid(*[np.arange(q) for q in n],indexing='ij'),-1).reshape(-1,3);pts=(G_+rg.uniform(.05,.95,G_.shape))*cell+np.array([-.75,-.4,-.05]);T=cKDTree(pts);q=(PS+w3).reshape(-1,3).astype(np.float32);_,ix=T.query(q,k=3,workers=2);a=pts[ix[:,0]];r=np.full(len(q),9.)
        for j in(1,2): b=pts[ix[:,j]];e=b-a;L_=np.linalg.norm(e,axis=1)+1e-9;r=np.minimum(r,np.abs(((q-(a+b)/2)*e).sum(1)/L_))
        return r.reshape(Sk,Sk)
    d1=vor(.120,5);d2=vor(.058,8);x,y,z=PS[...,0],PS[...,1],PS[...,2];face=S01(MZ0-.05,MZ0-.01,z)
    m1=S01(-.45,.35,fnoise(PS,2.6,40,2))*(1-.0*face);m2=S01(.05,.75,fnoise(PS,3.4,44,2));w1=.0023*m1+1e-5;w2=.0014*m2+1e-5
    fr=1-.78*face*(np.abs(PS[...,1]-cyh)<.2);core=np.maximum((1-S01(w1*.35,w1,d1))*(m1>.05)*np.where(face>.5,.75,1),(1-S01(w2*.35,w2,d2))*(m2>.05)*.8*(1-face))
    halo=np.maximum(np.exp(-d1/.0075)*m1,np.exp(-d2/.0045)*m2*.7)*(1-.45*face)
    er=np.minimum(np.linalg.norm(PS-np.array(EC),axis=2),np.linalg.norm(PS-np.array(EC)*np.array([-1,1,1]),axis=2));cl=S01(ER*1.25,ER*1.7,er);core*=cl;halo*=cl
    Em=(core[...,None]+(halo**1.6)[...,None]*.16)*np.ones(3)   # ขาวดำ แล้วย้อมส้มด้วย emissiveFactor ตอนย่อไฟล์ (webp ลดสี เส้นบางจะซีด);Em=np.clip(Em,0,1)
    sl_=sl_*(1-.72*np.exp(-np.minimum(d1/np.maximum(m1,.02),d2/np.maximum(m2,.02))/.006))[...,None]
    hg=hgt-np.asarray(Image.fromarray((np.clip(core,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.2)),np.float32)/255*1.1+n3*.5
    gy,gx=np.gradient(hg);nn=np.dstack([-gx,-gy,np.ones_like(gx)]);nn/=np.linalg.norm(nn,axis=2,keepdims=True);sv(nn*.5+.5,'sn.jpg',False,1024)
exec(open(RR+'kb/skinx.py').read())
er=np.minimum(np.linalg.norm(PS-np.array(EC),axis=2),np.linalg.norm(PS-np.array(EC)*np.array([-1,1,1]),axis=2));lin_=(1-S01(ER*.98,ER*1.26,er))[...,None];sl_=sl_*(1-lin_*.84)
q=np.clip(msk('mpfb_lips')*1.2,0,1);sl_=sl_*(1-q)+np.array(K['lipc'])*hue*q;q=msk('mpfb_inside-mouth');sl_=sl_*(1-q)+np.array([.10,.008,.010])*q;q=np.clip(msk('mpfb_fingernails')+msk('mpfb_toenails'),0,1);sl_=sl_*(1-q)+np.array([.05,.028,.015])*q
if Em is not None: Em=Em*(1-np.clip(msk('mpfb_inside-mouth')+msk('mpfb_lips'),0,1));sv(Em,'em.jpg',True,1024)
def eyetex(sz=512):   # ตาโพลง: ตาดำเล็กลง ม่านตาเรืองทอง ขอบดำ
    im=np.asarray(Image.open(R+'sys/eyes/materials/brown_eye.png').convert('RGB').resize((1024,1024)),np.float32)/255;yy,xx=np.mgrid[0:1024,0:1024]/1024.;out=np.ones((1024,1024,3))*np.array([.90,.84,.70]);em=np.zeros((1024,1024,3));rgn=np.random.default_rng(4)
    for cx_,cy_ in((.708,.296),(.288,.708)):
        dx,dy=xx-cx_,yy-cy_;r=np.hypot(dx,dy);a=np.arctan2(dy,dx);ins=r<.285;ri=.098;q=r/ri
        fib=.72+.28*np.sin(a*46+3*np.sin(a*7))*np.sin(q*9+a*3);ir=np.stack([np.clip(np.array(K['iris'])[i]*fib*(.55+.65*q),0,1.2) for i in range(3)],2)*.62
        scl=np.stack([.93-.10*S01(.13,.26,r),.86-.34*S01(.12,.27,r),.70-.42*S01(.12,.27,r)],2);v=im.mean(2)/(im.mean(2)[ins&(r>.15)].mean());scl=scl*np.clip(v,.7,1.1)[...,None]
        c=np.where((q<1)[...,None],ir,scl);rg_=np.exp(-((q-1)/.10)**2)[...,None];c=c*(1-.92*rg_);pu=(1-S01(.40,.46,q))[...,None];c=c*(1-pu)+.012*pu;out=np.where(ins[...,None],c,out);g=((q<.95)*S01(.44,.55,q)*fib)[...,None];em=np.where(ins[...,None],g*np.array(K.get('eyeg',(1.,.30,.02))),em)
    for a_,f in((out,'e.png'),)+(((em,'ee.png'),) if K.get('eyeglow') else ()): Image.fromarray((np.clip(a_,0,1)*255).astype(np.uint8)).resize((sz,sz),Image.LANCZOS).save(O+f)
