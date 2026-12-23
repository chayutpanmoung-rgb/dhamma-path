import numpy as np
from scipy.signal import fftconvolve,butter,sosfilt
from scipy.io import wavfile
SR=48000; DUR=41.6; N=int(SR*DUR); dry=np.zeros((N,2)); wet=np.zeros((N,2)); R=np.random.default_rng(7)
F=30; n=dict(a1=60,a2=78,b1=140,c1=90,c2=120,d1=29,d2=28,d3=28,d4=28,d5=28,d6=30,d7=28,d8=32,e1=40,e2=46,e3=38,e4=38,e5=38,e6=46,f1=62,f2=62,g1=138); t0={}; c=0
for k,v in n.items(): t0[k]=c/F; c+=v
END=c/F
def put(x,t,g=1,pan=0,rv=.25):
    i=int(t*SR)
    if i>=N: return
    x=x[:N-i]*g; l,r=np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4); s=np.stack([x*l,x*r],1)*1.2; dry[i:i+len(x)]+=s; wet[i:i+len(x)]+=s*rv
T=lambda d:np.arange(int(d*SR))/SR
hz=lambda m:440*2**((m-69)/12)
def ranat(m,d=1.1): t=T(d); f=hz(m); return (np.sin(2*np.pi*f*t)*np.exp(-t*5)+.35*np.sin(2*np.pi*f*3.98*t)*np.exp(-t*16)+.12*np.sin(2*np.pi*f*9.1*t)*np.exp(-t*40))*np.minimum(1,t*900)
def khong(m,d=2.6): t=T(d); f=hz(m); return sum(a*np.sin(2*np.pi*f*r*t+p)*np.exp(-t*k) for a,r,k,p in [(1,1,1.5,0),(.5,2.02,2.4,1),(.35,2.74,3.2,2),(.22,4.1,5,0),(.12,5.4,8,1)])*np.minimum(1,t*400)
def ching(d=1.4,o=1): t=T(d); return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*(3 if o else 22)) for a,f in [(1,3150),(.7,3172),(.5,5480),(.3,7610)])*.4
def drum(f=62,d=.9,k=5): t=T(d); return np.sin(2*np.pi*(f*t+f*1.6*(1-np.exp(-t*28))/28))*np.exp(-t*k)+sosfilt(butter(2,1800,output="sos",fs=SR),R.standard_normal(len(t)))*np.exp(-t*60)*.5
def tap(d=.25): t=T(d); return np.sin(2*np.pi*230*t)*np.exp(-t*24)+R.standard_normal(len(t))*np.exp(-t*90)*.3
def pad(ms,d,br=1.0,a=.7,rl=1.0):
    t=T(d); x=np.zeros(len(t))
    for m in ms:
        for de in(-.07,.06):
            for h in range(1,7): x+=np.sin(2*np.pi*hz(m+de)*h*t+R.random()*6.3)/h**(2.4-br*.7)
    return x/len(ms)/2*np.minimum(1,t/a)*np.minimum(1,(d-t)/rl)
def whoosh(d,up=True):
    x=R.standard_normal(int(d*SR)); t=np.linspace(0,1,len(x)); lo=sosfilt(butter(2,[300,1400],btype="band",output="sos",fs=SR),x); hi=sosfilt(butter(2,[1500,6000],btype="band",output="sos",fs=SR),x); e=t**2.6 if up else (1-t)**2.2; return (lo*(1-t)+hi*t)*e
