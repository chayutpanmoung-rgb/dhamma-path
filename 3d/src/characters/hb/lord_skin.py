# ผิวเทพ: ใช้ผิวจริงเดิม เพิ่มคิ้วโก่ง เส้นขอบตา ปาก แก้มระเรื่อ
def msk(f): return np.asarray(Image.open(D+'textures/'+f+'.jpg').convert('L').resize((Sk,Sk)),np.float32)[::-1][...,None]/255
sca=S01(math.radians(52),math.radians(66),np.abs(np.arctan2(PS[...,0],-(PS[...,1]-cyh))))*S01(ez-.05,ez-.03,PS[...,2]);sca=np.maximum(sca,S01(ez+.040,ez+.055,PS[...,2]))
hgt=hgt*(1-sca)*.7;gy,gx=np.gradient(hgt);nn=np.dstack([-gx,-gy,np.ones_like(gx)]);nn/=np.linalg.norm(nn,axis=2,keepdims=True);sv(nn*.5+.5,'sn.jpg',False,1024)
fmask=(PS[...,2]>MZ0-.05)&(PS[...,2]<ez+.05)&(PS[...,1]<cyh+.01)
# ลดคิ้วและหนวดเดิมในภาพผิวหน้า: ดึงเข้าสีผิวเฉลี่ยรอบ ๆ
_b8=(np.clip(l2s(sl_),0,1)*255).astype(np.uint8);_bl=s2l(np.asarray(Image.fromarray(_b8).filter(ImageFilter.GaussianBlur(26)),np.float32)/255)
face_av=np.median(sl_[fmask&(np.abs(PS[...,0])<.05)&(PS[...,2]>ez+.022)&(PS[...,2]<ez+.040)],axis=0);print('face',face_av)
def fpoly(P2,w0):   # หน้ากากเส้นโค้งบนใบหน้า P2=[(s,z,ความกว้าง)]
    idx_=np.nonzero(fmask);p=PS[idx_];s_=np.arctan2(p[:,0],-(p[:,1]-cyh))*.088;z_=p[:,2];q=smoothpath([(a,b,c) for a,b,c in P2],40);best=np.full(len(s_),9.);
    for a,b in zip(q[:-1],q[1:]):
        dx,dz=b.x-a.x,b.y-a.y;t=np.clip(((s_-a.x)*dx+(z_-a.y)*dz)/(dx*dx+dz*dz+1e-12),0,1);d=np.hypot(s_-a.x-dx*t,z_-a.y-dz*t)-(a.z+(b.z-a.z)*t);best=np.minimum(best,d)
    o=np.zeros(PS.shape[:2],np.float32);o[idx_]=1-S01(-w0*.6,w0,best);return o
bw_=K.get('brow_w',1);e=ER;brow=0;wing=0;clear_=0
for s in(1,-1):
    brow=np.maximum(brow,fpoly([(s*(sE-e*1.00),ez+e*1.04,.0021*bw_),(s*(sE-e*.45),ez+e*1.29,.0028*bw_),(s*(sE+e*.35),ez+e*1.52,.0025*bw_),(s*(sE+e*1.12),ez+e*1.40,.0017*bw_),(s*(sE+e*1.85),ez+e*1.00,.0004)],.0011))
    wing=np.maximum(wing,fpoly([(s*(sE+e*.72),ez+e*.16,.0006),(s*(sE+e*1.12),ez+e*.10,.0009),(s*(sE+e*1.62),ez+e*.36,.0001)],.0007))
    clear_=np.maximum(clear_,fpoly([(s*(sE-e*1.1),ez+e*1.35,.004),(s*sE,ez+e*1.65,.005),(s*(sE+e*1.7),ez+e*1.2,.004)],.004))
k=(clear_*.85)[...,None];sl_=sl_*(1-k)+face_av*k
er=np.minimum(np.linalg.norm(PS-np.array(EC),axis=2),np.linalg.norm(PS-np.array(EC)*np.array([-1,1,1]),axis=2))
up_=S01(ez-e*.10,ez+e*.25,PS[...,2]);ln_=(1-S01(ER*1.03,ER*1.22,er))*(.10+.86*up_)
ln_=np.maximum(ln_,wing*.88)[...,None];sl_=sl_*(1-ln_)+np.array([.012,.007,.006])*ln_
for s in(1,-1):   # เงานุ่มเบ้าตาและข้างจมูก
    for c,r_,a_ in((np.array([s*(EC.x+.004),EC.y-.010,ez+e*.95]),.0095,.34),(np.array([s*.011,EC.y-.012,ez-.004]),.0075,.10),(np.array([s*.058,EC.y+.030,ez-.052]),.016,.20)): g_=np.exp(-((PS-c)**2).sum(2)/(2*r_**2))[...,None]*a_;sl_=sl_*(1-g_)+sl_*np.array([.72,.50,.40])*g_
bc_=np.array(lin(K['browc']));b=(brow*.90)[...,None];sl_=sl_*(1-b)+bc_*b
g_=0
for s in(1,-1): c=np.array([s*.046,EC.y+.004,ez-.036]);g_=g_+np.exp(-((PS-c)**2).sum(2)/(2*.017**2))
g_=(np.clip(g_,0,1)*K['blush'])[...,None];sl_=sl_*(1-g_)+sl_*np.array([1.12,.62,.62])*g_
q=np.clip(msk('mpfb_lips')*1.1,0,1)*.62;lt=np.clip(sl_.mean(2,keepdims=True)/face_av.mean(),.35,1.15);sl_=sl_*(1-q)+np.array(K['lipc'])*lt*q
q=msk('mpfb_inside-mouth');sl_=sl_*(1-q)+np.array([.16,.03,.03])*q
def eyetex(): pass
