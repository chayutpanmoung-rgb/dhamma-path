# ลายทองและลายผ้า (วาดด้วย numpy)
import numpy as np
from PIL import Image,ImageFilter
l2s=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.clip(c,0,None)**(1/2.4)-.055);s2l=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
S01=lambda a,b,q:(lambda t:t*t*(3-2*t))(np.clip((q-a)/(b-a),0,1))
def nrm(h,k,wrapx=True,wrapy=False):   # h แถวบน = v สูง
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;gy=(np.roll(h,1,0)-np.roll(h,-1,0))*k
    if not wrapy: gy[0]=gy[-1]=0
    n=np.stack([-gx,-gy,np.ones_like(h)],2);n/=np.linalg.norm(n,axis=2,keepdims=True);return (n*.5+.5)
sv=lambda a,f:Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(f,quality=94)
hexc=lambda h:np.array([int(h[i:i+2],16)/255 for i in(0,2,4)])
def blur(a,r): return np.asarray(Image.fromarray(np.uint8(np.clip(a,0,1)*255)).filter(ImageFilter.GaussianBlur(r)),float)/255
def goldtex(O,S=512):
    yy,xx=np.mgrid[0:S,0:S];x=(xx+.5)/S;v=1-(yy+.5)/S;rg=np.random.default_rng(2);h=np.zeros((S,S));gem=np.zeros((S,S));gc=np.zeros((S,S,3));G1,G2,G3=hexc('f2c14e'),hexc('b9761a'),hexc('8f5413');red,grn=hexc('9a0f1a'),hexc('0f7a4a')
    nz=sum(np.sin(TAU_*(a*x+b*v)+c)*.25 for a,b,c in[(3,5,1),(7,-4,2),(11,9,3),(5,17,.5)])
    # แถบลายประจำยาม v .14-.36 (8 ช่องต่อรอบ)
    u=(x*8)%1-.5;w=(v-.14)/.22;t=w-.5;b=(w>0)&(w<1);d=np.abs(u)*1.15+np.abs(t)*1.5
    h+=b*(.9*S01(.43,.36,d)*(1-.75*S01(.17,.23,d)*S01(.33,.27,d)));g=np.hypot(u,t*1.15);k=np.zeros((S,S));gm=b*S01(.15,.125,g);u2=np.abs(u)-.5;g2=np.hypot(u2,t*1.15);h+=b*.8*S01(.20,.14,g2);gm2=b*S01(.105,.085,g2)
    for e in(.07,.93): h=np.maximum(h,b*np.sqrt(np.clip(1-((w-e)/.055)**2,0,1))*(.55+.45*np.abs(np.sin(x*np.pi*48))**.6))
    h=np.where(gm>.01,h*(1-gm)+gm*(.75+.5*np.sqrt(np.clip(1-(g/.15)**2,0,1))),h);h=np.where(gm2>.01,h*(1-gm2)+gm2*(.7+.4*np.sqrt(np.clip(1-(g2/.105)**2,0,1))),h)
    for m,c,gg,r in((gm,red,g,.15),(gm2,grn,g2,.105)): gem=np.maximum(gem,m);gc+=m[...,None]*c*(.55+.9*np.clip(1-gg/r,0,1))[...,None]
    # กลีบกระจัง v .39-.73 สองชั้น
    for q,(v0,v1,ph) in enumerate(((.39,.56,0),(.56,.73,.5))):
        w=(v-v0)/(v1-v0);b=(w>=0)&(w<1);u=(x*10+ph)%1-.5;wd=.47*np.sqrt(np.clip(1-w**1.7,0,1))*(.85+.15*np.sin(w*3));d=wd-np.abs(u);pet=S01(0,.07,d);h=np.where(b,pet*(.45+.55*S01(.02,.12,d)*(1-.7*S01(.13,.19,d)*S01(.33,.24,d)))+.12,h);k=b*S01(.12,.09,np.hypot(u*1.1,(w-.34)*.8));gem=np.maximum(gem,k);gc=np.where((k>0)[...,None],red*(.6+.8*k[...,None]),gc)
    dark=np.zeros((S,S));b=(v>.90);dark=np.where(b,1,0)
    b=(v>.76)&(v<.88);gem=np.where(b,1,gem);gc=np.where(b[...,None],red*1.05,gc)
    plain=(v<.12);h=np.where(plain,.75+.05*nz,h);h=np.where(b,.6,h)
    hs=blur(h,.8);t=np.clip(hs,0,1)[...,None];c=np.where(t<.5,G3+(G2-G3)*t*2,G2+(G1-G2)*(t-.5)*2)*(1+.05*nz[...,None]);c=c*(1-gem[...,None])+gc*gem[...,None];c=np.where((dark>0)[...,None],G3,c);sv(c,O+'gold_c.png');sv(nrm(hs,2.6),O+'gold_n.png')
