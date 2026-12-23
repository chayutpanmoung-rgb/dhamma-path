# สร้างหน้าทดสอบ 3d/index.html จากหน้าสอบจริง (ไม่แก้ไฟล์จริง) : แก้ index.html เมื่อไรก็รันใหม่ได้
import re,sys,shutil,os,hashlib
R='/home/claude/dhamma-path/'; s=open(R+'index.html',encoding='utf-8').read(); O=R+'3d/'; os.makedirs(O,exist_ok=True)
def rep(a,b,n=1):
    global s; assert s.count(a)>=1,('ไม่เจอ',a[:60]); s=s.replace(a,b) if n==0 else s.replace(a,b,n)
if '--live' not in sys.argv:
    rep('const API_DEFAULT = new URLSearchParams(location.search).has("test") ? API_TEST : API_REAL;','const API_DEFAULT = API_TEST;   // หน้าทดสอบ 3D: ใช้ชีตทดลองเสมอ')
    s=s.replace('<title>','<meta name="robots" content="noindex"><title>ทดสอบ 3D · ',1)
    s=re.sub(r'const APP_VER = "([^"]+)"',lambda m:'const APP_VER = "'+m[1]+'-3d'+(sys.argv[1] if len(sys.argv)>1 else '1')+'"',s,1)
s=re.sub(r'<script src="3d/(?:live/)?(?:d3|hook)\.js[^\n]*</script>\n','',s)   # หน้าจริงใส่ 3D ไว้แล้ว ใช้ของในโฟลเดอร์นี้แทน
v=hashlib.md5(open('/home/claude/d3/out/d3.js','rb').read()+open('/home/claude/d3/hook.js','rb').read()).hexdigest()[:8]
i=s.rindex('</body>'); s=s[:i]+f'<script src="d3.js?v={v}" defer></script>\n<script src="hook.js?v={v}"></script>\n'+s[i:]
open(O+'index.html','w',encoding='utf-8').write(s)
for f in('out/d3.js','hook.js'): shutil.copy('/home/claude/d3/'+f,O)
for d in('tex','char','me'): shutil.copytree('/home/claude/d3/out/'+d,O+d,dirs_exist_ok=True)
print('ok',v,len(s))
