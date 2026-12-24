# สร้างตารางสรุปหลักใน hook.js : คีย์ = แฮชของโจทย์ (ไม่มีโจทย์ ไม่มีเฉลย)
import json,re,os
v=json.load(open('/tmp/bank.json')); OFF={'u12':2,'u34':22,'u57':42,'u810':62}
def H(q):
    h=2166136261
    for c in re.sub(r'\s+','',q): h=((h^ord(c))*16777619)&0xffffffff
    d='0123456789abcdefghijklmnopqrstuvwxyz'; o=''
    while h: h,m=divmod(h,36); o=d[m]+o
    return o
N={}
for c,o in OFF.items():
    f=f'notes_{c}.json'
    if os.path.exists(f):
        L=json.load(open(f)); assert len(L)==20
        for i,n in enumerate(L): N[H(v[o+i][4])]=n
s=open('hook.js').read(); s=re.sub(r'const NOTE=.*?;/\*NOTE\*/',lambda m:'const NOTE='+json.dumps(N,ensure_ascii=False,separators=(',',':'))+';/*NOTE*/',s,count=1,flags=re.S); open('hook.js','w').write(s); print(len(N))
