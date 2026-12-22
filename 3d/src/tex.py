import numpy as np, cv2, os
rng=np.random.default_rng(5); N=512; O='tex/'
def nz(b,lo=1,hi=999,n=N,sx=1,sy=1):
    f=np.fft.fftfreq(n)*n; X,Y=np.meshgrid(f*sx,f*sy); r=np.hypot(X,Y); r[0,0]=1; a=r**(-b)*((r>=lo)&(r<=hi)); a[0,0]=0
    v=np.real(np.fft.ifft2(a*np.exp(2j*np.pi*rng.random((n,n))))); v-=v.mean(); v/=v.std()+1e-9; return v.astype(np.float32)
def vor(k,n=N,jit=.8,row=False):
    gx,gy=np.meshgrid((np.arange(n)+.5)/n*k,(np.arange(n)+.5)/n*k); P=rng.random((k,k,2))*jit+(1-jit)/2; I=rng.random((k,k)); d1=np.full((n,n),9.,np.float32); d2=d1.copy(); idv=np.zeros((n,n),np.float32); ci=gx.astype(int); cj=gy.astype(int)
    for dj in(-2,-1,0,1,2):
        for di in(-2,-1,0,1,2):
            i=ci+di; j=cj+dj; p=P[j%k,i%k]; off=.5*((j%2)) if row else 0; d=np.hypot(gx-(i+p[...,0]),gy-(j+p[...,1])); m=d<d1; d2=np.where(m,d1,np.minimum(d2,d)); idv=np.where(m,I[j%k,i%k],idv); d1=np.where(m,d,d1)
    return d1.astype(np.float32),d2.astype(np.float32),idv
hexc=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],np.float32)
def ramp(t,cs):
    t=np.clip(t,0,1)*(len(cs)-1); i=np.minimum(t.astype(int),len(cs)-2); f=(t-i)[...,None]; C=np.array([hexc(c) for c in cs]); return C[i]*(1-f)+C[i+1]*f
def save(n,rgb,q=82): cv2.imwrite(O+n+'.webp',np.clip(rgb,0,255).astype(np.uint8)[...,::-1],[cv2.IMWRITE_WEBP_QUALITY,q])
def nrm(n,h,s,q=86):
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*s; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*s; l=np.sqrt(gx**2+gy**2+1); save(n,np.dstack([(-gx/l*.5+.5),(gy/l*.5+.5),(1/l*.5+.5)])*255,q)
u=lambda v,a=.5,b=.18:np.clip(a+b*v,0,1)
# หญ้า: ปอยเส้นสั้นซ้อนหลายชั้น
im=ramp(u(nz(1.2)),['#2c4a1c','#3f6626','#557d30']).copy(); 
for lay in range(3):
    for _ in range(5200):
        x,y=rng.random(2)*N; a=rng.normal(-np.pi/2,.75); L=rng.uniform(7,17); c=(hexc(['#3c6424','#567f2e','#7a9c3c','#93ac50','#4a7028'][rng.integers(5)])*rng.uniform(.7,1.12)*(.75+.13*lay)).tolist()
        for ox in(-N,0,N):
            for oy in(-N,0,N):
                if -20<x+ox<N+20 and -20<y+oy<N+20: cv2.line(im,(int((x+ox)*8),int((y+oy)*8)),(int((x+ox+np.cos(a)*L)*8),int((y+oy+np.sin(a)*L)*8)),c,1,cv2.LINE_AA,3)
im*= (1+.09*nz(2.2,1,10))[...,None]; save('grass',im,76)
# ดินทราย
d1,d2,iv=vor(34); peb=np.clip(1-d1/.32,0,1)*(iv>.72); h=nz(1.5)*.5+peb*2.2; c=ramp(u(nz(1.6)+.35*nz(.6),.5,.2),['#8a6a48','#a98a62','#c4a67c','#d6bd95']); c=c*(1-peb[...,None]*.5)+ramp(iv,['#8d8272','#c9b99f'])*peb[...,None]*.5; save('dirt',c); nrm('dirt_n',h,.55)
# แผ่นหินปูทาง (แถวสลับ)
def pave(name,cols,rows,cs,gap,rough):
    y,x=np.mgrid[0:N,0:N].astype(np.float32); r=(y/N*rows).astype(int); xx=(x/N*cols+.5*(r%2)+.12*np.sin(r*2.3))%cols; ci=xx.astype(int); fx=xx-ci; fy=y/N*rows-r; w=nz(1.4,4)*.012; ex=np.minimum(fx,1-fx)*N/cols+w*60; ey=np.minimum(fy,1-fy)*N/rows+w*60; e=np.minimum(ex,ey); I=rng.random((rows,cols))[r,ci%cols]; k=np.clip((e-gap)/4,0,1); c=ramp(u(nz(1.3)*.7+(I-.5)*2.2,.5,.22),cs)*(1+.06*nz(.5))[...,None]; c=c*k[...,None]+hexc('#4d4234')*(1-k[...,None])*(.8+.2*I[...,None]); save(name,c); nrm(name+'_n',k*3+I*.5+nz(1.3)*rough,.8)
