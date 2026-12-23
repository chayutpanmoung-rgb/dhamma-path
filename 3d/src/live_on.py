# ใส่ฉาก 3D ในหน้าที่นักเรียนใช้จริง: python3 live_on.py <APP_VER>   (รันหลัง build)
import re,sys,hashlib,shutil
R='/home/claude/dhamma-path/'; s=open(R+'index.html',encoding='utf-8').read()
v=hashlib.md5(open('/home/claude/d3/out/d3.js','rb').read()+open('/home/claude/d3/hook.js','rb').read()).hexdigest()[:8]
s=re.sub(r'<script src="3d/(?:live/)?(?:d3|hook)\.js[^\n]*</script>\n','',s); i=s.rindex('</body>')
s=s[:i]+f'<script src="3d/live/d3.js?v={v}" defer></script>\n<script src="3d/live/hook.js?v={v}"></script>\n'+s[i:]
s,n=re.subn(r'(?m)^const APP_VER = "[^"]+"',f'const APP_VER = "{sys.argv[1]}"',s); assert n==1,n
import os; os.makedirs(R+'3d/live',exist_ok=True)
for f in('out/d3.js','hook.js'): shutil.copy('/home/claude/d3/'+f,R+'3d/live/')
open(R+'index.html','w',encoding='utf-8').write(s); print('live',v)
