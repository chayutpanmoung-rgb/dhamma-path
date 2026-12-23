# ผิวไหม้แดงตามขอบเกราะ ปลายหู ปลายนิ้ว
from scipy.spatial import cKDTree
x,y,z=PS[...,0],PS[...,1],PS[...,2];q3_=PS.reshape(-1,3).astype(np.float32)
src_=[list(v.co) for o in gold if o.name.split('.')[0] in K['heat'] or o.name[:3] in K['heat'] for v in o.data.vertices]
print('heat src',len(src_));Em=np.zeros((Sk,Sk,3))
if src_:
    T_=cKDTree(np.array(src_));d_=T_.query(q3_,k=1,workers=2)[0].reshape(Sk,Sk);d_=np.maximum(0,d_-.010);w_=.85+.5*n2+.35*n3
    gl=np.exp(-d_/(K.get('heatw',.017)*np.clip(w_,.25,2)));Em+=gl[...,None]**1.5*np.array([.85,.085,.004])*np.clip(.8+.7*n2,.15,1.4)[...,None];sl_=sl_*(1-.45*gl[...,None])
for s_,t_,R_ in [(q,'%s_03_'%n+q,.030) for q in 'lr' for n in('index','middle','ring','pinky','thumb')]:
    g_=np.exp(-(np.linalg.norm(PS-np.array(J[t_]),axis=2)/R_)**2);Em+=g_[...,None]*np.array([.42,.035,.002])*np.clip(.7+.6*n3,.1,1.3)[...,None]
g_=S01(EARZ[1]-.045,EARZ[1],z)*S01(EARX-.030,EARX-.004,np.abs(x))*(np.abs(z-EAR.z)<.08);Em+=g_[...,None]*np.array([.45,.035,.002])
Em=np.clip(Em,0,1)