# A นรกเปิดเรื่อง
A=t0
put(pad([33,40,45],4.9,.7,.5,.5),0,.16,0,.4); put(khong(33,4),0,.42,0,.6); put(drum(46,1.4,3),0,.8,0,.35)
for q,g in [(1.0,.5),(1.5,.35),(2.0,.85),(3.0,.5),(3.5,.4),(3.85,.45),(4.1,.55),(4.35,.65)]: put(drum(52,.9,5),q,g,0,.3)
put(whoosh(1.1),A["b1"]-1.1,.25,0,.3)
# B–C วัด: ทำนองระนาดเพนทาโทนิก แต่งเอง
bt=.4667/2; mel=[72,76,79,81,79,76,74,72, 74,76,79,76,74,72,69,72, 76,79,81,84,81,79,76,79, 81,79,76,74,76,74,72,72, 72,74,76,79,81,84,81,79, 76,79,76,74,72,74,76,72]
s=A["b1"]; e=A["d1"]; put(khong(48,4),s,.5,0,.5); put(ching(1.8),s,.12,.2,.5)
ch=[[48,55,64],[53,60,69],[45,52,60],[43,55,62],[48,55,64],[53,60,69]]; bar=bt*8
for i in range(int((e-s)/bt)):
    q=s+i*bt; put(ranat(mel[i%48]),q,.30 if i%4==0 else .22,-.25,.3)
    if i%2==0: put(ranat(mel[i%48]-12,.8),q,.13,.3,.3)
    if i%4==2: put(ching(1.2,1),q,.05,.35,.4)
    if i%4==0: put(ching(.2,0),q,.05,.35,.2)
    if i%8 in(0,5): put(drum(78,.5,9),q,.32,0,.2)
    if i%8 in(3,6): put(tap(),q,.14,.1,.2)
    if i%8==0: d=min(bar+.5,e-q+.2); put(pad(ch[(i//8)%6],d,.9,.25,.4),q,.12,0,.35); put(khong(ch[(i//8)%6][0]+12,2),q,.14,-.1,.4)
put(whoosh(.9),e-.9,.28,0,.3)
# D บอส: กลองทุกคัต
s=A["d1"]; e=A["e1"]; put(pad([33,34,40,45],e-s,.8,.2,.3),s,.17,0,.4)
cuts=[A["d%d"%i] for i in range(1,9)]
for i,q in enumerate(cuts):
    nx=(cuts+[e])[i+1]; put(drum(44,1.3,3.2),q,1.0,0,.35); put(khong(33+[0,1,0,3,0,1,5,0][i],2),q,.3,0,.5); put(whoosh(.35,False),q,.16,0,.2)
    for f,g in [(.5,.42),(.75,.34)]: put(drum(60,.5,8),q+(nx-q)*f,g,(-.3,.3)[f>.6],.2)
    put(ranat([57,58,57,60,57,58,62,57][i],.6),q+(nx-q)*.25,.16,.3,.3)
for i in range(8): put(drum(60+i*4,.4,9),e-.62+i*.075,.18+.05*i,0,.2)
# E สวรรค์: ระฆังกับเสียงกังวาน
s=A["e1"]; e=A["f1"]; hc=[[48,55,64,67],[53,60,65,69],[45,57,64,72],[52,59,67,71],[53,60,69,72],[55,62,67,74]]; run=[[72,76,79,84],[77,81,84,89],[76,81,84,88],[76,79,83,88],[77,81,84,89],[79,83,86,91]]
for i in range(6):
    q=A["e%d"%(i+1)]; nx=A.get("e%d"%(i+2),e); d=nx-q; put(pad(hc[i],d+.7,1.0,.18,.7),q,.17,0,.6); put(khong(hc[i][0]+12,3),q,.34,0,.6); put(ching(1.8),q,.12,.25,.6); put(drum(50,1,4),q,.4,0,.3)
    for j,m in enumerate(run[i]): put(khong(m,1.6),q+d*j/4,.10,(-.5,.5)[j%2],.7); put(ranat(m+12,.8),q+d*(j+.5)/4,.09,(.5,-.5)[j%2],.6)
# F–G กลับมาที่ทำนองหลักแล้วจบ
s=A["f1"]; e=A["g1"]+2.4
for i in range(int((e-s)/bt)):
    q=s+i*bt; put(ranat(mel[(i+16)%48]),q,.29 if i%4==0 else .21,-.25,.35)
    if i%2==0: put(ranat(mel[(i+16)%48]-12,.8),q,.13,.3,.3)
    if i%4==2: put(ching(1.2,1),q,.05,.35,.4)
    if i%8 in(0,5): put(drum(78,.5,9),q,.32,0,.2)
    if i%8==0: put(pad(ch[(i//8)%6],min(bar+.4,e-q+.4),.9,.25,.4),q,.12,0,.35); put(khong(ch[(i//8)%6][0]+12,2),q,.14,-.1,.4)
q=A["g1"]; put(khong(48,4),q,.45,0,.6); put(ching(1.8),q,.12,.2,.6)
put(pad([48,55,60,64,67],END-e+.6,1.0,.1,1.6),e,.2,0,.6); put(khong(48,4),e,.6,0,.7); put(khong(60,4),e,.3,.2,.7); put(ching(2),e,.14,.3,.7)
for j,m in enumerate([72,76,79,84,88]): put(ranat(m,1.4),e+j*.09,.24,-.4+.2*j,.6)
t=T(2.4); ir=np.stack([R.standard_normal(len(t))*np.exp(-t*2.7) for _ in range(2)],1); ir=sosfilt(butter(1,5200,output="sos",fs=SR),ir,axis=0); ir/=np.sqrt((ir**2).sum(0))
rv=np.stack([fftconvolve(wet[:,i],ir[:,i])[:N] for i in range(2)],1); x=dry+rv*.9; x=sosfilt(butter(2,32,btype="high",output="sos",fs=SR),x,axis=0)
x=x[:int(END*SR)]; f=int(.9*SR); x[-f:]*=np.linspace(1,0,f)[:,None]**1.5; x=np.tanh(x/np.abs(x).max()*1.6)/np.tanh(1.6)*.9
wavfile.write("music.wav",SR,(x*32767).astype(np.int16)); print("END",END,{k:round(v,2) for k,v in t0.items()})
