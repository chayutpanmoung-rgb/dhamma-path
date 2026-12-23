# ผิวเฉพาะตัว: เส้นดีดดำ (2) ผิวหินเหล็ก (3) ควันบนผิว (4)
x,y,z=PS[...,0],PS[...,1],PS[...,2];blur=lambda a,r:np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)),np.float32)/255
if K.get('lines'):
    tors=(np.abs(x)<AL_.x-.012)&(z>PV)&(z<NK.z+.02);hd=(z>MZ0-.05)&(np.abs(x)<.095);d=np.full(x.shape,9.,np.float32)
    dt_=np.minimum.reduce([np.abs(np.abs(x)-q) for q in(0,.055,.110)]+[np.abs((z-NK.z+.115+q*.078)) for q in range(5)]);d=np.where(tors,dt_,d)
    df=np.minimum(np.abs(x)+9.*((z<ez+.028)&(z>MZ0-.010)),9.);d=np.where(hd,np.minimum(d,df),d)
    core=1-S01(.0010,.0022,d);ch2=np.exp(-((d-.0044)/.0017)**2)*np.clip(.55+.6*fnoise(PS,40.,71,2),0,1)
    sl_=sl_*(1-core[...,None]*.93)+ch2[...,None]*np.array([.10,.13,.26])*.8
if K.get('rock'):
    from scipy.spatial import cKDTree
    w3=np.stack([fnoise(PS,7.,20+i) for i in range(3)],2)*.012+np.stack([fnoise(PS,30.,30+i,2) for i in range(3)],2)*.003
    def cells(cell,sd):
        rg=np.random.default_rng(sd);n=[int(1.5/cell)+2,int(.8/cell)+2,int(1.9/cell)+2];G_=np.stack(np.meshgrid(*[np.arange(q) for q in n],indexing='ij'),-1).reshape(-1,3);pts=(G_+rg.uniform(.05,.95,G_.shape))*cell+np.array([-.75,-.4,-.05]);T=cKDTree(pts);q=(PS+w3).reshape(-1,3).astype(np.float32);_,ix=T.query(q,k=3,workers=2);a=pts[ix[:,0]];r=np.full(len(q),9.)
        for j in(1,2): b=pts[ix[:,j]];e=b-a;L_=np.linalg.norm(e,axis=1)+1e-9;r=np.minimum(r,np.abs(((q-(a+b)/2)*e).sum(1)/L_))
        dr=rg.normal(0,1,pts.shape);dr/=np.linalg.norm(dr,axis=1,keepdims=True);tl=((q-a)*dr[ix[:,0]]).sum(1)/cell;return r.reshape(Sk,Sk),rg.uniform(0,1,len(pts))[ix[:,0]].reshape(Sk,Sk),tl.reshape(Sk,Sk)
    face=S01(MZ0-.05,MZ0-.01,z)*(np.abs(x)<.12);d1,c1,t1=cells(.092,5);d2,c2,t2=cells(.036,8);k1=S01(-.5,.2,fnoise(PS,3.,40,2))
    g1=np.exp(-d1/.0024)*k1*(1-.75*face);g2=np.exp(-d2/.0014)*(1-.6*face)*S01(-.2,.5,fnoise(PS,5.,41,2))
    sl_=sl_*((.84+.30*c1)*(.90+.20*c2)*(1+.10*n3))[...,None]*(1-.70*g1-.42*g2)[...,None]
    rust=S01(.25,.9,fnoise(PS,9.,60,3)+.35*g1)[...,None]*(1-.6*face[...,None]);sl_=sl_*(1-.45*rust)+np.array([.115,.060,.034])*.45*rust
    ed=np.clip(np.exp(-((d1-.0052)/.0020)**2)*k1*(1-.8*face),0,1)[...,None];sl_=sl_+ed*np.array([.075,.080,.086])
    hg=hgt*.7+(t1*7*k1+t2*2.6)*(1-.72*face)-blur(g1,1.6)*5-blur(g2,1.2)*2+n3*.75
    gy,gx_=np.gradient(hg);nn=np.dstack([-gx_,-gy,np.ones_like(gx_)]);nn/=np.linalg.norm(nn,axis=2,keepdims=True);sv(nn*.5+.5,'sn.jpg',False,1024)
if K.get('smoke'):   # ลายควันเลื้อยบนผิว
    w=fnoise(PS,5.,80,3);r_=1-np.abs(np.sin((z*9+2.4*w+x*3)*math.pi))**.6;r_=np.clip(r_,0,1)*S01(-.1,.6,fnoise(PS,4.,81,2));fa=S01(MZ0-.03,MZ0+.0,z);sl_=sl_*(1-.42*(r_*(1-.6*fa))[...,None]);lo_=S01(.1,.8,fnoise(PS,6.,83,3))[...,None];sl_=sl_*(1-.22*lo_)+np.array([.24,.19,.30])*.22*lo_
