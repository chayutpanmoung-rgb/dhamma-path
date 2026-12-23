import cv2,numpy as np,subprocess,os,sys
F=30; ORD=[("a1",60),("a2",78),("b1",140),("c1",90),("c2",120)]+[("d%d"%i,n) for i,n in zip(range(1,9),[29,28,28,28,28,30,28,32])]+[("e%d"%i,n) for i,n in zip(range(1,7),[40,46,38,38,38,46])]+[("f1",62),("f2",62),("g1",138)]
S={};c=0
for k,n in ORD: S[k]=(c,c+n); c+=n
TOT=c; st=lambda k:S[k][0]; en=lambda k:S[k][1]
L=[("A1",4,en("a1")),("A2",st("a2")+4,en("a2")),("B",st("b1")+14,en("b1")-6),("C1",st("c1")+4,en("c1")),("C2",st("c2")+4,en("c2")),("D1",st("d1")+3,en("d4")),("D2",st("d5")+2,en("d8")),("E1",st("e1")+5,en("e3")),("E2",st("e4")+2,en("e6")),("F1",st("f1")+3,en("f1")),("F2",st("f2")+3,en("f2")),("G",st("g1")+16,TOT+99)]+[(k,st(k)+3,en(k)+99 if 0 else en(k)) for k,_ in ORD if k[0] in"de"]
def rd(p): a=cv2.imread(p,-1).astype(np.float32); ys,xs=np.where(a[...,3]>0); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; a=a[y0:y1,x0:x1]; return a[...,:3],a[...,3:]/255,y0,x0
CP={k:rd(f"cap/{k}.png") for k,_,_ in L}
def over(im,k,al,dy):
    rgb,a,y,x=CP[k]; y+=dy; y0=max(0,y); y1=min(1920,y+rgb.shape[0]); s=y0-y; A=a[s:s+y1-y0]*al; r=im[y0:y1,x:x+rgb.shape[1]]; r[:]=(r*(1-A)+rgb[s:s+y1-y0]*A).astype(np.uint8)
ez=lambda u:1-(1-min(1,max(0,u)))**3
FL={st("b1"):(255,250,236),st("e1"):(255,253,244),st("d1"):(6,6,30),st("g1"):(255,252,240)}
UI={}
def ui(f):
    if not UI:
        for n in("s0","s1"): UI[n]=cv2.imread(f"uif/{n}.png")[:,:,:3]
        b=cv2.GaussianBlur(cv2.resize(UI["s0"][:640],(1080,1920)),(0,0),42); UI["bg"]=(b*.62).astype(np.uint8); w,h=836,1486; UI["sz"]=(w,h); m=np.zeros((h*2,w*2),np.uint8); r=112; cv2.rectangle(m,(r,0),(w*2-r,h*2),255,-1); cv2.rectangle(m,(0,r),(w*2,h*2-r),255,-1); [cv2.circle(m,p,r,255,-1) for p in((r,r),(w*2-r,r),(r,h*2-r),(w*2-r,h*2-r))]; UI["m"]=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA)[...,None]/255.
        W,H=w+36,h+36; m2=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA); UI["m2"]=m2[...,None]/255.
    w,h=UI["sz"]; im=UI["bg"].copy(); s=(UI["s1"] if f>=62 else UI["s0"]); p=cv2.resize(s,(w,h),interpolation=cv2.INTER_AREA)
    for t0,(x,y) in((56,(540,1390)),(100,(540,1822))):
        q=(f-t0)/16
        if 0<=q<=1: X,Y=int(x*w/1080),int(y*h/1920); o=p.copy(); cv2.circle(o,(X,Y),int(26+70*ez(q)),(60,150,240),-1,cv2.LINE_AA); a=.5*(1-q); p=cv2.addWeighted(o,a,p,1-a,0)
    y=int(384+(1-ez(f/16))*1500); x=(1080-w)//2
    def blit(img,m,xx,yy):
        y1=min(1920,yy+img.shape[0]); 
        if y1<=yy: return
        k=y1-yy; r=im[yy:y1,xx:xx+img.shape[1]]; r[:]=(r*(1-m[:k])+img[:k]*m[:k]).astype(np.uint8)
    blit(np.full((h+36,w+36,3),(30,26,24),np.uint8),UI["m2"],x-18,y-18); blit(p,UI["m"],x,y); return im
def frame(g):
    k=next(k for k,_ in ORD if S[k][0]<=g<S[k][1]); f=g-S[k][0]; im=ui(f) if k=="c2" else cv2.imread(f"fr/{k}/{f:04d}.jpg")
    for n,a,b in L:
        if a<=g<b: u=ez((g-a)/9); o=min(1,(b-g)/5) if n not in("D1","E1") or 1 else 1; over(im,n,u*o,int((1-u)*36))
    for s,col in FL.items():
        d=g-s
        if -4<=d<10: a=(1+d/4.)*.0 if d<0 else (1-d/10)**1.6; a=max(a,(d+5)/5*.55 if d<0 else 0); im=cv2.addWeighted(im,1-a,np.full_like(im,col[::-1]),a,0)
    if g>TOT-10: im=(im*max(0,(TOT-1-g)/10*1)).astype(np.uint8) if 0 else im
    return im
if __name__=="__main__":
    if sys.argv[1]=="still":
        im=[cv2.resize(frame(int(x)),(270,480),interpolation=cv2.INTER_AREA) for x in sys.argv[3].split(",")]; n=8; R=[np.hstack(im[i:i+n]+[np.zeros_like(im[0])]*(n-len(im[i:i+n]))) for i in range(0,len(im),n)]; cv2.imwrite(sys.argv[2],np.vstack(R),[1,90])
    else:
        p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-","-i","music.wav","-af","loudnorm=I=-15:TP=-1.5:LRA=11","-c:v","libx264","-crf","22","-maxrate","8M","-bufsize","14M","-preset","medium","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart","-shortest","tmp.mp4"],stdin=subprocess.PIPE)
        for g in range(TOT): p.stdin.write(frame(g).tobytes())
        p.stdin.close(); sys.exit(p.wait())
