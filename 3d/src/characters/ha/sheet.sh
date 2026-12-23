# แผ่นรวมภาพตรวจ
cd /home/claude/real/ha; V="idle,.1,.0,6.9,1.08,470,-.03;idle,.1,.65,6.9,1.08,430;idle,.1,3.3,6.9,1.08,430;idle,.1,.12,1.55,1.50,520"
for k in lord1 lord2 lord3; do flock /tmp/boss.lock timeout 200 python3 lsh.py $k /tmp/ha/f/R_$k.png "$V" 760; done
python3 - <<'P'
from PIL import Image,ImageDraw,ImageFont
import subprocess
fp=[x.split(':')[0] for x in subprocess.run("fc-list :lang=th file",shell=True,capture_output=True,text=True).stdout.split('\n') if x];F=ImageFont.truetype(next((x for x in fp if 'arabun' in x and 'old' in x),fp[0]),38)
N={1:'ชั้น 1 จาตุมหาราชิกา · ท้าวเวสสุวรรณ',2:'ชั้น 2 ดาวดึงส์ · พระอินทร์',3:'ชั้น 3 ยามา · ท้าวสุยาม'}
o=Image.new('RGB',(1850+640,3*760),'#efece6');d=ImageDraw.Draw(o)
for i,n in enumerate((1,2,3)):
    o.paste(Image.open(f'/tmp/ha/f/R_lord{n}.png').convert('RGB'),(0,i*760));s=Image.open(f'/tmp/ha/f/N_lord{n}.jpg');o.paste(s.crop((0,10,640,770)),(1850,i*760));d.text((18,i*760+8),N[n],fill='#3a2a20',font=F);d.line((0,i*760,2490,i*760),fill='#b9ae9e',width=2)
o.save('/home/claude/real/rev/lord_123.jpg',quality=88)
P
