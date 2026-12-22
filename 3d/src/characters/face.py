# สีหน้า: ส่งออกระยะขยับของผิวหน้าเทียบตำแหน่งจุดเดิม (จุดเฉพาะหัว) 5 แบบ → web/<key>.face.json
import sys,json,gzip
s=open('/home/claude/real/cast.py').read(); q_="\nexec(compile(src,'base','exec'))"; i=s.index(q_)+len(q_); 
exec(s[:i])
import numpy as np
E='expression/units/asian/'
def delta(L):
    d=np.zeros_like(co)
    for f,w in L:
        for l in gzip.open(D+'targets/'+f+'.target.gz','rt'):
            p=l.split()
            if len(p)==4 and p[0][0]!='#': d[int(p[0])]+=w*np.array([float(x) for x in p[1:]])
    return np.stack([d[:,0]*.1,-d[:,2]*.1,d[:,1]*.1],1)
lr=lambda n,w:[(E+n%q,w) for q in('left','right')]
X=[lr('eye-%s-closure',.52)+lr('eye-%s-slit',.25)+[(E+'mouth-corner-puller',.5)]+lr('eyebrows-%s-up',.25),
   lr('eye-%s-opened-up',.95)+lr('eyebrows-%s-up',.7)+[(E+'mouth-corner-puller',-.12)],
   lr('eye-%s-closure',.42)+[(E+'mouth-corner-puller',-.1)],
   lr('eyebrows-%s-down',.95)+[(E+'mouth-corner-puller',-.3),(E+'mouth-compression',.6)]+lr('eye-%s-slit',.25),
   [(E+'mouth-corner-puller',.75),(E+'mouth-elevation',.35),(E+'mouth-retraction',.3)]+lr('eye-%s-slit',.3)+lr('eyebrows-%s-up',.35)]
hz=J['head'].z-.075; Dl=[delta(x) for x in X]; I=[k for k in used if PC[k].z>hz and max(np.abs(d[k]).max() for d in Dl)>2e-5 or PC[k].z>hz and k%3==0]
P=np.array([[PC[k].x,PC[k].z,-PC[k].y] for k in I]); out=dict(p=np.round(P*1e4).astype(int).ravel().tolist(),d=[np.round(np.stack([d[I,0],d[I,2],-d[I,1]],1)*1e5).astype(int).ravel().tolist() for d in Dl])
json.dump(out,open(f'/home/claude/real/web/{KEY}.face.json','w'),separators=(',',':')); print('OK',KEY,len(I),P.min(0),P.max(0),[round(float(np.abs(d[I]).max()),4) for d in Dl])