pave('pave',4,6,['#8f8371','#aba08c','#c6bca8'],3,.28); pave('brick',6,14,['#7e4430','#9c5b3e','#b9785a'],2.2,.3)
# เปลือกไม้
b=nz(1.5,2,99,sx=.16,sy=1).copy(); b=nz(1.5,2,99,sx=1,sy=.16).T; b2=np.abs(nz(1.3,3,99,sx=1,sy=.12)).T; h=b*.5+np.clip(b2,0,1.3); save('bark',ramp(np.clip(h*.33+.3,0,1),['#2e231a','#5a4735','#83705a','#a2927a'])); nrm('bark_n',h,1.3)
# ปูนเก่า
s=nz(1.9); st=np.clip(nz(1.7,2,60,sx=1,sy=.3).T-1.3,0,2); h=nz(1.2); save('plaster',ramp(u(s,.62,.15),['#c9bfae','#e4dccd','#f4efe4'])*(1-.10*st)[...,None]*(1+.015*h)[...,None]); 
# ไม้กระดาน
y,x=np.mgrid[0:N,0:N].astype(np.float32); bd=(x/N*5).astype(int); fx=x/N*5-bd; I=rng.random(5)[bd]; g=nz(1.5,2,200,sx=1,sy=.06).T; c=ramp(u(g+(I-.5)*1.6,.5,.2),['#4a2d1a','#6f4729','#8f6239']); k=np.clip(np.minimum(fx,1-fx)*N/5/3,0,1); save('wood',c*(.45+.55*k)[...,None]); nrm('wood_n',k*2+g*.35,.8)
# กระเบื้องหลังคา (ปลายแหลม)
c_,r_=10,12; r=y/N*r_; best=np.full((N,N),-1.,np.float32); hh=np.zeros((N,N),np.float32); idd=np.zeros((N,N),np.float32); R=rng.random((r_,c_))
for dr in(1,0,-1):
    j=np.floor(r).astype(int)-dr; X=(x/N*c_+.5*(j%2))%c_; i=X.astype(int); fx=np.abs(X-i-.5)*2; ly=r-j; tip=2.0-.55*fx**1.7*1.0; ins=(ly>=0)&(ly<tip); hv=ly/2; m=ins&(best<0); sel=m; best=np.where(sel,1,best); hh=np.where(sel,ly*1.4-fx**2*.35,hh); idd=np.where(sel,R[j%r_,i%c_],idd); edge=np.clip((tip-ly)*N/r_/5,0,1); 
    if dr==1: ed=np.where(sel,edge,1.)
    else: ed=np.where(sel,edge,ed)
save('roof',(np.ones((N,N,3))*205*(.72+.28*np.clip(ed,0,1))[...,None]*(.80+.32*idd)[...,None]*(1+.05*nz(1.1))[...,None]*(.80+.2*np.clip(hh/2.4,0,1))[...,None])); nrm('roof_n',hh*2.2+np.clip(ed,0,1)*.8,.9)
# หิน (สีกลาง ให้สีจุดยอดย้อม)
d1,d2,iv=vor(4,jit=1); f1,f2,fi=vor(11,jit=1); wx,wy=nz(1.7,1,60)*17,nz(1.7,1,60)*17
yy_,xx_=np.mgrid[0:N,0:N].astype(np.float32); W_=lambda a:cv2.remap(np.tile(a,(3,3)),xx_+N+wx,yy_+N+wy,cv2.INTER_LINEAR)
d1,d2,iv=W_(d1),W_(d2),W_(iv); f1,f2,fi=W_(f1),W_(f2),W_(fi); e1=np.clip((d2-d1)/.10,0,1); e2=np.clip((f2-f1)/.09,0,1); rg=1-np.abs(nz(1.5,2,120)); h=nz(1.7)*1.6+iv*1.1+e1*.5+fi*.7+e2*.22+rg*.7+nz(.9)*.2; h=h.astype(np.float32); save('rock',np.ones((N,N,3))*(158+22*nz(1.5)+8*nz(.6)+9*rg)[...,None]*(.80+.20*e1)[...,None]*(.90+.10*e2)[...,None]*(.90+.2*fi)[...,None]*np.array([1.02,1,.97])); nrm('rock_n',h,.9)
# ทองประดับกระจก
c=8; X=(x/N*c+y/N*c); Y=(x/N*c-y/N*c); fx=np.abs(X%1-.5)*2; fy=np.abs(Y%1-.5)*2; e=np.maximum(fx,fy); idg=rng.random((c*2,c*2))[(np.floor(X).astype(int))%c,(np.floor(Y).astype(int))%c]; k=np.clip((.86-e)*9,0,1); save('gold',ramp(np.clip(.35+.5*idg+.06*nz(1),0,1),['#b5832c','#e2b450','#f8dc8c'])*(.62+.38*k)[...,None]); nrm('gold_n',k*2.2*(1-e*.5)+idg*.4,1.2)
# เมฆ/ควัน พัฟ (alpha)
n=256; yy,xx=np.mgrid[0:n,0:n]/n-.5; f=nz(1.7,1,80,n); a=np.clip(1-np.hypot(xx,yy)*2.15+f*.16,0,1); a=a*a*(3-2*a); sh=np.clip(.80-yy*.55+f*.05,0,1); cv2.imwrite(O+'puff.webp',(np.dstack([sh,sh,sh,a])*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,80])
os.system('ls -la tex; du -sh tex')
import glob; L=sorted(x for x in glob.glob('tex/*.webp') if 'puff' not in x); W=[cv2.resize(cv2.imread(f),(300,300)) for f in L]; W+=[np.zeros((300,300,3),np.uint8)]*((-len(W))%6); cv2.imwrite('shots/tex.jpg',np.vstack([np.hstack(W[i:i+6]) for i in range(0,len(W),6)])); print(L)