TAU_=np.pi*2
def clothtex(O,S=1024):
    # x: 0 กลางหลัง → 1 ชายล่าง (รวมครุย) ; v ตามยาวลำตัว
    yy,xx=np.mgrid[0:S,0:S];x=(xx+.5)/S;v=1-(yy+.5)/S;W,Hh=1.72,1.62;X=x*W;Y=v*Hh;FR=.13
    red=hexc('86081a');deep=hexc('560512');gold=hexc('dcA63a');g2=hexc('9a5f14');h=np.zeros((S,S));g=np.zeros((S,S))
    # ลายพุ่มข้าวบิณฑ์ในตาข่ายขนมเปียกปูน
    a=.150;b=.108;p=X/a;q=Y/b-0
    fu=(p+q)%1;fv=(p-q)%1;e=np.minimum(np.minimum(fu,1-fu),np.minimum(fv,1-fv));ln=S01(.055,.028,e);cu=fu-.5;cv_=fv-.5;ux=(cu+cv_);uy=(cu-cv_);r=np.hypot(ux,uy);th=np.arctan2(uy,ux);fl=S01(.02,-.02,r-(.30+.10*np.cos(4*th)));inn=S01(.19,.15,r-.04*np.cos(4*th))*(1-S01(.10,.07,r));dot=S01(.16,.10,np.hypot((fu+.5)%1-.5,(fv+.5)%1-.5))
    m=np.clip(np.maximum(np.maximum(ln,fl*(1-inn)),dot),0,1)
    # กรอบ: ระยะจากขอบ (หน้า หลัง ชายล่าง)
    d=np.minimum(np.minimum(Y,Hh-Y),W-FR-X);along=np.where((W-FR-X)<=np.minimum(Y,Hh-Y),Y,X)
    bw=.235;ins=S01(bw-.001,bw+.001,d);m=m*ins;base=red+(deep-red)*0
    c0=np.where((d<bw)[...,None],deep,red)
    bd=np.zeros((S,S))
    for e0,wd in((.012,.012),(.050,.006),(.180,.006),(.215,.014)): bd=np.maximum(bd,S01(wd,wd*.7,np.abs(d-e0)))
    per=.13;s_=(along/per)%1-.5;t=(d-.115)/.065;dd=np.abs(s_)*2.0+np.abs(t)*.95;bd=np.maximum(bd,S01(.98,.90,dd)*(1-S01(.76,.68,dd))*(np.abs(t)<1));rr=np.hypot(s_*2,t);bd=np.maximum(bd,S01(.42+.12,.42,rr-.10*np.cos(4*np.arctan2(t,s_*2)))*(1-S01(.20,.14,rr)));s2=((along/per)+.5)%1-.5
    for sg in(1,-1): bd=np.maximum(bd,S01(.34,.27,np.hypot(s2*2,(t-sg*.62))))
    bd=np.maximum(bd,S01(.0052,.004,np.hypot(((along/.026)%1-.5)*.026,d-.031))*1);bd=np.maximum(bd,S01(.0052,.004,np.hypot(((along/.026)%1-.5)*.026,d-.1975+.0))*1)
    m=np.where(d<bw,np.clip(bd,0,1),m);fr=X>W-FR
    th_=.5+.5*np.sin(Y*TAU_/.0135);tt=(X-(W-FR))/FR;band=(tt<.16);fm=np.where(band,1,.55+.45*th_)
    m=np.where(fr,1,m);h=m*.8;h=np.where(fr,np.where(band,1,th_*.8),h);wv=.5+.5*np.sin(X*TAU_/.0062)*np.sin(Y*TAU_/.0062)
    mb=blur(m,.7);c=c0*(1-mb[...,None])+(g2+(gold-g2)*np.clip(.35+.65*blur(m,2.2)+.18*(wv-.5),0,1)[...,None])*mb[...,None];c=np.where(fr[...,None],(g2*.75+(gold-g2*.75)*fm[...,None]),c);c*=(1+.07*(wv-.5))[...,None]
    sv(c,O+'cloth_c.png');sv(nrm(blur(h,1.0)+.05*wv,2.2,False),O+'cloth_n.png')
if __name__=='__main__':
    goldtex('/tmp/hc/out/');clothtex('/tmp/hc/out/');a=Image.open('/tmp/hc/out/gold_c.png').resize((900,900));b=Image.open('/tmp/hc/out/cloth_c.png').resize((900,900));o=Image.new('RGB',(1800,900));o.paste(a,(0,0));o.paste(b,(900,0));o.save('/tmp/hc/tex.jpg')
